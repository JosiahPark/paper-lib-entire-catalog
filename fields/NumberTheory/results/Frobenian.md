# Frobenian

Area `PaperLib.NumberTheory.Frobenian` of DeepMind's PaperLib: 17 modules, 197 public theorems, 42 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Defs` | 29 | Frobenian Functions, Well-Definedness of the Mean, and Algebra Closure |
| `DirichletTwist` | 46 | Dirichlet Character Twists, Phase Rigidity, and Frobenian Multiplicative Functions |
| `FactorHolomorphic` | 2 | Single-Factor Holomorphic Logarithms and Borel–Carathéodory Bounds |
| `FrobenianEulerProduct` | 5 | Conditionally Convergent Euler Product and Abelian Limit for Frobenian Functions |
| `LandauSelbergDelange` | 1 | Landau–Selberg–Delange Asymptotic for Weak Frobenian Multiplicative Functions |
| `ModelAlgebra` | 45 | Algebraic Theory of Brauer–Hecke Complex-Power Model Functions |
| `ModelAsymptotics` | 1 | Selberg–Delange Asymptotic for Brauer–Hecke Model Functions |
| `ModelContour` | 6 | Cesàro–Perron Summation and Hankel Keyhole Contour Deformation |
| `ModelDifference` | 14 | Forward-Difference Operators for Cesàro–Perron Summation and Hankel Terms |
| `ModelHolomorphic` | 5 | Holomorphic Factorization and Borel–Carathéodory Bounds for Model L-Functions |
| `PiltzShortInterval` | 8 | Polynomial Piltz Divisor-Sum Asymptotics and Short-Interval Majorants |
| `PrimeAsymptotics` | 4 | Effective Prime Asymptotics, Mertens Sums, and Mertens Products for Frobenian Functions |
| `PrimeAsymptoticsAbel` | 2 | Abel Partial Summation for Prime-Logarithm Asymptotics |
| `PrimeAsymptoticsContour` | 21 | Trapezoid Contour Weight and Bilateral Laplace Strip Bounds |
| `PrimeAsymptoticsHecke` | 1 | Effective Prime Number Theorem for Ray Class Characters |
| `PrimeAsymptoticsSubgroup` | 1 | Effective Prime-Logarithm Asymptotic for Monomial Subgroup Characters |
| `PrimeAsymptoticsZeros` | 6 | Ray-Class Von Mangoldt Bound and Critical-Strip Zero-Sum Estimate |

### Frobenian Functions, Well-Definedness of the Mean, and Algebra Closure

`PaperLib.NumberTheory.Frobenian.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Frobenian/Defs.lean) · 29 public theorems · 2 definitions · 678 lines

Flags: 1 formalization caveat

This module formalizes Serre's prime-level Frobenian functions `ρ : ℕ → ℂ`, their Galois-group mean `frobenianMean ρ`, Chebotarev well-definedness of the mean across arbitrary Galois witnesses, and the `ℂ`-algebra closure of Frobenian functions via field composita in `AlgebraicClosure ℚ`.

**Main declarations**

- `NumberTheory.IsFrobenian`, `NumberTheory.frobenianMean`: Frobenian functions on primes and their Galois-group average.
- `NumberTheory.IsFrobenian.of_galois_conjClasses`, `NumberTheory.IsFrobenian.of_galois`, `NumberTheory.IsFrobenian.exists_galois`: ergonomic witness constructors and eliminators over any finite Galois extension `L / ℚ`.
- `NumberTheory.galois_mean_eq_galois_mean`, `NumberTheory.frobenianMean_eq_of_galois_conjClasses`, `NumberTheory.frobenianMean_eq_of_galois`, `NumberTheory.IsFrobenian.exists_norm_prime_le`, `NumberTheory.frobenianMean_im_eq_zero_of_cofinite_im_eq_zero`, `NumberTheory.frobenianMean_re_nonneg_of_cofinite_nonneg`: witness-independent mean evaluation, uniform prime boundedness, and real/non-negative mean preservation.
- `NumberTheory.IsFrobenian.const`, `NumberTheory.IsFrobenian.congr_cofinite`, `NumberTheory.IsFrobenian.add`, `NumberTheory.IsFrobenian.sub`, `NumberTheory.IsFrobenian.neg`, `NumberTheory.IsFrobenian.const_mul`, `NumberTheory.IsFrobenian.smul`, `NumberTheory.IsFrobenian.conj`, `NumberTheory.IsFrobenian.mul`: `ℂ`-algebra closure and linearity of `frobenianMean`.

**Literature-linked results**

- *theorem, exact match* — Frobenian prime functions factoring through Frobenius conjugacy classes, Galois-invariant mean values, and vector-space closure. (29 declarations; Serre 2003; Serre 1981; Tschebotareff 1926; Serre 1988)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Serre 2003](https://doi.org/10.1007/978-3-642-39816-2_108), *Divisibilité de certaines fonctions arithmétiques*; [Serre 1981](https://doi.org/10.1007/bf02698692), *Quelques applications du théorème de densité de Chebotarev*; [Tschebotareff 1926](https://doi.org/10.1007/bf01206606), *Die Bestimmung der Dichtigkeit einer Menge von Primzahlen, welche zu einer gegebenen Substitutionsklasse gehören*; [Serre 1988](https://doi.org/10.1007/978-1-4612-1035-1), *Algebraic Groups and Class Fields*


### Dirichlet Character Twists, Phase Rigidity, and Frobenian Multiplicative Functions

`PaperLib.NumberTheory.Frobenian.DirichletTwist` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Frobenian/DirichletTwist.lean) · 46 public theorems · 3 definitions · 1,189 lines

This module develops Dirichlet character twists of Serre's prime-level Frobenian functions and introduces weak and strong Frobenian multiplicative arithmetic functions:

1. **Dirichlet characters are Frobenian**: every Dirichlet character `χ : DirichletCharacter ℂ N` (`N ≠ 0`) is Frobenian via the cyclotomic extension `ℚ(ζ_N) / ℚ`, with mean `1` if `χ = 1` and `0` otherwise; hence twisting any Frobenian function by `χ` preserves Frobenianity.
2. **Positivity on split primes (`IsFrobenianPosAtOne`)**: the identity value `φ(1)` of a Frobenian witness `(K / ℚ, S, φ)` is independent of the witness, giving a canonical positivity condition on completely split primes.
3. **Dirichlet twist finiteness, triangle bound, phase rigidity, and sharpness**:
- Only finitely many primitive Dirichlet characters `χ` of nonzero modulus satisfy `frobenianMean (fun n ↦ ρ n * χ n) ≠ 0`.
- When `ρ` is real and non-negative on primes, `‖m(ρ χ)‖ ≤ Re m(ρ)`, and `m(ρ χ) = m(ρ)` holds iff `ρ p * χ p = ρ p` for all but finitely many primes `p`.
- Under `IsFrobenianPosAtOne ρ`, phase rigidity holds: `‖m(ρ χ)‖ = Re m(ρ)` iff `m(ρ χ) = m(ρ)`.
- Sharpness when `φ(1) = 0`: `ρ(n) = 1_{n ≡ 3 (mod 4)}` and `χ₄` achieve `‖m(ρ χ₄)‖ = 1 / 2 = Re m(ρ)` with `m(ρ χ₄) = -1 / 2 ≠ m(ρ)`.
4. **Weak and strong Frobenian multiplicative functions**: definitions and closure under pointwise products, Dirichlet twists, and squarefree-supported multiplicative Frobenian functions.

**Main declarations**

- `NumberTheory.IsFrobenian.dirichletCharacter`, `NumberTheory.IsFrobenian.mul_dirichletCharacter`, `NumberTheory.frobenianMean_dirichletCharacter_one`, `NumberTheory.frobenianMean_dirichletCharacter_of_ne_one`, `NumberTheory.frobenianMean_dirichletCharacter`.
- `NumberTheory.IsFrobenianPosAtOne`, `NumberTheory.isFrobenianPosAtOne_def`, `NumberTheory.isFrobenianPosAtOne_const`, `NumberTheory.galois_eval_one_eq_galois_eval_one`, `NumberTheory.IsFrobenianPosAtOne.of_galois`, `NumberTheory.IsFrobenianPosAtOne.of_split_prime_eq_one`, `NumberTheory.IsFrobenianPosAtOne.eval_one_pos_of_galois`, `NumberTheory.IsFrobenianPosAtOne.frobenianMean_re_pos`.
- `NumberTheory.IsFrobenian.finite_primitive_dirichletCharacter_mean_ne_zero`, `NumberTheory.norm_frobenianMean_mul_dirichletCharacter_le`, `NumberTheory.frobenianMean_mul_dirichletCharacter_eq_iff`, `NumberTheory.frobenianMean_mul_dirichletCharacter_eq_iff_norm_eq`, `NumberTheory.norm_frobenianMean_mul_dirichletCharacter_eq_iff_cofinite`, `NumberTheory.phaseRigidity_sharpness_modFour`.
- `NumberTheory.IsWeakFrobenianMultiplicative`, `NumberTheory.IsFrobenianMultiplicative`, `NumberTheory.IsWeakFrobenianMultiplicative.mul`, `NumberTheory.IsFrobenianMultiplicative.mul`, `NumberTheory.IsWeakFrobenianMultiplicative.mul_dirichletCharacter`, `NumberTheory.IsFrobenianMultiplicative.mul_dirichletCharacter`, `NumberTheory.IsFrobenianMultiplicative.of_squarefree_supported`.

**Literature-linked results**

- *theorem, exact match* — Weak and strong Frobenian multiplicative arithmetic functions, prime-power bounds, and closure under Dirichlet twists and multiplication. (25 declarations; Selberg 1954; Delange 1971; Serre 2003)
- *theorem, exact match* — Frobenian twists by Dirichlet characters, positivity at 1, phase rigidity, and finiteness of nonvanishing twisted means. (21 declarations; Serre 1981; Serre 2003; Montgomery & Vaughan 2006)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Selberg 1954](https://doi.org/10.18311/jims/1954/17018), *Note on a Paper By L. G. Sathe*; [Delange 1971](https://doi.org/10.4064/aa-19-2-105-146), *Sur des formules de Atle Selberg*; [Serre 2003](https://doi.org/10.1007/978-3-642-39816-2_108), *Divisibilité de certaines fonctions arithmétiques*; [Serre 1981](https://doi.org/10.1007/bf02698692), *Quelques applications du théorème de densité de Chebotarev*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Single-Factor Holomorphic Logarithms and Borel–Carathéodory Bounds

`PaperLib.NumberTheory.Frobenian.FactorHolomorphic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Frobenian/FactorHolomorphic.lean) · 2 public theorems · 1 definitions · 876 lines

This module constructs a global holomorphic branch of the Euler-product logarithm for an individual weighted primitive ray-class factor `F : NumberTheory.RayClassPowerFactor` on a star-convex zero-free neighborhood of the half-plane $\mathrm{Re}(s) \ge 1$, proves its regularized limit at $s = 1$, and establishes Borel–Carathéodory $O(\log(T + 3))$ growth bounds inside the zero-free strip:

- **Regularized Euler-logarithm constant (`NumberTheory.factorLogAtOne`)**: extracts the $s \to 1^+$ limit of `factorEulerLog F s + 1_{\chi_F = 1} \log(s - 1)`.
- **Single-factor holomorphic logarithm (`NumberTheory.exists_factor_holomorphic_log`)**: constructs $h_F$ holomorphic on $\Omega_F = \{s \in \mathbb{C} : \mathrm{Re}(s) > 1 - \eta_F(\mathrm{Im}(s))\}$ agreeing with `factorEulerLog F s + 1_{\chi_F = 1} \log(s - 1)` on $\mathrm{Re}(s) > 1$, taking value `factorLogAtOne F` at $s = 1$, and satisfying $\|h_F(s)\| \le C_F \log(T + 3)$ for $1 - \eta_F(2T)/2 \le \mathrm{Re}(s) \le 2$ and $|\mathrm{Im}(s)| \le T$.

**Main declarations**

- `NumberTheory.factorLogAtOne`
- `NumberTheory.exists_factor_holomorphic_log`

**Literature-linked results**

- *theorem, close match* — Scalar logarithm at s = 1 and holomorphic extension across a zero-free neighborhood of Re(s) >= 1. (2 declarations; Delange 1971; Selberg 1954; Serre 2003)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Delange 1971](https://doi.org/10.4064/aa-19-2-105-146), *Sur des formules de Atle Selberg*; [Selberg 1954](https://doi.org/10.18311/jims/1954/17018), *Note on a Paper By L. G. Sathe*; [Serre 2003](https://doi.org/10.1007/978-3-642-39816-2_108), *Divisibilité de certaines fonctions arithmétiques*


### Conditionally Convergent Euler Product and Abelian Limit for Frobenian Functions

`PaperLib.NumberTheory.Frobenian.FrobenianEulerProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Frobenian/FrobenianEulerProduct.lean) · 5 public theorems · 2 definitions · 1,458 lines

Flags: 1 formalization caveat

This module defines the conditionally convergent Euler-product constant `NumberTheory.frobEulerConst` associated to a weak Frobenian multiplicative arithmetic function `ρ : ℕ → ℂ` and establishes:

1. **Absolute convergence and Euler product on `Re(s) > 1`** (`NumberTheory.LSeriesSummable_of_isWeakFrobenianMultiplicative`).
2. **Ordered Euler-product convergence** (`NumberTheory.tendsto_frobEulerConst_partialProd`): the partial products `∏_{p ≤ N} (∑_{k ≥ 0} ρ(p^k) / p^k) (1 - 1 / p)^{m(ρ)}` converge to `L_prod = Γ(m(ρ)) c_ρ` as `N → ∞`.
3. **Positivity** (`NumberTheory.frobEulerConst_pos`): when `ρ` is real-valued and non-negative on all `ℕ` and `m(ρ) ≠ 0`, `c_ρ` is real and strictly positive.
4. **Abelian limit at `σ → 1⁺`** (`NumberTheory.tendsto_sub_one_cpow_mul_LSeries_eq`): `(σ - 1)^{m(ρ)} L(ρ, σ) → L_prod` as `σ → 1⁺` (including at non-positive integer means `m(ρ) ∈ ℤ_{≤ 0}` where `(Γ(m(ρ)))⁻¹ = 0` and `c_ρ = 0`).

**Main declarations**

- `NumberTheory.frobEulerConst`, `NumberTheory.frobEulerConst_def`
- `NumberTheory.LSeriesSummable_of_isWeakFrobenianMultiplicative`
- `NumberTheory.tendsto_frobEulerConst_partialProd`
- `NumberTheory.frobEulerConst_pos`
- `NumberTheory.tendsto_sub_one_cpow_mul_LSeries_eq`

**Literature-linked results**

- *theorem, exact match* — Frobenian Euler constant positivity, partial Euler-product convergence, and (s - 1)^m * L(s, f) limit at s = 1. (5 declarations; Serre 2003; Delange 1971; Selberg 1954)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Serre 2003](https://doi.org/10.1007/978-3-642-39816-2_108), *Divisibilité de certaines fonctions arithmétiques*; [Delange 1971](https://doi.org/10.4064/aa-19-2-105-146), *Sur des formules de Atle Selberg*; [Selberg 1954](https://doi.org/10.18311/jims/1954/17018), *Note on a Paper By L. G. Sathe*


### Landau–Selberg–Delange Asymptotic for Weak Frobenian Multiplicative Functions

`PaperLib.NumberTheory.Frobenian.LandauSelbergDelange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Frobenian/LandauSelbergDelange.lean) · 1 public theorems · 5 definitions · 1,099 lines

This module establishes the full Selberg–Delange summatory asymptotic under standard Lean axioms for every weak Frobenian multiplicative arithmetic function `ρ : ℕ → ℂ` (`NumberTheory.IsWeakFrobenianMultiplicative ε ρ`): \[ \sum_{1 \le n \le x} \rho(n) = c_\rho\, x (\log x)^{m(\rho) - 1} + O\!\left(x (\log x)^{\mathrm{Re}(m(\rho)) - 2}\right) \qquad (x \ge 2), \] where `m(ρ) = NumberTheory.frobenianMean ρ` is the Frobenian mean and `c_ρ = NumberTheory.frobEulerConst ρ` is the conditionally convergent Frobenian Euler-product constant.

**Main declarations**

- `NumberTheory.exists_norm_sum_Icc_weakFrobenianMultiplicative_sub_le`

**Literature-linked results**

- *theorem, exact match* — Main asymptotic formula sum_{n &lt;= x} f(n) = c x (log x)^(m-1) + O(x (log x)^(Re(m)-2) + ...) for weak Frobenian multiplicative functions. (1 declaration; Selberg 1954; Delange 1971; Serre 2003; Tenenbaum 2015)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Selberg 1954](https://doi.org/10.18311/jims/1954/17018), *Note on a Paper By L. G. Sathe*; [Delange 1971](https://doi.org/10.4064/aa-19-2-105-146), *Sur des formules de Atle Selberg*; [Serre 2003](https://doi.org/10.1007/978-3-642-39816-2_108), *Divisibilité de certaines fonctions arithmétiques*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*


### Algebraic Theory of Brauer–Hecke Complex-Power Model Functions

`PaperLib.NumberTheory.Frobenian.ModelAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Frobenian/ModelAlgebra.lean) · 45 public theorems · 11 definitions · 1,151 lines

This module constructs the Brauer–Hecke complex-power model arithmetic function `NumberTheory.rayClassModelArith` attached to a finite list `L : List RayClassPowerFactor` of weighted primitive ray class characters `(K_j, χ_j, c_j)`, and establishes its algebraic, majorization, prime-evaluation, and half-plane Dirichlet-series identities:

- **Single-factor binomial powers (`NumberTheory.idealBinomPow`)**: for any number field `K`, completely multiplicative ideal weight `w : TauCeti.MultiplicativeIdealWeight K`, and complex exponent `c : ℂ`, `idealBinomPow w c` assigns `multichoose c e * (w P) ^ e` at prime powers `P ^ e`, satisfying multiplicativity, Chu–Vandermonde convolution additivity (`idealBinomPow_add_exp`), and convolution invertibility (`idealBinomPow_convolution_neg`).
- **Rational norm pushdown (`NumberTheory.idealBinomPowPushdown`)**: regrouping `idealBinomPow w c` by absolute norm via `TauCeti.normCoeff` yields a multiplicative arithmetic function bounded in modulus by `ArithmeticFunction.divisorPow (⌈‖c‖⌉₊ * [K : ℚ])`, giving absolute `LSeries` convergence on `1 < Re(s)`, an exact prime-value match to `TauCeti.LFunctions.rayClassLogDerivCoeff`, and the exponential-logarithm identity `L(s, idealBinomPowPushdown w c) = exp (c * idealWeightEulerLog w s)` for `1 < Re(s)`.
- **Finite-list model (`NumberTheory.rayClassModelArith`)**: the Dirichlet convolution product over `L : List RayClassPowerFactor` inherits multiplicativity, Dirichlet-unit invertibility, an explicit integer-order divisor-power majorant, prime evaluation matching weighted ray-class logarithmic-derivative coefficients, and the half-plane exponential Euler-logarithm identity.

**Main declarations**

- `NumberTheory.RayClassPowerFactor`, `NumberTheory.RayClassPowerFactor.negExp`
- `NumberTheory.idealBinomPow`, `NumberTheory.isMultiplicative_idealBinomPow`, `NumberTheory.idealBinomPow_add_exp`, `NumberTheory.idealBinomPow_convolution_neg`, `NumberTheory.norm_idealBinomPow_le`
- `NumberTheory.idealBinomPowPushdown`, `NumberTheory.isMultiplicative_idealBinomPowPushdown`, `NumberTheory.idealBinomPowPushdown_mul`, `NumberTheory.idealBinomPowPushdown_mul_neg`, `NumberTheory.norm_normCoeff_one_le_divisorPow`, `NumberTheory.norm_idealBinomPowPushdown_le_divisorPow`, `NumberTheory.LSeriesSummable_idealBinomPowPushdown`, `NumberTheory.idealBinomPowPushdown_apply_prime`, `NumberTheory.idealBinomPowPushdown_prime_mul_log`, `NumberTheory.idealWeightEulerLog`, `NumberTheory.differentiableOn_idealWeightEulerLog`, `NumberTheory.LSeries_idealBinomPowPushdown_eq_exp`
- `NumberTheory.rayClassFactorArith`, `NumberTheory.factorEulerLog`, `NumberTheory.rayClassModelArith`, `NumberTheory.isMultiplicative_rayClassModelArith`, `NumberTheory.rayClassModelArith_mul_neg`, `NumberTheory.isUnit_rayClassModelArith`, `NumberTheory.exists_norm_rayClassModelArith_le_divisorPow`, `NumberTheory.LSeriesSummable_rayClassModelArith`, `NumberTheory.rayClassModelArith_apply_prime`, `NumberTheory.rayClassModelArith_prime_mul_log`, `NumberTheory.LSeries_rayClassModelArith_eq_exp`, `NumberTheory.differentiableOn_factorEulerLog`, `NumberTheory.rayClassModelArith_rational_trivial_apply_prime`

**Literature-linked results**

- *theorem, close match* — Ideal binomial-power weights, rational norm pushdowns, ray-class model convolution products, and half-plane exponential L-series formulas. (45 declarations; Selberg 1954; Delange 1971; Serre 2003; Tenenbaum 2015)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Selberg 1954](https://doi.org/10.18311/jims/1954/17018), *Note on a Paper By L. G. Sathe*; [Delange 1971](https://doi.org/10.4064/aa-19-2-105-146), *Sur des formules de Atle Selberg*; [Serre 2003](https://doi.org/10.1007/978-3-642-39816-2_108), *Divisibilité de certaines fonctions arithmétiques*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*


### Selberg–Delange Asymptotic for Brauer–Hecke Model Functions

`PaperLib.NumberTheory.Frobenian.ModelAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Frobenian/ModelAsymptotics.lean) · 1 public theorems · 0 definitions · 1,350 lines

This module proves the unconditional Selberg–Delange summatory asymptotic under standard Lean axioms for the Brauer–Hecke complex-power model arithmetic function `NumberTheory.rayClassModelArith L` attached to any finite list `L : List NumberTheory.RayClassPowerFactor`: \[ \sum_{1 \le n \le x} F_L(n) = c_L\, x (\log x)^{w - 1} + O_L\!\left(x (\log x)^{\mathrm{Re}(w) - 2}\right) \qquad (x \ge 2), \] where `w = NumberTheory.rayClassModelExponent L` and `c_L = NumberTheory.rayClassModelLeadingConst L`.

**Main declarations**

- `NumberTheory.exists_norm_sum_Icc_rayClassModelArith_sub_le`

**Literature-linked results**

- *theorem, close match* — Asymptotic estimate for Brauer-Hecke complex-power model summatory functions with explicit O(x (log x)^(Re(m) - 2)) error. (1 declaration; Selberg 1954; Delange 1971; Montgomery & Vaughan 2006)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Selberg 1954](https://doi.org/10.18311/jims/1954/17018), *Note on a Paper By L. G. Sathe*; [Delange 1971](https://doi.org/10.4064/aa-19-2-105-146), *Sur des formules de Atle Selberg*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Cesàro–Perron Summation and Hankel Keyhole Contour Deformation

`PaperLib.NumberTheory.Frobenian.ModelContour` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Frobenian/ModelContour.lean) · 6 public theorems · 7 definitions · 1,446 lines

This module develops the Cesàro–Perron integral representation and Hankel keyhole contour deformation for the Brauer–Hecke complex-power model Dirichlet series `L(s, NumberTheory.rayClassModelArith L)` and more generally any Dirichlet series factoring as $H_0(s) (s - 1)^{-w}$ in a zero-free strip:

- **Cesàro–Perron kernel and partial fraction (`NumberTheory.cesaroKernel`, `NumberTheory.cesaroSum`, `NumberTheory.cesaroKernel_partialFraction`)**: defines the $K$-th Cesàro–Perron Mellin kernel $K!\, x^{s + K} / \prod_{j=0}^K (s + j)$ and Riesz–Cesàro sum $\sum_{1 \le n \le x} a(n) (x - n)^K$, and decomposes the kernel into a finite linear combination of shifted Perron kernels.
- **Truncated Cesàro–Perron formula (`NumberTheory.norm_cesaroPerron_sub_cesaroSum_le`)**: controls the truncated vertical integral on $\mathrm{Re}(s) = c > 0$ up to height $T > 0$ against `NumberTheory.cesaroSum K a x` with explicit $O_{K}(x^{c + K} / (\pi T^K))$ error.
- **Hankel keyhole contour deformation (`NumberTheory.hankel_contour_deformation`, `NumberTheory.exists_norm_hankelSingularityIntegral_sub_of_le`)**: deforms the truncated Cesàro–Perron vertical integral onto `Complex.hankelSingularityIntegral` via an explicit 8-piece piecewise-$C^1$ keyhole loop in a star-convex slit domain, and compares the cut integral across loop radii $\delta \le \rho_0$.

**Main declarations**

- `NumberTheory.cesaroKernel`
- `NumberTheory.cesaroKernel_def`
- `NumberTheory.cesaroSum`
- `NumberTheory.cesaroSum_def`
- `NumberTheory.cesaroKernel_partialFraction`
- `NumberTheory.norm_cesaroPerron_sub_cesaroSum_le`
- `NumberTheory.hankel_contour_deformation`
- `NumberTheory.exists_norm_hankelSingularityIntegral_sub_of_le`

**Literature-linked results**

- *theorem, close match* — Cesaro kernels, smoothed Perron representations, and Hankel loop-contour deformation for (s - 1)^{-z} singularities. (6 declarations; Selberg 1954; Delange 1971; Tenenbaum 2015; Montgomery & Vaughan 2006)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Selberg 1954](https://doi.org/10.18311/jims/1954/17018), *Note on a Paper By L. G. Sathe*; [Delange 1971](https://doi.org/10.4064/aa-19-2-105-146), *Sur des formules de Atle Selberg*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Forward-Difference Operators for Cesàro–Perron Summation and Hankel Terms

`PaperLib.NumberTheory.Frobenian.ModelDifference` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Frobenian/ModelDifference.lean) · 14 public theorems · 3 definitions · 912 lines

This module develops the $K$-fold forward-difference operator $\Delta_h^K$ and its applications to polynomial annihilation, $K$-th derivative bounds, recovery of unweighted summatory functions from `NumberTheory.cesaroSum`, and Selberg–Delange asymptotics on Hankel contour terms:

- **Forward-difference operator (`NumberTheory.forwardDiff`)**: defines $\Delta_h^K f(x)$ and proves its recursive step `NumberTheory.forwardDiff_succ`, linearity lemmas, annihilation of polynomials of degree $< K$ (`NumberTheory.forwardDiff_pow_eq_zero_of_lt`), and evaluation $\Delta_h^K (y - n)^K = K!\, h^K$ (`NumberTheory.forwardDiff_sub_pow`).
- **$K$-th derivative bound (`NumberTheory.norm_forwardDiff_le_of_hasDerivAt`)**: bounds $\|\Delta_h^K f(x)\| \le h^K \sup_{y \in [x, x + K h]} \|f^{(K)}(y)\|$ from a $K$-step `HasDerivAt` chain on $(1, \infty)$ by iterated integration.
- **Cesàro difference recovery (`NumberTheory.forwardDiff_cesaroSum_sub_sum_le`)**: recovers $\sum_{1 \le n \le x} a(n)$ from $(K!\, h^K)^{-1} \Delta_h^K \mathcal{S}_K(a; x)$ up to a short-interval tail over $\lfloor x \rfloor < n \le \lfloor x + K h \rfloor$.
- **Hankel polynomial-logarithm estimates (`NumberTheory.exists_norm_forwardDiff_hankelPoly_sub_le`, `NumberTheory.exists_norm_forwardDiff_hankelPoly_tail_le`)**: extracts the leading Selberg–Delange main term from $(h^K)^{-1} \Delta_h^K \bigl(y^{K+1} (\log y)^{w-1}\bigr)$ and bounds lower-order terms $(h^K)^{-1} \Delta_h^K \bigl(y^{K+1} (\log y)^z\bigr)$.

**Main declarations**

- `NumberTheory.forwardDiff`
- `NumberTheory.forwardDiff_def`
- `NumberTheory.forwardDiff_zero`
- `NumberTheory.forwardDiff_succ`
- `NumberTheory.forwardDiff_add`
- `NumberTheory.forwardDiff_sub`
- `NumberTheory.forwardDiff_const_mul`
- `NumberTheory.forwardDiff_smul`
- `NumberTheory.forwardDiff_pow_eq_zero_of_lt`
- `NumberTheory.forwardDiff_pow_self`
- `NumberTheory.forwardDiff_sub_pow`
- `NumberTheory.norm_forwardDiff_le_of_hasDerivAt`
- `NumberTheory.forwardDiff_cesaroSum_sub_sum_le`
- `NumberTheory.exists_norm_forwardDiff_hankelPoly_sub_le`
- `NumberTheory.exists_norm_forwardDiff_hankelPoly_tail_le`

**Literature-linked results**

- *theorem, close match* — Discrete forward-difference calculus, Cesaro-to-unweighted differencing bounds, and Hankel-integral polynomial truncation. (14 declarations; Tenenbaum 2015; Delange 1971; Selberg 1954)

**Sources**: [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Delange 1971](https://doi.org/10.4064/aa-19-2-105-146), *Sur des formules de Atle Selberg*; [Selberg 1954](https://doi.org/10.18311/jims/1954/17018), *Note on a Paper By L. G. Sathe*


### Holomorphic Factorization and Borel–Carathéodory Bounds for Model L-Functions

`PaperLib.NumberTheory.Frobenian.ModelHolomorphic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Frobenian/ModelHolomorphic.lean) · 5 public theorems · 2 definitions · 344 lines

Flags: 1 formalization caveat

This module establishes the analytic continuation, zero-free star-convex logarithm, and Borel–Carathéodory polynomial growth bounds for the Brauer–Hecke complex-power model Dirichlet series `L(s, NumberTheory.rayClassModelArith L)` attached to a finite list `L : List NumberTheory.RayClassPowerFactor`, assembling the single-factor holomorphic logarithms from `PaperLib.NumberTheory.Frobenian.FactorHolomorphic`:

- **Model pole exponent and Selberg–Delange leading constant (`NumberTheory.rayClassModelExponent`, `NumberTheory.rayClassModelLeadingConst`)**: records the net pole exponent $w = \sum_{\chi_F = 1} c_F$ and the Selberg–Delange leading constant $\Gamma(w)^{-1} \exp(\sum_F c_F \ell_F(1))$ built from `NumberTheory.factorLogAtOne`.
- **Star-convex holomorphic factorization (`NumberTheory.exists_model_holomorphic_factor`)**: constructs a single holomorphic function $H_0$ on an open zero-free neighborhood of $\mathrm{Re}(s) \ge 1$ (including a closed disk $\overline{B}(1, \rho_0)$) such that $L(s, F_L) = H_0(s) (s - 1)^{-w}$ on $\mathrm{Re}(s) > 1$ and $\|H_0(s)\| \le C_L T^{M_L}$ on $1 - \eta_L(2T)/2 \le \mathrm{Re}(s) \le 2$, $|\mathrm{Im}(s)| \le T$.

**Main declarations**

- `NumberTheory.rayClassModelExponent`
- `NumberTheory.rayClassModelExponent_def`
- `NumberTheory.rayClassModelExponent_nil`
- `NumberTheory.rayClassModelExponent_cons`
- `NumberTheory.rayClassModelLeadingConst`
- `NumberTheory.rayClassModelLeadingConst_def`
- `NumberTheory.exists_model_holomorphic_factor`

**Literature-linked results**

- *theorem, close match* — Ray-class model exponent, leading Gamma reciprocal constant, and holomorphic factorization L(s) = (s - 1)^{-m} H(s). (5 declarations; Delange 1971; Selberg 1954; Tenenbaum 2015; Serre 2003)

**Sources**: [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Delange 1971](https://doi.org/10.4064/aa-19-2-105-146), *Sur des formules de Atle Selberg*; [Selberg 1954](https://doi.org/10.18311/jims/1954/17018), *Note on a Paper By L. G. Sathe*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Serre 2003](https://doi.org/10.1007/978-3-642-39816-2_108), *Divisibilité de certaines fonctions arithmétiques*


### Polynomial Piltz Divisor-Sum Asymptotics and Short-Interval Majorants

`PaperLib.NumberTheory.Frobenian.PiltzShortInterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Frobenian/PiltzShortInterval.lean) · 8 public theorems · 0 definitions · 1,471 lines

This module establishes the polynomial Piltz divisor-sum asymptotic with power-saving remainder for the generalized integer-order divisor function `ArithmeticFunction.divisorPow (M : ℝ)` ($M \ge 1$) and deduces the short-interval upper bound over $(x e^{-u}, x]$.

**Main declarations**

- `Real.exists_eulerConst_sum_Icc_log_pow_div_sub_le`
- `Real.exists_sum_Icc_log_pow_div_rpow_le`
- `ArithmeticFunction.sum_Icc_mul_hyperbola`
- `ArithmeticFunction.abs_sum_Icc_divisorPow_one_sub_le`
- `ArithmeticFunction.sum_Icc_divisorPow_two_pos`
- `ArithmeticFunction.sum_Ioc_divisorPow_two_pos_witness`
- `ArithmeticFunction.exists_polynomial_sum_Icc_divisorPow_natCast_sub_le`
- `ArithmeticFunction.exists_sum_Ioc_divisorPow_natCast_le`

**Literature-linked results**

- *theorem, exact match* — Harmonic log-power estimates, Dirichlet hyperbola Piltz divisor asymptotics, and short-interval tau_k bounds. (8 declarations; Montgomery & Vaughan 2006; Selberg 1954; Delange 1971; Davenport 1980)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Selberg 1954](https://doi.org/10.18311/jims/1954/17018), *Note on a Paper By L. G. Sathe*; [Delange 1971](https://doi.org/10.4064/aa-19-2-105-146), *Sur des formules de Atle Selberg*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*


### Effective Prime Asymptotics, Mertens Sums, and Mertens Products for Frobenian Functions

`PaperLib.NumberTheory.Frobenian.PrimeAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Frobenian/PrimeAsymptotics.lean) · 4 public theorems · 0 definitions · 549 lines

This module proves the four classical prime-asymptotic theorems for any Frobenian function `ρ : ℕ → ℂ` (`NumberTheory.IsFrobenian ρ`):

- `NumberTheory.exists_abs_frob_chebotarev_log_sub_le`: `∑_{p ≤ x} ρ(p) log p = m(ρ) x + O(x exp(-c √(log x)))` for `x ≥ 2`, via character-table expansion (`TauCeti.basisIrreducibleCharacter`), Brauer monomial induction (`TauCeti.LFunctions.mem_range_monomialIndHom_of_mem_virtualCharacters`), and `NumberTheory.exists_abs_indClassFun_prime_sum_sub_le`.
- `NumberTheory.exists_abs_frob_chebotarev_primeCounting_sub_le`: `∑_{p ≤ x} ρ(p) = m(ρ) ∫_2^x (log t)⁻¹ dt + O(x exp(-c √(log x)))` for `x ≥ 2`, via `NumberTheory.abel_primeCounting_of_primeLog_sub_le`.
- `NumberTheory.exists_abs_frob_mertensSum_sub_le`: `∑_{p ≤ x} ρ(p) / p = m(ρ) log(log x) + C_ρ + O((log x)⁻¹)` for `x ≥ 2`, with `C_ρ.im = 0` whenever `ρ` is real-valued on primes, via `NumberTheory.abel_mertensSum_of_primeLog_sub_le`.
- `NumberTheory.tendsto_frob_mertensProduct`: `∏_{p ≤ x, ‖ρ(p)‖ < p} (1 + ρ(p) / p) / (log x)^{m(ρ)} → C'_ρ` as `x → ∞` with `C'_ρ ≠ 0`, and `C'_ρ.im = 0 ∧ 0 < C'_ρ.re` whenever `ρ` is real-valued on primes.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_abs_frob_chebotarev_log_sub_le`, `exists_abs_frob_chebotarev_primeCounting_sub_le`, `exists_abs_frob_mertensSum_sub_le`, `tendsto_frob_mertensProduct`

**Literature-linked results**

- *theorem, exact match* — Effective weighted prime-log, prime-counting, Mertens sum, and Mertens Euler product asymptotics for Frobenian prime functions. (4 declarations; Serre 2003; Serre 1981; Tschebotareff 1926; Lagarias, Montgomery & Odlyzko 1979)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Serre 2003](https://doi.org/10.1007/978-3-642-39816-2_108), *Divisibilité de certaines fonctions arithmétiques*; [Serre 1981](https://doi.org/10.1007/bf02698692), *Quelques applications du théorème de densité de Chebotarev*; [Tschebotareff 1926](https://doi.org/10.1007/bf01206606), *Die Bestimmung der Dichtigkeit einer Menge von Primzahlen, welche zu einer gegebenen Substitutionsklasse gehören*; [Lagarias, Montgomery & Odlyzko 1979](https://doi.org/10.1007/bf01390234), *A bound for the least prime ideal in the Chebotarev Density Theorem*; [Brauer 1947](https://doi.org/10.2307/1969183), *On Artin's L-Series with General Group Characters*


### Abel Partial Summation for Prime-Logarithm Asymptotics

`PaperLib.NumberTheory.Frobenian.PrimeAsymptoticsAbel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Frobenian/PrimeAsymptoticsAbel.lean) · 2 public theorems · 0 definitions · 670 lines

This module extracts the two Abel-summation transfers from effective prime-logarithm asymptotics (`∑_{p ≤ x} ρ(p) log p = m x + O(x exp(-c₁ √(log x)))`) to prime-counting asymptotics and Mertens harmonic sums:

- `NumberTheory.abel_primeCounting_of_primeLog_sub_le`: `∑_{p ≤ x} ρ(p) = m ∫_2^x (log t)⁻¹ dt + O(x exp(-c √(log x)))` for `x ≥ 2`, by Abel partial summation against `(log t)⁻¹`.
- `NumberTheory.abel_mertensSum_of_primeLog_sub_le`: `∑_{p ≤ x} ρ(p) / p = m log(log x) + C_ρ + O((log x)⁻¹)` for `x ≥ 2`, with `C_ρ.im = 0` whenever `ρ` is real-valued on primes and `m` satisfies that implication, by Abel partial summation against `(t log t)⁻¹`.

**Public declarations** (extracted from source; the module docstring lists none)

`abel_primeCounting_of_primeLog_sub_le`, `abel_mertensSum_of_primeLog_sub_le`

**Literature-linked results**

- *theorem, exact match* — Stieltjes-Abel summation transferring Chebyshev prime-log asymptotics to prime counting and Mertens sums. (2 declarations; Montgomery & Vaughan 2006; Tenenbaum 2015; Serre 2003)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Serre 2003](https://doi.org/10.1007/978-3-642-39816-2_108), *Divisibilité de certaines fonctions arithmétiques*


### Trapezoid Contour Weight and Bilateral Laplace Strip Bounds

`PaperLib.NumberTheory.Frobenian.PrimeAsymptoticsContour` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Frobenian/PrimeAsymptoticsContour.lean) · 21 public theorems · 1 definitions · 483 lines

This module defines the piecewise-linear trapezoid contour weight `NumberTheory.trapWeight` on `[0, 1]` and establishes its closed-form bilateral Laplace transform, contour admissibility, and vertical-strip bounds used in effective ray-class and Frobenian prime-number asymptotics.

**Main declarations**

- `NumberTheory.trapWeight`, `NumberTheory.trapWeight_def`: piecewise-linear trapezoid weight on `[0, 1]` with slope `δ⁻¹` on `[0, δ]`, plateau `1` on `[δ, 1 - δ]`, and slope `-δ⁻¹` on `[1 - δ, 1]`.
- `NumberTheory.trapWeight_zero`, `NumberTheory.trapWeight_nonneg`, `NumberTheory.trapWeight_le_one`, `NumberTheory.trapWeight_eq_zero_of_notMem`, `NumberTheory.continuous_trapWeight`, `NumberTheory.trapWeight_eq_left`, `NumberTheory.trapWeight_eq_mid`, `NumberTheory.trapWeight_eq_right`: pointwise, support, and continuity properties.
- `NumberTheory.bilatLaplace_trapWeight`, `NumberTheory.isAdmissibleContourWeight_trapWeight`: explicit bilateral Laplace transform and contour admissibility for `0 < δ < 1 / 2`.
- `NumberTheory.norm_bilatLaplace_trapWeight_neg_le_exp`, `NumberTheory.norm_bilatLaplace_trapWeight_neg_le_div_norm_sq`, `NumberTheory.norm_bilatLaplace_trapWeight_half_line_le`, `NumberTheory.norm_bilatLaplace_trapWeight_zero_le`, `NumberTheory.norm_mul_bilatLaplace_trapWeight_sub_le`: strip, half-line, and main-term bounds.
- `NumberTheory.log_add_four_le_eight_rpow`, `NumberTheory.summable_succ_rpow_neg_three_halves`, `NumberTheory.integrable_one_add_abs_rpow_neg_three_halves`, `NumberTheory.inv_quarter_add_sq_le`, `NumberTheory.log_abs_add_three_div_quarter_add_sq_le`: strip-summation and vertical-integral dominating bounds.

**Literature-linked results**

- *theorem, close match* — Piecewise-linear trapezoidal weight, exact bilateral Laplace transform, quadratic height decay, and critical-strip contour bounds. (21 declarations; Lagarias, Montgomery & Odlyzko 1979; Montgomery & Vaughan 2006; Davenport 1980)

**Sources**: [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Lagarias, Montgomery & Odlyzko 1979](https://doi.org/10.1007/bf01390234), *A bound for the least prime ideal in the Chebotarev Density Theorem*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*


### Effective Prime Number Theorem for Ray Class Characters

`PaperLib.NumberTheory.Frobenian.PrimeAsymptoticsHecke` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Frobenian/PrimeAsymptoticsHecke.lean) · 1 public theorems · 0 definitions · 777 lines

This module proves the effective Prime Number Theorem for any primitive or imprimitive ray class character `χ : RayClassCharacter 𝔪` over a number field `E`:

- `NumberTheory.exists_abs_rayClassLogDeriv_sum_sub_le`: `∑ n ∈ Finset.Icc 1 ⌊x⌋₊, rayClassLogDerivCoeff χ n = 1_{χ=1} x + O(x exp(-c √(log x)))` for all `x ≥ 2`, proved unconditionally from `heckeTate_analyticZeros_explicitFormula_and_primeIdeal` using the trapezoid contour weight `NumberTheory.trapWeight` (`PrimeAsymptoticsContour`), `NumberTheory.norm_rayClassLogDerivCoeff_le`, and `NumberTheory.sum_zeros_side_le` (`PrimeAsymptoticsZeros`).

**Public declarations** (extracted from source; the module docstring lists none)

`exists_abs_rayClassLogDeriv_sum_sub_le`

**Literature-linked results**

- *theorem, exact match* — Chebyshev prime-sum asymptotic for ray-class characters subtracting the principal-character pole contribution. (1 declaration; Lagarias, Montgomery & Odlyzko 1979; Serre 1981; Brauer 1947; Davenport 1980)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Lagarias, Montgomery & Odlyzko 1979](https://doi.org/10.1007/bf01390234), *A bound for the least prime ideal in the Chebotarev Density Theorem*; [Serre 1981](https://doi.org/10.1007/bf02698692), *Quelques applications du théorème de densité de Chebotarev*; [Brauer 1947](https://doi.org/10.2307/1969183), *On Artin's L-Series with General Group Characters*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*


### Effective Prime-Logarithm Asymptotic for Monomial Subgroup Characters

`PaperLib.NumberTheory.Frobenian.PrimeAsymptoticsSubgroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Frobenian/PrimeAsymptoticsSubgroup.lean) · 1 public theorems · 5 definitions · 601 lines

This module translates the effective Prime Number Theorem for ray-class characters (`NumberTheory.exists_abs_rayClassLogDeriv_sum_sub_le`) to characters `Ind_H^G ψ` induced from a one-dimensional character `ψ : H →* ℂˣ` of a subgroup `H ≤ Gal(L / ℚ)`:

- `NumberTheory.exists_abs_indClassFun_prime_sum_sub_le`: for any finite Galois extension `L / ℚ`, subgroup `H ≤ Gal(L / ℚ)`, linear character `ψ : H →* ℂˣ`, exceptional finite set `S`, and unramified Frobenius assignment `p ↦ frob p`, `∑_{p ≤ x, p ∉ S} (Ind_H^G ψ)(frob p) log p = 1_{ψ = 1} x + O(x exp(-c √(log x)))` for all `x ≥ 2`, matching unramified primes exactly to degree-one primes of `L^H` and absorbing ramified primes and prime powers via `NumberTheory.norm_rayClassLogDerivCoeff_le` and `Chebyshev.exists_classical_pnt_bounds`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_abs_indClassFun_prime_sum_sub_le`

**Literature-linked results**

- *theorem, exact match* — Prime-sum asymptotic for induced cyclic Galois class functions bridging Hecke L-functions to general Galois representations. (1 declaration; Brauer 1947; Serre 1981; Tschebotareff 1926; Lagarias, Montgomery & Odlyzko 1979)

**Sources**: [Serre 1988](https://doi.org/10.1007/978-1-4612-1035-1), *Algebraic Groups and Class Fields*; [Brauer 1947](https://doi.org/10.2307/1969183), *On Artin's L-Series with General Group Characters*; [Serre 1981](https://doi.org/10.1007/bf02698692), *Quelques applications du théorème de densité de Chebotarev*; [Tschebotareff 1926](https://doi.org/10.1007/bf01206606), *Die Bestimmung der Dichtigkeit einer Menge von Primzahlen, welche zu einer gegebenen Substitutionsklasse gehören*; [Lagarias, Montgomery & Odlyzko 1979](https://doi.org/10.1007/bf01390234), *A bound for the least prime ideal in the Chebotarev Density Theorem*


### Ray-Class Von Mangoldt Bound and Critical-Strip Zero-Sum Estimate

`PaperLib.NumberTheory.Frobenian.PrimeAsymptoticsZeros` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Frobenian/PrimeAsymptoticsZeros.lean) · 6 public theorems · 0 definitions · 498 lines

This module establishes the two technical auxiliary bounds required in the effective Prime Number Theorem for ray-class characters (`NumberTheory.exists_abs_rayClassLogDeriv_sum_sub_le`):

- `NumberTheory.norm_rayClassLogDerivCoeff_le`: uniform bound `‖rayClassLogDerivCoeff χ n‖ ≤ [E : ℚ] * ArithmeticFunction.vonMangoldt n` via fiber-counting over rational primes and inertia degrees (`TauCeti.normCoeff_eq_sum_normFiber`).
- `NumberTheory.rayClassHeckeL_eq_zero_of_analyticOrderNatAt_ne_zero`, `NumberTheory.finset_sum_analyticOrderNatAt_le_bandZeroCount`: non-vanishing-order conversion and local band zero-count inequality against `TauCeti.LFunctions.rayClassBandZeroCount`.
- `NumberTheory.sum_zeros_side_le`: dyadic/unit-band summation bound for critical-strip zeros above height `T_lo ≥ 1` weighted by `bilatLaplace (trapWeight δ)`, using `NumberTheory.log_add_four_le_eight_rpow` and `NumberTheory.summable_succ_rpow_neg_three_halves`.

**Public declarations** (extracted from source; the module docstring lists none)

`norm_rayClassLogDerivCoeff_le`, `rayClassHeckeL_eq_zero_of_analyticOrderNatAt_ne_zero`, `finset_sum_analyticOrderNatAt_le_bandZeroCount`, `sum_zeros_side_le`, `finset_sum_Icc_eq_add_Ioc`, `rayClassLogDeriv_small_x_bound`

**Literature-linked results**

- *theorem, close match* — Degree-weighted von Mangoldt majorant for ray-class logarithmic derivatives and weighted critical-strip zero summation. (6 declarations; Lagarias, Montgomery & Odlyzko 1979; Serre 1981; Davenport 1980; Brauer 1947)

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Lagarias, Montgomery & Odlyzko 1979](https://doi.org/10.1007/bf01390234), *A bound for the least prime ideal in the Chebotarev Density Theorem*; [Serre 1981](https://doi.org/10.1007/bf02698692), *Quelques applications du théorème de densité de Chebotarev*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Brauer 1947](https://doi.org/10.2307/1969183), *On Artin's L-Series with General Group Characters*


