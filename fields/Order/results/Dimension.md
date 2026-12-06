# Dimension

Area `PaperLib.Order.Dimension` of DeepMind's PaperLib: 20 modules, 715 public theorems, 154 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 78 | Order Dimension, Dushnik–Miller Realizers, and Chain-Product Embeddings |
| `Conjectures` | 47 | Open Conjectures on Dimensions of Poset Products |
| `Containment/Basic` | 19 | Closed-Ball Inclusions, Chain-Product Dimensions, and Low-Dimensional Sphere Orders |
| `Containment/Defs` | 36 | Inclusion Representations, Closed Balls, Sphere Orders, and Ellipsoid Orders |
| `Containment/DualCertificate` | 10 | Euclidean Dual Obstruction Certificates for Sphere Orders |
| `Containment/FelsnerFishburnTrotter` | 6 | Felsner–Fishburn–Trotter Non-Sphere-Order Theorem |
| `Containment/RamseyLex` | 2 | Lexicographic Radius Normalization for Sphere Containment Orders |
| `Containment/TwoLayerObstruction` | 1 | Two-Layer Sphere Containment Obstruction |
| `CriticalPairsIncidence` | 44 | Critical Pairs, Alternating Cycles, and Graph Incidence Posets |
| `Deviation` | 80 | Order Deviation of Preorders and Modular Lattices |
| `DushnikMillerDilworth/DushnikMillerDimension` | 71 | Dushnik–Miller Order Dimension, Conjugate Orders, Standard Examples, and Width Bounds |
| `GeneralizedCrownDim` | 24 | Trotter's Generalized Crowns and Exact Order Dimension |
| `Hiraguchi` | 16 | Width Bounds, Single-Element Removal, Hiraguchi's Inequality, and Product-Realizer Rigidity |
| `Infinite` | 89 | Infinite Order Dimension, Cardinal Dimension, and Bounded Dimension |
| `LexSum` | 60 | Connected Posets, Extremal Adjunctions, and Hiraguchi's Lexicographic Sum Formula |
| `Product` | 79 | Direct Products, Kirby Baker's Theorem, Standard Examples, and Absorbency |
| `SchnyderShelling/RotationLift` | 24 | Cyclic Permutation Order and Planar-Map Rotation Lifting |
| `SchnyderShelling/ShellGeometry` | 6 | Linear-Order Pullbacks, Acyclicity Lifting, and Near-Triangulation Shelling Geometry |
| `SchnyderWoodShelling` | 18 | Schnyder Woods and Near-Triangulation Shelling Orders |
| `StandardExampleProduct` | 5 | Direct Products of Standard Examples and Exact Absorbency |

### Order Dimension, Dushnik–Miller Realizers, and Chain-Product Embeddings

`PaperLib.Order.Dimension.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Dimension/Basic.lean) · 78 public theorems · 8 definitions · 923 lines

Flags: 2 formalization caveats

This module develops the foundational theory of Dushnik–Miller order dimension for finite and arbitrary partially ordered sets:

1. **Dushnik–Miller realizers and Szpilrajn's extension theorem** (`Order.IsRealizer`, `Order.singlePairExtension`, `Order.exists_linearExtension_of_not_le`, `Order.isRealizer_linearExtensions`): families of linear extensions whose intersection recovers the partial order, single-pair partial-order extensions reversing an uncomparable pair $a \not\le b$, pair-reversing linear extensions, the canonical realizer of all linear extensions, index equivalences, finite-coordinate padding, pullback along order embeddings, transport across order isomorphisms, and order-dual reversal.
2. **Chain-product embeddings and the Dushnik–Miller theorem** (`Order.HasChainProductEmbedding`, `Order.hasChainProductEmbedding_iff_exists_isRealizer`): equivalence between order embeddings of $P$ into products of $d$ chains and realizers of size $d$, universe-polymorphic and $\mathbb{N}$-coordinate characterizations for finite posets, and the principal-ideal indicator bound $d = |P|$ (`Order.hasChainProductEmbedding_natCard`).
3. **Finite and extended order dimension** (`Order.posetDim`, `Order.orderDim`): minimal realizer dimension $\dim(P) \in \mathbb{N}$ for finite posets, infimal dimension $\dim(P) \in \mathbb{N}_\infty$ for arbitrary posets, agreement on finite posets (`Order.coe_posetDim_eq_orderDim`), and upper/lower threshold characterizations.
4. **Low-dimension characterizations, functoriality, duality, and compactness**: characterizations of finite and extended dimension $0$, $> 0$, $\le 1$, $1$, and $\ge 2$, monotonicity under `OrderEmbedding`, invariance under `OrderIso` and `OrderDual`, the topological compactness theorem reducing `Order.orderDim` to the supremum over finite induced subposets (`Order.orderDim_le_coe_iff_forall_finset`, `Order.orderDim_eq_iSup_finset`), and concrete dimension benchmarks.

**Main declarations**

- `Order.IsRealizer`, `Order.singlePairExtension`, `Order.isPartialOrder_singlePairExtension`, `Order.exists_linearExtension`, `Order.exists_linearExtension_of_not_le`, `Order.isRealizer_linearExtensions`, `Order.IsRealizer.comp_equiv`, `Order.exists_isRealizer_of_le`, `Order.IsRealizer.comap`, `Order.IsRealizer.dual`: Dushnik–Miller realizers, Szpilrajn linear extensions, and structural transport operations.
- `Order.HasChainProductEmbedding`, `Order.hasChainProductEmbedding_iff_exists_isRealizer`, `Order.hasChainProductEmbedding_iff_univ`, `Order.hasChainProductEmbedding_iff_nonempty_orderEmbedding_nat`, `Order.hasChainProductEmbedding_natCard`: chain-product embeddings and the Dushnik–Miller realizer equivalence.
- `Order.posetDim`, `Order.orderDim`, `Order.posetDim_le_iff`, `Order.posetDim_le_iff_exists_isRealizer`, `Order.posetDim_le_natCard`, `Order.coe_posetDim_eq_orderDim`, `Order.orderDim_le_coe_iff`: finite and extended poset dimension.
- `Order.posetDim_eq_zero_iff`, `Order.posetDim_pos_iff`, `Order.posetDim_le_one_iff`, `Order.posetDim_eq_one_iff`, `Order.two_le_posetDim_iff`, `Order.orderDim_eq_zero_iff`, `Order.orderDim_pos_iff`, `Order.orderDim_le_one_iff`, `Order.orderDim_eq_one_iff`, `Order.two_le_orderDim_iff`: low-dimension characterizations.
- `OrderEmbedding.hasChainProductEmbedding`, `OrderEmbedding.posetDim_le`, `OrderIso.posetDim_eq`, `OrderEmbedding.orderDim_le`, `OrderIso.orderDim_eq`, `Order.posetDim_orderDual`, `Order.orderDim_orderDual`: functoriality and order-dual invariance.
- `Order.orderDim_le_coe_iff_forall_finset`, `Order.orderDim_eq_iSup_finset`: compactness theorem for order dimension.
- `Order.posetDim_fin_one`, `Order.posetDim_fin_two`, `Order.posetDim_bool`, `Order.posetDim_sum_punit`, `Order.orderDim_nat`: concrete dimension benchmarks.

**Literature-linked results**

- *theorem, exact match* — Szpilrajn's linear extension theorem and pair-reversing linear extension lemma showing that all linear extensions realize the partial order. (4 declarations; Szpilrajn 1930)
- *theorem, close match* — Equivalence between d-realizers and embeddings into products of d chains (Ore's product characterization of Dushnik–Miller dimension), monotonicity under order embeddings, and order-dual invariance. (8 declarations; Dushnik & Miller 1941)
- *theorem, close match* — Compactness theorem for finite order dimension: an arbitrary poset has order dimension ≤ d if and only if every finite induced subposet has dimension ≤ d. (3 declarations; Harzheim 2005)

**Sources**: Trotter 1992, *Combinatorics and Partially Ordered Sets: Dimension Theory*; [Szpilrajn 1930](https://doi.org/10.4064/fm-16-1-386-389), *Sur l'extension de l'ordre partiel*; [Dushnik & Miller 1941](https://doi.org/10.2307/2371374), *Partially ordered sets*; [Harzheim 2005](https://doi.org/10.1007/b104891), *Ordered Sets*


### Open Conjectures on Dimensions of Poset Products

`PaperLib.Order.Dimension.Conjectures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Dimension/Conjectures.lean) · 47 public theorems · 8 definitions · 856 lines

Flags: states conjecture(s)

This module formalizes, under standard Lean axioms, the two-sided extremal-adjunction dimension jump on standard examples, the central open product dimension conjectures of Trotter, Kelly–Trotter, and Bergman (stated as canonical `Prop` predicates rather than axioms), additive defect sharpness witnesses, order-duality equivalences, unconditional special cases, and reduction of the product dimension conjectures to connected posets.

**Main definitions**

- `Order.PosetProductDimConjecture`: general product dimension conjecture $\dim(P \times Q) \ge \dim(P) + \dim(Q) - 2$ for finite nonempty partial orders $P, Q$.
- `Order.LeastBoundProductDimConjecture`, `Order.GreatestBoundProductDimConjecture`, `Order.SameBoundProductDimConjecture`: one-sided same-extremum defect-$1$ product dimension conjectures.
- `Order.OppositeBoundProductDimConjecture`: opposite-extremum defect-$1$ product dimension conjecture.

**Main results**

- `Order.posetDim_fin_two_prod_fin_two_prod_withBot_withTop_standardExample`, `Order.posetDim_fin_two_prod_fin_two_prod_withTop_withBot_standardExample`: two-step dimension jump under simultaneous bottom and top adjunction to $S_n$ ($n \ge 3$).
- `Order.posetProductDimConjecture_iff_univ`, `Order.posetProductDimConjecture_iff_nat`, `Order.PosetProductDimConjecture.le_posetDim_prod`, and their analogues for `Order.LeastBoundProductDimConjecture`, `Order.GreatestBoundProductDimConjecture`, `Order.SameBoundProductDimConjecture`, and `Order.OppositeBoundProductDimConjecture`: universe-polymorphic characterizations, $\mathbb{N}$-additive forms, and elimination lemmas.
- `Order.posetDim_add_sub_two_eq_fin_two_sq_standardExample`, `Order.posetDim_withTop_sum_punit`, `Order.posetDim_fin_two_prod_withTop_sum_punit`, `Order.posetDim_add_sub_one_eq_fin_two_withTop_sum_punit`, `Order.posetDim_fin_two_prod_withBot_sum_punit`, `Order.posetDim_add_sub_one_eq_fin_two_withBot_sum_punit`: defect-$2$ and defect-$1$ sharpness witnesses.
- `Order.leastBoundProductDimConjecture_iff_greatestBoundProductDimConjecture`, `Order.sameBoundProductDimConjecture_iff_leastBound`, `Order.sameBoundProductDimConjecture_iff_greatestBound`, `Order.oppositeBoundProductDimConjecture_iff_bot_top`, `Order.oppositeBoundProductDimConjecture_iff_top_bot`: duality and symmetry equivalences.
- `Order.posetDim_add_sub_two_le_prod_of_min_le_two`, `Order.posetDim_add_sub_one_le_prod_of_min_le_one`, `Order.posetDim_add_sub_one_le_prod_of_exists_isBot_isTop`, `Order.posetDim_add_sub_one_le_prod_of_boundedOrder`: unconditional special cases.
- `Order.posetDim_sigma_prod_of_two_le`, `Order.posetDim_sum_prod`, `Order.posetProductDimConjecture_iff_connected`, `Order.sameBoundProductDimConjecture_iff_connected`, `Order.oppositeBoundProductDimConjecture_iff_connected`: disjoint-sum product formulas and reduction to connected posets.

**Literature-linked results**

- *conjecture, exact match* — Open general poset product dimension conjecture: dim(P × Q) ≥ dim(P) + dim(Q) − 2 for all finite nonempty partial orders P and Q. (1 declaration; Kelly & Trotter 1982)
- *conjecture, exact match* — Open one-sided extremal product dimension conjectures (same-extremum and opposite-extremum defect-1 bounds dim(P × Q) ≥ dim(P) + dim(Q) − 1). (4 declarations; Bergman 2023)
- *theorem, close match* — Two-step jump on doubly-bounded standard examples, defect-2 and defect-1 sharpness witnesses, order-duality equivalences, unconditional special cases, and reduction of the product dimension conjectures to connected posets. (12 declarations; Bergman 2023)

**Sources**: Trotter 1992, *Combinatorics and Partially Ordered Sets: Dimension Theory*; [Kelly & Trotter 1982](https://doi.org/10.1007/978-94-009-7798-3_5), *Dimension Theory for Ordered Sets*; [Bergman 2023](https://doi.org/10.48550/arxiv.2312.12615), *Some frustrating questions on dimensions of products of posets*


### Closed-Ball Inclusions, Chain-Product Dimensions, and Low-Dimensional Sphere Orders

`PaperLib.Order.Dimension.Containment.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Dimension/Containment/Basic.lean) · 19 public theorems · 2 definitions · 553 lines

This module develops closed Euclidean ball inclusions, sphere orders, ellipsoid orders, and exact Dushnik–Miller order dimensions of chain products on top of `PaperLib.Order.Dimension.Containment.Defs` and `PaperLib.Order.Dimension.Product`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Closed-ball inclusion & ambient dimension**: exact metric characterization `dist c₁ c₂ + r₁ ≤ r₂` of `closedBall c₁ r₁ ⊆ closedBall c₂ r₂` in `EuclideanSpace ℝ (Fin k)` for `1 ≤ k` (`PaperLib.EuclideanSpace.closedBall_subset_closedBall_iff`), positive-radius normalization for sphere orders (`PaperLib.Order.isSphereOrderIn_iff_exists_pos_radius`), ambient dimension monotonicity (`PaperLib.Order.IsSphereOrderIn.mono`), and the unconditional theorem that every sphere order is an ellipsoid order (`PaperLib.Order.IsSphereOrderIn.isEllipsoidOrderIn`, `PaperLib.Order.IsSphereOrder.isEllipsoidOrder`).
2. **Exact Dushnik–Miller order dimension of chain products**: leveraging Kirby Baker's additivity theorem (`Order.posetDim_prod_of_boundedOrder`, `Order.posetDim_pi_of_boundedOrder`) from `PaperLib.Order.Dimension.Product`, exact evaluations `Order.posetDim (Fin n × Fin n × Fin n) = 3`, `Order.orderDim (Fin n × Fin n × Fin n) = 3`, `Order.posetDim (Fin t → Fin n) = t`, and `Order.orderDim (Fin t → Fin n) = t` for every `2 ≤ n` (`PaperLib.Order.posetDim_fin_prod_three`, `PaperLib.Order.orderDim_fin_prod_three`, `PaperLib.Order.posetDim_pi_fin`, `PaperLib.Order.orderDim_pi_fin`).
3. **Low-dimensional & small-parameter sphere orders**: every finite poset of order dimension `≤ 2` is a sphere order in `ℝ¹` (`PaperLib.Order.isSphereOrderIn_one_of_hasChainProductEmbedding_two`, `PaperLib.Order.isSphereOrderIn_one_of_posetDim_le_two`, `PaperLib.Order.isSphereOrder_of_posetDim_le_two`, `PaperLib.Order.isSphereOrderIn_one_prod_of_linearOrder`, `PaperLib.Order.isSphereOrder_fin_prod_two`), and the 8-element Boolean cube `Fin 2 × Fin 2 × Fin 2` admits an explicit sphere representation in `ℝ³` (`PaperLib.Order.isSphereOrderIn_three_fin_two_prod`, `PaperLib.Order.isSphereOrder_fin_prod_three_of_le_two`).

**Main definitions**

- `PaperLib.Order.finProdThreeCastLEOrderEmbedding`: coordinatewise embedding of `Fin m ^ 3` into `Fin n ^ 3` for `m ≤ n`.
- `PaperLib.Order.piFinThreeOrderIsoProd`: order isomorphism `(Fin 3 → α) ≃o α × α × α`.

**Main results**

- `PaperLib.EuclideanSpace.closedBall_subset_closedBall_iff`, `PaperLib.EuclideanSpace.closedBall_add_subset_closedBall_add_iff`, `PaperLib.Order.isSphereOrderIn_iff_exists_pos_radius`, `PaperLib.Order.IsSphereOrderIn.mono`, `PaperLib.Order.IsSphereOrderIn.isEllipsoidOrderIn`, `PaperLib.Order.IsSphereOrder.isEllipsoidOrder`: closed-ball containment criterion, radius perturbation invariance, ambient monotonicity, and sphere-to-ellipsoid inclusion.
- `PaperLib.Order.piFinThreeOrderIsoProd_apply`, `PaperLib.Order.posetDim_fin_of_two_le`, `PaperLib.Order.posetDim_fin_prod_three`, `PaperLib.Order.orderDim_fin_prod_three`, `PaperLib.Order.posetDim_pi_fin`, `PaperLib.Order.orderDim_pi_fin`: exact order dimensions of finite chain products.
- `PaperLib.Order.isSphereOrderIn_one_of_hasChainProductEmbedding_two`, `PaperLib.Order.isSphereOrderIn_one_of_posetDim_le_two`, `PaperLib.Order.isSphereOrder_of_posetDim_le_two`, `PaperLib.Order.isSphereOrderIn_one_prod_of_linearOrder`, `PaperLib.Order.isSphereOrder_fin_prod_two`, `PaperLib.Order.isSphereOrderIn_three_fin_two_prod`, `PaperLib.Order.isSphereOrder_fin_prod_three_of_le_two`: low-dimensional sphere orders and the `2 × 2 × 2` sphere representation in `ℝ³`.

**Literature-linked results**

- *theorem, close match* — Metric inclusion criterion for closed Euclidean balls, positive-radius normalization, sphere-to-ellipsoid inclusion, sphere representability in ℝ¹ of all 2-dimensional posets, and sphere representation of the 3-cube 2³ in ℝ³. (10 declarations; Brightwell & Winkler 1989)
- *theorem, close match* — Exact Dushnik–Miller order dimension of finite products of nontrivial finite chains. (5 declarations; Trotter 1992)

**Sources**: Trotter 1992, *Combinatorics and Partially Ordered Sets: Dimension Theory*; [Fishburn & Trotter 1998](https://doi.org/10.1023/a:1006110326269), *Geometric Containment Orders: A Survey*; [Brightwell & Winkler 1989](https://doi.org/10.1007/bf00563524), *Sphere orders*


### Inclusion Representations, Closed Balls, Sphere Orders, and Ellipsoid Orders

`PaperLib.Order.Dimension.Containment.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Dimension/Containment/Defs.lean) · 36 public theorems · 7 definitions · 351 lines

This module defines closed metric balls of nonnegative radius (`PaperLib.Metric.IsClosedBall`), set-inclusion representations of preorders and partially ordered sets (`PaperLib.Order.IsInclusionRep`), and Euclidean sphere and ellipsoid containment orders (`PaperLib.Order.IsSphereOrderIn`, `PaperLib.Order.IsSphereOrder`, `PaperLib.Order.IsEllipsoidOrderIn`, `PaperLib.Order.IsEllipsoidOrder`). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Metric.IsClosedBall`: predicate asserting that a subset of a pseudo-metric space is a closed ball of nonnegative radius.
- `PaperLib.Order.IsInclusionRep`: predicate asserting that `F : P → Set α` satisfies `x ≤ y ↔ F x ⊆ F y`.
- `PaperLib.Order.IsInclusionRep.orderEmbedding`: order embedding `P ↪o Set α` induced by an inclusion representation of a partial order.
- `PaperLib.Order.IsSphereOrderIn`, `PaperLib.Order.IsSphereOrder`: Euclidean closed-ball inclusion representability in `ℝ^k` and in some `ℝ^k` (`k ≥ 1`).
- `PaperLib.Order.IsEllipsoidOrderIn`, `PaperLib.Order.IsEllipsoidOrder`: affine ellipsoid inclusion representability in `ℝ^k` and in some `ℝ^k` (`k ≥ 1`).

**Main results**

- `PaperLib.Metric.isClosedBall_closedBall`, `PaperLib.Metric.isClosedBall_singleton`, `PaperLib.Metric.not_isClosedBall_empty`, `PaperLib.Metric.IsClosedBall.nonempty`, `PaperLib.Metric.IsClosedBall.convex`, `PaperLib.Metric.IsClosedBall.isCompact`: basic properties of closed balls of nonnegative radius.
- `PaperLib.Order.IsInclusionRep.injective`, `PaperLib.Order.IsInclusionRep.comp_orderEmbedding`, `PaperLib.Order.IsInclusionRep.image_of_injective`, `PaperLib.Order.isInclusionRep_Iic`: injectivity, functoriality, and principal down-set representation.
- `PaperLib.Order.IsSphereOrderIn.of_orderEmbedding`, `PaperLib.OrderIso.isSphereOrderIn_iff`, `PaperLib.Order.IsSphereOrder.of_orderEmbedding`, `PaperLib.OrderIso.isSphereOrder_iff`, `PaperLib.Order.IsEllipsoidOrderIn.of_orderEmbedding`, `PaperLib.OrderIso.isEllipsoidOrderIn_iff`, `PaperLib.Order.IsEllipsoidOrder.of_orderEmbedding`, `PaperLib.OrderIso.isEllipsoidOrder_iff`: hereditary pullback along order embeddings and invariance under order isomorphisms.

**Literature-linked results**

- *theorem, close match* — Hereditary pullback of inclusion, sphere-order, and ellipsoid-order representations along order embeddings and canonical principal-downset inclusion representation. (7 declarations; Brightwell & Winkler 1989)

**Sources**: [Fishburn & Trotter 1998](https://doi.org/10.1023/a:1006110326269), *Geometric Containment Orders: A Survey*; [Brightwell & Winkler 1989](https://doi.org/10.1007/bf00563524), *Sphere orders*


### Euclidean Dual Obstruction Certificates for Sphere Orders

`PaperLib.Order.Dimension.Containment.DualCertificate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Dimension/Containment/DualCertificate.lean) · 10 public theorems · 11 definitions · 830 lines

This module develops general SDP-dual vector obstructions, perturbation stability, and radius- transformation invariances for closed-ball inclusion representations (`PaperLib.Order.IsInclusionRep`) in finite-dimensional Euclidean spaces `EuclideanSpace ℝ (Fin k)` (`1 ≤ k`), together with parameterized 10-point dual certificates on the canonical 10-element subposet `PaperLib.Order.Pts10` of `Fin 3 × Fin 3 × Fin 2`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Order.pts10Set`, `PaperLib.Order.Pts10`, `PaperLib.Order.pts10OrderEmbedding`, `PaperLib.Order.pts10Pivot`: canonical 10-element two-layer subposet of `Fin 3 × Fin 3 × Fin 2` and its minimal upper-layer pivot `(2, 0, 1)`.

**Main results**

- `PaperLib.Order.not_inclusionRep_closedBall_of_dual`: general Euclidean dual vector obstruction for finite posets embedded in a closed-ball representation.
- `PaperLib.Order.not_inclusionRep_closedBall_of_perturbed_dual`: general dual-certificate perturbation criterion parameterized by coefficient bounds, perturbation tolerance, pivot determinant lower bound, and comparable/incomparable inner-product margins.
- `PaperLib.Order.isInclusionRep_closedBall_sub`: invariance of closed-ball inclusion representations under constant radius shifts.
- `PaperLib.Order.isInclusionRep_closedBall_orderDual`: order-dual invariance of closed-ball inclusion representations under radius reflection `r ↦ Rmax - r`.
- `PaperLib.Order.not_inclusionRep_pts10_of_flat`: parameterized 10-point dual obstruction ruling out flat upper-layer radius regimes on `PaperLib.Order.Pts10`.
- `PaperLib.Order.not_inclusionRep_pts10_of_separated`: parameterized 10-point dual obstruction ruling out separated upper-layer radius regimes on `PaperLib.Order.Pts10`.

**Literature-linked results**

- *theorem, close match* — General Euclidean dual obstruction and perturbation stability criteria, radius-shift and order-dual reflection invariances, and parameterized 10-point dual certificates for flat and separated upper-layer regimes. (10 declarations; Felsner, Fishburn & Trotter 1999)

**Sources**: [Fishburn & Trotter 1998](https://doi.org/10.1023/a:1006110326269), *Geometric Containment Orders: A Survey*; [Felsner, Fishburn & Trotter 1999](https://doi.org/10.1016/s0012-365x(98)00314-8), *Finite three dimensional partial orders which are not sphere orders*


### Felsner–Fishburn–Trotter Non-Sphere-Order Theorem

`PaperLib.Order.Dimension.Containment.FelsnerFishburnTrotter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Dimension/Containment/FelsnerFishburnTrotter.lean) · 6 public theorems · 2 definitions · 362 lines

This module proves unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) the **Felsner–Fishburn–Trotter theorem** (1999, Theorem 2.1): there exists a threshold `n₀ : ℕ` such that for every `n ≥ n₀`, the finite three-dimensional product of chains `Fin n × Fin n × Fin n` is not a sphere order (`¬ PaperLib.Order.IsSphereOrder (Fin n × Fin n × Fin n)`), resolving the Brightwell–Winkler question (1989) in the negative.

**Main results**

- `PaperLib.Order.exists_not_isSphereOrder_fin_prod_three`: existence of a threshold `n₀` beyond which `Fin n × Fin n × Fin n` is not a sphere order.
- `PaperLib.Order.three_le_of_forall_not_isSphereOrder`: lower bound `3 ≤ n₀` for any such threshold.
- `PaperLib.Order.exists_three_le_not_isSphereOrder_fin_prod_three`: strengthened threshold existence with `3 ≤ n₀`.
- `PaperLib.Order.exists_not_isSphereOrder_pi_fin_three`: function-space formulation on `Fin 3 → Fin n`.
- `PaperLib.Order.exists_finite_posetDim_eq_three_not_isSphereOrder`: finite poset of Dushnik–Miller dimension `posetDim P = 3` that is not a sphere order.
- `PaperLib.Order.exists_finite_orderDim_eq_three_not_isSphereOrder`: finite poset of extended Dushnik–Miller dimension `orderDim P = 3` that is not a sphere order.

**Literature-linked results**

- *theorem, exact match* — Felsner–Fishburn–Trotter theorem (Theorem 2.1): for all sufficiently large n, the three-fold product of n-element chains Fin n × Fin n × Fin n is not a sphere order. (3 declarations; Felsner, Fishburn & Trotter 1999)

**Sources**: [Fishburn & Trotter 1998](https://doi.org/10.1023/a:1006110326269), *Geometric Containment Orders: A Survey*; [Felsner, Fishburn & Trotter 1999](https://doi.org/10.1016/s0012-365x(98)00314-8), *Finite three dimensional partial orders which are not sphere orders*; [Brightwell & Winkler 1989](https://doi.org/10.1007/bf00563524), *Sphere orders*


### Lexicographic Radius Normalization for Sphere Containment Orders

`PaperLib.Order.Dimension.Containment.RamseyLex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Dimension/Containment/RamseyLex.lean) · 2 public theorems · 7 definitions · 482 lines

This module establishes the $(2, 2, 2)$ product hypergraph Ramsey coordinate normalization for Euclidean closed-ball inclusion representations of finite three-dimensional chain products `Fin M × Fin M × Fin M`, proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Order.IsLexRad`: predicate asserting that a radius function on `Fin M × Fin M × Fin M` is strictly monotone along the product order and strictly ordered lexicographically by the third coordinate `k`, then the second coordinate `j`.

**Main results**

- `PaperLib.Order.strictMono_radius_of_inclusionRep`: strict poset monotonicity of radii in any closed-ball inclusion representation of a partial order in `ℝ^k` (`k ≥ 1`).
- `PaperLib.Order.exists_lex_subgrid`: Ramsey normalization extracting, for every `M ≥ 4`, a sufficiently large `N` such that any positive-radius closed-ball inclusion representation of `Fin N × Fin N × Fin N` in `ℝ^k` (`k ≥ 1`) contains an order-embedded subgrid of side `M` whose radii satisfy `PaperLib.Order.IsLexRad`.

**Literature-linked results**

- *theorem, close match* — Strict radius monotonicity along strict order relations and hypergraph Ramsey extraction of a subgrid with lexicographically ordered radii. (2 declarations; Felsner, Fishburn & Trotter 1999)

**Sources**: [Fishburn & Trotter 1998](https://doi.org/10.1023/a:1006110326269), *Geometric Containment Orders: A Survey*; [Felsner, Fishburn & Trotter 1999](https://doi.org/10.1016/s0012-365x(98)00314-8), *Finite three dimensional partial orders which are not sphere orders*


### Two-Layer Sphere Containment Obstruction

`PaperLib.Order.Dimension.Containment.TwoLayerObstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Dimension/Containment/TwoLayerObstruction.lean) · 1 public theorems · 2 definitions · 328 lines

This module proves unconditionally under standard Lean axioms that no closed-ball inclusion representation of a sufficiently large two-layer product grid `Fin M × Fin M × Fin 2` in `ℝ^k` (`k ≥ 1`) can have lexicographically ordered radii with upper-to-lower layer separation ratio at least `10^6`. Using two-uniform two-color hypergraph Ramsey theory, the second-coordinate radii along the upper layer yield either a flat 4-tuple or an exponentially growing chain of length `20000000`, both of which violate the perturbed 10-point dual certificate in `PaperLib.Order.Dimension.Containment.DualCertificate`.

**Main definitions**

- `PaperLib.Order.IsLexRadTwo`: lexicographic radius ordering predicate on `Fin M × Fin M × Fin 2`.

**Main results**

- `PaperLib.Order.not_sphereRep_of_lex_separated`: impossibility of a positive-radius closed-ball inclusion representation of `Fin M × Fin M × Fin 2` satisfying `PaperLib.Order.IsLexRadTwo` and a `10⁻⁶` lower-to-upper radius ratio bound whenever `3 ≤ M` and `Nj ≤ M` admits a `60000001`-sized monochromatic subset under 2-coloring of pairs.

**Literature-linked results**

- *theorem, close match* — Two-layer Ramsey obstruction ruling out closed-ball representations of Fin M × Fin M × Fin 2 with lexicographically ordered and layer-separated radii. (1 declaration; Felsner, Fishburn & Trotter 1999)

**Sources**: [Fishburn & Trotter 1998](https://doi.org/10.1023/a:1006110326269), *Geometric Containment Orders: A Survey*; [Felsner, Fishburn & Trotter 1999](https://doi.org/10.1016/s0012-365x(98)00314-8), *Finite three dimensional partial orders which are not sphere orders*


### Critical Pairs, Alternating Cycles, and Graph Incidence Posets

`PaperLib.Order.Dimension.CriticalPairsIncidence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Dimension/CriticalPairsIncidence.lean) · 44 public theorems · 8 definitions · 1,283 lines

This module develops critical-pair order-dimension theory and vertex–edge incidence posets of simple graphs in `namespace PaperLib.Order.Dimension` unconditionally under standard Lean axioms:

1. **Critical pairs and alternating cycles**: characterization of finite Dushnik–Miller realizers via critical pairs, the Trotter–Moore alternating-cycle criterion for simultaneous reversibility, and the critical-pair partition criterion for finite order dimension.
2. **Standard examples**: alternating-cycle proof that `posetDim (StandardExample n) = n` for `2 ≤ n`.
3. **Graph incidence posets**: the height-`2` vertex–edge incidence poset `IncidencePoset G` of a simple graph `G`, functoriality along injective graph homomorphisms, monotonicity under spanning subgraphs, copies, induced subgraphs, and isomorphisms, and Schnyder's vertex-order criterion for `posetDim (IncidencePoset G) ≤ d`.
4. **Nonplanar obstructions**: exact incidence poset dimension `4` for `K_5` and `K_{3,3}`.

**Main definitions**

- `PaperLib.Order.Dimension.IsCriticalPair`: critical pairs `(x, y)` in a partial order `P`.
- `PaperLib.Order.Dimension.IsAlternatingCycle`: alternating cycles of length `k ≥ 2` in `S ⊆ P × P`.
- `PaperLib.Order.Dimension.IncidencePoset`: the vertex–edge incidence poset `V ⊕ G.edgeSet` of a simple graph `G : SimpleGraph V`, with `equivSum`, `PartialOrder`, decidable order/equality, finiteness, and `orderEmbeddingOfHom`.

**Main results**

- `PaperLib.Order.Dimension.isRealizer_iff_reverses_criticalPairs`: a nonempty family of linear extensions of a finite partial order is a realizer iff it reverses every critical pair.
- `PaperLib.Order.Dimension.simultaneouslyReversible_iff_no_alternatingCycle`: the Trotter–Moore theorem characterizing simultaneous reversibility by absence of alternating cycles.
- `PaperLib.Order.Dimension.posetDim_le_iff_criticalPairs_partition_alternatingCycleFree`: critical-pair partition characterization of finite order dimension.
- `PaperLib.Order.Dimension.standardExampleSn_orderDimension_exactN`: exact dimension `posetDim (StandardExample n) = n` (`2 ≤ n`).
- `PaperLib.Order.Dimension.IncidencePoset.posetDim_le_of_le`, `PaperLib.Order.Dimension.IncidencePoset.posetDim_le_of_copy`, `PaperLib.Order.Dimension.IncidencePoset.posetDim_induce_le`, `PaperLib.Order.Dimension.IncidencePoset.posetDim_congr`: monotonicity and invariance of incidence poset dimension.
- `PaperLib.Order.Dimension.IncidencePoset.posetDim_le_iff_vertexOrders`: Schnyder's vertex-order characterization of `posetDim (IncidencePoset G) ≤ d` (`1 ≤ d`).
- `PaperLib.Order.Dimension.four_le_posetDim_incidencePoset_completeGraph_fin5`, `PaperLib.Order.Dimension.posetDim_incidencePoset_completeGraph_fin5`, `PaperLib.Order.Dimension.four_le_posetDim_incidencePoset_completeBipartiteGraph_fin3`, `PaperLib.Order.Dimension.posetDim_incidencePoset_completeBipartiteGraph_fin3`: exact incidence poset dimension `4` for `K_5` and `K_{3,3}`.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*


### Order Deviation of Preorders and Modular Lattices

`PaperLib.Order.Dimension.Deviation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Dimension/Deviation.lean) · 80 public theorems · 6 definitions · 1,397 lines

Flags: 2 formalization caveats

This module develops the Gabriel–Rentschler / Gordon–Robson transfinite ordinal deviation of preorders and closed intervals (`PaperLib.Order.HasIntervalDeviationLe`, `PaperLib.Order.HasDeviationLe`, `PaperLib.Order.intervalDeviation`, `PaperLib.Order.deviation`), together with its invariance properties, modular lattice splitting, finite Goldie dimension for compactly generated modular lattices, critical minimal-deviation element existence, and concrete `[Nontrivial]` witnesses.

**Main declarations**

- `PaperLib.Order.HasIntervalDeviationLe`, `PaperLib.Order.HasDeviationLe`, `PaperLib.Order.HasIntervalDeviation`, `PaperLib.Order.HasDeviation`: predicates asserting that a closed interval or preorder has deviation at most `o : WithBot Ordinal.{w}` (where `⊥` encodes `¬ (a < b)` and `0` encodes descending chain condition), or admits some ordinal deviation.
- `PaperLib.Order.intervalDeviation`, `PaperLib.Order.deviation`: `WithBot (WithTop Ordinal.{u})`- valued minimal deviation of an interval `[a, b]` or preorder `P`, taking `⊥` when no strict relation exists and `⊤` when no ordinal deviation exists.
- `PaperLib.Order.hasIntervalDeviationLe_coe_iff_forall_eventually`, `PaperLib.Order.hasDeviationLe_coe_iff_forall_eventually`: tail stabilization along antitone sequences.
- `PaperLib.Order.hasDeviationLe_iff_hasIntervalDeviationLe_bot_top`, `PaperLib.Order.deviation_eq_intervalDeviation_bot_top`: bounded-order bridge between global and `[⊥, ⊤]` deviation.
- `PaperLib.Order.hasIntervalDeviationLe_lift_iff`, `PaperLib.Order.hasDeviationLe_lift_iff`, `PaperLib.Order.hasIntervalDeviation_of_hasIntervalDeviationLe`, `PaperLib.Order.hasDeviation_of_hasDeviationLe`: universe-lift invariance and cardinality stabilization into the host universe.
- `PaperLib.Order.hasDeviationLe_zero_iff_wellFoundedLT`, `PaperLib.Order.hasIntervalDeviationLe_iff_hasDeviationLe_Icc`, `PaperLib.Order.intervalDeviation_eq_deviation_Icc`: equivalence of deviation `≤ 0` with well-foundedness of `<` and interval subtype equivalence.
- `PaperLib.OrderEmbedding.hasIntervalDeviationLe`, `PaperLib.OrderEmbedding.hasDeviationLe`, `PaperLib.OrderEmbedding.deviation_le`, `PaperLib.OrderIso.deviation_eq`: monotonicity and invariance under order embeddings and order isomorphisms.
- `PaperLib.IsModularLattice.hasIntervalDeviationLe_iff_of_le`, `PaperLib.IsModularLattice.intervalDeviation_eq_max`: modular lattice splitting of interval deviation across an intermediate point.
- `PaperLib.IsModularLattice.not_exists_iSupIndep_nat_of_hasIntervalDeviationLe`, `PaperLib.IsModularLattice.not_exists_iSupIndep_nat_of_hasDeviation`, `PaperLib.IsModularLattice.finite_of_iSupIndep_of_hasDeviation`: finite Goldie dimension in compactly generated modular lattices with deviation.
- `PaperLib.Order.exists_critical_of_hasDeviation`, `PaperLib.Order.exists_critical_intervalDeviation_of_hasDeviation`: existence of critical nonzero elements of minimal interval deviation in nontrivial bounded posets with deviation.
- `PaperLib.Order.deviation_punit`, `PaperLib.Order.deviation_bool`, `PaperLib.Order.deviation_nat`, `PaperLib.Order.deviation_int`, `PaperLib.Order.not_hasDeviation_rat`, `PaperLib.Order.deviation_rat`, `PaperLib.Order.not_hasDeviation_set_nat`, `PaperLib.Order.deviation_set_nat`: concrete witnesses realizing `⊥`, `0`, `1`, and `⊤`.

**Literature-linked results**

- *theorem, close match* — Characterization of deviation 0 via the descending chain condition, max-splitting of deviation across subintervals in modular lattices, finiteness of independent families (Goldie dimension) under deviation, existence of critical elements, and non-existence of deviation on nontrivial dense orders. (9 declarations; Gordon & Robson 1973)

**Sources**: [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Gordon & Robson 1973](https://doi.org/10.1090/memo/0133), *Krull dimension*


### Dushnik–Miller Order Dimension, Conjugate Orders, Standard Examples, and Width Bounds

`PaperLib.Order.Dimension.DushnikMillerDilworth.DushnikMillerDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Dimension/DushnikMillerDilworth/DushnikMillerDimension.lean) · 71 public theorems · 16 definitions · 1,209 lines

This module develops the structural theory of Dushnik–Miller order dimension for arbitrary and finite partially ordered sets under standard Lean axioms, building on the canonical order-dimension and antichain-width infrastructure in `PaperLib.Order.Dimension` and `PaperLib.Order.UpperLower.CompactPoset`:

- Bundled linear-extension realizers (`PaperLib.Order.Dimension.LinearExtensionRealizer`) with extensionality, reindexing, pullback along order embeddings, transport along order isomorphisms, duality, direct-product combination via lexicographic tie-breaking, and the canonical realizer of all linear extensions.
- Szpilrajn's separation and intersection theorems (`PaperLib.Order.Dimension.exists_linearExtension_separating`, `PaperLib.Order.Dimension.szpilrajn_partialOrder_intersectionOfLinear`).
- Poset order dimension in `ℕ∞` (`PaperLib.Order.Dimension.posetOrderDimension`), bridged to `Order.orderDim` and `Order.posetDim`, with characterizations of dimensions `0` and `1`, subposet monotonicity, isomorphism and duality invariance, general product subadditivity, and Kirby Baker's exact additivity for bounded orders.
- Exact dimensions of standard examples `Order.StandardExample n` and Boolean cubes `Fin n → Bool`, including an explicit order embedding `Order.StandardExample n ↪o (Fin n → Bool)` for `n ≥ 3`.
- Conjugate partial orders (`PaperLib.Order.Dimension.IsConjugateOrder`), the Dushnik–Miller characterization of arbitrary posets of dimension at most `2`, and the plane-embedding characterization into `ℝ × ℝ` for finite posets.
- Dilworth's antichain-width upper bound and Hiraguchi's half-cardinality upper bound, together with concrete dimension computations and sharpness examples.

**Main definitions**

- `PaperLib.Order.Dimension.LinearExtensionRealizer`: a bundled indexed family of linear extensions whose pointwise intersection recovers a partial order.
- `PaperLib.Order.Dimension.posetOrderDimension`: the Dushnik–Miller order dimension in `ℕ∞`.
- `PaperLib.Order.Dimension.standardExampleToBoolCube`: explicit order embedding `Order.StandardExample n ↪o (Fin n → Bool)` for `n ≥ 3`.
- `PaperLib.Order.Dimension.IsConjugateOrder`: transitive orientation of the incomparability graph of a partial order.
- `PaperLib.Order.Dimension.standardExampleTwoConjugateRel`, `PaperLib.Order.Dimension.standardExampleTwoToRealProd`: explicit conjugate order and planar order embedding for `Order.StandardExample 2`.

**Main results**

- `PaperLib.Order.Dimension.exists_linearExtension_separating`, `PaperLib.Order.Dimension.szpilrajn_partialOrder_intersectionOfLinear`: Szpilrajn's linear extension separation and intersection theorems.
- `PaperLib.Order.Dimension.posetOrderDimension_eq_orderDim`, `PaperLib.Order.Dimension.posetOrderDimension_le_coe_iff`, `PaperLib.Order.Dimension.posetOrderDimension_prod_le`, `PaperLib.Order.Dimension.posetOrderDimension_prod_of_boundedOrder`: comparison with `Order.orderDim`, product subadditivity, and Kirby Baker's theorem for bounded orders.
- `PaperLib.Order.Dimension.dushnikMiller_standardExample_dim_eq_n`, `PaperLib.Order.Dimension.posetOrderDimension_boolCube`: exact dimensions of standard examples and Boolean cubes.
- `PaperLib.Order.Dimension.posetDimension_two_iff_comparabilityComplement`, `PaperLib.Order.Dimension.posetOrderDimension_le_two_iff_nonempty_orderEmbedding_real_prod`: Dushnik–Miller 2-dimensional and planar-embedding characterizations.
- `PaperLib.Order.Dimension.posetDimension_le_dilworthWidth`, `PaperLib.Order.Dimension.posetDimension_le_half_card`: Dilworth width and Hiraguchi half-cardinality bounds.

**Sources**: [Dushnik & Miller 1941](https://doi.org/10.2307/2371374), *Partially ordered sets*; [Szpilrajn 1930](https://doi.org/10.4064/fm-16-1-386-389), *Sur l'extension de l'ordre partiel*; Trotter 1992, *Combinatorics and Partially Ordered Sets: Dimension Theory*


### Trotter's Generalized Crowns and Exact Order Dimension

`PaperLib.Order.Dimension.GeneralizedCrownDim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Dimension/GeneralizedCrownDim.lean) · 24 public theorems · 6 definitions · 1,165 lines

Defines Trotter's generalized crown poset `PaperLib.Order.Dimension.GeneralizedCrown` ($S_n^k$ on $2(n + k)$ elements) inside `namespace PaperLib.Order.Dimension` with `PartialOrder`, `Fintype`, `DecidableEq`, `DecidableLE`, `DecidableLT`, and `@[simp, grind =]` / `@[ext]` API, and proves Trotter's exact order-dimension formula `posetDim (GeneralizedCrown n k) = (2 * (n + k) + k + 1) / (k + 2)` ($\lceil 2(n + k) / (k + 2) \rceil$) for all `3 ≤ n` and `k ≥ 0` unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Order.Dimension.GeneralizedCrown`: Trotter's generalized crown poset $S_n^k$ on `Bool × Fin (n + k)`.
- `PaperLib.Order.Dimension.GeneralizedCrown.atom`, `PaperLib.Order.Dimension.GeneralizedCrown.coatom`: lower atom and upper coatom embeddings `Fin (n + k) → GeneralizedCrown n k`.
- `PaperLib.Order.Dimension.GeneralizedCrown.equivBoolProdFin`: canonical equivalence with `Bool × Fin (n + k)`.
- `PaperLib.Order.Dimension.GeneralizedCrown.instPartialOrder`, `PaperLib.Order.Dimension.GeneralizedCrown.instFintype`, `PaperLib.Order.Dimension.GeneralizedCrown.instDecidableEq`, `PaperLib.Order.Dimension.GeneralizedCrown.instDecidableLE`, `PaperLib.Order.Dimension.GeneralizedCrown.instDecidableLT`: order, finiteness, and decidable comparison instances on `GeneralizedCrown n k`.

**Main results**

- `PaperLib.Order.Dimension.GeneralizedCrown.atom_le_coatom_iff`, `PaperLib.Order.Dimension.GeneralizedCrown.atom_lt_coatom_iff`, `PaperLib.Order.Dimension.GeneralizedCrown.lt_iff`, `PaperLib.Order.Dimension.GeneralizedCrown.card`: order characterizations and cardinality $2(n + k)$.
- `PaperLib.Order.Dimension.trotterGeneralizedCrown_exactOrderDimension`: Trotter's exact formula `posetDim (GeneralizedCrown n k) = (2 * (n + k) + k + 1) / (k + 2)` for all `3 ≤ n`.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Width Bounds, Single-Element Removal, Hiraguchi's Inequality, and Product-Realizer Rigidity

`PaperLib.Order.Dimension.Hiraguchi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Dimension/Hiraguchi.lean) · 16 public theorems · 11 definitions · 1,395 lines

This module develops foundational upper bounds on Dushnik–Miller order dimension and the Manaster–Remmel product-realizer permutation theorem:

1. **Dilworth–dimension width bound** (`Order.posetDim_le_antichainWidth`, `Order.posetDim_le_posetWidth`): for every finite partial order $P$, $\dim(P)$ is at most the antichain width of $P$ (equivalently, `Order.posetWidth P`), proved from Dilworth's chain partition theorem by linearly extending each chain-relative downset partial order.
2. **Single-element removal lemma** (`Order.posetDim_le_max_one_add_one_sub`, `Order.posetDim_le_sub_add_one`): removing any single element $x \in P$ reduces the order dimension by at most $1$ whenever $\lvert P \rvert \ge 3$ (and yields $\dim(P) \le \max(1, \dim(P \setminus \{x\})) + 1$ unconditionally), proved by splitting one coordinate of a realizer of $P \setminus \{x\}$ around $x$ and inserting $x$ into the remaining coordinates.
3. **Antichain-complement bound and Hiraguchi's inequality** (`Order.posetDim_le_two_of_isAntichain_compl_card_le_two`, `Order.posetDim_le_card_compl_of_isAntichain`, `Order.posetDim_le_half_card`): any finite partial order with an antichain $A$ satisfies $\dim(P) \le 2$ when $\lvert P \setminus A \rvert \le 2$ and $\dim(P) \le \lvert P \setminus A \rvert$ when $\lvert P \setminus A \rvert \ge 2$, yielding Hiraguchi's (1951) inequality $\dim(P) \le \lfloor \lvert P \rvert / 2 \rfloor$ whenever $\lvert P \rvert \ge 4$.
4. **Manaster–Remmel product-realizer permutation lemma** (`Order.exists_perm_forall_lt_of_isRealizer_pi_finite`, `Order.exists_perm_forall_lt_of_isRealizer_pi`): every $n$-realizer of a product $\prod_{i < n} F_i$ of $n$ nontrivial linear orders (finite or infinite) admits a permutation $\sigma \in \mathrm{Sym}(\mathrm{Fin}\,n)$ such that coordinate $L_{\sigma(i)}$ strictly respects coordinate $i$.
5. **Tightness, gap, and sharpness witnesses**: equality in Hiraguchi's inequality on `Order.StandardExample n` ($n \ge 2$), sharpness of $\lvert P \rvert \ge 4$ on the $3$-element antichain, strict gap $\dim < \mathrm{width}$ on the $3$-element antichain, sharpness of $\lvert P \rvert \ge 3$ in single-element removal on `Order.StandardExample 1`, positive infinite product witness on $\mathbb{Z}^2$, and sharpness of the nontriviality hypothesis in the Manaster–Remmel lemma when one factor is a singleton.

**Main declarations**

- `Order.posetDim_le_antichainWidth`, `Order.posetDim_le_posetWidth`: Dilworth width upper bounds on finite poset dimension.
- `Order.posetDim_le_max_one_add_one_sub`, `Order.posetDim_le_sub_add_one`: single-element removal lemmas for order dimension.
- `Order.posetDim_le_two_of_isAntichain_compl_card_le_two`, `Order.posetDim_le_card_compl_of_isAntichain`, `Order.posetDim_le_half_card`: antichain-complement bounds and Hiraguchi's inequality.
- `Order.exists_perm_forall_lt_of_isRealizer_pi_finite`, `Order.exists_perm_forall_lt_of_isRealizer_pi`: Manaster–Remmel product-realizer permutation lemmas for finite and arbitrary nontrivial linear orders.
- `Order.posetDim_standardExample_eq_half_card`, `Order.posetDim_standardExample_two_eq_half_card`, `Order.not_posetDim_le_half_card_sigma_punit_three`, `Order.posetDim_sigma_punit_three_lt_antichainWidth`, `Order.not_posetDim_le_sub_add_one_standardExample_one`, `Order.exists_perm_forall_lt_fin_two_int`, `Order.not_exists_perm_forall_lt_of_fin_three_fin_two_fin_one`: tightness, separation, and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Upper bound dim(P) ≤ width(P) derived from Dilworth's chain decomposition theorem. (2 declarations; Dilworth 1950)
- *theorem, exact match* — Single-element removal bound, antichain-complement dimension bound, and Hiraguchi's inequality dim(P) ≤ ⌊|P|/2⌋ for |P| ≥ 4 (tight on standard examples S_n). (6 declarations; Hiraguchi 1951)
- *theorem, close match* — Product-realizer permutation lemma matching each factor of an n-fold product of nontrivial chains to a distinct coordinate of any n-realizer. (2 declarations; Manaster & Remmel 1981)

**Sources**: Trotter 1992, *Combinatorics and Partially Ordered Sets: Dimension Theory*; [Dilworth 1950](https://doi.org/10.2307/1969503), *A Decomposition Theorem for Partially Ordered Sets*; [Hiraguchi 1951](https://doi.org/10.24517/00011543), *On the Dimension of Partially Ordered Sets*; [Manaster & Remmel 1981](https://doi.org/10.2307/2273228), *Partial orderings of fixed finite dimension: Model companions and density*


### Infinite Order Dimension, Cardinal Dimension, and Bounded Dimension

`PaperLib.Order.Dimension.Infinite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Dimension/Infinite.lean) · 89 public theorems · 14 definitions · 1,451 lines

Flags: 3 formalization caveats

This module extends Dushnik–Miller order dimension (`PaperLib.Order.Dimension.Basic`, `PaperLib.Order.Dimension.Product`, `PaperLib.Order.Dimension.LexSum`) to arbitrary (possibly infinite) partial orders:

1. **Cardinal order dimension** (`Order.HasCardinalRealizer`, `Order.HasCardinalChainProduct`, `Order.cardinalDim`, `Order.toENat_cardinalDim`, `Order.cardinalDim_sigmaLex`): cardinal Dushnik–Miller theorem, finite agreement, functoriality, low dimensions, and lexicographic sums.
2. **Extended product bounds and Kirby Baker's theorem** (`Order.orderDim_prod_le`, `Order.orderDim_pi_le`, `Order.orderDim_prod_of_exists_isBot_isTop`, `Order.orderDim_pi_of_boundedOrder`): product bounds and additivity in $\mathbb{N}_\infty$.
3. **Extended Hiraguchi lexicographic sum formula and evaluations** (`Order.orderDim_sigmaLex`, `Order.orderDim_sumLex`, `Order.orderDim_sigma_of_nontrivial`, `Order.orderDim_sum`, `Order.orderDim_withTop_of_nontrivial`, `Order.orderDim_withBot_of_nontrivial`).
4. **Extended absorbency and bounded dimension** (`Order.OrderAbsorbsChainArity`, `Order.orderAbsorbency`, `Order.orderAbsorbency_eq_iInf_finset`, `Order.orderBoundedDim`, `Order.orderBoundedDim_prod`, `Order.orderBoundedDim_eq_iSup_finset`): compactness characterizations, product additivity, and infinite bounded sharpness via `Set ℕ`.

**Public declarations** (extracted from source; the module docstring lists none)

`HasCardinalRealizer`, `HasCardinalChainProduct`, `hasCardinalRealizer_iff_hasCardinalChainProduct`, `HasCardinalRealizer.mono`, `HasCardinalChainProduct.mono`, `hasCardinalRealizer_natCast_iff`, `hasCardinalChainProduct_natCast_iff`, `cardinalDim`, `hasCardinalRealizer_cardinalDim`, `hasCardinalChainProduct_cardinalDim`, `cardinalDim_le_iff`, `cardinalDim_le_iff_hasCardinalChainProduct`, `le_cardinalDim_iff`, `le_cardinalDim_iff_forall_isRealizer`, `lt_cardinalDim_iff`, `orderDim_le_coe_iff_cardinalDim`, `toENat_cardinalDim`, `orderDim_eq_coe_iff_cardinalDim`, `orderDim_eq_top_iff_aleph0_le_cardinalDim`, `cardinalDim_le_mk`, `cardinalDim_orderDual`, `cardinalDim_eq_zero_iff`, `cardinalDim_of_subsingleton`, `cardinalDim_pos_iff`, `cardinalDim_le_one_iff`, `cardinalDim_eq_one_iff`, `cardinalDim_of_linearOrder`, `cardinalDim_of_forall_le_imp_eq`, `lift_cardinalDim_sigmaLex`, `cardinalDim_sigmaLex`, `lift_cardinalDim_le`, `cardinalDim_le`, `lift_cardinalDim_eq`, `cardinalDim_eq`, `orderDim_left_le_prod`, `orderDim_right_le_prod`, `max_orderDim_le_prod`, `orderDim_prod_comm`, `orderDim_prod_assoc`, `orderDim_prod_le` …

**Literature-linked results**

- *theorem, close match* — Cardinal Dushnik–Miller realizer/chain-product equivalence, projection to extended dimension in ℕ∞, cardinality upper bound, dimension 2 of nontrivial antichains, and infinite dimension of P(ℕ). (5 declarations; Dushnik & Miller 1941)
- *theorem, close match* — Extension of product subadditivity, Kirby Baker's bounded-product additivity, Hiraguchi's lexicographic sum formula, and top/bottom adjunction invariance to arbitrary (possibly infinite) posets. (8 declarations; Harzheim 2005)
- *theorem, close match* — Finite-subposet compactness formulas for extended absorbency and bounded dimension, and exact additivity of bounded dimension under direct products. (3 declarations; Bergman 2023)

**Sources**: [Harzheim 2005](https://doi.org/10.1007/b104891), *Ordered Sets*; Trotter 1992, *Combinatorics and Partially Ordered Sets: Dimension Theory*; [Dushnik & Miller 1941](https://doi.org/10.2307/2371374), *Partially ordered sets*; [Bergman 2023](https://doi.org/10.48550/arxiv.2312.12615), *Some frustrating questions on dimensions of products of posets*


### Connected Posets, Extremal Adjunctions, and Hiraguchi's Lexicographic Sum Formula

`PaperLib.Order.Dimension.LexSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Dimension/LexSum.lean) · 60 public theorems · 10 definitions · 903 lines

This module develops the connectedness, extremal-adjunction, disjoint-sum, and lexicographic-sum theory of Dushnik–Miller order dimension for partially ordered sets:

1. **Poset connectedness and connected-component decomposition** (`Order.IsConnectedPoset`, `Order.isConnectedPoset_iff_reflTransGen`, `Order.isConnectedPoset_iff_not_orderIso_sum`, `Order.exists_orderIso_sigma_connected`): equivalence between subset-partition connectedness, comparability-walk connectedness, and binary disjoint-sum indecomposability; invariance under `OrderIso` and `OrderDual`; connectedness of posets with least or greatest elements; and canonical decomposition of every finite nonempty poset into a finite disjoint sum of connected components.
2. **Canonical embeddings, order duals, top/bottom adjunction commutativity, and product distributivity** (`OrderEmbedding.sigmaMk`, `OrderEmbedding.sigmaLexSection`, `OrderIso.sigmaLexOrderDual`, `OrderIso.withBotWithTop`, `OrderIso.sigmaProdDistrib`, `OrderIso.sumProdDistrib`, `OrderIso.uniqueSigma`): fiber and section order embeddings into disjoint and lexicographic sums, order-duality bridge for `Σₗ` (complementing Mathlib's `WithTop.toDualBotEquiv` and `WithBot.toDualTopEquiv`), commutativity `WithBot (WithTop P) ≃o WithTop (WithBot P)` of bottom and top adjunctions, distributivity of direct products over indexed and binary disjoint sums, and singleton-index disjoint-sum contraction.
3. **Hiraguchi's lexicographic sum formula, disjoint sums, and top/bottom invariance** (`Order.posetDim_sigmaLex`, `Order.posetDim_sigmaLex_fin`, `Order.posetDim_sumLex`, `Order.posetDim_sigma_punit`, `Order.posetDim_sigma_of_two_le`, `Order.posetDim_sigma_of_two_le_posetDim`, `Order.posetDim_sum`, `Order.posetDim_withTop_of_nontrivial`, `Order.posetDim_withBot_of_nontrivial`): exact dimension formulas for indexed lexicographic sums, binary ordinal sums, antichains, indexed and binary disjoint sums, and one- or two-sided extremal adjunctions on nontrivial finite posets, together with singleton sharpness witnesses (`Order.posetDim_withTop_of_subsingleton`, `Order.posetDim_withBot_of_subsingleton`, `Order.posetDim_punit_lt_withTop`, `Order.posetDim_punit_lt_withBot`).

**Main declarations**

- `Order.IsConnectedPoset`, `Order.isConnectedPoset_iff_reflTransGen`, `Order.isConnectedPoset_iff_not_orderIso_sum`, `Order.not_isConnectedPoset_sum`, `OrderIso.isConnectedPoset_iff`, `Order.isConnectedPoset_orderDual_iff`: poset connectedness, its comparability-walk and disjoint-sum characterizations, and isomorphism/duality invariance.
- `Order.isConnectedPoset_of_subsingleton`, `Order.isConnectedPoset_of_exists_isBot`, `Order.isConnectedPoset_of_orderBot`, `Order.isConnectedPoset_of_exists_isTop`, `Order.isConnectedPoset_of_orderTop`, `Order.isConnectedPoset_withTop`, `Order.isConnectedPoset_withBot`: sufficient conditions for poset connectedness.
- `Order.exists_orderIso_sigma_connected`: finite connected-component decomposition $P \simeq_o \Sigma_{i : \mathrm{Fin}\,n} C_i$.
- `OrderEmbedding.sigmaMk`, `OrderEmbedding.sigmaLexSection`, `OrderIso.sigmaLexOrderDual`, `OrderIso.uniqueSigma`: structural embeddings and order isomorphisms for disjoint and lexicographic dependent sums.
- `OrderIso.withBotWithTop`: commutativity order isomorphism for `WithBot` and `WithTop`.
- `OrderIso.sigmaProdDistrib`, `OrderIso.sumProdDistrib`: distributivity of products over disjoint sums.
- `Order.posetDim_sigmaLex`, `Order.posetDim_sigmaLex_fin`, `Order.posetDim_sumLex`, `Order.posetDim_sumLex_of_nontrivial`: Hiraguchi's lexicographic sum formula and binary ordinal sum formulas.
- `Order.posetDim_sigma_punit`, `Order.posetDim_of_forall_le_imp_eq`, `Order.posetDim_sigma_of_two_le`, `Order.posetDim_sigma_of_two_le_posetDim`, `Order.exists_posetDim_eq_of_three_le_posetDim_sigma`, `Order.posetDim_sum`: dimension formulas for antichains and finite disjoint sums.
- `Order.posetDim_withTop_of_nontrivial`, `Order.posetDim_withBot_of_nontrivial`, `Order.posetDim_withBot_withTop_of_nontrivial`, `Order.posetDim_withTop_withBot_of_nontrivial`, `Order.posetDim_withTop_of_subsingleton`, `Order.posetDim_withBot_of_subsingleton`, `Order.posetDim_punit_lt_withTop`, `Order.posetDim_punit_lt_withBot`: top/bottom invariance on nontrivial finite posets and singleton sharpness.

**Literature-linked results**

- *theorem, close match* — Connected-component decomposition of finite posets, Hiraguchi's lexicographic sum formula dim(Σ_{i∈I} Q_i) = max(dim(I), max_i dim(Q_i)), disjoint-sum dimension formula, and dimension invariance under adjoining a top or bottom element to a nontrivial poset. (9 declarations; Trotter 1992)
- *theorem, close match* — Dimension formulas for lexicographic compositions and extremal adjunctions on finite posets. (2 declarations; Hiraguchi 1951)

**Sources**: Trotter 1992, *Combinatorics and Partially Ordered Sets: Dimension Theory*; [Harzheim 2005](https://doi.org/10.1007/b104891), *Ordered Sets*; [Hiraguchi 1951](https://doi.org/10.24517/00011543), *On the Dimension of Partially Ordered Sets*


### Direct Products, Kirby Baker's Theorem, Standard Examples, and Absorbency

`PaperLib.Order.Dimension.Product` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Dimension/Product.lean) · 79 public theorems · 12 definitions · 984 lines

This module develops the theory of Dushnik–Miller order dimension on finite direct products, standard examples, and chain-product absorbency:

1. **General product bounds, Kirby Baker's theorem, and Boolean hypercubes** (`Order.posetDim_left_le_prod`, `Order.posetDim_right_le_prod`, `Order.max_posetDim_le_prod`, `Order.posetDim_prod_le`, `Order.posetDim_pi_le`, `Order.posetDim_prod_of_exists_isBot_isTop`, `Order.posetDim_prod_of_boundedOrder`, `Order.posetDim_pi_fin_two`, `Order.posetDim_pi_bool`): coordinate-slice lower bounds, tuple-concatenation subadditivity, Kirby Baker's exact additivity $\dim(P \times Q) = \dim(P) + \dim(Q)$ for finite posets with least and greatest elements via the Kelly–Trotter realizer partition, and $\dim(\mathbf{2}^n) = n$.
2. **Standard examples $S_n$ and two-chain absorption** (`Order.StandardExample`, `OrderIso.standardExampleTwo`, `Order.posetDim_standardExample`, `Order.posetDim_chain_prod_chain_prod_standardExample`, `Order.posetDim_fin_two_prod_fin_two_prod_standardExample_two`): the crown-like height-$2$ poset $S_n$ of cardinality $2n$, exact dimension $\dim(S_n) = n$ for $n \ge 2$ (with $\dim(S_0) = 0$ and $\dim(S_1) = 2$), two-chain absorption $\dim((T_0 \times T_1) \times S_n) = n$ for $n \ge 3$ and finite nonempty chains $T_0, T_1$, and sharpness at $n = 2$ via $S_2 \simeq_o \mathbf{2} \oplus \mathbf{2}$ and $\dim((\mathbf{2} \times \mathbf{2}) \times S_2) = 3$.
3. **Absorbency of finite nonempty posets** (`Order.AbsorbsChainArity`, `Order.posetAbsorbency`, `Order.absorbsChainArity_iff_univ`, `Order.le_posetAbsorbency_iff`, `Order.posetAbsorbency_le_posetDim`, `Order.posetAbsorbency_eq_zero_of_boundedOrder`, `Order.two_le_posetAbsorbency_standardExample`, `Order.posetAbsorbency_standardExample_two`): universe-invariant absorbed chain arities $\mathcal{A}(P)$, downward closure and upper bound $\mathrm{abs}(P) \le \dim(P)$, vanishing absorbency on bounded posets, $\mathrm{abs}(S_n) \ge 2$ for $n \ge 3$, and $\mathrm{abs}(S_2) = 1$.

**Main declarations**

- `Order.posetDim_left_le_prod`, `Order.posetDim_right_le_prod`, `Order.max_posetDim_le_prod`, `Order.posetDim_prod_comm`, `Order.posetDim_prod_assoc`, `Order.posetDim_prod_le`, `Order.posetDim_pi_le`, `Order.posetDim_prod_of_subsingleton_left`, `Order.posetDim_prod_of_subsingleton_right`: general product dimension bounds and symmetries.
- `Order.posetDim_prod_of_exists_isBot_isTop`, `Order.posetDim_prod_of_boundedOrder`, `Order.posetDim_pi_of_boundedOrder`, `Order.posetDim_pi_fin_two`, `Order.posetDim_pi_bool`, `Order.posetDim_fin_two_prod_fin_two`: Kirby Baker's theorem and Boolean hypercube dimensions.
- `Order.StandardExample`, `Order.StandardExample.atom`, `Order.StandardExample.coatom`, `OrderIso.standardExampleTwo`, `Order.posetDim_standardExample_zero`, `Order.posetDim_standardExample_one`, `Order.posetDim_standardExample`, `Order.posetDim_chain_prod_chain_prod_standardExample`, `Order.posetDim_fin_two_prod_fin_two_prod_standardExample`, `Order.posetDim_chain_prod_standardExample_two`, `Order.posetDim_fin_two_prod_fin_two_prod_standardExample_two`: standard examples $S_n$, their dimension, two-chain absorption for $n \ge 3$, and sharpness at $n = 2$.
- `Order.AbsorbsChainArity`, `Order.absorbsChainArity_iff_univ`, `Order.absorbsChainArity_zero`, `Order.AbsorbsChainArity.antitone`, `Order.AbsorbsChainArity.le_posetDim`, `Order.exists_isGreatest_absorbsChainArity`, `Order.posetAbsorbency`, `Order.isGreatest_posetAbsorbency`, `Order.posetAbsorbency_eq_sSup`, `Order.absorbsChainArity_posetAbsorbency`, `Order.le_posetAbsorbency_iff`, `Order.posetAbsorbency_le_posetDim`, `OrderIso.posetAbsorbency_eq`, `Order.posetAbsorbency_orderDual`, `Order.posetAbsorbency_eq_zero_of_exists_isBot_isTop`, `Order.posetAbsorbency_eq_zero_of_boundedOrder`, `Order.two_le_posetAbsorbency_standardExample`, `Order.posetAbsorbency_standardExample_two`: chain-product absorbency and its behavior on bounded posets and standard examples.

**Literature-linked results**

- *theorem, exact match* — Exact order dimension dim(S_n) = n for n ≥ 2 and dimension n of the Boolean hypercube 2^n. (3 declarations; Dushnik & Miller 1941)
- *theorem, close match* — Product subadditivity and Kirby Baker's additivity theorem dim(P × Q) = dim(P) + dim(Q) for finite bounded posets (proved via the Kelly–Trotter realizer partition). (4 declarations; Kelly & Trotter 1982)
- *theorem, close match* — Two-chain absorption dim((T₀ × T₁) × S_n) = n for standard examples S_n with n ≥ 3 (and sharpness dim((2 × 2) × S₂) = 3 at n = 2). (3 declarations; Kelly 1981)
- *theorem, close match* — Basic bounds on chain-product absorbency, vanishing absorbency on bounded posets, abs(S_n) ≥ 2 for n ≥ 3, and abs(S₂) = 1. (4 declarations; Bergman 2023)

**Sources**: Trotter 1992, *Combinatorics and Partially Ordered Sets: Dimension Theory*; [Dushnik & Miller 1941](https://doi.org/10.2307/2371374), *Partially ordered sets*; [Kelly & Trotter 1982](https://doi.org/10.1007/978-94-009-7798-3_5), *Dimension Theory for Ordered Sets*; [Kelly 1981](https://doi.org/10.1016/0012-365x(81)90203-x), *On the dimension of partially ordered sets*; [Bergman 2023](https://doi.org/10.48550/arxiv.2312.12615), *Some frustrating questions on dimensions of products of posets*


### Cyclic Permutation Order and Planar-Map Rotation Lifting

`PaperLib.Order.Dimension.SchnyderShelling.RotationLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Dimension/SchnyderShelling/RotationLift.lean) · 24 public theorems · 3 definitions · 855 lines

Develops forward cyclic-order and linear-arc predicates along permutations together with monotone rotation-cycle lifting across vertex deletion and facial chord splitting for `PlanarMap`:

- `permCyclicOrder`, `permIntervalLt`: strict forward cyclic order and linear arc order along finite cycles of a permutation `σ : Equiv.Perm α`.
- `permIntervalLt_of_mono_index`, `permCyclicOrder_of_mono_index`, `exists_minimalPeriod_rot`: lifting along strictly increasing cycle embeddings and minimal rotation periods in `PlanarMap`.
- `deleteVertex_rot_lift_cycle`, `deleteVertex_permCyclicOrder_lift`, `deleteVertex_permIntervalLt_lift`: rotation-cycle and arc lifting from `M.deleteVertex h2 v₀` to `M`.
- `chordSplit_rot_eq_away₁`, `chordSplit_rot_join₁`, `chordSplit_permCyclicOrder_lift₁`, `chordSplit_permIntervalLt_lift₁`, `chordSplitSwap`: facial rotation-cycle and arc lifting across `PlanarMap.ChordSplit`.

**Public declarations** (extracted from source; the module docstring lists none)

`permCyclicOrder`, `permIntervalLt`, `minimalPeriod_eq_of_eq`, `pow_inj_of_minimalPeriod`, `permCyclicOrder.rotate`, `permCyclicOrder.of_rotate`, `permCyclicOrder_of_lt`, `permIntervalLt_of_minimalPeriod`, `permIntervalLt.trans`, `permIntervalLt.ne`, `permIntervalLt.cyclicOrder`, `permIntervalLt_of_mono_index`, `permCyclicOrder_of_mono_index`, `exists_minimalPeriod_rot`, `deleteVertex_rot_lift_cycle`, `deleteVertex_permCyclicOrder_lift`, `deleteVertex_permIntervalLt_lift`, `chordSplitSwap`, `chordSplitSwap_V₁`, `chordSplitSwap_V₂`, `chordSplit_rot_eq_away₁`, `chordSplit_permCyclicOrder_lift₁`, `chordSplit_permIntervalLt_lift₁`, `chordSplit_rot_join₁`, `chordSplit_permIntervalLt_join₁_left`, `chordSplit_permIntervalLt_join₁_right`, `chordSplit_permIntervalLt_join₁_cross`

**Literature-linked results**

- *theorem, close match* — Local cyclic permutation order and arc-lifting lemmas for planar map vertex deletion and chord splitting. (13 declarations; Schnyder 1989)

**Sources**: [Felsner 2004](https://doi.org/10.1007/978-3-322-80303-0), *Geometric Graphs and Arrangements*; [Schnyder 1989](https://doi.org/10.1007/bf00353652), *Planar graphs and poset dimension*


### Linear-Order Pullbacks, Acyclicity Lifting, and Near-Triangulation Shelling Geometry

`PaperLib.Order.Dimension.SchnyderShelling.ShellGeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Dimension/SchnyderShelling/ShellGeometry.lean) · 6 public theorems · 1 definitions · 346 lines

Provides order-theoretic and planar-map shelling geometry helpers in `namespace PaperLib.Order.Dimension` under standard Lean axioms:

- `isLinearOrder_comap`, `isLinearOrder_of_lt_map`: linear-order pullbacks along injections.
- `irrefl_transGen_no_in`, `irrefl_transGen_no_out`: acyclicity lifting across a sink/source vertex.
- `card_three_geom`: outer-cycle structure of a `2`-connected planar map on `3` vertices.
- `DeleteVertexShellGeom`, `exists_deleteVertexShellGeom`: full outer-cycle and fan-neighborhood geometry around the predecessor outer vertex `v₂ = (M.facePerm⁻¹ d_out).fst`.

**Public declarations** (extracted from source; the module docstring lists none)

`isLinearOrder_comap`, `isLinearOrder_of_lt_map`, `irrefl_transGen_no_in`, `irrefl_transGen_no_out`, `card_three_geom`, `DeleteVertexShellGeom`, `exists_deleteVertexShellGeom`

**Literature-linked results**

- *theorem, close match* — Triangle base-case outer-face cycle and outer-vertex deletion fan geometry for 2-connected planar near-triangulations. (7 declarations; Schnyder 1989)

**Sources**: [Felsner 2004](https://doi.org/10.1007/978-3-322-80303-0), *Geometric Graphs and Arrangements*; [Schnyder 1989](https://doi.org/10.1007/bf00353652), *Planar graphs and poset dimension*


### Schnyder Woods and Near-Triangulation Shelling Orders

`PaperLib.Order.Dimension.SchnyderWoodShelling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Dimension/SchnyderWoodShelling.lean) · 18 public theorems · 4 definitions · 1,494 lines

Develops the vertex-deletion shelling machinery for Schnyder woods and `3`-element vertex-order realizers on finite `2`-connected planar near-triangulations in `namespace PaperLib.Order.Dimension` under standard Lean axioms (building on `permCyclicOrder` and `permIntervalLt` from `PaperLib.Order.Dimension.SchnyderShelling.RotationLift`):

- `schnyderStep`, `schnyderStep_iff`, `SchnyderWood`: directed parent-tree steps and full Schnyder-wood axioms on `(M, d_out)` (root-targeting, pairwise edge-disjointness, edge covering, acyclicity, and local `M.rot` cyclic-order conditions around interior and non-root outer vertices).
- `linearOrderInsertCut`, `isLinearOrder_linearOrderInsertCut`: cut-insertion combinator extending a linear order on `V₁` by a linear order on `V₁ᶜ` at a downward-closed cut `C : V₁ → Prop`, with `@[simp]` characterizing lemmas (`linearOrderInsertCut_mem_mem`, `linearOrderInsertCut_mem_nmem`, `linearOrderInsertCut_nmem_mem`, and `linearOrderInsertCut_nmem_nmem`), plus strict-comparison equivalences (`linearOrderInsertCut_strict_mem_mem`, `linearOrderInsertCut_strict_nmem_nmem`, `linearOrderInsertCut_strict_mem_nmem`, `linearOrderInsertCut_strict_nmem_mem`).
- `IsNearTriRealizer`: `3`-element vertex-order family realizing all vertex-vertex and edge-vertex pairs while preserving outer-face monotonicity and outer-triangle coverage.
- `schnyderWood_nearTri_card_three`, `nearTriRealizer_card_three`, `schnyderWood_nearTri_deleteVertex_step`, `nearTriRealizer_deleteVertex_step`, `exists_schnyderWood_completeGraph_fin3`, `exists_nearTriRealizer_completeGraph_fin3`: decoupled base cases (`|V| = 3`), chordless outer-vertex deletion steps, and concrete `K_3` witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`schnyderStep`, `schnyderStep_iff`, `SchnyderWood`, `SchnyderWood.parent_zero_ne_snd`, `SchnyderWood.parent_one_ne_fst`, `IsNearTriRealizer`, `linearOrderInsertCut`, `isLinearOrder_linearOrderInsertCut`, `linearOrderInsertCut_mem_mem`, `linearOrderInsertCut_mem_nmem`, `linearOrderInsertCut_nmem_mem`, `linearOrderInsertCut_nmem_nmem`, `linearOrderInsertCut_strict_mem_mem`, `linearOrderInsertCut_strict_nmem_nmem`, `linearOrderInsertCut_strict_mem_nmem`, `linearOrderInsertCut_strict_nmem_mem`, `schnyderWood_nearTri_card_three`, `nearTriRealizer_card_three`, `schnyderWood_nearTri_deleteVertex_step`, `nearTriRealizer_deleteVertex_step`, `exists_schnyderWood_completeGraph_fin3`, `exists_nearTriRealizer_completeGraph_fin3`

**Literature-linked results**

- *theorem, close match* — Decoupled triangle base cases and outer-vertex deletion shelling steps lifting Schnyder woods (including local M.rot cyclic-order invariants) and 3-realizers across chordless outer-vertex removal. (7 declarations; Schnyder 1989)

**Sources**: [Felsner 2004](https://doi.org/10.1007/978-3-322-80303-0), *Geometric Graphs and Arrangements*; [Schnyder 1989](https://doi.org/10.1007/bf00353652), *Planar graphs and poset dimension*


### Direct Products of Standard Examples and Exact Absorbency

`PaperLib.Order.Dimension.StandardExampleProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Dimension/StandardExampleProduct.lean) · 5 public theorems · 16 definitions · 790 lines

This module proves Trotter's 1985 exact product-dimension formula for standard examples and determines their exact chain-product absorbency under standard Lean axioms:

1. **Upper bound via Boolean hypercube embedding and two-chain absorption**: for $m \ge 3$, $S_m$ order-embeds into the Boolean hypercube $\mathbf{2}^m \simeq_o (\mathbf{2} \times \mathbf{2}) \times \mathbf{2}^{m - 2}$ by sending minimal elements $a_i$ to singletons and maximal elements $b_j$ to co-singletons, yielding $\dim(S_n \times S_m) \le n + m - 2$ for $n, m \ge 3$ from two-chain absorption (`Order.posetDim_fin_two_prod_fin_two_prod_standardExample`).
2. **Trotter's lower bound and exact dimension of $S_n \times S_m$**: classifying each linear extension in a $d$-realizer of $S_n \times S_m$ according to the subgrid pairs $(i, j)$ whose diagonal inversion $(b_i, b_j) <_{L_r} (a_i, a_j)$ it realizes partitions `[d] = R ⊔ C ⊔ W`, and either an uncovered subgrid yields $n + m - 1 \le d$ or a fully covered coordinate feeds a double-counting bound over off-diagonal triples `(i, k, j)` forcing $n + m - 2 \le d$.
3. **Bergman's absorbency bound and exact absorbency of $S_n$**: whenever a finite partial order $P$ absorbs $k$ finite nonempty chains, any finite nonempty partial order $Q$ satisfies $\dim(P \times Q) \le \dim(P) + \max(\dim(Q) - k, 0)$, whence $\dim(S_n \times S_n) = 2n - 2$ forces $\mathrm{abs}(S_n) = 2$ for every $n \ge 3$.

**Main results**

- `Order.posetDim_standardExample_prod`: Trotter's theorem $\dim(S_n \times S_m) = n + m - 2$ for all $n, m \ge 3$.
- `Order.posetDim_standardExample_prod_self`: self-product formula $\dim(S_n \times S_n) = 2n - 2$ for $n \ge 3$.
- `Order.posetDim_prod_le_add_sub_of_absorbsChainArity`, `Order.posetDim_prod_le_add_sub_posetAbsorbency`: Bergman's absorbency upper bound $\dim(P \times Q) \le \dim(P) + \max(\dim(Q) - k, 0)$ and its specialization to `posetAbsorbency P`.
- `Order.posetAbsorbency_standardExample`: exact absorbency $\mathrm{abs}(S_n) = 2$ for $n \ge 3$.

**Literature-linked results**

- *theorem, exact match* — Trotter's exact product-dimension formula dim(S_n × S_m) = n + m − 2 for standard examples with n, m ≥ 3. (2 declarations; Trotter 1985)
- *theorem, close match* — Bergman's absorbency product upper bound dim(P × Q) ≤ dim(P) + (dim(Q) − abs(P)) and resulting exact evaluation abs(S_n) = 2 for n ≥ 3. (3 declarations; Bergman 2023)

**Sources**: Trotter 1992, *Combinatorics and Partially Ordered Sets: Dimension Theory*; [Trotter 1985](https://doi.org/10.1016/0012-365x(85)90146-3), *The dimension of the Cartesian product of partial orders*; [Bergman 2023](https://doi.org/10.48550/arxiv.2312.12615), *Some frustrating questions on dimensions of products of posets*


