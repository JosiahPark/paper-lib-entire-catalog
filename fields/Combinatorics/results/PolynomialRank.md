# Polynomial Rank

Area `PaperLib.Combinatorics.PolynomialRank` of DeepMind's PaperLib: 5 modules, 172 public theorems, 24 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineEquidist` | 13 | Affine Equidistribution on Restricted Alphabets |
| `Basic` | 105 | Polynomial Ranks, Restricted-Alphabet Vanishing, and Fiber Equidistribution |
| `Equidist` | 42 | General-Degree Equidistribution on Restricted Alphabets and Sharpness Obstructions |
| `QuadBlock` | 8 | Quadratic Matrices, Maximal Off-Diagonal Blocks, and Schur Reduction |
| `QuadEquidist` | 4 | Quadratic Equidistribution on Restricted Alphabets |

### Affine Equidistribution on Restricted Alphabets

`PaperLib.Combinatorics.PolynomialRank.AffineEquidist` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PolynomialRank/AffineEquidist.lean) · 13 public theorems · 1 definitions · 734 lines

Flags: 1 formalization caveat

This module establishes the 1D cosine-pairing bound for finite-field additive characters on subsets of size at least `2` with bounded fiber multiplicity, together with the coordinatewise factorization and restricted-alphabet equidistribution theorem for affine polynomials over `ZMod p`.

**Main declarations**

- `ZMod.norm_stdAddChar_add_stdAddChar_le`: sharp pairing bound `‖stdAddChar a + stdAddChar b‖ ≤ 2 * (1 - 2 / p ^ 2)` for distinct `a, b : ZMod p`.
- `ZMod.norm_finset_avg_stdAddChar_le_of_fiber_le`, `ZMod.norm_finset_avg_stdAddChar_le_exp_of_fiber_le`: 1D average cancellation bound `1 - 4 / (3 * p ^ 2) ≤ exp (-4 / (3 * p ^ 2))` for functions `ZMod p → ZMod p` whose fibers in `S` have size at most `2` (and at most `1` when `#S = 2`).
- `ZMod.norm_polyBoxAvg_affine_eq`: coordinatewise product factorization of `‖polyBoxAvg S s L‖` for affine polynomials `L` over nonempty product boxes `S ^ n`.
- `ZMod.norm_polyBoxAvg_affine_le_pow`, `ZMod.norm_polyBoxAvg_affine_le_exp`: exponential equidistribution decay of affine box averages in the number of active variables `#L.vars`.
- `ZMod.affineThreshold`, `ZMod.affineThreshold_def`, `ZMod.card_vars_le_of_affine_bias`, `ZMod.polyRank_zero_le_card_vars_add_one`, `ZMod.relPolyRank_zero_affine_eq`, `ZMod.relPolyRank_zero_affine_le_of_bias`, `ZMod.affineThreshold_poly_bound`: coordinate-count and relative degree-`0` rank bounds from a non-negligible affine Fourier bias, together with the polynomial upper bound at quadratic-step thresholds.

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Green & Tao 2007](https://doi.org/10.11575/cdm.v4i2.62086), *The distribution of polynomials over finite fields, with applications to the Gowers norms*; [Milićević 2019](https://doi.org/10.1007/s00039-019-00505-4), *Polynomial bound for partition rank in terms of analytic rank*; [Cohen 1970](https://doi.org/10.4064/aa-17-3-255-271), *The distribution of polynomials over finite fields*


### Polynomial Ranks, Restricted-Alphabet Vanishing, and Fiber Equidistribution

`PaperLib.Combinatorics.PolynomialRank.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PolynomialRank/Basic.lean) · 105 public theorems · 11 definitions · 1,437 lines

Flags: 2 formalization caveats

This module provides the foundational definitions and elementary theory of Green–Tao degree-$d$ polynomial ranks, relative ranks on product alphabets `S ^ σ`, coordinate determination, and Fourier-analytic fiber-probability bounds on product boxes `S ^ n ⊆ (ZMod p) ^ n`.

**Main declarations**

- `MvPolynomial.HasPolyProductRank`: predicate that `P` factors as a finite product of polynomials of total degree at most `d`.
- `MvPolynomial.HasDegreeRankLe`: predicate that `P` is a sum of `k` terms of product rank at most `1` in degree `d` whose total degrees do not exceed `P.totalDegree`.
- `MvPolynomial.HasDegreeZeroRankLe`: predicate that `P` is a sum of `k` monomials, equivalent to `#P.support ≤ k`.
- `MvPolynomial.HasPolyRankLe`, `MvPolynomial.polyRank`: unified degree-`d` polynomial rank (`HasDegreeZeroRankLe` for `d = 0`, `HasDegreeRankLe` for `d ≥ 1`).
- `MvPolynomial.VanishesOnPi`: vanishing on all `x : σ → R` with `∀ i, x i ∈ S`, with the combinatorial Nullstellensatz bridges `MvPolynomial.eq_zero_of_vanishesOnPi_finset` and `MvPolynomial.vanishesOnPi_univ_zmod_iff`.
- `MvPolynomial.HasRelPolyRankLe`, `MvPolynomial.relPolyRank`: degree-`d` polynomial rank modulo polynomials of degree at most `P.totalDegree` vanishing on `S ^ σ`.
- `MvPolynomial.relPolyRank_sum_sq_sub_X_eq_zero`, `MvPolynomial.polyRank_one_sum_sq_sub_X_le`, `MvPolynomial.ceil_half_le_polyRank_one_sum_sq_sub_X`, `MvPolynomial.polyRank_one_sum_sq_sub_X_eq_of_ordered`: rank dichotomy for `∑ i, (X i ^ 2 - X i)` on `{0, 1} ^ n` versus globally.
- `MvPolynomial.IsDeterminedBy`: `k`-determination (`#P.vars ≤ k`).
- `ZMod.polyBoxAvg`, `ZMod.piFiberProb`, `ZMod.abs_piFiberProb_cons_sub_div_le`: box-averaged Fourier biases, product-box fiber probabilities, and the multidimensional Fourier equidistribution bound.

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Green & Tao 2007](https://doi.org/10.11575/cdm.v4i2.62086), *The distribution of polynomials over finite fields, with applications to the Gowers norms*; [Milićević 2019](https://doi.org/10.1007/s00039-019-00505-4), *Polynomial bound for partition rank in terms of analytic rank*; [Gowers 2001](https://doi.org/10.1007/s00039-001-0332-9), *A new proof of Szemerédi's theorem*


### General-Degree Equidistribution on Restricted Alphabets and Sharpness Obstructions

`PaperLib.Combinatorics.PolynomialRank.Equidist` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PolynomialRank/Equidist.lean) · 42 public theorems · 5 definitions · 1,460 lines

This module develops the general-degree restricted-alphabet equidistribution threshold interface, proves the full-alphabet polynomial equidistribution rank dichotomy (Green–Tao 2009; Milićević 2019; Janzer 2020) and its bounded-degree and functional decomposition consequences under standard Lean axioms, states the canonical Gowers–Karam (2022) restricted-alphabet equidistribution `Prop` hypothesis, and proves base cases and sharpness obstructions.

**Main declarations**

- `ZMod.IsEquidistThreshold`, `ZMod.boundedDegThreshold`, `ZMod.IsBoundedDegEquidistThreshold`, `ZMod.minimalEquidistThreshold`: exact-degree and bounded-degree restricted-alphabet equidistribution thresholds on `S ^ n ⊆ (ZMod p) ^ n`, together with the `ℕ∞`-valued canonical minimal threshold.
- `ZMod.IsEquidistThreshold.relPolyRank_le_max_one`, `ZMod.IsEquidistThreshold.isBoundedDegEquidistThreshold`, `ZMod.exists_poly_comp_of_polyRank_le`, `ZMod.IsEquidistThreshold.polyRank_univ_le_max_one`, `ZMod.IsEquidistThreshold.exists_poly_comp_of_bias_univ`: bounded-degree and full-alphabet Green–Tao consequences conditional on `IsEquidistThreshold`, proved under standard Lean axioms.
- `ZMod.isEquidistThreshold_const_one_of_subsingleton`, `ZMod.isBoundedDegEquidistThreshold_const_one_of_subsingleton`, `ZMod.isEquidistThreshold_affineThreshold`, `ZMod.isBoundedDegEquidistThreshold_affineThreshold`, `ZMod.isEquidistThreshold_quadThreshold`, `ZMod.isBoundedDegEquidistThreshold_quadThreshold`: unmarked base-case thresholds under standard Lean axioms for subsingleton alphabets, `d = 1`, and `d = 2`.
- `ZMod.singleton_alphabet_obstruction`, `ZMod.vanishing_ideal_necessity_sum_sq_sub_X`, `ZMod.polyBoxAvg_zero_freq_eq_one`, `ZMod.relPolyRank_zero_sum_X_eq`, `ZMod.relPolyRank_one_paired_sq_free_ge`, `ZMod.exists_high_relPolyRank_exact_degree`: unmarked obstructions under standard Lean axioms showing necessity of `2 ≤ #S`, vanishing-ideal quotients `relPolyRank`, and `s ≠ 0`.
- `ZMod.exists_equidistThreshold_univ`: full-alphabet polynomial equidistribution rank dichotomy (Green–Tao 2009; Milićević 2019; Janzer 2020), proved under standard Lean axioms via `PaperLib.Combinatorics.PolynomialRank.exists_fullEquidist_threshold`.
- `ZMod.forall_minimalEquidistThreshold_univ_lt_top`, `ZMod.exists_boundedDegEquidistThreshold_univ`, `ZMod.exists_polyRank_univ_bound_of_bias`, `ZMod.exists_poly_comp_of_bias_univ`: full-alphabet bounded-degree and Green–Tao consequences proved under standard Lean axioms.
- `ZMod.GowersKaramEquidistHypothesis`, `ZMod.gowersKaramEquidistHypothesis_def`, `ZMod.gowersKaramEquidistHypothesis_iff`, `ZMod.GowersKaramEquidistHypothesis.forall_minimalEquidistThreshold_lt_top`, `ZMod.GowersKaramEquidistHypothesis.exists_boundedDegEquidistThreshold`: canonical restricted- alphabet equidistribution `Prop` hypothesis (Gowers–Karam 2022) and unmarked consequences under standard Lean axioms.

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Green & Tao 2007](https://doi.org/10.11575/cdm.v4i2.62086), *The distribution of polynomials over finite fields, with applications to the Gowers norms*; [Milićević 2019](https://doi.org/10.1007/s00039-019-00505-4), *Polynomial bound for partition rank in terms of analytic rank*; [Gowers 2001](https://doi.org/10.1007/s00039-001-0332-9), *A new proof of Szemerédi's theorem*


### Quadratic Matrices, Maximal Off-Diagonal Blocks, and Schur Reduction

`PaperLib.Combinatorics.PolynomialRank.QuadBlock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PolynomialRank/QuadBlock.lean) · 8 public theorems · 3 definitions · 692 lines

This module provides the symmetric-matrix and Schur-complement decomposition infrastructure for multivariate quadratic polynomials over `ZMod p`: splitting a quadratic polynomial across a variable partition, extracting a maximal invertible off-diagonal block, and eliminating all remaining off-diagonal terms outside `I ∪ J` by a rank-`k` bilinear Schur complement.

**Main declarations**

- `ZMod.quadMatrix`, `ZMod.quadMatrix_def`, `ZMod.quadMatrix_apply`, `ZMod.quadMatrix_isSymm`: associated symmetric matrix `A` of `P : MvPolynomial (Fin n) (ZMod p)`, with diagonal entries `2 * coeff (single i 2)` and off-diagonal entries `coeff (single i 1 + single j 1)`.
- `ZMod.HasInvOffDiagBlock`, `ZMod.hasInvOffDiagBlock_def`, `ZMod.hasInvOffDiagBlock_iff`: existence of disjoint `k`-tuples of row and column indices spanning an invertible `k × k` block.
- `ZMod.quad_split_finset`: splits a polynomial of total degree at most `2` across `U` and `Uᶜ`.
- `ZMod.exists_max_offDiagBlock`: extracts a maximal invertible off-diagonal block of `A`.
- `ZMod.quad_schur_decomposition`: reduces a quadratic polynomial over `ZMod p` (`3 ≤ p` prime) modulo a maximal invertible `k × k` off-diagonal block to `3 * k` degree-`1` products plus diagonal squares and an affine term supported on the complement `K`.

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Green & Tao 2007](https://doi.org/10.11575/cdm.v4i2.62086), *The distribution of polynomials over finite fields, with applications to the Gowers norms*; [Milićević 2019](https://doi.org/10.1007/s00039-019-00505-4), *Polynomial bound for partition rank in terms of analytic rank*


### Quadratic Equidistribution on Restricted Alphabets

`PaperLib.Combinatorics.PolynomialRank.QuadEquidist` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PolynomialRank/QuadEquidist.lean) · 4 public theorems · 4 definitions · 1,480 lines

Flags: 1 formalization caveat

This module establishes the Gowers–Karam restricted-alphabet equidistribution theorem for multivariate quadratic polynomials over `ZMod p` (`3 ≤ p` prime) evaluated on product boxes `S ^ n` with `2 ≤ #S`.

**Main declarations**

- `ZMod.quadThreshold`, `ZMod.quadThreshold_def`: the explicit degree-`1` rank bound `⌈17 * p ^ 4 * log p * log (2 / ε)⌉`.
- `ZMod.quadThreshold_inv_two_mul_prime_le`: polynomial upper bound `quadThreshold p (1 / (2 * p)) ≤ 44 * p ^ 5`.
- `ZMod.relPolyRank_one_quad_le_of_bias`: restricted-alphabet quadratic equidistribution theorem, showing that non-negligible box-averaged Fourier bias `ε ≤ ‖polyBoxAvg S s P‖` forces `relPolyRank 1 (S : Set (ZMod p)) P ≤ quadThreshold p ε`.
- `ZMod.relPolyRank_one_X0_mul_X1_zmod3_witness`: concrete joint non-vacuity witness on `ZMod 3` and `S = {0, 1}` for `X 0 * X 1`.

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Green & Tao 2007](https://doi.org/10.11575/cdm.v4i2.62086), *The distribution of polynomials over finite fields, with applications to the Gowers norms*; [Milićević 2019](https://doi.org/10.1007/s00039-019-00505-4), *Polynomial bound for partition rank in terms of analytic rank*; [Gowers 2001](https://doi.org/10.1007/s00039-001-0332-9), *A new proof of Szemerédi's theorem*


