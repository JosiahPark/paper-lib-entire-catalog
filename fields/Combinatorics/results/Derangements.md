# Derangements

Area `PaperLib.Combinatorics.Derangements` of DeepMind's PaperLib: 28 modules, 1,176 public theorems, 227 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnagramBalancing` | 17 | Bangachev Two-Variable Polynomials and Balancing Monotonicity of Deranged Anagram Weights |
| `AnagramMajorization` | 35 | Colored Anagrams, Zero-Diagonal Contingency Matrices, and Integer Muirhead Chains |
| `Analytic` | 35 | Analytic, Integral, and Rounding Representations of Derangements |
| `BarredLyndon` | 58 | Barred Lyndon Words and the Shareshian–Wachs `dex` Bijection |
| `BarredLyndonBijection` | 9 | The Bijective Barred-Lyndon Correspondence and Multiset Factorization |
| `CycleClassification` | 54 | Cycle-Type Characterizations and Small-Degree Derangements |
| `CycleStatistics` | 83 | Cycle Classification, Records, Crossings, Nestings, and the Inversion Formula |
| `CyclicDescent` | 33 | Cyclic Descents and Integer-Shift Conjugation Invariance |
| `DerangementPolynomial` | 42 | The Homogeneous Derangement Polynomial and Eulerian Binomial Convolution |
| `EulerianSeries` | 44 | Hirzebruch–Eulerian Polynomials, Worpitzky's Identity, and Generating Series |
| `Excedance` | 81 | Permutation Excedances, Descents, and MacMahon's Equidistribution Theorem |
| `FixedPairs` | 97 | Unordered Two-Cycles, Setwise-Fixed Pairs, and Partial Involution Bounds |
| `GeneralizedEulerian` | 59 | Three-Parameter Generalized Eulerian Numbers, Worpitzky Basis, and Generating Functions |
| `Generating` | 27 | Exponential Generating Series and Difference Identities for Rencontres |
| `GrassmannianCycle` | 30 | Gessel–Reutenauer Single-Descent Cycle Formula and Grassmannian $n$-Cycles |
| `LaguerreFunctional` | 24 | Cleared Generalized Laguerre Polynomials and the Pochhammer Linear Functional |
| `MajorIndex` | 47 | Permutation Ascents, Major Index, and Reversal Dualities |
| `Multiset` | 31 | Multiset Derangements, Cycle-Weight Enumerators, and Laguerre Integrals |
| `ParametrizedEulerian` | 43 | Parametrized Eulerian Polynomials and Shifted Power-Sum Generating Series |
| `PartialInjection` | 3 | Partial-Injection Cycle Splitting and Rising-Factorial Identity |
| `ReciprocalCycleSum` | 15 | Full-Cycle Reciprocal Sums and Cycle-Cover Partitions of Derangements |
| `RecordStatistics` | 103 | Right-to-Left Minimum Values, Type-2 Descents, Pure Excedances, Ear Peaks, and Inversion Tables |
| `RefinedEulerian` | 55 | Refined Eulerian Numbers, Centrosymmetry, and the Mu–Welker Total Nonnegativity Conjecture |
| `Rencontre` | 73 | Fixed-Point Sets, Rencontre Numbers, and Subfactorial Enumerations |
| `ShareshianWachsBridge` | 31 | The Shareshian--Wachs Generating-Function Bridge |
| `ShareshianWachsEulerian` | 19 | Shareshian--Wachs $(q, t)$-Eulerian Polynomials and $q$-Exponential Generating Functions |
| `ShareshianWachsMatrix` | 22 | The Shareshian--Wachs Transfer Matrix and Logarithmic-Derivative Identities |
| `ShareshianWachsRecurrence` | 6 | The Shareshian--Wachs $(q, t)$-Eulerian Recurrence |

### Bangachev Two-Variable Polynomials and Balancing Monotonicity of Deranged Anagram Weights

`PaperLib.Combinatorics.Derangements.AnagramBalancing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Derangements/AnagramBalancing.lean) · 17 public theorems · 2 definitions · 1,343 lines

This module proves Bangachev's balancing theorem for deranged multiset anagrams (`Theorem 4.3`) and the consequent Schur-antitonicity of the zero-diagonal contingency-matrix inverse-factorial weight `Equiv.Perm.derangedMatrixWeight` (and its integer extension `derangedMatrixWeightInt`):

1. **Bangachev's two-variable weight (`twoVarWeight`)**: We define `twoVarWeight M N a b := (((1 + X 0) * (1 + X 1)) ^ M * (1 + X 0 * X 1) ^ N).coeff d` with `d = single 0 a + single 1 b` in `MvPolynomial (Fin 2) ℕ`, establish two dual binomial expansions (`twoVarWeight_eq_sum_choose` and `twoVarWeight_eq_sum_diag`), and deduce the step inequalities `b * twoVarWeight M N a b ≤ (a + 1) * twoVarWeight M N (a + 1) (b - 1)` and `twoVarWeight M N a b ≤ twoVarWeight M N (a + 1) (b - 1)` whenever `a < b`.
2. **Core-matrix fiber decomposition and majorization antitonicity**: Fixing two distinct indices `i₀ ≠ j₀` and partitioning `Equiv.Perm.zeroDiagContingencyMatrices z` over restricted off-`{i₀, j₀}` submatrices `Equiv.Perm.coreMatrices z i₀ j₀`, each nonempty fiber sums to `const(D)⁻¹ * twoVarWeight M N (z i₀) (z j₀)`. Combining this with the integer Muirhead chain from `PaperLib.Combinatorics.Derangements.AnagramMajorization` yields `derangedMatrixWeight_antitone_majorizedBy`, `card_derangedAnagrams_antitone_majorizedBy`, and the signed extension `derangedMatrixWeightInt_antitone_majorizedBy`, alongside concrete `Fin 3` witnesses.

**Main declarations**

- `Equiv.Perm.twoVarWeight`, `Equiv.Perm.twoVarWeight_def`, `Equiv.Perm.twoVarWeight_comm`, `Equiv.Perm.twoVarWeight_eq_sum_choose`, `Equiv.Perm.twoVarWeight_eq_sum_diag`, `Equiv.Perm.mul_twoVarWeight_le_succ_mul_twoVarWeight_balancing`, `Equiv.Perm.twoVarWeight_le_twoVarWeight_balancing`: Bangachev two-variable coefficient identity and balancing inequalities.
- `Equiv.Perm.coreMatrices`, `Equiv.Perm.mem_coreMatrices_iff`, `Equiv.Perm.derangedMatrixWeight_coreFiber_eq`, `Equiv.Perm.derangedMatrixWeight_balancingStep_le`, `Equiv.Perm.card_derangedAnagrams_balancingStep_le`, `Equiv.Perm.derangedMatrixWeight_antitone_majorizedBy`, `Equiv.Perm.card_derangedAnagrams_antitone_majorizedBy`, `Equiv.Perm.derangedMatrixWeightInt_antitone_majorizedBy`: core-matrix fiber decomposition, unit-balancing monotonicity, and majorization antitonicity for `B(z)` and deranged anagrams.
- `Equiv.Perm.derangedMatrixWeight_two_one_one`, `Equiv.Perm.derangedMatrixWeight_two_two_zero`, `Equiv.Perm.zeroDiagContingencyMatrices_three_one_zero_empty`, `Equiv.Perm.derangedMatrixWeightInt_neg_witness`: concrete `Fin 3` non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Schur-antitonicity of deranged multiset anagram counts under majorization via unit-balancing fiber comparisons. (17 declarations; Bangachev 2023; Foata & Zeilberger 1988)

**Sources**: [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*; [Bangachev 2023](https://doi.org/10.54550/eca2023v3s2r9), *Enumerative and structural aspects of anagrams without fixed letters*; [Foata & Zeilberger 1988](https://doi.org/10.1137/0401043), *Laguerre Polynomials, Weighted Derangements, and Positivity*


### Colored Anagrams, Zero-Diagonal Contingency Matrices, and Integer Muirhead Chains

`PaperLib.Combinatorics.Derangements.AnagramMajorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Derangements/AnagramMajorization.lean) · 35 public theorems · 18 definitions · 1,220 lines

Flags: 2 formalization caveats

This module develops the discrete majorization, multiset anagram, and contingency-matrix infrastructure underlying multiset derangement counts and permutation match inequalities:

1. **Integer Muirhead chains (`Combinatorics`)**: Any majorization `x ≺ y` between `Fin q → ℕ` tuples (cast to `ℝ`) decomposes into a finite chain of antitone unit-balancing steps `balancingStep` across gaps `≥ 2`. Consequently, every permutation-invariant, balancing-monotone function `F` (including via gap-two checks) satisfies `F y ≤ F x`.
2. **Multiset anagrams and zero-diagonal contingency matrices (`Equiv.Perm`)**: We define `Equiv.Perm.colorAnagrams`, `Equiv.Perm.derangedColorAnagrams`, `Equiv.Perm.multisetAnagrams`, `Equiv.Perm.derangedAnagrams`, `Equiv.Perm.contingencyMatrices`, `Equiv.Perm.zeroDiagContingencyMatrices`, `Equiv.Perm.permContingencyMatrix`, and the inverse-factorial weight `Equiv.Perm.derangedMatrixWeight` (along with its signed extension `Equiv.Perm.derangedMatrixWeightInt` and `Equiv.Perm.invFactorialInt`), establish the exact contingency-matrix fiber count and diagonal-prescribed permutation count, and link `B(z)` to `(derangedAnagrams z).toFinset.card` and `(multisetDerangements z).toFinset.card`.

**Main declarations**

- `Combinatorics.exists_antitone_balancingStep_chain_of_majorizedBy`, `IsBalancingMonotone.le_of_majorizedBy`, `IsPermInvariant.le_of_majorizedBy_of_gap_two`: discrete integer Muirhead unit-balancing chain and discrete Schur-monotonicity.
- `Equiv.Perm.colorAnagrams`, `Equiv.Perm.derangedColorAnagrams`, `Equiv.Perm.multisetAnagrams`, `Equiv.Perm.derangedAnagrams`, `Equiv.Perm.mem_colorAnagrams_iff_exists_perm`, `Equiv.Perm.card_multisetDerangements_eq_prod_factorial_mul_card_derangedAnagrams`: colored and multiset anagrams and their factorial fiber relation with multiset derangements.
- `Equiv.Perm.contingencyMatrices`, `Equiv.Perm.zeroDiagContingencyMatrices`, `Equiv.Perm.permContingencyMatrix`, `Equiv.Perm.invFactorialInt`, `Equiv.Perm.derangedMatrixWeight`, `Equiv.Perm.derangedMatrixWeightInt`, `Equiv.Perm.invFactorialInt_ratio_ge`, `Equiv.Perm.card_filter_permContingencyMatrix_mul`, `Equiv.Perm.card_derangedAnagrams_eq_prod_factorial_mul_derangedMatrixWeight`, `Equiv.Perm.card_multisetDerangements_eq_prod_factorial_sq_mul_derangedMatrixWeight`, `Equiv.Perm.card_filter_diagCount_eq`, `Equiv.Perm.card_filter_nonMatchDiagCount_eq`: contingency matrix fibers and diagonal-prescribed counts.

**Literature-linked results**

- *theorem, close match* — Exact enumeration of multiset derangements and deranged anagrams in terms of zero-diagonal contingency-matrix weights. (35 declarations; Bangachev 2023; Even & Gillis 1976)

**Sources**: [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*; [Bangachev 2023](https://doi.org/10.54550/eca2023v3s2r9), *Enumerative and structural aspects of anagrams without fixed letters*; [Even & Gillis 1976](https://doi.org/10.1017/s0305004100052154), *Derangements and Laguerre polynomials*


### Analytic, Integral, and Rounding Representations of Derangements

`PaperLib.Combinatorics.Derangements.Analytic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Derangements/Analytic.lean) · 35 public theorems · 0 definitions · 560 lines

This module develops the analytic theory of the subfactorial sequence $d_n$ (`numDerangements n`, OEIS A000166), connecting it to Euler's Gamma integral, Hassani's integral representations on $(-1, \infty)$ and $[-1, 0]$, unit-interval remainder integrals, and nearest-integer, floor, and fractional-part formulas for $n! / e$:

1. **Basic subfactorial lemmas**: We record $d_2 = 1$, strict positivity $0 < d_n$ for all $n \ge 2$, and the integer first-order difference identity $d_{n+1} - d_n = n d_n + (-1)^{n+1}$.
2. **Integrability and Euler--Hassani integral representations**: We establish integrability of $t \mapsto e^{-t} t^n$ on every half-line $(a, \infty)$ and compact interval $[a, b]$, recover Euler's factorial integral $\int_0^\infty e^{-t} t^n\,dt = n!$ via `Real.Gamma`, prove the integration-by-parts recurrence on $(-1, \infty)$, deduce Hassani's integral representation $\int_{-1}^\infty e^{-t} t^n\,dt = e \cdot d_n$ and the complementary integral $\int_{-1}^0 e^{-t} t^n\,dt = e \cdot d_n - n!$.
3. **Unit-interval remainder integrals and strict approximation bounds**: We bound the strictly decreasing sequence $I_n = \int_0^1 e^t t^n\,dt$ by $1 / (n + 1) < I_n < e / (n + 1)$, compute $I_1 = 1$ and $I_2 = e - 2$, relate $n! / e - d_n$ to both $\int_{-1}^0 e^{-t} t^n\,dt$ and $I_n$, and deduce $|n! / e - d_n| < 1 / (n + 1)$ (hence $< 1 / 2$ for $n \ge 1$).
4. **Rounding, floor, and fractional-part identities**: Using Mathlib's canonical `round`, we prove that for every $n \ge 1$, \[ d_n = \mathrm{round}(n! / e) = \lfloor n! / e + 1 / 2 \rfloor = \lfloor (n! + 1) / e \rfloor, \] along with the unshifted floor and fractional-part identities valid for all $n \in \mathbb{N}$, parity specializations of $\int_{-1}^0 e^{-t} t^n\,dt$, and explicit $n = 0$ sharpness counterexamples showing that the $n \ge 1$ rounding and shifted-floor identities fail at $n = 0$.

**Main declarations**

- `Nat.numDerangements_two`, `Nat.numDerangements_pos_of_two_le`, `Nat.numDerangements_add_one_sub_self`: basic subfactorial evaluation, positivity for $n \ge 2$, and integer first-order difference identity.
- `Nat.integrableOn_exp_neg_mul_pow_Ioi`, `Nat.intervalIntegrable_exp_neg_mul_pow`, `Nat.integral_exp_neg_mul_pow_Ioi_zero`, `Nat.integral_exp_neg_mul_pow_succ_Ioi_neg_one`, `Nat.integral_exp_neg_mul_pow_mul_sub_Ioi_neg_one`, `Nat.integral_exp_neg_mul_pow_Ioi_neg_one`, `Nat.integral_exp_neg_mul_pow_neg_one_zero`: integrability and Euler--Hassani integral representations of $n!$, $e \cdot d_n$, and $e \cdot d_n - n!$.
- `Nat.one_div_succ_lt_integral_exp_mul_pow_zero_one`, `Nat.integral_exp_mul_pow_zero_one_lt_exp_div_succ`, `Nat.strictAnti_integral_exp_mul_pow_zero_one`, `Nat.integral_exp_mul_pow_one_zero_one`, `Nat.integral_exp_mul_pow_two_zero_one`, `Nat.factorial_div_exp_sub_numDerangements_eq_integral`, `Nat.factorial_div_exp_sub_numDerangements_eq_pow_mul_integral`, `Nat.abs_factorial_div_exp_sub_numDerangements_lt_one_div_succ`, `Nat.abs_factorial_div_exp_sub_numDerangements_lt_half`: unit-interval remainder integrals and strict approximation bounds for $n! / e - d_n$.
- `Nat.round_factorial_div_exp_eq_numDerangements`, `Nat.floor_factorial_div_exp_add_half_eq_numDerangements`, `Nat.floor_factorial_add_one_div_exp_eq_numDerangements`, `Nat.floor_factorial_div_exp_eq_numDerangements`, `Nat.cast_floor_factorial_div_exp_eq_numDerangements`, `Nat.fract_factorial_div_exp_eq`, `Nat.exp_mul_floor_factorial_add_one_div_exp_eq_integral_Ioi_neg_one`, `Nat.integral_exp_neg_mul_pow_neg_one_zero_eq_exp_mul_sub_fract`, `Nat.integral_exp_neg_mul_pow_neg_one_zero_of_odd`, `Nat.integral_exp_neg_mul_pow_neg_one_zero_of_even`, `Nat.floor_factorial_div_exp_eq_integral_add`: nearest-integer, floor, and fractional-part identities for $d_n$ and $n! / e$.
- `Nat.round_factorial_zero_div_exp_eq_zero`, `Nat.round_factorial_zero_div_exp_ne_numDerangements`, `Nat.floor_factorial_zero_add_one_div_exp_eq_zero`, `Nat.floor_factorial_zero_add_one_div_exp_ne_numDerangements`, `Nat.exp_mul_floor_factorial_zero_add_one_div_exp_ne_integral`: sharpness witnesses at $n = 0$.

**Literature-linked results**

- *theorem, close match* — Nearest-integer and floor identities d_n = ⌊(n! + 1)/e⌋ = ⌊n!/e + 1/2⌋ for n ≥ 1 alongside Euler–Gamma exponential integral formulas. (35 declarations; Comtet 1974; Flajolet & Sedgewick 2009)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Wilf 1994](https://doi.org/10.1016/c2009-0-02369-1), *generatingfunctionology*; [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*


### Barred Lyndon Words and the Shareshian–Wachs `dex` Bijection

`PaperLib.Combinatorics.Derangements.BarredLyndon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Derangements/BarredLyndon.lean) · 58 public theorems · 16 definitions · 1,369 lines

This module develops (under standard Lean axioms) the pointwise `dex` statistic on `Equiv.Perm (Fin n)` and the forward Barred-Lyndon map from permutation–word pairs to words factoring into admissible barred Lyndon words:

1. **Pointwise `dex` key and telescoping (`Equiv.Perm.dexKey`, `Equiv.Perm.dexSet`)**:
- `dexKey σ i := toLex (!decide (σ.IsExcedanceAt i), σ i)` in `Bool ×ₗ Fin n`, where barred entries (`false`) precede unbarred entries (`true`);
- `dexSet σ` collects indices `j` with `j + 1 < n` and `dexKey σ (j + 1) < dexKey σ j`;
- `excedanceCount_add_sum_dexSet` and `dexSet_sum_succ_eq_majorIndex_sub_excedanceCount` prove $\mathrm{exc}(\sigma) + \sum_{j \in \mathrm{DEX}(\sigma)} (j + 1) = \mathrm{maj}(\sigma)$.
2. **Barred letters, admissible Lyndon words, and permutation–word pairs**:
- `BarredLetter M` with lexicographic linear order on `(val, unbarred)`;
- `IsAdmissibleLyndon l` characterizing Lyndon words arising from barred permutation cycles;
- `IsWeakDexWord σ a` and `PermWordPair n M` paired with `AdmBarredWords n M`.
3. **Orbit decomposition, primitivity, and the forward map (`Equiv.Perm.forwardAdmWord`)**:
- cyclic orbit words `cycleWord`, their primitivity (`cycleWord_isPrimitive`), unique Lyndon rotations (`existsUnique_lyndonStart_of_orbit`), and admissibility (`cycleWord_isAdmissibleLyndon`);
- non-increasing Lyndon factor list `lyndonFactors`, tie-breaking (`lyndonFactors_tieBreak`), and permutation invariance (`lyndonFactors_flatten_perm`);
- the forward map `forwardAdmWord : PermWordPair n M → AdmBarredWords n M`, preserving barred-letter count (`forwardAdmWord_countP_barred`) and value multiplicities (`forwardAdmWord_map_val_perm`), together with `lyndonFactorization_forwardAdmWord` and the periodic-prefix lexicographic order equivalence `lt_iff_periodicPrefix_lex`.

**Public declarations** (extracted from source; the module docstring lists none)

`dexKey`, `dexKey_def`, `dexKey_fst`, `dexKey_snd`, `dexKey_lt_dexKey_iff`, `dexSet`, `dexSet_def`, `mem_dexSet_iff`, `castSucc_mem_dexSet_iff`, `not_mem_dexSet_last`, `dexSet_zero`, `dexSet_one`, `dexSet_perm_one`, `excedanceCount_add_sum_dexSet`, `dexSet_sum_succ_eq_majorIndex_sub_excedanceCount`, `BarredLetter`, `BarredLetter.val_mk`, `BarredLetter.unbarred_mk`, `barredLetter_lt_iff`, `barredLetter_le_iff`, `BarredLetter.val_le_of_le`, `IsAdmissibleLyndon`, `isAdmissibleLyndon_def`, `isAdmissibleLyndon_iff`, `IsWeakDexWord`, `isWeakDexWord_def`, `isWeakDexWord_iff`, `IsWeakDexWord.monotone`, `PermWordPair`, `AdmBarredWords`, `orbitList`, `orbitList_def`, `orbitList_ne_nil`, `orbitList_length_pos`, `nodup_orbitList`, `getElem_orbitList`, `mem_orbitList_iff`, `pow_mod_length_orbitList`, `orbitList_pow_apply_eq_rotate`, `barredLetter` …

**Literature-linked results**

- *theorem, close match* — Preservation of barred-letter excedance counts, letter multiplicities, and Lyndon factorization under the forward barred-Lyndon map. (58 declarations; Shareshian & Wachs 2010; Shareshian & Wachs 2007; Shareshian & Wachs 2016)

**Sources**: [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Shareshian & Wachs 2007](https://doi.org/10.1090/s1079-6762-07-00172-2), *q-Eulerian polynomials: Excedance number and major index*; [Shareshian & Wachs 2010](https://doi.org/10.1016/j.aim.2010.05.009), *Eulerian quasisymmetric functions*; [Shareshian & Wachs 2016](https://doi.org/10.1016/j.aim.2015.12.018), *Chromatic quasisymmetric functions*


### The Bijective Barred-Lyndon Correspondence and Multiset Factorization

`PaperLib.Combinatorics.Derangements.BarredLyndonBijection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Derangements/BarredLyndonBijection.lean) · 9 public theorems · 17 definitions · 1,142 lines

This module establishes (under standard Lean axioms) the inverse Barred-Lyndon map, the full bijection between permutation–word pairs and admissible barred words, its bivariate generating function identity, and the Chen–Fox–Lyndon multiset bijection onto multisets of admissible barred Lyndon words:

1. **Inverse map (`Equiv.Perm.invPermWordPair`)**:
- Given `w : AdmBarredWords n M` with Chen–Fox–Lyndon factorization `L := w.1.lyndonFactorization`, positions `FactorPos L := Σ r : Fin L.length, Fin L[r].length` are embedded into `(List (BarredLetter M)) ×ₗ Fin L.length` via `((L[r].rotate k).periodicPrefix (2 * n + 1), r)`, producing an order isomorphism `Fin n ≃ FactorPos L`.
- Conjugating the cyclic shift on `FactorPos L` yields `σ_inv : Perm (Fin n)` and `word_inv : Fin n → Fin M` satisfying `IsWeakDexWord σ_inv word_inv`.
2. **Bijection and generating function identity (`Equiv.Perm.permWordPairEquivAdmBarredWords`, `Equiv.Perm.sum_permWordPair_eq_sum_admBarredWords`)**:
- `invPermWordPair` and `forwardAdmWord` are two-sided inverses, establishing `PermWordPair n M ≃ AdmBarredWords n M` preserving excedance count and letter-value multiplicities.
- Over any `[CommSemiring R]`, $$\sum_{(\sigma, a) \in \mathcal{P}_{n, M}} t^{\mathrm{exc}(\sigma)} \prod_{i} x_{a(i)} = \sum_{w \in \mathcal{W}_{n, M}} \prod_{c \in w} x_{c.\mathrm{val}}\, \bigl(\text{if } c.\mathrm{unbarred} \text{ then } 1 \text{ else } t\bigr).$$
3. **Admissible Lyndon multiset bijection (`Equiv.Perm.AdmLyndon`, `Equiv.Perm.admBarredWordsEquivMultiset`)**:
- `AdmLyndon M := { l : List (BarredLetter M) // IsAdmissibleLyndon l }` carries `DecidableEq` and `LinearOrder` lifted from `Subtype.val`.
- The Chen–Fox–Lyndon factorization gives an equivalence between `AdmBarredWords n M` and multisets `μ : Multiset (AdmLyndon M)` of total length `n`, preserving arbitrary `CommMonoid`-valued letter products.

**Public declarations** (extracted from source; the module docstring lists none)

`invPermWordPair`, `invPermWordPair_forwardAdmWord`, `forwardAdmWord_invPermWordPair`, `permWordPairEquivAdmBarredWords`, `permWordPairEquivAdmBarredWords_apply`, `permWordPairEquivAdmBarredWords_symm_apply`, `permWordPairEquivAdmBarredWords_excedanceCount`, `permWordPairEquivAdmBarredWords_map_val_perm`, `sum_permWordPair_eq_sum_admBarredWords`, `AdmLyndon`, `admBarredWordsEquivMultiset`, `admBarredWordsEquivMultiset_prod`, `admBarredWordsEquivMultiset_symm_prod`

**Literature-linked results**

- *theorem, close match* — Bijective generating-function weight identity matching (exc, dex)-weighted permutation–word pairs to multisets of admissible barred Lyndon words. (9 declarations; Shareshian & Wachs 2010; Shareshian & Wachs 2007; Shareshian & Wachs 2016)

**Sources**: [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Shareshian & Wachs 2010](https://doi.org/10.1016/j.aim.2010.05.009), *Eulerian quasisymmetric functions*; [Shareshian & Wachs 2007](https://doi.org/10.1090/s1079-6762-07-00172-2), *q-Eulerian polynomials: Excedance number and major index*; [Shareshian & Wachs 2016](https://doi.org/10.1016/j.aim.2015.12.018), *Chromatic quasisymmetric functions*


### Cycle-Type Characterizations and Small-Degree Derangements

`PaperLib.Combinatorics.Derangements.CycleClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Derangements/CycleClassification.lean) · 54 public theorems · 3 definitions · 524 lines

This module establishes general cycle-type, conjugacy, order, and sign characterizations of fixed-point-free permutations (`derangements`), together with explicit classifications of derangements of small finite degrees $n \in \{2, 3, 4\}$:

- On arbitrary types, derangements are non-identity on nonempty domains (`Equiv.Perm.ne_one_of_mem_derangements`), invariant under conjugation (`Equiv.Perm.IsConj.mem_derangements_iff`), and have order at least $2$ on finite nonempty types (`Equiv.Perm.two_le_orderOf_of_mem_derangements`).
- On finite types, fixed-point-freeness is characterized by `σ.cycleType.sum = Fintype.card α` (`Equiv.Perm.mem_derangements_iff_sum_cycleType_eq_card`), transferring across equal cycle types and equal cardinalities (`Equiv.Perm.mem_derangements_congr_of_cycleType_eq`, `Equiv.Perm.mem_derangements_iff_of_cycleType_eq`) and yielding positive cycle count (`Equiv.Perm.card_cycleType_pos_of_mem_derangements`) and the cycle-count sign formula (`Equiv.Perm.sign_of_mem_derangements`).
- On $\mathrm{Fin}\ 2$ and $\mathrm{Fin}\ 3$, the derangement sets equal $\{`Equiv.swap`\ 0\ 1\}$ (`Equiv.Perm.toFinset_derangements_two`, `Equiv.Perm.mem_derangements_fin_two_iff`) and $\{`finRotate`\ 3, (`finRotate`\ 3)^{-1}\}$ (`Equiv.Perm.toFinset_derangements_three`, `Equiv.Perm.mem_derangements_fin_three_iff`), where every derangement of $\mathrm{Fin}\ 3$ is an even $3$-cycle (`Equiv.Perm.cycleType_of_mem_derangements_fin_three`, `Equiv.Perm.isThreeCycle_of_mem_derangements_fin_three`, `Equiv.Perm.sign_of_mem_derangements_fin_three`).
- On $\mathrm{Fin}\ 4$, the $9$ derangements (`Equiv.Perm.card_derangements_fin4`) partition disjointly (`Equiv.Perm.mem_derangements_fin4_iff`, `Equiv.Perm.not_isFin4FourCycle_and_isFin4DoubleTransposition`) into $6$ odd $4$-cycles of cycle type $\{4\}$ conjugate to `finRotate` $4$ (`Equiv.Perm.IsFin4FourCycle`, `Equiv.Perm.card_fourCycles_fin4`, `Equiv.Perm.isFin4FourCycle_iff_cycleType_eq`, `Equiv.Perm.isFin4FourCycle_iff_isConj_finRotate`) and $3$ even double transpositions of cycle type $\{2, 2\}$ conjugate to `Equiv.Perm.fin4DoubleSwap` (`Equiv.Perm.IsFin4DoubleTransposition`, `Equiv.Perm.card_doubleTranspositions_fin4`, `Equiv.Perm.isFin4DoubleTransposition_iff_cycleType_eq`, `Equiv.Perm.isFin4DoubleTransposition_iff_isConj_fin4DoubleSwap`).

**Main declarations**

- `Equiv.Perm.ne_one_of_mem_derangements`, `Equiv.Perm.IsConj.mem_derangements_iff`, `Equiv.Perm.two_le_orderOf_of_mem_derangements`, `Equiv.Perm.mem_derangements_iff_sum_cycleType_eq_card`, `Equiv.Perm.card_cycleType_pos_of_mem_derangements`, `Equiv.Perm.mem_derangements_congr_of_cycleType_eq`, `Equiv.Perm.mem_derangements_iff_of_cycleType_eq`, `Equiv.Perm.sign_of_mem_derangements`: general conjugacy, order, cycle-type, and sign characterizations of derangements.
- `Equiv.Perm.toFinset_derangements_two`, `Equiv.Perm.mem_derangements_fin_two_iff`, `Equiv.Perm.toFinset_derangements_three`, `Equiv.Perm.mem_derangements_fin_three_iff`, `Equiv.Perm.cycleType_of_mem_derangements_fin_three`, `Equiv.Perm.isThreeCycle_of_mem_derangements_fin_three`, `Equiv.Perm.sign_of_mem_derangements_fin_three`: explicit derangement classifications on $\mathrm{Fin}\ 2$ and $\mathrm{Fin}\ 3$.
- `Equiv.Perm.fin4DoubleSwap`, `Equiv.Perm.IsFin4FourCycle`, `Equiv.Perm.IsFin4DoubleTransposition`: the standard double transposition $(0\ 1)(2\ 3)$ and predicates for $4$-cycles and double transpositions on $\mathrm{Fin}\ 4$.
- `Equiv.Perm.card_derangements_fin4`, `Equiv.Perm.card_fourCycles_fin4`, `Equiv.Perm.card_doubleTranspositions_fin4`, `Equiv.Perm.mem_derangements_fin4_iff`, `Equiv.Perm.isFin4FourCycle_iff_cycleType_eq`, `Equiv.Perm.sign_of_isFin4FourCycle`, `Equiv.Perm.isFin4DoubleTransposition_iff_cycleType_eq`, `Equiv.Perm.sign_of_isFin4DoubleTransposition`, `Equiv.Perm.isFin4FourCycle_iff_isConj_finRotate`, `Equiv.Perm.isFin4FourCycle_iff_exists_conj_finRotate`, `Equiv.Perm.isFin4DoubleTransposition_iff_isConj_fin4DoubleSwap`, `Equiv.Perm.isFin4DoubleTransposition_iff_exists_conj_fin4DoubleSwap`, `Equiv.Perm.exists_conj_finRotate_or_fin4DoubleSwap_of_mem_derangements`: cardinality, disjoint-dichotomy, cycle-type, sign, and conjugacy classifications of derangements of $\mathrm{Fin}\ 4$.

**Literature-linked results**

- *theorem, related* — Complete conjugacy-class partition of the 9 derangements of Fin 4 into 6 odd 4-cycles and 3 even double transpositions. (54 declarations; Bóna 2022; Petersen 2015)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Petersen 2015](https://doi.org/10.1007/978-1-4939-3091-3), *Eulerian Numbers*


### Cycle Classification, Records, Crossings, Nestings, and the Inversion Formula

`PaperLib.Combinatorics.Derangements.CycleStatistics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Derangements/CycleStatistics.lean) · 83 public theorems · 32 definitions · 1,069 lines

This module develops the foundational permutation statistics on `Equiv.Perm (Fin n)` underlying the De Médicis--Viennot and Sokal--Zeng inversion identities:

1. **Five-way cycle classification**: Every `i : Fin n` is classified as a cycle peak, cycle valley, cycle double rise, cycle double fall, or fixed point (`fixedPointFinset`). We prove pairwise disjointness, the five-part sum equal to `n`, the excedance/deficiency decompositions, and `cyclePeakCount_eq_cycleValleyCount`.
2. **Records and antirecords**: Reusing `PaperLib.Equiv.Perm.leftToRightMaxima`, we define `rightToLeftMinima`, `exclusiveRecords`, `exclusiveAntirecords`, `recordAntirecords`, and `neitherRecordAntirecords`, proving their weak/strict excedance, deficiency, and fixed-point implications.
3. **Crossings, nestings, and pseudo-nestings**: We define index-refined and total upper/lower crossings and nestings together with pseudo-nestings, prove fixed-point upper/lower duality, vanishing outside strict excedances/deficiencies, and Sokal--Zeng's nesting characterizations of records, antirecords, and record-antirecords.
4. **Inversions**: Reusing `Finset.inversions` and `TauCeti.sign_eq_neg_one_pow_card_inversion`, we define `inversionCount`, prove `Perm.sign σ = (-1 : ℤˣ) ^ σ.inversionCount`, and establish the De Médicis--Viennot / Sokal--Zeng inversion formula `inversionCount_eq_cycle_cross_nest`.
5. **Witnesses**: Non-vacuity and sharpness witnesses on `Perm (Fin 4)` and `Perm (Fin 5)`.

**Main declarations**

- `Equiv.Perm.IsCyclePeakAt`, `Equiv.Perm.IsCycleValleyAt`, `Equiv.Perm.IsCycleDoubleRiseAt`, `Equiv.Perm.IsCycleDoubleFallAt`, `Equiv.Perm.cyclePeakSet`, `Equiv.Perm.cyclePeakCount`, `Equiv.Perm.cycleValleySet`, `Equiv.Perm.cycleValleyCount`, `Equiv.Perm.cycleDoubleRiseSet`, `Equiv.Perm.cycleDoubleRiseCount`, `Equiv.Perm.cycleDoubleFallSet`, `Equiv.Perm.cycleDoubleFallCount`, `Equiv.Perm.cycleClassification_card_sum`, `Equiv.Perm.excedanceSet_eq_cycleValleySet_union_cycleDoubleRiseSet`, `Equiv.Perm.deficiencySet_eq_cyclePeakSet_union_cycleDoubleFallSet`, `Equiv.Perm.cyclePeakCount_eq_cycleValleyCount`.
- `Equiv.Perm.rightToLeftMinima`, `Equiv.Perm.exclusiveRecords`, `Equiv.Perm.exclusiveAntirecords`, `Equiv.Perm.recordAntirecords`, `Equiv.Perm.neitherRecordAntirecords`, `Equiv.Perm.le_apply_of_mem_leftToRightMaxima`, `Equiv.Perm.lt_apply_of_mem_exclusiveRecords`, `Equiv.Perm.apply_le_of_mem_rightToLeftMinima`, `Equiv.Perm.apply_lt_of_mem_exclusiveAntirecords`, `Equiv.Perm.apply_eq_of_mem_recordAntirecords`.
- `Equiv.Perm.upperCrossingsAt`, `Equiv.Perm.upperNestingsAt`, `Equiv.Perm.lowerCrossingsAt`, `Equiv.Perm.lowerNestingsAt`, `Equiv.Perm.pseudoNestingsAt`, `Equiv.Perm.upperCrossings`, `Equiv.Perm.lowerCrossings`, `Equiv.Perm.upperNestings`, `Equiv.Perm.lowerNestings`, `Equiv.Perm.pseudoNestings`, `Equiv.Perm.pseudoNestingsAt_eq_lower`, `Equiv.Perm.mem_leftToRightMaxima_iff_upperNestingsAt_eq_zero`, `Equiv.Perm.mem_rightToLeftMinima_iff_lowerNestingsAt_eq_zero`, `Equiv.Perm.mem_recordAntirecords_iff_pseudoNestingsAt_eq_zero`.
- `Equiv.Perm.inversionCount`, `Equiv.Perm.inversionCount_eq_card_filter`, `Equiv.Perm.sign_eq_neg_one_pow_inversionCount`, `Equiv.Perm.inversionCount_eq_cycle_cross_nest`.

**Literature-linked results**

- *theorem, close match* — Decomposition of permutation inversion count into cycle double falls, peaks, crossings, and nestings. (83 declarations; Sokal & Zeng 2022; de Médicis & Viennot 1994; Corteel 2006)

**Sources**: [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Sokal & Zeng 2022](https://doi.org/10.1016/j.aam.2022.102341), *Some multivariate master polynomials for permutations, set partitions, and perfect matchings, and their continued fractions*; [de Médicis & Viennot 1994](https://doi.org/10.1006/aama.1994.1010), *Moments des q-Polynômes de Laguerre et la Bijection de Foata-Zeilberger*; [Françon & Viennot 1979](https://doi.org/10.1016/0012-365x(79)90182-1), *Permutations selon leurs pics, creux, doubles montées et double descentes, nombres d'euler et nombres de Genocchi*; [Corteel 2006](https://doi.org/10.1016/j.aam.2006.01.006), *Crossings and alignments of permutations*


### Cyclic Descents and Integer-Shift Conjugation Invariance

`PaperLib.Combinatorics.Derangements.CyclicDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Derangements/CyclicDescent.lean) · 33 public theorems · 0 definitions · 453 lines

This module extends the canonical circular-descent API (`Equiv.Perm.IsCircDescentAt`, `Equiv.Perm.circDescentSet`, `Equiv.Perm.circDescentCount`, and `Equiv.Perm.cyclePerm`) from `PaperLib.Algebra.MonoidAlgebra.EulerianIdempotent` with:

1. Identity evaluations `circDescentSet_perm_one` and `circDescentCount_perm_one`, pointwise comparison with `Equiv.Perm.descentSet`, and sandwich bounds `σ.descentCount ≤ σ.circDescentCount ≤ σ.descentCount + 1`.
2. Extremal-value membership/exclusion (`inv_apply_last_mem_circDescentSet`, `inv_apply_zero_not_mem_circDescentSet`) and sharp general bounds `1 ≤ σ.circDescentCount` (for `2 ≤ n`) and `σ.circDescentCount ≤ n - 1` (for all `n : ℕ`).
3. Set-level left and right shift identities (`circDescentSet_mul_cyclePerm`, `circDescentSet_cyclePerm_mul`), integer-power rotation and conjugation invariance of `circDescentCount` under both `cyclePerm n` and `finRotate n`, and descent counts of powers `(finRotate n) ^ t` and `(finRotate n) ^ k`.

**Main declarations**

- `Equiv.Perm.circDescentSet_perm_one`, `Equiv.Perm.circDescentCount_perm_one`, `Equiv.Perm.castSucc_mem_circDescentSet_iff`, `Equiv.Perm.last_mem_circDescentSet_iff`, `Equiv.Perm.circDescentSet_succ_eq_ite`, `Equiv.Perm.descentSet_subset_circDescentSet`, `Equiv.Perm.circDescentCount_eq_descentCount_add`, `Equiv.Perm.descentCount_le_circDescentCount`, `Equiv.Perm.circDescentCount_le_descentCount_add_one`: identity evaluation, linear comparison, and sandwich bounds on `Fin (n + 1)`.
- `Equiv.Perm.inv_apply_last_mem_circDescentSet`, `Equiv.Perm.inv_apply_zero_not_mem_circDescentSet`, `Equiv.Perm.one_le_circDescentCount`, `Equiv.Perm.circDescentCount_le_pred`: extremal-value membership/exclusion and sharp bounds on `circDescentCount`.
- `Equiv.Perm.circDescentSet_mul_cyclePerm`, `Equiv.Perm.circDescentSet_cyclePerm_mul`, `Equiv.Perm.circDescentCount_mul_cyclePerm_inv`, `Equiv.Perm.circDescentCount_mul_cyclePerm_zpow`, `Equiv.Perm.circDescentCount_cyclePerm_inv_mul`, `Equiv.Perm.circDescentCount_cyclePerm_zpow_mul`, `Equiv.Perm.circDescentCount_conj_cyclePerm`, `Equiv.Perm.circDescentCount_conj_cyclePerm_inv`, `Equiv.Perm.circDescentCount_conj_cyclePerm_zpow`, `Equiv.Perm.circDescentCount_conj_cyclePerm_zpow'`, `Equiv.Perm.circDescentCount_mul_finRotate_zpow`, `Equiv.Perm.circDescentCount_finRotate_zpow_mul`, `Equiv.Perm.circDescentCount_conj_finRotate_zpow`, `Equiv.Perm.circDescentCount_conj_finRotate_zpow'`: set-level shift laws and integer-power rotation and conjugation invariance.
- `Equiv.Perm.descentSet_finRotate_pow`, `Equiv.Perm.descentCount_finRotate_pow`, `Equiv.Perm.circDescentCount_finRotate_pow`: linear and cyclic descent evaluations on powers of `finRotate n`.
- `Equiv.Perm.circDescentCount_conj_witness_fin4`, `Equiv.Perm.circDescentCount_fin_one_sharpness`, `Equiv.Perm.descentCount_finRotate_pow_sharpness`: non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Conjugation and cyclic-shift identities for circular descents and exact descent counts of powers of finRotate. (33 declarations; Petersen 2005)

**Sources**: [Petersen 2015](https://doi.org/10.1007/978-1-4939-3091-3), *Eulerian Numbers*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Petersen 2005](https://doi.org/10.1007/s10801-005-4532-5), *Cyclic Descents and P-Partitions*


### The Homogeneous Derangement Polynomial and Eulerian Binomial Convolution

`PaperLib.Combinatorics.Derangements.DerangementPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Derangements/DerangementPolynomial.lean) · 42 public theorems · 3 definitions · 667 lines

This module studies the restriction of the excedance statistic from the symmetric group `Equiv.Perm (Fin n)` to the subset `derangements (Fin n)` of fixed-point-free permutations, defines the homogeneous bivariate `(q, t)`-derangement polynomial `Equiv.Perm.derangementPoly`, and relates it to the homogeneous `(q, t)`-Eulerian polynomial `Equiv.Perm.eulerianPoly` via order-preserving complement restriction:

1. **Position trichotomy and inversion complementation**: On `Fin n`, every permutation decomposes `Finset.univ` into the pairwise disjoint union of `σ.excedanceSet`, `σ.fixedPointFinset`, and `σ.deficiencySet`, with `σ.weakExcedanceSet = σ.excedanceSet ∪ σ.fixedPointFinset`. Fixed-point freeness (`σ ∈ derangements (Fin n)`) is characterized by `σ.weakExcedanceSet = σ.excedanceSet` and by `σ.weakExcedanceCount = σ.excedanceCount`. Under group inversion, `σ⁻¹.excedanceCount + σ.excedanceCount + σ.fixedPointCount = n`, specializing on derangements to `σ⁻¹.excedanceCount = n - σ.excedanceCount`.
2. **Homogeneous bivariate derangement polynomial, symmetry, and excedance positivity**: Over any commutative semiring `R`, `Equiv.Perm.derangementPoly q t n` sums `q ^ σ.excedanceCount * t ^ (n - σ.excedanceCount)` over `derangements (Fin n)`. We evaluate small degrees `0 ≤ n ≤ 3`, specialize at `(1, 1)` to `numDerangements n`, prove `(q, t)`-symmetry via inversion, establish `1 ≤ σ.excedanceCount` for derangements when `1 ≤ n`, and exhibit sharpness at both endpoints `1` and `n - 1` for `2 ≤ n` via `finRotate n` and `(finRotate n)⁻¹`.
3. **Order-preserving complement restriction and Eulerian binomial convolution**: Conjugating `Equiv.Perm.fixedPointFinsetEquivDerangements s` by the unique order isomorphism `Equiv.Perm.complOrderIsoFin s : Fin (n - s.card) ≃o {x : Fin n // x ∉ s}` yields the canonical excedance-preserving equivalence `Equiv.Perm.fixedPointOrderEquivDerangements s` onto `derangements (Fin (n - s.card))`. Partitioning `Perm (Fin n)` by fixed-point sets deduces the joint fixed-point and excedance fiber count, the bivariate binomial convolution `∑ p ∈ Finset.range (n + 1), (n.choose p : R) * t ^ p * derangementPoly q t (n - p)` (equal to `t * eulerianPoly q t n` for `1 ≤ n`), and its univariate `t = 1` specialization for all `n : ℕ`.

**Main declarations**

- `Equiv.Perm.disjoint_excedanceSet_fixedPointFinset`, `Equiv.Perm.disjoint_excedanceSet_deficiencySet`, `Equiv.Perm.disjoint_fixedPointFinset_deficiencySet`, `Equiv.Perm.weakExcedanceSet_eq_excedanceSet_union_fixedPointFinset`, `Equiv.Perm.excedanceSet_union_fixedPointFinset_union_deficiencySet`, `Equiv.Perm.weakExcedanceCount_eq_excedanceCount_add_fixedPointCount`, `Equiv.Perm.excedanceCount_add_fixedPointCount_add_deficiencyCount`: pairwise disjoint position trichotomy on `Fin n` and cardinality identities.
- `Equiv.Perm.mem_derangements_iff_weakExcedanceSet_eq_excedanceSet`, `Equiv.Perm.mem_derangements_iff_weakExcedanceCount_eq_excedanceCount`, `Equiv.Perm.excedanceCount_inv_add_excedanceCount_add_fixedPointCount`, `Equiv.Perm.deficiencySet_eq_compl_excedanceSet_of_mem_derangements`, `Equiv.Perm.excedanceSet_inv_of_mem_derangements`, `Equiv.Perm.excedanceCount_inv_of_mem_derangements`: weak-excedance characterizations of derangements and inversion complementation.
- `Equiv.Perm.derangementPoly`, `Equiv.Perm.derangementPoly_one_one`, `Equiv.Perm.derangementPoly_comm`, `Equiv.Perm.zero_mem_excedanceSet_of_mem_derangements`, `Equiv.Perm.one_le_excedanceCount_of_mem_derangements`, `Equiv.Perm.finRotate_mem_derangements`, `Equiv.Perm.excedanceCount_finRotate`, `Equiv.Perm.excedanceCount_inv_finRotate`: homogeneous bivariate derangement polynomial, `(1, 1)` specialization, `(q, t)`-symmetry, excedance positivity, and endpoint sharpness witnesses.
- `Equiv.Perm.complOrderIsoFin`, `Equiv.Perm.fixedPointOrderEquivDerangements`, `Equiv.Perm.excedanceCount_fixedPointOrderEquivDerangements`, `Equiv.Perm.card_filter_fixedPointCount_and_excedanceCount`: order-preserving complement bijection, excedance preservation, and joint fixed-point/excedance fiber enumeration.
- `Equiv.Perm.sum_perm_excedanceCount_eq_sum_choose_derangementPoly`, `Equiv.Perm.mul_eulerianPoly_eq_sum_choose_derangementPoly`, `Equiv.Perm.eulerianPoly_one_right_eq_sum_choose_derangementPoly`: bivariate and univariate binomial convolutions relating `derangementPoly` and `eulerianPoly`.

**Literature-linked results**

- *theorem, close match* — Binomial convolution expressing Eulerian polynomials and excedance counts in terms of derangement polynomials. (42 declarations; Petersen 2015; Brenti 1989)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Brenti 1989](https://doi.org/10.1090/memo/0413), *Unimodal, log-concave and Pólya frequency sequences in combinatorics*; [Petersen 2015](https://doi.org/10.1007/978-1-4939-3091-3), *Eulerian Numbers*


### Hirzebruch–Eulerian Polynomials, Worpitzky's Identity, and Generating Series

`PaperLib.Combinatorics.Derangements.EulerianSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Derangements/EulerianSeries.lean) · 44 public theorems · 1 definitions · 740 lines

This module develops the univariate Hirzebruch–Eulerian polynomials $p_m(X) \in R[X]$, proves Worpitzky's combinatorial power-expansion identity for Eulerian numbers, and establishes the formal power series identity $$ (1 - X)^{m + 1} \sum_{r = 0}^\infty r^m X^r = X \cdot p_m(X) \qquad (m \ge 1), $$ together with its inverse-factor form using `PowerSeries.invOneSubPow`, its explicit alternating-sum extraction formula for `Nat.eulerianNumber`, the Hirzebruch differential recurrence, and palindromic self-reciprocity via `Polynomial.IsSelfReciprocal`.

**Main declarations**

- `Nat.eulerianNumber_zero_right`, `Nat.eulerianNumber_pred`, `Nat.eulerianNumber_pos`, `Nat.sum_eulerianNumber`: boundary values, positivity on $k < m$, and row-sum identity $\sum_{k=0}^{m-1} E(m, k) = m!$ for $m \ge 1$.
- `Nat.sum_eulerianNumber_mul_choose`, `Nat.worpitzky_identity`, `Nat.sum_eulerianNumber_mul_choose_zero_ne`, `Nat.worpitzky_identity_zero_ne`: Worpitzky's identity in both ascending and descending binomial forms for $m \ge 1$, together with sharpness witnesses showing failure at $m = 0$.
- `Polynomial.hirzebruchEulerianPoly`, `Polynomial.hirzebruchEulerianPoly_def`, `Polynomial.coeff_hirzebruchEulerianPoly`, `Polynomial.coeff_hirzebruchEulerianPoly_of_pos`: univariate Eulerian polynomial $p_m(X) = \sum_{k=0}^{m-1} E(m, k) X^k \in R[X]$ over any semiring $R$, with explicit low-degree evaluations ($m = 0, 1, 2, 3, 4, 5$).
- `Polynomial.map_hirzebruchEulerianPoly`, `Polynomial.natDegree_hirzebruchEulerianPoly_le`, `Polynomial.natDegree_hirzebruchEulerianPoly`, `Polynomial.degree_hirzebruchEulerianPoly`, `Polynomial.monic_hirzebruchEulerianPoly`, `Polynomial.leadingCoeff_hirzebruchEulerianPoly`, `Polynomial.hirzebruchEulerianPoly_ne_zero`, `Polynomial.eval_zero_hirzebruchEulerianPoly`, `Polynomial.eval_one_hirzebruchEulerianPoly`: base-change functoriality, degree, monicity, and boundary evaluations.
- `Polynomial.isSelfReciprocal_hirzebruchEulerianPoly`, `Polynomial.pow_mul_eval_unit_inv_hirzebruchEulerianPoly`, `Polynomial.eval_neg_one_hirzebruchEulerianPoly_of_even`, `Polynomial.X_add_one_dvd_hirzebruchEulerianPoly_of_even`: self-reciprocity (palindromicity), reciprocal unit functional equation, and vanishing at $-1$ / divisibility by $X + 1$ for even $m$.
- `Polynomial.hirzebruchEulerianPoly_eq_eulerianPoly`, `Polynomial.hirzebruchEulerianPoly_zero_ne_eulerianPoly`: bridge to the homogeneous bivariate polynomial `Equiv.Perm.eulerianPoly` for $m \ge 1$ and sharpness witness at $m = 0$.
- `Polynomial.hirzebruchEulerianPoly_succ_add_X_sq_mul_derivative`, `Polynomial.hirzebruchEulerianPoly_succ`: Hirzebruch differential recurrence over semirings and rings.
- `PowerSeries.X_mul_hirzebruchEulerianPoly_mul_mk_choose`, `PowerSeries.X_mul_hirzebruchEulerianPoly_mul_invOneSubPow`, `PowerSeries.X_mul_hirzebruchEulerianPoly_mul_invOfUnit`, `PowerSeries.one_sub_X_pow_mul_sum_pow`, `PowerSeries.one_sub_X_pow_mul_sum_pow_zero_ne`, `PowerSeries.mk_pow_eq_X_mul_hirzebruchEulerianPoly_mul_inv`: formal power series generating identities over commutative semirings, commutative rings, and fields, with sharpness at $m = 0$.
- `Nat.cast_eulerianNumber_eq_sum`: explicit alternating-sum formula $E(m, k) = \sum_{j=0}^k (-1)^j \binom{m+1}{j} (k + 1 - j)^m$ for $m \ge 1$ in any commutative ring $R$.

**Literature-linked results**

- *theorem, close match* — Eulerian rational formal power series identity (1 - X)^{m+1} ∑ r^m X^r = X p_m(X) and explicit alternating binomial sum formula for Eulerian numbers. (44 declarations; Hirzebruch 1966; Carlitz 1959; Foata & Schützenberger 1970)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Petersen 2015](https://doi.org/10.1007/978-1-4939-3091-3), *Eulerian Numbers*; [Hirzebruch 1966](https://doi.org/10.1007/978-3-662-30697-0), *Topological Methods in Algebraic Geometry*; [Carlitz 1959](https://doi.org/10.1080/19300980.1959.12467624), *Eulerian Numbers and Polynomials*; [Foata & Schützenberger 1970](https://doi.org/10.1007/bfb0060799), *Théorie Géométrique des Polynômes Eulériens*


### Permutation Excedances, Descents, and MacMahon's Equidistribution Theorem

`PaperLib.Combinatorics.Derangements.Excedance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Derangements/Excedance.lean) · 81 public theorems · 20 definitions · 939 lines

This module develops the classical permutation statistics of excedances, weak excedances, deficiencies (anti-excedances), and descents on the symmetric group `Equiv.Perm (Fin n)`, defines the Eulerian numbers `Nat.eulerianNumber` and the homogeneous bivariate `(q, t)`-Eulerian polynomial `Equiv.Perm.eulerianPoly`, and proves MacMahon's equidistribution theorem equating the distributions of excedances and descents across all `n : ℕ`.

**Main declarations**

- `Nat.eulerianNumber`, `Nat.eulerianNumber_eq_zero_of_le`, `Nat.eulerianNumber_sub`: recursive definition of the Eulerian numbers `E(n, k)`, upper vanishing for `1 ≤ n ≤ k`, and palindromic symmetry `E(n, n - 1 - k) = E(n, k)` for `1 ≤ n` and `k < n`.
- `Equiv.Perm.IsExcedanceAt`, `Equiv.Perm.excedanceSet`, `Equiv.Perm.excedanceCount`, `Equiv.Perm.excedanceCount_le_pred`: strict excedance predicate `i < σ i`, excedance finset, excedance count, and sharp upper bound `σ.excedanceCount ≤ n - 1`.
- `Equiv.Perm.IsWeakExcedanceAt`, `Equiv.Perm.weakExcedanceSet`, `Equiv.Perm.weakExcedanceCount`: weak excedance predicate `i ≤ σ i`, weak excedance finset, and weak excedance count.
- `Equiv.Perm.IsDeficiencyAt`, `Equiv.Perm.deficiencySet`, `Equiv.Perm.deficiencyCount`, `Equiv.Perm.excedanceSet_inv_eq_map_deficiencySet`, `Equiv.Perm.deficiencySet_inv_eq_map_excedanceSet`, `Equiv.Perm.excedanceCount_inv`, `Equiv.Perm.deficiencyCount_inv`: deficiency predicate `σ i < i`, deficiency finset and count, and group-inversion duality exchanging excedances and deficiencies.
- `Equiv.Perm.IsDescentAt`, `Equiv.Perm.descentSet`, `Equiv.Perm.descentCount`, `Equiv.Perm.descentCount_le_pred`, `Equiv.Perm.descentCount_mul_revPerm_add`: descent predicate, descent finset, descent count, upper bound `σ.descentCount ≤ n - 1`, and reversal complementation `(σ * Fin.revPerm).descentCount + σ.descentCount = n` on `Fin (n + 1)`.
- `Equiv.Perm.sum_perm_succ_excedanceCount`, `Equiv.Perm.sum_perm_succ_descentCount`: step summation recurrences over `Perm (Fin (n + 1))` valued in any `AddCommMonoid`.
- `Equiv.Perm.sum_perm_excedanceCount_eq_sum_perm_descentCount`, `Equiv.Perm.card_filter_excedanceCount_eq_eulerianNumber`, `Equiv.Perm.card_filter_descentCount_eq_eulerianNumber`, `Equiv.Perm.card_filter_excedanceCount_eq_card_filter_descentCount`: MacMahon's equidistribution of excedance and descent counts and fiberwise identification with `Nat.eulerianNumber`.
- `Equiv.Perm.eulerianPoly`, `Equiv.Perm.eulerianPoly_eq_sum_eulerianNumber`, `Equiv.Perm.sum_perm_excedanceCount_eq_eulerianPoly`, `Equiv.Perm.eulerianPoly_comm`: homogeneous bivariate `(q, t)`-Eulerian polynomial, expansion in Eulerian numbers, excedance generating identity, and `(q, t)`-symmetry.

**Literature-linked results**

- *theorem, close match* — MacMahon's equidistribution theorem equating permutation excedance and descent distributions and Eulerian palindromic symmetry. (81 declarations; Stanley 1997; Foata & Schützenberger 1970; Foata & Schützenberger 1978)

**Sources**: [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Petersen 2015](https://doi.org/10.1007/978-1-4939-3091-3), *Eulerian Numbers*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Foata & Schützenberger 1970](https://doi.org/10.1007/bfb0060799), *Théorie Géométrique des Polynômes Eulériens*; [Foata & Schützenberger 1978](https://doi.org/10.1002/mana.19780830111), *Major Index and Inversion Number of Permutations*


### Unordered Two-Cycles, Setwise-Fixed Pairs, and Partial Involution Bounds

`PaperLib.Combinatorics.Derangements.FixedPairs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Derangements/FixedPairs.lean) · 97 public theorems · 13 definitions · 1,411 lines

This module develops the combinatorics of unordered $2$-cycles (disjoint transposition factors), setwise-fixed unordered pairs, and the joint stratification of finite symmetric groups by fixed-point count and $2$-cycle count:

1. **Two-cycle point sets and unordered $2$-cycles**: Over a finite type $\alpha$, we define `Equiv.Perm.twoCyclePointFinset`, `Equiv.Perm.twoCycleFinset`, and `Equiv.Perm.unorderedTwoCycleCount`, establish disjointness from `Equiv.Perm.fixedPointFinset`, prove invariance under inversion, conjugation, and `Equiv.permCongr`, evaluate at $1$ and `Equiv.swap`, and prove $2 \, c_2(\tau) = |\mathrm{Fix}_2^{\mathrm{pt}}(\tau)|$, $\mathrm{fix}(\tau) + 2 \, c_2(\tau) \le |\alpha|$ (equality iff $\tau^2 = 1$), additivity across disjoint permutations, and `τ.unorderedTwoCycleCount = τ.cycleType.count 2`.
2. **Setwise-fixed unordered pairs and exact decomposition**: We define `Equiv.Perm.fixedPairFinset` and `Equiv.Perm.fixedPairCount`, relate `fixedPairFinset` to setwise-fixed edges of `(⊤ : SimpleGraph α)`, establish invariance and the upper bound $\binom{|\alpha|}{2}$, and prove the disjoint decomposition of `τ.fixedPairFinset` into pointwise-fixed pairs and unordered $2$-cycles, yielding `τ.fixedPairCount = τ.fixedPointCount.choose 2 + τ.unorderedTwoCycleCount`.
3. **Joint fixed-point and $2$-cycle enumeration bounds**: We define `Equiv.Perm.fixedTwoCycleFinset` parameterizing permutations with $f$ fixed points and $t$ disjoint $2$-cycles, establish fiberwise partition identities and vanishing when $|\alpha| < f + 2 t$ or $|\alpha| - (f + 2 t) \in \{1, 2\}$, and construct an explicit injection proving `(fixedTwoCycleFinset α f t).card * (f.factorial * 2 ^ t * t.factorial) ≤ (Fintype.card α).factorial` (with exact equality whenever $f + 2 t = |\alpha|$).
4. **Degree-four evaluations and sharpness/strictness witnesses**: On `Fin 4`, we compute `fixedPointCount`, `unorderedTwoCycleCount`, and `fixedPairCount` on `1`, `Equiv.swap 0 1`, `Equiv.Perm.fin4DoubleSwap`, and `finRotate 4`, provide non-vacuity and non-tautology witnesses, and exhibit both sharpness ($f + 2 t = 4$) and strictness ($f + 2 t < 4$) of the factorial overcounting inequality.

**Main declarations**

- `Equiv.Perm.twoCyclePointFinset`, `Equiv.Perm.twoCycleFinset`, `Equiv.Perm.unorderedTwoCycleCount`, `Equiv.Perm.two_mul_unorderedTwoCycleCount`, `Equiv.Perm.fixedPointCount_add_two_mul_unorderedTwoCycleCount_le_card`, `Equiv.Perm.unorderedTwoCycleCount_eq_count_cycleType`, `Equiv.Perm.fixedPointCount_add_two_mul_unorderedTwoCycleCount_eq_card_iff`.
- `Equiv.Perm.fixedPairFinset`, `Equiv.Perm.fixedPairCount`, `Equiv.Perm.fixedPairFinset_eq_filter_edgeFinset_top`, `Equiv.Perm.fixedPairFinset_eq_union`, `Equiv.Perm.fixedPairCount_eq_choose_add_unorderedTwoCycleCount`.
- `Equiv.Perm.fixedTwoCycleFinset`, `Equiv.Perm.sum_card_fixedTwoCycleFinset`, `Equiv.Perm.fixedTwoCycleFinset_eq_empty_of_add_one_eq_card`, `Equiv.Perm.fixedTwoCycleFinset_eq_empty_of_add_two_eq_card`, `Equiv.Perm.card_fixedTwoCycleFinset_mul_le_factorial`, `Equiv.Perm.card_fixedTwoCycleFinset_le_factorial_div_rat`, `Equiv.Perm.card_fixedTwoCycleFinset_le_factorial_div_real`, `Equiv.Perm.card_fixedTwoCycleFinset_mul_eq_factorial`.

**Literature-linked results**

- *theorem, related* — Exact Fin 4 witness evaluations separating fixed points and fixed 2-cycles. (97 declarations; Comtet 1974)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*


### Three-Parameter Generalized Eulerian Numbers, Worpitzky Basis, and Generating Functions

`PaperLib.Combinatorics.Derangements.GeneralizedEulerian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Derangements/GeneralizedEulerian.lean) · 59 public theorems · 3 definitions · 1,335 lines

This module develops the algebraic, finite-difference, formal power-series, and complex-analytic theory of the three-parameter generalized Eulerian numbers $E_{n,k}(\alpha, \beta; r)$ and their row polynomials $A_n(X; \alpha, \beta, r) \in R[X]$ over commutative rings, binomial rings, commutative $\mathbb{Q}$-algebras, and $\mathbb{C}$, under standard Lean axioms.

**Main declarations**

- `Combinatorics.generalizedEulerian`, `RingHom.map_generalizedEulerian`, `Combinatorics.generalizedEulerian_homogeneity`, `Combinatorics.generalizedEulerian_sub`, `Combinatorics.sum_generalizedEulerian`: recurrence definition, boundary/diagonal closed forms, functoriality, homogeneity, reflection symmetry, row sums, and `Nat.eulerianNumber` bridges.
- `Combinatorics.generalizedEulerianPoly`, `Combinatorics.generalizedEulerianPoly_succ`, `Combinatorics.generalizedEulerian_eq_sum_choose`, `PowerSeries.one_sub_X_pow_mul_mk_degenerateDescFactorial`, `PowerSeries.generalizedEulerianPoly_mul_invOneSubPow`: row polynomials, differential recurrence, alternating summation formula, and Worpitzky formal power series.
- `Combinatorics.degenerateDescFactorial_natCast_add_eq_sum_generalizedEulerian`, `Combinatorics.degenerateDescFactorial_add_eq_sum_generalizedEulerian`, `Combinatorics.C_mul_degenerateDescPochhammer_eq_sum_generalizedEulerian`, `Combinatorics.mul_degenerateDescFactorial_eq_sum_generalizedEulerian`: integer, binomial-ring, and unscaled polynomial Worpitzky expansions and coefficient uniqueness theorems.
- `Combinatorics.generalizedEulerian_eq_sum_scaledGeneralizedStirling`, `Combinatorics.scaledGeneralizedStirling_eq_sum_generalizedEulerian`: binomial transform duality with `Combinatorics.scaledGeneralizedStirling` on numbers and polynomials.
- `Combinatorics.generalizedEulerian_add_alpha`, `Combinatorics.generalizedEulerian_add_beta`, `PowerSeries.bivarEulerianEGF`, `PowerSeries.one_sub_mul_bivarEulerianEGF`, `PowerSeries.bivarEulerianEGF_eq_rescale_map_subst_bivarStirlingEGF`, `PowerSeries.derivative_bivarEulerianEGF`, `Complex.hasSum_bivarEulerian_div_factorial`, `Complex.hasSum_bivarEulerian_one_div_factorial`: $r$-shift equations, formal and complex bivariate exponential generating functions, and formal PDE.

**Literature-linked results**

- *theorem, close match* — Bivariate Stirling-to-Eulerian power-series substitution, partial differential recurrence, and analytic series convergence. (59 declarations; Carlitz 1960; Brenti 1989)

**Sources**: [Petersen 2015](https://doi.org/10.1007/978-1-4939-3091-3), *Eulerian Numbers*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Carlitz 1959](https://doi.org/10.1080/19300980.1959.12467624), *Eulerian Numbers and Polynomials*; [Carlitz 1960](https://doi.org/10.1215/s0012-7094-60-02739-3), *Eulerian numbers and polynomials of higher order*; [Brenti 1989](https://doi.org/10.1090/memo/0413), *Unimodal, log-concave and Pólya frequency sequences in combinatorics*


### Exponential Generating Series and Difference Identities for Rencontres

`PaperLib.Combinatorics.Derangements.Generating` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Derangements/Generating.lean) · 27 public theorems · 2 definitions · 589 lines

This module develops the formal and real-analytic exponential generating series of the subfactorial (derangement) numbers $d_n$ (`numDerangements n`) and the rencontre numbers $e_r(n)$ (`Nat.rencontreNumber n r`), together with linear difference identities between adjacent rencontre numbers and the parity-split alternating binomial convolution of subfactorials:

1. **Formal exponential generating series over $\mathbb{Q}$-algebras**: Over any commutative $\mathbb{Q}$-algebra $R$, we define `PowerSeries.derangementSeries R` ($D_R(X) = \sum_{n=0}^\infty \frac{d_n}{n!} X^n$) and `PowerSeries.rencontreSeries R r` ($E_{R,r}(X) = \sum_{n=0}^\infty \frac{e_r(n)}{n!} X^n$), establish coefficient, constant-term, $r = 0$, and ring-homomorphism functoriality lemmas, and prove the formal power series identities \[ (1 - X) D_R(X) = \exp_R(-X), \qquad (1 + X) D_R(-X) = \exp_R(X), \qquad (1 - X^2) D_R(X) D_R(-X) = 1, \] \[ E_{R,r}(X) = \frac{1}{r!} X^r D_R(X), \qquad (1 - X) E_{R,r}(X) = \frac{1}{r!} X^r \exp_R(-X), \qquad r! \cdot (1 - X) E_{R,r}(X) = X^r \exp_R(-X). \]
2. **Convergent real analytic exponential generating series on $|t| < 1$**: In `namespace Real`, using absolute Cauchy multiplication of the exponential and geometric series, we prove `HasSum` and `tsum` identities for $\sum_{n=0}^\infty d_n t^n / n! = e^{-t} / (1 - t)$ and for both the shifted and unshifted rencontre series $\sum_{n=0}^\infty e_r(n) t^n / n! = \frac{t^r}{r!} \frac{e^{-t}}{1 - t}$ when $|t| < 1$, establish the Poisson fixed-point limit $\lim_{m \to \infty} e_r(m + r) / (m + r)! = e^{-1} / r!$, and deduce boundary divergence at $t = 1$.
3. **Linear difference identities and alternating subfactorial convolution**: In `namespace Nat`, we prove $e_r(j) - (r + 1) e_{r+1}(j) = (-1)^{j-r} \binom{j}{r}$ for $r \le j$ (and its index-shifted form for $1 \le r$ and $r - 1 \le j$), and extract $[X^k]$ from $(1 - X^2) D_{\mathbb{Q}}(X) D_{\mathbb{Q}}(-X) = 1$ to prove $\sum_{r=0}^k (-1)^r \binom{k}{r} d_r d_{k-r} = k!$ for even $k$ and $0$ for odd $k$.

**Main declarations**

- `PowerSeries.derangementSeries`, `PowerSeries.derangementSeries_def`, `PowerSeries.rencontreSeries`, `PowerSeries.rencontreSeries_def`, `PowerSeries.coeff_derangementSeries`, `PowerSeries.coeff_rencontreSeries`, `PowerSeries.constantCoeff_derangementSeries`, `PowerSeries.constantCoeff_rencontreSeries`, `PowerSeries.rencontreSeries_zero`, `PowerSeries.map_derangementSeries`, `PowerSeries.map_rencontreSeries`: formal exponential generating series for derangement and rencontre numbers over commutative $\mathbb{Q}$-algebras and their basic API.
- `PowerSeries.one_sub_X_mul_derangementSeries`, `PowerSeries.one_add_X_mul_rescale_neg_one_derangementSeries`, `PowerSeries.one_sub_X_sq_mul_derangementSeries_mul_rescale_neg_one`, `PowerSeries.rencontreSeries_eq_mul_derangementSeries`, `PowerSeries.one_sub_X_mul_rencontreSeries`, `PowerSeries.factorial_smul_one_sub_X_mul_rencontreSeries`: formal algebraic identities in $R⟦X⟧$.
- `Real.hasSum_numDerangements_div_factorial`, `Real.tsum_numDerangements_div_factorial`, `Real.hasSum_rencontreNumber_add_div_factorial`, `Real.hasSum_rencontreNumber_div_factorial`, `Real.tsum_rencontreNumber_div_factorial`, `Real.tendsto_rencontreNumber_add_div_factorial`, `Real.tendsto_rencontreNumber_div_factorial`, `Real.not_summable_rencontreNumber_div_factorial_one`: convergent real analytic generating functions on $|t| < 1$, Poisson limit, and unit-boundary divergence at $t = 1$.
- `Nat.rencontreNumber_sub_succ_mul`, `Nat.rencontreNumber_pred_sub_mul`, `Nat.rencontreNumber_pred_sub_mul_of_le`, `Nat.sum_alternating_choose_mul_numDerangements`: integer linear difference identities for adjacent rencontre numbers and parity-split alternating binomial convolution of subfactorials.

**Literature-linked results**

- *theorem, close match* — Exponential generating series evaluations ∑ d_n xⁿ/n! = e⁻ˣ/(1-x), ∑ e_r(n)/n! = 1/(r! e), and alternating binomial inversion. (26 declarations; Flajolet & Sedgewick 2009; Wilf 1994)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Wilf 1994](https://doi.org/10.1016/c2009-0-02369-1), *generatingfunctionology*


### Gessel–Reutenauer Single-Descent Cycle Formula and Grassmannian $n$-Cycles

`PaperLib.Combinatorics.Derangements.GrassmannianCycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Derangements/GrassmannianCycle.lean) · 30 public theorems · 12 definitions · 1,403 lines

This module formalizes the single-descent cycle enumeration of I. M. Gessel and C. Reutenauer ("Counting permutations with given cycle structure and descent set", *J. Combin. Theory Ser. A* 64 (1993), no. 2, 189–215, Theorem 9.4) and the resulting Möbius-inversion formula for Grassmannian $n$-cycles (full $n$-cycles in `Equiv.Perm (Fin n)` with at most one descent):

1. **Full $n$-cycle characterizations and single-descent reduction**: bridges equating `σ.IsCycle ∧ σ.support.card = n` with `σ.cycleType = {n}`, `σ.partition.parts = {n} ∧ 2 ≤ n`, and `TauCeti.orbitCount σ = 1 ∧ 2 ≤ n`; fixed-point freeness (`σ x ≠ x`, in particular at `0` and `Fin.last`); positive descent count (`1 ≤ σ.descentCount`); equivalence of `σ.descentCount ≤ 1` with `σ.descentCount = 1` for full $n$-cycles; and unique descent-position characterization `σ.descentCount = 1 ↔ ∃! p : Fin (n - 1), ...`.
2. **Gessel–Reutenauer Theorem 9.4 (`Equiv.Perm.card_isFullCycle_unique_descentAt`)**: for $n \ge 2$ and $1 \le i \le n - 1$, an unconditional bijective Lyndon-rank proof and Möbius-inversion calculation proving both $$n \cdot \lvert\{\sigma \in \mathfrak{S}_n \mid \sigma\text{ is an }n\text{-cycle and } \mathrm{Des}(\sigma) = \{i - 1\}\}\rvert = \sum_{d \mid \gcd(i, n)} \mu(d) \binom{n / d}{i / d}$$ in $\mathbb{Z}$ and the exact $\mathbb{Q}$-valued formula with factor $1 / n$.
3. **Grassmannian $n$-cycle enumeration (`Equiv.Perm.grassmannianCycleCount`)**: boundary evaluations at $n = 0, 1$, the integer and rational Möbius-inversion formulas over proper divisors of $n$, the prime-degree specialization $(2^p - 2) / p$, the lower bound $1 \le \mathrm{grassmannianCycleCount}\ n$ for $n \ge 2$ witnessed by `finRotate n`, and concrete evaluations at $n = 3$ (with exact witness set `{finRotate 3, (finRotate 3)⁻¹}`) and $n = 4$.

**Main declarations**

- `Equiv.Perm.instDecidableIsCycle`: constructive decidability of `Equiv.Perm.IsCycle` on finite types with decidable equality.
- `Equiv.Perm.isCycle_and_card_support_iff_cycleType_eq_singleton`, `Equiv.Perm.two_le_of_isCycle_of_card_support`, `Equiv.Perm.isCycle_and_card_support_iff_parts_partition`, `Equiv.Perm.isCycle_and_card_support_iff_parts_partition_of_le`, `Equiv.Perm.isCycle_and_card_support_iff_orbitCount`, `Equiv.Perm.isCycle_and_card_support_iff_orbitCount_of_le`: cycle-type, full-partition, and orbit-count characterizations of full $n$-cycles on `Fin n`.
- `Equiv.Perm.apply_ne_self_of_card_support`, `Equiv.Perm.apply_zero_ne_zero_of_card_support`, `Equiv.Perm.apply_last_ne_last_of_card_support`, `Equiv.Perm.one_le_descentCount_of_isCycle`, `Equiv.Perm.descentCount_le_one_and_isFullCycle_iff`, `Equiv.Perm.descentCount_eq_one_iff_succ`, `Equiv.Perm.descentCount_eq_one_iff`: fixed-point freeness, positive descent count, and single-descent characterizations.
- `Equiv.Perm.mul_card_isFullCycle_unique_descentAt`, `Equiv.Perm.card_isFullCycle_unique_descentAt`: Gessel–Reutenauer (1993) Theorem 9.4 in $\mathbb{Z}$ and $\mathbb{Q}$.
- `Equiv.Perm.grassmannianCycleCount`, `Equiv.Perm.grassmannianCycleCount_def`, `Equiv.Perm.grassmannianCycleCount_zero`, `Equiv.Perm.grassmannianCycleCount_one`, `Equiv.Perm.mul_grassmannianCycleCount_eq_sum_moebius`, `Equiv.Perm.grassmannianCycleCount_eq_rat`, `Equiv.Perm.mul_grassmannianCycleCount_prime`, `Equiv.Perm.grassmannianCycleCount_prime`, `Equiv.Perm.grassmannianCycleCount_prime_rat`: definition, boundary values, general Möbius formulas, and prime specialization.
- `Equiv.Perm.isCycle_and_card_support_finRotate`, `Equiv.Perm.descentSet_finRotate`, `Equiv.Perm.descentCount_finRotate`, `Equiv.Perm.one_le_grassmannianCycleCount`, `Equiv.Perm.grassmannianCycleCount_three`, `Equiv.Perm.filter_grassmannian_three`, `Equiv.Perm.grassmannianCycleCount_four`: `finRotate` witnesses, positivity for $n \ge 2$, and exact counts on `Fin 3` and `Fin 4`.

**Literature-linked results**

- *theorem, related* — Möbius inversion formula summing ∑_{d|n} μ(n/d) 2^d / n for Grassmannian full cycles and prime-order simplification. (30 declarations; Bóna 2022)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Petersen 2015](https://doi.org/10.1007/978-1-4939-3091-3), *Eulerian Numbers*; [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*


### Cleared Generalized Laguerre Polynomials and the Pochhammer Linear Functional

`PaperLib.Combinatorics.Derangements.LaguerreFunctional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Derangements/LaguerreFunctional.lean) · 24 public theorems · 3 definitions · 323 lines

This module defines the cleared-denominator generalized Laguerre polynomials `Polynomial.clearedGenLaguerre R α k` over any commutative ring `R` and the Pochhammer linear functional `Polynomial.pochhammerEval α` (bundled as `Polynomial.pochhammerEvalLM`) on `R[X]`, establishes the characteristic-zero field bridge to `Polynomial.genLaguerre`, proves the Almkvist--Zeilberger polynomial integration-by-parts identity, and computes Gamma-weighted polynomial integrals on `(0, ∞)` in terms of `Polynomial.pochhammerEval`.

**Main declarations**

- `Polynomial.clearedGenLaguerre`, `Polynomial.clearedGenLaguerre_def`, `Polynomial.coeff_clearedGenLaguerre`, `Polynomial.clearedGenLaguerre_zero`, `Polynomial.clearedGenLaguerre_one`, `Polynomial.map_clearedGenLaguerre`, `Polynomial.clearedGenLaguerre_eq_factorial_mul_genLaguerre`: cleared-denominator Laguerre polynomials and bridge to `Polynomial.genLaguerre`.
- `Polynomial.pochhammerEval`, `Polynomial.pochhammerEval_def`, `Polynomial.pochhammerEval_zero`, `Polynomial.pochhammerEval_add`, `Polynomial.pochhammerEval_monomial`, `Polynomial.pochhammerEval_C_mul`, `Polynomial.pochhammerEval_C`, `Polynomial.pochhammerEval_one`, `Polynomial.pochhammerEval_X_pow`, `Polynomial.pochhammerEval_X`, `Polynomial.pochhammerEval_finsetSum`, `Polynomial.pochhammerEval_eq_sum_range`, `Polynomial.pochhammerEval_smul`, `Polynomial.pochhammerEvalLM`, `Polynomial.pochhammerEvalLM_apply`, `Polynomial.map_pochhammerEval`: Pochhammer evaluation linear functional and functoriality.
- `Polynomial.pochhammerEval_X_mul_derivative_add_sub_eq_zero`: Almkvist--Zeilberger polynomial integration-by-parts identity.
- `Polynomial.integrableOn_poly_mul_rpow_sub_one_exp_neg`, `Polynomial.integral_poly_mul_rpow_sub_one_exp_neg`, `Polynomial.inv_gamma_mul_integral_poly_mul_rpow_sub_one_exp_neg`: Gamma-integral bridge on `(0, ∞)` for `0 < α`.

**Literature-linked results**

- *theorem, related* — Adjoint differential identity and normalized Gamma-moment integral representation for the Pochhammer functional. (24 declarations; Even & Gillis 1976; de Médicis & Viennot 1994)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Wilf 1994](https://doi.org/10.1016/c2009-0-02369-1), *generatingfunctionology*; [Even & Gillis 1976](https://doi.org/10.1017/s0305004100052154), *Derangements and Laguerre polynomials*; [Foata & Zeilberger 1988](https://doi.org/10.1137/0401043), *Laguerre Polynomials, Weighted Derangements, and Positivity*; [de Médicis & Viennot 1994](https://doi.org/10.1006/aama.1994.1010), *Moments des q-Polynômes de Laguerre et la Bijection de Foata-Zeilberger*


### Permutation Ascents, Major Index, and Reversal Dualities

`PaperLib.Combinatorics.Derangements.MajorIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Derangements/MajorIndex.lean) · 47 public theorems · 2 definitions · 527 lines

This module develops the complementary ascent theory and the major index (MacMahon's 1-indexed descent position sum) on the finite symmetric group `Equiv.Perm (Fin n)`. Building on the descent and ascent definitions from `Excedance` and `TopStatistics`, it establishes the disjoint partition of non-terminal positions into descents and ascents, the three `Fin.revPerm` reversal dualities (position reversal `σ * Fin.revPerm`, value reversal `Fin.revPerm * σ`, and conjugation `Fin.revPerm * σ * Fin.revPerm`), and the exact sum and conjugation identities for `majorIndex` and `ascentIndexSum`.

**Main declarations**

- `Equiv.Perm.ascentSet_succ_eq_map`, `Equiv.Perm.ascentSet_perm_one`, `Equiv.Perm.ascentCount_succ_eq_card_filter`, `Equiv.Perm.ascentCount_perm_one`, `Equiv.Perm.ascentCount_le_pred`: filter-map descriptions, identity-permutation evaluations, and the sharp upper bound `σ.ascentCount ≤ n - 1`.
- `Equiv.Perm.isAscentAt_iff_not_isDescentAt`, `Equiv.Perm.disjoint_descentSet_ascentSet`, `Equiv.Perm.mem_descentSet_or_ascentSet_iff`, `Equiv.Perm.descentSet_union_ascentSet_succ`, `Equiv.Perm.descentCount_add_ascentCount`, `Equiv.Perm.ascentCount_eq_pred_sub_descentCount`, `Equiv.Perm.descentCount_eq_pred_sub_ascentCount`: disjointness and exhaustive partition of non-terminal indices `{i : Fin n | (i : ℕ) + 1 < n}` into descents and ascents, yielding `σ.descentCount + σ.ascentCount = n - 1`.
- `Equiv.Perm.castSucc_mem_ascentSet_mul_revPerm_iff`, `Equiv.Perm.castSucc_mem_descentSet_mul_revPerm_iff`, `Equiv.Perm.ascentCount_mul_revPerm`, `Equiv.Perm.descentCount_mul_revPerm`, `Equiv.Perm.castSucc_mem_descentSet_revPerm_mul_iff`, `Equiv.Perm.castSucc_mem_ascentSet_revPerm_mul_iff`, `Equiv.Perm.descentSet_revPerm_mul`, `Equiv.Perm.ascentSet_revPerm_mul`, `Equiv.Perm.descentCount_revPerm_mul`, `Equiv.Perm.ascentCount_revPerm_mul`, `Equiv.Perm.castSucc_mem_ascentSet_revPerm_mul_revPerm_iff`, `Equiv.Perm.castSucc_mem_descentSet_revPerm_mul_revPerm_iff`, `Equiv.Perm.ascentCount_revPerm_mul_revPerm`, `Equiv.Perm.descentCount_revPerm_mul_revPerm`: position-reversal, value-reversal, and conjugation symmetries of descent and ascent statistics under `Fin.revPerm`.
- `Equiv.Perm.majorIndex`, `Equiv.Perm.majorIndex_def`, `Equiv.Perm.ascentIndexSum`, `Equiv.Perm.ascentIndexSum_def`, `Equiv.Perm.majorIndex_succ_eq_sum_filter`, `Equiv.Perm.ascentIndexSum_succ_eq_sum_filter`, `Equiv.Perm.majorIndex_add_ascentIndexSum`, `Equiv.Perm.majorIndex_le_choose_two`, `Equiv.Perm.ascentIndexSum_le_choose_two`: the major index $\mathrm{maj}(\sigma) = \sum_{i \in \mathrm{Des}(\sigma)} (i + 1)$ and complementary ascent-index sum $\mathrm{amaj}(\sigma) = \sum_{i \in \mathrm{Asc}(\sigma)} (i + 1)$, with their triangular partition identity $\mathrm{maj}(\sigma) + \mathrm{amaj}(\sigma) = \binom{n}{2}$.
- `Equiv.Perm.sum_sub_succ_ascentSet_add_ascentIndexSum`, `Equiv.Perm.sum_sub_succ_descentSet_add_majorIndex`, `Equiv.Perm.sum_sub_succ_ascentSet_revPerm_conj`, `Equiv.Perm.ascentIndexSum_revPerm_conj_add`, `Equiv.Perm.majorIndex_revPerm_conj_add`: complementary index sums and conjugation identities $\mathrm{amaj}(\mathrm{rev}_n \sigma \mathrm{rev}_n) + \mathrm{amaj}(\sigma) = n \cdot \mathrm{asc}(\sigma)$ and $\mathrm{maj}(\mathrm{rev}_n \sigma \mathrm{rev}_n) + \mathrm{maj}(\sigma) = n \cdot \mathrm{des}(\sigma)$.
- `Equiv.Perm.exists_isAscentAt`, `Equiv.Perm.exists_not_isAscentAt`, `Equiv.Perm.majorIndex_ascentIndexSum_witness_fin3`: non-vacuity and non-tautology witnesses on `Fin 3`.

**Literature-linked results**

- *theorem, related* — Complementarity maj(σ) + asc_sum(σ) = C(n, 2), triangular upper bound, and Fin.revPerm conjugation involution. (47 declarations; Foata & Schützenberger 1978)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Petersen 2015](https://doi.org/10.1007/978-1-4939-3091-3), *Eulerian Numbers*; [Foata & Schützenberger 1978](https://doi.org/10.1002/mana.19780830111), *Major Index and Inversion Number of Permutations*


### Multiset Derangements, Cycle-Weight Enumerators, and Laguerre Integrals

`PaperLib.Combinatorics.Derangements.Multiset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Derangements/Multiset.lean) · 31 public theorems · 11 definitions · 1,001 lines

This module develops colored and multiset derangements, their cycle-weight enumerators, the algebraic and analytic Foata--Zeilberger (1988) and Even--Gillis (1976) theorems, sharp degree bounds, the majority nonemptiness criterion, and private non-vacuity and sharpness witnesses:

1. **Colored and multiset derangements**: `PaperLib.Equiv.Perm.colorDerangements c`, `PaperLib.Equiv.colorDerangementsCongr`, `PaperLib.Equiv.Perm.multisetDerangementsOn A`, `PaperLib.Equiv.Perm.multisetDerangements k`, `PaperLib.Equiv.Perm.multisetDerangementsOnEquiv`, and the enumerators `PaperLib.Equiv.Perm.colorDerangementPoly` and `PaperLib.Equiv.Perm.multisetDerangementPoly`.
2. **Foata--Zeilberger and Even--Gillis theorems**: Combining inclusion--exclusion with `Equiv.Perm.permExtendInjEquiv` and `Equiv.Perm.sum_pow_closedCycleCount_eq_ascPochhammer` (`PaperLib.Combinatorics.Derangements.PartialInjection`) yields `PaperLib.Equiv.Perm.multisetDerangementPoly_eq_pochhammerEval`, its `aeval` specialization, the analytic Foata--Zeilberger integral formula (`0 < α : ℝ`), and the Even--Gillis theorem (`α = 1`).
3. **Degree bounds, nonemptiness criterion, exact degree, and witnesses**: Every cycle of a color derangement has size ≥ 2, giving `(multisetDerangementPoly k).natDegree ≤ (∑ i, k i) / 2`. We prove `(multisetDerangements k).Nonempty ↔ ∀ i, 2 * k i ≤ ∑ j, k j`, construct an explicit derangement attaining `(∑ i, k i) / 2` cycles, deduce the exact degree `(∑ i, k i) / 2` and positivity of the leading coefficient, and verify private non-vacuity and sharpness witnesses at `![2, 2]`, `![4, 1, 1]`, and `![1, 1, 1]`.

**Main declarations**

- `PaperLib.Equiv.Perm.colorDerangements`, `PaperLib.Equiv.Perm.colorDerangements_def`, `PaperLib.Equiv.Perm.mem_colorDerangements_iff`, `PaperLib.Equiv.Perm.colorDerangements_id`, `PaperLib.Equiv.colorDerangementsCongr`, `PaperLib.Equiv.Perm.multisetDerangementsOn`, `PaperLib.Equiv.Perm.multisetDerangements`, `PaperLib.Equiv.Perm.biUnionEquivSigmaCard`, `PaperLib.Equiv.Perm.multisetDerangementsOnEquiv`, `PaperLib.Equiv.Perm.card_multisetDerangementsOn_eq`, `PaperLib.Equiv.Perm.sum_pow_orbitCount_multisetDerangementsOn_eq`, `PaperLib.Equiv.Perm.colorDerangementPoly`, `PaperLib.Equiv.Perm.multisetDerangementPoly`, `PaperLib.Equiv.Perm.aeval_colorDerangementPoly`, `PaperLib.Equiv.Perm.aeval_multisetDerangementPoly`, `PaperLib.Equiv.Perm.eval_one_multisetDerangementPoly`.
- `PaperLib.Equiv.Perm.multisetDerangementPoly_eq_pochhammerEval`, `PaperLib.Equiv.Perm.aeval_multisetDerangementPoly_eq_pochhammerEval`, `PaperLib.Equiv.Perm.eval_multisetDerangementPoly_eq_integral`, `PaperLib.Equiv.Perm.sum_pow_orbitCount_multisetDerangementsOn_eq_integral`, `PaperLib.Equiv.Perm.card_multisetDerangements_eq_integral`, `PaperLib.Equiv.Perm.card_multisetDerangementsOn_eq_integral`.
- `PaperLib.Equiv.Perm.two_le_card_orbit_of_mem_colorDerangements`, `PaperLib.Equiv.Perm.two_mul_orbitCount_le_card_of_mem_colorDerangements`, `PaperLib.Equiv.Perm.natDegree_multisetDerangementPoly_le`, `PaperLib.Equiv.Perm.exists_orbitCount_eq_half_sum_of_forall_two_mul_le`, `PaperLib.Equiv.Perm.nonempty_multisetDerangements_iff`, `PaperLib.Equiv.Perm.natDegree_multisetDerangementPoly_of_forall_two_mul_le`.

**Literature-linked results**

- *theorem, close match* — Even–Gillis / Foata–Zeilberger Laguerre Gamma-integral formula for multiset derangements and 2 k_i ≤ ∑ k_j feasibility criterion. (31 declarations; Even & Gillis 1976; Foata & Zeilberger 1988)

**Sources**: [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Even & Gillis 1976](https://doi.org/10.1017/s0305004100052154), *Derangements and Laguerre polynomials*; [Foata & Zeilberger 1988](https://doi.org/10.1137/0401043), *Laguerre Polynomials, Weighted Derangements, and Positivity*


### Parametrized Eulerian Polynomials and Shifted Power-Sum Generating Series

`PaperLib.Combinatorics.Derangements.ParametrizedEulerian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Derangements/ParametrizedEulerian.lean) · 43 public theorems · 2 definitions · 802 lines

This module develops the parametrized (or $\lambda$-shifted) Eulerian polynomials $A_m^\lambda(X) \in R[X]$ introduced by Brenti (*Unimodal, Log-Concave and Pólya Frequency Sequences in Combinatorics*, Mem. Amer. Math. Soc. 413, 1989) and Steingrímsson (1994), which govern the numerator polynomials of shifted power-sum series $$ (1 - X)^{m + 1} \sum_{n = 0}^\infty (n + \lambda)^m X^n = A_m^\lambda(X) $$ uniformly for all $m \in \mathbb{N}$ (including $m = 0$) over any commutative ring $R$, as well as multivariate weighted Ehrhart $h^*$-polynomials of rational polytopes.

**Main declarations**

- `Polynomial.parametrizedEulerianPoly`, `Polynomial.parametrizedEulerianPoly_def`, `Polynomial.parametrizedEulerianPoly_zero`, `Polynomial.parametrizedEulerianPoly_succ`, `Polynomial.parametrizedEulerianPoly_one`, `Polynomial.parametrizedEulerianPoly_two`: recursive definition of $A_m^\lambda(X) \in R[X]$ over any commutative ring $R$ and explicit low-degree expansions ($m = 0, 1, 2$).
- `Polynomial.map_parametrizedEulerianPoly`, `Polynomial.coeff_zero_parametrizedEulerianPoly_succ`, `Polynomial.coeff_zero_parametrizedEulerianPoly`, `Polynomial.coeff_succ_parametrizedEulerianPoly_succ`, `Polynomial.coeff_parametrizedEulerianPoly_eq_zero_of_gt`, `Polynomial.natDegree_parametrizedEulerianPoly_le`, `Polynomial.coeff_self_parametrizedEulerianPoly`, `Polynomial.natDegree_parametrizedEulerianPoly_eq_of_pow_ne_zero`, `Polynomial.eval_zero_parametrizedEulerianPoly`, `Polynomial.eval_one_parametrizedEulerianPoly`: base-change functoriality, two-term coefficient recurrence, degree bounds, boundary coefficients, and evaluations at $0$ and $1$.
- `Polynomial.coeff_parametrizedEulerianPoly_one_sub`, `Polynomial.parametrizedEulerianPoly_zero_right`, `Polynomial.parametrizedEulerianPoly_one_right`, `Polynomial.natDegree_parametrizedEulerianPoly_one_le`, `Polynomial.natDegree_parametrizedEulerianPoly_one`, `Polynomial.parametrizedEulerianPoly_zero_zero_ne_X_mul_hirzebruchEulerianPoly`, `Polynomial.parametrizedEulerianPoly_zero_one_ne_hirzebruchEulerianPoly`: palindromic reversal duality $[X^k] A_m^{1 - \lambda} = [X^{m - k}] A_m^\lambda$ for $k \le m$, specializations at $\lambda = 0$ and $\lambda = 1$ to `Polynomial.hirzebruchEulerianPoly` for $m \ge 1$, and sharpness witnesses at $m = 0$.
- `PowerSeries.one_sub_X_pow_mul_sum_add_pow`, `PowerSeries.parametrizedEulerianPoly_mul_mk_choose`, `PowerSeries.parametrizedEulerianPoly_mul_invOneSubPow`, `PowerSeries.mk_add_pow_eq_parametrizedEulerianPoly_mul_inv`: formal power series generating identities for shifted power sums over commutative rings and fields for all $m \in \mathbb{N}$.
- `Polynomial.sum_coeff_parametrizedEulerianPoly_mul_choose`, `Polynomial.coeff_parametrizedEulerianPoly_eq_altSum`, `Polynomial.parametrizedEulerianPoly_eq_sum_altSum`: parametrized Worpitzky identity and explicit alternating-sum coefficient formula for $A_m^\lambda(X)$.
- `Polynomial.coeff_parametrizedEulerianPoly_nonneg`, `Polynomial.eval_parametrizedEulerianPoly_nonneg`, `Polynomial.coeff_parametrizedEulerianPoly_pos`, `Polynomial.eval_parametrizedEulerianPoly_pos`, `Polynomial.natDegree_parametrizedEulerianPoly_of_lt_one`, `Polynomial.forall_coeff_parametrizedEulerianPoly_nonneg_iff`: coefficient and evaluation nonnegativity for $\lambda \in [0, 1]$, strict interior positivity for $\lambda \in (0, 1)$, and sharpness / exact characterization of $[0, 1]$ over linearly ordered commutative rings.

**Literature-linked results**

- *theorem, related* — Complete characterization of coefficient nonnegativity across 0 ≤ λ ≤ 1 alongside two-term recurrence and factorial specialization at X = 1. (43 declarations; Brenti 1989; Carlitz 1959)

**Sources**: [Petersen 2015](https://doi.org/10.1007/978-1-4939-3091-3), *Eulerian Numbers*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Carlitz 1959](https://doi.org/10.1080/19300980.1959.12467624), *Eulerian Numbers and Polynomials*; [Brenti 1989](https://doi.org/10.1090/memo/0413), *Unimodal, log-concave and Pólya frequency sequences in combinatorics*


### Partial-Injection Cycle Splitting and Rising-Factorial Identity

`PaperLib.Combinatorics.Derangements.PartialInjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Derangements/PartialInjection.lean) · 3 public theorems · 8 definitions · 490 lines

Given a finite type `α`, a subset `s : Finset α`, and an injection `ψ : ↥s ↪ α`, this module splits every permutation `σ : Equiv.Perm α` extending `ψ` into its closed cycles inside `s` (`Equiv.Perm.closedCycleCount s ψ`) and an induced first-exit permutation on `{x : α // x ∉ s}` (`Equiv.Perm.permExtendInjEquiv s ψ`), proves the additive orbit-count law `Equiv.Perm.orbitCount_permExtendInjEquiv`, deduces the closed-cycle rising-factorial generating identity `Equiv.Perm.sum_pow_closedCycleCount_eq_ascPochhammer` by Pochhammer cancellation in `ℤ[X]`, and records sigma-fiber additivity `Equiv.Perm.closedCycleCount_sigma`.

**Main declarations**

- `Equiv.Perm.closedCycleCount`: number of closed cycles contained in `s` of `ψ : ↥s ↪ α`.
- `Equiv.Perm.permExtendInjEquiv`: canonical equivalence `{σ : Perm α // ∀ x : ↥s, σ x.1 = ψ x} ≃ Perm {x : α // x ∉ s}`.
- `Equiv.Perm.orbitCount_permExtendInjEquiv`: additive splitting `TauCeti.orbitCount σ.1 = closedCycleCount s ψ + TauCeti.orbitCount (permExtendInjEquiv s ψ σ)`.
- `Equiv.Perm.sum_pow_closedCycleCount_eq_ascPochhammer`: `∑ ψ : ↥s ↪ α, x ^ closedCycleCount s ψ = (ascPochhammer R s.card).eval (x + (|α| - |s|))`.
- `Equiv.Perm.closedCycleCount_sigma`: fiberwise additivity of `closedCycleCount` on `Σ i : ι, Fin (k i)`.

**Literature-linked results**

- *theorem, close match* — Additive orbit-count decomposition and rising-factorial Pochhammer generating identity supporting the Foata–Zeilberger Laguerre proof. (3 declarations; Foata & Zeilberger 1988; Even & Gillis 1976; de Médicis & Viennot 1994)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Wilf 1994](https://doi.org/10.1016/c2009-0-02369-1), *generatingfunctionology*; [Foata & Zeilberger 1988](https://doi.org/10.1137/0401043), *Laguerre Polynomials, Weighted Derangements, and Positivity*; [Even & Gillis 1976](https://doi.org/10.1017/s0305004100052154), *Derangements and Laguerre polynomials*; [de Médicis & Viennot 1994](https://doi.org/10.1006/aama.1994.1010), *Moments des q-Polynômes de Laguerre et la Bijection de Foata-Zeilberger*


### Full-Cycle Reciprocal Sums and Cycle-Cover Partitions of Derangements

`PaperLib.Combinatorics.Derangements.ReciprocalCycleSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Derangements/ReciprocalCycleSum.lean) · 15 public theorems · 5 definitions · 565 lines

Combinatorics of full cycles (`Equiv.Perm.fullCyclesFinset`) and cycle-cover partitions (`Equiv.Perm.IsCycleCoverPartition`) of derangements on finite types, and vanishing of reciprocal-difference cycle sums over fields.

**Main declarations**

- `Equiv.Perm.fullCyclesFinset`, `Equiv.Perm.fullCyclesFinset_def`, `Equiv.Perm.mem_fullCyclesFinset_iff`, `Equiv.Perm.mem_fullCyclesFinset_iff_isSpanningCycle`, `Equiv.Perm.fullCyclesFinset_eq_filter_isSpanningCycle`
- `Equiv.Perm.cycle_inv_diff_sum_eq_zero`, `Equiv.Perm.spanningCycle_inv_diff_sum_eq_zero`, `Matrix.cyclicSum_inv_diff_eq_zero`
- `Equiv.Perm.IsCycleCoverPartition`, `Equiv.Perm.isCycleCoverPartition_def`, `Equiv.Perm.isCycleCoverPartition_iff`, `Equiv.Perm.instDecidablePredIsCycleCoverPartition`, `Equiv.Perm.cycleSumOnFinset`, `Equiv.Perm.cycleSumOnFinset_def`, `Equiv.Perm.cycleSumOnFinset_apply`
- `Equiv.Perm.derangements_sign_inv_diff_sum_eq_sum_cycleCoverPartitions`, `Equiv.Perm.prod_sign_cycleCoverPartition_eq_one_iff_odd_card`, `Equiv.Perm.derangements_sign_one_inv_diff_sum_eq_sum_odd_cycleCoverPartitions`, `Equiv.Perm.derangements_sign_inv_diff_sum_eq_zero`

**Literature-linked results**

- *theorem, related* — Telescoping cyclic vanishing ∑ ∏ (x_{c(j)} - x_j)⁻¹ = 0 and sign-weighted cancellation over all derangements. (17 declarations; Stanley 1997; Foata & Schützenberger 1970)

**Sources**: [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Foata & Schützenberger 1970](https://doi.org/10.1007/bfb0060799), *Théorie Géométrique des Polynômes Eulériens*


### Right-to-Left Minimum Values, Type-2 Descents, Pure Excedances, Ear Peaks, and Inversion Tables

`PaperLib.Combinatorics.Derangements.RecordStatistics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Derangements/RecordStatistics.lean) · 103 public theorems · 27 definitions · 1,245 lines

This module develops combinatorial permutation statistics on `Equiv.Perm (Fin n)` extending `PaperLib.Equiv.Perm.leftToRightMaxima`, `Equiv.Perm.rightToLeftMinima`, `Equiv.Perm.exclusiveAntirecords`, `Equiv.Perm.cyclePeakSet`, `Equiv.Perm.excedanceSet`, `Equiv.Perm.deficiencySet`, `Equiv.Perm.descentSet`, and `Equiv.Perm.fixedPointFinset`:

1. **Right-to-left minimum counts and values**: boundary evaluations for `rightToLeftMinima`, `antirecordCount`, and `rminValueSet` (values at right-to-left minimum positions), together with the inversion identity `rminValueSet_eq_leftToRightMaxima_inv`.
2. **Descents of type 2**: `IsDescentTwoAt`, `descentTwoSet`, and `descentTwoCount` (positions that are simultaneously descents and left-to-right maxima), along with the record-gap characterization `castSucc_mem_descentTwoSet_iff`.
3. **Pure excedances and pure drops**: `IsPureExcedanceAt`, `pureExcedanceSet`, `pureExcedanceCount`, `IsPureDropAt`, `pureDropSet`, `pureDropCount`, crossing-free characterizations, and `Fin.revPerm` conjugation dualities.
4. **Exclusive antirecord cycle peaks and cycle counts**: `IsExclusiveAntirecordCyclePeakAt`, `earSet`, `earCount`, intersection identities with `cyclePeakSet` and `exclusiveAntirecords`, pure cycle count `pureCycleCount`, orbit-count decompositions for `TauCeti.orbitCount`, and the cycle-maximum characterization `IsCycleMaxAt`.
5. **Top-insertion and canonical inversion table bijection**: `insertTopAt`, `insertTopEquiv`, `inversionTableEquiv`, and the step recurrences for `descentTwoSet`, `rightToLeftMinima`, and `antirecordCount` under top insertion.

**Main declarations**

- `Equiv.Perm.last_mem_rightToLeftMinima`, `Equiv.Perm.antirecordCount`, `Equiv.Perm.rminValueSet`, `Equiv.Perm.rminValueSet_eq_leftToRightMaxima_inv`: antirecord counts and right-to-left minimum value sets.
- `Equiv.Perm.IsDescentTwoAt`, `Equiv.Perm.descentTwoSet`, `Equiv.Perm.descentTwoCount`, `Equiv.Perm.mem_descentTwoSet_iff_succ_notMem_leftToRightMaxima`, `Equiv.Perm.castSucc_mem_descentTwoSet_iff`: descents of type 2 and their record-adjacency characterization.
- `Equiv.Perm.IsPureExcedanceAt`, `Equiv.Perm.pureExcedanceSet`, `Equiv.Perm.pureExcedanceCount`, `Equiv.Perm.IsPureDropAt`, `Equiv.Perm.pureDropSet`, `Equiv.Perm.pureDropCount`, `Equiv.Perm.pureDropCount_revPerm_conj`: pure excedances, pure drops, and reversal conjugation duality.
- `Equiv.Perm.IsExclusiveAntirecordCyclePeakAt`, `Equiv.Perm.earSet`, `Equiv.Perm.earCount`, `Equiv.Perm.earSet_eq_cyclePeakSet_inter_exclusiveAntirecords`, `Equiv.Perm.earSet_eq_cyclePeakSet_inter_rightToLeftMinima`, `Equiv.Perm.pureCycleCount`, `Equiv.Perm.IsCycleMaxAt`, `Equiv.Perm.orbitCount_eq_pureCycleCount_add_fixedPointCount`, `Equiv.Perm.orbitCount_eq_card_filter_isCycleMaxAt`, `Equiv.Perm.pureCycleCount_eq_card_filter_isCycleMaxAt`: exclusive antirecord cycle peaks, pure-cycle and orbit decompositions, and cycle-maximum filters.
- `Equiv.Perm.insertTopAt`, `Equiv.Perm.insertTopEquiv`, `Equiv.Perm.inversionTableEquiv`, `Equiv.Perm.descentTwoSet_insertTopAt_last`, `Equiv.Perm.descentTwoSet_insertTopAt_castSucc`: top-element insertion, inversion-table bijection onto `Combinatorics.InversionSequence n`, and exact step recurrences for type-2 descents.

**Literature-linked results**

- *theorem, close match* — Recursive top-insertion transitions and entrywise inversion-table characterization. (103 declarations; Sokal & Zeng 2022; Françon & Viennot 1979; Corteel 2006; Steingrímsson 1994)

**Sources**: [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Sokal & Zeng 2022](https://doi.org/10.1016/j.aam.2022.102341), *Some multivariate master polynomials for permutations, set partitions, and perfect matchings, and their continued fractions*; [Françon & Viennot 1979](https://doi.org/10.1016/0012-365x(79)90182-1), *Permutations selon leurs pics, creux, doubles montées et double descentes, nombres d'euler et nombres de Genocchi*; [Steingrímsson 1994](https://doi.org/10.1006/eujc.1994.1021), *Permutation Statistics of Indexed Permutations*; [Corteel 2006](https://doi.org/10.1016/j.aam.2006.01.006), *Crossings and alignments of permutations*


### Refined Eulerian Numbers, Centrosymmetry, and the Mu–Welker Total Nonnegativity Conjecture

`PaperLib.Combinatorics.Derangements.RefinedEulerian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Derangements/RefinedEulerian.lean) · 55 public theorems · 6 definitions · 1,209 lines

Flags: 1 formalization caveat · states conjecture(s)

This module develops the refined Eulerian numbers `Nat.refinedEulerianNumber d i j` (denoted $A(d, i, j)$ by Brenti and Welker, *Math. Z.* 259 (2008), 849–865), which refine the classical Eulerian numbers `Nat.eulerianNumber d i` by simultaneously tracking the descent count and the final value of a permutation in `Equiv.Perm (Fin d)`. In geometric combinatorics, for $d \ge 2$ the square matrix `(A(d, i, j))_{0 ≤ i, j < d}` (`Nat.refinedEulerianMatrix`) represents the $h$-vector transformation matrix of barycentric subdivision on $(d - 2)$-dimensional simplicial complexes (Brenti and Welker, *Math. Z.* 259 (2008); Mu and Welker (2024)).

**Main declarations**

- `Equiv.Perm.refinedEulerianSet`, `Equiv.Perm.refinedEulerianSet_def`, `Equiv.Perm.mem_refinedEulerianSet_iff`, `Equiv.Perm.mem_refinedEulerianSet_succ_iff`, `Equiv.Perm.mem_refinedEulerianSet_iff_sub`, `Equiv.Perm.map_revPerm_mul_refinedEulerianSet`: the finset of permutations in `Perm (Fin d)` with `descentCount = i` and final value corresponding to `d - 1 - j`, together with value-reversal transport under `Fin.revPerm`.
- `Nat.refinedEulerianNumber`, `Nat.refinedEulerianNumber_def`, `Nat.refinedEulerianNumber_zero`, `Nat.refinedEulerianNumber_eq_zero_of_le_left`, `Nat.refinedEulerianNumber_eq_zero_of_le_right`, `Nat.refinedEulerianNumber_one`, `Nat.refinedEulerianNumber_one_zero_zero`: refined Eulerian numbers $A(d, i, j)$ and boundary/vanishing evaluations.
- `Nat.sum_refinedEulerianNumber_right`, `Nat.sum_refinedEulerianNumber_left`, `Nat.refinedEulerianNumber_zero_left`, `Nat.refinedEulerianNumber_pred_left`, `Nat.refinedEulerianNumber_sub`: row sums recovering `Nat.eulerianNumber`, column sums equal to $(d - 1)!$, top/bottom row evaluations, and centrosymmetry.
- `Nat.refinedEulerianNumber_succ`, `Nat.refinedEulerianNumber_eq_zero_iff`, `Nat.refinedEulerianNumber_pos_iff`, `Nat.refinedEulerianNumber_pos_of_lt`: the two-sum recurrence from $d$ to $d + 1$ and the exact zero and strict-positivity characterizations on $0 \le i, j < d$.
- `Nat.refinedEulerianMatrix`, `Nat.refinedEulerianMatrix_def`, `Nat.refinedEulerianMatrix_apply`, `Nat.refinedEulerianMatrix_apply_rev`, `Nat.refinedEulerianMatrix_submatrix_rev`, `Nat.refinedEulerianMatrix_one`, `Nat.refinedEulerianMatrix_two`, `Nat.refinedEulerianMatrix_three`, `Nat.refinedEulerianMatrix_four`, `Nat.isTotallyNonneg_refinedEulerianMatrix_zero`, `Nat.isTotallyNonneg_refinedEulerianMatrix_one`, `Nat.isTotallyNonneg_refinedEulerianMatrix_two`, `Nat.isTotallyNonneg_refinedEulerianMatrix_three`, `Nat.isTotallyNonneg_refinedEulerianMatrix_four`, `Nat.isTotallyNonneg_refinedEulerianMatrix_of_le_four`: the $d \times d$ refined Eulerian matrix, its `Fin.rev` centrosymmetry, explicit small-dimension evaluations, and proved total nonnegativity in dimensions $d \le 4$.
- `Nat.MuWelkerBarycentricTPConjecture`, `Nat.muWelkerBarycentricTPConjecture_def`, `Nat.muWelkerBarycentricTPConjecture_iff`, `Nat.muWelkerBarycentricTPConjecture_iff_int`, `Nat.muWelkerBarycentricTPConjecture_iff_five_le`: canonical `Prop` formulation of the Mu–Welker barycentric subdivision total nonnegativity conjecture over `ℝ` and `ℤ`.

**Literature-linked results**

- *theorem, close match* — Unconditional total nonnegativity of the refined Eulerian matrix for d ≤ 4 and equivalence of the Mu–Welker conjecture over ℝ, ℤ, and d ≥ 5. (55 declarations; Brenti & Welker 2007; Mu & Welker 2024; Mu, Wang & Zhu 2026)
- *conjecture, exact match* — Open Mu–Welker conjecture asserting total nonnegativity of the d×d refined Eulerian barycentric h-vector matrix for every d ≥ 1. (1 declaration; Mu & Welker 2024)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Petersen 2015](https://doi.org/10.1007/978-1-4939-3091-3), *Eulerian Numbers*; [Brenti & Welker 2007](https://doi.org/10.1007/s00209-007-0251-z), *f-Vectors of barycentric subdivisions*; [Mu & Welker 2024](https://doi.org/10.1007/s00026-024-00727-w), *Total Positivity and Two Inequalities by Athanasiadis and Tzanaki*; [Mu, Wang & Zhu 2026](https://doi.org/10.1016/j.disc.2026.115247), *On the totally positive matrices related to refined Eulerian numbers*


### Fixed-Point Sets, Rencontre Numbers, and Subfactorial Enumerations

`PaperLib.Combinatorics.Derangements.Rencontre` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Derangements/Rencontre.lean) · 73 public theorems · 5 definitions · 709 lines

This module develops the theory of fixed points (rencontres) of permutations on a finite type, derangement closure under inversion and conjugation, and the rencontre numbers $e_p(n)$ counting permutations in $\mathfrak{S}_n$ with exactly $p$ fixed points:

1. **Derangement algebra and finite-type fixed-point sets**: Over an arbitrary type $\alpha$, we record membership in `derangements` (`Equiv.Perm.mem_derangements`) and invariance under group inversion (`Equiv.Perm.inv_mem_derangements_iff`) and conjugation (`Equiv.Perm.conj_mem_derangements`, `Equiv.Perm.conj_mem_derangements_iff`), together with finite evaluations on `Fin 0`, `Fin 1`, and `Fin n`. Over a finite type $\alpha$, we define `Equiv.Perm.fixedPointFinset` and `Equiv.Perm.fixedPointCount`, relate them to `Function.fixedPoints` and `Equiv.Perm.support` via complementation, prove their behavior under the identity, inversion, and conjugation, establish sharp cardinality bounds, and characterize `derangements` via fixed-point sets, fixed-point counts, and full permutation support.
2. **Rencontre finsets and complement-restriction equivalence**: We define `Equiv.Perm.rencontres` for permutations with prescribed fixed-point count, establish boundary values and the fiberwise partition identity summing to $|\alpha|!$, exhibit non-vacuity and non-tautology witnesses on `Fin 3`, and construct the canonical equivalence `Equiv.Perm.fixedPointFinsetEquivDerangements` between permutations fixing $s$ and derangements of $\{x : \alpha \mid x \notin s\}$, deducing `Equiv.Perm.card_rencontres_eq_choose_mul_numDerangements`.
3. **Rencontre numbers, binomial-derangement sums, and alternating-sum formulas**: In `namespace Nat`, we define `Nat.rencontreNumber` ($e_p(n)$), prove boundary evaluations, the binomial-derangement decomposition $e_p(n) = \binom{n}{p} d_{n-p}$, the binomial convolution identities $\sum_{p=0}^n \binom{n}{p} d_{n-p} = \sum_{p=0}^n \binom{n}{p} d_p = n!$, the alternating-sum formulas for $d_n$ and $e_p(n)$ over any characteristic-zero field $K$ (and specialized to $\mathbb{Q}$ and $\mathbb{R}$), the vanishing of $e_{n-1}(n)$ for $n \ge 1$, and explicit evaluations for $n = 2$ and $n = 3$.

**Main declarations**

- `Equiv.Perm.mem_derangements`, `Equiv.Perm.inv_mem_derangements_iff`, `Equiv.Perm.conj_mem_derangements`, `Equiv.Perm.conj_mem_derangements_iff`, `Equiv.Perm.card_toFinset_derangements_fin`: membership, inversion and conjugation invariance, and `Fin n` cardinality for `derangements`.
- `Equiv.Perm.fixedPointFinset`, `Equiv.Perm.fixedPointCount`, `Equiv.Perm.fixedPointFinset_eq_compl_support`, `Equiv.Perm.fixedPointCount_add_card_support`, `Equiv.Perm.fixedPointCount_conj`, `Equiv.Perm.fixedPointCount_lt_card_sub_one_of_ne_one`, `Equiv.Perm.mem_derangements_iff_fixedPointFinset_eq_empty`, `Equiv.Perm.mem_derangements_iff_fixedPointCount_eq_zero`, `Equiv.Perm.mem_derangements_iff_support_eq_univ`, `Equiv.Perm.mem_derangements_iff_card_support_eq_card`: fixed-point finset and count of a permutation, support complementation, conjugation invariance, and characterizations of derangements.
- `Equiv.Perm.rencontres`, `Equiv.Perm.sum_card_rencontres`, `Equiv.Perm.fixedPointFinsetEquivDerangements`, `Equiv.Perm.card_rencontres_eq_choose_mul_numDerangements`: $p$-rencontre finsets, total sum $|\alpha|!$, canonical complement-restriction equivalence, and cardinality formula $\binom{|\alpha|}{p} d_{|\alpha| - p}$.
- `Nat.rencontreNumber`, `Nat.sum_rencontreNumber`, `Nat.rencontreNumber_eq_choose_mul_numDerangements`, `Nat.sum_choose_mul_numDerangements_sub`, `Nat.sum_choose_mul_numDerangements`: rencontre numbers $e_p(n)$ and binomial-subfactorial partition identities.
- `Nat.numDerangements_eq_factorial_mul_altSum_of_charZero`, `Nat.numDerangements_eq_factorial_mul_altSum_rat`, `Nat.numDerangements_eq_factorial_mul_altSum_real`, `Nat.rencontreNumber_eq_factorial_div_mul_altSum_of_charZero`, `Nat.rencontreNumber_eq_factorial_div_mul_altSum_rat`, `Nat.rencontreNumber_eq_factorial_div_mul_altSum_real`: alternating-sum formulas for $d_n$ and $e_p(n)$ over characteristic-zero fields, $\mathbb{Q}$, and $\mathbb{R}$.
- `Equiv.Perm.rencontres_sub_one_eq_empty`, `Equiv.Perm.fixedPointCount_ne_sub_one`, `Equiv.Perm.mem_derangements_or_eq_one_fin_two`, `Nat.rencontreNumber_sub_one`: vanishing of $(n - 1)$-rencontres for $n \ge 1$ and small-$n$ evaluations.

**Literature-linked results**

- *theorem, close match* — Inclusion–exclusion alternating-sum identities for subfactorials and rencontre numbers e_p(n) and vanishing at p = n - 1. (73 declarations; Comtet 1974; Stanley 1997)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*


### The Shareshian--Wachs Generating-Function Bridge

`PaperLib.Combinatorics.Derangements.ShareshianWachsBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Derangements/ShareshianWachsBridge.lean) · 31 public theorems · 11 definitions · 1,094 lines

Bridges `BarredLyndonBijection` and `ShareshianWachsMatrix` under standard Lean axioms.

**Main declarations**

- `Equiv.Perm.barredLetterWeight`, `Equiv.Perm.barredWordWeight`, `Equiv.Perm.permWordPairSeries`
- `Equiv.Perm.admLyndonUpTo`, `Equiv.Perm.truncEulerProd`, `Equiv.Perm.lyndonLogDerivSeries`, `Equiv.Perm.X_mul_derivative_permWordPairSeries`
- `Equiv.Perm.IsCyclicAdmissible`, `Equiv.Perm.ValidCyclicWord`, `Equiv.Perm.admLyndonRotateEquivValidCyclicWord`
- `Equiv.Perm.det_one_sub_smul_swTransferMatrix_mul_permWordPairSeries`, `Equiv.Perm.one_sub_sum_Icc_mul_permWordPairSeries`

**Literature-linked results**

- *theorem, close match* — Determinantal transfer-matrix bridge expressing the bivariate permutation–word generating series as H(z)/(1 - tz H(z)). (31 declarations; Shareshian & Wachs 2010; Shareshian & Wachs 2007; Shareshian & Wachs 2016)

**Sources**: [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Shareshian & Wachs 2010](https://doi.org/10.1016/j.aim.2010.05.009), *Eulerian quasisymmetric functions*; [Shareshian & Wachs 2007](https://doi.org/10.1090/s1079-6762-07-00172-2), *q-Eulerian polynomials: Excedance number and major index*; [Shareshian & Wachs 2016](https://doi.org/10.1016/j.aim.2015.12.018), *Chromatic quasisymmetric functions*


### Shareshian--Wachs $(q, t)$-Eulerian Polynomials and $q$-Exponential Generating Functions

`PaperLib.Combinatorics.Derangements.ShareshianWachsEulerian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Derangements/ShareshianWachsEulerian.lean) · 19 public theorems · 1 definitions · 570 lines

This module develops the Shareshian--Wachs $(q, t)$-Eulerian polynomials on the symmetric group `Equiv.Perm (Fin n)` via the joint distribution of the strict excedance count $\mathrm{exc}(\sigma)$ and the shifted major index $\mathrm{maj}(\sigma) - \mathrm{exc}(\sigma)$, proves the Shareshian--Wachs recurrence under standard Lean axioms (from `PaperLib.Combinatorics.Derangements.ShareshianWachsRecurrence`), and deduces the associated $q$-exponential generating function identities together with sharpness counterexamples.

**Main declarations**

- `Equiv.Perm.excedanceCount_le_majorIndex`: the sharp inequality $\mathrm{exc}(\sigma) \le \mathrm{maj}(\sigma)$ for every $\sigma \in \mathfrak{S}_n$, proved under standard Lean axioms.
- `Equiv.Perm.qEulerianPoly`: the Shareshian--Wachs $(q, t)$-Eulerian polynomial $A_n(q, t) = \sum_{\sigma \in \mathfrak{S}_n} q^{\mathrm{maj}(\sigma) - \mathrm{exc}(\sigma)} t^{\mathrm{exc}(\sigma)}$, with low-degree evaluations (`qEulerianPoly_zero`, `qEulerianPoly_one`, `qEulerianPoly_two`, `qEulerianPoly_three`), ring-homomorphism equivariance (`map_qEulerianPoly`), specializations at $q = 1$ (`qEulerianPoly_one_left`, `qEulerianPoly_one_left_eq_eulerianPoly`, `qEulerianPoly_one_left_eq_sum_eulerianNumber`) and $t = 0$ (`qEulerianPoly_zero_right`), and a direct verification of the Shareshian--Wachs recurrence for $n \le 3$ (`qEulerianPoly_rec_le_three`).
- `Equiv.Perm.not_qEulerianPoly_rec_without_sub_excedance`: unconditional sharpness witness at $n = 2$, $q = 2$, $t = 1$ showing that omitting the shift $-\mathrm{exc}(\sigma)$ violates the Shareshian--Wachs recurrence.
- `Equiv.Perm.shareshianWachs_qEulerianPoly_rec`: theorem proving the Shareshian--Wachs recurrence for $A_n(q, t)$ under standard Lean axioms via `shareshianWachs_qEulerianPoly_rec_aux` (J. Shareshian and M. L. Wachs, *Electron. Res. Announc. Amer. Math. Soc.* 13 (2007), 33--45, Theorem 1.2; *Adv. Math.* 225(6) (2010), 2921--2971, Theorem 4.2; *Adv. Math.* 295 (2016), 497--551).
- `Equiv.Perm.qEgf_qEulerianPoly_mul_eq`, `Equiv.Perm.qEgf_qEulerianPoly_one_rec`, `Equiv.Perm.qEgf_qEulerianPoly_one_mul_eq`, `Equiv.Perm.qEgf_qEulerianPoly_one_eq_invOfUnit`: $q$-exponential generating function identities for $A_n(q, t)$ and $A_n(q, 1)$ proved under standard Lean axioms.
- `Equiv.Perm.not_qEgf_qEulerianPoly_of_not_isUnit`: unconditional sharpness witness over $\mathbb{Z}/3\mathbb{Z}$ at $q = 1$, $t = 2$ showing that the generating function identity fails when positive $q$-integers fail to be units.

**Literature-linked results**

- *theorem, close match* — Shareshian–Wachs (q, t)-Eulerian recurrence, q-EGF rational factorization, q = 1 Eulerian specialization, and sharpness of the -exc shift. (19 declarations; Shareshian & Wachs 2007; Shareshian & Wachs 2010; Shareshian & Wachs 2016)

**Sources**: [Petersen 2015](https://doi.org/10.1007/978-1-4939-3091-3), *Eulerian Numbers*; [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Shareshian & Wachs 2007](https://doi.org/10.1090/s1079-6762-07-00172-2), *q-Eulerian polynomials: Excedance number and major index*; [Shareshian & Wachs 2010](https://doi.org/10.1016/j.aim.2010.05.009), *Eulerian quasisymmetric functions*; [Shareshian & Wachs 2016](https://doi.org/10.1016/j.aim.2015.12.018), *Chromatic quasisymmetric functions*


### The Shareshian--Wachs Transfer Matrix and Logarithmic-Derivative Identities

`PaperLib.Combinatorics.Derangements.ShareshianWachsMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Derangements/ShareshianWachsMatrix.lean) · 22 public theorems · 3 definitions · 801 lines

This module develops the purely algebraic transfer-matrix determinant identity, elementary Jacobi trace power-series formula over an arbitrary commutative ring, and logarithmic-derivative / Euler-factor equations associated with the Shareshian--Wachs transfer matrix, proved entirely under standard Lean axioms.

**Main declarations**

- `Matrix.swTransferMatrix`: the weighted transfer matrix $T_{a, b} = x_a \cdot (\text{if } a < b \text{ then } t \text{ else if } a = b \text{ then } 1 + t \text{ else } 1)$ over a linearly ordered index type $\alpha$ and a commutative ring $R$, with `Matrix.swTransferMatrix_def`, `Matrix.swTransferMatrix_apply`, and `Matrix.map_swTransferMatrix`.
- `Matrix.swElemPoly`, `Matrix.swHomogSeries`: the elementary factor $E(z) = \prod_a (1 - x_a z)$ and complete homogeneous series $H(z) = \prod_a (1 - x_a z)^{-1}$, together with `Matrix.swHomogSeries_mul_swElemPoly` and the composition coefficient formula `Matrix.coeff_swHomogSeries`.
- `Matrix.det_add_smul_vecMulVec_const_affine`: affine linearity of $\det(M + \lambda u \mathbf{1}^T)$ in $\lambda$ over an arbitrary commutative ring.
- `Matrix.one_sub_t_mul_det_one_sub_smul_swTransferMatrix`: the rank-one determinant identity $(1 - t) \det(I - z T) = E(z) - t E(tz)$.
- `Matrix.derivative_det_powerSeries`, `Matrix.X_mul_derivative_det_one_sub_smul`, `Matrix.X_mul_derivative_swElemPoly`: elementary Jacobi trace and logarithmic-derivative power-series identities valid over any commutative ring.
- `Matrix.det_one_sub_smul_swTransferMatrix_mul_eq_swElemPoly`: for an additively torsion-free commutative ring $R$, any formal power series $F$ with constant coefficient $1$ satisfying $z F' = F \sum_{k \ge 1} (\mathrm{tr}(T^k) - t^k \sum_a x_a^k) z^k$ satisfies $\det(I - z T) F(z) = E(tz)$.
- `Matrix.one_sub_sum_Icc_mul_eq_swHomogSeries`: when $1 - t$ is a non-zero-divisor in $R$, $(1 - \sum_{m \ge 2} (\sum_{r=1}^{m-1} t^r) h_m(x) z^m) F(z) = H(z)$.

**Literature-linked results**

- *theorem, close match* — Rank-one transfer-matrix determinant identity (1 - t) det(I - zT) = E(z) - t E(tz) and formal power-series logarithmic-derivative ODE solution. (22 declarations; Shareshian & Wachs 2010; Shareshian & Wachs 2016; Shareshian & Wachs 2007)

**Sources**: [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Shareshian & Wachs 2010](https://doi.org/10.1016/j.aim.2010.05.009), *Eulerian quasisymmetric functions*; [Shareshian & Wachs 2016](https://doi.org/10.1016/j.aim.2015.12.018), *Chromatic quasisymmetric functions*; [Shareshian & Wachs 2007](https://doi.org/10.1090/s1079-6762-07-00172-2), *q-Eulerian polynomials: Excedance number and major index*


### The Shareshian--Wachs $(q, t)$-Eulerian Recurrence

`PaperLib.Combinatorics.Derangements.ShareshianWachsRecurrence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Derangements/ShareshianWachsRecurrence.lean) · 6 public theorems · 1 definitions · 1,021 lines

This module proves the Shareshian--Wachs recurrence for the $(q, t)$-Eulerian polynomials over arbitrary commutative semirings under standard Lean axioms, by specializing the Barred-Lyndon / transfer-matrix generating-function identity `Equiv.Perm.one_sub_sum_Icc_mul_permWordPairSeries` at reversed $q$-power weights and comparing coefficients modulo $q^{d + 1}$.

**Main declarations**

- `Equiv.Perm.sum_finsuppAntidiag_pow_rev`: specialization of the complete homogeneous sum at $x_a = q^{M - 1 - a}$ to the Gaussian $q$-binomial coefficient $\binom{M + m - 1}{m}_q$.
- `Equiv.Perm.coeff_swHomogSeries_pow_rev`: coefficient evaluation of `Matrix.swHomogSeries` at $x_a = q^{M - 1 - a}$.
- `Equiv.Perm.coeff_permWordPairSeries_pow_rev`: coefficient evaluation of `Equiv.Perm.permWordPairSeries` at $x_a = q^{M - 1 - a}$ for $k \le M$.
- `Equiv.Perm.qBinom_mul_prod_Icc_one_sub`, `Equiv.Perm.prod_Icc_one_sub_eq_qBinom_mul`: characteristic-free $(q; q)_m$-factorizations of Gaussian $q$-binomial coefficients.
- `Equiv.Perm.shareshianWachs_qEulerianPoly_rec_aux`: the Shareshian--Wachs recurrence over any commutative semiring.

**Literature-linked results**

- *theorem, close match* — q-binomial specialization of symmetric homogeneous sums and coefficient-extraction proof of the Shareshian–Wachs recurrence. (6 declarations; Shareshian & Wachs 2010; Shareshian & Wachs 2007; Shareshian & Wachs 2016)

**Sources**: [Petersen 2015](https://doi.org/10.1007/978-1-4939-3091-3), *Eulerian Numbers*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Shareshian & Wachs 2010](https://doi.org/10.1016/j.aim.2010.05.009), *Eulerian quasisymmetric functions*; [Shareshian & Wachs 2007](https://doi.org/10.1090/s1079-6762-07-00172-2), *q-Eulerian polynomials: Excedance number and major index*; [Shareshian & Wachs 2016](https://doi.org/10.1016/j.aim.2015.12.018), *Chromatic quasisymmetric functions*


