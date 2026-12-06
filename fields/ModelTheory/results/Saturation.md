# Saturation

Area `PaperLib.ModelTheory.Saturation` of DeepMind's PaperLib: 35 modules, 1,414 public theorems, 287 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlgebraicStar` | 28 | Algebraic and Order-Theoretic Ultrapower Star Calculus |
| `Basic` | 30 | Hodges's Saturation Characterization, Countable Back-and-Forth, and External Non-Definability |
| `CountablyIncomplete` | 32 | Countably Incomplete Ultrafilters, Ultraproduct Saturation, and Classical $\omega$-Saturation |
| `DefinableSetDichotomy` | 29 | Multi-Variable Type Realization and the Definable-Set Cardinality Dichotomy |
| `Defs` | 52 | Saturation, Strong Elementary Homogeneity, and Parameter Definability |
| `ElementaryChain` | 36 | Directed $1$-Types, One-Step Diagram Extensions, and Elementary Direct Limits |
| `ElementaryExtension` | 32 | $\aleph_0$-Saturated Elementary Extensions and Small-Variable Formula Compactness |
| `Frayne` | 58 | Frayne's Theorem, Existentially Closed Substructures, and Group Ultrapowers |
| `FullLanguage` | 93 | Full Language on a Base Set and Star-Extension Calculus |
| `GeneratedSubstructure` | 28 | Generated Substructure Isomorphism, Embedding Invariance, and Quantifier Elimination Bridge |
| `GoodUltrafilter` | 41 | Good Ultrafilters, Kunen's Existence Theorem, and Saturation over Arbitrary Languages |
| `GoodUltraproduct` | 40 | Possibility Functions, Actualizations, and Keisler's Good Ultraproduct Saturation Theorem |
| `GuardedExtension` | 10 | Multi-Tuple Realization and Guarded Bisimilarity Extensions in $\omega$-Saturated Structures |
| `HyperfinitePartition` | 34 | Hyperfinite Ordered Partitions of the Unit Interval and Riemann–Stieltjes Convergence |
| `InternalSet` | 61 | Nonstandard Internal Application, Internal Sets, Overspill, and Hyperfinite Sets |
| `KappaOneStep` | 41 | Finite Satisfiability, Conjunction Closure, and One-Step $\kappa$-Type Extensions |
| `KappaSaturatedExtension` | 29 | Transfinite Elementary Chains and $\kappa$-Saturated Elementary Extensions |
| `KeislerShelah` | 10 | The Keisler–Shelah Ultrapower Isomorphism Theorem and Valued-Field Specializations |
| `LoebMeasure` | 36 | Loeb Measure, S-Measurability, and the Henson–Wattenberg Theorem |
| `LoebStandardization` | 25 | Loeb-Type Radon–Nikodym Standardization and Sub-Sigma-Algebra Criteria |
| `MonsterExtension` | 52 | Quantifier Transfer, Order Transfer, and the Canonical Monster Extension |
| `NonstandardExtension` | 50 | Internal Saturation, Directed Ultrafilters, and First-Order Ultrapower Saturation Bridges |
| `OmegaTypeChain` | 5 | Self-Contained Omega-Chain Type-Realizing Elementary Extensions |
| `RecursiveSaturation` | 21 | Recursive Partial Types and Recursively Saturated Structures |
| `SIntegrability` | 57 | Real-Germ Standard-Part Calculus, Internal Expectations, and S-Integrability |
| `SaturatedUltrapower` | 84 | Nonstandard Star Sets, Tuple Extensions, and Saturated Ultrapowers |
| `SpecialModel` | 53 | Special Structures, Cardinality-Bounded Saturated Extensions, and First-Order Reducts |
| `SpecialMorphism` | 3 | Back-and-Forth Morphisms Between Equinumerous Special Structures |
| `SpecialPreservation` | 17 | Primitive Positive Normal Form and Preservation-Definability in First-Order Reducts |
| `TensorSky` | 26 | Tensor Pairs, Puritz's Theorem, Puritz Skies, and Ultrafilter Relation Extensions |
| `TopologicalMonad` | 82 | Topological Monads, Standard Part Homomorphisms, and Robinson Criteria |
| `TupleEquivalence` | 31 | Tuple Elementary Equivalence and Quantifier-Free Equivalence |
| `UltrafilterMonad` | 66 | Nonstandard Generators, Monads, and Pair Generators of Ultrafilters |
| `UltrafilterTopology` | 96 | Generated Ultrafilters, $u$-Topology, Iterated Ultrapowers, and $u$-Idempotents |
| `UltrapowerEquivalence` | 26 | Ultrapower Elementary Embeddings and Equivalence Bridges |

### Algebraic and Order-Theoretic Ultrapower Star Calculus

`PaperLib.ModelTheory.Saturation.AlgebraicStar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/AlgebraicStar.lean) · 28 public theorems · 2 definitions · 511 lines

This module develops the algebraic and order-theoretic star-set calculus on nonstandard ultrapowers ^{*}G = G^I / \mathcal{U}$ (`Filter.Germ`).

**Main declarations**

- `Filter.Germ.constMonoidHom`, `Filter.Germ.constAddMonoidHom`, `Filter.Germ.const_injective`: injective diagonal monoid homomorphisms $G \hookrightarrow G^I / l$.
- `Ultrafilter.starSubgroup`, `Ultrafilter.starAddSubgroup`: internal star-subgroup extensions ^{*}H \le {}^{*}G$ for $H \le G$.
- `Filter.Germ.coe_list_prod`, `Filter.Germ.coe_list_sum`, `Ultrafilter.starSet_mul`, `Ultrafilter.starSet_add`, `Ultrafilter.starSet_inv`, `Ultrafilter.starSet_neg`, `Ultrafilter.starSet_div`, `Ultrafilter.starSet_sub`, `Ultrafilter.starSet_one`, `Ultrafilter.starSet_zero`, `Ultrafilter.starSet_list_prod`, `Ultrafilter.starSet_list_sum`, `Ultrafilter.starSet_ofFn_prod`, `Ultrafilter.starSet_ofFn_sum`, `Ultrafilter.starTupleSet_ofFn_prod_eq`, `Ultrafilter.starTupleSet_ofFn_sum_eq`: pointwise algebraic operations and $n$-fold product/sum representation sets on internal star sets.
- `Filter.Germ.germ_const_lt_iff`, `Filter.Germ.const_strictMono`, `Ultrafilter.starSet_Iic`, `Ultrafilter.starSet_Ici`, `Ultrafilter.starSet_Iio`, `Ultrafilter.starSet_Ioi`, `Ultrafilter.starSet_setOf_pos`, `Filter.Germ.instMulLeftMono`, `Filter.Germ.instAddLeftMono`, `Filter.Germ.instMulRightMono`, `Filter.Germ.instAddRightMono`, `Filter.Germ.instMulLeftStrictMono`, `Filter.Germ.instAddLeftStrictMono`, `Filter.Germ.instMulRightStrictMono`, `Filter.Germ.instAddRightStrictMono`, `Ultrafilter.starTupleSet_prod_le`, `Ultrafilter.starTupleSet_sum_le`, `Ultrafilter.starTupleSet_prod_lt`, `Ultrafilter.starTupleSet_sum_lt`: ordered ultrapowers, order rays, positivity cones, and $n$-ary sublevel sets.

**Literature-linked results**

- *theorem, exact match* — Diagonal monoid homomorphism G -> G^I / l and internal star subgroup *H &lt;= *G of a subgroup H &lt;= G. (2 declarations; Goldblatt 1998; Stroyan & Luxemburg 1976; Chang & Keisler 1966)
- *theorem, exact match* — Injectivity of the diagonal embedding for proper filters and order/extremal identities for internal star subgroups. (6 declarations; Goldblatt 1998; Stroyan & Luxemburg 1976; Chang & Keisler 1966)
- *theorem, exact match* — Pointwise algebraic transfer identities for products, inverses, quotients, identity sets, and n-fold product representations on internal star sets. (7 declarations; Goldblatt 1998; Stroyan & Luxemburg 1976)
- *theorem, exact match* — Strict monotonicity of the diagonal embedding and star-extension identities for order rays, strict positive cones, and n-ary product sublevels. (9 declarations; Goldblatt 1998; Stroyan & Luxemburg 1976)

**Sources**: [Goldblatt 1998](https://doi.org/10.1007/978-1-4612-0615-6), *Lectures on the Hyperreals*; [Stroyan & Luxemburg 1976](https://doi.org/10.1016/s0079-8169(08)x6039-8), *Introduction to The Theory of Infinitesimals*; [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*


### Hodges's Saturation Characterization, Countable Back-and-Forth, and External Non-Definability

`PaperLib.ModelTheory.Saturation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/Basic.lean) · 30 public theorems · 6 definitions · 720 lines

This module establishes Hodges's fundamental characterization of $\lambda$-saturation, the countable back-and-forth homogeneity and automorphism-closure theorems for countable $\aleph_0$-saturated structures, Hodges's duplicate-realization theorem for non-definable elements, and non-definability and point-moving automorphisms for elements outside elementary substructures or the ranges of elementary embeddings:

- Equivalence of $\lambda$-saturation (`FirstOrder.Language.IsLambdaSaturated`) with internal realization of directed finitely satisfiable $1$-types over $< \lambda$ parameters (`FirstOrder.Language.isLambdaSaturated_iff_forall_directed_one_type`) and with the one-point extension property for tuple elementary equivalences (`FirstOrder.Language.isLambdaSaturated_iff_forall_elementarilyEquivalentOnTuples`, `FirstOrder.Language.isLambdaSaturated_tfae`).
- Strong elementary $\aleph_0$-homogeneity of countable $\aleph_0$-saturated structures (`FirstOrder.Language.IsLambdaSaturated.isStronglyElementarilyHomogeneous_aleph0`) and density of automorphisms in the space of elementary self-embeddings for the pointwise-convergence product topology (`FirstOrder.Language.IsLambdaSaturated.mem_closure_range_aut_of_elementaryEmbedding`).
- Duplicate realization of non-definable elements in $\lambda$-saturated structures for $\lambda \ge \aleph_0$ (`IsLambdaSaturated.exists_ne_and_sameTypeOver_of_not_isDefinableElementOver`).
- Non-definability of external elements over the range of an elementary embedding or an elementary substructure (`ElementaryEmbedding.not_isDefinableElementOver_range_of_notMem_range`, `FirstOrder.Language.ElementarySubstructure.not_isDefinableElementOver_of_notMem`) and existence of point-moving automorphisms fixing the base pointwise.

**Main declarations**

- `FirstOrder.Language.toBoundedFormula1`, `FirstOrder.Language.realize_toBoundedFormula1`, `FirstOrder.Language.realize_ex_toBoundedFormula1`: conversion of a formula in $I \oplus \mathrm{Unit}$ to a bounded formula with $1$ bound variable and its realization bridges.
- `FirstOrder.Language.IsLambdaSaturated.exists_realize_of_directed_one_type`, `FirstOrder.Language.IsLambdaSaturated.exists_elementarilyEquivalentOnTuples_extend`, `FirstOrder.Language.isLambdaSaturated_iff_forall_directed_one_type`, `FirstOrder.Language.isLambdaSaturated_iff_forall_elementarilyEquivalentOnTuples`, `FirstOrder.Language.isLambdaSaturated_tfae`: Hodges's three-way characterization of $\lambda$-saturation.
- `FirstOrder.Language.IsLambdaSaturated.isStronglyElementarilyHomogeneous_aleph0`, `FirstOrder.Language.IsSaturated.isStronglyElementarilyHomogeneous_aleph0`, `FirstOrder.Language.IsSaturated.isStronglyElementarilyHomogeneous`, `FirstOrder.Language.IsLambdaSaturated.exists_aut_eqOn_of_elementaryEmbedding`, `FirstOrder.Language.IsLambdaSaturated.mem_closure_range_aut_of_elementaryEmbedding`: countable back-and-forth homogeneity and topological closure of $\mathrm{Aut}_L(M)$.
- `FirstOrder.Language.IsLambdaSaturated.exists_ne_and_sameTypeOver_of_not_isDefinableElementOver`: duplicate realization of types of non-definable elements over parameter sets of size $< \lambda$.
- `FirstOrder.Language.ElementaryEmbedding.not_isDefinableElementOver_range_of_notMem_range`, `FirstOrder.Language.ElementarySubstructure.not_isDefinableElementOver_of_notMem`, `FirstOrder.Language.ElementaryEmbedding.exists_aut_fixing_range_and_moving_of_notMem_range`, `FirstOrder.Language.ElementarySubstructure.exists_aut_fixing_and_moving_of_notMem`: non-definability of external elements and point-moving automorphisms.

**Literature-linked results**

- *theorem, exact match* — Three-way equivalence characterizing lambda-saturation via realization of directed finitely satisfiable 1-types and one-point extension of tuple elementary equivalences. (5 declarations; Hodges 1993; Chang & Keisler 1966; Tent & Ziegler 2012)
- *theorem, exact match* — Countable back-and-forth theorem: every countable aleph_0-saturated (or saturated) structure is strongly elementarily aleph_0-homogeneous. (3 declarations; Hodges 1993; Chang & Keisler 1966; Morley & Vaught 1962)
- *theorem, exact match* — Finite-set approximation of elementary self-embeddings by automorphisms and density of Aut_L(M) in elementary self-embeddings for the pointwise topology. (3 declarations; Hodges 1993; Kechris 1995)
- *theorem, exact match* — Duplicate realization of non-definable elements in lambda-saturated structures and existence of automorphisms fixing a small elementary substructure while moving an external element. (5 declarations; Hodges 1993; Tent & Ziegler 2012)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Morley & Vaught 1962](https://doi.org/10.7146/math.scand.a-10648), *Homogeneous Universal Models.*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*


### Countably Incomplete Ultrafilters, Ultraproduct Saturation, and Classical $\omega$-Saturation

`PaperLib.ModelTheory.Saturation.CountablyIncomplete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/CountablyIncomplete.lean) · 32 public theorems · 3 definitions · 762 lines

This module formalizes countably incomplete filters and ultrafilters, extends internal $\aleph_1$-saturation from cofinite ultrafilters on $\mathbb{N}$ to arbitrary countably incomplete ultrafilters on any index type, proves the Chang–Keisler saturation theorem ($\aleph_1$- and $\aleph_0$-saturation) for countably incomplete ultraproducts and ultrapowers over countable languages, and bridges `FirstOrder.Language.IsLambdaSaturated` at $\aleph_0$ to the classical expanded-model definition of $\omega$-saturation (`FirstOrder.Language.IsOmegaSaturated`).

**Main declarations**

- `Filter.IsCountablyIncomplete`, `Filter.isCountablyIncomplete_def`, `Filter.isCountablyIncomplete_iff`, `Filter.not_isCountablyIncomplete_pure`, `Filter.IsCountablyIncomplete.neBot`: countable incompleteness of filters and failure on principal filters.
- `Ultrafilter.isCountablyIncomplete_iff_exists_seq_iInter_eq_empty`, `Ultrafilter.isCountablyIncomplete_iff_exists_antitone_seq`, `Ultrafilter.isCountablyIncomplete_of_le_cofinite`, `Ultrafilter.exists_isCountablyIncomplete_nat`, `Ultrafilter.exists_nontrivial_isCountablyIncomplete`, `Ultrafilter.exists_nontrivial_not_isCountablyIncomplete`: sequential and decreasing-chain characterizations of countably incomplete ultrafilters, cofinite ultrafilters on countable types, and positive/negative witnesses.
- `Ultrafilter.IsCountablyIncomplete.exists_forall_eventually_mem`, `Ultrafilter.IsCountablyIncomplete.isDirectedSaturated_nat`, `Ultrafilter.IsCountablyIncomplete.isKappaSaturated_aleph_one`: dependent diagonal choice and internal $\aleph_1$-saturation for arbitrary countably incomplete ultrafilters.
- `FirstOrder.Language.Ultraproduct.realize_formula_sumElim_iff`, `FirstOrder.Language.Ultraproduct.isLambdaSaturated_aleph_one_of_isCountablyIncomplete`, `FirstOrder.Language.Ultraproduct.isLambdaSaturated_aleph0_of_isCountablyIncomplete`, `Ultrafilter.isLambdaSaturated_ultrapower_aleph_one_of_isCountablyIncomplete`, `Ultrafilter.isLambdaSaturated_ultrapower_aleph0_of_isCountablyIncomplete`: Chang–Keisler $\aleph_1$- and $\aleph_0$-saturation of countably incomplete ultraproducts and ultrapowers over languages with countably many symbols.
- `FirstOrder.Language.IsOmegaSaturated`, `FirstOrder.Language.isOmegaSaturated_def`, `FirstOrder.Language.isOmegaSaturated_iff`, `FirstOrder.Language.isOmegaSaturated_iff_isLambdaSaturated_aleph0`, `FirstOrder.Language.Equiv.isOmegaSaturated_iff`, `FirstOrder.Language.IsOmegaSaturated.of_finite`, `FirstOrder.Language.Ultraproduct.isOmegaSaturated_of_isCountablyIncomplete`, `Ultrafilter.isOmegaSaturated_ultrapower_of_isCountablyIncomplete`: classical $\omega$-saturation via finite parameter expansions and its exact equivalence with $\aleph_0$-saturation.
- `Ultrafilter.isOmegaSaturated_ultrapower_constantsOn_nat`, `FirstOrder.Language.exists_nontrivial_isOmegaSaturated`, `FirstOrder.Language.not_isOmegaSaturated_constantsOn_of_infinite`, `FirstOrder.Language.not_isOmegaSaturated_constantsOn_nat`, `FirstOrder.Language.exists_nontrivial_not_isOmegaSaturated`, `Ultrafilter.not_isOmegaSaturated_ultrapower_pure_constantsOn_nat`, `Ultrafilter.not_isLambdaSaturated_ultrapower_pure_constantsOn_nat_aleph0`: non-vacuity and sharpness witnesses for $\omega$-saturation and countable incompleteness.

**Literature-linked results**

- *theorem, exact match* — Countable incompleteness of a filter: existence of a countable subfamily whose intersection does not belong to the filter. (1 declaration; Chang & Keisler 1966; Comfort & Negrepontis 1974)
- *theorem, exact match* — Classical expanded-model definition of omega-saturation of a first-order structure. (1 declaration; Chang & Keisler 1966; Hodges 1993)
- *theorem, exact match* — Sequential and decreasing-chain characterizations of countably incomplete ultrafilters and failure on principal filters. (5 declarations; Chang & Keisler 1966; Comfort & Negrepontis 1974)
- *theorem, exact match* — Chang-Keisler saturation theorem: countably incomplete ultraproducts and ultrapowers over countable first-order languages are aleph_1-saturated (hence aleph_0-saturated). (7 declarations; Chang & Keisler 1966; Keisler 1961; Hodges 1993; Goldblatt 1998)
- *theorem, exact match* — Equivalence between classical expanded-model omega-saturation and aleph_0-saturation, omega-saturation of countably incomplete ultraproducts, and sharpness on principal ultrafilters. (5 declarations; Chang & Keisler 1966; Hodges 1993)

**Sources**: [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Bell & Slomson 1969](https://openalex.org/W1809048060), *Models and Ultraproducts : An Introduction*; [Comfort & Negrepontis 1974](https://doi.org/10.1007/978-3-642-65780-1), *The Theory of Ultrafilters*; [Keisler 1961](https://doi.org/10.1016/s1385-7258(61)50048-0), *Ultraproducts and elementary classes*; [Goldblatt 1998](https://doi.org/10.1007/978-1-4612-0615-6), *Lectures on the Hyperreals*


### Multi-Variable Type Realization and the Definable-Set Cardinality Dichotomy

`PaperLib.ModelTheory.Saturation.DefinableSetDichotomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/DefinableSetDichotomy.lean) · 29 public theorems · 2 definitions · 653 lines

This module establishes consequences of $\kappa$-saturation (`FirstOrder.Language.IsLambdaSaturated`) for multi-variable partial types and definable sets:

- Coordinate-by-coordinate realization of finitely satisfiable partial $n$-types and `Finite`-variable partial types over fewer than $\kappa$ parameters when $\aleph_0 \le \kappa$.
- Definable obstacle avoidance for families of definable subsets not finitely covering a definable set $X$.
- The cardinality dichotomy for definable sets in $\kappa$-saturated structures: every definable subset of $M^n$, $M^\alpha$ (`Finite` index $\alpha$), or $M$ is either finite or has cardinality at least $\kappa$; in particular, no definable set in an $\aleph_1$-saturated structure has cardinality $\aleph_0$.
- Cardinality bounds ($\ge \kappa$) and strict enlargement (new points outside the image of the base) for infinite definable sets across elementary embeddings into $\kappa$-saturated structures.

**Main declarations**

- `FirstOrder.Language.IsLambdaSaturated.exists_realize_fin_type`, `FirstOrder.Language.IsLambdaSaturated.exists_realize_finite_type`: realization of finitely satisfiable partial $n$-types and `Finite`-variable partial types over fewer than $\kappa$ parameters in a $\kappa$-saturated structure ($\aleph_0 \le \kappa$).
- `FirstOrder.Language.IsLambdaSaturated.exists_mem_definable_notMem_iUnion`, `FirstOrder.Language.IsLambdaSaturated.exists_mem_univ_definable_notMem_iUnion`: definable obstacle avoidance for families of definable subsets not finitely covering $X$.
- `FirstOrder.Language.IsLambdaSaturated.finite_or_le_mk_of_definable_fin`, `FirstOrder.Language.IsLambdaSaturated.finite_or_le_mk_of_definable`, `FirstOrder.Language.IsLambdaSaturated.finite_or_le_mk_of_definable₁`: cardinality dichotomy for definable subsets of $M^n$, $M^\alpha$, and $M$.
- `FirstOrder.Language.IsLambdaSaturated.not_infinite_and_countable_of_definable_fin`, `FirstOrder.Language.IsLambdaSaturated.mk_ne_aleph0_of_definable_fin`, `FirstOrder.Language.IsLambdaSaturated.mk_ne_aleph0_of_definable₁`: absence of countably infinite definable subsets in $\aleph_1$-saturated structures.
- `FirstOrder.Language.ElementaryEmbedding.le_mk_of_infinite_definable`, `FirstOrder.Language.ElementaryEmbedding.exists_notMem_image_of_infinite_definable`: cardinality lower bound and strict enlargement of infinite definable sets in $\kappa$-saturated elementary extensions.

**Literature-linked results**

- *theorem, exact match* — Coordinate-by-coordinate realization of finitely satisfiable partial n-types and finite-variable partial types over fewer than kappa parameters in a kappa-saturated structure. (2 declarations; Chang & Keisler 1966; Hodges 1993; Marker 2002)
- *theorem, exact match* — Cardinality dichotomy for definable subsets of M^n in kappa-saturated structures: every definable set is either finite or has cardinality at least kappa (no countably infinite definable sets when aleph_1-saturated). (11 declarations; Chang & Keisler 1966; Hodges 1993; Marker 2002)

**Sources**: [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Saturation, Strong Elementary Homogeneity, and Parameter Definability

`PaperLib.ModelTheory.Saturation.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/Defs.lean) · 52 public theorems · 7 definitions · 695 lines

This module formalizes the foundational definitions and basic characterization lemmas for saturation, homogeneity, parameter definability of elements, and equality of complete types over parameter subsets in first-order model theory:

- $\lambda$-saturated (`FirstOrder.Language.IsLambdaSaturated`) and saturated (`FirstOrder.Language.IsSaturated`) first-order structures, monotonicity, isomorphism invariance, saturation of finite structures, and non-saturation of infinite structures when all elements are named by constants (`FirstOrder.Language.not_isSaturated_constantsOn_of_infinite`).
- Strong elementary $\lambda$-homogeneity (`FirstOrder.Language.IsStronglyElementarilyHomogeneous`) and $\lambda$-homogeneity (`FirstOrder.Language.IsLambdaHomogeneous`), monotonicity, isomorphism invariance, and the implication from $\lambda$-homogeneity to strong elementary $\lambda$-homogeneity.
- Parameter definability of elements (`FirstOrder.Language.IsDefinableElementOver`), its equivalence with unary set definability of singletons (`Set.Definable₁`), and equality of complete types over parameter sets (`FirstOrder.Language.SameTypeOver`, `FirstOrder.Language.sameTypeOverSetoid`).

**Main declarations**

- `FirstOrder.Language.IsLambdaSaturated`, `FirstOrder.Language.IsSaturated`: $\lambda$-saturated and saturated ($\#M$-saturated) first-order structures.
- `FirstOrder.Language.IsLambdaSaturated.of_finite`, `FirstOrder.Language.IsSaturated.isLambdaSaturated_aleph0`, `FirstOrder.Language.not_isSaturated_constantsOn_of_infinite`: $\lambda$-saturation of finite structures, $\aleph_0$-saturation of saturated structures, and non-saturation of infinite structures over `FirstOrder.Language.constantsOn`.
- `FirstOrder.Language.IsStronglyElementarilyHomogeneous`, `FirstOrder.Language.IsLambdaHomogeneous`: strong elementary $\lambda$-homogeneity and $\lambda$-homogeneity of first-order structures.
- `FirstOrder.Language.IsDefinableElementOver`, `FirstOrder.Language.isDefinableElementOver_iff_definable₁_singleton`: parameter definability of an element $a \in M$ over $X \subseteq M$ and its equivalence with `Set.Definable₁` on $\{a\}$.
- `FirstOrder.Language.SameTypeOver`, `FirstOrder.Language.sameTypeOverSetoid`: equality of complete types over $X \subseteq M$ and the induced setoid on $M$.

**Literature-linked results**

- *theorem, exact match* — Definitions of lambda-saturated and saturated (#M-saturated) first-order structures. (2 declarations; Chang & Keisler 1966; Hodges 1993; Morley & Vaught 1962)
- *theorem, exact match* — Definitions of strong elementary lambda-homogeneity and quantifier-free lambda-homogeneity. (2 declarations; Hodges 1993; Morley & Vaught 1962)
- *theorem, exact match* — Element definability over a parameter subset X and equality of complete 1-types over X. (2 declarations; Hodges 1993; Tent & Ziegler 2012)
- *theorem, exact match* — Monotonicity of saturation, saturation of finite structures, implication from lambda-homogeneity to strong elementary lambda-homogeneity, singleton definability bridge, and non-saturation when all elements of an infinite structure are named by constants. (7 declarations; Hodges 1993; Chang & Keisler 1966)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Morley & Vaught 1962](https://doi.org/10.7146/math.scand.a-10648), *Homogeneous Universal Models.*


### Directed $1$-Types, One-Step Diagram Extensions, and Elementary Direct Limits

`PaperLib.ModelTheory.Saturation.ElementaryChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/ElementaryChain.lean) · 36 public theorems · 12 definitions · 698 lines

This module formalizes directed finitely satisfiable $1$-types over parameter tuples, the same-universe one-step diagram-compactness elementary extension realizing all finite-parameter directed $1$-types simultaneously over an arbitrary first-order language $\mathcal{L}$, Tarski's elementary chain theorem for `FirstOrder.Language.DirectLimit`, $\mathbb{N}$-indexed elementary chains, and universe-lifting structure isomorphisms (`FirstOrder.Language.uliftStructure`, `FirstOrder.Language.uliftStructureEquiv`).

**Main declarations**

- `FirstOrder.Language.IsDirectedOneType`, `FirstOrder.Language.isLambdaSaturated_iff_forall_isDirectedOneType`: directed finitely satisfiable $1$-types over parameter tuples and the saturation characterization bridge.
- `FirstOrder.Language.OneStepExtension`, `FirstOrder.Language.oneStepEmbedding`, `FirstOrder.Language.exists_realize_oneStepExtension`: same-universe elementary extension realizing all directed $1$-types over finite parameter tuples without universe-bumping.
- `FirstOrder.Language.DirectLimit.ofElementary`, `FirstOrder.Language.natElementaryChain`: Tarski's elementary chain theorem for `FirstOrder.Language.DirectLimit` and $\mathbb{N}$-indexed elementary chains.
- `FirstOrder.Language.uliftStructure`, `FirstOrder.Language.uliftStructureEquiv`: induced $\mathcal{L}$-structure and canonical $\mathcal{L}$-isomorphism on `ULift`.

**Literature-linked results**

- *theorem, exact match* — Directed finitely satisfiable 1-types over parameter tuples and the canonical one-step diagram-compactness elementary extension. (3 declarations; Chang & Keisler 1966; Hodges 1993)
- *theorem, exact match* — Canonical elementary embeddings into the direct limit of an elementary directed system and N-indexed elementary chains. (2 declarations; Tarski & Vaught 1958; Chang & Keisler 1966; Hodges 1993)
- *theorem, exact match* — Compactness satisfiability of the one-step type-realizing theory and simultaneous realization of all finite-parameter directed 1-types in an elementary extension. (4 declarations; Chang & Keisler 1966; Hodges 1993)
- *theorem, exact match* — Tarski-Vaught elementary chain theorem: the colimit of a directed system of elementary embeddings preserves and reflects satisfaction of all first-order formulas. (2 declarations; Tarski & Vaught 1958; Chang & Keisler 1966; Hodges 1993)

**Sources**: [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Tarski & Vaught 1958](https://openalex.org/W2601523163), *Arithmetical extensions of relational systems*


### $\aleph_0$-Saturated Elementary Extensions and Small-Variable Formula Compactness

`PaperLib.ModelTheory.Saturation.ElementaryExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/ElementaryExtension.lean) · 32 public theorems · 11 definitions · 698 lines

This module proves Chang–Keisler's theorem on the unconditional existence of $\aleph_0$-saturated elementary extensions for arbitrary first-order languages $\mathcal{L}$ without any countability restriction on $\mathcal{L}.\mathrm{Symbols}$, together with compactness and universe-transfer theorems for sets of formulas and semantic entailment over `Small` variable types, and omitted-type witnesses showing properness of $\aleph_0$-saturated extensions over uncountable constant languages.

**Main declarations**

- `FirstOrder.Language.Aleph0SaturatedExtension`, `FirstOrder.Language.aleph0SaturatedEmbedding`, `FirstOrder.Language.isLambdaSaturated_aleph0SaturatedExtension`, `FirstOrder.Language.exists_elementaryEmbedding_isLambdaSaturated_aleph0_sameUniv`: canonical same-universe $\aleph_0$-saturated elementary extension in `Type (max u v w)`.
- `FirstOrder.Language.Aleph0SaturatedExtensionOf`, `FirstOrder.Language.aleph0SaturatedEmbeddingOf`, `FirstOrder.Language.isLambdaSaturated_aleph0SaturatedExtensionOf`, `FirstOrder.Language.exists_elementaryEmbedding_isLambdaSaturated_aleph0`: canonical $\aleph_0$-saturated elementary extension in `Type (max u v w)` for structures in an arbitrary universe `Type w`.
- `FirstOrder.Language.shrinkFormulaTheory`, `FirstOrder.Language.isSatisfiable_shrinkFormulaTheory_iff`, `FirstOrder.Language.Formula.exists_model_realize_iff_univ`, `FirstOrder.Language.Formula.exists_model_realize_iff_forall_finset`, `FirstOrder.Language.Formula.forall_model_realize_imp_iff_univ`, `FirstOrder.Language.Formula.forall_model_realize_imp_iff_exists_finset`: universe-transfer and compactness bridges for formula satisfiability and semantic entailment over `Small` variable types.
- `FirstOrder.Language.cofiniteOneType`, `FirstOrder.Language.isDirectedOneType_cofiniteOneType`, `FirstOrder.Language.exists_nontrivial_isDirectedOneType`, `FirstOrder.Language.exists_nontrivial_not_isDirectedOneType`, `FirstOrder.Language.not_isLambdaSaturated_constantsOn_self_aleph0`, `FirstOrder.Language.exists_notMem_range_aleph0SaturatedEmbedding_constantsOn`: cofinite-locus directed $1$-types, non-vacuity witnesses, and properness of canonical $\aleph_0$-saturated extensions over arbitrary infinite constant languages.

**Literature-linked results**

- *theorem, exact match* — Canonical aleph_0-saturated elementary extension constructed as the omega-chain direct limit of iterated one-step type-realizing extensions. (4 declarations; Chang & Keisler 1966; Hodges 1993)
- *theorem, exact match* — Every first-order structure over an arbitrary signature admits an elementary embedding into an aleph_0-saturated structure. (4 declarations; Chang & Keisler 1966; Hodges 1993; Morley & Vaught 1962)
- *theorem, exact match* — Compactness and universe transfer for satisfiability and semantic entailment of sets of first-order formulas over small variable types. (4 declarations; Chang & Keisler 1966; Hodges 1993; Tent & Ziegler 2012)
- *theorem, exact match* — Properness witness: over constantsOn alpha for infinite alpha, the cofinite 1-type is omitted in alpha and realized by a new element in its aleph_0-saturated extension. (2 declarations; Chang & Keisler 1966; Hodges 1993)

**Sources**: [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Morley & Vaught 1962](https://doi.org/10.7146/math.scand.a-10648), *Homogeneous Universal Models.*


### Frayne's Theorem, Existentially Closed Substructures, and Group Ultrapowers

`PaperLib.ModelTheory.Saturation.Frayne` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/Frayne.lean) · 58 public theorems · 10 definitions · 947 lines

This module formalizes Frayne's ultrapower embedding theorem for elementarily equivalent first-order structures, develops single-sorted existentially closed substructures and embeddings, equips group ultrapowers with their canonical group structure and direct-product isomorphism, and develops existentially closed subgroups in the first-order language of groups together with nontrivial positive and negative witnesses.

**Main declarations**

- `FirstOrder.Language.ElementarilyEquivalent.exists_ultrapower_elementaryEmbedding`, `FirstOrder.Language.elementarilyEquivalent_iff_exists_ultrapower_elementaryEmbedding`: Frayne's theorem characterizing $M \equiv_L N$ via $M \hookrightarrow_{\equiv} N^{\mathcal{U}}$.
- `FirstOrder.Language.BoundedFormula.IsExistential.isExistential_exs`, `FirstOrder.Language.BoundedFormula.IsExistential.exists_isQF_exs`, `FirstOrder.Language.BoundedFormula.isExistential_iff_exists_isQF_exs`: quantifier-free matrix normal form for existential formulas.
- `FirstOrder.Language.Substructure.IsExistentiallyClosed` (with `_def`, `_iff`, `_iff_exists_qf`, `_iff_sentence`, `realize_formula_iff`, `_top`, `_iff_subtype`), `FirstOrder.Language.ElementarySubstructure.isExistentiallyClosed`, `FirstOrder.Language.Embedding.IsExistentiallyClosed` (with `_def`, `_iff`, `_iff_exists_qf`, `_iff_range`, `comp`, `of_comp`), `FirstOrder.Language.ElementaryEmbedding.elemRange`, `FirstOrder.Language.ElementaryEmbedding.isExistentiallyClosed`, `FirstOrder.Language.ElementaryEmbedding.isExistentiallyClosed_range`: existentially closed substructures and embeddings.
- `TauCeti.Group.instGroupUltrapower`, `TauCeti.Group.ultraproduct_structure_eq_structureOfGroup`, `TauCeti.Group.ultrapowerElementaryEmbedding`, `TauCeti.Group.ultrapowerProdMulEquiv`: group ultrapowers and $(G \times H)^{\mathcal{U}} \simeq G^{\mathcal{U}} \times H^{\mathcal{U}}$.
- `TauCeti.Group.substructureOfSubgroup`, `TauCeti.Group.substructureOfSubgroupEquiv`, `TauCeti.Group.subgroupOfSubstructure`, `TauCeti.Group.monoidHomOfGroupLanguageHom`, `Subgroup.IsExistentiallyClosed` (with `_def`, `_iff`, `_iff_exists_qf`, `_top`, `_of_elementaryEmbedding`), `TauCeti.Group.isExistentiallyClosed_of_elementaryEmbedding`, `TauCeti.Group.isExistentiallyClosed_range_of_elementaryEmbedding`: existentially closed subgroups and group-language elementary embeddings.
- `TauCeti.Group.isExistentiallyClosed_top_multiplicative_int`, `TauCeti.Group.isExistentiallyClosed_range_ultrapower_multiplicative_int`, `TauCeti.Group.isExistentiallyClosed_ultrapower_elementaryRange_multiplicative_int`, `TauCeti.Group.not_isExistentiallyClosed_evenSubgroup_multiplicative_int`, `TauCeti.Group.exists_nontrivial_isExistentiallyClosed_subgroup`, `TauCeti.Group.exists_nontrivial_not_isExistentiallyClosed_subgroup`, `FirstOrder.Language.Substructure.exists_nontrivial_isExistentiallyClosed`, `FirstOrder.Language.Substructure.exists_nontrivial_not_isExistentiallyClosed`: nontrivial positive and negative witnesses on `Multiplicative ℤ` and its ultrapowers.

**Literature-linked results**

- *theorem, exact match* — Frayne's theorem: two L-structures M and N are elementarily equivalent if and only if M embeds elementarily into some ultrapower N^U. (2 declarations; Frayne, Morel & Scott 1962; Chang & Keisler 1966; Hodges 1993)
- *theorem, exact match* — Existentially closed substructures and existentially closed embeddings of first-order structures. (2 declarations; Hodges 1993; Hirschfeld & Wheeler 1975)
- *theorem, exact match* — Existentially closed subgroups in the first-order language of groups. (1 declaration; Higman & Scott 1988; Hodges 1993)
- *theorem, exact match* — Quantifier-free matrix normal form for existential formulas, equivalent characterizations of existential closedness, and existential closedness of elementary substructures and subgroups. (7 declarations; Hodges 1993; Hirschfeld & Wheeler 1975; Higman & Scott 1988)

**Sources**: [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Bell & Slomson 1969](https://openalex.org/W1809048060), *Models and Ultraproducts : An Introduction*; [Higman & Scott 1988](https://openalex.org/W656263666), *Existentially Closed Groups*; [Hirschfeld & Wheeler 1975](https://doi.org/10.1007/bfb0064082), *Forcing, Arithmetic, Division Rings*; [Frayne, Morel & Scott 1962](https://doi.org/10.4064/fm-51-3-195-228), *Reduced direct products*


### Full Language on a Base Set and Star-Extension Calculus

`PaperLib.ModelTheory.Saturation.FullLanguage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/FullLanguage.lean) · 93 public theorems · 18 definitions · 953 lines

This module defines the full first-order language `FirstOrder.Language.fullOn α` having a function symbol for every finite-arity operation `(Fin n → α) → α` and a relation symbol for every finite-arity predicate `(Fin n → α) → Prop`, equips `α` with its canonical structure, and develops the star-extension calculus (`starFun`, `starFun₁`, `starFun₂`, `starFunVec`, `starSet`, `starPred`, `starRel₂`, `starRel`, `starTupleSet`) along any elementary embedding `e : α ↪ₑ[fullOn α] M`.

**Main declarations**

- `FirstOrder.Language.fullOn`, `FirstOrder.Language.instStructureFullOn`: the full language on `α` and its canonical structure on `α`.
- `FirstOrder.Language.fullOn.starFun`, `FirstOrder.Language.fullOn.starFun₁`, `FirstOrder.Language.fullOn.starFun₂`, `FirstOrder.Language.fullOn.starFunVec`, `FirstOrder.Language.fullOn.starSet`, `FirstOrder.Language.fullOn.starPred`, `FirstOrder.Language.fullOn.starRel₂`, `FirstOrder.Language.fullOn.starRel`, `FirstOrder.Language.fullOn.starTupleSet`: nonstandard extensions of functions, sets, predicates, and relations along an elementary embedding `e : α ↪ₑ[fullOn α] M`.
- `FirstOrder.Language.fullOn.starFun₁Term`, `FirstOrder.Language.fullOn.starSetFormula`, `FirstOrder.Language.fullOn.starRel₂Formula`: syntactic term and formula constructors for unary star functions, star sets, and binary star relations.

**Literature-linked results**

- *theorem, exact match* — Full first-order language on a set alpha and nonstandard star extensions of functions, subsets, predicates, binary relations, and k-tuple sets. (9 declarations; Goldblatt 1998; Di Nasso, Goldbring & Lupini 2019; Robinson 1961)
- *theorem, exact match* — Elementary transfer laws for star extensions of functions (composition, associativity, commutativity) and sets/relations (Boolean operations, finite sets, preimages, images, products). (12 declarations; Goldblatt 1998; Stroyan & Luxemburg 1976; Di Nasso, Goldbring & Lupini 2019)

**Sources**: [Goldblatt 1998](https://doi.org/10.1007/978-1-4612-0615-6), *Lectures on the Hyperreals*; [Stroyan & Luxemburg 1976](https://doi.org/10.1016/s0079-8169(08)x6039-8), *Introduction to The Theory of Infinitesimals*; [Di Nasso, Goldbring & Lupini 2019](https://doi.org/10.1007/978-3-030-17956-4), *Nonstandard Methods in Ramsey Theory and Combinatorial Number Theory*; [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Robinson 1961](https://doi.org/10.1016/s1385-7258(61)50044-3), *Non-standard Analysis*


### Generated Substructure Isomorphism, Embedding Invariance, and Quantifier Elimination Bridge

`PaperLib.ModelTheory.Saturation.GeneratedSubstructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/GeneratedSubstructure.lean) · 28 public theorems · 4 definitions · 482 lines

This module establishes the structural properties of tuple elementary equivalence and quantifier-free tuple equivalence with respect to reindexing, embeddings, generated substructures, quantifier elimination, and ultrahomogeneity:

- Reindexing invariance (`FirstOrder.Language.ElementarilyEquivalentOnTuples.comp_right`, `FirstOrder.Language.ElementarilyEquivalentOnTuples.sumElim_const`, `FirstOrder.Language.QFEquivalentOnTuples.comp_right`) and embedding invariance (`FirstOrder.Language.QFEquivalentOnTuples.of_embedding`).
- Term-evaluation characterization of generated substructures (`FirstOrder.Language.mem_closure_range_iff_exists_term`), canonical generated-substructure isomorphism `FirstOrder.Language.QFEquivalentOnTuples.closureRangeEquiv` induced by $(M, a) \equiv_0 (N, b)$, and surjective-tuple automorphism `FirstOrder.Language.QFEquivalentOnTuples.autOfSurjective`.
- Coincidence of quantifier-free and elementary equivalence on tuples when every finite-variable formula in $M$ is equivalent to a quantifier-free formula (`FirstOrder.Language.qfEquivalentOnTuples_iff_elementarilyEquivalentOnTuples_of_forall_fin`), together with consequences for `FirstOrder.Language.SameTypeOver` and `FirstOrder.Language.IsLambdaHomogeneous`.
- Equivalence between $\aleph_0$-homogeneity and Mathlib's `FirstOrder.Language.IsUltrahomogeneous` (`FirstOrder.Language.isLambdaHomogeneous_aleph0_iff_isUltrahomogeneous`).

**Main declarations**

- `FirstOrder.Language.ElementarilyEquivalentOnTuples.comp_right`, `FirstOrder.Language.ElementarilyEquivalentOnTuples.sumElim_const`, `FirstOrder.Language.QFEquivalentOnTuples.comp_right`, `FirstOrder.Language.QFEquivalentOnTuples.of_embedding`: reindexing and embedding invariance of tuple equivalences.
- `FirstOrder.Language.QFEquivalentOnTuples.closureRangeEquiv`: canonical $\mathcal{L}$-isomorphism $\langle \mathrm{range}(a) \rangle_M \simeq_{\mathcal{L}} \langle \mathrm{range}(b) \rangle_N$ induced by $(M, a) \equiv_0 (N, b)$.
- `FirstOrder.Language.QFEquivalentOnTuples.autOfSurjective`: canonical $\mathcal{L}$-automorphism of $M$ sending $a(j) \mapsto b(j)$ when $a, b : J \to M$ are surjective and $(M, a) \equiv_0 (M, b)$.
- `FirstOrder.Language.qfEquivalentOnTuples_iff_elementarilyEquivalentOnTuples_of_forall_fin`: coincidence of quantifier-free and elementary equivalence on tuples under quantifier elimination.
- `FirstOrder.Language.isLambdaHomogeneous_aleph0_iff_isUltrahomogeneous`: equivalence between $\aleph_0$-homogeneity and `FirstOrder.Language.IsUltrahomogeneous`.

**Literature-linked results**

- *theorem, exact match* — Canonical L-isomorphism between generated substructures induced by quantifier-free equivalent tuples, specializing to an automorphism for surjective tuples. (2 declarations; Hodges 1993; Tent & Ziegler 2012)
- *theorem, exact match* — Term-evaluation characterization of generated substructures, coincidence of quantifier-free and elementary tuple equivalence under quantifier elimination, and equivalence of aleph_0-homogeneity with ultrahomogeneity. (5 declarations; Hodges 1993; Tent & Ziegler 2012)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*


### Good Ultrafilters, Kunen's Existence Theorem, and Saturation over Arbitrary Languages

`PaperLib.ModelTheory.Saturation.GoodUltrafilter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/GoodUltrafilter.lean) · 41 public theorems · 10 definitions · 1,162 lines

This module formalizes Keisler's notion of $\kappa$-good ultrafilters (`Ultrafilter.IsGood`), proves Kunen's unconditional construction of countably incomplete $\kappa^+$-good ultrafilters via Hausdorff independent families (`Ultrafilter.exists_isCountablyIncomplete_isGood`), proves the Chang--Keisler saturation theorem for countably incomplete good ultrapowers (`Ultrafilter.IsGood.isDirectedSaturated`, `Ultrafilter.IsGood.isKappaSaturated`, `Ultrafilter.IsGood.isLambdaSaturated_ultrapower`), and constructs a canonical $\omega$-saturating ultrafilter `FirstOrder.Language.omegaSaturatingUltrafilter` for every first-order language (possibly uncountable) and every structure in any universe. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Ultrafilter.IsGood`: Keisler's $\kappa$-goodness predicate for an ultrafilter `U : Ultrafilter I` via multiplicative refinements of antitone maps `Finset α → Set I` with `#α < κ`.
- `Ultrafilter.GoodIndex`: Hausdorff index carrier of cardinality `#κ` consisting of pairs `(F, f)` with `F : Finset κ` and `f : F.powerset → κ`.
- `Ultrafilter.goodIndexEquivSigma`: canonical equivalence between `GoodIndex κ` and `Σ F : Finset κ, (F.powerset → κ)`.
- `Ultrafilter.hausdorffFun`: Hausdorff function `f_A : GoodIndex κ → κ` sending `(F, g)` to `g (F ∩ A)`.
- `Ultrafilter.IsIndependentMod`: independence of a family `H : Set (Set κ)` of Hausdorff functions modulo a filter `G : Filter (GoodIndex κ)`.
- `FirstOrder.Language.omegaSaturatingIndex`, `FirstOrder.Language.omegaSaturatingUltrafilter`: canonical Hausdorff index type and countably incomplete good ultrafilter producing $\omega$-saturated ultrapowers for an arbitrary first-order language `L`.

**Main results**

- `Ultrafilter.IsGood.mono`, `Ultrafilter.isGood_aleph_one`, `Ultrafilter.IsGood.of_le_aleph0`, `Ultrafilter.isGood_aleph0`, `Ultrafilter.isGood_pure`: monotonicity in $\kappa$, automatic $\aleph_1$-goodness of every ultrafilter, and universal goodness of principal ultrafilters.
- `Ultrafilter.mk_goodIndex`, `Ultrafilter.exists_hausdorffFun_eq`, `Ultrafilter.isIndependentMod_top`, `Ultrafilter.IsIndependentMod.dichotomy`, `Ultrafilter.IsIndependentMod.one_step_refinement`: cardinality of `GoodIndex κ`, Hausdorff's independence lemma, Kunen's dichotomy lemma, and Kunen's one-step multiplicative refinement.
- `Ultrafilter.exists_isCountablyIncomplete_isGood_goodIndex`, `Ultrafilter.exists_isCountablyIncomplete_isGood`: Kunen's unconditional existence theorem for countably incomplete $(\#\kappa)^+$-good ultrafilters.
- `Ultrafilter.IsGood.isDirectedSaturated`, `Ultrafilter.IsGood.isKappaSaturated`, `Ultrafilter.IsGood.isKappaSaturated_lift`, `Ultrafilter.IsGood.isLambdaSaturated_ultrapower`, `Ultrafilter.IsGood.isOmegaSaturated_ultrapower`: Chang--Keisler internal and first-order saturation theorems for countably incomplete good ultrapowers.
- `FirstOrder.Language.isCountablyIncomplete_omegaSaturatingUltrafilter`, `FirstOrder.Language.isGood_omegaSaturatingUltrafilter`, `FirstOrder.Language.isLambdaSaturated_ultrapower_omegaSaturatingUltrafilter_succ`, `FirstOrder.Language.isLambdaSaturated_ultrapower_omegaSaturatingUltrafilter`, `FirstOrder.Language.isOmegaSaturated_ultrapower_omegaSaturatingUltrafilter`: saturation of ultrapowers along `L.omegaSaturatingUltrafilter` over arbitrary languages.
- `Ultrafilter.not_isDirectedSaturated_germ_nat`, `Ultrafilter.not_isGood_of_isCountablyIncomplete`, `Ultrafilter.not_isGood_hyperfilter_nat`, `Ultrafilter.exists_nontrivial_isGood`, `Ultrafilter.exists_nontrivial_not_isGood`, `Ultrafilter.exists_isGood_not_isOmegaSaturated_ultrapower`, `FirstOrder.Language.isOmegaSaturated_ultrapower_constantsOn_set_nat`, `FirstOrder.Language.exists_uncountable_isOmegaSaturated_ultrapower`: diagonalization bounds, existence of good and non-good nonprincipal ultrafilters, uncountable-language examples, and necessity of countable incompleteness.

**Literature-linked results**

- *theorem, exact match* — Keisler's definition of a kappa-good ultrafilter via multiplicative refinements of monotonic functions from finite subsets. (1 declaration; Keisler 1964; Chang & Keisler 1966; Comfort & Negrepontis 1974)
- *theorem, exact match* — Independence of a family of functions modulo a filter and Hausdorff's family of functions. (2 declarations; Kunen 1972; Comfort & Negrepontis 1974; Chang & Keisler 1966)
- *theorem, exact match* — Hausdorff's independent family theorem constructing 2^kappa independent functions on a set of cardinality kappa. (1 declaration; Hausdorff 2008; Kunen 1972; Comfort & Negrepontis 1974)
- *theorem, exact match* — Kunen's theorem: unconditional existence (without GCH, proved under standard Lean axioms) of countably incomplete kappa^+-good ultrafilters on any infinite cardinal kappa. (4 declarations; Kunen 1972; Chang & Keisler 1966; Comfort & Negrepontis 1974)
- *theorem, exact match* — Automatic aleph_1-goodness of all ultrafilters and Keisler's saturation theorem for countably incomplete good ultrapowers, yielding omega-saturated ultrapowers for arbitrary uncountable languages. (7 declarations; Keisler 1964; Chang & Keisler 1966)

**Sources**: [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Comfort & Negrepontis 1974](https://doi.org/10.1007/978-3-642-65780-1), *The Theory of Ultrafilters*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Keisler 1964](https://doi.org/10.2307/1970549), *Good Ideals in Fields of Sets*; [Kunen 1972](https://doi.org/10.1090/s0002-9947-1972-0314619-7), *Ultrafilters and Independent Sets*; [Hausdorff 2008](https://doi.org/10.1007/978-3-540-76807-4_14), *Über zwei Sätze von G. Fichtenholz und L. Kantorovitch*


### Possibility Functions, Actualizations, and Keisler's Good Ultraproduct Saturation Theorem

`PaperLib.ModelTheory.Saturation.GoodUltraproduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/GoodUltraproduct.lean) · 40 public theorems · 6 definitions · 823 lines

This module develops the combinatorial framework of possibility functions and actualizations over ultrafilters (`Filter.IsPossibility`, `Filter.IsConsistentPossibility`, `Filter.IsLocallyFinitePossibility`, `Filter.IsActualization`, `Filter.IsStrictActualization`) and applies it to prove Keisler's saturation theorem for ultraproducts modulo countably incomplete good ultrafilters (`Ultrafilter.isLambdaSaturated_ultraproduct`):

1. **Possibility functions and actualization (`namespace Filter`)**:
- A possibility function `p : Finset X → Set I` for an ultrafilter `U : Ultrafilter I` is an antitone map landing in `U`. It is *consistent* if `p Θ₁ ∩ p Θ₂ ⊆ p (Θ₁ ∪ Θ₂)` and *locally finite* if at each `i : I` the cardinalities of sets `Θ` with `i ∈ p Θ` are bounded.
- **Truncation lemma** (`Filter.exists_locallyFinite_possibility_of_isSeqCountablyIncomplete`): every possibility function for a countably incomplete ultrafilter admits a locally finite sub-possibility agreeing with `p` on `∅`.
- **Consistency from goodness** (`Filter.exists_consistent_possibility_of_isGood`): every possibility function for a `PaperLib.Filter.toSublattice (Filter.cofinite : Filter X)`-good ultrafilter admits a consistent sub-possibility via `PaperLib.Filter.powcofEquivFinset`.
- **Actualization theorem** (`Filter.exists_actualization_of_consistent_locallyFinite` and `Filter.exists_strictActualization_of_consistent_locallyFinite`): every consistent, locally finite possibility function admits an actualization (obtained by choosing a maximal-cardinality `Θ` with `i ∈ p Θ`), and even a strict actualization when `p ∅ = Set.univ`; a counterexample over `Filter.hyperfilter ℕ` shows strict actualizability can fail when `p ∅ ≠ Set.univ`.
2. **Keisler's good ultrafilter saturation theorem (`FirstOrder.Language.Ultraproduct`, `Ultrafilter`)**:
- **Type possibilities** (`FirstOrder.Language.Ultraproduct.typePossibility`): for a partial $1$-type `p` finitely satisfiable over parameter representatives `f` in an ultraproduct, `typePossibility f p` is a possibility function with `typePossibility f p ∅ = Set.univ`, and any actualization yields a realization of `p` in the ultraproduct.
- **Keisler's theorem** (`Ultrafilter.isLambdaSaturated_ultraproduct`): if `κ ≥ ℵ₀`, `U` is countably incomplete and `PaperLib.Filter.toSublattice (Filter.cofinite : Filter κ.ord.ToType)`-good (equivalently `(Order.succ κ)`-good), and `L.card < (κ)⁺` (lifted), then the ultraproduct `(U : Filter I).Product A` is `(Order.succ κ)`-saturated.
- Specializations to `(Order.succ κ)`-goodness, ultrapowers `FirstOrder.Language.Ultrapower`, unconditional `ℵ₁`-saturation for arbitrary countably incomplete ultrafilters and countable languages via `PaperLib.Filter.isKappaGood_aleph_one`, a positive `Filter.hyperfilter ℕ` witness, and a sharpness witness using `pure 0` showing that countable incompleteness cannot be omitted.

**Main declarations**

- `Filter.IsPossibility`, `Filter.IsConsistentPossibility`, `Filter.IsLocallyFinitePossibility`, `Filter.IsActualization`, `Filter.IsStrictActualization`: possibility functions and actualizations over ultrafilters.
- `Filter.exists_locallyFinite_possibility_of_isSeqCountablyIncomplete`, `Filter.exists_consistent_possibility_of_isGood`, `Filter.exists_actualization_of_consistent_locallyFinite`, `Filter.exists_strictActualization_of_consistent_locallyFinite`, `Filter.exists_actualization_of_isSeqCountablyIncomplete_isGood`, `Filter.exists_consistent_locallyFinite_not_strictActualizable`: truncation, consistency from goodness, actualization theorems, and strict-actualization sharpness counterexample.
- `FirstOrder.Language.Ultraproduct.typePossibility`, `FirstOrder.Language.Ultraproduct.isPossibility_typePossibility`, `FirstOrder.Language.Ultraproduct.exists_realize_of_isActualization`: type-possibility bridge between finite satisfiability and realization in ultraproducts.
- `Ultrafilter.isLambdaSaturated_ultraproduct`, `Ultrafilter.isLambdaSaturated_ultraproduct_of_le`, `Ultrafilter.isLambdaSaturated_ultraproduct_of_isKappaGood`, `Ultrafilter.isLambdaSaturated_ultrapower_of_isGood`, `Ultrafilter.isLambdaSaturated_ultraproduct_aleph_one_of_isSeqCountablyIncomplete`, `Ultrafilter.isLambdaSaturated_ultraproduct_hyperfilter_nat_aleph_one`, `Ultrafilter.not_isLambdaSaturated_ultraproduct_pure_nat`: Keisler's saturation theorem for ultraproducts and ultrapowers, unconditional `ℵ₁`-saturation, and positive/negative witnesses.

**Literature-linked results**

- *theorem, close match* — Possibility functions (antitone maps Finset X -> U), consistency (multiplicativity), local finiteness, and actualizations over an ultrafilter. (5 declarations; Keisler 1964; Chang & Keisler 1966; Hodges 1993)
- *theorem, exact match* — Truncation to locally finite sub-possibilities via countable incompleteness, multiplicative refinement via goodness, and existence of actualizations. (5 declarations; Keisler 1964; Chang & Keisler 1966; Hodges 1993)
- *theorem, exact match* — Keisler's good ultraproduct saturation theorem: an ultraproduct of nonempty structures modulo a countably incomplete kappa-good ultrafilter is kappa-saturated. (5 declarations; Keisler 1964; Chang & Keisler 1966; Hodges 1993)

**Sources**: [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Comfort & Negrepontis 1974](https://doi.org/10.1007/978-3-642-65780-1), *The Theory of Ultrafilters*; [Keisler 1964](https://doi.org/10.2307/1970549), *Good Ideals in Fields of Sets*


### Multi-Tuple Realization and Guarded Bisimilarity Extensions in $\omega$-Saturated Structures

`PaperLib.ModelTheory.Saturation.GuardedExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/GuardedExtension.lean) · 10 public theorems · 2 definitions · 508 lines

This module proves multi-tuple type realization for $\omega$-saturated first-order structures, defines guarded bisimilarity on finite variable slots (`GFBisimilarTuple`), and establishes the guarded zig extension theorem into $\omega$-saturated structures over arbitrary relational subsignatures under standard Lean axioms.

**Main definitions**

- `PaperLib.ModelTheory.GuardedFragment.GFBisimilarTuple`: guarded bisimilarity between two variable assignments $\alpha : \mathbb{N} \to M_1$ and $\beta : \mathbb{N} \to M_2$ on a finite set of variable slots $S \subseteq \mathbb{N}$ over a relational subsignature $V_0$.

**Main results**

- `PaperLib.ModelTheory.GuardedFragment.IsOmegaSaturated.exists_realize_fin_type`: every finitely satisfiable $m$-type over a finite parameter set $Y \subseteq M$ in an $\omega$-saturated structure $M$ is realized by an $m$-tuple in $M$.
- `PaperLib.ModelTheory.GuardedFragment.gfBisimilarTuple_iff`, `PaperLib.ModelTheory.GuardedFragment.GFBisimilarTuple.realize_iff`, `PaperLib.ModelTheory.GuardedFragment.GFBisimilarTuple.refl`, `PaperLib.ModelTheory.GuardedFragment.GFBisimilarTuple.symm`, `PaperLib.ModelTheory.GuardedFragment.GFBisimilarTuple.trans`, `PaperLib.ModelTheory.GuardedFragment.GFBisimilarTuple.mono`, `PaperLib.ModelTheory.GuardedFragment.GFBisimilarTuple.mono_vocab`, `PaperLib.ModelTheory.GuardedFragment.GFBisimilarTuple.relMap_iff`: equivalence, monotonicity, and invariance of $V_0$-relational atoms on $S$.
- `PaperLib.ModelTheory.GuardedFragment.GFBisimilarTuple.exists_extension_of_isOmegaSaturated`: guarded zig extension property for `GFBisimilarTuple` into an $\omega$-saturated target structure $M_2$ across an atomic guard $G$ with $V_0$-relation symbol.

**Literature-linked results**

- *theorem, exact match* — Guarded bisimilarity (equivalence on guarded first-order formulas) between variable assignments on a finite set of variables over a relational subsignature. (1 declaration; Andréka, Németi & van Benthem 1998)
- *theorem, exact match* — Realization of finitely satisfiable m-types over finite parameter sets in omega-saturated first-order structures. (1 declaration; Chang & Keisler 1966; Hodges 1993)
- *theorem, exact match* — Atomic invariance of guarded bisimilarity and the guarded zig extension theorem in omega-saturated structures. (3 declarations; Andréka, Németi & van Benthem 1998)

**Sources**: [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Andréka, Németi & van Benthem 1998](https://doi.org/10.1023/a:1004275029985), *Modal Languages and Bounded Fragments of Predicate Logic*


### Hyperfinite Ordered Partitions of the Unit Interval and Riemann–Stieltjes Convergence

`PaperLib.ModelTheory.Saturation.HyperfinitePartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/HyperfinitePartition.lean) · 34 public theorems · 8 definitions · 521 lines

Flags: 2 formalization caveats

Building on `Ultrafilter.HyperfiniteSet`, `Ultrafilter.directedUltrafilter`, and `Ultrafilter.InfinitesimallyClose`, this module formalizes finite ordered partitions of $[0, 1]$, partition mesh, left-endpoint Riemann–Stieltjes sums and step functions, sequential and filter convergence to Lebesgue–Stieltjes integrals $\int_{(0, 1]} g_-\,d\mu_F$ for bounded functions with left limits, and the canonical hyperfinite unit partition with infinitesimal mesh over `Ultrafilter.directedUltrafilter`:

- Sorted subinterval endpoints (`Ultrafilter.unitPartitionLeftNode`, `Ultrafilter.unitPartitionRightNode`), mesh (`Ultrafilter.unitPartitionMesh`), left-endpoint Riemann–Stieltjes sums (`Ultrafilter.leftRiemannStieltjesSum`), and left-endpoint step functions (`Ultrafilter.unitPartitionStep`) over finite subsets $P \subseteq [0, 1]$.
- Subinterval disjointness, covering of $(0, 1]$ when $0, 1 \in P$, step-function integral identity, dominated-convergence limit along vanishing-mesh sequences, uniform $\varepsilon$-$\delta$ mesh bound, filter-general convergence, and infinitesimal proximity in ultrapowers with infinitesimal mesh (`Ultrafilter.infinitesimallyClose_leftRiemannStieltjesSum`).
- Uniform grid points (`Ultrafilter.unitGridPoint`), stagewise finite partitions (`Ultrafilter.hyperfiniteUnitPartitionStage`), and the canonical hyperfinite unit partition (`Ultrafilter.hyperfiniteUnitPartition`), containing every standard point $t \in [0, 1]$ internally, having infinitesimal mesh, and realizing $\int_{(0, 1]} g_-\,d\mu_F$ up to infinitesimals.

**Main declarations**

- `Ultrafilter.unitPartitionLeftNode`, `Ultrafilter.unitPartitionRightNode`, `Ultrafilter.unitPartitionMesh`, `Ultrafilter.leftRiemannStieltjesSum`, `Ultrafilter.unitPartitionStep`: sorted partition endpoints, mesh, left-endpoint Riemann–Stieltjes sum, and left-endpoint step function on $[0, 1]$.
- `Ultrafilter.setIntegral_unitPartitionStep_eq_leftRiemannStieltjesSum`, `Ultrafilter.tendsto_leftRiemannStieltjesSum_seq`, `Ultrafilter.exists_pos_forall_abs_leftRiemannStieltjesSum_sub_lt`, `Ultrafilter.tendsto_leftRiemannStieltjesSum_of_tendsto_mesh`, `Ultrafilter.infinitesimallyClose_leftRiemannStieltjesSum`: Stieltjes step-integral identity, dominated-convergence limit, uniform $\varepsilon$-$\delta$ mesh bound, and ultrapower proximity.
- `Ultrafilter.unitGridPoint`, `Ultrafilter.hyperfiniteUnitPartitionStage`, `Ultrafilter.hyperfiniteUnitPartition`, `Ultrafilter.internalMem_const_hyperfiniteUnitPartition`, `Ultrafilter.infinitesimallyClose_mesh_hyperfiniteUnitPartitionStage`, `Ultrafilter.infinitesimallyClose_leftRiemannStieltjesSum_hyperfiniteUnitPartitionStage`: canonical hyperfinite partition of $[0, 1]$, internal membership of standard points, infinitesimal mesh, and left-endpoint Riemann–Stieltjes representation.

**Literature-linked results**

- *theorem, close match* — Partition mesh, left-endpoint Riemann-Stieltjes sum, step function, and canonical hyperfinite partition of [0, 1] containing all standard points internally. (4 declarations; Goldblatt 1998; Stroyan & Luxemburg 1976; Nonstandard Analysis for the Working Mat 2000)
- *theorem, close match* — Convergence and infinitesimal proximity of hyperfinite left-endpoint Riemann-Stieltjes sums to Lebesgue-Stieltjes integrals along partitions of vanishing/infinitesimal mesh. (7 declarations; Albeverio, Fenstad, Høegh-Krohn & Lindstrøm 1986; Nonstandard Analysis for the Working Mat 2000; Stroyan & Luxemburg 1976)

**Sources**: [Goldblatt 1998](https://doi.org/10.1007/978-1-4612-0615-6), *Lectures on the Hyperreals*; [Stroyan & Luxemburg 1976](https://doi.org/10.1016/s0079-8169(08)x6039-8), *Introduction to The Theory of Infinitesimals*; [Albeverio, Fenstad, Høegh-Krohn & Lindstrøm 1986](https://openalex.org/W1843935787), *Nonstandard Methods in Stochastic Analysis and Mathematical Physics*; [Nonstandard Analysis for the Working Mat 2000](https://doi.org/10.1007/978-94-011-4168-0), *Nonstandard Analysis for the Working Mathematician*


### Nonstandard Internal Application, Internal Sets, Overspill, and Hyperfinite Sets

`PaperLib.ModelTheory.Saturation.InternalSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/InternalSet.lean) · 61 public theorems · 13 definitions · 739 lines

Building on `Filter.Germ` and `Ultrafilter.starSet`, this module develops ultraproduct nonstandard extensions in `Filter.Germ` and `Ultrafilter`: finite-product and finite-sum preservation on constant germs, internal function application (`Ultrafilter.internalApp`), the Boolean algebra of internal subsets (`Ultrafilter.InternalSet`) and internal membership (`Ultrafilter.InternalMem`) bridged to `Ultrafilter.starSet`, internal vs. strictly external subsets (`Ultrafilter.IsInternalSubset`, `Ultrafilter.IsExternalSubset`), coordinatewise existential Łoś transfer and overspill on ^*\mathbb{N}$, and hyperfinite sets (`Ultrafilter.HyperfiniteSet`, `Ultrafilter.IsHyperfiniteInternalSet`) together with internal cardinality, internal sums, and internal infima over meet-semilattices (`Ultrafilter.HyperfiniteSet.inf'`).

**Main declarations**

- `Filter.Germ.const_prod`, `Filter.Germ.const_sum`, `Ultrafilter.internalApp`: finite-product and finite-sum preservation on constant germs and internal function application.
- `Ultrafilter.InternalSet`, `Ultrafilter.InternalMem`, `Ultrafilter.InternalSet.toSet`, `Ultrafilter.InternalSet.toSet_const`, `Ultrafilter.IsInternalSubset`, `Ultrafilter.IsExternalSubset`: internal subsets, internal membership, external view bridged to `Ultrafilter.starSet`, and strict externality.
- `Ultrafilter.eventually_exists_iff_exists_liftRel`, `Ultrafilter.exists_internalMem_notMem_range_const`, `Ultrafilter.isExternalSubset_range_const_of_le_cofinite`: coordinatewise existential Łoś transfer, overspill over cofinite ultrafilters on $\mathbb{N}$, and strict externality of the standard natural numbers.
- `Ultrafilter.HyperfiniteSet`, `Ultrafilter.HyperfiniteSet.toInternalSet`, `Ultrafilter.HyperfiniteSet.card`, `Ultrafilter.HyperfiniteSet.sum`, `Ultrafilter.HyperfiniteSet.Nonempty`, `Ultrafilter.IsHyperfiniteInternalSet`, `Ultrafilter.HyperfiniteSet.inf'`: hyperfinite sets as `Finset` germs, internal bijection characterization, internal sums, internal infima over meet-semilattices, and non-hyperfiniteness of ^*\mathbb{N}$.

**Literature-linked results**

- *theorem, exact match* — Internal function application, internal subsets and membership, internal vs. external subsets, and hyperfinite sets with internal cardinality, summation, and infima. (10 declarations; Goldblatt 1998; Stroyan & Luxemburg 1976; Robinson 1961)
- *theorem, exact match* — Coordinatewise existential transfer, overspill on *N, externality of the standard natural numbers in nonprincipal ultrapowers, and non-hyperfiniteness of infinite internal sets. (5 declarations; Goldblatt 1998; Stroyan & Luxemburg 1976; Robinson 1961)

**Sources**: [Goldblatt 1998](https://doi.org/10.1007/978-1-4612-0615-6), *Lectures on the Hyperreals*; [Stroyan & Luxemburg 1976](https://doi.org/10.1016/s0079-8169(08)x6039-8), *Introduction to The Theory of Infinitesimals*; [Nonstandard Analysis for the Working Mat 2000](https://doi.org/10.1007/978-94-011-4168-0), *Nonstandard Analysis for the Working Mathematician*; [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Robinson 1961](https://doi.org/10.1016/s1385-7258(61)50044-3), *Non-standard Analysis*


### Finite Satisfiability, Conjunction Closure, and One-Step $\kappa$-Type Extensions

`PaperLib.ModelTheory.Saturation.KappaOneStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/KappaOneStep.lean) · 41 public theorems · 12 definitions · 779 lines

This module defines finite satisfiability of partial types over parameter tuples, constructs the inductive conjunction closure of a set of formulas, bridges both notions with directed $1$-types and $\lambda$-saturation, and constructs a same-universe elementary extension realizing all finitely satisfiable $< \kappa$-parameter partial $1$-types over an arbitrary first-order structure without any cardinality restriction on the language.

**Main declarations**

- `FirstOrder.Language.IsFinitelySatisfiableOver`, `FirstOrder.Language.ConjClosure`, `FirstOrder.Language.conjClosure`, `FirstOrder.Language.isLambdaSaturated_iff_forall_isFinitelySatisfiableOver`: finite satisfiability over parameter tuples, conjunction closure, and the $\lambda$-saturation characterization bridge.
- `FirstOrder.Language.KappaOneStepExtension`, `FirstOrder.Language.kappaOneStepEmbedding`, `FirstOrder.Language.exists_realize_kappaOneStepExtension`, `FirstOrder.Language.exists_realize_kappaOneStepExtension_set`: same-universe one-step elementary extension realizing all finitely satisfiable $< \kappa$-parameter $1$-types over $M$.
- `FirstOrder.Language.natNeOneTypeFormula`, `FirstOrder.Language.realize_natNeOneTypeFormula`, `FirstOrder.Language.exists_nontrivial_isFinitelySatisfiableOver_omitted`: concrete inequality $1$-type over $\mathbb{N}$ and nontrivial separation witnesses for finite satisfiability and conjunction closure.

**Literature-linked results**

- *theorem, exact match* — Finite satisfiability of partial types over parameter tuples, conjunction closure, and the canonical one-step &lt; kappa-type realizing elementary extension. (4 declarations; Chang & Keisler 1966; Hodges 1993)
- *theorem, exact match* — One-step compactness construction of an elementary extension realizing all finitely satisfiable 1-types over parameter sets of cardinality &lt; kappa. (5 declarations; Chang & Keisler 1966; Hodges 1993; Morley & Vaught 1962)

**Sources**: [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Morley & Vaught 1962](https://doi.org/10.7146/math.scand.a-10648), *Homogeneous Universal Models.*


### Transfinite Elementary Chains and $\kappa$-Saturated Elementary Extensions

`PaperLib.ModelTheory.Saturation.KappaSaturatedExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/KappaSaturatedExtension.lean) · 29 public theorems · 14 definitions · 963 lines

This module constructs $\kappa$-saturating transfinite elementary chains over arbitrary well-ordered index sets via Zorn's lemma, proves colimit $\kappa$-saturation when the index cofinality is at least $\max(\aleph_0, \kappa)$, and establishes the unconditional existence of $\kappa$-saturated elementary extensions (including $\aleph_1$, $(\#M)^+$, and $\max(\aleph_0, |L|)^+$ specializations) as well as $\kappa$-saturated models of satisfiable first-order theories without any cardinality restriction on the language.

**Main declarations**

- `FirstOrder.Language.TransfiniteKappaChain`, `FirstOrder.Language.TransfiniteKappaChain.IsKappaSaturating`, `FirstOrder.Language.exists_transfiniteKappaChain`: transfinite $< \kappa$-type realizing elementary chains, the $\kappa$-saturating predicate, and existence over well-ordered index sets.
- `FirstOrder.Language.DirectLimit.exists_tuple_ofElementary_of_lt_cof`, `FirstOrder.Language.exists_isLambdaSaturated_of_transfiniteKappaChain`: cofinality tuple factorization and colimit $\kappa$-saturation for $\kappa$-saturating transfinite chains.
- `FirstOrder.Language.KappaSaturatedExtension`, `FirstOrder.Language.KappaSaturatedExtensionOf`, `FirstOrder.Language.exists_elementaryEmbedding_isLambdaSaturated`: same-universe and general-universe $\kappa$-saturated elementary extensions (with specializations to $\aleph_1$, $(\#M)^+$, and $\max(\aleph_0, |L|)^+$).
- `FirstOrder.Language.Theory.IsSatisfiable.exists_model_isLambdaSaturated`, `FirstOrder.Language.Theory.IsSatisfiable.exists_model_isLambdaSaturated_aleph1`, `FirstOrder.Language.Theory.IsSatisfiable.exists_model_isLambdaSaturated_succ_card`: existence of $\kappa$-saturated, $\aleph_1$-saturated, and $\max(\aleph_0, |L|)^+$-saturated models of satisfiable first-order theories.

**Literature-linked results**

- *theorem, exact match* — Transfinite kappa-saturating elementary chains and canonical kappa-saturated elementary extensions. (6 declarations; Chang & Keisler 1966; Hodges 1993)
- *theorem, exact match* — Existence of kappa-saturated elementary extensions (including aleph_1, (#M)^+, and |L|^+ specializations) and kappa-saturated models of arbitrary satisfiable first-order theories via chains of cofinality >= max(aleph_0, kappa). (8 declarations; Chang & Keisler 1966; Hodges 1993; Morley & Vaught 1962)

**Sources**: [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Morley & Vaught 1962](https://doi.org/10.7146/math.scand.a-10648), *Homogeneous Universal Models.*


### The Keisler–Shelah Ultrapower Isomorphism Theorem and Valued-Field Specializations

`PaperLib.ModelTheory.Saturation.KeislerShelah` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/KeislerShelah.lean) · 10 public theorems · 11 definitions · 1,326 lines

This module proves Shelah's GCH-free Keisler–Shelah ultrapower isomorphism theorem inside `namespace PaperLib`, strictly under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) on `FirstOrder.Language.ElementarilyEquivalent`, establishes base cases and hypothesis-sharpness counterexamples, and derives the full biconditional characterization together with valued-field ultrapower isomorphism bridges for `RingElemEquiv` and `ValElemEquiv`.

**Main results**

- `PaperLib.FirstOrder.Language.exists_ultrapower_equiv_of_equiv`: isomorphic first-order structures admit isomorphic ultrapowers along a principal ultrafilter.
- `PaperLib.FirstOrder.Language.elementarilyEquivalent_of_exists_ultrapower_equiv`: converse direction of Keisler–Shelah via Łoś's theorem.
- `PaperLib.FirstOrder.Language.not_exists_ultrapower_equiv_of_not_elementarilyEquivalent`: necessity of elementary equivalence for admitting isomorphic ultrapowers.
- `PaperLib.FirstOrder.Language.ElementarilyEquivalent.exists_ultrapower_equiv`: the Keisler–Shelah ultrapower isomorphism theorem (Shelah 1971; Hodges 1993, Theorem 9.5.7).
- `PaperLib.FirstOrder.Language.elementarilyEquivalent_iff_exists_ultrapower_equiv`: full Keisler–Shelah characterization of elementary equivalence.
- `PaperLib.FirstOrder.ValuedField.not_exists_ultrapowerField_ringEquiv_zmod`: sharpness of elementary equivalence (`ZMod 2` and `ZMod 3` are not ring-elementarily equivalent and admit no ring-isomorphic `UltrapowerField`s over any index universe).
- `PaperLib.FirstOrder.ValuedField.ringElemEquiv_and_not_nonempty_ringEquiv_algClosure`: sharpness of passing to an ultrapower (`AlgebraicClosure ℚ` and `AlgebraicClosure (HahnSeries ℤ ℚ)` are elementarily equivalent fields that are not directly ring-isomorphic).
- `PaperLib.FirstOrder.ValuedField.ValElemEquiv.exists_ultrapower_ringEquiv`: elementarily equivalent valued fields `(K, A)` and `(L, B)` admit a common ultrafilter `U` and a ring isomorphism `e : UltrapowerField U K ≃+* UltrapowerField U L` identifying `ultrapower U A` with `(ultrapower U B).comap e.toRingHom`.
- `PaperLib.FirstOrder.ValuedField.RingElemEquiv.exists_ultrapowerField_ringEquiv`: elementarily equivalent fields admit ring-isomorphic `UltrapowerField`s.
- `PaperLib.FirstOrder.ValuedField.exists_ultrapowerField_ringEquiv_algClosure_and_not_equiv`: non-degenerate witness combining sharpness with the Keisler–Shelah ultrapower isomorphism for `AlgebraicClosure ℚ` and `AlgebraicClosure (HahnSeries ℤ ℚ)`.

**Literature-linked results**

- *theorem, exact match* — Keisler-Shelah ultrapower isomorphism theorem: two L-structures are elementarily equivalent iff they admit isomorphic ultrapowers along some ultrafilter. Proved directly under standard Lean axioms without GCH following Shelah (1971, Israel Journal of Mathematics 10, 224-233); Keisler (1961) proved the result under GCH. (2 declarations; Shelah 1971; Keisler 1961; Hodges 1993; Chang & Keisler 1966)
- *theorem, exact match* — Unconditional principal-ultrafilter base case for isomorphic structures and converse direction via Los's theorem. (3 declarations; Chang & Keisler 1966; Hodges 1993)
- *theorem, narrower than source* — Specialization of the Keisler-Shelah ultrapower isomorphism theorem to elementarily equivalent rings and valued fields. (2 declarations; Shelah 1971; Hodges 1993)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Bell & Slomson 1969](https://openalex.org/W1809048060), *Models and Ultraproducts : An Introduction*; [Shelah 1971](https://doi.org/10.1007/bf02771574), *Every two elementarily equivalent models have isomorphic ultrapowers*; [Keisler 1961](https://doi.org/10.1016/s1385-7258(61)50048-0), *Ultraproducts and elementary classes*


### Loeb Measure, S-Measurability, and the Henson–Wattenberg Theorem

`PaperLib.ModelTheory.Saturation.LoebMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/LoebMeasure.lean) · 36 public theorems · 9 definitions · 1,008 lines

Flags: 1 formalization caveat

Given an ultrafilter $\mathcal{U}$ on an index set $I$ and an additive content $\mu : \mathcal{A} \to [0, \infty]$ on a set algebra $\mathcal{A} \subseteq \mathcal{P}(X)$ with $\mu(X) < \infty$, this module constructs the Loeb premeasure ${}^\circ({}^*\mu)$ on the algebra ${}^*\mathcal{A}$ of internal subsets of $X^I / \mathcal{U}$ belonging $\mathcal{U}$-almost everywhere to $\mathcal{A}$, proves countable additivity and $\sigma$-subadditivity of ${}^\circ({}^*\mu)$ via countable saturation (`Ultrafilter.IsDirectedSaturated U ℕ X`), extends it via Carathéodory extension to the Loeb measure `PaperLib.Ultrafilter.loebMeasure` on the generated Loeb $\sigma$-algebra `PaperLib.Ultrafilter.loebMeasurableSpace`, restricts to the S-measurable $\sigma$-algebra `PaperLib.Ultrafilter.sMeasurableSpace` as `PaperLib.Ultrafilter.sMeasure`, and proves the Henson–Wattenberg characterization of S-measurable sets for countably additive finite measures.

**Main definitions**

- `PaperLib.Ultrafilter.starConstAlgebra`, `PaperLib.Ultrafilter.starInternalAlgebra`: the external algebras $\mathcal{A}_0 = \{{}^*B \mid B \in \mathcal{A}\}$ and ${}^*\mathcal{A}$ on $X^I / \mathcal{U}$.
- `PaperLib.Ultrafilter.sMeasurableSpace`, `PaperLib.Ultrafilter.loebMeasurableSpace`: the $\sigma$-algebras $\mathcal{A}_S = \sigma(\mathcal{A}_0)$ and $\mathcal{A}_L = \sigma({}^*\mathcal{A})$ with $\mathcal{A}_S \le \mathcal{A}_L$.
- `PaperLib.Ultrafilter.loebPremeasure`: the real-to-ENNReal standard-part content ${}^\circ({}^*\mu)$ on ${}^*\mathcal{A}$.
- `PaperLib.Ultrafilter.loebMeasure`, `PaperLib.Ultrafilter.sMeasure`: the Carathéodory Loeb measure $\mu_L$ and its restriction to $\mathcal{A}_S$.

**Main results**

- `PaperLib.Ultrafilter.isSetAlgebra_starConstAlgebra`, `PaperLib.Ultrafilter.isSetAlgebra_starInternalAlgebra`, `PaperLib.Ultrafilter.sMeasurableSpace_le_loebMeasurableSpace`: algebra and $\sigma$-algebra inclusion properties.
- `PaperLib.Ultrafilter.isSigmaSubadditive_loebPremeasure`: $\sigma$-subadditivity of ${}^\circ({}^*\mu)$ under countable saturation.
- `PaperLib.Ultrafilter.loebMeasure_starSet`, `PaperLib.Ultrafilter.loebMeasure_biInter_starSet`, `PaperLib.Ultrafilter.isFiniteMeasure_loebMeasure`, `PaperLib.Ultrafilter.isProbabilityMeasure_loebMeasure`: agreement of $\mu_L$ with $\mu$ on star-sets and finite intersections, plus finiteness and probability instances.
- `PaperLib.Ultrafilter.hensonWattenberg_sMeasurable`, `PaperLib.Ultrafilter.loebMeasure_eq_preimage_const`, `PaperLib.Ultrafilter.loebMeasure_eq_iInf_starSet`, `PaperLib.Ultrafilter.loebMeasure_eq_iSup_starSet`: the Henson–Wattenberg (1981) theorem equating $\mu_L(A)$, outer/inner star approximations, and $\mu(A \cap X)$ for every $A \in \mathcal{A}_S$.

**Literature-linked results**

- *theorem, exact match* — Internal set algebra *A, generated Loeb sigma-algebra, Loeb premeasure st(*mu), and Caratheodory-extended Loeb measure. (4 declarations; Loeb 1975; Cutland 1983; Cutland 2000)
- *theorem, exact match* — Standard-extension algebra A_0 = {*B | B in A}, S-measurable sigma-algebra A_S = sigma(A_0), and restricted S-measure. (3 declarations; Henson & Wattenberg 1981; Cutland 2000)
- *theorem, exact match* — Loeb's theorem: under countable saturation, the standard-part premeasure st(*mu) is sigma-subadditive/countably additive on *A and extends uniquely to a finite/probability measure on sigma(*A). (5 declarations; Loeb 1975; Cutland 1983; Albeverio, Fenstad, Høegh-Krohn & Lindstrøm 1986)
- *theorem, exact match* — Henson-Wattenberg theorem characterizing S-measurable sets and equating their Loeb measure with the standard measure of the standard-point trace. (5 declarations; Henson & Wattenberg 1981; Cutland 2000)

**Sources**: [Cutland 2000](https://doi.org/10.1007/b76881), *Loeb Measures in Practice: Recent Advances*; [Albeverio, Fenstad, Høegh-Krohn & Lindstrøm 1986](https://openalex.org/W1843935787), *Nonstandard Methods in Stochastic Analysis and Mathematical Physics*; [Nonstandard Analysis for the Working Mat 2000](https://doi.org/10.1007/978-94-011-4168-0), *Nonstandard Analysis for the Working Mathematician*; [Goldblatt 1998](https://doi.org/10.1007/978-1-4612-0615-6), *Lectures on the Hyperreals*; [Loeb 1975](https://doi.org/10.1090/s0002-9947-1975-0390154-8), *Conversion from Nonstandard to Standard Measure Spaces and Applications in Probability Theory*; [Cutland 1983](https://doi.org/10.1112/blms/15.6.529), *Nonstandard Measure Theory and its Applications*; [Henson & Wattenberg 1981](https://doi.org/10.1090/s0002-9939-1981-0597662-3), *Egoroff’s theorem and the distribution of standard points in a nonstandard model*


### Loeb-Type Radon–Nikodym Standardization and Sub-Sigma-Algebra Criteria

`PaperLib.ModelTheory.Saturation.LoebStandardization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/LoebStandardization.lean) · 25 public theorems · 2 definitions · 729 lines

Flags: 1 formalization caveat

Building on `PaperLib.Ultrafilter.internalSetIntegral`, `PaperLib.MeasureTheory.internalCondExp`, and `PaperLib.Ultrafilter.IsSIntegrable`, this module formalizes Loeb-type standard-part measures, Radon–Nikodym standardization of S-integrable families over finite measure spaces, bounded multiplier standardization formulas, and sub-$\sigma$-algebra conditional expectation and measurability criteria:

- Countable additivity of $\mathrm{st}([\int_{A_n} X_i\,d\nu]_{\mathcal{U}})$ over pairwise disjoint measurable sequences (`Ultrafilter.hasSum_st_internalSetIntegral_iUnion`), defining the finite measure `Ultrafilter.standardPartMeasure` ($\mu_X \ll \nu$) and the Radon–Nikodym standardization `Ultrafilter.standardizeRN` ($Y = d\mu_X / d\nu$).
- Measurability, nonnegativity, $\nu$-integrability, standard-part and infinitesimal proximity identities (`Ultrafilter.st_internalSetIntegral_eq_setIntegral_standardizeRN`, `Ultrafilter.infinitesimallyClose_internalSetIntegral_standardizeRN`), almost-everywhere uniqueness, and bounded-multiplier expectation identities (`Ultrafilter.st_internalSetIntegral_mul_eq`, `Ultrafilter.infinitesimallyClose_internalSetIntegral_mul_standardizeRN`).
- Self-adjointness of conditional expectation against $[0, 1]$-clamped conditional indicators, standardization of `PaperLib.MeasureTheory.internalCondExp`, almost-everywhere agreement with $\nu[Y \mid m_B]$, and genuine $m_B$-measurability of `Ultrafilter.standardizeRN` when $m_B$ is $\nu$-null-complete (`Ultrafilter.measurable_standardizeRN_of_null_complete`).

**Main declarations**

- `Ultrafilter.standardPartMeasure`, `Ultrafilter.standardizeRN`: the Loeb-type standard-part measure $\mu_X$ and Radon–Nikodym standardization $Y = d\mu_X / d\nu$.
- `Ultrafilter.hasSum_st_internalSetIntegral_iUnion`, `Ultrafilter.isFiniteMeasure_standardPartMeasure`, `Ultrafilter.absolutelyContinuous_standardPartMeasure`, `Ultrafilter.st_internalSetIntegral_eq_setIntegral_standardizeRN`, `Ultrafilter.infinitesimallyClose_internalSetIntegral_standardizeRN`, `Ultrafilter.ae_eq_standardizeRN_of_forall_infinitesimallyClose`, `Ultrafilter.st_internalSetIntegral_mul_eq`, `Ultrafilter.infinitesimallyClose_internalSetIntegral_mul_standardizeRN`: countable additivity, properties of $\mu_X$ and $Y$, almost-everywhere uniqueness, and bounded-multiplier formulas.
- `Ultrafilter.setIntegral_condExp_eq_integral_clampedIndicator_mul`, `Ultrafilter.st_internalSetIntegral_internalCondExp_eq`, `Ultrafilter.infinitesimallyClose_internalSetIntegral_internalCondExp_standardizeRN`, `Ultrafilter.standardizeRN_ae_eq_condExp`, `Ultrafilter.exists_measurable_ae_eq_standardizeRN`, `Ultrafilter.measurable_standardizeRN_of_null_complete`: sub-$\sigma$-algebra conditional expectation standardization and measurability criteria.

**Literature-linked results**

- *theorem, close match* — Standard-part finite measure mu_X(A) = st([int_A X_i d nu]_U) and Radon-Nikodym standardization Y = d mu_X / d nu of an S-integrable nonnegative family. (2 declarations; Loeb 1975; Anderson 1976; Cutland 1983; Albeverio, Fenstad, Høegh-Krohn & Lindstrøm 1986)
- *theorem, close match* — Countable additivity and absolute continuity of the standard-part measure, integrability and a.e. uniqueness of the Radon-Nikodym standardization, bounded-multiplier expectation standardization, and compatibility with conditional expectations. (10 declarations; Loeb 1975; Anderson 1976; Cutland 1983; Albeverio, Fenstad, Høegh-Krohn & Lindstrøm 1986)

**Sources**: [Albeverio, Fenstad, Høegh-Krohn & Lindstrøm 1986](https://openalex.org/W1843935787), *Nonstandard Methods in Stochastic Analysis and Mathematical Physics*; [Cutland 2000](https://doi.org/10.1007/b76881), *Loeb Measures in Practice: Recent Advances*; [Nonstandard Analysis for the Working Mat 2000](https://doi.org/10.1007/978-94-011-4168-0), *Nonstandard Analysis for the Working Mathematician*; [Loeb 1975](https://doi.org/10.1090/s0002-9947-1975-0390154-8), *Conversion from Nonstandard to Standard Measure Spaces and Applications in Probability Theory*; [Anderson 1976](https://doi.org/10.1007/bf02756559), *A non-standard representation for Brownian Motion and Itô integration*; [Cutland 1983](https://doi.org/10.1112/blms/15.6.529), *Nonstandard Measure Theory and its Applications*


### Quantifier Transfer, Order Transfer, and the Canonical Monster Extension

`PaperLib.ModelTheory.Saturation.MonsterExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/MonsterExtension.lean) · 52 public theorems · 7 definitions · 606 lines

This module establishes quantifier-transfer, definability, preorder/partial-order/linear-order transfer, and internal extremum principles over `FirstOrder.Language.fullOn α`, and constructs the canonical $(2^{|\beta\alpha|})^+$-saturated monster extension `FirstOrder.Language.MonsterExt α`.

**Main declarations**

- `FirstOrder.Language.fullOn.starPred_transfer_forall`, `FirstOrder.Language.fullOn.starRel_transfer_forall₁`, `FirstOrder.Language.fullOn.starRel_transfer_forall₂`, `FirstOrder.Language.fullOn.definable_starSet`, `FirstOrder.Language.fullOn.definable_starTupleSet`, `FirstOrder.Language.fullOn.definable_starRel₂`: quantifier transfer and `∅`-definability of star sets and relations.
- `FirstOrder.Language.fullOn.starRel_le_refl`, `FirstOrder.Language.fullOn.starRel_le_trans`, `FirstOrder.Language.fullOn.starRel_le_antisymm`, `FirstOrder.Language.fullOn.starRel_le_total`, `FirstOrder.Language.fullOn.starRel_lt_trichotomy`, `FirstOrder.Language.fullOn.exists_max_starPred_le`, `FirstOrder.Language.fullOn.exists_min_starPred`: order transfer and internal bounded extrema.
- `FirstOrder.Language.monsterKappa`, `FirstOrder.Language.MonsterExt`, `FirstOrder.Language.MonsterExt.emb`, `FirstOrder.Language.MonsterExt.isLambdaSaturated`, `FirstOrder.Language.MonsterExt.exists_notMem_range_of_infinite`: the canonical $(2^{|\beta\alpha|})^+$-saturated monster extension of `α`.

**Literature-linked results**

- *theorem, close match* — Canonical (2^{|beta alpha|})^+-saturated nonstandard monster extension of a base set alpha in the full language. (3 declarations; Di Nasso, Goldbring & Lupini 2019; Goldblatt 1998)
- *theorem, exact match* — Universal quantifier transfer, preorder/linear-order transfer, and internal bounded maximum/minimum principles over fullOn alpha. (10 declarations; Goldblatt 1998; Stroyan & Luxemburg 1976; Di Nasso, Goldbring & Lupini 2019)
- *theorem, close match* — Saturation of MonsterExt alpha (including aleph_1-saturation) and existence of nonstandard elements in *A for every infinite subset A. (4 declarations; Di Nasso, Goldbring & Lupini 2019; Chang & Keisler 1966)

**Sources**: [Goldblatt 1998](https://doi.org/10.1007/978-1-4612-0615-6), *Lectures on the Hyperreals*; [Di Nasso, Goldbring & Lupini 2019](https://doi.org/10.1007/978-3-030-17956-4), *Nonstandard Methods in Ramsey Theory and Combinatorial Number Theory*; [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Stroyan & Luxemburg 1976](https://doi.org/10.1016/s0079-8169(08)x6039-8), *Introduction to The Theory of Infinitesimals*


### Internal Saturation, Directed Ultrafilters, and First-Order Ultrapower Saturation Bridges

`PaperLib.ModelTheory.Saturation.NonstandardExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/NonstandardExtension.lean) · 50 public theorems · 6 definitions · 752 lines

Building on `Ultrafilter.InternalSet`, `Ultrafilter.InternalMem`, and `Ultrafilter.HyperfiniteSet`, this module formalizes internal intersection and saturation properties of ultraproduct nonstandard extensions in `Ultrafilter` and bridges them to standard-family ultrapower saturation and model-theoretic $\lambda$-saturation of first-order ultrapowers:

- The internal finite intersection property (`Ultrafilter.HasInternalFIP`), directed saturation (`Ultrafilter.IsDirectedSaturated`), cardinal $\kappa$-saturation (`Ultrafilter.IsKappaSaturated`), and internal filter bases (`Ultrafilter.IsInternalFilterBase`).
- Directed saturation for finite index types, $\aleph_0$-saturation of every ultraproduct, the equivalence between $\kappa$-saturation and realization of internal filter bases of cardinality $< \kappa$, countable ($\aleph_1$) saturation over cofinite ultrafilters on $\mathbb{N}$, and principal-ultrafilter counterexamples.
- Hyperfinite interpolants sandwiching standard subsets $S \subseteq \gamma$ inside `Ultrafilter.HyperfiniteSet`, stage-dependent saturation over directed ultrafilters on $\mathrm{Finset}\,\gamma$, and the canonical diagonal hyperfinite sets `Ultrafilter.diagonalHyperfiniteSet` and `Ultrafilter.diagonalHyperfiniteSubset`.
- Bridges from `Ultrafilter.IsDirectedSaturated` and `Ultrafilter.IsKappaSaturated` to `Ultrafilter.IsSaturatedUltrapower` and to `FirstOrder.Language.IsLambdaSaturated` on `FirstOrder.Language.Ultrapower` (yielding $\aleph_1$- and $\aleph_0$-saturation of countable ultrapowers over cofinite ultrafilters on $\mathbb{N}$ when the language has countably many symbols).

**Main declarations**

- `Ultrafilter.HasInternalFIP`, `Ultrafilter.IsDirectedSaturated`, `Ultrafilter.IsKappaSaturated`, `Ultrafilter.IsInternalFilterBase`: internal finite intersection property, directed saturation, $\kappa$-saturation, and internal filter bases.
- `Ultrafilter.isKappaSaturated_aleph0`, `Ultrafilter.isKappaSaturated_iff_forall_isInternalFilterBase`, `Ultrafilter.isDirectedSaturated_nat_of_le_cofinite`, `Ultrafilter.isKappaSaturated_aleph_one_of_le_cofinite`: $\aleph_0$-saturation, filter-base characterization, and countable saturation over `Filter.cofinite`.
- `Ultrafilter.HyperfiniteSet.exists_subset_of_isDirectedSaturated`, `Ultrafilter.exists_common_internalMem_of_stage_nonempty`, `Ultrafilter.diagonalHyperfiniteSet`, `Ultrafilter.diagonalHyperfiniteSubset`: hyperfinite interpolants from directed saturation and diagonal hyperfinite sets over directed ultrafilters.
- `Ultrafilter.isSaturatedUltrapower_of_forall_isDirectedSaturated`, `Ultrafilter.IsKappaSaturated.isSaturatedUltrapower`, `Ultrafilter.realize_formula_ultrapower_iff`, `Ultrafilter.isLambdaSaturated_ultrapower_of_isKappaSaturated`, `Ultrafilter.isLambdaSaturated_ultrapower_aleph_one_of_le_cofinite`, `Ultrafilter.isLambdaSaturated_ultrapower_aleph0_of_le_cofinite`: bridges to standard-family ultrapower saturation and model-theoretic $\lambda$-saturation of ultrapowers.

**Literature-linked results**

- *theorem, exact match* — Internal finite intersection property, directed and cardinal kappa-saturation for internal families, internal filter bases, and canonical diagonal hyperfinite sets. (6 declarations; Goldblatt 1998; Stroyan & Luxemburg 1976; Nonstandard Analysis for the Working Mat 2000)
- *theorem, exact match* — Hyperfinite covering of standard subsets, internal aleph_1-saturation over nonprincipal ultrafilters on N, failure on principal ultrafilters, and bridge to model-theoretic lambda-saturation of ultrapowers. (9 declarations; Goldblatt 1998; Stroyan & Luxemburg 1976; Chang & Keisler 1966)

**Sources**: [Goldblatt 1998](https://doi.org/10.1007/978-1-4612-0615-6), *Lectures on the Hyperreals*; [Stroyan & Luxemburg 1976](https://doi.org/10.1016/s0079-8169(08)x6039-8), *Introduction to The Theory of Infinitesimals*; [Nonstandard Analysis for the Working Mat 2000](https://doi.org/10.1007/978-94-011-4168-0), *Nonstandard Analysis for the Working Mathematician*; [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*


### Self-Contained Omega-Chain Type-Realizing Elementary Extensions

`PaperLib.ModelTheory.Saturation.OmegaTypeChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/OmegaTypeChain.lean) · 5 public theorems · 18 definitions · 728 lines

This module provides a self-contained construction, using standard Lean axioms, of an elementary extension of any nonempty first-order structure that realizes every finitely satisfiable finitary type over the image of the base structure together with any finite set of additional parameters.

**Main definitions**

- `PaperLib.FirstOrder.Language.RealizesTypesOverBaseUnionFinite`: Predicate expressing that an `L`-structure realizes every finitely satisfiable `m`-type over `B ∪ F` for every finite subset `F`.

**Main results**

- `PaperLib.FirstOrder.Language.RealizesTypesOverBaseUnionFinite.realize_of_subset`: Realization of finitely satisfiable types over any subset of `B ∪ F` indexed by an arbitrary finite variable type.
- `PaperLib.FirstOrder.Language.RealizesTypesOverBaseUnionFinite.reduct`: Preservation under language reducts.
- `PaperLib.FirstOrder.Language.exists_elementaryEmbedding_realize_over_base_union_finite`: Every nonempty `L`-structure in `Type (max u v)` admits an elementary embedding into an `L`-structure in the same universe realizing all finitely satisfiable finitary types over the image of the base structure union any finite set.

**Literature-linked results**

- *theorem, close match* — Predicate that an L-structure realizes every finitely satisfiable m-type over B union F for all finite parameter subsets F. (1 declaration; Chang & Keisler 1966; Hodges 1993)
- *theorem, close match* — Reduct preservation and omega-chain existence of a same-universe elementary extension realizing all finitely satisfiable finitary types over the image of the base structure union any finite set. (3 declarations; Chang & Keisler 1966; Hodges 1993)

**Sources**: [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*


### Recursive Partial Types and Recursively Saturated Structures

`PaperLib.ModelTheory.Saturation.RecursiveSaturation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/RecursiveSaturation.lean) · 21 public theorems · 8 definitions · 769 lines

This module develops recursive partial types (`FirstOrder.Language.IsRecursiveType`) and recursively saturated first-order structures (`FirstOrder.Language.IsRecursivelySaturated`) over effective first-order languages (`FirstOrder.Language.ComputableLanguage`), unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- Recursive partial types $p \subseteq L.\mathrm{Formula}\,(\mathrm{Fin}\,m \oplus \mathrm{Fin}\,n)$ and closure under finiteness, empty sets, unions, intersections, and finite insertions.
- Preservation and reflection of finite satisfiability along elementary embeddings for arbitrary finite variable tuples (`FirstOrder.Language.ElementaryEmbedding.isFinitelySatisfiableOver_comp_iff`), isomorphism invariance of recursive saturation (`FirstOrder.Language.Equiv.isRecursivelySaturated_iff`), full finite-tuple type realization in $\aleph_0$-saturated structures (`FirstOrder.Language.IsLambdaSaturated.exists_realize_fin_of_isFinitelySatisfiableOver`), and the implications from $\aleph_0$-saturation, saturation, and finiteness to recursive saturation.
- Barwise–Schlipf existence of countable recursively saturated elementary extensions for every countable structure over a computable language (`FirstOrder.Language.exists_countable_recursivelySaturated_extension`).
- Non-recursive-saturation of the standard model $\mathbb{N}$ in `FirstOrder.Language.arithmetic` (`FirstOrder.Arithmetic.not_isRecursivelySaturated_nat`), automatic nonstandardness of every recursively saturated model of $\mathsf{PA}^-$ (`FirstOrder.Arithmetic.not_surjective_standardEmbedding_of_isRecursivelySaturated`), and existence of countable nonstandard recursively saturated models of `trueArithmetic` and `peanoTheory` (`FirstOrder.Arithmetic.exists_countable_recursivelySaturated_model_peanoTheory`).

**Main definitions**

- `FirstOrder.Language.IsRecursiveType`: recursive partial type predicate via computability of the set of Gödel codes under `FirstOrder.Language.encodeFormula`.
- `FirstOrder.Language.IsRecursivelySaturated`: recursive saturation predicate requiring realization of all finitely satisfiable recursive partial types over finite parameter tuples.

**Main results**

- `FirstOrder.Language.isRecursiveType_def`, `FirstOrder.Language.isRecursiveType_iff`, `FirstOrder.Language.isRecursiveType_empty`, `FirstOrder.Language.IsRecursiveType.of_finite`, `FirstOrder.Language.IsRecursiveType.union`, `FirstOrder.Language.IsRecursiveType.inter`, `FirstOrder.Language.IsRecursiveType.insert`: definitional unfolding and Boolean/finite closure properties of recursive partial types.
- `FirstOrder.Language.isRecursivelySaturated_def`, `FirstOrder.Language.isRecursivelySaturated_iff`, `FirstOrder.Language.IsRecursivelySaturated.realize_fin`, `FirstOrder.Language.IsRecursivelySaturated.realize_fin_of_singleton`: characterization and tuple-realization projections for recursively saturated structures.
- `FirstOrder.Language.ElementaryEmbedding.isFinitelySatisfiableOver_comp_iff`, `FirstOrder.Language.Equiv.isRecursivelySaturated_iff`, `FirstOrder.Language.IsLambdaSaturated.exists_realize_fin_of_isFinitelySatisfiableOver`, `FirstOrder.Language.IsLambdaSaturated.isRecursivelySaturated`, `FirstOrder.Language.IsSaturated.isRecursivelySaturated`, `FirstOrder.Language.IsRecursivelySaturated.of_finite`: elementary transfer, isomorphism invariance, and implications from $\aleph_0$-saturation, saturation, and finiteness.
- `FirstOrder.Language.exists_countable_recursivelySaturated_extension`: Barwise–Schlipf existence of countable recursively saturated elementary extensions.
- `FirstOrder.Arithmetic.not_isRecursivelySaturated_nat`, `FirstOrder.Arithmetic.not_surjective_standardEmbedding_of_isRecursivelySaturated`, `FirstOrder.Arithmetic.exists_countable_recursivelySaturated_model_peanoTheory`: failure of recursive saturation for $\mathbb{N}$ and countable recursively saturated nonstandard models of arithmetic.

**Literature-linked results**

- *theorem, exact match* — Recursive partial types over effective first-order signatures and recursively saturated structures. (2 declarations; Barwise & Schlipf 1976; Kaye 1991)
- *theorem, exact match* — Isomorphism invariance, implication from aleph_0-saturation and finiteness to recursive saturation, and the Barwise-Schlipf existence theorem for countable recursively saturated elementary extensions. (5 declarations; Barwise & Schlipf 1976; Kaye 1991; Hodges 1993)
- *theorem, exact match* — Non-recursive-saturation of the standard model N of arithmetic, automatic nonstandardness of recursively saturated models of PA^-, and existence of countable recursively saturated models of PA. (3 declarations; Kaye 1991; Barwise & Schlipf 1976)

**Sources**: [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Barwise & Schlipf 1976](https://doi.org/10.1017/s0022481200051604), *An introduction to recursively saturated and resplendent models*


### Real-Germ Standard-Part Calculus, Internal Expectations, and S-Integrability

`PaperLib.ModelTheory.Saturation.SIntegrability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/SIntegrability.lean) · 57 public theorems · 4 definitions · 1,390 lines

Flags: 1 formalization caveat

Building on `Ultrafilter.monadSet`, `Ultrafilter.nearstandard`, `Ultrafilter.InfinitesimallyClose`, and `Ultrafilter.st`, this module develops the ordered real-germ standard-part and infinitesimal calculus on `Filter.Germ` together with internal lower Lebesgue and Bochner set-expectations, internal conditional expectations, and general-measure S-integrability over an ultrafilter. All declarations are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Ultrafilter.internalSetLIntegral`: internal lower Lebesgue set-expectation along an ultrafilter.
- `PaperLib.Ultrafilter.internalSetIntegral`: internal Bochner set-expectation along an ultrafilter.
- `PaperLib.MeasureTheory.internalCondExp`: coordinatewise internal conditional expectation.
- `PaperLib.Ultrafilter.IsSIntegrable`: general-measure S-integrability (finite total $L^1$ bound, upper-tail vanishing, and lower-tail vanishing).

**Main results**

- `PaperLib.Ultrafilter.mem_nearstandard_real_iff_exists_abs_le`, `PaperLib.Ultrafilter.st_mono`, `PaperLib.Ultrafilter.st_abs`, `PaperLib.Ultrafilter.st_mul_real`, `PaperLib.Ultrafilter.infinitesimallyClose_real_iff_lt`, `PaperLib.Ultrafilter.infinitesimallyClose_of_le_of_le`, `PaperLib.Ultrafilter.infinitesimallyClose_of_abs_sub_le`: real-germ nearstandardness, standard-part monotonicity and multiplicativity, $\varepsilon$-bounds, and squeeze principles.
- `PaperLib.MeasureTheory.setIntegral_le_mul_measureReal_add_tail`, `PaperLib.Ultrafilter.isSIntegrable_iff_of_isFiniteMeasure`, `PaperLib.Ultrafilter.IsSIntegrable.eventually_integrable`, `PaperLib.Ultrafilter.isSIntegrable_iff_internalSetIntegral_lt`, `PaperLib.Ultrafilter.IsSIntegrable.exists_abs_internalSetIntegral_le`, `PaperLib.Ultrafilter.IsSIntegrable.mem_nearstandard_internalSetIntegral`: truncation-and-tail inequality, finite-measure upper-tail equivalence, stagewise Bochner integrability, uniform standard bounds, and nearstandardness of internal set-expectations.
- `PaperLib.Ultrafilter.IsSIntegrable.abs`, `PaperLib.Ultrafilter.IsSIntegrable.neg`, `PaperLib.Ultrafilter.IsSIntegrable.const_mul`, `PaperLib.Ultrafilter.IsSIntegrable.mono`, `PaperLib.Ultrafilter.IsSIntegrable.add`, `PaperLib.Ultrafilter.isSIntegrable_of_le_integrable`, `PaperLib.Ultrafilter.isSIntegrable_const_of_integrable`, `PaperLib.Ultrafilter.isSIntegrable_of_abs_le_const`, `PaperLib.Ultrafilter.not_isSIntegrable_const_of_measure_univ_eq_top`: closure properties, domination and uniform-boundedness criteria, and infinite-measure obstructions.

**Literature-linked results**

- *theorem, close match* — Internal lower Lebesgue and Bochner set-expectations, general-measure S-integrability of internal families of functions, and internal conditional expectations. (4 declarations; Anderson 1976; Cutland 1983; Albeverio, Fenstad, Høegh-Krohn & Lindstrøm 1986; Cutland 2000)
- *theorem, exact match* — Characterization of nearstandard (limited/finite) hyperreals via standard bounds, order monotonicity and multiplicativity of st on *R, and epsilon-proximity/squeeze characterizations of infinitesimal closeness. (7 declarations; Goldblatt 1998; Stroyan & Luxemburg 1976; Robinson 1961)
- *theorem, close match* — Truncation-and-tail inequality, finite-measure upper-tail equivalence, stagewise Bochner integrability, uniform standard bounds, nearstandardness of internal set-expectations, S-integrability closure/domination/obstruction criteria, and defining property of internal conditional expectations. (19 declarations; Anderson 1976; Cutland 1983; Albeverio, Fenstad, Høegh-Krohn & Lindstrøm 1986)

**Sources**: [Albeverio, Fenstad, Høegh-Krohn & Lindstrøm 1986](https://openalex.org/W1843935787), *Nonstandard Methods in Stochastic Analysis and Mathematical Physics*; [Cutland 2000](https://doi.org/10.1007/b76881), *Loeb Measures in Practice: Recent Advances*; [Nonstandard Analysis for the Working Mat 2000](https://doi.org/10.1007/978-94-011-4168-0), *Nonstandard Analysis for the Working Mathematician*; [Goldblatt 1998](https://doi.org/10.1007/978-1-4612-0615-6), *Lectures on the Hyperreals*; [Anderson 1976](https://doi.org/10.1007/bf02756559), *A non-standard representation for Brownian Motion and Itô integration*; [Cutland 1983](https://doi.org/10.1112/blms/15.6.529), *Nonstandard Measure Theory and its Applications*; [Stroyan & Luxemburg 1976](https://doi.org/10.1016/s0079-8169(08)x6039-8), *Introduction to The Theory of Infinitesimals*; [Robinson 1961](https://doi.org/10.1016/s1385-7258(61)50044-3), *Non-standard Analysis*


### Nonstandard Star Sets, Tuple Extensions, and Saturated Ultrapowers

`PaperLib.ModelTheory.Saturation.SaturatedUltrapower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/SaturatedUltrapower.lean) · 84 public theorems · 12 definitions · 934 lines

This module formalizes the ultrapower carrier `FirstOrder.Language.Ultrapower` and its canonical filter-germ identification `FirstOrder.Language.Ultrapower.germEquiv`, nonstandard internal subset and tuple extensions $\star A \subseteq \star G$ and $\star A \subseteq (\star G)^n$ on `Filter.Germ`, the canonical coordinatewise equivalence `Filter.Germ.piEquiv` between $n$-tuples of germs and germs of $n$-tuples, the Boolean algebra and image/preimage calculus of internal sets, the finite intersection property (`Ultrafilter.HasFiniteIntersectionProperty`) and its equivalence with properness of `Filter.generate`, saturated ultrapowers (`Ultrafilter.IsSaturatedUltrapower`), the canonical directed ultrafilter (`Ultrafilter.directedUltrafilter`) and saturated index construction (`Ultrafilter.SaturatedIndex`, `Ultrafilter.saturatedUltrafilter`) realizing a saturated ultrapower for every type $G$, and the characterization of finite vs. infinite internal subset extensions in saturated ultrapowers.

**Main declarations**

- `FirstOrder.Language.Ultrapower`, `FirstOrder.Language.Ultrapower.germEquiv`: the ultrapower carrier $N^{\mathcal{U}}$ and its canonical equivalence with `Filter.Germ (U : Filter I) N`.
- `Filter.Germ.piEquiv`, `Ultrafilter.starSet`, `Ultrafilter.starTupleSet`, `Ultrafilter.starSetOrderEmbedding`, `Ultrafilter.starSetBoundedLatticeHom`: the tuple-germ equivalence and internal unary and $n$-tuple subset extensions $\star A \subseteq \star G$ and $\star A \subseteq (\star G)^n$.
- `Ultrafilter.HasFiniteIntersectionProperty`, `Ultrafilter.hasFiniteIntersectionProperty_iff_generate_neBot`, `Ultrafilter.HasFiniteIntersectionProperty.exists_ultrafilter`, `Ultrafilter.IsSaturatedUltrapower`, `Ultrafilter.directedUltrafilter`, `Ultrafilter.SaturatedIndex`, `Ultrafilter.saturatedUltrafilter`, `Ultrafilter.isSaturatedUltrapower_saturatedUltrafilter`: the finite intersection property, its filter-generation bridge, saturated ultrapowers, and the canonical directed and saturated ultrafilter constructions.
- `Ultrafilter.starSet_eq_image_of_finite`, `Ultrafilter.starTupleSet_eq_image_of_finite`, `Ultrafilter.IsSaturatedUltrapower.image_ssubset_starSet_of_infinite`, `Ultrafilter.IsSaturatedUltrapower.image_ssubset_starTupleSet_of_infinite`: finite vs. infinite internal subset extensions in saturated ultrapowers.

**Literature-linked results**

- *theorem, exact match* — Ultrapower carrier, internal unary and n-tuple star-set extensions, finite intersection property, enlargement saturation predicate, and canonical directed/saturated ultrafilter. (7 declarations; Goldblatt 1998; Stroyan & Luxemburg 1976; Chang & Keisler 1966)
- *theorem, exact match* — Ultrafilter extension of FIP families, existence of nonstandard enlargements (saturated ultrapowers) for every set, and strict enlargement *A properly containing A for infinite sets. (8 declarations; Goldblatt 1998; Stroyan & Luxemburg 1976; Robinson 1961)

**Sources**: [Goldblatt 1998](https://doi.org/10.1007/978-1-4612-0615-6), *Lectures on the Hyperreals*; [Stroyan & Luxemburg 1976](https://doi.org/10.1016/s0079-8169(08)x6039-8), *Introduction to The Theory of Infinitesimals*; [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Bell & Slomson 1969](https://openalex.org/W1809048060), *Models and Ultraproducts : An Introduction*; [Robinson 1961](https://doi.org/10.1016/s1385-7258(61)50044-3), *Non-standard Analysis*


### Special Structures, Cardinality-Bounded Saturated Extensions, and First-Order Reducts

`PaperLib.ModelTheory.Saturation.SpecialModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/SpecialModel.lean) · 53 public theorems · 19 definitions · 1,262 lines

This module develops special first-order structures and first-order reducts in ZFC without GCH: cardinality-bounded $\lambda^+$-saturated elementary extensions (`FirstOrder.Language.exists_elementaryEmbedding_isLambdaSaturated_card_le`), special structures (`FirstOrder.Language.IsSpecial`) and unconditional existence of special elementary extensions (`FirstOrder.Language.exists_elementaryEmbedding_isSpecial_of_card_le`, `FirstOrder.Language.exists_elementaryEmbedding_isSpecial_of_card_lt`, `FirstOrder.Language.exists_elementaryEmbedding_isSpecial`), first-order reducts (`FirstOrder.Language.FirstOrderReduct`) with term-eliminating formula translation and preservation of speciality (`FirstOrder.Language.IsSpecial.reduct`), finite constant expansions (`FirstOrder.Language.IsSpecial.withConstants`), and concrete positive/negative witnesses.

**Main declarations**

- `FirstOrder.Language.IsLambdaSaturated.le_mk`, `FirstOrder.Language.exists_elementaryEmbedding_isLambdaSaturated_card_le`: cardinality lower bound and cardinality-bounded $\lambda^+$-saturated elementary extensions.
- `FirstOrder.Language.IsSpecial`, `FirstOrder.Language.IsSaturated.isSpecial`, `FirstOrder.Language.Equiv.isSpecial_iff`, `FirstOrder.Language.IsSpecial.equiv`, `FirstOrder.Language.exists_elementaryEmbedding_isSpecial_of_card_le`, `FirstOrder.Language.exists_elementaryEmbedding_isSpecial_of_card_lt`, `FirstOrder.Language.exists_elementaryEmbedding_isSpecial`: special structures and existence.
- `FirstOrder.Language.FirstOrderReduct`, `FirstOrder.Language.FirstOrderReduct.IsFunctional`, `FirstOrder.Language.FirstOrderReduct.toStructure`, `FirstOrder.Language.FirstOrderReduct.translateBoundedFormula`, `FirstOrder.Language.FirstOrderReduct.realize_translateBoundedFormula`, `FirstOrder.Language.FirstOrderReduct.elementarySubstructure`, `FirstOrder.Language.IsLambdaSaturated.reduct`, `FirstOrder.Language.IsSpecial.reduct`: first-order reducts, formula translation, and preservation of saturation and speciality.
- `FirstOrder.Language.IsLambdaSaturated.withConstants_of_isExpansionOn`, `FirstOrder.Language.IsSpecial.withConstants_of_isExpansionOn`, `FirstOrder.Language.IsSpecial.withConstants`: finite constant expansions of special structures.
- `FirstOrder.Language.not_isSpecial_constantsOn_of_infinite`, `FirstOrder.Language.orderDualReduct`, `FirstOrder.Language.exists_special_order_and_dual_reduct`: concrete witnesses.

**Literature-linked results**

- *theorem, exact match* — Morley-Vaught definition of a special first-order structure as a union of an elementary chain of lambda^+-saturated structures over cardinals lambda &lt; #M. (1 declaration; Morley & Vaught 1962; Chang & Keisler 1966; Hodges 1993)
- *theorem, exact match* — First-order definable reducts (interpreting relation and function symbols by formulas without parameters) and syntactic formula translation. (4 declarations; Hodges 1993; Chang & Keisler 1966)
- *theorem, exact match* — Cardinality-bounded lambda^+-saturated extensions, speciality of infinite saturated models, unconditional ZFC existence of special elementary extensions, and closure of speciality under first-order reducts and finite constant expansions. (8 declarations; Morley & Vaught 1962; Chang & Keisler 1966; Hodges 1993)

**Sources**: [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Morley & Vaught 1962](https://doi.org/10.7146/math.scand.a-10648), *Homogeneous Universal Models.*


### Back-and-Forth Morphisms Between Equinumerous Special Structures

`PaperLib.ModelTheory.Saturation.SpecialMorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/SpecialMorphism.lean) · 3 public theorems · 4 definitions · 1,108 lines

This module establishes the back-and-forth morphism theorems for equinumerous special first-order structures in both regular and singular cardinalities, unified across all three first-order fragments (arbitrary, positive, and positive existential):

1. `FirstOrder.Language.IsSpecial.nonempty_equiv_of_sentence_imp`: equinumerous special `L`-structures satisfying the same first-order sentences are `L`-isomorphic.
2. `FirstOrder.Language.IsSpecial.exists_surjective_hom_of_isPositive_sentence_imp`: equinumerous special `L`-structures where every positive sentence true in `A` holds in `B` admit a surjective `L`-homomorphism `A →[L] B`.
3. `FirstOrder.Language.IsSpecial.nonempty_hom_of_isPositiveExistential_sentence_imp`: equinumerous special `L`-structures where every positive existential sentence true in `A` holds in `B` admit an `L`-homomorphism `A →[L] B`.

**Main declarations**

- `FirstOrder.Language.IsSpecial.nonempty_equiv_of_sentence_imp`
- `FirstOrder.Language.IsSpecial.exists_surjective_hom_of_isPositive_sentence_imp`
- `FirstOrder.Language.IsSpecial.nonempty_hom_of_isPositiveExistential_sentence_imp`

**Literature-linked results**

- *theorem, exact match* — Morley-Vaught uniqueness theorem: two elementarily equivalent special structures of the same cardinality are isomorphic. (1 declaration; Morley & Vaught 1962; Chang & Keisler 1966; Hodges 1993)
- *theorem, exact match* — Back-and-forth existence of surjective homomorphisms (from positive-sentence inclusion) and homomorphisms (from positive-existential-sentence inclusion) between equinumerous special structures. (2 declarations; Lyndon 1959; Keisler 1960; Chang & Keisler 1966; Hodges 1993)

**Sources**: [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Morley & Vaught 1962](https://doi.org/10.7146/math.scand.a-10648), *Homogeneous Universal Models.*; [Lyndon 1959](https://doi.org/10.2140/pjm.1959.9.143), *Properties preserved under homomorphism*; [Keisler 1960](https://doi.org/10.2307/2964333), *Theory of models with generalized atomic formulas*


### Primitive Positive Normal Form and Preservation-Definability in First-Order Reducts

`PaperLib.ModelTheory.Saturation.SpecialPreservation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/SpecialPreservation.lean) · 17 public theorems · 8 definitions · 1,258 lines

This module establishes the primitive positive disjunctive normal form for positive existential formulas and the preservation-definability theorem in first-order reducts via equinumerous special back-and-forth morphisms (`PaperLib.ModelTheory.Saturation.SpecialMorphism`), proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Tuple-set preservation (`Set.PreservedBy`)**: predicate and basic closure API (`Set.preservedBy_def`, `Set.preservedBy_iff`, `Set.preservedBy_id`, `Set.PreservedBy.comp`).
2. **Primitive positive disjunctive normal form**: closure of `BoundedFormula.IsPrimitivePositive` under language homomorphisms, iterated existential closure, and finite/list conjunctions, together with semantic equivalence of every positive existential formula to a finite disjunction of primitive positive formulas (`IsPositiveExistential.exists_list_isPrimitivePositive`, `IsPositiveExistential.exists_finset_isPrimitivePositive`, `IsPositiveExistential.exists_finset_isPrimitivePositive_iff`).
3. **Parameterless finite-type realization and preservation-definability in first-order reducts**: realization of finitely satisfiable parameterless $k$-types in special structures (`IsSpecial.realize_fin_type`), direct preservation-definability on special structures (`IsSpecial.preservation_definability_reduct`), and the full preservation-definability theorem for arbitrary nonempty structures (`exists_elementaryEmbedding_isSpecial_preservation_definability`) covering positive existential / endomorphism, positive / surjective endomorphism, and first-order / automorphism definability across both finite and infinite carriers.

**Main definitions**

- `Set.PreservedBy`: predicate asserting that a `k`-ary relation `K : Set (Fin k → M)` is closed under post-composition with `h : M → M`.

**Main results**

- `Set.preservedBy_def`, `Set.preservedBy_iff`, `Set.preservedBy_id`, `Set.PreservedBy.comp`: basic characterization and composition closure of tuple-set preservation.
- `FirstOrder.Language.BoundedFormula.IsPrimitivePositive.onBoundedFormula`, `FirstOrder.Language.BoundedFormula.IsPrimitivePositive.exs`, `FirstOrder.Language.BoundedFormula.IsPrimitivePositive.iInf`, `FirstOrder.Language.BoundedFormula.IsPrimitivePositive.listInf`, `FirstOrder.Language.BoundedFormula.IsPositiveExistential.listSup`: syntactic closure properties of primitive positive and positive existential bounded formulas.
- `FirstOrder.Language.BoundedFormula.IsPositiveExistential.exists_list_isPrimitivePositive`, `FirstOrder.Language.BoundedFormula.IsPositiveExistential.exists_finset_isPrimitivePositive`, `FirstOrder.Language.BoundedFormula.IsPositiveExistential.exists_finset_isPrimitivePositive_iff`: primitive positive disjunctive normal form across all (possibly empty) `L`-structures.
- `FirstOrder.Language.IsSpecial.realize_fin_type`: realization of finitely satisfiable parameterless `k`-types in special structures.
- `FirstOrder.Language.IsSpecial.preservation_definability_reduct`, `FirstOrder.Language.exists_elementaryEmbedding_isSpecial_preservation_definability`: preservation-definability in functional first-order reducts for endomorphisms, surjective endomorphisms, and automorphisms.
- `FirstOrder.Language.preservedBy_not_diag_bool`, `FirstOrder.Language.not_preservedBy_not_singleton_true_bool`: positive and negative non-degeneracy witnesses on `Bool`.

**Literature-linked results**

- *theorem, exact match* — Preservation of a k-ary relation (tuple set) under a map f : M -> N. (1 declaration; Hodges 1993; Chang & Keisler 1966)
- *theorem, exact match* — Every positive existential first-order formula is semantically equivalent to a finite disjunction of primitive positive formulas. (3 declarations; Hodges 1993; Chang & Keisler 1966)
- *theorem, exact match* — Preservation-definability theorems via special models characterizing positive existential, positive, and first-order definability in reducts via preservation under endomorphisms, surjective endomorphisms, and automorphisms. (3 declarations; Lyndon 1959; Keisler 1960; Chang & Keisler 1966; Hodges 1993)

**Sources**: [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Lyndon 1959](https://doi.org/10.2140/pjm.1959.9.143), *Properties preserved under homomorphism*; [Keisler 1960](https://doi.org/10.2307/2964333), *Theory of models with generalized atomic formulas*


### Tensor Pairs, Puritz's Theorem, Puritz Skies, and Ultrafilter Relation Extensions

`PaperLib.ModelTheory.Saturation.TensorSky` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/TensorSky.lean) · 26 public theorems · 2 definitions · 626 lines

This module develops the theory of nonstandard tensor pairs (`Ultrafilter.IsTensorPair`) and Puritz's strict sky relation (`Ultrafilter.SkyLt`) over `FirstOrder.Language.fullOn α`, together with nonstandard monad characterizations of ultrafilter extensions of binary relations. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- **Tensor pairs and Puritz's theorem**: tensor pairs `(x, y) ∈ genMonad₂ e ((genOf e x).fubiniProd (genOf e y))`, standard-coordinate tensor pairs, pushforward invariance under unary star maps, and Puritz's characterization `Ultrafilter.isTensorPair_iff_forall_mem_range_or_lt` over linear orders with locally finite lower intervals (`LocallyFiniteOrderBot`).
- **Puritz skies**: strict sky inequality `Ultrafilter.SkyLt`, equivalence with filter-level `Filter.PuritzSkyLt`, tensor-to-sky implication, order monotonicity, multiplicative irreducibility (`Ultrafilter.skyLt_mul_iff`), and an explicit counterexample `2^α * 3^β ≪ 2^β * 3^γ` in `MonsterExt ℕ+` separating `SkyLt` from `IsTensorPair`.
- **Ultrafilter relation extensions**: nonstandard existential, left-universal, right-universal, and strict self-relation characterizations via monads in `κ`-saturated extensions (`1 < κ`).

**Main definitions**

- `Ultrafilter.IsTensorPair`: predicate asserting that `(x, y)` generates the Fubini tensor product `(genOf e x).fubiniProd (genOf e y)`.
- `Ultrafilter.SkyLt`: Puritz's strict sky relation `x ≪ y`, meaning `*f x < y` for every standard map `f : α → α`.

**Main results**

- `Ultrafilter.isTensorPair_const_left`, `Ultrafilter.isTensorPair_const_right`, `Ultrafilter.IsTensorPair.genOf₂`, `Ultrafilter.IsTensorPair.starFun₁`, `Ultrafilter.isTensorPair_iff_forall_mem_range_or_lt`: tensor-pair calculus and Puritz's theorem.
- `Ultrafilter.skyLt_iff_puritzSkyLt`, `Ultrafilter.IsTensorPair.skyLt`, `Ultrafilter.SkyLt.mono`, `Ultrafilter.skyLt_mul_iff`, `Ultrafilter.skyLt_mul_pnat_iff`, `Ultrafilter.exists_skyLt_not_isTensorPair`: Puritz sky relation, multiplicative irreducibility, monotonicity, and separation from tensor pairs in `MonsterExt ℕ+`.
- `Ultrafilter.forall_mem_rel_iff_forall_left_exists_genMonad`, `Ultrafilter.forall_mem_rel_iff_forall_right_exists_genMonad`, `Ultrafilter.forall_mem_rel_iff_exists_genMonad_starRel`, `Ultrafilter.forall_mem_strict_rel_iff_exists_genMonad_ne`: nonstandard characterizations of ultrafilter relation extensions.

**Literature-linked results**

- *theorem, exact match* — Nonstandard tensor pairs (realizing the Fubini/tensor product of ultrafilters) and Puritz's strict sky inequality. (2 declarations; Puritz 1971; Puritz 1972; Di Nasso, Goldbring & Lupini 2019)
- *theorem, exact match* — Puritz's characterization of tensor pairs on locally finite linear orders with bottom, equivalence with the Puritz sky relation on ultrafilters, multiplicative irreducibility, and witness separating SkyLt from IsTensorPair. (5 declarations; Puritz 1971; Puritz 1972; Di Nasso, Goldbring & Lupini 2019)
- *theorem, close match* — Nonstandard monad characterizations of ultrafilter extensions of binary relations and strict self-relations. (4 declarations; Di Nasso, Goldbring & Lupini 2019; Di Nasso 2015)

**Sources**: [Di Nasso, Goldbring & Lupini 2019](https://doi.org/10.1007/978-3-030-17956-4), *Nonstandard Methods in Ramsey Theory and Combinatorial Number Theory*; [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Goldblatt 1998](https://doi.org/10.1007/978-1-4612-0615-6), *Lectures on the Hyperreals*; [Puritz 1971](https://doi.org/10.1112/plms/s3-22.4.705), *Ultrafilters and Standard Functions in Non-Standard Arithmetic*; [Puritz 1972](https://doi.org/10.1016/s0049-237x(08)71561-1), *Skies, Constellations and Monads*; [Di Nasso 2015](https://doi.org/10.1007/978-94-017-7327-0_11), *Hypernatural Numbers as Ultrafilters*


### Topological Monads, Standard Part Homomorphisms, and Robinson Criteria

`PaperLib.ModelTheory.Saturation.TopologicalMonad` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/TopologicalMonad.lean) · 82 public theorems · 8 definitions · 883 lines

Flags: 1 formalization caveat

This module develops topological monads $\mu(g)$, nearstandard elements $\mathrm{NS}(G)$, infinitesimal proximity $x \approx y$, standard part group homomorphisms, and Abraham Robinson's nonstandard characterizations of topology and continuity on ultrapowers ^{*}G = G^I / \mathcal{U}$.

**Main declarations**

- `Ultrafilter.monadSet`, `Ultrafilter.nearstandard`, `Ultrafilter.InfinitesimallyClose`, `Ultrafilter.st`: topological monad $\mu(g)$, nearstandard set $\mathrm{NS}(G)$, infinitesimal proximity $x \approx y$, and standard part map $\mathrm{st} : {}^{*}G \to G$.
- `Ultrafilter.disjoint_monadSet`, `Ultrafilter.existsUnique_mem_monadSet`, `Ultrafilter.IsSaturatedUltrapower.t2Space_iff_disjoint_monadSet`, `Ultrafilter.const_mem_monadSet_pure_iff_specializes`, `Ultrafilter.monadSet_pure_eq_singleton`, `Ultrafilter.not_disjoint_monadSet_pure_top`, `Ultrafilter.IsSaturatedUltrapower.exists_mem_monadSet_ne_const`, `Ultrafilter.exists_ne_infinitesimallyClose_baire`: Hausdorff separation, principal vs. saturated monads, and non-trivial infinitesimal witnesses.
- `Ultrafilter.nearstandardMulSubgroup`, `Ultrafilter.nearstandardSubgroup`, `Ultrafilter.oneMonadSubgroup`, `Ultrafilter.zeroMonadSubgroup`, `Ultrafilter.stMonoidHom`, `Ultrafilter.stAddMonoidHom`, `Ultrafilter.ker_stMonoidHom`, `Ultrafilter.ker_stAddMonoidHom`, `Ultrafilter.quotientKerStMulEquiv`, `Ultrafilter.quotientKerStEquiv`: nearstandard and infinitesimal subgroups, standard part homomorphism, and $\mathrm{NS}(G) / \mu(1) \simeq G$.
- `Ultrafilter.IsSaturatedUltrapower.isOpen_tfae`, `Ultrafilter.IsSaturatedUltrapower.mem_closure_iff_starSet_inter_monadSet_nonempty`, `Ultrafilter.IsSaturatedUltrapower.isClosed_tfae`, `Ultrafilter.IsSaturatedUltrapower.isCompact_tfae`, `Ultrafilter.IsSaturatedUltrapower.exists_notMem_nearstandard_of_noncompactSpace`, `Ultrafilter.IsSaturatedUltrapower.continuousAt_iff`: Robinson's nonstandard criteria.

**Literature-linked results**

- *theorem, exact match* — Topological monad mu(g), nearstandard set NS(G), infinitesimal proximity, standard part map st : *G -> G, nearstandard/infinitesimal subgroups, and canonical isomorphism NS(G)/mu(1) ~= G. (8 declarations; Robinson 1961; Stroyan & Luxemburg 1976; Goldblatt 1998)
- *theorem, exact match* — Robinson's nonstandard criteria for Hausdorff spaces, open sets, closure, closed sets, compactness, and continuity at a point in saturated ultrapowers. (7 declarations; Robinson 1961; Stroyan & Luxemburg 1976; Goldblatt 1998)

**Sources**: [Goldblatt 1998](https://doi.org/10.1007/978-1-4612-0615-6), *Lectures on the Hyperreals*; [Stroyan & Luxemburg 1976](https://doi.org/10.1016/s0079-8169(08)x6039-8), *Introduction to The Theory of Infinitesimals*; [Nonstandard Analysis for the Working Mat 2000](https://doi.org/10.1007/978-94-011-4168-0), *Nonstandard Analysis for the Working Mathematician*; [Robinson 1961](https://doi.org/10.1016/s1385-7258(61)50044-3), *Non-standard Analysis*


### Tuple Elementary Equivalence and Quantifier-Free Equivalence

`PaperLib.ModelTheory.Saturation.TupleEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/TupleEquivalence.lean) · 31 public theorems · 4 definitions · 403 lines

This module formalizes elementary equivalence and quantifier-free equivalence between indexed tuples in possibly distinct first-order structures over a language `L`, together with free-variable mapping on bounded formulas and surjectivity of elementary embeddings out of finite structures:

- Tuple elementary equivalence (`FirstOrder.Language.ElementarilyEquivalentOnTuples`) and quantifier-free tuple equivalence (`FirstOrder.Language.QFEquivalentOnTuples`).
- Bridges to structure-level elementary equivalence over empty index types (`FirstOrder.Language.elementarilyEquivalentOnTuples_of_isEmpty_iff`) and equality of complete types over the empty theory (`FirstOrder.Language.elementarilyEquivalentOnTuples_iff_typeOf_eq`).
- Free-variable mapping `FirstOrder.Language.BoundedFormula.mapFreeVar`, finite coordinate-equality disjunctions `FirstOrder.Language.existsEqFin`, and surjectivity of elementary embeddings out of finite structures (`FirstOrder.Language.ElementaryEmbedding.surjective_of_finite`).

**Main declarations**

- `FirstOrder.Language.ElementarilyEquivalentOnTuples`, `FirstOrder.Language.QFEquivalentOnTuples`: elementary equivalence $(\mathbf{M}, a) \equiv (\mathbf{N}, b)$ and quantifier-free equivalence $(\mathbf{M}, a) \equiv_0 (\mathbf{N}, b)$ of $I$-indexed tuples.
- `FirstOrder.Language.elementarilyEquivalentOnTuples_of_isEmpty_iff`, `FirstOrder.Language.elementarilyEquivalentOnTuples_iff_typeOf_eq`: bridges between `FirstOrder.Language.ElementarilyEquivalentOnTuples`, structure-level elementary equivalence `FirstOrder.Language.ElementarilyEquivalent`, and `FirstOrder.Language.Theory.typeOf`.
- `FirstOrder.Language.BoundedFormula.mapFreeVar`, `FirstOrder.Language.Formula.mapFreeVar_eq_relabel`: arity-preserving free-variable mapping on bounded formulas and its agreement with `FirstOrder.Language.Formula.relabel`.
- `FirstOrder.Language.existsEqFin`, `FirstOrder.Language.ElementaryEmbedding.surjective_of_finite`: bounded-formula disjunction $\bigvee_{i < k} (x_0 = v_i)$ and surjectivity of elementary embeddings from finite structures.

**Literature-linked results**

- *theorem, exact match* — Elementary equivalence (M, a) == (N, b) and quantifier-free equivalence (M, a) ==_0 (N, b) of I-indexed tuples. (2 declarations; Hodges 1993; Chang & Keisler 1966; Tent & Ziegler 2012)
- *theorem, exact match* — Preservation under elementary embeddings, reduction to structure elementary equivalence on empty index types, equivalence with equality of complete types, and surjectivity of elementary embeddings from finite structures. (4 declarations; Hodges 1993; Chang & Keisler 1966)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Nonstandard Generators, Monads, and Pair Generators of Ultrafilters

`PaperLib.ModelTheory.Saturation.UltrafilterMonad` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/UltrafilterMonad.lean) · 66 public theorems · 9 definitions · 779 lines

This module develops the model-theoretic nonstandard-generator correspondence over `FirstOrder.Language.fullOn α` along any elementary embedding `e : α ↪ₑ[fullOn α] M`:

- Unary generators `Ultrafilter.genOf e x`, monads `Ultrafilter.genMonad e p`, generator equivalence `Ultrafilter.GenEquiv e x y`, and exact images `Ultrafilter.exactImage e x`.
- Tuple and pair generators `Ultrafilter.genOfTuple e x`, `Ultrafilter.genOf₂ e x y`, pair monads `Ultrafilter.genMonad₂ e r`, and pair equivalence `Ultrafilter.GenEquiv₂ e z₁ z₂`.
- Saturation existence of realizations in unary and pair monads (`Ultrafilter.exists_mem_genMonad`, `Ultrafilter.exists_mem_genMonad₂`).
- Functional-image invariance, fiber realization, Katětov rigidity (`starFun₁_eq_of_genEquiv` without saturation), and product-filter extension lemmas for pair monads.

**Main declarations**

- `Ultrafilter.genOf`, `Ultrafilter.genMonad`, `Ultrafilter.GenEquiv`, `Ultrafilter.exactImage`: unary ultrafilter generator, monad, generator equivalence, and exact image of an element `x : M`.
- `Ultrafilter.genOfTuple`, `Ultrafilter.genOf₂`, `Ultrafilter.genMonad₂`, `Ultrafilter.GenEquiv₂`: tuple and pair generators, pair monads, and pair generator equivalence.
- `Ultrafilter.exists_mem_genMonad`, `Ultrafilter.exists_mem_genMonad₂`: saturation existence of generators in unary and pair monads.
- `Ultrafilter.GenEquiv.starFun₁`, `Ultrafilter.GenEquiv.starFunVec`, `Ultrafilter.exists_genEquiv_starFun₁_eq`, `Ultrafilter.starFun₁_eq_of_genEquiv`, `Ultrafilter.genEquiv_starFun₁_iff_exists`: functional behavior of nonstandard generators.
- `Ultrafilter.genEquiv_fst_of_mem_genMonad₂_le_prod`, `Ultrafilter.genEquiv_snd_of_mem_genMonad₂_le_prod`, `Ultrafilter.exists_genEquiv_mem_genMonad₂_left`, `Ultrafilter.exists_genEquiv_mem_genMonad₂_right`, `Ultrafilter.exists_genEquiv_mem_genMonad₂_left_right`: projection and lifting lemmas for ultrafilters extending product filters.

**Literature-linked results**

- *theorem, exact match* — Ultrafilter generated by a nonstandard element, its monad, generator equivalence, exact image, and tuple/pair generalizations. (8 declarations; Di Nasso, Goldbring & Lupini 2019; Di Nasso 2015; Puritz 1971)
- *theorem, exact match* — Pushforward of generated ultrafilters under star functions, Rudin-Keisler inequality, freeness of nonstandard generators, and realization of unary and pair monads under saturation. (7 declarations; Di Nasso, Goldbring & Lupini 2019; Di Nasso 2015; Puritz 1971)
- *theorem, exact match* — Katetov rigidity: if *f(x) and x generate the same ultrafilter, then *f(x) = x. (1 declaration; Katětov 1968; Di Nasso, Goldbring & Lupini 2019; Comfort & Negrepontis 1974)

**Sources**: [Di Nasso, Goldbring & Lupini 2019](https://doi.org/10.1007/978-3-030-17956-4), *Nonstandard Methods in Ramsey Theory and Combinatorial Number Theory*; [Goldblatt 1998](https://doi.org/10.1007/978-1-4612-0615-6), *Lectures on the Hyperreals*; [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Comfort & Negrepontis 1974](https://doi.org/10.1007/978-3-642-65780-1), *The Theory of Ultrafilters*; [Di Nasso 2015](https://doi.org/10.1007/978-94-017-7327-0_11), *Hypernatural Numbers as Ultrafilters*; [Puritz 1971](https://doi.org/10.1112/plms/s3-22.4.705), *Ultrafilters and Standard Functions in Non-Standard Arithmetic*; [Katětov 1968](https://openalex.org/W2727841835), *Products of filters*


### Generated Ultrafilters, $u$-Topology, Iterated Ultrapowers, and $u$-Idempotents

`PaperLib.ModelTheory.Saturation.UltrafilterTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/UltrafilterTopology.lean) · 96 public theorems · 13 definitions · 1,181 lines

This module develops the topological and ultrafilter-semigroup structure of nonstandard ultrapowers $\star S = S^I / \mathcal{U}$ (`Filter.Germ`) and iterated ultrapowers $\star\star S = (\star S)^I / \mathcal{U}$ under standard Lean axioms:

1. **Generated ultrafilters and $u$-equivalence (`Ultrafilter.generatedUltrafilter`, `Ultrafilter.UEquiv`, `Ultrafilter.uEquivSetoid`)**: Each germ $\alpha \in \star S$ determines an ultrafilter $\mathcal{U}_\alpha = \{A \subseteq S \mid \alpha \in \star A\}$ on $S$; principal ultrafilters correspond to standard elements, remainder ultrafilters in $\beta S^*$ correspond to nonstandard germs, and saturation implies surjectivity onto `Ultrafilter S`. Two germs are $u$-equivalent ($\alpha \sim \beta$) when they belong to the same internal star extensions $\star A$ ($A \subseteq S$).
2. **The $u$-topology and Stone--Čech quotient homeomorphism (`Ultrafilter.uTopology`, `Ultrafilter.uQuotientTopology`, `Ultrafilter.IsSaturatedUltrapower.uQuotientHomeomorph`)**: The topology generated by $\{\star A \mid A \subseteq S\}$ coincides with the pullback of the Stone--Čech topology along $\alpha \mapsto \mathcal{U}_\alpha$, has clopen basis $\{\star A \mid A \subseteq S\}$, makes lifted standard maps and standard left translations continuous, is compact when $\star S$ is saturated, and descends on the $u$-equivalence quotient $\star S / {\sim}$ to a homeomorphism with $\beta S$ (`Ultrafilter S`).
3. **Iterated ultrapowers, semigroup tensor identity, and $u$-idempotents (`Ultrafilter.starLift`, `Ultrafilter.starDiag`, `Ultrafilter.generatedUltrafilter₂`, `Ultrafilter.IsMulUIdempotent`, `Ultrafilter.IsAddUIdempotent`)**: The two canonical embeddings into $\mathrm{Germ}\,\mathcal{U}\,(\mathrm{Germ}\,\mathcal{V}\,S)$ satisfy the tensor identity $\mathcal{U}_{\alpha \cdot \star\beta} = \mathcal{U}_\alpha \cdot \mathcal{V}_\beta$, characterizing $u$-idempotents ($\alpha \sim \alpha \cdot \star\alpha$) as germs whose generated ultrafilters are Stone--Čech idempotents, with homomorphism and distributive-scaling preservation and nonstandard characterizations of $\mathrm{IP}$ and $\mathrm{IP}^*$ sets.
4. **Nontrivial positive and negative witnesses**: Nonstandardness of all additive $u$-idempotents in $\star\mathbb{N}_+$, classification of standard $u$-idempotents in $\mathbb{N}$ and $\mathbb{N}_+$, and explicit distinct $u$-equivalent germs in $\star\mathbb{N}$.

**Main declarations**

- **Generated ultrafilters & $u$-equivalence**: `Ultrafilter.generatedUltrafilter`, `Ultrafilter.mem_generatedUltrafilter_iff`, `Ultrafilter.generatedUltrafilter_eq_pure_iff`, `Ultrafilter.mem_remainderSet_generatedUltrafilter_iff`, `Ultrafilter.IsSaturatedUltrapower.generatedUltrafilter_surjective`, `Ultrafilter.UEquiv`, `Ultrafilter.uEquiv_iff_forall_starSet`, `Ultrafilter.uEquivSetoid`.
- **$u$-topology & quotient homeomorphism**: `Ultrafilter.uTopology`, `Ultrafilter.uTopology_eq_induced_generatedUltrafilter`, `Ultrafilter.isTopologicalBasis_uTopology`, `Ultrafilter.isOpen_uTopology_starSet`, `Ultrafilter.isClosed_uTopology_starSet`, `Ultrafilter.IsSaturatedUltrapower.compactSpace_uTopology`, `Ultrafilter.uQuotientTopology`, `Ultrafilter.uQuotientMap`, `Ultrafilter.uQuotientTopology_eq_induced`, `Ultrafilter.IsSaturatedUltrapower.uQuotientHomeomorph`.
- **Iterated ultrapowers, tensor identity & $u$-idempotents**: `Ultrafilter.starLift`, `Ultrafilter.starDiag`, `Ultrafilter.generatedUltrafilter₂`, `Ultrafilter.generatedUltrafilter₂_starLift_mul_starDiag`, `Ultrafilter.generatedUltrafilter₂_starLift_add_starDiag`, `Ultrafilter.uTopology₂`, `Ultrafilter.UEquiv₂`, `Ultrafilter.IsMulUIdempotent`, `Ultrafilter.IsAddUIdempotent`, `Ultrafilter.isMulUIdempotent_iff_mul_self`, `Ultrafilter.isAddUIdempotent_iff_add_self`, `Ultrafilter.IsMulUIdempotent.const_mul_starLift_mul_starDiag_mem_starSet_iff`, `Ultrafilter.IsAddUIdempotent.const_add_starLift_add_starDiag_mem_starSet_iff`, `Ultrafilter.IsMulUIdempotent.map_mulHom`, `Ultrafilter.IsAddUIdempotent.map_addHom`, `Ultrafilter.IsAddUIdempotent.const_mul`, `Ultrafilter.IsAddUIdempotent.mul_const`, `Ultrafilter.IsSaturatedUltrapower.exists_isMulUIdempotent_forall_drop_fp`, `Ultrafilter.IsSaturatedUltrapower.exists_isAddUIdempotent_forall_drop_fs`, `Ultrafilter.IsSaturatedUltrapower.isMulIPSet_iff_exists_isMulUIdempotent`, `Ultrafilter.IsSaturatedUltrapower.isIPSet_iff_exists_isAddUIdempotent`, `Ultrafilter.IsSaturatedUltrapower.isMulIPStar_iff_forall_isMulUIdempotent`, `Ultrafilter.IsSaturatedUltrapower.isIPStar_iff_forall_isAddUIdempotent`.
- **Nontrivial witnesses**: `Ultrafilter.IsAddUIdempotent.notMem_range_const_pnat`, `Ultrafilter.not_isAddUIdempotent_const_pnat`, `Ultrafilter.isAddUIdempotent_zero_nat`, `Ultrafilter.isMulUIdempotent_const_pnat_iff`, `Ultrafilter.exists_nontrivial_isAddUIdempotent_pnat`, `Ultrafilter.exists_nontrivial_uEquiv_ne_and_not_uEquiv`.

**Literature-linked results**

- *theorem, exact match* — Generated ultrafilter map *S -> beta S, u-equivalence, u-topology generated by {*A | A &lt;= S}, and quotient homeomorphism *S/~ ~= beta S. (5 declarations; Di Nasso, Goldbring & Lupini 2019; Di Nasso 2015)
- *theorem, exact match* — Iterated ultrapower embeddings into **S, iterated generated ultrafilters, and u-idempotent nonstandard elements. (5 declarations; Di Nasso 2014; Di Nasso, Goldbring & Lupini 2019)
- *theorem, exact match* — Surjectivity onto beta S, clopen basis {*A}, compactness of the u-topology, and bijectivity of the quotient map in saturated ultrapowers. (4 declarations; Di Nasso, Goldbring & Lupini 2019; Di Nasso 2015; Hindman & Strauss 2011)
- *theorem, exact match* — Nonstandard realization of the Stone-Cech semigroup product via iterated ultrapowers and characterization of IP and IP* sets via u-idempotent elements. (5 declarations; Di Nasso 2014; Di Nasso, Goldbring & Lupini 2019; Hindman & Strauss 2011)

**Sources**: [Di Nasso, Goldbring & Lupini 2019](https://doi.org/10.1007/978-3-030-17956-4), *Nonstandard Methods in Ramsey Theory and Combinatorial Number Theory*; [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Goldblatt 1998](https://doi.org/10.1007/978-1-4612-0615-6), *Lectures on the Hyperreals*; [Di Nasso 2015](https://doi.org/10.1007/978-94-017-7327-0_11), *Hypernatural Numbers as Ultrafilters*; [Di Nasso 2014](https://doi.org/10.1090/s0002-9939-2014-12342-2), *Iterated hyper-extensions and an idempotent ultrafilter proof of Rado’s Theorem*


### Ultrapower Elementary Embeddings and Equivalence Bridges

`PaperLib.ModelTheory.Saturation.UltrapowerEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/UltrapowerEquivalence.lean) · 26 public theorems · 3 definitions · 327 lines

This module formalizes the canonical diagonal elementary embedding of a first-order structure into its ultrapower via Łoś's theorem, the functorial lifting of first-order isomorphisms to ultrapowers, the Łoś bridge between first-order definable sets and nonstandard internal extensions `Ultrafilter.starTupleSet`, and the resulting Keisler–Shelah / Łoś ultrapower elementary equivalence bridge showing that two structures are elementarily equivalent if and only if their ultrapowers along an ultrafilter are elementarily equivalent (and in particular whenever their ultrapowers are first-order isomorphic).

**Main declarations**

- `FirstOrder.Language.Ultrapower.const`, `FirstOrder.Language.Ultrapower.germEquiv_const`, `FirstOrder.Language.Ultrapower.const_injective`, `FirstOrder.Language.Ultrapower.nonempty_iff`: canonical diagonal map $M \to M^{\mathcal{U}}$, its compatibility with `FirstOrder.Language.Ultrapower.germEquiv`, injectivity, and nonemptiness characterization.
- `FirstOrder.Language.Ultrapower.term_realize_const`, `FirstOrder.Language.Ultrapower.boundedFormula_realize_const`, `FirstOrder.Language.Ultrapower.formula_realize_const`, `FirstOrder.Language.Ultrapower.boundedFormula_realize_iff_mem_starTupleSet`, `FirstOrder.Language.Ultrapower.exists_realize_of_isSaturatedUltrapower`: realization of terms, bounded formulas, and formulas in an ultrapower, and the Łoś bridge to `Ultrafilter.starTupleSet` and finite-satisfiability realization in saturated ultrapowers.
- `FirstOrder.Language.Ultrapower.elementaryEmbedding`, `FirstOrder.Language.Ultrapower.sentence_realize_iff`, `FirstOrder.Language.Ultrapower.theory_model_iff`, `FirstOrder.Language.Ultrapower.elementarilyEquivalent`: canonical elementary embedding $M \hookrightarrow_{\equiv} M^{\mathcal{U}}$, sentence and theory transfer, and elementary equivalence $M \equiv_L M^{\mathcal{U}}$.
- `FirstOrder.Language.Equiv.ultrapowerEquiv`, `FirstOrder.Language.Equiv.ultrapowerEquiv_refl`, `FirstOrder.Language.Equiv.ultrapowerEquiv_comp`, `FirstOrder.Language.Ultrapower.elementarilyEquivalent_of_elementarilyEquivalent`, `FirstOrder.Language.Ultrapower.elementarilyEquivalent_iff_elementarilyEquivalent`, `FirstOrder.Language.Ultrapower.elementarilyEquivalent_of_equiv`, `FirstOrder.Language.Ultrapower.elementarilyEquivalent_of_nonempty_equiv`: functorial isomorphism lifting and the ultrapower elementary equivalence bridge.

**Literature-linked results**

- *theorem, exact match* — Canonical diagonal map and elementary embedding M ->_e M^U, and functorial lifting of L-isomorphisms to ultrapowers. (3 declarations; Chang & Keisler 1966; Hodges 1993; Bell & Slomson 1969)
- *theorem, exact match* — Consequences of Los's theorem: M ==_L M^U, identification of definable sets in M^U with starTupleSet, and elementary equivalence between structures with elementarily equivalent or isomorphic ultrapowers. (9 declarations; Chang & Keisler 1966; Hodges 1993; Bell & Slomson 1969; Frayne, Morel & Scott 1962)

**Sources**: [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Bell & Slomson 1969](https://openalex.org/W1809048060), *Models and Ultraproducts : An Introduction*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Frayne, Morel & Scott 1962](https://doi.org/10.4064/fm-51-3-195-228), *Reduced direct products*


