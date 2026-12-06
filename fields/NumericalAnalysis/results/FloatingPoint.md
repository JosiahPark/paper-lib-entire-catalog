# Floating Point

Area `PaperLib.NumericalAnalysis.FloatingPoint` of DeepMind's PaperLib: 36 modules, 1,855 public theorems, 254 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 53 | Floating-Point Rounding, Product Perturbations, Summation, and Inner Products |
| `Binade` | 88 | Binary Floating-Point Binades, ULP Spacing, and IEEE-754 Round-to-Nearest |
| `Binary64` | 85 | IEEE-754 Binary64 Bit-Vector Representation and Computable Rational Rounding |
| `BinaryDecimalConversion` | 68 | Fast Binary-Decimal Floating-Point Conversion and 128-Bit Power-of-Five Tables |
| `BlockedDot` | 33 | Higham Error Factors, Pairwise Summation, and Blocked Inner Products |
| `Cancellation` | 25 | Subtraction Cancellation Ratios and Submultiplicative Product Perturbations |
| `Cestac` | 39 | CESTAC Significant-Digit Analysis and Sample Standard Deviation Perturbations |
| `CompensatedSum` | 37 | Error-Free Transformations and Compensated Summation Algorithms |
| `ComplexError` | 31 | Complex Multiplication Error Analysis, Division, and Product Enclosures |
| `DirectedBracket` | 25 | CESTAC Directed-Bracket Midpoints and Stochastic-Rounding Distributions |
| `DirectedRounding` | 75 | IEEE-754 Directed Rounding, Neighbor Operators, and Relative-Error Bounds |
| `DirectedRoundingExt` | 51 | Binary Directed Floating-Point Rounding and ULP Brackets |
| `DivSqrtFma` | 21 | Fused Multiply-Add Scaling, Division/Square-Root Properties, and Exact Residuals |
| `DyadicRationals` | 59 | Dyadic Rationals and Approximate Rationals |
| `ErrorConstant` | 47 | Higham's Rounding-Error Constant and Signed Product Perturbations |
| `ErrorFree` | 97 | Sterbenz's Theorem, Directed Rounding, and Error-Free Multiplication |
| `ErrorFreeTransform` | 23 | Error-Free Transformations, Sterbenz's Lemma, and Exact FMA Residuals |
| `ExactInteger` | 66 | Exact Integer Arithmetic and Shared-Exponent Integerization in Binary Floating-Point |
| `ExactSub` | 48 | Exact Floating-Point Subtraction and Radix Grid Closure |
| `ExtendedFloat` | 130 | IEEE-754 Extended Floating-Point Arithmetic, Safe Ranges, and Rounding Regimes |
| `Faithful` | 14 | Dyadic Midpoint Exclusion and Faithful Rounding |
| `FixedPointSlicing` | 78 | Two's Complement Integer Arithmetic and Radix-$2^t$ Fixed-Point Slicing |
| `Fma` | 30 | IEEE-754 Fused Multiply-Add, Error-Free Multiplication, and Kahan's `ab - cd` Algorithm |
| `Gamma` | 40 | Higham Gamma Bounds and Square-Root Perturbation Estimates |
| `GammaFactor` | 22 | Higham $\gamma_m$ Error Factors, Floating-Point Matrix Sums, and Frobenius Condition Numbers |
| `HighamGamma` | 37 | Higham's $\widetilde{\gamma}_n$ Constants, Spectral Matrix-Multiplication Bounds, and FP8 Formats |
| `IEEEBitEncoding` | 28 | Bit-Level IEEE-754 Unsigned Integer Encoding, Field Extraction, and Exponent Arithmetic |
| `IEEEFormat` | 62 | IEEE-754 Binary Interchange Formats, Normal/Subnormal Ranges, and Concrete Constants |
| `LUDetError` | 37 | Determinant Perturbations and Pivoted LU Error Analysis |
| `LogQuantization` | 25 | Logarithmic Quantization and Relative Sector Error Bounds |
| `MatrixError` | 100 | Entrywise Matrix Norms, Complex Matrix Splitting, and Floating-Point Matrix Error Analysis |
| `MixedPrecision` | 37 | Mixed-Precision Floating-Point Perturbations, Rounded Square Root, and Nonnegative Dot Products |
| `RoundNearestSlicing` | 27 | Radix-$2^t$ Round-to-Nearest Fixed-Point Slicing |
| `StochasticRounding` | 43 | Ties-to-Odd Rounding and Continuous/Discrete Stochastic Rounding |
| `TriangularSolve` | 96 | Higham Error Constants, Floating-Point Matrix-Vector Residuals, and Triangular Substitution |
| `UniformQuantization` | 78 | Uniform Scalar, Affine, Complex, and Vector/Matrix Quantization |

### Floating-Point Rounding, Product Perturbations, Summation, and Inner Products

`PaperLib.NumericalAnalysis.FloatingPoint.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/Basic.lean) · 53 public theorems · 10 definitions · 818 lines

This module develops foundational forward rounding-error analysis in the standard IEEE-style model $\mathrm{fl}(x) = x(1 + \delta)$ with $|\delta| \le u$ (following Higham's *Accuracy and Stability of Numerical Algorithms*, Chapter 3). It provides:

1. **Standard floating-point rounding** (`IsFloatRound`, `flAdd`, `flSub`, `flMul`): relative-error predicates, elementary arithmetic operations, exact perturbation bounds, and non-vacuity witnesses.
2. **Binomial quadratic remainders and product perturbations** (`binomQuadRem`, `binomQuadCoeff`, `abs_prod_one_add_sub_one_le`, `exists_theta_prod_one_add`, `perturbedMulQuadRem`, `abs_mul_sub_perturbedMul_le`): exact separation of $(1 + u)^k - 1 = k u + O(u^2)$ with explicit monotone nonneg quadratic coefficients, Higham's product lemma, and second-order perturbed multiplication bounds.
3. **Left-to-right floating-point summation** (`flSum`, `abs_sum_sub_flSum_le_mul`, `abs_sum_sub_flSum_le`, `flSumPerturbedQuadRem`, `abs_sum_sub_flSum_perturbed_le`): recursive left-to-right accumulation of $n$ real numbers with both exact and perturbed summands.
4. **Floating-point inner products** (`flDot`, `abs_dot_sub_flDot_le_mul`, `abs_dot_sub_flDot_le`, `abs_dot_sub_flDot_le_norm`, `isBigO_dot_sub_flDot`): componentwise, Cauchy–Schwarz Euclidean-norm, and asymptotic $O(u^2)$ remainder bounds.

**Main declarations**

- `FloatingPoint.IsFloatRound`, `FloatingPoint.isFloatRound_def`, `FloatingPoint.isFloatRound_iff`, `FloatingPoint.flAdd`, `FloatingPoint.flSub`, `FloatingPoint.flMul`, `FloatingPoint.exists_isFloatRound`, `FloatingPoint.exists_not_isFloatRound`.
- `FloatingPoint.binomQuadRem`, `FloatingPoint.binomQuadCoeff`, `FloatingPoint.binomQuadRem_eq_binomQuadCoeff_mul_sq`, `FloatingPoint.isBigO_binomQuadRem_sq`, `FloatingPoint.isBigO_mul_sq_of_nonneg_of_le_one`.
- `FloatingPoint.abs_prod_one_add_sub_one_le`, `FloatingPoint.abs_prod_one_add_le`, `FloatingPoint.exists_theta_prod_one_add`, `FloatingPoint.perturbedMulQuadRem`, `FloatingPoint.abs_mul_sub_perturbedMul_le`.
- `FloatingPoint.flSum`, `FloatingPoint.abs_sum_sub_flSum_le_mul`, `FloatingPoint.abs_sum_sub_flSum_le`, `FloatingPoint.flSumPerturbedQuadRem`, `FloatingPoint.abs_sum_sub_flSum_perturbed_le`.
- `FloatingPoint.flDot`, `FloatingPoint.abs_dot_sub_flDot_le_mul`, `FloatingPoint.abs_dot_sub_flDot_le`, `FloatingPoint.abs_dot_sub_flDot_le_norm`, `FloatingPoint.isBigO_dot_sub_flDot`.

**Literature-linked results**

- *theorem, exact match* — Product perturbation bounds and forward rounding-error estimates for recursive floating-point summation and inner products. (9 declarations; Higham 2002; Higham 1993)

**Sources**: [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Overton 2001](https://doi.org/10.1137/1.9780898718072), *Numerical Computing with IEEE Floating Point Arithmetic*; [Wilkinson 2023](https://doi.org/10.1137/1.9781611977523), *Rounding Errors in Algebraic Processes*; [Higham 1993](https://doi.org/10.1137/0914050), *The Accuracy of Floating Point Summation*


### Binary Floating-Point Binades, ULP Spacing, and IEEE-754 Round-to-Nearest

`PaperLib.NumericalAnalysis.FloatingPoint.Binade` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/Binade.lean) · 88 public theorems · 10 definitions · 839 lines

Flags: 2 formalization caveats

This module develops radix-2 precision-$p$ floating-point arithmetic, binade ULP spacing, the IEEE-754 round-to-nearest ties-to-even (RN) model, absorption thresholds around $1$ and $2^k$, and IEEE-754 binary64 ($p = 53$) constants and numerical bounds, bridging directly to `FloatingPoint.IsFloatRound` from `PaperLib.NumericalAnalysis.FloatingPoint.Basic`.

**Main declarations**

- `FloatingPoint.unitRoundoff`, `FloatingPoint.machineEps`, `FloatingPoint.binadeExponent`, `FloatingPoint.binadeUlp`, `FloatingPoint.zpow_binadeExponent_le_abs`, `FloatingPoint.abs_lt_zpow_binadeExponent_add_one`, `FloatingPoint.half_binadeUlp_le_unitRoundoff_mul_abs`.
- `FloatingPoint.roundEven`, `FloatingPoint.roundEven_neg`, `FloatingPoint.roundEven_mono`, `FloatingPoint.abs_roundEven_sub_le_half`, `FloatingPoint.roundEven_nearest`.
- `FloatingPoint.IsBinaryFloat`, `FloatingPoint.rnBinade`, `FloatingPoint.isBinaryFloat_rnBinade`, `FloatingPoint.rnBinade_eq_self_of_isBinaryFloat`, `FloatingPoint.abs_rnBinade_sub_le_half_ulp`, `FloatingPoint.isFloatRound_rnBinade`, `FloatingPoint.rnBinade_mono`.
- `FloatingPoint.rnBinade_one_add_eq_one_of_le`, `FloatingPoint.one_add_machineEps_le_rnBinade_one_add_of_gt`, `FloatingPoint.one_lt_rnBinade_one_add_of_gt`, `FloatingPoint.isGreatest_rnBinade_one_add_eq_one`, `FloatingPoint.isLeast_rnBinade_one_add_eq_self`, `FloatingPoint.isLeast_isBinaryFloat_one_add`, `FloatingPoint.rnBinade_zpow_two_add_eq_self_of_le`, `FloatingPoint.zpow_two_lt_rnBinade_zpow_two_add_of_gt`, `FloatingPoint.rnBinade_add_eq_self_of_isBinaryFloat_of_lt_half_ulp`.
- `FloatingPoint.binary64Precision`, `FloatingPoint.binary64UnitRoundoff`, `FloatingPoint.binary64MachineEps`, `FloatingPoint.binary64UnitRoundoff_bounds`, `FloatingPoint.binary64UnitRoundoff_between_ten_pow`, `FloatingPoint.rnBinade_binary64_one_add_ten_pow_neg_sixteen`, `FloatingPoint.one_lt_rnBinade_binary64_one_add_ten_pow_neg_eight`, `FloatingPoint.exists_isBinaryFloat`, `FloatingPoint.exists_not_isBinaryFloat`.

**Literature-linked results**

- *theorem, exact match* — Half-ULP and relative-error bounds for ties-to-even binade rounding, monotonicity, and sharp absorption thresholds around 1 and powers of two. (9 declarations; Muller, Brunie, de Dinechin et al. 2018; Muller 2005; IEEE Computer Society 2019; Higham 2002)

**Sources**: [Muller, Brunie, de Dinechin et al. 2018](https://doi.org/10.1007/978-3-319-76526-6), *Handbook of Floating-Point Arithmetic*; [Overton 2001](https://doi.org/10.1137/1.9780898718072), *Numerical Computing with IEEE Floating Point Arithmetic*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Muller 2005](https://openalex.org/W174799390), *On the definition of ulp(x)*; [IEEE Computer Society 2008](https://doi.org/10.1109/ieeestd.2008.4610935), *IEEE Standard for Floating-Point Arithmetic*; [IEEE Computer Society 2019](https://doi.org/10.1109/ieeestd.2019.8766229), *IEEE Standard for Floating-Point Arithmetic*


### IEEE-754 Binary64 Bit-Vector Representation and Computable Rational Rounding

`PaperLib.NumericalAnalysis.FloatingPoint.Binary64` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/Binary64.lean) · 85 public theorems · 24 definitions · 1,014 lines

This module develops the exact 64-bit IEEE-754 `Binary64` floating-point bit-vector carrier bridged to `FloatingPoint.binary64Format` (`IEEEFormat`) and `FloatingPoint.ieee754Value` (`IEEEBitEncoding`), proves its structural equivalence with `FloatingPoint.IsFiniteBinaryFloat` and `FloatingPoint.IsBinaryFloat 53`, establishes the unsigned integer bit-level shift-and-subtract and parity exponent-halving decompositions underlying fast reciprocal square root initial guesses, and constructs computable exact rational rounding `roundEvenRat`, `binadeExponentRat`, `rnBinadeRat`, `rnFmaRat`, and `rnDivRat` bridged to their real counterparts.

**Main declarations**

- `FloatingPoint.Binary64`, `FloatingPoint.Binary64.ofBits`, `FloatingPoint.Binary64.toInt64`, `FloatingPoint.Binary64.ofInt64`, `FloatingPoint.Binary64.sign`, `FloatingPoint.Binary64.biasedExp`, `FloatingPoint.Binary64.mantissa`, `FloatingPoint.Binary64.isNormal`, `FloatingPoint.Binary64.isPosNormal`, `FloatingPoint.Binary64.toReal`, `FloatingPoint.Binary64.neg`.
- `FloatingPoint.Binary64.sign_toNat_eq_ieee754SignBit`, `FloatingPoint.Binary64.biasedExp_eq_ieee754ExpField`, `FloatingPoint.Binary64.mantissa_eq_ieee754FracField`, `FloatingPoint.Binary64.toReal_eq_ieee754Value`, `FloatingPoint.Binary64.isFiniteBinaryFloat_toReal`, `FloatingPoint.Binary64.isBinaryFloat_toReal`, `FloatingPoint.Binary64.toNat_eq`, `FloatingPoint.Binary64.isBinaryFloat_toReal_of_isNormal`, `FloatingPoint.Binary64.binadeExponent_toReal_of_isNormal`, `FloatingPoint.Binary64.toReal_bounds_of_isPosNormal`, `FloatingPoint.Binary64.ofPosNormal`, `FloatingPoint.Binary64.rn`, `FloatingPoint.Binary64.rnFma`, `FloatingPoint.Binary64.rnMul`, `FloatingPoint.Binary64.rnDiv`, `FloatingPoint.Binary64.rnAdd`, `FloatingPoint.Binary64.rnSub`, `FloatingPoint.Binary64.toReal_rn_eq_rnBinade`, `FloatingPoint.Binary64.sign_shiftRight_one_of_isPosNormal`, `FloatingPoint.Binary64.biasedExp_shiftRight_one_of_isPosNormal`, `FloatingPoint.Binary64.mantissa_shiftRight_one_of_isPosNormal`, `FloatingPoint.Binary64.toReal_shiftRight_one_of_isPosNormal`, `FloatingPoint.Binary64.toReal_sub_shiftRight_one`, `FloatingPoint.Binary64.exists_isPosNormal_toReal`.
- `FloatingPoint.roundEvenRat`, `FloatingPoint.roundEvenRat_eq_roundEven`, `FloatingPoint.binadeExponentRat`, `FloatingPoint.binadeExponentRat_eq`, `FloatingPoint.binadeUlpRat`, `FloatingPoint.rnBinadeRat`, `FloatingPoint.rnBinadeRat_cast_eq`, `FloatingPoint.rnFmaRat`, `FloatingPoint.rnFmaRat_cast_eq`, `FloatingPoint.rnDivRat`, `FloatingPoint.rnDivRat_cast_eq`, `FloatingPoint.rnBinadeRat_binary64_one_add_two_zpow_neg_53`.

**Literature-linked results**

- *theorem, exact match* — Exact correspondence between Binary64 bit-level operations, shift-right exponent halving, and real-analytic IEEE-754 binade rounding. (9 declarations; IEEE Computer Society 2019; Muller, Brunie, de Dinechin et al. 2018; Ercegovac, Lang, Muller & Tisserand 2000)

**Sources**: [Muller, Brunie, de Dinechin et al. 2018](https://doi.org/10.1007/978-3-319-76526-6), *Handbook of Floating-Point Arithmetic*; [Overton 2001](https://doi.org/10.1137/1.9780898718072), *Numerical Computing with IEEE Floating Point Arithmetic*; [Brent & Zimmermann 2010](https://doi.org/10.1017/cbo9780511921698), *Modern Computer Arithmetic*; [IEEE Computer Society 2008](https://doi.org/10.1109/ieeestd.2008.4610935), *IEEE Standard for Floating-Point Arithmetic*; [IEEE Computer Society 2019](https://doi.org/10.1109/ieeestd.2019.8766229), *IEEE Standard for Floating-Point Arithmetic*; [Ercegovac, Lang, Muller & Tisserand 2000](https://doi.org/10.1109/12.863031), *Reciprocation, square root, inverse square root, and some elementary functions using small multipliers*


### Fast Binary-Decimal Floating-Point Conversion and 128-Bit Power-of-Five Tables

`PaperLib.NumericalAnalysis.FloatingPoint.BinaryDecimalConversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/BinaryDecimalConversion.lean) · 68 public theorems · 16 definitions · 888 lines

This module formalizes the core arithmetic primitives, bit-width bounds, fallback predicates, bitwise reduction identities, and 128-bit power-of-five and reciprocal lookup tables used in Lemire's fast binary-decimal floating-point conversion algorithm, connecting directly to the IEEE-754 binary interchange formats `FloatingPoint.binary32Format` and `FloatingPoint.binary64Format` from `PaperLib.NumericalAnalysis.FloatingPoint.IEEEFormat`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.FloatingPoint.leadingZeros64`, `PaperLib.FloatingPoint.normalizeSignificand64`, `PaperLib.FloatingPoint.truncatedProduct128`: 64-bit unsigned leading-zero count, normalized 64-bit significand $v = 2^l w \in [2^{63}, 2^{64})$, and 128-bit truncated product $(t \cdot v) / 2^{64}$.
- `PaperLib.FloatingPoint.binarySignificand64`, `PaperLib.FloatingPoint.binarySignificand32`: 55-bit (`binary64Format.precision + 2`) and 26-bit (`binary32Format.precision + 2`) extended significand extractors.
- `PaperLib.FloatingPoint.needsFallback64`, `PaperLib.FloatingPoint.needsFallback32`, `PaperLib.FloatingPoint.computeSignificandWithFallback64`, `PaperLib.FloatingPoint.computeSignificandNoFallback64`, `PaperLib.FloatingPoint.computeSignificandWithFallback32`, `PaperLib.FloatingPoint.computeSignificandNoFallback32`: computable 64-bit and 32-bit fallback predicates and significand evaluators with and without fallback.
- `PaperLib.FloatingPoint.powerFiveTop128`, `PaperLib.FloatingPoint.lemireTableNat`, `PaperLib.FloatingPoint.lemireTable`, `PaperLib.FloatingPoint.truncatedPowerFiveTableNat`, `PaperLib.FloatingPoint.truncatedPowerFiveTable`: 128-bit truncated power-of-five and rounded reciprocal lookup tables over `ℕ` and `ℤ`.

**Main results**

- `PaperLib.FloatingPoint.mul_ten_zpow_neg_343_lt`, `PaperLib.FloatingPoint.mul_ten_zpow_neg_343_lt_smallestSubnormal_binary64`, `PaperLib.FloatingPoint.mul_ten_zpow_eq_mul_five_zpow_mul_two_zpow`: decimal subnormal underflow bound $w \cdot 10^{-343} < 2^{-1074} = x_{\mathrm{sub},\min}$ for `binary64Format` whenever $w < 2^{64}$, and the exact scaling identity $m \cdot 10^q = (m \cdot 5^q) \cdot 2^q$.
- `PaperLib.FloatingPoint.two_pow_63_le_normalizeSignificand64`, `PaperLib.FloatingPoint.normalizeSignificand64_lt_two_pow_64`, `PaperLib.FloatingPoint.two_pow_126_le_truncatedProduct128`, `PaperLib.FloatingPoint.truncatedProduct128_lt_two_pow_128`: range enclosures for 64-bit normalization and 128-bit truncated products.
- `PaperLib.FloatingPoint.isBinaryFloat_binarySignificand64_mul_zpow`, `PaperLib.FloatingPoint.isBinaryFloat_binarySignificand32_mul_zpow`: membership of scaled extracted significands in the extended `IsBinaryFloat` grids.
- `PaperLib.FloatingPoint.truncatedProduct128_emod_two_pow_73_eq_iff`, `PaperLib.FloatingPoint.not_needsFallback64_of_emod_lt`, `PaperLib.FloatingPoint.not_needsFallback32_of_emod_lt`: reduction of 32-bit and 64-bit fallback checks to $(T(q) \cdot v) \bmod 2^{137} \ge 2^{137} - 2^{64}$.
- `PaperLib.FloatingPoint.two_pow_127_le_powerFiveTop128`, `PaperLib.FloatingPoint.powerFiveTop128_lt_two_pow_128`, `PaperLib.FloatingPoint.two_pow_127_le_truncatedPowerFiveTable`, `PaperLib.FloatingPoint.truncatedPowerFiveTable_lt_two_pow_128`, `PaperLib.FloatingPoint.two_pow_127_le_lemireTable`: unconditional $[2^{127}, 2^{128})$ and positivity bounds for the 128-bit lookup tables.

**Literature-linked results**

- *theorem, exact match* — Decimal subnormal underflow thresholds, bit-width bounds on 128-bit power-of-five tables, and soundness of fast-path binary-decimal significand extraction. (8 declarations; Clinger 2004; Steele & White 2004; Muller, Brunie, de Dinechin et al. 2018)

**Sources**: [Muller, Brunie, de Dinechin et al. 2018](https://doi.org/10.1007/978-3-319-76526-6), *Handbook of Floating-Point Arithmetic*; [Brent & Zimmermann 2010](https://doi.org/10.1017/cbo9780511921698), *Modern Computer Arithmetic*; [Clinger 2004](https://doi.org/10.1145/989393.989430), *How to read floating point numbers accurately*; [Steele & White 2004](https://doi.org/10.1145/989393.989431), *How to print floating-point numbers accurately*; [IEEE Computer Society 2019](https://doi.org/10.1109/ieeestd.2019.8766229), *IEEE Standard for Floating-Point Arithmetic*


### Higham Error Factors, Pairwise Summation, and Blocked Inner Products

`PaperLib.NumericalAnalysis.FloatingPoint.BlockedDot` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/BlockedDot.lean) · 33 public theorems · 12 definitions · 679 lines

Flags: 1 formalization caveat

This module extends `PaperLib.NumericalAnalysis.FloatingPoint` with:

1. **Higham's error accumulation factor (`FloatingPoint.gamma`)**: $\gamma_n(u) = \frac{n u}{1 - n u}$, monotonicity, additivity, Higham's binomial bound $(1 + u)^n - 1 \le \gamma_n(u)$ for $0 \le u$ and $n u < 1$, sequential inner-product $\gamma_n(u)$ bounds, and a domain-sharpness witness.
2. **Divide-and-conquer binary-tree summation and inner products (`FloatingPoint.treeSum`, `FloatingPoint.treeDot`)**: exact zero-perturbation evaluation, logarithmic-depth error bound with $\lceil \log_2 n \rceil$ additions, and the $\gamma_{\lceil \log_2 n \rceil + 1}(u)$ (and $\gamma_{k + 1}(u)$ for $n = 2^k$) pairwise inner-product rounding bound.
3. **Block-partitioned floating-point inner products (`FloatingPoint.blockedDot`)**: $M$-block inner products of block size $B$ with $\gamma_{B + M - 1}(u)$ error bound and strict improvement over sequential length-$M B$ inner products.
4. **IEEE-754 binary16 and binary32 parameters**: precision, unit roundoff, machine epsilon, and decimal enclosures for half-precision (`binary16`) and single-precision (`binary32`) floating-point formats.

**Main declarations**

- `FloatingPoint.gamma`, `FloatingPoint.gamma_def`, `FloatingPoint.gamma_zero`, `FloatingPoint.gamma_one`, `FloatingPoint.gamma_zero_right`, `FloatingPoint.gamma_nonneg`, `FloatingPoint.le_gamma_self`, `FloatingPoint.gamma_mono_left`, `FloatingPoint.gamma_mono_right`, `FloatingPoint.one_add_mul_gamma_add_le`, `FloatingPoint.one_add_pow_sub_one_le_gamma`, `FloatingPoint.gamma_add_gamma_mul_le`, `FloatingPoint.abs_dot_sub_flDot_le_gamma`, `FloatingPoint.abs_dot_sub_flDot_le_gamma_norm`, `FloatingPoint.exists_not_one_add_pow_sub_one_le_gamma_of_gt`.
- `FloatingPoint.treeSum`, `FloatingPoint.treeSum_zero`, `FloatingPoint.treeSum_one`, `FloatingPoint.treeSum_zero_pert`, `FloatingPoint.abs_sum_sub_treeSum_le_mul`, `FloatingPoint.treeDot`, `FloatingPoint.treeDot_def`, `FloatingPoint.treeDot_zero`, `FloatingPoint.treeDot_zero_pert`, `FloatingPoint.abs_dot_sub_treeDot_le_gamma`, `FloatingPoint.abs_dot_sub_treeDot_pow_two_le_gamma`.
- `FloatingPoint.blockedDot`, `FloatingPoint.blockedDot_def`, `FloatingPoint.blockedDot_zero_pert`, `FloatingPoint.abs_dot_sub_blockedDot_le_gamma`, `FloatingPoint.gamma_blocked_le`.
- `FloatingPoint.binary16Precision`, `FloatingPoint.binary16UnitRoundoff`, `FloatingPoint.binary16MachineEps`, `FloatingPoint.binary32Precision`, `FloatingPoint.binary32UnitRoundoff`, `FloatingPoint.binary32MachineEps`, `FloatingPoint.abs_binary16MachineEps_sub_le`, `FloatingPoint.abs_binary32MachineEps_sub_le`.

**Literature-linked results**

- *theorem, exact match* — Higham's Lemma 3.1 bound (1 + u)^n - 1 ≤ γ_n(u) and improved logarithmic/blocked forward error bounds for pairwise tree summation and blocked inner products. (7 declarations; Higham 2002; Higham 1993; Blanchard, Higham, Lopez et al. 2020)

**Sources**: [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Higham 1993](https://doi.org/10.1137/0914050), *The Accuracy of Floating Point Summation*; [Blanchard, Higham, Lopez et al. 2020](https://doi.org/10.1137/19m1289546), *Mixed Precision Block Fused Multiply-Add: Error Analysis and Application to GPU Tensor Cores*


### Subtraction Cancellation Ratios and Submultiplicative Product Perturbations

`PaperLib.NumericalAnalysis.FloatingPoint.Cancellation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/Cancellation.lean) · 25 public theorems · 1 definitions · 410 lines

Flags: 1 formalization caveat

This module develops foundational conditioning and forward-perturbation bounds for subtraction cancellation and noncommutative/matrix multiplication under standard Lean axioms:

1. **Subtraction cancellation ratio (`cancellationRatio`)**: for `a, b : ℝ`, the normalized ratio `ρ_⊖(a, b) = |a - b| / (|a| + |b|) ∈ [0, 1]` whose reciprocal governs relative error amplification in `(a + Δa) - (b + Δb)` (`rel_sub_perturbation_le_div_cancellationRatio`), together with symmetry, nonzero scaling invariance, positivity and vanishing characterizations, extremal characterization `cancellationRatio_eq_one_iff` (`a * b ≤ 0` on nonzero pairs), strict-cancellation characterization `cancellationRatio_lt_one_iff`, and large-offset subtraction estimates (`cancellationRatio_add_left_of_nonneg`, `cancellationRatio_add_left_le`).
2. **Submultiplicative product perturbations**: absolute and relative forward perturbation bounds `submultiplicative_mul_perturbation_le` and `rel_mul_perturbation_le` in any `NormedRing`, paired with rectangular conformable matrix analogues in `namespace Matrix` under both the spectral `ℓ₂` operator norm (`Matrix.Norms.L2Operator`) and the Frobenius norm (`Matrix.Norms.Frobenius`).
3. **Non-vacuity witnesses**: an explicit large-offset subtraction witness `cancellationRatio_large_offset_witness` and a rectangular `2 × 3` by `3 × 2` Frobenius-norm product perturbation witness `Matrix.frobenius_rel_mul_perturbation_witness`.

**Main declarations**

- `NumericalAnalysis.cancellationRatio`, `NumericalAnalysis.cancellationRatio_def`, `NumericalAnalysis.cancellationRatio_nonneg`, `NumericalAnalysis.cancellationRatio_le_one`, `NumericalAnalysis.cancellationRatio_symm`, `NumericalAnalysis.cancellationRatio_self`, `NumericalAnalysis.cancellationRatio_neg_neg`, `NumericalAnalysis.cancellationRatio_zero_left`, `NumericalAnalysis.cancellationRatio_zero_right`, `NumericalAnalysis.cancellationRatio_pos_iff`, `NumericalAnalysis.cancellationRatio_eq_zero_iff`, `NumericalAnalysis.cancellationRatio_neg_self`, `NumericalAnalysis.cancellationRatio_eq_one_iff`, `NumericalAnalysis.cancellationRatio_lt_one_iff`, `NumericalAnalysis.cancellationRatio_const_mul`, `NumericalAnalysis.cancellationRatio_add_left_of_nonneg`, `NumericalAnalysis.cancellationRatio_add_left_le`, `NumericalAnalysis.rel_sub_perturbation_le_div_cancellationRatio`.
- `NumericalAnalysis.submultiplicative_mul_perturbation_le`, `NumericalAnalysis.rel_mul_perturbation_le`.
- `Matrix.l2_opNorm_mul_perturbation_le`, `Matrix.l2_opNorm_rel_mul_perturbation_le`, `Matrix.frobenius_mul_perturbation_le`, `Matrix.frobenius_rel_mul_perturbation_le`.
- `NumericalAnalysis.cancellationRatio_large_offset_witness`, `Matrix.frobenius_rel_mul_perturbation_witness`.

**Literature-linked results**

- *theorem, exact match* — Conditioning bound for catastrophic subtraction cancellation and relative forward-perturbation bounds for scalar and matrix products. (7 declarations; Higham 2002; Trefethen & Bau 1997; Golub & Van Loan 2013)

**Sources**: [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Wilkinson 2023](https://doi.org/10.1137/1.9781611977523), *Rounding Errors in Algebraic Processes*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*


### CESTAC Significant-Digit Analysis and Sample Standard Deviation Perturbations

`PaperLib.NumericalAnalysis.FloatingPoint.Cestac` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/Cestac.lean) · 39 public theorems · 2 definitions · 691 lines

Flags: 2 formalization caveats

This module develops foundational stochastic-arithmetic and perturbation estimates for CESTAC (Contrôle et Estimation Stochastique des Arrondis de Calculs) significant-digit monitoring over arbitrary finite sample index sets `S : Finset ι` under standard Lean axioms, building on `ProbabilityTheory.finsetSampleMean`, `ProbabilityTheory.besselSampleVariance`, and `ProbabilityTheory.studentTStatistic` from `PaperLib.Probability.Moments.StudentStatistic`:

1. **Sample standard deviation (`sampleStdDev`)**: unfolding formula, `@[simp, grind =]` normal forms at `∅`, singletons, constants, zero, and negation, congruence, nonnegativity, affine translation and scalar homogeneity, positivity and vanishing characterizations for `2 ≤ S.card`, root-mean-square bounds (`sampleStdDev_le_rms`, `sampleStdDev_le_rms_of_abs_le`, `sampleStdDev_le_rms_all`, `sampleStdDev_le_rms_of_abs_le_all`), Minkowski triangle inequality `sampleStdDev_add_le`, and Lipschitz perturbation inequality `abs_sampleStdDev_sub_le`.
2. **CESTAC significant digits (`cestacDigits`)**: unfolding formula, `@[simp, grind =]` degenerate normal forms, congruence, sign and nonzero scale invariance (`cestacDigits_neg`, `cestacDigits_const_mul`, `cestacDigits_smul`), exact connection to `ProbabilityTheory.studentTStatistic`, exact logarithmic perturbation bound `abs_cestacDigits_sub_le`, and majorized perturbation bound `abs_cestacDigits_sub_le_of_le`.
3. **Non-vacuity and hypothesis-sharpness witnesses**: an active perturbation witness on `Fin 3 → ℝ` (`cestacDigits_perturbation_witness_fin_three`) where `cestacDigits` changes strictly inside the logarithmic bound, paired with sharpness witnesses refuting the bound when the unperturbed spread vanishes (`not_abs_cestacDigits_sub_le_of_sampleStdDev_eq_zero`) or when the unperturbed sample mean vanishes (`not_abs_cestacDigits_sub_le_of_finsetSampleMean_eq_zero`).

**Main declarations**

- `NumericalAnalysis.abs_finsetSampleMean_le_of_abs_le`, `NumericalAnalysis.sampleStdDev`, `NumericalAnalysis.sampleStdDev_def`, `NumericalAnalysis.sampleStdDev_nonneg`, `NumericalAnalysis.sampleStdDev_eq_zero_of_card_le_one`, `NumericalAnalysis.sampleStdDev_add_const`, `NumericalAnalysis.sampleStdDev_const_mul`, `NumericalAnalysis.sampleStdDev_smul`, `NumericalAnalysis.sq_sampleStdDev`, `NumericalAnalysis.sampleStdDev_eq_zero_iff`, `NumericalAnalysis.sampleStdDev_pos_iff`.
- `NumericalAnalysis.sampleStdDev_le_rms`, `NumericalAnalysis.sampleStdDev_le_rms_of_abs_le`, `NumericalAnalysis.sampleStdDev_le_rms_all`, `NumericalAnalysis.sampleStdDev_le_rms_of_abs_le_all`, `NumericalAnalysis.sampleStdDev_add_le`, `NumericalAnalysis.abs_sampleStdDev_sub_le`.
- `NumericalAnalysis.cestacDigits`, `NumericalAnalysis.cestacDigits_def`, `NumericalAnalysis.cestacDigits_neg`, `NumericalAnalysis.cestacDigits_congr`, `NumericalAnalysis.cestacDigits_eq_zero_of_card_le_one`, `NumericalAnalysis.cestacDigits_const_mul`, `NumericalAnalysis.cestacDigits_smul`, `NumericalAnalysis.cestacDigits_eq_logb_abs_studentTStatistic`, `NumericalAnalysis.abs_cestacDigits_sub_le`, `NumericalAnalysis.abs_cestacDigits_sub_le_of_le`.
- `NumericalAnalysis.cestacDigits_perturbation_witness_fin_three`, `NumericalAnalysis.not_abs_cestacDigits_sub_le_of_sampleStdDev_eq_zero`, `NumericalAnalysis.not_abs_cestacDigits_sub_le_of_finsetSampleMean_eq_zero`.

**Literature-linked results**

- *theorem, exact match* — Triangle/Lipschitz perturbation bounds for empirical sample standard deviation and Student-t representation and perturbation stability of CESTAC significant digits. (6 declarations; Vignes 1993; Vignes 2004)

**Sources**: [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Muller, Brunie, de Dinechin et al. 2018](https://doi.org/10.1007/978-3-319-76526-6), *Handbook of Floating-Point Arithmetic*; [Vignes 1993](https://doi.org/10.1016/0378-4754(93)90003-d), *A stochastic arithmetic for reliable scientific computation*; [Vignes 2004](https://doi.org/10.1023/b:numa.0000049483.75679.ce), *Discrete Stochastic Arithmetic for Validating Results of Numerical Software*


### Error-Free Transformations and Compensated Summation Algorithms

`PaperLib.NumericalAnalysis.FloatingPoint.CompensatedSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/CompensatedSum.lean) · 37 public theorems · 5 definitions · 1,470 lines

This module develops error-free floating-point transformations (`fast2Sum` and `twoSum`) on the radix-2 precision-`p` grid `FloatingPoint.IsBinaryFloat`, together with standard relative-error analysis of `fast2SumRound` and recursive Kahan compensated summation (`kahanSum`) following Dekker (1971), Knuth (1969), and Goldberg (1991, Theorem 8):

1. **Error-free transformations (`fast2Sum`, `twoSum`)**: definitions, evaluation and zero-operand APIs, scaling and negation equivariance.
2. **Dekker/Sterbenz exactness of `fast2Sum`**: `fast2Sum_exact_of_binadeExponent_le` (for `1 ≤ p` and `a = 0 ∨ b = 0 ∨ binadeExponent b ≤ binadeExponent a`), corollary `fast2Sum_exact` under `|b| ≤ |a|`, and sharpness witnesses (`exists_fast2Sum_not_exact`, `exists_fast2Sum_exact_of_abs_lt`) showing that `binadeExponent b ≤ binadeExponent a` is strictly sharper than `|b| ≤ |a|` and fails if reversed.
3. **Knuth's `TwoSum` exactness (`twoSum_exact`)**: unconditional exactness `(s, t) = twoSum p a b` satisfying `s + t = a + b` and `IsBinaryFloat p t` for all `1 ≤ p` and all binary floats `a, b`, plus commutativity `twoSum_comm`.
4. **Goldberg Theorem 8 and Kahan summation (`fast2SumRound`, `kahanSum`)**: exact algebraic cancellation identity eliminating the `O(u) * |a|` term in `fast2SumRound`, and forward error bound `(2 * u + 96 * n * u ^ 2) * ∑ |x_i|` for `kahanSum` under `(n : ℝ) * u ≤ 1 / 2`.

**Main declarations**

- `FloatingPoint.fast2Sum`, `FloatingPoint.fast2Sum_exact_of_binadeExponent_le`, `FloatingPoint.fast2Sum_exact`, `FloatingPoint.exists_fast2Sum_not_exact`, `FloatingPoint.exists_fast2Sum_exact_of_abs_lt`.
- `FloatingPoint.twoSum`, `FloatingPoint.twoSum_exact`, `FloatingPoint.twoSum_comm`.
- `FloatingPoint.fast2SumRound`, `FloatingPoint.fast2SumRound_sub_eq`, `FloatingPoint.abs_fast2SumRound_sub_le`.
- `FloatingPoint.kahanSumStep`, `FloatingPoint.kahanSum`, `FloatingPoint.abs_kahanSum_fst_add_snd_sub_sum_le`, `FloatingPoint.abs_kahanSum_snd_le`, `FloatingPoint.abs_kahanSum_fst_sub_sum_le`.

**Literature-linked results**

- *theorem, exact match* — Exactness theorems for Fast2Sum (under exponent ordering) and Knuth's TwoSum (unconditional), plus forward error bounds for Kahan compensated summation. (8 declarations; Dekker 1971; Knuth 1981; Kahan 1965; Ogita, Rump & Oishi 2005)

**Sources**: [Muller, Brunie, de Dinechin et al. 2018](https://doi.org/10.1007/978-3-319-76526-6), *Handbook of Floating-Point Arithmetic*; [Knuth 1981](https://openalex.org/W3021014091), *The Art of Computer Programming, Volume 2: Seminumerical Algorithms*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Dekker 1971](https://doi.org/10.1007/bf01397083), *A floating-point technique for extending the available precision*; [Kahan 1965](https://doi.org/10.1145/363707.363723), *Pracniques: further remarks on reducing truncation errors*; [Ogita, Rump & Oishi 2005](https://doi.org/10.1137/030601818), *Accurate Sum and Dot Product*; [Shewchuk 1997](https://doi.org/10.1007/pl00009321), *Adaptive Precision Floating-Point Arithmetic and Fast Robust Geometric Predicates*; [Higham 1993](https://doi.org/10.1137/0914050), *The Accuracy of Floating Point Summation*


### Complex Multiplication Error Analysis, Division, and Product Enclosures

`PaperLib.NumericalAnalysis.FloatingPoint.ComplexError` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/ComplexError.lean) · 31 public theorems · 4 definitions · 645 lines

This module extends `PaperLib.NumericalAnalysis.FloatingPoint.ErrorConstant` (`gammaConst`, signed product perturbation bounds) with negative-power $\gamma_k(u)$ bounds, floating-point scalar division, interval quotient enclosures, and forward error analysis for complex scalar multiplication (following Higham, *Accuracy and Stability of Numerical Algorithms*, §§3.1 and 3.6):

1. **Negative-power and compounding bounds on `gammaConst`, plus floating-point division**: `(1 - u)^(-k) - 1 ≤ gammaConst k u`, `1 - (1 - u)^k ≤ gammaConst k u`, `gammaConst_mul_add_one_le`, `gammaConst_mul_add_two_le`, and `flRealDiv` with its `IsFloatRound` bridge.
2. **Quotient enclosures and convex combinations**: `abs_div_prod_bounds_sub_one_le_gammaConst` for ratios of product-enclosed intervals and `convex_comb_mem_Icc_pow`.
3. **Complex scalar floating-point multiplication**: `flComplexMul`, `flRealComplexMul`, and `flImagComplexMul` with real/imaginary projection APIs, exact zero-perturbation identities, `gammaConst (k + 1) u` componentwise and normwise bounds for real and purely imaginary scaling, the `√2 * gammaConst (k + 2) u` norm bound for perturbed and exact complex multiplication, and non-vacuity and `√2`-sharpness witnesses.

**Main declarations**

- `FloatingPoint.inv_one_sub_pow_sub_one_le_gammaConst`, `FloatingPoint.one_sub_one_sub_pow_le_gammaConst`, `FloatingPoint.gammaConst_mul_add_one_le`, `FloatingPoint.gammaConst_mul_add_two_le`.
- `FloatingPoint.flRealDiv`, `FloatingPoint.flRealDiv_def`, `FloatingPoint.flRealDiv_zero_pert`, `FloatingPoint.isFloatRound_flRealDiv`.
- `FloatingPoint.abs_div_prod_bounds_sub_one_le_gammaConst`, `FloatingPoint.convex_comb_mem_Icc_pow`.
- `FloatingPoint.flComplexMul`, `FloatingPoint.flComplexMul_def`, `FloatingPoint.flComplexMul_re`, `FloatingPoint.flComplexMul_im`, `FloatingPoint.flComplexMul_zero_pert`.
- `FloatingPoint.flRealComplexMul`, `FloatingPoint.flRealComplexMul_def`, `FloatingPoint.flRealComplexMul_re`, `FloatingPoint.flRealComplexMul_im`, `FloatingPoint.flRealComplexMul_zero_pert`, `FloatingPoint.flImagComplexMul`, `FloatingPoint.flImagComplexMul_def`, `FloatingPoint.flImagComplexMul_re`, `FloatingPoint.flImagComplexMul_im`, `FloatingPoint.flImagComplexMul_zero_pert`.
- `FloatingPoint.abs_re_sub_flRealComplexMul_le`, `FloatingPoint.abs_im_sub_flRealComplexMul_le`, `FloatingPoint.norm_realComplexMul_sub_flRealComplexMul_le`, `FloatingPoint.abs_re_sub_flImagComplexMul_le`, `FloatingPoint.abs_im_sub_flImagComplexMul_le`, `FloatingPoint.norm_imagComplexMul_sub_flImagComplexMul_le`.
- `FloatingPoint.norm_complexMul_sub_flComplexMul_perturbed_le`, `FloatingPoint.norm_complexMul_sub_flComplexMul_le`, `FloatingPoint.exists_flComplexMul_error_witness`, `FloatingPoint.exists_not_norm_complexMul_bound`.

**Literature-linked results**

- *theorem, exact match* — Higham §§3.1/3.6 negative-power γ_k bounds and sharp √5 u / γ_2 normwise forward error bounds for complex floating-point multiplication. (8 declarations; Higham 2002; Brent, Percival & Zimmermann 2007)

**Sources**: [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Muller, Brunie, de Dinechin et al. 2018](https://doi.org/10.1007/978-3-319-76526-6), *Handbook of Floating-Point Arithmetic*; [Brent, Percival & Zimmermann 2007](https://doi.org/10.1090/s0025-5718-07-01931-x), *Error bounds on complex floating-point multiplication*


### CESTAC Directed-Bracket Midpoints and Stochastic-Rounding Distributions

`PaperLib.NumericalAnalysis.FloatingPoint.DirectedBracket` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/DirectedBracket.lean) · 25 public theorems · 3 definitions · 331 lines

Flags: 1 formalization caveat

This module develops bracket distributions on the radix-2 precision-$p$ directed-rounding interval `[roundDownBinade p x, roundUpBinade p x]` from `PaperLib.NumericalAnalysis.FloatingPoint.DirectedRounding`: the CESTAC equal-weight bracket midpoint (`cestacRoundingMean`) and the stochastic-rounding selection probability and expectation (`stochasticRoundingProb`, `stochasticRoundingMean`). We prove exact unbiasedness of stochastic rounding, characterize when the CESTAC midpoint is unbiased, establish half-ULP and `FloatingPoint.unitRoundoff` relative-error bounds bridging to `FloatingPoint.IsFloatRound`, and provide explicit IEEE-754 binary64 strict-bracket and exact-grid witnesses under standard Lean axioms.

**Main declarations**

- `FloatingPoint.cestacRoundingMean`, `FloatingPoint.stochasticRoundingProb`, `FloatingPoint.stochasticRoundingMean`, and their `_def` / `@[simp, grind =]` evaluation, negation, and power-of-two scaling API.
- `FloatingPoint.stochasticRoundingProb_mem_Icc`, `FloatingPoint.stochasticRoundingMean_eq_self`, `FloatingPoint.cestacRoundingMean_eq_self_iff`, `FloatingPoint.cestacRoundingMean_eq_self_iff_prob_half`, `FloatingPoint.cestacRoundingMean_mem_bracket`, `FloatingPoint.abs_cestacRoundingMean_sub_le_half_ulp`, `FloatingPoint.isFloatRound_cestacRoundingMean`, `FloatingPoint.stochasticRoundingProb_of_isBinaryFloat`.
- `FloatingPoint.roundDownBinade_binary64_witness`, `FloatingPoint.roundUpBinade_binary64_witness`, `FloatingPoint.stochasticRoundingProb_binary64_witness`, `FloatingPoint.exists_strict_directed_bracket_binary64`, `FloatingPoint.isBinaryFloat_binary64_one_add_machineEps`, `FloatingPoint.roundDownBinade_binary64_one_add_machineEps`, `FloatingPoint.roundUpBinade_binary64_one_add_machineEps`, `FloatingPoint.directedRound_binary64_one_add_machineEps`, `FloatingPoint.cestacRoundingMean_binary64_one_add_machineEps`, `FloatingPoint.stochasticRoundingProb_binary64_one_add_machineEps`.

**Literature-linked results**

- *theorem, exact match* — Exact zero-bias expectation of stochastic rounding, characterization of unbiasedness for the CESTAC bracket midpoint, and half-ULP error bounds. (5 declarations; Connolly, Higham & Mary 2021; Croci, Fasi, Higham et al. 2022; Vignes 1993)

**Sources**: [Muller, Brunie, de Dinechin et al. 2018](https://doi.org/10.1007/978-3-319-76526-6), *Handbook of Floating-Point Arithmetic*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Vignes 1993](https://doi.org/10.1016/0378-4754(93)90003-d), *A stochastic arithmetic for reliable scientific computation*; [Connolly, Higham & Mary 2021](https://doi.org/10.1137/20m1334796), *Stochastic Rounding and Its Probabilistic Backward Error Analysis*; [Croci, Fasi, Higham et al. 2022](https://doi.org/10.1098/rsos.211631), *Stochastic rounding: implementation, error analysis and applications*


### IEEE-754 Directed Rounding, Neighbor Operators, and Relative-Error Bounds

`PaperLib.NumericalAnalysis.FloatingPoint.DirectedRounding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/DirectedRounding.lean) · 75 public theorems · 7 definitions · 1,235 lines

Flags: 2 formalization caveats

This module extends `PaperLib.NumericalAnalysis.FloatingPoint.Binade` and `PaperLib.NumericalAnalysis.FloatingPoint.ExactInteger` with directed rounding toward $-\infty$ (`rdBinade`), IEEE-754 successor and predecessor operators (`nextUpBinade`, `nextDownBinade`), nearest-grid optimality of `rnBinade`, signed and unsigned relative error (`signedRelError`, `unsignedRelError`), rounded division and square root (`rnDiv`, `rnSqrt`), and both exact and multiplicative unit-roundoff error bounds (following Muller et al., *Handbook of Floating-Point Arithmetic*, Chapters 2 and 6; IEEE Std 754-2019, Section 5.3.1; and Higham, *Accuracy and Stability of Numerical Algorithms*, Chapters 1–2):

1. **Round toward $-\infty$ (`rdBinade`)**: definition on the radix-2 precision-$p$ binade grid, bracket inequalities, grid membership `isBinaryFloat_rdBinade`, idempotence, global monotonicity on `ℝ`, and extremal characterizations (`isGreatest_rdBinade`, `isGreatest_nonneg_rdBinade`).
2. **IEEE-754 neighbors (`nextUpBinade`, `nextDownBinade`) and nearest optimality**: definitions with `nextDown(x) = -nextUp(-x)`, scaling equivariance, grid closure, extremal characterizations (`isLeast_nextUpBinade_pos`, `isGreatest_nextDownBinade_pos`), nearest-point optimality (`rnBinade_nearest`), and directed-rounding brackets around `rnBinade` and `rdBinade`.
3. **Relative error, rounded arithmetic (`rnDiv`, `rnSqrt`), and multiplicative unit-roundoff bounds**: `signedRelError`, `unsignedRelError`, unit-roundoff relative error bounds for `rnBinade`, `rdBinade`, `nextUpBinade`, and `nextDownBinade`, unconditional multiplicative enclosures `(1 - 3 u) x ≤ nextDown(RN(x))` and `nextUp(RN(x)) ≤ (1 + u)(1 + 2 u) x`, and non-vacuity/sharpness witnesses.

**Main declarations**

- `FloatingPoint.rdBinade`, `FloatingPoint.rdBinade_le_self`, `FloatingPoint.self_lt_rdBinade_add_binadeUlp`, `FloatingPoint.isBinaryFloat_rdBinade`, `FloatingPoint.rdBinade_mono`, `FloatingPoint.isGreatest_rdBinade`, `FloatingPoint.isGreatest_nonneg_rdBinade`.
- `FloatingPoint.nextUpBinade`, `FloatingPoint.nextDownBinade`, `FloatingPoint.isBinaryFloat_nextUpBinade_pos`, `FloatingPoint.isBinaryFloat_nextDownBinade_pos`, `FloatingPoint.isLeast_nextUpBinade_pos`, `FloatingPoint.isGreatest_nextDownBinade_pos`, `FloatingPoint.rnBinade_nearest`, `FloatingPoint.nextDownBinade_rnBinade_le`, `FloatingPoint.le_nextUpBinade_rnBinade`, `FloatingPoint.lt_nextUpBinade_rdBinade`.
- `FloatingPoint.signedRelError`, `FloatingPoint.unsignedRelError`, `FloatingPoint.rnDiv`, `FloatingPoint.rnSqrt`, `FloatingPoint.unsignedRelError_rnBinade_le`, `FloatingPoint.unsignedRelError_rdBinade_le`, `FloatingPoint.unsignedRelError_nextUp_rdBinade_le`, `FloatingPoint.unsignedRelError_nextUpBinade_le`, `FloatingPoint.unsignedRelError_nextDownBinade_le`, `FloatingPoint.self_mul_one_sub_three_unitRoundoff_le_nextDownBinade_rnBinade`, `FloatingPoint.nextUpBinade_rnBinade_le_self_mul`.

**Literature-linked results**

- *theorem, exact match* — Greatest-grid-element optimality of round-toward-minus-infinity and tight multiplicative unit-roundoff bounds for rn, rd, nextUp, and nextDown. (8 declarations; IEEE Computer Society 2019; Muller, Brunie, de Dinechin et al. 2018; Higham 2002)

**Sources**: [Muller, Brunie, de Dinechin et al. 2018](https://doi.org/10.1007/978-3-319-76526-6), *Handbook of Floating-Point Arithmetic*; [Kulisch & Miranker 1981](https://doi.org/10.1016/c2013-0-11018-5), *Computer Arithmetic in Theory and Practice*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [IEEE Computer Society 2019](https://doi.org/10.1109/ieeestd.2019.8766229), *IEEE Standard for Floating-Point Arithmetic*; [Rump 2013](https://doi.org/10.1016/j.cam.2012.09.024), *Accurate solution of dense linear systems, Part II: Algorithms using directed rounding*


### Binary Directed Floating-Point Rounding and ULP Brackets

`PaperLib.NumericalAnalysis.FloatingPoint.DirectedRoundingExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/DirectedRoundingExt.lean) · 51 public theorems · 3 definitions · 689 lines

This module develops radix-2 precision-$p$ directed floating-point rounding (`roundDownBinade`, `roundUpBinade`, `directedRound`) on top of `FloatingPoint.binadeUlp` and `FloatingPoint.IsBinaryFloat` from `PaperLib.NumericalAnalysis.FloatingPoint.Binade`, proving negation duality, power-of-two scaling equivariance, binade containment, global monotonicity, binary-grid closure, fixed-point characterizations, ULP bracket width identities, relative-error bridges to `FloatingPoint.IsFloatRound` at `FloatingPoint.machineEps`, and IEEE-754 binary64 binade-boundary witnesses under standard Lean axioms.

**Main declarations**

- `FloatingPoint.roundDownBinade`, `FloatingPoint.roundUpBinade`, `FloatingPoint.directedRound`, and their `_def` / `@[simp, grind =]` evaluation API.
- `FloatingPoint.roundUpBinade_neg`, `FloatingPoint.roundDownBinade_neg`, `FloatingPoint.directedRound_neg`, `FloatingPoint.roundDownBinade_mul_zpow_two`, `FloatingPoint.roundUpBinade_mul_zpow_two`, `FloatingPoint.directedRound_mul_zpow_two`.
- `FloatingPoint.roundDownBinade_le`, `FloatingPoint.le_roundUpBinade`, `FloatingPoint.roundDownBinade_le_roundUpBinade`, `FloatingPoint.roundDownBinade_mem_binade`, `FloatingPoint.roundUpBinade_mem_closed_binade`, `FloatingPoint.roundDownBinade_mono`, `FloatingPoint.roundUpBinade_mono`, `FloatingPoint.directedRound_mono`.
- `FloatingPoint.isBinaryFloat_roundDownBinade`, `FloatingPoint.isBinaryFloat_roundUpBinade`, `FloatingPoint.isBinaryFloat_directedRound`, `FloatingPoint.roundDownBinade_eq_self_of_isBinaryFloat`, `FloatingPoint.roundUpBinade_eq_self_of_isBinaryFloat`, `FloatingPoint.directedRound_eq_self_of_isBinaryFloat`, `FloatingPoint.roundDownBinade_eq_self_iff`, `FloatingPoint.roundUpBinade_eq_self_iff`, `FloatingPoint.directedRound_eq_self_iff`, `FloatingPoint.roundDownBinade_idem`, `FloatingPoint.roundUpBinade_idem`, `FloatingPoint.roundDownBinade_zpow_two`, `FloatingPoint.roundUpBinade_zpow_two`, `FloatingPoint.roundUpBinade_eq_roundDownBinade_iff`.
- `FloatingPoint.roundUpBinade_sub_roundDownBinade_le_ulp`, `FloatingPoint.roundUpBinade_eq_roundDownBinade_add_ulp_of_not_isBinaryFloat`, `FloatingPoint.roundUpBinade_sub_roundDownBinade_eq_ulp_of_not_isBinaryFloat`, `FloatingPoint.abs_roundDownBinade_sub_le_ulp`, `FloatingPoint.abs_roundUpBinade_sub_le_ulp`, `FloatingPoint.abs_directedRound_sub_le_ulp`, `FloatingPoint.binadeUlp_le_machineEps_mul_abs`, `FloatingPoint.isFloatRound_roundDownBinade`, `FloatingPoint.isFloatRound_roundUpBinade`, `FloatingPoint.isFloatRound_directedRound`.
- `FloatingPoint.roundUpBinade_binary64_near_two`, `FloatingPoint.roundDownBinade_binary64_near_two`, `FloatingPoint.roundDownBinade_binary64_near_neg_two`.

**Literature-linked results**

- *theorem, exact match* — Negation duality, monotonicity, exact 1-ULP bracket width off the grid, and machine-epsilon relative-error bounds for directed rounding. (7 declarations; Muller, Brunie, de Dinechin et al. 2018; Moore, Kearfott & Cloud 2009; Rump 2010)

**Sources**: [Muller, Brunie, de Dinechin et al. 2018](https://doi.org/10.1007/978-3-319-76526-6), *Handbook of Floating-Point Arithmetic*; [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*; [Kulisch & Miranker 1981](https://doi.org/10.1016/c2013-0-11018-5), *Computer Arithmetic in Theory and Practice*; [IEEE Computer Society 2019](https://doi.org/10.1109/ieeestd.2019.8766229), *IEEE Standard for Floating-Point Arithmetic*; [Rump 2010](https://doi.org/10.1017/s096249291000005x), *Verification methods: Rigorous results using floating-point arithmetic*


### Fused Multiply-Add Scaling, Division/Square-Root Properties, and Exact Residuals

`PaperLib.NumericalAnalysis.FloatingPoint.DivSqrtFma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/DivSqrtFma.lean) · 21 public theorems · 0 definitions · 707 lines

This module extends `PaperLib.NumericalAnalysis.FloatingPoint.Binade`, `PaperLib.NumericalAnalysis.FloatingPoint.DirectedRounding`, `PaperLib.NumericalAnalysis.FloatingPoint.ErrorFree`, `PaperLib.NumericalAnalysis.FloatingPoint.ErrorFreeTransform`, and `PaperLib.NumericalAnalysis.FloatingPoint.ExactSub` with scaling equivariance for `FloatingPoint.fma`, relative-error, positivity, and scaling properties for `FloatingPoint.rnDiv` and `FloatingPoint.rnSqrt`, dyadic significand/half-grid utilities and damped/strict relative rounding bounds, and Markstein's exact FMA division and square-root residual theorems at precision `1 ≤ p`. Midpoint exclusion and faithful rounding reside in `PaperLib.NumericalAnalysis.FloatingPoint.Faithful`.

**Main declarations**

- `FloatingPoint.fma_mul_zpow_two`.
- `FloatingPoint.isFloatRound_rnDiv`, `FloatingPoint.rnDiv_pos`, `FloatingPoint.rnDiv_mul_zpow_two`.
- `FloatingPoint.isFloatRound_rnSqrt`, `FloatingPoint.rnSqrt_pos`, `FloatingPoint.rnSqrt_mul_four_zpow`.
- `FloatingPoint.isBinaryFloat_half`, `FloatingPoint.isBinaryFloat_neg_half_mul`, `FloatingPoint.isBinaryFloat_three_halves`, `FloatingPoint.isBinaryFloat_pos_repr`, `FloatingPoint.int_ediv_two_rem`, `FloatingPoint.abs_rnBinade_sub_le_damped_unitRoundoff_mul`, `FloatingPoint.abs_rnBinade_sub_lt_unitRoundoff_mul`.
- `FloatingPoint.isBinaryFloat_sub_mul_rnDiv`, `FloatingPoint.fma_neg_mul_rnDiv_eq`, `FloatingPoint.isBinaryFloat_half_one_sub_mul_rnDiv`, `FloatingPoint.fma_neg_half_mul_rnDiv_half_eq`.
- `FloatingPoint.isBinaryFloat_sq_rnSqrt_sub`, `FloatingPoint.fma_rnSqrt_sq_sub_eq`, `FloatingPoint.exists_not_isBinaryFloat_sq_rnSqrt_sub`.

**Literature-linked results**

- *theorem, exact match* — Exact representability of division and square-root FMA residuals (Markstein's theorems) and damped u/(1+u) round-to-nearest error bound. (10 declarations; Markstein 1990; Markstein 2000; Muller, Brunie, de Dinechin et al. 2018; Boldo & Muller 2011)

**Sources**: [Markstein 2000](https://openalex.org/W1594496874), *IA-64 and Elementary Functions: Speed and Precision*; [Muller, Brunie, de Dinechin et al. 2018](https://doi.org/10.1007/978-3-319-76526-6), *Handbook of Floating-Point Arithmetic*; [Markstein 1990](https://doi.org/10.1147/rd.341.0111), *Computation of elementary functions on the IBM RISC System/6000 processor*; [Boldo & Muller 2011](https://doi.org/10.1109/tc.2010.139), *Exact and Approximated Error of the FMA*


### Dyadic Rationals and Approximate Rationals

`PaperLib.NumericalAnalysis.FloatingPoint.DyadicRationals` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/DyadicRationals.lean) · 59 public theorems · 20 definitions · 629 lines

This module develops arbitrary-precision binary floating-point representations (`Dyadic`), their canonical quotient ring (`DyadicRat`), and the Bauer–Kavkler / Krebbers–Spitters typeclass interface for approximate rationals (`AppRationals`) supporting directed-precision division and bit-length compression:

1. **Arbitrary-precision dyadic representations (`Dyadic`)**: integer mantissa–exponent pairs `(mant, expo)` representing `mant * 2 ^ expo ∈ ℚ`, together with exact ring operations (`zero`, `one`, `ofInt`, `neg`, `add`, `sub`, `mul`), binary exponent shifting (`shiftl`), and homomorphism identities into `ℚ`.
2. **Quotient ring of dyadic rationals (`DyadicRat`)**: the quotient `Dyadic / Setoid.ker toRat` equipped with its injective embedding into `ℚ`, `CommRing`, `LinearOrder`, and `IsStrictOrderedRing` structures, binary shifting `DyadicRat.shiftl`, and density in `ℚ`.
3. **Approximate rationals (`AppDiv`, `AppApprox`, `AppRationals`)**: universe-polymorphic typeclasses axiomatizing an ordered commutative ring embedding strictly monotonically and densely into `ℚ` with rounding operations `appDiv x y k` and `appApprox x k` accurate within `2 ^ k`.
4. **Canonical instances**: exact instances for `ℚ` and precision-truncated instances for `DyadicRat` via `Dyadic.approx` and `Dyadic.div`.

**Main declarations**

- `FloatingPoint.Dyadic`, `FloatingPoint.Dyadic.toRat`, `FloatingPoint.Dyadic.zero`, `FloatingPoint.Dyadic.one`, `FloatingPoint.Dyadic.ofInt`, `FloatingPoint.Dyadic.neg`, `FloatingPoint.Dyadic.mul`, `FloatingPoint.Dyadic.add`, `FloatingPoint.Dyadic.sub`, `FloatingPoint.Dyadic.shiftl`, `FloatingPoint.Dyadic.le_iff`, `FloatingPoint.instDecidableRelLeDyadic`, and their `toRat` homomorphism lemmas.
- `FloatingPoint.DyadicRat`, `FloatingPoint.DyadicRat.mk`, `FloatingPoint.DyadicRat.toRat`, `FloatingPoint.DyadicRat.toRat_injective`, `FloatingPoint.DyadicRat.toRatRingHom`, `FloatingPoint.DyadicRat.shiftl`, `FloatingPoint.DyadicRat.toRat_shiftl`, and `FloatingPoint.DyadicRat.dense`.
- `FloatingPoint.AppDiv`, `FloatingPoint.AppApprox`, `FloatingPoint.AppRationals`, `FloatingPoint.AppRationals.toQ_injective`, `FloatingPoint.AppRationals.toQ_le_iff`, `FloatingPoint.AppRationals.toQ_lt_iff`.
- `FloatingPoint.Dyadic.approx`, `FloatingPoint.Dyadic.div`, `FloatingPoint.Dyadic.abs_toRat_approx_sub_le`, `FloatingPoint.Dyadic.abs_toRat_div_sub_le`, and canonical `AppRationals` instances for `ℚ` and `DyadicRat`.

**Literature-linked results**

- *theorem, exact match* — Order-embedding and density of dyadic rationals in ℚ together with certified precision error bounds for dyadic bit-length compression and approximate division. (6 declarations; Krebbers & Spitters 2013; Brent & Zimmermann 2010)

**Sources**: [Brent & Zimmermann 2010](https://doi.org/10.1017/cbo9780511921698), *Modern Computer Arithmetic*; [Muller, Brunie, de Dinechin et al. 2018](https://doi.org/10.1007/978-3-319-76526-6), *Handbook of Floating-Point Arithmetic*; [Krebbers & Spitters 2013](https://doi.org/10.2168/lmcs-9(1:1)2013), *Type classes for efficient exact real arithmetic in Coq*


### Higham's Rounding-Error Constant and Signed Product Perturbations

`PaperLib.NumericalAnalysis.FloatingPoint.ErrorConstant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/ErrorConstant.lean) · 47 public theorems · 2 definitions · 457 lines

Flags: 2 formalization caveats

This module develops Higham's rational rounding-error constant $\gamma_n(u) = n u / (1 - n u)$ and its real-parameter extension $\gamma(t, u) = t u / (1 - t u)$ for forward and backward rounding-error analysis in the standard floating-point model (Higham, *Accuracy and Stability of Numerical Algorithms*, 2nd ed., SIAM, 2002, Sections 3.1 and 4.1):

1. **Rational error constants & monotonicity** (`gammaReal`, `gammaConst`, `gammaReal_mono_left`, `gammaConst_le_two_mul`, `isBigO_gammaConst_sub_mul_sq`).
2. **Combination calculus** (`gammaReal_add_mul_le`, `gammaConst_add_mul_le`, `gammaConst_add_u_le_succ`, `mul_gammaConst_le`, `abs_mul_one_add_sub_one_le_gammaConst`).
3. **Power, product, reciprocal & signed-product bounds** (`one_add_pow_sub_one_le_gammaConst`, `abs_prod_one_add_sub_one_le_gammaConst`, `abs_inv_one_add_sub_one_le_gammaConst_one`, `abs_prod_one_add_signed_sub_one_le_gammaConst`).
4. **Summation & inner-product bridges** (`abs_sum_sub_flSum_le_gammaConst_pred`, `abs_sum_sub_flSum_le_gammaConst`, `abs_dot_sub_flDot_le_gammaConst`, `abs_dot_sub_flDot_le_gammaConst_norm`).
5. **Sharpness & non-vacuity** (`inv_one_sub_sub_one_eq_gammaConst_one`, `gammaReal_neg_of_gt_one`, `exists_not_one_add_pow_sub_one_le_gammaConst_of_gt_one`, `exists_strict_lt_gammaConst`).

**Main declarations**

- `FloatingPoint.gammaReal`, `FloatingPoint.gammaConst`, `FloatingPoint.gammaConst_sub_mul`, `FloatingPoint.gammaReal_mono_left`, `FloatingPoint.gammaConst_mono_left`, `FloatingPoint.gammaConst_mono_right`, `FloatingPoint.le_gammaConst_one`, `FloatingPoint.gammaConst_le_two_mul`, `FloatingPoint.isBigO_gammaConst_sub_mul_sq`.
- `FloatingPoint.gammaConst_add_mul_le`, `FloatingPoint.gammaConst_add_u_le_succ`, `FloatingPoint.mul_gammaConst_le`, `FloatingPoint.one_add_pow_sub_one_le_gammaConst`, `FloatingPoint.abs_prod_one_add_sub_one_le_gammaConst`, `FloatingPoint.abs_inv_one_add_sub_one_le_gammaConst_one`, `FloatingPoint.abs_prod_one_add_signed_sub_one_le_gammaConst`.
- `FloatingPoint.abs_sum_sub_flSum_le_gammaConst_pred`, `FloatingPoint.abs_sum_sub_flSum_le_gammaConst`, `FloatingPoint.abs_dot_sub_flDot_le_gammaConst`, `FloatingPoint.abs_dot_sub_flDot_le_gammaConst_norm`, `FloatingPoint.exists_not_one_add_pow_sub_one_le_gammaConst_of_gt_one`, `FloatingPoint.exists_strict_lt_gammaConst`.

**Literature-linked results**

- *theorem, exact match* — Higham Lemma 3.1/3.3 combination rules, signed product/quotient perturbation bounds, and γ_n summation and inner-product error bounds. (8 declarations; Higham 2002)

**Sources**: [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Wilkinson 2023](https://doi.org/10.1137/1.9781611977523), *Rounding Errors in Algebraic Processes*


### Sterbenz's Theorem, Directed Rounding, and Error-Free Multiplication

`PaperLib.NumericalAnalysis.FloatingPoint.ErrorFree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/ErrorFree.lean) · 97 public theorems · 6 definitions · 981 lines

This module develops algebraic closure properties of the radix-2 precision-`p` binary floating-point grid `FloatingPoint.IsBinaryFloat`, Sterbenz's exact subtraction theorem with 1-ULP boundary sharpness, IEEE-754 directed rounding modes (`rnDown`, `rnUp`, `rnZero`) with outward-rounded real intervals (`outwardInterval`), and fused multiply-add (`fma`) error-free transformations for floating-point multiplication (`twoProdFMA`).

**Main declarations**

- `FloatingPoint.isBinaryFloat_mul_zpow_two_iff`, `FloatingPoint.IsBinaryFloat.zpow_two_mul`, `FloatingPoint.IsBinaryFloat.abs`, `FloatingPoint.IsBinaryFloat.exists_significand_of_ne_zero`, `FloatingPoint.IsBinaryFloat.mono`, `FloatingPoint.IsBinaryFloat.mul_exact`, `FloatingPoint.rnBinade_mul_eq_mul_of_add_le`.
- `FloatingPoint.IsBinaryFloat.sub_of_sterbenz`, `FloatingPoint.rnBinade_sub_eq_sub_of_sterbenz`, `FloatingPoint.IsBinaryFloat.sub_of_abs_sub_le`, `FloatingPoint.rnBinade_sub_eq_sub_of_abs_sub_le`, `FloatingPoint.exists_not_isBinaryFloat_sub_outside_sterbenz`.
- `FloatingPoint.rnDown`, `FloatingPoint.rnUp`, `FloatingPoint.rnZero`, `FloatingPoint.isBinaryFloat_rnDown`, `FloatingPoint.isBinaryFloat_rnUp`, `FloatingPoint.isBinaryFloat_rnZero`, `FloatingPoint.isGreatest_rnDown`, `FloatingPoint.isLeast_rnUp`, `FloatingPoint.rnDown_mono`, `FloatingPoint.rnUp_mono`, `FloatingPoint.rnZero_mono`, `FloatingPoint.abs_rnDown_sub_le_binadeUlp`, `FloatingPoint.abs_rnUp_sub_le_binadeUlp`, `FloatingPoint.abs_rnZero_sub_le_binadeUlp`, `FloatingPoint.isFloatRound_rnDown`, `FloatingPoint.isFloatRound_rnUp`, `FloatingPoint.isFloatRound_rnZero`, `FloatingPoint.outwardInterval`, `FloatingPoint.mem_outwardInterval_of_mem`, `FloatingPoint.outwardInterval_tight`.
- `FloatingPoint.fma`, `FloatingPoint.twoProdFMA`, `FloatingPoint.isBinaryFloat_mul_sub_rnBinade_mul`, `FloatingPoint.fma_neg_rnBinade_mul`, `FloatingPoint.rnBinade_mul_add_fma_neg_rnBinade_mul`, `FloatingPoint.abs_fma_neg_rnBinade_mul_le_half_ulp`, `FloatingPoint.abs_fma_neg_rnBinade_mul_le`, `FloatingPoint.twoProdFMA_fst_add_snd`.

**Literature-linked results**

- *theorem, exact match* — Sterbenz's exact subtraction theorem with sharpness, tight outward interval enclosure, and exactness of TwoProdFMA. (10 declarations; Muller, Brunie, de Dinechin et al. 2018; Moore, Kearfott & Cloud 2009; Ogita, Rump & Oishi 2005; Boldo & Muller 2011)

**Sources**: [Muller, Brunie, de Dinechin et al. 2018](https://doi.org/10.1007/978-3-319-76526-6), *Handbook of Floating-Point Arithmetic*; [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*; [Muller, Brisebarre, de Dinechin et al. 2010](https://doi.org/10.1007/978-0-8176-4705-6), *Handbook of Floating-Point Arithmetic*; [IEEE Computer Society 2019](https://doi.org/10.1109/ieeestd.2019.8766229), *IEEE Standard for Floating-Point Arithmetic*; [Dekker 1971](https://doi.org/10.1007/bf01397083), *A floating-point technique for extending the available precision*; [Ogita, Rump & Oishi 2005](https://doi.org/10.1137/030601818), *Accurate Sum and Dot Product*; [Boldo & Muller 2011](https://doi.org/10.1109/tc.2010.139), *Exact and Approximated Error of the FMA*


### Error-Free Transformations, Sterbenz's Lemma, and Exact FMA Residuals

`PaperLib.NumericalAnalysis.FloatingPoint.ErrorFreeTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/ErrorFreeTransform.lean) · 23 public theorems · 3 definitions · 937 lines

This module develops exact radix-2 precision-$p$ floating-point error-free transformations and fused multiply-add (FMA) residual theorems in the IEEE-754 round-to-nearest ties-to-even (RN) model (`FloatingPoint.rnBinade` and `FloatingPoint.IsBinaryFloat` from `PaperLib.NumericalAnalysis.FloatingPoint.Binade`):

1. **Fused multiply-add rounding** (`flFma`, `isFloatRound_flFma`, `isFloatRound_rnBinade_fma`): single-rounding relative error bound for `fl(a * b + c)`.
2. **Dyadic significand representations** (`isBinaryFloat_int_mul_zpow_two`, `IsBinaryFloat.mul_zpow_two`, `IsBinaryFloat.div_two`): membership in the radix-2 precision-$p$ floating-point grid for unnormalized bounded-significand dyadic rationals and powers-of-two scalings.
3. **Sterbenz's exact subtraction lemma** (`sterbenz_sub_isBinaryFloat`, `sterbenz_sub_isBinaryFloat_of_bounds`): exactness of `a - b` for binary floats satisfying `b / 2 ≤ a ≤ 2 * b`.
4. **Dekker's Fast2Sum error-free transformation** (`fastTwoSumErr`, `rnBinade_add_add_fastTwoSumErr`, `isBinaryFloat_rnBinade_add_sub`, `rnBinade_rnBinade_add_sub`, `isBinaryFloat_fastTwoSumErr`, `rnBinade_fastTwoSumErr`, `rnBinade_fastTwoSum_eval`, `isBinaryFloat_add_sub_rnBinade_add`): exactness of the intermediate subtraction `rnBinade p (a + b) - a` (`1 ≤ p`, `|b| ≤ |a|`), symmetric representability of `(a + b) - rnBinade p (a + b)` (`2 ≤ p`), and exact 3-FLOP recovery of the rounding error of `rnBinade p (a + b)` when `|b| ≤ |a|` and `2 ≤ p`.
5. **FMA TwoProd error-free transformation** (`twoProdErr`, `rnBinade_mul_add_twoProdErr`, `isBinaryFloat_twoProdErr`, `rnBinade_fma_twoProdErr`): exactness of `a * b - rnBinade p (a * b)` and its exact evaluation by a single FMA operation for `2 ≤ p`.
6. **Markstein's exact FMA division and square-root residual lemmas** (`isBinaryFloat_one_sub_mul_rnBinade_inv`, `rnBinade_fma_neg_mul_inv_one`, `isBinaryFloat_half_sub_half_mul_rnBinade_inv`, `rnBinade_fma_neg_half_mul_inv_half`, `isBinaryFloat_rnBinade_sqrt_sq_sub`, `rnBinade_fma_sqrt_sq_sub`): exactness of the Newton–Raphson / Markstein residuals `1 - x * rnBinade p x⁻¹`, `1 / 2 - (1 / 2) * x * rnBinade p x⁻¹`, and `(rnBinade p (Real.sqrt r)) ^ 2 - r`.

**Main declarations**

- `FloatingPoint.flFma`, `FloatingPoint.flFma_def`, `FloatingPoint.flFma_zero_pert`, `FloatingPoint.isFloatRound_flFma`, `FloatingPoint.isFloatRound_rnBinade_fma`.
- `FloatingPoint.isBinaryFloat_int_mul_zpow_two`, `FloatingPoint.IsBinaryFloat.mul_zpow_two`, `FloatingPoint.IsBinaryFloat.div_two`.
- `FloatingPoint.sterbenz_sub_isBinaryFloat`, `FloatingPoint.sterbenz_sub_isBinaryFloat_of_bounds`.
- `FloatingPoint.fastTwoSumErr`, `FloatingPoint.fastTwoSumErr_def`, `FloatingPoint.rnBinade_add_add_fastTwoSumErr`, `FloatingPoint.isBinaryFloat_rnBinade_add_sub`, `FloatingPoint.rnBinade_rnBinade_add_sub`, `FloatingPoint.isBinaryFloat_fastTwoSumErr`, `FloatingPoint.rnBinade_fastTwoSumErr`, `FloatingPoint.rnBinade_fastTwoSum_eval`, `FloatingPoint.isBinaryFloat_add_sub_rnBinade_add`.
- `FloatingPoint.twoProdErr`, `FloatingPoint.twoProdErr_def`, `FloatingPoint.rnBinade_mul_add_twoProdErr`, `FloatingPoint.isBinaryFloat_twoProdErr`, `FloatingPoint.rnBinade_fma_twoProdErr`.
- `FloatingPoint.isBinaryFloat_one_sub_mul_rnBinade_inv`, `FloatingPoint.rnBinade_fma_neg_mul_inv_one`, `FloatingPoint.isBinaryFloat_half_sub_half_mul_rnBinade_inv`, `FloatingPoint.rnBinade_fma_neg_half_mul_inv_half`, `FloatingPoint.isBinaryFloat_rnBinade_sqrt_sq_sub`, `FloatingPoint.rnBinade_fma_sqrt_sq_sub`.

**Literature-linked results**

- *theorem, exact match* — Exactness of Fast2Sum, TwoProd via FMA, and Markstein's exact FMA residual theorems for floating-point reciprocals and square roots. (10 declarations; Dekker 1971; Markstein 1990; Markstein 2000; Muller, Brunie, de Dinechin et al. 2018)

**Sources**: [Muller, Brunie, de Dinechin et al. 2018](https://doi.org/10.1007/978-3-319-76526-6), *Handbook of Floating-Point Arithmetic*; [Markstein 2000](https://openalex.org/W1594496874), *IA-64 and Elementary Functions: Speed and Precision*; [Muller, Brisebarre, de Dinechin et al. 2010](https://doi.org/10.1007/978-0-8176-4705-6), *Handbook of Floating-Point Arithmetic*; [Dekker 1971](https://doi.org/10.1007/bf01397083), *A floating-point technique for extending the available precision*; [Markstein 1990](https://doi.org/10.1147/rd.341.0111), *Computation of elementary functions on the IBM RISC System/6000 processor*


### Exact Integer Arithmetic and Shared-Exponent Integerization in Binary Floating-Point

`PaperLib.NumericalAnalysis.FloatingPoint.ExactInteger` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/ExactInteger.lean) · 66 public theorems · 5 definitions · 876 lines

This module develops exact integer representation and integer arithmetic inside the radix-2 precision-$p$ IEEE-754 floating-point grid (`FloatingPoint.IsBinaryFloat` and `FloatingPoint.rnBinade`), together with error bounds for shared-exponent integerization (`FloatingPoint.intQuantize`):

1. **Exact integer representation**: every integer `z : ℤ` with `z.natAbs ≤ 2 ^ p` (equivalently `|(z : ℝ)| ≤ (2 : ℝ) ^ p`) lies in `IsBinaryFloat p` and is fixed by `rnBinade p` whenever `1 ≤ p`, while `((2 ^ p + 1 : ℤ) : ℝ)` is never in `IsBinaryFloat p`.
2. **Exact IEEE-754 binary arithmetic on bounded integer sums and dot products**: rounded operations `rnAdd`, `rnMul`, left-to-right accumulation `rnSum`, and rounded inner products `rnDot` evaluate without rounding error whenever intermediate prefix sums or sums of absolute products stay within `2 ^ p`, with uniform-bound and IEEE-754 binary64 ($p = 53$) half-modulus specializations.
3. **Shared-exponent integerization and quantization error bounds**: `intQuantize t e x` rounds `x * 2 ^ (t - e)` to the nearest integer (ties to even), yielding sharp bounded integer quantizations (`natAbs_intQuantize_le`, `abs_sum_mul_intQuantize_le`), explicit quantization error bounds for dot products (`abs_intQuantize_dot_sub_le`, `abs_intQuantize_dot_sub_scaled_le`), and combined IEEE-754 rescaling bounds (`abs_rnBinade_intQuantize_dot_sub_le`, `abs_rnBinade_rnDot_intQuantize_sub_le`).

**Main declarations**

- `FloatingPoint.isBinaryFloat_intCast_of_natAbs_le_two_pow`, `FloatingPoint.isBinaryFloat_intCast_of_abs_le_two_pow`, `FloatingPoint.isBinaryFloat_natCast_of_le_two_pow`, `FloatingPoint.not_isBinaryFloat_two_pow_add_one`, `FloatingPoint.rnBinade_intCast_of_natAbs_le_two_pow`, `FloatingPoint.rnBinade_intCast_of_abs_le_two_pow`, `FloatingPoint.rnBinade_natCast_of_le_two_pow`.
- `FloatingPoint.rnAdd`, `FloatingPoint.rnAdd_def`, `FloatingPoint.rnMul`, `FloatingPoint.rnMul_def`, `FloatingPoint.rnSum`, `FloatingPoint.rnSum_zero`, `FloatingPoint.rnSum_succ`, `FloatingPoint.rnSum_eq_foldl`, `FloatingPoint.rnDot`, `FloatingPoint.rnDot_def`, `FloatingPoint.rnDot_zero`, `FloatingPoint.rnDot_succ`, `FloatingPoint.rnDot_eq_foldl`.
- `FloatingPoint.rnAdd_intCast_eq`, `FloatingPoint.rnMul_intCast_eq`, `FloatingPoint.rnAdd_two_pow_one_ne`, `FloatingPoint.rnAdd_two_pow_one_eq_two_pow`, `FloatingPoint.rnSum_intCast_eq_of_prefix_le`, `FloatingPoint.rnSum_intCast_eq_of_sum_natAbs_le`, `FloatingPoint.rnDot_intCast_eq_of_sum_natAbs_le`, `FloatingPoint.rnDot_intCast_eq_of_uniform_bound`, `FloatingPoint.rnDot_intCast_eq_of_half_bound`, `FloatingPoint.rnDot_binary64_eq_of_half_bound`, `FloatingPoint.rnDot_binary64_eq_of_abs_le_half`.
- `FloatingPoint.intQuantize`, `FloatingPoint.intQuantize_def`, `FloatingPoint.natAbs_intQuantize_le`, `FloatingPoint.abs_intQuantize_le`, `FloatingPoint.abs_intQuantize_sub_mul_le`, `FloatingPoint.abs_intQuantize_mul_zpow_sub_le`, `FloatingPoint.natAbs_sum_mul_intQuantize_le`, `FloatingPoint.abs_sum_mul_intQuantize_le`, `FloatingPoint.abs_intQuantize_dot_sub_le`, `FloatingPoint.abs_intQuantize_dot_sub_scaled_le`, `FloatingPoint.abs_rnBinade_intQuantize_dot_sub_le_half_ulp`, `FloatingPoint.abs_rnBinade_intQuantize_dot_sub_le`, `FloatingPoint.rnDot_intQuantize_eq`, `FloatingPoint.abs_rnBinade_rnDot_intQuantize_sub_le`, `FloatingPoint.intQuantize_zpow_two_eq`.

**Literature-linked results**

- *theorem, exact match* — Exact representability of integers up to 2^p with sharpness at 2^p + 1, exactness of rounded integer inner products, and shared-exponent integerization error bounds. (7 declarations; Muller, Brunie, de Dinechin et al. 2018; Overton 2001; Ozaki, Ogita, Oishi & Rump 2012)

**Sources**: [Muller, Brunie, de Dinechin et al. 2018](https://doi.org/10.1007/978-3-319-76526-6), *Handbook of Floating-Point Arithmetic*; [Overton 2001](https://doi.org/10.1137/1.9780898718072), *Numerical Computing with IEEE Floating Point Arithmetic*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [IEEE Computer Society 2019](https://doi.org/10.1109/ieeestd.2019.8766229), *IEEE Standard for Floating-Point Arithmetic*; [Ozaki, Ogita, Oishi & Rump 2012](https://doi.org/10.1007/s11075-011-9478-1), *Error-free transformations of matrix multiplication by using fast routines of matrix multiplication and its applications*


### Exact Floating-Point Subtraction and Radix Grid Closure

`PaperLib.NumericalAnalysis.FloatingPoint.ExactSub` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/ExactSub.lean) · 48 public theorems · 3 definitions · 774 lines

Flags: 2 formalization caveats

This module develops exact subtraction and grid-closure theorems for radix-$\beta$ ($\beta \ge 2$) and binary ($\beta = 2$) precision-$p$ floating-point arithmetic, bridging directly to `FloatingPoint.IsBinaryFloat`, `FloatingPoint.binadeExponent`, `FloatingPoint.binadeUlp`, and `FloatingPoint.rnBinade` from `PaperLib.NumericalAnalysis.FloatingPoint.Binade`:

1. **General radix-$\beta$ binade exponent, ULP spacing, and floating-point grid** (`radixBinadeExponent`, `radixBinadeUlp`, `IsRadixFloat`): floor-logarithm binade enclosure $\beta^e \le |x| < \beta^{e + 1}$, ULP spacing $\beta^{e + 1 - p}$, normalized significand grid, and exact specialization bridges at $\beta = 2$.
2. **Exact integer-multiple grid closure** (`isRadixFloat_int_mul_zpow`, `isBinaryFloat_int_mul_zpow`, `isBinaryFloat_of_pred`): any $M \cdot \beta^k$ with $|M| < \beta^p$ lies in the precision-$p$ grid, and $\mathbb{F}_{p - 1} \subseteq \mathbb{F}_p$.
3. **Sterbenz's lemma** (`isRadixFloat_sub_of_sterbenz`, `isBinaryFloat_sub_of_sterbenz`, `isBinaryFloat_sub_of_sterbenz'`, `rnBinade_sub_eq_of_sterbenz`): for any radix $\beta \ge 2$ and precision $p \ge 1$, if $y / 2 \le x \le 2 y$ with $y \ge 0$, then $x - y$ is representable without rounding error, accompanied by non-vacuity and upper-bound sharpness witnesses.
4. **Exact integer-shift subtraction** (`isRadixFloat_sub_nat_of_ulp_le_one`, `isBinaryFloat_sub_nat_of_ulp_le_one`, `rnBinade_sub_nat_eq_of_ulp_le_one`, `isBinaryFloat_sub_one_of_mem_Icc`): subtracting a natural number $k \le x$ from a precision-$p$ float $x$ with $\mathrm{ulp}(x) \le 1$ is exact in every radix $\beta \ge 2$, together with specialization to $x - 1$ on $[1, 4]$ and hypothesis-sharpness counterexamples.
5. **Significance-masking (last-bit zeroing) exactness** (`isBinaryFloat_one_add_abs_of_pred`, `isBinaryFloat_one_sub_abs_of_pred`, `rnBinade_one_add_abs_eq_of_pred`, `rnBinade_one_sub_abs_eq_of_pred`, `exists_isBinaryFloat_one_add_not_isBinaryFloat`): if $c \in \mathbb{F}_{p - 1}$ satisfies $1 / 2 \le |c| \le 2$, then both $1 + |c|$ and $1 - |c|$ lie in $\mathbb{F}_p$, whereas full-precision $c \in \mathbb{F}_p$ can fail for $1 + |c|$.

**Main declarations**

- `FloatingPoint.radixBinadeExponent`, `FloatingPoint.radixBinadeExponent_eq_iff`, `FloatingPoint.zpow_radixBinadeExponent_le_abs`, `FloatingPoint.abs_lt_zpow_radixBinadeExponent_add_one`, `FloatingPoint.radixBinadeUlp`, `FloatingPoint.IsRadixFloat`, `FloatingPoint.radixBinadeExponent_two_eq`, `FloatingPoint.radixBinadeUlp_two_eq`, `FloatingPoint.isRadixFloat_two_iff_isBinaryFloat`.
- `FloatingPoint.isRadixFloat_int_mul_zpow`, `FloatingPoint.isBinaryFloat_int_mul_zpow`, `FloatingPoint.isRadixFloat_of_pred`, `FloatingPoint.isBinaryFloat_of_pred`.
- `FloatingPoint.isRadixFloat_sub_of_sterbenz`, `FloatingPoint.isBinaryFloat_sub_of_sterbenz`, `FloatingPoint.isBinaryFloat_sub_of_sterbenz'`, `FloatingPoint.rnBinade_sub_eq_of_sterbenz`, `FloatingPoint.rnBinade_sub_eq_of_sterbenz'`, `FloatingPoint.exists_isBinaryFloat_sterbenz_nontrivial`, `FloatingPoint.exists_not_isBinaryFloat_sub_of_gt_two_mul`.
- `FloatingPoint.isRadixFloat_sub_nat_of_ulp_le_one`, `FloatingPoint.isBinaryFloat_sub_nat_of_ulp_le_one`, `FloatingPoint.rnBinade_sub_nat_eq_of_ulp_le_one`, `FloatingPoint.isBinaryFloat_sub_one_of_mem_Icc`, `FloatingPoint.rnBinade_sub_one_eq_of_mem_Icc`, `FloatingPoint.exists_not_isBinaryFloat_sub_nat_of_one_lt_ulp`, `FloatingPoint.exists_not_isBinaryFloat_sub_nat_of_lt`.
- `FloatingPoint.isBinaryFloat_one_add_abs_of_pred`, `FloatingPoint.isBinaryFloat_one_sub_abs_of_pred`, `FloatingPoint.rnBinade_one_add_abs_eq_of_pred`, `FloatingPoint.rnBinade_one_sub_abs_eq_of_pred`, `FloatingPoint.exists_isBinaryFloat_one_add_not_isBinaryFloat`.

**Literature-linked results**

- *theorem, exact match* — General radix-β Sterbenz exact cancellation theorem with sharpness outside the factor-of-2 window, plus exact integer-shift and reduced-precision binary subtraction. (7 declarations; Muller, Brunie, de Dinechin et al. 2018; Muller, Brisebarre, de Dinechin et al. 2010; Knuth 1981)

**Sources**: [Muller, Brunie, de Dinechin et al. 2018](https://doi.org/10.1007/978-3-319-76526-6), *Handbook of Floating-Point Arithmetic*; [Knuth 1981](https://openalex.org/W3021014091), *The Art of Computer Programming, Volume 2: Seminumerical Algorithms*; [Overton 2001](https://doi.org/10.1137/1.9780898718072), *Numerical Computing with IEEE Floating Point Arithmetic*; [Muller 2005](https://openalex.org/W174799390), *On the definition of ulp(x)*; [Muller, Brisebarre, de Dinechin et al. 2010](https://doi.org/10.1007/978-0-8176-4705-6), *Handbook of Floating-Point Arithmetic*


### IEEE-754 Extended Floating-Point Arithmetic, Safe Ranges, and Rounding Regimes

`PaperLib.NumericalAnalysis.FloatingPoint.ExtendedFloat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/ExtendedFloat.lean) · 130 public theorems · 15 definitions · 1,029 lines

This module extends `PaperLib.NumericalAnalysis.FloatingPoint.IEEEFormat` (`BinaryFormat`, `IsFiniteBinaryFloat`, `smallestNormal`, `smallestSubnormal`, `largestFinite`, `binary32Format`, `binary64Format`) with overflow thresholds, safe-scaling ranges, extended floating-point values (`ExtFloat` with finite reals, signed infinities, and `nan`), format-aware round-to-nearest ties-to-even (`rnFormat`), and IEEE-754 extended arithmetic (`extAdd`, `extSub`, `extMul`, `extDiv`).

**Main declarations**

- `FloatingPoint.invSmallestNormal`, `FloatingPoint.overflowThreshold`, `FloatingPoint.inSafeRange`, `FloatingPoint.inSafeRange_inv_iff`, `FloatingPoint.smallestNormal_binary32`, `FloatingPoint.invSmallestNormal_binary32`, `FloatingPoint.smallestSubnormal_binary32`, `FloatingPoint.largestFinite_binary32`, `FloatingPoint.overflowThreshold_binary32`, and their `binary64Format` counterparts.
- `FloatingPoint.isFiniteBinaryFloat_abs_iff`, `FloatingPoint.isBinaryFloat_mul_zpow_two`, `FloatingPoint.isFiniteBinaryFloat_mul_zpow_two_of_bounds`, `FloatingPoint.rnBinade_one_sub_eq_one_of_le`.
- `FloatingPoint.ExtFloat`, `FloatingPoint.ExtFloat.isFinite`, `FloatingPoint.ExtFloat.isInf`, `FloatingPoint.ExtFloat.isNaN`, `FloatingPoint.ExtFloat.toReal`, `FloatingPoint.ExtFloat.extNeg`, `FloatingPoint.ExtFloat.extAbs`.
- `FloatingPoint.rnFormat`, `FloatingPoint.extAdd`, `FloatingPoint.extSub`, `FloatingPoint.extMul`, `FloatingPoint.extDiv`.
- `FloatingPoint.rnFormat_eq_zero_of_abs_lt_half_smallestSubnormal`, `FloatingPoint.rnFormat_eq_inf_of_overflowThreshold_le`, `FloatingPoint.rnFormat_eq_finite_rnBinade`, `FloatingPoint.rnFormat_normal_abs_le_largestFinite`, `FloatingPoint.isFiniteBinaryFloat_of_rnFormat_eq_finite`, `FloatingPoint.rnFormat_eq_finite_self_iff`, `FloatingPoint.isFloatRound_rnFormat_normal`, `FloatingPoint.rnFormat_mul_zpow_two_exact`, `FloatingPoint.exists_rnFormat_regimes_witnesses`.

**Literature-linked results**

- *theorem, exact match* — Exact underflow, subnormal, normal, and overflow regimes of IEEE-754 format-aware round-to-nearest-even arithmetic. (8 declarations; IEEE Computer Society 2019; Muller, Brunie, de Dinechin et al. 2018; Overton 2001)

**Sources**: [Muller, Brunie, de Dinechin et al. 2018](https://doi.org/10.1007/978-3-319-76526-6), *Handbook of Floating-Point Arithmetic*; [Overton 2001](https://doi.org/10.1137/1.9780898718072), *Numerical Computing with IEEE Floating Point Arithmetic*; [IEEE Computer Society 2008](https://doi.org/10.1109/ieeestd.2008.4610935), *IEEE Standard for Floating-Point Arithmetic*; [IEEE Computer Society 2019](https://doi.org/10.1109/ieeestd.2019.8766229), *IEEE Standard for Floating-Point Arithmetic*


### Dyadic Midpoint Exclusion and Faithful Rounding

`PaperLib.NumericalAnalysis.FloatingPoint.Faithful` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/Faithful.lean) · 14 public theorems · 2 definitions · 572 lines

This module develops dyadic midpoint exclusion for square roots and reciprocal square roots of radix-2 precision-`p` floating-point numbers, together with the faithful rounding predicate `FloatingPoint.IsFaithfulRound` and its perturbed round-to-nearest criterion.

**Main declarations**

- `FloatingPoint.IsBinaryMidpoint`, `FloatingPoint.isBinaryMidpoint_def`, `FloatingPoint.isBinaryMidpoint_iff`, `FloatingPoint.not_isBinaryMidpoint_sqrt_of_isBinaryFloat`, `FloatingPoint.not_isBinaryMidpoint_inv_sqrt_of_isBinaryFloat`, `FloatingPoint.exists_isBinaryMidpoint`.
- `FloatingPoint.IsFaithfulRound`, `FloatingPoint.isFaithfulRound_def`, `FloatingPoint.isFaithfulRound_iff`, `FloatingPoint.isFaithfulRound_iff_of_not_isBinaryFloat`, `FloatingPoint.isFaithfulRound_rnBinade`, `FloatingPoint.IsFaithfulRound.eq_of_isBinaryFloat`, `FloatingPoint.IsFaithfulRound.abs_sub_lt_ulp`, `FloatingPoint.isFaithfulRound_rnBinade_of_dist_lt_half_ulp`, `FloatingPoint.exists_isFaithfulRound`, `FloatingPoint.exists_not_isFaithfulRound`.

**Literature-linked results**

- *theorem, exact match* — Impossibility of binary midpoints for √x and 1/√x (Muller et al., Theorem 4.20) and strict 1-ULP and perturbed round-to-nearest characterizations of faithful rounding. (6 declarations; Muller, Brunie, de Dinechin et al. 2018; Rump, Ogita & Oishi 2008; Markstein 2000)

**Sources**: [Muller, Brunie, de Dinechin et al. 2018](https://doi.org/10.1007/978-3-319-76526-6), *Handbook of Floating-Point Arithmetic*; [Muller, Brisebarre, de Dinechin et al. 2010](https://doi.org/10.1007/978-0-8176-4705-6), *Handbook of Floating-Point Arithmetic*; [Rump, Ogita & Oishi 2008](https://doi.org/10.1137/050645671), *Accurate Floating-Point Summation Part I: Faithful Rounding*; [Rump, Ogita & Oishi 2008](https://doi.org/10.1137/07068816x), *Accurate Floating-Point Summation Part II: Sign, K-Fold Faithful and Rounding to Nearest*; [Markstein 2000](https://openalex.org/W1594496874), *IA-64 and Elementary Functions: Speed and Precision*


### Two's Complement Integer Arithmetic and Radix-$2^t$ Fixed-Point Slicing

`PaperLib.NumericalAnalysis.FloatingPoint.FixedPointSlicing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/FixedPointSlicing.lean) · 78 public theorems · 3 definitions · 838 lines

This module develops two's complement and symmetric signed integer range predicates with sharp bit-width bounds for sums, products, inner products, and integer matrix products, together with extension lemmas for truncation toward zero (`PaperLib.Real.truncZero`, from `PaperLib.Analysis.LocallyConvex.AlexiewiczNorm.Basic`), recursive radix-$2^t$ fixed-point slicing (`PaperLib.FloatingPoint.fixedPointSlice`), telescoping and closed-form slice difference formulas, magnitude and remainder bounds, dyadic/binary-float exactness characterizations, and the outer-product Hadamard identity for two-sided diagonal matrix scaling (`PaperLib.Matrix.diagonal_mul_mul_diagonal`).

**Main declarations**

- `PaperLib.FloatingPoint.IsTwosComplement`, `PaperLib.FloatingPoint.IsSymSignedInt`, `PaperLib.FloatingPoint.IsSymSignedInt.isTwosComplement`, `PaperLib.FloatingPoint.neg_pow_two_isTwosComplement`, `PaperLib.FloatingPoint.neg_pow_two_not_isSymSignedInt`, `PaperLib.FloatingPoint.IsTwosComplement.add`, `PaperLib.FloatingPoint.IsTwosComplement.mul`, `PaperLib.FloatingPoint.IsTwosComplement.mul_iff`, `PaperLib.FloatingPoint.IsSymSignedInt.abs_mul_le`, `PaperLib.FloatingPoint.IsSymSignedInt.mul`, `PaperLib.FloatingPoint.abs_sum_mul_le_of_isSymSignedInt`, `PaperLib.FloatingPoint.isSymSignedInt_sum_mul_of_le`, `PaperLib.FloatingPoint.card_mul_sq_pow_sub_one_le_pow_clog`, `PaperLib.FloatingPoint.isSymSignedInt_sum_mul_clog`, `PaperLib.FloatingPoint.abs_matMul_le_of_isSymSignedInt`, `PaperLib.FloatingPoint.isSymSignedInt_matMul_clog`.
- `PaperLib.Real.truncZero_of_nonpos_eq_ceil`, `PaperLib.Real.truncZero_of_neg_eq_ceil`, `PaperLib.Real.truncZero_nonneg`, `PaperLib.Real.truncZero_nonpos`, `PaperLib.Real.sub_truncZero_lt_one`, `PaperLib.Real.neg_one_lt_sub_truncZero`, `PaperLib.Real.abs_truncZero_le_abs`, `PaperLib.Real.truncZero_eq_zero_iff`, `PaperLib.Real.truncZero_eq_self_iff`, `PaperLib.Real.truncZero_pow_two_mul_sub_truncZero`.
- `PaperLib.FloatingPoint.fixedPointSlice`, `PaperLib.FloatingPoint.fixedPointSlice_succ`, `PaperLib.FloatingPoint.fixedPointSlice_succ_Icc`, `PaperLib.FloatingPoint.sum_fixedPointSlice_eq_truncZero`, `PaperLib.FloatingPoint.sum_fixedPointSlice_eq_truncZero_of_abs_lt_one`, `PaperLib.FloatingPoint.fixedPointSlice_eq_truncZero_sub`, `PaperLib.FloatingPoint.fixedPointSlice_eq_truncZero_sub_of_abs_lt_one`, `PaperLib.FloatingPoint.fixedPointSlice_neg`, `PaperLib.FloatingPoint.sum_abs_fixedPointSlice_eq_abs_sum`, `PaperLib.FloatingPoint.abs_sum_fixedPointSlice_le_abs`, `PaperLib.FloatingPoint.isSymSignedInt_fixedPointSlice_of_abs_lt_one`, `PaperLib.FloatingPoint.isSymSignedInt_fixedPointSlice_of_two_le`, `PaperLib.FloatingPoint.abs_sub_sum_fixedPointSlice_lt`, `PaperLib.FloatingPoint.abs_sum_fixedPointSlice_Icc_le_abs`, `PaperLib.FloatingPoint.abs_sum_fixedPointSlice_Icc_lt_of_abs_lt_one`, `PaperLib.FloatingPoint.sum_fixedPointSlice_eq_self_iff`, `PaperLib.FloatingPoint.sum_fixedPointSlice_eq_self_of_eq_intCast_mul_zpow_neg`, `PaperLib.FloatingPoint.sum_fixedPointSlice_eq_self_of_isBinaryFloat`.
- `PaperLib.Matrix.diagonal_mul_mul_diagonal`, `PaperLib.Matrix.entryAbs_hadamard`, `PaperLib.Matrix.entryAbs_vecMulVec`, `PaperLib.Matrix.entryAbs_diagonal`, `PaperLib.Matrix.entryAbs_diagonal_mul_mul_diagonal`.

**Literature-linked results**

- *theorem, exact match* — Signed integer bit-width bounds, remainder decay, and exact finite-slice representation of binary floating-point numbers. (7 declarations; Ozaki, Ogita, Oishi & Rump 2012; Brent & Zimmermann 2010)

**Sources**: [Brent & Zimmermann 2010](https://doi.org/10.1017/cbo9780511921698), *Modern Computer Arithmetic*; [Muller, Brunie, de Dinechin et al. 2018](https://doi.org/10.1007/978-3-319-76526-6), *Handbook of Floating-Point Arithmetic*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Ozaki, Ogita, Oishi & Rump 2012](https://doi.org/10.1007/s11075-011-9478-1), *Error-free transformations of matrix multiplication by using fast routines of matrix multiplication and its applications*


### IEEE-754 Fused Multiply-Add, Error-Free Multiplication, and Kahan's `ab - cd` Algorithm

`PaperLib.NumericalAnalysis.FloatingPoint.Fma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/Fma.lean) · 30 public theorems · 2 definitions · 884 lines

This module develops IEEE-754 fused multiply-add (FMA) arithmetic on the radix-2 precision-$p$ floating-point grid, the Boldo–Muller / Dekker error-free transformation of floating-point multiplication (`TwoProd` via FMA), and Kahan's FMA algorithm for accurate evaluation of $a b - c d$ with sharp ULP and relative error bounds and worst-case attainment (Jeannerod, Louvet, and Muller 2013):

1. **IEEE-754 fused multiply-add (`fmaBinade`)**: single-rounding evaluation $\mathrm{rn}_p(a b + c)$, symmetry and zero-input `@[simp, grind =]` rules, grid membership, half-ULP and `IsFloatRound` error bounds, and exactness on `IsBinaryFloat p`.
2. **Error-free transformation of multiplication (`TwoProd` via FMA)**: for $p \ge 1$ and $a, b \in \mathbb{F}_p$, the rounding residual $a b - \mathrm{rn}_p(a b)$ lies in $\mathbb{F}_p$ (`isBinaryFloat_mul_sub_rnBinade`, `isBinaryFloat_mul_add_rnBinade_neg`), so a single FMA recovers it without error (`fmaBinade_mul_sub_rnBinade_eq`, `fmaBinade_mul_add_rnBinade_neg_eq`, `rnBinade_mul_add_fmaBinade_eq`).
3. **Kahan's `ab - cd` algorithm (`kahanAbMinusCd`)**: given $w = \mathrm{rn}_p(-c d)$, computes $\mathrm{rn}_p(\mathrm{fma}_p(a, b, w) - \mathrm{fma}_p(c, d, w))$, with operand-swap and sign symmetries and exact cancellation when $a b = c d$.
4. **Jeannerod–Louvet–Muller error bounds and attainment**: for $p \ge 2$ and $a, b, c, d \in \mathbb{F}_p$, the absolute error of `kahanAbMinusCd` is at most $\frac{3}{2}\,\mathrm{ulp}_p(a b - c d)$ (`abs_kahanAbMinusCd_sub_le_three_halves_ulp`) and at most $2 u_p |a b - c d|$ (`abs_kahanAbMinusCd_sub_le_two_mul_unitRoundoff`), and for every $p \ge 3$ the $\frac{3}{2}\,\mathrm{ulp}_p$ bound is attained with equality on explicit inputs in $\mathbb{F}_p$ (`exists_kahanAbMinusCd_err_eq_three_halves_ulp`).

**Main declarations**

- `FloatingPoint.fmaBinade`, `FloatingPoint.fmaBinade_def`, `FloatingPoint.fmaBinade_comm`, `FloatingPoint.fmaBinade_neg`, `FloatingPoint.fmaBinade_neg_right`, `FloatingPoint.fmaBinade_zero_left`, `FloatingPoint.fmaBinade_zero_right`, `FloatingPoint.fmaBinade_add_zero`, `FloatingPoint.isBinaryFloat_fmaBinade`, `FloatingPoint.abs_fmaBinade_sub_le_half_ulp`, `FloatingPoint.isFloatRound_fmaBinade`, `FloatingPoint.fmaBinade_eq_self_of_isBinaryFloat`, `FloatingPoint.fmaBinade_eq_self_iff`.
- `FloatingPoint.isBinaryFloat_mul_sub_rnBinade`, `FloatingPoint.isBinaryFloat_mul_add_rnBinade_neg`, `FloatingPoint.fmaBinade_mul_sub_rnBinade_eq`, `FloatingPoint.fmaBinade_mul_add_rnBinade_neg_eq`, `FloatingPoint.rnBinade_mul_add_fmaBinade_eq`.
- `FloatingPoint.kahanAbMinusCd`, `FloatingPoint.kahanAbMinusCd_def`, `FloatingPoint.isBinaryFloat_kahanAbMinusCd`, `FloatingPoint.kahanAbMinusCd_swap_left`, `FloatingPoint.kahanAbMinusCd_swap_right`, `FloatingPoint.kahanAbMinusCd_neg`, `FloatingPoint.kahanAbMinusCd_eq_zero_of_mul_eq`.
- `FloatingPoint.fma_exact_or_abs_le_of_binadeExponent_ge`, `FloatingPoint.abs_kahanAbMinusCd_sub_le_three_halves_ulp`, `FloatingPoint.abs_kahanAbMinusCd_sub_le_two_mul_unitRoundoff`, `FloatingPoint.exists_kahanAbMinusCd_err_eq_three_halves_ulp`, `FloatingPoint.exists_kahanAbMinusCd_err_eq_three_halves_ulp_binary16`, `FloatingPoint.exists_kahanAbMinusCd_err_eq_three_halves_ulp_binary32`, `FloatingPoint.exists_kahanAbMinusCd_err_eq_three_halves_ulp_binary64`.

**Literature-linked results**

- *theorem, exact match* — Exact TwoProdFMA error cancellation and Jeannerod–Louvet–Muller's sharp 1.5-ULP and 2u bounds with worst-case attainment for Kahan's ab - cd algorithm. (7 declarations; Jeannerod, Louvet & Muller 2013; Boldo & Muller 2011; Muller, Brunie, de Dinechin et al. 2018)

**Sources**: [Muller, Brunie, de Dinechin et al. 2018](https://doi.org/10.1007/978-3-319-76526-6), *Handbook of Floating-Point Arithmetic*; [Overton 2001](https://doi.org/10.1137/1.9780898718072), *Numerical Computing with IEEE Floating Point Arithmetic*; [IEEE Computer Society 2008](https://doi.org/10.1109/ieeestd.2008.4610935), *IEEE Standard for Floating-Point Arithmetic*; [Jeannerod, Louvet & Muller 2013](https://doi.org/10.1090/s0025-5718-2013-02679-8), *Further analysis of Kahan's algorithm for the accurate computation of 2 × 2 determinants*; [Boldo & Muller 2011](https://doi.org/10.1109/tc.2010.139), *Exact and Approximated Error of the FMA*


### Higham Gamma Bounds and Square-Root Perturbation Estimates

`PaperLib.NumericalAnalysis.FloatingPoint.Gamma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/Gamma.lean) · 40 public theorems · 4 definitions · 711 lines

Flags: 1 formalization caveat

This module extends the floating-point rounding-error framework in `PaperLib.NumericalAnalysis.FloatingPoint.Basic` with Higham's error constant $\gamma_x = x u / (1 - x u)$, signed relative-error product predicates `IsThetaProd`, Higham's Lemma 3.1 product bound, composition rules for $\gamma_x$, and exact square-root perturbation identities and bounds following Pereira–Lotfi–Langou (2022) and Higham (2002).

**Main declarations**

- `FloatingPoint.highamGamma`, `FloatingPoint.highamGamma_def`, `FloatingPoint.highamGamma_zero`, `FloatingPoint.highamGamma_nonneg`, `FloatingPoint.highamGamma_pos`, `FloatingPoint.highamGamma_mono`, `FloatingPoint.highamGamma_add_le`.
- `FloatingPoint.IsThetaProd`, `FloatingPoint.isThetaProd_def`, `FloatingPoint.isThetaProd_iff`, `FloatingPoint.isThetaProd_zero`, `FloatingPoint.isThetaProd_of_abs_le`, `FloatingPoint.isThetaProd_inv_of_abs_le`, `FloatingPoint.IsThetaProd.mul`, `FloatingPoint.IsThetaProd.div`, `FloatingPoint.IsThetaProd.inv`, `FloatingPoint.IsThetaProd.abs_le_highamGamma` (Higham Lemma 3.1).
- `FloatingPoint.sqrtGammaPlusAlpha`, `FloatingPoint.sqrtGammaPlusAlpha_mem_Ioo`, `FloatingPoint.sqrt_one_add_highamGamma`: exact identity $\sqrt{1 + \gamma_x} = 1 + \gamma_{\bar{\alpha}(x) x}$ with $\bar{\alpha}(x) \in (1/2, 1)$.
- `FloatingPoint.sqrtGammaMinusAlpha`, `FloatingPoint.sqrtGammaMinusAlpha_mem_Ioo`, `FloatingPoint.sqrt_one_sub_highamGamma`: exact identity $\sqrt{1 - \gamma_x} = 1 - \gamma_{\alpha(x) x}$ with $\alpha(x) \in (1/2, 1)$.
- `FloatingPoint.sqrtGammaPlusAlpha_le_sqrtGammaMinusAlpha`, `FloatingPoint.abs_sqrt_one_add_sub_one_le_highamGamma`, `FloatingPoint.abs_sqrt_one_add_sub_one_le_highamGamma_half_succ`, `FloatingPoint.abs_sqrt_one_add_sub_one_le_highamGamma_of_abs_le`: sharp and integer-index square-root rounding-error bounds for $\sqrt{1 + \theta_n}$.

**Literature-linked results**

- *theorem, exact match* — Composition rules for Higham's γ_x calculus and exact two-sided square-root perturbation bounds |√(1 + θ) - 1| ≤ γ_{x/2}(u). (8 declarations; Higham 2002)

**Sources**: [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Wilkinson 2023](https://doi.org/10.1137/1.9781611977523), *Rounding Errors in Algebraic Processes*


### Higham $\gamma_m$ Error Factors, Floating-Point Matrix Sums, and Frobenius Condition Numbers

`PaperLib.NumericalAnalysis.FloatingPoint.GammaFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/GammaFactor.lean) · 22 public theorems · 3 definitions · 412 lines

This module develops Higham's cumulative relative-error factor $\gamma_m(u) = m u / (1 - m u)$, left-to-right floating-point matrix summation, Frobenius-norm rounding error bounds for matrix sums and products, and two-sided comparisons between the Euclidean spectral and Frobenius condition numbers. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `FloatingPoint.gammaFactor`: Higham's cumulative relative-error factor $\gamma_m(u) = m u / (1 - m u)$.
- `FloatingPoint.flMatSum`: entrywise left-to-right floating-point sum of a finite matrix family.
- `Matrix.frobeniusCondNumber`: Frobenius condition number $\kappa_F(A) = \|A\|_F \|A^{-1}\|_F$.

**Main results**

- `FloatingPoint.gammaFactor_zero_left`, `FloatingPoint.gammaFactor_zero_right`, `FloatingPoint.gammaFactor_nonneg`, `FloatingPoint.gammaFactor_pos`, `FloatingPoint.gammaFactor_mono_left`, `FloatingPoint.gammaFactor_mono_right`, `FloatingPoint.one_add_pow_sub_one_le_gammaFactor`, `FloatingPoint.gammaFactor_add_gammaFactor_add_mul_le`: algebraic properties, monotonicity, exponential bound $(1 + u)^m - 1 \le \gamma_m(u)$, and sub-composition inequality.
- `FloatingPoint.entryAbs_sum_sub_flMatSum_le`, `FloatingPoint.frobenius_sum_sub_flMatSum_le`, `FloatingPoint.frobenius_mul_sub_flMatMul_le`: entrywise and Frobenius-norm forward rounding-error bounds for floating-point matrix summation and multiplication.
- `Matrix.frobeniusCondNumber_nonneg`, `Matrix.frobeniusCondNumber_zero`, `Matrix.frobeniusCondNumber_eq_zero_of_det_eq_zero`, `Matrix.frobeniusCondNumber_inv`, `Matrix.l2CondNumber_le_frobeniusCondNumber`, `Matrix.frobeniusCondNumber_le_natCast_mul_l2CondNumber`: basic identities and two-sided comparison $\kappa_2(A) \le \kappa_F(A) \le n\,\kappa_2(A)$.

**Literature-linked results**

- *theorem, exact match* — Exponential and sub-composition bounds for gamma_m(u), Frobenius-norm forward error bounds for floating-point matrix summation and multiplication, and two-sided comparison between spectral and Frobenius condition numbers. (7 declarations; Higham 2002)

**Sources**: [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*


### Higham's $\widetilde{\gamma}_n$ Constants, Spectral Matrix-Multiplication Bounds, and FP8 Formats

`PaperLib.NumericalAnalysis.FloatingPoint.HighamGamma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/HighamGamma.lean) · 37 public theorems · 7 definitions · 603 lines

Flags: 1 formalization caveat

This module extends `PaperLib.NumericalAnalysis.FloatingPoint.BlockedDot`, `PaperLib.NumericalAnalysis.FloatingPoint.ErrorConstant`, and `PaperLib.NumericalAnalysis.FloatingPoint.MatrixError` with Higham's scaled rounding-error constants, Euclidean spectral-norm forward error bounds for matrix multiplication, and 8-bit FP8 low-precision format constants:

1. **Higham's scaled $\widetilde{\gamma}_n$ constant** (`highamTildeGamma`): bridge to `gammaReal` and `gammaConst` (`highamTildeGamma_eq_gammaReal`, `highamTildeGamma_one`), positivity, monotonicity in the constant factor and dimension, first-order lower bound, scaling absorption $c\,\gamma_n(u) \le \widetilde{\gamma}_n^{(c)}(u)$ for $c \ge 1$ (`mul_gammaConst_le_highamTildeGamma`), and sign-flip breakdown above the pole $c n u = 1$ (`highamTildeGamma_neg_of_gt_one`).
2. **Forward error bounds for `flMatMul` via `gammaConst` and `highamTildeGamma`**: entrywise matrix multiplication (`entryAbs_mul_sub_flMatMul_le_gammaConst`), squared and unsquared Frobenius trace-norm bounds (`trace_transpose_mul_sub_flMatMul_le_gammaConst_sq`, `sqrt_trace_sub_flMatMul_le_gammaConst`), and Euclidean `Matrix.Norms.L2Operator` spectral-norm bounds (`l2_opNorm_sub_flMatMul_le_gammaConst_frobenius`, `l2_opNorm_sub_flMatMul_le_gammaConst_opNorm`, `l2_opNorm_sub_flMatMul_le_gammaConst_of_orthonormal`, `l2_opNorm_sub_flMatMul_le_gammaConst_of_orthonormal_card_one`, `l2_opNorm_sub_flMatMul_le_highamTildeGamma_of_orthonormal`).
3. **FP8 low-precision constants, precision hierarchy, and `Fin 2` witness**: significand precisions, unit roundoffs, and machine epsilons for FP8 E4M3 ($p = 4$) and FP8 E5M2 ($p = 3$), strict antitonicity of `unitRoundoff` (`unitRoundoff_strictAnti`) and strict ordering from `binary64` through `binary32`, `binary16`, `fp8E4M3`, and `fp8E5M2`, plus a nontrivial `Fin 2 × Fin 2` witness (`exists_flMatMul_highamTildeGamma_witness_fin_two`).

**Main declarations**

- `FloatingPoint.highamTildeGamma`, `FloatingPoint.highamTildeGamma_eq_gammaReal`, `FloatingPoint.highamTildeGamma_one`, `FloatingPoint.highamTildeGamma_nonneg`, `FloatingPoint.highamTildeGamma_pos`, `FloatingPoint.highamTildeGamma_mono_const`, `FloatingPoint.highamTildeGamma_mono_nat`, `FloatingPoint.mul_le_highamTildeGamma`, `FloatingPoint.mul_gammaConst_le_highamTildeGamma`, `FloatingPoint.highamTildeGamma_neg_of_gt_one`.
- `FloatingPoint.entryAbs_mul_sub_flMatMul_le_gammaConst`, `FloatingPoint.trace_transpose_mul_sub_flMatMul_le_gammaConst_sq`, `FloatingPoint.sqrt_trace_sub_flMatMul_le_gammaConst`, `FloatingPoint.l2_opNorm_sub_flMatMul_le_gammaConst_frobenius`, `FloatingPoint.l2_opNorm_sub_flMatMul_le_gammaConst_opNorm`, `FloatingPoint.l2_opNorm_sub_flMatMul_le_gammaConst_of_orthonormal`, `FloatingPoint.l2_opNorm_sub_flMatMul_le_gammaConst_of_orthonormal_card_one`, `FloatingPoint.l2_opNorm_sub_flMatMul_le_highamTildeGamma_of_orthonormal`.
- `FloatingPoint.unitRoundoff_strictAnti`, `FloatingPoint.fp8E4M3Precision`, `FloatingPoint.fp8E4M3UnitRoundoff`, `FloatingPoint.fp8E4M3MachineEps`, `FloatingPoint.fp8E5M2Precision`, `FloatingPoint.fp8E5M2UnitRoundoff`, `FloatingPoint.fp8E5M2MachineEps`, `FloatingPoint.binary64UnitRoundoff_lt_binary32UnitRoundoff`, `FloatingPoint.binary32UnitRoundoff_lt_binary16UnitRoundoff`, `FloatingPoint.binary16UnitRoundoff_lt_fp8E4M3UnitRoundoff`, `FloatingPoint.fp8E4M3UnitRoundoff_lt_fp8E5M2UnitRoundoff`, `FloatingPoint.exists_flMatMul_highamTildeGamma_witness_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Spectral-norm matrix multiplication forward error bounds (including orthonormal factor tightening) and strict precision hierarchy from binary64 down to FP8 E5M2. (8 declarations; Higham 2002; Higham & Mary 2019; Higham & Mary 2022; Micikevicius, Stosic, Burgess et al. 2022)

**Sources**: [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Higham & Mary 2019](https://doi.org/10.1137/18m1226312), *A New Approach to Probabilistic Rounding Error Analysis*; [Higham & Pranesh 2019](https://doi.org/10.1137/19m1251308), *Simulating Low Precision Floating-Point Arithmetic*; [Micikevicius, Stosic, Burgess et al. 2022](https://doi.org/10.48550/arxiv.2209.05433), *FP8 Formats for Deep Learning*; [Higham & Mary 2022](https://doi.org/10.1017/s0962492922000022), *Mixed precision algorithms in numerical linear algebra*


### Bit-Level IEEE-754 Unsigned Integer Encoding, Field Extraction, and Exponent Arithmetic

`PaperLib.NumericalAnalysis.FloatingPoint.IEEEBitEncoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/IEEEBitEncoding.lean) · 28 public theorems · 6 definitions · 585 lines

Bit-level unsigned integer packing (`ieee754Bits`), field extraction (`ieee754SignBit`, `ieee754ExpField`, `ieee754FracField`, `ieee754MaskExp`), real-value decoding (`ieee754Value`), finite-float realization (`exists_ieee754Bits_of_isFiniteBinaryFloat`), and exponent-field increment arithmetic (`ieee754MaskExp_add_mul_exp_lsb`, `ieee754MaskExp_add_exp_lsb`, `ieee754MaskExp_add_two_pow_prec`, `ieee754Value_maskExp_add_mul_exp_lsb`, `ieee754Value_maskExp_add_exp_lsb`, `ieee754Value_maskExp_add_two_pow_prec`) for IEEE-754 binary interchange formats (`BinaryFormat`).

**Public declarations** (extracted from source; the module docstring lists none)

`ieee754Bits`, `ieee754Bits_def`, `ieee754SignBit`, `ieee754SignBit_def`, `ieee754ExpField`, `ieee754ExpField_def`, `ieee754FracField`, `ieee754FracField_def`, `ieee754MaskExp`, `ieee754MaskExp_def`, `ieee754ExpField_lt`, `ieee754FracField_lt`, `ieee754SignBit_lt_two`, `ieee754Bits_decompose`, `ieee754Bits_lt_two_pow`, `ieee754FracField_bits`, `ieee754ExpField_bits`, `ieee754SignBit_bits`, `ieee754MaskExp_bits`, `ieee754Value`, `ieee754Value_def`, `ieee754Value_of_expField_eq_zero`, `ieee754Value_of_normal_expField`, `ieee754Value_of_expField_eq_allOnes`, `isFiniteBinaryFloat_ieee754Value`, `exists_ieee754Bits_of_isFiniteBinaryFloat`, `ieee754MaskExp_add_mul_exp_lsb`, `ieee754MaskExp_add_exp_lsb`, `ieee754MaskExp_add_two_pow_prec`, `normal_expField_of_smallestNormal_le`, `binadeExponent_ieee754Value_of_normal`, `ieee754Value_maskExp_add_exp_lsb`, `ieee754Value_maskExp_add_two_pow_prec`, `ieee754ExpField_maskExp_add_exp_lsb_of_maxNormal`

**Literature-linked results**

- *theorem, exact match* — Bijective bit-field decomposition of finite IEEE-754 floats and bit-level exponent increment scaling laws. (8 declarations; IEEE Computer Society 2019; Muller, Brunie, de Dinechin et al. 2018)

**Sources**: [Muller, Brunie, de Dinechin et al. 2018](https://doi.org/10.1007/978-3-319-76526-6), *Handbook of Floating-Point Arithmetic*; [Overton 2001](https://doi.org/10.1137/1.9780898718072), *Numerical Computing with IEEE Floating Point Arithmetic*; [IEEE Computer Society 2008](https://doi.org/10.1109/ieeestd.2008.4610935), *IEEE Standard for Floating-Point Arithmetic*; [IEEE Computer Society 2019](https://doi.org/10.1109/ieeestd.2019.8766229), *IEEE Standard for Floating-Point Arithmetic*


### IEEE-754 Binary Interchange Formats, Normal/Subnormal Ranges, and Concrete Constants

`PaperLib.NumericalAnalysis.FloatingPoint.IEEEFormat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/IEEEFormat.lean) · 62 public theorems · 13 definitions · 954 lines

This module formalizes finite IEEE-754 binary floating-point interchange formats parameterized by exponent width `expBits` and trailing significand width `fracBits` (IEEE Std 754-2019, Section 3.4), connecting them to the unbounded binade grid `FloatingPoint.IsBinaryFloat` and round-to-nearest-even map `FloatingPoint.rnBinade` from `PaperLib.NumericalAnalysis.FloatingPoint.Binade`:

1. **Format parameters (`BinaryFormat`)**: precision `p = fracBits + 1`, exponent bias `2^(expBits - 1) - 1`, normal exponent range `[minNormalExponent, maxNormalExponent]`, unit roundoff `formatUnitRoundoff`, `smallestNormal`, `smallestSubnormal`, and `largestFinite`.
2. **Finite IEEE-754 value set (`IsFiniteBinaryFloat`)**: zero, normal numbers, and subnormal numbers; embedding into `IsBinaryFloat`, tight range bounds `smallestSubnormal ≤ |x| ≤ largestFinite` on nonzero finite floats, and exact closure of `rnBinade` on the normal-to-finite range.
3. **Standard interchange formats**: concrete definitions and verified decimal enclosures for `binary16Format` (`fp16`), `binary32Format` (`fp32`), and `binary64Format` (`fp64`), plus overflow and non-membership witnesses.

**Main declarations**

- `FloatingPoint.BinaryFormat`, `FloatingPoint.BinaryFormat.precision`, `FloatingPoint.BinaryFormat.exponentBias`, `FloatingPoint.BinaryFormat.maxNormalExponent`, `FloatingPoint.BinaryFormat.minNormalExponent`.
- `FloatingPoint.formatUnitRoundoff`, `FloatingPoint.smallestNormal`, `FloatingPoint.smallestSubnormal`, `FloatingPoint.largestFinite`.
- `FloatingPoint.IsFiniteBinaryFloat`, `FloatingPoint.isBinaryFloat_of_isFiniteBinaryFloat`, `FloatingPoint.abs_le_largestFinite_of_isFiniteBinaryFloat`, `FloatingPoint.smallestSubnormal_le_abs_of_isFiniteBinaryFloat`, `FloatingPoint.isFiniteBinaryFloat_rnBinade_of_bounds`, `FloatingPoint.isFiniteBinaryFloat_rnBinade`.
- `FloatingPoint.binary16Format`, `FloatingPoint.binary32Format`, `FloatingPoint.binary64Format`, and their IEEE-754 parameter and decimal bound theorems.

**Literature-linked results**

- *theorem, exact match* — Finite binary-grid containment, closure of rnBinade within the representable normal range, and concrete IEEE-754 binary16/32/64 threshold bounds. (8 declarations; IEEE Computer Society 2019; Muller, Brunie, de Dinechin et al. 2018; Overton 2001)

**Sources**: [Muller, Brunie, de Dinechin et al. 2018](https://doi.org/10.1007/978-3-319-76526-6), *Handbook of Floating-Point Arithmetic*; [Overton 2001](https://doi.org/10.1137/1.9780898718072), *Numerical Computing with IEEE Floating Point Arithmetic*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [IEEE Computer Society 2008](https://doi.org/10.1109/ieeestd.2008.4610935), *IEEE Standard for Floating-Point Arithmetic*; [IEEE Computer Society 2019](https://doi.org/10.1109/ieeestd.2019.8766229), *IEEE Standard for Floating-Point Arithmetic*


### Determinant Perturbations and Pivoted LU Error Analysis

`PaperLib.NumericalAnalysis.FloatingPoint.LUDetError` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/LUDetError.lean) · 37 public theorems · 14 definitions · 1,148 lines

This module complements `PaperLib.NumericalAnalysis.FloatingPoint.ErrorConstant`, `PaperLib.NumericalAnalysis.FloatingPoint.HighamGamma`, and `PaperLib.NumericalAnalysis.FloatingPoint.TriangularSolve` with signed integer-power product bounds in Higham's $\gamma_n(u) = n u / (1 - n u)$ calculus, componentwise backward and forward error bounds for inner products and matrix-vector products, the Ipsen–Rehman Euclidean operator-norm determinant perturbation bound, and backward/forward error bounds for floating-point Gaussian elimination with partial pivoting (GEPP) and LU determinant evaluation (N. J. Higham, *Accuracy and Stability of Numerical Algorithms*, 2nd ed., SIAM, 2002, Chapters 3, 9, and 14; I. C. F. Ipsen and R. Rehman, *Perturbation bounds for determinants and characteristic polynomials*, SIAM J. Matrix Anal. Appl. 30 (2008), no. 2, 762–776).

**Main declarations**

- **Supplementary $\gamma_n$ calculus**: `FloatingPoint.le_gammaConst`, `FloatingPoint.exists_theta_prod_one_add_zpow`.
- **Inner-product and matrix-vector $\gamma_n$ backward/forward bounds**: `FloatingPoint.exists_backward_flDot`, `FloatingPoint.exists_backward_flMatVec`, `FloatingPoint.abs_mulVec_sub_flMatVec_le_gammaConst`.
- **Ipsen–Rehman Euclidean determinant perturbation bounds**: `Matrix.abs_det_add_sub_det_le_l2OpNorm`, `Matrix.abs_det_add_sub_det_le_mul_l2OpNorm`, `Matrix.exists_ipsenRehman_equality_fin_two`, `Matrix.exists_strict_ipsenRehman_fin_two`.
- **Pivoted floating-point LU factorization and determinant error bounds**: `FloatingPoint.LURoundSchedule`, `FloatingPoint.flProd`, `FloatingPoint.flLUPivot`, `FloatingPoint.flDetLU`, `FloatingPoint.flLUPivot_isUnitLowerTriangular`, `FloatingPoint.flLUPivot_isUpperTriangular`, `FloatingPoint.flLUPivot_backward_le`, `FloatingPoint.luGrowthConst`, `FloatingPoint.flLUPivot_l2OpNorm_entryAbs_mul_le`, `FloatingPoint.exists_theta_flDetLU`, `FloatingPoint.flDetLU_zero`, `FloatingPoint.luDetSmallnessConst`, `FloatingPoint.luDetConst`, `FloatingPoint.abs_flDetLU_sub_det_le`, `FloatingPoint.exists_flDetLU_bound_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Componentwise backward error for inner products and matrix-vector products, sharp Ipsen–Rehman operator-norm determinant perturbation bound, and Wilkinson–Higham backward/forward error bounds for pivoted LU determinants. (8 declarations; Ipsen & Rehman 2008; Higham 2002; Wilkinson 1961)

**Sources**: [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Wilkinson 2023](https://doi.org/10.1137/1.9781611977523), *Rounding Errors in Algebraic Processes*; [Wilkinson 1961](https://doi.org/10.1145/321075.321076), *Error Analysis of Direct Methods of Matrix Inversion*; [Ipsen & Rehman 2008](https://doi.org/10.1137/070704770), *Perturbation Bounds for Determinants and Characteristic Polynomials*


### Logarithmic Quantization and Relative Sector Error Bounds

`PaperLib.NumericalAnalysis.FloatingPoint.LogQuantization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/LogQuantization.lean) · 25 public theorems · 2 definitions · 381 lines

Flags: 1 formalization caveat

Signed logarithmic mid-tread quantization with log-domain step size `ρ`, establishing basic structural properties, exact exponential grid points, idempotence, logarithmic quantization cells, Fu–Xie relative sector error bounds, coordinatewise vector Euclidean bounds, and separation from uniform quantization near zero inside `namespace NumericalAnalysis` under standard Lean axioms:

1. **Scalar logarithmic quantization** (`logQuantize`): `Real.sign x * Real.exp (ρ * ⌊Real.log |x| / ρ + 1 / 2⌋)`, zero fixed point, zero-step collapse to `Real.sign`, odd symmetry, absolute-value and sign preservation, quadrant nonnegativity, and monotonicity for `0 ≤ ρ`.
2. **Exact grid points, idempotence, and logarithmic cells** (`0 < ρ`): fixed points at `±Real.exp (k * ρ)`, idempotence, half-open logarithmic cell characterization `[Real.exp ((k - 1 / 2) * ρ), Real.exp ((k + 1 / 2) * ρ))`, and cell invariance.
3. **Relative sector error bounds & sharpness** (`0 < ρ`): sharp multiplicative interval `(Real.exp (-(ρ / 2)) * x, Real.exp (ρ / 2) * x]` for `0 < x` bridged via `FloatingPoint.uniformQuantize`, global relative error `|logQuantize ρ x - x| ≤ (Real.exp (ρ / 2) - 1) * |x|`, squared relative error bound, `ρ = 0` sharpness witness, and non-tautology witness.
4. **Vector lift & Euclidean norm bound** (`logQuantizeVec`): coordinatewise logarithmic quantization and finite-sum squared `ℓ²` relative error bound.
5. **Separation vs `FloatingPoint.uniformQuantize` near zero**: `FloatingPoint.uniformQuantize Δ x` collapses `[0, Δ / 2)` to `0` (incurring 100% relative error), whereas `logQuantize ρ x` achieves strictly sub-unit relative error `|logQuantize ρ x - x| < |x|` for every `x ≠ 0` whenever `0 < ρ < 2 * Real.log 2`.

**Main declarations**

- `NumericalAnalysis.logQuantize`, `NumericalAnalysis.logQuantize_def`, `NumericalAnalysis.logQuantize_apply`, `NumericalAnalysis.logQuantize_zero`, `NumericalAnalysis.logQuantize_zero_step`, `NumericalAnalysis.logQuantize_neg`, `NumericalAnalysis.logQuantize_abs`, `NumericalAnalysis.abs_logQuantize`, `NumericalAnalysis.sign_logQuantize`, `NumericalAnalysis.mul_logQuantize_nonneg`, `NumericalAnalysis.monotone_logQuantize`.
- `NumericalAnalysis.logQuantize_exp_int_mul`, `NumericalAnalysis.logQuantize_neg_exp_int_mul`, `NumericalAnalysis.logQuantize_idem`, `NumericalAnalysis.logQuantize_pos_eq_iff`, `NumericalAnalysis.logQuantize_eq_of_mem_cell`.
- `NumericalAnalysis.logQuantize_pos_mem_Ioc_mul`, `NumericalAnalysis.abs_logQuantize_sub_le`, `NumericalAnalysis.sq_logQuantize_sub_le`, `NumericalAnalysis.exists_abs_logQuantize_sub_gt_zero_step`, `NumericalAnalysis.exists_logQuantize_ne_self`.
- `NumericalAnalysis.logQuantizeVec`, `NumericalAnalysis.logQuantizeVec_def`, `NumericalAnalysis.logQuantizeVec_apply`, `NumericalAnalysis.sum_sq_logQuantizeVec_sub_le`.
- `NumericalAnalysis.uniformQuantize_small_pos_eq_zero`, `NumericalAnalysis.abs_logQuantize_sub_lt_abs_of_lt`.

**Literature-linked results**

- *theorem, exact match* — Monotonicity, idempotence, exact logarithmic quantization cells, relative sector error bounds, and strict separation from uniform quantization near zero. (7 declarations; Graf & Luschgy 2000)

**Sources**: [Graf & Luschgy 2000](https://doi.org/10.1007/bfb0103945), *Foundations of Quantization for Probability Distributions*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*


### Entrywise Matrix Norms, Complex Matrix Splitting, and Floating-Point Matrix Error Analysis

`PaperLib.NumericalAnalysis.FloatingPoint.MatrixError` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/MatrixError.lean) · 100 public theorems · 18 definitions · 986 lines

Componentwise and normwise forward rounding-error analysis for real and complex matrix operations (following Higham, *Accuracy and Stability of Numerical Algorithms*, Chapter 3):

1. **Entrywise matrix absolute value (`Matrix.entryAbs`)**: subadditivity, submultiplicativity $|A B|_{ik} \le (|A| |B|)_{ik}$, and monotonicity `Matrix.mul_le_mul_of_entry_nonneg` via direct entrywise inequalities (without any orphan `PartialOrder` on `Matrix I J ℝ`).
2. **Real and complex matrix max norms and `Matrix.ofReIm`**: `Matrix.maxNorm`, `Matrix.complexPairMaxNorm`, `Matrix.ofReIm`, and `Matrix.complexMaxNorm` with full algebraic and entrywise APIs.
3. **Floating-point matrix arithmetic (`FloatingPoint`)**: `flMatAdd`, `flMatSub`, `flMatScale`, and `flMatMul` with Higham's bound $|A B - \mathrm{fl}(A B)|_{ij} \le ((1+u)^n-1)(|A||B|)_{ij}$, explicit binomial quadratic remainder, and $O(u^2)$ asymptotic form.
4. **Higham's Gauss complex matrix multiplication (`FloatingPoint`)**: `complexMatMulRe`, `complexMatMulIm`, `GaussMatMulRound` with its `BoundedBy` predicate, `flGaussMatMulRe`/`flGaussMatMulIm`/`flGaussMatMul`, and sharp forward bounds in multiplicative, quadratic-remainder, and $O(u^2)$ forms.

**Public declarations** (extracted from source; the module docstring lists none)

`entryAbs`, `entryAbs_def`, `entryAbs_apply`, `entryAbs_nonneg`, `entryAbs_zero`, `entryAbs_neg`, `entryAbs_smul`, `entryAbs_add_le`, `entryAbs_sub_le`, `entryAbs_eq_zero_iff`, `entryAbs_le_iff`, `entryAbs_mul_le`, `mul_le_mul_of_entry_nonneg`, `maxNorm`, `maxNorm_def`, `maxNorm_nonneg`, `abs_apply_le_maxNorm`, `maxNorm_le_iff`, `maxNorm_zero`, `maxNorm_neg`, `maxNorm_smul`, `maxNorm_add_le`, `maxNorm_eq_zero_iff`, `maxNorm_mono_of_entryAbs_le`, `maxNorm_mul_le`, `complexPairMaxNorm`, `complexPairMaxNorm_def`, `complexPairMaxNorm_le_iff`, `complexPairMaxNorm_nonneg`, `complexPairMaxNorm_zero`, `complexPairMaxNorm_neg`, `complexPairMaxNorm_add_le`, `complexPairMaxNorm_smul`, `complexPairMaxNorm_eq_zero_iff`, `complexPairMaxNorm_mono`, `abs_re_le_complexPairMaxNorm`, `abs_im_le_complexPairMaxNorm`, `ofReIm`, `ofReIm_apply`, `ofReIm_apply_re` …

**Literature-linked results**

- *theorem, exact match* — Submultiplicativity of entrywise absolute values and componentwise/normwise forward error bounds for real and 3M Gauss complex matrix multiplication. (9 declarations; Higham 2002; Brent, Percival & Zimmermann 2007)

**Sources**: [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Wilkinson 2023](https://doi.org/10.1137/1.9781611977523), *Rounding Errors in Algebraic Processes*; [Brent, Percival & Zimmermann 2007](https://doi.org/10.1090/s0025-5718-07-01931-x), *Error bounds on complex floating-point multiplication*


### Mixed-Precision Floating-Point Perturbations, Rounded Square Root, and Nonnegative Dot Products

`PaperLib.NumericalAnalysis.FloatingPoint.MixedPrecision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/MixedPrecision.lean) · 37 public theorems · 4 definitions · 664 lines

This module develops reusable mixed-precision floating-point perturbation theory, rounded square root modeling, and two-sided nonnegative summation and self-inner-product enclosures (following Higham, *Accuracy and Stability of Numerical Algorithms*, Chapter 3):

1. **Mixed-precision perturbation constants and predicates** (`etaMixed`, `muMixed`, `IsMixedTheta`): $\eta_{p,q}(u_h, u_\ell) = (1 - u_h)^{-p}(1 - u_\ell)^{-q} - 1$, $\mu_{p,q}(u_h, u_\ell) = p u_h + q u_\ell$, product/inverse closure, $|\theta_{p,q}| \le \eta_{p,q}$, composition law, Bernoulli sandwich, quadratic remainder $\eta_{p,q} - \mu_{p,q} \le \mu_{p,q}^2 / (1 - \mu_{p,q})$, and $O(u^2)$.
2. **Rounded square root and nonnegative dot-product enclosures** (`flSqrt`, `flSum_bounds_of_nonneg`, `flDot_self_bounds`): `IsFloatRound` bridge and $(1 - u)^m \|x\|_2^2 \le \mathrm{fl}(x^{\mathsf{T}} x) \le (1 + u)^m \|x\|_2^2 \le (1 - u)^{-m} \|x\|_2^2$.

**Main declarations**

- `FloatingPoint.etaMixed`, `FloatingPoint.muMixed`, `FloatingPoint.IsMixedTheta`, `FloatingPoint.exists_isMixedTheta_nontrivial`, `FloatingPoint.exists_not_isMixedTheta`.
- `FloatingPoint.etaMixed_nonneg`, `FloatingPoint.etaMixed_mono`, `FloatingPoint.etaMixed_add_mul`, `FloatingPoint.isMixedTheta_zero`, `FloatingPoint.isMixedTheta_mono`, `FloatingPoint.isMixedTheta_mul`, `FloatingPoint.isMixedTheta_inv`, `FloatingPoint.IsMixedTheta.one_add_pos`, `FloatingPoint.IsMixedTheta.abs_le_etaMixed`.
- `FloatingPoint.muMixed_le_etaMixed`, `FloatingPoint.etaMixed_le_div_one_sub_muMixed`, `FloatingPoint.sub_le_etaMixed_sub_muMixed`, `FloatingPoint.etaMixed_sub_muMixed_le`, `FloatingPoint.isBigO_etaMixed_sub_muMixed`.
- `FloatingPoint.flSqrt`, `FloatingPoint.isFloatRound_flSqrt`, `FloatingPoint.flSum_bounds_of_nonneg`, `FloatingPoint.flDot_self_bounds`.

**Literature-linked results**

- *theorem, exact match* — Closure and all-orders vs. first-order asymptotic equivalence of mixed-precision perturbations and two-sided nonnegative dot-product enclosures. (9 declarations; Higham & Mary 2022; Blanchard, Higham, Lopez et al. 2020; Higham 2002)

**Sources**: [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Higham & Mary 2022](https://doi.org/10.1017/s0962492922000022), *Mixed precision algorithms in numerical linear algebra*; [Blanchard, Higham, Lopez et al. 2020](https://doi.org/10.1137/19m1289546), *Mixed Precision Block Fused Multiply-Add: Error Analysis and Application to GPU Tensor Cores*; [Li, Demmel, Bailey et al. 2002](https://doi.org/10.1145/567806.567808), *Design, implementation and testing of extended and mixed precision BLAS*


### Radix-$2^t$ Round-to-Nearest Fixed-Point Slicing

`PaperLib.NumericalAnalysis.FloatingPoint.RoundNearestSlicing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/RoundNearestSlicing.lean) · 27 public theorems · 1 definitions · 484 lines

This module develops recursive radix-$2^t$ round-to-nearest fixed-point slicing (`PaperLib.FloatingPoint.rnFixedPointSlice`), built on ties-to-even rounding (`FloatingPoint.roundEven` from `PaperLib.NumericalAnalysis.FloatingPoint.Binade`) and signed integer range predicates (`PaperLib.FloatingPoint.IsTwosComplement`, `PaperLib.FloatingPoint.IsSymSignedInt`, and `PaperLib.FloatingPoint.fixedPointSlice` from `PaperLib.NumericalAnalysis.FloatingPoint.FixedPointSlicing`).

**Main declarations**

- `PaperLib.FloatingPoint.roundEven_pow_two_mul_one_sub_zpow_succ`, `PaperLib.FloatingPoint.exists_rn_first_slice_overflow_twosComplement`: $t$-bit first-slice overflow of `IsTwosComplement t` at `x = 1 - 2 ^ (-(t + 1))`.
- `PaperLib.FloatingPoint.rnFixedPointSlice` (with `_def`, `_zero`, `_succ`, `_succ_Icc`, `_one`, `_neg`, `_zero_arg`): recursive radix-$2^t$ round-to-nearest slicing with `(t - 1)`-bit first slice.
- `PaperLib.FloatingPoint.sum_rnFixedPointSlice_eq_roundEven`, `PaperLib.FloatingPoint.rnFixedPointSlice_eq_roundEven_sub`: telescoping prefix sum and closed-form slice difference formulas.
- `PaperLib.FloatingPoint.abs_rnFixedPointSlice_le_half_pow_of_abs_le_one`, `PaperLib.FloatingPoint.isSymSignedInt_rnFixedPointSlice_of_abs_le_one`, `PaperLib.FloatingPoint.isTwosComplement_rnFixedPointSlice_of_abs_le_one` (with `_of_abs_lt_one` and `_of_two_le` variants).
- `PaperLib.FloatingPoint.abs_sub_sum_rnFixedPointSlice_le` (with `_of_abs_le_one`, `_of_abs_lt_one`, `_lt_of_fract_ne_half`, `exists_abs_sub_rnFixedPointSlice_one_eq_pow_neg`, and `exists_abs_sub_rnFixedPointSlice_lt_fixedPointSlice`): error bounds and truncation comparison.

**Literature-linked results**

- *theorem, exact match* — Telescoping equivalence with scaled ties-to-even rounding, symmetric bit-width containment, half-ULP approximation accuracy, and strict accuracy improvement over truncation slicing. (5 declarations; Ozaki, Ogita, Oishi & Rump 2012; Muller, Brunie, de Dinechin et al. 2018)

**Sources**: [Muller, Brunie, de Dinechin et al. 2018](https://doi.org/10.1007/978-3-319-76526-6), *Handbook of Floating-Point Arithmetic*; [Brent & Zimmermann 2010](https://doi.org/10.1017/cbo9780511921698), *Modern Computer Arithmetic*; [Ozaki, Ogita, Oishi & Rump 2012](https://doi.org/10.1007/s11075-011-9478-1), *Error-free transformations of matrix multiplication by using fast routines of matrix multiplication and its applications*


### Ties-to-Odd Rounding and Continuous/Discrete Stochastic Rounding

`PaperLib.NumericalAnalysis.FloatingPoint.StochasticRounding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/StochasticRounding.lean) · 43 public theorems · 3 definitions · 761 lines

This module complements `PaperLib.NumericalAnalysis.FloatingPoint.Binade` with ties-to-odd nearest-integer rounding, exact dyadic-grid and Lebesgue-integral unbiasedness of both ties-to-even (`roundEven`) and ties-to-odd (`roundOdd`) rounding, continuous integer and binade stochastic rounding (`stochRoundInt`, `srBinade`), and exact $N$-bit discrete stochastic round-up probabilities on $[0, 1]$.

**Main declarations**

- `FloatingPoint.roundOdd`, `FloatingPoint.roundOdd_neg`, `FloatingPoint.roundOdd_mono`, `FloatingPoint.abs_roundOdd_sub_le_half`, `FloatingPoint.roundOdd_nearest`, `FloatingPoint.roundOdd_add_half_of_odd`, `FloatingPoint.roundOdd_add_half_of_even`, `FloatingPoint.roundEven_add_half_of_odd`, `FloatingPoint.roundEven_add_roundOdd_add_half`, `FloatingPoint.roundEven_mem_Icc_zero_two_pow`, `FloatingPoint.roundOdd_mem_Icc_zero_two_pow`.
- `FloatingPoint.sum_roundEven_dyadic`, `FloatingPoint.sum_roundOdd_dyadic`, `FloatingPoint.sum_roundEven_dyadic_zero_one`, `FloatingPoint.sum_roundEven_dyadic_zero_one_ne`, `FloatingPoint.sum_roundOdd_dyadic_zero_one`, `FloatingPoint.sum_roundOdd_dyadic_zero_one_ne`, `FloatingPoint.integral_Icc_roundEven_scale`, `FloatingPoint.integral_Icc_roundOdd_scale`.
- `FloatingPoint.stochRoundInt`, `FloatingPoint.stochRoundInt_eq_floor_add`, `FloatingPoint.stochRoundInt_intCast`, `FloatingPoint.abs_stochRoundInt_sub_le_one`, `FloatingPoint.integral_Icc_indicator_add_ge_one`, `FloatingPoint.integral_Icc_stochRoundInt`.
- `FloatingPoint.srBinade`, `FloatingPoint.srBinade_mul_zpow_two`, `FloatingPoint.isBinaryFloat_srBinade`, `FloatingPoint.srBinade_eq_self_of_isBinaryFloat`, `FloatingPoint.abs_srBinade_sub_le_ulp`, `FloatingPoint.integral_Icc_srBinade`.
- `FloatingPoint.sum_srff_indicator_eq_floor`, `FloatingPoint.sum_srf_indicator_eq_floor`.

**Literature-linked results**

- *theorem, exact match* — Nearest-integer optimality of roundOdd, exact integral unbiasedness of continuous stochastic rounding on integers and binary grids, and exact N-bit discrete stochastic round-up probabilities. (11 declarations; Boldo & Melquiond 2008; Connolly, Higham & Mary 2021; Croci, Fasi, Higham et al. 2022)

**Sources**: [Muller, Brunie, de Dinechin et al. 2018](https://doi.org/10.1007/978-3-319-76526-6), *Handbook of Floating-Point Arithmetic*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Boldo & Melquiond 2008](https://doi.org/10.1109/tc.2007.70819), *Emulation of a FMA and Correctly Rounded Sums: Proved Algorithms Using Rounding to Odd*; [Connolly, Higham & Mary 2021](https://doi.org/10.1137/20m1334796), *Stochastic Rounding and Its Probabilistic Backward Error Analysis*; [Croci, Fasi, Higham et al. 2022](https://doi.org/10.1098/rsos.211631), *Stochastic rounding: implementation, error analysis and applications*


### Higham Error Constants, Floating-Point Matrix-Vector Residuals, and Triangular Substitution

`PaperLib.NumericalAnalysis.FloatingPoint.TriangularSolve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/TriangularSolve.lean) · 96 public theorems · 14 definitions · 1,265 lines

Flags: 2 formalization caveats

Floating-point error constants, inverse relative rounding, matrix-vector and residual forward error bounds, and backward error analysis for concrete floating-point forward and backward triangular substitution (following Higham, *Accuracy and Stability of Numerical Algorithms*, Chapters 2, 3, 8):

1. **Higham's $\gamma_n$ and $\tilde{\gamma}_n$ error constants (`PaperLib.FloatingPoint`)**: `gammaTilde` and `triGammaConst` with positivity, monotonicity, linear upper bounds for $c n u \le 1/2$, algebraic composition laws, and Higham's signed product/quotient perturbation lemma.
2. **Inverse rounding, division, vector ops, and matrix-vector / residual bounds (`PaperLib.FloatingPoint`, `PaperLib.Matrix`)**: `IsFloatRoundInv`, `flDiv`, `flVecAdd`, `flVecSub`, `flVecCast`, `flMatVec`, and `flResidual` with componentwise, Frobenius, rank-refined spectral, transpose spectral, and Euclidean residual error bounds.
3. **Concrete floating-point triangular substitution and backward error (`PaperLib.FloatingPoint`)**: `flForwardAcc`, `flForwardSub`, `flBackSub` (via `Fin.revPerm`), `flForwardSubDelta`, `flBackSubDelta`, exact zero-roundoff identities, componentwise/Frobenius/spectral backward error theorems, and concrete `Fin 2` witnesses.

**Main declarations**

- `PaperLib.FloatingPoint.gammaTilde`, `PaperLib.FloatingPoint.triGammaConst`, `PaperLib.FloatingPoint.gammaTilde_le_two_mul`, `PaperLib.FloatingPoint.triGammaConst_le_two_mul`, `PaperLib.FloatingPoint.mul_one_add_triGammaConst_le`, `PaperLib.FloatingPoint.one_add_triGammaConst_div_one_sub_le`, `PaperLib.FloatingPoint.abs_prod_signed_one_add_sub_one_le_triGammaConst`, `PaperLib.FloatingPoint.exists_theta_prod_signed_one_add`, `PaperLib.FloatingPoint.one_add_pow_sub_one_le_triGammaConst`.
- `PaperLib.FloatingPoint.IsFloatRoundInv`, `PaperLib.FloatingPoint.IsFloatRoundInv.abs_sub_le`, `PaperLib.FloatingPoint.IsFloatRound.abs_sub_le_div_one_sub`, `PaperLib.FloatingPoint.flDiv`, `PaperLib.FloatingPoint.flVecAdd`, `PaperLib.FloatingPoint.flVecSub`, `PaperLib.FloatingPoint.flVecCast`, `PaperLib.FloatingPoint.norm_sub_add_le_of_isFloatRoundInv`, `PaperLib.FloatingPoint.flMatVec`, `PaperLib.FloatingPoint.abs_mulVec_sub_flMatVec_le`, `PaperLib.FloatingPoint.norm_mulVec_sub_flMatVec_le_frobenius`, `PaperLib.FloatingPoint.norm_mulVec_sub_flMatVec_le_rank`, `PaperLib.FloatingPoint.norm_mulVec_sub_flMatVec_le`, `PaperLib.FloatingPoint.norm_transpose_mulVec_sub_flMatVec_le`, `PaperLib.FloatingPoint.flResidual`, `PaperLib.FloatingPoint.norm_sub_flResidual_le`, `PaperLib.Matrix.frobenius_and_l2_opNorm_le_of_entryAbs_le`.
- `PaperLib.FloatingPoint.flForwardAcc`, `PaperLib.FloatingPoint.flForwardSub`, `PaperLib.FloatingPoint.flForwardSubDelta`, `PaperLib.FloatingPoint.mulVec_flForwardSub_zero_pert`, `PaperLib.FloatingPoint.exists_backwardError_flForwardSub`, `PaperLib.FloatingPoint.exists_backwardError_flForwardSub_transpose`, `PaperLib.FloatingPoint.flBackSub`, `PaperLib.FloatingPoint.flBackSubDelta`, `PaperLib.FloatingPoint.mulVec_flBackSub_zero_pert`, `PaperLib.FloatingPoint.exists_backwardError_flBackSub`, `PaperLib.FloatingPoint.exists_flForwardSub_fin_two_ne_exact`, `PaperLib.FloatingPoint.exists_flBackSub_fin_two_ne_exact`.

**Sources**: [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*


### Uniform Scalar, Affine, Complex, and Vector/Matrix Quantization

`PaperLib.NumericalAnalysis.FloatingPoint.UniformQuantization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FloatingPoint/UniformQuantization.lean) · 78 public theorems · 7 definitions · 628 lines

Flags: 2 formalization caveats

Uniform mid-tread quantization in fixed-step, bit-depth-parameterized, affine range-normalized, complex, Euclidean vector, and matrix Frobenius settings inside `namespace FloatingPoint`:

1. **Scalar quantization** (`uniformQuantize`): `Δ * ⌊x / Δ + 1 / 2⌋`, grid fixed points, idempotence, monotonicity, exact cell membership, signed error interval `(-Δ / 2, Δ / 2]`, half-step bound, midpoint attainment, `IsFloatRound` bridge, and `Δ = 0` sharpness.
2. **Complex quantization** (`uniformQuantizeC`): real/imaginary projection API, idempotence, componentwise bounds, sharp `√2 * (Δ / 2)` norm bound, and diagonal midpoint attainment.
3. **Bit-depth and affine quantization** (`bitQuantStep`, `bitQuantStepPow2`, `affineUniformQuantize`): positivity, antitonicity, range-scaled error bounds, `b`-bit specialization, and `[a, b]` invariance.
4. **Vector and matrix quantization** (`uniformQuantizeVec`, `uniformQuantizeVecC`): exact `ℓ²` bounds and matrix Frobenius entrywise sum-of-squares and norm bounds.
5. **Hardware witnesses**: 8-bit DAC (`1 / 255`) and 12-bit ADC (`1 / 4095`) bounds.

**Main declarations**

- `FloatingPoint.uniformQuantize`, `FloatingPoint.uniformQuantize_def`, `FloatingPoint.uniformQuantize_apply`, `FloatingPoint.uniformQuantize_zero_step`, `FloatingPoint.uniformQuantize_zero`, `FloatingPoint.uniformQuantize_int_mul`, `FloatingPoint.uniformQuantize_idem`, `FloatingPoint.monotone_uniformQuantize`, `FloatingPoint.uniformQuantize_eq_int_mul_iff`, `FloatingPoint.uniformQuantize_sub_mem_Ioc`, `FloatingPoint.abs_uniformQuantize_sub_le`, `FloatingPoint.abs_uniformQuantize_sub_eq_half_step`, `FloatingPoint.isFloatRound_uniformQuantize`, `FloatingPoint.exists_abs_uniformQuantize_zero_step_gt`.
- `FloatingPoint.uniformQuantizeC`, `FloatingPoint.uniformQuantizeC_def`, `FloatingPoint.uniformQuantizeC_re`, `FloatingPoint.uniformQuantizeC_im`, `FloatingPoint.norm_uniformQuantizeC_sub_le`.
- `FloatingPoint.bitQuantStep`, `FloatingPoint.bitQuantStepPow2`, `FloatingPoint.bitQuantStep_pos`, `FloatingPoint.bitQuantStep_anti_bits`, `FloatingPoint.affineUniformQuantize`, `FloatingPoint.abs_affineUniformQuantize_sub_le`, `FloatingPoint.abs_affineUniformQuantize_bitQuantStep_sub_le`, `FloatingPoint.affineUniformQuantize_mem_Icc_of_mem_Icc`.
- `FloatingPoint.uniformQuantizeVec`, `FloatingPoint.uniformQuantizeVecC`, `FloatingPoint.norm_uniformQuantizeVec_sub_le`, `FloatingPoint.norm_uniformQuantizeVecC_sub_le`, `FloatingPoint.sum_sq_uniformQuantize_sub_le`, `FloatingPoint.sum_norm_sq_uniformQuantizeC_sub_le`, `FloatingPoint.frobeniusNorm_map_uniformQuantize_sub_le`, `FloatingPoint.frobeniusNorm_map_uniformQuantizeC_sub_le`.
- `FloatingPoint.bitQuantStep_one_eight`, `FloatingPoint.bitQuantStep_one_twelve`, `FloatingPoint.abs_uniformQuantize_eightBit_sub_le`, `FloatingPoint.abs_uniformQuantize_twelveBit_sub_le`.

**Literature-linked results**

- *theorem, exact match* — Idempotence, monotonicity, exact (-Δ/2, Δ/2] error interval, and sharp Euclidean vector and Frobenius matrix quantization error bounds. (9 declarations; Graf & Luschgy 2000)

**Sources**: [Graf & Luschgy 2000](https://doi.org/10.1007/bfb0103945), *Foundations of Quantization for Probability Distributions*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*


