# Quasicategory

Area `PaperLib.AlgebraicTopology.Quasicategory` of DeepMind's PaperLib: 11 modules, 297 public theorems, 104 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CategoricalFibration` | 29 | Stability of Categorical Fibrations and Completeness of Quasicategories |
| `Cofinality` | 19 | Terminal/Initial Vertex Anodyneness, Anodyne Cofinality, and the Final/Initial Vertex Theorems |
| `FullSubcategory` | 15 | Reflection, Creation, and Preservation of Limits and Colimits in Full Subcategories |
| `Limit` | 40 | Mapping-Space Fibers, Trivial-Fibration Invariance, and Binary Product Limits |
| `MappingSpaceWhiskering` | 65 | Mapping Space Whiskering and Coherent Inverse Spaces in Quasicategories |
| `NaturalMarking` | 20 | Natural Markings, Fibrant Marked Simplicial Sets, and Marked Mapping Cores |
| `PointDiagram` | 16 | Point Diagrams in Quasicategories |
| `PointwiseEquivalence` | 17 | Pointwise Equivalences in Functor Quasicategories |
| `RelativeSlice` | 20 | Relative Slice Fibrations, Outer Horn Cartesianness, and Equivalences in Inner Fibrations |
| `StrictSegal` | 42 | Spines and the Grothendieck–Joyal Nerve Theorem |
| `Truncated` | 14 | Truncated Quasicategories, Coskeletality, Permanence, and Separation |

### Stability of Categorical Fibrations and Completeness of Quasicategories

`PaperLib.AlgebraicTopology.Quasicategory.CategoricalFibration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Quasicategory/CategoricalFibration.lean) · 29 public theorems · 9 definitions · 731 lines

This module establishes retract stability, opposite duality over quasicategories, cartesian fibration specialization, equivalence detection in fiber products along inner fibrations, and base change stability for Joyal's categorical fibrations, and proves completeness and filtered-colimit permanence of quasicategories alongside a topological singular-complex counterexample to naive pullback closure.

**Main declarations**

- `SSet.categoricalFibrations`, `SSet.CategoricalFibration.of_retract`, `SSet.categoricalFibration_op_iff`, `SSet.CartesianFibration.categoricalFibration`, `SSet.Edge.isEquivalence_iff_of_isPullback`, `SSet.CategoricalFibration.of_isPullback`: retract stability, opposite-duality invariance over quasicategories, cartesian-fibration specialization, equivalence detection in pullbacks along inner fibrations, and base-change stability of categorical fibrations.
- `SSet.instQuasicategoryTop`, `SSet.instQuasicategoryTensorUnit`, `SSet.Quasicategory.of_retract`, `SSet.instQuasicategoryTensor`, `SSet.instQuasicategoryProd`, `SSet.Quasicategory.of_isLimit_fan`, `SSet.instQuasicategoryPiObj`, `SSet.instQuasicategoryPullbackRight`, `SSet.instQuasicategoryPullbackLeft`, `SSet.Quasicategory.of_isColimit_filtered`, `SSet.instQuasicategoryColimitFiltered`: closure of quasicategories under terminal objects, retracts, binary and small indexed products, pullbacks along inner fibrations, and small filtered colimits.
- `SSet.singReal`, `SSet.singRealBump`, `SSet.singRealZero`, `SSet.boundaryTwoIsPullback`, `SSet.pullbackSingRealBumpIsoBoundary`, `SSet.not_quasicategory_boundary_two`, `SSet.not_quasicategory_pullback_singRealBump`: singular-complex pullback counterexample showing that `Δ[2] ×_{Sing(ℝ)} Δ[0] ≅ ∂Δ[2]` is not a quasicategory despite all three cospan vertices being quasicategories (`Sing(ℝ)` a Kan complex of continuum vertex cardinality).

**Literature-linked results**

- *theorem, exact match* — Stability of inner and categorical fibrations under retracts, opposite duality, and pullback; product/filtered-colimit closure of quasicategories; singular complex pullback counterexample. (8 declarations; Joyal 2002; Lurie 2009)

**Sources**: [Joyal 2002](https://doi.org/10.1016/s0022-4049(02)00135-4), *Quasi-categories and Kan complexes*; [Lurie 2009](https://doi.org/10.1515/9781400830558), *Higher Topos Theory*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*


### Terminal/Initial Vertex Anodyneness, Anodyne Cofinality, and the Final/Initial Vertex Theorems

`PaperLib.AlgebraicTopology.Quasicategory.Cofinality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Quasicategory/Cofinality.lean) · 19 public theorems · 3 definitions · 768 lines

Building on `PaperLib.AlgebraicTopology.Quasicategory.PointDiagram`, this module proves:

1. **Anodyneness and weak contractibility of terminal and initial vertices**: for any simplicial set `K`, if `k : K _⦋0⦌` is terminal then `SSet.const k : Δ[0] ⟶ K` is a right anodyne extension and `K` is weakly contractible; dually, if `k` is initial then `SSet.const k : Δ[0] ⟶ K` is a left anodyne extension and `K` is weakly contractible.
2. **Right and left anodyne cofinality**: for a quasicategory `C` and diagram `p : K ⟶ C`, right anodyne morphisms `f : L ⟶ K` induce trivial fibrations `coslice p ⟶ coslice (f ≫ p)` (preserving, reflecting, and lifting colimit cocones), and left anodyne morphisms `f : L ⟶ K` induce trivial fibrations `slice p ⟶ slice (f ≫ p)` (preserving, reflecting, and lifting limit cones).
3. **Final and initial vertex theorems**: if `k` is a terminal vertex of `K` then `p : K ⟶ C` admits a colimit cocone with cone point `p.app (op ⦋0⦌) k` and identity structural edge at `k`, and an arbitrary cocone of `p` is a colimit cocone iff its structural edge at `k` is an equivalence in `C`; dually for initial vertices `k` of `K` and limit cones of `p`, together with `[Nontrivial]` positive and negative witnesses on `Δ[1]`.

**Main declarations**

- `SSet.IsTerminalVertex.rightAnodyneExtensions_const`, `SSet.IsTerminalVertex.isWeaklyContractible`, `SSet.IsInitialVertex.leftAnodyneExtensions_const`, `SSet.IsInitialVertex.isWeaklyContractible`: right/left anodyneness of terminal/initial vertex inclusions and weak contractibility of arbitrary simplicial sets with a terminal or initial vertex.
- `SSet.rightAnodyneExtensions.rlp_coslice_map`, `SSet.rightAnodyneExtensions.isColimit_iff_isColimit_map`, `SSet.rightAnodyneExtensions.exists_isColimit_lift`, `SSet.leftAnodyneExtensions.rlp_slice_map`, `SSet.leftAnodyneExtensions.isLimit_iff_isLimit_map`, `SSet.leftAnodyneExtensions.exists_isLimit_lift`: right and left anodyne cofinality for colimits and limits in quasicategories.
- `SSet.coslice.edgeAt`, `SSet.IsTerminalVertex.exists_isColimit_of_diagram`, `SSet.IsTerminalVertex.isColimit_iff_isEquivalence_edgeAt`, `SSet.slice.edgeAt`, `SSet.IsInitialVertex.exists_isLimit_of_diagram`, `SSet.IsInitialVertex.isLimit_iff_isEquivalence_edgeAt`, `SSet.stdSimplex.final_and_initial_vertex_witnesses`: the final and initial vertex theorems and `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, close match* — Right/left anodyneness of terminal/initial vertex inclusions, cofinality invariance of colimits/limits, and final/initial vertex theorems. (8 declarations; Joyal 2002; Lurie 2009)

**Sources**: [Joyal 2002](https://doi.org/10.1016/s0022-4049(02)00135-4), *Quasi-categories and Kan complexes*; [Lurie 2009](https://doi.org/10.1515/9781400830558), *Higher Topos Theory*; [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of ∞-Category Theory*


### Reflection, Creation, and Preservation of Limits and Colimits in Full Subcategories

`PaperLib.AlgebraicTopology.Quasicategory.FullSubcategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Quasicategory/FullSubcategory.lean) · 15 public theorems · 4 definitions · 464 lines

For a simplicial set `C`, a vertex predicate `P : C _⦋0⦌ → Prop`, and the inclusion `ι : (C.fullEnhancedSubcategory P : SSet) ⟶ C` of the full enhanced subcategory `D` spanned by `P`, this module proves:

1. Reflection of terminal and initial vertices along `ι`.
2. Canonical isomorphisms identifying `slice p` with the full enhanced subcategory of `slice (p ≫ ι)` on cones with cone point in `P`, and `coslice p` with the full enhanced subcategory of `coslice (p ≫ ι)` on cocones with cone point in `P`, together with unconditional reflection of limit cones and colimit cocones along `ι`.
3. Creation of limit cones and colimit cocones whose ambient cone point lies in `P`, automatic membership in `P` of all limit/colimit cone points when `P` is replete and one such cone point lies in `P`, and preservation-and-reflection (`iff`) of limits and colimits in quasicategories, complemented by a `[Nontrivial]` sharpness witness on `Δ[1]`.

**Main declarations**

- `SSet.IsTerminalVertex.fullEnhancedSubcategory`, `SSet.IsInitialVertex.fullEnhancedSubcategory`: reflection of terminal and initial vertices in full enhanced subcategories.
- `SSet.slice.fullEnhancedSubcategoryIso`, `SSet.slice.isLimit_of_isLimit_map_fullEnhancedSubcategory_ι`, `SSet.slice.conePoint_mem_of_isLimit_of_isReplete`, `SSet.slice.exists_isLimit_of_isLimit_comp_fullEnhancedSubcategory_ι`, `SSet.slice.isLimit_iff_isLimit_map_fullEnhancedSubcategory_ι`: slice identification and reflection, creation, and preservation of limits in full enhanced subcategories.
- `SSet.coslice.fullEnhancedSubcategoryIso`, `SSet.coslice.isColimit_of_isColimit_map_fullEnhancedSubcategory_ι`, `SSet.coslice.conePoint_mem_of_isColimit_of_isReplete`, `SSet.coslice.exists_isColimit_of_isColimit_comp_fullEnhancedSubcategory_ι`, `SSet.coslice.isColimit_iff_isColimit_map_fullEnhancedSubcategory_ι`: coslice identification and reflection, creation, and preservation of colimits in full enhanced subcategories.
- `SSet.fullSubcategory_replete_outside_limit_witness`: `[Nontrivial]` sharpness witness on `Δ[1]`.

**Literature-linked results**

- *theorem, close match* — Reflection and creation of limits and colimits along full subcategory inclusions under cone-point closure. (6 declarations; Lurie 2009; Riehl & Verity 2022)

**Sources**: [Lurie 2009](https://doi.org/10.1515/9781400830558), *Higher Topos Theory*; [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of ∞-Category Theory*


### Mapping-Space Fibers, Trivial-Fibration Invariance, and Binary Product Limits

`PaperLib.AlgebraicTopology.Quasicategory.Limit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Quasicategory/Limit.lean) · 40 public theorems · 13 definitions · 853 lines

This module identifies right and left mapping spaces of simplicial sets with slice and coslice projection fibers, proves the 3-way contractibility equivalence for Kan complexes and the contractibility of mapping spaces into terminal vertices and out of initial vertices, and establishes trivial-fibration invariance and binary product decompositions for terminal/initial vertices and limits/colimits.

**Main declarations**

- `SSet.rightMappingSpace.fiberSliceIso`, `SSet.leftMappingSpace.fiberCosliceIso`: canonical isomorphisms identifying `X.rightMappingSpace x y` with `SSet.fiber (slice.π (SSet.const y)) x` and `X.leftMappingSpace x y` with `SSet.fiber (coslice.π (SSet.const x)) y`.
- `SSet.nonempty_shrinking_to_stdSimplex_zero_iff`, `SSet.rlp_monomorphisms_to_stdSimplex_zero_iff_nonempty_shrinking`, `SSet.nonempty_shrinking_to_stdSimplex_zero_iff_isWeaklyContractible`, `SSet.rlp_monomorphisms_to_stdSimplex_zero_iff_isWeaklyContractible`, `SSet.contractible_kanComplex_tfae`: 3-way contractibility TFAE for Kan complexes.
- `SSet.IsTerminalVertex.rlp_monomorphisms_rightMappingSpace`, `SSet.IsTerminalVertex.kanComplex_rightMappingSpace`, `SSet.IsTerminalVertex.isWeaklyContractible_rightMappingSpace`, `SSet.IsInitialVertex.rlp_monomorphisms_leftMappingSpace`, `SSet.IsInitialVertex.kanComplex_leftMappingSpace`, `SSet.IsInitialVertex.isWeaklyContractible_leftMappingSpace`: contractibility and Kan-complex structure of mapping spaces into terminal vertices and out of initial vertices.
- `SSet.isTerminalVertex_map_iff_of_rlp_monomorphisms`, `SSet.exists_isTerminalVertex_lift_of_rlp_monomorphisms`, `SSet.isInitialVertex_map_iff_of_rlp_monomorphisms`, `SSet.exists_isInitialVertex_lift_of_rlp_monomorphisms`, `SSet.isTerminalVertex_tensor_iff`, `SSet.isInitialVertex_tensor_iff`, `SSet.slice.prodIso`, `SSet.slice.isLimit_lift_iff`, `SSet.coslice.prodIso`, `SSet.coslice.isColimit_lift_iff`: trivial-fibration invariance/lifting and binary product decompositions of slices, coslices, limits, and colimits.

**Literature-linked results**

- *theorem, close match* — Contractible Kan complex TFAE, contractibility of mapping spaces into terminal / out of initial vertices, trivial fibration invariance, and product limits/colimits. (6 declarations; Joyal 2002; Lurie 2009)

**Sources**: [Joyal 2002](https://doi.org/10.1016/s0022-4049(02)00135-4), *Quasi-categories and Kan complexes*; [Lurie 2009](https://doi.org/10.1515/9781400830558), *Higher Topos Theory*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*


### Mapping Space Whiskering and Coherent Inverse Spaces in Quasicategories

`PaperLib.AlgebraicTopology.Quasicategory.MappingSpaceWhiskering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Quasicategory/MappingSpaceWhiskering.lean) · 65 public theorems · 32 definitions · 1,422 lines

This module develops two general homotopy-coherent infrastructure packages for quasicategories and Kan complexes in `SSet`:

1. **Anodyne precomposition trivial Kan fibrations and coherent inverse-data spaces**:
- `SSet.rlp_monomorphisms_fromPreimage_of_rlp`, `SSet.rlp_monomorphisms_fiber_to_stdSimplex_zero`, `SSet.kanComplex_fiber_of_rlp_monomorphisms`, `SSet.isWeaklyContractible_fiber_of_rlp_monomorphisms`: fibers of trivial Kan fibrations over any vertex are weakly contractible Kan complexes.
- `SSet.rlp_monomorphisms_pre_app_of_anodyne`, `SSet.rlp_monomorphisms_pre_horn_ι_app`, `SSet.isWeaklyContractible_fiber_pre_app_of_anodyne`: precomposition on internal homs into a Kan complex along any anodyne extension is a trivial Kan fibration with weakly contractible fibers.
- `SSet.eqSpace`, `SSet.adjSpace`, `SSet.adjSpaceProj`, `SSet.invDataSpace`: for any quasicategory `C`, the space `eqSpace C = (ihom Δ[1]).obj (C.core : SSet)` of equivalences and the inverse-data fibration `adjSpaceProj C : adjSpace C ⟶ eqSpace C`, together with proofs that `adjSpaceProj C` is a trivial Kan fibration and that each fiber `invDataSpace C v` is a weakly contractible Kan complex.
- `SSet.coherentAdjSpace`, `SSet.coherentAdjSpaceProj`, `SSet.coherentInvDataSpace`: coherent single-inverse refinement obtained from the two-step anodyne cobase change along `Λ[2, 0] ↪ Δ[2]` and `Λ[3, 0] ↪ Δ[3]`, whose vertices over any equivalence edge `f` carry a single shared inverse edge `g` together with both composition structures `Edge.InvStruct f`.
2. **Simplicial pre-composition, post-composition, and whiskering on right mapping spaces**:
- `SSet.RightFibration.fiberPullback`: contravariant simplicial transport of fibers `(fiber q x)` to `(fiber q x')` along any edge `a : B.Edge x' x` for a right fibration `q : P ⟶ B`.
- `SSet.rightMappingSpace.postcomp`, `SSet.rightMappingSpace.precomp`, `SSet.rightMappingSpace.whisker`: simplicial post-composition, pre-composition, and two-sided whiskering morphisms on `C.rightMappingSpace x y` in a quasicategory `C`, normalized to `𝟙` on identity edges, commuting with all simplicial face and degeneracy operators, lifting composition triangles `Edge.CompStruct` on vertices, and inducing composition in `C.HomotopyCategory` on connected components `π₀`.

**Public declarations** (extracted from source; the module docstring lists none)

`rlp_monomorphisms_fromPreimage_of_rlp`, `rlp_monomorphisms_fiber_to_stdSimplex_zero`, `kanComplex_fiber_of_rlp_monomorphisms`, `isWeaklyContractible_fiber_of_rlp_monomorphisms`, `nonempty_fiber_obj₀_of_rlp_monomorphisms`, `rlp_monomorphisms_pre_app_of_anodyne`, `rlp_monomorphisms_pre_horn_ι_app`, `isSplitEpi_pre_app_of_anodyne`, `isWeaklyContractible_fiber_pre_app_of_anodyne`, `eqSpace`, `eqSpace_def`, `coreSimplexOfIsEquivalence`, `coreSimplexOfIsEquivalence_def`, `eqSpaceVertex`, `eqSpaceVertex_def`, `leftInvHornCollapse`, `rightInvHornCollapse`, `leftInvHornMap`, `leftInvHornMap_def`, `rightInvHornMap`, `rightInvHornMap_def`, `halfInvSpaceLeft`, `halfInvSpaceLeft_def`, `halfInvSpaceLeftProj`, `halfInvSpaceLeftProj_def`, `halfInvSpaceRight`, `halfInvSpaceRight_def`, `halfInvSpaceRightProj`, `halfInvSpaceRightProj_def`, `adjSpace`, `adjSpace_def`, `adjSpaceProj`, `adjSpaceProj_def`, `invDataSpace`, `invDataSpace_def`, `rlp_monomorphisms_halfInvSpaceLeftProj`, `rlp_monomorphisms_halfInvSpaceRightProj`, `rlp_monomorphisms_adjSpaceProj`, `isWeaklyContractible_invDataSpace`, `isWeaklyContractible_invDataSpace_eqSpaceVertex` …

**Literature-linked results**

- *theorem, close match* — Anodyne precomposition trivial fibrations, contractibility of coherent inverse spaces, and whiskering compatibility with homotopy-category pi_0. (6 declarations; Joyal 2002; Lurie 2009)

**Sources**: [Joyal 2002](https://doi.org/10.1016/s0022-4049(02)00135-4), *Quasi-categories and Kan complexes*; [Lurie 2009](https://doi.org/10.1515/9781400830558), *Higher Topos Theory*; [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of ∞-Category Theory*


### Natural Markings, Fibrant Marked Simplicial Sets, and Marked Mapping Cores

`PaperLib.AlgebraicTopology.Quasicategory.NaturalMarking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Quasicategory/NaturalMarking.lean) · 20 public theorems · 7 definitions · 575 lines

This module defines the natural marking functor `X ↦ X♮` on simplicial sets, characterizes fibrant objects in `TauCeti.MarkedSSet` with respect to `markedAnodyneExtensions`, and identifies the sharp marked mapping space `Map♯(K♭, C♮)` with the maximal Kan core `(Fun(K, C))≃`.

**Main declarations**

- `TauCeti.MarkedSSet.naturalMarking`, `TauCeti.MarkedSSet.mem_naturalMarking_marked_iff`, `TauCeti.MarkedSSet.naturalMarking_obj_of_kanComplex`, `TauCeti.MarkedSSet.flatToNaturalMarking`, `TauCeti.MarkedSSet.naturalMarkingToSharp`, `TauCeti.MarkedSSet.rlp_markedAnodyneExtensions_toUnit_iff`: natural marking functor and characterization of fibrant edge-marked simplicial sets.
- `TauCeti.MarkedSSet.mapFlatFlatIso`, `TauCeti.MarkedSSet.ihomObjEquiv_mapFlatFlatIso_hom_app`, `TauCeti.MarkedSSet.mapFlat_objEquiv_mapFlatFlatIso_inv_app`, `TauCeti.MarkedSSet.range_mapSharpToMapFlat_comp_mapFlatFlatIso`, `TauCeti.MarkedSSet.mapSharpFlatNaturalIsoCore`, `TauCeti.MarkedSSet.instKanComplexMapSharpFlatNatural`: marked mapping-space isomorphisms with `Fun(K, Y)` and `(Fun(K, C))≃`, and the resulting `KanComplex` instance.
- `TauCeti.MarkedSSet.fibrant_naturalMarking_and_not_fibrant_sharp_stdSimplex_one`, `TauCeti.MarkedSSet.fibrant_naturalMarking_and_not_fibrant_flat_coherentIso`: separating witnesses for fibrant markings on `Δ[1]` and `coherentIso`.

**Literature-linked results**

- *theorem, exact match* — Characterization of fibrant marked simplicial sets X^natural against marked anodyne extensions and identification Map^sharp(K^flat, C^natural) ~= Fun(K, C)^core. (5 declarations; Lurie 2009)

**Sources**: [Lurie 2009](https://doi.org/10.1515/9781400830558), *Higher Topos Theory*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*


### Point Diagrams in Quasicategories

`PaperLib.AlgebraicTopology.Quasicategory.PointDiagram` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Quasicategory/PointDiagram.lean) · 16 public theorems · 10 definitions · 729 lines

For an arbitrary simplicial set `C` and vertex `x : C _⦋0⦌`, this module constructs explicit equivalences identifying the cones `(slice (SSet.const x)) _⦋0⦌` over the point diagram `SSet.const x : Δ[0] ⟶ C` with `{e : C _⦋1⦌ // C.δ 0 e = x}` and `(y : C _⦋0⦌) × C.Edge y x`, and dually identifying the cocones `(coslice (SSet.const x)) _⦋0⦌` with `{e : C _⦋1⦌ // C.δ 1 e = x}` and `(y : C _⦋0⦌) × C.Edge x y`. When `C` is a quasicategory, a cone (respectively, cocone) over `SSet.const x` is a limit cone (respectively, colimit cocone) if and only if its structural edge is an equivalence in `C`; in particular, the identity cone `slice.idCone x` and identity cocone `coslice.idCocone x` (`s₀(x)`) are a limit cone and colimit cocone.

**Main declarations**

- `SSet.slice.constObj₀SubtypeEquiv`, `SSet.slice.constObj₀Equiv`, `SSet.slice.idCone`, `SSet.slice.isLimit_const_iff`, `SSet.slice.isLimit_idCone`: vertex equivalences and limit-cone characterization for point diagrams `SSet.const x : Δ[0] ⟶ C`.
- `SSet.coslice.constObj₀SubtypeEquiv`, `SSet.coslice.constObj₀Equiv`, `SSet.coslice.idCocone`, `SSet.coslice.isColimit_const_iff`, `SSet.coslice.isColimit_idCocone`: vertex equivalences and colimit-cocone characterization for point diagrams `SSet.const x : Δ[0] ⟶ C`.

**Literature-linked results**

- *theorem, close match* — Equivalence characterization of limit cones and colimit cocones over point diagrams. (4 declarations; Joyal 2002; Lurie 2009)

**Sources**: [Joyal 2002](https://doi.org/10.1016/s0022-4049(02)00135-4), *Quasi-categories and Kan complexes*; [Lurie 2009](https://doi.org/10.1515/9781400830558), *Higher Topos Theory*


### Pointwise Equivalences in Functor Quasicategories

`PaperLib.AlgebraicTopology.Quasicategory.PointwiseEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Quasicategory/PointwiseEquivalence.lean) · 17 public theorems · 2 definitions · 796 lines

For any simplicial set `K` and quasicategory `C`, the internal hom `(ihom K).obj C` is the functor quasicategory `Fun(K, C)` whose vertices are simplicial maps `K ⟶ C` and whose edges are natural transformations `K ⊗ Δ[1] ⟶ C`. This module develops the evaluation API at vertices of `K` and proves Joyal's pointwise equivalence theorem for `Fun(K, C)`.

**Main declarations**

- `SSet.lift_app_apply`, `SSet.evalAt_app_zero`, `SSet.evalAt_app_zero_ihomObj₀Equiv_symm`, `SSet.evalAt_app_one`, `SSet.evalAt_app_one_ihomObjEquiv_symm`, `SSet.Edge.map_evalAt_edge`, `SSet.ihomHoFunctor_obj_mk_obj_mk_eq_evalAt`, `SSet.ihomHoFunctor_map_homMk_app_eq_evalAt`: cartesian product lift evaluation and vertex, `1`-simplex, edge, and homotopy-category evaluation API for `SSet.evalAt`.
- `SSet.Edge.isEquivalence_ihom_iff`, `SSet.Edge.isEquivalence_pi_iff`, `SSet.evalPi`, `SSet.evalPi_def`, `SSet.evalPi_π`, `SSet.instIsConservativeEvalPi`, `SSet.isIso_ihomHoFunctor_map_iff`, `SSet.QCat.isIso_iff_forall_isIso_homotopyCategoryFunctor_map_app`, `SSet.QCat.isIso_iff_isIso_homotopyCategoryFunctor_map`: Joyal's pointwise equivalence theorem, conservativity of `evalPi`, and pointwise invertibility of `2`-morphisms in `QCat`.
- `SSet.ihom_nontrivial_obj_zero`, `SSet.exists_nonDegenerate_isEquivalence_ihom_stdSimplex_one`, `SSet.exists_not_isEquivalence_ihom_stdSimplex_one`: `[Nontrivial]` positive and negative witnesses for `SSet.Edge.isEquivalence_ihom_iff`.

**Literature-linked results**

- *theorem, exact match* — Joyal's theorem: an edge (natural transformation) in Fun(K, C) is an equivalence iff each component is an equivalence in C. (4 declarations; Joyal 2002; Riehl & Verity 2015)

**Sources**: [Joyal 2002](https://doi.org/10.1016/s0022-4049(02)00135-4), *Quasi-categories and Kan complexes*; [Lurie 2009](https://doi.org/10.1515/9781400830558), *Higher Topos Theory*; [Riehl & Verity 2015](https://doi.org/10.1016/j.aim.2015.04.021), *The 2-category theory of quasi-categories*


### Relative Slice Fibrations, Outer Horn Cartesianness, and Equivalences in Inner Fibrations

`PaperLib.AlgebraicTopology.Quasicategory.RelativeSlice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Quasicategory/RelativeSlice.lean) · 20 public theorems · 4 definitions · 953 lines

This module develops Joyal's relative slice and coslice fibration theorem for inner fibrations of simplicial sets, characterizes cartesian and cocartesian edges along arbitrary simplicial maps by lifting against special initial and final outer horns, and proves that equivalences in the total space of an inner fibration over a quasicategory are both cartesian and cocartesian (and coincide with cartesian and cocartesian edges over base equivalences).

**Main declarations**

- `SSet.coslice.rlp_restrictionMap_horn_ι`, `SSet.coslice.hasLiftingProperty_restrictionMap_horn_ι`, `SSet.slice.rightFibration_restrictionMap`, `SSet.slice.rightFibration_pullbackLift_π`, `SSet.coslice.leftFibration_restrictionMap`, `SSet.coslice.leftFibration_pullbackLift_π`: Joyal's relative coslice trivial-fibration lemma and relative slice/coslice right and left fibrations for inner fibrations.
- `SSet.Edge.isCocartesian_iff_hornFilling_zero`, `SSet.Edge.isCartesian_iff_hornFilling_last`: special initial and final outer horn characterizations of cocartesian and cartesian edges along arbitrary morphisms of simplicial sets.
- `SSet.InnerFibration.hornFilling_zero_of_isEquivalence`, `SSet.InnerFibration.hornFilling_last_of_isEquivalence`, `SSet.Edge.IsEquivalence.isCocartesian`, `SSet.Edge.IsEquivalence.isCartesian`, `SSet.Edge.isEquivalence_tfae_of_isEquivalence_map`: equivalences in inner fibrations over quasicategories are both cartesian and cocartesian, and coincide with cartesian and cocartesian edges over equivalences in the base.

**Literature-linked results**

- *theorem, exact match* — Right/left fibration theorem for relative slices/coslices over inner fibrations and special outer-horn characterizations of cartesian/cocartesian edges. (7 declarations; Joyal 2002; Lurie 2009)

**Sources**: [Joyal 2002](https://doi.org/10.1016/s0022-4049(02)00135-4), *Quasi-categories and Kan complexes*; [Lurie 2009](https://doi.org/10.1515/9781400830558), *Higher Topos Theory*


### Spines and the Grothendieck–Joyal Nerve Theorem

`PaperLib.AlgebraicTopology.Quasicategory.StrictSegal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Quasicategory/StrictSegal.lean) · 42 public theorems · 19 definitions · 1,072 lines

Spine subcomplexes `sp[n] ⊆ Δ[n]`, Joyal's inner-anodyne spine theorem, and the six-way Grothendieck–Joyal characterization of strict Segal simplicial sets and nerves of small categories.

**Main declarations**

- `SSet.stdSimplex.spineSubcomplex`, `SSet.stdSimplex.spineSubcomplexHomEquiv`, `SSet.stdSimplex.spine_yonedaEquiv_eq_spineSubcomplexHomEquiv`: `sp[n] ⊆ Δ[n]` and path bijection.
- `SSet.stdSimplex.innerAnodyneExtensions_spineSubcomplex_ι`, `SSet.stdSimplex.hasLiftingProperty_spineSubcomplex_ι`: Joyal's spine theorem.
- `SSet.isStrictSegal_tfae`: 6-way Grothendieck–Joyal nerve `TFAE`, pairwise `iff`s, and witnesses.

**Literature-linked results**

- *theorem, exact match* — Inner-anodyneness of spine inclusions and the Grothendieck-Joyal characterization of strict Segal sets / nerves of categories. (5 declarations; Joyal 2002)

**Sources**: [Joyal 2002](https://doi.org/10.1016/s0022-4049(02)00135-4), *Quasi-categories and Kan complexes*; [Segal 1974](https://doi.org/10.1016/0040-9383(74)90022-6), *Categories and cohomology theories*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*


### Truncated Quasicategories, Coskeletality, Permanence, and Separation

`PaperLib.AlgebraicTopology.Quasicategory.Truncated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Quasicategory/Truncated.lean) · 14 public theorems · 1 definitions · 764 lines

This module develops the theory of `n`-truncated quasicategories (`PaperLib.SSet.IsTruncatedQuasicategory X n`), defined as quasicategories in which every inner horn `Λ[m, i] ⟶ X` (`0 < i < Fin.last m`) of dimension `m > n` admits a unique filler `Δ[m] ⟶ X`. For `n ≥ 1`, this coincides with Lurie's notion of an `n`-category (HTT Definition 2.3.4.1), since unique boundary extensions for `m > n + 1` follow automatically (`PaperLib.SSet.IsTruncatedQuasicategory.isCoskeletal`). At `n = 0`, omitting the unique boundary-extension condition causes `0`-truncated quasicategories to collapse to `1`-truncated quasicategories (strict Segal simplicial sets) rather than `(0, 1)`-categories (preorders).

**Main definitions**

- `PaperLib.SSet.IsTruncatedQuasicategory`, `PaperLib.SSet.IsTruncatedQuasicategory.existsUnique_hornFilling`, `PaperLib.SSet.isTruncatedQuasicategory_iff`: `n`-truncated quasicategories and their defining characterization.

**Main results**

- `PaperLib.SSet.IsTruncatedQuasicategory.hom_ext_of_innerHorn`, `PaperLib.SSet.IsTruncatedQuasicategory.of_iso`, `PaperLib.SSet.isTruncatedQuasicategory_iff_of_iso`: inner-horn extensionality and isomorphism invariance.
- `PaperLib.SSet.IsTruncatedQuasicategory.mono`, `PaperLib.SSet.isTruncatedQuasicategory_zero_iff_one`, `PaperLib.SSet.isTruncatedQuasicategory_zero_iff_isStrictSegal`, `PaperLib.SSet.isTruncatedQuasicategory_one_iff_isStrictSegal`, `PaperLib.SSet.IsTruncatedQuasicategory.of_isStrictSegal`, `PaperLib.SSet.instIsTruncatedQuasicategoryNerve`: monotonicity, collapse at `n = 0, 1`, and nerves of categories.
- `PaperLib.SSet.IsTruncatedQuasicategory.isCoskeletal`, `PaperLib.SSet.not_isCoskeletal_one_nerve_ulift_walkingParallelPair`: `(n + 1)`-coskeletality for `1 ≤ n` and sharpness at `n = 0`.
- `PaperLib.SSet.instIsTruncatedQuasicategoryOp`, `PaperLib.SSet.isTruncatedQuasicategory_op_iff`, `PaperLib.SSet.instIsTruncatedQuasicategoryCore`, `PaperLib.SSet.instIsTruncatedQuasicategoryFullEnhancedSubcategory`, `PaperLib.SSet.instIsTruncatedQuasicategoryTensor`, `PaperLib.SSet.instIsTruncatedQuasicategoryProd`, `PaperLib.SSet.instIsTruncatedQuasicategoryIhom`: permanence properties.
- `PaperLib.SSet.not_isTruncatedQuasicategory_one_singReal`, `PaperLib.SSet.not_isTruncatedQuasicategory_zero_singReal`: separation on `SSet.singReal`.

**Sources**: [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of ∞-Category Theory*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Moss 2020](https://doi.org/10.1007/s40062-019-00247-y), *Another approach to the Kan-Quillen model structure*


