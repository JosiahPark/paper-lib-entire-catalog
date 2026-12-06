# Alternating Sign Matrix

Area `PaperLib.Combinatorics.AlternatingSignMatrix` of DeepMind's PaperLib: 12 modules, 488 public theorems, 185 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 86 | Alternating Sign Matrices |
| `CrossYangBaxter` | 47 | Yang-Baxter Equations and Row/Column Swaps for the Six-Vertex Model |
| `DoubleStaircase` | 49 | Eisenstein Rings and Double-Staircase Schur Polynomials |
| `Enumeration` | 8 | Kuperberg–Okada–Stroganov Partition Function Identity and ASM Enumeration |
| `MonotoneTriangle` | 61 | Monotone Triangles and the Alternating Sign Matrix Bijection |
| `OkadaPinching` | 3 | Okada–Stroganov Pinching Identity and All-Ones Hook–Content Evaluation |
| `Partial` | 83 | Partial Alternating Sign Matrices, Polytopes, and Grid Sum-Labelings |
| `Polytope` | 57 | The Alternating Sign Matrix Polytope |
| `SixVertex` | 37 | Inhomogeneous Six-Vertex Model and Boundary Pinching for Alternating Sign Matrices |
| `SixVertexLattice` | 43 | The Six-Vertex Lattice Model |
| `TrainArgument` | 4 | Horizontal and Vertical Train Arguments for the Six-Vertex Model |
| `YangBaxter` | 10 | Column Yang–Baxter Symmetry and Homogeneous Six-Vertex Evaluation |

### Alternating Sign Matrices

`PaperLib.Combinatorics.AlternatingSignMatrix.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AlternatingSignMatrix/Basic.lean) · 86 public theorems · 16 definitions · 1,032 lines

This module develops the foundational combinatorial and algebraic theory of **alternating sign matrices** (ASMs) of order `n`, introduced by Mills, Robbins, and Rumsey (1983).

**Main declarations**

- `List.IsAlternatingOneList`: inductive predicate for `{-1, 1}`-lists of the form `[1]`, `[1, -1, 1]`, `[1, -1, 1, -1, 1]`, ..., together with `List.isAlternatingOneList_iff_explicit` and `List.isAlternatingOneList_filter_iff`.
- `Matrix.IsAlternatingSign`: predicate on `Matrix (Fin n) (Fin n) ℤ` characterizing alternating sign matrices via entry bounds, `{0, 1}` partial row/column sums, and unit full row/column sums, together with `Matrix.isAlternatingSign_iff_nonzero_lists` and `Matrix.isAlternatingSign_iff_explicit_nonzero` proving equivalence with the alternating nonzero-entry characterization along every row and column.
- `AlternatingSignMatrix`: bundled structure of `n × n` alternating sign matrices with `@[ext]`, function and matrix coercions, `DecidableEq`, and `Fintype`.
- `AlternatingSignMatrix.transpose`, `AlternatingSignMatrix.reflectRows`, `AlternatingSignMatrix.reflectCols`, `AlternatingSignMatrix.rotate180`, and `AlternatingSignMatrix.ofPerm`: dihedral symmetries and injective embedding of permutation matrices (`AlternatingSignMatrix.isPermMatrix_iff_negOneCount_eq_zero`).
- `AlternatingSignMatrix.oneCount`, `AlternatingSignMatrix.negOneCount`, `AlternatingSignMatrix.oneCount_eq_add_negOneCount`, boundary nonnegativity (`first_row_eq_zero_or_one`, `last_row_eq_zero_or_one`, `first_col_eq_zero_or_one`, `last_col_eq_zero_or_one`, `corner_eq_zero_or_one`), and exact enumerations and concrete witnesses for `n = 0, 1, 2, 3` (`card_zero`, `card_one`, `card_two`, `card_three`, `centerASM3`).

**Sources**: [Bressoud 1999](https://doi.org/10.1017/cbo9780511613449), *Proofs and Confirmations*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Mills, Robbins & Rumsey 1983](https://doi.org/10.1016/0097-3165(83)90068-7), *Alternating sign matrices and descending plane partitions*; [Okada 2006](https://doi.org/10.1007/s10801-006-6028-3), *Enumeration of symmetry classes of alternating sign matrices and characters of classical groups*; [Striker 2009](https://doi.org/10.37236/130), *The Alternating Sign Matrix Polytope*


### Yang-Baxter Equations and Row/Column Swaps for the Six-Vertex Model

`PaperLib.Combinatorics.AlternatingSignMatrix.CrossYangBaxter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AlternatingSignMatrix/CrossYangBaxter.lean) · 47 public theorems · 21 definitions · 534 lines

This module develops the horizontal and vertical cross-vertex configurations, cross-vertex Boltzmann weights, zero-extended boundary evaluations, Yang-Baxter integrability equations, and row/column transposition combinators for the six-vertex lattice model, following Baxter (*Exactly Solved Models in Statistical Mechanics*, 1982) and Brubaker, Bump, and Friedberg (*Schur polynomials and the Yang-Baxter equation*, *Comm. Math. Phys.* 308 (2011), 281–301).

**Main declarations**

- `Combinatorics.SixVertex.HCrossVertexType` and `Combinatorics.SixVertex.VCrossVertexType`: the six ice-rule-admissible horizontal and vertical cross-vertex configurations, their edge encodings `edges`, partial inverse lookups `hCrossVertexTypeOfEdges` / `vCrossVertexTypeOfEdges`, and conservation equivalences.
- `Combinatorics.SixVertex.HCrossWeights` and `Combinatorics.SixVertex.VCrossWeights`: spectral-parameter-dependent Boltzmann weights for horizontal and vertical cross vertices, together with `eval` and zero-extended `evalOpt` evaluation helpers.
- `Combinatorics.SixVertex.HorizontalYangBaxter` and `Combinatorics.SixVertex.VerticalYangBaxter`: the horizontal and vertical Yang-Baxter integrability equations relating cross vertices to adjacent rows or columns of square lattice vertices.
- `Combinatorics.SixVertex.swapRows`, `Combinatorics.SixVertex.setTwoRows`, `Combinatorics.SixVertex.swapCols`, and `Combinatorics.SixVertex.setTwoCols`: row and column transposition combinators on spectral parameters and boundary conditions.

**Sources**: [Bressoud 1999](https://doi.org/10.1017/cbo9780511613449), *Proofs and Confirmations*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Brubaker, Bump & Friedberg 2011](https://doi.org/10.1007/s00220-011-1345-3), *Schur Polynomials and The Yang-Baxter Equation*; [Behrend, Di Francesco & Zinn-Justin 2011](https://doi.org/10.1016/j.jcta.2011.09.004), *On the weighted enumeration of alternating sign matrices and descending plane partitions*


### Eisenstein Rings and Double-Staircase Schur Polynomials

`PaperLib.Combinatorics.AlternatingSignMatrix.DoubleStaircase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AlternatingSignMatrix/DoubleStaircase.lean) · 49 public theorems · 10 definitions · 742 lines

This module develops the cyclotomic ring infrastructure and symmetric-function foundations for the **double-staircase Young diagram** $\delta_n = (n-1, n-1, \dots, 1, 1, 0, 0)$ of order $n$ (`AlternatingSignMatrix.doubleStaircase`) and its evaluated $2n$-variable Schur polynomial `AlternatingSignMatrix.doubleStaircaseEval`:

1. **Eisenstein integers $\mathbb{Z}[\omega]$ and Eisenstein rationals $\mathbb{Q}(\omega)$**: `AlternatingSignMatrix.EisensteinInt` (`QuadraticAlgebra ℤ (-1) (-1)`) with integral-domain structure and universal ring homomorphism `AlternatingSignMatrix.eisensteinLift` to any commutative ring containing a root of $X^2 + X + 1 = 0$, together with the field `AlternatingSignMatrix.EisensteinRat` (`QuadraticAlgebra ℚ (-1) (-1)`), primitive cube root `AlternatingSignMatrix.eisensteinOmega`, and cyclotomic/nonvanishing identities.
2. **Double-staircase Young diagram $\delta_n$**: `AlternatingSignMatrix.doubleStaircase`, row lengths, column-zero bound, cell count $n(n - 1)$, explicit parity formulas for its $2n$ beta-numbers (`betaNumber_doubleStaircase_even`, `betaNumber_doubleStaircase_odd`), and inductive beta-number shift relations (`betaNumber_doubleStaircase_succ_lt`, `betaNumber_doubleStaircase_succ_add_two`).
3. **Evaluated double-staircase Schur polynomial**: `AlternatingSignMatrix.doubleStaircaseVars`, `AlternatingSignMatrix.doubleStaircaseEval`, bounded semistandard tableau expansion (`doubleStaircaseEval_eq_sum_boundedSSYT`), Vandermonde/bialternant determinant formulation (`vandermondeDet`, `eval_diagramSchurPoly_mul_vandermondeDet`, `doubleStaircaseEval_mul_vandermondeDet`), base cases $n = 0, 1$, functoriality (`map_doubleStaircaseEval`), separate permutation symmetry (`doubleStaircaseEval_perm`, `doubleStaircaseEval_perm_left`, `doubleStaircaseEval_perm_right`), and univariate polynomial degree bounds (`exists_poly_doubleStaircaseEval_succ`, `exists_poly_doubleStaircaseEval_update_right`).

**Main declarations**

- `AlternatingSignMatrix.EisensteinInt`, `AlternatingSignMatrix.eisensteinOmegaInt`, `AlternatingSignMatrix.eisensteinOmegaInt_sq_add_add_one`, `AlternatingSignMatrix.eisensteinLift`, `AlternatingSignMatrix.EisensteinRat`, `AlternatingSignMatrix.eisensteinOmega`, `AlternatingSignMatrix.eisensteinOmega_sq_add_add_one`, `AlternatingSignMatrix.eisensteinOmega_cube`, `AlternatingSignMatrix.eisensteinOmega_ne_zero`, `AlternatingSignMatrix.eisensteinOmega_ne_one`, `AlternatingSignMatrix.eisensteinOmega_sub_sq_ne_zero`, `AlternatingSignMatrix.neg_eisensteinOmega_sq_ne_zero`, `AlternatingSignMatrix.eisensteinLift_eisensteinOmega_injective`.
- `AlternatingSignMatrix.doubleStaircase`, `AlternatingSignMatrix.doubleStaircase_def`, `AlternatingSignMatrix.doubleStaircase_zero`, `AlternatingSignMatrix.doubleStaircase_one`, `AlternatingSignMatrix.rowLen_doubleStaircase_lt`, `AlternatingSignMatrix.rowLen_doubleStaircase_ge`, `AlternatingSignMatrix.colLen_zero_doubleStaircase_le`, `AlternatingSignMatrix.card_doubleStaircase`, `AlternatingSignMatrix.betaNumber_doubleStaircase_even`, `AlternatingSignMatrix.betaNumber_doubleStaircase_odd`, `AlternatingSignMatrix.betaNumber_doubleStaircase_succ_lt`, `AlternatingSignMatrix.betaNumber_doubleStaircase_succ_add_two`.
- `AlternatingSignMatrix.doubleStaircaseVars`, `AlternatingSignMatrix.doubleStaircaseEval`, `AlternatingSignMatrix.doubleStaircaseEval_eq_sum_boundedSSYT`, `AlternatingSignMatrix.vandermondeDet`, `AlternatingSignMatrix.eval_diagramSchurPoly_mul_vandermondeDet`, `AlternatingSignMatrix.doubleStaircaseEval_mul_vandermondeDet`, `AlternatingSignMatrix.doubleStaircaseEval_zero`, `AlternatingSignMatrix.doubleStaircaseEval_one`, `AlternatingSignMatrix.map_doubleStaircaseEval`, `AlternatingSignMatrix.doubleStaircaseEval_perm`, `AlternatingSignMatrix.doubleStaircaseEval_perm_left`, `AlternatingSignMatrix.doubleStaircaseEval_perm_right`, `AlternatingSignMatrix.exists_poly_doubleStaircaseEval_succ`, `AlternatingSignMatrix.exists_poly_doubleStaircaseEval_update_right`.

**Sources**: [Bressoud 1999](https://doi.org/10.1017/cbo9780511613449), *Proofs and Confirmations*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Okada 2006](https://doi.org/10.1007/s10801-006-6028-3), *Enumeration of symmetry classes of alternating sign matrices and characters of classical groups*; [Brubaker, Bump & Friedberg 2011](https://doi.org/10.1007/s00220-011-1345-3), *Schur Polynomials and The Yang-Baxter Equation*


### Kuperberg–Okada–Stroganov Partition Function Identity and ASM Enumeration

`PaperLib.Combinatorics.AlternatingSignMatrix.Enumeration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AlternatingSignMatrix/Enumeration.lean) · 8 public theorems · 0 definitions · 470 lines

This module completes the six-vertex / double-staircase Schur proof of the **Alternating Sign Matrix Enumeration Theorem** (Zeilberger 1996, Kuperberg 1996, Okada 2006, Stroganov 2006) in standard Lean axioms for all orders `n : ℕ`.

**Main declarations**

- `AlternatingSignMatrix.sixVertexPartitionFn_eq_doubleStaircaseEval`: universal Kuperberg–Okada six-vertex / double-staircase Schur identity over any commutative ring `R` with `ω ^ 2 + ω + 1 = 0`.
- `AlternatingSignMatrix.card_mul_prod_factorial`: cleared-denominator Zeilberger–Kuperberg alternating sign matrix enumeration formula for all `n : ℕ`.
- `AlternatingSignMatrix.prod_factorial_dvd_prod_factorial`, `AlternatingSignMatrix.card_eq_prod_factorial_nat_div`, and `AlternatingSignMatrix.card_eq_prod_factorial_div`: exact divisibility in `ℕ` and rational product formula `∏_{i=0}^{n-1} (3i+1)! / (n+i)!` for `Fintype.card (AlternatingSignMatrix n)`.
- `AlternatingSignMatrix.card_four`, `AlternatingSignMatrix.card_five`, and `AlternatingSignMatrix.exists_ring_not_sixVertexPartitionFn_eq_doubleStaircaseEval`: non-trivial intended-domain evaluations (`n = 4, 5`) and hypothesis-sharpness counterexample showing the cube-root condition `ω ^ 2 + ω + 1 = 0` cannot be omitted.

**Sources**: [Bressoud 1999](https://doi.org/10.1017/cbo9780511613449), *Proofs and Confirmations*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Mills, Robbins & Rumsey 1983](https://doi.org/10.1016/0097-3165(83)90068-7), *Alternating sign matrices and descending plane partitions*; [Okada 2006](https://doi.org/10.1007/s10801-006-6028-3), *Enumeration of symmetry classes of alternating sign matrices and characters of classical groups*; [Behrend, Di Francesco & Zinn-Justin 2011](https://doi.org/10.1016/j.jcta.2011.09.004), *On the weighted enumeration of alternating sign matrices and descending plane partitions*


### Monotone Triangles and the Alternating Sign Matrix Bijection

`PaperLib.Combinatorics.AlternatingSignMatrix.MonotoneTriangle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AlternatingSignMatrix/MonotoneTriangle.lean) · 61 public theorems · 27 definitions · 1,247 lines

Flags: 2 formalization caveats

This module formalizes **monotone triangles** (also called strict Gelfand–Tsetlin patterns), their canonical explicit bijection with alternating sign matrices (`AlternatingSignMatrix.equivMonotoneTriangle`), and the entry-classification statistics (special, left-leaning, right-leaning entries and row difference weights) governing weighted monotone-triangle enumerations and determinantal formulas.

**Main declarations**

- `MonotoneTriangle`: structure of monotone triangles of order `n` with `@[ext]`, `CoeFun`, `DecidableEq`, strict row monotonicity (`strictMono_row`), and diagonal bounds.
- `MonotoneTriangle.bottomRow`, `MonotoneTriangleWithBottom`: bottom-row accessor (`StrictMono`) and subtype of monotone triangles with prescribed bottom row `k : Fin n → ℤ`, equipped with entry interval bounds (`bottomRow_zero_le`, `le_bottomRow_last`) and canonical `Fintype` instance.
- `AlternatingSignMatrix.toMonotoneTriangle`, `MonotoneTriangle.toAlternatingSignMatrix`, `AlternatingSignMatrix.equivMonotoneTriangle`: explicit, `Classical.choose`-free bijection between `AlternatingSignMatrix n` and `{M : MonotoneTriangle n // ∀ j, M.bottomRow j = j + 1}` induced by `{0, 1}` partial column sums.
- `MonotoneTriangle.IsSpecial`, `MonotoneTriangle.IsLeftLeaning`, `MonotoneTriangle.IsRightLeaning`: classification of non-bottom entries (`i + 1 < n`, `j ≤ i`), together with `MonotoneTriangle.isLeftLeaning_or_isSpecial_or_isRightLeaning` and pairwise disjointness.
- `MonotoneTriangle.specialCountRow`, `MonotoneTriangle.leftLeanCountRow`, `MonotoneTriangle.rightLeanCountRow`, `MonotoneTriangle.specialCount`, `MonotoneTriangle.leftLeanCount`, `MonotoneTriangle.rightLeanCount`, and `MonotoneTriangle.rowDiffWeight`: row and total classification counts (vanishing for `n - 1 ≤ i`, with shifted `0`-row accessors realizing the `s_0 = l_0 = r_0 = 0` convention) and the row difference statistic `d_{i+1}(M)`, culminating in `AlternatingSignMatrix.specialCount_toMonotoneTriangle` (`M.specialCount = A.negOneCount`).

**Sources**: [Bressoud 1999](https://doi.org/10.1017/cbo9780511613449), *Proofs and Confirmations*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Mills, Robbins & Rumsey 1983](https://doi.org/10.1016/0097-3165(83)90068-7), *Alternating sign matrices and descending plane partitions*; [Behrend, Di Francesco & Zinn-Justin 2011](https://doi.org/10.1016/j.jcta.2011.09.004), *On the weighted enumeration of alternating sign matrices and descending plane partitions*; [Okada 2006](https://doi.org/10.1007/s10801-006-6028-3), *Enumeration of symmetry classes of alternating sign matrices and characters of classical groups*


### Okada–Stroganov Pinching Identity and All-Ones Hook–Content Evaluation

`PaperLib.Combinatorics.AlternatingSignMatrix.OkadaPinching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AlternatingSignMatrix/OkadaPinching.lean) · 3 public theorems · 14 definitions · 858 lines

This module establishes the two main symmetric-function identities on the double-staircase Young diagram $\delta_n = (n-1, n-1, \dots, 1, 1, 0, 0)$ (`AlternatingSignMatrix.doubleStaircase`) driving the Kuperberg–Okada–Stroganov proof of alternating sign matrix enumeration:

1. **Okada–Stroganov specialization/pinching identity** (`AlternatingSignMatrix.doubleStaircaseEval_pinch`): over any commutative ring `R` equipped with a root `ω : R` of `ω ^ 2 + ω + 1 = 0`, specializing the first variable to `ω ^ 2 * v₀` against the first column variable `v₀` factors `doubleStaircaseEval (n + 1)` into `(-ω) ^ n * (∏ j, (ω * v₀ - v j)) * (∏ i, (ω ^ 2 * u i - v₀)) * doubleStaircaseEval n u v`. The proof works first in the universal polynomial integral domain `MvPolynomial (Option (Fin (2 * n))) EisensteinInt` via column reduction of Jacobi's bialternant determinant (`eval_diagramSchurPoly_mul_vandermondeDet`) and cancellation of the nonzero Vandermonde determinant, then specializes via `eisensteinLift` to arbitrary `(R, ω)`.
2. **All-ones hook–content evaluation** (`AlternatingSignMatrix.card_boundedSSYT_doubleStaircase_mul_prod_factorial`, `AlternatingSignMatrix.doubleStaircaseEval_ones`): combining Stanley's hook–content formula for bounded semistandard Young tableaux with the Frobenius beta-number identity for hook-length products yields `doubleStaircaseEval n 1 1 * ∏_{i=0}^{n-1} (n + i)! = 3 ^ n.choose 2 * ∏_{i=0}^{n-1} (3i + 1)!` over every commutative semiring `R`.

**Main declarations**

- `AlternatingSignMatrix.doubleStaircaseEval_pinch`: Okada–Stroganov pinching identity for `doubleStaircaseEval (n + 1)` at `u₀ = ω ^ 2 * v₀` over any commutative ring with `ω ^ 2 + ω + 1 = 0`.
- `AlternatingSignMatrix.card_boundedSSYT_doubleStaircase_mul_prod_factorial`: cleared-factorial count of bounded semistandard Young tableaux of shape `doubleStaircase n` with entries in `Fin (2 * n)`.
- `AlternatingSignMatrix.doubleStaircaseEval_ones`: all-ones specialization of `doubleStaircaseEval n` over any commutative semiring `R`.

**Sources**: [Bressoud 1999](https://doi.org/10.1017/cbo9780511613449), *Proofs and Confirmations*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Okada 2006](https://doi.org/10.1007/s10801-006-6028-3), *Enumeration of symmetry classes of alternating sign matrices and characters of classical groups*; [Brubaker, Bump & Friedberg 2011](https://doi.org/10.1007/s00220-011-1345-3), *Schur Polynomials and The Yang-Baxter Equation*


### Partial Alternating Sign Matrices, Polytopes, and Grid Sum-Labelings

`PaperLib.Combinatorics.AlternatingSignMatrix.Partial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AlternatingSignMatrix/Partial.lean) · 83 public theorems · 21 definitions · 1,039 lines

This module develops the combinatorial and polyhedral foundations of **partial alternating sign matrices** (PASMs), the **partial alternating sign matrix polytope** $\mathrm{PASM}(m, n)$ and **alternating sign matrix polytope** $\mathrm{ASM}(n)$ in $\mathbb{R}^{mn}$ (modeled as `Fin m × Fin n → ℝ`), and the **grid graph** $\Gamma_{(m, n)}$ with **sum-labelings** of Heuer and Striker (2022).

**Main declarations**

- `Matrix.IsPartialAlternatingSign`: predicate on `Matrix (Fin m) (Fin n) ℤ`, with `Matrix.isPartialAlternatingSign_def`, `Matrix.isPartialAlternatingSign_iff`, `Matrix.instDecidableIsPartialAlternatingSign`, `Matrix.IsAlternatingSign.isPartialAlternatingSign`, and `Matrix.isAlternatingSign_iff_isPartialAlternatingSign_and_sums`.
- `PartialAlternatingSignMatrix`: bundled `m × n` partial alternating sign matrices with `@[ext]`, coercions, `DecidableEq`, `Fintype`, `Inhabited`, `zero`, `transpose`, `ofAlternatingSignMatrix`.
- `Matrix.toRealVec`, `Matrix.toIntVec`, `Matrix.pasmPolytope`, `Matrix.asmPolytope`: real vector realization, PASM/ASM polytopes (`Matrix.isPolytope_pasmPolytope`, `Matrix.isPolytope_asmPolytope`, `Matrix.asmPolytope_subset_pasmPolytope`), partial-sum bounds, and unit full-sum identities.
- `GridEdge`, `Matrix.gridPartialSumLabel`, `Matrix.gridPartialSumLabelLinear`, `Matrix.basicSumLabeling`, `Matrix.sumLabelingOfFinset`: edges of $\Gamma_{(m, n)}$, injective partial-sum edge labelings, and finite sum-labelings.
- `Matrix.extremePoints_pasmPolytope`, `Matrix.extremePoints_asmPolytope`: exact vertex characterizations of `pasmPolytope m n` and `asmPolytope n`.
- `Matrix.convexHull_of_sumLabeling_eq`, `Matrix.isFace_pasmPolytope_of_sumLabeling`: slice characterization and face theorem (`Convex.IsFace`) for `{0, 1}`-valued sum-labelings.
- Concrete witnesses: `PartialAlternatingSignMatrix.nonAsmNegOne3`, `Matrix.exists_isPartialAlternatingSign_with_neg_one_not_asm_fin_three`, and `Matrix.exists_not_isPartialAlternatingSign_fin_two`.

**Sources**: [Bressoud 1999](https://doi.org/10.1017/cbo9780511613449), *Proofs and Confirmations*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Heuer & Striker 2022](https://doi.org/10.1137/21m1417958), *Partial Permutation and Alternating Sign Matrix Polytopes*; [Striker 2009](https://doi.org/10.37236/130), *The Alternating Sign Matrix Polytope*; [Mészáros, Morales & Striker 2019](https://doi.org/10.1007/s00454-019-00073-2), *On Flow Polytopes, Order Polytopes, and Certain Faces of the Alternating Sign Matrix Polytope*


### The Alternating Sign Matrix Polytope

`PaperLib.Combinatorics.AlternatingSignMatrix.Polytope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AlternatingSignMatrix/Polytope.lean) · 57 public theorems · 11 definitions · 1,287 lines

This module develops the convex-geometric theory of the **alternating sign matrix polytope** of order `n` (`Matrix.asmMatrixPolytope R n`), established independently by Behrend and Knight (2007) and Striker (2009).

**Main declarations**

- `Matrix.IsASMPolytope`, `Matrix.asmMatrixPolytope`, `Matrix.isASMPolytope_def`, `Matrix.asmMatrixPolytope_def`, `Matrix.mem_asmMatrixPolytope_iff`: H-representation of the alternating sign matrix polytope over general ordered/preordered scalars.
- `Matrix.isASMPolytope_iff_prefix_in_unitInterval`: equivalence between prefix/suffix partial sum nonnegativity and `[0, 1]` prefix partial sum bounds under unit full row and column sums.
- `Matrix.IsASMPolytope.neg_one_le_entry`, `Matrix.IsASMPolytope.entry_le_one`, `Matrix.IsASMPolytope.first_row_nonneg`, `Matrix.IsASMPolytope.last_row_nonneg`, `Matrix.IsASMPolytope.first_col_nonneg`, `Matrix.IsASMPolytope.last_col_nonneg`: entrywise `[-1, 1]` bounds and boundary nonnegativity.
- `Matrix.transpose_mem_asmMatrixPolytope`, `Matrix.submatrix_rev_id_mem_asmMatrixPolytope`, `Matrix.submatrix_id_rev_mem_asmMatrixPolytope`, `Matrix.mem_asmMatrixPolytope_of_mem_doublyStochastic`, `Matrix.doublyStochastic_subset_asmMatrixPolytope`, `Matrix.asmMatrixPolytope_eq_doublyStochastic_of_le_two`, `AlternatingSignMatrix.mapCast`, `AlternatingSignMatrix.toRealMatrix`, `AlternatingSignMatrix.mapCast_mem_asmMatrixPolytope`, `Matrix.convex_asmMatrixPolytope`, `Matrix.isClosed_asmMatrixPolytope`, `Matrix.isCompact_asmMatrixPolytope`: dihedral symmetries, Birkhoff polytope containment, ASM embedding, convexity, and compactness.
- `Matrix.extremePoints_asmMatrixPolytope`: the extreme points of `Matrix.asmMatrixPolytope ℝ n` are the real-cast `n × n` alternating sign matrices (proved via a corner-sum fractional level-set perturbation).
- `Matrix.asmMatrixPolytope_eq_convexHull`, `Matrix.exists_weights_of_mem_asmMatrixPolytope`: V-representation of `Matrix.asmMatrixPolytope ℝ n` as the convex hull of the `n × n` alternating sign matrices.
- `Matrix.doublyStochastic_ssubset_asmMatrixPolytope`, `Matrix.asmMatrixPolytope_eq_doublyStochastic_iff`, `Matrix.uniformThree_mem_asmMatrixPolytope`, `Matrix.nonStochasticInteriorThree`: strict containment for `n ≥ 3` and explicit `3 × 3` interior fractional witnesses.

**Sources**: [Bressoud 1999](https://doi.org/10.1017/cbo9780511613449), *Proofs and Confirmations*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Striker 2009](https://doi.org/10.37236/130), *The Alternating Sign Matrix Polytope*; [Mészáros, Morales & Striker 2019](https://doi.org/10.1007/s00454-019-00073-2), *On Flow Polytopes, Order Polytopes, and Certain Faces of the Alternating Sign Matrix Polytope*; [Mills, Robbins & Rumsey 1983](https://doi.org/10.1016/0097-3165(83)90068-7), *Alternating sign matrices and descending plane partitions*


### Inhomogeneous Six-Vertex Model and Boundary Pinching for Alternating Sign Matrices

`PaperLib.Combinatorics.AlternatingSignMatrix.SixVertex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AlternatingSignMatrix/SixVertex.lean) · 37 public theorems · 12 definitions · 760 lines

This module develops the **inhomogeneous six-vertex lattice model** representation of alternating sign matrices (Kuperberg 1996) with row and column spectral parameters `u v : Fin n → R` over an arbitrary commutative ring `R` equipped with a parameter `ω : R`:

1. **Strict incoming partial sums and Boltzmann weights**: `AlternatingSignMatrix.strictRowSum` and `AlternatingSignMatrix.strictColSum` (`{0, 1}`-valued strict partial sums left of / above cell `(i, j)`), local cell weight `AlternatingSignMatrix.sixVertexCellWeight`, matrix weight `AlternatingSignMatrix.sixVertexWeight`, and inhomogeneous partition function `AlternatingSignMatrix.sixVertexPartitionFn` (`sixVertexPartitionFn_def`, `map_sixVertexPartitionFn`).
2. **Domain-wall spin state-sum equivalence**: `AlternatingSignMatrix.vertexWeight` and `AlternatingSignMatrix.sixVertexPartitionFn_eq_sum_vertexWeight`, identifying `sixVertexPartitionFn n ω u v` with the sum over horizontal and vertical `{0, 1}` edge-spin configurations clamped to `0` on the left/top boundaries and `1` on the right/bottom boundaries.
3. **Top-left univariate degree bound and pinching recursion**: `AlternatingSignMatrix.exists_poly_sixVertexPartitionFn_succ` (showing that `x ↦ sixVertexPartitionFn (n + 1) ω (Fin.cons x u_tail) v` has polynomial degree at most `n`), top-left corner-`1` deletion bijection `AlternatingSignMatrix.cornerOneEquiv`, and the boundary pinching recursion `AlternatingSignMatrix.sixVertexPartitionFn_pinch` at `u₀ = ω ^ 2 * v₀` whenever `ω ^ 2 + ω + 1 = 0`.

**Main declarations**

- `AlternatingSignMatrix.strictRowSum`, `AlternatingSignMatrix.strictColSum`: strict incoming partial row and column sums (`{0, 1}`-valued), with boundary and entry-forced specializations.
- `AlternatingSignMatrix.sixVertexCellWeight`, `AlternatingSignMatrix.sixVertexWeight`, `AlternatingSignMatrix.sixVertexPartitionFn`, `AlternatingSignMatrix.sixVertexPartitionFn_def`, `AlternatingSignMatrix.map_sixVertexPartitionFn`: local Boltzmann weights, matrix weights, and partition function over any commutative ring `R`.
- `AlternatingSignMatrix.vertexWeight`, `AlternatingSignMatrix.sixVertexPartitionFn_eq_sum_vertexWeight`: spin-conserving vertex weight and domain-wall boundary-condition state-sum identity.
- `AlternatingSignMatrix.exists_poly_sixVertexPartitionFn_succ`: univariate polynomial bound of degree at most `n` in the top-row spectral parameter.
- `AlternatingSignMatrix.cornerOneEquiv`, `AlternatingSignMatrix.sixVertexPartitionFn_pinch`: top-left corner-`1` deletion equivalence and boundary pinching recursion under `ω ^ 2 + ω + 1 = 0`.

**Sources**: [Bressoud 1999](https://doi.org/10.1017/cbo9780511613449), *Proofs and Confirmations*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Okada 2006](https://doi.org/10.1007/s10801-006-6028-3), *Enumeration of symmetry classes of alternating sign matrices and characters of classical groups*; [Brubaker, Bump & Friedberg 2011](https://doi.org/10.1007/s00220-011-1345-3), *Schur Polynomials and The Yang-Baxter Equation*; [Behrend, Di Francesco & Zinn-Justin 2011](https://doi.org/10.1016/j.jcta.2011.09.004), *On the weighted enumeration of alternating sign matrices and descending plane partitions*


### The Six-Vertex Lattice Model

`PaperLib.Combinatorics.AlternatingSignMatrix.SixVertexLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AlternatingSignMatrix/SixVertexLattice.lean) · 43 public theorems · 25 definitions · 876 lines

This module develops the combinatorial and algebraic foundations of the **six-vertex model** (ice-type lattice model) on rectangular grids, following Baxter (*Exactly Solved Models in Statistical Mechanics*, 1982) and Kuperberg (*Another proof of the alternating-sign matrix conjecture*, 1996).

**Main declarations**

- `Combinatorics.SixVertex.VertexType`: the six ice-rule vertex configurations `a₁, a₂, b₁, b₂, c₁, c₂`, their boundary edge tuple `VertexType.edges`, the inverse lookup `vertexTypeOfEdges`, round-trip lemmas (`vertexTypeOfEdges_edges`, `edges_of_vertexTypeOfEdges_eq_some`), and the conservation equivalence `isSome_vertexTypeOfEdges_iff`.
- `Combinatorics.SixVertex.Weights`: position-dependent Boltzmann weights over a ring `R`, vertex evaluation `Weights.eval`, and semiring homomorphism pushforward `Weights.map`.
- `Combinatorics.SixVertex.BoundaryCondition`: fixed boolean orientations on the left, right, top, and bottom boundaries of an `n × m` grid.
- `Combinatorics.SixVertex.AdmissibleState`: ice-rule-consistent grid configurations matching a given `BoundaryCondition n m`, equipped with `DecidableEq`, `Fintype`, local vertex lookup `AdmissibleState.vertexAt`, Boltzmann configuration weight `AdmissibleState.weight`, and the partition function `partitionFunction`.
- `Combinatorics.SixVertex.AdmissibleState.row_flow_conservation` and `Combinatorics.SixVertex.AdmissibleState.total_boundary_conservation`: row-by-row and global arrow-flux conservation laws.
- `Combinatorics.SixVertex.dwbcBoundary` and `Combinatorics.SixVertex.dwbcPartitionFunction`: Domain-Wall Boundary Conditions (DWBC) on an `n × n` grid together with exact evaluations for `n = 0, 1, 2, 3` (`dwbcPartitionFunction_zero`, `dwbcPartitionFunction_one`, `dwbcPartitionFunction_two`, `card_admissibleState_dwbc_three`, `dwbcPartitionFunction_three`).

**Sources**: [Bressoud 1999](https://doi.org/10.1017/cbo9780511613449), *Proofs and Confirmations*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Brubaker, Bump & Friedberg 2011](https://doi.org/10.1007/s00220-011-1345-3), *Schur Polynomials and The Yang-Baxter Equation*; [Behrend, Di Francesco & Zinn-Justin 2011](https://doi.org/10.1016/j.jcta.2011.09.004), *On the weighted enumeration of alternating sign matrices and descending plane partitions*


### Horizontal and Vertical Train Arguments for the Six-Vertex Model

`PaperLib.Combinatorics.AlternatingSignMatrix.TrainArgument` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AlternatingSignMatrix/TrainArgument.lean) · 4 public theorems · 13 definitions · 1,302 lines

This module establishes the row-transposition and column-transposition **train arguments** for Yang-Baxter integrable six-vertex lattice models on arbitrary `n × m` rectangular grids, following Baxter (*Exactly Solved Models in Statistical Mechanics*, 1982) and Brubaker, Bump, and Friedberg (*Schur polynomials and the Yang-Baxter equation*, *Comm. Math. Phys.* 308 (2011), 281–301).

**Main declarations**

- `Combinatorics.SixVertex.horizontal_train_argument`: propagating a horizontal cross vertex across all `m` columns of an `n × m` lattice swaps adjacent row spectral parameters `I r₀` and `I r₁` while summing over boundary states at `(r₀, r₁)`.
- `Combinatorics.SixVertex.horizontal_train_argument_emptyLeft`: specialization of `horizontal_train_argument` when the left boundary entries `bc.left r₀` and `bc.left r₁` are both `false`.
- `Combinatorics.SixVertex.vertical_train_argument`: propagating a vertical cross vertex across all `n` rows of an `n × m` lattice swaps adjacent column spectral parameters `J c₀` and `J c₁` while summing over boundary states at `(c₀, c₁)`.
- `Combinatorics.SixVertex.vertical_train_argument_emptyBottom`: specialization of `vertical_train_argument` when the bottom boundary entries `bc.bottom c₀` and `bc.bottom c₁` are both `false`.

**Sources**: [Bressoud 1999](https://doi.org/10.1017/cbo9780511613449), *Proofs and Confirmations*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Brubaker, Bump & Friedberg 2011](https://doi.org/10.1007/s00220-011-1345-3), *Schur Polynomials and The Yang-Baxter Equation*; [Okada 2006](https://doi.org/10.1007/s10801-006-6028-3), *Enumeration of symmetry classes of alternating sign matrices and characters of classical groups*


### Column Yang–Baxter Symmetry and Homogeneous Six-Vertex Evaluation

`PaperLib.Combinatorics.AlternatingSignMatrix.YangBaxter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AlternatingSignMatrix/YangBaxter.lean) · 10 public theorems · 15 definitions · 700 lines

This module establishes the column spectral-parameter symmetry and homogeneous all-ones evaluation for the six-vertex partition function `AlternatingSignMatrix.sixVertexPartitionFn`:

1. **Local Yang–Baxter star–triangle equation and column permutation symmetry**: `AlternatingSignMatrix.colRMatrix` defines the $4 \times 4$ column-intertwining $R$-matrix, `AlternatingSignMatrix.col_yang_baxter` proves the local star–triangle intertwining equation for adjacent columns under `ω ^ 2 + ω + 1 = 0`, vertical telescoping along a two-column transfer strip with domain-wall boundary spins $(0, 0)$ at the top and $(1, 1)$ at the bottom proves adjacent-column commutation up to the linear factor `ω * v₁ - ω ^ 2 * v₂`, and universal polynomial cancellation lifts adjacent swaps to arbitrary permutations `σ : Equiv.Perm (Fin n)` over any integral domain (`AlternatingSignMatrix.sixVertexPartitionFn_perm_right`).
2. **Parity of asymmetric zeros and uniform homogeneous evaluation**: `AlternatingSignMatrix.asymZeroCount` and `AlternatingSignMatrix.symZeroCount` partition the zero entries of an alternating sign matrix according to equality of strict incoming row and column sums; `AlternatingSignMatrix.even_asymZeroCount` proves that `A.asymZeroCount` is always even; and `AlternatingSignMatrix.sixVertexWeight_ones` and `AlternatingSignMatrix.sixVertexPartitionFn_ones` deduce that every `A : AlternatingSignMatrix n` has identical weight `(ω - ω ^ 2) ^ n * 3 ^ n.choose 2 * (-ω ^ 2) ^ n.choose 2` at `u = 1, v = 1` whenever `ω ^ 2 + ω + 1 = 0`.

**Main declarations**

- `AlternatingSignMatrix.colRMatrix`, `AlternatingSignMatrix.colRMatrix_def`, `AlternatingSignMatrix.colRMatrix_zero_zero`, `AlternatingSignMatrix.colRMatrix_one_one`: column-intertwining $R$-matrix and its domain-wall boundary specializations.
- `AlternatingSignMatrix.col_yang_baxter`: local column Yang–Baxter star–triangle identity under `ω ^ 2 + ω + 1 = 0`.
- `AlternatingSignMatrix.sixVertexPartitionFn_perm_right`: full permutation symmetry of `sixVertexPartitionFn n ω u v` in the column parameters `v` over any commutative integral domain with `ω ^ 2 + ω + 1 = 0`.
- `AlternatingSignMatrix.asymZeroCount`, `AlternatingSignMatrix.symZeroCount`, `AlternatingSignMatrix.even_asymZeroCount`: symmetric/asymmetric zero counts and evenness of asymmetric zeros.
- `AlternatingSignMatrix.sixVertexWeight_ones`, `AlternatingSignMatrix.sixVertexPartitionFn_ones`: uniform homogeneous matrix weight and partition function evaluation at `u = 1, v = 1`.

**Sources**: [Bressoud 1999](https://doi.org/10.1017/cbo9780511613449), *Proofs and Confirmations*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Brubaker, Bump & Friedberg 2011](https://doi.org/10.1007/s00220-011-1345-3), *Schur Polynomials and The Yang-Baxter Equation*; [Okada 2006](https://doi.org/10.1007/s10801-006-6028-3), *Enumeration of symmetry classes of alternating sign matrices and characters of classical groups*; [Behrend, Di Francesco & Zinn-Justin 2011](https://doi.org/10.1016/j.jcta.2011.09.004), *On the weighted enumeration of alternating sign matrices and descending plane partitions*


