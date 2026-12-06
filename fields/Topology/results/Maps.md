# Maps

Area `PaperLib.Topology.Maps` of DeepMind's PaperLib: 13 modules, 417 public theorems, 33 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Biquotient` | 69 | Hereditarily Quotient Maps, Bi-Quotient Maps, and Michael's Product Theorem |
| `ClosedCover` | 18 | Continuity from Closed Covers and Piecewise Gluing |
| `ClosedGraph` | 20 | Graphs Over Subsets, the Graph Homeomorphism, and Closed-Graph Continuity |
| `Condensation` | 51 | Topological Condensations, Somewhere Homeomorphic Spaces, and Parhomenko's Theorem |
| `DayKelly` | 41 | Day--Kelly Universal Quotient Maps, Subspace Collapses, and the Canonical Basis on `TopCat` |
| `DenseIdentity` | 8 | Local and Relative Identity Principles on Dense Subsets |
| `LocalAtTarget` | 38 | Target and Source Locality for Quotient, Closed, and Proper Maps |
| `LocalInvariantCore` | 13 | Invariant Open Neighbourhoods for Finite Local Multiplicative Families |
| `OpenQuotient` | 56 | Closed Quotient Maps, Saturated Sets, and Local-Section Quotients |
| `Proper` | 31 | Proper Maps: Products, Fiber Products, Separation Transfer, and Coercivity |
| `ProperFiber` | 47 | Fiberwise Proper Sets, Upper Hemicontinuity, and Fine Approximation |
| `PuncturedNhds` | 11 | Punctured Neighbourhood Convergence under Relative or Local Injectivity |
| `RelativeExtension` | 14 | Subtype Extensions and Relative Continuous Extensions |

### Hereditarily Quotient Maps, Bi-Quotient Maps, and Michael's Product Theorem

`PaperLib.Topology.Maps.Biquotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Maps/Biquotient.lean) · 69 public theorems · 2 definitions · 882 lines

This module develops hereditarily quotient (pseudo-open) maps and Michael's bi-quotient maps between topological spaces:

1. **Hierarchy and basic permanence (`IsHereditarilyQuotientMap`, `IsBiquotientMap`)**: open maps, closed maps, open quotient maps, surjective proper maps, coordinate projections, homeomorphisms, composition, right-factor cancellation, and concrete `[Nontrivial]` witnesses on `ℝ`.
2. **Closure, `Set.kernImage`, and Arhangel'skii's restriction theorem**: characterizations of hereditarily quotient maps via `closure (Set.kernImage f F) ⊆ f '' F`, via `closure B ⊆ f '' closure (f ⁻¹' B)` (from which surjectivity follows automatically), and via universal quotientness of preimage restrictions `S.restrictPreimage f` over all subsets `S : Set Y`, together with target locality over open covers (`TopologicalSpace.IsOpenCover`).
3. **Ultrafilter adherence characterization**: characterization of the fiberwise finite-image neighborhood covering property and of `IsBiquotientMap` via ultrafilter lifting along converging ultrafilters on the target, with application to surjective proper maps (`IsProperMap.isBiquotientMap`).
4. **Michael's binary and arbitrary product theorems and factor converses**: stability of `IsBiquotientMap` (and hence `Topology.IsQuotientMap`) under `Prod.map` and `Pi.map`, converses extracting factor bi-quotientness when complementary source factors are nonempty, products of surjections onto discrete spaces, and the Hausdorff quotient diagonal criterion `IsBiquotientMap.t2Space_iff`.

**Main declarations**

- `IsHereditarilyQuotientMap`, `isHereditarilyQuotientMap_iff`: hereditarily quotient (pseudo-open) maps.
- `IsBiquotientMap`, `isBiquotientMap_iff`: Michael's bi-quotient maps.
- `isHereditarilyQuotientMap_iff_closure_kernImage_subset_image`, `isHereditarilyQuotientMap_iff_closure_subset_image_closure_preimage`, `IsHereditarilyQuotientMap.image_closure_preimage`: closure and `Set.kernImage` characterizations of hereditarily quotient maps.
- `IsHereditarilyQuotientMap.restrictPreimage`, `IsBiquotientMap.restrictPreimage`, `isHereditarilyQuotientMap_iff_forall_isQuotientMap_restrictPreimage`: stability under arbitrary preimage restrictions and Arhangel'skii's universal restriction characterization.
- `TopologicalSpace.IsOpenCover.isHereditarilyQuotientMap_iff_restrictPreimage`, `TopologicalSpace.IsOpenCover.isBiquotientMap_iff_restrictPreimage`: target locality over open covers.
- `exists_finset_image_mem_nhds_iff_ultrafilter`, `isBiquotientMap_iff_ultrafilter`, `IsProperMap.isBiquotientMap`: ultrafilter adherence characterization and bi-quotientness of surjective proper maps.
- `IsBiquotientMap.prodMap`, `IsBiquotientMap.of_prodMap_left`, `IsBiquotientMap.of_prodMap_right`, `isBiquotientMap_prodMap_iff`, `IsBiquotientMap.piMap`, `IsBiquotientMap.of_piMap`, `isBiquotientMap_piMap_iff`: Michael's binary and indexed product theorems and factor converses.
- `IsBiquotientMap.t2Space_iff`: Hausdorff quotient criterion via closedness of the kernel pair.

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Michael 1968](https://doi.org/10.5802/aif.301), *Bi-quotient maps and cartesian products of quotient maps*


### Continuity from Closed Covers and Piecewise Gluing

`PaperLib.Topology.Maps.ClosedCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Maps/ClosedCover.lean) · 18 public theorems · 0 definitions · 281 lines

When a subset `s` of a topological space `X` is closed, a map `f : X → Y` is continuous within `s` at `x` unconditionally whenever `x ∈ s` implies continuity within `s` at `x`, because points outside `s` lie outside `closure s` and therefore have trivial trace neighbourhood filter. Combining this principle with finite and locally finite supremum decompositions of `nhdsWithin` yields pointwise and set-level gluing theorems for closed covers, extending `TauCeti.continuousAt_of_isClosed_of_union_eq_univ`, together with piecewise gluing of maps agreeing on the intersection of two closed subsets.

**Main results**

- `PaperLib.IsClosed.continuousWithinAt_of_imp`, `PaperLib.IsClosed.continuousWithinAt_iff`: for closed `s`, continuity within `s` at `x` reduces to the conditional statement assuming `x ∈ s`.
- `PaperLib.continuousAt_of_isClosed_of_union_mem_nhds`: continuity at `x` from conditional continuity within two closed sets whose union is a neighbourhood of `x` (extending `TauCeti.continuousAt_of_isClosed_of_union_eq_univ`).
- `PaperLib.continuousWithinAt_biUnion_iff_of_isClosed`, `PaperLib.continuousWithinAt_iUnion_iff_of_isClosed`, `PaperLib.continuousAt_of_finite_isClosed_of_biUnion_mem_nhds`: pointwise continuity within and at finite unions of closed sets.
- `PaperLib.ContinuousOn.biUnion_of_isClosed`, `PaperLib.continuousOn_biUnion_iff_of_isClosed`, `PaperLib.Finset.continuousOn_biUnion_iff_of_isClosed`: relative continuity on finite unions of closed sets.
- `PaperLib.LocallyFinite.continuousWithinAt_iUnion_iff_of_isClosed`, `PaperLib.LocallyFinite.continuousAt_of_isClosed_of_iUnion_mem_nhds`, `PaperLib.LocallyFinite.continuousAt_of_isClosed_of_iUnion_eq_univ`, `PaperLib.LocallyFinite.continuousOn_iUnion_iff_of_isClosed`: pointwise and relative continuity across locally finite families of closed sets.
- `PaperLib.continuousOn_union_of_isClosed_of_eqOn`, `PaperLib.ContinuousOn.piecewise_of_isClosed`, `PaperLib.continuous_piecewise_of_isClosed_of_union_eq_univ`: gluing two relatively continuous maps that agree on the intersection of closed sets.
- `PaperLib.exists_continuous_piecewise_real_Iic_Ici`, `PaperLib.exists_not_continuousAt_piecewise_real_Iio_Ici`: nontrivial positive and negative examples on `ℝ` demonstrating closed-cover piecewise gluing and sharpness of the closedness hypothesis.

**Literature-linked results**

- *theorem, exact match* — Finite and locally finite closed-cover pasting theorems for subspace continuity and piecewise-defined maps. (9 declarations; Engelking 1989; Munkres 2000; Bourbaki 1989)

**Sources**: Engelking 1989, *General Topology*; Munkres 2000, *Topology*; [Bourbaki 1989](https://doi.org/10.1007/978-3-642-61703-4), *General Topology*


### Graphs Over Subsets, the Graph Homeomorphism, and Closed-Graph Continuity

`PaperLib.Topology.Maps.ClosedGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Maps/ClosedGraph.lean) · 20 public theorems · 1 definitions · 296 lines

For a map `f : X → Y` between topological spaces and a subset `s : Set X`, the graph over `s` is `s.graphOn f = (fun x ↦ (x, f x)) '' s ⊆ X × Y`. This module relates `ContinuousOn f s` to continuity and topological embedding of `x ↦ (x, f x)` on the subtype `s`, constructs the choice-free graph homeomorphism `s ≃ₜ s.graphOn f`, establishes compactness and closedness of `s.graphOn f`, strengthens `TauCeti.continuousOn_of_isClosed_graphOn` to relative closedness in `s ×ˢ K` alongside an exact equivalence on closed domains with compact target bounds, and derives full graph-closure equalities from `ContinuousOn.closure_graphOn_inter`.

**Main definitions**

- `PaperLib.ContinuousOn.graphOnHomeomorph`: choice-free homeomorphism `s ≃ₜ s.graphOn f` with explicit first-projection inverse for a map continuous on `s`.

**Main results**

- `PaperLib.range_graphOn_mk`, `PaperLib.continuousOn_iff_continuous_graphOn_mk`, `PaperLib.ContinuousOn.isEmbedding_graphOn`, `PaperLib.continuousOn_iff_isEmbedding_graphOn`: range `s.graphOn f` and equivalence of `ContinuousOn f s` with continuity and topological embedding of the subtype graph map `fun x : s ↦ ((x : X), f x)`.
- `PaperLib.ContinuousOn.graphOnHomeomorph_def`, `PaperLib.ContinuousOn.graphOnHomeomorph_symm_def`, `PaperLib.ContinuousOn.coe_graphOnHomeomorph_apply`, `PaperLib.ContinuousOn.graphOnHomeomorph_apply_fst`, `PaperLib.ContinuousOn.graphOnHomeomorph_apply_snd`, `PaperLib.ContinuousOn.coe_graphOnHomeomorph_symm_apply`: evaluation API for the graph homeomorphism and its inverse.
- `PaperLib.ContinuousOn.isCompact_graphOn`, `PaperLib.ContinuousOn.closure_graphOn_inter_self`, `PaperLib.ContinuousOn.isClosed_graphOn`, `PaperLib.ContinuousOn.isClosed_graphOn_of_isCompact`: compactness, relative closedness in `s ×ˢ univ`, and ambient closedness of `s.graphOn f`.
- `PaperLib.continuousOn_of_closure_graphOn_inter_subset`, `PaperLib.continuousOn_iff_isClosed_graphOn_of_mapsTo_isCompact`: relative closed-graph continuity criterion in `s ×ˢ K` for compact `K` (strengthening `TauCeti.continuousOn_of_isClosed_graphOn`) and the closed-graph equivalence over closed sets.
- `PaperLib.ContinuousOn.closure_graphOn_eq`, `PaperLib.ContinuousOn.closure_graphOn_eq_of_closure`: ambient graph-closure recovery from relatively dense subsets when the target set is closed (extending `ContinuousOn.closure_graphOn_inter`).
- `PaperLib.isCompact_isClosed_closure_graphOn_sq_Ioo_real`, `PaperLib.exists_isClosed_graphOn_univ_not_continuousOn_real`: nontrivial positive and negative witnesses on `ℝ` illustrating graph-closure recovery and sharpness of the compact target bound.

**Literature-linked results**

- *theorem, exact match* — Homeomorphism between a domain subset s and the graph {(x, f x) : x ∈ s} of a map continuous on s. (1 declaration; Engelking 1989; Munkres 2000)
- *theorem, exact match* — Equivalence of ContinuousOn with graph embedding, closed-graph theorem for maps into compact subsets of Hausdorff spaces, and non-compact counterexample on ℝ. (6 declarations; Engelking 1989; Munkres 2000; Bourbaki 1989)

**Sources**: Engelking 1989, *General Topology*; Munkres 2000, *Topology*; [Bourbaki 1989](https://doi.org/10.1007/978-3-642-61703-4), *General Topology*


### Topological Condensations, Somewhere Homeomorphic Spaces, and Parhomenko's Theorem

`PaperLib.Topology.Maps.Condensation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Maps/Condensation.lean) · 51 public theorems · 7 definitions · 958 lines

This module develops the theory of topological condensations (continuous bijections), the preordering `CondensesOnto` of spaces by condensation, somewhere homeomorphic and nowhere separable spaces, Baire category obstructions for condensations of countable topological sums, Parhomenko's (1941) compact Hausdorff condensation theorem for locally compact Hausdorff spaces, and an explicit figure-eight condensation witness on $\mathbb{R}$:

1. **Condensations and `CondensesOnto`**: definitions `IsCondensation` and `CondensesOnto`, basic structural properties and homeomorphism transfer, compact-to-Hausdorff rigidity (`IsCondensation.isHomeomorph_of_compact_t2`, `IsCondensation.toHomeomorphOfCompactT2`), the coarser-topology characterization (`condensesOnto_iff_exists_coarser_homeomorph`), discrete and compact-Hausdorff specializations (`condensesOnto_iff_nonempty_equiv_of_discreteTopology`, `condensesOnto_iff_nonempty_homeomorph_of_compact_t2`), and topological-sum gluing over pairwise-disjoint embedded families (`isCondensation_sigma_range`, `condensesOnto_sigma_range`).
2. **Somewhere homeomorphic and nowhere separable spaces, and Baire sum condensations**: `AreSomewhereHomeomorphic`, `IsNowhereSeparable`, open-subspace separability (`IsOpen.separableSpace`), separability obstruction (`not_areSomewhereHomeomorphic_of_isNowhereSeparable_of_separableSpace`), and Baire category theorems showing that any condensation of a countable topological sum of $\sigma$-compact spaces onto a nonempty Hausdorff Baire space makes at least one summand somewhere homeomorphic to the target (`exists_areSomewhereHomeomorphic_of_sigmaCompact_condensesOnto_baire`), and infinitely many summands when every summand is compact and nonempty (`infinite_areSomewhereHomeomorphic_of_compact_condensesOnto_baire`).
3. **Parhomenko's theorem (1941) and the figure-eight condensation of $\mathbb{R}$**: every nonempty locally compact Hausdorff space condenses onto a cardinality-preserving compact Hausdorff (hence Tychonoff $T_{3.5}$) space (`exists_compact_t2_condensesOnto_of_locallyCompact`) via the two-point collapse of `{∞, (x₀ : OnePoint X)}` in `OnePoint X`, and the explicit map `realFigureEightMap : ℝ → ℂ` condenses $\mathbb{R}$ onto the compact figure-eight `Metric.sphere (-1 : ℂ) 1 ∪ Metric.sphere (1 : ℂ) 1` without being a homeomorphism.

**Main declarations**

- `TopologicalSpace.IsCondensation`, `TopologicalSpace.isCondensation_def`, `TopologicalSpace.isCondensation_iff`, `TopologicalSpace.IsCondensation.continuous`, `TopologicalSpace.IsCondensation.bijective`, `TopologicalSpace.IsCondensation.injective`, `TopologicalSpace.IsCondensation.surjective`, `TopologicalSpace.isCondensation_id`, `TopologicalSpace.IsCondensation.comp`, `Homeomorph.isCondensation`, `TopologicalSpace.IsCondensation.isHomeomorph_of_compact_t2`, `TopologicalSpace.IsCondensation.toHomeomorphOfCompactT2`, `TopologicalSpace.IsCondensation.toHomeomorphOfCompactT2_def`, `TopologicalSpace.IsCondensation.toHomeomorphOfCompactT2_apply`, `TopologicalSpace.IsCondensation.apply_toHomeomorphOfCompactT2_symm`, `TopologicalSpace.IsCondensation.toHomeomorphOfCompactT2_symm_apply`: topological condensations and compact-Hausdorff homeomorphism rigidity.
- `TopologicalSpace.CondensesOnto`, `TopologicalSpace.condensesOnto_def`, `TopologicalSpace.condensesOnto_iff`, `TopologicalSpace.CondensesOnto.refl`, `TopologicalSpace.CondensesOnto.trans`, `Homeomorph.condensesOnto`, `TopologicalSpace.CondensesOnto.congr`, `TopologicalSpace.condensesOnto_iff_exists_coarser_homeomorph`, `TopologicalSpace.condensesOnto_iff_nonempty_equiv_of_discreteTopology`, `TopologicalSpace.condensesOnto_iff_nonempty_homeomorph_of_compact_t2`, `TopologicalSpace.isCondensation_sigma_range`, `TopologicalSpace.condensesOnto_sigma_range`: condensation preorder, coarser-topology equivalence, discrete/compact characterizations, and sigma-range gluing.
- `TopologicalSpace.AreSomewhereHomeomorphic`, `TopologicalSpace.areSomewhereHomeomorphic_def`, `TopologicalSpace.areSomewhereHomeomorphic_iff`, `TopologicalSpace.AreSomewhereHomeomorphic.symm`, `TopologicalSpace.areSomewhereHomeomorphic_comm`, `TopologicalSpace.AreSomewhereHomeomorphic.of_homeomorph`, `Homeomorph.areSomewhereHomeomorphic_congr`, `TopologicalSpace.IsNowhereSeparable`, `TopologicalSpace.isNowhereSeparable_def`, `TopologicalSpace.isNowhereSeparable_iff`, `Homeomorph.isNowhereSeparable_iff`, `IsOpen.separableSpace`, `TopologicalSpace.not_areSomewhereHomeomorphic_of_isNowhereSeparable_of_separableSpace`: somewhere homeomorphic spaces, nowhere separable spaces, and separability obstructions.
- `TopologicalSpace.exists_areSomewhereHomeomorphic_of_sigmaCompact_condensesOnto_baire`, `TopologicalSpace.infinite_areSomewhereHomeomorphic_of_compact_condensesOnto_baire`: Baire category theorems for condensations of countable topological sums.
- `TopologicalSpace.exists_compact_t2_condensesOnto_of_locallyCompact`: Parhomenko's (1941) compact Hausdorff condensation theorem for locally compact Hausdorff spaces.
- `TopologicalSpace.realFigureEightMap`, `TopologicalSpace.realFigureEightMap_def`, `TopologicalSpace.realFigureEightMap_of_nonneg`, `TopologicalSpace.realFigureEightMap_of_neg`, `TopologicalSpace.realFigureEightMap_zero`, `TopologicalSpace.continuous_realFigureEightMap`, `TopologicalSpace.injective_realFigureEightMap`, `TopologicalSpace.range_realFigureEightMap`, `TopologicalSpace.isCompact_range_realFigureEightMap`, `TopologicalSpace.condensesOnto_real_range_realFigureEightMap`, `TopologicalSpace.condensesOnto_real_figureEight`, `TopologicalSpace.not_nonempty_homeomorph_real_figureEight`, `TopologicalSpace.not_isNowhereSeparable_real`: explicit figure-eight condensation of $\mathbb{R}$ and separation witnesses.

**Sources**: Engelking 1989, *General Topology*; Willard 2004, *General topology*


### Day--Kelly Universal Quotient Maps, Subspace Collapses, and the Canonical Basis on `TopCat`

`PaperLib.Topology.Maps.DayKelly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Maps/DayKelly.lean) · 41 public theorems · 10 definitions · 1,364 lines

This module formalizes Day--Kelly's characterization of universal effective epimorphisms in `TopCat`, bi-quotient criteria for `SubspaceCollapse A`, explicit sieve colimits and the canonical Grothendieck pretopology on `TopCat`, and weakly terminal open/finite-closed colimit criteria:

1. **Filter test spaces**: `TopologicalSpace.filterTestSpace`, `TopologicalSpace.continuous_filterTestSpace_id`, and `TopologicalSpace.not_isOpen_singleton_filterTestSpace`.
2. **Day--Kelly characterization of universal quotient maps**: `TopCat.universalEffectiveEpi_iff_isBiquotientMap` and `Topology.isBiquotientMap_iff_forall_pullback_isQuotientMap`.
3. **Subspace collapses `SubspaceCollapse A`**: `SubspaceCollapse.isBiquotientMap_mk_iff`, compact/Hausdorff/closed-frontier corollaries, and `SubspaceCollapse.isBiquotientMap_mk_iff_isCompact_frontier` on regular spaces.
4. **Sieve colimits and canonical basis on `TopCat.{u}`**: `TopCat.sieveColimit`, `TopCat.sigmaPullbackIsoPullbackSigma`, `TopCat.ofArrows_effectiveEpimorphic_iff_sigmaDesc`, `TopCat.ofArrows_universallyEffectiveEpimorphic_iff_sigmaDesc`, `TopCat.sieve_effectiveEpimorphic_iff_exists_sigma`, `TopCat.mem_canonicalTopology_iff_exists_sigma`, `TopCat.canonicalBasis`, and `TopCat.canonicalBasis_toGrothendieck_eq_canonicalTopology`.
5. **Weakly terminal sets, open/closed criteria, and concrete `ℝ` witnesses**: `CategoryTheory.IsWeaklyTerminalSet`, `TopCat.isOpenMap_of_isColimit_weaklyTerminal`, `TopCat.isClosedMap_of_isColimit_finite_weaklyTerminal`, sieve sufficiency criteria, and concrete collapse witnesses on `ℝ`.

**Main declarations**

- `TopologicalSpace.filterTestSpace`, `TopologicalSpace.filterTestSpace_def`, `TopologicalSpace.isOpen_filterTestSpace_iff`, `TopologicalSpace.continuous_filterTestSpace_id`, `TopologicalSpace.not_isOpen_singleton_filterTestSpace`.
- `Topology.isBiquotientMap_iff_forall_pullback_isQuotientMap`, `TopCat.universalEffectiveEpi_iff_isBiquotientMap`.
- `SubspaceCollapse.isBiquotientMap_mk_iff`, `SubspaceCollapse.isBiquotientMap_mk_of_isClosed_isCompact_frontier`, `SubspaceCollapse.isBiquotientMap_mk_of_t2_isCompact`, `SubspaceCollapse.isBiquotientMap_mk_iff_isCompact_frontier`, `SubspaceCollapse.isBiquotientMap_collapse_Ici_zero_real`, `SubspaceCollapse.not_isBiquotientMap_collapse_range_intCast_real`.
- `TopCat.sieveColimit`, `TopCat.sieveColimit_def`, `TopCat.sieveColimitLegFun`, `TopCat.sieveColimitLegFun_def`, `TopCat.sieveColimitLegFun_coe`, `TopCat.sieveColimitInclusion`, `TopCat.sieveColimitInclusion_apply`, `TopCat.sieveColimitInclusion_injective`, `TopCat.sieveColimitCocone`, `TopCat.sieveColimitCocone_pt`, `TopCat.sieveColimitIsColimit`, `TopCat.sieveColimit_isOpen_iff`, `TopCat.sieveColimit_effectiveEpimorphic_iff`, `TopCat.UniversalQuotient.instHasColimitSieveDiagram`, `TopCat.mono_colimitDesc_sieveArrows`, `TopCat.sigmaPullbackIsoPullbackSigma`, `TopCat.sigmaPullbackIsoPullbackSigma_hom_fst`, `TopCat.sigmaPullbackIsoPullbackSigma_hom_snd`, `TopCat.ofArrows_effectiveEpimorphic_iff_sigmaDesc`, `TopCat.ofArrows_universallyEffectiveEpimorphic_iff_sigmaDesc`, `TopCat.sieve_effectiveEpimorphic_iff_exists_sigma`, `TopCat.mem_canonicalTopology_iff_exists_sigma`, `TopCat.ofArrows_effectiveEpimorphic_iff`, `TopCat.ofArrows_mem_canonicalTopology_iff`, `TopCat.singleton_mem_canonicalTopology_iff`, `TopCat.canonicalBasis`, `TopCat.canonicalBasis_def`, `TopCat.mem_canonicalBasis_iff`, `TopCat.canonicalBasis_toGrothendieck_eq_canonicalTopology`.
- `CategoryTheory.IsWeaklyTerminalSet`, `CategoryTheory.isWeaklyTerminalSet_def`, `CategoryTheory.isWeaklyTerminalSet_iff`, `TopCat.isOpenMap_of_isColimit_weaklyTerminal`, `TopCat.isClosedMap_of_isColimit_finite_weaklyTerminal`, `TopCat.sieve_effectiveEpimorphic_of_isOpenMap`, `TopCat.sieve_effectiveEpimorphic_of_finite_isClosedMap`.

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Day & Kelly 1970](https://doi.org/10.1017/s0305004100045850), *On topological quotient maps preserved by pullbacks or products*; [Michael 1968](https://doi.org/10.5802/aif.301), *Bi-quotient maps and cartesian products of quotient maps*


### Local and Relative Identity Principles on Dense Subsets

`PaperLib.Topology.Maps.DenseIdentity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Maps/DenseIdentity.lean) · 8 public theorems · 0 definitions · 216 lines

Two maps into a Hausdorff space that agree eventually along a relative neighbourhood filter `𝓝[s] x` and are continuous within `s` at points near `x` along `𝓝[t] x` for `t ⊆ closure s` agree eventually along `𝓝[t] x`. When `closure s ∈ 𝓝 x` (in particular when `s` is dense), relative germ equality upgrades to full neighbourhood equality `f =ᶠ[𝓝 x] g`, yielding set-level identity on open subsets contained in `closure s`.

**Main results**

- `PaperLib.Filter.EventuallyEq.nhdsWithin_of_subset_closure`: upgrades `f =ᶠ[𝓝[s] x] g` to `f =ᶠ[𝓝[t] x] g` when `t ⊆ closure s` and `f`, `g` are eventually continuous within `s` along `𝓝[t] x`.
- `PaperLib.Filter.EventuallyEq.nhdsWithin_closure`: specializes the relative germ upgrade to `t = closure s`.
- `PaperLib.Filter.EventuallyEq.nhdsWithin_iff_of_subset_closure`: characterizes `f =ᶠ[𝓝[s] x] g` via `f =ᶠ[𝓝[t] x] g` when `s ⊆ t ⊆ closure s`.
- `PaperLib.Filter.EventuallyEq.eventuallyEq_nhds_iff_of_closure_mem_nhds`: equivalence between `f =ᶠ[𝓝[s] x] g` and `f =ᶠ[𝓝 x] g` when `closure s ∈ 𝓝 x`, building on `Filter.EventuallyEq.eventuallyEq_nhds_of_closure_mem_nhds` from `TauCeti.Topology.ContinuousOn.Dense`.
- `PaperLib.Filter.EventuallyEq.eventuallyEq_nhds_of_closure_mem_nhds_of_continuousAt`: specialization to maps eventually continuous on `𝓝 x`.
- `PaperLib.Filter.EventuallyEq.eventuallyEq_nhds_of_dense`: specialization to globally dense subsets `s`.
- `PaperLib.Set.EqOn.of_isOpen_of_subset_closure`: globalizes equality from `U ∩ s` to an open set `U ⊆ closure s` for maps continuous on `U`.
- `PaperLib.Topology.exists_eventuallyEq_nhdsWithin_not_nhds_real`: negative sharpness counterexample on `ℝ` when `closure s ∉ 𝓝 (0 : ℝ)`.

**Sources**: [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; Engelking 1989, *General Topology*


### Target and Source Locality for Quotient, Closed, and Proper Maps

`PaperLib.Topology.Maps.LocalAtTarget` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Maps/LocalAtTarget.lean) · 38 public theorems · 3 definitions · 484 lines

This module bridges and extends `Mathlib.Topology.LocalAtTarget` and `TauCeti.Topology.Maps.Proper.LocalAtTarget` across four directions:

1. **Restriction to closed subsets of the target**: complementing `Topology.IsCoinducing.restrictPreimage_of_isOpen` and `Topology.IsQuotientMap.restrictPreimage_isOpen`, coinducing maps and quotient maps remain coinducing and quotient maps upon restricting to the preimage of any closed subset of the target.
2. **Target locality over open covers and open neighborhoods**: surjectivity and injectivity can be checked on restrictions over any open cover of the target without topological assumptions on the domain; for a continuous map `f : X → Y`, `Topology.IsCoinducing`, `Topology.IsQuotientMap`, and `IsOpenQuotientMap` are local on the target both for indexed open covers and for pointwise open neighborhoods (paralleling `TopologicalSpace.IsOpenCover.isProperMap_iff_restrictPreimage` and `Continuous.isProperMap_of_locally`).
3. **Source locality over open covers and finite closed covers**: continuity is local on the source for open covers (`TopologicalSpace.IsOpenCover.continuous_iff_comp`), and `Continuous`, `IsClosedMap`, and `IsProperMap` are all local on the source for finite closed covers of arbitrary topological spaces without any separation axioms.
4. **Sharpness counterexamples on nontrivial carriers**:
- Without global continuity of `f`, every restriction of the identity bijection `indiscreteToDiscreteInt : WithTopology ℤ ⊤ → ℤ` over the discrete singleton open cover `singletonOpenInt` is a homeomorphism (and hence proper, open quotient, and quotient), while the global map is discontinuous and not proper.
- Without finiteness of the source closed cover, the decaying map `invNatAbsSucc : ℤ → ℝ` (`n ↦ 1 / (|n| + 1)`) is continuous and restricts to a proper map on every member of the locally finite closed singleton cover `n ↦ {n}`, yet is neither a closed map nor a proper map.

**Main declarations**

- `Topology.IsCoinducing.restrictPreimage_of_isClosed`, `Topology.IsQuotientMap.restrictPreimage_isClosed`: closed-subset target restriction for coinducing maps and quotient maps.
- `TopologicalSpace.IsOpenCover.surjective_iff_restrictPreimage`, `TopologicalSpace.IsOpenCover.injective_iff_restrictPreimage`: set-theoretic target locality over an open cover.
- `TopologicalSpace.IsOpenCover.isCoinducing_iff_restrictPreimage`, `TopologicalSpace.IsOpenCover.isQuotientMap_iff_restrictPreimage`, `TopologicalSpace.IsOpenCover.isOpenQuotientMap_iff_restrictPreimage`, `TopologicalSpace.IsOpenCover.isProperMap_iff_continuous_and_restrictPreimage`: target open-cover locality for coinducing, quotient, open quotient, and proper maps.
- `Continuous.isCoinducing_of_locally`, `Continuous.isQuotientMap_of_locally`, `Continuous.isOpenQuotientMap_of_locally`: pointwise target-neighborhood criteria for continuous maps.
- `TopologicalSpace.IsOpenCover.continuous_iff_comp`: open-cover source locality for continuity.
- `continuous_iff_comp_of_finite_isClosed_iUnion_eq_univ`, `isClosedMap_iff_comp_of_finite_isClosed_iUnion_eq_univ`, `isProperMap_iff_comp_of_finite_isClosed_iUnion_eq_univ`: finite closed-cover source locality for continuous, closed, and proper maps without separation hypotheses.
- `singletonOpenInt`, `singletonOpenInt_def`, `coe_singletonOpenInt`, `mem_singletonOpenInt`, `isOpenCover_singletonOpenInt`, `indiscreteToDiscreteInt`, `indiscreteToDiscreteInt_def`, `indiscreteToDiscreteInt_apply`, `isHomeomorph_restrictPreimage_indiscreteToDiscreteInt`, `isProperMap_restrictPreimage_indiscreteToDiscreteInt`, `isOpenQuotientMap_restrictPreimage_indiscreteToDiscreteInt`, `isQuotientMap_restrictPreimage_indiscreteToDiscreteInt`, `not_continuous_indiscreteToDiscreteInt`, `not_isProperMap_indiscreteToDiscreteInt`, `exists_isOpenCover_isHomeomorph_restrictPreimage_not_continuous`, `exists_isOpenCover_isProperMap_restrictPreimage_not_isProperMap`: target continuity sharpness witnesses on `WithTopology ℤ ⊤ → ℤ`.
- `invNatAbsSucc`, `invNatAbsSucc_def`, `invNatAbsSucc_apply`, `invNatAbsSucc_pos`, `locallyFinite_singleton_int`, `continuous_invNatAbsSucc`, `isProperMap_invNatAbsSucc_comp_singleton`, `not_isClosedMap_invNatAbsSucc`, `not_isProperMap_invNatAbsSucc`, `exists_locallyFinite_isClosed_cover_isProperMap_comp_not_isClosedMap`: source finiteness sharpness witnesses on `ℤ → ℝ`.

**Sources**: [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; Engelking 1989, *General Topology*


### Invariant Open Neighbourhoods for Finite Local Multiplicative Families

`PaperLib.Topology.Maps.LocalInvariantCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Maps/LocalInvariantCore.lean) · 13 public theorems · 1 definitions · 328 lines

Given a family of maps `f : M → X → X` defined and continuous on open domains `T : M → Set X` around a point `x` in a topological space `X`, this module constructs the explicit shrunk core `Set.localInvariantCore f T V` inside a target set `V` and proves that when `M` is finite and equipped with a binary multiplication matching composition on `V`, `Set.localInvariantCore f T V` is an open neighbourhood of `x` contained in `V` and in every `T g` that is mapped into itself by every `f h`. It also upgrades filter-germ composition identities near a common fixed point `x` to an explicit invariant open sub-neighbourhood inside any prescribed neighbourhood of `x`.

**Main declarations**

- `Set.localInvariantCore`: explicit shrunk core `V ∩ ⋂ g, T g ∩ f g ⁻¹' V` of `V` with respect to a family of maps `f` and domains `T`.
- `Set.localInvariantCore_def`: definitional intersection formula for `Set.localInvariantCore`.
- `Set.mem_localInvariantCore`: pointwise membership characterization for `Set.localInvariantCore`.
- `Set.localInvariantCore_subset`: inclusion `Set.localInvariantCore f T V ⊆ V`.
- `Set.localInvariantCore_subset_domain`: inclusion `Set.localInvariantCore f T V ⊆ T g` for each index `g`.
- `Set.mapsTo_localInvariantCore_target`: each `f g` maps `Set.localInvariantCore f T V` into `V`.
- `Set.mem_localInvariantCore_of_fixed`: a point in `V` lying in every `T g` and fixed by every `f g` belongs to `Set.localInvariantCore f T V`.
- `IsOpen.localInvariantCore`: openness of `Set.localInvariantCore f T V` when `M` is finite, `V` and each `T g` are open, and each `f g` is continuous on `T g`.
- `Set.mapsTo_localInvariantCore_self`: self-invariance of `Set.localInvariantCore f T V` under each `f h` when `f` maps `V` into every `T g` and respects multiplication on `V`.
- `Topology.isOpen_localInvariantCore_mapsTo_of_continuousOn_mul`: combined openness, membership, domain inclusion, and self-invariance of `Set.localInvariantCore f T V`.
- `Topology.exists_isOpen_mapsTo_of_continuousOn_mul`: existence of an open neighbourhood `U` of `x` inside `V` and every `T g` mapped into itself by every `f h`.
- `Topology.exists_isOpen_sub_nhds_mapsTo_of_eventually_mul`: shrinking an arbitrary neighbourhood `N ∈ 𝓝 x` around a common fixed point `x` to an invariant open neighbourhood on which every `f h` is continuous and local multiplicative composition holds pointwise.
- `Topology.exists_localInvariantCore_real_involution`: nontrivial positive witness on `ℝ` for the involutive Möbius action of `ℤˣ` on `Set.Iio 1`, shrinking a non-invariant interval `V` to an invariant open core.
- `Topology.not_isOpen_localInvariantCore_nat_mul_real`: negative witness on `ℝ` for the multiplicative monoid `ℕ`, showing that `[Finite M]` cannot be omitted from `IsOpen.localInvariantCore`.

**Sources**: [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; Munkres 2000, *Topology*; Engelking 1989, *General Topology*


### Closed Quotient Maps, Saturated Sets, and Local-Section Quotients

`PaperLib.Topology.Maps.OpenQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Maps/OpenQuotient.lean) · 56 public theorems · 3 definitions · 672 lines

This module bridges `TauCeti.Topology.Maps.OpenQuotient`, `TauCeti.Topology.Maps.LocalSections`, `TauCeti.Topology.Maps.FiniteSheets`, `TauCeti.Topology.Maps.IsEmpty`, and `Mathlib.Topology.Maps.OpenQuotient`, developing the dual theory of closed quotient maps, the topological operator calculus on saturated sets across quotient, open quotient, and closed quotient maps, quotient criteria from continuous local sections, pairwise-disjoint finite sheet shrinking in Hausdorff total spaces, and concrete real-line separation witnesses.

**Main declarations**

- `IsClosedQuotientMap`, `isClosedQuotientMap_iff`: predicate for surjective continuous closed maps `f : X → Y`, dual to `IsOpenQuotientMap`.
- `IsClosedQuotientMap.surjective`, `IsClosedQuotientMap.continuous`, `IsClosedQuotientMap.isClosedMap`, `IsClosedQuotientMap.isQuotientMap`, `IsClosedQuotientMap.iff_isClosedMap_isQuotientMap`, `IsClosedQuotientMap.of_isClosedMap_isQuotientMap`: structural projections and equivalence with closed quotient maps.
- `IsProperMap.isClosedQuotientMap`, `IsClosedQuotientMap.id`, `IsHomeomorph.isClosedQuotientMap`, `Homeomorph.isClosedQuotientMap`, `IsClosedQuotientMap.comp`, `IsClosedQuotientMap.of_comp`, `IsClosedQuotientMap.of_comp_iff`, `IsClosedQuotientMap.continuous_comp_iff`, `IsClosedQuotientMap.isClosedMap_iff`, `Homeomorph.isClosedQuotientMap_comp_iff`, `Homeomorph.comp_isClosedQuotientMap_iff`, `IsClosedQuotientMap.restrictPreimage`: proper surjections, composition, cancellation, and target restriction for closed quotient maps.
- `IsClosedQuotientMap.comap_nhds_eq`, `IsClosedQuotientMap.comap_nhdsSet_eq`, `IsClosedQuotientMap.closure_image_eq`: neighborhood-pullback and closure formulas.
- `IsClosedQuotientMap.t1Space`, `IsClosedQuotientMap.normalSpace`, `IsClosedQuotientMap.t4Space`: preservation of $T_1$, normality (Willard's theorem via `Set.kernImage`), and $T_4$ separation along closed quotient maps.
- `Topology.IsQuotientMap.isOpen_image_iff_of_preimage_image_eq`, `Topology.IsQuotientMap.isClosed_image_iff_of_preimage_image_eq`, `IsOpenQuotientMap.closure_image_of_preimage_image_eq`, `IsOpenQuotientMap.interior_image_of_preimage_image_eq`, `IsClosedQuotientMap.interior_image_of_preimage_image_eq`, `IsClosedQuotientMap.frontier_image_of_preimage_image_eq`: open, closed, closure, interior, and frontier formulas for saturated sets `π ⁻¹' (π '' A) = A` (complementing `IsOpenQuotientMap.frontier_image_of_preimage_image_eq`).
- `IsOpenQuotientMap.of_local_sections`, `Topology.IsQuotientMap.of_target_local_sections`, `exists_isOpen_pairwiseDisjoint_lift_of_finite_sheets`: open and general quotient criteria from local sections (extending `IsOpenMap.of_local_sections`) and pairwise-disjoint finite sheet shrinking in Hausdorff spaces (extending `TauCeti.exists_isOpen_lift_mem_of_finite_sheets`).
- `clampingZeroIci`, `isClosedQuotientMap_clampingZeroIci`, `not_isOpenMap_clampingZeroIci`, `not_isOpenQuotientMap_clampingZeroIci`, `preimage_image_Iic_zero_clampingZeroIci`, `interior_image_Iic_zero_clampingZeroIci`, `image_interior_Iic_zero_clampingZeroIci`, `interior_image_Iic_zero_ne_image_interior_clampingZeroIci`, `not_isClosedMap_fst_real`, `not_isClosedQuotientMap_fst_real`, `not_isClosedQuotientMap_const_zero_real`, `continuous_and_isClosedMap_and_not_isClosedQuotientMap_const_zero_real`, `foldRealWithDiscrete`, `isQuotientMap_foldRealWithDiscrete`, `not_isOpenMap_foldRealWithDiscrete`, `not_isClosedMap_foldRealWithDiscrete`, `exists_isClosedQuotientMap_nontrivial`, `exists_not_isClosedQuotientMap_nontrivial`: concrete nontrivial separation and nonvacuity witnesses.

**Sources**: Willard 2004, *General topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; Engelking 1989, *General Topology*


### Proper Maps: Products, Fiber Products, Separation Transfer, and Coercivity

`PaperLib.Topology.Maps.Proper` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Maps/Proper.lean) · 31 public theorems · 0 definitions · 440 lines

This module bridges and extends `TauCeti.Topology.Maps.Proper.*` and `TauCeti.Topology.Maps.IsEmpty` across four core themes in the general and metric theory of Bourbaki-proper maps (`IsProperMap`):

1. **Indexed products and unconditional product characterizations**: projection of properness from `Pi.map f` to individual factors with nonempty complementary factors (`IsProperMap.of_pi_map`), the nonempty indexed-product equivalence (`isProperMap_pi_map_iff`), properness out of empty spaces (`IsProperMap.of_isEmpty`), and unconditional empty-or-proper equivalences for binary and indexed products (`isProperMap_prodMap_iff_isEmpty_or`, `isProperMap_pi_map_iff_isEmpty_or`).
2. **Separation-free topological fiber products**: base change of proper maps in topological pullbacks `{q : X × Y // f q.1 = g q.2}` without any Hausdorff or diagonal-closedness assumptions (`IsProperMap.fiberProd_fst`, `IsProperMap.fiberProd_snd`, `IsProperMap.fiberProd_base`).
3. **Local compactness reflection, separation preservation, and metrizability**: reflection of `WeaklyLocallyCompactSpace` and `LocallyCompactSpace` to the domain of an arbitrary proper map (`IsProperMap.weaklyLocallyCompactSpace_of_codomain`, `IsProperMap.locallyCompactSpace_of_codomain`), preservation of `T1Space`, `T2Space`, `RegularSpace`, `T3Space`, `NormalSpace`, `T4Space`, `WeaklyLocallyCompactSpace`, and `LocallyCompactSpace` along proper surjections via kernel images (`IsProperMap.t1Space`, `IsProperMap.t2Space`, `IsProperMap.regularSpace`, `IsProperMap.t3Space`, `IsProperMap.normalSpace`, `IsProperMap.t4Space`, `IsProperMap.weaklyLocallyCompactSpace`, `IsProperMap.locallyCompactSpace`), and metrizability transfer from second-countable `T₃` and separable metrizable domains (`IsProperMap.metrizableSpace`, `IsProperMap.metrizableSpace_of_separableSpace`).
4. **Metric coboundedness, bounded preimages, and norm coercivity**: characterizations of proper maps between proper metric and normed spaces via `Bornology.cobounded`, bounded preimages, and norm coercivity (`isProperMap_iff_tendsto_cobounded`, `isProperMap_iff_isBounded_preimage`, `AntilipschitzWith.isProperMap`, `IsClosed.image_of_isBounded_inter_preimage`, `isProperMap_iff_tendsto_norm_cocompact_atTop`, `isProperMap_iff_tendsto_norm_cobounded_atTop`, `IsProperMap.of_norm_sub_le`), together with concrete nontrivial witnesses on `ℝ` (`isProperMap_sq_real`, `not_isProperMap_const_zero_real`, `exists_isProperMap_nontrivial`, `exists_not_isProperMap_nontrivial`).

**Main declarations**

- `IsProperMap.of_isEmpty`, `IsProperMap.of_pi_map`, `isProperMap_pi_map_iff`, `isProperMap_prodMap_iff_isEmpty_or`, `isProperMap_pi_map_iff_isEmpty_or`: empty-domain properness and indexed/unconditional product characterizations.
- `IsProperMap.fiberProd_fst`, `IsProperMap.fiberProd_snd`, `IsProperMap.fiberProd_base`: separation-free proper base change in topological fiber products.
- `IsProperMap.weaklyLocallyCompactSpace_of_codomain`, `IsProperMap.locallyCompactSpace_of_codomain`: reflection of weak local compactness and local compactness along arbitrary proper maps.
- `IsProperMap.t1Space`, `IsProperMap.t2Space`, `IsProperMap.regularSpace`, `IsProperMap.t3Space`, `IsProperMap.normalSpace`, `IsProperMap.t4Space`, `IsProperMap.weaklyLocallyCompactSpace`, `IsProperMap.locallyCompactSpace`, `IsProperMap.metrizableSpace`, `IsProperMap.metrizableSpace_of_separableSpace`: preservation of separation axioms, local compactness, and metrizability along proper surjections.
- `isProperMap_iff_tendsto_cobounded`, `isProperMap_iff_isBounded_preimage`, `AntilipschitzWith.isProperMap`, `IsClosed.image_of_isBounded_inter_preimage`, `isProperMap_iff_tendsto_norm_cocompact_atTop`, `isProperMap_iff_tendsto_norm_cobounded_atTop`, `IsProperMap.of_norm_sub_le`: metric coboundedness, bounded-preimage, antilipschitz, and norm-coercivity criteria together with bounded norm perturbations.
- `isProperMap_sq_real`, `not_isProperMap_const_zero_real`, `exists_isProperMap_nontrivial`, `exists_not_isProperMap_nontrivial`: concrete positive and negative properness witnesses on `ℝ`.

**Sources**: [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; Engelking 1989, *General Topology*


### Fiberwise Proper Sets, Upper Hemicontinuity, and Fine Approximation

`PaperLib.Topology.Maps.ProperFiber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Maps/ProperFiber.lean) · 47 public theorems · 5 definitions · 583 lines

This module develops the general point-set and metric topology of subsets `K ⊆ T × X` fibered over a parameter space `T` via the first projection `Prod.fst : T × X → T`, together with set-valued maps `F : T → Set X` and fiberwise uniform approximation controlled by positive error functions `ε : T → ℝ`.

**Main declarations**

- `ProperFiber.fiberSlice`, `ProperFiber.fiberGraph`, `ProperFiber.fiberRestrict`: fiberwise slices `K_t = {x : X | (t, x) ∈ K}`, total graphs `{(t, x) : T × X | x ∈ F t}`, and base restrictions `K ∩ (S ×ˢ Set.univ)`.
- `ProperFiber.IsProperOver`: closed subsets `K ⊆ T × X` whose restricted first projection `K → T` is a proper continuous map (`IsProperMap`).
- `ProperFiber.upperHemicontinuousAt_iff_open`, `ProperFiber.upperHemicontinuous_iff_open`: open-neighborhood characterization of `UpperHemicontinuousAt` and `UpperHemicontinuous`.
- `ProperFiber.isProperMap_fst_fiberGraph_iff`: for arbitrary topological spaces `T` and `X`, the first projection on `fiberGraph F` is proper if and only if every fiber `F t` is compact and `F` is upper hemicontinuous.
- `ProperFiber.isClosed_fiberGraph_of_upperHemicontinuous`, `ProperFiber.isProperOver_fiberGraph_iff`, `ProperFiber.isProperOver_iff_compact_fibers_and_upperHemicontinuous`: closedness of compact-valued upper hemicontinuous graphs in `T × X` for Hausdorff `X` and the resulting characterization of `IsProperOver`.
- `ProperFiber.isProperOver_iff_isCompact_preimage`, `ProperFiber.isProperOver_iff_isCompact`: characterizations of `IsProperOver` via compact preimages over compactly coherent Hausdorff bases (including locally compact Hausdorff spaces) and over compact Hausdorff bases.
- `ProperFiber.ApproximatesOnFibers`: fiberwise fine `C⁰` approximation `dist (g (t, x)) (f (t, x)) < ε t` along `K ⊆ T × X`, with symmetry, monotonicity, triangle inequality, and compact-supremum characterization.

**Sources**: [Aliprantis & Border 2014](https://doi.org/10.1007/978-3-662-03961-8), *Infinite Dimensional Analysis: A Hitchhiker's Guide*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*


### Punctured Neighbourhood Convergence under Relative or Local Injectivity

`PaperLib.Topology.Maps.PuncturedNhds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Maps/PuncturedNhds.lean) · 11 public theorems · 0 definitions · 178 lines

This module characterizes punctured neighbourhood convergence for maps continuous within a subset or continuous at a point. It establishes convergence along punctured trace filters `𝓝[s \ {x}] x` under eventual non-equality `f y ≠ f x` or relative injectivity on `insert x s` / `s`, proves the exact equivalence between `Tendsto f (𝓝[≠] x) (𝓝[≠] (f x))` and eventual non-equality along `𝓝[≠] x` for maps continuous at `x`, deduces local-injectivity criteria on neighbourhoods `s ∈ 𝓝 x`, and derives pullbacks of deleted-neighbourhood properties together with preservation of non-isolated points.

**Main results**

- `PaperLib.ContinuousWithinAt.tendsto_nhdsWithin_sdiff_singleton`: sends `𝓝[s \ {x}] x` into `𝓝[t \ {f x}] (f x)` when `f` is continuous within `s` at `x`, maps `s` into `t`, and satisfies `f y ≠ f x` eventually along `𝓝[s \ {x}] x`.
- `PaperLib.ContinuousWithinAt.tendsto_nhdsWithin_sdiff_singleton_of_injOn_insert`: specializes `PaperLib.ContinuousWithinAt.tendsto_nhdsWithin_sdiff_singleton` to maps injective on `insert x s`.
- `PaperLib.ContinuousWithinAt.tendsto_nhdsWithin_sdiff_singleton_of_injOn`: specializes `PaperLib.ContinuousWithinAt.tendsto_nhdsWithin_sdiff_singleton` to maps injective on `s` at `x ∈ s`.
- `PaperLib.ContinuousWithinAt.tendsto_nhdsNE_of_eventually_ne`: sends `𝓝[s \ {x}] x` into `𝓝[≠] (f x)` under eventual non-equality `f y ≠ f x`.
- `PaperLib.ContinuousWithinAt.tendsto_nhdsNE_of_injOn_insert`: sends `𝓝[s \ {x}] x` into `𝓝[≠] (f x)` when `f` is injective on `insert x s`.
- `PaperLib.ContinuousAt.tendsto_nhdsNE_iff`: for `f` continuous at `x`, `Tendsto f (𝓝[≠] x) (𝓝[≠] (f x))` holds if and only if `f y ≠ f x` eventually along `𝓝[≠] x`.
- `PaperLib.ContinuousAt.tendsto_nhdsNE_of_injOn_nhds`: sends `𝓝[≠] x` into `𝓝[≠] (f x)` when `f` is continuous at `x` and injective on a neighbourhood `s ∈ 𝓝 x`.
- `PaperLib.ContinuousAt.eventually_nhdsNE_comp`: pulls back predicates holding eventually along `𝓝[≠] (f x)` to `𝓝[≠] x` under continuity at `x` and eventual `f y ≠ f x`.
- `PaperLib.ContinuousAt.eventually_nhdsNE_comp_of_injOn_nhds`: pulls back predicates holding eventually along `𝓝[≠] (f x)` to `𝓝[≠] x` under continuity at `x` and local injectivity on `s ∈ 𝓝 x`.
- `PaperLib.ContinuousAt.nhdsNE_neBot_of_eventually_ne`: preserves non-isolation `(𝓝[≠] (f x)).NeBot` from `(𝓝[≠] x).NeBot` under continuity at `x` and eventual `f y ≠ f x`.
- `PaperLib.ContinuousAt.nhdsNE_neBot_of_injOn_nhds`: preserves non-isolation `(𝓝[≠] (f x)).NeBot` from `(𝓝[≠] x).NeBot` under continuity at `x` and local injectivity on `s ∈ 𝓝 x`.

**Sources**: [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; Engelking 1989, *General Topology*


### Subtype Extensions and Relative Continuous Extensions

`PaperLib.Topology.Maps.RelativeExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Maps/RelativeExtension.lean) · 14 public theorems · 1 definitions · 299 lines

This module develops three complementary mechanisms for extending continuous maps defined on or continuous on subsets of a topological space, all proved under standard Lean axioms inside `PaperLib.Topology.Maps`:

1. **Ambient extension of subtype maps** (`PaperLib.Topology.Maps.subtypeExtend`): extending `s : A → Y` along `Subtype.val : A → X` by an arbitrary fallback map `g : X → Y` produces an ambient function on `X` whose domain restriction to `A` is `s`, upgrading continuity on `A` as a subtype to `ContinuousOn` on `X`.
2. **Unbundled Tietze extension** (`PaperLib.Topology.Maps.exists_continuous_eqOn_of_isClosed`, `PaperLib.Topology.Maps.exists_continuous_eqOn_const_of_isClosed`): extending `f : X → Y` continuous on a closed subset `A` of a normal space `X` into a `TietzeExtension` target `Y`, optionally with prescribed constant values on two disjoint closed subsets of `X`.
3. **Canonical trace-limit extension across closures** (`extendFrom`): extending `f : X → Y` from `A` to `B` with `A ⊆ B ⊆ closure A` via trace limits on `B \ A` in regular and `T₃` targets, together with uniqueness among maps continuous on `B`.

**Main definitions**

- `PaperLib.Topology.Maps.subtypeExtend`: extends `s : A → Y` to `X → Y` using a fallback map `g : X → Y` outside `A`.

**Main results**

- `PaperLib.Topology.Maps.subtypeExtend_def`, `PaperLib.Topology.Maps.subtypeExtend_coe`, `PaperLib.Topology.Maps.subtypeExtend_of_mem`, `PaperLib.Topology.Maps.subtypeExtend_of_notMem`, `PaperLib.Topology.Maps.domRestrict_subtypeExtend`: evaluation and restriction API for `PaperLib.Topology.Maps.subtypeExtend`.
- `PaperLib.Topology.Maps.continuousOn_subtypeExtend_iff`, `PaperLib.Topology.Maps.continuousOn_subtypeExtend`, `PaperLib.Topology.Maps.continuous_subtype_iff_exists_continuousOn`: relative continuity characterizations for subtype maps and `PaperLib.Topology.Maps.subtypeExtend`.
- `PaperLib.Topology.Maps.exists_continuous_eqOn_of_isClosed`: unbundled Tietze extension of maps continuous on closed subsets of normal spaces.
- `PaperLib.Topology.Maps.exists_continuous_eqOn_const_of_isClosed`: unbundled relative Tietze extension with prescribed constant values on disjoint closed sets.
- `PaperLib.Topology.Maps.continuousOn_extendFrom_of_sdiff`: continuity of `extendFrom A f` on `B ⊆ closure A` from `ContinuousOn f A` and trace limits on `B \ A`.
- `PaperLib.Topology.Maps.eqOn_extendFrom_of_continuousOn`: uniqueness of continuous extensions on `B` when `A ⊆ B ⊆ closure A`.
- `PaperLib.Topology.Maps.extendFrom_continuousOn_eqOn_and_unique`: combined existence on `B`, agreement on `A`, and uniqueness on `B` for `extendFrom A f` into a `T₃` target.
- `PaperLib.Topology.Maps.not_exists_continuous_eqOn_sign_punctured_real`: negative sharpness theorem on `ℝ` showing that closedness and trace-limit existence on `{0}ᶜ` cannot be dropped.

**Sources**: Engelking 1989, *General Topology*; Munkres 2000, *Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*


