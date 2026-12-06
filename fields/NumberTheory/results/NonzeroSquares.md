# Nonzero Squares

Area `PaperLib.NumberTheory.NonzeroSquares` of DeepMind's PaperLib: 3 modules, 69 public theorems, 6 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 33 | Sums of Nonzero Squares and $k$-Additive Arithmetic Functions |
| `Dubouis` | 8 | Dubouis's Theorem for Five or More Nonzero Squares |
| `FourSquares` | 28 | Dubouis's Theorem for Four Nonzero Squares |

### Sums of Nonzero Squares and $k$-Additive Arithmetic Functions

`PaperLib.NumberTheory.NonzeroSquares.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NonzeroSquares/Basic.lean) · 33 public theorems · 3 definitions · 322 lines

This module develops foundational predicates and basic arithmetic properties for natural numbers expressible as sums of $m$ nonzero squares (`Nat.IsSumNonzeroSquares` and `Nat.sumNonzeroSquaresSet`) together with restricted $k$-additivity of arithmetic functions on a subset $S \subseteq \mathbb{N}$ (`ArithmeticFunction.IsKAdditiveOn`).

**Main declarations**

- `Nat.IsSumNonzeroSquares`, `Nat.isSumNonzeroSquares_def`, `Nat.isSumNonzeroSquares_iff`, `Nat.IsSumNonzeroSquares.le`, `Nat.IsSumNonzeroSquares.pos`, `Nat.IsSumNonzeroSquares.not_of_lt`, `Nat.isSumNonzeroSquares_zero_iff`, `Nat.isSumNonzeroSquares_one_iff`, `Nat.isSumNonzeroSquares_two_iff`, `Nat.isSumNonzeroSquares_three_iff`, `Nat.isSumNonzeroSquares_four_iff`, `Nat.IsSumNonzeroSquares.add`, `Nat.IsSumNonzeroSquares.succ_add_sq`, `Nat.IsSumNonzeroSquares.sq_add_succ`, `Nat.IsSumNonzeroSquares.mul_sq`, `Nat.isSumNonzeroSquares_two_mul_iff_exists_fin_sum`.
- `Nat.sumNonzeroSquaresSet`, `Nat.sumNonzeroSquaresSet_def`, `Nat.mem_sumNonzeroSquaresSet`, `Nat.isSumNonzeroSquares_two_two`, `Nat.isSumNonzeroSquares_five_two`, `Nat.isSumNonzeroSquares_eight_two`, `Nat.isSumNonzeroSquares_ten_two`, `Nat.isSumNonzeroSquares_thirteen_two`, `Nat.isSumNonzeroSquares_eighteen_two`, `Nat.isSumNonzeroSquares_twenty_two`, `Nat.isSumNonzeroSquares_thirtyTwo_two`, `Nat.not_isSumNonzeroSquares_one_two`, `Nat.not_isSumNonzeroSquares_three_two`.
- `ArithmeticFunction.IsKAdditiveOn`, `ArithmeticFunction.isKAdditiveOn_def`, `ArithmeticFunction.isKAdditiveOn_iff`, `ArithmeticFunction.IsKAdditiveOn.mono`, `ArithmeticFunction.isKAdditiveOn_natId`, `ArithmeticFunction.isKAdditiveOn_castId`, `ArithmeticFunction.isKAdditiveOn_one_of_two_le`.

**Literature-linked results**

- *theorem, close match* — Establishes elementary monotonicity, lower bounds, small witnesses for sums of nonzero squares, and basic properties of k-additive arithmetic functions. (5 declarations; Grosswald 1985; Pall 1933)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Grosswald 1985](https://doi.org/10.1007/978-1-4613-8566-0), *Representations of Integers as Sums of Squares*; [Pall 1933](https://doi.org/10.1080/00029890.1933.11987387), *On Sums of Squares*


### Dubouis's Theorem for Five or More Nonzero Squares

`PaperLib.NumberTheory.NonzeroSquares.Dubouis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NonzeroSquares/Dubouis.lean) · 8 public theorems · 2 definitions · 443 lines

This module defines the higher nonzero-square exceptional sets `Nat.dubouisFiveExceptionalFinset` for $m = 5$ and `Nat.isDubouisHigherExceptional` for $m \ge 6$, proves non-representability of every exceptional integer via the $3a + 8b$ obstruction, establishes **Dubouis's theorem for $m \ge 5$ nonzero squares** by reduction to $m = 4$ and induction, and deduces the sharp representability thresholds $n \ge 20$, $n \ge 22$, and $n \ge 2k + 14$ ($k \ge 3$) for $6$, $8$, and $2k$ nonzero squares as well as $n \ge 34$ for $m = 5$.

**Main declarations**

- `Nat.dubouisFiveExceptionalFinset`, `Nat.dubouisFiveExceptionalFinset_def`, `Nat.mem_dubouisFiveExceptionalFinset_iff`, `Nat.isDubouisHigherExceptional`, `Nat.isDubouisHigherExceptional_def`, `Nat.isDubouisHigherExceptional_iff`, `Nat.not_isDubouisHigherExceptional_of_add_fourteen_le`, `Nat.isDubouisHigherExceptional_succ_iff`, `Nat.isDubouisHigherExceptional_add_thirteen`, `Nat.pos_of_isDubouisHigherExceptional`: the exceptional set $E_5 = \{1, 2, 3, 4, 6, 7, 9, 10, 12, 15, 18, 33\}$ and the general shifted pattern $E_m = \{1, \dots, m - 1\} \cup \{m + 1, m + 2, m + 4, m + 5, m + 7, m + 10, m + 13\}$.
- `Nat.exists_three_mul_add_eight_mul_of_isSumNonzeroSquares`, `Nat.not_isSumNonzeroSquares_of_add_mem_obstruction`, `Nat.not_isSumNonzeroSquares_thirtyThree_five`, `Nat.not_isSumNonzeroSquares_five_of_mem_dubouisFiveExceptionalFinset`, `Nat.not_isSumNonzeroSquares_of_isDubouisHigherExceptional`: the $3a + 8b$ obstruction and non-representability of $E_m$ for all $m \ge 5$.
- `Nat.isSumNonzeroSquares_five_of_not_mem_dubouisFiveExceptionalFinset`, `Nat.isSumNonzeroSquares_five_iff_not_mem`, `Nat.sumNonzeroSquaresSet_five`, `Nat.isSumNonzeroSquares_six_of_not_isDubouisHigherExceptional`, `Nat.isSumNonzeroSquares_of_six_le_of_not_isDubouisHigherExceptional`, `Nat.isSumNonzeroSquares_iff_not_isDubouisHigherExceptional`, `Nat.sumNonzeroSquaresSet_of_six_le`, `Nat.isSumNonzeroSquares_of_six_le_of_add_fourteen_le`: Dubouis's theorem classifying $\mathcal{S}_m = \mathbb{N}_{\ge 1} \setminus E_m$ for $m \ge 5$.
- `Nat.isSumNonzeroSquares_six_of_twenty_le`, `Nat.isSumNonzeroSquares_eight_of_twenty_two_le`, `Nat.isSumNonzeroSquares_two_mul_of_three_le`, `Nat.exists_fin_sum_mem_sumNonzeroSquaresSet_two_of_three_le`, `Nat.isSumNonzeroSquares_five_of_thirtyFour_le`, `Nat.not_isSumNonzeroSquares_nineteen_six`, `Nat.not_isSumNonzeroSquares_twentyOne_eight`, `Nat.not_isSumNonzeroSquares_add_thirteen`, `Nat.isSumNonzeroSquares_thirtyFour_five`: sharp representability thresholds for $6$, $8$, $2k$ ($k \ge 3$), and $5$ nonzero squares.

**Literature-linked results**

- *theorem, exact match* — Proves Dubouis's exact characterization of sums of 5 nonzero squares (all n >= 34 and exact small exceptions) and sums of k >= 6 nonzero squares. (6 declarations; Grosswald 1985; Pall 1933)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Guy 2004](https://doi.org/10.1007/978-0-387-26677-0), *Unsolved Problems in Number Theory*; [Grosswald 1985](https://doi.org/10.1007/978-1-4613-8566-0), *Representations of Integers as Sums of Squares*; [Pall 1933](https://doi.org/10.1080/00029890.1933.11987387), *On Sums of Squares*


### Dubouis's Theorem for Four Nonzero Squares

`PaperLib.NumberTheory.NonzeroSquares.FourSquares` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NonzeroSquares/FourSquares.lean) · 28 public theorems · 1 definitions · 964 lines

This module defines the four-nonzero-square exceptional set `Nat.isDubouisFourExceptional`, establishes $4$-adic descent, representability of $4^r m$ for odd $m$ and $r \ge 1$, and non-representability of every exceptional integer, proves Euler's doubling identity, the quaternion-square identity, and the $(2, 1, 1, 0)$ norm identity to represent $2c^2$ and $6c^2$ for odd $c \ge 3$, and deduces **Dubouis's theorem for four nonzero squares** via the Gauss–Legendre three-square theorem.

**Main declarations**

- `two_mul_sum_four_squares_eq`, `sum_four_squares_sq_eq`, `six_mul_sum_four_squares_eq`: Euler's doubling identity, the quaternion-square norm identity, and the $(2, 1, 1, 0)$ quaternion norm identity over any commutative ring.
- `Nat.isDubouisFourExceptional`, `Nat.isDubouisFourExceptional_def`, `Nat.isDubouisFourExceptional_iff`, `Nat.pos_of_isDubouisFourExceptional`, `Nat.not_isDubouisFourExceptional_zero`, `Nat.isDubouisFourExceptional_one`, `Nat.isDubouisFourExceptional_fortyOne`, `Nat.isDubouisFourExceptional_two_mul_four_pow`, `Nat.isDubouisFourExceptional_six_mul_four_pow`, `Nat.isDubouisFourExceptional_fourteen_mul_four_pow`, `Nat.not_isDubouisFourExceptional_four_mul_of_odd`, `Nat.not_isDubouisFourExceptional_four_pow_mul_of_odd`, `Nat.mod_four_eq_two_mul_four_pow_isDubouisFourExceptional_iff`: the four-nonzero-square exceptional set $\{1, 3, 5, 9, 11, 17, 29, 41\} \cup \{2 \cdot 4^r, 6 \cdot 4^r, 14 \cdot 4^r : r \in \mathbb{N}\}$ and its membership and dyadic criteria.
- `Nat.isSumNonzeroSquares_four_of_eight_dvd`, `Nat.four_pow_mul_isSumNonzeroSquares_four_iff`, `Nat.isSumNonzeroSquares_four_four_pow_mul_of_odd`, `Nat.not_isSumNonzeroSquares_four_of_isDubouisFourExceptional`: $8$-divisibility descent, $4$-adic equivalence for $m \equiv 2 \pmod{4}$, representability of $4^r m$ for odd $m$ and $r \ge 1$, and non-representability of exceptional integers.
- `Nat.isSumNonzeroSquares_four_two_mul_sq_of_odd`, `Nat.isSumNonzeroSquares_four_six_mul_sq_of_odd`: representability of $2c^2$ and $6c^2$ as sums of four nonzero squares for odd $c \ge 3$.
- `Nat.isSumNonzeroSquares_four_of_not_isDubouisFourExceptional`, `Nat.isSumNonzeroSquares_four_iff_not_isDubouisFourExceptional`, `Nat.sumNonzeroSquaresSet_four`, `Nat.not_isSumNonzeroSquares_fortyOne_four`, `Nat.not_isSumNonzeroSquares_two_mul_four_pow_four`, `Nat.isSumNonzeroSquares_fortyThree_four`, `Nat.isSumNonzeroSquares_fortyTwo_four`: Dubouis's theorem for four nonzero squares and concrete sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves the exact characterization of natural numbers representable as sums of four nonzero squares via four-square multiplier identities and 4-adic descent. (7 declarations; Pall 1933; Grosswald 1985)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Pall 1933](https://doi.org/10.1080/00029890.1933.11987387), *On Sums of Squares*; [Grosswald 1985](https://doi.org/10.1007/978-1-4613-8566-0), *Representations of Integers as Sums of Squares*


