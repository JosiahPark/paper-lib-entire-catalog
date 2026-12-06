# Denumerant

Area `PaperLib.NumberTheory.Denumerant` of DeepMind's PaperLib: 7 modules, 157 public theorems, 20 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Asymptotics` | 21 | Quasipolynomiality and Schur's Asymptotic Theorem for Linear Denumerants |
| `Basic` | 28 | Linear and Bounded Denumerants |
| `Binner` | 22 | Denumerant Recursion, Fractional-Part Identities, and Binner's Reduction |
| `ConstantTerm` | 11 | Constant Term Method for Denumerants and Partial Fractions |
| `KeyTransformation` | 30 | Underlined Constant Terms and Xin–Zhang Key Transformation |
| `Popoviciu` | 11 | Popoviciu's Two-Variable Denumerant Theorem and Coprime Modular Residue Sums |
| `Residue` | 34 | Sylvester's Denumerant: Generating Series, Laurent Extraction, and Complex Residue Formula |

### Quasipolynomiality and Schur's Asymptotic Theorem for Linear Denumerants

`PaperLib.NumberTheory.Denumerant.Asymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Denumerant/Asymptotics.lean) · 21 public theorems · 2 definitions · 767 lines

Residue-class quasipolynomiality, Schur's asymptotic formula, power-saving error bounds, eventual positivity, and low-dimensional examples for `Nat.linearDenumerant`.

**Main declarations**

- `Nat.binomPoly`, `Nat.binomPoly_def`, `Nat.binomPoly_natDegree`, `Nat.binomPoly_leadingCoeff`, `Nat.binomPoly_eval_nat`: rational binomial polynomials and natural-number evaluations.
- `Nat.linearDenumerant_smul_left`, `Nat.linearDenumerant_mul_lcm_add`: uniform positive scaling and LCM block decomposition for `Nat.linearDenumerant`.
- `Nat.denumerantQuasiPoly`, `Nat.denumerantQuasiPoly_def`, `Nat.denumerantQuasiPoly_eval_nat`, `Nat.denumerantQuasiPoly_unique`, `Nat.denumerantQuasiPoly_natDegree_le`, `Nat.denumerantQuasiPoly_eval_zero`, `Nat.denumerantQuasiPoly_coeff_top`, `Nat.denumerantQuasiPoly_natDegree_eq_of_gcd_eq_one`, `Nat.denumerantQuasiPoly_leadingCoeff_of_gcd_eq_one`: residue-class quasipolynomials modulo `M = Finset.univ.lcm a`, uniqueness, constant term, top coefficient, and coprime degree.
- `Nat.tendsto_linearDenumerant_div_pow`, `Nat.exists_abs_linearDenumerant_sub_le`, `Nat.eventually_linearDenumerant_pos`: Schur's asymptotic theorem, $O(b^{n-2})$ remainder bound (`2 ≤ n`), and eventual positivity `0 < linearDenumerant a b` (`1 ≤ n`).
- `Nat.denumerantQuasiPoly_two_three`, `Nat.linearDenumerant_two_three_six_mul_add_one`, `Nat.denumerantQuasiPoly_one_two_three`, `Nat.linearDenumerant_one_two_three_six_mul`: concrete evaluations for `(2, 3)` and `(1, 2, 3)`.

**Sources**: [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Beck, Gessel & Komatsu 2001](https://doi.org/10.37236/1592), *The Polynomial Part of a Restricted Partition Function Related to the Frobenius Problem*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*


### Linear and Bounded Denumerants

`PaperLib.NumberTheory.Denumerant.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Denumerant/Basic.lean) · 28 public theorems · 6 definitions · 830 lines

Flags: 1 formalization caveat

This module develops the foundational counting theory of linear and box-bounded denumerants—the cardinalities of non-negative integer solution sets to a single linear Diophantine equation `∑ i, a i * x i = b` with non-negative coefficients `a : Fin n → ℕ` and integer target `b : ℤ`.

**Main declarations**

- `Nat.linearDenumerantSet`, `Nat.linearDenumerant`: solution set `{x : Fin n → ℕ | ∑ i, (a i : ℤ) * (x i : ℤ) = b}` and its cardinality `linearDenumerant a b`, with finiteness (`Nat.finite_linearDenumerantSet`), finite filter formula (`Nat.linearDenumerant_eq_card_filter`), vanishing for negative targets (`Nat.linearDenumerant_of_neg`), and uniqueness at zero (`Nat.linearDenumerant_zero`).
- `Nat.boundedDenumerantSet`, `Nat.boundedDenumerant`: box-constrained solution set `{x : Fin n → ℕ | (∀ i, x i < d i) ∧ ∑ i, (a i : ℤ) * (x i : ℤ) = b}` and its cardinality, with finiteness (`Nat.finite_boundedDenumerantSet`), filter formula (`Nat.boundedDenumerant_eq_card_filter`), vanishing bounds (`Nat.boundedDenumerant_of_neg`, `Nat.boundedDenumerant_of_gt_sum`), and binary two-step recursion (`Nat.boundedDenumerant_two_step`).
- `Nat.truncChoose`: truncated binomial coefficient `if (m : ℤ) ≤ k then k.toNat.choose m else 0`.
- `Nat.linearDenumerant_const_one`, `Nat.linearDenumerant_const_one_eq_ite`: stars-and-bars evaluation for unit coefficients `a = fun _ ↦ 1`.
- `Nat.boundedDenumerant_eq_alternating_sum`, `Nat.boundedDenumerant_eq_sum_powersetCard`: inclusion-exclusion identity expressing a box-bounded denumerant as an alternating sum of unbounded linear denumerants.
- `Nat.linearDenumerant_eq_sum_bounded`: Euclidean block decomposition reducing `a` to `fun i ↦ d i * a i` over residue representatives `t i < d i`.
- `Nat.prod_dvd_lcm_pow`, `Nat.sum_boundedDenumerant_lcm_eq`: divisibility and coprime residue-fiber sum formula over the period `M = Finset.univ.lcm a`.
- `Nat.linearDenumerant_witness_fin_two`: concrete benchmark evaluations on `Fin 2`.

**Sources**: [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Beck, Gessel & Komatsu 2001](https://doi.org/10.37236/1592), *The Polynomial Part of a Restricted Partition Function Related to the Frobenius Problem*


### Denumerant Recursion, Fractional-Part Identities, and Binner's Reduction

`PaperLib.NumberTheory.Denumerant.Binner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Denumerant/Binner.lean) · 22 public theorems · 1 definitions · 813 lines

This module extends `PaperLib.NumberTheory.Diophantine.GeneralizedFrobenius` (`Nat.denumerant`) with cardinality bridges, base evaluations on `Fin 0` and `Fin 1`, strictly positive ternary solution counts, `Fin.snoc` and ternary recursion formulas for integer and natural targets, fractional-part and compounded-floor identities, and **Binner's pairwise-coprime reduction** for ternary denumerants.

**Main declarations**

- `Nat.denumerant_eq_natCard`, `Nat.denumerant_fin_zero`, `Nat.denumerant_fin_one`, `Nat.denumerant_fin_one_natCast`, `Nat.denumerant_fin_three_eq_ncard`, `Nat.denumerant_pos_fin_three_eq`: cardinality bridges and low-arity evaluations for `Nat.denumerant`.
- `Nat.denumerant_snoc`, `Nat.denumerant_snoc_of_le`, `Nat.denumerant_fin_three_eq_sum`, `Nat.denumerant_fin_three_eq_sum_of_le`: head/tail recursion over `Fin.snoc` and `Fin 3`.
- `Int.fract_intCast_div_eq_emod`, `Int.fract_natCast_sub_div`, `Int.fract_mul_div_eq_of_modEq`, `Int.floor_div_natCast_div`: fractional-part and compounded floor identities.
- `Nat.binner_gcds_pairwise_coprime`, `Nat.binner_reduced_pairwise_coprime`, `Nat.exists_binner_inverses`, `Int.binner_dvd_sub`, `Nat.binner_coord_decomp`, `Nat.binnerSolEquiv`, `Nat.binnerSolEquiv_apply`, `Nat.binnerSolEquiv_symm_apply`, `Nat.denumerant_binner_reduction`: Binner's pairwise-coprime reduction for ternary denumerants.

**Sources**: [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Beck, Gessel & Komatsu 2001](https://doi.org/10.37236/1592), *The Polynomial Part of a Restricted Partition Function Related to the Frobenius Problem*; [Xin 2004](https://doi.org/10.37236/1811), *A Fast Algorithm for MacMahon's Partition Analysis*


### Constant Term Method for Denumerants and Partial Fractions

`PaperLib.NumberTheory.Denumerant.ConstantTerm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Denumerant/ConstantTerm.lean) · 11 public theorems · 3 definitions · 1,071 lines

This module develops the foundational univariate constant term method over a field `K`: geometric series expansions in `LaurentSeries K`, the generating-function constant-term formula for Sylvester's denumerant `Nat.denumerant`, coprimality and partial fraction decompositions for denominators `X^m * ∏ i, (1 - z_i X^{a_i})`, constant-term extraction from partial fractions, and the exponential Todd constant-term identity for `(exp(h₃ s) - exp(h₄ s)) / ((1 - exp(h₁ s)) * (1 - exp(h₂ s)))`.

**Main declarations**

- `LaurentSeries.one_sub_smul_single_mul_mk`, `LaurentSeries.inv_one_sub_smul_single`, `LaurentSeries.inv_one_sub_smul_single_neg`: geometric series expansion of `(1 - z X^a)⁻¹` and negative-power identity for `(1 - z X^{-a})⁻¹` in `LaurentSeries`.
- `Nat.sum_weighted_denumerant_eq_constTerm`, `Nat.denumerant_eq_constTerm_laurentSeries`: constant-term formulas expressing weighted solution sums and `Nat.denumerant a n` as `LaurentSeries.constTerm (single (-n) 1 * ∏ i, (1 - z i • single (a i : ℤ) 1)⁻¹)`.
- `Polynomial.isCoprime_one_sub_C_mul_X_pow`, `Polynomial.isCoprime_X_pow_one_sub_C_mul_X_pow`: coprimality criteria for `1 - C z * X ^ a`.
- `RatFunc.partialFraction_one_sub_C_mul_X_pow`, `RatFunc.partialFraction_coeff_unique`, `LaurentSeries.constTerm_algebraMap_ratFunc_partialFraction`: partial fraction decomposition of `N(X) / (X^m ∏ i, (1 - z_i X^{a_i}))`, modular characterization of `A_i(X)`, and constant-term evaluation `P(0) + ∑ i, A_i(0)`.
- `LaurentSeries.constTerm_exp_diff_div_one_sub`: constant term evaluation of `(exp(h₃ s) - exp(h₄ s)) / ((1 - exp(h₁ s)) * (1 - exp(h₂ s)))`.

**Sources**: [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Xin 2004](https://doi.org/10.37236/1811), *A Fast Algorithm for MacMahon's Partition Analysis*; [Beck, Gessel & Komatsu 2001](https://doi.org/10.37236/1592), *The Polynomial Part of a Restricted Partition Function Related to the Frobenius Problem*


### Underlined Constant Terms and Xin–Zhang Key Transformation

`PaperLib.NumberTheory.Denumerant.KeyTransformation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Denumerant/KeyTransformation.lean) · 30 public theorems · 6 definitions · 1,044 lines

Flags: 1 formalization caveat

This module develops the underlined single-factor partial fraction extraction operator `RatFunc.underlinedConstTerm` and proves Xin–Zhang's key transformation for rational functions modulo `1 - z X^a` over an arbitrary field `K`.

**Main declarations**

- `RatFunc.underlinedModPoly`, `RatFunc.underlinedConstTerm`: the canonical partial-fraction numerator polynomial `A(X)` of degree `< a` satisfying `A(X) ≡ F(X) (mod 1 - z X^a)` and its constant term `A(0)`.
- `RatFunc.underlinedModPoly_eq_of_dvd`, `RatFunc.underlinedConstTerm_eq_eval_zero_of_dvd`: modular uniqueness characterizations.
- `RatFunc.underlinedConstTerm_zero`, `RatFunc.underlinedConstTerm_neg`, `RatFunc.underlinedConstTerm_smul`, `RatFunc.underlinedConstTerm_add`, `RatFunc.underlinedConstTerm_sub`, `RatFunc.underlinedConstTerm_eq_of_sub_dvd`: algebraic laws and modular congruence.
- `LaurentSeries.constTerm_eq_sum_underlinedConstTerm`, `RatFunc.sum_underlinedConstTerm_eq_eval_zero_of_proper`, `RatFunc.underlinedConstTerm_eq_neg_sum_of_proper`: constant-term decomposition into underlined single-factor terms and cancellation for proper fractions.
- `RatFunc.substXPow`, `RatFunc.invXHom`, `RatFunc.substZPow`: algebra endomorphisms `λ ↦ λ^m`, `λ ↦ λ⁻¹`, and `λ ↦ λ^u` on `K⟮X⟯`.
- `RatFunc.underlinedConstTerm_substXPow`, `RatFunc.underlinedConstTerm_invX`, `RatFunc.underlinedConstTerm_keyTransform`: invariance of `underlinedConstTerm` under `λ ↦ λ^u`, `z ↦ z^{1/u}` whenever `gcd(u, a) = 1`.

**Sources**: [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Xin 2004](https://doi.org/10.37236/1811), *A Fast Algorithm for MacMahon's Partition Analysis*; [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*


### Popoviciu's Two-Variable Denumerant Theorem and Coprime Modular Residue Sums

`PaperLib.NumberTheory.Denumerant.Popoviciu` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Denumerant/Popoviciu.lean) · 11 public theorems · 0 definitions · 617 lines

This module proves **Popoviciu's theorem** giving the closed-form evaluation of the two-variable denumerant `Nat.denumerant ![a, b] (n : ℤ)` in both rational modular-residue form (`Nat.denumerant_pair_eq_popoviciu_rat`) and real fractional-part form (`Nat.denumerant_pair_eq_popoviciu`), together with the non-divisibility vanishing criterion (`Nat.denumerant_pair_eq_zero_of_not_dvd`), complete and partial coprime modular residue sum identities (`Int.sum_emod_coprime_period`, `Int.sum_emod_coprime_period_rat`, `Int.sum_emod_coprime_partial_bounds`), and concrete numerical evaluations.

**Main declarations**

- `Nat.denumerant_pair_eq_zero_of_not_dvd`: if `¬ Nat.gcd a b ∣ n`, then `Nat.denumerant ![a, b] (n : ℤ) = 0`.
- `Nat.denumerant_pair_eq_popoviciu_rat`: rational modular-residue form of Popoviciu's theorem for `Nat.denumerant ![a, b] (n : ℤ)` when `Nat.gcd a b ∣ n`.
- `Nat.denumerant_pair_eq_popoviciu`: real fractional-part form of Popoviciu's theorem.
- `Nat.exists_popoviciu_inverses`: Bézout existence of the modular inverses `β` and `α`.
- `Int.sum_emod_coprime_period`, `Int.sum_emod_coprime_period_rat`: exact full-period sums `∑ i ∈ Finset.range m, ((k + i * s) % m)` when `IsCoprime s (m : ℤ)` and `0 < m`.
- `Int.sum_emod_coprime_partial_bounds`: tight rational lower and upper bounds on partial sums `∑ i ∈ Finset.range (r + 1), ((k + i * s) % m)` for `r < m`.
- `Nat.denumerant_two_three_five`, `Nat.denumerant_two_four_three`, `Nat.denumerant_six_ten_fifteen_thirty`, `Nat.denumerant_six_ten_fifteen_twenty_nine`: concrete numerical evaluations.

**Sources**: [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Beck, Gessel & Komatsu 2001](https://doi.org/10.37236/1592), *The Polynomial Part of a Restricted Partition Function Related to the Frobenius Problem*; [Xin 2004](https://doi.org/10.37236/1811), *A Fast Algorithm for MacMahon's Partition Analysis*


### Sylvester's Denumerant: Generating Series, Laurent Extraction, and Complex Residue Formula

`PaperLib.NumberTheory.Denumerant.Residue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Denumerant/Residue.lean) · 34 public theorems · 2 definitions · 639 lines

This module extends the canonical Sylvester denumerant `Nat.denumerant` and generating series `Nat.denumerantSeries` (`PaperLib.NumberTheory.Diophantine.GeneralizedFrobenius`) with:

- equivalences bridging `Nat.denumerant` to `Nat.linearDenumerant`, `Finset.weightedFinsuppAntidiag`, and bounded finite-box filter counts;
- unit-weight weak composition evaluations (`Nat.denumerant_const_one`), deletion recurrences (`Nat.denumerant_option_add`, `Nat.denumerant_option_of_lt`), and `Option` generating-series identities;
- formal Laurent series constant-term and residue extraction in $R\llparenthesis X \rrparenthesis$;
- complex analyticity of $\prod_{i \in \iota} (1 - z^{a_i})^{-1}$ at $z = 0$, identification of its Taylor series at $0$ with `Nat.denumerantSeries ℂ a`, and the residue formula $\mathrm{Res}_{z = 0} \bigl(z^{-n - 1} / \prod_{i \in \iota} (1 - z^{a_i})\bigr) = \mathrm{denumerant}\ a\ n$.

**Main declarations**

- `Nat.denumerant_eq_linearDenumerant`, `Nat.denumerantWeightedEquiv`, `Nat.denumerant_pnat_eq_card_weightedFinsuppAntidiag`, `Nat.denumerant_eq_card_filter`: canonical bridges between `Nat.denumerant`, `Nat.linearDenumerant`, and `Finset.weightedFinsuppAntidiag`.
- `Nat.denumerant_congr`, `Nat.denumerant_empty`, `Nat.denumerant_unique`, `Nat.denumerant_unique_natCast`, `Nat.denumerant_const_one`, `Nat.denumerant_fin_succ_const_one`, `Nat.denumerant_option_add`, `Nat.denumerant_option_of_lt`, `Nat.denumerant_two_three_six`, `Nat.denumerant_two_three_one`: base cases, weak compositions, deletion recurrence, and concrete evaluations.
- `Nat.constantCoeff_denumerantSeries`, `Nat.map_denumerantSeries`, `Nat.denumerantSeries_pnat_eq_prod_expand`, `Nat.denumerantSeries_mul_prod`, `Nat.isUnit_denumerantSeries`, `Nat.denumerantSeries_option_mul_one_sub`: generating series structure and `Expand` factorization.
- `Nat.coeff_zero_single_mul_denumerantSeries`, `Nat.coeff_zero_single_neg_mul_denumerantSeries`, `Nat.coeff_zero_single_pos_mul_denumerantSeries`, `Nat.coeff_zero_single_sub_mul_denumerantSeries`, `Nat.coe_denumerantSeries_eq_inv_prod`, `Nat.coeff_neg_one_single_div_prod_one_sub`: formal Laurent constant-term and residue extraction.
- `Nat.analyticAt_inv_prod_one_sub_pow_zero`, `Nat.taylorSeries_inv_prod_one_sub_pow_zero`, `Nat.iteratedDeriv_inv_prod_one_sub_pow_zero`, `Nat.residue_zpow_div_prod_one_sub_zero`, `Nat.residue_zpow_div_prod_one_sub_zero_of_nonneg`, `Nat.residue_zpow_sub_one_div_prod_one_sub_zero`, `Nat.residue_natCast_sub_one_zpow_div_prod_one_sub_zero`: complex analytic Taylor bridge and residue extraction at `0`.

**Sources**: [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Beck, Gessel & Komatsu 2001](https://doi.org/10.37236/1592), *The Polynomial Part of a Restricted Partition Function Related to the Frobenius Problem*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*


