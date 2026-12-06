# Fintype

Area `PaperLib.Data.Fintype` of DeepMind's PaperLib: 7 modules, 153 public theorems, 40 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CutOrientation/Basic` | 47 | Three-Dimensional Simplicial Complexes, Cut Orientations, and Triangular Prisms |
| `Distribution/Basic` | 25 | Indexed Set Distributions and Finite Partition Combinatorics |
| `DoubleCount` | 8 | Fiberwise Identities and Two-Regime Double-Counting on Finite Products |
| `Fiber` | 17 | Structural Calculus, Collision Counts, and Pigeonhole Bounds for Occurrence Counts |
| `Moments` | 17 | Moment, Markov, and Paley–Zygmund Inequalities on Finite Types |
| `OrderStatistic` | 25 | Order Statistics on Finite Types |
| `Subtype` | 14 | Subtype Cardinality Calculus for `Nat.card` |

### Three-Dimensional Simplicial Complexes, Cut Orientations, and Triangular Prisms

`PaperLib.Data.Fintype.CutOrientation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Fintype/CutOrientation/Basic.lean) · 47 public theorems · 30 definitions · 662 lines

This module provides reusable foundations for finite simplicial complexes in ordered vector spaces, binary face-cut orientations on extruded quadrilateral faces, and vertex-preserving tetrahedral decompositions of triangular prisms over standard Lean axioms:

1. **Euclidean 3-Space and Finite Simplicial Complexes**:
- `Fintype.Euclid3 := EuclideanSpace ℝ (Fin 3)`, coordinate constructors `Fintype.mkEuclid3` and `Fintype.ofFnEuclid3`, and coordinate-wise extensionality/summation lemmas.
- `Fintype.simplexDownClosure`, `Fintype.simplicialComplexOfTets`, `Fintype.simplicialComplexOfEmbeddedTets`, and affine transport `Fintype.simplicialComplexMapAffine` for `Geometry.SimplicialComplex`.
2. **Binary Face-Cut Orientations (`Fintype.CutOrientation`)**:
- Rising (`Fintype.CutOrientation.rising`) and falling (`Fintype.CutOrientation.falling`) diagonal cut orientations across an extruded quadrilateral face together with the involution `Fintype.CutOrientation.flip`.
3. **Reference Triangular Prism Geometry and Tetrahedral Decompositions**:
- Six-vertex combinatorial prism `Fintype.PrismVertex := Fin 3 × Bool`, reference embedding `Fintype.prismEmbed` into `Fintype.unitPrismSet ⊆ Fintype.Euclid3`, triangular bases, quadrilateral lateral faces, original prism edges, diagonal face cuts, cut configurations `Fintype.PrismCutConfig`, meeting-cut and degeneracy predicates, vertex-preserving tetrahedral decompositions `Fintype.PrismTetDecomposition`, three-tetrahedron decompositions `Fintype.PrismThreeTetDecomposition`, and affine simplicial-complex realizations.

**Public declarations** (extracted from source; the module docstring lists none)

`Euclid3`, `mkEuclid3`, `ofFnEuclid3`, `ofFnEuclid3_apply`, `mkEuclid3_zero`, `mkEuclid3_one`, `mkEuclid3_two`, `euclid3_ext`, `euclid3_sum_apply`, `simplexDownClosure`, `mem_simplexDownClosure`, `isRelLowerSet_simplexDownClosure`, `simplicialComplexOfTets`, `simplicialComplexOfTets_faces`, `simplicialComplexOfTets_space`, `simplicialComplexOfEmbeddedTets`, `simplicialComplexOfEmbeddedTets_space`, `simplicialComplexMapAffine`, `mem_simplicialComplexMapAffine_faces`, `simplicialComplexMapAffine_space`, `CutOrientation`, `card_cutOrientation`, `CutOrientation.flip`, `CutOrientation.flip_rising`, `CutOrientation.flip_falling`, `CutOrientation.flip_flip`, `CutOrientation.flip_ne_self`, `CutOrientation.self_ne_flip`, `CutOrientation.eq_flip_iff`, `PrismVertex`, `card_prismVertex`, `prismBase2D`, `prismBase2D_zero`, `prismBase2D_one`, `prismBase2D_two`, `prismEmbed`, `prismEmbed_zero`, `prismEmbed_one`, `prismEmbed_two`, `prismEmbed_injective` …

**Sources**: [De Loera, Rambau & Santos 2010](https://doi.org/10.1007/978-3-642-12971-1), *Triangulations: Structures for Algorithms and Applications*; [Munkres 2018](https://doi.org/10.1201/9780429493911), *Elements of Algebraic Topology*


### Indexed Set Distributions and Finite Partition Combinatorics

`PaperLib.Data.Fintype.Distribution.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Fintype/Distribution/Basic.lean) · 25 public theorems · 8 definitions · 397 lines

This module develops indexed set distributions—families `K : A → Set R` of pairwise disjoint subsets of a ground set `R` whose union is `Set.univ` (equivalently, `A`-labeled partitions of `R` allowing empty cells)—together with their canonical equivalence to assignment maps `R → A`, finite cardinality formulas, and pairwise subset-swap operations.

**Main definitions**

- `PaperLib.Fintype.IsDistribution`: predicate characterizing `A`-indexed families `K : A → Set R` of pairwise disjoint subsets covering `Set.univ`.
- `PaperLib.Fintype.Distribution`: bundled `A`-indexed distributions of `R`, equipped with `FunLike`, `Nonempty`, `Finite`, and `Fintype` instances, together with `PaperLib.Fintype.Distribution.ofIsDistribution`, `PaperLib.Fintype.Distribution.owner`, `PaperLib.Fintype.Distribution.equivFun`, `PaperLib.Fintype.Distribution.const`, and `PaperLib.Fintype.Distribution.swap`.
- `PaperLib.Fintype.swapBundles`: pairwise subset-swap operation on families `K : A → Set R`.

**Main results**

- `PaperLib.Fintype.isDistribution_iff`, `PaperLib.Fintype.IsDistribution.disjoint`, `PaperLib.Fintype.IsDistribution.iUnion_eq_univ`, `PaperLib.Fintype.IsDistribution.eq_of_mem`, `PaperLib.Fintype.IsDistribution.existsUnique_owner`: characterization and elimination lemmas for indexed distributions.
- `PaperLib.Fintype.Distribution.toFun_eq_coe`, `PaperLib.Fintype.Distribution.coe_mk`, `PaperLib.Fintype.Distribution.disjoint`, `PaperLib.Fintype.Distribution.iUnion_eq_univ`, `PaperLib.Fintype.Distribution.isDistribution`, `PaperLib.Fintype.Distribution.coe_ofIsDistribution`, `PaperLib.Fintype.Distribution.existsUnique_owner`, `PaperLib.Fintype.Distribution.mem_owner_iff`, `PaperLib.Fintype.Distribution.mem_self_owner`, `PaperLib.Fintype.Distribution.equivFun_apply`, `PaperLib.Fintype.Distribution.equivFun_symm_apply`, `PaperLib.Fintype.Distribution.const_apply`, `PaperLib.Fintype.Distribution.owner_const`: owner and equivalence interface for `PaperLib.Fintype.Distribution`.
- `PaperLib.Fintype.Distribution.card_eq`, `PaperLib.Fintype.Distribution.nat_card_eq`: exact cardinality formulas `|Distribution A R| = |A| ^ |R|` via `Fintype.card` and `Nat.card`.
- `PaperLib.Fintype.swapBundles_apply_left`, `PaperLib.Fintype.swapBundles_apply_right`, `PaperLib.Fintype.swapBundles_apply_ne`, `PaperLib.Fintype.isDistribution_swapBundles`, `PaperLib.Fintype.Distribution.coe_swap`: closure of indexed distributions under pairwise subset swaps.

**Sources**: Enderton 1977, *Elements of Set Theory*; Stanley 2012, *Enumerative Combinatorics, Volume 1*


### Fiberwise Identities and Two-Regime Double-Counting on Finite Products

`PaperLib.Data.Fintype.DoubleCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Fintype/DoubleCount.lean) · 8 public theorems · 0 definitions · 305 lines

This module establishes fiberwise cardinality identities for subtypes of finite product types `α × β`, uniform fiber upper and lower bounds over ordered semirings, and two-regime regular/exceptional double-counting inequalities over ordered semirings and `ℕ`. All results are proved unconditionally under standard Lean axioms.

**Main results**

- `PaperLib.Nat.card_prod_subtype_eq_sum_left`: fiberwise decomposition of `Nat.card {p : α × β // S p}` as a sum over the first coordinate `a : α`.
- `PaperLib.Nat.card_prod_subtype_eq_sum_right`: fiberwise decomposition of `Nat.card {p : α × β // S p}` as a sum over the second coordinate `b : β`.
- `PaperLib.Nat.card_prod_subtype_le_of_forall_le`: uniform upper bound `(Nat.card β : R) * m` on `(Nat.card {p : α × β // S p} : R)` from fiberwise upper bounds over `b : β`.
- `PaperLib.Nat.le_card_prod_subtype_of_forall_le`: uniform lower bound `(Nat.card β : R) * m` on `(Nat.card {p : α × β // S p} : R)` from fiberwise lower bounds over `b : β`.
- `PaperLib.Finset.sum_filter_card_filter_prod_le`: filtered fiber-sum upper bound over `Fintype` slices with coefficients in an ordered semiring.
- `PaperLib.Nat.card_prod_subtype_le_add_mul`: two-regime product subtype double-counting bound over an ordered semiring.
- `PaperLib.Nat.card_prod_subtype_le_mul_add_mul`: natural-number two-regime product subtype double-counting bound retaining the regular-locus factor `Nat.card {b : β // X b}`.
- `PaperLib.Nat.card_prod_subtype_le_mul_add_card_mul`: natural-number two-regime product subtype double-counting bound with coarse regular-locus factor `Nat.card β`.

**Sources**: [Aigner 1997](https://doi.org/10.1007/978-3-642-59101-3), *Combinatorial theory*; Stanley 2012, *Enumerative Combinatorics, Volume 1*


### Structural Calculus, Collision Counts, and Pigeonhole Bounds for Occurrence Counts

`PaperLib.Data.Fintype.Fiber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Fintype/Fiber.lean) · 17 public theorems · 0 definitions · 270 lines

This file extends `Function.occCount` from `TauCeti.Data.Fintype.Fiber` with zero and full-card characterizations, functoriality under domain and codomain equivalences, product and coproduct identities, bilinear and diagonal collision-counting identities with Cauchy-Schwarz lower bounds, and decidability-free pigeonhole principles over `Finite` types.

**Main declarations**

- `Function.occCount_eq_zero_iff`: a finite fiber has occurrence count zero iff no element maps to the target value.
- `Function.occCount_le_card`: every occurrence count on a finite domain is at most `Nat.card X`.
- `Function.occCount_eq_card_iff`: an occurrence count on a finite domain equals `Nat.card X` iff the map is constant with that value.
- `Function.occCount_comp_equiv`: precomposing with an equivalence preserves occurrence counts.
- `Function.occCount_equiv_comp`: postcomposing with an equivalence preserves occurrence counts.
- `Function.occCount_prodMap`: occurrence counts of `Prod.map` factor as products.
- `Function.occCount_sumElim`: occurrence counts of `Sum.elim` on finite fibers add.
- `Function.sum_occCount_univ`: summing occurrence counts over a `Fintype` codomain recovers `Nat.card X`.
- `Function.card_eq_sum_occCount_sq`: the number of coincidences `f p.1 = g p.2` equals the inner product of occurrence counts.
- `Function.card_self_eq_sum_occCount_sq`: the number of self-collisions `f p.1 = f p.2` equals the sum of squared occurrence counts.
- `Function.sq_card_le_card_mul_sum_occCount_sq`: Cauchy-Schwarz lower bound on the sum of squared occurrence counts over a finite set covering the range.
- `Function.sq_card_le_card_mul_card_eq`: decidability-free Cauchy-Schwarz lower bound on the collision cardinality `Nat.card {p : X × X // f p.1 = f p.2}`.
- `Function.exists_lt_occCount_of_mul_lt_card`: strict upper pigeonhole principle for `occCount`.
- `Function.exists_le_occCount_of_mul_le_card`: non-strict upper pigeonhole principle for `occCount`.
- `Function.exists_occCount_lt_of_card_lt_mul`: strict lower pigeonhole principle for `occCount`.
- `Function.exists_occCount_le_of_card_le_mul`: non-strict lower pigeonhole principle for `occCount`.
- `Function.occCount_zmod4_to_zmod3_witness`: concrete collision-count and pigeonhole witness on `ZMod 4 → ZMod 3`.

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Bollobás 1986](https://openalex.org/W97263645), *Combinatorics: Set Systems, Hypergraphs, Families of Vectors, and Combinatorial Probability*


### Moment, Markov, and Paley–Zygmund Inequalities on Finite Types

`PaperLib.Data.Fintype.Moments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Fintype/Moments.lean) · 17 public theorems · 0 definitions · 439 lines

This file develops division-free first-moment (Markov and reverse Markov) inequalities, centered second-moment identities, Chebyshev's inequality, support Cauchy–Schwarz, and Paley–Zygmund lower tail bounds for functions on a finite type `α`.

**Main declarations**

- `Fintype.card_subtype_nsmul_le_sum`: additive-monoid Markov inequality `Nat.card {x : α // t ≤ f x} • t ≤ ∑ x, f x` for nonnegative `f`.
- `Fintype.card_subtype_mul_le_sum`: ordered-semiring Markov inequality `(Nat.card {x : α // t ≤ f x} : R) * t ≤ ∑ x, f x` for nonnegative `f`.
- `Fintype.sum_le_card_subtype_gt_nsmul_add_card_subtype_le_nsmul`: additive-monoid reverse Markov upper bound `∑ x, f x ≤ Nat.card {x // t < f x} • B + Nat.card {x // f x ≤ t} • t`.
- `Fintype.sum_le_card_subtype_gt_mul_add_card_mul`: ordered-semiring reverse Markov inequality `∑ x, f x ≤ (Nat.card {x // t < f x} : R) * B + (Fintype.card α : R) * t` for `0 ≤ t`.
- `Fintype.sum_sub_card_mul_le_card_subtype_gt_mul`: sharp ordered-ring reverse Markov inequality `∑ x, f x - (Fintype.card α : R) * t ≤ (Nat.card {x // t < f x} : R) * (B - t)`.
- `Fintype.sum_card_mul_sub_sq`: division-free centered second-moment identity `∑ x, (card α * f x - ∑ y, f y) ^ 2 = card α * (card α * ∑ x, f x ^ 2 - (∑ x, f x) ^ 2)`.
- `Fintype.sum_sum_sub_sq`: pairwise squared-difference identity `∑ x, ∑ y, (f x - f y) ^ 2 = 2 * (card α * ∑ x, f x ^ 2 - (∑ x, f x) ^ 2)`.
- `Fintype.card_subtype_le_abs_mul_sq_le_sum_sq`: uncentered Chebyshev inequality on a finite type.
- `Fintype.card_subtype_le_abs_sub_mul_sq_le`: Chebyshev inequality centered at an arbitrary shift.
- `Fintype.card_subtype_le_abs_card_mul_sub_sum_mul_sq_le`: division-free empirical-mean Chebyshev variance inequality on a finite type.
- `Fintype.sq_sum_le_card_subtype_ne_zero_mul_sum_sq`: support Cauchy–Schwarz inequality `(∑ x, f x) ^ 2 ≤ (Nat.card {x // f x ≠ 0} : R) * ∑ x, f x ^ 2`.
- `Fintype.sq_sum_sub_card_mul_le_card_subtype_lt_mul_sum_sq`: additive-threshold Paley–Zygmund inequality `(∑ x, f x - card α * t) ^ 2 ≤ (Nat.card {x // t < f x} : R) * ∑ x, f x ^ 2`.
- `Fintype.mul_sq_sum_le_card_subtype_lt_mul_sum_sq`: strict multiplicative Paley–Zygmund inequality `(1 - θ) ^ 2 * (∑ x, f x) ^ 2 ≤ Nat.card {θ * ∑ f < card α * f x} * ∑ x, f x ^ 2`.
- `Fintype.mul_sq_sum_le_card_subtype_le_mul_sum_sq`: non-strict multiplicative Paley–Zygmund inequality `(1 - θ) ^ 2 * (∑ x, f x) ^ 2 ≤ Nat.card {θ * ∑ f ≤ card α * f x} * ∑ x, f x ^ 2`.
- `Fintype.card_subtype_mul_eq_sum_of_zero_or_eq`, `Fintype.sum_sub_card_mul_eq_card_subtype_gt_mul_of_eq_or_eq`, `Fintype.paleyZygmund_support_cauchySchwarz_zmod4_witness`: sharpness equality theorems and concrete `ZMod 4 → ℚ` non-vacuity witness across the moment hierarchy.

**Literature-linked results**

- *theorem, close match* — Division-free finite-type formulations of support Cauchy–Schwarz and the Paley–Zygmund lower tail bound over ordered rings. (4 declarations; Paley & Zygmund 1932)

**Sources**: [Paley & Zygmund 1932](https://doi.org/10.1017/s0305004100010112), *A note on analytic functions in the unit circle*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*


### Order Statistics on Finite Types

`PaperLib.Data.Fintype.OrderStatistic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Fintype/OrderStatistic.lean) · 25 public theorems · 1 definitions · 316 lines

Order statistics of functions `f : ι → α` from an arbitrary finite type `ι` into a linear order `α`, defined canonically via `TauCeti.orderStatistic` and shown to be independent of the choice of enumeration `ι ≃ Fin (Fintype.card ι)`.

**Main declarations**

- `Fintype.orderStatistic`, `Fintype.orderStatistic_def`
- `Fintype.orderStatistic_eq_of_equiv`, `Fintype.orderStatistic_comp_equiv`, `Fintype.orderStatistic_fin`
- `Fintype.orderStatistic_le_iff`, `Fintype.orderStatistic_lt_iff`, `Fintype.orderStatistic_eq_iff`
- `Fintype.card_filter_le_orderStatistic`, `Fintype.card_filter_orderStatistic_le`
- `Fintype.exists_eq_orderStatistic`, `Fintype.orderStatistic_mono`
- `Fintype.orderStatistic_le_of_forall_le`, `Fintype.le_orderStatistic_of_forall_le`, `Fintype.orderStatistic_const`
- `Fintype.orderStatistic_comp_of_monotoneOn`, `Fintype.orderStatistic_comp_of_monotone`
- `Fintype.orderStatistic_add_const`, `Fintype.orderStatistic_const_add`
- `Fintype.orderStatistic_zero`, `Fintype.orderStatistic_last`
- `Fintype.exists_mem_le_orderStatistic_of_card_ge`, `Fintype.inf'_le_orderStatistic_of_card_ge`
- `Fintype.exists_mem_orderStatistic_le_of_card_ge`, `Fintype.orderStatistic_le_sup'_of_card_ge`
- `Fintype.orderStatistic_fin3_witness`

**Sources**: [David & Nagaraja 2003](https://doi.org/10.1002/0471722162), *Order Statistics*; Knuth 1997, *The Art of Computer Programming, Volume 1: Fundamental Algorithms*


### Subtype Cardinality Calculus for `Nat.card`

`PaperLib.Data.Fintype.Subtype` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Fintype/Subtype.lean) · 14 public theorems · 1 definitions · 203 lines

Decidability-free `Nat.card` formulas and inequalities for subtypes of finite types and predicates with finite support, including monotonicity, complementation, modular law for binary unions and intersections, disjoint binary and indexed unions, and finite union and intersection bounds.

**Main declarations**

- `Nat.card_subtype_false`
- `Finite.card_subtype_mono`
- `Finite.card_subtype_lt_of_imp`
- `Finite.card_subtype_eq_iff`
- `Finite.card_subtype_add_card_subtype_not`
- `Finite.card_subtype_not`
- `Finite.card_subtype_or_add_card_subtype_and`
- `Finite.card_subtype_or_le`
- `Finite.card_subtype_or_disjoint`
- `Finite.card_subtype_exists_le`
- `Finite.card_subtype_exists_eq_sum_of_pairwise_disjoint`
- `Finite.card_le_card_subtype_forall_add_sum_not`
- `Finite.sub_sum_card_subtype_not_le_card_subtype_forall`
- `Finite.card_subtype_or_and_zmod4_witness`

**Sources**: Enderton 1977, *Elements of Set Theory*; Stanley 2012, *Enumerative Combinatorics, Volume 1*


