# Int

Area `PaperLib.Data.Int` of DeepMind's PaperLib: 15 modules, 832 public theorems, 80 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArithmeticProgressionCover` | 22 | Interval Coverage by Arithmetic Progressions and the Crittenden–Vanden Eynden Theorem |
| `ChineseRemainder` | 10 | Generalized Finite-Family Chinese Remainder Theorem |
| `CoveringSystem` | 124 | Covering Systems of `ℤ` and the Mirsky–Newman Theorem |
| `DisjointCongruence` | 33 | Disjoint Congruence Moduli Sets and Extremal GCD Bounds |
| `FinsetCoveringBridge` | 48 | Finite Chinese Remainder Theorem, Arithmetic-Progression Intersections, and Covering Density |
| `GeneralizedCRT` | 61 | Generalized Chinese Remainder Theorem, Diagonal-Shift Orbits, and LCM-Preserving Divisors |
| `KPell` | 65 | Generalized $k$-Pell Sequences, Companion Matrices, and Dominant Real Roots |
| `KPellBinet` | 27 | Binet Formulas, Simple Roots, and Error Bounds for $k$-Generalized Pell Sequences |
| `LinearCongruence` | 110 | Euclidean Floor-Remainders and Integer Linear Congruences |
| `Lucas` | 48 | Bilateral Integer Lucas Numbers and Modular Periodicity |
| `LucasBinet` | 61 | Binet Formulas, Golden-Power Identities, and Koshy–Vajda Laws for Bilateral Lucas Numbers |
| `LucasBinetExt` | 17 | Binet, Reflection, Vajda, and Hoggatt Identities for Bilateral Lucas Numbers |
| `OddCovering` | 88 | Odd Covering Systems of `ℤ` and the Erdős–Selfridge Conjecture |
| `ResidueSystem` | 50 | Centered Residues, Balanced Radix Splitting, and Direct CRT |
| `SquarefreeDecomposition` | 68 | Signed Squarefree Decompositions and Congruence Invariance |

### Interval Coverage by Arithmetic Progressions and the Crittenden–Vanden Eynden Theorem

`PaperLib.Data.Int.ArithmeticProgressionCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Int/ArithmeticProgressionCover.lean) · 22 public theorems · 4 definitions · 479 lines

This module formalizes two-sided arithmetic progressions `a + dℤ` in `ℤ` (`Int.IsArithProg`), their equivalence with integer congruence classes (`Int.CongruenceClass`), the Crittenden–Vanden Eynden theorem under standard Lean axioms via the exponential shift-difference method of Balister, Bollobás, Morris, Sahasrabudhe, and Tiba (2020), and the dyadic partial cover (`Int.CongruenceClass.dyadicPartialCover`) witnessing sharpness of the interval length threshold `2 ^ k` at `2 ^ k - 1`.

**Main definitions**

- `Int.IsArithProg`: predicate characterizing two-sided (possibly degenerate) arithmetic progressions `A = {z : ℤ | ∃ t : ℤ, z = a + d * t}` in `ℤ`.
- `Int.CongruenceClass.dyadicPartialCover`: the `k` pairwise disjoint dyadic congruence classes `2 ^ s (mod 2 ^ (s + 1))` for `0 ≤ s < k`.

**Main results**

- `Int.isArithProg_iff_exists_congruenceClass`, `Int.CongruenceClass.isArithProg_setOf_covers`, `Int.IsArithProg.exists_congruenceClass`: exact correspondence between arithmetic progressions in `ℤ` and covered sets of `Int.CongruenceClass`, together with `Int.IsArithProg.nonempty`, `Int.not_isArithProg_empty`, `Int.isArithProg_singleton`, and `Int.isArithProg_univ`.
- `Int.CongruenceClass.coversAllInt_of_covers_Ico`, `Int.CongruenceClass.coversAllInt_of_covers_Icc_one`, `Int.CongruenceClass.coversAllInt_iff_covers_Icc_one`: Crittenden–Vanden Eynden theorem for lists of `k` congruence classes covering `[a, a + 2 ^ k)` or `[1, 2 ^ k]`.
- `Int.iUnion_eq_univ_of_isArithProg_of_Icc_subset`, `Int.crittenden_vanden_eynden`, `Int.crittenden_vanden_eynden_finset`: set-theoretic formulations for `Finite`-indexed families, `Fin k`-indexed families, and `Finset (Set ℤ)` families of arithmetic progressions.
- `Int.CongruenceClass.pairwise_disjoint_dyadicPartialCover`, `Int.CongruenceClass.covers_dyadicPartialCover_of_Icc`, `Int.CongruenceClass.not_covers_zero_dyadicPartialCover`, `Int.CongruenceClass.not_coversAllInt_dyadicPartialCover`: pairwise disjointness, coverage of `[1, 2 ^ k - 1]`, omission of `0`, and sharpness of the `2 ^ k` bound.

**Literature-linked results**

- *theorem, exact match* — If k arithmetic progressions (or congruence classes) in ℤ cover 2^k consecutive integers, then they cover all of ℤ (confirming Erdős's 1962 conjecture). (6 declarations; Crittenden & Vanden Eynden 1970)
- *theorem, close match* — Formalization follows the exponential shift-difference operator proof of Balister–Bollobás–Morris–Sahasrabudhe–Tiba (2020), together with the dyadic partial cover witnessing sharpness at 2^k - 1. (5 declarations; Balister, Bollobás, Morris et al. 2020)

**Sources**: [Crittenden & Vanden Eynden 1970](https://doi.org/10.1090/s0002-9939-1970-0258719-2), *Any n arithmetic progressions covering the first 2^n integers cover all integers*; [Balister, Bollobás, Morris et al. 2020](https://doi.org/10.1007/s10474-019-00980-z), *Covering intervals with arithmetic progressions*; [Guy 2004](https://doi.org/10.1007/978-0-387-26677-0), *Unsolved Problems in Number Theory*


### Generalized Finite-Family Chinese Remainder Theorem

`PaperLib.Data.Int.ChineseRemainder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Int/ChineseRemainder.lean) · 10 public theorems · 1 definitions · 270 lines

Extends `TauCeti.Data.Int.ChineseRemainder` (the two-modulus Bézout compatibility criterion) to arbitrary finite families of possibly non-coprime moduli:

1. `Nat.gcd_lcm_right` and `Nat.gcd_finset_lcm`: distributivity of `Nat.gcd` over `Nat.lcm` and `Finset.lcm`;
2. `Int.exists_forall_modEq_iff_pairwise_modEq_gcd`: an arbitrary finite system of integer congruences `x ≡ v i [ZMOD (m i : ℤ)]` (`i ∈ s`) is simultaneously solvable if and only if `v i ≡ v j [ZMOD (Nat.gcd (m i) (m j) : ℤ)]` for all `i ≠ j` in `s`;
3. `Int.existsUnique_modEq_lt_lcm_iff` and `Int.chineseRemainderFinset`: when every modulus in `s` is positive, pairwise compatibility is equivalent to the existence of a unique canonical solution in `[0, s.lcm m) ∩ ℤ` (plus `Int.existsUnique_modEq_lt_lcm_int_iff` for integer moduli `> 1`).

**Main declarations**

- `Nat.gcd_lcm_right`, `Nat.gcd_finset_lcm`: distributivity of `Nat.gcd` over `lcm`
- `Int.exists_forall_modEq_iff_pairwise_modEq_gcd`: general solvability criterion over `Finset ι`
- `Int.chineseRemainderFinset`, `Int.existsUnique_modEq_lt_lcm_iff`, `Int.existsUnique_modEq_lt_lcm_int_iff`: canonical solution in `[0, lcm)` and uniqueness
- `Int.exists_sol_four_six_ten_three_five_nine`, `Int.not_exists_sol_four_six_zero_one`: nontrivial non-coprime positive and sharpness witnesses

**Sources**: [Knuth 1981](https://openalex.org/W3021014091), *The Art of Computer Programming, Volume 2: Seminumerical Algorithms*; [Hardy, Wright, Heath-Brown & Silverman 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*


### Covering Systems of `ℤ` and the Mirsky–Newman Theorem

`PaperLib.Data.Int.CoveringSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Int/CoveringSystem.lean) · 124 public theorems · 18 definitions · 1,064 lines

This module develops periodic congruence classes over `ℤ` (`Int.CongruenceClass`, with signed representative `residue : ℤ` and `modulus : ℕ`), the unconditional Chinese Remainder Theorem characterization of disjointness, covering systems of `ℤ` and their harmonic density lower bound, disjoint (exact) covering systems across `ℤ_{>0}`, `ℕ`, `ℤ`, and `Fin M`, and the root-of-unity character-sum proof of the Mirsky–Newman–Davenport–Rado theorem.

**Main declarations**

- `Int.CongruenceClass`, `Int.CongruenceClass.canonicalResidue`, `Int.CongruenceClass.Covers`, `Int.CongruenceClass.Disjoint`: congruence classes `a (mod m)`, canonical residue in `ℕ`, unified `ℤ`-coverage (`z ≡ c.residue [ZMOD c.modulus]`), and disjointness.
- `Int.CongruenceClass.disjoint_iff_not_modEq_gcd`, `Int.CongruenceClass.disjoint_iff_emod_gcd_ne`, `Int.CongruenceClass.disjoint_iff_forall_nat`, `Int.CongruenceClass.Disjoint.one_lt_gcd`: unconditional Chinese Remainder Theorem disjointness criteria and GCD lower bound.
- `Int.CongruenceClass.coveredFinset`, `Int.CongruenceClass.coveredFinsetEquiv`, `Int.CongruenceClass.card_coveredFinset`, `Int.CongruenceClass.IsCoveringSystem`, `Int.CongruenceClass.IsCoveringSystem.one_le_sum_inv_moduli`: finite covered sets in `Fin M` with explicit quotient equivalence, covering systems of `ℤ`, and `1 ≤ ∑ (1 / mᵢ : ℚ)`.
- `Int.CongruenceClass.CoversUniquelyPosNat`, `Int.CongruenceClass.CoversUniquelyNat`, `Int.CongruenceClass.CoversUniquelyInt`, `Int.CongruenceClass.CoversUniquelyFin`, `Int.CongruenceClass.coversUniquelyDomains_tfae`: unique coverage across `ℤ_{>0}`, `ℕ`, `ℤ`, and `Fin M`, and their 4-way `List.TFAE` equivalence.
- `Int.CongruenceClass.IsDisjointCoveringSystem`, `Int.CongruenceClass.IsDisjointCoveringSystem.disjoint`, `Int.CongruenceClass.isDisjointCoveringSystem_iff_toFinset`, `Int.CongruenceClass.IsDisjointCoveringSystem.perm_iff`, `Int.CongruenceClass.IsDisjointCoveringSystem.sum_inv_moduli_eq_one`, `Int.CongruenceClass.sum_coveredFinset_pow_eq_ite`, `Int.CongruenceClass.sum_ite_dvd_modulus_eq_zero`, `Int.CongruenceClass.IsDisjointCoveringSystem.exists_ne_and_dvd_modulus`, `Int.CongruenceClass.IsDisjointCoveringSystem.not_nodup_moduli`, `Int.CongruenceClass.IsDisjointCoveringSystem.modulus_eq_of_sorted`, `Int.CongruenceClass.IsDisjointCoveringSystem.modulus_eq_of_append_two`: disjoint covering systems, unordered `Finset` characterization, exact harmonic density, character sums, and the Mirsky–Newman–Davenport–Rado theorem.

**Literature-linked results**

- *theorem, close match* — Formalizes disjoint (exact) covering systems, ∑ 1/m_i = 1, and the root-of-unity character-sum proof of the Mirsky–Newman–Davenport–Rado theorem that the largest modulus repeats in any nontrivial disjoint covering system. (7 declarations; Znám 1969)

**Sources**: [Erdős 1950](https://zbmath.org/?q=an:0041.36808), *On integers of the form 2^k + p and some related problems*; [Znám 1969](https://doi.org/10.1007/bf01350740), *On exactly covering systems of arithmetic sequences*; [Fraenkel 1973](https://doi.org/10.1016/0012-365x(73)90170-2), *A characterization of exactly covering congruences*; [Guy 2004](https://doi.org/10.1007/978-0-387-26677-0), *Unsolved Problems in Number Theory*


### Disjoint Congruence Moduli Sets and Extremal GCD Bounds

`PaperLib.Data.Int.DisjointCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Int/DisjointCongruence.lean) · 33 public theorems · 5 definitions · 486 lines

This module develops foundational definitions, bounds, small-argument evaluations, witnesses, and open problems around pairwise disjoint integer congruence classes with distinct bounded moduli or bounded pairwise greatest common divisors, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **The Erdős–Stein subexponential scale (`Int.CongruenceClass.erdosSteinScale`)**: the subexponential scale function $L(x) = \exp(\sqrt{\log x \cdot \log(\log x)})$ together with positivity, threshold strict inequality $L(x) > 1$ for $x > e$, and logarithmic identities.
2. **Disjoint moduli sets (`Int.CongruenceClass.IsDisjointModuliSet`)**: finite sets of positive moduli $Q \subseteq \mathbb{N}$ admitting residues $a(q) \in \mathbb{Z}$ such that the congruence classes $a(q) \pmod q$ ($q \in Q$) are pairwise disjoint, together with subset closure, pairwise $\gcd(q_1, q_2) > 1$, the lower bound $q \ge 2$ when $|Q| \ge 2$, and explicit witnesses $\{2, 4\}$ and $\{2, 3\}$.
3. **Extremal count (`Int.CongruenceClass.erdosSteinMaxCount`)**: the maximal cardinality $f(x)$ of a disjoint moduli set contained in $[2, \lfloor x \rfloor] \cap \mathbb{N}$, together with attainment, monotonicity, the upper bound $f(x) \le \lfloor x \rfloor - 1$, and exact small evaluations $f(1) = 0$, $f(2) = 1$, $f(3) = 1$, and $f(4) = 2$.
4. **Open problems and sharpness (`Int.CongruenceClass.ErdosSteinAsymptoticConjecture`, `Int.CongruenceClass.SunDisjointCongruenceConjecture`)**: the Erdős–Stein / de la Bretèche–Ford–Vandehey asymptotic formula $f(x) = x L(x)^{-1 + o(1)}$, Z.-W. Sun's conjecture $\max_{i < j} \gcd(m_i, m_j) \ge k$ for $k \ge 2$ pairwise disjoint congruence classes, its unconditional base case $k = 2$, and sharpness witnesses.

**Main definitions**

- `Int.CongruenceClass.erdosSteinScale`: the subexponential scale $L(x)$ on `ℝ`.
- `Int.CongruenceClass.IsDisjointModuliSet`: finite sets of positive moduli admitting pairwise disjoint congruence classes.
- `Int.CongruenceClass.erdosSteinMaxCount`: extremal cardinality $f(x)$ of a disjoint moduli set in $[2, \lfloor x \rfloor] \cap \mathbb{N}$.
- `Int.CongruenceClass.ErdosSteinAsymptoticConjecture`: the Erdős–Stein / de la Bretèche–Ford–Vandehey asymptotic conjecture $f(x) = x L(x)^{-1 + o(1)}$.
- `Int.CongruenceClass.SunDisjointCongruenceConjecture`: Z.-W. Sun's greatest-common-divisor lower bound conjecture for $k \ge 2$ pairwise disjoint congruence classes.

**Main results**

- `Int.CongruenceClass.erdosSteinScale_pos`, `Int.CongruenceClass.one_le_erdosSteinScale`, `Int.CongruenceClass.one_lt_erdosSteinScale`, `Int.CongruenceClass.log_erdosSteinScale`, `Int.CongruenceClass.sq_log_erdosSteinScale`: positivity, threshold growth, and log identities.
- `Int.CongruenceClass.isDisjointModuliSet_empty`, `Int.CongruenceClass.isDisjointModuliSet_singleton`, `Int.CongruenceClass.IsDisjointModuliSet.pos`, `Int.CongruenceClass.IsDisjointModuliSet.one_lt_gcd`, `Int.CongruenceClass.IsDisjointModuliSet.two_le_of_two_le_card`, `Int.CongruenceClass.IsDisjointModuliSet.subset`, `Int.CongruenceClass.isDisjointModuliSet_two_four`, `Int.CongruenceClass.not_isDisjointModuliSet_two_three`: structural criteria and concrete pair witnesses.
- `Int.CongruenceClass.card_le_erdosSteinMaxCount`, `Int.CongruenceClass.exists_isDisjointModuliSet_card_eq_erdosSteinMaxCount`, `Int.CongruenceClass.erdosSteinMaxCount_le_floor_sub_one`, `Int.CongruenceClass.erdosSteinMaxCount_mono`, `Int.CongruenceClass.erdosSteinMaxCount_one`, `Int.CongruenceClass.erdosSteinMaxCount_two`, `Int.CongruenceClass.erdosSteinMaxCount_three`, `Int.CongruenceClass.erdosSteinMaxCount_four`: attainment, monotonicity, and small evaluations.
- `Int.CongruenceClass.sunDisjointCongruence_two`, `Int.CongruenceClass.exists_not_pairwise_disjoint_gcd_lt`, `Int.CongruenceClass.exists_pairwise_disjoint_gcd_eq`: unconditional $k = 2$ base case of Sun's conjecture and sharpness witnesses.

**Sources**: [Hardy, Wright, Heath-Brown & Silverman 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*


### Finite Chinese Remainder Theorem, Arithmetic-Progression Intersections, and Covering Density

`PaperLib.Data.Int.FinsetCoveringBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Int/FinsetCoveringBridge.lean) · 48 public theorems · 1 definitions · 1,176 lines

This module bridges the finite-family non-coprime Chinese Remainder Theorem (`PaperLib.Data.Int.ChineseRemainder`) with the theory of two-sided arithmetic progressions and covering systems of `ℤ` (`PaperLib.Data.Int.ArithmeticProgressionCover` and `PaperLib.Data.Int.CoveringSystem`), proving all results under standard Lean axioms.

**Main results**

- **Finite Helly property and CRT intersection bridge**:
- `PaperLib.Data.Int.congruenceClass_disjoint_iff_set`, `PaperLib.Data.Int.mem_finsetInter_covers_iff`, `PaperLib.Data.Int.finsetInter_covers_nonempty_iff_pairwise_modEq_gcd`, `PaperLib.Data.Int.finsetInter_covers_nonempty_iff_pairwise_not_disjoint`: a finite intersection of congruence classes is nonempty if and only if every pair is compatible modulo the greatest common divisor of their moduli (equivalently, pairwise nondisjoint).
- `PaperLib.Data.Int.helly_arithProg_finset`, `PaperLib.Data.Int.isArithProg_finsetInter_covers_iff`, `PaperLib.Data.Int.isArithProg_finsetInter_iff`: the finite Helly property for two-sided arithmetic progressions in `ℤ` (including degenerate singletons with step `0`).
- `PaperLib.Data.Int.arithProg_finsetInter_chineseRemainderFinset_iff`: a finite intersection of positive-modulus congruence classes is an arithmetic progression if and only if pairwise gcd-compatibility holds, in which case it equals the progression anchored at `Int.chineseRemainderFinset` with step equal to the finset `lcm`.
- **Canonical `[0, lcm)` window characterization**:
- `PaperLib.Data.Int.chineseRemainderFinset_canonicalIco_lcm_simp`: the set of simultaneous solutions in `Finset.Ico 0 (s.lcm m)` is the singleton `{(Int.chineseRemainderFinset s m hm v hcompat).1}`.
- Coherence lemmas across subsets and insertions (`chineseRemainderFinset_eq_of_subset_modEq`, `chineseRemainderFinset_insert_modEq`) and cardinality counting in `[0, lcm)`.
- **Distributivity of `Nat.gcd` over `Finset.lcm` and coprime splitting**:
- `PaperLib.Data.Int.gcdFinsetLcm_distributive_coprimeSplit_simp`: for coprime `b₁, b₂`, `Nat.gcd (b₁ * b₂) (s.lcm f)` splits as the product of the two distributed finset `lcm`s.
- Coprimality characterizations (`coprime_finsetLcm_left_iff`, `coprime_finsetLcm_right_iff`), coprime-component pruning (`gcd_finsetLcm_union_of_coprime_left`, `gcd_finsetLcm_filter_not_coprime`), and `finsetLcm_eq_prod_of_pairwise_coprime`.
- **Periodic `lcm`-window counting, quantitative rational density, and exact-cover criteria**:
- Exact counts over intervals of length divisible by `m` (`card_filter_covers_Ico_eq_of_dvd`, `card_filter_covers_Ico_mul_lcm`), general `N / m` vs `N / m + 1` bounds (`card_filter_covers_Ico_bounds`), and strict rational density error `< 1 / N` (`rationalDensity_covers_Ico_err_lt`) and `< s.card / N` for pairwise disjoint families (`disjointUnion_rationalDensity_Ico_err_lt`).
- `PaperLib.Data.Int.coveringSystem_reciprocalModulusSum_ge_one`: every finite positive-modulus covering system satisfies `1 ≤ ∑ i ∈ s, 1 / m_i`.
- `PaperLib.Data.Int.disjointArithProgCover_lcmDensity_exact_one`: a covering system is pairwise disjoint if and only if `∑ i ∈ s, 1 / m_i = 1`, with list equivalences (`listCoveringSystem_sum_inv_moduli_eq_one_iff_pairwise_disjoint`) and Crittenden–Vanden Eynden finite-prefix bridges (`coversAllInt_finset_of_covers_Icc_two_pow`, `coveringSystem_reciprocalModulusSum_ge_one_of_covers_Icc_two_pow`, `disjointArithProgCover_lcmDensity_exact_one_of_covers_Icc_two_pow`).

**Sources**: [Hardy, Wright, Heath-Brown & Silverman 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*


### Generalized Chinese Remainder Theorem, Diagonal-Shift Orbits, and LCM-Preserving Divisors

`PaperLib.Data.Int.GeneralizedCRT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Int/GeneralizedCRT.lean) · 61 public theorems · 4 definitions · 990 lines

This module develops reusable arithmetic infrastructure around the generalized Chinese Remainder Theorem for possibly non-coprime moduli, diagonal-shift congruence orbits on product residue rings, the canonical prime-valuation decomposition of pairs of positive integers governing `lcm`-preserving divisors, largest proper divisors via minimal prime factors, and a `2`-adic congruence bridge. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `Int.generalizedCRT`: canonical Bézout-reduced representative in `ℕ` for a simultaneous pair of congruences `x ≡ a₁ [ZMOD m]` and `x ≡ a₂ [ZMOD n]`.
- `Nat.eqValPart`, `Nat.gtValPart`, `Nat.ltValPart`: canonical pairwise coprime prime-valuation parts splitting `m`, `n`, `Nat.gcd m n`, and `Nat.lcm m n`.

**Main results**

- `Int.exists_modEq_and_modEq_iff_gcd_dvd`, `Int.modEq_and_modEq_iff_modEq_lcm_nat`, `Int.existsUnique_modEq_and_modEq`: solvability criterion `gcd(m, n) ∣ a₁ - a₂`, uniqueness modulo `lcm(m, n)`, and unique representative in `[0, lcm(m, n))` for `m, n > 0`.
- `Int.exists_add_modEq_iff_gcd_dvd`, `Int.existsUnique_add_modEq_zero_left`, `Int.existsUnique_add_modEq_zero_right`: solvability of diagonal-shift congruences and unique canonical orbit representatives `(0, r)` and `(r, 0)` with `r < gcd(m, n)`.
- `Nat.lcm_eq_lcm_and_lcm_eq_lcm_iff`, `Nat.lcm_eq_lcm_and_lcm_eq_lcm_iff_exists_dvd`, `Nat.forall_lcm_eq_imp_eq_lcm_iff`: prime-valuation characterization, parametric classification, and uniqueness criterion for `lcm`-preserving divisors.
- `Nat.div_minFac_dvd_and_lt`, `Nat.le_div_minFac_of_dvd_of_lt`, `Nat.dvd_div_minFac_iff`, `Nat.dvd_div_minFac_of_dvd_of_lt_of_isPrimePow`, `Nat.not_forall_dvd_div_minFac`: sharp largest proper divisor bound `k ≤ m / m.minFac`, exact divisibility criteria, and composite counterexample `(m, k) = (12, 4)`.
- `Int.two_pow_factorization_dvd_sub_of_modEq`: `2`-adic valuation transfer across coprime moduli.

**Sources**: [Hardy, Wright, Heath-Brown & Silverman 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; Graham, Knuth & Patashnik 1994, *Concrete Mathematics: A Foundation for Computer Science*


### Generalized $k$-Pell Sequences, Companion Matrices, and Dominant Real Roots

`PaperLib.Data.Int.KPell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Int/KPell.lean) · 65 public theorems · 8 definitions · 874 lines

Flags: 2 formalization caveats

This module develops the algebraic and real-analytic foundations of $k$-generalized Pell sequences `P : ℤ → ℤ` (`Int.IsKPellSequence`, `Int.kPellStdSeq`), their `k × k` companion matrix transition (`Int.kPellCompanionMatrix`, `Int.kPellStateVec`) and homogeneous `LinearRecurrence` representation (`Int.kPellLinearRecurrence`), the characteristic polynomial `Ψ_k(X) = X^k - 2 X^{k-1} - ∑_{j=0}^{k-2} X^j` for `k ≥ 1` with `Ψ_0(X) = 1` (`Int.kPellCharPoly`), its agreement with `LinearRecurrence.charPoly`, the unique positive dominant real root `α(k) ∈ [1 + √2, φ²)` (`Int.kPellRoot`), and the exponential upper bound `P_n ≤ α(k)^{n - 1}` (`Int.IsKPellSequence.le_kPellRoot_zpow_sub_one`).

**Main declarations**

- `Real.goldenRatio_quad_eq_zero`, `Real.goldenRatio_sq_eq`, `Real.one_lt_goldenRatio_sq`: quadratic identity `(φ²)² - 3 φ² + 1 = 0`, explicit radical form `φ² = (3 + √5) / 2`, and lower bound `1 < φ²` for the squared golden ratio.
- `Finset.sum_Icc_two_eq_add_shift`: interval-sum splitting identity for `Finset.Icc 2 k` (`2 ≤ k`) peeling off the initial `j = 2` term and shifting indices.
- `Int.IsKPellSequence`, `Int.kPellStdAux`, `Int.kPellStdSeq`, `Int.isKPellSequence_iff_eq_kPellStdSeq`: predicate for `k`-generalized Pell sequences, strong recursive construction of the canonical sequence `P^{(k)}`, and uniqueness characterization.
- `Int.kPellStateVec`, `Int.kPellCompanionMatrix`, `Int.IsKPellSequence.kPellCompanionMatrix_mulVec_kPellStateVec`, `Int.IsKPellSequence.kPellCompanionMatrix_pow_mulVec_kPellStateVec`: `k`-dimensional state vector, companion matrix `M_k`, and single-step and iterated transition formulas.
- `Int.kPellLinearRecurrence`, `Int.kPellCharPoly`, `Int.charPoly_kPellLinearRecurrence`, `Int.sub_one_mul_kPellCharPoly`, `Int.derivative_sub_one_mul_kPellCharPoly`, `Int.IsKPellSequence.isSolution_kPellLinearRecurrence`: order-`k` linear recurrence, monic degree-`k` characteristic polynomial `Ψ_k(X)`, `(X - 1) Ψ_k(X)` factorization and formal derivative, and solution bridge.
- `Int.kPellRoot`, `Int.aeval_kPellRoot`, `Int.kPellRoot_unique`, `Int.one_add_sqrt_two_le_kPellRoot`, `Int.kPellRoot_lt_goldenRatio_sq`, `Int.IsKPellSequence.le_kPellRoot_zpow_sub_one`: unique positive real root `α(k)` of `Ψ_k(X)`, its enclosure `[1 + √2, φ²)`, and the exponential growth bound `P_n ≤ α(k)^{n - 1}`.

**Sources**: [Bravo, Herrera & Luca 2021](https://doi.org/10.21136/mb.2020.0098-19), *On a generalization of the Pell sequence*; [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*


### Binet Formulas, Simple Roots, and Error Bounds for $k$-Generalized Pell Sequences

`PaperLib.Data.Int.KPellBinet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Int/KPellBinet.lean) · 27 public theorems · 4 definitions · 813 lines

This module develops the exact Binet representation and uniform dominant-term approximation theory for $k$-generalized Pell sequences $P : \mathbb{Z} \to \mathbb{Z}$, building on `PaperLib.Data.Int.KPell`. Over any field $F$ we introduce the Binet rational function $f_k(x) = \frac{x - 1}{(k + 1)x^2 - 3kx + k - 1}$ (`Int.kPellBinetCoeff`), prove the dominant-root enclosure $0 < 0.276 < f_k(\alpha(k)) < 1/2$, and establish the uniform error bound $|P_n - f_k(\alpha(k))\alpha(k)^n| < 1/2$ for all $n \in \mathbb{Z}$ (`Int.IsKPellSequence.abs_sub_kPellBinetCoeff_mul_zpow_lt_half`) via the convex-combination residual (`Int.kPellBinetError`, `Int.kPellBinetResidual`). We then prove that all $k$ complex roots of $\Psi_k(X)$ are simple (`Int.aeval_derivative_kPellCharPoly_ne_zero`, `Int.separable_map_complex_kPellCharPoly`), identify `Matrix.charpoly` of `Int.kPellCompanionMatrix` with `Int.kPellCharPoly` (`Int.charpoly_kPellCompanionMatrix`), derive the Euler–Lagrange partial-fraction sum (`Int.sum_pow_div_aeval_derivative_kPellCharPoly`), and prove the unconditional integer-indexed and natural-indexed Binet power-sum formulas (`Int.IsKPellSequence.eq_sum_kPellBinetCoeff_mul_zpow`, `Int.IsKPellSequence.eq_kPellBinetSum_kPellBinetCoeff`).

**Main declarations**

- `Int.kPellBinetCoeff`, `Int.kPellBinetCoeff_eq_alt`, `Int.kPellBinetCoeff_kPellRoot_pos`, `Int.kPellBinetCoeff_kPellRoot_lt`, `Int.kPellBinetCoeff_kPellRoot_gt`: field-polymorphic Binet rational function $f_k(x)$ and its enclosure $(0.276, 1/2)$ at $\alpha(k)$.
- `Int.kPellBinetError`, `Int.kPellBinetResidual`, `Int.IsKPellSequence.abs_sub_kPellBinetCoeff_mul_zpow_lt_half`: dominant Binet approximation error, convex-combination residual, and uniform $< 1/2$ error bound across $\mathbb{Z}$.
- `Int.sub_one_mul_aeval_derivative_kPellCharPoly`, `Int.aeval_derivative_kPellCharPoly_ne_zero`, `Int.nodup_roots_map_complex_kPellCharPoly`, `Int.separable_map_complex_kPellCharPoly`, `Int.exists_kPellRootEnumeration`: derivative identity at roots of $\Psi_k(X)$, simplicity and separability of complex roots, and injective root enumeration with $\alpha_0 = \alpha(k)$.
- `Int.map_kPellCharPoly_eq_nodal`, `Int.kPellCompanionMatrix_map_mulVec_geom`, `Int.charpoly_kPellCompanionMatrix`, `Int.aeval_derivative_kPellCharPoly_eq_prod_sub`, `Int.sum_pow_div_aeval_derivative_kPellCharPoly`, `Int.kPellBinetCoeff_eq_pow_div_aeval_derivative`: nodal factorization, companion eigenvector and characteristic polynomial identity, Euler–Lagrange partial fractions, and derivative formula for $f_k(z)$.
- `Int.kPellBinetSum`, `Int.kPellBinetSum_recurrence`, `Int.IsKPellSequence.eq_kPellBinetSum_of_initial`, `Int.IsKPellSequence.eq_sum_kPellBinetCoeff_mul_zpow`, `Int.IsKPellSequence.eq_kPellBinetSum_kPellBinetCoeff`: Binet power sums and unconditional Binet formulas for $n \ge 2 - k$ and $n \in \mathbb{N}$.

**Literature-linked results**

- *theorem, exact match* — Exact Binet power-sum representation P_n = ∑ f_k(α_i) α_i^n with f_k(x) = (x - 1)/((k + 1)x^2 - 3kx + k - 1), simplicity of all k complex roots, enclosure 0.276 &lt; f_k(α(k)) &lt; 1/2, and uniform dominant-term approximation |P_n - f_k(α(k)) α(k)^n| &lt; 1/2. (9 declarations; Bravo, Herrera & Luca 2021)

**Sources**: [Bravo, Herrera & Luca 2021](https://doi.org/10.21136/mb.2020.0098-19), *On a generalization of the Pell sequence*; [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*


### Euclidean Floor-Remainders and Integer Linear Congruences

`PaperLib.Data.Int.LinearCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Int/LinearCongruence.lean) · 110 public theorems · 3 definitions · 899 lines

Flags: 1 formalization caveat

This module develops the arithmetic theory of Euclidean floor-remainders over `ℤ` and general affine congruences `(a * x + b) % k = c % k`:

1. Rational floor quotients `⌊(a : ℚ) / (k : ℚ)⌋` vs `Int.ediv` / `Int.emod` for `0 < k`, sharpness at negative moduli, interval bounds, affine/negation/iterated remainder laws, and coprime cancellation modulo `k`;
2. Solvability (`Int.IsLinearCongruenceSolvable`), GCD criterion `(Int.gcd a k : ℤ) ∣ c - b`, explicit Bézout solutions, decidability, and integer coset `x₀ + ℤ · (k / Int.gcd a k)`;
3. Canonical solutions `Int.linearCongruenceSolutions` in `[0, k) ∩ ℤ` and minimal solution `Int.minLinearCongruenceSol`, with step bound `< k / Int.gcd a k`, remainder formula, progression decomposition, and cardinality `Int.gcd a k`;
4. Unique canonical solvability under coprimality (`Int.existsUnique_nonneg_lt_and_dvd_mul_sub`) and complementary shift symmetry `x₀ + x₀' + 1 = k` when `b + c ≡ a [ZMOD k]`.

**Main declarations**

- `Int.floor_ratCast_div_eq_ediv`, `Int.sub_mul_floor_ratCast_div_eq_emod`, `Int.floor_ratCast_div_ne_ediv_neg_two`, `Int.sub_mul_floor_ratCast_div_ne_emod_neg_two`: rational floor quotient/remainder bridge for `0 < k` and sharpness at negative moduli
- `Int.neg_emod_eq_sub`, `Int.mul_emod_eq_emod_iff_of_gcd_eq_one`, `Int.mul_emod_eq_zero_iff_of_gcd_eq_one`: remainder negation and coprime cancellation laws
- `Int.IsLinearCongruenceSolvable`, `Int.isLinearCongruenceSolvable_iff_gcd_dvd`, `Int.setOf_linear_emod_eq_emod_eq`: solvability predicate, GCD criterion, and integer coset
- `Int.linearCongruenceSolutions`, `Int.minLinearCongruenceSol`, `Int.linearCongruenceSolutions_eq_image_range`, `Int.card_linearCongruenceSolutions`: canonical solution `Finset`, minimal nonnegative solution, progression decomposition, and cardinality
- `Int.existsUnique_linear_emod_eq_emod_of_gcd_eq_one`, `Int.existsUnique_nonneg_lt_and_dvd_mul_sub`, `Int.add_minLinearCongruenceSol_add_one_eq_of_modEq`: coprime uniqueness in `[0, k)` and complementary shift identities

**Sources**: [Hardy, Wright, Heath-Brown & Silverman 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; Graham, Knuth & Patashnik 1994, *Concrete Mathematics: A Foundation for Computer Science*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*


### Bilateral Integer Lucas Numbers and Modular Periodicity

`PaperLib.Data.Int.Lucas` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Int/Lucas.lean) · 48 public theorems · 1 definitions · 513 lines

This module extends the companion Lucas sequence `Nat.lucas : ℕ → ℕ` (`L_0 = 2`, `L_1 = 1`, `L_{n + 2} = L_n + L_{n + 1}`) across all integers as `Int.lucas : ℤ → ℤ` alongside the bilateral Fibonacci sequence `Int.fib : ℤ → ℤ`. We establish reflection symmetry (`lucas_neg_natCast`, `lucas_neg`), everywhere non-vanishing (`lucas_ne_zero`), linear Fibonacci–Lucas bridges (`lucas_eq_two_mul_fib_add_one_sub_fib`, `two_mul_fib_add_one`, `lucas_eq_fib_sub_one_add_fib_add_one`) and the bilateral recurrence (`lucas_add_two`), bilateral norm, addition, subtraction, duplication, strict even-index positivity, and period-`3` greatest-common-divisor identities, and McDaniel's bilateral congruence modulo `lucas (2 * k)` together with negative-index benchmarks and sharpness of the odd-multiplier hypothesis.

**Main declarations**

- `Int.lucas`: the bilateral integer Lucas sequence extending `Nat.lucas` with `lucas 0 = 2`, `lucas 1 = 1`, and `lucas (n + 2) = lucas n + lucas (n + 1)` for all `n : ℤ`.
- `Int.lucas_neg_natCast`, `Int.lucas_neg`, `Int.natAbs_lucas`, `Int.lucas_ne_zero`: reflection symmetry `lucas (-n) = if Even n then lucas n else -lucas n`, absolute-value agreement with `Nat.lucas`, and universal non-vanishing `lucas n ≠ 0`.
- `Int.lucas_eq_two_mul_fib_add_one_sub_fib`, `Int.two_mul_fib_add_one`, `Int.lucas_eq_fib_sub_one_add_fib_add_one`, `Int.lucas_add_two`: linear Fibonacci–Lucas bridges and bilateral second-order recurrence over `ℤ`.
- `Int.lucas_sq_sub_five_mul_fib_sq`, `Int.two_mul_fib_add`, `Int.two_mul_lucas_add`, `Int.two_mul_fib_sub`, `Int.two_mul_lucas_sub`, `Int.fib_two_mul_eq_fib_mul_lucas`, `Int.two_mul_lucas_two_mul`, `Int.lucas_two_mul`, `Int.lucas_two_mul_pos`, `Int.gcd_fib_lucas`, `Int.isCoprime_fib_lucas_iff`: bilateral norm, addition, subtraction, duplication, even-index positivity `0 < lucas (2 * n)`, and period-`3` coprimality dichotomy.
- `Int.fib_add_four_mul`, `Int.fib_add_four_mul_modEq`, `Int.fib_add_eight_mul_modEq`, `Int.fib_add_eight_mul_mul_modEq`, `Int.fib_two_mul_mul_add_modEq_of_emod_four_eq_one`, `Int.fib_two_mul_mul_add_modEq_of_emod_four_eq_three`, `Int.fib_two_mul_mul_add_modEq_ite`: anti-periodicity of half-period `4 * k`, periodicity of period `8 * k`, and McDaniel's bilateral congruence modulo `lucas (2 * k)`.

**Sources**: [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Vajda 1989](https://openalex.org/W2004487546), *Fibonacci and Lucas Numbers, and the Golden Section: Theory and Applications*; [Lucas 1878](https://doi.org/10.2307/2369308), *Théorie des fonctions numériques simplement périodiques*


### Binet Formulas, Golden-Power Identities, and Koshy–Vajda Laws for Bilateral Lucas Numbers

`PaperLib.Data.Int.LucasBinet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Int/LucasBinet.lean) · 61 public theorems · 0 definitions · 740 lines

Extending the bilateral companion Lucas sequence `Int.lucas : ℤ → ℤ` from `PaperLib.Data.Int.Lucas` and the natural Binet identity `PaperLib.Real.coe_lucas_eq` from `PaperLib.NumberTheory.LucasLehmer.LucasNumber`, this module establishes supplementary small values, positivity, signed reflection, Cassini's Lucas identity, and period-`3` parity; the bilateral real Binet formula `(Int.lucas n : ℝ) = φ ^ n + ψ ^ n`, de Moivre–Lucas power decompositions, quadratic golden-power factorizations, and Koshy's mixed Fibonacci–golden shift identities; and the two-parameter Koshy–Vajda Fibonacci–Lucas product, shift-sum, and bilinear addition identities over `ℝ`, `ℤ`, `ℕ`, and arbitrary division rings.

**Main results**

- `PaperLib.Real.coe_intLucas_eq`, `PaperLib.Real.goldenRatio_zpow_eq_intLucas_add_intFib_mul_sqrt_five_div_two`, `PaperLib.Real.goldenConj_zpow_eq_intLucas_sub_intFib_mul_sqrt_five_div_two`: bilateral Binet formula for `Int.lucas` and de Moivre–Lucas golden-power decompositions.
- `PaperLib.Real.goldenRatio_zpow_two_mul_add_neg_one_zpow_succ`, `PaperLib.Real.goldenRatio_zpow_two_mul_add_neg_one_zpow`, `PaperLib.Real.goldenConj_zpow_two_mul_add_neg_one_zpow_succ`, `PaperLib.Real.goldenConj_zpow_two_mul_add_neg_one_zpow` (with `ℕ`-exponent specializations): quadratic golden-power factorizations in terms of `Int.fib` and `Int.lucas`.
- `PaperLib.Real.intFib_mul_goldenRatio_zpow_sub_intFib_add`, `PaperLib.Real.intFib_add_sub_goldenConj_zpow_mul_intFib` (with `ℕ`-indexed specializations): Koshy's mixed Fibonacci–golden shift identities.
- `PaperLib.Int.fib_sq_add_neg_one_pow_natAbs_mul_fib_sq`, `PaperLib.Int.coe_fib_sq_add_neg_one_zpow_mul_fib_sq`, `PaperLib.Int.fib_add_add_neg_one_pow_mul_fib_sub`, `PaperLib.Int.fib_add_add_neg_one_pow_succ_mul_fib_sub`, `PaperLib.Int.lucas_mul_fib_add_fib_mul_lucas`, `PaperLib.Int.lucas_add_add_neg_one_pow_mul_lucas_sub`, `PaperLib.Int.lucas_add_add_neg_one_pow_succ_mul_lucas_sub`, `PaperLib.Int.lucas_mul_lucas_add_five_mul_fib_mul_fib` (with `ℝ`, `ℤ`-parity, `[DivisionRing R]`, and `ℕ` specializations): Koshy–Vajda two-parameter Fibonacci–Lucas identities.
- `PaperLib.Int.lucas_add_one_mul_lucas_sub_one_sub_lucas_sq`, `PaperLib.Int.even_lucas_iff_three_dvd`, `PaperLib.Int.lucas_neg_eq_neg_one_pow_mul`, `PaperLib.Int.coe_lucas_neg`: bilateral Cassini identity, period-`3` parity, and signed reflection laws.

**Sources**: [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Vajda 1989](https://openalex.org/W2004487546), *Fibonacci and Lucas Numbers, and the Golden Section: Theory and Applications*; Graham, Knuth & Patashnik 1994, *Concrete Mathematics: A Foundation for Computer Science*


### Binet, Reflection, Vajda, and Hoggatt Identities for Bilateral Lucas Numbers

`PaperLib.Data.Int.LucasBinetExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Int/LucasBinetExt.lean) · 17 public theorems · 0 definitions · 277 lines

This module complements `PaperLib.Data.Int.Lucas` with division-ring sign-power reflection identities for `Int.fib` and `Int.lucas`, the bilateral Binet formula for `Int.lucas`, Vajda's four signed addition–subtraction identities and three quadratic product-to-sum linearization formulas over `ℤ`, and Hoggatt's four mixed Fibonacci–Lucas golden-ratio power-shift identities over `ℝ`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `Int.coe_negOnePow_zpow`: evaluation of `((n.negOnePow : ℤ) : R)` as `(-1 : R) ^ n` over any division ring `R`.
- `Int.fib_neg_eq_neg_negOnePow_mul`, `Int.lucas_neg_eq_negOnePow_mul`, `Int.coe_fib_neg_zpow`, `Int.coe_lucas_neg_zpow`: signed reflection identities for `Int.fib` and `Int.lucas` over `ℤ` and over any division ring `R`.
- `Int.fib_add_add_negOnePow_mul_fib_sub`, `Int.fib_add_sub_negOnePow_mul_fib_sub`, `Int.lucas_add_add_negOnePow_mul_lucas_sub`, `Int.lucas_add_sub_negOnePow_mul_lucas_sub`: Vajda's four signed addition–subtraction identities over `ℤ`.
- `Int.five_mul_fib_add_mul_fib_add`, `Int.lucas_add_mul_fib_add`, `Int.lucas_add_mul_lucas_add`: Vajda's three quadratic product-to-sum linearization formulas.
- `Real.coe_intLucas_eq'`: bilateral Binet formula `(Int.lucas n : ℝ) = φ ^ n + ψ ^ n`.
- `Real.intLucas_add_sub_mul_goldenRatio_zpow`, `Real.intLucas_add_sub_mul_goldenConj_zpow`, `Real.intFib_add_sub_mul_goldenRatio_zpow`, `Real.intFib_add_sub_mul_goldenConj_zpow`: Hoggatt's four mixed golden-ratio shift identities over `ℝ`.

**Sources**: Graham, Knuth & Patashnik 1994, *Concrete Mathematics: A Foundation for Computer Science*; [Hardy, Wright, Heath-Brown & Silverman 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*


### Odd Covering Systems of `ℤ` and the Erdős–Selfridge Conjecture

`PaperLib.Data.Int.OddCovering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Int/OddCovering.lean) · 88 public theorems · 15 definitions · 835 lines

This module develops reduced congruence classes over `ℤ` (`Int.CongruenceClass.IsReduced`, `Int.CongruenceClass.reduce`), their extensionality by covered integer cosets, unordered finite covering sets (`Int.CongruenceClass.IsCoveringSet`) with modulus multiplicities and the bidirectional bridge to sequence covering systems, Erdős's 1950 Odd Covering Problem and the Erdős–Selfridge Odd Covering Conjecture (`Int.CongruenceClass.ErdosSelfridgeOddCoveringConjecture`), two unconditional distinct-modulus arithmetic obstructions (the pairwise-coprime Chinese Remainder obstruction and the single-base power geometric-density obstruction for bases `b ≥ 3`), and sharpness witnesses for all three modulus conditions of an odd covering system (including Erdős's 1950 distinct-modulus covering system `{0 (mod 2), 0 (mod 3), 1 (mod 4), 5 (mod 6), 7 (mod 12)}`), all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Int.CongruenceClass.IsReduced`, `Int.CongruenceClass.reduce`: reduced congruence classes (`0 < m` and `0 ≤ a < m`) and canonical remainder reduction.
- `Int.CongruenceClass.IsCoveringSet`, `Int.CongruenceClass.modulusMultiset`, `Int.CongruenceClass.modulusCount`, `Int.CongruenceClass.lcmModuliSet`, `Int.CongruenceClass.toCoveringSet`: finite reduced covering sets, modulus multiset, multiplicity `ν_C(m)`, least common multiple, and canonical reduction map from list systems.
- `Int.CongruenceClass.IsOddCoveringSystem`, `Int.CongruenceClass.IsSquarefreeOddCoveringSystem`, `Int.CongruenceClass.IsOddCoveringSet`, `Int.CongruenceClass.IsSquarefreeOddCoveringSet`: odd and squarefree odd covering systems and sets with pairwise distinct moduli `> 1`.
- `Int.CongruenceClass.ExistsOddCoveringSystem`, `Int.CongruenceClass.ExistsSquarefreeOddCoveringSystem`, `Int.CongruenceClass.ErdosSelfridgeOddCoveringConjecture`: Erdős's 1950 Odd Covering Problem, its squarefree specialization, and the Erdős–Selfridge Conjecture.
- `Int.CongruenceClass.erdosDistinctCoveringSystem`: Erdős's 1950 five-class distinct-modulus covering system of `ℤ`.

**Main results**

- `Int.CongruenceClass.isReduced_iff_bounds`, `Int.CongruenceClass.covers_reduce_iff`, `Int.CongruenceClass.IsReduced.eq_of_forall_covers_iff`, `Int.CongruenceClass.eq_iff_forall_covers_iff_of_isReduced`: interval characterization of reduced classes and extensionality by covered integer cosets.
- `Int.CongruenceClass.modulusCount_le_self_of_isReduced`, `Int.CongruenceClass.IsCoveringSystem.isCoveringSet_toCoveringSet`, `Int.CongruenceClass.IsCoveringSet.isCoveringSystem_toList`, `Int.CongruenceClass.IsCoveringSet.toCoveringSet_toList`, `Int.CongruenceClass.IsCoveringSet.one_le_sum_inv_modulus`, `Int.CongruenceClass.coversAllInt_of_coversAllFin_of_dvd`: multiplicity bound `ν_C(m) ≤ m`, bidirectional sequence-set bridge, harmonic density `≥ 1`, and periodicity lifting from `Fin M` to `ℤ`.
- `Int.CongruenceClass.existsOddCoveringSystem_iff_exists_isOddCoveringSet`, `Int.CongruenceClass.existsSquarefreeOddCoveringSystem_iff_exists_isSquarefreeOddCoveringSet`, `Int.CongruenceClass.ErdosSelfridgeOddCoveringConjecture.not_existsSquarefreeOddCoveringSystem`, `Int.CongruenceClass.erdosSelfridgeOddCoveringConjecture_iff_forall_not_isOddCoveringSet`: sequence-set equivalences for odd and squarefree odd coverings and the finite-set reformulation of the Erdős–Selfridge Conjecture.
- `Int.CongruenceClass.exists_forall_not_covers_of_pairwise_coprime`, `Int.CongruenceClass.not_isCoveringSystem_of_pairwise_coprime`, `Int.CongruenceClass.not_isCoveringSet_of_pairwise_coprime`, `Int.CongruenceClass.not_isCoveringSystem_of_prime_moduli`, `Int.CongruenceClass.not_isCoveringSet_of_prime_moduli`, `Int.CongruenceClass.not_isCoveringSystem_of_powers_of_three_le`, `Int.CongruenceClass.not_isCoveringSet_of_powers_of_three_le`: unconditional Chinese Remainder and geometric-density obstructions for pairwise coprime moduli `> 1`, distinct prime moduli, and distinct positive powers of `b ≥ 3`.
- `Int.CongruenceClass.isCoveringSystem_erdosDistinctCoveringSystem`, `Int.CongruenceClass.not_isOddCoveringSystem_erdosDistinctCoveringSystem`, `Int.CongruenceClass.not_isOddCoveringSystem_zero_one`, `Int.CongruenceClass.not_isOddCoveringSystem_mod_three_triple`: sharpness witnesses for dropping oddness, `1 < modulus`, and modulus distinctness.

**Sources**: [Hardy, Wright, Heath-Brown & Silverman 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*


### Centered Residues, Balanced Radix Splitting, and Direct CRT

`PaperLib.Data.Int.ResidueSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Int/ResidueSystem.lean) · 50 public theorems · 13 definitions · 670 lines

This module develops residue-number-system (RNS) and exact modular arithmetic infrastructure over `ℤ`, proved unconditionally under standard Lean axioms:

1. Integer-cast bridges for Mathlib's symmetric centered residue `ZMod.valMinAbs` (`PaperLib.Int.valMinAbs_intCast_modEq`, `PaperLib.Int.valMinAbs_intCast_eq_self_of_bounds`, and `PaperLib.Int.valMinAbs_intCast_eq_self_of_abs_lt_half`);
2. Balanced radix splitting via core `Int.bdiv` and `Int.bmod`, general even-base digit and sum bounds (`PaperLib.Int.abs_bmod_le`, `PaperLib.Int.bmod_bounds_of_even`, `PaperLib.Int.bdiv_bounds_of_even`, `PaperLib.Int.abs_bdiv_le_of_even`, `PaperLib.Int.bdiv_bmod_bounds_of_even`, `PaperLib.Int.bdiv_bmod_bounds_of_even_of_abs_le`), and the exact Karatsuba product and inner-product identities (`PaperLib.Int.karatsuba_mul`, `PaperLib.Int.bdiv_bmod_karatsuba_mul`, and `PaperLib.Finset.sum_karatsuba_mul`);
3. Direct Chinese Remainder Theorem reconstruction for pairwise coprime positive moduli `m : Fin L → ℕ` (`PaperLib.Int.rnsProd`, `PaperLib.Int.rnsCofactor`, `PaperLib.Int.rnsInvCofactor`, `PaperLib.Int.directCrtWeight`, `PaperLib.Int.directCrtSum`, `PaperLib.Int.directCrtQuotExact`, `PaperLib.Int.directCrtRemExact`, `PaperLib.Int.directCrtSigned`, `PaperLib.Int.directCrtCorrected`), fractional quotient identities over characteristic-zero fields, floor-approximation stability, exact signed CRT recovery (`2 * |z| < rnsProd m`), RNS matrix multiplication, base-`B` modular digit reduction (`PaperLib.Int.sum_digits_modEq`, `PaperLib.Int.sum_digits_modEq_valMinAbs`), and radix-`R` carry propagation for batched CRT.

**Main definitions**

- `PaperLib.Int.rnsProd`, `PaperLib.Int.rnsCofactor`, `PaperLib.Int.rnsInvCofactor`, `PaperLib.Int.directCrtWeight`, `PaperLib.Int.directCrtSum`, `PaperLib.Int.directCrtQuotExact`, `PaperLib.Int.directCrtRemExact`, `PaperLib.Int.directCrtSigned`, `PaperLib.Int.directCrtCorrected`: direct Chinese Remainder Theorem reconstruction operators.
- `PaperLib.Int.radixCarrySeq`, `PaperLib.Int.radixDigitSeq`, `PaperLib.Int.balancedCarrySeq`, `PaperLib.Int.balancedDigitSeq`: Euclidean and balanced radix carry and normalized digit sequences.

**Main results**

- `PaperLib.Int.valMinAbs_intCast_modEq`, `PaperLib.Int.valMinAbs_intCast_eq_self_of_bounds`, `PaperLib.Int.valMinAbs_intCast_eq_self_of_abs_lt_half`.
- `PaperLib.Int.abs_bmod_le`, `PaperLib.Int.bmod_bounds_of_even`, `PaperLib.Int.bdiv_bounds_of_even`, `PaperLib.Int.abs_bdiv_le_of_even`, `PaperLib.Int.bdiv_bmod_bounds_of_even`, `PaperLib.Int.bdiv_bmod_bounds_of_even_of_abs_le`, `PaperLib.Int.karatsuba_mul`, `PaperLib.Int.bdiv_bmod_karatsuba_mul`, `PaperLib.Finset.sum_karatsuba_mul`.
- `PaperLib.Int.rnsCofactor_mul`, `PaperLib.Int.coprime_rnsCofactor_self`, `PaperLib.Int.directCrtSum_div_rnsProd_eq_sum_div`, `PaperLib.Int.directCrtQuotExact_eq_floor_sum_div`, `PaperLib.Int.directCrtQuotExact_lt`, `PaperLib.Int.directCrtCorrected_bounds`, `PaperLib.Int.directCrtCorrected_eq_directCrtRemExact`, `PaperLib.Int.abs_floor_sub_directCrtQuotExact_le_one`, `PaperLib.Int.directCrtRemExact_modEq`, `PaperLib.Int.directCrtSigned_modEq`, `PaperLib.Int.directCrtSigned_eq_of_abs_lt_half`, `PaperLib.Int.directCrtSigned_matrix_mul`, `PaperLib.Int.directCrtSigned_matrix_mul_valMinAbs`.
- `PaperLib.Int.sum_digits_modEq`, `PaperLib.Int.sum_digits_modEq_valMinAbs`, `PaperLib.Int.radix_carry_propagate`, `PaperLib.Int.radix_carry_propagate_ediv`, `PaperLib.Int.radix_carry_propagate_balanced`, `PaperLib.Int.directCrtSigned_radix_batch`.

**Sources**: [Knuth 1981](https://openalex.org/W3021014091), *The Art of Computer Programming, Volume 2: Seminumerical Algorithms*; [von zur Gathen & Gerhard 2013](https://doi.org/10.1017/cbo9781139856065), *Modern Computer Algebra*


### Signed Squarefree Decompositions and Congruence Invariance

`PaperLib.Data.Int.SquarefreeDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Int/SquarefreeDecomposition.lean) · 68 public theorems · 3 definitions · 616 lines

Flags: 2 formalization caveats

This module develops modular non-vanishing and square-cancellation criteria over `ZMod`, the canonical square-root factor `PaperLib.Int.squareRootPart` and signed squarefree core `PaperLib.Int.squarefreeCore` on `ℤ`, existence, uniqueness, and `ℚ`-squarefree-part compatibility (`PaperLib.Rat.squarefreePart_intCast`) of signed squarefree decompositions `PaperLib.Int.IsSquarefreeDecomp`, and general congruence invariance theorems (unit-square modulus invariance, modulo-`8` invariance for odd integers, and modulo-`24` / divisor-of-`24` invariance for integers coprime to `6`). All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Int.squareRootPart`: canonical square-root factor `s(d) ∈ ℕ` of `d : ℤ`, taking value `0` at `d = 0` and the largest positive divisor `s` of `|d|` with `s ^ 2 ∣ |d|` otherwise.
- `PaperLib.Int.squarefreeCore`: signed squarefree core `c(d) = d / s(d) ^ 2 ∈ ℤ`.
- `PaperLib.Int.IsSquarefreeDecomp`: predicate `0 < s ∧ Squarefree c ∧ c * s ^ 2 = d` characterizing signed squarefree decompositions `(c, s)` of `d : ℤ`.

**Main results**

- `PaperLib.ZMod.not_both_zero_of_gcd_eq_one`, `PaperLib.ZMod.ne_zero_or_ne_zero_of_gcd_eq_one`, `PaperLib.ZMod.isSquare_intCast_of_eq_mul_sq`, `PaperLib.ZMod.isSquare_intCast_iff_of_mul_sq_eq`, `PaperLib.ZMod.natCast_ne_zero_of_squarefree_of_mul_eq`, `PaperLib.ZMod.intCast_ne_zero_of_squarefree_of_mul_eq`: modular non-vanishing and square-cancellation rules in `ZMod`.
- `PaperLib.Nat.not_dvd_of_squarefree_of_mul_eq`, `PaperLib.Nat.root_eq_of_squarefree_of_mul_sq_eq`, `PaperLib.Nat.eq_of_squarefree_of_mul_sq_eq`: prime-divisor non-divisibility and uniqueness of natural squarefree decompositions.
- `PaperLib.Int.squarefreeCore_mul_squareRootPart_sq`, `PaperLib.Int.isSquarefreeDecomp_squarefreeCore`, `PaperLib.Int.existsUnique_isSquarefreeDecomp`, `PaperLib.Rat.squarefreePart_intCast`: existence, uniqueness, and bridge to `Rat.squarefreePart`.
- `PaperLib.Int.squarefreeCore_modEq_of_sq_modEq_one`, `PaperLib.Int.squarefreeCore_modEq_eight_of_coprime`, `PaperLib.Int.squarefreeCore_modEq_twentyFour_of_coprime`, `PaperLib.Int.squarefreeCore_modEq_of_dvd_twentyFour`, `PaperLib.Int.squarefreeCore_modEq_twelve_of_coprime`, `PaperLib.Int.exists_isSquarefreeDecomp_modEq_twentyFour_of_coprime`: general congruence invariance of signed squarefree decompositions.

**Sources**: [Hardy, Wright, Heath-Brown & Silverman 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


