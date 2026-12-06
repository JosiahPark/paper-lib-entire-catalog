# O Minimality

Area `PaperLib.ModelTheory.OMinimality` of DeepMind's PaperLib: 18 modules, 411 public theorems, 106 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 74 | Topological Boundary Finiteness, Uniform Finiteness, and Strong O-Minimality |
| `CellDecomposition/Defs` | 24 | Inductive O-Minimal Cells, Cylindrical Decompositions, and Basic Cell Geometry |
| `CellDecomposition/Homeomorph` | 8 | Open-Coordinate Projections and Open-Cell Homeomorphisms |
| `CellDecomposition/Partition` | 31 | Cylindrical Cell Partitions, Adapted Decompositions, Type Uniqueness, and Euler Weights |
| `Closure/CurveSelection` | 9 | Definable Curve Selection, Ordered-Field Specializations, and Witnesses |
| `Closure/Pregeometry` | 8 | Collapse of Algebraic Closure and the Pillay–Steinhorn Pregeometry Theorem |
| `Closure/Selector` | 9 | Canonical Midpoint-Endpoint Selector and Definable Skolem Functions |
| `DyadicExtension` | 10 | Transcendental Dyadic and Field-Cut Extensions of Real Closed Subfields |
| `DyadicModelCompleteness` | 8 | Model Completeness, Completeness, and Decidability of Real Closed Dyadic Fields |
| `DyadicSubgroup` | 30 | Discrete Dyadic Subgroups of Real Closed Ordered Fields |
| `EulerCharacteristic` | 32 | O-Minimal Euler Characteristic, Refinement Invariance, and the Real CAD Bridge |
| `EulerFubini` | 17 | Cylindrical Fiber Formulas, Fubini Additivity, and Product Multiplicativity |
| `EulerPermutation` | 4 | Coordinate Permutation Invariance and Closed Half-Space Vanishing of Euler Characteristic |
| `Monotonicity/Defs` | 36 | Monotonicity Partition Predicates and Order-Definability Bridges |
| `Monotonicity/Global` | 20 | The Knight–Pillay–Steinhorn Monotonicity and Continuity Theorem |
| `Monotonicity/Local` | 7 | Local Monotonicity Dichotomies for Unary Definable Functions |
| `PowersOfTwo` | 68 | Unary Expansions of Real Ordered Fields: Powers of Two vs. Arithmetic Subsets |
| `RealClosedField` | 16 | Tarski–Seidenberg Strong O-Minimality of Real Closed Fields |

### Topological Boundary Finiteness, Uniform Finiteness, and Strong O-Minimality

`PaperLib.ModelTheory.OMinimality.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/OMinimality/Basic.lean) · 74 public theorems · 12 definitions · 1,216 lines

Topological boundary finiteness, language variance, first-order compactness, uniform finiteness, and strong o-minimality over linear orders.

**Main declarations**

- `Set.IsOpenIntervalOrRay.ordConnected`, `Set.DefinableFun.definable_le`, `Set.DefinableFun.definable_lt`, `FirstOrder.Language.definable_lt_coords`, `FirstOrder.Language.definable₁_Icc_of_mem`.
- `Set.IsFiniteUnionOfPointsAndIntervals.finite_sdiff_interior`, `finite_closure_sdiff`, `finite_frontier`, `finite_isolatedPoints`; `FirstOrder.Language.definable₁_interior`, `definable₁_closure`, `definable₁_frontier`, `LHom.isOMinimal_of_isExpansionOn`, `isOMinimal_withConstants_iff`, `Equiv.isOMinimal_iff_of_orderIso`, `Equiv.isOMinimal_iff`.
- `Set.HasIntervalComplexityLe`, `FirstOrder.Language.Formula.HasUniformIntervalComplexityIn`, `Formula.HasUniformFiniteFibersIn`, `Formula.HasUniformIsolatedFibersIn`, `HasUniformFiniteness`, `Theory.IsStronglyOMinimal`, `IsStronglyOMinimal`, `intervalComplexityLeFormula`, `isStronglyOMinimal_iff_forall_hasUniformIntervalComplexityIn`.

**Sources**: [van den Dries 1998](https://doi.org/10.1017/cbo9780511525919), *Tame Topology and O-Minimal Structures*; [Pillay & Steinhorn 1986](https://doi.org/10.1090/s0002-9947-1986-0833697-x), *Definable Sets in Ordered Structures. I*; [Knight, Pillay & Steinhorn 1986](https://doi.org/10.1090/s0002-9947-1986-0833698-1), *Definable Sets in Ordered Structures. II*


### Inductive O-Minimal Cells, Cylindrical Decompositions, and Basic Cell Geometry

`PaperLib.ModelTheory.OMinimality.CellDecomposition.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/OMinimality/CellDecomposition/Defs.lean) · 24 public theorems · 6 definitions · 538 lines

Binary cell types and their combinatorial dimension and Euler weight (`FirstOrder.Language.cellTypeDim`, `FirstOrder.Language.cellTypeEuler`), inductive o-minimal cells (`FirstOrder.Language.IsTypedOMinimalCell`, `FirstOrder.Language.IsOMinimalCell`), cylindrical cell decompositions over `TauCeti.stackCells` (`FirstOrder.Language.IsOMinimalCellDecomp`), adaptedness (`FirstOrder.Language.IsAdaptedCellDecomp`), and foundational cell properties: nonemptiness, projection along `Fin.tail`, parameter definability, local closedness, and definable connectedness.

**Main declarations**

- `FirstOrder.Language.cellTypeDim`, `FirstOrder.Language.cellTypeEuler`.
- `FirstOrder.Language.IsTypedOMinimalCell`, `FirstOrder.Language.IsOMinimalCell`, `FirstOrder.Language.IsOMinimalCellDecomp`, `FirstOrder.Language.IsAdaptedCellDecomp`.
- `FirstOrder.Language.IsTypedOMinimalCell.nonempty`, `FirstOrder.Language.IsTypedOMinimalCell.image_tail`, `FirstOrder.Language.IsTypedOMinimalCell.image_tail_eq`, `FirstOrder.Language.IsTypedOMinimalCell.definable`, `FirstOrder.Language.IsOMinimalCell.definable`, `FirstOrder.Language.IsTypedOMinimalCell.isLocallyClosed`, `FirstOrder.Language.IsTypedOMinimalCell.not_exists_definable_open_partition`.

**Sources**: [van den Dries 1998](https://doi.org/10.1017/cbo9780511525919), *Tame Topology and O-Minimal Structures*; [Knight, Pillay & Steinhorn 1986](https://doi.org/10.1090/s0002-9947-1986-0833698-1), *Definable Sets in Ordered Structures. II*; [Pillay & Steinhorn 1986](https://doi.org/10.1090/s0002-9947-1986-0833697-x), *Definable Sets in Ordered Structures. I*


### Open-Coordinate Projections and Open-Cell Homeomorphisms

`PaperLib.ModelTheory.OMinimality.CellDecomposition.Homeomorph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/OMinimality/CellDecomposition/Homeomorph.lean) · 8 public theorems · 2 definitions · 370 lines

The open-coordinate index map `FirstOrder.Language.cellOpenCoords`, coordinate projection `FirstOrder.Language.cellOpenProj`, openness of `(true, …, true)`-cells, the open-cell homeomorphism theorem (`FirstOrder.Language.IsTypedOMinimalCell.exists_openCell_homeomorph`), and ambient definability of the inverse graph.

**Main declarations**

- `FirstOrder.Language.cellOpenCoords`, `FirstOrder.Language.cellOpenProj`, `FirstOrder.Language.continuous_cellOpenProj`.
- `FirstOrder.Language.IsTypedOMinimalCell.isOpen_of_forall_true`, `FirstOrder.Language.IsTypedOMinimalCell.isTypedOMinimalCell_image_cellOpenProj`, `FirstOrder.Language.IsTypedOMinimalCell.exists_openCell_homeomorph`, `FirstOrder.Language.IsTypedOMinimalCell.definable_graph_symm_of_definableMap`.

**Sources**: [van den Dries 1998](https://doi.org/10.1017/cbo9780511525919), *Tame Topology and O-Minimal Structures*; [Pillay & Steinhorn 1986](https://doi.org/10.1090/s0002-9947-1986-0833697-x), *Definable Sets in Ordered Structures. I*; [Knight, Pillay & Steinhorn 1986](https://doi.org/10.1090/s0002-9947-1986-0833698-1), *Definable Sets in Ordered Structures. II*


### Cylindrical Cell Partitions, Adapted Decompositions, Type Uniqueness, and Euler Weights

`PaperLib.ModelTheory.OMinimality.CellDecomposition.Partition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/OMinimality/CellDecomposition/Partition.lean) · 31 public theorems · 3 definitions · 567 lines

Flags: 2 formalization caveats

Partition and adaptedness theorems for cylindrical o-minimal cell decompositions (`0`D and `1`D adapted decompositions, `IsOMinimalCellDecomp.isPartition`, `IsOMinimalCellDecomp.image_tail`), uniqueness of binary cell types (`IsTypedOMinimalCell.eq_of_isTypedOMinimalCell`), intrinsic cell dimension (`oMinimalCellDim`), Euler weights (`oMinimalCellEuler`), decomposition Euler characteristic (`decompEulerChar`), inclusion-exclusion, and non-vacuity witnesses.

**Main declarations**

- `FirstOrder.Language.exists_isOMinimalCellDecomp_zero_adapted`, `FirstOrder.Language.isTypedOMinimalCell_stack_section`, `FirstOrder.Language.isTypedOMinimalCell_stack_sector`, `FirstOrder.Language.IsOMinimalCellDecomp.isOMinimalCell`, `FirstOrder.Language.IsOMinimalCellDecomp.nonempty_of_mem`, `FirstOrder.Language.IsOMinimalCellDecomp.isPartition`, `FirstOrder.Language.IsOMinimalCellDecomp.pairwiseDisjoint`, `FirstOrder.Language.IsOMinimalCellDecomp.sUnion_eq_univ`, `FirstOrder.Language.IsOMinimalCellDecomp.image_tail`, `FirstOrder.Language.exists_isOMinimalCellDecomp_one_adapted`.
- `FirstOrder.Language.fiber_subsingleton_of_cons_false`, `FirstOrder.Language.isTypedOMinimalCell_univ_true`, `FirstOrder.Language.fiber_infinite_of_cons_true`, `FirstOrder.Language.IsTypedOMinimalCell.eq_of_isTypedOMinimalCell`.
- `FirstOrder.Language.oMinimalCellDim`, `FirstOrder.Language.oMinimalCellEuler`, `FirstOrder.Language.decompEulerChar`, `FirstOrder.Language.decompEulerChar_eq_sum_filter`, `FirstOrder.Language.decompEulerChar_union_add_inter`.
- `FirstOrder.Language.exists_nontrivial_isOMinimalCell`, `FirstOrder.Language.exists_nontrivial_not_isOMinimalCell`, `FirstOrder.Language.exists_nontrivial_isOMinimalCellDecomp`, `FirstOrder.Language.exists_nontrivial_not_isOMinimalCellDecomp`, `FirstOrder.Language.exists_nontrivial_isAdaptedCellDecomp`, `FirstOrder.Language.exists_nontrivial_not_isAdaptedCellDecomp`.

**Sources**: [van den Dries 1998](https://doi.org/10.1017/cbo9780511525919), *Tame Topology and O-Minimal Structures*; [Knight, Pillay & Steinhorn 1986](https://doi.org/10.1090/s0002-9947-1986-0833698-1), *Definable Sets in Ordered Structures. II*


### Definable Curve Selection, Ordered-Field Specializations, and Witnesses

`PaperLib.ModelTheory.OMinimality.Closure.CurveSelection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/OMinimality/Closure/CurveSelection.lean) · 9 public theorems · 0 definitions · 335 lines

Definable curve selection (`FirstOrder.Language.exists_definable_curve_selection`) and continuous definable curve selection over arbitrary finite index types (`FirstOrder.Language.exists_continuousOn_definable_curve_selection`) in densely ordered o-minimal expansions of `2`-divisible ordered abelian groups, together with parameter-free specializations to o-minimal ordered fields in `Language.ring.sum Language.order` and nontrivial witnesses for pregeometries, midpoint-endpoint selection, and curve selection.

**Main declarations**

- `FirstOrder.Language.exists_definable_curve_selection`, `FirstOrder.Language.exists_continuousOn_definable_curve_selection_of_finite_discontinuities`, `FirstOrder.Language.exists_continuousOn_definable_curve_selection`.
- `FirstOrder.Language.exists_definableMap_skolem_orderedField`, `FirstOrder.Language.exists_definable_curve_selection_orderedField`, `FirstOrder.Language.exists_continuousOn_definable_curve_selection_orderedField`.
- `FirstOrder.Language.exists_nontrivial_isPregeometry_dcl`, `FirstOrder.Language.exists_nontrivial_midpointEndpointSelector_mem`, `FirstOrder.Language.exists_nontrivial_definable_curve_selection`.

**Sources**: [van den Dries 1998](https://doi.org/10.1017/cbo9780511525919), *Tame Topology and O-Minimal Structures*; [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Pillay & Steinhorn 1986](https://doi.org/10.1090/s0002-9947-1986-0833697-x), *Definable Sets in Ordered Structures. I*


### Collapse of Algebraic Closure and the Pillay–Steinhorn Pregeometry Theorem

`PaperLib.ModelTheory.OMinimality.Closure.Pregeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/OMinimality/Closure/Pregeometry.lean) · 8 public theorems · 0 definitions · 462 lines

Coincidence of model-theoretic algebraic and definable closure (`FirstOrder.Language.acl_eq_dcl`) in linearly ordered structures, the Pillay–Steinhorn Steinitz exchange and finitary pregeometry theorem (`FirstOrder.Language.hasSteinitzExchange_dcl`, `FirstOrder.Language.isPregeometry_dcl`), and equicardinality of finite relative `dcl`-bases in densely ordered o-minimal structures.

**Main declarations**

- `FirstOrder.Language.definable₁_singleton_of_finite_definable₁`, `FirstOrder.Language.mem_acl_iff_mem_dcl`, `FirstOrder.Language.acl_apply_eq_dcl_apply`, `FirstOrder.Language.acl_eq_dcl`.
- `FirstOrder.Language.exists_Ioo_subset_of_mem_closure_sdiff`.
- `FirstOrder.Language.hasSteinitzExchange_dcl`, `FirstOrder.Language.isPregeometry_dcl`, `FirstOrder.Language.ncard_eq_ncard_of_isBasisOver_dcl`.

**Sources**: [Pillay & Steinhorn 1986](https://doi.org/10.1090/s0002-9947-1986-0833697-x), *Definable Sets in Ordered Structures. I*; [van den Dries 1998](https://doi.org/10.1017/cbo9780511525919), *Tame Topology and O-Minimal Structures*


### Canonical Midpoint-Endpoint Selector and Definable Skolem Functions

`PaperLib.ModelTheory.OMinimality.Closure.Selector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/OMinimality/Closure/Selector.lean) · 9 public theorems · 3 definitions · 669 lines

Flags: 1 formalization caveat

The canonical `3`-branch midpoint-endpoint selector `FirstOrder.Language.midpointEndpointSelector` on `2`-divisible ordered abelian groups, its membership theorem for nonempty unary definable sets (`FirstOrder.Language.midpointEndpointSelector_mem`), uniform parameter-definability (`FirstOrder.Language.definableFun_midpointEndpointSelector`), and unary and finite-arity definable Skolem choice (`FirstOrder.Language.exists_definableFun_skolem`, `FirstOrder.Language.exists_definableMap_skolem`).

**Main declarations**

- `FirstOrder.Language.midpointEndpointSelector`, `FirstOrder.Language.midpointEndpointSelector_def`, `FirstOrder.Language.midpointEndpointSelector_empty`, `FirstOrder.Language.midpointEndpointSelector_of_zero_mem`, `FirstOrder.Language.midpointEndpointSelector_mem`.
- `FirstOrder.Language.definableFun_add_of_definableFun`, `FirstOrder.Language.definableFun_sub_of_definableFun`.
- `FirstOrder.Language.definableFun_midpointEndpointSelector`, `FirstOrder.Language.exists_definableFun_skolem`, `FirstOrder.Language.exists_definableMap_skolem`.

**Sources**: [van den Dries 1998](https://doi.org/10.1017/cbo9780511525919), *Tame Topology and O-Minimal Structures*; [Pillay & Steinhorn 1986](https://doi.org/10.1090/s0002-9947-1986-0833697-x), *Definable Sets in Ordered Structures. I*; [Knight, Pillay & Steinhorn 1986](https://doi.org/10.1090/s0002-9947-1986-0833698-1), *Definable Sets in Ordered Structures. II*


### Transcendental Dyadic and Field-Cut Extensions of Real Closed Subfields

`PaperLib.ModelTheory.OMinimality.DyadicExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/OMinimality/DyadicExtension.lean) · 10 public theorems · 3 definitions · 1,075 lines

Formalizes the two one-generator transcendental subfield extension steps over a real closed, dyadic-closed subfield `E ⊆ R₁` in van den Dries's (1985) model-completeness theorem:

1. **Matching dyadic cuts and monomial dominance (`HasSameDyadicCut`, `HasSameDyadicCut.monomial_dominance_dichotomy`, `HasSameDyadicCut.sign_eval_eq_and_dyadicFloor_mem`)**: when `a₁ ∈ A₁ \ E` and `a₂ ∈ A₂` realize the same order cut over `E ∩ A₁`, every nonzero polynomial `P ∈ E[X]` has a single exponentially dominant monomial at `a₁` and `a₂`, forcing sign equality `sign P(a₁) = sign P(a₂)` and placing `dyadicFloor R₁ A₁ |P(a₁)|` inside `(E ∩ A₁) · a₁^ℤ`.
2. **Rational-function subfield homomorphisms (`subfieldAdjoinRingHomOfSignEq`)**: sign agreement across `E[X]` induces a strictly monotone ring homomorphism `E(x₁) →+* R₂` extending `ι` and sending `x₁ ↦ x₂`.
3. **Dyadic-element and Dedekind-cut real-closure extensions (`IsDyadicSubgroup.extend_by_dyadic_element`, `IsDyadicSubgroup.extend_by_field_cut`)**: adjoining `a₁ ∈ A₁ \ E` (with matching `m`-th power residues) or `x₁ ∈ R₁ \ E` (once `A₁ ⊆ E`) and passing to the relative real closure inside `R₁` preserves `IsDyadicClosedSubfield` and `A`-compatibility.

**Main definitions**

- `PaperLib.ModelTheory.OMinimality.HasSameDyadicCut`: predicate asserting that `a₁ ∈ A₁ \ E` and `a₂ ∈ A₂` realize the same strict order cut over `E ∩ A₁` along `ι : E →+* R₂`.
- `PaperLib.ModelTheory.OMinimality.subfieldAdjoinRingHomOfSignEq`: strictly monotone ring homomorphism `Subfield.closure (E ∪ {x₁}) →+* R₂` induced by `E[X]`-evaluation sign agreement.

**Main results**

- `PaperLib.ModelTheory.OMinimality.HasSameDyadicCut.monomial_dominance_dichotomy`, `PaperLib.ModelTheory.OMinimality.HasSameDyadicCut.sign_eval_eq_and_dyadicFloor_mem`: Archimedean coset separation, monomial dominance, polynomial sign invariance, and monomial floor representation on `E[a₁]`.
- `PaperLib.ModelTheory.OMinimality.IsDyadicSubgroup.extend_by_dyadic_element`, `PaperLib.ModelTheory.OMinimality.IsDyadicSubgroup.extend_by_field_cut`: one-generator dyadic and Dedekind-cut real-closure extension theorems.

**Sources**: [van den Dries 1985](https://doi.org/10.1007/bf01171706), *The field of reals with a predicate for the powers of two*


### Model Completeness, Completeness, and Decidability of Real Closed Dyadic Fields

`PaperLib.ModelTheory.OMinimality.DyadicModelCompleteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/OMinimality/DyadicModelCompleteness.lean) · 8 public theorems · 30 definitions · 1,499 lines

Completes the first-principles proof of van den Dries's (1985) theorem that the complete first-order theory of `(ℝ, 0, 1, +, -, ·, ≤, 2^ℤ)` is decidable:

1. **First-order axiomatization (`IsSingletonUnaryPred`, `dyadicGroupAxiomSentences`, `dyadicRCFTheory`)**: axiomatizes real closed ordered fields expanded by a single unary predicate symbol `predSym` defining a discrete dyadic subgroup (`IsDyadicSubgroup`), with bidirectional model extraction (`dyadicRCFTheory_iff_models`) and realization on `(ℝ, 2^ℤ)` (`real_models_dyadicRCFTheory`).
2. **Saturated cut realization and Zorn embedding (`exists_orderedRingUnary_embedding_into_saturated`)**: proves finite satisfiability of dyadic-cut-and-congruence `1`-types and Dedekind-cut `1`-types, and applies Zorn's lemma to extend any real closed dyadic-closed subfield embedding into an `(Order.succ #M₁)`-saturated model to a full first-order embedding.
3. **Model completeness, completeness, and decidability (`dyadicRCFTheory_isModelComplete`, `dyadicRCFTheory_isComplete`, `dyadicRCFTheory_isDecidable`, `completeTheory_real_pow2_isDecidable`)**: applies Robinson's existential-reflection test, prime real-closure rigidity over `algebraicClosure ℚ M`, recursive enumerability from `isDecidable_rcfTheory`, and Post's theorem (`Theory.isDecidable_of_isComplete_of_isRE`).

**Main definitions**

- `PaperLib.ModelTheory.OMinimality.IsSingletonUnaryPred`: predicate characterizing a purely relational language `L_P` with a unique unary relation symbol `predSym`.
- `PaperLib.ModelTheory.OMinimality.dyadicGroupAxiomSentences`: the finite six-sentence axiom set for discrete dyadic subgroups in `(Language.ring.sum Language.order).sum L_P` (`dyadicGroupAxiomSentences_nonempty`).
- `PaperLib.ModelTheory.OMinimality.dyadicRCFTheory`: the first-order theory `T_{2^ℤ}` combining `Theory.RCF` with `dyadicGroupAxiomSentences`.

**Main results**

- `PaperLib.ModelTheory.OMinimality.exists_orderedRingUnary_embedding_into_saturated`: Zorn extension of partial embeddings into `(Order.succ #M₁)`-saturated models of `dyadicRCFTheory`.
- `PaperLib.ModelTheory.OMinimality.dyadicRCFTheory_isModelComplete`: model completeness of `dyadicRCFTheory`.
- `PaperLib.ModelTheory.OMinimality.dyadicRCFTheory_isComplete`: completeness of `dyadicRCFTheory`.
- `PaperLib.ModelTheory.OMinimality.dyadicRCFTheory_isDecidable`, `PaperLib.ModelTheory.OMinimality.completeTheory_real_pow2_isDecidable`: decidability of `dyadicRCFTheory` and of `Th(ℝ, 0, 1, +, -, ·, ≤, 2^ℤ)`.

**Sources**: [van den Dries 1985](https://doi.org/10.1007/bf01171706), *The field of reals with a predicate for the powers of two*


### Discrete Dyadic Subgroups of Real Closed Ordered Fields

`PaperLib.ModelTheory.OMinimality.DyadicSubgroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/OMinimality/DyadicSubgroup.lean) · 30 public theorems · 3 definitions · 999 lines

Formalizes the algebraic theory of discrete dyadic multiplicative subgroups `A ⊆ R^{>0}` of real closed ordered fields `R` underlying van den Dries's (1985) model-completeness and decidability theorem for `(ℝ, 0, 1, +, -, ·, ≤, 2^ℤ)`:

1. **Discrete dyadic subgroups and floor function (`IsDyadicSubgroup`, `dyadicFloor`)**: uniqueness of the dyadic floor `a ≤ x < 2 * a`, classification of elements of `A` in finite intervals `[2^z₁, 2^z₂]` as integer powers of `2`, and floor-closed subfields (`IsDyadicClosedSubfield`).
2. **Positive `n`-th roots and Euclidean division (`existsUnique_pos_pow_eq_of_isRealClosed`, `IsDyadicSubgroup.exists_eq_two_pow_mul_pow`)**: every `a ∈ A` decomposes as `2^r * b^n` with `r < n` and `b ∈ A`, and `2^z = b^n` forces `(n : ℤ) ∣ z`.
3. **Algebraic floor persistence and real-closure lifting (`IsDyadicSubgroup.exists_pow_dyadicFloor_mem_of_isAlgebraic`, `IsDyadicSubgroup.lift_algebraicClosure_preserves_dyadic`)**: Newton-polygon pigeonhole bound showing `(dyadicFloor R A y)^r ∈ F ∩ A` for `y > 0` algebraic over a dyadic-closed subfield `F`, purity of `E ∩ A` for real closed `E`, and canonical prime realization on `ℝ` and `algebraicClosure ℚ R`.

**Main definitions**

- `PaperLib.ModelTheory.OMinimality.IsDyadicSubgroup`: predicate asserting that `A ⊆ R` is a multiplicative subgroup of `R^{>0}` with least element above `1` equal to `2` and dyadic floor intervals `[a, 2 * a)` covering `R^{>0}`.
- `PaperLib.ModelTheory.OMinimality.dyadicFloor`: canonical floor map `λ_{R, A} : R → R` selecting the unique `a ∈ A` with `a ≤ x < 2 * a` for `x > 0`, and `0` otherwise.
- `PaperLib.ModelTheory.OMinimality.IsDyadicClosedSubfield`: predicate on `F : Subfield R` asserting closure of `F^{>0}` under `dyadicFloor R A` (`isDyadicClosedSubfield_top`).

**Main results**

- `PaperLib.ModelTheory.OMinimality.IsDyadicSubgroup.floor_unique`, `PaperLib.ModelTheory.OMinimality.IsDyadicSubgroup.eq_two_zpow_of_zpow_le_zpow`: uniqueness of dyadic floors and finiteness of standard-scale intervals in `A`.
- `PaperLib.ModelTheory.OMinimality.existsUnique_pos_pow_eq_of_isRealClosed`, `PaperLib.ModelTheory.OMinimality.IsDyadicSubgroup.exists_eq_two_pow_mul_pow`, `PaperLib.ModelTheory.OMinimality.IsDyadicSubgroup.dvd_of_two_zpow_eq_pow`: positive `n`-th roots in real closed fields and `ℤ`-group Euclidean division in `A`.
- `PaperLib.ModelTheory.OMinimality.IsDyadicSubgroup.exists_pow_dyadicFloor_mem_of_isAlgebraic`, `PaperLib.ModelTheory.OMinimality.IsDyadicSubgroup.isDyadicClosedSubfield_algebraicClosure`, `PaperLib.ModelTheory.OMinimality.IsDyadicSubgroup.lift_algebraicClosure_preserves_dyadic`: algebraic floor persistence and Artin–Schreier real-closure lifting.
- `PaperLib.ModelTheory.OMinimality.isDyadicSubgroup_realPow2Set`, `PaperLib.ModelTheory.OMinimality.IsDyadicSubgroup.preimage_algebraicClosure_rat`: realization of `2^ℤ` on `ℝ` and characterization of `A ∩ algebraicClosure ℚ R = 2^ℤ`.

**Sources**: [van den Dries 1985](https://doi.org/10.1007/bf01171706), *The field of reals with a predicate for the powers of two*


### O-Minimal Euler Characteristic, Refinement Invariance, and the Real CAD Bridge

`PaperLib.ModelTheory.OMinimality.EulerCharacteristic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/OMinimality/EulerCharacteristic.lean) · 32 public theorems · 3 definitions · 1,103 lines

Flags: 1 formalization caveat

Single-cell subdivision invariance of combinatorial Euler weights, refinement invariance of decomposition Euler characteristics, unconditional one-dimensional invariance over o-minimal structures, and the cylindrical algebraic decomposition bridge defining the canonical decomposition-independent Euler characteristic of real semialgebraic sets.

**Main declarations**

- `FirstOrder.Language.IsOMinimalCellDecomp.decompEulerChar_cell`, `FirstOrder.Language.IsOMinimalCellDecomp.sum_oMinimalCellEuler_filter_subset_cell`, `FirstOrder.Language.IsOMinimalCellDecomp.decompEulerChar_univ`, `FirstOrder.Language.IsOMinimalCellDecomp.sum_oMinimalCellEuler_eq`.
- `FirstOrder.Language.IsOMinimalCellDecomp.decompEulerChar_eq_of_refinement`, `FirstOrder.Language.decompEulerChar_eq_of_common_adapted`, `FirstOrder.Language.decompEulerChar_eq_one_dim`.
- `TauCeti.IsCAD.isOMinimalCellDecomp`, `TauCeti.IsCAD.semialgebraicDim_eq_oMinimalCellDim`, `TauCeti.exists_isCAD_adapted_finset`, `TauCeti.IsCAD.exists_common_refinement`.
- `TauCeti.realSemialgebraicEulerChar`, `TauCeti.IsSemialgebraic.realSemialgebraicEulerChar_eq_decompEulerChar`, `TauCeti.IsSemialgebraic.realSemialgebraicEulerChar_eq_cad`, `TauCeti.IsSemialgebraic.realSemialgebraicEulerChar_union_add_inter`, `TauCeti.IsSemialgebraic.realSemialgebraicEulerChar_union_of_disjoint`, `TauCeti.realSemialgebraicEulerChar_union_add_inter_of_definable`.
- `TauCeti.realSemialgebraicEulerChar_empty`, `TauCeti.realSemialgebraicEulerChar_univ`, `TauCeti.realSemialgebraicEulerChar_singleton`, `TauCeti.realSemialgebraicEulerChar_Ioo`, `TauCeti.realSemialgebraicEulerChar_Icc`.

**Sources**: [van den Dries 1998](https://doi.org/10.1017/cbo9780511525919), *Tame Topology and O-Minimal Structures*; [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Collins 1975](https://doi.org/10.1007/3-540-07407-4_17), *Quantifier elimination for real closed fields by cylindrical algebraic decompostion*; [Basu, Pollack & Roy 2006](https://doi.org/10.1007/3-540-33099-2), *Algorithms in Real Algebraic Geometry*


### Cylindrical Fiber Formulas, Fubini Additivity, and Product Multiplicativity

`PaperLib.ModelTheory.OMinimality.EulerFubini` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/OMinimality/EulerFubini.lean) · 17 public theorems · 0 definitions · 849 lines

One-dimensional ray and open order-connected Euler characteristics, finite pairwise-disjoint union additivity, cylindrical fiber constancy, Fubini summation formulas for `TauCeti.realSemialgebraicEulerChar`, equality of Euler characteristics from fiberwise Euler equality, and Cartesian product multiplicativity.

**Main declarations**

- `FirstOrder.Language.realSemialgebraicEulerChar_Iio`, `FirstOrder.Language.realSemialgebraicEulerChar_Ioi`, `FirstOrder.Language.realSemialgebraicEulerChar_Iic`, `FirstOrder.Language.realSemialgebraicEulerChar_Ici`, `FirstOrder.Language.isOpenIntervalOrRay_of_isOpen_ordConnected`, `FirstOrder.Language.isSemialgebraic_and_euler_of_isOpenIntervalOrRay`.
- `FirstOrder.Language.isSemialgebraic_biUnion_finset`, `FirstOrder.Language.realSemialgebraicEulerChar_biUnion_finset`, `FirstOrder.Language.realSemialgebraicEulerChar_preimage_finCongr`.
- `FirstOrder.Language.exists_isCAD_const_fiber_one`, `FirstOrder.Language.realSemialgebraicEulerChar_const_fiber_one`, `FirstOrder.Language.realSemialgebraicEulerChar_eq_of_fiber_eq_one`, `FirstOrder.Language.exists_isCAD_const_fiber_eulerChar`, `FirstOrder.Language.realSemialgebraicEulerChar_const_fiber`, `FirstOrder.Language.realSemialgebraicEulerChar_eq_of_fiber_eq`, `FirstOrder.Language.realSemialgebraicEulerChar_eq_zero_of_fiber_eq_zero`, `FirstOrder.Language.realSemialgebraicEulerChar_prod`.

**Sources**: [van den Dries 1998](https://doi.org/10.1017/cbo9780511525919), *Tame Topology and O-Minimal Structures*; [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*


### Coordinate Permutation Invariance and Closed Half-Space Vanishing of Euler Characteristic

`PaperLib.ModelTheory.OMinimality.EulerPermutation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/OMinimality/EulerPermutation.lean) · 4 public theorems · 2 definitions · 862 lines

This module establishes coordinate-swap invariance in `ℝ^2`, arbitrary coordinate permutation invariance in `ℝ^n`, block-coordinate swap invariance across `ℝ^(m + d)` and `ℝ^(d + m)`, and vanishing of `TauCeti.realSemialgebraicEulerChar` on every nondegenerate closed affine half-space. All results are proved unconditionally under standard Lean axioms.

**Main results**

- `FirstOrder.Language.realSemialgebraicEulerChar_swap_fin_two`: coordinate swap invariance on `ℝ^2`.
- `FirstOrder.Language.realSemialgebraicEulerChar_preimage_perm`: invariance of `TauCeti.realSemialgebraicEulerChar` under every coordinate permutation `Equiv.Perm (Fin n)`.
- `FirstOrder.Language.realSemialgebraicEulerChar_blockSwap`: invariance under swapping the `d`- and `m`-coordinate blocks between `ℝ^(m + d)` and `ℝ^(d + m)`.
- `FirstOrder.Language.realSemialgebraicEulerChar_halfspace_eq_zero`: every closed affine half-space `{w : Fin d → ℝ | ∑ i, u i * w i ≤ c}` with `u ≠ 0` has Euler characteristic `0`.

**Sources**: [van den Dries 1998](https://doi.org/10.1017/cbo9780511525919), *Tame Topology and O-Minimal Structures*


### Monotonicity Partition Predicates and Order-Definability Bridges

`PaperLib.ModelTheory.OMinimality.Monotonicity.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/OMinimality/Monotonicity/Defs.lean) · 36 public theorems · 3 definitions · 419 lines

Core definitions and basic API for piecewise constant or strictly monotone regimes (`Set.IsConstOrStrictMonoOn`), finite monotonicity partitions (`Set.IsMonotonicityPartition`), and continuous monotonicity partitions (`Set.IsContinuousMonotonicityPartition`), together with non-vacuity witnesses and shared unary definability, dual-order supremum/infimum, and frontier-disjointness bridges for o-minimal structures.

**Main declarations**

- `Set.IsConstOrStrictMonoOn`, `Set.IsMonotonicityPartition`, `Set.IsContinuousMonotonicityPartition` and their `_def`/`_iff`, projection, and witness lemmas.
- `FirstOrder.Language.definable₂_graph_iff_definableFun`, `FirstOrder.Language.definable₁_image`, `FirstOrder.Language.definable₁_isOpenIntervalOrRay`.
- `FirstOrder.Language.dual_bridge_img_intervals`, `FirstOrder.Language.dual_bridge_lub`, `FirstOrder.Language.dual_bridge_glb`, `FirstOrder.Language.subset_or_disjoint_of_disjoint_frontier`.

**Sources**: [van den Dries 1998](https://doi.org/10.1017/cbo9780511525919), *Tame Topology and O-Minimal Structures*; [Pillay & Steinhorn 1986](https://doi.org/10.1090/s0002-9947-1986-0833697-x), *Definable Sets in Ordered Structures. I*; [Knight, Pillay & Steinhorn 1986](https://doi.org/10.1090/s0002-9947-1986-0833698-1), *Definable Sets in Ordered Structures. II*


### The Knight–Pillay–Steinhorn Monotonicity and Continuity Theorem

`PaperLib.ModelTheory.OMinimality.Monotonicity.Global` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/OMinimality/Monotonicity/Global.lean) · 20 public theorems · 1 definitions · 615 lines

Global monotonicity and continuous monotonicity partitions on open intervals and rays, finiteness of jump discontinuities for monotone, antitone, and arbitrary unary definable functions on densely ordered o-minimal structures, and the rational step-function witness.

**Main declarations**

- `FirstOrder.Language.finite_not_continuousWithinAt_of_monotoneOn_definableFun`, `FirstOrder.Language.finite_not_continuousWithinAt_of_monotoneOn`, `FirstOrder.Language.finite_not_continuousAt_on_of_monotoneOn`, `FirstOrder.Language.finite_not_continuousWithinAt_of_antitoneOn_definableFun`, `FirstOrder.Language.finite_not_continuousWithinAt_of_antitoneOn`, `FirstOrder.Language.finite_not_continuousAt_on_of_antitoneOn`.
- `FirstOrder.Language.exists_isContinuousMonotonicityPartition_of_definableFun`, `FirstOrder.Language.exists_isContinuousMonotonicityPartition`, `FirstOrder.Language.exists_isContinuousMonotonicityPartition_univ`, `FirstOrder.Language.exists_isContinuousMonotonicityPartition_Ioo`, `FirstOrder.Language.finite_not_continuousAt_of_definableFun`, `FirstOrder.Language.finite_not_continuousAt_of_definable₂_graph`.
- `FirstOrder.Language.exists_isMonotonicityPartition_of_definableFun`, `FirstOrder.Language.exists_isMonotonicityPartition`, `FirstOrder.Language.exists_isMonotonicityPartition_univ`, `FirstOrder.Language.exists_isMonotonicityPartition_Ioo`.
- `FirstOrder.Language.ratStepFun`, `FirstOrder.Language.definable₂_graph_ratStepFun`, `FirstOrder.Language.exists_nontrivial_definable_discontinuous_step_fun`.

**Sources**: [Pillay & Steinhorn 1986](https://doi.org/10.1090/s0002-9947-1986-0833697-x), *Definable Sets in Ordered Structures. I*; [Knight, Pillay & Steinhorn 1986](https://doi.org/10.1090/s0002-9947-1986-0833698-1), *Definable Sets in Ordered Structures. II*; [van den Dries 1998](https://doi.org/10.1017/cbo9780511525919), *Tame Topology and O-Minimal Structures*


### Local Monotonicity Dichotomies for Unary Definable Functions

`PaperLib.ModelTheory.OMinimality.Monotonicity.Local` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/OMinimality/Monotonicity/Local.lean) · 7 public theorems · 0 definitions · 516 lines

Local constant-or-injective subinterval extraction, elimination of local up-down oscillation, local strict monotonicity extraction from injectivity, and the local monotonicity dichotomy on open intervals in densely ordered o-minimal structures.

**Main declarations**

- `FirstOrder.Language.strictMonoOn_of_local_up_up_isOpenIntervalOrRay`.
- `FirstOrder.Language.exists_const_or_injOn_Ioo_of_definableFun`, `FirstOrder.Language.exists_const_or_injOn_Ioo`.
- `FirstOrder.Language.exists_strictMonoOn_or_strictAntiOn_Ioo_of_injOn_definableFun`, `FirstOrder.Language.exists_strictMonoOn_or_strictAntiOn_Ioo_of_injOn`.
- `FirstOrder.Language.exists_isConstOrStrictMonoOn_Ioo_of_definableFun`, `FirstOrder.Language.exists_isConstOrStrictMonoOn_Ioo`.

**Sources**: [Pillay & Steinhorn 1986](https://doi.org/10.1090/s0002-9947-1986-0833697-x), *Definable Sets in Ordered Structures. I*; [van den Dries 1998](https://doi.org/10.1017/cbo9780511525919), *Tame Topology and O-Minimal Structures*


### Unary Expansions of Real Ordered Fields: Powers of Two vs. Arithmetic Subsets

`PaperLib.ModelTheory.OMinimality.PowersOfTwo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/OMinimality/PowersOfTwo.lean) · 68 public theorems · 28 definitions · 1,030 lines

Formalizes computable first-order syntax, model-theoretic semantics, subgroup/order structure, and the decidability dichotomy for expansions `(ℝ, 0, 1, +, -, ·, ≤, S)` of the real ordered field by a distinguished unary predicate `S ⊆ ℝ`:

1. **Computable unary ordered-ring signature (`Language.unaryPred`, `Language.orderedRingUnary`)**: equips the expansion of `Language.ring.sum Language.order` by a single unary relation symbol with a canonical `ComputableLanguage` instance, canonical `unaryExpansionStructure R S`, and primitive recursive Gödel-code constructors for ring terms and atomic formulas.
2. **Multiplicative and Archimedean structure of `2^ℤ` (`realPow2Set`)**: proves under standard Lean axioms that `realPow2Set = {x : ℝ | ∃ z : ℤ, x = 2^z}` is a strictly positive multiplicative subgroup accumulating at `0` and unbounded above, characterizes `1` via `x ∈ 2^ℤ ∧ x * x = x`, and separates `2^ℤ` from `ℤ` via `3 ∉ realPow2Set`.
3. **Van den Dries's decidability theorem (`vanDenDries_completeTheory_real_pow2_isDecidable`)**: proves under standard Lean axioms (van den Dries 1985) that the complete first-order theory of `(ℝ, 0, 1, +, -, ·, ≤, 2^ℤ)` is decidable, together with recursive enumerability and non-undecidability corollaries.
4. **Sharpness: undecidability of `(ℝ, ..., ℤ)` and `(ℝ, ..., {1/n : n ≥ 1})`**: proves under standard Lean axioms a general undecidability transfer for any unary expansion of `ℝ` in which `ℕ ⊆ ℝ` is definable with primitive-recursive guard codes, and deduces undecidability of both `Th(ℝ, 0, 1, +, -, ·, ≤, ℤ)` and `Th(ℝ, 0, 1, +, -, ·, ≤, {1/n : n ∈ ℕ, 1 ≤ n})` from Hilbert's Tenth Problem (`QFArithTerm.not_computablePred_exists_eval_eq`).

**Main declarations**

- `FirstOrder.unaryPredRel`, `FirstOrder.Language.unaryPred`, `FirstOrder.Language.instComputableLanguageUnaryPred`, `FirstOrder.Language.orderedRingUnary`, `FirstOrder.Language.instComputableLanguageOrderedRingUnary`: computable unary ordered-ring first-order signature.
- `FirstOrder.OrderedRing.unaryPredStructure`, `FirstOrder.OrderedRing.orderedRingStructure`, `FirstOrder.OrderedRing.unaryExpansionStructure`, `FirstOrder.OrderedRing.completeTheoryWithPred`, `FirstOrder.OrderedRing.completeTheoryWithPred_isSatisfiable`: canonical structure, satisfiability, and complete theory of `(R, 0, 1, +, -, ·, ≤, S)`.
- `FirstOrder.OrderedRing.zeroTerm`, `FirstOrder.OrderedRing.oneTerm`, `FirstOrder.OrderedRing.negTerm`, `FirstOrder.OrderedRing.addTerm`, `FirstOrder.OrderedRing.mulTerm`, `FirstOrder.OrderedRing.subTerm`, `FirstOrder.OrderedRing.leFormula`, `FirstOrder.OrderedRing.predFormula`: syntax builders, realization simp lemmas, and primitive-recursive Gödel-code constructors.
- `FirstOrder.OrderedRing.realPow2Set`, `FirstOrder.OrderedRing.realIntSet`, `FirstOrder.OrderedRing.realPosNatRecipSet`: canonical unary subsets `2^ℤ`, `ℤ`, and `{1/n : n ≥ 1}` of `ℝ`, with algebraic, Archimedean, and separation lemmas (`zpow_mem_realPow2Set`, `realPow2Set_ne_realIntSet`, `realPow2Set_ne_realPosNatRecipSet`) under standard Lean axioms.
- `FirstOrder.OrderedRing.vanDenDries_completeTheory_real_pow2_isDecidable`: van den Dries's (1985) decidability theorem for `Th(ℝ, 0, 1, +, -, ·, ≤, 2^ℤ)`, with `completeTheoryWithPred_real_pow2_isRE` and `not_isUndecidable_completeTheoryWithPred_real_pow2`.
- `FirstOrder.OrderedRing.completeTheoryWithPred_real_isUndecidable_of_definable_nat`, `FirstOrder.OrderedRing.completeTheoryWithPred_real_int_isUndecidable`, `FirstOrder.OrderedRing.completeTheoryWithPred_real_posNatRecip_isUndecidable`: sharpness and undecidability theorems under standard Lean axioms.

**Sources**: [van den Dries 1985](https://doi.org/10.1007/bf01171706), *The field of reals with a predicate for the powers of two*; [Matiyasevich 1970](https://zbmath.org/?q=an%3A0212.33401), *Enumerable sets are diophantine*; [van den Dries 1998](https://doi.org/10.1017/cbo9780511525919), *Tame Topology and O-Minimal Structures*


### Tarski–Seidenberg Strong O-Minimality of Real Closed Fields

`PaperLib.ModelTheory.OMinimality.RealClosedField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/OMinimality/RealClosedField.lean) · 16 public theorems · 7 definitions · 586 lines

Semialgebraic interval-complexity bounds, Tarski–Seidenberg o-minimality and strong o-minimality of projection-closed real closed fields in both `Language.ring` and `Language.ring.sum Language.order`, pure-ring elementary-equivalence transfers to compatibly ordered rings without field or real-closedness assumptions on the target model, specializations to `ℝ`, and failure of o-minimality for `(ℚ, +, -, ·, 0, 1, ≤)`.

**Main declarations**

- `TauCeti.IsSemialgebraic.isFiniteUnionOfPointsAndIntervals_fin_one`: unary semialgebraic sets over any ordered real closed field are finite unions of points and open intervals.
- `FirstOrder.Language.isOMinimal_orderedRing_of_isRealClosed`, `FirstOrder.Language.isOMinimal_ring_of_isRealClosed`, `FirstOrder.Language.isStronglyOMinimal_orderedRing_of_isRealClosed`, `FirstOrder.Language.hasUniformIntervalComplexityIn_ring_of_isRealClosed`, `FirstOrder.Language.hasUniformFiniteness_orderedRing_of_isRealClosed`, `FirstOrder.Language.hasUniformFiniteness_ring_of_isRealClosed`.
- `FirstOrder.Language.isOMinimal_of_elementarilyEquivalent_ring_of_le_iff_exists_sq`, `FirstOrder.Language.isOMinimal_elementarilyEquivalent_ring_of_isRealClosed`: pure-ring elementary-equivalence o-minimality transfers to arbitrary square-ordered models and to all compatibly strictly ordered rings `S ≅[Language.ring] R`.
- `FirstOrder.Language.isOMinimal_real_ring`, `FirstOrder.Language.hasUniformIntervalComplexityIn_real_ring`, `FirstOrder.Language.hasUniformFiniteness_real_ring`, `FirstOrder.Language.isOMinimal_of_elementarilyEquivalent_real_ring`, `FirstOrder.Language.isOMinimal_real_orderedRing`, `FirstOrder.Language.isStronglyOMinimal_real_orderedRing`, `FirstOrder.Language.not_isOMinimal_rat_orderedRing`.

**Sources**: [Tarski 1951](https://doi.org/10.1525/9780520348097), *A Decision Method for Elementary Algebra and Geometry*; [van den Dries 1998](https://doi.org/10.1017/cbo9780511525919), *Tame Topology and O-Minimal Structures*; [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Collins 1975](https://doi.org/10.1007/3-540-07407-4_17), *Quantifier elimination for real closed fields by cylindrical algebraic decompostion*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*


