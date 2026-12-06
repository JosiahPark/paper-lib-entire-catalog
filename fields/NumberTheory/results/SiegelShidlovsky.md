# Siegel Shidlovsky

Area `PaperLib.NumberTheory.SiegelShidlovsky` of DeepMind's PaperLib: 13 modules, 203 public theorems, 22 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 39 | Admissible Siegel–Shidlovsky Solution Families and the Siegel–Shidlovsky Theorem |
| `Defs` | 29 | Siegel $E$-Functions and Unconditional Arithmetic Closure |
| `DiffChain` | 20 | Adjoint Differential Chains and Formal Laurent-Series Tools |
| `DiffEq` | 37 | Cleared Linear Differential Systems, Functional Independence, and Nonsingular Algebraic Points |
| `EFunctionFamily` | 3 | Common Number Field, Integral ODE Descent, and Monomial $E$-Function Systems |
| `ExponentialIntegral` | 35 | The Entire Exponential-Integral Series, $E$-Function Property, and Functional Independence |
| `NilssonMultiplicity` | 6 | Nilsson-Class Remainders and Differential-Galois Multiplicity Estimates |
| `PadeBounds` | 2 | House and Analytic Bounds along Adjoint Differential Chains |
| `PadeForms` | 3 | Siegel's Lemma over Rings of Integers and Padé Approximating Linear Forms |
| `SeriesBounds` | 10 | Stirling-Free Factorial Bounds and Analytic $E$-Series Calculus |
| `ShidlovskyLemma` | 3 | Shidlovsky's Lemma and Full-Rank Row Extraction |
| `ShidlovskyProof` | 1 | Proof of the Siegel–Shidlovsky Theorem |
| `Transcendence` | 15 | Transcendence and Irrationality of Exponential-Integral Values via Siegel–Shidlovsky |

### Admissible Siegel–Shidlovsky Solution Families and the Siegel–Shidlovsky Theorem

`PaperLib.NumberTheory.SiegelShidlovsky.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SiegelShidlovsky/Basic.lean) · 39 public theorems · 1 definitions · 841 lines

This module formalizes admissible Siegel–Shidlovsky solution families, establishes unconditional base cases under standard Lean axioms and hypothesis-sharpness counterexamples covering every critical hypothesis of the Siegel–Shidlovsky theorem, proves the Siegel–Shidlovsky theorem (`SiegelShidlovsky.IsSiegelShidlovskySolution.algebraicIndependent_eval`), and derives its general consequences (explicit-hypothesis form, extension of scalars to `integralClosure ℚ ℂ`, coordinate transcendence, nonvanishing, injectivity, linear independence over `ℚ` and `integralClosure ℚ ℂ`, and bounded positive-integer evaluation witnesses).

**Main declarations**

- `SiegelShidlovsky.IsSiegelShidlovskySolution`, `SiegelShidlovsky.isSiegelShidlovskySolution_iff`, `SiegelShidlovsky.isSiegelShidlovskySolution_reindex`: admissible Siegel–Shidlovsky solution families and reindexing invariance across finite index equivalences.
- `SiegelShidlovsky.isSiegelShidlovskySolution_exp_ofReal_mul`, `SiegelShidlovsky.isSiegelShidlovskySolution_singleton_exp`, `SiegelShidlovsky.isSiegelShidlovskySolution_exp_pair_sqrt_two`, `SiegelShidlovsky.exists_isSiegelShidlovskySolution`, `SiegelShidlovsky.not_isSiegelShidlovskySolution_zero`, `SiegelShidlovsky.exists_not_isSiegelShidlovskySolution`: exponential admissible solution families and non-vacuity / non-tautology witnesses.
- `SiegelShidlovsky.algebraicIndependent_eval_of_isEmpty`, `SiegelShidlovsky.algebraicIndependent_exp_mul_of_linearIndependent`, `SiegelShidlovsky.algebraicIndependent_exp_ofReal_mul_of_isNonsingularAlgebraicPoint`, `SiegelShidlovsky.algebraicIndependent_singleton_exp_of_isNonsingularAlgebraicPoint`, `SiegelShidlovsky.algebraicIndependent_exp_pair_sqrt_two_of_isNonsingularAlgebraicPoint`, `SiegelShidlovsky.algebraicIndependent_exp_one_sqrt_two`: proved under standard Lean axioms, empty-index and exponential base cases proved unconditionally from `TauCeti.algebraicIndependent_exp`.
- `SiegelShidlovsky.isSiegelEFunction_sub_one_mul_exp`, `SiegelShidlovsky.satisfiesClearedLinearDiffEq_sub_one_mul_exp`, `SiegelShidlovsky.isAlgIndepOverRatFunc_sub_one_mul_exp`, `SiegelShidlovsky.isSiegelShidlovskySolution_sub_one_mul_exp`, `SiegelShidlovsky.algebraicIndependent_sub_one_mul_exp_of_isNonsingularAlgebraicPoint`: proved in standard Lean axioms, non-constant clearing-polynomial base case $T(z) = z - 1$ for $f_0(z) = (z - 1) \exp(z)$.
- `SiegelShidlovsky.exists_not_algebraicIndependent_at_zero`, `SiegelShidlovsky.exists_not_algebraicIndependent_at_singular_point`, `SiegelShidlovsky.exists_not_algebraicIndependent_of_algDep`, `SiegelShidlovsky.exists_not_algebraicIndependent_at_transcendental_point`, `SiegelShidlovsky.exists_not_algebraicIndependent_of_not_isSiegelEFunction`: proved in Lean with standard axioms, hypothesis-sharpness counterexamples refuting algebraic independence when each critical hypothesis is dropped ($\alpha \neq 0$, $T(\alpha) \neq 0$, functional algebraic independence over $\mathbb{C}(z)$, algebraicity of $\alpha$, and the Siegel $E$-function condition).
- `SiegelShidlovsky.IsSiegelShidlovskySolution.algebraicIndependent_eval`: the Siegel–Shidlovsky theorem asserting algebraic independence over $\mathbb{Q}$ of $(f_i(\alpha))_{i \in \iota}$ at every nonsingular nonzero algebraic point $\alpha$ for $T$.
- `SiegelShidlovsky.algebraicIndependent_eval`, `SiegelShidlovsky.IsSiegelShidlovskySolution.algebraicIndependent_eval_integralClosure`, `SiegelShidlovsky.IsSiegelShidlovskySolution.transcendental_eval`, `SiegelShidlovsky.transcendental_eval`, `SiegelShidlovsky.IsSiegelShidlovskySolution.eval_ne_zero`, `SiegelShidlovsky.IsSiegelShidlovskySolution.injective_eval`, `SiegelShidlovsky.IsSiegelShidlovskySolution.linearIndependent_eval`, `SiegelShidlovsky.IsSiegelShidlovskySolution.linearIndependent_eval_integralClosure`, `SiegelShidlovsky.IsSiegelShidlovskySolution.exists_nat_algebraicIndependent_eval`: general consequences of the Siegel–Shidlovsky theorem.

**Sources**: [Shidlovskii 1989](https://doi.org/10.1515/9783110889055), *Transcendental Numbers*; [Baker 1975](https://doi.org/10.1017/cbo9780511565977), *Transcendental Number Theory*; [Beukers 2006](https://doi.org/10.4007/annals.2006.163.369), *A refined version of the Siegel-Shidlovskii theorem*; [Siegel 1966](https://doi.org/10.1007/978-3-662-28697-5_16), *Über einige Anwendungen diophantischer Approximationen*


### Siegel $E$-Functions and Unconditional Arithmetic Closure

`PaperLib.NumberTheory.SiegelShidlovsky.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SiegelShidlovsky/Defs.lean) · 29 public theorems · 1 definitions · 663 lines

This module formalizes Siegel's classical definition of an $E$-function over a finite-degree complex number field (`SiegelShidlovsky.IsSiegelEFunction`), establishes unconditional transcendence bridges from `TauCeti.linearIndependent_exp` (Hermite–Lindemann transcendence of $\exp(\alpha)$ at nonzero algebraic points and transcendence of $\pi$), and develops the algebraic closure calculus of Siegel $E$-functions on `ℂ → ℂ`.

**Main declarations**

- `Complex.transcendental_rat_exp_of_isAlgebraic`, `Complex.transcendental_rat_exp_one`, `Real.transcendental_rat_exp_of_isAlgebraic`, `Real.transcendental_rat_exp_one`, `Complex.transcendental_rat_pi`, `Real.transcendental_rat_pi`: Hermite–Lindemann transcendence of $\exp(\alpha)$ and $\exp(x)$ at nonzero algebraic points, transcendence of $e$, and transcendence of $\pi$ over $\mathbb{Q}$.
- `SiegelShidlovsky.IsSiegelEFunction`, `SiegelShidlovsky.isSiegelEFunction_def`, `SiegelShidlovsky.isSiegelEFunction_iff`: Siegel's classical $E$-function predicate on entire functions $f : \mathbb{C} \to \mathbb{C}$.
- `SiegelShidlovsky.isSiegelEFunction_of_ratSeq`, `SiegelShidlovsky.isSiegelEFunction_ratCast`, `SiegelShidlovsky.isSiegelEFunction_zero`, `SiegelShidlovsky.isSiegelEFunction_one`: rational Taylor sequence criterion and rational constant $E$-functions.
- `SiegelShidlovsky.IsSiegelEFunction.neg`, `SiegelShidlovsky.IsSiegelEFunction.add`, `SiegelShidlovsky.IsSiegelEFunction.sub`, `SiegelShidlovsky.IsSiegelEFunction.finset_sum`, `SiegelShidlovsky.IsSiegelEFunction.const_mul`, `SiegelShidlovsky.IsSiegelEFunction.comp_mul_left`: ring-theoretic and algebraic-scaling closure of Siegel $E$-functions.
- `SiegelShidlovsky.isSiegelEFunction_const_of_isAlgebraic`, `SiegelShidlovsky.isSiegelEFunction_pow`, `SiegelShidlovsky.isSiegelEFunction_eval_polynomial`, `SiegelShidlovsky.isSiegelEFunction_aeval_polynomial`, `SiegelShidlovsky.isSiegelEFunction_exp`, `SiegelShidlovsky.isSiegelEFunction_exp_const_mul`: algebraic constants, polynomials with algebraic or rational coefficients, and scaled exponentials $z \mapsto \exp(\alpha z)$.
- `SiegelShidlovsky.IsSiegelEFunction.isAlgebraic_apply_zero`, `SiegelShidlovsky.not_isSiegelEFunction_const_of_transcendental`, `SiegelShidlovsky.not_isSiegelEFunction_const_pi`, `SiegelShidlovsky.exists_isSiegelEFunction`, `SiegelShidlovsky.exists_not_isSiegelEFunction`: algebraicity of $f(0)$, transcendental constant obstructions, and non-vacuity / non-tautology witnesses.

**Sources**: [Shidlovskii 1989](https://doi.org/10.1515/9783110889055), *Transcendental Numbers*; [Baker 1975](https://doi.org/10.1017/cbo9780511565977), *Transcendental Number Theory*; [Siegel 1966](https://doi.org/10.1007/978-3-662-28697-5_16), *Über einige Anwendungen diophantischer Approximationen*; [Beukers 2006](https://doi.org/10.4007/annals.2006.163.369), *A refined version of the Siegel-Shidlovskii theorem*


### Adjoint Differential Chains and Formal Laurent-Series Tools

`PaperLib.NumberTheory.SiegelShidlovsky.DiffChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SiegelShidlovsky/DiffChain.lean) · 20 public theorems · 4 definitions · 1,174 lines

This module develops the algebraic infrastructure supporting Shidlovsky's lemma: the adjoint differential chain `diffChain`, linear-algebraic pivot-column and permutation extraction over fields, formal Laurent-series derivation calculus with the constant-basis lemma for derivation-closed kernels, formal fundamental solution matrices at nonsingular points, uniform rational-ratio degree and power-series order bounds on finite-dimensional subspaces, and shift equivalences on `Polynomial ℂ` and `RatFunc ℂ`.

**Main declarations**

- `SiegelShidlovsky.diffChain`: adjoint differential chain $P_{k+1,j} = T P_{k,j}' + \sum_i P_{k,i} B_{i,j}$ over any commutative ring.
- `SiegelShidlovsky.diffChain_map`, `SiegelShidlovsky.diffChain_natDegree_le`: ring-homomorphism naturality and degree bounds along `diffChain`.
- `SiegelShidlovsky.exists_const_basis_of_deriv_closed`: constant-basis theorem for derivation-closed kernels of formal Laurent-series matrices.
- `SiegelShidlovsky.exists_formal_fundSolMatrix`: existence of a formal fundamental solution matrix at any nonsingular point $T(\alpha) \neq 0$.
- `SiegelShidlovsky.exists_ratio_degree_bound`, `SiegelShidlovsky.exists_order_lt_of_finiteDimensional`: uniform rational degree and vanishing order bounds on finite-dimensional $\mathbb{C}$-subspaces.
- `SiegelShidlovsky.diffChain_first_rank_basis`: first-`ρ` basis theorem for the differential chain.

**Sources**: [Shidlovskii 1989](https://doi.org/10.1515/9783110889055), *Transcendental Numbers*; [Baker 1975](https://doi.org/10.1017/cbo9780511565977), *Transcendental Number Theory*; [Beukers 2006](https://doi.org/10.4007/annals.2006.163.369), *A refined version of the Siegel-Shidlovskii theorem*; [Bertrand & Beukers 1985](https://doi.org/10.24033/asens.1488), *Équations différentielles linéaires et majorations de multiplicités*


### Cleared Linear Differential Systems, Functional Independence, and Nonsingular Algebraic Points

`PaperLib.NumberTheory.SiegelShidlovsky.DiffEq` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SiegelShidlovsky/DiffEq.lean) · 37 public theorems · 3 definitions · 727 lines

This module formalizes polynomial-cleared first-order inhomogeneous linear differential systems over $\mathbb{C}[z]$, functional algebraic independence over $\mathbb{C}(z)$ (represented via cleared coefficients in $\mathbb{C}[z]$), and nonsingular nonzero algebraic evaluation points in $\overline{\mathbb{Q}}^\times$ outside the roots of the clearing polynomial. All definitions and theorems operate directly on canonical Mathlib carriers (`ℂ → ℂ`, `Polynomial ℂ`, `Matrix ι ι (Polynomial ℂ)`, and `MvPolynomial ι (Polynomial ℂ)`).

**Main declarations**

- `SiegelShidlovsky.SatisfiesClearedLinearDiffEq`, `SiegelShidlovsky.satisfiesClearedLinearDiffEq_iff`: solution predicate for polynomial-cleared first-order inhomogeneous linear differential systems over $\mathbb{C}[z]$.
- `SiegelShidlovsky.satisfiesClearedLinearDiffEq_reindex`, `SiegelShidlovsky.SatisfiesClearedLinearDiffEq.mul_poly`, `SiegelShidlovsky.satisfiesClearedLinearDiffEq_exp_const_mul`, `SiegelShidlovsky.not_satisfiesClearedLinearDiffEq_const_one`: reindexing invariance, left polynomial scaling, diagonal exponential solutions, and constant-family non-solution.
- `SiegelShidlovsky.IsAlgIndepOverRatFunc`, `SiegelShidlovsky.isAlgIndepOverRatFunc_iff`, `SiegelShidlovsky.IsAlgIndepOverRatFunc.comp_injective`, `SiegelShidlovsky.isAlgIndepOverRatFunc_iff_injective_eval₂Hom`: functional algebraic independence over $\mathbb{C}(z)$, injective pullback, and evaluation ring-homomorphism injectivity.
- `SiegelShidlovsky.isAlgIndepOverRatFunc_exp_ofReal_mul`, `SiegelShidlovsky.isAlgIndepOverRatFunc_singleton_exp`, `SiegelShidlovsky.eval_poly_exp_eq_zero`, `SiegelShidlovsky.linearIndependent_one_sqrt_two`, `SiegelShidlovsky.isAlgIndepOverRatFunc_exp_pair_sqrt_two`: unconditional functional algebraic independence of exponential families with $\mathbb{Z}$-linearly independent real exponents.
- `SiegelShidlovsky.IsNonsingularAlgebraicPoint`, `SiegelShidlovsky.isNonsingularAlgebraicPoint_iff`, `SiegelShidlovsky.exists_nat_isNonsingularAlgebraicPoint_of_ne_zero`, `SiegelShidlovsky.exists_isNonsingularAlgebraicPoint_iff`: nonsingular nonzero algebraic evaluation points, bounded integer witnesses in $\{1, \dots, \deg T + 1\}$, and equivalence of existence with $T \neq 0$.

**Sources**: [Shidlovskii 1989](https://doi.org/10.1515/9783110889055), *Transcendental Numbers*; [Baker 1975](https://doi.org/10.1017/cbo9780511565977), *Transcendental Number Theory*; [Beukers 2006](https://doi.org/10.4007/annals.2006.163.369), *A refined version of the Siegel-Shidlovskii theorem*; [Siegel 1966](https://doi.org/10.1007/978-3-662-28697-5_16), *Über einige Anwendungen diophantischer Approximationen*


### Common Number Field, Integral ODE Descent, and Monomial $E$-Function Systems

`PaperLib.NumberTheory.SiegelShidlovsky.EFunctionFamily` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SiegelShidlovsky/EFunctionFamily.lean) · 3 public theorems · 2 definitions · 1,126 lines

This module prepares an admissible Siegel–Shidlovsky family $f : \mathrm{Fin}\, r \to \mathbb{C} \to \mathbb{C}$ for Padé approximation and Shidlovsky's lemma:

1. **Common number field and integral ODE descent** (`SiegelShidlovsky.exists_common_numberField_and_integral_ode`): merges the coefficient fields $K_i$ and $\mathbb{Q}(\alpha)$ into a single number field $K \subset \mathbb{C}$ with a common denominator sequence $q(n) = \prod_i q_i(n)$, descends the inhomogeneous ODE $(T, A, b)$ from $\mathbb{C}[z]$ to $K[z]$ via a $K$-linear functional $\varphi : \mathbb{C} \to_K K$ with $\varphi(T(\alpha)) = 1$, and clears denominators to $\mathcal{O}_K[z]$.
2. **Homogeneous monomial $E$-function systems** (`SiegelShidlovsky.exists_monomial_homogeneous_system`): constructs the $m = \binom{N + r}{r}$ monomials $M_j(z) = \prod_i f_i(z)^{e_{j,i}}$ of degree $\le N$ (with $M_0 \equiv 1$), establishes closed binomial-convolution Taylor coefficients over $K$ with denominator $q(n)^N$, builds the homogeneous integral matrix $B_{\mathcal{O}} \in M_m(\mathcal{O}_K[z])$ satisfied both pointwise and in $\mathbb{C}\llbracket X \rrbracket$, and proves $\mathbb{C}[X]$-linear independence of the monomial power series from `IsAlgIndepOverRatFunc f`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_common_numberField_and_integral_ode`, `card_monomialExponents`, `exists_monomial_homogeneous_system`

**Sources**: [Shidlovskii 1989](https://doi.org/10.1515/9783110889055), *Transcendental Numbers*; [Baker 1975](https://doi.org/10.1017/cbo9780511565977), *Transcendental Number Theory*; [Beukers 2006](https://doi.org/10.4007/annals.2006.163.369), *A refined version of the Siegel-Shidlovskii theorem*; [Siegel 1966](https://doi.org/10.1007/978-3-662-28697-5_16), *Über einige Anwendungen diophantischer Approximationen*


### The Entire Exponential-Integral Series, $E$-Function Property, and Functional Independence

`PaperLib.NumberTheory.SiegelShidlovsky.ExponentialIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SiegelShidlovsky/ExponentialIntegral.lean) · 35 public theorems · 8 definitions · 900 lines

This module formalizes the real and complex entire exponential-integral power series $S(x) = \sum_{n=0}^{\infty} \frac{x^{n+1}}{(n + 1)(n + 1)!}$ and $E(z) = \sum_{n=0}^{\infty} \frac{z^{n+1}}{(n + 1)(n + 1)!}$, establishes their absolute convergence, positivity on $(0, \infty)$, real-complex compatibility, entire differentiability, and cleared differential equations $x S'(x) = \exp(x) - 1$ and $z E'(z) = \exp(z) - 1$, proves subfactorial growth of `Nat.lcmUpto` via Chebyshev's bound $\psi(n) = \log \mathrm{lcm}(1, \dots, n) \le (\log 4 + 4) n \le 6 n$ to show that $E(z)$ is a Siegel $E$-function over $\mathbb{Q}$, and proves unconditionally via prolonged differential elimination and Wronskian root-multiplicity analysis (Fel'dman–Shidlovskii 1967, §5) that $(\exp(z), E(z))$ satisfies a canonical rank-$2$ cleared inhomogeneous linear differential system over $\mathbb{C}[z]$ and is functionally algebraically independent over $\mathbb{C}(z)$.

**Main declarations**

- `Real.expIntegralSeries`, `Real.le_expIntegralSeries`, `Real.expIntegralSeries_pos`, `Real.hasDerivAt_expIntegralSeries_tsum`, `Real.differentiable_expIntegralSeries`, `Real.mul_deriv_expIntegralSeries`: real entire exponential-integral series $S(x)$, lower bound $S(x) \ge x$ on $[0, \infty)$, positivity, derivative, and $x S'(x) = \exp(x) - 1$.
- `Nat.log_lcmUpto_le`, `Nat.lcmUpto_le_exp_six_mul`, `Nat.exists_lcmUpto_subfactorial_growth`: Chebyshev bound on $\log \mathrm{lcm}(1, \dots, n)$, $\mathrm{lcm}(1, \dots, n) \le e^{6 n}$, and subfactorial growth $\mathrm{lcm}(1, \dots, n) \le C (n + 1)^{\varepsilon n}$.
- `SiegelShidlovsky.complexExpIntegralSeries`, `SiegelShidlovsky.complexExpIntegralSeries_ofReal`, `SiegelShidlovsky.differentiable_complexExpIntegralSeries`, `SiegelShidlovsky.mul_deriv_complexExpIntegralSeries`, `SiegelShidlovsky.isSiegelEFunction_complexExpIntegralSeries`: complex entire exponential-integral series $E(z)$, real bridge, entire differentiability, $z E'(z) = \exp(z) - 1$, and Siegel $E$-function property.
- `SiegelShidlovsky.expIntegralSystemMatrix`, `SiegelShidlovsky.expIntegralSystemInhom`, `SiegelShidlovsky.isSiegelEFunction_exp_and_complexExpIntegralSeries`, `SiegelShidlovsky.satisfiesClearedLinearDiffEq_exp_and_complexExpIntegralSeries`, `SiegelShidlovsky.isAlgIndepOverRatFunc_exp_and_complexExpIntegralSeries`: rank-$2$ cleared inhomogeneous differential system and functional algebraic independence over $\mathbb{C}(z)$.

**Sources**: [Shidlovskii 1989](https://doi.org/10.1515/9783110889055), *Transcendental Numbers*; [Baker 1975](https://doi.org/10.1017/cbo9780511565977), *Transcendental Number Theory*; [Siegel 1966](https://doi.org/10.1007/978-3-662-28697-5_16), *Über einige Anwendungen diophantischer Approximationen*; [Beukers 2006](https://doi.org/10.4007/annals.2006.163.369), *A refined version of the Siegel-Shidlovskii theorem*


### Nilsson-Class Remainders and Differential-Galois Multiplicity Estimates

`PaperLib.NumberTheory.SiegelShidlovsky.NilssonMultiplicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SiegelShidlovsky/NilssonMultiplicity.lean) · 6 public theorems · 0 definitions · 546 lines

This module re-exports the complex-analytic sectorial Nilsson-class infrastructure on the Riemann sphere `OnePoint ℂ` from `PaperLib.NumberTheory.Transcendental.NilssonSector` and establishes, unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), the multi-point Shidlovsky--Bertrand--Beukers--Fischler multiplicity estimate (`SiegelShidlovsky.bertrand_beukers_fischler_multiplicity`), its universe-polymorphic finite-index corollary, and polynomial base-case and hypothesis-sharpness theorems.

**Main declarations**

- **Multi-point multiplicity estimate & finite-index corollary**: `SiegelShidlovsky.bertrand_beukers_fischler_multiplicity`, `SiegelShidlovsky.bertrand_beukers_fischler_multiplicity_fintype`.
- **Base case & sharpness theorems**: `SiegelShidlovsky.sum_rootMultiplicity_le_natDegree`, `SiegelShidlovsky.trivial_system_polynomial_multiplicity`, `SiegelShidlovsky.sharpness_constant_depends_on_system`, `SiegelShidlovsky.sharpness_linearIndependent_required`.

**Sources**: [Shidlovskii 1989](https://doi.org/10.1515/9783110889055), *Transcendental Numbers*; [Baker 1975](https://doi.org/10.1017/cbo9780511565977), *Transcendental Number Theory*; [Bertrand & Beukers 1985](https://doi.org/10.24033/asens.1488), *Équations différentielles linéaires et majorations de multiplicités*; [Beukers 2006](https://doi.org/10.4007/annals.2006.163.369), *A refined version of the Siegel-Shidlovskii theorem*


### House and Analytic Bounds along Adjoint Differential Chains

`PaperLib.NumberTheory.SiegelShidlovsky.PadeBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SiegelShidlovsky/PadeBounds.lean) · 2 public theorems · 3 definitions · 1,332 lines

This module provides the second half of the Diophantine approximation layer in Shidlovsky's proof of the Siegel–Shidlovsky theorem:

1. `house_diffChain_eval_le`: integrality and house growth bounds for cleared evaluations $d_\alpha^{D_n} P_{k,j}(\alpha)$ along `diffChain`.
2. `norm_diffChain_eval_le`: analytic upper bounds for the iterated linear forms $R_k(\alpha) = \sum_j P_{k,j}(\alpha) M_j(\alpha)$ along `diffChain`.

**Public declarations** (extracted from source; the module docstring lists none)

`house_diffChain_eval_le`, `norm_diffChain_eval_le`

**Sources**: [Shidlovskii 1989](https://doi.org/10.1515/9783110889055), *Transcendental Numbers*; [Baker 1975](https://doi.org/10.1017/cbo9780511565977), *Transcendental Number Theory*; [Beukers 2006](https://doi.org/10.4007/annals.2006.163.369), *A refined version of the Siegel-Shidlovskii theorem*; [Siegel 1966](https://doi.org/10.1007/978-3-662-28697-5_16), *Über einige Anwendungen diophantischer Approximationen*


### Siegel's Lemma over Rings of Integers and Padé Approximating Linear Forms

`PaperLib.NumberTheory.SiegelShidlovsky.PadeForms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SiegelShidlovsky/PadeForms.lean) · 3 public theorems · 0 definitions · 721 lines

This module provides the first half of the Diophantine approximation layer in Shidlovsky's proof of the Siegel–Shidlovsky theorem:

1. `exists_siegel_ringOfIntegers_const`: a uniform Siegel's lemma over the ring of integers `𝓞 K` of a number field `K` (including the degenerate zero-matrix case).
2. `nat_factorial_div_mul_inv_eq`: the exact factorial-binomial ratio identity $(n!/l!) / (\mu - l)! = (n!/\mu!) \binom{\mu}{l}$.
3. `exists_pade_linear_form`: construction of nonzero polynomial row vectors $P_0 \in (\mathcal{O}_K[z])^m$ of degree at most $n$ whose linear form $\sum_j P_{0,j} M_j$ vanishes at $0$ to order at least $L = m(n+1) - \lfloor n/2 \rfloor$, with controlled houses.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_siegel_ringOfIntegers_const`, `exists_pade_linear_form`

**Sources**: [Shidlovskii 1989](https://doi.org/10.1515/9783110889055), *Transcendental Numbers*; [Baker 1975](https://doi.org/10.1017/cbo9780511565977), *Transcendental Number Theory*; [Siegel 1966](https://doi.org/10.1007/978-3-662-28697-5_16), *Über einige Anwendungen diophantischer Approximationen*; [Beukers 2006](https://doi.org/10.4007/annals.2006.163.369), *A refined version of the Siegel-Shidlovskii theorem*


### Stirling-Free Factorial Bounds and Analytic $E$-Series Calculus

`PaperLib.NumberTheory.SiegelShidlovsky.SeriesBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SiegelShidlovsky/SeriesBounds.lean) · 10 public theorems · 0 definitions · 709 lines

This module collects elementary factorial estimates, super-exponential summability criteria, termwise complex differentiation of $E$-series via `hasDerivAt_tsum_of_isPreconnected`, polynomial-power-series multiplication, an identity theorem for $E$-series, and the passage from pointwise cleared linear ODEs to formal power-series identities in `PowerSeries ℂ`.

**Public declarations** (extracted from source; the module docstring lists none)

`pow_succ_le_exp_mul_factorial`, `factorial_le_succ_pow`, `exists_const_pow_le_succ_rpow_mul`, `summable_pow_div_succ_rpow`, `summable_eSeries_norm`, `hasDerivAt_eSeries`, `hasSum_eSeries_deriv`, `hasSum_poly_mul_powerSeries`, `eSeries_eq_zero_of_hasSum_zero`, `eSeries_ode_to_powerSeries`

**Sources**: [Shidlovskii 1989](https://doi.org/10.1515/9783110889055), *Transcendental Numbers*; [Baker 1975](https://doi.org/10.1017/cbo9780511565977), *Transcendental Number Theory*; [Siegel 1966](https://doi.org/10.1007/978-3-662-28697-5_16), *Über einige Anwendungen diophantischer Approximationen*; [Beukers 2006](https://doi.org/10.4007/annals.2006.163.369), *A refined version of the Siegel-Shidlovskii theorem*


### Shidlovsky's Lemma and Full-Rank Row Extraction

`PaperLib.NumberTheory.SiegelShidlovsky.ShidlovskyLemma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SiegelShidlovsky/ShidlovskyLemma.lean) · 3 public theorems · 0 definitions · 1,168 lines

This module proves Shidlovsky's algebraic multiplicity lemma (Shidlovsky 1959, 1962) and the associated numerical rank-extraction theorem at any nonsingular point $\alpha \in \mathbb{C}$ with $T(\alpha) \neq 0$, using the formal power-series and Laurent-series infrastructure from `PaperLib.NumberTheory.SiegelShidlovsky.DiffChain`.

**Main declarations**

- `SiegelShidlovsky.shidlovsky_lemma`: Shidlovsky's nonvanishing, degree, and origin-order bounds for $\Delta(z) = \det(P_{k,j}(z))_{0 \le k, j < m}$.
- `SiegelShidlovsky.rootMultiplicity_le_of_le_order`: upper bound on $\mathrm{ord}_{z=\alpha}(\Delta)$ from degree and origin-order bounds when $\alpha \neq 0$.
- `SiegelShidlovsky.exists_eval_det_ne_zero_of_rootMultiplicity_le`: extraction of $m$ row indices below $m + t$ with nonzero numerical determinant at any nonsingular point $\alpha$.

**Sources**: [Shidlovskii 1989](https://doi.org/10.1515/9783110889055), *Transcendental Numbers*; [Baker 1975](https://doi.org/10.1017/cbo9780511565977), *Transcendental Number Theory*; [Beukers 2006](https://doi.org/10.4007/annals.2006.163.369), *A refined version of the Siegel-Shidlovskii theorem*; [Bertrand & Beukers 1985](https://doi.org/10.24033/asens.1488), *Équations différentielles linéaires et majorations de multiplicités*


### Proof of the Siegel–Shidlovsky Theorem

`PaperLib.NumberTheory.SiegelShidlovsky.ShidlovskyProof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SiegelShidlovsky/ShidlovskyProof.lean) · 1 public theorems · 0 definitions · 1,216 lines

This module completes the proof of the Siegel–Shidlovsky theorem (`SiegelShidlovsky.algebraicIndependent_eval_main`), combining:

1. Common number field descent and monomial prolongation to a homogeneous degree-$\le N$ $E$-function system (`PaperLib.NumberTheory.SiegelShidlovsky.EFunctionFamily`),
2. Padé approximating linear forms via Siegel's lemma (`PaperLib.NumberTheory.SiegelShidlovsky.PadeForms`),
3. Shidlovsky's multiplicity lemma and full-rank numerical row extraction at $\alpha$ (`PaperLib.NumberTheory.SiegelShidlovsky.ShidlovskyLemma`),
4. Integrality, house, and analytic smallness bounds along `diffChain` (`PaperLib.NumberTheory.SiegelShidlovsky.PadeBounds`), and
5. Liouville's inequality (`NumberField.one_le_norm_mul_house_pow`) applied to the nonzero algebraic integer determinant $\det W$ obtained by extending the polynomial-relation rows with full-rank Padé evaluation rows.

**Main declaration**

- `SiegelShidlovsky.algebraicIndependent_eval_main`: core proof of algebraic independence of $(f_i(\alpha))_{i \in \iota}$ over $\mathbb{Q}$ for any finite family of functionally algebraically independent Siegel $E$-functions solving a cleared linear differential system $(T, A, b)$ at a nonsingular nonzero algebraic point $\alpha$.

**Sources**: [Shidlovskii 1989](https://doi.org/10.1515/9783110889055), *Transcendental Numbers*; [Baker 1975](https://doi.org/10.1017/cbo9780511565977), *Transcendental Number Theory*; [Beukers 2006](https://doi.org/10.4007/annals.2006.163.369), *A refined version of the Siegel-Shidlovskii theorem*; [Siegel 1966](https://doi.org/10.1007/978-3-662-28697-5_16), *Über einige Anwendungen diophantischer Approximationen*


### Transcendence and Irrationality of Exponential-Integral Values via Siegel–Shidlovsky

`PaperLib.NumberTheory.SiegelShidlovsky.Transcendence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SiegelShidlovsky/Transcendence.lean) · 15 public theorems · 0 definitions · 222 lines

This module combines the Siegel–Shidlovsky theorem (`SiegelShidlovsky.IsSiegelShidlovskySolution.algebraicIndependent_eval`) with the unconditional $E$-function, inhomogeneous differential-system, and functional algebraic independence theorems for `![Complex.exp, complexExpIntegralSeries]` from `PaperLib.NumberTheory.SiegelShidlovsky.ExponentialIntegral`.

**Main declarations**

- `SiegelShidlovsky.isSiegelShidlovskySolution_exp_and_complexExpIntegralSeries`, `SiegelShidlovsky.not_algebraicIndependent_exp_complexExpIntegral_zero`: proved in Lean with standard axioms, admissibility of `![Complex.exp, complexExpIntegralSeries]` for $T(z) = z$ and sharpness witness at the singular origin $\alpha = 0$.
- `SiegelShidlovsky.algebraicIndependent_exp_complexExpIntegral`, `SiegelShidlovsky.algebraicIndependent_exp_complexExpIntegral_integralClosure`, `SiegelShidlovsky.transcendental_complexExpIntegralSeries`: algebraic independence of $(\exp(\alpha), E(\alpha))$ over $\mathbb{Q}$ and `integralClosure ℚ ℂ`, and transcendence of $E(\alpha)$ at nonzero complex algebraic points $\alpha \in \overline{\mathbb{Q}}^\times$.
- `SiegelShidlovsky.algebraicIndependent_real_exp_expIntegral`, `SiegelShidlovsky.transcendental_expIntegralSeries`, `SiegelShidlovsky.irrational_expIntegralSeries`, `SiegelShidlovsky.transcendental_mul_exp_add_mul_expIntegral`, `SiegelShidlovsky.transcendental_expIntegralSeries_div_exp`: real algebraic independence of $(\exp(x), S(x))$, transcendence and irrationality of `Real.expIntegralSeries x`, and transcendence of nontrivial algebraic linear combinations $a \exp(x) + b S(x)$ and ratios $S(x) / \exp(x)$ at nonzero real algebraic points $x \neq 0$.
- `SiegelShidlovsky.algebraicIndependent_real_exp_expIntegral_one`, `SiegelShidlovsky.transcendental_expIntegralSeries_one`, `SiegelShidlovsky.irrational_expIntegralSeries_one`, `SiegelShidlovsky.transcendental_exp_one_add_expIntegralSeries_one`, `SiegelShidlovsky.transcendental_expIntegralSeries_one_div_exp_one`: algebraic independence of $(e, S(1))$, transcendence and irrationality of $\beta = S(1) = \sum_{n=1}^{\infty} \frac{1}{n \cdot n!}$, and transcendence of $e + S(1)$ and $S(1) / e$.

**Sources**: [Shidlovskii 1989](https://doi.org/10.1515/9783110889055), *Transcendental Numbers*; [Baker 1975](https://doi.org/10.1017/cbo9780511565977), *Transcendental Number Theory*; [Beukers 2006](https://doi.org/10.4007/annals.2006.163.369), *A refined version of the Siegel-Shidlovskii theorem*; [Siegel 1966](https://doi.org/10.1007/978-3-662-28697-5_16), *Über einige Anwendungen diophantischer Approximationen*


