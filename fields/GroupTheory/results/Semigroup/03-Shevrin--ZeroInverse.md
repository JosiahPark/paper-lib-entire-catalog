# Semigroup — Shevrin – ZeroInverse

Area `PaperLib.GroupTheory.Semigroup` of DeepMind's PaperLib: 185 modules, 11,033 public theorems, 2,773 definitions. This file is part 3 of 3 (43 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Shevrin` | 21 | Shevrin's Classification of Infinite Semigroups |
| `SierpinskiRank` | 33 | Sierpiński Rank of Semigroups |
| `SimonFactorization` | 26 | Simon's Factorization Forest Theorem |
| `SingularOrderTransformation` | 38 | Singular Order-Preserving Transformation Semigroups on Finite Chains |
| `SingularSquare` | 70 | Sandwich Sets, Regular Biordered Sets, and Singular Squares |
| `SingularSquarePresentation` | 43 | $\mathcal{D}$-Class Idempotents, Spanning Trees, and Singular-Square Group Presentations |
| `SmallFiniteBasis` | 16 | Finite Equational Bases for Small Finite Semigroups |
| `SpecialInverseUnits` | 48 | Unit Generation, Maximal Group Quotients, and $E$-Unitary Embeddings for Special Inverse Monoids |
| `SpecialMonoid` | 83 | Special Monoids, Minimal Invertible Pieces, Adjan's Closure, and Biprefix Codes |
| `Stability` | 76 | Green's Theorem on Maximal Subgroups, Stability, Unions of Groups, and Clifford Semigroups |
| `StableJCongruence` | 74 | Congruence Joins, Subsemigroup Lifts, and Congruences on Stable Regular $\mathcal{J}$-Classes |
| `StarLeftEhresmann` | 58 | $*$-Left Ehresmann Monoids and Right Adequacy from Unique $T$-Normal Forms |
| `StarredGreen` | 53 | Starred Green's Equivalences on Semigroups |
| `StrongCone` | 42 | Strong Cones and Normal Categories of Normal Bands |
| `StrongSemilattice` | 91 | Semilattice Decompositions and Strong Semilattices of Semigroups |
| `Subdirect` | 76 | Subdirect Products and Isomorphism-Class Countability of Semigroups |
| `SubdirectPower` | 49 | Subdirect Powers of Semigroups and Subdirect Power Type |
| `SubgroupPresentation` | 27 | Reidemeister–Schreier Rewriting for Maximal Subgroups of Presented Semigroups |
| `SurjectiveTransformation` | 54 | Surjective Transformation Monoids, Minimal Ideals, and Semigroup Kernels |
| `SymmetricPresentation` | 16 | Moore's Two-Generator Presentation and Generating Rank of the Symmetric Group |
| `TraceMonoid` | 86 | Trace Monoids, Rigid Words, Free Subsemigroup Pairs, and Trace Semigroups |
| `TransformationCycleCompression` | 24 | Cycle Compression and Label-1 Triviality in $G(T_{\mathrm{lex}})$ |
| `TransformationFreeIdempotent` | 47 | Spanning-Tree Presentation of Free Idempotent-Generated Transformation Semigroups |
| `TransformationGreen` | 32 | Green's Relations and Regularity for Transformation and Linear Endomorphism Monoids |
| `TransformationMaximalSubgroup` | 11 | Maximal Subgroup Isomorphism $G(T_{\mathrm{lex}}) \simeq^* S_r$ and Label Reductions |
| `TransformationSemigroup` | 29 | Transformation Semigroups, Covering Relations, and Iterated Wreath Products |
| `TranslationalHull` | 51 | Translational Hulls of Semigroups and Inverse Semigroups |
| `TwistedPartitionMonoid` | 36 | The Twisted Partition Monoid |
| `TwistedPartitionSurmorphism` | 6 | Idempotent-Generated Submonoid and Surmorphisms of $\mathcal{P}_n^\Phi$ |
| `UniformBlockPerm/Basic` | 100 | The Uniform Block Permutation Monoid $\mathcal{U}_X$ |
| `UniformBlockPerm/Representation` | 10 | Semisimplicity and Artin–Wedderburn Decomposition of $\mathbb{C}[\mathcal{U}_k]$ |
| `UniformBlockPerm/SimpleModule` | 40 | Partition Types, $\mathcal{J}$-Class Cardinalities, and $W_{\mathcal{U}_k}^{\vec{\lambda}}$ |
| `UnitRegular` | 43 | Unit-Regular Monoids, Transformation $\mathcal{J}$/$\mathcal{D}$, and Transversals |
| `Variant/Basic` | 67 | Local Subsemigroups, Sandwich Variants, and Mutual-Inverse Reciprocity |
| `Variant/RegularPart` | 109 | Regular Elements and Hat Relations in Variants of Full Transformation Semigroups |
| `Variant/SymmetricInverse` | 86 | Local Subsemigroups and Sandwich Variants of Symmetric Inverse Monoids |
| `Variant/Transformation` | 88 | Local Subsemigroups and Variants of Full Transformation Monoids |
| `Variety` | 117 | Varieties of Semigroups, Birkhoff Completeness, Kalicki–Scott Atoms, and Volkov Neutrality |
| `WeakIdealSystem` | 56 | Weak Ideal Systems on Commutative Monoids and Irreducible Decompositions |
| `WreathProduct` | 42 | Semigroup Actions, Wreath Products, Block Products, Divisibility, and Flip-Flop Monoids |
| `ZeroDivisor` | 63 | Zero-Divisor Graphs of Commutative Semigroups with Zero and Power-Set Semigroups |
| `ZeroDivisorCore` | 16 | Cycle Core and Degree-One Leaves in Semigroup Zero-Divisor Graphs |
| `ZeroInverse` | 49 | Zero-Simple Inverse Semigroups, Brandt–Rees Characterization, and $E^*$-Unitary Structure |

### Shevrin's Classification of Infinite Semigroups

`PaperLib.GroupTheory.Semigroup.Shevrin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/Shevrin.lean) · 21 public theorems · 11 definitions · 1,484 lines

Every infinite semigroup contains an infinite subsemigroup belonging to one of eight canonical classes:

1. the infinite monogenic semigroup `Multiplicative ℕ+`;
2. an infinite periodic group;
3. the countably infinite left-zero semigroup `LeftZeroSemigroup ℕ`;
4. the countably infinite right-zero semigroup `RightZeroSemigroup ℕ`;
5. the increasing natural-number meet-semilattice `InfSemigroup ℕ` ($(\mathbb{N}, \min)$);
6. the decreasing natural-number meet-semilattice `InfSemigroup ℕᵒᵈ` ($(\mathbb{N}, \max)$);
7. an infinite subsemigroup $U$ whose product set $U^2 = \{x y \mid x, y \in U\}$ is finite;
8. the countably infinite fan semilattice `FanSemilattice ℕ` ($e_i^2 = e_i$, $e_i e_j = 0$ for $i \ne j$).

**Main declarations**

- `Semigroup.FanSemilattice`, `AddSemigroup.AddFanSemilattice`: countably or arbitrarily indexed fan semilattices (zero-semilattices in which distinct leaves multiply/add to the absorbing hub).
- `Semigroup.shevrin_infinite_semigroup`: Shevrin's eight-fold classification theorem for arbitrary infinite semigroups.
- `AddSemigroup.IsPeriodic`, `AddSemigroup.AddLeftZeroSemigroup`, `AddSemigroup.AddRightZeroSemigroup`, `AddSemigroup.InfAddSemigroup`, `AddSemigroup.shevrin_infinite_addSemigroup`: additive counterparts and Shevrin's classification for infinite additive semigroups.

**Sources**: [Clifford & Preston 1961](https://doi.org/10.1090/surv/007.1), *The Algebraic Theory of Semigroups, Volume I*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*


### Sierpiński Rank of Semigroups

`PaperLib.GroupTheory.Semigroup.SierpinskiRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/SierpinskiRank.lean) · 33 public theorems · 5 definitions · 548 lines

Foundational theory of the Sierpiński rank of semigroups under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), following Péresse (2006, 2009) and East (2012):

1. **Bounded and finite Sierpiński rank** (`Semigroup.HasSierpinskiRankLE`, `Semigroup.HasFiniteSierpinskiRank`, `Semigroup.HasInfiniteSierpinskiRank`): a semigroup $S$ has Sierpiński rank at most $n$ if every countable subset $A \subseteq S$ is contained in the subsemigroup generated by a finite subset $G \subseteq S$ of cardinality at most $n$. We establish monotonicity in $n$, preservation under surjective semigroup homomorphisms and multiplicative equivalences (`MulEquiv.hasSierpinskiRankLE_iff`, `MulEquiv.hasFiniteSierpinskiRank_iff`, `MulEquiv.hasInfiniteSierpinskiRank_iff`), the trivial rank-$0$ property for empty semigroups (`Semigroup.hasSierpinskiRankLE_zero_of_isEmpty`), and the equivalence with finite generation on countable semigroups (`Semigroup.hasFiniteSierpinskiRank_iff_isMulFG_of_countable`).
2. **Sufficient criteria for infinite Sierpiński rank** (`Semigroup.hasInfiniteSierpinskiRank_of_countable_not_subset_closure`, `Semigroup.hasInfiniteSierpinskiRank_of_not_isMulFG_countable`): if a semigroup admits a countable subset contained in no finitely generated subsemigroup, or is countable and not finitely generated, then it has infinite Sierpiński rank.
3. **Monoid-minus-identity equivalence** (`Monoid.nonOneSubsemigroup`, `Semigroup.HasSierpinskiRankLE.compl_one`, `Semigroup.HasSierpinskiRankLE.of_compl_one`, `Semigroup.hasFiniteSierpinskiRank_iff_compl_one`, `Semigroup.hasInfiniteSierpinskiRank_iff_compl_one`): for any monoid $M$ and subsemigroup $U \le M$ with underlying set $\{x \in M \mid x \ne 1\}$ (for instance when $1$ is indecomposable), finite and infinite Sierpiński rank coincide on $M$ and $U$, with rank bounds shifting by at most $1$.
4. **Nontrivial positive and negative witnesses** (`Semigroup.hasInfiniteSierpinskiRank_freeMonoid_nat`, `Semigroup.hasInfiniteSierpinskiRank_freeSemigroup_nat`, `Semigroup.hasSierpinskiRankLE_multiplicative_int`, `Semigroup.not_hasInfiniteSierpinskiRank_multiplicative_int`): both `FreeMonoid ℕ` and `FreeSemigroup ℕ` have infinite Sierpiński rank, whereas `Multiplicative ℤ` has Sierpiński rank at most $2$ and hence finite Sierpiński rank.

**Main definitions**

- `Semigroup.HasSierpinskiRankLE`: bounded Sierpiński rank predicate on a semigroup `S`.
- `Semigroup.HasFiniteSierpinskiRank`: existence of a finite Sierpiński rank bound on `S`.
- `Semigroup.HasInfiniteSierpinskiRank`: failure of finite Sierpiński rank on `S`.
- `Monoid.nonOneSubsemigroup`: the subsemigroup `{x : M | x ≠ 1}` when `1` is indecomposable.

**Main results**

- `Semigroup.HasSierpinskiRankLE.mono`, `Semigroup.HasSierpinskiRankLE.of_closure_finset_eq_top`, `Semigroup.hasSierpinskiRankLE_zero_of_isEmpty`, `Semigroup.HasSierpinskiRankLE.of_surjective`: basic properties of bounded Sierpiński rank.
- `Semigroup.HasFiniteSierpinskiRank.of_surjective`, `Semigroup.HasFiniteSierpinskiRank.of_isMulFG`, `Semigroup.hasFiniteSierpinskiRank_iff_isMulFG_of_countable`: finite-rank pushforward and comparison with finite generation.
- `Semigroup.hasInfiniteSierpinskiRank_iff`, `Semigroup.hasInfiniteSierpinskiRank_of_countable_not_subset_closure`, `Semigroup.hasInfiniteSierpinskiRank_of_not_isMulFG_countable`: criteria for infinite rank.
- `MulEquiv.hasSierpinskiRankLE_iff`, `MulEquiv.hasFiniteSierpinskiRank_iff`, `MulEquiv.hasInfiniteSierpinskiRank_iff`: invariance under multiplicative equivalence.
- `Semigroup.HasSierpinskiRankLE.compl_one`, `Semigroup.HasSierpinskiRankLE.of_compl_one`, `Semigroup.hasFiniteSierpinskiRank_iff_compl_one`, `Semigroup.hasInfiniteSierpinskiRank_iff_compl_one`, `Semigroup.hasFiniteSierpinskiRank_iff_nonOneSubsemigroup`, `Semigroup.hasInfiniteSierpinskiRank_iff_nonOneSubsemigroup`, `Semigroup.hasSierpinskiRankLE_zero_nonOneSubsemigroup_of_subsingleton`: monoid-minus-identity equivalence.
- `Semigroup.hasInfiniteSierpinskiRank_freeMonoid_nat`, `Semigroup.hasInfiniteSierpinskiRank_freeSemigroup_nat`, `Semigroup.hasSierpinskiRankLE_multiplicative_int`, `Semigroup.hasFiniteSierpinskiRank_multiplicative_int`, `Semigroup.not_hasInfiniteSierpinskiRank_multiplicative_int`: separating witnesses.

**Sources**: [Péresse 2009](https://openalex.org/W1505033129), *Generating uncountable transformation semigroups*; [Ganyushkin & Mazorchuk 2008](https://doi.org/10.1007/978-1-84800-281-4), *Classical Finite Transformation Semigroups*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*


### Simon's Factorization Forest Theorem

`PaperLib.GroupTheory.Semigroup.SimonFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/SimonFactorization.lean) · 26 public theorems · 15 definitions · 1,159 lines

Flags: 1 formalization caveat

Word evaluation, binary and unranked factorizations, and factorization height on `FreeSemigroup S`, culminating in Simon's Factorization Forest Theorem (`factorizationHeight_le_three_mul_card`): every nonempty word over a finite semigroup `S` has factorization height at most `3 * Fintype.card S` under standard Lean axioms.

**Main definitions**

- `FreeSemigroup.eval`: evaluation homomorphism `FreeSemigroup S →ₙ* S`.
- `FreeSemigroup.IsBinaryFactorization`: binary factorization predicate `u * v = w`.
- `FreeSemigroup.IsUnrankedFactorization`: idempotent unranked factorization predicate.
- `FreeSemigroup.factorizationHeight`: minimum factorization forest height on `FreeSemigroup S`.
- `FreeSemigroup.maxFactorHeight`: maximum factorization height across a list of words.

**Main results**

- `FreeSemigroup.factorizationHeight_of`, `FreeSemigroup.one_le_factorizationHeight`, `FreeSemigroup.factorizationHeight_eq_one_iff`, `FreeSemigroup.factorizationHeight_of_mul_of`, `FreeSemigroup.factorizationHeight_mul_le`, `FreeSemigroup.factorizationHeight_eval_le_of_idempotent`, `FreeSemigroup.exists_factorization_witness`: basic API and attainment of minimal factorizations.
- `FreeSemigroup.factorizationHeight_le_three_mul_card`, `FreeSemigroup.factorizationHeight_le_three_mul_natCard`: Simon's `3 * |S|` height bound.
- `FreeSemigroup.factorizationHeight_bool_true_false`, `FreeSemigroup.factorizationHeight_bool_true_cubed`, `FreeSemigroup.factorizationHeight_bool_true_false_true`: exact heights over `InfSemigroup Bool`.

**Sources**: [Simon 1990](https://doi.org/10.1016/0304-3975(90)90047-l), *Factorization forests of finite height*; [Rhodes & Steinberg 2009](https://doi.org/10.1007/b104443), *The q-theory of Finite Semigroups*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*


### Singular Order-Preserving Transformation Semigroups on Finite Chains

`PaperLib.GroupTheory.Semigroup.SingularOrderTransformation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/SingularOrderTransformation.lean) · 38 public theorems · 5 definitions · 683 lines

This module develops the singular order-preserving transformation semigroup $\mathrm{Sing}(\mathcal{O}_X)$ on a finite ordered type $X$, reusing the order-preserving transformation monoid `Semigroup.orderPreserving` from `PaperLib.GroupTheory.Semigroup.OrderTransformation`, proved unconditionally under standard Lean axioms:

1. **Clamping retractions (`Semigroup.orderRetract`)**: canonical monotone idempotent retractions onto nonempty subsets of a finite linear order, together with the fact that the only bijective monotone self-map on a finite chain is `id`.
2. **Singular subsemigroup (`Semigroup.singularOrderPreserving`)**: the subsemigroup of monotone non-bijective transformations in `(Function.End X)ᵐᵒᵖ`, equal to `(orderPreserving X).toSubsemigroup ⊓ singularEndOp X`.
3. **Regularity and Gomes–Howie Green's relations**: von Neumann regularity on finite linear orders, idempotent ranges for all nonempty proper subsets, characterizations of $\le_{\mathcal{L}}$, $\mathcal{L}$, $\le_{\mathcal{R}}$, $\mathcal{R}$, $\mathcal{H}$ (combinatoriality and fundamentality), $\le_{\mathcal{J}}$, $\mathcal{J}$, and $\mathcal{D}$.
4. **Reductivity and order-isomorphism transport**: unconditional left reductivity, the exact `Nat.card X ≠ 2` criterion for right reductivity with `Fin 2` and `Fin 3` witnesses, and `MulEquiv` transport along `OrderIso`.

**Main definitions**

- `Semigroup.orderRetract`: canonical monotone clamping retraction onto a nonempty subset of a finite linear order.
- `Semigroup.singularOrderPreserving`: the singular order-preserving transformation semigroup $\mathrm{Sing}(\mathcal{O}_X)$ on a finite preordered type `X`.
- `Semigroup.instFiniteSingularOrderPreserving`: finiteness of `Semigroup.singularOrderPreserving X`.
- `OrderIso.singularOrderPreservingMulEquiv`: conjugation semigroup isomorphism induced by an order isomorphism `e : X ≃o Y`.

**Main results**

- `Semigroup.isFundamental_orderPreserving`: `Semigroup.orderPreserving X` is fundamental on finite linear orders.
- `Semigroup.orderRetract_mem`, `Semigroup.orderRetract_apply_of_mem`, `Semigroup.range_orderRetract`, `Semigroup.orderRetract_apply_orderRetract`, `Semigroup.orderRetract_idem`, `Semigroup.monotone_orderRetract`, `Semigroup.isIdempotentElem_op_orderRetract`, `Semigroup.monotone_bijective_iff_eq_id`: clamping retraction properties and finite-chain rigidity of monotone bijections.
- `Semigroup.singularOrderPreserving_le_orderPreserving`, `Semigroup.singularOrderPreserving_eq_inf_singularEndOp`: subsemigroup characterizations.
- `Semigroup.isRegular_singularOrderPreserving`, `Semigroup.isRegularSubsemigroup_singularOrderPreserving`, `Semigroup.exists_idempotent_singularOrderPreserving_with_range`: von Neumann regularity and idempotent realization of nonempty proper subsets.
- `Semigroup.singularOrderPreserving_greenLLE_iff_range_subset`, `Semigroup.singularOrderPreserving_greenL_iff_range_eq`, `Semigroup.singularOrderPreserving_greenRLE_iff_ker_le`, `Semigroup.singularOrderPreserving_greenR_iff_ker_eq`, `Semigroup.singularOrderPreserving_greenH_iff_eq`, `Semigroup.isCombinatorial_singularOrderPreserving`, `Semigroup.isFundamental_singularOrderPreserving`, `Semigroup.singularOrderPreserving_greenJLE_iff_ncard_range_le`, `Semigroup.singularOrderPreserving_greenJ_iff_ncard_range_eq`, `Semigroup.singularOrderPreserving_greenD_iff_ncard_range_eq`: Gomes–Howie characterizations of Green's relations on `Semigroup.singularOrderPreserving X`.
- `Semigroup.isLeftReductive_singularOrderPreserving`, `Semigroup.isRightReductive_singularOrderPreserving_of_three_le_card`, `Semigroup.isRightReductive_singularOrderPreserving_iff`, `Semigroup.not_isRightReductive_singularOrderPreserving_fin2`, `Semigroup.nontrivial_singularOrderPreserving_fin2`, `Semigroup.nontrivial_singularOrderPreserving_fin3`, `Semigroup.isRightReductive_singularOrderPreserving_fin3`: left/right reductivity and finite-chain witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves von Neumann regularity, idempotent realization of nonempty proper subsets, and Gomes-Howie characterizations of Green's relations, combinatoriality, and fundamentality for Sing(O_X). (13 declarations; Gomes & Howie 1992)

**Sources**: [Ganyushkin & Mazorchuk 2008](https://doi.org/10.1007/978-1-84800-281-4), *Classical Finite Transformation Semigroups*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Higgins 1992](https://doi.org/10.1093/oso/9780198535775.001.0001), *Techniques of Semigroup Theory*; [Gomes & Howie 1992](https://doi.org/10.1007/bf03025769), *On the ranks of certain semigroups of order-preserving transformations*


### Sandwich Sets, Regular Biordered Sets, and Singular Squares

`PaperLib.GroupTheory.Semigroup.SingularSquare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/SingularSquare.lean) · 70 public theorems · 12 definitions · 700 lines

Sandwich sets $\mathcal{S}(e, f)$, regular biordered sets (`Semigroup.IsRegularBiorderedSet`), idempotent squares (`Semigroup.IsIdempotentSquare`), and Nambooripad's LR-, RL-, UD-, and DU-singular squares (`Semigroup.IsLRSingularSquare`, `Semigroup.IsRLSingularSquare`, `Semigroup.IsUDSingularSquare`, `Semigroup.IsDUSingularSquare`, `Semigroup.IsSingularSquare`), together with absorption, order, constructibility, symmetry, rectangular-band collapse, `MulOpposite`/`MulEquiv` invariance, and nontrivial examples.

**Main declarations**

- `Semigroup.sandwichSet`, `Semigroup.greenLLE_and_greenRLE_of_mem_sandwichSet`, `Semigroup.biorderL_and_biorderR_of_mem_sandwichSet`, `Semigroup.isSemigroupInverse_of_mem_sandwichSet`, `Semigroup.isIdempotentElem_mul_of_mem_sandwichSet`, `Semigroup.IsRegularBiorderedSet`, `Semigroup.IsRegular.isRegularBiorderedSet`: sandwich sets and regular biordered sets.
- `Semigroup.IsIdempotentSquare`, `Semigroup.IsIdempotentSquare.swap_lr`, `Semigroup.IsIdempotentSquare.swap_ud`, `Semigroup.IsIdempotentSquare.eq_top_iff_eq_bottom`, `Semigroup.IsIdempotentSquare.eq_left_iff_eq_right`: idempotent squares and degeneracy.
- `Semigroup.IsLRSingularSquareWith`, `Semigroup.IsLRSingularSquare`, `Semigroup.IsRLSingularSquareWith`, `Semigroup.IsRLSingularSquare`, `Semigroup.IsUDSingularSquareWith`, `Semigroup.IsUDSingularSquare`, `Semigroup.IsDUSingularSquareWith`, `Semigroup.IsDUSingularSquare`, `Semigroup.IsSingularSquare`, `Semigroup.IsSingularSquare.isIdempotentSquare`, `Semigroup.IsSingularSquare.swap_lr`, `Semigroup.IsSingularSquare.swap_ud`: singular squares and symmetries.
- `Semigroup.IsLRSingularSquareWith.mul_right_eq`, `Semigroup.IsLRSingularSquareWith.le_idempotentPoset`, `Semigroup.IsIdempotentSquare.lr_mul_eq_iff_of_mul_left`, `Semigroup.isLRSingularSquareWith_of_greenL`, `Semigroup.IsUDSingularSquareWith.mul_bottom_eq`, `Semigroup.IsUDSingularSquareWith.le_idempotentPoset`, `Semigroup.IsIdempotentSquare.ud_mul_eq_iff_of_mul_right`, `Semigroup.isUDSingularSquareWith_of_greenR`, `Semigroup.IsRectangularBand.eq_of_isSingularSquare`: absorption, natural-order, constructibility, and rectangular-band collapse laws.
- `Semigroup.isSingularSquare_op_iff`, `MulEquiv.mem_sandwichSet_iff`, `MulEquiv.isRegularBiorderedSet_iff`, `MulEquiv.isIdempotentSquare_iff`, `MulEquiv.isSingularSquare_iff`: `MulOpposite` and `MulEquiv` invariance.
- `Semigroup.rectangularBand_fin2_singularSquare_witnesses`, `Semigroup.endFin4_nontrivial_singularSquare_witnesses`, `Semigroup.not_isRegularBiorderedSet_matrixFin2Int`: nontrivial separation examples.

**Sources**: [Nambooripad 1979](https://doi.org/10.1090/memo/0224), *Structure of regular semigroups. I*; [Gray & Ruškuc 2011](https://doi.org/10.1007/s11856-011-0154-x), *On maximal subgroups of free idempotent generated semigroups*; [East & Gray 2016](https://doi.org/10.1016/j.jcta.2016.09.001), *Diagram monoids and Graham–Houghton graphs: Idempotents and generating sets*; [Higgins 1992](https://doi.org/10.1093/oso/9780198535775.001.0001), *Techniques of Semigroup Theory*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*


### $\mathcal{D}$-Class Idempotents, Spanning Trees, and Singular-Square Group Presentations

`PaperLib.GroupTheory.Semigroup.SingularSquarePresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/SingularSquarePresentation.lean) · 43 public theorems · 21 definitions · 563 lines

Reusable infrastructure for $\mathcal{D}$-class idempotents, projections, spanning trees of the Graham–Houghton graph, and singular-square group presentations:

1. **$\mathcal{D}$-class idempotents and spanning-tree edges**: `Semigroup.DIdempotent`, `Semigroup.DProj`, `Semigroup.treeEdges`, bijections between `DProj e₀` and the $\mathcal{R}$- and $\mathcal{L}$-classes in $D_{e_0}$, bijections between `treeEdges T` and `T.edgeSet`, and existence of spanning trees (including ones containing `DProj e₀`).
2. **Singular-square group presentations**: `Semigroup.oneRels`, `Semigroup.sqRels`, `Semigroup.SingularSquareGroup`, `Semigroup.pgConjRels`, `Semigroup.invRels`, universal property, and free-group collapse when all singular squares in $D_{e_0}$ are degenerate.

**Main declarations**

- `Semigroup.DIdempotent`, `Semigroup.DIdempotent.rVertex`, `Semigroup.DIdempotent.lVertex`, `Semigroup.DProj`, `Semigroup.treeEdges`, `Semigroup.exists_spanningTree_grahamHoughtonGraph`, `Semigroup.exists_spanningTree_grahamHoughtonGraph_superset_dProj`.
- `Semigroup.oneRels`, `Semigroup.sqRels`, `Semigroup.SingularSquareGroup`, `Semigroup.SingularSquareGroup.ofGen`, `Semigroup.SingularSquareGroup.lift`, `Semigroup.SingularSquareGroup.mulEquivFreeGroupOfNoNondeg`, `Semigroup.pgConjRels`, `Semigroup.invRels`.

**Sources**: [Gray & Ruškuc 2011](https://doi.org/10.1007/s11856-011-0154-x), *On maximal subgroups of free idempotent generated semigroups*; [East & Gray 2016](https://doi.org/10.1016/j.jcta.2016.09.001), *Diagram monoids and Graham–Houghton graphs: Idempotents and generating sets*; [Nambooripad 1979](https://doi.org/10.1090/memo/0224), *Structure of regular semigroups. I*; [Higgins 1992](https://doi.org/10.1093/oso/9780198535775.001.0001), *Techniques of Semigroup Theory*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*


### Finite Equational Bases for Small Finite Semigroups

`PaperLib.GroupTheory.Semigroup.SmallFiniteBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/SmallFiniteBasis.lean) · 16 public theorems · 13 definitions · 731 lines

Equational finite-basis results for semigroups and binary algebras over `binLanguage`: a compatibility interface (`FirstOrder.Language.CompatibleBinOp`) bridging `Mul`/`Semigroup` carriers to `binLanguage.Structure`, and direct proofs for left-zero semigroups, right-zero semigroups, constant-product magmas, Boolean exclusive-or (`FirstOrder.Language.BoolXor`), all semigroups of order at most two, and small finite examples of a non-associative magma of order three and a nontrivial semigroup of order two.

**Main definitions**

- `FirstOrder.Language.binOpTerm`: application of the binary operation symbol `binOp` to two `binLanguage`-terms.
- `FirstOrder.Language.CompatibleBinOp`: typeclass asserting that a `binLanguage.Structure` on a multiplicative carrier interprets `binOp` as `(x 0) * (x 1)`.
- `FirstOrder.Language.mulToBinStructure`, `FirstOrder.Language.mulCompatibleBinOp`: canonical `binLanguage.Structure` and `CompatibleBinOp` instance induced by `[Mul M]`.
- `FirstOrder.Language.Equiv.ofCompatibleBinOp`: canonical `binLanguage`-isomorphism between any `[CompatibleBinOp M]` structure and `mulToBinStructure M`.
- `Semigroup.boolXorBasis`: explicit four-equation equational basis for `BoolXor`.

**Main results**

- `FirstOrder.Language.realize_binOpTerm`, `FirstOrder.Language.finEqTheory_eq_of_compatibleBinOp`, `FirstOrder.Language.isFinitelyBased_iff_of_compatibleBinOp`: realization law and invariance of finitary equational theories and finite basability under `CompatibleBinOp`.
- `Semigroup.isFinitelyBased_of_leftZero`, `Semigroup.isFinitelyBased_of_rightZero`, `Semigroup.isFinitelyBased_of_constMul`: explicit finite equational bases for left-zero semigroups, right-zero semigroups, and constant-product magmas of arbitrary cardinality.
- `Semigroup.mem_boolXorBasis_iff`, `Semigroup.boolXorBasis_def`, `Semigroup.boolXorBasis_subset_finEqTheory`, `Semigroup.models_boolXorBasis_iff_models_finEqTheory`, `Semigroup.isFinitelyBased_boolXor`: membership characterization, semantic equational-basis characterization, and finite basability of `BoolXor`.
- `Semigroup.isFinitelyBased_of_card_le_two`: complete classification proof that every finite semigroup of order at most two is finitely based over `binLanguage`.
- `Semigroup.exists_finite_nonAssoc_magma_card_three`, `Semigroup.exists_semigroup_card_two_nontrivial`: explicit examples of a non-associative order-three magma and a nontrivial order-two semigroup.

**Sources**: [Perkins 1969](https://doi.org/10.1016/0021-8693(69)90058-1), *Bases for equational theories of semigroups*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*


### Unit Generation, Maximal Group Quotients, and $E$-Unitary Embeddings for Special Inverse Monoids

`PaperLib.GroupTheory.Semigroup.SpecialInverseUnits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/SpecialInverseUnits.lean) · 48 public theorems · 13 definitions · 909 lines

Reusable structural API for inverse monoids and special inverse monoids $\mathrm{Inv}\langle A \mid W = 1 \rangle$, bridging signed-word rewriting (`SignedMonoid`) with inverse presentations (`InversePresentation`), right-unit cancellation, maximal group quotients, Ivanov–Margolis–Meakin unit generation, and $E$-unitary embeddings together with sharpness counterexamples:

1. **Signed-word bridges and $E$-unitary quotient criteria**: compatibility between `FreeMonoid.signedStar` / `PaperLib.FreeMonoid.wordInv` and `FreeMonoid.signedToFreeGroup` / `PaperLib.FreeMonoid.toFreeGroup`, middle-idempotent insertion (`InverseSemigroup.mul_idem_mid_mem_idempotents`), $E$-unitarity of quotients by congruences contained in $\sigma$ (`InverseSemigroup.isEUnitary_quotient_of_le_minGroupCon`), and $E$-unitarity of free inverse monoids (`FreeInverseMonoid.isEUnitary`).
2. **Right-unit cancellation, ideal structure, and free-group reduction**: uniqueness of two-sided inverses (`InverseMonoid.eq_star_of_mul_eq_one`), right-unit cancellation, two-sided ideal structure of $R(M) \setminus U(M)$ inside $R(M)$ (`InverseMonoid.isTwoSidedIdeal_rightUnit_sdiff_units`), invariance of `evalSignedWord` under free-group cancellation rewrites on right units and units, and injectivity of `mkMaxGroupQuotient` on Green $\mathcal{R}$-classes, right units, and units of $E$-unitary inverse monoids.
3. **Special inverse monoid presentations, unit generation, and sharpness witnesses**: presentation congruence equivalences (`SpecialInverseMonoid.equivOfConEq`), canonical maximal-group-quotient isomorphism onto `PresentedGroup (PaperLib.FreeMonoid.toFreeGroup '' W)` (`SpecialInverseMonoid.maxGroupQuotientMulEquiv`), generation and finite generation (`FG`) of right units and units by relator prefixes (`SpecialInverseMonoid.units_eq_closure_unit_prefixes`, `SpecialInverseMonoid.fg_units_of_finite`), $E$-unitary maximal-group-quotient embeddings, and non-$E$-unitary witnesses (`SpecialInverseMonoid.not_isEUnitary_abaInv`, `SpecialInverseMonoid.not_isEUnitary_twoRelator_cyclicallyReduced`).

**Main declarations**

- `FreeMonoid.signedStar_eq_wordInv`, `FreeMonoid.signedToFreeGroup_eq_toFreeGroup`, `FreeMonoid.signedToFreeGroup_apply`, `FreeMonoid.coe_signedToFreeGroup_eq_toFreeGroup`, `FreeInverseMonoid.evalSignedWord_wordInv`.
- `InverseSemigroup.mul_idem_mid_mem_idempotents`, `InverseSemigroup.isEUnitary_quotient_of_le_minGroupCon`, `FreeInverseMonoid.isEUnitary`.
- `InverseMonoid.ofGroup`, `InverseMonoid.eq_star_of_mul_eq_one`, `InverseMonoid.star_eq_of_mul_eq_one`, `InverseMonoid.mul_mul_star_eq_of_mem_rightUnitSubmonoid`, `InverseMonoid.mul_mul_star_mul_eq_of_mem_rightUnitSubmonoid`, `InverseMonoid.isUnit_left_and_right_of_mul_rightUnitSubmonoid`, `InverseMonoid.isTwoSidedIdeal_rightUnit_sdiff_units`, `InverseMonoid.evalSignedWord_eq_of_rewriteStep_freeGroupCancelRel`, `InverseMonoid.evalSignedWord_eq_of_rewritesTo_freeGroupCancelRel`, `InverseMonoid.evalSignedWord_toWord_eq_of_mem_rightUnitSubmonoid`, `InverseMonoid.evalSignedWord_toWord_eq_of_isUnit`, `InverseMonoid.mkMaxGroupQuotient_injOn_greenR`, `InverseMonoid.mkMaxGroupQuotient_injOn_rightUnitSubmonoid`, `InverseMonoid.mkMaxGroupQuotient_units_injective`.
- `SpecialInverseMonoid.conGen_specialInverseRel_eq`, `SpecialInverseMonoid.equivOfConEq`, `SpecialInverseMonoid.toPresentedGroupHom`, `SpecialInverseMonoid.maxGroupQuotientMulEquiv`, `SpecialInverseMonoid.prefixImages`, `SpecialInverseMonoid.unitPrefixImages`, `SpecialInverseMonoid.rightUnitSubmonoid_eq_closure_prefixImages`, `SpecialInverseMonoid.units_submonoid_eq_closure_unit_prefixes`, `SpecialInverseMonoid.units_eq_closure_unit_prefixes`, `SpecialInverseMonoid.fg_rightUnitSubmonoid_of_finite`, `SpecialInverseMonoid.fg_units_of_finite`, `SpecialInverseMonoid.toPresentedGroupHom_injOn_rightUnitSubmonoid`, `SpecialInverseMonoid.toPresentedGroupHom_units_injective`, `SpecialInverseMonoid.not_isEUnitary_abaInv`, `SpecialInverseMonoid.not_isEUnitary_twoRelator_cyclicallyReduced`.

**Sources**: [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*; [Paterson 1999](https://doi.org/10.1007/978-1-4612-1774-9), *Groupoids, Inverse Semigroups, and their Operator Algebras*; [Higgins 1992](https://doi.org/10.1093/oso/9780198535775.001.0001), *Techniques of Semigroup Theory*


### Special Monoids, Minimal Invertible Pieces, Adjan's Closure, and Biprefix Codes

`PaperLib.GroupTheory.Semigroup.SpecialMonoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/SpecialMonoid.lean) · 83 public theorems · 22 definitions · 1,481 lines

Foundations for special monoids $\mathrm{Mon}\langle A \mid R = 1 \rangle$, minimal invertible pieces with respect to arbitrary monoid homomorphisms $\pi : A^* \to M$, Adjan's $(\mathcal{A})$-closure $U(R)$, prefix/suffix/biprefix codes and overlap-free word sets, right-unit and unit-group generation in special monoids, and sharpness witnesses (the four-generator three-relator counterexample where Adjan's overlap code fails to detect invertible generators, and the convergent overlap-free one-relator base case).

**Main declarations**

- `SpecialMonoidRel`, `SpecialMonoid`, `SpecialMonoid.mk`, `SpecialMonoid.of`, `SpecialMonoid.mk_eq_one_of_mem`, `SpecialMonoid.lift`, `SpecialMonoid.ext`, `SpecialMonoid.relatorPrefixes`, `SpecialMonoid.relatorMinimalPieces`, `SpecialMonoid.finite_relatorMinimalPieces`, `SpecialMonoid.rightUnitSubmonoid_eq_closure_prefixes`, `SpecialMonoid.units_eq_closure_minimal_pieces`.
- `FreeMonoid.IsMinimalInvertible`, `FreeMonoid.existsUnique_prod_isMinimalInvertible`, `FreeMonoid.minInvertiblePieces`, `FreeMonoid.minInvertiblePieces_prod`, `FreeMonoid.isMinimalInvertible_of_mem_minInvertiblePieces`, `FreeMonoid.minInvertiblePieces_unique`, `FreeMonoid.minInvertiblePieces_prefix_isUnit_iff`.
- `FreeMonoid.HasPropertyA`, `FreeMonoid.adjanClosure`, `FreeMonoid.hasPropertyA_adjanClosure`, `FreeMonoid.subset_adjanClosure`, `FreeMonoid.adjanClosure_le_iff`, `FreeMonoid.isUnit_of_mem_adjanClosure`.
- `FreeMonoid.IsPrefixCode`, `FreeMonoid.IsSuffixCode`, `FreeMonoid.IsBiprefixCode`, `FreeMonoid.IsOverlapFree`, `FreeMonoid.irreducibleBase`, `FreeMonoid.isBiprefixCode_irreducibleBase`, `FreeMonoid.closure_irreducibleBase_eq`, `FreeMonoid.freeMonoidEquivOfIsPrefixCode`, `FreeMonoid.adjanCode`, `FreeMonoid.isBiprefixCode_adjanCode`, `FreeMonoid.freeMonoidEquivAdjanClosure`, `FreeMonoid.adjanClosure_eq_of_isOverlapFree`, `FreeMonoid.adjanCode_eq_self_of_isOverlapFree`.
- `SpecialMonoid.adjanCounterexampleRels`, `SpecialMonoid.isOverlapFree_adjanCounterexampleRels`, `SpecialMonoid.adjanCounterexample_adjanCode_eq`, `SpecialMonoid.adjanCounterexample_of_two_eq_one`, `SpecialMonoid.adjanCounterexampleMulEquivBicyclic`, `SpecialMonoid.adjanCounterexample_not_isUnit_zero_and_one`, `SpecialMonoid.adjanCounterexample_not_isMinimalInvertible_cdd`, `SpecialMonoid.isConvergentSystem_singleton_of_isOverlapFree`.

**Sources**: [Higgins 1992](https://doi.org/10.1093/oso/9780198535775.001.0001), *Techniques of Semigroup Theory*; [Clifford & Preston 1961](https://doi.org/10.1090/surv/007.1), *The Algebraic Theory of Semigroups, Volume I*


### Green's Theorem on Maximal Subgroups, Stability, Unions of Groups, and Clifford Semigroups

`PaperLib.GroupTheory.Semigroup.Stability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/Stability.lean) · 76 public theorems · 23 definitions · 978 lines

Green's translation lemma, Green's $\mathcal{H}$-class subgroup theorem, $\mathcal{D}$-class conjugation of maximal subgroups, subgroup elements and unions of groups, Clifford semigroups and Howie's structure theorem via `Semigroup.StrongSemilattice`, and stability of periodic and finite semigroups ($\mathcal{D} = \mathcal{J}$).

**Main declarations**

- `greenLClass`, `greenRClass`, `greenHClass`, `greenDClass`, `greenJClass`, `greenLClassEquiv`, `greenHClassEquivOfRightMul`, `greenRClassEquiv`, `greenHClassEquivOfLeftMul`.
- `isSubgroupSet_greenHClass_tfae`, `isSubgroupSet_greenHClass_iff_mul_self_eq`, `subset_greenHClass_of_isSubgroupSet`, `greenHClassGroup`, `IdempotentPoset.MaximalSubgroup`, `IdempotentPoset.maximalSubgroupConjEquiv`, `IdempotentPoset.exists_mulEquiv_maximalSubgroup_of_greenD`.
- `MemSubgroup`, `memSubgroup_iff_isSubgroupSet_greenHClass`, `memSubgroup_iff_exists_idempotent_greenH`, `IsUnionOfGroups`, `IsCliffordSemigroup`, `isCliffordSemigroup_tfae`, `IsCliffordSemigroup.mulEquivStrongSemilattice`, `StrongSemilattice.isCliffordSemigroup_of_group`.
- `isStable_of_isPeriodic`, `isStable_of_finite`, `IsStable.greenD_iff_greenJ`, `IsStable.greenD_eq_greenJ`, `IsStable.greenH_mul_self`, `isSubgroupSet_greenHClass_of_finite`, `memSubgroup_of_finite_of_greenJ_mul_self`, `IsPeriodic.isAperiodic_iff_isCombinatorial`, `InverseSemigroup.subsingleton_idempotents_of_isCompletelySimple`.

**Sources**: [Green 1951](https://doi.org/10.2307/1969317), *On the Structure of Semigroups*; [Clifford & Preston 1961](https://doi.org/10.1090/surv/007.1), *The Algebraic Theory of Semigroups, Volume I*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Rhodes & Steinberg 2009](https://doi.org/10.1007/b104443), *The q-theory of Finite Semigroups*


### Congruence Joins, Subsemigroup Lifts, and Congruences on Stable Regular $\mathcal{J}$-Classes

`PaperLib.GroupTheory.Semigroup.StableJCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/StableJCongruence.lean) · 74 public theorems · 12 definitions · 1,415 lines

This module develops general, universe-polymorphic congruence theory for multiplicative structures and semigroups, together with the normal-subgroup parametrization of congruences along stable regular $\mathcal{J}$-classes:

1. **Congruence joins versus equivalence joins and subsemigroup restriction/lift**: For any `[Mul M]`, `Con.toSetoid : Con M → Setoid M` commutes with arbitrary joins and meets (`Con.toSetoid_sup`, `Con.toSetoid_sSup`, `Con.toSetoidCompleteLatticeHom`), and for any `[Semigroup S]`, `Semigroup.conGen_iff_eqvGen` characterizes `conGen r` as the equivalence closure of two-sided `WithOne S` transitions. For `T : Subsemigroup S`, restriction `Con.comapSubsemigroup T` and generated lift `Con.liftSubsemigroup T` form a Galois connection (`Con.gcLiftComapSubsemigroup`) that becomes a Galois coinsertion under any multiplicative retraction `φ : S →ₙ* T` (`Con.comapSubsemigroup_liftSubsemigroup_of_retract`) and on any idempotent local submonoid `PaperLib.Semigroup.localSubsemigroup S e` (`Semigroup.comapSubsemigroup_liftSubsemigroup_localSubsemigroup`).
2. **Idempotent criterion for $\mathcal{R}_x \cap \mathcal{L}_y$ products**: `Semigroup.mem_greenRClass_inter_greenLClass_mul_iff` proves that $x y \in R_x \cap L_y$ if and only if $L_x \cap R_y$ contains an idempotent.
3. **Stable $\mathcal{J}$-classes, linked relations $\nu_N$, and ideal-normal congruences**: `Semigroup.IsStableJClass` formalizes local stability of a $\mathcal{J}$-class $D$ and proves $D = D_{x_0}$ unconditionally (`Semigroup.IsStableJClass.eq_greenDClass`). For an idempotent `e : IdempotentPoset S` whose $\mathcal{J}$-class is stable and a normal subgroup `N : Subgroup (IdempotentPoset.MaximalSubgroup e)`, `Semigroup.nuRel e N` is contained in $\mathcal{H}$, forms an equivalence relation on $J_e$ parameterized by cosets of $N$ in egg-box coordinates, is independent of the chosen idempotent in $D_e$, assembles with any disjoint two-sided ideal $I$ below $J_e$ into a congruence `Semigroup.idealNormalCon` preserving `⊓` and `⊔` with `⊥` equal to `Semigroup.reesCon hI`, and recovers $(\sigma \cap \mathcal{H})|_{J_e}$ for every congruence `σ : Con S` via `Semigroup.conNormalSubgroup σ e`.
4. **Concrete non-vacuity witness**: `Semigroup.exists_strictChain_idealNormalCon_zmod_three` exhibits a strict three-level chain `reesCon hI = idealNormalCon ... ⊥ < idealNormalCon ... ⊤ < ⊤` on `(ZMod 3, *)`.

**Main declarations**

- `Con.sSup_iff_eqvGen`, `Con.toSetoid_sSup`, `Con.iSup_iff_eqvGen`, `Con.toSetoid_iSup`, `Con.sup_iff_eqvGen`, `Con.toSetoid_sup`, `Con.toSetoid_inf`, `Con.toSetoidCompleteLatticeHom`.
- `Con.comapSubsemigroup`, `Con.restrictSubsemigroupInfTopHom`, `Con.liftSubsemigroup`, `Con.gcLiftComapSubsemigroup`, `Con.comapSubsemigroup_liftSubsemigroup_of_retract`, `Con.gciLiftSubsemigroupOfRetract`, `Con.comapSubsemigroup_iff_exists_of_retract`.
- `Semigroup.conGen_iff_eqvGen`, `Semigroup.comapSubsemigroup_iff_exists_of_mulWithOne_retract`, `Semigroup.comapSubsemigroup_localSubsemigroup_iff`, `Semigroup.comapSubsemigroup_liftSubsemigroup_localSubsemigroup`.
- `Semigroup.mem_greenRClass_inter_greenLClass_mul_iff`.
- `Semigroup.IsStableJClass`, `Semigroup.IsStable.isStableJClass_greenJClass`, `Semigroup.isStableJClass_greenJClass_of_isPeriodic`, `Semigroup.isStableJClass_greenJClass_of_finite`, `Semigroup.IsStableJClass.greenD_of_mem`, `Semigroup.IsStableJClass.eq_greenDClass`.
- `Semigroup.nuRel`, `Semigroup.IsStableJClass.mem_greenJClass_and_greenH_of_mulWithOne_eq`, `Semigroup.nuRel_sub_greenH`, `Semigroup.exists_eggboxCoord_of_isStableJClass`, `Semigroup.nuRel_maximalSubgroup_iff`, `Semigroup.nuRel_idempotent_iff`, `Semigroup.nuRel_le_nuRel_iff`, `Semigroup.nuRel.trans`, `Semigroup.nuRel_bot`, `Semigroup.nuRel_top`, `Semigroup.nuRel_inf`, `Semigroup.nuRel_sup`, `Semigroup.exists_normal_nuRel_eq_of_greenD`, `Semigroup.exists_normal_nuRel_eq_of_greenJ`.
- `Semigroup.idealNormalCon`, `Semigroup.idealNormalCon_bot_eq_reesCon`, `Semigroup.idealNormalCon_le_iff`, `Semigroup.idealNormalConOrderEmbedding`, `Semigroup.idealNormalCon_inf`, `Semigroup.idealNormalCon_sup`, `Semigroup.idealNormalConGroupConLatticeHom`.
- `Semigroup.conNormalSubgroup`, `Semigroup.instNormalConNormalSubgroup`, `Semigroup.con_inter_greenH_on_greenJClass_eq_nuRel`, `Semigroup.conNormalSubgroup_idealNormalCon`.
- `Semigroup.exists_strictChain_idealNormalCon_zmod_three`.

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Clifford & Preston 1961](https://doi.org/10.1090/surv/007.1), *The Algebraic Theory of Semigroups, Volume I*; [Rhodes & Steinberg 2009](https://doi.org/10.1007/b104443), *The q-theory of Finite Semigroups*


### $*$-Left Ehresmann Monoids and Right Adequacy from Unique $T$-Normal Forms

`PaperLib.GroupTheory.Semigroup.StarLeftEhresmann` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/StarLeftEhresmann.lean) · 58 public theorems · 12 definitions · 970 lines

This module develops the theory of $*$-left Ehresmann semigroups and monoids: biunary algebras $(M, \cdot, +, *)$ that are left Ehresmann with respect to $+$ and satisfy the right-star identities with respect to $*$ together with the projection compatibility laws $(x^*)^+ = x^*$ and $(x^+)^* = x^+$.

**Main declarations**

- `PaperLib.Semigroup.StarLeftEhresmannSemigroup`, `PaperLib.Semigroup.StarLeftEhresmannMonoid`, `PaperLib.Semigroup.StarLeftEhresmannSemigroup.ofInjective`, `PaperLib.Semigroup.StarLeftEhresmannMonoid.ofInjective`, `PaperLib.Semigroup.EhresmannSemigroup.toStarLeftEhresmannSemigroup`, `PaperLib.Semigroup.EhresmannMonoid.toStarLeftEhresmannMonoid`: typeclasses, injective pullbacks, and instances from two-sided Ehresmann algebras.
- `PaperLib.Semigroup.RightStarIdentities`, `PaperLib.Semigroup.rightStarIdentities_iff`, `PaperLib.Semigroup.rightStarIdentities_of_least_right_id`: characterization of the four right-star identities in terms of a commutative submonoid of idempotents giving least right identities.
- `PaperLib.Semigroup.StarLeftEhresmannMonoid.range_rproj_eq_projections`, `PaperLib.Semigroup.StarLeftEhresmannMonoid.rprojProj`, `PaperLib.Semigroup.StarLeftEhresmannMonoid.mul_eq_self_iff_rprojProj_le`, `PaperLib.Semigroup.StarLeftEhresmannMonoid.rprojProj_mul_le_right`, `PaperLib.Semigroup.StarLeftEhresmannMonoid.rprojProj_mul_rproj_eq_of_le`: projection semilattice API.
- `PaperLib.Semigroup.StarLeftEhresmannMonoid.sigmaCon_rproj`, `PaperLib.Semigroup.StarLeftEhresmannMonoid.instStarLeftEhresmannMonoidSigmaQuotient`, `PaperLib.Semigroup.StarLeftEhresmannMonoid.rproj_quotient_eq_one`, `PaperLib.Semigroup.StarLeftEhresmannSemigroup.ofBiunarySubsemigroup`, `PaperLib.Semigroup.StarLeftEhresmannMonoid.monoidOfBiunarySubsemigroup`, `PaperLib.Semigroup.StarLeftEhresmannMonoid.ofBiunarySubsemigroup`: $\sigma$-quotient and biunary subsemigroup constructions (including local identity elements).
- `PaperLib.Semigroup.LeftEhresmannMonoid.TNormalForm.rproj`, `PaperLib.Semigroup.LeftEhresmannMonoid.IsUniqueTNormalForm.rproj`, `PaperLib.Semigroup.LeftEhresmannMonoid.IsUniqueTNormalForm.toStarLeftEhresmannMonoid`, `PaperLib.Semigroup.LeftEhresmannMonoid.IsUniqueTNormalForm.rightAdequate`: every left Ehresmann monoid with uniqueness of $T$-normal forms carries a canonical $*$-left Ehresmann monoid structure.

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*; [Branco, Gomes & Gould 2011](https://doi.org/10.1142/s0218196711006935), *Left adequate and left Ehresmann monoids*; [Branco, Gomes & Gould 2011](https://doi.org/10.1016/j.jalgebra.2011.09.006), *Left adequate and left Ehresmann monoids II*; [Gomes & Gould 2001](https://doi.org/10.1007/s002330010054), *Fundamental Ehresmann semigroups*; [Branco, Gomes & Gould 2015](https://doi.org/10.1016/j.jalgebra.2015.06.035), *Ehresmann monoids*


### Starred Green's Equivalences on Semigroups

`PaperLib.GroupTheory.Semigroup.StarredGreen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/StarredGreen.lean) · 53 public theorems · 9 definitions · 610 lines

This module develops the dual and lattice theory of Pastijn–Fountain starred Green's equivalences on an arbitrary semigroup `S`, complementing `Semigroup.GreenRStar` from `PaperLib.GroupTheory.Semigroup.LeftAmple`:

1. **Green's $\mathcal{L}^*$ relation**: `PaperLib.Semigroup.GreenLStar`, right-congruence compatibility (`PaperLib.Semigroup.GreenLStar.mul_right`), idempotent characterization (`PaperLib.Semigroup.greenLStar_idempotent_iff`), uniqueness of commuting idempotents in each $\mathcal{L}^*$-class (`PaperLib.Semigroup.eq_of_greenLStar_of_isIdempotentElem`), inclusion of and regular-semigroup coincidence with $\mathcal{L}$ (`PaperLib.Semigroup.GreenL.greenLStar`, `PaperLib.Semigroup.IsRegular.greenLStar_iff_greenL`), monoid specialization (`PaperLib.Semigroup.greenLStar_monoid_iff`), `MulOpposite` duality with $\mathcal{R}^*$ (`PaperLib.Semigroup.greenLStar_op_iff_greenRStar`, `PaperLib.Semigroup.greenRStar_op_iff_greenLStar`), reflection along injective multiplicative homomorphisms (`PaperLib.Semigroup.greenLStar_of_injective_map`), and `MulEquiv` invariance (`PaperLib.MulEquiv.greenLStar_iff`).
2. **Oversemigroup characterization of $\mathcal{L}^*$**: `PaperLib.Semigroup.GreenLStarOver` and the equivalence `PaperLib.Semigroup.greenLStar_iff_greenLStarOver` via the left regular representation on `WithOne S`.
3. **Starred meet and join equivalences $\mathcal{H}^*$ and $\mathcal{D}^*$**: `PaperLib.Semigroup.GreenHStar` ($\mathcal{L}^* \cap \mathcal{R}^*$) with unconditional uniqueness of idempotents per $\mathcal{H}^*$-class (`PaperLib.Semigroup.eq_of_greenHStar_of_isIdempotentElem`), and `PaperLib.Semigroup.GreenDStar` ($\mathcal{L}^* \vee \mathcal{R}^*$) with least-equivalence characterization (`PaperLib.Semigroup.greenDStar_iff_forall_equivalence`), three-step chain constructors (`PaperLib.Semigroup.greenDStar_of_greenRStar_greenLStar_greenRStar`, `PaperLib.Semigroup.greenDStar_of_greenLStar_greenRStar_greenLStar`), coincidence with $\mathcal{H}$ and $\mathcal{D}$ on regular semigroups (`PaperLib.Semigroup.IsRegular.greenHStar_iff_greenH`, `PaperLib.Semigroup.IsRegular.greenDStar_iff_greenD`), `MulOpposite` and `MulEquiv` invariance, and nontrivial separation witnesses on `Multiplicative ℕ` (`PaperLib.Semigroup.exists_greenLStar_and_not_greenL`, `PaperLib.Semigroup.exists_greenHStar_and_not_greenH`, `PaperLib.Semigroup.exists_greenDStar_and_not_greenD`).

**Main declarations**

- `PaperLib.Semigroup.GreenLStar`, `PaperLib.Semigroup.greenLStar_equivalence`, `PaperLib.Semigroup.GreenLStar.mul_right`, `PaperLib.Semigroup.greenLStar_idempotent_iff`, `PaperLib.Semigroup.eq_of_greenLStar_of_isIdempotentElem`, `PaperLib.Semigroup.GreenL.greenLStar`, `PaperLib.Semigroup.IsRegular.greenLStar_iff_greenL`, `PaperLib.Semigroup.greenLStar_monoid_iff`, `PaperLib.Semigroup.greenLStar_op_iff_greenRStar`, `PaperLib.Semigroup.greenRStar_op_iff_greenLStar`, `PaperLib.Semigroup.greenLStar_of_injective_map`, `PaperLib.Semigroup.greenRStar_of_injective_map`, `PaperLib.MulEquiv.greenLStar_iff`.
- `PaperLib.Semigroup.GreenLStarOver`, `PaperLib.Semigroup.greenLStar_iff_greenLStarOver`.
- `PaperLib.Semigroup.GreenHStar`, `PaperLib.Semigroup.greenHStar_equivalence`, `PaperLib.Semigroup.eq_of_greenHStar_of_isIdempotentElem`, `PaperLib.Semigroup.GreenH.greenHStar`, `PaperLib.Semigroup.IsRegular.greenHStar_iff_greenH`, `PaperLib.Semigroup.greenHStar_of_injective_map`, `PaperLib.Semigroup.greenHStar_op_iff`, `PaperLib.MulEquiv.greenHStar_iff`.
- `PaperLib.Semigroup.GreenDStar`, `PaperLib.Semigroup.greenDStar_equivalence`, `PaperLib.Semigroup.GreenD.greenDStar`, `PaperLib.Semigroup.IsRegular.greenDStar_iff_greenD`, `PaperLib.Semigroup.greenDStar_iff_forall_equivalence`, `PaperLib.Semigroup.greenDStar_of_greenRStar_greenLStar_greenRStar`, `PaperLib.Semigroup.greenDStar_of_greenLStar_greenRStar_greenLStar`, `PaperLib.Semigroup.greenDStar_op_iff`, `PaperLib.MulEquiv.greenDStar_iff`.
- `PaperLib.Semigroup.exists_greenLStar_and_not_greenL`, `PaperLib.Semigroup.exists_greenHStar_and_not_greenH`, `PaperLib.Semigroup.exists_greenDStar_and_not_greenD`.

**Literature-linked results**

- *theorem, exact match* — Proves L* is a right congruence with unique idempotents in each L*-class, coincides with L on regular semigroups, swaps with R* under opposite semigroups, agrees with existence of an L-related oversemigroup, characterizes D* as the equivalence join L* ∨ R*, and exhibits non-regular witnesses separating L*, H*, D* from L, H, D. (12 declarations; Fountain 1982)

**Sources**: [Fountain 1982](https://doi.org/10.1112/plms/s3-44.1.103), *Abundant Semigroups*; [Pastijn 1975](https://doi.org/10.1007/bf02194891), *A representation of a semigroup by a semigroup of matrices over a group with zero*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*


### Strong Cones and Normal Categories of Normal Bands

`PaperLib.GroupTheory.Semigroup.StrongCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/StrongCone.lean) · 42 public theorems · 7 definitions · 984 lines

This module develops the theory of strong cones and the Preenu–Rajan–Zeenath characterization of small normal categories arising as the principal left ideal category `LeftIdealCat B` of a normal band $B$:

1. **Strong cones and axioms (SC1)–(SC3)** (`Semigroup.IsStrongCone`, `Semigroup.HasUniqueIso`, `Semigroup.HasUniqueRetraction`, `Semigroup.HasStrongConeAtEveryObj`): isomorphism-compatible cones, uniqueness of isomorphisms, uniqueness of retractions, abundance of strong cones, and their invariance under `NormalCatIso`.
2. **Forward direction for normal bands** (`Semigroup.IsNormalBand`): characterization of isomorphisms `r(a, a b, b)` and retractions `r(a, a a₀, a₀)` in `LeftIdealCat B`, strongness of every principal cone `principalCone x`, and verification of (SC1)–(SC3) and uniqueness of normal factorizations for `LeftIdealCat B`.
3. **Converse direction and Preenu–Rajan–Zeenath characterization**: idempotence and right-ideal closure of strong cones under (SC1), subobject rigidity under (SC1) and (SC3), uniqueness of normal factorizations under (SC1)–(SC3), the strong-cone subsemigroup `strongConeSubsemigroup`, its normal band structure under (SC1) and (SC2), the normal category isomorphism `strongConeLeftIdealCatNormalCatIso` under (SC1) and (SC3), and the full characterization `exists_normalBand_normalCatIso_leftIdealCat_iff`.
4. **Concrete `[Nontrivial]` positive and negative witnesses**: verification of (SC1)–(SC3) and an explicit non-idempotent, non-strong cone separating `strongConeSubsemigroup` from `Cone` on `LeftIdealCat TwoLevelNormalBand`, together with refutations of (SC1) and (SC2) on `NonemptySubCat (Fin 3)`.

**Main declarations**

- `Semigroup.IsStrongCone`, `Semigroup.isStrongCone_def`, `Semigroup.isStrongCone_iff`, `Semigroup.HasUniqueIso`, `Semigroup.hasUniqueIso_def`, `Semigroup.hasUniqueIso_iff`, `Semigroup.HasUniqueRetraction`, `Semigroup.hasUniqueRetraction_def`, `Semigroup.hasUniqueRetraction_iff`, `Semigroup.HasStrongConeAtEveryObj`, `Semigroup.hasStrongConeAtEveryObj_def`, `Semigroup.hasStrongConeAtEveryObj_iff`, `Semigroup.NormalCatIso.isStrongCone_mapCone_iff`, `Semigroup.NormalCatIso.hasUniqueIso_iff`, `Semigroup.NormalCatIso.hasUniqueRetraction_iff`, `Semigroup.NormalCatIso.hasStrongConeAtEveryObj_iff`.
- `Semigroup.IsNormalBand.isIso_rMor_eq_mul`, `Semigroup.IsNormalBand.nonempty_iso_mkObj_iff_greenJ`, `Semigroup.IsNormalBand.isIso_rMor_mul_of_iso`, `Semigroup.IsNormalBand.hasUniqueIso_leftIdealCat`, `Semigroup.IsNormalBand.retraction_mkObj_eq_rMor_mul`, `Semigroup.IsNormalBand.hasUniqueRetraction_leftIdealCat`, `Semigroup.IsNormalBand.principalCone_app_iso`, `Semigroup.IsNormalBand.isStrongCone_principalCone`, `Semigroup.IsNormalBand.hasStrongConeAtEveryObj_leftIdealCat`, `Semigroup.IsNormalBand.unique_normal_fac_leftIdealCat`.
- `Semigroup.cone_app_vertex_eq_id_of_isStrongCone`, `Semigroup.isIdempotentElem_of_isStrongCone`, `Semigroup.isStrongCone_compEpi`, `Semigroup.isStrongCone_mul`, `Semigroup.eq_of_subLE_of_iso`, `Semigroup.unique_normal_fac_of_sc`, `Semigroup.strongConeSubsemigroup`, `Semigroup.strongConeSubsemigroup_def`, `Semigroup.mem_strongConeSubsemigroup_iff`, `Semigroup.isBand_strongConeSubsemigroup`, `Semigroup.isNormalBand_strongConeSubsemigroup`, `Semigroup.strongConeLeftIdealObj`, `Semigroup.strongConeLeftIdealCatNormalCatIso`, `Semigroup.exists_normalBand_normalCatIso_leftIdealCat_iff`.
- `Semigroup.leftIdealCat_twoLevelNormalBand_sc_witnesses`, `Semigroup.exists_not_isStrongCone_twoLevelNormalBand`, `Semigroup.not_hasUniqueIso_nonemptySubCat_fin_three`, `Semigroup.not_hasUniqueRetraction_nonemptySubCat_fin_three`.

**Sources**: [Nambooripad 1979](https://doi.org/10.1090/memo/0224), *Structure of regular semigroups. I*; [Higgins 1992](https://doi.org/10.1093/oso/9780198535775.001.0001), *Techniques of Semigroup Theory*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*


### Semilattice Decompositions and Strong Semilattices of Semigroups

`PaperLib.GroupTheory.Semigroup.StrongSemilattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/StrongSemilattice.lean) · 91 public theorems · 23 definitions · 900 lines

Semilattice decompositions and strong semilattices of semigroups $\mathcal{S}(Y; S_\alpha; \phi_{\alpha,\beta})$ over an arbitrary meet-semilattice $Y$:

1. `Semigroup.InfSemigroup`: commutative idempotent inverse semigroup on $Y$ ($a * b = a \sqcap b$).
2. `Semigroup.SemilatticeDecomp` and `Semigroup.IsSemilatticePartition`: homomorphic semilattice decompositions, fibers, fullness, and equivalence with semilattice partitions.
3. `Semigroup.StrongSemilatticeBundle` and `Semigroup.StrongSemilattice`: functorial connecting homomorphisms, restriction to invariant subsemigroups, total semigroup structure, fiber embeddings, idempotents, and `InverseSemigroup` + Green's $\mathcal{R}/\mathcal{L}/\mathcal{H}$ characterizations when fibers are inverse semigroups.
4. `Semigroup.SemilatticeDecomp.IsMonoidDecomp`: automatic strongness when every fiber has a two-sided identity and the set of fiber identities is closed under multiplication.
5. `[Nontrivial]` positive, negative, and sharpness witnesses on `Bool`, `Multiplicative ℤ`, `InverseSemigroup.PartialPerm ℕ`, and `Option ℤ`.

**Main declarations**

- `Semigroup.InfSemigroup`, `Semigroup.InfSemigroup.instCommSemigroup`, `Semigroup.InfSemigroup.instInverseSemigroup`.
- `Semigroup.SemilatticeDecomp`, `Semigroup.SemilatticeDecomp.fiber`, `Semigroup.SemilatticeDecomp.IsFull`, `Semigroup.IsSemilatticePartition`, `Semigroup.SemilatticeDecomp.ofPartition`, `Semigroup.SemilatticeDecomp.isSemilatticePartition_fiber`.
- `Semigroup.StrongSemilatticeBundle`, `Semigroup.StrongSemilatticeBundle.restrict`, `Semigroup.StrongSemilatticeBundle.const`, `Semigroup.StrongSemilattice`, `Semigroup.StrongSemilattice.instSemigroup`, `Semigroup.StrongSemilattice.of`, `Semigroup.StrongSemilattice.semilatticeDecomp`, `Semigroup.StrongSemilattice.isIdempotentElem_iff`, `Semigroup.StrongSemilattice.instInverseSemigroup`, `Semigroup.StrongSemilattice.greenR_iff`, `Semigroup.StrongSemilattice.greenL_iff`, `Semigroup.StrongSemilattice.greenH_iff`.
- `Semigroup.SemilatticeDecomp.IsFiberId`, `Semigroup.SemilatticeDecomp.IsMonoidDecomp`, `Semigroup.SemilatticeDecomp.IsMonoidDecomp.id`, `Semigroup.SemilatticeDecomp.IsMonoidDecomp.idSubsemigroup`, `Semigroup.SemilatticeDecomp.IsMonoidDecomp.idMulEquivInfSemigroup`, `Semigroup.SemilatticeDecomp.IsMonoidDecomp.mul_id_comm`, `Semigroup.SemilatticeDecomp.IsMonoidDecomp.fiberMonoid`, `Semigroup.SemilatticeDecomp.IsMonoidDecomp.connectingMap`, `Semigroup.SemilatticeDecomp.IsMonoidDecomp.strongBundle`, `Semigroup.SemilatticeDecomp.IsMonoidDecomp.mulEquivStrongSemilattice`, `Semigroup.IsSemilatticePartition.isMonoidDecomp_ofPartition`.

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Clifford & Preston 1961](https://doi.org/10.1090/surv/007.1), *The Algebraic Theory of Semigroups, Volume I*; [Reilly 1990](https://doi.org/10.1007/978-1-4899-2608-1_24), *Completely Regular Semigroups*; [Putcha 1973](https://doi.org/10.1007/bf02389104), *Semilattice decompositions of semigroups*


### Subdirect Products and Isomorphism-Class Countability of Semigroups

`PaperLib.GroupTheory.Semigroup.Subdirect` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/Subdirect.lean) · 76 public theorems · 7 definitions · 836 lines

This module develops foundational theory for binary subdirect products of magmas and semigroups (`Subsemigroup.IsSubdirectProduct`), countability of collections of finitely generated subsemigroups in countable ambient magmas (`Subsemigroup.countable_of_forall_isMulFG`), and the subsemigroup isomorphism setoid (`Subsemigroup.isoSetoid` and `Subsemigroup.isoSetoidOn`) together with characterizations and injective-homomorphism transfer for countability up to multiplicative isomorphism.

**Main declarations**

- `Subsemigroup.IsSubdirectProduct`, `Subsemigroup.isSubdirectProduct_def`, `Subsemigroup.isSubdirectProduct_iff`, `Subsemigroup.isSubdirectProduct_iff_forall_exists`, `Subsemigroup.isSubdirectProduct_iff_surjective`, `Subsemigroup.IsSubdirectProduct.exists_snd`, `Subsemigroup.IsSubdirectProduct.exists_fst`, `Subsemigroup.isSubdirectProduct_top`, `Subsemigroup.isSubdirectProduct_prod_iff`, `Subsemigroup.isSubdirectProduct_srange_prod_iff`, `Subsemigroup.isSubdirectProduct_diag`, `Subsemigroup.IsSubdirectProduct.swap`, `Subsemigroup.IsSubdirectProduct.map_mulEquiv_prodCongr`: subdirect products of binary magma and monoid products, characterizations, and structural closure properties.
- `Subsemigroup.setOf_isMulFG_eq_range_closure`, `Subsemigroup.countable_setOf_isMulFG`, `Subsemigroup.instCountableSubtypeIsMulFG`, `Subsemigroup.countable_of_forall_isMulFG`: countability of finitely generated subsemigroup families in countable ambient magmas.
- `Subsemigroup.isoSetoid`, `Subsemigroup.isoSetoid_def`, `Subsemigroup.isoSetoid_iff`, `Subsemigroup.isoSetoidOn`, `Subsemigroup.isoSetoidOn_def`, `Subsemigroup.isoSetoidOn_iff`, `Subsemigroup.countable_quotient_isoSetoidOn_of_countable`, `Subsemigroup.countable_quotient_isoSetoidOn_iff_exists_countable`, `Subsemigroup.not_countable_quotient_isoSetoidOn_of_pairwise`, `Subsemigroup.not_countable_quotient_isoSetoidOn_of_iso_imp_eq`, `Subsemigroup.quotientIsoSetoidOnUnivEquiv`, `Subsemigroup.countable_quotient_isoSetoid_iff_exists_countable`, `Subsemigroup.not_countable_quotient_isoSetoid_of_pairwise`, `Subsemigroup.quotientIsoSetoidMap`, `Subsemigroup.countable_quotient_isoSetoid_of_injective`, `Subsemigroup.not_countable_quotient_isoSetoid_of_map_of_pairwise`: subsemigroup isomorphism setoids, quotient countability criteria, and transfer along injective semigroup homomorphisms.
- `Subsemigroup.isSubdirectProduct_diag_multiplicative_int`, `Subsemigroup.not_isSubdirectProduct_bot_multiplicative_int`, `Subsemigroup.not_isSubdirectProduct_prod_closure_one_multiplicative_int`, `Subsemigroup.not_isoSetoid_bot_top_multiplicative_int`, `Subsemigroup.not_isoSetoid_closure_one_top_multiplicative_int`, `Subsemigroup.isoSetoid_top_even_multiplicative_int`: concrete `[Nontrivial]` witnesses.

**Sources**: [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*


### Subdirect Powers of Semigroups and Subdirect Power Type

`PaperLib.GroupTheory.Semigroup.SubdirectPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/SubdirectPower.lean) · 49 public theorems · 15 definitions · 763 lines

This module develops subdirect powers of semigroups, the diagonal copy, reduction of countable subdirect powers to `ℕ → S`, the subdirect power type invariant `PaperLib.Semigroup.sdpType`, and the proof that finite null semigroups and finite rectangular bands have subdirect power type `Cardinal.aleph0` (when nontrivial) and `1` (when subsingleton). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Semigroup.IsSubdirectPower`: predicate expressing that every coordinate projection of a subsemigroup `T ≤ (X → S)` is surjective onto `S`.
- `PaperLib.Semigroup.diagHom`, `PaperLib.Semigroup.diagSubsemigroup`, `PaperLib.Semigroup.diagMulEquiv`: the diagonal homomorphism `S →ₙ* (X → S)` and diagonal subsemigroup `Δ_S ≤ (X → S)`.
- `PaperLib.Semigroup.SubdirectPowerNat`, `PaperLib.Semigroup.subdirectIsoSetoid`, `PaperLib.Semigroup.SubdirectIsoClass`, `PaperLib.Semigroup.sdpType`: countable subdirect powers of `S` inside `ℕ → S`, their isomorphism classes, and the subdirect power type cardinal invariant `sdpType S`.
- `PaperLib.Semigroup.IsLeftZeroSemigroup.mulEquivOfEquiv`, `PaperLib.Semigroup.IsRightZeroSemigroup.mulEquivOfEquiv`: multiplicative equivalences induced by arbitrary bijections between left-zero or right-zero semigroups.

**Main results**

- `PaperLib.Semigroup.isSubdirectPower_diagSubsemigroup`, `PaperLib.Semigroup.countable_diagSubsemigroup`: the diagonal copy is always a subdirect power, and is countable whenever `S` is countable.
- `PaperLib.Semigroup.exists_mulEquiv_subdirectPower_nat_of_countable`: every countable subdirect power in `X → S` (`[Nonempty X]`) is isomorphic to a countable subdirect power in `ℕ → S`.
- `PaperLib.Semigroup.exists_subdirectIsoClass_of_isSubdirectPower`, `PaperLib.Semigroup.sdpType_le_continuum`, `PaperLib.Semigroup.sdpType_eq_continuum_of_inj`, `PaperLib.Semigroup.sdpType_mulEquiv_congr_lift`, `PaperLib.Semigroup.sdpType_mulEquiv_congr`, `PaperLib.Semigroup.sdpType_eq_one_of_subsingleton`, `PaperLib.Semigroup.aleph0_le_sdpType`: continuum upper bound for finite `S`, invariance under `MulEquiv`, value `1` for subsingletons, and `Cardinal.aleph0` lower bound for finite nontrivial semigroups.
- `PaperLib.Semigroup.IsNullSemigroup.nonempty_mulEquiv_of_nonempty_equiv`, `PaperLib.Semigroup.IsNullSemigroup.sdpType_le_aleph0`, `PaperLib.Semigroup.sdpType_eq_aleph0_of_isNullSemigroup`: classification and `sdpType = ℵ₀` for finite nontrivial null semigroups.
- `PaperLib.Semigroup.IsRectangularBand.nonempty_mulEquiv_of_equiv`, `PaperLib.Semigroup.IsRectangularBand.nonempty_mulEquiv_of_card_eq`, `PaperLib.Semigroup.IsRectangularBand.subsemigroup`, `PaperLib.Semigroup.IsRectangularBand.pi`, `PaperLib.Semigroup.IsRectangularBand.sdpType_le_aleph0`, `PaperLib.Semigroup.sdpType_eq_aleph0_of_isRectangularBand`: factor-cardinality isomorphism classification, closure under subsemigroups and direct powers, and `sdpType = ℵ₀` for finite nontrivial rectangular bands.

**Literature-linked results**

- *theorem, close match* — Classical closure, diagonal embedding, and isomorphism classification results for subdirect powers, null semigroups, left/right-zero semigroups, and rectangular bands. (12 declarations; Burris & Sankappanavar 1981; Howie 1995)

**Sources**: [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*


### Reidemeister–Schreier Rewriting for Maximal Subgroups of Presented Semigroups

`PaperLib.GroupTheory.Semigroup.SubgroupPresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/SubgroupPresentation.lean) · 27 public theorems · 13 definitions · 977 lines

This module formalizes **Ruškuc's Reidemeister–Schreier rewriting theorem** for maximal subgroups $H_{e_0}$ of positively presented semigroups $S = \langle X \mid R \rangle$ (`PresentedSemigroup R`):

1. **Partial right action (`Semigroup.ruskucAct`)**: right multiplication by $S^1$ on an indexing `rep : J → S` of the $\mathcal{L}$-classes within $R_{e_0}$.
2. **Schreier systems and inverse representatives (`PresentedSemigroup.IsSchreierSystem`, `PresentedSemigroup.IsSchreierInv`, `PresentedSemigroup.exists_isSchreierInv`)**: prefix-closed words $r_j \in X^*$ reaching each $j \in J$ from $j_0$, with return words $r'_j$.
3. **Rewriting alphabet, map, and relators (`PresentedSemigroup.RuskucGen`, `PresentedSemigroup.ruskucRewrite`, `PresentedSemigroup.ruskucRels`)**: generators $[j, x]$, inductive word rewriting $\phi(j, w)$, and Schreier-tree and rewritten semigroup relators.
4. **Isomorphism theorem (`PresentedSemigroup.maximalSubgroupMulEquivRuskuc`)**: `IdempotentPoset.MaximalSubgroup e₀ ≃* PresentedGroup (ruskucRels ...)`.

**Main declarations**

- `Semigroup.ruskucAct`, `Semigroup.ruskucAct_one`, `Semigroup.ruskucAct_mul`.
- `PresentedSemigroup.evalWord`, `PresentedSemigroup.IsSchreierSystem`, `PresentedSemigroup.IsSchreierInv`, `PresentedSemigroup.exists_isSchreierInv`.
- `PresentedSemigroup.RuskucGen`, `PresentedSemigroup.ruskucRewrite`, `PresentedSemigroup.ruskucRewrite_mul`, `PresentedSemigroup.ruskucRels`.
- `PresentedSemigroup.maximalSubgroupMulEquivRuskuc`, `PresentedSemigroup.maximalSubgroupMulEquivRuskuc_symm_apply_of`, `PresentedSemigroup.maximalSubgroupMulEquivRuskuc_apply_mk`.

**Sources**: [Ruškuc 1999](https://doi.org/10.1006/jabr.1999.7930), *Presentations for Subgroups of Monoids*; [Higgins 1992](https://doi.org/10.1093/oso/9780198535775.001.0001), *Techniques of Semigroup Theory*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*


### Surjective Transformation Monoids, Minimal Ideals, and Semigroup Kernels

`PaperLib.GroupTheory.Semigroup.SurjectiveTransformation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/SurjectiveTransformation.lean) · 54 public theorems · 7 definitions · 1,179 lines

This module develops two general pieces of semigroup infrastructure on canonical carriers:

1. **Semigroup kernels (`Semigroup.kernel`) and minimal-ideal equivalence**: bridge `Semigroup.isIdeal_iff_nonempty_and_isTwoSidedIdeal` connecting `PaperLib.Combinatorics.CentralSet.IdealKernel`'s `Semigroup.IsIdeal` with `Semigroup.IsTwoSidedIdeal`, the intersection `Semigroup.kernel`, characterization `Semigroup.isMinimalIdeal_iff_eq_kernel`, and invariance across `MulEquiv` and `MulOpposite`.
2. **The surjective transformation monoid `Semigroup.surjectiveEndOp X` ($\Omega(X)$)**: realized as a submonoid of `(Function.End X)ᵐᵒᵖ` with diagram-order composition `((α * β).1.unop) x = β.1.unop (α.1.unop x)`, units characterization as bijections, characterization of von Neumann regularity (`Semigroup.isVonNeumannRegularElem_surjectiveEndOp_iff` and `Semigroup.isRegular_surjectiveEndOp_iff_finite`), and `Semigroup.IsIndexedPartition` for $X$-indexed partitions.
3. **Konieczny's Green's relations on `Semigroup.surjectiveEndOp X`**: exact fiber-cardinality and kernel characterizations of $\le_{\mathcal{L}}$, $\mathcal{L}$, $\le_{\mathcal{R}}$, $\mathcal{R}$, $\mathcal{H}$, $\mathcal{D}$, $\le_{\mathcal{J}}$, and $\mathcal{J}$, together with the finiteness dichotomy `(∀ α β, GreenD α β ↔ GreenJ α β) ↔ Finite X`.
4. **Non-full fibers, ideals, and kernel of `Semigroup.surjectiveEndOp X`**: the non-full fiber set `Semigroup.nonFullFiberSet` ($N(\alpha)$) and cardinal count `Semigroup.nonFullFiberCard` ($n(\alpha)$), the sub-multiplicativity bound `n(α * β) ≤ min (n α) (n β)`, ideal generation via indexed partitions, and Konieczny's kernel theorem `K(surjectiveEndOp X) = {α | nonFullFiberCard α.1.unop = 0}` when `Infinite X`.

**Main declarations**

- `Semigroup.isIdeal_iff_nonempty_and_isTwoSidedIdeal`, `Semigroup.kernel`, `Semigroup.mem_kernel_iff`, `Semigroup.kernel_eq_of_isMinimalIdeal`, `Semigroup.isMinimalIdeal_kernel_of_nonempty`, `Semigroup.isMinimalIdeal_iff_eq_kernel`, `MulEquiv.image_kernel`, `MulEquiv.isMinimalIdeal_image_iff`, `Semigroup.isMinimalIdeal_op_iff`: semigroup kernels and minimal two-sided ideals.
- `Semigroup.surjectiveEndOp`, `Semigroup.mem_surjectiveEndOp_iff`, `Semigroup.mkSurjectiveEndOp`, `Semigroup.isUnit_surjectiveEndOp_iff_bijective`, `Semigroup.isVonNeumannRegularElem_surjectiveEndOp_iff`, `Semigroup.isRegular_surjectiveEndOp_iff_finite`: the surjective transformation monoid and its units and regularity.
- `Semigroup.IsIndexedPartition`, `Semigroup.IsIndexedPartition.surjective_selector`, `Semigroup.surjectiveEndOp_greenLLE_iff`, `Semigroup.surjectiveEndOp_greenL_iff`, `Semigroup.surjectiveEndOp_greenRLE_iff`, `Semigroup.surjectiveEndOp_greenR_iff`, `Semigroup.surjectiveEndOp_greenH_iff`, `Semigroup.surjectiveEndOp_greenD_iff`, `Semigroup.surjectiveEndOp_greenJLE_iff`, `Semigroup.surjectiveEndOp_greenJ_iff`, `Semigroup.surjectiveEndOp_greenD_iff_greenJ_iff_finite`: Konieczny's Green's relations on $\Omega(X)$.
- `Semigroup.nonFullFiberSet`, `Semigroup.nonFullFiberCard`, `Semigroup.nonFullFiberCard_comp_le_min`, `Semigroup.surjectiveEndOp.idealGen`, `Semigroup.surjectiveEndOp.isTwoSidedIdeal_iff`, `Semigroup.surjectiveEndOp.isMinimalIdeal_nonFullFiberCard_eq_zero`, `Semigroup.surjectiveEndOp.kernel_eq`: non-full fibers, ideal classification, and kernel of $\Omega(X)$, plus concrete `[Nontrivial]` witnesses on `ℕ`.

**Sources**: [Ganyushkin & Mazorchuk 2008](https://doi.org/10.1007/978-1-84800-281-4), *Classical Finite Transformation Semigroups*; [Clifford & Preston 1961](https://doi.org/10.1090/surv/007.1), *The Algebraic Theory of Semigroups, Volume I*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*


### Moore's Two-Generator Presentation and Generating Rank of the Symmetric Group

`PaperLib.GroupTheory.Semigroup.SymmetricPresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/SymmetricPresentation.lean) · 16 public theorems · 10 definitions · 764 lines

This module formalizes **Moore's 1897 two-generator presentation** of the symmetric group `(Equiv.Perm (Fin n))ᵐᵒᵖ` for `3 ≤ n` (in left-to-right composition order) and determines the exact monoid and semigroup generating ranks of `Equiv.Perm (Fin n)` and `(Equiv.Perm (Fin n))ᵐᵒᵖ`:

1. **Moore's generators and defining relations (`Equiv.Perm.mooreEval`, `Equiv.Perm.MooreRel`)**: the transposition `a₀ = op (0 1)` and `n`-cycle `b₀ = op (finRotate n)` subject to `a^2 = 1`, `b^n = 1`, `(ba)^{n-1} = 1`, `(a b^{n-1} a b)^3 = 1`, and `(a b^{n-j} a b^j)^2 = 1` for `2 ≤ j ≤ n - 2`.
2. **Presentation theorem (`Equiv.Perm.isPresentation_mooreEval`, `Equiv.Perm.mooreMulEquiv`)**: using `TauCeti.permCoxeterSystem n`, we prove `Monoid.IsPresentation` and construct the canonical monoid isomorphism `PresentedMonoid (MooreRel n) ≃* (Equiv.Perm (Fin n))ᵐᵒᵖ` for all `3 ≤ n`.
3. **Generating rank (`Equiv.Perm.monoidRank_perm_op`, `Equiv.Perm.semigroupRank_perm_op`)**: combining the 2-generator Moore presentation with non-commutativity for `3 ≤ n`, we prove `Monoid.rank (Equiv.Perm (Fin n))ᵐᵒᵖ = 2` and `Semigroup.rank (Equiv.Perm (Fin n))ᵐᵒᵖ = 2` (and likewise for `Equiv.Perm (Fin n)`), contrasted with the degree-2 sharpness witness `Equiv.Perm.monoidRank_perm_fin2`.

**Main declarations**

- `Equiv.Perm.mooreEval`, `Equiv.Perm.mooreEval_def`, `Equiv.Perm.mooreEval_zero`, `Equiv.Perm.mooreEval_one`, `Equiv.Perm.MooreRel`.
- `Equiv.Perm.isPresentation_mooreEval`, `Equiv.Perm.mooreMulEquiv`, `Equiv.Perm.mooreMulEquiv_of`, `Equiv.Perm.mooreMulEquiv_mk`, `Equiv.Perm.mooreMulEquiv_symm_apply_of`, `Equiv.Perm.surjective_lift_mooreEval`, `Equiv.Perm.lift_mooreEval_eq_iff`.
- `Equiv.Perm.exists_not_commute_perm_op`, `Equiv.Perm.monoidRank_perm_op`, `Equiv.Perm.semigroupRank_perm_op`, `Equiv.Perm.monoidRank_perm`, `Equiv.Perm.semigroupRank_perm`, `Equiv.Perm.nontrivial_presentedMonoid_mooreRel`, `Equiv.Perm.monoidRank_perm_fin2`.

**Sources**: [Moore 1896](https://doi.org/10.1112/plms/s1-28.1.357), *Concerning the Abstract Groups of Order k! and ½k! Holohedrically Isomorphic with the Symmetric and the Alternating Substitution-Groups on k Letters*; [Ganyushkin & Mazorchuk 2008](https://doi.org/10.1007/978-1-84800-281-4), *Classical Finite Transformation Semigroups*


### Trace Monoids, Rigid Words, Free Subsemigroup Pairs, and Trace Semigroups

`PaperLib.GroupTheory.Semigroup.TraceMonoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/TraceMonoid.lean) · 86 public theorems · 22 definitions · 717 lines

General theory of **trace monoids** (free partially commutative monoids) and **trace semigroups** associated to a simple graph `Γ : SimpleGraph V`, built canonically over `PresentedMonoid`, `PaperLib.FreeMonoid.ThueEquiv`, `PresentedSemigroup`, `Subsemigroup`, and `Monoid.IsFreeSubsemigroupPair`.

**Main declarations**

- `SimpleGraph.traceRel`, `SimpleGraph.traceRel_symm`, `SimpleGraph.rewriteStep_traceRel_symm`, `SimpleGraph.thueEquiv_traceRel_iff_rewritesTo`.
- `SimpleGraph.TraceMonoid`, `SimpleGraph.TraceMonoid.mk`, `SimpleGraph.TraceMonoid.of`, `SimpleGraph.TraceMonoid.lift`, `SimpleGraph.TraceMonoid.liftEquiv`, `SimpleGraph.TraceMonoid.mk_eq_mk_iff_thueEquiv`, `SimpleGraph.TraceMonoid.lengthHom`, `SimpleGraph.TraceMonoid.length`, `SimpleGraph.TraceMonoid.length_eq_zero_iff`, `SimpleGraph.TraceMonoid.countHom`, `SimpleGraph.TraceMonoid.count`, `SimpleGraph.TraceMonoid.of_injective`, `SimpleGraph.TraceMonoid.mulOppositeEquiv`, `SimpleGraph.TraceMonoid.commute_of_iff`.
- `SimpleGraph.IsTraceRigidWord`, `SimpleGraph.not_rewriteStep_of_isTraceRigidWord`, `SimpleGraph.not_rewriteStep_to_of_isTraceRigidWord`, `SimpleGraph.isTraceRigidWord_iff_isRewriteIrreducible`, `SimpleGraph.eq_of_mk_eq_of_isTraceRigidWord`, `SimpleGraph.TraceMonoid.isFreeSubsemigroupPair_of_not_adj`, `SimpleGraph.TraceMonoid.mulEquivFreeMonoidBot`, `SimpleGraph.TraceMonoid.commMonoidTop`.
- `SimpleGraph.TraceMonoid.nonemptySubsemigroup`, `SimpleGraph.traceSemigroupRel`, `SimpleGraph.TraceSemigroup`, `SimpleGraph.TraceSemigroup.mulEquivNonemptySubsemigroup`.

**Sources**: [Cartier & Foata 1969](https://doi.org/10.1007/bfb0079468), *Problèmes combinatoires de commutation et réarrangements*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*


### Cycle Compression and Label-1 Triviality in $G(T_{\mathrm{lex}})$

`PaperLib.GroupTheory.Semigroup.TransformationCycleCompression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/TransformationCycleCompression.lean) · 24 public theorems · 8 definitions · 1,437 lines

This module establishes the elementary LR and UD singular-square point shifts in the opposite full transformation monoid $((\mathrm{End}(\mathrm{Fin}\ n))^{\mathrm{op}})$, proves label-1 triviality (`Semigroup.tlexOf_eq_one_of_transLabel_eq_one`, `\label{la:GRtransl}` part 1), introduces Coxeter and canonical cycle idempotents (`Semigroup.IsCoxeterIdem`, `Semigroup.coxeterIdem`, `Semigroup.cycleIdem`), and proves gap compression onto canonical cycle idempotents (`Semigroup.tlexOf_eq_cycleIdem`).

**Main declarations**

- `Semigroup.tlexOf_eq_one_of_transLabel_eq_one`: label-1 triviality in `TLexGroup` (`la:GRtransl` part 1).
- `Semigroup.IsCoxeterIdem`, `Semigroup.isCoxeterIdem_def`, `Semigroup.isCoxeterIdem_iff`: Coxeter idempotents whose permutation label is an adjacent transposition.
- `Semigroup.coxeterIdem`, `Semigroup.transLabel_coxeterIdem`, `Semigroup.cycleIdem`, `Semigroup.tlexOf_eq_cycleIdem`: canonical cycle and Coxeter idempotents and gap compression.

**Sources**: [Gray & Ruškuc 2011](https://doi.org/10.1007/s11856-011-0154-x), *On maximal subgroups of free idempotent generated semigroups*; [Ganyushkin & Mazorchuk 2008](https://doi.org/10.1007/978-1-84800-281-4), *Classical Finite Transformation Semigroups*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*


### Spanning-Tree Presentation of Free Idempotent-Generated Transformation Semigroups

`PaperLib.GroupTheory.Semigroup.TransformationFreeIdempotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/TransformationFreeIdempotent.lean) · 47 public theorems · 24 definitions · 1,476 lines

This module formalizes the Gray–Ruškuc lexicographic spanning-tree presentation for maximal subgroups of rank-$r$ idempotents in the free idempotent-generated semigroup of the opposite full transformation monoid $((\mathrm{End}(\mathrm{Fin}\ n))^{\mathrm{op}})$, constructs the label homomorphism into $S_r$, and proves that convex-kernel idempotents vanish in the presentation.

**Main declarations**

- `Semigroup.TransRankIdem`, `Semigroup.TransRankIdem.kerSetoid`, `Semigroup.TransRankIdem.imgFinset`, `Semigroup.TransRankIdem.minFinset`, `Semigroup.mkTransIdem`, `Semigroup.transLabel`: rank-$r$ idempotent transformations on `Fin n` and their block-minimum-to-image label permutations in `Equiv.Perm (Fin r)`.
- `Semigroup.tlexPartIdem`, `Semigroup.tlexSubIdem`, `Semigroup.tlexEdges`, `Semigroup.TLexVertex`, `Semigroup.tlexGraph`, `Semigroup.tlexGraph_isTree`: the lexicographic spanning tree $T_{\mathrm{lex}}$ on $r$-partitions and $r$-subsets for $1 \le r \le n$.
- `Semigroup.tlexRels`, `Semigroup.TLexGroup`, `Semigroup.tlexOf`, `Semigroup.tlexToPerm`: the singular-square presentation $G(T_{\mathrm{lex}})$ and label homomorphism into $S_r$.
- `Semigroup.IsConvexKer`, `Semigroup.tlexOf_eq_one_of_isConvexKer`: order-convex kernel partitions and triviality of their generators in `TLexGroup`.

**Sources**: [Gray & Ruškuc 2011](https://doi.org/10.1007/s11856-011-0154-x), *On maximal subgroups of free idempotent generated semigroups*; [Nambooripad 1979](https://doi.org/10.1090/memo/0224), *Structure of regular semigroups. I*; [Ganyushkin & Mazorchuk 2008](https://doi.org/10.1007/978-1-84800-281-4), *Classical Finite Transformation Semigroups*; [Higgins 1992](https://doi.org/10.1093/oso/9780198535775.001.0001), *Techniques of Semigroup Theory*


### Green's Relations and Regularity for Transformation and Linear Endomorphism Monoids

`PaperLib.GroupTheory.Semigroup.TransformationGreen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/TransformationGreen.lean) · 32 public theorems · 10 definitions · 583 lines

This module develops the Clifford–Preston characterization of Green's relations, units, and von Neumann regularity for full and singular transformation semigroups and linear endomorphism monoids, realized via `MulOpposite` so that multiplication follows diagram order `((op α * op β).unop) x = β (α x)`:

1. **Full transformation monoid `(Function.End X)ᵐᵒᵖ`**: regularity (`isRegular_endOp`), Green's $\mathcal{L}$-preorder and $\mathcal{L}$-equivalence via ranges (`endOp_greenLLE_iff_range_subset`, `endOp_greenL_iff_range_eq`), Green's $\mathcal{R}$-preorder and $\mathcal{R}$-equivalence via kernel setoids and `KernelPartitionOrder` (`endOp_greenRLE_iff_ker_le`, `endOp_greenR_iff_ker_eq`), units as bijections (`isUnit_endOp_iff_bijective`), and the finite singular subsemigroup (`singularEndOp`, `isRegular_singularEndOp`).
2. **Linear endomorphism monoid `(Module.End K V)ᵐᵒᵖ`**: regularity over any division ring `K` via `Submodule.exists_isCompl` (`isRegular_moduleEndOp`), Green's $\mathcal{L}$-relation via ranges (`moduleEndOp_greenLLE_iff_range_le`, `moduleEndOp_greenL_iff_range_eq`), Green's $\mathcal{R}$-relation via kernels (`moduleEndOp_greenRLE_iff_ker_le`, `moduleEndOp_greenR_iff_ker_eq`), units as bijective linear endomorphisms (`isUnit_moduleEndOp_iff_bijective`), and the finite-dimensional singular subsemigroup (`singularModuleEndOp`, `isRegular_singularModuleEndOp`).
3. **Concrete `[Nontrivial]` separation witnesses**: explicit witnesses separating `GreenL` and `GreenR` on `(Function.End (Fin 2))ᵐᵒᵖ`, `singularEndOp (Fin 2)`, and `(Module.End ℝ (Fin 2 → ℝ))ᵐᵒᵖ`.

**Main declarations**

- `Semigroup.KernelPartitionOrder`, `Semigroup.toKernelPartitionOrder`, `Semigroup.kernelPartitionOrderIso`: dual-refinement order on equivalence relations and partitions.
- `Semigroup.isRegular_endOp`, `Semigroup.endOp_greenLLE_iff_range_subset`, `Semigroup.endOp_greenL_iff_range_eq`, `Semigroup.endOp_greenRLE_iff_ker_le`, `Semigroup.endOp_greenRLE_iff_toKernelPartitionOrder_le`, `Semigroup.endOp_greenR_iff_ker_eq`, `Semigroup.endOp_greenH_iff`, `Semigroup.isUnit_endOp_iff_bijective`: Green's relations, regularity, and units in `(Function.End X)ᵐᵒᵖ`.
- `Semigroup.singularEndOp`, `Semigroup.mem_singularEndOp_iff`, `Semigroup.mem_singularEndOp_iff_not_bijective`, `Semigroup.isRegular_singularEndOp`: the singular transformation semigroup on a finite type and its regularity.
- `Semigroup.isRegular_moduleEndOp`, `Semigroup.moduleEndOp_greenLLE_iff_range_le`, `Semigroup.moduleEndOp_greenL_iff_range_eq`, `Semigroup.moduleEndOp_greenRLE_iff_ker_le`, `Semigroup.moduleEndOp_greenR_iff_ker_eq`, `Semigroup.moduleEndOp_greenH_iff`, `Semigroup.isUnit_moduleEndOp_iff_bijective`: Green's relations, regularity, and units in `(Module.End K V)ᵐᵒᵖ`.
- `Semigroup.singularModuleEndOp`, `Semigroup.mem_singularModuleEndOp_iff`, `Semigroup.mem_singularModuleEndOp_iff_not_bijective`, `Semigroup.isRegular_singularModuleEndOp`: the singular linear endomorphism semigroup in finite dimension and its regularity.
- `Semigroup.nontrivial_singularEndOp_fin2`, `Semigroup.exists_greenR_and_not_greenL_endOp_fin2`, `Semigroup.exists_greenR_and_not_greenL_singularEndOp_fin2`, `Semigroup.exists_greenR_and_not_greenL_moduleEndOp_fin2`, `Semigroup.exists_greenL_and_not_greenR_moduleEndOp_fin2`: `[Nontrivial]` separation witnesses.

**Sources**: [Clifford & Preston 1961](https://doi.org/10.1090/surv/007.1), *The Algebraic Theory of Semigroups, Volume I*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Ganyushkin & Mazorchuk 2008](https://doi.org/10.1007/978-1-84800-281-4), *Classical Finite Transformation Semigroups*; [Green 1951](https://doi.org/10.2307/1969317), *On the Structure of Semigroups*


### Maximal Subgroup Isomorphism $G(T_{\mathrm{lex}}) \simeq^* S_r$ and Label Reductions

`PaperLib.GroupTheory.Semigroup.TransformationMaximalSubgroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/TransformationMaximalSubgroup.lean) · 11 public theorems · 10 definitions · 1,397 lines

This module completes the Gray–Ruškuc analysis of the spanning-tree presentation `TLexGroup n r hr` for the maximal subgroup of rank-$r$ idempotents in the free idempotent-generated semigroup of the opposite full transformation monoid $((\mathrm{End}(\mathrm{Fin}\ n))^{\mathrm{op}})$. Using explicit LR singular-square moves, the Coxeter presentation `TauCeti.permCoxeterSystem`, and cycle compression from `PaperLib.GroupTheory.Semigroup.TransformationCycleCompression`, we establish the group isomorphism `TLexGroup n r hr ≃* Equiv.Perm (Fin r)` for $1 \le r \le n - 2$ together with the associated label-reduction consequences.

**Main definitions**

- `PaperLib.Semigroup.permToTlex`: Coxeter lift `Equiv.Perm (Fin r) →* TLexGroup n r hr` sending each adjacent transposition to its canonical Coxeter idempotent generator.
- `PaperLib.Semigroup.tlexGroupMulEquivPerm`: canonical group isomorphism `TLexGroup n r hr ≃* Equiv.Perm (Fin r)` for `1 ≤ r` and `r + 2 ≤ n`.

**Main results**

- `PaperLib.Semigroup.tlexOf_coxeterIdem_sq`, `PaperLib.Semigroup.tlexOf_coxeterIdem_comm`, `PaperLib.Semigroup.tlexOf_coxeterIdem_braid`: Coxeter involution, distant commutation, and braid relations for the adjacent transposition idempotents in `TLexGroup n r hr`.
- `PaperLib.Semigroup.permToTlex_transposition`, `PaperLib.Semigroup.tlexToPerm_comp_permToTlex`, `PaperLib.Semigroup.permToTlex_comp_tlexToPerm`: evaluation and mutual-inverse identities for `permToTlex` and `tlexToPerm`.
- `PaperLib.Semigroup.tlexOf_eq_of_transLabel_eq`, `PaperLib.Semigroup.tlexOf_sq_eq_one_of_isCoxeterIdem`, `PaperLib.Semigroup.exists_prod_coxeter_tlexOf`: label equality, involution of arbitrary Coxeter idempotents, and nonempty Coxeter-word factorization in `TLexGroup n r hr`.

**Sources**: [Gray & Ruškuc 2011](https://doi.org/10.1007/s11856-011-0154-x), *On maximal subgroups of free idempotent generated semigroups*; [Ganyushkin & Mazorchuk 2008](https://doi.org/10.1007/978-1-84800-281-4), *Classical Finite Transformation Semigroups*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*


### Transformation Semigroups, Covering Relations, and Iterated Wreath Products

`PaperLib.GroupTheory.Semigroup.TransformationSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/TransformationSemigroup.lean) · 29 public theorems · 13 definitions · 473 lines

This module develops right transformation semigroups, simulation coverings, faithful representations, and iterated wreath product classes on finite semigroups:

1. **Right transformation monoids (`Semigroup.EndRight X`)**: the opposite endomorphism monoid `(Function.End X)ᵐᵒᵖ` with multiplication `(f * g).unop x = g.unop (f.unop x)` and canonical right actions on `X`, subsemigroups, and submonoids.
2. **Faithfulness and regular representations**: `Semigroup.IsFaithfulRightAction`, faithfulness of `RightAction.withOne`, and the faithful regular embedding `Semigroup.toEndRightHom` into `EndRight (WithOne S)`.
3. **Transformation covering (`Semigroup.Covers`)**: simulation relations via surjective partial maps `φ : Y₀ → X`, reflexivity, transitivity, the wreath-product covering congruence `Semigroup.Covers.wreath`, and `Semigroup.Covers.to_divides` showing that a covering of a faithful transformation semigroup induces semigroup divisibility `Semigroup.Divides`.
4. **Iterated wreath products (`Semigroup.InIteratedWreath`)**: inductive closure of a base class of semigroups under finite `WreathProduct` extensions, direct-product closure, and transfer through `CoveredByIteratedWreath`.

**Main declarations**

- `Semigroup.EndRight`, `Semigroup.EndRight.rightAction`, `Semigroup.EndRight.subsemigroupRightAction`, `Semigroup.EndRight.submonoidRightAction`.
- `Semigroup.IsFaithfulRightAction`, `Semigroup.isFaithfulRightAction_withOne`, `Semigroup.toEndRightHom`, `Semigroup.toEndRightHom_injective`.
- `Semigroup.WreathProduct.rightAction`, `Semigroup.Covers`, `Semigroup.Covers.refl`, `Semigroup.Covers.trans`, `Semigroup.Covers.wreath`, `Semigroup.Covers.to_divides`.
- `Semigroup.InIteratedWreath`, `Semigroup.DividesIteratedWreath`, `Semigroup.CoveredByIteratedWreath`.

**Sources**: [Krohn & Rhodes 1965](https://doi.org/10.1090/s0002-9947-1965-0188316-1), *Algebraic Theory of Machines. I. Prime Decomposition Theorem for Finite Semigroups and Machines*; [Rhodes & Steinberg 2009](https://doi.org/10.1007/b104443), *The q-theory of Finite Semigroups*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*


### Translational Hulls of Semigroups and Inverse Semigroups

`PaperLib.GroupTheory.Semigroup.TranslationalHull` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/TranslationalHull.lean) · 51 public theorems · 12 definitions · 834 lines

This module develops bitranslations and the translational hull $\Omega(S)$ of an arbitrary semigroup $S$, together with the inverse monoid structure and bioperator calculus of $\Omega(S)$ when $S$ is an inverse semigroup, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Bitranslations and translational hull (`PaperLib.Semigroup.TranslationalHull`)**: pairs of maps $\omega = (\lambda, \rho)$ on $S$ (written $\omega s = \lambda(s)$ and $s \omega = \rho(s)$) satisfying left-translation compatibility $\omega(s t) = (\omega s) t$, right-translation compatibility $(s t)\omega = s(t\omega)$, and the linking condition $s(\omega t) = (s\omega) t$.
2. **Monoid structure (`PaperLib.Semigroup.TranslationalHull.instMonoid`)**: composition $(\lambda_1, \rho_1)(\lambda_2, \rho_2) = (\lambda_1 \circ \lambda_2, \rho_2 \circ \rho_1)$ making $\Omega(S)$ a monoid.
3. **Inner bitranslations (`PaperLib.Semigroup.innerBitranslation`, `PaperLib.Semigroup.innerBitranslationHom`, `PaperLib.Semigroup.innerBitranslations`)**: the canonical homomorphism $\pi : S \to \Omega(S)$ sending $s \mapsto (t \mapsto s t, t \mapsto t s)$, ideal absorption $\omega \pi_s = \pi_{\omega s}$ and $\pi_s \omega = \pi_{s \omega}$, and the two-sided ideal $\Pi(S) \subseteq \Omega(S)$.
4. **Inverse monoid structure on $\Omega(S)$ (`PaperLib.Semigroup.TranslationalHull.instInverseMonoid`)**: for any inverse semigroup $S$, $\Omega(S)$ is an inverse monoid with involution $\omega^*(s) = (s^* \omega)^*$ and $s \omega^* = (\omega s^*)^*$, satisfying:
- $\pi : S \to \Omega(S)$ is an injective homomorphism (so $S \simeq^* \Pi(S)$);
- the left and right component projections $\omega \mapsto \omega.\mathrm{left}$ and $\omega \mapsto \omega.\mathrm{right}$ are injective on $\Omega(S)$;
- $\omega e = e \omega \in E(S)$ for all $e \in E(S)$ and $\omega \in E(\Omega(S))$;
- $(\omega a)^* = a^* \omega^*$ and $(a \omega)^* = \omega^* a^*$ for all $a \in S$ and $\omega \in \Omega(S)$.
5. **Congruence-respecting bitranslations (`PaperLib.Semigroup.TranslationalHull.RespectsCon`, `PaperLib.Semigroup.TranslationalHull.respectsConSubmonoid`, `PaperLib.Semigroup.TranslationalHull.descend`, `PaperLib.Semigroup.TranslationalHull.descendHom`)**: the submonoid (and inverse submonoid when $S$ is inverse) $\Omega_\theta(S)$ of bitranslations respecting a congruence $\theta$, and the induced homomorphism $()^\downharpoonright : \Omega_\theta(S) \to \Omega(S/\theta)$.

**Main definitions**

- `PaperLib.Semigroup.TranslationalHull`: linked bitranslations forming the translational hull $\Omega(S)$ of a semigroup $S$.
- `PaperLib.Semigroup.innerBitranslation`, `PaperLib.Semigroup.innerBitranslationHom`, `PaperLib.Semigroup.innerBitranslations`: inner bitranslations $\pi_s$, the canonical homomorphism $\pi : S \to_{\mathrm{n}*} \Omega(S)$, and the ideal $\Pi(S)$.
- `PaperLib.Semigroup.TranslationalHull.instMonoid`, `PaperLib.Semigroup.TranslationalHull.instStar`, `PaperLib.Semigroup.TranslationalHull.instStarMul`, `PaperLib.Semigroup.TranslationalHull.instInverseSemigroup`, `PaperLib.Semigroup.TranslationalHull.instInverseMonoid`: monoid and inverse monoid structures on $\Omega(S)$.
- `PaperLib.Semigroup.TranslationalHull.innerInverseSubsemigroup`, `PaperLib.Semigroup.TranslationalHull.innerMulEquiv`: inverse subsemigroup $\Pi(S)$ and canonical isomorphism $S \simeq^* \Pi(S)$.
- `PaperLib.Semigroup.TranslationalHull.RespectsCon`, `PaperLib.Semigroup.TranslationalHull.respectsConSubmonoid`, `PaperLib.Semigroup.TranslationalHull.respectsConInverseSubsemigroup`, `PaperLib.Semigroup.TranslationalHull.descend`, `PaperLib.Semigroup.TranslationalHull.descendHom`, `PaperLib.Semigroup.TranslationalHull.descendInverseHom`: congruence-respecting bitranslations $\Omega_\theta(S)$ and descent homomorphisms to $\Omega(S/\theta)$.

**Main results**

- `PaperLib.Semigroup.TranslationalHull.left_mul_right`, `PaperLib.Semigroup.TranslationalHull.right_mul_left`, `PaperLib.Semigroup.TranslationalHull.linked`: bitranslation compatibility and linking laws.
- `PaperLib.Semigroup.TranslationalHull.mul_innerBitranslation`, `PaperLib.Semigroup.TranslationalHull.innerBitranslation_mul`, `PaperLib.Semigroup.TranslationalHull.mul_mem_innerBitranslations`, `PaperLib.Semigroup.TranslationalHull.mem_innerBitranslations_mul`: ideal absorption and two-sided ideal closure for $\Pi(S)$.
- `PaperLib.Semigroup.innerBitranslationHom_injective`, `PaperLib.Semigroup.TranslationalHull.left_injective`, `PaperLib.Semigroup.TranslationalHull.right_injective`: injectivity of $\pi$ and of both component projections for inverse semigroups.
- `PaperLib.Semigroup.TranslationalHull.star_left_eq`, `PaperLib.Semigroup.TranslationalHull.star_right_eq`, `PaperLib.Semigroup.TranslationalHull.idempotent_apply_comm`, `PaperLib.Semigroup.TranslationalHull.idempotent_apply_mem_idempotents`, `PaperLib.Semigroup.TranslationalHull.naturalLE_iff_forall_left_naturalLE`, `PaperLib.Semigroup.TranslationalHull.naturalLE_iff_forall_right_naturalLE`: bioperator star laws, idempotent commutation, and pointwise natural partial order characterizations.
- `PaperLib.Semigroup.TranslationalHull.respectsCon_one`, `PaperLib.Semigroup.TranslationalHull.RespectsCon.mul`, `PaperLib.Semigroup.TranslationalHull.RespectsCon.star`, `PaperLib.Semigroup.TranslationalHull.respectsCon_innerBitranslation`, `PaperLib.Semigroup.TranslationalHull.descend_innerBitranslation`: congruence-descent laws.
- `PaperLib.Semigroup.translationalHull_bicyclic_nontrivial`: nontriviality of $\Omega(\mathcal{B})$ on the bicyclic monoid.

**Sources**: [Clifford & Preston 1961](https://doi.org/10.1090/surv/007.1), *The Algebraic Theory of Semigroups, Volume I*; [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*


### The Twisted Partition Monoid

`PaperLib.GroupTheory.Semigroup.TwistedPartitionMonoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/TwistedPartitionMonoid.lean) · 36 public theorems · 18 definitions · 929 lines

Formalizes the $\mathbb{Z}$-twisted partition monoid $\mathcal{P}_X^\Phi$ (`Semigroup.TwistedPartition X`), the floating-component 2-cocycle `Semigroup.PartitionDiagram.floatingCount` ($\Phi(a, b)$), its monoid structure, regularity, Green's relations pullback, maximal subgroup isomorphisms onto `Multiplicative ℤ × Equiv.Perm (Fin e.val.rank)`, the biorder isomorphism `IdempotentPoset (PartitionDiagram X) ≃ IdempotentPoset (TwistedPartition X)`, the idempotent-generated submonoid characterization of $\mathcal{P}_n^\Phi$ ($n \ge 2$), and the resulting surjective homomorphisms from maximal subgroups of `FreeIdempotentSemigroup (PartitionDiagram (Fin n))` onto `Multiplicative ℤ × Equiv.Perm (Fin e₀.val.rank)`.

**Main declarations**

- `Semigroup.PartitionDiagram.IsFloatingClass`, `Semigroup.PartitionDiagram.floatingCount`: floating connected components of `prodGraphSetoid a b` and their count $\Phi(a, b) \in \mathbb{N}$.
- `Semigroup.PartitionDiagram.floatingCount_two_cocycle`, `Semigroup.PartitionDiagram.floatingCount_one_left`, `Semigroup.PartitionDiagram.floatingCount_one_right`, `Semigroup.PartitionDiagram.floatingCount_eq_of_greenL_greenR`: 2-cocycle identity, unit laws, and constancy on Green's $\mathcal{L}/\mathcal{R}$ pairs.
- `Semigroup.TwistedPartition`, `Semigroup.TwistedPartition.instMonoid`, `Semigroup.TwistedPartition.toPartitionHom`, `Semigroup.TwistedPartition.isIdempotentElem_iff`, `Semigroup.TwistedPartition.idemLift`, `Semigroup.TwistedPartition.isRegular`: the twisted partition monoid $\mathcal{P}_X^\Phi$, projection homomorphism, idempotent characterization, canonical lift $\bar{e} = (-\Phi(e, e), e)$, and regularity.
- `Semigroup.TwistedPartition.greenRLE_iff`, `Semigroup.TwistedPartition.greenLLE_iff`, `Semigroup.TwistedPartition.greenR_iff`, `Semigroup.TwistedPartition.greenL_iff`, `Semigroup.TwistedPartition.greenH_iff`, `Semigroup.TwistedPartition.greenD_iff`, `Semigroup.TwistedPartition.maximalSubgroupMulEquiv`: Green's relations pullback along `toPartitionHom` and maximal subgroup isomorphisms onto `Multiplicative ℤ × Equiv.Perm (Fin e.val.rank)`.
- `Semigroup.TwistedPartition.biorderEquiv`, `Semigroup.TwistedPartition.idempotentOrderIso`: biorder and Rees-order isomorphisms between `IdempotentPoset (PartitionDiagram X)` and `IdempotentPoset (TwistedPartition X)`.
- `Semigroup.TwistedPartition.exists_nontrivial_floating_witness_fin2`: `[Nontrivial]` non-vacuity witness on `Fin 2` (see `TwistedPartitionSurmorphism` for $\langle E(\mathcal{P}_n^\Phi)\rangle$ and surmorphisms).

**Sources**: [East 2011](https://doi.org/10.1016/j.jalgebra.2011.04.008), *Generators and relations for partition monoids and algebras*; [Halverson & Ram 2004](https://doi.org/10.1016/j.ejc.2004.06.005), *Partition algebras*; [East & Gray 2016](https://doi.org/10.1016/j.jcta.2016.09.001), *Diagram monoids and Graham–Houghton graphs: Idempotents and generating sets*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Steinberg 2016](https://doi.org/10.1007/978-3-319-43932-7), *Representation Theory of Finite Monoids*


### Idempotent-Generated Submonoid and Surmorphisms of $\mathcal{P}_n^\Phi$

`PaperLib.GroupTheory.Semigroup.TwistedPartitionSurmorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/TwistedPartitionSurmorphism.lean) · 6 public theorems · 7 definitions · 1,335 lines

Formalizes the idempotent-generated submonoid characterization $\langle E(\mathcal{P}_n^\Phi)\rangle = \{1\} \cup \{(i, a) : \mathrm{rank}(a) \le n - 1\}$ for $n \ge 2$ and the resulting surjective homomorphisms from the maximal subgroups of the free idempotent-generated semigroup $\mathrm{IG}(E(\mathcal{P}_n))$ onto $\mathbb{Z} \times \mathcal{S}_r$ for $r < n$.

**Main declarations**

- `Semigroup.TwistedPartition.subsemigroupClosure_idempotents_eq`: characterization of `<E(TwistedPartition (Fin n))>` for `2 ≤ n`.
- `Semigroup.TwistedPartition.igToTwistedHom`, `Semigroup.TwistedPartition.igMaximalSubgroupToProdPermHom`, `Semigroup.TwistedPartition.igMaximalSubgroupToProdPermHom_surjective`: canonical homomorphism from `FreeIdempotentSemigroup (PartitionDiagram (Fin n))` to `TwistedPartition (Fin n)` and surjectivity of the induced maximal-subgroup homomorphism onto `Multiplicative ℤ × Equiv.Perm (Fin e₀.val.rank)` when `e₀.val.rank ≤ n - 1`.
- `Semigroup.TwistedPartition.exists_nontrivial_surmorphism_fin3`: `[Nontrivial]` non-vacuity witness on `Fin 3` at rank 2.

**Sources**: [East 2011](https://doi.org/10.1016/j.jalgebra.2011.04.008), *Generators and relations for partition monoids and algebras*; [East & Gray 2016](https://doi.org/10.1016/j.jcta.2016.09.001), *Diagram monoids and Graham–Houghton graphs: Idempotents and generating sets*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Higgins 1992](https://doi.org/10.1093/oso/9780198535775.001.0001), *Techniques of Semigroup Theory*


### The Uniform Block Permutation Monoid $\mathcal{U}_X$

`PaperLib.GroupTheory.Semigroup.UniformBlockPerm.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/UniformBlockPerm/Basic.lean) · 100 public theorems · 15 definitions · 1,004 lines

Formalizes uniform partition diagrams (`Semigroup.PartitionDiagram.IsUniform`) and the uniform block permutation monoid $\mathcal{U}_X$ (`Semigroup.UniformBlockPerm X` and `Semigroup.uniformBlockPermSubmonoid X`) on an arbitrary type `X : Type u`, its regular $*$-semigroup and inverse semigroup structure, the symmetric group embedding `UniformBlockPerm.symEmb`, idempotent projections `UniformBlockPerm.idemSetoid` indexed by `Setoid X`, Properties (1)–(4) (idempotent multiplication, symmetric group conjugation, canonical factorization, and uniqueness of the cokernel factor), Green's relations ($\mathcal{R}$, $\mathcal{L}$, $\mathcal{H}$, $\mathcal{D}$, and $\mathcal{J}$), and `[Nontrivial]` witnesses on `Fin 3`.

**Main declarations**

- `Semigroup.PartitionDiagram.IsUniform`, `isUniform_def`, `isUniform_iff`, `isUniform_one`, `IsUniform.star`, `IsUniform.mul`, `isUniform_iff_quotient`, `isUniform_iff_natCard_eq`, `isUniform_iff_card_eq`, `dom_eq_univ_of_isUniform`, `codom_eq_univ_of_isUniform`, `rank_eq_natCard_quotient_ker_of_isUniform`.
- `Semigroup.uniformBlockPermSubmonoid`, `Semigroup.UniformBlockPerm`, `toDiagram_injective`, `Rel`, `ext_rel_iff`, `instInverseSemigroup`, `toDiagramHom`, `submonoidMulEquiv`.
- `Semigroup.UniformBlockPerm.symEmb`, `symEmb_rel_inl_inr`, `symEmb_injective`, `symEmb_star`, `isUnit_iff_mem_range_symEmb`, `unitsMulEquivPerm`.
- `Semigroup.UniformBlockPerm.ker`, `coker`, `idemSetoid`, `isIdempotentElem_iff_exists_idemSetoid`, `idemSetoid_mul_idemSetoid`, `symEmb_mul_idemSetoid_mul_symEmb_inv`, `idemSetoid_mul_symEmb`, `symEmb_mul_idemSetoid`, `exists_symEmb_mul_idemSetoid`, `exists_idemSetoid_mul_symEmb`, `coker_eq_of_symEmb_mul_idemSetoid_eq`.
- `Semigroup.UniformBlockPerm.greenR_iff`, `greenL_iff`, `greenH_iff`, `greenD_iff_greenJ`, `greenJ_iff_exists_symEmb`, `greenJ_iff_exists_perm_coker`, `greenJ_iff_exists_perm_ker`, `greenJ_iff_idemSetoid_eq`.
- `Semigroup.UniformBlockPerm.nontrivial_fin3`, `exists_not_comm_fin3`, `exists_not_isUnit_fin3`, `exists_not_greenJ_fin3`, `exists_greenJ_ne_fin3`.

**Sources**: [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Ganyushkin & Mazorchuk 2008](https://doi.org/10.1007/978-1-84800-281-4), *Classical Finite Transformation Semigroups*; [FitzGerald 2003](https://doi.org/10.1017/s0004972700037692), *A presentation for the monoid of uniform block permutations*; [Aguiar & Orellana 2008](https://doi.org/10.1007/s10801-008-0120-9), *The Hopf algebra of uniform block permutations*; [Halverson & Ram 2004](https://doi.org/10.1016/j.ejc.2004.06.005), *Partition algebras*


### Semisimplicity and Artin–Wedderburn Decomposition of $\mathbb{C}[\mathcal{U}_k]$

`PaperLib.GroupTheory.Semigroup.UniformBlockPerm.Representation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/UniformBlockPerm/Representation.lean) · 10 public theorems · 1 definitions · 913 lines

Establishes the complex representation theory of the uniform block permutation monoid $\mathcal{U}_k = \mathrm{UniformBlockPerm}\,(\mathrm{Fin}\,k)$ on the modules `Semigroup.UniformBlockPerm.SimpleModule k f`, unconditionally under standard Lean axioms:

1. **Dimension, simplicity, Schur-splitting, and pairwise non-isomorphism**: computes `PaperLib.Semigroup.UniformBlockPerm.SimpleModule.finrank_eq` and proves `PaperLib.Semigroup.UniformBlockPerm.SimpleModule.isSimpleModule`, `PaperLib.Semigroup.UniformBlockPerm.SimpleModule.isSchurSplit`, and `PaperLib.Semigroup.UniformBlockPerm.SimpleModule.pairwise_noniso`.
2. **Artin–Wedderburn isomorphism and semisimplicity**: constructs the explicit $\mathbb{C}$-algebra isomorphism `PaperLib.Semigroup.UniformBlockPerm.monoidAlgebraEquivPiEnd`, deduces `PaperLib.Semigroup.UniformBlockPerm.isSemisimpleRing_monoidAlgebra`, proves completeness `PaperLib.Semigroup.UniformBlockPerm.existsUnique_nonempty_linearEquiv_simpleModule`, establishes the $\mathcal{J}$-class sum-of-squares identity `PaperLib.Semigroup.UniformBlockPerm.card_jClass_eq_sum_sq_finrank`, and records concrete cardinality and representation witnesses at $k = 3$.

**Main definitions**

- `PaperLib.Semigroup.UniformBlockPerm.SimpleModule.instFiniteDimensional`, `PaperLib.Semigroup.UniformBlockPerm.SimpleModule.instNontrivial`: finite-dimensionality and nontriviality of `SimpleModule k f` over `ℂ`.
- `PaperLib.Semigroup.UniformBlockPerm.monoidAlgebraEquivPiEnd`: explicit Artin–Wedderburn `ℂ`-algebra isomorphism `MonoidAlgebra ℂ (UniformBlockPerm (Fin k)) ≃ₐ[ℂ] ∀ f, Module.End ℂ (SimpleModule k f)`.

**Main results**

- `PaperLib.Semigroup.UniformBlockPerm.SimpleModule.finrank_eq`, `PaperLib.Semigroup.UniformBlockPerm.SimpleModule.isSimpleModule`, `PaperLib.Semigroup.UniformBlockPerm.SimpleModule.isSchurSplit`, `PaperLib.Semigroup.UniformBlockPerm.SimpleModule.pairwise_noniso`.
- `PaperLib.Semigroup.UniformBlockPerm.card_jClass_eq_sum_sq_finrank`, `PaperLib.Semigroup.UniformBlockPerm.monoidAlgebraEquivPiEnd_def`, `PaperLib.Semigroup.UniformBlockPerm.monoidAlgebraEquivPiEnd_apply`, `PaperLib.Semigroup.UniformBlockPerm.isSemisimpleRing_monoidAlgebra`, `PaperLib.Semigroup.UniformBlockPerm.existsUnique_nonempty_linearEquiv_simpleModule`.
- `PaperLib.Semigroup.UniformBlockPerm.card_uniformBlockPerm_fin3`.

**Sources**: [Steinberg 2016](https://doi.org/10.1007/978-3-319-43932-7), *Representation Theory of Finite Monoids*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Tanabe 1997](https://doi.org/10.1017/s0027763000006450), *On the centralizer algebra of the unitary reflection group G(m,p,n)*; [Halverson & Ram 2004](https://doi.org/10.1016/j.ejc.2004.06.005), *Partition algebras*; [Aguiar & Orellana 2008](https://doi.org/10.1007/s10801-008-0120-9), *The Hopf algebra of uniform block permutations*; [FitzGerald 2003](https://doi.org/10.1017/s0004972700037692), *A presentation for the monoid of uniform block permutations*


### Partition Types, $\mathcal{J}$-Class Cardinalities, and $W_{\mathcal{U}_k}^{\vec{\lambda}}$

`PaperLib.GroupTheory.Semigroup.UniformBlockPerm.SimpleModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/UniformBlockPerm/SimpleModule.lean) · 40 public theorems · 21 definitions · 1,058 lines

Constructs the combinatorial partition invariants of the uniform block permutation monoid $\mathcal{U}_k = \mathrm{UniformBlockPerm}\,(\mathrm{Fin}\,k)$ and the complex representation spaces $W_{\mathcal{U}_k}^{\vec{\lambda}}$:

1. **Partition type and $\mathcal{J}$-class cardinality**: attaches `cokerFinpartition` and `type : Nat.Partition k` to elements of $\mathcal{U}_k$, characterizes Green's $\mathcal{J}$ relation via `greenJ_iff_type_eq`, and proves the $\mathcal{J}$-class cardinality formula `card_jClass_eq`.
2. **Irreducible index tuples**: defines `IrrepIndex k`, its underlying partition `IrrepIndex.type`, and the fiber bijection `IrrepIndex.typeFiberEquiv`.
3. **The modules $W_{\mathcal{U}_k}^{\vec{\lambda}}$**: defines `SimpleModule k f`, canonical `Finset.min'` block-sorting permutations `SimpleModule.blockPermIrrep`, the monoid representation `SimpleModule.rep`, the $\mathbb{C}[\mathcal{U}_k]$-module structure, and the evaluation lemmas (`SimpleModule.smul_symEmb_single`, `SimpleModule.smul_idemSetoid_eq_single`, `SimpleModule.smul_idemSetoid_eq_zero_of_not_le`, `SimpleModule.exists_perm_eq_and_blockPerm`).

**Main declarations**

- `Semigroup.UniformBlockPerm.cokerFinpartition`, `Semigroup.UniformBlockPerm.type`, `Semigroup.UniformBlockPerm.greenJ_iff_type_eq`, `Semigroup.UniformBlockPerm.jClass`, `Semigroup.UniformBlockPerm.card_jClass_eq`.
- `Semigroup.UniformBlockPerm.IrrepIndex`, `Semigroup.UniformBlockPerm.IrrepIndex.type`, `Semigroup.UniformBlockPerm.IrrepIndex.typeFiberEquiv`.
- `Semigroup.UniformBlockPerm.SimpleModule`, `Semigroup.UniformBlockPerm.SimpleModule.equivPi`, `Semigroup.UniformBlockPerm.SimpleModule.single`, `Semigroup.UniformBlockPerm.SimpleModule.rep`, `Semigroup.UniformBlockPerm.SimpleModule.smul_symEmb_single`, `Semigroup.UniformBlockPerm.SimpleModule.smul_idemSetoid_eq_single`, `Semigroup.UniformBlockPerm.SimpleModule.smul_idemSetoid_eq_zero_of_not_le`, `Semigroup.UniformBlockPerm.SimpleModule.exists_perm_eq_and_blockPerm`.

**Sources**: [Steinberg 2016](https://doi.org/10.1007/978-3-319-43932-7), *Representation Theory of Finite Monoids*; [Stanley & Rota 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Tanabe 1997](https://doi.org/10.1017/s0027763000006450), *On the centralizer algebra of the unitary reflection group G(m,p,n)*; [Aguiar & Orellana 2008](https://doi.org/10.1007/s10801-008-0120-9), *The Hopf algebra of uniform block permutations*; [FitzGerald 2003](https://doi.org/10.1017/s0004972700037692), *A presentation for the monoid of uniform block permutations*


### Unit-Regular Monoids, Transformation $\mathcal{J}$/$\mathcal{D}$, and Transversals

`PaperLib.GroupTheory.Semigroup.UnitRegular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/UnitRegular.lean) · 43 public theorems · 5 definitions · 749 lines

This module develops surjective homomorphic preservation of regularity and unique inverses, the theory of unit-regular elements and unit-regular monoids, kernel transversals and the collapse vs. range-deficiency cardinals of arbitrary maps, Green's $\mathcal{J}$ and $\mathcal{D}$ relations and D'Alarcao's unit-regularity theorem on `(Function.End X)ᵐᵒᵖ`, and concrete `[Nontrivial]` separation witnesses:

1. **Surjective homomorphic images (`Semigroup`, `MulEquiv`)**: preservation of `Semigroup.IsRegular` along surjective `S →ₙ* T` (`Semigroup.IsRegular.of_surjective`), preservation/reflection of `Semigroup.HasUniqueInverses` under `MulEquiv` and `MulOpposite`, and preservation of `Semigroup.HasUniqueInverses` along surjective `S →ₙ* T` via `Con.instInverseSemigroupQuotient` and `Con.ker` (`Semigroup.HasUniqueInverses.of_surjective`).
2. **Unit-regular elements and monoids (`Monoid`, `MulEquiv`, root)**: `Monoid.IsUnitRegularElem` and `Monoid.IsUnitRegular`, unit/idempotent/group criteria, functoriality under monoid homomorphisms and surjective images, and invariance under `MulEquiv`, `MulOpposite`, and binary products.
3. **Kernel transversals, collapse cardinal, and range-deficiency cardinal (`Setoid`, `Function`)**: `Setoid.IsTransversal`, characterization via `Set.BijOn (Quotient.mk r)`, canonical transversal `Set.range Quotient.out`, invariance of complement cardinalities across transversals (`Setoid.IsTransversal.cardinal_compl_eq`), `Function.collapseCard`, `Function.deficitCard`, transversal criterion for `f ∘ g ∘ f = f`, equality on finite equipotent types, and strict separation whenever `Cardinal.mk X ≠ Cardinal.mk Y` or either type is infinite.
4. **Full transformation monoid `(Function.End X)ᵐᵒᵖ`**: cardinal-of-range characterizations of `GreenJLE`, `GreenJ`, and `GreenD` (`GreenD = GreenJ` on `(Function.End X)ᵐᵒᵖ` for any type `X`), the elementwise unit-regularity criterion `collapseCard α = deficitCard α`, and D'Alarcao's theorem `Monoid.IsUnitRegular (Function.End X)ᵐᵒᵖ ↔ Finite X`.
5. **Concrete `[Nontrivial]` separation witnesses**: `(Function.End (Fin 2))ᵐᵒᵖ` is unit-regular, `(Function.End ℕ)ᵐᵒᵖ` is regular but not unit-regular, and `WithOne (Multiplicative (ZMod 3))` is a finite commutative inverse monoid that is regular yet fails unit-regularity.

**Main declarations**

- `Semigroup.IsRegular.of_surjective`, `MulEquiv.hasUniqueInverses_iff`, `Semigroup.hasUniqueInverses_op_iff`, `Semigroup.HasUniqueInverses.of_surjective`.
- `Monoid.IsUnitRegularElem`, `Monoid.isUnitRegularElem_iff_exists_isUnit`, `Monoid.IsUnitRegularElem.isVonNeumannRegularElem`, `IsUnit.isUnitRegularElem`, `IsIdempotentElem.isUnitRegularElem`, `Monoid.IsUnitRegularElem.map`, `MulEquiv.isUnitRegularElem_iff`, `Monoid.isUnitRegularElem_op_iff`, `Monoid.isUnitRegularElem_prod_iff`, `Monoid.IsUnitRegular`, `Monoid.IsUnitRegular.isRegular`, `Monoid.IsUnitRegular.of_surjective`, `MulEquiv.isUnitRegular_iff`, `Monoid.isUnitRegular_op_iff`, `Monoid.isUnitRegular_prod_iff`, `Group.isUnitRegular`.
- `Setoid.IsTransversal`, `Setoid.isTransversal_iff_existsUnique_rel`, `Setoid.isTransversal_iff_bijOn_mk`, `Setoid.isTransversal_range_out`, `Setoid.IsTransversal.cardinal_compl_eq`, `Function.collapseCard`, `Function.collapseCard_eq_cardinal_compl`, `Function.deficitCard`, `Function.range_comp_isTransversal_ker`, `Function.collapseCard_eq_deficitCard_of_finite`, `Function.exists_collapseCard_ne_deficitCard`.
- `Semigroup.endOp_greenJLE_iff_card_range_le`, `Semigroup.endOp_greenJ_iff_card_range_eq`, `Semigroup.endOp_greenD_iff_card_range_eq`, `Semigroup.endOp_greenD_iff_greenJ`, `Semigroup.isUnitRegularElem_endOp_iff_collapseCard_eq_deficitCard`, `Semigroup.isUnitRegular_endOp_iff_finite`.
- `Semigroup.isUnitRegular_endOp_fin2`, `Semigroup.isRegular_endOp_nat_and_not_isUnitRegular`, `Semigroup.withOne_zmod3_isRegular_and_not_isUnitRegular`.

**Sources**: [Ehrlich 1968](https://openalex.org/W2614747876), *Unit-regular rings*; [Ganyushkin & Mazorchuk 2008](https://doi.org/10.1007/978-1-84800-281-4), *Classical Finite Transformation Semigroups*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*


### Local Subsemigroups, Sandwich Variants, and Mutual-Inverse Reciprocity

`PaperLib.GroupTheory.Semigroup.Variant.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/Variant/Basic.lean) · 67 public theorems · 20 definitions · 838 lines

This module develops the general algebraic theory of local subsemigroups $a S a$, two-sided sandwich sets $a S b$, Hickey's sandwich variants $S^a = (S, \star_a)$ with $x \star_a y = x a y$, two-sided sandwich variants $(a S b, \star_w)$, functoriality and unit-shifting isomorphisms, and East's reciprocity isomorphisms for mutually inverse semigroup elements ($a b a = a$, $b a b = b$), together with concrete sharpness counterexamples on transformation monoids.

**Main declarations**

- `PaperLib.Semigroup.localSubsemigroup`, `PaperLib.Semigroup.mkLocal`, `PaperLib.Semigroup.twoSidedSet`, `PaperLib.MulEquiv.localSubsemigroupCongr`, `PaperLib.Units.localSubsemigroup_eq_top`, `PaperLib.IsUnit.localSubsemigroup_eq_top`, `PaperLib.Units.localSubsemigroupMulEquiv`, `PaperLib.IsUnit.nonempty_localSubsemigroup_mulEquiv`: local subsemigroups $a S a$, two-sided sandwich sets $a S b$, isomorphism transport, and unit local subsemigroups.
- `PaperLib.Semigroup.Variant`, `PaperLib.Semigroup.Variant.equiv`, `PaperLib.Semigroup.Variant.congr`, `PaperLib.Semigroup.card_variant`, `PaperLib.Semigroup.natCard_variant`, `PaperLib.MulEquiv.variantCongr`, `PaperLib.Semigroup.Variant.unitsMulEquiv`, `PaperLib.Units.variantMulEquiv`, `PaperLib.IsUnit.nonempty_variant_mulEquiv`: Hickey's sandwich variants $S^a$, cardinality preservation, isomorphism transport, and two-sided unit shifting $M^{u c v} \simeq_* M^c$ and $M^u \simeq_* M$.
- `PaperLib.Semigroup.TwoSidedVariant`, `PaperLib.IsSemigroupInverse.twoSidedSet_eq_localSubsemigroup_left`, `PaperLib.IsSemigroupInverse.twoSidedSet_eq_localSubsemigroup_right`, `PaperLib.IsSemigroupInverse.twoSidedVariantRightMulEquivVariantLocal`, `PaperLib.IsSemigroupInverse.twoSidedVariantLeftMulEquivVariantLocal`, `PaperLib.IsSemigroupInverse.localMulEquivTwoSidedRight`, `PaperLib.IsSemigroupInverse.localMulEquivTwoSidedLeft`, `PaperLib.IsSemigroupInverse.twoSidedRightMulEquivTwoSidedLeft`, `PaperLib.IsSemigroupInverse.localMulEquivVariantRight`, `PaperLib.IsSemigroupInverse.localMulEquivVariantLeft`: two-sided sandwich variants and East's reciprocity isomorphisms $(a S a, \cdot) \simeq_* (a S b, \star_{a^2 b}) \simeq_* (e S e)^{a^2 b} \simeq_* (b S a, \star_{b a^2}) \simeq_* (f S f)^{b a^2}$.
- `PaperLib.Semigroup.not_nonempty_variant_end_bool_const_false_mulEquiv`, `PaperLib.Semigroup.exists_regular_idempotent_mul_twoSidedSet_ne_localSubsemigroup`: concrete sharpness counterexamples showing that `IsUnit` cannot be dropped in `PaperLib.IsUnit.nonempty_variant_mulEquiv` and mutual invertibility cannot be weakened to regularity with idempotent products in `PaperLib.IsSemigroupInverse.twoSidedSet_eq_localSubsemigroup_left`.

**Sources**: [Hickey 1983](https://doi.org/10.1017/s0013091500004442), *Semigroups under a sandwich operation*; [Khan & Lawson 2001](https://doi.org/10.1007/s002330010034), *Variants of Regular Semigroups*; [Dolinka & East 2015](https://doi.org/10.1142/s021819671550037x), *Variants of finite full transformation semigroups*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Ganyushkin & Mazorchuk 2008](https://doi.org/10.1007/978-1-84800-281-4), *Classical Finite Transformation Semigroups*


### Regular Elements and Hat Relations in Variants of Full Transformation Semigroups

`PaperLib.GroupTheory.Semigroup.Variant.RegularPart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/Variant/RegularPart.lean) · 109 public theorems · 24 definitions · 1,476 lines

This module develops the structure theory of the maximum regular subsemigroup $P = \mathrm{Reg}(T_X^a)$ of Hickey's sandwich variant $T_X^a$ of the full right transformation monoid $T_X = \mathrm{End}(X)^{\mathrm{op}}$ (`Semigroup.EndRight X`) with diagram-order multiplication $(\alpha \cdot \beta)(x) = \beta(\alpha(x))$.

**Main declarations**

- `PaperLib.Semigroup.IsRectangularGroup`, `PaperLib.Semigroup.isRectangularGroup_prod`, `PaperLib.Semigroup.isRectangularGroup_iff_leftZero_prod_group_prod_rightZero`: rectangular groups as direct products of rectangular bands and groups.
- `PaperLib.Semigroup.EndRight.ofPerm`, `PaperLib.Semigroup.EndRight.permUnit`, `PaperLib.Semigroup.EndRight.ofPermMulEquiv`, `PaperLib.Semigroup.EndRight.variantPermRightMulEquiv`, `PaperLib.Semigroup.EndRight.exists_perm_isIdempotentElem_mul`: permutation units in `EndRight X`, right-permutation variant isomorphism $T_X^a \simeq_* T_X^{a p}$, and finite reduction of any sandwich element $a$ to an idempotent $a p$ of the same kernel and rank.
- `PaperLib.Semigroup.EndRight.mem_regularSet_variant_iff_image_and_injOn`, `PaperLib.Semigroup.EndRight.mem_regularSet_variant_iff_rank`, `PaperLib.Semigroup.EndRight.regVariant`, `PaperLib.Semigroup.EndRight.isRegular_regVariant`, `PaperLib.Semigroup.EndRight.rank_le_of_mem_regVariant`: image/injectivity and rank characterizations of $\mathrm{Reg}(T_X^a)$ and proof that `regVariant X a` is the largest regular subsemigroup of `Variant (EndRight X) a`.
- `PaperLib.Semigroup.EndRight.localMonoidP`, `PaperLib.Semigroup.EndRight.localMonoidPMulEquivEndRightIm`, `PaperLib.Semigroup.EndRight.localMonoidPMulEquivFin`, `PaperLib.Semigroup.EndRight.retractHom`, `PaperLib.Semigroup.EndRight.retractHom_coe`, `PaperLib.Semigroup.EndRight.rank_retractHom`: the compressed local monoid $T = a T_X a \le P$ for idempotent $a$, canonical isomorphism $T \simeq_* T_{\mathrm{im}(a)}$, and the rank-preserving retraction homomorphism $\phi : P \to T$, $f \mapsto a f a$.
- `PaperLib.Semigroup.EndRight.regVariant_greenL_iff`, `PaperLib.Semigroup.EndRight.regVariant_greenR_iff`, `PaperLib.Semigroup.EndRight.regVariant_greenH_iff`, `PaperLib.Semigroup.EndRight.regVariant_greenD_iff`, `PaperLib.Semigroup.EndRight.regVariant_greenJ_iff`, `PaperLib.Semigroup.EndRight.localMonoidP_greenH_coe_iff`, `PaperLib.Semigroup.EndRight.image_coe_greenHClass_localMonoidP`, `PaperLib.Semigroup.EndRight.HatL`, `PaperLib.Semigroup.EndRight.HatR`, `PaperLib.Semigroup.EndRight.HatH`, `PaperLib.Semigroup.EndRight.HatD`, `PaperLib.Semigroup.EndRight.hatD_iff_greenD`: Green's preorders and equivalences on $P$ and $T$, equality $H_t^T = H_t^P$ for $t \in T$, and induced hat relations $\widehat{\mathcal{L}}, \widehat{\mathcal{R}}, \widehat{\mathcal{H}}, \widehat{\mathcal{D}}$ on $P$.
- `PaperLib.Semigroup.EndRight.retractHomHClassEquiv`, `PaperLib.Semigroup.EndRight.existsUnique_mem_greenHClass_retractHom_eq`, `PaperLib.Semigroup.EndRight.memSubgroup_iff_retractHom`, `PaperLib.Semigroup.EndRight.hatHClassSubsemigroup`, `PaperLib.Semigroup.EndRight.hatHIdempotentSubsemigroup`, `PaperLib.Semigroup.EndRight.hatHClassMulEquivProd`, `PaperLib.Semigroup.EndRight.isRectangularGroup_hatHClassSubsemigroup`: bijection $H_f^P \simeq H_{\overline{f}}^T$, subgroup preservation, and rectangular-group structure of subgroup $\widehat{\mathcal{H}}$-classes.
- `PaperLib.Semigroup.EndRight.finFourIdemSandwich`, `PaperLib.Semigroup.EndRight.finFourRegWitnessLeft`, `PaperLib.Semigroup.EndRight.finFourRegWitnessRight`, `PaperLib.Semigroup.EndRight.hatH_and_not_greenH_finFourRegWitness`: concrete separation witness on `Fin 4`.

**Sources**: [Dolinka & East 2015](https://doi.org/10.1142/s021819671550037x), *Variants of finite full transformation semigroups*; [Khan & Lawson 2001](https://doi.org/10.1007/s002330010034), *Variants of Regular Semigroups*; [Hickey 1983](https://doi.org/10.1017/s0013091500004442), *Semigroups under a sandwich operation*; [Ganyushkin & Mazorchuk 2008](https://doi.org/10.1007/978-1-84800-281-4), *Classical Finite Transformation Semigroups*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*


### Local Subsemigroups and Sandwich Variants of Symmetric Inverse Monoids

`PaperLib.GroupTheory.Semigroup.Variant.SymmetricInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/Variant/SymmetricInverse.lean) · 86 public theorems · 14 definitions · 1,399 lines

This module develops the structure, cardinality, reciprocity, and isomorphism classification of local subsemigroups $\alpha \mathcal{I}_n \alpha$ and Hickey sandwich variants $\mathcal{I}_r^c$ of symmetric inverse monoids (`InverseSemigroup.PartialPerm X` and `PaperLib.SymmetricInverseMonoid n`).

**Main declarations**

- `PaperLib.InverseSemigroup.PartialPerm.domEquivRan`, `PaperLib.InverseSemigroup.PartialPerm.rank`, `PaperLib.InverseSemigroup.PartialPerm.equivCongr`, `PaperLib.InverseSemigroup.PartialPerm.mem_localSubsemigroup_iff`, `PaperLib.InverseSemigroup.PartialPerm.localSubsemigroupPartialIdMulEquiv`: domain-to-range bijection, rank, conjugation transport, local subsemigroup membership, and partial-identity compression $\mathrm{id}_A \mathcal{I}(X) \mathrm{id}_A \simeq_* \mathcal{I}(A)$ for arbitrary sets $X$.
- `PaperLib.SymmetricInverseMonoid.mulEquivPartialPerm`, `PaperLib.SymmetricInverseMonoid.instBot`, `PaperLib.SymmetricInverseMonoid.idempotents_eq_range_partialId`, `PaperLib.SymmetricInverseMonoid.isIdempotentElem_iff_exists_partialId`, `PaperLib.SymmetricInverseMonoid.rank`, `PaperLib.SymmetricInverseMonoid.rank_sq_eq_natCard_dom_inter_ran`, `PaperLib.SymmetricInverseMonoid.isUnit_iff_rank_eq`: canonical isomorphism $\mathcal{I}_n \simeq_* \mathcal{I}(\mathrm{Fin}\,n)$, empty partial bijection $\bot$, idempotent classification, and rank API on $\mathcal{I}_n$.
- `PaperLib.SymmetricInverseMonoid.card_eq_sum`, `PaperLib.SymmetricInverseMonoid.mem_localSubsemigroup_iff`, `PaperLib.SymmetricInverseMonoid.natCard_localSubsemigroup`, `PaperLib.SymmetricInverseMonoid.natCard_localSubsemigroup_eq_sum`: combinatorial cardinality formula $\lvert \mathcal{I}_m \rvert = \sum_{k=0}^m \binom{m}{k}^2 k!$ and local subsemigroup cardinality.
- `PaperLib.SymmetricInverseMonoid.localSubsemigroupPartialIdMulEquiv`, `PaperLib.SymmetricInverseMonoid.localSubsemigroup_eq_top_of_rank_eq`, `PaperLib.SymmetricInverseMonoid.nonempty_localSubsemigroup_mulEquiv_self`, `PaperLib.SymmetricInverseMonoid.dom_eq_ran_of_rank_sq_eq`, `PaperLib.SymmetricInverseMonoid.localSubsemigroupMulEquivPartialPermRan`, `PaperLib.SymmetricInverseMonoid.exists_variant_mulEquiv_localSubsemigroup`, `PaperLib.SymmetricInverseMonoid.exists_localSubsemigroup_mulEquiv_variant`, `PaperLib.SymmetricInverseMonoid.exists_localSubsemigroup_mulEquiv_iff_exists_variant`: partial-identity compression, full-rank and equal-square-rank cases, East's bidirectional local-variant reciprocity, and coincidence of isomorphism classes of local subsemigroups and variants.
- `PaperLib.SymmetricInverseMonoid.nonempty_variant_mulEquiv_iff_rank_eq`, `PaperLib.SymmetricInverseMonoid.nonempty_localSubsemigroup_mulEquiv_iff`, `PaperLib.SymmetricInverseMonoid.exists_rank_and_rank_sq_eq`, `PaperLib.SymmetricInverseMonoid.twoSidedSet_partialId_zero_one_ne`, `PaperLib.SymmetricInverseMonoid.exists_rank_two_not_localSubsemigroup_mulEquiv`: Tsyaputa's variant isomorphism theorem, local subsemigroup classification, realization of squared-rank invariants, and concrete sharpness witnesses on $\mathcal{I}_2$ and $\mathcal{I}_3$.

**Sources**: [Hickey 1983](https://doi.org/10.1017/s0013091500004442), *Semigroups under a sandwich operation*; [Khan & Lawson 2001](https://doi.org/10.1007/s002330010034), *Variants of Regular Semigroups*; [Lipscomb 1996](https://doi.org/10.1090/surv/046), *Symmetric Inverse Semigroups*; [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*


### Local Subsemigroups and Variants of Full Transformation Monoids

`PaperLib.GroupTheory.Semigroup.Variant.Transformation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/Variant/Transformation.lean) · 88 public theorems · 21 definitions · 964 lines

This module develops local subsemigroups $\alpha T_X \alpha$ and Hickey sandwich variants $T_X^c$ of full right transformation monoids $T_X = \mathrm{End}(X)^{\mathrm{op}}$ (`Semigroup.EndRight X`) with diagram-order multiplication $(\alpha \cdot \beta)(x) = \beta(\alpha(x))$.

**Main declarations**

- `PaperLib.Semigroup.EndRight.im`, `PaperLib.Semigroup.EndRight.rank`, `PaperLib.Semigroup.EndRight.imRestrict`, `PaperLib.Semigroup.EndRight.rank_imRestrict`: image, rank, unit criteria, and image restriction.
- `PaperLib.Semigroup.EndRight.mem_localSubsemigroup_iff_im_subset_and_ker`, `PaperLib.Semigroup.EndRight.localSubsemigroupMulEquivVariantIm`, `PaperLib.Semigroup.EndRight.natCard_localSubsemigroup`, `PaperLib.Semigroup.EndRight.exists_variant_mulEquiv_localSubsemigroup`: section-free isomorphism $\alpha T_X \alpha \simeq_* T_{\mathrm{im}(\alpha)}^{\alpha|_{\mathrm{im}(\alpha)}}$ and finite cardinality $\mathrm{rank}(\alpha)^{\mathrm{rank}(\alpha)}$.
- `PaperLib.Semigroup.rightZeros`, `PaperLib.MulEquiv.rightZerosEquiv`, `PaperLib.Semigroup.EndRight.constElem`, `PaperLib.Semigroup.EndRight.nonempty_variant_mulEquiv_iff`, `PaperLib.Semigroup.EndRight.nonempty_variant_mulEquiv_iff_ker`, `PaperLib.Semigroup.EndRight.nonempty_variant_fin_mulEquiv_iff`, `PaperLib.Semigroup.EndRight.nonempty_localSubsemigroup_fin_mulEquiv_iff`: right-zero sets and the Dolinka–East variant and local-subsemigroup isomorphism theorems.
- `PaperLib.Semigroup.EndRight.stableImage`, `PaperLib.Semigroup.EndRight.stabiliser`, `PaperLib.Semigroup.EndRight.stableImage_eq_im_pow_stabiliser`, `PaperLib.Semigroup.EndRight.nonempty_localSubsemigroup_mulEquiv_of_stabiliser_le_one`, `PaperLib.Semigroup.EndRight.not_exists_isUnit_or_id_of_two_le_stabiliser`, `PaperLib.Semigroup.EndRight.nonempty_localSubsemigroup_fin_mulEquiv_of_rank_le_two`: stable image, stabiliser index $s(\alpha)$, the $s(\alpha) \le 1$ isomorphism, and $s(\alpha) \ge 2$ structure.
- `PaperLib.Semigroup.EndRight.finFiveLocalLeft`, `PaperLib.Semigroup.EndRight.finFiveLocalRight`, `PaperLib.Semigroup.EndRight.not_nonempty_localSubsemigroup_finFiveLocal_mulEquiv`, `PaperLib.Semigroup.EndRight.finFourSandwichLeft`, `PaperLib.Semigroup.EndRight.finFourSandwichRight`, `PaperLib.Semigroup.EndRight.not_nonempty_variant_finFourSandwich_mulEquiv`: sharpness witnesses.

**Sources**: [Dolinka & East 2015](https://doi.org/10.1142/s021819671550037x), *Variants of finite full transformation semigroups*; [Hickey 1983](https://doi.org/10.1017/s0013091500004442), *Semigroups under a sandwich operation*; [Ganyushkin & Mazorchuk 2008](https://doi.org/10.1007/978-1-84800-281-4), *Classical Finite Transformation Semigroups*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*


### Varieties of Semigroups, Birkhoff Completeness, Kalicki–Scott Atoms, and Volkov Neutrality

`PaperLib.GroupTheory.Semigroup.Variety` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/Variety.lean) · 117 public theorems · 24 definitions · 1,472 lines

This module develops the equational theory and complete lattice of semigroup varieties:

1. **Semigroup identities and fully invariant congruences**: `Semigroup.SatisfiesIdentity` with full Birkhoff HSP and subdirect-product closure, `Con.IsFullyInvariant` on `FreeSemigroup X`, `Semigroup.fullyInvariantConGen`, universe-polymorphic soundness, and Birkhoff completeness.
2. **The complete lattice `Semigroup.Variety` and relatively free semigroups**: canonical representation by fully invariant congruences on `FreeSemigroup ℕ`, membership `Variety.Mem`, `CompleteLattice Variety`, semantic characterizations, `ofIdentities`, `ofSemigroup`, and relatively free semigroups `Variety.Free` with universal property.
3. **Canonical varieties, Kalicki–Scott atoms, and Volkov's neutrality theorem**: `zeroSemigroup` ($\mathbf{ZM}$), `leftZero` ($\mathbf{LZ}$), `rightZero` ($\mathbf{RZ}$), `semilattice` ($\mathbf{SL}$), `leftNormalBand` ($\mathbf{LNB}$), `leftRegularBand` ($\mathbf{LRB}$), `comm`, Kalicki–Scott atom theorems, Volkov's neutrality of $\mathbf{ZM}$ in `Variety`, and concrete `[Nontrivial]` separation witnesses.

**Main declarations**

- `Semigroup.SatisfiesIdentity`, `Semigroup.SatisfiesIdentity.of_injective`, `Semigroup.SatisfiesIdentity.subsemigroup`, `Semigroup.SatisfiesIdentity.of_surjective`, `Semigroup.SatisfiesIdentity.quotient`, `Semigroup.SatisfiesIdentity.pi`, `Semigroup.SatisfiesIdentity.prod`, `Semigroup.SatisfiesIdentity.mulEquiv_iff`, `Semigroup.IsSubdirectProduct.satisfiesIdentity_iff`, `Semigroup.IsBinarySubdirectProduct.satisfiesIdentity_iff`.
- `Con.IsFullyInvariant`, `Con.isFullyInvariant_top`, `Con.isFullyInvariant_bot`, `Con.isFullyInvariant_sInf`, `Con.isFullyInvariant_iInf`, `Con.isFullyInvariant_inf`, `Con.isFullyInvariant_sup`, `Con.isFullyInvariant_sSup`, `Con.isFullyInvariant_iSup`, `Semigroup.fullyInvariantConGen`, `Semigroup.satisfiesIdentity_of_fullyInvariantConGen`, `Semigroup.fullyInvariantConGen_iff_forall_satisfiesIdentity`.
- `Semigroup.Variety`, `Semigroup.Variety.Mem`, `Semigroup.Variety.instCompleteLattice`, `Semigroup.Variety.le_iff_mem`, `Semigroup.Variety.ext_mem`, `Semigroup.Variety.mem_inf_iff`, `Semigroup.Variety.mem_sup_of_isBinarySubdirectProduct`, `Semigroup.Variety.theory_sup_iff`, `Semigroup.Variety.mem_bot_iff`, `Semigroup.Variety.mem_top`, `Semigroup.Variety.ofIdentities`, `Semigroup.Variety.ofSemigroup`, `Semigroup.Variety.freeCon`, `Semigroup.Variety.Free`, `Semigroup.Variety.mem_free`, `Semigroup.Variety.Free.of`, `Semigroup.Variety.Free.lift`.
- `Semigroup.Variety.zeroSemigroup`, `Semigroup.Variety.leftZero`, `Semigroup.Variety.rightZero`, `Semigroup.Variety.semilattice`, `Semigroup.Variety.leftNormalBand`, `Semigroup.Variety.leftRegularBand`, `Semigroup.Variety.comm`, `Semigroup.Variety.isAtom_zeroSemigroup`, `Semigroup.Variety.isAtom_leftZero`, `Semigroup.Variety.isAtom_rightZero`, `Semigroup.Variety.isAtom_semilattice`, `Semigroup.Variety.not_zeroSemigroup_le_iff`, `Semigroup.Variety.isNeutral_zeroSemigroup`, `Semigroup.Variety.exists_nontrivial_variety_witnesses`.

**Sources**: [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Kalicki & Scott 1955](https://doi.org/10.1016/s1385-7258(55)50089-8), *Equational completeness of abstract algebras*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*


### Weak Ideal Systems on Commutative Monoids and Irreducible Decompositions

`PaperLib.GroupTheory.Semigroup.WeakIdealSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/WeakIdealSystem.lean) · 56 public theorems · 10 definitions · 719 lines

This module develops the theory of weak ideal systems (multiplicative hull operators) on commutative monoids following Franz Halter-Koch, *Ideal Systems: An Introduction to Multiplicative Ideal Theory* (Marcel Dekker, 1998), Chapter 2. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Semigroup.WeakIdealHull`: a hull operator `closure : Set M → Set M` on a commutative monoid `M` satisfying extensivity, hull-monotonicity, and left-multiplication compatibility, together with its canonical bridge `Semigroup.WeakIdealHull.toClosureOperator` to `ClosureOperator (Set M)`.
- `Semigroup.WeakIdealHull.trivial`, `Semigroup.WeakIdealHull.sSystem`, and `Semigroup.WeakIdealHull.indiscrete`: the identity, $s$-system, and universal weak ideal systems.
- `Semigroup.WeakIdealHull.RIdeal`: the meet-semilattice `(r.RIdeal, ⊓, ⊤)` and idempotent intersection commutative monoid `(r.RIdeal, *, 1)` of $r$-ideals of `M`.
- `Semigroup.WeakIdealHull.idealSpan`: the $r$-ideal generated by a subset `X : Set M`.
- `Semigroup.WeakIdealHull.IsNoetherian`: ascending chain condition on $r$-ideals expressed as well-foundedness of strict inclusion `(· > ·)`.
- `Semigroup.WeakIdealHull.IsIrreducibleRIdeal` and `Semigroup.WeakIdealHull.IsPrimeRIdeal`: irreducible and prime $r$-ideals.

**Main results**

- `Semigroup.WeakIdealHull.closure_closure`, `Semigroup.WeakIdealHull.closure_mono`, `Semigroup.WeakIdealHull.closure_eq_iff`, `Semigroup.WeakIdealHull.closure_univ`, `Semigroup.WeakIdealHull.closure_mul_closure`: elementary closure-operator identities.
- `Semigroup.WeakIdealHull.RIdeal.instSemilatticeInf`, `Semigroup.WeakIdealHull.RIdeal.instOrderTop`, `Semigroup.WeakIdealHull.RIdeal.instCommMonoid`, `Semigroup.WeakIdealHull.RIdeal.mem_list_prod_iff`: meet-semilattice and idempotent intersection commutative monoid structure on `r.RIdeal`.
- `Semigroup.WeakIdealHull.subset_idealSpan`, `Semigroup.WeakIdealHull.idealSpan_le_iff`: Galois connection for generated $r$-ideals.
- `Semigroup.WeakIdealHull.isNoetherian_iff_exists_maximal`, `Semigroup.WeakIdealHull.isIrreducibleRIdeal_iff_strict`, `Semigroup.WeakIdealHull.IsPrimeRIdeal.isIrreducibleRIdeal`: maximal-element characterization of $r$-Noetherianity and irreducibility of prime $r$-ideals.
- `Semigroup.WeakIdealHull.IsNoetherian.exists_list_prod_isIrreducibleRIdeal`, `Semigroup.WeakIdealHull.IsNoetherian.exists_finset_inf_isIrreducibleRIdeal`: every proper $r$-ideal of an $r$-Noetherian commutative monoid decomposes as a finite nonempty intersection of irreducible $r$-ideals.
- `Semigroup.WeakIdealHull.isNoetherian_indiscrete`, `Semigroup.WeakIdealHull.isNoetherian_of_finite`, `Semigroup.WeakIdealHull.isNoetherian_trivial_multiplicative_nat`: concrete $r$-Noetherian examples.

**Sources**: [Halter-Koch 1998](https://openalex.org/W1267258532), *Ideal Systems: An Introduction to Multiplicative Ideal Theory*


### Semigroup Actions, Wreath Products, Block Products, Divisibility, and Flip-Flop Monoids

`PaperLib.GroupTheory.Semigroup.WreathProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/WreathProduct.lean) · 42 public theorems · 31 definitions · 757 lines

This module develops foundational semigroup construction and divisibility theory:

1. **Right, left, and two-sided semigroup actions** (`Semigroup.RightAction`, `Semigroup.LeftAction`, `Semigroup.TwoSidedAction`), with canonical actions on `WithOne S`, `S`, `S × S`, trivial/constant actions, and group `MulAction`s.
2. **Semigroup wreath products, two-sided wreath products, block products, and semidirect products** (`Semigroup.WreathProduct`, `Semigroup.TwoSidedWreathProduct`, `Semigroup.BlockProduct`, `Semigroup.SemidirectProduct`), `Monoid` / `Group` upgrades when unital, and the canonical isomorphism `Semigroup.WreathProduct.mulEquivTauCeti` with `TauCeti.PermutationWreathProduct` for groups.
3. **Semigroup divisibility** (`Semigroup.Divides`), reflexivity, transitivity, closure under products and wreath-product left/right quotients, and `MulOpposite` duality.
4. **Three-element left and right flip-flop monoids** (`Semigroup.FlipFlopLeft` $L_2^1$ and `Semigroup.FlipFlopRight` $R_2^1$), cardinalities, opposite isomorphism, and concrete `[Nontrivial]` separation witnesses.

**Main declarations**

- `Semigroup.RightAction`, `Semigroup.LeftAction`, `Semigroup.TwoSidedAction`, `Semigroup.RightAction.withOne`, `Semigroup.RightAction.ofGroupMulAction`, `Semigroup.TwoSidedAction.prodSelf`.
- `Semigroup.WreathProduct`, `Semigroup.WreathProduct.mulEquivTauCeti`, `Semigroup.TwoSidedWreathProduct`, `Semigroup.BlockProduct`, `Semigroup.SemidirectProduct`.
- `Semigroup.Divides`, `Semigroup.Divides.refl`, `Semigroup.Divides.trans`, `Semigroup.Divides.wreath_left`, `Semigroup.Divides.wreath_surjective_right`.
- `Semigroup.FlipFlopLeft`, `Semigroup.FlipFlopRight`, `Semigroup.flipFlopLeftOpMulEquivRight`.

**Sources**: [Krohn & Rhodes 1965](https://doi.org/10.1090/s0002-9947-1965-0188316-1), *Algebraic Theory of Machines. I. Prime Decomposition Theorem for Finite Semigroups and Machines*; [Rhodes & Steinberg 2009](https://doi.org/10.1007/b104443), *The q-theory of Finite Semigroups*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*


### Zero-Divisor Graphs of Commutative Semigroups with Zero and Power-Set Semigroups

`PaperLib.GroupTheory.Semigroup.ZeroDivisor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/ZeroDivisor.lean) · 63 public theorems · 9 definitions · 1,012 lines

This module develops zero-divisor sets `Semigroup.zeroDivisors` and `Semigroup.nonZeroZeroDivisors`, the Anderson–Livingston–DeMeyer zero-divisor graph `Semigroup.zeroDivisorGraph S` for any commutative semigroup with zero `S` (`[SemigroupWithZero S] [IsMulCommutative S]`), multiplicative-equivalence functoriality, the compatibility bridge to `SimpleGraph.zeroDivisorGraph M`, nonempty `Finset` semigroup products `Semigroup.finsetProd`, zero/one/monoid instances on `Semigroup.InfSemigroup Y` and the power-set semigroup $\mathcal{P}(X) = \mathrm{InfSemigroup}(\mathcal{P}(X))$, the distance, connectivity, diameter, and closed-neighborhood union laws of DeMeyer–DeMeyer, and strictly non-unital proper-powerset semigroup witnesses `Semigroup.NonUnitalPowerset`.

**Main declarations**

- `Semigroup.zeroDivisors`, `Semigroup.nonZeroZeroDivisors`, `Semigroup.zeroDivisorGraph`, `MulEquiv.semigroupZeroDivisorGraphIso`, `SimpleGraph.semigroupZeroDivisorGraphIsoRing`.
- `Semigroup.finsetProd`, `Semigroup.finsetProd_union_disjoint`, `Semigroup.finsetProd_mul_finsetProd_of_idem`.
- `Semigroup.InfSemigroup.instZero`, `Semigroup.InfSemigroup.instOne`, `Semigroup.InfSemigroup.instSemigroupWithZero`, `Semigroup.InfSemigroup.instCommMonoid`, `Semigroup.InfSemigroup.instCommMonoidWithZero`, `Equiv.infSemigroupSetMulEquiv`, `Semigroup.InfSemigroup.zeroDivisorGraph_set_adj`, `Semigroup.InfSemigroup.zeroDivisorGraph_set_isOrthogonal_iff`, `Semigroup.InfSemigroup.zeroDivisorGraph_set_hasUniqueComplement`, `Semigroup.InfSemigroup.zeroDivisorGraph_set_cliqueNum_eq`, `Semigroup.InfSemigroup.natCard_nonZeroZeroDivisors_set`.
- `Semigroup.zeroDivisorGraph_edist_le_three`, `Semigroup.zeroDivisorGraph_preconnected`, `Semigroup.zeroDivisorGraph_connected`, `Semigroup.zeroDivisorGraph_ediam_le_three`, `Semigroup.zeroDivisorGraph_diam_le_three`, `Semigroup.exists_neighborSet_union_subset_closedNeighborSet`.
- `Semigroup.NonUnitalPowerset`, `Semigroup.nonUnitalPowersetZeroDivisorGraphIso`, `Semigroup.nonUnitalPowerset_no_identity`, `Semigroup.nonUnitalFinThreeSet_connected_and_hasUniqueComplement_witness`.

**Sources**: [DeMeyer, McKenzie & Schneider 2002](https://doi.org/10.1007/s002330010128), *The zero-divisor graph of a commutative semigroup*; [DeMeyer & DeMeyer 2004](https://doi.org/10.1016/j.jalgebra.2004.08.028), *Zero divisor graphs of semigroups*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Clifford & Preston 1961](https://doi.org/10.1090/surv/007.1), *The Algebraic Theory of Semigroups, Volume I*


### Cycle Core and Degree-One Leaves in Semigroup Zero-Divisor Graphs

`PaperLib.GroupTheory.Semigroup.ZeroDivisorCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/ZeroDivisorCore.lean) · 16 public theorems · 0 definitions · 870 lines

This module proves the DeMeyer–DeMeyer cycle-core decomposition and degree-one pendant-leaf structure for the zero-divisor graph `Semigroup.zeroDivisorGraph S` of an arbitrary commutative semigroup with zero `S` (`[SemigroupWithZero S] [IsMulCommutative S]`, without finiteness assumptions):

1. **Every cycle edge and every core edge lies on a $3$- or $4$-cycle**: strong induction on cycle length shortens any simple cycle of length $\ge 5$ containing a fixed edge $s(u, v)$ into a simple $3$- or $4$-cycle containing $s(u, v)$, and every induced edge of `(Semigroup.zeroDivisorGraph S).core` likewise belongs to a simple $3$- or $4$-cycle. Consequently, `(Semigroup.zeroDivisorGraph S).core` is a union of triangles ($3$-cycles) and quadrilaterals ($4$-cycles) on both vertices and edges.
2. **Non-core vertices are pendant leaves**: if `G.coreSet.Nonempty`, then any vertex `a ∉ G.coreSet` has singleton neighborhood `G.neighborSet a = {b}` for a unique vertex `b ∈ G.coreSet`, so `Nat.card (G.neighborSet a) = 1` (and `G.degree a = 1` whenever `[Fintype (G.neighborSet a)]`).
3. **Concrete examples**:
- In `Semigroup.zeroDivisorGraph (Semigroup.InfSemigroup (Set (Fin 3)))`, the atoms `{i}` form a triangle inside `coreSet`, while the coatom `{0, 1}` lies outside `coreSet` and has degree `1` with unique neighbor `{2}`.
- In `Semigroup.zeroDivisorGraph (Semigroup.InfSemigroup (Set (Fin 2)))`, `coreSet = ∅` (demonstrating necessity of `coreSet.Nonempty`).
- In the strictly non-unital semigroup `Semigroup.NonUnitalPowerset (Fin 3)`, `coreSet` is nonempty and non-core vertices have degree `1`.

**Main results**

- `Semigroup.exists_triangle_or_fourCycle_of_mem_edges_isCycle`, `Semigroup.exists_triangle_or_fourCycle_of_mem_coreSet`, `Semigroup.mem_coreSet_iff_exists_triangle_or_fourCycle`, `Semigroup.mem_coreSet_iff_triangle_or_four_cycle_vertices`, `Semigroup.coreSet_eq_biUnion_triangle_or_fourCycle`: cycle-edge and vertex-level characterization of `coreSet` via $3$- and $4$-cycles.
- `Semigroup.exists_triangle_or_fourCycle_of_core_adj`, `Semigroup.core_adj_iff_exists_triangle_or_fourCycle`: characterization of induced edges of `core` via $3$- and $4$-cycles.
- `Semigroup.notMem_coreSet_of_neighborSet_subset_singleton`, `Semigroup.neighborSet_eq_singleton_of_adj_coreSet_of_notMem_coreSet`, `Semigroup.existsUnique_adj_coreSet_of_notMem_coreSet`, `Semigroup.existsUnique_adj_of_notMem_coreSet`, `Semigroup.natCard_neighborSet_eq_one_of_notMem_coreSet`, `Semigroup.degree_eq_one_of_notMem_coreSet`: pendant degree-one leaf structure outside `coreSet`.
- `Semigroup.InfSemigroup.finThree_coreSet_and_degree_one_witness`, `Semigroup.InfSemigroup.finTwo_coreSet_eq_empty`, `Semigroup.nonUnitalFinThree_coreSet_and_degree_one_witness`: finite and non-unital examples.

**Sources**: [DeMeyer & DeMeyer 2004](https://doi.org/10.1016/j.jalgebra.2004.08.028), *Zero divisor graphs of semigroups*; [DeMeyer, McKenzie & Schneider 2002](https://doi.org/10.1007/s002330010128), *The zero-divisor graph of a commutative semigroup*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*


### Zero-Simple Inverse Semigroups, Brandt–Rees Characterization, and $E^*$-Unitary Structure

`PaperLib.GroupTheory.Semigroup.ZeroInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Semigroup/ZeroInverse.lean) · 49 public theorems · 12 definitions · 1,135 lines

This module develops the structure theory of inverse semigroups with an absorbing zero element under standard Lean axioms, following Howie (1995, Chapters 3 and 5) and Lawson (1998, Chapters 3 and 9):

1. **$0$-simplicity, categoricality at zero, and $0$-primitive idempotents** (`Semigroup.IsZeroSimple`, `Semigroup.isZeroSimple_iff_forall_exists_mul_eq`, `Semigroup.IsCategoricalAtZero`, `Semigroup.IsZeroPrimitiveIdempotent`): two-sided ideal and principal-factor characterizations of $0$-simple inverse semigroups, categoricality at zero, $0$-primitivity of nonzero idempotents, and invariance under zero-preserving multiplicative equivalences.
2. **$E^*$-unitary and strongly $E^*$-unitary inverse semigroups** (`InverseSemigroup.IsEStarUnitary`, `InverseSemigroup.IsZeroHom`, `InverseSemigroup.IsIdempotentPure`, `InverseSemigroup.IsStronglyEStarUnitary`, `InverseSemigroup.IsStronglyEStarUnitary.isEStarUnitary`, `InverseSemigroup.isStronglyEStarUnitary_of_zeroHom`): $E^*$-unitarity in terms of the natural partial order and idempotent products, $0$-morphisms and idempotent-pure maps into groups with zero $G^0$, preservation of involution on nonzero elements, universe-lowering presentation of strongly $E^*$-unitary witnesses via free groups, and the implication from strong $E^*$-unitarity to $E^*$-unitarity.
3. **Brandt–Rees characterization and concrete witnesses** (`Semigroup.BrandtSemigroup.isZeroSimple`, `Semigroup.BrandtSemigroup.isCategoricalAtZero`, `Semigroup.BrandtSemigroup.isZeroPrimitiveIdempotent_idem`, `Semigroup.BrandtSemigroup.isStronglyEStarUnitary`, `InverseSemigroup.isBrandtChar_iff`, `Semigroup.BrandtSemigroup.zero_inverse_witness_brandt_int_fin2`, `InverseSemigroup.exists_finite_not_isEStarUnitary`): the Brandt–Rees theorem identifying $0$-simple inverse semigroups possessing a $0$-primitive idempotent with Brandt semigroups $\mathcal{B}^0(G, I)$, strong $E^*$-unitarity of every Brandt semigroup via $G \times F(I)$, a positive witness on `BrandtSemigroup (Multiplicative ℤ) (Fin 2)`, and a finite $4$-element Clifford inverse monoid with zero separating $E^*$-unitarity from general inverse semigroups with zero.

**Main declarations**

- `Semigroup.IsZeroSimple`, `Semigroup.isZeroSimple_def`, `Semigroup.isZeroSimple_iff`, `Semigroup.IsZeroSimple.exists_mul_ne_zero`, `Semigroup.IsZeroSimple.twoSidedIdeal_eq`, `Semigroup.isZeroSimple_iff_forall_exists_mul_eq`, `MulEquiv.isZeroSimple_iff`.
- `Semigroup.IsCategoricalAtZero`, `Semigroup.isCategoricalAtZero_def`, `Semigroup.isCategoricalAtZero_iff`, `Semigroup.IsCategoricalAtZero.mul_mul_ne_zero`, `MulEquiv.isCategoricalAtZero_iff`.
- `Semigroup.IsZeroPrimitiveIdempotent`, `Semigroup.isZeroPrimitiveIdempotent_def`, `Semigroup.isZeroPrimitiveIdempotent_iff`, `Semigroup.IsZeroPrimitiveIdempotent.map_mulEquiv`.
- `InverseSemigroup.IsEStarUnitary`, `InverseSemigroup.isEStarUnitary_def`, `InverseSemigroup.isEStarUnitary_iff`, `InverseSemigroup.isEStarUnitary_iff_mul_mem_idempotents`, `MulEquiv.isEStarUnitary_iff`.
- `InverseSemigroup.IsZeroHom`, `InverseSemigroup.isZeroHom_def`, `InverseSemigroup.isZeroHom_iff`, `InverseSemigroup.IsZeroHom.map_zero`, `InverseSemigroup.IsZeroHom.eq_zero_of_map_eq_zero`, `InverseSemigroup.IsZeroHom.map_mul_of_ne_zero`, `InverseSemigroup.IsZeroHom.map_star_withZero`.
- `InverseSemigroup.IsIdempotentPure`, `InverseSemigroup.isIdempotentPure_def`, `InverseSemigroup.isIdempotentPure_iff`, `InverseSemigroup.isIdempotentPure_withZero_iff_forall_isIdempotentElem`.
- `InverseSemigroup.IsStronglyEStarUnitary`, `InverseSemigroup.isStronglyEStarUnitary_def`, `InverseSemigroup.isStronglyEStarUnitary_iff`, `MulEquiv.isStronglyEStarUnitary_iff`, `InverseSemigroup.IsStronglyEStarUnitary.isEStarUnitary`, `InverseSemigroup.isStronglyEStarUnitary_of_zeroHom`.
- `Semigroup.BrandtSemigroup.isZeroSimple`, `Semigroup.BrandtSemigroup.isCategoricalAtZero`, `Semigroup.BrandtSemigroup.isZeroPrimitiveIdempotent_idem`, `Semigroup.BrandtSemigroup.isStronglyEStarUnitary`, `Semigroup.BrandtSemigroup.isEStarUnitary`, `InverseSemigroup.isBrandtChar_iff`, `Semigroup.BrandtSemigroup.zero_inverse_witness_brandt_int_fin2`, `InverseSemigroup.exists_finite_not_isEStarUnitary`.

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*; [Rees 1940](https://doi.org/10.1017/s0305004100017436), *On semi-groups*; [Clifford & Preston 1961](https://doi.org/10.1090/surv/007.1), *The Algebraic Theory of Semigroups, Volume I*


