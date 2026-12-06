# Pseudoprime

Area `PaperLib.NumberTheory.Pseudoprime` of DeepMind's PaperLib: 16 modules, 483 public theorems, 98 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BailliePSW` | 48 | Selfridge Parameter Selection and the Baillie--PSW Primality Test |
| `Carmichael` | 53 | Carmichael Numbers, Carmichael Index, and Korselt Certification |
| `CarmichaelNumber/QuadraticResidueAssembly` | 1 | Matomäki Quadratic-Residue Carmichael Number Assembly |
| `CarmichaelNumber/QuadraticResidueSubgroup` | 10 | Quadratic-Residue Subgroup Trick and Carmichael Assembly Helpers |
| `Euler` | 77 | Euler Pseudoprimes, Solovay–Strassen, and Strong Pseudoprimes |
| `GeneralizedCarmichael/Core` | 21 | Generalized Carmichael Sets and Predicates |
| `KissPhong/ZsigmondyLifting` | 4 | Inductive Zsigmondy Lifting for Exponential Congruences |
| `KorseltMonierRabin/MonierRabinBound` | 31 | Korselt's Criterion, Solovay--Strassen Index Bound, and the Monier--Rabin Quarter Bound |
| `LucasApparitionRepetition` | 6 | Lucas Sequences: Laws of Apparition and Repetition |
| `MillerRabin` | 41 | The Miller--Rabin Primality Test and Strong Pseudoprimes |
| `Overpseudoprime` | 37 | Euler–Jacobi Pseudoprimes, Primover Numbers, and Overpseudoprimes |
| `Pocklington` | 14 | Pocklington's Primality Criterion and Factored-Part Certificates |
| `PrimalityCert` | 48 | Lucas Primality Certificates and Fast Computable Jacobi Evaluation |
| `ProthWilliamsFrobenius` | 47 | Proth, BLS–Williams, and Quadratic Frobenius Primality Theory |
| `StrongLucas` | 39 | Strong Lucas Pseudoprimes and Division-Free Binary Lucas Evaluation |
| `StrongLucasBounds` | 6 | Norm-1 Lucas Torus, Strong-Lucas & QFT Liar Bounds, and Baillie–PSW Bounds |

### Selfridge Parameter Selection and the Baillie--PSW Primality Test

`PaperLib.NumberTheory.Pseudoprime.BailliePSW` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pseudoprime/BailliePSW.lean) · 48 public theorems · 8 definitions · 588 lines

This module formalizes Selfridge's alternating discriminant parameter selection on odd non-square natural numbers, the Baillie--Pomerance--Selfridge--Wagstaff (Baillie--PSW) probable prime test and pseudoprime predicate, prime soundness, component-independence and Wieferich-square sharpness witnesses, and the open conjecture `Nat.BailliePSWConjecture`.

**Main definitions**

- `Nat.selfridgeDiscSeq`: Selfridge's alternating discriminant sequence $D_k = (-1)^k (2k + 5)$.
- `Nat.lucasQOfDisc`: companion Lucas parameter $Q(D) = (1 - D) / 4$.
- `Nat.selfridgeIndex`, `Nat.selfridgeDisc`, `Nat.selfridgeQ`: least Selfridge index $k_0(n)$ attaining $(D_k / n) = -1$ and associated parameters $D_{k_0(n)}$ and $Q(D_{k_0(n)})$.
- `Nat.IsBailliePSWProbablePrime`, `Nat.IsBailliePSWPseudoprime`: Baillie--PSW probable prime and pseudoprime predicates.
- `Nat.BailliePSWConjecture`: the open conjecture that no composite natural number passes the Baillie--PSW probable prime test.

**Main results**

- `Nat.selfridgeDiscSeq_modEq_four`, `Nat.disc_one_lucasQOfDisc`, `Nat.disc_one_lucasQOfDisc_selfridgeDiscSeq`: congruence $D_k \equiv 1 \pmod 4$ and discriminant recovery $1^2 - 4 Q(D_k) = D_k$.
- `Nat.exists_selfridgeDiscSeq_jacobiSym_eq_neg_one_iff`, `Nat.jacobiSym_selfridgeDisc`, `Nat.selfridgeIndex_min`, `Nat.selfridgeDisc_eq_of_first`: sharp existence characterization on odd non-squares and minimality of `Nat.selfridgeIndex`.
- `Nat.Prime.isBailliePSWProbablePrime`: unconditional soundness of the Baillie--PSW test on primes.
- `Nat.isStrongPseudoprime_2047_and_not_isBailliePSWProbablePrime`, `Nat.isStrongLucasPseudoprime_5459_and_not_isBailliePSWProbablePrime`, `Nat.isStrongPseudoprime_1194649_and_isSquare`: component-independence and odd-square sharpness witnesses.
- `Nat.bailliePSWConjecture_iff_isBailliePSWProbablePrime_iff_prime`, `Nat.IsBailliePSWProbablePrime.prime_of_bailliePSWConjecture`: conditional primality equivalence.

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Carmichael Numbers, Carmichael Index, and Korselt Certification

`PaperLib.NumberTheory.Pseudoprime.Carmichael` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pseudoprime/Carmichael.lean) · 53 public theorems · 4 definitions · 692 lines

Flags: 1 formalization caveat

This module builds reusable theory for Carmichael numbers (`Nat.IsCarmichael`) via the Carmichael function `ArithmeticFunction.carmichael`, the Carmichael index, atomic Carmichael numbers, and kernel-decidable list-product Korselt primality certification:

1. **Carmichael numbers via `ArithmeticFunction.carmichael`**: composite characterization `PaperLib.Nat.isCarmichael_iff_carmichael_dvd_sub_one`, squarefree LCM and totient formulas `PaperLib.Nat.IsCarmichael.carmichael_eq_lcm_primeFactors` and `PaperLib.Nat.IsCarmichael.totient_eq_prod_primeFactors`, parity, positivity, coprimality, the squaring law `PaperLib.Nat.IsCarmichael.carmichael_sq` (`λ(n²) = n · λ(n)`), non-Carmichaelness of `n²`, oddness of prime divisors, and universal-message RSA invertibility modulo `n₁ * p` (`PaperLib.Nat.IsCarmichael.rsa_pow_modEq`, valid for every `m : ℕ` regardless of `gcd(m, n₁ * p)`).
2. **Carmichael index and atomic Carmichael numbers**: `PaperLib.Nat.carmichaelIndex` (`i(n) = (n - 1) / λ(n)`), 2-adic valuation additivity `PaperLib.Nat.IsCarmichael.padicValNat_two_sub_one_eq_add` and supremum formula `PaperLib.Nat.IsCarmichael.padicValNat_two_carmichael_eq_sup`, and `PaperLib.Nat.IsAtomicCarmichael` with the `< 6` prime-factors atomicity criterion and existence of an atomic Carmichael divisor.
3. **List-product Korselt certification**: `PaperLib.Nat.isStrictlyIncreasing` with pairwise/nodup/head-bound soundness, prime-list Korselt certification (`PaperLib.Nat.isCarmichael_of_primeList_korselt`, `PaperLib.Nat.primeFactors_prod_of_primeList`, `PaperLib.Nat.carmichael_prod_of_primeList`), and the computable certificate verifier `PaperLib.Nat.checkCarmichaelCert` backed by `PaperLib.Nat.checkLucasCertList`.
4. **Positive, negative, and sharpness witnesses**: `561` (`λ(561) = 80`, `i(561) = 7`, atomic, `561²` not Carmichael with `λ(561²) = 44880`), `341` (Fermat pseudoprime failing Carmichael), and verified `PaperLib.Nat.checkCarmichaelCert` witnesses.

**Main declarations**

- `PaperLib.Nat.IsCarmichael.isComposite`, `PaperLib.Nat.isCarmichael_iff_carmichael_dvd_sub_one`, `PaperLib.Nat.IsCarmichael.carmichael_eq_lcm_primeFactors`, `PaperLib.Nat.IsCarmichael.carmichael_pos`, `PaperLib.Nat.IsCarmichael.two_dvd_carmichael`, `PaperLib.Nat.IsCarmichael.even_carmichael`, `PaperLib.Nat.IsCarmichael.one_lt_carmichael`, `PaperLib.Nat.IsCarmichael.totient_eq_prod_primeFactors`, `PaperLib.Nat.IsCarmichael.coprime_carmichael`, `PaperLib.Nat.IsCarmichael.carmichael_sq`, `PaperLib.Nat.IsCarmichael.not_dvd_sq_sub_one`, `PaperLib.Nat.IsCarmichael.not_isCarmichael_sq`, `PaperLib.Nat.IsCarmichael.prime_odd`, `PaperLib.Nat.IsCarmichael.rsa_pow_modEq`.
- `PaperLib.Nat.carmichaelIndex`, `PaperLib.Nat.carmichaelIndex_def`, `PaperLib.Nat.carmichaelIndex_zero`, `PaperLib.Nat.carmichaelIndex_one`, `PaperLib.Nat.carmichaelIndex_of_prime`, `PaperLib.Nat.IsCarmichael.carmichaelIndex_pos`, `PaperLib.Nat.IsCarmichael.carmichaelIndex_mul_carmichael`, `PaperLib.Nat.IsCarmichael.padicValNat_two_sub_one_eq_add`, `PaperLib.Nat.IsCarmichael.padicValNat_two_carmichael_eq_sup`, `PaperLib.Nat.IsCarmichael.exists_mem_primeFactors_padicValNat_two_eq`.
- `PaperLib.Nat.IsAtomicCarmichael`, `PaperLib.Nat.isAtomicCarmichael_def`, `PaperLib.Nat.isAtomicCarmichael_iff`, `PaperLib.Nat.IsAtomicCarmichael.isCarmichael`, `PaperLib.Nat.IsCarmichael.isAtomicCarmichael_of_card_primeFactors_lt_six`, `PaperLib.Nat.IsCarmichael.exists_atomic_dvd`.
- `PaperLib.Nat.isStrictlyIncreasing`, `PaperLib.Nat.isStrictlyIncreasing_def`, `PaperLib.Nat.isStrictlyIncreasing_nil`, `PaperLib.Nat.isStrictlyIncreasing_singleton`, `PaperLib.Nat.isStrictlyIncreasing_cons_cons`, `PaperLib.Nat.isStrictlyIncreasing_iff_pairwise`, `PaperLib.Nat.pairwise_lt_of_isStrictlyIncreasing`, `PaperLib.Nat.nodup_of_isStrictlyIncreasing`, `PaperLib.Nat.head_le_of_isStrictlyIncreasing`, `PaperLib.Nat.isCarmichael_of_primeList_korselt`, `PaperLib.Nat.primeFactors_prod_of_primeList`, `PaperLib.Nat.carmichael_prod_of_primeList`, `PaperLib.Nat.checkCarmichaelCert`, `PaperLib.Nat.checkCarmichaelCert_def`, `PaperLib.Nat.checkCarmichaelCert_eq_true_iff`, `PaperLib.Nat.isCarmichael_of_checkCarmichaelCert`, `PaperLib.Nat.carmichael_of_checkCarmichaelCert`, `PaperLib.Nat.primeFactors_of_checkCarmichaelCert`, `PaperLib.Nat.min_prime_dvd_of_checkCarmichaelCert`.
- Witnesses `PaperLib.Nat.carmichael_561_eq`, `PaperLib.Nat.carmichaelIndex_561`, `PaperLib.Nat.isAtomicCarmichael_561`, `PaperLib.Nat.not_isCarmichael_561_sq`, `PaperLib.Nat.carmichael_561_sq`, `PaperLib.Nat.not_isCarmichael_341`, `PaperLib.Nat.checkCarmichaelCert_561_true`, `PaperLib.Nat.checkCarmichaelCert_341_false`.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Pseudoprime.Carmichael (Carmichael Numbers, Carmichael Index, and Korselt Certification). (16 declarations; Alford, Granville & Pomerance 1994; Pomerance, Selfridge & Wagstaff 1980)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Pseudoprime.Carmichael (Carmichael Numbers, Carmichael Index, and Korselt Certification). (15 declarations; Alford, Granville & Pomerance 1994; Pomerance, Selfridge & Wagstaff 1980)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Pseudoprime.Carmichael (Carmichael Numbers, Carmichael Index, and Korselt Certification). (15 declarations; Alford, Granville & Pomerance 1994; Pomerance, Selfridge & Wagstaff 1980)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Pseudoprime.Carmichael (Carmichael Numbers, Carmichael Index, and Korselt Certification). (7 declarations; Alford, Granville & Pomerance 1994; Pomerance, Selfridge & Wagstaff 1980)

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Ribenboim 1996](https://doi.org/10.1007/978-1-4612-0759-7), *The New Book of Prime Number Records*; [Alford, Granville & Pomerance 1994](https://doi.org/10.2307/2118576), *There are Infinitely Many Carmichael Numbers*; [Pomerance, Selfridge & Wagstaff 1980](https://doi.org/10.1090/s0025-5718-1980-0572872-7), *The pseudoprimes to 25 * 10^9*


### Matomäki Quadratic-Residue Carmichael Number Assembly

`PaperLib.NumberTheory.Pseudoprime.CarmichaelNumber.QuadraticResidueAssembly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pseudoprime/CarmichaelNumber/QuadraticResidueAssembly.lean) · 1 public theorems · 5 definitions · 1,031 lines

This module completes the asymptotic parameter selection and combinatorial assembly of Alford–Granville–Pomerance and Matomäki's lower bound on Carmichael numbers in quadratic-residue arithmetic progressions, building on `QuadraticResidueSubgroup`.

**Main results**

- `PaperLib.Nat.matomaki_carmichaelCountMod_of_smooth_and_exceptional`: the complete AGP–Matomäki assembly yielding $C(X; M, a) \ge X^{1/5}$ for all coprime quadratic residues $a \pmod M$ and all sufficiently large $X$, given the shifted-smooth prime lower bound and the exceptional-modulus Bombieri–Vinogradov bound.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Pseudoprime.CarmichaelNumber.QuadraticResidueAssembly (Matomäki Quadratic-Residue Carmichael Number Assembly). (1 declaration; Alford, Granville & Pomerance 1994; Matomäki 2013; Banks & Pomerance 2010)

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Ribenboim 1996](https://doi.org/10.1007/978-1-4612-0759-7), *The New Book of Prime Number Records*; [Alford, Granville & Pomerance 1994](https://doi.org/10.2307/2118576), *There are Infinitely Many Carmichael Numbers*; [Matomäki 2013](https://doi.org/10.1017/s1446788712000547), *Carmichael numbers in arithmetic progressions*; [Banks & Pomerance 2010](https://doi.org/10.1017/s1446788710000169), *On Carmichael numbers in arithmetic progressions*


### Quadratic-Residue Subgroup Trick and Carmichael Assembly Helpers

`PaperLib.NumberTheory.Pseudoprime.CarmichaelNumber.QuadraticResidueSubgroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pseudoprime/CarmichaelNumber/QuadraticResidueSubgroup.lean) · 10 public theorems · 0 definitions · 851 lines

This module formalizes the congruence-class construction, Matomäki's quadratic-residue subgroup trick via the Baker–Schmidt theorem, and the combinatorial, sieve, and group-theoretic assembly helpers for constructing Carmichael numbers in quadratic-residue arithmetic progressions.

**Main results**

- `PaperLib.Nat.lift_isSquare_zmod`: lifts a coprime square residue modulo $M$ to a coprime integer square root below $M$.
- `PaperLib.Nat.exists_coprime_modEq_three_four_and_two_odd_primeFactors`: constructs a coprime congruence class modulo $4 \prod_{r \in S} r$ that is $3 \pmod 4$ and $2 \pmod r$ for every odd prime $r \in S$.
- `PaperLib.Nat.gcd_lcm_sub_one_totient_dvd_two`: shows that if all primes $q \in \mathcal{Q}$ lie in the above congruence class for $S = \mathrm{primeFactors}(\varphi(M)) \setminus \{2\}$, then $\gcd(\mathrm{lcm}_{q \in \mathcal{Q}}(q - 1), \varphi(M)) \mid 2$.
- `PaperLib.Nat.zmod_units_pow_lcm_eq_one`: shows that $\mathrm{lcm}_{q \in \mathcal{Q}}(q - 1)$ annihilates the unit group $(\mathbb{Z} / (\prod_{q \in \mathcal{Q}} q)\mathbb{Z})^\times$.
- `PaperLib.Nat.exists_mul_subproduct_modEq_one_and_sq`: Matomäki's quadratic-residue subgroup trick via the Baker–Schmidt theorem in a direct product of finite abelian groups $G_1 \times G_2$.
- `PaperLib.Nat.pow_mul_choose_sub_le` and `PaperLib.Nat.card_powersetCard_filter_subset_eq`: binomial subset counting identities for avoiding exceptional moduli.
- `PaperLib.Nat.lcm_sub_one_le_exp`: exponential upper bound on $\mathrm{lcm}_{q \in \mathcal{Q}}(q
- 1)$ for shifted-smooth primes.
- `PaperLib.Nat.exists_coprime_prime_subset_of_good_subsets`: extracts a large prime set $\mathcal{P}$ with a common coprime cofactor $k$ from a large family of good prime subsets via Brun–Titchmarsh and Mertens estimates.
- `PaperLib.Nat.carmichaelCountMod_ge_of_prime_set`: converts a prime set $\mathcal{P}$ into a lower bound on the count $C(X; M, a)$ of Carmichael numbers congruent to $a \pmod M$.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Pseudoprime.CarmichaelNumber.QuadraticResidueSubgroup (Quadratic-Residue Subgroup Trick and Carmichael Assembly Helpers). (10 declarations; Alford, Granville & Pomerance 1994; Matomäki 2013; Banks & Pomerance 2010)

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Ribenboim 1996](https://doi.org/10.1007/978-1-4612-0759-7), *The New Book of Prime Number Records*; [Alford, Granville & Pomerance 1994](https://doi.org/10.2307/2118576), *There are Infinitely Many Carmichael Numbers*; [Matomäki 2013](https://doi.org/10.1017/s1446788712000547), *Carmichael numbers in arithmetic progressions*; [Banks & Pomerance 2010](https://doi.org/10.1017/s1446788710000169), *On Carmichael numbers in arithmetic progressions*


### Euler Pseudoprimes, Solovay–Strassen, and Strong Pseudoprimes

`PaperLib.NumberTheory.Pseudoprime.Euler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pseudoprime/Euler.lean) · 77 public theorems · 7 definitions · 1,357 lines

This module develops reusable infrastructure for Euler–Jacobi pseudoprimes, the Solovay–Strassen primality test, and Miller–Rabin strong pseudoprimes:

1. **Euler pseudoprimes (`PaperLib.Nat.EulerPsp`)**: composite odd natural numbers `n` passing Euler's Jacobi congruence `J(a | n) ≡ a ^ ((n - 1) / 2) (mod n)` for a coprime base `a`, together with decidability, projection lemmas, residue-class invariance modulo `n`, multiplicative closure and cancellation in the base, prime-divisor criterion, and implication to `Nat.FermatPsp`.
2. **Unit-group homomorphisms and `PaperLib.Nat.eulerLiarSubgroup`**: the Jacobi sign homomorphism `PaperLib.Nat.jacobiSignHom : (ZMod n)ˣ →* ℤˣ`, the unit-valued Jacobi homomorphism `PaperLib.Nat.jacobiUnitHom : (ZMod n)ˣ →* (ZMod n)ˣ`, the Euler-power homomorphism `PaperLib.Nat.eulerPowHom : (ZMod n)ˣ →* (ZMod n)ˣ`, their equalizer subgroup `PaperLib.Nat.eulerLiarSubgroup`, its restricted Jacobi-sign homomorphism `PaperLib.Nat.eulerLiarJacobiSignHom`, and cardinality bridges to `(Finset.range n).filter (EulerPsp n)` and `(Finset.Ico 1 n).filter (EulerPsp n)`.
3. **Solovay–Strassen theorem**: every odd composite `n` has a coprime Euler witness (`PaperLib.Nat.exists_coprime_not_eulerPsp`, `PaperLib.Nat.exists_not_mem_eulerLiarSubgroup`), so `PaperLib.Nat.eulerLiarSubgroup n hn ≠ ⊤` and at most half of the `(ZMod n)ˣ` units (or coprime bases below `n`) are Euler liars (`PaperLib.Nat.two_mul_card_eulerLiarSubgroup_le_totient`, `PaperLib.Nat.two_mul_card_eulerLiars_range_le_totient`).
4. **Miller–Rabin strong pseudoprimes (`PaperLib.Nat.StrongPsp`)**: definition via `padicValNat 2 (n - 1)`, decidability, basic API, implication to `Nat.FermatPsp` and `PaperLib.Nat.EulerPsp`, and sufficient conditions `PaperLib.Nat.EulerPsp.strongPsp_of_mod_four_eq_three` and `PaperLib.Nat.EulerPsp.strongPsp_of_pow_eq_neg_one`.
5. **Positive, negative, and sharpness witnesses**: `561` (base `2` vs `3`), `15`, `341` (Fermat pseudoprime failing Euler), `1729` (Euler pseudoprime failing Miller–Rabin), `25` (base `7`), and `2047` (base `2`).

**Main declarations**

- `PaperLib.Nat.EulerPsp`, `PaperLib.Nat.eulerPsp_def`, `PaperLib.Nat.eulerPsp_iff`, `PaperLib.Nat.instDecidableEulerPsp`, `PaperLib.Nat.EulerPsp.odd`, `PaperLib.Nat.EulerPsp.isComposite`, `PaperLib.Nat.EulerPsp.coprime`, `PaperLib.Nat.EulerPsp.pos_base`, `PaperLib.Nat.EulerPsp.one_lt`, `PaperLib.Nat.EulerPsp.four_le`, `PaperLib.Nat.EulerPsp.jacobiSym_eq_pow`, `PaperLib.Nat.eulerPsp_congr_base`, `PaperLib.Nat.eulerPsp_mod_base`, `PaperLib.Nat.eulerPsp_one`, `PaperLib.Nat.EulerPsp.mul_base`, `PaperLib.Nat.EulerPsp.pow_base`, `PaperLib.Nat.EulerPsp.of_mul_base`, `PaperLib.Nat.EulerPsp.fermatPsp`, `PaperLib.Nat.eulerPsp_of_forall_prime_dvd`.
- `PaperLib.Nat.jacobiSignHom`, `PaperLib.Nat.jacobiUnitHom`, `PaperLib.Nat.coe_jacobiUnitHom`, `PaperLib.Nat.jacobiUnitHom_eq_one_or_neg_one`, `PaperLib.Nat.eulerPowHom`, `PaperLib.Nat.eulerLiarSubgroup`, `PaperLib.Nat.mem_eulerLiarSubgroup_iff`, `PaperLib.Nat.eulerLiarJacobiSignHom`, `PaperLib.Nat.eulerPsp_iff_unitOfCoprime_mem`, `PaperLib.Nat.card_filter_range_eulerPsp_eq_natCard_eulerLiarSubgroup`, `PaperLib.Nat.card_filter_Ico_eulerPsp_eq_natCard_eulerLiarSubgroup`.
- `PaperLib.Nat.exists_not_mem_eulerLiarSubgroup`, `PaperLib.Nat.exists_coprime_not_eulerPsp`, `PaperLib.Nat.eulerLiarSubgroup_ne_top`, `PaperLib.Nat.two_mul_card_eulerLiarSubgroup_le_totient`, `PaperLib.Nat.two_mul_card_eulerLiars_range_le_totient`.
- `PaperLib.Nat.StrongPsp`, `PaperLib.Nat.strongPsp_def`, `PaperLib.Nat.strongPsp_iff`, `PaperLib.Nat.instDecidableStrongPsp`, `PaperLib.Nat.StrongPsp.fermatPsp`, `PaperLib.Nat.StrongPsp.eulerPsp`, `PaperLib.Nat.EulerPsp.strongPsp_of_mod_four_eq_three`, `PaperLib.Nat.EulerPsp.strongPsp_of_pow_eq_neg_one`.
- Witnesses `PaperLib.Nat.eulerPsp_561_two`, `PaperLib.Nat.not_eulerPsp_561_three`, `PaperLib.Nat.not_eulerPsp_15_two`, `PaperLib.Nat.fermatPsp_341_two_and_not_eulerPsp`, `PaperLib.Nat.eulerPsp_1729_two_and_not_strongPsp`, `PaperLib.Nat.strongPsp_25_seven`, `PaperLib.Nat.strongPsp_2047_two`, `PaperLib.Nat.not_strongPsp_15_two`, `PaperLib.Nat.not_strongPsp_561_two`.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Pseudoprime.Euler (Euler Pseudoprimes, Solovay–Strassen, and Strong Pseudoprimes). (15 declarations; Solovay & Strassen 1977; Rabin 1980)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Pseudoprime.Euler (Euler Pseudoprimes, Solovay–Strassen, and Strong Pseudoprimes). (15 declarations; Solovay & Strassen 1977; Rabin 1980)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Pseudoprime.Euler (Euler Pseudoprimes, Solovay–Strassen, and Strong Pseudoprimes). (15 declarations; Solovay & Strassen 1977; Rabin 1980)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Pseudoprime.Euler (Euler Pseudoprimes, Solovay–Strassen, and Strong Pseudoprimes). (15 declarations; Solovay & Strassen 1977; Rabin 1980)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Pseudoprime.Euler (Euler Pseudoprimes, Solovay–Strassen, and Strong Pseudoprimes). (15 declarations; Solovay & Strassen 1977; Rabin 1980)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Pseudoprime.Euler (Euler Pseudoprimes, Solovay–Strassen, and Strong Pseudoprimes). (2 declarations; Solovay & Strassen 1977; Rabin 1980)

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Ribenboim 1996](https://doi.org/10.1007/978-1-4612-0759-7), *The New Book of Prime Number Records*; [Solovay & Strassen 1977](https://doi.org/10.1137/0206006), *A Fast Monte-Carlo Test for Primality*; [Rabin 1980](https://doi.org/10.1016/0022-314x(80)90084-0), *Probabilistic algorithm for testing primality*


### Generalized Carmichael Sets and Predicates

`PaperLib.NumberTheory.Pseudoprime.GeneralizedCarmichael.Core` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pseudoprime/GeneralizedCarmichael/Core.lean) · 21 public theorems · 6 definitions · 211 lines

Flags: 2 formalization caveats

Core definitions and definitional APIs for generalized Carmichael sets $C_k$, strict generalized Carmichael sets $N_k$, $k$-Carmichael numbers, coprime generalized Carmichael sets $C'_k$, and $k$-Knödel numbers.

**Main declarations**

- `Nat.generalizedCarmichaelSet`: the set $C_k$ of natural numbers $n > \max(k, 0)$ such that $a^{(n - k + 1).\mathrm{toNat}} \equiv a \pmod n$ for all integers $a \in \mathbb{Z}$.
- `Nat.carmichaelModulus`: the progression modulus $\lambda(k) / \gcd(\lambda(k), k)$ for $k \in \mathbb{N}$.
- `Nat.strictGeneralizedCarmichaelSet`: the set $N_k$ obtained from $C_k$ for squarefree $k > 0$ by removing prime multiples $k p$ with $p \equiv 1 \pmod{\lambda(k) / \gcd(\lambda(k), k)}$.
- `Nat.IsKCarmichael`: predicate for positive squarefree $m$ satisfying $\lambda(m) \mid k (m - 1)$.
- `Nat.coprimeGeneralizedCarmichaelSet`: the set $C'_k$ of natural numbers $n > \max(k, 0)$ such that $a^{(n - k + 1).\mathrm{toNat}} \equiv a \pmod n$ for all integers $a \in \mathbb{Z}$ coprime to $n$.
- `Nat.IsKnodelNumber`: predicate for composite $k$-Knödel numbers $n \in C'_k$ ($k > 0$).

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Pseudoprime.GeneralizedCarmichael.Core (Generalized Carmichael Sets and Predicates). (15 declarations; Alford, Granville & Pomerance 1994; Pomerance, Selfridge & Wagstaff 1980)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Pseudoprime.GeneralizedCarmichael.Core (Generalized Carmichael Sets and Predicates). (6 declarations; Alford, Granville & Pomerance 1994; Pomerance, Selfridge & Wagstaff 1980)

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Ribenboim 1996](https://doi.org/10.1007/978-1-4612-0759-7), *The New Book of Prime Number Records*; [Alford, Granville & Pomerance 1994](https://doi.org/10.2307/2118576), *There are Infinitely Many Carmichael Numbers*; [Pomerance, Selfridge & Wagstaff 1980](https://doi.org/10.1090/s0025-5718-1980-0572872-7), *The pseudoprimes to 25 * 10^9*


### Inductive Zsigmondy Lifting for Exponential Congruences

`PaperLib.NumberTheory.Pseudoprime.KissPhong.ZsigmondyLifting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pseudoprime/KissPhong/ZsigmondyLifting.lean) · 4 public theorems · 1 definitions · 224 lines

This module formalizes inductive multiplicative-order lifting via Zsigmondy primitive prime divisors (the Kiss--Phong lifting lemmas) under standard Lean axioms.

**Main declarations**

- `Nat.infinite_composite_pow_sub_intCast_modEq_one_of_orderOf_dvd_lt`: generalized Kiss--Phong lifting lemma producing infinitely many composite $n > \max(k, 0)$ with $a^{n - k} \equiv 1 \pmod n$ for $k \in \mathbb{Z}$.
- `Nat.infinite_pow_sub_intCast_modEq_one_of_orderOf_dvd_lt`: generalized Kiss--Phong lifting lemma for $n > \max(k, 0)$ and $k \in \mathbb{Z}$.
- `Nat.infinite_composite_pow_sub_modEq_one_of_orderOf_dvd_lt`: positive-shift ($k > 0$) Kiss--Phong lifting lemma producing infinitely many composite $n > k$ with $a^{n - k} \equiv 1 \pmod n$.
- `Nat.infinite_pow_sub_modEq_one_of_orderOf_dvd_lt`: positive-shift ($k > 0$) Kiss--Phong lifting lemma for $n > k$.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Pseudoprime.KissPhong.ZsigmondyLifting (Inductive Zsigmondy Lifting for Exponential Congruences). (4 declarations; Zsigmondy 1892; Birkhoff & Vandiver 1904)

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Ribenboim 1996](https://doi.org/10.1007/978-1-4612-0759-7), *The New Book of Prime Number Records*; [Zsigmondy 1892](https://doi.org/10.1007/bf01692444), *Zur Theorie der Potenzreste*; [Birkhoff & Vandiver 1904](https://doi.org/10.2307/2007263), *On the Integral Divisors of a^n - b^n*


### Korselt's Criterion, Solovay--Strassen Index Bound, and the Monier--Rabin Quarter Bound

`PaperLib.NumberTheory.Pseudoprime.KorseltMonierRabin.MonierRabinBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pseudoprime/KorseltMonierRabin/MonierRabinBound.lean) · 31 public theorems · 3 definitions · 1,342 lines

This module develops the classical algebraic theory of pseudoprimes and probabilistic primality tests:

1. **Korselt's Criterion and Carmichael Numbers**: characterizes Carmichael numbers via the universal congruence $a^n \equiv a \pmod{n}$ for all integers $a$ and Korselt's squarefreeness and divisibility criterion $p - 1 \mid n - 1$, deduces parity and the three-prime lower bound, and records that $561 = 3 \cdot 11 \cdot 17$ is the least Carmichael number.
2. **Solovay--Strassen Euler--Jacobi Subgroup**: packages the Euler--Jacobi liar subgroup of $(\mathbb{Z}/n\mathbb{Z})^\times$ for odd $n$, proves that its index is at least $2$ (so at most $\varphi(n)/2$ units are Euler--Jacobi liars) for odd composite $n > 1$, and establishes membership of $-1$ and equality with $\top$ at odd primes.
3. **Exact Monier--Rabin Formula and the $1/4$ Strong-Liar Bound**: defines the strong-liar finset in $(\mathbb{Z}/n\mathbb{Z})^\times$ with algebraic and Euler--Jacobi inclusion API, proves Monier's exact Chinese Remainder Theorem counting formula via prime-power cyclic groups, and deduces the Monier--Rabin $1/4$ bound ($4 |L(n)| \le \varphi(n) \le n - 1$ for odd composite $n > 9$, and $4 |L(n)| \le n - 1$ for all odd composite $n > 1$) alongside sharpness at $n = 9$ and evaluations at $n = 9, 15, 25, 561$.

**Main definitions**

- `PaperLib.NumberTheory.Pseudoprime.eulerJacobiSubgroup`: the Euler--Jacobi liar subgroup of `(ZMod n)ˣ` for an odd modulus `n`.
- `PaperLib.NumberTheory.Pseudoprime.strongLiarSet`: the finite set of Miller--Rabin strong liars in `(ZMod n)ˣ`.

**Main results**

- `PaperLib.NumberTheory.Pseudoprime.isCarmichael_iff_forall_zmod_pow`, `PaperLib.NumberTheory.Pseudoprime.korseltCriterion_carmichaelNumber_iff`, `PaperLib.NumberTheory.Pseudoprime.isCarmichael_odd_and_three_primeFactors`, `PaperLib.NumberTheory.Pseudoprime.isLeast_carmichael_561`, `PaperLib.NumberTheory.Pseudoprime.carmichael_561_factorization`: Korselt's criterion and minimality of `561`.
- `PaperLib.NumberTheory.Pseudoprime.mem_eulerJacobiSubgroup_iff`, `PaperLib.NumberTheory.Pseudoprime.neg_one_mem_eulerJacobiSubgroup`, `PaperLib.NumberTheory.Pseudoprime.eulerJacobiSubgroup_eq_top_of_prime`, `PaperLib.NumberTheory.Pseudoprime.two_le_index_eulerJacobiSubgroup`, `PaperLib.NumberTheory.Pseudoprime.two_mul_card_eulerJacobiSubgroup_le_totient`: Solovay--Strassen subgroup characterization and index bound.
- `PaperLib.NumberTheory.Pseudoprime.mem_strongLiarSet_iff`, `PaperLib.NumberTheory.Pseudoprime.inv_mem_strongLiarSet_iff`, `PaperLib.NumberTheory.Pseudoprime.pow_sub_one_eq_one_of_mem_strongLiarSet`, `PaperLib.NumberTheory.Pseudoprime.mem_eulerJacobiSubgroup_of_mem_strongLiarSet`, `PaperLib.NumberTheory.Pseudoprime.mem_strongLiarSet_iff_isStrongProbablePrime`, `PaperLib.NumberTheory.Pseudoprime.strongLiarSet_eq_univ_of_prime`: algebraic, containment, and probable-primality API for `PaperLib.NumberTheory.Pseudoprime.strongLiarSet`.
- `PaperLib.NumberTheory.Pseudoprime.monier_twoAdicMin_eq_inf'`, `PaperLib.NumberTheory.Pseudoprime.monier_exact_card_strongLiarSet`: Monier's exact strong-liar counting formula.
- `PaperLib.NumberTheory.Pseudoprime.monierRabin_strongWitness_threeQuarters`, `PaperLib.NumberTheory.Pseudoprime.monierRabin_four_mul_card_le_sub_one`, `PaperLib.NumberTheory.Pseudoprime.card_strongLiarSet_nine`, `PaperLib.NumberTheory.Pseudoprime.card_strongLiarSet_fifteen`, `PaperLib.NumberTheory.Pseudoprime.card_strongLiarSet_twentyFive`, `PaperLib.NumberTheory.Pseudoprime.card_strongLiarSet_561`: the Monier--Rabin `1/4` bound, sharpness at `n = 9`, and concrete evaluations.

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Lucas Sequences: Laws of Apparition and Repetition

`PaperLib.NumberTheory.Pseudoprime.LucasApparitionRepetition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pseudoprime/LucasApparitionRepetition.lean) · 6 public theorems · 0 definitions · 341 lines

This module develops structural divisibility laws for two-parameter Lucas sequences $(U_n(P, Q))_{n \ge 0}$ and $(V_n(P, Q))_{n \ge 0}$ over commutative rings and the integers under standard Lean axioms, bridging to the canonical rank of apparition `lucasRank` from `PaperLib.NumberTheory.LehmerSequence.LucasBridge` and the odd-prime theory of `PaperLib.NumberTheory.LucasLehmer.ModPrime`.

**Main results**

- `PaperLib.NumberTheory.Pseudoprime.lucasU_sub_legendreSym`: Law of Apparition congruence $p \mid U_{|p - (D/p)|}(P, Q)$ for odd primes $p \nmid Q$.
- `PaperLib.NumberTheory.Pseudoprime.lucasSequence_rankOfApparition_dvd`: rank-of-apparition divisibility $r \mid |p - (D/p)|$ and $p \mid U_m(P, Q) \iff r \mid m$ for $r = \mathrm{lucasRank}\,P\,Q\,p$.
- `PaperLib.NumberTheory.Pseudoprime.two_dvd_sub_legendreSym_div_rank`: half-period parity criterion $2 \mid |p - (D/p)| / r \iff (Q/p) = 1$.
- `PaperLib.NumberTheory.Pseudoprime.lucasU_mul_eq_mul`: multiplicative composition law $U_{mk}(P, Q) = U_m(P, Q) \cdot U_k(V_m(P, Q), Q^m)$ over any commutative ring.
- `PaperLib.NumberTheory.Pseudoprime.two_pow_mul_lucasU_odd_eq`: odd-index binomial identity $2^{2m} U_{2m+1}(P, Q) = \sum_{k=0}^{m} \binom{2m+1}{2k+1} P^{2m-2k} (P^2 - 4Q)^k$.
- `PaperLib.NumberTheory.Pseudoprime.lucasSequence_lawOfRepetition`: Lucas Law of Repetition $v_p(U_{m p^e k}(P, Q)) = v_p(U_m(P, Q)) + e$.

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### The Miller--Rabin Primality Test and Strong Pseudoprimes

`PaperLib.NumberTheory.Pseudoprime.MillerRabin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pseudoprime/MillerRabin.lean) · 41 public theorems · 5 definitions · 843 lines

This module formalizes the Miller--Rabin strong probable-primality test, strong pseudoprimes, a kernel-fast logarithmic modular-exponentiation decision procedure, prime soundness and reduction to Fermat probable primality, the Rabin--Monier--Arnault squarefree characterization via `2`-adic valuations of multiplicative orders modulo prime factors, and Arnault's Jacobi-symbol criterion for constructing Carmichael numbers that are strong pseudoprimes.

**Main declarations**

- `Nat.twoAdicSplit`, `Nat.twoAdicSplit_def`, `Nat.odd_twoAdicSplit_snd`, `Nat.twoAdicSplit_snd_mul_two_pow`, `Nat.twoAdicSplit_fst_eq_factorization`, `Nat.twoAdicSplit_snd_eq_ordCompl`: fast $O(\log_2 m)$ `2`-adic splitting and bridges to `Nat.factorization` and `ordCompl[2]`.
- `Nat.IsStrongProbablePrime`, `Nat.isStrongProbablePrime_def`, `Nat.isStrongProbablePrime_iff`, `Nat.not_isStrongProbablePrime_zero`, `Nat.not_isStrongProbablePrime_one`, `Nat.not_isStrongProbablePrime_base_zero`, `Nat.isStrongProbablePrime_base_one`, `Nat.IsStrongPseudoprime`, `Nat.isStrongPseudoprime_def`, `Nat.isStrongPseudoprime_iff`: strong probable primes and strong pseudoprimes.
- `Nat.millerRabinLoop`, `Nat.decideStrongProbablePrime`, `Nat.decideStrongProbablePrime_eq_true_iff`, `Nat.instDecidableIsStrongProbablePrime`: kernel-fast Miller--Rabin Boolean checker and `Decidable` instance.
- `Nat.Prime.isStrongProbablePrime`, `Nat.Prime.isStrongProbablePrime_of_coprime`, `Nat.IsStrongProbablePrime.one_lt`, `Nat.IsStrongProbablePrime.coprime`, `Nat.IsStrongProbablePrime.zmod_pow_sub_one_eq_one`, `Nat.IsStrongProbablePrime.probablePrime`, `Nat.IsStrongPseudoprime.fermatPsp`: soundness on primes and reduction to Fermat probable primes and pseudoprimes.
- `Nat.isStrongProbablePrime_iff_zmod_of_odd_squarefree`, `Nat.isStrongProbablePrime_iff_of_odd_squarefree`, `Nat.IsCarmichael.isStrongProbablePrime_iff`, `Nat.IsCarmichael.isStrongPseudoprime_of_forall_prime_jacobiSym_eq_neg_one`: Rabin--Monier--Arnault squarefree characterization and Arnault's Jacobi-symbol criterion.
- `Nat.not_isStrongProbablePrime_561_two`, `Nat.isStrongPseudoprime_2047_two`, `Nat.not_isStrongProbablePrime_2047_three`, `Nat.isCarmichael_8911`, `Nat.isStrongPseudoprime_8911_three`, `Nat.probablePrime_three_zero_and_not_isStrongProbablePrime`, `Nat.not_isStrongProbablePrime_two_pow_176_prod_two`: positive, negative, sharpness, and 352-bit composite benchmarks.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Pseudoprime.MillerRabin (The Miller--Rabin Primality Test and Strong Pseudoprimes). (15 declarations; Rabin 1980; Jaeschke 1993)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Pseudoprime.MillerRabin (The Miller--Rabin Primality Test and Strong Pseudoprimes). (15 declarations; Rabin 1980; Jaeschke 1993)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Pseudoprime.MillerRabin (The Miller--Rabin Primality Test and Strong Pseudoprimes). (11 declarations; Rabin 1980; Jaeschke 1993)

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Ribenboim 1996](https://doi.org/10.1007/978-1-4612-0759-7), *The New Book of Prime Number Records*; [Rabin 1980](https://doi.org/10.1016/0022-314x(80)90084-0), *Probabilistic algorithm for testing primality*; [Jaeschke 1993](https://doi.org/10.1090/s0025-5718-1993-1192971-8), *On strong pseudoprimes to several bases*


### Euler–Jacobi Pseudoprimes, Primover Numbers, and Overpseudoprimes

`PaperLib.NumberTheory.Pseudoprime.Overpseudoprime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pseudoprime/Overpseudoprime.lean) · 37 public theorems · 4 definitions · 783 lines

This module develops reusable theory for base-$a$ Euler–Jacobi probable primes and pseudoprimes, primover numbers, and overpseudoprimes (Castillo–García-Pulgarín–Shevelev–Velásquez-Soto, 2012):

1. **Euler–Jacobi probable primes & pseudoprimes (`PaperLib.Nat.EulerJacobiProbablePrime`, `PaperLib.Nat.EulerJacobiPsp`)**: an odd integer $n > 1$ coprime to $b$ satisfying $b^{(n - 1) / 2} \equiv \left(\frac{b}{n}\right) \pmod n$ (Jacobi symbol). Every odd prime not dividing $b$ is an Euler–Jacobi probable prime, and every Euler–Jacobi probable prime (respectively pseudoprime) is a Fermat probable prime (`Nat.ProbablePrime`, respectively `Nat.FermatPsp`).
2. **Primover numbers & overpseudoprimes (`PaperLib.Nat.IsPrimover`, `PaperLib.Nat.Overpseudoprime`)**: an integer $n > 1$ coprime to $a$ such that every divisor $d > 1$ of $n$ has the same multiplicative order $\mathrm{ord}_d(a) = \mathrm{ord}_n(a)$ (equivalently, every prime divisor $q \mid n$ has $\mathrm{ord}_q(a) = \mathrm{ord}_n(a)$). Every primover number is a Fermat probable prime, and every odd primover number is an Euler–Jacobi probable prime (hence every odd overpseudoprime is both a Fermat pseudoprime and an Euler–Jacobi pseudoprime).
3. **Witnesses & separation**: positive overpseudoprime witnesses (`2047 = 23 \cdot 89` base $2$, `121 = 11^2` base $3$) and negative separation witnesses (`341 = 11 \cdot 31` base $2$ and `91 = 7 \cdot 13` base $3$ are Fermat pseudoprimes that are neither primover nor Euler–Jacobi probable primes).

**Main declarations**

- `PaperLib.Nat.EulerJacobiProbablePrime`, `PaperLib.Nat.eulerJacobiProbablePrime_iff`, `PaperLib.Nat.instDecidableEulerJacobiProbablePrime`, `PaperLib.Nat.Prime.eulerJacobiProbablePrime`, `PaperLib.Nat.EulerJacobiProbablePrime.probablePrime`.
- `PaperLib.Nat.EulerJacobiPsp`, `PaperLib.Nat.eulerJacobiPsp_iff`, `PaperLib.Nat.eulerJacobiPsp_iff_isComposite`, `PaperLib.Nat.instDecidableEulerJacobiPsp`, `PaperLib.Nat.EulerJacobiPsp.isComposite`, `PaperLib.Nat.EulerJacobiPsp.fermatPsp`.
- `PaperLib.Nat.IsPrimover`, `PaperLib.Nat.isPrimover_iff`, `PaperLib.Nat.isPrimover_of_prime`, `PaperLib.Nat.isPrimover_iff_forall_prime_dvd_orderOf_eq`, `PaperLib.Nat.IsPrimover.orderOf_dvd_sub_one`, `PaperLib.Nat.IsPrimover.probablePrime`, `PaperLib.Nat.IsPrimover.eulerJacobiProbablePrime`.
- `PaperLib.Nat.Overpseudoprime`, `PaperLib.Nat.overpseudoprime_iff`, `PaperLib.Nat.overpseudoprime_iff_isComposite`, `PaperLib.Nat.Overpseudoprime.isComposite`, `PaperLib.Nat.Overpseudoprime.fermatPsp`, `PaperLib.Nat.Overpseudoprime.eulerJacobiPsp`.
- Concrete witnesses: `PaperLib.Nat.overpseudoprime_2047_two`, `PaperLib.Nat.overpseudoprime_121_three`, `PaperLib.Nat.fermatPsp_341_two`, `PaperLib.Nat.not_eulerJacobiProbablePrime_341_two`, `PaperLib.Nat.not_isPrimover_341_two`, `PaperLib.Nat.fermatPsp_91_three`, `PaperLib.Nat.not_eulerJacobiProbablePrime_91_three`, `PaperLib.Nat.not_isPrimover_91_three`.

**Literature-linked results**

- *theorem, close match* — Theorems, asymptotic bounds, and structural characterizations proved in `PaperLib.NumberTheory.Pseudoprime.Overpseudoprime` covering Fermat, Euler-Jacobi, and Miller-Rabin strong probable primes, Carmichael numbers, and equal-order strong overpseudoprimes. (37 declarations; Pomerance, Selfridge & Wagstaff 1980; Solovay & Strassen 1977)

**Sources**: [Crandall & Pomerance 2005](https://doi.org/10.1007/0-387-28979-8), *Prime Numbers*; [Ribenboim 1996](https://doi.org/10.1007/978-1-4612-0759-7), *The New Book of Prime Number Records*; [Pomerance, Selfridge & Wagstaff 1980](https://doi.org/10.1090/s0025-5718-1980-0572872-7), *The pseudoprimes to 25 * 10^9*; [Solovay & Strassen 1977](https://doi.org/10.1137/0206006), *A Fast Monte-Carlo Test for Primality*


### Pocklington's Primality Criterion and Factored-Part Certificates

`PaperLib.NumberTheory.Pseudoprime.Pocklington` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pseudoprime/Pocklington.lean) · 14 public theorems · 1 definitions · 302 lines

This module formalizes Pocklington's primality theorem (1914) under standard Lean axioms, establishing both the prime-factor congruence $F \mid r - 1$ for every prime divisor $r \mid n$ and the primality conclusion under $n < (F + 1)^2$ from unit root-difference witnesses in `ZMod n`. It then develops a decidable single-base certificate checker `Nat.checkPocklingtonSingleBase` powered by Lean core's binary modular exponentiation `Nat.powMod`, proves its soundness without natural subtraction underflow, specializes it to $3$-smooth factored parts $F = 2 \cdot 3^k$, and records certified prime witnesses alongside the threshold sharpness counterexample at $n = 15$, $F = 2$.

**Main declarations**

- `Nat.prime_dvd_sub_one_of_pocklington`: Pocklington's prime-divisor congruence showing $F \mid r - 1$ for every prime $r \mid n$ when each prime $q \mid F$ admits $a \in \mathbb{Z}/n\mathbb{Z}$ with $a^{n - 1} = 1$ and `IsUnit (a ^ ((n - 1) / q) - 1)`.
- `Nat.prime_of_pocklington`: Pocklington's primality theorem deducing `n.Prime` when additionally $n < (F + 1)^2$.
- `Nat.checkPocklingtonSingleBase`, `Nat.checkPocklingtonSingleBase_def`, `Nat.checkPocklingtonSingleBase_eq_true_iff`, `Nat.cast_powMod_add_sub_one`, `Nat.prime_of_checkPocklingtonSingleBase`: decidable `Nat.powMod` single-base Pocklington certificate checker, subtraction-free `ZMod n` bridge, and soundness theorem.
- `Nat.mem_two_three_of_prime_dvd_two_mul_three_pow`, `Nat.prime_of_checkPocklingtonTwoThreePow`: specialization of `Nat.checkPocklingtonSingleBase` to smooth factored parts $F = 2 \cdot 3^k$ with prime divisor list `[2, 3]`.
- `Nat.prime_73_of_pocklington`, `Nat.prime_6763_of_pocklington`, `Nat.prime_10627_of_pocklington`, `Nat.prime_29947_of_pocklington`: explicit primes certified via `Nat.checkPocklingtonSingleBase`.
- `Nat.not_prime_15_pocklington_sharp`, `Nat.checkPocklingtonSingleBase_15_false`: sharpness of the bound $n < (F + 1)^2$ witnessed at the composite $n = 15 = 3 \cdot 5$ with $F = 2$ and $a = -1$.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Pseudoprime.Pocklington (Pocklington's Primality Criterion and Factored-Part Certificates). (14 declarations; Brillhart, Lehmer & Selfridge 1975; Pratt 1975)

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Ribenboim 1996](https://doi.org/10.1007/978-1-4612-0759-7), *The New Book of Prime Number Records*; [Brillhart, Lehmer & Selfridge 1975](https://doi.org/10.2307/2005583), *New Primality Criteria and Factorizations of 2^m +- 1*; [Pratt 1975](https://doi.org/10.1137/0204018), *Every Prime Has a Succinct Certificate*


### Lucas Primality Certificates and Fast Computable Jacobi Evaluation

`PaperLib.NumberTheory.Pseudoprime.PrimalityCert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pseudoprime/PrimalityCert.lean) · 48 public theorems · 6 definitions · 593 lines

Flags: 1 formalization caveat

This module develops Lucas's primality theorem (1876) in both `ZMod` and Lean core's kernel-friendly binary modular exponentiation `Nat.powMod` forms, a Pratt-style certificate checker backed by computable prime-factor stripping, and a public kernel-computable Jacobi symbol evaluator verified against Mathlib's `jacobiSym`.

**Main declarations**

- `PaperLib.Nat.prime_of_lucas`, `PaperLib.Nat.prime_of_lucas_powMod`: Lucas's primality criterion for $p > 1$ in `ZMod p` and `Nat.powMod` forms.
- `PaperLib.Nat.stripFactor`, `PaperLib.Nat.stripFactor_def`, `PaperLib.Nat.stripFactor_dvd`, `PaperLib.Nat.stripFactor_ne_zero`, `PaperLib.Nat.not_dvd_stripFactor`, `PaperLib.Nat.prime_dvd_stripFactor`, `PaperLib.Nat.prime_dvd_stripFactor_iff`: computable repeated prime-factor stripping with soundness lemmas.
- `PaperLib.Nat.stripFactors`, `PaperLib.Nat.stripFactors_def`, `PaperLib.Nat.mem_of_prime_dvd_of_stripFactors_eq_one`: list-based prime-factor stripping and completeness of the stripped prime list when the residue reduces to `1`.
- `PaperLib.Nat.checkLucasCert`, `PaperLib.Nat.checkLucasCert_def`, `PaperLib.Nat.checkLucasCert_eq_true_iff`, `PaperLib.Nat.prime_of_checkLucasCert`, `PaperLib.Nat.checkLucasCertList`, `PaperLib.Nat.checkLucasCertList_def`, `PaperLib.Nat.checkLucasCertList_eq_true_iff`, `PaperLib.Nat.primes_of_checkLucasCertList`: decidable Lucas certificate checkers and soundness theorems.
- `PaperLib.Nat.evalJacobiAux`, `PaperLib.Nat.evalJacobiAux_def`, `PaperLib.Nat.evalJacobi`, `PaperLib.Nat.evalJacobi_def`, `PaperLib.Nat.evalJacobiAux_eq_jacobiSym`, `PaperLib.Nat.evalJacobi_eq_jacobiSym`, `PaperLib.Nat.jacobiSym_list_prod_right`, `PaperLib.Nat.jacobiSym_mod_right_eval`: kernel-computable quadratic reciprocity evaluator for the Jacobi symbol with list-product and right-modulus lemmas.
- Positive, negative, and sharpness witnesses (`PaperLib.Nat.prime_7162849_of_lucas`, `PaperLib.Nat.checkLucasCert_15_false`, `PaperLib.Nat.checkLucasCert_561_false`, `PaperLib.Nat.checkLucasCertList_small_true`, `PaperLib.Nat.checkLucasCertList_small_false`, `PaperLib.Nat.evalJacobi_17_7162849`, `PaperLib.Nat.jacobiSym_17_7162849`, `PaperLib.Nat.evalJacobi_3_7`, `PaperLib.Nat.evalJacobi_2_5`, `PaperLib.Nat.evalJacobi_6_15`, `PaperLib.Nat.lucas_missing_factor_sharp`).

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Pseudoprime.PrimalityCert (Lucas Primality Certificates and Fast Computable Jacobi Evaluation). (15 declarations; Brillhart, Lehmer & Selfridge 1975; Pratt 1975)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Pseudoprime.PrimalityCert (Lucas Primality Certificates and Fast Computable Jacobi Evaluation). (15 declarations; Brillhart, Lehmer & Selfridge 1975; Pratt 1975)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Pseudoprime.PrimalityCert (Lucas Primality Certificates and Fast Computable Jacobi Evaluation). (15 declarations; Brillhart, Lehmer & Selfridge 1975; Pratt 1975)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Pseudoprime.PrimalityCert (Lucas Primality Certificates and Fast Computable Jacobi Evaluation). (3 declarations; Brillhart, Lehmer & Selfridge 1975; Pratt 1975)

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Ribenboim 1996](https://doi.org/10.1007/978-1-4612-0759-7), *The New Book of Prime Number Records*; [Brillhart, Lehmer & Selfridge 1975](https://doi.org/10.2307/2005583), *New Primality Criteria and Factorizations of 2^m +- 1*; [Pratt 1975](https://doi.org/10.1137/0204018), *Every Prime Has a Succinct Certificate*


### Proth, BLS–Williams, and Quadratic Frobenius Primality Theory

`PaperLib.NumberTheory.Pseudoprime.ProthWilliamsFrobenius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pseudoprime/ProthWilliamsFrobenius.lean) · 47 public theorems · 16 definitions · 980 lines

Deterministic primality certificates and quadratic Frobenius torus foundations under standard Lean axioms, bridging Proth's test, Pocklington–Lehmer and Brillhart–Lehmer–Selfridge–Williams $(N - 1, N + 1)$ certificates, Grantham's quadratic Frobenius probable-prime invariants, and the norm-one Lucas torus liar sets in `QuadraticAlgebra`.

**Main definitions**

- `PaperLib.NumberTheory.Pseudoprime.IsQuadraticFrobeniusProbablePrime`: Grantham's quadratic Frobenius probable-prime predicate for parameters `(P, Q)` and modulus `N`.
- `PaperLib.NumberTheory.Pseudoprime.quadFrobeniusRing`: quadratic Frobenius ring $R_D(N) = (\mathbb{Z}/N\mathbb{Z})[x]/(x^2 - D)$ realized via `QuadraticAlgebra`.
- `PaperLib.NumberTheory.Pseudoprime.quadFrobeniusConjHom`: conjugation automorphism on `(quadFrobeniusRing N D)ˣ`.
- `PaperLib.NumberTheory.Pseudoprime.lucasNormOneSubgroup`: norm-1 Lucas torus subgroup `{ γ ∈ R_D(N)ˣ | norm(γ) = 1 }`.
- `PaperLib.NumberTheory.Pseudoprime.strongLucasLiarSet`: strong-Lucas liar subset of `(quadFrobeniusRing N D)ˣ`.
- `PaperLib.NumberTheory.Pseudoprime.quadraticFrobeniusLiarSet`: quadratic Frobenius liar subset `{ α ∈ R_D(N)ˣ | α ^ N = star α }`.
- `PaperLib.NumberTheory.Pseudoprime.strongQuadFrobeniusLiarSet`: strong quadratic Frobenius liar subset.
- `PaperLib.NumberTheory.Pseudoprime.lucasQuadRingEquivQuadFrobeniusRing`: explicit ring isomorphism `LucasQuadraticRing N P Q ≃+* quadFrobeniusRing N (P ^ 2 - 4 * Q)` for odd `N`.

**Main results**

- **Proth's theorem**:
- `PaperLib.NumberTheory.Pseudoprime.prothTheorem_kTwoPowN_primality_iff`, `PaperLib.NumberTheory.Pseudoprime.prothTheorem_jacobiSym_primality_iff`: bidirectional primality criteria for $k \cdot 2^n + 1$, with concrete prime witnesses `prothTheorem_prime_13`, `prothTheorem_prime_41`, and sharpness witness `prothTheorem_sharp_85`.
- **Pocklington–Lehmer and combined BLS–Williams $N^{1/3}$ certificates**:
- `PaperLib.NumberTheory.Pseudoprime.pocklingtonLehmer_partialFactor_prime`, `PaperLib.NumberTheory.Pseudoprime.blsWilliams_primeFactor_dvd`, `PaperLib.NumberTheory.Pseudoprime.blsWilliams_combined_partialFactor_prime`, and witness `PaperLib.NumberTheory.Pseudoprime.blsWilliams_prime_101`.
- **Grantham's quadratic Frobenius ring invariants**:
- `PaperLib.NumberTheory.Pseudoprime.Prime.isQuadraticFrobeniusProbablePrime`, `PaperLib.NumberTheory.Pseudoprime.lucasQuadRoot_pow_eq_conj_lucasU`, `PaperLib.NumberTheory.Pseudoprime.lucasQuadRoot_pow_eq_conj_lucasV`, `PaperLib.NumberTheory.Pseudoprime.lucasQuadRoot_pow_eq_conj_Q_pow_sub_one`, `PaperLib.NumberTheory.Pseudoprime.IsQuadraticFrobeniusProbablePrime.isLucasProbablePrime`, `PaperLib.NumberTheory.Pseudoprime.IsQuadraticFrobeniusProbablePrime.lucasV_add_one`, `PaperLib.NumberTheory.Pseudoprime.IsQuadraticFrobeniusProbablePrime.Q_pow_sub_one`, and `PaperLib.NumberTheory.Pseudoprime.isQuadraticFrobeniusProbablePrime_7_fib`.
- **Norm-1 Lucas torus and liar-set bridges**:
- `PaperLib.NumberTheory.Pseudoprime.finite_quadFrobeniusRing`, `PaperLib.NumberTheory.Pseudoprime.exists_unit_half_lucasQuad_of_odd`, `PaperLib.NumberTheory.Pseudoprime.isStrongLucasCongruent_iff_mem_strongLucasLiarSet`, `PaperLib.NumberTheory.Pseudoprime.IsQuadraticFrobeniusProbablePrime.mem_quadraticFrobeniusLiarSet` and membership lemmas for `lucasNormOneSubgroup`, `strongLucasLiarSet`, `quadraticFrobeniusLiarSet`, and `strongQuadFrobeniusLiarSet`.

**Sources**: [Crandall & Pomerance 2001](https://doi.org/10.1007/978-1-4684-9316-0), *Prime Numbers: A Computational Perspective*; [Riesel 1985](https://doi.org/10.1007/978-1-4757-1089-2), *Prime Numbers and Computer Methods for Factorization*; [Baillie & Wagstaff 1980](https://doi.org/10.1090/s0025-5718-1980-0583518-6), *Lucas Pseudoprimes*; [Pomerance, Selfridge & Wagstaff 1980](https://doi.org/10.1090/s0025-5718-1980-0572872-7), *The pseudoprimes to 25 * 10^9*; [Williams 1982](https://doi.org/10.2140/pjm.1982.98.477), *A class of primality tests for trinomials which includes the Lucas-Lehmer test*; [Brillhart, Lehmer & Selfridge 1975](https://doi.org/10.1090/s0025-5718-1975-0384673-1), *New primality criteria and factorizations of 2^m +- 1*


### Strong Lucas Pseudoprimes and Division-Free Binary Lucas Evaluation

`PaperLib.NumberTheory.Pseudoprime.StrongLucas` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pseudoprime/StrongLucas.lean) · 39 public theorems · 15 definitions · 1,147 lines

This file develops integer-cast transport, companion odd-multiple divisibility, dyadic product expansion, and division-free $O(\log k)$ binary evaluation for the Lucas sequences `LinearRecurrence.lucasU` and `LinearRecurrence.lucasV` under standard Lean axioms, together with a modular `ℕ × ℕ` binary evaluator `Nat.lucasModPair`, the standard and Baillie--PSW / Selfridge strong Lucas congruence, probable prime, and pseudoprime predicates, automatic coprimality $\gcd(n, 2 Q D) = 1$, a verified computable strong Lucas decision procedure, prime soundness via quadratic algebras over `ZMod p`, and classical separation witnesses ($323$, $5459$, and $5777$).

**Main definitions**

- `LinearRecurrence.lucasFastPair`: division-free $O(\log k)$ binary evaluator returning `(lucasU p q k, lucasU p q (k + 1))` over any commutative ring.
- `Nat.lucasModPair`: modular binary Lucas pair evaluator reducing modulo `n` at every step on `ℕ × ℕ`.
- `Nat.IsStrongLucasCongruent`, `Nat.IsStrongLucasProbablePrime`, `Nat.IsStrongLucasPseudoprime`, `Nat.IsLucasProbablePrime`, `Nat.IsLucasPseudoprime`, `Nat.decideStrongLucasCongruent`: standard and strong Lucas congruence, probable prime, and pseudoprime predicates together with a verified fast Boolean decision procedure.

**Main results**

- `LinearRecurrence.intCast_lucasU`, `LinearRecurrence.intCast_lucasV`: integer-cast transport for Lucas sequences.
- `LinearRecurrence.lucasV_dvd_lucasV_two_mul_add_one_mul`, `LinearRecurrence.lucasV_dvd_lucasV_mul_of_odd`, `LinearRecurrence.lucasU_mul_two_pow`: companion odd-multiple divisibility $V_k \mid V_{(2t + 1)k}$ and dyadic product identity `U_{d * 2 ^ s} = U_d * ∏ r ∈ Finset.range s, V_{d * 2 ^ r}`.
- `LinearRecurrence.lucasFastPair_eq`, `LinearRecurrence.lucasV_eq_of_lucasFastPair`: correctness of the division-free binary evaluator over any commutative ring.
- `Nat.natCast_lucasModPair_fst`, `Nat.natCast_lucasModPair_snd`, `Nat.lucasModPair_fst_lt`, `Nat.lucasModPair_fst_eq_val`: correctness and canonical reduction bounds for `Nat.lucasModPair`.
- `Nat.decideStrongLucasCongruent_eq_true_iff`, `Nat.IsStrongLucasCongruent.lucasU_add_one_eq_zero`, `Nat.IsStrongLucasProbablePrime.isLucasProbablePrime`, `Nat.IsStrongLucasPseudoprime.isLucasPseudoprime`: decision-procedure soundness/completeness and implication from strong to standard Lucas classes.
- `Nat.IsLucasProbablePrime.isCoprime_two_mul_Q_mul_disc`, `Nat.IsLucasProbablePrime.gcd_two_mul_Q_mul_disc_eq_one`, `Nat.IsStrongLucasProbablePrime.isCoprime_two_mul_Q_mul_disc`, `Nat.IsStrongLucasProbablePrime.gcd_two_mul_Q_mul_disc_eq_one`: automatic coprimality $\gcd(n, 2 Q (P^2 - 4 Q)) = 1$ for standard and strong Lucas probable primes.
- `Nat.Prime.lucasU_add_one_eq_zero_of_jacobiSym_eq_neg_one`, `Nat.Prime.isStrongLucasProbablePrime`: prime soundness for odd primes `p` with `jacobiSym (P ^ 2 - 4 * Q) p = -1`.
- `Nat.lucasU_323_dvd_and_not_isStrongLucasPseudoprime`, `Nat.isStrongLucasPseudoprime_5459`, `Nat.isStrongLucasPseudoprime_5777`: classical witnesses separating standard and strong Lucas pseudoprimes and both branches of the strong Lucas congruence.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Pseudoprime.StrongLucas (Strong Lucas Pseudoprimes and Division-Free Binary Lucas Evaluation). (13 declarations; Baillie & Wagstaff 1980; Pomerance, Selfridge & Wagstaff 1980)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Pseudoprime.StrongLucas (Strong Lucas Pseudoprimes and Division-Free Binary Lucas Evaluation). (15 declarations; Baillie & Wagstaff 1980; Pomerance, Selfridge & Wagstaff 1980)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Pseudoprime.StrongLucas (Strong Lucas Pseudoprimes and Division-Free Binary Lucas Evaluation). (11 declarations; Baillie & Wagstaff 1980; Pomerance, Selfridge & Wagstaff 1980)

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Ribenboim 1996](https://doi.org/10.1007/978-1-4612-0759-7), *The New Book of Prime Number Records*; [Baillie & Wagstaff 1980](https://doi.org/10.1090/s0025-5718-1980-0583518-6), *Lucas Pseudoprimes*; [Pomerance, Selfridge & Wagstaff 1980](https://doi.org/10.1090/s0025-5718-1980-0572872-7), *The pseudoprimes to 25 * 10^9*


### Norm-1 Lucas Torus, Strong-Lucas & QFT Liar Bounds, and Baillie–PSW Bounds

`PaperLib.NumberTheory.Pseudoprime.StrongLucasBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pseudoprime/StrongLucasBounds.lean) · 6 public theorems · 17 definitions · 1,311 lines

Quantitative liar bounds in the norm-1 Lucas torus `lucasNormOneSubgroup N D` and quadratic Frobenius ring `quadFrobeniusRing N D`, together with structural constraints on composite numbers passing the Baillie–PSW primality test, formalized under standard Lean axioms.

**Main results**

- **Exact `1/2` and `1/4` Strong-Lucas Liar Bounds**:
- `PaperLib.NumberTheory.Pseudoprime.strongLucasLiarSet_card_le`: exact `1/2` strong-Lucas liar bound `2 * Nat.card (strongLucasLiarSet N D) ≤ Nat.card (lucasNormOneSubgroup N D)` for odd composite `N > 1` with `jacobiSym D N = -1`.
- `PaperLib.NumberTheory.Pseudoprime.strongLucasLiarSet_card_le_of_not_squarefree_semiprime`: sharpened `1/4` strong-Lucas liar bound when `N` is not a squarefree semiprime.
- **Exact `1/4` Grantham Strong-QFT Liar Bound**:
- `PaperLib.NumberTheory.Pseudoprime.strongQuadFrobeniusLiarSet_card_le`: `4 * Nat.card (strongQuadFrobeniusLiarSet N D) ≤ Nat.card (quadFrobeniusRing N D)ˣ`.
- **Baillie–PSW & Wieferich Structural Constraints**:
- `PaperLib.NumberTheory.Pseudoprime.isStrongBailliePSWPseudoprime_wieferich_of_sq_dvd`: Wieferich congruence `(2 : ZMod (p ^ 2)) ^ (p - 1) = 1` when `p ^ 2 ∣ N`.
- `PaperLib.NumberTheory.Pseudoprime.bailliePSW_strongLucas_pseudoprimeBound`: combined structural constraints for Baillie–PSW and strong-Lucas composites.
- **Sharpness Witness**:
- `PaperLib.NumberTheory.Pseudoprime.strongLucasLiarSet_35_two_sharp`: equality witness at `N = 35`, `D = 2`.

**Sources**: [Crandall & Pomerance 2001](https://doi.org/10.1007/978-1-4684-9316-0), *Prime Numbers: A Computational Perspective*; [Ribenboim 1996](https://doi.org/10.1007/978-1-4612-0759-7), *The New Book of Prime Number Records*; [Baillie & Wagstaff 1980](https://doi.org/10.1090/s0025-5718-1980-0583518-6), *Lucas Pseudoprimes*; [Pomerance, Selfridge & Wagstaff 1980](https://doi.org/10.1090/s0025-5718-1980-0572872-7), *The pseudoprimes to 25 * 10^9*


