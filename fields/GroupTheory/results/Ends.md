# Ends

Area `PaperLib.GroupTheory.Ends` of DeepMind's PaperLib: 9 modules, 232 public theorems, 75 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BarycentricDunwoody` | 33 | Barycentric Subdivision of Serre Graphs, Barycentric Dunwoody Trees, and Virtually Free Cuts |
| `DunwoodyTree` | 33 | Dunwoody Structure Trees and Stallings' Torsion-Free Splitting Theorem |
| `FiniteBassSerre` | 2 | Finite Graphs of Finite Groups |
| `GrushkoRank` | 4 | Grushko's Rank Theorem for Binary Free Products |
| `KarrassPietrowskiSolitar` | 1 | Vertex Blowups of Finite Graphs of Groups |
| `Kropholler` | 71 | Relative Almost-Invariant Subsets and the Kropholler Conjecture |
| `NestedCut` | 73 | Almost-Invariant Cuts and Dunwoody's Nested Cut Theorem |
| `StallingsTorsionFree` | 13 | Projective Binary Augmentation Ideals and the Swan–Stallings Freeness Theorem |
| `VirtuallyFreeStructure` | 2 | Karrass–Pietrowski–Solitar Characterization and Virtual Freeness of `SL(2, ℤ)` |

### Barycentric Subdivision of Serre Graphs, Barycentric Dunwoody Trees, and Virtually Free Cuts

`PaperLib.GroupTheory.Ends.BarycentricDunwoody` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Ends/BarycentricDunwoody.lean) · 33 public theorems · 9 definitions · 1,186 lines

This module extends Dunwoody's cut-tree construction from torsion-free groups to arbitrary groups with torsion via first barycentric subdivision of Serre graphs, and proves that every infinite virtually free group admits proper almost-invariant cuts and an inversion-free `G`-tree with finite dart stabilizers and no global fixed vertex:

1. **First barycentric subdivision of a Serre graph** (`TauCeti.SerreGraph.barycentric`, `TauCeti.SerreGraph.Aut.barycentric`, `TauCeti.SerreGraph.barycentricAutHom`, `TauCeti.SerreGraph.barycentricAutHom_equivE_ne_rev`, `TauCeti.SerreGraph.Connected.barycentric`, `TauCeti.SerreGraph.IsAcyclic.barycentric`, `TauCeti.SerreGraph.IsTree.barycentric`): subdividing each geometric edge `{e, rev e}` at its midpoint `Γ.GeomEdge` produces a Serre graph `Γ.barycentric` with vertices `Γ.V ⊕ Γ.GeomEdge` and darts `Γ.E × Bool` on which every automorphism acts without inversions, preserving connectedness, acyclicity, and the tree property.
2. **Barycentric Dunwoody structure trees for arbitrary groups** (`Group.barycentricDunwoodyGTree`, `Group.finite_stabilizer_barycentricDunwoodyGTree_dart`, `Group.not_isEllipticSubgroup_top_barycentricDunwoodyGTree`): applying `barycentric` to the Dunwoody tree `dunwoodySerreGraph` of a nested minimal proper `S`-cut `A` in any group `G` (without torsion-freeness) yields a `TauCeti.GTree G` whose dart stabilizers are finite and in which `G` fixes no vertex.
3. **Proper almost-invariant cuts and splittings for infinite virtually free groups** (`Group.exists_properAlmostInvariant_of_infinite_isVirtuallyFree`, `Group.exists_gTree_finite_dartStabilizer_of_infinite_fg_isVirtuallyFree`): passing to a finite-index free subgroup `H ≃* FreeGroup (Fin r)` (`r ≥ 1`) and pulling back the first-letter ray `startsWith (0, true)` along right-coset representatives yields a proper `S`-almost invariant cut in every infinite virtually free group, and hence an inversion-free `G`-tree with finite dart stabilizers and no global fixed vertex.
4. **Torsion and sharpness witnesses** (`Group.infinite_infiniteDihedral`, `Group.isVirtuallyFree_infiniteDihedral`, `Group.not_isMulTorsionFree_infiniteDihedral`, `Group.exists_barycentricDunwoodyGTree_infiniteDihedral`, `Group.exists_nontrivial_torsion_gTree_finite_dartStabilizer`, `Group.exists_gTree_finite_dartStabilizer_multiplicative_int`, `Group.sharpness_not_infinite_multiplicative_zmodTwo`, `Group.sharpness_not_isVirtuallyFree_multiplicative_prod_int`): concrete `[Nontrivial]` witnesses on the infinite dihedral group (with `2`-torsion), `Multiplicative ℤ`, `Multiplicative (ZMod 2)` (sharpness of `[Infinite]`), and `Multiplicative (ℤ × ℤ)` (sharpness of `[IsVirtuallyFree]`).

**Main declarations**

- `TauCeti.SerreGraph.barycentric`, `TauCeti.SerreGraph.barycentric_V`, `TauCeti.SerreGraph.barycentric_E`, `TauCeti.SerreGraph.barycentric_src_false`, `TauCeti.SerreGraph.barycentric_src_true`, `TauCeti.SerreGraph.barycentric_tgt_false`, `TauCeti.SerreGraph.barycentric_tgt_true`, `TauCeti.SerreGraph.barycentric_rev`.
- `TauCeti.SerreGraph.Aut.geomEdgeEquiv`, `TauCeti.SerreGraph.Aut.barycentric`, `TauCeti.SerreGraph.barycentricAutHom`, `TauCeti.SerreGraph.barycentricAutHom_equivE_ne_rev`, `TauCeti.SerreGraph.Connected.barycentric`, `TauCeti.SerreGraph.IsAcyclic.barycentric`, `TauCeti.SerreGraph.IsTree.barycentric`.
- `Group.barycentricDunwoodyGTree`, `Group.finite_stabilizer_barycentricDunwoodyGTree_dart`, `Group.not_isEllipticSubgroup_top_barycentricDunwoodyGTree`.
- `Group.exists_properAlmostInvariant_of_infinite_isVirtuallyFree`, `Group.exists_gTree_finite_dartStabilizer_of_infinite_fg_isVirtuallyFree`.
- `Group.infinite_infiniteDihedral`, `Group.isVirtuallyFree_infiniteDihedral`, `Group.not_isMulTorsionFree_infiniteDihedral`, `Group.exists_barycentricDunwoodyGTree_infiniteDihedral`, `Group.exists_nontrivial_torsion_gTree_finite_dartStabilizer`, `Group.exists_gTree_finite_dartStabilizer_multiplicative_int`, `Group.sharpness_not_infinite_multiplicative_zmodTwo`, `Group.sharpness_not_isVirtuallyFree_multiplicative_prod_int`.

**Literature-linked results**

- *theorem, exact match* — Tree preservation under barycentric subdivision, inversion-freeness, finite edge stabilizers, and existence of nontrivial G-trees with finite edge stabilizers for infinite finitely generated virtually free groups. (7 declarations; Dunwoody 1979; Dunwoody 1985; Serre 1980; Dicks 1980)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Dicks 1980](https://doi.org/10.1007/bfb0088143), *Groups acting on graphs*; [Dunwoody 1979](https://doi.org/10.1112/plms/s3-38.2.193), *Accessibility and Groups of Cohomological Dimension One*; [Dunwoody 1985](https://doi.org/10.1007/bf01388581), *The accessibility of finitely presented groups*


### Dunwoody Structure Trees and Stallings' Torsion-Free Splitting Theorem

`PaperLib.GroupTheory.Ends.DunwoodyTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Ends/DunwoodyTree.lean) · 33 public theorems · 14 definitions · 1,058 lines

This module constructs Dunwoody's structure `G`-tree `𝒯(A)` for a nested minimal proper cut `A` and proves Stallings' one-edge free-product splitting theorem for torsion-free finitely generated groups admitting a proper almost-invariant cut.

**Main declarations**

- `Group.dunwoodyDirectedCut`, `Group.DunwoodyConsistentOrientation`, `Group.dunwoodySerreGraph`, `Group.dunwoodySerreGraph_isTree`, `Group.dunwoodyGTree`: Dunwoody's structure tree `𝒯(A)` as a `TauCeti.GTree G`.
- `Group.stabilizer_dunwoodyGTree_dart_eq_bot`, `Group.not_isEllipticSubgroup_top_dunwoodyGTree`: triviality of dart stabilizers and absence of global fixed vertices on `𝒯(A)`.
- `Group.coprod_lift_injective_of_ping_pong`, `Group.exists_coprod_splitting_of_properAlmostInvariant`: binary ping-pong lemma on `Monoid.Coprod` and Stallings' torsion-free splitting theorem (`G ≃* H₁ ∗ H₂` with `H₁, H₂` nontrivial, or `G ≃* H₁ ∗ Multiplicative ℤ`).

**Literature-linked results**

- *theorem, exact match* — Proves 𝒯(A) is a tree with trivial edge stabilizers and no global fixed vertex in the torsion-free case, yielding Stallings' free-product splitting theorem from a proper almost-invariant cut. (7 declarations; Stallings 1968; Dunwoody 1979; Dicks 1980)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Dicks 1980](https://doi.org/10.1007/bfb0088143), *Groups acting on graphs*; [Stallings 1971](https://openalex.org/W1551305199), *Group Theory and Three-dimensional Manifolds*; [Dunwoody 1979](https://doi.org/10.1112/plms/s3-38.2.193), *Accessibility and Groups of Cohomological Dimension One*; [Stallings 1968](https://doi.org/10.2307/1970577), *On Torsion-Free Groups with Infinitely Many Ends*


### Finite Graphs of Finite Groups

`PaperLib.GroupTheory.Ends.FiniteBassSerre` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Ends/FiniteBassSerre.lean) · 2 public theorems · 0 definitions · 558 lines

This module proves that the fundamental group of any graph of groups `𝔸` over a finite connected Serre graph `Γ` with finite vertex groups and spanning tree `T` is finitely presented, finitely generated, and virtually free (`TauCeti.GraphOfGroups.pi1Tree_fg_and_isVirtuallyFree_of_finite`).

**Main declarations**

- `TauCeti.GraphOfGroups.pi1Tree_fg_and_isVirtuallyFree_of_finite`

**Literature-linked results**

- *theorem, exact match* — The fundamental group of any finite connected graph of finite groups is finitely generated, finitely presented, and virtually free (Serre, Trees, II.2.6 Prop. 11). (2 declarations; Serre 1980; Karrass, Pietrowski & Solitar 1973)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Dicks 1980](https://doi.org/10.1007/bfb0088143), *Groups acting on graphs*; [Karrass, Pietrowski & Solitar 1973](https://doi.org/10.1017/s1446788700015445), *Finite and infinite cyclic extensions of free groups*


### Grushko's Rank Theorem for Binary Free Products

`PaperLib.GroupTheory.Ends.GrushkoRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Ends/GrushkoRank.lean) · 4 public theorems · 18 definitions · 1,408 lines

This module proves Grushko's finiteness and rank additivity theorem for binary free products `Monoid.Coprod A B` (`Group.rank (Monoid.Coprod A B) = Group.rank A + Group.rank B`) via combinatorial Stallings folding on finite bipartite subgroup carriers.

**Main declarations**

- `Group.fg_of_fg_coprod`: if `Monoid.Coprod A B` is finitely generated, then so are `A` and `B`.
- `Group.fg_coprod_iff`: `Monoid.Coprod A B` is finitely generated iff `A` and `B` are.
- `Group.rank_coprod_eq`: Grushko's rank theorem `Group.rank (Monoid.Coprod A B) = Group.rank A + Group.rank B`.
- `Group.rank_lt_of_mulEquiv_coprod`: nontrivial free-product factors of a finitely generated group are finitely generated of strictly smaller rank.

**Literature-linked results**

- *theorem, exact match* — Grushko's rank theorem (1940), proved via Stallings' combinatorial folding method: A * B is finitely generated iff A and B are, and rank(A * B) = rank(A) + rank(B). (4 declarations; Stallings 1965; Stallings 1983; Lyndon & Schupp 2001)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Stallings 1965](https://doi.org/10.1007/bf01112046), *A topological proof of Grushko's theorem on free products*; [Stallings 1983](https://doi.org/10.1007/bf02095993), *Topology of finite graphs*


### Vertex Blowups of Finite Graphs of Groups

`PaperLib.GroupTheory.Ends.KarrassPietrowskiSolitar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Ends/KarrassPietrowskiSolitar.lean) · 1 public theorems · 5 definitions · 1,418 lines

This module establishes the vertex-blowup theorem for finite graphs of groups (`TauCeti.GraphOfGroups.exists_vertexBlowup_pi1Tree_mulEquiv`): replacing each vertex group `D_v` of a finite connected graph of groups `𝒟` with finite edge groups by a finite connected graph of finite groups `𝒢_v` yields an isomorphic fundamental group over a single finite connected graph of finite groups.

**Main declarations**

- `TauCeti.GraphOfGroups.exists_vertexBlowup_pi1Tree_mulEquiv`

**Literature-linked results**

- *theorem, exact match* — Vertex-blowup theorem for finite graphs of groups: refining each vertex group of a finite graph of groups with finite edge groups into a finite graph of finite groups yields a single finite graph of finite groups with isomorphic π₁. (1 declaration; Karrass, Pietrowski & Solitar 1973; Serre 1980; Dicks 1980)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Dicks 1980](https://doi.org/10.1007/bfb0088143), *Groups acting on graphs*; [Karrass, Pietrowski & Solitar 1973](https://doi.org/10.1017/s1446788700015445), *Finite and infinite cyclic extensions of free groups*


### Relative Almost-Invariant Subsets and the Kropholler Conjecture

`PaperLib.GroupTheory.Ends.Kropholler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Ends/Kropholler.lean) · 71 public theorems · 9 definitions · 1,028 lines

Flags: states conjecture(s)

This module develops Scott's relative calculus of right `H`-coset finite subsets and right `H`-almost invariant subsets for a group pair `(G, H)` (`H ≤ G`), proves finite-order ellipticity on Serre `G`-trees (`TauCeti.GTree.IsElliptic.of_pow_eq_one`), bridges the `H = ⊥` case to directed Cayley edge boundaries (`Group.cutBoundary`, `Group.IsAlmostInvariant`, `Group.IsProperAlmostInvariant`), formulates Kropholler's conjecture (1988) on `G`-trees (`TauCeti.GTree`), and proves base cases together with explicit examples on `ℤ` and `ℤ × ℤ`:

1. **Right `H`-coset finiteness and subgroup index characterization** (`Subgroup.IsRightCosetFinite`, `Subgroup.isRightCosetFinite_univ_iff`, `Subgroup.isRightCosetFinite_coe_iff`): closure under subsets, finite unions, intersections, differences, symmetric differences, right translation, and finite right multiplication, together with the characterization that a subgroup `K ≤ G` is `H`-finite in `G` if and only if `((H ⊓ K).subgroupOf K).FiniteIndex`.
2. **Relative `H`-almost equality, right `H`-almost invariance, and relative finite generation** (`Subgroup.IsAlmostEqual`, `Subgroup.almostEqualSetoid`, `Subgroup.IsRightAlmostInvariant`, `Subgroup.IsProperRightAlmostInvariant`, `Subgroup.IsFinitelyGeneratedOver`): equivalence relation structure of `=ᵃ_H`, invariance under complementation and right translation, stability under `H`-almost equality, and vacuity of proper right `H`-almost invariant sets when `[H.FiniteIndex]`.
3. **Bridge at `H = ⊥` to Cayley cut boundaries** (`Group.isRightAlmostInvariant_bot_iff_isAlmostInvariant`, `Group.isProperRightAlmostInvariant_bot_iff_isProperAlmostInvariant`): for any finite symmetric generating set `S` of `G`, `(⊥ : Subgroup G).IsRightAlmostInvariant A` and `(⊥ : Subgroup G).IsProperRightAlmostInvariant A` agree with `Group.IsAlmostInvariant S A` and `Group.IsProperAlmostInvariant S A`.
4. **The Kropholler Conjecture and base cases** (`Group.KrophollerConjectureFor`, `Group.KrophollerConjectureUniv`, `Group.KrophollerConjecture`, `MulEquiv.krophollerConjectureFor_iff`, `Group.krophollerConjectureFor_of_finiteIndex`, `Group.krophollerConjectureFor_bot_of_fg_torsionFree`, `Group.isProperRightAlmostInvariant_bot_intNonnegRay`, `Group.krophollerConjectureFor_int_bot`, `Group.not_exists_isProperRightAlmostInvariant_bot_z2`): isomorphism invariance, the finite-index base case, Stallings' finitely generated torsion-free base case at `H = ⊥` via Dunwoody's structure tree `Group.dunwoodyGTree`, the example on `Multiplicative ℤ`, and the absence of proper `⊥`-almost invariant sets on `Multiplicative (ℤ × ℤ)`.

**Main declarations**

- `TauCeti.GTree.IsElliptic.of_pow_eq_one`
- `Subgroup.IsRightCosetFinite`, `Subgroup.isRightCosetFinite_univ_iff`, `Subgroup.isRightCosetFinite_coe_iff`
- `Subgroup.IsAlmostEqual`, `Subgroup.almostEqualSetoid`
- `Subgroup.IsRightAlmostInvariant`, `Subgroup.IsProperRightAlmostInvariant`, `Subgroup.IsProperRightAlmostInvariant.isRightAlmostInvariant`, `Subgroup.not_isProperRightAlmostInvariant_of_finiteIndex`
- `Subgroup.IsFinitelyGeneratedOver`, `Subgroup.isFinitelyGeneratedOver_bot_iff_fg`
- `Group.isRightAlmostInvariant_bot_iff_isAlmostInvariant`, `Group.isProperRightAlmostInvariant_bot_iff_isProperAlmostInvariant`
- `Group.KrophollerConjectureFor`, `Group.KrophollerConjectureUniv`, `Group.KrophollerConjecture`
- `MulEquiv.krophollerConjectureFor_iff`, `Group.krophollerConjectureFor_of_finiteIndex`, `Group.krophollerConjectureFor_bot_of_fg_torsionFree`
- `Group.isProperRightAlmostInvariant_bot_intNonnegRay`, `Group.intNonnegRay_mul_bot`, `Group.krophollerConjectureFor_int_bot`, `Group.not_exists_isProperRightAlmostInvariant_bot_z2`

**Literature-linked results**

- *conjecture, exact match* — Kropholler's conjecture (1988): if (G, H) admits a proper right H-almost invariant subset A with A·H = A, then G splits nontrivially on a tree with a vertex fixed by H whose incident edge stabilizers are right H-coset finite. (3 declarations; Kropholler & Roller 1989; Kropholler 1993)
- *theorem, exact match* — Ellipticity of torsion elements on Serre G-trees, bridge at H = ⊥ to Cayley edge boundaries, and proved special cases of Kropholler's conjecture (finite-index H and H = ⊥ for finitely generated torsion-free G via Stallings). (11 declarations; Scott 1977; Kropholler & Roller 1989; Stallings 1968; Serre 1980)

**Sources**: [Dicks 1980](https://doi.org/10.1007/bfb0088143), *Groups acting on graphs*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Scott 1977](https://doi.org/10.1016/0022-4049(77)90051-2), *Ends of pairs of groups*; [Kropholler & Roller 1989](https://doi.org/10.1016/0022-4049(89)90014-5), *Relative ends and duality groups*; [Swarup 1993](https://doi.org/10.1016/0022-4049(93)90071-z), *On the ends of pairs of groups*; [Kropholler 1993](https://doi.org/10.1017/cbo9780511661860.013), *A Group Theoretic Proof of the Torus Theorem*; [Stallings 1968](https://doi.org/10.2307/1970577), *On Torsion-Free Groups with Infinitely Many Ends*


### Almost-Invariant Cuts and Dunwoody's Nested Cut Theorem

`PaperLib.GroupTheory.Ends.NestedCut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Ends/NestedCut.lean) · 73 public theorems · 13 definitions · 1,322 lines

Flags: 1 formalization caveat

This module develops Dunwoody's combinatorial theory of almost-invariant cuts in groups:

1. **Directed edge boundaries and almost-invariant cuts** (`Group.cutBoundary`, `Group.IsAlmostInvariant`, `Group.IsProperCut`, `Group.IsProperAlmostInvariant`, `Group.minCutSize`, `Group.IsMinimalProperCut`, `Group.AreNestedCuts`, `Group.CrossCuts`, `Group.crossingMinimalCuts`): equivariance under complementation and left translation, and pointwise edge submodularity `(cutBoundary S (A ∩ B)).ncard + (cutBoundary S (A ∪ B)).ncard ≤ (cutBoundary S A).ncard + (cutBoundary S B).ncard`.
2. **Connectedness, local finiteness, and Dunwoody's nested cut theorem** (`Group.IsMinimalProperCut.inducedReachable`, `Group.finite_separatingMinimalCuts`, `Group.IsMinimalProperCut.finite_crossingMinimalCuts`, `Group.exists_nested_minimalProperCut`, `Group.finite_smul_eq_or_compl`): induced connectedness of minimal proper cuts and their complements, ultrafilter finiteness of minimal proper cuts separating two group elements, finiteness of the crossing family, existence of a minimal proper cut nested with all its left translates, and finiteness of the unoriented cut stabilizer.
3. **Two-ended positive and one-ended negative witnesses** (`Group.isMinimalProperCut_intNonnegRay`, `Group.not_exists_isProperAlmostInvariant_z2`): minimality of the nonnegative ray `{n ≥ 0}` in `Multiplicative ℤ` of cut size `2`, and absence of proper almost-invariant cuts in `Multiplicative (ℤ × ℤ)`.

**Main declarations**

- `Group.cutBoundary`, `Group.IsAlmostInvariant`, `Group.IsProperCut`, `Group.IsProperAlmostInvariant`, `Group.minCutSize`, `Group.IsMinimalProperCut`
- `Group.AreNestedCuts`, `Group.CrossCuts`, `Group.crossingMinimalCuts`
- `Group.ncard_cutBoundary_inter_add_union_le`, `Group.ncard_cutBoundary_diff_add_ncard_cutBoundary_le`, `Group.IsMinimalProperCut.inter_compl_or_diff`
- `Group.InducedReachable`, `Group.IsMinimalProperCut.inducedReachable`, `Group.eq_or_eq_compl_of_cutBoundary_eq`, `Group.finite_separatingMinimalCuts`, `Group.IsMinimalProperCut.finite_crossingMinimalCuts`, `Group.exists_nested_minimalProperCut`, `Group.finite_smul_eq_or_compl`
- `Group.intStdSymmGen`, `Group.intNonnegRay`, `Group.isMinimalProperCut_intNonnegRay`, `Group.z2StdSymmGen`, `Group.not_exists_isProperAlmostInvariant_z2`

**Literature-linked results**

- *theorem, exact match* — Submodularity of cut boundaries, finiteness of crossing minimal cuts, and Dunwoody's nested cut theorem: every group admitting a proper almost-invariant cut admits a G-nested minimal proper cut. (10 declarations; Dunwoody 1979; Dunwoody 1985; Dicks 1980)

**Sources**: [Dicks 1980](https://doi.org/10.1007/bfb0088143), *Groups acting on graphs*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Dunwoody 1979](https://doi.org/10.1112/plms/s3-38.2.193), *Accessibility and Groups of Cohomological Dimension One*; [Dunwoody 1985](https://doi.org/10.1007/bf01388581), *The accessibility of finitely presented groups*


### Projective Binary Augmentation Ideals and the Swan–Stallings Freeness Theorem

`PaperLib.GroupTheory.Ends.StallingsTorsionFree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Ends/StallingsTorsionFree.lean) · 13 public theorems · 4 definitions · 1,055 lines

This module proves Stallings' characterization of finitely generated free groups among torsion-free groups via projectivity (in particular, freeness) of the binary augmentation ideal `I_G = ker(ε : 𝔽₂[G] → 𝔽₂)` (formalized as `RingHom.ker (augmentation (ZMod 2) G)`).

**Public declarations** (extracted from source; the module docstring lists none)

`exists_properAlmostInvariant_of_not_rightMul`, `exists_properAlmostInvariant_of_projective_ker_augmentation`, `projective_ker_augmentation_of_retract`, `projective_ker_augmentation_of_mulEquiv`, `isFreeGroup_of_fg_torsionFree_projective_ker_augmentation`, `isFreeGroup_of_fg_torsionFree_free_ker_augmentation`, `nonempty_mulEquiv_freeGroup_fin_rank_of_fg_torsionFree_projective_ker_augmentation`, `isFreeGroup_multiplicative_int`, `basisKerAugmentationMultiplicativeInt`, `free_ker_augmentation_multiplicative_int`, `not_isFreeGroup_z2`, `not_projective_ker_augmentation_z2`, `not_isFreeGroup_zmodTwo`, `infiniteDihedralSymmGen`, `exists_properAlmostInvariant_infiniteDihedral`

**Literature-linked results**

- *theorem, exact match* — Stallings–Swan freeness theorem: every finitely generated torsion-free group with projective (or free) augmentation ideal over 𝔽₂ is a free group. (7 declarations; Stallings 1968; Swan 1969; Dunwoody 1979; Dicks 1980)

**Sources**: [Dicks 1980](https://doi.org/10.1007/bfb0088143), *Groups acting on graphs*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Stallings 1968](https://doi.org/10.2307/1970577), *On Torsion-Free Groups with Infinitely Many Ends*; [Swan 1969](https://doi.org/10.1016/0021-8693(69)90030-1), *Groups of cohomological dimension one*; [Dunwoody 1979](https://doi.org/10.1112/plms/s3-38.2.193), *Accessibility and Groups of Cohomological Dimension One*


### Karrass–Pietrowski–Solitar Characterization and Virtual Freeness of `SL(2, ℤ)`

`PaperLib.GroupTheory.Ends.VirtuallyFreeStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Ends/VirtuallyFreeStructure.lean) · 2 public theorems · 3 definitions · 1,036 lines

This module completes the Karrass–Pietrowski–Solitar structure theory built on `PaperLib.GroupTheory.Ends.KarrassPietrowskiSolitar`:

1. **Karrass–Pietrowski–Solitar characterization** (`Group.exists_finite_graphOfGroups_pi1Tree_mulEquiv_of_fg_isVirtuallyFree`): every finitely generated virtually free group `G` is isomorphic to `π₁Tree 𝒢 T.darts` for a graph of groups `𝒢` over a finite connected Serre graph `Γ` with finite vertex groups and spanning tree `T`.
2. **Virtual freeness and finite presentation of `SL(2, ℤ)`** (`Group.isVirtuallyFree_sl2z`): `SL(2, ℤ)` is finitely generated, finitely presented, and virtually free (via `PSL(2, ℤ) ≃* Δ(3, 2, ∞) ≃* (ℤ/3ℤ) ∗ (ℤ/2ℤ)` and congruence level-`5` subgroup `Γ(5)`), yet contains `4`-torsion `ModularGroup.S` and is not a free group.

**Main declarations**

- `Group.exists_finite_graphOfGroups_pi1Tree_mulEquiv_of_fg_isVirtuallyFree`
- `Group.isVirtuallyFree_sl2z`

**Literature-linked results**

- *theorem, exact match* — Karrass–Pietrowski–Solitar characterization (1973): every finitely generated virtually free group is isomorphic to the fundamental group of a finite connected graph of finite groups. (1 declaration; Karrass, Pietrowski & Solitar 1973; Dunwoody 1979; Serre 1980)
- *theorem, exact match* — Virtual freeness of SL₂(ℤ) deduced from its amalgamated free-product presentation C₄ *_{C₂} C₆ (Serre, Trees, I.4.2). (1 declaration; Serre 1980; Karrass, Pietrowski & Solitar 1973)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Dicks 1980](https://doi.org/10.1007/bfb0088143), *Groups acting on graphs*; [Karrass, Pietrowski & Solitar 1973](https://doi.org/10.1017/s1446788700015445), *Finite and infinite cyclic extensions of free groups*; [Dunwoody 1979](https://doi.org/10.1112/plms/s3-38.2.193), *Accessibility and Groups of Cohomological Dimension One*


