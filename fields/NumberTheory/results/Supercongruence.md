# Supercongruence

Area `PaperLib.NumberTheory.Supercongruence` of DeepMind's PaperLib: 10 modules, 477 public theorems, 41 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CyclotomicExtension` | 16 | Local Gaussian and Fifth-Cyclotomic Extensions |
| `CyclotomicPochhammer` | 20 | Cyclotomic Pochhammer Perturbation Congruences and Monic Base-Change Descent |
| `CyclotomicPochhammerExt` | 46 | Cyclotomic Valuations of Shifted $q$-Pochhammer Symbols and Multivariate Relative Primality |
| `MorleyCongruence` | 15 | Fermat-Quotient Lehmer Congruences, Morley's Congruence, and Central Factorial Supercongruences |
| `PadicCongruence` | 65 | Modular Congruence of Rationals and $p$-adic Pochhammer Arithmetic |
| `QSupercongruence` | 78 | Rational-Function $q$-Congruences, Creative Microscoping, and Cyclotomic Descent |
| `QuadraticPadic` | 104 | Unramified $p$-adic Quadratic Orders, Rational Congruences, and Local-Field Bridges |
| `RationalCongruence` | 64 | Polynomial and Fraction-Field Modular Congruences |
| `TupleSum` | 34 | Truncated Simplex Multi-Sums and Base-$n$ Convolution Factorization |
| `Wolstenholme` | 35 | Wolstenholme's and Lehmer's Prime-Power Congruences |

### Local Gaussian and Fifth-Cyclotomic Extensions

`PaperLib.NumberTheory.Supercongruence.CyclotomicExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Supercongruence/CyclotomicExtension.lean) · 16 public theorems · 2 definitions · 539 lines

Field structures, characteristic-zero instances, norm-based unit lifting modulo $p$, and nonvanishing criteria for the Gaussian and $5$th-cyclotomic extensions over $\mathbb{Q}$ and $\mathbb{Z}_{(p)}$, building on `PaperLib.NumberTheory.Supercongruence.CyclotomicPochhammer`:

1. **Gaussian rational field and $p$-local Gaussian ring (`NumberTheory.gaussPoly`)**: monicity, degree, irreducibility of $X^2 + 1$ over $\mathbb{Q}$, field and characteristic-zero instances on $\mathbb{Q}(i)$, unit lifting modulo $p$ in $\mathbb{Z}_{(p)}[i]$ via complex conjugation norm descent (`NumberTheory.gaussLocal_isUnit_of_dvd_sub`), and linear nonvanishing (`NumberTheory.gaussRat_of_add_mul_root_ne_zero`).
2. **Fifth-cyclotomic rational field and $p$-local cyclotomic ring (`NumberTheory.cyclo5Poly`)**: monicity, degree, irreducibility of $\Phi_5(X) = X^4 + X^3 + X^2 + X + 1$ over $\mathbb{Q}$, field and characteristic-zero instances on $\mathbb{Q}(\zeta_5)$, unit lifting modulo $p$ in $\mathbb{Z}_{(p)}[\zeta_5]$ via order-$4$ Galois norm descent (`NumberTheory.cyclo5Local_isUnit_of_dvd_sub`), cubic nonvanishing (`NumberTheory.cyclo5Rat_linear_ne_zero`), and the triple product witness (`NumberTheory.fifth_root_triple_prod_cyclo5Rat`).

**Main declarations**

- `NumberTheory.gaussPoly`, `NumberTheory.gaussPoly_def`, `NumberTheory.gaussPoly_monic`, `NumberTheory.gaussPoly_natDegree`, `NumberTheory.gaussPoly_root_sq`, `NumberTheory.irreducible_gaussPoly_rat`, `NumberTheory.instFieldAdjoinRootGaussRat`, `NumberTheory.instCharZeroAdjoinRootGaussRat`, `NumberTheory.gaussLocal_isUnit_of_dvd_sub`, `NumberTheory.gaussRat_of_add_mul_root_ne_zero`.
- `NumberTheory.cyclo5Poly`, `NumberTheory.cyclo5Poly_def`, `NumberTheory.cyclo5Poly_monic`, `NumberTheory.cyclo5Poly_natDegree`, `NumberTheory.cyclo5Poly_root_sum`, `NumberTheory.cyclo5Poly_root_pow_five`, `NumberTheory.irreducible_cyclo5Poly_rat`, `NumberTheory.instFieldAdjoinRootCyclo5Rat`, `NumberTheory.instCharZeroAdjoinRootCyclo5Rat`, `NumberTheory.cyclo5Local_isUnit_of_dvd_sub`, `NumberTheory.cyclo5Rat_linear_ne_zero`, `NumberTheory.fifth_root_triple_prod_cyclo5Rat`.

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Guo & Zudilin 2019](https://doi.org/10.1016/j.aim.2019.02.008), *A q-microscope for supercongruences*; [Long 2011](https://doi.org/10.2140/pjm.2011.249.405), *Hypergeometric evaluation identities and supercongruences*


### Cyclotomic Pochhammer Perturbation Congruences and Monic Base-Change Descent

`PaperLib.NumberTheory.Supercongruence.CyclotomicPochhammer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Supercongruence/CyclotomicPochhammer.lean) · 20 public theorems · 2 definitions · 492 lines

This module develops cyclotomic Pochhammer perturbation congruences over commutative rings, the $p$-local rational subring $\mathbb{Z}_{(p)} \subseteq \mathbb{Q}$, and monic polynomial base-change descent used in supercongruence proofs:

1. **Pure commutative-ring Pochhammer perturbation congruences**: for any commutative ring $R$ and root-of-unity factor identity $\prod_{r < m} (u + v \zeta^r) = u^m - (-v)^m$, the product of shifted rising Pochhammer values satisfies $t^m \mid \prod_{r < m} (a + b \zeta^r t)_k - ((a)_k)^m$ (`NumberTheory.ascPochhammer_prod_roots_mod`), specializing to order-$2$ and order-$4$ Gaussian perturbations (`NumberTheory.ascPochhammer_mul_sub_add_mod`, `NumberTheory.ascPochhammer_mul_imag_mod`, `NumberTheory.ascPochhammer_prod_fourth_roots_mod`) and order-$5$ cyclotomic perturbations (`NumberTheory.ascPochhammer_prod_fifth_roots_mod`), together with the $5$th-cyclotomic triple product identity (`NumberTheory.fifth_root_triple_prod`).
2. **Local rational subring $\mathbb{Z}_{(p)}$ (`Rat.pLocalSubring`)**: packages `Rat.IsModIntegral p` as a `Subring ℚ`, characterizing units at prime $p$ (`Rat.pLocalSubring_isUnit_iff`), unit lifting across congruence modulo $p$ (`Rat.pLocalSubring_isUnit_of_dvd_sub`), and equivalence between divisibility by $p^m$ in $\mathbb{Z}_{(p)}$ and `Rat.QModEq (p ^ m)` (`Rat.pLocalSubring_pow_dvd_iff`).
3. **Monic polynomial extension descent**: establishes the injective base-change homomorphism `NumberTheory.monicAdjoinToRat` from $\mathbb{Z}_{(p)}[X]/(f)$ into $\mathbb{Q}[X]/(f)$ (`NumberTheory.monicAdjoinToRat_injective`) and divisibility descent from monic extensions back to the base ring (`NumberTheory.monicAdjoin_dvd_of_dvd`, `NumberTheory.monicAdjoin_pow_dvd_of_dvd`).
4. **Concrete non-vacuity witness**: verifies $1/5 \in \mathbb{Z}_{(7)}$ and $1/7 \notin \mathbb{Z}_{(7)}$ (`Rat.one_div_five_mem_pLocalSubring_seven_and_not_mem`).

**Main declarations**

- `NumberTheory.ascPochhammer_prod_roots_mod`, `NumberTheory.ascPochhammer_mul_sub_add_mod`, `NumberTheory.ascPochhammer_mul_imag_mod`, `NumberTheory.ascPochhammer_prod_fourth_roots_mod`, `NumberTheory.ascPochhammer_prod_fifth_roots_mod`, `NumberTheory.fifth_root_triple_prod`: general and cyclotomic Pochhammer perturbation congruences over commutative rings.
- `Rat.pLocalSubring`, `Rat.pLocalSubring_def`, `Rat.mem_pLocalSubring_iff`, `Rat.one_div_five_mem_pLocalSubring_seven_and_not_mem`, `Rat.pLocalSubring_isUnit_iff`, `Rat.pLocalSubring_isUnit_of_dvd_sub`, `Rat.pLocalSubring_pow_dvd_iff`: the $p$-local rational subring and its unit and prime-power divisibility API.
- `NumberTheory.monicAdjoinToRat_eval₂`, `NumberTheory.monicAdjoinToRat`, `NumberTheory.monicAdjoinToRat_def`, `NumberTheory.monicAdjoinToRat_of`, `NumberTheory.monicAdjoinToRat_root`, `NumberTheory.monicAdjoinToRat_mk`, `NumberTheory.monicAdjoinToRat_injective`, `NumberTheory.monicAdjoin_dvd_of_dvd`, `NumberTheory.monicAdjoin_pow_dvd_of_dvd`: base-change injectivity and divisibility descent for monic extensions of $\mathbb{Z}_{(p)}$.

**Sources**: [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Guo & Zudilin 2019](https://doi.org/10.1016/j.aim.2019.02.008), *A q-microscope for supercongruences*; [Long 2011](https://doi.org/10.2140/pjm.2011.249.405), *Hypergeometric evaluation identities and supercongruences*; [Mortenson 2003](https://doi.org/10.1016/s0022-314x(02)00052-5), *A supercongruence conjecture of Rodriguez-Villegas for a certain truncated hypergeometric function*


### Cyclotomic Valuations of Shifted $q$-Pochhammer Symbols and Multivariate Relative Primality

`PaperLib.NumberTheory.Supercongruence.CyclotomicPochhammerExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Supercongruence/CyclotomicPochhammerExt.lean) · 46 public theorems · 1 definitions · 850 lines

Over a characteristic-zero field `F`, cyclotomic polynomials $\Phi_m(X) \in F[X]$ are pairwise coprime, so every binomial factor $1 - X^r$ ($r \ge 1$) is either coprime to $\Phi_m(X)$ (when $m \nmid r$) or factors as $\Phi_m(X) g(X)$ with $g(X)$ coprime to $\Phi_m(X)$ (when $m \mid r$). Tracking this simple-factor dichotomy across arithmetic progressions $a_0 + d j$ yields exact block-end $\Phi_m(X)$-valuations and modulo-$\Phi_m(X)$ periodicity identities for shifted $q$-Pochhammer symbols $(X^{a_0}; X^d)_k$ and $(X^d; X^d)_k$. Complementarily, in integral domains and unique factorization domains, primitive linear factors $u X_i + v \in \text{MvPolynomial }\sigma\ R$ satisfy clean `IsRelPrime` criteria providing Chinese remainder theorem coprimality inputs for creative microscoping moduli.

**Main declarations**

- `QAnalogue.isCoprime_cyclotomic_of_ne`, `QAnalogue.isCoprime_X_pow_cyclotomic`, `QAnalogue.isCoprime_one_sub_X_pow_cyclotomic`, `QAnalogue.exists_one_sub_X_pow_eq_cyclotomic_mul`, `QAnalogue.polyQInt_eq_prod_erase_mul_cyclotomic`, `QAnalogue.isCoprime_prod_erase_cyclotomic`, `QAnalogue.exists_polyQInt_eq_mul_cyclotomic`, `QAnalogue.polyQInt_mul_cyclotomic_pow_dvd`.
- `QAnalogue.exists_qPochhammer_X_pow_self_eq_cyclotomic_pow_mul`, `QAnalogue.existsUnique_lt_add_mul_mod_eq_zero`, `QAnalogue.exists_qPochhammer_X_pow_eq_cyclotomic_pow_mul_of_mod_eq_zero`, `QAnalogue.exists_qPochhammer_X_pow_eq_cyclotomic_pow_div_mul`, `QAnalogue.cyclotomic_pow_div_dvd_qPochhammer_X_pow`, `QAnalogue.exists_qPochhammer_X_eq_cyclotomic_pow_div_mul`.
- `QAnalogue.isCoprime_qPochhammer_X_pow_self_of_lt`, `QAnalogue.isCoprime_qPochhammer_X_pow_self_of_mod_eq_one_of_lt`, `QAnalogue.isCoprime_qPochhammer_X_pow_self_of_mod_eq_one_of_le`, `QAnalogue.exists_qPochhammer_X_eq_cyclotomic_pow_mul_of_mod_eq_one`, `QAnalogue.isCoprime_qPochhammer_X_of_mod_eq_one_of_le`, `QAnalogue.exists_qPochhammer_X_eq_cyclotomic_mul_of_mod_eq_one`, `QAnalogue.cyclotomic_dvd_qPochhammer_X_of_mod_eq_one`.
- `QAnalogue.exists_qPochhammer_X_pow_self_mul`, `QAnalogue.exists_qPochhammer_X_mul`, `QAnalogue.qPochhammer_X_pow_self_mul_add`, `QAnalogue.qPochhammer_X_mul_add`, `QAnalogue.dvd_qPochhammer_sub_qPochhammer`, `QAnalogue.cyclotomic_dvd_qPochhammer_mul_X_pow_sub`, `QAnalogue.cyclotomic_dvd_qPochhammer_X_shift_sub`, `QAnalogue.cyclotomic_dvd_qPochhammer_X_pow_shift_sub`, `QAnalogue.cyclotomic_dvd_polyQInt_add_mul_sub`.
- `RingEquiv.isRelPrime_iff`, `AlgEquiv.isRelPrime_iff`, `Polynomial.isRelPrime_C_C_mul_X_add_C`, `Polynomial.isRelPrime_C_mul_X_add_C_C`, `Polynomial.isRelPrime_C_mul_X_add_C`, `MvPolynomial.isRelPrime_of_notMem_vars_mul_X_add`, `MvPolynomial.isRelPrime_mul_X_add_of_notMem_vars`, `MvPolynomial.isRelPrime_mul_X_add`, `MvPolynomial.isRelPrime_rename_finSucc_mul_X_zero_add`, `MvPolynomial.isRelPrime_rename_finSucc_mul_X_zero_add_pair`, `MvPolynomial.isRelPrime_qInt_one_sub_X_mul_pow`, `MvPolynomial.isRelPrime_qInt_X_sub_pow`, `MvPolynomial.isRelPrime_one_sub_X_mul_pow_X_sub_pow`, `MvPolynomial.isRelPrime_qInt_microscoping_pair`, `MvPolynomial.isRelPrime_microscoping_pairs`, `MvPolynomial.mvPolynomial_and_qPochhammer_rat_witness`.

**Sources**: [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Guo & Zudilin 2019](https://doi.org/10.1016/j.aim.2019.02.008), *A q-microscope for supercongruences*; [Long 2011](https://doi.org/10.2140/pjm.2011.249.405), *Hypergeometric evaluation identities and supercongruences*; [Mortenson 2003](https://doi.org/10.1016/s0022-314x(02)00052-5), *A supercongruence conjecture of Rodriguez-Villegas for a certain truncated hypergeometric function*


### Fermat-Quotient Lehmer Congruences, Morley's Congruence, and Central Factorial Supercongruences

`PaperLib.NumberTheory.Supercongruence.MorleyCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Supercongruence/MorleyCongruence.lean) · 15 public theorems · 1 definitions · 528 lines

Flags: 1 formalization caveat

This module establishes the Fermat-quotient and twelfth-power forms of Lehmer's congruence, Morley's central binomial congruence modulo $p^3$, and Zudilin's modulo-$p^4$ central factorial ratio supercongruence:

1. **Lehmer's Fermat-quotient and twelfth-power congruences** (`NumberTheory.fermatQuotientRat`, `NumberTheory.fermatQuotientRat_coe_padic`, `NumberTheory.fermatQuotientRat_two_modEq_harmonic`, `NumberTheory.harmonic_half_pred_prime_modEq_fermatQuotient`, `NumberTheory.two_pow_twelve_half_modEq_harmonic`): connecting $H_{(p-1)/2}$ modulo $p^2$ with the rational and $p$-adic Fermat quotient $Q_p(2) = (2^{p-1} - 1)/p$, and proving $2^{12n} = 2^{6(p-1)} \equiv 1 - 3p H_n + \frac{9}{2} p^2 H_n^2 \pmod{p^3}$.
2. **Morley's congruence** (`NumberTheory.morley_central_choose_modEq` and `NumberTheory.morley_central_choose_three`): for primes $p \ge 5$, $(-1)^{(p-1)/2} \binom{p-1}{(p-1)/2} \equiv 4^{p-1} \pmod{p^3}$, with sharpness at $p = 3$.
3. **Central factorial ratio supercongruences** (`NumberTheory.six_mul_add_one_factorial_div_eq_prod`, `NumberTheory.six_mul_add_one_factorial_div_modEq_harmonic`, `NumberTheory.six_mul_add_one_factorial_div_modEq`, `NumberTheory.three_prime_sub_two_factorial_div_modEq`): for primes $p \ge 5$ and $n = (p - 1)/2$, $\frac{(6n+1)!}{(3n)!\,n!^3} \equiv p \cdot 2^{12n} \pmod{p^4}$, equivalently $2^{-6(p-1)} \frac{(3p-2)!}{(\frac{3(p-1)}{2})!\,(\frac{p-1}{2})!^3} \equiv p \pmod{p^4}$.

**Main declarations**

- `NumberTheory.fermatQuotientRat`, `NumberTheory.fermatQuotientRat_coe_padic`, `NumberTheory.fermatQuotientRat_two_modEq_harmonic`, `NumberTheory.harmonic_half_pred_prime_modEq_fermatQuotient`, `NumberTheory.two_pow_twelve_half_modEq_harmonic`: Fermat-quotient and twelfth-power Lehmer congruences.
- `NumberTheory.morley_central_choose_modEq`, `NumberTheory.morley_central_choose_three`: Morley's congruence modulo $p^3$ for $p \ge 5$ and sharp $p = 3$ boundary.
- `NumberTheory.six_mul_add_one_factorial_div_modEq_harmonic`, `NumberTheory.six_mul_add_one_factorial_div_modEq`, `NumberTheory.three_prime_sub_two_factorial_div_modEq`: modulo-$p^4$ central factorial ratio supercongruences.

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Morley 1894](https://doi.org/10.2307/1967516), *Note on the congruence 2^(4n) == (-1)^n (2n)! / (n!)^2, where 2n + 1 is a prime*; [Lehmer 1938](https://doi.org/10.2307/1968791), *On Congruences Involving Bernoulli Numbers and the Quotients of Fermat and Wilson*; [Sun 2011](https://doi.org/10.1007/s11425-011-4302-x), *Super congruences and Euler numbers*


### Modular Congruence of Rationals and $p$-adic Pochhammer Arithmetic

`PaperLib.NumberTheory.Supercongruence.PadicCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Supercongruence/PadicCongruence.lean) · 65 public theorems · 5 definitions · 884 lines

Flags: 2 formalization caveats

Foundational rational congruence and Pochhammer-symbol infrastructure for Wadim Zudilin's *Ramanujan-type supercongruences* (`arXiv:0805.2788`):

1. **$M$-integral rationals and modular congruence (`Rat.IsModIntegral`, `Rat.QModEq`)**: characterizes rationals $x \in \mathbb{Q}$ whose reduced denominator is coprime to $M$ and congruences $x \equiv y \pmod{M}$ via $M$-integrality of $x - y$ with $M \mid \mathrm{num}(x-y)$, establishing ring-congruence closure, finite-sum/product congruence, exact projection to `ZMod M` (`Rat.zmodOf`), and the prime-power $p$-adic valuation characterization `Rat.qModEq_prime_pow_iff_padicValRat`.
2. **Rational rising and integer-order Pochhammer symbols (`NumberTheory.ratPochhammer`, `NumberTheory.ratIntPochhammer`)**: built on Mathlib's `ascPochhammer ℚ`, establishing $(1)_n = n!$, the central-binomial formula $(\frac{1}{2})_n = \frac{(2n)!}{4^n n!} = \frac{\binom{2n}{n} n!}{4^n}$, the quarter-shift duplication identity $(\frac{1}{4})_n (\frac{3}{4})_n = (\frac{1}{2})_{2n} / 2^{2n}$, the Gamma-ratio formula and counterexample for `(a)_n`, and the $p$-adic order of $(\frac{1}{2})_n / n!$ across $0 \le n < p$.

**Main declarations**

- `Rat.IsModIntegral`, `Rat.QModEq`, `Rat.zmodOf`, `Rat.qModEq_iff_zmodOf_eq`, `Rat.qModEq_prime_pow_iff_padicValRat`
- `NumberTheory.ratPochhammer`, `NumberTheory.ratIntPochhammer`, `NumberTheory.ratPochhammer_half_eq_factorial_div`, `NumberTheory.ratPochhammer_quarter_mul_three_quarter`
- `NumberTheory.not_ascPochhammer_eval_eq_gamma_div_gamma_nat`, `NumberTheory.ascPochhammer_eval_eq_gamma_div_gamma`
- `NumberTheory.padicValRat_ratPochhammer_half_div_factorial_eq_zero`, `NumberTheory.padicValRat_ratPochhammer_half_div_factorial_eq_one`, `NumberTheory.modEq_pow_three_ratPochhammer_half_div_factorial`

**Sources**: [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Mortenson 2003](https://doi.org/10.1016/s0022-314x(02)00052-5), *A supercongruence conjecture of Rodriguez-Villegas for a certain truncated hypergeometric function*; [Long 2011](https://doi.org/10.2140/pjm.2011.249.405), *Hypergeometric evaluation identities and supercongruences*; [Sun 2011](https://doi.org/10.1007/s11425-011-4302-x), *Super congruences and Euler numbers*


### Rational-Function $q$-Congruences, Creative Microscoping, and Cyclotomic Descent

`PaperLib.NumberTheory.Supercongruence.QSupercongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Supercongruence/QSupercongruence.lean) · 78 public theorems · 7 definitions · 917 lines

Algebraic infrastructure for Guo--Zudilin creative microscoping of $q$-supercongruences in the rational function field $\mathbb{Q}(q)$ (`RatFunc ℚ`) over integer-polynomial moduli $P(q) \in \mathbb{Z}[q]$ (`Polynomial ℤ`), symmetric paired $q$-Pochhammer deformations in `LaurentPolynomial`, cyclotomic denominator coprimality in $\mathbb{Z}[q]$, and the prime $q \to 1$ specialization to $p$-adic rational congruences (`Rat.QModEq`):

1. **Embeddings of `Polynomial ℤ` and `LaurentPolynomial ℤ` into `RatFunc ℚ` (`Polynomial.toRatFuncInt`, `LaurentPolynomial.toRatFuncInt`)**: injective ring/algebra homomorphisms sending `X` and `T k` to `RatFunc.X` and `RatFunc.X ^ k` compatibly with `Polynomial.toLaurent`.
2. **Rational-function modular arithmetic over `ℤ[X]` (`RatFunc.IsModIntegralInt`, `RatFunc.IsModZeroInt`, `RatFunc.ModEqInt`)**: characterizes $P(q)$-integrality and congruence modulo $P(q)$ in `RatFunc ℚ` via representations $A_1 / A_2$ with $A_1, A_2 \in \mathbb{Z}[X]$, $A_2 \ne 0$, $P \mid A_1$, and `IsRelPrime P A₂`, establishing subring/ideal closure, congruence compatibility, and non-degeneracy $1 \not\equiv 0 \pmod{\Phi_n(q)^2}$.
3. **Creative microscoping in Laurent polynomial rings (`LaurentPolynomial.microscopeModulus`, `LaurentPolynomial.pairedQPochhammer`)**: proves the exact two-root divisibility criterion `(T 1 - C u) * (1 - C u * T 1) ∣ f ↔ f(u) = 0 ∧ f(u⁻¹) = 0` over any integral domain for units $u \ne u^{-1}$, single-root descent for symmetric Laurent polynomials, $(1 - u)^2 \mid f(1)$ upon evaluating at $T = 1$, and symmetry and specialization laws for paired $q$-Pochhammer products $(a x, x / a; b)_j$.
4. **Cyclotomic coprimality in `ℤ[X]`, microscope descent, and $q \to 1$ specialization**: proves relative primality of $\Phi_n(X)$ with $X$, $1 - X^k$ ($n \nmid k$), $1 + X^k$ ($n$ odd), and odd-index $q$-Pochhammer symbols in base $X^2$; descends microscope divisibility in $(\mathbb{Z}[q, q^{-1}])[a, a^{-1}]$ to `RatFunc.ModEqInt (cyclotomic n ℤ ^ 2)`; and specializes congruences modulo $\Phi_p(q)^2$ at $q = 1$ to `Rat.QModEq (p ^ 2)` together with the sharpness counterexample $\Phi_3(q)^2 / (q + 2)$ at $p = 3$.

**Main declarations**

- `Polynomial.toRatFuncInt`, `Polynomial.toRatFuncInt_injective`, `LaurentPolynomial.toRatFuncInt`, `LaurentPolynomial.toRatFuncInt_injective`
- `RatFunc.IsModIntegralInt`, `RatFunc.IsModZeroInt`, `RatFunc.ModEqInt`, `RatFunc.not_isModZeroInt_one_of_not_isUnit`, `RatFunc.not_modEqInt_cyclotomic_sq_one_zero`
- `LaurentPolynomial.microscopeModulus`, `LaurentPolynomial.microscopeModulus_dvd_iff`, `LaurentPolynomial.microscopeModulus_dvd_of_isSymmetric`, `LaurentPolynomial.one_sub_sq_dvd_evalOne_of_microscopeModulus_dvd`, `LaurentPolynomial.pairedQPochhammer`, `LaurentPolynomial.isSymmetric_pairedQPochhammer`, `LaurentPolynomial.evalOne_pairedQPochhammer`
- `Polynomial.isRelPrime_cyclotomic_X`, `Polynomial.isRelPrime_cyclotomic_one_sub_X_pow`, `Polynomial.isRelPrime_cyclotomic_one_add_X_pow`, `Polynomial.isRelPrime_cyclotomic_qPochhammer_X_sq`, `Polynomial.isRelPrime_cyclotomic_qPochhammer_neg_X_sq`, `Polynomial.isRelPrime_cyclotomic_qPochhammer_neg_X`, `Polynomial.isRelPrime_cyclotomic_qPochhammer_X`, `Polynomial.isRelPrime_cyclotomic_qPochhammer_X_even_pow`
- `RatFunc.isModZeroInt_cyclotomic_sq_of_microscope`, `RatFunc.modEqInt_cyclotomic_sq_of_microscope`, `RatFunc.qModEq_prime_sq_of_modEqInt_cyclotomic_sq`, `RatFunc.qModEq_prime_sq_of_modEqInt_cyclotomic_sq_eq_div`, `RatFunc.not_qModEq_nine_cyclotomic_three_sq_div_X_add_two`

**Sources**: [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Guo & Zudilin 2019](https://doi.org/10.1016/j.aim.2019.02.008), *A q-microscope for supercongruences*; [Long 2011](https://doi.org/10.2140/pjm.2011.249.405), *Hypergeometric evaluation identities and supercongruences*


### Unramified $p$-adic Quadratic Orders, Rational Congruences, and Local-Field Bridges

`PaperLib.NumberTheory.Supercongruence.QuadraticPadic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Supercongruence/QuadraticPadic.lean) · 104 public theorems · 16 definitions · 1,278 lines

Foundational arithmetic, valuation, topological, and modular congruence infrastructure for quadratic algebras over $\mathbb{Q}$, $\mathbb{Z}$, $\mathbb{Z}/M\mathbb{Z}$, $\mathbb{Q}_p$, and $\mathbb{Z}_p$:

1. **Inert primes and unramified $p$-adic quadratic fields/orders**: when `legendreSym p (discr a b) = -1` (e.g. $a = -1, b = 0$ and $p \equiv 3 \pmod 4$), `QuadraticAlgebra (ZMod p) a b` is a finite field (`z ^ p = star z`), `QuadraticAlgebra ℚ_[p] a b` is an unramified local field over `ℚ_[p]` with `𝒪[QuadraticAlgebra ℚ_[p] a b] ≃ₐ[ℤ_[p]] QuadraticAlgebra ℤ_[p] a b`, units in `QuadraticAlgebra ℤ_[p] a b` are detected modulo $p$, $p^r$-divisibility is coordinatewise, and `IsDiscreteValuationRing.addVal` is the coordinatewise minimum valuation.
2. **Complete ultrametric topological ring on `QuadraticAlgebra ℤ_[p] a b`**: induced via `QuadraticAlgebra.equivProd` (`CompleteSpace`, `T2Space`, `IsTopologicalRing`, `IsUltrametricDist`, `cauchySeq_of_pow_p_dvd_sub`, `exists_tendsto_of_pow_p_dvd_sub`).
3. **Rational $M$-integrality and modular congruence on `QuadraticAlgebra ℚ a b`**: `QuadraticAlgebra.IsModIntegral`, `QuadraticAlgebra.QModEq`, `QuadraticAlgebra.zmodOf`, `QuadraticAlgebra.toPadic`, `QuadraticAlgebra.padicLift`, `QuadraticAlgebra.gaussianIntEquiv`, and `QuadraticAlgebra.toComplex`.
4. **General 3rd-order symmetric product expansion**: `Finset.exists_prod_one_add_pow_mul_sub_eq`.
5. **Non-vacuity and sharpness witnesses**: inertness at $p = 7$, non-inertness at $p = 5$ for $a = -1, b = 0$, and `QuadraticAlgebra.IsModIntegral` witnesses over `QuadraticAlgebra ℚ (-1) 0`.

**Main declarations**

- `QuadraticAlgebra.isField_zmod_of_legendreSym_eq_neg_one`, `QuadraticAlgebra.pow_prime_eq_star_zmod_of_isField`, `QuadraticAlgebra.pow_prime_eq_star_zmod`, `QuadraticAlgebra.not_isSquare_discr_padic`, `QuadraticAlgebra.isField_padic_of_legendreSym_eq_neg_one`, `QuadraticAlgebra.isUnramified_padic_of_isField`, `QuadraticAlgebra.isUnramified_padic_of_legendreSym_eq_neg_one`, `QuadraticAlgebra.padicIntegerRingEquiv`, `QuadraticAlgebra.isUnit_padicInt_iff`, `QuadraticAlgebra.pow_p_dvd_padicInt_iff`, `QuadraticAlgebra.addVal_padicInt`, `QuadraticAlgebra.addVal_intCast_mk_eq_min`, `QuadraticAlgebra.padicInt_eq_pow_p_mul_unit_of_intCast`
- `QuadraticAlgebra.instMetricSpacePadicInt`, `QuadraticAlgebra.dist_padicInt_def`, `QuadraticAlgebra.instCompleteSpacePadicInt`, `QuadraticAlgebra.instIsTopologicalRingPadicInt`, `QuadraticAlgebra.cauchySeq_of_pow_p_dvd_sub`, `QuadraticAlgebra.exists_tendsto_of_pow_p_dvd_sub`
- `QuadraticAlgebra.IsModIntegral`, `QuadraticAlgebra.QModEq`, `QuadraticAlgebra.zmodOf`, `QuadraticAlgebra.qModEq_iff_zmodOf_eq`, `QuadraticAlgebra.toPadic`, `QuadraticAlgebra.padicLift`, `QuadraticAlgebra.mem_range_mapRingHom_padicInt_iff`, `QuadraticAlgebra.qModEq_prime_pow_iff_dvd_padicLift`, `QuadraticAlgebra.gaussianIntEquiv`, `QuadraticAlgebra.toComplex`, `GaussianInt.toComplex_gaussianIntEquiv`
- `Finset.exists_prod_one_add_pow_mul_sub_eq`, `QuadraticAlgebra.inert_seven_neg_one_zero_witness`, `QuadraticAlgebra.not_inert_five_neg_one_zero_witness`, `QuadraticAlgebra.exists_isModIntegral_and_not_isModIntegral`

**Sources**: [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Long 2011](https://doi.org/10.2140/pjm.2011.249.405), *Hypergeometric evaluation identities and supercongruences*; [Mortenson 2003](https://doi.org/10.1016/s0022-314x(02)00052-5), *A supercongruence conjecture of Rodriguez-Villegas for a certain truncated hypergeometric function*; [Guo & Zudilin 2019](https://doi.org/10.1016/j.aim.2019.02.008), *A q-microscope for supercongruences*


### Polynomial and Fraction-Field Modular Congruences

`PaperLib.NumberTheory.Supercongruence.RationalCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Supercongruence/RationalCongruence.lean) · 64 public theorems · 3 definitions · 866 lines

Foundational reduced-fraction extensions, quotient-ring residue homomorphisms, and general unique factorization domain fraction-field modular congruence theory building on `PaperLib.NumberTheory.Cyclotomic.QCongruence.Basic`:

1. **PID reduced-fraction characterizations, Chinese remainder combination, and residue map (`RatFunc.isQLocalAt_iff_isCoprime_denom`, `RatFunc.qModEq_iff_isCoprime_denom_and_dvd_num`, `RatFunc.modResidue`)**: connects `PaperLib.RatFunc.IsQLocalAt` and `PaperLib.RatFunc.QModEq` over `[Field F]` to reduced monic denominators `f.denom` and reduced numerators `f.num`, establishes Chinese remainder and LCM modulus combination (`RatFunc.QModEq.mul_left_of_isCoprime`, `RatFunc.qModEq_prod_of_pairwise_isCoprime`, `RatFunc.QModEq.mul_pow_of_isCoprime`), and defines the quotient-ring homomorphism `RatFunc.modResidue` into `Polynomial F ⧸ Ideal.span {P}` (`RatFunc.qModEq_iff_modResidue_eq`).
2. **Unique factorization domain fraction-field congruence and specialization (`IsFractionRing.IsModIntegral`, `IsFractionRing.ModEq`, `IsFractionRing.ModEq.map_div`)**: formulates $m$-integrality and congruence modulo $m \in R$ in any fraction field $K$ over $R$, proves reduced-fraction characterization, ring congruence laws, Chinese remainder theorem (`IsFractionRing.ModEq.mul_of_isRelPrime`), exact equivalence with `PaperLib.RatFunc.IsQLocalAt` and `PaperLib.RatFunc.QModEq` over `Polynomial R` (`IsFractionRing.isQLocalAt_polynomial_iff`, `IsFractionRing.modEq_polynomial_iff_qModEq`), and specialization of fraction congruences along ring homomorphisms $\varphi : R \to S$ (`IsFractionRing.ModEq.map_div`).

**Main declarations**

- `RatFunc.isQLocalAt_iff_isCoprime_denom`, `RatFunc.qModEq_iff_isCoprime_denom_and_dvd_num`
- `RatFunc.modResidue`, `RatFunc.qModEq_iff_modResidue_eq`
- `RatFunc.QModEq.mul_left_of_isCoprime`, `RatFunc.qModEq_prod_of_pairwise_isCoprime`, `RatFunc.QModEq.mul_pow_of_isCoprime`
- `IsFractionRing.IsModIntegral`, `IsFractionRing.ModEq`, `IsFractionRing.ModEq.mul_of_isRelPrime`
- `IsFractionRing.isQLocalAt_polynomial_iff`, `IsFractionRing.modEq_polynomial_iff_qModEq`
- `IsFractionRing.ModEq.map_div`, `IsFractionRing.ModEq.map_div_of_isRelPrime_mul`

**Sources**: [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Sun 2011](https://doi.org/10.1007/s11425-011-4302-x), *Super congruences and Euler numbers*; [Long 2011](https://doi.org/10.2140/pjm.2011.249.405), *Hypergeometric evaluation identities and supercongruences*; [Lehmer 1938](https://doi.org/10.2307/1968791), *On Congruences Involving Bernoulli Numbers and the Quotients of Fermat and Wilson*


### Truncated Simplex Multi-Sums and Base-$n$ Convolution Factorization

`PaperLib.NumberTheory.Supercongruence.TupleSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Supercongruence/TupleSum.lean) · 34 public theorems · 3 definitions · 750 lines

This module develops finite multi-index simplex summation and Lucas-type base-$n$ convolution factorization over commutative semirings and fields:

1. **Simplex index finsets and slice decomposition** (`Finset.natSimplexLe`, `Finset.natSimplexEq`, `Finset.natSimplexLe_eq_biUnion_natSimplexEq`, `Finset.sum_natSimplexLe_eq_sum_range_natSimplexEq`): models the integer $t$-simplex $\{x : \mathrm{Fin}\,t \to \mathbb{N} \mid \sum_i x_i \le m\}$ and its homogeneous slices $\{x : \mathrm{Fin}\,t \to \mathbb{N} \mid \sum_i x_i = m\}$, together with coordinate-peeling recursions and explicit nested-range triple ($t = 3$) and quadruple ($t = 4$) sum formulas (`Finset.sum_natSimplexLe_three`, `Finset.sum_natSimplexLe_four`).
2. **Recursive iterated simplex convolution** (`Finset.iteratedSimplexEqSum`, `Finset.sum_natSimplexEq_prod_eq_iteratedSimplexEqSum`): identifies homogeneous simplex product sums $\sum_{x_1 + \cdots + x_t = m} \prod_i f(x_i)$ with the $(t - 1)$-fold nested convolution sum.
3. **Truncated simplex collapse** (`Finset.sum_natSimplexLe_eq_pow`, `Finset.sum_natSimplexLe_sub_one_eq_pow`, `Finset.sum_natSimplexLe_sub_one_eq_pow_of_mod_eq_one`): when $t M \le m$ and $c(k) = 0$ for $M < k \le m$, the simplex sum $\sum_{\sum_i x_i \le m} \prod_i c(x_i)$ collapses to the pure power $(\sum_{k=0}^M c(k))^t$.
4. **Base-$n$ simplex convolution factorization and divisor-vanishing transfer** (`Finset.sum_natSimplexEq_mul_add_of_lt`, `Finset.sum_natSimplexEq_mul_add`, `Finset.sum_natSimplexEq_mul_add_eq_iteratedSimplexEqSum`, `Finset.sum_natSimplexEq_mul_add_of_div`, `Finset.sum_natSimplexLe_eq_zero_of_dvd`): under the carry-free vanishing window $c(r) = 0$ for $\lfloor (n - 1)/d \rfloor < r < n$ ($t \le d$) and base-$n$ Lucas multiplicativity $c(l n + r) = c(l n) c(r)$ ($0 \le r < n$), the homogeneous slice sum at $l n + k$ factors into the remainder slice sum at $k$ times the dilated quotient slice sum at $l$, transferring simplex vanishing from any divisor $m \mid n$ up to $n$.

**Main declarations**

- `Finset.natSimplexLe`, `Finset.natSimplexEq`, `Finset.iteratedSimplexEqSum`
- `Finset.natSimplexLe_eq_biUnion_natSimplexEq`, `Finset.sum_natSimplexLe_eq_sum_range_natSimplexEq`, `Finset.sum_natSimplexEq_prod_eq_iteratedSimplexEqSum`
- `Finset.sum_natSimplexLe_three`, `Finset.sum_natSimplexLe_prod_three`, `Finset.sum_natSimplexLe_four`, `Finset.sum_natSimplexLe_prod_four`
- `Finset.sum_natSimplexLe_eq_pow`, `Finset.sum_natSimplexLe_sub_one_eq_pow`, `Finset.sum_natSimplexLe_sub_one_eq_pow_of_mod_eq_one`
- `Finset.sum_natSimplexEq_mul_add_of_lt`, `Finset.sum_natSimplexEq_mul_add`, `Finset.sum_natSimplexEq_mul_add_eq_iteratedSimplexEqSum`, `Finset.sum_natSimplexEq_mul_add_of_div`, `Finset.sum_natSimplexEq_mul_add_eq_iteratedSimplexEqSum_of_div`
- `Finset.sum_natSimplexLe_eq_zero_of_dvd_of_lt`, `Finset.sum_natSimplexLe_eq_zero_of_dvd`, `Finset.sum_natSimplexLe_eq_zero_of_dvd_of_div`
- `Finset.exists_rat_sum_natSimplexEq_mul_add_ne_zero`, `Finset.not_sum_natSimplexEq_mul_add_const_one`

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Lehmer 1938](https://doi.org/10.2307/1968791), *On Congruences Involving Bernoulli Numbers and the Quotients of Fermat and Wilson*; [McIntosh 1995](https://doi.org/10.4064/aa-71-4-381-389), *On the converse of Wolstenholme's Theorem*; [Sun 2011](https://doi.org/10.1007/s11425-011-4302-x), *Super congruences and Euler numbers*


### Wolstenholme's and Lehmer's Prime-Power Congruences

`PaperLib.NumberTheory.Supercongruence.Wolstenholme` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Supercongruence/Wolstenholme.lean) · 35 public theorems · 1 definitions · 913 lines

This module establishes the foundational modular-reduction laws, symmetric-polynomial product expansions, Wolstenholme congruences, and Lehmer harmonic/Fermat-quotient congruences:

1. **Prime-power scaling, `QModEq.congr`, and `ZMod` homomorphism laws** (`Rat.QModEq.congr`, `Rat.QModEq.mul_prime_pow_modulus`, `Rat.isModIntegral_div_two_pow`, `Rat.zmodOf_add`, `Rat.zmodOf_sum`, `Rat.zmodOf_natCast_inv`).
2. **Symmetric-polynomial product expansions** (`Rat.qModEq_prod_one_add_mul_prime_sq` and `Rat.qModEq_prod_one_add_mul_prime_cube`): expanding $\prod_i (1 + p a_i)$ modulo $p^2$ and modulo $p^3$ in terms of power sums $\sum_i a_i$ and $\sum_i a_i^2$.
3. **Quadratic harmonic sums and Wolstenholme's congruences** (`NumberTheory.quadraticHarmonic_pred_prime_modEq_zero`, `NumberTheory.quadraticHarmonic_half_pred_prime_modEq_zero`, `NumberTheory.wolstenholme_harmonic_pred_prime_modEq_zero`, `NumberTheory.wolstenholme_choose_modEq`, `NumberTheory.wolstenholme_choose_three`): $H_{p-1}' \equiv H_{(p-1)/2}' \equiv 0 \pmod p$, $H_{p-1} \equiv 0 \pmod{p^2}$, and $\binom{2p-1}{p-1} \equiv 1 \pmod{p^3}$ for primes $p \ge 5$ (with sharpness at $p = 3$).
4. **Lehmer's base-$2$ congruence** (`NumberTheory.two_pow_pred_prime_modEq_harmonic`): expressing $2^{p-1}$ modulo $p^3$ as $1 - \frac{1}{2} p H_{(p-1)/2} + \frac{1}{8} p^2 H_{(p-1)/2}^2$.

**Main declarations**

- `Rat.QModEq.congr`, `Rat.QModEq.mul_prime_pow_modulus`, `Rat.QModEq.cancel_natCast_modulus`, `Rat.zmodOf_add`, `Rat.zmodOf_sum`, `Rat.zmodOf_natCast_inv`: modular congruence and `ZMod` homomorphism utilities.
- `Rat.qModEq_prod_one_add_mul_prime_sq`, `Rat.qModEq_prod_one_add_mul_prime_cube`: second- and third-order symmetric-polynomial expansions for $\prod_{i \in s} (1 + p a_i)$.
- `NumberTheory.quadraticHarmonic`, `NumberTheory.wolstenholme_harmonic_pred_prime_modEq_zero`, `NumberTheory.wolstenholme_choose_modEq`, `NumberTheory.wolstenholme_choose_three`: quadratic harmonic sums and Wolstenholme's congruences.
- `NumberTheory.two_pow_pred_prime_modEq_harmonic`: Lehmer's modulo-$p^3$ congruence for $2^{p-1}$.

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [McIntosh 1995](https://doi.org/10.4064/aa-71-4-381-389), *On the converse of Wolstenholme's Theorem*; [Lehmer 1938](https://doi.org/10.2307/1968791), *On Congruences Involving Bernoulli Numbers and the Quotients of Fermat and Wilson*; [Morley 1894](https://doi.org/10.2307/1967516), *Note on the congruence 2^(4n) == (-1)^n (2n)! / (n!)^2, where 2n + 1 is a prime*


