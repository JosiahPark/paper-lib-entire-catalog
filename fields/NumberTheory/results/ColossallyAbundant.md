# Colossally Abundant

Area `PaperLib.NumberTheory.ColossallyAbundant` of DeepMind's PaperLib: 5 modules, 229 public theorems, 29 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 71 | Colossally Abundant Numbers: Foundations, Alaoglu–Erdős Structure, and Supporting-Line Geometry |
| `ChebyshevJump` | 19 | Canonical Prime-Entry CA Numbers, Chebyshev Sandwich, and Wu's CA3 Step-Increase Theorem |
| `RobinClasses` | 71 | Robin Quantities, Robin Convexity Interpolation, Wu's CA1–CA3 Classes, and Record Thinning |
| `TiedPrimeBridge` | 15 | Tied-Prime Multiplicity, Wu's CA1 Descent, and the Sharp 5040 Bridge |
| `ZetaZeroOrdinates` | 53 | Positive Ordinates of Nontrivial Zeta Zeros, Ramanujan Constants, and Zero-Sum Tails |

### Colossally Abundant Numbers: Foundations, Alaoglu–Erdős Structure, and Supporting-Line Geometry

`PaperLib.NumberTheory.ColossallyAbundant.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ColossallyAbundant/Basic.lean) · 71 public theorems · 7 definitions · 1,370 lines

Flags: 3 formalization caveats

Foundational theory of colossally abundant (CA) numbers in `namespace Nat` on top of `PaperLib.NumberTheory.ExplicitPrimeAbundancy.AbundancyEulerProduct`:

- the parametric score `Nat.caScore` ($I(n) / n^{\varepsilon} = \sigma_1(n) / n^{1+\varepsilon}$), the fixed-parameter maximizer predicate `Nat.IsColossallyAbundantAt`, and the global predicate `Nat.IsColossallyAbundant`;
- the critical transition parameters `Nat.caCriticalParam` ($\varepsilon(p, a) = \log((p^{a+1} - 1) / (p^{a+1} - p)) / \log p$) with closed-form abundancy-ratio identity, strict antitonicity in both $a$ and $p$, explicit upper bound $\varepsilon(p, 1) < 1 / (p \log p)$, vanishing as $a \to \infty$, exact rational comparison equivalences, and single prime-power threshold equivalences;
- the Alaoglu–Erdős prime-factorization characterization `Nat.isColossallyAbundantAt_iff_factorization`, existence and finiteness of maximizers at every $\varepsilon > 0$, prime-exponent antitonicity, no prime-factor gaps below the greatest prime factor, tied-prime structure (`Nat.caTiedPrimes`, subset parametrization, and specializations to $0$, $1$, and $2$ tied primes), and infinitude of CA numbers;
- Musin's lower supporting-line geometry (`Nat.caLogPoint`, `Nat.isColossallyAbundantAt_iff_supporting_line`) and incremental prime-multiplication update laws (`Nat.log_mul_prime`, `Nat.abundancyIndex_mul_prime`, `Nat.log_abundancyIndex_mul_prime`);
- concrete non-vacuity and sharpness witnesses ($1, 2, 6, 12, 60, 120, 360, 2520, 5040, 55440, 367567200$ are CA; $0, 3, 4, 5$ are not CA).

**Main declarations**

- Core definitions: `Nat.caScore`, `Nat.IsColossallyAbundantAt`, `Nat.IsColossallyAbundant`, `Nat.caCriticalParam`, `Nat.caTiedPrimes`, `Nat.caLogPoint`.
- Critical parameter API: `Nat.caCriticalParam_eq_abundancyIndex_ratio`, `Nat.caCriticalParam_strictAnti_right`, `Nat.caCriticalParam_strictAnti_left`, `Nat.caCriticalParam_one_lt_inv_mul_log`, `Nat.tendsto_caCriticalParam_atTop`, `Nat.rat_div_le_caCriticalParam_iff`, `Nat.caCriticalParam_le_rat_div_iff`, `Nat.caScore_prime_pow_lt_succ_iff`, `Nat.caScore_prime_pow_eq_succ_iff`, `Nat.caScore_prime_pow_succ_lt_iff`.
- Alaoglu–Erdős structure: `Nat.isColossallyAbundantAt_iff_factorization`, `Nat.not_mem_primeFactors_of_caCriticalParam_one_lt`, `Nat.exists_isColossallyAbundantAt`, `Nat.finite_isColossallyAbundantAt`, `Nat.factorization_antitone_of_isColossallyAbundantAt`, `Nat.mem_primeFactors_of_prime_le_greatestPrimeFactor`, `Nat.caTiedPrimes_finite`, `Nat.isColossallyAbundantAt_eq_image_powerset`, `Nat.existsUnique_isColossallyAbundantAt`, `Nat.isColossallyAbundantAt_of_caTiedPrimes_singleton`, `Nat.isColossallyAbundantAt_of_caTiedPrimes_pair`, `Nat.infinite_isColossallyAbundant`.
- Geometry & incremental laws: `Nat.isColossallyAbundantAt_iff_supporting_line`, `Nat.caLogPoint_fst_lt_of_lt`, `Nat.supporting_line_eq_of_isColossallyAbundantAt`, `Nat.supporting_line_segment_of_isColossallyAbundantAt`, `Nat.supporting_line_lt_of_unique_isColossallyAbundantAt`, `Nat.supporting_line_lt_of_caTiedPrimes_empty`, `Nat.log_mul_prime`, `Nat.abundancyIndex_mul_prime`, `Nat.log_abundancyIndex_mul_prime`.
- Concrete witnesses: `Nat.isColossallyAbundant_one` through `Nat.isColossallyAbundant_367567200` and `Nat.not_isColossallyAbundant_zero`, `Nat.not_isColossallyAbundant_three`, `Nat.not_isColossallyAbundant_four`, `Nat.not_isColossallyAbundant_five`.

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Alaoglu & Erdös 1944](https://doi.org/10.1090/s0002-9947-1944-0011087-2), *On Highly Composite and Similar Numbers*; [Ramanujan 1915](https://doi.org/10.1112/plms/s2_14.1.347), *Highly Composite Numbers*; [Lagarias 2002](https://doi.org/10.1080/00029890.2002.11919883), *An Elementary Problem Equivalent to the Riemann Hypothesis*; [Briggs 2006](https://doi.org/10.1080/10586458.2006.10128957), *Abundant Numbers and the Riemann Hypothesis*


### Canonical Prime-Entry CA Numbers, Chebyshev Sandwich, and Wu's CA3 Step-Increase Theorem

`PaperLib.NumberTheory.ColossallyAbundant.ChebyshevJump` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ColossallyAbundant/ChebyshevJump.lean) · 19 public theorems · 2 definitions · 859 lines

Flags: 1 formalization caveat

Layer 3 infrastructure (under standard Lean axioms) for prime-entry colossally abundant (CA) numbers and Wu's $\mathrm{CA3}$ analysis in `namespace Nat`:

- canonical prime-entry base and jump numbers `Nat.caPrimeEntryBase` ($M_0(q)$) and `Nat.caPrimeEntryJump` ($M_1(q) = q \cdot M_0(q)$), together with their maximality at `caCriticalParam q 1`, prime divisibility profile, greatest prime factor $q$, and universal minimality `Nat.caPrimeEntryJump_le_of_ca_dvd` among all CA multiples of $q$;
- the Chebyshev sandwich `Nat.theta_sub_log_le_log_caPrimeEntryBase` and `Nat.exists_const_log_caPrimeEntryJump_le_theta_add_mul_sqrt`, bounding $\log M_1(q)$ within $O(\sqrt{q})$ of Chebyshev's prime summatory function $\theta(q)$;
- Wu's tied-prime separation `Nat.three_mul_lt_of_mem_caTiedPrimes_one` ($3 r < q$ whenever $r < q$ is tied at $\varepsilon(q, 1)$), the general exponential-ratio Robin-quotient increase criterion `Nat.robinQuotient_lt_of_caScore_le_of_ratio_gt_exp_one`, and Wu's $\mathrm{CA3}$ step-increase theorem `Nat.robinQuotient_lt_mul_prime_of_isCA3`.

**Main declarations**

- Canonical prime-entry CA numbers: `Nat.caPrimeEntryBase`, `Nat.caPrimeEntryJump`, `Nat.isColossallyAbundantAt_caPrimeEntryBase`, `Nat.isColossallyAbundant_caPrimeEntryBase`, `Nat.caPrimeEntryBase_le_of_isColossallyAbundantAt`, `Nat.not_dvd_caPrimeEntryBase`, `Nat.dvd_caPrimeEntryBase_of_lt`, `Nat.two_le_caPrimeEntryBase`, `Nat.greatestPrimeFactor_caPrimeEntryBase_lt`, `Nat.isColossallyAbundantAt_caPrimeEntryJump`, `Nat.isColossallyAbundant_caPrimeEntryJump`, `Nat.greatestPrimeFactor_caPrimeEntryJump`, `Nat.caPrimeEntryJump_le_of_ca_dvd`.
- Chebyshev sandwich: `Nat.theta_sub_log_le_log_caPrimeEntryBase`, `Nat.exists_const_log_caPrimeEntryJump_le_theta_add_mul_sqrt`.
- Wu's CA3 separation & step increase: `Nat.three_mul_lt_of_mem_caTiedPrimes_one`, `Nat.robinQuotient_lt_of_caScore_le_of_ratio_gt_exp_one`, `Nat.robinQuotient_lt_mul_prime_of_isCA3`.

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Alaoglu & Erdös 1944](https://doi.org/10.1090/s0002-9947-1944-0011087-2), *On Highly Composite and Similar Numbers*; [Lagarias 2002](https://doi.org/10.1080/00029890.2002.11919883), *An Elementary Problem Equivalent to the Riemann Hypothesis*; [Choie, Lichiardopol, Moree & Solé 2008](https://doi.org/10.5802/jtnb.591), *On Robin’s criterion for the Riemann hypothesis*; [Robin 1983](https://doi.org/10.4064/aa-42-4-367-389), *Estimation de la fonction de Tchebychef θ sur le k-ième nombre premier et grandes valeurs de la fonction ω(n) nombre de diviseurs premiers de n*


### Robin Quantities, Robin Convexity Interpolation, Wu's CA1–CA3 Classes, and Record Thinning

`PaperLib.NumberTheory.ColossallyAbundant.RobinClasses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ColossallyAbundant/RobinClasses.lean) · 71 public theorems · 8 definitions · 1,030 lines

Flags: 3 formalization caveats

Reusable infrastructure for Robin's criterion on colossally abundant (CA) numbers:

- the Robin quotient `Nat.robinQuotient` ($G(n) = I(n) / \log\log n$), the Robin difference `Nat.robinDiff` ($\Delta(n) = e^\gamma \log\log n - I(n)$), and Ramanujan's normalized quantity `Nat.ramanujanT` ($T(n) = \Delta(n) \sqrt{\log n}$), together with the sharpness witness $e^\gamma < G(5040)$;
- Robin's convexity interpolation theorem (`Nat.strictConvexOn_mul_sub_log_log`, `Nat.robinQuotient_le_max_of_caScore_le`, `Nat.robinQuotient_lt_max_of_caScore_le`), monotonicity of CA maximizers in the parameter $\varepsilon$, the consecutive-CA bracket theorem `Nat.exists_ca_bracket_of_le`, and the reduction of Robin's inequality from all integers $n \ge N_0$ to CA numbers $M \ge N_0$ (specialized to $N_0 = 55440$);
- the next-prime function `Nat.nextPrime`, Wu's three-class partition `Nat.IsCA1`, `Nat.IsCA2`, `Nat.IsCA3` with concrete witnesses in every class ($6, 55440 \in \mathrm{CA1}$; $360, 5040 \in \mathrm{CA2}$; $367567200 \in \mathrm{CA3}$), and Wu's strict-decrease theorem along single-prime steps ending in $\mathrm{CA1}$;
- general strict-record thinning `Set.strictRecords` on any linearly ordered codomain with monotonicity, idempotence, existence of a dominating preceding record, universal-bound equivalence, unbounded-image infinitude, and the single-reduction sufficiency criterion.

**Main declarations**

- Robin quantities (`namespace Nat`): `Nat.robinQuotient`, `Nat.robinDiff`, `Nat.ramanujanT`, `Nat.log_robinDiff_eq_neg_half_log_log_add_log_ramanujanT`, `Nat.exp_eulerMascheroniConstant_lt_robinQuotient_5040`.
- Robin convexity & CA reduction (`namespace Nat`): `Nat.strictConvexOn_mul_sub_log_log`, `Nat.robinQuotient_le_max_of_caScore_le`, `Nat.robinQuotient_lt_max_of_caScore_le`, `Nat.le_of_isColossallyAbundantAt_lt`, `Nat.exists_ca_bracket_of_le`, `Nat.robinQuotient_lt_of_forall_ca_ge`, `Nat.robinQuotient_le_of_forall_ca_ge`, `Nat.robinQuotient_lt_exp_gamma_of_forall_ca_ge_55440`.
- Next prime & Wu's classes (`namespace Nat`): `Nat.nextPrime`, `Nat.IsCA1`, `Nat.IsCA2`, `Nat.IsCA3`, `Nat.isCA1_or_isCA2_or_isCA3`, `Nat.isCA1_six`, `Nat.isCA1_55440`, `Nat.isCA2_360`, `Nat.isCA2_5040`, `Nat.isCA3_367567200`, `Nat.robinQuotient_mul_prime_lt_of_isCA1`.
- Strict record thinning (`namespace Set`): `Set.strictRecords`, `Set.strictRecords_mono_on`, `Set.exists_strictRecords_le_and_le`, `Set.forall_lt_iff_forall_strictRecords_lt`, `Set.forall_le_iff_forall_strictRecords_le`, `Set.strictRecords_idempotent`, `Set.strictRecords_eq_iff_strictMonoOn`, `Set.strictRecords_infinite_of_unbounded`, `Set.exists_ge_iff_exists_strictRecords_ge`, `Set.forall_lt_iff_forall_subset_lt_of_dom`.

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Lagarias 2002](https://doi.org/10.1080/00029890.2002.11919883), *An Elementary Problem Equivalent to the Riemann Hypothesis*; [Choie, Lichiardopol, Moree & Solé 2008](https://doi.org/10.5802/jtnb.591), *On Robin’s criterion for the Riemann hypothesis*; [Alaoglu & Erdös 1944](https://doi.org/10.1090/s0002-9947-1944-0011087-2), *On Highly Composite and Similar Numbers*; [Ramanujan, Nicolas & Robin 1997](https://doi.org/10.1023/a:1009764017495), *Highly Composite Numbers by Srinivasa Ramanujan*


### Tied-Prime Multiplicity, Wu's CA1 Descent, and the Sharp 5040 Bridge

`PaperLib.NumberTheory.ColossallyAbundant.TiedPrimeBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ColossallyAbundant/TiedPrimeBridge.lean) · 15 public theorems · 0 definitions · 1,226 lines

Standard Lean axioms completing the Alaoglu–Erdős tied-prime multiplicity theory, Wu's backwards descent out of $\mathrm{CA1}$, and the sharp $n > 5040$ colossally abundant bridge for Robin's criterion:

- irrationality of every critical transition parameter `Nat.caCriticalParam p a` ($p$ prime, $a \ge 1$), combined with Lang's six exponentials (`Real.exists_transcendental_prime_rpow`) to establish the Alaoglu–Erdős / Siegel bound `(caTiedPrimes ε).ncard ≤ 2` and the exact maximizer-multiplicity classification `{n | IsColossallyAbundantAt ε n}.ncard ∈ {1, 2, 4}`;
- single-prime colossally abundant predecessor `Nat.exists_prime_div_isColossallyAbundantAt` and Wu's backwards descent `Nat.exists_isCA2_or_isCA3_lt_and_robinQuotient_lt_of_isCA1` from any $N \in \mathrm{CA1}$ above a non-$\mathrm{CA1}$ anchor $B \ge 3$ to a strictly dominating $K \in \mathrm{CA2} \cup \mathrm{CA3}$;
- concrete threshold certificates at $720720$ (`Nat.isColossallyAbundantAt_720720`, `Nat.isColossallyAbundant_720720`, `Nat.isCA2_720720`, `Nat.eq_720720_of_isColossallyAbundantAt`) and $55440$ (`Nat.robinQuotient_55440_lt_exp_gamma`), the consecutive colossally abundant gap `Nat.le_55440_or_720720_le_of_isColossallyAbundant`, the intermediate-window Robin inequality `Nat.robinQuotient_lt_exp_gamma_of_Ioo_5040_55440` on $(5040, 55440]$, and the sharp reduction `Nat.forall_gt_5040_robinQuotient_lt_exp_gamma_iff_ca`.

**Main declarations**

- Irrationality & Alaoglu–Erdős / Siegel tied-primes bound: `Nat.irrational_caCriticalParam`, `Nat.not_exists_three_primes_mem_caTiedPrimes`, `Nat.ncard_caTiedPrimes_le_two`, `Nat.ncard_isColossallyAbundantAt_le_four`, `Nat.ncard_isColossallyAbundantAt_mem`.
- Single-prime CA predecessor & Wu's $\mathrm{CA1}$ backwards descent: `Nat.exists_prime_div_isColossallyAbundantAt`, `Nat.exists_isCA2_or_isCA3_lt_and_robinQuotient_lt_of_isCA1`.
- Small-threshold certificates & sharp $5040$ CA reduction: `Nat.isColossallyAbundantAt_720720`, `Nat.isColossallyAbundant_720720`, `Nat.isCA2_720720`, `Nat.eq_720720_of_isColossallyAbundantAt`, `Nat.robinQuotient_55440_lt_exp_gamma`, `Nat.le_55440_or_720720_le_of_isColossallyAbundant`, `Nat.robinQuotient_lt_exp_gamma_of_Ioo_5040_55440`, `Nat.forall_gt_5040_robinQuotient_lt_exp_gamma_iff_ca`.

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Alaoglu & Erdös 1944](https://doi.org/10.1090/s0002-9947-1944-0011087-2), *On Highly Composite and Similar Numbers*; [Briggs 2006](https://doi.org/10.1080/10586458.2006.10128957), *Abundant Numbers and the Riemann Hypothesis*; [Lagarias 2002](https://doi.org/10.1080/00029890.2002.11919883), *An Elementary Problem Equivalent to the Riemann Hypothesis*


### Positive Ordinates of Nontrivial Zeta Zeros, Ramanujan Constants, and Zero-Sum Tails

`PaperLib.NumberTheory.ColossallyAbundant.ZetaZeroOrdinates` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ColossallyAbundant/ZetaZeroOrdinates.lean) · 53 public theorems · 12 definitions · 1,230 lines

This module establishes the ordered enumeration of positive imaginary parts of nontrivial zeros of the Riemann zeta function (counted with multiplicity), the unconditional Riemann--von Mangoldt asymptotic `t_k ~ 2 π k / log k`, certified (under standard Lean axioms) numerical bounds on `exp γ`, `τ`, `c_1`, `c_2`, the oscillatory zero sum and its truncations, the conditional Hadamard--RH identities, and the unconditional tail asymptotic `E_K ~ (log K)^2 / (2 π^2 K)`.

**Main declarations**

- `Complex.UpperHalfZetaZeroIdx`, `Complex.upperHalfZetaZeroEquivNat`, `Complex.zetaZeroPosOrd`: canonical nondecreasing enumeration of the positive ordinates of nontrivial zeta zeros.
- `Complex.tendsto_zetaZeroCount_div_main`, `Complex.tendsto_zetaZeroCount_atTop`, `Complex.infinite_upperHalfZetaZeroIdx`, `Complex.tendsto_zetaZeroPosOrd_atTop`, `Complex.tendsto_zetaZeroPosOrd_div`: unconditional Riemann--von Mangoldt growth and ordinate asymptotic `t_k ~ 2 π (k + 1) / log (k + 1)`.
- `Complex.ramanujanTau`, `Complex.ramanujanC1`, `Complex.ramanujanC2`: Ramanujan's constants `τ = 2 + γ - log (4 π)` and `c₁, c₂ = e^γ (2(√2 - 1) ∓ τ)`, together with certified (Lean with standard axioms) numerical bounds (`Real.exp_eulerMascheroniConstant_gt`, `Real.exp_eulerMascheroniConstant_lt`, `Complex.ramanujanTau_gt`, `Complex.ramanujanTau_lt`, `Complex.ramanujanC1_gt`, `Complex.ramanujanC1_lt`, `Complex.ramanujanC2_gt`, `Complex.ramanujanC2_lt`).
- `Complex.zetaZeroOscTerm`, `Complex.zetaZeroOscSum`, `Complex.zetaZeroOscSumTrunc`, `Complex.zetaZeroTail`, `Complex.ramanujanOscR`, `Complex.ramanujanOscRTrunc`: oscillatory zero sum, truncations, tail `E_K`, and Ramanujan comparison function `R(u)`.
- `Complex.tsum_two_div_quarter_add_zetaZeroPosOrd_sq_eq_tau`, `Complex.zetaZeroTail_eq_tau_sub_of_rh`, `Complex.abs_zetaZeroOscSum_le_tau_of_rh`, `Complex.ramanujanC1_le_ramanujanOscR_of_rh`, `Complex.ramanujanOscR_le_ramanujanC2_of_rh`, `Complex.sqrt_mul_tsum_S1_eq_zetaZeroOscSum_of_rh`: conditional Hadamard--RH identities and envelope bounds.
- `Complex.tendsto_zetaZeroTail_div`: unconditional tail asymptotic `E_K ~ (log K)^2 / (2 π^2 K)`.

**Sources**: Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Hardy & Littlewood 1916](https://doi.org/10.1007/bf02422942), *Contributions to the theory of the riemann zeta-function and the theory of the distribution of primes*; [Hardy & Littlewood 1921](https://doi.org/10.1007/bf01211614), *The zeros of Riemann's zeta-function on the critical line*; [Ramanujan, Nicolas & Robin 1997](https://doi.org/10.1023/a:1009764017495), *Highly Composite Numbers by Srinivasa Ramanujan*; [Nicolas 1983](https://doi.org/10.1016/0022-314x(83)90055-0), *Petites valeurs de la fonction d'Euler*


