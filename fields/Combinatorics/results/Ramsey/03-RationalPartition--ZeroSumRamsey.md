# Ramsey — RationalPartition – ZeroSumRamsey

Area `PaperLib.Combinatorics.Ramsey` of DeepMind's PaperLib: 186 modules, 7,070 public theorems, 1,327 definitions. This file is part 3 of 3 (46 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `RationalPartition` | 31 | Rational Two-Sided Factorial Partition Theorem via Ultrafilter Idempotents |
| `RationalPowerSum` | 12 | Monochromatic Rational Powers, Quotients, and Zero-Constant Polynomial Sums |
| `ReciprocalRado` | 63 | Reciprocal Rado Numbers, LCM Duality, and Unconditional Finiteness |
| `RegularMatching` | 5 | Regular-Target Matching Ramsey Numbers (Faudree–Schelp–Sheehan Theorem) |
| `ResilientTreeHost` | 2 | Vertex-Resilient Universal Ramsey Hosts for Tree Blow-Ups |
| `SetPolynomial` | 51 | Set-Polynomial Mappings and Set-Polynomial Bergelson--Leibman Recurrence |
| `ShelahUpward` | 17 | Shelah's Upward Block-Interval Theorem and Primitive-Recursive Hales--Jewett Bound |
| `ShiftGraph` | 72 | Shift Graphs, Chromatic Thresholds, Tower Lower Bounds, and Ordered Path Ramsey Numbers |
| `ShiftGraphExt` | 53 | Shift Graphs, Line Digraph Isomorphisms, and Tower Chromatic Bounds |
| `SingleEqCounting` | 11 | Quantitative Monochromatic Counting for Single Linear Equations |
| `SizeRamsey` | 40 | Size Ramsey Numbers, Chvátal's Clique Theorem, and Edge-Minimal Ramsey Graphs |
| `SparseBadSubsets` | 7 | Bad-Subset and Bad-Pair Bounds for Sparse Regularity Inheritance |
| `SparseClassEmbedding` | 4 | Sequential Hall Embedding in Sparse-Regular Cliques |
| `SparseHostEvents` | 14 | Conditioned Subgraph-Star Probability Bounds for Sparse Regularity Inheritance |
| `SparseHostGraph` | 13 | Sparse Partition-Universal Host Graphs in Erdős–Rényi Random Graphs |
| `SparseHostSubsampling` | 13 | Bernoulli Conditioning, Weighted Chernoff Bounds, and Sparse Right-Subsampling |
| `StahlMatching` | 27 | Stahl's Matching–Clique Ramsey Theorem and Two-Color Graph-Complement Bridge |
| `StarClique` | 28 | Star–Clique Ramsey Numbers, Excess-Edge Matching Dichotomy, and Cut-Peeling Bounds |
| `StarCliqueSize` | 18 | Restricted Size Ramsey Numbers of Stars versus Cliques |
| `StarCritical` | 83 | Star-Critical Ramsey Numbers and Edge-Augmented Stars |
| `StoneCechSemigroup` | 103 | Stone–Čech Ultrafilter Semigroups, Piecewise Syndetic Sets, and Central Sets |
| `SumSetProduct` | 56 | Sumset-Product Ramsey Numbers and Fixed-Height Exponential Towers |
| `Syndetic` | 95 | Syndetic, Thick, and Piecewise Syndetic Sets of Natural Numbers |
| `TightCycleCover` | 72 | Tight-Cycle Covers, Subhypergraph Ramsey Numbers, and Hypergraph Cycle Conjectures |
| `TrailingParamWord` | 53 | Graham--Rothschild Theorem for Parameter Words |
| `TransitiveBounds` | 10 | Exact Small-Arity Formulas and Tower Sharpness for Transitive Ramsey Numbers |
| `TransitiveColoring` | 40 | Transitive Hypergraph Colorings and Ramsey Numbers |
| `TreeExpanderEmbedding` | 4 | Expander and Matching Tools for Bounded-Degree Tree Embeddings |
| `TriangleQuadruple` | 12 | Lorimer–Mullins Ramsey Formula for Disjoint Triangles versus Disjoint Quadruples |
| `TriangleQuadrupleSmall` | 3 | Small Triangle vs. Disjoint-Quadruple Ramsey Bounds |
| `TriangleSixBound` | 9 | The Upper Bound $R(3, 6) \le 18$ for Triangle-Versus-Six-Clique Ramsey Numbers |
| `TwoColorBounds` | 11 | Two-Color Graph Ramsey Bounds, Triangle Dichotomy, and Degree Pigeonhole |
| `VIP/AlmostVIP` | 42 | Almost-`VIP_0*` Sets, Dual Filter, and Separation Witnesses |
| `VIP/Basic` | 97 | `VIP`-Polynomials, `VIP_{k,r}`, `VIP_{k,r}*`, and `VIP_0*` Sets |
| `VIP/DiophantineRecurrence` | 29 | Diophantine Recurrence along `VIP_0*` Sets and Jointly Intersective Polynomials |
| `VIP/LevelDecomposition` | 25 | Infinite `VIP`-Systems, McCutcheon's Level Decomposition, and Shift-to-Set-Polynomial |
| `VanDerWaerden` | 68 | Van der Waerden Numbers, Brauer's Theorem, and the Gallai--Witt Theorem |
| `VectorSpace` | 61 | Vector-Space Ramsey Numbers and Projective Chromatic Numbers |
| `VertexOnline` | 60 | The $q$-Color $k$-Uniform Vertex Online Ramsey Game |
| `VertexOnlineBounds` | 27 | Quantitative Bounds for the Vertex Online Ramsey Game |
| `WalkRamsey/Basic` | 185 | Walk Flashes, Rainbow Walks, Robust Vertices, and Flash Potentials |
| `WalkRamsey/Numbers` | 61 | Walk-Ramsey Numbers for Transitive and General Tournaments |
| `WeakPosetRamsey` | 71 | Weak Poset Ramsey Numbers and Boolean-Lattice Poset Ramsey Conjectures |
| `WeakenedGallaiRamsey` | 58 | Weakened Gallai–Ramsey Numbers and Indexed Gallai Partitions |
| `ZeroSum` | 58 | Zero-Sum Ramsey Theory for Simple Graphs |
| `ZeroSumRamsey` | 35 | Zero-Sum Embeddings, Zero-Sum Ramsey Numbers, and Iterated Cauchy–Davenport Sumsets |

### Rational Two-Sided Factorial Partition Theorem via Ultrafilter Idempotents

`PaperLib.Combinatorics.Ramsey.RationalPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/RationalPartition.lean) · 31 public theorems · 12 definitions · 922 lines

This module develops finite-sum sets `Combinatorics.finSumSet`, Stone–Čech semigroup addition `Ultrafilter.ultraAdd` without orphan global instances, minimal closed left ideals and the diagonal minimal idempotent theorem on compact Hausdorff products of ultrafilter spaces, two-sided rational factorial block evaluations `Combinatorics.rationalBlockEval`, the Farmaki–Koutsogiannis rational partition theorem (`Combinatorics.exists_rational_partition_blocks`), and its isolated single-block corollary (`Combinatorics.exists_isolated_rational_block`).

**Main declarations**

- `Combinatorics.finSumSet`, `Combinatorics.mem_finSumSet_iff`, `Combinatorics.apply_mem_finSumSet`, `Combinatorics.sum_mem_finSumSet`, `Combinatorics.add_mem_finSumSet_of_disjoint`: nonempty finite-sum sets `FS[(a_n)]` over `ℕ+`.
- `Ultrafilter.ultraAdd`, `Ultrafilter.mem_ultraAdd`, `Ultrafilter.ultraAdd_assoc`, `Ultrafilter.continuous_ultraAdd_left`, `Ultrafilter.continuous_ultraAdd_pure`: Stone–Čech semigroup addition on `Ultrafilter α` and its left/principal continuity laws.
- `Ultrafilter.IsClosedLeftIdeal`, `Ultrafilter.exists_minimal_closedLeftIdeal_and_idempotent`, `Ultrafilter.eq_of_mem_minimal_closedLeftIdeal_of_idempotent`, `Ultrafilter.diag_mem_ideal_of_minimal_idempotent`: minimal closed left ideals, minimal idempotent absorption, and the diagonal minimal idempotent theorem in product spaces.
- `Combinatorics.rationalBlockEval`, `Combinatorics.factorialDigits_rationalBlockEval`, `Combinatorics.factorialDom_rationalBlockEval`, `Combinatorics.factorialDomNeg_rationalBlockEval`, `Combinatorics.factorialDomPos_rationalBlockEval`, `Combinatorics.factorialPrec_rationalBlockEval`: two-sided rational factorial block evaluation and carry-free digit/support/order formulas.
- `Combinatorics.exists_rational_partition_blocks`, `Combinatorics.exists_isolated_rational_block`: Farmaki–Koutsogiannis rational partition theorem and its isolated single-block corollary.

**Sources**: [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Hindman 1974](https://doi.org/10.1016/0097-3165(74)90023-5), *Finite sums from sequences within cells of a partition of N*; [Moreira 2017](https://doi.org/10.4007/annals.2017.185.3.10), *Monochromatic sums and products in N*


### Monochromatic Rational Powers, Quotients, and Zero-Constant Polynomial Sums

`PaperLib.Combinatorics.Ramsey.RationalPowerSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/RationalPowerSum.lean) · 12 public theorems · 7 definitions · 675 lines

This module proves mixed multiplicative-power and zero-constant polynomial-sum partition regularity over `ℚ` under standard Lean axioms (`Combinatorics.exists_mono_rat_pow_and_poly_sum`), with quotient (`Combinatorics.exists_mono_rat_inv_pow_and_poly_sum`) and arithmetic-progression specializations (`Combinatorics.exists_mono_rat_pow_and_arithProg`, `Combinatorics.exists_mono_rat_inv_pow_and_arithProg`), via a Hales–Jewett shift-sum lemma (`Combinatorics.exists_mono_finsuppShift_add`) and iterated hypergraph Ramsey extraction.

**Main declarations**

- `Combinatorics.finsuppShift`, `Combinatorics.finsuppShift_def`, `Combinatorics.finsuppShift_zero`, `Combinatorics.finsuppShift_succ`, `Combinatorics.finsuppShift_single`, `Combinatorics.exists_mono_finsuppShift_add`.
- `Combinatorics.exists_mono_rat_pow_and_poly_sum`, `Combinatorics.exists_mono_rat_inv_pow_and_poly_sum`, `Combinatorics.exists_mono_rat_pow_and_arithProg`, `Combinatorics.exists_mono_rat_inv_pow_and_arithProg`.
- `Combinatorics.exists_mono_rat_pow_add_floorParityColoring`, `Combinatorics.floorParityColoring_add_eval_one_ne`, `Combinatorics.not_exists_mono_rat_id`.

**Sources**: [Landman & Robertson 2003](https://doi.org/10.1090/stml/024), *Ramsey Theory on the Integers*; [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Moreira 2017](https://doi.org/10.4007/annals.2017.185.3.10), *Monochromatic sums and products in N*; [Bergelson & Leibman 1996](https://doi.org/10.1090/s0894-0347-96-00194-4), *Polynomial extensions of van der Waerden's and Szemerédi's theorems*


### Reciprocal Rado Numbers, LCM Duality, and Unconditional Finiteness

`PaperLib.Combinatorics.Ramsey.ReciprocalRado` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/ReciprocalRado.lean) · 63 public theorems · 9 definitions · 714 lines

This module develops the canonical definitions, least-common-multiple duality, unconditional finiteness, threshold characterizations, and baseline bounds for reciprocal Rado numbers $f_r(k)$ and 2-color weighted reciprocal Rado numbers $f(a_1, \dots, a_k)$ associated with the unit-fraction equations $\sum_{i=1}^k 1 / x_i = 1 / y$ and $\sum_{i=1}^k a_i / x_i = 1 / y$, proved under standard Lean axioms.

**Main declarations**

- `Nat.IsWeightedRecipSol`, `Nat.IsUnitFractionSol`, `Nat.IsUnitFractionSol.lt`, `Nat.isUnitFractionSol_const`: positive-integer solutions to weighted and unweighted unit-fraction equations, strict denominator dominance, and uniform solutions.
- `Nat.HasMonoUnitFractionSol`, `Nat.IsRecipRadoRamsey`, `Nat.recipRado`, `Nat.HasMonoWeightedRecipSol`, `Nat.IsWeightedRecipRadoRamsey`, `Nat.weightedRecipRado₂`: monochromatic unit-fraction solutions, Ramsey threshold predicates, reciprocal Rado numbers $f_r(k)$ and $f(a_1, \dots, a_k)$, color-class avoidance criteria, and dilation forcing.
- `Nat.isWeightedRecipRadoRamsey_lcm_of_finset`, `Nat.isRecipRadoRamsey_lcm_of_finset`, `Nat.isWeightedRecipRadoRamsey_lcm_of_isWeightedLinearRadoRamsey`, `Nat.isRecipRadoRamsey_lcm_of_isLinearRadoRamsey`: Brown--Rödl least-common-multiple duality transporting monochromatic linear solutions on finite sets of positive integers to monochromatic reciprocal solutions on $\{1, \dots, \mathrm{lcm}(A)\}$.
- `Nat.exists_isRecipRadoRamsey`, `Nat.isLeast_recipRado`, `Nat.recipRado_le_iff`, `Nat.exists_isWeightedRecipRadoRamsey_two`, `Nat.one_le_weightedRecipRado₂`, `Nat.isLeast_weightedRecipRado₂`, `Nat.weightedRecipRado₂_le_iff`: unconditional finiteness and least-threshold equivalences for $f_r(k)$ ($1 \le k$) and $f(a_1, \dots, a_k)$ ($2 \le k$, $a_i \ge 1$).
- `Nat.recipRado_one`, `Nat.recipRado_mono_left`, `Nat.pow_le_recipRado`: exact 1-color evaluation $f_1(k) = k$, color-count monotonicity, and the geometric-shell baseline bound $k^r \le f_r(k)$ for $1 \le r$ and $2 \le k$.

**Sources**: [Landman & Robertson 2003](https://doi.org/10.1090/stml/024), *Ramsey Theory on the Integers*; [Nathanson 1996](https://doi.org/10.1007/978-1-4757-3845-2), *Additive Number Theory*; [Rado 1933](https://doi.org/10.1007/bf01188632), *Studien zur Kombinatorik*; [Deuber 1973](https://doi.org/10.1007/bf01237897), *Partitionen und lineare Gleichungssysteme*


### Regular-Target Matching Ramsey Numbers (Faudree–Schelp–Sheehan Theorem)

`PaperLib.Combinatorics.Ramsey.RegularMatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/RegularMatching.lean) · 5 public theorems · 0 definitions · 1,260 lines

This module establishes the Tutte–Berge odd-component barrier bridge for matching avoidance, universal lower bounds for two-color matching Ramsey numbers, and the Faudree–Schelp–Sheehan (1980) exact formula for `k`-regular target graphs (`1 ≤ k ≤ 6`):

1. **Tutte–Berge odd-component barrier bridge**: `SimpleGraph.exists_tutteBerge_oddComponents` derives the induced-component odd-barrier inequalities for graphs avoiding `cliqueUnion (fun _ : Fin m ↦ 2)` from `SimpleGraph.exists_isTutteBergeOddDecomposition` (`PaperLib.Combinatorics.SimpleGraph.TutteBerge`).
2. **Universal matching lower bounds**: `SimpleGraph.le_edgeRamseyNumber₂_cliqueUnion_two_add_sub_one` ($|V| + m - 1 \le R(m K_2, G)$ when every vertex of $G$ has degree $\ge 1$, via $K_{m-1} \vee \overline{K}_{|V|-1}$) and `SimpleGraph.le_edgeRamseyNumber₂_cliqueUnion_two_sub_indepNum` ($|V| + 2m - \alpha(G) - 1 \le R(m K_2, G)$ when $G$ has an edge, via $K_{2m-1} \sqcup \overline{K}_{|V| - \alpha(G) - 1}$).
3. **Faudree–Schelp–Sheehan theorem (1980) for $k$-regular graphs ($1 \le k \le 6$)**: `SimpleGraph.edgeRamseyNumber₂_cliqueUnion_two_of_regular` proves $$R(m K_2, G) = \max\bigl(|V| + 2m - \alpha(G) - 1,\; |V| + m - 1\bigr)$$ for every finite nonempty $k$-regular graph $G$ ($1 \le k \le 6$, $m \ge 1$) directly via Tutte–Berge odd-component barrier decompositions, avoiding Brooks' theorem.
4. **Concrete `[Nontrivial]` separation witnesses**: `SimpleGraph.exists_nontrivial_regularMatching_witness` exhibits strict regime separations on the 3-regular graph $K_{3,3}$ ($R(2 K_2, K_{3,3}) = 7$ with positive/negative `IsEdgeRamsey₂` threshold witnesses on `Fin 7` and `Fin 6`) and on the 2-regular cycle $C_5$ ($R(2 K_2, C_5) = 6$, $R(3 K_2, C_5) = 8$).

**Main declarations**

- `SimpleGraph.exists_tutteBerge_oddComponents`: Tutte–Berge odd-component barrier corollary for `cliqueUnion (fun _ : Fin m ↦ 2)`.
- `SimpleGraph.le_edgeRamseyNumber₂_cliqueUnion_two_add_sub_one`, `SimpleGraph.le_edgeRamseyNumber₂_cliqueUnion_two_sub_indepNum`: universal matching Ramsey lower bounds.
- `SimpleGraph.edgeRamseyNumber₂_cliqueUnion_two_of_regular`: Faudree–Schelp–Sheehan exact Ramsey formula for $k$-regular graphs ($1 \le k \le 6$, $1 \le m$).
- `SimpleGraph.exists_nontrivial_regularMatching_witness`: concrete nontrivial evaluations and strict branch-separation witnesses.

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Erdős & Gallai 1959](https://doi.org/10.1007/bf02024498), *On maximal paths and circuits of graphs*; [Ramsey 1930](https://doi.org/10.1112/plms/s2-30.1.264), *On a Problem of Formal Logic*


### Vertex-Resilient Universal Ramsey Hosts for Tree Blow-Ups

`PaperLib.Combinatorics.Ramsey.ResilientTreeHost` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/ResilientTreeHost.lean) · 2 public theorems · 2 definitions · 1,206 lines

This module combines the expander and matching lemmas of `PaperLib.Combinatorics.Ramsey.TreeExpanderEmbedding` with a multicolor blow-up Ramsey reduction to construct linear-order, bounded-degree, vertex-resilient multicolor universal Ramsey host graphs for strong products `strongProdComplete T w` (`T ⊠ K_w`) of bounded-degree trees `T` with cliques `K_w`, proved entirely under standard Lean axioms.

**Main declarations**

- `PaperLib.SimpleGraph.exists_monochromatic_blowup`: multicolor Ramsey blow-up reduction for bounded-degree graphs via greedy `2 * Δ + 1` edge-coloring and iterated multicolor bipartite Ramsey.
- `PaperLib.SimpleGraph.exists_resilient_ramsey_host_strongProdComplete`: vertex-resilient multicolor universal Ramsey host theorem for tree blow-ups `T ⊠ K_w`.

**Sources**: [Berger, Kohayakawa, Maesaka et al. 2020](https://doi.org/10.1112/jlms.12408), *The size-Ramsey number of powers of bounded degree trees*


### Set-Polynomial Mappings and Set-Polynomial Bergelson--Leibman Recurrence

`PaperLib.Combinatorics.Ramsey.SetPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/SetPolynomial.lean) · 51 public theorems · 19 definitions · 1,452 lines

Flags: 1 formalization caveat

This module develops set-monomials and set-polynomials `Finset S → G` into commutative monoids and groups, subset-product / subset-sum normal forms on `Fin N`, disjoint-union degree drop, the uniform combinatorial set-polynomial Bergelson--Leibman theorem proved under standard Lean axioms via Walters' color-focusing induction, and topological recurrence on compact metric spaces.

**Main declarations**

- `Combinatorics.setMonomialMap`, `Combinatorics.IsSetPolynomialOfDegLe`, `Combinatorics.IsSetPolynomial`, `Combinatorics.setPolynomialDegree` (and additive versions).
- `Combinatorics.isSetPolynomialOfDegLe_and_empty_iff_subset_prod`, `Combinatorics.isSetPolynomialOfDegLe_union_div_div` (and additive versions).
- `Combinatorics.exists_mono_setPolynomial`, `Combinatorics.exists_mono_addSetPolynomial`, `Combinatorics.exists_mono_setPolynomial_of_degLe`, `Combinatorics.exists_mono_addSetPolynomial_of_degLe`.
- `Dynamics.exists_setPolynomial_dist_lt`, `Dynamics.exists_mem_open_setPolynomial_dist_lt`, `Dynamics.dense_setPolynomial_dist_lt_of_infinite`, `Dynamics.dense_setPolynomial_dist_lt_of_isometry` (and additive versions).
- `Combinatorics.cardSqSetPoly`, `Combinatorics.addSetPolynomialDegree_cardSqSetPoly`, `Combinatorics.not_exists_mono_addSetPolynomial_const_one`, `Combinatorics.not_exists_mono_addSetPolynomial_infinite_palette`.

**Sources**: [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Landman & Robertson 2003](https://doi.org/10.1090/stml/024), *Ramsey Theory on the Integers*; [Bergelson & Leibman 1996](https://doi.org/10.1090/s0894-0347-96-00194-4), *Polynomial extensions of van der Waerden's and Szemerédi's theorems*; [Walters 2000](https://doi.org/10.1112/s0024610799008388), *Combinatorial Proofs of the Polynomial van der Waerden Theorem and the Polynomial Hales-Jewett Theorem*


### Shelah's Upward Block-Interval Theorem and Primitive-Recursive Hales--Jewett Bound

`PaperLib.Combinatorics.Ramsey.ShelahUpward` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/ShelahUpward.lean) · 17 public theorems · 5 definitions · 445 lines

This module develops Shelah's block-interval invariance argument and the resulting primitive-recursive upper bound on `Combinatorics.halesJewettNumber`:

1. **Interval-substituted block words (`Combinatorics.shelahIntervalWord`)**: words assigning `α` before `k i`, `γ i` on `[k i, l i)`, and `β` from `l i` onward inside block `i < r`, together with the heterogeneous block-interval invariance theorem `Combinatorics.exists_shelahBlockIntervals_invariant` when block lengths dominate `|C| ^ (|Λ| ^ (r - 1 - i + ∑_{j < i} m_j))`.
2. **Tower sequences and primitive-recursive bound**: `Combinatorics.shelahUpwardExp`, `Combinatorics.shelahUpwardBlock`, `Combinatorics.shelahUpwardTotal`, `Combinatorics.shelahPrimRecHJ`, the upward inductive step `Combinatorics.shelahUpwardTotal_isHalesJewett_succ`, and the bound `Combinatorics.halesJewettNumber_le_shelahPrimRecHJ`.

**Main declarations**

- `Combinatorics.shelahIntervalWord`, `Combinatorics.shelahIntervalWord_def`, `Combinatorics.shelahIntervalWord_apply`, `Combinatorics.shelahIntervalWord_lt`, `Combinatorics.shelahIntervalWord_mem`, `Combinatorics.shelahIntervalWord_ge`
- `Combinatorics.exists_shelahBlockIntervals_invariant`
- `Combinatorics.shelahUpwardExp`, `Combinatorics.shelahUpwardExp_eq_sum`, `Combinatorics.shelahUpwardBlock`, `Combinatorics.shelahUpwardTotal`, `Combinatorics.shelahPrimRecHJ`, `Combinatorics.shelahUpwardTotal_isHalesJewett_succ`, `Combinatorics.halesJewettNumber_le_shelahPrimRecHJ`

**Sources**: [Landman & Robertson 2003](https://doi.org/10.1090/stml/024), *Ramsey Theory on the Integers*; [Todorcevic 2010](https://doi.org/10.1515/9781400835409), *Introduction to Ramsey Spaces*; [Shelah 1988](https://doi.org/10.1090/s0894-0347-1988-0929498-x), *Primitive Recursive Bounds for Van Der Waerden Numbers*; [Hales & Jewett 1963](https://doi.org/10.1090/s0002-9947-1963-0143712-1), *Regularity and positional games*


### Shift Graphs, Chromatic Thresholds, Tower Lower Bounds, and Ordered Path Ramsey Numbers

`PaperLib.Combinatorics.Ramsey.ShiftGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/ShiftGraph.lean) · 72 public theorems · 17 definitions · 1,318 lines

This module develops finite Erdős–Hajnal shift graphs on `k`-element subsets of `Fin N`, iterated base-`2` exponential towers, arity monotonicity of two-color uniform hypergraph Ramsey numbers, odd shift cycles and unbounded chromatic numbers, the shift-graph chromatic threshold `Finset.shiftColorMax` together with its exact `k = 1` and `k = 2` evaluations, the Harner–Entringer middle-binomial step-down and `4`-to-`3` color reduction yielding iterated exponential tower lower bounds on `shiftColorMax 4 k` and `shiftColorMax 3 k`, and ordered shift-path Ramsey numbers `Finset.shiftPathRamsey` and `Finset.shiftPathRamsey₂`.

**Main declarations**

- `Finset.tower`: base-`2` iterated exponential tower `tower i x` (`tower 0 x = 1`, `tower 1 x = x`, `tower (i + 2) x = 2 ^ tower (i + 1) x`).
- `Finset.hypergraphRamsey₂_mono_arity`, `Finset.hypergraphRamsey₂_diag_mono`: arity and diagonal monotonicity of `Finset.hypergraphRamsey₂`.
- `Finset.ShiftDir`, `Finset.shiftGraph`, `Finset.consecWindow`: directed shift relation, undirected shift `SimpleGraph` on `{e : Finset (Fin N) // e.card = k}`, and consecutive `k`-element windows of an order embedding `Fin m ↪o Fin N`.
- `Finset.three_le_chromaticNumber_shiftGraph`, `Finset.not_colorable_two_shiftGraph`, `Finset.shiftGraph_chromaticNumber_unbounded`: odd-loop chromatic lower bound at `2 * k + 1` and Ramsey unboundedness of `(shiftGraph N k).chromaticNumber` for `1 ≤ k`.
- `Finset.shiftColorMax`: maximum `N` for which `(shiftGraph N k).chromaticNumber ≤ q`, with `Finset.le_shiftColorMax_iff`, `Finset.shiftColorMax_one`, and `Finset.shiftColorMax_two`.
- `Finset.colorable_shiftGraph_succ_of_choose`, `Finset.colorable_shiftGraph_add_two_three_of_four`, `Finset.four_mul_tower_le_shiftColorMax_four`, `Finset.four_mul_tower_sub_two_le_shiftColorMax_three`, `Finset.four_mul_tower_le_shiftColorMax_three`: Harner–Entringer binomial color reduction, two-step `4`-to-`3` color reduction, and tower lower bounds on shift-graph chromatic thresholds.
- `Finset.IsShiftPath`, `Finset.IsShiftPathRamsey`, `Finset.IsShiftPathRamsey₂`, `Finset.shiftPathRamsey`, `Finset.shiftPathRamsey₂`: ordered shift paths, multicolor and two-color shift-path Ramsey predicates and numbers, window order-embedding characterization `Finset.isShiftPath_iff_exists_orderEmb`, hypergraph upper bound `Finset.shiftPathRamsey₂_le_hypergraphRamsey₂`, and exact length-`2` chromatic threshold identity `Finset.shiftPathRamsey_const_two_eq_shiftColorMax_add_one`.

**Sources**: [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Todorcevic 2010](https://doi.org/10.1515/9781400835409), *Introduction to Ramsey Spaces*; [Erdős, Hajnal & Rado 1965](https://doi.org/10.1007/bf01886396), *Partition relations for cardinal numbers*; [Conlon, Fox & Sudakov 2009](https://doi.org/10.1090/s0894-0347-09-00645-6), *Hypergraph Ramsey numbers*


### Shift Graphs, Line Digraph Isomorphisms, and Tower Chromatic Bounds

`PaperLib.Combinatorics.Ramsey.ShiftGraphExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/ShiftGraphExt.lean) · 53 public theorems · 29 definitions · 1,355 lines

This module develops finite shift digraphs `Digraph.shiftDigraph` and finite shift graphs `SimpleGraph.finsetShiftGraph`, connects higher-order shift digraphs to iterated line digraphs via `Digraph.shiftDigraphSuccIsoLineDigraph`, and establishes tight exponential-tower upper bounds and odd-cycle lower bounds on the chromatic number of `SimpleGraph.finsetShiftGraph N l`:

1. **Shift digraphs and shift graphs**: `Digraph.shiftDigraph N l` has vertex type `{s : Finset (Fin N) // s.card = l}` and a directed arc `u → v` (for `0 < l`) whenever an `(l + 1)`-element set `w ⊆ Fin N` yields `u` upon deleting its maximum and `v` upon deleting its minimum (equivalently, in `Finset.orderEmbOfFin` coordinates, `u_0 < v_0` and `u_{i + 1} = v_i`). Its inclusive underlying simple graph is `SimpleGraph.finsetShiftGraph N l`. We show that `Digraph.shiftDigraph N l` is oriented and loopless, `SimpleGraph.finsetShiftGraph N 0 = ⊥`, `SimpleGraph.finsetShiftGraph N 1 ≃g ⊤`, and `SimpleGraph.finsetShiftGraph` is monotone in `N` and antimonotone in colorability with respect to `l ≥ 1`.
2. **Line digraph isomorphism and chromatic step-down recurrences**: For `1 ≤ l`, `Digraph.shiftDigraphSuccIsoLineDigraph` establishes a canonical digraph isomorphism between `Digraph.shiftDigraph N (l + 1)` and `(Digraph.shiftDigraph N l).arcLineDigraph`. Combined with `PaperLib.Combinatorics.Digraph.LineDigraphColoring`, this yields the binary step-down (`2 ^ s → 2 * s`), Harner–Entringer binomial step-down (`choose (2 * s) s → 2 * s`), and two-step Poljak–Schmerl step-down (`4 → 3`).
3. **Most-significant differing bit coloring for pairs**: For `N ≤ 2 ^ k`, `SimpleGraph.finsetShiftGraphTwoColoringOfLeTwoPow` constructs a computable `Fin k`-coloring of `SimpleGraph.finsetShiftGraph N 2` by assigning each pair `{x < y}` the largest bit position `i < k` where `x` and `y` differ.
4. **Modified exponential tower and `3`-colorability bound**: `Nat.overlineExpTowerTwo` formalizes the tower `overline_tw_1(x) = 2x`, `overline_tw_{i + 1}(x) = 2 ^ (overline_tw_i(x) / 2)`. Comparing it with `Nat.expTowerTwo` and iterating the binary, Harner–Entringer, and Poljak–Schmerl step-downs produces both the colorability bound `SimpleGraph.finsetShiftGraph_colorable_three` and a computable `Fin 3`-coloring `SimpleGraph.finsetShiftGraphThreeColoring` whenever `4 ≤ l` and `N ≤ 4 * Nat.expTowerTwo (l - 3)`.
5. **Odd-cycle lower bound and exact chromatic number**: For `1 ≤ l` and `2 * l + 1 ≤ N`, constructing an explicit closed walk of length `2 * l + 1` in `SimpleGraph.finsetShiftGraph N l` proves `3 ≤ (SimpleGraph.finsetShiftGraph N l).chromaticNumber`, yielding `(SimpleGraph.finsetShiftGraph N l).chromaticNumber = 3` in the window `4 ≤ l` and `2 * l + 1 ≤ N ≤ 4 * Nat.expTowerTwo (l - 3)` (nonempty for all `l ≥ 5`).

**Main declarations**

- `Digraph.shiftDigraph`, `Digraph.shiftDigraph_def`, `Digraph.shiftDigraph_adj_iff`, `Digraph.shiftDigraph_adj_iff_orderEmbOfFin`, `Digraph.shiftDigraph_zero`, `Digraph.isOriented_shiftDigraph`, `Digraph.isLoopless_shiftDigraph`, `Digraph.shiftDigraphSuccIsoLineDigraph`, `Digraph.shiftDigraphDropMaxHom`, `Digraph.shiftDigraphMonoEmb`
- `SimpleGraph.finsetShiftGraph`, `SimpleGraph.finsetShiftGraph_def`, `SimpleGraph.finsetShiftGraph_adj_iff`, `SimpleGraph.finsetShiftGraph_adj_iff_orderEmbOfFin`, `SimpleGraph.finsetShiftGraph_zero`, `SimpleGraph.finsetShiftGraphOneIsoTop`, `SimpleGraph.chromaticNumber_finsetShiftGraph_one`, `SimpleGraph.finsetShiftGraphSuccIsoLineDigraph`, `SimpleGraph.finsetShiftGraphDropMaxHom`, `SimpleGraph.finsetShiftGraphMonoEmb`, `SimpleGraph.finsetShiftGraph_colorable_mono_left`, `SimpleGraph.finsetShiftGraph_colorable_mono_right`, `SimpleGraph.finsetShiftGraph_chromaticNumber_mono_right`
- `SimpleGraph.finsetShiftGraphTwoColoringOfLeTwoPow`, `SimpleGraph.finsetShiftGraph_two_colorable_of_le_two_pow`, `SimpleGraph.finsetShiftGraph_colorable_two_mul_of_two_pow`, `SimpleGraph.finsetShiftGraph_colorable_of_choose`, `SimpleGraph.finsetShiftGraph_colorable_of_choose_two_mul`, `SimpleGraph.finsetShiftGraph_colorable_three_of_four`
- `Nat.overlineExpTowerTwo`, `Nat.overlineExpTowerTwo_def`, `Nat.overlineExpTowerTwo_zero`, `Nat.overlineExpTowerTwo_one`, `Nat.overlineExpTowerTwo_succ_succ`, `Nat.overlineExpTowerTwo_succ_of_one_le`, `Nat.even_overlineExpTowerTwo`, `Nat.four_mul_iterExpTwo_le_overlineExpTowerTwo`, `Nat.four_mul_expTowerTwo_le_overlineExpTowerTwo`, `Nat.four_mul_expTowerTwo_succ_le_overlineExpTowerTwo_six`
- `SimpleGraph.finsetShiftGraphThreeColoring`, `SimpleGraph.finsetShiftGraph_colorable_three`, `SimpleGraph.finsetShiftGraph_chromaticNumber_le_three`, `SimpleGraph.finsetShiftGraph_colorable_overlineExpTowerTwo_step`, `SimpleGraph.finsetShiftGraph_colorable_two_mul_of_le_overlineExpTowerTwo`, `SimpleGraph.finsetShiftGraph_colorable_eight_of_le_overlineExpTowerTwo`, `SimpleGraph.finsetShiftGraph_chromaticNumber_le_eight_of_le_overlineExpTowerTwo`, `SimpleGraph.finsetShiftGraph_colorable_three_of_le_overlineExpTowerTwo`, `SimpleGraph.finsetShiftGraph_chromaticNumber_le_three_of_le_overlineExpTowerTwo`, `SimpleGraph.exists_odd_walk_finsetShiftGraph`, `SimpleGraph.three_le_chromaticNumber_finsetShiftGraph`, `SimpleGraph.finsetShiftGraph_chromaticNumber_eq_three`, `SimpleGraph.finsetShiftGraph_five_eleven_chromaticNumber_eq_three`

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Todorcevic 2010](https://doi.org/10.1515/9781400835409), *Introduction to Ramsey Spaces*; [Erdős, Hajnal & Rado 1965](https://doi.org/10.1007/bf01886396), *Partition relations for cardinal numbers*; [Conlon, Fox & Sudakov 2009](https://doi.org/10.1090/s0894-0347-09-00645-6), *Hypergraph Ramsey numbers*


### Quantitative Monochromatic Counting for Single Linear Equations

`PaperLib.Combinatorics.Ramsey.SingleEqCounting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/SingleEqCounting.lean) · 11 public theorems · 7 definitions · 1,457 lines

This module develops Deuber `(m, p, q)`-sets, proves the linearly independent Hales--Jewett Deuber Ramsey theorem over bounded nonnegative integer grids, and establishes the Frankl--Graham--Rödl quantitative monochromatic counting theorem for partition regular single linear equations over `ℤ`, together with its weighted fractional-coloring corollary and sharpness witness for `2 x₀ - x₁ = 0`.

**Main declarations**

- `Combinatorics.deuberSet`, `Combinatorics.deuberSet_def`, `Combinatorics.mem_deuberSet_iff`, `Combinatorics.smul_mem_deuberSet`, `Combinatorics.deuberSet_empty`: Deuber `(m, p, q)`-sets of integer vectors generated by `z : Fin m → Fin M → ℤ`.
- `Combinatorics.exists_mono_deuberSet_multicolor`, `Combinatorics.exists_mono_deuberSet`, `Combinatorics.forall_mem_Icc_of_exists_mono_deuberSet`: Hales--Jewett Deuber Ramsey theorems producing `ℚ`-linearly independent tuples whose Deuber sets lie in `[0, P]^M \ {0}` and are monochromatic.
- `Nat.exists_card_mono_singleEq_ge`, `Nat.exists_card_mono_singleEq_ge_fun`: Frankl--Graham--Rödl quantitative monochromatic counting theorems (`δ * N ^ (s - 1)` solutions in `[1, N]^s`) for any single nonzero equation `∑ i, c i * x i = 0` admitting a nonempty zero-sum coefficient subset.
- `Finset.exists_sum_mul_eq_zero_ge_of_sum_eq_one`: weighted simplex-valued version over `g : Fin r → ℤ → ℝ` summing to `1` on `[1, N]`.
- `Nat.not_exists_card_mono_doubleValue_ge`: sharpness counterexample via `2`-adic valuation parity for `c := ![2, -1]`.

**Sources**: [Landman & Robertson 2003](https://doi.org/10.1090/stml/024), *Ramsey Theory on the Integers*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Deuber 1973](https://doi.org/10.1007/bf01237897), *Partitionen und lineare Gleichungssysteme*; [Frankl, Graham & Rödl 1988](https://doi.org/10.1016/0097-3165(88)90020-9), *Quantitative theorems for regular systems of equations*; [Hales & Jewett 1963](https://doi.org/10.1090/s0002-9947-1963-0143712-1), *Regularity and positional games*


### Size Ramsey Numbers, Chvátal's Clique Theorem, and Edge-Minimal Ramsey Graphs

`PaperLib.Combinatorics.Ramsey.SizeRamsey` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/SizeRamsey.lean) · 40 public theorems · 3 definitions · 664 lines

Flags: 1 formalization caveat

This module develops two-color size Ramsey numbers and restricted size Ramsey numbers on top of `SimpleGraph.IsEdgeRamsey₂`, `SimpleGraph.edgeRamseyNumber₂`, and `SimpleGraph.cliqueRamsey`:

1. **Size Ramsey and restricted size Ramsey numbers**: `SimpleGraph.sizeRamseyNumber₂` and `SimpleGraph.restrictedSizeRamseyNumber₂`, attainment on `Fin N`, threshold characterizations, symmetry, isomorphism invariance, monotonicity, and the binomial upper bound `r̂(H₀, H₁) ≤ r*(H₀, H₁) ≤ (edgeRamseyNumber₂ H₀ H₁).choose 2`.
2. **Chvátal's clique size Ramsey theorem**: the chromatic-number edge lower bound `(r + 1).choose 2 ≤ #G.edgeFinset` for non-`r`-colorable finite graphs, yielding `r̂(K_s, K_t) = r*(K_s, K_t) = (cliqueRamsey s t).choose 2`.
3. **Edge-minimal Ramsey host graphs and clique membership**: `SimpleGraph.IsEdgeMinimalRamsey₂`, existence of edge-minimal spanning subgraphs, isolate-free support reduction, and the clique-membership property for `(H₀, K_n)`.
4. **Exact small values and `[Nontrivial]` witnesses**: `r̂(K₂, K₂) = r*(K₂, K₂) = 1`, `r̂(K₃, K₃) = 15`, and positive/negative `IsEdgeMinimalRamsey₂` witnesses on `Fin 3`.

**Main declarations**

- `SimpleGraph.sizeRamseyNumber₂`, `SimpleGraph.restrictedSizeRamseyNumber₂`: two-color size and restricted size Ramsey numbers, with attainment (`exists_isEdgeRamsey₂_*`), threshold equivalences (`sizeRamseyNumber₂_le_iff`, `restrictedSizeRamseyNumber₂_le_iff`, `le_sizeRamseyNumber₂_iff`, `le_sizeRamseyNumber₂_of_forall_card_edgeFinset`), symmetry (`*_comm`), isomorphism invariance (`*_congr`), monotonicity (`sizeRamseyNumber₂_mono`), and binomial upper bounds (`sizeRamseyNumber₂_le_restrictedSizeRamseyNumber₂`, `*_le_choose`).
- `SimpleGraph.choose_two_le_card_edgeFinset_of_not_colorable`, `SimpleGraph.sizeRamseyNumber₂_top_top_eq_choose`, `SimpleGraph.restrictedSizeRamseyNumber₂_top_top_eq_choose`: chromatic edge bound and Chvátal's clique size Ramsey theorem.
- `SimpleGraph.IsEdgeMinimalRamsey₂`, `SimpleGraph.exists_isEdgeMinimalRamsey₂_le`, `SimpleGraph.isEdgeRamsey₂_induce_support`, `SimpleGraph.isEdgeMinimalRamsey₂_induce_support`, `SimpleGraph.exists_isEdgeMinimalRamsey₂_support_univ`, `SimpleGraph.exists_isNClique_mem_of_isEdgeMinimalRamsey₂`: edge-minimal Ramsey host graphs and clique membership.
- `SimpleGraph.sizeRamseyNumber₂_top_fin_two`, `SimpleGraph.restrictedSizeRamseyNumber₂_top_fin_two`, `SimpleGraph.sizeRamseyNumber₂_top_fin_three_three`, `SimpleGraph.isEdgeMinimalRamsey₂_fromEdgeSet_fin_three`, `SimpleGraph.not_isEdgeMinimalRamsey₂_top_fin_three`, `SimpleGraph.exists_nontrivial_isEdgeMinimalRamsey₂_separation`: exact values and witnesses.

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Erdős, Faudree, Rousseau & Schelp 1978](https://doi.org/10.1007/bf02018930), *The size Ramsey number*; [Beck 1983](https://doi.org/10.1002/jgt.3190070115), *On size Ramsey number of paths, trees, and circuits. I*


### Bad-Subset and Bad-Pair Bounds for Sparse Regularity Inheritance

`PaperLib.Combinatorics.Ramsey.SparseBadSubsets` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/SparseBadSubsets.lean) · 7 public theorems · 7 definitions · 1,435 lines

Deterministic bad-subset and bad-pair counting theorems of Gerke, Kohayakawa, Rödl, and Steger (2007) for sparse regularity inheritance inside a host graph `F` with two-sided density `(1 ± η) p`.

**Main declarations**

- `SimpleGraph.HasTwoSidedDensityAtScale`, `SimpleGraph.hasTwoSidedDensityAtScale_def`, `SimpleGraph.hasTwoSidedDensityAtScale_iff`, `SimpleGraph.HasTwoSidedDensityAtScale.mono`, `SimpleGraph.hasTwoSidedDensityAtScale_top_fin4`, `SimpleGraph.not_hasTwoSidedDensityAtScale_bot_fin4`.
- `SimpleGraph.exists_eps_card_badOneSided_le`, `SimpleGraph.exists_eps_card_badTwoSided_le`.

**Sources**: [Janson, Łuczak & Ruciński 2000](https://doi.org/10.1002/9781118032718), *Random Graphs*; [Zhao 2023](https://doi.org/10.1017/9781009310956), *Graph Theory and Additive Combinatorics*; [Gerke, Kohayakawa, Rödl & Steger 2007](https://doi.org/10.1016/j.jctb.2006.03.004), *Small subsets inherit sparse ε-regularity*; [Kohayakawa & Rödl 2003](https://doi.org/10.1007/0-387-22444-0_9), *Szemerédi’s Regularity Lemma and Quasi-randomness*


### Sequential Hall Embedding in Sparse-Regular Cliques

`PaperLib.Combinatorics.Ramsey.SparseClassEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/SparseClassEmbedding.lean) · 4 public theorems · 15 definitions · 1,367 lines

This module establishes the deterministic class-by-class Hall embedding theorem for bounded-degree simple graphs equipped with a distance-three independent-set vertex partition into sparse-regular cliques, together with the sparse-regularity low-degree exceptional-set bound and concrete four- vertex candidate-set and subgraph-containment separation witnesses.

**Main declarations**

- `SimpleGraph.IsSparseRegular.card_filter_lt_of_add_le_sparseDensity`: in an `(ε, p)`-sparse- regular pair `(X, Y)` with `0 < p`, `0 < d'`, `0 < ε ≤ 1`, and `d' + ε ≤ G.sparseDensity p X Y`, strictly fewer than `ε * #X` vertices in `X` have fewer than `d' * p * #Y` neighbors in `Y`.
- `SimpleGraph.exists_copy_of_sparseRegular_clique`: sequential Hall's marriage embedding of any `n`-vertex graph `H` of maximum degree at most `Δ ≥ 2` with a distance-three `k`-coloring into a `k`-clique of `(ε_0, p)`-sparse-regular vertex classes in `G ≤ F` under bounded-tuple expansion in `F` and one-sided and two-sided sparse regularity inheritance in `G`.
- `SimpleGraph.isContained_matching_bipartite_fin4`, `SimpleGraph.not_isContained_cherry_matching_fin4`: positive and negative candidate-set and subgraph-containment separation witnesses on `Fin 4`.

**Sources**: [Zhao 2023](https://doi.org/10.1017/9781009310956), *Graph Theory and Additive Combinatorics*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Kohayakawa, Rödl, Schacht & Szemerédi 2011](https://doi.org/10.1016/j.aim.2011.01.004), *Sparse partition universal graphs for graphs of bounded degree*; [Gerke, Kohayakawa, Rödl & Steger 2007](https://doi.org/10.1016/j.jctb.2006.03.004), *Small subsets inherit sparse ε-regularity*


### Conditioned Subgraph-Star Probability Bounds for Sparse Regularity Inheritance

`PaperLib.Combinatorics.Ramsey.SparseHostEvents` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/SparseHostEvents.lean) · 14 public theorems · 2 definitions · 1,499 lines

Discrete product-measure (`Finset.bernoulliWeight`) upper bounds on one-sided and two-sided sparse regularity inheritance failures across spanning subgraphs `G ≤ F` on finite vertex types `V`, conditioned on the pair-density uniformity event `IsUniformFrom`, proved under standard Lean axioms.

**Main declarations**

- `PaperLib.SimpleGraph.IsUniformFrom`, `PaperLib.SimpleGraph.isUniformFrom_def`, `PaperLib.SimpleGraph.isUniformFrom_iff`, `PaperLib.SimpleGraph.IsUniformFrom.mono_eta`, `PaperLib.SimpleGraph.IsUniformFrom.mono_s_min`, `PaperLib.SimpleGraph.isUniformFrom_top`, `PaperLib.SimpleGraph.not_isUniformFrom_bot`.
- `PaperLib.SimpleGraph.edgeSampleGraph_edgeSet_ncard_le`, `PaperLib.SimpleGraph.card_interedges_edgeSampleGraph`, `PaperLib.SimpleGraph.card_heavy_deg_lt_smin`.
- `PaperLib.SimpleGraph.subgraphBadCell`, `PaperLib.SimpleGraph.mem_subgraphBadCell`, `PaperLib.SimpleGraph.sum_bernoulliWeight_conditioned_subgraph_le`, `PaperLib.SimpleGraph.sum_triples_subgraphBadCell_lt`.
- `PaperLib.SimpleGraph.badOneSided_prob_lt`, `PaperLib.SimpleGraph.badTwoSided_prob_lt`.

**Sources**: [Janson, Łuczak & Ruciński 2000](https://doi.org/10.1002/9781118032718), *Random Graphs*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Gerke, Kohayakawa, Rödl & Steger 2007](https://doi.org/10.1016/j.jctb.2006.03.004), *Small subsets inherit sparse ε-regularity*; [Kohayakawa, Rödl, Schacht & Szemerédi 2011](https://doi.org/10.1016/j.aim.2011.01.004), *Sparse partition universal graphs for graphs of bounded degree*


### Sparse Partition-Universal Host Graphs in Erdős–Rényi Random Graphs

`PaperLib.Combinatorics.Ramsey.SparseHostGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/SparseHostGraph.lean) · 13 public theorems · 9 definitions · 1,498 lines

Sparse host graphs `F : SimpleGraph (Fin N)` for the Kohayakawa–Rödl–Schacht–Szemerédi (2011) partition-universality theorem via `Finset.bernoulliWeight` and `SimpleGraph.edgeSampleGraph`, establishing edge-count control, pair uniformity, tuple expansion, and regularity inheritance.

**Main declarations**

- `SimpleGraph.HasDisjointTupleExpansion`, `SimpleGraph.hasDisjointTupleExpansion_def`, `SimpleGraph.hasDisjointTupleExpansion_iff`, `SimpleGraph.hasDisjointTupleExpansion_bot_fin4`, `SimpleGraph.not_hasDisjointTupleExpansion_top_fin4`.
- `SimpleGraph.HasOneSidedInheritanceAt`, `SimpleGraph.hasOneSidedInheritanceAt_def`, `SimpleGraph.hasOneSidedInheritanceAt_iff`, `SimpleGraph.hasOneSidedInheritanceAt_bot_fin4`, `SimpleGraph.not_hasOneSidedInheritanceAt_top_fin4`.
- `SimpleGraph.HasTwoSidedInheritanceAt`, `SimpleGraph.hasTwoSidedInheritanceAt_def`, `SimpleGraph.hasTwoSidedInheritanceAt_iff`, `SimpleGraph.hasTwoSidedInheritanceAt_bot_fin4`, `SimpleGraph.not_hasTwoSidedInheritanceAt_top_fin4`.
- `SimpleGraph.exists_sparse_partition_host`.

**Sources**: [Janson, Łuczak & Ruciński 2000](https://doi.org/10.1002/9781118032718), *Random Graphs*; [Frieze & Karoński 2015](https://doi.org/10.1017/cbo9781316339831), *Introduction to Random Graphs*; [Kohayakawa, Rödl, Schacht & Szemerédi 2011](https://doi.org/10.1016/j.aim.2011.01.004), *Sparse partition universal graphs for graphs of bounded degree*; [Gerke, Kohayakawa, Rödl & Steger 2007](https://doi.org/10.1016/j.jctb.2006.03.004), *Small subsets inherit sparse ε-regularity*


### Bernoulli Conditioning, Weighted Chernoff Bounds, and Sparse Right-Subsampling

`PaperLib.Combinatorics.Ramsey.SparseHostSubsampling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/SparseHostSubsampling.lean) · 13 public theorems · 1 definitions · 1,024 lines

Product-weight conditioning identities, `[0, 1]`-weighted multiplicative Chernoff bounds, disjoint-bundle moment generating functions, and probabilistic right-subsampling of sparse-density and sparse-regularity pairs in upper-uniform host graphs.

**Main declarations**

- `PaperLib.Finset.sum_union_bernoulliWeight_le`, `PaperLib.Finset.sum_biUnion_bernoulliWeight_le`, `PaperLib.Finset.exists_mem_powerset_notMem_of_sum_lt`.
- `PaperLib.Finset.bernoulliWeight_weighted_sum_approx`, `PaperLib.Finset.sum_bernoulliWeight_prod_disjoint_bundles`, `PaperLib.Finset.sum_bernoulliWeight_conditioned_stars`.
- `PaperLib.Nat.choose_mul_pow_le`.
- `PaperLib.SimpleGraph.IsGoodSparsePair`, `PaperLib.SimpleGraph.isGoodSparsePair_iff`, `PaperLib.SimpleGraph.isGoodSparsePair_comm`, `PaperLib.SimpleGraph.isGoodSparsePair_mono`.
- `PaperLib.SimpleGraph.sum_deg_eq_card_interedges`, `PaperLib.SimpleGraph.bernoulliWeight_sparseDensity_approx`, `PaperLib.SimpleGraph.exists_right_subsample`.

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Janson, Łuczak & Ruciński 2000](https://doi.org/10.1002/9781118032718), *Random Graphs*; [Gerke, Kohayakawa, Rödl & Steger 2007](https://doi.org/10.1016/j.jctb.2006.03.004), *Small subsets inherit sparse ε-regularity*; [Kohayakawa, Rödl, Schacht & Szemerédi 2011](https://doi.org/10.1016/j.aim.2011.01.004), *Sparse partition universal graphs for graphs of bounded degree*


### Stahl's Matching–Clique Ramsey Theorem and Two-Color Graph-Complement Bridge

`PaperLib.Combinatorics.Ramsey.StahlMatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/StahlMatching.lean) · 27 public theorems · 0 definitions · 722 lines

This module establishes the graph-complement bridge for two-color edge-Ramsey arrows and numbers `SimpleGraph.IsEdgeRamsey₂` and `SimpleGraph.edgeRamseyNumber₂`, develops the containment and extraction API for the canonical matching graph $\ell K_2$ realized directly as `SimpleGraph.cliqueUnion (fun _ : Fin l ↦ 2)`, proves a greedy bipartite matching lemma, and establishes Stahl's matching–clique Ramsey theorem $R(\ell K_2, K_n) = 2\ell + n - 2$ for $\ell \ge 1$ and $n \ge 2$ together with its boundary evaluation $R(\ell K_2, K_1) = 1$ and induced-subgraph matching-plus-remainder extraction corollaries.

**Main declarations**

- `SimpleGraph.isEdgeRamsey₂_top_iff_isContained_or_compl`, `SimpleGraph.edgeRamseyNumber₂_le_iff_forall_isContained_or_compl`, `SimpleGraph.isContained_or_compl_of_edgeRamseyNumber₂_le`, `SimpleGraph.top_isContained_compl_iff_exists_isNIndepSet`, `SimpleGraph.isContained_or_exists_isNIndepSet_of_edgeRamseyNumber₂_le`, `SimpleGraph.lt_edgeRamseyNumber₂_of_avoid`, `SimpleGraph.not_top_isContained_compl_iff_indepNum_lt`, `SimpleGraph.indepNum_le_of_not_top_isContained_compl`, `SimpleGraph.edgeRamseyNumber₂_eq_of_iso`: two-color graph-complement Ramsey bridge, independence-number characterizations, and isomorphism invariance of `SimpleGraph.edgeRamseyNumber₂`.
- `SimpleGraph.cliqueUnion_two_isContained_iff`, `SimpleGraph.cliqueUnion_two_isContained_zero`, `SimpleGraph.cliqueUnion_two_isContained_one_iff`, `SimpleGraph.cliqueUnion_two_isContained_of_le`, `SimpleGraph.cliqueUnion_two_isContained_induce_mono`, `SimpleGraph.cliqueUnion_two_isContained_induce_union`, `SimpleGraph.cliqueUnion_two_isContained_induce_of_isClique`, `SimpleGraph.exists_matching_and_remainder_of_cliqueUnion_two_isContained`: containment, monotonicity, disjoint-union, clique, and remainder-extraction API for the canonical matching graph `cliqueUnion (fun _ : Fin l ↦ 2)`.
- `SimpleGraph.exists_injOn_mem_adj_of_forall_card_le`, `SimpleGraph.cliqueUnion_two_isContained_induce_union_of_forall_card_le`: greedy bipartite matching lemma and its induced matching-graph formulation.
- `SimpleGraph.edgeRamseyNumber₂_cliqueUnion_two_top_le`, `SimpleGraph.le_edgeRamseyNumber₂_cliqueUnion_two_top`, `SimpleGraph.edgeRamseyNumber₂_cliqueUnion_two_top`, `SimpleGraph.edgeRamseyNumber₂_cliqueUnion_two_top_one`, `SimpleGraph.cliqueUnion_two_isContained_induce_of_not_top_compl`, `SimpleGraph.exists_matching_and_remainder_of_not_top_compl`, `SimpleGraph.cliqueUnion_two_isContained_induce_div_two_sub`: Stahl's matching–clique Ramsey theorem $R(\ell K_2, K_n) = 2\ell + n - 2$ and induced-subgraph matching extraction corollaries.
- `SimpleGraph.exists_nontrivial_stahlMatching_witness`: concrete nontrivial evaluations $R(2 K_2, K_3) = 5$, $R(K_2, K_6) = 6$, and matching/avoidance witnesses.

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Ramsey 1930](https://doi.org/10.1112/plms/s2-30.1.264), *On a Problem of Formal Logic*; [Erdős & Gallai 1959](https://doi.org/10.1007/bf02024498), *On maximal paths and circuits of graphs*


### Star–Clique Ramsey Numbers, Excess-Edge Matching Dichotomy, and Cut-Peeling Bounds

`PaperLib.Combinatorics.Ramsey.StarClique` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/StarClique.lean) · 28 public theorems · 2 definitions · 1,219 lines

Extremal and size-Ramsey foundations for star–clique pairs `(K_{1,k}, K_n)` directly on canonical `Mathlib` (`SimpleGraph.starGraph`, `SimpleGraph.Subgraph.IsMatching`, `SimpleGraph.deleteEdges`) and `PaperLib` (`SimpleGraph.IsEdgeRamsey₂`, `SimpleGraph.edgeRamseyNumber₂`) carriers:

- Exact star containment via vertex degrees and maximum degree, the `(K_{1,k}, K_n)` edge-Ramsey characterization, the exact star–clique Ramsey number `r(K_{1,k}, K_n) = k(n - 1) + 1`, and the host vertex-count lower bound.
- The Faudree–Sheehan excess-edge matching dichotomy (`#G.edgeFinset ≥ k.choose 2 + 1`, `2 ≤ k`) and its odd-`k` and small-order corollaries.
- `SimpleGraph.incidentEdgeFinset`, Pikhurko's cut-peeling lemma, induced Ramsey step-down from a low-degree complement, and Pikhurko's quadratic edge bound `k ^ 2 * (n - 1).choose 2 ≤ #E(G)`.
- The join graph `K_a + \overline{K}_b` (`SimpleGraph.completeJoinIndep`), its exact edge count, and the Erdős / Faudree–Sheehan upper Ramsey construction.

**Main declarations**

- `SimpleGraph.support_starGraph_eq_univ`, `SimpleGraph.starGraph_isContained_iff_exists_le_degree`, `SimpleGraph.starGraph_isContained_iff_le_maxDegree`, `SimpleGraph.isEdgeRamsey₂_starGraph_top_iff`, `SimpleGraph.edgeRamseyNumber₂_starGraph_top`, `SimpleGraph.le_card_of_isEdgeRamsey₂_starGraph_top`
- `SimpleGraph.exists_isMatching_ncard_eq_card_edgeFinset_iff_forall_degree_le_one`, `SimpleGraph.two_mul_ncard_edgeSet_le_card_of_isMatching`, `SimpleGraph.exists_induce_minDegree_ge_one_or_exists_isMatching`, `SimpleGraph.exists_induce_minDegree_ge_one_of_odd`, `SimpleGraph.exists_induce_minDegree_ge_one_of_card_lt_two_mul_edgeFinset`
- `SimpleGraph.incidentEdgeFinset`, `SimpleGraph.exists_cutPeeling_subset`, `SimpleGraph.isEdgeRamsey₂_induce_of_compl_maxDegree_lt`, `SimpleGraph.mul_choose_two_le_card_edgeFinset_of_isEdgeRamsey₂_starGraph_top`
- `SimpleGraph.completeJoinIndep`, `SimpleGraph.card_edgeFinset_completeJoinIndep`, `SimpleGraph.isEdgeRamsey₂_completeJoinIndep_starGraph_top`, `SimpleGraph.isEdgeRamsey₂_completeJoinIndep_starGraph_three`
- `SimpleGraph.edgeRamseyNumber₂_starGraph_two_three`, `SimpleGraph.card_edgeFinset_completeJoinIndep_three_two`, `SimpleGraph.exists_nontrivial_completeJoinIndep_witness`

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Erdős, Faudree, Rousseau & Schelp 1978](https://doi.org/10.1007/bf02018930), *The size Ramsey number*; [Faudree & Sheehan 1983](https://doi.org/10.1016/0012-365x(83)90248-0), *Size Ramsey numbers involving stars*


### Restricted Size Ramsey Numbers of Stars versus Cliques

`PaperLib.Combinatorics.Ramsey.StarCliqueSize` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/StarCliqueSize.lean) · 18 public theorems · 1 definitions · 519 lines

This module establishes the Faudree–Sheehan exact formula for the restricted size Ramsey number `r*(K_{1,k}, K_n)` together with the matching-complement Ramsey host graph `K_{2m + 1} \setminus m K_2`, the partition obstruction for low-edge complements, and the Erdős–Faudree–Rousseau–Schelp quadratic lower bound for the unrestricted size Ramsey number `r̂(K_{1,k}, K_n)`.

**Main declarations**

- `SimpleGraph.finMatching`, `SimpleGraph.finMatching_def`, `SimpleGraph.finMatching_adj`, `SimpleGraph.degree_finMatching_le_one`, `SimpleGraph.card_edgeFinset_finMatching`, `SimpleGraph.card_edgeFinset_compl_finMatching`, `SimpleGraph.isEdgeRamsey₂_compl_finMatching_starGraph_top`: the `m`-edge matching on `Fin (2 * m + 1)`, its exact edge counts, and the matching-complement `(K_{1,k}, K_n)` Ramsey theorem for even `k ≥ 2` via Brooks' theorem.
- `SimpleGraph.not_isEdgeRamsey₂_of_exists_induce_compl_minDegree_ge_one`: partition obstruction ruling out the `(K_{1,k}, K_n)` edge-Ramsey property on `k(n - 1) + 1` vertices whenever `Fᶜ` admits a `(k + 1)`-vertex induced subgraph of minimum degree at least `1`.
- `SimpleGraph.restrictedSizeRamseyNumber₂_starGraph_top`, `SimpleGraph.restrictedSizeRamseyNumber₂_starGraph_top_of_odd`, `SimpleGraph.restrictedSizeRamseyNumber₂_starGraph_top_of_even_of_lt`, `SimpleGraph.restrictedSizeRamseyNumber₂_starGraph_top_of_even_of_lt_eq`, `SimpleGraph.restrictedSizeRamseyNumber₂_starGraph_top_of_le`: the Faudree–Sheehan exact formula for `r*(K_{1,k}, K_n)` (`2 ≤ k`, `2 ≤ n`) and its parity/regime corollaries.
- `SimpleGraph.mul_choose_two_le_sizeRamseyNumber₂_starGraph_top`, `SimpleGraph.erdos_faudree_rousseau_schelp_starGraph_top_lower_bound`: quadratic lower bounds for the unrestricted size Ramsey number `r̂(K_{1,k}, K_n)`.
- `SimpleGraph.restrictedSizeRamseyNumber₂_starGraph_two_two`, `SimpleGraph.restrictedSizeRamseyNumber₂_starGraph_two_three`, `SimpleGraph.restrictedSizeRamseyNumber₂_starGraph_three_three`, `SimpleGraph.exists_nontrivial_finMatching_witness`: concrete evaluations and `[Nontrivial]` witnesses.

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Faudree & Sheehan 1983](https://doi.org/10.1016/0012-365x(83)90248-0), *Size Ramsey numbers involving stars*; [Erdős, Faudree, Rousseau & Schelp 1978](https://doi.org/10.1007/bf02018930), *The size Ramsey number*


### Star-Critical Ramsey Numbers and Edge-Augmented Stars

`PaperLib.Combinatorics.Ramsey.StarCritical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/StarCritical.lean) · 83 public theorems · 11 definitions · 1,242 lines

Flags: 1 formalization caveat

This module formalizes the Hook–Isaak star-critical Ramsey framework and the edge-augmented star graph $K_{1,m} + e$ on `SimpleGraph`:

- **Positive Ramsey thresholds**: `1 ≤ edgeRamseyNumber₂`, `2 ≤ edgeRamseyNumber₂` under `support = Set.univ`, and `edgeRamseyNumber₂_eq_sInf_pos`.
- **Star-critical host graphs**: `SimpleGraph.starCriticalHost N k` ($K_N \sqcup K_{1,k}$ on `Option (Fin N)`), `SimpleGraph.starCriticalHostDeleteOne N v₀` ($K_{N+1} - \{\infty, v_0\}$), monotonicity, exact vertex degrees, core embeddings, canonical isomorphisms, two-color edge-labeling constructors, core-pullback degree splitting, and zero-attachment arrowing.
- **Star-critical Ramsey numbers**: `SimpleGraph.starCriticalRamseyNumber₂`, attainment, threshold equivalences, symmetry, isomorphism invariance, and the Hook–Isaak bounds $1 \le r_*(H_0, H_1) \le r(H_0, H_1) - 1$.
- **Edge-augmented stars**: `SimpleGraph.starPlusEdge m` ($K_{1,m} + e$ on `Fin (m + 1)`), leaf-edge uniqueness up to isomorphism, exact vertex degrees, triangle obstruction, exact containment characterization, and avoidance-to-clique / star-forcing principles.
- **Concrete witnesses**: $r_*(K_{1,2}, K_3) = 3$ and $r_*(K_2 \sqcup K_1, K_2) = 0$.

**Main declarations**

- `SimpleGraph.one_le_edgeRamseyNumber₂`, `SimpleGraph.edgeRamseyNumber₂_eq_sInf_pos`, `SimpleGraph.two_le_edgeRamseyNumber₂_of_support_eq_univ`
- `SimpleGraph.starCriticalHost`, `SimpleGraph.starCriticalHostSelfIsoTop`, `SimpleGraph.starCriticalHostCoreEmbedding`, `SimpleGraph.starCriticalHostDeleteOne`, `SimpleGraph.starCriticalHostSubOneIsoDeleteOne`, `SimpleGraph.starCriticalEdgeLabeling`, `SimpleGraph.starCriticalDeleteOneEdgeLabeling`, `SimpleGraph.degree_labelGraph_starCriticalHost_some`, `SimpleGraph.isEdgeRamsey₂_starCriticalHost_zero_iff`
- `SimpleGraph.starCriticalRamseyNumber₂`, `SimpleGraph.starCriticalRamseyNumber₂_le_iff`, `SimpleGraph.lt_starCriticalRamseyNumber₂_iff`, `SimpleGraph.starCriticalRamseyNumber₂_eq_iff`, `SimpleGraph.starCriticalRamseyNumber₂_comm`, `SimpleGraph.starCriticalRamseyNumber₂_eq_of_iso`, `SimpleGraph.hook_isaak_starCriticalRamseyNumber₂_bounds`, `SimpleGraph.starCriticalRamseyNumber₂_eq_sInf_pos`
- `SimpleGraph.starPlusEdge`, `SimpleGraph.starPlusEdgeIsoStarSupEdge`, `SimpleGraph.starPlusEdge_isContained_iff`, `SimpleGraph.isClique_of_subset_neighborSet_of_not_starPlusEdge`, `SimpleGraph.isClique_neighborSet_compl_of_not_starPlusEdge_compl`, `SimpleGraph.starGraph_isContained_of_not_starPlusEdge`, `SimpleGraph.starGraph_isContained_of_not_starPlusEdge_compl`
- `SimpleGraph.starCriticalRamseyNumber₂_starGraph_two_top_three`, `SimpleGraph.starCriticalRamseyNumber₂_starCriticalHost_two_zero_top_two`

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Hook & Isaak 2010](https://doi.org/10.1016/j.dam.2010.11.007), *Star-critical Ramsey numbers*; [Erdős, Faudree, Rousseau & Schelp 1978](https://doi.org/10.1007/bf02018930), *The size Ramsey number*


### Stone–Čech Ultrafilter Semigroups, Piecewise Syndetic Sets, and Central Sets

`PaperLib.Combinatorics.Ramsey.StoneCechSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/StoneCechSemigroup.lean) · 103 public theorems · 8 definitions · 1,437 lines

This module develops multiplicative Stone–Čech ultrafilter multiplication `Ultrafilter.betaMul` paired via `@[to_additive]` with `Ultrafilter.ultraAdd` without installing orphan global algebraic instances on `Ultrafilter α`, clopen basic neighborhoods `Ultrafilter.basicSet`, left ideals, minimal left ideals, idempotents, and minimal idempotents in `Ultrafilter S` together with the Ellis–Numakura structure theorem, general semigroup piecewise syndetic sets (`Set.IsSemigroupPiecewiseSyndetic`, `Set.IsAddSemigroupPiecewiseSyndetic`) and central sets (`Set.IsSemigroupCentral`, `Set.IsAddSemigroupCentral`), their Stone–Čech characterizations and partition regularity, bridges between `(ℕ, +)` and `(ℕ+, +)` size notions, infinitude and finite-difference invariance in infinite cancellative semigroups, and `[Nontrivial]` separation witnesses.

**Main declarations**

- `Ultrafilter.betaMul`, `Ultrafilter.basicSet`, `Ultrafilter.IsMulLeftIdeal`, `Ultrafilter.IsMinimalMulLeftIdeal`, `Ultrafilter.IsUltraMulIdempotent`, `Ultrafilter.IsMinimalUltraMulIdempotent`, `Ultrafilter.exists_isMinimalMulLeftIdeal_subset`, `Ultrafilter.betaMul_eq_self_of_mem_isMinimalMulLeftIdeal`: Stone–Čech semigroup operation, clopen basic sets, left ideals, idempotents, and Ellis–Numakura structure theorems (with `@[to_additive]` counterparts).
- `Set.IsSemigroupPiecewiseSyndetic`, `Set.IsAddSemigroupPiecewiseSyndetic`, `Set.IsSemigroupCentral`, `Set.IsAddSemigroupCentral`, `Set.isThickSet_iff_exists_isMinimalMulLeftIdeal_subset`, `Set.isSyndeticSet_iff_forall_isMinimalMulLeftIdeal`, `Set.isSemigroupPiecewiseSyndetic_iff_exists_isMinimalMulLeftIdeal`, `Set.isSemigroupPiecewiseSyndetic_iff_exists_isSyndeticSet_inter_isThickSet`, `Set.exists_isSemigroupPiecewiseSyndetic_of_finite_cover`, `Set.exists_isSemigroupCentral_of_finite_cover`: semigroup largeness characterizations and partition regularity.
- `Set.IsSemigroupPiecewiseSyndetic.infinite`, `Set.isSemigroupPiecewiseSyndetic_diff_finite_iff`, `Set.isAddThickSet_iff_isThick_nat`, `Set.isAddSyndeticSet_iff_isSyndetic_nat`, `Set.isAddSemigroupPiecewiseSyndetic_iff_isPiecewiseSyndetic_nat`, `Set.isAddThickSet_pnat_iff_image_val`, `Set.isAddSyndeticSet_pnat_iff_image_val`, `Set.isAddSemigroupPiecewiseSyndetic_pnat_iff_image_val`, `Set.isAddSemigroupPiecewiseSyndetic_image_mul_left_iff`, `Set.isAddSemigroupPiecewiseSyndetic_pnat_image_mul_left_iff`: cancellative infinitude, bridges between `(ℕ, +)` and `(ℕ+, +)`, and positive-dilation invariance.

**Sources**: [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Todorcevic 2010](https://doi.org/10.1515/9781400835409), *Introduction to Ramsey Spaces*; [Hindman 1974](https://doi.org/10.1016/0097-3165(74)90023-5), *Finite sums from sequences within cells of a partition of N*


### Sumset-Product Ramsey Numbers and Fixed-Height Exponential Towers

`PaperLib.Combinatorics.Ramsey.SumSetProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/SumSetProduct.lean) · 56 public theorems · 8 definitions · 799 lines

Flags: states conjecture(s)

This module develops the finitary and infinitary Ramsey theory of sumset-product configurations `{x₁, x₂, x₁ + x₂} ∪ {y₁, y₂, y₁ + y₂} ∪ (X · Y)` in the positive integers under standard Lean axioms:

1. **Sumset-product configurations and finitary Ramsey predicates**: `Combinatorics.sumTriple`, `Combinatorics.sumSetProdSet`, `Combinatorics.HasMonoSumSetProd`, and `Combinatorics.IsSumSetProdRamsey`, with symmetry, cardinality bounds, interval containment characterizations, palette functoriality, and equivalence between interval colorings and global colorings of `ℕ`.
2. **Beiglböck–Bergelson–Hindman–Strauss sumset-product theorem**: using minimal additive idempotents in `Ultrafilter ℕ+`, closure under principal left multiplication via distributivity, Ellis's idempotent theorem on `closure {e | ultraAdd e e = e}`, and Tychonoff compactness of `ℕ+ → κ`, we prove `Combinatorics.exists_mono_sumSetProd_pnat` and `Combinatorics.exists_isSumSetProdRamsey`.
3. **Threshold function and small-color bounds**: `Combinatorics.sumSetProdRamsey` with least-element and threshold characterizations, monotonicity in the number of colors, exact values `sumSetProdRamsey 0 = 1` and `sumSetProdRamsey 1 = 4`, and `25 ≤ sumSetProdRamsey 2`.
4. **Canonical fixed-height exponential tower problem**: `Combinatorics.SumSetProdTowerConjecture`, the base-`b` iterated exponential tower `Combinatorics.iterPow`, and the equivalences `Combinatorics.sumSetProdTowerConjecture_iff_iterPow` and `Combinatorics.sumSetProdTowerConjecture_iff_exists_kalmarElementary₁` together with `Combinatorics.kalmarElementary₁_bound_of_sumSetProdTowerConjecture`.

**Main declarations**

- `Combinatorics.sumTriple`, `Combinatorics.sumSetProdSet`, `Combinatorics.HasMonoSumSetProd`, `Combinatorics.IsSumSetProdRamsey`, `Combinatorics.isSumSetProdRamsey_iff_nat`.
- `Combinatorics.exists_mono_sumSetProd_pnat_gt`, `Combinatorics.exists_mono_sumSetProd_pnat`, `Combinatorics.exists_isSumSetProdRamsey`.
- `Combinatorics.sumSetProdRamsey`, `Combinatorics.isLeast_sumSetProdRamsey`, `Combinatorics.sumSetProdRamsey_le_iff`, `Combinatorics.monotone_sumSetProdRamsey`, `Combinatorics.sumSetProdRamsey_zero`, `Combinatorics.sumSetProdRamsey_one`, `Combinatorics.twenty_five_le_sumSetProdRamsey_two`.
- `Combinatorics.SumSetProdTowerConjecture`, `Combinatorics.iterPow`, `Combinatorics.sumSetProdTowerConjecture_iff_iterPow`, `Combinatorics.sumSetProdTowerConjecture_iff_exists_kalmarElementary₁`, `Combinatorics.kalmarElementary₁_bound_of_sumSetProdTowerConjecture`.

**Literature-linked results**

- *conjecture, exact match* — Open fixed-height exponential tower conjecture for sumset-product Ramsey numbers. (1 declaration; Moreira 2017; Moreira, Richter & Robertson 2019)

**Sources**: [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Landman & Robertson 2003](https://doi.org/10.1090/stml/024), *Ramsey Theory on the Integers*; [Moreira 2017](https://doi.org/10.4007/annals.2017.185.3.10), *Monochromatic sums and products in N*; [Moreira, Richter & Robertson 2019](https://doi.org/10.4007/annals.2019.189.2.4), *A proof of a sumset conjecture of Erdős*


### Syndetic, Thick, and Piecewise Syndetic Sets of Natural Numbers

`PaperLib.Combinatorics.Ramsey.Syndetic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/Syndetic.lean) · 95 public theorems · 14 definitions · 1,406 lines

Flags: 1 formalization caveat

This module develops bounded-gap finite sets, relative intervals, syndetic sets, thick sets, piecewise syndetic sets, arithmetic-progression sets, and partition regularity on `ℕ`:

1. **Bounded gaps and gap size on `Finset ℕ`**: `Finset.HasBoundedGaps` and `Finset.gapSize` (defined as `1` when `H.card ≤ 1` and as the maximum consecutive gap via `orderEmbOfFin` otherwise), with monotonicity, shift invariance, and interval evaluations.
2. **Relative intervals (`Set.IsIntervalOf`, `Finset.IsIntervalOf`)**: order-convex subsets `I ⊆ X`, closed-interval filter characterization `Finset.isIntervalOf_iff_eq_filter_Icc`, shift invariance, and the interval-hull theorem (`Finset.exists_isIntervalOf_superset_hasBoundedGaps`).
3. **Syndetic, thick, piecewise syndetic, AP sets, and partition regularity**: `Set.IsSyndeticWith`, `Set.IsSyndetic`, `Set.IsThick`, `Set.IsPiecewiseSyndeticWith`, `Set.IsPiecewiseSyndetic`, `Set.ContainsArithProgOfLength`, `Set.IsAPSet`, and `Set.IsPartitionRegular`, with syndetic--thick duality, syndetic-intersection-thick decomposition, and four-way TFAE characterization.
4. **Rabung's theorem, Brown's lemma, and partition regularity**: Rabung's theorem `Set.IsPiecewiseSyndetic.isAPSet`, the AP-vs-piecewise-syndetic separation `exists_isAPSet_not_isPiecewiseSyndetic`, Brown's lemma `brown_lemma`, partition regularity of piecewise syndetic and AP sets, infinitary van der Waerden, and non-vacuity witnesses.

**Main declarations**

- `Finset.HasBoundedGaps`, `Finset.hasBoundedGaps_def`, `Finset.hasBoundedGaps_iff`, `Finset.HasBoundedGaps.mono`, `Finset.hasBoundedGaps_image_add_left_iff`, `Finset.hasBoundedGaps_image_add_right_iff`, `Finset.hasBoundedGaps_iff_orderEmbOfFin`, `Finset.gapSize`, `Finset.gapSize_def`, `Finset.gapSize_pos`, `Finset.gapSize_eq_one_of_card_le_one`, `Finset.hasBoundedGaps_gapSize`, `Finset.gapSize_le_of_hasBoundedGaps`, `Finset.gapSize_le_iff_of_one_le`, `Finset.gapSize_eq_iff_of_two_le`, `Finset.gapSize_image_add_left`, `Finset.gapSize_image_add_right`, `Finset.gapSize_Ico`, `Finset.gapSize_Icc`.
- `Set.IsIntervalOf`, `Set.isIntervalOf_def`, `Set.isIntervalOf_iff`, `Finset.IsIntervalOf`, `Finset.isIntervalOf_def`, `Finset.isIntervalOf_iff`, `Finset.isIntervalOf_iff_eq_filter_Icc`, `Finset.exists_isIntervalOf_superset_hasBoundedGaps`.
- `Set.IsSyndeticWith`, `Set.IsSyndetic`, `Set.IsThick`, `Set.isSyndetic_iff_not_isThick_compl`, `Set.IsPiecewiseSyndeticWith`, `Set.IsPiecewiseSyndetic`, `Set.ContainsArithProgOfLength`, `Set.IsAPSet`, `Set.IsPartitionRegular`.
- `Set.isPiecewiseSyndetic_iff_exists_syndetic_inter_thick`, `Set.isPiecewiseSyndetic_tfae`, `Set.IsPiecewiseSyndetic.isAPSet`, `exists_isAPSet_not_isPiecewiseSyndetic`, `brown_lemma`, `isPartitionRegular_piecewiseSyndetic`, `vanDerWaerden_infinitary`, `isPartitionRegular_isAPSet`.

**Sources**: [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Hindman 1974](https://doi.org/10.1016/0097-3165(74)90023-5), *Finite sums from sequences within cells of a partition of N*; [Hales & Jewett 1963](https://doi.org/10.1090/s0002-9947-1963-0143712-1), *Regularity and positional games*


### Tight-Cycle Covers, Subhypergraph Ramsey Numbers, and Hypergraph Cycle Conjectures

`PaperLib.Combinatorics.Ramsey.TightCycleCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/TightCycleCover.lean) · 72 public theorems · 13 definitions · 1,089 lines

Flags: states conjecture(s)

This module develops total `k`-uniform tight cycles, two-colour vertex-disjoint monochromatic tight-cycle covers, subhypergraph two-colour Ramsey numbers, and canonical open conjectures for finite `k`-uniform hypergraphs (`TauCeti.UniformHypergraph k V`) under standard Lean axioms:

1. **Total `k`-uniform tight cycles** (`namespace Combinatorics`): `tightCycleTotal k m`, defined for all `k, m : ℕ` without domain guards, agreeing with `TauCeti.UniformHypergraph.tightCycle` when `k ≤ m`, collapsing to `complete k (Fin k)` at `m = k` (`1 ≤ k`) and to `empty k (Fin m)` when `m < k`, together with tight-path embeddings `tightPath_embeds_tightCycle` and `tightPath_embeds_tightCycleTotal`.
2. **Tight-cycle vertex sets, two-colour covers, and multi-cycle covers** (`namespace TauCeti.UniformHypergraph`): `IsTightCycleSet`, `HasDisjointMonoTightCycleCover`, and `HasDisjointMonoTightCycleFamily`, with `_def` / `@[simp, grind =] _iff` characterizations, monotonicity, colour-swap symmetry, `mapEquiv` / `Iso` invariance, real-threshold equivalence, and embedding of two-cycle covers into `t`-cycle families (`2 ≤ t`).
3. **Subhypergraph two-colour Ramsey arrows and Ramsey numbers** (`namespace TauCeti.UniformHypergraph`): `IsEdgeRamsey₂`, `IsEdgeRamseyDiag`, `edgeRamseyNumber₂`, and `ramseyNumber`, with finiteness via `Finset.exists_isHypergraphRamsey₂`, threshold characterizations, host and pattern embedding monotonicity, and colour symmetry.
4. **Approximate Lehel cover property and open conjectures** (`namespace Combinatorics`): `HasApproxLehelCover`, the Haxell–Łuczak–Peng–Rödl–Ruciński–Skokan tight-cycle Ramsey conjecture (`TightCycleRamseyConjectureAt`, `TightCycleRamseyConjecture`), Pfenninger's constant-defect hypergraph Lehel conjecture (`HypergraphLehelDefectConjectureAt`, `HypergraphLehelDefectConjecture`), conditional implications, unconditional `k = 1` and constant-colouring base cases, and `[Nontrivial]` separation witnesses.

**Main declarations**

- `Combinatorics.tightCycleTotal`, `Combinatorics.tightPath_embeds_tightCycle`, `Combinatorics.tightPath_embeds_tightCycleTotal`
- `TauCeti.UniformHypergraph.IsTightCycleSet`, `TauCeti.UniformHypergraph.HasDisjointMonoTightCycleCover`, `TauCeti.UniformHypergraph.HasDisjointMonoTightCycleFamily`
- `TauCeti.UniformHypergraph.IsEdgeRamsey₂`, `TauCeti.UniformHypergraph.IsEdgeRamseyDiag`, `TauCeti.UniformHypergraph.edgeRamseyNumber₂`, `TauCeti.UniformHypergraph.ramseyNumber`
- `Combinatorics.HasApproxLehelCover`, `Combinatorics.TightCycleRamseyConjectureAt`, `Combinatorics.TightCycleRamseyConjecture`, `Combinatorics.HypergraphLehelDefectConjectureAt`, `Combinatorics.HypergraphLehelDefectConjecture`
- `Combinatorics.hasDisjointMonoTightCycleCover_const`, `Combinatorics.hasDisjointMonoTightCycleCover_one`, `Combinatorics.hypergraphLehelDefectConjectureAt_one`, `Combinatorics.hasApproxLehelCover_one`, `Combinatorics.exists_nontrivial_tightCycleCover_witnesses`

**Literature-linked results**

- *conjecture, exact match* — Fixed-uniformity instance of the tight-cycle hypergraph Ramsey conjecture. (1 declaration; Balogh, Barát, Gerbner et al. 2014; Bessy & Thomassé 2009)
- *conjecture, exact match* — Open tight-cycle hypergraph Ramsey conjecture. (1 declaration; Balogh, Barát, Gerbner et al. 2014; Bessy & Thomassé 2009)
- *conjecture, exact match* — Fixed-uniformity instance of the hypergraph Lehel defect conjecture for two-colored tight-cycle covers. (1 declaration; Balogh, Barát, Gerbner et al. 2014; Bessy & Thomassé 2009)
- *conjecture, exact match* — Open hypergraph Lehel defect conjecture for monochromatic tight-cycle partitions. (1 declaration; Balogh, Barát, Gerbner et al. 2014; Bessy & Thomassé 2009)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Balogh, Barát, Gerbner et al. 2014](https://doi.org/10.1007/s00493-014-2935-4), *Partitioning 2-edge-colored graphs by monochromatic paths and cycles*; [Bessy & Thomassé 2009](https://doi.org/10.1016/j.jctb.2009.07.001), *Partitioning a graph into a cycle and an anticycle, a proof of Lehel's conjecture*


### Graham--Rothschild Theorem for Parameter Words

`PaperLib.Combinatorics.Ramsey.TrailingParamWord` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/TrailingParamWord.lean) · 53 public theorems · 32 definitions · 1,354 lines

This module defines rigid (last-occurrence) $m$-parameter words over an alphabet `α` and proves the **Graham--Rothschild theorem** (`Combinatorics.TrailingParamWord.exists_mono_in_high_dimension`) under standard Lean axioms:

1. **Rigid parameter words (`Combinatorics.TrailingParamWord`)**: An element `w : TrailingParamWord α m n` is a word `w.idxFun : Fin n → α ⊕ Fin m` in which every parameter `e : Fin m` occurs at least once (`proper`) and every occurrence of `e₁` strictly precedes some occurrence of `e₂` whenever `e₁ < e₂` (`rigid`) — equivalently, the last occurrence `w.lastOcc` is strictly monotone. We develop evaluation (`TrailingParamWord.toFun`, `CoeFun`), composition (`TrailingParamWord.comp`), monochromaticity (`TrailingParamWord.IsMono`), bridges to `Combinatorics.Subspace` and `Combinatorics.Line`, the `0`-parameter function equivalence (`TrailingParamWord.equivFun`), and alphabet maps (`TrailingParamWord.mapAlphabet`, `TrailingParamWord.mapAlphabetEquiv`).
2. **Reduction to the singleton alphabet `Unit`**: Using `Line.exists_mono_in_high_dimension` iteratively across `K` coordinate blocks (`LineSeq`), any Ramsey bound for `TrailingParamWord Unit m K` transfers to `TrailingParamWord α m N` for every nonempty finite alphabet `α`.
3. **Induction on the parameter dimension `m`**: For `α = Unit`, the base `m = 0` is immediate by subsingleton collapse, and the step `m → m + 1` combines a color-sum focusing induction with the dimension-`m` theorem over `Option Unit`. Separate handling of `Empty` and universe transport yields `Combinatorics.TrailingParamWord.exists_mono_in_high_dimension` for every finite alphabet `α`, every `m, M : ℕ`, and every finite color palette `κ`, together with the threshold-monotonicity version `Combinatorics.TrailingParamWord.exists_mono_in_high_dimension_ge`.
4. **Sharpness and concrete witnesses**: `Combinatorics.TrailingParamWord.exists_rigid_and_not_rigid_witness` exhibits a non-first-occurrence rigid parameter word alongside a combinatorial subspace that fails the last-occurrence rigidity condition.

**Main declarations**

- `Combinatorics.TrailingParamWord`: rigid last-occurrence `m`-parameter words of length `n` over `α`.
- `Combinatorics.TrailingParamWord.lastOcc`, `Combinatorics.TrailingParamWord.lastOcc_strictMono`, `Combinatorics.TrailingParamWord.rigid_iff_forall_le_lastOcc`: last-occurrence coordinates and rigidity characterization.
- `Combinatorics.TrailingParamWord.toFun`, `Combinatorics.TrailingParamWord.comp`, `Combinatorics.TrailingParamWord.id`, `Combinatorics.TrailingParamWord.IsMono`: evaluation, composition, identity, and monochromaticity.
- `Combinatorics.TrailingParamWord.toSubspace`, `Combinatorics.TrailingParamWord.toLine`, `Combinatorics.TrailingParamWord.ofLine`, `Combinatorics.TrailingParamWord.lineEquiv`, `Combinatorics.TrailingParamWord.equivFun`, `Combinatorics.TrailingParamWord.mapAlphabet`, `Combinatorics.TrailingParamWord.mapAlphabetEquiv`: structural bridges and functoriality.
- `Combinatorics.TrailingParamWord.exists_mono_in_high_dimension`, `Combinatorics.TrailingParamWord.exists_mono_in_high_dimension_ge`: the Graham--Rothschild Ramsey theorem.
- `Combinatorics.TrailingParamWord.exists_rigid_and_not_rigid_witness`: positive and negative rigidity witnesses.
- Formalizes the Graham--Rothschild theorem for rigid last-occurrence parameter words (Graham--Rothschild 1971, *Trans. Amer. Math. Soc.* 159, 257--292) for (`\label{sec:combinatorics-ramsey-trailing-param-word}`, `\label{def:tpw-param-word}`, `\label{def:tpw-eval-comp-mono}`, `\label{prop:tpw-bridges-functoriality}`, `\label{thm:tpw-exists-mono}`, `\label{prop:tpw-rigidity-witnesses}`).

**Sources**: [Todorcevic 2010](https://doi.org/10.1515/9781400835409), *Introduction to Ramsey Spaces*; [Landman & Robertson 2003](https://doi.org/10.1090/stml/024), *Ramsey Theory on the Integers*; [Graham & Rothschild 1971](https://doi.org/10.2307/1996010), *Ramsey's Theorem for n-Parameter Sets*; [Hales & Jewett 1963](https://doi.org/10.1090/s0002-9947-1963-0143712-1), *Regularity and positional games*


### Exact Small-Arity Formulas and Tower Sharpness for Transitive Ramsey Numbers

`PaperLib.Combinatorics.Ramsey.TransitiveBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/TransitiveBounds.lean) · 10 public theorems · 1 definitions · 1,117 lines

This module establishes the exact small-arity formulas for two-color transitive hypergraph Ramsey numbers `Finset.transitiveRamsey₂` at arities `r = 2` and `r = 3` (Fox, Pach, Sudakov, and Suk), together with boundary and tower-height sharpness witnesses built on `Finset.tower` from `PaperLib.Combinatorics.Ramsey.ShiftGraph`:

1. **Target lower bounds**: unconditional lower bounds `s ≤ transitiveRamsey₂ r s t` (`r ≤ t`), `t ≤ transitiveRamsey₂ r s t` (`r ≤ s`), and `n ≤ transitiveRamsey₂ r n n`.
2. **Exact arity-`2` Erdős–Szekeres formula**: `Finset.transitiveRamsey₂_two` proves `transitiveRamsey₂ 2 s t = (s - 1) * (t - 1) + 1` for `1 ≤ s` and `1 ≤ t`, combining a longest-monochromatic-chain pigeonhole upper bound with the `erdosSzekeresExtremalSeq` lower bound.
3. **Exact arity-`3` cups-and-caps formula**: `Finset.transitiveRamsey₂_three` proves `transitiveRamsey₂ 3 s t = Nat.choose (s + t - 4) (s - 2) + 1` for `2 ≤ s` and `2 ≤ t`, yielding `Finset.transitiveRamsey₂_three_self` (`transitiveRamsey₂ 3 n n ≤ 4 ^ n`).
4. **Boundary and height-`1` tower sharpness**: `Finset.not_transitiveRamsey₂_two_zero`, `Finset.not_transitiveRamsey₂_three_one`, and `Finset.not_exists_const_transitiveRamsey₂_two_le_tower_one`.

**Main declarations**

- `Finset.le_transitiveRamsey₂_left`, `Finset.le_transitiveRamsey₂_right`, `Finset.le_transitiveRamsey₂_self`: target-cardinality lower bounds.
- `Finset.transitiveRamsey₂_two`, `Finset.transitiveRamsey₂_two_self`: exact arity-`2` formula.
- `Finset.transitiveRamsey₂_three`, `Finset.transitiveRamsey₂_three_self`: exact arity-`3` formula and exponential diagonal bound `4 ^ n`.
- `Finset.not_transitiveRamsey₂_two_zero`, `Finset.not_transitiveRamsey₂_three_one`, `Finset.not_exists_const_transitiveRamsey₂_two_le_tower_one`: boundary and height-`1` tower sharpness witnesses.

**Sources**: [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Fox, Pach, Sudakov & Suk 2012](https://doi.org/10.1112/plms/pds018), *Erdős-Szekeres-type theorems for monotone paths and convex bodies*; [Eliáš & Matoušek 2013](https://doi.org/10.1016/j.aim.2013.04.020), *Higher-order Erdős–Szekeres theorems*


### Transitive Hypergraph Colorings and Ramsey Numbers

`PaperLib.Combinatorics.Ramsey.TransitiveColoring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/TransitiveColoring.lean) · 40 public theorems · 5 definitions · 924 lines

This module develops transitive hyperedge colorings on linearly ordered vertex types (introduced by Fox, Pach, Sudakov, and Suk and sharpened by Eliáš and Matoušek), together with transitive Ramsey predicates, transitive Ramsey numbers `Finset.transitiveRamsey` and `Finset.transitiveRamsey₂`, hypergraph comparison, boundary formulas, and the consecutive-tuple sufficiency criterion:

1. **Transitive colorings and Ramsey thresholds**: `Finset.IsTransitiveColoring` (in both `DecidableEq`-free order-embedding form and `[DecidableEq]` `Finset.erase` form), pullback under order embeddings and color equivalences, `Finset.IsTransitiveRamsey`, `Finset.IsTransitiveRamsey₂`, `Finset.transitiveRamsey`, and `Finset.transitiveRamsey₂`.
2. **Comparison, boundary values, and consecutive-tuple sufficiency**: unconditional bound `Finset.transitiveRamsey_le_hypergraphRamsey`, exact boundary formulas (`r = 0`, `r = 1`, `s < r ∨ t < r`, `self_left/right`), and the consecutive-tuple monochromaticity criterion `Finset.IsTransitiveColoring.isUniformMono_of_consecutive`.

**Main declarations**

- `Finset.IsTransitiveColoring`, `Finset.isTransitiveColoring_def`, `Finset.isTransitiveColoring_iff`, `Finset.isTransitiveColoring_iff_erase`: transitive `r`-uniform hyperedge colorings on linearly ordered types.
- `Finset.IsTransitiveRamsey`, `Finset.IsTransitiveRamsey₂`, `Finset.transitiveRamsey`, `Finset.transitiveRamsey₂`: multicolor and two-color transitive hypergraph Ramsey predicates and numbers.
- `Finset.transitiveRamsey_le_hypergraphRamsey`, `Finset.transitiveRamsey₂_le_hypergraphRamsey₂`, `Finset.transitiveRamsey_le_iff`, `Finset.transitiveRamsey₂_le_iff`: finiteness, comparison, and threshold equivalences.
- `Finset.IsTransitiveColoring.isUniformMono_of_consecutive`: consecutive-tuple sufficiency for monochromaticity under a transitive coloring on linear orders.

**Sources**: [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Fox, Pach, Sudakov & Suk 2012](https://doi.org/10.1112/plms/pds018), *Erdős-Szekeres-type theorems for monotone paths and convex bodies*; [Eliáš & Matoušek 2013](https://doi.org/10.1016/j.aim.2013.04.020), *Higher-order Erdős–Szekeres theorems*; [Erdős & Szekeres 2009](https://doi.org/10.1007/978-0-8176-4842-8_3), *A Combinatorial Problem in Geometry*


### Expander and Matching Tools for Bounded-Degree Tree Embeddings

`PaperLib.Combinatorics.Ramsey.TreeExpanderEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/TreeExpanderEmbedding.lean) · 4 public theorems · 2 definitions · 1,118 lines

This module establishes four foundational finite-combinatorial ingredients used to construct bounded-degree vertex-resilient universal Ramsey hosts, proved entirely under standard Lean axioms:

- `PaperLib.SimpleGraph.friedman_pippenger_tree_embedding`: Friedman–Pippenger (1987) theorem embedding every tree on at most `n` vertices of maximum degree at most `D` into any nonempty finite graph expanding all sets of size at most `2 * n` by `2 * D + 1`.
- `PaperLib.SimpleGraph.exists_expander_or_disjoint_anticomplete`: greedy non-expander decomposition into either a nonempty `(m, K)`-expander or `q` pairwise disjoint, pairwise anticomplete subsets of size at least `m`.
- `PaperLib.SimpleGraph.exists_boundedDegree_bipartite_biexpander`: elementary integer-counting existence of linear-aspect bounded-degree bipartite bi-expanders.
- `PaperLib.SimpleGraph.exists_hall_defect_matching`: Hall's defect matching theorem.

**Public declarations** (extracted from source; the module docstring lists none)

`friedman_pippenger_tree_embedding`, `exists_expander_or_disjoint_anticomplete`, `exists_boundedDegree_bipartite_biexpander`, `exists_hall_defect_matching`

**Sources**: [Berger, Kohayakawa, Maesaka et al. 2020](https://doi.org/10.1112/jlms.12408), *The size-Ramsey number of powers of bounded degree trees*; [Hall 1935](https://doi.org/10.1112/jlms/s1-10.37.26), *On Representatives of Subsets*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*


### Lorimer–Mullins Ramsey Formula for Disjoint Triangles versus Disjoint Quadruples

`PaperLib.Combinatorics.Ramsey.TriangleQuadruple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/TriangleQuadruple.lean) · 12 public theorems · 0 definitions · 955 lines

This module establishes the full Lorimer–Mullins (1977) two-color Ramsey theorem for vertex-disjoint triangles $m K_3$ versus vertex-disjoint $4$-cliques $n K_4$: $$R(m K_3, n K_4) = \max\{3n + 3m + 1,\, 4n + 2m + 1\} \quad \text{for } m \ge 1,\; n \ge 2,$$ together with its branch-folded successor specialization at $n = k + 1$ ($k \ge 1$), building on `PaperLib.Combinatorics.Ramsey.CliqueUnion` and `PaperLib.Combinatorics.Ramsey.TriangleQuadrupleSmall`.

**Main declarations**

- **Explicit lower-bound constructions (`1 ≤ m`, `1 ≤ n`)**:
- `SimpleGraph.three_mul_add_three_mul_add_one_le_edgeRamseyNumber₂_cliqueUnion`: lower bound $3n + 3m + 1 \le R(m K_3, n K_4)$ via $K_{3m - 1} \sqcup K_{3n - 1, 2}$.
- `SimpleGraph.four_mul_add_two_mul_add_one_le_edgeRamseyNumber₂_cliqueUnion`: lower bound $4n + 2m + 1 \le R(m K_3, n K_4)$ via $(K_{2m - 1} \sqcup \overline{K}_2) \vee \overline{K}_{4n - 1}$.
- `SimpleGraph.max_le_edgeRamseyNumber₂_cliqueUnion_three_four`: combined lower bound $\max(3n + 3m + 1, 4n + 2m + 1) \le R(m K_3, n K_4)$.
- **Structural lemmas and upper bounds**:
- `SimpleGraph.exists_isNClique_five_all_triangles_subset_of_not_cliqueUnion`: any $2 K_3$-free graph without a $2$-vertex triangle transversal admits a $5$-clique $K_5$ containing all triangles of $G$.
- `SimpleGraph.edgeRamseyNumber₂_cliqueUnion_three_two_four_two_le`: upper bound $R(2 K_3, 2 K_4) \le 13$.
- `SimpleGraph.exists_intersecting_triangle_compl_quadruple`: any graph containing both a triangle and a complement $4$-clique admits a pair $(T', Q')$ with $|T' \cup Q'| \le 6$.
- `SimpleGraph.edgeRamseyNumber₂_cliqueUnion_three_four_diag_le`, `SimpleGraph.edgeRamseyNumber₂_cliqueUnion_three_four_le`: diagonal upper bound $R(n K_3, n K_4) \le 6n + 1$ ($n \ge 2$) and general upper bound $R(m K_3, n K_4) \le \max(3n + 3m + 1, 4n + 2m + 1)$ ($m \ge 1, n \ge 2$).
- **Main Lorimer–Mullins theorems and `[Nontrivial]` witness**:
- `SimpleGraph.edgeRamseyNumber₂_cliqueUnion_three_cliqueUnion_four`, `SimpleGraph.edgeRamseyNumber₂_cliqueUnion_three_cliqueUnion_four_succ`, `SimpleGraph.exists_nontrivial_triangleQuadruple_witness`.

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Ramsey 1930](https://doi.org/10.1112/plms/s2-30.1.264), *On a Problem of Formal Logic*; [Graver & Yackel 1968](https://doi.org/10.1016/s0021-9800(68)80038-9), *Some graph theoretic results associated with Ramsey's theorem*


### Small Triangle vs. Disjoint-Quadruple Ramsey Bounds

`PaperLib.Combinatorics.Ramsey.TriangleQuadrupleSmall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/TriangleQuadrupleSmall.lean) · 3 public theorems · 2 definitions · 990 lines

This module proves the small-triangle Ramsey upper bounds $R(K_3, 2 K_4) \le 11$ and $R(K_3, n K_4) \le 4n + 3$ ($n \ge 2$) for `SimpleGraph.cliqueUnion`, combining degree-case analysis (`d(v) ≥ 7`, `d(v) = 6`, `d(v) = 5`, `d(v) = 4`) via the `5`-vertex complement cycle extraction of `PaperLib.Combinatorics.Ramsey.CliqueUnion` with Brooks' theorem (`PaperLib.Combinatorics.SimpleGraph.Brooks`) when every vertex has degree at most `3`.

**Main declarations**

- `SimpleGraph.edgeRamseyNumber₂_top_three_cliqueUnion_four_two_le`: upper bound $R(K_3, 2 K_4) \le 11$.
- `SimpleGraph.cliqueUnion_four_compl_or_top_three_of_card_ge`, `SimpleGraph.edgeRamseyNumber₂_top_three_cliqueUnion_four_le`: induced-subgraph extraction and the linear upper bound $R(K_3, n K_4) \le 4n + 3$ ($n \ge 2$).

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Ramsey 1930](https://doi.org/10.1112/plms/s2-30.1.264), *On a Problem of Formal Logic*; [Graver & Yackel 1968](https://doi.org/10.1016/s0021-9800(68)80038-9), *Some graph theoretic results associated with Ramsey's theorem*


### The Upper Bound $R(3, 6) \le 18$ for Triangle-Versus-Six-Clique Ramsey Numbers

`PaperLib.Combinatorics.Ramsey.TriangleSixBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/TriangleSixBound.lean) · 9 public theorems · 26 definitions · 836 lines

This module proves `SimpleGraph.cliqueRamsey 3 6 ≤ 18` and `SimpleGraph.cliqueRamsey 6 3 ≤ 18` (Kéry 1964; Graver–Yackel 1968) under standard Lean axioms via general clique-free and triangle-free Ramsey degree and common-neighbor bounds, `5`-regularity on `18` vertices, canonical `C_4` trace profiles on `Fin 12`, and neighborhood mask elimination.

**Main declarations**

- `SimpleGraph.exists_isNIndepSet_subset_of_cliqueFree`, `SimpleGraph.exists_isNIndepSet_subset_of_cliqueFree_three`, `SimpleGraph.degree_lt_of_cliqueFree_three`, `SimpleGraph.card_lt_degree_add_cliqueRamsey_of_cliqueFree`, `SimpleGraph.card_lt_degree_add_cliqueRamsey_of_cliqueFree_three`, `SimpleGraph.card_add_inter_neighborFinset_lt_of_cliqueFree`, `SimpleGraph.card_add_inter_neighborFinset_lt_of_cliqueFree_three`, `SimpleGraph.cliqueRamsey_three_six_le`, `SimpleGraph.cliqueRamsey_six_three_le`.

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Graver & Yackel 1968](https://doi.org/10.1016/s0021-9800(68)80038-9), *Some graph theoretic results associated with Ramsey's theorem*; [Erdős & Szekeres 2009](https://doi.org/10.1007/978-0-8176-4842-8_3), *A Combinatorial Problem in Geometry*


### Two-Color Graph Ramsey Bounds, Triangle Dichotomy, and Degree Pigeonhole

`PaperLib.Combinatorics.Ramsey.TwoColorBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/TwoColorBounds.lean) · 11 public theorems · 0 definitions · 220 lines

This module provides finite-graph two-color Ramsey bounds, the six-vertex triangle/antitriangle dichotomy with its 5-cycle sharpness witness, and the pigeonhole principle for vertex degrees in finite simple graphs:

1. **General two-color Ramsey bounds on finite graphs**: clique/independent-set forcing from `SimpleGraph.cliqueRamsey` and the Erdős–Szekeres binomial bound `Nat.choose (r + s - 2) (r - 1) ≤ Fintype.card V`, both in `CliqueFree` and `Finset` forms.
2. **Six-vertex triangle/antitriangle dichotomy and `C₅` sharpness**: every finite simple graph on at least `6` vertices contains either a `3`-clique or a `3`-independent set (equivalently, three distinct pairwise adjacent or pairwise nonadjacent vertices), while `cycleGraph 5` and `(cycleGraph 5)ᶜ` are both triangle-free.
3. **Degree pigeonhole principle**: every finite simple graph on at least `2` vertices has two distinct vertices of equal degree, with sharpness on `Fin 1`.

**Main declarations**

- `SimpleGraph.not_cliqueFree_or_not_compl_cliqueFree_of_cliqueRamsey_le`, `SimpleGraph.exists_isNClique_or_isNIndepSet_of_cliqueRamsey_le`: Ramsey forcing from `cliqueRamsey r s ≤ Fintype.card V`.
- `SimpleGraph.not_cliqueFree_or_not_compl_cliqueFree_of_choose_le`, `SimpleGraph.exists_isNClique_or_isNIndepSet_of_choose_le_card`: Erdős–Szekeres two-color Ramsey forcing from `Nat.choose (r + s - 2) (r - 1) ≤ Fintype.card V`.
- `SimpleGraph.exists_isNClique_three_or_isNIndepSet_three_of_six_le`, `SimpleGraph.exists_triangle_or_antitriangle_of_six_le`: six-vertex triangle/antitriangle dichotomy.
- `SimpleGraph.cycleGraph_five_isCliqueFree_three`, `SimpleGraph.compl_cycleGraph_five_cliqueFree_three`, `SimpleGraph.not_exists_triangle_or_antitriangle_cycleGraph_five`: sharpness witnesses on `cycleGraph 5`.
- `SimpleGraph.exists_distinct_eq_degree_of_two_le_card`, `SimpleGraph.not_exists_distinct_eq_degree_fin_one`: degree pigeonhole theorem and `Fin 1` sharpness witness.

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Ramsey 1930](https://doi.org/10.1112/plms/s2-30.1.264), *On a Problem of Formal Logic*; [Erdős & Szekeres 2009](https://doi.org/10.1007/978-0-8176-4842-8_3), *A Combinatorial Problem in Geometry*


### Almost-`VIP_0*` Sets, Dual Filter, and Separation Witnesses

`PaperLib.Combinatorics.Ramsey.VIP.AlmostVIP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/VIP/AlmostVIP.lean) · 42 public theorems · 2 definitions · 839 lines

This module develops almost-$\mathrm{VIP}_0^*$ sets ($\mathrm{A}\text{-}\mathrm{VIP}_0^*$) on integer lattices `Fin d → ℤ` modulo sets of upper Banach density zero (`Dynamics.upperBanachDensityZN`), extending `PaperLib.Combinatorics.Ramsey.VIP.Basic` and `PaperLib.Combinatorics.IPSet.AlmostIP`:

1. **Almost-$\mathrm{VIP}_0^*$ sets and dual filter (`PaperLib.Set.IsAlmostVIP0Star`, `PaperLib.Set.almostVIP0StarFilter`)**:
- Subsets `E : Set (Fin d → ℤ)` for which there exists `F : Set (Fin d → ℤ)` with `Dynamics.upperBanachDensityZN F = 0` such that `PaperLib.Set.IsVIP0Star (E ∪ F)`.
- Upward closure (`PaperLib.Set.IsAlmostVIP0Star.mono`), inclusion from `PaperLib.Set.IsVIP0Star` (`PaperLib.Set.IsVIP0Star.isAlmostVIP0Star`), stability under adding or deleting sets of upper Banach density `0` (`PaperLib.Set.IsAlmostVIP0Star.of_union_upperBanachDensityZN_eq_zero`, `PaperLib.Set.IsAlmostVIP0Star.diff_of_upperBanachDensityZN_eq_zero`), negation invariance (`PaperLib.Set.IsAlmostVIP0Star.neg`), and unconditional implications to `_root_.Set.IsAlmostIP0Star`, `_root_.Set.IsAlmostIPStar`, `_root_.Set.IsAddSyndeticSet` (`0 < d`), and positive upper Banach density (`PaperLib.Set.IsAlmostVIP0Star.upperBanachDensityZN_pos` for `0 < d`).
- Binary and finite intersection closure (`PaperLib.Set.IsAlmostVIP0Star.inter`, `PaperLib.Set.IsAlmostVIP0Star.biInter_finset`) via subadditivity of `Dynamics.upperBanachDensityZN` and Graham--Rothschild intersection closure of `PaperLib.Set.IsVIP0Star`.
- The proper filter `PaperLib.Set.almostVIP0StarFilter d` (`PaperLib.Set.almostVIP0StarFilter_neBot` for all `d : ℕ`) and filter comparisons with `PaperLib.Set.vip0StarFilter`, `_root_.Set.almostIP0StarFilter`, and `_root_.Set.almostIPStarFilter`.
2. **Concrete witnesses and strict separations**:
- Congruence subgroups `m • ℤ^d` (`0 < m`) punctured by any zero-Banach-density set are `PaperLib.Set.IsAlmostVIP0Star`; in particular `{0}ᶜ` and `(m • ℤ^d) \ {0}` (`2 ≤ m`, `0 < d`) are `PaperLib.Set.IsAlmostVIP0Star` yet fail `PaperLib.Set.IsVIP0Star` (and `_root_.Set.IsIPStar`).
- The positive parabola complement `PaperLib.Set.parabolaCompl` on `Fin 2 → ℤ` satisfies `Dynamics.upperBanachDensityZN PaperLib.Set.parabolaComplᶜ = 0` and therefore contains `0` and is `PaperLib.Set.IsAlmostVIP0Star` (as well as `PaperLib.Set.IsVIPkrStar 1 2`, `_root_.Set.IsIPrStar 2`, `_root_.Set.IsIPStar`, and `_root_.Set.IsNormDivIPStar`), yet fails `PaperLib.Set.IsVIP0Star`, giving strict filter separation `PaperLib.Set.almostVIP0StarFilter d < PaperLib.Set.vip0StarFilter (Fin d → ℤ)` for all `0 < d`.
- `_root_.Set.evenFirstCoordSet d hd` (`0 < d`) is `PaperLib.Set.IsVIP0Star` (hence `PaperLib.Set.IsAlmostVIP0Star`), whereas its translate `_root_.Set.oddFirstCoordSet d hd` is `_root_.Set.IsAddSyndeticSet` yet fails `PaperLib.Set.IsAlmostVIP0Star`, establishing both strict separation from syndeticity and failure of translation invariance.
- The lacunary finite-sums set `_root_.Set.lacunaryPowFourIPSet d hd` (`0 < d`) satisfies `Dynamics.upperBanachDensityZN (_root_.Set.lacunaryPowFourIPSet d hd) = 0`, so its complement is `PaperLib.Set.IsAlmostVIP0Star` (and contains `0`) while failing `_root_.Set.IsNormDivIPStar`, `_root_.Set.IsIP0Star`, `_root_.Set.IsIPStar`, and `PaperLib.Set.IsVIP0Star`.

**Main declarations**

- `PaperLib.Set.IsAlmostVIP0Star`, `PaperLib.Set.isAlmostVIP0Star_def`, `PaperLib.Set.isAlmostVIP0Star_iff`, `PaperLib.Set.IsAlmostVIP0Star.mono`, `PaperLib.Set.IsVIP0Star.isAlmostVIP0Star`, `PaperLib.Set.isAlmostVIP0Star_univ`, `PaperLib.Set.IsAlmostVIP0Star.of_union_upperBanachDensityZN_eq_zero`, `PaperLib.Set.IsAlmostVIP0Star.diff_of_upperBanachDensityZN_eq_zero`, `PaperLib.Set.IsVIP0Star.diff_of_upperBanachDensityZN_eq_zero`, `PaperLib.Set.IsAlmostVIP0Star.neg`, `PaperLib.Set.IsAlmostVIP0Star.isAlmostIP0Star`, `PaperLib.Set.IsAlmostVIP0Star.isAlmostIPStar`, `PaperLib.Set.IsAlmostVIP0Star.isAddSyndeticSet`, `PaperLib.Set.IsAlmostVIP0Star.upperBanachDensityZN_pos`, `PaperLib.Set.not_isAlmostVIP0Star_empty`, `PaperLib.Set.IsAlmostVIP0Star.inter`, `PaperLib.Set.IsAlmostVIP0Star.biInter_finset`.
- `PaperLib.Set.almostVIP0StarFilter`, `PaperLib.Set.mem_almostVIP0StarFilter_iff`, `PaperLib.Set.almostVIP0StarFilter_neBot`, `PaperLib.Set.almostVIP0StarFilter_le_vip0StarFilter`, `PaperLib.Set.almostIP0StarFilter_le_almostVIP0StarFilter`, `PaperLib.Set.almostIPStarFilter_le_almostVIP0StarFilter`, `PaperLib.Set.almostVIP0StarFilter_lt_vip0StarFilter`.
- `PaperLib.Set.upperBanachDensityZN_compl_parabolaCompl`, `PaperLib.Set.isAlmostVIP0Star_parabolaCompl`, `PaperLib.Set.isVIP0Star_evenFirstCoordSet`, `PaperLib.Set.isAddSyndeticSet_and_not_isAlmostVIP0Star_oddFirstCoordSet`, `PaperLib.Set.exists_isAlmostVIP0Star_not_vadd`, `PaperLib.Set.upperBanachDensityZN_lacunaryPowFourIPSet`, `PaperLib.Set.isAlmostVIP0Star_compl_lacunaryPowFourIPSet`, `PaperLib.Set.exists_isAlmostVIP0Star_not_isNormDivIPStar`.

**Literature-linked results**

- *theorem, close match* — Proves filter closure properties, containment of VIP0* sets inside almost-VIP0* sets, syndeticity/upper-Banach-density separations, and lacunary-power-four counterexamples. (42 declarations; Bergelson, Furstenberg & McCutcheon 1996; Bergelson, Leibman & Lesigne 2008; Bergelson & Leibman 1999)

**Sources**: [McCutcheon 1999](https://doi.org/10.1007/bfb0093959), *Elemental Methods in Ergodic Ramsey Theory*; [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Bergelson, Furstenberg & McCutcheon 1996](https://doi.org/10.1017/s0143385700010130), *IP-sets and polynomial recurrence*; [Bergelson, Leibman & Lesigne 2008](https://doi.org/10.1016/j.aim.2008.05.008), *Intersective polynomials and the polynomial Szemerédi theorem*; [Bergelson & Leibman 1999](https://doi.org/10.2307/121097), *Set-Polynomials and Polynomial Extension of the Hales-Jewett Theorem*


### `VIP`-Polynomials, `VIP_{k,r}`, `VIP_{k,r}*`, and `VIP_0*` Sets

`PaperLib.Combinatorics.Ramsey.VIP.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/VIP/Basic.lean) · 97 public theorems · 10 definitions · 1,395 lines

This module develops finite discrete set derivatives, $\mathrm{VIP}_r$-polynomials of bounded degree, the $\mathrm{VIP}_{k,r}$ and $\mathrm{VIP}_{k,r}^*$ set families, and the $\mathrm{VIP}_0^*$ family on additive commutative groups (Bergelson--Leibman 2018):

1. **Discrete derivatives and $\mathrm{VIP}_r$-polynomials (`PaperLib.Combinatorics`)**:
- `PaperLib.Combinatorics.discreteDeriv` and `PaperLib.Combinatorics.iteratedDiscreteDeriv`, together with the exact alternating inclusion-exclusion sum identity `PaperLib.Combinatorics.iteratedDiscreteDeriv_eq_sum`, permutation invariance, empty-block vanishing, and evaluation-at-$\emptyset$ reduction `PaperLib.Combinatorics.iteratedDiscreteDeriv_eq_sub_empty`.
- `PaperLib.Combinatorics.IsVIPPolynomial` on arbitrary `[DecidableEq α]` ground sets and its `Fin r` specialization `PaperLib.Combinatorics.IsVIPPoly`, equivalent empty-evaluation and alternating-sum characterizations, degree monotonicity, additive/module/homomorphism closure, pullback along pairwise disjoint set families (`PaperLib.Combinatorics.IsVIPPolynomial.comp_biUnion`), and the multivariate polynomial theorem `PaperLib.Combinatorics.isVIPPolynomial_mvPolynomial` showing that $\alpha \mapsto p(\sum_{i \in \alpha} v_i)$ has $\mathrm{VIP}$-degree at most $\mathrm{totalDegree}(p)$.
2. **`VIP_{k,r}`, `VIP_{k,r}*`, and `VIP_0*` families (`PaperLib.Set`)**:
- `PaperLib.Set.IsVIPkrSet`, `PaperLib.Set.IsVIPkrStar`, and `PaperLib.Set.IsVIP0Star`, monotonicity/antitonicity in $(k, r)$, the $k = 0$ and $r = 0$ boundary characterizations, the unconditional implications `PaperLib.Set.IsVIP0Star` $\implies \mathrm{IP}_0^*$ (`PaperLib.Set.IsVIP0Star.exists_isIPrStar`, `PaperLib.Set.IsVIP0Star.isDistinctIPrStar`) and `PaperLib.Set.IsVIP0Star` $\implies \mathrm{IP}^*$ (`PaperLib.Set.IsVIP0Star.isIPStar`, `PaperLib.Set.IsVIP0Star.isNormDivIPStar`, using `PaperLib.Combinatorics.IPSet.NormDivergent`), and the unconditional finite intersection property `PaperLib.Set.IsVIP0Star.inter` (with canonical proper filter `PaperLib.Set.vip0StarFilter`) proved via the Graham--Rothschild theorem (`Combinatorics.ParamWord.exists_mono_in_high_dimension`).
3. **Nontrivial witnesses and strict separations**:
- Every nontrivial subgroup multiple $m \cdot \mathbb{Z}^d$ ($m \ge 1$) is $\mathrm{VIP}_0^*$ (`PaperLib.Set.isVIP0Star_smul_univ`).
- Strict separation of $\mathrm{VIP}_{1,2}$ from $\mathrm{VIP}_{2,2}$ on $\mathbb{Z}$ via `{1, 4}` (`PaperLib.Set.isVIPkrSet_pair_one_four_two` and `PaperLib.Set.not_isVIPkrSet_pair_one_four_one`).
- Strict separation of $\mathrm{IP}_2^*$ / $\mathrm{VIP}_{1,2}^*$ / $\mathrm{IP}^*$ from $\mathrm{VIP}_0^*$ on $\mathbb{Z}^2$ via the parabola complement `PaperLib.Set.parabolaCompl` (`PaperLib.Set.isVIPkrStar_one_two_parabolaCompl`, `PaperLib.Set.not_isVIPkrStar_two_parabolaCompl`, `PaperLib.Set.exists_isIPrStar_and_isNormDivIPStar_not_isVIP0Star`).

**Main declarations**

- `PaperLib.Combinatorics.discreteDeriv`, `PaperLib.Combinatorics.iteratedDiscreteDeriv`, `PaperLib.Combinatorics.iteratedDiscreteDeriv_eq_sum`, `PaperLib.Combinatorics.IsVIPPolynomial`, `PaperLib.Combinatorics.IsVIPPoly`, `PaperLib.Combinatorics.isVIPPolynomial_iff_eval_empty`, `PaperLib.Combinatorics.isVIPPolynomial_iff_sum_empty`, `PaperLib.Combinatorics.isVIPPolynomial_zero_iff`, `PaperLib.Combinatorics.IsVIPPolynomial.mono`, `PaperLib.Combinatorics.IsVIPPolynomial.comp_biUnion`, `PaperLib.Combinatorics.isVIPPolynomial_mvPolynomial`, `PaperLib.Combinatorics.isVIPPoly_mvPolynomial`, `PaperLib.Combinatorics.isVIPPoly_mvPolynomial_pi`.
- `PaperLib.Set.IsVIPkrSet`, `PaperLib.Set.IsVIPkrStar`, `PaperLib.Set.IsVIP0Star`, `PaperLib.Set.IsVIPkrStar.isIPrStar`, `PaperLib.Set.IsVIP0Star.exists_isIPrStar`, `PaperLib.Set.IsVIP0Star.isDistinctIPrStar`, `PaperLib.Set.IsVIP0Star.isIPStar`, `PaperLib.Set.IsVIP0Star.isNormDivIPStar`, `PaperLib.Set.exists_vipkrSet_ramsey`, `PaperLib.Set.IsVIP0Star.inter`, `PaperLib.Set.IsVIP0Star.biInter_finset`, `PaperLib.Set.vip0StarFilter`, `PaperLib.Set.vip0StarFilter_neBot`.
- `PaperLib.Set.isVIP0Star_smul_univ`, `PaperLib.Set.parabolaCompl`, `PaperLib.Set.isVIPkrStar_one_two_parabolaCompl`, `PaperLib.Set.exists_isIPrStar_and_isNormDivIPStar_not_isVIP0Star`.

**Literature-linked results**

- *theorem, close match* — Establishes algebraic rules for discrete set derivatives, filter properties of VIP0* sets, separation witnesses between IP* and VIP0* sets, and degree-bounded VIP polynomial evaluations. (97 declarations; Bergelson, Furstenberg & McCutcheon 1996; Bergelson & Leibman 1999; Bergelson & Leibman 1996; Walters 2000)

**Sources**: [McCutcheon 1999](https://doi.org/10.1007/bfb0093959), *Elemental Methods in Ergodic Ramsey Theory*; [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Bergelson, Furstenberg & McCutcheon 1996](https://doi.org/10.1017/s0143385700010130), *IP-sets and polynomial recurrence*; [Bergelson & Leibman 1999](https://doi.org/10.2307/121097), *Set-Polynomials and Polynomial Extension of the Hales-Jewett Theorem*; [Bergelson & Leibman 1996](https://doi.org/10.1090/s0894-0347-96-00194-4), *Polynomial extensions of van der Waerden's and Szemerédi's theorems*; [Walters 2000](https://doi.org/10.1112/s0024610799008388), *Combinatorial Proofs of the Polynomial van der Waerden Theorem and the Polynomial Hales-Jewett Theorem*


### Diophantine Recurrence along `VIP_0*` Sets and Jointly Intersective Polynomials

`PaperLib.Combinatorics.Ramsey.VIP.DiophantineRecurrence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/VIP/DiophantineRecurrence.lean) · 29 public theorems · 6 definitions · 1,328 lines

This module establishes multivariate polynomial Diophantine recurrence on $\mathrm{VIP}_0^*$ subsets of $\mathbb{Z}^d$, proving the Bergelson--Leibman polynomial nearest-integer recurrence theorem and its simultaneous, jointly intersective, and multidimensional torus corollaries unconditionally in standard Lean axioms:

1. **Jointly intersective polynomial tuples (`PaperLib.Combinatorics.IsJointlyIntersective`)**:
- Definition, unfolding API (`PaperLib.Combinatorics.isJointlyIntersective_def`, `PaperLib.Combinatorics.isJointlyIntersective_iff`), closure under sub-indexed families and range inclusions (`.comp`, `.mono`), common-root sufficiency (`.of_eval_eq_zero`, `.of_eval_zero`), and preservation of $\mathbb{Q}$-linear independence under constant-term subtraction at any integer point (`PaperLib.Combinatorics.IsJointlyIntersective.linearIndependent_sub_eval`).
2. **Product and polynomial degree bounds (`PaperLib.Combinatorics.IsVIPPolynomial`)**:
- Discrete Leibniz product rule (`PaperLib.Combinatorics.IsVIPPolynomial.mul`), power and finite-product degree bounds (`PaperLib.Combinatorics.IsVIPPolynomial.pow`, `PaperLib.Combinatorics.IsVIPPolynomial.prod`), and the general multivariate polynomial composition theorem (`PaperLib.Combinatorics.IsVIPPolynomial.mvPolynomial_comp`).
3. **Bergelson--Leibman polynomial Diophantine recurrence on $\mathrm{VIP}_0^*$ (`PaperLib.Set`)**:
- `PaperLib.Set.bergelsonLeibman_vip0Star_distInt_lt`: for every real multivariate polynomial $p \in \mathbb{R}[X_0, \dots, X_{d-1}]$ with $p(0) = 0$ and every $\varepsilon > 0$, $\{n \in \mathbb{Z}^d : \|p(n)\| < \varepsilon\}$ is a $\mathrm{VIP}_0^*$-set, proved directly via `PaperLib.Combinatorics.IsVIPPolynomial.mvPolynomial_comp` and the Graham--Rothschild theorem.
- Simultaneous integer-polynomial multiplication corollaries (`PaperLib.Set.isVIP0Star_distInt_mvPolynomial_mul`, `PaperLib.Set.isVIP0Star_biInter_distInt_mvPolynomial_mul`), shifted simultaneous Diophantine approximation for arbitrary jointly intersective tuples (`PaperLib.Set.exists_vadd_isVIP0Star_biInter_distInt_mvPolynomial`, `PaperLib.Set.exists_sub_singleton_isVIP0Star_biInter_distInt_mvPolynomial`), and multidimensional torus neighborhood recurrence (`PaperLib.Set.exists_vadd_isVIP0Star_torus_nbhd_mvPolynomial`, `PaperLib.Set.exists_vadd_isVIP0Star_torus_prod_nbhd_mvPolynomial`, `PaperLib.Set.isVIP0Star_torus_nbhd_mvPolynomial_of_eval_zero`, `PaperLib.Set.exists_sub_singleton_isVIP0Star_torus_nbhd_mvPolynomial`).
4. **Base cases and hypothesis-sharpness witnesses**:
- Unconditional verification for $p = 0$ (`PaperLib.Set.isVIP0Star_distInt_zero`) and rational rotations via congruence subgroups (`PaperLib.Set.isVIP0Star_distInt_intPoly_rat_mul`).
- Sharpness counterexamples showing failure when dropping $p(0) = 0$ (`PaperLib.Set.not_isVIP0Star_distInt_const_half`), $\varepsilon > 0$ (`PaperLib.Set.not_isVIP0Star_distInt_zero_eps`), or joint intersectivity (`PaperLib.Set.not_exists_vadd_isVIP0Star_const_one`).

**Main declarations**

- `PaperLib.Combinatorics.IsJointlyIntersective`, `PaperLib.Combinatorics.isJointlyIntersective_def`, `PaperLib.Combinatorics.isJointlyIntersective_iff`, `PaperLib.Combinatorics.IsJointlyIntersective.comp`, `PaperLib.Combinatorics.IsJointlyIntersective.mono`, `PaperLib.Combinatorics.IsJointlyIntersective.of_eval_eq_zero`, `PaperLib.Combinatorics.IsJointlyIntersective.of_eval_zero`, `PaperLib.Combinatorics.IsJointlyIntersective.linearIndependent_sub_eval`.
- `PaperLib.Combinatorics.IsVIPPolynomial.mul`, `PaperLib.Combinatorics.IsVIPPolynomial.pow`, `PaperLib.Combinatorics.IsVIPPolynomial.prod`, `PaperLib.Combinatorics.IsVIPPolynomial.mvPolynomial_comp`.
- `PaperLib.Set.bergelsonLeibman_vip0Star_distInt_lt`, `PaperLib.Set.isVIP0Star_distInt_mvPolynomial_mul`, `PaperLib.Set.isVIP0Star_biInter_distInt_mvPolynomial_mul`, `PaperLib.Set.exists_vadd_isVIP0Star_biInter_distInt_mvPolynomial`, `PaperLib.Set.exists_sub_singleton_isVIP0Star_biInter_distInt_mvPolynomial`, `PaperLib.Set.exists_vadd_isVIP0Star_torus_nbhd_mvPolynomial`, `PaperLib.Set.exists_vadd_isVIP0Star_torus_prod_nbhd_mvPolynomial`, `PaperLib.Set.isVIP0Star_torus_nbhd_mvPolynomial_of_eval_zero`, `PaperLib.Set.exists_sub_singleton_isVIP0Star_torus_nbhd_mvPolynomial`.
- `PaperLib.Set.isVIP0Star_distInt_zero`, `PaperLib.Set.smul_univ_subset_distInt_intPoly_rat_mul`, `PaperLib.Set.isVIP0Star_distInt_intPoly_rat_mul`, `PaperLib.Set.not_isVIP0Star_distInt_const_half`, `PaperLib.Set.not_isVIP0Star_distInt_zero_eps`, `PaperLib.Set.not_isJointlyIntersective_const_one`, `PaperLib.Set.not_exists_vadd_isVIP0Star_const_one`.

**Literature-linked results**

- *theorem, close match* — Establishes composition and monotonicity of jointly intersective polynomial families, rational-distance recurrence into VIP0* sets, and counterexamples for non-zero constant polynomials. (29 declarations; Bergelson, Leibman & Lesigne 2008; Bergelson & Leibman 1996; Bergelson & Leibman 1999; Walters 2000)

**Sources**: [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Landman & Robertson 2003](https://doi.org/10.1090/stml/024), *Ramsey Theory on the Integers*; [Bergelson, Leibman & Lesigne 2008](https://doi.org/10.1016/j.aim.2008.05.008), *Intersective polynomials and the polynomial Szemerédi theorem*; [Bergelson & Leibman 1996](https://doi.org/10.1090/s0894-0347-96-00194-4), *Polynomial extensions of van der Waerden's and Szemerédi's theorems*; [Bergelson & Leibman 1999](https://doi.org/10.2307/121097), *Set-Polynomials and Polynomial Extension of the Hales-Jewett Theorem*; [Walters 2000](https://doi.org/10.1112/s0024610799008388), *Combinatorial Proofs of the Polynomial van der Waerden Theorem and the Polynomial Hales-Jewett Theorem*


### Infinite `VIP`-Systems, McCutcheon's Level Decomposition, and Shift-to-Set-Polynomial

`PaperLib.Combinatorics.Ramsey.VIP.LevelDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/VIP/LevelDecomposition.lean) · 25 public theorems · 3 definitions · 976 lines

This module develops infinite $\mathrm{VIP}$-systems on $\mathcal F(\mathbb{N})$ (Bergelson-- Furstenberg--McCutcheon 1996), McCutcheon's level-decomposition characterization (McCutcheon 1999, Proposition 2.5), Bergelson--Leibman's shift-to-set-polynomial representation (Bergelson--Leibman 1999, p. 66), and multivariate polynomial $\mathrm{VIP}$-systems:

1. **Infinite `VIP`-systems (`PaperLib.Combinatorics.IsVIPSystem`)**:
- Defined via `g ∅ = 0` and vanishing of the alternating inclusion-exclusion sum over all nonempty subsets of any `(D + 1)`-tuple of pairwise disjoint nonempty finite subsets of `ℕ`.
- Equivalence `PaperLib.Combinatorics.isVIPSystem_iff_isVIPPolynomial` linking `PaperLib.Combinatorics.IsVIPSystem` to `PaperLib.Combinatorics.IsVIPPolynomial`, degree monotonicity `PaperLib.Combinatorics.IsVIPSystem.mono`, degree-`0` vanishing `PaperLib.Combinatorics.IsVIPSystem.eq_zero_of_zero`, and additive/module/map closure.
2. **McCutcheon's Level Decomposition** (`PaperLib.Combinatorics.isVIPSystem_iff_exists_levelDecomposition`):
- Boolean-lattice Möbius coefficients `PaperLib.Combinatorics.vipMobius`, inversion identity `PaperLib.Combinatorics.sum_vipMobius`, and vanishing above degree `D` (`PaperLib.Combinatorics.IsVIPSystem.vipMobius_eq_zero_of_lt`) proved by strong induction on `γ.card`.
- Reverse direction `PaperLib.Combinatorics.isVIPSystem_of_levelDecomposition` via Fubini exchange and superset alternating-sum cancellation.
3. **Shift-to-Set-Polynomial** (`PaperLib.Combinatorics.IsVIPSystem.exists_disjoint_additive_setMap`):
- Construction of a finitely additive set map `η : Finset (Fin D → ℕ) → G` on disjoint subsets satisfying `η (Fintype.piFinset fun _ : Fin D ↦ α) = g α` for every nonempty `α : Finset ℕ`.
4. **Polynomial `VIP`-systems and strict separation witnesses**:
- `PaperLib.Combinatorics.IsVIPSystem.of_mvPolynomial` and `PaperLib.Combinatorics.IsVIPSystem.of_mvPolynomial_pi` for zero-constant multivariate polynomials over any commutative ring.
- Strict degree separation between degree `1` and degree `2` (`g α = (∑ k ∈ α, (k : ℤ)) ^ 2`), counterexample showing the constant-`1` indicator on nonempty sets is not a `VIP`-system of any degree, and an explicit binomial level decomposition for `(α.card : ℤ) ^ 2`.

**Main declarations**

- `PaperLib.Combinatorics.IsVIPSystem`, `PaperLib.Combinatorics.isVIPSystem_iff_isVIPPolynomial`, `PaperLib.Combinatorics.IsVIPSystem.mono`, `PaperLib.Combinatorics.IsVIPSystem.eq_zero_of_zero`.
- `PaperLib.Combinatorics.vipMobius`, `PaperLib.Combinatorics.sum_vipMobius`, `PaperLib.Combinatorics.IsVIPSystem.vipMobius_eq_zero_of_lt`, `PaperLib.Combinatorics.isVIPSystem_of_levelDecomposition`, `PaperLib.Combinatorics.isVIPSystem_iff_exists_levelDecomposition`.
- `PaperLib.Combinatorics.IsVIPSystem.exists_disjoint_additive_setMap`.
- `PaperLib.Combinatorics.IsVIPSystem.of_mvPolynomial`, `PaperLib.Combinatorics.IsVIPSystem.of_mvPolynomial_pi`.
- `PaperLib.Combinatorics.isVIPSystem_sq_sum`, `PaperLib.Combinatorics.not_isVIPSystem_one_sq_sum`, `PaperLib.Combinatorics.not_isVIPSystem_indicator_nonempty`, `PaperLib.Combinatorics.exists_levelDecomposition_card_sq`.

**Literature-linked results**

- *theorem, close match* — Proves equivalence between infinite VIP systems and finite-degree set-polynomials together with McCutcheon's level decomposition and multivariate polynomial realizations. (25 declarations; Bergelson & Leibman 1999; Bergelson, Furstenberg & McCutcheon 1996; Walters 2000)

**Sources**: [McCutcheon 1999](https://doi.org/10.1007/bfb0093959), *Elemental Methods in Ergodic Ramsey Theory*; [Nešetřil & Rödl 1990](https://doi.org/10.1007/978-3-642-72905-8), *Mathematics of Ramsey Theory*; [Bergelson & Leibman 1999](https://doi.org/10.2307/121097), *Set-Polynomials and Polynomial Extension of the Hales-Jewett Theorem*; [Bergelson, Furstenberg & McCutcheon 1996](https://doi.org/10.1017/s0143385700010130), *IP-sets and polynomial recurrence*; [Walters 2000](https://doi.org/10.1112/s0024610799008388), *Combinatorial Proofs of the Polynomial van der Waerden Theorem and the Polynomial Hales-Jewett Theorem*


### Van der Waerden Numbers, Brauer's Theorem, and the Gallai--Witt Theorem

`PaperLib.Combinatorics.Ramsey.VanDerWaerden` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/VanDerWaerden.lean) · 68 public theorems · 6 definitions · 901 lines

This module develops the finitary and infinitary Ramsey theory of arithmetic progressions and multi-dimensional homothetic configurations from the Hales--Jewett combinatorial-line theorem:

1. **Monochromatic arithmetic progressions and van der Waerden numbers**: On `Fin N`, we define positive-step monochromatic progressions (`Nat.HasMonoArithProg`), the progression-Ramsey predicate (`Nat.IsArithProgRamsey`), the `+ 1` shift bijection (`Nat.finEquivIccOne`) onto `{1, ..., N}`, and the multicolor and symmetric van der Waerden numbers (`Nat.multicolorVanDerWaerden`, `Nat.vanDerWaerden`).
2. **Finitary Hales--Jewett, finitary van der Waerden, and threshold monotonicity**: Bridging `Combinatorics.Line.exists_mono_in_high_dimension` to `Fin n → α` (`Combinatorics.Line.exists_fin_mono_line`) via coordinate-sum projections (`Combinatorics.Line.exists_sum_apply_eq_add_nsmul`), we prove finitary multicolor van der Waerden (`Nat.exists_isArithProgRamsey`), attainment, threshold equivalence, palette invariance, and length/color monotonicity.
3. **Brauer's theorem and the Gallai--Witt theorem**: By palette-size induction we prove finitary and infinitary Brauer's theorem (`Nat.exists_mono_arithProg_with_diff_iccOne`, `Nat.exists_fin_mono_arithProg_with_diff`, `Nat.exists_mono_arithProg_with_diff`), and from Hales--Jewett lines we derive both commutative-monoid (`Set.Finite`) and bounded-box (`Fin m → Fin N`) Gallai--Witt homothetic theorems.
4. **Exact small van der Waerden numbers and separation witnesses**: We evaluate degenerate regimes (`W(0, k) = 1`, `W(r, 0) = 0`, `W(r, 1) = 1`, `W(1, k) = k`), `W(2, 2) = 3`, and `W(2, 3) = 9` via `Nat.twoThreeLowerColoring` on `Fin 8` and symmetry-reduced case splits on `Fin 9`, alongside surjective separation witnesses.

**Main declarations**

- `Nat.HasMonoArithProg`, `Nat.IsArithProgRamsey`, `Nat.finEquivIccOne`, `Nat.hasMonoArithProg_comp_finEquivIccOne_iff`, `Nat.isArithProgRamsey_iff_iccOne`, `Nat.multicolorVanDerWaerden`, `Nat.vanDerWaerden`: monochromatic arithmetic progressions, `+ 1` shift equivalence onto `{1, ..., N}`, progression-Ramsey predicate, and multicolor/symmetric van der Waerden numbers.
- `Combinatorics.Line.exists_fin_mono_line`, `Combinatorics.Line.exists_sum_apply_eq_add_nsmul`, `Nat.exists_isArithProgRamsey`, `Nat.isArithProgRamsey_multicolorVanDerWaerden`, `Nat.isArithProgRamsey_vanDerWaerden`, `Nat.multicolorVanDerWaerden_le_iff`, `Nat.vanDerWaerden_le_iff`, `Nat.multicolorVanDerWaerden_comp_equiv`, `Nat.multicolorVanDerWaerden_mono`, `Nat.vanDerWaerden_mono_right`, `Nat.vanDerWaerden_mono_left`: finitary Hales--Jewett and van der Waerden theorems, threshold equivalence, and monotonicity.
- `Nat.exists_mono_arithProg_with_diff_iccOne`, `Nat.exists_fin_mono_arithProg_with_diff`, `Nat.exists_mono_arithProg_with_diff`, `Combinatorics.exists_mono_homothetic_copy`, `Combinatorics.exists_mono_homothetic_copy_of_finite`, `Combinatorics.exists_fin_mono_homothetic_copy`, `Combinatorics.exists_fin_mono_homothetic_copy_of_finite`: finitary and infinitary Brauer's theorem and commutative-monoid / bounded-box Gallai--Witt theorems.
- `Nat.vanDerWaerden_zero_left`, `Nat.vanDerWaerden_zero_right`, `Nat.vanDerWaerden_one_right`, `Nat.vanDerWaerden_one_left`, `Nat.le_vanDerWaerden`, `Nat.vanDerWaerden_two_two`, `Nat.twoThreeLowerColoring`, `Nat.vanDerWaerden_two_three`: exact small van der Waerden numbers and extremal lower-bound colorings.

**Sources**: [Landman & Robertson 2003](https://doi.org/10.1090/stml/024), *Ramsey Theory on the Integers*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Hales & Jewett 1963](https://doi.org/10.1090/s0002-9947-1963-0143712-1), *Regularity and positional games*; [Shelah 1988](https://doi.org/10.1090/s0894-0347-1988-0929498-x), *Primitive Recursive Bounds for Van Der Waerden Numbers*


### Vector-Space Ramsey Numbers and Projective Chromatic Numbers

`PaperLib.Combinatorics.Ramsey.VectorSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/VectorSpace.lean) · 61 public theorems · 9 definitions · 1,093 lines

Flags: 1 formalization caveat

This module develops vector-space and projective-subspace Ramsey theory over fields, together with the dual theory of projective subspace-avoiding colorings and projective chromatic numbers:

1. **Monochromatic subspaces and projective subspace Ramsey predicates**: `Projectivization.IsMonoSubspace` and `Projectivization.IsSubspaceRamsey`, along with functoriality along injective linear maps (`Projectivization.IsSubspaceRamsey.of_linearMap_injective`), monotonicity in target dimension (`Projectivization.IsSubspaceRamsey.mono_finrank`), and color-palette invariance (`Equiv.isSubspaceRamsey_iff`).
2. **Vector-space Ramsey numbers and projective colorability**: `Combinatorics.IsVectorSpaceRamsey`, `Combinatorics.vectorSpaceRamsey`, `Combinatorics.IsProperProjectiveColoring`, `Combinatorics.IsProjectiveColorable`, and `Combinatorics.projectiveChromatic`, together with dimension and color monotonicity and the exact negation duality between projective colorability and Ramsey arrowing.
3. **Echelon-skeleton bridge and finiteness over finite fields**: The projective echelon-skeleton lemma (`Combinatorics.exists_unit_smul_mem_echelonSkeleton_of_mem_span`) showing every nonzero vector in the span of a linearly independent tuple is a unit scalar multiple of an element of its echelon skeleton, yielding finiteness (`Combinatorics.exists_isVectorSpaceRamsey`, `Combinatorics.exists_isVectorSpaceRamsey_fin`) and the exact threshold characterization `Combinatorics.vectorSpaceRamsey_le_iff` over every finite field `F`.
4. **Chromatic–Ramsey duality and exact boundary evaluations**: Existence of proper colorings (`Combinatorics.exists_isProjectiveColorable`) for `2 ≤ t`, chromatic threshold equivalence (`Combinatorics.projectiveChromatic_le_iff`), the duality `Combinatorics.lt_projectiveChromatic_iff_vectorSpaceRamsey_le`, exact boundary formulas at `k = 0`, `t = 0`, `t = 1`, `k = 1`, and concrete separation witnesses over `ZMod 2` and `ZMod 3`.

**Main declarations**

- `Projectivization.IsMonoSubspace`, `Projectivization.IsSubspaceRamsey`, `Projectivization.IsSubspaceRamsey.of_linearMap_injective`, `Projectivization.IsSubspaceRamsey.mono_finrank`, `Equiv.isSubspaceRamsey_iff`: coordinate-free monochromatic subspaces, projective Ramsey predicates, and functoriality.
- `Combinatorics.IsVectorSpaceRamsey`, `Combinatorics.vectorSpaceRamsey`, `Combinatorics.IsVectorSpaceRamsey.mono`, `Combinatorics.IsVectorSpaceRamsey.mono_colors`: vector-space Ramsey predicates, numbers, and monotonicity.
- `Combinatorics.IsProperProjectiveColoring`, `Combinatorics.IsProjectiveColorable`, `Combinatorics.projectiveChromatic`: projective subspace-avoiding colorings and chromatic numbers.
- `Combinatorics.exists_unit_smul_mem_echelonSkeleton_of_mem_span`, `Combinatorics.exists_isVectorSpaceRamsey`, `Combinatorics.vectorSpaceRamsey_le_iff`: echelon-skeleton projective bridge, finiteness over finite fields, and threshold equivalence.
- `Combinatorics.exists_isProjectiveColorable`, `Combinatorics.projectiveChromatic_le_iff`, `Combinatorics.lt_projectiveChromatic_iff_vectorSpaceRamsey_le`: projective colorability and chromatic–Ramsey duality for `2 ≤ t`.
- `Combinatorics.vectorSpaceRamsey_zero_right`, `Combinatorics.vectorSpaceRamsey_zero_left`, `Combinatorics.vectorSpaceRamsey_one_left`, `Combinatorics.vectorSpaceRamsey_one_right`, `Combinatorics.t_le_vectorSpaceRamsey`: exact boundary evaluations and lower bounds.
- `Combinatorics.projectiveChromatic_zmod2_fin_two`, `Combinatorics.two_lt_vectorSpaceRamsey_zmod2`, `Combinatorics.vectorSpaceRamsey_zmod2_two_two`, `Combinatorics.projectiveChromatic_zmod2_fin_three`, `Combinatorics.projectiveChromatic_zmod3_fin_three`, `Combinatorics.three_lt_vectorSpaceRamsey_zmod3`: concrete `ZMod 2` and `ZMod 3` evaluations and separation witnesses.

**Sources**: [Todorcevic 2010](https://doi.org/10.1515/9781400835409), *Introduction to Ramsey Spaces*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Graham, Leeb & Rothschild 1972](https://doi.org/10.1016/0001-8708(72)90005-9), *Ramsey's theorem for a class of categories*; [Graham & Rothschild 1971](https://doi.org/10.2307/1996010), *Ramsey's Theorem for n-Parameter Sets*


### The $q$-Color $k$-Uniform Vertex Online Ramsey Game

`PaperLib.Combinatorics.Ramsey.VertexOnline` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/VertexOnline.lean) · 60 public theorems · 16 definitions · 1,018 lines

Flags: 1 formalization caveat

Foundational theory of the $q$-color $k$-uniform vertex online Ramsey game on `Finset.range r`:

1. **Round trees and strategies**: `Finset.VertexOnlineRound`, `Finset.VertexOnlineStrategy`, and `Finset.IsLegalVertexOnlineStrategy`.
2. **Adaptive Painters and execution**: `Finset.OnlinePainter`, `Finset.OnlinePainter.ofColoring`, `Finset.HasMonoClique`, `Finset.VertexOnlineOutcome`, `Finset.playVertexOnlineRound`, and `Finset.playVertexOnlineGame`, with structural invariants and static-coloring correspondence.
3. **Winning budgets and online Ramsey numbers**: `Finset.BuilderWinsWithin`, `Finset.vertexOnlineRamsey`, and `Finset.vertexOnlineRamsey₂`, with monotonicity, color-equivalence transport, and symmetry.

**Main declarations**

- `Finset.VertexOnlineRound`, `Finset.VertexOnlineStrategy`, `Finset.IsLegalVertexOnlineStrategy`: round decision trees, Builder strategies, and round-nonpass legality.
- `Finset.OnlinePainter`, `Finset.OnlinePainter.ofColoring`, `Finset.HasMonoClique`, `Finset.VertexOnlineOutcome`, `Finset.playVertexOnlineRound`, `Finset.playVertexOnlineGame`: Painters, monochromatic clique detection, and game execution.
- `Finset.BuilderWinsWithin`, `Finset.vertexOnlineRamsey`, `Finset.vertexOnlineRamsey₂`, `Finset.hypergraphRamsey_le_of_builderWinsWithin`, `Finset.hypergraphRamsey₂_le_of_builderWinsWithin`, `Finset.vertexOnlineRamsey_le_of_builderWinsWithin`, `Finset.vertexOnlineRamsey₂_le_of_builderWinsWithin`: bounded-resource winning predicate, vertex online Ramsey numbers, and offline/online upper-bound bridges.

**Sources**: [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Conlon 2009](https://doi.org/10.1137/090749220), *On-line Ramsey Numbers*


### Quantitative Bounds for the Vertex Online Ramsey Game

`PaperLib.Combinatorics.Ramsey.VertexOnlineBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/VertexOnlineBounds.lean) · 27 public theorems · 9 definitions · 1,129 lines

Flags: states conjecture(s)

Quantitative upper and lower bounds, strategy constructions, and asymptotic open problems for the multicolor `k`-uniform vertex online Ramsey numbers `Finset.vertexOnlineRamsey` and `Finset.vertexOnlineRamsey₂`, proved under standard Lean axioms:

1. **Complete-clique strategy, attainment, monotonicity, and binomial bounds**: `Finset.completeVertexOnlineStrategy` queries every `(k - 1)`-subset of `Finset.range r` in each round `r ≥ k - 1`, proving `Finset.builderWinsWithin_hypergraphRamsey`, attainment `Finset.exists_builderWinsWithin_vertexOnlineRamsey`, the offline binomial upper bounds `Finset.vertexOnlineRamsey_le_choose_hypergraphRamsey` and `Finset.vertexOnlineRamsey₂_le_choose_hypergraphRamsey₂`, target monotonicity `Finset.vertexOnlineRamsey_mono` and `Finset.vertexOnlineRamsey₂_mono`, and the constant-Painter lower bounds `Finset.choose_le_vertexOnlineRamsey`, `Finset.max_choose_le_vertexOnlineRamsey₂`, and `Finset.le_vertexOnlineRamsey_of_lt`.
2. **Conlon–Fox–Sudakov 2-uniform prefix-tree upper bound**: `Finset.cfsGraphStrategy` implements the binary-word prefix-tree Builder strategy of Conlon, Fox, and Sudakov (*J. Amer. Math. Soc.* **23** (2010), 247–266), establishing `Finset.builderWinsWithin_cfsGraphStrategy`, `Finset.exists_builderWinsWithin_cfs`, and `Finset.vertexOnlineRamsey₂_two_le_cfs` (bound `(s + t - 4) * (s + t - 2).choose (s - 1)` for `2 ≤ s`, `2 ≤ t`, `5 ≤ s + t`), together with the exact boundary value `Finset.vertexOnlineRamsey₂_two_two_two` (`1`) witnessing sharpness of `5 ≤ s + t`.
3. **Sub-binomial vertex online Ramsey conjecture**: `Finset.VertexOnlineSubbinomialConjecture` formalizes the open problem asking whether the diagonal `k`-uniform vertex online Ramsey number is `o((hypergraphRamsey₂ k t t).choose k)` as `t → ∞` for every `k ≥ 2`, alongside `Finset.not_isLittleO_vertexOnlineRamsey₂_one` showing that the hypothesis `2 ≤ k` cannot be weakened to `1 ≤ k`.

**Main declarations**

- `Finset.completeVertexOnlineStrategy`, `Finset.isLegalVertexOnlineStrategy_completeVertexOnlineStrategy`, `Finset.builderWinsWithin_hypergraphRamsey`, `Finset.exists_builderWinsWithin_vertexOnlineRamsey`, `Finset.exists_builderWinsWithin_vertexOnlineRamsey₂`: complete-clique Builder strategy and extremal budget attainment.
- `Finset.vertexOnlineRamsey_le_choose_hypergraphRamsey`, `Finset.vertexOnlineRamsey₂_le_choose_hypergraphRamsey₂`, `Finset.vertexOnlineRamsey_mono`, `Finset.vertexOnlineRamsey₂_mono`, `Finset.choose_le_vertexOnlineRamsey`, `Finset.max_choose_le_vertexOnlineRamsey₂`, `Finset.le_vertexOnlineRamsey_of_lt`, `Finset.le_vertexOnlineRamsey₂_of_lt`, `Finset.sub_one_le_vertexOnlineRamsey_two`, `Finset.vertexOnlineRamsey₂_self`: binomial upper and lower bounds, target monotonicity, and diagonal base evaluation.
- `Finset.cfsGraphStrategy`, `Finset.isLegalVertexOnlineStrategy_cfsGraphStrategy`, `Finset.builderWinsWithin_cfsGraphStrategy`, `Finset.exists_builderWinsWithin_cfs`, `Finset.vertexOnlineRamsey₂_two_le_cfs`, `Finset.vertexOnlineRamsey₂_two_le_of_gt`, `Finset.vertexOnlineRamsey₂_two_two_two`: Conlon–Fox–Sudakov binary-word strategy and quantitative graph vertex online Ramsey bound.
- `Finset.VertexOnlineSubbinomialConjecture`, `Finset.vertexOnlineSubbinomialConjecture_def`, `Finset.vertexOnlineSubbinomialConjecture_iff`, `Finset.isLittleO_vertexOnlineRamsey₂_of_vertexOnlineSubbinomialConjecture`, `Finset.not_isLittleO_vertexOnlineRamsey₂_one`: canonical open conjecture and `k = 1` sharpness.

**Literature-linked results**

- *conjecture, exact match* — Open sub-binomial asymptotic conjecture for the k-uniform vertex online Ramsey game. (1 declaration; Conlon 2009)

**Sources**: [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Conlon 2009](https://doi.org/10.1137/090749220), *On-line Ramsey Numbers*


### Walk Flashes, Rainbow Walks, Robust Vertices, and Flash Potentials

`PaperLib.Combinatorics.Ramsey.WalkRamsey.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/WalkRamsey/Basic.lean) · 185 public theorems · 29 definitions · 1,484 lines

Flags: 2 formalization caveats

Foundational walk Ramsey infrastructure for `Digraph V` with arrow-family colorings `c : TauCeti.Assignment D.AdjHom κ` and directed walks `TauCeti.ArrowWalk D.AdjHom s t`.

**Main declarations**

- Bridges: `PaperLib.Digraph.Assignment.ofAdjFun`, `PaperLib.Digraph.Assignment.ofRelFun`, `PaperLib.Digraph.Assignment.induce`, `PaperLib.Digraph.Iso.pullbackAssignment`, `PaperLib.Digraph.walkMapInduce`, `PaperLib.Digraph.walkMapIso`, `PaperLib.Digraph.walkColors`, `PaperLib.Digraph.exists_prefix_arrowWalk`, `PaperLib.Digraph.exists_suffix_arrowWalk`
- Walk predicates & existence: `PaperLib.Digraph.IsWalkColorFlash`, `PaperLib.Digraph.IsWalkFlash`, `PaperLib.Digraph.IsWalkRainbow`, `PaperLib.Digraph.HasColorFlash`, `PaperLib.Digraph.HasFlash`, `PaperLib.Digraph.HasRainbowAt`, `PaperLib.Digraph.HasRainbowEndingAt`, `PaperLib.Digraph.HasRainbow`, `PaperLib.Digraph.HasRainbowAvoidingAt`, `PaperLib.Digraph.HasRainbowAvoidingEndingAt`, `PaperLib.Digraph.HasPathFlash`, `PaperLib.Digraph.HasPathRainbow`
- Color sets, robustness & compression: `PaperLib.Digraph.inColorSet`, `PaperLib.Digraph.outColorSet`, `PaperLib.Digraph.incidentColorSet`, `PaperLib.Digraph.flashColorSet`, `PaperLib.Digraph.outColorSet_finite_and_ncard_le_of_hasRainbowEndingAt`, `PaperLib.Digraph.inColorSet_finite_and_ncard_le_of_hasRainbowAt`, `PaperLib.Digraph.IsInRobust`, `PaperLib.Digraph.IsOutRobust`, `PaperLib.Digraph.IsStronglyRobust`, `PaperLib.Digraph.exists_nat_assignment_iff`
- Potentials: `PaperLib.Digraph.longestColorFlashLen`, `PaperLib.Digraph.flashPotential`, `PaperLib.Digraph.flashPotential_lt_of_adj`, `PaperLib.Digraph.flashPotential_mem_endpoints_iff`

**Literature-linked results**

- *theorem, close match* — Establishes flash-potential monotonicity along arcs avoiding rainbows, robust-vertex bounds, pigeonhole rainbow/flash existence lemmas, and concrete 2- and 3-vertex digraph witnesses. (185 declarations; Sands, Sauer & Woodrow 1982; Gyárfás & Lehel 1973; Shen 1988; Galeana-Sánchez 1996)

**Sources**: [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [Li & Lin 2022](https://doi.org/10.1007/978-3-031-12762-5), *Elementary Methods of Graph Ramsey Theory*; [Sands, Sauer & Woodrow 1982](https://doi.org/10.1016/0095-8956(82)90047-8), *On monochromatic paths in edge-coloured digraphs*; [Gyárfás & Lehel 1973](https://doi.org/10.1007/bf02018597), *A Ramsey-type problem in directed and bipartite graphs*; [Shen 1988](https://doi.org/10.1016/0095-8956(88)90059-7), *On monochromatic paths in m-coloured tournaments*; [Galeana-Sánchez 1996](https://doi.org/10.1016/0012-365x(95)00036-v), *On monochromatic paths and monochromatic cycles in edge coloured tournaments*


### Walk-Ramsey Numbers for Transitive and General Tournaments

`PaperLib.Combinatorics.Ramsey.WalkRamsey.Numbers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/WalkRamsey/Numbers.lean) · 61 public theorems · 10 definitions · 1,358 lines

Flags: 2 formalization caveats · states conjecture(s)

This module develops the extremal theory of walk-Ramsey numbers for edge-colored tournaments, building on `PaperLib.Combinatorics.Ramsey.WalkRamsey.Basic` and `PaperLib.Combinatorics.Ramsey.CanonicalRamsey.ErdosRado`:

1. **Transitive walk–path equivalence**: in any loopless transitive digraph, every directed walk is automatically a simple path (`PaperLib.Digraph.arrowWalk_isPath_of_isTrans`), equating walk and path flashes and rainbows (`PaperLib.Digraph.hasFlash_iff_hasPathFlash_of_isTrans`, `PaperLib.Digraph.hasRainbow_iff_hasPathRainbow_of_isTrans`).
2. **Walk-Ramsey predicates, uniform counting, finiteness, and canonical Ramsey bridge**: `PaperLib.Digraph.IsTransitiveWalkRamsey` and `PaperLib.Digraph.IsTournamentWalkRamsey`, their universe-polymorphic finite-type characterizations (`PaperLib.Digraph.isTransitiveWalkRamsey_iff_forall_type`, `PaperLib.Digraph.isTournamentWalkRamsey_iff_forall_type`), the elementary flash-potential counting bound `PaperLib.Digraph.card_le_pow_two_mul_of_not_hasFlash`, finiteness (`PaperLib.Digraph.exists_isTournamentWalkRamsey`, `PaperLib.Digraph.exists_isTransitiveWalkRamsey`), and the Erdős–Rado canonical Ramsey bridge (`PaperLib.Digraph.isTransitiveWalkRamsey_of_erdosRadoGraph_le`).
3. **Canonical walk-Ramsey numbers `f(l, k)` and `t(l, k)`**: `PaperLib.Digraph.transitiveWalkRamseyNumber` and `PaperLib.Digraph.tournamentWalkRamseyNumber`, their threshold equivalences, monotonicity, tournament transitivity forcing without `2`-rainbows (`PaperLib.Digraph.isTrans_of_not_hasFlash_not_hasRainbow_two`), and exact values for `l ≤ 1` and `k ≤ 2`.
4. **Lefmann–Rödl–Thomas lower bound and exact `f(2, k)` evaluation**: lexicographic cube coloring giving `l ^ (k - 1) ≤ f(l, k) ≤ t(l, k)` (`PaperLib.Digraph.pow_le_transitiveWalkRamseyNumber`, `PaperLib.Digraph.pow_le_tournamentWalkRamseyNumber`), minimum-vertex rainbow forcing for `l = 2` (`PaperLib.Digraph.hasRainbowAt_min_of_not_hasFlash_two`), and `f(2, k) = 2 ^ (k - 1)` (`PaperLib.Digraph.transitiveWalkRamseyNumber_two_left`).
5. **Canonical open conjectures and `[Nontrivial]` witnesses**: `PaperLib.Digraph.LefmannRodlThomasConjecture`, `PaperLib.Digraph.TournamentWalkRamseyConjecture`, and `PaperLib.Digraph.TournamentPathRamseyConjecture`, with universe-polymorphic equivalences, conditional implications under standard Lean axioms, and concrete separation witnesses.

**Main declarations**

- Transitive walk–path equivalence: `PaperLib.Digraph.adj_of_arrowWalk_length_pos`, `PaperLib.Digraph.arrowWalk_isPath_of_isTrans`, `PaperLib.Digraph.hasFlash_iff_hasPathFlash_of_isTrans`, `PaperLib.Digraph.hasRainbow_iff_hasPathRainbow_of_isTrans`, `PaperLib.Digraph.hasFlash_ofLinearOrder_iff_hasPathFlash`, `PaperLib.Digraph.hasRainbow_ofLinearOrder_iff_hasPathRainbow`
- Walk-Ramsey predicates, counting & finiteness: `PaperLib.Digraph.IsTransitiveWalkRamsey`, `PaperLib.Digraph.IsTournamentWalkRamsey`, `PaperLib.Digraph.isTransitiveWalkRamsey_iff_forall_type`, `PaperLib.Digraph.isTournamentWalkRamsey_iff_forall_type`, `PaperLib.Digraph.card_le_pow_two_mul_of_not_hasFlash`, `PaperLib.Digraph.exists_isTournamentWalkRamsey`, `PaperLib.Digraph.exists_isTransitiveWalkRamsey`, `PaperLib.Digraph.isTransitiveWalkRamsey_of_erdosRadoGraph_le`
- Walk-Ramsey numbers & exact base values: `PaperLib.Digraph.transitiveWalkRamseyNumber`, `PaperLib.Digraph.tournamentWalkRamseyNumber`, `PaperLib.Digraph.transitiveWalkRamseyNumber_lt_iff`, `PaperLib.Digraph.tournamentWalkRamseyNumber_lt_iff`, `PaperLib.Digraph.transitiveWalkRamseyNumber_lt_erdosRadoGraph`, `PaperLib.Digraph.card_le_transitiveWalkRamseyNumber_of_not_hasFlash_not_hasRainbow`, `PaperLib.Digraph.card_le_tournamentWalkRamseyNumber_of_not_hasFlash_not_hasRainbow`, `PaperLib.Digraph.isTrans_of_not_hasFlash_not_hasRainbow_two`, `PaperLib.Digraph.transitiveWalkRamseyNumber_two_right`, `PaperLib.Digraph.tournamentWalkRamseyNumber_two_right`
- Lefmann–Rödl–Thomas lower bound & `f(2, k)`: `PaperLib.Digraph.pow_le_transitiveWalkRamseyNumber`, `PaperLib.Digraph.pow_le_tournamentWalkRamseyNumber`, `PaperLib.Digraph.hasRainbowAt_min_of_not_hasFlash_two`, `PaperLib.Digraph.transitiveWalkRamseyNumber_two_left`
- Open conjectures & witnesses: `PaperLib.Digraph.LefmannRodlThomasConjecture`, `PaperLib.Digraph.TournamentWalkRamseyConjecture`, `PaperLib.Digraph.TournamentPathRamseyConjecture`, `PaperLib.Digraph.tournamentPathRamseyConjecture_iff_forall_type`, `PaperLib.Digraph.tournamentWalkRamseyConjecture_of_tournamentPathRamseyConjecture`, `PaperLib.Digraph.lefmannRodlThomasConjecture_of_tournamentWalkRamseyConjecture`

**Literature-linked results**

- *conjecture, close match* — States the open Lefmann-Rodl-Thomas conjecture on quadratic lower/exact growth of transitive walk-Ramsey bounds in edge-colored tournaments. (1 declaration; Sands, Sauer & Woodrow 1982; Shen 1988; Chvátal 1972)
- *conjecture, close match* — Formulates the open tournament walk-Ramsey conjecture comparing general tournament walk-Ramsey numbers against transitive thresholds. (1 declaration; Sands, Sauer & Woodrow 1982; Shen 1988; Bermond 1974)
- *conjecture, close match* — Formulates the open tournament path-Ramsey conjecture for monochromatic and rainbow directed paths in colored tournaments. (1 declaration; Sands, Sauer & Woodrow 1982; Galeana-Sánchez 1996; Bermond 1974)
- *theorem, close match* — Proves equivalence between walk-flashes/rainbows and directed path-flashes/rainbows in transitive tournaments, establishes quadratic/exponential Ramsey bounds, and proves implication chains among the three walk/path Ramsey conjectures. (61 declarations; Sands, Sauer & Woodrow 1982; Shen 1988; Chvátal 1972; Bermond 1974)

**Sources**: [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [Nešetřil & Rödl 1990](https://doi.org/10.1007/978-3-642-72905-8), *Mathematics of Ramsey Theory*; [Sands, Sauer & Woodrow 1982](https://doi.org/10.1016/0095-8956(82)90047-8), *On monochromatic paths in edge-coloured digraphs*; [Shen 1988](https://doi.org/10.1016/0095-8956(88)90059-7), *On monochromatic paths in m-coloured tournaments*; [Chvátal 1972](https://doi.org/10.1016/0095-8956(72)90009-3), *Monochromatic paths in edge-colored graphs*; [Bermond 1974](https://doi.org/10.1016/0012-365x(74)90077-6), *Some Ramsey numbers for directed graphs*; [Galeana-Sánchez 1996](https://doi.org/10.1016/0012-365x(95)00036-v), *On monochromatic paths and monochromatic cycles in edge coloured tournaments*


### Weak Poset Ramsey Numbers and Boolean-Lattice Poset Ramsey Conjectures

`PaperLib.Combinatorics.Ramsey.WeakPosetRamsey` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/WeakPosetRamsey.lean) · 71 public theorems · 13 definitions · 627 lines

Flags: states conjecture(s)

This module develops canonical infrastructure for multicolor, diagonal, and binary weak poset Ramsey numbers in Boolean lattices together with open conjectures on Boolean-lattice poset Ramsey numbers under standard Lean axioms:

1. **Weak copies and weak poset Ramsey numbers (`Order.weakPosetRamsey`, `Order.weakPosetRamsey2`)**: monochromatic weak copies `Order.HasMonoWeakPosetCopy` built on `Order.IsWeakSubposet`, multicolor, diagonal, and binary weak poset Ramsey predicates and numbers, finiteness, threshold characterizations, and comparison bounds $\mathrm{R}^{\mathrm{w}} \le R$.
2. **Boolean-lattice poset Ramsey open conjectures**: `Order.LuThompsonCubeRamseyConjecture`, `Order.StrongOffDiagCubeRamseyConjecture`, `Order.FixedCubeRamseyConjecture`, and `Order.WeakInducedCubeRamseyGapConjecture`, together with conditional implications, asymptotic equivalences, and the exact evaluation $\mathrm{R}^{\mathrm{w}}(V_1, V_1) = 2$.

**Main declarations**

- `Order.HasMonoWeakPosetCopy`, `Order.IsWeakPosetRamseyOn`, `Order.IsWeakPosetRamsey`, `Order.weakPosetRamsey`, `Order.weakPosetRamseyDiag`, `Order.IsWeakPosetRamsey2On`, `Order.IsWeakPosetRamsey2`, `Order.weakPosetRamsey2`, `Order.weakPosetRamsey2_self`, `Order.weakPosetRamsey_le_posetRamsey`, `Order.weakPosetRamseyDiag_le_posetRamseyDiag`, `Order.weakPosetRamsey2_le_posetRamsey2`.
- `Order.LuThompsonCubeRamseyConjecture`, `Order.StrongOffDiagCubeRamseyConjecture`, `Order.luThompsonCubeRamseyConjecture_of_strongOffDiagCubeRamseyConjecture`, `Order.FixedCubeRamseyConjecture`, `Order.WeakInducedCubeRamseyGapConjecture`, `Order.weakInducedCubeRamseyGapConjecture_iff_isBigO`.
- `Order.weakPosetRamsey2_coFanPoset_one`: exact evaluation $\mathrm{R}^{\mathrm{w}}(V_1, V_1) = 2$.

**Literature-linked results**

- *conjecture, exact match* — Open Lu–Thompson Boolean-cube poset Ramsey conjecture. (1 declaration; Axenovich & Walzer 2016)
- *conjecture, exact match* — Open strong off-diagonal Boolean-cube poset Ramsey conjecture. (1 declaration; Axenovich & Walzer 2016)
- *conjecture, exact match* — Open fixed-cube poset Ramsey conjecture. (1 declaration; Axenovich & Walzer 2016)
- *conjecture, exact match* — Open gap conjecture between weak and induced Boolean-cube poset Ramsey numbers. (1 declaration; Axenovich & Walzer 2016)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Axenovich & Walzer 2016](https://doi.org/10.1007/s11083-016-9399-7), *Boolean Lattices: Ramsey Properties and Embeddings*


### Weakened Gallai–Ramsey Numbers and Indexed Gallai Partitions

`PaperLib.Combinatorics.Ramsey.WeakenedGallaiRamsey` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/WeakenedGallaiRamsey.lean) · 58 public theorems · 6 definitions · 985 lines

This module builds on `SimpleGraph.TopEdgeLabeling.IsGallaiColoring` (from `PaperLib.Combinatorics.EdgeColoring.GallaiColoring`) and `SimpleGraph.gallaiRamseyNumber` (from `PaperLib.Combinatorics.Ramsey.GallaiRamsey`), bridging between complete-graph Gallai colorings and rainbow-triangle-free Ramsey thresholds and developing weakened Gallai–Ramsey numbers together with indexed-block minimal Gallai partitions.

**Main declarations**

- **Bridges between Gallai colorings and `K₃`-Gallai–Ramsey**: `SimpleGraph.TopEdgeLabeling.isGallaiColoring_iff_not_hasRainbowCopy_top_fin_three`, `SimpleGraph.EdgeLabeling.not_hasRainbowCopy_top_fin_three_of_card_le_two`, `SimpleGraph.TopEdgeLabeling.isGallaiColoring_of_card_le_two`, `SimpleGraph.isGallaiRamsey_top_fin_three_iff`, `SimpleGraph.gallaiRamseyNumber_one_top_fin_three`, `SimpleGraph.gallaiRamseyNumber_two_top_fin_three`.
- **Color budgets and weakened Gallai–Ramsey numbers**: `SimpleGraph.EdgeLabeling.UsesAtMostColors`, `SimpleGraph.IsWeakenedGallaiRamsey`, `SimpleGraph.isWeakenedGallaiRamsey_top_iff`, `SimpleGraph.weakenedGallaiRamseyNumber`, together with finiteness, threshold characterizations, monotonicity, palette invariance, and `weakenedGallaiRamseyNumber_one_eq_gallaiRamseyNumber`.
- **Indexed Gallai partitions and minimal-base structure**: `SimpleGraph.TopEdgeLabeling.IsIndexedGallaiPartition`, `SimpleGraph.TopEdgeLabeling.IsMinimalIndexedGallaiPartition`, `SimpleGraph.blockFiber`, `SimpleGraph.TopEdgeLabeling.IsGallaiColoring.exists_isIndexedGallaiPartition`, `SimpleGraph.TopEdgeLabeling.IsGallaiColoring.exists_isMinimalIndexedGallaiPartition`, `SimpleGraph.TopEdgeLabeling.IsMinimalIndexedGallaiPartition.card_ne_three`, `SimpleGraph.TopEdgeLabeling.IsMinimalIndexedGallaiPartition.exists_adj_both_colors`, `SimpleGraph.TopEdgeLabeling.IsMinimalIndexedGallaiPartition.isPrimeGraph_base`, `SimpleGraph.TopEdgeLabeling.IsMinimalIndexedGallaiPartition.base_iso_pathGraph_four`.
- **Concrete separation witnesses**: `SimpleGraph.exists_isMinimalIndexedGallaiPartition_four_pathGraph`, `SimpleGraph.weakenedGallaiRamseyNumber_three_two_top_fin_three`, and `SimpleGraph.weakenedGallaiRamseyNumber_lt_gallaiRamseyNumber_top_fin_three`.

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Gyárfás & Simonyi 2004](https://doi.org/10.1002/jgt.20001), *Edge colorings of complete graphs without tricolored triangles*; [Fujita & Magnant 2009](https://doi.org/10.1016/j.disc.2009.11.004), *Gallai–Ramsey numbers for cycles*


### Zero-Sum Ramsey Theory for Simple Graphs

`PaperLib.Combinatorics.Ramsey.ZeroSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/ZeroSum.lean) · 58 public theorems · 9 definitions · 716 lines

Flags: states conjecture(s)

Extensions to `PaperLib.Combinatorics.Ramsey.ZeroSumRamsey`: total and copy edge sums on general host graphs (`EdgeLabeling.edgeSum`, `Copy.edgeSum`) bridged with `IsZeroSumEmbedding`, monoid-homomorphism and divisibility criteria for `IsZeroSumRamsey` and `zeroSumRamseyNumber`, isolated-vertex reduction, exact `C₄` and `2K₂` non-monotonicity witnesses, the Alon–Caro degenerate zero-sum linear conjecture, and ordered non-abelian zero-sum Ramsey theory. All results are proved under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`edgeSum`, `edgeSum_def`, `edgeSum_const`, `edgeSum_const'`, `edgeSum_compRight`, `edgeSum_pullback_iso`, `edgeSum`, `edgeSum_def`, `edgeSum_eq_sum`, `edgeSum_const`, `edgeSum_const'`, `edgeSum_compRight`, `edgeSum_comp`, `isZeroSumEmbedding_iff`, `isZeroSumEmbedding_iff_copy_edgeSum`, `isZeroSumRamsey_iff_exists_copy_edgeSum`, `IsZeroSumRamsey.isContained`, `IsZeroSumRamsey.of_addMonoidHom_injective`, `zeroSumRamseyNumber_le_of_addMonoidHom_injective`, `isZeroSumRamsey_of_isEdgeRamsey_of_nsmul_eq_zero`, `exists_isZeroSumRamsey_of_nsmul_eq_zero`, `exists_isZeroSumRamsey_of_dvd_card`, `isZeroSumRamsey_fin_zeroSumRamseyNumber_of_dvd_card`, `zeroSumRamseyNumber_le_iff_of_dvd_card`, `zeroSumRamseyNumber_le_edgeRamseyNumber_of_dvd_card`, `one_le_zeroSumRamseyNumber`, `not_isZeroSumRamsey_of_exists_nsmul_ne_zero`, `zeroSumRamseyNumber_eq_zero_of_exists_nsmul_ne_zero`, `exists_isZeroSumRamsey_zmod_iff`, `card_edgeSet_induce_nonIsolated`, `maxDegree_induce_nonIsolated_le`, `card_nonIsolated_le_twice_card_edgeSet`, `isZeroSumRamsey_of_induce_nonIsolated`, `zeroSumRamseyNumber_le_max_induce_nonIsolated_of_exists`, `zeroSumRamseyNumber_le_max_induce_nonIsolated`, `zeroSumRamseyNumber_top_fin_two_zmod_one`, `zeroSumRamseyNumber_top_fin_two_zmod_two`, `isZeroSumRamsey_cycleGraph_four_fin_four_zmod_two`, `zeroSumRamseyNumber_cycleGraph_four_zmod_two`, `not_isZeroSumRamsey_compl_cycleGraph_four_fin_four_zmod_two` …

**Literature-linked results**

- *conjecture, exact match* — Open linear zero-sum Ramsey conjecture for degenerate graphs. (1 declaration; Gao & Geroldinger 2006)
- *conjecture, exact match* — Open problem on ordered zero-sum Ramsey numbers for bounded-degree graphs. (1 declaration; Gao & Geroldinger 2006)

**Sources**: [Nathanson 1996](https://doi.org/10.1007/978-1-4757-3845-2), *Additive Number Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Gao & Geroldinger 2006](https://doi.org/10.1016/j.exmath.2006.07.002), *Zero-sum problems in finite abelian groups: A survey*


### Zero-Sum Embeddings, Zero-Sum Ramsey Numbers, and Iterated Cauchy–Davenport Sumsets

`PaperLib.Combinatorics.Ramsey.ZeroSumRamsey` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Ramsey/ZeroSumRamsey.lean) · 35 public theorems · 3 definitions · 603 lines

Flags: 1 formalization caveat

This module develops the core infrastructure of zero-sum graph Ramsey theory over additive commutative monoids and prime cyclic groups: zero-sum embeddings of a finite-edge graph into an edge-labeled complete graph, zero-sum Ramsey arrows and zero-sum Ramsey numbers, functoriality, monochromatic copy embedding, the additive-exponent divisibility criterion, comparison with classical multicolor and two-color graph Ramsey numbers, concrete witnesses on `pathGraph 3` and `⊤ : SimpleGraph (Fin 2)` over `ZMod 2`, and the iterated `s`-fold Cauchy–Davenport sumset bound in `ZMod p`.

**Main declarations**

- `SimpleGraph.IsZeroSumEmbedding`, `SimpleGraph.isZeroSumEmbedding_def`, `SimpleGraph.isZeroSumEmbedding_iff`, `SimpleGraph.topEdgeLabeling_apply_mapEdgeSet`, `SimpleGraph.sum_mapEdgeSet_eq_sum_equiv`, `SimpleGraph.sum_mapEdgeSet_sup_of_disjoint`, `SimpleGraph.sum_mapEdgeSet_disjiUnion`, `SimpleGraph.isZeroSumEmbedding_pullback_iff`, `SimpleGraph.IsZeroSumEmbedding.comp_embedding`, `SimpleGraph.Iso.isZeroSumEmbedding_iff`, `SimpleGraph.Copy.isZeroSumEmbedding_of_labelGraph`, `SimpleGraph.isZeroSumEmbedding_bot`, `SimpleGraph.isZeroSumEmbedding_of_eq_bot`.
- `SimpleGraph.IsZeroSumRamsey`, `SimpleGraph.isZeroSumRamsey_def`, `SimpleGraph.isZeroSumRamsey_iff`, `SimpleGraph.IsZeroSumRamsey.mono_host`, `SimpleGraph.IsZeroSumRamsey.mono_fin`, `SimpleGraph.Iso.isZeroSumRamsey_iff`, `SimpleGraph.not_isZeroSumRamsey_of_card_lt`, `SimpleGraph.isZeroSumRamsey_bot_of_card_le`.
- `SimpleGraph.zeroSumRamseyNumber`, `SimpleGraph.zeroSumRamseyNumber_def`, `SimpleGraph.isZeroSumRamsey_fin_zeroSumRamseyNumber`, `SimpleGraph.zeroSumRamseyNumber_le_iff`, `SimpleGraph.le_zeroSumRamseyNumber`, `SimpleGraph.not_isZeroSumRamsey_of_not_exponent_dvd`, `SimpleGraph.isZeroSumRamsey_fin_edgeRamseyNumber_of_exponent_dvd`, `SimpleGraph.exists_isZeroSumRamsey_of_exponent_dvd`, `SimpleGraph.zeroSumRamseyNumber_le_edgeRamseyNumber`, `SimpleGraph.Iso.zeroSumRamseyNumber_eq`, `SimpleGraph.edgeRamseyNumber₂_le_zeroSumRamseyNumber_zmod`.
- `SimpleGraph.zeroSumRamseyNumber_pathGraph_three_zmod_two`, `SimpleGraph.not_isZeroSumRamsey_top_fin_two_zmod_two`.
- `ZMod.mem_finset_sum_iff`, `ZMod.cauchy_davenport_sum_finset`, `ZMod.forall_mem_sum_of_cauchy_davenport`, `ZMod.sum_eq_univ_of_cauchy_davenport`.

**Sources**: [Nathanson 1996](https://doi.org/10.1007/978-1-4757-3845-2), *Additive Number Theory*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Gao & Geroldinger 2006](https://doi.org/10.1016/j.exmath.2006.07.002), *Zero-sum problems in finite abelian groups: A survey*


