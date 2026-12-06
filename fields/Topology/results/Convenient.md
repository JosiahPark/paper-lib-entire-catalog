# Convenient

Area `PaperLib.Topology.Convenient` of DeepMind's PaperLib: 6 modules, 307 public theorems, 100 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlexandroffPoset` | 10 | Alexandroff Poset Topologies as Delta-Generated Spaces |
| `CartesianClosed` | 83 | Probe-Generated Topologies, Cartesian Closedness, and Compactly Generated Products |
| `CoreCompactGenerated` | 39 | Core-Compactly Generated Spaces, Products, and Directed-Complete Scott Spaces |
| `DeltaGenerated` | 58 | Delta-Generated Spaces, Dugger–Vogt Equivalences, and Cartesian Closedness |
| `UniversalQuotient` | 56 | Universal Quotient Maps, Strickland's Theorem, and the Canonical Basis on `CGWHCat` |
| `WeakHausdorff` | 61 | Weak Hausdorff Topological Spaces, $k$-Closed Diagonals, and `CGWHCat` |

### Alexandroff Poset Topologies as Delta-Generated Spaces

`PaperLib.Topology.Convenient.AlexandroffPoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Convenient/AlexandroffPoset.lean) · 10 public theorems · 12 definitions · 414 lines

Every preordered type equipped with its Alexandroff upper-set topology (`Topology.WithUpperSet`, whose closed sets are lower sets) or lower-set topology (`Topology.WithLowerSet`), and more generally every Alexandrov-discrete topological space (`AlexandrovDiscrete`), is unconditionally delta-generated (`DeltaGeneratedSpace`). Equipping preorders and partially ordered sets with their Alexandroff upper-set topology yields fully faithful embeddings `Preord.toDeltaGenerated : Preord.{u} ⥤ DeltaGenerated.{u}` and `PartOrd.toDeltaGenerated : PartOrd.{u} ⥤ DeltaGenerated.{u}`, with `Preord.toDeltaGenerated` left adjoint to specialization `DeltaGenerated.toPreord`.

**Main declarations**

- `Topology.WithUpperSet.stepContinuousMap`, `Topology.WithUpperSet.stepContinuousMap_apply_of_le_zero`, `Topology.WithUpperSet.stepContinuousMap_apply_of_pos`: continuous step probe `C(Fin 1 → ℝ, WithUpperSet α)` witnessing specialization inequalities.
- `Topology.WithUpperSet.instDeltaGeneratedSpace`, `Topology.IsUpperSet.deltaGeneratedSpace`, `Topology.WithLowerSet.instDeltaGeneratedSpace`, `Topology.IsLowerSet.deltaGeneratedSpace`, `AlexandrovDiscrete.deltaGeneratedSpace`: unconditional delta-generatedness of upper-set, lower-set, and Alexandrov-discrete spaces.
- `Topology.WithUpperSet.prodHomeomorph`: canonical homeomorphism `WithUpperSet (α × β) ≃ₜ WithUpperSet α × WithUpperSet β`.
- `Preord.toDeltaGenerated`, `Preord.fullyFaithfulToDeltaGenerated`, `DeltaGenerated.toPreord`, `Preord.alexandroffSpecializationAdjunction`, `PartOrd.toDeltaGenerated`, `PartOrd.fullyFaithfulToDeltaGenerated`, `PartOrd.isTerminalToDeltaGeneratedPUnit`: categorical embeddings and specialization adjunction.
- `Topology.WithUpperSet.instT0SpaceOfPartialOrder`, `Topology.WithUpperSet.not_t1Space_fin_two`: separation witness on the Sierpinski two-element poset `Fin 2`.

**Literature-linked results**

- *theorem, close match* — Interval step probes into Alexandroff upper-set spaces, specialization functor from delta-generated spaces to Preord, and full and faithful Alexandroff embeddings of Preord and PartOrd. (8 declarations; Goubault-Larrecq 2013; Christensen, Sinnamon & Wu 2014)
- *theorem, close match* — Delta-generatedness of upper-set, lower-set, and Alexandroff-discrete topologies via real step maps. (4 declarations; Goubault-Larrecq 2013; Christensen, Sinnamon & Wu 2014)

**Sources**: [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A compendium of continuous lattices*; [Christensen, Sinnamon & Wu 2014](https://doi.org/10.2140/pjm.2014.272.87), *The D-topology for diffeological spaces*


### Probe-Generated Topologies, Cartesian Closedness, and Compactly Generated Products

`PaperLib.Topology.Convenient.CartesianClosed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Convenient/CartesianClosed.lean) · 83 public theorems · 31 definitions · 1,087 lines

Escardó--Lawson--Simpson probe-generated spaces, change of probe families, symmetric Cartesian closedness of `ContinuousGeneratedByCat X` and `GeneratedByTopCat X`, quotient preservation under $X$-products, and compact Hausdorff probes (`CompactlyGenerated`), including Whitehead's product theorem and compact-open hom comparisons.

**Main declarations**

- `TopologicalSpace.generatedBy_le_generatedBy`, `Topology.WithGeneratedByTopology.changeProbes`, `Topology.IsGeneratedBy.trans`, `ContinuousGeneratedByCat.changeProbesFunctor`, `GeneratedByTopCat.changeProbesFunctor`, `GeneratedByTopCat.changeProbesEquivalence`: change of probe families and coreflection comparisons.
- `ContinuousGeneratedByCat.instMonoidalClosed`, `GeneratedByTopCat.instMonoidalClosed`, `ContinuousMap.generatedByCurryEquiv`, `Topology.WithGeneratedByTopology.prodMap`, `Topology.IsQuotientMap.withGeneratedByTopology_prodMap`: symmetric Cartesian closedness and quotient preservation by $X$-products.
- `CompactlyGenerated.equivGeneratedByTopCat`, `CompactlyGenerated.instMonoidalClosed`, `Topology.uCompactlyGeneratedSpace_prod_of_coreCompactSpace_left`, `Topology.compactlyGeneratedProductHomeomorph`, `Topology.ContinuousMapGeneratedBy.homeomorphContinuousMapOfCompactLift`: `CompactlyGenerated`, Whitehead--Day--Kelly products, and compact-open comparisons.

**Literature-linked results**

- *theorem, close match* — Change-of-probes equivalence, internal hom and tensor-hom adjunction on probe-generated topological categories, and coreflective equivalence with compactly generated spaces. (9 declarations; Steenrod 1967; Vogt 1971; Escardó, Lawson & Simpson 2004)
- *theorem, close match* — Whitehead-type product compact-generation with locally compact Hausdorff factors and comparison of probe-continuous and genuinely continuous maps. (4 declarations; Steenrod 1967; Vogt 1971; Escardó, Lawson & Simpson 2004)

**Sources**: Engelking 1989, *General Topology*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Steenrod 1967](https://doi.org/10.1307/mmj/1028999711), *A convenient category of topological spaces*; [Vogt 1971](https://doi.org/10.1007/bf01222616), *Convenient categories of topological spaces for homotopy theory*; [Escardó, Lawson & Simpson 2004](https://doi.org/10.1016/j.topol.2004.02.011), *Comparing Cartesian closed categories of (core) compactly generated spaces*


### Core-Compactly Generated Spaces, Products, and Directed-Complete Scott Spaces

`PaperLib.Topology.Convenient.CoreCompactGenerated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Convenient/CoreCompactGenerated.lean) · 39 public theorems · 5 definitions · 1,168 lines

This module develops core-compactly generated topological spaces (`Topology.CoreCompactCat`, `TopologicalSpace.coreCompactlyGenerated`, `Topology.UCoreCompactlyGeneratedSpace`, and `Topology.CoreCompactlyGeneratedSpace`) following Escardó--Lawson--Simpson:

1. Core-compact probe generation: characterization of open/closed sets and continuity out of `TopologicalSpace.coreCompactlyGenerated.{u} X`, quotient-map permanence, inclusion of core-compact, compactly generated, and sequential spaces into core-compactly generated spaces;
2. Products of core-compact spaces (`Topology.CoreCompactSpace.prod`) and the Escardó--Lawson--Simpson product theorem (`Topology.uCoreCompactlyGeneratedSpace_prod_of_coreCompactSpace_left` and `_right`);
3. Specialization-order invariance under `coreCompactlyGenerated`, $T_0$ preservation, and upper-set invariance of core-compactly generated open sets;
4. Well-ordered-chain characterization of Scott openness on directed-complete partial orders (`Topology.IsScott.isOpen_of_wellOrderedChain`) via transfinite cardinality induction, Escardó--Lawson--Simpson Lemma 4.6 (`Topology.WithScott.instUCoreCompactlyGeneratedSpace`) showing every directed-complete partial order equipped with the Scott topology is core-compactly generated, and the Goubault-Larrecq evaluation characterization of core-compactness (`Topology.coreCompactSpace_iff_isOpen_eval_withScott_opens`).

**Main declarations**

- `Topology.CoreCompactCat`, `TopologicalSpace.coreCompactlyGenerated`, `Topology.UCoreCompactlyGeneratedSpace`, `Topology.CoreCompactlyGeneratedSpace`: core-compact probe spaces and the core-compactly generated topology.
- `Topology.CoreCompactSpace.prod`, `Topology.uCoreCompactlyGeneratedSpace_prod_of_coreCompactSpace_left`, `Topology.uCoreCompactlyGeneratedSpace_prod_of_coreCompactSpace_right`: core-compactness of binary products and Escardó--Lawson--Simpson Theorem 5.4.
- `Topology.specializes_coreCompactlyGenerated_iff`, `Topology.t0Space_coreCompactlyGenerated`, `Topology.stableUnderGeneralization_of_isOpen_coreCompactlyGenerated`: specialization order preservation and saturation of core-compactly generated open sets.
- `Topology.IsScott.isOpen_of_wellOrderedChain`, `Topology.WithScott.locallyCompactSpace_of_completeLinearOrder`, `Topology.WithScott.instUCoreCompactlyGeneratedSpace`, `Topology.coreCompactSpace_iff_isOpen_eval_withScott_opens`: well-ordered-chain Scott openness, core-compact generation of Scott spaces of dcpos, and evaluation characterization of core-compactness.
- `Topology.coreCompactlyGeneratedSpace_prop`, `Topology.coreCompactlyGeneratedSpace_real`, `Topology.coreCompactSpace_prod_real_prop`, `Topology.coreCompactlyGeneratedSpace_rat`, `Topology.not_isOpen_eval_withScott_opens_rat`: `[Nontrivial]` positive and separating witnesses.

**Literature-linked results**

- *theorem, exact match* — Category of core-compact probe spaces, core-compactly generated coreflection, and core-compactly generated topological spaces. (5 declarations; Escardó, Lawson & Simpson 2004; Gierz, Hofmann, Keimel et al. 1980)
- *theorem, exact match* — Escardó–Lawson–Simpson productive stability with core-compact factors, Day–Kelly–Hofmann–Lawson characterization of core compactness via Scott-open evaluation, and core-compact generation of ℚ despite non-core-compactness. (6 declarations; Escardó, Lawson & Simpson 2004; Gierz, Hofmann, Keimel et al. 1980; Goubault-Larrecq 2013)

**Sources**: [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A compendium of continuous lattices*; [Escardó, Lawson & Simpson 2004](https://doi.org/10.1016/j.topol.2004.02.011), *Comparing Cartesian closed categories of (core) compactly generated spaces*


### Delta-Generated Spaces, Dugger–Vogt Equivalences, and Cartesian Closedness

`PaperLib.Topology.Convenient.DeltaGenerated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Convenient/DeltaGenerated.lean) · 58 public theorems · 10 definitions · 963 lines

This module develops delta-generated (Euclidean-generated) topological spaces on top of `Mathlib.Topology.Compactness.DeltaGeneratedSpace`, `Mathlib.Topology.Category.DeltaGenerated`, `PaperLib.Topology.Convenient.CartesianClosed`, `PaperLib.Topology.Convenient.WeakHausdorff`, and `TauCeti.Topology.Compactness.DeltaGeneratedSpace`:

1. The four geometric probe families (`Topology.euclideanProbe`, `Topology.unitIntervalProbe`, `Topology.cubeProbe`, and `Topology.stdSimplexProbe`);
2. Harmonic loop-stitching proof that every first-countable locally path-connected space is $[0, 1]$-generated and delta-generated (`DeltaGeneratedSpace.of_firstCountable_locallyPathConnected`), with consequences for pseudometrizable locally path-connected spaces, real seminormed spaces, convex subsets (`Convex.deltaGeneratedSpace`), $[0, 1]$, cubes $[0, 1]^n$, finite-dimensional standard simplices `Convexity.StdSimplex ℝ M`, and arbitrary open subsets and open embeddings (`IsOpen.deltaGeneratedSpace`, `Topology.IsOpenEmbedding.deltaGeneratedSpace`);
3. Dugger–Vogt generation equivalence across $\mathbb{R}^n$, $[0, 1]$, $[0, 1]^n$, and $\Delta^n$ for generated topologies, `IsGeneratedBy`, `Topology.ContinuousGeneratedBy`, and the categories `DeltaGenerated` and `GeneratedByTopCat` (`DeltaGenerated.equivUnitIntervalProbe`, `DeltaGenerated.equivCubeProbe`, `DeltaGenerated.equivStdSimplexProbe`);
4. Symmetric Cartesian closedness of `DeltaGenerated` and `ContinuousGeneratedByCat (fun n ↦ Fin n → ℝ)`, quotient preservation under binary $\Delta$-products (`Topology.IsQuotientMap.deltaGenerated_prodMap`), containment of delta-generated Hausdorff spaces in `CGWH` (`DeltaGeneratedSpace.uCGWHSpace`, `DeltaGeneratedSpace.cgwhSpace_of_t2`), discreteness of the delta-generated coreflection on totally disconnected spaces, and `[Nontrivial]` separation witnesses (`ℚ`, `ℕ → Bool`, `TopologicalSpace.LineWithTwoOrigins`).

**Main declarations**

- `Topology.euclideanProbe`, `Topology.unitIntervalProbe`, `Topology.cubeProbe`, `Topology.stdSimplexProbe`: Euclidean, unit-interval, cube, and standard simplex probe families.
- `Topology.isGeneratedBy_unitInterval_of_firstCountable_locallyPathConnected`, `DeltaGeneratedSpace.of_firstCountable_locallyPathConnected`, `Topology.isGeneratedBy_unitInterval_of_pseudoMetrizable_locallyPathConnected`, `DeltaGeneratedSpace.of_pseudoMetrizable_locallyPathConnected`, `DeltaGeneratedSpace.instSeminormedSpace`, `Convex.isGeneratedBy_unitInterval`, `Convex.deltaGeneratedSpace`, `DeltaGeneratedSpace.instUnitInterval`, `DeltaGeneratedSpace.instCube`, `DeltaGeneratedSpace.instStdSimplex`.
- `DeltaGeneratedSpace.instOpensEuclidean`, `DeltaGeneratedSpace.instOpens`, `IsOpen.deltaGeneratedSpace`, `Topology.IsOpenEmbedding.deltaGeneratedSpace`.
- `TopologicalSpace.generatedBy_unitIntervalProbe_eq`, `TopologicalSpace.generatedBy_cubeProbe_eq`, `TopologicalSpace.generatedBy_stdSimplexProbe_eq`, `Topology.deltaGeneratedSpace_iff_isGeneratedBy_unitIntervalProbe`, `Topology.deltaGeneratedSpace_iff_isGeneratedBy_cubeProbe`, `Topology.deltaGeneratedSpace_iff_isGeneratedBy_stdSimplexProbe`, `Topology.deltaGeneratedSpace_tfae`, `Topology.continuousGeneratedBy_unitIntervalProbe_iff`, `Topology.continuousGeneratedBy_cubeProbe_iff`, `Topology.continuousGeneratedBy_stdSimplexProbe_iff`, `Topology.continuousGeneratedBy_geometricProbes_tfae`, `Topology.isGeneratedBy_cubeProbe_euclideanProbe`, `Topology.isGeneratedBy_stdSimplexProbe_euclideanProbe`, `DeltaGenerated.equivUnitIntervalProbe`, `DeltaGenerated.equivUnitIntervalProbe_def`, `DeltaGenerated.equivCubeProbe`, `DeltaGenerated.equivCubeProbe_def`, `DeltaGenerated.equivStdSimplexProbe`, `DeltaGenerated.equivStdSimplexProbe_def`.
- `Topology.locallyCompactSpace_euclideanProbe`, `DeltaGeneratedSpace.instProdEuclidean`, `Topology.IsQuotientMap.deltaGenerated_prodMap`, `DeltaGeneratedSpace.uCGWHSpace`, `DeltaGeneratedSpace.cgwhSpace_of_t2`, `TopologicalSpace.generatedBy_euclideanProbe_eq_bot_of_totallyDisconnected`, `DeltaGeneratedSpace.instDiscreteTopologyOfTotallyDisconnected`, `DeltaGeneratedSpace.iff_discreteTopology_of_totallyDisconnected`, `LocallyPathConnectedSpace.iff_discreteTopology_of_totallyDisconnected`, `Topology.not_deltaGeneratedSpace_rat`, `Topology.not_deltaGeneratedSpace_cantor`, `TopologicalSpace.LineWithTwoOrigins.instDeltaGeneratedSpace`, `Topology.exists_nontrivial_compact_t2_deltaGenerated`, `Topology.exists_nontrivial_compact_cgwh_not_deltaGenerated`, `Topology.exists_nontrivial_cgwh_not_deltaGenerated`, `Topology.exists_nontrivial_deltaGenerated_not_weakHausdorff`.

**Literature-linked results**

- *theorem, close match* — Euclidean, unit-interval, cube, and standard-simplex probe categories and their categorical equivalences with DeltaGenerated. (7 declarations; Christensen, Sinnamon & Wu 2014; Vogt 1971)
- *theorem, close match* — Delta-generatedness of first-countable locally path-connected spaces and convex subsets, discrete collapse on totally disconnected spaces (ℚ and Cantor set), and mutual independence of CGWH and DeltaGenerated. (7 declarations; Christensen, Sinnamon & Wu 2014; Vogt 1971)

**Sources**: [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic Topology*; [Christensen, Sinnamon & Wu 2014](https://doi.org/10.2140/pjm.2014.272.87), *The D-topology for diffeological spaces*; [Vogt 1971](https://doi.org/10.1007/bf01222616), *Convenient categories of topological spaces for homotopy theory*


### Universal Quotient Maps, Strickland's Theorem, and the Canonical Basis on `CGWHCat`

`PaperLib.Topology.Convenient.UniversalQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Convenient/UniversalQuotient.lean) · 56 public theorems · 21 definitions · 1,287 lines

This module develops sieve colimits, disjoint universal coproducts, closed-subspace $k$-product pullbacks, Strickland's pullback stability theorem for quotient maps, the characterization of effective and universal effective epimorphisms, and the canonical Grothendieck topology and basis on the category `CGWHCat.{u, u}` of compactly generated weak Hausdorff spaces:

1. **Coinduced compactly generated topologies**: `Topology.uCompactlyGeneratedSpace_coinduced`, `Topology.uCompactlyGeneratedSpace_iSup`, `Topology.uCompactlyGeneratedSpace_iSup_coinduced`, and `Topology.IsQuotientMap.uCompactlyGeneratedSpace`.
2. **Sieve colimits in `CGWHCat.{u, u}`**: `CGWHCat.sieveColimit`, `CGWHCat.sieveColimitInclusion`, `CGWHCat.sieveColimitIsColimit`, `CGWHCat.instHasColimitSieveDiagram`, `CGWHCat.mono_colimitDesc_sieveArrows`, and `CGWHCat.sieveColimit_effectiveEpimorphic_iff`.
3. **Coproducts and closed-subspace pullbacks in `CGWHCat.{u, u}`**: `CGWHCat.hasCoproducts`, `CGWHCat.instCoproductsOfShapeDisjoint`, `CGWHCat.instHasUniversalCoproducts`, and `CGWHCat.pullbackIsoWithGeneratedByProdSubtype`.
4. **Strickland's theorem and effective epimorphisms**: `CGWHCat.isQuotientMap_pullback_fst`, `CGWHCat.isQuotientMap_pullback_snd`, `CGWHCat.effectiveEpi_iff_isQuotientMap`, `CGWHCat.universalEffectiveEpi_iff_isQuotientMap`, and `CGWHCat.universalEffectiveEpi_iff_effectiveEpi`.
5. **Canonical topology and basis on `CGWHCat.{u, u}`**: `CGWHCat.sieve_effectiveEpimorphic_iff_exists_sigma`, `CGWHCat.effectiveEpimorphic_iff_mem_canonicalTopology`, `CGWHCat.mem_canonicalTopology_iff_exists_sigma`, `CGWHCat.ofArrows_mem_canonicalTopology_iff`, `CGWHCat.singleton_mem_canonicalTopology_iff`, `CGWHCat.canonicalBasis`, and `CGWHCat.canonicalBasis_toGrothendieck_eq_canonicalTopology`.
6. **Concrete witnesses**: separation between `CGWHCat.{0, 0}` and `TopCat.{0}` via `SubspaceCollapse SubspaceCollapse.intRange`, and a continuous bijective epimorphism `WithTopology ℝ ⊥ ⟶ ℝ` in `CGWHCat.{0, 0}` that is neither a quotient map nor an effective epimorphism.

**Main declarations**

- `Topology.uCompactlyGeneratedSpace_coinduced`, `Topology.uCompactlyGeneratedSpace_iSup`, `Topology.uCompactlyGeneratedSpace_iSup_coinduced`, `Topology.IsQuotientMap.uCompactlyGeneratedSpace`.
- `CGWHCat.ext`, `CGWHCat.const`, `CGWHCat.const_def`, `CGWHCat.const_apply`, `CGWHCat.continuous_hom`, `CGWHCat.isIso_iff_isHomeomorph`, `CGWHCat.mono_iff_injective`, `CGWHCat.isInitialPEmpty`.
- `CGWHCat.sieveColimitLegFun`, `CGWHCat.sieveColimitLegFun_def`, `CGWHCat.sieveColimitLegFun_coe`, `CGWHCat.sieveColimit_topology_eq`, `CGWHCat.uCompactlyGeneratedSpace_sieveColimit`, `CGWHCat.uWeakHausdorffSpace_sieveColimit`, `CGWHCat.sieveColimit`, `CGWHCat.sieveColimit_def`, `CGWHCat.sieveColimitInclusion`, `CGWHCat.sieveColimitInclusion_apply`, `CGWHCat.sieveColimitInclusion_injective`, `CGWHCat.sieveColimitCocone`, `CGWHCat.sieveColimitCocone_pt`, `CGWHCat.sieveColimit_const_mem`, `CGWHCat.sieveColimit_const_fac`, `CGWHCat.sieveColimitIsColimit`, `CGWHCat.instHasColimitSieveDiagram`, `CGWHCat.mono_colimitDesc_sieveArrows`, `CGWHCat.sieveColimit_isOpen_iff`, `CGWHCat.sieveColimit_effectiveEpimorphic_iff`, `CGWHCat.sieveColimit_effectiveEpimorphic_iff_isHomeomorph`.
- `CGWHCat.sigmaι`, `CGWHCat.sigmaι_apply`, `CGWHCat.sigmaCofan`, `CGWHCat.sigmaCofanIsColimit`, `CGWHCat.sigmaIsoSigma`, `CGWHCat.sigmaIsoSigma_hom_ι`, `CGWHCat.sigmaIsoSigma_hom_ι_apply`, `CGWHCat.sigmaIsoSigma_inv_apply`, `CGWHCat.hasCoproducts`, `CGWHCat.instCoproductsOfShapeDisjoint`, `CGWHCat.instHasUniversalCoproductsOfShape`, `CGWHCat.instHasUniversalCoproducts`.
- `CGWHCat.isClosed_withGeneratedByTopology_prod_eq`, `CGWHCat.pullbackFst`, `CGWHCat.pullbackSnd`, `CGWHCat.pullbackCone`, `CGWHCat.pullbackConeIsLimit`, `CGWHCat.pullbackIsoWithGeneratedByProdSubtype`, `CGWHCat.pullbackIsoWithGeneratedByProdSubtype_inv_fst`, `CGWHCat.pullbackIsoWithGeneratedByProdSubtype_inv_snd`, `CGWHCat.pullbackIsoWithGeneratedByProdSubtype_hom_fst`, `CGWHCat.pullbackIsoWithGeneratedByProdSubtype_hom_snd`, `CGWHCat.pullbackIsoWithGeneratedByProdSubtype_hom_apply`.
- `CGWHCat.isQuotientMap_pullback_fst`, `CGWHCat.isQuotientMap_pullback_snd`, `CGWHCat.instUCGWHSpaceQuotientKer`, `CGWHCat.isColimitCoforkQuotientKer`, `CGWHCat.effectiveEpi_iff_isQuotientMap`, `CGWHCat.universalEffectiveEpi_iff_isQuotientMap`, `CGWHCat.universalEffectiveEpi_iff_effectiveEpi`.
- `CGWHCat.sieve_effectiveEpimorphic_iff_exists_sigma`, `CGWHCat.effectiveEpimorphic_iff_mem_canonicalTopology`, `CGWHCat.mem_canonicalTopology_iff_exists_sigma`, `CGWHCat.ofArrows_effectiveEpimorphic_iff`, `CGWHCat.ofArrows_mem_canonicalTopology_iff`, `CGWHCat.singleton_mem_canonicalTopology_iff`, `CGWHCat.canonicalBasis`, `CGWHCat.canonicalBasis_def`, `CGWHCat.mem_canonicalBasis_iff`, `CGWHCat.ofArrows_mem_canonicalBasis_iff`, `CGWHCat.canonicalBasis_toGrothendieck_eq_canonicalTopology`.
- `SubspaceCollapse.instUCGWHSpaceIntRange`, `CGWHCat.exists_nontrivial_cgwh_canonical_not_topCat_canonical`, `CGWHCat.discreteReal`, `CGWHCat.discreteReal_def`, `CGWHCat.discreteRealToReal`, `CGWHCat.discreteRealToReal_apply`, `CGWHCat.discreteRealToReal_epi_not_effectiveEpi`, `CGWHCat.exists_nontrivial_epi_not_effectiveEpi`.

**Literature-linked results**

- *theorem, close match* — Explicit coproducts, k-ified pullbacks, kernel-pair quotient coequalizers, and the quotient-jointly-surjective canonical basis in CGWHCat. (8 declarations; Steenrod 1967; McCord 1969)
- *theorem, close match* — Pullback universality of quotient maps in CGWH, identification of the canonical Grothendieck topology via quotient maps from coproducts, and non-effective epimorphism witness ℝ_disc → ℝ. (6 declarations; Steenrod 1967; McCord 1969)

**Sources**: [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic Topology*; Engelking 1989, *General Topology*; [Steenrod 1967](https://doi.org/10.1307/mmj/1028999711), *A convenient category of topological spaces*; [McCord 1969](https://doi.org/10.1090/s0002-9947-1969-0251719-4), *Classifying Spaces and Infinite Symmetric Products*


### Weak Hausdorff Topological Spaces, $k$-Closed Diagonals, and `CGWHCat`

`PaperLib.Topology.Convenient.WeakHausdorff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Convenient/WeakHausdorff.lean) · 61 public theorems · 21 definitions · 1,106 lines

Following McCord and Strickland, this module develops **weak Hausdorff** spaces (`UWeakHausdorffSpace.{u}`, `WeakHausdorffSpace`), $k$-closed subsets (`IsKClosed.{u}`), and **compactly generated weak Hausdorff** spaces (`UCGWHSpace.{u}`, `CGWHSpace`, `CGWHCat.{u, w}`), including the $k$-closed diagonal and quotient criteria, the universal weak-Hausdorff reflector, exponential-ideal structure, symmetric Cartesian closedness of `CGWHCat`, and strict separation witnesses on `OnePoint ℚ` and `LineWithTwoOrigins`.

**Main declarations**

- `UWeakHausdorffSpace`, `WeakHausdorffSpace`, `uWeakHausdorffSpace_iff`, `weakHausdorffSpace_iff`, `IsKClosed`, `isKClosed_def`, `isKClosed_iff`, `IsClosed.isKClosed`, `isKClosed_iff_isClosed`, `IsKClosed.inter`, `IsKClosed.iInter`, `IsKClosed.sInter`, `IsKClosed.preimage`, `UCGWHSpace`, `CGWHSpace`, `uCGWHSpace_iff`, `cgwhSpace_iff`, `CGWHCat`, `CGWHCat.cgwhToCompactlyGenerated`, `CGWHCat.fullyFaithfulCgwhToCompactlyGenerated`, `CGWHCat.cgwhToTop`, `CGWHCat.isoOfHomeo`, `CGWHCat.homeoOfIso`, `CGWHCat.isoEquivHomeo`.
- `UWeakHausdorffSpace.instUWeakHausdorffSpaceOfT2Space`, `UWeakHausdorffSpace.instT1SpaceOfUWeakHausdorffSpace`, `UWeakHausdorffSpace.isClosed_range_of_continuous`, `UWeakHausdorffSpace.isClosedMap_rangeFactorization`, `UWeakHausdorffSpace.isQuotientMap_rangeFactorization`, `UWeakHausdorffSpace.compactSpace_range`, `UWeakHausdorffSpace.normalSpace_range`, `UWeakHausdorffSpace.t4Space_range`, `UWeakHausdorffSpace.t2Space_range`, `UWeakHausdorffSpace.mono`, `UWeakHausdorffSpace.of_continuous_injective`, `Topology.IsEmbedding.uWeakHausdorffSpace`, `Homeomorph.uWeakHausdorffSpace_iff`, `UWeakHausdorffSpace.instUWeakHausdorffSpaceSubtype`, `UWeakHausdorffSpace.instUWeakHausdorffSpacePi`, `UWeakHausdorffSpace.instUWeakHausdorffSpaceProd`, `UWeakHausdorffSpace.instUWeakHausdorffSpaceWithGeneratedByTopology`, `UCGWHSpace.instUCGWHSpaceWithGeneratedByTopology`, `UWeakHausdorffSpace.instUWeakHausdorffSpaceSum`, `UWeakHausdorffSpace.instUWeakHausdorffSpaceSigma`, `IsOpen.uCompactlyGeneratedSpace`, `IsClosed.uCompactlyGeneratedSpace`, `IsOpen.uCGWHSpace`, `IsClosed.uCGWHSpace`, `Topology.IsOpenEmbedding.uCGWHSpace`, `Topology.IsClosedEmbedding.uCGWHSpace`.
- `uWeakHausdorffSpace_withGeneratedByTopology_tfae`, `uWeakHausdorffSpace_withGeneratedByTopology_iff_isClosed_eq`, `uWeakHausdorffSpace_withGeneratedByTopology_iff_isKClosed_diagonal`, `isClosed_eq_forall_compHaus_iff_isKClosed_diagonal`, `uWeakHausdorffSpace_iff_isKClosed_diagonal`, `isKClosed_rel_of_uWeakHausdorffSpace_quotient`, `uWeakHausdorffSpace_quotient_of_isKClosed_rel`, `uWeakHausdorffSpace_quotient_iff_isKClosed_rel`, `weakHausdorffSetoid`, `isKClosed_weakHausdorffSetoid_rel`, `WeakHausdorffQuotient`, `WeakHausdorffQuotient.instUWeakHausdorffSpace`, `WeakHausdorffQuotient.instUCGWHSpace`, `WeakHausdorffQuotient.mk`, `WeakHausdorffQuotient.desc`, `UWeakHausdorffSpace.instUWeakHausdorffSpaceContinuousMapGeneratedBy`, `CGWHCat.toCGWH`, `CGWHCat.adj`, `CGWHCat.instReflectiveCgwhToCompactlyGenerated`, `CGWHCat.instHasLimits`, `CGWHCat.instHasColimits`, `CGWHCat.instExponentialIdealCgwhToCompactlyGenerated`, `CGWHCat.instCartesianMonoidalCategory`, `CGWHCat.instBraidedCategory`, `CGWHCat.instSymmetricCategory`, `CGWHCat.instMonoidalClosed`, `CGWHCat.instPreservesFiniteProductsReflector`, `CGWHCat.instPreservesFiniteProductsToCGWH`.
- `OnePoint.not_t2Space_rat`, `OnePoint.instSequentialSpaceOfPseudoMetrizableSpace`, `OnePoint.isClosed_of_isCompact`, `OnePoint.instUWeakHausdorffSpaceOfFirstCountableT2`, `OnePoint.instUCGWHSpaceRat`, `TopologicalSpace.LineWithTwoOrigins.not_uWeakHausdorffSpace`, `TopologicalSpace.LineWithTwoOrigins.not_weakHausdorffSpace`, `exists_nontrivial_cgwh_compact_not_t2`, `exists_nontrivial_cg_locallyHausdorff_not_weakHausdorff`.

**Literature-linked results**

- *theorem, exact match* — Weak Hausdorff spaces, k-closed sets, the category CGWH, and the left-adjoint reflector from CompactlyGenerated to CGWH via the smallest k-closed equivalence relation. (10 declarations; McCord 1969; Steenrod 1967)
- *theorem, exact match* — k-closed characterization in compactly generated spaces, CGWH non-T₂ property of OnePoint ℚ, and failure of weak Hausdorffness for the line with two origins. (6 declarations; McCord 1969; Steenrod 1967)

**Sources**: [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic Topology*; Engelking 1989, *General Topology*; [McCord 1969](https://doi.org/10.1090/s0002-9947-1969-0251719-4), *Classifying Spaces and Infinite Symmetric Products*; [Steenrod 1967](https://doi.org/10.1307/mmj/1028999711), *A convenient category of topological spaces*


