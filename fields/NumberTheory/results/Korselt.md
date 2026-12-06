# Korselt

Area `PaperLib.NumberTheory.Korselt` of DeepMind's PaperLib: 1 modules, 44 public theorems, 0 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Korselt` | 44 | Carmichael Numbers and Korselt's Criterion |

### Carmichael Numbers and Korselt's Criterion

`PaperLib.NumberTheory.Korselt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Korselt.lean) · 44 public theorems · 0 definitions · 746 lines

Reusable theory of Carmichael numbers (absolute Fermat pseudoprimes) extending Mathlib's `Nat.IsCarmichael` and `Nat.isCarmichael_iff_korselt` (`Mathlib.NumberTheory.CarmichaelNumber`):

1. **Congruence, unit-group, and Carmichael-exponent characterizations**: unfolding and congruence APIs over `ℕ`, `ℤ`, and `ZMod n` (`Nat.isCarmichael_def`, `Nat.isCarmichael_iff`, `Nat.IsCarmichael.pow_sub_one_modEq_one`, `Nat.IsCarmichael.int_pow_sub_one_modEq_one`, `Nat.isCarmichael_iff_forall_int_pow_sub_one_modEq_one`, `Nat.isCarmichael_iff_forall_fermatPsp`, `Nat.isCarmichael_iff_forall_unit_pow`), the unrestricted Fermat congruences $a^n \equiv a \pmod n$ for all bases (`Nat.IsCarmichael.pow_modEq_self`, `Nat.IsCarmichael.int_pow_modEq_self`, `Nat.IsCarmichael.zmod_pow_eq_self`, `Nat.isCarmichael_iff_forall_pow_modEq_self`, `Nat.isCarmichael_iff_forall_int_pow_modEq_self`, `Nat.isCarmichael_iff_forall_zmod_pow_eq_self`), Carmichael-exponent divisibility `Nat.isCarmichael_iff_carmichael_dvd`, the $n > 1$ Korselt formulation `Nat.isCarmichael_iff_korselt_one_lt`, and the four-way equivalence `Nat.isCarmichael_tfae`.
2. **Structural consequences of Korselt's criterion and Chernick's construction**: cofactor divisibility `Nat.IsCarmichael.sub_one_dvd_div_sub_one`, non-divisibility between prime factors and shifted prime factors `Nat.IsCarmichael.not_dvd_sub_one_of_dvd`, coprimality with $\lambda(n)$ and Euler's totient $\varphi(n)$ (`Nat.IsCarmichael.coprime_carmichael`, `Nat.IsCarmichael.coprime_totient`), exclusion of even integers, prime powers, and semiprimes (`Nat.not_isCarmichael_of_even`, `Nat.not_isCarmichael_prime_pow`, `Nat.not_isCarmichael_of_prime_mul_prime`), non-cyclicity of $(\mathbb{Z}/n\mathbb{Z})^\times$ and strict inequality $\lambda(n) < \varphi(n)$ with $8 \mid \varphi(n)$ (`Nat.IsCarmichael.not_isCyclic_units`, `Nat.IsCarmichael.carmichael_lt_totient`, `Nat.IsCarmichael.eight_dvd_totient`), the exact three-prime criterion `Nat.isCarmichael_prime_mul_prime_mul_prime_iff`, Chernick's universal three-prime family `Nat.isCarmichael_chernick` ($(6k+1)(12k+1)(18k+1)$), and the Hardy–Ramanujan taxicab Carmichael number `Nat.isCarmichael_1729`.
3. **Minimality of $561$ and hypothesis-sharpness counterexamples**: exact evaluations `Nat.carmichael_561` ($\lambda(561) = 80$) and `Nat.totient_561` ($\varphi(561) = 320$), a conceptual prime-factorization proof of `Nat.not_isCarmichael_of_lt_561` and `Nat.isLeast_isCarmichael_561`, and counterexamples showing that none of the four conditions in Korselt's criterion can be omitted (`Nat.korselt_counterexample_not_squarefree`, `Nat.korselt_counterexample_not_dvd`, `Nat.korselt_counterexample_three_primes_not_dvd`, `Nat.korselt_counterexample_prime`, `Nat.korselt_counterexample_one`).

**Main declarations**

- `Nat.isCarmichael_def`, `Nat.isCarmichael_iff`, `Nat.not_isCarmichael_two`, `Nat.IsCarmichael.one_lt`, `Nat.IsCarmichael.pos`, `Nat.IsCarmichael.ne_zero`, `Nat.IsCarmichael.pow_sub_one_modEq_one`, `Nat.IsCarmichael.int_pow_sub_one_modEq_one`, `Nat.isCarmichael_iff_forall_int_pow_sub_one_modEq_one`.
- `Nat.isCarmichael_iff_forall_fermatPsp`, `Nat.isCarmichael_iff_forall_unit_pow`, `Nat.IsCarmichael.pow_modEq_self`, `Nat.IsCarmichael.int_pow_modEq_self`, `Nat.IsCarmichael.zmod_pow_eq_self`, `Nat.isCarmichael_iff_forall_pow_modEq_self`, `Nat.isCarmichael_iff_forall_int_pow_modEq_self`, `Nat.isCarmichael_iff_forall_zmod_pow_eq_self`, `Nat.isCarmichael_iff_carmichael_dvd`, `Nat.isCarmichael_iff_korselt_one_lt`, `Nat.isCarmichael_tfae`.
- `Nat.IsCarmichael.sub_one_dvd_sub_one`, `Nat.IsCarmichael.sub_one_dvd_div_sub_one`, `Nat.IsCarmichael.not_dvd_sub_one_of_dvd`, `Nat.IsCarmichael.coprime_carmichael`, `Nat.IsCarmichael.coprime_totient`, `Nat.not_isCarmichael_of_even`, `Nat.not_isCarmichael_prime_pow`, `Nat.not_isCarmichael_of_prime_mul_prime`, `Nat.IsCarmichael.prod_primeFactors`, `Nat.IsCarmichael.not_isCyclic_units`, `Nat.IsCarmichael.carmichael_lt_totient`, `Nat.IsCarmichael.eight_dvd_totient`, `Nat.isCarmichael_prime_mul_prime_mul_prime_iff`, `Nat.isCarmichael_chernick`, `Nat.isCarmichael_1729`.
- `Nat.carmichael_561`, `Nat.totient_561`, `Nat.not_isCarmichael_of_lt_561`, `Nat.isLeast_isCarmichael_561`, `Nat.korselt_counterexample_not_squarefree`, `Nat.korselt_counterexample_not_dvd`, `Nat.korselt_counterexample_three_primes_not_dvd`, `Nat.korselt_counterexample_prime`, `Nat.korselt_counterexample_one`.

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Alford, Granville & Pomerance 1994](https://doi.org/10.2307/2118576), *There are Infinitely Many Carmichael Numbers*; [Carmichael 1912](https://doi.org/10.1080/00029890.1912.11997658), *On Composite Numbers P Which Satisfy the Fermat Congruence a^(P-1) = 1 mod P*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


