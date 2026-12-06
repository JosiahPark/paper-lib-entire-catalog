# Real

Area `PaperLib.NumberTheory.Real` of DeepMind's PaperLib: 10 modules, 349 public theorems, 37 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdjoinSqrt` | 26 | Real Quadratic Radical Extensions and Prime-Root Towers |
| `Besicovitch` | 11 | Besicovitch's Linear Independence Theorem and Square-Root Span Dimension |
| `BesicovitchNthRoot` | 8 | Arbitrary-Degree Radical Towers and Besicovitch's `m`-th Root Theorem |
| `Irrational` | 15 | Irrationality and Rational Linear Combinations in ℝ |
| `MetallicRatio` | 50 | Metallic Ratios and Real Quadratic Units |
| `MultiplicativeSubgroup` | 38 | Finitely Generated Multiplicative Subgroups of `ℝˣ` and Independent Logarithmic Extensions |
| `PlasticRatio` | 76 | The Plastic Constant and the Padovan–Perrin Linear Recurrence |
| `QuadraticSubfield` | 56 | Concrete Rational Quadratic Subfields ℚ(√d) ⊆ ℝ |
| `RadicalIndependence` | 2 | Linear Independence of Positive Rational-Root Radicals of Natural Numbers |
| `SupergoldenRatio` | 67 | The Supergolden Ratio and the Narayana Linear Recurrence |

### Real Quadratic Radical Extensions and Prime-Root Towers

`PaperLib.NumberTheory.Real.AdjoinSqrt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Real/AdjoinSqrt.lean) · 26 public theorems · 2 definitions · 395 lines

Given a subfield `F` of `ℝ` and a nonnegative element `r ∈ F` whose real square root `√r` does not lie in `F`, the set `{a + b * √r | a, b ∈ F}` forms a subfield `F.adjoinSqrt hrF hr0 hd` of `ℝ` equal to the subfield closure of `F ∪ {√r}` and having unique `F`-coordinates `(a, b)`. Iterating this construction along any finite set `S` of prime numbers produces a subfield tower `F_S ⊆ ℝ` that contains the square roots of precisely those squarefree natural numbers whose prime factors all belong to `S`. Inducting along these prime-root towers yields the `ℚ`-linear independence of the `2 ^ |S|` squarefree radical products `T ↦ √(∏ q ∈ T, q)` for `T ⊆ S`.

**Main declarations**

- `Subfield.right_eq_zero_of_add_mul_sqrt_eq_zero`, `Subfield.left_eq_zero_of_add_mul_sqrt_eq_zero`, `Subfield.add_mul_sqrt_eq_zero_iff`, `Subfield.add_mul_sqrt_eq_iff`: uniqueness of `F`-linear coordinates in `{a + b * √r | a, b ∈ F}` when `√r ∉ F`.
- `Subfield.sq_sub_mul_sq_eq_zero_iff`, `Subfield.inv_add_mul_sqrt`: nonvanishing of the quadratic norm `a ^ 2 - b ^ 2 * r` and explicit rationalized inverse of `a + b * √r`.
- `Subfield.adjoinSqrt`, `Subfield.mem_adjoinSqrt_iff`, `Subfield.le_adjoinSqrt`, `Subfield.subset_adjoinSqrt`, `Subfield.sqrt_mem_adjoinSqrt`, `Subfield.adjoinSqrt_eq_closure`: the quadratic extension subfield `F(√r) ⊆ ℝ` and its universal closure characterization.
- `Subfield.adjoinSqrtNat`, `Subfield.adjoinSqrtNat_def`, `Subfield.mem_adjoinSqrtNat_iff`, `Subfield.le_adjoinSqrtNat`, `Subfield.subset_adjoinSqrtNat`, `Subfield.sqrt_mem_adjoinSqrtNat`, `Subfield.adjoinSqrtNat_eq_closure`: specialization of `Subfield.adjoinSqrt` to natural radicands `d : ℕ`.
- `Subfield.sqrt_natCast_notMem_of_prime_notMem`, `Subfield.prime_dvd_of_squarefree_of_sqrt_mem_adjoinSqrtNat`: non-membership of `√p` in `F` for a prime `p ∉ S` and squarefree radical descent across a prime quadratic step `F(√p) / F`.
- `Real.sqrt_prod_natCast`, `Real.sqrt_prod_mem_of_subset`, `Real.exists_subfield_of_primes`, `Real.exists_subfield_sqrt_primes_iff`: prime-root subfield towers controlling squarefree square roots in `ℝ`.
- `Real.sum_powerset_insert_sqrt_prod`, `Real.eq_zero_of_sum_powerset_sqrt_prod_eq_zero`, `Real.linearIndependent_sqrt_prod_powerset`: `ℚ`-linear independence of subset-product square roots over a finite set of primes.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Besicovitch 1940](https://doi.org/10.1112/jlms/s1-15.1.3), *On the Linear Independence of Fractional Powers of Integers*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Mordell 1953](https://doi.org/10.2140/pjm.1953.3.625), *On the linear independence of algebraic numbers*


### Besicovitch's Linear Independence Theorem and Square-Root Span Dimension

`PaperLib.NumberTheory.Real.Besicovitch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Real/Besicovitch.lean) · 11 public theorems · 1 definitions · 228 lines

Every injective family of square-free natural numbers has `ℚ`-linearly independent real square roots (Besicovitch's theorem in degree `2`). Combining this with canonical square-free decompositions over `ℕ` (`Nat.sqfreeCore`) and `ℚ` (`Rat.squarefreePart`) yields complete `iff` criteria for the `ℚ`-linear independence of families `i ↦ √(n i)` and `i ↦ √(q i)`, an explicit `ℚ`-basis of the span of `{√1, …, √N}` indexed by `Nat.sqfreeCoresUpTo N`, and the exact dimension formula counting square-free integers in `{1, …, N}`.

**Main declarations**

- `Real.linearIndependent_sqrt_of_squarefree`: Besicovitch's theorem for square roots of an injective family of square-free natural numbers.
- `Real.linearIndependent_sqrt_of_squarefree_iff`: for a square-free family `l : ι → ℕ`, `LinearIndependent ℚ (fun i ↦ √(l i : ℝ)) ↔ Function.Injective l`.
- `Real.linearIndependent_sqrt_natCast_iff`: `LinearIndependent ℚ (fun i ↦ √(n i : ℝ))` holds if and only if every `n i` is positive and `i ↦ (n i).sqfreeCore` is injective.
- `Real.linearIndependent_sqrt_ratCast_iff`: `LinearIndependent ℚ (fun i ↦ √(q i : ℝ))` holds if and only if every `q i` is positive and `i ↦ (q i).squarefreePart` is injective.
- `Real.exists_linearIndependent_sqrt_fin_two`, `Real.exists_not_linearIndependent_sqrt_pos_fin_two`: non-vacuity and non-tautology witnesses on `Fin 2`.
- `Real.linearIndependent_sqrt_sqfreeCoresUpTo`, `Real.span_sqrt_Icc_eq_span_sqrt_sqfreeCoresUpTo`: `ℚ`-linear independence and spanning reduction of `{√1, …, √N}` to `Nat.sqfreeCoresUpTo N`.
- `Real.basisSqrtSqfreeCoresUpTo`, `Real.basisSqrtSqfreeCoresUpTo_apply_coe`: explicit `ℚ`-basis of `Submodule.span ℚ ((fun n : ℕ ↦ √(n : ℝ)) '' (Finset.Icc 1 N : Set ℕ))` indexed by `Nat.sqfreeCoresUpTo N`.
- `Real.finrank_span_sqrt_Icc_eq_card_sqfreeCoresUpTo`, `Real.finrank_span_sqrt_Icc_eq_card_filter_squarefree`: exact `ℚ`-dimension of the span of `{√1, …, √N}` as the number of square-free integers in `{1, …, N}`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Niven 1956](https://doi.org/10.5948/9781614440116), *Irrational Numbers*; [Besicovitch 1940](https://doi.org/10.1112/jlms/s1-15.1.3), *On the Linear Independence of Fractional Powers of Integers*; [Mordell 1953](https://doi.org/10.2140/pjm.1953.3.625), *On the linear independence of algebraic numbers*


### Arbitrary-Degree Radical Towers and Besicovitch's `m`-th Root Theorem

`PaperLib.NumberTheory.Real.BesicovitchNthRoot` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Real/BesicovitchNthRoot.lean) · 8 public theorems · 9 definitions · 1,463 lines

Let `m ≥ 1` be a positive integer and `S` be a finite set of prime numbers. Working first at a single prime `q` over the cyclotomic base `ℚ(ζ_q) ⊆ ℂ` (which coincides with `ℚ` when `q = 2`), repeated extraction of `q`-th roots of primes produces a tower of pure degree-`q` Kummer extensions with no nontrivial `q`-th powers among prime-root monomials. Combining these prime-power radical fields in `ℝ` across all prime factors of `m` shows that the `ℚ`-subalgebra (equivalently subfield) generated by `{p ^ (1 / m) | p ∈ S}` has `ℚ`-dimension `m ^ |S|`. Consequently, the `m ^ |S|` radical products `∏ p ∈ S, p ^ (e p / m)` (`0 ≤ e p < m`) are linearly independent over `ℚ`, no nonzero multivariate polynomial of partial degree `< m` in each variable vanishes at `(p ^ (1 / m))_{p ∈ S}` (Besicovitch 1940, Corollary 1), and every family of prime-supported signed-exponent products satisfying Mondal's good-set conditions is linearly independent over `ℚ`.

**Main declarations**

- `Real.linearIndependent_prod_rpow_prime_lt`: `ℚ`-linear independence of the `m ^ |S|` products `e ↦ ∏ p : S, (p.1 : ℝ) ^ (((e p : ℕ) : ℝ) / (m : ℝ))` for any `0 < m` and finite set of primes `S`.
- `Real.eq_zero_of_mvPolynomial_aeval_rpow_eq_zero`: polynomial vanishing form (Besicovitch 1940, Corollary 1): any `P : MvPolynomial S ℚ` with `∀ p : S, P.degreeOf p < m` evaluating to `0` at `p ↦ (p.1 : ℝ) ^ (1 / (m : ℝ))` vanishes identically.
- `Real.IsGoodPrimeExp`, `Real.isGoodPrimeExp_def`, `Real.isGoodPrimeExp_iff`: Mondal's good-set predicate for signed-exponent prime-power families `v : ι → (ℕ →₀ ℤ)` modulo `m`.
- `Real.linearIndependent_prod_rpow_of_good`: `ℚ`-linear independence of any good family `i ↦ ∏ p ∈ (v i).support, (p : ℝ) ^ ((v i p : ℝ) / (m : ℝ))`.
- `Real.exists_isGoodPrimeExp_fin_two_cube`, `Real.exists_not_isGoodPrimeExp_dvd_fin_two`, `Real.exists_not_isGoodPrimeExp_congr_fin_two`: non-vacuity and sharpness witnesses for `Real.IsGoodPrimeExp` on `Fin 2`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Niven 1956](https://doi.org/10.5948/9781614440116), *Irrational Numbers*; [Besicovitch 1940](https://doi.org/10.1112/jlms/s1-15.1.3), *On the Linear Independence of Fractional Powers of Integers*; [Mordell 1953](https://doi.org/10.2140/pjm.1953.3.625), *On the linear independence of algebraic numbers*


### Irrationality and Rational Linear Combinations in ℝ

`PaperLib.NumberTheory.Real.Irrational` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Real/Irrational.lean) · 15 public theorems · 0 definitions · 155 lines

This module characterizes the prime subfield `(⊥ : Subfield ℝ)` as the image of `ℚ` in `ℝ`, relates irrationality of real numbers and square roots of squarefree natural numbers to non-membership in `(⊥ : Subfield ℝ)`, and establishes uniqueness of rational coefficients and `ℚ`-linear independence of `![1, α]` for irrational `α : ℝ`.

**Main declarations**

- `Subfield.mem_bot_iff_ratCast`: an element of `ℝ` lies in `(⊥ : Subfield ℝ)` iff it is a rational cast.
- `irrational_iff_notMem_bot_subfield`: `x : ℝ` is irrational iff `x ∉ (⊥ : Subfield ℝ)`.
- `Irrational.notMem_bot_subfield`: an irrational real number does not belong to `(⊥ : Subfield ℝ)`.
- `Squarefree.irrational_sqrt_natCast_iff`: for squarefree `n : ℕ`, `√n` is irrational iff `n ≠ 1`.
- `Squarefree.eq_one_of_sqrt_mem_bot`: if `n : ℕ` is squarefree and `√n ∈ (⊥ : Subfield ℝ)`, then `n = 1`.
- `Real.irrational_sqrt_three`: `√3` is irrational.
- `Real.sqrt_three_notMem_bot`: `√3 ∉ (⊥ : Subfield ℝ)`.
- `Real.irrational_sqrt_six`: `√6` is irrational.
- `Irrational.ratCast_add_ratCast_mul_eq_iff`: for irrational `α`, rational linear combinations `a₁ + b₁ * α` and `a₂ + b₂ * α` agree iff `a₁ = a₂ ∧ b₁ = b₂`.
- `Irrational.ratCast_add_ratCast_mul_eq_zero_iff`: for irrational `α`, `a + b * α = 0` with `a b : ℚ` iff `a = 0 ∧ b = 0`.
- `Irrational.irrational_ratCast_add_ratCast_mul_iff`: for irrational `α` and `a b : ℚ`, `a + b * α` is irrational iff `b ≠ 0`.
- `Irrational.linearIndependent_rat_one_pair`: for irrational `α`, `![1, α]` is `ℚ`-linearly independent.
- `Real.linearIndependent_rat_one_pair_iff`: `![1, α]` is `ℚ`-linearly independent iff `α` is irrational.
- `Real.exists_linearIndependent_rat_one_pair`: there exists `α : ℝ` with `![1, α]` `ℚ`-linearly independent.
- `Real.exists_not_linearIndependent_rat_one_pair`: there exists `α : ℝ` with `![1, α]` not `ℚ`-linearly independent.

**Sources**: [Niven 1956](https://doi.org/10.5948/9781614440116), *Irrational Numbers*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Baker 1975](https://doi.org/10.1017/cbo9780511565977), *Transcendental Number Theory*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*


### Metallic Ratios and Real Quadratic Units

`PaperLib.NumberTheory.Real.MetallicRatio` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Real/MetallicRatio.lean) · 50 public theorems · 2 definitions · 454 lines

For each natural number `m : ℕ`, this module defines the `m`-th **metallic ratio** (or metallic mean) `Real.metallicRatio m = (m + √(m ^ 2 + 4)) / 2` and its **metallic conjugate** `Real.metallicConj m = (m - √(m ^ 2 + 4)) / 2`, the positive and negative real roots of the quadratic polynomial `X ^ 2 - m * X - 1`.

**Main declarations**

- `Real.metallicRatio`, `Real.metallicConj`, `Real.metallicRatio_def`, `Real.metallicConj_def`: the `m`-th metallic ratio `((m : ℝ) + √((m : ℝ) ^ 2 + 4)) / 2` and its conjugate.
- `Real.metallicRatio_zero`, `Real.metallicConj_zero`, `Real.metallicRatio_one`, `Real.metallicConj_one`, `Real.metallicRatio_two`, `Real.metallicConj_two`, `Real.inv_metallicRatio_two`, `Real.metallicRatio_four`, `Real.metallicConj_four`, `Real.metallicRatio_four_eq_goldenRatio_cube`, `Real.inv_metallicRatio_four`, `Real.inv_metallicRatio_four_eq_inv_goldenRatio_cube`: special values at `m = 0, 1, 2, 4`.
- `Real.metallicRatio_pos`, `Real.metallicRatio_ne_zero`, `Real.one_le_metallicRatio`, `Real.one_lt_metallicRatio`, `Real.natCast_lt_metallicRatio`, `Real.metallicRatio_le_natCast_add_one`, `Real.metallicRatio_lt_natCast_add_one`, `Real.strictMono_metallicRatio`, `Real.metallicRatio_injective`, `Real.metallicConj_neg`, `Real.metallicConj_ne_zero`, `Real.neg_one_le_metallicConj`, `Real.neg_one_lt_metallicConj`, `Real.inv_metallicRatio_pos`, `Real.inv_metallicRatio_le_one`, `Real.inv_metallicRatio_lt_one`: positivity, enclosures, strict monotonicity, injectivity, and reciprocal bounds.
- `Real.metallicRatio_sq`, `Real.metallicConj_sq`, `Real.metallicRatio_add_metallicConj`, `Real.metallicRatio_sub_metallicConj`, `Real.metallicRatio_mul_metallicConj`, `Real.inv_metallicRatio_eq_neg_metallicConj`, `Real.inv_metallicRatio`, `Real.sq_sub_mul_sub_one_eq_zero_iff`, `Real.sq_add_mul_sub_one_eq_zero_iff`, `Real.inv_metallicRatio_sq_eq_div`, `Real.div_sub_div_add_eq_inv_metallicRatio_sq_iff`: defining quadratics, Vieta formulas, reciprocals, and Cayley-transform characterization.
- `Real.not_isSquare_sq_add_four`, `Real.isRatSqrt_metallicRatio`, `Real.isRatSqrt_metallicConj`, `Real.isRatSqrt_inv_metallicRatio`, `Real.isRatSqrt_metallicRatio_conj`, `Real.irrational_metallicRatio`, `Real.irrational_metallicConj`, `Real.irrational_inv_metallicRatio`, `Real.not_irrational_metallicRatio_zero`: non-square discriminants, `ℚ(√(m ^ 2 + 4))` membership, Galois conjugation, and sharp irrationality.

**Sources**: [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Bertin, Decomps-Guilloux, Grandet-Hugot et al. 1992](https://doi.org/10.1007/978-3-0348-8632-1), *Pisot and Salem Numbers*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Niven 1956](https://doi.org/10.5948/9781614440116), *Irrational Numbers*


### Finitely Generated Multiplicative Subgroups of `ℝˣ` and Independent Logarithmic Extensions

`PaperLib.NumberTheory.Real.MultiplicativeSubgroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Real/MultiplicativeSubgroup.lean) · 38 public theorems · 6 definitions · 829 lines

This module develops the sign-magnitude decomposition of unit groups of linearly ordered fields, free multiplicative bases with `ℚ`-linearly independent real logarithms for finitely generated subgroups of `{x : ℝ // 0 < x}` and `ℝˣ`, the existence of an independent positive generator `s > 1` extending any countable `ℚ`-linearly independent family of real logarithms, and canonical coordinate homomorphisms from `ℤˣ × Multiplicative (Fin m → ℤ)` and `ℤˣ × Multiplicative ℤ × Multiplicative (Fin m → ℤ)` into `ℝˣ`.

**Main declarations**

- `Real.isMulTorsionFree_pos`: `{x : ℝ // 0 < x}` is multiplicatively torsion-free.
- `Units.equivSignProdPos`: canonical multiplicative isomorphism `Kˣ ≃* ℤˣ × {x : K // 0 < x}` for any linearly ordered field `K`.
- `Real.unitsEquivSignProdPos`: specialization `ℝˣ ≃* ℤˣ × {x : ℝ // 0 < x}`.
- `Real.exists_pos_basis_of_fg_subgroup`: every finitely generated subgroup of `{x : ℝ // 0 < x}` admits a free basis `q : Fin m → ℝ` (`m ≤ S.card`, `q i > 0`) whose logarithms are `ℚ`-linearly independent.
- `Real.exists_signed_basis_of_fg_units_subgroup`: every subgroup of `ℝˣ` generated by `-1` and a finite set `B : Finset ℝˣ` is isomorphic to `ℤˣ × Multiplicative (Fin m → ℤ)` (`m ≤ B.card`) via positive generators `q : Fin m → ℝ` with `ℚ`-linearly independent logarithms.
- `Real.exists_signed_basis_of_finset_ne_zero`: every finite family `b : Fin n → ℝ` of nonzero reals is represented as `b k = (σ k : ℝ) * ∏ i, q i ^ (α k i)` for positive `q : Fin m → ℝ` (`m ≤ n`) with `ℚ`-linearly independent logarithms.
- `Real.exists_gt_one_linearIndependent_rat_option`, `Real.exists_gt_one_linearIndependent_rat_log`: any countable `ℚ`-linearly independent real family (or positive family with `ℚ`-linearly independent logarithms) extends by some `s > 1` whose logarithm stays `ℚ`-linearly independent from the family.
- `Real.signedLogProdHom`, `Real.signedLogProdHom_injective_of_linearIndependent`, `Real.signedLogProdEquivRange`, `Real.countable_range_signedLogProdHom`, `Real.countable_set_range_signedLogProdHom_real`, `Real.countable_set_range_signedLogProdHom_complex`: canonical coordinate homomorphism on `ℤˣ × Multiplicative (Fin m → ℤ)`, injectivity under logarithmic `ℚ`-linear independence, isomorphism onto its range, and countability of its range in `ℝˣ`, `ℝ`, and `ℂ`.
- `Real.signedExtProdHom`, `Real.signedExtProdHom_injective_of_linearIndependent`, `Real.signedExtProdEquivRange`, `Real.countable_range_signedExtProdHom`, `Real.countable_set_range_signedExtProdHom_real`, `Real.countable_set_range_signedExtProdHom_complex`: extended coordinate homomorphism with an auxiliary positive generator `s > 0`.
- `Real.exists_signedLogProdHom_injective_fin_three`, `Real.exists_not_signedLogProdHom_injective_fin_two`: positive non-vacuity witness (`![2, 3, 5]`) and negative sharpness witness (`![2, 4]`).

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Baker 1975](https://doi.org/10.1017/cbo9780511565977), *Transcendental Number Theory*


### The Plastic Constant and the Padovan–Perrin Linear Recurrence

`PaperLib.NumberTheory.Real.PlasticRatio` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Real/PlasticRatio.lean) · 76 public theorems · 5 definitions · 944 lines

This module develops the algebraic, order, Galois-conjugate, and linear-recurrence theory of the **plastic constant** (plastic ratio, Padovan–Perrin constant) `Real.plasticRatio` ($\rho \approx 1.324717957$), the unique real root of the depressed cubic `X ^ 3 - X - 1` and the smallest Pisot–Vijayaraghavan number.

**Main declarations**

- `Real.plasticRatio`, `Real.plasticRatio_def`, `Real.plasticRatio_eq_radical`, `Real.plasticRatio_eq_div_six`, `Real.plasticRatio_eq_rpow_div_six`: Cardano definition and explicit signed-cube-root and positive-base `rpow` radical formulas for the plastic constant `ρ`.
- `Real.plasticRatio_cube`, `Real.plasticRatio_pow_three_sub_self_sub_one`, `Real.pow_three_eq_add_one_iff`, `Real.existsUnique_pow_three_eq_add_one`, `Real.lt_plasticRatio_iff`, `Real.plasticRatio_lt_iff`: defining cubic equation, global real uniqueness, and order characterizations.
- `Real.one_lt_plasticRatio`, `Real.plasticRatio_pos`, `Real.plasticRatio_ne_zero`, `Real.plasticRatio_gt_132`, `Real.plasticRatio_gt_1324`, `Real.plasticRatio_lt_133`, `Real.plasticRatio_lt_two`, `Real.plasticRatio_sq_sub_one_eq_inv`, `Real.inv_cube_add_inv_sq_plasticRatio`, `Real.inv_plasticRatio_cube_add_inv_sq`, `Real.plasticRatio_pow_four`, `Real.plasticRatio_pow_five`, `Real.plasticRatio_pow_add_three`: sharp bounds, reciprocal identities, pentanomial identity, and power recurrence.
- `Polynomial.plasticPoly`, `Polynomial.plasticPoly_def`, `Polynomial.monic_plasticPoly`, `Polynomial.natDegree_plasticPoly`, `Polynomial.irreducible_plasticPoly_rat`, `Polynomial.irreducible_plasticPoly`, `Real.irrational_plasticRatio`, `Real.isIntegral_plasticRatio`, `Real.minpoly_int_plasticRatio`, `Real.minpoly_rat_plasticRatio`: characteristic cubic, irreducibility over `ℚ` and `ℤ`, irrationality, and minimal polynomials.
- `Complex.plasticConj`, `Complex.plasticConj_def`, `Complex.norm_plasticConj`, `Complex.norm_plasticConj_eq_rpow`, `Complex.norm_plasticConj_gt_086`, `Complex.norm_plasticConj_lt_087`, `Complex.norm_plasticConj_lt_one`, `Complex.plasticConj_cube`, `Complex.plasticConj_eq_radical`, `Polynomial.plasticPoly_map_complex_eq_mul_quadratic`, `Polynomial.plasticPoly_map_complex_eq_mul_linear`, `Polynomial.rootSet_plasticPoly_complex`, `Polynomial.isUniqueSimpleDominantRoot_plasticPoly`, `Polynomial.hasUniqueSimpleDominantRealRoot_plasticPoly`, `Polynomial.subdominantNorm_plasticPoly`, `Real.isPisot_plasticRatio`, `Real.isPerron_plasticRatio`, `Real.not_isSalem_plasticRatio`: complex conjugates, sharp modulus bounds, radical formula, factorization, dominant-root classification, and Pisot/Perron/non-Salem properties.
- `LinearRecurrence.padovanRec`, `LinearRecurrence.isSolution_padovanRec_iff`, `LinearRecurrence.charPoly_padovanRec`, `LinearRecurrence.geom_plasticRatio_isSol_padovanRec`, `LinearRecurrence.not_geom_goldenRatio_isSol_padovanRec`: the Padovan–Perrin linear recurrence and geometric solution witnesses.
- `Real.plasticCoeff`, `Real.plasticCoeff_pow`, `Real.plasticCoeff_pos`, `Real.plasticCoeff_pos_of_pos`, `Real.padovan_eigenmode_eq`, `Real.exists_abs_sub_plasticCoeff_mul_pow_le`, `Real.exists_abs_sub_plasticCoeff_mul_pow_le_const`, `Real.tendsto_div_plasticRatio_pow`: leading coefficient, eigenmode identity, and quantitative Binet asymptotics for arbitrary real solutions of `u (n + 3) = u (n + 1) + u n`.

**Sources**: [Bertin, Decomps-Guilloux, Grandet-Hugot et al. 1992](https://doi.org/10.1007/978-3-0348-8632-1), *Pisot and Salem Numbers*; [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Ballantine & Merca 2016](https://doi.org/10.1186/s13660-015-0952-5), *Padovan numbers as sums over partitions into odd parts*; [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*


### Concrete Rational Quadratic Subfields ℚ(√d) ⊆ ℝ

`PaperLib.NumberTheory.Real.QuadraticSubfield` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Real/QuadraticSubfield.lean) · 56 public theorems · 7 definitions · 643 lines

For any natural number `d : ℕ`, this module defines the membership predicate `Real.IsRatSqrt d` characterizing real numbers of the form `a + b * √d` with `a, b : ℚ`, establishes unconditional closure under ring and field operations to construct `Real.ratSqrtSubring d` and `Real.ratSqrtSubfield d` (valid whether or not `d` is a square), and identifies `Real.ratSqrtSubfield d` with `(IntermediateField.adjoin ℚ {√d}).toSubfield`.

**Main declarations**

- `Real.IsRatSqrt`, `Real.isRatSqrt_def`, `Real.isRatSqrt_iff`: membership predicate for `a + b * √d` with `a, b : ℚ`.
- `Real.isRatSqrt_ratCast`, `Real.isRatSqrt_intCast`, `Real.isRatSqrt_natCast`, `Real.isRatSqrt_zero`, `Real.isRatSqrt_one`, `Real.isRatSqrt_sqrt`, `Real.IsRatSqrt.add`, `Real.IsRatSqrt.neg`, `Real.IsRatSqrt.sub`, `Real.IsRatSqrt.mul`, `Real.IsRatSqrt.ratCast_mul`, `Real.IsRatSqrt.div_ratCast`, `Real.IsRatSqrt.inv`, `Real.IsRatSqrt.div`, `Real.IsRatSqrt.pow`, `Real.IsRatSqrt.zpow`: ring and field closure laws on `Real.IsRatSqrt d` for arbitrary `d : ℕ`.
- `Real.ratSqrtSubring`, `Real.mem_ratSqrtSubring`, `Real.ratSqrtSubfield`, `Real.mem_ratSqrtSubfield`, `Real.ratSqrtSubfield_eq_adjoin`: bundled `Subring ℝ` and `Subfield ℝ` structures and identification with `IntermediateField.adjoin ℚ {√d}`.
- `Real.sqrt_natCast_notMem_bot_of_not_isSquare`, `Real.rat_add_rat_mul_sqrt_natCast_eq_zero_iff`, `Real.rat_add_rat_mul_sqrt_natCast_eq_iff`, `Real.irrational_rat_add_rat_mul_sqrt_natCast_iff`, `Real.rat_sq_sub_natCast_mul_rat_sq_eq_zero_iff`: `ℚ`-coordinate uniqueness, irrationality criterion, and norm non-vanishing for `¬ IsSquare d`.
- `Real.IsRatSqrt.ratPart`, `Real.IsRatSqrt.sqrtPart`, `Real.IsRatSqrt.ratPart_add_sqrtPart_mul_sqrt`, `Real.IsRatSqrt.ratPart_eq_of_eq`, `Real.IsRatSqrt.ratPart_mk`, `Real.IsRatSqrt.sqrtPart_eq_of_eq`, `Real.IsRatSqrt.sqrtPart_mk`, `Real.IsRatSqrt.irrational_iff`: rational coordinate extraction, uniqueness API, and coordinate irrationality characterization.
- `Real.IsRatSqrt.conj`, `Real.IsRatSqrt.conj_def`, `Real.IsRatSqrt.isRatSqrt_conj`, `Real.IsRatSqrt.mul_conj`, `Real.IsRatSqrt.conj_eq_of_eq`, `Real.IsRatSqrt.conj_mk`, `Real.IsRatSqrt.conj_ratCast`, `Real.IsRatSqrt.conj_sqrt`, `Real.ratSqrtConjEquiv`, `Real.ratSqrtConjEquiv_apply_coe`, `Real.ratSqrtConjEquiv_ratCast`, `Real.ratSqrtConjEquiv_sqrt`, `Real.ratSqrtConjEquiv_symm`, `Real.ratSqrtConjEquiv_apply_apply`: Galois conjugation, explicit action on `ℚ` and `√d`, and bundled involutive ring automorphism.
- `Real.ratSqrtSubfield_eq_adjoinSqrtNat`: bridge to `Subfield.adjoinSqrtNat` over `(⊥ : Subfield ℝ)`.
- `Real.isRatSqrt_sqrt_natCast_iff`, `Real.sqrt_natCast_mem_ratSqrtSubfield_iff`, `Real.ratSqrtSubfield_inf_eq_bot_of_not_isRatSqrt`: criterion `√d₂ ∈ ℚ(√d₁) ↔ IsSquare d₂ ∨ IsSquare (d₁ * d₂)` when `¬ IsSquare d₁` and prime-subfield intersection `ℚ(√d₁) ∩ ℚ(√d₂) = ⊥` when `√d₁ ∉ ℚ(√d₂)`.
- `Real.exists_isRatSqrt`, `Real.not_isRatSqrt_sqrt_two_or_sqrt_three`, `Real.exists_not_isRatSqrt`, `Real.ratSqrtSubfield_ne_top`, `Real.rat_sq_sub_three_mul_rat_sq_eq_zero_iff`, `Real.not_isRatSqrt_three_sqrt_two`, `Real.not_isRatSqrt_two_sqrt_three`, `Real.ratSqrtSubfield_two_inf_ratSqrtSubfield_three`: non-vacuity witnesses, properness in `ℝ`, and `ℚ(√3)` / `ℚ(√2)` separation and intersection specializations.

**Sources**: [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Niven 1956](https://doi.org/10.5948/9781614440116), *Irrational Numbers*; [Besicovitch 1940](https://doi.org/10.1112/jlms/s1-15.1.3), *On the Linear Independence of Fractional Powers of Integers*


### Linear Independence of Positive Rational-Root Radicals of Natural Numbers

`PaperLib.NumberTheory.Real.RadicalIndependence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Real/RadicalIndependence.lean) · 2 public theorems · 0 definitions · 226 lines

This module deduces a direct criterion for the `ℚ`-linear independence of families of real radicals `i ↦ (a i : ℝ) ^ (1 / (d i : ℝ))` with varying positive integer bases `a i` and varying positive integer root degrees `d i` from Besicovitch's `m`-th root theorem (`Real.linearIndependent_prod_rpow_of_good`).

**Main declarations**

- `Real.linearIndependent_natCast_rpow_one_div`: `ℚ`-linear independence of `i ↦ (a i : ℝ) ^ ((1 : ℝ) / (d i : ℝ))` when no prime valuation of `a i` is divisible by `d i` and distinct indices have distinct fractional prime-valuation vectors `p ↦ v_p(a i) / d i` modulo `ℤ`.
- `Real.finset_eq_of_sum_natCast_rpow_one_div_eq`: uniqueness of finite sums of such radicals (`∑ i ∈ s, (a i) ^ (1 / d i) = ∑ j ∈ t, (a j) ^ (1 / d j) → s = t`).

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Niven 1956](https://doi.org/10.5948/9781614440116), *Irrational Numbers*; [Besicovitch 1940](https://doi.org/10.1112/jlms/s1-15.1.3), *On the Linear Independence of Fractional Powers of Integers*; [Mordell 1953](https://doi.org/10.2140/pjm.1953.3.625), *On the linear independence of algebraic numbers*


### The Supergolden Ratio and the Narayana Linear Recurrence

`PaperLib.NumberTheory.Real.SupergoldenRatio` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Real/SupergoldenRatio.lean) · 67 public theorems · 5 definitions · 936 lines

This module develops the algebraic, order, Galois-conjugate, and linear-recurrence theory of the **supergolden ratio** (Narayana's cows constant) `Real.supergoldenRatio` ($\psi \approx 1.46557$), the unique real root of the cubic `X ^ 3 - X ^ 2 - 1`.

**Main declarations**

- `Real.supergoldenRatio`, `Real.supergoldenRatio_def`, `Real.supergoldenRatio_eq_radical`: Cardano definition and explicit nested-radical formula for the supergolden ratio `ψ`.
- `Real.supergoldenRatio_cube`, `Real.supergoldenRatio_pow_three_sub_sq_sub_one`, `Real.pow_three_eq_sq_add_one_iff`, `Real.existsUnique_pow_three_eq_sq_add_one`, `Real.lt_supergoldenRatio_iff`, `Real.supergoldenRatio_lt_iff`: defining cubic equation, global real uniqueness, and order characterizations.
- `Real.one_lt_supergoldenRatio`, `Real.supergoldenRatio_pos`, `Real.supergoldenRatio_ne_zero`, `Real.seven_fifths_lt_supergoldenRatio`, `Real.supergoldenRatio_lt_three_halves`, `Real.supergoldenRatio_lt_two`, `Real.inv_cube_add_inv_supergoldenRatio`, `Real.inv_supergoldenRatio_cube_add_inv`, `Real.supergoldenRatio_pow_four`, `Real.supergoldenRatio_sq_sub_self`, `Real.supergoldenRatio_pow_add_three`: sharp bounds, reciprocal identities, and power recurrence.
- `Polynomial.supergoldenPoly`, `Polynomial.supergoldenPoly_def`, `Polynomial.monic_supergoldenPoly`, `Polynomial.natDegree_supergoldenPoly`, `Polynomial.irreducible_supergoldenPoly_rat`, `Polynomial.irreducible_supergoldenPoly`, `Real.irrational_supergoldenRatio`, `Real.isIntegral_supergoldenRatio`, `Real.minpoly_int_supergoldenRatio`, `Real.minpoly_rat_supergoldenRatio`: characteristic cubic, irreducibility over `ℚ` and `ℤ`, irrationality, and minimal polynomials.
- `Complex.supergoldenConj`, `Complex.supergoldenConj_def`, `Complex.norm_supergoldenConj`, `Polynomial.supergoldenPoly_map_complex_eq_mul_quadratic`, `Polynomial.supergoldenPoly_map_complex_eq_mul_linear`, `Polynomial.rootSet_supergoldenPoly_complex`, `Polynomial.isUniqueSimpleDominantRoot_supergoldenPoly`, `Polynomial.hasUniqueSimpleDominantRealRoot_supergoldenPoly`, `Polynomial.subdominantNorm_supergoldenPoly`, `TauCeti.isPisot_supergoldenRatio`, `Real.isPerron_supergoldenRatio`, `Real.not_isSalem_supergoldenRatio`: complex conjugates, factorization, dominant-root classification, and Pisot/Perron/non-Salem properties.
- `LinearRecurrence.narayanaRec`, `LinearRecurrence.isSolution_narayanaRec_iff`, `LinearRecurrence.charPoly_narayanaRec`, `LinearRecurrence.geom_supergoldenRatio_isSol_narayanaRec`, `LinearRecurrence.not_geom_goldenRatio_isSol_narayanaRec`: the Narayana linear recurrence and geometric solution witnesses.
- `Real.supergoldenCoeff`, `Real.supergoldenCoeff_pos`, `Real.supergoldenCoeff_pos_of_pos`, `Real.narayana_eigenmode_eq`, `Real.exists_abs_sub_supergoldenCoeff_mul_pow_le`, `Real.exists_abs_sub_supergoldenCoeff_mul_pow_le_const`, `Real.tendsto_div_supergoldenRatio_pow`: leading coefficient, eigenmode identity, and quantitative Binet asymptotics for arbitrary real solutions of `u (n + 3) = u (n + 2) + u n`.

**Sources**: [Bertin, Decomps-Guilloux, Grandet-Hugot et al. 1992](https://doi.org/10.1007/978-3-0348-8632-1), *Pisot and Salem Numbers*; [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Ballantine & Merca 2016](https://doi.org/10.1186/s13660-015-0952-5), *Padovan numbers as sums over partitions into odd parts*


