# Frame

Area `PaperLib.Order.Frame` of DeepMind's PaperLib: 30 modules, 2,233 public theorems, 506 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ClosedJoin` | 75 | Weak Subfitness and Joins of Closed Sublocales |
| `CompactRegular` | 30 | Compact Regular Frames and Localic Dualities |
| `CompletelyRegularIdeal` | 37 | Completely Regular Ideals and Coreflectivity of Compact Regular Frames |
| `ConvergenceFrame` | 42 | Pointfree Convergence Frames |
| `ConvergenceFramePoints` | 28 | Point Spaces of Convergence Frames and the Powerset Adjunction |
| `CountableSpatial` | 2 | Spatiality of Countable Frames |
| `ExtremallyDisconnected` | 70 | Sublocale Closure, Fitting, Isolated Points, and Extremally Disconnected Frames |
| `GeneratorPresentation` | 53 | Free Frames, Frame Expressions, and Frame Presentations |
| `InducedSublocale` | 26 | Induced Spatial Sublocales and $T_D$ Spaces |
| `LocalHomeomorph` | 92 | Étale Slices, Localic Local Homeomorphisms, and Pullback Preservation |
| `Metric` | 79 | Pre-Metric and Metric Frames via Diameters, Discrete Families, and Extended-Metric Open Frames |
| `Nucleus` | 108 | Canonical Nuclei, Sublocales, Isbell's Density Theorem, and Boolean Sublocales |
| `OverlapAlgebra/Basic` | 84 | Generated Sublocales, Overt Locales, and Overlap Algebras |
| `OverlapAlgebra/StronglyDense` | 114 | Strongly Dense Sublocales, Weak-Regular Cores, and Boolean Obstructions |
| `PartialFrame/Congruence` | 126 | Congruence Frames of Partial Frames |
| `PartialFrame/Embedding` | 21 | Embedding of the Free Frame into the Congruence Frame |
| `PartialFrame/FreeFrame` | 105 | $\mathcal{S}$-Ideals, Free Frames, and $\mathcal{S}$-Lindelöf Elements |
| `PartialFrame/Selection` | 103 | Selection Functions and Partial Frames |
| `Point` | 82 | Localic Points, Completely Prime Filters, Spatial Frames, and Sober Duality |
| `PosetSite` | 142 | Grothendieck Topologies on Inf-Semilattices, `j`-Ideal Frames, and Spectral Spaces |
| `PreframeCoverage` | 47 | Join-Semilattice Free Frames, Preframes, and the Preframe Coverage Theorem |
| `Presentation` | 102 | Free Frames, Frame Congruences, Presentations, and Free-Frame Coproducts |
| `Regular` | 67 | Rather-Below Separation, Way-Below Continuity, Ideal Frames, and Stone–Coherent Duality |
| `Semiframe/Basic` | 88 | Semiframes, Compatibility Calculus, and Morphisms |
| `Semiframe/Semifilter` | 155 | Semifilters, Abstract Points, Compatibility Systems, Regularity, and Straddling |
| `SmallJoinFrame/Adjoint` | 24 | Predicative Posetal Adjoint Functor Theorem and Heyting Implication |
| `SmallJoinFrame/Basic` | 61 | Predicative Small-Join Frames and Frame Homomorphisms |
| `SmallJoinFrame/Basis` | 53 | Bases, Directed Families, Way-Below, Well-Inside, Spectral and Stone Small-Join Frames |
| `Subframe` | 106 | Right Adjoints of Frame Homomorphisms and Subframes |
| `Ultraparacompact` | 111 | Zero-Dimensional Frames, Ultraparacompact Locales, and Grothendieck Boolean Duality |

### Weak Subfitness and Joins of Closed Sublocales

`PaperLib.Order.Frame.ClosedJoin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Frame/ClosedJoin.lean) · 75 public theorems · 11 definitions · 914 lines

This module develops weak subfitness for frames (`Order.IsWeaklySubfitFrame`) and the Picado–Pultr characterization of pseudocomplements and coframeness in weakly subfit frames, order-isomorphism transport of sublocales (`OrderIso.sublocaleCongr`), the complete lattice and frame of joins of closed sublocales (`Sublocale.ClosedJoin L`), and the Picado–Pultr–Tozzi theorem identifying when `Sublocale.ClosedJoin L` is Boolean and coincides with the Booleanization of `(Sublocale L)ᵒᵈ`.

**Main declarations**

- `Order.IsWeaklySubfitFrame`, `Order.isWeaklySubfitFrame_iff`, `Order.IsWeaklySubfitFrame.exists_ne_top_sup_eq_top_of_ne_bot`, `Order.IsSubfitFrame.toIsWeaklySubfitFrame`, `Order.IsWeaklySubfitFrame.of_forall_sup_compl_eq_top`: weakly subfit frames and their implications.
- `Order.IsWeaklySubfitFrame.compl_eq_sInf`, `Order.IsWeaklySubfitFrame.sup_compl_eq_top_of_forall_iInf_sup_le`, `Order.IsWeaklySubfitFrame.sup_compl_eq_top_of_coframeMinimalAxioms`, `Order.IsWeaklySubfitFrame.toCompleteBooleanAlgebraOfCoframeMinimalAxioms`, `Order.IsWeaklySubfitFrame.toCompleteBooleanAlgebra`: Picado–Pultr pseudocomplement formula in weakly subfit frames and Booleanness when the frame is additionally a coframe.
- `OrderIso.isSubfitFrame_iff`, `OrderIso.isWeaklySubfitFrame_iff`, `OrderIso.sublocaleCongr`, `OrderIso.closedJoinCongr`: order-isomorphism transfer of (weak) subfitness and induced isomorphisms on `Sublocale` and `Sublocale.ClosedJoin`.
- `Sublocale.mem_sSup_iff`, `Sublocale.mem_iSup_iff`, `Sublocale.IsClosedJoin`, `Sublocale.ClosedJoin`, `Sublocale.ClosedJoin.closed`, `Sublocale.ClosedJoin.instCompleteLattice`, `Sublocale.ClosedJoin.instFrame`: arbitrary sublocale joins, joins of closed sublocales, and the Picado–Pultr–Tozzi theorem proving `Sublocale.ClosedJoin L` is always a frame.
- `Order.isSubfitFrame_iff_closedJoin_boolean`, `Order.isSubfitFrame_iff_forall_isClosedJoin_iff_isRegular`, `Sublocale.ClosedJoin.orderDualOrderIsoRegular`, `Sublocale.ClosedJoin.toCompleteBooleanAlgebra`: equivalence between subfitness of `L`, Booleanness of `ClosedJoin L`, and coincidence of `(ClosedJoin L)ᵒᵈ` with the Booleanization `Heyting.Regular (Sublocale L)ᵒᵈ`.
- `Order.isWeaklySubfitFrame_bool`, `Order.not_isWeaklySubfitFrame_fin_three`, `Sublocale.ClosedJoin.sup_compl_eq_top_bool`, `Sublocale.ClosedJoin.exists_sup_compl_ne_top_fin_three`: concrete `[Nontrivial]` positive and negative witnesses on `Bool` and `Fin 3`.

**Literature-linked results**

- *theorem, exact match* — Picado–Pultr pseudocomplement formula in weakly subfit frames and collapse of weakly subfit coframes to Boolean algebras. (2 declarations; Picado & Pultr 2016)
- *theorem, exact match* — Picado–Pultr–Tozzi theorem characterizing subfitness via Booleanness / Booleanization of S_c(L). (2 declarations; Picado, Pultr & Tozzi 2019)

**Sources**: [Picado & Pultr 2016](https://doi.org/10.1007/s10485-016-9452-0), *New Aspects of Subfitness in Frames and Spaces*; [Picado, Pultr & Tozzi 2019](https://openalex.org/W7001367500), *Joins of closed sublocales*; [Ball, Moshier & Pultr 2020](https://doi.org/10.1007/s10485-020-09593-y), *Exact Filters and Joins of Closed Sublocales*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*


### Compact Regular Frames and Localic Dualities

`PaperLib.Order.Frame.CompactRegular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Frame/CompactRegular.lean) · 30 public theorems · 27 definitions · 785 lines

Develops compact frames `Order.IsCompactFrame`, closure properties of regular elements `Order.IsRegularElement`, spatiality and compact Hausdorff spectra `Locale.PT L` for compact regular frames, and the full subcategories and dual equivalences `Locale.SobCat ≌ Locale.SFrmCatᵒᵖ`, `Locale.KSobCat ≌ Locale.KSFrmCatᵒᵖ`, and `CompHaus ≌ Locale.KRFrmCatᵒᵖ`.

**Main declarations**

- `Order.IsCompactFrame`, `Order.isCompactFrame_iff_exists_finset_sup_eq_top`, `TopologicalSpace.Opens.isCompactFrame_iff_compactSpace`: compact frames, finite-subcover characterization, and topological correspondence.
- `Order.IsRegularElement`, `Order.IsRegularElement.inf`, `Order.isRegularElement_sSup`: regular elements and their closure under finite meets and arbitrary joins.
- `Order.Ideal.exists_isPrime_le_notMem`, `Order.IsCompactFrame.isSpatial_of_isRegularFrame`, `Locale.PT.t2Space_of_isRegularFrame`, `Locale.PT.compactSpace_of_isCompactFrame_of_isSpatial`: Zorn prime-ideal separation, spatiality of compact regular frames, and Hausdorff/compactness of localic spectra.
- `Locale.SobCat`, `Locale.KSobCat`, `Locale.SFrmCat`, `Locale.KSFrmCat`, `Locale.KRFrmCat`, `Locale.sobEquivSFrmOp`, `Locale.kSobEquivKSFrmOp`, `Locale.compHausEquivKRFrmOp`: sober/compact-sober/compact-Hausdorff and spatial/compact-spatial/compact-regular frame dual equivalences.

**Literature-linked results**

- *theorem, exact match* — Spatiality of compact regular frames, sober–spatial duality, and Stone–Isbell duality CompHaus ≌ KRFrmᵒᵖ. (5 declarations; Johnstone 1982)

**Sources**: Johnstone 1982, *Stone Spaces*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*


### Completely Regular Ideals and Coreflectivity of Compact Regular Frames

`PaperLib.Order.Frame.CompletelyRegularIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Frame/CompletelyRegularIdeal.lean) · 37 public theorems · 10 definitions · 922 lines

Defines the completely below relation `Order.CompletelyBelow`, proves Urysohn's lemma in compact regular frames (`Order.RatherBelow.completelyBelow`), constructs the compact regular frame of completely regular ideals `Order.CompletelyRegularIdeal L`, proves its universal property (`Order.CompletelyRegularIdeal.liftCompactRegular`, `Order.CompletelyRegularIdeal.liftCompactRegular_unique`), and establishes Banaschewski--Mulvey coreflectivity of compact regular frames inside `Frm` (`Locale.instCoreflectiveKRFrm`).

**Main declarations**

- `Order.CompletelyBelow`, `Order.RatherBelow.completelyBelow`: rational Urysohn interpolation relation and Urysohn's lemma for compact regular frames.
- `Order.CompletelyRegularIdeal`, `Order.CompletelyRegularIdeal.instOrderFrame`, `Order.CompletelyRegularIdeal.instIsCompactFrame`, `Order.CompletelyRegularIdeal.instIsRegularFrame`: completely regular ideal completion and its compact regular frame structure.
- `Order.CompletelyRegularIdeal.counitHom`, `Order.CompletelyRegularIdeal.liftCompactRegular`, `Order.CompletelyRegularIdeal.counitHom_comp_liftCompactRegular`, `Order.CompletelyRegularIdeal.liftCompactRegular_unique`: counit and universal property of the completely regular ideal frame.
- `Locale.krFrmCoreflector`, `Locale.krFrmCoreflectionAdj`, `Locale.instCoreflectiveKRFrm`: Banaschewski--Mulvey coreflectivity `KRFrmCat ⥤ Frm`.

**Literature-linked results**

- *theorem, exact match* — Point-free Urysohn lemma and Banaschewski–Mulvey coreflection of frames into compact regular frames (localic Stone–Čech compactification). (5 declarations; Banaschewski & Mulvey 1984)

**Sources**: [Banaschewski & Mulvey 1984](https://doi.org/10.1016/0022-4049(84)90001-x), *Stone-Čech compactification of locales II*; Johnstone 1982, *Stone Spaces*


### Pointfree Convergence Frames

`PaperLib.Order.Frame.ConvergenceFrame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Frame/ConvergenceFrame.lean) · 42 public theorems · 14 definitions · 569 lines

This module develops pointfree convergence frames `Order.ConvergenceFrame L` on a frame `L`, adherence operators `adhSet`, `adhFilter`, and `adhElem`, double-negation regularity `IsDoubleStarRegular`, centeredness `IsCentered`, closed elements `IsClosed`, continuous frame homomorphisms `IsContinuous` / `ContinuousHom`, the concrete category `CategoryTheory.ConvergenceFrameCat`, and separation witnesses on `TopologicalSpace.Opens ℝ`.

**Main declarations**

- `Order.ConvergenceFrame`, `Order.ConvergenceFrame.ext`, `Order.ConvergenceFrame.lim_mono`: convergence frames and monotonicity of limits.
- `Order.ConvergenceFrame.adhSet`, `Order.ConvergenceFrame.adhFilter`, `Order.ConvergenceFrame.adhElem`, `Order.ConvergenceFrame.adhFilter_eq_iSup_mesh`, `Order.ConvergenceFrame.adhFilter_eq_iSup_le`, `Order.ConvergenceFrame.adhFilter_eq_iSup_isMaximal`, `Order.ConvergenceFrame.adhFilter_isMaximal`, `Order.ConvergenceFrame.lim_le_adhFilter`, `Order.ConvergenceFrame.adhFilter_mono`, `Order.ConvergenceFrame.adhElem_bot`, `Order.ConvergenceFrame.adhElem_eq_adhFilter`, `Order.ConvergenceFrame.adhElem_eq_iSup_isMaximal`, `Order.ConvergenceFrame.adhElem_mono`: adherence operators and maximal-filter formulas.
- `Order.ConvergenceFrame.IsDoubleStarRegular`, `Order.ConvergenceFrame.lim_doubleStar_le`, `Order.ConvergenceFrame.isDoubleStarRegular_of_completeBooleanAlgebra`, `Order.ConvergenceFrame.IsCentered`, `Order.ConvergenceFrame.IsClosed`, `Order.ConvergenceFrame.isClosed_iff_adhElem_le`: regularity, centeredness, and closed elements.
- `Order.ConvergenceFrame.IsContinuous`, `Order.ConvergenceFrame.isContinuous_id`, `Order.ConvergenceFrame.IsContinuous.comp`, `Order.ConvergenceFrame.ContinuousHom`, `CategoryTheory.ConvergenceFrameCat`: continuous frame homomorphisms and the concrete category of convergence frames.
- `Order.ConvergenceFrame.maximalTopFrame`, `Order.ConvergenceFrame.isCentered_maximalTopFrame`, `Order.ConvergenceFrame.exists_isCentered_not_isDoubleStarRegular_opens_real`, `Order.ConvergenceFrame.exists_not_isDoubleStarRegular_opens_real`, `Order.ConvergenceFrame.exists_isDoubleStarRegular_not_isCentered_opens_real`, `Order.ConvergenceFrame.exists_not_isCentered_opens_real`: separation witnesses on `TopologicalSpace.Opens ℝ`.

**Literature-linked results**

- *theorem, close match* — Maximal-filter and meshing characterizations of adherence and closed elements in convergence frames. (4 declarations; Goubault-Larrecq & Mynard 2018)

**Sources**: [Goubault-Larrecq & Mynard 2018](https://arxiv.org/abs/1807.03226), *Convergence without points*; [Mynard 2021](https://doi.org/10.25071/06x85t90), *Approach theory and pointfree convergence*; [Beattie & Butzmann 2002](https://doi.org/10.1007/978-94-015-9942-9), *Convergence Structures and Applications to Functional Analysis*


### Point Spaces of Convergence Frames and the Powerset Adjunction

`PaperLib.Order.Frame.ConvergenceFramePoints` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Frame/ConvergenceFramePoints.lean) · 28 public theorems · 8 definitions · 534 lines

This module develops the points functor `pt` on convergence frames (`Order.ConvergenceFrame.Point`, `Order.ConvergenceFrame.circFilter`, `Order.ConvergenceFrame.ptLimit`, `Order.ConvergenceFrame.ptMap`), the powerset convergence frame functor `P` (`Order.ConvergenceFrame.preimageFrameHom`, `Order.ConvergenceFrame.powersetFrame`), the adjunction `P ⊣ pt` between Kent convergence spaces and the dual category of convergence frames (`Order.ConvergenceFrame.powersetHomEquivContinuous`), the unit convergence isomorphism `pt (P X) ≅ X` (`Order.ConvergenceFrame.ptPowersetEquiv`, `Order.ConvergenceFrame.isInitial_ptPowersetEquiv`), and a separation witness on `TopologicalSpace.Opens ℝ`.

**Main definitions**

- `Order.ConvergenceFrame.Point`: points of a convergence frame `C`, consisting of locale points `φ : Locale.PT L` satisfying the centeredness condition `φ (C.lim (Order.ProperPFilter.ofFrameHom φ))`.
- `Order.ConvergenceFrame.circFilter`: dual proper filter `F^∘` on `L` associated to a proper filter `F` on `Point C`.
- `Order.ConvergenceFrame.ptLimit`: Kent convergence limit operator on `Point C`.
- `Order.ConvergenceFrame.ptMap`: contravariant action of a continuous frame homomorphism on points.
- `Order.ConvergenceFrame.preimageFrameHom`, `Order.ConvergenceFrame.powersetFrame`: preimage frame homomorphism and the powerset convergence frame functor `P` on preconvergence spaces.
- `Order.ConvergenceFrame.powersetHomEquivContinuous`: natural bijection between continuous frame homomorphisms `C → P(X)` and continuous maps `X → pt(C)`.
- `Order.ConvergenceFrame.ptPowersetEquiv`: canonical bijection `pt (P X) ≃ X` for a Kent convergence space `(X, L_X)`.

**Main results**

- `Order.ConvergenceFrame.isKentSpace_ptLimit`: `(Point C, C.ptLimit)` is always a Kent convergence space.
- `Order.ConvergenceFrame.isContinuous_ptMap`, `Order.ConvergenceFrame.ptMap_id`, `Order.ConvergenceFrame.ptMap_comp`: functoriality and convergence continuity of `ptMap`.
- `Order.ConvergenceFrame.isDoubleStarRegular_powersetFrame`, `Order.ConvergenceFrame.isCentered_powersetFrame_iff`, `Order.ConvergenceFrame.isClosed_powersetFrame_iff`, `Order.ConvergenceFrame.isContinuous_powersetFrame_iff`: structural properties of `powersetFrame`.
- `Order.ConvergenceFrame.isInitial_ptPowersetEquiv`, `Order.ConvergenceFrame.isInitial_ptPowersetEquiv_symm`: `ptPowersetEquiv` is an initial convergence isomorphism `pt (P X) ≅ X` in Kent convergence spaces.
- `Order.ConvergenceFrame.exists_localePoint_notMem_point_opens_real`: separation witness showing that `Locale.localePointOfSpacePoint ℝ 0` need not lie in `Point`.

**Literature-linked results**

- *theorem, exact match* — Adjunction P ⊣ pt between Kent convergence spaces and dual convergence frames and unit isomorphism pt(P X) ≅ X. (5 declarations; Goubault-Larrecq & Mynard 2018)

**Sources**: [Goubault-Larrecq & Mynard 2018](https://arxiv.org/abs/1807.03226), *Convergence without points*; [Kent 1964](https://doi.org/10.4064/fm-54-2-125-133), *Convergence functions and their related topologies*


### Spatiality of Countable Frames

`PaperLib.Order.Frame.CountableSpatial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Frame/CountableSpatial.lean) · 2 public theorems · 7 definitions · 305 lines

This module proves, under standard Lean axioms, that every countable frame is spatial (`Order.instIsSpatialOfCountable`), following Marcel Erné's binary-splitting argument: if two elements `u` and `v` satisfy `¬ u ≤ v` and cannot be separated by any localic point `ξ : Locale.PT L`, then iterative Heyting-implication splitting builds a binary tree whose prefix-free branches inject `ℕ → Bool` into `L`, contradicting countability.

**Main results**

- `Order.instIsSpatialOfCountable`: every countable frame `L` is spatial (`Order.IsSpatial L`).
- `Order.isSpatial_bool`, `Order.isSpatial_fin_three`: finite spatial-frame witnesses on `Bool` and `Fin 3`.

**Literature-linked results**

- *theorem, exact match* — Erné's theorem that every countable frame is spatial. (1 declaration; Erné 2019)

**Sources**: [Erné 2019](https://doi.org/10.23638/lmcs-15(1:23)2019), *Web spaces and worldwide web spaces: topological aspects of domain theory*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*


### Sublocale Closure, Fitting, Isolated Points, and Extremally Disconnected Frames

`PaperLib.Order.Frame.ExtremallyDisconnected` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Frame/ExtremallyDisconnected.lean) · 70 public theorems · 10 definitions · 929 lines

In the coframe `Sublocale L` of a frame `L` (`[Order.Frame L]`), intersecting all closed supersets of a sublocale `S` defines its localic closure `Sublocale.closure S`, while intersecting all open supersets of `S` defines its fitting `Sublocale.fitting S` (`Sublocale.IsFitted`). Simultaneously, codense sublocales `Sublocale.codenseSublocale p` attached to meet-prime elements `p : L` have two-element carriers `{⊤, p}`, enabling point-free formulations of isolated localic points (`Order.IsIsolatedPoint`, `Locale.PT.IsIsolated`, `Order.HasNoIsolatedPoints`) and extremally disconnected (De Morgan) frames (`Order.IsExtremallyDisconnectedFrame`).

**Main declarations**

- `Nucleus.openNucleus_inf`, `Sublocale.closedSublocale_sSup`, `Sublocale.closedSublocale_iSup`, `Sublocale.closedSublocale_inf_eq_sup`, `Sublocale.openSublocale_sSup`, `Sublocale.openSublocale_iSup`, `Sublocale.openSublocale_inf`, `Sublocale.toNucleus_himp_eq`, `Sublocale.restrict_coe_himp_eq`: coframe join/meet laws for closed and open sublocales and Heyting implication invariance along nuclei.
- `Sublocale.closure`, `Sublocale.closure_eq_closedSublocale_sInf`, `Sublocale.closure_eq_closedSublocale_toNucleus_bot`, `Sublocale.closure_openSublocale`, `Sublocale.closure_eq_top_iff_isDense`, `Sublocale.IsDense.coe_compl`, `Sublocale.IsDense.sInf`, `Sublocale.IsDense.iInf`: localic closure of sublocales and characterizations of density.
- `Sublocale.fitting`, `Sublocale.IsFitted`, `Sublocale.isFitted_iff_exists_sInf_openSublocale`, `Sublocale.isFitted_openSublocale`, `Sublocale.IsFitted.sInf`, `Sublocale.IsFitted.iInf`, `Sublocale.isFitted_fitting`, `Sublocale.fitting_idem`: fitting hull of sublocales and fitted sublocales.
- `FrameHom.IsDense`, `FrameHom.IsNearlyOpen`, `FrameHom.IsDense.isNearlyOpen_of_surjective`, `Sublocale.isDense_restrict_iff`, `Sublocale.IsDense.isNearlyOpen_restrict`, `Sublocale.ptOrderIsoPrimeMem`, `Sublocale.isEmpty_pt_iff`: dense and nearly open frame homomorphisms and order isomorphism between `Locale.PT S` and `{p : L // InfPrime p ∧ p ∈ S}ᵒᵈ`.
- `Sublocale.coe_codenseSublocale_of_infPrime`, `Sublocale.infPrime_iff_coe_codenseSublocale`, `Sublocale.infPrime_mem_openSublocale_iff`, `Order.IsIsolatedPoint`, `Locale.PT.IsIsolated`, `Order.HasNoIsolatedPoints`, `Order.instHasNoIsolatedPointsOfIsEmptyPT`, `TopologicalSpace.Opens.isIsolatedPoint_primeElement_of_isOpen_singleton`, `TopologicalSpace.Opens.hasNoIsolatedPoints_iff_perfectSpace`, `TopologicalSpace.Opens.instHasNoIsolatedPoints`: two-element codense sublocales of meet-primes, meet-prime membership in open sublocales, isolated localic points, absence of isolated points on pointless frames, and equivalence with `PerfectSpace X` for `T₀` spaces.
- `Order.IsExtremallyDisconnectedFrame`, `Order.isExtremallyDisconnectedFrame_iff_compl_sup_compl_compl`, `Order.isExtremallyDisconnectedFrame_iff_closure_openSublocale_eq_compl_compl`, `Order.isExtremallyDisconnectedFrame_iff_forall_exists_closure_openSublocale_eq`, `Order.instIsExtremallyDisconnectedFrameOfCompleteBooleanAlgebra`, `TopologicalSpace.Opens.isExtremallyDisconnectedFrame_iff`, `TopologicalSpace.Opens.instIsExtremallyDisconnectedFrame`: extremally disconnected frames, their algebraic and sublocale-closure characterizations, and topological conservativity.
- `Order.instIsExtremallyDisconnectedFrameFinThree`, `TopologicalSpace.Opens.not_isExtremallyDisconnectedFrame_real`, `Sublocale.not_isFitted_closedSublocale_one_fin_three`, `TopologicalSpace.Opens.hasNoIsolatedPoints_real`, `Order.not_hasNoIsolatedPoints_bool`: concrete `[Nontrivial]` witnesses on `Fin 3`, `TopologicalSpace.Opens ℝ`, and `Bool`.

**Literature-linked results**

- *theorem, exact match* — Equivalence between De Morgan law, openness of closures of open sublocales, and topological extremal disconnectedness. (3 declarations; Johnstone 1979)
- *theorem, close match* — Localic closure, fitted sublocales, nearly open dense morphisms, and isolated localic points. (5 declarations; Picado & Pultr 2012)

**Sources**: [Johnstone 1979](https://doi.org/10.1007/bfb0061829), *Conditions related to de Morgan's law*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; [Simmons 1978](https://doi.org/10.1016/s0049-237x(08)72007-x), *A Framework for Topology*


### Free Frames, Frame Expressions, and Frame Presentations

`PaperLib.Order.Frame.GeneratorPresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Frame/GeneratorPresentation.lean) · 53 public theorems · 16 definitions · 689 lines

Constructs the universe-polymorphic free frame `Order.FreeGenFrame G` over a set of generators `G`, inductive frame expressions `Order.FrameTerm`, and presented frames `Order.GenPresentedFrame G R` via congruence quotients with cross-universe universal properties (`Order.FreeGenFrame.lift`, `Order.GenPresentedFrame.lift`, `Order.GenPresentedFrame.IsPresentation`), isomorphism uniqueness (`Order.GenPresentedFrame.isoOfIsPresentation`), and a nontrivial finite presentation witness (`Order.GenPresentedFrame.unitPresentationEquivFinThree`).

**Main declarations**

- `Order.FreeGenFrame`: upward-closed subsets of `Finset G` ordered by inclusion, carrying `Order.Frame`, generator map `Order.FreeGenFrame.of`, cross-universe `Order.FreeGenFrame.lift`, `Order.FreeGenFrame.lift_unique`, and `Order.FreeGenFrame.subframe_closure_range_of`.
- `Order.FrameTerm`: inductive syntax of frame expressions over `G` with `Order.FrameTerm.eval` and `Order.FrameTerm.toFreeFrame`.
- `Order.GenPresentedFrame`: quotient frame `FreeGenFrame G / closure R`, cross-universe `Order.GenPresentedFrame.lift`, `Order.GenPresentedFrame.IsPresentation`, `Order.GenPresentedFrame.isPresentation`, `Order.GenPresentedFrame.isoOfIsPresentation`, and `Order.GenPresentedFrame.unitPresentationEquivFinThree`.

**Literature-linked results**

- *theorem, exact match* — Universal properties of free frames and presented frames and uniqueness of presentations up to isomorphism. (5 declarations; Johnstone 1982)

**Sources**: Johnstone 1982, *Stone Spaces*; Vickers 1989, *Topology via Logic*


### Induced Spatial Sublocales and $T_D$ Spaces

`PaperLib.Order.Frame.InducedSublocale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Frame/InducedSublocale.lean) · 26 public theorems · 4 definitions · 478 lines

This module formalizes the nucleus and sublocale of `TopologicalSpace.Opens X` induced by an arbitrary subset `A : Set X` of a topological space `X`, together with the $T_D$ separation axiom (`TopologicalSpace.IsTDSpace`) and the Banaschewski–Pultr characterization showing that `X` is a $T_D$ space if and only if `A ↦ Opens.inducedSublocale A` embeds `Set X` order-theoretically into `Sublocale (Opens X)`.

**Main declarations**

- `TopologicalSpace.Opens.inducedNucleus`, `TopologicalSpace.Opens.inducedSublocale`: the nucleus `U ↦ Opens.interior (Aᶜ ∪ U)` and induced sublocale `S_A : Sublocale (Opens X)` associated to a subset `A : Set X`.
- `TopologicalSpace.Opens.inducedSublocale_sUnion`, `TopologicalSpace.Opens.inducedSublocale_iUnion`, `TopologicalSpace.Opens.inducedSublocale_of_isClosed`, `TopologicalSpace.Opens.closedSublocale_eq_inducedSublocale_compl`, `TopologicalSpace.Opens.inducedSublocale_coe`, `TopologicalSpace.Opens.isDense_inducedSublocale_iff`: preservation of arbitrary unions, exact identification of closed and open subspaces with closed and open sublocales, and density.
- `TopologicalSpace.IsTDSpace`, `TopologicalSpace.isTDSpace_iff`, `TopologicalSpace.isTDSpace_iff_forall_isClosed_closure_diff_singleton`, `TopologicalSpace.IsTDSpace.toT0Space`, `TopologicalSpace.instIsTDSpaceOfT1Space`, `TopologicalSpace.r0Space_iff_t1Space_of_isTDSpace`: the $T_D$ separation axiom (every singleton is locally closed, equivalently every derived singleton `closure {x} \ {x}` is closed) and its position strictly between $T_0$ and $T_1$.
- `TopologicalSpace.isTDSpace_tfae`, `TopologicalSpace.isTDSpace_iff_injective_inducedSublocale`, `TopologicalSpace.isTDSpace_iff_inducedSublocale_le_iff`, `TopologicalSpace.Opens.inducedSublocaleOrderEmbedding`: equivalence between $T_D$ and order embedding / injectivity of `Opens.inducedSublocale`.
- `TopologicalSpace.instIsTDSpaceProp`, `TopologicalSpace.not_t1Space_prop`, `TopologicalSpace.not_isTDSpace_top_bool`: positive and negative `[Nontrivial]` witnesses on Sierpiński space `Prop` and indiscrete `Bool`.

**Literature-linked results**

- *theorem, exact match* — Banaschewski–Pultr characterization: X is T_D iff A ↦ S_A embeds Set X order-theoretically into Sublocale(Opens X). (4 declarations; Banaschewski & Pultr 2010)

**Sources**: [Aull & Thron 1962](https://doi.org/10.1016/s1385-7258(62)50003-6), *Separation Axioms Between T0 and T1*; [Banaschewski & Pultr 2010](https://doi.org/10.2989/16073606.2010.507327), *Pointfree Aspects of the T_D Axiom of Classical Topology*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*


### Étale Slices, Localic Local Homeomorphisms, and Pullback Preservation

`PaperLib.Order.Frame.LocalHomeomorph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Frame/LocalHomeomorph.lean) · 92 public theorems · 24 definitions · 1,394 lines

Develops the point-free theory of étale slices and local homeomorphisms of frames and locales, proves closure under identities, composition, arrow isomorphisms, open sublocale inclusions, copowers, and arbitrary pullbacks in `Locale`, establishes functoriality under `topToLocale` and `Locale.pt` together with sober equivalence, and proves that `topToLocale : TopCat ⥤ Locale` preserves pullbacks along topological local homeomorphisms.

**Main declarations**

- `Set.Iic.instFrame`, `FrameHom.restrictIic`, `FrameHom.liftIic`, `FrameHom.piConst`, `FrameHom.piEval`: principal-downset open sublocale frame structure, restriction and lifted downset homomorphisms, and product diagonal/projection frame homomorphisms.
- `FrameHom.IsEtaleSlice`, `FrameHom.IsEtaleSlice.baseOpen`, `FrameHom.IsEtaleSlice.orderIso`, `FrameHom.IsEtaleSlice.invFrameHom`, `FrameHom.isEtaleSlice_iff_exists_orderIso`: étale slices of a frame homomorphism `φ : FrameHom M E`, canonical base open `u : M`, restricted order isomorphism `Set.Iic u ≃o Set.Iic v`, and inverse slice frame homomorphism.
- `FrameHom.IsLocalHomeomorph`, `Locale.IsLocalHomeomorph`, `Locale.openInclusion`, `Locale.copowerCodiagonal`, `Locale.copowerIn`: localic local homeomorphisms, open sublocale inclusions, and copower codiagonal and injection morphisms, closed under identities, isomorphisms, composition, arrow isomorphisms, and pullbacks (`Locale.IsLocalHomeomorph.comp`, `Locale.IsLocalHomeomorph.of_arrow_iso`, `Locale.IsLocalHomeomorph.of_isPullback`).
- `IsLocalHomeomorph.topToLocale_map`, `Locale.IsLocalHomeomorph.pt_map`, `TopCat.isLocalHomeomorph_topToLocale_map_iff`: preservation of local homeomorphisms by `topToLocale` and `Locale.pt`, and equivalence on sober topological spaces.
- `TopCat.preservesLimit_cospan_topToLocale_of_isLocalHomeomorph`, `TopCat.isPullback_topToLocale_of_isLocalHomeomorph`: preservation of pullbacks along topological local homeomorphisms by `topToLocale : TopCat ⥤ Locale`.
- `TopCat.boolProdRatSnd`, `TopCat.ratToPUnit`, `TopCat.indiscreteBoolToPUnit`: non-injective positive covering witness on `Bool × ℚ → ℚ`, negative witness on `ℚ → PUnit`, and non-`T₀` sobriety-sharpness witness on `WithTopology Bool ⊤ → PUnit`.

**Literature-linked results**

- *theorem, exact match* — Stability of localic local homeomorphisms under composition and pullbacks, and pullback preservation by topToLocale along local homeomorphisms. (5 declarations; Joyal & Tierney 1984)

**Sources**: [Joyal & Tierney 1984](https://doi.org/10.1090/memo/0309), *An extension of the Galois theory of Grothendieck*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Banaschewski & Pultr 1994](https://doi.org/10.1007/bf00873038), *Variants of openness*


### Pre-Metric and Metric Frames via Diameters, Discrete Families, and Extended-Metric Open Frames

`PaperLib.Order.Frame.Metric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Frame/Metric.lean) · 79 public theorems · 14 definitions · 933 lines

This module develops Pultr's point-free theory of pre-metric and metric frames (locales) via extended-nonnegative-real diameter maps `d : L → ENNReal` on a frame `L`. A pre-metric diameter maps `⊥` to `0`, is monotone, satisfies bounded subadditivity `d (a ⊔ b) ≤ d a + d b` across intersecting pairs `a ⊓ b ≠ ⊥`, and admits `ε`-small covers `sSup {a : L | d a < ε} = ⊤` for all `ε > 0`. Metric approximation `Order.DiamApprox d ε b a` ($b \triangleleft_\varepsilon^d a$) refines the rather-below relation `Order.RatherBelow b a` ($b \prec a$) for `ε > 0`, and admissibility expresses every element as the join of elements `ε`-well inside it (equivalently `1 / n`-well inside it for `n : ℕ+`), ensuring that every metrizable frame is regular. We also formalize discrete families `Order.IsDiscreteFamily` in a frame (pairwise disjointness, monotonicity, and infinite distribution of binary joins over `⨅ i, (f i)ᶜ`) and construct the canonical `Metric.ediam` metric diameter on `TopologicalSpace.Opens X` for any `[PseudoEMetricSpace X]`, together with separating examples on `TopologicalSpace.Opens ℝ` and `Fin 3`.

**Main definitions**

- `Order.IsPreMetricDiameter`, `Order.PreMetricDiameter`: pre-metric diameter predicate and bundled structure equipped with `FunLike` and `@[ext]`.
- `Order.DiamApprox`, `Order.IsAdmissibleDiameter`, `Order.IsMetricDiameter`, `Order.MetricDiameter`, `Order.IsMetrizableFrame`: metric well-inside approximation ($b \triangleleft_\varepsilon^d a$), admissibility, metric diameters, and metrizable frames.
- `Order.PreMetricDiameter.quotient`, `Order.MetricDiameter.quotient`, `Sublocale.preMetricDiameter`, `Sublocale.metricDiameter`: quotient pre-metric and metric diameters along surjective frame homomorphisms and on sublocales.
- `Order.IsDiscreteFamily`: discrete indexed families in a frame.
- `TopologicalSpace.Opens.emetricPreMetricDiameter`, `TopologicalSpace.Opens.emetricMetricDiameter`: canonical `Metric.ediam` pre-metric and metric diameters on `TopologicalSpace.Opens X` for any `[PseudoEMetricSpace X]`.

**Main results**

- `Order.DiamApprox.mono`, `Order.DiamApprox.ratherBelow_of_isPreMetricDiameter`, `Order.PreMetricDiameter.ratherBelow_of_diamApprox`, `Order.MetricDiameter.ratherBelow_of_diamApprox`, `Order.PreMetricDiameter.le_of_diamApprox`, `Order.MetricDiameter.le_of_diamApprox`, `Order.setOf_exists_pos_diamApprox_eq_pnat`, `Order.MetricDiameter.eq_sSup_pnat_diamApprox`, `Order.MetricDiameter.exists_pnat_diamApprox_of_not_le`: metric approximation calculus and `ℕ+` reciprocal characterization.
- `Order.MetricDiameter.isRegularFrame`, `Order.IsMetrizableFrame.toIsRegularFrame`: regularity of every metric and metrizable frame.
- `FrameHom.isMetrizableFrame_of_surjective`, `Sublocale.instIsMetrizableFrame`: inheritance of metrizability under surjective frame homomorphisms and sublocales.
- `Order.IsDiscreteFamily.inf_eq_bot`, `Order.IsDiscreteFamily.mono`, `Order.IsDiscreteFamily.sup_iInf_compl`, `Order.PreMetricDiameter.isDiscreteFamily_of_forall_le`, `Order.MetricDiameter.isDiscreteFamily_of_forall_le`: disjointness, domination, infinite distributivity over pseudocomplement meets, and small-cover discreteness criteria.
- `TopologicalSpace.Opens.instIsMetrizableFrame`, `TopologicalSpace.Opens.nontrivial_real`, `TopologicalSpace.Opens.not_isBoolean_top_real`, `TopologicalSpace.Opens.exists_compl_sup_compl_compl_ne_top_real`, `TopologicalSpace.Opens.exists_nonempty_isDiscreteFamily_real`, `Order.not_isMetrizableFrame_fin_three`, `Order.isPreMetricDiameter_zero_fin_three`, `Order.not_isAdmissibleDiameter_zero_fin_three`, `Order.not_isMetricDiameter_zero_fin_three`: metrizability of extended-metric open-set frames and separating examples.

**Literature-linked results**

- *theorem, exact match* — Regularity of metrizable frames, inheritance by sublocales/quotients, and induced diameter on extended-metric spaces. (5 declarations; Pultr 1984)

**Sources**: [Pultr 1984](https://openalex.org/W2277495129), *Pointless uniformities. I. Complete regularity*; [Pultr 1984](https://openalex.org/W2276317993), *Pointless uniformities. II: (Dia)metrization*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*


### Canonical Nuclei, Sublocales, Isbell's Density Theorem, and Boolean Sublocales

`PaperLib.Order.Frame.Nucleus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Frame/Nucleus.lean) · 108 public theorems · 14 definitions · 837 lines

For a frame `L` (`[Order.Frame L]`), nuclei `Nucleus L` (ordered pointwise) and sublocales `Sublocale L` (ordered by inclusion) are linked by the order-reversing isomorphism `nucleusIsoSublocale : (Nucleus L)ᵒᵈ ≃o Sublocale L`. This module develops the algebraic calculus of the canonical closed, open, codense, and double-negation nuclei on `L`, the corresponding closed, open, codense, and Booleanization sublocales, Isbell's density theorem, and the complete classification of Boolean sublocales.

**Main declarations**

- `Nucleus.closedNucleus`, `Nucleus.openNucleus`, `Nucleus.codenseNucleus`, `Nucleus.doubleNegation`: closed (`x ↦ a ⊔ x`), open (`x ↦ a ⇨ x`), codense (`x ↦ (x ⇨ a) ⇨ a`), and double-negation (`x ↦ xᶜᶜ`) nuclei on `L`, with `Nucleus.doubleNegation_eq_codenseNucleus_bot`.
- `Nucleus.closedNucleusFrameHom`: injective frame homomorphism `L → Nucleus L` sending `a ↦ Nucleus.closedNucleus a` (`Nucleus.closedNucleus_bot`, `Nucleus.closedNucleus_top`, `Nucleus.closedNucleus_inf`, `Nucleus.closedNucleus_sSup`, `Nucleus.closedNucleus_iSup`, `Nucleus.closedNucleus_le_closedNucleus_iff`, `Nucleus.closedNucleus_injective`, `Nucleus.closedNucleusFrameHom_injective`).
- `Nucleus.openNucleus_top`, `Nucleus.openNucleus_bot`, `Nucleus.openNucleus_sup`, `Nucleus.openNucleus_sSup`, `Nucleus.openNucleus_iSup`, `Nucleus.openNucleus_le_openNucleus_iff`, `Nucleus.openNucleus_injective`, `Nucleus.openNucleus_le_closedNucleus_iff`, `Nucleus.closedNucleus_inf_openNucleus`, `Nucleus.closedNucleus_sup_openNucleus`, `Nucleus.isCompl_closedNucleus_openNucleus`: algebraic laws and Boolean complementation of closed and open nuclei in `Nucleus L`.
- `Sublocale.coe_bot`, `Sublocale.mem_bot_iff`, `Sublocale.coe_top`, `Sublocale.mem_top`, `Sublocale.coe_inf_set`, `Sublocale.mem_inf`, `Sublocale.coe_sInf_set`, `Sublocale.mem_sInf`, `Sublocale.coe_iInf_set`, `Sublocale.mem_iInf`: carrier and membership characterizations of `⊥`, `⊤`, `⊓`, `sInf`, and `iInf` in `Sublocale L`.
- `Sublocale.closedSublocale`, `Sublocale.openSublocale`, `Sublocale.codenseSublocale`, `Sublocale.booleanization`: canonical sublocales associated to `a : L` and `{x : L | xᶜᶜ = x}`.
- `Sublocale.closedSublocale_inf_openSublocale`, `Sublocale.closedSublocale_sup_openSublocale`, `Sublocale.isCompl_closedSublocale_openSublocale`, `Sublocale.closedSublocale_le_closedSublocale_iff`, `Sublocale.openSublocale_le_openSublocale_iff`, `Sublocale.closedSublocale_le_openSublocale_iff`, `Sublocale.openSublocaleOrderIsoIic`: complementation in the coframe `Sublocale L`, inclusion criteria, and the explicit order isomorphism `openSublocale a ≃o Set.Iic a`.
- `Nucleus.IsDense`, `Sublocale.IsDense`, `Nucleus.isDense_iff_le_doubleNegation`, `Sublocale.isDense_iff_booleanization_le`, `Sublocale.isDense_booleanization`, `Sublocale.isDense_openSublocale_iff`, `Sublocale.isDense_closedSublocale_iff`, `Sublocale.isDense_codenseSublocale_iff`: dense nuclei and sublocales and Isbell's density theorem identifying `Sublocale.booleanization` as the smallest dense sublocale.
- `Sublocale.coe_bot_carrier`, `Sublocale.toNucleus_bot_eq_sInf`, `Sublocale.coe_compl_carrier`, `Sublocale.IsBoolean`, `Sublocale.instCompleteBooleanAlgebraCodenseSublocale`, `Sublocale.instCompleteBooleanAlgebraBooleanization`, `Sublocale.isBoolean_codenseSublocale`, `Sublocale.eq_codenseSublocale_of_isBoolean`, `Sublocale.isBoolean_iff_exists_eq_codenseSublocale`, `Sublocale.isDense_and_isBoolean_iff`, `Sublocale.booleanizationOrderIsoRegular`: complete Boolean algebra structure on codense sublocales and `Sublocale.booleanization`, classification of Boolean sublocales, uniqueness of `Sublocale.booleanization` among dense Boolean sublocales, and order isomorphism `(booleanization : Sublocale L) ≃o Heyting.Regular L`.
- `Sublocale.booleanization_lt_top_fin_three`, `Sublocale.isBoolean_closedSublocale_one_fin_three`, `Sublocale.not_isDense_closedSublocale_one_fin_three`, `Sublocale.isDense_top_fin_three`, `Sublocale.not_isBoolean_top_fin_three`: concrete nontrivial witnesses on `Fin 3`.

**Literature-linked results**

- *theorem, exact match* — Isbell's density theorem (least dense sublocale = double-negation Booleanization) and classification of Boolean sublocales. (5 declarations; Isbell 1972)
- *theorem, exact match* — Complementarity of closed and open nuclei/sublocales and isomorphism of Booleanization with regular elements. (4 declarations; Picado & Pultr 2012)

**Sources**: [Simmons 1978](https://doi.org/10.1016/s0049-237x(08)72007-x), *A Framework for Topology*; [Isbell 1972](https://doi.org/10.7146/math.scand.a-11409), *Atomless Parts of Spaces.*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; Johnstone 1982, *Stone Spaces*


### Generated Sublocales, Overt Locales, and Overlap Algebras

`PaperLib.Order.Frame.OverlapAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Frame/OverlapAlgebra/Basic.lean) · 84 public theorems · 11 definitions · 974 lines

This module develops nucleus left absorption (`PaperLib.Nucleus.comp_eq_left_iff_le`) and sublocale restriction (`PaperLib.Sublocale.toNucleus_apply_eq_sInf`, `PaperLib.Sublocale.restrictNucleus`), nuclei and sublocales generated by a subset of a frame (`PaperLib.Nucleus.generated`, `PaperLib.Sublocale.generated`), the nucleus best-approximating a closure operator (`PaperLib.Nucleus.generated_range_closureOperator_apply`), terminal frame homomorphisms out of `Prop` (`PaperLib.FrameHom.ofProp`), overt locales over a base frame `Ω` (`PaperLib.Order.IsOvertLocaleOver`, `PaperLib.Order.IsFrobeniusOvertPos`, `PaperLib.Order.IsOvertFrame`), weakly regular elements (`PaperLib.Order.IsWeaklyRegular`), overlap algebras (`PaperLib.Order.IsOverlapAlgebra`), Sambin's overlap relation (`PaperLib.Order.IsOverlapRelation`), the frame-and-overt characterization of overlap algebras, discrete and Boolean overlap algebras, classical Boolean collapse (`xᶜᶜ = x` and `x ⊔ xᶜ = ⊤`), and concrete `[Nontrivial]` witnesses on `Prop`, `Set Bool`, `Fin 3`, and `TopologicalSpace.Opens ℝ`.

**Main declarations**

- `PaperLib.Nucleus.apply_apply_eq_of_le`, `PaperLib.Nucleus.comp_eq_left_iff_le`, `PaperLib.Nucleus.generated`, `PaperLib.Nucleus.generated_def`, `PaperLib.Nucleus.generated_apply`, `PaperLib.Nucleus.le_codenseNucleus_iff`, `PaperLib.Nucleus.le_generated_iff`, `PaperLib.Nucleus.le_generated_apply_iff`, `PaperLib.Nucleus.generated_apply_eq_sSup`, `PaperLib.Nucleus.generated_apply_himp_eq`, `PaperLib.Nucleus.generated_range_closureOperator_apply`, `PaperLib.Nucleus.generated_range_closureOperator_le`, `PaperLib.Nucleus.le_generated_range_closureOperator`, `PaperLib.Nucleus.le_generated_range_closureOperator_iff`: nucleus left absorption and nuclei generated by subsets and closure operators.
- `PaperLib.Sublocale.toNucleus_apply_eq_sInf`, `PaperLib.Sublocale.restrictNucleus`, `PaperLib.Sublocale.restrictNucleus_def`, `PaperLib.Sublocale.coe_restrictNucleus_apply`, `PaperLib.Sublocale.coe_restrictNucleus_restrict_apply`, `PaperLib.Sublocale.mem_toSublocale_restrictNucleus_iff`, `PaperLib.Sublocale.generated`, `PaperLib.Sublocale.generated_def`, `PaperLib.Sublocale.toNucleus_generated`, `PaperLib.Sublocale.generated_le_iff`, `PaperLib.Sublocale.subset_generated`, `PaperLib.Sublocale.generated_eq_sInf`, `PaperLib.Sublocale.generated_singleton`: sublocale infimum formula, nucleus restriction along sublocale inclusions, and sublocales generated by subsets.
- `PaperLib.FrameHom.ofProp`, `PaperLib.FrameHom.ofProp_def`, `PaperLib.FrameHom.ofProp_apply`, `PaperLib.FrameHom.ofProp_eq_sSup`, `PaperLib.FrameHom.eq_ofProp`: unique terminal frame homomorphism `Prop → L`.
- `PaperLib.Order.IsOvertLocaleOver`, `PaperLib.Order.IsFrobeniusOvertPos`, `PaperLib.Order.pos_eq_bot_iff`, `PaperLib.Order.IsOvertFrame`, `PaperLib.Order.galoisConnection_ne_bot_ofProp`, `PaperLib.Order.isFrobeniusOvertPos_ne_bot_ofProp`, `PaperLib.Order.pos_iff_ne_bot_of_gc`, `PaperLib.Order.not_pos_iff_eq_bot_of_gc`, `PaperLib.Order.isOvertFrame_of_frame`, `PaperLib.TopologicalSpace.Opens.galoisConnection_nonempty_ofProp`, `PaperLib.Order.piConstFrameHom`, `PaperLib.Order.pi_iSup_gc`, `PaperLib.Order.isFrobeniusOvertPos_pi_iSup`: overt locales, `Ω`-positivity, and Frobenius reciprocity.
- `PaperLib.Order.IsWeaklyRegular`, `PaperLib.Order.IsOverlapAlgebra`, `PaperLib.Order.IsOverlapRelation`, `PaperLib.Order.IsOverlapRelation.frameMinimalAxioms`, `PaperLib.Order.IsOverlapRelation.galoisConnection_self`, `PaperLib.Order.IsOverlapRelation.galoisConnection_self_ofMinimalAxioms`, `PaperLib.Order.IsOverlapRelation.isOvertFrame_ofMinimalAxioms`, `PaperLib.Order.IsOverlapRelation.rel_iff_self_inf`, `PaperLib.Order.IsOverlapRelation.isOverlapAlgebra_self`, `PaperLib.Order.IsOverlapAlgebra.isOverlapRelation_inf`: weakly regular elements, overlap algebras, and Sambin's characterization.
- `PaperLib.Order.isOverlapAlgebra_pi`, `PaperLib.Order.isOverlapAlgebra_set`, `PaperLib.Order.isOverlapAlgebra_of_completeBooleanAlgebra`, `PaperLib.Order.isRegular_of_isOverlapAlgebra_prop`, `PaperLib.Order.sup_compl_eq_top_of_isOverlapAlgebra_prop`, `PaperLib.Order.isRegular_of_isOverlapAlgebra_of_frobenius`, `PaperLib.Order.sup_compl_eq_top_of_isOverlapAlgebra_of_frobenius`: discrete, Boolean, and Frobenius regularity theorems.
- `PaperLib.Order.isOverlapAlgebra_bool_set`, `PaperLib.Order.isOverlapAlgebra_prop_and_overlapRelation`, `PaperLib.Order.not_isWeaklyRegular_one_fin_three`, `PaperLib.Order.not_isOverlapAlgebra_fin_three`, `PaperLib.TopologicalSpace.Opens.compl_compl_eq_iff_isRegularOpen`, `PaperLib.TopologicalSpace.Opens.isWeaklyRegular_nonempty_iff_isRegularOpen`, `PaperLib.TopologicalSpace.Opens.not_isWeaklyRegular_Ioo_union_Ioo_real`, `PaperLib.TopologicalSpace.Opens.not_isWeaklyRegular_compl_zero_real`, `PaperLib.TopologicalSpace.Opens.not_isOverlapAlgebra_real`: concrete `[Nontrivial]` witnesses on `Prop`, `Set Bool`, `Fin 3`, and `TopologicalSpace.Opens ℝ`.

**Sources**: [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Ciraulo 2023](https://doi.org/10.46298/lmcs-19(4:21)2023), *Overlap Algebras as Almost Discrete Locales*; [Spitters 2010](https://doi.org/10.1016/j.apal.2010.07.002), *Locatedness and overt sublocales*; [Ciraulo & Sambin 2010](https://doi.org/10.1016/j.jpaa.2010.02.002), *The overlap algebra of regular opens*; [Ciraulo 2012](https://doi.org/10.1016/j.apal.2012.10.006), *Regular opens in constructive topology and a representation theorem for overlap algebras*


### Strongly Dense Sublocales, Weak-Regular Cores, and Boolean Obstructions

`PaperLib.Order.Frame.OverlapAlgebra.StronglyDense` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Frame/OverlapAlgebra/StronglyDense.lean) · 114 public theorems · 14 definitions · 1,075 lines

Completes the base-frame theory of overt locales and overlap algebras over an arbitrary frame `Ω`: automatic Frobenius reciprocity over `Prop` (constructively) and over Boolean base frames, Sambin's bijection over `Prop`, sublocale quotient homomorphisms, Johnstone's strong density (`j ∘ η = η`), overtness transfer, the weak-regular core `PaperLib.Nucleus.weakRegularCore`, double-negation comparison, characterizations of overlap algebras, and Boolean obstructions for overt and pointed Boolean locales (including constructive excluded middle over `Prop` and `Fin 3` sharpness witnesses). All proofs rely only on standard Lean axioms.

**Main declarations**

- `PaperLib.Order.isFrobeniusOvertPos_of_gc_ofProp`, `PaperLib.Order.isFrobeniusOvertPos_of_forall_sup_compl`, `PaperLib.Order.isFrobeniusOvertPos_of_completeBooleanAlgebra`, `PaperLib.Order.overlapRelationEquivOverlapAlgebra`, `PaperLib.Order.isOverlapAlgebra_id`, `PaperLib.Order.isOverlapAlgebra_id_fin_three_and_not_boolean`.
- `PaperLib.Sublocale.quotientFrameHom`, `PaperLib.Sublocale.existsUnique_comp_quotientFrameHom_iff`, `PaperLib.Sublocale.inducedFrameHom`, `PaperLib.Nucleus.IsStronglyDense`, `PaperLib.Sublocale.IsStronglyDense`, `PaperLib.Nucleus.isStronglyDense_tfae`, `PaperLib.Nucleus.smallestStronglyDense`, `PaperLib.Sublocale.smallestStronglyDense`, `PaperLib.Nucleus.smallestStronglyDense_piConstFrameHom`, `PaperLib.Nucleus.smallestStronglyDense_ofProp_set`, `PaperLib.Nucleus.IsStronglyDense.isDense`, `PaperLib.Nucleus.isStronglyDense_ofProp_iff_isDense`, `PaperLib.Sublocale.IsStronglyDense.galoisConnection_induced`, `PaperLib.Sublocale.IsStronglyDense.galoisConnection_of_induced`, `PaperLib.Sublocale.IsStronglyDense.isOvertLocaleOver_iff`, `PaperLib.Nucleus.isStronglyDense_iff_pos_comp_eq`, `PaperLib.Order.isOvertLocaleOver_tfae`, `PaperLib.Sublocale.isLeast_smallestStronglyDense_of_isOvertLocaleOver`, `PaperLib.Order.exists_isLeast_isStronglyDense_and_isOvertLocaleOver_iff`.
- `PaperLib.Order.overtClosureOperator`, `PaperLib.Nucleus.weakRegularCore`, `PaperLib.Sublocale.weakRegularCore`, `PaperLib.Nucleus.weakRegularCore_eq_smallestStronglyDense`, `PaperLib.Nucleus.le_weakRegularCore_iff`, `PaperLib.Nucleus.weakRegularCore_apply_eq_sSup`, `PaperLib.Nucleus.weakRegularCore_eq_self_iff`, `PaperLib.Sublocale.mem_weakRegularCore_iff`, `PaperLib.Nucleus.weakRegularCore_le_doubleNegation`, `PaperLib.Nucleus.weakRegularCore_eq_doubleNegation_of_forall_sup_compl`, `PaperLib.Nucleus.weakRegularCore_eq_doubleNegation`, `PaperLib.Nucleus.weakRegularCore_ofProp_eq_doubleNegation`, `PaperLib.Nucleus.weakRegularCore_id_lt_doubleNegation_fin_three`, `PaperLib.Sublocale.isOverlapAlgebra_weakRegularCore`, `PaperLib.Order.isOverlapAlgebra_iff_weakRegularCore_eq_bot`, `PaperLib.Order.isOverlapAlgebra_iff_sublocale_weakRegularCore_eq_top`.
- `PaperLib.Order.sup_compl_eq_top_of_boolean_of_omegaLinear`, `PaperLib.Order.sup_compl_eq_top_of_boolean_of_sSupHom_omegaLinear`, `PaperLib.Order.sup_compl_eq_top_of_boolean_of_frobenius_pos_top`, `PaperLib.Order.sup_compl_eq_top_of_boolean_of_frameHom_retraction`, `PaperLib.Order.sup_compl_eq_top_of_boolean_sSupHom_prop`, `PaperLib.Order.sup_compl_eq_top_of_boolean_gc_prop`, `PaperLib.Order.sup_compl_eq_top_of_boolean_overt_prop`, `PaperLib.Order.sup_compl_eq_top_of_boolean_pt_prop`, `PaperLib.Order.obstruction_witness_non_frobenius_fin_three`, `PaperLib.Order.obstruction_witness_pos_top_ne_top_fin_three`, `PaperLib.Order.obstruction_witness_non_boolean_id_fin_three`.

**Literature-linked results**

- *theorem, exact match* — Johnstone's strong density, smallest strongly dense overt sublocales, and weak-regular cores. (10 declarations; Ciraulo 2023; Ciraulo & Sambin 2010; Spitters 2010; Johnstone 2002)

**Sources**: [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; [Ciraulo 2023](https://doi.org/10.46298/lmcs-19(4:21)2023), *Overlap Algebras as Almost Discrete Locales*; [Ciraulo & Sambin 2010](https://doi.org/10.1016/j.jpaa.2010.02.002), *The overlap algebra of regular opens*; [Spitters 2010](https://doi.org/10.1016/j.apal.2010.07.002), *Locatedness and overt sublocales*; [Ciraulo 2012](https://doi.org/10.1016/j.apal.2012.10.006), *Regular opens in constructive topology and a representation theorem for overlap algebras*


### Congruence Frames of Partial Frames

`PaperLib.Order.Frame.PartialFrame.Congruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Frame/PartialFrame/Congruence.lean) · 126 public theorems · 21 definitions · 1,493 lines

This module develops `\mathcal{S}`-congruences on a partial frame `L` relative to a selection function `S`, the frame structure on the congruence lattice `PaperLib.Order.SCongruence S L`, closed and open congruences `\nabla_a` and `\Delta_a`, quotient partial frames `L / \theta`, the universal property and epimorphic uniqueness of `\nabla : L \to \mathcal{C}_{\mathcal{S}} L`, covariant functoriality and its right adjoint along partial frame homomorphisms, and the Madden congruence and quotient.

**Main definitions**

- `PaperLib.Order.SCongruence`, `PaperLib.Order.SCongruence.instCompleteLattice`, `PaperLib.Order.SCongruence.instFrame`, `PaperLib.Order.SCongruence.closure`: `\mathcal{S}`-congruences, their complete lattice and full frame structure, and generated `\mathcal{S}`-congruences.
- `PaperLib.Order.SCongruence.nabla`, `PaperLib.Order.SCongruence.delta`: closed and open congruences.
- `PaperLib.Order.SCongruence.Quotient`, `PaperLib.Order.SCongruence.instPartialFrameQuotient`, `PaperLib.Order.SCongruence.ker`, `PaperLib.Order.SCongruence.mkHom`, `PaperLib.Order.SCongruence.lift`: quotient partial frames, congruence kernels, and quotient factorizations.
- `PaperLib.Order.SCongruence.nablaHom`, `PaperLib.Order.SCongruence.liftComplemented`: the `\mathcal{S}`-frame embedding into the congruence frame and its universal extension for morphisms with complemented image.
- `PaperLib.Order.SCongruence.map`, `PaperLib.Order.SCongruence.comap`: covariant functoriality of congruence frames and its inverse-image right adjoint.
- `PaperLib.Order.SCongruence.madden`, `PaperLib.Order.SCongruence.liftMadden`: the Madden congruence and quotient factorization.

**Main results**

- `PaperLib.Order.SCongruence.isCompl_nabla_delta`, `PaperLib.Order.SCongruence.eq_iSup_nabla_inf_delta`, `PaperLib.Order.SCongruence.mem_nabla_sup`, `PaperLib.Order.SCongruence.mem_delta_sup`: complementation, join decomposition, and explicit join formulas for closed and open congruences.
- `PaperLib.Order.SCongruence.lift_unique`, `PaperLib.Order.SCongruence.lift_bijective_iff`: universal factorization and first isomorphism characterization for quotient partial frames.
- `PaperLib.FrameHom.eq_of_comp_nabla`, `PaperLib.Order.SCongruence.existsUnique_liftComplemented`: epimorphic uniqueness and universal property of the congruence frame embedding.
- `PaperLib.Order.SCongruence.gc_map_comap`, `PaperLib.Order.SCongruence.map_eq_closure`: Galois connection between `map` and `comap` and generated-congruence formula.
- `PaperLib.Order.SCongruence.isDense_mkHom_iff`, `PaperLib.Order.SCongruence.existsUnique_liftMadden`: characterization of the Madden congruence as the largest dense `\mathcal{S}`-congruence and the universal property of the Madden quotient.

**Sources**: [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; [Schauerte & Frith 2023](https://doi.org/10.46298/entics.10459), *Partial frames, their free frames and their congruence frames*; [Madden 1991](https://doi.org/10.1016/0022-4049(91)90009-l), *κ-frames*


### Embedding of the Free Frame into the Congruence Frame

`PaperLib.Order.Frame.PartialFrame.Embedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Frame/PartialFrame/Embedding.lean) · 21 public theorems · 4 definitions · 411 lines

Establishes the explicit directed-union identity for joins of closed `\mathcal{S}`-congruences over an `\mathcal{S}`-ideal (`PaperLib.Order.SCongruence.mem_iSup_nabla_of_sIdeal`), the explicit lower-set formula for the covariant functorial action `PaperLib.Order.SIdeal.map` (`PaperLib.Order.SIdeal.mem_map_iff`), and the canonical frame embedding `PaperLib.Order.SIdeal.toCongruence` (`e_L : \mathcal{H}_{\mathcal{S}} L \to \mathcal{C}_{\mathcal{S}} L`) identifying the free frame over a partial frame `L` with a subframe of its congruence frame, together with concrete examples on `Set ℕ` and `Fin 3` illustrating non-degeneracy and non-surjectivity.

**Main definitions**

- `PaperLib.Order.SIdeal.toCongruence`, `PaperLib.Order.SIdeal.toCongruenceRangeOrderIso`: canonical frame homomorphism `PaperLib.Order.SIdeal S L → PaperLib.Order.SCongruence S L` extending `PaperLib.Order.SCongruence.nabla` and the order isomorphism onto its range subframe.

**Main results**

- `PaperLib.Order.SCongruence.mem_iSup_nabla_of_sIdeal`, `PaperLib.Order.SCongruence.coe_iSup_nabla_of_sIdeal`: for any `I : PaperLib.Order.SIdeal S L`, the congruence join `⨆ x ∈ I, PaperLib.Order.SCongruence.nabla x` coincides with the set-theoretic union `⋃ x ∈ I, (PaperLib.Order.SCongruence.nabla x : Set (L × L))`.
- `PaperLib.Order.SIdeal.mem_map_iff`, `PaperLib.Order.SIdeal.coe_map`: explicit membership formula `y ∈ PaperLib.Order.SIdeal.map h I ↔ ∃ x ∈ I, y ≤ h x` for the covariant functorial action along `h : PaperLib.Order.PartialFrameHom S L M`.
- `PaperLib.Order.SIdeal.toCongruence_le_iff`, `PaperLib.Order.SIdeal.toCongruence_injective`, `PaperLib.Order.SIdeal.toCongruence_eq_iff`, `PaperLib.Order.SIdeal.toCongruence_isDense`, `PaperLib.Order.SIdeal.toCongruence_unique`: order-reflection, injectivity, density, and uniqueness of `PaperLib.Order.SIdeal.toCongruence`.
- `PaperLib.Order.SIdeal.toCongruence_finiteNat_ne_top`, `PaperLib.Order.SIdeal.toCongruence_finiteNat_ne_bot`, `PaperLib.Order.SIdeal.not_mem_range_toCongruence_delta_one_fin_three`: concrete examples for `PaperLib.Order.SIdeal.toCongruence` on `Set ℕ` and non-surjectivity on `Fin 3`.

**Sources**: [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; [Schauerte & Frith 2023](https://doi.org/10.46298/entics.10459), *Partial frames, their free frames and their congruence frames*


### $\mathcal{S}$-Ideals, Free Frames, and $\mathcal{S}$-Lindelöf Elements

`PaperLib.Order.Frame.PartialFrame.FreeFrame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Frame/PartialFrame/FreeFrame.lean) · 105 public theorems · 13 definitions · 1,020 lines

Constructs the free full frame `PaperLib.Order.SIdeal S L` (`\mathcal{H}_{\mathcal{S}} L`) over an arbitrary partial frame `L` (`PaperLib.Order.PartialFrame S L`) for a selection function `S`, together with the one-step ideal closure, principal `\mathcal{S}`-ideal embedding, annihilator pseudocomplements, universal property of the free frame, functoriality (`PaperLib.Order.SIdeal.map` and `PaperLib.Order.SIdeal.comap`), and the characterization of `\mathcal{S}`-Lindelöf elements of `PaperLib.Order.SIdeal S L`.

**Main definitions**

- `PaperLib.Order.SIdeal`: bundled `\mathcal{S}`-ideals of a partial frame `L` (nonempty downward-closed subsets closed under `S`-designated joins), with `SetLike`, `PartialOrder`, `CompleteLattice`, and `Order.Frame` (`PaperLib.Order.SIdeal.instFrame`) instances.
- `PaperLib.Order.SIdeal.closure`, `PaperLib.Order.SIdeal.gi`, `PaperLib.Order.SIdeal.oneStepClosure`: generated `\mathcal{S}`-ideals, Galois insertion, and one-step join closure.
- `PaperLib.Order.SIdeal.principal`, `PaperLib.Order.SIdeal.principalHom`, `PaperLib.Order.SIdeal.annihilator`: principal `\mathcal{S}`-ideals, canonical `PaperLib.Order.PartialFrameHom` embedding `L → PaperLib.Order.SIdeal S L`, and annihilator ideals `P_x = {t | t ⊓ x = ⊥}`.
- `PaperLib.Order.SIdeal.lift`, `PaperLib.Order.SIdeal.liftEquiv`, `PaperLib.Order.SIdeal.map`, `PaperLib.Order.SIdeal.comap`: universal lifting homomorphism, universal equivalence, covariant functorial action, and its right adjoint `comap`.
- `PaperLib.Order.IsSLindelof`: `\mathcal{S}`-Lindelöf elements of a full frame.
- `PaperLib.Order.SIdeal.finiteNat`: `SelectionFunction.finite`-ideal of finite subsets of `ℕ` in `Set ℕ`.

**Main results**

- `PaperLib.Order.SIdeal.oneStepClosure_eq_closure_of_isLowerSet`, `PaperLib.Order.SIdeal.mem_sSup_iff`, `PaperLib.Order.SIdeal.mem_sup_iff`, `PaperLib.Order.SIdeal.mem_sup_principal`: one-step join stabilization on lower sets and explicit join characterizations.
- `PaperLib.Order.SIdeal.principal_sJoin`, `PaperLib.Order.SIdeal.sSup_principal_eq`, `PaperLib.Order.SIdeal.annihilator_eq_compl`: join preservation of `principal`, density of principal ideals, and identification of annihilators with pseudocomplements `(principal S x)ᶜ`.
- `PaperLib.Order.SIdeal.lift_principal`, `PaperLib.Order.SIdeal.lift_unique`, `PaperLib.Order.SIdeal.gc_map_comap`, `PaperLib.Order.SIdeal.comap_eq_sSup`: universal property of the free frame and Galois connection between `map` and `comap`.
- `PaperLib.Order.isSLindelof_iff_le`, `PaperLib.Order.SIdeal.isSLindelof_iff_exists_principal`, `PaperLib.Order.SIdeal.not_isSLindelof_finiteNat`: inequality characterization of `\mathcal{S}`-Lindelöf elements, identification with principal ideals in `PaperLib.Order.SIdeal S L`, and `[Nontrivial]` non-principal witness.

**Sources**: [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; [Schauerte & Frith 2023](https://doi.org/10.46298/entics.10459), *Partial frames, their free frames and their congruence frames*; [Madden 1991](https://doi.org/10.1016/0022-4049(91)90009-l), *κ-frames*


### Selection Functions and Partial Frames

`PaperLib.Order.Frame.PartialFrame.Selection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Frame/PartialFrame/Selection.lean) · 103 public theorems · 27 definitions · 1,141 lines

Flags: 1 formalization caveat

Foundations of partial frames (`\mathcal{S}`-frames) parameterized by a selection function on meet-semilattices with top (`\mathrm{InfTop}`). A selection function assigns designated subsets on every meet-semilattice with top, closed under singletons, binary meets, existing binary joins, designated unions of designated joins, images and range preimages along `InfTopHom`, meet-subsemilattices, finite subsets, subsets of covers, and refinements. A partial frame is a bounded distributive lattice in which every designated subset has a join over which binary meets distribute (equivalently, a meet-semilattice with top satisfying these two axioms).

**Main definitions**

- `PaperLib.Order.InfTopSubsemilattice`, `PaperLib.Order.InfTopSubsemilattice.subtype`, `PaperLib.InfTopHom.rangeSubsemilattice`, `PaperLib.InfTopHom.rangeRestrict`: meet-subsemilattices with top and range factorization for `InfTopHom`.
- `PaperLib.Order.SelectionFunction`, `PaperLib.Order.SelectionFunction.all`, `PaperLib.Order.SelectionFunction.countable`, `PaperLib.Order.SelectionFunction.cardLt`, `PaperLib.Order.SelectionFunction.finite`: universe-polymorphic selection functions and the four canonical selection functions (full frames, `\sigma`-frames, `\kappa`-frames, bounded distributive lattices).
- `PaperLib.Order.PartialFrame`, `PaperLib.Order.PartialFrame.sJoin`, `PaperLib.Order.PartialFrameHom`, `PaperLib.Order.SubPartialFrame`: partial frames, designated joins, homomorphisms, dense/codense morphisms, and sub-partial frames.

**Main results**

- `PaperLib.Order.SelectionFunction.val_image_mem_iff`, `PaperLib.Order.SelectionFunction.image_selected_eq_selected_range`, `PaperLib.Order.SelectionFunction.image_mem_of_orderIso`: closure and transport properties of selection functions.
- `PaperLib.Order.PartialFrame.isLUB_sJoin`, `PaperLib.Order.PartialFrame.inf_sJoin`, `PaperLib.Order.PartialFrame.subset_mem_selected`, `PaperLib.Order.PartialFrame.union_mem_selected`, `PaperLib.Order.PartialFrame.sJoin_biUnion`, `PaperLib.Order.PartialFrame.partialFrame_ofInfTop`, `PaperLib.Order.PartialFrame.toFrameOfAll`, `PaperLib.Order.PartialFrame.instPartialFrameFinite`: join distributivity, subset and finite-union closure, meet-semilattice equivalence, and canonical frame instances.

**Sources**: [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; [Schauerte & Frith 2023](https://doi.org/10.46298/entics.10459), *Partial frames, their free frames and their congruence frames*; [Madden 1991](https://doi.org/10.1016/0022-4049(91)90009-l), *κ-frames*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*


### Localic Points, Completely Prime Filters, Spatial Frames, and Sober Duality

`PaperLib.Order.Frame.Point` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Frame/Point.lean) · 82 public theorems · 14 definitions · 827 lines

Develops the point-free spectrum of a complete lattice `L` (`Locale.PT L = FrameHom L Prop`), bridging localic points, meet-prime elements (`InfPrime`), completely prime filters (`Order.IsCompletelyPrimeFilter`, `Order.CompletelyPrimeFilter`), spatial complete lattices (`Order.IsSpatial`), sobriety of localic spectra (`T0Space` and `QuasiSober`), topological sober duality (`Locale.homeomorphPTOpens`), and atomless pointless Boolean frames realized concretely by the regular opens of `ℚ` (`TopologicalSpace.Opens.regularOpensSublocale`).

**Main declarations**

- `Order.IsCompletelyPrimeFilter`, `Order.CompletelyPrimeFilter`: unbundled and bundled completely prime filters of a complete lattice `L`, with nontrivial positive/negative witnesses on `Fin 3`.
- `Order.IsSpatial`, `Locale.spatialOpenHom`, `Locale.spatialOpenOrderIso`: spatial complete lattices, spatial reflection `L → 𝒪(pt(L))`, and `L ≃o TopologicalSpace.Opens (Locale.PT L)`.
- `Locale.PT.primeElement`, `Locale.PT.primeElement_eq_rightAdjoint_bot`, `Locale.PT.ofInfPrime`, `Locale.PT.orderIsoInfPrimeDual`, `Locale.PT.orderIsoCompletelyPrimeFilter`, `Locale.PT.specializes_iff_ge`, `Locale.PT.specializes_iff_primeElement_le`, `Order.isSpatial_iff_eq_sInf_infPrime`.
- `Locale.PT.instT0Space`, `Locale.PT.instQuasiSober`, `TopologicalSpace.Opens.instIsSpatial`, `Locale.homeomorphPTOpens`, `Locale.t0Space_and_quasiSober_iff_isHomeomorph_localePointOfSpacePoint`.
- `Order.isEmpty_pt_of_atomless_completeBooleanAlgebra`, `Order.not_isSpatial_of_atomless_completeBooleanAlgebra`, `TopologicalSpace.Opens.regularOpensSublocale`, `TopologicalSpace.Opens.regularOpensSublocale_eq_booleanization`, `TopologicalSpace.Opens.nontrivial_regularOpensSublocale_rat`, `TopologicalSpace.Opens.exists_lt_lt_regularOpensSublocale_rat`, `TopologicalSpace.Opens.instIsEmptyPTRegularOpensSublocaleRat`, `TopologicalSpace.Opens.not_isSpatial_regularOpensSublocale_rat`.

**Literature-linked results**

- *theorem, exact match* — Bijections among points, meet-primes, and completely prime filters; sober–spatial duality; pointless atomless Boolean locales. (7 declarations; Johnstone 1982)

**Sources**: Johnstone 1982, *Stone Spaces*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*


### Grothendieck Topologies on Inf-Semilattices, `j`-Ideal Frames, and Spectral Spaces

`PaperLib.Order.Frame.PosetSite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Frame/PosetSite.lean) · 142 public theorems · 28 definitions · 1,358 lines

Develops the sheaf theory of posets (inf-semilattices with top) equipped with a Grothendieck topology `Order.InfSiteTopology H`, the frame `Order.JIdeal j` of `j`-ideals, the universal property of `Order.JIdeal.principal`, the topological space `Order.JPrimeFilter j` of `j`-prime filters homeomorphic to `Locale.PT (Order.JIdeal j)`, coherence, Zorn enough-points spatiality, and `SpectralSpace` structure for finite-cover sites, functoriality along site morphisms, and the subcanonical finite-sup topology `Order.finiteSupTopology D` on bounded distributive lattices.

**Main declarations**

- `Order.InfSiteTopology`, `Order.InfSiteTopology.IsSubcanonical`, `Order.InfSiteTopology.IsFiniteCover`, `Order.InfSiteTopology.trivial`: Grothendieck topologies on an inf-semilattice with top, subcanonical/finite-cover predicates, and the minimal topology.
- `Order.IsJIdeal`, `Order.JIdeal`, `Order.JIdeal.instFrame`, `Order.JIdeal.closure`, `Order.JIdeal.oneStepCover`, `Order.JIdeal.oneStepCover_eq_closure`, `Order.JIdeal.principal`, `Order.JIdeal.liftFrameHom`: `j`-ideals, their `Order.Frame` structure, closure, one-step cover stabilization on lower sets, representables, and universal frame extension.
- `Order.IsJPrimeFilter`, `Order.JPrimeFilter`, `Order.JPrimeFilter.basicOpen`, `Order.JPrimeFilter.openOfJIdeal`, `Order.JPrimeFilter.homeomorphPT`: `j`-prime filters, their topology, and the canonical homeomorphism `JPrimeFilter j ≃ₜ Locale.PT (JIdeal j)`.
- `Order.JIdeal.isCompactElement_principal`, `Order.JIdeal.isCoherentFrame_of_isFiniteCover`, `Order.JIdeal.isSpatial_of_isFiniteCover`, `Order.JIdeal.orderIsoOpensOfFiniteCover`, `Order.JPrimeFilter.isCompact_basicOpen`, `Order.JPrimeFilter.spectralSpace_of_isFiniteCover`: compactness, coherence, Zorn spatiality, open-set isomorphism, and `SpectralSpace` structure.
- `Order.InfSiteHom`, `Order.InfSiteHom.mapJIdeal`, `Order.InfSiteHom.comapJPrimeFilter`, `Order.InfSiteHom.isSpectralMap_comapJPrimeFilter`: site morphisms, frame functoriality, and continuous spectral pullbacks.
- `Order.finiteSupTopology`, `Order.isSubcanonical_finiteSupTopology`, `Order.isFiniteCover_finiteSupTopology`, `Order.JIdeal.orderIsoIdealFiniteSup`, `Order.JPrimeFilter.equivPrimePFilterFiniteSup`, `Order.not_isJIdeal_oneStepCover_erratum`: finite-sup topology on bounded distributive lattices and nontrivial witnesses/counterexample.

**Literature-linked results**

- *theorem, close match* — Coherence, enough points, and spectral-space representation for finite-cover poset sites. (4 declarations; Hochster 1969)
- *theorem, exact match* — Universal property of j-ideal frames on poset sites and specialization to the finite-sup site on distributive lattices. (4 declarations; Johnstone 1982)

**Sources**: [Mac Lane & Moerdijk 1994](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic*; [Hochster 1969](https://doi.org/10.1090/s0002-9947-1969-0251026-x), *Prime ideal structure in commutative rings*; Johnstone 1982, *Stone Spaces*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*


### Join-Semilattice Free Frames, Preframes, and the Preframe Coverage Theorem

`PaperLib.Order.Frame.PreframeCoverage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Frame/PreframeCoverage.lean) · 47 public theorems · 29 definitions · 1,339 lines

This module constructs the free bounded distributive lattice `Order.FreeBoundedDistrib S` and free frame `Order.FreeSupFrame S` over a join-semilattice with bottom `[SemilatticeSup S] [OrderBot S]`, defines preframe homomorphisms `Order.PreframeMorphism` and preframe congruences `Order.PreframeCongruence`, establishes the equivalence between presented join-semilattice frames `Order.PresentedSupFrame S R` and generator-relation frame presentations `Order.GenPresentedFrame S (Order.PresentedSupFrame.supPresentationRel R)`, and proves the Johnstone–Vickers preframe coverage theorem. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Order.FreeBoundedDistrib`, `Order.FreeBoundedDistrib.mkFinset`, `Order.FreeBoundedDistrib.of`, `Order.FreeBoundedDistrib.liftInf`, `Order.FreeBoundedDistrib.lift`: free bounded distributive lattice over `[SemilatticeSup S] [OrderBot S]` and its universal extensions.
- `Order.FreeSupFrame`, `Order.FreeSupFrame.of`, `Order.FreeSupFrame.liftIdeal`, `Order.FreeSupFrame.lift`: join-semilattice free frame realized as the ideal completion `Order.Ideal (Order.FreeBoundedDistrib S)`.
- `Order.PreframeMorphism`, `FrameHom.toPreframeMorphism`, `Order.PreframeCongruence`, `Order.PreframeCongruence.closure`, `Order.PreframeCongruence.ker`: preframe homomorphisms (preserving `⊤`, `⊓`, and nonempty directed joins) and preframe congruences.
- `Order.PresentedSupFrame`, `Order.PresentedSupFrame.mkHom`, `Order.PresentedSupFrame.of`, `Order.PresentedSupFrame.lift`, `Order.PresentedSupFrame.supPresentationRel`, `Order.PresentedSupFrame.liftFreePreframe`, `Order.PresentedSupFrame.liftPreframe`: quotient frames modulo relations on `Order.FreeSupFrame S` and their free preframe extensions.

**Main results**

- `Order.FreeBoundedDistrib.lift_unique`, `Order.FreeSupFrame.lift_unique`, `Order.PresentedSupFrame.lift_unique`: uniqueness in the universal properties of `Order.FreeBoundedDistrib`, `Order.FreeSupFrame`, and `Order.PresentedSupFrame`.
- `Order.FreeSupFrame.mem_sSup_of_directedOn`: characterization of nonempty directed joins in `Order.Ideal D` as set-theoretic unions.
- `Order.PresentedSupFrame.equivGenPresentedFrame`: order isomorphism between `Order.PresentedSupFrame S R` and `Order.GenPresentedFrame S (supPresentationRel R)`.
- `Order.PresentedSupFrame.preframeClosure_eq_frameClosure`: Johnstone–Vickers preframe coverage theorem identifying preframe congruence closure with frame congruence closure under generator-join stability.
- `Order.PresentedSupFrame.liftPreframe_of`, `Order.PresentedSupFrame.liftPreframe_unique`: universal preframe extension out of `Order.PresentedSupFrame S R`.

**Literature-linked results**

- *theorem, exact match* — Johnstone–Vickers preframe coverage theorem: preframe congruence closure equals frame congruence closure for join-stable relations. (3 declarations; Johnstone & Vickers 1991)

**Sources**: [Johnstone & Vickers 1991](https://doi.org/10.1007/bfb0084221), *Preframe presentations present*; Vickers 1989, *Topology via Logic*


### Free Frames, Frame Congruences, Presentations, and Free-Frame Coproducts

`PaperLib.Order.Frame.Presentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Frame/Presentation.lean) · 102 public theorems · 34 definitions · 1,465 lines

Develops the algebraic and universal theory of frames:

1. The free frame `Order.FreeFrame G` on a type of generators `G : Type u` (upward-closed families of finite subsets of `G`), its universal property `Order.FreeFrame.lift`, generator extensionality `Order.FreeFrame.hom_ext`, compactness of principal and finite-union generators, compact generation (`IsCompactlyGenerated`), and continuity (`Order.IsContinuousPreorder`).
2. The Alexandrov lower-set frame `Order.FreePosetFrame P` on a preorder `P : Type u`, its universal properties for join-preserving and flat monotone maps (`Order.FreePosetFrame.liftSup`, `Order.FreePosetFrame.lift`, `Order.FreePosetFrame.isFlat_iff_exists_frameHom`), and the identification of its localic points with filters of `P` / ideals of `Pᵒᵈ` (`Order.FreePosetFrame.ptOrderIsoIdealDual`, `Order.FreePosetFrame.ptOrderIsoIdeal`).
3. Frame congruences `Order.FrameCon L`, their complete lattice structure, generated congruences `Order.FrameCon.generate`, quotient frames `Order.FrameCon.Quotient`, and frame presentations by generators and relations `Order.FramePresentation G R`.
4. The coproduct `Order.FreeFrameCoprod L G` of an arbitrary frame `L` with a free frame `Order.FreeFrame G`, modeled by monotone functions `(Finset G, ⊆) → L`, with canonical injections `Order.FreeFrameCoprod.inl`, `Order.FreeFrameCoprod.inr` and universal pairing `Order.FreeFrameCoprod.lift`.
5. Concrete `[Nontrivial]` non-vacuity witnesses on `FreeFrame Bool`, the Boolean presentation `FramePresentation Bool R ≃o (Bool → Prop)`, and `FreeFrameCoprod Prop Bool`.

**Main declarations**

- `Order.FreeFrame`, `Order.FreeFrame.of`, `Order.FreeFrame.principal`, `Order.FreeFrame.finsetCompact`, `Order.FreeFrame.lift`, `Order.FreeFrame.hom_ext`, `Order.FreeFrame.isCompactElement_principal`, `Order.FreeFrame.isCompactElement_finsetCompact`, `Order.FreeFrame.instIsCompactlyGenerated`: free frame on a set of generators and its universal and compactness properties.
- `Order.FreePosetFrame`, `Order.FreePosetFrame.of`, `Order.FreePosetFrame.IsFlat`, `Order.FreePosetFrame.liftSup`, `Order.FreePosetFrame.lift`, `Order.FreePosetFrame.isFlat_iff_exists_frameHom`, `Order.FreePosetFrame.liftInfTop`, `Order.FreePosetFrame.hom_ext`, `Order.FreePosetFrame.ptOrderIsoIdealDual`, `Order.FreePosetFrame.ptOrderIsoIdeal`: Alexandrov lower-set frame on a preorder, flatness criterion, and point-ideal duality.
- `Order.FrameCon`, `Order.FrameCon.generate`, `Order.FrameCon.Quotient`, `Order.FrameCon.mkHom`, `Order.FrameCon.lift`, `Order.FrameCon.hom_ext`, `Order.FrameCon.ker`, `Order.FramePresentation`, `Order.FramePresentation.of`, `Order.FramePresentation.rel_eq`, `Order.FramePresentation.lift`, `Order.FramePresentation.hom_ext`: frame congruences, quotients, and presentations.
- `Order.FreeFrameCoprod`, `Order.FreeFrameCoprod.inl`, `Order.FreeFrameCoprod.inr`, `Order.FreeFrameCoprod.lift`, `Order.FreeFrameCoprod.hom_ext`: coproduct of a frame with a free frame.
- `Order.FreeFrame.instNontrivial`, `Order.boolPresentationOrderIso`, `Order.FreeFrameCoprod.instNontrivial`: concrete non-vacuity witnesses.

**Literature-linked results**

- *theorem, exact match* — Universal properties of free frames, quotient frames modulo congruences, presentations, and coproducts with free frames. (6 declarations; Picado & Pultr 2012)

**Sources**: Johnstone 1982, *Stone Spaces*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; Vickers 1989, *Topology via Logic*


### Rather-Below Separation, Way-Below Continuity, Ideal Frames, and Stone–Coherent Duality

`PaperLib.Order.Frame.Regular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Frame/Regular.lean) · 67 public theorems · 13 definitions · 960 lines

This module develops point-free separation axioms via the rather-below relation `Order.RatherBelow` ($\neg a \vee b = \top$), establishing the hierarchy `CompleteBooleanAlgebra → IsRegularFrame → IsFitFrame → IsSubfitFrame`, sublocale characterizations of fitness and subfitness in terms of `Sublocale.closedSublocale` and `Sublocale.openSublocale`, and the equivalence between frame regularity of `TopologicalSpace.Opens X` and topological regularity `RegularSpace X`. It then formalizes the way-below relation `Order.WayBelow`, continuous preorders `Order.IsContinuousPreorder`, the compact-top bridge `RatherBelow x y → WayBelow x y` and continuity of compact-top regular frames, zero-dimensionality of compactly generated regular frames, coherent frames `Order.IsCoherentFrame`, the frame and coherence structures on `Order.Ideal D` for bounded distributive lattices `D`, and the Stone–coherent representation `A ≃o Order.Ideal (CompactElements A)`.

**Main declarations**

- `Order.RatherBelow`: the point-free rather-below (well-inside) relation $a \prec b$ defined by `aᶜ ⊔ b = ⊤`, with existential disjoint-supplement characterization, closure laws, and topological bridge `TopologicalSpace.Opens.ratherBelow_iff`.
- `Order.IsRegularFrame`, `Order.IsFitFrame`, `Order.IsSubfitFrame`: regular, fit, and subfit frame typeclasses, the implication chain `CompleteBooleanAlgebra → IsRegularFrame → IsFitFrame → IsSubfitFrame`, canonical open/closed sublocale characterizations (`Order.isFitFrame_iff_forall_closed_eq_sInf_open`, `Order.isFitFrame_iff_forall_sublocale_eq_sInf_open`, `Order.isSubfitFrame_iff_forall_open_eq_sSup_closed`), `TopologicalSpace.Opens.isRegularFrame_iff_regularSpace`, and `[Nontrivial]` positive (`Bool`) and negative (`Fin 3`, `Order.setOf_ratherBelow_one_fin_three`) witnesses.
- `Order.WayBelow`, `Order.IsContinuousPreorder`: the way-below approximation relation $x \ll y$ and continuous preorders, bridge from `IsCompactlyGenerated`, compact-top bridges (`Order.RatherBelow.wayBelow_of_isCompactElement`, `Order.RatherBelow.wayBelow_of_isCompactElement_top`, `Order.isContinuousPreorder_of_isRegularFrame`), `[Nontrivial]` negative witness `Order.not_isContinuousPreorder_punctured_bool_mul_withTop_nat`, and zero-dimensionality of compactly generated regular frames (`IsCompactElement.compl_sup_eq_top`).
- `Order.CompactElements`, `Order.IsCoherentFrame`, `Order.Ideal.instFrame`, `Order.Ideal.instIsCoherentFrame`, `Order.Ideal.principalOrderIsoCompact`, `Order.CoherentFrame.orderIsoIdealCompact`: bundled compact elements, coherent frames, ideal frames of bounded distributive lattices, bounded lattice isomorphism between `D` and `CompactElements (Order.Ideal D)`, Stone–coherent representation of coherent frames, and `[Nontrivial]` positive (`Fin 3`) and negative (`Set ℕ`) witnesses.

**Literature-linked results**

- *theorem, exact match* — Sublocale characterizations of fit and subfit frames via meets of open sublocales and joins of closed sublocales. (3 declarations; Picado & Pultr 2014)
- *theorem, exact match* — Continuity of compact regular frames and Stone–coherent ideal representation of coherent frames. (2 declarations; Gierz, Hofmann, Keimel et al. 1980)

**Sources**: Johnstone 1982, *Stone Spaces*; [Picado & Pultr 2014](https://doi.org/10.1007/s10485-014-9366-7), *More on Subfitness and Fitness*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Hofmann & Lawson 1978](https://doi.org/10.1090/s0002-9947-1978-0515540-7), *The Spectral Theory of Distributive Continuous Lattices*


### Semiframes, Compatibility Calculus, and Morphisms

`PaperLib.Order.Frame.Semiframe.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Frame/Semiframe/Basic.lean) · 88 public theorems · 18 definitions · 769 lines

This module develops the axiomatic foundation of **semiframes**: complete lattices equipped with a symmetric compatibility relation that is reflexive on non-bottom elements and distributes over arbitrary suprema (`PaperLib.Semiframe`). Unlike frames, semiframes do not require binary meets to distribute over joins; instead, the primitive compatibility relation abstracts overlap of elements and is reflected by semiframe morphisms.

**Main definitions**

- `PaperLib.Semiframe`: typeclass extending `CompleteLattice` with `compatSet : Set (α × α)`, defining the binary relation `PaperLib.Semiframe.compat` satisfying symmetry, proper reflexivity, and arbitrary supremum distributivity.
- `PaperLib.Semiframe.ofSup`, `PaperLib.Semiframe.ofOrderFrame`, `PaperLib.Semiframe.instPUnit`, `PaperLib.Semiframe.powerset`: canonical semiframe constructors and instances.
- `PaperLib.CompleteJoinHom`: arbitrary-supremum- and top-preserving morphisms between complete lattices.
- `PaperLib.SemiframeHom`: complete join-semilattice morphisms that reflect compatibility.
- `PaperLib.SemiframeIso`: order isomorphisms between semiframes that preserve and reflect compatibility, together with `PaperLib.SemiframeIso.ofBijective`.

**Main results**

- Compatibility calculus: `PaperLib.Semiframe.compat_symm`, `PaperLib.Semiframe.compat_self_of_ne_bot`, `PaperLib.Semiframe.compat_sSup_iff`, `PaperLib.Semiframe.compat_comm`, `PaperLib.Semiframe.not_compat_bot_right`, `PaperLib.Semiframe.not_compat_bot_left`, `PaperLib.Semiframe.not_compat_bot_bot`, `PaperLib.Semiframe.compat_self_iff`, `PaperLib.Semiframe.compat_top_iff`, `PaperLib.Semiframe.top_compat_iff`, `PaperLib.Semiframe.compat_top_top_iff`, `PaperLib.Semiframe.ne_bot_of_compat_left`, `PaperLib.Semiframe.ne_bot_of_compat_right`, `PaperLib.Semiframe.compat_mono_right`, `PaperLib.Semiframe.compat_mono_left`, `PaperLib.Semiframe.compat_mono`, `PaperLib.Semiframe.compat_of_ne_bot_le`, `PaperLib.Semiframe.compat_sup_iff`, `PaperLib.Semiframe.sup_compat_iff`, `PaperLib.Semiframe.compat_iSup_iff`, `PaperLib.Semiframe.iSup_compat_iff`, and `PaperLib.Semiframe.sSup_compat_iff`.
- Constructor characterizations and witnesses: `PaperLib.Semiframe.ofSup_compat`, `PaperLib.Semiframe.ofOrderFrame_compat`, `PaperLib.Semiframe.not_compat_punit`, `PaperLib.Semiframe.not_compat_top_punit`, `PaperLib.Semiframe.powerset_compat`, and `PaperLib.Semiframe.compat_top_powerset`.
- Morphism and isomorphism laws: preservation of `⊥`, binary/indexed suprema, monotonicity, categorical unit/associativity laws, `PaperLib.SemiframeIso.toSemiframeHom_injective`, and `PaperLib.SemiframeIso.exists_bijective_semiframeHom_not_map_compat`.

**Literature-linked results**

- *theorem, exact match* — Compatibility calculus over joins and contravariant reflection under semiframe morphisms, showing bijective homomorphisms need not be semiframe isomorphisms. (7 declarations; Gabbay 2026)

**Sources**: [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; Johnstone 1982, *Stone Spaces*; [Gabbay 2026](https://doi.org/10.1017/s096012952510042x), *Semiframes: the algebra of semitopologies and actionable coalitions*


### Semifilters, Abstract Points, Compatibility Systems, Regularity, and Straddling

`PaperLib.Order.Frame.Semiframe.Semifilter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Frame/Semiframe/Semifilter.lean) · 155 public theorems · 25 definitions · 1,135 lines

This module develops the point-free duality, compatibility-system, abstract-community, regularity, and straddling theory of **semiframes** (`PaperLib.Semiframe`) under standard Lean axioms:

1. **Semifilters, maximal semifilters, and abstract points**: prime and completely prime subsets (`PaperLib.Semiframe.IsPrimeSet`, `PaperLib.Semiframe.IsCompletelyPrimeSet`), pairwise-compatible subsets (`PaperLib.Semiframe.IsCompatSet`), semifilters (`PaperLib.Semiframe.IsSemifilter`), maximal semifilters (`PaperLib.Semiframe.IsMaximalSemifilter`), abstract points (`PaperLib.Semiframe.IsAbstractPoint`, `PaperLib.Semiframe.AbstractPoint`), equivalence of primality and complete primality on finite semiframes, directed/chain unions, and Zorn extension (`PaperLib.Semiframe.IsSemifilter.exists_maximal`).
2. **Open-point representation, spatiality, and contravariant point pullback**: open-point sets (`PaperLib.Semiframe.openSet`), supremum/monotonicity/compatibility preservation, $T_0$ separation, spatial semiframes (`PaperLib.Semiframe.IsSpatial`), and contravariant pullback of abstract points along semiframe homomorphisms (`PaperLib.SemiframeHom.comapPoint`).
3. **Transitive elements and compatibility systems**: element-set and set-set compatibility (`PaperLib.Semiframe.CompatElemSet`, `PaperLib.Semiframe.CompatSets`), transitive elements (`PaperLib.Semiframe.IsTransitiveElem`), element compatibility systems (`PaperLib.Semiframe.compatSys`) with the five-way `List.TFAE` characterization (`PaperLib.Semiframe.isTransitiveElem_tfae`), and set compatibility systems (`PaperLib.Semiframe.setCompatSys`) with maximal-semifilter characterizations (`PaperLib.Semiframe.isMaximalSemifilter_iff_forall_compatElemSet`, `PaperLib.Semiframe.isMaximalSemifilter_tfae`).
4. **Strong compatibility, abstract communities, and regularity**: strongly compatible sets and semiframes (`PaperLib.Semiframe.IsStronglyCompatSet`, `PaperLib.Semiframe.IsStronglyCompat`), complement suprema and abstract communities (`PaperLib.Semiframe.complSup`, `PaperLib.Semiframe.compatComplSup`, `PaperLib.Semiframe.elemCompatComplSup`, `PaperLib.Semiframe.abstractCommunity`) with universal supremum characterizations, and quasiregular, weakly regular, and regular semifilters (`PaperLib.Semiframe.IsQuasiregularSet`, `PaperLib.Semiframe.IsWeaklyRegularSet`, `PaperLib.Semiframe.IsRegularSet`, `PaperLib.Semiframe.IsSemifilter.isRegularSet_iff_weaklyRegular_and_stronglyCompat`).
5. **Straddling relation and powerset benchmarks**: the straddling relation (`PaperLib.Semiframe.Straddles`) recovering compatibility and order on non-bottom elements, together with concrete positive principal-point regular witnesses and negative maximal-nonprime separation on powerset semiframes.

**Main definitions**

- `PaperLib.Semiframe.IsPrimeSet`, `PaperLib.Semiframe.IsCompletelyPrimeSet`, `PaperLib.Semiframe.IsCompatSet`, `PaperLib.Semiframe.IsSemifilter`, `PaperLib.Semiframe.IsMaximalSemifilter`, `PaperLib.Semiframe.IsAbstractPoint`, `PaperLib.Semiframe.AbstractPoint`
- `PaperLib.Semiframe.openSet`, `PaperLib.Semiframe.IsSpatial`, `PaperLib.SemiframeHom.comapPoint`
- `PaperLib.Semiframe.CompatElemSet`, `PaperLib.Semiframe.CompatSets`, `PaperLib.Semiframe.IsTransitiveElem`, `PaperLib.Semiframe.compatSys`, `PaperLib.Semiframe.setCompatSys`
- `PaperLib.Semiframe.IsStronglyCompatSet`, `PaperLib.Semiframe.IsStronglyCompat`, `PaperLib.Semiframe.complSup`, `PaperLib.Semiframe.compatComplSup`, `PaperLib.Semiframe.elemCompatComplSup`, `PaperLib.Semiframe.abstractCommunity`, `PaperLib.Semiframe.IsQuasiregularSet`, `PaperLib.Semiframe.IsWeaklyRegularSet`, `PaperLib.Semiframe.IsRegularSet`, `PaperLib.Semiframe.Straddles`

**Main results**

- `PaperLib.Semiframe.isPrimeSet_iff_isCompletelyPrimeSet_of_finite`, `PaperLib.Semiframe.isSemifilter_sUnion_chain`, `PaperLib.Semiframe.IsSemifilter.exists_maximal`
- `PaperLib.Semiframe.openSet_sSup`, `PaperLib.Semiframe.forall_mem_openSet_iff_eq`, `PaperLib.Semiframe.IsSpatial.le_iff_openSet_subset`, `PaperLib.Semiframe.IsSpatial.compat_iff_openSet_inter_nonempty`, `PaperLib.Semiframe.IsSpatial.openSet_injective`
- `PaperLib.Semiframe.isTransitiveElem_tfae`, `PaperLib.Semiframe.isMaximalSemifilter_iff_forall_compatElemSet`, `PaperLib.Semiframe.isMaximalSemifilter_tfae`
- `PaperLib.Semiframe.isStronglyCompatSet_tfae_of_bot_not_mem`, `PaperLib.Semiframe.IsSemifilter.isStronglyCompatSet_tfae`, `PaperLib.Semiframe.abstractCommunity_eq_sSup`, `PaperLib.Semiframe.le_abstractCommunity_iff`, `PaperLib.Semiframe.IsSemifilter.isRegularSet_iff_weaklyRegular_and_stronglyCompat`
- `PaperLib.Semiframe.compat_iff_eq_or_straddles`, `PaperLib.Semiframe.le_iff_eq_or_straddles_and_not_straddles`, `PaperLib.Semiframe.isRegularSet_compatSys_singleton_powerset`, `PaperLib.Semiframe.exists_maximalSemifilter_sInf_eq_bot_not_isPrimeSet`

**Literature-linked results**

- *theorem, exact match* — Existence of maximal semifilters, spatiality via open sets of abstract points, characterizations of transitive elements/maximal semifilters/regular communities, and straddling. (8 declarations; Gabbay 2026)

**Sources**: [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; Johnstone 1982, *Stone Spaces*; [Gabbay 2026](https://doi.org/10.1017/s096012952510042x), *Semiframes: the algebra of semitopologies and actionable coalitions*


### Predicative Posetal Adjoint Functor Theorem and Heyting Implication

`PaperLib.Order.Frame.SmallJoinFrame.Adjoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Frame/SmallJoinFrame/Adjoint.lean) · 24 public theorems · 5 definitions · 373 lines

The predicative posetal Adjoint Functor Theorem for `PaperLib.Order.SmallJoinFrame.{v, w}` equipped with a small basis, together with the resulting Heyting implication `PaperLib.Order.SmallJoinFrame.himp`, right adjoints of `PaperLib.Order.SmallFrameHom`, perfect morphisms (`PaperLib.Order.SmallFrameHom.IsPerfect`), and way-below preservation.

**Main definitions**

- `PaperLib.Order.SmallJoinFrame.rightAdjointFun`: candidate right adjoint `y ↦ famSup (fun p : Shrink {i : B.index // h (B.elem i) ≤ y} ↦ ...)` of a map out of a `SmallJoinFrame` equipped with a `SmallIntensionalBasis`.
- `PaperLib.Order.SmallJoinFrame.himp`, `PaperLib.Order.SmallJoinFrame.toHeytingAlgebra`: predicative Heyting implication and `HeytingAlgebra` structure on any `SmallJoinFrame.{v, w}` admitting a `SmallIntensionalBasis.{v, w}`.
- `PaperLib.Order.SmallFrameHom.rightAdjoint`: right adjoint of a `SmallFrameHom` when the domain carries a small basis.
- `PaperLib.Order.SmallFrameHom.IsPerfect`: predicate asserting `f.rightAdjoint B` preserves small-directed joins.

**Main results**

- `PaperLib.Order.SmallJoinFrame.galoisConnection_of_map_famSup`: constructs a Galois connection `(h, rightAdjointFun B h)` for any monotone `Type w`-join-preserving map `h`.
- `PaperLib.Order.SmallJoinFrame.posetalAdjointFunctorTheorem`: a monotone map preserves `famSup` iff it admits a right adjoint.
- `PaperLib.Order.SmallFrameHom.gc`, `PaperLib.Order.SmallFrameHom.rightAdjoint_comp`: Galois connection and contravariant functoriality for `SmallFrameHom.rightAdjoint`.
- `PaperLib.Order.SmallFrameHom.IsPerfect.map_smallWayBelow`, `PaperLib.Order.SmallFrameHom.IsPerfect.map_isSmallCompact`: perfect homomorphisms preserve `SmallWayBelow` and `IsSmallCompact`.

**Literature-linked results**

- *theorem, close match* — Predicative posetal Adjoint Functor Theorem, frame homomorphism right-adjoint Galois connections, and preservation of compactness/way-below by perfect maps. (5 declarations; Sambin 2003)

**Sources**: [Sambin 2003](https://doi.org/10.1016/s0304-3975(02)00704-1), *Some points in formal topology*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; Vickers 1989, *Topology via Logic*


### Predicative Small-Join Frames and Frame Homomorphisms

`PaperLib.Order.Frame.SmallJoinFrame.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Frame/SmallJoinFrame/Basic.lean) · 61 public theorems · 15 definitions · 691 lines

Universe-polymorphic frames whose join operation is restricted to families indexed by types in a specified universe `Type w`, without assuming arbitrary subset joins (`sSup : Set L → L`). When `L : Type (u + 1)` and `w = u`, this models the large and locally small frames of predicative locale theory.

**Main definitions**

- `PaperLib.Order.Fam`, `PaperLib.Order.Fam.reindex`, `PaperLib.Order.Fam.map`: `Type w`-indexed families `(I : Type w) × (I → A)` on a type `A`.
- `PaperLib.Order.IsEmbedding`: proposition-valued fiber characterization of embeddings.
- `PaperLib.Order.FamSup`: typeclass providing `famSup : {I : Type w} → (I → L) → L`.
- `PaperLib.Order.SmallJoinFrame`, `PaperLib.Order.SmallJoinFrame.ofMinimalAxioms`: bounded lattice with all `Type w`-indexed joins over which binary meets distribute, plus a minimal-axiom constructor recovering `⊥` and `⊔` from empty and binary joins.
- `PaperLib.Order.SmallJoinFrame.ofFrame`, `PaperLib.Order.SmallJoinFrame.instULift`: bridges from Mathlib's `Order.Frame` and universe lifting along `ULift`.
- `PaperLib.Order.SmallFrameHom`: morphisms preserving `⊤`, `⊓`, and `Type w`-indexed joins.
- `PaperLib.Order.SmallSubsetOrUniv`: concrete nontrivial `SmallJoinFrame.{u + 1, u}` separating small-join frames from complete frames.

**Main results**

- `PaperLib.Order.isEmbedding_iff_injective`: equivalence between fiber subsingleton embeddings and `Function.Injective`.
- `PaperLib.Order.SmallJoinFrame.bot_eq_famSup`, `PaperLib.Order.SmallJoinFrame.sup_eq_famSup`, `PaperLib.Order.SmallJoinFrame.inf_sup_left`, `PaperLib.Order.SmallJoinFrame.famSup_comm`, `PaperLib.Order.SmallJoinFrame.famSup_sigma`: small-join calculus and finite distributivity.
- `PaperLib.Order.SmallSubsetOrUniv.not_distrib_lub_smallSubsetOrUniv`: `Type (u + 1)`-indexed least upper bounds in `SmallSubsetOrUniv` violate distributivity.

**Literature-linked results**

- *theorem, close match* — Infinite distributivity over small-indexed families and non-frame counterexample. (4 declarations; Sambin 2003)

**Sources**: [Sambin 2003](https://doi.org/10.1016/s0304-3975(02)00704-1), *Some points in formal topology*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; Vickers 1989, *Topology via Logic*


### Bases, Directed Families, Way-Below, Well-Inside, Spectral and Stone Small-Join Frames

`PaperLib.Order.Frame.SmallJoinFrame.Basis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Frame/SmallJoinFrame/Basis.lean) · 53 public theorems · 17 definitions · 844 lines

Predicative small bases (`PaperLib.Order.SmallBasis`, `PaperLib.Order.SmallIntensionalBasis`), directed `Type w` families (`PaperLib.Order.IsSmallDirected`), directification over `List I`, extensionalization via image factorization, the way-below (`PaperLib.Order.SmallWayBelow`) and well-inside (`PaperLib.Order.SmallWellInside`) relations, compact opens (`PaperLib.Order.IsSmallCompact`), clopens (`PaperLib.Order.IsSmallClopen`), and predicative spectral (`PaperLib.Order.IsSmallSpectral`) and Stone (`PaperLib.Order.IsSmallStone`) small-join frames.

**Main definitions**

- `PaperLib.Order.IsSmallDirected`: `Nonempty I ∧ Directed (· ≤ ·) f` for `Type w`-indexed families.
- `PaperLib.Order.listSup`: finite-join lift `List.foldr (· ⊔ ·) ⊥` over lists in `I`.
- `PaperLib.Order.SmallIntensionalBasis`, `PaperLib.Order.SmallBasis`: specified small bases covering every element by a directed subfamily (`PaperLib.Order.SmallIntensionalBasis.toSmallBasis`, `PaperLib.Order.SmallIntensionalBasis.ofUndirected`).
- `PaperLib.Order.SmallWayBelow`, `PaperLib.Order.IsSmallCompact`, `PaperLib.Order.IsSmallCompactFrame`: predicative way-below relation `u ≪_w v` over `Type w`-indexed directed families, compact elements, and compact frames.
- `PaperLib.Order.SmallWellInside`, `PaperLib.Order.IsSmallClopen`: complementation-witnessed `u ≺ v` and clopen elements.
- `PaperLib.Order.IsSmallSpectral`, `PaperLib.Order.IsSmallStone`: predicative spectral and Stone conditions requiring `Small.{w}` on compact opens and clopens.

**Main results**

- `PaperLib.Order.famSup_listSup_eq`: directification of an arbitrary `Type w`-indexed family via `listSup`.
- `PaperLib.Order.SmallWellInside.smallWayBelow`, `PaperLib.Order.IsSmallStone.smallWayBelow_implies_wellInside`, `PaperLib.Order.IsSmallStone.isSmallCompact_iff_isSmallClopen`, `PaperLib.Order.IsSmallStone.toIsSmallSpectral`: compact-clopen duality in compact and Stone small-join frames.
- `PaperLib.Order.IsSmallSpectral.le_iff_forall_compact`, `PaperLib.Order.SmallIntensionalBasis.exists_eq_of_isSmallCompact`, `PaperLib.Order.IsSmallSpectral.toSmallBasis`: order determination and canonical extensional small basis of compact opens in spectral small-join frames.

**Literature-linked results**

- *theorem, close match* — Finite-join directification, well-inside implies way-below, coincidence of compact and clopen elements in Stone frames, and order determination by compact opens in spectral frames. (6 declarations; Sambin 2003; Johnstone 1982)

**Sources**: [Sambin 2003](https://doi.org/10.1016/s0304-3975(02)00704-1), *Some points in formal topology*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; Johnstone 1982, *Stone Spaces*


### Right Adjoints of Frame Homomorphisms and Subframes

`PaperLib.Order.Frame.Subframe` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Frame/Subframe.lean) · 106 public theorems · 15 definitions · 829 lines

Monotone right adjoints of supremum-preserving and frame homomorphisms (`sSupHom.rightAdjoint`, `FrameHom.rightAdjoint`), surjectivity and order-reflection Galois insertion/coinsertion criteria, Frobenius–Heyting reciprocity on frames (`FrameHom.rightAdjoint_himp`), predicate and `SetLike` bundled subframes (`Order.IsSubframe`, `Subframe`), their complete lattice structure, subframe closure and structural induction (`Subframe.closure`, `Subframe.gi`, `Subframe.closure_induction`), covariant and contravariant functoriality (`Subframe.map`, `Subframe.comap`, `FrameHom.range`, `FrameHom.rangeRestrict`), and `[Nontrivial]` witnesses on `Fin 3` and `Set ℚ`.

**Main declarations**

- `sSupHom.rightAdjoint`, `sSupHom.gc`: `sInf`-preserving right adjoint `y ↦ sSup {x | f x ≤ y}` of a join-preserving map between complete lattices and its Galois connection.
- `FrameHom.rightAdjoint`, `FrameHom.gc`, `FrameHom.giOfSurjective`, `FrameHom.gciOfOrderReflecting`, `FrameHom.map_himp_le`, `FrameHom.rightAdjoint_himp`: right adjoint of a frame homomorphism, surjectivity and order-reflection characterizations, and Frobenius–Heyting reciprocity.
- `Order.IsSubframe`, `Subframe`, `Subframe.subtype`: predicate and `SetLike` bundled subframes of a frame `L`, inheriting `CompleteLattice` and `Order.Frame` with injective `FrameHom` inclusion.
- `Subframe.closure`, `Subframe.gi`, `Subframe.closure_induction`: generated subframe, Galois insertion into `Set L`, and structural induction principle.
- `Subframe.map`, `Subframe.comap`, `Subframe.gc_map_comap`, `Subframe.map_closure`, `FrameHom.range`, `FrameHom.rangeRestrict`: direct image, preimage, adjunction, closure transport, and surjective corestriction onto the homomorphic range.
- `Order.isSubframe_pair_zero_two_fin_three`, `Order.not_isSubframe_pair_zero_one_fin_three`, `Order.not_isSubframe_pair_one_two_fin_three`, `Subframe.opensRat`, `Subframe.not_mem_opensRat_compl_Ioi_zero`: `[Nontrivial]` witnesses on `Fin 3` and `Set ℚ`.

**Literature-linked results**

- *theorem, exact match* — Galois connection of a frame homomorphism and its right adjoint, surjectivity criteria, and Frobenius–Heyting reciprocity. (5 declarations; Picado & Pultr 2012)

**Sources**: [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; Johnstone 1982, *Stone Spaces*


### Zero-Dimensional Frames, Ultraparacompact Locales, and Grothendieck Boolean Duality

`PaperLib.Order.Frame.Ultraparacompact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Frame/Ultraparacompact.lean) · 111 public theorems · 44 definitions · 1,464 lines

Develops the Boolean algebra `Order.ComplementedElements L`, zero-dimensional frames `Order.IsZeroDimensionalFrame`, covers, partitions, and ultraparacompact (strongly zero-dimensional) frames `Order.IsUltraparacompactFrame`. Introduces `Order.GrothendieckBoolTopology`, `Order.GrothendieckBoolHom`, and `GrothendieckBoolAlg`; constructs the subcanonical site `Order.GrothendieckBoolTopology.toInfSiteTopology`; proves categorical duality `UltraparacompactLocale.{u}ᵒᵖ ≌ GrothendieckBoolAlg.{u}` and its profinite clopen specialization; proves Johnstone's pairwise-disjoint site criterion; and gives separation and sharpness witnesses.

**Main declarations**

- `Order.ComplementedElements`, `Order.ComplementedElements.instBooleanAlgebra`, `Order.ComplementedElements.map`, `TopologicalSpace.Opens.complementedElementsOrderIsoClopens`, `Order.IsZeroDimensionalFrame`, `Order.IsOpenCover`, `Order.CoverRefines`, `Order.IsExtendedPartition`, `Order.IsPartition`, `Order.IsUltraparacompactFrame`, `Order.IsExtendedPartition.isComplemented_of_mem`, `Order.isUltraparacompactFrame_of_isCompactElement_top`.
- `Order.IsBoolPartition`, `Order.boolPartitionComp`, `Order.GrothendieckBoolTopology`, `Order.GrothendieckBoolTopology.finitePartitions`, `Order.GrothendieckBoolTopology.completePartitions`, `Order.ComplementedElements.grothendieckTopology`, `Order.GrothendieckBoolHom`, `GrothendieckBoolAlg`, `Order.GrothendieckBoolTopology.toInfSiteTopology`, `Order.GrothendieckBoolTopology.isSubcanonical_toInfSiteTopology`, `Order.GrothendieckBoolTopology.principalOrderIsoComplemented`, `Order.GrothendieckBoolTopology.instIsUltraparacompactFrameJIdeal`.
- `Order.UltraparacompactFrame.orderIsoJIdeal`, `UltraparacompactLocale`, `UltraparacompactLocale.grothendieckDuality`, `GrothendieckBoolAlg.ultraparacompactDuality`, `Profinite.grothendieckBoolAlgIsoClopensFinitePartitions`, `Order.JIdeal.isUltraparacompactFrame_of_disjoint_covers`, `Order.DisjointCoverInd`, `Order.disjointCoverTopology`, `Order.disjointCoverLiftFrameHom`, `Order.isUltraparacompactFrame_jIdeal_disjointCoverTopology`.
- `Order.instIsUltraparacompactFrameOfSubsingleton`, `Set.instIsUltraparacompactFrame`, `Order.GrothendieckBoolTopology.finitePartitions_ne_completePartitions_set_nat`, `Order.forall_isOpenCover_exists_isPartition_refines_fin_three`, `Order.not_isZeroDimensionalFrame_fin_three`, `Order.not_isUltraparacompactFrame_fin_three`.

**Literature-linked results**

- *theorem, close match* — Duality between ultraparacompact (strongly zero-dimensional) locales and Grothendieck Boolean algebras, and pairwise-disjoint site criterion. (3 declarations; Van Name 2013)

**Sources**: [Kou & Luo 2002](https://doi.org/10.1007/s101140000072), *Strongly Zero-Dimensional Locales*; [Van Name 2013](https://arxiv.org/abs/1306.6086), *Ultraparacompactness and Ultranormality*; Johnstone 1982, *Stone Spaces*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*


