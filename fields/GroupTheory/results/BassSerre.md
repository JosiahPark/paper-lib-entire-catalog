# Bass Serre

Area `PaperLib.GroupTheory.BassSerre` of DeepMind's PaperLib: 13 modules, 565 public theorems, 169 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AmalgamatedCentralizer` | 31 | Elliptic Conjugacy and Centralizer Reduction in Amalgamated Free Products |
| `AscendingHNN` | 75 | Ascending HNN-Extensions: Normal Form, Level Homomorphism, Base Sections, and $\mathrm{BS}(1, N)$ |
| `Axis` | 86 | Convex Projections, Translation Axes, and Based Lyndon Length Functions |
| `EulerCharacteristic` | 9 | Chiswell–Serre Rational Euler Characteristic and Virtual Free Rank on Graphs of Groups |
| `FiniteAmalgam` | 21 | Amalgamated Products of Finite Groups |
| `GraphOfActions` | 36 | Graphs of Actions on Metric Trees |
| `JSJDecomposition` | 71 | JSJ Decompositions, Quadratically Hanging Subgroups, $\mathcal{A}$-Domination, and Modular Groups |
| `LoopSplitting` | 32 | Loop Actions on Trees and Higman–Neumann–Neumann Extensions |
| `MinimalSubtree` | 52 | Convex `G`-Subtrees, the Minimal Subtree, and Cocompactness |
| `NormalSubgroup` | 22 | Baumslag's Theorem on Finitely Generated Normal Subgroups of Free Products |
| `OneAcylindrical` | 26 | 1-Acylindrical Group Actions on Serre Trees |
| `SegmentSplitting` | 52 | Segment Actions on Serre Trees and Amalgamated Free Products |
| `SubgroupTheorem` | 52 | Subgroup Decompositions on Trees and Kurosh's Subgroup Theorem |

### Elliptic Conjugacy and Centralizer Reduction in Amalgamated Free Products

`PaperLib.GroupTheory.BassSerre.AmalgamatedCentralizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BassSerre/AmalgamatedCentralizer.lean) · 31 public theorems · 2 definitions · 1,007 lines

This module develops the Bass–Serre geometric theory of elliptic factor conjugacy, unique fixed vertices, length-two conjugation trapping, and Barkauskas's centralizer reduction theorem for amalgamated free products $A *_C B$ (`Monoid.PushoutI (GraphOfGroups.segmentMaps f g hf hg)`) acting on their canonical segment Bass–Serre tree `Monoid.PushoutI.bassSerreGTree`, together with universe-polymorphic transfer corollaries for arbitrary universal pushout squares of groups `Group.IsPushoutSquare`:

1. **Incident-dart classification and dart-stabilizer conjugacy**: every dart with source `bassSerreLeftVertex` lies in the `A`-orbit of `bassSerreBaseDart`, every dart with source `bassSerreRightVertex` lies in the `B`-orbit of the reversed base dart, and every group element fixing any dart of the Bass–Serre tree is conjugate into the amalgamated subgroup `(Monoid.PushoutI.base φ).range`.
2. **Cross-factor elliptic conjugacy and length-two conjugation trapping**: if `a : A` and `b : B` have conjugate images in $A *_C B$, then `a` is conjugate in `A` to an element of `f.range` and `b` is conjugate in `B` to an element of `g.range` (the factor case of Magnus–Karrass–Solitar's conjugacy theorem); moreover, for any `a ∉ f.range` and any `b : B`, conjugating `of false a` into `(of false).range` by `of true b` forces `b ∈ g.range`.
3. **Unique fixed vertex, same-factor conjugacy, and Barkauskas's centralizer reduction**: when `a : A` is not conjugate in `A` to any element of `f.range`, `bassSerreLeftVertex` is the unique vertex fixed by `of false a`, no conjugate of `of false a` lies in `base φ`, any element conjugating `of false a` into `(of false).range` already belongs to `(of false).range`, same-side conjugacy in $A *_C B$ reduces to conjugacy in `A`, and `Subgroup.centralizer {of false a} = (Subgroup.centralizer {a}).map (of false)` (with symmetric results for `b : B`).
4. **Universal pushout transfers and sharpness witnesses**: direct `Group.IsPushoutSquare` corollaries across arbitrary group pushout squares along injective spans, paired with concrete positive and sharpness witnesses on $\mathbb{Z} * \mathbb{Z}$ and the Klein bottle amalgam $\mathbb{Z} *_{2\mathbb{Z}} \mathbb{Z}$.

**Main declarations**

- `Monoid.PushoutI.exists_of_false_smul_baseDart_of_src_eq`, `Monoid.PushoutI.exists_of_true_smul_rev_baseDart_of_src_eq`, `Monoid.PushoutI.exists_conj_mem_base_of_smul_dart_eq`
- `Monoid.PushoutI.exists_conj_eq_left_of_smul_vertex_eq_of_ne`, `Monoid.PushoutI.exists_conj_eq_right_of_smul_vertex_eq_of_ne`, `Monoid.PushoutI.exists_conj_base_of_isConj_of_false_of_true`, `Monoid.PushoutI.mem_range_of_conj_of_false_mem`, `Monoid.PushoutI.mem_range_of_conj_of_true_mem`
- `Monoid.PushoutI.eq_bassSerreLeftVertex_of_smul_eq`, `Monoid.PushoutI.eq_bassSerreRightVertex_of_smul_eq`, `Monoid.PushoutI.not_isConj_base_of_not_isConj_in_left`, `Monoid.PushoutI.not_isConj_base_of_not_isConj_in_right`, `Monoid.PushoutI.mem_of_false_range_of_conj_mem`, `Monoid.PushoutI.mem_of_true_range_of_conj_mem`, `Monoid.PushoutI.isConj_of_false_iff`, `Monoid.PushoutI.isConj_of_true_iff`, `Monoid.PushoutI.centralizer_of_false_eq`, `Monoid.PushoutI.centralizer_of_true_eq`
- `Group.IsPushoutSquare.exists_conj_of_isConj_left_right`, `Group.IsPushoutSquare.not_conj_eq_of_not_isConj_in_left`, `Group.IsPushoutSquare.not_conj_eq_of_not_isConj_in_right`, `Group.IsPushoutSquare.mem_left_range_of_conj_mem`, `Group.IsPushoutSquare.mem_right_range_of_conj_mem`, `Group.IsPushoutSquare.isConj_left_iff`, `Group.IsPushoutSquare.isConj_right_iff`, `Group.IsPushoutSquare.centralizer_left_eq`, `Group.IsPushoutSquare.centralizer_right_eq`, `Group.IsPushoutSquare.mem_range_of_conj_left_mem`, `Group.IsPushoutSquare.mem_range_of_conj_right_mem`
- `Monoid.PushoutI.centralizer_and_not_isConj_freeProduct_int`, `Monoid.PushoutI.centralizer_ne_map_and_conj_mem_powTwo_int`

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Karrass & Solitar 1970](https://doi.org/10.1090/s0002-9947-1970-0260879-9), *The Subgroups of a Free Product of Two Groups with an Amalgamated Subgroup*


### Ascending HNN-Extensions: Normal Form, Level Homomorphism, Base Sections, and $\mathrm{BS}(1, N)$

`PaperLib.GroupTheory.BassSerre.AscendingHNN` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BassSerre/AscendingHNN.lean) · 75 public theorems · 11 definitions · 886 lines

This module develops the theory of ascending HNN-extensions built directly on Mathlib's `HNNExtension`:

1. **Ascending HNN-extension**: for any group `G` and injective endomorphism `ψ : G →* G`, `HNNExtension.monoidHomEquivRange ψ hψ : (⊤ : Subgroup G) ≃* ψ.range` and `HNNExtension.Ascending G ψ hψ := HNNExtension G ⊤ ψ.range (monoidHomEquivRange ψ hψ)`, together with its fundamental commutation and iterated conjugation identities (`t_mul_of`, `of_mul_t_inv`, `t_pow_mul_of`, `of_mul_t_inv_pow`, `t_inv_pow_mul_of_iterate`, `conj_t_pow_of`, `conj_t_of`, `t_inv_mul_of_apply_mul_t`, `commute_of_t_iff`).
2. **Level homomorphism**: `HNNExtension.Ascending.levelHom` and `HNNExtension.Ascending.level` with complete `@[simp, grind =]` API, proving `t ≠ 1`, injectivity of `k ↦ t ^ k`, and `Infinite (HNNExtension.Ascending G ψ hψ)`.
3. **Canonical normal form**: `HNNExtension.Ascending.NormalForm G ψ`, representing reduced words `(t ^ negExp)⁻¹ * of base * t ^ posExp` with `base ∈ ψ.range → posExp = 0 ∨ negExp = 0`, together with existence (`exists_t_inv_pow_mul_of_mul_t_pow`, `NormalForm.eval_surjective`), uniqueness (`NormalForm.eval_injective`) over arbitrary `[Group G]`, the canonical bijection `HNNExtension.Ascending.normalFormEquiv : HNNExtension.Ascending G ψ hψ ≃ NormalForm G ψ`, and quantifier forms `exists_normalForm` and `exists_unique_normalForm`.
4. **Base $G$-sections**: left cosets `HNNExtension.Ascending.gSection h` with membership, invariance, constant-level, disjointness, and non-membership witnesses.
5. **Canonical isomorphism with `BaumslagSolitar 1 N`**: for every nonzero `N : ℤ`, the power endomorphism `BaumslagSolitar.zpowMonoidHom N` of `Multiplicative ℤ`, the group isomorphism `BaumslagSolitar.oneMulEquivAscendingHNN : BaumslagSolitar 1 N ≃* HNNExtension.Ascending ...`, compatibility with `BaumslagSolitar.exponentHom`, injectivity of `k ↦ (a 1 N) ^ k`, commutation characterization `commute_a_t_iff`, and unique normal forms `BaumslagSolitar.exists_unique_normalForm`.
6. **Nontriviality and sharpness witnesses**: concrete witnesses in `BaumslagSolitar 1 2` and its ascending HNN-extension showing `a 1 2 ≠ 1`, `t 1 2 ≠ 1`, `¬ Commute (a 1 2) (t 1 2)`, a reduced normal form `(1, 1, 1)` outside `⟨a⟩`, and a non-reduced triple `(1, 2, 1)` colliding with `(0, 1, 0)`.

**Main declarations**

- `HNNExtension.monoidHomEquivRange`, `HNNExtension.Ascending`.
- `HNNExtension.Ascending.t_mul_of`, `HNNExtension.Ascending.of_mul_t_inv`, `HNNExtension.Ascending.t_pow_mul_of`, `HNNExtension.Ascending.of_mul_t_inv_pow`, `HNNExtension.Ascending.t_inv_pow_mul_of_iterate`, `HNNExtension.Ascending.conj_t_pow_of`, `HNNExtension.Ascending.conj_t_of`, `HNNExtension.Ascending.t_inv_mul_of_apply_mul_t`, `HNNExtension.Ascending.commute_of_t_iff`.
- `HNNExtension.Ascending.levelHom`, `HNNExtension.Ascending.level`, `HNNExtension.Ascending.t_ne_one`, `HNNExtension.Ascending.injective_t_zpow`, `HNNExtension.Ascending.instInfinite`.
- `HNNExtension.Ascending.NormalForm`, `HNNExtension.Ascending.NormalForm.eval`, `HNNExtension.Ascending.NormalForm.level_eval`, `HNNExtension.Ascending.exists_t_inv_pow_mul_of_mul_t_pow`, `HNNExtension.Ascending.NormalForm.eval_surjective`, `HNNExtension.Ascending.NormalForm.eval_injective`, `HNNExtension.Ascending.normalFormEquiv`, `HNNExtension.Ascending.exists_normalForm`, `HNNExtension.Ascending.exists_unique_normalForm`.
- `HNNExtension.Ascending.gSection`, `HNNExtension.Ascending.mem_gSection_iff`, `HNNExtension.Ascending.self_mem_gSection`, `HNNExtension.Ascending.gSection_eq_of_mem`, `HNNExtension.Ascending.level_eq_of_mem_gSection`, `HNNExtension.Ascending.gSection_mul_of`, `HNNExtension.Ascending.mul_of_mem_gSection`, `HNNExtension.Ascending.gSection_disjoint_or_eq`, `HNNExtension.Ascending.mul_t_notMem_gSection`.
- `BaumslagSolitar.zpowMonoidHom`, `BaumslagSolitar.zpowMonoidHom_injective`, `BaumslagSolitar.mem_range_zpowMonoidHom_iff`, `BaumslagSolitar.oneMulEquivAscendingHNN`, `BaumslagSolitar.level_oneMulEquivAscendingHNN`, `BaumslagSolitar.injective_a_zpow`, `BaumslagSolitar.a_ne_one_of_ne_zero`, `BaumslagSolitar.commute_a_t_iff`, `BaumslagSolitar.exists_unique_normalForm`.
- `BaumslagSolitar.a_one_two_ne_one`, `BaumslagSolitar.t_one_two_ne_one`, `BaumslagSolitar.not_commute_a_t_one_two`, `BaumslagSolitar.oneTwoReducedNormalForm`, `BaumslagSolitar.oneTwoReducedNormalForm_eval_notMem_range`, `BaumslagSolitar.oneTwo_nonreduced_collision`, `BaumslagSolitar.oneTwo_ascendingHNN_nonreduced_collision`.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Baumslag & Solitar 1962](https://doi.org/10.1090/s0002-9904-1962-10745-9), *Some two-generator one-relator non-Hopfian groups*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Higman, Neumann & Neumann 1949](https://doi.org/10.1112/jlms/s1-24.4.247), *Embedding Theorems for Groups*


### Convex Projections, Translation Axes, and Based Lyndon Length Functions

`PaperLib.GroupTheory.BassSerre.Axis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BassSerre/Axis.lean) · 86 public theorems · 11 definitions · 1,275 lines

Flags: 2 formalization caveats

Nearest-point projections onto nonempty convex vertex sets in Serre trees, minimal displacement sets and hyperbolic translation axes for group actions on trees (`TauCeti.GTree`), the power law, the disjoint minimal-set translation formula, and based `TauCeti.LyndonLength` functions.

**Main declarations**

- `TauCeti.SerreGraph.setDist`, `TauCeti.SerreGraph.pointSetDist`, `TauCeti.SerreGraph.IsTree.reducedPath`, `TauCeti.SerreGraph.Path.vertexSet`, `TauCeti.SerreGraph.IsTree.isConvex_vertexSet`, `TauCeti.SerreGraph.IsTree.proj`, `TauCeti.SerreGraph.IsTree.existsUnique_gate`, `TauCeti.SerreGraph.IsTree.proj_aut_smul`, `TauCeti.SerreGraph.IsTree.existsUnique_bridge_pair`.
- `TauCeti.GTree.darts_reducedPath_smul`, `TauCeti.GTree.minSet`, `TauCeti.GTree.isConvex_minSet`, `TauCeti.GTree.projMinSet`, `TauCeti.GTree.dist_smul_eq_translationLength_add_two_mul`, `TauCeti.GTree.projMinSet_mem_vertexSet_reducedPath`, `TauCeti.GTree.dist_smul_mod_two`, `TauCeti.GTree.mem_minSet_iff_isReduced_comp`.
- `TauCeti.GTree.IsHyperbolic.axisEquiv`, `TauCeti.GTree.IsHyperbolic.minSet_subset_of_invariant_convex`, `TauCeti.GTree.IsHyperbolic.eq_minSet_of_isometric_int`, `TauCeti.GTree.translationLength_zpow`, `TauCeti.GTree.IsHyperbolic.minSet_zpow`.
- `TauCeti.GTree.isHyperbolic_mul_of_disjoint_minSet`, `TauCeti.GTree.translationLength_mul_of_disjoint_minSet`, `TauCeti.GTree.bridge_subset_minSet_mul_of_disjoint_minSet`, `TauCeti.GTree.basedLyndonLength`, `TauCeti.GTree.basedLyndonLength_doubled_gromovProduct`, `TauCeti.GTree.isFree_basedLyndonLength_iff_isHyperbolic`.

**Sources**: [Druţu & Kapovich 2018](https://doi.org/10.1090/coll/063), *Geometric Group Theory*; [Lyndon 1963](https://doi.org/10.7146/math.scand.a-10684), *Length Functions in Groups*; [Culler & Morgan 1987](https://doi.org/10.1112/plms/s3-55.3.571), *Group Actions On R-Trees*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*


### Chiswell–Serre Rational Euler Characteristic and Virtual Free Rank on Graphs of Groups

`PaperLib.GroupTheory.BassSerre.EulerCharacteristic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BassSerre/EulerCharacteristic.lean) · 9 public theorems · 4 definitions · 758 lines

Flags: 1 formalization caveat

For a finite graph of finite groups `𝔸` over a Serre graph `Γ` (and equivariantly for a `G`-tree `T` with finite quotient `G \ T` and finite vertex and dart stabilizers), the Chiswell–Serre rational Euler characteristic weights each vertex orbit positively and each geometric-edge orbit negatively by the reciprocal of its stabilizer order in `ℚ`. This module establishes invariance of `eulerChar` across quotient lifts, finite-index subgroup multiplicativity `(T.restrictSubgroup H).eulerChar = (H.index : ℚ) * T.eulerChar`, finite generation of finite-index subgroups of `π₁Tree`, the virtual free-rank formula `(1 : ℚ) - (Group.rank K : ℚ) = (K.index : ℚ) * 𝔸.eulerChar` for finite-index torsion-free subgroups `K ≤ π₁Tree 𝔸 T₀.darts`, and concrete negative (`-1 / 6` on `ZMod 2 ∗ ZMod 3`) and positive (`1 / n > 0` on `ZMod n`) Euler characteristic witnesses.

**Main declarations**

- `TauCeti.GraphOfGroups.eulerChar`, `TauCeti.GTree.cardGeomEdgeStabilizer`, `TauCeti.GTree.eulerChar`, `TauCeti.SerreGraph.QuotientLift.instFiniteQuotientVertexGroup`, `TauCeti.SerreGraph.QuotientLift.instFiniteQuotientEdgeGroup`, `TauCeti.SerreGraph.QuotientLift.eulerChar_quotientGraphOfGroups`: rational Euler characteristics of graphs of finite groups and `G`-trees and agreement across any `QuotientLift`.
- `TauCeti.GTree.instFiniteStabilizerRestrictVertex`, `TauCeti.GTree.instFiniteStabilizerRestrictDart`, `TauCeti.GTree.finite_quotientGraph_restrict_V`, `TauCeti.GTree.finite_quotientGraph_restrict_E`, `TauCeti.GTree.eulerChar_restrictSubgroup`: quotient-graph and stabilizer finiteness under finite-index restriction and Chiswell–Serre index multiplicativity.
- `TauCeti.GraphOfGroups.π₁Tree.instFGOfFiniteIndex`, `TauCeti.GraphOfGroups.π₁Tree.one_sub_rank_eq_index_mul_eulerChar`: finite generation and exact virtual free-rank formula for torsion-free finite-index subgroups of `π₁Tree`.
- `TauCeti.GraphOfGroups.eulerChar_segment_zmod_two_three`, `TauCeti.GTree.eulerChar_point_zmod`: concrete non-vacuity witnesses with negative (`-1 / 6 ≠ 0`) and positive (`(n : ℚ)⁻¹ > 0`) rational Euler characteristics.

**Sources**: [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Chiswell 1976](https://doi.org/10.1007/bf01214269), *Euler characteristics of groups*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*


### Amalgamated Products of Finite Groups

`PaperLib.GroupTheory.BassSerre.FiniteAmalgam` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BassSerre/FiniteAmalgam.lean) · 21 public theorems · 11 definitions · 972 lines

This module proves the virtual freeness, subgroup separability (`Group.IsLERF`), residual finiteness, and proper-case infiniteness theorems for amalgamated free products of finite groups (Serre, *Trees*, §II.2.6, Proposition 11; Karrass–Pietrowski–Solitar, 1973), under standard Lean axioms, on both `Monoid.PushoutI (TauCeti.GraphOfGroups.segmentMaps f g hf hg)` and arbitrary universe-polymorphic pushout squares `Group.IsPushoutSquare`.

**Main declarations**

- `Monoid.PushoutI.exists_hom_perm_injective`, `Monoid.PushoutI.exists_hom_perm_fin_injective_of_finite`: factor-faithful coset-permutation representations of `A ∗_C B` into `Equiv.Perm X` and, for finite `A` and `B`, into `Equiv.Perm (Fin m)`.
- `Monoid.PushoutI.inf_ker_of_range_eq_bot`, `Monoid.PushoutI.isFreeGroup_ker_of_injective_of`: free-kernel theorem for homomorphisms out of `A ∗_C B` injective on both vertex factors.
- `Monoid.PushoutI.fg_segmentMaps_of_fg`, `Monoid.PushoutI.fg_segmentMaps_of_finite`, `Monoid.PushoutI.exists_normal_finiteIndex_free_subgroup_of_finite`, `Monoid.PushoutI.isLERF_segmentMaps_of_finite`, `Monoid.PushoutI.residuallyFinite_segmentMaps_of_finite`: finite generation, normal finite-index finitely generated free subgroup, subgroup separability, and residual finiteness of finite amalgams.
- `Monoid.PushoutI.infinite_of_range_ne_top`, `Monoid.PushoutI.infinite_segmentMaps_of_range_ne_top`, `Monoid.PushoutI.infinite_and_residuallyFinite_of_finite`: infiniteness of proper indexed pushouts and proper amalgams (`f.range ≠ ⊤`, `g.range ≠ ⊤`), and an infinite normal free kernel with nontrivial finite quotient in the finite proper case.
- `Group.IsPushoutSquare.fg_of_fg`, `Group.IsPushoutSquare.exists_hom_perm_fin_injective_of_finite`, `Group.IsPushoutSquare.exists_normal_finiteIndex_free_subgroup_of_finite`, `Group.IsPushoutSquare.isLERF_of_finite`, `Group.IsPushoutSquare.residuallyFinite_of_finite`, `Group.IsPushoutSquare.infinite_of_range_ne_top`, `Group.IsPushoutSquare.infinite_and_residuallyFinite_of_finite`: universe-polymorphic transfers to universal pushout squares of groups.
- `Monoid.PushoutI.exists_nontrivial_finite_amalgam_zmod_four_six`, `Monoid.PushoutI.finite_segmentMaps_id_left`: concrete example on $(\mathbb{Z}/4\mathbb{Z}) *_{\mathbb{Z}/2\mathbb{Z}} (\mathbb{Z}/6\mathbb{Z})$ and sharpness of `f.range ≠ ⊤`.

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Dyer 1968](https://doi.org/10.1090/s0002-9947-1968-0237649-1), *On the Residual Finiteness of Generalized Free Products*; [Bass 1993](https://doi.org/10.1016/0022-4049(93)90085-8), *Covering theory for graphs of groups*


### Graphs of Actions on Metric Trees

`PaperLib.GroupTheory.BassSerre.GraphOfActions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BassSerre/GraphOfActions.lean) · 36 public theorems · 14 definitions · 635 lines

A *graph of actions* $\Lambda$ of a group $G$ on $\mathbb{R}$-trees consists of:

1. a simplicial $G$-tree $S$ without inversions (the *skeleton*),
2. a metric tree ($\mathbb{R}$-tree, i.e., a geodesic metric space that is Gromov $0$-hyperbolic) $Y_v$ for each vertex $v$ of $S$ (the *vertex trees*),
3. an attaching point $p_e \in Y_{\mathrm{tgt}(e)}$ for each oriented dart $e$ of $S$, and
4. a $G$-action by fiberwise isometries on the disjoint union $\bigsqcup_v Y_v$ covering the action on $S$ and preserving attaching points ($p_{g e} = g \cdot p_e$).

**Main declarations**

- `Group.GraphOfActions`: a graph of actions of a group $G$ on $\mathbb{R}$-trees.
- `Group.GraphOfActions.totalSpace`, `Group.GraphOfActions.instMulActionTotalSpace`: the disjoint union $\bigsqcup_v Y_v$ with its canonical equivariant $G$-action.
- `Group.GraphOfActions.vertexFiberEquiv`, `Group.GraphOfActions.VertexAction`: the isometric vertex action of the stabilizer $G_v$ on the vertex tree $Y_v$.
- `Group.GraphOfActions.attachSrc`, `Group.GraphOfActions.uniquePath`, `Group.GraphOfActions.pathDist`, `Group.GraphOfActions.treeDist`: unique reduced skeleton paths and the canonical graph-of-actions pseudometric $d_\Lambda$.
- `Group.DecomposesAsGraphOfActions`: predicate that a $G$-action on an $\mathbb{R}$-tree $T$ decomposes as a graph of actions $\Lambda$.
- `Group.GraphOfActions.ofSingleTree`, `Group.GraphOfActions.trivialPoint`: canonical one-vertex graphs of actions and positive/negative decomposition witnesses.

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Levitt 1994](https://doi.org/10.1007/bf02564472), *Graphs of actions on R-trees*; [Culler & Morgan 1987](https://doi.org/10.1112/plms/s3-55.3.571), *Group Actions On R-Trees*


### JSJ Decompositions, Quadratically Hanging Subgroups, $\mathcal{A}$-Domination, and Modular Groups

`PaperLib.GroupTheory.BassSerre.JSJDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BassSerre/JSJDecomposition.lean) · 71 public theorems · 30 definitions · 1,147 lines

Flags: 1 formalization caveat

This module defines the Bass–Serre and JSJ-theoretic carriers for splittings of a group $G$ over a family $\mathcal{A}$ of edge subgroups relative to a family $\mathcal{H}$ of elliptic subgroups:

1. **Universal ellipticity and JSJ trees** (`Group.IsUniversallyEllipticSubgroup`, `TauCeti.GTree.IsUniversallyElliptic`, `Group.IsJSJTree`, `Group.IsRigidVertex`, `Group.IsFlexibleVertex`): universally elliptic subgroups and $(\mathcal{A}, \mathcal{H})$-trees, the JSJ deformation space, and the dichotomy between rigid and flexible vertices.
2. **Compact hyperbolic $2$-orbifolds and quadratically hanging (QH) subgroups** (`Group.HyperbolicOrbifold2Signature`, `Group.HyperbolicOrbifold2Signature.FundamentalGroup`, `Group.IsQuadraticallyHangingVertex`, `Group.IsQuadraticallyHangingSubgroup`): compact hyperbolic $2$-orbifold signatures (orientable or non-orientable, with cone points and boundary components), their presented fundamental groups, boundary and extended boundary subgroups, and QH vertex stabilizers $1 \to F \to Q \to \pi_1(\Sigma) \to 1$.
3. **$\mathcal{A}$-domination** (`TauCeti.GTree.ADominates`): Guirardel–Levitt's strong domination relation between $(\mathcal{A}, \mathcal{H})$-trees.
4. **Dehn twists and the modular group** (`TauCeti.GTree.IsEdgeCollapse`, `Group.IsDehnTwistOnEdge`, `Group.DehnTwistOnSplitting`, `Group.IsNaturalExtensionOnVertex`, `Group.incidentEdgeSubgroup`, `Group.peripheralSubgroup`, `Group.modularSubgroup`): one-edge collapses, amalgam and HNN Dehn twists, natural extensions of vertex automorphisms, peripheral subgroups $K_v = \bigcap \{\ker \phi \mid \phi : G_v \to \mathbb{Z},\, E_v \le \ker \phi\}$, and the modular subgroup $\mathrm{Mod}(G, T) \le \mathrm{Aut}(G)$.

**Main declarations**

- `Group.IsUniversallyEllipticSubgroup`, `TauCeti.GTree.IsUniversallyElliptic`, `Group.IsJSJTree`, `Group.IsRigidVertex`, `Group.IsFlexibleVertex`.
- `Group.HyperbolicOrbifold2Signature`, `Group.HyperbolicOrbifold2Signature.orbifoldEulerChar`, `Group.HyperbolicOrbifold2Signature.IsHyperbolic`, `Group.HyperbolicOrbifold2Signature.FundamentalGroup`, `Group.HyperbolicOrbifold2Signature.IsBoundarySubgroup`, `Group.HyperbolicOrbifold2Signature.IsExtendedBoundarySubgroup`, `Group.IsQuadraticallyHangingVertex`, `Group.IsQuadraticallyHangingSubgroup`.
- `TauCeti.GTree.ADominates`.
- `TauCeti.GTree.IsEdgeCollapse`, `Group.IsDehnTwistOnEdge`, `Group.DehnTwistOnSplitting`, `Group.IsNaturalExtensionOnVertex`, `Group.incidentEdgeSubgroup`, `Group.peripheralSubgroup`, `Group.modularSubgroup`.
- Concrete 0-axiom positive and negative witnesses (via `TauCeti.GTree.point`, `TauCeti.GTree.line`, the Hurwitz $(2, 3, 7)$ orbifold, the closed torus, and $\mathbb{Z}/3\mathbb{Z}$).

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Guirardel & Levitt 2016](https://doi.org/10.48550/arxiv.1602.05139), *JSJ decompositions of groups*; [Rips & Sela 1997](https://doi.org/10.2307/2951832), *Cyclic Splittings of Finitely Presented Groups and the Canonical JSJ Decomposition*


### Loop Actions on Trees and Higman–Neumann–Neumann Extensions

`PaperLib.GroupTheory.BassSerre.LoopSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BassSerre/LoopSplitting.lean) · 32 public theorems · 24 definitions · 975 lines

A `G`-tree `T` with nonempty dart set is a *loop action* when `G` acts transitively both on `T.GeomEdge` and on `T.V`, so `G \ T` is the one-petal rose. This module establishes both directions of the Bass–Serre dictionary between loop `G`-trees and HNN extensions (`HNNExtension`):

1. **Converse Structure Theorem (`TauCeti.GTree.hnnExtensionEquiv`)**: for any `G`-tree `T` with transitive `G`-actions on `T.GeomEdge` and `T.V`, dart `e₀ : T.E`, and `t : G` satisfying `t • T.tgt e₀ = T.src e₀`, conjugation `x ↦ t x t⁻¹` defines `T.loopConjSubgroupEquiv e₀ ht` between `T.loopSourceSubgroup e₀` and `T.loopTargetSubgroup e₀ ht` inside `G_{src e₀}`, and `T.hnnExtensionEquiv e₀ ht` identifies the resulting HNN extension with `G` (`b ↦ b`, `t ↦ t`).
2. **Bass–Serre Loop Tree (`HNNExtension.bassSerreGTree`)**: for `φ : H₁ ≃* H₂` (`H₁, H₂ ≤ B`), transporting the Bass–Serre tree of the one-petal loop graph of groups equips `HNNExtension B H₁ H₂ φ` with a geometric-edge- and vertex-transitive `G`-tree whose base vertex and dart stabilizers are `of.range` and `(of.comp H₁.subtype).range`, and on which the stable letter `t` is hyperbolic of translation length `1` (so `⊤` fixes no vertex).

**Main declarations**

- `TauCeti.GTree.loopSourceSubgroup`, `TauCeti.GTree.loopConjSubgroupHom`, `TauCeti.GTree.loopTargetSubgroup`, `TauCeti.GTree.loopConjSubgroupEquiv`: associated source and target subgroups inside `MulAction.stabilizer G (T.src e₀)` and their explicit conjugation isomorphism `c ↦ t c t⁻¹`.
- `TauCeti.GTree.hnnExtensionEquiv`, `TauCeti.GTree.exists_hnnExtensionEquiv`: explicit and existential converse Bass–Serre HNN isomorphisms for geometric-edge- and vertex-transitive `G`-trees.
- `HNNExtension.loopGraphOfGroups`, `HNNExtension.equivLoopπ₁`, `HNNExtension.bassSerreGTree`, `HNNExtension.bassSerreBaseVertex`, `HNNExtension.bassSerreBaseDart`, `HNNExtension.bassSerreGTree_src_baseDart`, `HNNExtension.bassSerreGTree_tgt_baseDart`, `HNNExtension.stabilizer_bassSerreBaseVertex`, `HNNExtension.stabilizer_bassSerreBaseDart`: the Bass–Serre `G`-tree of `HNNExtension B H₁ H₂ φ`, its base vertex and base dart, and their stabilizer formulas.
- `HNNExtension.instNonemptyBassSerreGTreeE`, `HNNExtension.instIsPretransitiveBassSerreGTreeGeomEdge`, `HNNExtension.instIsPretransitiveBassSerreGTreeV`, `HNNExtension.forall_stabilizer_dart_eq_bot_iff`: loop-action transitivity instances and trivial-dart-stabilizer criterion.
- `HNNExtension.stableLetterExponentHom`, `HNNExtension.instInfinite`, `HNNExtension.isHyperbolic_t`, `HNNExtension.translationLength_t`, `HNNExtension.not_isEllipticSubgroup_top_bassSerreGTree`: surjective stable-letter exponent homomorphism, infinitude of HNN extensions, hyperbolicity and translation length `1` of `HNNExtension.t`, and absence of global fixed vertices.
- `HNNExtension.bassSerreGTree_zmod_two_top`, `HNNExtension.bassSerreGTree_zmod_two_bot`: concrete `[Nontrivial]` separation and non-vacuity witnesses on `Multiplicative (ZMod 2)` with nontrivial versus trivial dart stabilizers.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Higman, Neumann & Neumann 1949](https://doi.org/10.1112/jlms/s1-24.4.247), *Embedding Theorems for Groups*; [Bass 1993](https://doi.org/10.1016/0022-4049(93)90085-8), *Covering theory for graphs of groups*


### Convex `G`-Subtrees, the Minimal Subtree, and Cocompactness

`PaperLib.GroupTheory.BassSerre.MinimalSubtree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BassSerre/MinimalSubtree.lean) · 52 public theorems · 14 definitions · 1,020 lines

Induced Serre subgraphs on vertex subsets, isometric induced convex `G`-subtrees, quotient trees on normal-subgroup fixed-point subtrees, the hyperbolic core (axis union) and uniqueness of the minimal `G`-invariant subtree, cocompactness of minimal `G`-trees under finite generation, and nontrivial positive and negative witnesses (`TauCeti.GTree.line` and `TauCeti.GTree.combLine`).

**Main declarations**

- `TauCeti.SerreGraph.inducedSubgraph`, `TauCeti.SerreGraph.inducedInclusion`, `TauCeti.SerreGraph.exists_inducedSubgraph_path`, `TauCeti.SerreGraph.IsTree.inducedSubgraph`, `TauCeti.SerreGraph.IsTree.dist_inducedSubgraph`, `TauCeti.SerreGraph.IsTree.isConvex_inducedSubgraph_iff`.
- `TauCeti.GTree.convexSubtree`, `TauCeti.GTree.convexSubtreeInclusion`, `TauCeti.GTree.convexSubtree_dist`, `TauCeti.GTree.convexSubtree_translationLength`, `TauCeti.GTree.convexSubtree_isElliptic_iff`, `TauCeti.GTree.convexSubtree_isHyperbolic_iff`, `TauCeti.GTree.convexSubtree_minSet`, `TauCeti.GTree.fixedPointsSubtree`, `TauCeti.GTree.fixedPointsQuotientTree`.
- `TauCeti.GTree.hyperbolicCore`, `TauCeti.GTree.smul_mem_hyperbolicCore`, `TauCeti.GTree.isConvex_hyperbolicCore`, `TauCeti.GTree.exists_isHyperbolic_of_fg`, `TauCeti.GTree.hyperbolicCore_subset_of_invariant_convex`, `TauCeti.GTree.hyperbolicCore_eq_sInter`, `TauCeti.GTree.minimalSubtree`, `TauCeti.GTree.minimalSubtree_isMinimal`, `TauCeti.GTree.isMinimal_iff_hyperbolicCore_eq_univ`.
- `TauCeti.GTree.IsMinimal.finite_quotientGraph_V`, `TauCeti.GTree.IsMinimal.finite_quotientGraph_E`, `TauCeti.GTree.IsMinimal.finite_quotientGraph_geomEdge`.
- `TauCeti.GTree.exists_nontrivial_minimal_and_finite_quotientGraph`, `TauCeti.GTree.combSerreGraph`, `TauCeti.GTree.combLine`, `TauCeti.GTree.combLine_hyperbolicCore_ne_univ_and_not_isMinimal`.

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Culler & Morgan 1987](https://doi.org/10.1112/plms/s3-55.3.571), *Group Actions On R-Trees*; [Bass 1993](https://doi.org/10.1016/0022-4049(93)90085-8), *Covering theory for graphs of groups*


### Baumslag's Theorem on Finitely Generated Normal Subgroups of Free Products

`PaperLib.GroupTheory.BassSerre.NormalSubgroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BassSerre/NormalSubgroup.lean) · 22 public theorems · 2 definitions · 643 lines

This module establishes the Bass–Serre theory of finitely generated normal subgroups acting on trees and proves **Baumslag's Theorem (1966)** for indexed (`Monoid.CoprodI`) and binary (`Monoid.Coprod`) nontrivial free products, together with its non-abelian and infinite-quotient corollaries:

1. **Subgroup restriction bridges**: restricting a `G`-tree `T` to `H ≤ G` preserves ellipticity, hyperbolicity, translation lengths, and minimal displacement sets; for a normal subgroup `N ⊴ G`, the hyperbolic core `(T.restrictSubgroup N).hyperbolicCore` is `G`-invariant.
2. **Normal subgroups on `G`-trees**: if `N ⊴ G` is finitely generated, non-elliptic on `T`, and every dart stabilizer of `T` in `G` is finite, then `N.FiniteIndex` (via cocompactness of the minimal `N`-subtree). In particular, on an edge-free `G`-tree with no global fixed vertex, every nontrivial finitely generated normal subgroup has finite index.
3. **Baumslag's Theorem (1966) and infinite-quotient corollaries**: in any indexed free product `Monoid.CoprodI G` with at least two nontrivial factors (and in particular in any binary free product `Monoid.Coprod G₀ G₁` of nontrivial groups), every nontrivial finitely generated normal subgroup has finite index. Consequently, such free products are non-commutative, no surjective homomorphism to an infinite group with nontrivial kernel has finitely generated kernel, and every surjective homomorphism to an infinite abelian group (in particular `Multiplicative ℤ`) has non-finitely-generated kernel.
4. **Concrete `[Nontrivial]` witnesses**: an explicit proper nontrivial finitely generated finite-index normal subgroup (the parity kernel) and an explicit nontrivial non-finitely-generated kernel (the folding homomorphism to `Multiplicative ℤ`) on `Monoid.Coprod (Multiplicative ℤ) (Multiplicative ℤ)`.

**Main declarations**

- `TauCeti.GTree.isElliptic_restrictSubgroup_iff`, `TauCeti.GTree.isHyperbolic_restrictSubgroup_iff`, `TauCeti.GTree.translationLength_restrictSubgroup`, `TauCeti.GTree.minSet_restrictSubgroup`, `TauCeti.GTree.isEllipticSubgroup_top_restrictSubgroup_iff`, `TauCeti.GTree.smul_mem_hyperbolicCore_restrictSubgroup`.
- `TauCeti.GTree.not_isEllipticSubgroup_of_normal_ne_bot`, `TauCeti.GTree.finiteIndex_of_normal_fg_not_isEllipticSubgroup`, `TauCeti.GTree.finiteIndex_of_normal_fg_of_stabilizer_dart_eq_bot`.
- `Monoid.CoprodI.not_isEllipticSubgroup_top_bassSerreGTree`, `Monoid.CoprodI.finiteIndex_of_normal_fg`, `Monoid.CoprodI.not_isMulCommutative`, `Monoid.CoprodI.not_fg_ker_of_surjective_infinite`, `Monoid.CoprodI.not_fg_ker_of_surjective_commGroup`, `Monoid.CoprodI.not_fg_ker_of_surjective_int`.
- `Monoid.Coprod.finiteIndex_of_normal_fg`, `Monoid.Coprod.not_isMulCommutative`, `Monoid.Coprod.not_fg_ker_of_surjective_infinite`, `Monoid.Coprod.not_fg_ker_of_surjective_commGroup`, `Monoid.Coprod.not_fg_ker_of_surjective_int`.
- `Monoid.Coprod.exists_nontrivial_normal_fg_finiteIndex_coprod_int`, `Monoid.Coprod.exists_nontrivial_normal_not_fg_ker_fold_int`.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Karrass & Solitar 1970](https://doi.org/10.1090/s0002-9947-1970-0260879-9), *The Subgroups of a Free Product of Two Groups with an Amalgamated Subgroup*


### 1-Acylindrical Group Actions on Serre Trees

`PaperLib.GroupTheory.BassSerre.OneAcylindrical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BassSerre/OneAcylindrical.lean) · 26 public theorems · 2 definitions · 839 lines

This module develops the Bass–Serre geometry of **1-acylindrical** group actions on Serre trees (`TauCeti.GTree`), i.e., inversion-free tree actions in which every nonidentity element fixes at most one geometric edge.

**Main declarations**

- `TauCeti.GTree.IsOneAcylindrical`, `TauCeti.GTree.isOneAcylindrical_def`, `TauCeti.GTree.isOneAcylindrical_iff`, `TauCeti.GTree.isOneAcylindrical_iff_geomEdge`, `TauCeti.GTree.IsOneAcylindrical.of_adjacent_darts`, `TauCeti.GTree.IsOneAcylindrical.comap`, `TauCeti.GTree.IsOneAcylindrical.restrictSubgroup`.
- `TauCeti.GTree.IsOneAcylindrical.dist_le_one_of_mem_fixedBy`, `TauCeti.GTree.IsOneAcylindrical.eq_or_eq_or_eq_of_mem_fixedBy`, `TauCeti.GTree.IsOneAcylindrical.finite_fixedBy`, `TauCeti.GTree.IsOneAcylindrical.exists_isHyperbolic_of_not_isEllipticSubgroup`, `TauCeti.GTree.IsElliptic.of_isOfFinOrder`, `TauCeti.GTree.IsElliptic.of_sq_eq_one`.
- `TauCeti.GTree.IsOneAcylindrical.eq_minSet_or_exists_injective_freeGroup_fin_two`.
- `TauCeti.GTree.axisStabilizer`, `TauCeti.GTree.axisStabilizer_def`, `TauCeti.GTree.mem_axisStabilizer_iff`, `TauCeti.GTree.IsOneAcylindrical.eq_one_of_fixes_minSet`, `TauCeti.GTree.IsOneAcylindrical.eq_one_of_isElliptic_of_commute`, `TauCeti.GTree.IsOneAcylindrical.exists_injective_hom_axisStabilizer_int`, `TauCeti.GTree.IsOneAcylindrical.isCyclic_axisStabilizer`, `TauCeti.GTree.IsOneAcylindrical.isMulCommutative_axisStabilizer`, `TauCeti.GTree.IsOneAcylindrical.isHyperbolic_of_mem_axisStabilizer`, `TauCeti.GTree.IsOneAcylindrical.isTISubgroup_axisStabilizer`.
- `TauCeti.GTree.isOneAcylindrical_line`, `TauCeti.GTree.not_isOneAcylindrical_comap_one_line`.

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Sela 1997](https://doi.org/10.1007/s002220050172), *Acylindrical accessibility for groups*; [Culler & Morgan 1987](https://doi.org/10.1112/plms/s3-55.3.571), *Group Actions On R-Trees*


### Segment Actions on Serre Trees and Amalgamated Free Products

`PaperLib.GroupTheory.BassSerre.SegmentSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BassSerre/SegmentSplitting.lean) · 52 public theorems · 29 definitions · 1,074 lines

This module establishes the segment-action half of the one-edge Bass–Serre splitting dictionary, relating geometric-edge-transitive actions on Serre trees without inversions to amalgamated free products (`Monoid.PushoutI`), along with the dichotomy between segment and loop actions:

1. Pullback `TauCeti.GTree.comap` along `φ : G →* H` and isomorphism transport `congrEquiv`.
2. Exclusive dichotomy between `TauCeti.GTree.IsSegmentAction` (`Nat.card V(G \ T) = 2`) and `TauCeti.GTree.IsLoopAction` (`Nat.card V(G \ T) = 1`) for geometric-edge-transitive `G`-trees.
3. Segment Bass–Serre tree `Monoid.PushoutI.bassSerreGTree` of `A ∗_C B`, its global fixed-point criterion (`f.range = ⊤ ∨ g.range = ⊤`), and converse splitting `IsSegmentAction.pushoutIEquiv`.

**Main declarations**

- `TauCeti.GTree.comap`, `TauCeti.GTree.congrEquiv`, `TauCeti.GTree.quotientVertexCongrEquiv`
- `TauCeti.GTree.IsSegmentAction`, `TauCeti.GTree.IsLoopAction`, `TauCeti.GTree.not_isSegmentAction_and_isLoopAction`, `TauCeti.GTree.isSegmentAction_or_isLoopAction`, `TauCeti.GTree.quotientDartEquivBool`, `TauCeti.GTree.IsSegmentAction.quotientVertexEquivBool`, `TauCeti.GTree.IsSegmentAction.card_quotientVertex`, `TauCeti.GTree.IsLoopAction.card_quotientVertex`, `TauCeti.GTree.IsSegmentAction.pushoutIEquiv`
- `Monoid.PushoutI.bassSerreGTree`, `Monoid.PushoutI.bassSerreBaseDart`, `Monoid.PushoutI.bassSerreLeftVertex`, `Monoid.PushoutI.bassSerreRightVertex`, `Monoid.PushoutI.instIsSegmentActionBassSerreGTree`, `Monoid.PushoutI.isEllipticSubgroup_top_bassSerreGTree_iff`, `Monoid.PushoutI.not_isEllipticSubgroup_top_bassSerreGTree_of_ne_top`, `TauCeti.GTree.isLoopAction_and_not_isSegmentAction_line`, `TauCeti.GTree.exists_nontrivial_isSegmentAction_and_not_isLoopAction`

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Bass 1993](https://doi.org/10.1016/0022-4049(93)90085-8), *Covering theory for graphs of groups*


### Subgroup Decompositions on Trees and Kurosh's Subgroup Theorem

`PaperLib.GroupTheory.BassSerre.SubgroupTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BassSerre/SubgroupTheorem.lean) · 52 public theorems · 15 definitions · 976 lines

Restricting an inversion-free action of a group `G` on a Serre tree `T` to any subgroup `H ≤ G` produces an `H`-tree `T.restrictSubgroup H` and a natural quotient covering morphism `T.quotientSubgroupHom H : T.toSerreGraph.quotientGraph H → T.toSerreGraph.quotientGraph G`. This module establishes the conjugate-intersection stabilizer formulas and double-coset fiber bijections for `T.quotientSubgroupHom H`, the free-intersection subgroup theorem together with its torsion-stabilizer and homomorphism-kernel specializations, the free-product splitting of `π₁Tree` when all edge groups are subsingletons, and Kurosh's subgroup theorem both on `G`-trees with trivial dart stabilizers and for arbitrary indexed free products `Monoid.CoprodI`.

**Main declarations**

- `TauCeti.GTree.instIsGraphAction`, `TauCeti.GTree.instHasNoInversions`, `TauCeti.GTree.restrictSubgroup`, `TauCeti.GTree.congrGroup`, `TauCeti.GTree.quotientSubgroupHom`: graph-action instances on `GTree`, subgroup restriction `Res_H^G(T)`, isomorphism transport, and the natural quotient covering morphism `H \ T → G \ T`.
- `TauCeti.GTree.map_stabilizer_subgroup_smul_vertex`, `TauCeti.GTree.stabilizer_restrict_dart`, `TauCeti.GTree.vertexFiberEquivDoubleCoset`, `TauCeti.GTree.geomEdgeFiberEquivDoubleCoset`: conjugate-intersection stabilizer formulas and explicit double-coset bijections onto vertex and geometric-edge fibers of `quotientSubgroupHom`.
- `TauCeti.GTree.isFreeGroup_subgroup_of_inf_stabilizer_eq_bot`, `TauCeti.GTree.isFreeGroup_subgroup_of_torsion_stabilizer`, `TauCeti.GTree.isFreeGroup_subgroup_of_finite_stabilizer`, `TauCeti.GraphOfGroups.π₁Tree.isFreeGroup_ker_of_injective_of`: the free-intersection subgroup theorem and its torsion-stabilizer and homomorphism-kernel specializations.
- `TauCeti.GraphOfGroups.π₁Tree.equivCoprodIFreeGroup`, `TauCeti.GTree.kuroshSubgroupEquiv`, `Monoid.CoprodI.starSerreGraph`, `Monoid.CoprodI.starGraphOfGroups`, `Monoid.CoprodI.starπ₁TreeEquivCoprodI`, `Monoid.CoprodI.bassSerreGTree`, `Monoid.CoprodI.kuroshSubgroupEquiv`, `Monoid.CoprodI.exists_kurosh_decomposition`, `Monoid.CoprodI.exists_nontrivial_free_ker_folding`: splitting of `π₁Tree` over subsingleton edge groups, Kurosh's subgroup theorem on edge-free `G`-trees, Kurosh's subgroup theorem for `Monoid.CoprodI` via the bipartite star `G`-tree, and a nontrivial free-kernel witness on `Multiplicative ℤ ∗ Multiplicative ℤ`.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Bass 1993](https://doi.org/10.1016/0022-4049(93)90085-8), *Covering theory for graphs of groups*; [Kurosch 1934](https://doi.org/10.1007/bf01449159), *Die Untergruppen der freien Produkte von beliebigen Gruppen*


