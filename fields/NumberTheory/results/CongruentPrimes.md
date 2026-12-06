# Congruent Primes

Area `PaperLib.NumberTheory.CongruentPrimes` of DeepMind's PaperLib: 18 modules, 216 public theorems, 69 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdmissibleModulusLift` | 11 | Admissible Modulus Lifting, Divisor-Tuple CRT, and Composite-Sieve Progressions |
| `AsymmetricSelbergForm` | 1 | Asymmetric Cross-Coprime $S_2$ Selberg Quadratic-Form Lower Bound |
| `AsymmetricSelbergLinear` | 2 | Asymmetric Fixed-Coordinate Möbius Inversion for the $S_2$ Selberg Linear Form |
| `Basic` | 21 | Base Cases and Hypothesis-Sharpness (under standard Lean axioms) Obstructions for Congruent Primes |
| `BlockPositiveDensity` | 1 | Positive Prime Density in Every Admissible Factorial Block |
| `BlockSimplexBox` | 12 | Multi-Block Dyadic Cutoffs and Good-Tuple Box Concentration |
| `BlockSimplexConcentration` | 1 | Multi-Block Simplex Concentration and Two-Point Projection Bounds |
| `BlockSimplexWeight` | 27 | Multi-Block Maynard Simplex Weights and One-Dimensional Step Moments |
| `Defs` | 35 | $1$-Indexed Primes and Consecutive-Prime Congruence Strings |
| `PairUpperSieve` | 19 | Two-Point Paley–Zygmund Upper-Sieve Completion |
| `ProgressionClusters` | 6 | Unconditional Maynard–Tao Prime Clusters in Arithmetic Progressions |
| `ProgressionSieve` | 7 | Generic-Weight Progression Selberg Sieve Sums $S_1$ and $S_2$ |
| `SelbergMatrix` | 4 | Unified GCD-Matrix Diagonalization of Multidimensional Selberg Quadratic Forms |
| `SelbergTupleInversion` | 13 | Multidimensional Selberg Sieve Weights and Divisor-Tuple Möbius Inversion |
| `Shiu` | 8 | Shiu's Theorem on Strings of Congruent Consecutive Primes |
| `SimplexConcentration` | 15 | Maynard Simplex Step Weights and Product-Measure Concentration |
| `SquarefreeReciprocal` | 26 | Squarefree Reciprocal Totient Sums, Shifted Totients, and Prime-Tail Bounds |
| `WeightedThetaBombieri` | 7 | Shifted Chebyshev Prime-Log Intervals and Weighted Selberg Bombieri–Vinogradov Bounds |

### Admissible Modulus Lifting, Divisor-Tuple CRT, and Composite-Sieve Progressions

`PaperLib.NumberTheory.CongruentPrimes.AdmissibleModulusLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CongruentPrimes/AdmissibleModulusLift.lean) · 11 public theorems · 0 definitions · 761 lines

This module develops Chinese Remainder Theorem modulus-lifting, progression-counting, and intermediate-composite sieving tools for prime-admissible shift sets and multidimensional Selberg sieve supports under standard Lean axioms:

1. **$W$-trick CRT residue lifting** (`Nat.exists_wtrick_modulus_and_residue`): given a prime-admissible shift set $H \subseteq \mathbb{N}$ and a base modulus $W_0 \le B_0$ ($B_0 \ge 9$) with residue $b_0$ satisfying $\gcd(b_0 + h, W_0) = 1$ for all $h \in H$, constructs a lifted modulus $W \ge 2$ divisible by $W_0$ and by every prime $p \le B_0$, together with a residue $\nu_0 \equiv b_0 \pmod{W_0}$ satisfying $\gcd(\nu_0 + h, W) = 1$ for all $h \in H$.
2. **Cross-coprimality obstruction and divisor-tuple CRT** (`Nat.not_exists_modEq_dvd_of_not_crossCoprime`, `Nat.exists_crossCoprime_crt_residue`): characterizes when two Selberg support tuples $v_1, v_2 \in \mathrm{selbergSupportFinset}\,r\,W\,R$ admit simultaneous solutions $n \equiv \nu_0 \pmod W$ with $v_1(i) \mid n + h_i$ and $v_2(i) \mid n + h_i$ across distinct shifts $h_i < B_0$, packaging the joint system into a single congruence class modulo $W \prod_i \mathrm{lcm}(v_1(i), v_2(i))$ and preserving coprimality at external shifts $h_{\mathrm{ext}} < B_0$.
3. **Progression counting and prime-log Chebyshev difference** (`Nat.abs_card_Ico_modEq_sub_le`, `Nat.sum_Ico_modEq_prime_log_eq_thetaIntMod_sub`): bounds the discrepancy between the count of $n \in [A, B)$ with $n \equiv c \pmod q$ and $(B - A)/q$ by $2$, and identifies the prime-logarithm sum over $n \in [N, 4N)$ with $n \equiv c \pmod q$ and $n + h_0$ prime as a difference of `Chebyshev.thetaIntMod` values.
4. **Admissible $q$-multiple tuples and intermediate-composite sieving** (`Nat.exists_admissible_mul_finset_zero_mem`, `Nat.exists_bftb_composite_sieve_modulus`): following Maynard (2015) and Banks, Freiberg, and Turnage-Butterbaugh (2015), constructs prime-admissible $K$-tuples of multiples of $q$ containing $0$, and lifts a coprime residue $a \pmod q$ to $(W_0, b_0, P_{\max})$ forcing every prime $y \in [x, x + \max H]$ along $x \equiv b_0 \pmod{W_0}$ ($x \ge P_{\max}$) to lie at a shift $y - x \in H$.

**Main declarations**

- `Nat.exists_wtrick_modulus_and_residue`: $W$-trick modulus and coprime residue lift across all primes $p \le B_0$.
- `Nat.not_exists_modEq_dvd_of_not_crossCoprime`, `Nat.exists_crossCoprime_crt_residue`: cross-coprimality local obstruction and simultaneous divisor-tuple CRT consolidation.
- `Nat.abs_card_Ico_modEq_sub_le`, `Nat.sum_Ico_modEq_prime_log_eq_thetaIntMod_sub`: progression counting in half-open intervals and `Chebyshev.thetaIntMod` difference identity on $[N, 4N)$.
- `Nat.exists_admissible_mul_finset_zero_mem`, `Nat.exists_bftb_composite_sieve_modulus`: prime-admissible $q$-multiple shift sets containing $0$ and CRT composite-sieving progressions.
- `Nat.card_Ico_two_ten_modEq_one_mod_three`, `Nat.isPrimeAdmissible_zero_eight_twentyfour`, `Nat.exists_wtrick_lift_zero_eight_twentyfour`, `Nat.exists_crossCoprime_crt_residue_two_thirty_twelve`: concrete evaluation and non-vacuity witnesses.

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Maynard 2016](https://doi.org/10.1112/s0010437x16007296), *Dense clusters of primes in subsets*; [Maynard 2014](https://doi.org/10.4007/annals.2015.181.1.7), *Small gaps between primes*; [Shiu 2000](https://doi.org/10.1112/s0024610799007863), *Strings of Congruent Primes*


### Asymmetric Cross-Coprime $S_2$ Selberg Quadratic-Form Lower Bound

`PaperLib.NumberTheory.CongruentPrimes.AsymmetricSelbergForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CongruentPrimes/AsymmetricSelbergForm.lean) · 1 public theorems · 7 definitions · 1,039 lines

Using `Nat.selbergS2LinearForm_insertNth_eq` from `PaperLib.NumberTheory.CongruentPrimes.AsymmetricSelbergLinear`, this module establishes the multidimensional cross-coprime $S_2$ Selberg quadratic-form lower bound at any fixed coordinate $j \in \{0, \dots, d\}$ without assuming coordinate-insertion symmetry on the weight $y : (\mathrm{Fin}\,(d + 1) \to \mathbb{N}) \to \mathbb{R}$.

**Main declarations**

- `Nat.asymmSelbergS2QuadForm_ge`: quantitative lower bound on the $d$-dimensional ($d \ge 1$) cross-coprime $S_2$ Selberg quadratic form without symmetry assumptions.

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Greaves, Harman & Huxley 1997](https://doi.org/10.1017/cbo9780511526091), *Sieve Methods, Exponential Sums, and their Applications in Number Theory*; [Maynard 2014](https://doi.org/10.4007/annals.2015.181.1.7), *Small gaps between primes*; [Maynard 2016](https://doi.org/10.1112/s0010437x16007296), *Dense clusters of primes in subsets*; [Goldston, Pintz & Yıldırım 2009](https://doi.org/10.4007/annals.2009.170.819), *Primes in tuples I*


### Asymmetric Fixed-Coordinate Möbius Inversion for the $S_2$ Selberg Linear Form

`PaperLib.NumberTheory.CongruentPrimes.AsymmetricSelbergLinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CongruentPrimes/AsymmetricSelbergLinear.lean) · 2 public theorems · 0 definitions · 496 lines

This module removes the coordinate-insertion symmetry hypothesis from the multidimensional $S_2$ Selberg linear-form Möbius inversion of `PaperLib.NumberTheory.CongruentPrimes.SelbergTupleInversion` under standard Lean axioms.

**Main declarations**

- `Nat.selbergS2LinearForm_insertNth_eq`: exact Möbius inversion of `Nat.selbergS2LinearForm` at coordinate $j$ without symmetry assumptions.
- `Nat.selbergS2LinearForm_insertNth_witness`: explicit asymmetric $2$-dimensional evaluation and non-symmetry witness.

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Greaves, Harman & Huxley 1997](https://doi.org/10.1017/cbo9780511526091), *Sieve Methods, Exponential Sums, and their Applications in Number Theory*; [Maynard 2014](https://doi.org/10.4007/annals.2015.181.1.7), *Small gaps between primes*; [Maynard 2016](https://doi.org/10.1112/s0010437x16007296), *Dense clusters of primes in subsets*; [Goldston, Pintz & Yıldırım 2009](https://doi.org/10.4007/annals.2009.170.819), *Primes in tuples I*


### Base Cases and Hypothesis-Sharpness (under standard Lean axioms) Obstructions for Congruent Primes

`PaperLib.NumberTheory.CongruentPrimes.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CongruentPrimes/Basic.lean) · 21 public theorems · 0 definitions · 287 lines

This module develops standard Lean axioms consequences of `Nat.nthPrimeOne`, `Nat.HasConsecutivePrimesModEq`, and `Nat.HasConsecutivePrimesModOne`, free of external `megatheorem` axioms:

1. **Arbitrary-length trivial-modulus base cases ($q = 1$, $q = 2$)**: every prime modulo $1$ satisfies any congruence, and every prime $p_n \ge 3$ ($n \ge 2$) is odd, yielding infinitely many runs of consecutive primes congruent to $a \pmod{q}$ whenever $q \in \{1, 2\}$ and $\gcd(a, q) = 1$.
2. **Unconditional single-prime ($k = 1$) arithmetic progression base cases via Dirichlet's theorem**: infinitely many primes $p_n \equiv a \pmod{q}$ and arbitrary shifts $m$ satisfying $p_{m+n} \equiv a \pmod{q}$ whenever $q \ge 1$ and $\gcd(a, q) = 1$, giving unconditional $k = 1$ witnesses for `Nat.HasConsecutivePrimesModEq q a 1` and `Nat.HasConsecutivePrimesModOne q 1`.
3. **Explicit small-modulus witnesses and negative witnesses**: explicit witnesses $m = 1$ for `Nat.HasConsecutivePrimesModOne 2 1 1` and $m = 5$ for `Nat.HasConsecutivePrimesModOne 4 2 5` ($p_6 = 13$, $p_7 = 17$), together with the negative witness `¬ Nat.HasConsecutivePrimesModOne 2 1 0`.
4. **Hypothesis-sharpness counterexamples**: refutations showing that neither coprimality $\gcd(a, q) = 1$ (which fails whenever $\gcd(a, q) > 1$ and $k \ge 2$) nor positivity $q \ge 1$ (which fails at $q = 0$ for every $k \ge 1$) can be dropped from Shiu's theorem.

**Main declarations**

- `Nat.frequently_nth_prime_add_modEq_one`, `Nat.hasConsecutivePrimesModEq_one_left`, `Nat.frequently_nth_prime_add_modEq_two`, `Nat.hasConsecutivePrimesModOne_two`: arbitrary-length base cases (under standard Lean axioms) at $q = 1$ and $q = 2$.
- `Nat.frequently_nth_prime_modEq`, `Nat.exists_nthPrimeOne_add_modEq`, `Nat.exists_nthPrimeOne_add_modEq_one`, `Nat.frequently_hasConsecutivePrimesModEq_one`, `Nat.frequently_hasConsecutivePrimesModOne_one`, `Nat.exists_hasConsecutivePrimesModEq_one`, `Nat.exists_hasConsecutivePrimesModOne_one`: unconditional Dirichlet ($k = 1$) witnesses.
- `Nat.hasConsecutivePrimesModOne_two_one_one`, `Nat.exists_dyadic_consecutive_primes_one`, `Nat.hasConsecutivePrimesModOne_four_two_five`, `Nat.exists_dyadic_consecutive_primes_two`, `Nat.not_hasConsecutivePrimesModOne_two_one_zero`: explicit witnesses and non-tautologicality.
- `Nat.not_exists_hasConsecutivePrimesModEq_of_not_coprime`, `Nat.not_frequently_nth_prime_add_modEq_of_not_coprime`, `Nat.not_frequently_nth_prime_add_modEq_zero`: hypothesis-sharpness refutations for $\gcd(a, q)$ and $q \ge 1$.

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Shiu 2000](https://doi.org/10.1112/s0024610799007863), *Strings of Congruent Primes*; [Maynard 2016](https://doi.org/10.1112/s0010437x16007296), *Dense clusters of primes in subsets*; [Maynard 2014](https://doi.org/10.4007/annals.2015.181.1.7), *Small gaps between primes*


### Positive Prime Density in Every Admissible Factorial Block

`PaperLib.NumberTheory.CongruentPrimes.BlockPositiveDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CongruentPrimes/BlockPositiveDensity.lean) · 1 public theorems · 0 definitions · 1,189 lines

This module combines the uniform multi-block simplex concentration theorem `Nat.exists_blockSimplexWeight_concentration` with the progression Selberg sieve bounds (`Nat.sum_progressionSieveWeight_le`, `Nat.sum_prime_log_progressionSieveWeight_coord_ge`, and `Nat.sum_pairUpperSieveWeight_le`) and a finite-set Paley–Zygmund argument to establish a block-uniform positive prime-hit density theorem (`Nat.exists_block_sieve_positive_density`) on the factorial admissible blocks `Nat.factorialBlock Nat.blockSize` under standard Lean axioms.

**Main declarations**

- `Nat.exists_block_sieve_positive_density`: existence of an absolute constant $c_0 > 0$ such that for every $M \ge 1$ there exist a nonempty finite window $A \subseteq [M, \infty)$ and nonnegative weights $w : \mathbb{N} \to \mathbb{R}_{\ge 0}$ with positive total weight such that every block `Nat.factorialBlock Nat.blockSize j` ($j < M$) contains a shift $h$ making $n + h$ prime on at least a $c_0$-fraction of the $w$-weighted window $A$.

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Greaves, Harman & Huxley 1997](https://doi.org/10.1017/cbo9780511526091), *Sieve Methods, Exponential Sums, and their Applications in Number Theory*; [Maynard 2016](https://doi.org/10.1112/s0010437x16007296), *Dense clusters of primes in subsets*; [Maynard 2014](https://doi.org/10.4007/annals.2015.181.1.7), *Small gaps between primes*; [Shiu 2000](https://doi.org/10.1112/s0024610799007863), *Strings of Congruent Primes*


### Multi-Block Dyadic Cutoffs and Good-Tuple Box Concentration

`PaperLib.NumberTheory.CongruentPrimes.BlockSimplexBox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CongruentPrimes/BlockSimplexBox.lean) · 12 public theorems · 2 definitions · 1,001 lines

This module defines dyadically scaled multi-block sieve cutoffs `Nat.blockCutoff`, proves basic coprime-squarefree divisor tail bounds, establishes the half-mass good-tuple concentration theorem `Nat.exists_blockSimplexGood_subset` inside dependent coordinate boxes, and evaluates `Nat.blockSimplexWeight` on good tuples under standard Lean axioms.

**Main declarations**

- `Nat.blockCutoff`, `Nat.blockCutoff_def`, `Nat.blockCutoffProd`, `Nat.blockCutoffProd_def`, `Nat.prod_blockCutoff_eq_blockCutoffProd`, `Nat.le_blockCutoff`, `Nat.blockCutoff_le_blockCutoffProd`, `Nat.log_blockCutoff_ge_div_pow_two_mul_log_prod`, `Nat.log_blockCutoff_le_div_pow_two_mul_log_prod`: dyadic block cutoffs $R_b = R_{\mathrm{base}}^{2^{M - 1 - b}}$ with product $R_{\mathrm{all}} = R_{\mathrm{base}}^{2^M - 1}$, monotonicity, and logarithmic bounds.
- `Nat.sum_sqfreeCoprimeFinset_dvd_le`, `Nat.sum_sqfreeCoprimeFinset_primeInvTotientSum_mul_le`: antitone weighted divisor and prime reciprocal totient bounds over `Nat.sqfreeCoprimeFinset`.
- `Nat.exists_blockSimplexGood_subset`: Chebyshev concentration showing that pairwise coprime, log-bounded, small-prime-divisor tuples capture at least half the $L^2$ mass of any coordinate sub-box.
- `Nat.blockSimplexWeight_eq_prod_step_of_good`, `Nat.blockSimplexWeight_pair_support`: exact product evaluation on good tuples and six-part `PairUpperSieve` support property.

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Greaves, Harman & Huxley 1997](https://doi.org/10.1017/cbo9780511526091), *Sieve Methods, Exponential Sums, and their Applications in Number Theory*; [Maynard 2016](https://doi.org/10.1112/s0010437x16007296), *Dense clusters of primes in subsets*; [Maynard 2014](https://doi.org/10.4007/annals.2015.181.1.7), *Small gaps between primes*


### Multi-Block Simplex Concentration and Two-Point Projection Bounds

`PaperLib.NumberTheory.CongruentPrimes.BlockSimplexConcentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CongruentPrimes/BlockSimplexConcentration.lean) · 1 public theorems · 0 definitions · 1,225 lines

This module proves uniform multi-block concentration, coordinatewise diagonal lower bounds, and two-point completed upper-sieve second-moment bounds for `Nat.blockSimplexWeight` with dyadic cutoffs `Nat.blockCutoff M R_base` under standard Lean axioms.

**Main declarations**

- `Nat.exists_blockSimplexWeight_concentration`: uniform multi-block concentration theorem giving $D_{\mathrm{blk}} \ge c_{\mathrm{vol}} L_{\mathrm{all}}^{d + 1}$, coordinatewise diagonal lower bounds $k_{b_0} N_{\mathrm{diag}}(j) \ge \frac{1}{6000} L_{\mathrm{all}} D_{\mathrm{blk}}$, and two-point upper-sieve second-moment bounds $\le (5 / k_{b_0}^2) D_{\mathrm{blk}}$.

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Greaves, Harman & Huxley 1997](https://doi.org/10.1017/cbo9780511526091), *Sieve Methods, Exponential Sums, and their Applications in Number Theory*; [Maynard 2016](https://doi.org/10.1112/s0010437x16007296), *Dense clusters of primes in subsets*; [Maynard 2014](https://doi.org/10.4007/annals.2015.181.1.7), *Small gaps between primes*


### Multi-Block Maynard Simplex Weights and One-Dimensional Step Moments

`PaperLib.NumberTheory.CongruentPrimes.BlockSimplexWeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CongruentPrimes/BlockSimplexWeight.lean) · 27 public theorems · 10 definitions · 915 lines

This module constructs dyadically growing block sizes `Nat.blockSize`, the block-indexed coordinate bijection `Nat.blockCoordIndex` / `Nat.blockCoordEquiv`, one-dimensional step moments `Nat.simplexMu1`, `Nat.simplexMu2`, `Nat.simplexMuLog` with sharp bounds `Nat.simplex_moment_bounds`, and the multi-block Maynard simplex sieve weight `Nat.blockSimplexWeight` over `Fin (Nat.blockDim M + 1) → ℕ` under standard Lean axioms.

**Main declarations**

- `Nat.blockSize`, `Nat.blockSize_def`, `Nat.eight_le_blockSize`, `Nat.pow_two_le_log_blockSize`, `Nat.log_blockSize_le_pow_two`: dyadic block sizes $k_b \ge 8$ with $2^{b + 2} \le \log k_b \le 2^{b + 3}$.
- `Nat.factorialBlockStart_eq_sum_range`, `Nat.eight_le_factorialBlockStart_blockSize`, `Nat.blockDim`, `Nat.blockDim_def`, `Nat.blockDim_zero`, `Nat.seven_le_blockDim`, `Nat.blockDim_add_one`: cumulative dimension $K = \sum_{b < M} k_b = \mathrm{blockDim}\,M + 1$.
- `Nat.blockCoordIndex`, `Nat.blockCoordIndex_val`, `Nat.blockCoordIndex_injective`, `Nat.blockCoordIndex_bijective`, `Nat.blockCoordEquiv`, `Nat.blockCoordEquiv_apply`, `Nat.blockCoordEquiv_symm_apply`: bijective flattening of $(b, i) \in \Sigma_{b < M} \mathrm{Fin}\,(k_b)$ into $\mathrm{Fin}\,K$.
- `Nat.simplexMu1`, `Nat.simplexMu1_def`, `Nat.simplexMu2`, `Nat.simplexMu2_def`, `Nat.simplexMuLog`, `Nat.simplexMuLog_def`, `Nat.simplexStepWeight_log_ratio_le`, `Nat.simplexStepWeight_eq_zero_of_le`, `Nat.simplex_moment_bounds`: public one-dimensional step moments $\mu_1, \mu_2, \mu_{\mathrm{log}}$ and sharp logarithmic bounds.
- `Nat.blockSimplexWeight`, `Nat.blockSimplexWeight_def`, `Nat.blockSimplexWeight_zero`, `Nat.blockSimplexWeight_support`, `Nat.blockSimplexWeight_nonneg`, `Nat.blockSimplexWeight_le_one`, `Nat.blockSimplexWeight_le_prod_step`: multi-block simplex weight with global squarefreeness and prime-divisor reciprocal cutoff `primeInvTotientSum ≤ 1/16`.

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Greaves, Harman & Huxley 1997](https://doi.org/10.1017/cbo9780511526091), *Sieve Methods, Exponential Sums, and their Applications in Number Theory*; [Maynard 2016](https://doi.org/10.1112/s0010437x16007296), *Dense clusters of primes in subsets*; [Maynard 2014](https://doi.org/10.4007/annals.2015.181.1.7), *Small gaps between primes*


### $1$-Indexed Primes and Consecutive-Prime Congruence Strings

`PaperLib.NumberTheory.CongruentPrimes.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CongruentPrimes/Defs.lean) · 35 public theorems · 3 definitions · 276 lines

This module defines the canonical $1$-indexed prime sequence $p_n = \mathrm{nth}\,\mathrm{Prime}\, (n - 1)$ (`Nat.nthPrimeOne`), matching the analytic convention $2 = p_1 < p_2 < \dots$, and the predicates `Nat.HasConsecutivePrimesModEq` and `Nat.HasConsecutivePrimesModOne` asserting that $k$ consecutive primes $p_{m+1}, \dots, p_{m+k}$ lie in a prescribed residue class modulo $q$:

- **The $1$-indexed prime sequence (`Nat.nthPrimeOne`)**: small evaluations $p_0, \dots, p_7$, primality, lower bounds, monotonicity on $\mathbb{N}$, strict monotonicity on $\{n \in \mathbb{N} \mid 1 \le n\}$, surjectivity onto primes via `Nat.count`, and the Bertrand upper bound $p_n \le 2^n$ for $n \ge 1$.
- **Consecutive congruent prime blocks (`Nat.HasConsecutivePrimesModEq`, `Nat.HasConsecutivePrimesModOne`)**: decidability, monotonicity in block length, divisibility inheritance in the modulus, base-power monotonicity across $b^{n_1} \mid b^{n_2}$, and indexing bridges between `Nat.nthPrimeOne` blocks and $0$-indexed `Nat.nth Nat.Prime` blocks.

**Main declarations**

- `Nat.nthPrimeOne`, `Nat.strictMonoOn_nthPrimeOne`, `Nat.nthPrimeOne_le_two_pow`: $1$-indexed primes $p_n$ and Bertrand's exponential upper bound.
- `Nat.HasConsecutivePrimesModEq`, `Nat.HasConsecutivePrimesModOne`: consecutive-prime congruence predicates modulo $q$.
- `Nat.hasConsecutivePrimesModEq_iff_nth`, `Nat.HasConsecutivePrimesModEq.mono_length`, `Nat.HasConsecutivePrimesModEq.of_dvd`, `Nat.HasConsecutivePrimesModOne.mono_pow`, `Nat.HasConsecutivePrimesModOne.last_modEq`: indexing bridges and structural permanence.

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Maynard 2014](https://doi.org/10.4007/annals.2015.181.1.7), *Small gaps between primes*; [Maynard 2016](https://doi.org/10.1112/s0010437x16007296), *Dense clusters of primes in subsets*; [Shiu 2000](https://doi.org/10.1112/s0024610799007863), *Strings of Congruent Primes*; [Goldston, Pintz & Yıldırım 2009](https://doi.org/10.4007/annals.2009.170.819), *Primes in tuples I*


### Two-Point Paley–Zygmund Upper-Sieve Completion

`PaperLib.NumberTheory.CongruentPrimes.PairUpperSieve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CongruentPrimes/PairUpperSieve.lean) · 19 public theorems · 6 definitions · 1,380 lines

Flags: 1 formalization caveat

This module establishes the two-point Paley–Zygmund upper-sieve reduction for multidimensional Selberg sieves under standard Lean axioms.

**Main declarations**

- `Nat.primeInvTotientSum`: sum of $\varphi(p)^{-1}$ over prime factors $p \mid u$.
- `Nat.pairTuple`: updates two coordinates $\iota_1, \iota_2$ of a tuple.
- `Nat.pairProjectionWeight`: two-coordinate marginalized weight sum $F_0(r'')$.
- `Nat.pairCompletionMass`, `Nat.pairCompletionMass_ge`: two-coordinate coprime completion mass and uniform lower bound $\ge \frac{1}{4} S_W(R_p)^2$.
- `Nat.pairUpperSieveWeight`: completed two-point upper-sieve weight taking values in $[0, 1]$.
- `Nat.progressionSieveSum_pairUpperSieveWeight_eq`, `Nat.sum_pairUpperSieveWeight_sq_div_totient_le`, `Nat.sum_pairUpperSieveWeight_le`: exact sieve identity on prime pairs and second-moment upper bounds.

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Greaves, Harman & Huxley 1997](https://doi.org/10.1017/cbo9780511526091), *Sieve Methods, Exponential Sums, and their Applications in Number Theory*; [Maynard 2016](https://doi.org/10.1112/s0010437x16007296), *Dense clusters of primes in subsets*; [Maynard 2014](https://doi.org/10.4007/annals.2015.181.1.7), *Small gaps between primes*; [Goldston, Pintz & Yalçin Yıldırım 2010](https://doi.org/10.1007/s11511-010-0044-9), *Primes in tuples II*


### Unconditional Maynard–Tao Prime Clusters in Arithmetic Progressions

`PaperLib.NumberTheory.CongruentPrimes.ProgressionClusters` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CongruentPrimes/ProgressionClusters.lean) · 6 public theorems · 5 definitions · 1,216 lines

This module assembles the multidimensional Selberg sieve, $W$-trick Chinese Remainder Theorem modulus lifting, unified gcd-matrix quadratic-form diagonalization, symmetric Maynard simplex product-measure concentration, and composite-modulus Bombieri–Vinogradov equidistribution to prove unconditional existence of bounded-gap prime clusters inside coprime arithmetic progressions under standard Lean axioms:

1. **Elementary progression-cluster base cases and coprimality sharpness** (`Nat.admissible_prime_clusters_modEq_zero`, `Nat.admissible_prime_clusters_modEq_one`, `Nat.not_prime_clusters_modEq_card_of_not_coprime`, `Nat.not_prime_clusters_modEq_zero_two_mod_four`): unconditional $m = 0$ and $m = 1$ progression-cluster theorems (via Dirichlet's theorem on primes in arithmetic progressions) and local greatest-common-divisor obstructions when $(b_0 + h_0, W_0) > 1$.
2. **Progression Selberg sieve moments $S_1$ and $S_2$**: upper bounds for the $S_1$ progression weight sum on $[N, 4N) \cap \{n \equiv \nu_0 \pmod W\}$ and lower bounds for the $S_2$ prime-logarithm sum across shifted coordinates $n + h_j$, cancelling $\varphi(W)$ against the Maynard simplex concentration ratio.
3. **Unconditional Maynard–Tao prime clusters in arithmetic progressions** (`Nat.maynard_tao_admissible_prime_clusters_modEq`, `Nat.maynard_tao_admissible_prime_clusters_modEq_ge`): for every $m \in \mathbb{N}$, there exists $k \ge m$ such that every prime-admissible $H \subseteq \mathbb{N}$ of size $|H| = k$ (or $|H| \ge k$) and every progression $b_0 \pmod{W_0}$ ($W_0 \ge 1$) with $\gcd(b_0 + h, W_0) = 1$ for all $h \in H$ yields infinitely many $n \equiv b_0 \pmod{W_0}$ for which $n + H$ contains at least $m$ primes.

**Main declarations**

- `Nat.admissible_prime_clusters_modEq_zero`, `Nat.admissible_prime_clusters_modEq_one`: elementary $m = 0$ and Dirichlet $m = 1$ progression-cluster base cases.
- `Nat.not_prime_clusters_modEq_card_of_not_coprime`, `Nat.not_prime_clusters_modEq_zero_two_mod_four`: coprimality sharpness obstructions.
- `Nat.maynard_tao_admissible_prime_clusters_modEq`: unconditional Maynard–Tao theorem for $m$-prime clusters in coprime arithmetic progressions on exact-cardinality prime-admissible sets.
- `Nat.maynard_tao_admissible_prime_clusters_modEq_ge`: subset-monotonicity corollary for prime-admissible sets of cardinality at least $k$.

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Greaves, Harman & Huxley 1997](https://doi.org/10.1017/cbo9780511526091), *Sieve Methods, Exponential Sums, and their Applications in Number Theory*; [Maynard 2016](https://doi.org/10.1112/s0010437x16007296), *Dense clusters of primes in subsets*; [Maynard 2014](https://doi.org/10.4007/annals.2015.181.1.7), *Small gaps between primes*; [Shiu 2000](https://doi.org/10.1112/s0024610799007863), *Strings of Congruent Primes*


### Generic-Weight Progression Selberg Sieve Sums $S_1$ and $S_2$

`PaperLib.NumberTheory.CongruentPrimes.ProgressionSieve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CongruentPrimes/ProgressionSieve.lean) · 7 public theorems · 3 definitions · 580 lines

This module isolates and generalizes the arithmetic-progression Selberg sieve $S_1$ upper bound and fixed-coordinate prime-logarithm $S_2$ lower bound of `PaperLib.NumberTheory.CongruentPrimes.ProgressionClusters` to arbitrary bounded weights $y : (\mathrm{Fin}\,(d + 1) \to \mathbb{N}) \to \mathbb{R}$ (`∀ r, |y r| ≤ 1`) under standard Lean axioms.

**Main declarations**

- `Nat.progressionAPWindow`, `Nat.progressionAPWindow_def`, `Nat.mem_progressionAPWindow_iff`: dyadic residue-class window $\{n \in [N, 4N) : n \equiv \nu_0 \pmod W\}$.
- `Nat.progressionSieveSum`, `Nat.progressionSieveWeight`: Selberg sieve divisor sum and squared sieve weight on shifted tuples $n + h$.
- `Nat.sum_progressionSieveWeight_le`: $S_1$ upper bound over `Nat.progressionAPWindow` for any bounded weight $y$.
- `Nat.sum_prime_log_progressionSieveWeight_coord_ge`: $S_2$ coordinate prime-logarithm lower bound over `Nat.progressionAPWindow` for any bounded weight $y$.

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Greaves, Harman & Huxley 1997](https://doi.org/10.1017/cbo9780511526091), *Sieve Methods, Exponential Sums, and their Applications in Number Theory*; [Maynard 2014](https://doi.org/10.4007/annals.2015.181.1.7), *Small gaps between primes*; [Maynard 2016](https://doi.org/10.1112/s0010437x16007296), *Dense clusters of primes in subsets*; [Goldston, Pintz & Yıldırım 2009](https://doi.org/10.4007/annals.2009.170.819), *Primes in tuples I*


### Unified GCD-Matrix Diagonalization of Multidimensional Selberg Quadratic Forms

`PaperLib.NumberTheory.CongruentPrimes.SelbergMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CongruentPrimes/SelbergMatrix.lean) · 4 public theorems · 8 definitions · 1,302 lines

This module diagonalizes the $(d + 1)$-dimensional $S_1$ and $d$-dimensional $S_2$ cross-coprime Selberg sieve quadratic forms via unified $r \times r$ gcd-matrix parametrization and prime-tail Euler-product bounds under standard Lean axioms:

1. **Unified $r \times r$ gcd-matrix identity**: expanding the cross-coprime indicator $\prod_{i_1 \ne i_2} \sum_{s \mid \gcd(v_{1, i_1}, v_{2, i_2})} \mu(s)$ together with the diagonal least-common-multiple identities expresses both quadratic forms as sums over matrices $M : \mathrm{Fin}\,r \times \mathrm{Fin}\,r \to \mathbb{N}$ in $\mathcal{U}_W(R)^{r \times r}$ having squarefree entry product, weighted by row-product and column-product evaluations of `Nat.selbergS1LinearForm` and `Nat.selbergS2LinearForm`.
2. **Upper bound for the $S_1$ quadratic form** (`Nat.selbergS1QuadForm_le`): splitting matrices into diagonal and off-diagonal contributions bounds the $S_1$ form above by $\sum_u y(u)^2 / \prod_i \varphi(u_i) + C_1 (B_0 - 1)^{-1} S_W(R)^{d + 1}$ when all primes $p \le B_0$ ($B_0 \ge 9$) divide $W$.
3. **Lower bound for the $S_2$ quadratic form** (`Nat.selbergS2QuadForm_ge`): isolating the $m' = (1, \dots, 1)$ main term on diagonal matrices and bounding both the diagonal cross-term and off-diagonal matrices via prime-tail Euler-product moments bounds the $S_2$ form below by $\sum_{u'} (\prod_i \varphi(u'_i))^{-1} (\sum_{r_0} y(u', r_0)/\varphi(r_0))^2
- C_2 (B_0 - 1)^{-1} S_W(R)^{d + 2}$ for $d \ge 1$.

**Main declarations**

- `Nat.selbergS1QuadForm_le`: quantitative upper bound for the $(d + 1)$-dimensional cross-coprime $S_1$ Selberg quadratic form.
- `Nat.selbergS2QuadForm_ge`: quantitative lower bound for the $d$-dimensional cross-coprime $S_2$ Selberg quadratic form when $d \ge 1$.
- `Nat.selbergSupportFinset_two_two_four`, `Nat.selbergS1LinearForm_one_two_four`: explicit two-dimensional support and linear-form evaluation witnesses.

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Maynard 2014](https://doi.org/10.4007/annals.2015.181.1.7), *Small gaps between primes*; [Goldston, Pintz & Yıldırım 2009](https://doi.org/10.4007/annals.2009.170.819), *Primes in tuples I*


### Multidimensional Selberg Sieve Weights and Divisor-Tuple Möbius Inversion

`PaperLib.NumberTheory.CongruentPrimes.SelbergTupleInversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CongruentPrimes/SelbergTupleInversion.lean) · 13 public theorems · 5 definitions · 1,032 lines

This module develops multidimensional Selberg sieve weights on squarefree $W$-coprime tuples and proves exact divisor-tuple Möbius inversion formulas for the $S_1$ and $S_2$ linear forms under standard Lean axioms:

1. **Support finsets and cardinality bounds** (`Nat.selbergSupportFinset`, `Nat.mem_selbergSupportFinset_iff`, `Nat.card_selbergSupportFinset_le`): the finite set of $k$-tuples $v : \mathrm{Fin}\,k \to \mathbb{N}$ whose coordinate product satisfies $\prod_i v_i < R$, is squarefree, and is coprime to $W$, bounded in size by $R (1 + \log R)^k$ for $R \ge 1$.
2. **Multidimensional Selberg weights** (`Nat.selbergTupleLambda`, `Nat.abs_selbergTupleLambda_le`, `Nat.sum_selbergTupleLambda_of_prime`): pointwise Landau-type upper bound $(4(1 + \log R))^{2k}$ when $|y| \le 1$, and prime-coordinate dimension reduction when $n_j \ge R$ is prime.
3. **Divisor-tuple Möbius inversions** (`Nat.selbergS1LinearForm`, `Nat.selbergS1LinearForm_eq`, `Nat.selbergS2LinearForm`, `Nat.selbergS2LinearForm_eq`): exact evaluation of the divisor sums $\sum_{a \mid v} \lambda_v / \prod_i v_i$ and $\sum_{a' \mid v'} \lambda_{j.\mathrm{insertNth}\,1\,v'} / \prod_i \varphi(v'_i)$ together with explicit evaluation witnesses.

**Main declarations**

- `Nat.selbergSupportFinset`, `Nat.mem_selbergSupportFinset_iff`, `Nat.card_selbergSupportFinset_le`: support finset of squarefree $W$-coprime $k$-tuples and divisor-hyperbola cardinality bound.
- `Nat.selbergTupleLambda`, `Nat.abs_selbergTupleLambda_le`, `Nat.sum_selbergTupleLambda_of_prime`: multidimensional Selberg sieve weights, pointwise bound, and prime-coordinate dimension reduction.
- `Nat.selbergS1LinearForm`, `Nat.selbergS1LinearForm_eq`, `Nat.selbergS2LinearForm`, `Nat.selbergS2LinearForm_eq`: exact Möbius inversions of the $S_1$ and $S_2$ linear forms.
- `Nat.selbergSupportFinset_one_two_four`, `Nat.selbergTupleLambda_one_two_four_one`: explicit evaluation witnesses.

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Greaves, Harman & Huxley 1997](https://doi.org/10.1017/cbo9780511526091), *Sieve Methods, Exponential Sums, and their Applications in Number Theory*; [Maynard 2014](https://doi.org/10.4007/annals.2015.181.1.7), *Small gaps between primes*; [Maynard 2016](https://doi.org/10.1112/s0010437x16007296), *Dense clusters of primes in subsets*; [Goldston, Pintz & Yıldırım 2009](https://doi.org/10.4007/annals.2009.170.819), *Primes in tuples I*


### Shiu's Theorem on Strings of Congruent Consecutive Primes

`PaperLib.NumberTheory.CongruentPrimes.Shiu` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CongruentPrimes/Shiu.lean) · 8 public theorems · 0 definitions · 201 lines

This module proves D. K. L. Shiu's theorem on arbitrarily long strings of consecutive primes in coprime arithmetic progressions (Shiu 2000, *J. London Math. Soc.* (2) 61, 359–373, Theorem 1) under standard Lean axioms via the Maynard–Tao prime-cluster method in arithmetic progressions (`Nat.maynard_tao_admissible_prime_clusters_modEq`) combined with the intermediate-composite Chinese Remainder Theorem sieve of Banks, Freiberg, and Turnage-Butterbaugh (*Acta Arith.* 167 (2015), 261–266), together with corollaries for threshold existence, $1$-indexed consecutive blocks (`Nat.HasConsecutivePrimesModEq` and `Nat.HasConsecutivePrimesModOne`), and base-power moduli $b^n$.

**Main declarations**

- `Nat.frequently_nth_prime_add_modEq`: for every $q \ge 1$, every $a$ coprime to $q$, and every string length $k \in \mathbb{N}$, infinitely many $n \in \mathbb{N}$ satisfy `∀ j < k, Nat.nth Nat.Prime (n + j) ≡ a [MOD q]`.
- `Nat.exists_gt_nth_prime_add_modEq`: threshold existence of a $0$-indexed starting position $n \ge N$.
- `Nat.frequently_hasConsecutivePrimesModEq`, `Nat.exists_hasConsecutivePrimesModEq`: $1$-indexed congruent consecutive-prime blocks.
- `Nat.frequently_hasConsecutivePrimesModOne`, `Nat.exists_hasConsecutivePrimesModOne`: specialization to residue $a = 1$.
- `Nat.exists_hasConsecutivePrimesModOne_pow`, `Nat.exists_hasConsecutivePrimesModOne_two_pow`: base-power ($b^n$) and dyadic ($2^n$) consecutive-prime blocks.

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Shiu 2000](https://doi.org/10.1112/s0024610799007863), *Strings of Congruent Primes*; [Maynard 2016](https://doi.org/10.1112/s0010437x16007296), *Dense clusters of primes in subsets*; [Maynard 2014](https://doi.org/10.4007/annals.2015.181.1.7), *Small gaps between primes*


### Maynard Simplex Step Weights and Product-Measure Concentration

`PaperLib.NumberTheory.CongruentPrimes.SimplexConcentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CongruentPrimes/SimplexConcentration.lean) · 15 public theorems · 8 definitions · 1,436 lines

This module constructs one-dimensional logarithmic step weights and symmetric Maynard simplex tuple weights over squarefree $W$-coprime integers, and establishes product-measure concentration bounds for the quadratic forms arising in multidimensional Selberg sieves under standard Lean axioms.

**Main declarations**

- `Nat.simplexStepWeight`: one-dimensional logarithmic step weight $f_{k,R}(u) \in [0, 1]$.
- `Nat.maynardSimplexTuple`: symmetric $k$-tuple weight $y_{k,W,R}(u)$ supported on squarefree $W$-coprime tuples with product $< R$.
- `Nat.exists_maynardSimplexTuple_concentration`: quantitative concentration and ratio lower bound for the diagonal Maynard sieve forms $D$ and $N_{\mathrm{diag}}$ when $d \ge 7$.

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Greaves, Harman & Huxley 1997](https://doi.org/10.1017/cbo9780511526091), *Sieve Methods, Exponential Sums, and their Applications in Number Theory*; [Maynard 2014](https://doi.org/10.4007/annals.2015.181.1.7), *Small gaps between primes*; [Maynard 2016](https://doi.org/10.1112/s0010437x16007296), *Dense clusters of primes in subsets*


### Squarefree Reciprocal Totient Sums, Shifted Totients, and Prime-Tail Bounds

`PaperLib.NumberTheory.CongruentPrimes.SquarefreeReciprocal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CongruentPrimes/SquarefreeReciprocal.lean) · 26 public theorems · 12 definitions · 1,416 lines

This module develops elementary and multiplicative estimates under standard Lean axioms for sums of reciprocals of Euler's totient function over squarefree integers coprime to a modulus $W$, shifted totient weights $\varphi_2(u) = \prod_{p \mid u} (p - 2)$, least-common-multiple diagonalization identities, and prime-tail Euler-product bounds:

1. **Squarefree coprime finsets and reciprocal totient sums** (`Nat.sqfreeCoprimeFinset`, `Nat.sqfreeTotientSum`): membership, monotonicity, positivity, and boundary properties for $S_W(x) = \sum_{1 \le u \le \lfloor x \rfloor_+,\, \mu^2(u)=1,\, \gcd(u,W)=1} \varphi(u)^{-1}$.
2. **Logarithmic asymptotic with $O_W(1)$ error** (`Nat.exists_abs_sqfreeTotientSum_sub_log_le`): via finite Dirichlet convolution in `ArithmeticFunction ℝ` and cube-free smooth parameterization (without infinite Euler products), $|S_W(x) - (\varphi(W)/W) \log x| \le K$ uniformly for all $x \ge 1$ when $W \ge 1$.
3. **Shifted totient $\varphi_2$ and LCM diagonalization identities** (`Nat.totientShiftTwo`, `Nat.sum_divisors_totientShiftTwo_eq_totient`, `Nat.inv_lcm_eq_sum_dvd_gcd`, `Nat.inv_totient_lcm_eq_sum_dvd_gcd`): divisor-sum inversion of $\varphi_2$ on odd squarefree integers and exact diagonalizations of $\mathrm{lcm}(d, e)^{-1}$ and $\varphi(\mathrm{lcm}(d, e))^{-1}$ over common divisors $u \mid \gcd(d, e)$.
4. **Comparison inequalities and prime-tail Euler-product bounds** (`Nat.inv_totient_le_totientShiftTwo_mul_sq_div_pow_four`, `Nat.sum_sqfreeCoprimeFinset_inv_totient_sq_le`, `Nat.sum_sqfreeCoprimeFinset_totientShiftTwo_le`, `Nat.sum_sqfreeCoprimeFinset_erase_one_inv_totient_sq_le`, `Nat.sum_sqfreeCoprimeFinset_erase_one_sq_div_totient_pow_four_le`, `Nat.sum_sqfreeCoprimeFinset_sq_div_totient_pow_four_le`): upper and lower moment comparisons between $\varphi(u)^{-1}$ and $\varphi_2(u) u^2 / \varphi(u)^4$, quantitative $O(B_0^{-1})$ tail bounds when all primes $p \le B_0$ divide $W$, and concrete witnesses.

**Main declarations**

- `Nat.sqfreeCoprimeFinset`, `Nat.sqfreeTotientSum`: squarefree $W$-coprime integers up to $N$ and their reciprocal totient sum up to $\lfloor x \rfloor_+$.
- `Nat.exists_abs_sqfreeTotientSum_sub_log_le`: uniform $O_W(1)$ asymptotic $|S_W(x) - (\varphi(W)/W) \log x| \le K$ for $W \ge 1$ and $x \ge 1$.
- `Nat.totientShiftTwo`, `Nat.sum_divisors_totientShiftTwo_eq_totient`, `Nat.inv_lcm_eq_sum_dvd_gcd`, `Nat.inv_totient_lcm_eq_sum_dvd_gcd`: shifted totient weight $\prod_{p \mid u} (p - 2)$ and LCM reciprocal diagonalizations.
- `Nat.inv_totient_le_totientShiftTwo_mul_sq_div_pow_four`, `Nat.sum_sqfreeCoprimeFinset_inv_totient_sq_le`, `Nat.sum_sqfreeCoprimeFinset_totientShiftTwo_le`, `Nat.sum_sqfreeCoprimeFinset_erase_one_inv_totient_sq_le`, `Nat.sum_sqfreeCoprimeFinset_erase_one_sq_div_totient_pow_four_le`, `Nat.sum_sqfreeCoprimeFinset_sq_div_totient_pow_four_le`, `Nat.sqfreeCoprimeFinset_two_five`, `Nat.totientShiftTwo_fifteen`: comparison bounds, prime-tail Euler-product estimates, and explicit evaluation witnesses.

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Maynard 2014](https://doi.org/10.4007/annals.2015.181.1.7), *Small gaps between primes*; [Goldston, Pintz & Yıldırım 2009](https://doi.org/10.4007/annals.2009.170.819), *Primes in tuples I*


### Shifted Chebyshev Prime-Log Intervals and Weighted Selberg Bombieri–Vinogradov Bounds

`PaperLib.NumberTheory.CongruentPrimes.WeightedThetaBombieri` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CongruentPrimes/WeightedThetaBombieri.lean) · 7 public theorems · 0 definitions · 825 lines

This module develops two analytic-sieve inputs for prime tuples in arithmetic progressions under standard Lean axioms:

1. **Shifted Chebyshev `[N, 4N)` prime-log interval lower bound** (`Nat.exists_theta_four_mul_sub_ge`): for every shift bound $B_0 \in \mathbb{N}$, there exists $N_0 \ge 2$ such that $\vartheta(4N + h - 1) - \vartheta(N + h - 1) \ge (\log 2)\, N$ uniformly for all $N \ge N_0$ and $0 \le h < B_0$.
2. **Trivial progression bound and squarefree divisor-power totient moments** (`Nat.totient_mul_maxThetaModError_le`, `Nat.sum_Icc_squarefree_pow_card_primeFactors_div_totient_le`): the elementary bound $\varphi(q)\, E_\vartheta(x; q) \le 4 x \log x$ for $1 \le q \le x$ ($x \ge 3$) and the inductive Landau moment bound $\sum_{1 \le M \le Q,\, \mu^2(M)=1} m^{\omega(M)} / \varphi(M) \le (4(1 + \log Q))^m$.
3. **Divisor-multiplicity Cauchy–Schwarz Bombieri–Vinogradov bound** (`Nat.exists_sum_selbergSupport_maxThetaModError_le`): grouping cross-coprime pairs $(v'_1, v'_2) \in \mathcal{D}_d(W, R)^2$ by the squarefree modulus $M = \prod_i \mathrm{lcm}(v'_{1,i}, v'_{2,i}) < R^2$ with fiber multiplicity $\le \tau(M)^{2d}$ and applying Cauchy–Schwarz against the composite-modulus Bombieri–Vinogradov theorem yields an arbitrary logarithmic saving $O_{d, W, A}(x / (\log x)^A)$ whenever $W R^2 \le \sqrt{x} / (\log x)^B$.
4. **Concrete evaluation and sharpness witnesses** (`Nat.theta_seven_sub_theta_two_pos`, `Nat.theta_four_mul_two_add_sub_eq_zero`, `Nat.selbergSupportFinset_one_two_two`).

**Main declarations**

- `Nat.exists_theta_four_mul_sub_ge`: uniform $(\log 2)\, N$ lower bound for shifted Chebyshev prime-log intervals $\vartheta(4N + h - 1) - \vartheta(N + h - 1)$.
- `Nat.totient_mul_maxThetaModError_le`: trivial pointwise progression bound $\varphi(q)\, E_\vartheta(x; q) \le 4 x \log x$ for $1 \le q \le x$ and $x \ge 3$.
- `Nat.sum_Icc_squarefree_pow_card_primeFactors_div_totient_le`: inductive squarefree moment bound $\sum_{1 \le M \le Q,\, \mu^2(M)=1} m^{\omega(M)} / \varphi(M) \le (4(1 + \log Q))^m$.
- `Nat.exists_sum_selbergSupport_maxThetaModError_le`: cross-coprime Selberg double-sum Bombieri–Vinogradov bound for `Chebyshev.maxThetaModError`.
- `Nat.theta_seven_sub_theta_two_pos`, `Nat.theta_four_mul_two_add_sub_eq_zero`, `Nat.selbergSupportFinset_one_two_two`: explicit evaluation and threshold-sharpness witnesses.

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Bombieri 1965](https://doi.org/10.1112/s0025579300005313), *On the large sieve*; [Maynard 2014](https://doi.org/10.4007/annals.2015.181.1.7), *Small gaps between primes*; [Maynard 2016](https://doi.org/10.1112/s0010437x16007296), *Dense clusters of primes in subsets*


