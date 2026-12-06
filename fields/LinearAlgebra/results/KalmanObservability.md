# Kalman Observability

Area `PaperLib.LinearAlgebra.KalmanObservability` of DeepMind's PaperLib: 2 modules, 80 public theorems, 9 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Decomposition` | 37 | Kalman Controllability, Observability, and Observable Canonical Decomposition |
| `RankSupport` | 43 | Nonzero-Column Support, Full-Rank Factorizations, and Covector Rank Separators |

### Kalman Controllability, Observability, and Observable Canonical Decomposition

`PaperLib.LinearAlgebra.KalmanObservability.Decomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/KalmanObservability/Decomposition.lean) · 37 public theorems · 8 definitions · 689 lines

This module builds on the commutative-ring Kalman reachability and unobservable submodules of `PaperLib.Optimization.Control.Controllability.Basic`, together with `Mathlib.LinearAlgebra.Matrix.Rank` and `TauCeti.LinearAlgebra.Matrix.Rank`, to develop:

- explicit finite-horizon Kalman controllability and observability matrices (`Matrix.controllabilityMatrix`, `Matrix.controllabilityVectorMatrix`, `Matrix.observabilityMatrix`), their subspaces, and ranks over arbitrary commutative rings;
- exact matrix-to-submodule bridges identifying `Matrix.controllabilitySubspace A B` with `Matrix.reachableSubmodule A B` and `Matrix.unobservableSubmodule M G` with the kernel of `Matrix.observabilityMatrix M G` via Cayley--Hamilton truncation;
- rank-nullity identities and full-rank controllability/observability criteria over fields;
- the Kalman observable canonical block decomposition and surjective observable quotient projection over fields; and
- `Fin 2` separation witnesses over `ℚ`.

**Main declarations**

- `Matrix.controllabilityMatrix`, `Matrix.controllabilityVectorMatrix`, `Matrix.controllabilitySubspace`, `Matrix.controllabilityRank`: Kalman controllability matrices, column-space controllability subspace, and controllability rank over any commutative ring, together with the single-input bridge `Matrix.controllabilityMatrix_replicateCol_apply`, `Matrix.controllabilitySubspace_replicateCol_eq_range_controllabilityVectorMatrix`, and `Matrix.controllabilityRank_replicateCol_eq_rank_controllabilityVectorMatrix`.
- `Matrix.observabilityMatrix`, `Matrix.observabilitySubspace`, `Matrix.observabilityRank`: Kalman observability matrix, row-space observability subspace, and observability rank over any commutative ring.
- `Matrix.controllabilitySubspace_eq_reachableSubmodule`, `Matrix.unobservableSubmodule_eq_ker_observabilityMatrix`: Cayley--Hamilton matrix-to-submodule bridges over any commutative ring.
- `Matrix.controllabilityRank_le`, `Matrix.controllabilityRank_eq_card_iff_subspace_eq_top`, `Matrix.controllabilityRank_eq_card_iff_isControllable`, `Matrix.observabilityRank_eq_rank`, `Matrix.observabilityRank_le`, `Matrix.finrank_unobservableSubmodule_add_observabilityRank`, `Matrix.finrank_unobservableSubmodule_eq_sub`, `Matrix.observabilityRank_eq_card_iff_mulVec_injective`, `Matrix.observabilityRank_eq_card_iff_unobservableSubmodule_eq_bot`, `Matrix.observabilityRank_eq_card_iff_isObservable`: rank-nullity and full-rank characterizations over fields.
- `Matrix.kalmanBlockEquiv`, `Matrix.exists_kalman_observable_decomposition`, `Matrix.exists_kalman_observable_projection`: the Kalman observable canonical block decomposition and the induced surjective observable quotient projection over any field.
- `Matrix.exists_observable_fin_two_rat_witness`, `Matrix.exists_partially_unobservable_fin_two_rat_witness`, `Matrix.exists_controllable_fin_two_rat_witness`, `Matrix.exists_uncontrollable_fin_two_rat_witness`: nontrivial separation witnesses on `Fin 2` over `ℚ`.

**Sources**: [Kailath 1980](https://openalex.org/W2798813531), *Linear Systems*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Meyer 2000](https://doi.org/10.1137/1.9780898719512), *Matrix Analysis and Applied Linear Algebra*; [Kalman 1963](https://doi.org/10.1137/0301010), *Mathematical Description of Linear Dynamical Systems*


### Nonzero-Column Support, Full-Rank Factorizations, and Covector Rank Separators

`PaperLib.LinearAlgebra.KalmanObservability.RankSupport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/KalmanObservability/RankSupport.lean) · 43 public theorems · 1 definitions · 544 lines

This module develops column-support rank bounds, full-rank factorization complements, and left-nullspace covector rank separators for finite-column matrices. It builds directly on the rank and exact-factorization theory in `Mathlib.LinearAlgebra.Matrix.Rank` and `TauCeti.LinearAlgebra.Matrix.Rank` without duplicating their declarations.

**Main declarations**

- `Matrix.nonzeroColFinset`: the finset of column indices of a matrix having at least one nonzero entry, together with its membership, cardinality, block-concatenation, reindexing, and multiplication API.
- `Matrix.rank_le_card_of_support_col_subset` and `Matrix.rank_le_card_nonzeroColFinset`: over a commutative semiring with the strong rank condition, the rank of a matrix is bounded above by the number of its nonzero columns.
- `Matrix.nonzeroColFinset_eq_univ_of_rank_eq_card`, `Matrix.card_nonzeroColFinset_eq_of_rank_eq_card`, and `Matrix.exists_ne_zero_of_rank_eq_card`: a full-column-rank matrix has no zero columns.
- `Matrix.rank_fromCols_zero_left` and `Matrix.card_nonzeroColFinset_fromCols_zero_left`: prepending a zero column block preserves both rank and nonzero-column count.
- `Matrix.rank_right_factor_eq`, `Matrix.surjective_mulVec_right_factor_eq`, `Matrix.ker_mulVecLin_right_factor_eq`, `Matrix.rank_mul_eq_left_of_rank_eq_card`, and `Matrix.exists_full_rank_factorization`: full-rank factorization properties complementing `Matrix.exists_eq_mul_fin_rank` and `Matrix.rank_left_factor_eq` over a field.
- `Matrix.exists_vecMul_eq_zero_and_vecMul_ne_zero_of_rank_lt` and `Matrix.exists_mulVec_eq_zero_and_mulVec_ne_zero_of_rank_lt`: strict rank inequality between matrices with a shared row (resp. column) index type yields a nonzero separating covector (resp. vector) annihilated by the lower-rank matrix but not by the higher-rank matrix.
- `Matrix.exists_rank_lt_card_nonzeroColFinset_rat`, `Matrix.exists_rank_eq_card_nonzeroColFinset_rat`, `Matrix.exists_partial_nonzeroColFinset_rat`, and `Matrix.exists_covector_rank_separator_witness_rat`: concrete `2 × 2` witnesses over `ℚ`.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Meyer 2000](https://doi.org/10.1137/1.9780898719512), *Matrix Analysis and Applied Linear Algebra*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses: Theory and Applications*


