# Graph Of Groups

Area `PaperLib.GroupTheory.GraphOfGroups` of DeepMind's PaperLib: 8 modules, 421 public theorems, 126 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BassSerreTree` | 63 | The Bass–Serre Universal Covering Tree of a Graph of Groups |
| `FundamentalGroupoid` | 62 | Higgins's Fundamental Groupoid and Serre's Spanning-Tree Presentation Isomorphism |
| `GeneralizedBaumslagSolitar` | 25 | Generalized Baumslag–Solitar Groups and Kropholler's Theorem |
| `Morphism` | 85 | Morphisms, Topological Retractions, and Abelianization of Graphs of Groups |
| `NormalForm` | 88 | Higgins's Coset Normal Form for Graphs of Groups |
| `QuotientTree` | 62 | Inversion-Free Actions on Serre Graphs and Serre's Quotient-Tree Structure Theorem |
| `ReducedPath` | 29 | Alternating Words, Serre's Reduced Path Theorem, and Subgroup Injectivity |
| `TorsionFree` | 7 | Torsion-Free Closure for Semidirect Products, HNN Extensions, and Amalgamated Products |

### The Bass–Serre Universal Covering Tree of a Graph of Groups

`PaperLib.GroupTheory.GraphOfGroups.BassSerreTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GraphOfGroups/BassSerreTree.lean) · 63 public theorems · 20 definitions · 1,066 lines

For an arbitrary graph of groups `𝔸 : GraphOfGroups.{u, v, w, x} Γ` over a Serre graph `Γ` and base vertex `a : Γ.V` (allowing loops, parallel edges, disconnected graphs, and arbitrary universes), this module constructs the path-model universal covering Bass–Serre graph `𝔸.bassSerreGraph a`, proves unconditionally that it is a Serre tree, establishes the inversion-free `π₁(𝔸, a)`-action (`𝔸.bassSerreGTree a : GTree (π₁ 𝔸 a)`) with vertex/dart stabilizer formulas and `bassSerreProj` fiber orbits, and proves Serre's fixed-point theorem for finite groups on trees together with its finite-subgroup and torsion corollaries in both `π₁(𝔸, a)` and `π₁(𝔸, T.darts)`.

**Main declarations**

- `TauCeti.GraphOfGroups.pathCosetSetoid`, `TauCeti.GraphOfGroups.BassSerreVertex`, `TauCeti.GraphOfGroups.BassSerreDart`, `TauCeti.GraphOfGroups.bassSerreGraph`, `TauCeti.GraphOfGroups.bassSerreVertexMk`, `TauCeti.GraphOfGroups.bassSerreDartMk`, `TauCeti.GraphOfGroups.bassSerreBaseVertex`, `TauCeti.GraphOfGroups.bassSerreProj`
- `TauCeti.GraphOfGroups.bassSerreVertexEquivNormalTail`, `TauCeti.GraphOfGroups.bassSerreGraph_connected`, `TauCeti.GraphOfGroups.bassSerreGraph_isAcyclic`, `TauCeti.GraphOfGroups.bassSerreGraph_isTree`
- `TauCeti.GraphOfGroups.instMulActionBassSerreVertex`, `TauCeti.GraphOfGroups.instMulActionBassSerreDart`, `TauCeti.GraphOfGroups.bassSerreToAut`, `TauCeti.GraphOfGroups.bassSerre_no_inversion`, `TauCeti.GraphOfGroups.bassSerreGTree`
- `TauCeti.GraphOfGroups.stabilizer_bassSerreVertexMk`, `TauCeti.GraphOfGroups.stabilizerVertexEquiv`, `TauCeti.GraphOfGroups.stabilizer_bassSerreDartMk`, `TauCeti.GraphOfGroups.stabilizerDartEquiv`, `TauCeti.GraphOfGroups.orbit_bassSerreVertex_eq_iff`, `TauCeti.GraphOfGroups.orbit_bassSerreDart_eq_iff`
- `TauCeti.SerreGraph.IsTree.exists_fixed_vertex_of_finite`, `TauCeti.GraphOfGroups.π₁.exists_le_range_vertexHom_of_finite`, `TauCeti.GraphOfGroups.π₁.exists_injective_to_vertexGroup_of_finite`, `TauCeti.GraphOfGroups.π₁.isOfFinOrder_iff`, `TauCeti.GraphOfGroups.π₁.isMulTorsionFree_of_vertexGroup`, `TauCeti.GraphOfGroups.π₁Tree.of_injective`, `TauCeti.GraphOfGroups.π₁Tree.exists_conj_le_range_of_of_finite`, `TauCeti.GraphOfGroups.π₁Tree.isOfFinOrder_iff`, `TauCeti.GraphOfGroups.π₁Tree.isMulTorsionFree_of_vertexGroup`

**Literature-linked results**

- *theorem, exact match* — Serre's fixed-point theorem for finite subgroups of π₁(𝔸) (conjugacy into vertex groups) and torsion-freeness when all vertex groups are torsion-free. (5 declarations; Serre 1980; Bass 1993)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Meier 2008](https://doi.org/10.1017/cbo9781139167505), *Groups, Graphs and Trees*; [Bass 1993](https://doi.org/10.1016/0022-4049(93)90085-8), *Covering theory for graphs of groups*


### Higgins's Fundamental Groupoid and Serre's Spanning-Tree Presentation Isomorphism

`PaperLib.GroupTheory.GraphOfGroups.FundamentalGroupoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GraphOfGroups/FundamentalGroupoid.lean) · 62 public theorems · 14 definitions · 981 lines

For a graph of groups `𝔸` over a Serre graph `Γ`, this module constructs Higgins's fundamental groupoid `TauCeti.GraphOfGroups.FundamentalGroupoid 𝔸`, establishes the change-of-basepoint isomorphisms between the path fundamental groups `π₁(𝔸, a)` along `𝔸`-paths and Serre-graph paths, and proves Serre's spanning-tree isomorphism `π₁(𝔸, a) ≃* π₁(𝔸, T)` for any spanning tree `T` of `Γ` and base vertex `a`.

**Main declarations**

- `TauCeti.GraphOfGroups.Path.ofGraphPath`, `TauCeti.GraphOfGroups.Path.Homotopic.of_graphHomotopic`
- `TauCeti.GraphOfGroups.FundamentalGroupoid`, `TauCeti.GraphOfGroups.FundamentalGroupoid.quotMk`, `TauCeti.GraphOfGroups.FundamentalGroupoid.vertexArrow`, `TauCeti.GraphOfGroups.FundamentalGroupoid.dartArrow`, `TauCeti.GraphOfGroups.FundamentalGroupoid.endMulOpEquiv`, `TauCeti.GraphOfGroups.FundamentalGroupoid.endEquiv`
- `TauCeti.GraphOfGroups.π₁.conjPathEquiv`, `TauCeti.GraphOfGroups.π₁.nonempty_mulEquiv_of_path`, `TauCeti.GraphOfGroups.π₁.nonempty_mulEquiv_of_preconnected`
- `TauCeti.SerreGraph.SpanningTree.fromπ₁Tree`, `TauCeti.SerreGraph.SpanningTree.π₁Equivπ₁Tree`, `TauCeti.SerreGraph.SpanningTree.π₁TreeEquiv`

**Literature-linked results**

- *theorem, exact match* — Compatibility of Serre's isomorphism π₁(𝔸, a) ≃ π₁(𝔸, T) with vertex inclusions and non-tree edge generators. (3 declarations; Higgins 1976; Serre 1980)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Higgins 1976](https://doi.org/10.1112/jlms/s2-13.1.145), *The Fundamental Groupoid of a Graph of Groups*


### Generalized Baumslag–Solitar Groups and Kropholler's Theorem

`PaperLib.GroupTheory.GraphOfGroups.GeneralizedBaumslagSolitar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GraphOfGroups/GeneralizedBaumslagSolitar.lean) · 25 public theorems · 6 definitions · 627 lines

This module defines generalized Baumslag–Solitar (GBS) graphs of groups and GBS groups over Serre graphs, constructs the one-dimensional rational affine group `Group.AffOneRat` via `TauCeti.affineAction ℚ` and `TauCeti.AffineGroup ℚ`, proves Kropholler's theorem that every GBS group is free-by-metabelian, and realizes classical Baumslag–Solitar groups `BaumslagSolitar m n` ($m, n \neq 0$) together with concrete positive and negative witnesses.

**Main declarations**

- `TauCeti.GraphOfGroups.IsGBS`, `TauCeti.GraphOfGroups.isGBS_def`, `TauCeti.GraphOfGroups.isGBS_iff`, `TauCeti.GraphOfGroups.IsGBS.isMulTorsionFree_vertexGroup`, `TauCeti.GraphOfGroups.IsGBS.isMulTorsionFree_π₁Tree`: GBS graphs of groups and torsion-freeness of their fundamental groups.
- `Group.IsGeneralizedBaumslagSolitar`, `Group.isGeneralizedBaumslagSolitar_def`, `Group.isGeneralizedBaumslagSolitar_iff`, `Group.IsGeneralizedBaumslagSolitar.congr`, `Group.isGeneralizedBaumslagSolitar_congr`, `Group.IsGeneralizedBaumslagSolitar.isMulTorsionFree`: GBS groups, isomorphism invariance, and torsion-freeness.
- `Group.affOneRatScaleAction`, `Group.affOneRatScaleAction_def`, `Group.affOneRatScaleAction_apply_toAdd`, `Group.affOneRatScaleAction_apply_ofAdd`, `Group.AffOneRat`, `Group.affOneRatEquivAffineGroup`, `Group.derivedSeries_two_affOneRat`, `Group.instIsSolvableAffOneRat`: the rational affine group $\mathrm{Aff}_1(\mathbb{Q}) = \mathbb{Q} \rtimes \mathbb{Q}^\times$ and its metabelian solvability.
- `TauCeti.GraphOfGroups.IsGBS.exists_hom_affOneRat_injective_vertex`, `TauCeti.GraphOfGroups.IsGBS.exists_free_ker_metabelian_quotient`, `Group.IsGeneralizedBaumslagSolitar.exists_free_normal_metabelian_quotient`: Kropholler's rational affine representation and free-by-metabelian theorem.
- `BaumslagSolitar.isGeneralizedBaumslagSolitar`, `Group.isGeneralizedBaumslagSolitar_multiplicative_int`, `Group.isGeneralizedBaumslagSolitar_baumslagSolitar_two_three`, `Group.not_isGeneralizedBaumslagSolitar_multiplicative_zmod_two`: realization of `BaumslagSolitar m n` ($m, n \neq 0$) and `[Nontrivial]` positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Kropholler's theorem: existence of a homomorphism to Aff₁(ℚ) injective on vertex groups, giving a free normal subgroup with metabelian quotient. (5 declarations; Kropholler 1990)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Kropholler 1990](https://doi.org/10.1007/bf02566625), *Baumslag-Solitar groups and some other groups of cohomological dimension two*


### Morphisms, Topological Retractions, and Abelianization of Graphs of Groups

`PaperLib.GroupTheory.GraphOfGroups.Morphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GraphOfGroups/Morphism.lean) · 85 public theorems · 19 definitions · 1,038 lines

This module develops orientations of arbitrary Serre graphs, strict morphisms of graphs of groups (`TauCeti.GraphOfGroups.StrictHom`) and their induced homomorphisms on paths and fundamental groups, the canonical topological retraction onto the free group of non-tree oriented edges with its normal-closure kernel theorem, and the Mayer–Vietoris abelianization splitting of `TauCeti.GraphOfGroups.π₁Tree`.

**Main declarations**

- `TauCeti.SerreGraph.exists_isOrientation`, `TauCeti.SerreGraph.IsOrientation.rev_image`, `TauCeti.SerreGraph.IsOrientation.revEquivCompl`, `TauCeti.SerreGraph.IsOrientation.compl_rev`, `TauCeti.SerreGraph.IsOrientation.geomEdgeEquiv`, `TauCeti.SerreGraph.segment_isOrientation`: orientations and geometric-edge equivalences
- `TauCeti.SerreGraph.Hom.mapGeomEdge`, `TauCeti.GraphOfGroups.StrictHom`, `TauCeti.GraphOfGroups.StrictHom.comm_α`, `TauCeti.GraphOfGroups.StrictHom.id`, `TauCeti.GraphOfGroups.StrictHom.comp`, `TauCeti.GraphOfGroups.StrictHom.mapLetter`, `TauCeti.GraphOfGroups.StrictHom.mapPath`, `TauCeti.GraphOfGroups.StrictHom.homotopic_mapPath`, `TauCeti.GraphOfGroups.StrictHom.mapπ₁`, `TauCeti.GraphOfGroups.StrictHom.mapπ₁Tree`: morphisms and functoriality on paths, `π₁`, and `π₁Tree`
- `TauCeti.GraphOfGroups.trivial`, `TauCeti.GraphOfGroups.StrictHom.toTrivial`, `TauCeti.GraphOfGroups.π₁Tree.mapSubset`, `TauCeti.GraphOfGroups.π₁Tree.toUniv`, `TauCeti.GraphOfGroups.π₁Tree.toFreeGroup`, `TauCeti.GraphOfGroups.π₁Tree.freeGroupSection`, `TauCeti.GraphOfGroups.π₁Tree.rightInverse_freeGroupSection_toFreeGroup`, `TauCeti.GraphOfGroups.π₁Tree.ker_toFreeGroup`: trivial graph of groups, subset quotients, split retraction onto `FreeGroup ↥(O \ T)`, and normal-closure kernel theorem
- `TauCeti.GraphOfGroups.π₁Tree.edge_univ`, `TauCeti.GraphOfGroups.π₁Tree.of_univ_ω_eq_α`, `TauCeti.GraphOfGroups.π₁Tree.abelianizationMulEquiv`: Mayer–Vietoris abelianization splitting
- `TauCeti.GraphOfGroups.loopZMod2`, `TauCeti.GraphOfGroups.loopZMod2_ker_toFreeGroup_nontrivial`, `TauCeti.GraphOfGroups.loopZMod2_abelianization_factors_nontrivial`: nontrivial witnesses

**Literature-linked results**

- *theorem, exact match* — Split surjectivity of π₁(𝔸, T) → π₁(Γ, T) and identification of its kernel with the normal closure of the vertex groups. (3 declarations; Bass 1993; Chiswell 1976; Serre 1980)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Bass 1993](https://doi.org/10.1016/0022-4049(93)90085-8), *Covering theory for graphs of groups*; [Chiswell 1976](https://doi.org/10.1016/0022-4049(76)90023-2), *Exact sequences associated with a graph of groups*


### Higgins's Coset Normal Form for Graphs of Groups

`PaperLib.GroupTheory.GraphOfGroups.NormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GraphOfGroups/NormalForm.lean) · 88 public theorems · 26 definitions · 955 lines

Parameterizes Higgins's van der Waerden normal-form representation of `𝔸`-paths for any `𝔸 : GraphOfGroups.{u, v, w, x} Γ` by an arbitrary family of normalized right-coset transversals `hS : 𝔸.IsRightTransversal S`.

**Main declarations**

- `TauCeti.GraphOfGroups.ωHom`, `TauCeti.GraphOfGroups.αHom`, `Path.Homotopic.dart_ωHom`
- `TauCeti.GraphOfGroups.IsRightTransversal`, `exists_isRightTransversal`, `defaultRightTransversal`, `IsRightTransversal.existsUnique_ω_mul_mem`, `IsRightTransversal.existsUnique_ωHom_mul_mem`, `IsRightTransversal.cosetRep`, `IsRightTransversal.cosetCoord`
- `TauCeti.GraphOfGroups.RawTail`, `RawTail.IsNormal`, `NormalTail`, `NormalWord`, `IsRightTransversal.evalPath`, `IsRightTransversal.toNormalWord`, `IsRightTransversal.existsUnique_normalWord_homotopic`, `Path.homotopic_iff_toNormalWord_eq`, `IsRightTransversal.quotientPathEquivNormalWord`, `FundamentalGroupoid.homEquivNormalWord`, `π₁.equivNormalWord`, `Path.ofVertex_homotopic_iff`

**Literature-linked results**

- *theorem, exact match* — Existence and uniqueness of Higgins's normal form in each homotopy class of 𝔸-paths and vertex-group injectivity. (3 declarations; Higgins 1976; Serre 1980)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Higgins 1976](https://doi.org/10.1112/jlms/s2-13.1.145), *The Fundamental Groupoid of a Graph of Groups*


### Inversion-Free Actions on Serre Graphs and Serre's Quotient-Tree Structure Theorem

`PaperLib.GroupTheory.GraphOfGroups.QuotientTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GraphOfGroups/QuotientTree.lean) · 62 public theorems · 27 definitions · 1,080 lines

For a group `G` acting without inversions on a Serre graph `Γ` (bundling to `TauCeti.GTree G` via `IsGraphAction.toGTree` when `Γ` is a tree), vertex and dart orbit quotients form a Serre graph `Γ.quotientGraph G` (`quotientHom`), and every spanning tree `T` of `Γ.quotientGraph G` lifts to a `SubtreeLift` (`exists_subtreeLift`) and a `QuotientLift` (`exists_quotientLift`). From `L : QuotientLift Γ G T`, vertex and geometric-edge stabilizers (`L.edgeStabilizer`) define `L.quotientGraphOfGroups` with canonical homomorphism `L.toGroup`. When `Γ` is a tree, `L.fromGroup hΓ` provides the explicit inverse, establishing Serre's structure isomorphism `L.π₁TreeEquiv hΓ : π₁(L.quotientGraphOfGroups, T.darts) ≃* G` and the free-action Nielsen–Schreier isomorphism `L.freeGroupEquiv` (`exists_freeGroupEquiv_of_free`).

**Main declarations**

- `TauCeti.SerreGraph.IsGraphAction`, `TauCeti.SerreGraph.IsGraphAction.toAutHom`, `TauCeti.SerreGraph.IsGraphAction.toGTree`, `TauCeti.SerreGraph.HasNoInversions`
- `TauCeti.SerreGraph.quotientGraph`, `TauCeti.SerreGraph.quotientHom`, `TauCeti.SerreGraph.quotientGraph_connected`
- `TauCeti.SerreGraph.SubtreeLift`, `TauCeti.SerreGraph.exists_subtreeLift`, `TauCeti.SerreGraph.QuotientLift`, `TauCeti.SerreGraph.exists_quotientLift`
- `TauCeti.SerreGraph.QuotientLift.edgeStabilizer`, `TauCeti.SerreGraph.QuotientLift.quotientGraphOfGroups`, `TauCeti.SerreGraph.QuotientLift.toGroup`, `TauCeti.SerreGraph.QuotientLift.fromGroup`, `TauCeti.SerreGraph.QuotientLift.π₁TreeEquiv`, `TauCeti.SerreGraph.exists_quotientGraphOfGroups_equiv`, `TauCeti.SerreGraph.QuotientLift.freeGroupEquiv`, `TauCeti.SerreGraph.exists_freeGroupEquiv_of_free`

**Literature-linked results**

- *theorem, exact match* — Serre's quotient-tree structure theorem G ≃ π₁(G \ T) and freeness of groups acting freely without inversions on a tree. (4 declarations; Serre 1980; Bass 1993)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Meier 2008](https://doi.org/10.1017/cbo9781139167505), *Groups, Graphs and Trees*; [Bass 1993](https://doi.org/10.1016/0022-4049(93)90085-8), *Covering theory for graphs of groups*


### Alternating Words, Serre's Reduced Path Theorem, and Subgroup Injectivity

`PaperLib.GroupTheory.GraphOfGroups.ReducedPath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GraphOfGroups/ReducedPath.lean) · 29 public theorems · 12 definitions · 572 lines

For an arbitrary graph of groups `𝔸 : GraphOfGroups.{u, v, w, x} Γ` over a Serre graph `Γ` (allowing loops, parallel edges, disconnected graphs, and arbitrary universes), this module develops Serre's intrinsic notion of reduced alternating `𝔸`-words, proves Serre's Reduced Path Theorem across any family of normalized right-coset transversals, and deduces injectivity of vertex and edge group homomorphisms into `π₁(𝔸, a)` together with the edge amalgamation intersection formula.

**Main declarations**

- `TauCeti.GraphOfGroups.Word`, `Word.dartLength`, `Word.darts`, `Word.toGraphPath`, `Word.toPath`, `Word.IsReduced`, `Word.exists_isReduced_homotopic_of_word`, `Word.exists_isReduced_homotopic`
- `TauCeti.GraphOfGroups.Word.IsReduced.darts_toNormalWord`, `Word.IsReduced.dartLength_toNormalWord`, `Word.IsReduced.not_homotopic_ofVertex`, `Word.IsReduced.not_homotopic_nil`, `Word.IsReduced.mk_toPath_ne_one`
- `TauCeti.GraphOfGroups.π₁.vertexHom_injective`, `π₁.edgeHom`, `π₁.edgeHom_injective`, `π₁.edgeHom_eq_vertexHom_tgt_comp_ω`, `π₁.inf_range_vertexHom_dart`, `π₁.inf_range_vertexHom_cons_dart`
- `TauCeti.GraphOfGroups.exists_nontrivial_word_isReduced`, `TauCeti.GraphOfGroups.exists_nontrivial_word_not_isReduced`

**Literature-linked results**

- *theorem, exact match* — Serre's Reduced Path Theorem and injectivity of all vertex and edge group homomorphisms into π₁(𝔸, a). (4 declarations; Serre 1980; Higgins 1976)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Higgins 1976](https://doi.org/10.1112/jlms/s2-13.1.145), *The Fundamental Groupoid of a Graph of Groups*


### Torsion-Free Closure for Semidirect Products, HNN Extensions, and Amalgamated Products

`PaperLib.GroupTheory.GraphOfGroups.TorsionFree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GraphOfGroups/TorsionFree.lean) · 7 public theorems · 2 definitions · 427 lines

Using `TauCeti.GraphOfGroups.π₁Tree.isMulTorsionFree_of_vertexGroup` (from Serre's finite-subgroup fixed-point theorem on the Bass–Serre tree) together with the one-edge graph-of-groups identifications (`equivHNNExtension` and `equivPushoutI`), this module establishes `IsMulTorsionFree` closure under:

1. semidirect products `N ⋊[φ] G`;
2. HNN extensions `HNNExtension G A B φ`;
3. indexed amalgamated products `Monoid.PushoutI` on `segmentMaps` and arbitrary universal pushout squares of groups with injective boundary maps (`Group.IsPushoutSquare`);
4. free products `G₁ ∗ G₂` (`Monoid.Coprod`).

**Main declarations**

- `SemidirectProduct.isMulTorsionFree`: `IsMulTorsionFree (N ⋊[φ] G)` for torsion-free `N` and `G`.
- `HNNExtension.isMulTorsionFree`: `IsMulTorsionFree (HNNExtension G A B φ)` for torsion-free `G`.
- `Monoid.PushoutI.isMulTorsionFree_segment`: `IsMulTorsionFree` for two-vertex amalgamated products `Monoid.PushoutI (segmentMaps f g hf hg)`.
- `Group.IsPushoutSquare.isMulTorsionFree`: `IsMulTorsionFree` at the apex of any universal pushout square of torsion-free groups with injective boundary homomorphisms.
- `Monoid.Coprod.isMulTorsionFree`: `IsMulTorsionFree (G₁ ∗ G₂)` for torsion-free `G₁` and `G₂`.
- `Monoid.Coprod.exists_nontrivial_torsionFree_freeProduct`, `Group.IsPushoutSquare.exists_torsion_nonInjective_pushout`: non-abelian torsion-free free-product witness and boundary-injectivity sharpness counterexample.

**Literature-linked results**

- *theorem, exact match* — Preservation of torsion-freeness under semidirect products, HNN extensions, amalgamated free products, and free products. (5 declarations; Serre 1980; Lyndon & Schupp 2001)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*


