# Carmichael Number

Area `PaperLib.NumberTheory.CarmichaelNumber` of DeepMind's PaperLib: 5 modules, 140 public theorems, 15 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DigitSum` | 26 | Base-b Digit Sums, Carmichael Divisor Properties, and the Kellner–Sondow Criterion |
| `ExceptionalModuliPillar` | 13 | The Alford--Granville--Pomerance Exceptional-Modulus Prime Theorem and Corollaries |
| `Progression` | 33 | Carmichael Numbers in Arithmetic Progressions and Exceptional-Modulus Interfaces |
| `QuadraticResiduePillar` | 10 | Matomäki's Quadratic-Residue Carmichael Number Theorem and Sharpness Bounds |
| `SubgroupSubproduct` | 58 | Baker–Schmidt Subgroup Subproducts and Binomial Subproduct Counting |

### Base-b Digit Sums, Carmichael Divisor Properties, and the Kellner–Sondow Criterion

`PaperLib.NumberTheory.CarmichaelNumber.DigitSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CarmichaelNumber/DigitSum.lean) · 26 public theorems · 2 definitions · 458 lines

This module develops the arithmetic of base-`b` digit sums `Nat.digitSum`, extends Mathlib's `Nat.IsCarmichael` API with R. D. Carmichael's divisor theorems and the Kellner–Sondow digit-sum characterization, and introduces primary Carmichael numbers (`Nat.IsPrimaryCarmichael`) together with concrete benchmark witnesses.

**Main declarations**

- `Nat.digitSum`, `Nat.digitSum_def`, `Nat.digitSum_zero`, `Nat.digitSum_of_lt`, `Nat.digitSum_pos_iff`, `Nat.digitSum_le`, `Nat.digitSum_pow`, `Nat.digitSum_eq_one_iff_exists_pow`, `Nat.digitSum_ofDigits`: base-`b` digit sum of a natural number and its foundational identities.
- `Nat.digitSum_eq_sum_toNat_of_int_poly`, `Nat.digitSum_of_int_poly_sum`: ergonomic evaluation of `Nat.digitSum b n` from a base-`b` positional polynomial expansion with integer coefficients lying in `[0, b)`.
- `Nat.digitSum_modEq`, `Nat.digitSum_succ_modEq_one_of_dvd`, `Nat.le_digitSum_of_squarefree_composite`: modular congruences modulo `b - 1` and the lower bound `p ≤ digitSum p m` for squarefree composite numbers satisfying `digitSum p m ≡ 1 [MOD p - 1]`.
- `Nat.isCarmichael_iff_int_modEq`: integer-congruence characterization of `Nat.IsCarmichael`.
- `Nat.IsCarmichael.one_lt_div_of_prime_dvd`, `Nat.IsCarmichael.prime_sub_one_dvd_div_sub_one`, `Nat.IsCarmichael.prime_sq_lt`, `Nat.IsCarmichael.not_prime_dvd_prime_sub_one`: R. D. Carmichael's divisor properties for prime factors of a Carmichael number.
- `Nat.isCarmichael_iff_digitSum`: the Kellner–Sondow characterization of Carmichael numbers via base-`p` digit sums.
- `Nat.IsPrimaryCarmichael`, `Nat.isPrimaryCarmichael_def`, `Nat.isPrimaryCarmichael_iff`, `Nat.IsPrimaryCarmichael.isCarmichael`, `Nat.IsPrimaryCarmichael.digitSum_eq`, `Nat.digitSum_three_561`, `Nat.not_isPrimaryCarmichael_561`, `Nat.isPrimaryCarmichael_1729`: primary Carmichael numbers (`digitSum p m = p` for every prime `p ∣ m`) with the non-primary witness `561` (`digitSum 3 561 = 7 ≠ 3`) and primary witness `1729 = 7 * 13 * 19`.

**Literature-linked results**

- *theorem, close match* — Base-p digit-sum characterization of Carmichael numbers and separation of 561 from the primary Carmichael number 1729. (4 declarations; Carmichael 1910)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Carmichael 1910](https://doi.org/10.1090/s0002-9904-1910-01892-9), *Note on a new number theory function*


### The Alford--Granville--Pomerance Exceptional-Modulus Prime Theorem and Corollaries

`PaperLib.NumberTheory.CarmichaelNumber.ExceptionalModuliPillar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CarmichaelNumber/ExceptionalModuliPillar.lean) · 13 public theorems · 2 definitions · 803 lines

Flags: **1 megatheorem** (stated, not proved) · 2 results depend on megatheorems

This module formalizes:

1. **Unconditional combinatorial and CRT gluing infrastructure (under standard Lean axioms)**:
- `Nat.exists_sdiff_card_le_and_forall_not_dvd_mul`: coprime-modulus prime-puncture avoidance, removing at most $|\mathcal{D}|$ primes from $\mathcal{Q}_0$ so the remaining product $L$ satisfies $m \nmid M L$ for every $m \in \mathcal{D}$ with $m > M$.
- `Nat.gluedQuadraticResidues`, `Nat.two_pow_card_primeFactors_dvd_totient`, `Nat.card_gluedQuadraticResidues`, `Nat.modEq_and_isSquare_of_mem_gluedQuadraticResidues`: exact cardinality $\varphi(L') / 2^{\omega(L')}$ and quadratic-residue transfer for coprime CRT residue classes $c \bmod M (d L')$ with $c \equiv a \pmod M$, $c \equiv 1 \pmod d$, and $c$ a quadratic residue modulo every prime $q \mid L'$.
- `Nat.gluedQRPrimes`, `Nat.exists_two_mul_div_three_log_lt_primeCounting`, `Nat.exists_primesMod_gt_div_three_log_of_hasExceptionalModulusPrimes`, `Nat.exists_gluedQuadraticResidue_primes_of_hasExceptionalModulusPrimes`: logarithmic lower bounds and glued quadratic-residue prime counts conditional on `Nat.HasExceptionalModulusPrimes B`.
2. **Canonical megatheorem pillar (`\label{thm:cn-agp-primes-mod}`)**:
- `Nat.alfordGranvillePomerance_primesMod`: for every $0 < B < 5 / 12$, `Nat.HasExceptionalModulusPrimes B` holds (Alford, Granville, and Pomerance 1994).
3. **Unconditional `@[megatheorem_corollary]` consequences (`\label{cor:cn-agp-corollaries}`)**:
- `Nat.exists_agp_primesMod_gt_div_three_log`: explicit $\pi(z; n, b) > z / (3 \varphi(n) \log z)$ lower bound for $0 < B < 5 / 12$.
- `Nat.exists_agp_gluedQuadraticResidue_primes`: prime-puncturing and glued quadratic-residue lower bounds $> 2^{\omega(d)} \pi(\lfloor z \rfloor_+) / (2^{\omega(L) + 1} \varphi(M d))$ and $> z \, 2^{\omega(d)} / (3 \cdot 2^{\omega(L)} \varphi(M d) \log z)$ for $0 < B < 5 / 12$.

**Megatheorems (literature results taken as axioms)**

- `alfordGranvillePomerance_primesMod` — Alford--Granville--Pomerance Exceptional-Modulus Prime Theorem [Alford, Granville & Pomerance 1994]

**Main declarations**

- `Nat.exists_sdiff_card_le_and_forall_not_dvd_mul`.
- `Nat.gluedQuadraticResidues`, `Nat.gluedQuadraticResidues_def`, `Nat.mem_gluedQuadraticResidues_iff`, `Nat.two_pow_card_primeFactors_dvd_totient`, `Nat.card_gluedQuadraticResidues`, `Nat.modEq_and_isSquare_of_mem_gluedQuadraticResidues`.
- `Nat.gluedQRPrimes`, `Nat.gluedQRPrimes_def`, `Nat.mem_gluedQRPrimes_iff`, `Nat.exists_two_mul_div_three_log_lt_primeCounting`, `Nat.exists_primesMod_gt_div_three_log_of_hasExceptionalModulusPrimes`, `Nat.exists_gluedQuadraticResidue_primes_of_hasExceptionalModulusPrimes`.
- `Nat.alfordGranvillePomerance_primesMod`.
- `Nat.exists_agp_primesMod_gt_div_three_log`, `Nat.exists_agp_gluedQuadraticResidue_primes`.

**Literature-linked results**

- *theorem, close match* — Coprime-modulus prime-puncture avoidance and lower bounds on primes in glued quadratic-residue progressions. (4 declarations; Alford, Granville & Pomerance 1994)
- *theorem, exact match* — Axiomatized Alford-Granville-Pomerance exceptional-modulus prime distribution theorem giving uniform lower bounds for primes in progressions outside a small exceptional modulus set. (1 declaration; Alford, Granville & Pomerance 1994)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Alford, Granville & Pomerance 1994](https://doi.org/10.2307/2118576), *There are Infinitely Many Carmichael Numbers*


### Carmichael Numbers in Arithmetic Progressions and Exceptional-Modulus Interfaces

`PaperLib.NumberTheory.CarmichaelNumber.Progression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CarmichaelNumber/Progression.lean) · 33 public theorems · 5 definitions · 855 lines

Flags: states conjecture(s)

This module develops reusable infrastructure for Carmichael numbers in arithmetic progressions under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Residue-class counting**: scoped computable decidability of `Nat.IsCarmichael` via Korselt's criterion, finite sets `PaperLib.Nat.carmichaelInAPFinset` and counts `PaperLib.Nat.carmichaelCountMod`, congruence and monotonicity API, and minimality of `561`.
2. **Korselt subset-product criterion and prime-product injectivity**: `PaperLib.Nat.isCarmichael_prod_of_prime_of_dvd` and `PaperLib.Nat.eq_of_prod_prime_eq`.
3. **Carmichael residue-class exponent**: `PaperLib.Real.carmichaelResidueExponent` together with its boundary values, left monotonicity, and joint continuity on `[0, ∞) × [0, 1]`.
4. **Banks--Pomerance conjecture and Korselt progression obstructions**: `PaperLib.Nat.BanksPomeranceConjecture`, necessity of `Nat.Coprime (Nat.gcd a M) (2 * φ(gcd))`, and the general prime-shift congruence obstruction `a ≡ 1 [MOD gcd(M, p - 1)]`.
5. **Exceptional-modulus prime distribution interface**: `PaperLib.Nat.HasExceptionalModulusPrimes`, its antitonicity in `B`, unconditional `B = 0` and polylogarithmic Siegel--Walfisz base cases, and coprimality and `B ≥ 1` sharpness bounds.

**Main definitions**

- `PaperLib.Nat.instDecidablePredIsCarmichael`, `PaperLib.Nat.carmichaelInAPFinset`, `PaperLib.Nat.carmichaelCountMod`.
- `PaperLib.Real.carmichaelResidueExponent`.
- `PaperLib.Nat.BanksPomeranceConjecture`, `PaperLib.Nat.HasExceptionalModulusPrimes`.

**Main results**

- `PaperLib.Nat.mem_carmichaelInAPFinset_iff`, `PaperLib.Nat.carmichaelInAPFinset_congr`, `PaperLib.Nat.carmichaelCountMod_congr`, `PaperLib.Nat.carmichaelInAPFinset_mod`, `PaperLib.Nat.carmichaelCountMod_mod`, `PaperLib.Nat.carmichaelInAPFinset_mod_one`, `PaperLib.Nat.carmichaelCountMod_mod_one`, `PaperLib.Nat.carmichaelInAPFinset_mono`, `PaperLib.Nat.carmichaelCountMod_mono`, `PaperLib.Nat.carmichaelCountMod_eq_zero_of_lt_modulus_of_eq_one`.
- `PaperLib.Nat.isCarmichael_prod_of_prime_of_dvd`, `PaperLib.Nat.eq_of_prod_prime_eq`.
- `PaperLib.Nat.carmichaelInAPFinset_eq_empty_of_lt_561`, `PaperLib.Nat.carmichaelCountMod_eq_zero_of_lt_561`.
- `PaperLib.Real.carmichaelResidueExponent_zero_left`, `PaperLib.Real.carmichaelResidueExponent_zero_right`, `PaperLib.Real.carmichaelResidueExponent_mono_left`, `PaperLib.Real.continuousOn_carmichaelResidueExponent`.
- `PaperLib.Nat.coprime_gcd_two_mul_totient_of_isCarmichael_of_modEq`, `PaperLib.Nat.modEq_one_gcd_prime_sub_one_of_isCarmichael_of_modEq`.
- `PaperLib.Nat.HasExceptionalModulusPrimes.mono`, `PaperLib.Nat.hasExceptionalModulusPrimes_zero`, `PaperLib.Nat.exists_primesMod_gt_half_of_le_log_rpow`, `PaperLib.Nat.exists_primesMod_gt_half_of_le_log_rpow_of_rpow_le`, `PaperLib.Nat.card_primesMod_le_one_of_one_lt_gcd`, `PaperLib.Nat.not_hasExceptionalModulusPrimes_of_one_le`.

**Literature-linked results**

- *conjecture, exact match* — Banks-Pomerance open conjecture asserting infinitely many Carmichael numbers in every arithmetic progression a mod M for every positive modulus M with gcd(M, 2 * phi(M)) = 1. (1 declaration; Banks & Pomerance 2010)
- *theorem, close match* — Minimality of 561, Korselt progression obstructions, structural properties of the residue-class exponent, and prime-counting bounds under the exceptional-modulus interface. (7 declarations; Banks & Pomerance 2010)

**Sources**: [Guy 1981](https://doi.org/10.1007/978-1-4757-1738-9), *Unsolved Problems in Number Theory*; [Banks & Pomerance 2010](https://doi.org/10.1017/s1446788710000169), *On Carmichael numbers in arithmetic progressions*


### Matomäki's Quadratic-Residue Carmichael Number Theorem and Sharpness Bounds

`PaperLib.NumberTheory.CarmichaelNumber.QuadraticResiduePillar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CarmichaelNumber/QuadraticResiduePillar.lean) · 10 public theorems · 0 definitions · 229 lines

This module formalizes completely under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Coprime quadratic-residue characterization, witnesses, and hypothesis sharpness**:
- `Nat.exists_coprime_mul_self_modEq_of_coprime_isSquare`: for $M \ge 1$, an integer $a$ satisfies $\gcd(a, M) = 1$ and `IsSquare (a : ZMod M)` if and only if there exists $b < M$ with $\gcd(b, M) = 1$ and $b^2 \equiv a \pmod M$.
- `Nat.two_le_carmichaelCountMod_one_eight_1105`: concrete quadratic-residue progression witness exhibiting $561, 1105 \in \mathcal{C}_{1, 8}(1105)$ ($2 \le C_{1, 8}(1105)$).
- `Nat.le_561_of_forall_rpow_le_carmichaelCountMod`: every threshold $X_0$ above which $C_{a, M}(X) \ge X^{1 / 5}$ holds for all coprime quadratic residues $a \bmod M$ ($M \ge 1$) necessarily satisfies $561 \le X_0$.
- `Nat.carmichaelCountMod_one_zero_eq_zero`, `Nat.not_exists_rpow_le_carmichaelCountMod_one_zero`: modulus-positivity sharpness at $M = 0$.
- `Nat.carmichaelCountMod_zero_four_eq_zero`, `Nat.not_exists_rpow_le_carmichaelCountMod_zero_four`: coprimality sharpness at $a = 0$, $M = 4$ (where $0$ is a square in $\mathbb{Z}/4\mathbb{Z}$).
2. **Matomäki's Quadratic-Residue Carmichael Number Theorem (`\label{thm:cn-matomaki-qr}`)**:
- `Nat.matomaki_carmichaelCountMod_quadraticResidue`: for every $M \ge 1$, there exists $X_0$ such that every coprime quadratic residue $a \bmod M$ satisfies $X^{1 / 5} \le C_{a, M}(X)$ for all $X \ge X_0$ (Matomäki 2013), proved unconditionally by combining the shifted-smooth prime lower bound (`ShiftedPrimeProgression`), the exceptional-modulus prime lower bound at level $x^{373/1000}$ (`ExceptionalModuliPrimes`), and the AGP--Matomäki quadratic-residue subgroup assembly (`QuadraticResidueAssembly`).
3. **Unconditional consequences (`\label{cor:cn-matomaki-corollaries}`)**:
- `Nat.exists_matomaki_carmichaelCountMod_ge_rpow_one_fifth`: threshold $X_0 \ge 561$ depending only on $M$, together with `Nat.infinite_isCarmichael_and_modEq_of_isSquare` (infinitude of Carmichael numbers in every coprime quadratic-residue progression).

**Main declarations**

- `Nat.exists_coprime_mul_self_modEq_of_coprime_isSquare`, `Nat.two_le_carmichaelCountMod_one_eight_1105`, `Nat.le_561_of_forall_rpow_le_carmichaelCountMod`, `Nat.carmichaelCountMod_one_zero_eq_zero`, `Nat.not_exists_rpow_le_carmichaelCountMod_one_zero`, `Nat.carmichaelCountMod_zero_four_eq_zero`, `Nat.not_exists_rpow_le_carmichaelCountMod_zero_four`.
- `Nat.matomaki_carmichaelCountMod_quadraticResidue`.
- `Nat.exists_matomaki_carmichaelCountMod_ge_rpow_one_fifth`, `Nat.infinite_isCarmichael_and_modEq_of_isSquare`.

**Literature-linked results**

- *theorem, close match* — Matomaki's theorem proving infinitely many Carmichael numbers (at least x^{1/5} asymptotically) in every coprime quadratic-residue progression, plus non-coprime sharpness bounds. (5 declarations; Alford, Granville & Pomerance 1994)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Alford, Granville & Pomerance 1994](https://doi.org/10.2307/2118576), *There are Infinitely Many Carmichael Numbers*


### Baker–Schmidt Subgroup Subproducts and Binomial Subproduct Counting

`PaperLib.NumberTheory.CarmichaelNumber.SubgroupSubproduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CarmichaelNumber/SubgroupSubproduct.lean) · 58 public theorems · 6 definitions · 1,415 lines

This module develops the finite abelian subset-product machinery underlying constructions of Carmichael numbers and dense identity-subproduct families (R. C. Baker and W. M. Schmidt, 1980; W. R. Alford, A. Granville, and C. Pomerance, 1994; K. Matomäki, 2013; T. Wright, 2015), proved under standard Lean axioms.

**Main declarations**

- **Nonempty subset-sum and subset-product sets**: `Finset.nonemptySubsumSet`, `Finset.nonemptySubsumSet_def`, `Finset.mem_nonemptySubsumSet_iff`, `Finset.nonemptySubsumSet_empty`, `Finset.nonemptySubsumSet_singleton`, `Finset.mem_nonemptySubsumSet_of_mem`, `Finset.nonemptySubsumSet_nonempty_iff`, `Finset.nonemptySubsumSet_mono`, `Finset.image_nonemptySubsumSet`, `Finset.nonemptySubprodSet`, `Finset.nonemptySubprodSet_def`, `Finset.mem_nonemptySubprodSet_iff`, `Finset.nonemptySubprodSet_empty`, `Finset.nonemptySubprodSet_singleton`, `Finset.mem_nonemptySubprodSet_of_mem`, `Finset.nonemptySubprodSet_nonempty_iff`, `Finset.nonemptySubprodSet_mono`, `Finset.image_nonemptySubprodSet`, `Finset.mem_nonemptySubsumSet_ofMul_iff`, `Finset.mem_nonemptySubprodSet_ofAdd_iff`, `Finset.preimage_ofMul_nonemptySubsumSet`, `Finset.preimage_ofAdd_nonemptySubprodSet`.
- **Baker–Schmidt step and threshold**: `AddCommGroup.bakerSchmidtStep`, `AddCommGroup.bakerSchmidtStep_def`, `AddCommGroup.two_le_bakerSchmidtStep`, `AddCommGroup.bakerSchmidtStep_pos`, `AddCommGroup.bakerSchmidtStep_congr`, `AddCommGroup.bakerSchmidtBound`, `AddCommGroup.bakerSchmidtBound_def`, `AddCommGroup.bakerSchmidtBound_eq_zero_of_subsingleton`, `AddCommGroup.one_le_bakerSchmidtBound`, `AddCommGroup.bakerSchmidtBound_pos`, `AddCommGroup.bakerSchmidtBound_congr`, `AddCommGroup.bakerSchmidtBound_le_real`, `CommGroup.bakerSchmidtStep`, `CommGroup.bakerSchmidtStep_def`, `CommGroup.two_le_bakerSchmidtStep`, `CommGroup.bakerSchmidtStep_pos`, `CommGroup.bakerSchmidtStep_congr`, `CommGroup.bakerSchmidtBound`, `CommGroup.bakerSchmidtBound_def`, `CommGroup.bakerSchmidtBound_eq_zero_of_subsingleton`, `CommGroup.one_le_bakerSchmidtBound`, `CommGroup.bakerSchmidtBound_pos`, `CommGroup.bakerSchmidtBound_congr`, `CommGroup.bakerSchmidtBound_le_real`.
- **Baker–Schmidt subgroup representation theorem**: `AddCommGroup.exists_nontrivial_addSubgroup_subset_nonemptySubsumSet`, `AddCommGroup.exists_nontrivial_addSubgroup_nonemptySubsumSet_finset`, `CommGroup.exists_nontrivial_subgroup_subset_nonemptySubprodSet`, `CommGroup.exists_nontrivial_subgroup_forall_mem_subprod_finset`, `CommGroup.exists_nontrivial_subgroup_nonemptySubprodSet_finset`.
- **Witnesses, hypothesis sharpness, and Davenport constant bound**: `AddCommGroup.bakerSchmidt_witness_zmod_four`, `CommGroup.bakerSchmidt_witness_multiplicative_zmod_four`, `CommGroup.not_exists_nontrivial_subgroup_subprod_const_one`, `CommGroup.bakerSchmidt_sharpness_const_one_multiplicative_zmod_two`, `AddCommGroup.not_exists_nontrivial_addSubgroup_subsum_fin_three_zmod_four`, `AddCommGroup.davenportConstant_le_bakerSchmidtBound_add_one`, `CommGroup.davenportConstant_le_bakerSchmidtBound_add_one`.
- **Binomial subproduct counting theorem**: `AddCommGroup.exists_nonempty_subsum_eq_zero_of_davenportConstant_le`, `AddCommGroup.pow_le_card_nonempty_subsum_eq_zero`, `AddCommGroup.rpow_le_card_subsum_eq_of_subset`, `CommGroup.exists_nonempty_subprod_eq_one_of_davenportConstant_le`, `CommGroup.pow_le_card_nonempty_subprod_eq_one`, `CommGroup.rpow_le_card_subprod_eq_of_subset`.

**Literature-linked results**

- *theorem, close match* — Davenport-constant upper bound and exponential lower bounds on identity and target subset products in finite abelian groups. (4 declarations; Alford, Granville & Pomerance 1994)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Baker & Schmidt 1980](https://doi.org/10.1016/0022-314x(80)90039-6), *Diophantine problems in variables restricted to the values 0 and 1*; [Alford, Granville & Pomerance 1994](https://doi.org/10.2307/2118576), *There are Infinitely Many Carmichael Numbers*


