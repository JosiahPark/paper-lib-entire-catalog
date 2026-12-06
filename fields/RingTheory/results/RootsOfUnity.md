# Roots Of Unity

Area `PaperLib.RingTheory.RootsOfUnity` of DeepMind's PaperLib: 8 modules, 224 public theorems, 24 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CoprimeDeterminant` | 40 | Three-Row Root-of-Unity Determinants with Coprime Orders |
| `CyclotomicUnits` | 31 | Cyclotomic Units, Prime-Power Valuations, and Rational Root Sums |
| `DenominatorSharing` | 27 | Prime-Power Denominator Sharing in Vanishing Root-of-Unity Sums |
| `DifferenceMultiset` | 22 | Root-of-Unity Difference Multisets and Complex Multiplicity One |
| `KummerElimination` | 30 | Local Kummer Surjectivity and Local Divisor Presentations |
| `LamLeung` | 12 | Composite Vanishing Sums and the Lam--Leung Theorem |
| `MinimalVanishingSum` | 19 | Minimal Vanishing Sums of Roots of Unity and Mann's Theorem |
| `VanishingSum` | 43 | Vanishing Sums of Roots of Unity in Characteristic Zero |

### Three-Row Root-of-Unity Determinants with Coprime Orders

`PaperLib.RingTheory.RootsOfUnity.CoprimeDeterminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RootsOfUnity/CoprimeDeterminant.lean) · 40 public theorems · 3 definitions · 954 lines

This module develops the $3 \times 3$ unit-row Vandermonde-type determinant `rootsOfUnity.threeRowDet` and its cofactor vector `rootsOfUnity.threeRowCofactor`, classifies when `rootsOfUnity.threeRowDet` vanishes on triples of roots of unity of pairwise coprime positive orders over arbitrary characteristic-zero integral domains (following W. Liu, *Comm. Pure Appl. Math.* 77 (2024), 1126–1146, Lemma 3.5), and derives complex exponential and cofactor hyperplane corollaries together with non-vacuity and hypothesis-sharpness witnesses:

1. **Three-row unit determinant and cofactor algebra**: over any commutative ring $R$, `rootsOfUnity.threeRowDet` evaluates $\det \begin{psmallmatrix} 1 & 1 & 1 \\ a_0 & a_1 & a_2 \\ b_0 & b_1 & b_2 \end{psmallmatrix} = (a_1 - a_0)(b_2 - b_0) - (a_2 - a_0)(b_1 - b_0)$ (`rootsOfUnity.threeRowDet_eq`), satisfies skew-symmetry (`rootsOfUnity.threeRowDet_swap`) and vanishes in all six degenerate row/column configurations (`rootsOfUnity.threeRowDet_eq_zero_of_cases`). Its cofactor vector `rootsOfUnity.threeRowCofactor` annihilates $(1, 1, 1)$ and $a$ (`rootsOfUnity.sum_threeRowCofactor`, `rootsOfUnity.sum_mul_threeRowCofactor`) and pairs with $b$ to `-rootsOfUnity.threeRowDet a b` (`rootsOfUnity.sum_mul_threeRowCofactor_eq_neg_threeRowDet`).
2. **Classification over $\mathbb{C}$ and characteristic-zero integral domains**: coprime torsion triviality in any monoid (`rootsOfUnity.eq_one_of_pow_eq_one_of_coprime`), unit-circle conjugation $z \overline{z} = 1$, and quadratic Vandermonde elimination classify vanishing determinants over $\mathbb{C}$ (`rootsOfUnity.threeRowDet_eq_zero_iff_complex`), and cyclotomic divisibility in $\mathbb{Z}[X]$ transfers the six-case classification to every characteristic-zero integral domain (`rootsOfUnity.threeRowDet_eq_zero_iff`, `rootsOfUnity.det_threeRow_eq_zero_iff`).
3. **Complex exponential specialization, cofactor hyperplanes, and sharpness**: residue classifications for $\exp(2 \pi i l_j / q_j)$ (`rootsOfUnity.threeRowDet_exp_eq_zero_iff`, `rootsOfUnity.det_threeRow_exp_eq_zero_iff`, `rootsOfUnity.threeRowDet_exp_fin_eq_zero_iff`), cofactor hyperplane separation when two entries of $a$ differ from $1$ (`rootsOfUnity.sum_mul_threeRowCofactor_ne_zero`, `rootsOfUnity.sum_exp_mul_threeRowCofactor_ne_zero`), non-vacuity at $q = (2, 3, 5)$ over $\mathbb{C}$ (`rootsOfUnity.exists_threeRowDet_ne_zero_two_three_five_complex`), failure without pairwise coprimality at $q = (2, 4, 6)$ over $\mathbb{C}$ (`rootsOfUnity.exists_threeRowDet_eq_zero_noncoprime_complex`), and failure in positive characteristic over $\mathbb{Z} / 31 \mathbb{Z}$ at $q = (2, 3, 5)$ (`rootsOfUnity.exists_threeRowDet_eq_zero_zmod_thirtyOne`).

**Main declarations**

- `rootsOfUnity.threeRowDet`, `rootsOfUnity.threeRowDet_def`, `rootsOfUnity.threeRowDet_eq`, `rootsOfUnity.threeRowDet_swap`, `rootsOfUnity.threeRowDet_self`, `rootsOfUnity.threeRowDet_eq_zero_of_col_eq`, `rootsOfUnity.threeRowDet_eq_zero_of_forall_left_eq_one`, `rootsOfUnity.threeRowDet_eq_zero_of_forall_right_eq_one`, `rootsOfUnity.threeRowDet_eq_zero_of_eq`, `rootsOfUnity.threeRowDet_eq_zero_of_zero_one_eq_one`, `rootsOfUnity.threeRowDet_eq_zero_of_zero_two_eq_one`, `rootsOfUnity.threeRowDet_eq_zero_of_one_two_eq_one`, `rootsOfUnity.threeRowDet_eq_zero_of_cases`: three-row unit determinant and degenerate cases.
- `rootsOfUnity.threeRowCofactor`, `rootsOfUnity.threeRowCofactor_def`, `rootsOfUnity.threeRowCofactor_zero`, `rootsOfUnity.threeRowCofactor_one`, `rootsOfUnity.threeRowCofactor_two`, `rootsOfUnity.sum_threeRowCofactor`, `rootsOfUnity.sum_mul_threeRowCofactor`, `rootsOfUnity.sum_mul_threeRowCofactor_eq_neg_threeRowDet`, `rootsOfUnity.sum_mul_threeRowCofactor_eq_threeRowDet_swap`, `rootsOfUnity.sum_mul_threeRowCofactor_eq_zero_iff`: cofactor vector and orthogonality identities.
- `rootsOfUnity.eq_one_of_pow_eq_one_of_coprime`, `rootsOfUnity.threeRowDet_eq_zero_iff_complex`, `rootsOfUnity.threeRowDet_eq_zero_iff`, `rootsOfUnity.det_threeRow_eq_zero_iff`: coprime torsion triviality and the characteristic-zero six-case determinant vanishing theorem.
- `rootsOfUnity.threeRowDet_exp_eq_zero_iff`, `rootsOfUnity.det_threeRow_exp_eq_zero_iff`, `rootsOfUnity.threeRowDet_exp_fin_eq_zero_iff`, `rootsOfUnity.threeRowCofactor_eq_zero_iff`, `rootsOfUnity.threeRowCofactor_two_ne_zero`, `rootsOfUnity.threeRowCofactor_ne_zero`, `rootsOfUnity.exists_sum_eq_zero_forall_sum_mul_ne_zero`, `rootsOfUnity.exists_sum_eq_zero_forall_sum_exp_mul_ne_zero`, `rootsOfUnity.threeRowDet_ne_zero_of_ne_one_pair`, `rootsOfUnity.sum_mul_threeRowCofactor_ne_zero_of_ne_one_pair`, `rootsOfUnity.sum_mul_threeRowCofactor_ne_zero`, `rootsOfUnity.sum_exp_mul_threeRowCofactor_ne_zero`: complex exponential residue classification and cofactor hyperplane nonvanishing corollaries.
- `rootsOfUnity.exists_threeRowDet_ne_zero_two_three_five_complex`, `rootsOfUnity.exists_threeRowDet_eq_zero_noncoprime_complex`, `rootsOfUnity.exists_threeRowDet_eq_zero_zmod_thirtyOne`: non-vacuity and sharpness witnesses.

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Conway & Jones 1976](https://doi.org/10.4064/aa-30-3-229-240), *Trigonometric diophantine equations (On vanishing sums of roots of unity)*; [Mann 1965](https://doi.org/10.1112/s0025579300005210), *On linear relations between roots of unity*; [Lam & Leung 2000](https://doi.org/10.1006/jabr.1999.8089), *On Vanishing Sums of Roots of Unity*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Cyclotomic Units, Prime-Power Valuations, and Rational Root Sums

`PaperLib.RingTheory.RootsOfUnity.CyclotomicUnits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RootsOfUnity/CyclotomicUnits.lean) · 31 public theorems · 1 definitions · 803 lines

Evaluating `Φ_n(X) = ∏ η ∈ primitiveRoots n A, (X - η)` at `X = 1` over an integral domain `A` with a primitive `n`-th root of unity `ζ` (`n ≥ 1`) separates prime-power conductors `n = p ^ (k + 1)` (where `(ζ - 1) ^ φ(p ^ (k + 1))` is associated to `p`) from composite conductors divisible by two or more primes (where `1 - ζ ^ j` and `ζ ^ j - 1` for `j.Coprime n` are units in `ℤ[ζ] ⊆ A`). We establish this dichotomy with valuation and ultrametric norm corollaries, prove the coset distribution identity and the concrete contrast between `Cyclotomic 4` and `Cyclotomic 6`, and derive characteristic-free weighted partial fractions, double-pole identities, and punctured Eisenstein--cotangent sums over arbitrary fields.

**Main declarations**

- `IsPrimitiveRoot.prod_one_sub_primitiveRoots_prime_pow`, `IsPrimitiveRoot.associated_sub_one_pow_totient_prime_pow`, `IsPrimitiveRoot.associated_sub_one_pow_prime_pow`, `IsPrimitiveRoot.valuation_natCast_eq_valuation_sub_one_pow_totient_prime_pow`, `IsPrimitiveRoot.valuation_natCast_eq_valuation_sub_one_pow_prime_pow`: prime-power primitive-root product, association `(ζ - 1) ^ φ(p ^ (k + 1)) ~ p`, and bounded-valuation identity.
- `IsPrimitiveRoot.prod_one_sub_primitiveRoots_of_not_prime_pow`, `IsPrimitiveRoot.isUnit_one_sub_pow_adjoin_of_not_prime_pow`, `IsPrimitiveRoot.isUnit_pow_sub_one_adjoin_of_not_prime_pow`, `IsPrimitiveRoot.cyclotomicSubOneUnit`, `IsPrimitiveRoot.cyclotomicSubOneUnit_def`, `IsPrimitiveRoot.coe_cyclotomicSubOneUnit`, `IsPrimitiveRoot.isUnit_one_sub_pow_of_not_prime_pow`, `IsPrimitiveRoot.isUnit_pow_sub_one_of_not_prime_pow`, `IsPrimitiveRoot.isUnit_one_sub_of_not_prime_pow`, `IsPrimitiveRoot.isUnit_sub_one_of_not_prime_pow`, `IsPrimitiveRoot.valuation_pow_sub_one_eq_one_of_not_prime_pow`, `IsPrimitiveRoot.valuation_one_sub_pow_eq_one_of_not_prime_pow`, `IsPrimitiveRoot.norm'_pow_sub_one_eq_one_of_not_prime_pow`: composite-conductor cyclotomic unit theorem in `ℤ[ζ]` and `A`, plus valuation and ultrametric norm corollaries.
- `IsPrimitiveRoot.prod_sub_pow_eq_pow_sub_one`, `IsPrimitiveRoot.prod_one_sub_mul_pow_eq_one_sub_pow`, `IsPrimitiveRoot.prod_one_sub_pow_add_mul_eq`: polynomial root product and cyclotomic coset distribution identities over integral domains.
- `TauCeti.Cyclotomic.not_isUnit_zeta_four_sub_one`, `TauCeti.Cyclotomic.isUnit_zeta_six_sub_one`: sharpness contrast between conductors `4` and `6`.
- `IsPrimitiveRoot.sum_pow_mul_inv_pow_mul_sub_one`, `IsPrimitiveRoot.sum_pow_mul_inv_pow_mul_sub_one_of_pos`, `IsPrimitiveRoot.sum_pow_mul_div_pow_mul_sub_one_sq`, `IsPrimitiveRoot.sum_inv_pow_mul_sub_one_sq`: weighted and double-pole partial-fraction sums.
- `IsPrimitiveRoot.sub_one_mul_sum_mul_pow_eq_natCast`, `IsPrimitiveRoot.two_mul_sum_Ico_inv_pow_sub_one`, `IsPrimitiveRoot.sum_Ico_inv_pow_sub_one`, `IsPrimitiveRoot.twelve_mul_sum_Ico_inv_pow_sub_one_sq`, `IsPrimitiveRoot.twelve_mul_sum_Ico_pow_div_pow_sub_one_sq`: difference-inverse formula, punctured linear sum, and characteristic-free Eisenstein--cotangent square sums.

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Prime-Power Denominator Sharing in Vanishing Root-of-Unity Sums

`PaperLib.RingTheory.RootsOfUnity.DenominatorSharing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RootsOfUnity/DenominatorSharing.lean) · 27 public theorems · 0 definitions · 587 lines

This module develops modular cyclotomic non-divisibility, prime divisibility of integer coefficients in vanishing sums of roots of unity, least-common-multiple $p$-adic cofactor valuations, and the resulting prime-power denominator-sharing theorems over characteristic-zero fields and $\mathbb{C}$:

1. **Modular cyclotomic non-divisibility and primitive-root nonvanishing**: if $H \in \mathbb{Z}[X]$ is monic of positive degree and a prime $q$ does not divide $B_0 \in \mathbb{Z}$, then reduction modulo $q$ forces $H \nmid B_0 + q Q$ in $\mathbb{Z}[X]$ (`Polynomial.Monic.not_dvd_C_add_C_mul_of_prime_not_dvd`). In particular, $\Phi_g \nmid B_0 + q Q$ for $g > 0$ (`Polynomial.not_cyclotomic_dvd_C_add_C_mul_of_prime_not_dvd`), and $B_0 + q Q(\varepsilon) \ne 0$ for any primitive $g$-th root of unity $\varepsilon$ in a characteristic-zero domain (`IsPrimitiveRoot.aeval_C_add_C_mul_ne_zero`, `IsPrimitiveRoot.dvd_of_aeval_C_add_C_mul_eq_zero`, `Complex.aeval_exp_C_add_C_mul_ne_zero`).
2. **Prime divisibility of coefficients in vanishing integer root-of-unity combinations**: if $B_0 + \sum_{n \in s} B_n \varepsilon^{\gamma_n} = 0$ with $q \mid B_n$ for all $n \in s$, then $q \mid B_0$ (`IsPrimitiveRoot.dvd_of_add_sum_intCast_mul_pow_eq_zero`). By cyclic generation of $g$-th roots of unity (`rootsOfUnity.exists_isPrimitiveRoot_dvd_of_pow_eq_one`), the same prime divisibility conclusion holds for any vanishing combination $\sum_{n \in s} B_n a_n = 0$ with $a_n^g = 1$ and $q \mid B_n$ for $n \ne k$ (`IsPrimitiveRoot.dvd_coeff_of_sum_intCast_mul_pow_eq_zero`, `Complex.dvd_coeff_of_sum_intCast_mul_pow_eq_zero`).
3. **Least-common-multiple cofactors and prime-adic valuations**: positivity and exact division identities for $B = \mathrm{lcm}_{n \in s}\,e_n$ (`Nat.finset_lcm_pos`, `Nat.finset_lcm_div_mul_cancel`), prime-adic valuation monotonicity and equality at a maximizer (`Nat.padicValNat_finset_lcm_le`, `Nat.padicValNat_finset_lcm_eq_of_forall_le`, `Nat.padicValNat_finset_lcm_div_add`), non-divisibility $q \nmid B / e_k$ at a $v_q$-maximum (`Nat.not_dvd_finset_lcm_div_of_forall_padicValNat_le`), and divisibility $q \mid B / e_n$ below a maximum (`Nat.dvd_finset_lcm_div_of_padicValNat_lt`).
4. **Prime-power denominator sharing**: whenever $\sum_{n \in s} a_n / e_n = 0$ in a characteristic-zero field with positive integers $e_n$ and roots of unity $a_n$, any index $k \in s$ maximizing $v_q(e_n)$ is matched by another $k' \in s \setminus \{k\}$ with $v_q(e_{k'}) = v_q(e_k)$, and every prime power $q^l \mid e_k$ also divides some $e_{k'}$ with $k' \ne k$ (`IsPrimitiveRoot.exists_ne_padicValNat_eq_of_sum_div_natCast_eq_zero`, `IsPrimitiveRoot.exists_ne_prime_pow_dvd_of_sum_div_natCast_eq_zero`, `IsPrimitiveRoot.exists_ne_prime_pow_dvd_of_forall_exists_pow_eq_one_of_sum_div_natCast_eq_zero`, and `Complex` specializations), accompanied by positive and sharpness witnesses.

**Main declarations**

- `Polynomial.Monic.not_dvd_C_add_C_mul_of_prime_not_dvd`, `Polynomial.not_cyclotomic_dvd_C_add_C_mul_of_prime_not_dvd`, `IsPrimitiveRoot.aeval_C_add_C_mul_ne_zero`, `IsPrimitiveRoot.dvd_of_aeval_C_add_C_mul_eq_zero`, `Complex.aeval_exp_C_add_C_mul_ne_zero`: modular cyclotomic non-divisibility and nonvanishing.
- `IsPrimitiveRoot.dvd_of_add_sum_intCast_mul_pow_eq_zero`, `IsPrimitiveRoot.dvd_coeff_of_sum_intCast_mul_pow_eq_zero`, `Complex.dvd_coeff_of_sum_intCast_mul_pow_eq_zero`: prime divisibility of coefficients in vanishing integer combinations of roots of unity.
- `Nat.finset_lcm_pos`, `Nat.finset_lcm_div_mul_cancel`, `Nat.padicValNat_finset_lcm_le`, `Nat.padicValNat_finset_lcm_eq_of_forall_le`, `Nat.padicValNat_finset_lcm_div_add`, `Nat.not_dvd_finset_lcm_div_of_forall_padicValNat_le`, `Nat.dvd_finset_lcm_div_of_padicValNat_lt`: cofactor $p$-adic valuation helpers.
- `IsPrimitiveRoot.exists_ne_padicValNat_eq_of_sum_div_natCast_eq_zero`, `IsPrimitiveRoot.exists_ne_prime_pow_dvd_of_sum_div_natCast_eq_zero`, `IsPrimitiveRoot.exists_ne_prime_pow_dvd_of_forall_exists_pow_eq_one_of_sum_div_natCast_eq_zero`, `Complex.exists_ne_padicValNat_eq_of_sum_div_natCast_eq_zero`, `Complex.exists_ne_prime_pow_dvd_of_sum_div_natCast_eq_zero`, `Complex.exists_ne_prime_pow_dvd_of_forall_exists_pow_eq_one_of_sum_div_natCast_eq_zero`: prime-power denominator-sharing theorems.

**Sources**: [Mann 1965](https://doi.org/10.1112/s0025579300005210), *On linear relations between roots of unity*; [Conway & Jones 1976](https://doi.org/10.4064/aa-30-3-229-240), *Trigonometric diophantine equations (On vanishing sums of roots of unity)*; [Lam & Leung 2000](https://doi.org/10.1006/jabr.1999.8089), *On Vanishing Sums of Roots of Unity*; [Schoenberg 1964](https://doi.org/10.1112/s0025579300004344), *A note on the cyclotomic polynomial*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Root-of-Unity Difference Multisets and Complex Multiplicity One

`PaperLib.RingTheory.RootsOfUnity.DifferenceMultiset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RootsOfUnity/DifferenceMultiset.lean) · 22 public theorems · 4 definitions · 744 lines

For an integer $k \ge 1$ and an integral domain $F$, the subgroup $\mu_k(F)$ of $k$-th roots of unity in $F^\times$ is finite. This module defines the canonical `Finset` of $k$-th roots of unity in $F^\times$, the homogeneous four-term root-of-unity difference multiset $T_k(F)$ of values $\zeta_1 + \zeta_2 - \zeta_3 - \zeta_4 \in F$ over $(\zeta_1, \zeta_2, \zeta_3, \zeta_4) \in \mu_k(F)^4$, its nonzero sub-multiset $T_k^\times(F)$, and the normalized $k$-th power difference multiset $S_k(F)$ of nonzero elements $(1 + \zeta_2 - \zeta_3 - \zeta_4)^k \in F$ over $(\zeta_2, \zeta_3, \zeta_4) \in \mu_k(F)^3$.

**Main declarations**

- `rootsOfUnity.finset`: canonical `Finset` of $k$-th roots of unity in $F^\times$ ($k \ge 1$).
- `rootsOfUnity.homogeneousMultiset`: homogeneous four-term root-of-unity multiset $T_k(F)$ in $F$.
- `rootsOfUnity.nonzeroHomogeneousMultiset`: sub-multiset $T_k^\times(F)$ of nonzero elements of $T_k(F)$.
- `rootsOfUnity.powDiffMultiset`: normalized $k$-th power difference multiset $S_k(F)$ in $F$.
- `rootsOfUnity.nonzeroHomogeneousMultiset_one`, `rootsOfUnity.powDiffMultiset_one`: boundary collapse $T_1^\times(F) = 0$ and $S_1(F) = 0$ over any integral domain $F$.
- `rootsOfUnity.neg_one_mul_powDiffMultiset_of_odd`: negation invariance $(S_k(F)).\mathrm{map}(-1 \cdot -) = S_k(F)$ over any integral domain $F$ when $k$ is odd.
- `rootsOfUnity.count_homogeneousMultiset_eq_count_pow`: equality of the multiplicity of nonzero $\alpha \in F^\times$ in $T_k(F)$ and the multiplicity of $\alpha^k$ in $S_k(F)$ over any field.
- `rootsOfUnity.map_pow_nonzeroHomogeneousMultiset`: multiset identity $(T_k^\times(F)).\mathrm{map}(x \mapsto x^k) = k \bullet S_k(F)$ over an algebraically closed field $F$ with $(k : F) \ne 0$.
- `rootsOfUnity.exists_count_eq_one_powDiffMultiset_complex`: existence of an element of multiplicity $1$ in $S_k(\mathbb{C})$ for every $k \ge 2$.
- `rootsOfUnity.sixteen_mem_powDiffMultiset_two_rat`, `rootsOfUnity.count_sixteen_powDiffMultiset_two_rat`, `rootsOfUnity.neg_sixteen_notMem_powDiffMultiset_two_rat`: concrete rational witnesses at $k = 2$ exhibiting multiplicity $1$ at $16 \in S_2(\mathbb{Q})$ and failure of negation invariance at even $k = 2$.

**Sources**: [Conway & Jones 1976](https://doi.org/10.4064/aa-30-3-229-240), *Trigonometric diophantine equations (On vanishing sums of roots of unity)*; [Mann 1965](https://doi.org/10.1112/s0025579300005210), *On linear relations between roots of unity*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Local Kummer Surjectivity and Local Divisor Presentations

`PaperLib.RingTheory.RootsOfUnity.KummerElimination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RootsOfUnity/KummerElimination.lean) · 30 public theorems · 4 definitions · 511 lines

This module develops local-to-global elimination tools for the `r`-th power-class (mod-`r` Kummer) quotient `TauCeti.powerClassQuotient` (`G ⧸ G^r`, and specifically `Rˣ ⧸ (Rˣ)^r` for a commutative monoid `R`) together with its quotient class map `TauCeti.powerClassHom` and functorial pushforward `TauCeti.powerClassMap`.

**Main declarations**

- `Subgroup.mem_of_zpow_mem_of_pow_eq_one_of_coprime`, `TauCeti.mem_of_zpow_mem_powerClassQuotient_of_coprime`: coprime power descent in `r`-torsion groups and in `TauCeti.powerClassQuotient G r`.
- `TauCeti.HasLocalDivisorPresentation`, `TauCeti.globalDivisorFunction`, `TauCeti.diagonalDivisorMatrix`: finite-index local divisor presentations, global divisor products, and the diagonal divisor exponent matrix on `Fin n × Fin n`, with algebraic closure lemmas (`hasLocalDivisorPresentation_one`, `HasLocalDivisorPresentation.mul`, `HasLocalDivisorPresentation.inv`, `HasLocalDivisorPresentation.zpow`, `globalDivisorFunction_zero`, `globalDivisorFunction_add`, `globalDivisorFunction_neg`, `globalDivisorFunction_zsmul`).
- `TauCeti.hasLocalDivisorPresentation_globalDivisorFunction`, `TauCeti.zpow_powerClassMap_mem_range_of_linear_combination`, `TauCeti.powerClassMap_mem_range_of_linear_combination_coprime`, `TauCeti.powerClassMap_mem_range_of_linear_combination_eq_one`, `TauCeti.powerClassMap_mem_range_of_single_row`: global-to-local divisor factorization and linear-combination power-class (Kummer) elimination.
- `TauCeti.powerClassMap_surjective_of_surjective`, `IsLocalRing.units_map_surjective_of_surjective`, `TauCeti.powerClassMap_units_surjective_of_isLocalRing`, `TauCeti.powerClassMap_units_surjective_of_finite_maximalSpectrum`, `TauCeti.not_surjective_powerClassMap_units_int_zmod_five`: surjectivity of `powerClassMap` along surjective group homomorphisms and surjective ring homomorphisms out of local and semilocal rings, together with sharpness over `ℤ →+* ZMod 5`.
- `Rat.primeUnit`, `TauCeti.hasLocalDivisorPresentation_rat_primeUnit`, `TauCeti.not_hasLocalDivisorPresentation_rat_primeUnit_zero`: rational prime units and positive and negative local divisor presentation examples along `ℤ ↪ ℚ`.

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


### Composite Vanishing Sums and the Lam--Leung Theorem

`PaperLib.RingTheory.RootsOfUnity.LamLeung` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RootsOfUnity/LamLeung.lean) · 12 public theorems · 8 definitions · 1,315 lines

This module proves the general Lam--Leung vanishing sum theorem characterizing the lengths of vanishing sums of $n$-th roots of unity over arbitrary characteristic-zero integral domains, extending the prime-power and minimal-length results of `PaperLib.RingTheory.RootsOfUnity.VanishingSum` to arbitrary composite orders:

1. **Sylvester two-prime Frobenius threshold**: if $p$ and $q$ are distinct primes dividing $n$, every weight $s \ge (p - 1)(q - 1)$ lies in `rootsOfUnity.vanishingWeightSubmonoid n` (`rootsOfUnity.mem_vanishingWeightSubmonoid_of_le_mul_pred`), and when $2 \mid n$ and $q$ is an odd prime dividing $n$, every weight $s \ge q$ lies in `rootsOfUnity.vanishingWeightSubmonoid n` (`rootsOfUnity.mem_vanishingWeightSubmonoid_of_two_dvd_of_odd_prime_dvd`).
2. **Asymmetric vanishing bound at odd squarefree orders**: for an odd squarefree integer $m$ whose two smallest prime divisors are $p_1 < p_2$ and a primitive $m$-th root of unity $\eta$ in a characteristic-zero integral domain $R$, any equality $\sum_{i = 0}^{s_1 - 1} \eta^{e_1(i)} = \sum_{j = 0}^{s_2 - 1} \eta^{e_2(j)}$ between nonempty power sums sharing no common $m$-th root of unity satisfies $(p_1 - 1)(p_2 - 1) \le (p_2 - 1) s_1 + s_2$ (`IsPrimitiveRoot.mul_pred_le_of_sum_pow_eq_sum_pow`).
3. **General Lam--Leung vanishing sum theorem**: over any characteristic-zero integral domain $R$ and any $n \ne 0$, a primitive $n$-th root of unity $\zeta \in R$ admits a vanishing sum of powers of length $s$ if and only if $s \in \mathrm{rootsOfUnity.vanishingWeightSubmonoid}\; n$ (`IsPrimitiveRoot.mem_vanishingWeightSubmonoid_of_sum_pow_eq_zero`, `IsPrimitiveRoot.exists_sum_pow_eq_zero_iff_mem_vanishingWeightSubmonoid`, `IsPrimitiveRoot.vanishing_sum_tfae`), and every vanishing sum of $s$ $n$-th roots of unity in $R$ has length $s \in \mathrm{rootsOfUnity.vanishingWeightSubmonoid}\; n$ (`rootsOfUnity.mem_vanishingWeightSubmonoid_of_sum_eq_zero`, `rootsOfUnity.sum_ne_zero_of_notMem_vanishingWeightSubmonoid`).
4. **Composite non-vacuity and Frobenius-gap sharpness witnesses**: at $n = 6$, an explicit $5$-term power sum $\sum_{i = 0}^4 \zeta^{e_i} = 0$ realizes the mixed weight $5 = 2 + 3$ not divisible by any single prime factor of $6$ (`IsPrimitiveRoot.sum_pow_six_five_eq_zero`), while at $n = 15$ and $n = 35$, no $7$-term sum of $15$-th roots of unity and no $6$-term sum of $35$-th roots of unity can vanish in characteristic zero despite $7 > (15).\mathrm{minFac} = 3$ and $6 > (35).\mathrm{minFac} = 5$ (`rootsOfUnity.sum_ne_zero_fifteen_seven`, `rootsOfUnity.sum_ne_zero_thirtyFive_six`).

**Main declarations**

- `rootsOfUnity.mem_vanishingWeightSubmonoid_of_le_mul_pred`, `rootsOfUnity.mem_vanishingWeightSubmonoid_of_two_dvd_of_odd_prime_dvd`: Sylvester two-prime Frobenius threshold and even-composite threshold for `rootsOfUnity.vanishingWeightSubmonoid`.
- `IsPrimitiveRoot.mul_pred_le_of_sum_pow_eq_sum_pow`: asymmetric weight inequality $(p_1 - 1)(p_2 - 1) \le (p_2 - 1) s_1 + s_2$ for disjoint-term power-sum equalities at odd squarefree orders.
- `IsPrimitiveRoot.mem_vanishingWeightSubmonoid_of_sum_pow_eq_zero`, `IsPrimitiveRoot.sum_pow_ne_zero_of_notMem_vanishingWeightSubmonoid`, `IsPrimitiveRoot.exists_sum_pow_eq_zero_iff_mem_vanishingWeightSubmonoid`, `IsPrimitiveRoot.vanishing_sum_tfae`: the Lam--Leung vanishing sum characterization and cyclotomic `List.TFAE` equivalence for primitive $n$-th roots of unity in characteristic zero.
- `rootsOfUnity.mem_vanishingWeightSubmonoid_of_sum_eq_zero`, `rootsOfUnity.sum_ne_zero_of_notMem_vanishingWeightSubmonoid`: weight membership and nonvanishing criteria for general sums of $n$-th roots of unity in characteristic-zero integral domains.
- `IsPrimitiveRoot.sum_pow_six_five_eq_zero`, `rootsOfUnity.sum_ne_zero_fifteen_seven`, `rootsOfUnity.sum_ne_zero_thirtyFive_six`: explicit composite vanishing witness at $n = 6$ and Frobenius-gap nonvanishing witnesses at $n = 15$ and $n = 35$.

**Sources**: [Lam & Leung 2000](https://doi.org/10.1006/jabr.1999.8089), *On Vanishing Sums of Roots of Unity*; [Conway & Jones 1976](https://doi.org/10.4064/aa-30-3-229-240), *Trigonometric diophantine equations (On vanishing sums of roots of unity)*; [Schoenberg 1964](https://doi.org/10.1112/s0025579300004344), *A note on the cyclotomic polynomial*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Minimal Vanishing Sums of Roots of Unity and Mann's Theorem

`PaperLib.RingTheory.RootsOfUnity.MinimalVanishingSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RootsOfUnity/MinimalVanishingSum.lean) · 19 public theorems · 2 definitions · 1,452 lines

This module develops Mann's structural theory of minimal vanishing sums of roots of unity in characteristic-zero integral domains, under standard Lean axioms:

1. **Minimal vanishing sums**: `rootsOfUnity.IsMinimalVanishingSum` captures nonempty integer-linear vanishing relations $\sum_{i \in \iota} a_i \eta_i = 0$ among roots of unity $\eta_i$ with $a_i \ne 0$ for all $i$ and no proper nonempty vanishing subsum. Length-$1$ vanishing sums are impossible in characteristic-zero integral domains (`rootsOfUnity.not_minimalVanishingSum_of_card_eq_one`).
2. **Mann's order bound (Theorem 1)**: For any minimal vanishing sum in a characteristic-zero integral domain $R$ indexed by $\iota$, all ratios $\eta_i \eta_{i_0}^{-1}$ are `primorial (Fintype.card ι)`-th roots of unity, expressed ring-theoretically as $\eta_i^{|\iota|\#} = \eta_{i_0}^{|\iota|\#}$ (`rootsOfUnity.mann_minimalVanishingSum_pow_eq_one`, with field division corollary `rootsOfUnity.mann_minimalVanishingSum_div_pow_eq_one`). The proof minimizes the cyclic generator order $d$, transfers to `CyclotomicField d ℚ`, and applies degree and minimal-polynomial rigidity across subfields $\mathbb{Q}(\zeta_d^p)$.
3. **Mann's decomposition (Corollary 1.1)**: Every vanishing $\mathbb{Z}$-linear combination of roots of unity partitions into minimal blocks with normalized primorial-order roots of unity (`rootsOfUnity.exists_partition_minimalVanishingSum`).
4. **Length-$4$ splitting and length-$6$ distinctness**: Unit-modulus four-term vanishing sums in $\mathbb{C}$ split into antipodal pairs (`Complex.eq_neg_or_of_sum_four_eq_zero_of_norm_eq_one`), precluding unit-coefficient minimal vanishing sums of length $4$ (`rootsOfUnity.not_minimalVanishingSum_unit_four`), and any unit-coefficient minimal vanishing sum of length $6$ has pairwise distinct roots (`rootsOfUnity.not_minimalVanishingSum_unit_six_repeated`).
5. **Finite normalized catalog**: For every length $p$, the set `Complex.normalizedMinimalVanishingSums` of normalized unit-coefficient minimal vanishing sums in $\mathbb{C}$ with first entry $1$ is finite and captures every unit-coefficient minimal vanishing sum up to global scaling (`Complex.exists_mem_normalizedMinimalVanishingSums`).

**Main declarations**

- `rootsOfUnity.IsMinimalVanishingSum`, `rootsOfUnity.isMinimalVanishingSum_def`, `rootsOfUnity.isMinimalVanishingSum_iff`, `rootsOfUnity.not_minimalVanishingSum_of_card_eq_one`
- `rootsOfUnity.mann_minimalVanishingSum_pow_eq_one`, `rootsOfUnity.mann_minimalVanishingSum_div_pow_eq_one`, `rootsOfUnity.exists_partition_minimalVanishingSum`
- `Complex.eq_neg_or_of_sum_four_eq_zero_of_norm_eq_one`, `rootsOfUnity.not_minimalVanishingSum_unit_four`, `rootsOfUnity.not_minimalVanishingSum_unit_six_repeated`
- `Complex.normalizedMinimalVanishingSums`, `Complex.normalizedMinimalVanishingSums_def`, `Complex.mem_normalizedMinimalVanishingSums_iff`, `Complex.normalizedMinimalVanishingSums_finite`, `Complex.exists_mem_normalizedMinimalVanishingSums`

**Sources**: [Mann 1965](https://doi.org/10.1112/s0025579300005210), *On linear relations between roots of unity*; [Conway & Jones 1976](https://doi.org/10.4064/aa-30-3-229-240), *Trigonometric diophantine equations (On vanishing sums of roots of unity)*; [Lam & Leung 2000](https://doi.org/10.1006/jabr.1999.8089), *On Vanishing Sums of Roots of Unity*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Vanishing Sums of Roots of Unity in Characteristic Zero

`PaperLib.RingTheory.RootsOfUnity.VanishingSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RootsOfUnity/VanishingSum.lean) · 43 public theorems · 2 definitions · 932 lines

Flags: 1 formalization caveat

This module develops the arithmetic and algebraic theory of vanishing sums of $n$-th roots of unity in characteristic-zero integral domains following the weight-submonoid framework of Lam and Leung:

1. **Prime-divisor weight submonoid and minimal vanishing sum length**: for $n \in \mathbb{N}$, `rootsOfUnity.vanishingWeightSubmonoid n` is the additive submonoid $W(n) = \sum_{p \mid n} p \mathbb{N} \le \mathbb{N}$ generated by the prime divisors of $n$, invariant under positive powers (`rootsOfUnity.vanishingWeightSubmonoid_pow`) and nonzero radicals (`rootsOfUnity.vanishingWeightSubmonoid_radical`), bounded below on positive elements by `n.minFac` (`rootsOfUnity.minFac_le_of_mem_vanishingWeightSubmonoid`), and equipped with composite membership and Frobenius-gap witnesses at $n \in \{6, 15, 35\}$. For an element $\zeta$ of a semiring $R$, `IsPrimitiveRoot.minVanishingSumLen` defines the minimal positive length of a vanishing sum of natural-number powers of $\zeta$, with boundary evaluations at $0$ and $1$.
2. **Domain sufficiency and cyclic generation**: over any integral domain $R$, every weight in `rootsOfUnity.vanishingWeightSubmonoid n` ($n \ne 0$) is realized by a vanishing sum of powers of any primitive $n$-th root of unity (`IsPrimitiveRoot.exists_sum_pow_eq_zero_of_mem_vanishingWeightSubmonoid`), and the $n$-th roots of unity in $R$ are powers of a single primitive $d$-th root of unity for some nonzero divisor $d \mid n$ (`rootsOfUnity.exists_isPrimitiveRoot_dvd_of_pow_eq_one`).
3. **Characteristic-zero cyclotomic divisibility and domain transfer**: over any characteristic-zero integral domain $R$, the minimal polynomial of a primitive $n$-th root of unity ($n \ne 0$) over $\mathbb{Z}$ equals $\Phi_n(X)$ (`IsPrimitiveRoot.minpoly_int_eq_cyclotomic`), reducing polynomial and power-sum vanishing to divisibility by $\Phi_n(X)$ in $\mathbb{Z}[X]$ (`IsPrimitiveRoot.aeval_eq_zero_iff_cyclotomic_int_dvd`, `IsPrimitiveRoot.sum_pow_eq_zero_iff_cyclotomic_int_dvd`) and transferring vanishing power sums across all characteristic-zero integral domains (`IsPrimitiveRoot.sum_pow_eq_zero_iff`).
4. **Minimal nonempty vanishing sum length and prime-power characterization**: discrete Fourier inversion modulo prime divisors proves that for $n > 1$ in characteristic zero, every nonempty vanishing sum of $n$-th roots of unity has length at least `n.minFac` (`IsPrimitiveRoot.minFac_le_of_sum_pow_eq_zero`, `rootsOfUnity.minFac_le_of_sum_eq_zero`), so `IsPrimitiveRoot.minVanishingSumLen_eq_minFac` identifies $\ell(\zeta) = n.\mathrm{minFac}$ (contrasted with positive characteristic in `rootsOfUnity.exists_sum_eq_zero_zmod_two_lt_minFac`), while prime-power vanishing lengths equal multiples of $p$ (`IsPrimitiveRoot.prime_pow_vanishing_tfae`).

**Main declarations**

- `rootsOfUnity.vanishingWeightSubmonoid`: the additive submonoid $W(n) \le \mathbb{N}$ generated by prime divisors of $n$, with `@[simp]` normalizations `rootsOfUnity.vanishingWeightSubmonoid_one`, `rootsOfUnity.vanishingWeightSubmonoid_pow`, and `rootsOfUnity.vanishingWeightSubmonoid_radical`.
- `IsPrimitiveRoot.minVanishingSumLen`: the minimal positive length of a vanishing sum of powers of $\zeta$ in a semiring, with `@[simp]` boundary values `IsPrimitiveRoot.minVanishingSumLen_zero` and `IsPrimitiveRoot.minVanishingSumLen_one`.
- `IsPrimitiveRoot.sum_pow_mul_div_prime_eq_zero`, `IsPrimitiveRoot.exists_sum_pow_eq_zero_of_mem_vanishingWeightSubmonoid`, `rootsOfUnity.exists_isPrimitiveRoot_dvd_of_pow_eq_one`: realization of weights in $W(n)$ and cyclic generation of $n$-th roots of unity in integral domains.
- `IsPrimitiveRoot.minpoly_int_eq_cyclotomic`, `IsPrimitiveRoot.aeval_eq_zero_iff_cyclotomic_int_dvd`, `IsPrimitiveRoot.sum_pow_eq_zero_iff_cyclotomic_int_dvd`, `IsPrimitiveRoot.sum_pow_eq_zero_iff`: cyclotomic divisibility in $\mathbb{Z}[X]$ and domain transfer of vanishing power sums in characteristic zero.
- `IsPrimitiveRoot.minFac_le_of_sum_pow_eq_zero`, `IsPrimitiveRoot.sum_pow_ne_zero_of_lt_minFac`, `IsPrimitiveRoot.minVanishingSumLen_eq_minFac`, `rootsOfUnity.minFac_le_of_sum_eq_zero`, `rootsOfUnity.sum_ne_zero_of_lt_minFac`, `rootsOfUnity.exists_sum_eq_zero_zmod_two_lt_minFac`: sharp `n.minFac` minimal length of nonempty vanishing sums and positive-characteristic contrast.
- `IsPrimitiveRoot.exists_sum_pow_eq_zero_prime_pow_iff_dvd`, `IsPrimitiveRoot.exists_sum_pow_eq_zero_prime_pow_iff_mem_vanishingWeightSubmonoid`, `IsPrimitiveRoot.prime_pow_vanishing_tfae`, `rootsOfUnity.dvd_of_sum_eq_zero_prime_pow`, `rootsOfUnity.mem_vanishingWeightSubmonoid_of_sum_eq_zero_prime_pow`: prime-power vanishing sum weight characterizations.

**Sources**: [Lam & Leung 2000](https://doi.org/10.1006/jabr.1999.8089), *On Vanishing Sums of Roots of Unity*; [Conway & Jones 1976](https://doi.org/10.4064/aa-30-3-229-240), *Trigonometric diophantine equations (On vanishing sums of roots of unity)*; [Schoenberg 1964](https://doi.org/10.1112/s0025579300004344), *A note on the cyclotomic polynomial*; [Mann 1965](https://doi.org/10.1112/s0025579300005210), *On linear relations between roots of unity*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


