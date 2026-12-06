# Sheaves

Area `PaperLib.Topology.Sheaves` of DeepMind's PaperLib: 25 modules, 980 public theorems, 294 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `EtaleGodement` | 67 | Global Sections, Godement Étalé Topologies, Pullbacks, and Open-Cover Gluing |
| `EtaleSpace` | 79 | Étalé Spaces, Continuous-Section Sheaves, Sheafification, and Separatedness |
| `ExtensionByZero` | 47 | Topological Open Extension by Zero and Open-Closed Excision |
| `FineSheaf` | 19 | Fine Sheaves, Partitions of Unity, and Continuous Real-Valued Function Modules |
| `FiniteSpaceCohomology` | 11 | Derived-Functor Sheaf Cohomology of the Constant Sheaf on Poset Spaces |
| `FiniteSpacePoset` | 33 | Finite $T_0$ Spaces, Alexandrov--McCord Equivalence, and Poset Cohomology |
| `FiniteSpaceWitnesses` | 63 | Sharpness Witnesses and Strict Separation on Finite Topological Spaces |
| `FlasqueDimension` | 68 | Flasque Dimension and Sheaf Cohomological Dimension |
| `GTopology/Homeomorph` | 65 | Homeomorphisms and Refinement of G-Topologies |
| `GTopology/LocalContinuity` | 24 | Local Continuity and Map Gluing on Pasted G-Topologies |
| `GTopology/OpenEmbedding` | 46 | Admissible Open Embeddings of G-Topologies |
| `GTopology/Sheaf` | 22 | Pairwise-Intersection Sheaf Gluing and Classical Point Conservativity |
| `GrothendieckVanishing` | 30 | Grothendieck's Cohomological Vanishing Theorem on Noetherian Spaces |
| `LocallyFree/Basic` | 51 | Locally Free Sheaves of Modules, Free-Product Comparisons, and Monomorphism Ranges |
| `LocallyFree/SubmoduleSheaf` | 75 | Submodule Sheaves and Locally-Free Subfunctor Sheafification |
| `NoetherianColimit` | 12 | Filtered Colimits of Abelian Sheaves and Cohomology on Noetherian Spaces |
| `OpenClosedExcision` | 48 | Open–Closed Stalk Excision, Constant Sheaves, and Representable Exhaustion |
| `RingPartition` | 52 | Ring-Sheaf Partitions of Unity and Zero-Extended Scalar-Weighted Morphisms |
| `SectionSupport/Basic` | 55 | Closed Inclusions, Germ Supports, and Extension by Zero |
| `SectionSupport/Family` | 44 | Cartan--Godement Families of Supports and Supported Section Functors |
| `SectionSupport/Pullback` | 14 | Sheaf Pullback Supports, Proper Compact-Support Functoriality, and Locally Constant Witnesses |
| `SoftSheaf/Acyclicity` | 6 | Global-Section Exactness and Cohomological Acyclicity of Soft Sheaves |
| `SoftSheaf/Basic` | 14 | Soft and Neighborhood-Soft Sheaves |
| `ZariskiSpace/Basic` | 25 | Zariski Topological Spaces and Point Generization Loci |
| `ZariskiSpace/PointExcision` | 10 | Pullback Along Generalization-Stable Subsets and Grothendieck's Local Point-Excision Theorem |

### Global Sections, Godement Étalé Topologies, Pullbacks, and Open-Cover Gluing

`PaperLib.Topology.Sheaves.EtaleGodement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sheaves/EtaleGodement.lean) · 67 public theorems · 15 definitions · 1,119 lines

This module develops a reusable general-topological toolkit for étalé spaces (local homeomorphisms `p : E → X`), extending `Mathlib.Topology.IsLocalHomeomorph`, `TauCeti.Topology.IsLocalHomeomorph`, and `TauCeti.Topology.SeparatedMap`:

1. **Continuous global sections and local-homeomorphism regularity**:
- `IsLocalHomeomorph.GlobalSection p` bundles continuous global sections `s : X → E` with `∀ x, p (s x) = x` (`FunLike`, `ContinuousMapClass`, `@[ext]`, open embedding, open map, open range).
- Equalizer loci `{x | s x = t x}` of continuous sections (or lifts with common projection) are unconditionally open (`IsLocalHomeomorph.isOpen_eqLocus`). Continuity of a section reduces to local agreement with continuous local sections (`IsLocalHomeomorph.continuous_of_comp_eq`), and continuity of a fiberwise map `φ : E → F` over `f : X → Y` between local homeomorphisms `p` and `q` reduces to local agreement of `φ ∘ s` with continuous local sections of `q` composed with `f` (`IsLocalHomeomorph.continuous_fiberwise`).
2. **Global étalé spaces and Hausdorffness**:
- `IsLocalHomeomorph.IsGlobal p` asserts that every point `e : E` lies in the image of a global section `s : GlobalSection p`.
- When `[T2Space E]`, equalizers of continuous sections are clopen (`IsLocalHomeomorph.isClopen_eqLocus_of_t2Space`) and the range of any global section is clopen (`IsLocalHomeomorph.isClopen_range_of_t2Space`).
- Over a Hausdorff base `[T2Space X]`, a global local homeomorphism `p` has Hausdorff total space `T2Space E` if and only if every equalizer `{x | s x = t x}` of global sections is closed (equivalently, clopen) (`IsLocalHomeomorph.t2Space_iff_isClosed_eqLocus_of_isGlobal`, `IsLocalHomeomorph.t2Space_iff_isClopen_eqLocus_of_isGlobal`).
3. **Basis-generated Godement étalé topology on dependent sums `Σ x : X, F x`**:
- Given a topological space `X`, a family of stalks `F : X → Type*`, and a family of global sections `σ : ι → ∀ x : X, F x` that is surjective on every stalk and has open equalizers `{x | σ i x = σ j x}`, `TopologicalSpace.etaleSigmaTopology σ` equips `Σ x : X, F x` with the canonical étalé topology generated by the basis `TopologicalSpace.etaleSigmaBasis σ`.
- Proves `isTopologicalBasis_etaleSigmaBasis`, `isLocalHomeomorph_fst_etaleSigmaTopology`, `isGlobal_fst_etaleSigmaTopology`, continuity of each generating section `σ i`, the local characterization of continuous global sections (`continuous_section_etaleSigmaTopology_iff`), and the Hausdorff criterion `t2Space_etaleSigmaTopology_iff` when `[T2Space X]`.
4. **Pullback of an étalé space along a continuous map `f : Y → X`**:
- Using Mathlib's canonical fiber product `Function.Pullback f p = {z : Y × E // f z.1 = p z.2}` with `IsLocalHomeomorph.Pullback p f` as an `abbrev`, establishes `IsLocalHomeomorph.isLocalHomeomorph_pullback_fst`, the fiber equivalence `IsLocalHomeomorph.pullbackFiberEquiv`, `T2Space` preservation, and `IsGlobal` preservation with explicit pullback of global sections `GlobalSection.pullback`.
5. **Open-cover and clopen gluing of global sections**:
- Given an arbitrary open cover `U : ι → Set X` of `X` and continuous global sections agreeing on pairwise overlaps, glues them uniquely to a global section (`IsLocalHomeomorph.existsUnique_glue_globalSection_of_isOpen`), plus explicit two-piece clopen gluing `GlobalSection.glueClopen`.
6. **Nontrivial witnesses**:
- Discrete product `Prod.fst : ℝ × Bool → ℝ` (global Hausdorff étalé space) and the doubled-origin line constructed directly via `TopologicalSpace.etaleSigmaTopology` on `ℝ` (global non-Hausdorff étalé space), witnessing non-vacuity and sharpness of the Hausdorff criterion.

**Main declarations**

- `IsLocalHomeomorph.GlobalSection`, `IsLocalHomeomorph.isOpenEmbedding_section`, `IsLocalHomeomorph.isOpenMap_section`, `IsLocalHomeomorph.isOpen_range_section`, `IsLocalHomeomorph.isOpen_eqLocus`, `IsLocalHomeomorph.continuous_of_comp_eq`, `IsLocalHomeomorph.continuous_fiberwise`.
- `IsLocalHomeomorph.IsGlobal`, `IsLocalHomeomorph.isClosed_eqLocus_of_t2Space`, `IsLocalHomeomorph.isClopen_eqLocus_of_t2Space`, `IsLocalHomeomorph.isClopen_range_of_t2Space`, `IsLocalHomeomorph.t2Space_iff_isClosed_eqLocus_of_isGlobal`, `IsLocalHomeomorph.t2Space_iff_isClopen_eqLocus_of_isGlobal`.
- `TopologicalSpace.etaleSigmaBasis`, `TopologicalSpace.etaleSigmaTopology`, `TopologicalSpace.isTopologicalBasis_etaleSigmaBasis`, `TopologicalSpace.continuous_etaleSigmaSection`, `TopologicalSpace.isLocalHomeomorph_fst_etaleSigmaTopology`, `TopologicalSpace.isGlobal_fst_etaleSigmaTopology`, `TopologicalSpace.continuous_section_etaleSigmaTopology_iff`, `TopologicalSpace.t2Space_etaleSigmaTopology_iff`.
- `IsLocalHomeomorph.Pullback`, `IsLocalHomeomorph.Pullback.fst`, `IsLocalHomeomorph.Pullback.snd`, `IsLocalHomeomorph.isLocalHomeomorph_pullback_fst`, `IsLocalHomeomorph.pullbackFiberEquiv`, `IsLocalHomeomorph.t2Space_pullback`, `IsLocalHomeomorph.GlobalSection.pullback`, `IsLocalHomeomorph.IsGlobal.pullback`.
- `IsLocalHomeomorph.existsUnique_glue_globalSection_of_isOpen`, `IsLocalHomeomorph.GlobalSection.glueClopen`.
- `IsLocalHomeomorph.isLocalHomeomorph_prod_fst_bool`, `IsLocalHomeomorph.isGlobal_prod_fst_bool`, `IsLocalHomeomorph.t2Space_prod_bool`, `TopologicalSpace.doubledOriginFiber`, `TopologicalSpace.doubledOriginSections`, `TopologicalSpace.isLocalHomeomorph_fst_doubledOrigin`, `TopologicalSpace.isGlobal_fst_doubledOrigin`, `TopologicalSpace.not_t2Space_doubledOrigin`.

**Literature-linked results**

- *theorem, exact match* — Open-embedding property of continuous sections, openness of section equalizer loci, Hausdorffness criterion via clopen equalizers, local-homeomorphism property of the Godement stalk topology, and pullback stability. (5 declarations; Mac Lane & Moerdijk 1994; Bredon 1997)

**Sources**: [Mac Lane & Moerdijk 1994](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic*; [Bredon 1997](https://doi.org/10.1007/978-1-4612-0647-7), *Sheaf Theory*


### Étalé Spaces, Continuous-Section Sheaves, Sheafification, and Separatedness

`PaperLib.Topology.Sheaves.EtaleSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sheaves/EtaleSpace.lean) · 79 public theorems · 13 definitions · 984 lines

This module extends `Mathlib.Topology.Sheaves.EtaleSpace`, `Mathlib.Topology.Sheaves.Sheafify`, `TauCeti.Topology.Sheaves.EtaleSpace`, `TauCeti.Topology.SeparatedMap`, and `TauCeti.Topology.Sheaves.LocallyConstant.Stalks` with the continuous-section sheaf of a map into a topological space, functoriality and local-homeomorphism regularity of induced étalé maps, the canonical isomorphism between `TopCat.Presheaf.sheafify` and the sheaf of continuous sections of the étalé projection, the three-way sheaf criterion, separatedness and Hausdorffness criteria via germ-coincidence loci, unique continuation on preconnected open sets, and witnesses on `ℝ`.

**Main declarations**

- `TopCat.continuousSectionLocal`, `TopCat.continuousSectionPresheaf`, `TopCat.continuousSectionSheaf`, `TopCat.Presheaf.toEtaleSectionPresheaf`, `TopCat.Presheaf.EtaleSpace.map`: continuous-section sheaf, étalé germ transformation, and induced étalé map.
- `TopCat.Presheaf.EtaleSpace.isLocalHomeomorph_map`, `TopCat.Presheaf.EtaleSpace.homeomorphOfBijective`, `TopCat.Presheaf.EtaleSpace.homeomorphOfIso`, `IsLocalHomeomorph.stalkContinuousSectionEquiv`: local-homeomorphism regularity, homeomorphism upgrades over `X`, and stalk-to-fiber bijection.
- `TopCat.Presheaf.continuous_etaleSection_iff_isLocallyGerm`, `TopCat.Presheaf.sheafifyIsoEtaleSectionSheaf`, `TopCat.Presheaf.toSheafify_comp_sheafifyIsoEtaleSectionSheaf_hom`, `TopCat.Presheaf.isSheaf_tfae_etaleSection`, `TopCat.Presheaf.isSheaf_iff_isIso_toEtaleSectionPresheaf`, `TopCat.Presheaf.isSheaf_iff_forall_bijective_toEtaleSectionPresheaf`: sheafification isomorphism and three-way sheaf criterion.
- `TopCat.Presheaf.germEqLocus`, `TopCat.Presheaf.isOpen_germEqLocus`, `TopCat.Presheaf.isSeparatedMap_base_iff_isClosed_germEqLocus`, `TopCat.Presheaf.isSeparatedMap_base_iff_isClopen_germEqLocus`, `TopCat.Presheaf.t2Space_etaleSpace_iff_isSeparatedMap_base`, `TopCat.Presheaf.eq_of_germ_eq_of_isPreconnected`: germ-coincidence locus, separatedness and Hausdorffness criteria, and unique continuation on preconnected open sets.
- `TopCat.reluSection`, `TopCat.zeroSection`, `TopCat.not_isSeparatedMap_base_presheafToTop_real`, `TopCat.not_t2Space_etaleSpace_presheafToTop_real`, `TopCat.isSeparatedMap_base_locallyConstantPresheaf_real_int`, `TopCat.t2Space_etaleSpace_locallyConstantPresheaf_real_int`, `TopCat.isSeparatedMap_base_presheafToTop_real_int`, `TopCat.t2Space_etaleSpace_presheafToTop_real_int`: sharpness and non-vacuity witnesses on `ℝ`.

**Literature-linked results**

- *theorem, exact match* — Three-way étalé characterization of sheaves, Hausdorffness of the étalé space via clopen germ equalizers (separated projection), unique continuation on preconnected opens, and non-Hausdorffness of the étalé space of C(ℝ, ℝ) via ReLU vs. 0. (5 declarations; Mac Lane & Moerdijk 1994; Bredon 1997)

**Sources**: [Mac Lane & Moerdijk 1994](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic*; [Bredon 1997](https://doi.org/10.1007/978-1-4612-0647-7), *Sheaf Theory*


### Topological Open Extension by Zero and Open-Closed Excision

`PaperLib.Topology.Sheaves.ExtensionByZero` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sheaves/ExtensionByZero.lean) · 47 public theorems · 25 definitions · 1,048 lines

For a topological space `X`, an open subset `U : Opens X` with subspace `(Opens.toTopCat X).obj U` and inclusion `j = U.inclusion'`, and its closed complement `Z = (U.compl : Closeds X)` with closed inclusion `i = U.compl.closedInclusion`, we construct open extension by zero `TopologicalSpace.Opens.extensionByZero` (`j_!`), prove `j_! ⊣ j⁻¹`, exactness, stalk formulas, unit invertibility `id ≅ j⁻¹ j_!`, and full faithfulness, and establish the unconditional open-closed excision short exact sequence `0 ⟶ j_!(j⁻¹ F) ⟶ F ⟶ i_*(i⁻¹ F) ⟶ 0`, section left-exactness, kernel identification with `F.supportedSectionsSheaf U.compl`, and the concrete `[Nontrivial]` non-flasqueness witness `j_!(j⁻¹ ℤ_ℝ)` on `ℝ \ {0} ↪ ℝ`.

**Main declarations**

- `TopologicalSpace.Opens.extensionByZero`, `TopologicalSpace.Opens.extensionByZeroAdjunction`, `TopCat.Sheaf.openExtensionCounit`, `TopCat.Sheaf.closedPushforwardUnit`, `TopCat.Sheaf.openClosedShortComplex`, `TopCat.Sheaf.openClosedShortComplexFunctor`
- `TopologicalSpace.Opens.extensionByZeroStalkNatIso`, `TopologicalSpace.Opens.extensionByZeroStalkIso`, `TopologicalSpace.Opens.isZero_stalk_extensionByZero_of_notMem`, `TopologicalSpace.Opens.isIso_extensionByZeroAdjunction_unit`, `TopologicalSpace.Opens.extensionByZeroCompRestrictIso`, `TopologicalSpace.Opens.fullyFaithfulExtensionByZero`
- `TopCat.Sheaf.openClosedShortComplex_shortExact`, `TopCat.Sheaf.openClosedSectionsShortComplex_exact`, `TopCat.Sheaf.supportedSectionsSheafIsoKernelRestrict`, `TopCat.Sheaf.realNonzeroOpen`, `TopCat.Sheaf.realPuncturedExtensionInt`, `TopCat.Sheaf.not_isFlasque_realPuncturedExtensionInt`

**Literature-linked results**

- *theorem, exact match* — Exactness and full faithfulness of j_!, vanishing of stalks outside U, unconditional short-exactness of 0 → j_!(j⁻¹ F) → F → i_*(i⁻¹ F) → 0, left-exactness on global sections, and non-flasqueness of j_! ℤ_{ℝ\{0}}. (6 declarations; Kashiwara & Schapira 1990; Iversen 1986; Hartshorne 1977)

**Sources**: [Kashiwara & Schapira 1990](https://doi.org/10.1007/978-3-662-02661-8), *Sheaves on Manifolds*; [Iversen 1986](https://doi.org/10.1007/978-3-642-82783-9), *Cohomology of Sheaves*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Fine Sheaves, Partitions of Unity, and Continuous Real-Valued Function Modules

`PaperLib.Topology.Sheaves.FineSheaf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sheaves/FineSheaf.lean) · 19 public theorems · 7 definitions · 592 lines

This module develops fine sheaves admitting sheaf partitions of unity (`TopCat.Sheaf.IsFine`), their softness and cohomological acyclicity on paracompact Hausdorff spaces, and the sheaves of continuous real-valued functions (`TopCat.continuousRealCommRingSheaf`, `TopCat.continuousRealRingSheaf`, `TopCat.continuousRealAbSheaf`) and their module sheaves.

**Main declarations**

- `TopCat.Sheaf.IsFine`, `TopCat.Sheaf.isFine_iff`, `TopCat.Sheaf.IsFine.of_iso`, `TopCat.Sheaf.IsFine.isNhdsSoft`, `TopCat.Sheaf.IsFine.isSoft`: fine sheaves (sheaf partitions of unity) and the implications fine `⇒` neighborhood-soft and fine `⇒` soft.
- `TopCat.continuousRealCommRingSheaf`, `TopCat.continuousRealRingSheaf`, `TopCat.continuousRealAbSheaf`, `TopCat.isNhdsSoft_continuousRealAbSheaf`, `TopCat.isFine_continuousRealAbSheaf`, `TopCat.isSoft_continuousRealAbSheaf`, `TopCat.not_isFlasque_continuousRealAbSheaf_real`, `TopCat.exists_nontrivial_isFine_and_isSoft_and_not_isFlasque`: sheaves of continuous real-valued functions, Tietze softness, partition-of-unity fineness, and non-flasqueness on `ℝ`.
- `SheafOfModules.globalSectionSMulEnd`, `SheafOfModules.isFine_toSheaf_continuousReal`, `SheafOfModules.isSoft_toSheaf_continuousReal`: scalar-multiplication endomorphisms and fineness and softness of `C⁰_X`-module sheaves on paracompact Hausdorff spaces.
- `TauCeti.Topology.subsingleton_H_succ_of_isFine`: vanishing of positive-degree sheaf cohomology `Hⁿ⁺¹(X, F) = 0` for fine abelian sheaves on paracompact Hausdorff spaces.

**Literature-linked results**

- *theorem, exact match* — Every fine sheaf is neighborhood-soft and soft, C⁰_ℝ is fine and soft but not flasque, and positive-degree sheaf cohomology H^{n+1}(X, F) vanishes for fine sheaves on paracompact Hausdorff spaces. (5 declarations; Bredon 1997; Kashiwara & Schapira 1990)

**Sources**: [Bredon 1997](https://doi.org/10.1007/978-1-4612-0647-7), *Sheaf Theory*; [Kashiwara & Schapira 1990](https://doi.org/10.1007/978-3-662-02661-8), *Sheaves on Manifolds*; [Iversen 1986](https://doi.org/10.1007/978-3-642-82783-9), *Cohomology of Sheaves*


### Derived-Functor Sheaf Cohomology of the Constant Sheaf on Poset Spaces

`PaperLib.Topology.Sheaves.FiniteSpaceCohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sheaves/FiniteSpaceCohomology.lean) · 11 public theorems · 15 definitions · 769 lines

This module constructs the standard flasque resolution of the constant sheaf `R` on a partial order `P` equipped with its upper-set (Alexandrov) topology `TopCat.of (WithUpperSet P)` and proves that the right derived functors of global sections agree canonically with the explicit poset cohomology `TopCat.PosetCohomology P R n` from `PaperLib.Topology.Sheaves.FiniteSpacePoset`.

**Main declarations**

- `TopCat.principalOpen`, `TopCat.stalkIsoPrincipalOpen`: minimal open neighborhoods in `WithUpperSet P` and the canonical isomorphism between stalks and sections over principal opens.
- `TopCat.standardResolutionSheaf`, `TopCat.isFlasque_standardResolutionSheaf`, `TopCat.standardResolutionComplex`, `TopCat.standardResolutionAug`, `TopCat.quasiIso_standardResolutionAug`: the flasque standard resolution of the constant sheaf `R` on `TopCat.of (WithUpperSet P)`.
- `TopCat.globalSectionsStandardResolutionIso`: canonical isomorphism identifying global sections of the standard resolution with `TopCat.posetCochainComplex P R`.
- `TopCat.constantSheafCohomologyIsoPosetCohomology`, `TopCat.constantSheafCohomologyEquivPosetCohomology`: canonical isomorphism identifying the right derived global sections of the constant sheaf with poset cohomology.

**Literature-linked results**

- *theorem, close match* — Sheaf and flasqueness properties of the standard order-chain resolution sheaves on Alexandrov upper-set spaces. (3 declarations; Barmak 2011; Bredon 1997)

**Sources**: [Barmak 2011](https://doi.org/10.1007/978-3-642-22003-6), *Algebraic Topology of Finite Topological Spaces and Applications*; [Bredon 1997](https://doi.org/10.1007/978-1-4612-0647-7), *Sheaf Theory*


### Finite $T_0$ Spaces, Alexandrov--McCord Equivalence, and Poset Cohomology

`PaperLib.Topology.Sheaves.FiniteSpacePoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sheaves/FiniteSpacePoset.lean) · 33 public theorems · 25 definitions · 961 lines

This module develops the Alexandrov--McCord equivalence between finite $T_0$ topological spaces and finite posets, together with the standard-resolution cochain complex and explicit cohomology of a partial order with coefficients in an associative unital ring `R`.

**Main declarations**

- `TopCat.t0Space_withUpperSet`, `TopCat.continuousMapWithUpperSetEquivOrderHom`: the upper-set topology on a partial order is $T_0$, and continuous maps correspond bijectively to monotone maps.
- `TopCat.FinT0Top`, `TopCat.finT0TopToFinPartOrd`, `TopCat.finPartOrdToFinT0Top`, `TopCat.finT0TopEquivFinPartOrd`: the equivalence of categories between finite $T_0$ topological spaces and finite partial orders.
- `TopCat.PosetStrictChain`, `TopCat.PosetCochain`, `TopCat.posetCoboundary`, `TopCat.posetCochainComplex`, `TopCat.PosetCohomology`, `TopCat.posetCohomologyIsoHomology`: the strict-chain cochain complex and explicit cohomology of a poset with coefficients in `R`.
- `TopCat.posetCochainMap`, `TopCat.posetCochainComplexMap`, `TopCat.posetCohomologyMap`, `TopCat.posetCohomologyEquivOfOrderIso`: contravariant functoriality for monotone maps and invariance under order isomorphisms.
- `TopCat.posetCoboundary_exact_of_orderBot`, `TopCat.posetCohomologyZeroEquivOfOrderBot`, `TopCat.subsingleton_posetCohomology_succ_of_orderBot`: acyclicity of posets with a bottom element.

**Literature-linked results**

- *theorem, exact match* — T_0 separation of the upper-set topology on a poset, coboundary square-zero identity d² = 0, and acyclicity of poset cohomology in positive degrees when P has a bottom element. (4 declarations; McCord 1966; Barmak 2011)

**Sources**: [Barmak 2011](https://doi.org/10.1007/978-3-642-22003-6), *Algebraic Topology of Finite Topological Spaces and Applications*; [McCord 1966](https://doi.org/10.1215/s0012-7094-66-03352-7), *Singular homology groups and homotopy groups of finite topological spaces*


### Sharpness Witnesses and Strict Separation on Finite Topological Spaces

`PaperLib.Topology.Sheaves.FiniteSpaceWitnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sheaves/FiniteSpaceWitnesses.lean) · 63 public theorems · 22 definitions · 1,052 lines

This module proves exactness and higher-cohomology vanishing of minimal-open-neighborhood section functors on general topological spaces, and constructs finite witnesses separating global sheaf cohomological dimension, local sheaf cohomological dimension, the supremum of sheaf flasque dimensions, and topological Krull dimension across the empty space, `Bool`, Mathlib's canonical Sierpiński space `Prop` (`sierpinskiSpace`), and McCord's pseudocircle `PaperLib.TopologicalSpace.PseudocircleFour`.

**Main definitions**

- `PaperLib.TopCat.isTerminalOpOpenNhds`, `PaperLib.TopCat.Sheaf.evaluationStalkNatIso`
- `PaperLib.TopologicalSpace.Sierpinski.openPtOpen`, `PaperLib.TopologicalSpace.Sierpinski.closedPtClosed`, `PaperLib.TopologicalSpace.Sierpinski.openSheaf`, `PaperLib.TopologicalSpace.Sierpinski.supportedHOneAddEquivInt`
- `PaperLib.TopologicalSpace.PseudocircleFour`, `PaperLib.TopologicalSpace.PseudocircleFour.constZSheaf`, `PaperLib.TopologicalSpace.PseudocircleFour.h1ConstZAddEquivInt`

**Main results**

- `PaperLib.TopCat.Sheaf.preservesHomology_evaluation_of_minimal`, `PaperLib.CategoryTheory.Sheaf.subsingleton_H'_succ_of_minimal`
- `PaperLib.topologicalKrullDim_of_isEmpty`, `PaperLib.topologicalKrullDim_bool`, `PaperLib.TopCat.iSup_flasqueDim_bool`, `PaperLib.TopCat.bool_dimensions_eq_zero`
- `PaperLib.TopologicalSpace.Sierpinski.isOpen_prop_iff`, `PaperLib.TopologicalSpace.Sierpinski.isClosed_prop_iff`, `PaperLib.TopologicalSpace.Sierpinski.topologicalKrullDim_eq_one`, `PaperLib.TopologicalSpace.Sierpinski.flasqueDim_openSheaf`, `PaperLib.TopologicalSpace.Sierpinski.iSup_flasqueDim_eq_one`, `PaperLib.TopologicalSpace.Sierpinski.dimension_separation_summary`
- `PaperLib.TopologicalSpace.PseudocircleFour.topologicalKrullDim_eq_one`, `PaperLib.TopologicalSpace.PseudocircleFour.sheafCohomologicalDim_eq_one`, `PaperLib.TopologicalSpace.PseudocircleFour.localSheafCohomologicalDim_eq_one`, `PaperLib.TopologicalSpace.PseudocircleFour.dimension_sharpness_summary`

**Literature-linked results**

- *theorem, close match* — Proves vanishing of higher cohomology on minimal open neighborhoods and separates global, local, flasque, and Krull dimensions on Sierpiński space and McCord's four-point pseudocircle. (5 declarations; McCord 1966; Stong 1966; Barmak 2011)

**Sources**: [Barmak 2011](https://doi.org/10.1007/978-3-642-22003-6), *Algebraic Topology of Finite Topological Spaces and Applications*; [Bredon 1997](https://doi.org/10.1007/978-1-4612-0647-7), *Sheaf Theory*; [McCord 1966](https://doi.org/10.1215/s0012-7094-66-03352-7), *Singular homology groups and homotopy groups of finite topological spaces*; [Stong 1966](https://doi.org/10.1090/s0002-9947-1966-0195042-2), *Finite Topological Spaces*


### Flasque Dimension and Sheaf Cohomological Dimension

`PaperLib.Topology.Sheaves.FlasqueDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sheaves/FlasqueDimension.lean) · 68 public theorems · 14 definitions · 965 lines

This module develops the homological dimension calculus for sheaves of abelian groups on a topological space $X$, together with the global and local sheaf cohomological dimensions of $X$: relative-cohomology characterization of zero and flasque sheaves, Galois connections in `WithBot ℕ∞`, comparison with injective dimension, short-exact dimension shifting, the Godement cosyzygy and bounded flasque resolution criteria, closed-embedding and open-subspace permanence, the fundamental sandwich $\mathrm{cd}(X) \le \mathrm{lcd}(X) \le \sup_F \mathrm{fdim}(F) \le \mathrm{lcd}(X) + 1$, top-degree restriction surjectivity, and discrete witnesses on `TopCat.of Bool`.

**Main definitions**

- `PaperLib.CategoryTheory.Sheaf.HasFlasqueDimLT`, `PaperLib.CategoryTheory.Sheaf.HasFlasqueDimLE`, `PaperLib.CategoryTheory.Sheaf.flasqueDim`
- `PaperLib.CategoryTheory.Sheaf.relativeFreeYonedaSheafBotIso`, `PaperLib.CategoryTheory.Sheaf.relativeH'BotAddEquiv`
- `PaperLib.TopCat.HasSheafCohomologicalDimLT`, `PaperLib.TopCat.HasSheafCohomologicalDimLE`, `PaperLib.TopCat.sheafCohomologicalDim`
- `PaperLib.TopCat.HasLocalSheafCohomologicalDimLT`, `PaperLib.TopCat.HasLocalSheafCohomologicalDimLE`, `PaperLib.TopCat.localSheafCohomologicalDim`

**Main results**

- `PaperLib.CategoryTheory.Sheaf.isFlasque_iff_subsingleton_relativeH'_one`, `PaperLib.CategoryTheory.Sheaf.hasFlasqueDimLE_zero_iff_isFlasque`
- `PaperLib.CategoryTheory.Sheaf.hasFlasqueDimLE_iff_isFlasque_godement_cosyzygy`, `PaperLib.CategoryTheory.Sheaf.hasFlasqueDimLE_iff_exists_flasque_resolution`
- `PaperLib.TopCat.sheafCohomologicalDim_le_of_isClosedEmbedding`, `PaperLib.TopCat.localSheafCohomologicalDim_le_of_isClosedEmbedding`, `PaperLib.TopCat.localSheafCohomologicalDim_open_le`, `PaperLib.TopCat.sheafCohomologicalDim_open_le_localSheafCohomologicalDim`
- `PaperLib.TopCat.sheafCohomologicalDim_le_localSheafCohomologicalDim`, `PaperLib.TopCat.localSheafCohomologicalDim_le_iSup_flasqueDim`, `PaperLib.TopCat.iSup_flasqueDim_le_localSheafCohomologicalDim_add_one`, `PaperLib.TopCat.HasLocalSheafCohomologicalDimLE.hasFlasqueDimLE_iff_surjective`, `PaperLib.TopCat.isFlasque_sheaf_bool_obj`

**Literature-linked results**

- *theorem, close match* — Characterizes flasque dimension via Godement cosyzygies and bounded flasque resolutions, and compares local sheaf cohomological dimension with the supremum of flasque dimensions. (5 declarations; Grothendieck 1957; Bredon 1997)

**Sources**: [Bredon 1997](https://doi.org/10.1007/978-1-4612-0647-7), *Sheaf Theory*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Grothendieck 1957](https://doi.org/10.2748/tmj/1178244839), *Sur quelques points d'algèbre homologique, I*


### Homeomorphisms and Refinement of G-Topologies

`PaperLib.Topology.Sheaves.GTopology.Homeomorph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sheaves/GTopology/Homeomorph.lean) · 65 public theorems · 15 definitions · 980 lines

This module develops the refinement preorder `PaperLib.GTopology.IsFiner`, the identity-only cover G-topology `PaperLib.GTopology.indiscreteCovers`, transitivity and generated-topology invariance for `GTopology.SlightlyFiner`, and bundled homeomorphisms `PaperLib.GTopology.Homeomorph` between spaces equipped with G-topologies.

**Main declarations**

- `PaperLib.GTopology.indiscreteCovers`: the coarsest G-topology on a fixed meet-semilattice of admissible subsets, where only singleton identity covers `{U}` are admissible.
- `PaperLib.GTopology.not_saturated_indiscreteCovers_set`: on a nontrivial carrier, the identity-only G-topology on all subsets fails saturation condition (G2).
- `PaperLib.GTopology.IsFiner`: refinement preorder on G-topologies on the same underlying space, defined by continuity of the identity map.
- `PaperLib.GTopology.SlightlyFiner.trans`: transitivity of `GTopology.SlightlyFiner`.
- `PaperLib.GTopology.SlightlyFiner.generateFrom_eq`: slightly finer G-topologies generate the same underlying topology.
- `PaperLib.GTopology.Homeomorph`: bundled homeomorphisms between G-topological spaces.
- `PaperLib.GTopology.Homeomorph.comapOrderIso`: induced order isomorphism on admissible opens.
- `PaperLib.GTopology.Homeomorph.siteEquivalence`: induced equivalence of admissible-open sites.
- `PaperLib.GTopology.Homeomorph.sheafEquiv`: equivalence of sheaf categories induced by a homeomorphism of G-topologies.
- `PaperLib.GTopology.Homeomorph.isIso_stalkPushforward`: stalk pushforward along a homeomorphism of G-topologies is an isomorphism.
- `PaperLib.GTopology.Homeomorph.topologicalEquiv`: equivalence between ordinary topological homeomorphisms `X ≃ₜ Y` and homeomorphisms of `GTopology.topological`.

**Literature-linked results**

- *theorem, close match* — Properties of refinement and slightly finer G-topologies, saturation counterexamples, dense subsite equivalences, sheaf category equivalences, and stalk isomorphisms. (65 declarations; Bosch, Güntzer & Remmert 1984)

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Mac Lane & Moerdijk 1994](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic*; [Fresnel & van der Put 2004](https://doi.org/10.1007/978-1-4612-0041-3), *Rigid Analytic Geometry and Its Applications*


### Local Continuity and Map Gluing on Pasted G-Topologies

`PaperLib.Topology.Sheaves.GTopology.LocalContinuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sheaves/GTopology/LocalContinuity.lean) · 24 public theorems · 3 definitions · 406 lines

This module develops functorial restriction of continuous maps of G-topologies to admissible opens, the universal mapping and unique gluing property of `GTopology.paste` without overlap-admissibility assumptions (`PasteCompatible`), and source-and-target local continuity criteria.

**Main declarations**

- `PaperLib.GTopology.ContinuousMap.restrict` and `PaperLib.GTopology.ContinuousMap.existsUnique_restrict`: functorial restriction of `f : G.ContinuousMap G'` to admissible opens `U ≤ f.comap V` and its uniqueness.
- `PaperLib.GTopology.ContinuousMap.restrictPreimage`: specialization restricting `f` from `f.comap V` to `V`.
- `PaperLib.GTopology.ContinuousMap.exists_iff_paste`: continuity out of `paste G hP hG` is equivalent to continuity on each piece `P i` (requiring no `PasteCompatible` hypothesis).
- `PaperLib.GTopology.ContinuousMap.existsUnique_paste_glue` and `PaperLib.GTopology.ContinuousMap.pasteGlue`: compatible continuous maps out of the pieces `P i` glue uniquely to a continuous map on `paste G hP hG`.
- `PaperLib.GTopology.ContinuousMap.exists_iff_target_cover` and `PaperLib.GTopology.ContinuousMap.exists_iff_preimage_restrict`: local-on-source-and-target characterizations of continuity from a saturated G-topology into an arbitrary G-topology.
- `PaperLib.GTopology.ContinuousMap.exists_pasteGlue_int_ne`: non-vacuity witness on `ℤ` gluing `n ↦ -n` on `{n | n ≤ 0}` and `n ↦ n` on `{n | 0 ≤ n}` into a non-constant continuous map.

**Literature-linked results**

- *theorem, close match* — Uniqueness and functoriality of map restrictions, universal gluing out of pasted G-topologies without overlap-admissibility hypotheses, and target-local continuity criteria. (24 declarations; Bosch, Güntzer & Remmert 1984)

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Fresnel & van der Put 2004](https://doi.org/10.1007/978-1-4612-0041-3), *Rigid Analytic Geometry and Its Applications*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


### Admissible Open Embeddings of G-Topologies

`PaperLib.Topology.Sheaves.GTopology.OpenEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sheaves/GTopology/OpenEmbedding.lean) · 46 public theorems · 10 definitions · 923 lines

This module develops admissible open embeddings of spaces equipped with G-topologies, their equivalence characterizations, stability under composition, restriction, and base change, universal factorisation, piece inclusions and homeomorphic uniqueness for compatible pasted G-topologies, local-on-target descent of admissible open embeddings into a saturated G-topology, and comparison with ordinary topological open embeddings.

**Main declarations**

- `PaperLib.GTopology.restrictTopHomeomorph`: canonical homeomorphism `Homeomorph (G.restrict ⊤) G`.
- `PaperLib.GTopology.restrictRestrictHomeomorph`: transitivity homeomorphism `Homeomorph ((G.restrict U).restrict ⟨V, hVU⟩) (G.restrict V)` for `V ≤ U`.
- `PaperLib.GTopology.IsOpenEmbedding`: predicate on `f : G.ContinuousMap G'` stating that `f` factors as `G'.restrictInclusion V` composed with a homeomorphism `Homeomorph G (G'.restrict V)`.
- `PaperLib.GTopology.IsOpenEmbedding.rangeOpen` and `PaperLib.GTopology.IsOpenEmbedding.toHomeomorphRestrict`: canonical target range open and corestricted homeomorphism of an admissible open embedding.
- `PaperLib.GTopology.IsOpenEmbedding.mapOpen`: forward-image map `B → B'` on admissible opens.
- `PaperLib.GTopology.isOpenEmbedding_iff`: set-and-cover characterization of admissible open embeddings by injectivity, forward-image admissibility, and cover preservation.
- `PaperLib.GTopology.IsOpenEmbedding.comp`, `PaperLib.GTopology.IsOpenEmbedding.restrictPreimage`, and `PaperLib.GTopology.IsOpenEmbedding.lift`: stability under composition and base change, and universal factorisation through the range of an admissible open embedding.
- `PaperLib.GTopology.PasteCompatible.isOpenEmbedding_pasteInclusion`, `PaperLib.GTopology.PasteCompatible.pieceHomeomorph`, and `PaperLib.GTopology.pasteHomeomorph`: admissible open piece inclusions and homeomorphic uniqueness of `GTopology.paste`.
- `PaperLib.GTopology.IsOpenEmbedding.of_target_cover`: local-on-target descent of admissible open embeddings into a saturated target G-topology (requiring no saturation on the source G-topology).
- `PaperLib.GTopology.isOpenEmbedding_ofContinuousMap_iff`: equivalence between `IsOpenEmbedding (ContinuousMap.ofContinuousMap f)` and `Topology.IsOpenEmbedding f`.

**Literature-linked results**

- *theorem, close match* — Characterizations, composition and base-change stability, local-on-target descent, and pasted-piece properties of admissible open embeddings of G-topologies. (48 declarations; Bosch, Güntzer & Remmert 1984)

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Fresnel & van der Put 2004](https://doi.org/10.1007/978-1-4612-0041-3), *Rigid Analytic Geometry and Its Applications*; [Mac Lane & Moerdijk 1994](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic*


### Pairwise-Intersection Sheaf Gluing and Classical Point Conservativity

`PaperLib.Topology.Sheaves.GTopology.Sheaf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sheaves/GTopology/Sheaf.lean) · 22 public theorems · 2 definitions · 471 lines

For a G-topology `G` on an order-embedded meet-semilattice of admissible subsets `ι : B ↪o Set X`, morphisms in the preorder category `B` are subsingletons and binary meets `V₁ ⊓ V₂` represent intersections. This collapses presieve families of elements and their compatibility on `coverPresieve U S` to concrete section families `∀ V ∈ S, P.obj (op V)` agreeing on pairwise meets (`coverFamilyEquiv`, `compatible_coverPresieve_iff_pairwise`), yielding the concrete Bosch–Güntzer–Remmert (§9.2.1) separation and unique gluing characterizations for type-valued and concrete-category sheaves (`isSeparatedFor_coverPresieve_iff`, `isSheafFor_coverPresieve_iff`, `isSheaf_iff_pairwise_intersections`, `isSheaf_iff_forget_pairwise_intersections`), together with uniqueness of sections over an open covered by the empty family (`nonempty_unique_of_covers_empty`).

**Main declarations**

- `PaperLib.GTopology.coverFamilyEquiv`: equivalence between families of elements on `coverPresieve U S` and concrete section families `∀ V ∈ S, P.obj (op V)`.
- `PaperLib.GTopology.compatible_coverPresieve_iff_pairwise`: pairwise-meet characterization of compatibility on `coverPresieve U S`.
- `PaperLib.GTopology.compatible_coverFamilyEquiv_symm_iff`: pairwise-meet compatibility for a concrete section family `∀ V ∈ S, P.obj (op V)`.
- `PaperLib.GTopology.isSeparatedFor_coverPresieve_iff`: concrete local-extensionality criterion for `Presieve.IsSeparatedFor P (coverPresieve U S)`.
- `PaperLib.GTopology.isSheafFor_coverPresieve_iff`: concrete pairwise-intersection gluing criterion for `Presieve.IsSheafFor P (coverPresieve U S)`.
- `PaperLib.GTopology.isSheaf_iff_pairwise_intersections`: pairwise-intersection gluing characterization of `Presieve.IsSheaf G.grothendieckTopology P`.
- `PaperLib.GTopology.isSheaf_iff_isSheaf_comp_type` and `PaperLib.GTopology.isSheaf_iff_forget_pairwise_intersections`: concrete-functor bridge and pairwise gluing characterization of `Presheaf.IsSheaf G.grothendieckTopology F`.
- `PaperLib.GTopology.nonempty_unique_of_covers_empty` and `subsingleton_of_covers_empty`: unique section over an admissible open covered by `∅`.
- `PaperLib.GTopology.classicalPoints`: the `ObjectProperty` of classical points `G.point x`.
- `PaperLib.GTopology.isConservativeFamilyOfPoints_classicalPoints_iff`: conservativity of classical points iff set-theoretic admissible covers admit admissible refinements.
- `PaperLib.GTopology.hasEnoughPoints_of_classicalPoints`: `HasEnoughPoints` from `[Small.{v} X]` and conservative classical points.
- `PaperLib.GTopology.section_ext_of_classicalPoints`: germ extensionality for sheaf sections under conservative classical points.
- `PaperLib.GTopology.isConservativeFamilyOfPoints_topological`: classical points of `topological Y` are conservative.
- `PaperLib.GTopology.isConservativeFamilyOfPoints_finiteCovers_of_isCompact`: classical points of `finiteCovers` are conservative when admissible opens are compact in the generated topology.
- `PaperLib.GTopology.not_isConservativeFamilyOfPoints_finiteCovers_nat`: non-conservativity of classical points for `finiteCovers` on `Set ℕ`.

**Literature-linked results**

- *theorem, close match* — Bosch-Güntzer-Remmert pairwise-intersection separation and sheaf gluing characterizations on G-topologies and conservativity criteria for classical points. (22 declarations; Bosch, Güntzer & Remmert 1984)

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Mac Lane & Moerdijk 1994](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


### Grothendieck's Cohomological Vanishing Theorem on Noetherian Spaces

`PaperLib.Topology.Sheaves.GrothendieckVanishing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sheaves/GrothendieckVanishing.lean) · 30 public theorems · 3 definitions · 1,016 lines

This module proves Grothendieck's 1957 Tôhoku vanishing theorem and its consequences for flasque dimension, cohomology with supports, module sheaves, top-degree right exactness, and Hausdorff Noetherian spaces at full universe generality (`X : TopCat.{u}`):

1. **Representable extension by zero**: sections of `closedQuotient V.compl F` vanish over $W \le V$ (`PaperLib.TopCat.Sheaf.isZero_closedQuotient_obj_of_le`), making `(openZeroExtι V F).hom.app (op W)` an isomorphism (`PaperLib.TopCat.Sheaf.isIso_openZeroExtι_app_of_le`) and identifying $\mathbb{Z}_U$ with `openZeroExt U (locallyConstantAddSheaf X (ULift ℤ))` (`PaperLib.TopCat.freeYonedaSheafIsoOpenZeroExt`).
2. **Grothendieck's vanishing theorem**: on Noetherian $X$ with $\dim_{\mathrm{Krull}}(X) \le d$, both $H^n(X, F)$ and $H^n(U, F)$ vanish for $n > d$; unconditionally `sheafCohomologicalDim X ≤ localSheafCohomologicalDim X ≤ topologicalKrullDim X` in `WithBot ℕ∞`; and when $\dim_{\mathrm{Krull}}(X) \le d$, every abelian sheaf has flasque dimension $\le d + 1$ with vanishing $H_S^n(W, F)$ and $\mathcal{H}_S^n(F)$ for $n > d + 1$.
3. **Module sheaves and top-degree right exactness**: $((R^n \Gamma)(M))$ vanishes for $n > d$, and short exact sequences of abelian sheaves induce surjections in top degree $d$ globally and over every open subset $U \subseteq X$.
4. **Hausdorff Noetherian regime and sharpness**: every Hausdorff Noetherian space has cohomological dimension $\le 0$ ($= 0$ when nonempty), while McCord's nontrivial four-point pseudocircle witnesses sharpness at $d = 1$.

**Main definitions**

- `PaperLib.TopCat.freeYonedaSheafToOpenZeroExt`, `PaperLib.TopCat.freeYonedaSheafIsoOpenZeroExt`
- `PaperLib.CategoryTheory.Sheaf.instAdditiveΓModuleCat`

**Main results**

- `PaperLib.TopCat.Sheaf.isZero_closedQuotient_obj_of_le`, `PaperLib.TopCat.Sheaf.isIso_openZeroExtι_app_of_le`, `PaperLib.TopCat.isIso_freeYonedaSheafToOpenZeroExt`
- `PaperLib.CategoryTheory.Sheaf.subsingleton_H_of_topologicalKrullDim_le`, `PaperLib.CategoryTheory.Sheaf.subsingleton_H'_of_topologicalKrullDim_le`
- `PaperLib.TopCat.hasSheafCohomologicalDimLE_of_topologicalKrullDim_le`, `PaperLib.TopCat.hasLocalSheafCohomologicalDimLE_of_topologicalKrullDim_le`, `PaperLib.TopCat.localSheafCohomologicalDim_le_topologicalKrullDim`, `PaperLib.TopCat.sheafCohomologicalDim_le_topologicalKrullDim`, `PaperLib.TopCat.iSup_flasqueDim_le_topologicalKrullDim_add_one`
- `PaperLib.CategoryTheory.Sheaf.hasFlasqueDimLE_succ_of_topologicalKrullDim_le`, `PaperLib.CategoryTheory.Sheaf.flasqueDim_le_succ_of_topologicalKrullDim_le`, `PaperLib.CategoryTheory.Sheaf.subsingleton_supportedH_of_topologicalKrullDim_le`, `PaperLib.CategoryTheory.Sheaf.isZero_supportedHSheaf_of_topologicalKrullDim_le`
- `PaperLib.CategoryTheory.Sheaf.isZero_rightDerived_Γ_moduleCat_of_topologicalKrullDim_le`, `PaperLib.CategoryTheory.Sheaf.surjective_H_map_top_of_topologicalKrullDim_le`, `PaperLib.CategoryTheory.Sheaf.epi_functorH_map_top_of_topologicalKrullDim_le`, `PaperLib.CategoryTheory.Sheaf.surjective_postcomp_g_top_of_topologicalKrullDim_le`, `PaperLib.CategoryTheory.Sheaf.surjective_cohomologyPresheaf_map_top_of_topologicalKrullDim_le`, `PaperLib.CategoryTheory.Sheaf.epi_cohomologyPresheaf_map_top_of_topologicalKrullDim_le`
- `PaperLib.TopCat.localSheafCohomologicalDim_eq_zero_of_noetherianSpace_t2Space`, `PaperLib.TopCat.sheafCohomologicalDim_eq_zero_of_noetherianSpace_t2Space`, `PaperLib.TopCat.exists_nontrivial_noetherian_sharp_grothendieck_vanishing_one`

**Literature-linked results**

- *theorem, exact match* — Proves Grothendieck's vanishing theorem bounding sheaf cohomology above the topological Krull dimension on Noetherian spaces. (5 declarations; Grothendieck 1957; Hartshorne 1977)
- *theorem, narrower than source* — Derives flasque-dimension, cohomology-with-supports, and Hausdorff Noetherian vanishing consequences, plus a sharp degree-1 witness. (4 declarations; Grothendieck 1957; Bredon 1997)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Bredon 1997](https://doi.org/10.1007/978-1-4612-0647-7), *Sheaf Theory*; [Grothendieck 1957](https://doi.org/10.2748/tmj/1178244839), *Sur quelques points d'algèbre homologique, I*


### Locally Free Sheaves of Modules, Free-Product Comparisons, and Monomorphism Ranges

`PaperLib.Topology.Sheaves.LocallyFree.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sheaves/LocallyFree/Basic.lean) · 51 public theorems · 25 definitions · 889 lines

API for locally free sheaves of modules of constant type or rank over an arbitrary (possibly non-commutative) sheaf of rings `R` on a site `(C, J)` and on `X : TopCat.{u}` (`R : X.Sheaf RingCat.{u}`), built on Mathlib's `SheafOfModules` and `TauCeti`'s biproducts and slice APIs.

**Main declarations**

- **Transport**: `over_unit`, `isZero_free_fin_zero`, `freeEquivIso`, `overFreeIso`, `overMapFreeIso`, `overIsoFreeOfHom`, `overIteratedIsoFree`, `overIsoFreeOfIterated`.
- **Locally free**: `IsLocallyFreeOfType`, `IsLocallyFreeOfRank`, `isLocallyFreeOfType_def`, `of_coversTop`, `isLocallyFreeOfType_iff_exists_coversTop`, `of_iso`/`congr`, `of_equiv`/ `congr_equiv`, `isLocallyFreeOfType_free`, `isLocallyFreeOfRank_unit`, `over`, `of_coversTop_over`, `isLocallyFree`, `coversTop_opens_iff_iSup_eq_top`, `isLocallyFreeOfType_iff`, `isLocallyFreeOfType_iff_exists_cover`, `of_iSup_eq_top`, `isLocallyFreeOfType_over_iff`, `exists_finite_trivializing_cover`.
- **Products & gluing**: `piEvalEquiv`, `piEquivIso`, `piProdIso`, `countableProductUnit`, `countableProductUnitEvalEquiv`, `natProdFinEquiv`, `freeIsoPiUnit`, `freeEvalEquiv`, `freeFinEvalEquiv`, `countableProductBlockIso`, `finiteProductBlockIso`, `freeToPiUnit`, `countableFreeToCountableProductUnit`, `freeMap_mono_of_injective`, `freeFinToCountableFree`, `isIso_of_glued_free`, `overFreeIsoOfPairwiseDisjoint`.
- **Monomorphism ranges**: `injective_app_of_mono`, `mono_of_injective_app`, `mono_iff_injective`, `rangeSubmodule`, `mem_rangeSubmodule_iff`, `rangeIso`, `rangeIso_hom_ι`.
- **Witnesses**: `not_isLocallyFreeOfRank_zero_of_nontrivial`, `nontrivial_continuousRealRingSheaf_of_mem`, `isLocallyFreeOfRank_unit_continuousReal_real`, `not_isLocallyFreeOfRank_zero_continuousReal_real`, `exists_nontrivial_isLocallyFreeOfRank_and_not`.

**Literature-linked results**

- *theorem, close match* — Open-cover characterizations of locally free sheaves, finiteness of trivializing covers on compact spaces, sectionwise injectivity criterion for monomorphisms, and rank non-degeneracy over nontrivial ringed spaces. (5 declarations; Hartshorne 1977; Kashiwara & Schapira 1990)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Kashiwara & Schapira 1990](https://doi.org/10.1007/978-3-662-02661-8), *Sheaves on Manifolds*


### Submodule Sheaves and Locally-Free Subfunctor Sheafification

`PaperLib.Topology.Sheaves.LocallyFree.SubmoduleSheaf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sheaves/LocallyFree/SubmoduleSheaf.lean) · 75 public theorems · 26 definitions · 1,310 lines

Countable trivializing covers for locally free sheaves on paracompact normal spaces, lattice and restriction API for `SheafOfModules.Submodule`, the ambient submodule sheaf `submodulePresheaf` / `submoduleSheaf`, and the canonical sheafification equivalence between the separated presheaf `freeTypePresheaf F κ` of globally free submodules of type `κ` and the complete sheaf `locallyFreeTypePresheaf F κ` of locally free submodules of type `κ` inside an arbitrary ambient sheaf of modules `F : SheafOfModules.{u} R` over a (possibly non-commutative) sheaf of rings `R : X.Sheaf RingCat.{u}`.

**Main declarations**

- **Empty open & countable trivializing covers**: `isZero_of_eq_bot`, `overIsoFreeOfEqBot`, `IsLocallyFreeOfType.exists_countable_trivializing_cover`, `IsLocallyFreeOfType.exists_countable_trivializing_cover_of_r1`, `IsLocallyFreeOfType.exists_countable_trivializing_cover_of_t2`, `IsLocallyFreeOfRank.exists_countable_trivializing_cover`, `IsLocallyFreeOfRank.exists_countable_trivializing_cover_of_r1`, `IsLocallyFreeOfRank.exists_countable_trivializing_cover_of_t2`.
- **Submodule lattice & restriction**: `Submodule.bot_toSubmodule_obj`, `Submodule.mem_bot_iff`, `Submodule.top_toSubmodule_obj`, `Submodule.isZero_bot_toSheafOfModules`, `Submodule.topIso`, `Submodule.restrictOfLE`, `Submodule.restrictOfLEIsoOverMap`, `Submodule.over`, `Submodule.toGlobal`, `Submodule.overIso`, `Submodule.isLocallyFreeOfType_over_top_iff`, `fullyFaithfulOverTop`, `instFullOverFunctorTop`, `instFaithfulOverFunctorTop`, `isoOfOverTopIso`.
- **Ambient submodule sheaf**: `submodulePresheaf`, `isSheaf_submodulePresheaf`, `submodulePresheaf_eq_of_iSup_eq`, `submoduleSheaf`, `submoduleTopEquiv`.
- **Free & locally-free subfunctors and sheafification**: `freeTypeSubfunctor`, `locallyFreeTypeSubfunctor`, `sheafify_freeTypeSubfunctor_eq_locallyFreeTypeSubfunctor`, `freeTypePresheaf`, `isSeparated_freeTypePresheaf`, `freeTypePresheaf_eq_of_iSup_eq`, `locallyFreeTypePresheaf`, `isSheaf_locallyFreeTypePresheaf`, `freeTypeToLocallyFreeType`, `existsUnique_locallyFreeType_gluing_of_freeType_compatible`, `freeTypeSheaf`, `locallyFreeTypeSheaf`, `locallyFreeTypeSheafifyIsoFreeTypeSheaf`, `freeTypeSheafIsoLocallyFreeTypeSheaf`, `freeTypeSheafObjIsoLocallyFreeTypePresheaf`, `locallyFreeTypeTopEquiv`, `freeTypeSheafGlobalSectionsEquiv`.
- **Sharpness & rank-0 criteria**: `isIso_toSheafify_freeTypePresheaf_iff`, `not_isSheaf_freeTypePresheaf_of_exists_locallyFree_not_free`, `not_isIso_toSheafify_freeTypePresheaf_of_exists_locallyFree_not_free`, `not_isSheaf_freeTypePresheaf_of_exists_global_locallyFree_not_free`, `not_isIso_toSheafify_freeTypePresheaf_of_exists_global_locallyFree_not_free`, `isSheaf_freeTypePresheaf_of_isEmpty`, `isSheaf_freeTypePresheaf_fin_zero`, `uniqueFreeTypePresheafObjFinZero`, `isIso_toSheafify_freeTypePresheaf_fin_zero`.
- **Witnesses**: `bot_ne_top_submodule_unit_continuousReal_real`, `top_mem_freeTypeSubfunctor_unit_continuousReal_real`, `bot_mem_freeTypeSubfunctor_zero_unit_continuousReal_real`, `bot_notMem_freeTypeSubfunctor_unit_continuousReal_real`, `exists_nontrivial_freeTypeSubfunctor_and_not`.

**Literature-linked results**

- *theorem, close match* — Countable trivializing covers on paracompact normal spaces, sheaf property of submodulePresheaf and locallyFreeTypePresheaf, identification of the sheafification of free submodules with locally free submodules, and failure of the sheaf condition before sheafification in the presence of nontrivial bundles. (5 declarations; Mac Lane & Moerdijk 1994; Hartshorne 1977)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Mac Lane & Moerdijk 1994](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic*


### Filtered Colimits of Abelian Sheaves and Cohomology on Noetherian Spaces

`PaperLib.Topology.Sheaves.NoetherianColimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sheaves/NoetherianColimit.lean) · 12 public theorems · 3 definitions · 712 lines

On a Noetherian topological space `X`, every open subset is quasi-compact. Because filtered colimits of sets and abelian groups commute with finite limits, objectwise filtered colimits of sheaves on `X` automatically satisfy the sheaf condition, preserve flasqueness, and commute with sheaf cohomology in all degrees (Grothendieck–Hartshorne).

**Main definitions**

- `PaperLib.CategoryTheory.Sheaf.colimitCohomologyPresheafIso`: canonical isomorphism `colim_j Hⁿ(U, D_j) ≅ Hⁿ(U, colim_j D_j)` for a filtered diagram of abelian sheaves on a Noetherian space.
- `PaperLib.CategoryTheory.Sheaf.colimitHIso`: canonical isomorphism `colim_j Hⁿ(X, D_j) ≅ Hⁿ(X, colim_j D_j)` for global sheaf cohomology on a Noetherian space.

**Main results**

- `PaperLib.TopCat.Presheaf.isSheaf_colimit_of_noetherianSpace`, `PaperLib.TopCat.Presheaf.isSheaf_of_isColimit_of_noetherianSpace`, `PaperLib.TopCat.Presheaf.isSheaf_colimit_addCommGrpCat_of_noetherianSpace`, `PaperLib.TopCat.Presheaf.isSheaf_of_isColimit_addCommGrpCat_of_noetherianSpace`: objectwise filtered colimits of type-valued and abelian-group-valued sheaves on a Noetherian space are sheaves.
- `PaperLib.CategoryTheory.Sheaf.preservesColimitsOfShape_sheafToPresheaf_of_noetherianSpace`, `PaperLib.CategoryTheory.Sheaf.preservesColimitsOfShape_sections_of_noetherianSpace`: the forgetful functor to presheaves and open-section functors preserve filtered colimits on a Noetherian space.
- `PaperLib.TopCat.Sheaf.isFlasque_colimit_of_noetherianSpace`, `PaperLib.TopCat.Sheaf.isFlasque_of_isColimit_of_noetherianSpace`: filtered colimits of flasque abelian sheaves on a Noetherian space are flasque.
- Under `PaperLib.CategoryTheory.Sheaf`: `preservesColimitsOfShape_cohomologyPresheafEvaluation_of_noetherianSpace`, `PaperLib.CategoryTheory.Sheaf.preservesColimitsOfShape_functorH_of_noetherianSpace`, `PaperLib.CategoryTheory.Sheaf.subsingleton_H'_of_isColimit_of_forall`, `PaperLib.CategoryTheory.Sheaf.subsingleton_H_of_isColimit_of_forall`: Grothendieck–Hartshorne commutation of sheaf cohomology with filtered colimits on Noetherian spaces and vanishing corollaries.

**Literature-linked results**

- *theorem, exact match* — Proves that objectwise filtered colimits preserve sheaves, preserve flasqueness, and inherit cohomology vanishing on Noetherian topological spaces. (3 declarations; Grothendieck 1957; Hartshorne 1977)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Bredon 1997](https://doi.org/10.1007/978-1-4612-0647-7), *Sheaf Theory*; [Grothendieck 1957](https://doi.org/10.2748/tmj/1178244839), *Sur quelques points d'algèbre homologique, I*


### Open–Closed Stalk Excision, Constant Sheaves, and Representable Exhaustion

`PaperLib.Topology.Sheaves.OpenClosedExcision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sheaves/OpenClosedExcision.lean) · 48 public theorems · 19 definitions · 941 lines

This module develops the topological and categorical excision toolkit for abelian sheaves on topological spaces required for cohomological dimensional induction: the closed-quotient epimorphism `F ⟶ i_* i⁻¹ F` along `i : Z ↪ X` and short exact open-extension-by-zero sequence `0 ⟶ F_U ⟶ F ⟶ i_* i⁻¹ F ⟶ 0` (`U = X \ Z`); the closed-cover Mayer–Vietoris monomorphism `F ⟶ i₁_* i₁⁻¹ F ⊞ i₂_* i₂⁻¹ F` (`Z₁ ⊔ Z₂ = ⊤`) whose cokernel has vanishing stalks outside `Z₁ ⊓ Z₂`; the locally constant abelian sheaf `PaperLib.TopCat.locallyConstantAddSheaf X A`, its flasqueness on preirreducible spaces, and its isomorphism with `ℤ_X` at `A = ULift ℤ`; and directed exhaustion of any abelian sheaf `F` by finite suprema of representable image subsheaves `im(ℤ_U ⟶ F)`, reducing global cohomological vanishing on Noetherian spaces to epimorphic quotients of `ℤ_U`.

**Main definitions**

- `PaperLib.TopCat.Sheaf.closedQuotient`, `PaperLib.TopCat.Sheaf.toClosedQuotient`, `PaperLib.TopCat.Sheaf.openZeroExt`, `PaperLib.TopCat.Sheaf.openZeroExtι`, `PaperLib.TopCat.Sheaf.openZeroExtSequence`: closed-quotient and open-extension-by-zero constructions and the associated excision short complex.
- `PaperLib.TopCat.locallyConstantAddPresheaf`, `PaperLib.TopCat.locallyConstantAddSheaf`, `PaperLib.TopCat.locallyConstantOpenAddEquiv`, `PaperLib.TopCat.locallyConstantOpenIntAddEquiv`, `PaperLib.TopCat.freeYonedaTopToLocallyConstant`, `PaperLib.TopCat.freeYonedaTopIsoLocallyConstant`: locally constant abelian sheaves and the canonical isomorphism with `ℤ_X`.
- `PaperLib.CategoryTheory.Sheaf.RepHom`, `PaperLib.CategoryTheory.Sheaf.repSubobject`, `PaperLib.CategoryTheory.Sheaf.repSubobjectMonoOverFunctor`, `PaperLib.CategoryTheory.Sheaf.repSubobjectOverCocone`, `PaperLib.CategoryTheory.Sheaf.isColimitRepSubobjectCocone`: directed diagram of finitely generated representable subsheaves exhausting an abelian sheaf.

**Main results**

- `PaperLib.TopCat.Sheaf.openZeroExtSequence_shortExact`: exactness of the open–closed excision short exact sequence, together with stalk characterizations on `U` and `Z = X \ U`.
- `PaperLib.TopCat.Sheaf.mono_biprodLift_toClosedQuotient_of_sup_eq_top`, `PaperLib.TopCat.Sheaf.isZero_stalk_cokernel_biprodLift_toClosedQuotient_of_notMem_inf`: closed-cover Mayer–Vietoris monomorphism and intersection support of its cokernel.
- `PaperLib.TopCat.isFlasque_locallyConstantAddSheaf`, `PaperLib.TopCat.isFlasque_freeYonedaSheafFunctor_top`: flasqueness of constant abelian sheaves and `ℤ_X` on preirreducible spaces.
- `PaperLib.CategoryTheory.Subobject.epi_ofLE_sup_comp_cokernel_π`, `PaperLib.CategoryTheory.Subobject.epi_factorThruImageSubobject_comp_cokernel_π`, `PaperLib.CategoryTheory.Sheaf.iSup_repSubobject_eq_top`, `PaperLib.CategoryTheory.Sheaf.subsingleton_H_of_quotient_freeYoneda`: subobject supremum quotients, directed exhaustion by finitely generated representable subsheaves, and reduction of cohomological vanishing on Noetherian spaces to quotients of `ℤ_U`.
- `PaperLib.TopCat.exists_nontrivial_flasque_and_not_flasque_sheaf`: `[Nontrivial]` non-vacuity and non-tautology witness on the two-point Sierpiński space.

**Literature-linked results**

- *theorem, close match* — Proves exactness of the open-closed excision sequence, closed-cover Mayer–Vietoris excision, and exhaustion by representable subobjects. (4 declarations; Grothendieck 1957; Hartshorne 1977; Bredon 1997)

**Sources**: [Bredon 1997](https://doi.org/10.1007/978-1-4612-0647-7), *Sheaf Theory*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Grothendieck 1957](https://doi.org/10.2748/tmj/1178244839), *Sur quelques points d'algèbre homologique, I*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Ring-Sheaf Partitions of Unity and Zero-Extended Scalar-Weighted Morphisms

`PaperLib.Topology.Sheaves.RingPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sheaves/RingPartition.lean) · 52 public theorems · 15 definitions · 870 lines

Commutative-ring-sheaf partitions of unity (`HasPartitionsOfUnity`, `HasCountablePartitionsOfUnity`, `HasFinitePartitionsOfUnity`), functoriality along ring-sheaf morphisms, fineness of module sheaves, continuous commutative-ring sheaves `C⁰_X(-, T)` on paracompact normal and normal spaces (without Hausdorffness), zero-extended scalar-weighted morphisms (`SheafOfModules.extendByZeroSMul`), the sharp isomorphism locus theorem on unit loci, and the Whitney monomorphism criterion without local-ring hypotheses. Reuses `TauCeti`'s canonical `TopCat.locallyConstantSheaf` on `ℝ`.

**Main declarations**

- `TopCat.Sheaf.toRingSheaf`, `toRingSheafMap`, `resRing`: forget commutativity and restrict global sections for module actions.
- `TopCat.Sheaf.HasSubordinateRingPartition`, `HasPartitionsOfUnity`, `HasCountablePartitionsOfUnity`, `HasFinitePartitionsOfUnity` (`_iff`, `of_hom`, `of_iso`, `_congr`).
- `SheafOfModules.isFine_toSheaf_of_hasPartitionsOfUnity`: fineness of module sheaves.
- `TopCat.continuousCommRingPresheaf`, `continuousCommRingSheaf`, `continuousCommRingSheafMap`, `toContinuousCommRingGlobalSection`, `continuousRealCommRingSheafIso`, `continuousRealToContinuousCommRingSheaf`: continuous ring sheaves and partition instances.
- `SheafOfModules.overApp`, `existsUnique_extendByZeroSMul_section`, `extendByZeroSMul`, `extendByZeroSMul_unique`: zero-extended scalar-weighted morphisms.
- `SheafOfModules.isIso_over_extendByZeroSMul_of_isUnit`, `isIso_over_extendByZeroSMul_of_isIso`: sharp isomorphism locus theorem.
- `SheafOfModules.eq_zero_of_forall_extendByZeroSMul_eq_zero`, `mono_piLift_extendByZeroSMul`, `mono_piLift_extendByZeroSMul_of_mono`: Whitney monomorphism criterion.
- `TopCat.hasPartitionsOfUnity_continuousRealCommRingSheaf_real`, `TopCat.not_hasFinitePartitionsOfUnity_locallyConstant_real_int`: witnesses on `ℝ`.

**Literature-linked results**

- *theorem, close match* — Fineness of all R-module sheaves when R admits partitions of unity, partitions of unity on C⁰_X(-, T) over paracompact normal spaces, isomorphism on unit loci and Whitney-style monomorphism patching for zero-extended scalar-weighted morphisms, and obstruction on locally constant sheaves over ℝ. (5 declarations; Bredon 1997; Kashiwara & Schapira 1990; Whitney 1934)

**Sources**: [Bredon 1997](https://doi.org/10.1007/978-1-4612-0647-7), *Sheaf Theory*; [Kashiwara & Schapira 1990](https://doi.org/10.1007/978-3-662-02661-8), *Sheaves on Manifolds*; [Whitney 1934](https://doi.org/10.1090/s0002-9947-1934-1501735-3), *Analytic extensions of differentiable functions defined in closed sets*


### Closed Inclusions, Germ Supports, and Extension by Zero

`PaperLib.Topology.Sheaves.SectionSupport.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sheaves/SectionSupport/Basic.lean) · 55 public theorems · 7 definitions · 667 lines

This module develops canonical closed subspace inclusions, local and global germ supports of sections of concrete presheaves and sheaves, the characterization of `TauCeti`'s closed-support subgroups and submodules via germ supports, and unique global extension by zero outside closed supports.

**Main declarations**

- `TopologicalSpace.Closeds.closedInclusion`: canonical closed embedding `TopCat.of S ⟶ X`.
- `TopCat.Presheaf.sectionSupport`, `TopCat.Presheaf.globalSectionSupport`: germ support of a local section and closed support of a global section.
- `TopCat.Presheaf.isOpen_diff_sectionSupport`, `TopCat.Presheaf.isClosed_preimage_val_sectionSupport`, `TopCat.Presheaf.isClosed_sectionSupport_top`: openness of the zero locus and relative/global closedness of germ supports.
- `TopCat.Sheaf.sectionSupport_eq_empty_iff`, `TopCat.Sheaf.map_complInclusion_eq_zero_iff_sectionSupport_subset`, `CategoryTheory.Sheaf.mem_supportedSections_iff_sectionSupport_subset`, `CategoryTheory.Sheaf.mem_supportedSubmodule_iff_sectionSupport_subset`: stalkwise vanishing and characterization of `TauCeti`'s `supportedSections` and `supportedSubmodule` via germ supports.
- `TopCat.Sheaf.extendByZeroOfClosedSupport`, `TopCat.Sheaf.extendByZeroSection`, `TopCat.Sheaf.extendByZeroOfClosedSupportAddHom`, `TopCat.Sheaf.extendByZeroOfClosedSupportLinearMap`: unique global extension by zero outside closed supports.

**Literature-linked results**

- *theorem, exact match* — Closedness of germ supports for presheaves preserving filtered colimits, identity theorem (support empty iff section is zero) on sheaves, and unique global extension by zero outside a closed support. (5 declarations; Bredon 1997; Kashiwara & Schapira 1990)

**Sources**: [Bredon 1997](https://doi.org/10.1007/978-1-4612-0647-7), *Sheaf Theory*; [Kashiwara & Schapira 1990](https://doi.org/10.1007/978-3-662-02661-8), *Sheaves on Manifolds*; [Iversen 1986](https://doi.org/10.1007/978-3-642-82783-9), *Cohomology of Sheaves*


### Cartan--Godement Families of Supports and Supported Section Functors

`PaperLib.Topology.Sheaves.SectionSupport.Family` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sheaves/SectionSupport/Family.lean) · 44 public theorems · 9 definitions · 568 lines

This module develops Cartan--Godement families of supports on topological spaces and the associated `Φ`-supported global section subgroups, submodules, and left-exact functors for abelian and module-valued sheaves.

**Main declarations**

- `TopologicalSpace.FamilyOfSupports`, `TopologicalSpace.FamilyOfSupports.instCompleteLattice`, `TopologicalSpace.FamilyOfSupports.principal`, `TopologicalSpace.FamilyOfSupports.compact`: bundled families of supports, complete lattice structure, principal families, and compact supports.
- `CategoryTheory.Sheaf.familySupportedSections`, `CategoryTheory.Sheaf.compactSupportedSections`, `CategoryTheory.Sheaf.familySupportedSections_eq_biSup`, `CategoryTheory.Sheaf.familySupportedSectionsFunctor`, `CategoryTheory.Sheaf.exact_map_familySupportedSectionsFunctor`: `Φ`-supported global section subgroups, directed-union identity, and additive left-exact functor on abelian sheaves.
- `CategoryTheory.Sheaf.familySupportedSubmodule`, `CategoryTheory.Sheaf.compactSupportedSubmodule`, `CategoryTheory.Sheaf.familySupportedSubmodule_eq_biSup`, `CategoryTheory.Sheaf.familySupportedSubmoduleFunctor`, `CategoryTheory.Sheaf.exact_map_familySupportedSubmoduleFunctor`: `Φ`-supported global section `R`-submodules, directed-union identity, and additive left-exact functor on module sheaves.

**Literature-linked results**

- *theorem, exact match* — Directed union decomposition Γ_Φ(X, F) = ⨆_{S ∈ Φ} Γ_S(X, F), left-exactness of Γ_Φ on abelian and module sheaves, and agreement Γ_c = Γ on compact Hausdorff spaces. (4 declarations; Bredon 1997; Iversen 1986)

**Sources**: [Bredon 1997](https://doi.org/10.1007/978-1-4612-0647-7), *Sheaf Theory*; [Iversen 1986](https://doi.org/10.1007/978-3-642-82783-9), *Cohomology of Sheaves*


### Sheaf Pullback Supports, Proper Compact-Support Functoriality, and Locally Constant Witnesses

`PaperLib.Topology.Sheaves.SectionSupport.Pullback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sheaves/SectionSupport/Pullback.lean) · 14 public theorems · 6 definitions · 343 lines

This module establishes the sheaf stalk pullback isomorphism `F_{f(x)} ≅ (f⁻¹ F)_x`, computes the germ support of pulled-back global sections (`supp(f^* s) = f⁻¹(supp s)`), constructs proper pullback homomorphisms `Γ_c(Y, F) →+ Γ_c(X, f⁻¹ F)` on compactly supported sections, and provides the locally constant abelian sheaf `locallyConstantAbSheaf` together with the discrete `ℤ` finiteness characterization and strictness witness `Γ_c(ℤ, ℤ_ℤ) < Γ(ℤ, ℤ_ℤ)`.

**Main declarations**

- `TopCat.Sheaf.stalkPullbackIso`, `TopCat.Sheaf.germ_stalkPullbackIso_hom`: canonical stalk isomorphism `F_{f(x)} ≅ (f⁻¹ F)_x` intertwining germs along the pullback-pushforward adjunction unit.
- `TopCat.Sheaf.pullbackGlobalSectionsAddHom`, `TopCat.Sheaf.sectionSupport_pullbackGlobalSectionsAddHom`, `TopCat.Sheaf.globalSectionSupport_pullbackGlobalSectionsAddHom`: global-section pullback homomorphism and preimage support formula.
- `CategoryTheory.Sheaf.pullbackGlobalSectionsAddHom_mem_compactSupportedSections`, `CategoryTheory.Sheaf.pullbackCompactSupportedSectionsAddHom`: proper functoriality of `Γ_c`.
- `TopCat.locallyConstantAbSheaf`, `TopCat.locallyConstantAbStalkIso`, `TopCat.sectionSupport_locallyConstantAbSheaf`: locally constant abelian sheaf, stalk identification, and pointwise support formula.
- `CategoryTheory.Sheaf.mem_compactSupportedSections_locallyConstant_int_iff`, `CategoryTheory.Sheaf.intIndicatorZeroSection`, `CategoryTheory.Sheaf.nontrivial_compactSupportedSections_locallyConstant_int`, `CategoryTheory.Sheaf.compactSupportedSections_locallyConstant_int_lt_top`: discrete `ℤ` finiteness characterization, `[Nontrivial]` witness, and strictness `Γ_c(ℤ, ℤ_ℤ) < ⊤`.

**Literature-linked results**

- *theorem, exact match* — Exact support identity supp(f* s) = f⁻¹(supp s), preservation of compact supports under proper maps, and finiteness characterization Γ_c(ℤ, ℤ_ℤ) ⊊ Γ(ℤ, ℤ_ℤ). (4 declarations; Iversen 1986; Kashiwara & Schapira 1990)

**Sources**: [Iversen 1986](https://doi.org/10.1007/978-3-642-82783-9), *Cohomology of Sheaves*; [Kashiwara & Schapira 1990](https://doi.org/10.1007/978-3-662-02661-8), *Sheaves on Manifolds*; [Bredon 1997](https://doi.org/10.1007/978-1-4612-0647-7), *Sheaf Theory*


### Global-Section Exactness and Cohomological Acyclicity of Soft Sheaves

`PaperLib.Topology.Sheaves.SoftSheaf.Acyclicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sheaves/SoftSheaf/Acyclicity.lean) · 6 public theorems · 1 definitions · 629 lines

This module establishes global-section exactness, quotient permanence, and positive-degree sheaf cohomology vanishing for soft abelian sheaves on paracompact Hausdorff spaces, together with a negative non-softness witness on `ℝ`.

**Main declarations**

- `TopCat.Sheaf.IsSoft.surjective_app_top_of_shortExact`, `TopCat.Sheaf.IsSoft.epi_app_top_of_shortExact`, `TopCat.Sheaf.IsSoft.shortExact_map_sections_top`, `TopCat.Sheaf.IsSoft.of_shortExact_of_isSoft₁₂`: global-section exactness and quotient softness for short exact sequences on paracompact Hausdorff spaces.
- `TauCeti.Topology.subsingleton_H_succ_of_isSoft`: vanishing of positive-degree sheaf cohomology `Hⁿ⁺¹(X, F) = 0` for soft abelian sheaves on paracompact Hausdorff spaces.
- `TopCat.not_isNhdsSoft_locallyConstant_real_int`, `TopCat.not_isSoft_locallyConstant_real_int`: negative `[Nontrivial]` witnesses showing that the locally constant sheaf `ℤ_ℝ` on `ℝ` is neither neighborhood-soft nor soft.

**Literature-linked results**

- *theorem, exact match* — Global-section exactness of short exact sequences 0 → F₁ → F₂ → F₃ → 0 with F₁ soft on paracompact Hausdorff spaces, three-out-of-two quotient permanence of softness, and non-softness of ℤ_ℝ. (4 declarations; Bredon 1997; Kashiwara & Schapira 1990; Iversen 1986)

**Sources**: [Bredon 1997](https://doi.org/10.1007/978-1-4612-0647-7), *Sheaf Theory*; [Kashiwara & Schapira 1990](https://doi.org/10.1007/978-3-662-02661-8), *Sheaves on Manifolds*; [Iversen 1986](https://doi.org/10.1007/978-3-642-82783-9), *Cohomology of Sheaves*


### Soft and Neighborhood-Soft Sheaves

`PaperLib.Topology.Sheaves.SoftSheaf.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sheaves/SoftSheaf/Basic.lean) · 14 public theorems · 3 definitions · 715 lines

This module develops soft sheaves (`TopCat.Sheaf.IsSoft`) and neighborhood-soft presheaves and sheaves (`TopCat.Presheaf.IsNhdsSoft`, `TopCat.Sheaf.IsNhdsSoft`), permanence under closed-embedding pullback, and the equivalence of softness and neighborhood-softness on paracompact Hausdorff spaces.

**Main declarations**

- `TopCat.Sheaf.IsSoft`, `TopCat.Sheaf.isSoft_iff`, `TopCat.Sheaf.IsSoft.of_iso`, `TopCat.Sheaf.isSoft_congr`, `TopCat.Sheaf.IsSoft.pullback_of_isClosedEmbedding`, `TopCat.Sheaf.isSoft_pullback_closedInclusion`, `TopCat.Sheaf.isSoft_iff_surjective_pullbackGlobalSectionsAddHom`: soft sheaves, invariance under isomorphism, and permanence under closed-embedding inverse image.
- `TopCat.Presheaf.IsNhdsSoft`, `TopCat.Presheaf.isNhdsSoft_iff`, `TopCat.Presheaf.IsNhdsSoft.of_iso`, `TopCat.Presheaf.isNhdsSoft_congr`, `TopCat.Sheaf.IsNhdsSoft`, `TopCat.Sheaf.IsNhdsSoft.of_iso`: neighborhood-soft presheaves and sheaves.
- `TopCat.Presheaf.IsFlasque.isNhdsSoft`, `TopCat.Sheaf.IsFlasque.isSoft`: flasque implies neighborhood-soft unconditionally and soft on paracompact Hausdorff spaces.
- `TopCat.Sheaf.exists_open_extension_of_locally_represented`, `TopCat.Sheaf.IsSoft.isNhdsSoft`, `TopCat.Sheaf.IsNhdsSoft.isSoft`, `TopCat.Sheaf.isSoft_iff_isNhdsSoft`: open-neighborhood extension of locally represented germs over closed sets and equivalence of softness and neighborhood-softness on paracompact Hausdorff spaces.

**Literature-linked results**

- *theorem, exact match* — Pullback permanence of softness along closed embeddings, implication flasque ⇒ soft ⇒ neighborhood-soft, and equivalence IsSoft ↔ IsNhdsSoft on paracompact Hausdorff spaces. (4 declarations; Bredon 1997; Kashiwara & Schapira 1990)

**Sources**: [Bredon 1997](https://doi.org/10.1007/978-1-4612-0647-7), *Sheaf Theory*; [Kashiwara & Schapira 1990](https://doi.org/10.1007/978-3-662-02661-8), *Sheaves on Manifolds*; [Iversen 1986](https://doi.org/10.1007/978-3-642-82783-9), *Cohomology of Sheaves*


### Zariski Topological Spaces and Point Generization Loci

`PaperLib.Topology.Sheaves.ZariskiSpace.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sheaves/ZariskiSpace/Basic.lean) · 25 public theorems · 5 definitions · 549 lines

This module defines Zariski topological spaces (`PaperLib.TopologicalSpace.IsZariskiSpace`), namely Noetherian sober spaces (`NoetherianSpace`, `QuasiSober`, `T0Space`), develops their invariance under homeomorphisms and inheritance by open and closed subspaces alongside the instance on `PrimeSpectrum R` for any Noetherian commutative semiring `R`, studies the point generization locus `PaperLib.TopologicalSpace.generizationLocus p`, and establishes Grothendieck's local point-sheaf properties on `X_p := TopCat.of ↥(generizationLocus p)`:

1. Every open neighborhood of `p₀ := ⟨p, _⟩` in `X_p` equals `⊤` (`Unique (OpenNhds p₀)`).
2. Global sections `G(⊤)` of any sheaf `G` on `X_p` identify naturally with the stalk `G.presheaf.stalk p₀` (`PaperLib.TopologicalSpace.globalSectionsAddEquivStalk`).
3. The global sections functor `Sheaf.Γ` on `X_p` is exact (`PreservesFiniteColimits`), and sheaf cohomology vanishes in every positive degree (`Subsingleton (Sheaf.H G (i + 1))`).
4. Concrete `[Nontrivial]` positive, non-`$T_1$`, and axiom-independence witnesses on `PrimeSpectrum ℤ`, `ℝ`, `CofiniteTopology ℕ`, and the indiscrete two-point space.

**Main declarations**

- `PaperLib.TopologicalSpace.IsZariskiSpace`, `PaperLib.TopologicalSpace.isZariskiSpace_def`, `PaperLib.TopologicalSpace.isZariskiSpace_iff`: Noetherian sober topological spaces.
- `PaperLib.Homeomorph.isZariskiSpace_iff`, `PaperLib.IsClosed.isZariskiSpace`, `PaperLib.IsOpen.isZariskiSpace`, `PaperLib.PrimeSpectrum.instIsZariskiSpace`: permanence under homeomorphisms, closed/open subspaces, and Noetherian prime spectra.
- `PaperLib.TopologicalSpace.generizationLocus`, `PaperLib.TopologicalSpace.generizationLocus_def`, `PaperLib.TopologicalSpace.generizationLocus_eq_nhdsKer`, `PaperLib.TopologicalSpace.mem_generizationLocus_iff`, `PaperLib.TopologicalSpace.mem_generizationLocus_iff_specializes`, `PaperLib.TopologicalSpace.mem_generizationLocus_self`, `PaperLib.TopologicalSpace.stableUnderGeneralization_generizationLocus`, `PaperLib.TopologicalSpace.isClosed_singleton_generizationLocus`: point generization loci.
- `PaperLib.TopologicalSpace.openNhds_eq_top_of_mem_generizationLocus`, `PaperLib.TopologicalSpace.instUniqueOpenNhdsGenerizationLocus`, `PaperLib.TopologicalSpace.isIso_germ_top_generizationLocus`, `PaperLib.TopologicalSpace.globalSectionsIsoStalk`, `PaperLib.TopologicalSpace.globalSectionsNatIsoStalk`, `PaperLib.TopologicalSpace.globalSectionsAddEquivStalk`, `PaperLib.TopologicalSpace.preservesFiniteColimits_gamma_generizationLocus`, `PaperLib.TopologicalSpace.subsingleton_sheafH_succ_generizationLocus`: focal-point neighborhood uniqueness, natural stalk identification of global sections, exactness of `Γ`, and positive-degree cohomology vanishing on `X_p`.
- `PaperLib.TopologicalSpace.exists_nontrivial_isZariskiSpace_not_t1Space`, `PaperLib.TopologicalSpace.exists_nontrivial_sober_not_isZariskiSpace`, `PaperLib.TopologicalSpace.exists_nontrivial_noetherian_t0_not_isZariskiSpace`, `PaperLib.TopologicalSpace.exists_nontrivial_noetherian_quasiSober_not_isZariskiSpace`: `[Nontrivial]` witnesses and independence of the three defining axioms.

**Literature-linked results**

- *theorem, exact match* — Defines Zariski spaces (Noetherian sober topological spaces), point generization loci (localizations), and the natural isomorphism Γ(Gen(x), ℱ) ≅ ℱ_x. (5 declarations; Hartshorne 1977; Hochster 1969; Grothendieck 1967)
- *theorem, exact match* — Proves heredity of Zariski spaces to open/closed subsets, the Noetherian PrimeSpectrum instance, exactness of global sections on generization loci, and vanishing of higher sheaf cohomology H^q(Gen(x), ℱ) for q ≥ 1. (7 declarations; Hartshorne 1977; Hochster 1969; Grothendieck 1967)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Hochster 1969](https://doi.org/10.1090/s0002-9947-1969-0251026-x), *Prime ideal structure in commutative rings*; [Grothendieck 1967](https://doi.org/10.1007/bfb0073971), *Local Cohomology*; [Bredon 1997](https://doi.org/10.1007/978-1-4612-0647-7), *Sheaf Theory*


### Pullback Along Generalization-Stable Subsets and Grothendieck's Local Point-Excision Theorem

`PaperLib.Topology.Sheaves.ZariskiSpace.PointExcision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sheaves/ZariskiSpace/PointExcision.lean) · 10 public theorems · 6 definitions · 1,333 lines

This module develops Grothendieck's local point-excision theory for sheaves of abelian groups on quasi-sober Noetherian spaces (and in particular Zariski spaces):

1. **Sheaf and flasque permanence under generalization-stable pullback**: for a quasi-sober Noetherian space `X` and any subset `Y ⊆ X` stable under generalization (`StableUnderGeneralization Y`) with subspace inclusion `j : TopCat.of Y ⟶ X`, the presheaf pullback `(TopCat.Presheaf.pullback AddCommGrpCat.{u} j).obj F.obj` of any abelian sheaf `F` on `X` is already a sheaf (`PaperLib.TopCat.Sheaf.isSheaf_presheafPullback_of_stableUnderGeneralization`), and sheaf pullback preserves flasqueness (`PaperLib.TopCat.Sheaf.isFlasque_sheafPullback_of_stableUnderGeneralization`).
2. **Point-excision on supported sections**: for a closed point `p : X` (`hp : IsClosed ({p} : Set X)`) with generization locus `Y := PaperLib.TopologicalSpace.generizationLocus p` and focal point `p₀ := ⟨p, mem_generizationLocus_self p⟩`, pulling back global sections identifies `F.supportedSections ⟨{p}, hp⟩ ⊤` naturally with `((TopCat.Sheaf.pullback AddCommGrpCat.{u} j).obj F).supportedSections ⟨{p₀}, ...⟩ ⊤` (`PaperLib.CategoryTheory.Sheaf.supportedSectionsPointAddEquiv`, `PaperLib.CategoryTheory.Sheaf.supportedSectionsPointNatIso`).
3. **Point-excision on local cohomology**: using an injective resolution `I^•` of `F` on `X` and its flasque pullback `j⁻¹ I^•` on `X_p`, cohomology with point support identifies with local cohomology at `p₀` on `X_p` in every degree `i : ℕ` (`PaperLib.CategoryTheory.Sheaf.supportedHPointAddEquiv`).
4. **Disjoint closed union and finite closed-point vanishing**: `PaperLib.CategoryTheory.Sheaf.subsingleton_supportedH_sup_of_disjoint` and `PaperLib.CategoryTheory.Sheaf.subsingleton_supportedH_finset_of_closedPoints`, together with a concrete `[Nontrivial]` point-excision witness on `PrimeSpectrum ℤ`.

**Main declarations**

- `PaperLib.TopCat.Sheaf.isSheaf_presheafPullback_of_stableUnderGeneralization`: presheaf pullback along a generalization-stable subset of a quasi-sober Noetherian space is already a sheaf.
- `PaperLib.TopCat.Sheaf.isFlasque_sheafPullback_of_stableUnderGeneralization`: sheaf pullback along a generalization-stable subset of a quasi-sober Noetherian space preserves flasqueness.
- `PaperLib.CategoryTheory.Sheaf.supportedSectionsPointAddEquiv`, `PaperLib.CategoryTheory.Sheaf.supportedSectionsPointNatIso`: natural point-excision isomorphism on sections supported at a closed point.
- `PaperLib.CategoryTheory.Sheaf.supportedHPointAddEquiv`: Grothendieck's local point-excision isomorphism $H^i_{\{p\}}(X, F) \simeq H^i_{\{p_0\}}(X_p, j^{-1} F)$ for all $i \in \mathbb{N}$.
- `PaperLib.CategoryTheory.Sheaf.subsingleton_supportedH_sup_of_disjoint`, `PaperLib.CategoryTheory.Sheaf.subsingleton_supportedH_finset_of_closedPoints`: vanishing of supported cohomology on disjoint closed unions and finite sets of closed points.

**Literature-linked results**

- *theorem, exact match* — Defines Grothendieck's local point-excision isomorphisms Γ_{ {x} }(X, ℱ) ≅ Γ_{ {x} }(Gen(x), ℱ) and H^q_{ {x} }(X, ℱ) ≅ H^q_{ {x} }(Gen(x), ℱ). (3 declarations; Grothendieck 1967; Iversen 1986; Bredon 1997)
- *theorem, exact match* — Proves preservation of sheaves and flasque sheaves under pullback to generalization-stable subsets, bijection of point-supported sections, and excision vanishing of local cohomology on disjoint/finite point sets. (6 declarations; Grothendieck 1967; Iversen 1986; Bredon 1997)

**Sources**: [Grothendieck 1967](https://doi.org/10.1007/bfb0073971), *Local Cohomology*; [Iversen 1986](https://doi.org/10.1007/978-3-642-82783-9), *Cohomology of Sheaves*; [Bredon 1997](https://doi.org/10.1007/978-1-4612-0647-7), *Sheaf Theory*


