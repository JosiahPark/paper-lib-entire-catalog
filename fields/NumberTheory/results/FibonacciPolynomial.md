# Fibonacci Polynomial

Area `PaperLib.NumberTheory.FibonacciPolynomial` of DeepMind's PaperLib: 12 modules, 456 public theorems, 33 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 24 | Fibonacci Polynomials and Their Laplace Transforms |
| `CharTwo` | 37 | Divisibility and Characteristic-Two Identities for Fibonacci Polynomials |
| `ChebyshevRoots` | 57 | Pell Polynomials, Formal Derivatives, Chebyshev Bridges, and Trigonometric Roots |
| `ChebyshevTrigSum` | 31 | Chebyshev Special Evaluations and Twisted Discrete-Circle Trigonometric Sums |
| `Fibonomial` | 71 | Generalized Fibonomial Coefficients and $(s, t)$-Catalan Numbers |
| `HoggattBicknellRoots` | 15 | Chebyshev Bridges and Hoggatt–Bicknell Complex Root Loci for Fibonacci and Lucas Polynomials |
| `JacobsthalIdentities` | 16 | Jacobsthal and Fibonacci Recurrence Identities |
| `Leonardo` | 30 | Leonardo Polynomials, Chebyshev Representations, and Binet Identities |
| `Lucas` | 92 | Lucas Polynomials, Two-Sided Integer Extensions, and Companion Sequences |
| `Multistep` | 35 | Multistep Fibonacci Sequences and Ordinary Generating Functions |
| `Roots` | 22 | Roots of Fibonacci Polynomials |
| `ThirdOrderJacobsthal` | 26 | Third-Order Jacobsthal Numbers and Polynomials |

### Fibonacci Polynomials and Their Laplace Transforms

`PaperLib.NumberTheory.FibonacciPolynomial.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FibonacciPolynomial/Basic.lean) · 24 public theorems · 1 definitions · 379 lines

This module develops the basic algebraic theory of the **Fibonacci polynomials** `Polynomial.fibonacciPoly R n` over an arbitrary semiring `R`, together with the evaluation of the Laplace transform at $s = 1$ of real polynomials and of the Fibonacci polynomials $F_n \in \mathbb{R}[X]$.

**Main declarations**

- `Polynomial.fibonacciPoly`: recursive definition of the Fibonacci polynomials over a semiring `R`, with base-value lemmas `Polynomial.fibonacciPoly_zero`, `Polynomial.fibonacciPoly_one`, `Polynomial.fibonacciPoly_add_two`, `Polynomial.fibonacciPoly_two`, `Polynomial.fibonacciPoly_three`, and `Polynomial.fibonacciPoly_four`.
- `Polynomial.map_fibonacciPoly`, `Polynomial.eval_one_fibonacciPoly`: compatibility with semiring homomorphisms and specialization at $1$ to `Nat.fib`.
- `Polynomial.monic_fibonacciPoly`, `Polynomial.natDegree_fibonacciPoly`, `Polynomial.fibonacciPoly_ne_zero`: monicity, degree, and nonvanishing over nontrivial semirings.
- `Polynomial.coeff_fibonacciPoly_succ`, `Polynomial.coeff_fibonacciPoly_succ_sub_two_mul`, `Polynomial.fibonacciPoly_succ_eq_sum`: explicit binomial coefficient and sum expansions.
- `Polynomial.integrableOn_exp_neg_mul_pow_Ioi`, `Polynomial.integral_exp_neg_mul_pow_Ioi`, `Polynomial.integrableOn_exp_neg_mul_eval_Ioi`, `Polynomial.integral_exp_neg_mul_eval_Ioi`, `Polynomial.integral_exp_neg_mul_eval_Ioi_eq_sum_range`: integrability and Laplace transform at $s = 1$ for monomials and real polynomials.
- `Polynomial.factorial_dvd_factorial_sub_of_le_div_two`, `Polynomial.choose_mul_factorial_eq_div`: factorial divisibility and binomial-factorial simplification.
- `Polynomial.integral_exp_neg_mul_fibonacciPoly_Ioi_zero`, `Polynomial.integral_exp_neg_mul_fibonacciPoly_Ioi_eq_sum_nat`, `Polynomial.integral_exp_neg_mul_fibonacciPoly_Ioi_eq_sum_div`: evaluation of $\int_0^\infty e^{-t} F_n(t)\,dt$ as an exact natural-number sum and as a real sum of factorial ratios.

**Literature-linked results**

- *theorem, exact match* — Laplace transform integrals of powers and Fibonacci polynomials on [0, infinity) with explicit combinatorial sum formulas. (10 declarations; Amdeberhan, Chen, Moll & Sagan 2014; Szegő 1939; Askey 1975)
- *theorem, exact match* — Fibonacci polynomials F_n(X), recurrence, monicity, degree, and explicit binomial coefficient representation. (14 declarations; Webb & Parberry 1969; Hoggatt & Bicknell 1973; Horadam 1965)

**Sources**: [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Amdeberhan, Chen, Moll & Sagan 2014](https://doi.org/10.1007/s00026-014-0242-9), *Generalized Fibonacci Polynomials and Fibonomial Coefficients*; [Szegő 1939](https://doi.org/10.1090/coll/023), *Orthogonal Polynomials*; [Askey 1975](https://doi.org/10.1137/1.9781611970470), *Orthogonal Polynomials and Special Functions*; [Webb & Parberry 1969](https://doi.org/10.1080/00150517.1969.12431125), *Divisibility Properties of Fibonacci Polynomials*; [Hoggatt & Bicknell 1973](https://doi.org/10.1080/00150517.1973.12430825), *Roots of Fibonacci Polynomials*; [Horadam 1965](https://doi.org/10.1080/00150517.1965.12431416), *Basic Properties of a Certain Generalized Sequence of Numbers*


### Divisibility and Characteristic-Two Identities for Fibonacci Polynomials

`PaperLib.NumberTheory.FibonacciPolynomial.CharTwo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FibonacciPolynomial/CharTwo.lean) · 37 public theorems · 3 definitions · 1,449 lines

This module establishes the general divisibility theory of the Fibonacci polynomials `Polynomial.fibonacciPoly R n` over commutative rings and fields, derives closed-form square identities for $F_{2^k \pm 1}(X)$ over commutative rings of characteristic $2$, and proves non-coprimality theorems for self-conjugate translates $F_n(X + 1)$ over $\mathbb{F}_2$.

**Main declarations**

- `Polynomial.fibonacciPoly_eq_lucasU`, `Polynomial.fibonacciPoly_sq_sub_mul`, `Polynomial.isCoprime_fibonacciPoly_succ`, `Polynomial.fibonacciPoly_add_one`, `Polynomial.fibonacciPoly_dvd_fibonacciPoly_mul`, `Polynomial.fibonacciPoly_dvd_of_dvd`, `Polynomial.fibonacciPoly_dvd_iff_dvd_of_irreducible`: general commutative-ring and field divisibility theory for Fibonacci polynomials.
- `Polynomial.fibonacciPoly_two_mul_charTwo`, `Polynomial.fibonacciPoly_two_mul_add_one`, `Polynomial.fibonacciPoly_two_pow_charTwo`, `Polynomial.fibHalfSub`, `Polynomial.fibHalfAdd`, `Polynomial.monic_fibHalfSub`, `Polynomial.natDegree_fibHalfSub`, `Polynomial.monic_fibHalfAdd`, `Polynomial.natDegree_fibHalfAdd`, `Polynomial.fibonacciPoly_two_pow_sub_one_eq_sq`, `Polynomial.fibonacciPoly_two_pow_add_one_eq_sq`, `Polynomial.fibHalfAdd_mul_fibHalfSub`, `Polynomial.fibonacciPoly_two_pow_add_mul_sub`: characteristic-two square identities and telescoping product formula.
- `Polynomial.fibonacciPoly_two_pow_add_mul_sub_eq_prod_irreducibles`, `Polynomial.IsSelfConjugate`, `Polynomial.isSelfConjugate_iff`, `Polynomial.comp_X_add_one_involutive`, `Polynomial.not_isSelfConjugate_of_odd_natDegree_charTwo`, `Polynomial.not_isUnit_gcd_fibonacciPoly_two_pow_sub_one`, `Polynomial.not_isUnit_gcd_fibonacciPoly_five`, `Polynomial.not_isUnit_gcd_fibonacciPoly_two_pow_add_one`, `Polynomial.not_isUnit_gcd_fibonacciPoly_two_pow_sub_one_add_one`: $\mathbb{F}_2$ divisor factorization, self-conjugacy obstruction, and non-unit $\gcd$ theorems.

**Literature-linked results**

- *theorem, close match* — Half-degree factor polynomials fibHalfAdd/fibHalfSub, self-conjugate X -> X + 1 symmetry over F_2[X], and reducibility tests. (23 declarations; Lidl & Niederreiter 1994; Webb & Parberry 1969)
- *theorem, exact match* — Strong divisibility gcd(F_m, F_n) = F_{gcd(m,n)}, characteristic-2 Frobenius squaring, and prime-index irreducibility criteria. (14 declarations; Webb & Parberry 1969; Everest, van der Poorten, Shparlinski & Ward 2003)

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Lidl & Niederreiter 1994](https://doi.org/10.1017/cbo9781139172769), *Introduction to Finite Fields and their Applications*; [Webb & Parberry 1969](https://doi.org/10.1080/00150517.1969.12431125), *Divisibility Properties of Fibonacci Polynomials*; [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*


### Pell Polynomials, Formal Derivatives, Chebyshev Bridges, and Trigonometric Roots

`PaperLib.NumberTheory.FibonacciPolynomial.ChebyshevRoots` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FibonacciPolynomial/ChebyshevRoots.lean) · 57 public theorems · 2 definitions · 1,125 lines

This module extends `PaperLib.NumberTheory.FibonacciPolynomial.Lucas` with the algebraic and analytic theory of the **Pell** and **Pell–Lucas polynomials** (`Polynomial.pellPoly`, `Polynomial.pellLucasPoly`), degree and formal derivative formulas for `Polynomial.lucasPoly` and `Polynomial.fibonacciPoly`, bridges to the Chebyshev polynomials `Polynomial.Chebyshev.T` and `Polynomial.Chebyshev.U` over `ℂ` and at `3`, and the complex trigonometric root factorizations of Fibonacci and Lucas polynomials over `ℝ[X]`:

- Positivity, parity, and lower bounds `Nat.pell_pos`, `Nat.pell_ne_zero`, `Nat.pellLucas_pos`, `Nat.two_lt_pellLucas`, and `Nat.even_pellLucas`.
- Recursive definitions `Polynomial.pellPoly` and `Polynomial.pellLucasPoly`, base-change invariance, $2X$-composition identities `P_n(X) = F_n(2X)` and `Q_n(X) = L_n(2X)`, and arithmetic specializations at $1$.
- Monicity, degree, and nonvanishing of `lucasPoly`, linear companion and norm identities $L_n(X)^2 - (X^2 + 4) F_n(X)^2 = 4 (-1)^n$, and formal derivative formulas $L_n'(X) = n F_n(X)$ and $(X^2 + 4) F_n'(X) = n L_n(X) - X F_n(X)$.
- Bridges to Chebyshev polynomials `Polynomial.Chebyshev.T` and `Polynomial.Chebyshev.U` over $\mathbb{C}$ and at $3$, parity laws, purely imaginary trigonometric roots, monic quadratic product factorizations over $\mathbb{R}[X]$, and nonvanishing on $\mathbb{R} \setminus \{0\}$.

**Main declarations**

- `Nat.pell_pos`, `Nat.pell_ne_zero`, `Nat.pellLucas_pos`, `Nat.two_lt_pellLucas`, `Nat.even_pellLucas`: positivity, lower bounds, and evenness of Pell and Pell–Lucas numbers.
- `Polynomial.pellPoly`, `Polynomial.pellLucasPoly`: Pell polynomials $P_n(X)$ and Pell–Lucas polynomials $Q_n(X)$ over a semiring $R$.
- `Polynomial.map_pellPoly`, `Polynomial.map_pellLucasPoly`, `Polynomial.pellPoly_eq_comp_two_mul_X`, `Polynomial.pellLucasPoly_eq_comp_two_mul_X`, `Polynomial.eval_pellPoly`, `Polynomial.eval_pellLucasPoly`, `Polynomial.eval_one_pellPoly`, `Polynomial.eval_one_pellLucasPoly`: base-change invariance, $2X$-composition identities, and arithmetic specializations at $1$.
- `Polynomial.monic_lucasPoly`, `Polynomial.natDegree_lucasPoly`, `Polynomial.lucasPoly_ne_zero`, `Polynomial.two_mul_fibonacciPoly_succ_eq`, `Polynomial.lucasPoly_sq_sub_mul_fibonacciPoly_sq`, `Polynomial.derivative_lucasPoly`, `Polynomial.X_sq_add_four_mul_derivative_fibonacciPoly`, `Polynomial.eval_derivative_fibonacciPoly_real`: degree, companion, norm, and derivative laws.
- `Polynomial.eval_lucasPoly_two_mul_complex`, `Polynomial.eval_pellLucasPoly_complex`, `Polynomial.pellLucas_complex_eq_chebyshev_T_I`, `Polynomial.eval_fibonacciPoly_two_mul_complex`, `Polynomial.eval_pellPoly_complex`, `Polynomial.pell_complex_eq_chebyshev_U_I`, `Polynomial.two_mul_chebyshev_T_eval_three`, `Polynomial.chebyshev_T_eval_three_real`, `Polynomial.two_mul_chebyshev_U_eval_three`, `Polynomial.chebyshev_U_eval_three_real`: Chebyshev bridges over $\mathbb{C}$ and evaluations at $3$.
- `Polynomial.fibonacciPoly_two_mul_eq_prod`, `Polynomial.fibonacciPoly_two_mul_add_one_eq_prod`, `Polynomial.lucasPoly_two_mul_eq_prod`, `Polynomial.lucasPoly_two_mul_add_one_eq_prod`, `Polynomial.eval_fibonacciPoly_real_ne_zero`, `Polynomial.eval_lucasPoly_real_ne_zero`: complex trigonometric roots, quadratic factorizations in $\mathbb{R}[X]$, and nonvanishing on nonzero reals.

**Literature-linked results**

- *theorem, exact match* — Pell and Pell-Lucas polynomials via X -> 2X substitution, scalar specialization, and complex Chebyshev bridges. (27 declarations; Horadam 1971; Koshy 2001)
- *theorem, exact match* — Derivative-norm identities, purely imaginary roots, real nonvanishing, and Chebyshev T/U product factorizations. (30 declarations; Hoggatt & Bicknell 1973; Askey 1975; Koshy 2001)

**Sources**: [Szegő 1939](https://doi.org/10.1090/coll/023), *Orthogonal Polynomials*; [Horadam 1971](https://doi.org/10.1080/00150517.1971.12431004), *Pell Identities*; [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Hoggatt & Bicknell 1973](https://doi.org/10.1080/00150517.1973.12430825), *Roots of Fibonacci Polynomials*; [Askey 1975](https://doi.org/10.1137/1.9781611970470), *Orthogonal Polynomials and Special Functions*


### Chebyshev Special Evaluations and Twisted Discrete-Circle Trigonometric Sums

`PaperLib.NumberTheory.FibonacciPolynomial.ChebyshevTrigSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FibonacciPolynomial/ChebyshevTrigSum.lean) · 31 public theorems · 0 definitions · 938 lines

This module develops the Laurent-polynomial evaluations, double-argument identities, golden-ratio specializations (using Binet's Lucas formula `PaperLib.Real.coe_lucas_eq` from `PaperLib.NumberTheory.LucasLehmer.LucasNumber`), and discrete-circle resolvent summation formulas for the Chebyshev polynomials of the first and second kinds (`Polynomial.Chebyshev.T` and `Polynomial.Chebyshev.U`):

1. **Laurent evaluations (`Polynomial.Chebyshev.T_eval_half_add_inv`, `Polynomial.Chebyshev.sub_inv_mul_U_eval_half_add_inv`)**: over any field `K` of characteristic different from `2`, evaluating `T K n` and `U K n` at `(q + q⁻¹) / 2` for `q ≠ 0` and `n : ℤ` produces `(q ^ n + q ^ (-n)) / 2` and `(q ^ (n + 1) - q ^ (-(n + 1))) / (q - q⁻¹)`.
2. **Double-argument and Pell identities**: over any commutative ring `R` and for all `n : ℤ`, `(T R n).comp (2 * X ^ 2 - 1) = T R (2 * n)`, `T R n ^ 2 - (X ^ 2 - 1) * U R (n - 1) ^ 2 = 1`, `X * (U R (n - 1)).comp (2 * X ^ 2 - 1) = T R n * U R (n - 1)`, and `T R n * (1 - (T R n).comp (2 * X ^ 2 - 1)) = -2 * X * (X ^ 2 - 1) * U R (n - 1) * (U R (n - 1)).comp (2 * X ^ 2 - 1)`.
3. **Golden-ratio evaluations**: closed forms for `T ℝ n` and `U ℝ n` at `3 / 2`, `7 / 2`, `√5 / 2`, `√5`, `(Nat.lucas (2 * m) : ℝ) / 2`, and `√5 * (Nat.fib r : ℝ) / 2` (for odd `r`) in terms of Fibonacci and Lucas numbers.
4. **Twisted discrete-circle resolvent sum and hyperbolic cosine kernel sum**: closed forms for `(1 / m) * ∑ j ∈ Finset.range m, exp (2πi j ℓ / m) / (s + 2 sin²(π(j + β)/m))` (`0 ≤ ℓ ≤ m`), its untwisted `β = 0` specialization, and the real kernel average `(1 / m) * ∑ j ∈ Finset.range m, cos (2ℓjπ / m) / (cosh λ - cos (2jπ / m))`.

**Main declarations**

- `Polynomial.Chebyshev.T_eval_half_add_inv`, `Polynomial.Chebyshev.sub_inv_mul_U_eval_half_add_inv`: Laurent evaluations of `T` and `U` at `(q + q⁻¹) / 2`.
- `Polynomial.Chebyshev.T_comp_two_mul_X_sq_sub_one`, `Polynomial.Chebyshev.T_sq_sub_mul_U_sq`, `Polynomial.Chebyshev.X_mul_U_comp_two_mul_X_sq_sub_one`, `Polynomial.Chebyshev.T_mul_one_sub_T_comp_two_mul_X_sq_sub_one`, `Polynomial.Chebyshev.T_eval_mul_one_sub_T_eval_two_mul_sq_sub_one`: double-argument and Pell identities for Chebyshev polynomials over arbitrary commutative rings.
- `Polynomial.Chebyshev.T_eval_half_lucas_two_mul`, `Polynomial.Chebyshev.U_eval_half_lucas_two_mul`, `Polynomial.Chebyshev.T_eval_three_halves`, `Polynomial.Chebyshev.U_eval_three_halves`, `Polynomial.Chebyshev.T_eval_seven_halves`, `Polynomial.Chebyshev.U_eval_seven_halves`, `Polynomial.Chebyshev.T_eval_odd_power_goldenRatio`, `Polynomial.Chebyshev.U_eval_odd_power_goldenRatio`, `Polynomial.Chebyshev.T_eval_sqrt_five_div_two`, `Polynomial.Chebyshev.T_eval_sqrt_five_div_two_of_even`, `Polynomial.Chebyshev.T_eval_sqrt_five_div_two_of_odd`, `Polynomial.Chebyshev.U_eval_sqrt_five_div_two`, `Polynomial.Chebyshev.U_eval_sqrt_five_div_two_of_even`, `Polynomial.Chebyshev.U_eval_sqrt_five_div_two_of_odd`, `Polynomial.Chebyshev.T_eval_sqrt_five`, `Polynomial.Chebyshev.T_eval_sqrt_five_of_even`, `Polynomial.Chebyshev.T_eval_sqrt_five_of_odd`, `Polynomial.Chebyshev.U_eval_sqrt_five`, `Polynomial.Chebyshev.U_eval_sqrt_five_of_even`, `Polynomial.Chebyshev.U_eval_sqrt_five_of_odd`: golden-ratio special evaluations.
- `Polynomial.Chebyshev.add_two_mul_sin_sq_ne_zero_of_T_eval_ne`, `Polynomial.Chebyshev.sum_twisted_circle_resolvent`, `Polynomial.Chebyshev.sum_circle_resolvent`, `Polynomial.Chebyshev.sum_cos_div_cosh_sub_cos`: nonvanishing of twisted discrete-circle denominators, the twisted and untwisted discrete-circle Chebyshev resolvent sums, and the hyperbolic cosine kernel sum.

**Literature-linked results**

- *theorem, close match* — Chebyshev composition and square identities, quadratic algebraic evaluations, and closed-form trigonometric resolvent sums. (29 declarations; Szegő 1939; Hoggatt & Bicknell 1973; Koshy 2001)

**Sources**: [Askey 1975](https://doi.org/10.1137/1.9781611970470), *Orthogonal Polynomials and Special Functions*; [Szegő 1939](https://doi.org/10.1090/coll/023), *Orthogonal Polynomials*; [Hoggatt & Bicknell 1973](https://doi.org/10.1080/00150517.1973.12430825), *Roots of Fibonacci Polynomials*; [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*


### Generalized Fibonomial Coefficients and $(s, t)$-Catalan Numbers

`PaperLib.NumberTheory.FibonacciPolynomial.Fibonomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FibonacciPolynomial/Fibonomial.lean) · 71 public theorems · 8 definitions · 1,334 lines

Flags: 4 formalization caveats

This module develops the algebraic and analytic theory of the characteristic roots $\varphi_{s,t}$, $\varphi'_{s,t}$ and root ratio $q = \varphi'_{s,t} / \varphi_{s,t}$ of the two-parameter Horadam recurrence $w_{n+2} = s w_{n+1} + t w_n$, together with the complex-indexed generalized Fibonacci numbers $\{\alpha\}_{s,t}$, $(s, t)$-Fibonacci factorials $\{n\}_{s,t}!$, generalized Fibonomial coefficients $\left\{\begin{smallmatrix}\alpha\\k\end{smallmatrix}\right\}_{s,t}$, natural-index Fibonomial coefficients $\left\{\begin{smallmatrix}n\\k\end{smallmatrix}\right\}_{s,t}$, and $(s, t)$-Catalan numbers $C_{\{n\}}$.

**Main declarations**

- `LucasSequence.fibConst`, `LucasSequence.fibConstConj`, `LucasSequence.fibRatio`, `LucasSequence.genFib`, `LucasSequence.fibFactorial`, `LucasSequence.genFibonomial`, `LucasSequence.fibonomial`, `LucasSequence.stCatalan`: core definitions with `_def` and `@[simp]` boundary APIs.
- `LucasSequence.fibConst_add_fibConstConj`, `LucasSequence.fibConst_sub_fibConstConj`, `LucasSequence.fibConst_mul_fibConstConj`, `LucasSequence.fibConstConj_eq_neg_div`, `LucasSequence.fibConst_sq_sub`, `LucasSequence.fibRatio_mul_fibConst_sq`: characteristic-root relations over $\mathbb{C}$.
- `LucasSequence.fibConst_real_eq`, `LucasSequence.fibConstConj_real_eq`, `LucasSequence.fibConst_pos_of_real`, `LucasSequence.fibConst_ne_zero_of_real`, `LucasSequence.norm_fibRatio_lt_one_of_real`, `LucasSequence.fibConst_sub_fibConstConj_ne_zero_of_real`, `LucasSequence.lucasU_ne_zero_of_real`: real hyperbolic specializations.
- `LucasSequence.genFib_natCast`, `LucasSequence.genFib_neg_cpow_of_real`, `LucasSequence.genFib_neg_of_real`, `LucasSequence.genFib_eq_sub_qPow`, `LucasSequence.genFib_eq_sub_qPow_of_real`: Binet, reflection, and $q$-power identities.
- `LucasSequence.fibonomial_eq_fibFactorial_div`, `LucasSequence.fibonomial_self_of_ne`, `LucasSequence.fibonomial_symm`, `LucasSequence.fibonomial_eq_qBinom`, `LucasSequence.fibonomial_two_mul_self_eq_qBinom`, `LucasSequence.qBinom_two_mul_self_eq_qPochhammer`, `LucasSequence.genFibonomial_eq_qPochhammer`, `LucasSequence.genFibonomial_half_eq_qPochhammer`, `LucasSequence.genFibonomial_half_eq_qBinom_div_qPochhammer`, `LucasSequence.genFibonomial_half_eq_fibonomial_div_qPochhammer`, `LucasSequence.genFibonomial_half_succ_eq_stCatalan_div_qPochhammer`, `LucasSequence.genFibonomial_neg_half_eq_qPochhammer`, `LucasSequence.genFibonomial_neg_half_eq_qBinom_div_qPochhammer`, `LucasSequence.genFibonomial_neg_half_eq_fibonomial_div_qPochhammer`, `LucasSequence.stCatalan_eq_qBinom`, `LucasSequence.stCatalan_eq_qPochhammer`: $q$-binomial and $q$-Pochhammer factorizations for Fibonomials and $(s, t)$-Catalan numbers.
- `LucasSequence.fibonomial_one_one_four_two`, `LucasSequence.stCatalan_one_one_two`, `LucasSequence.fibonomial_three_neg_two_four_two`, `LucasSequence.stCatalan_three_neg_two_two`, `LucasSequence.genFib_two_neg_one_one_ne_lucasU`, `LucasSequence.norm_fibRatio_two_neg_one`, `LucasSequence.genFibonomial_one_zero_one_one_ne`: concrete evaluations and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Characteristic root ratios, generalized Lucas numbers, fibonomial coefficients, strong-Catalan quotients, and q-binomial/q-Pochhammer bridges. (71 declarations; Gould 1969; Amdeberhan, Chen, Moll & Sagan 2014; Horadam 1965)

**Sources**: [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Gould 1969](https://doi.org/10.1080/00150517.1969.12431177), *The Bracket Function and Fontené-Ward Generalized Binomial Coefficients With Application to Fibonomial Coefficients*; [Amdeberhan, Chen, Moll & Sagan 2014](https://doi.org/10.1007/s00026-014-0242-9), *Generalized Fibonacci Polynomials and Fibonomial Coefficients*; [Horadam 1965](https://doi.org/10.1080/00150517.1965.12431416), *Basic Properties of a Certain Generalized Sequence of Numbers*


### Chebyshev Bridges and Hoggatt–Bicknell Complex Root Loci for Fibonacci and Lucas Polynomials

`PaperLib.NumberTheory.FibonacciPolynomial.HoggattBicknellRoots` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FibonacciPolynomial/HoggattBicknellRoots.lean) · 15 public theorems · 0 definitions · 374 lines

This module develops zero-evaluation, Cassini, and mutual linear relations for the Fibonacci and Lucas polynomials `Polynomial.fibonacciPoly R n` and `Polynomial.lucasPoly R n`, establishes their polynomial and pointwise bridges over `ℂ` to the Vieta–Lucas and Vieta–Fibonacci Chebyshev polynomials `Polynomial.Chebyshev.C ℂ n` and `Polynomial.Chebyshev.S ℂ n`, and proves the Hoggatt–Bicknell trigonometric complex root formulas and root-multiset classification.

**Main declarations**

- `Polynomial.lucasPoly_four`, `Polynomial.eval_zero_lucasPoly`, `Polynomial.lucasPoly_add_one_eq_add`, `Polynomial.lucasPoly_add_one_eq`: explicit fourth Lucas polynomial, zero-evaluation, and mutual Fibonacci–Lucas linear relations over a semiring `R`.
- `Polynomial.fibonacciPoly_add_two_mul_sub_sq`: Cassini's identity `F_{n+2}(X) F_n(X) - F_{n+1}(X)^2 = (-1)^{n+1}` over a commutative ring `R`.
- `Polynomial.neg_I_pow_mul_lucasPoly_comp_I_mul_X`, `Polynomial.neg_I_pow_mul_fibonacciPoly_succ_comp_I_mul_X`, `Polynomial.neg_I_pow_mul_eval_lucasPoly_I_mul`, `Polynomial.neg_I_pow_mul_eval_fibonacciPoly_succ_I_mul`: polynomial and evaluation bridges to `Polynomial.Chebyshev.C` and `Polynomial.Chebyshev.S` over `ℂ`.
- `Polynomial.eval_fibonacciPoly_two_mul_I_mul_cos_eq_zero`, `Polynomial.eval_fibonacciPoly_two_mul_I_mul_sin_even_eq_zero`, `Polynomial.eval_fibonacciPoly_two_mul_I_mul_sin_odd_eq_zero`, `Polynomial.roots_fibonacciPoly_complex`, `Polynomial.eval_lucasPoly_two_mul_I_mul_cos_eq_zero`, `Polynomial.eval_fibonacciPoly_two_mul_I_ne_zero`: Hoggatt–Bicknell complex root formulas, root multiset of `F_n(X)`, and boundary nonvanishing at `2i`.

**Literature-linked results**

- *theorem, exact match* — Transformation of Fibonacci and Lucas polynomials to real Chebyshev polynomials via x = i*t and explicit imaginary-axis root sets. (15 declarations; Hoggatt & Bicknell 1973; Webb & Parberry 1969; Koshy 2001)

**Sources**: [Szegő 1939](https://doi.org/10.1090/coll/023), *Orthogonal Polynomials*; [Hoggatt & Bicknell 1973](https://doi.org/10.1080/00150517.1973.12430825), *Roots of Fibonacci Polynomials*; [Webb & Parberry 1969](https://doi.org/10.1080/00150517.1969.12431125), *Divisibility Properties of Fibonacci Polynomials*; [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*


### Jacobsthal and Fibonacci Recurrence Identities

`PaperLib.NumberTheory.FibonacciPolynomial.JacobsthalIdentities` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FibonacciPolynomial/JacobsthalIdentities.lean) · 16 public theorems · 0 definitions · 311 lines

This module establishes positivity, monotonicity, Binet-type, addition, splitting, weighted finite-sum, and linear recurrence identities for the Jacobsthal sequence `Nat.jacobsthal` (`J_0 = 0`, `J_1 = 1`, `J_{n + 2} = J_{n + 1} + 2 * J_n`) and the Fibonacci sequence `Nat.fib` over arbitrary commutative rings and characteristic-zero fields.

**Main results**

- `Nat.zero_lt_jacobsthal`, `Nat.jacobsthal_mono_succ`, `Nat.jacobsthal_le_of_le`: positivity for `1 ≤ n` and monotonicity of `Nat.jacobsthal`.
- `Nat.jacobsthal_eq_binet`: Binet formula `J_n = (2 ^ n - (-1) ^ n) / 3` over any characteristic-zero field.
- `Nat.jacobsthal_add_one_add`, `Nat.jacobsthal_add_one_add_ring`, `Nat.jacobsthal_add_one_sub_two_mul`: first-order linear relations `J_{n + 1} + J_n = 2 ^ n` and `J_{n + 1} - 2 * J_n = (-1) ^ n`.
- `Nat.jacobsthal_add_identity`, `Nat.jacobsthal_split`, `Nat.jacobsthal_split_ring`: index-addition and index-splitting convolution formulas derived from Lucas sequences `LinearRecurrence.lucasU 1 (-2)`.
- `Nat.three_mul_sum_two_pow_mul_jacobsthal`, `Nat.sum_two_pow_mul_jacobsthal`, `Nat.three_mul_sum_neg_one_pow_mul_jacobsthal`, `Nat.sum_neg_one_pow_mul_jacobsthal`: closed-form evaluations of `∑_{j=1}^n 2^j J_{n - j}` and `∑_{j=1}^n (-1)^{n + j} J_j`.
- `Nat.fib_four_neighbor_identity`, `Nat.fib_boundary_identity`: four-neighbor bilinear and three-step linear recurrence identities for `Nat.fib`.
- All proofs use standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Jacobsthal recurrence identities, exact Binet formula, weighted power sums, and four-neighbor Fibonacci relations. (16 declarations; Horadam 1965; Shannon & Horadam 1999; Falcón & Plaza 2007)

**Sources**: [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Horadam 1965](https://doi.org/10.1080/00150517.1965.12431416), *Basic Properties of a Certain Generalized Sequence of Numbers*; [Shannon & Horadam 1999](https://doi.org/10.1007/978-94-011-4271-7_29), *Some Relationships among Vieta, Morgan-Voyce and Jacobsthal Polynomials*; [Falcón & Plaza 2007](https://doi.org/10.1016/j.chaos.2007.03.007), *On k-Fibonacci sequences and polynomials and their derivatives*


### Leonardo Polynomials, Chebyshev Representations, and Binet Identities

`PaperLib.NumberTheory.FibonacciPolynomial.Leonardo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FibonacciPolynomial/Leonardo.lean) · 30 public theorems · 1 definitions · 460 lines

This module develops the algebraic theory of the **Leonardo polynomials** `Polynomial.leonardoPoly R n` over an arbitrary ring `R`, together with Chebyshev, trigonometric, Binet, and hyperbolic representations for both Fibonacci and Leonardo polynomials.

**Main declarations**

- `Polynomial.leonardoPoly`: recursive definition of the Leonardo polynomials over a ring `R`, with `Polynomial.leonardoPoly_def`, `Polynomial.leonardoPoly_zero`, `Polynomial.leonardoPoly_one`, `Polynomial.leonardoPoly_add_two`, `Polynomial.leonardoPoly_two`, `Polynomial.leonardoPoly_three`, `Polynomial.leonardoPoly_four`, `Polynomial.leonardoPoly_five`, and `Polynomial.leonardoPoly_eight`.
- `Polynomial.map_leonardoPoly`, `Polynomial.leonardoPoly_eq_two_mul_fibonacciPoly_sub_one`, `Polynomial.eval_leonardoPoly_eq`, `Polynomial.eval_zero_leonardoPoly_even`, `Polynomial.eval_zero_leonardoPoly_odd`, `Polynomial.eval_one_leonardoPoly`, `Polynomial.leonardoPoly_eq_sum`, `Polynomial.coeff_leonardoPoly_zero_even`, `Polynomial.coeff_leonardoPoly_zero_odd`, `Polynomial.leonardoPoly_add_two_sub`: structural identities and evaluations over arbitrary rings.
- `Polynomial.leadingCoeff_leonardoPoly_succ`, `Polynomial.natDegree_leonardoPoly_succ`, `Polynomial.leonardoPoly_ne_zero`: leading coefficient, degree, and nonvanishing over domains with `NeZero (2 : R)`.
- `Polynomial.fibonacciPoly_succ_eval_eq_chebyshevU`, `Polynomial.leonardoPoly_eval_eq_chebyshevU`, `Polynomial.fibonacciPoly_succ_eval_two_mul_I_mul_cos`, `Polynomial.leonardoPoly_eval_two_mul_I_mul_cos`, `Polynomial.fibonacciPoly_eval_eq_binet`, `Polynomial.fibonacciPoly_two_mul_sinh_even`, `Polynomial.fibonacciPoly_two_mul_sinh_odd`, `Polynomial.leonardoPoly_two_mul_sinh_odd`: Chebyshev, trigonometric, Binet, and hyperbolic identities.

**Literature-linked results**

- *theorem, exact match* — Leonardo polynomial recurrence, bridge to Fibonacci polynomials and Chebyshev U, and hyperbolic Binet specializations. (30 declarations; Shannon & Horadam 1999; Falcón & Plaza 2007; Koshy 2001)

**Sources**: [Szegő 1939](https://doi.org/10.1090/coll/023), *Orthogonal Polynomials*; [Shannon & Horadam 1999](https://doi.org/10.1007/978-94-011-4271-7_29), *Some Relationships among Vieta, Morgan-Voyce and Jacobsthal Polynomials*; [Falcón & Plaza 2007](https://doi.org/10.1016/j.chaos.2007.03.007), *On k-Fibonacci sequences and polynomials and their derivatives*; [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*


### Lucas Polynomials, Two-Sided Integer Extensions, and Companion Sequences

`PaperLib.NumberTheory.FibonacciPolynomial.Lucas` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FibonacciPolynomial/Lucas.lean) · 92 public theorems · 9 definitions · 846 lines

This module develops the algebraic theory of the **Lucas polynomials** `Polynomial.lucasPoly R n` over an arbitrary semiring `R`, extends both the Fibonacci and Lucas polynomials over a commutative ring `R` to all integer indices (`Polynomial.fibonacciPolyZ`, `Polynomial.lucasPolyZ`), and derives the two-sided recurrences, companion linear relations, and discriminant identities together with their integer specializations to the bilateral Lucas (from `PaperLib.Data.Int.Lucas`), Pell, Pell–Lucas, Jacobsthal, and Jacobsthal–Lucas sequences.

**Main declarations**

- `Polynomial.lucasPoly`: recursive definition of the Lucas polynomials over a semiring `R`, with `Polynomial.lucasPoly_def`, `Polynomial.lucasPoly_zero`, `Polynomial.lucasPoly_one`, `Polynomial.lucasPoly_add_two`, `Polynomial.lucasPoly_two`, `Polynomial.lucasPoly_three`, `Polynomial.map_lucasPoly`, `Polynomial.eval_one_lucasPoly`, `Polynomial.lucasPoly_succ`, `Polynomial.X_sq_add_four_mul_fibonacciPoly_succ`, `Polynomial.eval_fibonacciPoly_eq_lucasU`, and `Polynomial.eval_lucasPoly_eq_lucasV`.
- `Polynomial.fibonacciPolyZ`, `Polynomial.lucasPolyZ`: two-sided integer-indexed Fibonacci and Lucas polynomials over a commutative ring `R`, with reflection laws `Polynomial.fibonacciPolyZ_neg_natCast`, `Polynomial.lucasPolyZ_neg_natCast`, `Polynomial.fibonacciPolyZ_neg`, `Polynomial.lucasPolyZ_neg`, two-sided recurrences `Polynomial.fibonacciPolyZ_add_two`, `Polynomial.fibonacciPolyZ_add_one`, `Polynomial.lucasPolyZ_add_two`, `Polynomial.lucasPolyZ_add_one`, base-change lemmas `Polynomial.map_fibonacciPolyZ`, `Polynomial.map_lucasPolyZ`, companion relations `Polynomial.lucasPolyZ_eq_add`, `Polynomial.X_sq_add_four_mul_fibonacciPolyZ`, and discriminant identity `Polynomial.lucasPolyZ_sq_sub_mul_fibonacciPolyZ_sq`.
- `Polynomial.eval_one_fibonacciPolyZ`, `Polynomial.eval_one_lucasPolyZ`, `Int.five_mul_fib_eq_lucas_add`, `Int.lucas_sq_eq`: evaluation of two-sided Fibonacci and Lucas polynomials at `1` in terms of `Int.fib` and `Int.lucas` (from `PaperLib.Data.Int.Lucas`) and the resulting integer companion and norm identities.
- `Nat.pell`, `Nat.pellLucas`, `Int.pell`, `Int.pellLucas`: natural-number and two-sided integer Pell and companion Pell–Lucas sequences, with polynomial specializations `Polynomial.eval_two_fibonacciPoly`, `Polynomial.eval_two_lucasPoly`, `Polynomial.eval_two_fibonacciPolyZ`, `Polynomial.eval_two_lucasPolyZ`, reflection and recurrence laws, and `Int.pellLucas_eq_pell_add`, `Int.eight_mul_pell_eq_pellLucas_add`, and `Int.pellLucas_sq_eq`.
- `Nat.jacobsthal`, `Nat.jacobsthalLucas`: Jacobsthal and Jacobsthal–Lucas sequences, together with `Nat.cast_jacobsthal_eq_lucasU`, `Nat.cast_jacobsthalLucas_eq_lucasV`, `Nat.three_mul_cast_jacobsthal_eq`, and `Nat.cast_jacobsthalLucas_eq_add_pow`.

**Literature-linked results**

- *theorem, exact match* — Jacobsthal and Jacobsthal-Lucas sequences, Lucas U/V specializations at (1, -2), and closed Binet formulas. (16 declarations; Horadam 1965; Shannon & Horadam 1999; Koshy 2001)
- *theorem, exact match* — Pell and Pell-Lucas sequences over N and Z, polynomial evaluations at X = 2, and norm/addition identities. (33 declarations; Horadam 1971; Koshy 2001)
- *theorem, exact match* — Lucas polynomials L_n(X), negative-index extensions F_{-n}(X) and L_{-n}(X), and quadratic norm identities. (43 declarations; Horadam 1965; Gould 1999; Koshy 2001)

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Horadam 1965](https://doi.org/10.1080/00150517.1965.12431416), *Basic Properties of a Certain Generalized Sequence of Numbers*; [Shannon & Horadam 1999](https://doi.org/10.1007/978-94-011-4271-7_29), *Some Relationships among Vieta, Morgan-Voyce and Jacobsthal Polynomials*; [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Horadam 1971](https://doi.org/10.1080/00150517.1971.12431004), *Pell Identities*; [Gould 1999](https://doi.org/10.1080/00150517.1999.12428871), *The Girard-Waring Power Sum Formulas for Symmetric Functions, and Fibonacci Sequences*


### Multistep Fibonacci Sequences and Ordinary Generating Functions

`PaperLib.NumberTheory.FibonacciPolynomial.Multistep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FibonacciPolynomial/Multistep.lean) · 35 public theorems · 7 definitions · 372 lines

This module defines the $m$-step Fibonacci numbers $F_n^{(m)}$ (`Nat.fibStep`) for all step counts $m \ge 1$ and indices $n \in \mathbb{N}$, establishes their recurrence relations, small-step specializations (`Nat.fibStep_one_left`, `Nat.fibStep_two_left`, `Nat.tetranacci`, `Nat.pentanacci`), relates `Nat.fibStep` to the shifted $k$-bonacci sequence `PaperLib.Nat.kBonacci` and `PaperLib.Nat.tribonacci` from `PaperLib.NumberTheory.Diophantine.KBonacci.Basic`, and derives the rational-denominator identities in the formal power series ring `PowerSeries R` (`R⟦X⟧`) for the ordinary generating functions of the $m$-step Fibonacci, Jacobsthal, and Pell sequences (`PowerSeries.fibStepGenSeries`, `PowerSeries.jacobsthalGenSeries`, `PowerSeries.pellGenSeries`).

**Main declarations**

- `Nat.fibStep`: the $m$-step Fibonacci sequence $F_n^{(m)}$ with $F_0^{(m)} = 0$, $F_1^{(m)} = 1$ for $m \ge 1$, and $F_n^{(m)} = \sum_{j=1}^m F_{n-j}^{(m)}$ for $n \ge 2$ (using truncated subtraction on $\mathbb{N}$, so $F_{n-j}^{(m)} = F_0^{(m)} = 0$ whenever $j \ge n$), together with `Nat.fibStep_zero_left`, `Nat.fibStep_zero_right`, `Nat.fibStep_one_right`, `Nat.fibStep_of_two_le`, `Nat.fibStep_add_two`, `Nat.fibStep_one_left`, and `Nat.fibStep_two_left`.
- `Nat.fibStep_succ_eq_kBonacci`, `Nat.fibStep_three_eq_tribonacci_succ`: shift identities linking `Nat.fibStep m` ($F_0^{(m)} = 0, F_1^{(m)} = 1$) to `PaperLib.Nat.kBonacci m` and `PaperLib.Nat.tribonacci` ($F_0^{(k)} = \cdots = F_{k-2}^{(k)} = 0, F_{k-1}^{(k)} = 1$).
- `Nat.tetranacci`, `Nat.pentanacci`: standard $4$-step and $5$-step Fibonacci sequences with explicit initial values and four- and five-term recurrences.
- `PowerSeries.fibStepGenSeries`, `PowerSeries.jacobsthalGenSeries`, `PowerSeries.pellGenSeries`: ordinary generating functions in `R⟦X⟧` over any semiring `R`, together with the fundamental polynomial-multiplier identities `PowerSeries.one_sub_sum_X_pow_mul_fibStepGenSeries`, `PowerSeries.one_sub_X_sub_two_X_sq_mul_jacobsthalGenSeries`, and `PowerSeries.one_sub_two_X_sub_X_sq_mul_pellGenSeries` over any commutative ring `R`.

**Literature-linked results**

- *theorem, exact match* — Ordinary generating series identities for Jacobsthal and Pell linear recurrence sequences. (8 declarations; Horadam 1971; Shannon & Horadam 1999; Zeilberger 2012)
- *theorem, exact match* — k-step generalized Fibonacci sequences (tribonacci through pentanacci) and rational power-series generating functions. (27 declarations; Miles 1960; Kalman 1982; Zeilberger 2012)

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Horadam 1971](https://doi.org/10.1080/00150517.1971.12431004), *Pell Identities*; [Shannon & Horadam 1999](https://doi.org/10.1007/978-94-011-4271-7_29), *Some Relationships among Vieta, Morgan-Voyce and Jacobsthal Polynomials*; [Zeilberger 2012](https://doi.org/10.1007/s11139-012-9406-6), *The C-finite ansatz*; [Miles 1960](https://doi.org/10.1080/00029890.1960.11989593), *Generalized Fibonacci Numbers and Associated Matrices*; [Kalman 1982](https://doi.org/10.1080/00150517.1982.12430034), *Generalized Fibonacci Numbers by Matrix Methods*


### Roots of Fibonacci Polynomials

`PaperLib.NumberTheory.FibonacciPolynomial.Roots` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FibonacciPolynomial/Roots.lean) · 22 public theorems · 0 definitions · 501 lines

This module determines the complex roots of the Fibonacci polynomials `Polynomial.fibonacciPoly ℂ n` via their relation to the Chebyshev polynomials of the second kind `Polynomial.Chebyshev.U`, proves vanishing at $0$ for even indices over any semiring, establishes localization of all roots on the purely imaginary segment $2i[-1, 1]$, and proves that the set of all Fibonacci polynomial roots is countable while both the root set and its complement are dense in $2i[-1, 1]$.

**Main declarations**

- `Polynomial.fibonacciPoly_succ_comp_two_mul_I_mul_X`, `Polynomial.eval_fibonacciPoly_succ_two_mul_I_mul`, `Polynomial.isRoot_fibonacciPoly_succ_two_mul_I_mul_iff`: algebraic bridge between `Polynomial.fibonacciPoly ℂ (n + 1)` and `Polynomial.Chebyshev.U ℂ n`.
- `Polynomial.roots_chebyshev_U_complex`, `Polynomial.roots_fibonacciPoly_complex`, `Polynomial.eval_fibonacciPoly_eq_zero_iff`, `Polynomial.isRoot_fibonacciPoly_iff`, `Polynomial.isRoot_fibonacciPoly_iff_Ico`: exact root multiset and trigonometric root characterization for `Polynomial.fibonacciPoly ℂ n` (`n ≥ 1`).
- `Polynomial.fibonacciPoly_eval_zero_of_even`, `Polynomial.fibonacciPoly_even_isRoot_zero`: vanishing of `Polynomial.fibonacciPoly R (2 * n)` at `0` over any semiring `R`.
- `Polynomial.fibonacciPoly_root_mem_Icc`, `Polynomial.exists_mem_Icc_eq_two_mul_I_mul_of_isRoot_fibonacciPoly`: every root of `Polynomial.fibonacciPoly ℂ n` (`n ≥ 1`) lies on the imaginary segment `2 * I * [-1, 1]`.
- `Polynomial.countable_fibonacciPoly_roots`, `Polynomial.countable_fibonacciPoly_real_root_params`: countability of all Fibonacci polynomial roots and of their real cosine parameters.
- `Polynomial.Icc_subset_closure_cos_rational_pi`, `Polynomial.Icc_subset_closure_fibonacciPoly_real_root_params`, `Polynomial.closure_fibonacciPoly_real_root_params`, `Polynomial.image_Icc_subset_closure_fibonacciPoly_roots`, `Polynomial.closure_fibonacciPoly_roots`, `Polynomial.dense_fibonacciPoly_real_root_params`, `Polynomial.Icc_subset_closure_compl_fibonacciPoly_real_root_params`, `Polynomial.image_Icc_subset_closure_compl_fibonacciPoly_roots`, `Polynomial.dense_compl_fibonacciPoly_real_root_params`: density of the root set and its complement in `[-1, 1]` and `2 * I * [-1, 1]`.

**Literature-linked results**

- *theorem, exact match* — Exact root classification 2*i*cos(k*pi/n) for Fibonacci polynomials and density of both roots and non-roots along the imaginary axis. (22 declarations; Hoggatt & Bicknell 1973; Webb & Parberry 1969; Koshy 2001)

**Sources**: [Szegő 1939](https://doi.org/10.1090/coll/023), *Orthogonal Polynomials*; [Hoggatt & Bicknell 1973](https://doi.org/10.1080/00150517.1973.12430825), *Roots of Fibonacci Polynomials*; [Webb & Parberry 1969](https://doi.org/10.1080/00150517.1969.12431125), *Divisibility Properties of Fibonacci Polynomials*; [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*


### Third-Order Jacobsthal Numbers and Polynomials

`PaperLib.NumberTheory.FibonacciPolynomial.ThirdOrderJacobsthal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FibonacciPolynomial/ThirdOrderJacobsthal.lean) · 26 public theorems · 2 definitions · 536 lines

This module develops the theory of the **third-order Jacobsthal numbers** `Nat.thirdOrderJacobsthal` and the **third-order Jacobsthal polynomials** `Polynomial.thirdOrderJacobsthalPoly R n` over a ring `R`.

**Main declarations**

- `Nat.thirdOrderJacobsthal`: recursive definition of the third-order Jacobsthal numbers, with `Nat.thirdOrderJacobsthal_def`, `Nat.thirdOrderJacobsthal_zero`, `Nat.thirdOrderJacobsthal_one`, `Nat.thirdOrderJacobsthal_two`, `Nat.thirdOrderJacobsthal_add_three`, `Nat.thirdOrderJacobsthal_three`, `Nat.thirdOrderJacobsthal_four`, `Nat.thirdOrderJacobsthal_five`, and `Nat.thirdOrderJacobsthal_add_two`.
- `Polynomial.thirdOrderJacobsthalPoly`: recursive definition of the third-order Jacobsthal polynomials over a ring `R`, with `Polynomial.thirdOrderJacobsthalPoly_def`, `Polynomial.thirdOrderJacobsthalPoly_zero`, `Polynomial.thirdOrderJacobsthalPoly_one`, `Polynomial.thirdOrderJacobsthalPoly_two`, `Polynomial.thirdOrderJacobsthalPoly_add_three`, `Polynomial.thirdOrderJacobsthalPoly_three`, `Polynomial.thirdOrderJacobsthalPoly_four`, `Polynomial.map_thirdOrderJacobsthalPoly`, `Polynomial.eval_two_thirdOrderJacobsthalPoly`, and `Polynomial.thirdOrderJacobsthalPoly_add_two`.
- `Polynomial.eval_thirdOrderJacobsthalPoly_add_two`, `Polynomial.three_mul_X_sub_one_mul_sum_thirdOrderJacobsthalPoly`, `Polynomial.three_mul_sub_one_mul_sum_eval_thirdOrderJacobsthalPoly`, `Polynomial.sum_eval_thirdOrderJacobsthalPoly_eq_div`, `Polynomial.sum_eval_thirdOrderJacobsthalPoly_eq_div_of_cube_ne_one`: evaluation recurrence and partial-sum identities over commutative rings and fields.
- `Polynomial.eval_thirdOrderJacobsthalPoly_eq_binet`, `Polynomial.cast_thirdOrderJacobsthal_eq_binet`: Binet formulas for evaluated third-order Jacobsthal polynomials and for cast third-order Jacobsthal numbers.

**Literature-linked results**

- *theorem, exact match* — Third-order Jacobsthal recurrences and polynomials, algebraic sum evaluations, and closed-form Binet formulas. (26 declarations; Miles 1960; Edson & Yayenie 2009; Falcón & Plaza 2007; Kalman 1982)

**Sources**: [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Miles 1960](https://doi.org/10.1080/00029890.1960.11989593), *Generalized Fibonacci Numbers and Associated Matrices*; [Edson & Yayenie 2009](https://doi.org/10.1515/integ.2009.051), *A New Generalization of Fibonacci Sequence & Extended Binet's Formula*; [Falcón & Plaza 2007](https://doi.org/10.1016/j.chaos.2007.03.007), *On k-Fibonacci sequences and polynomials and their derivatives*; [Kalman 1982](https://doi.org/10.1080/00150517.1982.12430034), *Generalized Fibonacci Numbers by Matrix Methods*


