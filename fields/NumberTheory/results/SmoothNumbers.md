# Smooth Numbers

Area `PaperLib.NumberTheory.SmoothNumbers` of DeepMind's PaperLib: 22 modules, 505 public theorems, 79 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Asymptotics` | 17 | Dickman Two-Sided Bounds and Smooth Counting Asymptotics |
| `Basic` | 68 | Smooth Numbers, Powersmoothness, Radical Partitions, and Smooth Reciprocal Sums |
| `BuchstabFunction` | 47 | The Buchstab Function, De Bruijn Convolution Identity, and Limit Theorem |
| `CanfieldErdosPomerance` | 4 | The Canfield–Erdős–Pomerance Smooth Counting Asymptotic |
| `DeBruijn` | 9 | De Bruijn Asymptotics for the Dickman Function and Rankin Polylogarithmic Smooth Counts |
| `Dickman` | 33 | The Dickman--de Bruijn Function, Delay Differential Equation, and Super-Exponential Decay |
| `DivisorTotient` | 21 | Chebyshev--Mertens Prime Sums, Divisor Moments, and Divisor--Totient Second Moments |
| `Ennola` | 18 | Weighted Lattice Simplices and Ennola's Smooth-Number Asymptotic |
| `FriedlanderDensity` | 19 | Semi-Smooth Integers and Friedlander's Density Function |
| `HildebrandLower` | 14 | Hildebrand-Type Dickman Lower Bounds for Completely Multiplicative Functions |
| `Laplace` | 22 | Laplace Transform and Total Integral of the Dickman--de Bruijn Function |
| `Pell` | 40 | `B`-Smooth Rationals, Squarefree Cores, and Smooth Pell Reductions |
| `PomeranceConjecture` | 6 | Pomerance's Conjecture on Smooth Shifted Primes |
| `Rankin` | 36 | Smooth Integer Intervals and Saddle-Point Rankin Upper Bounds |
| `SemiSmooth` | 5 | Quantitative Semi-Smooth Counting Asymptotics |
| `SemiSmoothDiscretization` | 1 | Semi-Smooth Counting Discretization and Simplex Approximation |
| `SemiSmoothLattice` | 13 | Semi-Smooth Prime Lattice Counts and Discrete Simplex Sums |
| `ShiftedPrimeProgression` | 3 | Smooth Shifted Primes in Arithmetic Progressions |
| `ShiftedPrimes` | 75 | Smooth Shifted Primes, Equal-Divisor-Sum Coprime Pairs, and Erdős's Conjectures |
| `SmoothRoughPart` | 28 | Extension API for Smooth and Rough Parts, Divisor-Sum Bounds, and Interval Counting |
| `StormerDensity` | 19 | Størmer Numbers and the Everest–Harman Asymptotic Density Conjecture |
| `UniformAsymptotics` | 7 | Uniform Smooth Counting Asymptotic via Logarithmic Prime-Power Identities |

### Dickman Two-Sided Bounds and Smooth Counting Asymptotics

`PaperLib.NumberTheory.SmoothNumbers.Asymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SmoothNumbers/Asymptotics.lean) · 17 public theorems · 5 definitions · 1,374 lines

This module develops asymptotic and extremal analytic properties of the Dickman--de Bruijn function $\rho$ and $y$-smooth integer counts $\Psi(x, x^{1 / u})$:

- Hildebrand's auxiliary function `dickmanSigmaMinus` ($\sigma_-(u) := u \rho(u)$), its integral formula $\sigma_-(u) = \int_{u - 1}^u \rho(t)\,\mathrm{d}t$ for $u \ge 1$, strict antitonicity on $[1, \infty)$, global `1`-Lipschitz continuity of `dickmanRho`, the elementary Dickman lower bound $\rho(u) \ge c (e / (2 u \log u))^u$ ($u \ge 2$), and de Bruijn's upper bound $\rho(u) \le C (e^3 / (u \log u))^u$ ($u \ge 2$);
- Buchstab's greatest-prime-factor identity `Nat.card_smoothUpToReal_eq_add_sum_Ioc` for `Nat.smoothUpToReal`, the uniform quantitative Dickman--de Bruijn asymptotic $|\Psi(x, x^{1 / u}) - x \rho(u)| \le C_U x / \log x$ on compact $u \in [1, U]$, and the fixed-$u$ limit $\Psi(x, x^{1 / u}) / x \to \rho(u)$ as $x \to \infty$.

**Main declarations**

- `dickmanSigmaMinus`, `dickmanSigmaMinus_eq_integral`, `strictAntiOn_dickmanSigmaMinus`, `abs_dickmanRho_sub_le`: Hildebrand's $\sigma_-(u) = u \rho(u)$ and global `1`-Lipschitz continuity of `dickmanRho`
- `exists_dickmanRho_ge_rpow_div_mul_log`, `exists_dickmanRho_le_rpow_div_mul_log`: two-sided elementary de Bruijn bounds on `dickmanRho` for $u \ge 2$
- `Nat.card_smoothUpToReal_eq_add_sum_Ioc`, `Nat.exists_abs_card_smoothUpToReal_sub_mul_dickmanRho_le`, `Nat.tendsto_card_smoothUpToReal_div_atTop`, `Nat.tendsto_card_filter_smoothNumbers_div_atTop`: Buchstab greatest-prime-factor identity and smooth counting asymptotics

**Literature-linked results**

- *theorem, exact match* — Proves integral monotonicity of u * rho(u), Lipschitz continuity and two-sided de Bruijn exponential bounds for Dickman's rho, and Buchstab smooth counting asymptotics. (17 declarations; Hildebrand & Tenenbaum 1993; Hildebrand 1986; de Bruijn 1951)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Hildebrand & Tenenbaum 1993](https://doi.org/10.5802/jtnb.101), *Integers without large prime factors*; [Hildebrand 1986](https://doi.org/10.1016/0022-314x(86)90013-2), *On the number of positive integers ≤ x and free of prime factors > y*; [de Bruijn 1951](https://doi.org/10.1016/s1385-7258(51)50008-2), *On the Number of Positive Integers ≤ x and Free of Prime Factors > y*


### Smooth Numbers, Powersmoothness, Radical Partitions, and Smooth Reciprocal Sums

`PaperLib.NumberTheory.SmoothNumbers.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SmoothNumbers/Basic.lean) · 68 public theorems · 7 definitions · 709 lines

This module develops foundational arithmetic properties of $B$-smooth, $B_1$-powersmooth, and $R$-radical-smooth natural numbers on top of `Mathlib.NumberTheory.SmoothNumbers` and `TauCeti.NumberTheory.LcmUpto`, following:

- $B$-smooth positive integers `Nat.smoothNumbers (B + 1)` characterized via prime divisors, `Nat.primesLE B`, `Nat.factoredNumbers`, and the greatest prime factor `Nat.maxPrimeFac`;
- $B_1$-powersmooth positive integers (`Nat.IsPowerSmooth`), closure under divisors and monotonicity in the bound, and equivalences (`List.TFAE`) with divisibility into the stage-one least common multiple multiplier `Nat.lcmUpto B₁`, prime-power divisors, and `p`-primary parts `ordProj[p] m`, together with concrete separation witnesses distinguishing smoothness from powersmoothness;
- $R$-radical-smooth integers (`Nat.IsRadicalSmooth`), their five-way equivalence (`List.TFAE`) with prime-factor inclusion, `Nat.factoredNumbers R.primeFactors`, and divisibility of `UniqueFactorizationMonoid.radical`, and the unique canonical factorization `h = radicalPart R h * radicalCoprimePart R h` into $R$-radical-smooth and $R$-coprime factors;
- bounded intervals of $R$-radical-smooth integers (`Nat.radicalSmoothIcc`) and $P$-factored integers (`Nat.factoredNumbersIcc`), the smooth divisor reciprocal square-root sum `Nat.smoothReciprocalSum`, and finite Euler-product upper bounds for reciprocal power sums.

**Main declarations**

- `Nat.primesBelow_add_one`, `Nat.mem_smoothNumbers_succ_iff`, `Nat.mem_smoothNumbers_succ_iff_primeFactors_subset`, `Nat.smoothNumbers_succ_eq_factoredNumbers_primesLE`, `Nat.mem_smoothNumbers_succ_iff_maxPrimeFac_le`: characterizations of $B$-smooth positive integers $m \in \mathcal{S}(B + 1)$
- `Nat.IsPowerSmooth`, `Nat.IsPowerSmooth.dvd_lcmUpto`, `Nat.isPowerSmooth_iff_dvd_lcmUpto`, `Nat.isPowerSmooth_tfae`, `Nat.prime_pow_log_dvd_lcmUpto`: $B_1$-powersmoothness and stage-one `Nat.lcmUpto` divisibility characterizations
- `Nat.IsRadicalSmooth`, `Nat.isRadicalSmooth_tfae`, `Nat.radicalPart`, `Nat.radicalCoprimePart`, `Nat.radicalPart_mul_radicalCoprimePart`, `Nat.eq_radicalPart_and_radicalCoprimePart_of_mul_eq`: $R$-radical-smoothness and unique canonical factorization into $R$-radical-smooth and $R$-coprime parts
- `Nat.radicalSmoothIcc`, `Nat.factoredNumbersIcc`, `Nat.smoothReciprocalSum`, `Nat.sum_factoredNumbersIcc_rpow_neg_le_prod`, `Nat.sum_radicalSmoothIcc_rpow_neg_le_prod_inv_one_sub`, `Nat.smoothReciprocalSum_le_prod_inv_one_sub`: bounded smooth intervals, smooth reciprocal sums, and finite Euler-product upper bounds

**Literature-linked results**

- *theorem, close match* — Establishes prime-factor and greatest-prime-factor characterizations, divisor closure, lcm-powersmoothness equivalences, and convergent Euler-product reciprocal identities for smooth integers. (68 declarations; Hildebrand & Tenenbaum 1993; Canfield, Erdős & Pomerance 1983)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Hildebrand & Tenenbaum 1993](https://doi.org/10.5802/jtnb.101), *Integers without large prime factors*; [Canfield, Erdős & Pomerance 1983](https://doi.org/10.1016/0022-314x(83)90002-1), *On a problem of Oppenheim concerning "factorisatio numerorum"*


### The Buchstab Function, De Bruijn Convolution Identity, and Limit Theorem

`PaperLib.NumberTheory.SmoothNumbers.BuchstabFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SmoothNumbers/BuchstabFunction.lean) · 47 public theorems · 5 definitions · 1,380 lines

Flags: 1 formalization caveat

This module develops the real analytic theory of the integrated Buchstab function $\sigma : \mathbb{R} \to \mathbb{R}$, the Buchstab function $\omega : \mathbb{R} \to \mathbb{R}$, the de Bruijn convolution identity linking $\rho$ and $\sigma$, the Laplace transform and total integral of the Dickman--de Bruijn function $\rho$, Buchstab's limit theorem $\lim_{u \to \infty} \omega(u) = e^{-\gamma}$, and convergence of the Mertens discrepancy $(u + 1) e^{-\gamma} - \sigma(u) \to 0$, following:

- recursive stage functions $\sigma_k : \mathbb{R} \to \mathbb{R}$ (`buchstabSigmaStage`) and the integrated Buchstab function $\sigma : \mathbb{R} \to \mathbb{R}$ (`buchstabSigma`), equal to $1$ on $(-\infty, 1]$ and satisfying $\sigma(u) = 1 + \int_1^u \frac{\sigma(t - 1)}{t}\,dt$ on $[1, \infty)$, $u \sigma'(u) = \sigma(u - 1)$ for $u > 1$, $1 \le \sigma(u) \le \max(1, u)$, and strict monotonicity on $[1, \infty)$;
- the Buchstab function $\omega(u) = \sigma(u - 1) / u$ (`buchstabOmega`), equal to $1 / u$ on $[1, 2]$, continuous on $(0, \infty)$, satisfying $u \omega'(u) = \omega(u - 1) - \omega(u)$ for $u > 2$, $u \omega(u) = 1 + \int_1^{u - 1} \omega(t)\,dt$ for $u \ge 2$, and $0 < \omega(u) \le 1$ for $u \ge 1$;
- de Bruijn's convolution identity $\int_0^u \rho(t) \sigma(u - t)\,dt = u$ for all $u \ge 0$;
- Lebesgue integrability of $\rho$ on $(0, \infty)$, the Laplace transform $\int_0^\infty \rho(u) e^{-s u}\,du = e^{-E_1(s)} / s$ for all $s > 0$, and the total integral $\int_0^\infty \rho(u)\,du = e^\gamma$;
- oscillation contraction of $\omega$ on unit intervals $[n, n + 1]$, exponential convergence $|\omega(u) - e^{-\gamma}| \le C (2 / 3)^{\lfloor u \rfloor_+}$, Buchstab's limit theorem $\lim_{u \to \infty} \omega(u) = e^{-\gamma}$, and convergence of the Mertens discrepancy $(u + 1) e^{-\gamma} - \sigma(u) \to 0$.

**Main declarations**

- `SmoothNumbers.buchstabSigmaStage`, `SmoothNumbers.buchstabSigma`: recursive stage functions and the integrated Buchstab function $\sigma : \mathbb{R} \to \mathbb{R}$
- `SmoothNumbers.continuous_buchstabSigma`, `SmoothNumbers.buchstabSigma_eq_one_add_integral`, `SmoothNumbers.buchstabSigma_eq_one_add_log`, `SmoothNumbers.hasDerivAt_buchstabSigma`, `SmoothNumbers.mul_deriv_buchstabSigma`, `SmoothNumbers.one_le_buchstabSigma`, `SmoothNumbers.buchstabSigma_le_max_one`, `SmoothNumbers.strictMonoOn_buchstabSigma`: regularity, delay differential equation, bounds, and monotonicity of $\sigma$
- `SmoothNumbers.buchstabOmega`, `SmoothNumbers.buchstabOmega_of_mem_Icc`, `SmoothNumbers.continuousOn_buchstabOmega`, `SmoothNumbers.hasDerivAt_buchstabOmega`, `SmoothNumbers.mul_deriv_buchstabOmega`, `SmoothNumbers.mul_buchstabOmega_eq_one_add_integral`, `SmoothNumbers.buchstabOmega_pos`, `SmoothNumbers.buchstabOmega_le_one`: the Buchstab function $\omega$ and its differential-integral properties
- `SmoothNumbers.integral_dickmanRho_mul_buchstabSigma`: de Bruijn's convolution identity $\int_0^u \rho(t) \sigma(u - t)\,dt = u$
- `SmoothNumbers.integrableOn_dickmanRho_Ioi`, `SmoothNumbers.integral_dickmanRho_mul_exp_neg`, `SmoothNumbers.integral_dickmanRho_Ioi`: integrability, Laplace transform, and total integral $e^\gamma$ of the Dickman--de Bruijn function $\rho$
- `SmoothNumbers.exists_buchstabOmega_sub_exp_neg_eulerMascheroni_le`, `SmoothNumbers.tendsto_buchstabOmega`, `SmoothNumbers.tendsto_mertensDiscrepancy`: exponential convergence rate, Buchstab's limit theorem, and Mertens discrepancy convergence

**Literature-linked results**

- *theorem, exact match* — Proves the delay differential equation for Buchstab's function, the de Bruijn convolution identity with Dickman's rho, and convergence of Buchstab's function to exp(-gamma). (47 declarations; Hildebrand & Tenenbaum 1993; de Bruijn 1951)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Hildebrand & Tenenbaum 1993](https://doi.org/10.5802/jtnb.101), *Integers without large prime factors*; [de Bruijn 1951](https://doi.org/10.1016/s1385-7258(51)50008-2), *On the Number of Positive Integers ≤ x and Free of Prime Factors > y*


### The Canfield–Erdős–Pomerance Smooth Counting Asymptotic

`PaperLib.NumberTheory.SmoothNumbers.CanfieldErdosPomerance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SmoothNumbers/CanfieldErdosPomerance.lean) · 4 public theorems · 2 definitions · 1,312 lines

This module proves the unconditional smooth counting asymptotic of de Bruijn (1951) and Canfield, Erdős, and Pomerance (1983, *J. Number Theory* **17**, 1–28): for every fixed $\alpha > 1$, uniformly as $u \to \infty$ with $y \ge 2$ and $(\log(y^u))^\alpha \le y$ (equivalently $x = y^u$ with $u \to \infty$, $y \ge 2$, and $(\log x)^\alpha \le y$), $$\Psi(y^u, y) = |\mathcal{S}(y^u, y)| = \frac{y^u}{u^{(1 + o(1)) u}}.$$

**Main declarations**

- `Nat.exists_card_smoothUpToReal_rpow_ge_cep`: uniform lower bound $y^u / u^{(1 + \varepsilon) u} \le |\mathcal{S}(y^u, y)|$ for $u \ge u_0$ and $y \ge Y_0$
- `Nat.exists_card_smoothUpToReal_rpow_le_cep`: uniform upper bound $|\mathcal{S}(y^u, y)| \le y^u / u^{(1 - \varepsilon) u}$ for $u \ge u_0$, $y \ge 2$, and $(\log(y^u))^\alpha \le y$
- `Nat.exists_card_smoothUpToReal_cep`: combined two-sided uniform power-form asymptotic
- `Nat.tendsto_log_div_card_smoothUpToReal_cep`: general filter asymptotic $\log(x_i / |\mathcal{S}(x_i, y_i)|) / (u_i \log u_i) \to 1$

**Literature-linked results**

- *theorem, exact match* — Proves the Canfield-Erdős-Pomerance asymptotic Psi(y^u, y) = y^u / u^((1 + o(1)) u) uniformly for y >= (log(y^u))^alpha. (4 declarations; Canfield, Erdős & Pomerance 1983; de Bruijn 1951; Hildebrand & Tenenbaum 1993)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Canfield, Erdős & Pomerance 1983](https://doi.org/10.1016/0022-314x(83)90002-1), *On a problem of Oppenheim concerning "factorisatio numerorum"*; [de Bruijn 1951](https://doi.org/10.1016/s1385-7258(51)50008-2), *On the Number of Positive Integers ≤ x and Free of Prime Factors > y*; [Hildebrand & Tenenbaum 1993](https://doi.org/10.5802/jtnb.101), *Integers without large prime factors*


### De Bruijn Asymptotics for the Dickman Function and Rankin Polylogarithmic Smooth Counts

`PaperLib.NumberTheory.SmoothNumbers.DeBruijn` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SmoothNumbers/DeBruijn.lean) · 9 public theorems · 4 definitions · 1,226 lines

This module establishes the classical sharp asymptotic theorem of de Bruijn for the Dickman--de Bruijn function $\rho(u)$, full-range smooth integer counting for $u > 0$, and Rankin's polylogarithmic smooth counting asymptotic:

- parametric two-sided de Bruijn exponential bounds $$c_\varepsilon \left(\frac{e^{1 - \varepsilon}}{u \log u}\right)^u \le \rho(u) \le C_\varepsilon \left(\frac{e^{1 + \varepsilon}}{u \log u}\right)^u \qquad (u \ge 2)$$ for arbitrary $\varepsilon > 0$ via the integral recurrence $u \rho(u) = \int_{u - 1}^u \rho(t)\,\mathrm{d}t$;
- de Bruijn's sharp asymptotic $\lim_{u \to \infty} u \log u \cdot \rho(u)^{1 / u} = e$ and its logarithmic form $\lim_{u \to \infty} \log \rho(u) / (-u \log u) = 1$;
- extension of fixed-$u$ smooth integer counting $|\mathcal{S}(x, x^{1 / u})| / x \to \rho(u)$ from $u \ge 1$ to the full positive range $u > 0$;
- Rankin's polylogarithmic smooth counting asymptotic: for every fixed $A > 1$, $$\lim_{N \to \infty} \frac{\log |\mathcal{S}(N, (\log N)^A)|}{\log N} = 1 - \frac{1}{A}.$$

**Main declarations**

- `exists_dickmanRho_ge_exp_one_sub_div_mul_log`, `exists_dickmanRho_le_exp_one_add_div_mul_log`: parametric two-sided de Bruijn bounds on `dickmanRho` for all $\varepsilon > 0$ and $u \ge 2$
- `tendsto_mul_log_mul_dickmanRho_rpow_inv`, `tendsto_mul_log_mul_dickmanRho_rpow_inv_sub_exp`, `tendsto_log_dickmanRho_div_neg_mul_log`: de Bruijn's asymptotic $u \log u \cdot \rho(u)^{1 / u} \to e$ and $\log \rho(u) / (-u \log u) \to 1$
- `Nat.tendsto_card_smoothUpToReal_div_atTop_pos`, `Nat.tendsto_card_filter_smoothNumbers_div_atTop_pos`: smooth counting asymptotic for all $u > 0$
- `Nat.tendsto_log_card_smoothUpToReal_log_rpow_div_log`, `Nat.tendsto_log_card_filter_smoothNumbers_log_rpow_div_log`: Rankin's polylogarithmic smooth counting asymptotic $\log \Psi(N, (\log N)^A) / \log N \to 1 - 1 / A$ for $A > 1$

**Literature-linked results**

- *theorem, exact match* — Establishes de Bruijn's sharp exponential asymptotic for Dickman's rho, fixed-u smooth counting convergence, and Rankin's polylogarithmic smooth counting asymptotic. (9 declarations; de Bruijn 1951; de Bruijn 1966; Rankin 1938; Hildebrand & Tenenbaum 1993)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [de Bruijn 1951](https://doi.org/10.1016/s1385-7258(51)50008-2), *On the Number of Positive Integers ≤ x and Free of Prime Factors > y*; [de Bruijn 1966](https://doi.org/10.1016/s1385-7258(66)50029-4), *On the number of positive integers ≤ x and free of prime factors > y, II*; [Rankin 1938](https://doi.org/10.1112/jlms/s1-13.4.242), *The Difference between Consecutive Prime Numbers*; [Hildebrand & Tenenbaum 1993](https://doi.org/10.5802/jtnb.101), *Integers without large prime factors*


### The Dickman--de Bruijn Function, Delay Differential Equation, and Super-Exponential Decay

`PaperLib.NumberTheory.SmoothNumbers.Dickman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SmoothNumbers/Dickman.lean) · 33 public theorems · 2 definitions · 530 lines

Flags: 1 formalization caveat

This module formalizes the recursive stage functions $\rho_k : \mathbb{R} \to \mathbb{R}$ and the Dickman--de Bruijn function $\rho : \mathbb{R} \to \mathbb{R}$, establishing its global continuity, integral representations, delay differential equation, strict positivity, monotonicity, and super-exponential factorial and exponential decay bounds, following:

- recursive stage functions $\rho_k : \mathbb{R} \to \mathbb{R}$ (`dickmanStage`) and the Dickman--de Bruijn function $\rho : \mathbb{R} \to \mathbb{R}$ (`dickmanRho`), equal to $1$ on $(-\infty, 1]$ and agreeing with $\rho_k$ on $(-\infty, k + 1]$;
- global continuity of $\rho_k$ and $\rho$ on $\mathbb{R}$, the integral formula $\rho(u) = 1 - \int_1^u \frac{\rho(t - 1)}{t}\,\mathrm{d}t$ for $u \ge 1$, and the closed form $\rho(u) = 1 - \log u$ on $[1, 2]$;
- differentiability on $(1, \infty)$ with delay differential equation $u \rho'(u) = -\rho(u - 1)$ for $u > 1$, and the integral recurrence $u \rho(u) = \int_{u - 1}^u \rho(t)\,\mathrm{d}t$ for $u \ge 1$;
- strict positivity $\rho(u) > 0$ on $\mathbb{R}$, strict antitonicity on $[1, \infty)$, global antitonicity on $\mathbb{R}$, and $\rho(u) < 1$ for $u > 1$;
- the factorial upper bound $\rho(u) \le (\lfloor u \rfloor_+ !)^{-1}$, the integer bound $\rho(n) \le (e / n)^n$ for $n \ge 1$ (reusing `PowerSeries.div_exp_pow_le_factorial` from `PaperLib.Combinatorics.Analytic.SaddlePoint`), and the super-exponential decay estimate $\rho(u) \le \exp(-u \log u + 2 u)$ for $u \ge 1$.

**Main declarations**

- `dickmanStage`: recursive stage functions $\rho_k : \mathbb{R} \to \mathbb{R}$ constructing the Dickman--de Bruijn function on $(-\infty, k + 1]$
- `dickmanRho`: the Dickman--de Bruijn function $\rho : \mathbb{R} \to \mathbb{R}$
- `continuous_dickmanRho`, `dickmanRho_eq_one_sub_integral`, `dickmanRho_eq_one_sub_log`: continuity of $\rho$ on $\mathbb{R}$, integral representation on $[1, \infty)$, and closed form $1 - \log u$ on $[1, 2]$
- `hasDerivAt_dickmanRho`, `mul_deriv_dickmanRho`, `mul_dickmanRho_eq_integral`: delay differential equation $u \rho'(u) = -\rho(u - 1)$ on $(1, \infty)$ and integral recurrence $u \rho(u) = \int_{u - 1}^u \rho(t)\,\mathrm{d}t$ on $[1, \infty)$
- `dickmanRho_pos`, `strictAntiOn_dickmanRho`, `antitone_dickmanRho`: strict positivity on $\mathbb{R}$, strict antitonicity on $[1, \infty)$, and global antitonicity on $\mathbb{R}$
- `dickmanRho_le_inv_factorial_floor`, `dickmanRho_natCast_le_exp_div_pow`, `dickmanRho_le_exp_neg_mul_log_add_two_mul`: factorial and super-exponential decay bounds on $\rho$

**Literature-linked results**

- *theorem, exact match* — Proves continuity, integral and delay-differential equations, strict positivity, antitonicity, and factorial decay bounds for the Dickman-de Bruijn function. (33 declarations; Hildebrand & Tenenbaum 1993; de Bruijn 1951; Hildebrand 1986)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Hildebrand & Tenenbaum 1993](https://doi.org/10.5802/jtnb.101), *Integers without large prime factors*; [de Bruijn 1951](https://doi.org/10.1016/s1385-7258(51)50008-2), *On the Number of Positive Integers ≤ x and Free of Prime Factors > y*; [Hildebrand 1986](https://doi.org/10.1016/0022-314x(86)90013-2), *On the number of positive integers ≤ x and free of prime factors > y*


### Chebyshev--Mertens Prime Sums, Divisor Moments, and Divisor--Totient Second Moments

`PaperLib.NumberTheory.SmoothNumbers.DivisorTotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SmoothNumbers/DivisorTotient.lean) · 21 public theorems · 2 definitions · 828 lines

This module establishes unconditional analytic and multiplicative estimates for prime logarithmic and reciprocal sums, squarefree-divisor Euler product expansions, general submultiplicativity and logarithmic moments of the divisor function, explicit sub-polynomial divisor bounds, and the second moment of the divisor--totient weight $\tau(d)\sqrt{d}/\varphi(d)$, following:

- telescoping upper bounds $\sum_{m=2}^M (m\sqrt{m})^{-1} \le 2$ and $\sum_{m=1}^M (m\sqrt{m})^{-1} \le 3$, together with elementary Chebyshev--Mertens upper bounds $\sum_{p \le M} (\log p)/p \le \log M + 2$ for $M \ge 1$ and $\sum_{p \le M} p^{-1} \le \log(\log M) + 6$ for $M \ge 2$ (and real cutoffs $z \ge 2$);
- exact expansion of finite Euler products $\prod_{p \mid d} (1 + c/p)$ over squarefree divisors $a \mid d$ as $\sum_{a \mid d,\, \mu^2(a)=1} c^{\omega(a)} / a$;
- Dirichlet hyperbola divisor-sum reindexing over $[1, M]$, unconditional submultiplicativity $\tau(a b) \le \tau(a)\tau(b)$ for all $a, b \in \mathbb{N}$, the harmonic bound $\sum_{m=1}^M m^{-1} \le \log M + 1$, and logarithmic moment bounds $\sum_{n=1}^M \tau(n)^k / n \le (\log M + 1)^{2^k}$;
- an explicit sub-polynomial divisor bound $\tau(n) \le C_\varepsilon n^\varepsilon$ with closed-form constant `Nat.divisorRpowBoundConst` strengthening `TauCeti.exists_pos_card_divisors_le_rpow`;
- Euler's prime-factor product for $d / \varphi(d)$, the squarefree-divisor bound $(d / \varphi(d))^2 \le \sum_{a \mid d} 8^{\omega(a)} / a$, the subset-product bound $2^{\omega(a)} \le \tau(a)$, and unconditional $O((\log(X + 2))^4)$ bounds on $\sum_{1 \le d \le \lfloor X \rfloor_+} \tau(d)^2 d / \varphi(d)^2$.

**Main declarations**

- `Real.sum_Icc_two_inv_mul_sqrt_le`, `Real.sum_Icc_one_inv_mul_sqrt_le`: telescoping upper bounds on $\sum_{m=2}^M (m\sqrt{m})^{-1}$ and $\sum_{m=1}^M (m\sqrt{m})^{-1}$
- `Nat.sum_primesLE_log_div_le`, `Nat.sum_primesLE_inv_le`, `Nat.sum_primesLE_floor_inv_le`: elementary Chebyshev--Mertens upper bounds on prime logarithmic and reciprocal sums
- `Nat.prod_primeFactors_one_add_div_eq_sum_filter_squarefree`: finite Euler product expansion over squarefree divisors
- `Nat.sum_Icc_sum_divisors`, `Nat.card_divisors_mul_le`, `Nat.sum_Icc_inv_le_log_add_one`, `Nat.sum_Icc_card_divisors_pow_div_le`: hyperbola divisor-sum reindexing, general submultiplicativity of $\tau$, and logarithmic divisor moment bounds
- `Nat.divisorRpowBoundConst`, `Nat.card_divisors_le_divisorRpowBoundConst_mul_rpow`: explicit constant $C_\varepsilon > 0$ such that $\tau(n) \le C_\varepsilon n^\varepsilon$ for all $n \in \mathbb{N}$
- `Nat.div_totient_eq_prod_primeFactors`, `Nat.div_totient_sq_le_sum_divisors`, `Nat.two_pow_card_primeFactors_le_card_divisors`: totient ratio Euler product and squarefree divisor bounds
- `Nat.divisorTotientSecondMomentConst`, `Nat.sum_Icc_card_divisors_sq_mul_div_totient_sq_le_of_nat`, `Nat.sum_Icc_floor_card_divisors_sq_mul_div_totient_sq_le`, `Nat.exists_sum_Icc_floor_card_divisors_sq_mul_div_totient_sq_le`: unconditional explicit and existential $O((\log(X + 2))^4)$ bounds on the divisor--totient second moment

**Literature-linked results**

- *theorem, close match* — Proves elementary Chebyshev-Mertens prime logarithmic and reciprocal estimates, divisor moment bounds, and second-moment bounds for divisor-totient weights. (21 declarations; Tenenbaum 2015; Hildebrand & Tenenbaum 1993; Alladi 1982)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Hildebrand & Tenenbaum 1993](https://doi.org/10.5802/jtnb.101), *Integers without large prime factors*; [Alladi 1982](https://doi.org/10.1515/crll.1982.335.180), *The Turán-Kubilius inequality for integers without large prime factors*


### Weighted Lattice Simplices and Ennola's Smooth-Number Asymptotic

`PaperLib.NumberTheory.SmoothNumbers.Ennola` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SmoothNumbers/Ennola.lean) · 18 public theorems · 2 definitions · 825 lines

This module formalizes finite nonnegative integer lattice simplices, the two-sided Pólya–Ennola lattice-simplex volume bounds, Ennola's smooth-number main term, and Ennola's uniform asymptotic formula for $y$-smooth positive integers up to $x$ in the small-prime regime $2 \le y \le (\log x)^{1 / 2}$. All results in this module are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- the finite weighted nonnegative integer lattice simplex `Nat.weightedSimplex w T` ($\Delta_{\mathbb{N}}(w, T) = \{a \in \mathbb{N}^r : \sum_i a_i w_i \le T\}$ for $T \ge 0$ and $w_i > 0$), its coordinate-free membership equivalence, low-dimensional closed forms at $r = 0, 1$, and a concrete two-dimensional benchmark at $w = (2, 3)$, $T = 6$;
- the two-sided Pólya–Ennola volume bounds `Nat.div_factorial_mul_prod_le_card_weightedSimplex` and `Nat.card_weightedSimplex_le_add_sum_pow_div`, proved by one-dimensional fiber slicing over `Fin.cons` / `Fin.tail` and elementary polynomial telescoping;
- Ennola's smooth-number main term `Nat.ennolaMainTerm x y`, its equivalence with the prime-log simplex volume $(\log x)^{\pi(\lfloor y \rfloor_+)} / (\pi(\lfloor y \rfloor_+)! \prod_{p \le y} \log p)$, the prime-valuation lattice-simplex cardinality identity `Nat.card_smoothUpToReal_eq_card_weightedSimplex`, and global two-sided bounds on $|\mathcal{S}(x, y)|$ valid for all $x > 1$ and $y \ge 0$;
- Ennola's quantitative asymptotic (`Nat.abs_card_smoothUpToReal_sub_ennolaMainTerm_le`, `Nat.exists_abs_card_smoothUpToReal_sub_ennolaMainTerm_le`, and `Nat.exists_abs_card_smoothUpToReal_sub_ennolaMainTerm_le_of_le_sqrt`), derived unconditionally from Chebyshev's elementary bound `Chebyshev.theta_le_log4_mul_x`.

**Main definitions**

- `Nat.weightedSimplex`: finite weighted nonnegative integer lattice simplex $\Delta_{\mathbb{N}}(w, T) \subset \mathbb{N}^r$.
- `Nat.ennolaMainTerm`: Ennola's smooth-number main term $M_{\mathrm{Enn}}(x, y)$.

**Main results**

- `Nat.mem_weightedSimplex_iff`, `Nat.weightedSimplex_of_neg`, `Nat.card_weightedSimplex_zero`, `Nat.card_weightedSimplex_one`, `Nat.card_weightedSimplex_two_three_six`: membership characterization and low-dimensional lattice-point counts.
- `Nat.div_factorial_mul_prod_le_card_weightedSimplex`, `Nat.card_weightedSimplex_le_add_sum_pow_div`: two-sided Pólya–Ennola lattice-simplex volume bounds.
- `Nat.ennolaMainTerm_eq_div_factorial_mul_prod_primesLE`, `Nat.card_smoothUpToReal_eq_card_weightedSimplex`, `Nat.ennolaMainTerm_le_card_smoothUpToReal`, `Nat.card_smoothUpToReal_le_ennolaMainTerm_mul`, `Nat.ennolaMainTerm_pos`, `Nat.ennolaMainTerm_nonneg`: prime-valuation simplex bijection, positivity, and global smooth-counting sandwich.
- `Nat.abs_card_smoothUpToReal_sub_ennolaMainTerm_le`, `Nat.exists_abs_card_smoothUpToReal_sub_ennolaMainTerm_le`, `Nat.exists_abs_card_smoothUpToReal_sub_ennolaMainTerm_le_of_le_sqrt`: Ennola's 1969 uniform smooth-number asymptotic on $2 \le y \le (\log x)^{1 / 2}$.

**Literature-linked results**

- *theorem, exact match* — Proves two-sided Pólya-Ennola lattice-simplex cardinality bounds and Ennola's uniform smooth-number asymptotic for 2 &lt;= y &lt;= sqrt(log x). (18 declarations; Ennola 1969; Hildebrand & Tenenbaum 1993)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Ennola 1969](https://doi.org/10.5186/aasfm.1969.440), *On numbers with small prime divisors*; [Hildebrand & Tenenbaum 1993](https://doi.org/10.5802/jtnb.101), *Integers without large prime factors*


### Semi-Smooth Integers and Friedlander's Density Function

`PaperLib.NumberTheory.SmoothNumbers.FriedlanderDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SmoothNumbers/FriedlanderDensity.lean) · 19 public theorems · 6 definitions · 841 lines

Flags: 2 formalization caveats

This module defines semi-smooth positive integers $\{1 \le n \le X : p \mid n \implies z < p \le y\}$ and develops Friedlander's continuous semi-smooth simplex density $\sigma(u, v)$ (`Friedlander 1976`, Theorem 6(B)):

- finite sets `Nat.semiSmoothUpTo X y z` and counts `Nat.semiSmoothCount X y z` of positive integers $n \le X$ whose prime divisors all lie in $(z, y]$, together with inclusion into `Nat.smoothUpToReal` and concrete separation witnesses;
- Friedlander's iterated simplex integrals `friedlanderSimplexAux` and continuous density function `friedlanderSigma` on $\{(u, v) \in \mathbb{R}^2 : 1 < u < v\}$, nonnegativity, support bounds, closed form of the second simplex stage, and joint continuity `continuousOn_friedlanderSigma`;
- Friedlander's Dickman lower bound `exists_dickmanRho_mul_rpow_le_friedlanderSigma`: for every fixed $\alpha > 1$, there exist $u_0 > 2$ and $c_0 \ge 1$ such that $\rho(u)\, c_0^{-u} \le \sigma(u, \alpha u)$ for all $u \ge u_0$.

**Main declarations**

- `Nat.semiSmoothUpTo`, `Nat.semiSmoothCount`: finite set and count of positive integers $n \le X$ whose prime factors all satisfy $z < p \le y$
- `friedlanderSimplexAux`, `friedlanderSigma`, `continuousOn_friedlanderSigma`: Friedlander's semi-smooth simplex density $\sigma(u, v)$ and its continuity on $\{(u, v) : 1 < u < v\}$
- `exists_dickmanRho_mul_rpow_le_friedlanderSigma`: lower bound $\rho(u)\, c_0^{-u} \le \sigma(u, \alpha u)$ for $u \ge u_0(\alpha)$

**Literature-linked results**

- *theorem, exact match* — Establishes positivity, continuity, and iterated-integral properties of Friedlander's semi-smooth simplex density function. (19 declarations; Friedlander 1976; Hildebrand & Tenenbaum 1993)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Cojocaru & Murty 2005](https://doi.org/10.1017/cbo9780511615993), *An Introduction to Sieve Methods and Their Applications*; [Friedlander 1976](https://doi.org/10.1112/plms/s3-33.3.565), *Integers Free From Large and Small Primes*; [Hildebrand & Tenenbaum 1993](https://doi.org/10.5802/jtnb.101), *Integers without large prime factors*


### Hildebrand-Type Dickman Lower Bounds for Completely Multiplicative Functions

`PaperLib.NumberTheory.SmoothNumbers.HildebrandLower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SmoothNumbers/HildebrandLower.lean) · 14 public theorems · 8 definitions · 1,485 lines

This module establishes unconditional (under standard Lean axioms) Hildebrand-type Dickman lower bounds for partial sums $\sum_{1 \le n \le x} g(n)$ of nonnegative `1`-bounded completely multiplicative arithmetic functions $g : \mathbb{N} \to \mathbb{R}$, together with two-sided Euler-product comparison bounds and specializations to $P$-factored integer counts `Nat.factoredNumbersIcc`:

- the prime-set indicator `ArithmeticFunction.primeSetIndicator` ($g(n) = 1_{\forall p \mid n,\, p \in P}$ for $n \ge 1$), its complete multiplicativity, and concrete evaluation witnesses;
- two-sided comparison between the finite Euler ratio $\prod_{p \le x} (1 - 1 / p)(1 - g(p) / p)^{-1}$ and $\exp(-\sum_{p \le x} (1 - g(p)) / p)$;
- the unconditional Dickman lower bounds $$\sum_{1 \le n \le x} g(n) \ge c x \rho\Bigl(K \exp\Bigl(\sum_{p \le x} \frac{1 - g(p)}{p}\Bigr)\Bigr)$$ and $$\sum_{1 \le n \le x} g(n) \ge c x \left(\prod_{p \le x} \Bigl(1 - \frac{1}{p}\Bigr)\Bigl(1 - \frac{g(p)}{p}\Bigr)^{-1}\right) \sigma_-\Bigl(K \exp\Bigl(\sum_{p \le x} \frac{1 - g(p)}{p}\Bigr)\Bigr)$$ valid uniformly for all $x \ge 1$ and all completely multiplicative $g$ with $0 \le g(p) \le 1$ on primes, proved by strong induction via the log-weighted prime recurrence, Chebyshev--PNT dyadic prime sums, and Mertens' first and second estimates;
- specialization to `Nat.factoredNumbersIcc P ⌊x⌋₊`.

**Main declarations**

- `ArithmeticFunction.primeSetIndicator`, `ArithmeticFunction.isCompletelyMultiplicative_primeSetIndicator`: completely multiplicative `0-1` indicator of integers factored into a prescribed prime set
- `ArithmeticFunction.prod_one_sub_inv_mul_inv_le_exp_neg_sum`, `ArithmeticFunction.exp_neg_one_sub_sum_le_prod_one_sub_inv_mul_inv`: two-sided Euler-product bounds in terms of $\sum_{p \le x} (1 - g(p)) / p$
- `ArithmeticFunction.exists_sum_completelyMultiplicative_ge_dickmanRho`, `ArithmeticFunction.exists_sum_completelyMultiplicative_ge_dickmanSigmaMinus`: Hildebrand-type Dickman lower bounds for nonnegative `1`-bounded completely multiplicative functions
- `Nat.exists_card_factoredNumbersIcc_ge_dickmanRho`, `Nat.exists_card_factoredNumbersIcc_ge_dickmanSigmaMinus`: specialization to $P$-factored integer counts

**Literature-linked results**

- *theorem, exact match* — Proves Hildebrand-type Dickman lower bounds and two-sided Euler-product comparisons for partial sums of 1-bounded completely multiplicative functions. (14 declarations; Hildebrand 1986; Hildebrand & Tenenbaum 1993; Alladi 1982)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Hildebrand 1986](https://doi.org/10.1016/0022-314x(86)90013-2), *On the number of positive integers ≤ x and free of prime factors > y*; [Hildebrand & Tenenbaum 1993](https://doi.org/10.5802/jtnb.101), *Integers without large prime factors*; [Alladi 1982](https://doi.org/10.1515/crll.1982.335.180), *The Turán-Kubilius inequality for integers without large prime factors*


### Laplace Transform and Total Integral of the Dickman--de Bruijn Function

`PaperLib.NumberTheory.SmoothNumbers.Laplace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SmoothNumbers/Laplace.lean) · 22 public theorems · 1 definitions · 925 lines

This module formalizes, under standard Lean axioms, the Laplace transform $\widehat{\rho}(s)$ of the Dickman--de Bruijn function $\rho : \mathbb{R} \to \mathbb{R}$, its differential equation and $s \to \infty$ asymptotic, Euler's integral representation of harmonic numbers and the exponential-integral identity for $\gamma$, and the exact evaluation $\int_0^\infty \rho(u)\,\mathrm{d}u = e^\gamma$:

- global exponential-tail upper bounds $\rho(u) \le \exp(-c u)$ for $c \ge 0$ and $u \ge \exp(c + 2)$, yielding global integrability of $\rho(u)$, $e^{-s u} \rho(u)$, and $u e^{-s u} \rho(u)$ on $(0, \infty)$ for every real parameter $s \in \mathbb{R}$;
- the Laplace transform $\widehat{\rho}(s) = \int_0^\infty e^{-s u} \rho(u)\,\mathrm{d}u$ (`PaperLib.SmoothNumbers.dickmanLaplace`), its strict positivity and continuity on $\mathbb{R}$, its global differentiability on $\mathbb{R}$, the ordinary differential equation $\widehat{\rho}'(s) = -\frac{1 - e^{-s}}{s} \widehat{\rho}(s)$ for $s > 0$, and the scaling asymptotic $s \widehat{\rho}(s) \to 1$ as $s \to \infty$;
- Euler's integral formula $H_n = \int_0^1 \frac{1 - (1 - t)^n}{t}\,\mathrm{d}t$ for harmonic numbers and the exponential-integral identity $\int_0^1 \frac{1 - e^{-s}}{s}\,\mathrm{d}s - \int_1^\infty \frac{e^{-s}}{s}\,\mathrm{d}s = \gamma$;
- the total integral $\int_0^\infty \rho(u)\,\mathrm{d}u = e^\gamma$, the improper interval limit $\int_0^B \rho(u)\,\mathrm{d}u \to e^\gamma$ as $B \to \infty$, and the strict finite-horizon bound $\int_0^B \rho(u)\,\mathrm{d}u < e^\gamma$ for every $B \in \mathbb{R}$.

**Main definitions**

- `PaperLib.SmoothNumbers.dickmanLaplace`: the Laplace transform $\widehat{\rho}(s) = \int_0^\infty e^{-s u} \rho(u)\,\mathrm{d}u$ of the Dickman--de Bruijn function.

**Main results**

- `PaperLib.SmoothNumbers.dickmanRho_le_exp_neg_mul`, `PaperLib.SmoothNumbers.dickmanRho_integrableOn_Ioi`, `PaperLib.SmoothNumbers.integrableOn_dickmanRho_Ici`, `PaperLib.SmoothNumbers.integrableOn_exp_neg_mul_dickmanRho_Ioi`, `PaperLib.SmoothNumbers.integrableOn_mul_exp_neg_mul_dickmanRho_Ioi`: linear-exponential tail bounds and global integrability of $\rho$ and its Laplace integrands on $(0, \infty)$ and $[0, \infty)$.
- `PaperLib.SmoothNumbers.dickmanLaplace_pos`, `PaperLib.SmoothNumbers.continuous_dickmanLaplace`: strict positivity and continuity of $\widehat{\rho}$ on $\mathbb{R}$.
- `PaperLib.SmoothNumbers.mul_dickmanRho_eq_integral_max`, `PaperLib.SmoothNumbers.integral_Ioi_mul_exp_neg_mul_dickmanRho`, `PaperLib.SmoothNumbers.differentiableAt_dickmanLaplace`, `PaperLib.SmoothNumbers.hasDerivAt_dickmanLaplace`, `PaperLib.SmoothNumbers.deriv_dickmanLaplace`, `PaperLib.SmoothNumbers.tendsto_mul_dickmanLaplace_atTop`: integral recurrence on $[0, \infty)$, differential equation for $\widehat{\rho}$ on $(0, \infty)$, and $s \widehat{\rho}(s) \to 1$ as $s \to \infty$.
- `PaperLib.Real.harmonic_eq_integral`, `PaperLib.Real.integral_one_sub_exp_neg_div_sub_eq_eulerMascheroniConstant`: Euler's harmonic-number integral and the exponential-integral formula for $\gamma$.
- `PaperLib.SmoothNumbers.integral_Ioi_dickmanRho_eq_exp_eulerMascheroniConstant`, `PaperLib.SmoothNumbers.integral_Ici_dickmanRho_eq_exp_eulerMascheroniConstant`, `PaperLib.SmoothNumbers.dickmanLaplace_zero_eq_exp_eulerMascheroniConstant`, `PaperLib.SmoothNumbers.tendsto_intervalIntegral_dickmanRho_atTop`, `PaperLib.SmoothNumbers.intervalIntegral_dickmanRho_lt_exp_eulerMascheroniConstant`: total integral $e^\gamma$, interval-integral convergence, and strict upper bound at finite cutoffs.

**Literature-linked results**

- *theorem, exact match* — Proves the differential equation and exponential-integral formula for the Dickman Laplace transform and evaluates the total integral of Dickman's rho as exp(gamma). (22 declarations; Hildebrand & Tenenbaum 1993; de Bruijn 1951)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Hildebrand & Tenenbaum 1993](https://doi.org/10.5802/jtnb.101), *Integers without large prime factors*; [de Bruijn 1951](https://doi.org/10.1016/s1385-7258(51)50008-2), *On the Number of Positive Integers ≤ x and Free of Prime Factors > y*


### `B`-Smooth Rationals, Squarefree Cores, and Smooth Pell Reductions

`PaperLib.NumberTheory.SmoothNumbers.Pell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SmoothNumbers/Pell.lean) · 40 public theorems · 5 definitions · 478 lines

Flags: 2 formalization caveats

This module develops $B$-smooth positive rational numbers (`Rat.IsSmooth`), the canonical squarefree-square decomposition $n = \ell(n)\,b(n)^2$ of a natural number into its squarefree core `Nat.squarefreeCore` and square-root part `Nat.squareRootPart`, and the Størmer–Lehmer reduction of consecutive $B$-smooth integer products $r(r + 1)$ to Pell equations $x^2 - D y^2 = 1$ parametrized by the $2^{\pi(B)}$ squarefree $B$-smooth positive integers, following:

- `Rat.IsSmooth B q`: positive rationals whose reduced numerator (in absolute value) and reduced denominator lie in `Nat.smoothNumbers (B + 1)`, bridged via `TauCeti.NumberTheory.SmoothNumbers` to vanishing of `padicValRat p q` at all primes `p > B`, together with closure under multiplication, inversion, division, and bound monotonicity;
- `Nat.squarefreeCore` and `Nat.squareRootPart`: explicit prime-factorization formulas for $\ell(n)$ and $b(n)$ (with $\ell(0) = b(0) = 0$), strict positivity and squarefreeness for $n \ge 1$, the identity $\ell(n)\,b(n)^2 = n$, uniqueness of the decomposition $d c^2 = n$, and square-scaling laws $\ell(m^2 n) = \ell(n)$ ($m \ne 0$) and $b(m^2 n) = m\,b(n)$;
- Størmer–Lehmer Pell reduction $(2r + 1)^2 - \ell(4r(r + 1))\,b(4r(r + 1))^2 = 1$, preservation of `Nat.smoothNumbers` under $\ell$ and $b$, and the canonical bijection `Nat.squarefreeSmoothEquivPowerset` between squarefree $B$-smooth positive integers and `(Nat.primesLE B).powerset` of cardinality $2^{\pi(B)}$.

**Main declarations**

- `Rat.IsSmooth`, `Rat.isSmooth_iff_padicValRat_eq_zero`, `Rat.IsSmooth.div_natCast`, `Rat.IsSmooth.mul`, `Rat.IsSmooth.inv`, `Rat.IsSmooth.div`: $B$-smooth positive rationals, `p`-adic valuation characterization, and multiplicative group closure
- `Nat.squarefreeCore`, `Nat.squareRootPart`, `Nat.squarefreeCore_mul_sq_squareRootPart`, `Nat.eq_squarefreeCore_and_squareRootPart_of_mul_sq_eq`, `Nat.squarefreeCore_sq_mul`, `Nat.squareRootPart_sq_mul`: canonical squarefree core $\ell(n)$ and square-root part $b(n)$, uniqueness, and square-scaling laws
- `Nat.pell_eq_of_squarefreeCore_four_mul_consec`, `Nat.squarefreeCore_four_mul_consec_mem_smoothNumbers`: Størmer–Lehmer Pell equation reduction for consecutive smooth products
- `Nat.squarefreeSmoothFinset`, `Nat.squarefreeSmoothEquivPowerset`, `Nat.card_squarefreeSmoothFinset`: finite enumeration and $2^{\pi(B)}$ cardinality of squarefree $B$-smooth positive integers

**Literature-linked results**

- *theorem, exact match* — Establishes multiplicative closure of B-smooth rationals, canonical squarefree-square factorizations, and the Størmer-Lehmer Pell reduction for consecutive B-smooth integers. (40 declarations; Lehmer 1964; Hildebrand & Tenenbaum 1993)

**Sources**: [Shorey & Tijdeman 1986](https://doi.org/10.1017/cbo9780511566042), *Exponential Diophantine Equations*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Lehmer 1964](https://doi.org/10.1215/ijm/1256067456), *On a problem of Størmer*; [Hildebrand & Tenenbaum 1993](https://doi.org/10.5802/jtnb.101), *Integers without large prime factors*


### Pomerance's Conjecture on Smooth Shifted Primes

`PaperLib.NumberTheory.SmoothNumbers.PomeranceConjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SmoothNumbers/PomeranceConjecture.lean) · 6 public theorems · 1 definitions · 182 lines

Flags: states conjecture(s)

This module formalizes Pomerance's 1980 asymptotic conjecture on the count of primes $p \le x$ whose predecessor $p - 1$ is $x^c$-smooth, together with basic equivalences, membership characterizations, cardinality upper bounds, and a concrete benchmark evaluation, all under standard Lean axioms:

- `Nat.PomeranceShiftedPrimeSmoothConjecture`: for every $c \in (0, 1)$, the number of primes $p \le x$ with $P^+(p - 1) \le x^c$ is asymptotic to $\rho(1 / c) \pi(x)$ as $x \to \infty$, where $\rho$ is the Dickman function (`dickmanRho`) and $\pi$ is the prime-counting function (`Nat.primeCounting`);
- `Nat.pomeranceShiftedPrimeSmoothConjecture_iff_tendsto_div`: equivalence with the ratio limit $|\mathcal{P}_1(x, x^c)| / \pi(\lfloor x \rfloor) \to \rho(1 / c)$ as $x \to \infty$;
- `Nat.mem_smoothShiftedPrimesUpTo_one_rpow_iff`: greatest-prime-factor membership characterization for the $x^c$-smooth shifted prime set $\mathcal{P}_1(x, x^c)$ when $c > 0$;
- `Nat.card_smoothShiftedPrimesUpTo_le_primeCounting`: trivial cardinality upper bound $|\mathcal{P}_a(X, z)| \le \pi(\lfloor X \rfloor)$;
- `Nat.card_smoothShiftedPrimesUpTo_one_five_rpow_half`: exact evaluation $|\mathcal{P}_1(5, 5^{1/2})| = 3$.

**Public declarations** (extracted from source; the module docstring lists none)

`PomeranceShiftedPrimeSmoothConjecture`, `pomeranceShiftedPrimeSmoothConjecture_def`, `pomeranceShiftedPrimeSmoothConjecture_iff`, `pomeranceShiftedPrimeSmoothConjecture_iff_tendsto_div`, `mem_smoothShiftedPrimesUpTo_one_rpow_iff`, `card_smoothShiftedPrimesUpTo_le_primeCounting`, `card_smoothShiftedPrimesUpTo_one_five_rpow_half`

**Literature-linked results**

- *conjecture, exact match* — Formalizes Pomerance's open conjecture that for every c in (0, 1) the count of primes p &lt;= x with p - 1 being x^c-smooth is asymptotic to rho(1/c) * pi(x). (1 declaration; Pomerance 1980; Baker & Harman 1998; Hildebrand & Tenenbaum 1993)
- *theorem, close match* — Proves equivalent asymptotic formulations, prime-counting upper bounds, and concrete evaluations for smooth shifted prime counts. (6 declarations; Pomerance 1980; Baker & Harman 1998; Hildebrand & Tenenbaum 1993)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Pomerance 1980](https://doi.org/10.1112/s0025579300009967), *Popular values of Euler's function*; [Baker & Harman 1998](https://doi.org/10.4064/aa-83-4-331-361), *Shifted primes without large prime factors*; [Hildebrand & Tenenbaum 1993](https://doi.org/10.5802/jtnb.101), *Integers without large prime factors*


### Smooth Integer Intervals and Saddle-Point Rankin Upper Bounds

`PaperLib.NumberTheory.SmoothNumbers.Rankin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SmoothNumbers/Rankin.lean) · 36 public theorems · 4 definitions · 730 lines

This module formalizes finite sets of $z$-smooth positive integers in real intervals together with general and quantitative saddle-point Rankin Euler-product upper bounds on smooth integer counts and reciprocal sums, following:

- real-threshold and real-interval smooth integer sets `Nat.smoothUpToReal`, `Nat.smoothIcc`, and `Nat.smoothIco`, their characterizations via prime divisors and the greatest prime factor `Nat.maxPrimeFac`, and their exact agreement for $z \ge 0$ with `Nat.smoothNumbersUpTo` and `Nat.factoredNumbersIcc`;
- general Rankin Euler-product upper bounds over `Nat.primesLE ⌊z⌋₊` for negative real moments $\sum_{d \in \mathcal{S}(X, z)} d^{-\sigma}$, interval reciprocal sums over $[Y, X]$ and $[Y, X)$ (both for $0 < \sigma \le 1$ and unconditionally via $\max(Y^{\sigma - 1}, X^{\sigma - 1})$), and the smooth counting function $|\mathcal{S}(X, z)|$;
- the saddle-point Rankin exponent `Nat.rankinExponent` ($\sigma(z, u) = 1 - \log(u + 2) / \log z$) and quantitative saddle-point upper bounds on the prime Euler product, $|\mathcal{S}(z^u, z)|$, $\sum_{d \in \mathcal{S}([z^u, X], z)} d^{-1}$, and $z$-adic block reciprocal sums $\sum_{d \in \mathcal{S}([z^N, z^{N + 1}), z)} d^{-1}$ in the range $z \ge 3$, $u \ge 0$, $u + 2 \le z^{1 / 4}$.

**Main declarations**

- `Nat.smoothUpToReal`, `Nat.smoothIcc`, `Nat.smoothIco`: finite sets $\mathcal{S}(X, z)$, $\mathcal{S}([Y, X], z)$, and $\mathcal{S}([Y, X), z)$ of $z$-smooth positive integers on real intervals
- `Nat.smoothUpToReal_eq_smoothNumbersUpTo`, `Nat.smoothUpToReal_eq_factoredNumbersIcc`, `Nat.mem_smoothUpToReal_iff_maxPrimeFac_le`: bridges to `Nat.smoothNumbersUpTo`, `Nat.factoredNumbersIcc`, and `Nat.maxPrimeFac`
- `Nat.sum_smoothUpToReal_rpow_neg_le_prod`, `Nat.sum_smoothIcc_inv_le`, `Nat.sum_smoothIco_inv_le`, `Nat.sum_smoothIcc_inv_le_max`, `Nat.card_smoothUpToReal_le`: general Rankin Euler-product upper bounds for smooth moments, reciprocal sums, and counts
- `Nat.rankinExponent`, `Nat.prod_primesLE_inv_one_sub_rpow_neg_le_exp`, `Nat.prod_primesLE_inv_one_sub_rpow_neg_rankinExponent_le`: saddle-point Rankin exponent and quantitative Euler-product estimates
- `Nat.card_smoothUpToReal_rpow_le`, `Nat.sum_smoothIcc_rpow_inv_le`, `Nat.sum_smoothIco_pow_inv_le`: quantitative saddle-point bounds for $|\mathcal{S}(z^u, z)|$ and smooth reciprocal sums on $[z^u, X]$ and $[z^N, z^{N + 1})$

**Literature-linked results**

- *theorem, exact match* — Proves Rankin's Euler-product inequality and quantitative saddle-point upper bounds on smooth integer counts and reciprocal sums. (36 declarations; Rankin 1938; Hildebrand & Tenenbaum 1993; de Bruijn 1966)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Rankin 1938](https://doi.org/10.1112/jlms/s1-13.4.242), *The Difference between Consecutive Prime Numbers*; [Hildebrand & Tenenbaum 1993](https://doi.org/10.5802/jtnb.101), *Integers without large prime factors*; [de Bruijn 1966](https://doi.org/10.1016/s1385-7258(66)50029-4), *On the number of positive integers ≤ x and free of prime factors > y, II*


### Quantitative Semi-Smooth Counting Asymptotics

`PaperLib.NumberTheory.SmoothNumbers.SemiSmooth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SmoothNumbers/SemiSmooth.lean) · 5 public theorems · 0 definitions · 425 lines

This module establishes Friedlander's unconditional quantitative counting asymptotic for semi-smooth positive integers $\{1 \le n \le X : p \mid n \implies z < p \le y\}$ (`Friedlander 1976`, Theorem 1(B)) and its growing-$u$ Dickman lower bounds:

- `Nat.exists_abs_semiSmoothCount_sub_mul_friedlanderSigma_le_of_le`: uniform quantitative bound $\bigl|\Phi(X, X^{1/u}, X^{1/v}) - (X / \log(X^{1/v})) \sigma(u, v)\bigr| \le C\, v^4 X / (\log(X^{1/v}))^2$ for $u_0 \le u < v$ and $X^{1/v} \ge e^4$;
- `Nat.exists_abs_semiSmoothCount_sub_mul_friedlanderSigma_le`: compact-$(u, v)$ bound with error $O_{u_0, V}(X / (\log(X^{1/v}))^2)$;
- `Nat.tendsto_semiSmoothCount_div_atTop`: fixed-$(u, v)$ asymptotic $\Phi(X, X^{1/u}, X^{1/v}) / (X / \log(X^{1/v})) \to \sigma(u, v)$;
- `Nat.exists_semiSmoothCount_ge_dickmanRho` and `Nat.exists_card_erase_one_semiSmoothUpTo_ge_dickmanRho`: growing-$u$ Dickman lower bounds along $v = \alpha u$ via `exists_dickmanRho_mul_rpow_le_friedlanderSigma`.

**Main declarations**

- `Nat.exists_abs_semiSmoothCount_sub_mul_friedlanderSigma_le_of_le`, `Nat.exists_abs_semiSmoothCount_sub_mul_friedlanderSigma_le`: quantitative semi-smooth counting asymptotics
- `Nat.tendsto_semiSmoothCount_div_atTop`: fixed-$(u, v)$ semi-smooth density limit
- `Nat.exists_semiSmoothCount_ge_dickmanRho`, `Nat.exists_card_erase_one_semiSmoothUpTo_ge_dickmanRho`: growing-$u$ Dickman lower bounds

**Literature-linked results**

- *theorem, exact match* — Proves Friedlander's quantitative counting asymptotic for semi-smooth integers and growing-u Dickman lower bounds. (5 declarations; Friedlander 1976; Hildebrand & Tenenbaum 1993)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Cojocaru & Murty 2005](https://doi.org/10.1017/cbo9780511615993), *An Introduction to Sieve Methods and Their Applications*; [Friedlander 1976](https://doi.org/10.1112/plms/s3-33.3.565), *Integers Free From Large and Small Primes*; [Hildebrand & Tenenbaum 1993](https://doi.org/10.5802/jtnb.101), *Integers without large prime factors*


### Semi-Smooth Counting Discretization and Simplex Approximation

`PaperLib.NumberTheory.SmoothNumbers.SemiSmoothDiscretization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SmoothNumbers/SemiSmoothDiscretization.lean) · 1 public theorems · 0 definitions · 754 lines

This module provides the Riemann--Stieltjes discretization bound comparing discrete prime-sum simplex sums `Nat.SemiSmoothInternal.discreteSimplex` with Friedlander's continuous iterated simplex integrals `friedlanderSimplexAux`, completing the discretization pipeline for Friedlander's quantitative semi-smooth counting asymptotic (`Friedlander 1976`, Theorem 1(B)) on top of `PaperLib.NumberTheory.SmoothNumbers.SemiSmoothLattice`.

**Main declarations**

- `Nat.SemiSmoothInternal.abs_discreteSimplex_sub_friedlanderSimplexAux_le`: quantitative comparison between discrete simplex sums and `friedlanderSimplexAux`

**Literature-linked results**

- *theorem, close match* — Proves the quantitative Riemann-Stieltjes discretization bound comparing discrete prime-reciprocal simplex sums with Friedlander's continuous simplex integrals. (1 declaration; Friedlander 1976; Hildebrand & Tenenbaum 1993)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Cojocaru & Murty 2005](https://doi.org/10.1017/cbo9780511615993), *An Introduction to Sieve Methods and Their Applications*; [Friedlander 1976](https://doi.org/10.1112/plms/s3-33.3.565), *Integers Free From Large and Small Primes*; [Hildebrand & Tenenbaum 1993](https://doi.org/10.5802/jtnb.101), *Integers without large prime factors*


### Semi-Smooth Prime Lattice Counts and Discrete Simplex Sums

`PaperLib.NumberTheory.SmoothNumbers.SemiSmoothLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SmoothNumbers/SemiSmoothLattice.lean) · 13 public theorems · 3 definitions · 778 lines

This module provides the prime-reciprocal bounds, squarefree $k$-factor decompositions, ordered prime-tuple counts, and discrete simplex sums underlying Friedlander's quantitative semi-smooth counting asymptotic (`Friedlander 1976`, Theorem 1(B)):

- Mertens-type prime-reciprocal sum and reciprocal-square tail bounds on $(z, y]$ (`Nat.SemiSmoothInternal.primeInvSum_le_log_add`, `Nat.SemiSmoothInternal.sum_prime_inv_sq_le`);
- squarefree $k$-prime-factor sets `Nat.SemiSmoothInternal.sqfreeK` and ordered prime-tuple counts `Nat.SemiSmoothInternal.tupleCount`, with the reduction of `Nat.semiSmoothCount` to squarefree $k$-factor counts and the comparison between $k!\,|\mathcal{Q}_k(P, W)|$ and $T_k(P, W)$;
- discrete simplex sums `Nat.SemiSmoothInternal.discreteSimplex` and Chebyshev prime-counting approximation of $T_k(P, X / D_0)$ by $(X / (D_0 \log X))\,D_k(\log D_0 / \log X)$.

**Main declarations**

- `Nat.SemiSmoothInternal.sqfreeK`, `Nat.SemiSmoothInternal.tupleCount`, `Nat.SemiSmoothInternal.discreteSimplex`: squarefree $k$-factor sets, ordered prime-tuple counts, and discrete simplex sums
- `Nat.SemiSmoothInternal.primeInvSum_le_log_add`, `Nat.SemiSmoothInternal.sum_prime_inv_sq_le`: prime-reciprocal and reciprocal-square bounds on $(z, y]$
- `Nat.SemiSmoothInternal.abs_semiSmoothCount_sub_sum_sqfreeK_le`: reduction of semi-smooth counting to squarefree $k$-factor counts for $2 \le k \le \lfloor v \rfloor_+$
- `Nat.SemiSmoothInternal.factorial_mul_card_sqfreeK_le`, `Nat.SemiSmoothInternal.tupleCount_sub_factorial_le`: comparison between squarefree $k$-factor counts and ordered prime-tuple counts
- `Nat.SemiSmoothInternal.abs_tupleCount_sub_discreteSimplex_le`: Chebyshev approximation of ordered prime-tuple counts by discrete simplex sums
- `Nat.SemiSmoothInternal.sum_Icc_two_eq_sum_range`: reindexing of sums over `Finset.Icc 2 ⌊v⌋₊`

**Literature-linked results**

- *theorem, close match* — Proves Mertens prime-reciprocal bounds on (z, y] and reduces semi-smooth integer counts to squarefree k-factor and discrete simplex sums. (13 declarations; Friedlander 1976; Hildebrand & Tenenbaum 1993)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Cojocaru & Murty 2005](https://doi.org/10.1017/cbo9780511615993), *An Introduction to Sieve Methods and Their Applications*; [Friedlander 1976](https://doi.org/10.1112/plms/s3-33.3.565), *Integers Free From Large and Small Primes*; [Hildebrand & Tenenbaum 1993](https://doi.org/10.5802/jtnb.101), *Integers without large prime factors*


### Smooth Shifted Primes in Arithmetic Progressions

`PaperLib.NumberTheory.SmoothNumbers.ShiftedPrimeProgression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SmoothNumbers/ShiftedPrimeProgression.lean) · 3 public theorems · 2 definitions · 1,201 lines

This module proves Pomerance's positive-proportion lower bound for primes `q ≤ Y` in a fixed coprime residue class `q ≡ c [MOD W]` such that `q - 1` is `Y ^ (23 / 50)`-smooth, i.e., every prime factor `r ∣ q - 1` satisfies `r ≤ Y ^ (23 / 50)`.

**Main results**

- `PaperLib.Nat.exists_card_smoothShiftedPrimesMod_Icc_ge`: for every `W ≥ 1` and `c` coprime to `W`, there exist `c₀ > 0` and `Y₀ ≥ 4` such that for all `Y ≥ Y₀`, at least `c₀ * (Y / Real.log Y)` primes `q ≤ Y` satisfy `q ≡ c [MOD W]` and `r ≤ Y ^ (23 / 50)` for all `r ∈ (q - 1).primeFactors`.
- `PaperLib.Nat.exists_card_smoothShiftedPrimesMod_ge`: the same positive-proportion lower bound restricted to primes `q` in the upper range `Y / (Real.log Y) ^ 2 < q ≤ Y`.
- `PaperLib.Nat.card_smoothShiftedPrimesMod_Icc_four_one_one`: concrete non-vacuity witness at `Y = 4`, `W = 1`, `c = 1`.

**Literature-linked results**

- *theorem, close match* — Proves Pomerance's positive-proportion lower bound for primes in a coprime arithmetic progression whose predecessor is Y^(23/50)-smooth. (3 declarations; Pomerance 1980; Baker & Harman 1998; Fouvry 1984)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Cojocaru & Murty 2005](https://doi.org/10.1017/cbo9780511615993), *An Introduction to Sieve Methods and Their Applications*; [Pomerance 1980](https://doi.org/10.1112/s0025579300009967), *Popular values of Euler's function*; [Baker & Harman 1998](https://doi.org/10.4064/aa-83-4-331-361), *Shifted primes without large prime factors*; [Fouvry 1984](https://doi.org/10.1007/bf02392198), *Autour du théorème de Bombieri-Vinogradov*


### Smooth Shifted Primes, Equal-Divisor-Sum Coprime Pairs, and Erdős's Conjectures

`PaperLib.NumberTheory.SmoothNumbers.ShiftedPrimes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SmoothNumbers/ShiftedPrimes.lean) · 75 public theorems · 15 definitions · 896 lines

Flags: states conjecture(s)

This module formalizes finite sets of $z$-smooth shifted primes, Erdős's dyadic and cumulative smooth shifted primes conjectures, coprime integer pairs with equal sum of divisors, and Erdős Problem #824 under standard Lean axioms, following:

- cumulative and half-open finite sets `Nat.smoothShiftedPrimesUpTo` ($\mathcal{P}_a(X, z)$) and `Nat.smoothShiftedPrimesIoc` ($\mathcal{P}_a((X_1, X_2], z)$) of primes $p$ with $p - a > 0$ $z$-smooth, greatest-prime-factor characterizations via `Nat.maxPrimeFac` (with a sharpness witness at $z = 1 / 2$ for `Nat.maxPrimeFac 1 = 1`), specializations at $a = -1$ and $a = 1$, and monotonicity;
- Erdős's dyadic (`Nat.SmoothShiftedPrimesConjectureFor`, `Nat.SmoothShiftedPrimesConjecture`) and cumulative (`Nat.SmoothShiftedPrimesUpToConjectureFor`, `Nat.SmoothShiftedPrimesUpToConjecture`) smooth shifted primes conjectures as `Prop` predicates, `Filter.atTop` characterizations, cutoff-and-scale equivalence (`Nat.smoothShiftedPrimesUpToConjectureFor_iff_lt_and_mul`), dyadic-to-interval scaling and dyadic-to-cumulative implications, unconditional validity for $\delta > 1$ via Chebyshev's prime-counting bounds, and refutations at $a = 0$;
- coprime equal-divisor-sum pair sets and counts (`Nat.equalSigmaCoprimePairs`, `Nat.equalSigmaCoprimeCount`, `Nat.equalSigmaCoprimePairsReal`, `Nat.equalSigmaCoprimeCountReal`) and their squarefree counterparts, ceiling reductions to `⌈x⌉₊`, quadratic upper bounds $h(n) < n^2$ and $h(x) < x^2$, Erdős Problem #824 (`Nat.ErdosProblem824`) and its equivalences with integer cutoffs and $\lim_{x \to \infty} (\log h(x) / \log x) = 2$, and exact evaluations and separation witnesses ($h(11) = 0$, $h(12) = 1$, $(6, 11)$, $(14, 15)$, $(16, 25)$).

**Main declarations**

- `Nat.smoothShiftedPrimesUpTo`, `Nat.smoothShiftedPrimesIoc`: cumulative and half-open finite sets $\mathcal{P}_a(X, z)$ and $\mathcal{P}_a((X_1, X_2], z)$ of $z$-smooth $a$-shifted primes
- `Nat.mem_smoothShiftedPrimesUpTo_iff_maxPrimeFac`, `Nat.mem_smoothShiftedPrimesUpTo_neg_one_iff_maxPrimeFac`, `Nat.mem_smoothShiftedPrimesUpTo_one_iff_maxPrimeFac`, `Nat.mem_smoothShiftedPrimesIoc_iff_maxPrimeFac`: greatest-prime-factor characterizations
- `Nat.SmoothShiftedPrimesConjectureFor`, `Nat.SmoothShiftedPrimesConjecture`, `Nat.SmoothShiftedPrimesUpToConjectureFor`, `Nat.SmoothShiftedPrimesUpToConjecture`: Erdős's dyadic and cumulative smooth shifted primes conjectures
- `Nat.smoothShiftedPrimesUpToConjectureFor_iff_lt_and_mul`, `Nat.SmoothShiftedPrimesConjectureFor.exists_card_smoothShiftedPrimesIoc_ge`, `Nat.SmoothShiftedPrimesConjectureFor.smoothShiftedPrimesUpToConjectureFor`: cutoff-and-scale equivalence and dyadic-to-cumulative implications
- `Nat.exists_card_smoothShiftedPrimesUpTo_ge_of_one_lt`, `Nat.exists_card_smoothShiftedPrimesIoc_two_five_ge_of_one_lt`, `Nat.not_smoothShiftedPrimesConjectureFor_zero`, `Nat.not_smoothShiftedPrimesUpToConjectureFor_zero`: unconditional $\delta > 1$ Chebyshev bounds and sharpness at $a = 0$
- `Nat.equalSigmaCoprimePairs`, `Nat.equalSigmaCoprimeCount`, `Nat.equalSigmaCoprimePairsReal`, `Nat.equalSigmaCoprimeCountReal`, `Nat.squarefreeEqualSigmaCoprimePairs`, `Nat.squarefreeEqualSigmaCoprimeCount`, `Nat.squarefreeEqualSigmaCoprimePairsReal`, `Nat.squarefreeEqualSigmaCoprimeCountReal`: coprime equal-$\sigma$ pair sets and counts
- `Nat.ErdosProblem824`, `Nat.erdosProblem824_iff_nat`, `Nat.erdosProblem824_iff_tendsto_log_div_log`: Erdős Problem #824 and its equivalences

**Literature-linked results**

- *conjecture, close match* — Formalizes the dyadic smooth shifted primes conjecture at fixed parameters asserting a positive proportion of primes in (X, 2X] have X^c-smooth shifted values. (1 declaration; Pomerance 1980; Baker & Harman 1998)
- *conjecture, exact match* — Formalizes the dyadic Erdős-Pomerance conjecture on positive-density smooth shifted primes across all smoothness exponents c in (0, 1). (1 declaration; Pomerance 1980; Baker & Harman 1998)
- *conjecture, close match* — Formalizes the cumulative smooth shifted primes conjecture at fixed shift and smoothness exponent. (1 declaration; Pomerance 1980; Baker & Harman 1998)
- *conjecture, exact match* — Formalizes the cumulative Erdős-Pomerance smooth shifted primes conjecture across all nonzero integer shifts and exponents c in (0, 1). (1 declaration; Pomerance 1980; Baker & Harman 1998)
- *conjecture, close match* — Formalizes Erdős Problem 824 asserting that the count of coprime pairs 1 &lt;= a &lt; b &lt; x with sigma(a) = sigma(b) exceeds x^(2 - epsilon) for every epsilon > 0. (1 declaration; Pomerance 1980; Hildebrand & Tenenbaum 1993)
- *theorem, close match* — Establishes equivalences between dyadic and cumulative smooth shifted primes conjectures and deduces Erdős Problem 824 from smooth shifted primes. (75 declarations; Pomerance 1980; Baker & Harman 1998; Hildebrand & Tenenbaum 1993)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Pomerance 1980](https://doi.org/10.1112/s0025579300009967), *Popular values of Euler's function*; [Baker & Harman 1998](https://doi.org/10.4064/aa-83-4-331-361), *Shifted primes without large prime factors*; [Hildebrand & Tenenbaum 1993](https://doi.org/10.5802/jtnb.101), *Integers without large prime factors*


### Extension API for Smooth and Rough Parts, Divisor-Sum Bounds, and Interval Counting

`PaperLib.NumberTheory.SmoothNumbers.SmoothRoughPart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SmoothNumbers/SmoothRoughPart.lean) · 28 public theorems · 0 definitions · 529 lines

This module extends the canonical real-threshold $y$-smooth and $y$-rough parts `PaperLib.Nat.smoothPart` and `PaperLib.Nat.roughPart` (from `PaperLib.NumberTheory.ArithmeticFunction.AbundancyDensity.SmoothRough`) with divisibility, exact $p$-adic valuation, prime-factor characterization, multiplicativity, prime-power evaluation, squarefree preservation, prime-factor-count, and greatest-prime-factor APIs, together with reusable divisor-sum and interval-counting bounds.

**Main declarations**

- Extension API on `PaperLib.Nat.smoothPart` and `PaperLib.Nat.roughPart`: divisibility (`Nat.smoothPart_dvd`, `Nat.roughPart_dvd`), exact $p$-adic valuation formulas (`Nat.factorization_smoothPart`, `Nat.factorization_roughPart`), prime-factor characterizations (`Nat.mem_primeFactors_smoothPart`, `Nat.mem_primeFactors_roughPart`, `Nat.le_of_mem_primeFactors_smoothPart`, `Nat.lt_of_mem_primeFactors_roughPart`), multiplicativity (`Nat.smoothPart_mul`, `Nat.roughPart_mul`), prime and prime-power evaluations (`Nat.smoothPart_prime`, `Nat.roughPart_prime`, `Nat.smoothPart_prime_pow`, `Nat.roughPart_prime_pow`), squarefree preservation (`Nat.squarefree_smoothPart`, `Nat.squarefree_roughPart`), total prime-factor counting (`Nat.cardFactors_roughPart_le`, `Nat.cardFactors_smoothPart_le`, `Nat.cardFactors_smoothPart_add_cardFactors_roughPart`), greatest prime factor bound (`Nat.maxPrimeFac_smoothPart_le`), and concrete witnesses at $y = 3, n = 30$ (`Nat.smoothPart_three_thirty`, `Nat.roughPart_three_thirty`).
- `ArithmeticFunction.sigma_one_le_sq`: pointwise bound $\sigma_1(n) \le n^2$.
- `ArithmeticFunction.sum_Icc_sigma_one_le_sq`: average bound $\sum_{m=1}^M \sigma_1(m) \le M^2$ for all $M \in \mathbb{N}$.
- `ArithmeticFunction.sigma_one_le_exp_eleven_mul_log_log`: explicit Landau-type upper bound $\sigma_1(v) \le e^{11} v \log \log v$ for $v \ge 8$.
- `ArithmeticFunction.exists_const_sigma_one_le_mul_log_log`: global bound $\sigma_1(v) \le C v \log \log(3v)$ for all $v \ge 1$.
- `Nat.card_filter_Icc_modEq_le`: residue-class counting bound in $[1, M]$ modulo $Q > 0$, $\#\{1 \le n \le M : n \equiv r \pmod{Q}\} \le 1 + M / Q$.
- `Real.sum_Icc_inv_sq_gt_le`: telescoping tail bound $\sum_{T < d \le N} 1 / d^2 \le 2 / T$ for $T \ge 1$.

**Literature-linked results**

- *theorem, close match* — Establishes divisibility, valuation, multiplicativity, prime-factor-count, and divisor-sum bounds for canonical smooth and rough parts of natural numbers. (28 declarations; Hildebrand & Tenenbaum 1993; Canfield, Erdős & Pomerance 1983)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Hildebrand & Tenenbaum 1993](https://doi.org/10.5802/jtnb.101), *Integers without large prime factors*; [Canfield, Erdős & Pomerance 1983](https://doi.org/10.1016/0022-314x(83)90002-1), *On a problem of Oppenheim concerning "factorisatio numerorum"*


### Størmer Numbers and the Everest–Harman Asymptotic Density Conjecture

`PaperLib.NumberTheory.SmoothNumbers.StormerDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SmoothNumbers/StormerDensity.lean) · 19 public theorems · 3 definitions · 324 lines

Flags: states conjecture(s)

This module defines Størmer numbers—positive integers `n` such that `n ^ 2 + 1` has a prime factor at least `2 * n`, equivalently `n ^ 2 + 1 ∉ Nat.smoothNumbers (2 * n)`—together with their smooth-number and greatest-prime-factor characterizations and the Everest–Harman asymptotic density conjecture. All results in this module are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Nat.IsStormerNumber`: predicate characterizing natural numbers `n ≥ 1` for which `n ^ 2 + 1` admits a prime divisor `p ≥ 2 * n`.
- `Nat.stormerNumbers`: the set `{n : ℕ | Nat.IsStormerNumber n}` of Størmer numbers.
- `Nat.EverestHarmanStormerConjecture`: canonical open conjecture that `Nat.stormerNumbers` has asymptotic natural density `Real.log 2` (Everest and Harman 2008, Conjecture 1.5).

**Main results**

- `Nat.isStormerNumber_iff_not_mem_smoothNumbers`, `Nat.isStormerNumber_iff_two_mul_le_maxPrimeFac`: smooth-number and `Nat.maxPrimeFac` characterizations of Størmer numbers.
- `Nat.not_isStormerNumber_zero`, `Nat.isStormerNumber_one`, `Nat.isStormerNumber_two`, `Nat.not_isStormerNumber_three`, `Nat.not_isStormerNumber_seven`: concrete arithmetic evaluations.
- `Nat.everestHarmanStormerConjecture_iff_one_lt`, `Nat.everestHarmanStormerConjecture_iff_tendsto_card_Icc`: boundary-cutoff and inclusive `Set.Icc 1 N` counting formulations equivalent to `Nat.EverestHarmanStormerConjecture`.
- `Nat.EverestHarmanStormerConjecture.hasAsymptoticDensity_compl`, `Nat.EverestHarmanStormerConjecture.infinite_compl`: conditional consequences showing that the complement `Nat.stormerNumbersᶜ` has asymptotic natural density `1 - Real.log 2` and contains infinitely many positive non-Størmer integers.

**Literature-linked results**

- *conjecture, close match* — Formalizes the Everest-Harman conjecture that the set of Størmer numbers n >= 1 for which P+(n^2 + 1) >= 2n has natural asymptotic density log 2. (1 declaration; Lehmer 1964; Hildebrand & Tenenbaum 1993)
- *theorem, close match* — Proves smooth-number and greatest-prime-factor characterizations of Størmer numbers alongside conditional complementary-density consequences of the Everest-Harman conjecture. (19 declarations; Lehmer 1964; Hildebrand & Tenenbaum 1993)

**Sources**: [Shorey & Tijdeman 1986](https://doi.org/10.1017/cbo9780511566042), *Exponential Diophantine Equations*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Lehmer 1964](https://doi.org/10.1215/ijm/1256067456), *On a problem of Størmer*; [Hildebrand & Tenenbaum 1993](https://doi.org/10.5802/jtnb.101), *Integers without large prime factors*


### Uniform Smooth Counting Asymptotic via Logarithmic Prime-Power Identities

`PaperLib.NumberTheory.SmoothNumbers.UniformAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SmoothNumbers/UniformAsymptotics.lean) · 7 public theorems · 2 definitions · 983 lines

This module establishes Tenenbaum's unconditional uniform Dickman--de Bruijn smooth counting estimate $|\mathcal{S}(x, y)| = x\,\rho(\log x / \log y) + O(x / \log y)$ for all real numbers $x \ge y \ge 2$, following:

- exact evaluation of `Nat.smoothUpToReal x y` when $x \le y$ (`Nat.smoothUpToReal_eq_Icc_of_le`, `Nat.card_smoothUpToReal_of_le`, `Nat.abs_card_smoothUpToReal_sub_mul_dickmanRho_le_one_of_le`), together with the benchmark evaluation `(Nat.smoothUpToReal 10 3).card = 7`;
- the $p$-adic valuation sum identity `Nat.sum_smoothUpToReal_factorization_eq` and Chebyshev's logarithmic prime-power identity `Nat.sum_smoothUpToReal_log_eq` on `Nat.smoothUpToReal x y`;
- Tenenbaum's uniform smooth counting theorem `Nat.exists_abs_card_smoothUpToReal_sub_mul_dickmanRho_le_div_log`, proved unconditionally under standard Lean axioms by combining the compact-$u$ estimate on $[1, 2]$ with discrete Abel summation, Mertens' first inequality `ArithmeticFunction.mertensFirstSum_le_log`, the classical Prime Number Theorem error bound for `Chebyshev.theta`, and strong induction on $\lfloor x \rfloor_+$.

**Main declarations**

- `Nat.smoothUpToReal_eq_Icc_of_le`, `Nat.card_smoothUpToReal_of_le`, `Nat.abs_card_smoothUpToReal_sub_mul_dickmanRho_le_one_of_le`, `Nat.card_smoothUpToReal_ten_three`: trivial-smoothness regime $x \le y$ and concrete benchmark
- `Nat.sum_smoothUpToReal_factorization_eq`, `Nat.sum_smoothUpToReal_log_eq`: $p$-adic valuation and logarithmic prime-power identities over $y$-smooth integers up to $x$
- `Nat.exists_abs_card_smoothUpToReal_sub_mul_dickmanRho_le_div_log`: Tenenbaum's unconditional uniform bound $\bigl||\mathcal{S}(x, y)| - x\,\rho(\log x / \log y)\bigr| \le C (x / \log y)$ for all $x \ge y \ge 2$

**Literature-linked results**

- *theorem, exact match* — Proves Tenenbaum's unconditional uniform smooth counting estimate Psi(x, y) = x * rho(log x / log y) + O(x / log y) for all x >= y >= 2. (7 declarations; Tenenbaum 2015; Hildebrand & Tenenbaum 1993; Hildebrand 1986)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Hildebrand & Tenenbaum 1993](https://doi.org/10.5802/jtnb.101), *Integers without large prime factors*; [Hildebrand 1986](https://doi.org/10.1016/0022-314x(86)90013-2), *On the number of positive integers ≤ x and free of prime factors > y*


