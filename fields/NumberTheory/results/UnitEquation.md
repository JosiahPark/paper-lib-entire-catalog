# Unit Equation

Area `PaperLib.NumberTheory.UnitEquation` of DeepMind's PaperLib: 14 modules, 472 public theorems, 66 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `EvertseBound` | 6 | Evertse's Quantitative Bound for the Rational $S$-Unit Equation |
| `EvertseCell` | 8 | Evertse's Cell Cardinality Bound via Cube-Root Padé Approximation |
| `EvertsePade` | 37 | Explicit Hypergeometric Padé Approximants for `(1 - z)^{1/3}` |
| `ExceptionalUnit` | 100 | Exceptional Units, Anharmonic Symmetries, and Lenstra Unit Cliques |
| `ExpDiophantine` | 9 | Exponential Diophantine Finiteness from Evertse's Rational $S$-Unit Bound |
| `GeneralizedMason` | 12 | Generalized $k$-Term Wronskian Mason–Stothers Inequality |
| `MasonStothers` | 45 | Polynomial Mason--Stothers $S$-Unit Bounds, Laurent Rigidity, and Polynomial Fermat |
| `NConjecture/Conjectures` | 25 | The $n$-Conjecture, Strong $n$-Conjecture, and Ramaekers's Conjecture |
| `NConjecture/LowerBound` | 14 | Browkin and Brzeziński's Lower Bound for the $n$-Conjecture |
| `NConjecture/Quality` | 37 | Tuple Quality and Set Quality |
| `NConjecture/Subsum` | 33 | Subsum Conditions, Subsum Blocks, and Block Contraction |
| `RatSUnit` | 80 | Rational `S`-Unit Equations, Anharmonic Symmetries, Height Bounds, and Dyadic Classification |
| `SubsumPartition` | 56 | Multivariate Nondegenerate Subsum Decomposition and Ratio Equivalence |
| `WronskianDivisibility` | 10 | Hasse–Schmidt Wronskian Divisibility, Minor Invariance, and Polynomial GCD Extraction |

### Evertse's Quantitative Bound for the Rational $S$-Unit Equation

`PaperLib.NumberTheory.UnitEquation.EvertseBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitEquation/EvertseBound.lean) · 6 public theorems · 16 definitions · 1,481 lines

This module proves **Evertse's Theorem** (Evertse 1984, Theorem 1) for the two-term rational $S$-unit equation $x + y = 1$ over `ℚ` under standard Lean axioms, establishing both finiteness and the explicit uniform bound $$ |\{ (x, y) \in U_S \times U_S : x + y = 1 \}| \le 3 \cdot 7^{2 |S| + 3} $$ for every finite set `S : Finset ℕ`.

**Main declarations**

- `TauCeti.finite_ratSUnitAbcTripleSet`: finiteness of the reduced coprime integer $S$-unit `abc` triple set `TauCeti.ratSUnitAbcTripleSet S`
- `TauCeti.finite_ratSUnitSolutionSet`: finiteness of the rational $S$-unit solution set `TauCeti.ratSUnitSolutionSet S`
- `TauCeti.ncard_ratSUnitAbcTripleSet_le_evertse`: quantitative bound `(ratSUnitAbcTripleSet S).ncard ≤ 3 * 7 ^ (2 * S.card + 3)`
- `TauCeti.ncard_ratSUnitSolutionSet_le_evertse`: Evertse's quantitative bound `(ratSUnitSolutionSet S).ncard ≤ 3 * 7 ^ (2 * S.card + 3)` for every finite set `S : Finset ℕ`
- `TauCeti.ncard_ratSUnitSolutionSet_empty_le_evertse`, `TauCeti.ncard_ratSUnitSolutionSet_singleton_two_le_evertse`: small-`S` witnesses

**Sources**: [Evertse & Győry 2015](https://doi.org/10.1017/cbo9781316160749), *Unit Equations in Diophantine Number Theory*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Evertse 1984](https://doi.org/10.1007/bf01388644), *On equations in S-units and the Thue-Mahler equation*; [Beukers & Schlickewei 1996](https://doi.org/10.4064/aa-78-2-189-199), *The equation x + y = 1 in finitely generated groups*


### Evertse's Cell Cardinality Bound via Cube-Root Padé Approximation

`PaperLib.NumberTheory.UnitEquation.EvertseCell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitEquation/EvertseCell.lean) · 8 public theorems · 0 definitions · 1,373 lines

Proves the two-solution archimedean and `p`-adic Padé approximation bounds for `(1 - z_1)^{1/3} / (1 - z_2)^{1/3}`, the gap principle `c_1 ^ 5 ≤ 6 ^ 9 * c_2 ^ 3`, the Padé no-huge-gap theorem `c_2 < c_1 ^ 119` for `10 ^ 80 ≤ c_1`, and the resulting uniform bound of at most `21` large coprime solutions per simplex cell.

**Main declarations**

- `TauCeti.EvertseCell.product_formula_int_le`: finite-place product formula `1 ≤ |N| * ∏_{p ∈ T} |N|_p` for nonzero integers `N`
- `TauCeti.EvertseCell.abs_pow_mul_aeval_pade_le`: uniform integer bound for `q^m * P_m(x / q)` and `q^m * Q_m(x / q)`
- `TauCeti.EvertseCell.pade_approx_archimedean_two`, `TauCeti.EvertseCell.pade_approx_padic_two_of_ne_three`, `TauCeti.EvertseCell.pade_approx_padic_two_three`: two-solution archimedean and `p`-adic Padé bounds with `ξ ^ 3 = (1 - z_1) / (1 - z_2)`
- `TauCeti.EvertseCell.gap_principle_of_cell`: gap principle `c_1 ^ 5 ≤ 6 ^ 9 * c_2 ^ 3` between distinct solutions in the same cell
- `TauCeti.EvertseCell.no_huge_gap_of_cell`: Padé upper bound `c_2 < c_1 ^ 119` once `10 ^ 80 ≤ c_1`
- `TauCeti.EvertseCell.finite_and_ncard_le_of_gap_and_bound`: pure-combinatorial cardinality bound of at most `21` solutions per cell

**Sources**: [Evertse & Győry 2015](https://doi.org/10.1017/cbo9781316160749), *Unit Equations in Diophantine Number Theory*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Evertse 1984](https://doi.org/10.1007/bf01388644), *On equations in S-units and the Thue-Mahler equation*; [Beukers 1981](https://doi.org/10.1017/s0305004100058485), *Fractional parts of powers of rationals*


### Explicit Hypergeometric Padé Approximants for `(1 - z)^{1/3}`

`PaperLib.NumberTheory.UnitEquation.EvertsePade` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitEquation/EvertsePade.lean) · 37 public theorems · 8 definitions · 1,495 lines

Constructs explicit integer hypergeometric Padé approximants `padeP r, padeQ r ∈ ℤ[z]` of degree at most `r` for `(1 - z)^{1/3}`, proves exact order-`(2r + 1)` Padé vanishing and Wronskian nonvanishing, and derives sharp archimedean and `p`-adic approximation bounds (for both `p ≠ 3` and `p = 3`) via finite truncation polynomials without infinite `p`-adic series.

**Main declarations**

- `TauCeti.EvertsePade.ratChoose`, `TauCeti.EvertsePade.ratChoose_add`, `TauCeti.EvertsePade.exists_int_ratChoose_div_three`, `TauCeti.EvertsePade.padicNorm_ratChoose_third_le_one`, `TauCeti.EvertsePade.padicNorm_three_ratChoose_third_le`: rational binomial coefficients, Chu–Vandermonde, and `3`-adic / `p`-adic integrality
- `TauCeti.EvertsePade.padeP`, `TauCeti.EvertsePade.padeQ`, `TauCeti.EvertsePade.abs_coeff_padeP_le`, `TauCeti.EvertsePade.abs_coeff_padeQ_le`: explicit integer Padé polynomials of degree `≤ r` with `|coeff| ≤ 72^r`
- `TauCeti.EvertsePade.pade_wronskian_eq_monomial`, `TauCeti.EvertsePade.pade_wronskian_ne_zero`, `TauCeti.EvertsePade.exists_eval_linear_ne_zero`: monomial Wronskian and simultaneous nonvanishing of consecutive Padé linear forms
- `TauCeti.EvertsePade.pade_approx_archimedean`, `TauCeti.EvertsePade.pade_approx_padic_of_ne_three`, `TauCeti.EvertsePade.pade_approx_padic_three`: archimedean (`0 ≤ z ≤ 1/2`) and `p`-adic bounds

**Sources**: [Evertse & Győry 2015](https://doi.org/10.1017/cbo9781316160749), *Unit Equations in Diophantine Number Theory*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Evertse 1984](https://doi.org/10.1007/bf01388644), *On equations in S-units and the Thue-Mahler equation*; [Baker 1964](https://doi.org/10.1112/plms/s3-14.3.385), *Rational Approximations to Certain Algebraic Numbers*; [Beukers 1981](https://doi.org/10.1017/s0305004100058485), *Fractional parts of powers of rationals*


### Exceptional Units, Anharmonic Symmetries, and Lenstra Unit Cliques

`PaperLib.NumberTheory.UnitEquation.ExceptionalUnit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitEquation/ExceptionalUnit.lean) · 100 public theorems · 13 definitions · 1,015 lines

This module develops Trygve Nagell's exceptional units and Hendrik W. Lenstra Jr.'s unit-difference cliques over associative and commutative rings with identity, establishing their bridge to `TauCeti.IsNondegenerateSolution`, functoriality and direct-product decompositions, the $S_3$ anharmonic cross-ratio action on exceptional units, proper-ideal residue bounds and index-$2$ obstructions, and exact prime-power and Chinese-Remainder formulas over `ZMod`, following.

**Main declarations**

- `Ring.IsExceptionalUnit`, `Ring.exceptionalUnitSet`, `Units.IsExceptional`, `Units.exceptionalSet`, `Units.exceptionalEquivRing`, `Ring.isExceptionalUnit_iff_exists_units_add_eq_one`, `Ring.isNondegenerateSolution_of_units_add_eq_one`, `Ring.IsExceptionalClique`: exceptional units $E(R)$, $\mathcal{E}(R)$, `TauCeti.IsNondegenerateSolution` bridge, and unit-difference cliques.
- `Ring.IsExceptionalUnit.map`, `Ring.IsExceptionalClique.injOn_ringHom`, `Ring.exceptionalUnitProdEquiv`, `RingEquiv.exceptionalUnitEquiv`, `Units.exceptionalComplementEquiv`, `Units.exceptionalInvEquiv`, `Units.exceptionalCycleEquiv`, `Ring.natCard_exceptionalUnit_of_field`, `Ring.exceptionalUnitSet_int`: functoriality, product decomposition, anharmonic $S_3$ involutions and $3$-cycle, finite-field ($q - 2$) count, and $E(\mathbb{Z}) = \emptyset$.
- `Ring.cliqueNormalizeEquiv`, `Ring.IsExceptionalClique.normalize_mem_and_sdiff_subset`, `Ring.IsExceptionalClique.insert_zero_insert_one`, `Ring.exists_finset_card_ge_three_isExceptionalClique_iff`, `Ring.IsExceptionalClique.card_le_quotient`, `Ring.exceptionalUnitSet_eq_empty_of_card_quotient_eq_two`, `Ring.isExceptionalUnit_zmod_prime_pow_iff`, `Ring.natCard_exceptionalUnit_zmod_prime_pow`, `Ring.nonempty_exceptionalUnitSet_zmod_iff`, `Ring.exceptionalUnitSet_zmod_eq_empty_iff`: Lenstra normalization, proper-ideal residue bounds, and `ZMod` prime-power and parity formulas.
- `Ring.exists_isExceptionalUnit_and_not_zmod_five`, `Ring.exists_isExceptionalUnit_and_not_rat`, `Ring.exists_isExceptional_and_not_rat`, `Ring.isExceptionalClique_zero_one_half_rat`, `Ring.not_isExceptionalClique_zero_two_int`: concrete positive and negative witnesses on `ZMod 5`, `ℚ`, and `ℤ`.

**Sources**: [Evertse & Győry 2015](https://doi.org/10.1017/cbo9781316160749), *Unit Equations in Diophantine Number Theory*; [Smart 1998](https://doi.org/10.1017/cbo9781107359994), *The Algorithmic Resolution of Diophantine Equations*; [Nagell 1970](https://doi.org/10.1007/bf02589556), *Sur un type particulier d'unités algébriques*; [Lenstra 1976](https://doi.org/10.1007/bf01403131), *Euclidean number fields of large degree*; [Silverman 1995](https://doi.org/10.1080/10586458.1995.10504309), *Exceptional Units and Numbers of Small Mahler Measure*


### Exponential Diophantine Finiteness from Evertse's Rational $S$-Unit Bound

`PaperLib.NumberTheory.UnitEquation.ExpDiophantine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitEquation/ExpDiophantine.lean) · 9 public theorems · 0 definitions · 433 lines

This module applies Evertse's theorem for the two-term rational $S$-unit equation (`TauCeti.finite_ratSUnitSolutionSet` and `TauCeti.ncard_ratSUnitSolutionSet_le_evertse` in `PaperLib/NumberTheory/UnitEquation/EvertseBound.lean`) to two-base exponential Diophantine equations and small-difference inequalities over `ℕ`, `ℤ`, `ℚ`, and `ℝ`:

1. **Exact exponential equations (`d ^ m * u₁ - e ^ n * u₂ = v`)**: for `2 ≤ d`, `2 ≤ e`, `0 < u₁`, `0 < u₂`, and `v ≠ 0`, the solution set `{p : ℕ × ℕ | (d : ℤ) ^ p.1 * u₁ - (e : ℤ) ^ p.2 * u₂ = v}` injects into `TauCeti.ratSUnitSolutionSet S` where `S` is the union of prime factors of `d`, `e`, `u₁`, `u₂`, and `v.natAbs`, yielding both finiteness and Evertse's explicit cardinality bound `3 * 7 ^ (2 * S.card + 3)`.
2. **Bounded nonzero exponential differences**: clearing rational denominators reduces `|d ^ m * u₁ - e ^ n * u₂| ≤ c` with `d ^ m * u₁ ≠ e ^ n * u₂` (`u₁, u₂ : ℚ`, `0 < u₁, u₂`) to a finite union of exact equations with nonzero right-hand sides, hence finiteness.
3. **Multiplicative dependence and arithmetic-progression extraction**: any infinite set `I : Set (ℕ × ℕ)` on which `|d ^ m * u₁ - e ^ n * u₂| ≤ c` must contain infinitely many equalities `d ^ m * u₁ = e ^ n * u₂`, forcing coprime positive exponents `r, s` with `d ^ r = e ^ s` and an infinite arithmetic progression `(r * k + a, s * k + b) ∈ I`. Conversely, if no positive powers of `d` and `e` coincide, the full set `{p : ℕ × ℕ | |d ^ p.1 * u₁ - e ^ p.2 * u₂| ≤ c}` is finite.
4. **Concrete witnesses**: finiteness of the Catalan-type equation `2 ^ m - 3 ^ n = 1` and of `|2 ^ m - 3 ^ n| ≤ c`, contrasted with the infinite family `(3 * k, 2 * k)` solving `|4 ^ m - 8 ^ n| ≤ 1`.

**Main declarations**

- `NumberTheory.finite_setOf_mul_pow_sub_mul_pow_eq`: finiteness of solutions to `d ^ m * u₁ - e ^ n * u₂ = v` (`v ≠ 0`)
- `NumberTheory.ncard_setOf_mul_pow_sub_mul_pow_eq_le`: Evertse cardinality bound for `d ^ m * u₁ - e ^ n * u₂ = v` (`v ≠ 0`)
- `NumberTheory.finite_setOf_abs_mul_pow_sub_mul_pow_le_and_ne`: finiteness of nonzero differences `|d ^ m * u₁ - e ^ n * u₂| ≤ c` for rational coefficients `u₁, u₂ > 0`
- `NumberTheory.pow_eq_pow_iff_exists_mul`: classification of `d ^ l₁ = e ^ l₂` when `d ^ r = e ^ s` with `Nat.Coprime r s`
- `NumberTheory.exists_coprime_pow_eq_pow_and_arithProg_of_infinite_abs_sub_le`: extraction of coprime `d ^ r = e ^ s` and an infinite arithmetic progression inside any infinite bounded set
- `NumberTheory.finite_of_not_exists_pos_pow_eq_pow`: finiteness of `{p : ℕ × ℕ | |d ^ p.1 * u₁ - e ^ p.2 * u₂| ≤ c}` for multiplicatively independent bases `d, e`
- `NumberTheory.finite_catalan_two_pow_sub_three_pow_eq_one`, `NumberTheory.finite_two_pow_three_pow_abs_sub_le`, `NumberTheory.infinite_four_pow_eight_pow_eq`: concrete finiteness and multiplicative-dependence separation witnesses

**Sources**: [Shorey & Tijdeman 1986](https://doi.org/10.1017/cbo9780511566042), *Exponential Diophantine Equations*; [Evertse & Győry 2015](https://doi.org/10.1017/cbo9781316160749), *Unit Equations in Diophantine Number Theory*; [Evertse 1984](https://doi.org/10.1007/bf01388644), *On equations in S-units and the Thue-Mahler equation*; [Tijdeman 1976](https://doi.org/10.4064/aa-29-2-197-209), *On the equation of Catalan*; [Evertse, Győry, Stewart & Tijdeman 1988](https://doi.org/10.1017/cbo9780511897184.010), *S-unit equations and their applications*


### Generalized $k$-Term Wronskian Mason–Stothers Inequality

`PaperLib.NumberTheory.UnitEquation.GeneralizedMason` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitEquation/GeneralizedMason.lean) · 12 public theorems · 0 definitions · 806 lines

This module establishes the generalized $k$-term polynomial Mason–Stothers inequality over an arbitrary field via Hasse–Schmidt Wronskians, together with characteristic-zero rank and algebraically closed root-count specializations, recovery of the classical three-term bound, and sharpness witnesses. All results in this module are proved under standard Lean axioms:

1. **Generalized Mason–Stothers inequality** (`Polynomial.natDegree_add_choose_two_le_choose_two_mul_natDegree_radical`, `Polynomial.natDegree_add_choose_two_le_choose_two_mul_natDegree_radical_of_finrank`, `Polynomial.one_le_natDegree_radical_of_sum_eq_zero`, `Polynomial.natDegree_le_choose_two_mul_natDegree_radical_sub_one`): for setwise coprime polynomials `p₀ + ⋯ + p_{k-1} = 0` (`2 ≤ k`) spanning dimension `k - 1` in characteristic zero (or having nonvanishing `(k - 1) × (k - 1)` Hasse Wronskian in arbitrary characteristic), `(p i).natDegree + (k - 1).choose 2 ≤ (k - 1).choose 2 * (radical (∏ j, p j)).natDegree`, and in subtraction form `(p i).natDegree ≤ (k - 1).choose 2 * ((radical (∏ j, p j)).natDegree - 1)` unconditionally in `k : ℕ`.
2. **Algebraically closed root-count form and three-term specialization** (`Polynomial.ideal_span_eq_top_iff_not_exists_isRoot`, `Polynomial.natDegree_radical_eq_natCard_isRoot`, `Polynomial.natDegree_le_choose_two_mul_natCard_isRoot_sub_one`, `Polynomial.natDegree_add_one_le_natDegree_radical_of_three_terms`): over algebraically closed fields, setwise coprimality agrees with having no common root and `(radical f).natDegree` equals `Nat.card {a : K // f.IsRoot a}`; in characteristic zero, `k = 3` recovers the classical three-term Mason–Stothers degree bound under setwise coprimality.
3. **Four-term equality and hypothesis sharpness** (`Polynomial.exists_generalizedMason_four_term_eq_rat`, `Polynomial.exists_not_generalizedMason_of_not_coprime`, `Polynomial.exists_not_generalizedMason_of_charP`, `Polynomial.exists_not_generalizedMason_of_finrank_lt`): a sharp `k = 4` equality witness over `ℚ[X]`, together with counterexamples demonstrating the necessity of setwise coprimality, characteristic zero (in characteristic `5`), and span dimension `k - 1` (at `k = 4` over `ℚ[X]`).

**Main declarations**

- `Polynomial.natDegree_add_choose_two_le_choose_two_mul_natDegree_radical`
- `Polynomial.natDegree_add_choose_two_le_choose_two_mul_natDegree_radical_of_finrank`
- `Polynomial.one_le_natDegree_radical_of_sum_eq_zero`
- `Polynomial.natDegree_le_choose_two_mul_natDegree_radical_sub_one`
- `Polynomial.ideal_span_eq_top_iff_not_exists_isRoot`
- `Polynomial.natDegree_radical_eq_natCard_isRoot`
- `Polynomial.natDegree_le_choose_two_mul_natCard_isRoot_sub_one`
- `Polynomial.natDegree_add_one_le_natDegree_radical_of_three_terms`
- `Polynomial.exists_generalizedMason_four_term_eq_rat`
- `Polynomial.exists_not_generalizedMason_of_not_coprime`
- `Polynomial.exists_not_generalizedMason_of_charP`
- `Polynomial.exists_not_generalizedMason_of_finrank_lt`

**Sources**: [Mason 1984](https://doi.org/10.1017/cbo9780511752490), *Diophantine Equations over Function Fields*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Brownawell & Masser 1986](https://doi.org/10.1017/s0305004100066184), *Vanishing sums in function fields*; [Voloch 1985](https://doi.org/10.1007/bf02584799), *Diagonal equations over function fields*


### Polynomial Mason--Stothers $S$-Unit Bounds, Laurent Rigidity, and Polynomial Fermat

`PaperLib.NumberTheory.UnitEquation.MasonStothers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitEquation/MasonStothers.lean) · 45 public theorems · 1 definitions · 779 lines

This module develops polynomial $S$-supported elements, Mason--Stothers degree bounds for polynomial $S$-unit triples, constant rigidity of exceptional units in univariate Laurent polynomial rings, and the generalized polynomial Fermat--Catalan theorem and Fermat's Last Theorem in $k[X]$ via Frobenius contraction descent, following:

1. **Polynomial $S$-supported elements (`Polynomial.IsSSupported`)**: over an arbitrary field $k$ and finite set $S \subseteq k[X]$, a polynomial $f \in k[X]$ is $S$-supported if $f \neq 0$ and every normalized irreducible factor of $f$ lies in $S$ (equivalently, `primeFactors f ⊆ S` or every monic irreducible divisor of $f$ belongs to $S$). We establish closure under multiplication, powers, nonzero scalar multiplication, and enlarging $S$, characterize constant and $\emptyset$-supported polynomials, and prove radical divisibility `radical f ∣ ∏ P ∈ S, P` and the degree bound `(radical f).natDegree ≤ ∑ P ∈ S, P.natDegree` whenever `∀ P ∈ S, P ≠ 0` (and in particular when `∀ P ∈ S, P.Monic ∧ Irreducible P`).
2. **Mason--Stothers polynomial $S$-unit degree bounds and Laurent unit rigidity**: for coprime $S$-supported polynomials $a, b, c \in k[X]$ with $a + b + c = 0$ and non-vanishing derivative triple $(a', b', c') \neq (0, 0, 0)$ (or positive maximum degree when $\mathrm{char}(k) = 0$), $S$ is nonempty and $\max(\deg a, \deg b, \deg c) + 1 \le \deg \mathrm{rad}(a b c) \le \sum_{P \in S} \deg P$. In the Laurent polynomial ring $R[T; T^{-1}]$ over any commutative ring $R$ without zero divisors, an element $u$ satisfies `IsUnit u ∧ IsUnit (1 - u)` if and only if $u = C(r)$ for an exceptional unit $r \in R$, specializing over any field $k$ to constants $r \in k \setminus \{0, 1\}$ and rigidifying all unit solutions $(u, v) \in k[T; T^{-1}]^\times \times k[T; T^{-1}]^\times$ of $u + v = 1$.
3. **Polynomial Fermat--Catalan inequality, Frobenius descent, and Fermat's Last Theorem in $k[X]$**: for coprime nonzero polynomials $a, b, c \in k[X]$ satisfying $u_1 a^p + u_2 b^q + u_3 c^r = 0$ with $p, q, r \ge 1$ and $u_1, u_2, u_3 \in k^\times$, non-zero power derivatives force $\max(p \deg a, q \deg b, r \deg c) + 1 \le \deg a + \deg b + \deg c$ and $p q r < q r + p r + p q$ (i.e., $1 < 1/p + 1/q + 1/r$ in $\mathbb{Q}$). When $(p : k), (q : k), (r : k) \neq 0$ and $q r + p r + p q \le p q r$, Frobenius contraction descent forces $\deg a = \deg b = \deg c = 0$, yielding Fermat's Last Theorem in $k[X]$ for $n \ge 3$ with $(n : k) \neq 0$, complemented by sharpness witnesses at $n = 2$ and in prime characteristic $\ell \ge 3$, as well as concrete non-vacuity and non-tautology witnesses over $\mathbb{Q}[X]$ and $\mathbb{Q}[T; T^{-1}]$.

**Main declarations**

- `Polynomial.IsSSupported`, `Polynomial.isSSupported_def`, `Polynomial.isSSupported_iff`, `Polynomial.isSSupported_iff_primeFactors_subset`, `Polynomial.isSSupported_iff_monic_irreducible_dvd`: polynomial $S$-support predicate and factorization characterizations.
- `Polynomial.IsSSupported.ne_zero`, `Polynomial.IsSSupported.primeFactors_subset`, `Polynomial.IsSSupported.mono`, `Polynomial.IsSSupported.of_isUnit`, `Polynomial.isSSupported_one`, `Polynomial.not_isSSupported_zero`, `Polynomial.IsSSupported.mul`, `Polynomial.IsSSupported.pow`, `Polynomial.IsSSupported.C_mul`, `Polynomial.isSSupported_neg_iff`, `Polynomial.isSSupported_C_iff`, `Polynomial.isSSupported_of_mem`, `Polynomial.isSSupported_empty_iff`, `Polynomial.isSSupported_empty_iff_isUnit`, `Polynomial.IsSSupported.radical_dvd_prod`, `Polynomial.IsSSupported.natDegree_radical_le_sum_natDegree`, `Polynomial.IsSSupported.natDegree_radical_le_sum_natDegree_of_monic_irreducible`: algebraic closure rules, empty-support characterizations, and radical divisibility/degree bounds.
- `Polynomial.max_natDegree_add_one_le_natDegree_radical_of_isSSupported`, `Polynomial.natDegree_radical_mul_le_sum_natDegree_of_isSSupported`, `Polynomial.max_natDegree_add_one_le_sum_natDegree_of_isSSupported`, `Polynomial.nonempty_of_isSSupported_add_eq_zero`, `Polynomial.max_natDegree_add_one_le_sum_natDegree_of_isSSupported_monic_irreducible`, `Polynomial.nonempty_and_max_natDegree_add_one_le_sum_of_charZero`, `Polynomial.nonempty_and_max_natDegree_add_one_le_sum_of_charZero_monic_irreducible`: Mason--Stothers $S$-unit degree bounds and characteristic-zero corollaries.
- `LaurentPolynomial.isExceptionalUnit_iff`, `LaurentPolynomial.exceptionalUnitSet_eq_image_C`, `LaurentPolynomial.isExceptionalUnit_iff_of_field`, `LaurentPolynomial.exceptionalUnitSet_field`, `LaurentPolynomial.isUnit_and_isUnit_one_sub_iff`, `LaurentPolynomial.isUnit_and_isUnit_one_sub_iff_of_field`, `LaurentPolynomial.units_add_eq_one_iff`: constant rigidity of exceptional units (`E(R[T; T⁻¹])` and `E(k[T; T⁻¹])`) and two-term unit equations in $R[T; T^{-1}]$ and $k[T; T^{-1}]$.
- `Polynomial.max_mul_natDegree_add_one_le_of_pow_sum_eq_zero`, `Polynomial.mul_lt_add_of_pow_sum_eq_zero`, `Polynomial.one_lt_inv_add_inv_add_inv_of_pow_sum_eq_zero`: separable polynomial Fermat--Catalan degree and exponent inequalities complementing Mathlib's `Polynomial.flt_catalan`.
- `Polynomial.natDegree_eq_zero_of_pow_add_pow_add_pow_eq_zero`, `Polynomial.natDegree_eq_zero_of_pow_add_pow_eq_pow_charZero`, `Polynomial.sq_add_sq_eq_sq_pythagorean_witness`, `Polynomial.pow_char_add_pow_char_eq_one_witness`: homogeneous and characteristic-zero specializations of Mathlib's `Polynomial.flt_catalan` and `Polynomial.flt`, together with sharpness witnesses for $n = 2$ and $n = \mathrm{char}(k)$.

**Sources**: [Evertse & Győry 2015](https://doi.org/10.1017/cbo9781316160749), *Unit Equations in Diophantine Number Theory*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Mason 1984](https://doi.org/10.1017/cbo9780511752490), *Diophantine Equations over Function Fields*; [Stothers 1981](https://doi.org/10.1093/qmath/32.3.349), *Polynomial identities and Hauptmoduln*; [Snyder 2000](https://doi.org/10.1007/s000170050074), *An Alternate Proof of Mason's Theorem*


### The $n$-Conjecture, Strong $n$-Conjecture, and Ramaekers's Conjecture

`PaperLib.NumberTheory.UnitEquation.NConjecture.Conjectures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitEquation/NConjecture/Conjectures.lean) · 25 public theorems · 7 definitions · 551 lines

Flags: states conjecture(s)

This module formulates the admissible zero-sum integer tuple families and open quality conjectures generalizing the Masser–Oesterlé $abc$-conjecture to arbitrary arities $n \in \mathbb{N}$:

1. **Admissible tuple sets and conjecture statements**:
- Browkin and Brzeziński's (1994) globally coprime subsum-admissible set $A(n)$ (`DiophantineQuality.nConjectureTuples`) and the $n$-conjecture $\mathrm{quality}(A(n)) = 2n - 5$ (`DiophantineQuality.NConjecture`).
- Browkin's (2000) pairwise-coprime zero-sum set $B(n)$ (`DiophantineQuality.strongNConjectureTuples`) and the strong $n$-conjecture $\mathrm{quality}(B(n)) < \infty$ (`DiophantineQuality.StrongNConjecture`).
- Ramaekers's (2009) pairwise-coprime subsum-admissible set $R(n)$ (`DiophantineQuality.ramaekersTuples`), Ramaekers's conjecture $\mathrm{quality}(R(n)) = 1$ (`DiophantineQuality.RamaekersConjecture`), and Hölzl, Kleine, and Stephan's (2025) factor-free strongly subsum-admissible set $U(F, n)$ (`DiophantineQuality.factorFreeTuples`).
2. **Inclusion and quality hierarchy**: the inclusions $U(F, n) \subseteq R(n) \subseteq B(n)$ for all $n \in \mathbb{N}$ and $R(n) \subseteq A(n)$ for all $n \ge 2$ (with sharpness witnesses at $n = 0$ and $n = 1$), together with the induced inequalities on set quality.
3. **Coincidence at $n = 3$ and equivalence with `TauCeti.AbcConjecture`**: at $n = 3$ one has $A(3) = R(3)$ and $\mathrm{quality}(B(3)) = \mathrm{quality}(A(3))$, and the upper bound $\mathrm{quality}(A(3)) \le 1$ is equivalent to the Masser–Oesterlé $abc$-conjecture (`DiophantineQuality.quality_nConjectureTuples_three_le_one_iff_abcConjecture`), yielding conditional equivalences for `NConjecture 3` and `RamaekersConjecture 3` given $1 \le \mathrm{quality}(A(3))$.

**Main declarations**

- `DiophantineQuality.nConjectureTuples`, `DiophantineQuality.NConjecture`, `DiophantineQuality.strongNConjectureTuples`, `DiophantineQuality.StrongNConjecture`, `DiophantineQuality.ramaekersTuples`, `DiophantineQuality.RamaekersConjecture`, `DiophantineQuality.factorFreeTuples`, `DiophantineQuality.factorFreeTuples_anti`: admissible zero-sum tuple sets and conjecture predicates across arity $n$.
- `DiophantineQuality.factorFreeTuples_subset_ramaekersTuples`, `DiophantineQuality.ramaekersTuples_subset_strongNConjectureTuples`, `DiophantineQuality.ramaekersTuples_subset_nConjectureTuples`, `DiophantineQuality.quality_factorFreeTuples_le_ramaekersTuples`, `DiophantineQuality.quality_ramaekersTuples_le_strongNConjectureTuples`, `DiophantineQuality.quality_ramaekersTuples_le_nConjectureTuples`, `DiophantineQuality.not_ramaekersTuples_subset_nConjectureTuples_zero`, `DiophantineQuality.not_ramaekersTuples_subset_nConjectureTuples_one`: inclusion hierarchy, quality monotonicity bounds, and low-arity sharpness counterexamples.
- `DiophantineQuality.nConjectureTuples_three_eq_ramaekersTuples`, `DiophantineQuality.quality_strongNConjectureTuples_three`, `DiophantineQuality.quality_nConjectureTuples_three_le_one_iff_abcConjecture`, `DiophantineQuality.nConjecture_three_iff_abcConjecture_of_one_le`, `DiophantineQuality.ramaekersConjecture_three_iff_abcConjecture_of_one_le`: coincidence of the three formulations at $n = 3$ and equivalence with `TauCeti.AbcConjecture`.

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Evertse & Győry 2015](https://doi.org/10.1017/cbo9781316160749), *Unit Equations in Diophantine Number Theory*; [Browkin & Brzeziński 1994](https://doi.org/10.2307/2153551), *Some Remarks on the abc-Conjecture*; [Browkin 2000](https://doi.org/10.1007/978-3-0348-7023-8_5), *The abc-conjecture*; [Hölzl, Kleine & Stephan 2025](https://doi.org/10.1017/s1446788725000084), *Improved lower bounds for strong n-conjectures*


### Browkin and Brzeziński's Lower Bound for the $n$-Conjecture

`PaperLib.NumberTheory.UnitEquation.NConjecture.LowerBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitEquation/NConjecture/LowerBound.lean) · 14 public theorems · 2 definitions · 426 lines

This module establishes Browkin and Brzeziński's unconditional lower bound $\mathrm{quality}(A(n)) \ge 2n - 5$ for every arity $n \ge 3$ (together with $\mathrm{quality}(A(n)) = 0$ for $n < 3$) and deduces the unconditional equivalence of both `DiophantineQuality.NConjecture 3` and `DiophantineQuality.RamaekersConjecture 3` with `TauCeti.AbcConjecture`:

1. **Girard–Waring recurrence polynomials**: the polynomial sequence $(P_k)_{k \ge 0}$ in $\mathbb{Z}[u]$ defined by $P_0(u) = 2$, $P_1(u) = 1$, and $P_{k+2}(u) = P_{k+1}(u) + u P_k(u)$ (`DiophantineQuality.girardWaringPoly`), satisfying the polynomial identity $P_k(x(x - 1)) = x^k + (-1)^k (x - 1)^k$, degree $\deg P_k = \lfloor k / 2 \rfloor$, strictly positive coefficients $c_{k, j} \ge 1$ for $0 \le j \le \lfloor k / 2 \rfloor$, and unit constant term $P_k(0) = c_{k, 0} = 1$ for $k \ge 1$.
2. **Browkin–Brzeziński lower bound**: specializing the odd-index identity $x^{2m+1} - (x - 1)^{2m+1} = \sum_{j=0}^m c_{2m+1, j} x^j (x - 1)^j$ at $x_k = 2^{k+2}$ yields an infinite family of globally coprime nondegenerate zero-sum $(m + 3)$-tuples whose maximum absolute value is $x_k^{2m+1}$ while the product radical is $O(x_k)$, proving $\mathrm{quality}(A(n)) \ge 2n - 5$ for all $n \ge 3$ (`DiophantineQuality.quality_nConjectureTuples_ge`).
3. **Unconditional equivalence at $n = 3$**: combining $\mathrm{quality}(A(3)) \ge 1$ with `DiophantineQuality.nConjecture_three_iff_abcConjecture_of_one_le` and `DiophantineQuality.ramaekersConjecture_three_iff_abcConjecture_of_one_le` shows that both `DiophantineQuality.NConjecture 3` and `DiophantineQuality.RamaekersConjecture 3` are unconditionally equivalent to `TauCeti.AbcConjecture`.

**Main declarations**

- `DiophantineQuality.girardWaringPoly`, `DiophantineQuality.girardWaringPoly_comp_mul_sub_one`, `DiophantineQuality.girardWaringPoly_eval_mul_sub_one`, `DiophantineQuality.one_le_coeff_girardWaringPoly`, `DiophantineQuality.coeff_girardWaringPoly_eq_zero`, `DiophantineQuality.natDegree_girardWaringPoly`, `DiophantineQuality.coeff_girardWaringPoly_zero`, `DiophantineQuality.girardWaringPoly_eval_zero`: Girard–Waring recurrence polynomials in $\mathbb{Z}[u]$ and their identity, degree, and coefficient positivity properties.
- `DiophantineQuality.quality_nConjectureTuples_eq_zero_of_lt_three`, `DiophantineQuality.quality_nConjectureTuples_ge`: vanishing of $\mathrm{quality}(A(n))$ for $n < 3$ and Browkin and Brzeziński's unconditional lower bound $\mathrm{quality}(A(n)) \ge 2n - 5$ for $n \ge 3$.
- `DiophantineQuality.nConjecture_three_iff_abcConjecture`, `DiophantineQuality.ramaekersConjecture_three_iff_abcConjecture`: unconditional equivalences of the $3$-conjecture and Ramaekers's conjecture at $n = 3$ with `TauCeti.AbcConjecture`.

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Evertse & Győry 2015](https://doi.org/10.1017/cbo9781316160749), *Unit Equations in Diophantine Number Theory*; [Browkin & Brzeziński 1994](https://doi.org/10.2307/2153551), *Some Remarks on the abc-Conjecture*; [Browkin 2000](https://doi.org/10.1007/978-3-0348-7023-8_5), *The abc-conjecture*


### Tuple Quality and Set Quality

`PaperLib.NumberTheory.UnitEquation.NConjecture.Quality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitEquation/NConjecture/Quality.lean) · 37 public theorems · 3 definitions · 467 lines

Flags: 2 formalization caveats

This module develops the arithmetic quality invariants underlying higher-arity generalizations of the Masser–Oesterlé $abc$-conjecture over $\mathbb{Z}^n$:

1. **Integer radical bounds**: power invariance, absolute-value upper bound, submultiplicativity on products and finite products, and multiplicativity on coprime integers for `UniqueFactorizationMonoid.radical` on $\mathbb{Z}$ (`Int.radical_pow_eq`, `Int.radical_le_natAbs`, `Int.radical_mul_le`, `Int.radical_prod_le`, `Int.radical_mul_of_isCoprime`).
2. **Maximum absolute value and tuple quality**: the supremum $M(a) = \max_i |a_i|$ of coordinate magnitudes (`DiophantineQuality.maxAbs`) and the extended-real logarithmic ratio $q(a) = \log M(a) / \log \mathrm{rad}(\prod_i a_i) \in [0, \infty]$ (`DiophantineQuality.tupleQuality`), together with its vanishing locus $|\prod_i a_i| \le 1$, finiteness, positivity characterization, and invariance under coordinate permutations and sign changes.
3. **Set quality and cofinite limit superior**: the set quality $\mathrm{quality}(A) = \inf \{q \in [0, \infty] : \{a \in A : q(a) > q\} \text{ is finite}\}$ (`DiophantineQuality.quality`), restriction invariance to tuples with $|\prod_i a_i| > 1$, monotonicity, finite-union max law, vanishing on finite sets, and equality with the limit superior along the cofinite filter (`DiophantineQuality.quality_eq_limsup_cofinite`) and along bijective enumerations (`DiophantineQuality.quality_eq_limsup_atTop_of_equiv`).
4. **Asymptotic polynomial-degree sequence criterion**: lower-bounding $\mathrm{quality}(A) \ge c/d$ from a sequence of tuples in $A$ whose maximum absolute value grows at least like $x_k^c$ while the product radical grows at most like $C x_k^d$ as $x_k \to +\infty$ (`DiophantineQuality.div_le_quality_of_seq_bound`).

**Main declarations**

- `Int.radical_pow_eq`, `Int.radical_le_natAbs`, `Int.radical_mul_le`, `Int.radical_prod_le`, `Int.radical_mul_of_isCoprime`: power invariance, magnitude bound, submultiplicativity, and coprime multiplicativity of the radical on $\mathbb{Z}$.
- `DiophantineQuality.maxAbs`, `DiophantineQuality.natAbs_le_maxAbs`, `DiophantineQuality.maxAbs_le_iff`, `DiophantineQuality.exists_natAbs_eq_maxAbs`, `DiophantineQuality.maxAbs_comp_equiv`, `DiophantineQuality.maxAbs_sign_mul`: maximum coordinate absolute value on $\mathbb{Z}^n$ and its order and symmetry properties.
- `DiophantineQuality.tupleQuality`, `DiophantineQuality.tupleQuality_lt_top`, `DiophantineQuality.tupleQuality_pos_iff`, `DiophantineQuality.tupleQuality_eq_zero_iff`, `DiophantineQuality.tupleQuality_comp_equiv`, `DiophantineQuality.tupleQuality_sign_mul`: tuple quality in $[0, \infty]$ and its basic properties.
- `DiophantineQuality.quality`, `DiophantineQuality.quality_restrict_one_lt_prod_natAbs`, `DiophantineQuality.quality_mono`, `DiophantineQuality.quality_union`, `DiophantineQuality.quality_eq_zero_of_finite`, `DiophantineQuality.quality_eq_limsup_cofinite`, `DiophantineQuality.quality_eq_limsup_atTop_of_equiv`: set quality of subsets $A \subseteq \mathbb{Z}^n$ and its cofinite limit superior characterizations.
- `DiophantineQuality.div_le_quality_of_seq_bound`: asymptotic polynomial-degree sequence criterion establishing $\mathrm{quality}(A) \ge c / d$.

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Evertse & Győry 2015](https://doi.org/10.1017/cbo9781316160749), *Unit Equations in Diophantine Number Theory*; [Browkin & Brzeziński 1994](https://doi.org/10.2307/2153551), *Some Remarks on the abc-Conjecture*; [Browkin 2000](https://doi.org/10.1007/978-3-0348-7023-8_5), *The abc-conjecture*


### Subsum Conditions, Subsum Blocks, and Block Contraction

`PaperLib.NumberTheory.UnitEquation.NConjecture.Subsum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitEquation/NConjecture/Subsum.lean) · 33 public theorems · 5 definitions · 563 lines

This module develops the combinatorial nondegeneracy conditions governing higher-arity variants of the Masser–Oesterlé $abc$-conjecture for integer $n$-tuples $a = (a_1, \dots, a_n) \in \mathbb{Z}^n$: the classical subsum condition (`DiophantineQuality.SSC`), pairwise coprimality (`DiophantineQuality.PairwiseCoprime`), and Hölzl, Kleine, and Stephan's $\{-1, 0, 1\}$-weighted subsum blocks (`DiophantineQuality.IsSubsumBlock`) and strong subsum condition (`DiophantineQuality.StrongSSC`), together with subsum-block contraction (`DiophantineQuality.tupReduce`) and magnitude dominance criteria.

**Main declarations**

- `DiophantineQuality.SSC`, `DiophantineQuality.ssc_def`, `DiophantineQuality.ssc_iff_eq_empty_or_eq_univ`, `DiophantineQuality.sum_eq_zero_and_ssc_iff_isNondegenerateHomogeneousSolution`, `DiophantineQuality.SSC.entry_ne_zero`, `DiophantineQuality.ssc_neg_iff`, `DiophantineQuality.ssc_comp_equiv_iff`: the subsum condition (no nonempty proper coordinate subset sums to zero), its equivalence on zero-sum tuples with `TauCeti.IsNondegenerateHomogeneousSolution`, entry nonvanishing for $n \ge 2$, and invariance under negation and coordinate permutations.
- `DiophantineQuality.ssc_of_unique_pos`, `DiophantineQuality.ssc_of_unique_neg`: zero-sum tuples with a unique strictly positive (or unique strictly negative) coordinate have arity $n \ge 2$ and satisfy `DiophantineQuality.SSC`.
- `DiophantineQuality.PairwiseCoprime`, `DiophantineQuality.pairwiseCoprime_def`, `DiophantineQuality.pairwiseCoprime_neg_iff`, `DiophantineQuality.pairwiseCoprime_comp_equiv_iff`: pairwise coprimality of tuple coordinates and its negation and permutation invariance.
- `DiophantineQuality.IsSubsumBlock`, `DiophantineQuality.isSubsumBlock_def`, `DiophantineQuality.StrongSSC`, `DiophantineQuality.strongSSC_def`, `DiophantineQuality.strongSSC_iff`, `DiophantineQuality.StrongSSC.ssc`, `DiophantineQuality.strongSSC_pair_neg`: subsum blocks under $\{-1, 0, 1\}$-weighted zero-sum relations, the strong subsum condition, its implication to `DiophantineQuality.SSC`, and strictness witnesses `DiophantineQuality.ssc_and_not_strongSSC_triple` and `DiophantineQuality.ssc_and_not_strongSSC_quintuple`.
- `DiophantineQuality.tupReduce`, `DiophantineQuality.sum_tupReduce`, `DiophantineQuality.strongSSC_tupReduce`, `DiophantineQuality.strongSSC_addCases_of_isSubsumBlock`: contraction of an integer tuple along a subsum block and lifting of `DiophantineQuality.StrongSSC` from the contracted tuple.
- `DiophantineQuality.IsSubsumBlock.of_sum_natAbs_lt`, `DiophantineQuality.IsSubsumBlock.pair_of_sum_natAbs_lt`: magnitude dominance criteria certifying tail subsum blocks on concatenated tuples.

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Evertse & Győry 2015](https://doi.org/10.1017/cbo9781316160749), *Unit Equations in Diophantine Number Theory*; [Browkin & Brzeziński 1994](https://doi.org/10.2307/2153551), *Some Remarks on the abc-Conjecture*; [Hölzl, Kleine & Stephan 2025](https://doi.org/10.1017/s1446788725000084), *Improved lower bounds for strong n-conjectures*


### Rational `S`-Unit Equations, Anharmonic Symmetries, Height Bounds, and Dyadic Classification

`PaperLib.NumberTheory.UnitEquation.RatSUnit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitEquation/RatSUnit.lean) · 80 public theorems · 6 definitions · 928 lines

Let `S : Finset ℕ` be a finite set of natural numbers and let `U_S` denote the rational `S`-unit subgroup `Set.unit {v : HeightOneSpectrum (𝓞 ℚ) | (Rat.HeightOneSpectrum.primesEquiv v : ℕ) ∈ S} ℚ` of `ℚˣ`. Building on `TauCeti.bijOn_num_num_den_of_add_eq_one` and `TauCeti.IsNondegenerateSolution`, this module develops the structural, height-theoretic, and small-support classification theory of the two-term rational `S`-unit equation `x + y = 1` following:

- **Solution set and coprime `abc` triple equivalence**: `TauCeti.ratSUnitSolutionSet S` packages solutions `(x, y) ∈ U_S × U_S` of `(x : ℚ) + y = 1`, proves nondegeneracy in two unknowns (`TauCeti.isNondegenerateSolution_of_mem_ratSUnitSolutionSet`), defines the reduced coprime integer `abc` triple set `TauCeti.ratSUnitAbcTripleSet S`, proves pairwise coprimality of `(u, v, w)`, and constructs the explicit choice-free equivalence `TauCeti.ratSUnitSolutionEquivAbcTriple S : ratSUnitSolutionSet S ≃ ratSUnitAbcTripleSet S`.
- **Anharmonic `S_3` symmetries**: the coordinate swap involution `TauCeti.ratSUnitSwapEquiv S` (`(x, y) ↦ (y, x)`) and inversion involution `TauCeti.ratSUnitInvEquiv S` (`(x, y) ↦ (x⁻¹, -y * x⁻¹)`), their induced permutations on coprime `abc` triples (`(v, u, w)` and `(|u'|, |v'|, w') = (w, |v|, |u|)`), their order-`3` composite `TauCeti.ratSUnitCycleEquiv S`, and the braid relation `τ ∘ ι ∘ τ = ι ∘ τ ∘ ι`.
- **Multiplicative Weil heights and simplex normalization**: exact formulas for `Height.mulHeight₁` of both coordinates in terms of `(u, v, w)`, invariance of `max (H x) (H y) = max (max |u| |v|) w` under the anharmonic group action, the two-sided height comparison `max (H x) (H y) ≤ 2 * min (H x) (H y)`, and normalization of every solution into `0 < x' ≤ 1 / 2 ≤ y' < 1` along its six-element anharmonic orbit.
- **Exact classifications for `S = ∅`, `S = {2}`, and `{2, 3}` separation**: emptiness for `S = ∅`, characterization of `{2}`-factored numbers as powers of `2`, complete enumeration of the three dyadic coprime triples `{(1, 1, 2), (2, -1, 1), (-1, 2, 1)}` and three dyadic solutions `{(1 / 2, 1 / 2), (2, -1), (-1, 2)}` of cardinality `3`, and explicit `{2, 3}` solutions `(1 / 9, 8 / 9)`, `(1 / 4, 3 / 4)`, and `(1 / 3, 2 / 3)` witnessing `ratSUnitSolutionSet {2} ⊂ ratSUnitSolutionSet {2, 3}`.

**Main declarations**

- `TauCeti.ratSUnitSolutionSet`, `TauCeti.ratSUnitAbcTripleSet`, `TauCeti.ratSUnitSolutionEquivAbcTriple`, `TauCeti.isNondegenerateSolution_of_mem_ratSUnitSolutionSet`: rational `S`-unit solution set, coprime `abc` triple set, explicit equivalence, and two-term nondegeneracy
- `TauCeti.ratSUnitSwapEquiv`, `TauCeti.ratSUnitInvEquiv`, `TauCeti.ratSUnitCycleEquiv`, `TauCeti.ratSUnitCycleEquiv_iterate_three`, `TauCeti.ratSUnitSwapEquiv_inv_swap`, `TauCeti.ratSUnitSolutionEquivAbcTriple_swap`, `TauCeti.abs_ratSUnitSolutionEquivAbcTriple_inv`: anharmonic `S_3` involutions, `3`-cycle, braid relation, and induced permutations on `(u, v, w)`
- `TauCeti.mulHeight₁_fst_and_snd_of_mem_ratSUnitSolutionSet`, `TauCeti.mulHeight₁_snd_of_mem_ratSUnitSolutionSet`, `TauCeti.max_mulHeight₁_of_mem_ratSUnitSolutionSet`, `TauCeti.max_mulHeight₁_ratSUnitSwapEquiv`, `TauCeti.max_mulHeight₁_ratSUnitInvEquiv`, `TauCeti.max_mulHeight₁_le_two_mul_min_of_mem_ratSUnitSolutionSet`, `TauCeti.exists_mem_orbit_simplex_of_ratSUnitSolutionSet`: multiplicative Weil height formulas, `S_3`-invariance, factor-of-`2` height comparison, and simplex orbit normalization
- `TauCeti.ratSUnitAbcTripleSet_empty`, `TauCeti.ratSUnitSolutionSet_empty`, `TauCeti.mem_factoredNumbers_singleton_two_iff`, `TauCeti.ratSUnitAbcTripleSet_singleton_two`, `TauCeti.ratSUnitSolutionSet_singleton_two`, `TauCeti.card_ratSUnitAbcTripleSet_singleton_two`, `TauCeti.card_ratSUnitSolutionSet_singleton_two`, `TauCeti.ratSUnitSolutionSet_singleton_two_ssubset_two_three`: complete classifications for `S = ∅` and `S = {2}` and strict `{2} ⊂ {2, 3}` separation witnesses

**Sources**: [Evertse & Győry 2015](https://doi.org/10.1017/cbo9781316160749), *Unit Equations in Diophantine Number Theory*; [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry: An Introduction*; [Evertse 1984](https://doi.org/10.1007/bf01388644), *On equations in S-units and the Thue-Mahler equation*; [Evertse, Győry, Stewart & Tijdeman 1988](https://doi.org/10.1017/cbo9780511897184.010), *S-unit equations and their applications*; [Beukers & Schlickewei 1996](https://doi.org/10.4064/aa-78-2-189-199), *The equation x + y = 1 in finitely generated groups*


### Multivariate Nondegenerate Subsum Decomposition and Ratio Equivalence

`PaperLib.NumberTheory.UnitEquation.SubsumPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitEquation/SubsumPartition.lean) · 56 public theorems · 5 definitions · 984 lines

This module extends `TauCeti.NumberTheory.UnitEquation.Nondegenerate` with the partition theory of vanishing subsums, arity-by-arity finiteness equivalences between inhomogeneous solutions and homogeneous coordinate ratios, unknown-merging cross-ratio finiteness, and the positive characteristic Frobenius obstruction in rational function fields, following:

- Reindexing equivalences (`TauCeti.isNondegenerateSolution_comp_equiv_iff`, `TauCeti.isNondegenerateHomogeneousSolution_comp_equiv_iff`) and nonzero scalar coefficient scaling (`TauCeti.isNondegenerateHomogeneousSolution_smul_left_iff`);
- Nondegenerate zero-sum block partitions (`TauCeti.IsNondegenerateZeroSumPartition`), existence of minimal zero-sum partitions over arbitrary semirings (`TauCeti.exists_isNondegenerateZeroSumPartition`, `TauCeti.exists_isNondegenerateZeroSumPartition_and_compl`), and infinite degenerate solution fibers over infinite unit subgroups (`TauCeti.infinite_solutions_of_not_isNondegenerateSolution`);
- Arity finiteness properties (`TauCeti.HasFiniteNondegenerateSolutions`, `TauCeti.HasFiniteNondegenerateHomogeneousRatios`), their exact equivalence between arity `m` and homogeneous arity `m + 1` (`TauCeti.hasFiniteNondegenerateSolutions_iff_hasFiniteNondegenerateHomogeneousRatios_succ`), and unknown-merging cross-ratio finiteness (`TauCeti.HasFiniteNondegenerateSolutions.finite_crossRatio_of_eq_mul`);
- Positive-characteristic Frobenius counterexample in `RatFunc k` (`RatFunc.frobeniusUnitSubgroup`, `RatFunc.frobeniusSolutionPair`, `RatFunc.not_hasFiniteNondegenerateSolutions_frobeniusUnitSubgroup`) together with concrete non-vacuity and separation witnesses over `ℚ` and `RatFunc (ZMod 2)`.

**Main declarations**

- `TauCeti.isNondegenerateSolution_comp_equiv_iff`, `TauCeti.isNondegenerateHomogeneousSolution_comp_equiv_iff`, `TauCeti.isNondegenerateHomogeneousSolution_smul_left_iff`: reindexing and scalar invariance.
- `TauCeti.IsNondegenerateZeroSumPartition`: partition of a subset `J` into pairwise disjoint nonempty nondegenerate homogeneous blocks.
- `TauCeti.exists_isNondegenerateZeroSumPartition`, `TauCeti.exists_isNondegenerateZeroSumPartition_and_compl`: decomposition of vanishing subsums and general inhomogeneous solutions over semirings.
- `TauCeti.infinite_solutions_of_not_isNondegenerateSolution`: infinite unit subgroups produce infinitely many solutions whenever one degenerate solution exists.
- `TauCeti.HasFiniteNondegenerateSolutions`, `TauCeti.HasFiniteNondegenerateHomogeneousRatios`: arity-indexed finiteness predicates on `Γ : Subgroup Fˣ`.
- `TauCeti.hasFiniteNondegenerateSolutions_iff_hasFiniteNondegenerateHomogeneousRatios_succ`, `TauCeti.HasFiniteNondegenerateSolutions.finite_crossRatio_of_eq_mul`: arity equivalence and merging cross-ratio finiteness.
- `RatFunc.frobeniusUnitSubgroup`, `RatFunc.frobeniusSolutionPair`, `RatFunc.isNondegenerateSolution_frobeniusSolutionPair`, `RatFunc.injective_frobeniusSolutionPair`, `RatFunc.not_hasFiniteNondegenerateSolutions_frobeniusUnitSubgroup`: characteristic-`p` Frobenius family in `⟨X, 1 - X⟩ ⊆ (RatFunc k)ˣ`.
- `TauCeti.isNondegenerateZeroSumPartition_rat_fin4`, `TauCeti.not_isNondegenerateZeroSumPartition_rat_fin4_singleton_univ`, `TauCeti.hasFiniteNondegenerateSolutions_bot_rat_two`, `TauCeti.not_hasFiniteNondegenerateSolutions_ratFunc_zmod2`, `TauCeti.hasFiniteNondegenerateHomogeneousRatios_bot_rat_three`, `TauCeti.not_hasFiniteNondegenerateHomogeneousRatios_ratFunc_zmod2`: concrete positive and negative witnesses over `ℚ` and `RatFunc (ZMod 2)`.

**Sources**: [Evertse & Győry 2015](https://doi.org/10.1017/cbo9781316160749), *Unit Equations in Diophantine Number Theory*; [Lang 1983](https://doi.org/10.1007/978-1-4757-1810-2), *Fundamentals of Diophantine Geometry*; [Evertse, Győry, Stewart & Tijdeman 1988](https://doi.org/10.1017/cbo9780511897184.010), *S-unit equations and their applications*; [Schlickewei 1990](https://doi.org/10.1007/bf01233421), *S-unit equations over number fields*; [Silverman 1984](https://doi.org/10.1017/s0305004100061235), *The S-unit equation over function fields*


### Hasse–Schmidt Wronskian Divisibility, Minor Invariance, and Polynomial GCD Extraction

`PaperLib.NumberTheory.UnitEquation.WronskianDivisibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitEquation/WronskianDivisibility.lean) · 10 public theorems · 0 definitions · 484 lines

This module establishes universal divisibility, degree, and minor-invariance properties of Hasse–Schmidt Wronskians over commutative rings and fields, together with squarefree radical normalization invariance and greatest-common-divisor extraction in univariate polynomial rings `K[X]`. All results in this module are proved under standard Lean axioms:

1. **Hasse–Schmidt divisibility and Wronskian degree bounds** (`Polynomial.hasseDeriv_dvd_pow_sub`, `Polynomial.pow_sum_sub_choose_two_dvd_hasseWronskian`, `Polynomial.natDegree_hasseWronskian_add_choose_two_le_sum`): over any commutative ring `R`, `q ^ a ∣ g` implies `q ^ (a - j) ∣ hasseDeriv j g`, yielding column-wise prime-power divisibility `q ^ ((∑ l, e l) - m.choose 2) ∣ hasseWronskian g` and the degree bound `(hasseWronskian g).natDegree + m.choose 2 ≤ ∑ l, (g l).natDegree` whenever `hasseWronskian g ≠ 0`.
2. **Minor invariance and nonvanishing for zero-sum families** (`Polynomial.associated_hasseWronskian_succAbove_of_sum_eq_zero`, `Polynomial.ne_zero_of_sum_eq_zero_of_hasseWronskian_ne_zero`, `Polynomial.linearIndependent_succAbove_of_sum_eq_zero_of_finrank`, `Polynomial.ne_zero_of_sum_eq_zero_of_finrank`): for any zero-sum `(m + 1)`-tuple over `R[X]`, all `m × m` minor Hasse Wronskians `hasseWronskian (p ∘ r.succAbove)` are associated; over a field `K`, either a nonvanishing minor Wronskian or maximal span dimension `n` forces omitted subtuples to be linearly independent and every summand to be nonzero.
3. **Radical degree invariance and polynomial GCD extraction** (`Polynomial.natDegree_radical_congr`, `Polynomial.exists_mul_ideal_span_eq_top`, `Polynomial.ideal_span_range_eq_top_iff_forall_isUnit_of_dvd`): over a field `K`, `(radical f).natDegree` is independent of the choice of `NormalizationMonoid K[X]` instance, every family `p : ι → K[X]` with a nonzero member factors through a nonzero greatest common divisor leaving a setwise coprime cofactor family generating `⊤`, and `Ideal.span (Set.range p) = ⊤` holds if and only if every common divisor of all `p i` is a unit in `K[X]`.

**Main declarations**

- `Polynomial.hasseDeriv_dvd_pow_sub`
- `Polynomial.pow_sum_sub_choose_two_dvd_hasseWronskian`
- `Polynomial.natDegree_hasseWronskian_add_choose_two_le_sum`
- `Polynomial.associated_hasseWronskian_succAbove_of_sum_eq_zero`
- `Polynomial.ne_zero_of_sum_eq_zero_of_hasseWronskian_ne_zero`
- `Polynomial.linearIndependent_succAbove_of_sum_eq_zero_of_finrank`
- `Polynomial.ne_zero_of_sum_eq_zero_of_finrank`
- `Polynomial.natDegree_radical_congr`
- `Polynomial.exists_mul_ideal_span_eq_top`
- `Polynomial.ideal_span_range_eq_top_iff_forall_isUnit_of_dvd`

**Sources**: [Mason 1984](https://doi.org/10.1017/cbo9780511752490), *Diophantine Equations over Function Fields*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Brownawell & Masser 1986](https://doi.org/10.1017/s0305004100066184), *Vanishing sums in function fields*; [Voloch 1985](https://doi.org/10.1007/bf02584799), *Diagonal equations over function fields*; [Snyder 2000](https://doi.org/10.1007/s000170050074), *An Alternate Proof of Mason's Theorem*


