# Quiver

Area `PaperLib.Combinatorics.Quiver` of DeepMind's PaperLib: 37 modules, 1,939 public theorems, 569 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BunchyFactor` | 53 | Bunchy Quivers, MacDonald's `B(V)` Factor, and Synchronizing Factor Conjectures |
| `Coalgebra/Admissible` | 2 | Chin–Montgomery Admissible Path Coalgebra Embedding |
| `Coalgebra/Basic` | 32 | The Path Coalgebra of a Quiver |
| `Coalgebra/Deconcat` | 38 | Right-Indexed Path Splitting and Path Deconcatenation |
| `Coalgebra/Grading` | 39 | Length Grading, Filtration, Functoriality, and Cocommutativity of Path Coalgebras |
| `Coalgebra/PathEmbedding` | 60 | Path-Coalgebra Concatenation and Weight-Space Decompositions for Pointed Coalgebras |
| `Coalgebra/Pointed` | 24 | Pointedness, Coradical Filtration, and Admissible Subcoalgebras of Path Coalgebras |
| `Eulerian` | 25 | Balanced Quivers and Directed Multigraph Eulerian Circuits |
| `Fibration` | 64 | Discrete Quiver Fibrations, Incoming Path Trees, Quotient Quivers, and Color Refinement |
| `HigherRankGraph/Defs` | 33 | Higher-Rank Graphs: Core Definitions, $1$-Skeletons, Connectivity, and Higher-Rank Trees |
| `HigherRankGraph/Examples` | 14 | Higher-Rank Graphs: Grid Boxes $\Omega_{k, m}$, Hypercubes, and Planarity of $Q_3$ |
| `HigherRankGraph/Squares` | 23 | Higher-Rank Graphs: Commuting Squares, Local Convexity, and Edge-Level Non-Degeneracy |
| `Homology` | 78 | Integral Quiver Homology, Symmetrized-Path Chains, Quiver Windings, and Pseudotrees |
| `InfinitePath` | 170 | Regular and Singular Vertices, Infinite Rays, and Simple Purely Infinite Quivers |
| `LengthMaximizingInvariant/InvariantSubquiver` | 77 | Step Simulations, Forward Invariants, and Length-Maximizing Subquivers |
| `LengthMaximizingInvariant/MaxPathLength` | 35 | Extremal Path-Length Functionals and Bellman Recursion |
| `LengthMaximizingInvariant/MaximizingPotential` | 50 | Length-Maximizing Invariants, Strong Duality, and Acyclicity Criteria |
| `LengthMaximizingInvariant/StepPotential` | 58 | Weighted Step Potentials, Decreasing Invariants, and Tight Trajectories |
| `MinimalImage` | 47 | Minimal Images for Right-Resolving Quiver Morphisms |
| `MinimalResolvingFactor` | 34 | Minimal Right-Resolving Factors of Finite Quivers |
| `MultigraphJoin` | 55 | Complete Directed Multigraphs, Directed Multigraph Joins, and Disjoint Copies |
| `Noetherian/Basic` | 73 | Outgoing and Incoming Path Posets, Path Ideals, and Left/Right Noetherian Quivers |
| `Noetherian/Decomposition` | 14 | Höinghaus–Richter Ray–Cycle Decomposition and the Finite-Vertex Criterion |
| `Noetherian/GroebnerOrder` | 34 | Lexicographic Gröbner Path Orders and Separating Quiver Witnesses |
| `Noetherian/MaximalPath` | 34 | Maximal Outgoing Paths, Krause's Characterization, and Cycle Out-Degree Bounds |
| `PeriodicGraph/Basic` | 66 | Periodic Quivers, Quotient Coverings, Metric Balls, and the Translation Homomorphism |
| `PeriodicGraph/WalkDecomp` | 34 | Walk Chains, Walkability, Walk Decomposition, Unique Path Lifting, and Witnesses |
| `PrimitivePath/Basic` | 50 | Primitive Closed Paths and Fine–Wilf Period Reduction |
| `PrimitivePath/TailEquiv` | 42 | Cyclic Rotations, Tail Equivalence, and Rationality of Rays |
| `ResolvingMorphism` | 182 | Right-Resolving Morphisms, Path Lifting, Synchronizing Resolvers, and Stability Quotients |
| `RoadColouring` | 17 | Trahtman's Road Colouring Theorem |
| `SkewFlow` | 28 | Skew-Symmetric Flow Rounding on Locally Finite Quivers |
| `Subpath` | 124 | Levi Equidivisibility, the Subpath Poset, Arrow Avoidance, and Path Overlaps |
| `SynchronizingExtension` | 6 | Adler–Goodwyn–Weiss Common Synchronizing Extensions |
| `Tensor` | 110 | Quiver Morphisms over Fixed Vertices, Quiver Tensor Products, Double Quivers, and Schurian Quivers |
| `TransferMatrix` | 62 | Transfer-Matrix Method, Layered Walks, and Multigraph Adjacency Powers |
| `Unicursal` | 52 | Unicursal Paths, Flow Balance, Swan's Parity Theorem, and Disconnecting Arrows |

### Bunchy Quivers, MacDonald's `B(V)` Factor, and Synchronizing Factor Conjectures

`PaperLib.Combinatorics.Quiver.BunchyFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/BunchyFactor.lean) · 53 public theorems · 18 definitions · 1,423 lines

Flags: states conjecture(s)

This module develops the theory of bunchy, almost bunchy, and weakly almost bunchy finite quivers, constructs MacDonald's maximal right-resolving bunchy factor `B(V)` together with its universal factorization and minimal-synchronizing uniqueness theorems, and formulates the O'Brien–Gormley (`OG`) and bunchy factor conjectures along with their structural implications:

1. **Universe transfer for finite quivers** (`Quiver.exists_equiv_typeZero`, `Quiver.exists_equiv_of_lift`): shrinking arbitrary finite quivers to `Type 0` with `Quiver.{0}` and lifting `Type 0` finite quivers to any target universe pair `(u, v)`.
2. **Bunchy, almost bunchy, and weakly almost bunchy quivers** (`Quiver.IsBunchy`, `Quiver.IsAlmostBunchy`, `Quiver.IsWeaklyAlmostBunchy`): bijectivity of `minimalResolvingMap V` on every follower set, hierarchy of the three notions, isomorphism invariance, preservation under right-resolving factors (`Quiver.IsBunchy.isBunchy_of_factor`), and concrete checks on `SingleObj (Fin k)`, `TwoCycleVertex`, and `TwoResetVertex`.
3. **Bunchy congruences and MacDonald's `B(V)` theorem** (`Quiver.HasBunchyCollapse`, `Quiver.bunchySetoid`, `Quiver.BunchyFactor`, `Quiver.IsBunchy.factor_through_bunchyFactor`, `Quiver.exists_unique_bunchyFactor`, `Quiver.unique_minimal_sync_bunchy_factor`, `Quiver.bunchyFactor_equiv_singleObj_of_isAperiodic`): quotient characterization of bunchiness, existence of the coarsest/finest bunchy congruence `bunchySetoid V`, universal factorization of right resolvers to bunchy targets through `B(V)`, uniqueness of minimal synchronizing bunchy factors, and single-bouquet collapse in the aperiodic constant-outdegree case.
4. **Minimal synchronizing factors and open conjectures** (`Quiver.IsMinimalSyncFactor`, `Quiver.exists_minimalSyncFactor_le`, `Quiver.OGConjecture`, `Quiver.BunchyFactorConjecture₀`, `Quiver.BunchyFactorConjecture`, `Quiver.bunchyFactorConjecture₀_iff_bunchyFactorConjecture`, `Quiver.bunchyFactorConjecture_imp_ogConjecture`): equivalence between the existential and canonical `B(V)` formulations of the bunchy factor conjecture and proof that it implies the O'Brien–Gormley conjecture in every universe.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_equiv_typeZero`, `exists_equiv_of_lift`, `IsBunchy`, `isBunchy_iff`, `isBunchy_iff_injOn_followerSet`, `isBunchy_iff_forall_followerSet_ncard`, `IsBunchy.ncard_preimage_inter_followerSet_le_one`, `IsAlmostBunchy`, `isAlmostBunchy_iff`, `IsWeaklyAlmostBunchy`, `isWeaklyAlmostBunchy_iff`, `IsBunchy.isAlmostBunchy`, `IsAlmostBunchy.isWeaklyAlmostBunchy`, `IsBunchy.isWeaklyAlmostBunchy`, `IsBunchy.isBunchy_of_factor`, `isBunchy_iff`, `isAlmostBunchy_iff`, `isWeaklyAlmostBunchy_iff`, `isBunchy_singleObj_fin`, `isBunchy_twoCycleVertex`, `not_isBunchy_twoResetVertex`, `not_isWeaklyAlmostBunchy_twoResetVertex`, `not_isAlmostBunchy_twoResetVertex`, `HasBunchyCollapse`, `hasBunchyCollapse_iff`, `isBunchy_congruenceQuotient_iff`, `bunchySetoid`, `bunchySetoid_le_maxRightResolvingSetoid`, `bunchySetoid_hasBunchyCollapse`, `bunchySetoid_isRightResolvingCongruence`, `BunchyFactor`, `bunchyFactorMap`, `bunchyFactorMap_surjective`, `bunchyFactorMap_eq_iff`, `bunchyFactorPrefunctor`, `bunchyFactorPrefunctor_obj`, `bunchyFactorPrefunctor_isRightResolver`, `isRightResolvingFactor_bunchyFactor`, `BunchyFactor.isBunchy`, `BunchyFactor.isStronglyConnected` …

**Literature-linked results**

- *theorem, close match* — Proves universal factorization through B(V), uniqueness of bunchy minimal synchronizing factors, and structural equivalences between the O'Brien-Gormley and bunchy factor conjectures. (53 declarations; Ashley, Marcus & Tuncel 1997; Trahtman 2009; O'Brien 1981)
- *conjecture, close match* — Formalizes the open O'Brien-Gormley conjecture asserting that every finite strongly connected quiver admits a unique minimal synchronizing right-resolving factor up to isomorphism. (1 declaration; O'Brien 1981; Trahtman 2009)
- *conjecture, close match* — Formalizes the existential Bunchy Factor Conjecture asserting that every finite strongly connected quiver admits a bunchy synchronizing right-resolving factor. (1 declaration; Ashley, Marcus & Tuncel 1997; Trahtman 2009)
- *conjecture, close match* — Formalizes the canonical Bunchy Factor Conjecture asserting that MacDonald's maximal right-resolving bunchy factor is synchronizing for every finite strongly connected quiver. (1 declaration; Ashley, Marcus & Tuncel 1997; Adler, Goodwyn & Weiss 1977)

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Assem, Skowronski & Simson 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Ashley, Marcus & Tuncel 1997](https://doi.org/10.1017/s0143385797069745), *The classification of one-sided Markov chains*; [Adler, Goodwyn & Weiss 1977](https://doi.org/10.1007/bf02761605), *Equivalence of topological Markov shifts*; [Trahtman 2009](https://doi.org/10.1007/s11856-009-0062-5), *The road coloring problem*; [O'Brien 1981](https://doi.org/10.1007/bf02762860), *The road-colouring problem*


### Chin–Montgomery Admissible Path Coalgebra Embedding

`PaperLib.Combinatorics.Quiver.Coalgebra.Admissible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/Coalgebra/Admissible.lean) · 2 public theorems · 6 definitions · 903 lines

This module proves the Chin–Montgomery embedding theorem for pointed coalgebras: every pointed coalgebra `C` over a field `K` admits an injective coalgebra morphism into the path coalgebra `PathCoalgebra K (GroupLike K C)` of its Gabriel quiver whose image is an admissible subcoalgebra.

**Main results**

- `Quiver.PathCoalgebra.exists_admissible_pathCoalgebra_embedding`: Chin–Montgomery embedding theorem — every pointed `K`-coalgebra `C` embeds into the path coalgebra of a quiver on `GroupLike K C` as an admissible subcoalgebra.
- `Quiver.PathCoalgebra.lineQuiver_two_admissible_witness_rat`: concrete rational witness on `TauCeti.LineQuiver 2` separating the admissible subcoalgebra `⊤` from the non-admissible coradical `vertexSubcoalgebra`.

**Literature-linked results**

- *theorem, exact match* — Proves the Chin-Montgomery embedding theorem realizing every pointed coalgebra over a field as an admissible subcoalgebra of the path coalgebra of its Gabriel quiver. (2 declarations; Chin & Montgomery 1997; Cibils & Rosso 2002; Simson 2001)

**Sources**: [Assem, Skowronski & Simson 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Chin & Montgomery 1997](https://doi.org/10.1090/amsip/004/03), *Basic coalgebras*; [Cibils & Rosso 2002](https://doi.org/10.1016/s0021-8693(02)00080-7), *Hopf quivers*; [Simson 2001](https://doi.org/10.4064/cm90-1-9), *Coalgebras, comodules, pseudocompact algebras and tame comodule type*


### The Path Coalgebra of a Quiver

`PaperLib.Combinatorics.Quiver.Coalgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/Coalgebra/Basic.lean) · 32 public theorems · 9 definitions · 501 lines

This module constructs the path coalgebra `Quiver.PathCoalgebra R V` of an arbitrary universe-polymorphic quiver `V` over a commutative semiring `R`, endowed with its free `R`-module basis indexed by `TauCeti.Quiver.TotalPath V`, length-`0` counit, and path-deconcatenation coproduct.

**Main declarations**

- `Quiver.PathCoalgebra`, `Quiver.PathCoalgebra.single`, `Quiver.PathCoalgebra.ofPath`, `Quiver.PathCoalgebra.ofVertex`, `Quiver.PathCoalgebra.ofArrow`, `Quiver.PathCoalgebra.basis`: carrier, canonical basis, linear independence, and `[Nontrivial]` instance.
- `Quiver.PathCoalgebra.counit`, `Quiver.PathCoalgebra.comul`, `Quiver.PathCoalgebra.instCoalgebraStruct`, `Quiver.PathCoalgebra.instCoalgebra`: counit, path-deconcatenation coproduct, and coassociative counital `Coalgebra` structure.
- `Quiver.PathCoalgebra.isGroupLikeElem_ofVertex`, `Quiver.PathCoalgebra.comul_ofArrow`, `Quiver.PathCoalgebra.comul_ofTwoArrows`, `Quiver.PathCoalgebra.not_isGroupLikeElem_ofPath_of_length_pos`, `Quiver.PathCoalgebra.not_isGroupLikeElem_ofArrow`: explicit degree-`0`, degree-`1`, and degree-`2` coproduct and group-like characterizations.

**Literature-linked results**

- *theorem, close match* — Proves coassociativity, counitality, group-like vertex identities, and skew-primitive arrow comultiplication formulas for quiver path coalgebras. (32 declarations; Chin & Montgomery 1997; Cibils & Rosso 2002; Chin 2002)

**Sources**: [Assem, Skowronski & Simson 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Chin & Montgomery 1997](https://doi.org/10.1090/amsip/004/03), *Basic coalgebras*; [Simson 2001](https://doi.org/10.4064/cm90-1-9), *Coalgebras, comodules, pseudocompact algebras and tame comodule type*; [Cibils & Rosso 2002](https://doi.org/10.1016/s0021-8693(02)00080-7), *Hopf quivers*; [Chin 2002](https://doi.org/10.1081/agb-120013219), *Hereditary and path coalgebras*


### Right-Indexed Path Splitting and Path Deconcatenation

`PaperLib.Combinatorics.Quiver.Coalgebra.Deconcat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/Coalgebra/Deconcat.lean) · 38 public theorems · 5 definitions · 439 lines

This module develops cast-free right-indexed splitting of directed paths `Quiver.Path.splitRight` and `(i, j)`-deconcatenation on `TauCeti.Quiver.TotalPath` for an arbitrary universe-polymorphic quiver `V`. Every directed path of length `i + j` splits uniquely into a prefix of length `i` and a suffix of length `j`, inducing an explicit bijection `TauCeti.Quiver.TotalPath.deconcatEquiv`, commuting naturally with arbitrary quiver prefunctors `φ : V ⥤q W`, and satisfying the three-fold coassociativity identities that underlie the path coalgebra coproduct.

**Main declarations**

- `Quiver.Path.splitRight`, `Quiver.Path.eq_splitRight_of_comp_eq`, `Quiver.Path.mapPath_splitRight`: cast-free structural right-splitting of `p : Path a b` at suffix length `j ≤ p.length`, uniqueness, and prefunctor naturality.
- `TauCeti.Quiver.TotalPath.deconcatLeft`, `TauCeti.Quiver.TotalPath.deconcatRight`, `TauCeti.Quiver.TotalPath.deconcat`, `TauCeti.Quiver.TotalPath.deconcatEquiv`: `(i, j)`-deconcatenation of total paths and the concatenation bijection.
- `TauCeti.Quiver.TotalPath.mapTotalPath_deconcatLeft`, `TauCeti.Quiver.TotalPath.mapTotalPath_deconcatRight`, `TauCeti.Quiver.TotalPath.mapTotalPath_deconcat`: naturality of deconcatenation along arbitrary prefunctors.
- `TauCeti.Quiver.TotalPath.deconcatLeft_deconcatLeft`, `TauCeti.Quiver.TotalPath.deconcatRight_deconcatLeft_eq_deconcatLeft_deconcatRight`, `TauCeti.Quiver.TotalPath.deconcatRight_deconcatRight`: 3-fold coassociativity laws.
- `TauCeti.Quiver.TotalPath.exists_deconcat_one_one_lineQuiver_three`: nontrivial `(1, 1)`-deconcatenation witness on `TauCeti.LineQuiver 3`.

**Literature-linked results**

- *theorem, close match* — Proves uniqueness of fixed-length path splittings, naturality along quiver prefunctors, and three-fold coassociativity of path deconcatenation. (38 declarations; Chin & Montgomery 1997; Cibils & Rosso 2002)

**Sources**: [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Chin & Montgomery 1997](https://doi.org/10.1090/amsip/004/03), *Basic coalgebras*; [Cibils & Rosso 2002](https://doi.org/10.1016/s0021-8693(02)00080-7), *Hopf quivers*


### Length Grading, Filtration, Functoriality, and Cocommutativity of Path Coalgebras

`PaperLib.Combinatorics.Quiver.Coalgebra.Grading` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/Coalgebra/Grading.lean) · 39 public theorems · 6 definitions · 462 lines

This module develops the internal path-length direct-sum grading, the exhaustive coalgebra filtration, unrestricted covariant `CoalgHom` / `CoalgEquiv` functoriality along arbitrary quiver prefunctors `φ : V ⥤q W`, and the cocommutativity self-loop obstruction with `[Nontrivial]` witnesses for `Quiver.PathCoalgebra R V`.

**Main declarations**

- `Quiver.PathCoalgebra.grade`, `Quiver.PathCoalgebra.grade_def`, `Quiver.PathCoalgebra.lengthFiltration`, `Quiver.PathCoalgebra.lengthFiltration_def`, `Quiver.PathCoalgebra.mem_grade_iff`, `Quiver.PathCoalgebra.ofPath_mem_grade`, `Quiver.PathCoalgebra.ofPath_mem_grade_of_length`, `Quiver.PathCoalgebra.ofPath_mem_grade_iff`, `Quiver.PathCoalgebra.ofVertex_mem_grade_zero`, `Quiver.PathCoalgebra.ofArrow_mem_grade_one`, `Quiver.PathCoalgebra.mem_lengthFiltration_iff`, `Quiver.PathCoalgebra.ofPath_mem_lengthFiltration`, `Quiver.PathCoalgebra.isInternal_grade`, `Quiver.PathCoalgebra.grade_le_lengthFiltration`, `Quiver.PathCoalgebra.lengthFiltration_mono`, `Quiver.PathCoalgebra.iSup_lengthFiltration_eq_top`, `Quiver.PathCoalgebra.comul_mem_grade`, `Quiver.PathCoalgebra.comul_mem_lengthFiltration`: internal length grading, basis support characterizations, and exhaustive coalgebra filtration.
- `Quiver.PathCoalgebra.map`, `Quiver.PathCoalgebra.map_def`, `Quiver.PathCoalgebra.map_ofPath`, `Quiver.PathCoalgebra.map_single`, `Quiver.PathCoalgebra.map_ofVertex`, `Quiver.PathCoalgebra.map_ofArrow`, `Quiver.PathCoalgebra.map_congr`, `Quiver.PathCoalgebra.map_id`, `Quiver.PathCoalgebra.map_comp`, `Quiver.PathCoalgebra.map_mem_grade`, `Quiver.PathCoalgebra.map_mem_lengthFiltration`, `Quiver.PathCoalgebra.mapEquiv`, `Quiver.PathCoalgebra.mapEquiv_def`, `Quiver.PathCoalgebra.mapEquiv_apply`, `Quiver.PathCoalgebra.mapEquiv_symm`, `Quiver.PathCoalgebra.mapEquiv_symm_apply`, `Quiver.PathCoalgebra.mapEquiv_id`, `Quiver.PathCoalgebra.mapEquiv_comp`: unrestricted covariant `CoalgHom` and `CoalgEquiv` functoriality along quiver prefunctors.
- `Quiver.PathCoalgebra.isEmpty_hom_of_comm_comul`, `Quiver.PathCoalgebra.isEmpty_hom_of_isCocomm`, `Quiver.PathCoalgebra.instIsCocommEmpty`, `Quiver.PathCoalgebra.comm_comul_empty_bool`, `Quiver.PathCoalgebra.not_isCocomm_lineQuiver_two`, `Quiver.PathCoalgebra.not_comm_comul_rat_lineQuiver_two`, `Quiver.PathCoalgebra.exists_isGroupLikeElem_lineQuiver_two`, `Quiver.PathCoalgebra.exists_ne_zero_not_isGroupLikeElem_lineQuiver_two`: cocommutativity self-loop obstruction and `[Nontrivial]` cocommutativity and group-like witnesses.

**Literature-linked results**

- *theorem, close match* — Proves graded comultiplication compatibility, unrestricted prefunctor functoriality, and characterization of cocommutative path coalgebras by emptiness of arrows. (39 declarations; Chin & Montgomery 1997; Simson 2001; Cibils & Rosso 2002)

**Sources**: [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Assem, Skowronski & Simson 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Chin & Montgomery 1997](https://doi.org/10.1090/amsip/004/03), *Basic coalgebras*; [Chin 2002](https://doi.org/10.1081/agb-120013219), *Hereditary and path coalgebras*; [Simson 2001](https://doi.org/10.4064/cm90-1-9), *Coalgebras, comodules, pseudocompact algebras and tame comodule type*; [Cibils & Rosso 2002](https://doi.org/10.1016/s0021-8693(02)00080-7), *Hopf quivers*


### Path-Coalgebra Concatenation and Weight-Space Decompositions for Pointed Coalgebras

`PaperLib.Combinatorics.Quiver.Coalgebra.PathEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/Coalgebra/PathEmbedding.lean) · 60 public theorems · 23 definitions · 1,229 lines

This module provides reusable paper-independent building blocks for constructing coalgebra homomorphisms from a pointed coalgebra `C` into a quiver path coalgebra `Quiver.PathCoalgebra K V`:

1. **Bilinear path concatenation and left starting-vertex coaction (`pathConcat`, `leftStart`)**: the bilinear map `pathConcat` concatenating composable paths in `PathCoalgebra K V` (respecting path-length grading) and the left starting-vertex coaction `leftStart` satisfying the arrow-prefix deconcatenation identity `comul_pathConcat_ofArrow`.
2. **Retraction-induced weight decompositions (`PointedDecomposition`)**: given a coalgebra retraction `δ : C →ₗc[K] (GroupLike K C →₀ K)` on a pointed coalgebra `C`, packages the idempotent projection `p₀`, augmentation projection `pI`, reduced comultiplication `Δbar`, mutually commuting orthogonal left/right weight projectors `L a` and `R b`, finite support maps `lam₀` and `ρ₀`, weight subspaces `Iab a b`, degree-`1` weight subspaces `I1ab a b`, the Gabriel quiver `gabrielQuiver`, and the linear degree-`1` arrow map `f₁` together with its grading, weight, and comultiplication identities.

**Main declarations**

- `Quiver.PathCoalgebra.pathConcat`, `Quiver.PathCoalgebra.pathConcat_ofPath`, `Quiver.PathCoalgebra.pathConcat_ofArrow_ofVertex`, `Quiver.PathCoalgebra.pathConcat_mem_grade`.
- `Quiver.PathCoalgebra.leftStart`, `Quiver.PathCoalgebra.leftStart_ofPath`, `Quiver.PathCoalgebra.leftStart_pathConcat_ofArrow`, `Quiver.PathCoalgebra.comul_pathConcat_ofArrow`.
- `Quiver.PathCoalgebra.PointedDecomposition` and its API (`p₀`, `pI`, `I`, `eFn`, `L`, `R`, `lam₀`, `ρ₀`, `Δbar`, `Iab`, `I1ab`, `gabrielQuiver`, `arrowBasis`, `arrowProj`, `f₁`, and their algebraic and coalgebraic laws).

**Literature-linked results**

- *theorem, close match* — Proves bicomodule projection identities, coassociativity of reduced comultiplication, and comultiplication compatibility for path-concatenated degree-one maps. (60 declarations; Chin & Montgomery 1997; Radford 1982; Simson 2001)

**Sources**: [Assem, Skowronski & Simson 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Chin & Montgomery 1997](https://doi.org/10.1090/amsip/004/03), *Basic coalgebras*; [Radford 1982](https://doi.org/10.1016/0021-8693(82)90274-5), *On the structure of pointed coalgebras*; [Simson 2001](https://doi.org/10.4064/cm90-1-9), *Coalgebras, comodules, pseudocompact algebras and tame comodule type*


### Pointedness, Coradical Filtration, and Admissible Subcoalgebras of Path Coalgebras

`PaperLib.Combinatorics.Quiver.Coalgebra.Pointed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/Coalgebra/Pointed.lean) · 24 public theorems · 6 definitions · 579 lines

This module establishes the fundamental coradical structure of the quiver path coalgebra `Quiver.PathCoalgebra` over a commutative semiring `R` and over an arbitrary field `K` under standard Lean axioms:

1. **Vertex subcoalgebra and set-like coalgebra retraction (`vertexSubcoalgebra`, `vertexIncl`, `vertexRetraction`, `vertexEquiv`)**: over any commutative semiring `R`, the degree-`0` component `grade R V 0` forms a subcoalgebra admitting a canonical coalgebra inclusion `vertexIncl R V : (V →₀ R) →ₗc[R] PathCoalgebra R V` and retraction `vertexRetraction R V : PathCoalgebra R V →ₗc[R] (V →₀ R)` annihilating all paths of positive length; over a field `K`, this corestricts to a coalgebra equivalence `vertexEquiv K V : (V →₀ K) ≃ₗc[K] vertexSubcoalgebra K V`.
2. **Group-likes, pointedness, coradical, and coradical filtration over a field `K`**: `PathCoalgebra K V` is pointed (`isPointed`), its coradical equals `vertexSubcoalgebra K V` (`coradical_eq_vertexSubcoalgebra`), its group-like elements are precisely the vertex basis elements (`isGroupLikeElem_iff_exists_ofVertex`, `groupLikeEquiv`), and its coradical filtration coincides termwise with the path-length filtration (`coradicalFiltration_eq_lengthFiltration`).
3. **Admissible subcoalgebras (`IsAdmissibleSubcoalgebra`)**: a subcoalgebra `D` of `PathCoalgebra K V` is admissible iff it contains all vertex basis elements and all arrow basis elements, equivalently `Coalgebra.coradicalFiltration K (PathCoalgebra K V) 1 ≤ D` (`isAdmissibleSubcoalgebra_iff`).

**Main declarations**

- `Quiver.PathCoalgebra.vertexSubcoalgebra`, `Quiver.PathCoalgebra.vertexSubcoalgebra_toSubmodule`, `Quiver.PathCoalgebra.mem_vertexSubcoalgebra_iff`, `Quiver.PathCoalgebra.ofVertex_mem_vertexSubcoalgebra`.
- `Quiver.PathCoalgebra.vertexIncl`, `Quiver.PathCoalgebra.vertexIncl_def`, `Quiver.PathCoalgebra.vertexIncl_single`, `Quiver.PathCoalgebra.vertexIncl_apply`, `Quiver.PathCoalgebra.range_vertexIncl`, `Quiver.PathCoalgebra.vertexIncl_injective`.
- `Quiver.PathCoalgebra.vertexRetraction`, `Quiver.PathCoalgebra.vertexRetraction_def`, `Quiver.PathCoalgebra.vertexRetraction_ofPath`, `Quiver.PathCoalgebra.vertexRetraction_ofVertex`, `Quiver.PathCoalgebra.vertexRetraction_ofArrow`, `Quiver.PathCoalgebra.vertexRetraction_comp_vertexIncl`, `Quiver.PathCoalgebra.vertexRetraction_surjective`.
- `Quiver.PathCoalgebra.vertexEquiv`, `Quiver.PathCoalgebra.coe_vertexEquiv_apply`, `Quiver.PathCoalgebra.vertexEquiv_symm_apply`.
- `Quiver.PathCoalgebra.isPointed`, `Quiver.PathCoalgebra.coradical_eq_vertexSubcoalgebra`, `Quiver.PathCoalgebra.isGroupLikeElem_iff_exists_ofVertex`, `Quiver.PathCoalgebra.groupLikeEquiv`, `Quiver.PathCoalgebra.val_groupLikeEquiv_apply`, `Quiver.PathCoalgebra.coradicalFiltration_eq_lengthFiltration`.
- `Quiver.PathCoalgebra.IsAdmissibleSubcoalgebra`, `Quiver.PathCoalgebra.isAdmissibleSubcoalgebra_def`, `Quiver.PathCoalgebra.isAdmissibleSubcoalgebra_iff`, `Quiver.PathCoalgebra.isAdmissibleSubcoalgebra_top`.

**Literature-linked results**

- *theorem, exact match* — Proves that quiver path coalgebras over fields are pointed with coradical equal to the vertex span and coradical filtration coinciding with the path-length filtration. (24 declarations; Chin & Montgomery 1997; Simson 2001; Chin 2002)

**Sources**: [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Assem, Skowronski & Simson 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Chin & Montgomery 1997](https://doi.org/10.1090/amsip/004/03), *Basic coalgebras*; [Radford 1982](https://doi.org/10.1016/0021-8693(82)90274-5), *On the structure of pointed coalgebras*; [Simson 2001](https://doi.org/10.4064/cm90-1-9), *Coalgebras, comodules, pseudocompact algebras and tame comodule type*; [Chin 2002](https://doi.org/10.1081/agb-120013219), *Hereditary and path coalgebras*


### Balanced Quivers and Directed Multigraph Eulerian Circuits

`PaperLib.Combinatorics.Quiver.Eulerian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/Eulerian.lean) · 25 public theorems · 11 definitions · 884 lines

This module develops finite-degree sum formulas, active vertices, and directed Eulerian circuits for finite quivers (directed multigraphs permitting self-loops and parallel arrows), building on `Quiver.Path`, `Quiver.Path.toTotalList`, `Quiver.inDegree`, `Quiver.outDegree`, `Quiver.IsBalanced`, and `TauCeti.Quiver.underlyingGraph`:

1. **Active vertices, finite degree sums, and Eulerian trails**: `Quiver.IsActive`, `Quiver.outDegree_eq_sum_card`, `Quiver.inDegree_eq_sum_card`, `Quiver.arrowCount`, `Quiver.IsEulerianTrail`, and `Quiver.HasEulerianCircuit`.
2. **Cut balance and reachability symmetry**: `Quiver.IsBalanced.sum_out_eq_sum_in`, `Quiver.IsBalanced.reachable_symm`, and `Quiver.IsBalanced.reachable_iff_underlyingGraph`.
3. **Euler's directed multigraph circuit theorem**: `Quiver.exists_closed_isEulerianTrail_iff`, `Quiver.hasEulerianCircuit_iff_of_isWeaklyConnected`, and nontrivial parallel-arrow and disconnected witnesses.

**Main declarations**

- `Quiver.IsActive`, `Quiver.outDegree_eq_sum_card`, `Quiver.inDegree_eq_sum_card`, `Quiver.arrowCount`, `Quiver.IsEulerianTrail`, `Quiver.HasEulerianCircuit`
- `Quiver.IsBalanced.reachable_symm`, `Quiver.IsBalanced.reachable_iff_underlyingGraph`
- `Quiver.exists_closed_isEulerianTrail_iff`, `Quiver.hasEulerianCircuit_iff_of_isWeaklyConnected`
- `Quiver.ParallelTwoVertex`, `Quiver.exists_parallel_eulerian_witness`, `Quiver.DisconnectedBalancedVertex`, `Quiver.exists_disconnected_balanced_witness`

**Literature-linked results**

- *theorem, close match* — Proves degree-sum identities, symmetry of reachability on balanced finite quivers, and the Eulerian circuit characterization for weakly connected balanced quivers. (25 declarations; Swan 1963; Tutte 1954)

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Swan 1963](https://doi.org/10.1090/s0002-9939-1963-0149468-6), *An application of graph theory to algebra*; [Tutte 1954](https://doi.org/10.4153/cjm-1954-010-9), *A Contribution to the Theory of Chromatic Polynomials*


### Discrete Quiver Fibrations, Incoming Path Trees, Quotient Quivers, and Color Refinement

`PaperLib.Combinatorics.Quiver.Fibration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/Fibration.lean) · 64 public theorems · 35 definitions · 1,183 lines

This module develops discrete in-fibrations (`Prefunctor.IsInFibration`), incoming path trees (`Quiver.PathCostar`), balanced colorings (`Quiver.IsBalancedColoring`), representative-normalized quotient quivers (`Quiver.BalancedQuotient`), colored quiver fibrations (`Prefunctor.IsColoredInFibration`), and finite color refinement (`Quiver.colorRefine`) on arbitrary and finite quivers.

**Main declarations**

- `Prefunctor.IsInFibration`, `Prefunctor.IsOutFibration`, `Prefunctor.IsFibrationSymmetry`: discrete in-fibrations (`costar` bijectivity), out-fibrations (`star` bijectivity), and surjective minimal discrete in-fibrations.
- `Prefunctor.IsInFibration.costarEquiv`, `Prefunctor.IsInFibration.existsUnique_lift`, `Prefunctor.IsInFibration.map_injective`: local incoming-star equivalence, unique incoming arrow lifting, and hom-set faithfulness.
- `Quiver.PathCostar`, `Prefunctor.pathCostar`, `Prefunctor.pathCostar_injective`, `Prefunctor.pathCostar_surjective`, `Prefunctor.IsInFibration.pathCostarEquiv`, `Prefunctor.IsInFibration.pathCostarEquivOfObjEq`: universal incoming path trees and unique incoming path lifting along fibres.
- `Quiver.inColorCount`, `Quiver.inColorMultiset`, `Quiver.IsBalancedColoring`, `Prefunctor.IsInFibration.isBalancedColoring`: incoming color multiplicities and the balanced (in-equitable) partition property of discrete in-fibrations.
- `Quiver.BalancedQuotient`, `Quiver.BalancedQuotient.proj`, `Quiver.BalancedQuotient.proj_surjective`, `Quiver.BalancedQuotient.proj_isInFibration`, `Quiver.BalancedQuotient.card_hom_proj`, `Quiver.BalancedQuotient.card_end_proj`: representative-normalized quotient quivers, their canonical discrete in-fibration projections, and arrow/self-loop multiplicities.
- `Prefunctor.IsColoredInFibration`, `Quiver.canonicalCode`, `Quiver.refinePartitionStep`, `Quiver.colorRefine`, `Quiver.isBalancedColoring_colorRefine`, `Quiver.colorRefine_eq_iff_exists_isColoredInFibration`, `Prefunctor.IsColoredInFibration.colorRefine_obj_eq_self`, `Quiver.fibrationColor`, `Prefunctor.IsInFibration.fibrationColor_obj_eq_self`, `Quiver.fibrationQuotient`, `Quiver.fibrationQuotientProj`, `Quiver.fibrationQuotientProj_isFibrationSymmetry`: finite color refinement, termination in at most `|U|^2` steps, and coarsest-balanced universality.

**Literature-linked results**

- *theorem, close match* — Proves unique incoming-path lifting, equivalence between coverings and bi-fibrations, balanced-quotient universal properties, and coarsest balanced partition convergence of color refinement. (64 declarations; Boldi & Vigna 2002; Grohe, Kersting, Mladenov & Selman 2014; Bongartz & Gabriel 1982)

**Sources**: [Assem, Skowronski & Simson 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Boldi & Vigna 2002](https://doi.org/10.1016/s0012-365x(00)00455-6), *Fibrations of graphs*; [Grohe, Kersting, Mladenov & Selman 2014](https://doi.org/10.1007/978-3-662-44777-2_42), *Dimension Reduction via Colour Refinement*; [Bongartz & Gabriel 1982](https://doi.org/10.1007/bf01396624), *Covering spaces in representation-theory*


### Higher-Rank Graphs: Core Definitions, $1$-Skeletons, Connectivity, and Higher-Rank Trees

`PaperLib.Combinatorics.Quiver.HigherRankGraph.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/HigherRankGraph/Defs.lean) · 33 public theorems · 8 definitions · 552 lines

This module develops the foundational categorical theory of higher-rank graphs ($k$-graphs) in the sense of Kumjian and Pask, together with their $1$-skeleton simple graphs, connectivity, single connectedness, higher-rank trees (via the fundamental groupoid `CategoryTheory.FreeGroupoid`), and basic degree-zero and loop-freeness properties.

**Main definitions**

- `PaperLib.CategoryTheory.KGraph.basisVec`: the $i$-th standard generator $\varepsilon_i \in \mathbb{N}^k$.
- `PaperLib.CategoryTheory.KGraph`: countable category $\Lambda$ equipped with an additive degree functor $d \colon \Lambda \to \mathbb{N}^k$ satisfying the unique factorisation property (with morphisms `u ⟶ v` having range `u` and source `v`, so `μ ≫ ν` corresponds to right-to-left composition $\mu\nu$).
- `PaperLib.CategoryTheory.KGraph.TotalHom`: bundled total morphism type `Σ u v : Λ, (u ⟶ v)` with `rge` and `src` projections.
- `PaperLib.CategoryTheory.KGraph.oneSkeleton`: the undirected underlying simple graph $\mathrm{Sk}_\Lambda$ joining distinct vertices connected by a colour-$i$ edge in either direction.
- `PaperLib.CategoryTheory.KGraph.IsConnected`, `PaperLib.CategoryTheory.KGraph.IsSinglyConnected`, `PaperLib.CategoryTheory.KGraph.IsHigherRankTree`: connectedness, single connectedness, and trivial fundamental groupoid vertex groups (`CategoryTheory.FreeGroupoid`).

**Main results**

- `PaperLib.CategoryTheory.KGraph.eq_id_of_degree_eq_zero`, `PaperLib.CategoryTheory.KGraph.no_nontrivial_endo`, `PaperLib.CategoryTheory.KGraph.exists_edge_of_degree_ne_zero`, `PaperLib.CategoryTheory.KGraph.exists_edge_of_isConnected_nontrivial`, `PaperLib.CategoryTheory.KGraph.oneSkeleton_preconnected_of_isConnected`, `PaperLib.CategoryTheory.KGraph.oneSkeleton_connected_of_isConnected`, `PaperLib.CategoryTheory.KGraph.isHigherRankTree_of_terminal`, `PaperLib.CategoryTheory.KGraph.isHigherRankTree_of_initial`.

**Literature-linked results**

- *theorem, close match* — Proves identity-degree uniqueness, composition factorization laws, 1-skeleton connectivity of connected k-graphs, and higher-rank tree criteria from initial or terminal objects. (33 declarations; Raeburn, Sims & Yeend 2003; Hazlewood, Raeburn, Sims & Webster 2013)

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Raeburn, Sims & Yeend 2003](https://doi.org/10.1017/s0013091501000645), *Higher-Rank Graphs and Their C*-Algebras*; [Hazlewood, Raeburn, Sims & Webster 2013](https://doi.org/10.1017/s0013091512000338), *Remarks on some fundamental results about higher-rank graphs and their C*-algebras*


### Higher-Rank Graphs: Grid Boxes $\Omega_{k, m}$, Hypercubes, and Planarity of $Q_3$

`PaperLib.Combinatorics.Quiver.HigherRankGraph.Examples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/HigherRankGraph/Examples.lean) · 14 public theorems · 8 definitions · 1,051 lines

This module constructs the canonical box higher-rank graph $\Omega_{k, m}$ (`PaperLib.CategoryTheory.KGraph.OmegaBox k m`) for any dimension `k : ℕ` and bound tuple `m : Fin k → WithTop ℕ`, including the infinite grid $\Omega_{k, \infty}$ (`m = fun _ ↦ ⊤`) and finite cubical boxes such as the hypercube $Q_k = \Omega_{k, \mathbf{1}}$ (`m = fun _ ↦ 1`), establishes its `KGraph` structure, single connectedness, higher-rank tree property, local convexity, and edge-level non-degeneracy, counts the commuting squares bordering each edge of `Q_k` (giving `k - 1`, in particular `3` for `Q_4`), and gives an explicit topological planar drawing of `Q_3` (`oneSkeleton 3 (OmegaBox 3 (fun _ ↦ 1))`) under standard Lean axioms.

**Main definitions**

- `PaperLib.CategoryTheory.KGraph.OmegaBox`: vertex type `{x : Fin k → ℕ // ∀ i, (x i : WithTop ℕ) ≤ m i}` of the box $k$-graph $\Omega_{k, m}$, equipped with its canonical `Category` and `KGraph k` instances (morphisms `u ⟶ v` correspond to pairs `(u, v)` with `u ≤ v` coordinatewise and degree `v - u`).

**Main results**

- `PaperLib.CategoryTheory.KGraph.OmegaBox.isSinglyConnected`, `PaperLib.CategoryTheory.KGraph.OmegaBox.isHigherRankTree`, `PaperLib.CategoryTheory.KGraph.OmegaBox.isLocallyConvex`, `PaperLib.CategoryTheory.KGraph.OmegaBox.isEdgeNonDegenerate`: structural properties of $\Omega_{k, m}$ (finite boxes satisfy `IsHigherRankTree`; every `OmegaBox k m` is singly connected, locally convex, and when every `1 ≤ m i`, edge-level non-degenerate).
- `PaperLib.CategoryTheory.KGraph.OmegaBox.ncard_squares_containing_edge_hypercube`: in the hypercube $Q_k = \Omega_{k, \mathbf{1}}$, every edge borders `k - 1` commuting squares (`3` when `k = 4`).
- `PaperLib.CategoryTheory.KGraph.OmegaBox.isTopologicallyPlanar_oneSkeleton_cubeThree`: explicit planar drawing of the $1$-skeleton of $Q_3 = \Omega_{3, \mathbf{1}}$ via concentric nested square embeddings in `ℂ`, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Literature-linked results**

- *theorem, close match* — Proves single connectivity, local convexity, and edge non-degeneracy of OmegaBox k-graphs, counts commuting squares containing an edge of the k-cube, and verifies topological planarity of the 3-cube 1-skeleton. (14 declarations; Raeburn, Sims & Yeend 2003; Robertson & Steger 1999)

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Raeburn, Sims & Yeend 2003](https://doi.org/10.1017/s0013091501000645), *Higher-Rank Graphs and Their C*-Algebras*; [Robertson & Steger 1999](https://doi.org/10.1515/crll.1999.057), *Affine buildings, tiling systems and higher rank Cuntz-Krieger algebras*


### Higher-Rank Graphs: Commuting Squares, Local Convexity, and Edge-Level Non-Degeneracy

`PaperLib.Combinatorics.Quiver.HigherRankGraph.Squares` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/HigherRankGraph/Squares.lean) · 23 public theorems · 12 definitions · 389 lines

This module develops bi-coloured commuting squares (`PaperLib.CategoryTheory.KGraph.CommutingSquare`), edge incidence in commuting squares (`PaperLib.CategoryTheory.KGraph.CommutingSquare.containsEdge`), local convexity (`PaperLib.CategoryTheory.KGraph.IsLocallyConvex`), vertex colour emission and reception sets (`PaperLib.CategoryTheory.KGraph.emittedColors`, `PaperLib.CategoryTheory.KGraph.receivedColors`), and edge-level non-degeneracy (`PaperLib.CategoryTheory.KGraph.IsEdgeNonDegenerate`), proving the boxing criterion (`PaperLib.CategoryTheory.KGraph.exists_square_iff_mem_emittedColors_or_receivedColors`) and backward propagation of emitted colours along edges (`PaperLib.CategoryTheory.KGraph.backward_propagation`).

**Main definitions**

- `PaperLib.CategoryTheory.KGraph.CommutingSquare`: an `(i, j)`-square (`i ≠ j`) of degree `basisVec i + basisVec j`, with unique cofactorisations (`factorIJ`, `factorJI`), four sides, and edge membership `CommutingSquare.containsEdge`.
- `PaperLib.CategoryTheory.KGraph.IsLocallyConvex`: local convexity in the sense of Raeburn–Sims–Yeend, requiring that whenever edges of distinct colours `i ≠ j` share a range `v`, the source of the `i`-edge emits a `j`-edge.
- `PaperLib.CategoryTheory.KGraph.emittedColors`, `PaperLib.CategoryTheory.KGraph.receivedColors`: finite sets of colours emitted (`rge = v`) or received (`src = v`) at a vertex `v`.
- `PaperLib.CategoryTheory.KGraph.IsEdgeNonDegenerate`: edge-level non-degeneracy requiring every edge of colour `i` to lie in an `(i, j)`-square for every colour `j ≠ i`.

**Main results**

- `PaperLib.CategoryTheory.KGraph.exists_square_iff_mem_emittedColors_or_receivedColors`: boxing criterion characterizing when an edge `e` of colour `i` lies in an `(i, j)`-square, and the resulting emission/reception union characterization of edge-level non-degeneracy (`isEdgeNonDegenerate_iff_emittedColors_union_receivedColors`).
- `PaperLib.CategoryTheory.KGraph.backward_propagation`: monotonicity of emitted colours along every edge (`insert i (emittedColors k e.src) ⊆ emittedColors k e.rge`).

**Literature-linked results**

- *theorem, close match* — Establishes symmetry and uniqueness of commuting-square factorizations, characterizes edge participation in commuting squares via emitted and received colors, and proves color propagation and local convexity characterizations. (23 declarations; Hazlewood, Raeburn, Sims & Webster 2013; Raeburn, Sims & Yeend 2003; Farthing, Muhly & Yeend 2005)

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Raeburn, Sims & Yeend 2003](https://doi.org/10.1017/s0013091501000645), *Higher-Rank Graphs and Their C*-Algebras*; [Hazlewood, Raeburn, Sims & Webster 2013](https://doi.org/10.1017/s0013091512000338), *Remarks on some fundamental results about higher-rank graphs and their C*-algebras*; [Farthing, Muhly & Yeend 2005](https://doi.org/10.1007/s00233-005-0512-2), *Higher-Rank Graph C*-Algebras: An Inverse Semigroup and Groupoid Approach*


### Integral Quiver Homology, Symmetrized-Path Chains, Quiver Windings, and Pseudotrees

`PaperLib.Combinatorics.Quiver.Homology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/Homology.lean) · 78 public theorems · 17 definitions · 980 lines

This module develops integral `1`-chains and cycle spaces `H₁(Q, ℤ) = ker ∂` for quivers, prefunctoriality (`mapChain`, `mapCycleSpace`), chains of symmetrized paths (`symmPathChain`), quiver windings (`IsWinding`), pseudotrees (`IsPseudotree`), the exact vanishing characterization `cycleSpace_eq_bot_iff` (requiring acyclic underlying simple graph, thinness, and directed acyclicity), the bridge `TauCeti.Quiver.isAcyclic_iff_not_hasCycle`, and `[Nontrivial]` witnesses.

**Main declarations**

- `Quiver.boundaryMap`, `Quiver.boundaryMap_single`, `Quiver.cycleSpace`, `Quiver.mem_cycleSpace_iff`, `Quiver.instModuleFreeCycleSpace`.
- `Prefunctor.mapChain`, `Prefunctor.mapCycleSpace`, `Prefunctor.boundaryMap_comp_mapChain`, `Prefunctor.mapChain_id`, `Prefunctor.mapChain_comp`, `Prefunctor.mapCycleSpace_id`, `Prefunctor.mapCycleSpace_comp`.
- `Quiver.symmHomChain`, `Quiver.symmPathChain`, `Quiver.symmPathChain_nil`, `Quiver.symmPathChain_cons`, `Quiver.symmPathChain_comp`, `Quiver.symmPathChain_reverse`, `Quiver.boundaryMap_symmPathChain`, `Quiver.symmPathChain_mem_cycleSpace`.
- `Prefunctor.IsWinding`, `Prefunctor.IsWinding.id`, `Prefunctor.IsWinding.comp`, `Prefunctor.IsWinding.of_comp_left`, `Prefunctor.IsWinding.map_injective`, `Prefunctor.IsCovering.isWinding`, `Prefunctor.IsWinding.pathStar_injective`.
- `TauCeti.Quiver.isAcyclic_iff_not_hasCycle`, `Quiver.IsPseudotree`, `Quiver.isPseudotree_iff_finrank_le_one`, `Quiver.cycleSpace_eq_bot_iff`, `Quiver.cycleSpace_eq_bot_iff_subsingleton_sum`, `Quiver.isPseudotree_of_cycleSpace_eq_bot`.
- `Quiver.TwoVertexArrowQuiver`, `Quiver.TwoCycleQuiver`, `Quiver.TriangleQuiver`, `Quiver.TripleArrowQuiver`, `Prefunctor.twoVertexToTriangle`, `Prefunctor.tripleToTwoVertexArrow`.

**Literature-linked results**

- *theorem, close match* — Proves functoriality and injectivity on cycle spaces along winding prefunctors, characterizes vanishing cycle spaces by acyclicity of the underlying graph, and bounds cycle-space rank on pseudotrees. (78 declarations; Bongartz & Gabriel 1982; Tutte 1954)

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Assem, Skowronski & Simson 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Bongartz & Gabriel 1982](https://doi.org/10.1007/bf01396624), *Covering spaces in representation-theory*; [Tutte 1954](https://doi.org/10.4153/cjm-1954-010-9), *A Contribution to the Theory of Chromatic Polynomials*


### Regular and Singular Vertices, Infinite Rays, and Simple Purely Infinite Quivers

`PaperLib.Combinatorics.Quiver.InfinitePath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/InfinitePath.lean) · 170 public theorems · 34 definitions · 1,372 lines

This module develops regular and singular vertices, infinite directed rays, periodic rays, cycle exits, return paths, Condition (L), cofinality, and simple purely infinite (SPI) quivers on universe-polymorphic quivers (`Quiver.{v} V`), building on Mathlib's `Quiver.Star`, `Quiver.Costar`, and `Quiver.Path.vertices` together with `TauCeti`'s `TauCeti.Quiver.IsSink`, `TauCeti.Quiver.IsSource`, `TauCeti.Quiver.IsAcyclic`, and `Prefunctor` path transport:

1. **Regular and singular vertices and sink-free quivers (`namespace Quiver`)**: star/costar emptiness bridges, `Quiver.IsInfiniteEmitter`, `Quiver.IsRegularVertex`, `Quiver.IsSingularVertex`, `Quiver.HasNoSinks`, the sink / regular / infinite-emitter trichotomy, finite-star reductions, `Quiver.regularVertices` / `Quiver.singularVertices` complement laws, and explicit star/costar equivalences along mutually inverse `Prefunctor`s.
2. **Infinite directed rays (`Quiver.InfinitePath`)**: `head`, `cons`, `drop`, `prefixPath`, `segmentPath`, `prependPath`, `Prefunctor.mapInfinitePath`, the sink-free ray criterion `Quiver.hasNoSinks_iff_forall_exists_infinitePath`, and periodic infinite rays `Quiver.Path.periodicInfinitePath`.
3. **Cycles, exits, return paths, Condition (L), cofinality, and SPI quivers**: `Quiver.Path.IsCycle`, `Quiver.Path.IsReturnPath`, `Quiver.Path.HasExit`, `Quiver.SupportsTwoReturnPaths`, prefix return-path and minimal-walk cycle extraction, `Quiver.EveryCycleHasExit`, `Quiver.ReachesInfinitePath`, `Quiver.IsCofinalQuiver`, `Quiver.HasCycle`, `Quiver.IsSimplePurelyInfinite`, SPI structure theorems, and invariance under mutually inverse `Prefunctor`s.
4. **Nontrivial 2-vertex witnesses on `Bool`**: `Quiver.CompleteTwoQuiver`, `Quiver.DisjointTwoLoopsQuiver`, and `Quiver.InfiniteEmitterTwoQuiver`.

**Main declarations**

- `Quiver.IsInfiniteEmitter`, `Quiver.IsRegularVertex`, `Quiver.IsSingularVertex`, `Quiver.HasNoSinks`, `Quiver.regularVertices`, `Quiver.singularVertices`, `Prefunctor.starEquiv`, `Prefunctor.costarEquiv`.
- `Quiver.InfinitePath`, `Quiver.InfinitePath.head`, `Quiver.InfinitePath.cons`, `Quiver.InfinitePath.drop`, `Quiver.InfinitePath.prefixPath`, `Quiver.InfinitePath.segmentPath`, `Quiver.InfinitePath.prependPath`, `Prefunctor.mapInfinitePath`, `Quiver.hasNoSinks_iff_forall_exists_infinitePath`, `Quiver.Path.periodicInfinitePath`.
- `Quiver.Path.IsCycle`, `Quiver.Path.IsReturnPath`, `Quiver.Path.HasExit`, `Quiver.SupportsTwoReturnPaths`, `Quiver.Path.exists_isReturnPath_of_length_pos`, `Quiver.EveryCycleHasExit`, `Quiver.ReachesInfinitePath`, `Quiver.IsCofinalQuiver`, `Quiver.HasCycle`, `Quiver.hasCycle_iff_exists_length_pos`, `Quiver.IsSimplePurelyInfinite`, `Quiver.IsSimplePurelyInfinite.exists_reachable_isCycle_hasExit`, `Quiver.IsSimplePurelyInfinite.exists_reachable_supportsTwoReturnPaths`, `Quiver.IsSimplePurelyInfinite.hasNoSinks`, `Quiver.IsSimplePurelyInfinite.isRegularVertex`.
- `Quiver.CompleteTwoQuiver`, `Quiver.DisjointTwoLoopsQuiver`, `Quiver.InfiniteEmitterTwoQuiver`.

**Literature-linked results**

- *theorem, close match* — Proves shift/prefix/periodic-ray laws, equivalence of sink-freeness with ray existence from every vertex, isomorphism invariance of graph-algebra conditions, and separating two-vertex witnesses. (170 declarations; Kumjian, Pask, Raeburn & Renault 1997; Tomforde 2007)

**Sources**: [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Kumjian, Pask, Raeburn & Renault 1997](https://doi.org/10.1006/jfan.1996.3001), *Graphs, Groupoids, and Cuntz–Krieger Algebras*; [Tomforde 2007](https://doi.org/10.1016/j.jalgebra.2007.01.031), *Uniqueness theorems and ideal structure for Leavitt path algebras*


### Step Simulations, Forward Invariants, and Length-Maximizing Subquivers

`PaperLib.Combinatorics.Quiver.LengthMaximizingInvariant.InvariantSubquiver` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/LengthMaximizingInvariant/InvariantSubquiver.lean) · 77 public theorems · 12 definitions · 1,079 lines

This module develops forward step-invariant predicates, relational step simulations and bisimulations, the exchange-simulation criterion for length-maximizing wide subquivers, and the tight wide subquiver associated to a vertex potential:

- **Step-invariant predicates and wide-subquiver inclusion** (`PaperLib.Quiver.IsStepInvariant`, `PaperLib.WideSubquiver.inclusion`, `PaperLib.WideSubquiver.IsStepInvariant`): forward persistence along arrows, directed paths, visited path vertices, reachability, and nonnegative `PaperLib.Quiver.maxPathLength`; complete-lattice closure (`⊥`, `⊤`, `⊓`, `⊔`, `⨅`, `⨆`); sublevel invariance of unit-step decreasing invariants (`PaperLib.Quiver.IsStepDecreasing.isStepInvariant_le`); and monotonicity of `PaperLib.Quiver.maxPathLengthFrom` and `PaperLib.Quiver.maxPathLength` along wide-subquiver inclusion.
- **Step simulations and bisimulations** (`PaperLib.Quiver.IsStepSimulation`, `PaperLib.Quiver.IsStepBisimulation`): relational lifting of arrows and arbitrary finite paths with exact length preservation (`PaperLib.Quiver.IsStepSimulation.exists_path_of_path`), closure under identity and relational composition (`Relation.Comp`), prefunctor graph simulations, and monotonicity/equality of `PaperLib.Quiver.maxPathLengthFrom` (`PaperLib.Quiver.IsStepSimulation.maxPathLengthFrom_le`, `PaperLib.Quiver.IsStepBisimulation.maxPathLengthFrom_eq`).
- **Exchange-simulation optimality on invariant regions** (`PaperLib.WideSubquiver.IsLengthMaximizingOn`, `PaperLib.WideSubquiver.isStepSimulation_of_exchange`, `PaperLib.WideSubquiver.isLengthMaximizingOn_of_exchange`, `PaperLib.WideSubquiver.exists_invariant_path_length_eq_of_exchange`): local one-step exchange from an `H`-invariant region `P` into `H` up to a transitive step simulation `R` induces a simulation from the ambient quiver into `H`, forces `H` to preserve `PaperLib.Quiver.maxPathLengthFrom` on `P`, and produces optimal `P`-invariant trajectories in `H` terminating at common sinks when finite.
- **Tight wide subquivers and separation witnesses** (`PaperLib.Quiver.tightSubquiver`): exact grading on `PaperLib.Quiver.tightSubquiver Φ` (`PaperLib.Quiver.isExactGrading_tightSubquiver`), path-length and extremal bounds, uniqueness of `Φ` as a length-maximizing invariant on `PaperLib.Quiver.tightSubquiver Φ` (`PaperLib.Quiver.IsLengthMaximizingInvariant.tightSubquiver`, `PaperLib.Quiver.IsLengthMaximizingInvariant.existsUnique_tightSubquiver`), global length-maximality (`PaperLib.Quiver.IsLengthMaximizingInvariant.isLengthMaximizingOn_tightSubquiver`, `PaperLib.Quiver.isLengthMaximizingOn_tightSubquiver`), and finite `[Nontrivial]` separation witnesses.

**Main declarations**

- `PaperLib.Quiver.IsStepInvariant`, `PaperLib.Quiver.IsStepInvariant.of_path`, `PaperLib.Quiver.IsStepInvariant.mem_vertices`, `PaperLib.Quiver.isStepInvariant_iff_forall_path`: forward step-invariant predicates and path persistence.
- `PaperLib.WideSubquiver.inclusion`, `PaperLib.WideSubquiver.maxPathLengthFrom_le`, `PaperLib.WideSubquiver.maxPathLength_le`, `PaperLib.WideSubquiver.IsStepInvariant`: canonical inclusion prefunctor and relative step invariance on wide subquivers.
- `PaperLib.Quiver.IsStepSimulation`, `PaperLib.Quiver.IsStepSimulation.exists_path_of_path`, `PaperLib.Quiver.IsStepSimulation.maxPathLengthFrom_le`, `PaperLib.Quiver.IsStepBisimulation`, `PaperLib.Quiver.IsStepBisimulation.maxPathLengthFrom_eq`: step simulations, bisimulations, equal-length path lifting, and extremal path-length transport.
- `PaperLib.WideSubquiver.IsLengthMaximizingOn`, `PaperLib.WideSubquiver.isStepSimulation_of_exchange`, `PaperLib.WideSubquiver.isLengthMaximizingOn_of_exchange`, `PaperLib.WideSubquiver.exists_invariant_path_length_eq_of_exchange`: length-maximizing wide subquivers and the exchange-simulation optimality criterion.
- `PaperLib.Quiver.tightSubquiver`, `PaperLib.Quiver.isExactGrading_tightSubquiver`, `PaperLib.Quiver.IsLengthMaximizingInvariant.tightSubquiver`, `PaperLib.Quiver.IsLengthMaximizingInvariant.isLengthMaximizingInvariant_tightSubquiver_iff`, `PaperLib.Quiver.IsLengthMaximizingInvariant.existsUnique_tightSubquiver`, `PaperLib.Quiver.IsLengthMaximizingInvariant.maxPathLengthFrom_tightSubquiver_eq`, `PaperLib.Quiver.IsLengthMaximizingInvariant.isLengthMaximizingOn_tightSubquiver`, `PaperLib.Quiver.isLengthMaximizingOn_tightSubquiver`: tight wide subquiver of a vertex function, exact grading, unique length-maximizing invariant restriction, and global length-maximality.
- `PaperLib.Quiver.exists_nontrivial_isStepInvariant_and_not_isStepInvariant`, `PaperLib.WideSubquiver.exists_nontrivial_isStepInvariant_and_not_isStepInvariant`, `PaperLib.Quiver.exists_nontrivial_isStepSimulation_and_not_isStepSimulation`, `PaperLib.Quiver.exists_nontrivial_isStepBisimulation_and_not_isStepBisimulation`, `PaperLib.WideSubquiver.exists_nontrivial_proper_isLengthMaximizingOn`, `PaperLib.WideSubquiver.exists_nontrivial_not_isLengthMaximizingOn`, `PaperLib.Quiver.exists_nontrivial_tightSubquiver_not_isLengthMaximizingOn`: nontrivial finite separation witnesses for step-invariant predicates, step simulations, bisimulations, and length-maximizing wide subquivers.

**Literature-linked results**

- *theorem, close match* — Exchange-simulation criterion for length-maximizing wide subquivers and tight subquiver characterizations. (77 declarations; Bellman 1958; Roy 1967; Nemhauser & Wolsey 1988)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Bellman 1958](https://doi.org/10.1090/qam/102435), *On a routing problem*; [Roy 1967](https://doi.org/10.1051/m2an/1967010501291), *Nombre chromatique et plus longs chemins d'un graphe*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*


### Extremal Path-Length Functionals and Bellman Recursion

`PaperLib.Combinatorics.Quiver.LengthMaximizingInvariant.MaxPathLength` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/LengthMaximizingInvariant/MaxPathLength.lean) · 35 public theorems · 6 definitions · 680 lines

This module defines and studies extremal directed path-length functionals on arbitrary quivers:

- Unique initial-arrow factorization of positive-length directed paths (`PaperLib.Quiver.Path.toPath_comp_eq_iff`, `PaperLib.Quiver.Path.existsUnique_firstArrow_of_length_pos`, alongside Mathlib's `Quiver.Path.length_ne_zero_iff_eq_comp` and `Quiver.Path.exists_eq_comp_of_le_length`) and sink characterizations (`PaperLib.Quiver.not_isSink_iff`, `PaperLib.Quiver.isSink_length_eq_zero`).
- The maximum outgoing path length `PaperLib.Quiver.maxPathLengthFrom` valued in `ℕ∞`, its supremum nonemptiness guard (`PaperLib.Quiver.nonempty_setOf_path_length`, `PaperLib.Quiver.maxPathLengthFrom_eq_sSup`), finite-length threshold (`PaperLib.Quiver.coe_le_maxPathLengthFrom_iff`), zero/sink and infinity characterizations (`PaperLib.Quiver.maxPathLengthFrom_eq_zero_iff`, `PaperLib.Quiver.one_le_maxPathLengthFrom_iff`, `PaperLib.Quiver.maxPathLengthFrom_eq_top_iff`), one-step Bellman inequality and recursion (`PaperLib.Quiver.succ_maxPathLengthFrom_le`, `PaperLib.Quiver.maxPathLengthFrom_eq_sSup_succ`, `PaperLib.Quiver.maxPathLengthFrom_eq_iSup_succ`), terminal sink attainment when finite (`PaperLib.Quiver.exists_path_length_eq_and_isSink_of_ne_top`, `PaperLib.Quiver.exists_path_length_eq_and_isSink_of_eq_coe`), and monotonicity along prefunctors (`PaperLib.Quiver.maxPathLengthFrom_le_map`).
- The fixed-endpoint maximum path length `PaperLib.Quiver.maxPathLength` valued in `WithBot ℕ∞`, its reachability and infinity thresholds (`PaperLib.Quiver.maxPathLength_eq_bot_iff`, `PaperLib.Quiver.zero_le_maxPathLength_iff`, `PaperLib.Quiver.coe_le_maxPathLength_iff`, `PaperLib.Quiver.maxPathLength_eq_top_iff`), superadditive critical-path triangle inequality (`PaperLib.Quiver.maxPathLength_add_le`), endpoint supremum recovery (`PaperLib.Quiver.iSup_maxPathLength_eq`), prefunctor monotonicity (`PaperLib.Quiver.maxPathLength_le_map`), and concrete nontrivial separation witnesses across `⊥`, competing parallel finite paths on the three-vertex shortcut quiver, and `⊤` on the two-cycle quiver (`PaperLib.Quiver.exists_nontrivial_shortcut_maxPathLength`, `PaperLib.Quiver.exists_nontrivial_maxPathLength_eq_top`).

**Main declarations**

- `PaperLib.Quiver.Path.toPath_comp_eq_iff`, `PaperLib.Quiver.Path.existsUnique_firstArrow_of_length_pos`: injectivity and unique initial-arrow factorization of positive-length directed paths.
- `PaperLib.Quiver.maxPathLengthFrom`: maximum outgoing path length in `ℕ∞`.
- `PaperLib.Quiver.maxPathLengthFrom_eq_zero_iff`, `PaperLib.Quiver.succ_maxPathLengthFrom_le`, `PaperLib.Quiver.maxPathLengthFrom_eq_sSup_succ`, `PaperLib.Quiver.maxPathLengthFrom_eq_iSup_succ`: sink zero characterization and Bellman recursion for `PaperLib.Quiver.maxPathLengthFrom`.
- `PaperLib.Quiver.exists_path_length_eq_and_isSink_of_ne_top`, `PaperLib.Quiver.exists_path_length_eq_and_isSink_of_eq_coe`: attainment of finite maximum outgoing path length at a terminal sink.
- `PaperLib.Quiver.maxPathLength`: fixed-endpoint maximum path length in `WithBot ℕ∞`.
- `PaperLib.Quiver.maxPathLength_eq_bot_iff`, `PaperLib.Quiver.maxPathLength_eq_top_iff`, `PaperLib.Quiver.maxPathLength_add_le`, `PaperLib.Quiver.iSup_maxPathLength_eq`: unreachability bottom and infinity characterizations, superadditivity, and endpoint supremum identity.
- `PaperLib.Quiver.maxPathLengthFrom_le_map`, `PaperLib.Quiver.maxPathLength_le_map`: monotonicity along prefunctors.
- `PaperLib.Quiver.exists_nontrivial_shortcut_maxPathLength`, `PaperLib.Quiver.exists_nontrivial_maxPathLength_eq_top`, `PaperLib.Quiver.exists_nontrivial_maxPathLength_eq_bot`, `PaperLib.Quiver.exists_nontrivial_maxPathLength_pos_ne_top`, `PaperLib.Quiver.exists_nontrivial_maxPathLengthFrom_eq_top`: concrete nontrivial separation witnesses.

**Literature-linked results**

- *theorem, close match* — Initial-arrow path factorizations and Bellman-style optimality equations for extremal path lengths. (35 declarations; Bellman 1958; Roy 1967; Nemhauser & Wolsey 1988)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Bellman 1958](https://doi.org/10.1090/qam/102435), *On a routing problem*; [Roy 1967](https://doi.org/10.1051/m2an/1967010501291), *Nombre chromatique et plus longs chemins d'un graphe*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*


### Length-Maximizing Invariants, Strong Duality, and Acyclicity Criteria

`PaperLib.Combinatorics.Quiver.LengthMaximizingInvariant.MaximizingPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/LengthMaximizingInvariant/MaximizingPotential.lean) · 50 public theorems · 6 definitions · 824 lines

Flags: 1 formalization caveat

This module develops length-maximizing vertex invariants, strong min-invariant / max-length duality, finite-branching König termination criteria, finite acyclic quiver equivalences, and concrete realizations and infinite separation witnesses on universe-polymorphic quivers:

- **Length-maximizing invariants and truncated outgoing length** (`PaperLib.Quiver.IsLengthMaximizingInvariant`, `PaperLib.Quiver.maxPathLengthNat`): step-decreasing invariants `Φ : V → ℕ` admitting a `Φ`-tight step out of every vertex of nonzero potential, together with the natural-valued truncation `(maxPathLengthFrom a).toNat` and its explicit infinity/sink guards (`PaperLib.Quiver.coe_maxPathLengthNat_of_ne_top`, `PaperLib.Quiver.maxPathLengthNat_eq_zero_of_eq_top`, `PaperLib.Quiver.maxPathLengthNat_eq_zero_iff`).
- **Bellman exactness, uniqueness, and greedy optimality** (`PaperLib.Quiver.isLengthMaximizingInvariant_iff_coe_eq_maxPathLengthFrom`, `PaperLib.Quiver.isLengthMaximizingInvariant_iff_sink_and_tight`, `PaperLib.Quiver.IsLengthMaximizingInvariant.eq_of_isLengthMaximizingInvariant`, `PaperLib.Quiver.IsLengthMaximizingInvariant.exists_isTightPath_and_isSink`, `PaperLib.Quiver.IsLengthMaximizingInvariant.length_eq_iff_isTightPath_and_isSink`): exact agreement with `PaperLib.Quiver.maxPathLengthFrom` in `ℕ∞`, uniqueness on any quiver, and characterization of maximum outgoing paths as `Φ`-tight paths terminating at sinks.
- **Min-invariant / max-length strong duality** (`PaperLib.Quiver.IsStepDecreasing.maxPathLengthFrom_le`, `PaperLib.Quiver.exists_isStepDecreasing_iff`, `PaperLib.Quiver.exists_isLengthMaximizingInvariant_iff`, `PaperLib.Quiver.existsUnique_isLengthMaximizingInvariant_iff`, `PaperLib.Quiver.tfae_maxPathLengthFrom_ne_top`, `PaperLib.Quiver.IsLengthMaximizingInvariant.isLeast_setOf_isStepDecreasing`, `PaperLib.Quiver.isLeast_maxPathLengthNat_setOf_isStepDecreasing`): equivalence between pointwise finiteness of `PaperLib.Quiver.maxPathLengthFrom` and existence of decreasing or length-maximizing invariants, realizing `PaperLib.Quiver.maxPathLengthNat` as the pointwise least step-decreasing invariant.
- **König finite-branching and finite acyclic quiver equivalences** (`PaperLib.Quiver.wellFounded_hom_iff_forall_maxPathLengthFrom_ne_top`, `PaperLib.Quiver.wellFounded_hom_iff_exists_isLengthMaximizingInvariant`, `PaperLib.Quiver.tfae_wellFounded_hom`, `PaperLib.Quiver.tfae_finite_isAcyclic`, `PaperLib.Quiver.isAcyclic_iff_exists_isLengthMaximizingInvariant`, `PaperLib.Quiver.IsLengthMaximizingInvariant.lt_natCard`): collapse of well-foundedness and finite maximum path length under finite out-branching `[∀ a : V, Finite (Σ b : V, a ⟶ b)]`, and five-way equivalence with `TauCeti.Quiver.IsAcyclic` on finite vertex sets `[Finite V]`.
- **Line-quiver realization and infinite counterexamples** (`PaperLib.Quiver.lineQuiverLengthInvariant`, `PaperLib.Quiver.isLengthMaximizingInvariant_lineQuiverLengthInvariant`, `PaperLib.Quiver.exists_nontrivial_isLengthMaximizingInvariant`, `PaperLib.Quiver.exists_nontrivial_isStepDecreasing_not_isLengthMaximizingInvariant`, `PaperLib.Quiver.exists_infinite_isAcyclic_not_exists_isStepDecreasing`, `PaperLib.Quiver.exists_infinite_wellFounded_isAcyclic_not_exists_isStepDecreasing`): closed-form unique length-maximizing invariant `n - 1 - i` on `TauCeti.LineQuiver n` for all `n : ℕ`, plus finite and infinite separation witnesses proving sharpness of vertex-finiteness and finite out-branching.

**Main declarations**

- `PaperLib.Quiver.IsLengthMaximizingInvariant`, `PaperLib.Quiver.maxPathLengthNat`, `PaperLib.Quiver.coe_maxPathLengthNat_of_ne_top`: length-maximizing invariants and truncated maximum outgoing path length with finiteness guard.
- `PaperLib.Quiver.isLengthMaximizingInvariant_iff_coe_eq_maxPathLengthFrom`, `PaperLib.Quiver.isLengthMaximizingInvariant_iff_sink_and_tight`, `PaperLib.Quiver.IsLengthMaximizingInvariant.eq_of_isLengthMaximizingInvariant`, `PaperLib.Quiver.IsLengthMaximizingInvariant.length_eq_iff_isTightPath_and_isSink`: Bellman exactness, uniqueness, and greedy optimal-path characterization.
- `PaperLib.Quiver.IsStepDecreasing.maxPathLengthFrom_le`, `PaperLib.Quiver.tfae_maxPathLengthFrom_ne_top`, `PaperLib.Quiver.IsLengthMaximizingInvariant.isLeast_setOf_isStepDecreasing`, `PaperLib.Quiver.isLeast_maxPathLengthNat_setOf_isStepDecreasing`: weak and strong min-invariant / max-length duality.
- `PaperLib.Quiver.wellFounded_hom_iff_forall_maxPathLengthFrom_ne_top`, `PaperLib.Quiver.wellFounded_hom_iff_exists_isLengthMaximizingInvariant`, `PaperLib.Quiver.tfae_finite_isAcyclic`, `PaperLib.Quiver.IsLengthMaximizingInvariant.lt_natCard`: König finite-branching criterion and finite acyclic quiver equivalences.
- `PaperLib.Quiver.lineQuiverLengthInvariant`, `PaperLib.Quiver.isLengthMaximizingInvariant_lineQuiverLengthInvariant`, `PaperLib.Quiver.exists_nontrivial_isStepDecreasing_not_isLengthMaximizingInvariant`, `PaperLib.Quiver.exists_infinite_isAcyclic_not_exists_isStepDecreasing`, `PaperLib.Quiver.exists_infinite_wellFounded_isAcyclic_not_exists_isStepDecreasing`: realization on `TauCeti.LineQuiver n` and sharpness counterexamples.

**Literature-linked results**

- *theorem, close match* — Strong min-invariant max-length duality, finite-branching König termination, and finite acyclic quiver equivalences. (50 declarations; Bellman 1958; Roy 1967; Nemhauser & Wolsey 1988)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Bellman 1958](https://doi.org/10.1090/qam/102435), *On a routing problem*; [Roy 1967](https://doi.org/10.1051/m2an/1967010501291), *Nombre chromatique et plus longs chemins d'un graphe*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*


### Weighted Step Potentials, Decreasing Invariants, and Tight Trajectories

`PaperLib.Combinatorics.Quiver.LengthMaximizingInvariant.StepPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/LengthMaximizingInvariant/StepPotential.lean) · 58 public theorems · 10 definitions · 640 lines

This module develops arrow-weighted step potentials, unit-step decreasing vertex invariants, tight steps and tight paths, and exact path-length gradings on universe-polymorphic quivers:

- **Weighted step potentials** (`PaperLib.Quiver.IsPotentialFor`): functions `Φ : V → M` into a preordered additive commutative monoid satisfying `Φ b + w e ≤ Φ a` along every arrow `e : a ⟶ b`, together with telescoping path-weight and constant-weight path-length bounds (`PaperLib.Quiver.IsPotentialFor.add_addWeight_le`, `PaperLib.Quiver.IsPotentialFor.add_length_nsmul_le`) and algebraic and prefunctorial closure laws.
- **Unit-step decreasing invariants** (`PaperLib.Quiver.IsStepDecreasing`): natural-valued vertex functions `Φ : V → ℕ` dropping by at least `1` along every arrow, yielding path-length upper bounds (`PaperLib.Quiver.IsStepDecreasing.add_length_le`, `PaperLib.Quiver.IsStepDecreasing.length_le_sub`, `PaperLib.Quiver.IsStepDecreasing.length_le`), sink detection at zero (`PaperLib.Quiver.IsStepDecreasing.isSink_of_eq_zero`), directed acyclicity (`PaperLib.Quiver.IsStepDecreasing.isAcyclic`), well-foundedness of the arrow relation (`PaperLib.Quiver.IsStepDecreasing.wellFounded_hom`), and lattice/arithmetic/prefunctorial closure.
- **Tight steps, tight paths, and exact gradings** (`PaperLib.Quiver.HasTightStep`, `PaperLib.Quiver.IsTightPath`, `PaperLib.Quiver.IsExactGrading`): paths attaining equality `Φ b + p.length = Φ a` and exact potential drop `p.length = Φ a - Φ b`, compositional characterizations under `PaperLib.Quiver.IsStepDecreasing` (`PaperLib.Quiver.IsStepDecreasing.isTightPath_cons_iff`, `PaperLib.Quiver.IsStepDecreasing.isTightPath_comp_iff`), and uniform path-length invariance under `PaperLib.Quiver.IsExactGrading` (`PaperLib.Quiver.IsExactGrading.length_eq_sub`, `PaperLib.Quiver.IsExactGrading.length_eq_length`).
- **Nontrivial finite separation witnesses**: concrete quivers on `Fin 3` (directed chain with and without a shortcut arrow) and cyclic `Fin 2` separating step-decreasing invariants, non-tight vs tight trajectories, and exact gradings.

**Main declarations**

- `PaperLib.Quiver.IsPotentialFor`, `PaperLib.Quiver.IsPotentialFor.add_addWeight_le`, `PaperLib.Quiver.IsPotentialFor.add_length_nsmul_le`: weighted step potentials and telescoping path inequalities.
- `PaperLib.Quiver.IsStepDecreasing`, `PaperLib.Quiver.IsStepDecreasing.add_length_le`, `PaperLib.Quiver.IsStepDecreasing.isSink_of_eq_zero`, `PaperLib.Quiver.IsStepDecreasing.isAcyclic`, `PaperLib.Quiver.IsStepDecreasing.wellFounded_hom`: unit-step decreasing invariants, sink criterion, acyclicity, and well-foundedness.
- `PaperLib.Quiver.HasTightStep`, `PaperLib.Quiver.IsTightPath`, `PaperLib.Quiver.IsTightPath.le`, `PaperLib.Quiver.IsTightPath.length_eq_sub`, `PaperLib.Quiver.IsStepDecreasing.isTightPath_cons_iff`, `PaperLib.Quiver.IsStepDecreasing.isTightPath_comp_iff`: tight steps, exact tight-path potential drop, and compositional tight-path characterizations.
- `PaperLib.Quiver.IsExactGrading`, `PaperLib.Quiver.IsExactGrading.isStepDecreasing`, `PaperLib.Quiver.IsExactGrading.isTightPath`, `PaperLib.Quiver.IsExactGrading.length_eq_sub`, `PaperLib.Quiver.IsExactGrading.length_eq_length`: exact arrow gradings and endpoint-determined path lengths.
- `PaperLib.Quiver.exists_nontrivial_isPotentialFor_and_not_isPotentialFor`, `PaperLib.Quiver.exists_nontrivial_isStepDecreasing`, `PaperLib.Quiver.exists_nontrivial_not_isStepDecreasing`, `PaperLib.Quiver.exists_nontrivial_hasTightStep_and_not_hasTightStep`, `PaperLib.Quiver.exists_nontrivial_isTightPath_and_not_isTightPath`, `PaperLib.Quiver.exists_nontrivial_isStepDecreasing_not_isExactGrading`, `PaperLib.Quiver.exists_nontrivial_isExactGrading`: nontrivial finite separation witnesses.

**Literature-linked results**

- *theorem, close match* — Monotonicity along paths, characterization of tight trajectories, and acyclicity under strict decreasing invariants. (58 declarations; Bellman 1958; Roy 1967; Nemhauser & Wolsey 1988)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Bellman 1958](https://doi.org/10.1090/qam/102435), *On a routing problem*; [Roy 1967](https://doi.org/10.1051/m2an/1967010501291), *Nombre chromatique et plus longs chemins d'un graphe*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*


### Minimal Images for Right-Resolving Quiver Morphisms

`PaperLib.Combinatorics.Quiver.MinimalImage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/MinimalImage.lean) · 47 public theorems · 2 definitions · 747 lines

This module develops minimal images for right-resolving quiver morphisms `φ : V ⥤q W` on universe-polymorphic quivers (`V : Type u`, `W : Type u₁`), building on path lifting, forward image sets `Prefunctor.imageSet`, the stability relation `Prefunctor.StabilityRel`, and synchronizing resolvers `Prefunctor.IsSynchronizing`:

1. **Fiberwise path-lift map (`Prefunctor.liftFiber`)**: totalized vertex transport along a base path `w : Path x y` acting as `Prefunctor.liftEnd` on `φ.obj ⁻¹' {x}`, together with functoriality and `imageSet` image formulas.
2. **Minimal images (`Prefunctor.IsMinimalImage`)**: fiber inclusion, nonemptiness, positive cardinality on finite quivers, stability under forward images, injectivity and bijectivity of `liftFiber` / `liftEnd` on minimal images, and existence in every vertex fiber of a finite strongly connected quiver.
3. **Invariance of minimal-image cardinality and vertex covering**: constancy of `U.ncard` across all minimal images and existence of a minimal image containing any prescribed vertex.
4. **Stability from symmetric difference**: if two minimal images in the same fiber have symmetric difference `{J₁, J₂}`, then `Prefunctor.StabilityRel hφ J₁ J₂`.
5. **Synchronizing characterization and concrete checks**: a right resolver on a finite nonempty strongly connected quiver is synchronizing iff minimal images have cardinality `1`, verified on `Quiver.twoResetPrefunctor` (minimal images `{.zero}` and `{.one}`) and `Quiver.twoCyclePrefunctor` (unique minimal image `Set.univ` of cardinality `2`).

**Main declarations**

- `Prefunctor.liftFiber`: forward path-lift map on the fiber `φ.obj ⁻¹' {x}`.
- `Prefunctor.IsMinimalImage`: predicate characterizing forward images of minimum cardinality.
- `Prefunctor.exists_isMinimalImage_of_finite`: existence of minimal images in every fiber.
- `Prefunctor.isMinimalImage_ncard_eq`, `Prefunctor.exists_isMinimalImage_mem`: equal cardinality of all minimal images and covering of every vertex by a minimal image.
- `Prefunctor.stabilityRel_of_symmDiff_isMinimalImage`: stability equivalence of vertices in a two-element symmetric difference of same-fiber minimal images.
- `Prefunctor.isSynchronizing_iff_isMinimalImage_ncard_eq_one`: characterization of synchronizing right resolvers via minimal images of cardinality `1`.
- `Quiver.isMinimalImage_twoResetPrefunctor_iff`, `Quiver.isMinimalImage_twoCyclePrefunctor_iff`: exact classification of minimal images on `twoResetPrefunctor` and `twoCyclePrefunctor`.

**Literature-linked results**

- *theorem, close match* — Proves uniform cardinality of minimal images, symmetric-difference stability relations, and characterization of synchronizing right resolvers by singleton minimal images. (47 declarations; Trahtman 2009; Friedman 1990; O'Brien 1981)

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Trahtman 2009](https://doi.org/10.1007/s11856-009-0062-5), *The road coloring problem*; [Friedman 1990](https://doi.org/10.1090/s0002-9939-1990-0953004-8), *On the Road Coloring Problem*; [O'Brien 1981](https://doi.org/10.1007/bf02762860), *The road-colouring problem*


### Minimal Right-Resolving Factors of Finite Quivers

`PaperLib.Combinatorics.Quiver.MinimalResolvingFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/MinimalResolvingFactor.lean) · 34 public theorems · 17 definitions · 859 lines

This module develops the Ashley–Marcus–Tuncel theory of right-resolving congruences and minimal right-resolving factors `M(V)` (with canonical quotient resolver `Σ_V : V ⥤q M(V)`) over arbitrary universe-polymorphic finite quivers:

1. **Right-resolving congruences and quotient quivers** (`Quiver.IsRightResolvingCongruence`, `Quiver.CongruenceQuotient`, `Quiver.congruenceQuotientMap`, `Quiver.sSup_isRightResolvingCongruence`): characterization of right-resolving equivalence relations, quotient quiver construction with canonical right-resolving projection, and closure under arbitrary suprema on finite quivers.
2. **Minimal right-resolving factor `M(V)` and `Σ_V`** (`Quiver.maxRightResolvingSetoid`, `Quiver.MinimalResolvingFactor`, `Quiver.minimalResolvingMap`, `Quiver.minimalResolvingPrefunctor`, `Quiver.isRightResolvingFactor_minimalResolvingFactor`): existence of the coarsest right-resolving congruence and quotient factor.
3. **Universality, uniqueness, and automorphism rigidity** (`Quiver.minimalResolvingFactor_le_of_isRightResolvingFactor`, `Quiver.exists_unique_minimalResolvingFactor`, `Quiver.MinimalResolvingFactor.eq_bot_of_isRightResolvingCongruence`, `Quiver.MinimalResolvingFactor.equiv_obj_eq_id`, `Quiver.obj_eq_minimalResolvingMap`): pushforward of right-resolving congruences along right resolvers, `≤_R`-minimality and uniqueness up to quiver isomorphism, absence of nontrivial congruences on `M(V)`, vertex-map rigidity of quiver automorphisms of `M(V)`, and uniqueness of the vertex map of any right resolver `V ⥤q M(V)`.
4. **Functoriality, constant out-degree, and strong connectivity** (`Quiver.MinimalResolvingFactor.equivOfFactor`, `Quiver.MinimalResolvingFactor.equivSingleObj`, `Quiver.MinimalResolvingFactor.equivSingleObjOfConstantOutDegree`, `Quiver.MinimalResolvingFactor.isStronglyConnected`): canonical isomorphism induced by any right resolver, collapse to `SingleObj (Fin k)` in the constant out-degree case, and preservation of strong connectivity.
5. **Concrete finite checks** (`Quiver.card_minimalResolvingFactor_twoResetVertex`, `Quiver.card_minimalResolvingFactor_twoCycleVertex`, `Quiver.TwoAsymVertex`, `Quiver.card_minimalResolvingFactor_twoAsymVertex`).

**Public declarations** (extracted from source; the module docstring lists none)

`IsRightResolvingCongruence`, `isRightResolvingCongruence_iff`, `bot_isRightResolvingCongruence`, `ker_obj_isRightResolvingCongruence`, `CongruenceQuotient`, `congruenceQuotientMap`, `congruenceQuotientMap_obj`, `congruenceQuotientMap_isRightResolver`, `sSup_isRightResolvingCongruence`, `maxRightResolvingSetoid`, `le_maxRightResolvingSetoid`, `maxRightResolvingSetoid_isRightResolvingCongruence`, `MinimalResolvingFactor`, `minimalResolvingMap`, `minimalResolvingMap_surjective`, `minimalResolvingMap_eq_iff`, `minimalResolvingPrefunctor`, `minimalResolvingPrefunctor_obj`, `minimalResolvingPrefunctor_isRightResolver`, `isRightResolvingFactor_minimalResolvingFactor`, `minimalResolvingFactor_le_of_isRightResolvingFactor`, `exists_unique_minimalResolvingFactor`, `eq_bot_of_isRightResolvingCongruence`, `equiv_obj_eq_id`, `equiv_objEquiv_eq_refl`, `obj_eq_minimalResolvingMap`, `equiv_objEquiv_minimalResolvingMap`, `equivOfFactor`, `equivOfFactor_objEquiv_minimalResolvingMap`, `equivSingleObj`, `equivSingleObjOfConstantOutDegree`, `isStronglyConnected`, `minimalResolvingFactor_twoResetVertex_equiv`, `card_minimalResolvingFactor_twoResetVertex`, `minimalResolvingFactor_twoCycleVertex_equiv`, `card_minimalResolvingFactor_twoCycleVertex`, `TwoAsymVertex`, `TwoAsymHom`, `isStronglyConnected_twoAsymVertex`, `not_isConstantOutDegree_twoAsymVertex` …

**Literature-linked results**

- *theorem, close match* — Proves supremum closure of right-resolving congruences, universal terminal factorization through M(V), and collapse to a single-vertex bouquet under constant out-degree. (34 declarations; Ashley, Marcus & Tuncel 1997; Adler, Goodwyn & Weiss 1977)

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Assem, Skowronski & Simson 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Ashley, Marcus & Tuncel 1997](https://doi.org/10.1017/s0143385797069745), *The classification of one-sided Markov chains*; [Adler, Goodwyn & Weiss 1977](https://doi.org/10.1007/bf02761605), *Equivalence of topological Markov shifts*


### Complete Directed Multigraphs, Directed Multigraph Joins, and Disjoint Copies

`PaperLib.Combinatorics.Quiver.MultigraphJoin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/MultigraphJoin.lean) · 55 public theorems · 29 definitions · 964 lines

This module extends quiver isomorphisms (`Quiver.Equiv`) with composition and finite-cardinality invariants, and constructs three foundational quiver-combinatorial operations modeling weighted directed multigraph decompositions:

1. **Transitivity and cardinality invariants of quiver isomorphisms (`Quiver.Equiv`)**: composition `Quiver.Equiv.trans` with associativity and unit laws, inverse vertex-map simplification `Quiver.Equiv.objEquiv_symm`, and invariance of vertex, arrow, outgoing-star, and incoming-costar cardinalities (`Quiver.Equiv.card_obj_eq`, `Quiver.Equiv.card_hom_eq`, `Quiver.Equiv.exists_card_hom_eq_iff`, `Quiver.Equiv.card_star_eq`, `Quiver.Equiv.card_costar_eq`).
2. **Complete directed multigraphs (`Quiver.CompleteMultigraph m ω`)**: the `m`-vertex quiver in which every ordered pair of vertices (including self-loops `u = v`) carries `ω` parallel directed arrows (`Fin ω`), equipped with vertex/arrow `Fin` equivalences, finiteness and nontriviality instances, star/costar cardinalities `m * ω`, and parameter congruence `Quiver.CompleteMultigraph.congr`.
3. **Directed multigraph joins (`Quiver.DirectedJoin V₁ V₂ d`)**: the asymmetric join `V₁ ⊕ V₂` preserving internal arrows of `V₁` and `V₂`, adjoining `d` parallel directed arrows from every vertex of `V₂` to every vertex of `V₁`, and placing zero arrows from `V₁` to `V₂`, together with canonical hom-set and star/costar equivalences, congruence `Quiver.DirectedJoin.congr`, and empty-factor collapses `Quiver.DirectedJoin.emptyRightEquiv` and `Quiver.DirectedJoin.emptyLeftEquiv`.
4. **Disjoint copies (`Quiver.DisjointCopies m V`)**: the `m`-fold disjoint union `Fin m × V` with arrows confined within each copy, equipped with same-copy hom equivalences, cross-copy emptiness, congruence `Quiver.DisjointCopies.congr`, single-copy isomorphism `Quiver.DisjointCopies.oneEquiv`, and zero-copy emptiness `Quiver.DisjointCopies.zeroIsEmpty`.
5. **Nontriviality and non-commutativity witnesses**: concrete `[Nontrivial]` separating examples showing that `Quiver.DirectedJoin` is non-commutative up to quiver isomorphism (`Quiver.not_nonempty_equiv_directedJoin_swap`) and separating `CompleteMultigraph 2 3` from `DisjointCopies 2 (CompleteMultigraph 1 3)` (`Quiver.not_nonempty_equiv_completeMultigraph_disjointCopies`).

**Main declarations**

- `Quiver.Equiv.trans`, `Quiver.Equiv.objEquiv_trans`, `Quiver.Equiv.homEquiv_trans_apply`, `Quiver.Equiv.refl_trans`, `Quiver.Equiv.trans_refl`, `Quiver.Equiv.trans_assoc`, `Quiver.Equiv.objEquiv_symm`, `Quiver.Equiv.card_obj_eq`, `Quiver.Equiv.card_hom_eq`, `Quiver.Equiv.exists_card_hom_eq_iff`, `Quiver.Equiv.card_star_eq`, `Quiver.Equiv.card_costar_eq`.
- `Quiver.CompleteMultigraph`, `Quiver.CompleteMultigraph.equivFin`, `Quiver.CompleteMultigraph.homEquivFin`, `Quiver.CompleteMultigraph.card_vertex`, `Quiver.CompleteMultigraph.card_hom`, `Quiver.CompleteMultigraph.card_star`, `Quiver.CompleteMultigraph.card_costar`, `Quiver.CompleteMultigraph.isEmpty_hom_zero`, `Quiver.CompleteMultigraph.subsingleton_of_le_one`, `Quiver.CompleteMultigraph.congr`.
- `Quiver.DirectedJoin`, `Quiver.DirectedJoin.inl`, `Quiver.DirectedJoin.inr`, `Quiver.DirectedJoin.equivSum`, `Quiver.DirectedJoin.inlHomEquiv`, `Quiver.DirectedJoin.inrHomEquiv`, `Quiver.DirectedJoin.inrToInlEquiv`, `Quiver.DirectedJoin.instIsEmptyInlToInr`, `Quiver.DirectedJoin.card_vertex`, `Quiver.DirectedJoin.card_hom_inl_inl`, `Quiver.DirectedJoin.card_hom_inr_inr`, `Quiver.DirectedJoin.card_hom_inr_inl`, `Quiver.DirectedJoin.card_hom_inl_inr`, `Quiver.DirectedJoin.starInlEquiv`, `Quiver.DirectedJoin.starInrEquiv`, `Quiver.DirectedJoin.congr`, `Quiver.DirectedJoin.emptyRightEquiv`, `Quiver.DirectedJoin.emptyLeftEquiv`.
- `Quiver.DisjointCopies`, `Quiver.DisjointCopies.equivProd`, `Quiver.DisjointCopies.sameHomEquiv`, `Quiver.DisjointCopies.isEmpty_hom_of_idx_ne`, `Quiver.DisjointCopies.card_vertex`, `Quiver.DisjointCopies.card_hom_same`, `Quiver.DisjointCopies.card_hom_of_idx_ne`, `Quiver.DisjointCopies.congr`, `Quiver.DisjointCopies.oneEquiv`, `Quiver.DisjointCopies.zeroIsEmpty`.
- `Quiver.not_nonempty_equiv_directedJoin_swap`, `Quiver.not_nonempty_equiv_completeMultigraph_disjointCopies`.

**Literature-linked results**

- *theorem, close match* — Proves quiver-isomorphism invariance of vertex and star cardinalities, degree and sink/source formulas for directed joins and disjoint copies, and non-commutativity witnesses. (55 declarations; Boldi & Vigna 2002; Bongartz & Gabriel 1982)

**Sources**: [Assem, Skowronski & Simson 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Boldi & Vigna 2002](https://doi.org/10.1016/s0012-365x(00)00455-6), *Fibrations of graphs*; [Bongartz & Gabriel 1982](https://doi.org/10.1007/bf01396624), *Covering spaces in representation-theory*


### Outgoing and Incoming Path Posets, Path Ideals, and Left/Right Noetherian Quivers

`PaperLib.Combinatorics.Quiver.Noetherian.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/Noetherian/Basic.lean) · 73 public theorems · 20 definitions · 570 lines

This module develops the foundational poset and ideal-theoretic notions for left and right Noetherian and finite quivers over arbitrary universe-polymorphic quivers (`Quiver.{v} V`), building on `Quiver.Path.toTotalList` and `Order.PosetIdeal` / `Order.IsNoetherianPoset`:

1. **Opposite path reversal (`Quiver.Path.op`, `Quiver.Path.unop`, `Quiver.Path.opEquiv`)**: order-reversing path involutions between `V` and `Vᵒᵖ`.
2. **Outgoing and incoming path posets (`Quiver.OutPath V x`, `Quiver.InPath V x`)**: right- and left-extension reverse-divisibility partial orders (`PartialOrder`, `OrderTop`), prefix characterizations via `toTotalList`, and canonical opposite-quiver order isomorphisms (`Quiver.outPathOpOrderIsoInPath`, `Quiver.inPathOpOrderIsoOutPath`).
3. **One-sided path ideals (`Quiver.OutPath.IsLeftPathIdeal`, `Quiver.InPath.IsRightPathIdeal`)**: equivalence with nonempty lower sets and canonical order isomorphisms with Birkhoff poset ideals (`Quiver.OutPath.leftPathIdealOrderIsoPosetIdeal`, `Quiver.InPath.rightPathIdealOrderIsoPosetIdeal`).
4. **Left and right Noetherian and finite quivers (`Quiver.IsLeftNoetherian`, `Quiver.IsRightNoetherian`, `Quiver.IsLeftFinite`, `Quiver.IsRightFinite`)**: opposite-quiver dualities and the two-sided chain-condition characterization of left and right finiteness.

**Main declarations**

- `Quiver.Path.op`, `Quiver.Path.unop`, `Quiver.Path.opEquiv`.
- `Quiver.OutPath`, `Quiver.OutPath.comp`, `Quiver.OutPath.cons`, `Quiver.OutPath.le_iff_isPrefix_toTotalList`, `Quiver.OutPath.IsLeftPathIdeal`, `Quiver.OutPath.leftPathIdealOrderIsoPosetIdeal`.
- `Quiver.InPath`, `Quiver.InPath.precomp`, `Quiver.InPath.IsRightPathIdeal`, `Quiver.InPath.rightPathIdealOrderIsoPosetIdeal`.
- `Quiver.outPathOpOrderIsoInPath`, `Quiver.inPathOpOrderIsoOutPath`.
- `Quiver.IsLeftNoetherian`, `Quiver.IsRightNoetherian`, `Quiver.IsLeftFinite`, `Quiver.IsRightFinite`, `Quiver.isRightNoetherian_iff_isLeftNoetherian_op`, `Quiver.isRightFinite_iff_isLeftFinite_op`, `Quiver.finite_outPath_iff_wellFoundedGT_and_wellFoundedLT_posetIdeal`, `Quiver.isLeftFinite_iff_forall_wellFoundedGT_and_wellFoundedLT`, `Quiver.isRightFinite_iff_forall_wellFoundedGT_and_wellFoundedLT`.

**Literature-linked results**

- *theorem, close match* — Proves prefix-extension order laws, order isomorphisms between path ideals and poset ideals, opposite-quiver dualities, and finite-path characterizations via ascending and descending chain conditions. (73 declarations; Alahmadi, Alsulami, Jain & Zelmanov 2012; Tomforde 2007; Bergman 1978)

**Sources**: [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Assem, Skowronski & Simson 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Alahmadi, Alsulami, Jain & Zelmanov 2012](https://doi.org/10.1142/s0219498812502258), *Leavitt path algebras of finite Gelfand–Kirillov dimension*; [Tomforde 2007](https://doi.org/10.1016/j.jalgebra.2007.01.031), *Uniqueness theorems and ideal structure for Leavitt path algebras*; [Bergman 1978](https://doi.org/10.1016/0001-8708(78)90010-5), *The diamond lemma for ring theory*


### Höinghaus–Richter Ray–Cycle Decomposition and the Finite-Vertex Criterion

`PaperLib.Combinatorics.Quiver.Noetherian.Decomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/Noetherian/Decomposition.lean) · 14 public theorems · 23 definitions · 988 lines

This module develops quiver isomorphisms, the standard infinite ray quiver `NatRay`, reachable forward path components `PathComponent`, arrow deletion `deleteArrows`, induced subquivers `Induced`, the Höinghaus–Richter ray–cycle decomposition theorem for Noetherian outgoing path posets, and the finite-vertex characterization of left Noetherian quivers:

1. **Quiver isomorphisms (`Quiver.Equiv`)**: vertex and arrow equivalences inducing star and costar equivalences and preserving sources and sinks.
2. **Standard infinite ray quiver (`Quiver.NatRay`)**: `0 → 1 → 2 → ⋯` on `ℕ`, unique outgoing stars, unique source `0`, and absence of oriented cycles.
3. **Path components, arrow deletion, and induced subquivers (`Quiver.PathComponent`, `Quiver.deleteArrows`, `Quiver.Induced`)**: canonical order isomorphism `OutPath (PathComponent V x) (PathComponent.base V x) ≃o OutPath V x`.
4. **Höinghaus–Richter ray–cycle decomposition (`\label{thm:quiver_ray_cycle_decomposition}`)**: `Order.IsNoetherianPoset (OutPath V x)` holds iff deleting finitely many cut arrows from `PathComponent V x` decomposes it into a finite cycle-rigid core `Q⁰` and finitely many infinite rays `Q¹ ∐ ⋯ ∐ Qⁿ` isomorphic to `NatRay`.
5. **Finite-vertex criterion (`\label{cor:quiver_left_noetherian_finite_vertices}`)**: a quiver on a finite vertex set is left Noetherian iff every hom-type is finite and every vertex lying on an oriented cycle has a unique outgoing arrow.

**Main declarations**

- `Quiver.Equiv`, `Quiver.Equiv.refl`, `Quiver.Equiv.symm`, `Quiver.Equiv.starEquiv`, `Quiver.Equiv.costarEquiv`, `Quiver.Equiv.isSource_iff`, `Quiver.Equiv.isSink_iff`.
- `Quiver.NatRay`, `Quiver.NatRay.uniqueStar`, `Quiver.NatRay.isSource_iff`, `Quiver.NatRay.not_liesOnOrientedCycle`.
- `Quiver.PathComponent`, `Quiver.PathComponent.base`, `Quiver.PathComponent.inclusion`, `Quiver.PathComponent.reachable_base`, `Quiver.outPathPathComponentOrderIso`.
- `Quiver.deleteArrows`, `Quiver.deleteArrows.vertex`, `Quiver.Induced`, `Quiver.Induced.inclusion`.
- `Quiver.isNoetherianPoset_outPath_iff_rayCycleDecomposition`, `Quiver.isLeftNoetherian_iff_of_finite`.

**Literature-linked results**

- *theorem, exact match* — Proves the ray-and-exitless-cycle structural characterization of Noetherian outgoing path posets and left-Noetherian finite quivers. (14 declarations; Alahmadi, Alsulami, Jain & Zelmanov 2012; Kumjian, Pask, Raeburn & Renault 1997)

**Sources**: [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Assem, Skowronski & Simson 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Alahmadi, Alsulami, Jain & Zelmanov 2012](https://doi.org/10.1142/s0219498812502258), *Leavitt path algebras of finite Gelfand–Kirillov dimension*; [Tomforde 2007](https://doi.org/10.1016/j.jalgebra.2007.01.031), *Uniqueness theorems and ideal structure for Leavitt path algebras*; [Kumjian, Pask, Raeburn & Renault 1997](https://doi.org/10.1006/jfan.1996.3001), *Graphs, Groupoids, and Cuntz–Krieger Algebras*


### Lexicographic Gröbner Path Orders and Separating Quiver Witnesses

`PaperLib.Combinatorics.Quiver.Noetherian.GroebnerOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/Noetherian/GroebnerOrder.lean) · 34 public theorems · 12 definitions · 695 lines

This module develops lexicographic Gröbner linear orders on outgoing paths and fixed-endpoint path sets, together with separating quiver witnesses for left/right Noetherianity and finiteness, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Lexicographic Gröbner linear orders (`PaperLib.Quiver.LexOutPath`, `PaperLib.Quiver.LexPath`)**: given a linear order on bundled arrows `Quiver.Total V`, pulling back the reversed lexicographic order on `List (Quiver.Total V)` defines linear orders on `PaperLib.Quiver.LexOutPath V x` (with greatest element `⊤`) and `PaperLib.Quiver.LexPath V x y` that refine the prefix order on `Quiver.OutPath V x`.
2. **Gröbner order transfer and strict right-composition monotonicity**: when `Order.IsNoetherianPoset (Quiver.OutPath V x)` holds, `PaperLib.Quiver.LexOutPath V x` and every `PaperLib.Quiver.LexPath V x y` are Noetherian linear orders (`WellFoundedGT`, so every nonempty subset has a maximal element), and strict inequality `p₁ < p₂` in `PaperLib.Quiver.LexPath V x y` is preserved under right composition: `p₁.comp ω < p₂.comp ω`.
3. **Separating quiver witnesses**: `TauCeti.Quiver.OneLoop` and `Quiver.DisjointTwoLoopsQuiver` (left and right Noetherian, neither left nor right finite), `PaperLib.Quiver.TwoLoopQuiver` and `Quiver.CompleteTwoQuiver` (neither left nor right Noetherian), `Quiver.NatRay` (infinite vertices, left Noetherian, right finite, not left finite), and `PaperLib.Quiver.InFanQuiver` (left finite, not right Noetherian).

**Main definitions**

- `PaperLib.Quiver.LexOutPath`, `PaperLib.Quiver.LexOutPath.equivOutPath`: outgoing paths equipped with the reversed lexicographic linear order refining prefix extension.
- `PaperLib.Quiver.LexPath`, `PaperLib.Quiver.LexPath.equivPath`, `PaperLib.Quiver.LexPath.toLexOutPath`, `PaperLib.Quiver.LexPath.toLexOutPathOrderEmbedding`: fixed-endpoint paths equipped with the restricted lexicographic linear order.
- `PaperLib.Quiver.TwoLoopQuiver`: the one-vertex two-loop quiver.
- `PaperLib.Quiver.InFanQuiver`, `PaperLib.Quiver.InFanQuiver.hub`, `PaperLib.Quiver.InFanQuiver.leaf`, `PaperLib.Quiver.InFanQuiver.arrow`: the countable incoming fan quiver on `Option ℕ`.

**Main results**

- `PaperLib.Quiver.LexOutPath.instLinearOrder`, `PaperLib.Quiver.LexOutPath.instOrderTop`, `PaperLib.Quiver.LexOutPath.lt_of_outPath_lt`, `PaperLib.Quiver.LexOutPath.le_of_outPath_le`, `PaperLib.Quiver.LexOutPath.instIsNoetherianPoset`, `PaperLib.Quiver.LexOutPath.instWellFoundedGT`: Gröbner linear order and Noetherian transfer on outgoing paths.
- `PaperLib.Quiver.LexPath.instIsNoetherianPoset`, `PaperLib.Quiver.LexPath.instWellFoundedGT`, `PaperLib.Quiver.LexPath.exists_maximal_of_nonempty`, `PaperLib.Quiver.LexPath.comp_lt_comp_of_lt`: Noetherian transfer, maximal elements in nonempty subsets, and strict right-composition monotonicity `(G1)` on fixed-endpoint paths.
- `PaperLib.Quiver.isLeftNoetherian_oneLoop`, `PaperLib.Quiver.isRightNoetherian_oneLoop`, `PaperLib.Quiver.not_isLeftFinite_oneLoop`, `PaperLib.Quiver.not_isRightFinite_oneLoop`, `PaperLib.Quiver.isLeftNoetherian_disjointTwoLoopsQuiver`, `PaperLib.Quiver.isRightNoetherian_disjointTwoLoopsQuiver`, `PaperLib.Quiver.not_isLeftFinite_disjointTwoLoopsQuiver`, `PaperLib.Quiver.not_isRightFinite_disjointTwoLoopsQuiver`, `PaperLib.Quiver.not_isLeftNoetherian_twoLoopQuiver`, `PaperLib.Quiver.not_isRightNoetherian_twoLoopQuiver`, `PaperLib.Quiver.not_isLeftNoetherian_completeTwoQuiver`, `PaperLib.Quiver.not_isRightNoetherian_completeTwoQuiver`, `PaperLib.Quiver.isLeftNoetherian_natRay`, `PaperLib.Quiver.isRightFinite_natRay`, `PaperLib.Quiver.isRightNoetherian_natRay`, `PaperLib.Quiver.not_isLeftFinite_natRay`, `PaperLib.Quiver.isLeftFinite_inFanQuiver`, `PaperLib.Quiver.isLeftNoetherian_inFanQuiver`, `PaperLib.Quiver.not_isRightNoetherian_inFanQuiver`, `PaperLib.Quiver.not_isRightFinite_inFanQuiver`: separating Noetherian and finiteness witnesses.

**Literature-linked results**

- *theorem, close match* — Proves well-foundedness and path-composition monotonicity of length-lexicographic Gröbner orders and establishes separating witnesses among left/right Noetherian and finite-path classes. (34 declarations; Bergman 1978; Green 2000; Alahmadi, Alsulami, Jain & Zelmanov 2012)

**Sources**: [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Bergman 1978](https://doi.org/10.1016/0001-8708(78)90010-5), *The diamond lemma for ring theory*; [Green 2000](https://doi.org/10.1006/jsco.1999.0324), *Multiplicative Bases, Gröbner Bases, and Right Gröbner Bases*; [Alahmadi, Alsulami, Jain & Zelmanov 2012](https://doi.org/10.1142/s0219498812502258), *Leavitt path algebras of finite Gelfand–Kirillov dimension*


### Maximal Outgoing Paths, Krause's Characterization, and Cycle Out-Degree Bounds

`PaperLib.Combinatorics.Quiver.Noetherian.MaximalPath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/Noetherian/MaximalPath.lean) · 34 public theorems · 6 definitions · 588 lines

This module develops maximal outgoing paths, prefix extension, Krause's three-way characterization of Noetherian outgoing path posets, cycle-reachability out-degree bounds, and oriented cycle membership for arbitrary universe-polymorphic quivers (`Quiver.{v} V`):

1. **Finite prefixes of infinite rays (`Quiver.InfinitePath.prefixOutPath`)**: antitone embedding of prefixes of an infinite ray into `Quiver.OutPath V x`, recovery from `prependPath`, and ray extensionality by finite prefixes.
2. **Maximal outgoing paths (`Quiver.MaximalOutPath V x`)**: finite sink-ending paths plus infinite rays starting at `x`, prefix relation `HasPrefix`, prefix extensionality, and `Quiver.OutPath.exists_maximalOutPath_hasPrefix`.
3. **Three-way Noetherian equivalence (`Quiver.tfae_isNoetherianPoset_outPath`)**: equivalence between `Order.IsNoetherianPoset (OutPath V x)`, local star finiteness plus finite branching, and finiteness of `MaximalOutPath V x`.
4. **Cycle-reachability out-degree bound and oriented cycles (`Quiver.subsingleton_star_of_reachable_of_cycle`, `Quiver.LiesOnOrientedCycle`)**: every vertex reachable from a vertex lying on an oriented cycle has out-degree at most `1` when `OutPath V x` is Noetherian.

**Main declarations**

- `Quiver.InfinitePath.prefixOutPath`, `Quiver.InfinitePath.prefixOutPath_antitone`, `Quiver.InfinitePath.prefixOutPath_prependPath`, `Quiver.InfinitePath.ext_of_prefixOutPath`.
- `Quiver.MaximalOutPath`, `Quiver.MaximalOutPath.equivSum`, `Quiver.MaximalOutPath.HasPrefix`, `Quiver.MaximalOutPath.ext_hasPrefix`, `Quiver.OutPath.exists_maximalOutPath_hasPrefix`.
- `Quiver.tfae_isNoetherianPoset_outPath`, `Quiver.isNoetherianPoset_outPath_iff_finite_star_and_branching`, `Quiver.isNoetherianPoset_outPath_iff_finite_maximalOutPath`, `Quiver.finite_star_and_branching_iff_finite_maximalOutPath`, `Quiver.isLeftNoetherian_iff_forall_finite_maximalOutPath`, `Quiver.isNoetherianPoset_outPath_iff_natCard_star_eventually_le_one`.
- `Quiver.subsingleton_star_of_reachable_of_cycle`, `Quiver.LiesOnOrientedCycle`, `Quiver.Path.IsCycle.liesOnOrientedCycle`, `Quiver.hasCycle_iff_exists_liesOnOrientedCycle`, `Quiver.LiesOnOrientedCycle.of_comp`, `Prefunctor.liesOnOrientedCycle`.

**Literature-linked results**

- *theorem, close match* — Proves König-type infinite-ray existence on locally finite quivers with unbounded outgoing paths and establishes disjoint-exitless-cycle criteria obstructing infinite branching. (34 declarations; Alahmadi, Alsulami, Jain & Zelmanov 2012; Kumjian, Pask, Raeburn & Renault 1997)

**Sources**: [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Alahmadi, Alsulami, Jain & Zelmanov 2012](https://doi.org/10.1142/s0219498812502258), *Leavitt path algebras of finite Gelfand–Kirillov dimension*; [Kumjian, Pask, Raeburn & Renault 1997](https://doi.org/10.1006/jfan.1996.3001), *Graphs, Groupoids, and Cuntz–Krieger Algebras*


### Periodic Quivers, Quotient Coverings, Metric Balls, and the Translation Homomorphism

`PaperLib.Combinatorics.Quiver.PeriodicGraph.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/PeriodicGraph/Basic.lean) · 66 public theorems · 25 definitions · 1,233 lines

This module develops the foundational theory of positively weighted quivers and periodic quivers:

1. Positive arrow weights `PaperLib.Quiver.PosWeight`, weighted path lengths `PaperLib.Quiver.Path.posWeight`, and the extended-natural-number directed quiver distance `PaperLib.Quiver.dist`.
2. Equivariant additive group actions `PaperLib.Quiver.IsEquivariantAddAction` on vertices and total arrows, translation prefunctors `PaperLib.Quiver.vaddPrefunctor`, and weight invariance `PaperLib.Quiver.IsWeightInvariant`.
3. Quotient quivers `PaperLib.Quiver.AddQuotient`, the total-arrow equivalence `PaperLib.Quiver.totalAddQuotientEquiv`, the quotient projection `PaperLib.Quiver.quotientPrefunctor`, and the induced positive weight `PaperLib.Quiver.quotientWeight`.
4. Periodic quivers `PaperLib.Quiver.IsPeriodic` (covering both rank `n = 0` and rank `n > 0`), the free abelian isomorphism `PaperLib.Quiver.IsPeriodic.exists_addEquiv_fin_int`, the covering property `PaperLib.Quiver.quotientPrefunctor_isCovering`, local star and metric-ball finiteness (`PaperLib.Quiver.finite_metricBall`, `PaperLib.Quiver.IsPeriodic.finite_metricBall`), orbit differences `PaperLib.Quiver.IsPeriodic.orbitDiff`, and the canonical cycle-space translation homomorphism `PaperLib.Quiver.IsPeriodic.chainTranslationHom` with uniqueness `PaperLib.Quiver.IsPeriodic.eq_chainTranslationHom_of_forall_path`.

**Main declarations**

- `PaperLib.Quiver.PosWeight`, `PaperLib.Quiver.Path.posWeight`, `PaperLib.Quiver.Path.length_le_posWeight`, `PaperLib.Quiver.dist`, `PaperLib.Quiver.dist_self`, `PaperLib.Quiver.dist_le_iff`, `PaperLib.Quiver.dist_eq_top_iff`, `PaperLib.Quiver.exists_path_posWeight_eq_of_dist_lt_top`, `PaperLib.Quiver.dist_triangle`.
- `PaperLib.Quiver.IsEquivariantAddAction`, `PaperLib.Quiver.vaddHom`, `PaperLib.Quiver.vaddPrefunctor`, `PaperLib.Quiver.IsWeightInvariant`.
- `PaperLib.Quiver.AddQuotient`, `PaperLib.Quiver.totalAddQuotientEquiv`, `PaperLib.Quiver.quotientPrefunctor`, `PaperLib.Quiver.quotientWeight`, `PaperLib.Quiver.posWeight_mapPath`, `PaperLib.Prefunctor.posWeight_mapPath`.
- `PaperLib.Quiver.IsPeriodic`, `PaperLib.Quiver.IsPeriodic.exists_addEquiv_fin_int`, `PaperLib.Quiver.quotientPrefunctor_isCovering`, `PaperLib.Quiver.IsPeriodic.finite_star`, `PaperLib.Quiver.finite_metricBall`, `PaperLib.Quiver.IsPeriodic.finite_metricBall`, `PaperLib.Quiver.IsPeriodic.orbitDiff`, `PaperLib.Quiver.IsPeriodic.chainTranslationHom`, `PaperLib.Quiver.IsPeriodic.chainTranslationHom_mapPath`, `PaperLib.Quiver.IsPeriodic.eq_chainTranslationHom_of_forall_path`.

**Literature-linked results**

- *theorem, close match* — Combinatorial identities, bounds, and structural theorems proved in PaperLib.Combinatorics.Quiver.PeriodicGraph.Basic: positively weighted periodic quivers, equivariant group actions, finite quotient coverings, metric-ball finiteness, and cycle-space translation homomorphisms. (68 declarations; Kotani & Sunada 2000; Gross 1974; Godsil 2011)

**Sources**: [Sunada 2012](https://doi.org/10.1007/978-4-431-54177-6), *Topological Crystallography*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Kotani & Sunada 2000](https://doi.org/10.1090/s0002-9947-00-02632-5), *Standard realizations of crystal lattices via harmonic maps*; [Gross 1974](https://doi.org/10.1016/0012-365x(74)90006-5), *Voltage graphs*; [Godsil 2011](https://doi.org/10.37236/510), *Periodic Graphs*


### Walk Chains, Walkability, Walk Decomposition, Unique Path Lifting, and Witnesses

`PaperLib.Combinatorics.Quiver.PeriodicGraph.WalkDecomp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/PeriodicGraph/WalkDecomp.lean) · 34 public theorems · 7 definitions · 1,018 lines

This module develops integral `1`-chains of directed walks `PaperLib.Quiver.Path.chain`, walkability of path–cycle pairs `PaperLib.Quiver.Path.IsWalkable`, and the three-part walk-decomposition and lifting theorem:

1. `PaperLib.Quiver.Path.exists_isWalkable_chain_eq`: decomposition of any directed walk into a vertex-simple path and a list of vertex-simple cycles with matching `1`-chain and vertex support.
2. `PaperLib.Quiver.Path.isWalkable_iff_exists_perm`: permutation attachment characterization of `PaperLib.Quiver.Path.IsWalkable`.
3. `PaperLib.Quiver.IsPeriodic.existsUnique_path_lift`: unique path lifting along `PaperLib.Quiver.quotientPrefunctor` from any basepoint lifting the source vertex.

**Main declarations**

- `PaperLib.Quiver.Path.chain`, `PaperLib.Quiver.Path.chain_eq_symmPathChain`, `PaperLib.Quiver.Path.chain_comp`, `PaperLib.Quiver.Path.chain_mapPath`, `PaperLib.Quiver.Path.chain_mem_cycleSpace`, `PaperLib.Quiver.Path.posWeight_eq_sum_chain`, `PaperLib.Quiver.Path.length_eq_sum_chain`.
- `PaperLib.Quiver.Path.IsWalkable`, `PaperLib.Quiver.Path.exists_isWalkable_chain_eq`, `PaperLib.Quiver.Path.isWalkable_iff_exists_perm`.
- `PaperLib.Quiver.IsPeriodic.liftPath`, `PaperLib.Quiver.IsPeriodic.existsUnique_path_lift`.
- `PaperLib.Quiver.TwoOrbitVertex`, `PaperLib.Quiver.twoOrbitWeight`, `PaperLib.Quiver.PeriodicZModTwo`, `PaperLib.Quiver.periodicZModTwoWeight`.

**Literature-linked results**

- *theorem, close match* — Combinatorial identities, bounds, and structural theorems proved in PaperLib.Combinatorics.Quiver.PeriodicGraph.WalkDecomp: integral one-chains of directed walks, simple path-and-cycle walk decompositions, and unique path lifting along periodic quiver coverings. (38 declarations; Kotani & Sunada 2000; Gross 1974; Godsil 2011)

**Sources**: [Sunada 2012](https://doi.org/10.1007/978-4-431-54177-6), *Topological Crystallography*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Kotani & Sunada 2000](https://doi.org/10.1007/s002200050033), *Albanese Maps and Off Diagonal Long Time Asymptotics for the Heat Kernel*; [Gross 1974](https://doi.org/10.1016/0012-365x(74)90006-5), *Voltage graphs*; [Godsil 2011](https://doi.org/10.37236/510), *Periodic Graphs*


### Primitive Closed Paths and Fine–Wilf Period Reduction

`PaperLib.Combinatorics.Quiver.PrimitivePath.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/PrimitivePath/Basic.lean) · 50 public theorems · 1 definitions · 1,009 lines

This module develops primitive closed paths (`Quiver.Path.IsPrimitiveClosed`), Euclidean period reduction for periodic infinite rays (`Quiver.InfinitePath.drop_gcd`), unique primitive root factorization (`Quiver.Path.existsUnique_isPrimitiveClosed_eq_loopPow`), and prepend-prefix uniqueness (`Quiver.Path.eq_loopPow_of_prependPath_periodicInfinitePath_eq`) over an arbitrary universe-polymorphic quiver `V` (`Quiver.{v} V`).

**Main declarations**

- `Quiver.Path.loopPow_succ'`, `Quiver.Path.loopPow_loopPow`, `Quiver.Path.IsPrimitiveClosed`, `Quiver.Path.isPrimitiveClosed_toPath`, `Quiver.Path.IsReturnPath.isPrimitiveClosed`, `Quiver.Path.IsCycle.isPrimitiveClosed`, `Quiver.Path.periodicInfinitePath_cast`.
- `Quiver.InfinitePath.drop_gcd`, `Quiver.InfinitePath.prefixPath_mul_eq_loopPow`, `Quiver.InfinitePath.eq_periodicInfinitePath_of_drop_eq`, `Quiver.InfinitePath.exists_prefixPath_toTotalList_ne`.
- `Quiver.Path.exists_isPrimitiveClosed_eq_loopPow`, `Quiver.Path.eq_of_isPrimitiveClosed_periodicInfinitePath_eq`, `Quiver.Path.existsUnique_isPrimitiveClosed_eq_loopPow`, `Quiver.Path.eq_loopPow_of_prependPath_periodicInfinitePath_eq`.

**Literature-linked results**

- *theorem, exact match* — Proves the Fine-Wilf greatest-common-divisor period reduction for periodic infinite rays together with existence and uniqueness of primitive closed-path roots. (50 declarations; Fine & Wilf 1965; Kumjian, Pask, Raeburn & Renault 1997)

**Sources**: [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Fine & Wilf 1965](https://doi.org/10.1090/s0002-9939-1965-0174934-9), *Uniqueness Theorems for Periodic Functions*; [Kumjian, Pask, Raeburn & Renault 1997](https://doi.org/10.1006/jfan.1996.3001), *Graphs, Groupoids, and Cuntz–Krieger Algebras*


### Cyclic Rotations, Tail Equivalence, and Rationality of Rays

`PaperLib.Combinatorics.Quiver.PrimitivePath.TailEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/PrimitivePath/TailEquiv.lean) · 42 public theorems · 11 definitions · 645 lines

This module develops cyclic rotation equivalence of closed paths (`Quiver.Path.IsCyclicRotation`), tail equivalence of infinite rays (`Quiver.InfinitePath.TailEquiv`, `Quiver.InfinitePath.tailSetoid`), rational versus irrational infinite rays (`Quiver.InfinitePath.IsRational`, `Quiver.InfinitePath.IsIrrational`), the rational normal form and cyclic-rotation characterization of tail equivalence on periodic rays, and explicit 2-vertex witnesses on `Quiver.CompleteTwoQuiver`. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Quiver.Path.IsCyclicRotation`: cyclic rotation equivalence on closed paths in a quiver.
- `Quiver.InfinitePath.TailEquiv` and `Quiver.InfinitePath.tailSetoid`: tail equivalence of infinite directed rays and its associated `Setoid`.
- `Quiver.InfinitePath.IsRational` and `Quiver.InfinitePath.IsIrrational`: eventually periodic (rational) and non-periodic (irrational) infinite rays.
- `Quiver.CompleteTwoQuiver.loopFalse`, `Quiver.CompleteTwoQuiver.loopTrue`, `Quiver.CompleteTwoQuiver.twoCycleFalse`, `Quiver.CompleteTwoQuiver.twoCycleTrue`, `Quiver.CompleteTwoQuiver.irrationalVertexSeq`, `Quiver.CompleteTwoQuiver.irrationalRay`: explicit primitive closed paths and an aperiodic ray on `Quiver.CompleteTwoQuiver`.

**Main results**

- `Quiver.Path.IsCyclicRotation.refl`, `Quiver.Path.IsCyclicRotation.symm`, `Quiver.Path.IsCyclicRotation.trans`, `Quiver.Path.IsCyclicRotation.length_eq`, `Quiver.Path.IsCyclicRotation.isCycle_iff`, `Quiver.Path.IsCyclicRotation.isPrimitiveClosed_iff`: equivalence-relation and invariance properties of cyclic rotation.
- `Quiver.Path.drop_periodicInfinitePath_comp` and `Quiver.Path.exists_isCyclicRotation_periodicInfinitePath_eq_drop`: shifts of periodic rays coincide with periodic rays of cyclic rotations.
- `Quiver.InfinitePath.tailEquiv_iff_exists_pos`, `Quiver.InfinitePath.tailEquiv_drop`, `Quiver.InfinitePath.tailEquiv_cons`, `Quiver.InfinitePath.tailEquiv_prependPath`: invariance of tail equivalence under shifts and finite path prepending.
- `Quiver.InfinitePath.isRational_iff_exists_isPrimitiveClosed` and `Quiver.InfinitePath.isRational_iff_exists_prependPath_isPrimitiveClosed`: rational ray normal form via a finite prefix prepended onto a primitive periodic ray.
- `Quiver.Path.tailEquiv_periodicInfinitePath_iff_isCyclicRotation` and `Quiver.Path.tailEquiv_prependPath_periodicInfinitePath_iff`: cyclic-rotation characterization of tail equivalence for periodic and eventually periodic rays.
- `Quiver.CompleteTwoQuiver.isIrrational_irrationalRay`: explicit irrational ray witness.

**Literature-linked results**

- *theorem, close match* — Proves preservation of primitivity under cyclic rotation, normal-form characterizations of rational rays, tail-equivalence criteria via cyclic rotation of primitive periods, and irrational-ray witnesses. (42 declarations; Kumjian, Pask, Raeburn & Renault 1997; Fine & Wilf 1965)

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Kumjian, Pask, Raeburn & Renault 1997](https://doi.org/10.1006/jfan.1996.3001), *Graphs, Groupoids, and Cuntz–Krieger Algebras*; [Fine & Wilf 1965](https://doi.org/10.1090/s0002-9939-1965-0174934-9), *Uniqueness Theorems for Periodic Functions*


### Right-Resolving Morphisms, Path Lifting, Synchronizing Resolvers, and Stability Quotients

`PaperLib.Combinatorics.Quiver.ResolvingMorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/ResolvingMorphism.lean) · 182 public theorems · 32 definitions · 1,460 lines

Flags: 1 formalization caveat

This module develops right-resolving, left-resolving, and bi-resolving quiver morphisms, period and aperiodicity invariants, unique path lifting with pullback/image-set dynamics, and MacDonald's stability-quotient and composition theorems for synchronizing resolvers over arbitrary universe-polymorphic quivers:

1. **Quiver isomorphism API and cycle/degree invariants** (`Quiver.Equiv.trans_toPrefunctor`, `Prefunctor.IsIso`, `Quiver.followerSet`, `Quiver.cycleLengths`, `Quiver.period`, `Quiver.IsAperiodic`, `Quiver.HasConstantOutDegree`, `Quiver.IsConstantOutDegree`, and `Quiver.SingleObj (Fin k)` lemmas).
2. **Resolvers and factor preorders** (`Prefunctor.IsRightResolver`, `Prefunctor.IsLeftResolver`, `Prefunctor.IsBiResolver`, `Quiver.IsRightResolvingFactor`): composition closure, arrow surjectivity, strong connectivity preservation, finite-quiver antisymmetry, and equivalence between bi-resolvers and surjective `Prefunctor.IsCovering` morphisms.
3. **Path lifting and set dynamics** (`Prefunctor.pathStarEquiv`, `Prefunctor.liftPath`, `Prefunctor.liftEnd`, `Prefunctor.preimageFiber`, `Prefunctor.preimageSet`, `Prefunctor.imageSet`).
4. **Stability relation, synchronizing resolvers, and MacDonald's theorems** (`Prefunctor.StabilityRel`, `Prefunctor.stabilitySetoid`, `Prefunctor.IsSynchronizing`, `Quiver.IsSynchronizingFactor`, `Quiver.StabilityQuotient`, `Prefunctor.stabilityQuotientMap`, `Prefunctor.stabilityQuotientFactor`, `Prefunctor.stabilityQuotient_eq_stabilityRel_trivial`, `Prefunctor.isSynchronizing_comp_iff`).
5. **Concrete finite examples** (`Quiver.TwoResetVertex`, `Quiver.twoResetPrefunctor`, `Quiver.TwoCycleVertex`, `Quiver.twoCyclePrefunctor`).

**Public declarations** (extracted from source; the module docstring lists none)

`trans_toPrefunctor`, `toPrefunctor_bijective`, `followerSet`, `mem_followerSet_iff`, `cycleLengths`, `mem_cycleLengths_iff`, `period`, `dvd_period_iff`, `period_dvd`, `period_pos_iff`, `period_eq_zero_iff`, `period_dvd_of_cycleLengths_subset`, `IsAperiodic`, `isAperiodic_iff`, `IsAperiodic.cycleLengths_nonempty`, `IsAperiodic.nonempty`, `isAperiodic_of_one_mem_cycleLengths`, `IsAperiodic.of_cycleLengths_subset`, `HasConstantOutDegree`, `hasConstantOutDegree_iff`, `HasConstantOutDegree.finite_star`, `IsConstantOutDegree`, `isConstantOutDegree_iff`, `HasConstantOutDegree.isConstantOutDegree`, `cycleLengths_eq`, `period_eq`, `isAperiodic_iff`, `isStronglyConnected_iff`, `hasConstantOutDegree_iff`, `isConstantOutDegree_iff`, `SingleObj.starEquiv`, `SingleObj.starEquiv_apply`, `SingleObj.starEquiv_symm_apply`, `hasConstantOutDegree_singleObj_fin`, `isConstantOutDegree_singleObj_fin`, `isStronglyConnected_singleObj`, `isStronglyConnected_singleObj_fin`, `isSStronglyConnected_singleObj_fin`, `isAperiodic_singleObj_fin`, `IsIso` …

**Literature-linked results**

- *theorem, close match* — Proves unique path lifting, equivalence between surjective coverings and bi-resolvers, MacDonald's stability-quotient and synchronizing composition theorems, and concrete finite examples. (182 declarations; Adler, Goodwyn & Weiss 1977; Ashley, Marcus & Tuncel 1997; Trahtman 2009)

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Assem, Skowronski & Simson 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Adler, Goodwyn & Weiss 1977](https://doi.org/10.1007/bf02761605), *Equivalence of topological Markov shifts*; [Ashley, Marcus & Tuncel 1997](https://doi.org/10.1017/s0143385797069745), *The classification of one-sided Markov chains*; [Trahtman 2009](https://doi.org/10.1007/s11856-009-0062-5), *The road coloring problem*


### Trahtman's Road Colouring Theorem

`PaperLib.Combinatorics.Quiver.RoadColouring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/RoadColouring.lean) · 17 public theorems · 16 definitions · 1,438 lines

This module proves Trahtman's Road Colouring Theorem (solving the Adler–Goodwyn–Weiss conjecture) for arbitrary universe-polymorphic finite quivers under standard Lean axioms:

1. **Road colourings and local star labellings** (`Prefunctor.IsRoadColouring`, `Prefunctor.roadColouringOfStar`, `Prefunctor.starOfRoadColouring`, `Prefunctor.roadColouringEquiv`): equivalence between right-resolving morphisms into `SingleObj (Fin k)` and vertexwise bijections `Star u ≃ Fin k`.
2. **Degree lower bounds for aperiodic strongly connected quivers** (`Quiver.pos_outDegree_of_isAperiodic`, `Quiver.two_le_outDegree_of_isStronglyConnected_isAperiodic`).
3. **Trahtman's Core Lemma** (`Quiver.exists_roadColouring_stabilityRel`): every finite strongly connected aperiodic quiver of constant out-degree `k` with `1 < Nat.card V` admits a road colouring with a nontrivial stable pair `I₁ ≠ I₂`, `StabilityRel hφ I₁ I₂`.
4. **Trahtman's Road Colouring Theorem** (`Quiver.exists_synchronizing_roadColouring`, `Quiver.isSynchronizingFactor_singleObj_of_isAperiodic`): every finite strongly connected aperiodic quiver of constant out-degree `k` admits a synchronizing road colouring into `SingleObj (Fin k)`, illustrated on `Quiver.TwoResetVertex`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsRoadColouring`, `isRoadColouring_iff`, `roadColouringOfStar`, `roadColouringOfStar_obj`, `roadColouringOfStar_map`, `roadColouringOfStar_isRightResolver`, `roadColouringOfStar_isRoadColouring`, `starOfRoadColouring`, `starOfRoadColouring_apply`, `starOfRoadColouring_roadColouringOfStar`, `roadColouringOfStar_starOfRoadColouring`, `roadColouringEquiv`, `roadColouringEquiv_apply`, `roadColouringEquiv_symm_apply`, `pos_outDegree_of_isAperiodic`, `two_le_outDegree_of_isStronglyConnected_isAperiodic`, `exists_roadColouring_stabilityRel`, `exists_synchronizing_roadColouring`, `isSynchronizingFactor_singleObj_of_isAperiodic`, `isSynchronizingFactor_singleObj_twoResetVertex`

**Literature-linked results**

- *theorem, exact match* — Proves Trahtman's core stable-pair lemma and Trahtman's Road Colouring Theorem establishing synchronizing road colourings for every finite strongly connected aperiodic constant-outdegree quiver. (17 declarations; Trahtman 2009; Friedman 1990; O'Brien 1981)

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Trahtman 2009](https://doi.org/10.1007/s11856-009-0062-5), *The road coloring problem*; [Adler, Goodwyn & Weiss 1977](https://doi.org/10.1007/bf02761605), *Equivalence of topological Markov shifts*; [Friedman 1990](https://doi.org/10.1090/s0002-9939-1990-0953004-8), *On the Road Coloring Problem*; [O'Brien 1981](https://doi.org/10.1007/bf02762860), *The road-colouring problem*


### Skew-Symmetric Flow Rounding on Locally Finite Quivers

`PaperLib.Combinatorics.Quiver.SkewFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/SkewFlow.lean) · 28 public theorems · 12 definitions · 1,488 lines

This module formalizes skew-symmetric flows, vertex divergences, and the integer rounding theorem for real skew-symmetric flows with integer vertex divergences on arbitrary locally finite quivers equipped with an involutive arrow reversal (`Quiver.HasInvolutiveReverse`), together with its specialization to locally finite `SimpleGraph`s and concrete nontrivial positive and sharpness witnesses.

**Main declarations**

- `Quiver.IsSkewFlow`, `Quiver.isSkewFlow_def`, `Quiver.isSkewFlow_iff`, `Quiver.IsSkewFlow.apply_eq_zero_of_reverse_eq`, `Quiver.IsSkewFlow.zero`, `Quiver.IsSkewFlow.neg`, `Quiver.isSkewFlow_neg_iff`, `Quiver.IsSkewFlow.add`, `Quiver.IsSkewFlow.sub`, `Quiver.IsSkewFlow.map`, `Quiver.IsSkewFlow.sum_divergence_eq_zero`.
- `Quiver.HasVertexDivergence`, `Quiver.hasVertexDivergence_def`, `Quiver.hasVertexDivergence_iff`, `Quiver.HasVertexDivergence.zero`, `Quiver.HasVertexDivergence.neg`, `Quiver.hasVertexDivergence_neg_iff`, `Quiver.HasVertexDivergence.add`, `Quiver.HasVertexDivergence.sub`, `Quiver.HasVertexDivergence.map`.
- `Quiver.exists_int_isSkewFlow_of_finite`: integer rounding of real skew-symmetric flows on finite quivers with involutive arrow reversal.
- `Quiver.exists_int_isSkewFlow_bounds`: integer rounding of real skew-symmetric flows on arbitrary locally finite quivers with involutive arrow reversal.
- `Quiver.exists_int_isSkewFlow_floor_or_floor_add_one`: corollary yielding `t e = ⌊p e⌋ ∨ t e = ⌊p e⌋ + 1`, `|(t e : ℝ) - p e| < 1`, and `|(t e : ℝ)| ≤ |p e| + 1`.
- `SimpleGraph.exists_int_skewFlow_bounds`, `SimpleGraph.exists_int_skewFlow_neighborFinset`: specializations to locally finite simple graphs.
- `Quiver.SymTriangleQuiver`, `Quiver.SymTriangleQuiver.exists_int_rounding_zero_div`, `Quiver.SymTriangleQuiver.exists_int_rounding_nonzero_div`, `Quiver.SymTwoVertexQuiver`, `Quiver.SymTwoVertexQuiver.not_exists_int_skewFlow_half_div`: nontrivial positive rounding witnesses and integrality-sharpness counterexample.

**Literature-linked results**

- *theorem, close match* — Proves integer flow rounding within floor-ceiling bounds for real skew-symmetric flows with integer divergences on finite and arbitrary locally finite quivers via cycle cancellation and Tychonoff compactness. (28 declarations; Tutte 1954; Goddyn, Tarsi & Zhang 1998)

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Tutte 1954](https://doi.org/10.4153/cjm-1954-010-9), *A Contribution to the Theory of Chromatic Polynomials*; [Goddyn, Tarsi & Zhang 1998](https://doi.org/10.1002/(sici)1097-0118(199807)28:3<155::aid-jgt5>3.0.co;2-j), *On (k,d)-colorings and fractional nowhere-zero flows*


### Levi Equidivisibility, the Subpath Poset, Arrow Avoidance, and Path Overlaps

`PaperLib.Combinatorics.Quiver.Subpath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/Subpath.lean) · 124 public theorems · 30 definitions · 1,074 lines

This module develops cancellation, divisibility, arrow avoidance, and overlap combinatorics for directed paths in an arbitrary quiver `V` on `Quiver.Path`, `WideSubquiver`, and `TauCeti.Quiver.TotalPath`. `Quiver.Path.toTotalList` maps `p : Path a b` to its ordered list of bundled arrows in `List (Quiver.Total V)`, determining any `TotalPath V` together with either endpoint (and alone when length is positive). We prove Levi's equidivisibility theorem, two-sided cancellation for `mul?`, the prefix/suffix/subpath partial orders and reversal dualities, the prime property of length-one paths, the arrow-avoiding wide subquiver bijection, and common-extension overlap characterizations with finiteness, propagation, and nontrivial two-vertex witnesses.

**Main declarations**

- `Quiver.Path.toTotalList`, `Quiver.Path.levi`: bundled arrow sequence and Levi equidivisibility.
- `TauCeti.Quiver.TotalPath.nil`, `TauCeti.Quiver.TotalPath.ofHom`, `TauCeti.Quiver.TotalPath.toTotalList`, `TauCeti.Quiver.TotalPath.levi_right`, `TauCeti.Quiver.TotalPath.levi_left`: constructors, extensionality, cancellation, and Levi's equidivisibility theorem on `TotalPath V`.
- `TauCeti.Quiver.TotalPath.IsPrefix`, `TauCeti.Quiver.TotalPath.IsSuffix`, `TauCeti.Quiver.TotalPath.IsSubpath`, `TauCeti.Quiver.TotalPath.IsProperSubpath`: subpath partial orders, infix characterization, and reversal bridges.
- `TauCeti.Quiver.TotalPath.ContainsArrow`, `TauCeti.Quiver.TotalPath.AvoidsArrow`, `TauCeti.Quiver.TotalPath.avoidArrowSubquiver`, `TauCeti.Quiver.TotalPath.avoidArrowTotalPathEquiv`: prime single-arrow divisibility, loop-power arrow containment, and arrow-avoiding wide subquiver equivalence.
- `TauCeti.Quiver.TotalPath.Overlaps`, `TauCeti.Quiver.TotalPath.HasCommonExtension`, `TauCeti.Quiver.TotalPath.IsOverlapWitness`, `TauCeti.Quiver.TotalPath.finite_setOf_isOverlapWitness`, `TauCeti.Quiver.TotalPath.TwoVertexQuiver`: overlap characterizations, finiteness, propagation, and nontrivial two-vertex witnesses.

**Literature-linked results**

- *theorem, close match* — Proves Levi's equidivisibility theorem on quiver paths, two-sided cancellation, subpath poset antisymmetry and reversal dualities, arrow-avoiding subquiver bijections, and overlap finiteness. (118 declarations; Bergman 1978; Fine & Wilf 1965; Kumjian, Pask, Raeburn & Renault 1997)

**Sources**: [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Bergman 1978](https://doi.org/10.1016/0001-8708(78)90010-5), *The diamond lemma for ring theory*; [Fine & Wilf 1965](https://doi.org/10.1090/s0002-9939-1965-0174934-9), *Uniqueness Theorems for Periodic Functions*; [Kumjian, Pask, Raeburn & Renault 1997](https://doi.org/10.1006/jfan.1996.3001), *Graphs, Groupoids, and Cuntz–Krieger Algebras*


### Adler–Goodwyn–Weiss Common Synchronizing Extensions

`PaperLib.Combinatorics.Quiver.SynchronizingExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/SynchronizingExtension.lean) · 6 public theorems · 18 definitions · 985 lines

This module formalizes the constant-outdegree Adler–Goodwyn–Weiss common synchronizing extension theorem over arbitrary universe-polymorphic finite quivers (`V : Type u`, `Quiver.{v} V`):

1. **Uniform path-length mixing** (`Quiver.exists_uniform_path_length_to`): in any strongly connected, aperiodic finite quiver `V`, for every target vertex `v₀ : V` there exists `N > 0` such that every vertex `v : V` admits a directed path to `v₀` of exact length `N`.
2. **Adler–Goodwyn–Weiss extension** (`Quiver.exists_common_synchronizing_extension`): any strongly connected, aperiodic finite quiver `V` of constant out-degree `k` admits a strongly connected finite quiver `K` (in the same vertex and arrow universes) such that both `V` and `SingleObj (Fin k)` are synchronizing right-resolving factors of `K`.
3. **Single-vertex factor reduction and examples** (`Quiver.equiv_singleObj_of_isRightResolvingFactor`, `Quiver.isSynchronizingFactor_singleObj_of_common_factor`, `Quiver.exists_common_synchronizing_extension_twoResetVertex`, `Quiver.exists_common_synchronizing_extension_singleObj_two`).

**Public declarations** (extracted from source; the module docstring lists none)

`exists_uniform_path_length_to`, `exists_common_synchronizing_extension`, `equiv_singleObj_of_isRightResolvingFactor`, `isSynchronizingFactor_singleObj_of_common_factor`, `exists_common_synchronizing_extension_twoResetVertex`, `exists_common_synchronizing_extension_singleObj_two`

**Literature-linked results**

- *theorem, exact match* — Proves uniform mixing path-length attainment and the Adler-Goodwyn-Weiss theorem constructing a common finite strongly connected synchronizing extension for aperiodic constant-outdegree quivers. (6 declarations; Adler, Goodwyn & Weiss 1977; Ashley, Marcus & Tuncel 1997)

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Adler, Goodwyn & Weiss 1977](https://doi.org/10.1007/bf02761605), *Equivalence of topological Markov shifts*; [Ashley, Marcus & Tuncel 1997](https://doi.org/10.1017/s0143385797069745), *The classification of one-sided Markov chains*


### Quiver Morphisms over Fixed Vertices, Quiver Tensor Products, Double Quivers, and Schurian Quivers

`PaperLib.Combinatorics.Quiver.Tensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/Tensor.lean) · 110 public theorems · 41 definitions · 1,063 lines

This module develops fixed-vertex quiver morphisms and equivalences, the monoidal tensor product of quivers over a shared vertex type, path-length identifications for tensor powers, total-arrow decompositions of double quivers, and Schurian and complete quivers:

1. **Morphisms over fixed vertices and weak-morphism bridges (`Quiver.FixedHom`, `Quiver.FixedEquiv`, `Prefunctor`)**: `Quiver.FixedHom`, `Quiver.FixedHom.id`, `Quiver.FixedHom.comp`, `Quiver.FixedHom.toPrefunctor`, `Quiver.FixedHom.equivPrefunctor`, `Quiver.FixedHom.equivTotalMap`, `Quiver.FixedEquiv`, `Quiver.FixedEquiv.refl`, `Quiver.FixedEquiv.symm`, `Quiver.FixedEquiv.trans`, `Prefunctor.equivTotalMap`, and `Prefunctor.ext_mapTotal`.
2. **Tensor product of quivers and path-length powers (`Quiver.TensorHom`, `Quiver.tensor`, `Quiver.tensorPow`, `Quiver.lengthQuiver`)**: `Quiver.TensorHom`, `Quiver.tensor`, `Quiver.FixedHom.tensorMap`, `Quiver.FixedEquiv.tensorCongr`, `Quiver.tensorAssoc`, `Quiver.idQuiver`, `Quiver.tensorIdLeft`, `Quiver.tensorIdRight`, `Quiver.pathOneEquivHom`, `Quiver.pathTwoEquivTensorHom`, `Quiver.lengthQuiver`, `Quiver.tensorPow`, and `Quiver.tensorPowEquivLengthQuiver`.
3. **Double quivers (`Quiver.Symmetrify`)**: `Quiver.symmetrifyTotalEquiv`, `Quiver.cardinal_total_symmetrify`, and `Quiver.Hom.toPos_ne_toNeg`.
4. **Schurian and complete quivers (`Quiver.IsSchurian`, `Quiver.IsCompleteOfDegree`, `Quiver.IsCompleteOne`)**: equivalence `Quiver.isCompleteOne_iff_isCompleteOfDegree_one`, `CategoryTheory.Codiscrete` instances, tensor-product degree multiplication `Quiver.isCompleteOfDegree_tensor`, and nontrivial two-vertex separating witnesses on `CategoryTheory.Codiscrete Bool` and `Quiver.StepTwoQuiver`.

**Main declarations**

- `Quiver.FixedHom`, `Quiver.FixedHom.apply`, `Quiver.FixedHom.id`, `Quiver.FixedHom.comp`, `Quiver.FixedHom.toPrefunctor`, `Quiver.FixedHom.toPrefunctor_injective`, `Quiver.FixedHom.equivPrefunctor`, `Quiver.FixedHom.equivTotalMap`, `Quiver.FixedEquiv`, `Quiver.FixedEquiv.refl`, `Quiver.FixedEquiv.symm`, `Quiver.FixedEquiv.trans`, `Quiver.FixedEquiv.homEquiv`, `Prefunctor.equivTotalMap`, `Prefunctor.ext_mapTotal`, `Prefunctor.ext_mapTotal_iff`.
- `Quiver.TensorHom`, `Quiver.tensor`, `Quiver.FixedHom.tensorMap`, `Quiver.FixedEquiv.tensorCongr`, `Quiver.tensorAssoc`, `Quiver.idQuiver`, `Quiver.tensorIdLeft`, `Quiver.tensorIdRight`, `Quiver.uliftQuiver`, `Quiver.uliftQuiverEquiv`, `Quiver.pathOneEquivHom`, `Quiver.pathTwoEquivTensorHom`, `Quiver.lengthQuiver`, `Quiver.tensorLengthQuiverEquiv`, `Quiver.tensorPow`, `Quiver.tensorPowEquivLengthQuiver`.
- `Quiver.symmetrifyTotalEquiv`, `Quiver.cardinal_total_symmetrify`, `Quiver.Hom.toPos_ne_toNeg`, `Quiver.Hom.toPos_ne_toNeg'`.
- `Quiver.IsSchurian`, `Quiver.IsSchurian.hom_eq`, `Quiver.IsCompleteOfDegree`, `Quiver.IsCompleteOne`, `Quiver.IsCompleteOne.toIsSchurian`, `Quiver.isCompleteOne_iff_isCompleteOfDegree_one`, `Quiver.isCompleteOne_codiscrete`, `Quiver.isCompleteOfDegree_tensor`, `Quiver.isCompleteOfDegree_tensor_of_isCompleteOne`, `Quiver.StepTwoQuiver`.

**Literature-linked results**

- *theorem, close match* — Proves monoidal associativity and unit equivalences for quiver tensor products, identifications of tensor powers with fixed-length path quivers, double-quiver arrow decompositions, and Schurian completeness laws. (110 declarations; Bongartz & Gabriel 1982; Cibils & Rosso 2002)

**Sources**: [Assem, Skowronski & Simson 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Bongartz & Gabriel 1982](https://doi.org/10.1007/bf01396624), *Covering spaces in representation-theory*; [Cibils & Rosso 2002](https://doi.org/10.1016/s0021-8693(02)00080-7), *Hopf quivers*


### Transfer-Matrix Method, Layered Walks, and Multigraph Adjacency Powers

`PaperLib.Combinatorics.Quiver.TransferMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/TransferMatrix.lean) · 62 public theorems · 16 definitions · 1,298 lines

This module develops the transfer-matrix method for weighted directed paths in quivers, heterogeneous layered step transfer matrices, and adjacency matrix powers on Mathlib's multigraph carrier `Graph α β` via `TauCeti`'s `Graph.Walk`, `Graph.BidirectedHom`, and `Graph.Walk.bidirectedEquiv`.

**Main declarations**

- **Weighted quiver transfer matrices and path enumeration (`PaperLib.Quiver`)**: `PaperLib.Quiver.Path.weight_const`, `PaperLib.Quiver.transferMatrix`, `PaperLib.Quiver.transferMatrix_def`, `PaperLib.Quiver.transferMatrix_apply`, `PaperLib.Quiver.transferMatrix_zero`, `PaperLib.Quiver.transferMatrix_add`, `PaperLib.Quiver.transferMatrix_smul`, `PaperLib.Quiver.map_transferMatrix`, `PaperLib.Quiver.transferMatrix_mulVec_apply`, `PaperLib.Quiver.finsetPathLength`, `PaperLib.Quiver.finsetPathLength_zero`, `PaperLib.Quiver.finsetPathLength_zero_self`, `PaperLib.Quiver.finsetPathLength_zero_of_ne`, `PaperLib.Quiver.finsetPathLength_succ`, `PaperLib.Quiver.coe_finsetPathLength_eq`, `PaperLib.Quiver.mem_finsetPathLength_iff`, `PaperLib.Quiver.sum_finsetPathLength_succ`, `PaperLib.Quiver.WalkMatrix.instFintypeSubtypePathLength`, `PaperLib.Quiver.sum_subtype_pathLength_eq`, `PaperLib.Quiver.card_subtype_pathLength_eq`, `PaperLib.Quiver.card_subtype_pathLength_succ`, `PaperLib.Quiver.transferMatrix_pow_apply`, `PaperLib.Quiver.trace_transferMatrix_pow`, `PaperLib.Quiver.transferMatrix_const_one_pow_apply`, `PaperLib.Quiver.trace_transferMatrix_const_one_pow`.
- **Heterogeneous and layered step transfer matrices (`PaperLib.Quiver`)**: `PaperLib.Quiver.stepTransferMatrix`, `PaperLib.Quiver.stepTransferMatrix_def`, `PaperLib.Quiver.stepTransferMatrix_apply`, `PaperLib.Quiver.transferMatrix_eq_stepTransferMatrix`, `PaperLib.Quiver.TwoStepHom`, `PaperLib.Quiver.ThreeStepHom`, `PaperLib.Quiver.stepTransferMatrix_mul_eq_stepTransferMatrix`, `PaperLib.Quiver.stepTransferMatrix_mul_apply`, `PaperLib.Quiver.stepTransferMatrix_mul_apply_sum`, `PaperLib.Quiver.trace_stepTransferMatrix_mul`, `PaperLib.Quiver.stepTransferMatrix_mul_mul_eq_stepTransferMatrix`, `PaperLib.Quiver.stepTransferMatrix_mul_mul_apply`, `PaperLib.Quiver.trace_stepTransferMatrix_mul_mul`, `PaperLib.Quiver.fintypeSubtypeArrowWalkLength`, `PaperLib.Quiver.stepTransferMatrix_mul_pow_apply`, `PaperLib.Quiver.trace_stepTransferMatrix_mul_pow`, `PaperLib.Quiver.trace_stepTransferMatrix_mul_sq`, `PaperLib.Quiver.stepTransferMatrix_mul_mul_pow_apply`, `PaperLib.Quiver.trace_stepTransferMatrix_mul_mul_pow`, `PaperLib.Quiver.trace_stepTransferMatrix_mul_mul_sq`, `PaperLib.Quiver.LayeredWalk`, `PaperLib.Quiver.LayeredWalk.weight`, `PaperLib.Quiver.layeredWalkZeroEquiv`, `PaperLib.Quiver.layeredWalkSuccEquiv`, `PaperLib.Quiver.instFintypeLayeredWalk`, `PaperLib.Quiver.layerTransferProd`, `PaperLib.Quiver.layerTransferProd_apply`, `PaperLib.Quiver.trace_layerTransferProd_submatrix`, `PaperLib.Quiver.trace_layerTransferProd_of_eq`, `PaperLib.Quiver.layerTransferProd_two`, `PaperLib.Quiver.layerTransferProd_three`.
- **Multigraph adjacency matrices and walk counting (`PaperLib.Graph`)**: `PaperLib.Graph.adjMatrix`, `PaperLib.Graph.adjMatrix_def`, `PaperLib.Graph.adjMatrix_apply`, `PaperLib.Graph.transpose_adjMatrix`, `PaperLib.Graph.isSymm_adjMatrix`, `PaperLib.Graph.adjMatrix_eq_transferMatrix`, `PaperLib.Graph.Simple.adjMatrix_eq_toSimpleGraph_adjMatrix`, `PaperLib.Graph.walkLengthEquivBidirected`, `PaperLib.Graph.WalkMatrix.instFintypeSubtypeWalkLength`, `PaperLib.Graph.card_subtype_walkLength_eq_bidirected`, `PaperLib.Graph.adjMatrix_pow_apply_eq_card_walk`, `PaperLib.Graph.trace_adjMatrix_pow_eq_card_closedWalk`, `PaperLib.Graph.trace_adjMatrix_pow_eq_card_sigma_closedWalk`.

**Literature-linked results**

- *theorem, close match* — Proves transfer-matrix power-trace identities equating walk weights and counts to matrix products and adjacency powers. (62 declarations; Brualdi & Ryser 1991; Biggs 1974; Ponstein 1966; Flajolet & Sedgewick 2009)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Godsil & Royle 2001](https://doi.org/10.1007/978-1-4613-0163-9), *Algebraic Graph Theory*; [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*; [Ponstein 1966](https://doi.org/10.1137/0114051), *Self-Avoiding Paths and the Adjacency Matrix of a Graph*; [Biggs 1974](https://doi.org/10.1017/cbo9780511608704), *Algebraic Graph Theory*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*


### Unicursal Paths, Flow Balance, Swan's Parity Theorem, and Disconnecting Arrows

`PaperLib.Combinatorics.Quiver.Unicursal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Quiver/Unicursal.lean) · 52 public theorems · 19 definitions · 1,114 lines

This module develops unicursal paths (Eulerian tours) in arbitrary quivers `V`, vertex flow balance, Swan's parity theorem via Amitsur--Levitzki, and disconnecting-arrow component splittings:

1. **Unicursal paths and permutation signs**: `Quiver.Path.IsUnicursal` characterizes paths whose arrow sequence `Quiver.Path.toTotalList` is duplicate-free and exhaustive on `Quiver.Total V`. Existence of a unicursal path forces `Finite (Quiver.Total V)` and `p.length = Nat.card (Quiver.Total V)`, making `Quiver.UnicursalPath V i j` unconditionally finite (`Quiver.instFiniteUnicursalPath`). Relative to `e : Quiver.Total V ≃ Fin m`, `Quiver.Path.unicursalPerm` and `Quiver.Path.unicursalSign` transform equivariantly under renumbering.
2. **Vertex flow balance and Swan's Proposition 1**: `Quiver.flow V v` is the integer difference `outDegree V v - inDegree V v`. Any unicursal path `p : Path i j` balances all interior vertices to `0`, balances `i` to `0` when `i = j`, and assigns flows `1, -1` to `i, j` when `i ≠ j` (`Quiver.Path.IsUnicursal.flow_eq`). Underlying-graph preconnectedness holds iff `HasNoIsolatedVertex V ∨ Subsingleton V`; under `HasNoIsolatedVertex V`, every pair of vertices admits a directed path in at least one direction, upgrading to `Quiver.IsStronglyConnected V` when all flows vanish. `Quiver.IsolatedVertexUnicursalCounterexample` witnesses the necessity of ruling out isolated vertices.
3. **Swan's parity theorem**: for finite `G` with `2 * Nat.card G ≤ Nat.card (Quiver.Total G)`, evaluating `S_m = 0` on integer matrix units proves `Quiver.finsum_unicursalSign_eq_zero`, `Quiver.sum_unicursalSign_eq_zero`, and `Quiver.card_unicursalPath_sign_eq`, with positive witness `Quiver.SwanDoubleTwoCycle` and sharpness counterexample `Quiver.SwanTwoCycleCounterexample`.
4. **Disconnecting arrows and component splitting**: splitting a unicursal path at `α` as `γ₁.comp (α.hom.toPath.comp γ₂)` (`Quiver.Path.IsUnicursal.split_at_arrow`), when `α` lies on no positive-length oriented cycle, produces disjoint vertex supports equal to the weak components of `α.left` and `α.right` in `TauCeti.Quiver.TotalPath.avoidArrowSubquiver α`, proving `Quiver.Path.IsUnicursal.not_preconnected_avoidArrowSubquiver` and path-independence of the component arrow sets.

**Main declarations**

- `Quiver.Path.IsUnicursal`, `Quiver.UnicursalPath`, `Quiver.instFiniteUnicursalPath`, `Quiver.Path.IsUnicursal.length_eq_natCard`, `Quiver.Path.unicursalPerm`, `Quiver.Path.unicursalSign`, `Quiver.Path.unicursalSign_comp_equiv`.
- `Quiver.flow`, `Quiver.Path.IsUnicursal.flow_eq`, `Quiver.Path.IsUnicursal.preconnected_underlyingGraph`, `Quiver.Path.IsUnicursal.preconnected_underlyingGraph_iff`, `Quiver.Path.IsUnicursal.connected_underlyingGraph`, `Quiver.path_connected_of_exists_isUnicursal`, `Quiver.isStronglyConnected_of_exists_isUnicursal_of_flow_eq_zero`, `Quiver.IsolatedVertexUnicursalCounterexample`.
- `Quiver.finsum_unicursalSign_eq_zero`, `Quiver.sum_unicursalSign_eq_zero`, `Quiver.card_unicursalPath_sign_eq`, `Quiver.SwanDoubleTwoCycle`, `Quiver.SwanTwoCycleCounterexample`.
- `Quiver.Path.IsUnicursal.split_at_arrow`, `Quiver.Path.IsUnicursal.disjoint_vertices_of_split`, `Quiver.Path.IsUnicursal.mem_vertices_left_iff_reachable`, `Quiver.Path.IsUnicursal.mem_vertices_right_iff_reachable`, `Quiver.Path.IsUnicursal.mem_toTotalList_left_iff_reachable`, `Quiver.Path.IsUnicursal.mem_toTotalList_right_iff_reachable`, `Quiver.Path.IsUnicursal.mem_toTotalList_left_iff_of_isUnicursal`, `Quiver.Path.IsUnicursal.not_reachable_avoidArrowSubquiver`, `Quiver.Path.IsUnicursal.not_preconnected_avoidArrowSubquiver`.

**Literature-linked results**

- *theorem, exact match* — Proves vertex flow-balance and connectivity laws for unicursal paths, Swan's parity theorem via the Amitsur-Levitzki identity, and component splitting across cycle-free disconnecting arrows. (52 declarations; Swan 1963; Amitsur & Levitzki 1950)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Assem, Skowronski & Simson 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Swan 1963](https://doi.org/10.1090/s0002-9939-1963-0149468-6), *An application of graph theory to algebra*; [Amitsur & Levitzki 1950](https://doi.org/10.1090/s0002-9939-1950-0036751-9), *Minimal Identities for Algebras*


