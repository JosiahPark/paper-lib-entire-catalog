# Lucas Lehmer

Area `PaperLib.NumberTheory.LucasLehmer` of DeepMind's PaperLib: 10 modules, 239 public theorems, 20 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArchimedeanCyclotomic` | 27 | Archimedean Euler-Totient Lower Bounds, Lehmer Heights, and Logarithmic-Form Reduction |
| `CyclotomicSymmetry` | 15 | Symmetries, Discriminant Dichotomy, and Low-Index Cyclotomic Lehmer Evaluations |
| `DicksonFiber` | 17 | Vieta--Lucas Polynomials over Prime Fields and Legendre Fibers |
| `IntrinsicDivisor` | 50 | Intrinsic Prime Divisors and Cyclotomic Bounds for Lucas and Lehmer Sequences |
| `LogarithmicFormBound` | 10 | Linear Forms in Two Logarithms and Explicit Finite Upper Bounds on Defective Indices |
| `LucasNumber` | 50 | Classical Lucas Numbers, Product-to-Sum Identities, and Golden-Ratio Bounds |
| `MediumIndexElimination` | 30 | Cyclotomic Binary Forms, Thue and Elliptic Reductions, and Medium-Index Elimination |
| `ModPrime` | 24 | Lucas Sequences Modulo Odd Primes, Rank of Appearance, and Somer's Criterion |
| `StrongDivisibility` | 6 | Strong Divisibility of Lucas Sequences of the First Kind |
| `TwoPowIterates` | 10 | Dyadic Iterates of Companion Lucas Sequences and Fermat Divisibility |

### Archimedean Euler-Totient Lower Bounds, Lehmer Heights, and Logarithmic-Form Reduction

`PaperLib.NumberTheory.LucasLehmer.ArchimedeanCyclotomic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LucasLehmer/ArchimedeanCyclotomic.lean) · 27 public theorems · 2 definitions · 1,380 lines

Unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), this module develops four quantitative tools for cyclotomic Lehmer numbers $\phi_n(\alpha, \beta)$:

1. **Complex Lehmer root-ratio heights**: for `[IsLehmerPair ζ η c₁ c₂]` with $c_1 (c_1 - 4 c_2) < 0$, gives $|c_2| \ge 2$, $|\zeta| \ge \sqrt{2}$, $\log |\zeta| \ge \frac{1}{2} \log 2$, $[\mathbb{Q}(\zeta / \eta) : \mathbb{Q}] = 2$, $M(\zeta / \eta) = |c_2|$, and $h(\zeta / \eta) = \log |\zeta|$.
2. **Unified effective Lehmer-height lower bound**: defines `lehmerHeightLowerBound` combining sharp degree-$1$ ($\log 2$) and degree-$2$ ($\frac{1}{2} \log((1 + \sqrt{5}) / 2)$) bounds with Voutier's theorem ($d \ge 3$), plus the unit-circle degree-$2$ bound $h(\gamma) \ge \log 2 / 2$.
3. **Elementary totient and prime-factor bounds**: $|\{d \mid n : \mu(n / d) = \pm 1\}| = 2^{\omega(n) - 1}$ ($n \ge 2$), $2^{\omega(n)} \le 2 \sqrt{n}$ ($n \ge 1$), $n / (\omega(n) + 1) \le \varphi(n)$, and $n / (\log n / \log 2 + 1) \le \varphi(n)$ ($n \ge 2$).
4. **Sharp single-form archimedean Euler-totient lower bound on $\log |\phi_n(\alpha, \beta)|$**: reduces $|\phi_n(\alpha, \beta)| \le n$ (and hence no primitive prime divisor of $\widetilde{u}_n(c_1, c_2)$ for $n \ge 5$, $n \ne 6$) to an exponential upper bound on $|n \log(\alpha / \beta) - k \pi i|$ with $|k| \le n + 1$.

**Main definitions and results**

- `lehmerHeightLowerBound`, `nearestPeriodIndex`.
- `two_le_natAbs_c2_of_mul_disc_neg`, `sqrt_two_le_norm_zeta_of_mul_disc_neg`, `half_log_two_le_log_norm_zeta_of_mul_disc_neg`, `isAlgebraic_zeta_div_eta`, `natDegree_minpoly_zeta_div_eta_eq_two`, `mahlerMeasure_zeta_div_eta_eq`, `absLogHeight_zeta_div_eta_eq`, `lehmerHeightLowerBound_pos`, `lehmerHeightLowerBound_le_absLogHeight`, `half_log_two_le_absLogHeight_of_unitCircle_deg_two`, `card_divisors_moebius_eq_one`, `card_divisors_moebius_eq_neg_one`, `two_pow_card_primeFactors_le_two_mul_sqrt`, `div_card_primeFactors_add_one_le_totient`, `div_log_le_totient`, `abs_two_mul_nearestPeriodIndex_le`, `log_norm_lehmerCyclotomicComplex_ge_of_unitCircle_sharp`, `log_norm_lehmerCyclotomicComplex_ge_of_unitCircle`, `exists_linearForm_le_of_norm_lehmerCyclotomicComplex_le`, `exists_linearForm_le_of_no_primitiveDivisor`.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Voutier 1996](https://doi.org/10.4064/aa-74-1-81-95), *An effective lower bound for the height of algebraic numbers*; [Bilu, Hanrot & Voutier 2001](https://doi.org/10.1515/crll.2001.080), *Existence of primitive divisors of Lucas and Lehmer numbers*


### Symmetries, Discriminant Dichotomy, and Low-Index Cyclotomic Lehmer Evaluations

`PaperLib.NumberTheory.LucasLehmer.CyclotomicSymmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LucasLehmer/CyclotomicSymmetry.lean) · 15 public theorems · 0 definitions · 537 lines

This module develops structural symmetries, the real-versus-unit-circle discriminant dichotomy, low-index closed forms, and the unordered Lucas-pair integrality bridge for the complex and integer cyclotomic evaluations $\phi_n(\alpha, \beta)$ attached to Lehmer pairs (`IsLehmerPair`) and Lucas pairs (`IsLucasPair`), proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **$i$-rotation and sign-flip invariance**: $(i\zeta, i\eta, -c_1, -c_2)$ is a Lehmer pair with $\phi_n(i\gamma, i\delta) = i^{\varphi(n)} \phi_n(\gamma, \delta)$ and $\phi_n(-c_1, -c_2) = (-1)^{\varphi(n)/2} \phi_n(c_1, c_2)$ ($n \ge 3$).
2. **Root-swap symmetry**: $\phi_n(\delta, \gamma) = \phi_n(\gamma, \delta)$ for all $\gamma, \delta \in \mathbb{C}$ and $n \ge 2$.
3. **Discriminant dichotomy**: $c_1 (c_1 - 4 c_2) < 0$ forces $|\eta| = |\zeta| = \sqrt{|c_2|}$, while $c_1 (c_1 - 4 c_2) > 0$ forces strict dominance $|\eta| < |\zeta|$.
4. **Low-index evaluations and Lucas bridge**: explicit formulas for $\phi_n(c_1, c_2)$ at $n \in \{3, 4, 5, 6, 8, 10, 12\}$ and $(\phi_n(P^2, Q) : \mathbb{C}) = \phi_n(\gamma, \delta)$ for arbitrary (unordered) Lucas pairs ($n \ge 3$).

**Main results**

- `PaperLib.NumberTheory.LucasLehmer.isLehmerPair_I_mul`, `PaperLib.NumberTheory.LucasLehmer.lehmerCyclotomicComplex_I_mul`, `PaperLib.NumberTheory.LucasLehmer.lehmerCyclotomicInt_neg_neg`, `PaperLib.NumberTheory.LucasLehmer.natAbs_lehmerCyclotomicInt_neg_neg`.
- `PaperLib.NumberTheory.LucasLehmer.lehmerCyclotomicComplex_comm`.
- `PaperLib.NumberTheory.LucasLehmer.norm_eta_eq_norm_zeta_of_mul_disc_neg`, `PaperLib.NumberTheory.LucasLehmer.norm_eta_lt_norm_zeta_of_mul_disc_pos`.
- `PaperLib.NumberTheory.LucasLehmer.lehmerCyclotomicInt_three`, `PaperLib.NumberTheory.LucasLehmer.lehmerCyclotomicInt_four`, `PaperLib.NumberTheory.LucasLehmer.lehmerCyclotomicInt_five`, `PaperLib.NumberTheory.LucasLehmer.lehmerCyclotomicInt_six`, `PaperLib.NumberTheory.LucasLehmer.lehmerCyclotomicInt_eight`, `PaperLib.NumberTheory.LucasLehmer.lehmerCyclotomicInt_ten`, `PaperLib.NumberTheory.LucasLehmer.lehmerCyclotomicInt_twelve`, `PaperLib.NumberTheory.LucasLehmer.cast_lehmerCyclotomicInt_of_isLucasPair`.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Lehmer 1930](https://doi.org/10.2307/1968235), *An Extended Theory of Lucas' Functions*; [Bilu, Hanrot & Voutier 2001](https://doi.org/10.1515/crll.2001.080), *Existence of primitive divisors of Lucas and Lehmer numbers*


### Vieta--Lucas Polynomials over Prime Fields and Legendre Fibers

`PaperLib.NumberTheory.LucasLehmer.DicksonFiber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LucasLehmer/DicksonFiber.lean) · 17 public theorems · 1 definitions · 737 lines

This module develops the mapping, periodicity, and permutation theory of the Vieta--Lucas polynomials $V_n(X, 1) = D_1(n, 1) = C_n$ over prime fields $\mathbb{F}_p = \mathbb{Z}/p\mathbb{Z}$ for odd primes $p$:

1. **Legendre fibers**: `PaperLib.LucasSequence.legendreFiber p ε` partitions $\mathbb{F}_p \setminus \{2, -2\}$ into $\mathcal{F}_1(p)$ and $\mathcal{F}_{-1}(p)$ according to the quadratic character $\chi_p(x^2 - 4) = \varepsilon \in \{1, -1\}$.
2. **Degenerate values and periodicity**: closed forms $V_n(2, 1) = 2$ and $V_n(-2, 1) = 2 (-1)^n$ over arbitrary commutative rings, prime-index evaluations over $\mathbb{F}_p$, and $(p - \chi_p(x^2 - 4))$-periodicity of $n \mapsto V_n(x, 1)$ whenever $x^2 - 4 \ne 0$ in $\mathbb{F}_p$.
3. **Fiber invariance and bijection**: when $\varepsilon \in \{1, -1\}$ and $\gcd(h, p - \varepsilon) = 1$, every $x \in \mathcal{F}_\varepsilon(p)$ satisfies $U_h(x, 1) \ne 0$ and $V_h(x, 1) \in \mathcal{F}_\varepsilon(p)$, and $x \mapsto V_h(x, 1)$ (equivalently $x \mapsto D_1(h, 1)(x)$) restricts to a bijection on $\mathcal{F}_\varepsilon(p)$.
4. **Nöbauer's permutation theorem**: $x \mapsto V_h(x, 1)$ (and $x \mapsto D_1(h, 1)(x)$) is a bijection on $\mathbb{F}_p$ if and only if $\gcd(h, p^2 - 1) = 1$.
5. **Greatest-common-divisor degree reduction**: for $C \in \mathbb{F}_p$ with $C^2 - 4 \ne 0$ (or $C \in \mathbb{Z}$ with $p \nmid C^2 - 4$), the equation $V_n(x, 1) = C$ in $\mathbb{F}_p$ is solvable if and only if $V_{\gcd(n, p - \chi_p(C^2 - 4))}(x, 1) = C$ is solvable.

**Main declarations**

- `PaperLib.LucasSequence.legendreFiber`, `PaperLib.LucasSequence.legendreFiber_def`, `PaperLib.LucasSequence.mem_legendreFiber_iff`.
- `PaperLib.LucasSequence.lucasV_two_one`, `PaperLib.LucasSequence.lucasV_neg_two_one`, `PaperLib.LucasSequence.lucasV_one_periodic_sub_quadraticChar`, `PaperLib.LucasSequence.lucasV_one_eq_of_modEq`.
- `PaperLib.LucasSequence.lucasU_one_ne_zero_of_mem_legendreFiber`, `PaperLib.LucasSequence.lucasV_one_mem_legendreFiber`, `PaperLib.LucasSequence.lucasV_one_bijOn_legendreFiber`, `PaperLib.LucasSequence.dickson_one_one_bijOn_legendreFiber`.
- `PaperLib.LucasSequence.lucasV_one_bijective_iff_coprime`, `PaperLib.LucasSequence.dickson_one_one_bijective_iff_coprime`.
- `PaperLib.LucasSequence.exists_lucasV_one_eq_iff_gcd`, `PaperLib.LucasSequence.exists_dickson_one_one_eq_iff_gcd`, `PaperLib.LucasSequence.exists_int_dickson_one_one_zmod_eq_iff_gcd`.
- `PaperLib.LucasSequence.not_bijective_dickson_one_one_five_three`, `PaperLib.LucasSequence.lucasV_neg_two_one_five_ne`.

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Chou, Gomez-Calderon & Mullen 1988](https://doi.org/10.1016/0022-314x(88)90006-6), *Value sets of Dickson polynomials over finite fields*; [Bhargava & Zieve 1999](https://doi.org/10.1006/ffta.1998.0221), *Factoring Dickson Polynomials over Finite Fields*; [Akbary & Wang 2005](https://doi.org/10.1090/s0002-9939-05-08220-1), *A generalized Lucas sequence and permutation binomials*


### Intrinsic Prime Divisors and Cyclotomic Bounds for Lucas and Lehmer Sequences

`PaperLib.NumberTheory.LucasLehmer.IntrinsicDivisor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LucasLehmer/IntrinsicDivisor.lean) · 50 public theorems · 3 definitions · 1,393 lines

This module develops the intrinsic-versus-primitive prime divisor theory for the integer and complex cyclotomic evaluations $\phi_n(\alpha, \beta)$ attached to Lucas pairs (`IsLucasPair`) and Lehmer pairs (`IsLehmerPair`), proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Intrinsic vs. primitive prime divisors and coprime factorization**: defines `IsIntrinsicDivisor`, `cyclotomicIntrinsicFactor` ($\Phi_n^{\mathrm{intr}}$), and `cyclotomicPrimitiveFactor` ($\Phi_n^{\mathrm{prim}}$), proves $|\phi_n| = \Phi_n^{\mathrm{intr}} \cdot \Phi_n^{\mathrm{prim}}$ with $\gcd(\Phi_n^{\mathrm{intr}}, \Phi_n^{\mathrm{prim}}) = 1$, and establishes the exact equivalence ($n \ge 3$) between primitive prime divisors of $\widetilde{u}_n$ and prime divisors of $\phi_n$ not dividing $n$.
2. **Carmichael–Ward exact $p$-adic valuations of intrinsic prime divisors**: proves $\kappa(p) = \nu_p(\phi_{\varrho(p)}) = 1$ for every prime $p \ge 5$ dividing $c_1 (c_1 - 4 c_2)$ with $\gcd(p, |c_2|) = 1$, $\nu_p(\phi_n) \le 1$ for every $n \ge 5$, $n \ne 6$, and prime $p \mid n$, uniqueness $p = P^+(n / \gcd(n, 3))$ and $\nu_p(\phi_n) = 1$ for every intrinsic prime divisor when $n \ge 5$, $n \notin \{6, 12\}$ (in particular $n > 12$), and $\Phi_{12}^{\mathrm{intr}} \mid 6$.
3. **Primitive-divisor inequality for Lehmer and Lucas pairs**: proves $|\phi_n| \mid P^+(n / \gcd(n, 3))$ ($n \ge 5$, $n \notin \{6, 12\}$) and $\|\phi_n(\alpha, \beta)\| = |\phi_n| \le n$ ($n \ge 5$, $n \ne 6$) whenever $\widetilde{u}_n(c_1, c_2)$ or $L_n(P, Q)$ admits no primitive prime divisor, together with contrapositive existence criteria and sharpness witnesses.

**Main definitions**

- `PaperLib.NumberTheory.LucasLehmer.IsIntrinsicDivisor`: predicate asserting that $p$ is prime, $(p : \mathbb{Z}) \mid \phi_n(c_1, c_2)$, and $p \mid n$.
- `PaperLib.NumberTheory.LucasLehmer.cyclotomicIntrinsicFactor`: intrinsic prime-power part $\Phi_n^{\mathrm{intr}} = \prod_{p \mid |\phi_n|,\, p \mid n} p^{\nu_p(\phi_n)}$.
- `PaperLib.NumberTheory.LucasLehmer.cyclotomicPrimitiveFactor`: primitive prime-power part $\Phi_n^{\mathrm{prim}} = \prod_{p \mid |\phi_n|,\, p \nmid n} p^{\nu_p(\phi_n)}$.

**Main results**

- `isPrimitiveDivisor_iff_dvd_cyclotomic_not_dvd`, `natAbs_lehmerCyclotomicInt_eq_mul_cyclotomicPrimitiveFactor`, `one_lt_cyclotomicPrimitiveFactor_iff_exists_primitiveDivisor`.
- `lehmerEntryVal_eq_one_of_dvd_disc`, `lehmerEntryVal_eq_one_of_dvd_c1`, `padicValInt_lehmerCyclotomicInt_le_one_of_dvd`, `eq_maxPrimeFac_and_padicValInt_eq_one_of_isIntrinsicDivisor`, `cyclotomicIntrinsicFactor_dvd_maxPrimeFac`, `cyclotomicIntrinsicFactor_twelve_dvd_six`.
- `natAbs_lehmerCyclotomicInt_dvd_maxPrimeFac_of_no_primitiveDivisor`, `natAbs_lehmerCyclotomicInt_le_of_no_primitiveDivisor`, `norm_lehmerCyclotomicComplex_le_of_no_primitiveDivisor`, `norm_lehmerCyclotomicComplex_le_of_no_lucasPrimitiveDivisor`.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Ribenboim 1996](https://doi.org/10.1007/978-1-4612-0759-7), *The New Book of Prime Number Records*; [Ward 1955](https://doi.org/10.2307/1969677), *The Intrinsic Divisors of Lehmer Numbers*; [Bilu, Hanrot & Voutier 2001](https://doi.org/10.1515/crll.2001.080), *Existence of primitive divisors of Lucas and Lehmer numbers*; [Carmichael 1913](https://doi.org/10.2307/1967797), *On the Numerical Factors of the Arithmetic Forms α n ± β n*


### Linear Forms in Two Logarithms and Explicit Finite Upper Bounds on Defective Indices

`PaperLib.NumberTheory.LucasLehmer.LogarithmicFormBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LucasLehmer/LogarithmicFormBound.lean) · 10 public theorems · 1 definitions · 836 lines

Unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), this module combines Laurent's interpolation-determinant lower bound for linear forms in two logarithms `n * log γ - k * π * i` with Voutier's unified Lehmer-height lower bound and the single-form archimedean Euler-totient lower bound on `log |φ_n(α, β)|` to prove an explicit finite upper bound `defectiveIndexBound = 10 ^ 17` on defective indices for all Lehmer and Lucas pairs:

1. **Explicit Laurent lower bounds on the unit circle** (`laurent_unitCircle_log_bound`, `laurent_unitCircle_voutier_bound`, `laurent_lehmer_unitCircle_log_bound`).
2. **Master Euler-totient cancellation and finite upper bound** (`defectiveIndexBound`, `totient_le_of_norm_lehmerCyclotomicComplex_le_general`, `totient_le_of_no_primitiveDivisor_of_mul_disc_neg`, `index_le_twelve_of_no_primitiveDivisor_of_mul_disc_pos`, `index_le_defectiveIndexBound_of_no_primitiveDivisor_of_mul_disc_neg`, `exists_primitiveDivisor_of_gt_defectiveIndexBound`, `exists_isLucasPrimitiveDivisor_of_gt_defectiveIndexBound`).

**Public declarations** (extracted from source; the module docstring lists none)

`laurent_unitCircle_log_bound`, `laurent_unitCircle_voutier_bound`, `laurent_lehmer_unitCircle_log_bound`, `defectiveIndexBound`, `defectiveIndexBound_def`, `totient_le_of_norm_lehmerCyclotomicComplex_le_general`, `totient_le_of_no_primitiveDivisor_of_mul_disc_neg`, `index_le_twelve_of_no_primitiveDivisor_of_mul_disc_pos`, `index_le_defectiveIndexBound_of_no_primitiveDivisor_of_mul_disc_neg`, `exists_primitiveDivisor_of_gt_defectiveIndexBound`, `exists_isLucasPrimitiveDivisor_of_gt_defectiveIndexBound`

**Sources**: [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Laurent, Mignotte & Nesterenko 1995](https://doi.org/10.1006/jnth.1995.1141), *Formes linéaires en deux logarithmes et déterminants d'interpolation*; [Voutier 1996](https://doi.org/10.4064/aa-74-1-81-95), *An effective lower bound for the height of algebraic numbers*; [Bilu, Hanrot & Voutier 2001](https://doi.org/10.1515/crll.2001.080), *Existence of primitive divisors of Lucas and Lehmer numbers*


### Classical Lucas Numbers, Product-to-Sum Identities, and Golden-Ratio Bounds

`PaperLib.NumberTheory.LucasLehmer.LucasNumber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LucasLehmer/LucasNumber.lean) · 50 public theorems · 0 definitions · 890 lines

This module extends the foundational `Nat.lucas` API from `PaperLib.Data.Nat.Zeckendorf` and `PaperLib.NumberTheory.Additive.LucasRepresentation.Basic`, together with `LinearRecurrence.lucasV` from `PaperLib.Algebra.LinearRecurrence.Lucas`, with the algebraic, sandwich, and analytic infrastructure for classical Lucas numbers $L_0 = 2$, $L_1 = 1$, $L_{n+2} = L_n + L_{n+1}$:

- order/injectivity characterizations on $\mathbb{N}_{\ge 1}$, global injectivity on $\mathbb{N}$, partial-sum formulas, and specialization of the second-kind Lucas sequence `LinearRecurrence.lucasV 1 (-1)` over any commutative ring (re-exporting linear growth $n \le L_n$ from `PaperLib.NumberTheory.Additive.LucasRepresentation.Basic`);
- companion linear identities relating $L_n$ and $F_n$ (`5 * F_{n+1} = L_n + L_{n+2}`, `2 * L_{n+1} = 5 * F_n + L_n`, `L_n = F_{n-1} + F_{n+1}`), the Lucas Cassini identity $L_{n+1}^2 - L_n L_{n+2} = -5(-1)^n$, and $\gcd(F_n, L_n) \mid 2$;
- difference-indexed product-to-sum identities $L_m L_n = L_{m+n} + (-1)^m L_{n-m}$ and $5 F_m F_n = L_{m+n} - (-1)^m L_{n-m}$ ($m \le n$), symmetric addition formulas, and multi-step Lucas recurrences;
- sharp consecutive Fibonacci--Lucas sandwich inequalities $F_{n+1} < L_n < F_{n+2}$ ($n \ge 3$), $F_{m+n+1} < L_m L_n < F_{m+n+2}$ ($2 \le m \le n$, $(m, n) \notin \{(2, 2), (2, 4)\}$), and $L_{m+n-4} < F_m F_n < L_{m+n-3}$ ($3 \le m \le n$, $(m, n) \neq (3, 3)$), together with explicit boundary witnesses;
- Binet's trace formula $L_n = \varphi^n + \psi^n$ and two-sided exponential and logarithmic bounds in powers of both the golden ratio $\varphi$ and the absolute conjugate $|\psi| = \varphi^{-1}$.

**Main declarations**

- `PaperLib.Nat.lucas_le_lucas`, `PaperLib.Nat.lucas_lt_lucas_iff`, `PaperLib.Nat.lucas_eq_lucas_iff`, `PaperLib.Nat.lucas_injective`, `PaperLib.Nat.lucas_succ_eq_sum_range_add_one`, `PaperLib.Nat.sum_range_succ_lucas`: monotonicity on `Set.Ici 1`, global injectivity on `ℕ`, and partial sums (re-exporting `Nat.lucas`, `Nat.lucas_def`, `Nat.lucas_pos`, `Nat.lucas_lt_lucas_succ`, and `Nat.lucas_strictMonoOn` from `PaperLib.Data.Nat.Zeckendorf` and `PaperLib.Nat.self_le_lucas` from `PaperLib.NumberTheory.Additive.LucasRepresentation.Basic`).
- `PaperLib.LinearRecurrence.lucasV_one_neg_one_eq_lucas`, `PaperLib.LinearRecurrence.isSolution_orderTwo_lucas`: identification of `lucasV 1 (-1)` with `Nat.lucas` over any commutative ring.
- `PaperLib.Nat.lucas_succ_eq_fib_add_fib`, `PaperLib.Nat.lucas_eq_fib_sub_one_add_fib_succ`, `PaperLib.Nat.two_mul_fib_succ_eq_fib_add_lucas`, `PaperLib.Nat.two_mul_lucas_succ_eq_five_mul_fib_add_lucas`, `PaperLib.Nat.five_mul_fib_succ_eq_lucas_add_lucas`, `PaperLib.Nat.lucas_succ_sq_sub_lucas_mul`, `PaperLib.Nat.gcd_fib_lucas_dvd_two`: companion, Cassini, and greatest-common-divisor identities (re-exporting `Nat.fib_two_mul_eq_fib_mul_lucas`, `Nat.lucas_sq_sub_five_mul_fib_sq`, and `Nat.lucas_two_mul_intCast` from `PaperLib.Data.Nat.Zeckendorf`).
- `PaperLib.Nat.lucas_mul_lucas_intCast`, `PaperLib.Nat.five_mul_fib_mul_fib_intCast`, `PaperLib.Nat.two_mul_lucas_add_eq`, `PaperLib.Nat.two_mul_fib_add_eq`, `PaperLib.Nat.five_mul_lucas_eq_lucas_add_three_add_two_mul`, `PaperLib.Nat.lucas_add_four_eq_five_mul_lucas_add_three_mul`: product-to-sum identities and multi-step Lucas recurrences.
- `PaperLib.Nat.fib_succ_lt_lucas`, `PaperLib.Nat.lucas_lt_fib_add_two`, `PaperLib.Nat.fib_add_succ_lt_lucas_mul_lucas`, `PaperLib.Nat.lucas_mul_lucas_lt_fib_add_two`, `PaperLib.Nat.lucas_add_sub_four_lt_fib_mul_fib`, `PaperLib.Nat.fib_mul_fib_lt_lucas_add_sub_three`: consecutive Fibonacci--Lucas sandwich inequalities.
- `PaperLib.Real.coe_lucas_eq`, `PaperLib.Real.coe_fib_eq_div_sub`, `PaperLib.Real.abs_goldenConj_eq_inv_goldenRatio`, `PaperLib.Real.abs_goldenConj_zpow_neg`, `PaperLib.Real.log_abs_goldenConj`, `PaperLib.Nat.goldenRatio_zpow_sub_one_le_lucas`, `PaperLib.Nat.lucas_le_two_mul_goldenRatio_pow`, `PaperLib.Nat.lucas_le_goldenRatio_pow_add_one`, `PaperLib.Nat.lucas_isTheta_goldenRatio_pow`, `PaperLib.Nat.log_lucas_ge`, `PaperLib.Nat.log_lucas_le`, `PaperLib.Nat.abs_goldenConj_zpow_le_fib`, `PaperLib.Nat.fib_le_abs_goldenConj_zpow`, `PaperLib.Nat.abs_goldenConj_zpow_le_lucas`, `PaperLib.Nat.lucas_le_abs_goldenConj_zpow`: Binet's formula and golden-ratio / conjugate-power bounds.

**Sources**: [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Lehmer 1930](https://doi.org/10.2307/1968235), *An Extended Theory of Lucas' Functions*; [McDaniel 1991](https://doi.org/10.1080/00150517.1991.12429452), *The G.C.D. in Lucas Sequences and Lehmer Number Sequences*; [Ribenboim & McDaniel 1996](https://doi.org/10.1006/jnth.1996.0068), *The Square Terms in Lucas Sequences*


### Cyclotomic Binary Forms, Thue and Elliptic Reductions, and Medium-Index Elimination

`PaperLib.NumberTheory.LucasLehmer.MediumIndexElimination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LucasLehmer/MediumIndexElimination.lean) · 30 public theorems · 10 definitions · 1,362 lines

Following Bilu–Hanrot–Voutier (*J. Reine Angew. Math.* **539** (2001), 75–122, §§4–6), this module develops under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) the general homogeneous cyclotomic binary Thue form $F_n(u, v)$, explicit cubic and quartic cyclotomic forms for $\varphi(n) \in \{6, 8\}$, and unconditional medium-index primitive divisor eliminations:

1. **General cyclotomic binary Thue form**: `cyclotomicBinaryForm` ($F_n(u, v)$ of degree $\varphi(n)/2$), homogeneity (`cyclotomicBinaryForm_homog`), Lehmer evaluation $\phi_n(c_1, c_2) = F_n(c_1 - 2 c_2, c_2)$ ($n \ge 3$), odd-doubling symmetry `cyclotomicBinaryForm_two_mul_of_odd`, and `thue_reduction_of_no_primitiveDivisor`.
2. **Explicit cubic and quartic forms ($\varphi(n) \in \{6, 8\}$)**: concrete `PaperLib.BinaryCubicForm ℤ` forms for $n \in \{7, 9, 14, 18\}$ (discriminants $49$ and $81$), `PaperLib.BinaryQuarticForm ℤ` forms for $n \in \{15, 16, 20, 24, 30\}$, and exact evaluations `lehmerCyclotomicInt_{seven,nine,fourteen,eighteen,fifteen,sixteen,twenty,twentyFour,thirty}`.
3. **Unconditional eliminations**: complete elimination at $n = 16$ (`exists_primitiveDivisor_sixteen`, `exists_isLucasPrimitiveDivisor_sixteen`); complete classification of $8$-defective Lucas pairs with $P > 0$ (`(1, 2)`, `(2, 7)`); complete unit-case classification at $n = 9, 18$ via Ljunggren–Tzanakis's cubic Thue equation; and modular/quartic eliminations at $n \in \{10, 12, 20, 24\}$.

**Public declarations** (extracted from source; the module docstring lists none)

`cyclotomicBinaryForm`, `cyclotomicBinaryForm_homog`, `cyclotomicBinaryForm_eq_lehmerCyclotomicInt`, `cyclotomicBinaryForm_two_mul_of_odd`, `thue_reduction_of_no_primitiveDivisor`, `cyclotomicCubicFormSeven`, `cyclotomicCubicFormNine`, `cyclotomicCubicFormFourteen`, `cyclotomicCubicFormEighteen`, `disc_cyclotomicCubicFormSeven`, `disc_cyclotomicCubicFormFourteen`, `disc_cyclotomicCubicFormNine`, `disc_cyclotomicCubicFormEighteen`, `cyclotomicQuarticFormFifteen`, `cyclotomicQuarticFormSixteen`, `cyclotomicQuarticFormTwenty`, `cyclotomicQuarticFormTwentyFour`, `cyclotomicQuarticFormThirty`, `lehmerCyclotomicInt_seven`, `lehmerCyclotomicInt_nine`, `lehmerCyclotomicInt_fourteen`, `lehmerCyclotomicInt_eighteen`, `lehmerCyclotomicInt_fifteen`, `lehmerCyclotomicInt_sixteen`, `lehmerCyclotomicInt_twenty`, `lehmerCyclotomicInt_twentyFour`, `lehmerCyclotomicInt_thirty`, `exists_primitiveDivisor_sixteen`, `exists_isLucasPrimitiveDivisor_sixteen`, `not_exists_isLucasPrimitiveDivisor_eight_iff`, `exists_isLucasPrimitiveDivisor_eight_iff`, `natAbs_lehmerCyclotomicInt_nine_eq_one_iff`, `natAbs_lehmerCyclotomicInt_eighteen_eq_one_iff`, `lehmerCyclotomicInt_ten_ne_neg_one`, `lehmerCyclotomicInt_twelve_mod_three_elim`, `lehmerCyclotomicInt_twelve_eq_one_of_even_P`, `lehmerCyclotomicInt_twenty_ne_neg_one_and_neg_five`, `lehmerCyclotomicInt_twentyFour_ne_neg_one_and_two`, `lehmerCyclotomicInt_twentyFour_eq_one_of_even_c2`

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Smart 1998](https://doi.org/10.1017/cbo9781107359994), *The Algorithmic Resolution of Diophantine Equations*; [Cohen 2007](https://doi.org/10.1007/978-0-387-49923-9), *Number Theory*; [Bilu, Hanrot & Voutier 2001](https://doi.org/10.1515/crll.2001.080), *Existence of primitive divisors of Lucas and Lehmer numbers*


### Lucas Sequences Modulo Odd Primes, Rank of Appearance, and Somer's Criterion

`PaperLib.NumberTheory.LucasLehmer.ModPrime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LucasLehmer/ModPrime.lean) · 24 public theorems · 1 definitions · 718 lines

This module develops the arithmetic of two-parameter Lucas sequences $(U_n(P, Q))$ and $(V_n(P, Q))$ modulo odd primes $p \nmid Q$ without coprimality or non-degeneracy assumptions:

1. **Odd-index binomial expansions and prime-index congruences**: over any commutative ring $R$, the scaled odd-index expansions $2^{2s} U_{2s + 1}(P, Q)$ and $2^{2s} V_{2s + 1}(P, Q)$ in terms of $P$ and $D = P^2 - 4 Q$; specialization to commutative rings of prime characteristic $p \ne 2$, yielding $U_p(P, Q) = (P^2 - 4 Q)^{(p - 1) / 2}$ and $V_p(P, Q) = P^p$; and integer and $\mathrm{ZMod}\, p$ congruences involving the Legendre symbol and quadratic character.
2. **Rank of appearance and Carmichael--Lehmer divisibility without coprimality**: vanishing of $U_{p - \varepsilon}(P, Q)$ modulo $p$ when $p \nmid Q$ (where $\varepsilon = \left(\frac{P^2 - 4 Q}{p}\right)$), lower bound $r(p) \ge 2$, the divisibility equivalence $p \mid U_m(P, Q) \iff r(p) \mid m$ for all $m \in \mathbb{N}$ via Cassini--Simson and shifted addition (without assuming $\gcd(P, Q) = 1$ or non-degeneracy), and the rank relations $r(p) \mid p - \varepsilon$, $p \mid D \implies r(p) = p$, and $p \mid P \implies r(p) = 2$.
3. **Somer's parity criterion**: when $p \nmid Q$ and $p \nmid D$, the cofactor $s(p) = (p - \varepsilon) / r(p)$ is even if and only if $\left(\frac{Q}{p}\right) = 1$.
4. **Concrete and sharpness witnesses**: degenerate and non-coprime positive witnesses ($(P, Q, p) = (1, 1, 5)$ and $(2, 2, 5)$), plus sharpness witnesses for $p \nmid D$ at $(2, 1, 5)$ and $p \nmid Q$ at $(1, 5, 5)$.

**Main declarations**

- `PaperLib.LucasSequence.two_pow_mul_lucasU_odd`, `PaperLib.LucasSequence.two_pow_mul_lucasV_odd`, `PaperLib.LucasSequence.lucasU_prime_charP`, `PaperLib.LucasSequence.lucasV_prime_charP`, `PaperLib.LucasSequence.lucasU_prime_zmod'`, `PaperLib.LucasSequence.lucasV_prime_zmod'`, `PaperLib.LucasSequence.lucasU_prime_zmod`, `PaperLib.LucasSequence.lucasV_prime_zmod`, `PaperLib.LucasSequence.int_dvd_lucasU_prime_sub_legendreSym`, `PaperLib.LucasSequence.int_dvd_lucasV_prime_sub`.
- `PaperLib.LucasSequence.lucasU_sub_quadraticChar_eq_zero_zmod`, `PaperLib.LucasSequence.int_dvd_lucasU_sub_legendreSym`, `PaperLib.LucasSequence.two_le_lucasRank_of_prime_not_dvd_Q`, `PaperLib.LucasSequence.zmod_lucasU_eq_zero_iff_lucasRank_dvd`, `PaperLib.LucasSequence.dvd_lucasSeqInt_iff_lucasRank_dvd`, `PaperLib.LucasSequence.int_dvd_lucasU_iff_lucasRank_dvd`, `PaperLib.LucasSequence.lucasRank_dvd_sub_legendreSym`, `PaperLib.LucasSequence.lucasRank_eq_self_of_dvd_disc`, `PaperLib.LucasSequence.lucasRank_eq_two_of_dvd_P`.
- `PaperLib.LucasSequence.two_dvd_sub_legendreSym_div_lucasRank_iff`.
- `PaperLib.LucasSequence.lucasRank_one_one_five`, `PaperLib.LucasSequence.lucasRank_two_two_five`, `PaperLib.LucasSequence.not_two_dvd_sub_legendreSym_div_lucasRank_two_one_five`, `PaperLib.LucasSequence.lucasRank_one_five_five_eq_zero`.

**Sources**: [Ribenboim 1996](https://doi.org/10.1007/978-1-4612-0759-7), *The New Book of Prime Number Records*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Lehmer 1930](https://doi.org/10.2307/1968235), *An Extended Theory of Lucas' Functions*; [Baillie & Wagstaff 1980](https://doi.org/10.1090/s0025-5718-1980-0583518-6), *Lucas Pseudoprimes*; [Williams 1982](https://doi.org/10.2140/pjm.1982.98.477), *A class of primality tests for trinomials which includes the Lucas-Lehmer test*


### Strong Divisibility of Lucas Sequences of the First Kind

`PaperLib.NumberTheory.LucasLehmer.StrongDivisibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LucasLehmer/StrongDivisibility.lean) · 6 public theorems · 0 definitions · 164 lines

This module proves that the Lucas sequence of the first kind $U_n(P, Q)$ over $\mathbb{Z}$ with coprime parameters $\gcd(P, Q) = 1$ satisfies the strong divisibility identity $\gcd(U_m(P, Q), U_n(P, Q)) = |U_{\gcd(m, n)}(P, Q)|$ for all $m, n \in \mathbb{N}$, and hence defines a `PaperLib.StrongDivisibility.IsStrongDivisibilitySeq` whenever $U_n(P, Q) \ne 0$ for all $n \ge 1$ (in particular, whenever $P \ge 2$ and $Q = 1$).

**Main declarations**

- `PaperLib.LucasSequence.isCoprime_lucasU_Q`: for $k \ge 1$ and `IsCoprime P Q`, `IsCoprime (lucasU P Q k) Q`.
- `PaperLib.LucasSequence.isCoprime_lucasU_succ`: for `IsCoprime P Q`, `IsCoprime (lucasU P Q (n + 1)) (lucasU P Q n)`.
- `PaperLib.LucasSequence.gcd_lucasU`: strong divisibility `Int.gcd (lucasU P Q m) (lucasU P Q n) = (lucasU P Q (Nat.gcd m n)).natAbs` for `IsCoprime P Q`.
- `PaperLib.LucasSequence.isStrongDivisibilitySeq_lucasU`: `PaperLib.StrongDivisibility.IsStrongDivisibilitySeq` for non-degenerate `lucasU P Q` with `IsCoprime P Q`.
- `PaperLib.LucasSequence.lucasU_pos_of_pos_one`: positivity $1 \le U_n(P, 1)$ for $P \ge 2$ and $n \ge 1$.
- `PaperLib.LucasSequence.isStrongDivisibilitySeq_lucasU_one`: `PaperLib.StrongDivisibility.IsStrongDivisibilitySeq` for `lucasU P 1` whenever $P \ge 2$.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Ribenboim 1996](https://doi.org/10.1007/978-1-4612-0759-7), *The New Book of Prime Number Records*; [Lehmer 1930](https://doi.org/10.2307/1968235), *An Extended Theory of Lucas' Functions*; [McDaniel 1991](https://doi.org/10.1080/00150517.1991.12429452), *The G.C.D. in Lucas Sequences and Lehmer Number Sequences*


### Dyadic Iterates of Companion Lucas Sequences and Fermat Divisibility

`PaperLib.NumberTheory.LucasLehmer.TwoPowIterates` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LucasLehmer/TwoPowIterates.lean) · 10 public theorems · 2 definitions · 185 lines

Flags: states conjecture(s)

This module studies the dyadic index subsequence $k \mapsto V_{2^k}(P, Q)$ of the companion Lucas sequence (`LinearRecurrence.lucasV`) over an arbitrary commutative ring $R$, proves its quadratic iteration law and pairwise coprimality of the halved iterates $S_k(c)$ when $P = 2 c$ and $Q = 1$, and defines the canonical open converse conjecture `PaperLib.LucasSequence.FermatLucasDivisibilityConjecture : Prop`.

**Main definitions**

- `PaperLib.LucasSequence.halfLucasVTwoPow`: the halved polynomial iterate $S_0(c) = c$, $S_{k+1}(c) = 2 S_k(c)^2 - 1$.
- `PaperLib.LucasSequence.FermatLucasDivisibilityConjecture`: canonical open conjecture asserting that if $n \ge 2$ and `(Nat.fermatNumber n : ℤ) ∣ lucasV 6 1 (2 ^ k)` for some $1 \le k < 2^n - 1$, then `Nat.fermatNumber n` is prime.

**Main results**

- `PaperLib.LucasSequence.lucasV_two_pow_succ`: quadratic recurrence $V_{2^{k+1}}(P, Q) = V_{2^k}(P, Q)^2 - 2 Q^{2^k}$ over any commutative ring $R$.
- `PaperLib.LucasSequence.lucasV_one_two_pow_succ`: unit-norm specialization $V_{2^{k+1}}(P, 1) = V_{2^k}(P, 1)^2 - 2$ over any commutative ring $R$.
- `PaperLib.LucasSequence.lucasV_two_mul_one_two_pow_eq`, `PaperLib.LucasSequence.even_lucasV_one_two_pow`: $V_{2^k}(2 c, 1) = 2 S_k(c)$ and parity of $V_{2^k}(2 c, 1)$ over any commutative ring $R$.
- `PaperLib.LucasSequence.isCoprime_halfLucasVTwoPow`: pairwise coprimality of `halfLucasVTwoPow c m` and `halfLucasVTwoPow c n` ($m < n$) over any commutative ring $R$.
- `PaperLib.LucasSequence.fermatLucasDivisibilityConjecture_iff`, `PaperLib.LucasSequence.fermatNumber_prime_of_dvd_lucasV_six_one`: unfolding equivalence and conditional elimination rule for `FermatLucasDivisibilityConjecture`.

**Literature-linked results**

- *conjecture, exact match* — Statement of the open Fermat-Lucas dyadic divisibility converse conjecture asserting that any Fermat number F_n (n ≥ 2) dividing V_{2^k}(6, 1) for some 1 ≤ k &lt; 2^n - 1 is prime. (1 declaration; Stewart 1977; Baillie & Wagstaff 1980; Williams 1982)

**Sources**: [Ribenboim 1996](https://doi.org/10.1007/978-1-4612-0759-7), *The New Book of Prime Number Records*; [Riesel 1985](https://doi.org/10.1007/978-1-4757-1089-2), *Prime Numbers and Computer Methods for Factorization*; [Stewart 1977](https://doi.org/10.1112/plms/s3-35.3.425), *On Divisors of Fermat, Fibonacci, Lucas, and Lehmer Numbers*; [Baillie & Wagstaff 1980](https://doi.org/10.1090/s0025-5718-1980-0583518-6), *Lucas Pseudoprimes*; [Williams 1982](https://doi.org/10.2140/pjm.1982.98.477), *A class of primality tests for trinomials which includes the Lucas-Lehmer test*; [Lehmer 1930](https://doi.org/10.2307/1968235), *An Extended Theory of Lucas' Functions*; [Warren & Bray 1967](https://doi.org/10.2140/pjm.1967.22.563), *On the square-freeness of Fermat and Mersenne numbers*


