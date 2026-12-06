# Qt Catalan

Area `PaperLib.Combinatorics.QtCatalan` of DeepMind's PaperLib: 4 modules, 152 public theorems, 60 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Conjectures` | 6 | Open Symmetry Conjectures for Refined and Partition $q,t$-Catalan Polynomials |
| `Defs` | 68 | Grid Dyck Paths, Area, Bounce, and Classical $q$- and $q,t$-Catalan Polynomials |
| `GarsiaHaglundSymmetry` | 6 | The Garsia–Haglund $q,t$-Symmetry Theorem |
| `KDyckPath` | 72 | $\vec{k}$-Dyck Paths, Xin–Zhang Rank-Tableau Bounce, and Refined $q,t$-Catalan Polynomials |

### Open Symmetry Conjectures for Refined and Partition $q,t$-Catalan Polynomials

`PaperLib.Combinatorics.QtCatalan.Conjectures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/QtCatalan/Conjectures.lean) · 6 public theorems · 2 definitions · 113 lines

Flags: states conjecture(s)

This module defines canonical `Prop` predicates for the two central open $q,t$-symmetry conjectures on Xin and Zhang's refined and partition-indexed $q,t$-Catalan polynomials, following the standard open-conjecture pattern (strictly `Prop` definitions under standard Lean axioms, equipped with `_def` and `@[simp, grind =] _iff` characterizations and conditional evaluation-symmetry eliminators):

- **Hook-step refined symmetry (`Combinatorics.BeckHookStepSymmetryConjecture`)**: conjectured by Beck, Hanada, Hlavacek, Lentfer, Vindas-Meléndez, and Waddle (*J. Comb.* 17 (2026), no. 2, 179–221), asserting that $C_{(k, a, \dots, a)}(q, t)$ is symmetric in $q$ and $t$ for all $d \ge 0$ and positive integers $k, a$.
- **Near-rectangular partition symmetry (`Combinatorics.XinZhangNearRectangularConjecture`)**: conjectured by Xin and Zhang (*Adv. in Appl. Math.* 143 (2023), Paper No. 102455), asserting that $C_\lambda(q, t)$ is symmetric in $q$ and $t$ for every near-rectangular partition $\lambda = ((a + 1)^s, a^{n - s})$ with $a > 0$ and $0 \le s \le n$.

**Main declarations**

- `Combinatorics.BeckHookStepSymmetryConjecture`, `Combinatorics.beckHookStepSymmetryConjecture_def`, `Combinatorics.beckHookStepSymmetryConjecture_iff`, `Combinatorics.BeckHookStepSymmetryConjecture.refinedQtCatalan_symm`: open conjecture on $q,t$-symmetry of $C_{(k, a, \dots, a)}(q, t)$ and its commutative-semiring specialization.
- `Combinatorics.XinZhangNearRectangularConjecture`, `Combinatorics.xinZhangNearRectangularConjecture_def`, `Combinatorics.xinZhangNearRectangularConjecture_iff`, `Combinatorics.XinZhangNearRectangularConjecture.partitionQtCatalan_symm`: open conjecture on $q,t$-symmetry of $C_{((a + 1)^s, a^{n - s})}(q, t)$ and its commutative-semiring specialization.

**Literature-linked results**

- *theorem, close match* — Establishes unfolding characterizations and conditional evaluation-symmetry eliminators for the hook-step and near-rectangular refined q,t-Catalan conjectures. (6 declarations; Xin & Zhang 2019; Garsia & Xin 2020)
- *conjecture, close match* — Formalizes the open hook-step refined q,t-Catalan symmetry conjecture for partition-indexed area and bounce polynomials. (1 declaration; Xin & Zhang 2019; Garsia & Haglund 2002)
- *conjecture, close match* — Formalizes Xin and Zhang's open near-rectangular q,t-symmetry conjecture for refined k-Dyck path Catalan polynomials. (1 declaration; Xin & Zhang 2019; Garsia & Xin 2020)

**Sources**: [Haglund 2007](https://doi.org/10.1090/ulect/041), *The q,t-Catalan Numbers and the Space of Diagonal Harmonics*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Xin & Zhang 2019](https://doi.org/10.37236/8346), *On the Sweep Map for k-Dyck Paths*; [Garsia & Xin 2020](https://doi.org/10.1016/j.aam.2020.101998), *On the sweep map for fuss rational Dyck paths*; [Garsia & Haglund 2002](https://doi.org/10.1016/s0012-365x(02)00343-6), *A proof of the q,t-Catalan positivity conjecture*


### Grid Dyck Paths, Area, Bounce, and Classical $q$- and $q,t$-Catalan Polynomials

`PaperLib.Combinatorics.QtCatalan.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/QtCatalan/Defs.lean) · 68 public theorems · 23 definitions · 1,314 lines

Foundational theory of north-east lattice Dyck paths in `ℤ × ℤ` from `(0, 0)` to `(n, n)` staying weakly above the main diagonal `y = x`, their canonical bijection with `DyckWord`, Haglund's geometric `area` and diagonal `bounce` statistics, the Carlitz–Riordan and characteristic-free MacMahon $q$-Catalan specializations, and the Garsia–Haglund combinatorial $q,t$-Catalan polynomials.

**Main declarations**

- `Combinatorics.GridDyckPath`, `Combinatorics.GridDyckPath.equivDyckWord`, `Combinatorics.card_gridDyckPath`: north-east lattice Dyck paths in `ℤ × ℤ` of semilength `n`, equivalence with semilength-`n` Dyck words, `DecidableEq` and `Fintype` instances, and Catalan cardinality `Fintype.card (GridDyckPath n) = catalan n`.
- `Combinatorics.GridDyckPath.northX`, `Combinatorics.GridDyckPath.eastY`, `Combinatorics.GridDyckPath.northX_le`, `Combinatorics.GridDyckPath.lt_eastY`, `Combinatorics.GridDyckPath.eastY_le`, `Combinatorics.GridDyckPath.northX_le_iff_lt_eastY`: abscissas of unit north steps and ordinates of unit east steps, uniqueness characterizations, diagonal bounds, monotonicity, and Galois duality.
- `Combinatorics.GridDyckPath.areaCells`, `Combinatorics.GridDyckPath.area`, `Combinatorics.GridDyckPath.area_eq_sum_rank`: unit grid squares strictly above `y = x` and weakly right of `D`, area statistic, and row-rank sum formula.
- `Combinatorics.GridDyckPath.bouncePoints`, `Combinatorics.GridDyckPath.bounce`, `Combinatorics.GridDyckPath.bounce_eq_sum_bouncePoints`, `Combinatorics.GridDyckPath.bounce_eq_sum_idx_mul_sub`: Haglund's strictly increasing diagonal bounce sequence `0 = j_0 < j_1 < ... < j_b = n` and diagonal bounce statistic.
- `Combinatorics.carlitzRiordanCatalan`, `Combinatorics.macMahonCatalan`, `Combinatorics.qInt_mul_macMahonCatalan`, `Combinatorics.macMahonCatalan_one_right`: Carlitz–Riordan $q$-Catalan recurrence and characteristic-free MacMahon $q$-Catalan elements satisfying `[n + 1]_q * D_n(q) = qBinom q (2 * n) n`.
- `Combinatorics.qtCatalan`, `Combinatorics.qtCatalanPoly`, `Combinatorics.eval₂_qtCatalanPoly`, `Combinatorics.coeff_qtCatalanPoly`: Garsia–Haglund combinatorial $q,t$-Catalan sums and universal polynomials in `MvPolynomial (Fin 2) ℤ`.
- `Combinatorics.qtCatalan_one_one`, `Combinatorics.qtCatalan_zero`, `Combinatorics.qtCatalan_one`, `Combinatorics.qtCatalan_two`, `Combinatorics.qtCatalan_three`, `Combinatorics.qtCatalan_symm_of_le_three`, `Combinatorics.qtCatalanPoly_symm_of_le_three`: Catalan specialization at `(1, 1)`, closed evaluations for `0 ≤ n ≤ 3`, and unconditional $q,t$-symmetry for `n ≤ 3`.

**Literature-linked results**

- *theorem, close match* — Proves the bijection with Dyck words, Catalan cardinality evaluations, area/bounce bounds, specialization identities at t = 1, and small-semilength polynomial evaluations. (68 declarations; Garsia & Haglund 2002; Fürlinger & Hofbauer 1985; Haiman 1998)

**Sources**: [Haglund 2007](https://doi.org/10.1090/ulect/041), *The q,t-Catalan Numbers and the Space of Diagonal Harmonics*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Garsia & Haglund 2002](https://doi.org/10.1016/s0012-365x(02)00343-6), *A proof of the q,t-Catalan positivity conjecture*; [Haglund 2003](https://doi.org/10.1016/s0001-8708(02)00061-0), *Conjectured statistics for the q,t-Catalan numbers*; [Carlitz & Riordan 1964](https://doi.org/10.1215/s0012-7094-64-03136-9), *Two element lattice permutation numbers and their q-generalization*; [Fürlinger & Hofbauer 1985](https://doi.org/10.1016/0097-3165(85)90089-5), *q-Catalan numbers*; [Haiman 1998](https://doi.org/10.1016/s0012-365x(98)00141-1), *t, q-Catalan numbers and the Hilbert scheme*


### The Garsia–Haglund $q,t$-Symmetry Theorem

`PaperLib.Combinatorics.QtCatalan.GarsiaHaglundSymmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/QtCatalan/GarsiaHaglundSymmetry.lean) · 6 public theorems · 0 definitions · 214 lines

Flags: **1 megatheorem** (stated, not proved) · 4 results depend on megatheorems

States the Garsia–Haglund and Haiman $q,t$-symmetry pillar for the universal combinatorial $q,t$-Catalan polynomial `Combinatorics.qtCatalanPoly`, derives commutative-semiring evaluation symmetry and joint `(area, bounce)` and marginal fiber equidistribution corollaries, and provides standard-axiom sharpness witnesses showing that `area` and `bounce` do not coincide pointwise and that `[CommSemiring R]` in `qtCatalan_symm` cannot be weakened to `[Semiring R]`.

**Megatheorems (literature results taken as axioms)**

- `garsiaHaglund_qtCatalanPoly_symm` — Garsia–Haglund and Haiman $q,t$-Symmetry Theorem [Garsia & Haglund 2002; Haiman 2001]

**Main declarations**

- `Combinatorics.exists_gridDyckPath_area_ne_bounce`: unmarked theorem under standard Lean axioms showing that `area` and `bounce` differ pointwise on `GridDyckPath 2`.
- `Combinatorics.exists_semiring_qtCatalan_three_ne_symm`: unmarked sharpness theorem under standard Lean axioms constructing `2 × 2` matrices over `ℕ` with `qtCatalan 3 q t ≠ qtCatalan 3 t q`, demonstrating that commutativity is essential for `n ≥ 3`.
- `Combinatorics.garsiaHaglund_qtCatalanPoly_symm`: canonical `megatheorem` asserting `MvPolynomial.rename (Equiv.swap 0 1) (qtCatalanPoly n) = qtCatalanPoly n` for all `n : ℕ` (Haiman 2001/2002; Garsia–Haglund 2002).
- `Combinatorics.card_filter_gridDyckPath_area_bounce_symm`, `Combinatorics.card_gridDyckPath_area_bounce_symm`: `@[megatheorem_corollary]` joint `(area, bounce)` fiber cardinality symmetry on `GridDyckPath n`.
- `Combinatorics.qtCatalan_symm`: `@[megatheorem_corollary]` evaluation symmetry `qtCatalan n q t = qtCatalan n t q` over any commutative semiring `R`.
- `Combinatorics.card_gridDyckPath_area_eq_card_bounce`: `@[megatheorem_corollary]` marginal equidistribution of `area` and `bounce` on `GridDyckPath n`.

**Literature-linked results**

- *theorem, close match* — Proves unconditional sharpness results demonstrating that area and bounce differ pointwise on semilength-two Dyck paths and that noncommutative evaluations break q,t-symmetry. (2 declarations; Garsia & Haglund 2002; Haglund 2003)
- *theorem, exact match* — States the Garsia-Haglund and Haiman symmetry theorem asserting that the combinatorial q,t-Catalan polynomial indexed by area and bounce is invariant under variable swap. (1 declaration; Garsia & Haglund 2002; Haiman 2001)
- *theorem, close match* — Derives joint area-bounce fiber symmetry, commutative-semiring evaluation symmetry, and marginal equidistribution of area and bounce on grid Dyck paths from the Garsia-Haglund symmetry megatheorem. (4 declarations; Garsia & Haglund 2002; Haglund 2003)

**Sources**: [Haglund 2007](https://doi.org/10.1090/ulect/041), *The q,t-Catalan Numbers and the Space of Diagonal Harmonics*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Garsia & Haglund 2002](https://doi.org/10.1016/s0012-365x(02)00343-6), *A proof of the q,t-Catalan positivity conjecture*; [Haglund 2003](https://doi.org/10.1016/s0001-8708(02)00061-0), *Conjectured statistics for the q,t-Catalan numbers*; [Haiman 2001](https://doi.org/10.1090/s0894-0347-01-00373-3), *Hilbert schemes, polygraphs and the Macdonald positivity conjecture*


### $\vec{k}$-Dyck Paths, Xin–Zhang Rank-Tableau Bounce, and Refined $q,t$-Catalan Polynomials

`PaperLib.Combinatorics.QtCatalan.KDyckPath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/QtCatalan/KDyckPath.lean) · 72 public theorems · 35 definitions · 1,437 lines

This module develops the combinatorial theory of $\vec{k}$-Dyck paths, red-rank parameterizations, Xin and Zhang's rank-tableau bounce algorithm, and the refined and partition-indexed $q,t$-Catalan polynomials $C_{\vec{k}}(q, t)$ and $C_\lambda(q, t)$:

- **$\vec{k}$-Dyck paths and $\mathbb{Z}^2$ lattice geometry**: `Combinatorics.KDyckPath` models lattice paths in $\mathbb{Z}^2$ from $(0, 0)$ to $(|\vec{k}|, |\vec{k}|)$ staying weakly above the diagonal $y = x$, with $m$ north steps of prescribed lengths $k_0, \dots, k_{m - 1}$ from bottom to top separated by unit east-step runs `eastRun`. Explicit coordinate maps `KDyckPath.startX`, `KDyckPath.startY`, `KDyckPath.startPoint`, `KDyckPath.northEndPoint`, and `pointRank` verify that all north-step endpoints and intermediate east lattice points stay weakly above $y = x$.
- **Red ranks, area, and finite enumeration**: `KDyckPath.redRank` records the diagonal distance at the start of each north step, `IsRedRankSeq` characterizes the admissible red-rank sequences via $r_0 = 0$ and $r_{j + 1} \le r_j + k_j$, and `KDyckPath.redRankEquiv` establishes the canonical equivalence `KDyckPath k ≃ {r : Fin m → ℕ // IsRedRankSeq k r}`, equipping `KDyckPath k` with computable `DecidableEq` and `Fintype` instances and defining `KDyckPath.area`.
- **Xin–Zhang rank-tableau bounce and first-row characterization**: `KDyckPath.bounce` and `KDyckPath.rankTableauTop` formalize Xin and Zhang's iterative rank-tableau algorithm (2023), proving `KDyckPath.bounce_eq_sum_rankTableauTop` together with the complete first-row characterization `KDyckPath.rankTableauTop_zero` and `KDyckPath.rankTableauTop_succ_eq_iff`.
- **Refined and partition $q,t$-Catalan polynomials and asymmetry witness**: `refinedQtCatalan`, `refinedQtCatalanPoly`, `partitionVectors`, `partitionQtCatalan`, and `partitionQtCatalanPoly` come with evaluation and symmetry-transfer lemmas, constant-part specialization `partitionQtCatalan_replicate`, concrete two-part evaluations, and Xin–Zhang's four-part asymmetry witness `not_symm_refinedQtCatalan_1121` at $\vec{k} = (1, 1, 2, 1)$.

**Main declarations**

- `Combinatorics.pointRank`, `Combinatorics.KDyckPath`, `Combinatorics.KDyckPath.startX`, `Combinatorics.KDyckPath.startY`, `Combinatorics.KDyckPath.startPoint`, `Combinatorics.KDyckPath.northEndPoint`: $\vec{k}$-Dyck path carrier and $\mathbb{Z}^2$ lattice coordinates.
- `Combinatorics.KDyckPath.redRank`, `Combinatorics.IsRedRankSeq`, `Combinatorics.KDyckPath.redRankEquiv`, `Combinatorics.KDyckPath.area`: red-rank sequence characterization, canonical bijection, finite enumeration, and area statistic.
- `Combinatorics.KDyckPath.BounceState`, `Combinatorics.KDyckPath.bounceStep`, `Combinatorics.KDyckPath.rankTableauTop`, `Combinatorics.KDyckPath.bounce`, `Combinatorics.KDyckPath.bounce_eq_sum_rankTableauTop`, `Combinatorics.KDyckPath.rankTableauTop_zero`, `Combinatorics.KDyckPath.rankTableauTop_succ_eq_iff`, `Combinatorics.KDyckPath.rankTableauTop_one`: Xin–Zhang's rank-tableau bounce statistic and its inductive first-row characterization.
- `Combinatorics.refinedQtCatalan`, `Combinatorics.refinedQtCatalanPoly`, `Combinatorics.partitionVectors`, `Combinatorics.partitionQtCatalan`, `Combinatorics.partitionQtCatalanPoly`, `Combinatorics.partitionQtCatalan_replicate`, `Combinatorics.not_symm_refinedQtCatalan_1121`, `Combinatorics.not_symm_refinedQtCatalanPoly_1121`: refined and partition $q,t$-Catalan polynomials, constant-vector reduction, small evaluations, and sharpness counterexample.

**Literature-linked results**

- *theorem, close match* — Proves east-run bijections, classical unit-step reductions to ordinary grid Dyck paths and q,t-Catalan polynomials, and base-case symmetry evaluations. (72 declarations; Xin & Zhang 2019; Garsia & Xin 2020; Haglund 2003)

**Sources**: [Haglund 2007](https://doi.org/10.1090/ulect/041), *The q,t-Catalan Numbers and the Space of Diagonal Harmonics*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Xin & Zhang 2019](https://doi.org/10.37236/8346), *On the Sweep Map for k-Dyck Paths*; [Garsia & Xin 2020](https://doi.org/10.1016/j.aam.2020.101998), *On the sweep map for fuss rational Dyck paths*; [Haglund 2003](https://doi.org/10.1016/s0001-8708(02)00061-0), *Conjectured statistics for the q,t-Catalan numbers*


