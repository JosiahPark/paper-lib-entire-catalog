# Exponential Equation

Area `PaperLib.NumberTheory.ExponentialEquation` of DeepMind's PaperLib: 14 modules, 264 public theorems, 60 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Catalan` | 16 | Catalan's Equation, Mihăilescu's Theorem, and Even-Exponent Nagell–Ljunggren |
| `CatalanFoundation` | 15 | Catalan's Equation: Small-Prime Exclusion and Mihăilescu Synthesis |
| `CatalanFoundation/CasselsDivisibility` | 26 | Cassels's Divisibility Theorems for Catalan's Equation |
| `CatalanFoundation/CyclotomicFactorization` | 29 | Cyclotomic Ideal Factorization and Stickelberger Unit Extraction |
| `CatalanFoundation/CyclotomicUnits` | 7 | Maximal Real Cyclotomic Subfield Units and Power Quotients |
| `CatalanFoundation/DoubleWieferich` | 14 | Mihăilescu's Double Wieferich Criterion for Catalan's Equation |
| `CatalanFoundation/RealCyclotomicRunge` | 40 | Real Cyclotomic Primary Units and Runge's Method |
| `CatalanFoundation/SmallExponents` | 14 | Small-Exponent Results for Catalan's Equation |
| `GaussianPowerSum` | 28 | Gaussian Power-Sum Parametrization, Cohn's Odd Fibonacci Theorems, and Terai's Conjecture |
| `NagellLjunggren` | 15 | The Nagell–Ljunggren Equation with Even Power Exponent and Odd Index |
| `NegativePellRecurrence` | 8 | Negative Pell Recurrence and Quartic Thue Reduction |
| `PellPower` | 12 | Perfect Pell Powers, Ljunggren's Quartic Theorem, and Zhu–Le–Togbé |
| `RepunitDivisibility` | 20 | Repunit Divisibility, Nagell's Lemma, and Birkhoff–Vandiver Congruences |
| `YuanHan` | 20 | The Yuan–Han Conjecture and Sun–Tang Exponent Ordering |

### Catalan's Equation, Mihăilescu's Theorem, and Even-Exponent Nagell–Ljunggren

`PaperLib.NumberTheory.ExponentialEquation.Catalan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExponentialEquation/Catalan.lean) · 16 public theorems · 0 definitions · 553 lines

Flags: **1 megatheorem** (stated, not proved) · 7 results depend on megatheorems

This module formalizes:

1. **Mihăilescu's theorem (2004)** (`Nat.mihailescu_catalan`): canonical missing-pillar `megatheorem` asserting that $(X, Y, m, n) = (3, 2, 2, 3)$ is the unique solution to Catalan's equation $X^m = Y^n + 1$ in natural numbers $X, Y, m, n > 1$.
2. **`@[megatheorem_corollary]` consequences**: bidirectional natural-number forms (`Nat.mihailescu_catalan_iff`, `Nat.mihailescu_catalan_sub_iff`), signed integer form (`Int.catalan_sub_eq_one_iff`), symmetric difference forms (`Nat.abs_pow_sub_pow_eq_one_iff`, `Int.abs_pow_sub_pow_eq_one_iff`), and the even-exponent Nagell–Ljunggren theorem for all $m > 2$ with $m \ne 4$ (`Nat.nagellLjunggren_even_of_ne_four`), proved by combining `Nat.nagellLjunggren_even_of_odd`, `Nat.mihailescu_catalan`, and Fermat's quartic obstruction `Nat.pow_four_add_one_ne_two_mul_sq`.
3. **Unconditional base cases (under standard Lean axioms)**: equal-exponent impossibility (`Nat.pow_sub_pow_ne_one_of_eq`, `Int.abs_pow_sub_pow_ne_one_of_eq`), both-even-exponent impossibility (`Int.pow_sub_pow_ne_one_of_even`, `Int.abs_pow_sub_pow_ne_one_of_even`), and base-$2$ classifications (`Nat.two_pow_ne_pow_add_one`, `Nat.pow_sub_two_pow_eq_one_iff`, `Nat.abs_two_pow_sub_pow_eq_one_iff_gt`) built directly on `PaperLib.NumberTheory.Diophantine.ConsecutivePowers`.
4. **Sharpness witnesses (under standard Lean axioms)**: explicit arithmetic witnesses showing that none of the strict inequalities $m > 1$, $n > 1$, $X > 1$, $Y > 1$ can be relaxed (`Nat.catalan_sharpness_exp_one_left`, `Nat.catalan_sharpness_exp_one_right`, `Nat.catalan_sharpness_base_one_zero`).

**Megatheorems (literature results taken as axioms)**

- `mihailescu_catalan` — Mihăilescu's theorem (2004) [Mihăilescu 2004; Metsänkylä 2003]

**Main declarations**

- `Nat.mihailescu_catalan`: canonical `megatheorem` for Catalan's equation.
- `Nat.mihailescu_catalan_iff`, `Nat.mihailescu_catalan_sub_iff`, `Nat.abs_pow_sub_pow_eq_one_iff`, `Int.catalan_sub_eq_one_iff`, `Int.abs_pow_sub_pow_eq_one_iff`, `Nat.nagellLjunggren_even_of_ne_four`: `@[megatheorem_corollary]` consequences.
- `Nat.pow_sub_pow_ne_one_of_eq`, `Int.abs_pow_sub_pow_ne_one_of_eq`, `Int.pow_sub_pow_ne_one_of_even`, `Int.abs_pow_sub_pow_ne_one_of_even`, `Nat.two_pow_ne_pow_add_one`, `Nat.pow_sub_two_pow_eq_one_iff`, `Nat.abs_two_pow_sub_pow_eq_one_iff_gt`: unconditional base cases under standard Lean axioms.
- `Nat.catalan_sharpness_exp_one_left`, `Nat.catalan_sharpness_exp_one_right`, `Nat.catalan_sharpness_base_one_zero`: hypothesis-sharpness witnesses in Lean with standard axioms.

**Literature-linked results**

- *theorem, exact match* — Mihăilescu's theorem (Catalan's conjecture): (3, 2, 2, 3) is the unique natural-number solution to X^m = Y^n + 1 with X, Y, m, n > 1. (1 declaration; Mihăilescu 2004; Metsänkylä 2003)
- *theorem, close match* — Signed-integer Catalan classifications, even-exponent Nagell-Ljunggren corollary for m != 4, base-2 reductions, and sharpness witnesses. (16 declarations; Mihăilescu 2004; Tijdeman 1976; Ribenboim 1996)

**Sources**: [Schoof 2008](https://doi.org/10.1007/978-1-84800-185-5), *Catalan's Conjecture*; [Shorey & Tijdeman 1986](https://doi.org/10.1017/cbo9780511566042), *Exponential Diophantine Equations*; [Mihăilescu 2004](https://doi.org/10.1515/crll.2004.048), *Primary cyclotomic units and a proof of Catalans conjecture*; [Metsänkylä 2003](https://doi.org/10.1090/s0273-0979-03-00993-5), *Catalan's Conjecture: Another old Diophantine problem solved*; [Tijdeman 1976](https://doi.org/10.4064/aa-29-2-197-209), *On the equation of Catalan*; [Ribenboim 1996](https://doi.org/10.1080/00029890.1996.12004782), *Catalan's Conjecture*


### Catalan's Equation: Small-Prime Exclusion and Mihăilescu Synthesis

`PaperLib.NumberTheory.ExponentialEquation.CatalanFoundation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExponentialEquation/CatalanFoundation.lean) · 15 public theorems · 5 definitions · 458 lines

Flags: 1 formalization caveat

Fast computable modular exponentiation for ruling out small double Wieferich pairs, unconditional small-prime exclusion for prime-exponent Catalan solutions $x^p - y^q = 1$, complete even-exponent classification, full natural-number prime-exponent reduction, and combined double Wieferich, Cassels, and real cyclotomic Selmer obstructions, proved under standard Lean axioms.

**Main declarations**

- `CatalanFoundation.powMod`, `CatalanFoundation.powMod_eq`, `CatalanFoundation.smallOddPrimes100`, `CatalanFoundation.mem_smallOddPrimes100_iff`.
- `CatalanFoundation.not_isDoubleWieferichPair_of_lt_100`, `CatalanFoundation.no_catalan_of_cassels_lt_100`, `CatalanFoundation.no_positive_catalan_of_lt_two_mul_lt_100`.
- `CatalanFoundation.catalan_even_exp_classification`, `CatalanFoundation.catalan_two_prime_excluded_of_mod_eight`.
- `CatalanFoundation.catalan_nat_reduction`.
- `CatalanFoundation.catalan_prime_obstruction_package`, `CatalanFoundation.catalan_realCyclotomic_selmer_synthesis`.
- Non-degenerate and sharpness witnesses: `CatalanFoundation.catalan_nat_reduction_witness_three_two`, `CatalanFoundation.catalan_two_five_impossible`, `CatalanFoundation.catalan_five_seven_impossible`, `CatalanFoundation.exists_doubleWieferichPair_ge_100`.

**Literature-linked results**

- *theorem, close match* — Exclusion of double Wieferich pairs below 100, prime-exponent reduction, and synthesis of Cassels, Wieferich, and real cyclotomic obstructions. (15 declarations; Mihăilescu 2003; Mihăilescu 2004; Cassels 1960)

**Sources**: [Schoof 2008](https://doi.org/10.1007/978-1-84800-185-5), *Catalan's Conjecture*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Mihăilescu 2003](https://doi.org/10.1016/s0022-314x(02)00101-4), *A class number free criterion for Catalan's conjecture*; [Mihăilescu 2004](https://doi.org/10.1515/crll.2004.048), *Primary cyclotomic units and a proof of Catalans conjecture*; [Cassels 1960](https://doi.org/10.1017/s0305004100034332), *On the Equation a^x - b^y = 1. II*


### Cassels's Divisibility Theorems for Catalan's Equation

`PaperLib.NumberTheory.ExponentialEquation.CatalanFoundation.CasselsDivisibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExponentialEquation/CatalanFoundation/CasselsDivisibility.lean) · 26 public theorems · 2 definitions · 765 lines

Elementary arithmetic foundations for Catalan's equation `x ^ p - y ^ q = 1` with odd prime exponents `p` and `q`: canonical predicates, sign symmetry, base lower bounds, exact factorization dichotomies via Lifting the Exponent, Cassels's divisibility theorems (including `q ∣ x` for `p < q < 2 * p`), Cassels lower bounds, modular congruences on the repunit factors, and sharpness witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`IsCatalanPrimeSol`, `isCatalanPrimeSol_def`, `isCatalanPrimeSol_iff`, `IsPositiveCatalanPrimeSol`, `isPositiveCatalanPrimeSol_def`, `isPositiveCatalanPrimeSol_iff`, `IsCatalanPrimeSol.symm`, `IsCatalanPrimeSol.same_sign`, `IsCatalanPrimeSol.exists_positive`, `IsCatalanPrimeSol.ne_exp`, `IsPositiveCatalanPrimeSol.three_le_x_and_three_le_y`, `IsPositiveCatalanPrimeSol.coprime_xy`, `factor_pow_sub_one_of_not_dvd`, `factor_pow_sub_one_of_dvd`, `factor_pow_add_one_of_not_dvd`, `factor_pow_add_one_of_dvd`, `factor_int_pow_sub_one_of_dvd`, `factor_int_pow_add_one_of_dvd`, `cassels_dvd_y_of_lt`, `cassels_dvd_x_of_gt`, `cassels_min_prime_dvd`, `cassels_sandwich_of_lt_not_dvd`, `cassels_dvd_x_of_lt_two_mul`, `cassels_lower_bounds`, `cassels_modEq_u_pow_q`, `cassels_modEq_v_pow_p`, `odd_prime_sharpness_two_three`, `exists_pos_pow_sub_one_factor_witness`

**Literature-linked results**

- *theorem, exact match* — Cassels's divisibility theorems (q | x and p | y), repunit factorization dichotomies, and lower bounds on Catalan solutions. (26 declarations; Cassels 1960; Tijdeman 1976; Birkhoff & Vandiver 1904)

**Sources**: [Schoof 2008](https://doi.org/10.1007/978-1-84800-185-5), *Catalan's Conjecture*; [Shorey & Tijdeman 1986](https://doi.org/10.1017/cbo9780511566042), *Exponential Diophantine Equations*; [Cassels 1960](https://doi.org/10.1017/s0305004100034332), *On the Equation a^x - b^y = 1. II*; [Ribenboim 1996](https://doi.org/10.1080/00029890.1996.12004782), *Catalan's Conjecture*; [Tijdeman 1976](https://doi.org/10.4064/aa-29-2-197-209), *On the equation of Catalan*; [Birkhoff & Vandiver 1904](https://doi.org/10.2307/2007263), *On the Integral Divisors of a^n - b^n*


### Cyclotomic Ideal Factorization and Stickelberger Unit Extraction

`PaperLib.NumberTheory.ExponentialEquation.CatalanFoundation.CyclotomicFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExponentialEquation/CatalanFoundation/CyclotomicFactorization.lean) · 29 public theorems · 8 definitions · 1,085 lines

Flags: 1 formalization caveat

Cyclotomic ideal factorization and Stickelberger annihilation in $\mathcal{O}_{\mathbb{Q}(\zeta_p)}$ for odd primes $p \ge 3$, proved under standard Lean axioms.

**Main declarations**

- `CatalanFoundation.galPow`, `CatalanFoundation.idealGalPow`: integral group-ring powers.
- `CatalanFoundation.stickelbergerCoeff`, `CatalanFoundation.stickelbergerCoeff_add_conj`, `CatalanFoundation.sum_stickelbergerCoeff`, `CatalanFoundation.exists_span_eq_idealGalPow_stickelberger`: Stickelberger coefficients and ideal-level principalization.
- `CatalanFoundation.prod_sub_zeta_pow`, `CatalanFoundation.exists_ideal_pow_of_catalan_factor`: cyclotomic ideal factorization $(x - \zeta_p) = (1 - \zeta_p)\mathfrak{A}^q$.
- `CatalanFoundation.exists_minus_stickelberger_pow_eq`, `CatalanFoundation.exists_even_weight_stickelberger_pow_eq`: Stickelberger unit extraction.

**Literature-linked results**

- *theorem, close match* — Cyclotomic ideal q-th power factorization (x - zeta_p) = (1 - zeta_p) A^q and Stickelberger annihilation / Gauss-sum unit extraction. (29 declarations; Mihăilescu 2003; Mihăilescu 2004; Metsänkylä 2003)

**Sources**: [Schoof 2008](https://doi.org/10.1007/978-1-84800-185-5), *Catalan's Conjecture*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Mihăilescu 2003](https://doi.org/10.1016/s0022-314x(02)00101-4), *A class number free criterion for Catalan's conjecture*; [Mihăilescu 2004](https://doi.org/10.1515/crll.2004.048), *Primary cyclotomic units and a proof of Catalans conjecture*; [Metsänkylä 2003](https://doi.org/10.1090/s0273-0979-03-00993-5), *Catalan's Conjecture: Another old Diophantine problem solved*


### Maximal Real Cyclotomic Subfield Units and Power Quotients

`PaperLib.NumberTheory.ExponentialEquation.CatalanFoundation.CyclotomicUnits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExponentialEquation/CatalanFoundation/CyclotomicUnits.lean) · 7 public theorems · 4 definitions · 649 lines

Field invariants, unit group decomposition $E_K = \mu_p \cdot E_{K^+}$, and $M$-th power unit-quotient cardinalities stated directly on Mathlib's canonical maximal real subfield `NumberField.maximalRealSubfield (CyclotomicField p ℚ)` and Mathlib's `powMonoidHom`, proved unconditionally from `Mathlib` and `TauCeti` under standard Lean axioms.

**Main declarations**

- `CatalanFoundation.isAbelianGalois_maximalRealSubfield_cyclotomic`
- `CatalanFoundation.finrank_maximalRealSubfield_cyclotomic`
- `CatalanFoundation.rank_units_maximalRealSubfield_cyclotomic`
- `CatalanFoundation.torsionOrder_maximalRealSubfield_cyclotomic`
- `CatalanFoundation.units_cyclotomic_eq_mul_maximalReal`
- `CatalanFoundation.card_units_modPow_maximalReal`
- `CatalanFoundation.maximalRealSubfield_cyclotomic_five_invariants`

**Literature-linked results**

- *theorem, exact match* — Degree, Dirichlet unit rank, torsion order, Hasse unit index 1 decomposition E_K = mu_p * E_{K^+}, and M-th power unit-quotient cardinality for Q(zeta_p)^+. (7 declarations; Schoof 2008; Mihăilescu 2004)

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Schoof 2008](https://doi.org/10.1007/978-1-84800-185-5), *Catalan's Conjecture*; [Mihăilescu 2004](https://doi.org/10.1515/crll.2004.048), *Primary cyclotomic units and a proof of Catalans conjecture*


### Mihăilescu's Double Wieferich Criterion for Catalan's Equation

`PaperLib.NumberTheory.ExponentialEquation.CatalanFoundation.DoubleWieferich` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExponentialEquation/CatalanFoundation/DoubleWieferich.lean) · 14 public theorems · 9 definitions · 766 lines

Cyclotomic Frobenius congruences modulo $q^2$, Stickelberger linear independence modulo primes, Mihăilescu's extra divisibility ($q^2 \mid x$, $p^2 \mid y$), and Mihăilescu's double Wieferich criterion ($p^{q-1} \equiv 1 \pmod{q^2}$, $q^{p-1} \equiv 1 \pmod{p^2}$) for prime-exponent Catalan solutions $x^p - y^q = 1$, proved under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`IsDoubleWieferichPair`, `isDoubleWieferichPair_def`, `isDoubleWieferichPair_iff`, `IsDoubleWieferichPair.symm`, `pow_q_pow_sub_one_modEq_one_sq`, `dvd_coeff_of_sum_zeta_pow_mem_span`, `stickelberger_diff_not_mem_span`, `sq_dvd_x_of_catalan_stickelberger`, `catalan_sq_dvd_of_cassels`, `wieferich_of_catalan_stickelberger`, `mihailescu_double_wieferich`, `mihailescu_double_wieferich_of_lt_two_mul`, `isDoubleWieferichPair_83_4871`, `not_isDoubleWieferichPair_3_5`, `catalan_three_five_impossible`

**Literature-linked results**

- *theorem, exact match* — Mihăilescu's extra divisibility q^2 | x, p^2 | y and double Wieferich theorem for odd-prime Catalan solutions, with witness (83, 4871). (14 declarations; Mihăilescu 2003; Cassels 1960; Metsänkylä 2003)

**Sources**: [Schoof 2008](https://doi.org/10.1007/978-1-84800-185-5), *Catalan's Conjecture*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Mihăilescu 2003](https://doi.org/10.1016/s0022-314x(02)00101-4), *A class number free criterion for Catalan's conjecture*; [Metsänkylä 2003](https://doi.org/10.1090/s0273-0979-03-00993-5), *Catalan's Conjecture: Another old Diophantine problem solved*; [Cassels 1960](https://doi.org/10.1017/s0305004100034332), *On the Equation a^x - b^y = 1. II*


### Real Cyclotomic Primary Units and Runge's Method

`PaperLib.NumberTheory.ExponentialEquation.CatalanFoundation.RealCyclotomicRunge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExponentialEquation/CatalanFoundation/RealCyclotomicRunge.lean) · 40 public theorems · 10 definitions · 929 lines

Flags: 1 formalization caveat

Algebraic-integer small-norm rigidity, generalized binomial denominator bounds, polynomial remainder estimates for $q$-th roots, and $q$-primary unit infrastructure in maximal real cyclotomic fields $\mathbb{Q}(\zeta_p)^+$, proved under standard Lean axioms.

**Main declarations**

- `CatalanFoundation.eq_zero_of_norm_lt_one_all_embeddings`, `CatalanFoundation.eq_of_sub_norm_lt_one_all_embeddings`, `CatalanFoundation.eq_zero_of_scaled_norm_lt_one`, `CatalanFoundation.eq_of_scaled_sub_norm_lt_one`.
- `CatalanFoundation.genBinomRat`, `CatalanFoundation.genBinomRat_int_scale`, `CatalanFoundation.abs_genBinomRat_le`, `CatalanFoundation.binomTrunc`, `CatalanFoundation.norm_binomTrunc_pow_sub_le`, `CatalanFoundation.norm_sub_binomTrunc_le`.
- `CatalanFoundation.IsQPrimary`, `CatalanFoundation.qPrimaryUnitSubgroup`, `CatalanFoundation.real_unit_q_quotient_card`, `CatalanFoundation.not_dvd_finrank_realCyclotomicField_of_not_modEq`, `CatalanFoundation.isUnit_card_gal_realCyclotomicField_zmod`, `CatalanFoundation.realCatalanElem`.
- `CatalanFoundation.runge_eq_trunc_of_pow_eq`, `CatalanFoundation.runge_eq_trunc_of_scaled_integral`.

**Literature-linked results**

- *theorem, close match* — Archimedean small-norm rigidity, binomial denominator integrality, q-primary unit index bounds, and Runge truncation identities in Q(zeta_p)^+. (40 declarations; Mihăilescu 2004; Metsänkylä 2003)

**Sources**: [Schoof 2008](https://doi.org/10.1007/978-1-84800-185-5), *Catalan's Conjecture*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Mihăilescu 2004](https://doi.org/10.1515/crll.2004.048), *Primary cyclotomic units and a proof of Catalans conjecture*; [Metsänkylä 2003](https://doi.org/10.1090/s0273-0979-03-00993-5), *Catalan's Conjecture: Another old Diophantine problem solved*


### Small-Exponent Results for Catalan's Equation

`PaperLib.NumberTheory.ExponentialEquation.CatalanFoundation.SmallExponents` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExponentialEquation/CatalanFoundation/SmallExponents.lean) · 14 public theorems · 6 definitions · 1,308 lines

Classical small-exponent and structural theorems for Catalan's equation $x^p - y^q = 1$, proved unconditionally under standard Lean axioms: prime-exponent reduction, equal-exponent and $(2, 2)$ exclusions, Lebesgue's theorem ($q = 2$, 1850), Euler's theorem ($p = 2, q = 3$, 1738), Nagell's divisibility and factorization theorem ($p = 2$, 1921), and Ko Chao's quadratic reciprocity obstruction ($q \equiv \pm 1 \pmod 8$ for $q \ge 5$), together with domain and sharpness witnesses (`euler_catalan_witness`, `lebesgue_sharpness_y_zero`, `euler_sharpness_x_zero`, `nagell_two_three_witness`).

**Public declarations** (extracted from source; the module docstring lists none)

`exists_prime_exponents_of_catalan_nat`, `catalan_ne_of_eq_prime`, `catalan_ne_of_two_two`, `lebesgue_catalan`, `euler_sum_two_cubes_eq_two_mul_cube`, `euler_catalan`, `nagell_two_catalan_dvd`, `nagell_two_catalan_factors`, `koChao_mod_eight`, `koChao_mod_eight_of_four_dvd`, `euler_catalan_witness`, `lebesgue_sharpness_y_zero`, `euler_sharpness_x_zero`, `nagell_two_three_witness`

**Literature-linked results**

- *theorem, close match* — Small-exponent Catalan theorems of Euler (p = 2, q = 3), Lebesgue (q = 2), Nagell, and Ko Chao's mod-8 obstruction. (14 declarations; Ribenboim 1996; Cassels 1960; Metsänkylä 2003)

**Sources**: [Schoof 2008](https://doi.org/10.1007/978-1-84800-185-5), *Catalan's Conjecture*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Ribenboim 1996](https://doi.org/10.1080/00029890.1996.12004782), *Catalan's Conjecture*; [Cassels 1960](https://doi.org/10.1017/s0305004100034332), *On the Equation a^x - b^y = 1. II*; [Metsänkylä 2003](https://doi.org/10.1090/s0273-0979-03-00993-5), *Catalan's Conjecture: Another old Diophantine problem solved*


### Gaussian Power-Sum Parametrization, Cohn's Odd Fibonacci Theorems, and Terai's Conjecture

`PaperLib.NumberTheory.ExponentialEquation.GaussianPowerSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExponentialEquation/GaussianPowerSum.lean) · 28 public theorems · 3 definitions · 1,277 lines

Flags: states conjecture(s)

This module develops foundational Diophantine infrastructure for exponential equations involving sums of two squares, primitive Pythagorean triples, companion Lucas and Fibonacci sequences, and quintic power sums. All declarations in this module are proved in Lean with standard Lean axioms.

**Main declarations**

- `Nat.IsSumOfConsecutiveSquares`, `Nat.isSumOfConsecutiveSquares_def`, `Nat.isSumOfConsecutiveSquares_iff`, `Nat.isSumOfConsecutiveSquares_iff_exists_int_sq_add_sq`: sums of two consecutive squares $a^2 + (a + 1)^2$ and their signed integer characterization.
- `Nat.TeraiPythagoreanConjectureFor`, `Nat.TeraiPythagoreanConjecture`, `Nat.TeraiPythagoreanConjecture.teraiPythagoreanConjectureFor`, `Nat.TeraiPythagoreanConjecture.eq_of_sq_add_pow_eq_pow`: Terai's open conjecture on $x^2 + b^y = c^z$ for positive primitive Pythagorean triples $(a, b, c)$ with $2 \mid a$.
- `GaussianInt.exists_pow_of_sq_add_sq_eq_pow`, `Int.exists_gaussianInt_pow_of_sq_add_sq_eq_pow`, `GaussianInt.exists_odd_pow_of_sq_add_sq_eq_pow`, `Int.exists_gaussianInt_odd_pow_of_sq_add_sq_eq_pow`, `Int.not_exists_sq_add_sq_pow_zero_sharpness`: Mordell's Gaussian-integer power-sum parametrizations over `GaussianInt` and `ℂ`, and $m = 0$ sharpness.
- `Nat.lucas_odd_sq_add_four`, `Nat.exists_lucas_and_fib_odd_of_sq_add_four_eq_five_mul_sq`, `Nat.sq_add_four_eq_five_mul_sq_iff`: negative Pell-$5$ descent to $(L_{2j + 1}, F_{2j + 1})$.
- `Nat.fib_odd_eq_two_mul_sq_iff`, `Nat.fib_odd_ne_ten_mul_sq`: Cohn's odd-index Fibonacci classifications for $2 v^2$ and $10 u^2$.
- `Nat.sq_add_prime_even_pow_ne_two_mul_pow_five`: unconditional $n = 5$ case of Zhu–Le–Togbé.

**Literature-linked results**

- *conjecture, exact match* — Pointwise form of Terai's conjecture asserting that (a, 2, 2) is the unique positive integer solution to x^2 + b^y = c^z. (1 declaration; Terai 1993; Miyazaki 2011)
- *conjecture, exact match* — Terai's conjecture for primitive Pythagorean triples (a, b, c) with 2 | a on uniqueness of (x, y, z) = (a, 2, 2) in x^2 + b^y = c^z. (1 declaration; Terai 1993; Miyazaki 2011)
- *theorem, close match* — Gaussian-integer parametrization of x^2 + y^2 = z^m, Cohn's odd-index Fibonacci theorems, and the n = 5 case of x^2 + p^(2m) = 2 y^n. (28 declarations; Cohn 1964; Cohn 1965; Terai 1993; Zhu, Le & Togbé 2012)

**Sources**: [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Shorey & Tijdeman 1986](https://doi.org/10.1017/cbo9780511566042), *Exponential Diophantine Equations*; [Terai 1993](https://doi.org/10.4064/aa-63-4-351-358), *The Diophantine equation x^2 + q^m = p^n*; [Miyazaki 2011](https://doi.org/10.1142/s1793042111004496), *Terai's conjecture on exponential Diophantine equations*; [Cohn 1996](https://doi.org/10.1017/s0017089500031207), *Perfect Pell Powers*; [Zhu, Le & Togbé 2012](https://doi.org/10.1017/s000497271200010x), *On the exponential Diophantine equation x^2 + p^(2m) = 2 y^n*; [Cohn 1964](https://doi.org/10.1112/jlms/s1-39.1.537), *On Square Fibonacci Numbers*; [Cohn 1965](https://doi.org/10.1017/s2040618500035115), *Lucas and Fibonacci numbers and some Diophantine equations*


### The Nagell–Ljunggren Equation with Even Power Exponent and Odd Index

`PaperLib.NumberTheory.ExponentialEquation.NagellLjunggren` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExponentialEquation/NagellLjunggren.lean) · 15 public theorems · 2 definitions · 918 lines

Flags: 2 formalization caveats

This module proves Ljunggren's 1943 theorem on the Nagell–Ljunggren Diophantine equation $(X^m - 1)/(X - 1) = Y^n$ when $n$ is even and $m > 2$ is odd, together with the companion Fermat quartic obstruction $x^4 + y^4 \ne 2 z^2$ (and $X^4 + 1 \ne 2 v^2$), in Lean with standard axioms.

**Main declarations**

- `Nat.pellLehmerZeta`, `Nat.pellLehmerEta`, `Nat.isLehmerPair_pell`: explicit Lehmer pair $(\sqrt{X} + \sqrt{X - 1}, \sqrt{X} - \sqrt{X - 1}, 4X, 1)$ for $X \ge 2$.
- `Nat.lehmerCompanionInt_four_mul_one_one`, `Nat.lehmerCompanionInt_four_mul_one_three`, `Nat.odd_lehmerCompanionInt_four_mul_one_odd`, `Nat.exists_eq_lehmerCompanionInt_of_pell`: initial values, oddness of odd-indexed companion terms, and Pell descent parametrization of $X u^2 = (X - 1) v^2 + 1$.
- `Nat.nagellLjunggren_sq_of_odd`, `Nat.nagellLjunggren_even_of_odd`: Ljunggren's classification $(X^m - 1)/(X - 1) = Y^n \iff (X, Y, m, n) = (3, 11, 5, 2)$ for $X > 1$, $Y > 1$, odd $m > 2$, and even $n > 1$.
- `Nat.nagellLjunggren_even_four_witness`: sharpness witness $(7^4 - 1)/(7 - 1) = 20^2$ showing that oddness of $m$ is necessary.
- `Int.pow_four_add_pow_four_ne_two_mul_sq`, `Nat.pow_four_add_pow_four_ne_two_mul_sq`, `Int.pow_four_add_one_ne_two_mul_sq`, `Nat.pow_four_add_one_ne_two_mul_sq`: Fermat's quartic obstruction $x^4 + y^4 \ne 2 z^2$ and $X^4 + 1 \ne 2 v^2$.

**Literature-linked results**

- *theorem, close match* — Ljunggren's theorem on (X^m - 1)/(X - 1) = Y^(2k) for odd m > 2 with unique solution (3, 11, 5, 2) and Fermat's quartic impossibility x^4 + y^4 != 2 z^2. (15 declarations; Bilu, Hanrot & Voutier 2001; Birkhoff & Vandiver 1904; Ireland & Rosen 1990)

**Sources**: [Shorey & Tijdeman 1986](https://doi.org/10.1017/cbo9780511566042), *Exponential Diophantine Equations*; [Smart 1998](https://doi.org/10.1017/cbo9781107359994), *The Algorithmic Resolution of Diophantine Equations*; [Bilu, Hanrot & Voutier 2001](https://doi.org/10.1515/crll.2001.080), *Existence of primitive divisors of Lucas and Lehmer numbers*; [Cohn 1996](https://doi.org/10.1017/s0017089500031207), *Perfect Pell Powers*; [Birkhoff & Vandiver 1904](https://doi.org/10.2307/2007263), *On the Integral Divisors of a^n - b^n*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*


### Negative Pell Recurrence and Quartic Thue Reduction

`PaperLib.NumberTheory.ExponentialEquation.NegativePellRecurrence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExponentialEquation/NegativePellRecurrence.lean) · 8 public theorems · 5 definitions · 684 lines

This module develops the elementary theory of the negative Pell equation `u ^ 2 + 1 = 2 * v ^ 2`, the finite classification of `2 * z ^ 4 = y ^ 2 + 1` in the range `z ≤ 2 * 10 ^ 21`, the reduction of `2 * z ^ 4 = y ^ 2 + 1` to the quartic Thue equation `a ^ 4 - 4 * a ^ 3 * b - 6 * a ^ 2 * b ^ 2 + 4 * a * b ^ 3 + b ^ 4 = 1`, and the resulting Gaussian-integer Diophantine approximation to the fourth root `(1 - z₀) ^ (1 / 4)` at the base point `z₀ = (1 - i) / (120 + 119 i)`.

**Public declarations** (extracted from source; the module docstring lists none)

`negPellPair`, `negPellPair_zero`, `negPellPair_succ`, `sq_add_one_eq_two_mul_sq_iff`, `two_mul_pow_four_eq_sq_add_one_of_le`, `exists_quartic_thue_of_two_mul_pow_four_eq_sq_add_one`, `ljunggrenBaseZ`, `ljunggrenBaseZ_def`, `ljunggrenBaseRoot`, `ljunggrenBaseRoot_def`, `exists_gaussianInt_approx_ljunggrenBaseRoot`

**Literature-linked results**

- *theorem, close match* — Negative Pell solution parametrization, reduction of 2 z^4 = y^2 + 1 to the quartic Thue equation a^4 - 4 a^3 b - 6 a^2 b^2 + 4 a b^3 + b^4 = 1, and fourth-root approximation. (8 declarations; Steiner & Tzanakis 1991; Chen & Voutier 1997)

**Sources**: [Smart 1998](https://doi.org/10.1017/cbo9781107359994), *The Algorithmic Resolution of Diophantine Equations*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Steiner & Tzanakis 1991](https://doi.org/10.1016/s0022-314x(05)80029-0), *Simplifying the solution of Ljunggren's equation X^2 + 1 = 2 Y^4*; [Chen & Voutier 1997](https://doi.org/10.1006/jnth.1997.2018), *Complete Solution of the Diophantine Equation X^2 + 1 = d Y^4 and a Related Family of Quartic Thue Equations*


### Perfect Pell Powers, Ljunggren's Quartic Theorem, and Zhu–Le–Togbé

`PaperLib.NumberTheory.ExponentialEquation.PellPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExponentialEquation/PellPower.lean) · 12 public theorems · 2 definitions · 1,416 lines

Flags: 4 results depend on megatheorems

This module formalizes the perfect Pell power classifications and exponential sum-of-squares consequences:

1. **Cubic and quintic Pell base cases and sharpness witnesses (in Lean with standard Lean axioms)**: proves unconditionally that `2 * z ^ 3 = y ^ 2 + 1 ↔ y = 1 ∧ z = 1` and `2 * z ^ 5 = y ^ 2 + 1 ↔ y = 1 ∧ z = 1` via Mordell's symmetric odd-exponent Gaussian-integer parametrization, and establishes explicit arithmetic sharpness witnesses for exponents `k ∈ {1, 2, 4}` in `2 * z ^ k = y ^ 2 + 1` and for the consecutive-square and coprimality hypotheses of Zhu–Le–Togbé.
2. **Ljunggren's quartic Pell theorem (1942) (in Lean with standard Lean axioms)** (`Nat.ljunggren_two_mul_pow_four_eq_sq_add_one`): proves unconditionally that the only natural-number solutions to `2 * z ^ 4 = y ^ 2 + 1` are `(y, z) ∈ {(1, 1), (239, 13)}`, combining the negative Pell recurrence classification for `z ≤ 2 * 10 ^ 21` with diagonal Padé approximants to `(1 - z) ^ (1 / 4)` at `z₀ = (1 - i) / (120 + 119 * i)` for `z > 2 * 10 ^ 21`.
3. **Cohn's perfect Pell powers theorem, odd powers of consecutive-square sums, and Zhu–Le–Togbé (`@[megatheorem_corollary]`)**: isolates the shared Lehmer-pair primitive-divisor reduction at odd prime exponents `q ≥ 7` via the twice-prime Bilu–Hanrot–Voutier corollary `IsLehmerPair.exists_isLehmerPrimitiveDivisor_two_mul_prime_of_two_mul_sq` and deduces:
- Cohn's (1996) theorem `Nat.two_mul_pow_eq_sq_add_one_iff` classifying `2 * z ^ k = y ^ 2 + 1` for all `k > 2`,
- the odd perfect-power exclusion `Nat.pow_ne_sq_add_succ_sq_of_odd` (`y ^ q ≠ a ^ 2 + (a + 1) ^ 2` for odd `q ≥ 3` and `y, a > 0`), and
- the theorem of Zhu, Le, and Togbé (2012) `Nat.sq_add_prime_even_pow_ne_two_mul_pow` (`x ^ 2 + p ^ (2 * m) ≠ 2 * y ^ n` for primes `p` and `n > 3` and coprime `x, y > 0`, `m > 0` with `y` not a sum of two consecutive squares).

**Main declarations**

- `Nat.two_mul_pow_three_eq_sq_add_one_iff`, `Nat.two_mul_pow_five_eq_sq_add_one_iff`: cubic and quintic Pell classifications proved in Lean with standard Lean axioms.
- `Nat.pellPower_sharpness_exp_one`, `Nat.pellPower_sharpness_exp_two`, `Nat.pellPower_sharpness_exp_four`, `Nat.zhuLeTogbe_sharpness_consec_squares`, `Nat.zhuLeTogbe_sharpness_not_coprime`: sharpness witnesses proved in Lean with standard Lean axioms.
- `Nat.ljunggren_two_mul_pow_four_eq_sq_add_one`, `Nat.ljunggren_two_mul_pow_four_eq_sq_add_one_iff`: Ljunggren's (1942) quartic Pell theorem and its bidirectional equivalence, proved unconditionally with standard Lean axioms.
- `Nat.two_mul_pow_eq_sq_add_one_iff`: Cohn's (1996) perfect Pell powers theorem (`k > 2`, `@[megatheorem_corollary]`).
- `Nat.pow_ne_sq_add_succ_sq_of_odd`: impossibility of `y ^ q = a ^ 2 + (a + 1) ^ 2` for odd `q ≥ 3` and `y, a > 0` (`@[megatheorem_corollary]`).
- `Nat.sq_add_prime_even_pow_ne_two_mul_pow`: nonexistence of `x ^ 2 + p ^ (2 * m) = 2 * y ^ n` for primes `p` and `n > 3` (`@[megatheorem_corollary]`).

**Literature-linked results**

- *theorem, exact match* — Ljunggren's quartic Pell classification (2 z^4 = y^2 + 1), Cohn's perfect Pell powers theorem, and the Zhu-Le-Togbé theorem on x^2 + p^(2m) = 2 y^n. (12 declarations; Cohn 1996; Steiner & Tzanakis 1991; Chen & Voutier 1997; Bilu, Hanrot & Voutier 2001)

**Sources**: [Shorey & Tijdeman 1986](https://doi.org/10.1017/cbo9780511566042), *Exponential Diophantine Equations*; [Smart 1998](https://doi.org/10.1017/cbo9781107359994), *The Algorithmic Resolution of Diophantine Equations*; [Cohn 1996](https://doi.org/10.1017/s0017089500031207), *Perfect Pell Powers*; [Steiner & Tzanakis 1991](https://doi.org/10.1016/s0022-314x(05)80029-0), *Simplifying the solution of Ljunggren's equation X^2 + 1 = 2 Y^4*; [Chen & Voutier 1997](https://doi.org/10.1006/jnth.1997.2018), *Complete Solution of the Diophantine Equation X^2 + 1 = d Y^4 and a Related Family of Quartic Thue Equations*; [Bilu, Hanrot & Voutier 2001](https://doi.org/10.1515/crll.2001.080), *Existence of primitive divisors of Lucas and Lehmer numbers*; [Zhu, Le & Togbé 2012](https://doi.org/10.1017/s000497271200010x), *On the exponential Diophantine equation x^2 + p^(2m) = 2 y^n*


### Repunit Divisibility, Nagell's Lemma, and Birkhoff–Vandiver Congruences

`PaperLib.NumberTheory.ExponentialEquation.RepunitDivisibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExponentialEquation/RepunitDivisibility.lean) · 20 public theorems · 0 definitions · 502 lines

This module develops reusable arithmetic for base-$X$ repunits $(X^l - 1) / (X - 1)$ with $1 < X$ and exponential divisibility conditions over $\mathbb{N}$. We establish basic geometric-sum, positivity, parity, congruence, and multiplicative-factorization identities for repunits; Nagell's exact characterization of $X^m + 1 \mid X^n + 1$; Birkhoff–Vandiver lifting-the-exponent valuations and exact prime-power divisibility for repunits under $X \equiv 1 \pmod p$; prime-divisor congruences modulo $2l$ at odd prime exponents $l$; and the odd-index prime-power repunit theorem showing that $(X^l - 1)/(X - 1) = p^n$ for odd $l > 1$ and odd prime $p$ forces $l$ to be prime and $p \equiv 1 \pmod{2l}$.

**Main declarations**

- `Nat.geomSum_eq_pow_sub_one_div`, `Nat.mul_pow_sub_one_div`, `Nat.pow_sub_one_div_pos`, `Nat.one_lt_pow_sub_one_div`, `Nat.lt_pow_sub_one_div`, `Nat.odd_pow_sub_one_div_of_odd`, `Nat.pow_sub_one_div_modEq_of_modEq_one`, `Nat.pow_sub_one_div_mul_eq`: basic repunit identities for $(X^l - 1) / (X - 1)$ with $1 < X$.
- `Nat.dvd_and_odd_div_of_pow_add_one_dvd_pow_add_one`, `Nat.pow_add_one_dvd_pow_add_one_iff`: Nagell's divisibility characterization for $X^m + 1 \mid X^n + 1$.
- `Nat.padicValNat_pow_sub_one_div_of_modEq_one`, `Nat.prime_pow_exactDvd_pow_sub_one_div_iff`: Birkhoff–Vandiver lifting-the-exponent valuation and exact prime-power divisibility for repunits.
- `Nat.modEq_one_two_mul_of_prime_dvd_pow_sub_one_div`, `Nat.exactDvd_pow_sub_one_div_of_modEq_one`, `Nat.modEq_one_two_mul_of_prime_dvd_pow_sub_one_div_div`: Birkhoff–Vandiver prime-exponent repunit congruences modulo $2l$.
- `Nat.prime_and_modEq_of_pow_sub_one_div_eq_prime_pow`: primality of $l$ and $p \equiv 1 \pmod{2l}$ when an odd-index repunit equals an odd prime power.
- `Nat.repunit_three_three_witness`, `Nat.repunit_four_three_witness`, `Nat.padicValNat_two_repunit_sharpness`, `Nat.pow_add_one_dvd_one_base_sharpness`: concrete positive and hypothesis-sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Nagell's X^m + 1 | X^n + 1 criterion, Birkhoff-Vandiver lifting-the-exponent valuations, and prime-power repunit congruences. (20 declarations; Birkhoff & Vandiver 1904; Cassels 1960)

**Sources**: [Shorey & Tijdeman 1986](https://doi.org/10.1017/cbo9780511566042), *Exponential Diophantine Equations*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Birkhoff & Vandiver 1904](https://doi.org/10.2307/2007263), *On the Integral Divisors of a^n - b^n*; [Cassels 1960](https://doi.org/10.1017/s0305004100034332), *On the Equation a^x - b^y = 1. II*


### The Yuan–Han Conjecture and Sun–Tang Exponent Ordering

`PaperLib.NumberTheory.ExponentialEquation.YuanHan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExponentialEquation/YuanHan.lean) · 20 public theorems · 4 definitions · 819 lines

Flags: states conjecture(s)

This module formalizes the ternary purely exponential Diophantine equation $(ak)^x + (bk)^y = ((a + b)k)^z$ in positive integers $x, y, z$, the open Yuan–Han conjecture (2018), the Sun–Tang (2018) exponent ordering and radical-splitting theorems, and concrete hypothesis-sharpness witnesses. All proofs in this module are under standard Lean axioms.

**Main declarations**

- `Nat.IsTernaryExpSol`, `Nat.isTernaryExpSol_def`, `Nat.isTernaryExpSol_iff`, `Nat.isTernaryExpSol_one_one_one`, `Nat.IsTernaryExpSol.symm`: positive integer solutions $(x, y, z)$ to $(ak)^x + (bk)^y = ((a + b)k)^z$, the trivial solution $(1, 1, 1)$, and $(a, x) \leftrightarrow (b, y)$ symmetry.
- `Nat.IsExceptionalTernaryExpSol`, `Nat.isExceptionalTernaryExpSol_def`, `Nat.isExceptionalTernaryExpSol_iff`, `Nat.not_isExceptionalTernaryExpSol_one_one_one`, `Nat.IsExceptionalTernaryExpSol.symm`: exceptional solutions $(x, y, z) \ne (1, 1, 1)$.
- `Nat.YuanHanConjectureFor`, `Nat.yuanHanConjectureFor_def`, `Nat.yuanHanConjectureFor_iff`, `Nat.yuanHanConjectureFor_iff_eq_one`, `Nat.YuanHanConjectureFor.symm`, `Nat.YuanHanConjecture`, `Nat.yuanHanConjecture_def`, `Nat.yuanHanConjecture_iff`, `Nat.YuanHanConjecture.yuanHanConjectureFor`, `Nat.YuanHanConjecture.eq_one_of_isTernaryExpSol`: the open Yuan–Han conjecture (*Acta Arith.* **184**(1), 2018, 37–49) asserting that $(ak)^x + (bk)^y = ((a + b)k)^z$ has no exceptional solutions when $k > 0$, $\gcd(a, b) = 1$, and $\min\{a, b\} > 3$, together with conditional consequences.
- `Nat.ordering_of_isExceptionalTernaryExpSol`: the Sun–Tang (2018) exponent ordering theorem showing that any exceptional solution with $k > 1$, $\gcd(a, b) = 1$, and $a, b > 2$ satisfies either $y < z < x$ or $x < z < y$.
- `Nat.radical_dvd_and_exists_split_of_isTernaryExpSol`: the Sun–Tang (2018) radical divisibility $\mathrm{rad}(k) \mid b$ and coprime splitting $b = b_1 b_2$ with $b_1^y = k^{z - y}$ and $a^x k^{x - z} + b_2^y = (a + b)^z$ when $y < z < x$.
- `Nat.isExceptionalTernaryExpSol_two_three_three`, `Nat.isExceptionalTernaryExpSol_two_three_two`: concrete exceptional solutions demonstrating sharpness of the lower-bound hypotheses on $a$ and $b$.

**Literature-linked results**

- *conjecture, exact match* — Pointwise form of the Yuan-Han conjecture asserting no exceptional positive integer solutions (x, y, z) != (1, 1, 1) to (a k)^x + (b k)^y = ((a + b) k)^z. (1 declaration; Yuan & Han 2018; Hu & Le 2017)
- *conjecture, exact match* — The Yuan-Han conjecture asserting that (a k)^x + (b k)^y = ((a + b) k)^z has only the solution (1, 1, 1) when k > 0, gcd(a, b) = 1, and min(a, b) > 3. (1 declaration; Yuan & Han 2018; Hu & Le 2017)
- *theorem, close match* — Basic symmetries, conditional implications of the Yuan-Han conjecture, exponent ordering z &lt; min(x, y), radical divisibility, and small-base exceptional witnesses. (20 declarations; Yuan & Han 2018; Hu & Le 2017; Terai 1993)

**Sources**: [Shorey & Tijdeman 1986](https://doi.org/10.1017/cbo9780511566042), *Exponential Diophantine Equations*; [Smart 1998](https://doi.org/10.1017/cbo9781107359994), *The Algorithmic Resolution of Diophantine Equations*; [Yuan & Han 2018](https://doi.org/10.4064/aa170508-17-9), *Jeśmanowicz' conjecture and related equations*; [Hu & Le 2017](https://doi.org/10.1016/j.jnt.2017.07.004), *An upper bound for the number of solutions of ternary purely exponential Diophantine equations*; [Terai 1993](https://doi.org/10.4064/aa-63-4-351-358), *The Diophantine equation x^2 + q^m = p^n*


