# Weak Abelian

Area `PaperLib.Combinatorics.WeakAbelian` of DeepMind's PaperLib: 1 modules, 32 public theorems, 6 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `WeakAbelian` | 32 | Weak Abelian Equivalence, Weak Abelian Squares, and Collinearity-Free Lattice Walks |

### Weak Abelian Equivalence, Weak Abelian Squares, and Collinearity-Free Lattice Walks

`PaperLib.Combinatorics.WeakAbelian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeakAbelian.lean) · 32 public theorems · 6 definitions · 779 lines

This module develops weak abelian equivalence (`List.WeakAbelianEquiv`) on finite words, weak abelian squares (`List.IsWeakAbelianSquare`), weak-abelian-square-free ("good") right-infinite words (`InfiniteWord.IsWeakAbelianSquareFree`), and the geometric equivalence between weak-abelian-square-freeness over `{0, ..., k - 1}` and avoiding three collinear vertices on the corresponding standard-basis unit-step lattice walk in $\mathbb{N}^k \subset \mathbb{R}^k$ (`InfiniteWord.isWeakAbelianSquareFree_iff_not_collinear`), together with the impossibility of weak-abelian-square-free infinite words over alphabets of size $k < 4$.

**Main declarations**

- **Weak abelian equivalence and weak abelian squares (`List`)**: `List.WeakAbelianEquiv`, `List.weakAbelianEquiv_def`, `List.weakAbelianEquiv_iff_mul`, `List.weakAbelianEquiv_iff_real`, `List.weakAbelianEquiv_iff_abelianVector`, `List.WeakAbelianEquiv.refl`, `List.WeakAbelianEquiv.symm`, `List.WeakAbelianEquiv.trans`, `List.WeakAbelianEquiv.of_perm`, `List.weakAbelianEquiv_map_iff`, `List.IsWeakAbelianSquare`, `List.isWeakAbelianSquare_def`, `List.isWeakAbelianSquare_map_iff`.
- **Weak-abelian-square-free infinite words and lattice walks (`InfiniteWord`)**: `InfiniteWord.IsWeakAbelianSquareFree`, `InfiniteWord.isWeakAbelianSquareFree_def`, `InfiniteWord.isWeakAbelianSquareFree_iff_mul`, `InfiniteWord.isWeakAbelianSquareFree_iff_not_isWeakAbelianSquare`, `InfiniteWord.isWeakAbelianSquareFree_comp_iff`, `InfiniteWord.IsWeakAbelianSquareFree.ne_succ`, `InfiniteWord.unitStepWalk`, `InfiniteWord.unitStepWalk_zero`, `InfiniteWord.unitStepWalk_succ`, `InfiniteWord.sum_unitStepWalk`, `InfiniteWord.unitStepWalk_injective`, `InfiniteWord.unitStepWalk_add_count_infSlice`, `InfiniteWord.unitStepWalkReal`, `InfiniteWord.unitStepWalkReal_injective`, `InfiniteWord.isWeakAbelianSquareFree_iff_not_collinear_ordered`, `InfiniteWord.isWeakAbelianSquareFree_iff_not_collinear`, `InfiniteWord.isWeakAbelianSquareFree_iff_not_collinear_pi`, and `InfiniteWord.not_isWeakAbelianSquareFree_of_lt_four`.

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Pleasants 1970](https://doi.org/10.1017/s0305004100046077), *Non-repetitive sequences*; [Dekking 1979](https://doi.org/10.1016/0097-3165(79)90044-x), *Strongly non-repetitive sequences and progression-free sets*


