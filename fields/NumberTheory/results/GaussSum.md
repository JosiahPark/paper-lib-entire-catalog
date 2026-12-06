# Gauss Sum

Area `PaperLib.NumberTheory.GaussSum` of DeepMind's PaperLib: 29 modules, 831 public theorems, 88 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 47 | Generalized Quadratic and Half-Period Gauss Sums, CRT Factorization, and Kronecker Evaluation |
| `CauchyKronecker` | 4 | Cauchy–Kronecker Gauss Sum Reciprocity and Signed Odd Quadratic Gauss Sums |
| `CharacterSumBounds` | 8 | Finite-Field Character Sum Bounds, Quadratic Evaluations, and Cubic Gauss Sums |
| `CotangentSum` | 16 | Eisenstein's Sine–Cotangent Identity and Root-of-Unity Cotangent Product Sums |
| `CubicPrimePower` | 22 | Univariate Cubic Exponential Sums Modulo Primes and Prime Powers |
| `DedekindReciprocity` | 10 | Unified Modular Inversion, Gauss–Dedekind Reciprocity, and Jacobi–Kloosterman Reduction |
| `DedekindSum` | 16 | Classical Dedekind Sums and Dedekind's Reciprocity Law |
| `FourierDedekind` | 30 | Fourier–Dedekind Sums and Beck–Diaz–Robins Three-Variable Positive Denumerants |
| `GeneralQuadratic` | 24 | General-Modulus Linear-Quadratic Gauss Bounds and Quadratic Weyl Sums |
| `HigherDedekindSum` | 60 | Rademacher's $\Phi$-Function, Higher-Dimensional Dedekind Sums, and Zagier's Cotangent Sums |
| `JacobiGaussSum` | 11 | Two-Adic Valuation Decomposition of the Index-2 Jacobi Gauss Sum |
| `JacobiKloosterman` | 35 | Shifted Index-2 Gauss Sums, Dedekind Phases, and Jacobi-Kloosterman Sums |
| `JacobiSum` | 36 | Multiplicative-Character Jacobi Sums, Weil Norms, and Binomial Residue Congruences |
| `JacobsthalSum/Basic` | 20 | Quadratic Polynomial Character Sums, Jacobsthal Sums, and Prime-Power Two-Square Parameters |
| `JacobsthalSum/KatreRajwade` | 15 | Quartic Jacobi Sums and Katre–Rajwade Evaluations of Jacobsthal Sums |
| `LandsbergSchaar` | 3 | Landsberg–Schaar Reciprocity for Half-Period and Generalized Quadratic Gauss Sums |
| `LinearQuadratic` | 45 | Linear-Quadratic Gauss Sums, Quadratic Phase Inversion, and Smooth Weyl Weights |
| `ModulusNorm` | 6 | Modulus and Nonvanishing Criterion for Generalized Quadratic Gauss Sums |
| `ParabolicTrace` | 59 | Orthogonal and Symplectic Parabolic Block Matrices and Trace Sums |
| `QuadraticFiniteField` | 33 | Prime-Power Quadratic Gauss Sums and Quadratic Polynomial Character Sums |
| `QuadraticForm` | 70 | Arbitrary-Rank Quadratic-Form Gauss Sums, Punctured Galois Sums, and Affine-Shift Fiber Counts |
| `QuadraticGalois` | 31 | Galois Action on Cyclotomic Quadratic Gauss Sums |
| `RademacherCocycle` | 10 | Rademacher's Cocycle Law, Dieter's Three-Term Relation, and Dedekind-Sum Equality Criteria |
| `TraceExponentialSum` | 45 | Finite-Field Trace Additive Characters and Polynomial Exponential Sums |
| `TwistedUnitNorm` | 18 | Shifted Nearest-Integer Harmonic Sums and Twisted Unit Gauss Sum Norms |
| `TwistedUnitSum` | 26 | Twisted Unit Gauss Sums and Cotangent Bounds |
| `WeightedGaussSum/Basic` | 56 | Weighted Gauss Sums, Alkan's Identity, Character Orthogonality, and Principal $L$-Values |
| `WeightedGaussSum/PowerTotient` | 20 | Power-Weighted Coprime Residue Sums and Weighted Ramanujan Averages |
| `WeightedGaussSum/TrigSum` | 55 | Power-Weighted Exponential Sums, Cayley Reciprocal-Sine Polynomials, and Trigonometric Sums |

### Generalized Quadratic and Half-Period Gauss Sums, CRT Factorization, and Kronecker Evaluation

`PaperLib.NumberTheory.GaussSum.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaussSum/Basic.lean) · 47 public theorems · 4 definitions · 934 lines

Flags: 2 formalization caveats

This module defines the modular additive exponential `GaussSum.modAddExp`, the odd-integer Gauss fourth-root sign `GaussSum.oddGaussSign`, the generalized quadratic Gauss sum `GaussSum.genQuadGaussSum` with signed integer modulus, and the half-period quadratic Gauss sum `GaussSum.halfPeriodGaussSum`, and establishes their symmetry, scaling, common-divisor reduction, parity vanishing, Chinese Remainder twisted multiplicativity, Kronecker-symbol evaluation at zero linear term, and completion of the square modulo powers of `2`.

**Main declarations**

- `GaussSum.modAddExp`, `GaussSum.oddGaussSign`, `GaussSum.genQuadGaussSum`, `GaussSum.halfPeriodGaussSum`: the modular exponential $e_m(x)$, odd Gauss fourth-root sign $\varepsilon(d)$, generalized quadratic Gauss sum $G(a, b, c)$, and half-period sum $S(A, B, C)$.
- `GaussSum.oddGaussSign_mul_odd`, `GaussSum.oddGaussSign_mul_inv_of_pos_right`, `GaussSum.oddGaussSign_mul_neg`, `GaussSum.oddGaussSign_neg`: reciprocity and reflection laws for $\varepsilon(d)$ on odd integers.
- `GaussSum.genQuadGaussSum_mul_all`, `GaussSum.genQuadGaussSum_eq_zero_of_not_dvd`, `GaussSum.genQuadGaussSum_gcd_reduction`, `GaussSum.genQuadGaussSum_eq_zero_of_four_dvd_of_odd`: common-factor scaling, $\gcd(|a|, |c|)$-reduction, and parity vanishing.
- `GaussSum.genQuadGaussSum_mul_right_nat`, `GaussSum.genQuadGaussSum_mul_right`: Chinese Remainder twisted multiplicativity $G(a, b, c d) = G(a c, b, d)\,G(a d, b, c)$.
- `GaussSum.genQuadGaussSum_zero_linear`, `GaussSum.genQuadGaussSum_two_pow_even_linear`: unified Kronecker-symbol evaluation of $G(a, 0, c)$ and completion of the square modulo $2^k$.

**Sources**: [Berndt, Evans & Williams 1998](https://openalex.org/W1512374421), *Gauss and Jacobi Sums*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*


### Cauchy–Kronecker Gauss Sum Reciprocity and Signed Odd Quadratic Gauss Sums

`PaperLib.NumberTheory.GaussSum.CauchyKronecker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaussSum/CauchyKronecker.lean) · 4 public theorems · 0 definitions · 256 lines

This module derives the Cauchy–Kronecker Gauss sum reciprocity formula (both on $\{1, \dots, d\}$ and $\{0, \dots, d - 1\}$) from half-period Landsberg–Schaar reciprocity `GaussSum.halfPeriodGaussSum_landsberg_schaar` and evaluates the signed odd quadratic Gauss sum $\sum_{l=0}^{n-1} (-e^{\pm \pi i / n})^{l^2} = (\mp i)^{(n-1)/2} \sqrt{n}$.

**Main results**

- `GaussSum.cauchy_kronecker_reciprocity`, `GaussSum.cauchy_kronecker_reciprocity_range`: Cauchy–Kronecker reciprocity for positive integers $c, d > 0$ and $w \in \mathbb{Q}$ satisfying $c d + 2 c w \in 2 \mathbb{Z}$, on both `Finset.Icc 1` and `Finset.range`.
- `GaussSum.sum_neg_exp_sq_of_odd`, `GaussSum.sum_neg_exp_neg_sq_of_odd`: closed-form evaluation of $\sum_{l=0}^{n-1} (-e^{\pi i / n})^{l^2} = (-i)^{(n-1)/2} \sqrt{n}$ and its complex conjugate for odd $n \in \mathbb{N}$.

**Sources**: [Berndt, Evans & Williams 1998](https://openalex.org/W1512374421), *Gauss and Jacobi Sums*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*


### Finite-Field Character Sum Bounds, Quadratic Evaluations, and Cubic Gauss Sums

`PaperLib.NumberTheory.GaussSum.CharacterSumBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaussSum/CharacterSumBounds.lean) · 8 public theorems · 0 definitions · 691 lines

This module develops explicit evaluations and archimedean bounds for additive and multiplicative character sums over finite fields `F`, proved unconditionally under standard Lean axioms:

1. **Multiplicative-shift scaling of Gauss sums (`PaperLib.FiniteField.gaussSum_mulShift`)**: for any `ψ : MulChar F ℂ`, `χ : AddChar F ℂ`, `a ≠ 0`, and `b : F`, `gaussSum ψ (χ.mulShift (a * b)) = star (ψ a) * gaussSum ψ (χ.mulShift b)`.
2. **Weil-type power exponential sum bound (`PaperLib.FiniteField.norm_sum_addChar_comp_pow_le`)**: for any nontrivial `χ : AddChar F ℂ`, `n ≥ 1`, `a ≠ 0`, and `b : F`, `‖∑ c : F, χ (a * c ^ n + b)‖ ≤ ((Nat.gcd n (Fintype.card F - 1) : ℝ) - 1) * √#F`.
3. **Characteristic-two quadratic exponential sum evaluation**: in characteristic `2` (`PaperLib.FiniteField.sum_addChar_comp_quadratic_even`), Frobenius invariance of `FiniteField.traceAddChar 2 F` evaluates `∑ c : F, (traceAddChar 2 F).mulShift b (a₂ * c ^ 2 + a₁ * c + a₀)` as `(traceAddChar 2 F).mulShift b a₀ * #F` when `b * a₂ + b ^ 2 * a₁ ^ 2 = 0` and `0` otherwise.
4. **Two-variable diagonal quadratic point count (`PaperLib.FiniteField.card_quadraticDiagonal_eq`)**: in odd characteristic, the number of solutions `(x, y) ∈ F × F` to `a₁ * x ^ 2 + a₂ * y ^ 2 = b` (`a₁, a₂ ≠ 0`) equals `#F + (if b = 0 then #F - 1 else -1) * quadraticChar F (-a₁ * a₂)`.
5. **Characteristic-two cubic Gauss sums and trace cube sums**:
- For `#F = 2 ^ (2 * s)` and any cubic multiplicative character `χ` (`orderOf χ = 3`), `PaperLib.FiniteField.cubicGaussSum_charTwo` proves `gaussSum χ (traceAddChar 2 F) = (-1 : ℂ) ^ (s - 1) * √#F` by descending to `𝔽₄` via `IntermediateField.frobeniusPow` and applying the Davenport–Hasse relation.
- `PaperLib.FiniteField.sum_traceAddChar_comp_cube_of_odd_finrank` and `PaperLib.FiniteField.sum_traceAddChar_comp_cube_of_even_finrank` evaluate `∑ x : F, traceAddChar 2 F (a * x ^ 3)` in odd and even extension degrees over `𝔽₂`.
6. **Two-variable sum-of-cubes lower bound (`PaperLib.FiniteField.card_sum_cubes_sub_ge`)**: over any finite field `F` and `b : F`, the number of `(x, y) ∈ F × F` with `x ^ 3 + y ^ 3 = b` is at least `#F - 2 * √#F - 2`.

**Main results**

- `PaperLib.FiniteField.gaussSum_mulShift`
- `PaperLib.FiniteField.norm_sum_addChar_comp_pow_le`
- `PaperLib.FiniteField.sum_addChar_comp_quadratic_even`
- `PaperLib.FiniteField.card_quadraticDiagonal_eq`
- `PaperLib.FiniteField.cubicGaussSum_charTwo`
- `PaperLib.FiniteField.sum_traceAddChar_comp_cube_of_odd_finrank`
- `PaperLib.FiniteField.sum_traceAddChar_comp_cube_of_even_finrank`
- `PaperLib.FiniteField.card_sum_cubes_sub_ge`

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Berndt, Evans & Williams 1998](https://openalex.org/W1512374421), *Gauss and Jacobi Sums*


### Eisenstein's Sine–Cotangent Identity and Root-of-Unity Cotangent Product Sums

`PaperLib.NumberTheory.GaussSum.CotangentSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaussSum/CotangentSum.lean) · 16 public theorems · 0 definitions · 589 lines

This module develops classical trigonometric cotangent sum identities and root-of-unity Cayley partial-fraction summation formulas built on `Rat.periodicBernoulli_one_div_eq_sum_cot_mul_stdExp` and `GaussSum.zagierDedekindSum_two_eq_neg_four_mul_dedekindSum`:

1. **Eisenstein's sine–cotangent identity** and its cosine–cotangent vanishing and half-angle sine-ratio companions, expressing $\sum_{j=1}^{n-1} \sin(2\pi k j / n)\,\cot(\pi j / n)$ directly in terms of the first periodic Bernoulli function $\widetilde{B}_1(k / n)$.
2. **Rademacher's classical cotangent–Dedekind formula** and the cotangent-square evaluation $\sum_{j=1}^{p-1} \cot^2(\pi j / p) = (p - 1)(p - 2) / 3$.
3. **Cayley–cotangent identities and root-of-unity partial-fraction summation**: over any field $K$ with a primitive $N$-th root of unity $\zeta$, algebraic partial-fraction summation evaluates single-pole and two-pole Cayley sums $\sum_{k=0}^{N-1} \frac{\zeta^k w + 1}{\zeta^k w - 1}$ and $\sum_{k=0}^{N-1} \frac{(\zeta^k z_1 + 1)(\zeta^k z_2 + 1)}{(\zeta^k z_1 - 1)(\zeta^k z_2 - 1)}$. Specializing to $\mathbb{C}$ with $\zeta = e^{2\pi i / N}$, $z_1 = e^{i r}$, $z_2 = e^{i s}$ yields the shifted cotangent-product summation formula on $\mathbb{R}$ and its opposite-angle specializations.

**Main declarations**

- `GaussSum.sum_sin_mul_cot_eq_periodicBernoulli`, `GaussSum.sum_sin_mul_cot_eq_rat_periodicBernoulli`, `GaussSum.sum_cos_mul_cot_eq_zero`: Eisenstein's sine–cotangent identity and its cosine–cotangent vanishing companion.
- `GaussSum.sin_two_mul_div_one_sub_cos`, `GaussSum.sum_sin_mul_sin_div_one_sub_cos_eq_periodicBernoulli`: half-angle sine-ratio identity and Eisenstein sine-ratio summation formula.
- `GaussSum.sum_cot_mul_cot_eq_four_mul_dedekindSum`, `GaussSum.sum_cot_mul_cot_filter_not_dvd_eq_four_mul_dedekindSum`, `GaussSum.one_div_mul_sum_cot_mul_cot_eq_four_mul_dedekindSum`, `GaussSum.sum_cot_sq_Ioo`: Rademacher's classical cotangent–Dedekind formula (full and pole-filtered forms) and exact cotangent-square sum.
- `GaussSum.exp_add_one_div_exp_sub_one_eq_neg_I_mul_cot`, `GaussSum.neg_exp_cayley_mul_eq_cot_mul_cot`: pointwise Cayley–cotangent identities on $\mathbb{C}$.
- `GaussSum.sum_cayley_primitiveRoot`, `GaussSum.cayley_mul_partial_fraction`, `GaussSum.neg_sum_cayley_mul_primitiveRoot`: single-pole and two-pole Cayley partial-fraction summation over primitive $N$-th roots of unity in any field.
- `GaussSum.sum_cot_add_pi_div_mul_cot_add_pi_div`, `GaussSum.sum_cot_sub_cot_opposite`, `GaussSum.sum_cot_sub_cot_opposite_two_mul`: shifted cotangent-product summation formula on $\mathbb{R}$ and its opposite-angle specializations.

**Sources**: [Rademacher & Grosswald 1972](https://doi.org/10.5948/upo9781614440161), *Dedekind Sums*; [Apostol 1990](https://doi.org/10.1007/978-1-4612-0999-7), *Modular Functions and Dirichlet Series in Number Theory*; [Berndt & Yeap 2002](https://doi.org/10.1016/s0196-8858(02)00020-9), *Explicit evaluations and reciprocity theorems for finite trigonometric sums*


### Univariate Cubic Exponential Sums Modulo Primes and Prime Powers

`PaperLib.NumberTheory.GaussSum.CubicPrimePower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaussSum/CubicPrimePower.lean) · 22 public theorems · 1 definitions · 777 lines

This module defines the univariate cubic exponential sum `PaperLib.GaussSum.cubicExpSum` ($S(u; q) = \sum_{x=0}^{q-1} e_q(u x^3)$) and develops its prime-power reduction theory, archimedean Weil bounds, and ternary cubic finite-field point-count bounds (under standard Lean axioms):

1. **Definition and elementary API**: `PaperLib.GaussSum.cubicExpSum`, boundary values at $q = 0$, $q = 1$, and $u = 0$, representation over `ZMod q`, congruence invariance modulo $q$, and the trivial triangle bound $\|S(u; q)\| \le q$.
2. **Prime-modulus Weil bound ($l = 1$)**: expanding fiber counts $\{x \in \mathbb{F}_p \mid x^3 = t\}$ via cubic multiplicative characters (`MulChar.one_add_sum_nontrivialPowEqOneFinset`) and bounding the resulting Gauss sums against `FiniteField.traceAddChar` yields $\|S(u; p)\| \le 2\sqrt{p}$ whenever $p \nmid u$.
3. **Prime-square evaluation and bound ($l = 2$)**: splitting $x = x_0 + p x_1$ gives the exact evaluation $S(u; p^2) = p$ for every prime $p \ne 3$ with $p \nmid u$, and the uniform bound $\|S(u; p^2)\| \le 3 p$ across all primes $p$ (including $p = 3$).
4. **General prime-power recurrence ($l \ge 3$) and $p^{2l/3}$ bound**: for every prime $p$ and $l \ge 3$ with $p \nmid u$, $S(u; p^l) = p^2 S(u; p^{l - 3})$ (treating $p \ne 3$ via step $p^{l-1}$ and $p = 3$ via step $3^{l-2}$), yielding $\|S(u; p^l)\| \le 3 p^{2l/3}$ for all $l \in \mathbb{N}$.
5. **Exact Weil norm for ternary cubic point counts**: resonant ternary Jacobi sum norm `PaperLib.MulChar.norm_multiJacobiSum_three_of_prod_eq_one` ($\|J(\chi_0, \chi_1, \chi_2)\| = \sqrt{|F|}$ when $\chi_i \ne 1$ and $\chi_0 \chi_1 \chi_2 = 1$), yielding the refined bound $|\#\{y \in F^3 \mid y_0^3 + y_1^3 + y_2^3 = a\} - |F|^2| \le 6 |F| + 2 \sqrt{|F|}$ for $a \ne 0$ and its specialization to `ZMod p`.
6. **Sharpness and concrete evaluations**: exact evaluation of $S(1; 3^2) = 3 + 6\cos(2\pi/9) \ne 3$, $S(1; 5^2) = 5$, $S(1; 27) = 9$, and concrete `ZMod 5` / `ZMod 7` evaluations.

**Main definitions**

- `PaperLib.GaussSum.cubicExpSum`: the univariate cubic exponential sum $S(u; q) = \sum_{x=0}^{q-1} e_q(u x^3)$.

**Main results**

- `PaperLib.GaussSum.cubicExpSum_def`, `PaperLib.GaussSum.cubicExpSum_zero`, `PaperLib.GaussSum.cubicExpSum_one`, `PaperLib.GaussSum.cubicExpSum_zero_left`, `PaperLib.GaussSum.cubicExpSum_eq_sum_zmod`, `PaperLib.GaussSum.cubicExpSum_congr`, `PaperLib.GaussSum.norm_cubicExpSum_le`: elementary properties and trivial triangle bound.
- `PaperLib.GaussSum.norm_cubicExpSum_prime_le`: Weil bound $\|S(u; p)\| \le 2\sqrt{p}$ for primes $p \nmid u$.
- `PaperLib.GaussSum.cubicExpSum_prime_sq_of_ne_three`, `PaperLib.GaussSum.norm_cubicExpSum_prime_sq_le`: exact evaluation $S(u; p^2) = p$ for primes $p \ne 3$ with $p \nmid u$ and uniform bound $\|S(u; p^2)\| \le 3 p$.
- `PaperLib.GaussSum.cubicExpSum_prime_pow_recurrence`, `PaperLib.GaussSum.norm_cubicExpSum_prime_pow_le`: recurrence $S(u; p^l) = p^2 S(u; p^{l-3})$ ($l \ge 3$) and bound $\|S(u; p^l)\| \le 3 p^{2l/3}$ for all primes $p$, $l \in \mathbb{N}$, and $p \nmid u$.
- `PaperLib.MulChar.norm_multiJacobiSum_three_of_prod_eq_one`, `PaperLib.GaussSum.norm_card_cubic_three_eq_const_sub_sq_le`, `PaperLib.GaussSum.abs_card_zmod_cubic_three_eq_const_sub_sq_le`: resonant ternary Jacobi sum norm and refined $6 |F| + 2\sqrt{|F|}$ error bound for $y_0^3 + y_1^3 + y_2^3 = a$ ($a \ne 0$).
- `PaperLib.GaussSum.cubicExpSum_one_three_sq`, `PaperLib.GaussSum.cubicExpSum_one_three_sq_ne_three`, `PaperLib.GaussSum.cubicExpSum_one_five_sq`, `PaperLib.GaussSum.cubicExpSum_one_twentyseven`, `PaperLib.GaussSum.not_norm_cubicExpSum_prime_le_of_dvd`, `PaperLib.GaussSum.exists_norm_multiJacobiSum_three_zmod_seven`, `PaperLib.GaussSum.abs_card_zmod_seven_cubic_three_eq_one_sub_sq_le`: concrete sharpness and explicit evaluations.

**Sources**: [Berndt, Evans & Williams 1998](https://openalex.org/W1512374421), *Gauss and Jacobi Sums*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*


### Unified Modular Inversion, Gauss–Dedekind Reciprocity, and Jacobi–Kloosterman Reduction

`PaperLib.NumberTheory.GaussSum.DedekindReciprocity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaussSum/DedekindReciprocity.lean) · 10 public theorems · 0 definitions · 364 lines

This module establishes the residue-cancellation evaluation of the dual half-period Gauss sum difference modulo `4 * a`, proves the parity-free modular inversion law and general Gauss–Dedekind reciprocity formula for the antisymmetrized index-`2` shifted Gauss sum difference `GaussSum.shiftedGaussDiff`, and deduces the exact reduction of antisymmetrized index-`2` Jacobi–Kloosterman differences `GaussSum.indexTwoJacobiKloostermanSum` to Dedekind-`η⁻³` twisted Kloosterman sums `GaussSum.etaInvCubeKloostermanSum`.

**Main declarations**

- `GaussSum.halfPeriodGaussSum_sub_dual_eq_shiftedGaussDiff`: dual modulo-`4 * a` residue cancellation expressing $S(-c, -2 a + 2 r, 4 a) - S(-c, -2 a - 2 r, 4 a)$ via `GaussSum.shiftedGaussDiff`.
- `GaussSum.shiftedGaussDiff_modular_inversion`: parity-free modular inversion $F(c, a, r) = e_8(3)\,e_{8 a c}(-a^2 - c^2 - r^2)\,F(a, -c, r)$ for $a, c > 0$.
- `GaussSum.shiftedGaussDiff_eq_neg_two_mul_dedekindPhaseTerm`, `GaussSum.shiftedGaussDiff_eq_gauss_dedekind`, `GaussSum.shiftedGaussDiff_one_right`: general Gauss–Dedekind reciprocity $F(c, a, r) = -2\,g_0(c, a, d, r)$ and its inverse-free $r = 1$ specialization.
- `GaussSum.indexTwoJacobiKloostermanSum_sub_neg_eq_zero_of_even`, `GaussSum.indexTwoJacobiKloostermanSum_sub_neg_eq_etaInvCubeKloostermanSum`, `GaussSum.eight_dvd_one_sub_discr_of_odd`, `GaussSum.one_sub_discr_ediv_eight_of_odd`, `GaussSum.indexTwoJacobiKloostermanSum_sub_neg_eq_of_odd`: even-`r'` vanishing and exact $\eta^{-3}$-Kloosterman reduction of $K_c^{(2)}(0, 1, n', r'; \psi) - K_c^{(2)}(0, 1, n', -r'; \psi)$.

**Sources**: [Rademacher & Grosswald 1972](https://doi.org/10.5948/upo9781614440161), *Dedekind Sums*; [Berndt, Evans & Williams 1998](https://openalex.org/W1512374421), *Gauss and Jacobi Sums*


### Classical Dedekind Sums and Dedekind's Reciprocity Law

`PaperLib.NumberTheory.GaussSum.DedekindSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaussSum/DedekindSum.lean) · 16 public theorems · 1 definitions · 657 lines

Flags: 1 formalization caveat

This module defines the classical Dedekind sum `GaussSum.dedekindSum` via the midpoint-regularized first periodic Bernoulli function `Rat.periodicBernoulli 1` from `PaperLib.NumberTheory.BernoulliPolynomial.PeriodicBernoulli`, establishes its boundary values, sign symmetries, integer-multiple periodicity, unit-numerator closed form, and modular-inverse symmetry, and proves Dedekind's reciprocity law for positive coprime moduli via Raabe's multiplication identity and Chinese Remainder reindexing.

**Main declarations**

- `GaussSum.dedekindSum`, `GaussSum.dedekindSum_def`: classical Dedekind sum $s(a, c) = \sum_{k=0}^{|c|-1} \widetilde{B}_1(k / |c|)\,\widetilde{B}_1(a k / |c|) \in \mathbb{Q}$.
- `GaussSum.dedekindSum_zero_right`, `GaussSum.dedekindSum_one_right`, `GaussSum.dedekindSum_neg_one_right`, `GaussSum.dedekindSum_zero_left`, `GaussSum.dedekindSum_neg_right`, `GaussSum.dedekindSum_neg_left`, `GaussSum.dedekindSum_add_mul`, `GaussSum.dedekindSum_congr`, `GaussSum.dedekindSum_self`: boundary evaluations, parity symmetries, and periodicity modulo $c$.
- `GaussSum.dedekindSum_one_left`, `GaussSum.dedekindSum_one_two`, `GaussSum.dedekindSum_one_three`: closed form $s(1, c) = (c - 1)(c - 2) / (12 c)$ for $c \ge 1$ and explicit evaluations $s(1, 2) = 0$ and $s(1, 3) = 1 / 18$.
- `GaussSum.dedekindSum_eq_of_mul_modEq_one`: modular-inverse symmetry $s(a, c) = s(d, c)$ when $a d \equiv 1 \pmod{c}$.
- `GaussSum.dedekindSum_reciprocity_nat`, `GaussSum.dedekindSum_reciprocity`: Dedekind's reciprocity law in cleared-denominator and rational quotient forms for positive coprime $a, c$.

**Sources**: [Rademacher & Grosswald 1972](https://doi.org/10.5948/upo9781614440161), *Dedekind Sums*; [Apostol 1990](https://doi.org/10.1007/978-1-4612-0999-7), *Modular Functions and Dirichlet Series in Number Theory*


### Fourier–Dedekind Sums and Beck–Diaz–Robins Three-Variable Positive Denumerants

`PaperLib.NumberTheory.GaussSum.FourierDedekind` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaussSum/FourierDedekind.lean) · 30 public theorems · 8 definitions · 1,467 lines

This module develops the asymmetric $1$-periodic sawtooth kernel `GaussSum.sawtooth` ($((x)) = x - \lfloor x \rfloor - 1/2$), the general Fourier–Dedekind sum `GaussSum.fourierDedekindSum`, the periodic sawtooth formula and Cauchy–Schwarz quadratic lower bound for two-weight Fourier–Dedekind sums $\sigma_t(a, b; c)$, and the Beck–Diaz–Robins exact formula for the strictly positive restricted partition function `Nat.posDenumerant` in three pairwise coprime variables via formal power series and polynomial root-counting.

**Main declarations**

- `GaussSum.sawtooth`, `GaussSum.sawtooth_def`, `GaussSum.sawtooth_zero`, `GaussSum.sawtooth_intCast`, `GaussSum.sawtooth_natCast`, `GaussSum.sawtooth_add_intCast`, `GaussSum.sawtooth_add_one`, `GaussSum.sawtooth_of_nonneg_of_lt_one`, `GaussSum.sawtooth_div_eq_of_modEq`: the sawtooth kernel $((x)) = x - \lfloor x \rfloor - 1/2$ and its periodicity/evaluation API.
- `GaussSum.sum_range_sawtooth_div`, `GaussSum.sum_range_sawtooth_div_sq`, `GaussSum.mul_sum_sawtooth_mul_pow_eq_one`: first moment, second moment, and root-of-unity telescoping identity $(\lambda - 1) \sum_{k=0}^{c-1} ((k/c)) \lambda^k = 1$.
- `GaussSum.fourierDedekindSum`, `GaussSum.fourierDedekindSum_def`, `GaussSum.fourierDedekindSum_zero`, `GaussSum.fourierDedekindSum_one`, `GaussSum.fourierDedekindSum_add_mul_modulus`, `GaussSum.fourierDedekindSum_comp_equiv`, `GaussSum.fourierDedekindSum_eq_sum_rootsOfUnity`: general Fourier–Dedekind sums $\sigma_t((c_i); c)$ over nontrivial $c$-th roots of unity.
- `GaussSum.fourierDedekindSum_two_eq_sum_sawtooth`, `GaussSum.fourierDedekindSum_two_im_eq_zero`, `GaussSum.neg_le_re_fourierDedekindSum_two`: periodic sawtooth representation and quadratic lower bound $-c/12 - 5/(12c) \le \mathrm{Re}\,\sigma_t(a, b; c)$.
- `Nat.posDenumerantSet`, `Nat.posDenumerantSet_def`, `Nat.mem_posDenumerantSet_iff`, `Nat.posDenumerant`, `Nat.posDenumerant_def`, `Nat.posDenumerant_eq_denumerant_sub`, `Nat.posDenumerant_of_neg`, `Nat.posDenumerant_of_le_zero`: strictly positive restricted partition sets and counts, plus shift relation to `Nat.denumerant`.
- `Nat.posDenumerant_three_eq`, `GaussSum.fourierDedekindSum_one_one_two`, `Nat.posDenumerant_two_three_five_ten`, `Nat.posDenumerant_two_three_five_thirteen`: Beck–Diaz–Robins exact formula for $p'_{\{a,b,c\}}(t)$ for pairwise coprime $a, b, c \ge 1$ and $t \ge 1$, together with concrete witnesses.

**Sources**: [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Rademacher & Grosswald 1972](https://doi.org/10.5948/upo9781614440161), *Dedekind Sums*; [Beck, Diaz & Robins 2002](https://doi.org/10.1006/jnth.2002.2786), *The Frobenius Problem, Rational Polytopes, and Fourier-Dedekind Sums*


### General-Modulus Linear-Quadratic Gauss Bounds and Quadratic Weyl Sums

`PaperLib.NumberTheory.GaussSum.GeneralQuadratic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaussSum/GeneralQuadratic.lean) · 24 public theorems · 1 definitions · 761 lines

This module extends the linear-quadratic Gauss sum theory from `PaperLib.NumberTheory.GaussSum.LinearQuadratic` to arbitrary natural moduli via a direct bridge to `GaussSum.genQuadGaussSum` and the Weyl-squaring norm bound `GaussSum.norm_sq_genQuadGaussSum_le`, introduces the canonical quadratic Weyl sum `GaussSum.quadWeylSum` with its complete periodicity, continuity, Lipschitz, and step-dilation API, establishes the odd-denominator major-arc lower bound `GaussSum.norm_quadWeylSum_ge_of_odd` via Abel summation and residue-remainder splitting, and proves the classical Weyl-squaring upper bounds `GaussSum.norm_sq_quadWeylSum_le_of_rat_approx` and `GaussSum.norm_quadWeylSum_self_le_of_rat_approx` under coprime rational approximation.

**Main declarations**

- `GaussSum.linQuadGaussSum_eq_genQuadGaussSum`, `GaussSum.norm_sq_linQuadGaussSum_le`, `GaussSum.norm_linQuadGaussSum_le_sqrt_two_mul`, `GaussSum.norm_quadPhaseCoeff_le_sqrt_two_div`: general-modulus identification between `GaussSum.linQuadGaussSum` and `GaussSum.genQuadGaussSum`, $\sqrt{2 q}$ coprime Gauss-sum bound, and $\sqrt{2 / q}$ discrete Fourier coefficient bound.
- `GaussSum.quadWeylSum`, `GaussSum.quadWeylSum_def`, `GaussSum.quadWeylSum_zero`, `GaussSum.quadWeylSum_one`, `GaussSum.quadWeylSum_succ`, `GaussSum.quadWeylSum_zero_zero`, `GaussSum.quadWeylSum_add_int_left`, `GaussSum.quadWeylSum_add_int_right`, `GaussSum.quadWeylSum_periodic_left`, `GaussSum.quadWeylSum_periodic_right`, `GaussSum.continuous_quadWeylSum`, `GaussSum.norm_quadWeylSum_le`, `GaussSum.norm_quadWeylSum_sub_le`, `GaussSum.quadWeylSum_mul_step`: canonical quadratic Weyl sum and its algebraic, topological, Lipschitz, and dilation API.
- `GaussSum.norm_quadWeylSum_ge_of_odd`: explicit major-arc lower bound $\frac{2}{5} N / \sqrt{q} \le \|W_N(x, t)\|$ for odd $q \le \sqrt{N}$.
- `GaussSum.norm_sq_quadWeylSum_le_of_rat_approx`, `GaussSum.norm_quadWeylSum_self_le_of_rat_approx`: Weyl-squaring upper bounds for `GaussSum.quadWeylSum` under coprime rational approximation $|t - a / q| \le 1 / q^2$.
- `GaussSum.linQuadGaussSum_one_zero_two`, `GaussSum.linQuadGaussSum_one_one_two`, `GaussSum.norm_quadWeylSum_nine_zero_one_third`, `GaussSum.norm_quadWeylSum_two_half_half_le`: concrete sharpness and non-vacuity witnesses at moduli $q = 2$ and $q = 3$.

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Rademacher's $\Phi$-Function, Higher-Dimensional Dedekind Sums, and Zagier's Cotangent Sums

`PaperLib.NumberTheory.GaussSum.HigherDedekindSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaussSum/HigherDedekindSum.lean) · 60 public theorems · 7 definitions · 1,359 lines

This module develops Rademacher's modular $\Phi$-function on $\mathrm{SL}_2(\mathbb{Z})$, its integer-valued evaluation via Dedekind reciprocity, the Kloosterman sum bridge for $\sum_{a \in (\mathbb{Z}/c\mathbb{Z})^\times} e(12\,s(a, c))$, Apostol–Carlitz generalized Dedekind sums $s_{i,j}(a, c)$ and $s_m(p, q)$, $(n+1)$-dimensional higher Dedekind sums $s_{m_0,\dots,m_n}(q; p_0,\dots,p_{n-1})$, Zagier's cotangent Dedekind sums $d(q; p_0,\dots,p_{n-1})$, and the discrete Fourier–cotangent bridge between $\widetilde{B}_1(k/q)$, $\cot(\pi k / q)$, and $s_{1,\dots,1}$.

**Main declarations**

- `GaussSum.rademacherPhi`, `GaussSum.rademacherPhiInt`, `GaussSum.cast_rademacherPhiInt`, `GaussSum.exists_intCast_eq_rademacherPhi`, `GaussSum.twelve_mul_dedekindSum_add_eq_int`, `GaussSum.sum_units_stdExp_twelve_mul_dedekindSum_eq_kloostermanSum`, `GaussSum.sum_coprime_stdExp_twelve_mul_dedekindSum_eq_kloostermanSum`: Rademacher's $\Phi$-function on $\mathrm{SL}_2(\mathbb{Z})$, integrality of $\Phi(A)$, and the exponential-sum identification with `Int.kloostermanSum 1 1 c`.
- `GaussSum.apostolCarlitzDedekindSum`, `GaussSum.apostolDedekindSum`, `GaussSum.apostolCarlitzDedekindSum_eq_zero_of_odd`, `GaussSum.apostolCarlitzDedekindSum_swap_of_mul_modEq_one`, `GaussSum.apostolDedekindSum_eq_zero_of_even`: two-dimensional Apostol–Carlitz generalized Dedekind sums and parity/inversion symmetries.
- `GaussSum.higherDedekindSum`, `GaussSum.higherDedekindSum_eq_zero_of_odd`, `GaussSum.higherDedekindSum_update_add_mul`, `GaussSum.higherDedekindSum_neg`, `GaussSum.higherDedekindSum_dim_two_eq_apostolCarlitz`, `GaussSum.higherDedekindSum_dim_two_ones`: higher-dimensional generalized Dedekind sums, congruence invariance, and odd-weight vanishing.
- `Rat.periodicBernoulli_one_div_eq_sum_cot_mul_stdExp`, `Rat.sum_periodicBernoulli_one_mul_stdExp`, `GaussSum.zagierDedekindSum`, `GaussSum.zagierDedekindSum_eq_zero_of_odd`, `GaussSum.higherDedekindSum_ones_eq_neg_zagierDedekindSum`, `GaussSum.zagierDedekindSum_two_eq_neg_four_mul_dedekindSum`, `GaussSum.higherDedekindSum_two_ones_three_one`, `GaussSum.zagierDedekindSum_three_one_one`, `GaussSum.higherDedekindSum_two_ones_three_one_ne_literal_zagier`: discrete Fourier expansion of $\widetilde{B}_1(k/q)$, Zagier's cotangent sums, exact cotangent-to-Dedekind identity, and concrete witnesses.

**Sources**: [Rademacher & Grosswald 1972](https://doi.org/10.5948/upo9781614440161), *Dedekind Sums*; [Apostol 1990](https://doi.org/10.1007/978-1-4612-0999-7), *Modular Functions and Dirichlet Series in Number Theory*; [Apostol 1950](https://doi.org/10.1215/s0012-7094-50-01716-9), *Generalized Dedekind sums and transformation formulae of certain Lambert series*; [Zagier 1973](https://doi.org/10.1007/bf01351173), *Higher dimensional Dedekind sums*


### Two-Adic Valuation Decomposition of the Index-2 Jacobi Gauss Sum

`PaperLib.NumberTheory.GaussSum.JacobiGaussSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaussSum/JacobiGaussSum.lean) · 11 public theorems · 1 definitions · 496 lines

This module formalizes the $2$-adic valuation decomposition of the index-$2$ Jacobi Gauss sum $G(2\bar{d}, -r' + \bar{d}, c)$ across arbitrary positive moduli $c = 2^\ell c'$ ($c'$ odd), proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `GaussSum.indexTwoJacobiDyadicFactor`: the explicit five-regime dyadic factor $\beta(\ell, c', d, \bar{d}, \overline{c'}, r') \in \mathbb{C}$ governing the $2$-adic component of $G(2\bar{d}, -r' + \bar{d}, c)$.

**Main results**

- `GaussSum.indexTwoJacobiDyadicFactor_def`, `GaussSum.indexTwoJacobiDyadicFactor_zero`, `GaussSum.indexTwoJacobiDyadicFactor_of_two_dvd`, `GaussSum.indexTwoJacobiDyadicFactor_one`, `GaussSum.indexTwoJacobiDyadicFactor_two`, `GaussSum.indexTwoJacobiDyadicFactor_of_three_le`: defining branching formula and complete regime evaluation API across cases (a)--(e).
- `GaussSum.sixteen_dvd_sq_sub_of_modEq_four`: exact $16 \mid (\bar{d} - r')^2$ divisibility guard for Regime (e).
- `GaussSum.genQuadGaussSum_two_pow_index_two`: evaluation of the dyadic factor $G(2 c' \bar{d}, \bar{d} - r', 2^\ell) = \beta(\ell, c', d, \bar{d}, \overline{c'}, r')$.
- `GaussSum.genQuadGaussSum_odd_part_index_two`: completion of the square on the odd factor $G(2^{\ell + 1}\bar{d}, \bar{d} - r', c')$.
- `GaussSum.genQuadGaussSum_index_two_jacobi_of_eq_two_pow_mul`, `GaussSum.genQuadGaussSum_index_two_jacobi`: full $2$-adic valuation decomposition of $G(2\bar{d}, -r' + \bar{d}, c)$ in factored and `factorization 2` / `ordCompl[2]` forms.

**Sources**: [Berndt, Evans & Williams 1998](https://openalex.org/W1512374421), *Gauss and Jacobi Sums*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*


### Shifted Index-2 Gauss Sums, Dedekind Phases, and Jacobi-Kloosterman Sums

`PaperLib.NumberTheory.GaussSum.JacobiKloosterman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaussSum/JacobiKloosterman.lean) · 35 public theorems · 6 definitions · 544 lines

This module defines the normalized index-$2$ shifted Gauss sum `GaussSum.shiftedGaussSum`, its antisymmetrized difference `GaussSum.shiftedGaussDiff`, the Dedekind-Kronecker phase `GaussSum.dedekindPhaseTerm`, the Jacobi-Kloosterman sums `GaussSum.jacobiKloostermanSum` and `GaussSum.indexTwoJacobiKloostermanSum`, and `GaussSum.etaInvCubeKloostermanSum`, and proves parity vanishing, cusp periodicity, modular-inverse invariance, Dedekind reciprocity of $g_0$, shifted Gauss decomposition of $K_c^{(2)}$, and uniform $O(c^{3/2})$ Weyl squaring norm bounds.

**Main declarations**

- `GaussSum.shiftedGaussSum`, `GaussSum.shiftedGaussDiff`, `GaussSum.dedekindPhaseTerm`, `GaussSum.jacobiKloostermanSum`, `GaussSum.indexTwoJacobiKloostermanSum`, `GaussSum.etaInvCubeKloostermanSum`: index-$2$ shifted Gauss sums, Dedekind phase, and Jacobi-Kloosterman / $\eta^{-3}$-Kloosterman sums.
- `GaussSum.shiftedGaussDiff_eq_zero_of_even`, `GaussSum.shiftedGaussDiff_one_left`, `GaussSum.dedekindPhaseTerm_congr_inv`, `GaussSum.dedekindPhaseTerm_reciprocity`: invariance and Dedekind reciprocity of $F$ and $g_0$.
- `GaussSum.indexTwoJacobiKloostermanSum_zero_one_eq_of_inv`, `GaussSum.indexTwoJacobiKloostermanSum_sub_neg_eq_of_inv`, `GaussSum.norm_sq_genQuadGaussSum_le`, `GaussSum.norm_jacobiKloostermanSum_le`: shifted Gauss decomposition and Weyl norm bounds.

**Sources**: [Berndt, Evans & Williams 1998](https://openalex.org/W1512374421), *Gauss and Jacobi Sums*; [Rademacher & Grosswald 1972](https://doi.org/10.5948/upo9781614440161), *Dedekind Sums*; [Apostol 1990](https://doi.org/10.1007/978-1-4612-0999-7), *Modular Functions and Dirichlet Series in Number Theory*


### Multiplicative-Character Jacobi Sums, Weil Norms, and Binomial Residue Congruences

`PaperLib.NumberTheory.GaussSum.JacobiSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaussSum/JacobiSum.lean) · 36 public theorems · 1 definitions · 641 lines

This module extends Mathlib's `jacobiSum` (`Mathlib.NumberTheory.JacobiSum.Basic`) and Layer 2's `TauCeti.NumberTheory.JacobiSum.Basic`, `TauCeti.NumberTheory.GaussSum.Basic`, and `TauCeti.FieldTheory.Finite.PowerSums` with Galois and ring-equivalence equivariance, punctured and `ZMod` interval summation reductions, symmetric degenerate evaluations, unconditional $S_3$ anharmonic Möbius reflection/twist identities over finite fields, complex conjugation and Weil archimedean norm bounds, general two-term binomial power-sum evaluations over finite fields, and rising Pochhammer (`ascPochhammer`) residue-reduction congruences modulo split primes.

**Main declarations**

- `MulChar.ringEquiv_map_jacobiSum`, `MulChar.algEquiv_map_jacobiSum`: compatibility of `jacobiSum` with ring equivalences and algebra equivalences (Galois automorphisms).
- `MulChar.jacobiSum_eq_sum_erase_zero`, `MulChar.jacobiSum_zmod_eq_sum_Ico`, `MulChar.jacobiSum_zmod_prime_eq_sum_Ico`, `MulChar.jacobiSum_zmod_eq_sum_Ico_two`: punctured-domain and $\{1, \dots, n - 1\}$ / $\{2, \dots, n - 1\}$ summation formulas over nontrivial finite commutative rings and `ZMod n`.
- `MulChar.jacobiSum_nontrivial_one`, `MulChar.jacobiSum_inv_nontrivial`, `MulChar.jacobiSum_of_mul_eq_one`, `MulChar.jacobiSum_eq_mul_inv_right`, `MulChar.jacobiSum_eq_mul_inv_left`, `MulChar.jacobiSum_eq_mul_swap_inv_right`, `MulChar.jacobiSum_eq_mul_swap_inv_left`: symmetric degenerate evaluations and unconditional $S_3$ anharmonic Möbius reflection/twist identities over finite fields.
- `MulChar.gaussSum_ne_zero_of_ne_one`, `MulChar.jacobiSum_eq_gaussSum_mul_div`, `MulChar.jacobiSum_complex_eq_gaussSum_mul_div`, `MulChar.star_jacobiSum`, `MulChar.jacobiSum_mul_star`, `MulChar.normSq_jacobiSum`, `MulChar.norm_jacobiSum`, `MulChar.jacobiSum_ne_zero`, `MulChar.norm_jacobiSum_of_mul_eq_one`, `MulChar.norm_jacobiSum_le_sqrt_card`: Gauss-sum ratio formulas, complex conjugation, Weil archimedean norm $|J(\chi_1, \chi_2)| = \sqrt{|F|}$, and the uniform degenerate norm bound $|J(\chi_1, \chi_2)| \le \sqrt{|F|}$.
- `FiniteField.sum_pow_mul_one_sub_pow_eq_zero`, `FiniteField.sum_pow_mul_one_sub_pow_of_lt`, `FiniteField.sum_pow_mul_one_sub_pow_of_add_eq`: general two-term binomial power-sum evaluations $\sum_{x \in F} x^A (1 - x)^B$ over finite fields in the vanishing, unified single-hit binomial, and complementary-exponent regimes.
- `ZMod.factorial_ne_zero_of_lt`, `ZMod.neg_one_pow_mul_choose_eq_ascPochhammer_div_factorial`, `ZMod.neg_one_pow_mul_choose_of_sub_one`, `ZMod.natCast_ne_zero_of_dvd_sub_one`, `ZMod.natCast_sub_one_div_mul`, `ZMod.neg_one_pow_mul_choose_sub_one_div_mul`, `MulChar.map_jacobiSum_eq_sum_pow_mul_one_sub_pow`, `MulChar.map_jacobiSum_eq_zero_of_add_lt`, `MulChar.map_jacobiSum_eq_neg_choose`, `MulChar.map_jacobiSum_zmod_eq_neg_ascPochhammer_div_factorial`: rising Pochhammer congruences in `ZMod p` and residue-reduction bridges for `jacobiSum`.

**Sources**: [Berndt, Evans & Williams 1998](https://openalex.org/W1512374421), *Gauss and Jacobi Sums*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*


### Quadratic Polynomial Character Sums, Jacobsthal Sums, and Prime-Power Two-Square Parameters

`PaperLib.NumberTheory.GaussSum.JacobsthalSum.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaussSum/JacobsthalSum/Basic.lean) · 20 public theorems · 1 definitions · 731 lines

This module develops complete quadratic polynomial character sums over finite fields of odd characteristic, the Jacobsthal sum $\phi_F(a) = \sum_{x \in F} \chi_F(x (x^2 + a))$ with its invariance and scaling laws, the fourth-power criterion for $-1$, and the canonical sum-of-two-squares parameter $s \equiv 1 \pmod{4}$ attached to split prime powers $p^d$ ($p \equiv 1 \pmod{4}$) and inert even prime powers ($p \equiv 3 \pmod{4}$, $2 \mid d$).

**Main declarations**

- `PaperLib.FiniteField.sum_comp_sq_eq_sum_one_add_quadraticChar`, `PaperLib.FiniteField.sum_quadraticChar_quadratic`, `PaperLib.FiniteField.sum_quadraticChar_quadratic_general`, `PaperLib.FiniteField.sum_quadraticChar_quadratic_of_disc_eq_zero`: square-fiber weighting and complete quadratic polynomial character sum evaluations in odd characteristic.
- `PaperLib.FiniteField.jacobsthalSum`, `PaperLib.FiniteField.jacobsthalSum_def`, `PaperLib.FiniteField.jacobsthalSum_zero`, `PaperLib.FiniteField.jacobsthalSum_ringEquiv`, `PaperLib.FiniteField.jacobsthalSum_mul_sq_of_ne_zero`, `PaperLib.FiniteField.jacobsthalSum_mul_sq`, `PaperLib.FiniteField.jacobsthalSum_mul_pow_four`, `PaperLib.FiniteField.jacobsthalSum_eq_zero_of_card_mod_four_eq_three`, `PaperLib.FiniteField.isFourthPower_neg_one_iff`: Jacobsthal sums, ring-isomorphism invariance, square/fourth-power scaling, vanishing for $|F| \equiv 3 \pmod{4}$, and the fourth-power criterion for $-1$.
- `PaperLib.GaussianInt.eq_unit_of_norm_eq_one`, `PaperLib.GaussianInt.not_dvd_re_pow_of_norm_eq_prime`, `PaperLib.Int.existsUnique_sq_add_sq_prime_pow`, `PaperLib.Int.eq_and_sq_eq_of_sq_add_sq_prime_pow`, `PaperLib.Int.sq_lt_prime_pow_of_sq_add_sq`, `PaperLib.Int.sq_neg_one_pow_mul_prime_pow_half`, `PaperLib.Int.emod_four_neg_one_pow_mul_prime_pow_half`, `PaperLib.Int.existsUnique_sq_eq_prime_pow_of_mod_four_eq_three`: Gaussian-integer unit classification, non-divisibility of real parts of split prime powers, unique canonical sum-of-two-squares parameter $s \equiv 1 \pmod{4}$ for $p^d$ ($p \equiv 1 \pmod{4}$), and the inert companion $s = (-1)^{d/2} p^{d/2}$ ($p \equiv 3 \pmod{4}$, $2 \mid d$).

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Berndt & Evans 1979](https://doi.org/10.1016/0022-314x(79)90008-8), *Sums of Gauss, Jacobi, and Jacobsthal*; [Davenport & Hasse 1935](https://doi.org/10.1515/crll.1935.172.151), *Die Nullstellen der Kongruenzzetafunktionen in gewissen zyklischen Fällen*; [Jacobsthal 1907](https://doi.org/10.1515/crll.1907.132.238), *Über die Darstellung der Primzahlen der Form 4n + 1 als Summe zweier Quadrate*; [Whiteman 1952](https://doi.org/10.2307/2372071), *Cyclotomy and Jacobsthal Sums*


### Quartic Jacobi Sums and Katre–Rajwade Evaluations of Jacobsthal Sums

`PaperLib.NumberTheory.GaussSum.JacobsthalSum.KatreRajwade` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaussSum/JacobsthalSum/KatreRajwade.lean) · 15 public theorems · 2 definitions · 790 lines

This module connects the Jacobsthal sum $\phi_F(1)$ over a finite field $F$ with $|F| \equiv 1 \pmod{4}$ to the real part of a quartic Jacobi sum $J(\chi, \chi) \in \mathbb{Z}[i]$, establishes the congruences $\mathrm{Re}(-J(\chi, \chi)) \equiv 1 \pmod{4}$ and $2 \mid \mathrm{Im}(-J(\chi, \chi))$ via the involution $y \mapsto 1 - y$ on $F \setminus \{0, 1\}$, and applies the Davenport–Hasse norm-lift relation (for split primes $p \equiv 1 \pmod{4}$) and Gaussian primality (for inert primes $p \equiv 3 \pmod{4}$ with $2 \mid d$) to prove the Katre–Rajwade evaluation of $\phi_F(a)$ at every nonzero square $a \in F$, including explicit specializations at $a = 1$ and $a = -1$.

**Main declarations**

- `PaperLib.FiniteField.jacobsthalSum_one_eq_two_mul_re_jacobiSum`, `PaperLib.FiniteField.neg_jacobiSum_gaussianInt_spec`: quartic Jacobi-sum bridge $\phi_F(1) = 2\,\mathrm{Re}(J(\chi, \chi))$ and Gaussian-integer norm/congruence specification for $-J(\chi, \chi)$.
- `PaperLib.FiniteField.jacobsthalSum_eq_jacobsthalSum_one_of_isFourthPower`, `PaperLib.FiniteField.jacobsthalSum_eq_neg_jacobsthalSum_one_of_isSquare_not_isFourthPower`: reduction of $\phi_F(a)$ at nonzero squares to $\pm \phi_F(1)$.
- `PaperLib.FiniteField.jacobsthalSum_one_of_card_eq_prime_pow_mod_four_eq_one`, `PaperLib.FiniteField.jacobsthalSum_of_isFourthPower_of_mod_four_eq_one`, `PaperLib.FiniteField.jacobsthalSum_of_isSquare_not_isFourthPower_of_mod_four_eq_one`: Katre–Rajwade evaluations at $1$ and nonzero squares for split prime powers $p^d$ ($p \equiv 1 \pmod{4}$).
- `PaperLib.FiniteField.jacobsthalSum_one_of_card_eq_prime_pow_mod_four_eq_three`, `PaperLib.FiniteField.jacobsthalSum_of_isFourthPower_of_mod_four_eq_three`, `PaperLib.FiniteField.jacobsthalSum_of_isSquare_not_isFourthPower_of_mod_four_eq_three`: Katre–Rajwade evaluations at $1$ and nonzero squares for inert even prime powers $p^d$ ($p \equiv 3 \pmod{4}$, $2 \mid d$).
- `PaperLib.FiniteField.jacobsthalSum_neg_one_eq_jacobsthalSum_one`, `PaperLib.FiniteField.jacobsthalSum_neg_one_eq_neg_jacobsthalSum_one`, `PaperLib.FiniteField.jacobsthalSum_neg_one_of_card_mod_eight_eq_one`, `PaperLib.FiniteField.jacobsthalSum_neg_one_of_prime_mod_four_eq_three`, `PaperLib.FiniteField.jacobsthalSum_neg_one_of_card_mod_eight_eq_five`: specializations at $a = -1$ according to $|F| \bmod 8$.

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Katre & Rajwade 1987](https://doi.org/10.7146/math.scand.a-12171), *Resolution of the sign ambiguity in the determination of the cyclotomic numbers of order 4 and the corresponding Jacobsthal sum*; [Evans 1979](https://doi.org/10.2140/pjm.1979.81.71), *Resolution of sign ambiguities in Jacobi and Jacobsthal sums*; [Berndt & Evans 1979](https://doi.org/10.1016/0022-314x(79)90008-8), *Sums of Gauss, Jacobi, and Jacobsthal*


### Landsberg–Schaar Reciprocity for Half-Period and Generalized Quadratic Gauss Sums

`PaperLib.NumberTheory.GaussSum.LandsbergSchaar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaussSum/LandsbergSchaar.lean) · 3 public theorems · 1 definitions · 537 lines

This module proves the Landsberg–Schaar reciprocity law for half-period quadratic Gauss sums `GaussSum.halfPeriodGaussSum` under the boundary-periodicity condition `2 ∣ A * C + B`, together with its specialization to generalized quadratic Gauss sums `GaussSum.genQuadGaussSum` at positive even moduli in both analytic exponential and `GaussSum.modAddExp` forms.

**Main declarations**

- `GaussSum.halfPeriodGaussSum_landsberg_schaar`: half-period reciprocity ($2 \mid A C + B$) $S(A, B, C) = \sqrt{C / A}\,e^{\pi i / 4}\,e^{-\pi i B^2 / (4 A C)}\,S(-C, -B, A)$.
- `GaussSum.genQuadGaussSum_landsberg_schaar_even`, `GaussSum.genQuadGaussSum_landsberg_schaar_even_modAddExp`: even-modulus reciprocity for $G(a, b, c)$ ($2 \mid c$) in analytic exponential and `GaussSum.modAddExp` forms.

**Sources**: [Berndt, Evans & Williams 1998](https://openalex.org/W1512374421), *Gauss and Jacobi Sums*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*


### Linear-Quadratic Gauss Sums, Quadratic Phase Inversion, and Smooth Weyl Weights

`PaperLib.NumberTheory.GaussSum.LinearQuadratic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaussSum/LinearQuadratic.lean) · 45 public theorems · 6 definitions · 584 lines

Flags: 1 formalization caveat

This module extends `ZMod.quadGaussSum` with residue-class congruence, square-rescaling invariance, and archimedean norm evaluations modulo odd integers, introduces the linear-quadratic Gauss sum `GaussSum.linQuadGaussSum`, proves completion of the square and the exact modulus $\sqrt{q}$ modulo odd integers, establishes $q$-periodicity and discrete Fourier inversion of the quadratic phase `GaussSum.quadPhase` via `GaussSum.quadPhaseCoeff`, and formalizes smooth Weyl weight profiles `GaussSum.IsSmoothWeylWeight`, the canonical smooth bump `GaussSum.smoothWeylBump`, and the finite support, summability, and discrete Fourier decomposition of periodized smooth Weyl--Gauss sums `GaussSum.periodizedWeylGaussSum`.

**Main declarations**

- `ZMod.quadGaussSum_eq_sum_zmod`, `ZMod.quadGaussSum_congr_left`, `ZMod.quadGaussSum_mul_sq`, `ZMod.isUnit_two_mul_of_odd_of_coprime`, `ZMod.norm_sq_quadGaussSum_of_odd`, `ZMod.norm_quadGaussSum_of_odd`: `ZMod`-indexed summation, modular congruence, square-rescaling invariance, and exact norm $\sqrt{q}$ for `ZMod.quadGaussSum`.
- `GaussSum.linQuadGaussSum`, `GaussSum.linQuadGaussSum_eq_sum_range`, `GaussSum.linQuadGaussSum_eq_sum_stdAddChar`, `GaussSum.linQuadGaussSum_zero_linear`, `GaussSum.exists_linQuadGaussSum_eq_stdAddChar_mul_quadGaussSum`, `GaussSum.norm_linQuadGaussSum_of_odd`, `GaussSum.norm_sq_linQuadGaussSum_of_odd`: linear-quadratic Gauss sum $G(p_1, p_i, q)$, reduction to `ZMod.quadGaussSum` at $p_i = 0$, completing the square modulo odd $q$, and exact norm $\sqrt{q}$.
- `GaussSum.quadPhase`, `GaussSum.quadPhase_periodic`, `GaussSum.quadPhaseCoeff`, `GaussSum.quadPhaseCoeff_eq_div_linQuadGaussSum`, `GaussSum.norm_quadPhaseCoeff_of_odd`, `GaussSum.sum_range_exp_sub_div_eq_ite`, `GaussSum.sum_quadPhaseCoeff_mul_exp`: $q$-periodic quadratic phases, discrete Fourier coefficients, and exact finite Fourier inversion modulo $q$.
- `GaussSum.IsSmoothWeylWeight`, `GaussSum.isSmoothWeylWeight_iff`, `GaussSum.smoothWeylBump`, `GaussSum.isSmoothWeylWeight_smoothWeylBump`, `GaussSum.exists_isSmoothWeylWeight`, `GaussSum.not_isSmoothWeylWeight_zero`, `GaussSum.exists_not_isSmoothWeylWeight`: smooth Weyl weight profiles on $\mathbb{R}$ and nontrivial positive and negative witnesses.
- `GaussSum.periodizedWeylGaussSum`, `GaussSum.support_mul_subset_Icc_of_support_subset_Ioo`, `GaussSum.summable_mul_of_support_subset_Ioo`, `GaussSum.periodizedWeylGaussSum_eq_sum_Icc`, `GaussSum.summable_periodizedWeylGaussSum`, `GaussSum.periodizedWeylGaussSum_eq_sum_quadPhaseCoeff`: periodized smooth Weyl--Gauss sums, explicit $[1, \lceil R / D \rceil]$ finite support, unconditional summability, and discrete Fourier decomposition.

**Sources**: [Berndt, Evans & Williams 1998](https://openalex.org/W1512374421), *Gauss and Jacobi Sums*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Modulus and Nonvanishing Criterion for Generalized Quadratic Gauss Sums

`PaperLib.NumberTheory.GaussSum.ModulusNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaussSum/ModulusNorm.lean) · 6 public theorems · 0 definitions · 272 lines

This module establishes the exact archimedean modulus and complete nonvanishing criterion for the generalized quadratic Gauss sum $G(a, b, q) = \sum_{n=0}^{q-1} \exp(2\pi i (a n^2 + b n) / q)$ for $a, b \in \mathbb{Z}$ and $q \in \mathbb{N}$ with $\gcd(|a|, q) = 1$:

- when $q$ is odd, $\|G(a, b, q)\| = \sqrt{q}$;
- when $q$ is even and $(q / 2) \not\equiv b \pmod{2}$, $G(a, b, q) = 0$;
- when $q$ is even and $(q / 2) \equiv b \pmod{2}$, $\|G(a, b, q)\| = \sqrt{2 q}$.

**Main declarations**

- `GaussSum.norm_genQuadGaussSum_of_odd`: exact modulus $\|G(a, b, q)\| = \sqrt{q}$ for odd $q$ with $\gcd(|a|, q) = 1$.
- `GaussSum.genQuadGaussSum_eq_zero_of_even_of_half_not_modEq`: vanishing $G(a, b, q) = 0$ for even $q$ with $\gcd(|a|, q) = 1$ and $(q / 2) \bmod 2 \ne b \bmod 2$.
- `GaussSum.norm_genQuadGaussSum_of_even_of_half_modEq`: exact modulus $\|G(a, b, q)\| = \sqrt{2 q}$ for even $q$ with $\gcd(|a|, q) = 1$ and $(q / 2) \bmod 2 = b \bmod 2$.
- `GaussSum.norm_genQuadGaussSum`: unified branch formula for $\|G(a, b, q)\|$ across all $q \in \mathbb{N}$ with $\gcd(|a|, q) = 1$.
- `GaussSum.genQuadGaussSum_ne_zero_iff`: complete nonvanishing equivalence $G(a, b, q) \ne 0 \iff \mathrm{Odd}(q) \lor (\mathrm{Even}(q) \land (q/2) \bmod 2 = b \bmod 2)$ for $q > 0$ and $\gcd(|a|, q) = 1$.
- `GaussSum.norm_genQuadGaussSum_le`: uniform upper bound $\|G(a, b, q)\| \le \sqrt{2 q}$ for all $q \in \mathbb{N}$ with $\gcd(|a|, q) = 1$.

**Sources**: [Berndt, Evans & Williams 1998](https://openalex.org/W1512374421), *Gauss and Jacobi Sums*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*


### Orthogonal and Symplectic Parabolic Block Matrices and Trace Sums

`PaperLib.NumberTheory.GaussSum.ParabolicTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaussSum/ParabolicTrace.lean) · 59 public theorems · 23 definitions · 613 lines

This module develops a $3 \times 3$ partitioned matrix calculus on `Matrix.OrthogonalIndex` for $(2n+1) \times (2n+1)$ matrices and establishes Bruhat parabolic trace identities for split odd orthogonal groups $\mathrm{O}(2n+1, R)$ and $\mathrm{SO}(2n+1, R)$ and symplectic groups $\mathrm{Sp}(2n, R)$ over commutative rings.

**Main declarations**

- `Matrix.OrthogonalIndex`, `Matrix.unitMatrix`, `Matrix.fromBlocks3`: partitioned $(2n+1) \times (2n+1)$ index type, scalar $1 \times 1$ matrix constructor, and $3 \times 3$ block matrix constructor with block extractors `Matrix.blockA` through `Matrix.blocki`.
- `Matrix.projDiag`, `Matrix.splitOrthogonalForm`, `Matrix.weylSigma`, `Matrix.rhoMatrix`: rank-$r$ diagonal projection, split odd-orthogonal bilinear form, Weyl representative $\sigma_r$, and reflection matrix $\rho$.
- `Matrix.parabolicDiag`, `Matrix.parabolicUnipotent`, `Matrix.IsParabolicUnipotentPair`, `Matrix.parabolicUnipotent_mul_splitOrthogonalForm_mul_transpose_eq_iff`: Levi and unipotent parabolic block factors and characterization of split orthogonal form preservation.
- `Matrix.mkParabolicQMat`, `Matrix.siegelParabolicMat`, `Matrix.weylSigmaSymplecticMat`, `Matrix.parabolicTraceCore`: composite parabolic matrices and core Bruhat trace functional.
- `Matrix.trace_mkParabolicQMat_mul_weylSigma`, `Matrix.trace_rhoMatrix_mul_mkParabolicQMat_mul_weylSigma`, `Matrix.trace_siegelParabolicMat_mul_weylSigmaSymplecticMat`, `Matrix.trace_siegelParabolicMat_mul_weylSigmaSymplecticMat_eq`, `Matrix.sum_addChar_trace_mul_diagonal_mul_projDiag`: orthogonal and symplectic parabolic trace identities and character sums over diagonal unipotent blocks.

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Bump, Friedberg & Hoffstein 1990](https://doi.org/10.2307/1971508), *Eisenstein Series on the Metaplectic Group and Nonvanishing Theorems for Automorphic L-Functions and their Derivatives*


### Prime-Power Quadratic Gauss Sums and Quadratic Polynomial Character Sums

`PaperLib.NumberTheory.GaussSum.QuadraticFiniteField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaussSum/QuadraticFiniteField.lean) · 33 public theorems · 0 definitions · 823 lines

This module develops prime-power quadratic Gauss sums and complete quadratic polynomial additive character sums over finite fields in both odd and even characteristic (following Lidl–Niederreiter, *Finite Fields*, Chapter 5, Theorems 5.15 and 5.33 and Corollary 5.35), bridging the finite-field additive, trace, norm, and multiplicative-character APIs:

1. **Trace-character and norm-character bridges**: identifies `AddChar.FiniteField.stdAddChar F` with `FiniteField.traceAddChar p F` when `[CharP F p]` (`AddChar.FiniteField.stdAddChar_eq_traceAddChar`), shows that `AddChar.traceLift` preserves the canonical additive character across any finite-field extension `E / K` (`AddChar.FiniteField.traceLift_stdAddChar`), and proves via Euler's criterion and `FiniteField.algebraMap_norm_eq_pow` that `MulChar.normLift` preserves the quadratic character (`MulChar.normLift_quadraticChar`).
2. **Prime-power quadratic Gauss sum evaluation**: combines the Davenport–Hasse relation (`MulChar.gaussSum_normLift_traceLift`) with the prime-field evaluation (`ZMod.gaussSum_quadraticChar_stdAddChar_eq_quadGaussSum` and `ZMod.quadGaussSum_one_of_odd_eq_I_pow`) to evaluate `gaussSum ((quadraticChar F).ringHomComp (Int.castRingHom ℂ)) (stdAddChar F)` explicitly over any finite field `F` of odd characteristic `p` and order `q = p ^ e`, including both congruence branches `p % 4 = 1` and `p % 4 = 3` and the exact square identities.
3. **Quadratic polynomial additive character sums**: in odd characteristic, completing the square and grouping by squares (`TauCeti.sum_addChar_mul_sq` and `TauCeti.sum_comp_mul_sq`) evaluates `∑ c : F, φ (a₂ * c ^ 2 + a₁ * c + a₀)` for any primitive additive character `φ : AddChar F ℂ` and `a₂ ≠ 0`, yielding the exact Weil norm `√|F|`. In characteristic `2`, Frobenius invariance of `AddChar.FiniteField.stdAddChar F` and orthogonality yield the exact dichotomy for `(stdAddChar F).mulShift b (a₂ * c ^ 2 + a₁ * c + a₀)` according to whether `a₂ = b * a₁ ^ 2`, together with `Polynomial.expSum` specializations.
4. **Concrete non-vacuity and sharpness witnesses**: verifies the evaluations on `ZMod 3`, `ZMod 5`, `GaloisField 3 2`, `GaloisField 5 2`, and `GaloisField 2 2`, and provides sharpness counterexamples for `ringChar F ≠ 2`, `a₂ ≠ 0`, and `b ≠ 0`.

**Main declarations**

- `AddChar.FiniteField.stdAddChar_eq_traceAddChar`, `AddChar.FiniteField.stdAddChar_pow_char`, `AddChar.FiniteField.stdAddChar_pow_ringChar`, `AddChar.FiniteField.traceLift_stdAddChar`: bridges between `stdAddChar`, `traceAddChar`, Frobenius invariance, and `AddChar.traceLift`.
- `MulChar.normLift_quadraticChar`, `MulChar.normLift_quadraticChar_ringHomComp`, `MulChar.normLift_quadraticChar_complex`: norm lift compatibility with `quadraticChar`.
- `FiniteField.gaussSum_quadraticChar_stdAddChar`, `FiniteField.gaussSum_quadraticChar_stdAddChar_of_module`, `FiniteField.gaussSum_quadraticChar_stdAddChar_of_card_eq_pow`, `FiniteField.gaussSum_quadraticChar_stdAddChar_of_mod_four_eq_one`, `FiniteField.gaussSum_quadraticChar_stdAddChar_of_mod_four_eq_three`, `FiniteField.gaussSum_quadraticChar_stdAddChar_sq`, `FiniteField.gaussSum_quadraticChar_stdAddChar_sq_of_card_eq_pow`, `FiniteField.gaussSum_quadraticChar_sq`: explicit prime-power quadratic Gauss sum formulas and their exact squares.
- `FiniteField.sum_addChar_sq_eq_gaussSum`, `FiniteField.sum_addChar_quadratic_of_odd`, `FiniteField.sum_addChar_quadratic_of_odd_of_ne_one`, `FiniteField.sum_stdAddChar_quadratic_of_odd`, `FiniteField.norm_sum_addChar_quadratic_of_odd`, `FiniteField.sum_mulShift_stdAddChar_quadratic_of_charTwo`, `FiniteField.sum_stdAddChar_quadratic_of_charTwo`, `Polynomial.expSum_C_mul_X_sq_add_C_mul_X_add_C_of_odd`, `Polynomial.expSum_C_mul_X_sq_add_C_mul_X_add_C_of_charTwo`: quadratic polynomial additive character sums in odd and even characteristic.

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Berndt, Evans & Williams 1998](https://openalex.org/W1512374421), *Gauss and Jacobi Sums*


### Arbitrary-Rank Quadratic-Form Gauss Sums, Punctured Galois Sums, and Affine-Shift Fiber Counts

`PaperLib.NumberTheory.GaussSum.QuadraticForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaussSum/QuadraticForm.lean) · 70 public theorems · 3 definitions · 1,481 lines

General-rank theory of quadratic-form additive character sums over odd finite fields $F$ and prime fields $\mathbb{F}_p$ ($p \ne 2$), allowing degenerate symmetric matrices $H$:

1. **Diagonalization & congruence invariance** (`\label{subsec:diag-gauss-sum-finite-field}`): rank invariance under congruence (`Matrix.rank_transpose_mul_mul_eq_of_isUnit`), arbitrary-rank diagonalization Gauss sums, `(∑ t, ψ (t ^ 2)) ^ 2 = χ(-1) * #F ≠ 0`, and `Matrix.IsSymm.diagQuadChar`.
2. **Exact `ZMod p` evaluations** (`\label{subsec:quad-gauss-sum-zmod-prime}`): evaluations of $\sum_x e_p(a\, x^\top H x)$ via `ZMod.quadGaussSum`, `legendreSym`, `Complex.I`, $p \equiv 1, 3 \pmod 4$, even/odd rank cases, and Euclidean norms.
3. **Linear-shifted quadratic Gauss sums** (`\label{subsec:shifted-quad-gauss-sum}`): $(2 H y + b = 0) \vee (H z = 0 \land b \cdot z \ne 0)$ dichotomy, uniqueness of $\frac{1}{2} b \cdot y$, vanishing off $\mathrm{im}(2H)$, and completion-of-the-square on $\mathrm{im}(2H)$.
4. **Punctured Galois sums** (`\label{subsec:punctured-galois-sums}`): `Matrix.puncturedQuadGaussSum` over $a \in (\mathbb{Z}/p\mathbb{Z})^\times$ across all parity/vanishing regimes plus odd-rank sign symmetry for linear families.
5. **Affine-shift fiber counts** (`\label{subsec:affine-shift-fiber-counts}`): `Matrix.IsSymm.countAffineShift` across rank $0$, even positive rank, and odd rank, plus the complex exponential-sum fiber bridge over `ZMod p`.

**Main declarations**

- `FiniteField.sum_addChar_sq_eq_gaussSum`, `FiniteField.sum_addChar_sq_sq`, `FiniteField.sum_addChar_sq_ne_zero`
- `Matrix.rank_transpose_mul_mul_eq_of_isUnit`, `Matrix.rank_eq_card_filter_of_transpose_mul_mul_eq_diagonal`, `Matrix.IsSymm.diagQuadChar`, `Matrix.IsSymm.diagQuadChar_eq_of_transpose_mul_mul_eq_diagonal`, `Matrix.IsSymm.sum_addChar_dotProduct_mulVec_eq_diagQuadChar_mul`
- `Matrix.IsSymm.sum_stdAddChar_dotProduct_mulVec_eq`, `Matrix.IsSymm.sum_stdAddChar_dotProduct_mulVec_of_rank_eq_two_mul`, `Matrix.IsSymm.sum_stdAddChar_dotProduct_mulVec_of_rank_eq_two_mul_add_one`, `Matrix.IsSymm.norm_sq_sum_stdAddChar_dotProduct_mulVec`
- `Matrix.IsSymm.exists_two_smul_mulVec_add_eq_zero_or_exists_mulVec_eq_zero_dotProduct_ne_zero`, `Matrix.IsSymm.inv_two_mul_dotProduct_eq_of_two_smul_mulVec_add_eq_zero`, `Matrix.IsSymm.sum_addChar_dotProduct_mulVec_add_dotProduct_eq_zero`, `Matrix.IsSymm.sum_addChar_dotProduct_mulVec_add_dotProduct_eq_mul`
- `Matrix.puncturedQuadGaussSum`, `Matrix.IsSymm.sum_erase_zero_sum_stdAddChar_dotProduct_mulVec_of_even_rank`, `Matrix.IsSymm.sum_erase_zero_sum_stdAddChar_dotProduct_mulVec_of_odd_rank`, `Matrix.IsSymm.card_rank_eq_and_sum_stdAddChar_eq_neg`, `Matrix.IsSymm.sum_erase_zero_sum_stdAddChar_dotProduct_mulVec_add_of_even_zero`, `Matrix.IsSymm.sum_erase_zero_sum_stdAddChar_dotProduct_mulVec_add_of_even_ne_zero`, `Matrix.IsSymm.sum_erase_zero_sum_stdAddChar_dotProduct_mulVec_add_of_odd_zero`, `Matrix.IsSymm.sum_erase_zero_sum_stdAddChar_dotProduct_mulVec_add_of_odd_ne_zero`
- `Matrix.IsSymm.countAffineShift`, `Matrix.IsSymm.card_not_exists_two_smul_mulVec_add_eq_zero`, `Matrix.IsSymm.countAffineShift_of_rank_zero`, `Matrix.IsSymm.countAffineShift_of_rank_eq_two_mul_add_two`, `Matrix.IsSymm.countAffineShift_of_rank_eq_two_mul_add_one`, `Matrix.IsSymm.card_sum_stdAddChar_dotProduct_mulVec_add_dotProduct_eq`

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Berndt, Evans & Williams 1998](https://openalex.org/W1512374421), *Gauss and Jacobi Sums*


### Galois Action on Cyclotomic Quadratic Gauss Sums

`PaperLib.NumberTheory.GaussSum.QuadraticGalois` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaussSum/QuadraticGalois.lean) · 31 public theorems · 7 definitions · 616 lines

This module develops cyclotomic quadratic Gauss sums over $\mathbb{Q}(\zeta_p)$ for primes $p$, establishes the quadratic evaluation $g_p^2 = p^*$ for odd primes, computes the Galois action of $\mathrm{Gal}(\mathbb{Q}(\zeta_p)/\mathbb{Q}) \cong (\mathbb{Z}/p\mathbb{Z})^\times$ on $\zeta_p$, the canonical additive character $\psi_p$, and the quadratic Gauss sum $g_p$, proves the cyclotomic Galois trace identity for $g_p^r \psi_p(z)$, and constructs the canonical complex embedding $\mathbb{Q}(\zeta_p) \hookrightarrow \mathbb{C}$ identifying $\psi_p$ with `ZMod.stdAddChar`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `GaussSum.signedPrime`: the signed prime $p^* = (-1)^{(p - 1)/2} p \in \mathbb{Z}$.
- `GaussSum.upsilon`: the punctured additive character sum weight $\Upsilon_p(z) \in \{-1, p - 1\}$.
- `GaussSum.cycloZeta`, `GaussSum.cycloAddChar`: the distinguished primitive $p$-th root of unity $\zeta_p \in \mathbb{Q}(\zeta_p)$ and its associated primitive additive character $\psi_p : \mathbb{Z}/p\mathbb{Z} \to \mathbb{Q}(\zeta_p)$.
- `GaussSum.quadGauss`: the cyclotomic quadratic Gauss sum $g_p \in \mathbb{Q}(\zeta_p)$.
- `GaussSum.galoisAut`: the Galois automorphism $\sigma_y$ for $y \in (\mathbb{Z}/p\mathbb{Z})^\times$.
- `GaussSum.toComplexHom`: the canonical $\mathbb{Q}$-algebra embedding $\mathbb{Q}(\zeta_p) \hookrightarrow \mathbb{C}$ sending $\zeta_p \mapsto \exp(2\pi i / p)$.

**Main results**

- `GaussSum.signedPrime_def`, `GaussSum.signedPrime_ne_zero`, `GaussSum.upsilon_zero`, `GaussSum.upsilon_of_ne_zero`, `GaussSum.upsilon_le`, `GaussSum.upsilon_lt`, `GaussSum.neg_one_le_upsilon`: basic arithmetic and bounds for $p^*$ and $\Upsilon_p(z)$.
- `GaussSum.isCyclotomicExtension_rat`, `GaussSum.cycloZeta_spec`, `GaussSum.cycloZeta_pow`, `GaussSum.cycloAddChar_apply`, `GaussSum.isPrimitive_cycloAddChar`, `GaussSum.quadGauss_sq`: cyclotomic structure, primitivity of $\psi_p$, and the square evaluation $g_p^2 = p^*$ for odd primes $p$.
- `GaussSum.galoisAut_cycloZeta`, `GaussSum.galoisAut_cycloAddChar`, `GaussSum.galoisAut_quadGauss`: action of $\sigma_y$ on $\zeta_p$, $\psi_p$, and $g_p$ ($\sigma_y(g_p) = (y/p)\,g_p$).
- `GaussSum.sum_galoisAut_quadGauss_pow_two_mul_add_one_mul_cycloAddChar`, `GaussSum.sum_galoisAut_quadGauss_pow_two_mul_add_one_mul_cycloAddChar_eq_ratCast`, `GaussSum.sum_galoisAut_quadGauss_pow_two_mul_mul_cycloAddChar`, `GaussSum.sum_galoisAut_quadGauss_pow_two_mul_mul_cycloAddChar_eq_ratCast`, `GaussSum.sum_galoisAut_quadGauss_pow_mul_cycloAddChar`, `GaussSum.sum_galoisAut_quadGauss_pow_mul_cycloAddChar_eq_intCast`: Galois trace identities for $g_p^r \psi_p(z)$ across odd, even, and general exponents $r \in \mathbb{N}$.
- `GaussSum.toComplexHom_cycloZeta`, `GaussSum.toComplexHom_cycloAddChar`, `GaussSum.toComplexHom_injective`, `GaussSum.toComplexHom_quadGauss`: properties of the canonical complex embedding $\mathbb{Q}(\zeta_p) \hookrightarrow \mathbb{C}$.

**Sources**: [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Berndt, Evans & Williams 1998](https://openalex.org/W1512374421), *Gauss and Jacobi Sums*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Rademacher's Cocycle Law, Dieter's Three-Term Relation, and Dedekind-Sum Equality Criteria

`PaperLib.NumberTheory.GaussSum.RademacherCocycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaussSum/RademacherCocycle.lean) · 10 public theorems · 0 definitions · 717 lines

This module establishes Rademacher's cocycle composition law for `GaussSum.rademacherPhi` and `GaussSum.rademacherPhiInt` on $\mathrm{SL}_2(\mathbb{Z})$, derives Dieter's three-term relation for classical Dedekind sums, and proves Girstmair's integrality difference criterion, Rademacher's vanishing lemma for $c^2 \equiv -1 \pmod{b}$, and the $2^r$ upper bound on equal Dedekind-sum counts at square-free moduli.

**Main declarations**

- `GaussSum.rademacherPhi_mul_T`, `GaussSum.rademacherPhi_mul_T_inv`, `GaussSum.rademacherPhi_mul_S`, `GaussSum.rademacherPhi_mul`, `GaussSum.rademacherPhiInt_mul`: generator shift laws and Rademacher's composition formula $\Phi(A B) = \Phi(A) + \Phi(B) - 3\,\mathrm{sign}\bigl(c(A)\,c(B)\,c(A B)\bigr)$ on $\mathrm{SL}_2(\mathbb{Z})$.
- `GaussSum.twelve_mul_dedekindSum_three_term`, `GaussSum.twelve_mul_dedekindSum_three_term_natAbs`: Dieter's three-term relation for $12\,s(A, B) = 12\,s(C, D) + 12\,s(R, Q) + \frac{B^2 + D^2 + Q^2}{B D Q} - 3$.
- `GaussSum.twelve_mul_dedekindSum_sub_mem_int_iff`: Jabuka–Robins–Wang / Girstmair integrality criterion $12\,s(c, b) - 12\,s(d, b) \in \mathbb{Z} \iff b \mid (c - d)(c d - 1)$.
- `GaussSum.dedekindSum_eq_zero_of_sq_modEq_neg_one`: Rademacher's vanishing criterion $c^2 \equiv -1 \pmod{b} \implies s(c, b) = 0$.
- `GaussSum.card_dedekindSum_eq_le_two_pow`: upper bound $N(c, b) \le 2^{\omega(b)}$ for square-free moduli $b$.

**Sources**: [Rademacher & Grosswald 1972](https://doi.org/10.5948/upo9781614440161), *Dedekind Sums*; [Apostol 1990](https://doi.org/10.1007/978-1-4612-0999-7), *Modular Functions and Dirichlet Series in Number Theory*


### Finite-Field Trace Additive Characters and Polynomial Exponential Sums

`PaperLib.NumberTheory.GaussSum.TraceExponentialSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaussSum/TraceExponentialSum.lean) · 45 public theorems · 5 definitions · 579 lines

This module develops the canonical trace additive character `FiniteField.traceAddChar` on fields of characteristic `p`, bridges it to Frobenius-invariance of Gauss sums in `TauCeti.NumberTheory.GaussSum.Basic`, establishes complete and punctured character orthogonality relations and constructive coprime power permutations over finite fields, and formalizes univariate polynomial exponential sums (`Polynomial.expSum` and `Polynomial.expSumNeZero`), linear Hasse–Davenport–Weil evaluations, odd-polynomial real-valuedness, and monomial linear independence.

**Main declarations**

- `FiniteField.algebraMap_trace_zmod_eq_sum_pow`, `FiniteField.eq_zero_of_forall_trace_mul_eq_zero`, `FiniteField.exists_trace_mul_ne_zero`, `FiniteField.trace_zmod_surjective`: Frobenius expansion, nondegeneracy, and surjectivity of `Algebra.trace (ZMod p) Fq`.
- `FiniteField.traceAddChar`, `FiniteField.traceAddChar_def`, `FiniteField.traceAddChar_apply`, `FiniteField.traceAddChar_eq_exp`, `FiniteField.star_traceAddChar`, `FiniteField.norm_traceAddChar`, `FiniteField.traceAddChar_eq_one_iff`, `FiniteField.traceAddChar_ne_one`, `FiniteField.isPrimitive_traceAddChar`: the canonical trace additive character $\psi_0 : \mathbb{F}_q \to \mathbb{C}$ and its basic properties.
- `FiniteField.traceAddChar_pow_char`, `FiniteField.gaussSum_pow_char_traceAddChar`: Frobenius invariance $\psi_0(x^p) = \psi_0(x)$ and Gauss-sum invariance $g(\chi^p, \psi_0) = g(\chi, \psi_0)$ via `TauCeti.apply_pow_char_of_trace` and `MulChar.gaussSum_pow_char_left`.
- `FiniteField.sum_traceAddChar_mul`, `FiniteField.sum_erase_zero_traceAddChar_mul`, `FiniteField.sum_units_traceAddChar_mul`: complete and punctured character orthogonality over `Fq`, `Finset.univ.erase 0`, and `Fqˣ`.
- `FiniteField.unitsPowEquiv`, `FiniteField.units_pow_bijective_of_coprime`, `FiniteField.powEquiv`, `FiniteField.pow_bijective_of_coprime`, `FiniteField.sum_erase_zero_traceAddChar_mul_pow`: constructive coprime power automorphisms and permutations on `Fqˣ` and `Fq`, and punctured coprime power character sums.
- `Polynomial.expSum`, `Polynomial.expSumNeZero`, `Polynomial.expSumNeZero_eq_sub`, `Polynomial.expSum_C`, `Polynomial.expSum_zero`, `Polynomial.expSumNeZero_C`, `Polynomial.expSumNeZero_zero`, `Polynomial.expSum_C_mul_X_add_C`, `Polynomial.expSum_of_natDegree_le_one`, `Polynomial.expSum_eq_zero_of_natDegree_eq_one`, `Polynomial.norm_expSum_le_sub_one_mul_sqrt_of_natDegree_eq_one`: polynomial exponential sums, linear evaluations, and the linear Hasse–Davenport–Weil bound.
- `Polynomial.star_expSum_of_eval_neg`, `Polynomial.expSum_im_eq_zero_of_eval_neg`, `Polynomial.coe_re_expSum_of_eval_neg`, `Polynomial.expSum_im_eq_zero_of_comp_neg_X_eq_neg`, `Polynomial.coe_re_expSum_of_comp_neg_X_eq_neg`, `Polynomial.norm_expSum_eq_abs_re_of_eval_neg`: conjugation invariance and real-valuedness of exponential sums of odd polynomials.
- `Polynomial.linearIndependent_X_pow_of_injective`, `Polynomial.linearIndependent_X_pow_fin`: linear independence of monomial families `i ↦ X ^ d i` and `Fin k ↦ X ^ i.val` over `[Ring R]`.

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Berndt, Evans & Williams 1998](https://openalex.org/W1512374421), *Gauss and Jacobi Sums*


### Shifted Nearest-Integer Harmonic Sums and Twisted Unit Gauss Sum Norms

`PaperLib.NumberTheory.GaussSum.TwistedUnitNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaussSum/TwistedUnitNorm.lean) · 18 public theorems · 0 definitions · 648 lines

This module formalizes nearest-integer trigonometric and cotangent inequalities expressed in terms of `Real.distInt`, shifted harmonic sum bounds over $\{1, \dots, N\}$, and refined, uniform, and explicit $q = 3$ upper bounds for the $\ell^1$ frequency norm sum $A_{q,m} = \sum_{j=1}^{p-1} \|S_{q,m}(j)\|$ of twisted unit Gauss sums (`GaussSum.sumNormTwistedUnitGaussSum`).

**Main declarations**

- `GaussSum.abs_sin_pi_mul_eq_distInt`, `GaussSum.abs_cos_pi_mul_eq_distInt`, `GaussSum.abs_cos_div_sin_pi_mul_eq_distInt`, `GaussSum.sin_pi_mul_ne_zero_of_distInt_ne_zero`, `GaussSum.abs_cos_div_sin_pi_mul_le_inv_pi_mul_distInt`: nearest-integer sine, cosine, and cotangent identities and upper bounds for `Real.distInt`.
- `GaussSum.distInt_sub_div_ne_zero_of_coprime`: nonvanishing of $\bigl\|\frac{m}{q} - \frac{j}{p}\bigr\|_{\mathbb{Z}}$ for coprime $p, q$ and $1 \le m < q$.
- `GaussSum.inv_add_add_inv_add_one_sub_le`, `GaussSum.sum_Ico_inv_add_inv_add_one_le_two_mul_log`, `GaussSum.sum_Ico_inv_add_theta_le_two_mul_log`: pointwise and logarithmic shifted harmonic sum inequalities for $\theta \in (0, 1)$.
- `GaussSum.mul_distInt_div_eq_of_le_half`, `GaussSum.mul_distInt_sub_div_eq_of_le_half`, `GaussSum.sum_range_inv_mul_distInt_add_theta_le`, `GaussSum.sum_range_distInt_sub_div_eq`, `GaussSum.sum_range_inv_mul_distInt_le`: evaluation, modular reindexing, and shifted harmonic upper bound for $\sum_{j=0}^{p-1} \frac{1}{p \|m/q - j/p\|_{\mathbb{Z}}}$.
- `GaussSum.sumNormTwistedUnitGaussSum_le_refined`, `GaussSum.sumNormTwistedUnitGaussSum_le_three_add_two_div_pi_mul_log`, `GaussSum.sumNormTwistedUnitGaussSum_lt_three_add_log`, `GaussSum.sumNormTwistedUnitGaussSum_three_le`: refined trigonometric-logarithmic, uniform logarithmic, and explicit $q = 3$ upper bounds for $A_{q,m}$.

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*


### Twisted Unit Gauss Sums and Cotangent Bounds

`PaperLib.NumberTheory.GaussSum.TwistedUnitSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaussSum/TwistedUnitSum.lean) · 26 public theorems · 3 definitions · 521 lines

Flags: 1 formalization caveat

This module formalizes additive character orthogonality and finite Fourier expansions over $\mathbb{Z}/p\mathbb{Z}$, bridges Mathlib's primitive additive character `ZMod.stdAddChar` to the $1$-periodic additive character `CircleMethod.stdExp`, introduces the incomplete bimodular exponential sums (twisted unit Gauss sums) $S_{q,m}(j)$ together with their total nonzero-frequency sum $T_{q,m}$ and $\ell^1$ frequency norm sum $A_{q,m}$, proves the exact cancellation identity $T_{q,m} = -S_{q,m}(0)$, and establishes closed-form trigonometric identities and pointwise cotangent bounds for $S_{q,m}(j)$.

**Main declarations**

- `GaussSum.sum_stdAddChar_mul_eq_ite`, `GaussSum.inv_cast_mul_sum_stdAddChar_mul_sub`, `GaussSum.one_div_mul_sum_stdAddChar_mul_sub`: additive character orthogonality over $\mathbb{Z}/p\mathbb{Z}$.
- `GaussSum.sum_Ico_stdAddChar_mul_of_ne_zero`, `GaussSum.sum_Ico_stdAddChar_neg_mul`, `GaussSum.sum_units_stdAddChar_mul`, `GaussSum.pow_eq_one_div_mul_sum_Ico_sum_stdAddChar`: incomplete and unit character sums and finite Fourier expansion over $\{1, \dots, p - 1\}$.
- `GaussSum.stdExp_nat_mul`, `GaussSum.stdAddChar_intCast_eq_stdExp`, `GaussSum.stdAddChar_natCast_eq_stdExp`, `GaussSum.stdAddChar_eq_stdExp_val`: bridges between `ZMod.stdAddChar` and `CircleMethod.stdExp`.
- `GaussSum.twistedUnitGaussSum`, `GaussSum.sumTwistedUnitGaussSum`, `GaussSum.sumNormTwistedUnitGaussSum`, `GaussSum.sumTwistedUnitGaussSum_eq_neg_twistedUnitGaussSum_zero`: the sums $S_{q,m}(j)$, $T_{q,m}$, and $A_{q,m}$, degenerate evaluations at $p = 1$ and $j = 0$, nonnegativity of $A_{q,m}$, and the exact identity $T_{q,m} = -S_{q,m}(0)$.
- `GaussSum.sum_Ico_stdExp_eq_exp_mul_sin_div_sin`, `GaussSum.twistedUnitGaussSum_natCast_eq_sum_Ico_stdExp`, `GaussSum.twistedUnitGaussSum_natCast_eq_exp_mul_sin_div_sin`, `GaussSum.norm_twistedUnitGaussSum_natCast_le_abs_cos_add_sin_mul_abs_cot`: trigonometric closed-form evaluation and pointwise cotangent bound for $S_{q,m}(j)$.

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*


### Weighted Gauss Sums, Alkan's Identity, Character Orthogonality, and Principal $L$-Values

`PaperLib.NumberTheory.GaussSum.WeightedGaussSum.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaussSum/WeightedGaussSum/Basic.lean) · 56 public theorems · 3 definitions · 1,014 lines

This module develops shifted and power-weighted Dirichlet Gauss sums, Alkan's binomial-Bernoulli $L$-value identity, half-totient parity orthogonality, Jordan totient Euler products, and principal-character $L$-values at positive even integers, formalized under standard Lean axioms:

1. **Shifted Gauss and Ramanujan sums**: `PaperLib.DirichletCharacter.gaussSumAt` and `PaperLib.ZMod.ramanujanSumAt`, together with integer/natural shift identifications, conjugation and reflection laws, and full-period vanishing for nonprincipal characters.
2. **Weighted Gauss sums & Alkan's $L$-value identity**: `PaperLib.DirichletCharacter.weightedGaussSum`, its binomial-Bernoulli expansion into `Polynomial.bernoulli`, Alkan's (2011, Theorem 1) formula for `DirichletCharacter.LFunction` at integers $r \ge 1$ of matching parity, opposite-parity vanishing, and explicit low-degree evaluations ($r = 1, 2, 3, 4$).
3. **Parity counts and orthogonality ($k \ge 3$)**: half-totient cardinality counts and parity-split orthogonality over even and odd characters modulo $k \ge 3$.
4. **Jordan totient Euler products & principal $L$-values $L(2m, \chi_0)$**: prime-factor Euler products for `ArithmeticFunction.jordanTotient`, `PaperLib.DirichletCharacter.LFunction_one_two_mul`, and specializations at $2, 4, 6, 8$.

**Main definitions**

- `PaperLib.DirichletCharacter.gaussSumAt`: shifted Dirichlet Gauss sum $G(z, \chi) = \sum_{m=1}^{k} \chi(m)\,e^{2\pi i m z / k}$.
- `PaperLib.ZMod.ramanujanSumAt`: shifted Ramanujan sum $R_k(z) = \sum_{1 \le m \le k,\,(m, k) = 1} e^{2\pi i m z / k}$.
- `PaperLib.DirichletCharacter.weightedGaussSum`: power-weighted Dirichlet Gauss sum $S(m, \chi) = \sum_{j=1}^{k} (j/k)^m G(j, \chi)$.

**Main results**

- `PaperLib.DirichletCharacter.gaussSumAt_def`, `PaperLib.DirichletCharacter.gaussSumAt_intCast`, `PaperLib.DirichletCharacter.gaussSumAt_natCast`, `PaperLib.DirichletCharacter.gaussSumAt_self_of_ne_one`, `PaperLib.DirichletCharacter.star_gaussSumAt_intCast`, `PaperLib.DirichletCharacter.gaussSumAt_neg_intCast`, `PaperLib.DirichletCharacter.gaussSumAt_inv_intCast`, `PaperLib.DirichletCharacter.gaussSumAt_natCast_sub`.
- `PaperLib.ZMod.ramanujanSumAt_def`, `PaperLib.ZMod.ramanujanSumAt_eq_gaussSumAt_one`, `PaperLib.ZMod.ramanujanSumAt_intCast`, `PaperLib.ZMod.ramanujanSumAt_natCast`, `PaperLib.ZMod.ramanujanSumAt_self`.
- `PaperLib.DirichletCharacter.weightedGaussSum_def`, `PaperLib.DirichletCharacter.weightedGaussSum_zero_eq_zero`, `PaperLib.DirichletCharacter.weightedGaussSum_one_eq_zero_of_even_of_ne_one`, `PaperLib.DirichletCharacter.sum_binom_bernoulli_mul_weightedGaussSum_eq_bernoulli_eval`, `PaperLib.DirichletCharacter.sum_binom_bernoulli_mul_weightedGaussSum_eq_LFunction`, `PaperLib.DirichletCharacter.sum_binom_bernoulli_mul_weightedGaussSum_eq_zero_of_opposite_parity`, `PaperLib.DirichletCharacter.weightedGaussSum_two_eq_weightedGaussSum_one_of_odd`, `PaperLib.DirichletCharacter.LFunction_one_of_odd`, `PaperLib.DirichletCharacter.LFunction_two_of_even`, `PaperLib.DirichletCharacter.LFunction_three_of_odd`, `PaperLib.DirichletCharacter.LFunction_four_of_even_ne_one`, and the even-character $S(3, \chi) = \frac{3}{2} S(2, \chi)$ reduction.
- `PaperLib.DirichletCharacter.card_even_eq_totient_div_two`, `PaperLib.DirichletCharacter.card_odd_eq_totient_div_two`, `PaperLib.DirichletCharacter.two_mul_card_even_eq_totient`, `PaperLib.DirichletCharacter.two_mul_card_odd_eq_totient`, `PaperLib.DirichletCharacter.sum_odd_apply_eq`, `PaperLib.DirichletCharacter.sum_even_apply_eq`, `PaperLib.DirichletCharacter.sum_odd_mul_star_eq`, `PaperLib.DirichletCharacter.sum_even_mul_star_eq`, `PaperLib.DirichletCharacter.sum_odd_natCast_mul_star_eq`, `PaperLib.DirichletCharacter.sum_even_natCast_mul_star_eq`.
- `PaperLib.ArithmeticFunction.jordanTotient_cast_eq_pow_mul_prod_primeFactors`, `PaperLib.ArithmeticFunction.jordanTotient_eq_pow_mul_prod_primeFactors`, `PaperLib.ArithmeticFunction.jordanTotient_eq_pow_mul_prod_primeFactors_real`, `PaperLib.ArithmeticFunction.jordanTotient_eq_pow_mul_prod_primeFactors_complex`.
- `PaperLib.DirichletCharacter.LFunction_one_two_mul`, `PaperLib.DirichletCharacter.LFunction_one_two`, `PaperLib.DirichletCharacter.LFunction_one_four`, `PaperLib.DirichletCharacter.LFunction_one_six`, `PaperLib.DirichletCharacter.LFunction_one_eight`.

**Literature-linked results**

- *theorem, exact match* — Parametric Dirichlet Gauss sums and Ramanujan sums and parity orthogonality (21 declarations; Davenport & Hasse 1935; Alkan 2011)
- *theorem, close match* — Jordan totient identities and character parity sums (14 declarations; Alkan 2011; Alkan 2011)
- *theorem, exact match* — Alkan's binomial-Bernoulli expansion for weighted Gauss sums and L-function special values (21 declarations; Alkan 2011; Alkan 2011)

**Sources**: [Davenport & Hasse 1935](https://doi.org/10.1515/crll.1935.172.151), *Die Nullstellen der Kongruenzzetafunktionen in gewissen zyklischen Fällen*; [Alkan 2011](https://doi.org/10.1016/j.jnt.2011.02.013), *On the mean square average of special values of L-functions*; [Alkan 2011](https://doi.org/10.1007/s11139-010-9292-8), *Values of Dirichlet L-functions, Gauss sums and trigonometric sums*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*


### Power-Weighted Coprime Residue Sums and Weighted Ramanujan Averages

`PaperLib.NumberTheory.GaussSum.WeightedGaussSum.PowerTotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaussSum/WeightedGaussSum/PowerTotient.lean) · 20 public theorems · 1 definitions · 666 lines

This module develops the power-weighted coprime residue sum $\varphi_s(n) = \sum_{\substack{1 \le m \le n \\ \gcd(m, n) = 1}} m^s$ (`PaperLib.ArithmeticFunction.coprimePowSum`) together with its divisor-sum identity, multiplicative Möbius prime-factor evaluations, the sharp closed-form formula for $\varphi_4(n)$, and the quadratic and quartic weighted averages of Ramanujan's sum $c_k(j)$ in terms of Euler's totient $\varphi(k)$ and Jordan's totients $J_2(k), J_4(k)$ under standard Lean axioms:

1. **Power-weighted coprime residue sum**: defines `PaperLib.ArithmeticFunction.coprimePowSum`, establishes its `_def`, `_apply`, `_zero_apply`, `_apply_of_ne_zero`, and `_one` evaluation API, and proves `PaperLib.ArithmeticFunction.coprimePowSum 0 = ArithmeticFunction.totient`.
2. **Divisor-sum and Möbius identities**: proves the gcd-fiber partition identity $\sum_{d \mid n} (n / d)^s \varphi_s(d) = \sum_{j = 1}^n j^s$ and its normalized rational form $\sum_{d \mid n} \varphi_s(d) / d^s = (\sum_{j = 1}^n j^s) / n^s$, as well as $\sum_{d \mid n} d^r \mu(d) = \prod_{p \mid n} (1 - p^r)$ over $\mathbb{Z}$, $\mathbb{Q}$, and $\mathbb{R}$.
3. **Closed form for $\varphi_4(n)$ and $n = 1$ boundary**: establishes `PaperLib.ArithmeticFunction.coprimePowSum_four_eq_of_pos` (and its $\mathbb{R}$-cast form) for $n \ge 1$ with the explicit boundary term $\frac{1}{2}\mathbf{1}_{n = 1}$, deduces the clean formula `PaperLib.ArithmeticFunction.coprimePowSum_four_eq` for $n \ge 2$, and witnesses sharpness at $n = 1$ (`PaperLib.ArithmeticFunction.not_coprimePowSum_four_eq_at_one`, $1 \neq \frac{1}{2}$).
4. **Weighted Ramanujan sums**: evaluates $\sum_{j = 1}^{k - 1} j^2 c_k(j)$ and $\sum_{j = 1}^{k - 1} j^4 c_k(j)$ for $k \ge 2$ (`PaperLib.ArithmeticFunction.sum_Ico_sq_mul_ramanujanSum`, `PaperLib.ArithmeticFunction.sum_Ico_pow_four_mul_ramanujanSum`) via divisor-sum interchange and Faulhaber's formulas, together with $k = 1$ sharpness witnesses.

**Main definitions**

- `PaperLib.ArithmeticFunction.coprimePowSum`: power-weighted coprime residue sum $\varphi_s(n) = \sum_{1 \le m \le n,\, \gcd(m, n) = 1} m^s$.

**Main results**

- `PaperLib.ArithmeticFunction.coprimePowSum_def`, `PaperLib.ArithmeticFunction.coprimePowSum_apply`, `PaperLib.ArithmeticFunction.coprimePowSum_zero_apply`, `PaperLib.ArithmeticFunction.coprimePowSum_apply_of_ne_zero`, `PaperLib.ArithmeticFunction.coprimePowSum_one`, `PaperLib.ArithmeticFunction.coprimePowSum_zero_left`: basic evaluation API for `coprimePowSum`.
- `PaperLib.ArithmeticFunction.sum_divisors_pow_div_mul_coprimePowSum`, `PaperLib.ArithmeticFunction.sum_divisors_coprimePowSum_div_pow`: divisor-sum identities for `coprimePowSum`.
- `PaperLib.ArithmeticFunction.sum_divisors_pow_mul_moebius`, `PaperLib.ArithmeticFunction.sum_divisors_pow_mul_moebius_rat`, `PaperLib.ArithmeticFunction.sum_divisors_pow_mul_moebius_real`: Möbius prime-factor product formulas for $\sum_{d \mid n} d^r \mu(d)$.
- `PaperLib.ArithmeticFunction.coprimePowSum_four_eq_of_pos`, `PaperLib.ArithmeticFunction.coprimePowSum_four_eq_of_pos_real`, `PaperLib.ArithmeticFunction.coprimePowSum_four_eq`, `PaperLib.ArithmeticFunction.coprimePowSum_four_eq_real`, `PaperLib.ArithmeticFunction.not_coprimePowSum_four_eq_at_one`: closed forms for $\varphi_4(n)$ and sharpness at $n = 1$.
- `PaperLib.ArithmeticFunction.sum_Ico_sq_mul_ramanujanSum`, `PaperLib.ArithmeticFunction.sum_Ico_pow_four_mul_ramanujanSum`, `PaperLib.ArithmeticFunction.not_sum_Ico_sq_mul_ramanujanSum_at_one`, `PaperLib.ArithmeticFunction.not_sum_Ico_pow_four_mul_ramanujanSum_at_one`: quadratic and quartic weighted Ramanujan sums for $k \ge 2$ and sharpness at $k = 1$.

**Literature-linked results**

- *theorem, exact match* — Power-weighted coprime residue sums, Mobius divisor identities, and weighted Ramanujan averages (20 declarations; Alkan 2011; Alkan 2011; Apostol 1976)

**Sources**: [Alkan 2011](https://doi.org/10.1016/j.jnt.2011.02.013), *On the mean square average of special values of L-functions*; [Alkan 2011](https://doi.org/10.1007/s11139-010-9292-8), *Values of Dirichlet L-functions, Gauss sums and trigonometric sums*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*


### Power-Weighted Exponential Sums, Cayley Reciprocal-Sine Polynomials, and Trigonometric Sums

`PaperLib.NumberTheory.GaussSum.WeightedGaussSum.TrigSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/GaussSum/WeightedGaussSum/TrigSum.lean) · 55 public theorems · 3 definitions · 1,489 lines

Flags: 1 formalization caveat

This module develops the differentiation and generating-function machinery linking power-weighted exponential sums over $k$-th roots of unity to Bernoulli polynomials, Euler-operator rational functions, and even reciprocal-sine sums over reduced residues modulo $k$, formalized under standard Lean axioms:

1. **Euler-operator differentiation numerators & Leibniz formula**: defines `PaperLib.Polynomial.eulerKernelNum`, evaluates `iteratedDeriv n (fun z ↦ (Complex.exp z - 1)⁻¹) w` when `Complex.exp w ≠ 1` with continuity (`PaperLib.Complex.tendsto_iteratedDeriv_inv_exp_sub_one`), and proves Leibniz differentiation formulas for `∑ j ∈ Icc 1 (k - 1), j^r * exp(±2π i m j / k)` and arbitrary nontrivial $k$-th roots of unity.
2. **Low-degree root-of-unity exponential sums**: closed forms for `∑ j ∈ Icc 1 (k - 1), j^r * α^j` and `j^r * (α⁻¹)^j` for `r = 1, 2, 3, 4` when `α^k = 1`, `α ≠ 1`.
3. **Cayley ratio, $Y$-polynomial identity & Bernoulli-root collapse**: defines `PaperLib.Complex.cayleySinRatio` and `PaperLib.Polynomial.sinSqDerivPoly`, proves `PaperLib.Polynomial.eulerKernelNum_two_mul_sub_one_eq_sinSqDerivPoly`, and derives `PaperLib.Complex.sum_bernoulli_eval_mul_root` via formal power series.
4. **Even reciprocal-sine sums, $Y$-power sums & reflection vanishing**: evaluates `∑_{(m,k)=1} P_p(sin⁻²(πm/k))` via `PaperLib.DirichletCharacter.LFunction_one_two_mul`, proves Jordan totient rationality for general `p ≥ 1`, gives explicit formulas for `sin⁻²ᵖ(πm/k)` and `Y(m)^p` (`p = 1, 2, 3, 4`), and proves odd-cosine/cotangent reflection vanishing.

**Main definitions**

- `PaperLib.Polynomial.eulerKernelNum`: Euler-operator differentiation numerator polynomials in `ℚ[X]`.
- `PaperLib.Complex.cayleySinRatio`: Cayley rational map `z ↦ -4 * z / (z - 1) ^ 2`.
- `PaperLib.Polynomial.sinSqDerivPoly`: recursive $Y$-polynomials `P_p(Y) ∈ ℚ[Y]`.

**Main results**

- `PaperLib.Polynomial.eulerKernelNum_def`, `PaperLib.Polynomial.eulerKernelNum_zero`, `PaperLib.Polynomial.eulerKernelNum_succ`, `PaperLib.Polynomial.eulerKernelNum_one`, `PaperLib.Polynomial.eulerKernelNum_two`, `PaperLib.Polynomial.eulerKernelNum_three`.
- `PaperLib.Complex.iteratedDeriv_inv_exp_sub_one`, `PaperLib.Complex.tendsto_iteratedDeriv_inv_exp_sub_one`, `PaperLib.Complex.sum_Icc_pow_mul_exp_eq_iteratedDeriv`, `PaperLib.Complex.sum_Icc_pow_mul_exp_neg_eq_iteratedDeriv`, `PaperLib.Complex.sum_Icc_pow_mul_root_eq_eulerKernelNum`, `PaperLib.Complex.sum_Icc_pow_mul_inv_root_eq_eulerKernelNum`.
- `PaperLib.Complex.sum_Icc_one_mul_root`, `PaperLib.Complex.sum_Icc_one_mul_inv_root`, `PaperLib.Complex.sum_Icc_one_mul_inv_root_eq_neg_mul`, `PaperLib.Complex.sum_Icc_sq_mul_root`, `PaperLib.Complex.sum_Icc_sq_mul_inv_root`, `PaperLib.Complex.sum_Icc_sq_mul_inv_root_eq_sub`, `PaperLib.Complex.sum_Icc_cube_mul_root`, `PaperLib.Complex.sum_Icc_cube_mul_inv_root`, `PaperLib.Complex.sum_Icc_pow_four_mul_root`, `PaperLib.Complex.sum_Icc_pow_four_mul_inv_root`.
- `PaperLib.Complex.cayleySinRatio_def`, `PaperLib.Complex.cayleySinRatio_zero`, `PaperLib.Complex.cayleySinRatio_one`, `PaperLib.Complex.cayleySinRatio_inv`, `PaperLib.Complex.cayleySinRatio_exp`, `PaperLib.Complex.cayleySinRatio_exp_two_pi_mul_div`.
- `PaperLib.Polynomial.sinSqDerivPoly_def`, `PaperLib.Polynomial.sinSqDerivPoly_zero`, `PaperLib.Polynomial.sinSqDerivPoly_one`, `PaperLib.Polynomial.sinSqDerivPoly_succ`, `PaperLib.Polynomial.sinSqDerivPoly_two`, `PaperLib.Polynomial.sinSqDerivPoly_three`, `PaperLib.Polynomial.sinSqDerivPoly_four`, `PaperLib.Polynomial.sinSqDerivPoly_eval_zero`, `PaperLib.Polynomial.sinSqDerivPoly_ne_zero`, `PaperLib.Polynomial.sinSqDerivPoly_natDegree`, `PaperLib.Polynomial.sinSqDerivPoly_leadingCoeff`, `PaperLib.Polynomial.eulerKernelNum_two_mul_sub_one_eq_sinSqDerivPoly`.
- `PaperLib.Complex.sum_range_bernoulli_eval_mul_root`, `PaperLib.Complex.sum_bernoulli_eval_mul_root`, `PaperLib.Complex.sum_coprime_aeval_sinSqDerivPoly_eq_LFunction`, `PaperLib.Real.sum_coprime_aeval_sinSqDerivPoly`, `PaperLib.Real.exists_coeffs_sum_coprime_inv_sin_pow`.
- `PaperLib.Real.sum_coprime_inv_sin_sq`, `PaperLib.Real.sum_coprime_inv_sin_pow_four`, `PaperLib.Real.sum_coprime_inv_sin_pow_six`, `PaperLib.Real.sum_coprime_inv_sin_pow_eight`, `PaperLib.Complex.sum_coprime_root_Y_pow_one`, `PaperLib.Complex.sum_coprime_root_Y_pow_two`, `PaperLib.Complex.sum_coprime_root_Y_pow_three`, `PaperLib.Complex.sum_coprime_root_Y_pow_four`, `PaperLib.Real.sum_coprime_cos_pow_div_sin_pow_eq_zero`, `PaperLib.Real.sum_coprime_cot_eq_zero`.

**Literature-linked results**

- *theorem, exact match* — Cayley reciprocal-sine rational maps and polynomial derivatives at roots of unity (20 declarations; Alkan 2011; Alkan 2011)
- *theorem, exact match* — Euler-kernel generating functions, Bernoulli-polynomial sums, and reciprocal-sine power sums (35 declarations; Alkan 2011; Berndt & Evans 1979)

**Sources**: [Alkan 2011](https://doi.org/10.1007/s11139-010-9292-8), *Values of Dirichlet L-functions, Gauss sums and trigonometric sums*; [Alkan 2011](https://doi.org/10.1016/j.jnt.2011.02.013), *On the mean square average of special values of L-functions*; [Berndt & Evans 1979](https://doi.org/10.1215/ijm/1256048104), *Sums of Gauss, Eisenstein, Jacobi, Jacobsthal, and Brewer*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*


