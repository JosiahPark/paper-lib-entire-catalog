# Sortable Ideal

Area `PaperLib.RingTheory.SortableIdeal` of DeepMind's PaperLib: 13 modules, 268 public theorems, 55 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnalyticSpread` | 4 | Linear and Affine Rank Formulas for Graded Analytic Spread |
| `CliqueBasis` | 7 | Chordal Edge Bounds and Pure Maximal Clique Bases for Sortable Graphs |
| `CliqueWeight` | 19 | Clique Linear Independence, Uniqueness, and Quadratic Weight Sorting |
| `Equigenerated` | 24 | Equigenerated Monomial Ideals and Minimal Generator Counts |
| `FiberCone` | 20 | Graded Fiber Cones and Toric Presentations of Equigenerated Monomial Ideals |
| `Freiman` | 13 | Sortability of `t`-Spread Principal Borel Ideals and Herzog–Zhu's Sortable Freiman Theorem |
| `FreimanInequality` | 6 | Freiman's Affine Inequality and Freiman Monomial Ideals |
| `PrefixSum` | 22 | Prefix Cumulative Sums and Sorted Variable Tuples on `Fin n →₀ ℕ` |
| `PrincipalBorel` | 30 | Principal `t`-Spread Borel Ideals and Minimal Generator Basis |
| `Shelling` | 2 | Brugesser–Mani Shelling Chordality and Herzog–Zhu Sortable Graph Equivalence |
| `ShellingOrder` | 1 | Brugesser–Mani Lower-Hull Shelling Order for Sortable Exponent Graphs |
| `Sorting` | 52 | Sturmfels's Sorting Operator, Sorted Graphs, and Sortable Ideals |
| `TSpread` | 68 | `t`-Spread Monomials and `t`-Spread Strongly Stable Ideals |

### Linear and Affine Rank Formulas for Graded Analytic Spread

`PaperLib.RingTheory.SortableIdeal.AnalyticSpread` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SortableIdeal/AnalyticSpread.lean) · 4 public theorems · 1 definitions · 326 lines

For any equigenerated monomial ideal `I` of positive degree `1 ≤ d` in `MvPolynomial (Fin n) K` over a field `K`, this module proves that the graded analytic spread `gradedAnalyticSpread I` equals the rational linear rank `Module.finrank ℚ (Submodule.span ℚ (expToRat '' minExp(I)))` and, when `minimalMonomialExponents I` is nonempty, `Module.finrank ℚ (vectorSpan ℚ (expToRat '' minExp(I))) + 1`, together with the upper bounds `gradedAnalyticSpread I ≤ monomialGenCount I` and `(gradedAnalyticSpread I).choose 2 ≤ gradedAnalyticSpread I * monomialGenCount I`.

**Main declarations**

- `MvPolynomial.gradedAnalyticSpread_eq_finrank_span_rat`: rational linear-rank formula `ℓ(I) = dim_ℚ span_ℚ(B)`.
- `MvPolynomial.gradedAnalyticSpread_le_monomialGenCount`: analytic spread bound `ℓ(I) ≤ μ(I)`.
- `MvPolynomial.choose_two_le_mul_monomialGenCount`: binomial bound `choose(ℓ(I), 2) ≤ ℓ(I) μ(I)`.
- `MvPolynomial.gradedAnalyticSpread_eq_finrank_vectorSpan_add_one`: rational affine-rank formula `ℓ(I) = 1 + aff.dim_ℚ(B)`.

**Sources**: [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Huneke & Swanson 2006](https://openalex.org/W584788542), *Integral closure of ideals, rings, and modules*; [Herzog, Mohammadi Saem & Zamani 2019](https://doi.org/10.1142/s0218196719500309), *The number of generators of the powers of an ideal*


### Chordal Edge Bounds and Pure Maximal Clique Bases for Sortable Graphs

`PaperLib.RingTheory.SortableIdeal.CliqueBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SortableIdeal/CliqueBasis.lean) · 7 public theorems · 0 definitions · 522 lines

Establishes the extremal edge bound for finite chordal simple graphs and proves that in the sorted graph of any `d`-sortable finite exponent set `B` (`1 ≤ d`), every inclusion-maximal clique spans the rational linear hull of `B` and has uniform cardinality `(sortedExpGraph B).cliqueNum`.

**Main declarations**

- `SimpleGraph.exists_maximal_isClique_superset`
- `SimpleGraph.IsChordal.card_edgeFinset_add_choose_cliqueNum_le`
- `Finsupp.pos_of_isSortableExpFinset_nonempty`
- `Finsupp.IsSortableExpFinset.span_coe_rat_eq_of_maximal_isClique`
- `Finsupp.IsSortableExpFinset.card_eq_finrank_of_maximal_isClique`
- `Finsupp.IsSortableExpFinset.cliqueNum_sortedExpGraph_eq_finrank`
- `Finsupp.IsSortableExpFinset.card_eq_cliqueNum_of_maximal_isClique`

**Sources**: [Sturmfels 1995](https://doi.org/10.1090/ulect/008), *Gröbner Bases and Convex Polytopes*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Herzog & Zhu 2020](https://doi.org/10.1134/s0001434620050259), *Sortable Freiman Ideals*


### Clique Linear Independence, Uniqueness, and Quadratic Weight Sorting

`PaperLib.RingTheory.SortableIdeal.CliqueWeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SortableIdeal/CliqueWeight.lean) · 19 public theorems · 3 definitions · 582 lines

For `d`-sortable exponent sets `B : Finset (Fin n →₀ ℕ)` and their sorted graphs `sortedExpGraph B`, this module establishes:

- rational linear independence of prefix-sum and exponent vectors for pairwise sorted sets and cliques (`Finsupp.linearIndependent_prefixExpSum_of_pairwise_isSortedExpPair`, `Finsupp.linearIndependent_coe_rat_of_isClique`);
- balanced `k`-tuple clique uniqueness (`Finsupp.sum_support_smul_add`, `Finsupp.sum_support_smul_single`, `Finsupp.eq_of_isClique_of_degree_eq_of_sum_smul_eq`, `Finsupp.eq_of_isClique_of_sum_smul_eq`);
- the positive-integer quadratic sorting weight `Finsupp.sortQuadWeight` and its strict decrease on unsorted pairs (`Finsupp.sortQuadWeight_sortExpPair_lt`);
- minimum-weight clique sorting `Finsupp.cliqueSort`, establishing existence, uniqueness, and weak and strict weight descent onto clique-supported factorizations (`Finsupp.IsSortableExpFinset.existsUnique_isClique_sum_smul_eq`, `Finsupp.IsSortableExpFinset.exists_unique_isClique_sum_smul_eq_and_weight_le`), together with the concrete `Fin 3` degree-`3` witness `Finsupp.sortQuadWeight_benchExp_lt`.

**Public declarations** (extracted from source; the module docstring lists none)

`linearIndependent_prefixExpSum_of_pairwise_isSortedExpPair`, `linearIndependent_coe_rat_of_pairwise_isSortedExpPair`, `linearIndependent_prefixExpSum_of_isClique`, `linearIndependent_coe_rat_of_isClique`, `eq_of_isClique_of_degree_eq_of_sum_smul_eq`, `eq_of_isClique_of_sum_smul_eq`, `sortQuadWeight`, `sq_sum_prefixExpSum_le`, `sortQuadWeight_sortExpPair_lt`, `cliqueSort`, `sum_smul_cliqueSort`, `IsSortableExpFinset.isClique_support_cliqueSort`, `sum_sortQuadWeight_cliqueSort_le`, `IsSortableExpFinset.sum_sortQuadWeight_cliqueSort_lt_of_not_isClique`, `IsSortableExpFinset.existsUnique_isClique_sum_smul_eq`, `IsSortableExpFinset.exists_unique_isClique_sum_smul_eq_and_weight_le`, `sortQuadWeight_benchExp_lt`

**Sources**: [Sturmfels 1995](https://doi.org/10.1090/ulect/008), *Gröbner Bases and Convex Polytopes*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Herzog & Zhu 2020](https://doi.org/10.1134/s0001434620050259), *Sortable Freiman Ideals*


### Equigenerated Monomial Ideals and Minimal Generator Counts

`PaperLib.RingTheory.SortableIdeal.Equigenerated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SortableIdeal/Equigenerated.lean) · 24 public theorems · 3 definitions · 228 lines

Defines the minimal monomial generator count `MvPolynomial.monomialGenCount`, equigenerated monomial ideals of fixed degree (`MvPolynomial.IsEquigeneratedOfDeg`), and equigenerated monomial ideals (`MvPolynomial.IsEquigenerated`). Establishes explicit formulas for `⊥` and `⊤`, minimal bases and generator counts of ideals spanned by uniform-degree exponents and their squares, preservation of equigeneration under ideal powers `I ^ k`, and the degree lower bound on exponents in `I ^ k`.

**Main declarations**

- `MvPolynomial.monomialGenCount`, `MvPolynomial.minimalMonomialExponents_bot`, `MvPolynomial.minimalMonomialFinset_bot`, `MvPolynomial.monomialGenCount_bot`, `MvPolynomial.minimalMonomialExponents_top`, `MvPolynomial.minimalMonomialFinset_top`, `MvPolynomial.monomialGenCount_top`: minimal generator counts and extreme-ideal evaluations.
- `MvPolynomial.IsEquigeneratedOfDeg`, `MvPolynomial.IsEquigenerated`, `MvPolynomial.IsEquigeneratedOfDeg.isEquigenerated`: equigenerated monomial ideal predicates.
- `MvPolynomial.minimalMonomialFinset_span_eq_of_degree_eq`, `MvPolynomial.monomialGenCount_span_eq_of_degree_eq`, `MvPolynomial.isEquigeneratedOfDeg_span_of_degree_eq`, `MvPolynomial.minimalMonomialFinset_span_sq_of_degree_eq`, `MvPolynomial.monomialGenCount_span_sq_of_degree_eq`: uniform-degree span formulas.
- `MvPolynomial.IsEquigeneratedOfDeg.pow`, `MvPolynomial.IsEquigeneratedOfDeg.sq`, `MvPolynomial.IsEquigeneratedOfDeg.monomialGenCount_sq`, `MvPolynomial.IsEquigeneratedOfDeg.mul_le_degree_of_mem`: powers and square generator count.

**Sources**: [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Herzog, Mohammadi Saem & Zamani 2019](https://doi.org/10.1142/s0218196719500309), *The number of generators of the powers of an ideal*


### Graded Fiber Cones and Toric Presentations of Equigenerated Monomial Ideals

`PaperLib.RingTheory.SortableIdeal.FiberCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SortableIdeal/FiberCone.lean) · 20 public theorems · 11 definitions · 638 lines

Flags: 1 formalization caveat

Defines the graded fiber cone `MvPolynomial.gradedFiberCone I` (at the homogeneous maximal ideal `RingHom.ker MvPolynomial.constantCoeff`) and graded analytic spread `MvPolynomial.gradedAnalyticSpread I` for an ideal `I` of `MvPolynomial σ K` over a field `K`. Establishes finite-type generation and finite Krull dimension over `[Finite σ]`, extreme values at `⊥` and `⊤`, compatibility with localization (`MvPolynomial.analyticSpread_localization_atPrime`), and canonical `K`-algebra presentations onto the monomial subalgebra `K[x^α | α ∈ minExp(I)]` (`MvPolynomial.gradedFiberConeAlgEquivAdjoin`) and the toric quotient (`MvPolynomial.gradedFiberConeAlgEquivQuotientToricIdeal`).

**Main declarations**

- `MvPolynomial.gradedFiberCone`, `MvPolynomial.gradedFiberCone.equivFiberCone`, `MvPolynomial.gradedFiberCone.mk`, `MvPolynomial.gradedFiberCone.mk_surjective`: graded fiber cone at the homogeneous maximal ideal and quotient projection from `reesAlgebra I`.
- `MvPolynomial.gradedAnalyticSpread`, `MvPolynomial.coe_gradedAnalyticSpread`, `MvPolynomial.gradedAnalyticSpread_bot`, `MvPolynomial.gradedAnalyticSpread_top`, `MvPolynomial.isMaximal_ker_constantCoeff`, `MvPolynomial.analyticSpread_localization_atPrime`: graded analytic spread and localization compatibility.
- `MvPolynomial.gradedFiberConeAlgEquivAdjoin`, `MvPolynomial.gradedFiberConeAlgEquivAdjoin_mk`, `MvPolynomial.evalMonomialFinsetAlgHom`, `MvPolynomial.gradedFiberConeAlgEquivQuotientToricIdeal`: monomial subalgebra and toric presentations of `gradedFiberCone I` for equigenerated monomial ideals of degree `1 ≤ d`.

**Sources**: [Huneke & Swanson 2006](https://openalex.org/W584788542), *Integral closure of ideals, rings, and modules*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*


### Sortability of `t`-Spread Principal Borel Ideals and Herzog–Zhu's Sortable Freiman Theorem

`PaperLib.RingTheory.SortableIdeal.Freiman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SortableIdeal/Freiman.lean) · 13 public theorems · 3 definitions · 492 lines

Combining Sturmfels's sorting calculus (`PaperLib.RingTheory.SortableIdeal.Sorting`), the explicit generator theory of `t`-spread principal Borel ideals (`PaperLib.RingTheory.SortableIdeal.TSpread` and `PaperLib.RingTheory.SortableIdeal.PrincipalBorel`), graded fiber-cone rank formulas and Freiman's inequality (`PaperLib.RingTheory.SortableIdeal.FreimanInequality`), maximal clique bases (`PaperLib.RingTheory.SortableIdeal.CliqueBasis`), and Brugesser–Mani lower-hull shelling (`PaperLib.RingTheory.SortableIdeal.Shelling`), this module establishes:

1. **Ene–Herzog–Qureshi sortability of `t`-spread principal Borel ideals**: Sturmfels's sorting operator preserves `t`-spreadness on exponent vectors, every `t`-spread Borel generator finset `Fin.tSpreadBorelFinset t idx` is `d`-sortable, and every positive-degree `t`-spread principal Borel ideal `B_t(u)` is a sortable monomial ideal.
2. **Herzog–Zhu's chordality characterization of sortable Freiman ideals**: over any field `K`, every sortable monomial ideal `I` in `MvPolynomial (Fin n) K` satisfies `gradedAnalyticSpread I = (sortedGraph I).cliqueNum`, and `I` is a Freiman ideal if and only if `sortedGraph I` is chordal (in particular, any induced cycle of length `4 ≤ m` in `sortedGraph I` obstructs the Freiman property), together with concrete `Fin 4` squarefree Borel witnesses separating Freiman from non-Freiman ideals.

**Main declarations**

- `Finsupp.IsTSpreadExp.sortExpPair_fst`, `Finsupp.IsTSpreadExp.sortExpPair_snd`, `Fin.isSortableExpFinset_tSpreadBorelFinset`, `MvPolynomial.isSortableIdeal_tSpreadBorel_tupleMonomial`, `MvPolynomial.isSortableIdeal_tSpreadBorel_monomial`: preservation of `t`-spreadness under sorting and sortability of `t`-spread principal Borel ideals.
- `MvPolynomial.IsSortableIdeal.isEquigenerated`, `MvPolynomial.IsSortableIdeal.gradedAnalyticSpread_eq_cliqueNum`, `MvPolynomial.IsSortableIdeal.isFreimanIdeal_iff_isChordal_sortedGraph`, `MvPolynomial.IsSortableIdeal.not_isFreimanIdeal_of_cycleGraph_embedding`: ideal-level analytic spread formula, Herzog–Zhu chordality equivalence, and induced-cycle obstruction.
- `MvPolynomial.isChordal_sortedGraph_tSpreadBorel_fin_four`, `MvPolynomial.not_isChordal_sortedGraph_tSpreadBorel_fin_four`, `MvPolynomial.isFreimanIdeal_tSpreadBorel_fin_four`, `MvPolynomial.not_isFreimanIdeal_tSpreadBorel_fin_four`: concrete `Fin 4` positive and negative witnesses.

**Sources**: [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Sturmfels 1995](https://doi.org/10.1090/ulect/008), *Gröbner Bases and Convex Polytopes*; [Herzog & Zhu 2020](https://doi.org/10.1134/s0001434620050259), *Sortable Freiman Ideals*; [Herzog & Zhu 2019](https://doi.org/10.1080/00927872.2018.1477948), *Freiman ideals*; [Ene, Herzog & Qureshi 2019](https://doi.org/10.1080/00927872.2019.1617876), *t-Spread strongly stable monomial ideals*


### Freiman's Affine Inequality and Freiman Monomial Ideals

`PaperLib.RingTheory.SortableIdeal.FreimanInequality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SortableIdeal/FreimanInequality.lean) · 6 public theorems · 2 definitions · 490 lines

Flags: 1 formalization caveat

Proves Freiman's affine sumset inequality in `Fin n → ℚ` (`Finset.freiman_inequality_rat`), defines Freiman monomial ideals (`MvPolynomial.IsFreimanIdeal`), proves the Herzog–Mohammadi Saem–Zamani inequality `gradedAnalyticSpread I * monomialGenCount I - (gradedAnalyticSpread I).choose 2 ≤` `monomialGenCount (I ^ 2)` (`MvPolynomial.freiman_inequality`), and supplies positive and negative `Fin 2` witnesses over `ℚ` (`MvPolynomial.isFreimanIdeal_witness`, `MvPolynomial.not_isFreimanIdeal_witness`).

**Main declarations**

- `Finset.freiman_inequality_rat`: Freiman's affine doubling bound in `Fin n → ℚ`.
- `MvPolynomial.IsFreimanIdeal`, `MvPolynomial.isFreimanIdeal_iff`: Freiman ideal predicate `IsEquigenerated I ∧ μ(I ^ 2) = ℓ(I) μ(I) - choose(ℓ(I), 2)`.
- `MvPolynomial.freiman_inequality`: universal lower bound on `μ(I ^ 2)` for equigenerated monomial ideals over a field.
- `MvPolynomial.isFreimanIdeal_witness`, `MvPolynomial.not_isFreimanIdeal_witness`: positive and negative witnesses in `ℚ[x₀, x₁]`.

**Sources**: [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Huneke & Swanson 2006](https://openalex.org/W584788542), *Integral closure of ideals, rings, and modules*; [Herzog, Mohammadi Saem & Zamani 2019](https://doi.org/10.1142/s0218196719500309), *The number of generators of the powers of an ideal*; [Herzog & Zhu 2019](https://doi.org/10.1080/00927872.2018.1477948), *Freiman ideals*


### Prefix Cumulative Sums and Sorted Variable Tuples on `Fin n →₀ ℕ`

`PaperLib.RingTheory.SortableIdeal.PrefixSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SortableIdeal/PrefixSum.lean) · 22 public theorems · 2 definitions · 245 lines

For exponent vectors `α : Fin n →₀ ℕ`, this module defines cumulative prefix sums `Finsupp.prefixExpSum α r = ∑ i ≤ r, α i` and canonical weakly increasing variable tuples `Finsupp.sortedVarTuple α : Fin α.degree → Fin n`. It establishes linearity, monotonicity, injectivity of `prefixExpSum`, the Galois equivalence `sortedVarTuple α k ≤ r ↔ k.val < prefixExpSum α r`, exact recovery `∑ k, Finsupp.single (sortedVarTuple α k) 1 = α`, and uniqueness of monotone variable-tuple presentations.

**Main declarations**

- `Finsupp.prefixExpSum`: cumulative prefix sum `∑ i ∈ Finset.Iic r, α i`.
- `Finsupp.prefixExpSum_mono`, `Finsupp.prefixExpSum_le_degree`, `Finsupp.prefixExpSum_last`, `Finsupp.prefixExpSum_eq_iff`, `Finsupp.prefixExpSum_injective`.
- `Finsupp.sortedVarTuple`: monotone sorted variable tuple `Fin α.degree → Fin n`.
- `Finsupp.sortedVarTuple_le_iff`, `Finsupp.sortedVarTuple_mono`, `Finsupp.card_filter_sortedVarTuple_le`, `Finsupp.sum_single_sortedVarTuple`, `Finsupp.degree_sum_single_one`, `Finsupp.eq_sortedVarTuple_of_monotone`, `Finsupp.sortedVarTuple_cast_eq_of_monotone`.

**Sources**: [Sturmfels 1995](https://doi.org/10.1090/ulect/008), *Gröbner Bases and Convex Polytopes*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Herzog & Zhu 2020](https://doi.org/10.1134/s0001434620050259), *Sortable Freiman Ideals*


### Principal `t`-Spread Borel Ideals and Minimal Generator Basis

`PaperLib.RingTheory.SortableIdeal.PrincipalBorel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SortableIdeal/PrincipalBorel.lean) · 30 public theorems · 3 definitions · 415 lines

Building on `PaperLib.RingTheory.SortableIdeal.TSpread`, this module defines principal `t`-spread Borel ideals `MvPolynomial.tSpreadBorel`, the explicit `t`-spread coordinatewise order-ideal generator finset `Fin.tSpreadBorelFinset`, and the predicate `MvPolynomial.IsTSpreadPrincipalBorel`. It proves Ene, Herzog, and Qureshi's explicit minimal monomial basis theorem `MvPolynomial.tSpreadBorel_tupleMonomial_eq_span` and `MvPolynomial.minimalMonomialFinset_tSpreadBorel_tupleMonomial`, the degree-`1` specialization `MvPolynomial.tSpreadBorel_X`, and concrete `Fin 4` benchmarks witnessing minimal generator counts for `t = 1` and `t = 2` as well as failure of `2`-spread strong stability.

**Main declarations**

- `Fin.tSpreadBorelFinset`, `Fin.coe_tSpreadBorelFinset`, `Fin.mem_tSpreadBorelFinset_iff`, `Fin.isTSpreadExp_of_mem_tSpreadBorelFinset`, `Fin.degree_eq_of_mem_tSpreadBorelFinset`, `Fin.isAntichain_tSpreadBorelFinset`: explicit candidate generator finset for `B_t(u)`.
- `MvPolynomial.tSpreadBorel`, `MvPolynomial.mem_tSpreadBorel_self`, `MvPolynomial.tSpreadBorel_le`, `MvPolynomial.isTSpreadStronglyStable_span_tSpreadBorelFinset`, `MvPolynomial.monomial_tupleToExp_mem_of_isTSpreadStronglyStable`, `MvPolynomial.tSpreadBorel_tupleMonomial_eq_span`, `MvPolynomial.isLeast_tSpreadBorel_tupleMonomial`, `MvPolynomial.minimalMonomialFinset_tSpreadBorel_tupleMonomial`, `MvPolynomial.tSpreadBorel_X`, `MvPolynomial.IsTSpreadPrincipalBorel`: principal `t`-spread Borel ideals and basis theorems.
- `MvPolynomial.card_minimalMonomialFinset_tSpreadBorel_fin_four`, `MvPolynomial.card_minimalMonomialFinset_tSpreadBorel_two_fin_four`, `MvPolynomial.not_isTSpreadStronglyStable_span_X_one_mul_X_three`: concrete `Fin 4` witnesses.

**Sources**: [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Ene, Herzog & Qureshi 2019](https://doi.org/10.1080/00927872.2019.1617876), *t-Spread strongly stable monomial ideals*


### Brugesser–Mani Shelling Chordality and Herzog–Zhu Sortable Graph Equivalence

`PaperLib.RingTheory.SortableIdeal.Shelling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SortableIdeal/Shelling.lean) · 2 public theorems · 0 definitions · 543 lines

From the Brugesser–Mani lower-hull shelling `Finsupp.IsSortableExpFinset.exists_shelling_maximal_cliques` established in `PaperLib.RingTheory.SortableIdeal.ShellingOrder`, rules out `3`-gap obstructions and proves Herzog and Zhu's edge-count and sumset characterizations of chordality for `Finsupp.sortedExpGraph B` (`Finsupp.IsSortableExpFinset.card_edgeFinset_eq_iff_isChordal`, `Finsupp.IsSortableExpFinset.card_add_eq_iff_isChordal`).

**Main declarations**

- `Finsupp.IsSortableExpFinset.card_edgeFinset_eq_iff_isChordal`
- `Finsupp.IsSortableExpFinset.card_add_eq_iff_isChordal`

**Sources**: [Sturmfels 1995](https://doi.org/10.1090/ulect/008), *Gröbner Bases and Convex Polytopes*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Herzog & Zhu 2020](https://doi.org/10.1134/s0001434620050259), *Sortable Freiman Ideals*; [Bruggesser & Mani 1971](https://doi.org/10.7146/math.scand.a-11045), *Shellable Decompositions of Cells and Spheres*


### Brugesser–Mani Lower-Hull Shelling Order for Sortable Exponent Graphs

`PaperLib.RingTheory.SortableIdeal.ShellingOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SortableIdeal/ShellingOrder.lean) · 1 public theorems · 5 definitions · 692 lines

Orders the inclusion-maximal cliques of `Finsupp.sortedExpGraph B` (for a `d`-sortable finite exponent set `B`, `1 ≤ d`) by height above the quadratic sorting hull along a generic positive ray, establishing existence of a shelling enumeration of maximal cliques with the weak-to-stronger intersection property (`Finsupp.IsSortableExpFinset.exists_shelling_maximal_cliques`).

**Main declarations**

- `Finsupp.IsSortableExpFinset.exists_shelling_maximal_cliques`

**Sources**: [Sturmfels 1995](https://doi.org/10.1090/ulect/008), *Gröbner Bases and Convex Polytopes*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Bruggesser & Mani 1971](https://doi.org/10.7146/math.scand.a-11045), *Shellable Decompositions of Cells and Spheres*; [Herzog & Zhu 2020](https://doi.org/10.1134/s0001434620050259), *Sortable Freiman Ideals*


### Sturmfels's Sorting Operator, Sorted Graphs, and Sortable Ideals

`PaperLib.RingTheory.SortableIdeal.Sorting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SortableIdeal/Sorting.lean) · 52 public theorems · 13 definitions · 625 lines

For exponent tuples `α : Fin n →₀ ℕ` and monic monomials in `MvPolynomial (Fin n) R` over a commutative semiring `R`, this module defines Sturmfels's parity-alternating sorting operator `Finsupp.sortExpPair` (and `MvPolynomial.sortMonomialPair`), sorted exponent pairs `Finsupp.IsSortedExpPair`, `d`-sortable finite exponent sets `Finsupp.IsSortableExpFinset`, sorted simple graphs `Finsupp.sortedExpGraph`, sortable monomial ideals `MvPolynomial.IsSortableIdeal`, and `MvPolynomial.sortedGraph`. Building on `PaperLib.RingTheory.SortableIdeal.PrefixSum`, it proves sum-invariance, symmetry, conservation, degree laws, exact floor-halving prefix-sum identities, idempotence, prefix-sum and monotone-tuple interleaving criteria, and the exact sumset cardinality formula `(Finset.image₂ (· + ·) B B).card = B.card + (sortedExpGraph B).edgeFinset.card`, together with concrete `Fin 3` degree-`3` witnesses.

**Main declarations**

- `Finsupp.sortExpPair`, `MvPolynomial.sortMonomialPair`: Sturmfels's sorting operator on exponent pairs and multivariate monomials, sum-invariance, symmetry, conservation, degree laws, exact floor-halving prefix-sum identities, and idempotence.
- `Finsupp.IsSortedExpPair`, `Finsupp.IsSortableExpFinset`, `Finsupp.sortedExpGraph`, `MvPolynomial.IsSortableIdeal`, `MvPolynomial.sortedGraph`: sorted pairs, prefix-sum and monotone tuple interleaving characterizations, sortable sets and ideals, sorted graphs, and the exact sumset count `(Finset.image₂ (· + ·) B B).card = B.card + (sortedExpGraph B).edgeFinset.card`.
- `Finsupp.benchExpU`, `Finsupp.benchExpV`, `Finsupp.benchSortableFinset`, `MvPolynomial.benchSortableIdeal`, `MvPolynomial.isSortableIdeal_benchSortableIdeal`: concrete `Fin 3` degree-`3` witnesses.

**Sources**: [Sturmfels 1995](https://doi.org/10.1090/ulect/008), *Gröbner Bases and Convex Polytopes*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Herzog & Zhu 2020](https://doi.org/10.1134/s0001434620050259), *Sortable Freiman Ideals*


### `t`-Spread Monomials and `t`-Spread Strongly Stable Ideals

`PaperLib.RingTheory.SortableIdeal.TSpread` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SortableIdeal/TSpread.lean) · 68 public theorems · 9 definitions · 608 lines

Following Ene, Herzog, and Qureshi, $u = x_{i_1} \cdots x_{i_d}$ in $R[x_0, \ldots, x_{n-1}]$ with $0 \le i_1 \le \cdots \le i_d < n$ is *$t$-spread* ($t \in \mathbb{N}$) if $i_{j+1} - i_j \ge t$ for $1 \le j \le d - 1$ (with degree $\le 1$ monomials $t$-spread for all $t$). Building on `PaperLib.RingTheory.MvPolynomial.MonomialIdeal`, this module develops `t`-spread variable tuples, exponent vectors, tuple monomials, `t`-spread monomials, `t`-spread ideals, and `t`-spread strongly stable ideals.

**Main declarations**

- `Fin.IsTSpreadTuple`, `Fin.isTSpreadTuple_zero_iff`, `Fin.IsTSpreadTuple.strictMono`, `Fin.isTSpreadTuple_of_le_one`: `t`-spread tuples `Fin d → Fin n` and index-gap bounds.
- `Finsupp.tupleToExp`, `Finsupp.sortedTuple`, `Finsupp.tupleToExp_eq_iff_of_monotone`, `MvPolynomial.tupleMonomial`, `MvPolynomial.tupleMonomial_eq_iff_of_monotone`: tuple exponents, monic tuple monomials, canonical sorting, and injectivity on monotone tuples.
- `Finsupp.IsTSpreadExp`, `Finsupp.isTSpreadExp_zero`, `Finsupp.isTSpreadExp_of_degree_le_one`, `Finsupp.isTSpreadExp_iff_of_one_le`, `Finsupp.IsTSpreadExp.of_le`, `Fin.IsTSpreadTuple.isTSpreadExp_tupleToExp`, `MvPolynomial.IsTSpreadMonomial`, `MvPolynomial.isTSpreadMonomial_tupleMonomial`: `t`-spread exponents and monomials, support-gap characterization ($1 \le t$), and downward closure.
- `MvPolynomial.IsTSpreadIdeal`, `MvPolynomial.isTSpreadIdeal_iff_exists_span`, `MvPolynomial.isTSpreadIdeal_zero_iff`, `MvPolynomial.IsTSpreadIdeal.isSquarefreeMonomialIdeal`, `MvPolynomial.IsTSpreadStronglyStable`, `MvPolynomial.IsTSpreadStronglyStable.monomial_sub_single_add_mem`: `t`-spread and strongly stable ideals and the Borel exchange upgrade from minimal generators to all members.

**Sources**: [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Ene, Herzog & Qureshi 2019](https://doi.org/10.1080/00927872.2019.1617876), *t-Spread strongly stable monomial ideals*; [Cioffi & Roggero 2011](https://doi.org/10.1016/j.jsc.2011.05.009), *Flat families by strongly stable ideals and a generalization of Gröbner bases*


