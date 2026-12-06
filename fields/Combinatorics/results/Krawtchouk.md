# Krawtchouk

Area `PaperLib.Combinatorics.Krawtchouk` of DeepMind's PaperLib: 8 modules, 313 public theorems, 46 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 48 | Krawtchouk Polynomials, Generating Functions, and Recurrences |
| `Binary` | 37 | Binary Krawtchouk Identities, Inequalities, and Row Independence |
| `Decay` | 8 | Uniform Exponential Decay of Binary Krawtchouk Polynomials |
| `Krasikov` | 26 | Simple Real Roots and Krasikov's Root Interval for Binary Krawtchouk Polynomials |
| `Martingale` | 57 | Probabilistic Martingales for Krawtchouk Polynomials |
| `Multivariate` | 38 | Multivariate Krawtchouk Polynomials and Multinomial Orthogonality |
| `Orthogonality` | 59 | Krawtchouk Matrices, Binomial Orthogonality, and Weight-Diagonal Inversion |
| `RealPoly` | 40 | Real Binary Krawtchouk Polynomials: Foundations, Orthogonality, and Recurrence |

### Krawtchouk Polynomials, Generating Functions, and Recurrences

`PaperLib.Combinatorics.Krawtchouk.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Krawtchouk/Basic.lean) · 48 public theorems · 5 definitions · 607 lines

Foundational theory of general one-variable Krawtchouk polynomials over commutative rings, two-valued Bernoulli centering and variance quadratics, univariate and homogeneous generating-function expansions, sample-path product formulas, direct bridges to `TauCeti.krawtchouk`, Pascal and martingale recurrences, and the division-free square identity.

**Main declarations**

- `Krawtchouk.bernoulliGenMean`, `Krawtchouk.bernoulliMean`, `Krawtchouk.bernoulliVar`: mean of a general two-valued Bernoulli variable, standard mean $\mu = \lambda p$, and variance $\sigma^2 = \lambda^2 p q$, with `_def` and `@[simp, grind =] _eq` APIs.
- `Krawtchouk.mul_sub_eq_centered_sq_sub`, `Krawtchouk.bernoulli_centered_sq_eq`, `Krawtchouk.bernoulli_centered_sq_eq_var`: centered Bernoulli quadratic identity $(X - \lambda p)^2 = \lambda(q - p)(X - \lambda p) + \lambda^2 p q$.
- `Krawtchouk.coeff`, `Krawtchouk.genFun`, `Krawtchouk.map_coeff`, `Krawtchouk.eq_of_sum_X_pow_mul_C_eq`: general Krawtchouk coefficients $k_n(j, N)$ and generating function $G_N(v) = (1 + \lambda q v)^{N - j} (1 - \lambda p v)^j$.
- `Krawtchouk.coeff_one_one_sub_one_eq_tauCeti`, `Krawtchouk.tauCeti_cast_eq_coeff`, `Krawtchouk.coeff_one_one_one_eq_tauCeti_two`: direct bridges to `TauCeti.krawtchouk`.
- `Krawtchouk.sum_pow_mul_coeff`, `Krawtchouk.genFun_eq_sum`, `Krawtchouk.prod_one_add_mul_centered_eq_genFun`, `Krawtchouk.prod_one_add_mul_centered_eq_sum_coeff`: homogeneous and univariate generating-function expansions and sample-path product representation.
- `Krawtchouk.coeff_succ_N`, `Krawtchouk.coeff_succ_j_succ_N`, `Krawtchouk.coeff_martingale_recurrence`, `Krawtchouk.coeff_square_identity`: Pascal recurrences, algebraic martingale recurrence, and division-free square identity.

**Sources**: [Szegő 1939](https://doi.org/10.1090/coll/023), *Orthogonal Polynomials*; [Koekoek, Lesky & Swarttouw 2010](https://doi.org/10.1007/978-3-642-05014-5), *Hypergeometric Orthogonal Polynomials and Their q-Analogues*; [Levenshtein 1995](https://doi.org/10.1109/18.412678), *Krawtchouk polynomials and universal bounds for codes and designs in Hamming spaces*; [Krasikov & Litsyn 1996](https://doi.org/10.1006/jcta.1996.0038), *On Integral Zeros of Krawtchouk Polynomials*


### Binary Krawtchouk Identities, Inequalities, and Row Independence

`PaperLib.Combinatorics.Krawtchouk.Binary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Krawtchouk/Binary.lean) · 37 public theorems · 0 definitions · 1,406 lines

Specialization of Krawtchouk theory to binary coding theory (`q = 2`), unifying `TauCeti.krawtchouk 2 n j i` with `Krawtchouk.coeff (1 : R) 1 1 j i n` and deriving the core binary identities, inequalities, and nonsingularity results:

1. **Boundary evaluations, reciprocity, and symmetry**: `K_0(i; n) = 1`, `K_j(0; n) = \binom{n}{j}`, `K_1(i; n) = n - 2i`, `n K_j(1; n) = \binom{n}{j} (n - 2j)`, `K_n(i; n) = (-1)^i`, `K_j(n - i; n) = (-1)^j K_j(i; n)`, `K_{n - j}(i; n) = (-1)^i K_j(i; n)`, and MacWilliams reciprocity `\binom{n}{i} K_j(i; n) = \binom{n}{j} K_i(j; n)`.
2. **Orthogonality, matrix involution, and column sums**: integer orthogonality `\sum_i \binom{n}{i} K_j(i) K_k(i) = 2^n \binom{n}{j} \delta_{jk}`, matrix involution `K^2 = 2^n I_{n+1}` over arbitrary commutative rings, zero column sums `\sum_j K_j(i) = 0` (`1 ≤ i ≤ n`), and weighted column sums `\sum_j j K_j(i) = 0` (`2 ≤ i ≤ n`).
3. **Recurrences and parity-extension identity**: three-term recurrence, Pascal block-length recurrence, doubling identity `2 K_j(i; n) = K_j(i; n + 1) + K_j(i + 1; n + 1)`, and the extension identity `K_j(2 \lceil i / 2 \rceil; n + 1) = K_j(i; n) + K_{n + 1 - j}(i; n)`.
4. **Dumer–Kapralova interior maximum bound**: for `2j ≠ n` and `1 ≤ i ≤ n - 1`, `|K_j(i; n)| ≤ |K_j(1; n)|`.
5. **Submatrix row and column linear independence**: nonsingularity and linear independence of the full binary Krawtchouk matrix, the `d = 1` deleted submatrix `(K_j(i))_{1 ≤ i, j ≤ n}`, and the `d = 2` deleted submatrix `(K_j(i))_{1 ≤ j ≤ n - 1, 2 ≤ i ≤ n}`.

**Main declarations**

- `Krawtchouk.coeff_two_half_eq_tauCeti_two`, `Krawtchouk.tauCeti_two_zero`, `Krawtchouk.tauCeti_two_eval_zero`, `Krawtchouk.tauCeti_two_one`, `Krawtchouk.tauCeti_two_eval_one`, `Krawtchouk.tauCeti_two_eval_one_div`, `Krawtchouk.tauCeti_two_self_top`, `Krawtchouk.tauCeti_two_eval_self`, `Krawtchouk.tauCeti_two_reciprocity`, `Krawtchouk.tauCeti_two_sub_right`, `Krawtchouk.tauCeti_two_sub_left`, `Krawtchouk.tauCeti_two_pred_left`, `Krawtchouk.tauCeti_two_gt`.
- `Krawtchouk.tauCeti_two_orthogonality`, `Krawtchouk.tauCeti_two_orthogonality_fin`, `Krawtchouk.matrix_one_one_one_sq`, `Krawtchouk.sum_tauCeti_two_mul_tauCeti_two`, `Krawtchouk.sum_tauCeti_two_col`, `Krawtchouk.sum_mul_tauCeti_two_col`.
- `Krawtchouk.tauCeti_two_three_term`, `Krawtchouk.tauCeti_two_succ_n`, `Krawtchouk.tauCeti_two_pred_n`, `Krawtchouk.two_mul_tauCeti_two_eq_add`, `Krawtchouk.tauCeti_two_extension`.
- `Krawtchouk.abs_mul_tauCeti_two_le`, `Krawtchouk.abs_tauCeti_two_le_abs_eval_one`, `Krawtchouk.tauCeti_two_ge_eval_one_of_two_mul_gt`.
- `Krawtchouk.eq_zero_of_sum_tauCeti_two_eq_zero`, `Krawtchouk.eq_zero_of_sum_tauCeti_two_dropZero_eq_zero`, `Krawtchouk.eq_zero_of_sum_tauCeti_two_arg_dropZero_eq_zero`, `Krawtchouk.eq_zero_of_sum_tauCeti_two_dropZeroOne_eq_zero`, `Krawtchouk.eq_zero_of_sum_tauCeti_two_arg_dropZeroOne_eq_zero`, `Krawtchouk.linearIndependent_tauCeti_two_dropZero`, `Krawtchouk.linearIndependent_tauCeti_two_dropZeroOne`.

**Sources**: [Szegő 1939](https://doi.org/10.1090/coll/023), *Orthogonal Polynomials*; [Koekoek, Lesky & Swarttouw 2010](https://doi.org/10.1007/978-3-642-05014-5), *Hypergeometric Orthogonal Polynomials and Their q-Analogues*; [Levenshtein 1995](https://doi.org/10.1109/18.412678), *Krawtchouk polynomials and universal bounds for codes and designs in Hamming spaces*; [Krasikov & Litsyn 1996](https://doi.org/10.1006/jcta.1996.0038), *On Integral Zeros of Krawtchouk Polynomials*; [Krasikov 2001](https://doi.org/10.1006/jath.2001.3570), *Nonnegative Quadratic Forms and Bounds on Orthogonal Polynomials*


### Uniform Exponential Decay of Binary Krawtchouk Polynomials

`PaperLib.Combinatorics.Krawtchouk.Decay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Krawtchouk/Decay.lean) · 8 public theorems · 2 definitions · 806 lines

This module establishes the uniform exponential decay estimate of Harrow, Kolla, and Schulman (2014, Lemma 2.2) for normalized binary Krawtchouk polynomials `Krawtchouk.realEval`:

1. **HKS decay constant (`Krawtchouk.hksConst`)**: `c_HKS = -2 * Real.log (93 / 100) ∈ (0, 1)` with `Real.exp (-hksConst) = 8649 / 10000`.
2. **Region A (`15 * x ≤ 2 * n`)**: paired root-product representation `Krawtchouk.realEval_sq_eq_prod_paired` together with Krasikov's interval bound `Krawtchouk.abs_sub_two_mul_strictMonoRoots_le`.
3. **Region B (`2 ≤ x ≤ k`, `2 * k ≤ n`, `2 * n < 15 * x`)**: discrete $L^2$ orthogonality bound `w * C(n, x) * realEval n k x ^ 2 ≤ 2 ^ n / C(n, k)` (`w = 2` if `2 * x < n`, `1` if `2 * x = n`), direct verification for `(14, 2)` and `(22, 3)`, `fastChoose` verification for `4 ≤ n ≤ 61`, and Stirling + binary-entropy concavity asymptotics for `62 ≤ n`.
4. **Main theorem, reflection corollary, and witnesses**: `Krawtchouk.abs_realEval_le_exp_neg_hks` (`2 * k ≤ n`, `2 * x ≤ n`), `Krawtchouk.abs_realEval_le_exp_neg_hks_right` (`2 * k ≤ n`, `n < 2 * x ≤ 2 * n`), and concrete positive and sharpness witnesses.

**Main declarations**

- `Krawtchouk.hksConst`, `Krawtchouk.hksConst_def`, `Krawtchouk.hksConst_pos`, `Krawtchouk.hksConst_lt_one`, `Krawtchouk.exp_neg_hksConst`
- `Krawtchouk.abs_realEval_le_exp_neg_hks`, `Krawtchouk.abs_realEval_le_exp_neg_hks_right`
- `Krawtchouk.exists_hks_positive_witness`, `Krawtchouk.exists_hks_sharpness_witness`

**Sources**: [Szegő 1939](https://doi.org/10.1090/coll/023), *Orthogonal Polynomials*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Levenshtein 1995](https://doi.org/10.1109/18.412678), *Krawtchouk polynomials and universal bounds for codes and designs in Hamming spaces*; [Krasikov 2001](https://doi.org/10.1006/jath.2001.3570), *Nonnegative Quadratic Forms and Bounds on Orthogonal Polynomials*; [Krasikov & Litsyn 1996](https://doi.org/10.1006/jcta.1996.0038), *On Integral Zeros of Krawtchouk Polynomials*


### Simple Real Roots and Krasikov's Root Interval for Binary Krawtchouk Polynomials

`PaperLib.Combinatorics.Krawtchouk.Krasikov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Krawtchouk/Krasikov.lean) · 26 public theorems · 1 definitions · 731 lines

This module establishes the real root localization, product representations, and Krasikov's symmetric root interval for normalized binary Krawtchouk polynomials `Krawtchouk.realPoly` and `Krawtchouk.realEval`:

1. **Simple real roots in `(0, n)`, root pairing, and product formulas**: Chebyshev's odd-multiplicity argument proves that for `k ≤ n`, `realPoly n k` splits completely over `ℝ` with `k` distinct simple roots `strictMonoRoots n k hk` in `(0, n)`, satisfying the pairing `r_i + r_{rev i} = n` and linear and paired product formulas.
2. **Krasikov's root interval**: weighted chain-sequence estimate on the symmetric three-term recurrence proving that for `1 ≤ k` and `2 * k ≤ n`, every root `r` of `realEval n k` satisfies `|n - 2 * r| ≤ 2 * Real.sqrt (k * (n - k))`.
3. **Positive and sharpness witnesses**: exact roots at `(n, k) = (4, 2)` and sharpness counterexample at `(n, k) = (2, 2)` showing `2 * k ≤ n` cannot be dropped.

**Main declarations**

- `Krawtchouk.card_roots_realPoly`, `Krawtchouk.card_roots_toFinset_realPoly`, `Krawtchouk.splits_realPoly`, `Krawtchouk.nodup_roots_realPoly`, `Krawtchouk.mem_Ioo_of_mem_roots_realPoly`
- `Krawtchouk.strictMonoRoots`, `Krawtchouk.strictMonoRoots_def`, `Krawtchouk.strictMono_strictMonoRoots`, `Krawtchouk.strictMonoRoots_mem_roots`, `Krawtchouk.realPoly_eval_strictMonoRoots`, `Krawtchouk.realEval_strictMonoRoots`, `Krawtchouk.strictMonoRoots_mem_Ioo`, `Krawtchouk.mem_roots_realPoly_iff_exists_strictMonoRoots`, `Krawtchouk.roots_realPoly_eq_ofFn`
- `Krawtchouk.strictMonoRoots_add_rev`, `Krawtchouk.strictMonoRoots_mid_eq_of_odd`, `Krawtchouk.realPoly_eq_C_mul_prod`, `Krawtchouk.realEval_eq_prod`, `Krawtchouk.realEval_sq_eq_prod_paired`, `Krawtchouk.realEval_even_eq_prod_paired`, `Krawtchouk.realEval_odd_eq_prod_paired`
- `Krawtchouk.abs_sub_two_mul_root_le`, `Krawtchouk.root_mem_krasikovInterval`, `Krawtchouk.abs_sub_two_mul_strictMonoRoots_le`, `Krawtchouk.strictMonoRoots_mem_krasikovInterval`
- `Krawtchouk.exists_krasikov_positive_witness_four_two`, `Krawtchouk.exists_krasikov_sharpness_witness_two_two`

**Sources**: [Szegő 1939](https://doi.org/10.1090/coll/023), *Orthogonal Polynomials*; [Koekoek, Lesky & Swarttouw 2010](https://doi.org/10.1007/978-3-642-05014-5), *Hypergeometric Orthogonal Polynomials and Their q-Analogues*; [Krasikov 2001](https://doi.org/10.1006/jath.2001.3570), *Nonnegative Quadratic Forms and Bounds on Orthogonal Polynomials*; [Krasikov & Litsyn 1996](https://doi.org/10.1006/jcta.1996.0038), *On Integral Zeros of Krawtchouk Polynomials*; [Levenshtein 1995](https://doi.org/10.1109/18.412678), *Krawtchouk polynomials and universal bounds for codes and designs in Hamming spaces*


### Probabilistic Martingales for Krawtchouk Polynomials

`PaperLib.Combinatorics.Krawtchouk.Martingale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Krawtchouk/Martingale.lean) · 57 public theorems · 8 definitions · 776 lines

This module develops the probabilistic martingale theory of Krawtchouk polynomials over independent Bernoulli sequences:

1. **Abstract independent mean-zero product martingales**: on an arbitrary probability space `(Ω, mΩ, μ)`, `Krawtchouk.prefixFiltration` builds the discrete-time prefix filtration of a process `Z` via `TauCeti.Probability.blockSigma`, and `Krawtchouk.prodGenFunProcess` defines the product $\prod_{i < N} (1 + v Z_i)$, proved to be a `MeasureTheory.Martingale` with constant expectation $1$ whenever `Z` is independent, integrable, and mean-zero.
2. **Bernoulli sample-path Krawtchouk martingales**: on the canonical Bernoulli product space `(ℕ → Bool, bernoulliHomMeasure ℕ p)` with filtration `bernoulliPrefixFiltration` and failure count `bernoulliZeroCount N ω`, the generating-function process `genFunProcess` coincides with `prodGenFunProcess (bernoulliCenteredStep lam p) v`, while the Krawtchouk polynomial process `coeffProcess` satisfies the one-step conditional expectation property directly from `Krawtchouk.coeff_martingale_recurrence` and forms a `MeasureTheory.Martingale` with expectation $\mathbf{1}_{n = 0}$, together with the binomial expectation bridge `integral_comp_bernoulliZeroCount_eq_sum`.
3. **Sharpness witnesses**: explicit `[Nontrivial]` witnesses exhibiting a nondegenerate mean-zero Krawtchouk martingale at `p = 1 / 2, lam = 2, n = 1` and demonstrating failure of the martingale property when the uncentered parameter `q' ≠ 1 - p` is used.

**Main declarations**

- `Krawtchouk.prefixFiltration`, `Krawtchouk.prodGenFunProcess`, `Krawtchouk.martingale_prodGenFunProcess`, `Krawtchouk.integral_prodGenFunProcess`: prefix filtration and abstract independent mean-zero product martingale.
- `Krawtchouk.bernoulliZeroCount`, `Krawtchouk.bernoulliStep`, `Krawtchouk.bernoulliCenteredStep`, `Krawtchouk.bernoulliPrefixFiltration`: Bernoulli sample-path counts, steps, centered steps, moments, and filtration.
- `Krawtchouk.genFunProcess`, `Krawtchouk.genFunProcess_eq_prod`, `Krawtchouk.martingale_genFunProcess`, `Krawtchouk.coeffProcess`, `Krawtchouk.martingale_coeffProcess`, `Krawtchouk.integral_coeffProcess`, `Krawtchouk.integral_comp_bernoulliZeroCount_eq_sum`: generating-function and Krawtchouk polynomial martingales and binomial expectation formula.
- `Krawtchouk.exists_krawtchouk_martingale_witness`, `Krawtchouk.exists_uncentered_non_martingale_witness`: positive and negative sharpness witnesses.

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Koekoek, Lesky & Swarttouw 2010](https://doi.org/10.1007/978-3-642-05014-5), *Hypergeometric Orthogonal Polynomials and Their q-Analogues*; [Levenshtein 1995](https://doi.org/10.1109/18.412678), *Krawtchouk polynomials and universal bounds for codes and designs in Hamming spaces*; [Griffiths 1971](https://doi.org/10.1111/j.1467-842x.1971.tb01239.x), *Orthogonal Polynomials on the Multinomial Distribution*


### Multivariate Krawtchouk Polynomials and Multinomial Orthogonality

`PaperLib.Combinatorics.Krawtchouk.Multivariate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Krawtchouk/Multivariate.lean) · 38 public theorems · 10 definitions · 1,455 lines

Reusable multivariate Krawtchouk polynomial theory following Diaconis and Griffiths over commutative semirings, commutative rings, and rational algebras, formalised in Lean with standard axioms:

1. **Multinomial index sets and stars-and-bars**: multinomial weight `Krawtchouk.multinomialProb` on `Finset.piAntidiag Finset.univ n`, nonnegativity over ordered semirings, multinomial power expansion `Krawtchouk.sum_piAntidiag_multinomialProb_eq_pow`, and the stars-and-bars cardinality formula `Krawtchouk.card_piAntidiag_univ`.
2. **Multivariate Krawtchouk generating functions, coefficients, and polynomials**: the homogeneous generating polynomial `Krawtchouk.mvGenFun`, extracted coefficient `Krawtchouk.mvCoeff`, degree-sum vanishing, evaluation at pure-state and unit multi-indices (`Krawtchouk.mvCoeff_eval_single_mul`, `Krawtchouk.mvCoeff_single_single`), reduced generating-function representation `Krawtchouk.mvCoeff_reduced` when a reference row of the underlying matrix is identically `1`, and the general polynomial extension `Krawtchouk.mvPoly` in arbitrary scalar variables `ξ : ι → R` over any `ℚ`-algebra via falling factorials (`descPochhammer`), agreeing with `Krawtchouk.mvCoeff` on integer simplices (`Krawtchouk.mvPoly_natCast_eq_mvCoeff`).
3. **Diaconis–Griffiths multinomial orthogonality**: bivariate generating-function identity `Krawtchouk.sum_multinomialProb_smul_rename_mvGenFun` in `MvPolynomial (ι ⊕ ι) R` and full multinomial orthogonality `Krawtchouk.sum_multinomialProb_mul_mvCoeff` for any row-orthogonal matrix `h` with respect to weights `p`.
4. **Univariate binary specialization and concrete witnesses**: identification of two-variable Krawtchouk coefficients for `Krawtchouk.finTwoSignMatrix` with `TauCeti.krawtchouk 2` (`Krawtchouk.mvCoeff_finTwo_eq_tauCeti_two`), together with concrete three-variable rational orthogonality, fractional evaluation, and boundary-sharpness witnesses.

**Main declarations**

- `Krawtchouk.multinomialProb`, `Krawtchouk.multinomialProb_def`, `Krawtchouk.multinomialProb_eq`, `Krawtchouk.map_multinomialProb`, `Krawtchouk.multinomialProb_nonneg`, `Krawtchouk.sum_piAntidiag_multinomialProb_eq_pow`, `Krawtchouk.card_piAntidiag_univ_eq_multichoose`, `Krawtchouk.card_piAntidiag_univ`, `Krawtchouk.piAntidiag_univ_one`.
- `Krawtchouk.mvGenFun`, `Krawtchouk.mvGenFun_def`, `Krawtchouk.mvGenFun_zero`, `Krawtchouk.map_mvGenFun`, `Krawtchouk.isHomogeneous_mvGenFun`, `Krawtchouk.mvCoeff`, `Krawtchouk.mvCoeff_def`, `Krawtchouk.map_mvCoeff`, `Krawtchouk.mvCoeff_zero`, `Krawtchouk.mvCoeff_zero_zero`, `Krawtchouk.mvCoeff_eq_zero_of_sum_ne`, `Krawtchouk.mvCoeff_eval_single_mul`, `Krawtchouk.mvCoeff_single_single`, `Krawtchouk.mvCoeff_reduced`, `Krawtchouk.mvPoly`, `Krawtchouk.mvPoly_def`, `Krawtchouk.mvPoly_zero`, `Krawtchouk.mvPoly_single`, `Krawtchouk.map_mvPoly`, `Krawtchouk.mvPoly_natCast_eq_mvCoeff`.
- `Krawtchouk.sum_multinomialProb_smul_rename_mvGenFun`, `Krawtchouk.sum_multinomialProb_mul_mvCoeff`, `Krawtchouk.sum_multinomialProb_mul_mvCoeff_self`, `Krawtchouk.sum_multinomialProb_mul_mvCoeff_of_ne`.
- `Krawtchouk.finTwoSignMatrix`, `Krawtchouk.mvCoeff_finTwo_eq_tauCeti_two`, `Krawtchouk.mvCoeff_finTwo_cast_eq_tauCeti_two`, `Krawtchouk.finThreeOrthoMatrix`, `Krawtchouk.finThreeOrthoWeights`, `Krawtchouk.finThreeOrthoNorms`, `Krawtchouk.exists_mvKrawtchouk_finThree_witness`, `Krawtchouk.exists_mvKrawtchouk_sharpness_witnesses`.

**Sources**: [Koekoek, Lesky & Swarttouw 2010](https://doi.org/10.1007/978-3-642-05014-5), *Hypergeometric Orthogonal Polynomials and Their q-Analogues*; [Szegő 1939](https://doi.org/10.1090/coll/023), *Orthogonal Polynomials*; [Griffiths 1971](https://doi.org/10.1111/j.1467-842x.1971.tb01239.x), *Orthogonal Polynomials on the Multinomial Distribution*; [Levenshtein 1995](https://doi.org/10.1109/18.412678), *Krawtchouk polynomials and universal bounds for codes and designs in Hamming spaces*


### Krawtchouk Matrices, Binomial Orthogonality, and Weight-Diagonal Inversion

`PaperLib.Combinatorics.Krawtchouk.Orthogonality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Krawtchouk/Orthogonality.lean) · 59 public theorems · 15 definitions · 796 lines

Flags: 3 formalization caveats

Reusable matrix, transform, binomial orthogonality, and weight-diagonal inversion theory for general one-variable Krawtchouk polynomials over commutative rings and fields:

- The $(N + 1) \times (N + 1)$ Krawtchouk matrix $\Phi^{(N)}_{ij} = k_i(j, N)$, row-action transform $\mathcal{K}(f) = f \Phi^{(N)}$, column-action dual transform $\mathcal{K}^*(f) = \Phi^{(N)} f$, and bundled $R$-linear endomorphisms.
- Binomial expectation $\langle f \rangle$, inner product $\langle f, g \rangle$, generating-function pairing $\langle G_N(v), G_N(w) \rangle = (1 + v w \sigma^2)^N$, matrix orthogonality $\Phi B \Phi^T = \Gamma$ over commutative rings with $p + q = 1$, entrywise orthogonality, and the orthogonality inverse $B \Phi^T \Gamma^{-1}$ over characteristic-zero fields.
- Weight-diagonal inversion $\Phi P \Phi = \lambda^N P'$ over commutative rings with $p + q = 1$, its field inverse $\Phi^{-1} = \lambda^{-N} P \Phi P'^{-1}$ requiring neither $\mathrm{char}(K) = 0$ nor $q \ne 0$, transform and dual-transform inversion, agreement with the orthogonality inverse, and rational positive and boundary-sharpness witnesses.

**Main declarations**

- `Krawtchouk.matrix`, `Krawtchouk.map_matrix`, `Krawtchouk.transform`, `Krawtchouk.transform_eq_vecMul`, `Krawtchouk.transformLinearMap`, `Krawtchouk.dualTransform`, `Krawtchouk.dualTransform_eq_mulVec`, `Krawtchouk.dualTransformLinearMap`.
- `Krawtchouk.binomialExpectation`, `Krawtchouk.binomialInner`, `Krawtchouk.binomialInner_genFun`, `Krawtchouk.binomialDiag`, `Krawtchouk.normDiag`, `Krawtchouk.matrix_mul_binomialDiag_mul_transpose`, `Krawtchouk.binomialInner_coeff`, `Krawtchouk.binomialInner_coeff_self`, `Krawtchouk.binomialInner_coeff_of_ne`, `Krawtchouk.normDiagInv`, `Krawtchouk.orthogInv`, `Krawtchouk.matrix_mul_orthogInv`, `Krawtchouk.orthogInv_mul_matrix`.
- `Krawtchouk.probDiag`, `Krawtchouk.probSwapDiag`, `Krawtchouk.sum_genFun_mul_probDiag_mul_coeff`, `Krawtchouk.bivariate_genFun_probDiag`, `Krawtchouk.matrix_mul_probDiag_mul_matrix`, `Krawtchouk.probSwapDiagInv`, `Krawtchouk.invMatrix`, `Krawtchouk.invMatrix_apply`, `Krawtchouk.matrix_mul_invMatrix`, `Krawtchouk.invMatrix_mul_matrix`, `Krawtchouk.vecMul_transform_invMatrix`, `Krawtchouk.invMatrix_mulVec_dualTransform`, `Krawtchouk.orthogInv_eq_invMatrix`.
- `Krawtchouk.exists_rational_ortho_and_inv_witness`, `Krawtchouk.exists_zero_q_inversion_sharpness_witness`, `Krawtchouk.exists_zero_p_inversion_sharpness_witness`.

**Sources**: [Szegő 1939](https://doi.org/10.1090/coll/023), *Orthogonal Polynomials*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Levenshtein 1995](https://doi.org/10.1109/18.412678), *Krawtchouk polynomials and universal bounds for codes and designs in Hamming spaces*; [Krasikov & Litsyn 1996](https://doi.org/10.1006/jcta.1996.0038), *On Integral Zeros of Krawtchouk Polynomials*


### Real Binary Krawtchouk Polynomials: Foundations, Orthogonality, and Recurrence

`PaperLib.Combinatorics.Krawtchouk.RealPoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Krawtchouk/RealPoly.lean) · 40 public theorems · 5 definitions · 776 lines

Flags: 2 formalization caveats

This module develops the foundational real-variable polynomial theory of normalized binary Krawtchouk polynomials $\mathcal{K}_k^{(n)}(x)$ over `ℝ`, bridging `Krawtchouk.coeff` and `TauCeti.krawtchouk` to discrete $L^2$ orthogonality and the symmetric three-term recurrence:

1. **Falling real binomials (`realBinom`, `realBinomPoly`)**: falling factorials divided by `j!`, their polynomial realization `realBinomPoly j`, and specialization to `Nat.choose`.
2. **Normalized binary Krawtchouk polynomials (`realPoly`, `realEval`)**: endpoint values, natural-number evaluations, and bridges to `Krawtchouk.coeff 1 1 1` and `TauCeti.krawtchouk 2`.
3. **Degree, symmetry, reflection, and orthogonality**: exact degree `k`, nonvanishing, and leading coefficient `(-2)^k / (C(n, k) * k!)` for `k ≤ n`, symmetry `k ↔ x`, reflection `x ↦ n - x`, and weighted `L²` orthogonality from `Krawtchouk.binomialInner_coeff`.
4. **Three-term recurrence**: formal ODE on $(1 + X)^{n - j}(1 - X)^j$ lifted to `Polynomial ℝ` for `k + 1 ≤ n`.

**Main declarations**

- `Krawtchouk.realBinom`, `Krawtchouk.realBinomPoly`, `Krawtchouk.realPoly`, `Krawtchouk.realEval`
- `Krawtchouk.realBinom_nat`, `Krawtchouk.eval_realBinomPoly`, `Krawtchouk.natDegree_realBinomPoly`, `Krawtchouk.leadingCoeff_realBinomPoly`
- `Krawtchouk.realPoly_eval`, `Krawtchouk.realEval_at_zero`, `Krawtchouk.realEval_at_nat_len`, `Krawtchouk.realEval_eq_coeff`, `Krawtchouk.realEval_eq_tauCeti`
- `Krawtchouk.coeff_natDegree_realPoly`, `Krawtchouk.natDegree_realPoly`, `Krawtchouk.realPoly_ne_zero`, `Krawtchouk.leadingCoeff_realPoly`
- `Krawtchouk.realEval_symm`, `Krawtchouk.realPoly_comp_sub`, `Krawtchouk.realEval_sub`
- `Krawtchouk.sum_choose_mul_realEval`, `Krawtchouk.sum_choose_mul_realEval_mul_poly_eval_eq_zero`, `Krawtchouk.sum_choose_mul_realEval_mul_poly_eval_eq_zero_of_natDegree`
- `Krawtchouk.realPoly_three_term_recurrence`, `Krawtchouk.realEval_three_term_recurrence`

**Sources**: [Szegő 1939](https://doi.org/10.1090/coll/023), *Orthogonal Polynomials*; [Koekoek, Lesky & Swarttouw 2010](https://doi.org/10.1007/978-3-642-05014-5), *Hypergeometric Orthogonal Polynomials and Their q-Analogues*; [Levenshtein 1995](https://doi.org/10.1109/18.412678), *Krawtchouk polynomials and universal bounds for codes and designs in Hamming spaces*; [Krasikov 2001](https://doi.org/10.1006/jath.2001.3570), *Nonnegative Quadratic Forms and Bounds on Orthogonal Polynomials*; [Krasikov & Litsyn 1996](https://doi.org/10.1006/jcta.1996.0038), *On Integral Zeros of Krawtchouk Polynomials*


