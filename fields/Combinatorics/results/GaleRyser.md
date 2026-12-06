# Gale Ryser

Area `PaperLib.Combinatorics.GaleRyser` of DeepMind's PaperLib: 9 modules, 403 public theorems, 59 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 59 | Line Sums, Conjugate Tuples, Ferrers Matrices, and Discrete Majorization |
| `BipartiteFlow` | 51 | Bipartite Flow Network for `{0, 1}`-Matrices with Prescribed Line Sums |
| `BoundedRealization` | 45 | Bounded Integer Matrix Realizations with Prescribed Line Sums |
| `DropIndices` | 13 | Drop-Index Sufficiency for the Gale--Ryser Theorem |
| `FerrersUniqueness` | 17 | Uniqueness of the Ferrers Matrix and Partition Intersection Realizations |
| `Interchange` | 47 | Ryser--Anstee Box Interchanges and Anstee--Brualdi--Ross Joint Realizations |
| `Lonesum` | 50 | Lonesum Matrices, Ryser's Theorem, and Brewbaker's Enumeration Formula |
| `Realization` | 20 | Constructive Gale--Ryser Theorem |
| `Switching` | 101 | Switching Matrices, Linear Independence, and Ryser's Theorem |

### Line Sums, Conjugate Tuples, Ferrers Matrices, and Discrete Majorization

`PaperLib.Combinatorics.GaleRyser.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GaleRyser/Basic.lean) · 59 public theorems · 9 definitions · 557 lines

Reusable combinatorial matrix infrastructure underlying the Gale--Ryser theorem on `{0, 1}`-valued matrices with prescribed row and column sums:

1. **Row and column sums (`Matrix.rowSum`, `Matrix.colSum`)**: basic algebraic, transpose, and permutation-invariance API on general `Matrix α β R` (`[AddCommMonoid R]`), plus `{0, 1}`-matrix cardinality bounds over `ℕ`.
2. **Monotone line sums (`Matrix.IsMonotoneLineSum`, `Matrix.monotoneSubmatrix`)**: nonincreasing row and column sums (`Antitone A.rowSum ∧ Antitone A.colSum`), canonical row/column sorting permutations via `Tuple.sortDesc`, and existence of a monotone-line-sum permutation for every matrix over a linearly ordered additive commutative monoid.
3. **Conjugate tuples and Ferrers matrices (`Matrix.conjugateTuple`, `Matrix.ferrersMatrix`)**: the conjugate partition tuple $c^*_i = |\{j : i < c_j\}|$ and its canonical `{0, 1}` Ferrers matrix, involutivity $(c^*)^* = c$ for antitone bounded $c$, the prefix-sum identity $\sum_{i < k} c^*_i = \sum_j \min(k, c_j)$, and the necessity subset-sum inequality for any `{0, 1}`-valued matrix.
4. **Discrete majorization (`Matrix.NatMajorizedBy`) and bridge to `TauCeti.MajorizedBy`**: discrete majorization on `Fin m → ℕ`, antitone characterization, equivalence with real majorization `TauCeti.MajorizedBy`, necessity half of Gale--Ryser, and nontrivial witnesses.

**Main declarations**

- `Matrix.rowSum`, `Matrix.colSum`, `Matrix.sum_rowSum_eq_sum_colSum`, `Matrix.isZeroOneValued_nat_iff_le_one`, `Matrix.IsZeroOneValued.rowSum_le_card`, `Matrix.IsZeroOneValued.colSum_le_card`
- `Matrix.IsMonotoneLineSum`, `Matrix.monotonePermRows`, `Matrix.monotonePermCols`, `Matrix.monotoneSubmatrix`, `Matrix.isMonotoneLineSum_monotoneSubmatrix`, `Matrix.IsZeroOneValued.monotoneSubmatrix`, `Matrix.exists_perm_submatrix_isMonotoneLineSum`
- `Matrix.conjugateTuple`, `Matrix.ferrersMatrix`, `Matrix.antitone_conjugateTuple`, `Matrix.conjugateTuple_le`, `Matrix.conjugateTuple_comp_perm`, `Matrix.isZeroOneValued_ferrersMatrix`, `Matrix.rowSum_ferrersMatrix`, `Matrix.colSum_ferrersMatrix`, `Matrix.sum_conjugateTuple`, `Matrix.prefixSum_conjugateTuple_eq_sum_min`, `Matrix.conjugateTuple_conjugateTuple`, `Matrix.sum_rowSum_le_prefixSum_conjugateTuple`
- `Matrix.NatMajorizedBy`, `Matrix.natMajorizedBy_iff_of_antitone`, `Matrix.natMajorizedBy_iff_real_majorizedBy`, `Matrix.IsZeroOneValued.natMajorizedBy_conjugateTuple`, `Matrix.exists_isMonotoneLineSum_fin2`, `Matrix.exists_not_isMonotoneLineSum_fin2`, `Matrix.exists_natMajorizedBy_fin3`, `Matrix.exists_not_natMajorizedBy_same_sum_fin3`

**Literature-linked results**

- *theorem, close match* — Antitonicity and involution properties of Ferrers conjugate tuples, equivalence between discrete and real majorization, and Gale-Ryser majorization necessity for (0,1)-matrices. (59 declarations; Gale 1957; Ryser 1957; Brualdi 1980)

**Sources**: [Gale 1957](https://doi.org/10.2140/pjm.1957.7.1073), *A theorem on flows in networks*; [Ryser 1957](https://doi.org/10.4153/cjm-1957-044-3), *Combinatorial Properties of Matrices of Zeros and Ones*; [Brualdi 1980](https://doi.org/10.1016/0024-3795(80)90105-6), *Matrices of zeros and ones with fixed row and column sum vectors*; [Brualdi 2006](https://doi.org/10.1017/cbo9780511721182), *Combinatorial Matrix Classes*; [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*


### Bipartite Flow Network for `{0, 1}`-Matrices with Prescribed Line Sums

`PaperLib.Combinatorics.GaleRyser.BipartiteFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GaleRyser/BipartiteFlow.lean) · 51 public theorems · 8 definitions · 597 lines

Canonical four-layer bipartite capacity network for `{0, 1}`-matrices with prescribed row sums `r : Fin m → ℕ` and column sums `c : Fin n → ℕ`, built directly on `TauCeti.Flow` over `ℤ`. We establish the bijection between realizing `{0, 1}`-matrices and integral flows of value `∑ i, r i`, the maximum-flow characterization via `TauCeti.Flow.exists_isMaximum`, and the Gale–Ryser min-cut realizability criteria via `TauCeti.Flow.exists_val_eq_arrowSum`.

**Main declarations**

- Carriers & excess: `Matrix.BipartiteFlowVertex`, `Matrix.bipartiteFlowVertexEquiv`, `Matrix.card_bipartiteFlowVertex`, `Matrix.sum_bipartiteFlowVertex`, `Matrix.BipartiteFlowArrow`, `Matrix.excessAt_bipartiteFlow_source`, `Matrix.excessAt_bipartiteFlow_row`, `Matrix.excessAt_bipartiteFlow_col`, `Matrix.excessAt_bipartiteFlow_sink`.
- Capacities & cuts: `Matrix.bipartiteFlowCap`, `Matrix.bipartiteFlowCap_nonneg`, `Matrix.bipartiteFlowCut`, `Matrix.arrowSum_bipartiteFlowCap_cut`, `Matrix.bipartiteFlow_val_le_sum_rows`, `Matrix.bipartiteFlow_val_le_sum_cols`.
- Correspondence & characterizations: `Matrix.matrixToBipartiteFlow`, `Matrix.val_matrixToBipartiteFlow`, `Matrix.isMaximum_matrixToBipartiteFlow`, `Matrix.bipartiteFlowToMatrix`, `Matrix.isZeroOneValued_bipartiteFlowToMatrix`, `Matrix.bipartiteFlowEquivZeroOneMatrix`, `Matrix.exists_isMaximum_bipartiteFlow`, `Matrix.exists_isZeroOneValued_iff_exists_bipartiteFlow`, `Matrix.exists_isZeroOneValued_iff_forall_isMaximum_val_eq`, `Matrix.exists_isZeroOneValued_iff_forall_cut`, `Matrix.exists_isZeroOneValued_iff_forall_sum_le_sum_min`.
- Witnesses: `Matrix.exists_nontrivial_bipartiteFlow_and_matrix`, `Matrix.not_exists_isZeroOneValued_fin_two_obstruction`.

**Literature-linked results**

- *theorem, close match* — Cut-capacity evaluations, equivalence between (0,1)-matrix realizability and maximum bipartite flow saturation, and Gale's network-flow min-cut characterization. (51 declarations; Gale 1957; Anstee 1983; Brualdi 1980)

**Sources**: [Gale 1957](https://doi.org/10.2140/pjm.1957.7.1073), *A theorem on flows in networks*; [Anstee 1983](https://doi.org/10.1016/0012-365x(83)90053-5), *The network flows approach for matrices with given row and column sums*; [Brualdi 1980](https://doi.org/10.1016/0024-3795(80)90105-6), *Matrices of zeros and ones with fixed row and column sum vectors*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [Brualdi 2006](https://doi.org/10.1017/cbo9780511721182), *Combinatorial Matrix Classes*


### Bounded Integer Matrix Realizations with Prescribed Line Sums

`PaperLib.Combinatorics.GaleRyser.BoundedRealization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GaleRyser/BoundedRealization.lean) · 45 public theorems · 4 definitions · 829 lines

Generalizes the bipartite network-flow model of `{0, 1}`-matrices (`Matrix.bipartiteFlowCap`) from unit arc capacities to an arbitrary uniform upper bound `p : ℕ` on every `(row i, col j)` arc, characterizing `{0, 1, …, p}`-valued matrices with prescribed row sums `r : Fin m → ℕ` and column sums `c : Fin n → ℕ` via integral maximum flows and min-cut inequalities:

1. **Bounded bipartite capacity network (`Matrix.bipartiteBoundedCap`)**: capacity `(r i : ℤ)` on `source → row i`, `(p : ℤ)` on `row i → col j`, and `(c j : ℤ)` on `col j → sink`, with cut capacity evaluation on `Matrix.bipartiteFlowCut` and source/sink weak-duality bounds.
2. **Saturating-flow correspondence (`Matrix.bipartiteBoundedFlowEquivMatrix`)**: explicit forward and inverse constructions `Matrix.bipartiteBoundedFlowToMatrix` and `Matrix.matrixToBipartiteBoundedFlow`, assembling into a bijection between saturating integral flows of value `∑ i, (r i : ℤ)` and matrices `A : Matrix (Fin m) (Fin n) ℕ` satisfying `∀ i j, A i j ≤ p`, `A.rowSum = r`, and `A.colSum = c` when `∑ i, r i = ∑ j, c j`.
3. **Brualdi--Ryser bounded realization criteria**:
- Two-sided cut criterion (`Matrix.exists_le_rowSum_colSum_iff_forall_cut`),
- Column-subset and row-subset min-sum criteria (`Matrix.exists_le_rowSum_colSum_iff_forall_subset`, `Matrix.exists_le_rowSum_colSum_iff_forall_row_subset`),
- Antitone column-sum prefix criteria (`Matrix.exists_le_rowSum_colSum_iff_of_antitone`, `Matrix.exists_le_rowSum_colSum_iff_of_antitone_fin`),
- Integer-matrix transfer on `[0, p] ⊆ ℤ` (`Matrix.exists_int_icc_zero_rowSum_colSum_iff_forall_subset`, `Matrix.exists_int_icc_zero_rowSum_colSum_iff_le_of_antitone`, `Matrix.exists_int_icc_zero_rowSum_colSum_iff_of_antitone`).
4. **Sharpness witnesses at `p = 2` on `Fin 2`**: concrete realizable witness separating `p = 2` from `p = 1`, non-realizable cut-obstruction witness, and sharpness witness for `Antitone c`.

**Main declarations**

- `Matrix.bipartiteBoundedCap`, `Matrix.bipartiteBoundedCap_nonneg`, `Matrix.bipartiteBoundedCap_one`, `Matrix.arrowSum_bipartiteBoundedCap_cut`, `Matrix.bipartiteBoundedFlow_val_le_sum_rows`, `Matrix.bipartiteBoundedFlow_val_le_sum_cols`
- `Matrix.matrixToBipartiteBoundedFlow`, `Matrix.val_matrixToBipartiteBoundedFlow`, `Matrix.isMaximum_matrixToBipartiteBoundedFlow`, `Matrix.bipartiteBoundedFlowToMatrix`, `Matrix.bipartiteBoundedFlowToMatrix_le`, `Matrix.bipartiteBoundedFlowEquivMatrix`
- `Matrix.exists_isMaximum_bipartiteBoundedFlow`, `Matrix.exists_le_rowSum_colSum_iff_exists_bipartiteBoundedFlow`, `Matrix.exists_le_rowSum_colSum_iff_forall_isMaximum_val_eq`, `Matrix.exists_le_rowSum_colSum_iff_forall_cut`, `Matrix.exists_le_rowSum_colSum_iff_forall_subset`, `Matrix.exists_le_rowSum_colSum_iff_forall_row_subset`, `Matrix.exists_le_rowSum_colSum_iff_of_antitone`, `Matrix.exists_le_rowSum_colSum_iff_of_antitone_fin`
- `Matrix.exists_int_icc_zero_rowSum_colSum_iff_forall_subset`, `Matrix.exists_int_icc_zero_rowSum_colSum_iff_le_of_antitone`, `Matrix.exists_int_icc_zero_rowSum_colSum_iff_of_antitone`
- `Matrix.exists_bounded_realization_fin2_two`, `Matrix.not_exists_bounded_realization_fin2_two_obstruction`, `Matrix.not_exists_bounded_realization_fin2_two_not_antitone`

**Literature-linked results**

- *theorem, close match* — Bounded-entry Gale-Ryser realization theorems over {0,...,p} and integer intervals [-q, p] via capacitated bipartite network flows and antitone prefix-sum inequalities. (45 declarations; Gale 1957; Anstee 1982; Anstee 1983; Brualdi 1980)

**Sources**: [Gale 1957](https://doi.org/10.2140/pjm.1957.7.1073), *A theorem on flows in networks*; [Anstee 1982](https://doi.org/10.4153/cjm-1982-029-3), *Properties of a Class of (0,1)-Matrices Covering a given Matrix*; [Anstee 1983](https://doi.org/10.1016/0012-365x(83)90053-5), *The network flows approach for matrices with given row and column sums*; [Brualdi 1980](https://doi.org/10.1016/0024-3795(80)90105-6), *Matrices of zeros and ones with fixed row and column sum vectors*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [Brualdi 2006](https://doi.org/10.1017/cbo9780511721182), *Combinatorial Matrix Classes*


### Drop-Index Sufficiency for the Gale--Ryser Theorem

`PaperLib.Combinatorics.GaleRyser.DropIndices` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GaleRyser/DropIndices.lean) · 13 public theorems · 1 definitions · 412 lines

This module proves the Zverovich--Zverovich (1992) drop-index reduction for the Gale--Ryser realizability criterion on `{0, 1}`-valued matrices with an antitone row-sum vector `r : Fin m → ℕ`:

1. **Drop indices (`Matrix.IsDropIndex`)**: a prefix length `k` satisfies `1 ≤ k ≤ m` and either `k = m` or `k < m` with a strict drop `r ⟨k, h⟩ < r ⟨k - 1, _⟩`.
2. **Discrete concavity and drop-index sufficiency (`Matrix.prefixSum_le_sum_min_of_drop_indices`)**: for antitone `r`, if `TauCeti.prefixSum k r ≤ ∑ j, min (c j) k` holds at every drop index `k`, then it holds for all `k ≤ m` by linear interpolation across each constant plateau of `r` and discrete concavity of `k ↦ min (c j) k`.
3. **Direct `sum_min` and Zverovich--Zverovich characterizations**: `Matrix.exists_isZeroOneValued_antitone_iff_sum_min`, `Matrix.exists_isZeroOneValued_antitone_iff_drop_indices`, and `Matrix.exists_monotoneLineSum_isZeroOneValued_iff_drop_indices`. Notice that explicit bounds `∀ j, c j ≤ m` are automatic from the `k = m` inequality (when `0 < m`) or `∑ i, r i = ∑ j, c j` (when `m = 0`).
4. **Concrete witnesses**: realizable witnesses on `Fin 3` and `Fin 4`, non-realizable drop-index obstruction on `Fin 3`, and boundary sharpness on `Fin 2` showing that `k = m` is essential.

**Main declarations**

- `Matrix.IsDropIndex`, `Matrix.isDropIndex_def`, `Matrix.isDropIndex_iff`, `Matrix.isDropIndex_self_of_pos`, `Matrix.isDropIndex_iff_of_lt`
- `Matrix.prefixSum_le_sum_min_of_drop_indices`, `Matrix.prefixSum_le_prefixSum_conjugateTuple_of_drop_indices`
- `Matrix.exists_isZeroOneValued_antitone_iff_sum_min`, `Matrix.exists_isZeroOneValued_antitone_iff_drop_indices`, `Matrix.exists_monotoneLineSum_isZeroOneValued_iff_drop_indices`
- `Matrix.exists_realizable_dropIndices_fin3`, `Matrix.exists_realizable_dropIndices_fin4`, `Matrix.exists_nonrealizable_dropIndices_fin3`, `Matrix.exists_endpoint_dropIndex_sharp_fin2`

**Literature-linked results**

- *theorem, close match* — Reduced Gale-Ryser theorem proving that checking majorization prefix inequalities solely at drop indices suffices for (0,1)-matrix realizability. (13 declarations; Zverovich & Zverovich 1992; Ryser 1957; Krause 1996)

**Sources**: [Zverovich & Zverovich 1992](https://doi.org/10.1016/0012-365x(92)90152-6), *Contributions to the theory of graphic sequences*; [Ryser 1957](https://doi.org/10.4153/cjm-1957-044-3), *Combinatorial Properties of Matrices of Zeros and Ones*; [Krause 1996](https://doi.org/10.1080/00029890.1996.12004747), *A Simple Proof of the Gale-Ryser Theorem*; [Brualdi 2006](https://doi.org/10.1017/cbo9780511721182), *Combinatorial Matrix Classes*; [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*


### Uniqueness of the Ferrers Matrix and Partition Intersection Realizations

`PaperLib.Combinatorics.GaleRyser.FerrersUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GaleRyser/FerrersUniqueness.lean) · 17 public theorems · 1 definitions · 671 lines

This module establishes the uniqueness of `{0, 1}`-valued matrices realizing conjugate line sums and develops the set-composition / surjection interface for `Nat.Partition` connecting `{0, 1}`-intersection pairs of surjections to conjugate partitions, dominance, and uniqueness:

1. **Ferrers matrix uniqueness (`namespace Matrix`)**:
- `Matrix.eq_ferrersMatrix_of_rowSum_colSum_conjugateTuple`: any `{0, 1}`-valued `m × n` matrix with column sums `c` and row sums `conjugateTuple m c` equals `ferrersMatrix m c`.
- `Matrix.eq_ferrersMatrix_transpose_of_rowSum_colSum_conjugateTuple`: transpose-symmetric uniqueness when `A.rowSum = r` and `A.colSum = conjugateTuple n r`.
- `Matrix.eq_of_isZeroOneValued_rowSum_colSum_conjugate`: general uniqueness on arbitrary finite index types `[Fintype α] [Fintype β]` whenever the line sums are conjugate under some reindexing.
2. **Surjection partitions and `{0, 1}`-intersections (`namespace Nat.Partition`)**:
- `Nat.Partition.ofSurjection`: the partition of `Fintype.card V` induced by the fiber cardinalities of a surjection `f : V → X`, with invariance under domain/codomain equivalences.
- `Nat.Partition.exists_zeroOne_surjection_of_partition` and `Nat.Partition.exists_zeroOne_surjection_conjugate`: existence of `{0, 1}`-intersecting surjections realizing a partition and its conjugate.
- `Nat.Partition.dominates_of_zeroOne_surjections` and `Nat.Partition.lex_le_of_zeroOne_surjections`: the easy Gale--Ryser dominance and lexicographic comparison for `{0, 1}`-intersecting surjections.
- `Nat.Partition.card_inter_eq_of_zeroOne_conjugate` and `Nat.Partition.exists_perm_fix_map_of_zeroOne_conjugate`: intersection-cardinality uniqueness and fiber-preserving permutation conjugacy for `{0, 1}`-intersecting conjugate surjections.
3. **Concrete `[Nontrivial]` witnesses**: positive uniqueness witness and sharp non-uniqueness witness on `Fin 2 × Fin 2`.

**Main declarations**

- `Matrix.eq_ferrersMatrix_of_rowSum_colSum_conjugateTuple`, `Matrix.eq_ferrersMatrix_transpose_of_rowSum_colSum_conjugateTuple`, `Matrix.eq_of_isZeroOneValued_rowSum_colSum_conjugate`
- `Matrix.existsUnique_isZeroOneValued_fin2_conjugate`, `Matrix.exists_two_isZeroOneValued_fin2_ne_conjugate`
- `Nat.Partition.ofSurjection`, `Nat.Partition.ofSurjection_def`, `Nat.Partition.parts_ofSurjection`, `Nat.Partition.card_parts_ofSurjection`, `Nat.Partition.parts_ofSurjection_comp_equiv_left`, `Nat.Partition.ofSurjection_comp_perm`, `Nat.Partition.ofSurjection_comp_equiv_right`
- `Nat.Partition.exists_zeroOne_surjection_of_partition`, `Nat.Partition.exists_zeroOne_surjection_conjugate`, `Nat.Partition.dominates_of_zeroOne_surjections`, `Nat.Partition.lex_le_of_zeroOne_surjections`, `Nat.Partition.card_inter_eq_of_zeroOne_conjugate`, `Nat.Partition.exists_perm_fix_map_of_zeroOne_conjugate`

**Literature-linked results**

- *theorem, close match* — Uniqueness of the Ferrers (0,1)-matrix when row sums equal the conjugate of column sums, together with 0-1 fiber-intersection dominance and conjugate partition rigidity. (17 declarations; Ryser 1957; Lam 1977; Brualdi 1980)

**Sources**: [Ryser 1957](https://doi.org/10.4153/cjm-1957-044-3), *Combinatorial Properties of Matrices of Zeros and Ones*; [Lam 1977](https://doi.org/10.1016/0022-4049(77)90030-5), *Young diagrams, Schur functions, the Gale-Ryser theorem and a conjecture of Snapper*; [Brualdi 1980](https://doi.org/10.1016/0024-3795(80)90105-6), *Matrices of zeros and ones with fixed row and column sum vectors*; [Brualdi 2006](https://doi.org/10.1017/cbo9780511721182), *Combinatorial Matrix Classes*; [Ryser 1963](https://doi.org/10.5948/upo9781614440147), *Combinatorial Mathematics*


### Ryser--Anstee Box Interchanges and Anstee--Brualdi--Ross Joint Realizations

`PaperLib.Combinatorics.GaleRyser.Interchange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GaleRyser/Interchange.lean) · 47 public theorems · 8 definitions · 1,424 lines

This module develops the interchange-walk and joint-decomposition theory for integer and `{0, 1}`-valued matrices with prescribed row and column sums:

1. **Elementary `2 × 2` interchanges (`Matrix.interchangeDelta`, `Matrix.IsInterchangeStep`, `Matrix.IsBoxInterchangeStep`)**: the balanced rank-one perturbation `(e_{i₁} - e_{i₂}) (e_{j₁} - e_{j₂})ᵀ` in `Matrix α β ℤ`, its skew-symmetry under row or column swaps, corner evaluations, line-sum vanishing, single-step interchange relation `Matrix.IsInterchangeStep` (together with its ordered-index characterization `Matrix.isInterchangeStep_iff_lt` on linearly ordered index types), and box-constrained steps `Matrix.IsBoxInterchangeStep ℓ u`.
2. **Ryser--Anstee uniform-box interchange connectivity (`Matrix.reflTransGen_isBoxInterchangeStep`, `Matrix.exists_interchange_seq_of_icc`)**: any two matrices `A, B : Matrix α β ℤ` on finite index types with entries in `[ℓ, u]` and equal row and column sums are connected by a finite chain of `[ℓ, u]`-preserving elementary `2 × 2` interchanges, proved by strong induction on the `ℓ₁` distance `∑ i, ∑ j, (A i j - B i j).natAbs` via a shortest positive-length closed walk in the signed difference bipartite digraph on `α ⊕ β`, with specializations to `{0, 1}` (Ryser's theorem), `{0, 1, ..., p}` (Anstee's theorem), and `{-1, 0, 1}`.
3. **Anstee--Brualdi--Ross joint `{0, 1}`-realization theorem (`Matrix.exists_areDisjointBinary_isZeroOneValued_rowSum_colSum_iff`)**: when `0 ≤ S₁ j` for all `j` and `k ≤ R₁ i ≤ k + 1` for all `i`, entrywise disjoint `{0, 1}`-matrices `B₁, B₂` realizing `(R₁, S₁)` and `(R - R₁, S - S₁)` exist if and only if both `(R, S)` and `(R - R₁, S - S₁)` admit `{0, 1}`-matrix realizations, proved by minimizing the overlap defect `|{(i, j) | A i j = 0 ∧ C i j = 1}|` and analyzing sinks of the reachable subdigraph via `Digraph.IsAcyclic.exists_isSink`.
4. **Non-vacuity and sharpness witnesses**: multi-step `[0, 2]` and `{0, 1}` interchange chains not reducible to a single interchange, a joint `{0, 1}`-realization witness on `Fin 3 × Fin 3` exercising both `k` and `k + 1`, and sharpness counterexamples when either `k ≤ R₁ i ≤ k + 1` or `0 ≤ S₁ j` is dropped.

**Main declarations**

- `Matrix.interchangeDelta`, `Matrix.interchangeDelta_def`, `Matrix.interchangeDelta_apply`, `Matrix.interchangeDelta_swap_rows`, `Matrix.interchangeDelta_swap_cols`, `Matrix.interchangeDelta_swap_rows_cols`, `Matrix.interchangeDelta_transpose`, `Matrix.interchangeDelta_self_left`, `Matrix.interchangeDelta_self_right`, `Matrix.interchangeDelta_apply_fst_fst`, `Matrix.interchangeDelta_apply_fst_snd`, `Matrix.interchangeDelta_apply_snd_fst`, `Matrix.interchangeDelta_apply_snd_snd`, `Matrix.interchangeDelta_apply_of_ne_rows`, `Matrix.interchangeDelta_apply_of_ne_cols`, `Matrix.rowSum_interchangeDelta`, `Matrix.colSum_interchangeDelta`
- `Matrix.IsInterchangeStep`, `Matrix.isInterchangeStep_def`, `Matrix.isInterchangeStep_iff`, `Matrix.IsInterchangeStep.symm`, `Matrix.isInterchangeStep_comm`, `Matrix.IsInterchangeStep.ne`, `Matrix.IsInterchangeStep.transpose`, `Matrix.isInterchangeStep_transpose_iff`, `Matrix.IsInterchangeStep.rowSum_eq`, `Matrix.IsInterchangeStep.colSum_eq`, `Matrix.isInterchangeStep_iff_lt`
- `Matrix.IsBoxInterchangeStep`, `Matrix.isBoxInterchangeStep_def`, `Matrix.isBoxInterchangeStep_iff`, `Matrix.IsBoxInterchangeStep.symm`, `Matrix.isBoxInterchangeStep_comm`, `Matrix.IsBoxInterchangeStep.rowSum_eq`, `Matrix.IsBoxInterchangeStep.colSum_eq`
- `Matrix.reflTransGen_isBoxInterchangeStep`, `Matrix.exists_interchange_seq_of_icc`, `Matrix.isZeroOneValued_int_iff_icc`, `Matrix.reflTransGen_isBoxInterchangeStep_zero_one`, `Matrix.exists_interchange_seq_of_isZeroOneValued`, `Matrix.exists_interchange_seq_of_nonneg_le`, `Matrix.exists_interchange_seq_of_neg_one_le_and_le_one`
- `Matrix.exists_areDisjointBinary_isZeroOneValued_fintype_iff`, `Matrix.exists_areDisjointBinary_isZeroOneValued_rowSum_colSum_iff`, `Matrix.exists_areDisjointBinary_isZeroOneValued_nat_iff`
- `Matrix.exists_boxInterchangeStep_two_steps_fin2`, `Matrix.exists_zeroOne_interchange_two_steps_fin3`, `Matrix.exists_joint_realization_witness_fin3`, `Matrix.exists_not_joint_realization_without_row_gap_fin2`, `Matrix.exists_not_joint_realization_without_col_nonneg_fin2`

**Literature-linked results**

- *theorem, close match* — Ryser's 2x2 interchange connectivity theorem for [l, u]-bounded and (0,1)-valued matrices with identical marginals, plus Anstee's disjoint binary matrix pair criterion. (47 declarations; Ryser 1957; Brualdi 1980; Anstee 1982)

**Sources**: [Ryser 1957](https://doi.org/10.4153/cjm-1957-044-3), *Combinatorial Properties of Matrices of Zeros and Ones*; [Brualdi 1980](https://doi.org/10.1016/0024-3795(80)90105-6), *Matrices of zeros and ones with fixed row and column sum vectors*; [Anstee 1982](https://doi.org/10.4153/cjm-1982-029-3), *Properties of a Class of (0,1)-Matrices Covering a given Matrix*; [Brualdi 2006](https://doi.org/10.1017/cbo9780511721182), *Combinatorial Matrix Classes*; [Ryser 1963](https://doi.org/10.5948/upo9781614440147), *Combinatorial Mathematics*


### Lonesum Matrices, Ryser's Theorem, and Brewbaker's Enumeration Formula

`PaperLib.Combinatorics.GaleRyser.Lonesum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GaleRyser/Lonesum.lean) · 50 public theorems · 11 definitions · 974 lines

This module develops the theory of *lonesum matrices* — `{0, 1}`-valued matrices uniquely determined among `{0, 1}`-valued matrices by their row and column sums — and proves Ryser's 1957 characterization in terms of forbidden alternating `2 × 2` submatrices and conjugate line-sum reindexing, followed by Brewbaker's bijective Stirling-number enumeration formula:

1. **Lonesum matrices and alternating `2 × 2` submatrices (`Matrix.IsLonesum`, `Matrix.HasAlternatingTwoByTwo`)**:
- `Matrix.IsLonesum`: genuine line-sum uniqueness predicate on `Matrix α β ℕ` for arbitrary finite index types `[Fintype α] [Fintype β]`, together with `∃!` characterization.
- `Matrix.HasAlternatingTwoByTwo`: existence of a `2 × 2` submatrix equal to `Matrix.of ![![1, 0], ![0, 1]]` or `Matrix.of ![![0, 1], ![1, 0]]`, with equivalent diagonal (`hasAlternatingTwoByTwo_iff_diag`) and `Fin 2`-embedding (`hasAlternatingTwoByTwo_iff_embedding`) formulations.
2. **Permanence, symmetries, and Ferrers matrices**:
- Invariance under transposition (`isLonesum_transpose_iff`, `hasAlternatingTwoByTwo_transpose_iff`) and row/column equivalences (`isLonesum_submatrix_equiv_iff`, `hasAlternatingTwoByTwo_submatrix_equiv_iff`), together with bundled subtype equivalences `lonesumTransposeEquiv` and `lonesumSubmatrixEquiv`.
- `not_hasAlternatingTwoByTwo_ferrersMatrix` and `isLonesum_ferrersMatrix`.
3. **Ryser's forbidden-submatrix theorem (1957)**:
- `eq_ferrersMatrix_of_antitone_rowSum_not_hasAlternatingTwoByTwo`: any `{0, 1}`-valued `m × n` matrix with antitone row sums and no alternating `2 × 2` submatrix equals `ferrersMatrix m A.colSum`.
- `isLonesum_iff_not_hasAlternatingTwoByTwo` and `IsZeroOneValued.isLonesum_iff`: a matrix is lonesum iff it is `{0, 1}`-valued and has no alternating `2 × 2` submatrix.
- `isLonesum_iff_exists_reindex_conjugateTuple`: equivalence with conjugate line sums after row and column reindexing.
- `IsLonesum.submatrix`: hereditary closure of lonesum matrices under arbitrary submatrices.
4. **Decidability, finite enumeration, and `2 × 2` classification**:
- `Decidable` instances for `HasAlternatingTwoByTwo` and `IsLonesum` (without `DecidableEq` on the index types), `Fintype` and `Finite` instances on `{A : Matrix α β ℕ // A.IsLonesum}`, explicit classification on `Fin 2 × Fin 2`, concrete examples, and the exact count `Fintype.card {A : Matrix (Fin 2) (Fin 2) ℕ // A.IsLonesum} = 14`.
5. **Brewbaker's lonesum enumeration formula**:
- `card_isLonesum` and `lonesumCount_eq_sum_stirlingSecond`: exact enumeration of lonesum matrices via pairs of pointed surjections and Stirling numbers of the second kind, together with symmetry, boundary formulas, and small-dimension evaluations.

**Main declarations**

- `Matrix.IsLonesum`, `Matrix.isLonesum_def`, `Matrix.isLonesum_iff`, `Matrix.IsLonesum.isZeroOneValued`, `Matrix.IsLonesum.eq_of_rowSum_colSum`, `Matrix.isLonesum_iff_isZeroOneValued_and_existsUnique`
- `Matrix.HasAlternatingTwoByTwo`, `Matrix.hasAlternatingTwoByTwo_def`, `Matrix.hasAlternatingTwoByTwo_iff_diag`, `Matrix.hasAlternatingTwoByTwo_iff_embedding`
- `Matrix.isLonesum_transpose_iff`, `Matrix.hasAlternatingTwoByTwo_transpose_iff`, `Matrix.isLonesum_submatrix_equiv_iff`, `Matrix.hasAlternatingTwoByTwo_submatrix_equiv_iff`, `Matrix.lonesumTransposeEquiv`, `Matrix.lonesumSubmatrixEquiv`, `Matrix.not_hasAlternatingTwoByTwo_ferrersMatrix`, `Matrix.isLonesum_ferrersMatrix`
- `Matrix.eq_ferrersMatrix_of_antitone_rowSum_not_hasAlternatingTwoByTwo`, `Matrix.isLonesum_iff_not_hasAlternatingTwoByTwo`, `Matrix.IsZeroOneValued.isLonesum_iff`, `Matrix.isLonesum_iff_exists_reindex_conjugateTuple`, `Matrix.IsLonesum.submatrix`
- `Matrix.zeroOneMatrixEquivBool`, `Matrix.lonesumToZeroOneEmb`, `Matrix.lonesumEquivZeroOneSubtype`, `Matrix.card_isZeroOneValued`, `Matrix.card_isLonesum_le`, `Matrix.isLonesum_fin2_iff`, `Matrix.isLonesum_staircase_fin2`, `Matrix.isZeroOneValued_and_not_isLonesum_id_fin2`, `Matrix.isZeroOneValued_and_not_isLonesum_antiDiag_fin2`, `Matrix.card_isLonesum_fin2`
- `Matrix.card_isLonesum`, `Matrix.lonesumCount`, `Matrix.lonesumCount_def`, `Matrix.lonesumCount_eq_sum_stirlingSecond`, `Matrix.lonesumCount_comm`, `Matrix.lonesumCount_zero_left`, `Matrix.lonesumCount_zero_right`, `Matrix.lonesumCount_one_left`, `Matrix.lonesumCount_two_two`, `Matrix.lonesumCount_three_three`

**Literature-linked results**

- *theorem, close match* — Equivalence between lonesum matrices, absence of alternating 2x2 submatrices, and row/column permutations of Ferrers matrices, together with closed-form enumeration via squared factorials and Stirling numbers of the second kind. (50 declarations; Ryser 1957; Brualdi 1980; Spinrad 1995; Quaintance & Gould 2015)

**Sources**: [Ryser 1957](https://doi.org/10.4153/cjm-1957-044-3), *Combinatorial Properties of Matrices of Zeros and Ones*; [Brualdi 1980](https://doi.org/10.1016/0024-3795(80)90105-6), *Matrices of zeros and ones with fixed row and column sum vectors*; [Spinrad 1995](https://doi.org/10.1137/s0895480191197210), *Nonredundant 1's in Gamma-free matrices*; [Quaintance & Gould 2015](https://doi.org/10.1142/9821), *Combinatorial Identities for Stirling Numbers*; [Brualdi 2006](https://doi.org/10.1017/cbo9780511721182), *Combinatorial Matrix Classes*; [Ryser 1963](https://doi.org/10.5948/upo9781614440147), *Combinatorial Mathematics*


### Constructive Gale--Ryser Theorem

`PaperLib.Combinatorics.GaleRyser.Realization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GaleRyser/Realization.lean) · 20 public theorems · 3 definitions · 616 lines

Flags: 1 formalization caveat

This module proves the Gale--Ryser theorem characterizing the row-sum and column-sum vectors of `{0, 1}`-valued matrices over `ℕ`, via the constructive column-by-column greedy algorithm with rightmost tie-breaking:

1. **Single-column greedy step (`Matrix.galeRyserStep`)**: given an antitone row-sum vector `r : Fin m → ℕ` and a target column sum `d ≤ m`, places `d` ones in the largest rows with rightmost tie-breaking inside the threshold plateau, preserving antitonicity of the residual row-sum vector and maintaining the conjugate-partition majorization invariant.
2. **Constructive realization (`Matrix.galeRyserMatrixAntitone`, `Matrix.galeRyserMatrix`)**: explicit recursive construction of a `{0, 1}`-valued `m × n` matrix realizing any feasible pair `(r, c)`, with `O(m · n)` arithmetic steps across `n` columns.
3. **Gale--Ryser characterization**: general unsorted (`exists_isZeroOneValued_rowSum_colSum_iff`), antitone (`exists_isZeroOneValued_antitone_iff`), monotone line-sum (`exists_monotoneLineSum_isZeroOneValued_iff`), and real-majorization bridge (`exists_isZeroOneValued_rowSum_colSum_iff_real_majorizedBy`).
4. **Concrete witnesses**: realizable `(2, 2, 1)` / `(2, 2, 1)` and sharp non-realizable `(3, 2, 0)` / `(3, 1, 1)` witnesses on `Fin 3 × Fin 3`.

**Main declarations**

- `Matrix.galeRyserStep`, `Matrix.galeRyserMatrixAntitone`, `Matrix.galeRyserMatrix`
- `Matrix.isZeroOneValued_galeRyserMatrixAntitone`, `Matrix.rowSum_galeRyserMatrixAntitone`, `Matrix.colSum_galeRyserMatrixAntitone`
- `Matrix.isZeroOneValued_galeRyserMatrix`, `Matrix.rowSum_galeRyserMatrix`, `Matrix.colSum_galeRyserMatrix`
- `Matrix.exists_isZeroOneValued_rowSum_colSum_iff`, `Matrix.exists_isZeroOneValued_antitone_iff`, `Matrix.exists_monotoneLineSum_isZeroOneValued_iff`, `Matrix.exists_isZeroOneValued_rowSum_colSum_iff_real_majorizedBy`
- `Matrix.exists_galeRyser_realizable_fin3`, `Matrix.exists_galeRyser_nonrealizable_fin3`

**Literature-linked results**

- *theorem, close match* — Constructive Gale-Ryser theorem characterizing existence of (0,1)-matrices with prescribed row and column sums by majorization against the Ferrers conjugate tuple. (20 declarations; Gale 1957; Ryser 1957; Krause 1996; Brualdi 1980)

**Sources**: [Gale 1957](https://doi.org/10.2140/pjm.1957.7.1073), *A theorem on flows in networks*; [Ryser 1957](https://doi.org/10.4153/cjm-1957-044-3), *Combinatorial Properties of Matrices of Zeros and Ones*; [Krause 1996](https://doi.org/10.1080/00029890.1996.12004747), *A Simple Proof of the Gale-Ryser Theorem*; [Brualdi 1980](https://doi.org/10.1016/0024-3795(80)90105-6), *Matrices of zeros and ones with fixed row and column sum vectors*; [Brualdi 2006](https://doi.org/10.1017/cbo9780511721182), *Combinatorial Matrix Classes*; [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*


### Switching Matrices, Linear Independence, and Ryser's Theorem

`PaperLib.Combinatorics.GaleRyser.Switching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GaleRyser/Switching.lean) · 101 public theorems · 14 definitions · 1,426 lines

Flags: 1 formalization caveat

Reusable switching-matrix, linear-algebraic, and checkerboard-interchange infrastructure for `{0, 1}`-valued matrices with prescribed row and column sums:

1. **Switching matrices and telescoping (`Matrix.switchingMatrix`, `Matrix.unitarySwitchingMatrix`, `Matrix.symmSwitchingMatrix`)**: rank-one factorization, zero line sums, transpose/swap symmetries, telescoping into unitary switching matrices, and the quadratic-form identity for symmetric switching matrices.
2. **2D prefix sums and basis of zero-sum matrices (`Matrix.prefixSum2D`, `Matrix.extCoeff`, `Matrix.zeroRowColSumSubmodule`, `Matrix.basisZeroRowColSumSubmodule`)**: inversion on sums of unitary switching matrices, zero-padded boundary recurrence, linear independence over any `[Ring R]`, full span and `Module.Basis` for `zeroRowColSumSubmodule p q R`, and rank `(p - 1) * (q - 1)`.
3. **Checkerboards and Ryser's 1957 Switching Theorem (`Matrix.IsPosCheckerboardAt`, `Matrix.IsNegCheckerboardAt`, `Matrix.posSwitch`, `Matrix.negSwitch`, `Matrix.PosSwitchStep`, `Matrix.AdjCheckerboardSwitch`)**: checkerboard switches, weighted-index acyclicity of `PosSwitchStep`, and **Ryser's Switching Theorem (1957)**.
4. **Concrete witnesses**: positive, multi-step, basis, and sharpness witnesses on `Fin 2 × Fin 2` and `Fin 3 × Fin 3`.

**Main declarations**

- `Matrix.switchingMatrix`, `Matrix.switchingMatrix_apply`, `Matrix.rowSum_switchingMatrix`, `Matrix.colSum_switchingMatrix`, `Matrix.switchingMatrix_transpose`, `Matrix.switchingMatrix_swap_rows`, `Matrix.switchingMatrix_swap_cols`, `Matrix.dotProduct_switchingMatrix_mulVec`
- `Matrix.unitarySwitchingMatrix`, `Matrix.unitarySwitchingMatrix_apply`, `Matrix.rowSum_unitarySwitchingMatrix`, `Matrix.colSum_unitarySwitchingMatrix`, `Matrix.switchingMatrix_eq_sum_unitarySwitchingMatrix`
- `Matrix.symmSwitchingMatrix`, `Matrix.isSymm_symmSwitchingMatrix`, `Matrix.diag_symmSwitchingMatrix`, `Matrix.rowSum_symmSwitchingMatrix`, `Matrix.dotProduct_symmSwitchingMatrix_mulVec`
- `Matrix.prefixSum2D`, `Matrix.extCoeff`, `Matrix.zeroRowColSumSubmodule`, `Matrix.prefixSum2D_unitarySwitchingMatrix`, `Matrix.prefixSum2D_sum_unitarySwitchingMatrix`, `Matrix.eq_boundary_diff_of_eq_sum_unitarySwitchingMatrix`, `Matrix.sum_prefixSum2D_smul_unitarySwitchingMatrix`, `Matrix.linearIndependent_unitarySwitchingMatrix`, `Matrix.span_unitarySwitchingMatrix_eq_zeroRowColSumSubmodule`, `Matrix.basisZeroRowColSumSubmodule`, `Matrix.finrank_zeroRowColSumSubmodule`
- `Matrix.IsPosCheckerboardAt`, `Matrix.IsNegCheckerboardAt`, `Matrix.posSwitch`, `Matrix.negSwitch`, `Matrix.PosSwitchStep`, `Matrix.AdjCheckerboardSwitch`, `Matrix.adjCheckerboardSwitch_symm`, `Matrix.PosSwitchStep.indexSum_lt`, `Matrix.PosSwitchStep.irrefl_transGen`, `Matrix.reflTransGen_adjCheckerboardSwitch_of_rowSum_eq_colSum_eq`, `Matrix.reflTransGen_adjCheckerboardSwitch_iff_rowSum_eq_colSum_eq`
- `Matrix.exists_posSwitchStep_fin2`, `Matrix.exists_twoStep_posSwitch_not_adj_fin3`, `Matrix.exists_not_reflTransGen_adjCheckerboardSwitch_fin2`, `Matrix.exists_prefixSum2D_basis_witness_fin3`

**Literature-linked results**

- *theorem, close match* — Basis and dimension (p - 1)(q - 1) of the zero-marginal matrix space spanned by unitary switchings, well-founded termination of positive switches, and Ryser checkerboard-switch connectivity. (101 declarations; Ryser 1957; Brualdi 1980; Anstee 1982)

**Sources**: [Ryser 1957](https://doi.org/10.4153/cjm-1957-044-3), *Combinatorial Properties of Matrices of Zeros and Ones*; [Brualdi 1980](https://doi.org/10.1016/0024-3795(80)90105-6), *Matrices of zeros and ones with fixed row and column sum vectors*; [Anstee 1982](https://doi.org/10.4153/cjm-1982-029-3), *Properties of a Class of (0,1)-Matrices Covering a given Matrix*; [Brualdi 2006](https://doi.org/10.1017/cbo9780511721182), *Combinatorial Matrix Classes*; [Ryser 1963](https://doi.org/10.5948/upo9781614440147), *Combinatorial Mathematics*


