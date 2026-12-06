# Sets

Area `PaperLib.Topology.Sets` of DeepMind's PaperLib: 31 modules, 1,480 public theorems, 171 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlexandroffConvexity` | 33 | Alexandroff Upper-Set Topology, Specialization Order, and Order-Convex Local Closedness |
| `CantorBendixson` | 35 | Finite-Order Cantor–Bendixson Derived Sets and Rank |
| `CantorBendixson/CompactCountable` | 6 | Cantor--Bendixson Rank of Countable Compact Spaces |
| `CantorBendixson/Rank` | 45 | Cantor-Bendixson Derivatives, Rank, and Scattered Compacta |
| `CechClosure` | 47 | Čech Closure Operators and Kuratowski's Closure-Topology Correspondence |
| `Constructible` | 57 | Differences of Closed Sets and Topologically Constructible Subsets |
| `CountableUnionTopology` | 34 | Countable-Union Topologies and Continuity |
| `CoverClosure` | 53 | Finite-Cover and Countable-Cover Intermediate Closure Operators |
| `DifferenceHierarchy` | 67 | Topological Difference Hierarchy |
| `FiberwisePowerspace` | 35 | Fiberwise Lower Powerspaces and Quasi-Polish Permanence |
| `IdealTopology` | 7 | Admissibility and Idempotence of Ideal-Generated Topologies |
| `IdealTopology/Compatibility` | 14 | Ideal Compatibility, Codense Ideals, and Regular-Open Invariance |
| `IdealTopology/LocalClosure` | 51 | Local Closure Functions and Associated Topologies |
| `IdealTopology/LocalFunction` | 44 | Ideals of Subsets, Local Functions, and Ideal Topologies |
| `IdealTopology/OmegaOpen` | 53 | Omega-Open and Theta-Omega-Open Sets |
| `IdealTopology/ThetaOpen` | 44 | Theta-Open Sets, Theta-Closure, Theta-Interior, and Janković's Theorem |
| `IndexStratification` | 108 | Index-Ordered Topological Stratifications and Codimension Filtrations |
| `KuratowskiInterior` | 48 | Kuratowski Interior Operators and the Interior-Topology Correspondence |
| `LaxColimitForest` | 28 | Lax Colimit Forests, Upward-Cone Bases, and Sierpiński Evaluation Embeddings |
| `LocallyClosedPartition` | 29 | Locally Closed Partitions and Constructibility Characterizations |
| `LowerPowerspace` | 98 | Lower Powerspaces, Quasi-Polish Spaces, and Posite Cover Presentations |
| `ProductCovering` | 79 | Rectangular Subsets and Product Open Coverings |
| `RegularClosed` | 56 | Regular Closed Subsets and Their Complete Boolean Algebra |
| `SolidSets/Components` | 30 | Complementary Components, Neighborhoods, and Interpolations |
| `SolidSets/Decomp` | 19 | Component Decompositions of Solid and Semisolid Sets |
| `SolidSets/Defs` | 98 | Solid Sets, Semisolid Sets, Solid Hulls, and Complementary Components |
| `SolidSets/Hull` | 27 | Solid Sets, Solid Hulls, Open Subspaces, and One-Point Compactifications |
| `SpecializationClosure/Defs` | 104 | Specialization Closure, Generization Closure, and Point Loci |
| `SpecializationClosure/Noetherian` | 12 | Specialization-Maximal Points and Directed Covers in Noetherian Spaces |
| `SpecializationClosure/Thomason` | 41 | Thomason Subsets of Topological Spaces |
| `Stratification` | 78 | Locally Finite Stratifications and Constructible Unions of Strata |

### Alexandroff Upper-Set Topology, Specialization Order, and Order-Convex Local Closedness

`PaperLib.Topology.Sets.AlexandroffConvexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sets/AlexandroffConvexity.lean) · 33 public theorems · 1 definitions · 356 lines

This module develops Engelking's mouth characterization of locally closed subsets, topological operators and $T_0$ specialization order duality for Mathlib's Alexandroff upper-set topology (`Topology.upperSet` and `specializationOrder`), and the equivalence between local closedness and order-convexity (`Set.OrdConnected`) in `Topology.upperSet` under standard Lean axioms:

1. **Mouth of a subset**: `TopologicalSpace.mouth` ($\overline{A} \setminus A$), its complement relation `(mouth A)ᶜ = coborder A`, and closure/frontier decompositions.
2. **Engelking's characterizations of locally closed subsets**: equivalence of `IsLocallyClosed A` with closedness of `mouth A` (`TopologicalSpace.isLocallyClosed_iff_isClosed_mouth`), obtained from `Topology.isClosedDiff_iff_isLocallyClosed` and `Topology.isClosedDiff_iff_isClosed_closure_sdiff` in `PaperLib.Topology.Sets.Constructible`, representation as an intersection of an open set and a closed set (`TopologicalSpace.isLocallyClosed_iff_exists_inter_isOpen_isClosed`), and closure under set differences and finite intersections (`TopologicalSpace.IsLocallyClosed.sdiff_isClosed`, `TopologicalSpace.IsLocallyClosed.sdiff_isOpen`, `TopologicalSpace.IsLocallyClosed.sInter`, `TopologicalSpace.IsLocallyClosed.biInter`).
3. **Alexandroff upper-set topology and specialization order**: $T_0$ separation (`TopologicalSpace.t0Space_upperSet`) and explicit closure, interior, frontier, and mouth formulas (`TopologicalSpace.closure_upperSet`, `TopologicalSpace.interior_upperSet`, `TopologicalSpace.frontier_upperSet`, `TopologicalSpace.mouth_upperSet`) for `Topology.upperSet`, closure characterization of `specializationOrder` (`TopologicalSpace.specializationOrder_le_iff`), and mutual inverse correspondence on Alexandrov-discrete and finite $T_0$ spaces (`TopologicalSpace.specializationOrder_upperSet`, `TopologicalSpace.upperSet_specializationOrder_of_alexandrovDiscrete`, `TopologicalSpace.upperSet_specializationOrder`).
4. **Alexandroff local closedness and order-convexity**: equivalence between local closedness in `Topology.upperSet P` and `Set.OrdConnected` (`TopologicalSpace.isLocallyClosed_upperSet_iff_ordConnected`), the height-$\le 1$ corollary (`TopologicalSpace.isLocallyClosed_upperSet_of_height_le_one`), and finite chain witnesses on `Fin 2` and `Fin 3`.

**Main declarations**

- `TopologicalSpace.mouth`, `TopologicalSpace.compl_mouth_eq_coborder`, `TopologicalSpace.isClosed_iff_mouth_eq_empty`: the mouth $\overline{A} \setminus A$ of a subset and its relation to `coborder`.
- `TopologicalSpace.isLocallyClosed_iff_isClosed_mouth`, `TopologicalSpace.isLocallyClosed_iff_exists_inter_isOpen_isClosed`, `TopologicalSpace.IsLocallyClosed.sInter`, `TopologicalSpace.IsLocallyClosed.biInter`: Engelking's mouth characterization and finite intersection stability of locally closed sets.
- `TopologicalSpace.t0Space_upperSet`, `TopologicalSpace.closure_upperSet`, `TopologicalSpace.interior_upperSet`, `TopologicalSpace.frontier_upperSet`, `TopologicalSpace.mouth_upperSet`: $T_0$ separation and topological operators for `Topology.upperSet`.
- `TopologicalSpace.specializationOrder_le_iff`, `TopologicalSpace.specializationOrder_upperSet`, `TopologicalSpace.upperSet_specializationOrder_of_alexandrovDiscrete`, `TopologicalSpace.upperSet_specializationOrder`: specialization order characterization and Alexandroff–Birkhoff duality on Alexandrov-discrete and finite $T_0$ spaces.
- `TopologicalSpace.isLocallyClosed_upperSet_iff_ordConnected`, `TopologicalSpace.isLocallyClosed_upperSet_of_height_le_one`: equivalence between Alexandroff local closedness and order-convexity, and the height-$\le 1$ corollary.

**Literature-linked results**

- *theorem, exact match* — Engelking's characterization of locally closed sets via closedness of cl(A) \ A, Alexandroff duality with the specialization preorder, and equivalence of local closedness with order-convexity in the upper-set topology. (3 declarations; Engelking 1989; Goubault-Larrecq 2013)

**Sources**: Engelking 1989, *General Topology*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*


### Finite-Order Cantor–Bendixson Derived Sets and Rank

`PaperLib.Topology.Sets.CantorBendixson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sets/CantorBendixson.lean) · 35 public theorems · 6 definitions · 1,044 lines

Flags: 1 formalization caveat

This module develops the finite-order Cantor–Bendixson rank $r(A) = \inf \{n \in \mathbb{N} \mid A^{(n)} \text{ is finite}\} \in \mathbb{N} \cup \{\infty\}$ of a subset $A \subseteq X$ of a topological space $X$ under standard Lean axioms, together with its monotonicity, finite-union, closure-invariance, recursive, homeomorphism-invariance, and closed-set `CantorBendixson.iteratedDerivedSet` bridge properties, as well as explicit closed realizations of every finite rank $n \in \mathbb{N}$ and of rank $\top$ in `unitInterval` ($[0, 1]$).

**Main declarations**

- `TopologicalSpace.cantorBendixsonRank`, `TopologicalSpace.cantorBendixsonRank_def`: finite Cantor–Bendixson rank in `ℕ∞`.
- `TopologicalSpace.derivedSet_iterate_mono`, `TopologicalSpace.derivedSet_iterate_union`, `TopologicalSpace.derivedSet_iterate_finite_of_finite`, `TopologicalSpace.derivedSet_iterate_succ_closure`, `TopologicalSpace.derivedSet_iterate_image_homeomorph`, `TopologicalSpace.derivedSet_iterate_eq_iteratedDerivedSet`: iterated derived-set calculus and agreement with `CantorBendixson.iteratedDerivedSet` on closed sets.
- `TopologicalSpace.cantorBendixsonRank_le_iff`, `TopologicalSpace.cantorBendixsonRank_eq_zero_iff`, `TopologicalSpace.cantorBendixsonRank_eq_succ_derivedSet`, `TopologicalSpace.cantorBendixsonRank_mono`, `TopologicalSpace.cantorBendixsonRank_union`, `TopologicalSpace.cantorBendixsonRank_closure`, `TopologicalSpace.cantorBendixsonRank_image_homeomorph`, `TopologicalSpace.cantorBendixsonRank_preimage_homeomorph`: rank calculus in $T_1$ spaces.
- `TopologicalSpace.unitSeqZeroSet`, `TopologicalSpace.unitSeqZeroSet_def`, `TopologicalSpace.cantorBendixsonRank_unitSeqZeroSet`, `TopologicalSpace.cbRankUnitSet`, `TopologicalSpace.cbRankUnitSet_zero`, `TopologicalSpace.cbRankUnitSet_succ`, `TopologicalSpace.isClosed_cbRankUnitSet`, `TopologicalSpace.derivedSet_iterate_cbRankUnitSet`, `TopologicalSpace.cantorBendixsonRank_cbRankUnitSet`, `TopologicalSpace.derivedSet_iterate_univ_unitInterval`, `TopologicalSpace.cantorBendixsonRank_univ_unitInterval`: explicit rank-$0$, rank-$1$, rank-$n$, and rank-$\top$ witnesses in `unitInterval`.

**Literature-linked results**

- *theorem, close match* — Finite-union additivity and recursive step r(A) = r(A') + 1 for finite Cantor-Bendixson rank, together with exact closed realizations of every finite rank n and rank ⊤ on [0, 1]. (5 declarations; Kechris 1995; Engelking 1989)

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; Engelking 1989, *General Topology*; [Mauldin 1978](https://doi.org/10.2140/pjm.1978.74.167), *The boundedness of the Cantor-Bendixson order of some analytic sets*


### Cantor--Bendixson Rank of Countable Compact Spaces

`PaperLib.Topology.Sets.CantorBendixson.CompactCountable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sets/CantorBendixson/CompactCountable.lean) · 6 public theorems · 0 definitions · 153 lines

Every nonempty countable compact Hausdorff subset of a second-countable topological space, and more generally every nonempty countable compact metrizable space, has a successor ordinal Cantor--Bendixson rank `β + 1`, proved under standard Lean axioms.

**Main results**

- `PaperLib.CantorBendixson.perfectKernel_eq_empty_of_isCompact_countable`: a countable compact subset of a second-countable Hausdorff space has empty perfect kernel.
- `PaperLib.CantorBendixson.cbRank_exists_succ_of_isCompact_countable`: every nonempty countable compact subset of a second-countable Hausdorff space has Cantor--Bendixson rank `β + 1`.
- `PaperLib.CantorBendixson.cbRank_univ_exists_succ_of_countable_compact`: every nonempty countable compact metrizable space has ambient Cantor--Bendixson rank `β + 1`.
- `PaperLib.CantorBendixson.cbRank_univ_empty`, `PaperLib.CantorBendixson.cbRank_univ_unit`, `PaperLib.CantorBendixson.cbRank_univ_harmonic`: ambient Cantor--Bendixson ranks of `Empty`, `Unit`, and the harmonic compactum, accompanied by unnamed sharpness and positive `example`s for the nonemptiness and countability hypotheses.

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; Engelking 1989, *General Topology*; [Mauldin 1978](https://doi.org/10.2140/pjm.1978.74.167), *The boundedness of the Cantor-Bendixson order of some analytic sets*


### Cantor-Bendixson Derivatives, Rank, and Scattered Compacta

`PaperLib.Topology.Sets.CantorBendixson.Rank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sets/CantorBendixson/Rank.lean) · 45 public theorems · 3 definitions · 757 lines

Flags: 1 formalization caveat

This file develops reusable Cantor-Bendixson derivative and rank theory on top of `Mathlib.Topology.CantorBendixson`, `Mathlib.Topology.DerivedSet`, `Mathlib.Topology.Perfect`, and `Mathlib.Topology.MetricSpace.Perfect`, proved under standard Lean axioms.

**Main declarations**

- ### Isolated points and functoriality of Cantor-Bendixson derivatives
- `PaperLib.CantorBendixson.mem_relDerivedSet_iff_not_isOpen_singleton`: a point of `s` lies in `relDerivedSet s` if and only if it is not isolated in the subspace `s`.
- `PaperLib.CantorBendixson.isOpen_singleton_subspace_iff`: characterization of isolated points of `s` via ambient open neighborhoods.
- `PaperLib.CantorBendixson.relDerivedSet_eq_sdiff_isolated`: `relDerivedSet s` is `s` minus its isolated points.
- `PaperLib.CantorBendixson.isClosed_preimage_relDerivedSet`: `relDerivedSet s` is closed in the subspace `s`.
- `PaperLib.CantorBendixson.isOpen_singleton_subspace_of_subset`: isolated points of a superset remain isolated in any subset containing them.
- `PaperLib.Topology.IsEmbedding.image_relDerivedSet`, `PaperLib.Topology.IsEmbedding.image_iteratedDerivedSet`, `PaperLib.Topology.IsEmbedding.image_perfectKernel`: topological embeddings commute with relative derived sets, transfinite Cantor-Bendixson derivatives, and perfect kernels.
- `PaperLib.Topology.IsOpenEmbedding.preimage_relDerivedSet`, `PaperLib.Topology.IsOpenEmbedding.preimage_iteratedDerivedSet`, `PaperLib.Topology.IsOpenEmbedding.preimage_perfectKernel`: open embeddings commute with preimages of relative derived sets, transfinite derivatives, and perfect kernels.
- `PaperLib.CantorBendixson.image_val_relDerivedSet_univ`, `PaperLib.CantorBendixson.image_val_iteratedDerivedSet_univ`, `PaperLib.CantorBendixson.image_val_perfectKernel_univ`: subspace specializations of embedding invariance.
- `PaperLib.Homeomorph.image_relDerivedSet`, `PaperLib.Homeomorph.relDerivedSetHomeomorph`, `PaperLib.Homeomorph.relDerivedSetSubspaceHomeomorph`, `PaperLib.Homeomorph.image_iteratedDerivedSet`, `PaperLib.Homeomorph.image_perfectKernel`: homeomorphism invariance and induced homeomorphisms on derived subspaces.
- ### Cantor-Bendixson rank
- `PaperLib.CantorBendixson.cbRank`: the Cantor-Bendixson rank `sInf {a | sᵈ[a + 1] = sᵈ[a]}` of a subset `s` of a topological space.
- `PaperLib.CantorBendixson.cbRank_def`, `PaperLib.CantorBendixson.iteratedDerivedSet_cbRank_succ`, `PaperLib.CantorBendixson.cbRank_le_iff`, `PaperLib.CantorBendixson.lt_cbRank_iff`, `PaperLib.CantorBendixson.cbRank_eq_iff`, `PaperLib.CantorBendixson.perfectKernel_eq_iteratedDerivedSet_cbRank`, `PaperLib.CantorBendixson.iteratedDerivedSet_eq_perfectKernel_of_le`, `PaperLib.CantorBendixson.iteratedDerivedSet_nonempty_of_lt_cbRank`, `PaperLib.CantorBendixson.cbRank_eq_zero_iff`, `PaperLib.CantorBendixson.cbRank_empty`, `PaperLib.CantorBendixson.cbRank_singleton`, `PaperLib.Topology.IsEmbedding.cbRank_image`, `PaperLib.CantorBendixson.cbRank_subtype_univ`, `PaperLib.Homeomorph.cbRank_image`, `PaperLib.CantorBendixson.cbRank_le_of_iteratedDerivedSet_empty`, `PaperLib.CantorBendixson.cbRank_eq_of_empty_of_forall_lt_nonempty`.
- ### Countability and compact scattered sets
- `PaperLib.CantorBendixson.countable_of_isClosed_of_perfectKernel_eq_empty`, `PaperLib.CantorBendixson.perfectKernel_eq_empty_of_isClosed_of_countable`, `PaperLib.CantorBendixson.countable_iff_perfectKernel_eq_empty`: a closed subset of a Polish space is countable if and only if its perfect kernel is empty.
- `PaperLib.CantorBendixson.not_isSuccLimit_cbRank_of_isCompact`, `PaperLib.CantorBendixson.cbRank_eq_zero_or_exists_succ_of_isCompact`: a compact closed subset with empty perfect kernel cannot have a limit ordinal Cantor-Bendixson rank.
- ### Domain-authentic witnesses
- `PaperLib.CantorBendixson.cbRank_univ_natBool`: the Cantor space `ℕ → Bool` has Cantor-Bendixson rank `0`.
- `PaperLib.CantorBendixson.cbRank_singleton_zero_real`: the singleton `{0} ⊆ ℝ` has Cantor-Bendixson rank `1`.
- `PaperLib.CantorBendixson.cbRank_harmonic_zero`: `{0} ∪ {1 / (n + 1) | n : ℕ} ⊆ ℝ` has Cantor-Bendixson rank `2`.

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; Engelking 1989, *General Topology*; [Mauldin 1978](https://doi.org/10.2140/pjm.1978.74.167), *The boundedness of the Cantor-Bendixson order of some analytic sets*


### Čech Closure Operators and Kuratowski's Closure-Topology Correspondence

`PaperLib.Topology.Sets.CechClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sets/CechClosure.lean) · 47 public theorems · 7 definitions · 483 lines

This module develops Čech (pretopological) closure operators and Kuratowski (idempotent) closure operators on the power set $\mathcal{P}(X)$ of an arbitrary type $X$, bridges idempotent closure operators to order-theoretic `ClosureOperator (Set X)` structures, constructs the induced topology of $\gamma$-closed sets, proves Kuratowski's order isomorphism between Kuratowski closure operators and topologies on $X$, establishes equivariant action and translation subadditivity for Čech and Kuratowski closure operators, and provides `[Nontrivial]` separation witnesses.

**Main declarations**

- `TopologicalSpace.IsCechClosureOp`, `TopologicalSpace.IsKuratowskiClosureOp`: Čech closure operators ($\gamma(\emptyset) = \emptyset$, $A \subseteq \gamma(A)$, $\gamma(A \cup B) = \gamma(A) \cup \gamma(B)$) and Kuratowski closure operators (idempotent Čech closure operators) on `Set X`, with monotonicity and finite-union preservation.
- `TopologicalSpace.IsCechClosureOp.toClosureOperator`, `TopologicalSpace.IsKuratowskiClosureOp.toClosureOperator`: bridges from idempotent Čech and Kuratowski closure operators to `ClosureOperator (Set X)`.
- `TopologicalSpace.cechClosureTopology`, `TopologicalSpace.subset_closure_cechClosureTopology`, `TopologicalSpace.closure_cechClosureTopology_eq`, `TopologicalSpace.cechClosureTopology_closure`: topology of $\gamma$-closed sets $\{s \subseteq X \mid \gamma(s) = s\}$ and Kuratowski's closure-topology recovery identities.
- `TopologicalSpace.kuratowskiClosureOrderIso`: order isomorphism between Kuratowski closure operators `{γ : Set X → Set X // IsKuratowskiClosureOp γ}` ordered pointwise by inclusion and `TopologicalSpace X` ordered by refinement (`t₁ ≤ t₂` when `t₁` is finer than `t₂`).
- `TopologicalSpace.IsCechClosureOp.smul_subset_of_comm`, `TopologicalSpace.IsCechClosureOp.vadd_subset_of_comm`, `TopologicalSpace.IsCechClosureOp.smul_subset_comp_of_comm`, `TopologicalSpace.IsCechClosureOp.vadd_subset_comp_of_comm`, `TopologicalSpace.IsCechClosureOp.mul_subset_comp_of_comm`, `TopologicalSpace.IsCechClosureOp.add_subset_comp_of_comm`, `TopologicalSpace.IsCechClosureOp.mul_subset_of_comm`, `TopologicalSpace.IsCechClosureOp.add_subset_of_comm`: pointwise action and translation subadditivity for Čech and idempotent closure operators.
- `TopologicalSpace.exists_nontrivial_isKuratowskiClosureOp`, `TopologicalSpace.exists_nontrivial_isCechClosureOp_and_not_isKuratowskiClosureOp`, `TopologicalSpace.exists_nontrivial_not_isCechClosureOp`, `TopologicalSpace.exists_nontrivial_not_isKuratowskiClosureOp`: non-degenerate witnesses on `ℝ` and `ℤ` separating Kuratowski closure operators, Čech closure operators, and arbitrary set maps.

**Literature-linked results**

- *theorem, exact match* — Mutual inversion between Kuratowski closure operators and topologies on X, together with non-idempotent Čech closure witnesses. (3 declarations; Engelking 1989)

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*


### Differences of Closed Sets and Topologically Constructible Subsets

`PaperLib.Topology.Sets.Constructible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sets/Constructible.lean) · 57 public theorems · 3 definitions · 502 lines

This module develops differences of closed sets (`Topology.IsClosedDiff`) and the Boolean subalgebra of topologically constructible subsets (`Topology.constructibleSubalgebra`, `Topology.IsTopConstructible`) generated by the open subsets of an arbitrary topological space, complementing `Mathlib.Topology.LocallyClosed`, `Mathlib.Topology.Constructible`, `TauCeti.Topology.LocallyClosed`, and `TauCeti.Topology.Constructible.Basic`:

1. **Differences of closed sets**: equivalence of `Topology.IsClosedDiff` with `IsLocallyClosed` and with closedness of $\overline{S} \setminus S$, stability under finite intersections, continuous preimages, and homeomorphisms, and Euclidean witnesses $[0, 1) \subset \mathbb{R}$ versus $\{(x, y) \in \mathbb{R}^2 \mid x > 0\} \cup \{(0, 0)\}$.
2. **Topologically constructible subsets**: generation of `Topology.constructibleSubalgebra` by open or locally closed sets, closure under Boolean operations, continuous preimages, and homeomorphisms, and agreement with retrocompact constructibility (`Topology.IsConstructible`) whenever open subsets are retrocompact (in particular on `NoetherianSpace`).
3. **Unconditional frontier and interior regularity**: nowhere-density of `frontier S` and density of `interior S` for dense topologically constructible sets on arbitrary topological spaces without retrocompactness or separation hypotheses, the dense-codense obstruction, and real witnesses $[0, 1) \subset \mathbb{R}$ versus $\mathbb{Q} \subset \mathbb{R}$.

**Main declarations**

- `Topology.IsClosedDiff`, `Topology.isClosedDiff_iff_isLocallyClosed`, `Topology.isClosedDiff_iff_isClosed_closure_sdiff`, `IsLocallyClosed.isClosed_closure_sdiff`: differences of closed sets and characterizations via `IsLocallyClosed` and $\overline{S} \setminus S$.
- `Topology.constructibleSubalgebra`, `Topology.IsTopConstructible`, `IsLocallyClosed.isTopConstructible`, `Topology.IsClosedDiff.isTopConstructible`, `Topology.constructibleSubalgebra_eq_closure_isLocallyClosed`: Boolean subalgebra of topologically constructible subsets generated by open or locally closed sets.
- `Topology.IsTopConstructible.preimage`, `Homeomorph.preimage_mem_constructibleSubalgebra_iff`, `Homeomorph.image_mem_constructibleSubalgebra_iff`, `Homeomorph.isTopConstructible_preimage_iff`, `Homeomorph.isTopConstructible_image_iff`: continuous pullback and homeomorphism invariance.
- `Topology.IsConstructible.isTopConstructible`, `Topology.constructibleSubalgebra_eq_closure_isRetrocompact_of_forall_isOpen`, `Topology.constructibleSubalgebra_eq_closure_isRetrocompact`, `Topology.isTopConstructible_iff_isConstructible_of_forall_isOpen_isRetrocompact`, `Topology.isTopConstructible_iff_isConstructible`: retrocompact and `NoetherianSpace` bridges.
- `Topology.IsTopConstructible.isNowhereDense_frontier`, `Topology.IsTopConstructible.dense_interior`, `Topology.not_isTopConstructible_of_dense_of_dense_compl`, `Topology.isTopConstructible_Ico_zero_one`, `Topology.not_isTopConstructible_range_ratCast`: frontier and interior regularity and real witnesses.

**Literature-linked results**

- *theorem, exact match* — Equivalence of closed differences and locally closed sets, agreement with retrocompact constructibility on Noetherian spaces, nowhere-dense frontier property of constructible sets, and non-constructibility of ℚ in ℝ. (5 declarations; Bourbaki 1966; Engelking 1989)

**Sources**: [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; Engelking 1989, *General Topology*


### Countable-Union Topologies and Continuity

`PaperLib.Topology.Sets.CountableUnionTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sets/CountableUnionTopology.lean) · 34 public theorems · 9 definitions · 590 lines

A *countable-union topology* (also known as a $\sigma$-topology) on a type $X$ is a collection of open subsets of $X$ containing $X$ (and $\emptyset$), closed under finite intersections, and closed under countable unions. Every standard topology induces a countable-union topology by forgetting uncountable unions, and every family $\mathcal{B}$ of subsets of $X$ generates a coarsest countable-union topology containing $\mathcal{B}$. All results in this module are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.CountableUnionTopology`: structure bundling a collection `carrier : Set (Set X)` of open sets closed under `Set.univ`, binary intersections, and countable unions, together with `PaperLib.CountableUnionTopology.IsOpen`, `isOpen_univ`, `isOpen_inter`, and `isOpen_sUnion`.
- `PaperLib.CountableUnionTopology.instCompleteLattice`: complete lattice structure on `PaperLib.CountableUnionTopology X` ordered by refinement (`τ₁ ≤ τ₂` when every `τ₂`-open set is `τ₁`-open, matching Mathlib's `TopologicalSpace` order).
- `PaperLib.CountableUnionTopology.generateFrom`: the coarsest countable-union topology containing a given family of subsets.
- `PaperLib.IsCountableUnionBasis`, `PaperLib.CountableUnionTopology.ofInterClosedBasis`: bases for countable-union topologies and constructive realization via countable unions for intersection-closed bases.
- `PaperLib.TopologicalSpace.toCountableUnionTopology`, `PaperLib.CountableUnionTopology.toTopologicalSpace`: comparison maps between standard topologies and countable-union topologies.
- `PaperLib.ContinuousFromCountable`, `PaperLib.CountableUnionContinuous`: continuity of functions from a countable-union topology into a topological space or another countable-union topology.

**Main results**

- `PaperLib.CountableUnionTopology.isOpen_empty`, `PaperLib.CountableUnionTopology.isOpen_iUnion`, `PaperLib.CountableUnionTopology.isOpen_biUnion`, `PaperLib.CountableUnionTopology.isOpen_union`, `PaperLib.CountableUnionTopology.isOpen_biInter_finset`, `PaperLib.CountableUnionTopology.isOpen_sInter`: closure of open sets under empty, indexed-countable, and binary unions as well as finite intersections.
- `PaperLib.CountableUnionTopology.le_generateFrom_iff`, `PaperLib.CountableUnionTopology.generateFrom_anti`, `PaperLib.CountableUnionTopology.generateFrom_isOpen`, `PaperLib.IsCountableUnionBasis.generateFrom_eq`, `PaperLib.CountableUnionTopology.generateFrom_eq_ofInterClosedBasis`: universal property of generation and constructive characterization for intersection-closed bases.
- `PaperLib.CountableUnionTopology.toCountableUnionTopology_le_generateFrom`, `PaperLib.CountableUnionTopology.generateFrom_eq_toCountableUnionTopology_of_countable`: comparison between countable-union topologies and standard topologies, including coincidence when generated by a countable family.
- `PaperLib.ContinuousFromCountable.mono_left`, `PaperLib.ContinuousFromCountable.continuous_generateFrom`, `PaperLib.CountableUnionContinuous.comp`, `PaperLib.ContinuousFromCountable.comp_countableUnionContinuous`, `PaperLib.Continuous.comp_continuousFromCountable`: refinement monotonicity and composition laws for continuity.
- `PaperLib.CountableUnionTopology.exists_strictly_coarser_than_topologicalSpace`: separation witness on any uncountable type `X` showing that `PaperLib.CountableUnionTopology.generateFrom` can be strictly coarser than `TopologicalSpace.generateFrom`.

**Literature-linked results**

- *theorem, broader than source* — Explicit countable-union generation from intersection-closed bases, agreement with ordinary topology generation for countable bases, and strict separation from uncountable-union topologies. (3 declarations; Kechris 1995; Engelking 1989)

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; Engelking 1989, *General Topology*; [de Brecht 2013](https://doi.org/10.1016/j.apal.2012.11.001), *Quasi-Polish spaces*


### Finite-Cover and Countable-Cover Intermediate Closure Operators

`PaperLib.Topology.Sets.CoverClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sets/CoverClosure.lean) · 53 public theorems · 3 definitions · 992 lines

Given arbitrary set operators $c, d : \mathcal{P}(X) \to \mathcal{P}(X)$, this module defines the finite-cover intermediate closure `PaperLib.Topology.Sets.finiteCoverClosure` ($\gamma_{\mathrm{fin}}$) and the countable-cover intermediate closure `PaperLib.Topology.Sets.countableCoverClosure` ($\gamma_{\mathrm{cnt}}$) by intersecting $c(\bigcup_i d(B_i))$ over all finite or countable covers $A \subseteq \bigcup_i B_i$. We establish equivalent `Finset`-cover, exact-decomposition, and monotone-cover formulas; prove Čech and Kuratowski closure properties, sandwich comparisons, outer simplification, and greatest Čech closure minorant minimality; prove idempotence of countable-cover closures with outer topological `closure` in topological additive groups under neighborhood splitting or symmetric zero-neighborhood bases; establish `GroupWithZero` scalar homogeneity, group action equivariance, and commutative pointwise subadditivity; and exhibit `[Nontrivial]` separation witnesses on $\mathbb{Z}$ and $\mathbb{R}$.

**Main definitions**

- `PaperLib.Topology.Sets.finiteCoverClosure`, `PaperLib.Topology.Sets.countableCoverClosure`: finite-cover and countable-cover intermediate closure operators on `Set X`.

**Main results**

- `PaperLib.Topology.Sets.finiteCoverClosure_eq_iInter_finset`, `PaperLib.Topology.Sets.finiteCoverClosure_eq_iInter_subset`, `PaperLib.Topology.Sets.finiteCoverClosure_eq_iInter_finset_subset`, `PaperLib.Topology.Sets.countableCoverClosure_eq_iInter_subset`, `PaperLib.Topology.Sets.countableCoverClosure_eq_iInter_monotone_of_partialUnion`, `PaperLib.Topology.Sets.countableCoverClosure_eq_iInter_monotone`: equivalent `Finset`, exact-subset, and increasing countable decomposition characterizations.
- `PaperLib.Topology.Sets.isCechClosureOp_finiteCoverClosure`, `PaperLib.Topology.Sets.isCechClosureOp_countableCoverClosure`, `PaperLib.Topology.Sets.finiteCoverClosure_idempotent`, `PaperLib.Topology.Sets.isKuratowskiClosureOp_finiteCoverClosure`: Čech and Kuratowski closure operator theorems and comparison inclusions between $c$, $\gamma_{\mathrm{cnt}}(c, d)$, $\gamma_{\mathrm{fin}}(c, d)$, and $d$.
- `PaperLib.Topology.Sets.finiteCoverClosure_eq_of_apply_eq`, `PaperLib.Topology.Sets.finiteCoverClosure_eq_of_idempotent`, `PaperLib.Topology.Sets.le_finiteCoverClosure_id`, `PaperLib.Topology.Sets.le_finiteCoverClosure`: outer simplification and greatest Čech closure minorant property of `finiteCoverClosure`.
- `PaperLib.Topology.Sets.countableCoverClosure_closure_idempotent`, `PaperLib.Topology.Sets.isKuratowskiClosureOp_countableCoverClosure_closure`, `PaperLib.Topology.Sets.countableCoverClosure_closure_idempotent_of_hasBasis`, `PaperLib.Topology.Sets.isKuratowskiClosureOp_countableCoverClosure_closure_of_hasBasis`: idempotence and Kuratowski property of `countableCoverClosure closure d` in topological additive groups.
- `PaperLib.Topology.Sets.finiteCoverClosure_smul_set_of_ne_zero`, `PaperLib.Topology.Sets.countableCoverClosure_smul_set_of_ne_zero`, `PaperLib.Topology.Sets.finiteCoverClosure_smul_set`, `PaperLib.Topology.Sets.countableCoverClosure_smul_set`, `PaperLib.Topology.Sets.finiteCoverClosure_vadd_set`, `PaperLib.Topology.Sets.countableCoverClosure_vadd_set`, `PaperLib.Topology.Sets.finiteCoverClosure_add_subset`, `PaperLib.Topology.Sets.countableCoverClosure_add_subset`: scalar homogeneity, action equivariance, and pointwise translation subadditivity.
- `PaperLib.Topology.Sets.exists_nontrivial_finiteCoverClosure_strict_between`, `PaperLib.Topology.Sets.exists_nontrivial_finiteCoverClosure_cech_not_kuratowski`, `PaperLib.Topology.Sets.exists_nontrivial_countableCoverClosure_closure_kuratowski`: `[Nontrivial]` positive and negative separation witnesses on $\mathbb{Z}$ and $\mathbb{R}$.

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*


### Topological Difference Hierarchy

`PaperLib.Topology.Sets.DifferenceHierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sets/DifferenceHierarchy.lean) · 67 public theorems · 4 definitions · 981 lines

Under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), this module develops the finite topological difference hierarchy (`PaperLib.Topology.IsDiffOpen`, `PaperLib.Topology.IsDiffClosed`, `PaperLib.Topology.IsDiffClopen`) via nested differences of descending open sets (`PaperLib.Topology.nestedDiff`) on arbitrary topological spaces, complementing `PaperLib.Topology.Sets.Constructible`:

1. **Nested differences of descending families**: `PaperLib.Topology.nestedDiff`, index-shift and pullback identities (`nestedDiff_zero`, `nestedDiff_succ`, `nestedDiff_one`, `nestedDiff_two`, `nestedDiff_subset_head`, `inter_nestedDiff`, `nestedDiff_inter`, `preimage_nestedDiff`), the maximum-index parity characterization `PaperLib.Topology.mem_nestedDiff_iff` for antitone families, `PaperLib.Topology.nestedDiff_eq_biUnion_even`, and the intersection-union gluing identity `PaperLib.Topology.nestedDiff_iUnion_of_eq_inter`.
2. **Low-level characterizations and lattice interleaving**: identifications of $0$-, $1$-, and $2$-open/closed/clopen sets with `∅`, `Set.univ`, `IsOpen`, `IsClosed`, `IsClopen`, `IsLocallyClosed`, and `Topology.IsClosedDiff`, together with monotonicity (`IsDiffOpen.mono`, `IsDiffClosed.mono`, `IsDiffClopen.mono`), strict interleaving (`IsDiffClosed.isDiffOpen_succ`, `IsDiffOpen.isDiffClosed_succ`, `IsDiffOpen.isDiffClopen_succ`, `IsDiffClosed.isDiffClopen_succ`), and inclusion into `Topology.IsTopConstructible`.
3. **Closure, subtype transfer, and union decompositions**: stability under intersections with open sets and continuous preimages, binary intersection stability at level $2$ (`IsDiffOpen.inter_two`), local open-neighborhood reduction (`IsDiffOpen.inter_open_isDiffClosed_subtype`), pushforward from open subtypes (`isDiffOpen_subtype_open_to_ambient`, `isDiffClosed_subtype_open_to_ambient`), union gluing (`isDiffOpen_iUnion_of_eq_inter`), and the decomposition of $(n + 1)$-open sets as finite unions of $2$-open sets (`isDiffOpen_eq_biUnion_two`, `exists_family_isDiffOpen_two_iff_exists_family_isDiffOpen`).
4. **Separation witnesses**: Euclidean witnesses on $\mathbb{R}$ and $\mathbb{R}^2$ separating levels $0$, $1$, $1^c$, $2$, $2^c$, and $3$, together with the non-constructibility obstruction for $\mathbb{Q} \subset \mathbb{R}$.

**Main definitions**

- `PaperLib.Topology.nestedDiff`: recursive nested difference $\Delta_n(O)$ on `Fin n → Set X`.
- `PaperLib.Topology.IsDiffOpen`, `PaperLib.Topology.IsDiffClosed`, `PaperLib.Topology.IsDiffClopen`: the $n$-open, $n$-closed, and $n$-clopen classes of the topological difference hierarchy.

**Main results**

- `PaperLib.Topology.mem_nestedDiff_iff`, `PaperLib.Topology.nestedDiff_eq_biUnion_even`, `PaperLib.Topology.nestedDiff_iUnion_of_eq_inter`: maximum-index parity characterization, even-slice union decomposition, and compatible union gluing for nested differences.
- `PaperLib.Topology.isDiffOpen_zero_iff`, `PaperLib.Topology.isDiffClosed_zero_iff`, `PaperLib.Topology.isDiffOpen_one_iff`, `PaperLib.Topology.isDiffClosed_one_iff`, `PaperLib.Topology.isDiffClopen_one_iff`, `PaperLib.Topology.isDiffOpen_two_iff_isLocallyClosed`, `PaperLib.Topology.isDiffOpen_two_iff_isClosedDiff`: identifications at levels $0$, $1$, and $2$.
- `PaperLib.Topology.IsDiffOpen.mono`, `PaperLib.Topology.IsDiffClosed.mono`, `PaperLib.Topology.IsDiffClopen.mono`, `PaperLib.Topology.IsDiffClosed.isDiffOpen_succ`, `PaperLib.Topology.IsDiffOpen.isDiffClosed_succ`, `PaperLib.Topology.IsDiffOpen.isTopConstructible`, `PaperLib.Topology.IsDiffClosed.isTopConstructible`, `PaperLib.Topology.IsDiffClopen.isTopConstructible`: monotonicity, strict interleaving, and inclusion into topologically constructible subsets.
- `PaperLib.Topology.IsDiffOpen.inter_two`, `PaperLib.Topology.IsDiffOpen.preimage`, `PaperLib.Topology.IsDiffOpen.inter_open_isDiffClosed_subtype`, `PaperLib.Topology.isDiffOpen_subtype_open_to_ambient`, `PaperLib.Topology.isDiffClosed_subtype_open_to_ambient`, `PaperLib.Topology.isDiffOpen_iUnion_of_eq_inter`, `PaperLib.Topology.isDiffOpen_eq_biUnion_two`, `PaperLib.Topology.exists_sUnion_isDiffOpen_two_iff`, `PaperLib.Topology.exists_family_isDiffOpen_two_iff_exists_family_isDiffOpen`: functoriality, local open-neighborhood reduction, open-subspace pushforward, gluing, and $2$-open decomposition.
- `PaperLib.Topology.isDiffOpen_one_Ioo_not_zero`, `PaperLib.Topology.isDiffClosed_one_Icc_not_open`, `PaperLib.Topology.isDiffOpen_two_Ico_not_one`, `PaperLib.Topology.isDiffClosed_two_openHalfPlane_union_origin_not_two_open`, `PaperLib.Topology.isDiffOpen_two_compl_openHalfPlane_union_origin_not_two_closed`, `PaperLib.Topology.isDiffOpen_three_mixed_witness_not_two`, `PaperLib.Topology.not_isDiffOpen_range_ratCast`: Euclidean strictness and non-constructibility witnesses.

**Literature-linked results**

- *theorem, exact match* — Even-parity disjoint-slice representation of nested differences, identification of 2-open sets with locally closed sets, exhaustion inside the constructible algebra, and strictness witnesses at low levels. (5 declarations; Kechris 1995)

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; Engelking 1989, *General Topology*


### Fiberwise Lower Powerspaces and Quasi-Polish Permanence

`PaperLib.Topology.Sets.FiberwisePowerspace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sets/FiberwisePowerspace.lean) · 35 public theorems · 6 definitions · 624 lines

This module develops the fiberwise lower powerspace $\mathcal{F}_X(Y) := \sum_{x \in X} \mathcal{F}(p^{-1}(\{x\}))$ associated to a map $p : Y \to X$ into a topological space $X$ from a topological space $Y$, its fiberwise diamond subbasic sets $\Diamond_X U$, its fiberwise basis evaluation embedding into $X \times \mathbb{S}^I$ (modeled on `X × (ι → Prop)`), $T_0$ separation, the four-clause Heyting-implication range formula in `X × (ℕ → Prop)`, and permanence of quasi-Polish spaces (`TopologicalSpace.IsQuasiPolishSpace`) under `PaperLib.TopologicalSpace.FiberwiseLowerPowerspace` along continuous maps, proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.TopologicalSpace.FiberwiseLowerPowerspace`: the fiberwise lower powerspace $\mathcal{F}_X(Y)$ of pairs `(base, fiber)` with `fiber : LowerPowerspace (p ⁻¹' {base})`.
- `PaperLib.TopologicalSpace.FiberwiseLowerPowerspace.equivSigma`: canonical equivalence between `FiberwiseLowerPowerspace p` and `Σ x : X, LowerPowerspace (p ⁻¹' {x})`.
- `PaperLib.TopologicalSpace.FiberwiseLowerPowerspace.botSection`: empty-fiber section `x ↦ ⟨x, ⊥⟩`.
- `PaperLib.TopologicalSpace.FiberwiseLowerPowerspace.diamond`: subbasic fiberwise diamond sets $\Diamond_X U$.
- `PaperLib.TopologicalSpace.FiberwiseLowerPowerspace.basisEval`: fiberwise basis evaluation map into `X × (ι → Prop)`.
- `PaperLib.TopologicalSpace.FiberwiseLowerPowerspace.instTopologicalSpace`: lower Vietoris fiberwise topology on `FiberwiseLowerPowerspace p`.
- `PaperLib.TopologicalSpace.fiberwiseSierpinskiTopAt`: open coordinate cylinder in `X × (ℕ → Prop)`.

**Main results**

- `PaperLib.TopologicalSpace.FiberwiseLowerPowerspace.continuous_base`, `PaperLib.TopologicalSpace.FiberwiseLowerPowerspace.isOpen_diamond`, `PaperLib.TopologicalSpace.FiberwiseLowerPowerspace.continuous_iff`, `PaperLib.TopologicalSpace.FiberwiseLowerPowerspace.continuous_botSection`, `PaperLib.TopologicalSpace.FiberwiseLowerPowerspace.continuous_basisEval`: continuity, openness, and universal property of the fiberwise lower Vietoris topology.
- `PaperLib.TopologicalSpace.FiberwiseLowerPowerspace.isEmbedding_botSection`, `PaperLib.TopologicalSpace.FiberwiseLowerPowerspace.isEmbedding_basisEval`, `PaperLib.TopologicalSpace.FiberwiseLowerPowerspace.instT0Space`, `PaperLib.TopologicalSpace.FiberwiseLowerPowerspace.t0Space_iff`: topological embeddings and exact equivalence `T0Space (FiberwiseLowerPowerspace p) ↔ T0Space X`.
- `PaperLib.TopologicalSpace.exists_mem_fiber_of_positeCoverSet_interleaved`, `PaperLib.TopologicalSpace.FiberwiseLowerPowerspace.range_basisEval`, `PaperLib.TopologicalSpace.FiberwiseLowerPowerspace.isQuasiPolishSpace`: interleaved posite-cover chain convergence into fibers of continuous maps, explicit $\boldsymbol{\Pi}^0_2$ range formula for `basisEval`, and quasi-Polishness of `FiberwiseLowerPowerspace p` when `X` and `Y` are quasi-Polish and `p` is continuous.
- `PaperLib.TopologicalSpace.FiberwiseLowerPowerspace.isQuasiPolishSpace_id_prop`, `PaperLib.TopologicalSpace.FiberwiseLowerPowerspace.not_isQuasiPolishSpace_id_top_bool`: positive Sierpiński witness and negative indiscrete-`Bool` separation witness.

**Sources**: [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A compendium of continuous lattices*; Vickers 1989, *Topology via Logic*; Engelking 1989, *General Topology*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*


### Admissibility and Idempotence of Ideal-Generated Topologies

`PaperLib.Topology.Sets.IdealTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sets/IdealTopology.lean) · 7 public theorems · 1 definitions · 232 lines

Building on `PaperLib.Topology.Sets.IdealTopology.LocalFunction` and `PaperLib.Topology.Baire.PiCompatible`, this module establishes the local open-neighborhood characterization and idempotence $(\tau^*(\mathcal{I}))^*(\mathcal{I}) = \tau^*(\mathcal{I})$ of ideal-generated topologies, characterizes when $\tau^*(\mathcal{I})$ is an admissible extension of $\tau$ on a space without isolated points ($\mathcal{I} \subseteq \mathcal{I}_n(\tau)$), and identifies $\tau^*(\mathcal{I}_n(\tau))$ with Njåstad's $\alpha$-topology.

**Main declarations**

- `TopologicalSpace.isOpen_idealTopology_iff_forall_mem`, `TopologicalSpace.idealTopology_idealTopology`: pointwise open-neighborhood characterization and idempotence of $\tau^*(\mathcal{I})$.
- `TopologicalSpace.nowhereDenseIdeal`, `TopologicalSpace.mem_nowhereDenseIdeal_iff`, `TopologicalSpace.isAdmissibleExtension_idealTopology_iff_le_nowhereDenseIdeal`: the ideal $\mathcal{I}_n(\tau)$ of nowhere dense sets and the admissibility criterion on spaces without isolated points.
- `TopologicalSpace.localFunction_nowhereDenseIdeal`, `TopologicalSpace.localClosure_nowhereDenseIdeal`, `TopologicalSpace.isOpen_idealTopology_nowhereDenseIdeal_iff`: identification of $A^*(\mathcal{I}_n(\tau), \tau)$ with $\overline{\mathrm{Int}(\overline{A})}$ and of $\tau^*(\mathcal{I}_n(\tau))$ with Njåstad's $\alpha$-topology.

**Literature-linked results**

- *theorem, exact match* — Janković-Hamlett (1990) local open-neighborhood characterization and idempotence (τ*(I))*(I) = τ*(I), admissibility criterion I ⊆ I_n(τ) on spaces without isolated points, and identification of τ*(I_n(τ)) with Njåstad's (1965) α-topology. (4 declarations; Janković & Hamlett 1990; Njåstad 1965)

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Janković & Hamlett 1990](https://doi.org/10.2307/2324512), *New Topologies from Old via Ideals*; [Njåstad 1965](https://doi.org/10.2140/pjm.1965.15.961), *On some classes of nearly open sets*


### Ideal Compatibility, Codense Ideals, and Regular-Open Invariance

`PaperLib.Topology.Sets.IdealTopology.Compatibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sets/IdealTopology/Compatibility.lean) · 14 public theorems · 2 definitions · 350 lines

This module develops the topological basis of ideal topologies, compatibility of an ideal with a topology ($\tau \sim \mathcal{I}$), codense ideals ($\tau \cap \mathcal{I} = \{\emptyset\}$), and Janković–Hamlett's theorem on the invariance of regular open sets under passage to the ideal topology $\tau^*(\mathcal{I})$:

1. **Basis of the ideal topology (`PaperLib.TopologicalSpace.isTopologicalBasis_sdiff_idealTopology`)**: proves that the family $\{V \setminus K \mid V \in \tau,\; K \in \mathcal{I}\}$ forms a topological basis for `idealTopology I`.
2. **Ideal compatibility (`PaperLib.TopologicalSpace.IsIdealCompatible`)**: defines compatibility $\tau \sim \mathcal{I}$ (every subset $A \subseteq X$ locally in $\mathcal{I}$ belongs to $\mathcal{I}$), proves that every principal ideal is compatible with any topology (`PaperLib.TopologicalSpace.isIdealCompatible_principal`), and characterizes $\tau^*(\mathcal{I})$-open sets as exact differences $V \setminus K$ with $V \in \tau$ and $K \in \mathcal{I}$ when $\tau \sim \mathcal{I}$ (`PaperLib.TopologicalSpace.IsIdealCompatible.isOpen_idealTopology_iff_exists_sdiff`).
3. **Codense ideals and regular-open invariance (`PaperLib.TopologicalSpace.IsCodenseIdeal`)**: defines codense ideals ($\tau \cap \mathcal{I} = \{\emptyset\}$), characterizes codenseness via $X^*_{(\tau, \mathcal{I})} = X$ (`PaperLib.TopologicalSpace.isCodenseIdeal_iff_localFunction_univ`), proves preservation of closures of $\tau$-open sets and interiors of $\tau$-closed sets, and establishes Janković–Hamlett's equivalence `PaperLib.TopologicalSpace.IsCodenseIdeal.isRegularOpen_idealTopology_iff` identifying regular open sets of $\tau^*(\mathcal{I})$ with those of $\tau$.
4. **Witnesses**: verifies that the countable ideal on Euclidean $\mathbb{R}$ is codense (`PaperLib.TopologicalSpace.isCodenseIdeal_countable_real`) whereas the principal ideal generated by $(-\infty, 0]$ is not (`PaperLib.TopologicalSpace.not_isCodenseIdeal_principal_Iic_zero_real`).

**Main declarations**

- `PaperLib.TopologicalSpace.isTopologicalBasis_sdiff_idealTopology`: topological basis $\{V \setminus K \mid V \in \tau,\; K \in \mathcal{I}\}$ for `idealTopology I`.
- `PaperLib.TopologicalSpace.IsIdealCompatible`, `PaperLib.TopologicalSpace.isIdealCompatible_def`, `PaperLib.TopologicalSpace.isIdealCompatible_iff`, `PaperLib.TopologicalSpace.isIdealCompatible_principal`, `PaperLib.TopologicalSpace.IsIdealCompatible.isOpen_idealTopology_iff_exists_sdiff`: ideal compatibility $\tau \sim \mathcal{I}$, principal ideal compatibility, and exact $V \setminus K$ open-set representation.
- `PaperLib.TopologicalSpace.IsCodenseIdeal`, `PaperLib.TopologicalSpace.isCodenseIdeal_def`, `PaperLib.TopologicalSpace.isCodenseIdeal_iff`, `PaperLib.TopologicalSpace.isCodenseIdeal_bot`, `PaperLib.TopologicalSpace.isCodenseIdeal_iff_localFunction_univ`, `PaperLib.TopologicalSpace.IsCodenseIdeal.closure_idealTopology_eq_of_isOpen`, `PaperLib.TopologicalSpace.IsCodenseIdeal.interior_idealTopology_eq_of_isClosed`, `PaperLib.TopologicalSpace.IsCodenseIdeal.isRegularOpen_idealTopology_iff`: codense ideals, closure/interior preservation, and Janković–Hamlett invariance of regular open sets.
- `PaperLib.TopologicalSpace.isCodenseIdeal_countable_real`, `PaperLib.TopologicalSpace.not_isCodenseIdeal_principal_Iic_zero_real`: codense and non-codense ideal witnesses on Euclidean $\mathbb{R}$.

**Sources**: Engelking 1989, *General Topology*; [Kuratowski 1966](https://doi.org/10.1016/c2013-0-11022-7), *Topology. Vol. I*; [Janković & Hamlett 1990](https://doi.org/10.2307/2324512), *New Topologies from Old via Ideals*


### Local Closure Functions and Associated Topologies

`PaperLib.Topology.Sets.IdealTopology.LocalClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sets/IdealTopology/LocalClosure.lean) · 51 public theorems · 6 definitions · 850 lines

This module develops the Al-Omari--Noiri local closure function `PaperLib.TopologicalSpace.localClosureFn` ($\Gamma_{(\tau, \mathcal{I})}$), its complementary operator `PaperLib.TopologicalSpace.psiGamma` ($\psi_\Gamma$), the associated topologies `PaperLib.TopologicalSpace.sigmaTopology` ($\sigma(\mathcal{I})$) and `PaperLib.TopologicalSpace.sigmaZeroTopology` ($\sigma_0(\mathcal{I})$), their fundamental order comparisons with $\tau_\theta$ and $\tau^*(\mathcal{I})$, and explicit separation witnesses:

1. **Local closure function (`PaperLib.TopologicalSpace.localClosureFn`)**: defines $\Gamma_{(\tau, \mathcal{I})}(A) = \{x \in X \mid \forall U \in \tau(x),\, A \cap \overline{U} \notin \mathcal{I}\}$ and proves monotonicity, ideal antitonicity, $A^* \subseteq \Gamma(A) = \overline{\Gamma(A)} \subseteq \mathrm{Cl}_\theta(A)$, finite-union additivity, ideal invariance, extremal evaluations at $\bot$ and $\top$, and equality $\Gamma = (\cdot)^*$ on regular spaces.
2. **Complementary operator $\psi_\Gamma$ (`PaperLib.TopologicalSpace.psiGamma`)**: defines $\psi_\Gamma(A) = (\Gamma(A^c))^c$, proves $\psi_\Gamma(A)$ is $\tau$-open and equals $\{x \in X \mid \exists U \in \tau(x),\, \overline{U} \setminus A \in \mathcal{I}\}$, finite intersection preservation, ideal invariance, comparison chain $\mathrm{Int}_\theta(A) \subseteq \mathrm{Int}_\theta^{\mathrm{V}}(A) \subseteq \psi_\Gamma(A) \subseteq (A^{c *})^c$, and regular-space simplification.
3. **Topologies $\sigma(\mathcal{I})$ and $\sigma_0(\mathcal{I})$**: proves the open-set intersection lemma $\mathrm{Int}(\overline{U \cap V}) = \mathrm{Int}(\overline{U}) \cap \mathrm{Int}(\overline{V})$, constructs `sigmaTopology` and `sigmaZeroTopology`, proves $\tau_\theta \subseteq \sigma(\mathcal{I}) \subseteq \sigma_0(\mathcal{I})$ and $\sigma(\mathcal{I}) \subseteq \tau^*(\mathcal{I})$, and proves $\sigma(\mathcal{I}) = \tau^*(\mathcal{I})$ on regular spaces.
4. **Non-idempotence and separation witnesses**: exhibits both strict inclusions $\Gamma(\Gamma(A)) \subsetneq \Gamma(A)$ (on Euclidean $\mathbb{R}$ with `PaperLib.Order.Ideal.finite ℝ`) and $\Gamma(A) \subsetneq \Gamma(\Gamma(A))$ (both with $\bot$ on a 3-point non-regular space and with a nontrivial proper principal ideal on a 4-point space), as well as $\sigma_0(\bot) \not\subseteq \tau^*(\bot)$ on Euclidean $\mathbb{R}$.

**Main declarations**

- `PaperLib.TopologicalSpace.localClosureFn`, `PaperLib.TopologicalSpace.localClosureFn_def`, `PaperLib.TopologicalSpace.mem_localClosureFn_iff`, `PaperLib.TopologicalSpace.localClosureFn_empty`, `PaperLib.TopologicalSpace.localClosureFn_mono`, `PaperLib.TopologicalSpace.localClosureFn_antitone_ideal`, `PaperLib.TopologicalSpace.localFunction_subset_localClosureFn`, `PaperLib.TopologicalSpace.isClosed_localClosureFn`, `PaperLib.TopologicalSpace.closure_localClosureFn_eq`, `PaperLib.TopologicalSpace.localClosureFn_subset_thetaClosure`, `PaperLib.TopologicalSpace.localClosureFn_union`, `PaperLib.TopologicalSpace.localClosureFn_mem_eq_empty`, `PaperLib.TopologicalSpace.localClosureFn_union_of_mem`, `PaperLib.TopologicalSpace.localClosureFn_sdiff_of_mem`, `PaperLib.TopologicalSpace.localClosureFn_bot`, `PaperLib.TopologicalSpace.localClosureFn_top`, `PaperLib.TopologicalSpace.localClosureFn_eq_localFunction`.
- `PaperLib.TopologicalSpace.psiGamma`, `PaperLib.TopologicalSpace.psiGamma_def`, `PaperLib.TopologicalSpace.mem_psiGamma_iff`, `PaperLib.TopologicalSpace.psiGamma_eq_sUnion`, `PaperLib.TopologicalSpace.isOpen_psiGamma`, `PaperLib.TopologicalSpace.interior_psiGamma_eq`, `PaperLib.TopologicalSpace.psiGamma_univ`, `PaperLib.TopologicalSpace.psiGamma_mono`, `PaperLib.TopologicalSpace.psiGamma_mono_ideal`, `PaperLib.TopologicalSpace.psiGamma_inter`, `PaperLib.TopologicalSpace.psiGamma_union_of_mem`, `PaperLib.TopologicalSpace.psiGamma_sdiff_of_mem`, `PaperLib.TopologicalSpace.psiGamma_compl_of_mem`, `PaperLib.TopologicalSpace.velickoThetaInterior_subset_psiGamma`, `PaperLib.TopologicalSpace.IsThetaOpen.subset_psiGamma`, `PaperLib.TopologicalSpace.psiGamma_subset_compl_localFunction_compl`, `PaperLib.TopologicalSpace.psiGamma_eq_of_regularSpace`.
- `PaperLib.TopologicalSpace.interior_closure_inter_of_isOpen`, `PaperLib.TopologicalSpace.sigmaTopology`, `PaperLib.TopologicalSpace.sigmaTopology_def`, `PaperLib.TopologicalSpace.isOpen_sigmaTopology_iff`, `PaperLib.TopologicalSpace.isOpen_sigmaTopology_iff_localClosureFn_subset`, `PaperLib.TopologicalSpace.sigmaZeroTopology`, `PaperLib.TopologicalSpace.sigmaZeroTopology_def`, `PaperLib.TopologicalSpace.isOpen_sigmaZeroTopology_iff`, `PaperLib.TopologicalSpace.sigmaZeroTopology_le_sigmaTopology`, `PaperLib.TopologicalSpace.sigmaTopology_le_thetaTopology`, `PaperLib.TopologicalSpace.sigmaZeroTopology_le_thetaTopology`, `PaperLib.TopologicalSpace.idealTopology_le_sigmaTopology`, `PaperLib.TopologicalSpace.sigmaTopology_eq_idealTopology`.
- `PaperLib.TopologicalSpace.exists_nontrivial_localClosureFn_idem_ssubset`, `PaperLib.TopologicalSpace.exists_nontrivial_ssubset_localClosureFn_idem`, `PaperLib.TopologicalSpace.exists_nontrivial_proper_ssubset_localClosureFn_idem`, `PaperLib.TopologicalSpace.not_idealTopology_bot_le_sigmaZeroTopology_bot_real`.

**Sources**: Engelking 1989, *General Topology*; [Al-Omari & Noiri 2013](https://openalex.org/W2550300557), *Local closure functions in ideal topological spaces*; [Janković & Hamlett 1990](https://doi.org/10.2307/2324512), *New Topologies from Old via Ideals*


### Ideals of Subsets, Local Functions, and Ideal Topologies

`PaperLib.Topology.Sets.IdealTopology.LocalFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sets/IdealTopology/LocalFunction.lean) · 44 public theorems · 5 definitions · 560 lines

This module develops set-theoretic ideals (`Order.Ideal (Set X)`), the countable and finite ideals (`PaperLib.Order.Ideal.countable`, `PaperLib.Order.Ideal.finite`), Kuratowski–Vaidyanathaswamy–Janković–Hamlett local functions (`PaperLib.TopologicalSpace.localFunction`), the induced Kuratowski local closure operator (`PaperLib.TopologicalSpace.localClosure`), and the ideal topology `PaperLib.TopologicalSpace.idealTopology` ($\tau^*(\mathcal{I})$) built directly on `TopologicalSpace.cechClosureTopology`:

1. **Countable and finite ideals (`countable`, `finite`)**: defines the ideals of countable and finite subsets of an arbitrary type $X$ and characterizes properness of `PaperLib.Order.Ideal.countable X` by uncountability of $X$.
2. **Local function (`localFunction`)**: defines $A^*_{(\tau, \mathcal{I})} = \{x \in X \mid \forall U \in \tau(x),\, A \cap U \notin \mathcal{I}\}$ and proves monotonicity, ideal antitonicity, $\tau$-closedness, inclusion in $\overline{A}$, $(A^*)^* \subseteq A^*$, finite-union additivity, ideal invariance $(A \cup K)^* = A^* = (A \setminus K)^*$, principal-ideal evaluation $A^*_{(\tau, \mathcal{I}_S)} = \overline{A \setminus S}$, and extremal evaluations at $\bot$ and $\top$.
3. **Local closure and ideal topology (`localClosure`, `idealTopology`)**: proves that $\mathrm{Cl}^*(A) = A \cup A^*$ is a Kuratowski closure operator (`PaperLib.TopologicalSpace.isKuratowskiClosureOp_localClosure`), constructs $\tau^*(\mathcal{I})$ via `cechClosureTopology`, characterizes open/closed sets and closure in $\tau^*(\mathcal{I})$, proves refinement $\tau^*(\mathcal{I}) \le \tau$ ($\tau \subseteq \tau^*(\mathcal{I})$), ideal antitonicity, and $\{U \setminus K\}$ neighborhood openness.
4. **Non-vacuity and separation witnesses**: exhibits $\mathbb{R} \setminus \mathbb{Q} \in \tau^*(\mathrm{Count}) \setminus \tau_{\mathrm{Eucl}}$ and $\{0\} \notin \tau^*(\mathrm{Count})$ on Euclidean $\mathbb{R}$, as well as the finite-ideal witness $A^* \neq (A^*)^*$ on $\{(n + 1)^{-1} \mid n \in \mathbb{N}\} \subseteq \mathbb{R}$.

**Main declarations**

- `PaperLib.Order.Ideal.countable`, `PaperLib.Order.Ideal.countable_def`, `PaperLib.Order.Ideal.mem_countable`, `PaperLib.Order.Ideal.finite`, `PaperLib.Order.Ideal.finite_def`, `PaperLib.Order.Ideal.mem_finite`, `PaperLib.Order.Ideal.isProper_countable_iff`, `PaperLib.Order.Ideal.countable_eq_top_iff`.
- `PaperLib.TopologicalSpace.localFunction`, `PaperLib.TopologicalSpace.localFunction_def`, `PaperLib.TopologicalSpace.mem_localFunction_iff`, `PaperLib.TopologicalSpace.localFunction_mono`, `PaperLib.TopologicalSpace.localFunction_antitone_ideal`, `PaperLib.TopologicalSpace.localFunction_empty`, `PaperLib.TopologicalSpace.isClosed_localFunction`, `PaperLib.TopologicalSpace.closure_localFunction_eq`, `PaperLib.TopologicalSpace.localFunction_subset_closure`, `PaperLib.TopologicalSpace.localFunction_localFunction_subset`, `PaperLib.TopologicalSpace.localFunction_union`, `PaperLib.TopologicalSpace.localFunction_union_of_mem`, `PaperLib.TopologicalSpace.localFunction_sdiff_of_mem`, `PaperLib.TopologicalSpace.localFunction_mem_eq_empty`, `PaperLib.TopologicalSpace.localFunction_principal`, `PaperLib.TopologicalSpace.localFunction_bot`, `PaperLib.TopologicalSpace.localFunction_top`.
- `PaperLib.TopologicalSpace.localClosure`, `PaperLib.TopologicalSpace.localClosure_def`, `PaperLib.TopologicalSpace.mem_localClosure_iff`, `PaperLib.TopologicalSpace.isKuratowskiClosureOp_localClosure`, `PaperLib.TopologicalSpace.idealTopology`, `PaperLib.TopologicalSpace.idealTopology_def`, `PaperLib.TopologicalSpace.isOpen_idealTopology_iff`, `PaperLib.TopologicalSpace.isClosed_idealTopology_iff`, `PaperLib.TopologicalSpace.closure_idealTopology_eq`, `PaperLib.TopologicalSpace.idealTopology_le`, `PaperLib.TopologicalSpace.IsOpen.isOpen_idealTopology`, `PaperLib.TopologicalSpace.idealTopology_antitone`, `PaperLib.TopologicalSpace.idealTopology_bot`, `PaperLib.TopologicalSpace.idealTopology_top`.
- `PaperLib.TopologicalSpace.isOpen_idealTopology_countable_compl_rat_real`, `PaperLib.TopologicalSpace.not_isOpen_compl_rat_real`, `PaperLib.TopologicalSpace.not_isOpen_idealTopology_countable_singleton_zero_real`, `PaperLib.TopologicalSpace.idealTopology_countable_lt_real`, `PaperLib.TopologicalSpace.exists_nontrivial_localFunction_strict_idem`.

**Sources**: [Kuratowski 1966](https://doi.org/10.1016/c2013-0-11022-7), *Topology. Vol. I*; Engelking 1989, *General Topology*; [Vaidyanathaswamy 1944](https://doi.org/10.1007/bf03048958), *The localisation theory in set-topology*; [Janković & Hamlett 1990](https://doi.org/10.2307/2324512), *New Topologies from Old via Ideals*


### Omega-Open and Theta-Omega-Open Sets

`PaperLib.Topology.Sets.IdealTopology.OmegaOpen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sets/IdealTopology/OmegaOpen.lean) · 53 public theorems · 9 definitions · 728 lines

This module develops Hdeib's $\omega$-accumulation points, $\omega$-closed and $\omega$-open sets, the topology `PaperLib.TopologicalSpace.omegaTopology` ($\tau_\omega$), and Al Ghour--Irshedat's $\theta_\omega$-closure `PaperLib.TopologicalSpace.thetaOmegaClosure` and topology `PaperLib.TopologicalSpace.thetaOmegaTopology` ($\tau_{\theta_\omega}$):

1. **$\omega$-accumulation points and $\omega$-open sets (`IsOmegaAccPt`, `IsOmegaClosed`, `IsOmegaOpen`, `omegaTopology`)**: defines $\omega$-accumulation points via uncountable open intersections, characterizes $\omega$-openness by Hdeib's countable-difference criterion $\forall x \in A,\, \exists U \in \tau(x),\, (U \setminus A).\mathrm{Countable}$ (and the cardinal equivalent $\lvert U \setminus A \rvert \le \aleph_0$), bridges directly to `PaperLib.TopologicalSpace.localFunction (PaperLib.Order.Ideal.countable X)`, constructs `omegaTopology X` ($\tau_\omega$), proves $\tau_\omega \le \tau$ ($\tau \subseteq \tau_\omega$), and proves that every countable set is $\omega$-closed.
2. **$\theta_\omega$-closure and $\theta_\omega$-open sets (`thetaOmegaClosure`, `IsThetaOmegaClosed`, `IsThetaOmegaOpen`, `thetaOmegaTopology`)**: defines $\mathrm{Cl}_{\theta_\omega}(A) = \{x \in X \mid \forall U \in \tau(x),\, (\overline{U}^\omega \cap A).\mathrm{Nonempty}\}$, proves $\mathrm{Cl}_{\theta_\omega}(A)$ is $\tau$-closed with $\overline{A} \subseteq \mathrm{Cl}_{\theta_\omega}(A) \subseteq \mathrm{Cl}_\theta(A)$, constructs `thetaOmegaTopology X` ($\tau_{\theta_\omega}$), proves the inclusion chain $\tau_\theta \subseteq \tau_{\theta_\omega} \subseteq \tau \subseteq \tau_\omega$, proves that every countable $\tau$-open set is $\theta_\omega$-open, and proves equality $\tau_\theta = \tau_{\theta_\omega} = \tau$ for regular spaces.
3. **Separation witnesses**: exhibits Euclidean $\mathbb{R}$, cocountable $\mathbb{R}$ (reusing `TopologicalSpace.cocountableTopology`), and the pointed cocountable real line separating all four topologies $\tau_\theta \subsetneq \tau_{\theta_\omega} \subsetneq \tau_0 \subsetneq \tau_\omega$.

**Main declarations**

- `PaperLib.TopologicalSpace.IsOmegaAccPt`, `PaperLib.TopologicalSpace.isOmegaAccPt_def`, `PaperLib.TopologicalSpace.isOmegaAccPt_iff`, `PaperLib.TopologicalSpace.setOf_isOmegaAccPt_eq_localFunction`.
- `PaperLib.TopologicalSpace.IsOmegaClosed`, `PaperLib.TopologicalSpace.isOmegaClosed_def`, `PaperLib.TopologicalSpace.isOmegaClosed_iff`, `PaperLib.TopologicalSpace.IsOmegaOpen`, `PaperLib.TopologicalSpace.isOmegaOpen_def`, `PaperLib.TopologicalSpace.isOmegaOpen_iff`, `PaperLib.TopologicalSpace.isOmegaOpen_iff_exists_open_countable_diff`, `PaperLib.TopologicalSpace.isOmegaOpen_iff_exists_open_card_le_aleph0`, `PaperLib.TopologicalSpace.isOmegaOpen_empty`, `PaperLib.TopologicalSpace.isOmegaOpen_univ`, `PaperLib.TopologicalSpace.IsOmegaOpen.inter`, `PaperLib.TopologicalSpace.isOmegaOpen_sUnion`, `PaperLib.TopologicalSpace.IsOpen.isOmegaOpen`, `PaperLib.TopologicalSpace.isOmegaClosed_of_countable`, `PaperLib.TopologicalSpace.isOmegaOpen_compl_of_countable`.
- `PaperLib.TopologicalSpace.omegaTopology`, `PaperLib.TopologicalSpace.omegaTopology_def`, `PaperLib.TopologicalSpace.isOpen_omegaTopology_iff`, `PaperLib.TopologicalSpace.isClosed_omegaTopology_iff`, `PaperLib.TopologicalSpace.omegaTopology_le`, `PaperLib.TopologicalSpace.closure_omegaTopology_subset_closure`, `PaperLib.TopologicalSpace.closure_omegaTopology_eq_self_of_countable`.
- `PaperLib.TopologicalSpace.thetaOmegaClosure`, `PaperLib.TopologicalSpace.thetaOmegaClosure_def`, `PaperLib.TopologicalSpace.mem_thetaOmegaClosure_iff`, `PaperLib.TopologicalSpace.IsThetaOmegaClosed`, `PaperLib.TopologicalSpace.isThetaOmegaClosed_def`, `PaperLib.TopologicalSpace.isThetaOmegaClosed_iff`, `PaperLib.TopologicalSpace.IsThetaOmegaOpen`, `PaperLib.TopologicalSpace.isThetaOmegaOpen_def`, `PaperLib.TopologicalSpace.isThetaOmegaOpen_iff`, `PaperLib.TopologicalSpace.isThetaOmegaOpen_iff_exists_open_closure_subset`, `PaperLib.TopologicalSpace.isThetaOmegaOpen_empty`, `PaperLib.TopologicalSpace.isThetaOmegaOpen_univ`, `PaperLib.TopologicalSpace.IsThetaOmegaOpen.inter`, `PaperLib.TopologicalSpace.isThetaOmegaOpen_sUnion`, `PaperLib.TopologicalSpace.closure_subset_thetaOmegaClosure`, `PaperLib.TopologicalSpace.thetaOmegaClosure_subset_thetaClosure`, `PaperLib.TopologicalSpace.isClosed_thetaOmegaClosure`, `PaperLib.TopologicalSpace.thetaOmegaClosure_empty`, `PaperLib.TopologicalSpace.thetaOmegaClosure_mono`, `PaperLib.TopologicalSpace.thetaOmegaClosure_union`.
- `PaperLib.TopologicalSpace.thetaOmegaTopology`, `PaperLib.TopologicalSpace.thetaOmegaTopology_def`, `PaperLib.TopologicalSpace.isOpen_thetaOmegaTopology_iff`, `PaperLib.TopologicalSpace.isClosed_thetaOmegaTopology_iff`, `PaperLib.TopologicalSpace.le_thetaOmegaTopology`, `PaperLib.TopologicalSpace.thetaOmegaTopology_le_thetaTopology`, `PaperLib.TopologicalSpace.IsOpen.isThetaOmegaOpen_of_countable`, `PaperLib.TopologicalSpace.thetaOmegaTopology_eq_self`.
- `PaperLib.TopologicalSpace.omegaTopology_cocountable_eq`, `PaperLib.TopologicalSpace.thetaOmegaTopology_cocountable_ne_cocountable`, `PaperLib.TopologicalSpace.pointedCocountableRealTopology`, `PaperLib.TopologicalSpace.isOpen_pointedCocountableRealTopology_iff`, `PaperLib.TopologicalSpace.pointedCocountableReal_strict_chain`.

**Sources**: Engelking 1989, *General Topology*; [Hdeib 1982](https://openalex.org/W2127138133), *ω-Closed mappings*; [Al Ghour & Irshedat 2017](https://doi.org/10.2298/fil1716369a), *The topology of θω-open sets*; [Janković & Hamlett 1990](https://doi.org/10.2307/2324512), *New Topologies from Old via Ideals*


### Theta-Open Sets, Theta-Closure, Theta-Interior, and Janković's Theorem

`PaperLib.Topology.Sets.IdealTopology.ThetaOpen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sets/IdealTopology/ThetaOpen.lean) · 44 public theorems · 7 definitions · 580 lines

This module develops Veličko's $\theta$-closure operator `PaperLib.TopologicalSpace.thetaClosure`, $\theta$-open and $\theta$-closed sets (`PaperLib.TopologicalSpace.IsThetaOpen`, `PaperLib.TopologicalSpace.IsThetaClosed`), the union $\theta$-interior `PaperLib.TopologicalSpace.thetaInterior` alongside Veličko's pointwise $\theta$-interior `PaperLib.TopologicalSpace.velickoThetaInterior`, the induced topology `PaperLib.TopologicalSpace.thetaTopology` ($\tau_\theta$), Janković's characterization of Hausdorff spaces via compact $\theta$-closed sets, and a 3-point non-regular separation witness:

1. **Theta-open and theta-closed sets (`IsThetaOpen`, `IsThetaClosed`)**: defines $\theta$-openness ($\forall x \in U, \exists V \in \tau(x),\, \overline{V} \subseteq U$) and $\theta$-closedness ($F^c$ is $\theta$-open), establishing empty/univ, finite-intersection / finite-union, arbitrary union/intersection, and openness/closedness APIs.
2. **Theta-closure and union vs. pointwise theta-interior (`thetaClosure`, `thetaInterior`, `velickoThetaInterior`)**: characterizes $\mathrm{Cl}_\theta(A)$, proves $\mathrm{Cl}_\theta(A)$ is always $\tau$-closed, compares $\mathrm{Int}_\theta(A) \subseteq \mathrm{Int}_\theta^{\mathrm{V}}(A) \subseteq \mathrm{Int}(A)$, proves that the union $\theta$-interior $\mathrm{Int}_\theta(A)$ is always $\theta$-open, and characterizes $\theta$-openness by both $\theta$-interior fixed points.
3. **The theta-open topology (`thetaTopology`) and Janković's theorem**: constructs $\tau_\theta$, proves $\tau \le \tau_\theta$ ($\tau_\theta \subseteq \tau$), proves $\tau_\theta = \tau$ under `[RegularSpace X]`, and establishes Janković's equivalence `T2Space X ↔ ∀ K : Set X, IsCompact K → IsThetaClosed K`.
4. **Non-regular three-point separation witnesses**: constructs the topology generated by $\{\{0\}, \{1\}\}$ on `Fin 3` to exhibit nontrivial spaces where $\mathrm{Cl}_\theta(A)$ is not $\theta$-closed, $\mathrm{Int}_\theta^{\mathrm{V}}(B)$ is not $\theta$-open, and $\tau_\theta \neq \tau$.

**Main declarations**

- `PaperLib.TopologicalSpace.IsThetaOpen`, `PaperLib.TopologicalSpace.isThetaOpen_def`, `PaperLib.TopologicalSpace.isThetaOpen_iff`, `PaperLib.TopologicalSpace.isThetaOpen_empty`, `PaperLib.TopologicalSpace.isThetaOpen_univ`, `PaperLib.TopologicalSpace.IsThetaOpen.inter`, `PaperLib.TopologicalSpace.isThetaOpen_sUnion`, `PaperLib.TopologicalSpace.IsThetaOpen.isOpen`.
- `PaperLib.TopologicalSpace.IsThetaClosed`, `PaperLib.TopologicalSpace.isThetaClosed_def`, `PaperLib.TopologicalSpace.isThetaClosed_iff`, `PaperLib.TopologicalSpace.IsThetaClosed.isClosed`, `PaperLib.TopologicalSpace.isThetaClosed_empty`, `PaperLib.TopologicalSpace.isThetaClosed_univ`, `PaperLib.TopologicalSpace.IsThetaClosed.union`, `PaperLib.TopologicalSpace.isThetaClosed_sInter`.
- `PaperLib.TopologicalSpace.thetaClosure`, `PaperLib.TopologicalSpace.thetaClosure_def`, `PaperLib.TopologicalSpace.mem_thetaClosure_iff`, `PaperLib.TopologicalSpace.isClosed_thetaClosure`, `PaperLib.TopologicalSpace.subset_thetaClosure`, `PaperLib.TopologicalSpace.closure_subset_thetaClosure`, `PaperLib.TopologicalSpace.thetaClosure_mono`, `PaperLib.TopologicalSpace.thetaClosure_empty`, `PaperLib.TopologicalSpace.thetaClosure_union`, `PaperLib.TopologicalSpace.isThetaClosed_iff_thetaClosure_eq`.
- `PaperLib.TopologicalSpace.thetaInterior`, `PaperLib.TopologicalSpace.thetaInterior_def`, `PaperLib.TopologicalSpace.mem_thetaInterior_iff`, `PaperLib.TopologicalSpace.isThetaOpen_thetaInterior`, `PaperLib.TopologicalSpace.thetaInterior_subset`, `PaperLib.TopologicalSpace.isThetaOpen_iff_thetaInterior_eq`.
- `PaperLib.TopologicalSpace.velickoThetaInterior`, `PaperLib.TopologicalSpace.velickoThetaInterior_def`, `PaperLib.TopologicalSpace.mem_velickoThetaInterior_iff`, `PaperLib.TopologicalSpace.velickoThetaInterior_subset`, `PaperLib.TopologicalSpace.thetaInterior_subset_velickoThetaInterior`, `PaperLib.TopologicalSpace.isThetaOpen_iff_velickoThetaInterior_eq`, `PaperLib.TopologicalSpace.compl_thetaClosure_eq_velickoThetaInterior_compl`.
- `PaperLib.TopologicalSpace.thetaTopology`, `PaperLib.TopologicalSpace.thetaTopology_def`, `PaperLib.TopologicalSpace.isOpen_thetaTopology_iff`, `PaperLib.TopologicalSpace.isClosed_thetaTopology_iff`, `PaperLib.TopologicalSpace.le_thetaTopology`, `PaperLib.TopologicalSpace.thetaTopology_eq_self`.
- `PaperLib.TopologicalSpace.t2Space_iff_forall_isCompact_isThetaClosed`.
- `PaperLib.TopologicalSpace.exists_nontrivial_thetaClosure_not_isThetaClosed`, `PaperLib.TopologicalSpace.exists_nontrivial_velickoThetaInterior_not_isThetaOpen`, `PaperLib.TopologicalSpace.exists_nontrivial_not_thetaTopology_eq_self`.

**Sources**: Engelking 1989, *General Topology*; [Veličko 1966](https://openalex.org/W3113091095), *H-closed topological spaces*; [Janković & Hamlett 1990](https://doi.org/10.2307/2324512), *New Topologies from Old via Ideals*


### Index-Ordered Topological Stratifications and Codimension Filtrations

`PaperLib.Topology.Sets.IndexStratification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sets/IndexStratification.lean) · 108 public theorems · 14 definitions · 995 lines

This module develops index-ordered topological stratifications on topological spaces and subsets, their dimension level and sublevel filtrations, codimension strata and tail filtrations, closedness of sublevel and tail unions over finite index sets, local closedness and relative openness of strata, thin (codimension-at-least-two) boundary decompositions, continuous preimage and coarsening functoriality, the bridge to and strict separation from `PaperLib.TopologicalSpace.IsFrontierStratification`, and Euclidean sharpness witnesses.

**Main declarations**

- `PaperLib.TopologicalSpace.IsIndexOrderedStratification`, `PaperLib.TopologicalSpace.IsSubsetIndexStratification`, `PaperLib.TopologicalSpace.isSubsetIndexStratification_univ_iff`, `PaperLib.TopologicalSpace.isSubsetIndexStratification_iff_of_isClosed`: index-ordered stratifications on ambient spaces and subsets, equivalence at `Set.univ`, and closed-subset frontier simplification.
- `PaperLib.TopologicalSpace.dimLevelUnion`, `PaperLib.TopologicalSpace.dimLeUnion`, `PaperLib.TopologicalSpace.codimStratum`, `PaperLib.TopologicalSpace.codimTailUnion`, `PaperLib.TopologicalSpace.dimLeUnion_sdiff_pred_eq`, `PaperLib.TopologicalSpace.codimTailUnion_sdiff_succ_eq`: dimension level/sublevel unions, codimension strata/tail filtrations, and stepwise differences.
- `PaperLib.TopologicalSpace.closure_stratum_subset_dimLeUnion`, `PaperLib.TopologicalSpace.disjoint_closure_of_le_of_ne`, `PaperLib.TopologicalSpace.isClosed_dimLeUnion`, `PaperLib.TopologicalSpace.isClosed_codimTailUnion`, `PaperLib.TopologicalSpace.isOpen_topStratum`, `PaperLib.TopologicalSpace.isLocallyClosed_stratum`, `PaperLib.TopologicalSpace.isOpen_preimage_dimLeUnion_stratum`, `PaperLib.TopologicalSpace.isOpen_preimage_dimLevelUnion_stratum`, `PaperLib.TopologicalSpace.compl_topStratum_eq_codimTailUnion_two`: closure bounds, closed filtrations, openness of the top stratum, local closedness and subspace openness of strata, and thin codimension-at-least-two boundary complement identities.
- `PaperLib.TopologicalSpace.IsIndexOrderedStratification.preimage`, `PaperLib.TopologicalSpace.reindexStrata`, `PaperLib.TopologicalSpace.isIndexOrderedStratification_reindexStrata`, `PaperLib.TopologicalSpace.IsFrontierStratification.isIndexOrderedStratification`, `PaperLib.TopologicalSpace.unitIntervalComplStrata`, `PaperLib.TopologicalSpace.isIndexOrderedStratification_unitIntervalComplStrata`, `PaperLib.TopologicalSpace.not_isFrontierStratification_unitIntervalComplStrata`: continuous preimages, index-respecting coarsenings, comparison with `IsFrontierStratification`, and Euclidean witnesses (`puncturedPlaneStrata` and `harmonicSingletonStrata`).

**Sources**: [Goresky & MacPherson 1988](https://doi.org/10.1007/978-3-642-71714-7), *Stratified Morse Theory*; [Pflaum 2001](https://doi.org/10.1007/b82799), *Analytic and Geometric Study of Stratified Spaces*; Engelking 1989, *General Topology*; [Whitney 1965](https://doi.org/10.2307/1970400), *Tangents to an Analytic Variety*


### Kuratowski Interior Operators and the Interior-Topology Correspondence

`PaperLib.Topology.Sets.KuratowskiInterior` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sets/KuratowskiInterior.lean) · 48 public theorems · 6 definitions · 527 lines

Under standard Lean axioms, this module develops Kuratowski interior operators on the power set $\mathcal{P}(X)$ of an arbitrary type $X$, establishes complement duality (`PaperLib.TopologicalSpace.dualSetOp`) with Kuratowski closure operators (`TopologicalSpace.IsKuratowskiClosureOp`), constructs the induced topology of $\iota$-open sets (`PaperLib.TopologicalSpace.kuratowskiInteriorTopology`), proves Kuratowski's interior recovery and order isomorphism with `(TopologicalSpace X)ᵒᵈ`, and provides `[Nontrivial]` separation witnesses on $\mathbb{R}$ and $\mathbb{Z}$.

**Main definitions**

- `PaperLib.TopologicalSpace.IsKuratowskiInteriorOp`: Kuratowski interior operators ($\iota(X) = X$, $\iota(P) \subseteq P$, $\iota(\iota(P)) = \iota(P)$, $\iota(P \cap Q) = \iota(P) \cap \iota(Q)$) on `Set X`.
- `PaperLib.TopologicalSpace.dualSetOp`: complement duality $f^\#(s) := (f(s^c))^c$ on `Set X → Set X`.
- `PaperLib.TopologicalSpace.kuratowskiInteriorTopology`: topology of $\iota$-open sets $\{s \subseteq X \mid \iota(s) = s\}$.
- `PaperLib.TopologicalSpace.kuratowskiInteriorOrderIso`, `PaperLib.TopologicalSpace.kuratowskiInteriorClosureOrderIso`: order isomorphisms between Kuratowski interior operators on $X$ ordered pointwise by inclusion, `(TopologicalSpace X)ᵒᵈ`, and `{γ : Set X → Set X // TopologicalSpace.IsKuratowskiClosureOp γ}ᵒᵈ`.

**Main results**

- `PaperLib.TopologicalSpace.IsKuratowskiInteriorOp.mono`, `PaperLib.TopologicalSpace.IsKuratowskiInteriorOp.biInter_finset`, `PaperLib.TopologicalSpace.IsKuratowskiInteriorOp.iInter_of_finite`, `PaperLib.TopologicalSpace.isKuratowskiInteriorOp_interior`, `PaperLib.TopologicalSpace.isKuratowskiInteriorOp_id`: monotonicity, finite-intersection preservation, interior-maximality equivalences, and instances for topological `interior` and `id`.
- `PaperLib.TopologicalSpace.isKuratowskiClosureOp_dualSetOp_iff`, `PaperLib.TopologicalSpace.isKuratowskiInteriorOp_dualSetOp_iff`: complement duality between Kuratowski interior and closure operators.
- `PaperLib.TopologicalSpace.kuratowskiInteriorTopology_eq_cechClosureTopology`, `PaperLib.TopologicalSpace.interior_kuratowskiInteriorTopology_eq`, `PaperLib.TopologicalSpace.kuratowskiInteriorTopology_interior`: compatibility with `TopologicalSpace.cechClosureTopology` and interior-topology recovery identities.
- `PaperLib.TopologicalSpace.exists_nontrivial_isKuratowskiInteriorOp`, `PaperLib.TopologicalSpace.exists_nontrivial_not_isKuratowskiInteriorOp`: non-degenerate separation witnesses on `ℝ` and `ℤ`.

**Literature-linked results**

- *theorem, exact match* — Complement duality between Kuratowski interior and closure operators and mutual inversion between interior operators and topologies on X. (3 declarations; Engelking 1989; Bourbaki 1966)

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*


### Lax Colimit Forests, Upward-Cone Bases, and Sierpiński Evaluation Embeddings

`PaperLib.Topology.Sets.LaxColimitForest` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sets/LaxColimitForest.lean) · 28 public theorems · 7 definitions · 505 lines

This module develops multi-step transition maps $\pi_{nm} : Y_n \to Y_m$ ($m \le n$) for countable projective towers $\pi_n : Y_{n+1} \to Y_n$, the projective limit $Y_\omega$ of compatible threads, the lax colimit forest $Y_{\le \omega} := (\sum_{n \in \mathbb{N}} Y_n) \oplus Y_\omega$ equipped with the topology generated by upward cones $\Uparrow U$, the topological basis theorem for upward cones when each bonding map $\pi_n$ is continuous, $T_0$ separation of $Y_{\le \omega}$, and the canonical evaluation embedding $\mathrm{ev}_B : Y_{\le \omega} \to (\mathbb{N} \to \mathbb{S}^{\mathbb{N}})$ (modeled on `ℕ → (ℕ → Prop)`) along countable open bases with $B_m(0) = Y_m$.

**Main declarations**

- `TopologicalSpace.laxColimitProj`, `TopologicalSpace.LaxColimitOmega`, `TopologicalSpace.LaxColimitForest`, `TopologicalSpace.laxColimitUp`, `TopologicalSpace.instTopologicalSpaceLaxColimitForest`: multi-step transitions $\pi_{nm}$, projective limit $Y_\omega$, lax colimit forest $Y_{\le \omega}$, upward cones $\Uparrow U$, and the lax colimit topology.
- `TopologicalSpace.isTopologicalBasis_laxColimitUp`, `TopologicalSpace.laxColimitEval`, `TopologicalSpace.isEmbedding_laxColimitEval`, `TopologicalSpace.instT0SpaceLaxColimitForest`, `TopologicalSpace.exists_isEmbedding_laxColimitEval`: upward-cone topological basis theorem, basis evaluation map into `ℕ → (ℕ → Prop)`, topological embedding theorem, $T_0$ separation, and countable-basis existence corollary for second-countable $T_0$ levels.

**Literature-linked results**

- *theorem, close match* — Topological basis property of upward cones on lax colimit forests and topological embedding into the countable Sierpiński power along countable open bases. (3 declarations; de Brecht 2013; Goubault-Larrecq 2013)

**Sources**: [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A compendium of continuous lattices*; [de Brecht 2013](https://doi.org/10.1016/j.apal.2012.11.001), *Quasi-Polish spaces*


### Locally Closed Partitions and Constructibility Characterizations

`PaperLib.Topology.Sets.LocallyClosedPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sets/LocallyClosedPartition.lean) · 29 public theorems · 7 definitions · 433 lines

This module develops unindexed locally closed set-theoretic partitions (`TopologicalSpace.LocallyClosedPartition`) on arbitrary topological spaces, building on `PaperLib.Topology.Sets.Constructible`:

1. **Locally closed partitions and refinements**: `TopologicalSpace.LocallyClosedPartition`, the trivial coarse partition (`LocallyClosedPartition.trivial`), binary locally closed partitions (`LocallyClosedPartition.ofLocallyClosedPair`), the refinement preorder (`LocallyClosedPartition.Refines`), and binary common refinements (`LocallyClosedPartition.commonRefinement`) preserving finiteness.
2. **Boolean algebra of unions of strata and frontier regularity**: `LocallyClosedPartition.IsUnionOfStrata` (closed under complements, unions, intersections, set differences, and refinement) and `LocallyClosedPartition.IsFrontierRegular`, with examples on $\mathbb{R}$ showing that frontier regularity is neither vacuous nor automatic.
3. **Unconditional and Noetherian constructibility characterizations**: equivalence on every topological space $X$ between `Topology.IsTopConstructible Z` and realizing $Z$ as a union of strata of a finite locally closed partition of $X$ (`TopologicalSpace.isTopConstructible_iff_exists_finite_partition`), simultaneous adapted finite partitions for finite families, and specializations to `Topology.IsConstructible` on `NoetherianSpace`.

**Main declarations**

- `TopologicalSpace.LocallyClosedPartition`, `TopologicalSpace.LocallyClosedPartition.trivial`, `TopologicalSpace.LocallyClosedPartition.ofLocallyClosedPair`, `TopologicalSpace.LocallyClosedPartition.commonRefinement`: locally closed partitions of $X$, coarse and binary partitions, and binary common refinements.
- `TopologicalSpace.LocallyClosedPartition.Refines`, `TopologicalSpace.LocallyClosedPartition.IsUnionOfStrata`, `TopologicalSpace.LocallyClosedPartition.IsFrontierRegular`: refinement preorder, Boolean closure of unions of strata, and the frontier-closure regularity condition.
- `TopologicalSpace.isTopConstructible_iff_exists_finite_partition`, `TopologicalSpace.exists_finite_partition_adapted_topConstructible`, `TopologicalSpace.isConstructible_iff_exists_finite_partition`, `TopologicalSpace.exists_finite_partition_adapted`: unconditional partition characterization of `Topology.IsTopConstructible` on arbitrary topological spaces, its simultaneous finite-family version, and `NoetherianSpace` corollaries for `Topology.IsConstructible`.

**Literature-linked results**

- *theorem, close match* — Characterization of constructible subsets and finite families of constructible subsets via finite adapted locally closed partitions. (3 declarations; Bourbaki 1966; Hartshorne 1977)

**Sources**: [Goresky & MacPherson 1988](https://doi.org/10.1007/978-3-642-71714-7), *Stratified Morse Theory*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Lower Powerspaces, Quasi-Polish Spaces, and Posite Cover Presentations

`PaperLib.Topology.Sets.LowerPowerspace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sets/LowerPowerspace.lean) · 98 public theorems · 18 definitions · 1,156 lines

This module develops the lower powerspace $\mathcal{F}(X)$ of closed subsets of a topological space $X$ with the lower Vietoris topology, Sierpiński-cube embeddings and $\boldsymbol{\Pi}^0_2$ subsets in de Brecht's theory of quasi-Polish spaces, countable posite cover presentations, open-cover co-ideals, $\triangleright$-prime filters, the Baire property of quasi-Polish spaces, and quasi-Polishness of $\mathcal{F}(X)$.

**Main declarations**

- `TopologicalSpace.LowerPowerspace`, `TopologicalSpace.LowerPowerspace.orderIsoCloseds`, `TopologicalSpace.LowerPowerspace.diamond`, `TopologicalSpace.LowerPowerspace.map`, `TopologicalSpace.LowerPowerspace.basisEval`: lower powerspace $\mathcal{F}(X)$, complete lattice, lower Vietoris topology, specialization, compactness, pushforward, and basis embedding.
- `TopologicalSpace.sierpinskiCylinder`, `TopologicalSpace.sierpinskiEval`, `TopologicalSpace.IsPi0Two`, `TopologicalSpace.IsQuasiPolishSpace`: finite cylinders and basis evaluation into `ℕ → Prop`, $\boldsymbol{\Pi}^0_2$ subsets, Scott continuous extension, and quasi-Polish spaces with subspace and product closure.
- `TopologicalSpace.IsPositeCover`, `TopologicalSpace.IsOpenCoverCoideal`, `TopologicalSpace.IsPositePrimeFilter`, `TopologicalSpace.positeCoverSet`, `TopologicalSpace.IsQuasiPolishSpace.baireSpace`, `TopologicalSpace.IsQuasiPolishSpace.exists_isPositeCover`: posite cover presentations, co-ideals, $\triangleright$-prime filters, chain convergence, Baire property, and characterizing presentations.
- `TopologicalSpace.LowerPowerspace.equivOpenCoverCoideal`, `TopologicalSpace.equivPositePrimeFilter`, `TopologicalSpace.LowerPowerspace.instIsQuasiPolishSpace`: bijections with open-cover co-ideals and $\triangleright$-prime filters, and quasi-Polishness of `LowerPowerspace X`.

**Literature-linked results**

- *theorem, exact match* — de Brecht's (2013) characterization of quasi-Polish spaces as Π^0_2 subspaces of the Sierpiński cube, Sierpiński-cube basis embedding of the lower powerspace ℱ(X), and countable posite-cover prime-filter representation. (5 declarations; de Brecht 2013; Goubault-Larrecq 2013)

**Sources**: [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A compendium of continuous lattices*; Vickers 1989, *Topology via Logic*; [de Brecht 2013](https://doi.org/10.1016/j.apal.2012.11.001), *Quasi-Polish spaces*


### Rectangular Subsets and Product Open Coverings

`PaperLib.Topology.Sets.ProductCovering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sets/ProductCovering.lean) · 79 public theorems · 3 definitions · 852 lines

This module develops rectangular subsets of binary Cartesian products (characterized by coordinate recombination and projection factorization), their intersection, equivalence, swap, and topological closure stability, and generic-fiber closure descent; introduces indexed and binary product open coverings (`PaperLib.Topology.Sets.IsCoveredByProductOpens` and `PaperLib.Topology.Sets.IsCoveredByBinaryProductOpens`) together with their union characterizations, homeomorphism invariance, equivalence with product-topology openness over finite index types, and strict separation over infinite index types; and establishes open/closed/closure identities and `[Nontrivial]` positive and negative witnesses on the two-point Sierpiński space `Topology.upper Bool`.

**Main definitions**

- `PaperLib.Topology.Sets.IsRectangular`: rectangular subsets of `X₁ × X₂` closed under coordinate recombination.
- `PaperLib.Topology.Sets.IsCoveredByProductOpens`: subsets of $\prod_{i \in \iota} X_i$ covered by indexed open boxes $\prod_{i \in \iota} V_i$.
- `PaperLib.Topology.Sets.IsCoveredByBinaryProductOpens`: subsets of $X_1 \times X_2$ covered by binary open rectangles $V_1 \times V_2$.

**Main results**

- `PaperLib.Topology.Sets.eq_fst_prod_snd_iff_isRectangular`, `PaperLib.Topology.Sets.IsRectangular.inter`, `PaperLib.Topology.Sets.isRectangular_iInter`, `PaperLib.Topology.Sets.isRectangular_sInter`, `PaperLib.Topology.Sets.isRectangular_preimage_swap_iff`, `PaperLib.Topology.Sets.isRectangular_image_swap_iff`, `PaperLib.Topology.Sets.isRectangular_preimage_prodMap_equiv_iff`, `PaperLib.Topology.Sets.isRectangular_preimage_prodCongr_iff`, `PaperLib.Topology.Sets.IsRectangular.closure`, `PaperLib.Topology.Sets.eq_prod_of_isClosed_of_subset_closure_singleton`, `PaperLib.Topology.Sets.isRectangular_of_isClosed_of_subset_closure_singleton`: projection factorization, lattice/equivalence/closure invariance, and generic-fiber closure descent for rectangular subsets.
- `PaperLib.Topology.Sets.isCoveredByProductOpens_iff_isOpen`, `PaperLib.Topology.Sets.IsCoveredByProductOpens.isOpen`, `PaperLib.Topology.Sets.isCoveredByProductOpens_preimage_piCongrRight_iff`, `PaperLib.Topology.Sets.biUnion_productOpens_eq_iff_isCoveredByProductOpens`: union characterization, factorwise homeomorphism invariance, and finite-index equivalence with product-topology openness.
- `PaperLib.Topology.Sets.isCoveredByBinaryProductOpens_iff_isOpen`, `PaperLib.Topology.Sets.IsCoveredByBinaryProductOpens.isOpen`, `PaperLib.Topology.Sets.isCoveredByBinaryProductOpens_preimage_prodMap_homeomorph_iff`, `PaperLib.Topology.Sets.isCoveredByBinaryProductOpens_preimage_prodCongr_iff`, `PaperLib.Topology.Sets.isCoveredByBinaryProductOpens_preimage_swap_iff`, `PaperLib.Topology.Sets.isCoveredByBinaryProductOpens_preimage_prodComm_iff`, `PaperLib.Topology.Sets.biUnion_binaryProductOpens_eq_iff_isCoveredByBinaryProductOpens`, `PaperLib.Topology.Sets.isCoveredByBinaryProductOpens_compl_prod_of_isClosed`: equivalence of binary product open coverings with product openness, homeomorphism/swap invariance, and complements of closed rectangles.
- `PaperLib.Topology.Sets.upper_bool_eq_generateFrom`, `PaperLib.Topology.Sets.isOpen_singleton_true_upper`, `PaperLib.Topology.Sets.mem_true_of_isOpen_upper`, `PaperLib.Topology.Sets.isClosed_singleton_false_upper`, `PaperLib.Topology.Sets.closure_singleton_true_upper`, `PaperLib.Topology.Sets.not_isOpen_univ_pi_const_of_infinite`, `PaperLib.Topology.Sets.isCoveredByProductOpens_and_not_isOpen_pi_nat_upper`, `PaperLib.Topology.Sets.exists_infinite_isCoveredByProductOpens_and_not_isOpen`: Sierpiński topology `Topology.upper Bool` and infinite-index strictness showing necessity of `[Finite ι]` in `PaperLib.Topology.Sets.isCoveredByProductOpens_iff_isOpen`.
- `PaperLib.Topology.Sets.exists_nontrivial_isRectangular`, `PaperLib.Topology.Sets.exists_nontrivial_not_isRectangular`, `PaperLib.Topology.Sets.exists_nontrivial_closure_singleton_isRectangular`, `PaperLib.Topology.Sets.exists_nontrivial_isCoveredByProductOpens`, `PaperLib.Topology.Sets.exists_nontrivial_not_isCoveredByProductOpens`, `PaperLib.Topology.Sets.exists_nontrivial_isCoveredByBinaryProductOpens`, `PaperLib.Topology.Sets.exists_nontrivial_not_isCoveredByBinaryProductOpens`: `[Nontrivial]` positive and negative separation witnesses.

**Sources**: [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; Engelking 1989, *General Topology*; Munkres 2000, *Topology*


### Regular Closed Subsets and Their Complete Boolean Algebra

`PaperLib.Topology.Sets.RegularClosed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sets/RegularClosed.lean) · 56 public theorems · 6 definitions · 557 lines

This module develops regular closed subsets of an arbitrary topological space $X$ (`TopologicalSpace.IsRegularClosed`) and the bundled complete Boolean algebra of regular closed subsets (`TopologicalSpace.RegularCloseds X`), complementing `Mathlib.Topology.Sets.Closeds`, `Mathlib.Topology.Sets.Opens`, and `Mathlib.Order.Heyting.Regular`:

1. **Regular closed subsets**: `TopologicalSpace.IsRegularClosed s` ($\overline{\mathrm{int}(s)} = s$), closedness, stability under $\emptyset$, $X$, clopen subsets, discrete spaces, finite unions, closures of open sets, closures of interiors, closures of complements of closed sets, closures of arbitrary unions of regular closed sets, homeomorphism invariance, and Heyting regularity of `TopologicalSpace.Opens.interior s`.
2. **Bundled regular closed sets and regularization**: `TopologicalSpace.RegularCloseds X` with `SetLike`, `PartialOrder`, `CanLift`, `toCloseds`, and the regularization map `TopologicalSpace.RegularCloseds.ofClosureInterior`.
3. **Complete Boolean algebra and regular-open isomorphism**: explicit definitional `CompleteBooleanAlgebra (TopologicalSpace.RegularCloseds X)` with `⊥ = ∅`, `⊤ = Set.univ`, `U ⊔ V = U ∪ V`, `U ⊓ V = closure (interior (U ∩ V))`, `Uᶜ = closure Uᶜ`, `U \ V = U ⊓ Vᶜ`, `U ⇨ V = V ⊔ Uᶜ`, `sSup S = closure (⋃₀ ((↑) '' S))`, `sInf S = closure (interior (⋂₀ ((↑) '' S)))`, complete coercion lemmas, and the order isomorphism `TopologicalSpace.RegularCloseds.orderIsoRegularOpens` onto `Heyting.Regular (TopologicalSpace.Opens X)`.
4. **Non-vacuity and non-tautology witnesses**: Euclidean witnesses on `ℝ` (`[0, 1]` is regular closed, `{0}` is closed but not regular closed, `[0, 1] ∩ [1, 2] = {1}` whereas `[0, 1] ⊓ [1, 2] = ⊥` in `RegularCloseds ℝ`) and finite discrete witnesses on `Bool`.

**Main declarations**

- `TopologicalSpace.IsRegularClosed`: predicate `closure (interior s) = s` on `Set X`.
- `TopologicalSpace.isRegularClosed_iff`, `TopologicalSpace.IsRegularClosed.isClosed`, `TopologicalSpace.isRegularClosed_empty`, `TopologicalSpace.isRegularClosed_univ`, `TopologicalSpace.IsRegularClosed.union`, `TopologicalSpace.isRegularClosed_closure_of_isOpen`, `TopologicalSpace.isRegularClosed_closure_interior`, `TopologicalSpace.isRegularClosed_closure_compl`, `TopologicalSpace.isRegularClosed_closure_sUnion`, `TopologicalSpace.IsRegularClosed.isRegular_interior`.
- `TopologicalSpace.RegularCloseds`: bundled type of regular closed subsets of `X`, with `SetLike`, `PartialOrder`, `CanLift`, `TopologicalSpace.RegularCloseds.toCloseds`, and `TopologicalSpace.RegularCloseds.ofClosureInterior`.
- `TopologicalSpace.RegularCloseds.instCompleteBooleanAlgebra`: complete Boolean algebra structure on `RegularCloseds X` with explicit definitional lattice, complement, and infinitary operations.
- `TopologicalSpace.RegularCloseds.orderIsoRegularOpens`: order isomorphism `RegularCloseds X ≃o Heyting.Regular (Opens X)` sending `U ↦ interior U` and `V ↦ closure V`.
- `TopologicalSpace.isRegularClosed_Icc`, `TopologicalSpace.isRegularClosed_Icc_zero_one`, `TopologicalSpace.isClosed_singleton_not_isRegularClosed`, `TopologicalSpace.RegularCloseds.inf_Icc_zero_one_Icc_one_two`, `TopologicalSpace.isRegularClosed_bool`, `TopologicalSpace.RegularCloseds.exists_strict_bool`: `[Nontrivial]` witnesses on `ℝ` and `Bool`.

**Literature-linked results**

- *theorem, exact match* — Closure of regular closed sets under finite unions and closures of arbitrary unions, explicit Boolean meet cl(int(s ∩ t)) and complement cl(sᶜ) formulas in RegularCloseds X. (5 declarations; Stone 1937; Engelking 1989; Porter & Woods 1988)

**Sources**: Engelking 1989, *General Topology*; [Porter & Woods 1988](https://doi.org/10.1007/978-1-4612-3712-9), *Extensions and Absolutes of Hausdorff Spaces*; [Stone 1937](https://doi.org/10.1090/s0002-9947-1937-1501905-7), *Applications of the theory of Boolean rings to general topology*


### Complementary Components, Neighborhoods, and Interpolations

`PaperLib.Topology.Sets.SolidSets.Components` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sets/SolidSets/Components.lean) · 30 public theorems · 0 definitions · 952 lines

This module establishes the foundational point-set topological lemmas used throughout the theory of solid and semisolid sets on locally compact, Hausdorff, connected, locally connected spaces: compactness extraction for directed nets of closed and open sets, connectedness of closure-meeting unions and pairwise intersecting families, locally compact connected neighborhood bases and interpolation between compact and open sets (including finite disjoint unions of compact connected sets), separation and connectedness properties of complementary connected components of open or closed sets, finiteness of complementary components exiting a bounded open neighborhood, boundedness of the union of all bounded complementary components, persistence and finiteness of unbounded complementary components, and compactness/openness properties of the compact-open complementary component intersection set.

**Main results**

- `PaperLib.TopologicalSpace.exists_ge_subset_isOpen_of_antitone_isClosed`, `PaperLib.TopologicalSpace.exists_ge_subset_of_monotone_isOpen`: directed-net compactness principles for downward-directed nets of closed sets and upward-directed nets of open sets.
- `PaperLib.TopologicalSpace.isPreconnected_union_of_nonempty_closure_inter`, `PaperLib.TopologicalSpace.isConnected_union_of_nonempty_closure_inter`, `PaperLib.TopologicalSpace.exists_isBoundedOpen_isConnected_mem_nhds`, `PaperLib.TopologicalSpace.disjoint_closure_of_pairwiseDisjoint_isOpen`, `PaperLib.TopologicalSpace.disjoint_closure_connectedComponentIn_of_isOpen`, `PaperLib.TopologicalSpace.isPreconnected_iUnion_of_pairwise_inter_nonempty`, `PaperLib.TopologicalSpace.isPreconnected_union_sUnion_of_inter_nonempty`: closure-meeting unions, bounded open connected local bases, closure disjointness of disjoint open families and open components, and union connectedness criteria.
- `PaperLib.TopologicalSpace.exists_isBoundedOpen_isConnected_pair_mem`, `PaperLib.TopologicalSpace.exists_isBoundedOpen_between_isCompact_isOpen`, `PaperLib.TopologicalSpace.exists_isBoundedOpen_isCompact_connected_between`, `PaperLib.TopologicalSpace.exists_isBoundedOpen_isConnected_between`, `PaperLib.TopologicalSpace.exists_isFiniteCompactConnected_between`: pairwise bounded connected enclosures and interpolation by bounded open, compact connected, and finite compact-connected sets.
- `PaperLib.TopologicalSpace.isClosed_of_mem_complComponents_of_isOpen`, `PaperLib.TopologicalSpace.closure_inter_nonempty_of_mem_complComponents_of_isOpen`, `PaperLib.TopologicalSpace.isOpen_of_mem_complComponents_of_isClosed`, `PaperLib.TopologicalSpace.inter_closure_nonempty_of_mem_complComponents_of_isClosed`, `PaperLib.TopologicalSpace.isPreconnected_union_sUnion_complComponents`, `PaperLib.TopologicalSpace.isConnected_of_mem_complComponents`, `PaperLib.TopologicalSpace.isPreconnected_compl_of_mem_complComponents`: topological and connectedness properties of complementary components of open or closed sets.
- `PaperLib.TopologicalSpace.finite_complComponents_not_subset_of_isBoundedOpen`, `PaperLib.TopologicalSpace.isBoundedOpen_sUnion_boundedComplComponents`, `PaperLib.TopologicalSpace.exists_mem_unboundedComplComponents_superset`, `PaperLib.TopologicalSpace.exists_mem_unboundedComplComponents_subset`, `PaperLib.TopologicalSpace.finite_unboundedComplComponents`, `PaperLib.TopologicalSpace.isCompact_and_isOpen_union_sUnion_boundedComplComponents_inter`: finiteness of exiting complementary components, bounded openness of the bounded-component union, inclusion and finiteness of unbounded complementary components, and the compact-open component intersection set.
- Domain-authentic witnesses on $\mathbb{R}$: `PaperLib.TopologicalSpace.unboundedComplComponents_Icc_real`, `PaperLib.TopologicalSpace.natCard_unboundedComplComponents_Icc_real`, `PaperLib.TopologicalSpace.exists_nonempty_compact_open_component_inter_real`.

**Sources**: [Whyburn 1942](https://doi.org/10.1090/coll/028), *Analytic Topology*; Engelking 1989, *General Topology*; [Aarnes 1991](https://doi.org/10.1016/0001-8708(91)90035-6), *Quasi-states and quasi-measures*


### Component Decompositions of Solid and Semisolid Sets

`PaperLib.Topology.Sets.SolidSets.Decomp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sets/SolidSets/Decomp.lean) · 19 public theorems · 0 definitions · 1,448 lines

Component decomposition and finiteness theorems for bounded open solid and semisolid sets after removing compact solid or finitely many compact connected subsets, plus the solid-or-hull-covering dichotomy in noncompact spaces.

**Main results**

- `PaperLib.TopologicalSpace.IsSolid.isSemisolid`, `PaperLib.TopologicalSpace.isBoundedOpen_and_isSemisolid_sdiff_of_isPreconnected`, `PaperLib.TopologicalSpace.decomp_open_solid_sdiff_compact_solid_of_not_isPreconnected`, `PaperLib.TopologicalSpace.exists_finset_decomp_open_solid_sdiff_of_not_isPreconnected`, `PaperLib.TopologicalSpace.decomp_open_semisolid_sdiff_compact_solid`, `PaperLib.TopologicalSpace.exists_finset_decomp_open_semisolid_sdiff`: bounded open solid/semisolid sets minus a compact solid subset.
- `PaperLib.TopologicalSpace.finite_nonempty_open_pieces_of_partition`, `PaperLib.TopologicalSpace.finite_open_pieces_of_partition`, `PaperLib.TopologicalSpace.finite_open_pieces_of_finset_partition`, `PaperLib.TopologicalSpace.finite_of_solid_partition_finite_compact`: finiteness of open connected pieces and solid partitions with finitely many compact pieces.
- `PaperLib.TopologicalSpace.decomp_open_solid_sdiff_compact_preconnected_components`, `PaperLib.TopologicalSpace.exists_decomp_open_solid_sdiff_of_not_isPreconnected_sdiff_solidHull`, `PaperLib.TopologicalSpace.exists_decomp_open_solid_sdiff_of_isPreconnected_sdiff_solidHull`, `PaperLib.TopologicalSpace.decomp_open_semisolid_sdiff_finset_compact_preconnected`: removing one or finitely many compact preconnected subsets.
- `PaperLib.TopologicalSpace.solid_or_hull_covering_dichotomy`, `PaperLib.TopologicalSpace.solid_or_hull_covering_exclusive`: dichotomy between a solid decomposition and a component whose solid hull covers the ambient bounded open solid set.
- Concrete witnesses on $\mathbb{R}$ and `OnePoint ℝ`: `PaperLib.TopologicalSpace.decomp_Ioo_sdiff_Icc_real`, `PaperLib.TopologicalSpace.isBoundedOpen_and_isSemisolid_onePoint_sdiff_Icc_real`, `PaperLib.TopologicalSpace.decomp_Ioo_sdiff_pair_Icc_real`.

**Sources**: [Whyburn 1942](https://doi.org/10.1090/coll/028), *Analytic Topology*; Engelking 1989, *General Topology*; [Aarnes 1991](https://doi.org/10.1016/0001-8708(91)90035-6), *Quasi-states and quasi-measures*


### Solid Sets, Semisolid Sets, Solid Hulls, and Complementary Components

`PaperLib.Topology.Sets.SolidSets.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sets/SolidSets/Defs.lean) · 98 public theorems · 10 definitions · 930 lines

This module defines the foundational topological families and operators used in the theory of solid sets and topological measures on compact and locally compact spaces: open-or-closed sets (`PaperLib.TopologicalSpace.IsOpenOrClosed`), bounded open sets (`PaperLib.TopologicalSpace.IsBoundedOpen`), open-or-compact sets (`PaperLib.TopologicalSpace.IsOpenOrCompact`), bounded and unbounded complementary connected components (`PaperLib.TopologicalSpace.boundedComplComponents`, `PaperLib.TopologicalSpace.unboundedComplComponents`, refining `TopologicalSpace.complComponents` from `PaperLib.Topology.Connected.TopologicalTree`), semisolid sets (`PaperLib.TopologicalSpace.IsSemisolid`), solid sets (`PaperLib.TopologicalSpace.IsSolid`), solid hulls (`PaperLib.TopologicalSpace.solidHull`), and finite unions of compact connected sets (`PaperLib.TopologicalSpace.IsFiniteCompactConnected`).

**Main definitions**

- `PaperLib.TopologicalSpace.IsOpenOrClosed`, `PaperLib.TopologicalSpace.IsBoundedOpen`, `PaperLib.TopologicalSpace.IsOpenOrCompact`, `PaperLib.TopologicalSpace.IsBoundedOpenOrCompact`: predicates for open-or-closed, relatively compact open, open-or-compact, and bounded-open-or-compact subsets.
- `PaperLib.TopologicalSpace.boundedComplComponents`, `PaperLib.TopologicalSpace.unboundedComplComponents`: partition of `TopologicalSpace.complComponents` into relatively compact and non-relatively-compact complementary components.
- `PaperLib.TopologicalSpace.IsSemisolid`, `PaperLib.TopologicalSpace.IsSolid`, `PaperLib.TopologicalSpace.solidHull`: semisolid sets, solid sets (covering both compact and noncompact ambient spaces), and the solid hull operator.
- `PaperLib.TopologicalSpace.IsFiniteCompactConnected`: compact subsets with finitely many connected components.

**Main results**

- `PaperLib.TopologicalSpace.isOpenOrClosed_iff`, `PaperLib.TopologicalSpace.isBoundedOpen_iff`, `PaperLib.TopologicalSpace.isOpenOrCompact_iff`, `PaperLib.TopologicalSpace.isBoundedOpenOrCompact_iff`, `PaperLib.TopologicalSpace.isBoundedOpenOrCompact_iff_isOpenOrClosed_and_isRelCompact`, `PaperLib.TopologicalSpace.isBoundedOpenOrCompact_iff_isOpenOrClosed`: characterizations and permanence properties of the base set families.
- `PaperLib.TopologicalSpace.solidHull_eq_filledHull`, `PaperLib.TopologicalSpace.solidHull_idempotent`, `PaperLib.TopologicalSpace.solidHull_eq_self_iff_isSolid`, `PaperLib.TopologicalSpace.solidHull_eq_union_sUnion_boundedComplComponents`: identification with `TauCeti.filledHull` under `Bornology.relativelyCompact X`, idempotence, solid fixed-point characterization, and complementary-component union decomposition.
- `PaperLib.TopologicalSpace.isFiniteCompactConnected_iff_exists_finset_isConnected`, `PaperLib.TopologicalSpace.isFiniteCompactConnected_iff_exists_finset`: equivalence of `IsFiniteCompactConnected` with finite pairwise-disjoint unions of compact connected or preconnected sets.
- Examples on $\mathbb{R}$: `PaperLib.TopologicalSpace.isSolid_Icc_real`, `PaperLib.TopologicalSpace.isBoundedOpen_Ioo_real`, `PaperLib.TopologicalSpace.not_isSolid_pair_real`, and `PaperLib.TopologicalSpace.isFiniteCompactConnected_pair_real`.
- All results in this module are proved under standard Lean axioms.

**Sources**: [Whyburn 1942](https://doi.org/10.1090/coll/028), *Analytic Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Aarnes 1991](https://doi.org/10.1016/0001-8708(91)90035-6), *Quasi-states and quasi-measures*


### Solid Sets, Solid Hulls, Open Subspaces, and One-Point Compactifications

`PaperLib.Topology.Sets.SolidSets.Hull` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sets/SolidSets/Hull.lean) · 27 public theorems · 0 definitions · 941 lines

This module develops solid hulls, solid and semisolid approximation, open subspace solidity transfer, and one-point compactification behavior for locally compact, Hausdorff, connected, locally connected spaces.

**Main definitions**

- `PaperLib.TopologicalSpace.instLocallyConnectedSpaceOnePoint`: scoped locally-connectedness instance on `OnePoint X` for locally compact, Hausdorff, connected, locally connected spaces.

**Main results**

- Semisolid bounded-component criterion and bounded component solidity/openness/compactness: `PaperLib.TopologicalSpace.isSemisolid_iff_finite_boundedComplComponents`, `PaperLib.TopologicalSpace.isSolid_of_mem_boundedComplComponents`, `PaperLib.TopologicalSpace.isBoundedOpen_of_mem_boundedComplComponents_of_isClosed`, `PaperLib.TopologicalSpace.isCompact_of_mem_boundedComplComponents_of_isOpen`.
- Solid hull permanence, frontier bounds, and trichotomy: `PaperLib.TopologicalSpace.isPreconnected_solidHull`, `PaperLib.TopologicalSpace.isSolid_solidHull`, `PaperLib.TopologicalSpace.isCompact_solidHull_of_isCompact`, `PaperLib.TopologicalSpace.isOpen_solidHull_of_isBoundedOpen`, `PaperLib.TopologicalSpace.isRelCompact_solidHull`, `PaperLib.TopologicalSpace.frontier_solidHull_subset_closure`, `PaperLib.TopologicalSpace.solidHull_disjoint_or_ssubset`.
- Solid and semisolid approximation: `PaperLib.TopologicalSpace.exists_isBoundedOpen_isCompact_isSolid_between_noncompact`, `PaperLib.TopologicalSpace.exists_isBoundedOpen_isSolid_closure_subset`, `PaperLib.TopologicalSpace.exists_isOpen_isClosed_isSolid_between_compact`, `PaperLib.TopologicalSpace.exists_isBoundedOpen_isCompact_isSemisolid_between`.
- Open subspace boundedness/solidity transfer and one-point compactification: `PaperLib.TopologicalSpace.isRelCompact_subtype_iff_closure_subset`, `PaperLib.TopologicalSpace.closure_inter_compl_nonempty_of_mem_complComponents_subtype`, `PaperLib.TopologicalSpace.isSolid_subtype_of_isSolid`, `PaperLib.TopologicalSpace.isSolid_of_isSolid_subtype`, `PaperLib.TopologicalSpace.isSolid_image_coe_onePoint`, `PaperLib.TopologicalSpace.locallyConnectedSpace_onePoint`.

**Sources**: [Whyburn 1942](https://doi.org/10.1090/coll/028), *Analytic Topology*; Engelking 1989, *General Topology*; [Aarnes 1991](https://doi.org/10.1016/0001-8708(91)90035-6), *Quasi-states and quasi-measures*


### Specialization Closure, Generization Closure, and Point Loci

`PaperLib.Topology.Sets.SpecializationClosure.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sets/SpecializationClosure/Defs.lean) · 104 public theorems · 5 definitions · 910 lines

This module develops the specialization closure operator on subsets of a topological space $X$, relates it to Mathlib's `StableUnderSpecialization`, `StableUnderGeneralization`, `nhdsKer`, `Specialization`, `SeparationQuotient`, and `AlexandrovDiscrete`, bridges pro-constructible closures from `TauCeti`, introduces point non-generization loci, and exhibits explicit non-$T_1$ and strict-closure witnesses.

**Main definitions**

- `PaperLib.TopologicalSpace.specializationClosure`: the specialization closure $\{y \in X \mid \exists x \in s,\, x \leadsto y\}$ of a subset $s \subseteq X$.
- `PaperLib.TopologicalSpace.specializationClosureOperator`: `PaperLib.TopologicalSpace.specializationClosure` bundled as a `ClosureOperator (Set X)` whose closed elements satisfy `StableUnderSpecialization`.
- `PaperLib.TopologicalSpace.generizationClosureOperator`: `nhdsKer` bundled as a `ClosureOperator (Set X)` whose closed elements satisfy `StableUnderGeneralization`.
- `PaperLib.TopologicalSpace.nonGenerizationLocus`: the point locus $\{y \in X \mid x \notin \overline{\{y\}}\}$ of points not specializing to $x$, together with point-separation identities on $T_0$ spaces.
- `PaperLib.TopologicalSpace.natRayTopology`: the non-$T_1$ topology on $\mathbb{N}$ generated by the ray $\{n \in \mathbb{N} \mid 1 \le n\}$.

**Main results**

- Closure-operator, product, finite, and pro-constructible identities: `PaperLib.TopologicalSpace.specializationClosure_eq_biUnion_closure_singleton`, `PaperLib.TopologicalSpace.StableUnderSpecialization.specializationClosure_eq`, `PaperLib.TopologicalSpace.TauCeti.IsProConstructible.closure_eq_specializationClosure`, `PaperLib.TopologicalSpace.StableUnderGeneralization.nhdsKer_eq`.
- Order, lattice, quotient, and Alexandrov stability characterizations: `PaperLib.TopologicalSpace.Specialization.isLowerSet_ofEquiv_preimage_iff`, `PaperLib.TopologicalSpace.SeparationQuotient.stableUnderSpecialization_preimage_mk_iff`, `PaperLib.TopologicalSpace.stableUnderSpecialization_iff_isClosed`, `PaperLib.TopologicalSpace.closure_singleton_sdiff_nonGenerizationLocus`.
- Nontriviality and strict-closure witnesses: `PaperLib.TopologicalSpace.exists_nonT1_stableUnderSpecialization` and `PaperLib.TopologicalSpace.exists_nontrivial_specializationClosure_ssubset_closure`.

**Sources**: [Dickmann, Schwartz & Tressl 2019](https://doi.org/10.1017/9781316543870), *Spectral Spaces*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Hochster 1969](https://doi.org/10.1090/s0002-9947-1969-0251026-x), *Prime ideal structure in commutative rings*


### Specialization-Maximal Points and Directed Covers in Noetherian Spaces

`PaperLib.Topology.Sets.SpecializationClosure.Noetherian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sets/SpecializationClosure/Noetherian.lean) · 12 public theorems · 0 definitions · 262 lines

Specialization-maximal points, stepwise extensions of specialization-stable subsets, irredundant finite generic-point decompositions of closed sets, and single-member reductions of upward-directed specialization-stable covers in Noetherian and quasi-sober Noetherian spaces.

**Main definitions**

- None (all results operate directly on `NoetherianSpace`, `QuasiSober`, `T0Space`, and `StableUnderSpecialization`).

**Main results**

- `PaperLib.TopologicalSpace.exists_inseparable_of_specializes_of_nonempty`: every nonempty subset of a Noetherian space contains an element maximal under specialization up to topological inseparability.
- `PaperLib.TopologicalSpace.exists_specializationMaximal_of_nonempty`: singleton-closure form of specialization-maximal point existence in a Noetherian $T_0$ space.
- `PaperLib.TopologicalSpace.exists_specializationMaximal_specializes_of_nonempty`: specialization-order form of specialization-maximal point existence in a Noetherian $T_0$ space.
- `PaperLib.TopologicalSpace.StableUnderSpecialization.union_inseparable_of_maximal`: adjoining the inseparability class of a complement-maximal point preserves stability under specialization.
- `PaperLib.TopologicalSpace.StableUnderSpecialization.union_singleton_of_maximal`: adjoining a complement-maximal point preserves stability under specialization.
- `PaperLib.TopologicalSpace.StableUnderSpecialization.exists_notMem_union_singleton_of_ne_univ`: every proper specialization-stable subset of a Noetherian $T_0$ space admits a strict one-point specialization-stable extension.
- `PaperLib.TopologicalSpace.exists_subset_of_subset_biUnion_closure_of_directed`: a subset contained in the closures of finitely many points covered by a nonempty upward-directed family of specialization-stable sets lies inside a single member of the family.
- `PaperLib.TopologicalSpace.exists_finset_antichain_closure_singleton_eq_of_isClosed`: every closed subset of a quasi-sober Noetherian space is the union of the closures of a finite specialization antichain of points in it.
- `PaperLib.TopologicalSpace.exists_finset_closure_singleton_eq_of_isClosed`: every closed subset of a quasi-sober Noetherian space is the union of the closures of finitely many of its points.
- `PaperLib.TopologicalSpace.exists_subset_of_isClosed_subset_iUnion_stableUnderSpecialization`: in a quasi-sober Noetherian space, any nonempty upward-directed indexed family of specialization-stable sets covering a closed set contains it in a single member.
- `exists_mem_subset_of_isClosed_subset_biUnion_stableUnderSpecialization` (in `PaperLib.TopologicalSpace`): set-indexed `DirectedOn` form of single-member containment for specialization-stable covers of closed sets in quasi-sober Noetherian spaces.
- `PaperLib.TopologicalSpace.exists_nontrivial_quasiSober_noetherianSpace_nonT1`: existence of a nontrivial quasi-sober Noetherian $T_0$ space that is not $T_1$.

**Sources**: Bourbaki 1989, *Commutative Algebra. Chapters 1–7*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Dickmann, Schwartz & Tressl 2019](https://doi.org/10.1017/9781316543870), *Spectral Spaces*


### Thomason Subsets of Topological Spaces

`PaperLib.Topology.Sets.SpecializationClosure.Thomason` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sets/SpecializationClosure/Thomason.lean) · 41 public theorems · 1 definitions · 576 lines

A subset $W \subseteq X$ of a topological space is a **Thomason subset** if it can be written as a union of closed subsets whose complements are quasi-compact, equivalently if its complement $W^c$ is an intersection of quasi-compact open subsets. Every Thomason subset is stable under specialization and open for the constructible topology (so its complement is pro-constructible).

**Main definitions**

- `PaperLib.TopologicalSpace.IsThomasonSubset`: predicate for unions of closed subsets with quasi-compact complements.

**Main results**

- `PaperLib.TopologicalSpace.isThomasonSubset_def`, `PaperLib.TopologicalSpace.isThomasonSubset_iff`, `PaperLib.TopologicalSpace.isThomasonSubset_iff_forall_mem`, `PaperLib.TopologicalSpace.isThomasonSubset_iff_compl_sInter_isOpen_isCompact`: characterizations of Thomason subsets.
- `PaperLib.TopologicalSpace.IsClosed.isThomasonSubset_of_isCompact_compl`, `PaperLib.TopologicalSpace.IsThomasonSubset.stableUnderSpecialization`, `PaperLib.TopologicalSpace.IsThomasonSubset.stableUnderGeneralization_compl`: basic bridges from closed subsets with quasi-compact complements and to specialization and generalization stability.
- `PaperLib.TopologicalSpace.isThomasonSubset_empty`, `PaperLib.TopologicalSpace.isThomasonSubset_univ`, `PaperLib.TopologicalSpace.IsThomasonSubset.union`, `PaperLib.TopologicalSpace.IsThomasonSubset.inter`, `PaperLib.TopologicalSpace.isThomasonSubset_sUnion`, `PaperLib.TopologicalSpace.isThomasonSubset_iUnion`, `PaperLib.TopologicalSpace.isThomasonSubset_biUnion`, `PaperLib.TopologicalSpace.Finset.isThomasonSubset_biInter`, `PaperLib.TopologicalSpace.Set.Finite.isThomasonSubset_biInter`: lattice closure in arbitrary topological spaces.
- `PaperLib.TopologicalSpace.IsThomasonSubset.preimage_of_isSpectralMap`, `PaperLib.TopologicalSpace.Homeomorph.isThomasonSubset_preimage_iff`, `PaperLib.TopologicalSpace.Homeomorph.isThomasonSubset_image_iff`: spectral preimage functoriality and homeomorphism invariance.
- `PaperLib.TopologicalSpace.IsThomasonSubset.isOpen_constructibleTopology`, `PaperLib.TopologicalSpace.IsThomasonSubset.isProConstructible_compl`, `PaperLib.TopologicalSpace.IsCompact.isThomasonSubset_of_stableUnderSpecialization`, `isThomasonSubset_iff_isProConstructible_compl_and_stableUnderSpecialization`, `isThomasonSubset_iff_isProConstructible_compl_and_stableUnderGeneralization_compl`, and `isThomasonSubset_iff_isOpen_constructibleTopology_and_stableUnderSpecialization` (constructible duality and spectral characterizations, in `PaperLib.TopologicalSpace`).
- `PaperLib.TopologicalSpace.IsThomasonSubset.nonempty_closed_isCompact_compl_subset`, `PaperLib.TopologicalSpace.IsThomasonSubset.directedOn_closed_isCompact_compl_subset`, `PaperLib.TopologicalSpace.IsThomasonSubset.eq_sUnion_closed_isCompact_compl_subset`, `TauCeti.IsProConstructible.exists_subset_of_subset_iUnion_isThomasonSubset`, `IsClosed.exists_subset_of_subset_iUnion_isThomasonSubset`, `TauCeti.IsProConstructible.exists_mem_subset_of_subset_biUnion_isThomasonSubset`, `IsClosed.exists_mem_subset_of_subset_biUnion_isThomasonSubset`, `TauCeti.IsProConstructible.exists_isClosed_isCompact_compl_subset_of_isThomasonSubset`, `IsClosed.exists_isClosed_isCompact_compl_subset_of_isThomasonSubset` (in `PaperLib.TopologicalSpace`): canonical directed presentations and directed Thomason covers of pro-constructible and closed subsets.
- `PaperLib.TopologicalSpace.isThomasonSubset_iff_stableUnderSpecialization`: Noetherian equivalence with stability under specialization.
- `PaperLib.TopologicalSpace.isThomasonSubset_singleton_zero_withUpperSetNat`, `PaperLib.TopologicalSpace.not_isThomasonSubset_singleton_one_withUpperSetNat`, `PaperLib.TopologicalSpace.exists_nontrivial_isThomasonSubset`, `PaperLib.TopologicalSpace.exists_nontrivial_not_isThomasonSubset`, `PaperLib.TopologicalSpace.not_isThomasonSubset_singleton_zero_nat`, `PaperLib.TopologicalSpace.exists_nontrivial_stableUnderSpecialization_and_not_isThomasonSubset`: nontrivial positive, negative, and separation witnesses.

**Sources**: [Dickmann, Schwartz & Tressl 2019](https://doi.org/10.1017/9781316543870), *Spectral Spaces*; [Thomason 1997](https://doi.org/10.1023/a:1017932514274), *The classification of triangulated subcategories*; [Hochster 1969](https://doi.org/10.1090/s0002-9947-1969-0251026-x), *Prime ideal structure in commutative rings*


### Locally Finite Stratifications and Constructible Unions of Strata

`PaperLib.Topology.Sets.Stratification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Sets/Stratification.lean) · 78 public theorems · 22 definitions · 1,063 lines

This module develops indexed locally finite stratifications satisfying the relative frontier condition (`Topology.IsStratification`, `Topology.Stratification`), stability operations on stratifications, and constructible unions of strata (`Topology.IsConstructibleUnion`) on arbitrary topological spaces, building on `PaperLib.Topology.Sets.Constructible`:

1. **Stratum combinators and locally finite stratifications**: `Topology.strataUnion`, elementary stratum combinators (`singletonStrata`, `emptyStrata`, `restrictStrata`, `extendComplStrata`, `piInterStrata`, `pullbackStrata`, `commonRefinementStrata`), `Topology.IsStratification`, `Topology.Stratification`, closed-target frontier unions, and frontier inclusion dichotomy.
2. **Stability operations**: restriction to unions of strata, open-complement extension of closed stratified subsets, finite indexed product intersections (with preconnected local-closure and closure-commuting criteria), continuous open-map pullbacks, and pairwise common refinements.
3. **Constructible unions and local openness dichotomy**: `Topology.IsConstructibleUnion`, compact and `NoetherianSpace` bridges to `Topology.IsTopConstructible` and `Topology.IsConstructible`, Boolean and adapted-pushforward operations, local openness dichotomy inside every nonempty open set, and Euclidean witnesses $\{0\}$ versus $\mathbb{Q}$ in $\mathbb{R}$.

**Main declarations**

- `Topology.strataUnion`, `Topology.IsStratification`, `Topology.Stratification`, `Topology.IsStratification.subset_closure_of_inter_nonempty`.
- `Topology.Stratification.restrictUnion`, `Topology.Stratification.extendCompl`, `Topology.Stratification.piInter`, `Topology.Stratification.piInterOfIsPreconnectedOfLocalClosure`, `Topology.Stratification.piInterOfClosureInter`, `Topology.Stratification.pullbackOfIsOpenMap`, `Topology.Stratification.commonRefinement`, `Topology.Stratification.commonRefinementOfClosureInter`.
- `Topology.IsConstructibleUnion`, `Topology.IsConstructibleUnion.isTopConstructible_of_compact`, `Topology.IsConstructibleUnion.isConstructible_of_compact`, `Topology.IsConstructibleUnion.isConstructible_of_noetherian`, `Topology.IsConstructibleUnion.compl`, `Topology.IsConstructibleUnion.image_of_adapted`, `Topology.IsConstructibleUnion.exists_nonempty_isOpen_subset_or_compl_of_isOpen`, `Topology.not_isConstructibleUnion_rat_range_real`.

**Literature-linked results**

- *theorem, close match* — Frontier inclusion dichotomy S_j ⊆ cl(S_i) when S_j ∩ cl(S_i) ≠ ∅, common refinement stability, reduction of constructible unions to finite constructibility on compact or Noetherian spaces, and Baire/open-dichotomy non-constructibility of ℚ in ℝ. (5 declarations; Goresky & MacPherson 1988; Pflaum 2001)

**Sources**: [Goresky & MacPherson 1988](https://doi.org/10.1007/978-3-642-71714-7), *Stratified Morse Theory*; [Pflaum 2001](https://doi.org/10.1007/b82799), *Analytic and Geometric Study of Stratified Spaces*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*


