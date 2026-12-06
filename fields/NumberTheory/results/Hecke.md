# Hecke

Area `PaperLib.NumberTheory.Hecke` of DeepMind's PaperLib: 14 modules, 386 public theorems, 56 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AntiInvolution` | 36 | Hecke Anti-Involutions, Opposite Ring Equivalences, and Group-Theoretic Collapse |
| `BoundaryExamples` | 2 | Boundary Examples and Non-Vacuity Benchmarks for Hecke L-Functions |
| `BoundaryLogDeriv` | 18 | Dirichlet Polynomials of `-L_f'(s, χ) / L_f(s, χ)` on the 1-Line |
| `EulerLogTail` | 7 | Partial-Summation Tail Remainders for Euler-Logarithm Dirichlet Series |
| `GeneratingSeries` | 47 | Global Multiplication Table and Rational Generating Series for `GL₂` and `Γ₀(N)` |
| `HeckeBoundary` | 29 | Hecke Character Dichotomy, Boundary of `-L_f'/L_f`, and Mertens' Estimate |
| `HeckeConductor` | 9 | Finite Conductor Ramified Places and Unramified Prime-Power Weights |
| `HeckePolynomial` | 52 | Tamagawa–Satake Local Hecke Polynomials for `GLₙ` |
| `LevelOnePeriodTauInterop/PeriodTauBridge` | 59 | Level-One Hecke Operators, Period Polynomials, and Ramanujan's Tau Function |
| `MellinLeftHardy` | 21 | Complements on the Mellin Transform and Left Half-Plane Hardy Spaces |
| `Normalizer` | 45 | Group Transport and Normalizer Homomorphisms for Hecke Rings |
| `ScalarExtension` | 40 | Coefficient Pushforward and Base Change for Hecke Coset Modules and Hecke Rings |
| `SlowGrowthWitness` | 6 | Slow Growth Near Poles: Canonical Examples and Sharpness Counterexample |
| `StripRegularity` | 15 | Split-Exponential Hardy Bounds and Smooth Regularity for Converse Mellin Inversion |

### Hecke Anti-Involutions, Opposite Ring Equivalences, and Group-Theoretic Collapse

`PaperLib.NumberTheory.Hecke.AntiInvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Hecke/AntiInvolution.lean) · 36 public theorems · 11 definitions · 856 lines

For any diagonal Hecke pair `(H, Δ)` in a group `G` and any anti-involution `ι : HeckeAntiInvolution Δ H` — without assuming that `ι` fixes double cosets — Shimura's multiplication multiplicities reverse order (`HeckeAntiInvolution.multiplicity_bar`): `m(g₁, g₂; d) = m(bar g₂, bar g₁; bar d)`. Reindexing finitely supported coefficients along the induced involution on `HeckeCoset Δ H H` produces an involutive `R`-linear equivalence `HeckeAntiInvolution.onHeckeRing` over any semiring `R` that reverses products of unit basis elements, and over any commutative semiring `R` reverses general convolution products (`HeckeAntiInvolution.onHeckeRing_mul`) and bundles into an involutive ring isomorphism `HeckeAntiInvolution.toOppositeRingEquiv : 𝕋 Δ H R ≃+* (𝕋 Δ H R)ᵐᵒᵖ`.

**Main declarations**

- `HeckeAntiInvolution.onHeckeCoset_one`, `HeckeAntiInvolution.heckeCosetEquiv`, `HeckeAntiInvolution.multiplicity_bar`
- `HeckeAntiInvolution.onHeckeRing`, `HeckeAntiInvolution.onHeckeRing_mul`, `HeckeAntiInvolution.toOppositeRingEquiv`, `HeckeAntiInvolution.commute_iff_onHeckeRing_mul_eq`
- `IsHeckeTriple.of_subgroup`, `HeckeAntiInvolution.inv`, `LeftCosetModule.degRight`
- `IsHeckeTriple.instSelf`, `HeckeCoset.instUniqueSelf`, `HeckeCosetModule.selfRingEquiv`
- `IsHeckeTriple.instTopOfNormal`, `HeckeCoset.quotientGroupEquiv`, `HeckeCoset.degree_top_of_normal`, `HeckeCosetModule.monoidAlgebraQuotientRingEquiv`
- `HeckeCosetModule.exists_not_commute_perm_fin3`, `HeckeCosetModule.exists_inv_onHeckeRing_perm_fin3_witness`

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Shimura 1971](https://zbmath.org/?q=an%3A0221.10029), *Introduction to the Arithmetic Theory of Automorphic Functions*; [Krieg 1990](https://doi.org/10.1090/memo/0435), *Hecke algebras*


### Boundary Examples and Non-Vacuity Benchmarks for Hecke L-Functions

`PaperLib.NumberTheory.Hecke.BoundaryExamples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Hecke/BoundaryExamples.lean) · 2 public theorems · 0 definitions · 177 lines

This module instantiates the boundary oscillation and convergence theory of `PaperLib.NumberTheory.Hecke.BoundaryLogDeriv` and `PaperLib.NumberTheory.Hecke.HeckeBoundary` over `ℚ`, verifying that both branches of the norm-one idele class group `C_ℚ¹` dichotomy are inhabited on genuine characters:

1. **Trivial on `C_ℚ¹`**: `PaperLib.NumberTheory.Hecke.heckeCharVonMangoldtPoly_rat_one_bench` specializes `heckeCharVonMangoldtPoly_trivial_on_normOne` to `χ = 1` on `ℚ` and the compact singleton `{1 + I}`, obtaining the `1 + I` oscillation identity, decay of the analytic remainder to `0`, and Mertens' `O(1)` bound at `1`.
2. **Nontrivial on `C_ℚ¹`**: `PaperLib.NumberTheory.Hecke.exists_nontrivial_on_normOne_rat_bench` inflates the nontrivial quadratic Dirichlet character modulo `3` via `TauCeti.GlobalNumberFields.ratDirichletEquiv` to a unitary finite-order Hecke character `χ : HeckeCharacter ℚ` nontrivial on `IdeleClassGroup.normOne ℚ` with convergence `heckeCharVonMangoldtPoly χ 1 x → -logDeriv (unitaryHeckeLFunctionMeromorphic χ hχ) 1`.

**Main results**

- `PaperLib.NumberTheory.Hecke.heckeCharVonMangoldtPoly_rat_one_bench`: benchmark instantiation of the trivial-on-`C_ℚ¹` boundary theorem at `χ = 1` over `ℚ`.
- `PaperLib.NumberTheory.Hecke.exists_nontrivial_on_normOne_rat_bench`: concrete unitary Hecke character over `ℚ` nontrivial on `C_ℚ¹` (from the quadratic character modulo `3`) satisfying 1-line convergence at `s = 1`.

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Hecke 1920](https://doi.org/10.1007/bf01202991), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Dirichlet Polynomials of `-L_f'(s, χ) / L_f(s, χ)` on the 1-Line

`PaperLib.NumberTheory.Hecke.BoundaryLogDeriv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Hecke/BoundaryLogDeriv.lean) · 18 public theorems · 4 definitions · 595 lines

This module assembles the boundary analytic theory on the 1-line `Re s = 1` for truncated logarithmic-derivative Dirichlet polynomials of finite Hecke `L`-functions for every number field `K` (universe-polymorphic) and every continuous unitary Hecke character `χ : GlobalNumberFields.HeckeCharacter K` (`χ.shift = 0`), combining `PaperLib.NumberTheory.LSeries.EffectivePerron`, `PaperLib.NumberTheory.LSeries.UniformConvergence`, and `PaperLib.NumberTheory.Hecke.HeckeBoundary`:

1. **Perron-safe cutoffs**: `PaperLib.NumberTheory.Hecke.perronSafeSet`, the cofinal set `J_b = ℤ ∪ {x : ℝ | ∀ n : ℤ, b ≤ |x - n|}` of cutoffs at distance `0` or at least `b` from `ℤ`.
2. **Convergence and oscillation on the 1-line (trivial on `C_K¹`)**: for `χ = |·|_K^{-i t₀}`, `∑_{N(I) ≤ x} Λ_{K, χ}(I) / N(I)^s = -ζ_K'(s - i t₀) / ζ_K(s - i t₀) +` `x^{1 + i t₀ - s} / (1 + i t₀ - s) + f_x(s)` (`s ≠ 1 + i t₀`), where `f_x` (`PaperLib.NumberTheory.Hecke.heckeLogDerivTrivialRem`) is analytic on `Re s = 1` and converges uniformly to `0` on every compact subset `S ⊆ {s : ℂ | s.re = 1}`, together with Mertens' estimate `O(1)` at `s = 1 + i t₀`.
3. **Convergence on the 1-line (nontrivial on `C_K¹`)**: for unitary `χ` nontrivial on `C_K¹`, `∑_{N(I) ≤ x} Λ_{K, χ}(I) / N(I)^s = -L_f'(s, χ) / L_f(s, χ) + f_x(s)`, where `f_x` (`PaperLib.NumberTheory.Hecke.heckeLogDerivNontrivialRem`) is analytic on `Re s ≥ 1` and converges uniformly to `0` on every compact subset `S ⊆ {s : ℂ | s.re = 1}`.
4. **Effective Perron specialization on the 1-line**: quantitative finite-height Perron estimates for `heckeCharVonMangoldtPoly χ s x` at both non-integer and integer cutoffs.

**Main definitions**

- `PaperLib.NumberTheory.Hecke.perronSafeSet`: the set `J_b = {x : ℝ | (∃ n : ℤ, (n : ℝ) = x) ∨ ∀ n : ℤ, b ≤ |x - n|}`.
- `PaperLib.NumberTheory.Hecke.heckeLogDerivTrivialRem`: explicit analytic remainder `f_x(s)` for `χ = HeckeCharacter.normPow K (-(Complex.I * t₀))`.
- `PaperLib.NumberTheory.Hecke.heckeLogDerivNontrivialRem`: explicit analytic remainder `f_x(s)` for unitary `χ` nontrivial on `C_K¹`.

**Main results**

- `PaperLib.NumberTheory.Hecke.neBot_atTop_inf_perronSafeSet`: cofinality of `perronSafeSet b`.
- `PaperLib.NumberTheory.Hecke.tendstoUniformlyOn_heckeLogDerivTrivialRem` and `PaperLib.NumberTheory.Hecke.heckeCharVonMangoldtPoly_trivial_on_normOne`: convergence and oscillation on the 1-line when `χ` is trivial on `C_K¹`.
- `PaperLib.NumberTheory.Hecke.tendstoUniformlyOn_heckeCharVonMangoldtPoly` and `PaperLib.NumberTheory.Hecke.heckeCharVonMangoldtPoly_nontrivial_on_normOne`: uniform convergence on the 1-line when `χ` is nontrivial on `C_K¹`.
- `PaperLib.NumberTheory.Hecke.heckeCharVonMangoldtPoly_perron_nonInt` and `PaperLib.NumberTheory.Hecke.heckeCharVonMangoldtPoly_perron_nat`: effective Perron estimates on `Re s = 1`.

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Hecke 1920](https://doi.org/10.1007/bf01202991), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Newman 1980](https://doi.org/10.1080/00029890.1980.11995126), *Simple Analytic Proof of the Prime Number Theorem*


### Partial-Summation Tail Remainders for Euler-Logarithm Dirichlet Series

`PaperLib.NumberTheory.Hecke.EulerLogTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Hecke/EulerLogTail.lean) · 7 public theorems · 1 definitions · 590 lines

This module defines the reciprocal-logarithm partial-summation tail remainder `tailRemainder` associated to a sequence of functions `f : ℕ → ℂ → ℂ` and a real cutoff `x : ℝ`, establishes its continuity and uniform `O(ε / log x)` asymptotic decay on subsets `S ⊆ ℂ`, computes its explicit logarithmic form for the pole-oscillation kernel `heckePoleOscillation t₀` for `2 < x`, and proves uniform convergence of both norm-grouped integer tail sums `∑ n ∈ Icc ⌈x⌉₊ N, weightEulerLogTerm w n s` and prime-power ideal tail sums over `x ≤ N(A) ≤ X` from an additive decomposition of the logarithmic-derivative partial sums `weightLogDerivPartialSum w (n : ℝ) s = L₀ s + g n s + f n s` for any multiplicative ideal weight `w` over a number field `F` (universe-polymorphic).

**Main definitions**

- `PaperLib.NumberTheory.Hecke.tailRemainder`: the partial-summation tail remainder `-invLogWeight (⌈x⌉₊ - 1) * f (⌈x⌉₊ - 1) s - ∑' n, if ⌈x⌉₊ ≤ n then f (n - 1) s * invLogDiff n else 0`.

**Main results**

- `PaperLib.NumberTheory.Hecke.tailRemainder_def` and `PaperLib.NumberTheory.Hecke.tailRemainder_zero`: the defining formula and vanishing at the identically zero sequence.
- `PaperLib.NumberTheory.Hecke.tailRemainder_poleOscillation_eq` and `PaperLib.NumberTheory.Hecke.tailRemainder_poleOscillation_eq_real`: explicit logarithmic forms for `heckePoleOscillation t₀` when `2 < x`.
- `PaperLib.NumberTheory.Hecke.continuousOn_tailRemainder`: continuity on `S` for `2 < x` when each `f n` (`1 ≤ n`) is continuous and uniformly bounded on `S`.
- `PaperLib.NumberTheory.Hecke.norm_tailRemainder_lt_two_mul_div_log`: uniform `< 2 * ε / Real.log x` asymptotic bound when `f → 0` uniformly on `S`.
- `PaperLib.NumberTheory.Hecke.tendstoUniformlyOn_weightEulerLogTerm_of_decomp`: uniform convergence on `S` of both integer-norm and prime-power Euler-logarithm tails to `tailRemainder g x s + tailRemainder f x s` for every `2 < x`.

**Sources**: [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Conrad 2005](https://doi.org/10.4153/cjm-2005-012-6), *Partial Euler Products on the Critical Line*


### Global Multiplication Table and Rational Generating Series for `GL₂` and `Γ₀(N)`

`PaperLib.NumberTheory.Hecke.GeneratingSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Hecke/GeneratingSeries.lean) · 47 public theorems · 8 definitions · 789 lines

This module develops the global multiplicative structure and formal prime-power generating series of the integral Hecke rings of `GL₂(ℚ)` at level one (`IntegralHeckeRing 2`) and congruence level `Γ₀(N)` (`𝕋 (Delta0 N) ((Gamma0 N).map (mapGL ℚ)) ℤ`), building directly on the local coset, degree, and recurrence foundations in `TauCeti.NumberTheory.HeckeRing.GL2`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.HeckeRing.GL2.heckeTScalarMonoidWithZeroHom`: `c ↦ T(c, c)` as `ℕ →*₀ IntegralHeckeRing 2`.
- `PaperLib.HeckeRing.GL2.heckeTArithFun`: Shimura's `T(m)` as an `ArithmeticFunction (IntegralHeckeRing 2)`.
- `PaperLib.HeckeRing.GL2.heckeTPrimePowerSeries`, `PaperLib.HeckeRing.GL2.heckeTEulerDenom`, `PaperLib.HeckeRing.GL2.heckeTEulerDenomUnit`: level-one prime-power generating series, quadratic Euler denominator, and bundled unit in `(PowerSeries (IntegralHeckeRing 2))ˣ`.
- `PaperLib.HeckeRing.GL2.heckeTGamma0PrimePowerSeries`, `PaperLib.HeckeRing.GL2.heckeTGamma0EulerDenom`, `PaperLib.HeckeRing.GL2.heckeTGamma0EulerDenomUnit`: level-`Γ₀(N)` prime-power generating series, quadratic Euler denominator, and bundled unit.

**Main results**

- `PaperLib.HeckeRing.GL2.heckeTScalar_mul`: `T(ab, ab) = T(a, a) * T(b, b)` for all `a, b : ℕ`.
- `PaperLib.HeckeRing.GL2.mul_comm_integralHeckeRing_two`, `PaperLib.HeckeRing.GL2.heckeTScalar_comm`: commutativity of `IntegralHeckeRing 2` and centrality `Commute (heckeTScalar c) f`.
- `PaperLib.HeckeRing.GL2.deg_heckeTScalar`: `deg (T(c, c)) = if c = 0 then 0 else 1`.
- `PaperLib.HeckeRing.GL2.heckeT_mul_eq_sum_divisors_gcd`: unconditional level-one global multiplication table `T(m) * T(n) = ∑ d ∈ (gcd m n).divisors, d • (T(d, d) * T(m * n / d ^ 2))`.
- `PaperLib.HeckeRing.GL2.isMultiplicative_heckeTArithFun`: multiplicativity of `heckeTArithFun`.
- `PaperLib.HeckeRing.GL2.sigma_one_mul_eq_sum_divisors_gcd`, `PaperLib.HeckeRing.GL2.sigma_one_mul_eq_sum_divisors_gcd_nat`: divisor-sum product identity for `σ₁`.
- `PaperLib.HeckeRing.GL2.heckeT_mem_of_forall_prime_dvd`, `PaperLib.HeckeRing.GL2.heckeTDiag_mem_of_forall_prime_dvd`, `PaperLib.HeckeRing.GL2.closure_heckeT_prime_heckeTScalar_prime_eq_top`: subring membership and global generation of `IntegralHeckeRing 2` by prime operators `T(p)` and `T(p, p)`.
- `PaperLib.HeckeRing.GL2.heckeTEulerDenom_mul_heckeTPrimePowerSeries`, `PaperLib.HeckeRing.GL2.heckeTPrimePowerSeries_mul_heckeTEulerDenom`, `PaperLib.HeckeRing.GL2.euler_denom_mul_sigma_one_prime_pow_series`: rational generating-series identities in `PowerSeries (IntegralHeckeRing 2)` and `PowerSeries ℤ`.
- `PaperLib.HeckeRing.GL2.heckeTGamma0EulerDenom_mul_heckeTGamma0PrimePowerSeries`, `PaperLib.HeckeRing.GL2.heckeTGamma0PrimePowerSeries_mul_heckeTGamma0EulerDenom`, `PaperLib.HeckeRing.GL2.coeff_heckeTGamma0PrimePowerSeries_of_prime`, `PaperLib.HeckeRing.GL2.heckeTGamma0EulerDenom_of_not_coprime`, `PaperLib.HeckeRing.GL2.coeff_heckeTGamma0PrimePowerSeries_of_not_coprime`: unconditional inverse identity, prime-coefficient identification, and bad-prime linear degeneration at level `Γ₀(N)`.

**Sources**: [Shimura 1971](https://zbmath.org/?q=an%3A0221.10029), *Introduction to the Arithmetic Theory of Automorphic Functions*; [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*


### Hecke Character Dichotomy, Boundary of `-L_f'/L_f`, and Mertens' Estimate

`PaperLib.NumberTheory.Hecke.HeckeBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Hecke/HeckeBoundary.lean) · 29 public theorems · 5 definitions · 1,420 lines

For any number field `K` (universe-polymorphic) and any Hecke character `χ : HeckeCharacter K`, this module establishes the norm-one classification, von Mangoldt Dirichlet polynomial bounds, canonical meromorphic continuation of `L_f(s, χ)`, analyticity of `-L_f'/L_f` along `Re s ≥ 1`, and Mertens' estimate for norm characters. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.NumberTheory.Hecke.heckeCharVonMangoldt`: ideal von Mangoldt transform `Λ_K · χ` twisted by a Hecke character `χ`.
- `PaperLib.NumberTheory.Hecke.heckeCharVonMangoldtPoly`: partial Dirichlet polynomial `∑_{N(I) ≤ x} Λ_K(I) χ(I) / N(I)^s`.
- `PaperLib.NumberTheory.Hecke.unitaryHeckeLFunctionMeromorphic`: canonical whole-plane meromorphic normal-form continuation of `L_f(s, χ)` from `Re s > 1`.

**Main results**

- **Classification on the norm-one idele class group `C_K¹`** (`IdeleClassGroup.normOne K`):
- `PaperLib.NumberTheory.Hecke.heckeCharacter_normPow_injective`: `z ↦ HeckeCharacter.normPow K z` is injective.
- `PaperLib.NumberTheory.Hecke.heckeCharacter_trivial_on_normOne_iff`: `χ` is trivial on `C_K¹` iff `χ = HeckeCharacter.normPow K z` for some `z : ℂ`.
- `PaperLib.NumberTheory.Hecke.unitaryHeckeCharacter_trivial_on_normOne_iff` and `PaperLib.NumberTheory.Hecke.unitaryHeckeCharacter_nontrivial_on_normOne_iff`: the unitary dichotomy (`χ = normPow K (-(I * t₀))` vs `∀ t : ℝ, χ ≠ normPow K (I * t)`).
- **Coefficient and absolute-convergence majorants**:
- `PaperLib.NumberTheory.Hecke.norm_normCoeff_heckeCharVonMangoldt_le_primeVonMangoldtCoeff`, `PaperLib.NumberTheory.Hecke.primeVonMangoldtCoeff_le_finrank_mul_log`, `PaperLib.NumberTheory.Hecke.norm_normCoeff_heckeCharVonMangoldt_le`, and `PaperLib.NumberTheory.Hecke.exists_tsum_norm_LSeries_term_heckeCharVonMangoldt_le`.
- **Analytic boundary of `-L_f'/L_f` (nontrivial and norm-power branches)**:
- `PaperLib.NumberTheory.Hecke.unitaryHeckeLFunction_eq_LSeries`, `PaperLib.NumberTheory.Hecke.analyticOnNhd_unitaryHeckeLFunction_of_nontrivial_on_normOne`, `PaperLib.NumberTheory.Hecke.unitaryHeckeLFunction_ne_zero_of_one_le_re_of_nontrivial_on_normOne`, `PaperLib.NumberTheory.Hecke.analyticAt_neg_logDeriv_unitaryHeckeLFunction`, `PaperLib.NumberTheory.Hecke.hasSum_idealTerm_heckeCharVonMangoldt`, and `PaperLib.NumberTheory.Hecke.LSeriesHasSum_heckeCharVonMangoldt`.
- `PaperLib.NumberTheory.Hecke.unitaryHeckeLFunction_normPow_neg_I_eq_dedekindZetaC`, `PaperLib.NumberTheory.Hecke.dedekindZetaMulSubOne_ne_zero_of_one_le_re`, `PaperLib.NumberTheory.Hecke.analyticAt_neg_logDeriv_dedekindZetaMulSubOne`, `PaperLib.NumberTheory.Hecke.neg_logDeriv_dedekindZetaC_eq_add_pole`, `PaperLib.NumberTheory.Hecke.LSeriesHasSum_vonMangoldt_eq_neg_logDeriv_dedekindZetaC`, and `PaperLib.NumberTheory.Hecke.LSeriesHasSum_heckeCharVonMangoldt_normPow_neg_I`.
- **Mertens' estimate**:
- `PaperLib.NumberTheory.Hecke.isBigO_heckeCharVonMangoldtPoly_normPow_sub_log`: `∑_{N(I) ≤ x} Λ_K(I) χ_{t₀}(I) / N(I)^(1 + i t₀) - log x = O(1)` as `x → ∞`.

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Hecke 1920](https://doi.org/10.1007/bf01202991), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Finite Conductor Ramified Places and Unramified Prime-Power Weights

`PaperLib.NumberTheory.Hecke.HeckeConductor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Hecke/HeckeConductor.lean) · 9 public theorems · 1 definitions · 196 lines

For any number field `F` (universe-polymorphic) and any continuous Hecke character `χ : HeckeCharacter F`, this module defines the finite set `ramifiedFinitePlaces χ` of finite places at which `χ` is ramified, establishes its characterizations and invariance under twists by complex powers of the idele class norm, evaluates the attached unitary ideal weight `TauCeti.LFunctions.unitaryHeckeWeight` on ramified and unramified prime-power ideals, restricts finite prime-power Euler-logarithm sums to unramified bases, and verifies unitarity, `C_F¹` triviality, and everywhere-unramified conductors for purely imaginary idele-class norm characters. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.NumberTheory.Hecke.ramifiedFinitePlaces`: the finite set `S_χ` of finite places of `F` in the support of `TauCeti.LFunctions.finiteConductorModulus χ`.

**Main results**

- `PaperLib.NumberTheory.Hecke.ramifiedFinitePlaces_def`, `PaperLib.NumberTheory.Hecke.mem_ramifiedFinitePlaces_iff`, and `PaperLib.NumberTheory.Hecke.mem_ramifiedFinitePlaces_iff_dvd`: characterizations of `v ∈ ramifiedFinitePlaces χ` via nonzero conductor exponent `χ.conductorExponent v ≠ 0` and ideal divisibility `v.asIdeal ∣ χ.finiteConductor`.
- `PaperLib.NumberTheory.Hecke.ramifiedFinitePlaces_normPow` and `PaperLib.NumberTheory.Hecke.ramifiedFinitePlaces_mul_normPow`: emptiness of `ramifiedFinitePlaces (HeckeCharacter.normPow F s)` and invariance under idele-norm twists.
- `PaperLib.NumberTheory.Hecke.unitaryHeckeWeight_primePower_eq_zero_of_mem_ramifiedFinitePlaces` and `PaperLib.NumberTheory.Hecke.unitaryHeckeWeight_primePower_eq_pow_finiteComponent`: vanishing of `unitaryHeckeWeight χ hχ` at ramified prime powers and local-uniformizer evaluation `(χ.finiteComponent v u) ^ e` at unramified prime powers.
- `PaperLib.NumberTheory.Hecke.sum_primePowersLE_filter_unramified_eq`: restriction of finite prime-power Euler-logarithm sums to unramified prime bases.
- `PaperLib.NumberTheory.Hecke.normPow_neg_I_mul_trivialOnNormOne`: unitarity, `C_F¹`-triviality, and everywhere-unramified conductor of `HeckeCharacter.normPow F (-Complex.I * t₀)` for any number field `F` and `t₀ : ℝ`.

**Sources**: [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Hecke 1920](https://doi.org/10.1007/bf01202991), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*


### Tamagawa–Satake Local Hecke Polynomials for `GLₙ`

`PaperLib.NumberTheory.Hecke.HeckePolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Hecke/HeckePolynomial.lean) · 52 public theorems · 7 definitions · 757 lines

This module develops the Shimura–Tamagawa local Hecke polynomial `H_{n, p}(X)` over the integral Hecke ring `IntegralHeckeRing n` and its `p`-local subring `pLocalSubring n p`, proves global generation of `IntegralHeckeRing n` by the prime generators `heckeGen n p k` together with the universal property of `pLocalSubring n p`, and establishes the linear factorization of `heckePolynomialLocal n p` under integral Satake characters. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.HeckeRing.GLn.heckeFundamentalElem`, `PaperLib.HeckeRing.GLn.heckeFundamentalElemLocal`: the fundamental local elements `T_{n, p}^{(j)}` in `IntegralHeckeRing n` and `pLocalSubring n p`.
- `PaperLib.HeckeRing.GLn.heckePolynomial`, `PaperLib.HeckeRing.GLn.heckePolynomialLocal`: the Shimura–Tamagawa local Hecke polynomials `H_{n, p}(X)` in `(IntegralHeckeRing n)[X]` and `H_{n, p}^{loc}(X)` in `(pLocalSubring n p)[X]`.
- `PaperLib.HeckeRing.GLn.pLocalRingHomEquiv`: the universal bijection `(pLocalSubring n p →+* A) ≃ (Fin n → A)` for prime `p` and commutative ring `A`.
- `PaperLib.HeckeRing.GLn.satakeCoeff`, `PaperLib.HeckeRing.GLn.satakeRingHom`: weighted elementary symmetric Satake coefficients `c_j(γ)` and integral Satake characters `ω_γ : pLocalSubring n p →+* A`.

**Main results**

- `PaperLib.HeckeRing.GLn.instNontrivialIntegralHeckeRing`, `PaperLib.HeckeRing.GLn.nontrivial_pLocalSubring`: nontriviality of `IntegralHeckeRing n` and `pLocalSubring n p` at every rank `n : ℕ`.
- `PaperLib.HeckeRing.GLn.degree_heckePolynomial`, `PaperLib.HeckeRing.GLn.natDegree_heckePolynomial`, `PaperLib.HeckeRing.GLn.degree_heckePolynomialLocal`, `PaperLib.HeckeRing.GLn.natDegree_heckePolynomialLocal`: exact degree `n` for `0 < p` and all `n : ℕ`.
- `PaperLib.HeckeRing.GLn.heckePolynomial_zero`, `PaperLib.HeckeRing.GLn.heckePolynomial_one`, `PaperLib.HeckeRing.GLn.heckePolynomial_two`, `PaperLib.HeckeRing.GLn.heckePolynomial_two_of_prime`: low-rank specializations at `n = 0, 1, 2`.
- `PaperLib.HeckeRing.GLn.eq_top_of_heckeGen_mem`, `PaperLib.HeckeRing.GLn.closure_heckeGen_prime_eq_top`: global generation of `IntegralHeckeRing n` as a ring by `{heckeGen n p k | p.Prime, k : Fin n}`.
- `PaperLib.HeckeRing.GLn.choose_two_le_sum_finset_nat`, `PaperLib.HeckeRing.GLn.choose_two_le_sum_fin`: the subset index-sum lower bound `S.card.choose 2 ≤ ∑ i ∈ S, (i : ℕ)`.
- `PaperLib.HeckeRing.GLn.map_satakeRingHom_heckePolynomialLocal`: linear factorization `(heckePolynomialLocal n p).map (satakeRingHom hp γ) = ∏ i : Fin n, (1 - C (p ^ i * γ i) * X)`.
- `PaperLib.HeckeRing.GLn.satakeRingHom_two_ones_eq_deg`, `PaperLib.HeckeRing.GLn.map_deg_heckePolynomial_two_factored`, `PaperLib.HeckeRing.GLn.map_deg_heckePolynomial_two`: identification of `ω_{(1, 1)}` with `deg|_{R_{2, p}}` and evaluation of `deg_*(H_{2, p}(X)) = (1 - X)(1 - p X)`.

**Sources**: [Shimura 1971](https://zbmath.org/?q=an%3A0221.10029), *Introduction to the Arithmetic Theory of Automorphic Functions*


### Level-One Hecke Operators, Period Polynomials, and Ramanujan's Tau Function

`PaperLib.NumberTheory.Hecke.LevelOnePeriodTauInterop.PeriodTauBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Hecke/LevelOnePeriodTauInterop/PeriodTauBridge.lean) · 59 public theorems · 2 definitions · 870 lines

This module bridges three arithmetic and geometric structures attached to level-one cusp forms on $\mathrm{SL}_2(\mathbb{Z})$ under standard Lean axioms:

1. **Weight-$12$ Hecke action and Ramanujan's tau function**: Using the one-dimensionality of $S_{12}(\mathrm{SL}_2(\mathbb{Z}))$, every weight-$12$ cusp form $f$ satisfies $f = a_1(f)\,\Delta$, its $n$-th Fourier coefficient satisfies $a_n(f) = a_1(f)\,\tau(n)$, and every level-one Hecke operator acts as scalar multiplication $T_n f = \tau(n)\,f$. Comparing Fourier expansions yields the full integer divisor-convolution identity $\tau(m)\tau(n) = \sum_{d \mid \gcd(m,n)} d^{11}\,\tau(mn/d^2)$ together with low-order values $\tau(4), \tau(6), \tau(9), \tau(12)$ and the weight-$12$ trace formula $\mathrm{tr}(T_n) = \tau(n)$.
2. **Canonical even/odd direct-sum splitting of period polynomials**: The parity involution $P(X, Y) \mapsto P(-X, Y)$ splits the period-polynomial space $W_w(\mathbb{C}) \simeq_{\mathbb{C}} W_w^+(\mathbb{C}) \times W_w^-(\mathbb{C})$, sending the period polynomial $r_f$ of any cusp form $f \in S_{w+2}(\mathrm{SL}_2(\mathbb{Z}))$ canonically to $(r_f^+, r_f^-)$ with unique decomposition, injectivity, and monomial-basis parity vanishing.
3. **Eichler–Shimura period relations and evaluation identities**: Explicit two-term $S$-relations $(1 + S) r_f = 0$ and three-term $U$-relations $(1 + U + U^2) r_f = 0$ (for $U = TS$) on $r_f$, $r_f^+$, and $r_f^-$, together with pointwise polynomial evaluation identities.
4. **Weight-$12$ Hecke–period compatibility and eigenform predicate**: Weight-$12$ period-space dimensions ($\dim W_{10}^- = 1$, $\dim W_{10}^+ = 2$, $\dim W_{10} = 3$), nonvanishing of $r_\Delta$, $r_\Delta^+$, and $r_\Delta^-$, Hecke equivariance of period polynomials at weight $12$, and the general predicate `IsLevelOneHeckeEigenform` with API and positive and negative witnesses.

**Main definitions**

- `PaperLib.NumberTheory.LevelOnePeriodTauInterop.periodPolynomialsSplitEquiv`: canonical even/odd direct-sum splitting of period polynomials.
- `PaperLib.NumberTheory.LevelOnePeriodTauInterop.IsLevelOneHeckeEigenform`: level-one Hecke eigenform predicate with uniqueness, $q$-expansion formula, period-polynomial scaling, and positive/negative witnesses.

**Main results**

- `PaperLib.NumberTheory.LevelOnePeriodTauInterop.cuspForm_weight12_eq_smul_discriminant`, `PaperLib.NumberTheory.LevelOnePeriodTauInterop.qExpansion_coeff_weight12_eq_mul_ramanujanTau`, `PaperLib.NumberTheory.LevelOnePeriodTauInterop.heckeTCuspLevelOne_weight12_ramanujanTau`, `PaperLib.NumberTheory.LevelOnePeriodTauInterop.heckeTCuspLevelOne_weight12_comp_comm`, `PaperLib.NumberTheory.LevelOnePeriodTauInterop.heckeTCuspLevelOne_weight12_mul_of_coprime`, `PaperLib.NumberTheory.LevelOnePeriodTauInterop.heckeTCuspLevelOne_weight12_prime_pow_recurrence`: weight-$12$ cusp-form proportionality to $\Delta$ and Hecke operator identities.
- `PaperLib.NumberTheory.LevelOnePeriodTauInterop.ramanujanTau_mul_eq_sum_divisors`, `PaperLib.NumberTheory.LevelOnePeriodTauInterop.ramanujanTau_four`, `PaperLib.NumberTheory.LevelOnePeriodTauInterop.ramanujanTau_six`, `PaperLib.NumberTheory.LevelOnePeriodTauInterop.ramanujanTau_nine`: integer divisor-convolution identity and concrete values of Ramanujan's tau function.
- `PaperLib.NumberTheory.LevelOnePeriodTauInterop.evenOddPeriodPolynomial_directSum_split`, `PaperLib.NumberTheory.LevelOnePeriodTauInterop.periodPolynomial_eichlerShimura_relations`: canonical even/odd direct-sum splitting and Eichler–Shimura $S$- and $U$-relations.

**Sources**: [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*; [Zagier 1991](https://doi.org/10.1007/bf01245085), *Periods of modular forms and Jacobi theta functions*; [Kohnen & Zagier 1985](https://openalex.org/W3153716238), *Modular forms with rational periods*; [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*


### Complements on the Mellin Transform and Left Half-Plane Hardy Spaces

`PaperLib.NumberTheory.Hecke.MellinLeftHardy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Hecke/MellinLeftHardy.lean) · 21 public theorems · 0 definitions · 437 lines

This module develops vertical `L^p(ℝ, dy)` estimates and left half-plane Hardy space `H^p(ℂ_{<b})` membership for Mellin transforms of functions on `(0, ∞)` with logarithmic-exponential decay, together with meromorphicity and rapid vertical decay for shifted and reflected Mellin products, all proved unconditionally under standard Lean axioms:

1. **Rapid vertical decay and vertical `L^p` bounds**: closed-strip `|y| ^ (-N)` decay, `L^p(ℝ, dy)` slice membership, and split `L^p` norm inequalities in both logarithmic and Haar `(0, ∞)` coordinates.
2. **Left half-plane Hardy membership**: for `φ` supported in `(1, ∞)` with `HasLogExpDecay φ`, `mellin φ` belongs to `H^p(ℂ_{<b})` for every `p ≥ 1` and `b : ℝ`.
3. **Shifted/reflected transforms and meromorphic products**: reduction of `s ↦ mellin φ (s + n)` and `s ↦ mellin φ (n - s)` to weighted/inverted Mellin transforms, entireness, strip boundedness, vertical `L^p` bounds, meromorphicity preservation, and rapid vertical decay for products `f(s) * mellin φ (s ± n)` when `f` has polynomial vertical growth.

**Main results**

- `PaperLib.MeasureTheory.HasLogExpDecay.exists_norm_mellin_le_abs_zpow_neg`: rapid vertical decay on any closed vertical strip `a ≤ Re s ≤ b`.
- `PaperLib.MeasureTheory.HasLogExpDecay.memLp_mellin_vertical`, `PaperLib.MeasureTheory.HasLogExpDecay.lpNorm_mellin_vertical_le_sharp`, `PaperLib.MeasureTheory.HasLogExpDecay.lpNorm_mellin_vertical_le_Ioi_sharp`, `PaperLib.MeasureTheory.HasLogExpDecay.lpNorm_mellin_vertical_le`: vertical `L^p(ℝ, dy)` membership and split norm inequalities (with both `max |a| |b|` and `max |a| |b| + N` weights).
- `PaperLib.MeasureTheory.HasLogExpDecay.isLeftHalfPlaneHardy_mellin`: Hardy space `H^p(ℂ_{<b})` membership for `(1, ∞)`-supported `HasLogExpDecay` functions.
- `PaperLib.MeasureTheory.mellin_add_int_eq`, `PaperLib.MeasureTheory.mellin_int_sub_eq`, `PaperLib.MeasureTheory.HasLogExpDecay.differentiable_mellin_add_int`, `PaperLib.MeasureTheory.HasLogExpDecay.differentiable_mellin_int_sub`, `PaperLib.MeasureTheory.HasLogExpDecay.lpNorm_mellin_add_int_vertical_le`, `PaperLib.MeasureTheory.HasLogExpDecay.lpNorm_mellin_int_sub_vertical_le`, `PaperLib.MeasureTheory.HasLogExpDecay.exists_bound_mellin_add_int_on_strip`, `PaperLib.MeasureTheory.HasLogExpDecay.exists_bound_mellin_int_sub_on_strip`: shift/reflection identities, entireness, vertical `L^p` estimates, and strip boundedness.
- `PaperLib.MeasureTheory.HasLogExpDecay.meromorphicOn_mul_mellin_add_int`, `PaperLib.MeasureTheory.HasLogExpDecay.meromorphicOn_mul_mellin_int_sub`, `PaperLib.MeasureTheory.HasLogExpDecay.exists_norm_mul_mellin_add_int_le`, `PaperLib.MeasureTheory.HasLogExpDecay.exists_norm_mul_mellin_int_sub_le`: meromorphicity preservation and rapid vertical decay of `f(s) * mellin φ (s + n)` and `f(s) * mellin φ (n - s)` for functions `f` with polynomial vertical growth on `a < σ < b`.
- `PaperLib.MeasureTheory.exists_mellin_isLeftHalfPlaneHardy_ne_zero`, `PaperLib.MeasureTheory.meromorphicOn_inv_mul_mellin_gaussian_log`, `PaperLib.MeasureTheory.exists_norm_inv_mul_mellin_gaussian_log_le`: concrete evaluations.

**Sources**: Rudin 1987, *Real and Complex Analysis*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Iwaniec & Kowalski 2004](https://doi.org/10.1090/coll/053), *Analytic Number Theory*


### Group Transport and Normalizer Homomorphisms for Hecke Rings

`PaperLib.NumberTheory.Hecke.Normalizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Hecke/Normalizer.lean) · 45 public theorems · 11 definitions · 910 lines

This module develops functorial transport of Hecke triples, double cosets, coset degrees, mixed-level convolution, and diagonal Hecke rings along group isomorphisms and inner conjugations, together with monoid and group homomorphisms from normalizing submonoids and normalizer quotients `K / (K ∩ H)` into `𝕋 Δ H R` and its unit group `(𝕋 Δ H R)ˣ` (recovering classical `Γ₀(N) / Γ₁(N)` diamond operators). All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.HeckeCoset.mapEquivOfEq`, `PaperLib.HeckeCoset.mapEquiv`: canonical bijections of double-coset spaces induced by group isomorphisms.
- `PaperLib.HeckeCosetModule.congrAddEquivOfEq`, `PaperLib.HeckeCosetModule.congrRingEquivOfEq`, `PaperLib.HeckeCosetModule.congrRingEquiv`, `PaperLib.HeckeCosetModule.conjRingEquiv`: additive and ring isomorphisms of Hecke coset modules and diagonal Hecke rings induced by group isomorphisms and inner conjugations.
- `PaperLib.HeckeCosetModule.normalizerMonoidHom`, `PaperLib.HeckeCosetModule.normalizerUnitsHom`, `PaperLib.HeckeCosetModule.normalizerQuotientUnitsHom`: monoid and group homomorphisms from normalizing submonoids and normalizer quotients into `𝕋 Δ H R` and `(𝕋 Δ H R)ˣ`.
- `PaperLib.HeckeRing.GL2.diamondUnitsHom`, `PaperLib.HeckeRing.GL2.diamondQuotientUnitsHom`: specialization to `Γ₀(N) / Γ₁(N)` diamond operators in `(𝕋 Δ₀(N) Γ₁(N) R)ˣ`.

**Main results**

- `PaperLib.IsHeckeTriple.map_equiv_iff`, `PaperLib.IsHeckeTriple.pointwise_smul_iff`: invariance of `IsHeckeTriple` under group isomorphisms and inner conjugations.
- `PaperLib.HeckeCoset.degree_mapEquiv`, `PaperLib.LeftCosetModule.deg_congrRingEquiv`, `PaperLib.LeftCosetModule.deg_conjRingEquiv`: invariance of coset degrees and intertwining of `LeftCosetModule.deg` under group transport and conjugation.
- `PaperLib.HeckeCoset.degree_mk_of_mem_normalizer`, `PaperLib.HeckeCoset.mk_eq_mk_iff_of_mem_normalizer`, `PaperLib.LeftCosetModule.deg_normalizerMonoidHom`, `PaperLib.HeckeCosetModule.normalizerMonoidHom_eq_iff`, `PaperLib.HeckeCosetModule.normalizerQuotientUnitsHom_injective`: degree `1`, exact equality, and injectivity criteria over nontrivial semirings.
- `PaperLib.HeckeRing.GL2.diamondQuotientUnitsHom_injective`, `PaperLib.HeckeRing.GL2.exists_diamondQuotientUnitsHom_ne_one`: injectivity of the `Γ₀(N) / Γ₁(N)` diamond homomorphism over nontrivial semirings and arithmetic witness at `N = 3`.

**Sources**: [Shimura 1971](https://zbmath.org/?q=an%3A0221.10029), *Introduction to the Arithmetic Theory of Automorphic Functions*; [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*


### Coefficient Pushforward and Base Change for Hecke Coset Modules and Hecke Rings

`PaperLib.NumberTheory.Hecke.ScalarExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Hecke/ScalarExtension.lean) · 40 public theorems · 5 definitions · 551 lines

This module develops functoriality of Hecke coset modules `HeckeCosetModule Δ H₁ H₂ R` and diagonal Hecke rings `𝕋 Δ H R` under change of coefficient rings: zero-preserving coefficient pushforward `PaperLib.HeckeCosetModule.mapRange`, support containment and preservation, additive monoid homomorphisms `PaperLib.HeckeCosetModule.mapRangeAddMonoidHom`, base change of mixed-level double-coset convolution, semiring homomorphisms `PaperLib.HeckeCosetModule.mapRangeRingHom`, ring isomorphisms `PaperLib.HeckeCosetModule.mapRangeRingEquiv`, canonical integral base change `PaperLib.HeckeCosetModule.intBaseChange`, and compatibility with `LeftCosetModule.deg`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.HeckeCosetModule.instZeroOfZero`: scoped low-priority `Zero` instance on `HeckeCosetModule Δ H₁ H₂ R` when `R` carries only `Zero`.
- `PaperLib.HeckeCosetModule.mapRange`, `PaperLib.HeckeCosetModule.mapRangeAddMonoidHom`: coefficient pushforward along zero-preserving maps and additive monoid homomorphisms.
- `PaperLib.HeckeCosetModule.mapRangeRingHom`, `PaperLib.HeckeCosetModule.mapRangeRingEquiv`, `PaperLib.HeckeCosetModule.intBaseChange`: base change of diagonal Hecke rings along semiring homomorphisms, ring isomorphisms, and `ℤ →+* R`.

**Main results**

- `PaperLib.HeckeCosetModule.mapRange_single`, `PaperLib.HeckeCosetModule.mapRange_id`, `PaperLib.HeckeCosetModule.mapRange_comp`, `PaperLib.HeckeCosetModule.support_mapRange_subset`, `PaperLib.HeckeCosetModule.support_mapRange_eq_of_map_eq_zero_imp`, `PaperLib.HeckeCosetModule.mapRange_injective`, `PaperLib.HeckeCosetModule.mapRange_surjective`: basic functoriality, support containment and preservation, and injectivity/surjectivity laws.
- `PaperLib.HeckeCosetModule.mapRange_structureConstants`, `PaperLib.HeckeCosetModule.mapRange_mul`: base change of Shimura structure constants and mixed-level convolution across composable Hecke triples.
- `PaperLib.HeckeCosetModule.intBaseChange_single`, `PaperLib.HeckeCosetModule.intBaseChange_single_one`: basis action of canonical integral base change.
- `PaperLib.LeftCosetModule.deg_mapRangeRingHom`, `PaperLib.LeftCosetModule.deg_comp_mapRangeRingHom`, `PaperLib.LeftCosetModule.deg_mapRangeRingEquiv`, `PaperLib.LeftCosetModule.deg_intBaseChange`, `PaperLib.LeftCosetModule.deg_comp_intBaseChange`: intertwining of base change with the degree homomorphism.

**Sources**: [Shimura 1971](https://zbmath.org/?q=an%3A0221.10029), *Introduction to the Arithmetic Theory of Automorphic Functions*; [Krieg 1990](https://doi.org/10.1090/memo/0435), *Hecke algebras*


### Slow Growth Near Poles: Canonical Examples and Sharpness Counterexample

`PaperLib.NumberTheory.Hecke.SlowGrowthWitness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Hecke/SlowGrowthWitness.lean) · 6 public theorems · 1 definitions · 574 lines

This module re-exports the vertical-strip polynomial growth, holomorphic uniformly Schwartz, slow-growth-near-poles, and horizontal contour vanishing theory, and establishes:

1. An explicit meromorphic example `Complex.meromorphicStripWitnessFn` (`s ↦ (exp (2 * π * (s - 1 / 2)) + 1)⁻¹`) with infinitely many poles along `Re s = 1 / 2` inside `verticalStrip (-1) 2`, satisfying `Complex.IsSlowGrowthWitness` with the odd sequence `T k = k` and the two-sided horizontal vanishing conclusion against `s ↦ exp (s ^ 2)`.
2. Sharpness of the polynomial lower bound `c * |k|^γ ≤ |T_k|` via `Complex.exists_counterexample_without_lower_bound`: omitting only the polynomial lower bound on `|T_k|` allows an entire function `f`, a sequence `T_k = (3 / π) log log (|k| + 3)`, and `Φ(s) = exp (s ^ 2)` satisfying every other clause of `IsSlowGrowthWitness` while the horizontal norm integrals diverge to `+∞`.

**Main declarations**

- `Complex.meromorphicStripWitnessFn`, `Complex.meromorphicStripWitnessFn_def`, `Complex.meromorphicOrderAt_meromorphicStripWitnessFn_neg`, `Complex.isSlowGrowthWitness_meromorphicStripWitnessFn`, `Complex.hasSlowGrowthNearPoles_meromorphicStripWitnessFn`, `Complex.tendsto_horizontalIntegral_meromorphicStripWitnessFn_exp_sq`.
- `Complex.exists_counterexample_without_lower_bound`.

**Sources**: [Whittaker & Watson 2021](https://doi.org/10.1017/9781009004091), *A course of modern analysis*; Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*; Rudin 1987, *Real and Complex Analysis*


### Split-Exponential Hardy Bounds and Smooth Regularity for Converse Mellin Inversion

`PaperLib.NumberTheory.Hecke.StripRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Hecke/StripRegularity.lean) · 15 public theorems · 0 definitions · 1,028 lines

This module develops analytic complements for vertical-strip Mellin transforms:

1. **Split-exponential Hardy bounds and exact tail constant**: bounds `mellinL1Norm ϕ σ` by the split `[0, ∞)` / `(-∞, 0]` integral `B_{a,b} = ∫_{[0,∞)} ‖ϕ(eˣ) e^{bx}‖ dx + ∫_{(-∞,0]} ‖ϕ(eˣ) e^{ax}‖ dx`, evaluates the tail integral `∫_{|y| ≥ 1/2} |y| ^ (-r) dy = 2 ^ r / (r - 1)` for `1 < r`, and proves vertical `Lᵖ` membership and norm bounds directly from real `N > 1` Euler decay or split-exponential plus tail estimates.
2. **Converse Mellin inversion, abscissa independence, logarithmic moments, and `C^{N-2}`/`C^∞` regularity**: under holomorphy on `verticalStrip a b` and closed-substrip polynomial decay `‖s‖ ^ N * ‖f s‖ ≤ C` (`N ≥ 2`), proves abscissa independence of `mellinInv c f`, uniform bounds and Mellin convergence for all logarithmic moments `(Real.log t) ^ k * mellinInv c f t`, `ContDiffOn ℝ (N - 2) (mellinInv c f) (Ioi 0)` together with `eulerHomogOp^[k] (mellinInv c f) t = mellinInv c (fun s ↦ (-s) ^ k * f s) t` for `k ≤ N - 2` (by differentiation under the integral sign), `C^∞` and `IsMellinSchwartz` membership for `t ^ σ * mellinInv c f` when rapid decay holds for all `N : ℕ`, half-plane (`b = +∞`) versions, and continuous uniqueness `EqOn ϕ (mellinInv c f) (Ioi 0)`.

**Main results**

- `PaperLib.NumberTheory.Hecke.mellinL1Norm_le_split_exp_integral`, `PaperLib.NumberTheory.Hecke.integral_inv_abs_rpow_ge_half`, `PaperLib.NumberTheory.Hecke.memLp_mellin_vertical_of_split_exp_and_tail`, `PaperLib.NumberTheory.Hecke.memLp_mellin_vertical_of_split_exp_eulerHomogOp`: split-exponential `L¹`/`Lᵖ` estimates and exact tail integral formula.
- `PaperLib.NumberTheory.Hecke.mellinInv_eq_of_poly_decay`, `PaperLib.NumberTheory.Hecke.exists_bound_log_pow_mul_rpow_mellinInv_of_poly_decay`, `PaperLib.NumberTheory.Hecke.mellinConvergent_log_pow_mul_mellinInv_of_poly_decay`, `PaperLib.NumberTheory.Hecke.hasDerivAt_mellinInv_of_poly_decay`, `PaperLib.NumberTheory.Hecke.eulerHomogOp_mellinInv_of_poly_decay`, `PaperLib.NumberTheory.Hecke.eulerHomogOp_iterate_mellinInv_of_poly_decay`, `PaperLib.NumberTheory.Hecke.contDiffOn_mellinInv_of_poly_decay`: finite-order `C^{N-2}` regularity, logarithmic moments, and Euler-operator differentiation under the integral sign.
- `PaperLib.NumberTheory.Hecke.contDiffOn_infty_mellinInv_of_rapid_decay`, `PaperLib.NumberTheory.Hecke.isMellinSchwartz_cpow_mul_mellinInv_of_rapid_decay`, `PaperLib.NumberTheory.Hecke.hasMellin_mellinInv_halfPlane_of_rapid_decay`, `PaperLib.NumberTheory.Hecke.eqOn_Ioi_of_hasMellin_poly_decay`: `C^∞` and `S(ℝ_{>0})` converse Mellin inversion on finite strips and half-planes and continuous uniqueness.

**Sources**: Rudin 1987, *Real and Complex Analysis*; Rudin 1991, *Functional Analysis*; Tenenbaum 1995, *Introduction to Analytic and Probabilistic Number Theory*; [Whittaker & Watson 2021](https://doi.org/10.1017/9781009004091), *A course of modern analysis*


