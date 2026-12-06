# Convex Geometry

Area `PaperLib.Combinatorics.ConvexGeometry` of DeepMind's PaperLib: 9 modules, 320 public theorems, 67 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Affine` | 33 | Affine Convex Geometries and the Exchange Property |
| `Basic` | 57 | Finite Convex Geometries: Axioms, Convex Hulls, Subgeometries, and Isomorphisms |
| `ChoiceSpace` | 25 | Path-Independent Choice Spaces and Koshevoy Duality |
| `Defs` | 42 | Closure Spaces, Anti-Exchange Duality, Join-Irreducibles, and Down-Set Geometries |
| `Extreme` | 23 | Extreme Elements of Finite Convex Geometries |
| `JoinDimension` | 46 | Monotone Closure Spaces, Closure Joins, and Convex Dimension |
| `LatticeStructure` | 47 | Lattice Structure of Convex Geometries |
| `Ordinal` | 17 | Ordinal Convex Geometries |
| `ShapeHull` | 30 | Euclidean Shape Hulls, Containment Bridges, and Kincses's Ellipsoid Theorem |

### Affine Convex Geometries and the Exchange Property

`PaperLib.Combinatorics.ConvexGeometry.Affine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ConvexGeometry/Affine.lean) · 33 public theorems · 8 definitions · 1,025 lines

This module develops affinely embedded finite convex geometries (`ConvexGeometry.inducedAffine` and `ConvexGeometry.IsAffine`), their extreme-point and linear-functional separation characterizations, and the Levi–Sierksma exchange property (`ConvexGeometry.SatisfiesExchangeProperty`):

1. **Affinely induced geometries (`ConvexGeometry.inducedAffine`, `ConvexGeometry.IsAffine`)**: for any finite nonempty subset `S` of a real vector space `E`, `inducedAffine S` consists of the traces `Subtype.val ⁻¹' C` of convex sets `C ⊆ E`, equivalently `{G | Subtype.val ⁻¹' convexHull ℝ (Subtype.val '' G) = G}`. Transporting `Submodule.span ℝ S` to Euclidean space `EuclideanSpace ℝ (Fin d)` proves that `inducedAffine S` is an atomistic affine convex geometry (`ConvexGeometry.isConvexGeometry_inducedAffine`, `ConvexGeometry.isAffine_inducedAffine`) and that affine convex geometries are closed under subgeometries (`ConvexGeometry.IsAffine.subgeometry`).
2. **Extreme elements (`ConvexGeometry.extreme_inducedAffine_eq_extremePoints`, `ConvexGeometry.mem_extreme_inducedAffine_iff_exists_strongDual`)**: extreme elements of `A ⊆ S` in `inducedAffine S` coincide with the Euclidean extreme points of `convexHull ℝ (Subtype.val '' A)`, equivalently points strictly separated from `A \ {a}` by a continuous linear functional.
3. **Levi–Sierksma exchange property (`ConvexGeometry.SatisfiesExchangeProperty`)**: `p ∈ hull 𝒢 A → hull 𝒢 A ⊆ ⋃ a ∈ A, hull 𝒢 (insert p (A \ {a}))` holds for every affine convex geometry (`ConvexGeometry.IsAffine.satisfiesExchangeProperty`).
4. **Witnesses**:
- `ConvexGeometry.collinearFin3`: a concrete non-discrete 3-point collinear configuration in `EuclideanSpace ℝ (Fin 1)` satisfying `IsAffine`, `IsAtomistic`, and `(EP)` whose middle point lies in `hull` of the two endpoints and is not extreme.
- `ConvexGeometry.nonAffineAtomisticFin4`: the 4-element atomistic convex geometry `Set.univ \ {{0, 3}, {0, 1, 3}, {0, 2, 3}}` on `Fin 4`, failing `SatisfiesExchangeProperty` (hence failing `IsAffine`).

**Main declarations**

- `ConvexGeometry.inducedAffine`, `ConvexGeometry.inducedAffine_def`, `ConvexGeometry.mem_inducedAffine_iff`, `ConvexGeometry.mem_inducedAffine_iff_convexHull`, `ConvexGeometry.hull_inducedAffine`, `ConvexGeometry.isAtomistic_inducedAffine`, `ConvexGeometry.isConvexGeometry_inducedAffine`, `ConvexGeometry.isAffine_inducedAffine`: affinely induced set families and convex hull formula.
- `ConvexGeometry.IsAffine`, `ConvexGeometry.isAffine_def`, `ConvexGeometry.isAffine_iff`, `ConvexGeometry.IsIso.isAffine`, `ConvexGeometry.IsAffine.isConvexGeometry`, `ConvexGeometry.IsAffine.isAtomistic`, `ConvexGeometry.IsAffine.subgeometry`: affine convex geometries and heredity.
- `ConvexGeometry.extreme_inducedAffine_eq_extremePoints`, `ConvexGeometry.mem_extreme_inducedAffine_iff_exists_strongDual`: extreme points and dual functional separation.
- `ConvexGeometry.SatisfiesExchangeProperty`, `ConvexGeometry.satisfiesExchangeProperty_def`, `ConvexGeometry.satisfiesExchangeProperty_iff`, `ConvexGeometry.convexHull_exchange`, `ConvexGeometry.satisfiesExchangeProperty_inducedAffine`, `ConvexGeometry.IsAffine.satisfiesExchangeProperty`: Levi–Sierksma exchange property.
- `ConvexGeometry.collinearFin3`, `ConvexGeometry.nonAffineAtomisticFin4`, `ConvexGeometry.not_satisfiesExchangeProperty_nonAffineAtomisticFin4`, `ConvexGeometry.not_isAffine_nonAffineAtomisticFin4`: positive and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Convex-geometry axioms, atomicity, and exchange-property consequences for Euclidean point configurations, together with atomistic non-affine counterexamples. (33 declarations; Edelman & Jamison 1985; van de Vel 1993)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Edelman & Jamison 1985](https://doi.org/10.1007/bf00149365), *The theory of convex geometries*; [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*


### Finite Convex Geometries: Axioms, Convex Hulls, Subgeometries, and Isomorphisms

`PaperLib.Combinatorics.ConvexGeometry.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ConvexGeometry/Basic.lean) · 57 public theorems · 14 definitions · 692 lines

This module develops the axiomatic foundations of finite convex geometries following Edelman and Jamison (1985), modeled directly on `Set (Set X)` without proxy wrapper structs:

1. **Convex geometry axioms (`ConvexGeometry.IsConvexGeometry`)**: finiteness and nonemptiness of the ground set `X`, empty-set containment, closure under binary (hence arbitrary) intersection, and upgradability (`G ≠ Set.univ → ∃ x ∉ G, insert x G ∈ 𝒢`). Also defines atomisticity (`ConvexGeometry.IsAtomistic`).
2. **Convex hull operator (`ConvexGeometry.hull`)**: intersection of all convex supersets, bundled as a `ClosureOperator (Set X)` with fixed points equal to `𝒢`, together with the chain-slicing lemma and the **anti-exchange property** (`ConvexGeometry.IsConvexGeometry.anti_exchange`).
3. **Subgeometries (`ConvexGeometry.subgeometry`)**: the induced convex geometry on any nonempty subset `Y ⊆ Z`, with exact hull restriction `hull (subgeometry 𝒢 Y) A = Subtype.val ⁻¹' hull 𝒢 (Subtype.val '' A)`.
4. **Isomorphisms (`ConvexGeometry.Iso`, `ConvexGeometry.IsIso`)**: universe-polymorphic bijections preserving and reflecting convex sets, preserving `IsConvexGeometry`, `IsAtomistic`, and `hull`.
5. **Non-vacuity and sharpness witnesses on `Fin 2`**: `ConvexGeometry.chainFin2` (non-atomistic convex geometry), `ConvexGeometry.discreteFin2` (atomistic convex geometry), and `ConvexGeometry.nonConvexGeometryFin2` (satisfies empty-set and intersection closure yet fails upgradability).

**Main declarations**

- `ConvexGeometry.IsConvexGeometry`, `ConvexGeometry.isConvexGeometry_def`, `ConvexGeometry.isConvexGeometry_iff`, `ConvexGeometry.IsConvexGeometry.finite`, `ConvexGeometry.IsConvexGeometry.nonempty`, `ConvexGeometry.IsAtomistic`, `ConvexGeometry.isAtomistic_def`, `ConvexGeometry.isAtomistic_iff`: predicates and core API.
- `ConvexGeometry.hull`, `ConvexGeometry.hull_def`, `ConvexGeometry.subset_hull`, `ConvexGeometry.hull_mono`, `ConvexGeometry.IsConvexGeometry.hull_mem`, `ConvexGeometry.IsConvexGeometry.closureOperator`, `ConvexGeometry.IsConvexGeometry.anti_exchange`: convex hull closure operator and anti-exchange.
- `ConvexGeometry.subgeometry`, `ConvexGeometry.subgeometry_def`, `ConvexGeometry.mem_subgeometry_iff`, `ConvexGeometry.IsConvexGeometry.subgeometry`, `ConvexGeometry.hull_subgeometry`: induced subgeometries.
- `ConvexGeometry.Iso`, `ConvexGeometry.IsIso`, `ConvexGeometry.isIso_refl`, `ConvexGeometry.IsIso.symm`, `ConvexGeometry.IsIso.trans`, `ConvexGeometry.IsIso.isConvexGeometry`, `ConvexGeometry.IsIso.isAtomistic`: isomorphism API.
- `ConvexGeometry.chainFin2`, `ConvexGeometry.discreteFin2`, `ConvexGeometry.nonConvexGeometryFin2`: concrete positive, separation, and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Intersection stability, upward extension, closure-operator equivalence, subgeometry heredity, and isomorphism invariance of finite convex geometries. (57 declarations; Edelman & Jamison 1985)

**Sources**: [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*; [Edelman & Jamison 1985](https://doi.org/10.1007/bf00149365), *The theory of convex geometries*


### Path-Independent Choice Spaces and Koshevoy Duality

`PaperLib.Combinatorics.ConvexGeometry.ChoiceSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ConvexGeometry/ChoiceSpace.lean) · 25 public theorems · 6 definitions · 514 lines

This module formalizes Plott's path-independent choice spaces, the Aizerman–Malishevski (1981) equivalence with Chernoff contraction (`α`) and the Aizerman property, and Koshevoy's (1999) bijection between convex geometries and path-independent choice spaces on a finite nonempty ground set `X`:

1. **Choice correspondences (`ChoiceSpace.IsChoiceCorrespondence`)**, **path independence (`ChoiceSpace.IsPathIndependent`)**, **Chernoff (`α`) (`ChoiceSpace.SatisfiesChernoff`)**, and the **Aizerman property (`ChoiceSpace.SatisfiesAizerman`)**.
2. **Aizerman–Malishevski theorem (`ChoiceSpace.isPathIndependent_iff_chernoff_and_aizerman`)**: a choice correspondence is path independent if and only if it satisfies both Chernoff contraction and the Aizerman property.
3. **Koshevoy's theorem**:
- Every convex geometry induces a path-independent choice correspondence via `extreme 𝒢` (`ConvexGeometry.IsConvexGeometry.isPathIndependent_extreme`).
- Conversely, every path-independent choice correspondence `c` determines a unique convex geometry `ChoiceSpace.koshevoyGeometry c` (`{G | ∀ A, c A = c G → A ⊆ G}`) whose extreme operator equals `c` (`ChoiceSpace.extreme_koshevoyGeometry`, `ChoiceSpace.koshevoyGeometry_unique`), and `koshevoyGeometry (extreme 𝒢) = 𝒢` (`ConvexGeometry.koshevoyGeometry_extreme`).
4. **Sharpness and non-vacuity witnesses on `Fin 3`**: reconstructing `ConvexGeometry.veeWithRoofFin3` via `koshevoyGeometry`, and exhibiting a concrete cyclic tournament choice correspondence on `Fin 3` that fails path independence.

**Main declarations**

- `ChoiceSpace.IsChoiceCorrespondence`, `ChoiceSpace.IsPathIndependent`, `ChoiceSpace.SatisfiesChernoff`, `ChoiceSpace.SatisfiesAizerman`: choice-space predicates and API.
- `ChoiceSpace.isPathIndependent_iff_chernoff_and_aizerman`: Aizerman–Malishevski equivalence.
- `ChoiceSpace.koshevoyGeometry`, `ChoiceSpace.isConvexGeometry_koshevoyGeometry`, `ChoiceSpace.extreme_koshevoyGeometry`, `ChoiceSpace.koshevoyGeometry_unique`: Koshevoy duality.
- `ConvexGeometry.IsConvexGeometry.isChoiceCorrespondence_extreme`, `ConvexGeometry.IsConvexGeometry.isPathIndependent_extreme`, `ConvexGeometry.koshevoyGeometry_extreme`: convex-geometry bridge.
- `ChoiceSpace.condorcetCycleFin3`, `ChoiceSpace.isChoiceCorrespondence_condorcetCycleFin3`, `ChoiceSpace.not_isPathIndependent_condorcetCycleFin3`: separation witness on `Fin 3`.

**Literature-linked results**

- *theorem, close match* — Equivalence of path independence with Chernoff plus Aizerman axioms and Koshevoy duality between path-independent choice correspondences and finite convex geometries. (25 declarations; Koshevoy 1999; Plott 1973)

**Sources**: [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*; [Koshevoy 1999](https://doi.org/10.1016/s0165-4896(98)00044-4), *Choice functions and abstract convex geometries*; [Plott 1973](https://doi.org/10.2307/1914037), *Path Independence, Rationality, and Social Choice*; [Edelman & Jamison 1985](https://doi.org/10.1007/bf00149365), *The theory of convex geometries*


### Closure Spaces, Anti-Exchange Duality, Join-Irreducibles, and Down-Set Geometries

`PaperLib.Combinatorics.ConvexGeometry.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ConvexGeometry/Defs.lean) · 42 public theorems · 10 definitions · 593 lines

This module develops the duality between closure operators on `Set α` and closure spaces on `α`, equivalent characterizations of finite convex geometries (`ClosureOperator.IsConvexGeometry`, `Set.IsConvexGeometryFamily`, and one-point upward extensions `Set.HasUpwardExtension`), the complete lattice structure on `c.Closeds` (`ClosureOperator.instCompleteLatticeCloseds`), the canonical bijection `x ↦ c.toCloseds {x}` onto join-irreducible closed sets `{S : c.Closeds // SupIrred S}`, and the down-set convex geometry of a partially ordered set.

**Main declarations**

- **Closure spaces & finite duality**: `Set.IsClosureSpace`, `Set.isClosureSpace_def`, `Set.isClosureSpace_iff`, `ClosureOperator.closedSetFamily`, `ClosureOperator.isClosureSpace_closedSetFamily`, `ClosureOperator.convexityHull_closedSetFamily`, `Set.IsClosureSpace.closureOperator`, `ClosureOperator.equivClosureSpace`, `ClosureOperator.instCompleteLatticeCloseds`.
- **Equivalent convex geometry axioms**: `ClosureOperator.IsConvexGeometry`, `Set.HasUpwardExtension`, `ClosureOperator.isConvexGeometry_iff_isConvexGeometryFamily`, `Set.isConvexGeometryFamily_iff_hasUpwardExtension`, `ClosureOperator.isConvexGeometry_iff_hasUpwardExtension`.
- **Join-irreducible closed sets**: `ClosureOperator.IsConvexGeometry.supIrred_toCloseds_singleton`, `ClosureOperator.IsConvexGeometry.toCloseds_singleton_injective`, `ClosureOperator.IsConvexGeometry.equivSupIrredCloseds`.
- **Down-set convex geometries**: `Order.downClosure`, `Order.isClosed_downClosure_iff`, `Order.isConvexGeometry_downClosure`, `Order.downClosureClosedsOrderIsoLowerSet`, `Order.downClosureSupIrredOrderIso`.

**Literature-linked results**

- *theorem, close match* — Bijection between closure operators and intersection-closed families, anti-exchange equivalence, and order isomorphisms for poset down-set convex geometries. (42 declarations; Edelman & Jamison 1985; van de Vel 1993)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Edelman & Jamison 1985](https://doi.org/10.1007/bf00149365), *The theory of convex geometries*; [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*


### Extreme Elements of Finite Convex Geometries

`PaperLib.Combinatorics.ConvexGeometry.Extreme` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ConvexGeometry/Extreme.lean) · 23 public theorems · 2 definitions · 473 lines

This module develops the extreme-element operator `ConvexGeometry.extreme 𝒢 A` (`{a ∈ A | a ∉ hull 𝒢 (A \ {a})}`) on finite convex geometries, following Edelman–Jamison (1985), Monjardet–Raderanirina (2001), and Cantone–Doignon–Giarlotta–Watson (2021):

1. **Characterizations and nonemptiness**: every nonempty subset `A` has an extreme element (`ConvexGeometry.IsConvexGeometry.nonempty_extreme`), and for `a ∈ A` the conditions `a ∈ extreme 𝒢 A`, `hull 𝒢 (A \ {a}) ⊂ hull 𝒢 A`, and `∃ G ∈ 𝒢, A \ {a} ⊆ G ∧ a ∉ G` are equivalent (`ConvexGeometry.IsConvexGeometry.mem_extreme_tfae`).
2. **Edelman–Jamison structure lemmas**: for convex `G ∈ 𝒢`, extreme elements are precisely those whose removal leaves a convex set (`ConvexGeometry.IsConvexGeometry.mem_extreme_mem_iff`), `G = hull 𝒢 (extreme 𝒢 G)` (`ConvexGeometry.IsConvexGeometry.eq_hull_extreme_of_mem`), and deleting any subset of `extreme 𝒢 G` stays convex (`ConvexGeometry.IsConvexGeometry.sdiff_mem_of_subset_extreme`).
3. **Monjardet–Raderanirina identities**: `extreme 𝒢 (hull 𝒢 A) = extreme 𝒢 A` and `hull 𝒢 (extreme 𝒢 A) = hull 𝒢 A`.
4. **Contraction and absorption properties**: Chernoff contraction `A ⊆ B → A ∩ extreme 𝒢 B ⊆ extreme 𝒢 A` (`ConvexGeometry.IsConvexGeometry.extreme_anti`), Aizerman property, and extreme-union absorption (`ConvexGeometry.IsConvexGeometry.nonempty_extreme_union_inter`), together with a `Fin 3` counterexample (`ConvexGeometry.veeWithRoofFin3`) showing that inclusion `extreme 𝒢 A ∩ B ⊆ extreme 𝒢 (A ∪ B) ∩ B` fails in general.
5. **Subgeometry and isomorphism compatibility**: `ConvexGeometry.extreme_subgeometry` and `ConvexGeometry.Iso.image_extreme`.

**Main declarations**

- `ConvexGeometry.extreme`, `ConvexGeometry.extreme_def`, `ConvexGeometry.mem_extreme_iff`, `ConvexGeometry.IsConvexGeometry.nonempty_extreme`, `ConvexGeometry.IsConvexGeometry.mem_extreme_tfae`: definition, nonemptiness, and equivalences.
- `ConvexGeometry.IsConvexGeometry.mem_extreme_mem_iff`, `ConvexGeometry.IsConvexGeometry.eq_hull_extreme_of_mem`, `ConvexGeometry.IsConvexGeometry.sdiff_mem_of_subset_extreme`: Edelman–Jamison lemmas.
- `ConvexGeometry.IsConvexGeometry.extreme_hull`, `ConvexGeometry.IsConvexGeometry.hull_extreme`: Monjardet–Raderanirina identities.
- `ConvexGeometry.IsConvexGeometry.extreme_anti`, `ConvexGeometry.IsConvexGeometry.nonempty_extreme_union_inter`, `ConvexGeometry.IsConvexGeometry.extreme_aizerman`: contraction, absorption, and Aizerman.
- `ConvexGeometry.extreme_subgeometry`, `ConvexGeometry.Iso.image_extreme`: functoriality.
- `ConvexGeometry.veeWithRoofFin3`, `ConvexGeometry.not_extreme_inter_subset_extreme_union_veeWithRoofFin3`: sharpness witness on `Fin 3`.

**Literature-linked results**

- *theorem, close match* — Krein-Milman hull generation by extreme points, equivalent characterizations of extreme elements, and failure of naive intersection-union inclusion on three points. (23 declarations; Edelman & Jamison 1985)

**Sources**: [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*; [Edelman & Jamison 1985](https://doi.org/10.1007/bf00149365), *The theory of convex geometries*


### Monotone Closure Spaces, Closure Joins, and Convex Dimension

`PaperLib.Combinatorics.ConvexGeometry.JoinDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ConvexGeometry/JoinDimension.lean) · 46 public theorems · 11 definitions · 1,021 lines

Flags: 2 formalization caveats

This module develops monotone (chain) closure spaces (`Set.IsMonotoneClosureSpace`), their cardinality characterization `F.ncard = Nat.card α + 1` and canonical bijection with linear orders `LinearOrder α` (`Set.linearOrderEquivMonotoneConvexGeometry`), binary and finite indexed joins in the lattice of closure spaces (`Set.closureJoin`, `Set.closureJoinFam`), the **Edelman–Jamison join theorem** (`Set.IsConvexGeometryFamily.closureJoin`, `Set.IsConvexGeometryFamily.exists_eq_closureJoinFam_monotone`), and **convex dimension** (`Set.HasConvexDimAtMost`, `Set.convexDim`, `ClosureOperator.HasConvexDimAtMost`, `ClosureOperator.convexDim`), together with the general order-dimension lower bounds `Order.posetDim {S : c.Closeds // SupIrred S} ≤ c.convexDim` and `Order.orderDim {S : c.Closeds // SupIrred S} ≤ c.convexDim`.

**Main declarations**

- **Monotone closure spaces**: `Set.IsMonotoneClosureSpace`, `Set.IsMonotoneConvexGeometry`, `Set.IsMonotoneClosureSpace.isConvexGeometryFamily_iff_ncard_eq`, `Set.linearOrderLowerSetFamily`, `Set.isMonotoneConvexGeometry_linearOrderLowerSetFamily`, `Set.convexityHull_linearOrderLowerSetFamily`, `Set.linearOrderEquivMonotoneConvexGeometry`.
- **Closure joins**: `Set.closureJoin`, `Set.isClosureSpace_closureJoin`, `Set.closureJoin_least`, `Set.closureJoinFam`, `Set.isClosureSpace_closureJoinFam`, `Set.convexityHull_closureJoinFam`.
- **Edelman–Jamison join theorem**: `Set.IsConvexGeometryFamily.closureJoin`, `Set.IsConvexGeometryFamily.closureJoinFam`, `Set.IsConvexGeometryFamily.exists_monotoneConvexGeometry_mem`, `Set.IsConvexGeometryFamily.exists_eq_closureJoinFam_monotone`.
- **Convex dimension**: `Set.HasConvexDimAtMost`, `Set.convexDim`, `ClosureOperator.HasConvexDimAtMost`, `ClosureOperator.convexDim`, `ClosureOperator.hasConvexDimAtMost_iff_exists_linearOrder`, `ClosureOperator.IsConvexGeometry.posetDim_supIrred_le_convexDim`, `ClosureOperator.IsConvexGeometry.orderDim_supIrred_le_convexDim`.

**Literature-linked results**

- *theorem, close match* — Bijection between monotone convex geometries and linear orders, realization of every finite convex geometry as a join of monotone ones, and order-dimension bounds. (46 declarations; Edelman & Jamison 1985; van de Vel 1993)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Edelman & Jamison 1985](https://doi.org/10.1007/bf00149365), *The theory of convex geometries*; [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*


### Lattice Structure of Convex Geometries

`PaperLib.Combinatorics.ConvexGeometry.LatticeStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ConvexGeometry/LatticeStructure.lean) · 47 public theorems · 4 definitions · 759 lines

This module develops the lattice-theoretic structure of the closed-set lattice `c.Closeds` of a finite convex geometry `c : ClosureOperator (Set α)`:

1. **Lower modularity criterion**: `Lattice.isLowerModularLattice_iff_inf_covBy_or_eq`, characterizing `IsLowerModularLattice L` by `a ⋖ b → a ⊓ z = b ⊓ z ∨ a ⊓ z ⋖ b ⊓ z`.
2. **Extreme points and upward covering**: `ClosureOperator.extremePoints`, `ClosureOperator.IsConvexGeometry.exists_insert_isClosed_of_ssubset` (via the anti-exchange partial order `u ≤_Z v ↔ u ∈ c (insert v Z)` on `S \ Z`), `ClosureOperator.IsConvexGeometry.exists_insert_eq_of_covBy`, `ClosureOperator.IsConvexGeometry.ncard_sdiff_eq_one_of_covBy`, and `ClosureOperator.IsConvexGeometry.isLowerModularLattice_closeds` (as a `theorem`).
3. **Canonical joins and join-semidistributivity**: `ClosureOperator.IsConvexGeometry.closure_extremePoints_eq` (via a minimal generating set), `ClosureOperator.IsConvexGeometry.isCanonicalJoin_extremePoints`, `ClosureOperator.IsConvexGeometry.isJoinSemidistributive_closeds`, and `ClosureOperator.IsConvexGeometry.mem_extremePoints_iff_supIrred_mem_canonicalJoin`.
4. **Generating linear orders and meet-irreducibles**: `Set.mem_closedSetFamily_of_mem_linearOrderLowerSetFamily`, `LinearOrder.chainClosed`, `ClosureOperator.Closeds.eq_iInf_chainClosed`, and `ClosureOperator.Closeds.infIrred_mem_linearOrder`.
5. **Non-vacuity witness**: `ClosureOperator.intervalClosureFin3` on `Fin 3`, realizing a convex geometry whose closed-set lattice is lower modular and join-semidistributive yet neither modular, upper modular, nor meet-semidistributive.

**Public declarations** (extracted from source; the module docstring lists none)

`isLowerModularLattice_iff_inf_covBy_or_eq`, `extremePoints`, `extremePoints_def`, `mem_extremePoints_iff`, `extremePoints_subset`, `mem_extremePoints_iff_isClosed_sdiff`, `extremePoints_eq_convexityExt_of_isClosed`, `extremePoints_closure_subset`, `coe_iInf_closeds`, `exists_insert_isClosed_of_ssubset`, `exists_insert_eq_of_covBy`, `ncard_sdiff_eq_one_of_covBy`, `isLowerModularLattice_closeds`, `closure_extremePoints_eq`, `closure_eq_iff_extremePoints_subset`, `isCanonicalJoin_extremePoints`, `isJoinSemidistributive_closeds`, `mem_extremePoints_iff_supIrred_mem_canonicalJoin`, `linearOrderLowerSetFamily_subset_closedSetFamily`, `mem_closedSetFamily_of_mem_linearOrderLowerSetFamily`, `chainClosed`, `chainClosed_def`, `coe_chainClosed`, `mem_chainClosed_iff`, `subset_chainClosed`, `toCloseds_le_chainClosed`, `le_chainClosed`, `chainClosed_mono`, `mem_linearOrderLowerSetFamily_chainClosed`, `chainClosed_eq_self_of_mem`, `coe_iInf_chainClosed`, `eq_iInf_chainClosed`, `infIrred_mem_linearOrder`, `chainPairFin3`, `chainPairFin3_def`, `chainPairFin3_zero`, `chainPairFin3_one`, `intervalClosureFin3`, `intervalClosureFin3_apply`, `mem_intervalClosureFin3_iff` …

**Literature-linked results**

- *theorem, close match* — Lower modularity and join-semidistributivity of closed-set lattices of finite convex geometries, unique irredundant extreme-point representations, and non-modular witnesses. (47 declarations; Edelman & Jamison 1985; Grätzer 2011)

**Sources**: [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*; [Edelman & Jamison 1985](https://doi.org/10.1007/bf00149365), *The theory of convex geometries*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


### Ordinal Convex Geometries

`PaperLib.Combinatorics.ConvexGeometry.Ordinal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ConvexGeometry/Ordinal.lean) · 17 public theorems · 4 definitions · 359 lines

This module develops ordinal convex geometries following Edelman and Jamison (1985):

1. **Lower-set construction (`ConvexGeometry.ordinal`)**: for a finite nonempty poset `(X, ≤)`, `ordinal X := {G : Set X | IsLowerSet G}` forms a convex geometry whose extreme operator picks the `≤`-maximal elements of any subset (`ConvexGeometry.mem_extreme_ordinal_iff`) and which is closed under binary unions.
2. **Edelman–Jamison characterization (`ConvexGeometry.IsConvexGeometry.isOrdinal_iff_union_mem`, `ConvexGeometry.IsConvexGeometry.existsUnique_partialOrder_eq_ordinal`)**: a convex geometry `𝒢` is ordinal if and only if `𝒢` is closed under union, in which case there is a unique `PartialOrder X` representing `𝒢` (`x ≤ y ↔ x ∈ hull 𝒢 {y}`).
3. **Sharpness and separation witnesses**:
- `ConvexGeometry.isOrdinal_chainFin2`: `chainFin2` is ordinal.
- `ConvexGeometry.not_isOrdinal_veeWithRoofFin3`: `veeWithRoofFin3` is not ordinal (it fails union closure on `{1} ∪ {2}`).
- `ConvexGeometry.not_isConvexGeometry_ordinal_indiscretePreorderFin2`: lower sets of an indiscrete preorder on `Fin 2` fail upgradability `(G3)`, showing antisymmetry is sharp.

**Main declarations**

- `ConvexGeometry.ordinal`, `ConvexGeometry.ordinal_def`, `ConvexGeometry.mem_ordinal_iff`, `ConvexGeometry.isConvexGeometry_ordinal`, `ConvexGeometry.mem_extreme_ordinal_iff`, `ConvexGeometry.isAtomistic_ordinal_iff`: lower-set convex geometry and extreme elements.
- `ConvexGeometry.IsOrdinal`, `ConvexGeometry.isOrdinal_def`, `ConvexGeometry.isOrdinal_iff`, `ConvexGeometry.IsIso.isOrdinal`, `ConvexGeometry.IsConvexGeometry.associatedOrder`, `ConvexGeometry.IsConvexGeometry.isOrdinal_iff_union_mem`, `ConvexGeometry.IsConvexGeometry.existsUnique_partialOrder_eq_ordinal`: Edelman–Jamison union characterization and unique partial order.
- `ConvexGeometry.isOrdinal_chainFin2`, `ConvexGeometry.not_isOrdinal_veeWithRoofFin3`, `ConvexGeometry.indiscretePreorderFin2`, `ConvexGeometry.not_isConvexGeometry_ordinal_indiscretePreorderFin2`: positive and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Characterization of ordinal convex geometries by binary union closure and uniqueness of the underlying partial order. (17 declarations; Edelman & Jamison 1985; van de Vel 1993)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Edelman & Jamison 1985](https://doi.org/10.1007/bf00149365), *The theory of convex geometries*; [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*


### Euclidean Shape Hulls, Containment Bridges, and Kincses's Ellipsoid Theorem

`PaperLib.Combinatorics.ConvexGeometry.ShapeHull` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ConvexGeometry/ShapeHull.lean) · 30 public theorems · 8 definitions · 941 lines

Flags: states conjecture(s)

This module develops Euclidean shape-hull closure operators (`Convex.shapeHull`), sphere and ellipsoid representations of closure operators (`ClosureOperator.IsRepresentedBySpheresIn`, `ClosureOperator.IsRepresentedBySpheres`, `ClosureOperator.IsRepresentedByEllipsoidsIn`, `ClosureOperator.IsRepresentedByEllipsoids`), the open six-element circle representation hypothesis of Adaricheva, Agarwal, and Nevo (`ClosureOperator.SixElementCdimThreeCircleHypothesis`), the join-irreducible containment bridge from geometric convex-geometry representations to sphere and ellipsoid orders (`ClosureOperator.IsConvexGeometry.isSphereOrderIn_supIrred_of_spheres`, `ClosureOperator.IsConvexGeometry.isEllipsoidOrderIn_supIrred_of_ellipsoids`), the one-dimensional failure of anti-exchange for closed balls (`Convex.not_isConvexGeometry_oneDimBallHull`), and a complete proof under standard Lean axioms of **Kincses's ellipsoid representation theorem** (2017) and its consequence that **every finite partially ordered set is an ellipsoid order**.

**Main declarations**

- **Euclidean shape hulls**: `Convex.shapeHull`, `Convex.shapeHull_apply`, `Convex.mem_shapeHull_iff`, `Convex.shapeHull_empty_of_nonempty`, `Convex.shapeHull_singleton_of_convex`, `Convex.shapeHull_singleton_subset_iff_of_convex`, `Convex.injective_of_isConvexGeometry_shapeHull`.
- **Geometric representations & open hypothesis**: `ClosureOperator.IsRepresentedBySpheresIn`, `ClosureOperator.IsRepresentedBySpheres`, `ClosureOperator.IsRepresentedByEllipsoidsIn`, `ClosureOperator.IsRepresentedByEllipsoids`, `ClosureOperator.SixElementCdimThreeCircleHypothesis`.
- **Containment bridges & `ℝ¹` ball counterexample**: `ClosureOperator.IsConvexGeometry.isSphereOrderIn_supIrred_of_spheres`, `ClosureOperator.IsConvexGeometry.isSphereOrder_supIrred_of_spheres`, `ClosureOperator.IsConvexGeometry.isEllipsoidOrderIn_supIrred_of_ellipsoids`, `ClosureOperator.IsConvexGeometry.isEllipsoidOrder_supIrred_of_ellipsoids`, `Convex.oneDimBallFamily`, `Convex.not_isConvexGeometry_oneDimBallHull`.
- **Kincses's ellipsoid theorem & universal ellipsoid orders**: `ClosureOperator.IsConvexGeometry.exists_ellipsoids_close_to_unitBall`, `ClosureOperator.IsConvexGeometry.isRepresentedByEllipsoidsIn_of_hasConvexDimAtMost`, `ClosureOperator.IsConvexGeometry.isRepresentedByEllipsoidsIn_convexDim`, `Order.isEllipsoidOrder_of_finite`.

**Literature-linked results**

- *conjecture, exact match* — Six-element circle representation hypothesis asking whether every six-point convex geometry of convex dimension three is representable by planar disks. (1 declaration; Adaricheva, Agarwal & Nevo 2024)
- *theorem, close match* — Properties of shape-hull closures, failure of one-dimensional ball families to form convex geometries, and ellipsoid representability of finite convex geometries in convex-dimension space. (30 declarations; Czédli 2014; Czédli & Kincses 2017; Adaricheva, Agarwal & Nevo 2024)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Czédli 2014](https://doi.org/10.1016/j.disc.2014.04.017), *Finite convex geometries of circles*; [Czédli & Kincses 2017](https://doi.org/10.14232/actasm-016-044-8), *Representing convex geometries by almost-circles*; [Adaricheva, Agarwal & Nevo 2024](https://doi.org/10.1007/s10474-024-01487-y), *Representation of convex geometries of convex dimension 3 by spheres*


