# Rook Polynomial

Area `PaperLib.Combinatorics.RookPolynomial` of DeepMind's PaperLib: 1 modules, 46 public theorems, 8 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `RookPolynomial` | 46 | Classical Rook Placements, Expansion Formulas, and Full Chessboards |

### Classical Rook Placements, Expansion Formulas, and Full Chessboards

`PaperLib.Combinatorics.RookPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RookPolynomial.lean) · 46 public theorems · 8 definitions · 675 lines

This module develops the classical enumerative theory of non-attacking rook placements on finite 0-indexed boards `B : Finset (ℕ × ℕ)`, extending `PaperLib.Combinatorics.IsNonAttackingRookPlacement` from `PaperLib.Combinatorics.Enumerative.NonNestingRook.Basic`:

1. **Rook placements, rook numbers, and rook polynomials**: `Combinatorics.rookPlacements`, `Combinatorics.rookNumber`, and `Combinatorics.rookPoly` over any semiring `R`, together with monomial-basis expansion, coefficient extraction, empty/singleton evaluations, and base-change functoriality along semiring homomorphisms.
2. **Single-cell deletion--contraction**: `Combinatorics.deleteCellRowCol` removes the row and column of a cell `c`, yielding the rook-number recurrence `Combinatorics.rookNumber_succ_eq_erase_add_deleteCellRowCol` and the polynomial expansion `Combinatorics.rookPoly_eq_erase_add_X_mul_deleteCellRowCol`.
3. **Full rectangular and square boards**: `Combinatorics.fullRectBoard` and `Combinatorics.fullSquareBoard`, with exact rook numbers $r_k(C_{m, n}) = k!\binom{m}{k}\binom{n}{k}$, $r_k(C_n) = k!\binom{n}{k}^2$, $r_{n - k}(C_n) = \frac{n!}{k!}\binom{n}{k}$ for $k \le n$, and both equivalent polynomial forms of `Combinatorics.rookPoly_fullSquareBoard`.
4. **Remainder boards of full square chessboards**: `Combinatorics.remainderSquareBoard`, identifying `deleteCellRowCol (fullSquareBoard (n + 1)) (n, n) = fullSquareBoard n`, deducing `Combinatorics.rookPoly_fullSquareBoard_succ`, explicit formulas for `Combinatorics.rookNumber_remainderSquareBoard`, and concrete small-board witnesses for $n = 1, 2, 3, 4, 5$.

**Main declarations**

- `Combinatorics.rookPlacements`, `Combinatorics.rookPlacements_def`, `Combinatorics.mem_rookPlacements`, `Combinatorics.rookPlacements_empty`.
- `Combinatorics.rookNumber`, `Combinatorics.rookNumber_def`, `Combinatorics.rookNumber_zero`, `Combinatorics.rookNumber_eq_zero_of_card_lt`.
- `Combinatorics.rookPoly`, `Combinatorics.rookPoly_def`, `Combinatorics.rookPoly_eq_sum_rookNumber`, `Combinatorics.coeff_rookPoly`, `Combinatorics.coeff_rookPoly_zero`, `Combinatorics.rookPoly_empty`, `Combinatorics.rookPoly_singleton`, `Combinatorics.rookPoly_map`.
- `Combinatorics.deleteCellRowCol`, `Combinatorics.deleteCellRowCol_def`, `Combinatorics.mem_deleteCellRowCol`, `Combinatorics.rookNumber_succ_eq_erase_add_deleteCellRowCol`, `Combinatorics.rookPoly_eq_erase_add_X_mul_deleteCellRowCol`.
- `Combinatorics.fullRectBoard`, `Combinatorics.fullSquareBoard`, `Combinatorics.remainderSquareBoard`, `Combinatorics.rookNumber_fullRectBoard`, `Combinatorics.rookNumber_fullSquareBoard`, `Combinatorics.rookNumber_fullSquareBoard_eq_factorial_div`, `Combinatorics.rookPoly_fullRectBoard`, `Combinatorics.rookPoly_fullSquareBoard`, `Combinatorics.rookPoly_fullSquareBoard_eq_sum_div`, `Combinatorics.deleteCellRowCol_fullSquareBoard_succ`, `Combinatorics.rookPoly_fullSquareBoard_succ`, `Combinatorics.rookNumber_remainderSquareBoard_succ`, `Combinatorics.rookNumber_remainderSquareBoard`, `Combinatorics.coeff_rookPoly_remainderSquareBoard`, `Combinatorics.coeff_rookPoly_remainderSquareBoard_succ`.
- Concrete witnesses: `Combinatorics.rookPoly_fullSquareBoard_one` through `Combinatorics.rookPoly_fullSquareBoard_five`, `Combinatorics.rookPoly_remainderSquareBoard_one`, `Combinatorics.rookPoly_remainderSquareBoard_two`, `Combinatorics.rookNumber_fullRectBoard_two_three`.

**Sources**: [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Kaplansky & Riordan 1946](https://doi.org/10.1215/s0012-7094-46-01324-5), *The problem of the rooks and its applications*


