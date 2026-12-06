# Domain Topology

Area `PaperLib.Topology.DomainTopology` of DeepMind's PaperLib: 31 modules, 1,507 public theorems, 293 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AValuation` | 45 | Heckmann's Three-Point Chain and $\mathbf{A}$-Valuations |
| `CSpace` | 10 | $c$-Spaces and Hoffmann's Complete Distributivity Characterization |
| `CoConsonance` | 51 | Consonance, Co-Consonance, Upper-Topology Sobriety, and Powerspace Bases |
| `CoSober` | 70 | Co-Sober Spaces, $k$-Irreducible Sets, and $\mathrm{KC}$/$\mathrm{US}$ Separation |
| `CompactSaturateds` | 57 | Compact Saturated Lattices and Complete Heyting Algebras in the Scott Topology |
| `ContinuousValuation` | 88 | Continuous Valuations, Weak Topology, and Valuation Endofunctors |
| `DirectedDetermined` | 28 | Directed-Determined Spaces, Product Sobriety, and Categories of DCPOs |
| `DirectedSpace` | 32 | Directed Spaces, $c$-Spaces, Locally Finitary Compact Spaces, and Joint Continuity |
| `DirectedTopCat` | 20 | Directed Spaces Category $\mathbf{DTop}$ and Subcategory Exponentials |
| `HSober` | 76 | Subset Systems, $H$-Sober Spaces, and Standard $H$-Completions |
| `HyperspaceFunctor` | 58 | Smyth and Hoare Hyperspace Functors on Topological Spaces |
| `NonHausdorffProper` | 46 | Non-Hausdorff Closed, Perfect, and Proper Maps and Quasi-Adjoints |
| `OmegaWellFiltered` | 30 | Countable Compactly Filtered Sets, $\mathrm{KF}_\omega$-Sobriety, Rudin Spaces, and Tapered Sets |
| `OpenWellFiltered` | 56 | $\omega$-Well-Filtered, Saturated Well-Filtered, and Open Well-Filtered Spaces |
| `PFWellFiltered` | 26 | Pointed-Filtered Well-Filtered Spaces, PF-Sober Spaces, and Rudin Spaces |
| `PrevisionFunctor` | 139 | Previsions, Forks, Convex Hoare Hyperspaces, and Prevision Functors |
| `ProjectiveLimit` | 88 | Projective Limits of Topological Spaces, $R$-Nice Endofunctors, and EP-Systems |
| `ReflectiveHull` | 32 | Reflective Hulls in the Category of $T_0$ Spaces |
| `RelCompact` | 43 | Domain-Theoretic Relative Compactness, $\ll$-Filtered Families, and the $\ll$-Rudin Lemma |
| `Rudin` | 67 | Topological Rudin Lemma, Directed Sets, KF-Sets, $d$-Spaces, and Well-Filtered Spaces |
| `ScottProduct` | 16 | Scott Topologies on Binary and Finite Products |
| `SemitopologicalCone` | 34 | Cone Convexity, Semitopological Cones, and Almost-Open Addition |
| `Skula` | 45 | Skula Topology, $\boldsymbol{\Pi}^0_2$ Subsets, and Cofinite-Open Dichotomy |
| `SmythPower` | 64 | The Smyth Power Space and Order-Topological Well-Filteredness |
| `Sobrification` | 69 | Standard Sobrification of Topological Spaces |
| `StablyCompact` | 13 | Stably Compact Spaces, $k_1$-Hausdorff Separation, and Co-Sobriety |
| `StrongDSpace` | 42 | Strong $d$-Spaces, Property R, and Scott-Topology Criteria |
| `Subcontinuation` | 65 | Lower Semicontinuous Functions, Continuation Functor, and Subcontinuation Functors |
| `UpperVietoris` | 67 | Upper and Lower Vietoris Topologies on Subset Families |
| `WeaklyHausdorff` | 24 | Weakly Hausdorff Spaces, Coherent Spaces, and Strongly Well-Filtered Spaces |
| `WellFilterification` | 6 | Well-Filterifications, $\omega$-Well-Filterifications, and Smyth Power Spaces |

### Heckmann's Three-Point Chain and $\mathbf{A}$-Valuations

`PaperLib.Topology.DomainTopology.AValuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/DomainTopology/AValuation.lean) · 45 public theorems · 8 definitions · 722 lines

This module develops Heckmann's three-valued valuation domain $\mathbf{A} = \{0 < m < 1\}$ (`TopologicalSpace.ThreePointChain`), the space of normalized Scott-continuous $\mathbf{A}$-valuations (`TopologicalSpace.AValuation X`), Dirac $\mathbf{A}$-valuations (`TopologicalSpace.AValuation.dirac`), the weak Vietoris topology with its specialization order and $T_0$ separation, continuous pushforward along continuous maps, the resulting endofunctor `TopCat.aValuationFunctor`, and positive and negative non-degenerate witnesses.

**Main declarations**

- `TopologicalSpace.ThreePointChain`: the linear bounded order $\{0 < m < 1\}$ together with its strictly monotone embedding `ThreePointChain.toENNReal` into `ENNReal`.
- `TopologicalSpace.AValuation`: strict ($\alpha(\emptyset) = 0$), normalized ($\alpha(X) = 1$), Scott-continuous maps $\alpha : \mathcal{O}(X) \to \mathbf{A}$ satisfying the zero-union and unit-intersection laws, equipped with `DFunLike`, pointwise `PartialOrder`, and `AValuation.dirac`.
- `TopologicalSpace.AValuation.box`, `TopologicalSpace.AValuation.diamond`, `TopologicalSpace.AValuation.instTopologicalSpace`, `TopologicalSpace.AValuation.specializes_iff_le`, `TopologicalSpace.AValuation.instT0Space`, `TopologicalSpace.AValuation.continuous_dirac`: the weak Vietoris topology on `AValuation X`, coincidence of specialization with reverse pointwise order, $T_0$ separation, and continuity of the Dirac map.
- `TopologicalSpace.AValuation.map`, `TopologicalSpace.AValuation.map_id`, `TopologicalSpace.AValuation.map_comp`, `TopologicalSpace.AValuation.map_dirac`, `TopCat.aValuationFunctor`: pushforward along continuous maps and the $\mathbf{A}$-valuation endofunctor on `TopCat.{u}`.
- `TopologicalSpace.AValuation.nontrivial_bool`, `TopologicalSpace.AValuation.not_exists_top_eq_zero`, `TopologicalSpace.AValuation.exists_scottContinuous_not_map_sup_of_eq_zero_bool`, `TopologicalSpace.AValuation.exists_monotone_not_scottContinuous_nat`: positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Heckmann's three-point valuation chain A = {0 &lt; m &lt; 1}, normalized Scott-continuous A-valuations with zero-union and unit-intersection laws, weak Vietoris box/diamond topology, specialization order, Dirac embedding, and the TopCat endofunctor. (45 declarations; Heckmann 1997; Heckmann 1996)

**Sources**: [Heckmann 1997](https://zbmath.org/?q=an%3A0911.68133), *Abstract valuations: A novel representation of Plotkin power domain and Vietoris hyperspace*; [Heckmann 1996](https://doi.org/10.1111/j.1749-6632.1996.tb49168.x), *Spaces of Valuations*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Gierz, Hofmann, Keimel et al. 2003](https://doi.org/10.1017/cbo9780511542725), *Continuous lattices and domains*


### $c$-Spaces and Hoffmann's Complete Distributivity Characterization

`PaperLib.Topology.DomainTopology.CSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/DomainTopology/CSpace.lean) · 10 public theorems · 2 definitions · 260 lines

This module defines Hoffmann's $c$-spaces (`TopologicalSpace.IsCSpace`), establishes their equivalence with complete distributivity of the open-set lattice `TopologicalSpace.Opens X` (`TopologicalSpace.IsCSpace.completelyDistribLatticeOpens`, `TopologicalSpace.isCSpace_iff_nonempty_completelyDistribLatticeOpens`), and provides `[Nontrivial]` positive and negative witnesses (discrete/Alexandrov spaces such as `Bool`, and `ℝ`).

**Main declarations**

- `TopologicalSpace.IsCSpace`: mixin class asserting that for every $x \in X$ and open neighborhood $U$ of $x$, there exists $y \in U$ such that $x \in \mathrm{int}(\uparrow y)$ with respect to the specialization preorder (`specializes`).
- `TopologicalSpace.isCSpace_iff`: unfolding characterization of `TopologicalSpace.IsCSpace`.
- `TopologicalSpace.IsCSpace.completelyDistribLatticeOpens`: for any $c$-space `X`, `TopologicalSpace.Opens X` is a `CompletelyDistribLattice`.
- `TopologicalSpace.isCSpace_of_iInf_iSup_eq_opens`: if `TopologicalSpace.Opens X` satisfies the complete distributivity law (at the universe of `X`), then `X` is a $c$-space.
- `TopologicalSpace.isCSpace_iff_nonempty_completelyDistribLatticeOpens`: for any topological space `X`, `IsCSpace X` holds if and only if `Opens X` admits a `CompletelyDistribLattice` structure extending its canonical `CompleteLattice` order (in particular, for every $T_0$-space `X`, `X` is a $c$-space iff its open-set lattice is completely distributive).
- `TopologicalSpace.instIsCSpaceOfAlexandrovDiscrete`, `TopologicalSpace.isCSpace_bool`, `TopologicalSpace.not_isCSpace_real`: positive and negative `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, exact match* — Hoffmann's c-spaces (spaces in which every open neighborhood of x contains an open neighborhood of x inside a principal specialization upper set) and Hoffmann's theorem characterizing c-spaces by complete distributivity of the open-set lattice Opens X. (10 declarations; Hoffmann 1981)

**Sources**: [Hoffmann 1981](https://doi.org/10.1007/bfb0089907), *Continuous posets, prime spectra of completely distributive complete lattices, and Hausdorff compactifications*; [Gierz, Hofmann, Keimel et al. 2003](https://doi.org/10.1017/cbo9780511542725), *Continuous lattices and domains*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*


### Consonance, Co-Consonance, Upper-Topology Sobriety, and Powerspace Bases

`PaperLib.Topology.DomainTopology.CoConsonance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/DomainTopology/CoConsonance.lean) · 51 public theorems · 6 definitions · 1,184 lines

This module develops consonance (`TopologicalSpace.IsConsonant`) and co-consonance (`TopologicalSpace.IsCoConsonant`) of topological spaces in non-Hausdorff and domain-theoretic topology, together with upper-topology sobriety of complete lattices, strong compactness, powerspace closed diamonds, finite diamond intersection bases, principal closed-singleton embeddings, and `[Nontrivial]` separating witnesses.

**Main declarations**

- `Topology.IsUpper.quasiSober`, `Topology.WithUpper.instQuasiSoberOfCompleteLattice`: unconditional quasi-sobriety of complete lattices equipped with the upper topology, with generic point `WithUpper.toUpper (sSup (WithUpper.ofUpper '' F))` for irreducible closed `F`.
- `TopologicalSpace.IsConsonant`, `TopologicalSpace.isConsonant_def`, `TopologicalSpace.isConsonant_iff`, `TopologicalSpace.isConsonant_iff_nonempty`, `TopologicalSpace.Opens.upperKuratowski`, `TopologicalSpace.Opens.upperKuratowski_def`, `TopologicalSpace.Opens.isOpen_upperKuratowski_openNhdsOfSet`, `TopologicalSpace.Opens.isTopologicalBasis_upperKuratowski`, `TopologicalSpace.Opens.scott_le_upperKuratowski`, `TopologicalSpace.isConsonant_iff_scott_eq_upperKuratowski`, `Homeomorph.isConsonant`, `Homeomorph.isConsonant_iff`: consonant spaces, coincidence of the Scott and upper Kuratowski topologies on `Opens X`, and homeomorphism invariance.
- `TopologicalSpace.IsConsonant.of_locallyCompactSpace`, `TopologicalSpace.locallyCompactSpace_iff_coreCompactSpace_and_isConsonant`: equivalence `LocallyCompactSpace X ↔ PaperLib.CoreCompactSpace X ∧ IsConsonant X`.
- `TopologicalSpace.SorgenfreyLine.not_exists_strictMono_of_isCompact`, `TopologicalSpace.SorgenfreyLine.exists_max_of_isCompact`, `TopologicalSpace.SorgenfreyLine.countable_of_isCompact`, `TopologicalSpace.SorgenfreyLine.instHereditarilyLindelofSpace`, `TopologicalSpace.SorgenfreyLine.countable_sdiff_interior_image`, `TopologicalSpace.not_isConsonant_sorgenfreyLine`: countability of compact subsets of the Sorgenfrey line, hereditary Lindelöfness, countability of non-interior boundary points of open images, and Bouziad–Costantini–Vitolo non-consonance of `SorgenfreyLine`.
- `TopologicalSpace.IsCoConsonant`, `TopologicalSpace.isCoConsonant_def`, `TopologicalSpace.isCoConsonant_iff`, `TopologicalSpace.Opens.scott_le_upper`, `TopologicalSpace.isCoConsonant_iff_scott_eq_upper`, `Homeomorph.isCoConsonant`, `Homeomorph.isCoConsonant_iff`: co-consonant spaces, coincidence of the Scott and upper topologies on `Opens X`, and homeomorphism invariance.
- `TopologicalSpace.IsStronglyCompact`, `TopologicalSpace.isStronglyCompact_def`, `TopologicalSpace.isStronglyCompact_iff`, `TopologicalSpace.IsCoConsonant.isStronglyCompact_of_isCompact`, `TopologicalSpace.IsStronglyCompact.finite_of_t1Space`: strong compactness of compact sets in co-consonant spaces and finiteness of strongly compact sets in $T_1$ spaces.
- `TopologicalSpace.UpperVietorisSpace.lowerDiamond`, `TopologicalSpace.UpperVietorisSpace.lowerDiamond_def`, `TopologicalSpace.UpperVietorisSpace.mem_lowerDiamond_iff`, `TopologicalSpace.UpperVietorisSpace.compl_upperBox_compl`, `TopologicalSpace.UpperVietorisSpace.isClosed_lowerDiamond`, `TopologicalSpace.LowerPowerspace.isTopologicalBasis_finset_iInter_diamond`, `TopologicalSpace.LowerPowerspace.isTopologicalBasis_finset_opens_iInter_diamond`, `TopologicalSpace.LowerPowerspace.principalClosed`, `TopologicalSpace.LowerPowerspace.principalClosed_def`, `TopologicalSpace.LowerPowerspace.coe_principalClosed`, `TopologicalSpace.LowerPowerspace.preimage_principalClosed_diamond`, `TopologicalSpace.LowerPowerspace.continuous_principalClosed`, `TopologicalSpace.LowerPowerspace.isInducing_principalClosed`, `TopologicalSpace.LowerPowerspace.injective_principalClosed_iff`, `TopologicalSpace.LowerPowerspace.isEmbedding_principalClosed`, `TopologicalSpace.LowerPowerspace.isEmbedding_principalClosed_iff`: powerspace closed diamonds, finite diamond intersection bases, and principal closed-singleton embedding.
- `TopologicalSpace.nontrivial_prop`, `TopologicalSpace.isConsonant_prop`, `TopologicalSpace.isCoConsonant_bool`, `TopologicalSpace.isConsonant_real`, `TopologicalSpace.not_isStronglyCompact_Icc_real`, `TopologicalSpace.not_isCoConsonant_real`, `TopologicalSpace.isConsonant_cofinite_nat`, `TopologicalSpace.not_isCoConsonant_cofinite_nat`, `TopologicalSpace.not_isCoConsonant_sorgenfreyLine`: `[Nontrivial]` positive and negative separating witnesses on `Prop`, `Bool`, `ℝ`, `CofiniteTopology ℕ`, and `SorgenfreyLine`.

**Literature-linked results**

- *theorem, exact match* — Consonant topological spaces, coincidence of the Scott and upper Kuratowski topologies on Opens X, consonance of locally compact spaces, and non-consonance of the Sorgenfrey line. (23 declarations; Dolecki, Greco & Lechicki 1995; Lyu, Chen & Jia 2022)
- *theorem, close match* — Co-consonance (equality of the Scott and upper topologies on Opens X), strong compactness, closed lower diamonds in upper Vietoris spaces, and finite diamond intersection bases and principal closed embeddings in lower powerspaces. (28 declarations; Lyu, Chen & Jia 2022; Hofmann & Mislove 1981)

**Sources**: [Dolecki, Greco & Lechicki 1995](https://doi.org/10.2307/2154759), *When do the upper Kuratowski topology (homeomorphically, Scott topology) and the co-compact topology coincide?*; [Lyu, Chen & Jia 2022](https://doi.org/10.1016/j.topol.2022.108066), *Core-compactness, consonance and the Smyth powerspaces*; [Hofmann & Mislove 1981](https://doi.org/10.1007/bfb0089908), *Local compactness and continuous lattices*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Gierz, Hofmann, Keimel et al. 2003](https://doi.org/10.1017/cbo9780511542725), *Continuous lattices and domains*


### Co-Sober Spaces, $k$-Irreducible Sets, and $\mathrm{KC}$/$\mathrm{US}$ Separation

`PaperLib.Topology.DomainTopology.CoSober` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/DomainTopology/CoSober.lean) · 70 public theorems · 11 definitions · 943 lines

This module develops Escardó–Lawson–Simpson co-sobriety via $k$-irreducible nonempty compact saturated subsets, the category `CoSobTopCat` ($\mathbf{CoSob}$) of co-sober $T_0$ spaces, irreducible closed subsets (`irreducibleCloseds`), Wilansky's intermediate separation classes (`KCSpace`, `USSpace`) and Hoffmann's `AntiHausdorffSpace`, the Künzi–van der Zypen lemma (`KCSpace.of_frechetUrysohnSpace_usSpace`), the identification of $k$-irreducible sets with irreducible closed sets in compact $\mathrm{KC}$-spaces, the diagonal join homeomorphism (`diagonalJoinHomeomorph`), and `[Nontrivial]` separating benchmark witnesses on `ℝ` and `CofiniteTopology ℕ`.

**Main declarations**

- `TopologicalSpace.nonemptyCompactSaturateds`: the family $\mathcal{Q}^*(X)$ (often written $Q(X)$) of nonempty compact saturated subsets of $X$.
- `TopologicalSpace.IsKIrreducible`, `TopologicalSpace.kIrreducibles`: $k$-irreducible nonempty compact saturated subsets and the family $\mathrm{K\text{-}Irr}(X)$, with point-saturation witnesses and transport along homeomorphisms, topological embeddings, and closed embeddings.
- `TopologicalSpace.irreducibleCloseds`: the family $\mathrm{Irr}_c(X)$ of nonempty irreducible closed subsets of $X$.
- `TopologicalSpace.CoSoberSpace`, `TopologicalSpace.coSoberProperty`, `TopologicalSpace.CoSobTopCat`: co-sober $T_0$ spaces, uniqueness of representing points, the $T_1$ singleton criterion, permanence under homeomorphisms, `ULift`, closed embeddings, $T_2$ spaces, and finite $T_0$ spaces, and the isomorphism-closed full subcategory $\mathbf{CoSob}$ of `T0TopCat`.
- `TopologicalSpace.KCSpace`, `TopologicalSpace.USSpace`, `TopologicalSpace.AntiHausdorffSpace`: $\mathrm{KC}$-spaces, $\mathrm{US}$-spaces, and anti-Hausdorff spaces, together with Wilansky's hierarchy (`instKCSpaceOfT2Space`, `instUSSpaceOfKCSpace`, `instT1SpaceOfUSSpace`, `USSpace.t2Space_of_firstCountableTopology`) and `KCSpace.of_frechetUrysohnSpace_usSpace`.
- `TopologicalSpace.isCompact_iff_isClosed`, `TopologicalSpace.isKIrreducible_iff_mem_irreducibleCloseds`, `TopologicalSpace.kIrreducibles_eq_irreducibleCloseds`: compact $\mathrm{KC}$ equivalences.
- `TopologicalSpace.diagonalJoinHomeomorph`: homeomorphism between `(X, τ₁ ⊓ τ₂)` and the diagonal subspace `Set.diagonal X` of `(X, τ₁) × (X, τ₂)`.
- `TopologicalSpace.coSoberSpace_cofinite_nat`, `TopologicalSpace.not_usSpace_cofinite_nat`, `TopologicalSpace.not_kcSpace_cofinite_nat`, `TopologicalSpace.not_isKIrreducible_Icc_real`: `[Nontrivial]` separating witnesses on `CofiniteTopology ℕ` and `ℝ`.

**Literature-linked results**

- *theorem, exact match* — Wilansky's KC and US separation axioms between T1 and T2, Hoffmann's anti-Hausdorff spaces, first-countable and Fréchet–Urysohn collapse criteria, and separating witnesses on R and cofinite N. (15 declarations; Wilansky 1967; Hoffmann 1981)
- *theorem, exact match* — Escardó–Lawson–Simpson co-sobriety via k-irreducible nonempty compact saturated subsets, closed-subspace permanence, identification of k-irreducible sets with irreducible closed sets in compact KC-spaces, and the category CoSob of co-sober T0 spaces. (55 declarations; Escardó, Lawson & Simpson 2004)

**Sources**: [Wilansky 1967](https://doi.org/10.2307/2316017), *Between T1 and T2*; [Hoffmann 1981](https://doi.org/10.1007/bfb0089907), *Continuous posets, prime spectra of completely distributive complete lattices, and Hausdorff compactifications*; [Escardó, Lawson & Simpson 2004](https://doi.org/10.1016/j.topol.2004.02.011), *Comparing Cartesian closed categories of (core) compactly generated spaces*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; Engelking 1989, *General Topology*


### Compact Saturated Lattices and Complete Heyting Algebras in the Scott Topology

`PaperLib.Topology.DomainTopology.CompactSaturateds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/DomainTopology/CompactSaturateds.lean) · 57 public theorems · 11 definitions · 949 lines

This module develops the order-theoretic structure of compact saturated subsets and nonempty compact saturated subsets of topological spaces, proves well-filteredness and closure under arbitrary intersections of compact saturated sets in the Scott topology on complete lattices, and equips the duals `(TopologicalSpace.CompactSaturateds (Topology.WithScott L))ᵒᵈ` and `(TopologicalSpace.NonemptyCompactSaturateds (Topology.WithScott L))ᵒᵈ` (ordered by reverse inclusion) with `CompleteLattice` and complete Heyting algebra (`Order.Frame`) structures.

**Main declarations**

- `TopologicalSpace.compactSaturateds`, `TopologicalSpace.CompactSaturateds`, `TopologicalSpace.NonemptyCompactSaturateds`: subset family and bundled types of compact saturated and nonempty compact saturated subsets with `SetLike`, `PartialOrder`, `CanLift`, `UpperVietorisSpace` equivalences (`equivUpperVietoris`), and `@[simp, grind =]` API.
- `Topology.WithScott.instCompleteLattice`, `Topology.IsScott.isCompactSaturated_univ`, `Topology.IsScott.isCompactSaturated_singleton_top`, `Topology.IsScott.isCompactSaturated_inter`, `Topology.IsScott.isWellFilteredSpace`, `Topology.IsScott.isCompactSaturated_sInter`, `Topology.IsScott.isCompactSaturated_biInter`, `Topology.IsScott.isCompactSaturated_iInter`, `Topology.WithScott.instIsWellFilteredSpaceOfCompleteLattice`: well-filteredness of `Topology.WithScott L` for complete lattices `L` and closure of compact saturated sets under binary and arbitrary intersections.
- `TopologicalSpace.CompactSaturateds.instCompleteLatticeOrderDual`, `TopologicalSpace.CompactSaturateds.instFrameOrderDual`, `TopologicalSpace.NonemptyCompactSaturateds.top_mem`, `TopologicalSpace.NonemptyCompactSaturateds.instCompleteLatticeOrderDual`, `TopologicalSpace.NonemptyCompactSaturateds.instFrameOrderDual`: `CompleteLattice` and complete Heyting algebra (`Order.Frame`) structures on `(TopologicalSpace.CompactSaturateds (Topology.WithScott L))ᵒᵈ` and `(TopologicalSpace.NonemptyCompactSaturateds (Topology.WithScott L))ᵒᵈ` with `@[simp]` formulas `coe_sSup`, `coe_top`, `coe_bot`, `coe_sup`, `coe_inf`, and `coe_iSup`.
- `Topology.isWellFilteredSpace_withScott_prop`, `Topology.isWellFilteredSpace_withScott_set_nat`, `Topology.exists_not_sup_compl_eq_top_compactSaturateds_prop`, `Topology.exists_not_sup_compl_eq_top_nonemptyCompactSaturateds_set_nat`: `[Nontrivial]` positive and non-Boolean sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Order-theoretic structure of compact saturated and nonempty compact saturated subsets, well-filteredness and arbitrary-intersection closure in the Scott topology on complete lattices, and complete lattice and frame structures under reverse inclusion. (57 declarations; Hofmann & Mislove 1981; Heckmann & Keimel 2013)

**Sources**: [Hofmann & Mislove 1981](https://doi.org/10.1007/bfb0089908), *Local compactness and continuous lattices*; [Heckmann & Keimel 2013](https://doi.org/10.1016/j.entcs.2013.09.015), *Quasicontinuous Domains and the Smyth Powerdomain*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Gierz, Hofmann, Keimel et al. 2003](https://doi.org/10.1017/cbo9780511542725), *Continuous lattices and domains*


### Continuous Valuations, Weak Topology, and Valuation Endofunctors

`PaperLib.Topology.DomainTopology.ContinuousValuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/DomainTopology/ContinuousValuation.lean) · 88 public theorems · 21 definitions · 1,010 lines

This module develops the theory of continuous valuations on an arbitrary topological space $X$ (`TopologicalSpace.ContinuousValuation X`), their pointwise cone structure and Dirac valuations, the bounded, subprobability, probability, locally finite, and tight subclasses (`TopologicalSpace.BoundedContinuousValuation`, `TopologicalSpace.SubprobabilityValuation`, `TopologicalSpace.ProbabilityValuation`, `TopologicalSpace.ValuationVariant`, `TopologicalSpace.ValuationSpace`), the weak topology and its identification of the specialization order with the pointwise stochastic order (`TopologicalSpace.ContinuousValuation.specializes_iff_le`, `TopologicalSpace.ContinuousValuation.instT0Space`), pushforward along continuous maps, the resulting endofunctors on `TopCat.{u}`, and non-degenerate witnesses.

**Main declarations**

- `TopologicalSpace.ContinuousValuation`: strict, modular, Scott-continuous maps $\nu : \mathcal{O}(X) \to [0, \infty]$, with `DFunLike`, pointwise `PartialOrder`, `AddCommMonoid`, `Module NNReal`, and Dirac valuations `ContinuousValuation.dirac`.
- `TopologicalSpace.ContinuousValuation.IsBounded`, `TopologicalSpace.ContinuousValuation.IsSubprobability`, `TopologicalSpace.ContinuousValuation.IsProbability`, `TopologicalSpace.ContinuousValuation.IsLocallyFinite`, `TopologicalSpace.ContinuousValuation.IsTight`: core finiteness and tightness predicates, together with the subtypes `BoundedContinuousValuation`, `SubprobabilityValuation`, `ProbabilityValuation`, and the unified family `ValuationVariant` / `ValuationSpace`.
- `TopologicalSpace.ContinuousValuation.weakSubbasic`, `TopologicalSpace.ContinuousValuation.instTopologicalSpace`, `TopologicalSpace.ContinuousValuation.weakSubbasic_scottContinuous`, `TopologicalSpace.ContinuousValuation.specializes_iff_le`, `TopologicalSpace.ContinuousValuation.instT0Space`, `TopologicalSpace.ContinuousValuation.continuous_dirac`, `TopologicalSpace.ValuationSpace.unrestrictedHomeomorph`: the weak topology, Scott continuity of subbasic open sets, coincidence of specialization with the pointwise order, $T_0$ separation, continuity of Dirac embedding, and homeomorphism for the unrestricted variant.
- `TopologicalSpace.ContinuousValuation.map`, `TopologicalSpace.ContinuousValuation.continuous_map`, `TopCat.continuousValuationFunctor`, `TopCat.boundedValuationFunctor`, `TopCat.subprobValuationFunctor`, `TopCat.probValuationFunctor`, `TopCat.valuationVariantFunctor`: pushforward along continuous maps and endofunctors on `TopCat.{u}`.
- `TopologicalSpace.ContinuousValuation.nontrivial_bool`, `TopologicalSpace.BoundedContinuousValuation.nontrivial_bool`, `TopologicalSpace.SubprobabilityValuation.nontrivial_bool`, `TopologicalSpace.ProbabilityValuation.nontrivial_bool`, `TopologicalSpace.ContinuousValuation.dirac_isTight`: non-degenerate witnesses.

**Literature-linked results**

- *theorem, exact match* — Continuous valuations on Opens X, Dirac and pointwise cone operations, bounded, subprobability, probability, locally finite, and tight subclasses, weak topology specialization order, pushforwards, and TopCat valuation endofunctors. (88 declarations; Jones & Plotkin 1989; Heckmann 1996; Alvarez-Manilla, Jung & Keimel 2004)

**Sources**: [Jones & Plotkin 1989](https://zbmath.org/?q=an%3A0716.06003), *A probabilistic powerdomain of evaluations*; [Heckmann 1996](https://doi.org/10.1111/j.1749-6632.1996.tb49168.x), *Spaces of Valuations*; [Alvarez-Manilla, Jung & Keimel 2004](https://doi.org/10.1016/j.tcs.2004.06.021), *The probabilistic powerdomain for stably compact spaces*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Gierz, Hofmann, Keimel et al. 2003](https://doi.org/10.1017/cbo9780511542725), *Continuous lattices and domains*


### Directed-Determined Spaces, Product Sobriety, and Categories of DCPOs

`PaperLib.Topology.DomainTopology.DirectedDetermined` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/DomainTopology/DirectedDetermined.lean) · 28 public theorems · 15 definitions · 1,058 lines

This module develops foundational domain-theoretic topology and order-categorical infrastructure:

1. **Product sobriety (`QuasiSober.prod`)**: the binary topological product of two quasi-sober spaces is quasi-sober (Gierz et al. Exercise 0-5.16).
2. **Product Scott closedness by slices (`Order.dirSupClosed_prod_of_slices`)**: a lower subset of a product preorder `P × Q` is closed under directed suprema if and only if every horizontal and vertical slice is closed under directed suprema (together with its `Topology.IsScott` form).
3. **Sobriety of Scott-topological join-semilattices (`quasiSober_of_continuous_sup`)**: Gierz et al. Corollary II-1.12 — a directed-complete semilattice `S` whose binary join is jointly Scott-continuous is sober in the Scott topology.
4. **Directed-determined spaces (`TopologicalSpace.IsDirectedDetermined`)**: Kou's generalization of Scott spaces on dcpos, characterized by openness of specialization upper sets via directed closures, together with unconditional membership for every `Topology.WithScott P` and `[Nontrivial]` positive (`Topology.WithScott ℕ`) and negative (`ℝ`) witnesses.
5. **Countable open-lattice Scott-product coincidence**: for countable directed-determined spaces `X` and `Y` (and in particular for `Topology.WithScott L` and `Topology.WithScott P` of arbitrary countable posets `L, P`), the Scott topology on `Opens X × Opens Y` coincides with the product of the Scott topologies on `Opens X` and `Opens Y`, yielding sobriety of `WithScott (Opens X)` and `WithScott (Opens X × Opens Y)`.
6. **Category of dcpos and sober dcpos (`Order.DcpoCat`, `Order.SoberDcpoCat`)**: the concrete category of directed-complete partial orders and Scott-continuous maps, its binary products, and the full subcategory of sober dcpos (showing that any reflective full subcategory of dcpos containing two dcpos must contain their order product).

**Main declarations**

- `QuasiSober.prod`
- `Order.dirSupClosed_prod_of_slices`, `Order.dirSupClosed_prod_iff_of_slices`, `Topology.IsScott.isClosed_prod_of_slices`, `Topology.IsScott.isClosed_prod_iff_of_slices`
- `Topology.IsScott.quasiSober_of_continuous_sup`, `Topology.WithScott.quasiSober_of_continuous_sup`
- `TopologicalSpace.IsDirectedDetermined`, `TopologicalSpace.isDirectedDetermined_iff`, `TopologicalSpace.IsDirectedDetermined.isOpen_iff_of_stableUnderGeneralization`, `TopologicalSpace.isDirectedDetermined_withScott`, `TopologicalSpace.isDirectedDetermined_withScott_nat`, `TopologicalSpace.not_isDirectedDetermined_real`
- `TopologicalSpace.Opens.scott_prod_eq_prod_scott_of_countable`, `TopologicalSpace.Opens.withScottProdHomeomorph`, `TopologicalSpace.Opens.quasiSober_withScott_of_countable`, `TopologicalSpace.Opens.quasiSober_withScott_prod_of_countable`
- `Order.DcpoCat`, `Order.DcpoCat.Hom`, `Order.DcpoCat.prod`, `Order.DcpoCat.prodIsLimit`, `Order.soberDcpoProperty`, `Order.SoberDcpoCat`, `Order.SoberDcpoCat.soberDcpoProperty_prod_of_reflective`

**Literature-linked results**

- *theorem, close match* — Binary product preservation of quasi-sobriety, slice criterion for Scott closedness on product preorders, sobriety of Scott-topological join-semilattices with continuous binary join, and the categories DcpoCat and SoberDcpoCat. (20 declarations; Keimel & Lawson 2009; Johnstone 1981)
- *theorem, close match* — Directed-determined topological spaces and equality of the Scott product and product Scott topologies on open-set frames of countable directed-determined spaces. (8 declarations; Yu & Kou 2015; Xu, Shen, Xi & Zhao 2020)

**Sources**: [Keimel & Lawson 2009](https://doi.org/10.1016/j.apal.2008.06.019), *D-completions and the d-topology*; [Johnstone 1981](https://doi.org/10.1007/bfb0089911), *Scott is not always sober*; [Yu & Kou 2015](https://doi.org/10.3969/j.issn.0490-6756.2015.02.001), *Directed spaces defined through T0 spaces with specialization order*; [Xu, Shen, Xi & Zhao 2020](https://doi.org/10.1016/j.topol.2020.107323), *On T0 spaces determined by well-filtered spaces*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A compendium of continuous lattices*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*


### Directed Spaces, $c$-Spaces, Locally Finitary Compact Spaces, and Joint Continuity

`PaperLib.Topology.DomainTopology.DirectedSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/DomainTopology/DirectedSpace.lean) · 32 public theorems · 5 definitions · 882 lines

This module develops directed convergence (`TopologicalSpace.DirectedConverges`), directed-open subsets (`TopologicalSpace.IsDirectedOpen`), directed spaces (`TopologicalSpace.IsDirectedSpace`), and locally finitary compact spaces (`TopologicalSpace.IsLocallyFinitaryCompact`), connects them to $c$-spaces (`TopologicalSpace.IsCSpace`), proves the core hierarchy (`Scott` / `IsCSpace` / `AlexandrovDiscrete` $\Rightarrow$ `IsLocallyFinitaryCompact` $\Rightarrow$ `IsDirectedSpace`), establishes binary-product permanence (`IsCSpace.prod`, `IsLocallyFinitaryCompact.prod`), characterizes directed spaces that are Scott spaces as $d$-spaces (`TopologicalSpace.isScott_iff_isDSpace`), proves Lawson's separate-vs-joint continuity characterization of locally finitary compact spaces (`TopologicalSpace.isLocallyFinitaryCompact_iff_continuous_of_separatelyContinuous`, Lawson 1985) together with its $c$-space specialization, proves that locally finitary compact $d$-spaces are quasicontinuous dcpos in their specialization order (`TopologicalSpace.isQuasicontinuous_specialization_of_isLocallyFinitaryCompact`), and provides `[Nontrivial]` positive and negative witnesses.

**Main declarations**

- `TopologicalSpace.DirectedConverges`, `TopologicalSpace.IsDirectedOpen`, `TopologicalSpace.IsDirectedSpace`: specialization-directed net convergence, directed-open sets, and directed spaces (with `_def`, `@[simp, grind =] _iff`, and `T0Space` instance).
- `TopologicalSpace.isCSpace_iff_nhdsKer`, `TopologicalSpace.IsCSpace.exists_mem_interior_nhdsKer`, `TopologicalSpace.IsLocallyFinitaryCompact`: $c$-space `nhdsKer` characterizations and locally finitary compact spaces (with `_def`, `@[simp, grind =] _iff`, binary-product permanence `IsCSpace.prod`, `IsLocallyFinitaryCompact.prod`, and Scott-topology bridges from `Order.IsContinuousPreorder` and `Order.IsQuasicontinuous`).
- `TopologicalSpace.IsDirectedSpace.of_isScott`, `TopologicalSpace.IsLocallyFinitaryCompact.of_isCSpace`, `TopologicalSpace.IsCSpace.of_alexandrovDiscrete`, `TopologicalSpace.IsDirectedSpace.of_isLocallyFinitaryCompact`, `TopologicalSpace.IsDirectedSpace.of_isCSpace`: the example hierarchy connecting Scott spaces, $c$-spaces, Alexandrov-discrete spaces, locally finitary compact spaces, and directed spaces.
- `TopologicalSpace.isScott_iff_isDSpace`: a directed space is a Scott space if and only if it is a $d$-space.
- `TopologicalSpace.SeparatelyContinuous`, `TopologicalSpace.isLocallyFinitaryCompact_iff_continuous_of_separatelyContinuous`, `TopologicalSpace.continuous_iff_separatelyContinuous_of_isLocallyFinitaryCompact`, `TopologicalSpace.continuous_iff_separatelyContinuous_of_isCSpace`: Lawson's theorem characterizing locally finitary compact $T_0$ spaces via automatic joint continuity of separately continuous maps, and the $c$-space corollary.
- `TopologicalSpace.isQuasicontinuous_specialization_of_isLocallyFinitaryCompact`: any locally finitary compact $d$-space is a quasicontinuous dcpo in its specialization order.
- `TopologicalSpace.instIsCSpaceWithUpperSetBool`, `TopologicalSpace.instIsDirectedSpaceWithScottNat`, `TopologicalSpace.not_isDirectedSpace_cofinite_nat`: `[Nontrivial]` positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Locally finitary compact spaces as the topological analogue of quasicontinuous domains, equivalence of joint and separate continuity on binary products, and binary-product permanence. (10 declarations; Heckmann & Keimel 2013; Hoffmann 1981)
- *theorem, exact match* — Directed convergence, directed-open subsets, Kou–Yu directed spaces generalizing Scott topologies via specialization-directed subsets, and their hierarchy with c-spaces and d-spaces. (22 declarations; Yu & Kou 2015; Keimel & Lawson 2009)

**Sources**: [Heckmann & Keimel 2013](https://doi.org/10.1016/j.entcs.2013.09.015), *Quasicontinuous Domains and the Smyth Powerdomain*; [Hoffmann 1981](https://doi.org/10.1007/bfb0089907), *Continuous posets, prime spectra of completely distributive complete lattices, and Hausdorff compactifications*; [Yu & Kou 2015](https://doi.org/10.3969/j.issn.0490-6756.2015.02.001), *Directed spaces defined through T0 spaces with specialization order*; [Keimel & Lawson 2009](https://doi.org/10.1016/j.apal.2008.06.019), *D-completions and the d-topology*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Gierz, Hofmann, Keimel et al. 2003](https://doi.org/10.1017/cbo9780511542725), *Continuous lattices and domains*


### Directed Spaces Category $\mathbf{DTop}$ and Subcategory Exponentials

`PaperLib.Topology.DomainTopology.DirectedTopCat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/DomainTopology/DirectedTopCat.lean) · 20 public theorems · 18 definitions · 715 lines

This module establishes Goubault-Larrecq's characterization of exponential objects in full subcategories of $\mathbf{Top}$ containing the singleton terminal space (`TopologicalSpace.prodPointEquiv`, `TopologicalSpace.exponentialHomeomorphOfTopSubcat`), constructs the category `TopologicalSpace.DirectedTopCat` ($\mathbf{DTop}$) of directed spaces and continuous maps together with its directed-space coreflection topology (`TopologicalSpace.DirectedTopCat.directedTopology`), finite products (`dProdTopology`, `instCartesianMonoidalCategory`), and exponential topology (`pointwiseTopology`, `dExpTopology`, `instMonoidalClosed`, Kou--Yu 2015), proving $\mathbf{DTop}$ is cartesian closed.

**Main declarations**

- `TopologicalSpace.prodPointEquiv`, `TopologicalSpace.exponentialHomeomorphOfTopSubcat`: canonical underlying set `[X → Y]` and unique exponential topology on any exponential object in a full subcategory of `TopCat` with finite products containing `1`.
- `TopologicalSpace.directedTopProperty`, `TopologicalSpace.DirectedTopCat`: the full subcategory $\mathbf{DTop}$ of `TopCat` consisting of directed spaces (`IsDirectedSpace`).
- `TopologicalSpace.DirectedTopCat.directedTopology`, `dProdTopology`, `dProdBinaryFanIsLimit`, `instCartesianMonoidalCategory`: finite products in $\mathbf{DTop}$ via directed-open coreflection.
- `TopologicalSpace.DirectedTopCat.pointwiseTopology`, `dExpTopology`, `dExpObj`, `dExpEv`, `dExpCurry`, `instMonoidalClosed`: cartesian closedness of $\mathbf{DTop}$ (`Kou--Yu 2015`).

**Literature-linked results**

- *theorem, exact match* — Characterization of exponential objects in full subcategories of Top containing the terminal point, the coreflective category DTop of directed spaces, directed products, and Cartesian closedness of DTop. (20 declarations; Yu & Kou 2015; Escardó, Lawson & Simpson 2004)

**Sources**: [Yu & Kou 2015](https://doi.org/10.3969/j.issn.0490-6756.2015.02.001), *Directed spaces defined through T0 spaces with specialization order*; [Escardó, Lawson & Simpson 2004](https://doi.org/10.1016/j.topol.2004.02.011), *Comparing Cartesian closed categories of (core) compactly generated spaces*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*


### Subset Systems, $H$-Sober Spaces, and Standard $H$-Completions

`PaperLib.Topology.DomainTopology.HSober` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/DomainTopology/HSober.lean) · 76 public theorems · 19 definitions · 987 lines

This module develops Xu's framework of subset systems and $H$-sober spaces on $\mathbf{Top}_0$, including permanence laws, completeness of $\mathbf{H\text{-}Sob}$, and the standard $H$-completion reflector $\mathbf{Top}_0 \to \mathbf{H\text{-}Sob}$ for any $R$-subset system $H$.

**Main declarations**

- `TopologicalSpace.t0Property`, `TopologicalSpace.T0TopCat`, `TopologicalSpace.instIsClosedUnderLimitsOfShapeT0Property`, `TopologicalSpace.instHasLimitsT0TopCat`: the complete category of $T_0$ spaces.
- `TopologicalSpace.SubsetSelection`, `SubsetSelection.toFunctor`, `SubsetSelection.IsIrreducible`, `SubsetSelection.irreducible`, `SubsetSelection.directed`: subset systems, $R$-subset systems, and standard examples.
- `SubsetSelection.IsHSober`, `SubsetSelection.isHSober_iff`, `SubsetSelection.isHSober_iff_existsUnique`, `SubsetSelection.IsHSober.mono`, `SubsetSelection.isHSober_irreducible_iff_quasiSober`, `SubsetSelection.IsHSober.of_quasiSober`: $H$-sober spaces and comparison with classical sobriety.
- `SubsetSelection.IsRetract.t0Space`, `SubsetSelection.IsHSober.of_isRetract_t0Space`, `SubsetSelection.IsHSober.isClosed_subtype`, `SubsetSelection.IsHSober.stableUnderGeneralization_subtype`, `SubsetSelection.IsHSober.of_isRetract`, `SubsetSelection.IsHSober.pi`, `SubsetSelection.isHSober_pi_iff`, `SubsetSelection.sobProperty`, `SubsetSelection.SobCat`, `SubsetSelection.sobProperty_isClosedUnderLimitsOfShape`, `SubsetSelection.hasLimits_sobCat`: permanence laws and completeness of $\mathbf{H\text{-}Sob}$.
- `SubsetSelection.IsHDetermined`, `SubsetSelection.IsHDetermined.isIrreducible`, `SubsetSelection.Completion`, `SubsetSelection.Completion.unit`, `SubsetSelection.Completion.isEmbedding_unit`, `SubsetSelection.Completion.lift`, `SubsetSelection.Completion.existsUnique_lift`, `SubsetSelection.isHSober_completion`, `SubsetSelection.sobReflector`, `SubsetSelection.sobReflectorAdjunction`, `SubsetSelection.reflectiveSobInclusion`: standard $H$-completion and reflectivity of $\mathbf{H\text{-}Sob}$ in $\mathbf{Top}_0$.

**Literature-linked results**

- *theorem, exact match* — Irreducible subset selections (R-subset systems) on T0TopCat, H-sober spaces and H-determined subsets, limit/retract/product permanence, completeness of H-Sob, and the universal standard H-completion reflector. (76 declarations; Xu 2021; Keimel & Lawson 2009)

**Sources**: [Xu 2021](https://doi.org/10.1016/j.topol.2020.107548), *On H-sober spaces and H-sobrifications of T0 spaces*; [Keimel & Lawson 2009](https://doi.org/10.1016/j.apal.2008.06.019), *D-completions and the d-topology*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A compendium of continuous lattices*


### Smyth and Hoare Hyperspace Functors on Topological Spaces

`PaperLib.Topology.DomainTopology.HyperspaceFunctor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/DomainTopology/HyperspaceFunctor.lean) · 58 public theorems · 20 definitions · 718 lines

This module develops the Smyth and Hoare powerdomain endofunctors on `TopCat`:

1. **Smyth hyperspaces** $P_S(X)$ (`TopologicalSpace.SmythHyperspace X`) and $P_{S,\emptyset}(X)$ (`TopologicalSpace.SmythHyperspaceZero X`) on nonempty and arbitrary compact saturated subsets, together with upper Vietoris box sets, continuous pushforwards, principal singleton-saturation units, and endofunctors `TopCat.smythFunctor` and `TopCat.smythZeroFunctor`.
2. **Hoare hyperspaces** $P_H(X)$ (`TopologicalSpace.HoareHyperspace X`) and $P_{H,\emptyset}(X)$ (`TopologicalSpace.HoareHyperspaceZero X`) on nonempty and arbitrary closed subsets, together with lower Vietoris diamond sets, continuous pushforwards, principal singleton-closure units, and endofunctors `TopCat.hoareFunctor` and `TopCat.hoareZeroFunctor`.
3. **Non-degenerate positive and negative witnesses** separating the nonempty hyperspaces from their zero-included variants (`carrier_ne_empty_smythHyperspace`, `exists_carrier_eq_empty_smythHyperspaceZero_bool`, `carrier_ne_empty_hoareHyperspace`, `exists_coe_eq_empty_hoareHyperspaceZero_bool`, `smythBox_empty`, `hoareDiamond_empty`) and establishing nontriviality on `Bool` (`nontrivial_smythHyperspace_bool`, `nontrivial_hoareHyperspace_bool`).

**Main declarations**

- `TopologicalSpace.SmythHyperspace`, `TopologicalSpace.SmythHyperspaceZero`, `TopologicalSpace.smythBox`, `TopologicalSpace.smythZeroBox`, `TopologicalSpace.smythMap`, `TopologicalSpace.smythZeroMap`, `TopologicalSpace.smythUnit`, `TopologicalSpace.smythZeroUnit`, `TopCat.smythFunctor`, `TopCat.smythZeroFunctor`: Smyth hyperspaces, upper Vietoris boxes, pushforwards, natural principal units, and `TopCat` functors.
- `TopologicalSpace.HoareHyperspace`, `TopologicalSpace.HoareHyperspaceZero`, `TopologicalSpace.hoareDiamond`, `TopologicalSpace.hoareZeroDiamond`, `TopologicalSpace.hoareMap`, `TopologicalSpace.hoareZeroMap`, `TopologicalSpace.hoareUnit`, `TopologicalSpace.hoareZeroUnit`, `TopCat.hoareFunctor`, `TopCat.hoareZeroFunctor`: Hoare hyperspaces, lower Vietoris diamonds, pushforwards, natural principal units, and `TopCat` functors.
- `TopologicalSpace.carrier_ne_empty_smythHyperspace`, `TopologicalSpace.exists_carrier_eq_empty_smythHyperspaceZero_bool`, `TopologicalSpace.carrier_ne_empty_hoareHyperspace`, `TopologicalSpace.exists_coe_eq_empty_hoareHyperspaceZero_bool`, `TopologicalSpace.nontrivial_smythHyperspace_bool`, `TopologicalSpace.nontrivial_hoareHyperspace_bool`: positive and negative separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Smyth (upper Vietoris on compact saturated subsets) and Hoare (lower Vietoris on closed subsets) hyperspace constructions in nonempty and empty-set-included variants, principal singleton units, and TopCat endofunctors. (58 declarations; Smyth 1983; Heckmann & Keimel 2013; Michael 1951)

**Sources**: [Smyth 1983](https://zbmath.org/?q=an%3A0533.68018), *Power domains and predicate transformers: A topological view*; [Heckmann & Keimel 2013](https://doi.org/10.1016/j.entcs.2013.09.015), *Quasicontinuous Domains and the Smyth Powerdomain*; [Michael 1951](https://doi.org/10.1090/s0002-9947-1951-0042109-4), *Topologies on spaces of subsets*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Gierz, Hofmann, Keimel et al. 2003](https://doi.org/10.1017/cbo9780511542725), *Continuous lattices and domains*


### Non-Hausdorff Closed, Perfect, and Proper Maps and Quasi-Adjoints

`PaperLib.Topology.DomainTopology.NonHausdorffProper` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/DomainTopology/NonHausdorffProper.lean) · 46 public theorems · 5 definitions · 525 lines

This module develops the domain-topological theory of non-Hausdorff closed, perfect, and proper continuous maps alongside their Smyth-hyperspace quasi-adjoints:

1. **Down-closed, non-Hausdorff perfect, and non-Hausdorff proper maps**: `TopologicalSpace.IsDownClosedMap` (requiring $f$ continuous and $\downarrow f(F)$ closed for every closed $F$), `TopologicalSpace.IsNonHausdorffPerfectMap` (requiring $f$ continuous and preimages of compact saturated sets to be compact saturated), and their conjunction `TopologicalSpace.IsNonHausdorffProperMap`, together with identity, composition, homeomorphism, and $T_1$-codomain closed-map collapse lemmas.
2. **Quasi-adjoints in the zero-included Smyth hyperspace**: `TopologicalSpace.IsQuasiAdjoint` and `TopologicalSpace.HasQuasiAdjoint` for continuous maps $r : C(X, Y)$ and $\varsigma : C(Y, P_{S,\emptyset}(X))$, specialization-order and specialization-preorder characterizations (`TopologicalSpace.isQuasiAdjoint_iff_specializes`, `TopologicalSpace.isQuasiAdjoint_iff_specialization`), the explicit carrier formula `TopologicalSpace.IsQuasiAdjoint.carrier_eq_preimage_nhdsKer`, and uniqueness `TopologicalSpace.IsQuasiAdjoint.unique`.
3. **Examples and counterexamples**: `TopologicalSpace.isNonHausdorffProperMap_id_bool`, `TopologicalSpace.isQuasiAdjoint_id_smythZeroUnit_bool`, `TopologicalSpace.not_isDownClosedMap_subtypeVal_pos_nat`, `TopologicalSpace.not_isNonHausdorffPerfectMap_const_nat`, and a constant `Bool → Unit` quasi-adjoint example separating the specialization orientations.

**Main declarations**

- `TopologicalSpace.IsDownClosedMap`, `TopologicalSpace.IsNonHausdorffPerfectMap`, `TopologicalSpace.IsNonHausdorffProperMap`: definitions, `_def`/`_iff` characterizations, dot-notation accessors, identity, composition, homeomorphism stability, and `TopologicalSpace.isDownClosedMap_iff_isClosedMap`.
- `TopologicalSpace.IsQuasiAdjoint`, `TopologicalSpace.HasQuasiAdjoint`, `TopologicalSpace.isQuasiAdjoint_iff_specialization`, `TopologicalSpace.isQuasiAdjoint_iff_specializes`, `TopologicalSpace.IsQuasiAdjoint.carrier_eq_preimage_nhdsKer`, `TopologicalSpace.IsQuasiAdjoint.unique`: quasi-adjoints into `SmythHyperspaceZero` and their uniqueness.
- `TopologicalSpace.isNonHausdorffProperMap_id_bool`, `TopologicalSpace.isQuasiAdjoint_id_smythZeroUnit_bool`, `TopologicalSpace.not_isDownClosedMap_subtypeVal_pos_nat`, `TopologicalSpace.not_isNonHausdorffPerfectMap_const_nat`: examples and counterexamples.

**Literature-linked results**

- *theorem, close match* — Down-closed maps, non-Hausdorff perfect maps (preserving compact saturated preimages), non-Hausdorff proper maps, agreement with closed maps into T1 codomains, and Smyth-hyperspace quasi-adjoints. (46 declarations; Vermeulen 1994; Escardó 2001; Hofmann & Mislove 1981)

**Sources**: [Vermeulen 1994](https://doi.org/10.1016/0022-4049(94)90047-7), *Proper maps of locales*; [Escardó 2001](https://doi.org/10.1016/s0022-4049(99)00172-3), *The regular-locally compact coreflection of a stably locally compact locale*; [Hofmann & Mislove 1981](https://doi.org/10.1007/bfb0089908), *Local compactness and continuous lattices*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*


### Countable Compactly Filtered Sets, $\mathrm{KF}_\omega$-Sobriety, Rudin Spaces, and Tapered Sets

`PaperLib.Topology.DomainTopology.OmegaWellFiltered` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/DomainTopology/OmegaWellFiltered.lean) · 30 public theorems · 10 definitions · 672 lines

This module develops countable compactly filtered sets (`TopologicalSpace.IsKFOmegaSet`), the $\mathrm{KF}_\omega$-set characterization of $\omega$-well-filtered spaces (`TopologicalSpace.IsOmegaWellFilteredSpace`, imported from `PaperLib.Topology.DomainTopology.OpenWellFiltered`), the $R$-subset systems `SubsetSelection.kf` and `SubsetSelection.kfOmega`, Rudin spaces (`TopologicalSpace.IsRudinSpace`), tapered sets (`TopologicalSpace.IsTapered`) and their equivalence with $\mathcal{D}$-determinedness, second-countable collapse theorems, and countability of standard $H$-completions.

**Main declarations**

- `TopologicalSpace.IsKFOmegaSet`, `TopologicalSpace.isOmegaWellFilteredSpace_iff_forall_isKFOmegaSet`: countable compactly filtered sets and their generic-point characterization of $\omega$-well-filtered spaces.
- `TopologicalSpace.SubsetSelection.kf`, `TopologicalSpace.SubsetSelection.kfOmega`, `TopologicalSpace.IsRudinSpace`, `TopologicalSpace.IsTapered`, `TopologicalSpace.isTapered_iff_isHDetermined_directed`: subset systems, Rudin spaces, and tapered sets.
- `TopologicalSpace.isKFOmegaSet_of_isIrreducible_of_secondCountableTopology`, `TopologicalSpace.isRudinSpace_of_secondCountableTopology`, `TopologicalSpace.SubsetSelection.Completion.secondCountableTopology`, `TopologicalSpace.SubsetSelection.Completion.firstCountableTopology_kfOmega`: second-countable collapse and countability of completions.

**Literature-linked results**

- *theorem, exact match* — Countable compactly filtered sets (KFω-sets), R-subset systems KF and KFω characterizing well-filtered and ω-well-filtered T0 spaces as H-sober spaces, Rudin spaces, tapered sets, and first/second-countable completion theorems. (30 declarations; Xu, Shen, Xi & Zhao 2020; Xu & Zhao 2020; Xu 2021)

**Sources**: [Xu, Shen, Xi & Zhao 2020](https://doi.org/10.1016/j.topol.2020.107323), *On T0 spaces determined by well-filtered spaces*; [Xu & Zhao 2020](https://doi.org/10.1016/j.topol.2020.107080), *On topological Rudin's lemma, well-filtered spaces and sober spaces*; [Xu 2021](https://doi.org/10.1016/j.topol.2020.107548), *On H-sober spaces and H-sobrifications of T0 spaces*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Gierz, Hofmann, Keimel et al. 2003](https://doi.org/10.1017/cbo9780511542725), *Continuous lattices and domains*


### $\omega$-Well-Filtered, Saturated Well-Filtered, and Open Well-Filtered Spaces

`PaperLib.Topology.DomainTopology.OpenWellFiltered` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/DomainTopology/OpenWellFiltered.lean) · 56 public theorems · 5 definitions · 873 lines

This module develops the $\omega$-well-filtered, saturated well-filtered, saturated $\omega$-well-filtered, open well-filtered, and open $\omega$-well-filtered separation properties on arbitrary topological spaces, establishes their chain and $\ll$-chain equivalences, compact saturated intersection theorems (both guardless compactness and nonemptiness under nonemptiness of members), the Shen--Xi--Xu--Zhao equivalence between (saturated) well-filteredness and its countable counterpart, the sobriety theorem for core-compact open well-filtered spaces, local compactness of core-compact open $\omega$-well-filtered spaces, Kou's countable directed least-upper-bound theorem for $\omega$-well-filtered spaces, and `[Nontrivial]` separating witnesses.

**Main declarations**

- `TopologicalSpace.IsOmegaWellFilteredSpace`, `TopologicalSpace.IsSaturatedWellFilteredSpace`, `TopologicalSpace.IsSaturatedOmegaWellFilteredSpace`, `TopologicalSpace.IsOpenWellFilteredSpace`, `TopologicalSpace.IsOpenOmegaWellFilteredSpace`: countable, saturated, and open well-filteredness classes with `is*Space_iff`, `_iff_range`, `_iff_antitone`, and `_iff_isRelCompactChain` characterizations.
- `TopologicalSpace.IsSaturatedWellFilteredSpace.isCompactSaturated_sInter`, `TopologicalSpace.IsSaturatedWellFilteredSpace.nonempty_and_isCompactSaturated_sInter`, `TopologicalSpace.IsOpenWellFilteredSpace.isCompactSaturated_sInter`, `TopologicalSpace.IsOpenOmegaWellFilteredSpace.isCompactSaturated_iInter` (and counterparts): guardless compactness, saturation, and nonemptiness of intersections of $\ll$-filtered families and descending $\ll$-chains.
- `TopologicalSpace.isSaturatedOmegaWellFilteredSpace_iff_isOmegaWellFilteredSpace`, `TopologicalSpace.isSaturatedWellFilteredSpace_iff_isWellFilteredSpace`: Shen--Xi--Xu--Zhao equivalences and hierarchy implications among sober, well-filtered, saturated, and open well-filtered spaces.
- `TopologicalSpace.quasiSober_of_coreCompactSpace_of_isOpenWellFilteredSpace`, `TopologicalSpace.quasiSober_of_coreCompactSpace_of_isWellFilteredSpace`, `TopologicalSpace.locallyCompactSpace_of_coreCompactSpace_of_isOpenOmegaWellFilteredSpace`, `TopologicalSpace.coreCompactSpace_iff_locallyCompactSpace_of_isWellFilteredSpace`, `TopologicalSpace.IsDirectedSet.exists_isGenericPoint_closure_of_countable`, `TopologicalSpace.IsDirectedSet.exists_isLUB_specialization_of_cardinal_le`: core-compact sobriety and local compactness theorems, and Kou's countable directed join theorems.
- `TopologicalSpace.isOpenWellFilteredSpace_prop`, `TopologicalSpace.sInter_singleton_empty_prop`, `TopologicalSpace.isOpenWellFilteredSpace_real`, `TopologicalSpace.isOpenWellFilteredSpace_cocountableSetNat`, `TopologicalSpace.not_coreCompactSpace_cocountableSetNat`, `TopologicalSpace.not_isOpenOmegaWellFilteredSpace_cofinite_nat`: `[Nontrivial]` positive, negative, and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Open well-filtered and open ω-well-filtered spaces, compact saturated intersection properties, and sobriety of core-compact open well-filtered spaces. (26 declarations; Shen, Xi, Xu & Zhao 2020; Xu & Zhao 2020)
- *theorem, exact match* — ω-well-filtered, saturated well-filtered, and saturated ω-well-filtered spaces, descending chain and way-below chain equivalences, equivalence of core-compactness and local compactness on well-filtered spaces, and countable directed suprema. (30 declarations; Xi & Lawson 2017; Xu, Shen, Xi & Zhao 2020; Xu & Zhao 2020)

**Sources**: [Shen, Xi, Xu & Zhao 2020](https://doi.org/10.23638/lmcs-16(4:18)2020), *On open well-filtered spaces*; [Xu & Zhao 2020](https://doi.org/10.1016/j.topol.2020.107540), *Some open problems on well-filtered spaces and sober spaces*; [Xi & Lawson 2017](https://doi.org/10.1016/j.topol.2017.06.002), *On well-filtered spaces and ordered sets*; [Xu, Shen, Xi & Zhao 2020](https://doi.org/10.1016/j.topol.2020.107323), *On T0 spaces determined by well-filtered spaces*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Gierz, Hofmann, Keimel et al. 2003](https://doi.org/10.1017/cbo9780511542725), *Continuous lattices and domains*


### Pointed-Filtered Well-Filtered Spaces, PF-Sober Spaces, and Rudin Spaces

`PaperLib.Topology.DomainTopology.PFWellFiltered` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/DomainTopology/PFWellFiltered.lean) · 26 public theorems · 3 definitions · 876 lines

This module develops pointed-filtered well-filtered spaces (`TopologicalSpace.IsPFWellFilteredSpace`), pointed-filtered sober spaces (`TopologicalSpace.IsPFSoberSpace`), helper API for the Smyth powerdomain (`TopologicalSpace.SmythPowerSpace` from `PaperLib.Topology.DomainTopology.WellFilterification`), Heckmann--Keimel's topological Rudin lemma for irreducible subsets of the Smyth powerdomain (`TopologicalSpace.exists_minimal_isIrreducible_hitCloseds_of_isIrreducible_smyth`), compact-saturated interpolation in locally compact spaces (`TopologicalSpace.exists_smythPowerSpace_between_of_isCompact_subset_isOpen`), Dedekind--MacNeille cut characterizations of PF-well-filtered and PF-sober spaces, the coincidence of PF-well-filteredness and PF-sobriety on locally compact spaces and on Rudin spaces (`TopologicalSpace.IsRudinSpace` from `PaperLib.Topology.DomainTopology.OmegaWellFiltered`), and separating witnesses on `Topology.WithUpperSet ℕ` and its binary product.

**Main declarations**

- `TopologicalSpace.smythPowerSpace_mem_iff`, `TopologicalSpace.SmythPowerSpace.nonempty`, `TopologicalSpace.SmythPowerSpace.isCompactSaturated`, `TopologicalSpace.SmythPowerSpace.isCompact`, `TopologicalSpace.SmythPowerSpace.stableUnderGeneralization`, `TopologicalSpace.sInter_smythPowerSpace`, `TopologicalSpace.isIrreducible_image_smythPowerSpace_of_isFilteredFamily`: helper API for the Smyth powerdomain $Q(X)$ (`TopologicalSpace.SmythPowerSpace X`).
- `TopologicalSpace.IsPFWellFilteredSpace`, `TopologicalSpace.isPFWellFilteredSpace_iff`, `TopologicalSpace.IsWellFilteredSpace.isPFWellFilteredSpace`, `TopologicalSpace.IsPFWellFilteredSpace.of_homeomorph`, `TopologicalSpace.isPFWellFilteredSpace_congr`: pointed-filtered well-filtered spaces.
- `TopologicalSpace.exists_minimal_isIrreducible_hitCloseds_of_isIrreducible_smyth`: Heckmann and Keimel's topological Rudin lemma for irreducible subsets of `TopologicalSpace.SmythPowerSpace X`.
- `TopologicalSpace.IsPFSoberSpace`, `TopologicalSpace.isPFSoberSpace_iff`, `TopologicalSpace.IsPFSoberSpace.isPFWellFilteredSpace`, `TopologicalSpace.IsPFSoberSpace.of_quasiSober`, `TopologicalSpace.IsPFSoberSpace.of_homeomorph`, `TopologicalSpace.isPFSoberSpace_congr`: pointed-filtered sober spaces and implications from classical sobriety and to PF-well-filteredness.
- `TopologicalSpace.exists_smythPowerSpace_between_of_isCompact_subset_isOpen`, `TopologicalSpace.isPFWellFilteredSpace_iff_isPFSoberSpace_of_locallyCompactSpace`: compact-saturated interpolation and equivalence of PF-well-filteredness and PF-sobriety in locally compact spaces.
- `TopologicalSpace.isPFWellFilteredSpace_iff_forall_rudin_cut`, `TopologicalSpace.isPFSoberSpace_iff_forall_isIrreducible_cut`: Dedekind--MacNeille cut characterizations of PF-well-filtered and PF-sober spaces.
- `TopologicalSpace.IsRudinSpace.of_locallyCompactSpace`, `TopologicalSpace.isPFWellFilteredSpace_iff_isPFSoberSpace_of_isRudinSpace`: inclusion of locally compact spaces in Rudin spaces and equivalence of PF-well-filteredness and PF-sobriety for Rudin spaces.
- `TopologicalSpace.isPFSoberSpace_withUpperSet_nat`, `TopologicalSpace.isPFWellFilteredSpace_withUpperSet_nat`, `TopologicalSpace.not_isPFWellFilteredSpace_prod_withUpperSet_nat`: positive witness on `Topology.WithUpperSet ℕ` and failure of finite products for PF-well-filtered spaces.

**Literature-linked results**

- *theorem, close match* — Pointed-filtered well-filtered (PF-well-filtered) and PF-sober spaces, Heckmann–Keimel's topological Rudin lemma for irreducible subsets of the Smyth powerdomain, compact-saturated interpolation, and equivalence on locally compact and Rudin spaces. (26 declarations; Heckmann & Keimel 2013; Xu & Zhao 2020; Xi & Lawson 2017)

**Sources**: [Heckmann & Keimel 2013](https://doi.org/10.1016/j.entcs.2013.09.015), *Quasicontinuous Domains and the Smyth Powerdomain*; [Xu & Zhao 2020](https://doi.org/10.1016/j.topol.2020.107080), *On topological Rudin's lemma, well-filtered spaces and sober spaces*; [Xi & Lawson 2017](https://doi.org/10.1016/j.topol.2017.06.002), *On well-filtered spaces and ordered sets*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Gierz, Hofmann, Keimel et al. 2003](https://doi.org/10.1017/cbo9780511542725), *Continuous lattices and domains*


### Previsions, Forks, Convex Hoare Hyperspaces, and Prevision Functors

`PaperLib.Topology.DomainTopology.PrevisionFunctor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/DomainTopology/PrevisionFunctor.lean) · 139 public theorems · 34 definitions · 1,419 lines

This module develops continuous previsions (`TopologicalSpace.Prevision X`), linear, sublinear, superlinear, subnormalized, and normalized prevision subclasses (`TopologicalSpace.PrevisionKind`, `TopologicalSpace.PrevisionSpace`), Walley-style forks (`TopologicalSpace.Fork X` and `TopologicalSpace.ForkSpace v X`), convex Hoare hyperspaces (`TopologicalSpace.HoareConvexHyperspace Z`), the resulting endofunctors on `TopCat.{u}` as subcontinuation functors, and non-degenerate separating witnesses on `Bool`.

**Main declarations**

- `TopologicalSpace.Prevision`: Scott-continuous, positively homogeneous functionals $\mathcal{L}(X) \to [0, \infty]$ with `DFunLike`, pointwise `PartialOrder`, `OrderBot`, `Lattice`, `AddCommMonoid`, `Module NNReal`, weak subbasic topology (`Prevision.subbasic`, `Prevision.specializes_iff_le`, `Prevision.instT0Space`), embedding into `ContinuationFunctional X` (`Prevision.toContinuation`, `Prevision.isEmbedding_toContinuation`), Dirac previsions (`Prevision.dirac`, `Prevision.continuous_dirac`), and continuous pushforward (`Prevision.map`).
- `TopologicalSpace.Prevision.IsLinear`, `TopologicalSpace.Prevision.IsSublinear`, `TopologicalSpace.Prevision.IsSuperlinear`, `TopologicalSpace.Prevision.IsSubnormalized`, `TopologicalSpace.Prevision.IsNormalized`, `TopologicalSpace.PrevisionKind`, `TopologicalSpace.PrevisionSpace`: linearity and normalization predicates, unified kind/mass subspaces (`LinearPrevision`, `SublinearPrevision`, `SuperlinearPrevision`, `LinearPrevisionSpace`, `SublinearPrevisionSpace`, `SuperlinearPrevisionSpace`), and preservation under Dirac and pushforward.
- `TopologicalSpace.Fork`, `TopologicalSpace.ForkSpace`: pairs $(F^-, F^+)$ of a superlinear and a sublinear prevision satisfying Walley's coherence inequalities, with product-induced weak topology, specialization order, $T_0$ separation, Dirac forks, and continuous pushforward.
- `TopologicalSpace.HoareConvexHyperspace`: subspace of nonempty closed cone-convex subsets in a topological `NNReal`-module.
- `TopCat.previsionFunctor`, `TopCat.previsionVariantFunctor`, `TopCat.linearPrevisionFunctor`, `TopCat.sublinearPrevisionFunctor`, `TopCat.superlinearPrevisionFunctor`, `TopCat.forkFunctor`, `TopCat.isSubcontinuationFunctor_previsionFunctor`, `TopCat.isSubcontinuationFunctor_previsionVariantFunctor`: endofunctors on `TopCat.{u}` and subcontinuation functor proofs.
- `TopologicalSpace.nontrivial_prevision_bool`, `TopologicalSpace.nontrivial_linearPrevisionSpace_bool`, `TopologicalSpace.nontrivial_fork_bool`, `TopologicalSpace.nontrivial_forkSpace_bool`, `TopologicalSpace.exists_sublinear_normalized_not_superlinear_bool`, `TopologicalSpace.exists_superlinear_normalized_not_sublinear_bool`: positive and negative witnesses on `Bool`.

**Literature-linked results**

- *theorem, exact match* — Scott-continuous positively homogeneous previsions on lower semicontinuous [0, ∞]-valued functions, linear, sublinear, superlinear, subnormalized, and normalized subclasses, Walley forks, convex Hoare hyperspaces, and subcontinuation functors on TopCat. (139 declarations; Goubault-Larrecq 2007)

**Sources**: [Goubault-Larrecq 2007](https://doi.org/10.1007/978-3-540-74915-8_40), *Continuous previsions*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Gierz, Hofmann, Keimel et al. 2003](https://doi.org/10.1017/cbo9780511542725), *Continuous lattices and domains*


### Projective Limits of Topological Spaces, $R$-Nice Endofunctors, and EP-Systems

`PaperLib.Topology.DomainTopology.ProjectiveLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/DomainTopology/ProjectiveLimit.lean) · 88 public theorems · 22 definitions · 1,376 lines

This module develops the general theory of full continuous maps, canonical projective limits of contravariant diagrams `P : Iᵒᵖ ⥤ TopCat.{u}`, directed open-set bases on projective limits, nonemptiness of $\omega$-projective systems with surjective bonding maps, $R$-nice endofunctors and their comparison-map embedding theorem, embedding-projection pairs and systems, and cone-relative natural retractions.

**Main declarations**

- `TopologicalSpace.IsFullMap`, `TopologicalSpace.isFullMap_iff_isInducing`, `TopologicalSpace.isFullMap_of_generateFrom`, `TopologicalSpace.isEmbedding_of_isFullMap_of_t0Space`, `TopologicalSpace.isHomeomorph_of_surjective_isFullMap_of_t0Space`: full maps, subbasis criterion, and inducing/embedding/homeomorphism characterizations on $T_0$ spaces.
- `TopCat.projectiveBonding`, `TopCat.projectiveLimitCarrier`, `TopCat.projectiveLimitObj`, `TopCat.projectiveLimitProj`, `TopCat.projectiveLimitCone`, `TopCat.projectiveLimitConeIsLimit`: projective diagrams `P : Iᵒᵖ ⥤ TopCat.{u}` and their canonical limit cones.
- `TopCat.largestOpen`, `TopCat.iUnion_proj_preimage_largestOpen`, `TopCat.directed_proj_preimage_largestOpen`, `TopCat.sSup_range_proj_preimage_largestOpen`, `TopCat.isTopologicalBasis_proj_preimage`: directed open-set exhaustion and projection-preimage basis on projective limits over directed preorders.
- `TopCat.IsOmegaProjective`, `TopCat.nonempty_projectiveLimitCarrier_of_uliftNat_surjective`, `TopCat.nonempty_projectiveLimitCarrier_of_nat_surjective`, `TopCat.nonempty_projectiveLimitCarrier_of_isOmegaProjective_surjective`: countable cofinal ($\omega$-projective) preorders and nonemptiness under surjective bonding maps.
- `TopCat.projectiveComparisonMap`, `TopCat.PreservesProjectiveLimit`, `TopCat.IsRNiceFunctor`, `TopCat.IsNiceFunctor`, `TopCat.IsRNiceFunctor.isFullMap_comparisonMap`, `TopCat.IsRNiceFunctor.isEmbedding_comparisonMap`: canonical comparison maps, preservation of projective limits, and the full-map / embedding theorem for $R$-nice endofunctors.
- `TopologicalSpace.IsEPPair`, `TopologicalSpace.IsProjection`, `TopCat.IsEPSystem`, `TopCat.EPDiagram`, `TopCat.IsCoherentEPSystem`, `TopCat.IsCoherentEPSystem.isEPSystem`, `TopCat.isCoherentEPSystem_of_isEPSystem_of_t0Space`, `CategoryTheory.RelativeNaturalRetraction`, `CategoryTheory.RelativeNaturalRetraction.ofNatTrans_retPt`, `CategoryTheory.RelativeNaturalRetraction.ofNatTrans_secPt`, `CategoryTheory.RelativeNaturalRetraction.ofNatTrans_retObj`, `CategoryTheory.RelativeNaturalRetraction.ofNatTrans_secObj`, `CategoryTheory.RelativeNaturalRetraction.isLimitOfIsLimit`: embedding-projection pairs, ep-systems, coherent ep-systems, and cone-relative natural retractions transferring limit cones.

**Literature-linked results**

- *theorem, close match* — Full continuous maps, canonical projective limits of contravariant diagrams in TopCat, directed open-set bases, nonemptiness of ω-projective limits with surjective bonding maps, R-nice endofunctors, embedding-projection systems, and relative natural retractions. (88 declarations; Hofmann & Mislove 1981; Plotkin 1976)

**Sources**: [Hofmann & Mislove 1981](https://doi.org/10.1007/bfb0089908), *Local compactness and continuous lattices*; [Plotkin 1976](https://doi.org/10.1137/0205035), *A powerdomain construction*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Gierz, Hofmann, Keimel et al. 2003](https://doi.org/10.1017/cbo9780511542725), *Continuous lattices and domains*


### Reflective Hulls in the Category of $T_0$ Spaces

`PaperLib.Topology.DomainTopology.ReflectiveHull` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/DomainTopology/ReflectiveHull.lean) · 32 public theorems · 7 definitions · 988 lines

This module develops replete reflective subcategories of $\mathbf{Top}_0$ (`T0TopCat.{u}`), their closure under limits and Skula-closed (front-closed / $b$-closed) subspaces in the presence of a non-$T_1$ space, the existence of the reflective hull $\mathscr{H}(\mathscr{C})$ of a class $\mathscr{C}$ of $T_0$ spaces containing a non-$T_1$ space (Hou, Li, Miao & Zhao 2023), and the embedding-puncture criterion guaranteeing $\mathscr{H}(\mathscr{C}) = \mathbf{Top}_0$.

**Main declarations**

- `TopologicalSpace.IsReflectiveT0Subcategory`, `TopologicalSpace.isReflectiveT0Subcategory_def`, `TopologicalSpace.isReflectiveT0Subcategory_iff`, `TopologicalSpace.IsReflectiveT0Subcategory.isClosedUnderIsomorphisms`, `TopologicalSpace.IsReflectiveT0Subcategory.congr_homeomorph`, `TopologicalSpace.IsReflectiveT0Subcategory.of_reflective`, `TopologicalSpace.IsReflectiveT0Subcategory.reflective`, `TopologicalSpace.isReflectiveT0Subcategory_top`, `TopologicalSpace.SubsetSelection.isReflectiveT0Subcategory_sobProperty`: replete reflective full subcategories of `T0TopCat.{u}` and equivalence with `CategoryTheory.Reflective P.ι`.
- `TopologicalSpace.IsReflectiveT0Subcategory.isClosedUnderLimitsOfShape`, `TopologicalSpace.IsReflectiveT0Subcategory.of_isRetract`, `TopologicalSpace.isSkulaClosed_iff_forall_disjoint`, `TopologicalSpace.IsSkulaDense`, `TopologicalSpace.mem_skulaClosure_iff_forall_open_closed`, `TopologicalSpace.IsSkulaDense.eq_of_comp_eq`, `TopologicalSpace.IsSkulaDense.injective_nhdsPreimage`, `TopologicalSpace.IsReflectiveT0Subcategory.isSkulaClosed_subtype`, `TopologicalSpace.isReflectiveT0Subcategory_iInf`: closure of replete reflective subcategories of `T0TopCat.{u}` under small limits, retracts, Skula-closed ($b$-closed) subspaces (when a non-$T_1$ object is present), and arbitrary intersections.
- `TopologicalSpace.reflectiveHullT0`, `TopologicalSpace.reflectiveHullT0_def`, `TopologicalSpace.mem_reflectiveHullT0_iff`, `TopologicalSpace.le_reflectiveHullT0`, `TopologicalSpace.reflectiveHullT0_minimal`, `TopologicalSpace.reflectiveHullT0_mono`, `TopologicalSpace.isReflectiveT0Subcategory_reflectiveHullT0`, `TopologicalSpace.reflectiveHullT0_idem_of_exists_not_t1Space`, `TopologicalSpace.exists_reflectiveHullT0_of_exists_not_t1Space`: the reflective hull operator on `ObjectProperty T0TopCat.{u}` and its existence theorem.
- `TopologicalSpace.reflectiveHullT0_eq_top_of_contains`: density criterion showing `reflectiveHullT0 C = ⊤` whenever every $T_0$ space embeds into a member of `C` whose single-point complements outside the image also lie in `C`.

**Literature-linked results**

- *theorem, exact match* — Skula-closed (front-closed / b-closed) subspaces, Skula-dense (epimorphic in Top0) maps, and closure of replete reflective subcategories of Top0 under Skula-closed subspaces. (11 declarations; Skula 1969; Hou, Li, Miao & Zhao 2023)
- *theorem, exact match* — Replete reflective subcategories of T0TopCat, existence and minimality of the reflective hull of any class containing a non-T1 space, and the puncture density criterion forcing the reflective hull to equal Top0. (21 declarations; Hou, Li, Miao & Zhao 2023)

**Sources**: [Skula 1969](https://doi.org/10.1090/s0002-9947-1969-0248718-5), *On a Reflective Subcategory of the Category of all Topological Spaces*; [Hou, Li, Miao & Zhao 2023](https://zbmath.org/?q=an%3A07800537), *The reflective hulls of some subcategories in the category of all T0 spaces*; [Gierz, Hofmann, Keimel et al. 2003](https://doi.org/10.1017/cbo9780511542725), *Continuous lattices and domains*; Johnstone 1982, *Stone spaces*


### Domain-Theoretic Relative Compactness, $\ll$-Filtered Families, and the $\ll$-Rudin Lemma

`PaperLib.Topology.DomainTopology.RelCompact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/DomainTopology/RelCompact.lean) · 43 public theorems · 3 definitions · 518 lines

This module develops the binary domain-theoretic relative compactness relation $A \ll B$ (`TopologicalSpace.RelCompact`) on subsets of an arbitrary topological space $X$, $\ll$-filtered families (`TopologicalSpace.IsRelCompactFilteredFamily`), descending $\ll$-chains (`TopologicalSpace.IsRelCompactChain`), countable chain extraction for filtered and $\ll$-filtered families, and the $\ll$-Rudin lemma producing minimal irreducible closed sets meeting every member of a $\ll$-filtered family without any $T_0$ separation assumption.

**Main declarations**

- `TopologicalSpace.RelCompact`: binary relative compactness $A \ll B$ ($A \subseteq B$ and every open cover of $B$ admits a finite subfamily covering $A$), with monotonicity, transitivity, directed-cover elimination (`TopologicalSpace.RelCompact.elim_directedOn_cover`), saturation stability on the left (`TopologicalSpace.RelCompact.nhdsKer_left`), open-target simplification (`TopologicalSpace.relCompact_iff_subcover_of_isOpen`), compact-target collapse (`TopologicalSpace.relCompact_iff_subset_of_isCompact`, `TopologicalSpace.relCompact_iff_subset_of_isCompactSaturated`), and coincidence with `Order.WayBelow` on `TopologicalSpace.Opens X` (`TopologicalSpace.Opens.wayBelow_iff_relCompact`).
- `TopologicalSpace.forall_finite_subcover_prop_true_false`, `TopologicalSpace.not_relCompact_prop_true_false`, `TopologicalSpace.relCompact_Icc_Ioo_real`, `TopologicalSpace.not_relCompact_univ_real`: sharpness witness on Sierpiński space `Prop` showing that the finite-subcover condition alone does not imply $A \subseteq B$, together with positive and negative `[Nontrivial]` benchmarks on `ℝ`.
- `TopologicalSpace.IsRelCompactFilteredFamily`: nonempty families of subsets downward-directed with respect to `TopologicalSpace.RelCompact`, with reduction to `TopologicalSpace.IsFilteredFamily` and equivalence on families of compact or compact saturated sets.
- `TopologicalSpace.IsRelCompactChain`: countable sequences $(A_n)_{n \in \mathbb{N}}$ satisfying $A_{n+1} \ll A_n$ for all $n$, with antitonicity, strict-index relative compactness, shift invariance, and range $\ll$-filteredness.
- `TopologicalSpace.IsFilteredFamily.exists_antitone_sInter_eq`, `TopologicalSpace.IsRelCompactFilteredFamily.exists_isRelCompactChain_sInter_eq`: extraction of an antitone chain (respectively, a descending $\ll$-chain) with identical intersection from any countable filtered (respectively, countable $\ll$-filtered) family.
- `TopologicalSpace.exists_minimalHitCloseds_subset_of_isRelCompactFilteredFamily`, `TopologicalSpace.exists_minimal_isIrreducible_hitCloseds_of_isRelCompactFilteredFamily`: the $\ll$-Rudin lemma for $\ll$-filtered families of arbitrary subsets.

**Literature-linked results**

- *theorem, exact match* — Domain-theoretic binary relative compactness A ≪ B on subsets of arbitrary topological spaces, agreement with the way-below relation on Opens X, ≪-filtered families, countable ≪-chain extraction, and the T0-free ≪-Rudin minimal irreducible hitting-set lemma. (43 declarations; Rudin 1981; Heckmann & Keimel 2013; Shen, Xi, Xu & Zhao 2020)

**Sources**: [Rudin 1981](https://zbmath.org/?q=an%3A0457.04007), *Directed sets which converge*; [Heckmann & Keimel 2013](https://doi.org/10.1016/j.entcs.2013.09.015), *Quasicontinuous Domains and the Smyth Powerdomain*; [Shen, Xi, Xu & Zhao 2020](https://doi.org/10.23638/lmcs-16(4:18)2020), *On open well-filtered spaces*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Gierz, Hofmann, Keimel et al. 2003](https://doi.org/10.1017/cbo9780511542725), *Continuous lattices and domains*


### Topological Rudin Lemma, Directed Sets, KF-Sets, $d$-Spaces, and Well-Filtered Spaces

`PaperLib.Topology.DomainTopology.Rudin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/DomainTopology/Rudin.lean) · 67 public theorems · 8 definitions · 920 lines

This module develops the foundational domain-topology infrastructure for non-Hausdorff spaces: compact saturated subsets (`TopologicalSpace.IsCompactSaturated`), downward-directed families of subsets (`TopologicalSpace.IsFilteredFamily`), minimal closed hitting sets (`TopologicalSpace.hitCloseds` and `TopologicalSpace.minimalHitCloseds`), the topological Rudin lemma (`TopologicalSpace.exists_minimalHitCloseds_subset` and `TopologicalSpace.isIrreducible_of_mem_minimalHitCloseds`), directed sets (`TopologicalSpace.IsDirectedSet`), $d$-spaces (`TopologicalSpace.IsDSpace`) and their order-theoretic characterization (`TopologicalSpace.isDSpace_iff_isDirectedComplete_and_isOpen_scott`), KF-sets (`TopologicalSpace.IsKFSet`), well-filtered spaces (`TopologicalSpace.IsWellFilteredSpace`), the domain-topology hierarchy, and `[Nontrivial]` separating witnesses.

**Main declarations**

- `TopologicalSpace.IsCompactSaturated`: compact subsets stable under generalization (`IsCompact K ∧ StableUnderGeneralization K`), with closure under `∅`, `∪`, `nhdsKer`, continuous saturated images `nhdsKer (f '' K)`, and collapse to `IsCompact` in $T_1$ spaces.
- `TopologicalSpace.IsFilteredFamily`: nonempty downward-directed families of subsets (`ℱ.Nonempty ∧ DirectedOn (· ⊇ ·) ℱ`), with monotone-map and continuous-saturation image preservation.
- `TopologicalSpace.hitCloseds`, `TopologicalSpace.minimalHitCloseds`: the family $\mathcal{M}(\mathcal{F})$ of closed sets meeting every member of $\mathcal{F}$ and its inclusion-minimal subfamily $m(\mathcal{F})$.
- `TopologicalSpace.exists_minimalHitCloseds_subset`, `TopologicalSpace.isIrreducible_of_mem_minimalHitCloseds`: the two halves of the topological Rudin lemma.
- `TopologicalSpace.IsDirectedSet`, `TopologicalSpace.IsDSpace`, `TopologicalSpace.isDSpace_iff_isDirectedComplete_and_isOpen_scott`: directed subsets with respect to the specialization order, $d$-spaces, and their characterization via directed completeness of `Specialization X` and Scott-openness of all open subsets.
- `TopologicalSpace.IsKFSet`, `TopologicalSpace.IsWellFilteredSpace`, `TopologicalSpace.isWellFilteredSpace_iff_forall_isKFSet`: KF-sets (including continuous-image preservation), well-filtered spaces, and the KF-set generic-point characterization.
- `TopologicalSpace.IsDirectedSet.isKFSet`, `TopologicalSpace.IsKFSet.isIrreducible`, `TopologicalSpace.IsWellFilteredSpace.of_quasiSober`, `TopologicalSpace.IsDSpace.of_isWellFilteredSpace`, `TopologicalSpace.IsWellFilteredSpace.of_t2Space`, `TopologicalSpace.IsDSpace.of_t1Space`, `TopologicalSpace.quasiSober_of_finite`, `TopologicalSpace.quasiSober_prop`: hierarchy inclusions between directed sets, KF-sets, irreducible sets, sober spaces, well-filtered spaces, $d$-spaces, Hausdorff spaces, $T_1$ spaces, finite spaces, and `Prop`.
- `TopologicalSpace.isWellFilteredSpace_real`, `TopologicalSpace.isDSpace_real`, `TopologicalSpace.isDSpace_cofinite_nat`, `TopologicalSpace.not_isWellFilteredSpace_cofinite_nat`, `TopologicalSpace.not_isDSpace_withScott_nat`, `TopologicalSpace.isWellFilteredSpace_cocountableSetNat`, `TopologicalSpace.not_quasiSober_cocountableSetNat`: `[Nontrivial]` positive and negative separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Compact saturated subsets, downward-directed families of subsets, minimal closed hitting sets, and the topological Rudin lemma guaranteeing irreducibility of minimal closed sets hitting a filtered family of nonempty compact saturated sets. (29 declarations; Heckmann & Keimel 2013; Xu & Zhao 2020)
- *theorem, exact match* — Specialization-directed subsets, d-spaces, compactly filtered (KF) sets, well-filtered spaces and their KF-set characterization, sobriety/well-filtered/d-space implications, and separating witnesses on R, cofinite N, and cocountable N. (38 declarations; Xi & Lawson 2017; Xu, Shen, Xi & Zhao 2020; Xi & Zhao 2015)

**Sources**: [Heckmann & Keimel 2013](https://doi.org/10.1016/j.entcs.2013.09.015), *Quasicontinuous Domains and the Smyth Powerdomain*; [Xu & Zhao 2020](https://doi.org/10.1016/j.topol.2020.107080), *On topological Rudin's lemma, well-filtered spaces and sober spaces*; [Xi & Lawson 2017](https://doi.org/10.1016/j.topol.2017.06.002), *On well-filtered spaces and ordered sets*; [Xu, Shen, Xi & Zhao 2020](https://doi.org/10.1016/j.topol.2020.107323), *On T0 spaces determined by well-filtered spaces*; [Xi & Zhao 2015](https://doi.org/10.1017/s0960129515000171), *Well-filtered spaces and their dcpo models*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A compendium of continuous lattices*


### Scott Topologies on Binary and Finite Products

`PaperLib.Topology.DomainTopology.ScottProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/DomainTopology/ScottProduct.lean) · 16 public theorems · 4 definitions · 925 lines

This module characterizes when the product of Scott topologies coincides with the Scott topology on binary and finite products:

- **Core-compactness of continuous preorders**: equips `Topology.WithScott P` with a `CoreCompactSpace` instance whenever `Order.IsContinuousPreorder P` holds (`Topology.WithScott.instCoreCompactSpace`).
- **Scott topology on binary products**: proves that the Scott topology on `P × Q` refines the product of the Scott topologies (`Topology.scott_prod_le`), establishes equality when `Topology.WithScott P` is core-compact (`Topology.scott_prod_eq_of_coreCompactSpace`), proves the converse characterization (`Topology.coreCompactSpace_withScott_of_forall_scott_prod_eq` and `Topology.scott_prod_eq_iff_coreCompactSpace`), and proves equality when both Scott spaces are first-countable (`Topology.scott_prod_eq_of_firstCountableTopology`).
- **Scott topology on finite products**: extends both equality theorems to finite products `Fin n → P` (`Topology.scott_pi_eq_of_coreCompactSpace` and `Topology.scott_pi_eq_of_firstCountableTopology`).
- **Concrete `[Nontrivial]` positive and sharpness witnesses**: verifies product-Scott coincidence on `Prop`, `Set ℕ`, and `ℕ` (`Topology.scott_prod_eq_prop`, `Topology.scott_prod_eq_set_nat`, `Topology.scott_prod_eq_nat`, `Topology.scott_pi_eq_prop`, `Topology.scott_pi_eq_set_nat`, `Topology.scott_pi_eq_nat`), and constructs Johnstone's countable directed-complete poset `Topology.JohnstoneDcpo` whose Scott space is not core-compact (`Topology.not_coreCompactSpace_withScott_johnstoneDcpo`), showing that the product of Scott topologies can be strictly coarser than the Scott topology of the product even for directed-complete posets (`Topology.exists_not_prod_scott_le_scott_prod`).

**Main declarations**

- `Topology.WithScott.instCoreCompactSpace`: core-compactness of `Topology.WithScott P` for any continuous preorder `P`.
- `Topology.scott_prod_le`, `Topology.scott_prod_eq_of_coreCompactSpace`, `Topology.coreCompactSpace_withScott_of_forall_scott_prod_eq`, `Topology.scott_prod_eq_iff_coreCompactSpace`, `Topology.scott_prod_eq_of_firstCountableTopology`: comparison and coincidence criteria between `@instTopologicalSpaceProd P Q (Topology.scott P Set.univ) (Topology.scott Q Set.univ)` and `Topology.scott (P × Q) Set.univ`.
- `Topology.scott_pi_eq_of_coreCompactSpace`, `Topology.scott_pi_eq_of_firstCountableTopology`: coincidence of the Scott topology on `Fin n → P` with the product topology under core-compactness or first-countability.
- `Topology.scott_prod_eq_prop`, `Topology.scott_prod_eq_set_nat`, `Topology.scott_prod_eq_nat`, `Topology.scott_pi_eq_prop`, `Topology.scott_pi_eq_set_nat`, `Topology.scott_pi_eq_nat`, `Topology.JohnstoneDcpo`, `Topology.not_coreCompactSpace_withScott_johnstoneDcpo`, `Topology.exists_not_prod_scott_le_scott_prod`: `[Nontrivial]` positive and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Johnstone's non-sober dcpo counterexample witnessing failure of core-compactness and strict refinement of the product of Scott topologies by the Scott topology on a binary product. (3 declarations; Johnstone 1981)
- *theorem, close match* — Comparison of the Scott topology on binary and finite products with the product of Scott topologies, equality under core-compactness or first countability, and equivalence with core-compactness of WithScott P. (13 declarations; Hofmann & Mislove 1981; Johnstone 1981)

**Sources**: [Johnstone 1981](https://doi.org/10.1007/bfb0089911), *Scott is not always sober*; [Hofmann & Mislove 1981](https://doi.org/10.1007/bfb0089908), *Local compactness and continuous lattices*; [Gierz, Hofmann, Keimel et al. 2003](https://doi.org/10.1017/cbo9780511542725), *Continuous lattices and domains*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*


### Cone Convexity, Semitopological Cones, and Almost-Open Addition

`PaperLib.Topology.DomainTopology.SemitopologicalCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/DomainTopology/SemitopologicalCone.lean) · 34 public theorems · 7 definitions · 1,005 lines

This module develops cone-convex sets (`TopologicalSpace.IsConeConvex`), the cone-convex hull closure operator (`TopologicalSpace.coneConvexHull`), semitopological cones (`TopologicalSpace.IsSemitopologicalCone`), topological cones (`TopologicalSpace.IsTopologicalCone`), locally convex cones (`TopologicalSpace.IsLocallyConvexCone`), locally convex compact cones (`TopologicalSpace.IsLocallyConvexCompactCone`), and almost-open addition (`TopologicalSpace.HasAlmostOpenAdd`) over `ℝ≥0`.

**Main declarations**

- `TopologicalSpace.IsConeConvex`, `TopologicalSpace.isConeConvex_def`, `TopologicalSpace.isConeConvex_iff`: convexity under nonnegative combinations $a x + b y$ with $a + b = 1$ in an `ℝ≥0`-module, closed under `univ`, `∅`, `∩`, `⋂₀`, and `⋂`.
- `TopologicalSpace.coneConvexHull`, `TopologicalSpace.coneConvexHull_def`, `TopologicalSpace.isConeConvex_coneConvexHull`, `TopologicalSpace.subset_coneConvexHull`, `TopologicalSpace.coneConvexHull_minimal`, `TopologicalSpace.mem_coneConvexHull_iff_finset`: the smallest cone-convex superset and its `Finset` combination characterization.
- `TopologicalSpace.IsSemitopologicalCone`, `TopologicalSpace.isSemitopologicalCone_iff`, `TopologicalSpace.IsTopologicalCone`, `TopologicalSpace.isTopologicalCone_iff`, `TopologicalSpace.IsLocallyConvexCone`, `TopologicalSpace.isLocallyConvexCone_iff`, `TopologicalSpace.IsLocallyConvexCompactCone`, `TopologicalSpace.isLocallyConvexCompactCone_iff`, `TopologicalSpace.HasAlmostOpenAdd`, `TopologicalSpace.hasAlmostOpenAdd_iff`, `TopologicalSpace.mem_nhdsKer_image2_add_iff`.
- Positive and negative separating witnesses on `ℝ≥0`, `ℝ≥0∞` equipped with the Scott topology, and `ℝ`.

**Literature-linked results**

- *theorem, exact match* — Cone-convex subsets and cone-convex hulls over ℝ≥0, semitopological, topological, locally convex, and locally convex compact cones, almost-open addition, and Scott vs. Euclidean witnesses on ℝ≥0 and [0, ∞]. (34 declarations; Keimel 2008)

**Sources**: [Keimel 2008](https://doi.org/10.1007/s00233-008-9078-0), *Topological cones: functional analysis in a T0-setting*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Gierz, Hofmann, Keimel et al. 2003](https://doi.org/10.1017/cbo9780511542725), *Continuous lattices and domains*


### Skula Topology, $\boldsymbol{\Pi}^0_2$ Subsets, and Cofinite-Open Dichotomy

`PaperLib.Topology.DomainTopology.Skula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/DomainTopology/Skula.lean) · 45 public theorems · 4 definitions · 755 lines

This module develops the Skula (strong) topology (`TopologicalSpace.skulaTopology`), its locally closed basis and closure characterizations, $\boldsymbol{\Pi}^0_2$ subset APIs, canonical properties of `CofiniteTopology ℕ` and `Topology.WithScott ℕ`, and de Brecht's order-topological dichotomy for countable $T_D$ spaces whose nonempty open subsets are cofinite.

**Main declarations**

- `TopologicalSpace.skulaTopology`, `TopologicalSpace.IsSkulaOpen`, `TopologicalSpace.IsSkulaClosed`, `TopologicalSpace.skulaClosure`: Skula topology, openness, closedness, closure, locally closed basis, neighborhood basis, closure criterion, and subspace functoriality.
- `TopologicalSpace.isPi0Two_iff_exists_isClosed_union_isOpen`, `TopologicalSpace.IsPi0Two.union`, `TopologicalSpace.IsPi0Two.biUnion_finset`, `TopologicalSpace.isPi0Two_singleton`, `TopologicalSpace.isPi0Two_of_finite`, `TopologicalSpace.IsPi0Two.image_val`: $\boldsymbol{\Pi}^0_2$ closure and subspace transfer.
- `Topology.WithScott.isOpen_iff_nat`, `TopologicalSpace.isIrreducible_cofinite_nat`, `TopologicalSpace.isIrreducible_withScott_nat`, `TopologicalSpace.isCompact_cofinite_nat`, `TopologicalSpace.isCompactSaturated_Ici_withScott_nat`: canonical properties of `CofiniteTopology ℕ` and `Topology.WithScott ℕ`.
- `TopologicalSpace.exists_strictMono_or_infinite_antichain`, `TopologicalSpace.exists_strictMono_subseq_strictMono_or_antichain`, `TopologicalSpace.nonempty_homeomorph_cofinite_of_antichain`, `TopologicalSpace.nonempty_homeomorph_withScott_of_strictMono`, `TopologicalSpace.exists_pi0Two_homeomorph_cofinite_or_withScott`, `TopologicalSpace.exists_strictMono_subseq_isPi0Two_homeomorph_cofinite_or_withScott`: order-theoretic and $\boldsymbol{\Pi}^0_2$ cofinite-open dichotomy theorems.

**Literature-linked results**

- *theorem, exact match* — The Skula (strong / b-) topology generated by open and closed subsets, locally closed neighborhood basis, Skula-closed intersection/subspace properties, and Skula closure characterizations. (23 declarations; Skula 1969)
- *theorem, close match* — Π⁰₂ subsets (intersections of countable families of locally closed sets) and de Brecht's dichotomy embedding CofiniteTopology ℕ or WithScott ℕ as a Π⁰₂ subspace of any infinite countable TD space with cofinite nonempty opens. (22 declarations; de Brecht 2013)

**Sources**: [Skula 1969](https://doi.org/10.1090/s0002-9947-1969-0248718-5), *On a Reflective Subcategory of the Category of all Topological Spaces*; [de Brecht 2013](https://doi.org/10.1016/j.apal.2012.11.001), *Quasi-Polish spaces*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; Engelking 1989, *General Topology*


### The Smyth Power Space and Order-Topological Well-Filteredness

`PaperLib.Topology.DomainTopology.SmythPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/DomainTopology/SmythPower.lean) · 64 public theorems · 3 definitions · 1,251 lines

This module develops the *Smyth power space* `TopologicalSpace.SmythPower X` ($P_S(X) := P_S(\mathcal{Q}^*(X))$) on the family `TopologicalSpace.SmythPower.nonemptyCompactSaturateds X` of nonempty compact saturated subsets of a topological space $X$ equipped with the upper Vietoris topology, establishes its order-topological completeness and sobriety theorems, and proves three fundamental theorems on order-defined topologies of partially ordered sets:

1. **Smyth power space, Smyth order, and principal embedding** (`\label{def:dt-smyth-power-space}`): `TopologicalSpace.SmythPower.nonemptyCompactSaturateds`, `TopologicalSpace.SmythPower`, unconditional $T_0$ separation (`SmythPower.instT0Space`), reverse-inclusion specialization order (`SmythPower.specializes_iff_subset`, `SmythPower.specialization_le_iff_subset`), and the canonical principal upper-set map `SmythPower.principalUpper` ($x \mapsto \mathrm{nhdsKer}\{x\}$), which is always continuous and topologically inducing and is an embedding if and only if $X$ is $T_0$.
2. **Smyth suprema, compact saturated unions, and the $d$-space criterion** (`\label{prop:dt-smyth-sups-unions-dspace}`): least upper bounds in `Specialization (SmythPower X)` exist if and only if the carrier intersection belongs to `SmythPower.nonemptyCompactSaturateds X` (set and indexed forms), unions over nonempty compact saturated families in `SmythPower X` belong to `SmythPower.nonemptyCompactSaturateds X` and compute greatest lower bounds in the Smyth order, and $X$ is well-filtered if and only if `SmythPower X` is a $d$-space (`TopologicalSpace.isWellFilteredSpace_iff_isDSpace_smythPower`), yielding nonempty compact saturated intersections for filtered families in $\mathcal{Q}^*(X)$.
3. **Heckmann--Keimel--Schalk sobriety theorem** (`\label{thm:dt-heckmann-keimel-schalk}`): three-way equivalence (`TopologicalSpace.quasiSober_smythPower_tfae`, `TopologicalSpace.quasiSober_smythPower_iff`) between `QuasiSober X`, the irreducible hyperspace intersection property on `SmythPower X`, and `QuasiSober (SmythPower X)`.
4. **Sobriety of the upper topology, the Xi--Lawson theorem, and the Alexandrov--Noetherian equivalence** (`\label{thm:dt-order-topologies-sobriety-wf}`):
- Upper topology sobriety criterion (`Topology.IsUpper.quasiSober_iff_forall_isIrreducible_exists_isLUB`, `Topology.WithUpper.quasiSober_of_completeLattice` on complete lattices);
- Xi--Lawson theorem (`Topology.IsScott.isWellFilteredSpace_of_semilatticeSup`, `Topology.WithScott.instIsWellFilteredSpace`): every directed-complete sup-semilattice (and in particular every complete lattice) is well-filtered in its Scott topology;
- Alexandrov upper-set topology (`Topology.IsUpperSet`, `Topology.WithUpperSet`): $T_0$ separation, equivalence of irreducibility and upward-directedness, finite-upper-closure characterization of $\mathcal{Q}^*(P, \alpha(P))$, and the seven-way equivalence with the ascending chain condition `WellFoundedGT P` (`Topology.WithUpperSet.wellFoundedGT_tfae`).
5. **`[Nontrivial]` separating witnesses**: positive and negative witnesses across `SmythPower ℝ`, `SmythPower CocountableSetNat`, `SmythPower (CofiniteTopology ℕ)`, `WithUpper`, `WithScott`, and `WithUpperSet` on `ℕ` and `ℕᵒᵈ`.

**Main declarations**

- `TopologicalSpace.SmythPower.nonemptyCompactSaturateds`, `TopologicalSpace.SmythPower`, `TopologicalSpace.SmythPower.instT0Space`, `TopologicalSpace.SmythPower.specializes_iff_subset`, `TopologicalSpace.SmythPower.specialization_le_iff_subset`, `TopologicalSpace.SmythPower.principalUpper`, `TopologicalSpace.SmythPower.isInducing_principalUpper`, `TopologicalSpace.SmythPower.isEmbedding_principalUpper`.
- `TopologicalSpace.SmythPower.exists_isLUB_iff_biInter_mem`, `TopologicalSpace.SmythPower.isLUB_of_biInter_mem`, `TopologicalSpace.SmythPower.carrier_eq_biInter_of_isLUB`, `TopologicalSpace.SmythPower.exists_isLUB_range_iff_iInter_mem`, `TopologicalSpace.SmythPower.biUnion_carrier_mem_nonemptyCompactSaturateds`, `TopologicalSpace.SmythPower.isGLB_biUnion_carrier`.
- `TopologicalSpace.isWellFilteredSpace_iff_nonemptyCompactSaturateds`, `TopologicalSpace.IsWellFilteredSpace.sInter_mem_nonemptyCompactSaturateds`, `TopologicalSpace.isWellFilteredSpace_iff_isDSpace_smythPower`.
- `TopologicalSpace.quasiSober_smythPower_tfae`, `TopologicalSpace.quasiSober_smythPower_iff`.
- `Topology.IsUpper.quasiSober_iff_forall_isIrreducible_exists_isLUB`, `Topology.WithUpper.quasiSober_iff_forall_isIrreducible_exists_isLUB`, `Topology.IsUpper.quasiSober_of_completeLattice`, `Topology.WithUpper.quasiSober_of_completeLattice`.
- `Topology.IsScott.isWellFilteredSpace_of_semilatticeSup`, `Topology.IsScott.isWellFilteredSpace_of_completeLattice`, `Topology.WithScott.instIsWellFilteredSpace`, `Topology.WithScott.isWellFilteredSpace_of_completeLattice`.
- `Topology.WithUpperSet.isIrreducible_iff_directedOn`, `Topology.WithUpperSet.isIrreducible_iff_isDirectedSet`, `Topology.WithUpperSet.mem_nonemptyCompactSaturateds_iff`, `Topology.WithUpperSet.wellFoundedGT_tfae`, `Topology.WithUpperSet.isDSpace_iff_wellFoundedGT`, `Topology.WithUpperSet.isWellFilteredSpace_iff_wellFoundedGT`, `Topology.WithUpperSet.quasiSober_iff_wellFoundedGT`.
- `TopologicalSpace.nontrivial_smythPower_real`, `TopologicalSpace.quasiSober_smythPower_real`, `TopologicalSpace.isDSpace_smythPower_cocountableSetNat`, `TopologicalSpace.not_quasiSober_smythPower_cocountableSetNat`, `TopologicalSpace.not_isDSpace_smythPower_cofinite_nat`, `TopologicalSpace.quasiSober_withUpper_set_nat`, `TopologicalSpace.not_quasiSober_withUpper_nat`, `TopologicalSpace.isWellFilteredSpace_withScott_set_nat`, `TopologicalSpace.not_isDSpace_withUpperSet_nat`, `TopologicalSpace.quasiSober_withUpperSet_orderDual_nat`.

**Literature-linked results**

- *theorem, exact match* — The Smyth power space PS(X) on nonempty compact saturated subsets with upper Vietoris topology, principal upper embedding, equivalence of well-filteredness of X with PS(X) being a d-space, the Heckmann–Keimel–Schalk sobriety theorem, and upper/Alexandrov poset topologies. (64 declarations; Heckmann & Keimel 2013; Xi & Lawson 2017; Smyth 1983)

**Sources**: [Heckmann & Keimel 2013](https://doi.org/10.1016/j.entcs.2013.09.015), *Quasicontinuous Domains and the Smyth Powerdomain*; [Xi & Lawson 2017](https://doi.org/10.1016/j.topol.2017.06.002), *On well-filtered spaces and ordered sets*; [Smyth 1983](https://zbmath.org/?q=an%3A0533.68018), *Power domains and predicate transformers: A topological view*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Gierz, Hofmann, Keimel et al. 2003](https://doi.org/10.1017/cbo9780511542725), *Continuous lattices and domains*


### Standard Sobrification of Topological Spaces

`PaperLib.Topology.DomainTopology.Sobrification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/DomainTopology/Sobrification.lean) · 69 public theorems · 15 definitions · 658 lines

Develops the standard sobrification $X^{\mathrm{s}}$ (`TopologicalSpace.Sobrification X`) of an arbitrary topological space $X$ under standard Lean axioms, equipping the irreducible closed subsets of $X$ with the hull-kernel ($\diamond$) topology, establishing its frame isomorphism of opens $𝒪(X) \simeq 𝒪(X^{\mathrm{s}})$ and homeomorphism $X^{\mathrm{s}} \simeq \mathrm{pt}(𝒪(X))$ with the localic spectrum `Locale.PT (Opens X)`, proving sobriety (`T0Space` and `QuasiSober`) and functoriality on `TopCat`, and providing concrete separating witnesses on the two-point indiscrete space and Sierpiński space `Prop`.

**Main declarations**

- `TopologicalSpace.Sobrification`, `TopologicalSpace.Sobrification.orderIsoIrreducibleCloseds`: the standard sobrification $X^{\mathrm{s}}$ and its inclusion order isomorphism.
- `TopologicalSpace.Sobrification.diamond`, `TopologicalSpace.Sobrification.instTopologicalSpace`, `TopologicalSpace.Sobrification.diamondOpens`, `TopologicalSpace.Sobrification.diamondFrameHom`, `TopologicalSpace.Sobrification.diamondOrderIso`: hull-kernel ($\diamond$) opens, topology, and frame/order isomorphism `Opens X ≃o Opens (Sobrification X)`.
- `TopologicalSpace.Sobrification.unit`, `TopologicalSpace.Sobrification.map`: spatial unit map `C(X, Sobrification X)` and covariant functorial action on continuous maps.
- `TopologicalSpace.Sobrification.toPTOpens`, `TopologicalSpace.Sobrification.ofPTOpens`, `TopologicalSpace.Sobrification.homeomorphPTOpens`, `TopologicalSpace.Sobrification.instT0Space`, `TopologicalSpace.Sobrification.instQuasiSober`, `TopologicalSpace.Sobrification.bijective_unit_iff`, `TopologicalSpace.Sobrification.isHomeomorph_unit_iff`, `TopologicalSpace.Sobrification.homeomorphOfSober`, `TopologicalSpace.Sobrification.eq_singleton_of_t1_quasiSober`: localic spectrum homeomorphism, unconditional sobriety, and characterizations of sober and sober-$T_1$ spaces.
- `TopCat.sobrification`, `TopCat.sobrificationUnit`, `TopCat.sobrificationIsoPtOpens`: endofunctor, unit natural transformation, and natural isomorphism `TopCat.sobrification ≅ topToLocale ⋙ pt`.
- `TopologicalSpace.Sobrification.instSubsingletonTrivialBool`, `TopologicalSpace.Sobrification.instUniqueTrivialBool`, `TopologicalSpace.Sobrification.not_nonempty_homeomorph_trivial_bool`, `TopologicalSpace.Sobrification.isHomeomorph_unit_prop`, `TopologicalSpace.Sobrification.instNontrivialProp`: concrete separating witnesses on `TopCat.trivial.obj Bool` and `Prop`.

**Literature-linked results**

- *theorem, close match* — Standard sobrification Xs constructed from irreducible closed subsets with the hull-kernel diamond topology, frame isomorphism Opens X ≃o Opens Xs, homeomorphism with the localic spectrum Locale.PT (Opens X), and functoriality on TopCat. (69 declarations; Hofmann & Mislove 1981; Xu 2021)

**Sources**: [Hofmann & Mislove 1981](https://doi.org/10.1007/bfb0089908), *Local compactness and continuous lattices*; [Xu 2021](https://doi.org/10.1016/j.topol.2020.107548), *On H-sober spaces and H-sobrifications of T0 spaces*; Johnstone 1982, *Stone spaces*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*


### Stably Compact Spaces, $k_1$-Hausdorff Separation, and Co-Sobriety

`PaperLib.Topology.DomainTopology.StablyCompact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/DomainTopology/StablyCompact.lean) · 13 public theorems · 2 definitions · 377 lines

This module defines stably compact spaces (`TopologicalSpace.IsStablyCompactSpace`: compact, locally compact, coherent, and sober $T_0$-spaces) and $k_1$-Hausdorff spaces (`TopologicalSpace.IsK1HausdorffSpace`: spaces in which every compact subspace is Hausdorff), together with:

- weak Hausdorffness (`WeaklyHausdorffSpace`) of locally compact coherent sober spaces;
- co-sobriety (`CoSoberSpace`) of every locally compact coherent $T_0$-space (Zhao–He–Wang, Proposition 4.7) and hence of every stably compact space;
- the separation hierarchy $T_2 \Longrightarrow k_1\text{-}T_2 \Longrightarrow \mathrm{KC} \Longrightarrow T_1$ (Clontz–Williams); and
- nontrivial positive and negative benchmark witnesses on `Set.Icc (0 : ℝ) 1`, `ℝ`, `CocountableSetNat`, and `CofiniteTopology ℕ`.

**Main declarations**

- `TopologicalSpace.IsStablyCompactSpace`, `TopologicalSpace.isStablyCompactSpace_iff`, `TopologicalSpace.IsStablyCompactSpace.of_compactSpace_t2Space`, `Homeomorph.isStablyCompactSpace`, `Homeomorph.isStablyCompactSpace_iff`: stably compact spaces and invariance under homeomorphism.
- `TopologicalSpace.WeaklyHausdorffSpace.of_locallyCompact_coherent_sober`, `TopologicalSpace.IsStablyCompactSpace.instWeaklyHausdorffSpace`: weak Hausdorff separation for locally compact coherent sober spaces.
- `TopologicalSpace.CoSoberSpace.of_locallyCompactSpace_isCoherentSpace`, `TopologicalSpace.IsStablyCompactSpace.instCoSoberSpace`: co-sobriety of locally compact coherent $T_0$-spaces and stably compact spaces.
- `TopologicalSpace.IsK1HausdorffSpace`, `TopologicalSpace.isK1HausdorffSpace_iff`, `TopologicalSpace.IsK1HausdorffSpace.of_t2Space`, `TopologicalSpace.IsK1HausdorffSpace.kcSpace`, `Homeomorph.isK1HausdorffSpace`, `Homeomorph.isK1HausdorffSpace_iff`: $k_1$-Hausdorff separation and its implications.
- `TopologicalSpace.isStablyCompactSpace_unit_interval`, `TopologicalSpace.not_isStablyCompactSpace_real`, `TopologicalSpace.isK1HausdorffSpace_cocountableSetNat`, `TopologicalSpace.not_isK1HausdorffSpace_cofinite_nat`: nontrivial separating witnesses.

**Literature-linked results**

- *theorem, exact match* — Stably compact spaces (compact, locally compact, coherent, sober T0 spaces), weak Hausdorffness and co-sobriety of locally compact coherent spaces, and k1-Hausdorff spaces in the hierarchy T2 ⇒ k1-T2 ⇒ KC ⇒ T1. (13 declarations; Jung 2004; Lawson 2010; Escardó, Lawson & Simpson 2004)

**Sources**: [Jung 2004](https://doi.org/10.1016/j.entcs.2004.10.001), *Stably Compact Spaces and the Probabilistic Powerspace construction*; [Lawson 2010](https://doi.org/10.1017/s0960129510000319), *Stably compact spaces*; [Escardó, Lawson & Simpson 2004](https://doi.org/10.1016/j.topol.2004.02.011), *Comparing Cartesian closed categories of (core) compactly generated spaces*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Gierz, Hofmann, Keimel et al. 2003](https://doi.org/10.1017/cbo9780511542725), *Continuous lattices and domains*


### Strong $d$-Spaces, Property R, and Scott-Topology Criteria

`PaperLib.Topology.DomainTopology.StrongDSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/DomainTopology/StrongDSpace.lean) · 42 public theorems · 4 definitions · 835 lines

This module develops strong $d$-spaces (`TopologicalSpace.IsStrongDSpace`), Property R (`TopologicalSpace.HasPropertyR`), compact coherence (`TopologicalSpace.IsCompactCoherent`), Lawson upper semicompactness (`Topology.IsLawson.IsUpperSemicompact`), the implication hierarchy relating well-filtered spaces, Property R spaces, strong $d$-spaces, and $d$-spaces, the Lawson--Xu criteria for Property R and strong $d$-spaces in the Scott topology, and explicit separating examples.

**Main declarations**

- `TopologicalSpace.IsStrongDSpace`, `TopologicalSpace.isStrongDSpace_iff`, `TopologicalSpace.IsDirectedSet.exists_nhdsKer_inter_subset`, `TopologicalSpace.IsStrongDSpace.isDSpace`: strong $d$-spaces, their unfolding equivalence, and the implication from strong $d$-spaces to $d$-spaces.
- `TopologicalSpace.HasPropertyR`, `TopologicalSpace.hasPropertyR_iff`, `TopologicalSpace.HasPropertyR.exists_finset_nhdsKer_subset`, `TopologicalSpace.HasPropertyR.isStrongDSpace`: Property R, its unfolding equivalence, and the implication from Property R to strong $d$-spaces.
- `TopologicalSpace.IsCompactCoherent`, `TopologicalSpace.isCompactCoherent_iff`, `TopologicalSpace.IsCompactCoherent.isCompactSaturated_inter`, `TopologicalSpace.IsCompactCoherent.isCompactSaturated_biInter_finset`, `TopologicalSpace.IsWellFilteredSpace.hasPropertyR`, `TopologicalSpace.IsDSpace.hasPropertyR_of_finite_inter`: compact coherence, the well-filtered and compact-coherent sufficiency criterion for Property R, and the ultrafilter finite-intersection sufficiency criterion for Property R on $d$-spaces.
- `TopologicalSpace.HasPropertyR.of_finite`, `TopologicalSpace.HasPropertyR.of_t1Space`, `TopologicalSpace.IsStrongDSpace.of_t1Space`, `TopologicalSpace.IsCompactCoherent.of_t2Space`: general criteria on finite, $T_1$, and Hausdorff spaces, together with homeomorphism invariance lemmas in `Homeomorph`.
- `Topology.IsScott.specializes_iff_le`, `Topology.IsScott.nhdsKer_singleton`, `Topology.IsScott.isDSpace_of_isDirectedComplete`, `Topology.IsLawson.IsUpperSemicompact`, `Topology.IsLawson.isUpperSemicompact_iff`, `Topology.IsLawson.isUpperSemicompact_withLawson_iff`, `Topology.IsLawson.isUpperSemicompact_of_completeLattice`, `Topology.IsScott.hasPropertyR_of_isUpperSemicompact`, `Topology.IsScott.hasPropertyR`, `Topology.IsScott.isStrongDSpace_of_isUpperSemicompact`, `Topology.IsScott.isStrongDSpace`, `Topology.IsScott.hasPropertyR_of_completeLattice`, `Topology.IsScott.isStrongDSpace_of_completeLattice`, `Topology.IsScott.isStrongDSpace_iff_dirSupClosed`: Scott-topology specialization and directed-completeness $d$-space criterion, Lawson upper semicompactness and upper semicompactness sufficiency criteria for Property R and strong $d$-spaces, and the order-theoretic characterization of Scott strong $d$-spaces via directed-supremum closure of lower closures of upper traces.
- `TopologicalSpace.hasPropertyR_prop`, `TopologicalSpace.isStrongDSpace_prop`, `TopologicalSpace.hasPropertyR_real`, `TopologicalSpace.isStrongDSpace_real`, `TopologicalSpace.hasPropertyR_cofinite_nat`, `TopologicalSpace.isStrongDSpace_cofinite_nat`, `TopologicalSpace.hasPropertyR_withScott_set_nat`, `TopologicalSpace.isStrongDSpace_withScott_set_nat`, `TopologicalSpace.not_isStrongDSpace_withScott_nat`, `TopologicalSpace.not_hasPropertyR_withScott_nat`: positive and negative separating examples.

**Literature-linked results**

- *theorem, exact match* — Strong d-spaces, Property R, compact coherence, Lawson upper semicompactness, the implication hierarchy WellFiltered ⇒ Property R ⇒ StrongDSpace ⇒ DSpace, and Scott-topology criteria. (42 declarations; Xu 2025; Xi & Lawson 2017)

**Sources**: [Xu 2025](https://doi.org/10.1016/j.topol.2025.109654), *Strongly well-filtered spaces and strong d-spaces*; [Xi & Lawson 2017](https://doi.org/10.1016/j.topol.2017.06.002), *On well-filtered spaces and ordered sets*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Gierz, Hofmann, Keimel et al. 2003](https://doi.org/10.1017/cbo9780511542725), *Continuous lattices and domains*


### Lower Semicontinuous Functions, Continuation Functor, and Subcontinuation Functors

`PaperLib.Topology.DomainTopology.Subcontinuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/DomainTopology/Subcontinuation.lean) · 65 public theorems · 11 definitions · 981 lines

This module develops lower semicontinuous $[0, \infty]$-valued functions on an arbitrary topological space $X$ (`TopologicalSpace.LowerSemicontinuous X`), their pointwise complete lattice and $\mathbb{R}_{\ge 0}$-cone structure, the Scott topology on `LowerSemicontinuous X`, the continuation monad / endofunctor $K$ on `TopCat.{u}` (`TopologicalSpace.ContinuationFunctional X` and `TopCat.continuationFunctor`), subcontinuation endofunctors (`TopCat.IsSubcontinuationFunctor`), and non-degenerate positive and negative witnesses on `Bool`.

**Main declarations**

- `TopologicalSpace.LowerSemicontinuous`: continuous maps $X \to \mathrm{WithScott}\,[0, \infty]$, with `DFunLike`, pointwise `PartialOrder`, `OrderBot`, `CompleteLattice`, `AddCommMonoid`, `Module NNReal`, threshold constructor `LowerSemicontinuous.ofForallIsOpenIoi`, constant `LowerSemicontinuous.one`, open-set indicator `LowerSemicontinuous.indicator`, precomposition `LowerSemicontinuous.comap`, and the canonical Scott topology (`Topology.IsScott` and `T0Space`).
- `TopologicalSpace.ContinuationFunctional`: Scott-continuous functionals $\mathcal{L}(X) \to [0, \infty]$, with `DFunLike`, pointwise `PartialOrder` and `CompleteLattice`, weak subbasic topology (`ContinuationFunctional.subbasic`, `ContinuationFunctional.specializes_iff_le`, `ContinuationFunctional.instT0Space`), Dirac evaluation (`ContinuationFunctional.eval`), and pushforward (`ContinuationFunctional.map`).
- `TopCat.continuationFunctor`, `TopCat.IsSubcontinuationFunctor`, `TopCat.isSubcontinuationFunctor_continuationFunctor`: the continuation endofunctor $K$ on `TopCat.{u}` and the subcontinuation functor predicate.
- `TopologicalSpace.LowerSemicontinuous.nontrivial_bool`, `TopologicalSpace.ContinuationFunctional.nontrivial_bool`, `TopologicalSpace.ContinuationFunctional.not_scottContinuous_antitone_bool`: non-degenerate positive and negative witnesses on `Bool`.

**Literature-linked results**

- *theorem, exact match* — Cone and complete lattice of lower semicontinuous [0, ∞]-valued functions with the Scott topology, Scott-continuous continuation functionals with weak threshold topology, the continuation endofunctor K on TopCat, and subcontinuation functors. (65 declarations; Goubault-Larrecq 2007)

**Sources**: [Goubault-Larrecq 2007](https://doi.org/10.1007/978-3-540-74915-8_40), *Continuous previsions*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Gierz, Hofmann, Keimel et al. 2003](https://doi.org/10.1017/cbo9780511542725), *Continuous lattices and domains*


### Upper and Lower Vietoris Topologies on Subset Families

`PaperLib.Topology.DomainTopology.UpperVietoris` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/DomainTopology/UpperVietoris.lean) · 67 public theorems · 6 definitions · 808 lines

This module develops the upper Vietoris space `TopologicalSpace.UpperVietorisSpace 𝒢` ($P_S(\mathcal{G})$) and the lower Vietoris space `TopologicalSpace.LowerVietorisSpace 𝒢` ($P_H(\mathcal{G})$) on an arbitrary family $\mathcal{G} \subseteq \mathcal{P}(X)$ of subsets of a topological space $X$, together with their topological bases, specialization preorders, $T_0$ separation criteria, compactness of unions of compact upper-Vietoris families, canonical principal upper- and lower-set embeddings, and nontrivial positive and negative separation witnesses.

**Main declarations**

- `TopologicalSpace.UpperVietorisSpace`, `TopologicalSpace.UpperVietorisSpace.upperBox`, `TopologicalSpace.UpperVietorisSpace.instTopologicalSpace`, `TopologicalSpace.UpperVietorisSpace.isTopologicalBasis_upperBox`, `TopologicalSpace.UpperVietorisSpace.isOpen_upperBox`, `TopologicalSpace.UpperVietorisSpace.isOpen_iff_exists_sUnion_upperBox`, `TopologicalSpace.UpperVietorisSpace.mem_nhds_iff_exists_upperBox`: upper Vietoris space $P_S(\mathcal{G})$ generated by the basis $\{\Box U \mid U \text{ open}\}$.
- `TopologicalSpace.UpperVietorisSpace.specializes_iff_subset_nhdsKer`, `TopologicalSpace.UpperVietorisSpace.specializes_iff_subset`, `TopologicalSpace.UpperVietorisSpace.specialization_le_iff_subset`, `TopologicalSpace.UpperVietorisSpace.t0Space_of_forall_stableUnderGeneralization`, `TopologicalSpace.UpperVietorisSpace.biUnion_carrier_subset_iff`, `TopologicalSpace.UpperVietorisSpace.stableUnderGeneralization_biUnion_carrier`, `TopologicalSpace.UpperVietorisSpace.isCompact_biUnion_of_isCompact`: specialization order characterizations (reverse inclusion for saturated families), $T_0$ separation, and union characterizations (box inclusion, saturation, and compactness of unions).
- `TopologicalSpace.UpperVietorisSpace.principalUpper`, `TopologicalSpace.UpperVietorisSpace.continuous_principalUpper`, `TopologicalSpace.UpperVietorisSpace.isInducing_principalUpper`, `TopologicalSpace.UpperVietorisSpace.isEmbedding_principalUpper`, `TopologicalSpace.UpperVietorisSpace.isEmbedding_principalUpper_iff`, `TopologicalSpace.UpperVietorisSpace.principalUpper_mem_of_mem_carrier`: the canonical principal upper-set map $x \mapsto \mathrm{nhdsKer}\{x\}$ into `UpperVietorisSpace 𝒢`.
- `TopologicalSpace.LowerVietorisSpace`, `TopologicalSpace.LowerVietorisSpace.lowerDiamond`, `TopologicalSpace.LowerVietorisSpace.instTopologicalSpace`, `TopologicalSpace.LowerVietorisSpace.isOpen_lowerDiamond`, `TopologicalSpace.LowerVietorisSpace.lowerDiamond_inter_of_isPreirreducible`, `TopologicalSpace.LowerVietorisSpace.lowerDiamond_inter`, `TopologicalSpace.LowerVietorisSpace.isOpen_iff_exists_isOpen_lowerDiamond`, `TopologicalSpace.LowerVietorisSpace.specializes_iff_subset_closure`, `TopologicalSpace.LowerVietorisSpace.specializes_iff_subset`, `TopologicalSpace.LowerVietorisSpace.specialization_le_iff_subset`, `TopologicalSpace.LowerVietorisSpace.t0Space_of_forall_isClosed`, `TopologicalSpace.LowerVietorisSpace.principalLower`, `TopologicalSpace.LowerVietorisSpace.isEmbedding_principalLower_iff`: lower Vietoris space $P_H(\mathcal{G})$, topology collapse for irreducible families, specialization order (direct inclusion for closed families), $T_0$ separation, and principal lower-set embedding.
- `TopologicalSpace.nontrivial_upperVietorisSpace_nonempty_bool`, `TopologicalSpace.t0Space_upperVietorisSpace_nonempty_bool`, `TopologicalSpace.not_t1Space_upperVietorisSpace_nonempty_bool`, `TopologicalSpace.nontrivial_lowerVietorisSpace_nonempty_closed_bool`, `TopologicalSpace.t0Space_lowerVietorisSpace_nonempty_closed_bool`, `TopologicalSpace.not_t1Space_lowerVietorisSpace_nonempty_closed_bool`, `TopologicalSpace.lowerDiamond_inter_ne_of_not_irreducible_bool`, `TopologicalSpace.nontrivial_lowerVietorisSpace_irreducible_bool`, `TopologicalSpace.not_t0Space_upperVietorisSpace_indiscrete_bool`, `TopologicalSpace.not_t0Space_lowerVietorisSpace_indiscrete_bool`, `TopologicalSpace.not_isEmbedding_principalUpper_indiscrete_bool`: nontrivial positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Upper Vietoris (box) and lower Vietoris (diamond) hyperspace topologies on arbitrary subset families of a topological space, specialization preorders, T0 criteria, union compactness, and principal upper/lower embeddings. (67 declarations; Michael 1951; Heckmann & Keimel 2013)

**Sources**: [Michael 1951](https://doi.org/10.1090/s0002-9947-1951-0042109-4), *Topologies on spaces of subsets*; [Heckmann & Keimel 2013](https://doi.org/10.1016/j.entcs.2013.09.015), *Quasicontinuous Domains and the Smyth Powerdomain*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A compendium of continuous lattices*


### Weakly Hausdorff Spaces, Coherent Spaces, and Strongly Well-Filtered Spaces

`PaperLib.Topology.DomainTopology.WeaklyHausdorff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/DomainTopology/WeaklyHausdorff.lean) · 24 public theorems · 3 definitions · 622 lines

This module develops Keimel–Lawson weakly Hausdorff topological spaces (`TopologicalSpace.WeaklyHausdorffSpace`), coherent topological spaces (`TopologicalSpace.IsCoherentSpace`), and Xu's strongly well-filtered spaces (`TopologicalSpace.IsStronglyWellFilteredSpace`), together with their basic permanence properties, the preservation of well-filteredness under the Smyth powerspace functor `UpperVietorisSpace (nonemptyCompactSaturateds X)`, and nontrivial separating witnesses.

**Main declarations**

- `TopologicalSpace.IsCoherentSpace`, `TopologicalSpace.isCoherentSpace_def`, `TopologicalSpace.isCoherentSpace_iff`, `TopologicalSpace.IsCompactSaturated.inter`, `TopologicalSpace.IsCoherentSpace.of_t2Space`, `TopologicalSpace.IsCoherentSpace.homeomorph`, `TopologicalSpace.isCoherentSpace_congr`: coherent spaces in which binary intersections of compact saturated sets remain compact saturated.
- `TopologicalSpace.WeaklyHausdorffSpace`, `TopologicalSpace.weaklyHausdorffSpace_def`, `TopologicalSpace.weaklyHausdorffSpace_iff`, `TopologicalSpace.WeaklyHausdorffSpace.of_t2Space`, `TopologicalSpace.t2Space_iff_t1Space_and_weaklyHausdorffSpace`, `TopologicalSpace.WeaklyHausdorffSpace.of_alexandrovDiscrete`, `TopologicalSpace.WeaklyHausdorffSpace.sum`, `TopologicalSpace.WeaklyHausdorffSpace.homeomorph`, `TopologicalSpace.weaklyHausdorffSpace_congr`: Keimel–Lawson weakly Hausdorff spaces and their characterization via $T_1$ separation, Alexandrov-discrete spaces, and finite topological sums.
- `TopologicalSpace.IsStronglyWellFilteredSpace`, `TopologicalSpace.isStronglyWellFilteredSpace_def`, `TopologicalSpace.isStronglyWellFilteredSpace_iff`, `TopologicalSpace.IsStronglyWellFilteredSpace.isWellFilteredSpace`, `TopologicalSpace.IsStronglyWellFilteredSpace.of_isCoherentSpace_of_isWellFilteredSpace`, `TopologicalSpace.IsWellFilteredSpace.sInter_isCompactSaturated`, `TopologicalSpace.IsWellFilteredSpace.upperVietoris_nonemptyCompactSaturateds`: strongly well-filtered spaces, their equivalence with well-filteredness in the coherent case, and preservation of well-filteredness by the Smyth powerspace construction.
- `TopologicalSpace.weaklyHausdorffSpace_real`, `TopologicalSpace.isCoherentSpace_real`, `TopologicalSpace.isStronglyWellFilteredSpace_real`, `TopologicalSpace.not_weaklyHausdorffSpace_cofinite_nat`: nontrivial positive and negative separating witnesses.

**Literature-linked results**

- *theorem, exact match* — Xu's strongly well-filtered spaces, derivation from coherence plus well-filteredness, and preservation of well-filteredness under the upper Vietoris powerspace on nonempty compact saturated sets. (7 declarations; Xu 2025; Heckmann & Keimel 2013)
- *theorem, close match* — Coherent spaces (binary intersections of compact saturated sets remain compact) and Keimel–Lawson weakly Hausdorff spaces, with characterization T2 ↔ T1 ∧ WeaklyHausdorff. (17 declarations; Lawson 2010; Keimel & Lawson 2009)

**Sources**: [Xu 2025](https://doi.org/10.1016/j.topol.2025.109654), *Strongly well-filtered spaces and strong d-spaces*; [Heckmann & Keimel 2013](https://doi.org/10.1016/j.entcs.2013.09.015), *Quasicontinuous Domains and the Smyth Powerdomain*; [Lawson 2010](https://doi.org/10.1017/s0960129510000319), *Stably compact spaces*; [Keimel & Lawson 2009](https://doi.org/10.1016/j.apal.2008.06.019), *D-completions and the d-topology*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Gierz, Hofmann, Keimel et al. 2003](https://doi.org/10.1017/cbo9780511542725), *Continuous lattices and domains*


### Well-Filterifications, $\omega$-Well-Filterifications, and Smyth Power Spaces

`PaperLib.Topology.DomainTopology.WellFilterification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/DomainTopology/WellFilterification.lean) · 6 public theorems · 1 definitions · 424 lines

This module establishes well-filteredness and $d$-space properties of the standard $H$-completions for `SubsetSelection.kf`, `SubsetSelection.kfOmega`, and `SubsetSelection.directed`, proves Escardó's filtered-intersection and locally compact sober generation lemmas, and constructs Smyth power spaces (`TopologicalSpace.SmythPowerSpace`) with their $T_0$, local compactness, and well-filteredness instances.

**Main declarations**

- `TopologicalSpace.isWellFilteredSpace_completion_kf`, `TopologicalSpace.isOmegaWellFilteredSpace_completion_kfOmega`, `TopologicalSpace.isDSpace_completion_directed`: the standard $\mathcal{KF}$-completion, $\mathcal{KF}_\omega$-completion, and $\mathcal{D}$-completion of any $T_0$ space are well-filtered, $\omega$-well-filtered, and a monotone convergence space ($d$-space), respectively.
- `TopologicalSpace.nhdsKer_eq_sInter_interior_isCompactSaturated`, `TopologicalSpace.sInter_nhdsKer_image_of_isWellFilteredSpace`, `TopologicalSpace.isOpen_coreCompactlyGenerated_iff_locallyCompactSober`: Escardó's Lemmas 8.1 and 8.2 on filtered intersections of compact saturated images and generation by locally compact sober spaces in $T_0$ well-filtered spaces.
- `TopologicalSpace.SmythPowerSpace`, `TopologicalSpace.instT0SpaceSmythPowerSpace`, `TopologicalSpace.instLocallyCompactSpaceSmythPowerSpace`, `TopologicalSpace.instIsWellFilteredSpaceSmythPowerSpace`: the Smyth power space $P_S(X)$ of nonempty compact saturated subsets with the upper Vietoris topology, its $T_0$ separation, local compactness (Schalk), and preservation of well-filteredness (Xu--Xi--Zhao).

**Literature-linked results**

- *theorem, exact match* — Well-filterification, ω-well-filterification, and d-completion via standard H-completions for KF, KFω, and D, Escardó's compact-saturated interior intersection lemmas, and the Smyth power space carrier. (6 declarations; Xu 2021; Xu, Shen, Xi & Zhao 2020; Escardó 2001)

**Sources**: [Xu 2021](https://doi.org/10.1016/j.topol.2020.107548), *On H-sober spaces and H-sobrifications of T0 spaces*; [Xu, Shen, Xi & Zhao 2020](https://doi.org/10.1016/j.topol.2020.107323), *On T0 spaces determined by well-filtered spaces*; [Escardó 2001](https://doi.org/10.1016/s0022-4049(99)00172-3), *The regular-locally compact coreflection of a stably locally compact locale*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Gierz, Hofmann, Keimel et al. 2003](https://doi.org/10.1017/cbo9780511542725), *Continuous lattices and domains*


