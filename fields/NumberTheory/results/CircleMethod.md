# Circle Method

Area `PaperLib.NumberTheory.CircleMethod` of DeepMind's PaperLib: 8 modules, 134 public theorems, 26 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `RamanujanSingularSeries/RamanujanSingularDensity` | 40 | Ramanujan Sums, Waring–Goldbach Singular Series, and Hensel Local Solution Density |
| `WaringGoldbach/CircleMethod` | 4 | Hardy–Littlewood Circle Method: Waring's Asymptotic Formula and Positivity |
| `WaringGoldbach/Defs` | 45 | Waring–Goldbach Circle-Method Definitions, Modular Weights, and Singular Integrals |
| `WaringGoldbach/HuaLemma` | 1 | Classical Hua's Lemma for Degree-$k$ Weyl Sums |
| `WaringGoldbach/VinogradovMajorArc` | 14 | Vinogradov's Major-Arc Approximation, Dirichlet Kernel, and Parseval Bounds |
| `WaringGoldbach/VinogradovSingularSeries` | 20 | Vinogradov's Ternary Singular Series and Circle Orthogonality |
| `WaringGoldbach/VinogradovThreePrimes` | 4 | Vinogradov's Three-Primes Asymptotic Formula and Theorem |
| `WaringGoldbach/YaoMeanValue` | 6 | Yao's Major-Arc $L^2$ Mean-Value Estimate for Short-Interval Prime Powers |

### Ramanujan Sums, Waring–Goldbach Singular Series, and Hensel Local Solution Density

`PaperLib.NumberTheory.CircleMethod.RamanujanSingularSeries.RamanujanSingularDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CircleMethod/RamanujanSingularSeries/RamanujanSingularDensity.lean) · 40 public theorems · 8 definitions · 1,221 lines

Flags: 3 formalization caveats

This module develops the circle-method singular-series infrastructure connecting classical Ramanujan trigonometric sums, multiplicative Euler-product factorizations for Waring and Vinogradov's ternary Goldbach singular series, finite additive-character orthogonality for congruence counts, and Hensel lifting stabilization of $p$-adic local solution densities.

**Main definitions**

- `PaperLib.NumberTheory.CircleMethod.ramanujanTrigSum`: transparent complex-valued alias for the canonical integer Ramanujan sum `(ZMod.intRamanujanSum q n : ℂ)`.
- `PaperLib.NumberTheory.CircleMethod.waringSingularTerm`, `PaperLib.NumberTheory.CircleMethod.waringLocalFactor`, and `PaperLib.NumberTheory.CircleMethod.waringSingularSeries`: the $q$-th term $A(q; k, s, N)$ built from `CircleMethod.completeModSum` and `CircleMethod.stdExp`, the local $p$-adic Euler factor $\chi_p(k, s, N) = \sum_{\nu = 0}^{\infty} A(p^\nu; k, s, N)$, and the Waring singular series $\mathfrak{S}(k, s, N) = \sum_{q = 1}^{\infty} A(q; k, s, N)$.
- `PaperLib.NumberTheory.CircleMethod.waringCongruenceCount` and `PaperLib.NumberTheory.CircleMethod.waringNonsingularCount`: the counts of all solutions and nonsingular solutions (having at least one unit coordinate) to $x_1^k + \cdots + x_s^k \equiv N \pmod{q}$.

**Main results**

- `PaperLib.NumberTheory.CircleMethod.ramanujanTrigSum_eq_sum_exp`: trigonometric-sum evaluation $c_q(n) = \sum_{1 \le a \le q,\, \gcd(a, q) = 1} \exp(2 \pi i a n / q)$.
- `PaperLib.NumberTheory.CircleMethod.ramanujanSum_kluyverMobius_multiplicative`: Kluyver's exact Möbius–totient formula (with exact totient divisibility) and coprime multiplicativity of `ramanujanTrigSum`.
- `PaperLib.NumberTheory.CircleMethod.completeModSum_mul_of_coprime`: twisted coprime multiplicativity of `CircleMethod.completeModSum` for all $k \ge 1$ and $q_1, q_2 \in \mathbb{N}$ with $\gcd(q_1, q_2) = 1$.
- `PaperLib.NumberTheory.CircleMethod.waringGoldbach_singularSeries_eulerFactor`: Euler-product factorizations for both Waring singular series (under absolute convergence) and `PaperLib.CircleMethod.vinogradovSingularSeries` (unconditionally), together with the uniform lower bound $1/2 < \mathrm{Re}(\mathfrak{S}_3(N))$ for all odd $N$.
- `PaperLib.NumberTheory.CircleMethod.waringCongruenceCount_div_eq_sum_divisors`: finite orthogonality identity $M_q(k, s; N) / q^{s - 1} = \sum_{d \mid q} A(d; k, s, N)$.
- `PaperLib.NumberTheory.CircleMethod.singularFactor_eq_henselLocalSolutionDensity`: identification of the local Euler factor $\chi_p(k, s, N)$ as the limit of congruence densities $M_{p^\nu}(k, s; N) / (p^\nu)^{s - 1}$, constant nonsingular density when $p \nmid k$, and general Hensel lifting lower bound yielding $\mathrm{Re}(\chi_p(k, s, N)) > 0$ from a nonsingular solution modulo $p^{2 v_p(k) + 1}$.

**Sources**: [Hardy & Littlewood 1922](https://doi.org/10.1007/bf01482074), *Some problems of 'Partitio Numerorum': IV. The singular series in Waring's Problem and the value of the number G(k)*; [Cohen 1949](https://doi.org/10.1215/s0012-7094-49-01607-5), *An extension of Ramanujan’s sum*; [Apostol 1972](https://doi.org/10.2140/pjm.1972.41.281), *Arithmetical properties of generalized Ramanujan sums*; [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Nathanson 1996](https://doi.org/10.1007/978-1-4757-3845-2), *Additive Number Theory*; [Davenport & Browning 2005](https://doi.org/10.1017/cbo9780511542893), *Analytic Methods for Diophantine Equations and Diophantine Inequalities*; [Hua 2009](https://doi.org/10.1090/mmono/013), *Additive Theory of Prime Numbers*; [McCarthy 1986](https://doi.org/10.1007/978-1-4613-8620-9), *Introduction to Arithmetical Functions*


### Hardy–Littlewood Circle Method: Waring's Asymptotic Formula and Positivity

`PaperLib.NumberTheory.CircleMethod.WaringGoldbach.CircleMethod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CircleMethod/WaringGoldbach/CircleMethod.lean) · 4 public theorems · 0 definitions · 958 lines

This module proves the Hardy–Littlewood circle-method asymptotic formula for Waring's problem with $s \ge 2^k + 1$ summands (`PaperLib.CircleMethod.exists_waring_asymptotic`) and deduces its positivity corollary `PaperLib.CircleMethod.exists_waring_large_pos` under standard Lean axioms.

**Main declarations**

- `PaperLib.CircleMethod.exists_waring_asymptotic`: Hardy–Littlewood asymptotic formula $\bigl|R_{s,k}(N) - \frac{\Gamma(1 + 1/k)^s}{\Gamma(s/k)} \mathrm{Re}(\mathfrak{S}_{s,k}(N)) N^{s/k - 1}\bigr| \le C N^{s/k - 1 - \delta}$ for all $k \ge 2$, $s \ge 2^k + 1$, and $N \ge 1$.
- `PaperLib.CircleMethod.exists_waring_large_pos`: every sufficiently large $N$ has $R_{s,k}(N) > 0$ for $k \ge 2$ and $s \ge 2^k + 1$.
- `PaperLib.CircleMethod.waringRepCount_five_two_five_pos`, `PaperLib.CircleMethod.waringRepCount_five_two_four_eq_zero`: non-vacuity and sharpness witnesses for $s = 5$, $k = 2$.

**Literature-linked results**

- *theorem, exact match* — Hardy-Littlewood asymptotic and representability results in the Waring-Goldbach problem (4 declarations; Hua 1938; Kawada & Wooley 2001; Zhao 2014; Kumchev & Wooley 2017)

**Sources**: [Hua 1938](https://doi.org/10.1093/qmath/os-9.1.199), *On Waring's Problem*; [Kawada & Wooley 2001](https://doi.org/10.1112/plms/83.1.1), *On the Waring-Goldbach Problem for Fourth and Fifth Powers*; [Zhao 2014](https://doi.org/10.1112/plms/pdt072), *On the Waring-Goldbach problem for fourth and sixth powers*; [Kumchev & Wooley 2017](https://doi.org/10.1007/s00605-016-0936-7), *On the Waring–Goldbach problem for seventh and higher powers*; [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Hua 2009](https://doi.org/10.1090/mmono/013), *Additive Theory of Prime Numbers*


### Waring–Goldbach Circle-Method Definitions, Modular Weights, and Singular Integrals

`PaperLib.NumberTheory.CircleMethod.WaringGoldbach.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CircleMethod/WaringGoldbach/Defs.lean) · 45 public theorems · 9 definitions · 787 lines

Flags: 4 formalization caveats

This module defines the foundational objects for the Waring–Goldbach problem of representing large integers as sums of $s$ $k$-th powers of primes (including short-interval variants):

- **Vaughan's multiplicative prime-power weight (`PaperLib.CircleMethod.vaughanWeight`)**: the multiplicative weight $w_k(q)$ governing major-arc and complete-modular-sum estimates, equal to $k p^{-u - 1/2}$ on $p^{k u + 1}$ and $p^{-u - 1}$ on $p^{k u + v}$ ($2 \le v \le k$), with positivity, prime-power evaluation, coprime multiplicativity, and concrete witnesses.
- **Short-interval Weyl threshold (`PaperLib.CircleMethod.weylShortThreshold`)**: the baseline variable count threshold ($2$ for $k = 2$ and $k^2 - k + 1$ for $k \ge 3$).
- **Waring–Goldbach congruence modulus (`PaperLib.CircleMethod.waringGoldbachLocalExp`, `PaperLib.CircleMethod.waringGoldbachMod`)**: the local $p$-adic exponent $\gamma(k, p)$ and Hua's characteristic modulus $K(k) = \prod_{(p - 1) \mid k} p^{\gamma(k, p)}$, with divisibility and concrete evaluations at $k = 2, 3, 4$.
- **Coprime complete modular exponential sums (`PaperLib.CircleMethod.coprimeCompleteModSum`)**: the reduced-residue sum $C^\ast_k(q, a) = \sum_{\gcd(b, q) = 1} e(a b^k / q)$, its totient norm bound, periodicity in $a$, conjugation symmetry, identification with sums over $(\mathbb{Z}/q\mathbb{Z})^\times$, and concrete evaluation at $(k, q, a) = (2, 3, 1)$.
- **Singular series (`PaperLib.CircleMethod.waringGoldbachSingularTerm`, `PaperLib.CircleMethod.waringGoldbachSingularSeries`)**: the $q$-th singular-series term $A(n; q)$ and formal series $\mathfrak{S}_{s,k}(n)$, reality ($A(n; q) \in \mathbb{R}$), and norm bounds.
- **Short-interval discrete singular kernel and singular integral (`PaperLib.CircleMethod.waringGoldbachSingularKernel`, `PaperLib.CircleMethod.waringGoldbachSingularIntegral`)**: continuity, $1$-periodicity, exact evaluation of the singular integral as a finite nonnegative sum over $\sum_{i=1}^s m_i = n$, and nonnegativity for $k \ge 1$.

**Main declarations**

- `PaperLib.CircleMethod.vaughanWeight`, `PaperLib.CircleMethod.vaughanWeight_prime_pow_one`, `PaperLib.CircleMethod.vaughanWeight_prime_pow_gt_one`, `PaperLib.CircleMethod.vaughanWeight_mul_of_coprime`: Vaughan's multiplicative prime-power weight and its algebraic properties.
- `PaperLib.CircleMethod.weylShortThreshold`, `PaperLib.CircleMethod.two_le_weylShortThreshold`: short-interval Weyl threshold.
- `PaperLib.CircleMethod.waringGoldbachLocalExp`, `PaperLib.CircleMethod.waringGoldbachMod`, `PaperLib.CircleMethod.dvd_waringGoldbachMod_of_prime`: Hua's Waring–Goldbach local exponents and modulus.
- `PaperLib.CircleMethod.coprimeCompleteModSum`, `PaperLib.CircleMethod.norm_coprimeCompleteModSum_le`, `PaperLib.CircleMethod.coprimeCompleteModSum_eq_sum_units_zmod`: reduced-residue modular exponential sums.
- `PaperLib.CircleMethod.waringGoldbachSingularTerm`, `PaperLib.CircleMethod.waringGoldbachSingularSeries`, `PaperLib.CircleMethod.waringGoldbachSingularTerm_im_eq_zero`, `PaperLib.CircleMethod.norm_waringGoldbachSingularTerm_le`: Waring–Goldbach singular-series terms, reality, and upper bounds.
- `PaperLib.CircleMethod.waringGoldbachSingularKernel`, `PaperLib.CircleMethod.waringGoldbachSingularIntegral`, `PaperLib.CircleMethod.waringGoldbachSingularIntegral_eq_sum`, `PaperLib.CircleMethod.waringGoldbachSingularIntegral_nonneg`: discrete short-interval singular kernel, singular integral representation, and nonnegativity.

**Literature-linked results**

- *theorem, close match* — Vaughan arithmetic weights, local exponents, moduli, and Weyl short-interval thresholds (22 declarations; Kawada & Wooley 2001; Hua 1938)
- *theorem, exact match* — Coprime complete modulo exponential sums and norm bounds (8 declarations; Hua 1938; Kumchev 2005)
- *theorem, exact match* — Waring-Goldbach singular series, local terms, and singular integral kernels (15 declarations; Hua 1938; Kawada & Wooley 2001)

**Sources**: [Kawada & Wooley 2001](https://doi.org/10.1112/plms/83.1.1), *On the Waring-Goldbach Problem for Fourth and Fifth Powers*; [Hua 1938](https://doi.org/10.1093/qmath/os-9.1.199), *On Waring's Problem*; [Kumchev 2005](https://doi.org/10.4153/cjm-2005-013-3), *On the Waring–Goldbach Problem: Exceptional Sets for Sums of Cubes and Higher Powers*; [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Hua 2009](https://doi.org/10.1090/mmono/013), *Additive Theory of Prime Numbers*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Classical Hua's Lemma for Degree-$k$ Weyl Sums

`PaperLib.NumberTheory.CircleMethod.WaringGoldbach.HuaLemma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CircleMethod/WaringGoldbach/HuaLemma.lean) · 1 public theorems · 4 definitions · 1,014 lines

This module proves classical Hua's mean-value inequality for degree-$k$ Weyl sums $$f_k(\alpha; P) = \sum_{m=1}^P e(\alpha m^k)$$ under standard Lean axioms: for every integer $k \ge 2$ and every $\varepsilon > 0$, there exists $C_{k,\varepsilon} > 0$ such that for all integers $P \ge 1$, $$\int_0^1 |f_k(\alpha; P)|^{2^k}\,d\alpha \le C_{k,\varepsilon} P^{2^k - k + \varepsilon}.$$

**Main declarations**

- `PaperLib.CircleMethod.exists_hua_inequality`: classical Hua's $2^k$-th moment bound for $k \ge 2$.

**Literature-linked results**

- *theorem, exact match* — Hua's mean-value inequality for Weyl exponential sums over primes and integers (1 declaration; Hua 1938)

**Sources**: [Hua 1938](https://doi.org/10.1093/qmath/os-9.1.199), *On Waring's Problem*; [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Hua 2009](https://doi.org/10.1090/mmono/013), *Additive Theory of Prime Numbers*


### Vinogradov's Major-Arc Approximation, Dirichlet Kernel, and Parseval Bounds

`PaperLib.NumberTheory.CircleMethod.WaringGoldbach.VinogradovMajorArc` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CircleMethod/WaringGoldbach/VinogradovMajorArc.lean) · 14 public theorems · 1 definitions · 776 lines

This module provides the analytic, Parseval, Dirichlet-kernel, and Siegel–Walfisz major-arc estimates required for Vinogradov's three-primes asymptotic formula.

**Main declarations**

- `PaperLib.CircleMethod.rpow_log_le_const_mul_rpow`: polynomial-vs-logarithm bound $(\log x)^B \le C x^\delta$.
- `PaperLib.CircleMethod.sum_vonMangoldt_not_coprime_le`, `PaperLib.CircleMethod.sum_vonMangoldt_not_prime_le`: total von Mangoldt weights on integers non-coprime to $q$ and on non-prime prime powers.
- `PaperLib.CircleMethod.integral_zero_one_norm_primeExpSum_sq_le`: Parseval mean-square bound $\int_0^1 |S_N(\alpha)|^2\,d\alpha \le N (\log N)^2$.
- `PaperLib.CircleMethod.dirichletKernel`, `PaperLib.CircleMethod.integral_dirichletKernel_cube`, `PaperLib.CircleMethod.norm_integral_dirichletKernel_cube_tail_le`: the unweighted Dirichlet kernel $v_N(\beta) = \sum_{n=1}^N e(n\beta)$, its exact cubic singular integral $\binom{N-1}{2}$, and its tail estimate on $[-1/2, 1/2] \setminus [-r, r]$.
- `PaperLib.CircleMethod.exists_primeExpSum_majorArc_dirichletKernel_bound`: Siegel–Walfisz major-arc asymptotic for $S_N(a/q + \beta)$ in terms of $\frac{\mu(q)}{\varphi(q)} v_N(\beta)$.

**Literature-linked results**

- *theorem, exact match* — Dirichlet kernel estimates, prime-power corrections, and Vinogradov major-arc bounds (14 declarations; Vinogradov 1985; Ren 2005; Davenport 1980)

**Sources**: [Vinogradov 1985](https://doi.org/10.1007/978-3-642-15086-9_13), *Representation of an Odd Number as the Sum of Three Primes*; [Ren 2005](https://doi.org/10.1360/03ys0341), *On exponential sums over primes and application in Waring-Goldbach problem*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Vinogradov's Ternary Singular Series and Circle Orthogonality

`PaperLib.NumberTheory.CircleMethod.WaringGoldbach.VinogradovSingularSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CircleMethod/WaringGoldbach/VinogradovSingularSeries.lean) · 20 public theorems · 3 definitions · 780 lines

Flags: 1 formalization caveat

This module establishes the complex Farey major/minor arc dissection on $[0, 1]$, defines Vinogradov's ternary prime singular-series terms $B(q, N) = \frac{\mu(q)^3}{\varphi(q)^3} c_q(N)$ and series $\mathfrak{S}_3(N) = \sum_{q=1}^\infty B(q, N)$ with vanishing at even $N$ and uniform positivity $\frac{1}{2} < \mathrm{Re}(\mathfrak{S}_3(N))$ for odd $N$, and proves the circle orthogonality identity for the weighted ternary Goldbach representation count $R_3(N)$.

**Main declarations**

- `PaperLib.CircleMethod.integral_zero_one_eq_farey_decomp_complex`: complex $[0, 1]$ Farey major/minor arc integral dissection for continuous $1$-periodic functions.
- `PaperLib.CircleMethod.vinogradovSingularTerm`, `PaperLib.CircleMethod.vinogradovSingularSeries`: ternary prime singular-series terms and series, with Euler-product vanishing at even $N$ (`PaperLib.CircleMethod.vinogradovSingularSeries_eq_zero_of_even`) and uniform lower bound (`PaperLib.CircleMethod.half_lt_vinogradovSingularSeries_of_odd`).
- `PaperLib.CircleMethod.vonMangoldtTernaryCount`, `PaperLib.CircleMethod.vonMangoldtTernaryCount_eq_integral`: weighted ternary Goldbach count $R_3(N)$ and its circle integral identity.

**Literature-linked results**

- *theorem, exact match* — Integral representation of the von Mangoldt ternary representation count (5 declarations; Vinogradov 1985; Davenport 1980)
- *theorem, exact match* — Farey dissection and positivity/convergence of Vinogradov's ternary singular series (15 declarations; Vinogradov 1985; Ren 2005)

**Sources**: [Vinogradov 1985](https://doi.org/10.1007/978-3-642-15086-9_13), *Representation of an Odd Number as the Sum of Three Primes*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Ren 2005](https://doi.org/10.1360/03ys0341), *On exponential sums over primes and application in Waring-Goldbach problem*; [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Vinogradov's Three-Primes Asymptotic Formula and Theorem

`PaperLib.NumberTheory.CircleMethod.WaringGoldbach.VinogradovThreePrimes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CircleMethod/WaringGoldbach/VinogradovThreePrimes.lean) · 4 public theorems · 0 definitions · 707 lines

This module proves Vinogradov's three-primes asymptotic formula for the weighted ternary Goldbach representation count $$R_3(N) = \sum_{\substack{1 \le n_1, n_2, n_3 \le N \\ n_1 + n_2 + n_3 = N}} \Lambda(n_1)\Lambda(n_2)\Lambda(n_3)$$ and deduces Vinogradov's three-primes theorem under standard Lean axioms: every sufficiently large odd integer is a sum of three primes.

**Main declarations**

- `PaperLib.CircleMethod.exists_vinogradov_three_primes_asymptotic`: Vinogradov's asymptotic formula $\bigl|R_3(N) - \frac{1}{2}\mathrm{Re}(\mathfrak{S}_3(N)) N^2\bigr| \le C N^2 (\log N)^{-A}$.
- `PaperLib.CircleMethod.exists_odd_eq_add_three_primes`: Vinogradov's three-primes theorem for all sufficiently large odd integers, accompanied by `PaperLib.CircleMethod.nine_eq_three_add_three_add_three` and `PaperLib.CircleMethod.not_odd_eq_add_three_primes_of_le_five`.

**Literature-linked results**

- *theorem, exact match* — Vinogradov's three-primes asymptotic and representability of sufficiently large odd integers (4 declarations; Vinogradov 1985; Ren 2005)

**Sources**: [Vinogradov 1985](https://doi.org/10.1007/978-3-642-15086-9_13), *Representation of an Odd Number as the Sum of Three Primes*; [Ren 2005](https://doi.org/10.1360/03ys0341), *On exponential sums over primes and application in Waring-Goldbach problem*; [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*


### Yao's Major-Arc $L^2$ Mean-Value Estimate for Short-Interval Prime Powers

`PaperLib.NumberTheory.CircleMethod.WaringGoldbach.YaoMeanValue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CircleMethod/WaringGoldbach/YaoMeanValue.lean) · 6 public theorems · 1 definitions · 1,329 lines

This module formalizes Yao's major-arc $L^2$ mean-value theorem for short-interval prime-power exponential sums, proving:

- **Twisted Vaughan-weight mean bound (`PaperLib.CircleMethod.sum_vaughanWeight_sq_mul_le`)**: for every degree $k \ge 1$, the multiplicative sum $\sum_{1 \le q \le M} w_k(q)^2 (2k)^{\omega(q)}$ is bounded by $C (\log(M + 2))^{c_0}$ for all $M \ge 1$, obtained via coprime multiplicativity, a finite Euler product over `Nat.primesLE M`, exponential majorization, and an explicit Mertens reciprocal-prime bound.
- **Short-interval modular prime-pair count (`PaperLib.CircleMethod.card_prime_pairs_pow_modEq_le`)**: for $k \ge 1$, $q \ge 1$, and $2 \le x$, $q \le y \le x$, the number of prime pairs $(p_1, p_2) \in ((\lfloor x \rfloor_+, \lfloor x + y \rfloor_+] \cap \mathbb{P})^2$ satisfying $p_1^k \equiv p_2^k \pmod q$ is at most $4 (2k)^{\omega(q)} y^2 / q$, proved via the Chinese remainder theorem on $(\mathbb{Z}/q\mathbb{Z})^\times$ and cyclicity of $(\mathbb{Z}/p^e\mathbb{Z})^\times$ (for odd $p$) and $(\mathbb{Z}/2^e\mathbb{Z})^\times / \langle -1 \rangle$ (for $p = 2$).
- **Discrete reduced-residue $L^2$ estimate (`PaperLib.CircleMethod.sum_coprime_norm_primeShortExpSum_sq_le`)**: combining discrete Fourier orthogonality modulo $q$ with the prime-pair count bounds $\sum_{\gcd(a, q) = 1} |S_k(x, y; a/q + \beta + \gamma)|^2$ by $4 y^2 (\log(2x))^2 (2k)^{\omega(q)}$ uniformly in $\beta, \gamma \in \mathbb{R}$.
- **Yao's major-arc $L^2$ mean-value theorem (`PaperLib.CircleMethod.yao_majorArc_l2_meanValue_log`, `PaperLib.CircleMethod.yao_majorArc_l2_meanValue`, `PaperLib.CircleMethod.yao_majorArc_l2_meanValue_setIntegral_Icc`)**: integrating the $L^2$ major-arc kernel $(1 + D |\alpha - a/q|)^{-1}$ over $[a/q - 1, a/q + 1]$ in both exact $\log(1 + D)$ and logarithmic-power $(\log x)^{c_0}$ forms.

**Main declarations**

- `PaperLib.CircleMethod.sum_vaughanWeight_sq_mul_le`: upper bound $\sum_{1 \le q \le M} w_k(q)^2 (2k)^{\omega(q)} \le C (\log(M + 2))^{c_0}$.
- `PaperLib.CircleMethod.card_prime_pairs_pow_modEq_le`: prime-pair congruence count $\#\{(p_1, p_2) \in P^2 : p_1^k \equiv p_2^k \pmod q\} \le 4 (2k)^{\omega(q)} y^2 / q$.
- `PaperLib.CircleMethod.sum_coprime_norm_primeShortExpSum_sq_le`: reduced-residue $L^2$ exponential sum bound $\sum_{1 \le a \le q,\, \gcd(a, q) = 1} |S_k(x, y; a/q + \beta + \gamma)|^2 \le 4 y^2 (\log(2x))^2 (2k)^{\omega(q)}$.
- `PaperLib.CircleMethod.yao_majorArc_l2_meanValue_log`, `PaperLib.CircleMethod.yao_majorArc_l2_meanValue`, `PaperLib.CircleMethod.yao_majorArc_l2_meanValue_setIntegral_Icc`: Yao's major-arc $L^2$ mean-value bounds for interval and set integrals.

**Literature-linked results**

- *theorem, exact match* — Major-arc L^2 mean-value estimates for prime power exponential sums in short intervals (6 declarations; Yao 2018; Li & Yao 2021; Huang 2016; Zhao 2014)

**Sources**: [Yao 2018](https://doi.org/10.1007/s11139-017-9918-1), *Bombieri-type theorems for exponential sums over primes in short intervals and its application*; [Li & Yao 2021](https://doi.org/10.1007/s00209-020-02649-8), *Exponential sums over cubes of primes in short intervals and its applications*; [Huang 2016](https://doi.org/10.1112/s0025579315000352), *Exponential sums over primes in short intervals and an application to the Waring-Goldbach problem*; [Zhao 2014](https://doi.org/10.1112/plms/pdt072), *On the Waring-Goldbach problem for fourth and sixth powers*; [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


