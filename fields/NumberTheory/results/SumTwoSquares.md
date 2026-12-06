# Sum Two Squares

Area `PaperLib.NumberTheory.SumTwoSquares` of DeepMind's PaperLib: 11 modules, 230 public theorems, 34 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 33 | Sums of Two Squares: Integer Criteria, Coprime Representations, and Prime-Power Decomposition |
| `Counting` | 11 | Counting Functions and Truncated Perron Bound for Sums of Two Squares |
| `EulerProduct` | 51 | Sums of Two Squares: Euler Product and Landau–Ramanujan Constant |
| `KeyholeContour` | 2 | Keyhole Contour Shifting for Algebraic-Logarithmic Singularities |
| `Landau` | 3 | Landau's Asymptotic Formula for Sums of Two Squares |
| `LandauSieve` | 10 | Landau Counting Bounds and Mod-4 Sieve Dimension for Sums of Two Squares |
| `NormalOrder` | 12 | Halberstam--Richert Moment Bounds and Normal Order on Sums of Two Squares |
| `RepresentationCount` | 84 | Sums of Two Squares: Representation Counts, Gauss Circle Bound, and Relative Density |
| `ShiftedPairSieve` | 11 | Shifted-Pair Sieve for Sums of Two Squares |
| `SqrtBranch` | 1 | Fixed-Ball Holomorphic Square-Root Bridge for $\zeta_1 \cdot L(\cdot, \chi_4)$ |
| `ZeroFreeBranch` | 12 | Zero-Free Regions, Strip Bounds, and Holomorphic Square Root for $\zeta_1 \cdot L(\cdot, \chi_4)$ |

### Sums of Two Squares: Integer Criteria, Coprime Representations, and Prime-Power Decomposition

`PaperLib.NumberTheory.SumTwoSquares.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SumTwoSquares/Basic.lean) · 33 public theorems · 3 definitions · 729 lines

This module extends Mathlib's `Mathlib.NumberTheory.SumTwoSquares` with:

- **Integer two-square criterion**: `Int.eq_sq_add_sq_iff` characterizing integers `n : ℤ` representable as `a ^ 2 + b ^ 2` (`a, b : ℤ`).
- **Coprime (primitive) two-square representations**: `Nat.exists_sq_add_sq_coprime_of_padicValNat_le_one`, `Nat.exists_sq_add_sq_coprime_iff`, `Int.exists_sq_add_sq_isCoprime_iff`, and `Int.exists_sq_add_sq_isCoprime_of_padicValNat_le_one`, proved via unique factorization in `GaussianInt`.
- **Canonical two-square prime-power decomposition**: `Nat.inertTwoSqPart`, `Nat.splitTwoSqPart`, and `Nat.halfInertTwoSqPart`, together with their definitional APIs, positivity, the factorization identity `Nat.inertTwoSqPart_mul_splitTwoSqPart`, prime-factor congruences for `Nat.splitTwoSqPart`, square / twice-square identities for `Nat.inertTwoSqPart`, and universal GCD divisibility (`Nat.halfInertTwoSqPart_dvd_gcd` and `Int.halfInertTwoSqPart_dvd_gcd`).

**Main declarations**

- `Int.eq_sq_add_sq_iff`
- `Nat.exists_sq_add_sq_coprime_of_padicValNat_le_one`, `Nat.exists_sq_add_sq_coprime_iff`, `Int.exists_sq_add_sq_isCoprime_iff`, `Int.exists_sq_add_sq_isCoprime_of_padicValNat_le_one`
- `Nat.inertTwoSqPart`, `Nat.splitTwoSqPart`, `Nat.halfInertTwoSqPart`
- `Nat.inertTwoSqPart_def`, `Nat.splitTwoSqPart_def`, `Nat.halfInertTwoSqPart_def`
- `Nat.inertTwoSqPart_pos`, `Nat.splitTwoSqPart_pos`, `Nat.halfInertTwoSqPart_pos`
- `Nat.inertTwoSqPart_mul_splitTwoSqPart`, `Nat.mod_four_eq_one_of_mem_primeFactors_splitTwoSqPart`, `Nat.inertTwoSqPart_eq_sq_of_even`, `Nat.inertTwoSqPart_eq_two_mul_sq_of_odd`, `Nat.halfInertTwoSqPart_dvd_gcd`, `Int.halfInertTwoSqPart_dvd_gcd`

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Hooley 1971](https://doi.org/10.1007/bf02392056), *On the intervals between numbers that are sums of two squares*; [Reznick 1992](https://doi.org/10.1090/memo/0463), *Sums of even powers of real linear forms*


### Counting Functions and Truncated Perron Bound for Sums of Two Squares

`PaperLib.NumberTheory.SumTwoSquares.Counting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SumTwoSquares/Counting.lean) · 11 public theorems · 2 definitions · 406 lines

Defines the counting functions `SumTwoSquares.sumTwoSquaresCount` and `SumTwoSquares.sumTwoSquaresCountNonneg` for integers representable as a sum of two squares, develops their basic API, and establishes an explicit truncated Perron formula error bound of order $O(x / (\log x)^{3/2})$.

**Main declarations**

- `SumTwoSquares.sumTwoSquaresCount`, `SumTwoSquares.sumTwoSquaresCountNonneg`: counting functions for positive and nonnegative sums of two squares up to $x$, with basic monotonicity and compatibility APIs.
- `SumTwoSquares.sum_sumTwoSquaresInd_Icc`: identity expressing the partial sum of `sumTwoSquaresInd` over `Finset.Icc 1 ⌊x⌋₊` as `(sumTwoSquaresCount x : ℂ)`.
- `SumTwoSquares.norm_sumTwoSquaresInd_perron_sub_count_le`: explicit truncated Perron integral approximation for `sumTwoSquaresCount x` at $\sigma_0 = 1 + 1 / \log x$, $T = (\log x)^6$.

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Hooley 1971](https://doi.org/10.1007/bf02392056), *On the intervals between numbers that are sums of two squares*; [Erdős 1935](https://doi.org/10.1093/qmath/os-6.1.205), *On the normal number of prime factors of p - 1 and some related problems concerning Euler's φ-function*


### Sums of Two Squares: Euler Product and Landau–Ramanujan Constant

`PaperLib.NumberTheory.SumTwoSquares.EulerProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SumTwoSquares/EulerProduct.lean) · 51 public theorems · 7 definitions · 973 lines

This module develops the Dirichlet series infrastructure for the indicator function of positive sums of two squares, the nonprincipal quadratic character modulo $4$, the Landau–Ramanujan constant, and the holomorphic Euler cofactor relating the squared $L$-series to $\zeta(s) L(s, \chi_4)$:

1. **Sums-of-two-squares indicator and multiplicativity**: defines `SumTwoSquares.sumTwoSquaresSet`, `SumTwoSquares.posSumTwoSquaresSet`, `SumTwoSquares.sumTwoSquaresInd`, and the bundled multiplicative arithmetic function `SumTwoSquares.sumTwoSquaresArith`, deriving the prime-power evaluation and absolute convergence of `LSeries SumTwoSquares.sumTwoSquaresInd s` on $\mathrm{Re}(s) > 1$ from Fermat's two-square characterization (`Nat.eq_sq_add_sq_iff`).
2. **Character modulo $4$ and $L(1, \chi_4) = \pi / 4$**: defines `SumTwoSquares.chi4`, establishes its oddness, nontriviality, primitivity, conductor $4$, and prime values, and computes `SumTwoSquares.chi4_LFunction_one_eq : chi4.LFunction 1 = π / 4` via the cotangent formula `DirichletCharacter.two_mul_LFunction_one_eq_sum_mul_cot`.
3. **Landau–Ramanujan constant**: defines `SumTwoSquares.landauRamanujanConst`, proves positivity and its infinite product expansion over primes $p \equiv 3 \pmod 4$.
4. **Euler cofactor and squared Euler product**: defines `SumTwoSquares.eulerCofactor`, proves its evaluation `2 * landauRamanujanConst` at $s = 1$, holomorphy on $\mathrm{Re}(s) > 1/2$, uniform boundedness on half-planes $\mathrm{Re}(s) \ge \sigma_0 > 1/2$, nonvanishing, real positivity, and the Euler product identity `(LSeries sumTwoSquaresInd s) ^ 2 = (eulerCofactor s) ^ 2 * riemannZeta s * chi4.LFunction s` for $\mathrm{Re}(s) > 1$.

**Main declarations**

- `SumTwoSquares.sumTwoSquaresSet`, `SumTwoSquares.posSumTwoSquaresSet`, `SumTwoSquares.sumTwoSquaresInd`, `SumTwoSquares.sumTwoSquaresArith`: indicator of positive sums of two squares and its multiplicative `ArithmeticFunction ℂ` witness.
- `SumTwoSquares.chi4`, `SumTwoSquares.chi4_LFunction_one_eq`: the primitive odd Dirichlet character modulo $4$ and its special value $L(1, \chi_4) = \pi / 4$.
- `SumTwoSquares.landauRamanujanConst`, `SumTwoSquares.landauRamanujanConst_pos`, `SumTwoSquares.landauRamanujanConst_eq_tprod`: the Landau–Ramanujan constant $K > 0$ and its Euler product representation.
- `SumTwoSquares.eulerCofactor`, `SumTwoSquares.differentiableOn_eulerCofactor`, `SumTwoSquares.LSeries_sumTwoSquaresInd_sq`: the holomorphic Euler cofactor on $\mathrm{Re}(s) > 1/2$ and the squared Euler product identity for $\mathrm{Re}(s) > 1$.

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*; [Hooley 1971](https://doi.org/10.1007/bf02392056), *On the intervals between numbers that are sums of two squares*; [Heath-Brown 1992](https://doi.org/10.1112/plms/s3-64.2.265), *Zero-Free Regions for Dirichlet L-Functions, and the Least Prime in an Arithmetic Progression*


### Keyhole Contour Shifting for Algebraic-Logarithmic Singularities

`PaperLib.NumberTheory.SumTwoSquares.KeyholeContour` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SumTwoSquares/KeyholeContour.lean) · 2 public theorems · 3 definitions · 1,397 lines

Shifts vertical contour integrals of the form $H(s) (s - 1)^{-z} x^s$ from $\mathrm{Re}(s) = \sigma_0 > 1$ to the left vertical line $\mathrm{Re}(s) = 1 - c$ plus a Hankel keyhole loop `Complex.hankelSingularityIntegral` around $s = 1$, and provides a truncation comparison bound at $z = 1 / 2$.

**Main declarations**

- `SumTwoSquares.keyhole_contour_shift`: exact Hankel keyhole contour shift matching `Complex.hankelSingularityIntegral c H z x`.
- `SumTwoSquares.norm_hankelSingularityIntegral_sub_le`: uniform truncation comparison bound for `Complex.hankelSingularityIntegral` at $z = 1 / 2$.

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Hooley 1971](https://doi.org/10.1007/bf02392056), *On the intervals between numbers that are sums of two squares*; [Heath-Brown 1992](https://doi.org/10.1112/plms/s3-64.2.265), *Zero-Free Regions for Dirichlet L-Functions, and the Least Prime in an Arithmetic Progression*


### Landau's Asymptotic Formula for Sums of Two Squares

`PaperLib.NumberTheory.SumTwoSquares.Landau` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SumTwoSquares/Landau.lean) · 3 public theorems · 0 definitions · 986 lines

Combines the truncated Perron approximation (`PaperLib.NumberTheory.SumTwoSquares.Counting`), the fixed-ball holomorphic square-root bridge (`PaperLib.NumberTheory.SumTwoSquares.SqrtBranch`), and the keyhole contour shift (`PaperLib.NumberTheory.SumTwoSquares.KeyholeContour`) to prove Landau's asymptotic formula (1908) for the number of sums of two squares up to $x$, together with uniform dyadic and full lower bounds of order $R / \sqrt{\log R}$, under standard Lean axioms.

**Main declarations**

- `SumTwoSquares.sumTwoSquaresCount_asymptotic`, `SumTwoSquares.sumTwoSquaresCountNonneg_asymptotic`: Landau's asymptotic formula with error $O(x / (\log x)^{3/2})$.
- `SumTwoSquares.exists_sumTwoSquaresCount_Icc_ge`: dyadic and full lower bounds of order $R / \sqrt{\log R}$.

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Hooley 1971](https://doi.org/10.1007/bf02392056), *On the intervals between numbers that are sums of two squares*; [Heath-Brown 1992](https://doi.org/10.1112/plms/s3-64.2.265), *Zero-Free Regions for Dirichlet L-Functions, and the Least Prime in an Arithmetic Progression*


### Landau Counting Bounds and Mod-4 Sieve Dimension for Sums of Two Squares

`PaperLib.NumberTheory.SumTwoSquares.LandauSieve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SumTwoSquares/LandauSieve.lean) · 10 public theorems · 0 definitions · 1,086 lines

Mertens estimates for primes in the residue classes $1, 3 \pmod 4$, uniform one-sided sieve dimension bounds, elementary two-sided Landau counting bounds $c x / \sqrt{\log x} \le B(x) \le C x / \sqrt{\log x}$ for `Nat.sumTwoSqCount`, and relative-density bridges into `Nat.sumTwoSqSet` in `namespace Nat`:

1. **Mertens estimates mod $4$ and sieve dimension**: reciprocal sums, Euler products $\prod_{p \equiv 3 \pmod 4} (1 - 1/p)$, $\prod_{7 \le p \equiv 3 \pmod 4} (1 - 2/p)$, $\prod_{p \equiv 1 \pmod 4} (1 + 1/p)$, and uniform `Nat.IsOneSidedSieveDimension` bounds for $\kappa = 1/2$ and $\kappa = 1$.
2. **Landau's two-sided counting bounds**: upper bound via the $\kappa = 1/2$ beta-sieve and $n = m u^2$ factorization; lower bound via Siegel--Walfisz for $p \equiv 1 \pmod 4$ and Rankin's trick on $\sum_{k \in S_2,\, k \le y} 1/k$; relative-density bridges.

**Main declarations**

- `Nat.exists_abs_sum_inv_primes_mod4_sub_half_log_log_le`, `Nat.exists_prod_primes_mod4_three_one_sub_inv_le`, `Nat.exists_prod_primes_mod4_three_one_sub_two_div_le`, `Nat.exists_prod_primes_mod4_one_one_add_inv_ge`, `Nat.exists_isOneSidedSieveDimension_inv_mod4_three`, `Nat.exists_isOneSidedSieveDimension_two_div_mod4_three`.
- `Nat.exists_sumTwoSqCount_le`, `Nat.exists_sumTwoSqCount_ge`, `Nat.hasZeroDensityIn_sumTwoSqSet_of_tendsto_div_landau`, `Nat.hasZeroDensityIn_sumTwoSqSet_of_dyadic`.

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Hooley 1971](https://doi.org/10.1007/bf02392056), *On the intervals between numbers that are sums of two squares*; [Erdős 1935](https://doi.org/10.1093/qmath/os-6.1.205), *On the normal number of prime factors of p - 1 and some related problems concerning Euler's φ-function*


### Halberstam--Richert Moment Bounds and Normal Order on Sums of Two Squares

`PaperLib.NumberTheory.SumTwoSquares.NormalOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SumTwoSquares/NormalOrder.lean) · 12 public theorems · 0 definitions · 1,443 lines

Elementary multiplicative moment bounds, Chernoff exponential tail estimates, and normal-order theorems for the prime-factor count `Nat.omegaOne`, the squareful multiplicity factor `Nat.r2Factor`, and the representation count `Nat.r2` restricted to sums of two integer squares `Nat.sumTwoSqSet`, all proved under standard Lean axioms in `namespace Nat`:

1. **Halberstam--Richert and Euler-product upper bounds**: for any nonnegative multiplicative function $g$ whose prime-power logarithmic weight satisfies a linear Chebyshev-type upper bound, $\sum_{1 \le n \le x} g(n) \le (1 + B)(x / \log x) \sum_{1 \le m \le x} g(m) / m$, together with the finite Euler-product upper bound for $\sum_{1 \le m \le N} g(m) / m$.
2. **Mean value of `Nat.r2Factor` and moments of `Nat.omegaOne` on $S_2$**: $\sum_{n \le x,\, n \in S_2} \mathrm{r}_2\text{-factor}(n) \le C x / \sqrt{\log x}$ and, for every $y > 0$, $\sum_{n \le x,\, n \in S_2} y^{\omega_1(n)} \le C_y x (\log x)^{(y - 2)/2}$.
3. **Chernoff exponential tail bounds**: sharp upper and lower large-deviation bounds for $\omega_1(n)$ on $S_2 \cap [1, x]$ with quantitative $(\log x)^{-\delta}$ and geometric decay factors.
4. **Normal order on $S_2$**: relative zero-density concentration for $\omega_1(n)$ around $\frac{1}{2}\log\log n$, upper control of `Nat.r2Factor` below $(\log n)^\varepsilon$, concentration for $\log r_2(n)$ around $\frac{\log 2}{2}\log\log n$, and full-density diagonalized convergence along subsets $S \subseteq S_2$.

**Main declarations**

- `Nat.sum_Icc_le_mul_div_log_mul_sum_div`, `Nat.sum_Icc_div_le_prod_primesLE`.
- `Nat.exists_sum_r2Factor_le`, `Nat.exists_sum_rpow_omegaOne_le`.
- `Nat.exists_card_omegaOne_ge_le_rpow`, `Nat.exists_card_omegaOne_ge_le`, `Nat.exists_card_omegaOne_le_le_rpow`.
- `Nat.hasZeroDensityIn_omegaOne_sub_half_log_log`, `Nat.hasZeroDensityIn_r2Factor_ge`, `Nat.hasZeroDensityIn_log_r2_sub_normal_order`, `Nat.exists_hasFullDensityIn_omegaOne_tendsto`, `Nat.exists_hasFullDensityIn_log_r2_tendsto`.

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Erdős 1935](https://doi.org/10.1093/qmath/os-6.1.205), *On the normal number of prime factors of p - 1 and some related problems concerning Euler's φ-function*; [Hooley 1971](https://doi.org/10.1007/bf02392056), *On the intervals between numbers that are sums of two squares*


### Sums of Two Squares: Representation Counts, Gauss Circle Bound, and Relative Density

`PaperLib.NumberTheory.SumTwoSquares.RepresentationCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SumTwoSquares/RepresentationCount.lean) · 84 public theorems · 14 definitions · 1,451 lines

Foundational arithmetic, analytic, and relative-density infrastructure for integers representable as sums of two squares in `namespace Nat`:

1. **Predicate, counting functions, and canonical enumeration**: `Nat.IsSumTwoSq`, `Nat.sumTwoSqSet`, `Nat.sumTwoSqCount`, `Nat.sumTwoSqCountZero`, and `Nat.sumTwoSqEnum`, with the prime-factorization criterion and gap bound `s_{j + 1} - s_j ≤ 2 ⌊√s_j⌋ + 1`.
2. **Representation count `r₂`, prime-$1$-mod-$4$ counter `ω₁`, and multiplicity factor**: `Nat.r2`, `Nat.r2Quarter`, `Nat.omegaOne`, and `Nat.r2Factor`, with Jacobi's product formula `r₂(n) = 4 ∏_{p ∣ n, p ≡ 1 (4)} (v_p(n) + 1)` and coprime multiplicativity of `r₂ / 4`.
3. **Elementary Gauss circle theorem and summation corollaries**: the $O(\sqrt{x})$ lattice-point error bound `|∑_{n ≤ x} r₂(n) - π x| ≤ π (√2 √x + 1/2)` via unit-square tiling in `ℂ` and `Complex.volume_closedBall`, yielding linear, logarithmic, and Dirichlet-tail bounds.
4. **Second moment of `r₂`**: `∑_{1 ≤ n ≤ x} r₂(n)^2 ≤ C x log x` for `x ≥ 2`, via the pointwise divisor-convolution inequality `a(n)^2 ≤ (a * a)(n)` for `a = r₂ / 4`.
5. **Relative density on `Set ℕ`**: `Nat.HasZeroDensityIn`, `Nat.HasFullDensityIn`, closure properties, non-vacuity witnesses, countable diagonalization, and a dyadic block criterion.

**Main declarations**

- `Nat.IsSumTwoSq`, `Nat.sumTwoSqSet`, `Nat.sumTwoSqCount`, `Nat.sumTwoSqCountZero`, `Nat.sumTwoSqEnum`, `Nat.isSumTwoSq_iff_factorization`, `Nat.infinite_sumTwoSqSet`, `Nat.sumTwoSqEnum_gap_le`.
- `Nat.r2`, `Nat.r2Quarter`, `Nat.omegaOne`, `Nat.r2Factor`, `Nat.r2_eq_card_int_sq_add_sq`, `Nat.r2_eq_ncard_int_sq_add_sq`, `Nat.r2_pos_iff`, `Nat.r2_eq_zero_iff`, `Nat.r2_eq_four_mul_prod_primeFactors`, `Nat.four_mul_r2Quarter`, `Nat.r2Quarter_mul_of_coprime`, `Nat.r2Quarter_prime_pow`, `Nat.r2Factor_eq_prod`, `Nat.one_le_r2Factor_of_isSumTwoSq`.
- `Nat.abs_sum_r2_sub_pi_mul_le`, `Nat.exists_abs_sum_r2_sub_pi_mul_le`, `Nat.exists_sum_r2_le`, `Nat.exists_sum_r2_div_le`, `Nat.summable_r2_div_rpow`, `Nat.exists_tsum_r2_div_rpow_tail_le`.
- `Nat.r2Quarter_sq_le_sum_divisors`, `Nat.exists_sum_r2_sq_le`.
- `Nat.HasZeroDensityIn`, `Nat.HasFullDensityIn`, `Nat.hasFullDensityIn_iff_tendsto_one`, `Nat.exists_hasZeroDensityIn_of_countable`, `Nat.exists_hasFullDensityIn_of_countable`, `Nat.hasZeroDensityIn_of_dyadic`.

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Reznick 1992](https://doi.org/10.1090/memo/0463), *Sums of even powers of real linear forms*; [Hooley 1971](https://doi.org/10.1007/bf02392056), *On the intervals between numbers that are sums of two squares*


### Shifted-Pair Sieve for Sums of Two Squares

`PaperLib.NumberTheory.SumTwoSquares.ShiftedPairSieve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SumTwoSquares/ShiftedPairSieve.lean) · 11 public theorems · 3 definitions · 977 lines

Counting function, Euler-type multiplicative factor, mean-value and Dirichlet tail estimates, and beta-sieve upper bound for shifted pairs $n, n + h \in S_2$ in `namespace Nat`:

- `Nat.sumTwoSqPairCount X h`: count of integers $1 \le n \le X$ with $n, n + h \in S_2$.
- `Nat.sumTwoSqPairFactor h`: Euler-type factor $\prod_{p \mid h} (1 + 3/p)$.
- Linear mean value $\sum_{1 \le h \le H} \prod_{p \mid h} (1 + 3/p) \le C H$, Dirichlet series summability for $s > 1$, and quantitative tail bound $\sum_{h \ge T} \mathfrak{S}_2(h) / h^s \le C T^{1 - s}$.
- Uniform beta-sieve upper bound $\#\{1 \le n \le X : n, n + h \in S_2\} \le C \prod_{p \mid h} (1 + 3/p) \cdot X / \log X$ for all $X \ge 4$ and $1 \le h \le X$.

**Main declarations**

- `Nat.sumTwoSqPairCount`, `Nat.sumTwoSqPairFactor`, `Nat.exists_sum_sumTwoSqPairFactor_le`, `Nat.summable_sumTwoSqPairFactor_div_rpow`, `Nat.exists_tsum_sumTwoSqPairFactor_div_rpow_le`, `Nat.exists_sumTwoSqPairCount_le`.

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Hooley 1971](https://doi.org/10.1007/bf02392056), *On the intervals between numbers that are sums of two squares*; [Erdős 1935](https://doi.org/10.1093/qmath/os-6.1.205), *On the normal number of prime factors of p - 1 and some related problems concerning Euler's φ-function*


### Fixed-Ball Holomorphic Square-Root Bridge for $\zeta_1 \cdot L(\cdot, \chi_4)$

`PaperLib.NumberTheory.SumTwoSquares.SqrtBranch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SumTwoSquares/SqrtBranch.lean) · 1 public theorems · 0 definitions · 263 lines

Constructs a fixed-radius holomorphic square root $h_0$ of $\zeta_1(s) L(s, \chi_4)$ around $s = 1$ with $h_0(1) = \sqrt{\pi} / 2$, proves uniqueness on overlaps with rectangle branches positive at $s = 2$, and establishes the factorization `LSeries sumTwoSquaresInd s =` `eulerCofactor s * h s * (s - 1) ^ (-(1 / 2 : ℂ))` for $\mathrm{Re}(s) > 1$.

**Main declarations**

- `SumTwoSquares.exists_fixed_ball_sqrt_zeta_chi4`: fixed-radius holomorphic square-root branch $h_0$ on `Metric.ball 1 (2 * ρ₀)` (analytic on `Metric.closedBall 1 ρ₀`) agreeing with any positive-at-`2` holomorphic branch $h$ on `openRect (1 - c) 3 (T + 1)` and factoring `LSeries sumTwoSquaresInd` on `openRect 1 3 (T + 1)`.

**Sources**: Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Heath-Brown 1992](https://doi.org/10.1112/plms/s3-64.2.265), *Zero-Free Regions for Dirichlet L-Functions, and the Least Prime in an Arithmetic Progression*; [Hooley 1971](https://doi.org/10.1007/bf02392056), *On the intervals between numbers that are sums of two squares*


### Zero-Free Regions, Strip Bounds, and Holomorphic Square Root for $\zeta_1 \cdot L(\cdot, \chi_4)$

`PaperLib.NumberTheory.SumTwoSquares.ZeroFreeBranch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SumTwoSquares/ZeroFreeBranch.lean) · 12 public theorems · 2 definitions · 516 lines

Provides open and slit complex rectangles, the combined Vinogradov--Korobov zero-free region and vertical strip growth bounds for $\zeta_1(s) = (s - 1)\zeta(s)$ and $L(s, \chi_4)$, a fixed-radius zero-free closed ball around $s = 1$, and a holomorphic square-root branch of $\zeta_1(s) L(s, \chi_4)$ on zero-free rectangles.

**Main declarations**

- `SumTwoSquares.openRect`, `SumTwoSquares.slitOpenRect`: open and branch-cut rectangles in $\mathbb{C}$, with openness, convexity, and star-convexity APIs.
- `SumTwoSquares.exists_zeta_chi4_zero_free_region`, `SumTwoSquares.exists_zeta_chi4_zero_free_closedBall`, `SumTwoSquares.exists_norm_zeta₁_chi4_le_strip`: combined zero-free region, fixed-radius zero-free ball around $1$, and vertical strip growth bounds for $\zeta_1$ and $L(\cdot, \chi_4)$.
- `SumTwoSquares.exists_holomorphic_sqrt_zeta_chi4`: holomorphic branch of $\sqrt{\zeta_1(s) L(s, \chi_4)}$ on `openRect (1 - c) 3 (T + 1)` positive at $s = 2$.

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*; [Heath-Brown 1992](https://doi.org/10.1112/plms/s3-64.2.265), *Zero-Free Regions for Dirichlet L-Functions, and the Least Prime in an Arithmetic Progression*; [Hooley 1971](https://doi.org/10.1007/bf02392056), *On the intervals between numbers that are sums of two squares*


