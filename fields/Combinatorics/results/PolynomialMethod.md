# Polynomial Method

Area `PaperLib.Combinatorics.PolynomialMethod` of DeepMind's PaperLib: 11 modules, 342 public theorems, 62 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlgebraSliceRank` | 16 | Algebra Slice Rank and Matrix Algebra Products |
| `CrootLevPach` | 40 | Croot–Lev–Pach Exponential Upper Bound on 3-AP-Free Sets in $(\mathbb{Z}/4\mathbb{Z})^n$ |
| `EllenbergGijswijt` | 23 | General Odd-Prime Ellenberg–Gijswijt Theorem and Sharp `p = 3` Cap-Set Bounds |
| `MulticolorSumFree` | 44 | Higher-Order Tensor Slice Rank and the `k`-Coloured Sum-Free Theorem |
| `MultilinearRank` | 29 | Multilinear Polynomial Rank Lemma and Tao's Slice Rank |
| `SimultaneousTPP` | 13 | Simultaneous Triple Product Property and Bounded-Exponent Obstructions |
| `Sunflower` | 26 | Polynomial-Method Bounds for `3`-Sunflower-Free Set Families |
| `TensorSliceRank` | 43 | Multi-Indexed Tensor Slice Rank and Sawin–Tao's Functional Maximal-Support Lemma |
| `TriangularTensor` | 57 | General Order-`k` Tensor Slice Rank, Triangular Two-Tensors, and Boolean Inner Products |
| `TrilinearSliceRank` | 41 | Vanishing-Subspace Trilinear Slice Rank |
| `ZeroSumDiagonal` | 10 | Diagonal Zero-Sum Capacity in Bounded-Exponent Finite Abelian Groups |

### Algebra Slice Rank and Matrix Algebra Products

`PaperLib.Combinatorics.PolynomialMethod.AlgebraSliceRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PolynomialMethod/AlgebraSliceRank.lean) · 16 public theorems · 5 definitions · 1,249 lines

This module specializes vanishing-subspace trilinear slice rank to the multiplication tensor of associative algebras over a field and proves the Blasiak–Church–Cohn–Grochow–Naslund–Sawin–Umans (BCCGU) exact formula for the slice rank of finite direct products of matrix algebras over an arbitrary field under standard Lean axioms.

**Main declarations**

- `Algebra.mulTrilinearForm`, `Algebra.mulTrilinearForm_def`, `Algebra.algSliceRank`, `Algebra.algSliceRank_def`
- `Algebra.algSliceRank_le_finrank`, `Algebra.sliceRank_basis_eq_algSliceRank`, `AlgEquiv.algSliceRank_eq`, `Algebra.algSliceRank_baseChange_le`
- `Algebra.two_le_algSliceRank`, `Algebra.algSliceRank_trivSqZeroExt_pi`
- `Algebra.algSliceRank_pi_matrix`, `Algebra.algSliceRank_matrix`, `Algebra.algSliceRank_pi_end`
- `Algebra.algSliceRank_pi_matrix_rat_one_two`, `Algebra.algSliceRank_matrix_zmod`, `Algebra.exists_char_two_algSliceRank_matrix_finTwo`, `Algebra.algSliceRank_trivSqZeroExt_rat_finTwo`

**Literature-linked results**

- *theorem, close match* — Algebra-isomorphism invariance, base-change monotonicity, and exact slice-rank formulas for matrix algebras, finite products of matrix algebras, and square-zero extensions. (16 declarations; Landsberg 2011; Cohn, Kleinberg, Szegedy & Umans 2005; Alon, Shpilka & Umans 2012)

**Sources**: [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*; [Landsberg 2011](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Cohn, Kleinberg, Szegedy & Umans 2005](https://doi.org/10.1109/sfcs.2005.39), *Group-theoretic Algorithms for Matrix Multiplication*; [Alon, Shpilka & Umans 2012](https://doi.org/10.1007/s00037-013-0060-1), *On Sunflowers and Matrix Multiplication*


### Croot–Lev–Pach Exponential Upper Bound on 3-AP-Free Sets in $(\mathbb{Z}/4\mathbb{Z})^n$

`PaperLib.Combinatorics.PolynomialMethod.CrootLevPach` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PolynomialMethod/CrootLevPach.lean) · 40 public theorems · 6 definitions · 1,321 lines

This module formalizes the Croot–Lev–Pach polynomial-method theorem showing that every subset of `Fin n → ZMod 4` avoiding three-term arithmetic progressions with distinct endpoints (`a ≠ c → a + c ≠ 2 • b`, and in particular every `ThreeAPFree` subset) has size at most `2 * (297887 / 82500) ^ n` (so `O(4 ^ (0.9262 * n))`), together with Sanders' `o(4 ^ n / n)` asymptotic corollary and non-vacuity / sharpness witnesses:

1. **The Order-Two Subgroup `F_n = {0, 2}^n ≤ (Fin n → ZMod 4)`**:
- `ZMod.fourHalfSubgroup`: the subgroup `2 • (⊤ : AddSubgroup (Fin n → ZMod 4))` of elements with coordinates in `{0, 2}`, characterized by `ZMod.mem_fourHalfSubgroup_iff` and `ZMod.card_fourHalfSubgroup`.
- `ZMod.fourHalfEquiv`: the explicit additive group isomorphism `↥(ZMod.fourHalfSubgroup n) ≃+ (Fin n → ZMod 2)`.
- `ZMod.fourHalfCosetReps`: the canonical `{0, 1}^n` coset representatives of `F_n`, establishing unique decomposition `v = f + t` (`f ∈ F_n`, `t ∈ U₀`) and injectivity of `t ↦ 2 • t` on `U₀`.
2. **Restricted Sumset Disjointness**:
- `Finset.zmodFourFiber` (`S'_t`) and `Finset.zmodFourDoubleImage` (`S'`): for any `S : Finset (Fin n → ZMod 4)` with no three-term progression having distinct endpoints (`∀ a ∈ S, ∀ b ∈ S, ∀ c ∈ S, a ≠ c → a + c ≠ 2 • b`)—and hence in particular for any `ThreeAPFree` set—distinct elements `u₁, u₂ ∈ S'_t` satisfy `u₁ + u₂ + ρ(2 • t) ∉ S'`.
3. **Multilinear Dimension Counting over `ZMod 2`**:
- `MvPolynomial.eq_zero_of_forall_eval_zero_zmod2`: any multilinear polynomial in `MvPolynomial (Fin n) (ZMod 2)` vanishing on all of `Fin n → ZMod 2` is `0`.
- `MvPolynomial.exists_nonzero_multilinear_vanishing_on`: any set `E : Finset (Fin n → ZMod 2)` with `E.card < ∑ i ∈ Finset.range (d + 1), n.choose i` admits a multilinear polynomial of total degree at most `d` vanishing on `E` and nonzero at some point outside `E`.
4. **Tail Bound, Layer-Cake Sum, Chernoff Bound, and Sanders' Corollary**:
- `Finset.card_filter_zmodFourFiber_gt_le`: combining `exists_nonzero_multilinear_vanishing_on` at degree `2 * k - 1` with `MvPolynomial.eval_zero_at_zero_of_forall_degreeOf_le_one` (`PaperLib.Combinatorics.PolynomialMethod.MultilinearRank`) bounds the number of large fibers by `∑ r ∈ Finset.range (n + 1 - 2 * k), n.choose r`.
- `Finset.card_le_two_mul_rat_pow_of_distinctThreeAPFree` and `Finset.card_le_two_mul_rat_pow_of_threeAPFree_zmod_four`: Abel summation and a rational Chernoff bound at `q = 33 / 50` yield `S.card ≤ 2 * (297887 / 82500) ^ n`.
- `Finset.exists_exp_lt_four_rpow_of_distinctThreeAPFree` (and `ThreeAPFree` corollary `Finset.exists_exp_lt_four_rpow_of_threeAPFree_zmod_four`): proves `0.9261 < c < 0.9262` for `c = Real.log (297887 / 82500) / Real.log 4` and `< (4 : ℝ) ^ ((0.927 : ℝ) * n)` for large `n` under the distinct-endpoint `3`-AP-free condition.
- `ZMod.maxDistinctThreeAPFreeZModFour`, `ZMod.tendsto_maxDistinctThreeAPFreeZModFour_div_pow_div`, `ZMod.tendsto_card_zmod_four_div_pow_div_of_distinctThreeAPFree`, and `ZMod.tendsto_addRothNumber_four_div_pow_div`: deduces the `o(4 ^ n / n)` bound for distinct-endpoint `3`-AP-free subsets of `(ℤ / 4ℤ)^n` (as well as `addRothNumber`).
5. **Non-Vacuity and Sharpness Witnesses**:
- `{![0], ![1]} : Finset (Fin 1 → ZMod 4)` is `ThreeAPFree`; `{![0], ![1], ![2]}` is not `ThreeAPFree`; `{![0], ![2]}` avoids `3`-APs with distinct endpoints while failing `ThreeAPFree`; `{![0, 1], ![0, 2], ![1, 0], ![1, 2], ![2, 0], ![2, 1]} ⊆ Fin 2 → ZMod 4` has cardinality `6 > 2 ^ 2` while avoiding `3`-APs with distinct endpoints.

**Main declarations**

- `ZMod.fourHalfSubgroup`, `ZMod.fourHalfSubgroup_def`, `ZMod.mem_fourHalfSubgroup_iff`, `ZMod.two_nsmul_mem_fourHalfSubgroup`, `ZMod.card_fourHalfSubgroup`
- `ZMod.fourHalfEquiv`, `ZMod.fourHalfEquiv_apply`, `ZMod.fourHalfEquiv_symm_apply`
- `ZMod.fourHalfCosetReps`, `ZMod.fourHalfCosetReps_def`, `ZMod.mem_fourHalfCosetReps_iff`, `ZMod.card_fourHalfCosetReps`, `ZMod.existsUnique_add_mem_fourHalfSubgroup_fourHalfCosetReps`, `ZMod.eq_of_two_nsmul_eq_of_mem_fourHalfCosetReps`
- `Finset.zmodFourFiber`, `Finset.zmodFourFiber_def`, `Finset.mem_zmodFourFiber_iff`, `Finset.zmodFourDoubleImage`, `Finset.zmodFourDoubleImage_def`, `Finset.mem_zmodFourDoubleImage_iff`, `Finset.card_eq_sum_card_zmodFourFiber`, `Finset.add_add_two_nsmul_notMem_zmodFourDoubleImage_of_distinctThreeAPFree`, `Finset.add_add_two_nsmul_notMem_zmodFourDoubleImage_of_threeAPFree`
- `MvPolynomial.eq_zero_of_forall_eval_zero_zmod2`, `MvPolynomial.exists_nonzero_multilinear_vanishing_on`
- `Finset.card_filter_zmodFourFiber_gt_le`, `Finset.card_le_two_mul_rat_pow_of_distinctThreeAPFree`, `Finset.card_le_two_mul_rat_pow_of_threeAPFree_zmod_four`, `Finset.exists_exp_lt_four_rpow_of_distinctThreeAPFree`, `Finset.exists_exp_lt_four_rpow_of_threeAPFree_zmod_four`, `ZMod.maxDistinctThreeAPFreeZModFour`, `ZMod.maxDistinctThreeAPFreeZModFour_def`, `ZMod.maxDistinctThreeAPFreeZModFour_le`, `ZMod.maxDistinctThreeAPFreeZModFour_spec`, `ZMod.card_le_maxDistinctThreeAPFreeZModFour`, `ZMod.addRothNumber_le_maxDistinctThreeAPFreeZModFour`, `ZMod.tendsto_maxDistinctThreeAPFreeZModFour_div_pow_div`, `ZMod.tendsto_card_zmod_four_div_pow_div_of_distinctThreeAPFree`, `ZMod.tendsto_addRothNumber_four_div_pow_div`
- `Finset.threeAPFree_zmodFour_zero_one`, `Finset.not_threeAPFree_zmodFour_zero_one_two`, `Finset.distinctThreeAPFree_not_threeAPFree_zmodFour_zero_two`, `Finset.distinctThreeAPFree_zmodFour_finTwo_card_six`

**Literature-linked results**

- *theorem, close match* — Polynomial-method multilinear-rank exponential upper bound on subsets of (Z/4Z)^n avoiding nontrivial three-term arithmetic progressions. (40 declarations; Meshulam 1995; Bateman & Katz 2012; Alon 1999)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Meshulam 1995](https://doi.org/10.1016/0097-3165(95)90024-1), *On subsets of finite abelian groups with no 3-term arithmetic progressions*; [Roth 1953](https://doi.org/10.1112/jlms/s1-28.1.104), *On Certain Sets of Integers*; [Alon, Nathanson & Ruzsa 1996](https://doi.org/10.1006/jnth.1996.0029), *The polynomial method and restricted sums of congruence classes*; [Bateman & Katz 2012](https://doi.org/10.1090/s0894-0347-2011-00725-x), *New bounds on cap sets*; [Alon 1999](https://doi.org/10.1017/s0963548398003411), *Combinatorial Nullstellensatz*


### General Odd-Prime Ellenberg–Gijswijt Theorem and Sharp `p = 3` Cap-Set Bounds

`PaperLib.Combinatorics.PolynomialMethod.EllenbergGijswijt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PolynomialMethod/EllenbergGijswijt.lean) · 23 public theorems · 2 definitions · 992 lines

This module establishes the general odd-prime Ellenberg–Gijswijt upper bound for `ThreeAPFree` subsets of `Fin n → ZMod p`, together with the multinomial characterization and sharp `2.7552^n` cap-set bound for `p = 3` and polynomial/subexponential corollaries:

1. **Multinomial Characterization and Sharp `p = 3` Cap-Set Bound**:
- `egMonomialCount p n` counts `α : Fin n → Fin p` with total degree at most `(p - 1) * n / 3`, agreeing with `capSetMonomialCount n` at `p = 3` (`egMonomialCount_three_eq`).
- `capSetMonomialCount_eq_sum_multinomial` fibers `capSetMonomialCount n` by coordinate-value counts `(a, b, c)` into the explicit sum of multinomial coefficients `n! / (a! * b! * c!)` over `a + b + c = n` and `b + 2 * c ≤ 2 * n / 3`, yielding `Finset.IsCapSet.card_le_three_mul_sum_multinomial`.
- Applying the general rational Chernoff bound (`egMonomialCount_pow_three_le_of_rat`) at `q = 16 / 27 : ℚ` yields `(capSetMonomialCount n : ℚ) ^ 3 ≤ (2845178713 / 136048896 : ℚ) ^ n` (`capSetMonomialCount_pow_three_le_sharp`), `(capSetMonomialCount n : ℝ) ≤ (2.7552 : ℝ) ^ n` (`capSetMonomialCount_le_pow_27552`), and the `3 * (2.7552 : ℝ) ^ n` cap-set and `3`-AP-free bounds in `Fin n → ZMod 3`.
2. **General Odd-Prime Ellenberg–Gijswijt Theorem (`p ≥ 3`)**:
- Expanding `T x y z = ∏ i, (1 - (x i + y i - 2 * z i) ^ (p - 1))` via `MvPolynomial (Fin 3) (ZMod p)` and `Fintype.prod_sum` partitions monomials into three slices of individual total degree at most `(p - 1) * n / 3`, proving `HasSliceRankLe (egTensor S) (3 * egMonomialCount p n)` (`hasSliceRankLe_egTensor`).
- Combining `ZMod.pow_card_sub_one_eq_one` and `HasSliceRankLe.diag_card_le` yields `Finset.card_le_three_mul_egMonomialCount_of_threeAPFree`.
- A uniform alternating-binomial lower bound for `(1 - h) ^ p` at `h = 1 / (2 * p : ℚ)` gives a uniform rational Chernoff bound (`egMonomialCount_pow_three_le`), from which we deduce `Finset.exists_delta_card_le_of_threeAPFree_zmod` (`≤ 3 * (p - δ) ^ n`) and `Finset.exists_exp_lt_one_card_le_of_threeAPFree_zmod` (`≤ 3 * p ^ (c_p * n)` with `0 < c_p < 1`).
3. **Corollaries and `ZMod 5` Witnesses**:
- `Finset.exists_bateman_katz_bound_zmod3` (polynomial `C * 3^n / n^(1 + ε)` decay in `Fin n → ZMod 3`) and `Finset.exists_kelley_meka_bound_zmod` (`C * 2^(-κ * n^(1/9)) * p^n` decay in `Fin n → ZMod p`) deduced directly from Ellenberg–Gijswijt.
- Positive and negative `ThreeAPFree` witnesses on `Fin 2 → ZMod 5` and explicit small monomial counts.

**Main declarations**

- `egMonomialCount`, `egMonomialCount_def`, `egMonomialCount_zero_right`, `egMonomialCount_three_eq`, `egMonomialCount_pow_three_le_of_rat`: general monomial count and rational Chernoff bound.
- `capSetMonomialCount_eq_sum_multinomial`, `Finset.IsCapSet.card_le_three_mul_sum_multinomial`: multinomial sum characterization for `p = 3`.
- `capSetMonomialCount_pow_three_le_sharp`, `capSetMonomialCount_le_pow_27552`, `Finset.IsCapSet.card_le_three_mul_pow_27552`, `Finset.card_le_three_mul_pow_27552_of_threeAPFree`, `Finset.isCapSet_iff_threeAPFree_set`: sharp `2.7552^n` cap-set and `3`-AP-free bounds.
- `egTensor`, `egTensor_def`, `egTensor_apply`, `hasSliceRankLe_egTensor`, `Finset.card_le_three_mul_egMonomialCount_of_threeAPFree`: general odd-prime Ellenberg–Gijswijt slice-rank and cardinality bound.
- `egMonomialCount_pow_three_le`, `Finset.exists_delta_card_le_of_threeAPFree_zmod`, `Finset.exists_exp_lt_one_card_le_of_threeAPFree_zmod`: uniform Chernoff and exponential-saving bounds for prime `p ≥ 3`.
- `Finset.exists_bateman_katz_bound_zmod3`, `Finset.exists_kelley_meka_bound_zmod`: Bateman–Katz and Kelley–Meka type finite-field bounds.
- `egMonomialCount_five_one`, `Finset.threeAPFree_finTwo_zmod5_unitSquare`, `Finset.not_threeAPFree_finTwo_zmod5_line`: concrete `ZMod 5` witnesses.

**Literature-linked results**

- *theorem, close match* — Slice-rank multinomial upper bounds for 3-AP-free subsets of F_p^n for odd primes p and the sharp exponential cap-set bound for p = 3. (23 declarations; Meshulam 1995; Bateman & Katz 2012; Roth 1953; Alon 1999)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Meshulam 1995](https://doi.org/10.1016/0097-3165(95)90024-1), *On subsets of finite abelian groups with no 3-term arithmetic progressions*; [Bateman & Katz 2012](https://doi.org/10.1090/s0894-0347-2011-00725-x), *New bounds on cap sets*; [Roth 1953](https://doi.org/10.1112/jlms/s1-28.1.104), *On Certain Sets of Integers*; [Alon 1999](https://doi.org/10.1017/s0963548398003411), *Combinatorial Nullstellensatz*


### Higher-Order Tensor Slice Rank and the `k`-Coloured Sum-Free Theorem

`PaperLib.Combinatorics.PolynomialMethod.MulticolorSumFree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PolynomialMethod/MulticolorSumFree.lean) · 44 public theorems · 7 definitions · 1,372 lines

Flags: 2 formalization caveats

This module develops Tao's slice rank for order-`k` tensors (`T : (Fin k → I) → K`), proves the diagonal `k`-tensor slice-rank lemma by induction on `k ≥ 2`, establishes analytic bounds on the `k`-coloured sum-free constant `multicolorSumFreeConst` and the Sauermann–Zakharov repetition constant `multicolorRepetitionConst`, and proves the Lovász–Sauermann / Tao `k`-coloured sum-free theorem in `Fin n → ZMod p`:

1. **Order-`k` Tensor Slice Rank (`HasMultiSliceRankLe`, `multiSliceRank`)**:
- Over any commutative semiring `K`, `HasMultiSliceRankLe T r` expresses `T : (Fin k → I) → K` as a sum of `s ≤ r` slices `∑ a : Fin s, f a (x (c a)) * g a x` where each `g a` is independent of coordinate `c a` (equivalently factoring through `{i : Fin k // i ≠ c a} → I`, see `hasMultiSliceRankLe_iff_restrict`).
- We prove monotonicity (`HasMultiSliceRankLe.mono`), algebraic closure under `0`, `+`, scalar multiples, and finite sums (`hasMultiSliceRankLe_zero`, `HasMultiSliceRankLe.add`, `HasMultiSliceRankLe.smul`, `hasMultiSliceRankLe_sum`), and the coordinate-slice bound `hasMultiSliceRankLe_card` (`1 ≤ k → HasMultiSliceRankLe T (Fintype.card I)`), yielding the minimum slice rank `multiSliceRank hk T`.
- **Tao's Diagonal `k`-Tensor Slice-Rank Lemma (`HasMultiSliceRankLe.diag_card_le`, `multiSliceRank_diag_eq_card`)**: over any field `K` and finite index type `I`, for `2 ≤ k`, every diagonal `k`-tensor (`T (fun _ ↦ x) ≠ 0` and `T j ≠ 0 → ∀ a b, j a = j b`) satisfies `Fintype.card I ≤ r` for every slice-rank upper bound `r`, hence `multiSliceRank _ T = Fintype.card I`.
2. **`k`-Coloured Sum-Free and Repetition Constants (`multicolorSumFreeConst`, `multicolorRepetitionConst`)**:
- `multicolorSumFreeConst p k` is the infimum over `γ ∈ (0, 1)` of `(∑ i ∈ Finset.range p, γ ^ i) / γ ^ (((p - 1 : ℕ) : ℝ) / (k : ℝ))`. We establish `BddBelow`, the evaluation upper bound `multicolorSumFreeConst_le_of_mem_Ioo`, `1 ≤ multicolorSumFreeConst` for `2 ≤ p` and `1 ≤ k` (`one_le_multicolorSumFreeConst`), the strict saving `multicolorSumFreeConst p k < p` for `2 ≤ p` and `3 ≤ k` (`multicolorSumFreeConst_lt_of_ge`, specialized to primes in `multicolorSumFreeConst_lt_prime`), and the sharp boundary equality `multicolorSumFreeConst 2 2 = 2`.
- `multicolorRepetitionConst lam` is the infimum over `γ ∈ (0, 1)` of `1 / ((1 - γ) * γ ^ (1 / lam))`. For `0 < lam ≤ 1` we prove `4 ≤ multicolorRepetitionConst lam` (`four_le_multicolorRepetitionConst`, with equality at `lam = 1`) and the Sauermann–Zakharov comparison `multicolorSumFreeConst p k ≤ multicolorRepetitionConst lam` whenever `((p - 1 : ℕ) : ℝ) / (k : ℝ) ≤ 1 / lam` (`multicolorSumFreeConst_le_inv_one_sub_mul_rpow`).
3. **Lovász–Sauermann / Tao `k`-Coloured Sum-Free Theorem (`ZMod.card_le_multicolorSumFreeConst_pow_of_diag_zeroSum`)**:
- Expanding `∏ r : Fin n, (1 - (∑ s : Fin k, x (j s) s r) ^ (p - 1))` via `MvPolynomial (Fin k) (ZMod p)` and pigeonholing coordinate degree sums into `k` buckets of size at most `(p - 1) * n / k` yields `Fintype.card J ≤ k * multicolorMonomialCount p k n`.
- A real Chernoff bound (`multicolorMonomialCount_le_multicolorSumFreeConst_pow`) bounds `multicolorMonomialCount p k n` by `(multicolorSumFreeConst p k) ^ n`, and applying the bound to `m`-fold tensor concatenations in `Fin (m * n) → ZMod p` as `m → ∞` eliminates the factor `k`, proving `(Fintype.card J : ℝ) ≤ (multicolorSumFreeConst p k) ^ n` for all `2 ≤ k`.
4. **Non-Vacuity and Sharpness Witnesses**:
- Concrete `k = 4` diagonal tensor witness on `Fin 2` (`multiSliceRank = 2`, no rank-`1` decomposition) and concrete `k = 3` and `k = 4` diagonal zero-sum witnesses over `ZMod 3` and `ZMod 5`.

**Main declarations**

- `HasMultiSliceRankLe`, `hasMultiSliceRankLe_def`, `hasMultiSliceRankLe_iff_restrict`, `HasMultiSliceRankLe.mono`, `hasMultiSliceRankLe_zero`, `HasMultiSliceRankLe.add`, `HasMultiSliceRankLe.smul`, `hasMultiSliceRankLe_sum`, `hasMultiSliceRankLe_card`: order-`k` tensor slice-rank predicate and closure properties.
- `HasMultiSliceRankLe.diag_card_le`, `multiSliceRank`, `multiSliceRank_def`, `hasMultiSliceRankLe_multiSliceRank`, `multiSliceRank_le_iff`, `le_multiSliceRank_iff`, `multiSliceRank_le_card`, `multiSliceRank_diag_eq_card`: Tao's diagonal `k`-tensor slice-rank lemma and minimum slice rank.
- `multicolorSumFreeConst`, `multicolorSumFreeConst_def`, `bddBelow_multicolorSumFreeSet`, `multicolorSumFreeConst_le_of_mem_Ioo`, `one_le_multicolorSumFreeConst`, `multicolorSumFreeConst_lt_of_ge`, `multicolorSumFreeConst_lt_prime`, `multicolorSumFreeConst_two_two`: `k`-coloured sum-free constant and sharp analytic bounds.
- `multicolorRepetitionConst`, `multicolorRepetitionConst_def`, `bddBelow_multicolorRepetitionSet`, `multicolorRepetitionConst_le_of_mem_Ioo`, `four_le_multicolorRepetitionConst`, `multicolorRepetitionConst_one`, `multicolorSumFreeConst_le_inv_one_sub_mul_rpow`: Sauermann–Zakharov repetition constant and comparison bound.
- `multicolorMonomialCount`, `multicolorMonomialCount_def`, `multicolorZeroSumTensor`, `hasMultiSliceRankLe_multicolorZeroSumTensor`, `ZMod.card_le_mul_multicolorMonomialCount_of_diag_zeroSum`, `multicolorMonomialCount_le_multicolorSumFreeConst_pow`, `ZMod.card_le_multicolorSumFreeConst_pow_of_diag_zeroSum`: monomial count, slice-rank bound, Chernoff bound, and tensor-power `k`-coloured sum-free theorem.
- `hasMultiSliceRankLe_diag_finFour_finTwo`, `not_hasMultiSliceRankLe_diag_finFour_finTwo_one`, `multiSliceRank_diag_finFour_finTwo`, `ZMod.exists_diag_zeroSum_four_zmod5`, `ZMod.exists_diag_zeroSum_three_zmod3`: concrete non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Inductive diagonal slice-rank bound for order-k tensors, subadditivity, and exponential upper bounds on k-colored zero-sum-free tuple families in (ZMod p)^n. (44 declarations; Alon, Nathanson & Ruzsa 1996; Meshulam 1995; Naslund & Sawin 2017)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Alon, Nathanson & Ruzsa 1996](https://doi.org/10.1006/jnth.1996.0029), *The polynomial method and restricted sums of congruence classes*; [Meshulam 1995](https://doi.org/10.1016/0097-3165(95)90024-1), *On subsets of finite abelian groups with no 3-term arithmetic progressions*; [Naslund & Sawin 2017](https://doi.org/10.1017/fms.2017.12), *Upper Bounds for Sunflower-Free Sets*


### Multilinear Polynomial Rank Lemma and Tao's Slice Rank

`PaperLib.Combinatorics.PolynomialMethod.MultilinearRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PolynomialMethod/MultilinearRank.lean) · 29 public theorems · 2 definitions · 672 lines

This module develops two foundational polynomial-method rank tools:

1. **Croot–Lev–Pach Multilinear Polynomial Lemma**:
- `MvPolynomial.forall_degreeOf_le_one_iff_support_le_one`: equivalence between coordinatewise degree bounds `∀ i, f.degreeOf i ≤ 1` and monomial support multilinearity `∀ m ∈ f.support, ∀ i, m i ≤ 1`.
- `MvPolynomial.degreeOf_prod_X_finset_le_one`: squarefree coordinate products `∏ j ∈ s, X j` have individual degree at most `1` in every variable.
- `MvPolynomial.eval_zero_at_zero_of_forall_degreeOf_le_one` and `MvPolynomial.eval_zero_at_zero_of_forall_support_le_one`: over any field `F`, if a multilinear polynomial `f ∈ F[X₀, ..., X_{n-1}]` of total degree at most `d` satisfies `f(a - b) = 0` for all distinct `a, b ∈ A ⊆ F^n` with `2 * ∑ i ∈ Finset.range (d / 2 + 1), n.choose i < A.card`, then `f(0) = 0`.
2. **Tao's Slice Rank**:
- `hasSliceRankLe_card`: every three-tensor `T : I → I → I → K` over a commutative semiring `K` and finite index type `I` satisfies `HasSliceRankLe T (Fintype.card I)`.
- `sliceRank` (`sliceRank_def`, `hasSliceRankLe_sliceRank`, `sliceRank_le_iff`, `le_sliceRank_iff`, `sliceRank_le_card`, `sliceRank_diag_eq_card`): minimum `r : ℕ` with `HasSliceRankLe T r`, equaling `Fintype.card I` for diagonal tensors over a field.
- `hasSliceRankLe_max_one_card`, `sliceRankPos` (`sliceRankPos_def`, `one_le_sliceRankPos`, `hasSliceRankLe_sliceRankPos`, `sliceRankPos_le_iff`, `le_sliceRankPos_iff`, `sliceRankPos_eq_max_one_sliceRank`, `sliceRankPos_diag_eq_card`): Tao–Sawin positive slice rank (minimum `d ≥ 1` with `HasSliceRankLe T d`), equaling `Fintype.card I` for nonempty diagonal tensors over a field.
3. **Non-Vacuity and Sharpness Witnesses**:
- Positive, negative, and equality-sharpness witnesses for multilinear polynomials and the Croot–Lev–Pach lemma (`MvPolynomial.exists_nonzero_forall_degreeOf_le_one_fin_two`, `MvPolynomial.exists_not_forall_degreeOf_le_one_fin_two`, `MvPolynomial.eval_zero_at_zero_of_forall_degreeOf_le_one_witness`, `MvPolynomial.eval_zero_at_zero_sharp_finOne`), together with diagonal, rank-1, and zero-tensor witnesses for `sliceRank` and `sliceRankPos` (`sliceRank_diag_finTwo_eq_two`, `sliceRankPos_diag_finTwo_eq_two`, `sliceRank_const_finTwo_eq_one`, `sliceRankPos_const_finTwo_eq_one`, `sliceRank_zero_finTwo`, `sliceRankPos_zero_finTwo`).

**Main declarations**

- `MvPolynomial.forall_degreeOf_le_one_iff_support_le_one`
- `MvPolynomial.degreeOf_prod_X_finset_le_one`
- `MvPolynomial.eval_zero_at_zero_of_forall_degreeOf_le_one`
- `MvPolynomial.eval_zero_at_zero_of_forall_support_le_one`
- `hasSliceRankLe_card`, `hasSliceRankLe_max_one_card`, `sliceRank`, `sliceRank_def`, `hasSliceRankLe_sliceRank`, `sliceRank_le_iff`, `le_sliceRank_iff`, `sliceRank_le_card`, `sliceRank_diag_eq_card`
- `sliceRankPos`, `sliceRankPos_def`, `one_le_sliceRankPos`, `hasSliceRankLe_sliceRankPos`, `sliceRankPos_le_iff`, `le_sliceRankPos_iff`, `sliceRankPos_eq_max_one_sliceRank`, `sliceRankPos_diag_eq_card`

**Literature-linked results**

- *theorem, close match* — Multilinear polynomial vanishing lemmas, subadditivity of tensor slice rank, and exact slice-rank equality for nonzero diagonal three-tensors. (29 declarations; Landsberg 2011; Naslund & Sawin 2017; Alon 1999)

**Sources**: [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*; [Landsberg 2011](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Naslund & Sawin 2017](https://doi.org/10.1017/fms.2017.12), *Upper Bounds for Sunflower-Free Sets*; [Alon 1999](https://doi.org/10.1017/s0963548398003411), *Combinatorial Nullstellensatz*


### Simultaneous Triple Product Property and Bounded-Exponent Obstructions

`PaperLib.Combinatorics.PolynomialMethod.SimultaneousTPP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PolynomialMethod/SimultaneousTPP.lean) · 13 public theorems · 1 definitions · 818 lines

This module formalizes the Simultaneous Triple Product Property (STPP) in groups and proves the Blasiak–Church–Cohn–Grochow–Naslund–Sawin–Umans (2017) exponential upper bound for STPP constructions in finite abelian groups of bounded exponent.

**Main declarations**

- `Group.IsSimultaneousTPP`, `AddGroup.IsSimultaneousTPP`, `Group.isSimultaneousTPP_def`, `AddGroup.isSimultaneousTPP_def`, `Group.isSimultaneousTPP_iff`, `AddGroup.isSimultaneousTPP_iff`, `Group.IsSimultaneousTPP.mono`, `AddGroup.IsSimultaneousTPP.mono`, `Group.IsSimultaneousTPP.cyclicShift`, `AddGroup.IsSimultaneousTPP.cyclicShift`, `Group.IsSimultaneousTPP.prod`, `AddGroup.IsSimultaneousTPP.prod`, `Group.IsSimultaneousTPP.map`, `AddGroup.IsSimultaneousTPP.map`, `Group.IsSimultaneousTPP.piFin`, `AddGroup.IsSimultaneousTPP.piFin`.
- `AddCommGroup.exists_diag_zeroSum_of_isSimultaneousTPP`.
- `AddCommGroup.exists_exponent_sub_stpp_bound`.

**Literature-linked results**

- *theorem, close match* — Product stability of STPP families, reduction to diagonal zero-sum triples in abelian groups, and exponential capacity upper bounds in finite abelian groups of bounded exponent. (13 declarations; Cohn, Kleinberg, Szegedy & Umans 2005; Alon, Shpilka & Umans 2012; Meshulam 1995)

**Sources**: [Landsberg 2011](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Cohn, Kleinberg, Szegedy & Umans 2005](https://doi.org/10.1109/sfcs.2005.39), *Group-theoretic Algorithms for Matrix Multiplication*; [Alon, Shpilka & Umans 2012](https://doi.org/10.1007/s00037-013-0060-1), *On Sunflowers and Matrix Multiplication*; [Meshulam 1995](https://doi.org/10.1016/0097-3165(95)90024-1), *On subsets of finite abelian groups with no 3-term arithmetic progressions*


### Polynomial-Method Bounds for `3`-Sunflower-Free Set Families

`PaperLib.Combinatorics.PolynomialMethod.Sunflower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PolynomialMethod/Sunflower.lean) · 26 public theorems · 8 definitions · 1,123 lines

This module formalizes polynomial-method and slice-rank upper bounds for finite `3`-sunflower-free set families on `Fin n`, together with the `2 / 2 ^ (2 / 3)` lower-bound counterexample:

1. **`Finset.IsThreeSunflowerFree` and bridge to `PaperLib.Sunflower.IsSunflower`**: for a finite family `ℱ : Finset (Finset α)`, `ℱ.IsThreeSunflowerFree` asserts that no three distinct members `A, B, C ∈ ℱ` satisfy `A ∩ B = A ∩ C` and `A ∩ B = B ∩ C`. We provide the unfolding API (`Finset.isThreeSunflowerFree_def`, `Finset.isThreeSunflowerFree_iff`), closure under inclusion (`Finset.IsThreeSunflowerFree.mono`), degenerate cases, equivalence transport, and `Finset.isThreeSunflowerFree_iff_not_exists_sunflower` linking directly to `PaperLib.Sunflower.IsSunflower`.
2. **Alon–Shpilka–Umans cap-set reduction**: partitioning `[2 * m]` into `m` pairs `{(j, 0), (j, 1)}` and fibering `ℱ` by the coordinates where both elements belong to `S` maps each fiber injectively into a cap set in `Fin (m - #J) → ZMod 3`. Summing via `Finset.prod_one_add` yields `Finset.card_le_of_isThreeSunflowerFree_of_capSet_bound` and the unconditional specialization `Finset.card_le_of_isThreeSunflowerFree_capSet` from the Ellenberg–Gijswijt cap-set bound.
3. **Naslund–Sawin direct slice-rank bound over `ℚ` and Erdős–Szemerédi corollary**: using `sunflowerMonomialCount n` (with `sunflowerMonomialCount_eq_sum_choose` and the `q = 1/2` Chernoff bound `sunflowerMonomialCount_pow_three_le` / `sunflowerMonomialCount_le_rpow`), applying `HasSliceRankLe.diag_card_le` over `ℚ` to `∏ i, (2 - 1_{i ∈ A} - 1_{i ∈ B} - 1_{i ∈ C})` on each `k`-uniform slice yields `Finset.IsThreeSunflowerFree.card_le_three_mul_sunflowerMonomialCount_of_sized` and `Finset.card_le_naslund_sawin`: `(#ℱ : ℝ) ≤ 3 * ((n : ℝ) + 1) * (3 / (2 : ℝ) ^ (2 / 3 : ℝ)) ^ n`. Elementary binomial lower bounds then deduce the asymptotic form `Finset.exists_naslund_sawin_asymptotic` and the Erdős–Szemerédi bound `Finset.exists_erdos_szemeredi_of_isThreeSunflowerFree`.
4. **Refutation of the `2 / 2 ^ (2 / 3)` claim and concrete witnesses**: transporting `Finset.partiteTransversalFamily k 2` along `finProdFinEquiv` yields, for every `k ≥ 1`, a `3`-sunflower-free family `ℱ` on `Fin (2 * k)` of cardinality `2 ^ k` exceeding `(2 / (2 : ℝ) ^ (2 / 3 : ℝ)) ^ (((2 * k : ℕ) : ℝ) * (1 + ε))` for every `ε < 1 / 2` (including `ε = 0` and `ε = 1 / 100`), alongside concrete positive and negative witnesses on `Fin 2` and `Fin 4`.

**Main declarations**

- `Finset.IsThreeSunflowerFree`, `Finset.isThreeSunflowerFree_def`, `Finset.isThreeSunflowerFree_iff`, `Finset.IsThreeSunflowerFree.mono`, `Finset.isThreeSunflowerFree_empty`, `Finset.isThreeSunflowerFree_singleton`, `Finset.isThreeSunflowerFree_iff_not_exists_sunflower`, `Finset.IsThreeSunflowerFree.image_map_equiv`
- `Finset.card_le_of_isThreeSunflowerFree_of_capSet_bound`, `Finset.card_le_of_isThreeSunflowerFree_of_capSet_bound_two_mul`, `Finset.card_le_of_isThreeSunflowerFree_capSet`
- `sunflowerMonomialCount`, `sunflowerMonomialCount_def`, `sunflowerMonomialCount_zero`, `sunflowerMonomialCount_one`, `sunflowerMonomialCount_eq_sum_choose`, `sunflowerMonomialCount_pow_three_le`, `sunflowerMonomialCount_le_rpow`
- `Finset.IsThreeSunflowerFree.card_le_three_mul_sunflowerMonomialCount_of_sized`, `Finset.card_le_naslund_sawin`, `Finset.exists_naslund_sawin_asymptotic`, `Finset.exists_erdos_szemeredi_of_isThreeSunflowerFree`
- `Finset.exists_isThreeSunflowerFree_gt_two_div_rpow_of_lt`, `Finset.exists_isThreeSunflowerFree_gt_two_div_rpow`, `Finset.exists_isThreeSunflowerFree_gt_two_div_rpow_slack`
- `Finset.isThreeSunflowerFree_finTwo_witness`, `Finset.not_isThreeSunflowerFree_finFour_witness`, `Finset.not_isThreeSunflowerFree_finFour_uniform_witness`

**Literature-linked results**

- *theorem, exact match* — Naslund-Sawin slice-rank exponential upper bound and Alon-Shpilka-Umans cap-set reduction for 3-sunflower-free families of subsets of Fin n. (26 declarations; Naslund & Sawin 2017; Erdős & Rado 1960; Alon, Shpilka & Umans 2012)

**Sources**: [Alon & Spencer 1991](https://openalex.org/W2068871408), *The Probabilistic Method*; [Naslund & Sawin 2017](https://doi.org/10.1017/fms.2017.12), *Upper Bounds for Sunflower-Free Sets*; [Erdős & Rado 1960](https://doi.org/10.1112/jlms/s1-35.1.85), *Intersection Theorems for Systems of Sets*; [Alon, Shpilka & Umans 2012](https://doi.org/10.1007/s00037-013-0060-1), *On Sunflowers and Matrix Multiplication*


### Multi-Indexed Tensor Slice Rank and Sawin–Tao's Functional Maximal-Support Lemma

`PaperLib.Combinatorics.PolynomialMethod.TensorSliceRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PolynomialMethod/TensorSliceRank.lean) · 43 public theorems · 8 definitions · 1,178 lines

This module extends Tao's slice rank from three-tensors to arbitrary dependent multi-indexed tensors `T : (∀ i : ι, A i) → K` over a commutative semiring `K`, establishes Sawin–Tao's functional maximal-support covering bound over fields, and deduces the diagonal tensor slice-rank identity for order `|ι| ≥ 2`:

1. **Multi-Indexed Coordinate Slices and Slice Rank**:
- `IsTensorSliceAt j S` and `IsTensorSlice S`: rank-one coordinate slices factoring off coordinate `j : ι` (`isTensorSliceAt_def`, `isTensorSliceAt_zero`, `isTensorSliceAt_smul`, `isTensorSliceAt_iff_exists_indep`, `isTensorSlice_def`, `isTensorSlice_iff`, `isTensorSlice_zero`).
- `HasTensorSliceRankLe T r` and `tensorSliceRank T`: slice-rank bounds and minimum slice rank (`hasTensorSliceRankLe_def`, `HasTensorSliceRankLe.mono`, `hasTensorSliceRankLe_zero_iff`, `hasTensorSliceRankLe_add`, `hasTensorSliceRankLe_iff_exists_coordCounts`, `hasTensorSliceRankLe_card_of_index`, `hasTensorSliceRankLe_card`, `hasTensorSliceRankLe_finThree_iff`, `tensorSliceRank_def`, `hasTensorSliceRankLe_tensorSliceRank`, `tensorSliceRank_le_iff`, `le_tensorSliceRank_iff`, `tensorSliceRank_le_card`, `tensorSliceRank_zero`, `tensorSliceRank_eq_zero_iff`, `tensorSliceRank_pos_iff`, `tensorSliceRank_eq_one_of_isTensorSlice`, `tensorSliceRank_add_le`, `tensorSliceRank_finThree_eq`, `hasTensorSliceRankLe_comp_coordEquiv`, `tensorSliceRank_comp_coordEquiv`).
2. **Tensor Support and Sawin–Tao's Functional Maximal-Support Lemma**:
- `tensorSupport T` and `maxTensorSupport T`: nonzero support and product-order maximal support of `T` (`tensorSupport_def`, `mem_tensorSupport`, `maxTensorSupport_def`, `mem_maxTensorSupport`, `mem_maxTensorSupport_iff_maximal`, `maxTensorSupport_subset_tensorSupport`).
- `HasTensorSliceRankLe.exists_cover_maxTensorSupport`, `exists_cover_maxTensorSupport_le_tensorSliceRank`, `coverMaxTensorSupportCardSet_nonempty`, `sInf_cover_maxTensorSupport_le_tensorSliceRank`: if `T` has slice rank at most `r` over a field `K` and finite linearly ordered coordinate domains `A i`, then `maxTensorSupport T` is covered by coordinate subsets `C j` whose `j`-projections have total cardinality at most `r`.
3. **Diagonal Tensor Slice Rank and Sharpness Witnesses**:
- `HasTensorSliceRankLe.diag_card_le` and `tensorSliceRank_diag_eq_card`: for `2 ≤ |ι|`, diagonal tensors on `ι → B` over a field `K` have slice rank `Fintype.card B`.
- `tensorSliceRank_diag_finThree_eq_two`, `tensorSliceRank_diag_finOne_sharp`, and `sInf_cover_maxTensorSupport_witness`: concrete non-vacuity and sharpness witnesses.

**Main declarations**

- `IsTensorSliceAt`, `isTensorSliceAt_def`, `isTensorSliceAt_zero`, `isTensorSliceAt_smul`, `isTensorSliceAt_iff_exists_indep`
- `IsTensorSlice`, `isTensorSlice_def`, `isTensorSlice_iff`, `isTensorSlice_zero`
- `HasTensorSliceRankLe`, `hasTensorSliceRankLe_def`, `HasTensorSliceRankLe.mono`, `hasTensorSliceRankLe_zero_iff`, `hasTensorSliceRankLe_add`, `hasTensorSliceRankLe_iff_exists_coordCounts`, `hasTensorSliceRankLe_card_of_index`, `hasTensorSliceRankLe_card`, `hasTensorSliceRankLe_finThree_iff`, `hasTensorSliceRankLe_comp_coordEquiv`
- `tensorSliceRank`, `tensorSliceRank_def`, `hasTensorSliceRankLe_tensorSliceRank`, `tensorSliceRank_le_iff`, `le_tensorSliceRank_iff`, `tensorSliceRank_le_card`, `tensorSliceRank_zero`, `tensorSliceRank_eq_zero_iff`, `tensorSliceRank_pos_iff`, `tensorSliceRank_eq_one_of_isTensorSlice`, `tensorSliceRank_add_le`, `tensorSliceRank_finThree_eq`, `tensorSliceRank_comp_coordEquiv`
- `tensorSupport`, `tensorSupport_def`, `mem_tensorSupport`, `maxTensorSupport`, `maxTensorSupport_def`, `mem_maxTensorSupport`, `mem_maxTensorSupport_iff_maximal`, `maxTensorSupport_subset_tensorSupport`
- `HasTensorSliceRankLe.exists_cover_maxTensorSupport`, `exists_cover_maxTensorSupport_le_tensorSliceRank`, `coverMaxTensorSupportCardSet_nonempty`, `sInf_cover_maxTensorSupport_le_tensorSliceRank`
- `HasTensorSliceRankLe.diag_card_le`, `tensorSliceRank_diag_eq_card`
- `tensorSliceRank_diag_finThree_eq_two`, `tensorSliceRank_diag_finOne_sharp`, `sInf_cover_maxTensorSupport_witness`

**Literature-linked results**

- *theorem, close match* — Subadditivity, diagonal slice-rank equality, and functional maximal-support covering upper bounds for multi-indexed tensor slice rank over fields. (43 declarations; Landsberg 2011; Naslund & Sawin 2017)

**Sources**: [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*; [Landsberg 2011](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Naslund & Sawin 2017](https://doi.org/10.1017/fms.2017.12), *Upper Bounds for Sunflower-Free Sets*


### General Order-`k` Tensor Slice Rank, Triangular Two-Tensors, and Boolean Inner Products

`PaperLib.Combinatorics.PolynomialMethod.TriangularTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PolynomialMethod/TriangularTensor.lean) · 57 public theorems · 9 definitions · 1,314 lines

This module develops slice rank for order-`k` tensors `T : (Fin k → A) → F`, specializes to two-tensors `T : A → B → F` and triangular two-tensors `T : A → A → F` over linearly ordered index sets, and proves a polynomial-method slice-rank upper bound for products of affine Boolean inner products.

**Main declarations**

- `Tensor.IsSlice`, `Tensor.isSlice_def`, `Tensor.isSlice_iff`
- `Tensor.IsDiagonal`, `Tensor.isDiagonal_def`, `Tensor.isDiagonal_iff`
- `Tensor.HasSliceRankLe`, `Tensor.hasSliceRankLe_def`, `Tensor.hasSliceRankLe_iff`, `Tensor.HasSliceRankLe.mono`, `Tensor.hasSliceRankLe_zero_iff`, `Tensor.hasSliceRankLe_card`, `Tensor.hasSliceRankLe_of_equiv`
- `Tensor.sliceRank`, `Tensor.sliceRank_def`, `Tensor.hasSliceRankLe_sliceRank`, `Tensor.sliceRank_le_iff`, `Tensor.le_sliceRank_iff`, `Tensor.sliceRank_le_card`, `Tensor.sliceRank_zero`, `Tensor.sliceRank_eq_of_equiv`
- `Tensor.hasSliceRankLe_three_iff`, `Tensor.sliceRank_three_eq`, `Tensor.HasSliceRankLe.diag_card_le`, `Tensor.sliceRank_eq_card_of_isDiagonal`
- `HasSliceRankLe₂`, `hasSliceRankLe₂_def`, `hasSliceRankLe₂_iff`, `HasSliceRankLe₂.mono`, `hasSliceRankLe₂_zero_iff`, `hasSliceRankLe₂_transpose`, `hasSliceRankLe₂_card_left`, `hasSliceRankLe₂_card_right`
- `sliceRank₂`, `sliceRank₂_def`, `hasSliceRankLe₂_sliceRank₂`, `sliceRank₂_le_iff`, `le_sliceRank₂_iff`, `sliceRank₂_le_card_left`, `sliceRank₂_le_card_right`, `sliceRank₂_transpose`
- `Tensor.hasSliceRankLe_two_iff`, `Tensor.sliceRank_two_eq`
- `IsLowerTriangularTensor`, `isLowerTriangularTensor_def`, `isLowerTriangularTensor_iff`, `isLowerTriangularTensor_iff_ne_le`, `IsUpperTriangularTensor`, `isUpperTriangularTensor_def`, `isUpperTriangularTensor_iff`, `isUpperTriangularTensor_iff_ne_ge`, `IsTriangularTensor`, `isTriangularTensor_def`, `isTriangularTensor_iff`
- `sliceRank₂_eq_card_of_isTriangular`, `Tensor.sliceRank_two_eq_card_of_isTriangular`
- `hasSliceRankLe₂_prod_dotProduct_add`, `sliceRank₂_prod_dotProduct_add_le`, `sliceRank₂_prod_dotProduct_add_right_le`
- `sliceRank₂_lowerTriangular_finThree_rat`, `sliceRank₂_upperTriangular_finThree_zmod5`, `sliceRank₂_strictLowerTriangular_finTwo_eq_one`, `tensor_zero_finThree_isDiagonal_and_sliceRank_zero`, `tensor_const_finOne_isDiagonal_and_sliceRank_one`, `sliceRank₂_prod_dotProduct_add_witness`

**Literature-linked results**

- *theorem, close match* — Equivalence of two-tensor slice rank over fields with matrix rank, full slice rank of nonzero diagonal triangular two-tensors, and Boolean inner-product slice-rank bounds. (57 declarations; Landsberg 2011; Naslund & Sawin 2017; Alon 1999)

**Sources**: [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*; [Landsberg 2011](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Naslund & Sawin 2017](https://doi.org/10.1017/fms.2017.12), *Upper Bounds for Sunflower-Free Sets*; [Alon 1999](https://doi.org/10.1017/s0963548398003411), *Combinatorial Nullstellensatz*


### Vanishing-Subspace Trilinear Slice Rank

`PaperLib.Combinatorics.PolynomialMethod.TrilinearSliceRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PolynomialMethod/TrilinearSliceRank.lean) · 41 public theorems · 12 definitions · 952 lines

Flags: 1 formalization caveat

This module develops the Tao–Sawin vanishing-subspace formulation of slice rank for trilinear forms over a field, proves its equivalence with coordinate slice decompositions, and establishes pullback, tensor-pushforward, and scalar-extension monotonicity under standard Lean axioms.

**Main declarations**

- `LinearMap.compl₁₂₃`, `LinearMap.compl₁₂₃_def`, `LinearMap.IsVanishingTriple`, `LinearMap.HasTrilinearSliceRankLe`, `LinearMap.trilinearSliceRank`
- `LinearMap.trilinearSliceRank_comp_le`, `LinearMap.trilinearSliceRank_equiv_eq`, `LinearMap.hasTrilinearSliceRankLe_iff_exists_sliceSum`, `LinearMap.sliceRank_basis_eq_trilinearSliceRank`
- `LinearMap.trilinearBaseChange`, `LinearMap.trilinearSliceRank_baseChange_le`
- `TensorProduct.trilinearForm`, `TensorProduct.trilinearForm_map`, `TensorProduct.trilinearSliceRank_map_le`
- `LinearMap.trilinearSliceRank_zero_finTwo_rat`, `LinearMap.trilinearSliceRank_diagTrilinearForm_finTwo_rat`

**Literature-linked results**

- *theorem, close match* — Equivalence between vanishing-subspace trilinear slice rank and coordinate slice rank on finite-dimensional spaces, pullback/base-change monotonicity, and diagonal evaluations. (41 declarations; Landsberg 2011; Naslund & Sawin 2017)

**Sources**: [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*; [Landsberg 2011](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Naslund & Sawin 2017](https://doi.org/10.1017/fms.2017.12), *Upper Bounds for Sunflower-Free Sets*


### Diagonal Zero-Sum Capacity in Bounded-Exponent Finite Abelian Groups

`PaperLib.Combinatorics.PolynomialMethod.ZeroSumDiagonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PolynomialMethod/ZeroSumDiagonal.lean) · 10 public theorems · 2 definitions · 1,194 lines

Flags: 1 formalization caveat

This module proves the Blasiak–Church–Cohn–Grochow–Naslund–Sawin–Umans (2017) exponential upper bound for diagonal zero-sum triple systems `u, v, w : J → H` (`u a + v b + w c = 0 ↔ a = b ∧ b = c`) in finite abelian groups `H` of bounded exponent.

**Main declarations**

- `AddCommGroup.diagZeroSumCap`, `AddCommGroup.diagZeroSumCap_def`, `AddCommGroup.diagZeroSumCap_le_card`, `AddCommGroup.exists_diag_zeroSum_eq_diagZeroSumCap`, `AddCommGroup.card_le_diagZeroSumCap`.
- `AddCommGroup.card_le_three_mul_card_mul_one_sub_pow_of_diag_zeroSum`.
- `AddCommGroup.stppExponentSaving`, `AddCommGroup.stppExponentSaving_def`, `AddCommGroup.stppExponentSaving_pos_lt_one`.
- `AddCommGroup.card_le_three_mul_card_rpow_of_diagZeroSum`, `AddCommGroup.diagZeroSumCap_le_three_mul_card_rpow`.

**Literature-linked results**

- *theorem, close match* — Exponential |H|^(1 - c_M) upper bounds on diagonal zero-sum triple systems in finite abelian groups of exponent dividing M >= 2. (10 declarations; Cohn, Kleinberg, Szegedy & Umans 2005; Alon, Shpilka & Umans 2012; Meshulam 1995)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Cohn, Kleinberg, Szegedy & Umans 2005](https://doi.org/10.1109/sfcs.2005.39), *Group-theoretic Algorithms for Matrix Multiplication*; [Alon, Shpilka & Umans 2012](https://doi.org/10.1007/s00037-013-0060-1), *On Sunflowers and Matrix Multiplication*; [Meshulam 1995](https://doi.org/10.1016/0097-3165(95)90024-1), *On subsets of finite abelian groups with no 3-term arithmetic progressions*


