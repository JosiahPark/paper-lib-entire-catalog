# Pell

Area `PaperLib.NumberTheory.Pell` of DeepMind's PaperLib: 12 modules, 462 public theorems, 82 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChakravalaNegativePell/ChakravalaPeriodParity` | 23 | Negative Pell Solvability, Legendre–Dirichlet, and Generalized Pell Orbit Finiteness |
| `ChakravalaNegativePell/ChakravalaTermination` | 32 | Brahmagupta–Bhāskara Composition, Bhāskara's Lemma, and Chakravala Termination |
| `FundamentalSolution/LagrangePellSolverComposition` | 56 | Lagrange's Pell Solver, Brahmagupta Composition, and the Odd-Period Criterion |
| `GaussReducedCycleInfrast/GaloisCyclePeriods` | 31 | Galois Cycle Reversal, Pell-Cycle Composition, and Shanks Infrastructure |
| `GaussReducedCycleInfrast/ReducedCycleRegulator` | 5 | Reduced Quadratic Irrational Cycles, Negative Pell Criterion, and Schur's Period Bound |
| `GeneralizedPell/Basic` | 69 | Generalized Pell Equations, Square-Divisor Reduction, and Parity Theory |
| `GeneralizedPell/Chebyshev` | 19 | Chebyshev Polynomial Representation and Minimality Criteria for Pell Equations |
| `GeneralizedPell/ContinuedFraction` | 65 | Continued Fractions and Lagrange's Fundamental Pell Theorem |
| `GeneralizedPell/Lmm` | 15 | The Lagrange–Matthews–Mollin (LMM) Algorithm for Negative Pell Equations |
| `GeneralizedPell/OrbitFiniteness` | 43 | Generalized Pell Orbit Equivalence, Stolt–Nagell–Robertson Bounds, and Orbit Finiteness |
| `PellUnitLucasLehmer/PellLucasLehmer` | 42 | Fundamental Pell Units, Negative Pell Dichotomy, and the Lucas–Lehmer Test |
| `RealQuadRegulatorPellInterop/PellHeightBridge` | 62 | Real Quadratic Regulators, Euclidean Unit Lattice Covolumes, and Pell-4 Height Bridges |

### Negative Pell Solvability, Legendre–Dirichlet, and Generalized Pell Orbit Finiteness

`PaperLib.NumberTheory.Pell.ChakravalaNegativePell.ChakravalaPeriodParity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pell/ChakravalaNegativePell/ChakravalaPeriodParity.lean) · 23 public theorems · 1 definitions · 730 lines

Flags: 1 formalization caveat

Arithmetic and continued-fraction theory of the negative Pell equation `x ^ 2 - d * y ^ 2 = -1`, modular obstructions, the Legendre–Dirichlet theorem for primes `p ≡ 1 (mod 4)`, and finite fundamental-domain representatives for generalized Pell orbits `x ^ 2 - d * y ^ 2 = N`. All results are proved under standard Lean axioms.

**Main declarations**

- `sqrtCFMinPeriod`, `negativePell_solvable_iff_oddPeriodLength`, `negativePell_fundamental_convergent`, `negativePell_allPositive_iff_oddPowers`, `negativePell_realVal_oddPower`, modular obstructions.
- `primeOneModFour_negativePell_alwaysSolvable`, `primeOneModFour_oddPeriodLength`.
- `generalizedPell_normN_finiteOrbitClasses`, `generalizedPell_boundedFundamentalDomain`, `generalizedPell_d5_norm4_orbit_witness`, `generalizedPell_d7_normNeg3_orbit_witness`.

**Literature-linked results**

- *theorem, close match* — Odd continued-fraction period criterion for negative Pell solvability, Legendre-Dirichlet prime solvability, and orbit finiteness for generalized Pell equations. (23 declarations; Jacobson & Williams 2008; Stevenhagen 1993; Cohen 1993)

**Sources**: [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Jacobson & Williams 2008](https://doi.org/10.1007/978-0-387-84923-2), *Solving the Pell Equation*; [Stevenhagen 1993](https://doi.org/10.1080/10586458.1993.10504272), *The Number of Real Quadratic Fields Having Units of Negative Norm*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Brahmagupta–Bhāskara Composition, Bhāskara's Lemma, and Chakravala Termination

`PaperLib.NumberTheory.Pell.ChakravalaNegativePell.ChakravalaTermination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pell/ChakravalaNegativePell/ChakravalaTermination.lean) · 32 public theorems · 8 definitions · 1,329 lines

This module develops algebraic composition of `PaperLib.NumberTheory.Pell.ChakravalaState` triples via the Brahmagupta–Bhāskara identity, Bhāskara's reduction lemmas for `|k| ∈ {1, 2, 4}`, norm descent and small-norm invariance along the Chakravala algorithm, and unconditional termination of the Chakravala iteration at `|k| = 1` yielding a nontrivial positive solution to Pell's equation. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.NumberTheory.Pell.ChakravalaState`: primitive positive triples `(a, b, k)` with `a ^ 2 - d * b ^ 2 = k ≠ 0` and `IsCoprime a b`.
- `PaperLib.NumberTheory.Pell.ChakravalaState.composeCoprime`, `PaperLib.NumberTheory.Pell.ChakravalaState.compose`: coprime and general primitive Brahmagupta–Bhāskara composition on `ChakravalaState d`.
- `PaperLib.NumberTheory.Pell.chakravalaMultiplier`: minimal-norm Chakravala multiplier `m > 0` satisfying `|k| ∣ a + b * m` and minimizing `|m ^ 2 - d|`.
- `PaperLib.NumberTheory.Pell.chakravalaStep`, `PaperLib.NumberTheory.Pell.chakravalaInit`, `PaperLib.NumberTheory.Pell.chakravalaIter`: Chakravala reduction step, nearest-integer initialization, and iterated trajectory.

**Main results**

- `PaperLib.NumberTheory.Pell.brahmagupta_bhaskara_identity`: integer Brahmagupta–Bhāskara norm composition identity (specialized from Mathlib's `sq_add_mul_sq_mul_sq_add_mul_sq`).
- `PaperLib.NumberTheory.Pell.ChakravalaState.compose_eq_composeCoprime`: primitive composition agrees with coprime composition when `IsCoprime s₁.k s₂.k`.
- `PaperLib.NumberTheory.Pell.bhaskara_solution_of_norm_one`, `PaperLib.NumberTheory.Pell.bhaskara_solution_of_norm_neg_one`, `PaperLib.NumberTheory.Pell.bhaskara_solution_of_abs_norm_eq_two`, `PaperLib.NumberTheory.Pell.bhaskara_neg_solution_of_norm_neg_four_odd`, `PaperLib.NumberTheory.Pell.bhaskara_solution_of_abs_norm_eq_four`: Bhāskara's reduction lemmas extracting Pell (or negative Pell) solutions from `|k| ∈ {1, 2, 4}`.
- `PaperLib.NumberTheory.Pell.chakravalaMultiplier_pos_and_dvd`, `PaperLib.NumberTheory.Pell.chakravalaMultiplier_minimality`, `PaperLib.NumberTheory.Pell.chakravalaMultiplier_dvd_mul_add_and_sq_sub`: congruence, divisibility, and minimality properties of `chakravalaMultiplier`.
- `PaperLib.NumberTheory.Pell.chakravalaStep_coords`, `PaperLib.NumberTheory.Pell.chakravalaStep_det`, `PaperLib.NumberTheory.Pell.chakravalaStep_norm_descent`, `PaperLib.NumberTheory.Pell.abs_div_sub_sqrt_lt_of_small_norm`, `PaperLib.NumberTheory.Pell.chakravalaStep_small_norm_invariants`: step coordinate equations, unimodular determinant, norm descent above `√d`, and small-norm propagation.
- `PaperLib.NumberTheory.Pell.chakravalaInit_invariants`, `PaperLib.NumberTheory.Pell.chakravalaIter_invariants`, `PaperLib.NumberTheory.Pell.chakravala_hits_abs_k_eq_one`, `PaperLib.NumberTheory.Pell.brahmaguptaBhaskara_chakravala_terminates`: trajectory invariants and termination of the Chakravala algorithm at `|k| = 1`.

**Sources**: [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Lagrange's Pell Solver, Brahmagupta Composition, and the Odd-Period Criterion

`PaperLib.NumberTheory.Pell.FundamentalSolution.LagrangePellSolverComposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pell/FundamentalSolution/LagrangePellSolverComposition.lean) · 56 public theorems · 6 definitions · 1,352 lines

Flags: 1 formalization caveat

This module develops the classical structure theory of Pell's equation `x ^ 2 - d * y ^ 2 = 1` and the negative Pell equation `x ^ 2 - d * y ^ 2 = -1` via regular continued fractions of `√d`: Brahmagupta composition and the multiplicative group `PellSolutionGroup d`, the real Dirichlet unit embedding `PellSolutionGroup d →* ℝˣ` and canonical embedding into quadratic order norm-one units, Dirichlet's pigeonhole Diophantine approximation theorem, existence and uniqueness of the minimal fundamental solution and cyclic generation of all solutions, Legendre's theorem realizing every positive Pell solution as a convergent of `√d`, pure periodicity of `√d + ⌊√d⌋` with primitive period `sqrtCFPeriod d`, the convergent norm identity at period multiples, exact characterization of positive signed Pell solutions, identification of the fundamental solution at `L - 1` (even period) or `2 L - 1` (odd period), the odd-period criterion and odd-power parametrization for the negative Pell equation, and concrete witnesses for `d = 2, 3, 5`. All results are proved under standard Lean axioms.

**Main declarations**

- `NumberTheory.ContinuedFractionPell.PellSolutionGroup`, `pellSolutionGroup_x_mk`, `pellSolutionGroup_y_mk`, `brahmagupta_composition`, `brahmagupta_norm_mul`, `pellRealVal`, `pellRealEmbedding`, `pellRealEmbedding_injective`, `pellSolutionGroupToNormOneUnits`: Pell group, Brahmagupta identity, and unit embeddings.
- `NumberTheory.ContinuedFractionPell.dirichlet_pigeonhole_diophantine`, `pell_exists_nontrivial_of_not_isSquare`, `pell_exists_unit_ne_pm_one`, `pell_solvable_iff_not_isSquare`: Dirichlet pigeonhole approximation and Pell solvability.
- `NumberTheory.ContinuedFractionPell.fundamentalPellSolution`, `pell_allPositive_eq_pow_fundamental`, `pell_allNonneg_eq_pow_fundamental`, `pell_allSolutions_eq_pm_zpow_fundamental`, `pell_realVal_eq_pow_fundamental`, `pell_x_strictMono_pow`, `pell_y_strictMono_pow`: minimal fundamental solution and generation.
- `NumberTheory.ContinuedFractionPell.pell_positive_isConvergent_of_sqrt`: Legendre realization of positive Pell solutions as convergents of `√d`.
- `NumberTheory.ContinuedFractionPell.isPurelyPeriodic_sqrt_add_floor`, `sqrtCFPeriod`, `isPurelyPeriodicWith_sqrt_add_floor`, `isPrimitivePeriod_sqrt_add_floor`, `isPurelyPeriodicWith_cfIter_sqrt_one`, `isPrimitivePeriod_cfIter_sqrt_one`, `convergent_sqrt_sq_sub_eq_neg_one_pow`, `signedPell_pos_iff_convergent_period_multiple`, `fundamentalPellSolution_eq_convergent_evenPeriod`, `fundamentalPellSolution_eq_convergent_oddPeriod`, `negativePell_solvable_oddPeriod_bridge`, `negativePell_fundamental_convergent_of_oddPeriod`, `negativePell_allSolutions_oddPowers`: periodic continued fraction of `√d`, Lagrange solver, and negative Pell odd-period criterion.
- `NumberTheory.ContinuedFractionPell.pell_d2_witness`, `pell_d3_witness`, `pell_d5_witness`: concrete non-degenerate witnesses for `d = 2, 3, 5`.

**Literature-linked results**

- *theorem, close match* — Lagrange continued-fraction solver for Pell's equation, cyclic generation of all Pell solutions from the fundamental solution, and odd-period equivalence for x^2 - d*y^2 = -1. (56 declarations; Jacobson & Williams 2008; Stevenhagen 1993; Cohen 1993)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Jacobson & Williams 2008](https://doi.org/10.1007/978-0-387-84923-2), *Solving the Pell Equation*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Stevenhagen 1993](https://doi.org/10.1080/10586458.1993.10504272), *The Number of Real Quadratic Fields Having Units of Negative Norm*


### Galois Cycle Reversal, Pell-Cycle Composition, and Shanks Infrastructure

`PaperLib.NumberTheory.Pell.GaussReducedCycleInfrast.GaloisCyclePeriods` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pell/GaussReducedCycleInfrast/GaloisCyclePeriods.lean) · 31 public theorems · 6 definitions · 1,186 lines

Establishes Galois's conjugate-reversal theorem for reduced quadratic irrationals, the palindromic period structure of regular continued fractions of square roots `√d`, the continued-fraction Pell-cycle classification of solutions to `x ^ 2 - d * y ^ 2 = ±1`, and Shanks infrastructure distance additivity along reduced continued-fraction cycles, all proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.NumberTheory.Pell.IsPalindromicSqrtPeriod`: palindromic periodicity predicate for the partial quotients of `√d`.
- `PaperLib.NumberTheory.Pell.PellSolutionGroup`: the multiplicative group of integer solutions to `x ^ 2 - d * y ^ 2 = 1`, identified with `Pell.Solution₁ d`.
- `PaperLib.NumberTheory.Pell.pellRealVal`: the real embedding `u.x + u.y * √d` on `PellSolutionGroup d`.
- `PaperLib.NumberTheory.Pell.fundamentalPellSolution`: the unique minimal fundamental solution of `x ^ 2 - d * y ^ 2 = 1` for positive nonsquare `d : ℤ`.
- `PaperLib.NumberTheory.Pell.sqrtCFPeriod`: the primitive continued-fraction period of `√d + ⌊√d⌋` for positive nonsquare `d : ℤ`.
- `PaperLib.NumberTheory.Pell.shanksDistance`: the Shanks infrastructure distance `log (∏ i ∈ range k, cfIter ξ i)` along `k` Gauss-map steps.

**Main results**

- `PaperLib.NumberTheory.Pell.galoisTheorem_negRecipConj_reversedPeriod`: Galois's theorem on pure periodicity and period reversal of `-1 / α'`.
- `PaperLib.NumberTheory.Pell.isPurelyPeriodic_sqrt_add_floor`: pure periodicity of `√d + ⌊√d⌋` for positive nonsquare `d`.
- `PaperLib.NumberTheory.Pell.convergent_sqrt_sq_sub_eq_neg_one_pow`: norm identity `p_{k L - 1} ^ 2 - d * q_{k L - 1} ^ 2 = (-1) ^ (k * L)` at period multiples.
- `PaperLib.NumberTheory.Pell.signedPell_pos_iff_convergent_period_multiple`: Pell-cycle classification of positive solutions to `x ^ 2 - d * y ^ 2 = ±1` as period-multiple convergents of `√d`.
- `PaperLib.NumberTheory.Pell.fundamentalPellSolution_eq_convergent_evenPeriod`, `PaperLib.NumberTheory.Pell.fundamentalPellSolution_eq_convergent_oddPeriod`: identification of the fundamental Pell solution at convergent index `L - 1` (even `L`) or `2 * L - 1` (odd `L`).
- `PaperLib.NumberTheory.Pell.sqrt_cfPeriod_palindromic`: Galois's palindromic theorem for `√d`.
- `PaperLib.NumberTheory.Pell.shanksDistance_add_cycleStep`, `PaperLib.NumberTheory.Pell.shanksDistance_period_eq_log_periodUnit`, `PaperLib.NumberTheory.Pell.shanksDistance_mul_period`: Shanks infrastructure additivity, period-unit logarithm formula, and period-multiple linearity.
- `PaperLib.NumberTheory.Pell.periodUnit_sqrt_add_floor_eq`, `PaperLib.NumberTheory.Pell.negativePell_fundamentalConvergent_of_oddCFPeriod`: evaluation of the period unit of `√d + ⌊√d⌋` and odd-period negative Pell square relation.

**Sources**: [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; Wall 2018, *Analytic Theory of Continued Fractions*


### Reduced Quadratic Irrational Cycles, Negative Pell Criterion, and Schur's Period Bound

`PaperLib.NumberTheory.Pell.GaussReducedCycleInfrast.ReducedCycleRegulator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pell/GaussReducedCycleInfrast/ReducedCycleRegulator.lean) · 5 public theorems · 14 definitions · 1,450 lines

Establishes Galois's characterization of purely periodic continued fractions, the negative Pell odd-period criterion, Shanks infrastructure regulator additivity along the principal cycle of `√d`, and an elementary proof of Schur's upper bound `ℓ(√d) ≤ √d (2 + log d) ≤ 2 √d log(4 d)` together with the regulator-distance sandwich for every positive nonsquare integer `d` (including non-squarefree `d`), accompanied by concrete cycle checks for `d = 2, 3, 7, 12`. All results are proved unconditionally under standard Lean axioms.

**Main results**

- `PaperLib.NumberTheory.Pell.galoisTheorem_purelyPeriodic_iff_reducedQuad`: Galois's theorem characterizing pure periodicity of a real quadratic irrational via `1 < α` and `-1 < α' < 0`.
- `PaperLib.NumberTheory.Pell.negativePellSolvable_iff_oddCFPeriod`: solvability of `x ^ 2 - d * y ^ 2 = -1` iff `sqrtCFPeriod d` is odd.
- `PaperLib.NumberTheory.Pell.shanksDistance_sqrt_add_floor_regulator_additivity`: Shanks infrastructure regulator additivity and half-regulator parity law along the cycle of `√d + ⌊√d⌋`.
- `PaperLib.NumberTheory.Pell.sqrtCFPeriod_le_sqrt_mul_two_add_log`: elementary Schur period bound `sqrtCFPeriod d ≤ √d * (2 + log d)` for arbitrary positive nonsquare `d`.
- `PaperLib.NumberTheory.Pell.pellFundamentalUnit_cfPeriod_schurBound`: Schur period bound `2 * √d * log (4 * d)` and regulator-distance sandwich.

**Sources**: [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; Wall 2018, *Analytic Theory of Continued Fractions*


### Generalized Pell Equations, Square-Divisor Reduction, and Parity Theory

`PaperLib.NumberTheory.Pell.GeneralizedPell.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pell/GeneralizedPell/Basic.lean) · 69 public theorems · 12 definitions · 962 lines

This module develops the foundational arithmetic of generalized Pell equations $X^2 - D Y^2 = N$ over $\mathbb{Z}$, the bundled solution carrier `PaperLib.NumberTheory.Pell.GenSolution D N` with its `Pell.Solution₁ D`-action, real radical power propagation and second-order linear recurrences, square-divisor reduction $k = c^2 k'$, unit-norm parity laws, and the canonical fundamental solution `PaperLib.NumberTheory.Pell.fundOneSol D` and parity-preserving step `PaperLib.NumberTheory.Pell.parityStepSol D`.

**Main declarations**

- `PaperLib.NumberTheory.Pell.IsGeneralizedSol`, `PaperLib.NumberTheory.Pell.isGeneralizedSol_def`, `PaperLib.NumberTheory.Pell.isGeneralizedSol_iff`, `PaperLib.NumberTheory.Pell.instDecidableIsGeneralizedSol`, `PaperLib.NumberTheory.Pell.IsGeneralizedSol.neg_left`, `PaperLib.NumberTheory.Pell.IsGeneralizedSol.neg_right`, `PaperLib.NumberTheory.Pell.IsGeneralizedSol.mul_solution₁`, `PaperLib.NumberTheory.Pell.exists_isGeneralizedSol`, `PaperLib.NumberTheory.Pell.exists_not_isGeneralizedSol`: integer solution predicate for $X^2 - D Y^2 = N$ with symmetries, action of `Pell.Solution₁ D`, and domain witnesses.
- `PaperLib.NumberTheory.Pell.GenSolution`, `PaperLib.NumberTheory.Pell.GenSolution.x`, `PaperLib.NumberTheory.Pell.GenSolution.y`, `PaperLib.NumberTheory.Pell.GenSolution.prop`, `PaperLib.NumberTheory.Pell.GenSolution.mk`, `PaperLib.NumberTheory.Pell.GenSolution.conj`, `PaperLib.NumberTheory.Pell.GenSolution.instMulActionSolution₁`: bundled carrier in $\mathbb{Z}[\sqrt{D}]$ of norm $N$ with conjugation, negation, `Pell.Solution₁ D`-action, and coordinate `@[simp, grind =]` API.
- `PaperLib.NumberTheory.Pell.GenSolution.re_add_im_sqrt_zpow_smul`, `PaperLib.NumberTheory.Pell.GenSolution.x_add_two_smul`, `PaperLib.NumberTheory.Pell.GenSolution.y_add_two_smul`, `PaperLib.NumberTheory.Pell.GenSolution.x_sq_smul`, `PaperLib.NumberTheory.Pell.GenSolution.y_sq_smul`, `PaperLib.NumberTheory.Pell.Solution₁.x_zpow_eq_radical`, `PaperLib.NumberTheory.Pell.Solution₁.y_zpow_eq_radical`: real radical power expansions and second-order linear recurrences along `Pell.Solution₁ D`-orbits.
- `PaperLib.NumberTheory.Pell.isGeneralizedSol_mul_sq_iff`, `PaperLib.NumberTheory.Pell.solution₁_mul_sq_iff`, `PaperLib.NumberTheory.Pell.exists_pos_pow_dvd_y_of_sq_mul`, `PaperLib.NumberTheory.Pell.exists_min_pos_pow_dvd_y_of_sq_mul`, `PaperLib.NumberTheory.Pell.isFundamental_of_sq_mul`, `PaperLib.NumberTheory.Pell.exists_isFundamental_of_sq_mul`: reduction of $X^2 - c^2 k' Y^2 = N$ to $X^2 - k' (c Y)^2 = N$ and construction of the fundamental solution of `Pell.Solution₁ (c ^ 2 * k')` from the least positive power $m \ge 1$ with $c \mid (a'^m)_y$.
- `PaperLib.NumberTheory.Pell.not_even_x_and_even_y`, `PaperLib.NumberTheory.Pell.odd_x_of_even_d`, `PaperLib.NumberTheory.Pell.odd_x_iff_even_y_of_odd_d`, `PaperLib.NumberTheory.Pell.eight_dvd_of_odd_x_odd_y`, `PaperLib.NumberTheory.Pell.not_odd_x_and_odd_y_of_smul`: parity constraints on `x ^ 2 - D * y ^ 2 = 1` and preservation of joint oddness under `Pell.Solution₁ D`-action.
- `PaperLib.NumberTheory.Pell.fundOneSol`, `PaperLib.NumberTheory.Pell.fundOneX`, `PaperLib.NumberTheory.Pell.fundOneY`, `PaperLib.NumberTheory.Pell.isFundamental_fundOneSol`, `PaperLib.NumberTheory.Pell.eq_fundOneSol_of_isFundamental`, `PaperLib.NumberTheory.Pell.parityStepSol`, `PaperLib.NumberTheory.Pell.parityStepX`, `PaperLib.NumberTheory.Pell.parityStepY`, `PaperLib.NumberTheory.Pell.one_lt_parityStepX`, `PaperLib.NumberTheory.Pell.parityStepY_pos`, `PaperLib.NumberTheory.Pell.not_odd_parityStepX_and_odd_parityStepY`, `PaperLib.NumberTheory.Pell.odd_smul_parityStepSol_iff`, `PaperLib.NumberTheory.Pell.exists_pow_of_not_odd_and_odd`: canonical fundamental solution of $x^2 - D y^2 = 1$ and minimal positive parity-preserving Pell step.

**Sources**: [Jacobson & Williams 2008](https://doi.org/10.1007/978-0-387-84923-2), *Solving the Pell Equation*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*


### Chebyshev Polynomial Representation and Minimality Criteria for Pell Equations

`PaperLib.NumberTheory.Pell.GeneralizedPell.Chebyshev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pell/GeneralizedPell/Chebyshev.lean) · 19 public theorems · 0 definitions · 348 lines

This module expresses integer and natural powers in `Pell.Solution₁ D` and orbits in `PaperLib.NumberTheory.Pell.GenSolution D N` via the Chebyshev polynomials of the first and second kinds (`Polynomial.Chebyshev.T` and `Polynomial.Chebyshev.U`), establishes strict monotonicity of positive `Pell.Solution₁ D`-powers, and derives quantitative `Pell.IsFundamental` minimality criteria alongside concrete certificates.

**Main declarations**

- `PaperLib.NumberTheory.Pell.Solution₁.x_zpow_add_two`, `PaperLib.NumberTheory.Pell.Solution₁.y_zpow_add_two`: second-order linear recurrences for integer powers in `Pell.Solution₁ D`.
- `PaperLib.NumberTheory.Pell.Solution₁.x_zpow_eq_chebyshevT`, `PaperLib.NumberTheory.Pell.Solution₁.y_zpow_eq_mul_chebyshevU`, `PaperLib.NumberTheory.Pell.Solution₁.x_pow_eq_chebyshevT`, `PaperLib.NumberTheory.Pell.Solution₁.y_pow_eq_mul_chebyshevU`: $\mathbb{Z}$- and $\mathbb{N}$-indexed Chebyshev representations of `(a ^ n).x` and `(a ^ n).y`.
- `PaperLib.NumberTheory.Pell.GenSolution.x_zpow_smul_eq_chebyshev`, `PaperLib.NumberTheory.Pell.GenSolution.y_zpow_smul_eq_chebyshev`, `PaperLib.NumberTheory.Pell.GenSolution.x_pow_smul_eq_chebyshev`, `PaperLib.NumberTheory.Pell.GenSolution.y_pow_smul_eq_chebyshev`, `PaperLib.NumberTheory.Pell.GenSolution.x_pow_smul_parityStepSol_eq_chebyshev`, `PaperLib.NumberTheory.Pell.GenSolution.y_pow_smul_parityStepSol_eq_chebyshev`: $\mathbb{Z}$- and $\mathbb{N}$-indexed Chebyshev representations along `Pell.Solution₁ D`- and `PaperLib.NumberTheory.Pell.parityStepSol D`-orbits.
- `PaperLib.NumberTheory.Pell.Solution₁.x_pow_strictMono`, `PaperLib.NumberTheory.Pell.Solution₁.y_pow_strictMono`: strict monotonicity of $n \mapsto (a^n)_x$ and $n \mapsto (a^n)_y$ on $\mathbb{N}$ for $a_x > 1$, $a_y > 0$.
- `PaperLib.NumberTheory.Pell.isFundamental_of_x_lt_two_mul_d_add_one`, `PaperLib.NumberTheory.Pell.isFundamental_of_x_lt_two_mul_sq`, `PaperLib.NumberTheory.Pell.isFundamental_of_forall_y_lt`: quantitative `Pell.IsFundamental` minimality criteria.
- `PaperLib.NumberTheory.Pell.isFundamental_three_two_one`, `PaperLib.NumberTheory.Pell.chebyshev_eval_three_neg_two`: concrete domain certificates at $D = 3$.

**Sources**: [Jacobson & Williams 2008](https://doi.org/10.1007/978-0-387-84923-2), *Solving the Pell Equation*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*


### Continued Fractions and Lagrange's Fundamental Pell Theorem

`PaperLib.NumberTheory.Pell.GeneralizedPell.ContinuedFraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pell/GeneralizedPell/ContinuedFraction.lean) · 65 public theorems · 16 definitions · 1,191 lines

Develops the computable integer PQa algorithm for quadratic irrationals $(P_0 + \sqrt{D}) / Q_0$ and Lagrange's continued-fraction theorem for the fundamental Pell solution:

1. **Computable integer PQa algorithm and invariants**: `PaperLib.NumberTheory.Pell.pqaDigitInt`, `PaperLib.NumberTheory.Pell.PqaState`, `PaperLib.NumberTheory.Pell.pqaStep`, `PaperLib.NumberTheory.Pell.pqaSeqWith`, `PaperLib.NumberTheory.Pell.pqaRun`, `PaperLib.NumberTheory.Pell.pqaSeq`, `PaperLib.NumberTheory.Pell.pqaP`, `PaperLib.NumberTheory.Pell.pqaQ`, `PaperLib.NumberTheory.Pell.pqaDigit`, `PaperLib.NumberTheory.Pell.pqaG`, `PaperLib.NumberTheory.Pell.pqaB`, exact floor correctness (`PaperLib.NumberTheory.Pell.pqaDigitInt_eq_floor`), nonvanishing and divisibility invariants (`PaperLib.NumberTheory.Pell.pqaQ_ne_zero`, `PaperLib.NumberTheory.Pell.pqaQ_dvd`), norm and determinant invariants (`PaperLib.NumberTheory.Pell.pqa_norm_invariant`, `PaperLib.NumberTheory.Pell.pqa_det_invariant`), and bridges to `Dynamics.cfIter`, `GenContFract.cfNumSeqInt`, `GenContFract.cfDenSeq`, and `(GenContFract.of (Real.sqrt D)).convs` (`PaperLib.NumberTheory.Pell.pqa_conv_eq_div`).
2. **Lagrange's fundamental Pell theorem and finite certificates**: positive-$Q$ and period-$Q=1$ structure for $\sqrt{D}$ (`PaperLib.NumberTheory.Pell.pqaQ_pos_of_zero_one`, `PaperLib.NumberTheory.Pell.pqaQ_eq_one_iff_pqaDigit_eq_two_mul`), rational approximation bound for $+1$ Pell solutions (`PaperLib.NumberTheory.Pell.abs_div_sub_sqrt_lt_of_solution₁`), `PaperLib.NumberTheory.Pell.lagrange_pell_fund_of_sqrt`, `PaperLib.NumberTheory.Pell.isFundamental_of_sqrtCFPeriod`, computable `Bool` certificate `PaperLib.NumberTheory.Pell.checkSqrtPeriod`, and the `D = 61` fundamental-solution theorem `PaperLib.NumberTheory.Pell.fundOne_sixty_one`.

**Main declarations**

- `PaperLib.NumberTheory.Pell.pqaDigitInt`, `PaperLib.NumberTheory.Pell.pqaDigitInt_eq_floor`, `PaperLib.NumberTheory.Pell.pqaDigitInt_natSqrt_eq_floor`
- `PaperLib.NumberTheory.Pell.PqaState`, `PaperLib.NumberTheory.Pell.pqaStep`, `PaperLib.NumberTheory.Pell.pqaSeqWith`, `PaperLib.NumberTheory.Pell.pqaRun`, `PaperLib.NumberTheory.Pell.pqaSeq`, `PaperLib.NumberTheory.Pell.pqaP`, `PaperLib.NumberTheory.Pell.pqaQ`, `PaperLib.NumberTheory.Pell.pqaDigit`, `PaperLib.NumberTheory.Pell.pqaG`, `PaperLib.NumberTheory.Pell.pqaB`
- `PaperLib.NumberTheory.Pell.pqaQ_ne_zero`, `PaperLib.NumberTheory.Pell.pqaQ_dvd`, `PaperLib.NumberTheory.Pell.pqa_norm_invariant`, `PaperLib.NumberTheory.Pell.pqa_det_invariant`, `PaperLib.NumberTheory.Pell.pqa_cfIter_eq`, `PaperLib.NumberTheory.Pell.pqaG_eq_cfNumSeqInt`, `PaperLib.NumberTheory.Pell.pqaB_eq_cfDenSeq`, `PaperLib.NumberTheory.Pell.pqa_conv_eq_div`
- `PaperLib.NumberTheory.Pell.abs_div_sub_sqrt_lt_of_solution₁`, `PaperLib.NumberTheory.Pell.lagrange_pell_fund_of_sqrt`, `PaperLib.NumberTheory.Pell.isFundamental_of_sqrtCFPeriod`, `PaperLib.NumberTheory.Pell.checkSqrtPeriod`, `PaperLib.NumberTheory.Pell.sqrtPeriodFundPair`, `PaperLib.NumberTheory.Pell.isFundamental_of_checkSqrtPeriod`, `PaperLib.NumberTheory.Pell.fundOne_sixty_one`

**Sources**: [Jacobson & Williams 2008](https://doi.org/10.1007/978-0-387-84923-2), *Solving the Pell Equation*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*


### The Lagrange–Matthews–Mollin (LMM) Algorithm for Negative Pell Equations

`PaperLib.NumberTheory.Pell.GeneralizedPell.Lmm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pell/GeneralizedPell/Lmm.lean) · 15 public theorems · 2 definitions · 1,021 lines

Develops the Lagrange–Matthews–Mollin (LMM) continued-fraction algorithm for solving generalized negative Pell equations $X^2 - D Y^2 = -M$ ($D \ge 5$ nonsquare, $M > 0$) and establishes orbit completeness and `Finset` orbit-counting bridges for positive-$Y$ solutions:

1. **Negative-$X$ Legendre hit lemma**: `PaperLib.NumberTheory.Pell.abs_div_sub_pqa_lt_of_neg_x` and `PaperLib.NumberTheory.Pell.pqa_legendre_hit_of_neg_x`, showing that any primitive negative-$X$ solution $(x, y)$ with $x < 0$, $y \ge 1$, $x^2 - D y^2 = -M'$, and $M' \mid P_0 y - x$ appears as an even-index PQa convergent `(pqaG D P₀ M' k, pqaB D P₀ M' k) = (-x, y)` with `pqaQ D P₀ M' (k + 1) = 1`.
2. **Computable PQa period-unit certificates**: `PaperLib.NumberTheory.Pell.HasPqaPeriodUnit`, `PaperLib.NumberTheory.Pell.hasPqaPeriodUnit_def`, `PaperLib.NumberTheory.Pell.hasPqaPeriodUnit_iff`, `PaperLib.NumberTheory.Pell.instDecidableHasPqaPeriodUnit`, `PaperLib.NumberTheory.Pell.checkPqaPeriodUnit`, `PaperLib.NumberTheory.Pell.hasPqaPeriodUnit_of_checkPqaPeriodUnit`, period propagation (`PaperLib.NumberTheory.Pell.HasPqaPeriodUnit.add_period`), unit action along PQa orbits (`PaperLib.NumberTheory.Pell.HasPqaPeriodUnit.solution₁_smul_eq`), and unconditional existence (`PaperLib.NumberTheory.Pell.exists_hasPqaPeriodUnit`) via Lagrange periodicity and `ZMod Q₀.natAbs` pigeonhole.
3. **LMM orbit completeness and counting bridges**: conditional and unconditional positive-$Y$ orbit completeness (`PaperLib.NumberTheory.Pell.exists_mem_lmm_hits_of_pos_y`, `PaperLib.NumberTheory.Pell.exists_mem_lmm_hits_uncond`), `Finset` positive-$Y$ fundamental-orbit counting bridges (`PaperLib.NumberTheory.Pell.card_posY_fundOrbit_eq_of_lmm_reps`, `PaperLib.NumberTheory.Pell.card_posY_fundOrbit_eq_of_lmm_minimal_reps`), and concrete domain certificates (`PaperLib.NumberTheory.Pell.hasPqaPeriodUnit_seven_one_six`, `PaperLib.NumberTheory.Pell.hasPqaPeriodUnit_sixty_one_one_sixty`, `PaperLib.NumberTheory.Pell.exists_not_hasPqaPeriodUnit`).

**Main declarations**

- `PaperLib.NumberTheory.Pell.abs_div_sub_pqa_lt_of_neg_x`, `PaperLib.NumberTheory.Pell.pqa_legendre_hit_of_neg_x`
- `PaperLib.NumberTheory.Pell.HasPqaPeriodUnit`, `PaperLib.NumberTheory.Pell.hasPqaPeriodUnit_def`, `PaperLib.NumberTheory.Pell.hasPqaPeriodUnit_iff`, `PaperLib.NumberTheory.Pell.instDecidableHasPqaPeriodUnit`
- `PaperLib.NumberTheory.Pell.checkPqaPeriodUnit`, `PaperLib.NumberTheory.Pell.hasPqaPeriodUnit_of_checkPqaPeriodUnit`
- `PaperLib.NumberTheory.Pell.HasPqaPeriodUnit.add_period`, `PaperLib.NumberTheory.Pell.HasPqaPeriodUnit.solution₁_smul_eq`
- `PaperLib.NumberTheory.Pell.exists_hasPqaPeriodUnit`, `PaperLib.NumberTheory.Pell.exists_mem_lmm_hits_of_pos_y`, `PaperLib.NumberTheory.Pell.exists_mem_lmm_hits_uncond`
- `PaperLib.NumberTheory.Pell.card_posY_fundOrbit_eq_of_lmm_reps`, `PaperLib.NumberTheory.Pell.card_posY_fundOrbit_eq_of_lmm_minimal_reps`
- `PaperLib.NumberTheory.Pell.hasPqaPeriodUnit_seven_one_six`, `PaperLib.NumberTheory.Pell.hasPqaPeriodUnit_sixty_one_one_sixty`, `PaperLib.NumberTheory.Pell.exists_not_hasPqaPeriodUnit`

**Sources**: [Jacobson & Williams 2008](https://doi.org/10.1007/978-0-387-84923-2), *Solving the Pell Equation*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*


### Generalized Pell Orbit Equivalence, Stolt–Nagell–Robertson Bounds, and Orbit Finiteness

`PaperLib.NumberTheory.Pell.GeneralizedPell.OrbitFiniteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pell/GeneralizedPell/OrbitFiniteness.lean) · 43 public theorems · 7 definitions · 856 lines

This module develops the orbit equivalence relation generated by `Pell.Solution₁ D` on `PaperLib.NumberTheory.Pell.GenSolution D N`, sign invariance along orbits (`0 < s.y` for $N < 0$ and `0 < s.x` for $N > 0$), the Stolt–Nagell–Robertson minimal positive-$Y$ box `PaperLib.NumberTheory.Pell.GenSolution.IsMinimalPosY` for $N < 0$ together with its $n \in \{-1, 0, 1\}$ distinctness criterion, the Nagell orbit bound for $N > 0$, general finiteness of orbit quotients for all $N \in \mathbb{Z}$, and `Finset`-based orbit-counting bridges for $N < 0$.

**Main declarations**

- `PaperLib.NumberTheory.Pell.GenSolution.orbitRel`, `PaperLib.NumberTheory.Pell.GenSolution.orbitRel_def`, `PaperLib.NumberTheory.Pell.GenSolution.orbitRel_iff`, `PaperLib.NumberTheory.Pell.GenSolution.orbitSetoid`, `PaperLib.NumberTheory.Pell.GenSolution.orbitSetoid_r`, `PaperLib.NumberTheory.Pell.GenSolution.quotient_mk_eq_mk_iff`, `PaperLib.NumberTheory.Pell.GenSolution.neg_neg`, `PaperLib.NumberTheory.Pell.GenSolution.fundOrbitSetoid`, `PaperLib.NumberTheory.Pell.GenSolution.fundOrbitSetoid_def`, `PaperLib.NumberTheory.Pell.GenSolution.fundOrbitSetoid_r`: orbit equivalence relation and setoids generated by a unit Pell solution $a \in \mathrm{Solution₁}(D)$ and by `PaperLib.NumberTheory.Pell.fundOneSol D`.
- `PaperLib.NumberTheory.Pell.GenSolution.y_ne_zero_of_neg`, `PaperLib.NumberTheory.Pell.GenSolution.y_pos_smul_iff_of_neg`, `PaperLib.NumberTheory.Pell.GenSolution.y_pos_zpow_smul_iff_of_neg`, `PaperLib.NumberTheory.Pell.GenSolution.x_ne_zero_of_pos`, `PaperLib.NumberTheory.Pell.GenSolution.x_pos_smul_iff_of_pos`, `PaperLib.NumberTheory.Pell.GenSolution.x_pos_zpow_smul_iff_of_pos`: nonvanishing and orbit sign-invariance for $Y$ when $N < 0$ and for $X$ when $N > 0$.
- `PaperLib.NumberTheory.Pell.GenSolution.IsMinimalPosY`, `PaperLib.NumberTheory.Pell.GenSolution.isMinimalPosY_def`, `PaperLib.NumberTheory.Pell.GenSolution.isMinimalPosY_iff`, `PaperLib.NumberTheory.Pell.GenSolution.instDecidableIsMinimalPosY`, `PaperLib.NumberTheory.Pell.GenSolution.exists_isMinimalPosY`, `PaperLib.NumberTheory.Pell.GenSolution.exists_not_isMinimalPosY`, `PaperLib.NumberTheory.Pell.GenSolution.isMinimalPosY_iff_y_le_smul`, `PaperLib.NumberTheory.Pell.GenSolution.IsMinimalPosY.two_mul_sub_one_mul_y_sq_le`, `PaperLib.NumberTheory.Pell.GenSolution.IsMinimalPosY.two_mul_d_mul_y_sq_le`, `PaperLib.NumberTheory.Pell.GenSolution.exists_isMinimalPosY_of_pos_y`, `PaperLib.NumberTheory.Pell.GenSolution.IsMinimalPosY.y_lt_zpow_smul_of_two_le_abs`, `PaperLib.NumberTheory.Pell.GenSolution.IsMinimalPosY.orbitRel_iff_small`, `PaperLib.NumberTheory.Pell.GenSolution.IsMinimalPosY.orbit_iff_small`, `PaperLib.NumberTheory.Pell.GenSolution.IsMinimalPosY.x_eq_neg_of_smul_eq`: Stolt–Nagell–Robertson minimality box, quadratic upper bounds, existence of minimal representatives, strict growth for $|n| \ge 2$, and the $n \in \{-1, 0, 1\}$ orbit criterion.
- `PaperLib.NumberTheory.Pell.GenSolution.y_smul_mul_y_inv_smul`, `PaperLib.NumberTheory.Pell.GenSolution.exists_two_mul_y_sq_le_of_pos`, `PaperLib.NumberTheory.Pell.GenSolution.eq_zero_of_not_isSquare`, `PaperLib.NumberTheory.Pell.GenSolution.finite_quotient_orbitSetoid`, `PaperLib.NumberTheory.Pell.GenSolution.finite_quotient_fundOrbitSetoid`: Nagell product identity and bound for $N > 0$, vanishing for $N = 0$ when $D$ is nonsquare, and finiteness of the orbit quotient for all $N \in \mathbb{Z}$.
- `PaperLib.NumberTheory.Pell.GenSolution.posYOrbitSetoid`, `PaperLib.NumberTheory.Pell.GenSolution.posYOrbitSetoid_r`, `PaperLib.NumberTheory.Pell.GenSolution.posYFundOrbitSetoid`, `PaperLib.NumberTheory.Pell.GenSolution.posYFundOrbitSetoid_def`, `PaperLib.NumberTheory.Pell.GenSolution.posYFundOrbitSetoid_r`, `PaperLib.NumberTheory.Pell.GenSolution.finite_quotient_posYOrbitSetoid`, `PaperLib.NumberTheory.Pell.GenSolution.finite_quotient_posYFundOrbitSetoid`, `PaperLib.NumberTheory.Pell.GenSolution.quotientEquivSumPosY`, `PaperLib.NumberTheory.Pell.GenSolution.card_quotient_eq_two_mul_posY`, `PaperLib.NumberTheory.Pell.GenSolution.card_posY_quotient_eq_of_reps`, `PaperLib.NumberTheory.Pell.GenSolution.card_posY_quotient_eq_of_minimal_reps`, `PaperLib.NumberTheory.Pell.GenSolution.card_posY_fundOrbit_eq_of_minimal_reps`: positive-$Y$ orbit setoids and `Finset` representative counting bridges for $N < 0$.

**Sources**: [Jacobson & Williams 2008](https://doi.org/10.1007/978-0-387-84923-2), *Solving the Pell Equation*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Fundamental Pell Units, Negative Pell Dichotomy, and the Lucas–Lehmer Test

`PaperLib.NumberTheory.Pell.PellUnitLucasLehmer.PellLucasLehmer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pell/PellUnitLucasLehmer/PellLucasLehmer.lean) · 42 public theorems · 7 definitions · 1,329 lines

This module develops four interconnected foundations in elementary and algebraic number theory under standard Lean axioms:

1. **Dirichlet's Approximation Theorem and Pell Existence**: A self-contained pigeonhole proof of Dirichlet's approximation theorem, the bounded-norm estimate for quadratic irrational approximants to `√d`, infinite bounded-norm pigeonholing modulo `k`, and the existence of nontrivial positive solutions to Pell's equation `x² - d y² = 1` for nonsquare `d > 0`.
2. **Fundamental Pell Solution and Cyclic Group Isomorphism**: Existence and uniqueness of the fundamental solution `ε₁` generating all positive solutions by positive powers and all solutions up to sign, the exact group isomorphism `Pell.Solution₁ d ≃* ℤˣ × Multiplicative ℤ`, and its embedding into `TauCeti.QuadraticOrder.normOneUnits`.
3. **Negative Pell Equation `x² - d y² = -1`**: Modular obstructions modulo `4` and at primes `p ≡ 3 (mod 4)` dividing `d`, the fundamental-solution square dichotomy showing solvability is equivalent to `ε₁ = z₀²` for a positive norm-`-1` element `z₀ ∈ ℤ√d`, and the complete parametrization of positive solutions by odd powers `z₀^(2m + 1)`.
4. **Two-Way Lucas–Lehmer Primality Theorem via `(ℤ/qℤ)[√3]`**: The ring isomorphism `QuadraticAlgebra (ZMod q) 3 0 ≃+* LucasLehmer.X q`, norm and unit properties of `2 + √3`, closed-form trace formula, multiplicative order `2^p`, the two-way primality criterion for odd-prime Mersenne numbers `2^p - 1`, and concrete non-degenerate witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`dirichlet_simultaneous_approx`, `dirichlet_approx_inv_q`, `dirichlet_infinitely_many_approx`, `pell_dirichlet_boundedNorm_le`, `pell_exists_infinitely_many_boundedNorm`, `pell_of_two_distinct_same_norm_mod`, `pellEquation_exists_nonzero_y_of_pigeonhole`, `pellEquation_exists_nontrivial_iff_exists_nonzero_y`, `pellEquation_exists_nontrivial`, `pellEquation_exists_fundamental_allPowers`, `fundamentalPellSolution`, `fundamentalPellSolution_isFundamental`, `fundamentalPellSolution_eq_of_isFundamental`, `pellSolutionGroupEquivSignProdZ`, `pellSolutionGroupEquivSignProdZ_symm_apply`, `pellSolutionGroupEquivSignProdZ_fundamental`, `pellSolutionGroupEquivSignProdZ_neg_one`, `pellSolutionGroupEquivSignProdZ_zpow`, `pellSolutionGroupEquivSignProdZ_neg_zpow`, `pellSolution_to_normOneUnits_injective`, `signProdZToNormOneUnits`, `signProdZToNormOneUnits_apply`, `signProdZToNormOneUnits_injective`, `negativePell_not_solvable_of_mod_four`, `negativePell_not_solvable_of_four_dvd`, `negativePell_not_solvable_of_prime_mod_four_dvd`, `negativePell_solvable_iff_fundamental_isSquare`, `negativePell_allPositive_eq_oddPowers`, `negativePell_allPositive_unique_oddPower`, `lucasLehmerSeq`, `lucasLehmerSeq_zero`, `lucasLehmerSeq_succ`, `quadraticModRingEquivLucasLehmerX`, `quadraticModRingEquivLucasLehmerX_apply_fst`, `quadraticModRingEquivLucasLehmerX_apply_snd`, `quadraticModRingEquivLucasLehmerX_symm_apply_re`, `quadraticModRingEquivLucasLehmerX_symm_apply_im`, `quadraticMod_norm_eq`, `lucasLehmer_omega_isUnit`, `lucasLehmerSeq_closed_form_X` …

**Literature-linked results**

- *theorem, close match* — Fundamental Pell unit structure, negative Pell norm dichotomy, and necessity and sufficiency of the Lucas-Lehmer primality test. (42 declarations; Lehmer 1930; Jacobson & Williams 2008; Stevenhagen 1993)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Lehmer 1930](https://doi.org/10.2307/1968235), *An Extended Theory of Lucas' Functions*; [Jacobson & Williams 2008](https://doi.org/10.1007/978-0-387-84923-2), *Solving the Pell Equation*; [Stevenhagen 1993](https://doi.org/10.1080/10586458.1993.10504272), *The Number of Real Quadratic Fields Having Units of Negative Norm*


### Real Quadratic Regulators, Euclidean Unit Lattice Covolumes, and Pell-4 Height Bridges

`PaperLib.NumberTheory.Pell.RealQuadRegulatorPellInterop.PellHeightBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pell/RealQuadRegulatorPellInterop/PellHeightBridge.lean) · 62 public theorems · 3 definitions · 1,198 lines

This module connects Dirichlet unit lattice covolumes and regulators for real quadratic fields (via `TauCeti.NumberTheory.NumberField.Units`) with signed Pell polynomials, Dickson/Chebyshev identities, Pell-4 solution towers, and absolute logarithmic Weil heights (via `PaperLib.NumberTheory.Zsqrtd.PellUnitHeight` and `Mathlib.RingTheory.Polynomial.Chebyshev`), all verified under standard Lean axioms.

**Main declarations**

- `NumberTheory.DirichletLogLatticeRepInterop.realQuadratic_units_rank_eq_one`, `NumberTheory.DirichletLogLatticeRepInterop.realQuadratic_covolume_euclideanUnitLattice`, `NumberTheory.DirichletLogLatticeRepInterop.realQuadratic_regulator_eq_logFundUnit`: real quadratic unit rank, Euclidean unit lattice covolume $\sqrt{2} R_K$, regulator evaluation $R_K = \log w(\varepsilon)$, and Weil height identities $h(\varepsilon) = R_K / 2$.
- `NumberTheory.DirichletLogLatticeRepInterop.signedPellPoly_dicksonChebyshev_identity`: unification of `Pell.signedPellPoly 1 k`, `Polynomial.dickson 1 1 k`, and `Polynomial.Chebyshev.T` / `Polynomial.Chebyshev.C`, together with binomial, product-to-sum, composition, and Binet evaluation identities.
- `NumberTheory.DirichletLogLatticeRepInterop.pellFourUnit`, `NumberTheory.DirichletLogLatticeRepInterop.pellFourPowM`, `NumberTheory.DirichletLogLatticeRepInterop.pellFourPowN`, `NumberTheory.DirichletLogLatticeRepInterop.posPellFourSol_logHeight_linearGrowth`: power parameterization of positive $+4$ Pell solutions and exact linear growth of absolute logarithmic Weil height.
- Concrete worked bridges for $d = 5$ and $\mathbb{Q}(\sqrt{5})$ (`sqrtFive_*`) as well as explicit Pell-4 non-vacuity witnesses for $d = 5, 2, 3$.

**Literature-linked results**

- *theorem, close match* — Identities relating real quadratic Dirichlet regulators, Euclidean unit-lattice covolumes, Pell-4 fundamental solutions, and logarithmic heights. (62 declarations; Cohen 1993; Jacobson & Williams 2008)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Jacobson & Williams 2008](https://doi.org/10.1007/978-0-387-84923-2), *Solving the Pell Equation*


