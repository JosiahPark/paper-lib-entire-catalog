# Fin

Area `PaperLib.Data.Fin` of DeepMind's PaperLib: 9 modules, 397 public theorems, 64 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ColexRanking` | 80 | Bounded-Degree Multi-Index Simplices and Colexicographical Ranking |
| `DescendingSort` | 38 | Canonical Descending Tuple Rearrangement, Order-Statistic Duality, and Prefix-Sum Majorization |
| `GradedMultiIndex` | 49 | Graded Multi-Index Strata, Graded Colexicographical Ranking, and Coordinatewise Differences |
| `HorizonFlatten` | 48 | Finite-Horizon Tuple Flattening and Sequence Truncation-Extension |
| `MonomialCalculus` | 27 | Coordinate Partial Derivatives, Monomial Smoothness, and Moving-Center Calculus |
| `MonotoneCount` | 22 | Stars-and-Bars Enumeration of Monotone and Antitone Tuples and Rearrangement Uniqueness |
| `ParityCount` | 49 | Parity Subsets, Order Embeddings, and Counts in Finite Initial Intervals |
| `PowerSum` | 24 | Finite-Index Telescoping Sums, Faulhaber Identities, and Power-Sum Bounds |
| `ScaledMonomial` | 60 | Scaled Centered Monomials and Bounded-Degree Polynomial Bases |

### Bounded-Degree Multi-Index Simplices and Colexicographical Ranking

`PaperLib.Data.Fin.ColexRanking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Fin/ColexRanking.lean) · 80 public theorems · 14 definitions · 886 lines

This module develops the combinatorics and colexicographical linear indexing of bounded-degree multi-index simplices $I_N^d = \{\alpha \in \mathbb{N}_0^d \mid |\alpha| \le N\}$ on `MultiIndex d`:

1. **Bounded-degree multi-index simplex and rising-product identities**: the finite set `MultiIndex.degreeLeFinset` and subtype `MultiIndex.DegreeLeIndex` with distinguished origin `MultiIndex.zeroDegreeLe`, the stars-and-bars cardinality formula $|I_N^d| = \binom{N + d}{d}$, the canonical equivalence `MultiIndex.degreeLeEquivFinsupp` with `{s : Fin d →₀ ℕ // s.degree ≤ N}`, and the $0$-indexed, `Fin d`-indexed, and $1$-indexed rising-product factorial and characteristic-zero field quotient identities.
2. **Zero-extension along the final coordinate**: appending $0$ via `MultiIndex.snocZero` and `MultiIndex.snocZeroIndex`, injectivity and preservation of total degree and multi-index factorials, and the zero-extended predicate `MultiIndex.IsZeroExtended` with nontrivial positive and negative witnesses on $\mathbb{N}_0^2$.
3. **Colexicographical multi-index order and simplex ranking bijection**: highest-differing-index characterization and Boolean decision procedure `MultiIndex.colexLtBool`, initial-segment monotonicity of `MultiIndex.snocZero`, the canonical order isomorphism `MultiIndex.colexRankOrderIso` and bijection `MultiIndex.colexRankEquiv` (`MultiIndex.colexRank` and `MultiIndex.colexUnrank`) onto `Fin ((N + d).choose d)`, the predecessor-counting formula, dimension-stepping rank invariance under `MultiIndex.snocZeroIndex`, and concrete rank witnesses on $I_1^2$.

**Main declarations**

- `MultiIndex.degreeLeFinset`, `MultiIndex.DegreeLeIndex`, `MultiIndex.zeroDegreeLe`, `MultiIndex.card_degreeLeFinset_eq_choose`, `MultiIndex.card_degreeLeIndex`, `MultiIndex.degreeLeEquivFinsupp`: bounded-degree multi-index simplex, stars-and-bars cardinality $\binom{N + d}{d}$, and equivalence with bounded-degree finitely supported functions.
- `MultiIndex.factorial_mul_choose_add`, `MultiIndex.factorial_mul_choose_add_eq_prod_fin`, `MultiIndex.factorial_mul_choose_add_eq_prod_Icc`, `MultiIndex.cast_choose_add_eq_div_prod`, `MultiIndex.cast_choose_add_eq_div_prod_fin`, `MultiIndex.cast_choose_add_eq_div_prod_Icc`: rising-product factorial identities in $\mathbb{N}$ and quotient formulas over characteristic-zero fields.
- `MultiIndex.snocZero`, `MultiIndex.snocZeroIndex`, `MultiIndex.IsZeroExtended`: zero-extension of multi-indices along `Fin.snoc · 0`, bounded-degree restriction, and zero-extended predicate.
- `MultiIndex.toColex_lt_toColex_iff`, `MultiIndex.colexLtBool`, `MultiIndex.lt_toColex_snocZero_iff`, `MultiIndex.colexSimplexFinset`, `MultiIndex.degreeLeEquivColexSubtype`: colexicographical strict order characterization, computable decision test, and zero-extension initial-segment laws.
- `MultiIndex.colexRankOrderIso`, `MultiIndex.colexRankEquiv`, `MultiIndex.colexRank`, `MultiIndex.colexUnrank`, `MultiIndex.val_colexRank_eq_card_filter`, `MultiIndex.val_colexRank_snocZeroIndex`, `MultiIndex.val_colexRank_lt_choose_iff_last_eq_zero`, `MultiIndex.colexUnrank_eq_snocZeroIndex_of_lt`: canonical colexicographical simplex ranking and unranking maps, predecessor-counting formula, and dimension-stepping rank invariance.

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; Graham, Knuth & Patashnik 1994, *Concrete Mathematics: A Foundation for Computer Science*; [Bollobás 1986](https://openalex.org/W97263645), *Combinatorics: Set Systems, Hypergraphs, Families of Vectors, and Combinatorial Probability*


### Canonical Descending Tuple Rearrangement, Order-Statistic Duality, and Prefix-Sum Majorization

`PaperLib.Data.Fin.DescendingSort` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Fin/DescendingSort.lean) · 38 public theorems · 1 definitions · 432 lines

This module develops missing fixed-point and permutation characterizations for Mathlib's stable descending sort permutation `Tuple.sortDesc`, defines the canonical descending rearrangement `Tuple.descendingSort` on finite tuples $\mathrm{Fin}\,n \to \alpha$ over any `LinearOrder`, proves reversal duality with `TauCeti.orderStatistic` alongside superlevel counting characterizations and monotone covariance, exhibits concrete tie-breaking witnesses on $\mathrm{Fin}\,3$, and establishes top-$k$ subset-sum and `TauCeti.prefixSum` majorization inequalities over linearly ordered commutative additive monoids.

**Main declarations**

- `Tuple.sortDesc_eq_refl_iff_antitone`, `Tuple.comp_eq_comp_sortDesc_iff_antitone`, `Tuple.sortDesc_perm`, `Tuple.sortDesc_revPerm`, `Tuple.sortDesc_rev`, `Tuple.sortDesc_comp_sortDesc`: fixed-point, permutation, reversal, and idempotence characterizations for `Tuple.sortDesc`.
- `Tuple.descendingSort`, `Tuple.descendingSort_def`, `Tuple.descendingSort_apply`, `Tuple.descendingSort_symm_apply`: canonical descending rearrangement $f^{\downarrow} = f \circ \mathrm{sortDesc}(f)$ of a tuple $f : \mathrm{Fin}\,n \to \alpha$.
- `Tuple.antitone_descendingSort`, `Tuple.descendingSort_le_of_le`, `Tuple.comp_eq_descendingSort_iff_antitone`, `Tuple.descendingSort_eq_self_iff_antitone`, `Tuple.descendingSort_comp_perm`, `Tuple.sortDesc_descendingSort`, `Tuple.descendingSort_descendingSort`, `Tuple.multiset_map_descendingSort`, `Tuple.range_descendingSort`, `Tuple.descendingSort_eq_comp_sort_comp_rev`: antitonicity, permutation invariance, idempotence, multiset and range preservation, and ascending-sort reversal factorization.
- `Tuple.descendingSort_apply_eq_orderStatistic_rev`, `Tuple.orderStatistic_eq_descendingSort_rev`, `Tuple.descendingSort_zero`, `Tuple.descendingSort_last`, `Tuple.le_descendingSort_iff`, `Tuple.lt_descendingSort_iff`, `Tuple.descendingSort_comp_of_monotone`: reversal duality with `TauCeti.orderStatistic`, extreme-entry formulas, superlevel counting characterizations, and commutation with monotone maps.
- `Tuple.sortDesc_fin_three_tie_example`, `Tuple.descendingSort_fin_three_tie_example`: concrete stable tie-breaking witnesses on $\mathrm{Fin}\,3 \to \mathbb{N}$.
- `Tuple.sum_comp_descendingSort`, `Tuple.sum_descendingSort`, `Tuple.sum_comp_embedding_le_sum_descendingSort`, `Tuple.sum_comp_embedding_le_prefixSum_descendingSort`, `Tuple.prefixSum_le_prefixSum_descendingSort`, `Tuple.prefixSum_comp_perm_le_prefixSum_descendingSort`, `Tuple.sum_castLE_le_sum_descendingSort`, `Tuple.sum_finset_le_sum_descendingSort`, `Tuple.sum_finset_le_prefixSum_descendingSort`, `Tuple.prefixSum_lt_prefixSum_descendingSort_fin_three_witness`: sum invariance, greedy top-$k$ subset-sum and `TauCeti.prefixSum` majorization, and a strict-majorization witness on $\mathrm{Fin}\,3 \to \mathbb{Z}$.

**Sources**: [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*; Stanley 2012, *Enumerative Combinatorics, Volume 1*


### Graded Multi-Index Strata, Graded Colexicographical Ranking, and Coordinatewise Differences

`PaperLib.Data.Fin.GradedMultiIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Fin/GradedMultiIndex.lean) · 49 public theorems · 14 definitions · 802 lines

This module develops the degree-graded decomposition and graded colexicographical linear indexing of bounded-degree multi-index simplices $I_l^d = \{\alpha \in \mathbb{N}_0^d \mid |\alpha| \le l\}$ on `MultiIndex d` (building on `MultiIndex.degreeEqFinset` from `PaperLib.Data.Finset.MultiIndexOrder`):

1. **Exact-degree multi-index strata**: the subtype `MultiIndex.DegreeEqIndex`, the universal stars-and-bars cardinality identity $|{\{\alpha \in \mathbb{N}_0^d \mid |\alpha| = k\}}| = \binom{d + k - 1}{k}$ (valid for all $d, k \in \mathbb{N}$, including $d = 0$), and the hockey-stick summation identities `MultiIndex.sum_choose_degreeEq` and `MultiIndex.sum_fin_choose_degreeEq`.
2. **Within-stratum colexicographical ranking**: the colexicographical image `MultiIndex.colexEqSimplexFinset`, canonical order isomorphism `MultiIndex.colexEqRankOrderIso`, bijection `MultiIndex.colexEqRankEquiv`, and ranking/unranking maps `MultiIndex.colexEqRank` and `MultiIndex.colexEqUnrank` preserving the colexicographical order on each degree stratum.
3. **Graded colexicographical ranking on $I_l^d$**: the disjoint-union decomposition `MultiIndex.gradedSigmaEquiv`, block-sum equivalence `MultiIndex.gradedRankEquiv`, and graded ranking bijection `MultiIndex.gradedDegreeLeRankEquiv` (`MultiIndex.gradedDegreeLeRank` and `MultiIndex.gradedDegreeLeUnrank`), together with its graded colexicographical order characterization, initial-segment compatibility under the degree-stepping embedding `MultiIndex.degreeLeCastLe`, and threshold characterization `MultiIndex.val_gradedDegreeLeRank_lt_choose_iff_degree_le`.
4. **Coordinatewise integer differences**: `MultiIndex.intDiff` and the strict colexicographical order-reversal lemma `MultiIndex.colex_intDiff_lt_of_toColex_lt`, accompanied by concrete ranking and difference witnesses.

**Main declarations**

- `MultiIndex.DegreeEqIndex`, `MultiIndex.card_degreeEqFinset`, `MultiIndex.card_degreeEqIndex`, `MultiIndex.sum_choose_degreeEq`, `MultiIndex.sum_fin_choose_degreeEq`: exact-degree multi-index strata and hockey-stick identities.
- `MultiIndex.colexEqSimplexFinset`, `MultiIndex.degreeEqEquivColexSubtype`, `MultiIndex.colexEqRankOrderIso`, `MultiIndex.colexEqRankEquiv`, `MultiIndex.colexEqRank`, `MultiIndex.colexEqUnrank`: colexicographical ranking within each exact-degree stratum.
- `MultiIndex.gradedSigmaEquiv`, `MultiIndex.gradedRankEquiv`, `MultiIndex.gradedDegreeLeRankEquiv`, `MultiIndex.gradedDegreeLeRank`, `MultiIndex.gradedDegreeLeUnrank`, `MultiIndex.degreeLeCastLe`, `MultiIndex.gradedDegreeLeRank_lt_iff`, `MultiIndex.gradedDegreeLeRank_degreeLeCastLe`, `MultiIndex.val_gradedDegreeLeRank_lt_choose_iff_degree_le`: graded colexicographical ranking and initial-segment compatibility across degree bounds.
- `MultiIndex.intDiff`, `MultiIndex.colex_intDiff_lt_of_toColex_lt`: coordinatewise integer differences and colexicographical order reversal.

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; Graham, Knuth & Patashnik 1994, *Concrete Mathematics: A Foundation for Computer Science*; [Cox, Little & O'Shea 1997](https://doi.org/10.1007/978-1-4757-2693-0), *Ideals, varieties, and algorithms - an introduction to computational algebraic geometry and commutative algebra*


### Finite-Horizon Tuple Flattening and Sequence Truncation-Extension

`PaperLib.Data.Fin.HorizonFlatten` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Fin/HorizonFlatten.lean) · 48 public theorems · 13 definitions · 548 lines

This module develops operations, bijections, additive equivalences, big-operator identities, idempotent finite-horizon projections, and $R$-linear equivalences for truncating discrete-time trajectories $\mathbb{N} \to \iota \to \alpha$ to $N$-step product-indexed windows, extending finite-horizon families by zero, and flattening product-indexed or curried block families along `finProdFinEquiv`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Fin.concatNatZero`, `PaperLib.Fin.concatNatSucc`: initial and unit-shifted $N$-step horizon truncations of sequences $\mathbb{N} \to \iota \to \alpha$ into $\mathrm{Fin}\,N \times \iota \to \alpha$.
- `PaperLib.Fin.flattenEquiv`, `PaperLib.Fin.flattenHorizonEquiv`: type-level flattening bijections onto $\mathrm{Fin}\,(N \cdot d) \to \alpha$ via `finProdFinEquiv` and `Equiv.curry`.
- `PaperLib.Fin.extendFinZero`: zero-padded sequence extension forming a right inverse to `PaperLib.Fin.concatNatZero`.
- `PaperLib.Fin.flattenAddEquiv`, `PaperLib.Fin.flattenHorizonAddEquiv`: additive flattening equivalences over any type with `Add`.
- `PaperLib.Fin.concatNatZeroLinearMap`, `PaperLib.Fin.concatNatSuccLinearMap`, `PaperLib.Fin.extendFinZeroLinearMap`, `PaperLib.Fin.horizonProjLinearMap`: $R$-linear truncation, zero-extension, and idempotent finite-horizon projection homomorphisms.
- `PaperLib.Fin.flattenLinearEquiv`, `PaperLib.Fin.flattenHorizonLinearEquiv`: $R$-linear flattening equivalences over any semiring $R$ and $R$-module $M$.

**Main results**

- `PaperLib.Fin.concatNatZero_extendFinZero`, `PaperLib.Fin.leftInverse_concatNatZero_extendFinZero`, `PaperLib.Fin.extendFinZero_injective`: split retraction and injectivity laws for zero-padded extension.
- `PaperLib.Fin.prod_flattenEquiv`, `PaperLib.Fin.sum_flattenEquiv`, `PaperLib.Fin.prod_flattenHorizonEquiv`, `PaperLib.Fin.sum_flattenHorizonEquiv`: finite product and sum invariance under flattening.
- `PaperLib.Fin.concatNatZeroLinearMap_comp_extendFinZeroLinearMap`, `PaperLib.Fin.horizonProjLinearMap_comp_self`: $R$-linear retraction and idempotence of the finite-horizon projection on $\mathbb{N} \to \iota \to M$.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1-3*


### Coordinate Partial Derivatives, Monomial Smoothness, and Moving-Center Calculus

`PaperLib.Data.Fin.MonomialCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Fin/MonomialCalculus.lean) · 27 public theorems · 2 definitions · 447 lines

This module develops coordinate and mixed multi-index partial derivative operators over nontrivially normed fields, separated-product differentiation, smoothness and derivative recurrences for anisotropic, isotropic, and divided-power scaled centered monomials, Kronecker-delta center duality, and moving-center trajectory chain rules:

1. **Coordinate and multi-index partial derivatives**: `MultiIndex.coordDeriv` and `MultiIndex.iteratedCoordDeriv` for functions into any normed space over a nontrivially normed field, scalar-linearity laws, and separated-product differentiation (`MultiIndex.coordDeriv_prod`, `MultiIndex.iteratedCoordDeriv_prod`).
2. **Smoothness and first-order coordinate recurrences**: $C^n$-smoothness of `MultiIndex.anisotropicMonomial`, `MultiIndex.scaledMonomial`, and `MultiIndex.taylorMonomial` on product coordinate spaces and `EuclideanSpace 𝕜 (Fin d)`, together with `MultiIndex.coordDeriv_anisotropicMonomial`, `MultiIndex.coordDeriv_scaledMonomial`, characteristic-free vanishing `MultiIndex.coordDeriv_taylorMonomial_of_eq_zero`, and characteristic-zero shift `MultiIndex.coordDeriv_taylorMonomial`.
3. **Center-derivative duality and moving-center chain rules**: normalized Kronecker-delta duality `MultiIndex.pow_mul_iteratedCoordDeriv_taylorMonomial_self`, the anisotropic moving-center trajectory chain rule `MultiIndex.hasDerivAt_anisotropicMonomial_moving_center` and its isotropic specialization `MultiIndex.hasDerivAt_scaledMonomial_moving_center`, and a concrete diagonal and off-diagonal witness `MultiIndex.pow_mul_iteratedCoordDeriv_taylorMonomial_fin_two_real` on `Fin 2 → ℝ`.

**Main declarations**

- `MultiIndex.coordDeriv`, `MultiIndex.iteratedCoordDeriv`, `MultiIndex.coordDeriv_prod`, `MultiIndex.iteratedCoordDeriv_prod`.
- `MultiIndex.contDiff_anisotropicMonomial`, `MultiIndex.contDiff_scaledMonomial`, `MultiIndex.contDiff_taylorMonomial`, `MultiIndex.contDiff_anisotropicMonomial_euclideanSpace`, `MultiIndex.contDiff_scaledMonomial_euclideanSpace`, `MultiIndex.contDiff_taylorMonomial_euclideanSpace`.
- `MultiIndex.coordDeriv_anisotropicMonomial`, `MultiIndex.coordDeriv_scaledMonomial`, `MultiIndex.coordDeriv_taylorMonomial_of_eq_zero`, `MultiIndex.coordDeriv_taylorMonomial`.
- `MultiIndex.pow_mul_iteratedCoordDeriv_taylorMonomial_self`, `MultiIndex.hasDerivAt_anisotropicMonomial_moving_center`, `MultiIndex.hasDerivAt_scaledMonomial_moving_center`, `MultiIndex.pow_mul_iteratedCoordDeriv_taylorMonomial_fin_two_real`.

**Sources**: [H\"ormander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The analysis of linear partial differential operators. I: Distribution theory and Fourier analysis*; Bourbaki 1990, *Algebra. II. Chapters 4–7*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Stars-and-Bars Enumeration of Monotone and Antitone Tuples and Rearrangement Uniqueness

`PaperLib.Data.Fin.MonotoneCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Fin/MonotoneCount.lean) · 22 public theorems · 3 definitions · 347 lines

This module establishes the order-reversal bijection between antitone and monotone finite tuples over a preorder, constructs the canonical stars-and-bars bijections between monotone (and antitone) $n$-tuples over a linear order and the $n$-th symmetric power `Sym α n`, derives the closed-form binomial counts $\binom{|\alpha| + n - 1}{n}$ (and $\binom{k + n - 1}{n}$ for `Fin n → Fin k`), characterizes equality of `Tuple.descendingSort` rearrangements via index permutations, list permutations, and multisets, and provides concrete benchmark and separation examples on `Fin 2`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Tuple.antitoneEquivMonotone`: order-reversal equivalence `{ f : Fin n → α // Antitone f } ≃ { f : Fin n → α // Monotone f }` sending `f` to `f ∘ Fin.rev`.
- `Tuple.monotoneEquivSym`: canonical stars-and-bars equivalence `{ f : Fin n → α // Monotone f } ≃ Sym α n` via multiset formation and sorted-list indexing.
- `Tuple.antitoneEquivSym`: composed stars-and-bars equivalence `{ f : Fin n → α // Antitone f } ≃ Sym α n`.

**Main results**

- `Tuple.antitoneEquivMonotone_def`, `Tuple.antitoneEquivMonotone_apply`, `Tuple.antitoneEquivMonotone_symm_apply`: definitional characterization and pointwise evaluation lemmas for `Tuple.antitoneEquivMonotone`.
- `Tuple.coe_monotoneEquivSym`, `Tuple.monotoneEquivSym_symm_apply`, `Tuple.ofFn_monotoneEquivSym_symm`, `Tuple.antitoneEquivSym_def`, `Tuple.coe_antitoneEquivSym`, `Tuple.antitoneEquivSym_symm_apply`: multiset coercions, sorted-list characterizations, and inverse evaluation lemmas for `Tuple.monotoneEquivSym` and `Tuple.antitoneEquivSym`.
- `Tuple.card_antitone_eq_card_monotone`, `Tuple.card_monotone_eq_choose`, `Tuple.card_antitone_eq_choose`, `Tuple.card_monotone_fin_eq_choose`, `Tuple.card_antitone_fin_eq_choose`: preorder cardinality equality and stars-and-bars binomial formulas $\binom{|\alpha| + n - 1}{n}$ and $\binom{k + n - 1}{n}$.
- `Tuple.antitone_eq_of_comp_perm`, `Tuple.monotone_eq_of_comp_perm`, `Tuple.descendingSort_eq_iff_exists_perm`, `Tuple.descendingSort_eq_iff_list_perm`, `Tuple.descendingSort_eq_iff_multiset_eq`: permutation uniqueness for antitone and monotone tuples and characterization of `Tuple.descendingSort` equality via index permutations, `List.Perm`, and multisets.
- `Tuple.card_antitone_fin_two_three`, `Tuple.card_antitone_fin_two_three_lt`, `Tuple.exists_descendingSort_ne_fin_two`: concrete benchmark cardinality $6 < 9$ on `Fin 2 → Fin 3` and permutation/non-permutation separation examples on `Fin 2 → ℕ`.

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Aigner 1997](https://doi.org/10.1007/978-3-642-59101-3), *Combinatorial theory*


### Parity Subsets, Order Embeddings, and Counts in Finite Initial Intervals

`PaperLib.Data.Fin.ParityCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Fin/ParityCount.lean) · 49 public theorems · 4 definitions · 451 lines

This module formalizes the subsets `PaperLib.Fin.evenSubFinset` and `PaperLib.Fin.oddSubFinset` of even-valued and odd-valued indices in $\mathrm{Fin}\,n$, the strictly increasing order embeddings `PaperLib.Fin.evenIndexEmb` and `PaperLib.Fin.oddIndexEmb`, parity product and sum decompositions over arbitrary commutative monoids, and exact cardinality formulas together with specializations to $2m$, $2m + 1$, and $2m - 2$ ($1 \le m$). All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Fin.evenSubFinset`, `PaperLib.Fin.oddSubFinset`: finsets of even-valued ($j \bmod 2 = 0$) and odd-valued ($j \bmod 2 = 1$) elements of $\mathrm{Fin}\,n$.
- `PaperLib.Fin.evenIndexEmb`, `PaperLib.Fin.oddIndexEmb`: strictly increasing order embeddings $\mathrm{Fin}\,\lfloor (n + 1) / 2 \rfloor \hookrightarrow \mathrm{Fin}\,n$ ($i \mapsto 2i$) and $\mathrm{Fin}\,\lfloor n / 2 \rfloor \hookrightarrow \mathrm{Fin}\,n$ ($i \mapsto 2i + 1$).

**Main results**

- `PaperLib.Fin.mem_evenSubFinset`, `PaperLib.Fin.mem_oddSubFinset`, `PaperLib.Fin.mem_evenSubFinset_iff_even`, `PaperLib.Fin.mem_oddSubFinset_iff_odd`, `PaperLib.Fin.evenSubFinset_eq_filter_mod_two_eq_zero`, `PaperLib.Fin.oddSubFinset_eq_filter_mod_two_eq_one`, `PaperLib.Fin.evenSubFinset_eq_filter_mod_two_ne_one`, `PaperLib.Fin.evenSubFinset_eq_filter_even`, `PaperLib.Fin.oddSubFinset_eq_filter_odd`: membership and filter characterizations of `PaperLib.Fin.evenSubFinset` and `PaperLib.Fin.oddSubFinset`.
- `PaperLib.Fin.evenSubFinset_disjoint_oddSubFinset`, `PaperLib.Fin.evenSubFinset_union_oddSubFinset`, `PaperLib.Fin.compl_evenSubFinset`, `PaperLib.Fin.compl_oddSubFinset`, `PaperLib.Fin.map_evenIndexEmb_univ`, `PaperLib.Fin.map_oddIndexEmb_univ`, `PaperLib.Fin.evenSubFinset_eq_empty_iff`, `PaperLib.Fin.oddSubFinset_eq_empty_iff`: disjointness, union partition, complement duality, order-embedding images, and empty/nonempty characterizations.
- `PaperLib.Fin.prod_univ_eq_prod_evenSubFinset_mul_prod_oddSubFinset`, `PaperLib.Fin.sum_univ_eq_sum_evenSubFinset_add_sum_oddSubFinset`, `PaperLib.Fin.prod_evenSubFinset_eq_prod_fin`, `PaperLib.Fin.sum_evenSubFinset_eq_sum_fin`, `PaperLib.Fin.prod_oddSubFinset_eq_prod_fin`, `PaperLib.Fin.sum_oddSubFinset_eq_sum_fin`, `PaperLib.Fin.prod_univ_eq_prod_evenIndexEmb_mul_prod_oddIndexEmb`, `PaperLib.Fin.sum_univ_eq_sum_evenIndexEmb_add_sum_oddIndexEmb`: parity splitting and order-embedding reindexing of products and sums over $\mathrm{Fin}\,n$.
- `PaperLib.Fin.card_oddSubFinset`, `PaperLib.Fin.card_evenSubFinset`, `PaperLib.Fin.card_evenSubFinset_two_mul`, `PaperLib.Fin.card_oddSubFinset_two_mul`, `PaperLib.Fin.card_evenSubFinset_two_mul_add_one`, `PaperLib.Fin.card_oddSubFinset_two_mul_add_one`, `PaperLib.Fin.card_evenSubFinset_two_mul_sub_two`, `PaperLib.Fin.card_oddSubFinset_two_mul_sub_two`: exact parity cardinalities $\lfloor n / 2 \rfloor$ and $\lfloor (n + 1) / 2 \rfloor$ and specializations at $2m$, $2m + 1$, and $2m - 2$.
- `PaperLib.Fin.card_filter_mod_two_eq_one`, `PaperLib.Fin.card_filter_mod_two_eq_zero`, `PaperLib.Fin.card_filter_not_mod_two_eq_one`, `PaperLib.Fin.card_filter_odd`, `PaperLib.Fin.card_filter_even`, `PaperLib.Fin.card_filter_mod_two_eq_one_two_mul_add_one`, `PaperLib.Fin.card_filter_mod_two_eq_zero_two_mul_add_one`, `PaperLib.Fin.card_filter_not_mod_two_eq_one_two_mul_add_one`: filter cardinality formulas on $\mathrm{Fin}\,n$ and $\mathrm{Fin}\,(2m + 1)$.

**Sources**: Knuth 1997, *The Art of Computer Programming. Vol. 1: Fundamental Algorithms*; Bourbaki 1998, *Algebra. I. Chapters 1-3*


### Finite-Index Telescoping Sums, Faulhaber Identities, and Power-Sum Bounds

`PaperLib.Data.Fin.PowerSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Fin/PowerSum.lean) · 24 public theorems · 0 definitions · 363 lines

This module establishes finite-index forward and backward telescoping difference sums over `Fin m` in additive commutative groups (extending `TauCeti.Algebra.BigOperators.Fin`), denominator-free shifted, unshifted, and odd-square Faulhaber polynomial identities up to degree `3` over associative and non-associative semirings and rings (reusing `TauCeti.Algebra.BigOperators.Intervals`), exact rational closed forms over arbitrary division rings of characteristic zero, and monomial drift upper bounds together with sharpness witnesses over strictly ordered fields.

**Main results**

- `PaperLib.Fin.sum_fin_sub_eq`, `PaperLib.Fin.sum_fin_sub_eq'`: forward and backward telescoping difference sums on `Fin m` in any additive commutative group.
- `PaperLib.Fin.two_mul_sum_fin_val_add_one`, `PaperLib.Fin.six_mul_sum_fin_val_add_one_sq`, `PaperLib.Fin.four_mul_sum_fin_val_add_one_cube`: shifted denominator-free Faulhaber polynomial identities for `∑ i : Fin m, ((i.val : R) + 1) ^ p` (`p = 1, 2, 3`) in non-associative and associative semirings.
- `PaperLib.Fin.two_mul_sum_fin_val`, `PaperLib.Fin.six_mul_sum_fin_val_sq`, `PaperLib.Fin.three_mul_sum_fin_two_mul_val_add_one_sq`, `PaperLib.Fin.four_mul_sum_fin_val_cube`: unshifted and odd-square denominator-free Faulhaber polynomial identities in non-associative and associative rings.
- `PaperLib.Fin.sum_fin_val_eq`, `PaperLib.Fin.sum_fin_val_add_one_eq`, `PaperLib.Fin.sum_fin_val_sq_eq`, `PaperLib.Fin.sum_fin_val_add_half_sq_eq`, `PaperLib.Fin.sum_fin_val_add_one_sq_eq`, `PaperLib.Fin.sum_fin_val_cube_eq`, `PaperLib.Fin.sum_fin_val_add_one_cube_eq`: exact closed forms for unshifted, half-shifted, and unit-shifted power sums over any division ring of characteristic zero.
- `PaperLib.Fin.sum_fin_val_le_sq_div_two`, `PaperLib.Fin.half_sq_sub_add_le_sq`, `PaperLib.Fin.sum_fin_val_sq_le_cube_div_three`, `PaperLib.Fin.sum_fin_val_sq_le_cube_div_two`, `PaperLib.Fin.sum_fin_val_add_half_sq_le_cube_div_three`, `PaperLib.Fin.sum_fin_val_add_half_sq_le_cube_div_two`, `PaperLib.Fin.sum_fin_val_add_one_sq_le`, `PaperLib.Fin.gt_five_eighths_sum_fin_one_val_add_one_sq`: monomial upper bounds over strictly ordered fields and sharpness of `2 ≤ m` for the `(5 / 8) * m ^ 3` unit-shifted quadratic bound.

**Sources**: Knuth 1997, *The Art of Computer Programming. Vol. 1: Fundamental Algorithms*; [Orosi 2018](https://zbmath.org/?q=an%3A1411.41023), *A simple derivation of Faulhaber's formula*; Bourbaki 1998, *Algebra. I. Chapters 1-3*


### Scaled Centered Monomials and Bounded-Degree Polynomial Bases

`PaperLib.Data.Fin.ScaledMonomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Fin/ScaledMonomial.lean) · 60 public theorems · 13 definitions · 625 lines

This module develops anisotropic, isotropic, and divided-power scaled centered monomials over fields, their formal counterparts in `MvPolynomial.restrictTotalDegree`, colexicographically indexed basis families, and formal and functional polynomial bases:

1. **Scaled centered monomials**: `MultiIndex.anisotropicMonomial`, `MultiIndex.scaledMonomial`, and `MultiIndex.taylorMonomial` over arbitrary fields, center Kronecker-delta identities, exponent multiplicativity, `Fin.snoc` factorization, `MultiIndex.snocZero` invariance, and trace laws.
2. **Formal polynomials and colexicographical families**: `MultiIndex.anisotropicMvPolynomial` and `MultiIndex.taylorMvPolynomial` in `MvPolynomial.restrictTotalDegree (Fin d) K N`, together with `MultiIndex.colexAnisotropicBasis` and `MultiIndex.colexScaledBasis`.
3. **Bounded-degree polynomial bases, linear independence, and unique reproduction**: `MultiIndex.colexAnisotropicMvBasis`, `MultiIndex.colexScaledMvBasis`, `MultiIndex.anisotropicMvBasis`, `MultiIndex.scaledMvBasis`, and `MultiIndex.taylorMvBasis`, functional linear independence and unique polynomial reproduction over infinite and characteristic-zero fields, and a concrete reproduction witness on `Fin 2 → ℚ`.

**Main declarations**

- `MultiIndex.anisotropicMonomial`, `MultiIndex.scaledMonomial`, `MultiIndex.taylorMonomial`, `MultiIndex.scaledMonomial_eq_inv_pow_mul_monomial`, `MultiIndex.factorial_mul_taylorMonomial`.
- `MultiIndex.anisotropicMvPolynomial`, `MultiIndex.taylorMvPolynomial`, `MultiIndex.totalDegree_anisotropicMvPolynomial_le`, `MultiIndex.totalDegree_taylorMvPolynomial_le`, `MultiIndex.colexAnisotropicBasis`, `MultiIndex.colexScaledBasis`.
- `MultiIndex.colexAnisotropicMvBasis`, `MultiIndex.colexScaledMvBasis`, `MultiIndex.anisotropicMvBasis`, `MultiIndex.scaledMvBasis`, `MultiIndex.taylorMvBasis`.
- `MultiIndex.linearIndependent_anisotropicMonomial`, `MultiIndex.linearIndependent_scaledMonomial`, `MultiIndex.linearIndependent_taylorMonomial`, `MultiIndex.linearIndependent_colexAnisotropicBasis`, `MultiIndex.linearIndependent_colexScaledBasis`, `MultiIndex.existsUnique_colexAnisotropicBasis_coeffs`, `MultiIndex.existsUnique_colexScaledBasis_coeffs`, `MultiIndex.exists_fin_two_rat_colexScaledBasis_reproduction`.

**Sources**: [Cox, Little & O'Shea 1997](https://doi.org/10.1007/978-1-4757-2693-0), *Ideals, varieties, and algorithms - an introduction to computational algebraic geometry and commutative algebra*; Bourbaki 1990, *Algebra. II. Chapters 4–7*; Stanley 2012, *Enumerative Combinatorics, Volume 1*


