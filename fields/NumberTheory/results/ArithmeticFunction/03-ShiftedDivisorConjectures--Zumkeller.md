# Arithmetic Function — ShiftedDivisorConjectures – Zumkeller

Area `PaperLib.NumberTheory.ArithmeticFunction` of DeepMind's PaperLib: 184 modules, 5,259 public theorems, 656 definitions. This file is part 3 of 3 (29 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ShiftedDivisorConjectures` | 51 | Shifted Divisor Convolution Kernels, Unconditional Summability, and Open Conjectures |
| `ShiftedPrimeDivisor` | 14 | Shifted-Prime Divisor Reciprocal Bounds and Pollack's Divisibility Estimate |
| `ShiftedPrimeMoments` | 22 | Halberstam's Second Moment and Reciprocal-Prime Weighted Moments of $\omega(p - 1)$ |
| `ShiftedPrimeOmega` | 30 | Prachar's Shifted-Prime Divisor Count and Second-Moment Identities |
| `SigmaGcd` | 7 | Pollack's Bound on $\gcd(n, \sigma_1(n))$ and Minimal Threshold Divisors |
| `SigmaReal` | 44 | Real-Exponent Divisor Power Sums and Riemann Zeta Comparison Bounds |
| `SmithDeterminant` | 46 | Factor-Closed Sets, Smith–Mansion–Apostol GCD Determinants, and LCM Determinants |
| `SquarefreeDensity` | 21 | Squarefree Reciprocal Density and Balazard's Identity |
| `SquarefullPart` | 48 | Squarefull Numbers, Squarefull–Squarefree Decomposition, and Prime Divisor Differences |
| `StronglyAdditive` | 16 | Strongly Additive Arithmetic Functions and the Billingsley–Kubilius Central Limit Theorem |
| `StronglyMultiplicative` | 47 | Strongly Multiplicative Arithmetic Functions, the Radical, and Geometric Mean Identities |
| `TotientDistribution` | 36 | Schoenberg's Limiting Distribution for the Totient Quotient $n / \varphi(n)$ |
| `TotientHyperbola` | 20 | Dirichlet Hyperbola Method and Totient Partial Sums |
| `TotientPreimage` | 47 | Euler Totient Preimages and Carmichael's Totient Conjecture |
| `TotientRatioMoment` | 20 | Moments of Euler's Totient Ratio |
| `TotientSum` | 34 | Asymptotic Partial Sums of Euler's Totient Function Along Arithmetic Progressions |
| `UnitShiftTotient` | 29 | The Unit-Shift Totient Function and Linear Congruences |
| `UnitaryConvolution` | 79 | Exact Divisors, Cohen's Unitary Convolution Algebra, and Unitary Totient |
| `UnitaryDivisors` | 78 | Unitary Divisors, Eckford Cohen's Unitary Convolution Ring, and Unitary Möbius Inversion |
| `VaughanWooleyFactor` | 17 | Ramanujan Sum GCD Bounds, Vaughan--Wooley Factorization, and Squarefree Counting |
| `VonMangoldtBounds` | 1 | Explicit Remainder Bound for Second-Order von Mangoldt Logarithmic Sums |
| `VonMangoldtExplicit` | 5 | Explicit Second-Order von Mangoldt Formula and Constant Certification |
| `WigertBound` | 11 | Wigert's Upper Bound on the Divisor-Counting Function |
| `WigertDivisor` | 16 | Wigert's Sub-Polynomial Divisor Bound |
| `WintnerMeanValue` | 27 | Wintner's Mean-Value Theorem and Discrete Partial Summation |
| `WirsingAsymptotics` | 2 | Wirsing–Odoni Asymptotics for Bounded Completely Multiplicative Functions |
| `WirsingEulerProduct` | 5 | Ordered Euler Product Convergence and Abelian Limit for Completely Multiplicative Functions |
| `WirsingPrimeMeans` | 11 | Prime Mean Estimates for Bounded Multiplicative Functions |
| `Zumkeller` | 40 | Zumkeller Numbers and Divisor Subset-Sum Interval Theory |

### Shifted Divisor Convolution Kernels, Unconditional Summability, and Open Conjectures

`PaperLib.NumberTheory.ArithmeticFunction.ShiftedDivisorConjectures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/ShiftedDivisorConjectures.lean) · 51 public theorems · 12 definitions · 1,194 lines

Flags: 3 formalization caveats · states conjecture(s)

This module develops the reusable index carrier, unconditional divisor growth and Taylor cancellation estimates, unconditional absolute summability theorems (under standard Lean axioms), and canonical open-conjecture predicates for infinite shifted divisor convolution sums over nonzero integer pairs $n_1 + n_2 = n$ ($n \neq 0$) arising in string-theoretic scattering amplitudes and analytic number theory.

**Main definitions**

- `ArithmeticFunction.ShiftedConvPair`: canonical `@[ext]` index structure of pairs $(n_1, n_2) \in (\mathbb{Z} \setminus \{0\})^2$ satisfying $n_1 + n_2 = n$, equipped with coordinate subtraction identities (`snd_eq_sub`, `fst_eq_sub`, `fst_ne_self`, `snd_ne_self`), symmetry equivalence `swap`, negation equivalence `negEquiv`, subtype projection equivalence `equivSubtype`, `natEmbedding`, `DecidableEq`, and `Countable` and `Infinite` instances.
- `ArithmeticFunction.chesterKernel`, `ArithmeticFunction.chesterKernel_def`, `ArithmeticFunction.fedosovaKlingerLoganKernel₁`, `ArithmeticFunction.fedosovaKlingerLoganKernel₁_def`, `ArithmeticFunction.fedosovaKlingerLoganKernel₂`, `ArithmeticFunction.fedosovaKlingerLoganKernel₂_def`: the three real-valued weight kernels for shifted $\sigma_2$ and $\sigma_0$ convolutions, together with negation and swap invariances.
- `ArithmeticFunction.ChesterShiftedConvolutionConjecture`, `ArithmeticFunction.FedosovaKlingerLoganFirstConjecture`, `ArithmeticFunction.FedosovaKlingerLoganSecondConjecture`, `ArithmeticFunction.FedosovaKlingerLoganZeroConjecture`: canonical open-conjecture `Prop` predicates with `_def` and `_iff` lemmas, eliminators, and unconditional reductions to positive shifts $n > 0$.

**Main results**

- `ArithmeticFunction.card_divisors_le_rpow_one_third`, `ArithmeticFunction.sigma_zero_le_rpow_one_third`, `ArithmeticFunction.sigma_two_le_cube`, `ArithmeticFunction.sigma_two_cast_le_cube`, `ArithmeticFunction.sigma_two_le_rpow_seven_thirds`: elementary sublinear power bound $\sigma_0(k) \le 256\, k^{1/3}$ for $k \neq 0$ and polynomial bounds $\sigma_2(k) \le k^3$ and $\sigma_2(k) \le 256\, k^{7/3}$.
- `ArithmeticFunction.abs_log_one_sub_add_sum_le`, `ArithmeticFunction.abs_chesterKernel_le`, `ArithmeticFunction.abs_fedosovaKlingerLoganKernel₁_le`, `ArithmeticFunction.abs_fedosovaKlingerLoganKernel₂_le`: sharp asymptotic Taylor cancellation bounds of orders $O(|n|^6 / |m|^6)$, $O(|n|^2 / |m|^2)$, and $O(|n|^4 / |m|^4)$ for $|m| \ge 2|n|$ ($n \neq 0$).
- `ArithmeticFunction.summable_chesterShiftedConv_real`, `ArithmeticFunction.summable_chesterShiftedConv`, `ArithmeticFunction.summable_fedosovaKlingerLoganFirst`, `ArithmeticFunction.summable_fedosovaKlingerLoganFirst_complex`, `ArithmeticFunction.summable_fedosovaKlingerLoganSecond`, `ArithmeticFunction.summable_fedosovaKlingerLoganSecond_complex`: unconditional summability in $\mathbb{R}$ and $\mathbb{C}$ of all three conjectural series for every $n \neq 0$.
- `ArithmeticFunction.chesterShiftedConvolutionConjecture_iff_pos`, `ArithmeticFunction.fedosovaKlingerLoganFirstConjecture_iff_pos`, `ArithmeticFunction.fedosovaKlingerLoganSecondConjecture_iff_pos`, `ArithmeticFunction.fedosovaKlingerLoganZeroConjecture_iff_pos`: unconditional reductions of the open conjectures to positive shifts $n > 0$.

**Literature-linked results**

- *conjecture, exact match* — Formulates the open Chester-Green-Pufu-Wang-Wen shifted sigma_2 convolution identity arising from four-graviton scattering in N = 4 super-Yang-Mills theory. (1 declaration; Chester, Green, Pufu et al. 2021; Fedosova & Klinger-Logan 2024)
- *conjecture, exact match* — Formulates the first open Fedosova-Klinger-Logan shifted sigma_0 logarithmic convolution conjecture. (1 declaration; Fedosova & Klinger-Logan 2024)
- *conjecture, exact match* — Formulates the second open Fedosova-Klinger-Logan shifted sigma_0 cubic-logarithmic convolution conjecture. (1 declaration; Fedosova & Klinger-Logan 2024)
- *conjecture, exact match* — Formulates the combined open Fedosova-Klinger-Logan shifted sigma_0 convolution conjecture pairing both kernel identities. (1 declaration; Fedosova & Klinger-Logan 2024)
- *theorem, exact match* — Proves polynomial divisor growth bounds, asymptotic Taylor-cancellation decay of the Chester and Fedosova-Klinger-Logan weight kernels, and unconditional absolute summability of all three shifted divisor convolution series. (51 declarations; Fedosova & Klinger-Logan 2024; Chester, Green, Pufu et al. 2021)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Apostol 1990](https://doi.org/10.1007/978-1-4612-0999-7), *Modular Functions and Dirichlet Series in Number Theory*; [Chester, Green, Pufu et al. 2021](https://doi.org/10.1007/jhep04(2021)212), *New modular invariants in N = 4 Super-Yang-Mills theory*; [Fedosova & Klinger-Logan 2024](https://doi.org/10.1016/j.jnt.2024.01.012), *Shifted convolution sums motivated by string theory*


### Shifted-Prime Divisor Reciprocal Bounds and Pollack's Divisibility Estimate

`PaperLib.NumberTheory.ArithmeticFunction.ShiftedPrimeDivisor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/ShiftedPrimeDivisor.lean) · 14 public theorems · 1 definitions · 882 lines

This module establishes reusable elementary and sieve-theoretic estimates for primes dividing shifted integers $p + 1$, finite-product divisor factorization, ordered factorizations into factors strictly greater than $1$, and Pollack's upper bounds on squarefree integers $V$ with $d \mid \sigma_1(V)$:

- **Shifted-prime Brun--Titchmarsh reciprocal bound**: `Nat.sum_inv_primesLE_dvd_add_one_le` bounds $\sum_{p \le \lfloor Z \rfloor_+,\, w \mid p + 1} 1/p \le 111 (\log\log Z) / \varphi(w)$ for $w \ge 1$ and $Z \ge e^e$, and `Nat.div_totient_le_exp_two_mul_cardFactors_div` bounds $w / \varphi(w) \le \exp(2 \Omega(w) / y)$ when every prime factor of $w \ne 0$ exceeds $y \ge 2$.
- **Divisor factorization over finite products**: `Nat.dvd_finset_prod_exists_factor` decomposes any divisor $d \mid \prod_{i \in S} a_i$ into factors $f_i \mid a_i$ with $\prod_{i \in S} f_i = d$.
- **Ordered factorizations into integers $> 1$**: `Nat.orderedGtOneFactorizations d` constructs the finite set of ordered lists $L$ with $\prod L = d$ and all entries $> 1$ (empty at $d = 0$), together with `Nat.mem_orderedGtOneFactorizations`, `Nat.length_le_cardFactors_of_mem_orderedGtOneFactorizations`, and `Nat.card_orderedGtOneFactorizations_le` bounding its size by $\Omega(d)^{\Omega(d)}$ without squarefree assumptions.
- **Pollack's $d \mid \sigma_1(V)$ estimates**: `Nat.card_filter_squarefree_dvd_sigma_le` and `Nat.sum_inv_filter_squarefree_dvd_sigma_le` bound the count up to $Z \le X$ and the reciprocal sum up to $X \ge e^e$ of squarefree $V$ with $d \mid \sigma_1(V)$.

**Main declarations**

- `Nat.sum_inv_primesLE_dvd_add_one_le`, `Nat.div_totient_le_exp_two_mul_cardFactors_div`
- `Nat.dvd_finset_prod_exists_factor`
- `Nat.orderedGtOneFactorizations`, `Nat.orderedGtOneFactorizations_def`, `Nat.orderedGtOneFactorizations_zero`, `Nat.orderedGtOneFactorizations_one`, `Nat.mem_orderedGtOneFactorizations`, `Nat.mem_orderedGtOneFactorizations_six`, `Nat.not_mem_orderedGtOneFactorizations_six`, `Nat.length_le_cardFactors_of_mem_orderedGtOneFactorizations`, `Nat.card_orderedGtOneFactorizations_le`
- `ArithmeticFunction.sigma_one_eq_prod_add_one_of_squarefree`
- `Nat.card_filter_squarefree_dvd_sigma_le`, `Nat.sum_inv_filter_squarefree_dvd_sigma_le`

**Literature-linked results**

- *theorem, close match* — Proves Brun-Titchmarsh reciprocal bounds for primes p with w | p + 1, Omega(d)^Omega(d) ordered-factorization bounds, and Pollack's counting and reciprocal estimates for squarefree V with d | sigma_1(V). (14 declarations; Pollack 2011; Luca & Pomerance 2015; Baker & Harman 1998)

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Pollack 2011](https://doi.org/10.1307/mmj/1301586311), *On the greatest common divisor of a number and its sum of divisors*; [Hille 1936](https://doi.org/10.4064/aa-2-1-134-144), *A problem in "Factorisatio Numerorum"*; [Luca & Pomerance 2015](https://doi.org/10.4064/aa168-2-6), *The range of the sum-of-proper-divisors function*; [Baker & Harman 1998](https://doi.org/10.4064/aa-83-4-331-361), *Shifted primes without large prime factors*


### Halberstam's Second Moment and Reciprocal-Prime Weighted Moments of $\omega(p - 1)$

`PaperLib.NumberTheory.ArithmeticFunction.ShiftedPrimeMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/ShiftedPrimeMoments.lean) · 22 public theorems · 2 definitions · 1,261 lines

This module develops two reusable families of unconditional moment estimates for the number of distinct prime factors $\omega(p - 1)$ (`ArithmeticFunction.cardDistinctFactors (p - 1)`) over shifted primes, powered by the full-moduli Bombieri–Vinogradov theorem for progression prime counts in `PaperLib.NumberTheory.ArithmeticFunction.ProgressionPrimeCount`:

1. **Halberstam's second moment for $\omega(p - 1)$**: defines the truncated prime-factor count `ArithmeticFunction.shiftedOmegaTrunc` and the shifted prime reciprocal sum `ArithmeticFunction.shiftedPrimeRecipSum`, proves the exact first and second moment identities in terms of `Nat.primeCountingMod`, and establishes the unconditional $O(T \log \log T / \log T)$ variance bound for $\omega(p - 1) - \log \log T$ over $p \le T$.
2. **Reciprocal-prime weighted first and second moments**: combines dyadic decomposition, Abel summation, and Bombieri–Vinogradov to prove $O(\log \log x)$ and $O((\log \log x)^2)$ bounds for the $1/p$-weighted first and second moments of $\omega(p - 1) - \log \log p$ over primes $3 \le p \le x$ under standard Lean axioms.

**Main declarations**

- `ArithmeticFunction.shiftedOmegaTrunc`, `ArithmeticFunction.shiftedOmegaTrunc_def`, `ArithmeticFunction.shiftedOmegaTrunc_zero`, `ArithmeticFunction.shiftedOmegaTrunc_one`, `ArithmeticFunction.shiftedOmegaTrunc_two`, `ArithmeticFunction.shiftedOmegaTrunc_of_lt_two`, `ArithmeticFunction.shiftedOmegaTrunc_le_cardDistinctFactors`, `ArithmeticFunction.shiftedOmegaTrunc_mono`, `ArithmeticFunction.shiftedOmegaTrunc_three_seven`, `ArithmeticFunction.shiftedOmegaTrunc_two_seven`.
- `ArithmeticFunction.cardDistinctFactors_sub_shiftedOmegaTrunc_lt`, `ArithmeticFunction.cardDistinctFactors_sub_shiftedOmegaTrunc_le_four`, `ArithmeticFunction.sum_primesLE_shiftedOmegaTrunc`, `ArithmeticFunction.sum_primesLE_shiftedOmegaTrunc_sq`.
- `ArithmeticFunction.shiftedPrimeRecipSum`, `ArithmeticFunction.shiftedPrimeRecipSum_def`, `ArithmeticFunction.shiftedPrimeRecipSum_nonneg`, `ArithmeticFunction.shiftedPrimeRecipSum_mono`, `ArithmeticFunction.mertensSecondSum_le_shiftedPrimeRecipSum`, `ArithmeticFunction.shiftedPrimeRecipSum_sub_mertensSecondSum_le_one`, `ArithmeticFunction.abs_shiftedPrimeRecipSum_sub_log_log_le`, `ArithmeticFunction.exists_sum_primesLE_omega_sub_one_sub_log_log_sq_le`.
- `ArithmeticFunction.exists_abs_sum_primesLE_omega_sub_one_sub_log_log_div_le`, `ArithmeticFunction.exists_sum_primesLE_omega_sub_one_sub_log_log_sq_div_le`.

**Literature-linked results**

- *theorem, close match* — Proves Halberstam's O(T log log T / log T) variance bound for omega(p - 1) - log log T and reciprocal-prime weighted first and second moment bounds via Bombieri-Vinogradov. (22 declarations; Erdős 1935; Erdős & Pomerance 1985; Hildebrand 1989; Bombieri 1965)

**Sources**: [Elliott 1979](https://doi.org/10.1007/978-1-4612-9989-9), *Probabilistic Number Theory I*; [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Erdős 1935](https://doi.org/10.1093/qmath/os-6.1.205), *On the normal number of prime factors of p - 1 and some related problems concerning Euler's φ-function*; [Erdős & Pomerance 1985](https://doi.org/10.1216/rmj-1985-15-2-343), *On the normal number of prime factors of φ(n)*; [Hildebrand 1989](https://doi.org/10.1112/plms/s3-59.2.209), *Additive and Multiplicative Functions on Shifted Primes*; [Bombieri 1965](https://doi.org/10.1112/s0025579300005313), *On the large sieve*


### Prachar's Shifted-Prime Divisor Count and Second-Moment Identities

`PaperLib.NumberTheory.ArithmeticFunction.ShiftedPrimeOmega` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/ShiftedPrimeOmega.lean) · 30 public theorems · 4 definitions · 617 lines

Flags: states conjecture(s)

Prachar's shifted-prime divisor finset $\mathcal{P}^*(n) = \{p \text{ prime} : p - 1 \mid n\}$ ($n \ge 1$, empty at $n = 0$), the shifted-prime divisor count $\omega^*(n) = |\mathcal{P}^*(n)|$ (Prachar 1955; Erdős–Prachar 1955), its real-cutoff truncation $\omega^*_{\le y}(n)$, the exact floor-LCM double-counting identity for $\sum_{1 \le n \le N} \omega^*_{\le y}(n)^2$, the sharp boundary second-moment comparison against $\sum_{1 \le n \le \lfloor x \rfloor_+} \omega^*(n)^2$, the Murty–Murty Euler-totient GCD prime-pair LCM identity (R. M. Murty and V. K. Murty 2021), unconditional upper and $\sqrt{x}$-truncated lower second-moment sandwiches, Abel summation (integration by parts) for progression prime reciprocals $\sum_{p \in \mathcal{P}_d(x)} 1/p$, and the canonical statement of the open Murty–Murty conjecture (`Nat.MurtyOmegaStarConjecture`).

**Main declarations**

- `Nat.shiftedPrimeDivisors`, `Nat.omegaStar`: shifted-prime divisor finset and Prachar's shifted-prime divisor count $\omega^*(n)$, with `Nat.mem_shiftedPrimeDivisors_iff`, `Nat.omegaStar_eq_ncard`, concrete evaluations at $0, 1, 2, 6$, `Nat.one_le_omegaStar`, and `Nat.omegaStar_le_card_divisors`.
- `Nat.omegaStarLE`: truncated shifted-prime divisor count $\omega^*_{\le y}(n)$, monotonicity and boundary comparisons (`Nat.omegaStarLE_le_omegaStar`, `Nat.omegaStar_eq_omegaStarLE_of_lt`, `Nat.omegaStar_le_omegaStarLE_add_one`), exact floor-LCM second moment (`Nat.sum_Icc_omegaStarLE_sq_eq`), and $4\sqrt{x} + 1$ truncation comparison (`Nat.sum_Icc_omegaStar_sq_sub_omegaStarLE_sq_bounds`).
- `Nat.sum_primesLE_inv_lcm_sub_one_eq`, `Nat.sum_Icc_omegaStar_sq_le_mul_sum_inv_lcm_add`, `Nat.mul_sum_totient_primesCongrOne_sqrt_sub_le_sum_Icc_omegaStar_sq`: exact Euler-totient GCD prime-pair LCM identity and unconditional upper and $\sqrt{x}$-truncated lower second-moment bounds for $\omega^*$.
- `Nat.sum_inv_primesCongrOne_eq_add_integral`, `Nat.integral_primeCountingMod_div_sq_le_sum_inv`, `Nat.integral_primeCountingMod_div_sq_le_sum_inv_sub_one`: integration by parts for $\sum_{p \in \mathcal{P}_d(x)} 1/p$ and $[x^{3/4}, x]$ integral lower bounds for $\sum_{p \in \mathcal{P}_d(x)} 1/p$ and $\sum_{p \in \mathcal{P}_d(x)} 1/(p - 1)$.
- `Nat.MurtyOmegaStarConjecture`, `Nat.MurtyOmegaStarConjecture.isTheta`: open conjecture of R. M. Murty and V. K. Murty (2021) asserting $\sum_{n \le x} \omega^*(n)^2 \sim C x \log x$ for some $C > 0$, together with its $\Theta(x \log x)$ consequence.

**Literature-linked results**

- *conjecture, exact match* — Formulates the open Murty-Murty asymptotic conjecture for the second moment of Prachar's shifted-prime divisor count omega*(n). (1 declaration; Murty & Murty 2022; Prachar 1955)
- *theorem, exact match* — Proves floor-lcm double-counting identities, the Murty-Murty totient-gcd prime-pair lcm formula, unconditional upper and sqrt(x)-truncated lower second-moment bounds for omega*(n), and progression prime-reciprocal Abel summation. (30 declarations; Prachar 1955; Murty & Murty 2022; Erdős 1935)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Murty & Murty 2022](https://doi.org/10.46298/hrj.2022.8343), *A variant of the Hardy-Ramanujan theorem*; [Prachar 1955](https://doi.org/10.1007/bf01302992), *Über die Anzahl der Teiler einer natürlichen Zahl, welche die Form p - 1 haben*; [Erdős 1935](https://doi.org/10.1093/qmath/os-6.1.205), *On the normal number of prime factors of p - 1 and some related problems concerning Euler's φ-function*


### Pollack's Bound on $\gcd(n, \sigma_1(n))$ and Minimal Threshold Divisors

`PaperLib.NumberTheory.ArithmeticFunction.SigmaGcd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/SigmaGcd.lean) · 7 public theorems · 1 definitions · 1,083 lines

This module establishes the minimal-divisor threshold lemma, the acyclic prime-divisibility 2-coloring lemma for squarefree integers, the Erdős–Szekeres counting bound for integers with large powerful part, Pollack's power-saving upper bound on integers $1 \le n \le \lfloor X \rfloor_+$ with $\gcd(n, \sigma_1(n)) > G$, and concrete divisor-gcd witnesses. All results are proved unconditionally under standard Lean axioms.

**Main results**

- `PaperLib.Nat.exists_dvd_gt_le_mul`: minimal divisor $D \mid n$ with $T < D \le T P$.
- `PaperLib.Nat.exists_coprime_mul_dvd_sigma_of_squarefree`: acyclic prime-divisibility 2-coloring for squarefree $b$ and $d \mid \gcd(b, \sigma_1(b))$ with all prime factors $\ge 4$.
- `PaperLib.Nat.card_filter_powerfulPart_gt_le`: Erdős–Szekeres counting bound $\#\{1 \le n \le \lfloor X \rfloor_+ : \mathrm{powerfulPart}(n) > T\} \le 14 X / \sqrt{T}$.
- `PaperLib.Nat.exists_rho_card_filter_gcd_sigma_gt_le`: Pollack's bound $\#\{1 \le n \le \lfloor X \rfloor_+ : \gcd(n, \sigma_1(n)) > G\} \le X / G^\rho$.
- `PaperLib.Nat.gcd_sigma_one_six`, `PaperLib.Nat.gcd_sigma_one_120`, `PaperLib.Nat.gcd_sigma_one_seven`: concrete witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves minimal threshold divisor existence, acyclic prime-divisibility 2-coloring for squarefree integers, powerful-tail counting bounds, and Pollack's power-saving upper bound on #{n &lt;= X : gcd(n, sigma_1(n)) > G}. (7 declarations; Pollack 2011; Golomb 1970)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Hall & Tenenbaum 1988](https://doi.org/10.1017/cbo9780511566004), *Divisors*; [Pollack 2011](https://doi.org/10.1307/mmj/1301586311), *On the greatest common divisor of a number and its sum of divisors*; [Golomb 1970](https://doi.org/10.1080/00029890.1970.11992598), *Powerful Numbers*


### Real-Exponent Divisor Power Sums and Riemann Zeta Comparison Bounds

`PaperLib.NumberTheory.ArithmeticFunction.SigmaReal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/SigmaReal.lean) · 44 public theorems · 1 definitions · 746 lines

This module defines the real-exponent divisor power sum $\sigma_s(n) = \sum_{d \mid n} d^s$ (`ArithmeticFunction.sigmaReal s`) as an element of `ArithmeticFunction ℝ` for arbitrary real exponents $s \in \mathbb{R}$, develops its algebraic, multiplicative, submultiplicative, and zeta-comparison API, establishes a finite prime-support abundancy upper bound, and records elementary monotonicity, upper-bound, and large-$s$ asymptotic theorems for $s \mapsto \mathrm{Re}\,\zeta(s)$ on $(1, \infty)$.

**Main declarations**

- `ArithmeticFunction.sigmaReal`: the real-exponent divisor power sum $\sigma_s(n) = \sum_{d \mid n} d^s$ as an `ArithmeticFunction ℝ`.
- `ArithmeticFunction.sigmaReal_def`, `ArithmeticFunction.sigmaReal_zero_arg`, `ArithmeticFunction.sigmaReal_one`, `ArithmeticFunction.sigmaReal_nonneg`, `ArithmeticFunction.sigmaReal_pos`, `ArithmeticFunction.sigmaReal_pos_iff`, `ArithmeticFunction.one_le_sigmaReal`, `ArithmeticFunction.one_lt_sigmaReal`, `ArithmeticFunction.sigmaReal_natCast`, `ArithmeticFunction.sigmaReal_zero_right`, `ArithmeticFunction.sigmaReal_neg_one_eq_reciprocalDivisorSum`, `ArithmeticFunction.sigmaReal_neg`, `ArithmeticFunction.sigmaReal_div_rpow_eq_sigmaReal_neg`, `ArithmeticFunction.sigmaReal_prime_pow`, `ArithmeticFunction.sigmaReal_prime_pow_eq_geom_sum`, `ArithmeticFunction.sigmaReal_prime`, `ArithmeticFunction.isMultiplicative_sigmaReal`, `ArithmeticFunction.sigmaReal_mul_of_coprime`, `ArithmeticFunction.sigmaReal_mono_left`: basic evaluation, positivity, inversion, prime-power, multiplicativity, and monotonicity API.
- `ArithmeticFunction.sigmaReal_prime_pow_add_le`, `ArithmeticFunction.rpow_mul_sigmaReal_prime_pow_le`, `ArithmeticFunction.sigmaReal_mul_le_mul`, `ArithmeticFunction.rpow_mul_sigmaReal_le_sigmaReal_mul`: unconditional submultiplicativity and scaling inequalities for all $s \in \mathbb{R}$.
- `ArithmeticFunction.prod_primeFactors_one_add_rpow_neg_le_sigmaReal_neg`, `ArithmeticFunction.prod_primeFactors_one_add_rpow_neg_le_sigmaReal_div`, `ArithmeticFunction.sigmaReal_div_rpow_le_card_divisors`, `ArithmeticFunction.sigmaReal_neg_le_re_riemannZeta`, `ArithmeticFunction.sigmaReal_div_rpow_le_re_riemannZeta`, `ArithmeticFunction.one_le_sigmaReal_div_rpow`, `ArithmeticFunction.one_lt_sigmaReal_div_rpow`: Euler-product lower bounds and divisor-count / zeta upper bounds.
- `ArithmeticFunction.abundancyIndex_le_prod_of_small_primes`, `ArithmeticFunction.abundancyIndex_lt_prod_of_small_primes`, `ArithmeticFunction.sigma_one_div_le_prod_of_small_primes`, `ArithmeticFunction.sigma_one_div_lt_prod_of_small_primes`: finite prime-support abundancy upper bounds under $m < (\prod_{p \in T} p) P_0$.
- `Real.one_lt_re_riemannZeta`, `Real.strictAntiOn_re_riemannZeta`, `Real.re_riemannZeta_le_div_sub_one`, `Real.re_riemannZeta_le_one_add_two_rpow_add`, `Real.tendsto_re_riemannZeta_atTop`, `Real.re_riemannZeta_two_bounds`: strict lower bound, strict antitonicity, integral-test upper bounds, limit at $+\infty$, and witness at $s = 2$ for $\mathrm{Re}\,\zeta(s)$ on $(1, \infty)$.
- `ArithmeticFunction.sigmaReal_six_neg_one`, `ArithmeticFunction.sigmaReal_mul_le_mul_strict_witness`, `ArithmeticFunction.rpow_mul_sigmaReal_strict_witness`, `ArithmeticFunction.sigma_one_div_twelve_lt_prod_two_three`: concrete evaluation and strictness witnesses.

**Literature-linked results**

- *theorem, close match* — Proves coprime multiplicativity, negative-exponent duality sigma_{-s}(n) = n^(-s) * sigma_s(n), prime-support Euler-product abundancy bounds, and comparison bounds against Re(zeta(s)). (44 declarations; Tenenbaum 2015; Hall & Tenenbaum 1988; Dickson 1913)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Hall & Tenenbaum 1988](https://doi.org/10.1017/cbo9780511566004), *Divisors*; [Dickson 1913](https://doi.org/10.2307/2370405), *Finiteness of the Odd Perfect and Primitive Abundant Numbers with n Distinct Prime Factors*


### Factor-Closed Sets, Smith–Mansion–Apostol GCD Determinants, and LCM Determinants

`PaperLib.NumberTheory.ArithmeticFunction.SmithDeterminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/SmithDeterminant.lean) · 46 public theorems · 6 definitions · 694 lines

This module develops factor-closed finite subsets of `ℕ`, divisibility incidence matrices, $f$-evaluated greatest-common-divisor and least-common-multiple matrices, the Smith–Mansion–Apostol GCD matrix factorization and determinant formula, weighted positive definiteness of GCD matrices over star-ordered commutative domains, and Smith's LCM determinant formulas:

1. **Factor-closed sets and GCD/LCM matrices**: defines `Finset.IsFactorClosed` on `Finset ℕ`, its `DecidablePred` instance, closure under union and intersection, factor-closure of `∅`, `Finset.Icc 1 n`, and `N.divisors`, and non-examples (`{2}`, `{0, 1}`), together with `Matrix.gcdMatrix`, `Matrix.lcmMatrix`, `Matrix.gcdMatrixFinset`, `Matrix.lcmMatrixFinset`, and the divisibility incidence matrix `Matrix.dvdIncidenceMatrix`, which is unit upper triangular whenever `0 ∉ S`.
2. **Smith–Mansion–Apostol GCD factorization and determinant**: proves `gcdMatrixFinset (g * ζ) S = (dvdIncidenceMatrix R S)ᵀ * diagonal g * dvdIncidenceMatrix R S` and Möbius inversion `gcdMatrixFinset f S = (dvdIncidenceMatrix R S)ᵀ * diagonal (f * μ) * dvdIncidenceMatrix R S` for any factor-closed `S` over any commutative ring `R`, deducing `(gcdMatrixFinset f S).det = ∏ d ∈ S, (f * μ) d` and the Jordan and Euler totient power specializations.
3. **Weighted positive definiteness**: proves that over any star-ordered commutative integral domain `R`, `gcdMatrixFinset f S` is positive definite whenever `S` is factor-closed and `0 < (f * μ) d` on `S`, and `gcdMatrix f x` is positive definite for any injective nonzero finite tuple `x : I → ℕ` whenever `0 < (f * μ) d` for all `d ≠ 0`.
4. **Smith's LCM determinant formula**: proves the diagonal-congruence reduction and determinant identity `(lcmMatrixFinset f S).det = ∏ d ∈ S, (f d ^ 2 * (h * μ) d)` for completely multiplicative `f` invertible on `S`, and deduces unconditionally over any commutative ring `R` that `det [lcm(x, y)^k]_{x, y ∈ S} = ∏ d ∈ S, (J_k(d) * ∏ p ∈ d.primeFactors, (-p^k))` along with its `k = 1` Euler-totient specializations.

**Main declarations**

- `Finset.IsFactorClosed`, `Finset.instDecidablePredIsFactorClosed`, `Finset.isFactorClosed_Icc_one`, `Finset.isFactorClosed_divisors`: factor-closed finite sets of positive integers, decidability, and canonical families.
- `Matrix.gcdMatrix`, `Matrix.lcmMatrix`, `Matrix.gcdMatrixFinset`, `Matrix.lcmMatrixFinset`, `Matrix.dvdIncidenceMatrix`: $f$-evaluated GCD/LCM matrices and divisibility incidence matrices.
- `Matrix.isUpperTriangular_dvdIncidenceMatrix`, `Matrix.det_dvdIncidenceMatrix`: unit upper triangularity and determinant `1` of `dvdIncidenceMatrix` when `0 ∉ S`.
- `Matrix.gcdMatrixFinset_mul_zeta`, `Matrix.gcdMatrixFinset_eq_transpose_mul_diagonal_mul`, `Matrix.det_gcdMatrixFinset`, `Matrix.det_gcd_pow_finset`, `Matrix.det_gcd_finset`, `Matrix.det_gcd_Icc_one`, `Matrix.det_gcd_divisors`: Smith–Mansion–Apostol matrix factorization and GCD determinant formulas.
- `Matrix.posDef_gcdMatrixFinset`, `Matrix.posDef_gcdMatrix`: weighted positive definiteness of $f$-GCD matrices over star-ordered commutative domains.
- `Matrix.lcmMatrixFinset_eq_diagonal_mul_gcdMatrixFinset_mul_diagonal`, `Matrix.det_lcmMatrixFinset_of_mul_eq_one`, `Matrix.det_lcmMatrixFinset_of_isUnit`, `Matrix.det_lcm_pow_finset`, `Matrix.det_lcm_finset`, `Matrix.det_lcm_Icc_one`: Smith's LCM matrix congruence and unconditional power determinant formulas.

**Literature-linked results**

- *theorem, exact match* — Proves the Smith-Mansion-Apostol triangular incidence factorization and determinant formula on factor-closed sets, positive definiteness criteria for gcd matrices, and Smith's lcm determinant formula. (46 declarations; Beslin & Ligh 1989; Haukkanen, Wang & Sillanpää 1997; McCarthy 1986; Bhat 1991)

**Sources**: [McCarthy 1986](https://doi.org/10.1007/978-1-4613-8620-9), *Introduction to Arithmetical Functions*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Beslin & Ligh 1989](https://doi.org/10.1016/0024-3795(89)90572-7), *Greatest common divisor matrices*; [Haukkanen, Wang & Sillanpää 1997](https://doi.org/10.1016/s0024-3795(96)00192-9), *On Smith's determinant*; [McCarthy 1986](https://doi.org/10.4153/cmb-1986-020-1), *A Generalization of Smith's Determinant*; [Bhat 1991](https://doi.org/10.1016/0024-3795(91)90051-w), *On greatest common divisor matrices and their applications*


### Squarefree Reciprocal Density and Balazard's Identity

`PaperLib.NumberTheory.ArithmeticFunction.SquarefreeDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/SquarefreeDensity.lean) · 21 public theorems · 13 definitions · 1,074 lines

This module defines the unweighted Möbius and von Mangoldt reciprocal and logarithmic sums and their main-term remainders, establishes explicit squarefree reciprocal and inverse-square-root bounds via the $36$-periodic sieve majorant $\mathbf{1}_{4 \nmid n,\, 9 \nmid n}$, and proves Balazard's second-order fractional-part identity together with sharp fractional-part integral bounds. All results hold unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.ArithmeticFunction.moebiusReciprocalSum`: Möbius reciprocal sum $m(x) = \sum_{1 \le n \le \lfloor x \rfloor_+} \mu(n) / n$.
- `PaperLib.ArithmeticFunction.vonMangoldtReciprocalSum`: first-order von Mangoldt reciprocal sum $S_\Lambda(x) = \sum_{1 \le n \le \lfloor x \rfloor_+} \Lambda(n) / n$.
- `PaperLib.ArithmeticFunction.vonMangoldtLogSum`: second-order von Mangoldt logarithmic sum $L_2(x) = \sum_{1 \le n \le \lfloor x \rfloor_+} (\Lambda(n) / n) \log(x / n)$.
- `PaperLib.ArithmeticFunction.vonMangoldtErrorOne`: first-order remainder $E_1(x) = S_\Lambda(x) - \log x + \gamma$.
- `PaperLib.ArithmeticFunction.vonMangoldtErrorTwo`: second-order remainder $E_2(c, x) = L_2(x) - (\frac{1}{2} \log^2 x - \gamma \log x + c)$.

**Main results**

- `PaperLib.ArithmeticFunction.sum_abs_moebius_div_le`, `PaperLib.ArithmeticFunction.sum_abs_moebius_div_sqrt_le`, `PaperLib.ArithmeticFunction.sum_Ioc_abs_moebius_div_le`: explicit upper bounds for $\sum |\mu(n)| / n$ and $\sum |\mu(n)| / \sqrt{n}$ via the $36$-periodic sieve majorant.
- `PaperLib.ArithmeticFunction.half_checkMoebiusSum_two_sub_log_add_gamma`, `PaperLib.ArithmeticFunction.abs_half_checkMoebiusSum_two_sub_log_add_gamma_le`, `PaperLib.ArithmeticFunction.integral_fract_div_sq_le_one_sub_gamma`, `PaperLib.ArithmeticFunction.integral_fract_div_sq_Icc_le`: Balazard's second-order fractional-part identity and sharp fractional-part integral bounds.

**Sources**: [Ramaré 2014](https://doi.org/10.1090/s0025-5718-2014-02914-1), *Explicit estimates on several summatory functions involving the Moebius function*


### Squarefull Numbers, Squarefull–Squarefree Decomposition, and Prime Divisor Differences

`PaperLib.NumberTheory.ArithmeticFunction.SquarefullPart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/SquarefullPart.lean) · 48 public theorems · 4 definitions · 811 lines

This module develops the theory of squarefull (powerful) positive integers, the canonical multiplicative decomposition $n = \mathrm{sf}(n)\,\mathrm{sfp}(n)$ into squarefull and squarefree parts, and sharp structural bounds for the prime-divisor excess $B(n) - \beta(n)$:

1. **Squarefull integers (`Nat.IsSquarefull`)**: predicates and basic closure properties under coprime multiplication and prime powers $p^k$ ($k \ge 2$), together with the Golomb representation `Nat.exists_sq_mul_cube_of_isSquarefull` ($s = a^2 b^3$ for $a, b \ge 1$).
2. **Squarefull/squarefree decomposition (`Nat.squarefullPart`, `Nat.squarefreeCofactor`)**: exact coprime factorization $n = \mathrm{sf}(n)\,\mathrm{sfp}(n)$ (`Nat.squarefullPart_mul_squarefreeCofactor`) and uniqueness (`Nat.eq_squarefullPart_and_squarefreeCofactor_of_mul_eq`).
3. **Excess $B(n) - \beta(n)$ and finiteness of squarefull fibres**: dependence solely on `Nat.squarefullPart` (`ArithmeticFunction.sumPrimeFactors_sub_sumDistinctPrimeFactors_eq_squarefullPart`), value-set characterization (`N ≠ 1`), sharp quadratic bound $4\,(B(s) - \beta(s))^2 \le 9\,s$ (`ArithmeticFunction.four_mul_sq_sumPrimeFactors_sub_le_of_isSquarefull`), exponential bound $s \le 3^{B(s) - \beta(s)}$ (`ArithmeticFunction.le_three_pow_sumPrimeFactors_sub_of_isSquarefull`), and explicit finiteness of squarefull fibres `ArithmeticFunction.squarefullDiffFinset` and `ArithmeticFunction.finite_isSquarefull_sumPrimeFactors_sub_eq`.

**Main definitions**

- `Nat.IsSquarefull`: predicate asserting `1 ≤ s` and `2 ≤ s.factorization p` for every prime factor `p ∈ s.primeFactors`.
- `Nat.squarefullPart`, `Nat.squarefreeCofactor`: canonical projections to the squarefull part $\mathrm{sf}(n)$ and unitary squarefree cofactor $\mathrm{sfp}(n)$.
- `ArithmeticFunction.squarefullDiffFinset`: finite set `{s ∈ Icc 1 (3 ^ N) | s.IsSquarefull ∧ B(s) - β(s) = N}` realizing each squarefull fibre of $B - \beta$.

**Main results**

- `Nat.isSquarefull_iff`, `Nat.isSquarefull_prime_pow_iff`, `Nat.IsSquarefull.four_le_of_ne_one`, `Nat.isSquarefull_mul_iff_of_coprime`, `Nat.isSquarefull_iff_exists_sq_mul_cube`: closure and $a^2 b^3$ characterization of squarefull integers.
- `Nat.squarefullPart_mul_squarefreeCofactor`, `Nat.isSquarefull_squarefullPart`, `Nat.squarefree_squarefreeCofactor`, `Nat.coprime_squarefullPart_squarefreeCofactor`, `Nat.eq_squarefullPart_and_squarefreeCofactor_of_mul_eq`: existence and uniqueness of the coprime squarefull–squarefree decomposition.
- `ArithmeticFunction.sumPrimeFactors_sub_sumDistinctPrimeFactors`, `ArithmeticFunction.sumPrimeFactors_sub_sumDistinctPrimeFactors_eq_squarefullPart`, `ArithmeticFunction.sumPrimeFactors_sub_sumDistinctPrimeFactors_mul_of_coprime`, `ArithmeticFunction.sumPrimeFactors_sub_sumDistinctPrimeFactors_eq_zero_iff`, `ArithmeticFunction.sumPrimeFactors_sub_sumDistinctPrimeFactors_ne_one`, `ArithmeticFunction.exists_isSquarefull_sumPrimeFactors_sub_eq`: squarefull reduction, coprime additivity, and full image characterization (`N ≠ 1`) of $B(n) - \beta(n)$.
- `ArithmeticFunction.four_mul_sq_sumPrimeFactors_sub_le_of_isSquarefull`, `ArithmeticFunction.le_three_pow_sumPrimeFactors_sub_of_isSquarefull`, `ArithmeticFunction.mem_squarefullDiffFinset`, `ArithmeticFunction.finite_isSquarefull_sumPrimeFactors_sub_eq`: sharp quadratic and exponential upper bounds for squarefull integers and finiteness of fibres, together with explicit examples `Nat.isSquarefull_seventyTwo`, `ArithmeticFunction.squarefullDiffFinset_one`, `ArithmeticFunction.four_mem_squarefullDiffFinset_two`, and `ArithmeticFunction.four_mul_sq_sumPrimeFactors_sub_sixteen`.

**Literature-linked results**

- *theorem, close match* — Proves s = a^2 * b^3 representations, unique coprime squarefull-squarefree decomposition, dependence of B(n) - beta(n) on the squarefull part, sharp quadratic/exponential bounds, and fiber finiteness. (48 declarations; Golomb 1970; Alladi & Erdős 1977)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Golomb 1970](https://doi.org/10.1080/00029890.1970.11992598), *Powerful Numbers*; [Alladi & Erdős 1977](https://doi.org/10.2140/pjm.1977.71.275), *On an additive arithmetic function*


### Strongly Additive Arithmetic Functions and the Billingsley–Kubilius Central Limit Theorem

`PaperLib.NumberTheory.ArithmeticFunction.StronglyAdditive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/StronglyAdditive.lean) · 16 public theorems · 3 definitions · 1,121 lines

Develops real-valued strongly additive arithmetic functions, their prime-cutoff truncations, discrete Slutsky perturbation and mean-scale transfer lemmas on initial integer intervals `[1, ⌊x⌋₊]`, and the Billingsley–Kubilius method-of-moments central limit theorem for truncated strongly additive functions under standard Lean axioms.

**Main declarations**

- `ArithmeticFunction.stronglyAdditive`, `ArithmeticFunction.stronglyAdditive_def`, `ArithmeticFunction.stronglyAdditive_zero`, `ArithmeticFunction.stronglyAdditive_one`, `ArithmeticFunction.stronglyAdditive_prime`, `ArithmeticFunction.stronglyAdditive_prime_pow`, `ArithmeticFunction.stronglyAdditive_mul_of_coprime`, `ArithmeticFunction.stronglyAdditive_one_eq_cardDistinctFactors`: real-valued strongly additive arithmetic functions and their algebraic API.
- `ArithmeticFunction.stronglyAdditiveTrunc`, `ArithmeticFunction.stronglyAdditiveTrunc_def`, `ArithmeticFunction.stronglyAdditiveTrunc_zero`, `ArithmeticFunction.stronglyAdditiveTrunc_one`, `ArithmeticFunction.stronglyAdditiveTrunc_prime_of_le`, `ArithmeticFunction.stronglyAdditiveTrunc_prime_of_lt`, `ArithmeticFunction.abs_stronglyAdditive_sub_trunc_le`: prime-cutoff truncation, prime evaluation, and deterministic large-prime tail bound.
- `ArithmeticFunction.tendsto_card_Icc_le_of_tendsto_approx`, `ArithmeticFunction.tendsto_card_Icc_le_of_mean_scale_equiv`: discrete Slutsky perturbation and asymptotic mean-scale transfer against `ProbabilityTheory.cdf (ProbabilityTheory.gaussianReal 0 1)`.
- `ArithmeticFunction.tendsto_card_Icc_stronglyAdditiveTrunc_gaussian`: Billingsley–Kubilius method-of-moments central limit theorem for truncated strongly additive functions.

**Literature-linked results**

- *theorem, exact match* — Proves discrete Slutsky perturbation and mean-scale transfer lemmas on [1, floor(x)] together with the Billingsley-Kubilius Gaussian central limit theorem for truncated strongly additive functions. (16 declarations; Kubilius 1964; Erdős & Kac 1940; Rényi & Turán 1958; Harper 2009)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Elliott 1980](https://doi.org/10.1007/978-1-4612-9992-9), *Probabilistic Number Theory II: Central Limit Theorems*; [Kubilius 1964](https://doi.org/10.1090/mmono/011), *Probabilistic Methods in the Theory of Numbers*; [Erdős & Kac 1940](https://doi.org/10.2307/2371483), *The Gaussian Law of Errors in the Theory of Additive Number Theoretic Functions*; [Rényi & Turán 1958](https://doi.org/10.4064/aa-4-1-71-84), *On a theorem of Erdős-Kac*; [Harper 2009](https://doi.org/10.1017/s0305004109002412), *Two new proofs of the Erdős-Kac Theorem, with bound on the rate of convergence, by Stein's method for distributional approximations*


### Strongly Multiplicative Arithmetic Functions, the Radical, and Geometric Mean Identities

`PaperLib.NumberTheory.ArithmeticFunction.StronglyMultiplicative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/StronglyMultiplicative.lean) · 47 public theorems · 3 definitions · 581 lines

Flags: 1 formalization caveat

This module develops strongly multiplicative arithmetic functions on `ArithmeticFunction R`, the squarefree kernel (`PaperLib.ArithmeticFunction.radical`) as an arithmetic function, geometric means of initial segments of real-valued arithmetic functions, and Legendre-style logarithmic prime-power and prime summation identities under standard Lean axioms.

**Main definitions**

- `PaperLib.ArithmeticFunction.IsStronglyMultiplicative`: predicate for a multiplicative arithmetic function satisfying `f (p ^ k) = f p` for every prime `p` and every `k ≠ 0`.
- `PaperLib.ArithmeticFunction.radical`: the squarefree kernel as an `ArithmeticFunction ℕ`.
- `PaperLib.ArithmeticFunction.geomMean`: geometric mean `(∏ k ∈ Finset.Icc 1 n, f k) ^ ((n : ℝ)⁻¹)` of the first `n` values of `f`.

**Main results**

- `PaperLib.ArithmeticFunction.isStronglyMultiplicative_iff_eq_prodPrimeFactors`: global characterization via `prodPrimeFactors`, together with `apply_eq_prod_primeFactors`, `apply_eq_apply_radical`, and `eq_iff_eq_on_primes`.
- Closure under `pmul`, `ppow`, `pdiv`, `natCast`, and `intCast`, with `1`, `ζ`, and `radical` as examples and `ArithmeticFunction.id` and `μ` as non-examples.
- `PaperLib.ArithmeticFunction.IsMultiplicative.sum_Icc_log_eq_sum_prime_pow`: Legendre-style logarithmic prime-power summation identity for positive multiplicative functions.
- `PaperLib.ArithmeticFunction.IsStronglyMultiplicative.sum_Icc_log_eq_sum_primesLE` and `PaperLib.ArithmeticFunction.IsStronglyMultiplicative.mul_log_geomMean_eq_sum_primesLE`: vanishing of higher prime-power terms for positive strongly multiplicative functions, specialized to `ω` and `radical`.

**Literature-linked results**

- *theorem, close match* — Proves prime-factor product and radical-invariance characterizations of strongly multiplicative functions together with geometric-mean and Legendre logarithmic prime-power summation identities. (47 declarations; Schwarz & Spilker 1994; Hardy & Wright 2008)

**Sources**: [McCarthy 1986](https://doi.org/10.1007/978-1-4613-8620-9), *Introduction to Arithmetical Functions*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Schwarz & Spilker 1994](https://doi.org/10.1017/cbo9781107359963), *Arithmetical Functions*; [Cohen 1960](https://doi.org/10.1007/bf01180473), *Arithmetical functions associated with the unitary divisors of an integer*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*


### Schoenberg's Limiting Distribution for the Totient Quotient $n / \varphi(n)$

`PaperLib.NumberTheory.ArithmeticFunction.TotientDistribution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/TotientDistribution.lean) · 36 public theorems · 8 definitions · 1,028 lines

Flags: 1 formalization caveat

Proves I. Schoenberg's 1928 theorem (*Über die asymptotische Verteilung reeller Zahlen mod 1*, Math. Z. 28 (1928), 171--199) unconditionally under standard Lean axioms: the reciprocal Euler totient quotient `Nat.totientRatio n = n / φ(n)` possesses an everywhere-defined, uniformly continuous limiting upper-tail distribution function `Nat.totientDistribution : ℝ → ℝ`.

**Main declarations**

- `Nat.totientRatio`, `Nat.totientRatioUpperTail`: $n / \varphi(n)$ and its upper-tail sets.
- `Nat.eq_of_prod_prime_div_sub_one_eq`, `Nat.eq_of_sum_log_prime_div_sub_one_eq`: injectivity of prime Euler-factor multiplicative products and logarithmic sums.
- `Nat.totientLogDistribution`, `Nat.totientDistribution`: logarithmic and multiplicative Schoenberg upper-tail distribution functions (`Nat.totientLogDistribution_eq_totientDistribution_exp`, `Nat.hasAsymptoticDensity_log_totientRatio_ge`, `Nat.totientLogDistribution_of_nonpos`, `Nat.uniformContinuous_totientLogDistribution`).
- `Nat.continuous_totientDistribution`, `Nat.uniformContinuous_totientDistribution`, `Nat.antitone_totientDistribution`, `Nat.totientDistribution_of_le_one`, `Nat.totientDistribution_le_one_div_log`, `Nat.tendsto_totientDistribution_atBot`, `Nat.tendsto_totientDistribution_atTop`: analytic properties and explicit tail bound of `Nat.totientDistribution`.
- `Nat.hasAsymptoticDensity_totientRatioUpperTail`, `Nat.tendsto_card_Icc_totientRatio_ge`, `Nat.tendsto_card_Iic_totientRatio_ge`, `Nat.tendstoUniformly_card_Icc_totientRatio_ge`, `Nat.one_half_le_totientDistribution_two`, `Nat.totientDistribution_two_lt_one`: pointwise/uniform density convergence and interior non-degeneracy bounds.

**Literature-linked results**

- *theorem, exact match* — Proves prime subset-sum log-ratio uniqueness, primorial-periodic Cauchy approximations, and Schoenberg's theorem establishing existence and uniform continuity of the limiting distribution of n / phi(n). (36 declarations; Schoenberg 1928; Erdős 1935)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Elliott 1979](https://doi.org/10.1007/978-1-4612-9989-9), *Probabilistic Number Theory I*; [Schoenberg 1928](https://doi.org/10.1007/bf01181156), *Über die asymptotische Verteilung reeller Zahlen mod 1*; [Erdős 1935](https://doi.org/10.1093/qmath/os-6.1.205), *On the normal number of prime factors of p - 1 and some related problems concerning Euler's φ-function*


### Dirichlet Hyperbola Method and Totient Partial Sums

`PaperLib.NumberTheory.ArithmeticFunction.TotientHyperbola` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/TotientHyperbola.lean) · 20 public theorems · 1 definitions · 865 lines

This module develops the Dirichlet hyperbola method for arithmetic functions, its quantitative $O(x^{3/2})$ error bound for partial sums of Euler's totient function $\varphi(n)$, and exact and asymptotic counts of coprime lattice pairs in $[1, N]^2$:

1. **Hyperbola lattice region** (`PaperLib.ArithmeticFunction.hyperbolaRegion`): defines the finite set of positive integer pairs $(d, m) \in [1, \lfloor x \rfloor]^2$ with $dm \le x$, establishes its membership characterization and symmetry under coordinate swap, and equates partial sums $\sum_{1 \le n \le x} (g * h)(n)$ of Dirichlet convolutions to sums over `hyperbolaRegion x`.
2. **Dirichlet hyperbola identities** (`PaperLib.ArithmeticFunction.sum_Icc_mul_eq_dirichletHyperbola_real`, `PaperLib.ArithmeticFunction.sum_Icc_mul_eq_dirichletHyperbola`): decomposes `hyperbolaRegion x` for any $a > 0$ and $b = x / a$ into the union of the horizontal slice $d \le a$ and vertical slice $m \le b$ minus their $[1, \lfloor a \rfloor] \times [1, \lfloor b \rfloor]$ intersection, deducing both the real-cutoff and natural-cutoff hyperbola summation formulas as well as the symmetric square-root cutoff and divisor-count specialization.
3. **Quantitative $O(x^{3/2})$ Euler totient bound** (`PaperLib.ArithmeticFunction.abs_sum_Icc_totient_sub_three_div_pi_sq_mul_sq_le`, `PaperLib.ArithmeticFunction.exists_abs_sum_Icc_totient_sub_le_rpow`, `PaperLib.ArithmeticFunction.isBigO_sum_Icc_totient_sub_rpow`): applies the Dirichlet hyperbola identity to $\varphi = \mu * \mathrm{id}$ at $a = b = \sqrt{x}$ together with $\sum_{n=1}^\infty \mu(n) / n^2 = 6 / \pi^2$ to obtain the explicit error bound $|\sum_{n \le x} \varphi(n) - \frac{3}{\pi^2} x^2| \le \frac{9}{2} x^{3/2}$ for all $x \ge 1$.
4. **Coprime lattice pair counts and density** (`PaperLib.ArithmeticFunction.card_coprime_Icc_prod_Icc`, `PaperLib.ArithmeticFunction.cast_card_coprime_Icc_prod_Icc_int`, `PaperLib.ArithmeticFunction.exists_abs_card_coprime_Icc_prod_Icc_sub_le`, `PaperLib.ArithmeticFunction.tendsto_card_coprime_Icc_prod_Icc_div_sq`): relates the number of coprime pairs in $[1, N]^2$ to $2 \sum_{b=1}^N \varphi(b) - 1$, establishes an $O(N^{3/2})$ quantitative error bound around $\frac{6}{\pi^2} N^2$, and proves convergence of the coprimality density to $6 / \pi^2$.

**Main declarations**

- `PaperLib.ArithmeticFunction.hyperbolaRegion`, `PaperLib.ArithmeticFunction.hyperbolaRegion_def`, `PaperLib.ArithmeticFunction.mem_hyperbolaRegion_iff`, `PaperLib.ArithmeticFunction.sum_Icc_mul_eq_sum_hyperbolaRegion`: hyperbola lattice region and partial-sum identity for Dirichlet convolutions.
- `PaperLib.ArithmeticFunction.sum_Icc_mul_eq_dirichletHyperbola_real`, `PaperLib.ArithmeticFunction.sum_Icc_mul_eq_dirichletHyperbola`, `PaperLib.ArithmeticFunction.sum_Icc_mul_eq_dirichletHyperbola_sqrt`: real-cutoff, natural-cutoff, and square-root-cutoff Dirichlet hyperbola identities.
- `PaperLib.ArithmeticFunction.abs_sum_Icc_totient_sub_three_div_pi_sq_mul_sq_le`, `PaperLib.ArithmeticFunction.exists_abs_sum_Icc_totient_sub_le_rpow`, `PaperLib.ArithmeticFunction.isBigO_sum_Icc_totient_sub_rpow`: explicit $O(x^{3/2})$ error bound and asymptotic relation for $\sum_{n \le x} \varphi(n)$.
- `PaperLib.ArithmeticFunction.card_coprime_Icc_prod_Icc`, `PaperLib.ArithmeticFunction.cast_card_coprime_Icc_prod_Icc_int`, `PaperLib.ArithmeticFunction.exists_abs_card_coprime_Icc_prod_Icc_sub_le`, `PaperLib.ArithmeticFunction.isBigO_card_coprime_Icc_prod_Icc_sub_rpow`, `PaperLib.ArithmeticFunction.tendsto_card_coprime_Icc_prod_Icc_div_sq`: exact formulas, $O(N^{3/2})$ bound, and limiting density $6 / \pi^2$ for coprime lattice pairs in $[1, N]^2$.
- `PaperLib.ArithmeticFunction.hyperbolaRegion_six`, `PaperLib.ArithmeticFunction.card_coprime_Icc_prod_Icc_four`, `PaperLib.ArithmeticFunction.not_card_coprime_Icc_prod_Icc_at_zero`: concrete benchmark evaluations and boundary sharpness witness.

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Euler Totient Preimages and Carmichael's Totient Conjecture

`PaperLib.NumberTheory.ArithmeticFunction.TotientPreimage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/TotientPreimage.lean) · 47 public theorems · 3 definitions · 546 lines

Flags: states conjecture(s)

This module develops reusable Layer 3 infrastructure for the positive preimage sets `Nat.totientPreimage k = {n : ℕ | 0 < n ∧ n.totient = k}` of Euler's totient function, their canonical finite computable representation `Nat.totientPreimageFinset k`, elementary doubling and prime-power divisibility tools for totient equations, and the canonical (under standard Lean axioms) statement of Carmichael's Totient Conjecture (`Nat.CarmichaelTotientConjecture`).

**Main declarations**

- `Nat.totientPreimage`, `Nat.totientPreimage_def`, `Nat.mem_totientPreimage`, `Nat.mem_totientPreimage_of_pos`, `Nat.totientPreimage_zero`, `Nat.totientPreimage_one`, `Nat.totientPreimage_two`, `Nat.prime_pow_mem_totientPreimage_one_iff`, `Nat.totientPreimage_eq_empty_of_odd_of_one_lt`, `Nat.le_two_mul_sq_of_mem_totientPreimage`, `Nat.le_sq_of_odd_of_mem_totientPreimage`, `Nat.totientPreimage_subset_Icc`, `Nat.finite_totientPreimage`: positive totient preimage sets, basic membership API, odd-totient vanishing, and quadratic finiteness bounds.
- `Nat.totientPreimageFinset`, `Nat.totientPreimageFinset_def`, `Nat.mem_totientPreimageFinset`, `Nat.mem_totientPreimageFinset_iff_mem`, `Nat.coe_totientPreimageFinset`, `Nat.ncard_totientPreimage`, `Nat.totientPreimageFinset_zero`, `Nat.totientPreimage_three`, `Nat.totientPreimage_four`, `Nat.totientPreimage_six`: canonical finite filter representation and exact evaluations for small totient values.
- `Nat.two_mul_mem_totientPreimage_iff`, `Nat.totient_dvd_of_mem_totientPreimage`, `Nat.prime_sub_one_dvd_of_mem_totientPreimage`, `Nat.prime_pow_totient_dvd_of_mem_totientPreimage`, `Nat.prime_pow_mul_sub_one_dvd_of_mem_totientPreimage`, `Nat.sq_prime_dvd_of_mem_totientPreimage`, `Nat.factorization_of_mem_totientPreimage`, `Nat.prime_dvd_iff_of_mem_totientPreimage`, `Nat.sq_dvd_iff_of_mem_totientPreimage`, `Nat.exists_ne_totient_eq_of_not_four_dvd`, `Nat.exists_ne_mem_totientPreimage_of_not_four_dvd`: odd-doubling invariance, prime and prime-power divisibility constraints, exact valuation identities, and automatic non-uniqueness whenever `4 ∤ n`.
- `Nat.CarmichaelTotientConjecture`, `Nat.carmichaelTotientConjecture_def`, `Nat.carmichaelTotientConjecture_iff`, `Nat.carmichaelTotientConjecture_iff_finset`, `Nat.carmichaelTotientConjecture_iff_forall_exists_ne`, `Nat.carmichaelTotientConjecture_iff_forall_four_dvd`, `Nat.carmichaelTotientConjecture_tfae`, `Nat.two_le_ncard_totientPreimage_of_nonempty`, `Nat.exists_ne_mem_totientPreimage`, `Nat.ncard_raw_totient_zero_eq_one`, `Nat.ncard_preimage_id_eq_one`, `Nat.ncard_totientPreimage_one`, `Nat.ncard_totientPreimage_two`, `Nat.ncard_totientPreimage_three`, `Nat.ncard_totientPreimage_four`, `Nat.ncard_totientPreimage_six`: Carmichael's Totient Conjecture, equivalences under standard Lean axioms, conditional multiplicity bounds, and sharpness / non-tautology witnesses.

**Literature-linked results**

- *conjecture, exact match* — Formulates Carmichael's open totient conjecture asserting that no Euler totient preimage fiber has cardinality one. (1 declaration; Carmichael 1907; Carmichael 1922; Klee 1947; Pomerance 1980)
- *theorem, exact match* — Proves explicit upper bounds and finiteness of totient preimages, parity and prime-power divisibility obstructions on singleton fibers, five-way TFAE equivalences for Carmichael's conjecture, and exact small-k evaluations. (47 declarations; Pomerance 1980; Carmichael 1907; Carmichael 1922; Klee 1947)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Guy 2004](https://doi.org/10.1007/978-0-387-26677-0), *Unsolved Problems in Number Theory*; [Carmichael 1907](https://doi.org/10.1090/s0002-9904-1907-01453-2), *On Euler's φ-function*; [Carmichael 1922](https://doi.org/10.1090/s0002-9904-1922-03504-5), *Note on Euler's φ-function*; [Klee 1947](https://doi.org/10.1090/s0002-9904-1947-08940-0), *On a conjecture of Carmichael*; [Pomerance 1980](https://doi.org/10.1112/s0025579300009967), *Popular values of Euler's function*


### Moments of Euler's Totient Ratio

`PaperLib.NumberTheory.ArithmeticFunction.TotientRatioMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/TotientRatioMoment.lean) · 20 public theorems · 1 definitions · 872 lines

This module establishes the squarefree-divisor expansion of Euler's totient ratio $n / \varphi(n)$, its reciprocal prime-factor Euler product identities, and unconditional linear-growth upper bounds for all integer and real moments of $n / \varphi(n)$, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`): \[ \sum_{n = 1}^{N} \left(\frac{n}{\varphi(n)}\right)^k \le C_k \, N \qquad (N \in \mathbb{N}), \] with the explicit constant $C_k := \exp(4 k \cdot 2^k) > 0$, together with real-cutoff, symmetric nonzero integer-interval, and real-exponent generalizations.

**Main definitions**

- `PaperLib.Nat.totientRatioMomentConst`: explicit positive moment constant $\exp(4 k \cdot 2^k)$.

**Main results**

- `PaperLib.Nat.div_totient_eq_sum_squarefree_inv_totient`: exact squarefree-divisor expansion $n / \varphi(n) = \sum_{d \mid n,\, \mu^2(d) = 1} 1 / \varphi(d)$ for $n \neq 0$.
- `PaperLib.Nat.prod_primeFactors_one_sub_inv_eq_totient_div`, `PaperLib.Nat.inv_prod_primeFactors_one_sub_inv_eq_div_totient`: Euler-product identities relating $\prod_{p \mid n} (1 - p^{-1})$ and its reciprocal to $\varphi(n) / n$ and $n / \varphi(n)$ for $n \neq 0$.
- `PaperLib.Nat.one_le_div_totient`: pointwise lower bound $1 \le n / \varphi(n)$ for $n \neq 0$.
- `PaperLib.Nat.sum_Icc_div_totient_pow_le_nat`, `PaperLib.Nat.exists_const_sum_Icc_div_totient_pow_le_nat`: explicit and existential linear-growth bounds for integer moments over `Finset.Icc 1 N`.
- `PaperLib.Nat.sum_Icc_div_totient_pow_le`, `PaperLib.Nat.exists_const_sum_Icc_div_totient_pow_le`: real-cutoff linear-growth bounds over `Finset.Icc 1 ⌊X⌋₊` for $X \ge 1$.
- `PaperLib.Nat.exists_const_sum_Icc_int_div_totient_pow_le`: linear-growth moment bound over nonzero integers in the symmetric interval `Finset.Icc (-(A : ℤ)) A`.
- `PaperLib.Nat.exists_const_sum_Icc_div_totient_rpow_le_nat`, `PaperLib.Nat.exists_const_sum_Icc_div_totient_rpow_le`: linear-growth bounds for real moments $s \in \mathbb{R}$ over natural and real cutoffs.
- `PaperLib.Nat.div_totient_six`, `PaperLib.Nat.totientRatioMoment_six`, `PaperLib.Nat.sum_Icc_div_totient_three`, `PaperLib.Nat.sum_Icc_div_totient_sq_three`, `PaperLib.Nat.sum_Icc_int_div_totient_three`, `PaperLib.Nat.inv_prod_primeFactors_one_sub_inv_zero_ne_div_totient`: concrete evaluations and domain-guard witnesses.

**Literature-linked results**

- *theorem, close match* — Proves the squarefree-divisor reciprocal-totient identity for n / phi(n) and linear O_k(N) upper bounds for all integer and real moments of n / phi(n). (20 declarations; Schoenberg 1928; Pomerance 1980; Hardy & Wright 2008)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Schoenberg 1928](https://doi.org/10.1007/bf01181156), *Über die asymptotische Verteilung reeller Zahlen mod 1*; [Pomerance 1980](https://doi.org/10.1112/s0025579300009967), *Popular values of Euler's function*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*


### Asymptotic Partial Sums of Euler's Totient Function Along Arithmetic Progressions

`PaperLib.NumberTheory.ArithmeticFunction.TotientSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/TotientSum.lean) · 34 public theorems · 2 definitions · 1,285 lines

This module develops the classical analytic number theory of partial sums and weighted partial sums of Euler's totient function $\varphi(n)$ and its arithmetic-progression multiples $\varphi(Qn)$:

1. **Möbius reciprocal-square series**: proves `ArithmeticFunction.hasSum_moebius_div_sq`, $\sum_{n=1}^\infty \mu(n) / n^2 = 6 / \pi^2$, under standard Lean axioms via absolute convergence and the Dirichlet-convolution product against Basel's identity $\sum_{n=1}^\infty 1/n^2 = \pi^2 / 6$.
2. **Unweighted totient partial sums**: defines `Nat.totientPartialSum N = ∑ n ∈ Icc 1 N, φ n` with basic API and proves the classical Mertens--Walfisz-type asymptotic `Nat.exists_abs_totientPartialSum_sub_le`: $|\sum_{n=1}^N \varphi(n) - \frac{3}{\pi^2} N^2| \le C N \log N$ for all $N \ge 2$.
3. **Weighted totient sums**: proves matching upper and lower order bounds ($\asymp \log N$ for $\alpha = 2$, and $\asymp N^{2 - \alpha}$ for $\alpha < 2$) for $\sum_{n=1}^N \varphi(n) / n^\alpha$ (`Nat.exists_sum_totient_div_rpow_bounds`).
4. **Arithmetic-multiple totient sums and coprime residue sums**: defines `Nat.totientMulPartialSum Q N = ∑ n ∈ Icc 1 N, φ (Q * n)`, establishes the exact symmetric pairing identity `Nat.two_mul_sum_coprime_Icc` for integers coprime to $Q \ge 2$ in $[1, kQ-1]$, proves quadratic upper and lower bounds (`Nat.totientMulPartialSum_le`, `Nat.exists_totientMulPartialSum_ge`), and derives weighted asymptotic bounds `Nat.exists_sum_totient_mul_div_rpow_bounds` for all $Q \ge 1$ and $\alpha \le 2$.

**Main declarations**

- `ArithmeticFunction.hasSum_moebius_div_sq`, `ArithmeticFunction.tsum_moebius_div_sq`: $\sum_{n=1}^\infty \mu(n) / n^2 = 6 / \pi^2$.
- `Nat.cast_totient_eq_sum_moebius`: Möbius inversion identity for Euler's totient.
- `Nat.totientPartialSum`, `Nat.exists_abs_totientPartialSum_sub_le`, `Nat.exists_totientPartialSum_ge`: unweighted totient partial sums and asymptotic error bound.
- `Nat.exists_sum_totient_div_sq_bounds`, `Nat.exists_sum_totient_div_rpow_of_lt`, `Nat.exists_sum_totient_div_rpow_bounds`: weighted totient partial sums for $\alpha \le 2$.
- `Nat.totientMulPartialSum`, `Nat.two_mul_sum_coprime_Icc`, `Nat.totientMulPartialSum_le`, `Nat.exists_totientMulPartialSum_ge`, `Nat.exists_sum_totient_mul_div_sq_bounds`, `Nat.exists_sum_totient_mul_div_rpow_of_lt`, `Nat.exists_sum_totient_mul_div_rpow_bounds`: coprime interval sum identity and unweighted/weighted bounds for $\varphi(Qn)$.

**Literature-linked results**

- *theorem, exact match* — Proves sum_{n >= 1} mu(n) / n^2 = 6 / pi^2, Mertens' asymptotic (3 / pi^2) N^2 + O(N log N) for totient partial sums, and weighted and Q-multiple totient sum bounds. (34 declarations; Montgomery & Vaughan 2006; Tenenbaum 2015; Chandrasekharan 1970)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Chandrasekharan 1970](https://doi.org/10.1007/978-3-642-50026-8), *Arithmetical Functions*


### The Unit-Shift Totient Function and Linear Congruences

`PaperLib.NumberTheory.ArithmeticFunction.UnitShiftTotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/UnitShiftTotient.lean) · 29 public theorems · 2 definitions · 583 lines

This module develops two closely related topics in elementary modular arithmetic:

1. **The unit-shift totient function** $\psi(d) = \#\{a \in (\mathbb{Z}/d\mathbb{Z})^\times : a - 1 \in (\mathbb{Z}/d\mathbb{Z})^\times\}$: defines `Nat.unitShiftTotient` and packages it as `ArithmeticFunction.unitShiftTotient` in `ArithmeticFunction ℕ`, evaluates boundary values at $0, 1, 2$, proves coprime multiplicativity via the Chinese remainder isomorphism `ZMod.chineseRemainder`, establishes the prime and prime-power formulas $\psi(p) = p - 2$ and $\psi(p^k) = p^{k-1}(p - 2)$ ($k \ge 1$), derives the Euler-product and totient-ratio identities over any characteristic-zero field $R$, characterizes strict positivity $\psi(d) > 0 \iff \mathrm{Odd}(d)$, and supplies concrete witnesses $\psi(3) = 1$, $\psi(5) = 3$, and $\psi(6) = 0$.
2. **Linear congruences modulo $n$ and affine fixed points**: establishes the solvability criterion `ZMod.exists_mul_eq_iff` ($\exists x,\, \alpha x = \beta \iff \gcd(\mathrm{val}(\alpha), n) \mid \mathrm{val}(\beta)$ for $n > 0$), computes the exact solution-set cardinality `ZMod.natCard_mul_eq_of_exists` and `ZMod.natCard_mul_eq`, and characterizes when an affine map $x \mapsto ax + b$ ($a \in (\mathbb{Z}/d\mathbb{Z})^\times$, $d \neq 0$) has a unique fixed point for every $b$ by the condition $a - 1 \in (\mathbb{Z}/d\mathbb{Z})^\times$ (`ZMod.natCard_affine_fixed_eq_one_iff_forall`).

**Main declarations**

- `Nat.unitShiftTotient`, `Nat.unitShiftTotient_def`: the unit-shift totient function $\psi(d)$.
- `ArithmeticFunction.unitShiftTotient`, `ArithmeticFunction.isMultiplicative_unitShiftTotient`: arithmetic-function wrapper and coprime multiplicativity of $\psi$.
- `Nat.unitShiftTotient_prime`, `Nat.unitShiftTotient_prime_pow`: prime and prime-power closed forms for $\psi$.
- `Nat.cast_unitShiftTotient_eq_mul_prod`, `Nat.cast_unitShiftTotient_div_totient`: Euler-product and totient-ratio identities over any characteristic-zero field.
- `Nat.unitShiftTotient_pos_iff`, `Nat.unitShiftTotient_eq_zero_iff`: parity characterization of positivity and vanishing of $\psi(d)$.
- `ZMod.exists_mul_eq_iff`, `ZMod.natCard_mul_eq_of_exists`, `ZMod.natCard_mul_eq`: solvability and exact solution count for linear congruences modulo $n > 0$.
- `ZMod.natCard_affine_fixed_eq_one_iff`, `ZMod.natCard_affine_fixed_eq_one_iff_forall`, `ZMod.natCard_units_affine_fixed_eq_unitShiftTotient`: affine fixed-point uniqueness characterization and bridge to `Nat.unitShiftTotient`.

**Literature-linked results**

- *theorem, close match* — Proves coprime multiplicativity, prime-power formula p^(k-1)(p - 2), oddness characterization of positivity, linear congruence solution counts, and unique affine fixed-point criteria. (29 declarations; White 1962; Tóth 2011; Ireland & Rosen 1990)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [McCarthy 1986](https://doi.org/10.1007/978-1-4613-8620-9), *Introduction to Arithmetical Functions*; [White 1962](https://doi.org/10.2140/pjm.1962.12.777), *Iterations of generalized Euler functions*; [Tóth 2011](https://doi.org/10.48550/arxiv.1103.5861), *Menon's identity and arithmetical sums representing functions of several variables*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*


### Exact Divisors, Cohen's Unitary Convolution Algebra, and Unitary Totient

`PaperLib.NumberTheory.ArithmeticFunction.UnitaryConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/UnitaryConvolution.lean) · 79 public theorems · 10 definitions · 959 lines

For $n \ge 1$, a divisor $d \mid n$ is *unitary* (or *exact*) when $\gcd(d, n / d) = 1$, collecting the full prime power $p^{v_p(n)}$ of each prime dividing it. Building on `TauCeti.Nat.IsExactDivisor`, `TauCeti.Nat.prodPrimePow`, and `TauCeti.Nat.ExactDivisor.primeFactorsEquiv`, this module develops unitary divisor combinatorics, Eckford Cohen's unitary convolution algebra on `ArithmeticFunction R`, unitary Möbius inversion, unitary divisor power sums, and Cohen's unitary totient function:

1. **Unitary divisors and powerset bijection**: defines `Nat.unitaryDivisors` ($\mathcal{D}^*(n)$) and `Nat.unitaryDivisorsAntidiagonal` ($\mathcal{A}^*(n)$), bridges $n \neq 0$ membership to `TauCeti.Nat.IsExactDivisor`, constructs `Nat.unitaryDivisorsEquivPowersetPrimeFactors`, deduces $\#\mathcal{D}^*(n) = 2^{\omega(n)}$, characterizes squarefreeness via $\mathcal{D}^*(n) = \mathcal{D}(n)$, and evaluates $\mathcal{D}^*(p^k)$ and $\mathcal{A}^*(p^k)$.
2. **Cohen's unitary convolution algebra**: defines `ArithmeticFunction.unitaryMul` ($f \circledast g$, scoped infix `⊛`), proves its semiring, commutativity, scalar, and cast laws, equips `ArithmeticFunction.UnitaryAlgebra R` with `Semiring`, `CommSemiring`, `Ring`, `CommRing`, and `Algebra` instances, proves agreement with Dirichlet convolution on squarefree inputs, and proves multiplicativity preservation with $(f \circledast g)(p^k) = f(p^k) + g(p^k)$ ($k \ge 1$).
3. **Unitary Möbius, unitary divisor sums, and unitary totient**: defines `ArithmeticFunction.unitaryMoebius` ($\mu^*$), `ArithmeticFunction.unitarySigma` ($\sigma_k^*$), `Nat.unitaryGcd` ($(a, n)_*$), and `ArithmeticFunction.unitaryTotient` ($\varphi^*$), proving $\mu^* \circledast \zeta = \zeta \circledast \mu^* = 1$, unitary Möbius inversion, closed forms for $\sigma_k^*$, divisibility-greatest characterization of $(a, n)_*$, $\varphi^* \circledast \zeta = \mathrm{id}$, $\varphi^* = \mathrm{id} \circledast \mu^*$, multiplicativity, $\varphi^*(p^r) = p^r - 1$, the prime-factor product formula, and agreement with Euler's totient $\varphi$ on squarefree integers.

**Main declarations**

- `Nat.unitaryDivisors`, `Nat.unitaryDivisorsAntidiagonal`, `Nat.card_unitaryDivisors`, `Nat.mem_unitaryDivisors_iff_isExactDivisor`, `Nat.unitaryDivisorsEquivPowersetPrimeFactors`, `Nat.unitaryDivisors_eq_divisors_iff_squarefree`, `Nat.unitaryDivisors_prime_pow`, `Nat.unitaryDivisorsAntidiagonal_prime_pow`.
- `ArithmeticFunction.unitaryMul`, `ArithmeticFunction.UnitaryAlgebra`, `ArithmeticFunction.unitaryMul_assoc`, `ArithmeticFunction.unitaryMul_comm`, `ArithmeticFunction.unitaryMul_apply_of_squarefree`, `ArithmeticFunction.unitaryMul_zeta_apply`, `ArithmeticFunction.IsMultiplicative.unitaryMul`, `ArithmeticFunction.IsMultiplicative.unitaryMul_apply_prime_pow`.
- `ArithmeticFunction.unitaryMoebius`, `ArithmeticFunction.isMultiplicative_unitaryMoebius`, `ArithmeticFunction.unitaryMoebius_unitaryMul_zeta`, `ArithmeticFunction.unitarySigma`, `ArithmeticFunction.eq_unitaryMul_zeta_iff_eq_unitaryMul_unitaryMoebius`, `ArithmeticFunction.isMultiplicative_unitarySigma`, `ArithmeticFunction.unitarySigma_zero_apply`, `ArithmeticFunction.unitarySigma_apply_prime_pow`.
- `Nat.unitaryGcd`, `Nat.dvd_unitaryGcd_iff`, `Nat.mem_unitaryDivisors_unitaryGcd_iff`, `ArithmeticFunction.unitaryTotient`, `ArithmeticFunction.unitaryTotient_unitaryMul_zeta`, `ArithmeticFunction.coe_unitaryTotient_int_eq_id_unitaryMul_unitaryMoebius`, `ArithmeticFunction.isMultiplicative_unitaryTotient`, `ArithmeticFunction.unitaryTotient_apply_prime_pow`, `ArithmeticFunction.unitaryTotient_eq_prod_primeFactors`, `ArithmeticFunction.unitaryTotient_eq_totient_of_squarefree`.

**Literature-linked results**

- *theorem, exact match* — Proves prime-factor powerset bijections, commutative algebra structure and multiplicativity preservation of unitary convolution, unitary Mobius inversion, and closed forms for sigma_k* and phi*. (79 declarations; Cohen 1960; Cohen 1959; Schwarz & Spilker 1994)

**Sources**: [McCarthy 1986](https://doi.org/10.1007/978-1-4613-8620-9), *Introduction to Arithmetical Functions*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Cohen 1960](https://doi.org/10.1007/bf01180473), *Arithmetical functions associated with the unitary divisors of an integer*; [Cohen 1959](https://doi.org/10.2140/pjm.1959.9.13), *A class of residue systems (mod r) and related arithmetical functions. I. A generalization of Möbius inversion*; [Schwarz & Spilker 1994](https://doi.org/10.1017/cbo9781107359963), *Arithmetical Functions*


### Unitary Divisors, Eckford Cohen's Unitary Convolution Ring, and Unitary Möbius Inversion

`PaperLib.NumberTheory.ArithmeticFunction.UnitaryDivisors` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/UnitaryDivisors.lean) · 78 public theorems · 6 definitions · 874 lines

Building on `PaperLib.NumberTheory.ArithmeticFunction.UnitaryConvolution`, this module (`PaperLib.NumberTheory.ArithmeticFunction.UnitaryDivisors`) develops additional combinatorics of unitary divisors (`d ∣ n`, `n ≠ 0`, and `Nat.Coprime d (n / d)`), iterated unitary powers, and unitary divisor-count identities on `ArithmeticFunction R`:

1. **Unitary divisors, antidiagonals, and prime-factor powerset bijection** (`PaperLib.Nat`): `PaperLib.Nat.IsUnitaryDivisor`, prime factorization criteria (`PaperLib.Nat.isUnitaryDivisor_iff_factorization`), the antidiagonal equivalence `PaperLib.Nat.unitaryDivisorsEquivAntidiagonal`, and the explicit powerset bijection `PaperLib.Nat.unitaryDivisorsEquivPowerset`.
2. **Eckford Cohen's unitary convolution algebra** (`PaperLib.ArithmeticFunction`): iterated unitary powers `PaperLib.ArithmeticFunction.unitaryPow`, ring subtraction/negation laws, strict separation from Dirichlet convolution, prime-power evaluations, and preservation of `ArithmeticFunction.IsMultiplicative` under iterated unitary powers.
3. **Unitary Möbius inversion, unitary divisor count, and unitary totient** (`PaperLib.ArithmeticFunction`): pointwise unitary Möbius inversion (`PaperLib.ArithmeticFunction.sum_unitaryDivisors_eq_iff`), the unitary divisor-count function `PaperLib.ArithmeticFunction.unitaryDivisorCount` (`τ* = ζ *_u ζ`) together with Cohen's square-divisor identity `∑_{d² ∣ n} τ*(n / d²) = σ₀(n)`, and ring-generalized unitary totient convolution identities.

**Main definitions**

- `PaperLib.Nat.IsUnitaryDivisor`, `PaperLib.Nat.unitaryDivisorsEquivAntidiagonal`, `PaperLib.Nat.unitaryDivisorsEquivPowerset`: unitary divisibility predicate, antidiagonal bijection, and prime-factor powerset bijection.
- `PaperLib.ArithmeticFunction.unitaryPow`, `PaperLib.ArithmeticFunction.unitaryDivisorCount`: iterated unitary convolution powers and the unitary divisor-count function.

**Main results**

- `PaperLib.Nat.isUnitaryDivisor_iff_factorization`: prime-factorization criterion for unitary divisibility.
- `PaperLib.ArithmeticFunction.unitaryPow_add`, `PaperLib.ArithmeticFunction.IsMultiplicative.unitaryPow`: additive law and multiplicativity preservation for iterated unitary convolution powers.
- `PaperLib.ArithmeticFunction.unitaryMul_zeta_eq_iff`, `PaperLib.ArithmeticFunction.sum_unitaryDivisors_eq_iff`: unitary Möbius inversion.
- `PaperLib.ArithmeticFunction.sum_divisors_filter_isSquare_unitaryDivisorCount`, `PaperLib.ArithmeticFunction.coe_unitaryTotient_eq_unitaryMul_coe_id_coe_unitaryMoebius`: Cohen's square-divisor identity and ring-generalized unitary totient convolution identity.

**Literature-linked results**

- *theorem, exact match* — Prime-factorization characterization of unitary divisors, Eckford Cohen's unitary convolution algebra laws, multiplicativity of iterated unitary powers, unitary Mobius inversion, Cohen's square-divisor identity for tau^*, and unitary totient convolution identities. (78 declarations; Cohen 1960)

**Sources**: [Cohen 1960](https://doi.org/10.1007/bf01180473), *Arithmetical functions associated with the unitary divisors of an integer*; [McCarthy 1986](https://doi.org/10.1007/978-1-4613-8620-9), *Introduction to Arithmetical Functions*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*


### Ramanujan Sum GCD Bounds, Vaughan--Wooley Factorization, and Squarefree Counting

`PaperLib.NumberTheory.ArithmeticFunction.VaughanWooleyFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/VaughanWooleyFactor.lean) · 17 public theorems · 1 definitions · 1,290 lines

This module develops reusable multiplicative-number-theory bounds arising in fourth-moment analyses of exponential sums with multiplicative coefficients:

1. **Ramanujan sum GCD upper bound**: proves `Nat.totient_mul_le_mul_totient`, $\varphi(ab) \le a\,\varphi(b)$, and combines it with Hölder's formula (`ZMod.ramanujanSum_intCast_eq_holder`) to bound Ramanujan sums in both `ZMod` and `CircleMethod.stdExp` form by $\gcd(n, q)$.
2. **Vaughan--Wooley multiplicative quadruples factorization**: canonically factors every positive solution $m_1 m_3 = m_2 m_4$ into $m_1 = a_1 a_3$, $m_2 = a_1 a_4$, $m_3 = a_2 a_4$, $m_4 = a_2 a_3$ with $\gcd(a_3, a_4) = 1$, proves uniqueness of the coprime factorization, and transfers congruence conditions $d_1 \mid m_1 - m_2$, $d_2 \mid m_3 - m_4$ into divisibility $\mathrm{lcm}(d_1 / \gcd(a_1, d_1),\, d_2 / \gcd(a_2, d_2)) \mid a_3 - a_4$.
3. **Reciprocal totient-squared progression sum**: combines `Nat.div_totient_le_const_mul_log_log` with the reciprocal-square progression bound to estimate $\sum_{q \le Q,\, L \mid q} \varphi(q)^{-2} \le 2 e^{22} (1 + \log\log Q)^2 / L^2$.
4. **Vaughan--Wooley quadruple LCM sum bound**: proves the five-step substitution bound $$\sum_{d_1, d_2 \le B} \frac{d_1 d_2}{[d_1, d_2]^2} \sum_{1 \le a_2 \le a_1 \le B} \frac{1}{a_1^{3/2} a_2^{1/2} [d_1 / (a_1, d_1),\, d_2 / (a_2, d_2)]} \le 512\,(1 + \log B)^2,$$ together with its $a_1^{-2}$ specialization.
5. **Squarefree counting asymptotic**: proves $\mathbf{1}_{\mathrm{Squarefree}(n)} = \sum_{d^2 \mid n} \mu(d)$ and combines it with `ArithmeticFunction.tsum_moebius_div_sq` to establish $|\#\{1 \le n \le M : \text{squarefree}\} - \frac{6}{\pi^2} M| \le 3\sqrt{M} + 1$.

**Main declarations**

- `Nat.totient_mul_le_mul_totient`, `ZMod.norm_ramanujanSum_intCast_le_gcd`, `CircleMethod.norm_sum_coprime_stdExp_le_gcd`: Ramanujan sum GCD upper bounds.
- `Nat.exists_vaughanWooley_factor`, `Nat.vaughanWooley_factor_unique`, `Nat.vaughanWooley_factor_ne_of_ne`, `Nat.vaughanWooley_factor_lcm_dvd_sub`, `Nat.exists_vaughanWooley_factor_of_dvd`: Vaughan--Wooley multiplicative quadruple factorization and congruence transfer.
- `Nat.sum_Icc_dvd_inv_totient_sq_le`: reciprocal totient-squared sum along progressions.
- `Nat.sum_vaughanWooley_lcm_bound`, `Nat.sum_vaughanWooley_lcm_bound_sq`: universal logarithmic-square bounds for the Vaughan--Wooley quadruple LCM sums.
- `Nat.sum_moebius_sq_dvd`, `Nat.abs_card_squarefree_Icc_sub_le`: Möbius square-divisor identity and quantitative squarefree counting asymptotic.
- `ZMod.norm_ramanujanSum_four_two`, `Nat.vaughanWooley_factor_witness`, `Nat.card_squarefree_Icc_ten`, `Nat.sum_vaughanWooley_lcm_one`: concrete witnesses.

**Literature-linked results**

- *theorem, close match* — Proves gcd(n, q) upper bounds on Ramanujan sums via Holder's formula, unique coprime factorization of multiplicative quadruples m_1 * m_3 = m_2 * m_4 with congruence transfer, and progression sums of phi(q)^(-2). (17 declarations; Wooley 1992; Apostol 1972; Hardy & Wright 2008)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Wooley 1992](https://doi.org/10.2307/2946566), *Large Improvements in Waring's Problem*; [Apostol 1972](https://doi.org/10.2140/pjm.1972.41.281), *Arithmetical properties of generalized Ramanujan sums*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*


### Explicit Remainder Bound for Second-Order von Mangoldt Logarithmic Sums

`PaperLib.NumberTheory.ArithmeticFunction.VonMangoldtBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/VonMangoldtBounds.lean) · 1 public theorems · 1 definitions · 1,069 lines

This module combines the unconditional explicit formula for $L_2(y) = \sum_{1 \le n \le \lfloor y \rfloor_+} (\Lambda(n) / n) \log(y / n)$ from `PaperLib.NumberTheory.ArithmeticFunction.VonMangoldtExplicit` with the verified finite Riemann Hypothesis up to height $9019$ and explicit zero-counting estimates to prove the numerical remainder bound $|E_2(c_1, y)| \le \frac{3}{10000} + \frac{22}{100 \sqrt{y}} + \frac{1}{8 y^3}$ for all $y \ge 10$. All results hold unconditionally under standard Lean axioms.

**Main results**

- `PaperLib.ArithmeticFunction.abs_vonMangoldtErrorTwo_le`: explicit unconditional upper bound for $|E_2(c_1, y)|$ ($y \ge 10$).

**Sources**: Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*


### Explicit Second-Order von Mangoldt Formula and Constant Certification

`PaperLib.NumberTheory.ArithmeticFunction.VonMangoldtExplicit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/VonMangoldtExplicit.lean) · 5 public theorems · 2 definitions · 1,337 lines

This module completes the unconditional explicit formula for the second-order von Mangoldt logarithmic sum $L_2(y) = \sum_{1 \le n \le \lfloor y \rfloor_+} (\Lambda(n) / n) \log(y / n)$ by identifying the $\log y$ coefficient as $-\gamma$ and the constant term $c_1$ as $\gamma^2 - a_\infty = \gamma^2 + 2 \gamma_1$, where $\gamma$ is the Euler--Mascheroni constant and $\gamma_1$ is the first Stieltjes constant. It also certifies five-digit numerical bounds for both $\gamma$ and $c_1$ via antitone Chebyshev integral inequalities and kernel-verified fixed-point logarithm sums at $k = 200$. All results hold unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.ArithmeticFunction.vonMangoldtLogConst`: the constant term $c_1$ in the second-order explicit formula for $L_2(y)$.

**Main results**

- `PaperLib.ArithmeticFunction.vonMangoldtLogSum_eq_explicit`: unconditional second-order explicit formula for $L_2(y)$ ($y \ge 1$).
- `PaperLib.ArithmeticFunction.vonMangoldtLogConst_eq_eulerMascheroni_sq_sub_stieltjes`: identification of $c_1 = \gamma^2 - a_\infty$ with the Stieltjes limit $a_\infty = -2 \gamma_1$.
- `PaperLib.ArithmeticFunction.vonMangoldtLogConst_bounds`, `PaperLib.ArithmeticFunction.vonMangoldtLogConst_pos`: certified bounds and positivity for $c_1$ and $\gamma$.

**Sources**: Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*


### Wigert's Upper Bound on the Divisor-Counting Function

`PaperLib.NumberTheory.ArithmeticFunction.WigertBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/WigertBound.lean) · 11 public theorems · 0 definitions · 553 lines

This module proves Wigert's classical upper bound (Wigert 1907; Hardy and Wright, *An Introduction to the Theory of Numbers*, Theorem 317) on the divisor-counting function $\sigma_0(n) = |n.\mathrm{divisors}|$ completely from first principles under standard Lean axioms.

**Main results**

- `Nat.card_divisors_le_mul_rpow_of_threshold`: elementary threshold bound `(n.divisors.card : ℝ) ≤ (n : ℝ) ^ (Real.logb 2 X)⁻¹ * (2 * Real.logb 2 X) ^ ⌊X⌋₊` for `X ≥ 2` and `n ≥ 1`.
- `Nat.eventually_card_divisors_mul_lt_two_rpow_logb`: simultaneous base-`2` Wigert bound for all factorizations `a * b = n` of sufficiently large `n`.
- `Nat.eventually_card_divisors_lt_two_rpow_logb`: base-`2` Wigert bound on `n.divisors`.
- `Nat.eventually_card_divisors_mul_lt_two_rpow_log`, `Nat.eventually_card_divisors_lt_two_rpow_log`: classical natural-logarithm Wigert bounds.
- `ArithmeticFunction.eventually_sigma_zero_lt_two_rpow_logb`, `ArithmeticFunction.eventually_sigma_zero_mul_lt_two_rpow_logb`, `ArithmeticFunction.eventually_sigma_zero_lt_two_rpow_log`, `ArithmeticFunction.eventually_sigma_zero_mul_lt_two_rpow_log`: versions stated for `ArithmeticFunction.sigma 0`.
- `ArithmeticFunction.sigma_zero_twelve`, `Nat.card_divisors_twelve_le_threshold_two`: concrete numerical evaluations at `n = 12`.

**Literature-linked results**

- *theorem, exact match* — Proves Wigert's elementary prime-factorization threshold inequality and the sharp asymptotic upper bound sigma_0(n) &lt; 2^((1 + epsilon) log n / log log n). (11 declarations; Hardy & Wright 2008; Ramanujan 1915; Hall & Tenenbaum 1988)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ramanujan 1915](https://doi.org/10.1112/plms/s2_14.1.347), *Highly Composite Numbers*; [Hall & Tenenbaum 1988](https://doi.org/10.1017/cbo9780511566004), *Divisors*


### Wigert's Sub-Polynomial Divisor Bound

`PaperLib.NumberTheory.ArithmeticFunction.WigertDivisor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/WigertDivisor.lean) · 16 public theorems · 1 definitions · 589 lines

Flags: 1 formalization caveat

This module defines the Wigert weight function $W_s(t) = \exp(s \log t / \log \log t)$, establishes its basic algebraic, monotonicity, and sub-polynomial asymptotic properties, and proves Wigert's sharp divisor bound $\tau(n) \le C_\zeta \exp(\zeta \log n / \log \log n)$ for every $\zeta > \log 2$ and all $n \ge 3$ (Wigert 1907; Hardy--Wright Theorem 317) by an elementary prime-factorization cutoff argument without invoking prime-counting estimates.

**Main declarations**

- `Real.wigertWeight`: the Wigert weight function `Real.exp (s * Real.log t / Real.log (Real.log t))`.
- `Real.wigertWeight_def`, `Real.wigertWeight_zero_left`, `Real.wigertWeight_pos`, `Real.wigertWeight_mul`, `Real.wigertWeight_div`, `Real.wigertWeight_mono_left`, `Real.wigertWeight_mono_right`: normalization, positivity, parameter additivity, and monotonicity.
- `Real.tendsto_wigertWeight_div_rpow`, `Real.isLittleO_wigertWeight_rpow`: sub-polynomial growth $W_s(t) = o(t^\varepsilon)$ for every $\varepsilon > 0$.
- `Real.exists_antitoneOn_rpow_neg_mul_wigertWeight`: eventual antitonicity of $t \mapsto t^{-s} W_\zeta(t)$ on $[T_0, \infty)$ for $s > 0$ and $\zeta \ge 0$.
- `Real.tendsto_wigertWeight_mul_rpow_log_div_wigertWeight_of_lt`, `Real.tendsto_wigertWeight_div_wigertWeight_of_lt`: relative exponential decay $W_{\zeta_1}(t) (\log t)^p / W_{\zeta_2}(t) \to 0$ whenever $\zeta_1 < \zeta_2$.
- `Nat.eventually_card_divisors_le_wigertWeight`: asymptotic Wigert bound `n.divisors.card ≤ Real.wigertWeight ζ n` for all sufficiently large `n` when `Real.log 2 < ζ`.
- `Nat.exists_card_divisors_le_wigertWeight`: uniform Wigert bound `n.divisors.card ≤ C * Real.wigertWeight ζ n` for all `n ≥ 3` when `Real.log 2 < ζ`.
- `Nat.card_divisors_twelve`, `Nat.not_exists_card_divisors_le_wigertWeight_zero`: concrete divisor evaluation and failure of the bound at exponent `0`.

**Literature-linked results**

- *theorem, exact match* — Proves parameter additivity, sub-polynomial o(t^epsilon) growth, and relative decay of Wigert weights together with asymptotic and uniform Wigert bounds on tau(n). (16 declarations; Hardy & Wright 2008; Ramanujan 1915)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Hall & Tenenbaum 1988](https://doi.org/10.1017/cbo9780511566004), *Divisors*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ramanujan 1915](https://doi.org/10.1112/plms/s2_14.1.347), *Highly Composite Numbers*


### Wintner's Mean-Value Theorem and Discrete Partial Summation

`PaperLib.NumberTheory.ArithmeticFunction.WintnerMeanValue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/WintnerMeanValue.lean) · 27 public theorems · 2 definitions · 855 lines

This module develops `ArithmeticFunction.HasMeanValue` for complex-valued arithmetic functions, discrete partial summation for mean values, and Wintner's mean-value theorem (Schwarz–Spilker Corollary 2.3) under standard Lean axioms.

**Main declarations**

- `ArithmeticFunction.HasMeanValue`, `ArithmeticFunction.hasMeanValue_def`, `ArithmeticFunction.hasMeanValue_iff`: asymptotic mean value $M \in \mathbb{C}$ of `f : ℕ → ℂ`, with uniqueness, positivity-congruence, linearity, natural-number limit, and real specialization.
- `ArithmeticFunction.HasMeanValue.tendsto_sum_mul_div_sq`, `ArithmeticFunction.HasMeanValue.tendsto_sum_mul_div_sq_nat`: discrete partial summation showing $\frac{1}{x^2} \sum_{1 \le n \le x} n a(n) \to M / 2$ whenever $a$ has mean value $M$.
- `ArithmeticFunction.IsMultiplicative.summable_dirichletEulerTerms`: absolute convergence of $\sum_{n=1}^\infty (f * \mu)(n) / n$ under Wintner's two prime-sum conditions.
- `ArithmeticFunction.IsMultiplicative.hasMeanValue_tsum_moebius_div`, `ArithmeticFunction.IsMultiplicative.hasMeanValue_eulerProduct`, `ArithmeticFunction.IsMultiplicative.hasMeanValue_eulerProduct_hasProd`, `ArithmeticFunction.IsMultiplicative.hasMeanValue_eulerProduct_tendsto_primesBelow`: Wintner's mean-value theorem establishing convergence of the Euler product $\prod_p (1 + (f(p) - 1)/p + \sum_{k \ge 0} (f(p^{k+2}) - f(p^{k+1})) / p^{k+2})$ to the asymptotic mean value of a multiplicative function $f : \mathbb{N} \to \mathbb{C}$.
- `ArithmeticFunction.hasMeanValue_one`, `ArithmeticFunction.hasMeanValue_squarefreeIndicator`, `ArithmeticFunction.tendsto_sum_mul_squarefreeIndicator_div_sq`: positive witnesses including the asymptotic density $6 / \pi^2$ of squarefree integers and weighted sum $3 / \pi^2$.
- `ArithmeticFunction.isMultiplicative_pow_I`, `ArithmeticFunction.summable_pow_I_prime_pow_ge_two`, `ArithmeticFunction.not_summable_pow_I_sub_one_div`, `ArithmeticFunction.not_exists_hasMeanValue_pow_I`, `ArithmeticFunction.exists_isMultiplicative_summable_prime_not_hasMeanValue`: sharpness witnesses establishing necessity and independence of both prime-sum hypotheses.

**Literature-linked results**

- *theorem, exact match* — Proves discrete partial summation for mean values and Wintner's mean-value theorem expressing the asymptotic mean of a multiplicative function as a convergent Euler product under prime-sum conditions. (27 declarations; Schwarz & Spilker 1994; Halász 1968; Wirsing 1961)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Elliott 1979](https://doi.org/10.1007/978-1-4612-9989-9), *Probabilistic Number Theory I*; [Schwarz & Spilker 1994](https://doi.org/10.1017/cbo9781107359963), *Arithmetical Functions*; [Halász 1968](https://doi.org/10.1007/bf01894515), *Über die Mittelwerte multiplikativer zahlentheoretischer Funktionen*; [Wirsing 1961](https://doi.org/10.1007/bf01351892), *Das asymptotische Verhalten von Summen über multiplikative Funktionen*


### Wirsing–Odoni Asymptotics for Bounded Completely Multiplicative Functions

`PaperLib.NumberTheory.ArithmeticFunction.WirsingAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/WirsingAsymptotics.lean) · 2 public theorems · 2 definitions · 1,257 lines

This module proves the logarithmic summatory asymptotic and the main Wirsing–Odoni asymptotic formula for nonnegative bounded completely multiplicative arithmetic functions satisfying $\sum_{p \le x} f(p) = \xi \frac{x}{\log x} + O(x / (\log x)^r)$ ($\xi > 0$, $r > 1$), under standard Lean axioms:

- `ArithmeticFunction.exists_abs_sum_div_sub_rpow_le`: quantitative logarithmic summatory asymptotic $\sum_{1 \le n \le x} f(n)/n = (P / \Gamma(\xi + 1)) (\log x)^\xi + O((\log x)^{\xi + 1 - r'})$ with $r' = \min(r, 3/2)$, obtained via Rankin's bound, Selberg's logarithmic identity, the Selberg–Wirsing differential inequality on the iterated logarithmic sum, and Mellin identification against the Abelian Dirichlet-series limit;
- `ArithmeticFunction.tendsto_sum_Icc_div_mul_log_rpow`: the Wirsing–Odoni asymptotic $\sum_{1 \le n \le x} f(n) \sim (P / \Gamma(\xi)) x (\log x)^{\xi - 1}$ as $x \to \infty$, derived from the weighted logarithmic sum via Dirichlet convolution and an elementary power-cutoff squeeze.

**Main declarations**

- `ArithmeticFunction.exists_abs_sum_div_sub_rpow_le`
- `ArithmeticFunction.tendsto_sum_Icc_div_mul_log_rpow`

**Literature-linked results**

- *theorem, exact match* — Proves quantitative logarithmic and summatory Wirsing-Odoni asymptotics with Euler-product/Gamma leading constants for bounded nonnegative completely multiplicative functions with prime density xi. (2 declarations; Wirsing 1961; Wirsing 1967; Halász 1968)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Wirsing 1961](https://doi.org/10.1007/bf01351892), *Das asymptotische Verhalten von Summen über multiplikative Funktionen*; [Wirsing 1967](https://doi.org/10.1007/bf02280301), *Das asymptotische Verhalten von Summen über multiplikative Funktionen. II*; [Halász 1968](https://doi.org/10.1007/bf01894515), *Über die Mittelwerte multiplikativer zahlentheoretischer Funktionen*


### Ordered Euler Product Convergence and Abelian Limit for Completely Multiplicative Functions

`PaperLib.NumberTheory.ArithmeticFunction.WirsingEulerProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/WirsingEulerProduct.lean) · 5 public theorems · 2 definitions · 681 lines

Flags: 1 formalization caveat

This module establishes ordered Euler product convergence, uniform Dirichlet-series boundedness, and the real-axis Abelian limit for bounded nonnegative completely multiplicative functions satisfying $\sum_{p \le x} f(p) = \xi \frac{x}{\log x} + O(x / (\log x)^r)$ ($\xi > 0$, $r > 1$), proved under standard Lean axioms:

- `ArithmeticFunction.eulerRatio` and `ArithmeticFunction.eulerRatio_def`;
- `ArithmeticFunction.exists_pos_tendsto_prod_primesLE_eulerRatio`: strict positivity and convergence of the ordered Euler product $\prod_{p \le x} (1 - p^{-1})^\xi (1 - f(p)/p)^{-1}$;
- `ArithmeticFunction.summable_div_rpow_one_add`: absolute summability of $\sum_n f(n) n^{-1 - \eta}$ for $\eta > 0$;
- `ArithmeticFunction.exists_rpow_mul_tsum_div_rpow_le`: uniform boundedness of $\eta^\xi \sum_n f(n) n^{-1 - \eta}$ on $(0, 1]$;
- `ArithmeticFunction.tendsto_rpow_mul_tsum_div_rpow`: Abelian limit $\lim_{\eta \to 0^+} \eta^\xi \sum_n f(n) n^{-1 - \eta} = P_f$.

**Main declarations**

- `ArithmeticFunction.eulerRatio`, `ArithmeticFunction.eulerRatio_def`
- `ArithmeticFunction.exists_pos_tendsto_prod_primesLE_eulerRatio`
- `ArithmeticFunction.summable_div_rpow_one_add`
- `ArithmeticFunction.exists_rpow_mul_tsum_div_rpow_le`
- `ArithmeticFunction.tendsto_rpow_mul_tsum_div_rpow`

**Literature-linked results**

- *theorem, exact match* — Proves strict positivity and convergence of the normalized Euler product prod_{p &lt;= x} (1 - p^(-1))^xi (1 - f(p)/p)^(-1) and the real-axis Abelian Dirichlet-series limit as eta -> 0+. (5 declarations; Wirsing 1961; Wirsing 1967; Halász 1968)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Wirsing 1961](https://doi.org/10.1007/bf01351892), *Das asymptotische Verhalten von Summen über multiplikative Funktionen*; [Wirsing 1967](https://doi.org/10.1007/bf02280301), *Das asymptotische Verhalten von Summen über multiplikative Funktionen. II*; [Halász 1968](https://doi.org/10.1007/bf01894515), *Über die Mittelwerte multiplikativer zahlentheoretischer Funktionen*


### Prime Mean Estimates for Bounded Multiplicative Functions

`PaperLib.NumberTheory.ArithmeticFunction.WirsingPrimeMeans` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/WirsingPrimeMeans.lean) · 11 public theorems · 2 definitions · 934 lines

This module develops Abel summation bounds for prime deviations and weighted von Mangoldt sums of nonnegative bounded arithmetic functions satisfying $\sum_{p \le x} f(p) = \xi \frac{x}{\log x} + O(x / (\log x)^r)$ ($\xi > 0$, $r > 1$), proved under standard Lean axioms:

- `ArithmeticFunction.primeDeviation` and its Abel summation and measurability API;
- `ArithmeticFunction.integrableOn_inv_mul_log_rpow_neg` and `ArithmeticFunction.integral_Ioi_inv_mul_log_rpow_neg`;
- `ArithmeticFunction.exists_abs_sum_primesLE_sub_primeCounting_le`: conversion of prime-sum error bounds to unweighted prime-deviation bounds on exponent scale $r' = \min(r, 3/2)$;
- `ArithmeticFunction.tendsto_sum_primesLE_sub_div_integral` and `ArithmeticFunction.exists_tendsto_sum_primesLE_sub_div`: convergence and tail rate for $\sum_{p \le x} (f(p) - \xi) / p$;
- `ArithmeticFunction.exists_abs_sum_primesLE_sub_mul_log_div_le`: bound for $\sum_{p \le x} (f(p) - \xi) p^{-1} \log p$;
- `ArithmeticFunction.tendsto_inv_mul_sum_Icc_mul_vonMangoldt` and `ArithmeticFunction.exists_abs_sum_Icc_mul_vonMangoldt_div_sub_le`: transfer to weighted von Mangoldt sums.

**Main declarations**

- `ArithmeticFunction.primeDeviation`, `ArithmeticFunction.primeDeviation_def`
- `ArithmeticFunction.measurable_primeDeviation`, `ArithmeticFunction.primeDeviation_abel_sum`
- `ArithmeticFunction.integrableOn_inv_mul_log_rpow_neg`, `ArithmeticFunction.integral_Ioi_inv_mul_log_rpow_neg`
- `ArithmeticFunction.exists_abs_sum_primesLE_sub_primeCounting_le`
- `ArithmeticFunction.tendsto_sum_primesLE_sub_div_integral`
- `ArithmeticFunction.exists_tendsto_sum_primesLE_sub_div`
- `ArithmeticFunction.exists_abs_sum_primesLE_sub_mul_log_div_le`
- `ArithmeticFunction.tendsto_inv_mul_sum_Icc_mul_vonMangoldt`
- `ArithmeticFunction.exists_abs_sum_Icc_mul_vonMangoldt_div_sub_le`

**Literature-linked results**

- *theorem, close match* — Proves Abel-summation and improper-integral tail bounds transferring prime-counting asymptotics with logarithmic power saving to weighted prime and von Mangoldt sums. (11 declarations; Wirsing 1961; Wirsing 1967)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Wirsing 1961](https://doi.org/10.1007/bf01351892), *Das asymptotische Verhalten von Summen über multiplikative Funktionen*; [Wirsing 1967](https://doi.org/10.1007/bf02280301), *Das asymptotische Verhalten von Summen über multiplikative Funktionen. II*


### Zumkeller Numbers and Divisor Subset-Sum Interval Theory

`PaperLib.NumberTheory.ArithmeticFunction.Zumkeller` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticFunction/Zumkeller.lean) · 40 public theorems · 4 definitions · 729 lines

Foundational theory of Zumkeller numbers (Peng–Bhaskara Rao 2013), subset-sum interval covering lemmas on `Finset ℕ`, consecutive prime products, and the Somu–Kukla–Tran index function.

**Main declarations**

- `Nat.IsZumkeller`, `Nat.isZumkeller_def`, `Nat.isZumkeller_iff`, `Nat.isZumkeller_iff_exists_disjoint_union`, `Nat.isZumkeller_iff_sigma_one`: definition, characterizations, decidability, basic obstructions, and concrete witnesses (`6`, `12`, `20`, `945`).
- `Nat.exists_subset_powers_two_sum_eq`, `Nat.isZumkeller_two_pow_mul_prime`: binary subset representation and Peng–Bhaskara Rao's criterion for `2 ^ k * p`.
- `Nat.IsZumkeller.mul_of_coprime`: coprime multiplicative closure of Zumkeller numbers.
- `Nat.SubsetSum`, `Nat.subsetSum_insert_Icc`, `Nat.subsetSum_union_Icc_of_le_sum`, `Nat.subsetSum_mul_union_Icc`, `Nat.exists_subsetSum_modEq_of_coprime`, `Nat.subsetSum_Icc_of_ap_and_residues`: subset-sum interval covering and complete residue system lemmas.
- `Nat.consecPrimeProd`, `Nat.exists_consecPrimeProd_abundant`, `Nat.zumkellerEndIndex`, `Nat.not_isZumkeller_mul_prime_of_small_excess`: consecutive prime products, existence of the minimal abundant cutoff index, and the small-excess non-Zumkeller obstruction.

**Literature-linked results**

- *theorem, exact match* — Proves characterizations, coprime multiplicative closure, and 2^k * p criteria for Zumkeller numbers together with subset-sum interval covering lemmas and small-excess obstructions. (40 declarations; Peng & Bhaskara Rao 2012; Stewart 1954; Weingartner 2015)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Peng & Bhaskara Rao 2012](https://doi.org/10.1016/j.jnt.2012.09.020), *On Zumkeller numbers*; [Stewart 1954](https://doi.org/10.2307/2372651), *Sums of Distinct Divisors*; [Weingartner 2015](https://doi.org/10.1093/qmath/hav006), *Practical Numbers and the Distribution of Divisors*


