# Romanoff Sumset

Area `PaperLib.NumberTheory.RomanoffSumset` of DeepMind's PaperLib: 2 modules, 38 public theorems, 2 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 26 | Romanoff-Type Sumsets, Divisor-Reciprocal Sums, and Density Bridges |
| `DaiPanTheorem` | 12 | Dai–Pan Romanoff Prime-Square Divisibility Theorem and Sharpness Witnesses |

### Romanoff-Type Sumsets, Divisor-Reciprocal Sums, and Density Bridges

`PaperLib.NumberTheory.RomanoffSumset.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RomanoffSumset/Basic.lean) · 26 public theorems · 2 definitions · 799 lines

Reusable additive and analytic number theory infrastructure (under standard Lean axioms) for Romanoff-type sumsets $\{p^2 + q^2 + a_k + a_l : p, q \text{ prime},\; k, l \ge 1\}$:

1. **Divisor-reciprocal sums** (`Nat.divisorRecipSum`): Euler-product factorization over prime powers, geometric-series majorant $(1 - 1 / q)^{-1}$, and the logarithmic inequality $\log(\sum_{d \mid n} 1 / d) \le 2 \sum_{q \mid n,\; q\text{ prime}} 1 / q$.
2. **Prime-square divisibility sumsets** (`Nat.primeSquareSumset`): definition, exponential growth $2^{k-1} \le a_k$, counting upper bound $A(X) \le 1 + \log X / \log 2$ for strictly increasing positive divisibility sequences $a_k \mid a_{k+1}$, Chebyshev quadratic prime bound $\pi(\lfloor \sqrt{x} \rfloor_+)^2 \le 256 x / (\log x)^2$, and EReal limit characterizations.
3. **Continuous-$x$ asymptotic density bridges**: exact coincidence of `ProbabilityTheory.lowerAsymptoticDensity`, `Dynamics.upperNaturalDensity`, and `ProbabilityTheory.HasAsymptoticDensity` with real-cutoff `liminf` / `limsup` / `Tendsto` of `Dynamics.prefixCardIcc S ⌊x⌋₊ / x` as $x \to \infty$ over $\mathbb{R}$.
4. **Fixed-modulus prime equidistribution ratio**: $\pi(x; q, u) / \pi(\lfloor x \rfloor_+) \to 1 / \varphi(q)$ as $x \to \infty$ for fixed $q \ge 1$ and $\gcd(u, q) = 1$, deduced from Chebotarev density over $\mathbb{Q}$ and the Prime Number Theorem.

**Main declarations**

- `Nat.divisorRecipSum`, `Nat.divisorRecipSum_mul_of_coprime`, `Nat.divisorRecipSum_eq_prod_primeFactors`, `Nat.log_divisorRecipSum_le_two_mul_sum_inv_primeFactors`.
- `Nat.primeSquareSumset`, `Nat.two_pow_sub_one_le_of_divSeq`, `Nat.card_filter_pos_divSeq_le`, `Nat.primeCounting_floor_sqrt_sq_le`, `Nat.limsup_log_div_lt_top_iff`, `Nat.sSup_divisorRecipSum_lt_top_iff`, `Nat.sSup_divisorRecipSum_eq_top_iff`.
- `ProbabilityTheory.lowerAsymptoticDensity_eq_liminf_prefixCardIcc_div`, `Dynamics.upperNaturalDensity_eq_limsup_prefixCardIcc_div`, `ProbabilityTheory.hasAsymptoticDensity_iff_tendsto_prefixCardIcc_div`.
- `Nat.tendsto_primeCountingMod_div_primeCounting_floor`.

**Sources**: [Nathanson 1996](https://doi.org/10.1007/978-1-4757-3845-2), *Additive Number Theory*; [Halberstam & Roth 1983](https://doi.org/10.1007/978-1-4613-8227-0), *Sequences*; [Romanoff 1934](https://doi.org/10.1007/bf01449161), *Über einige Sätze der additiven Zahlentheorie*; [Chen & Sun 2004](https://doi.org/10.1016/j.jnt.2003.11.009), *On Romanoff's constant*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*


### Dai–Pan Romanoff Prime-Square Divisibility Theorem and Sharpness Witnesses

`PaperLib.NumberTheory.RomanoffSumset.DaiPanTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RomanoffSumset/DaiPanTheorem.lean) · 12 public theorems · 0 definitions · 992 lines

Unconditional proof under standard Lean axioms of L.-X. Dai and H. Pan (2027, Theorem 1.1) on the positive lower asymptotic density of $\{p^2 + q^2 + a_k + a_l : p, q \text{ prime},\; k, l \ge 1\}$ for strictly increasing positive divisibility sequences $a_k \mid a_{k+1}$, together with its consequences (uniform-bound form, continuous-$x$ `liminf` form, powers of $2$ with $k, l \ge 1$, and Liu–Liu–Zhan's theorem for $p^2 + q^2 + 2^k + 2^l$ with $k, l \ge 0$) and elementary base-case and hypothesis-sharpness theorems.

**Main declarations**

- `Nat.daiPan_pos_lowerAsymptoticDensity_primeSquareSumset`: Dai–Pan (2027, Theorem 1.1), proved via Cauchy–Schwarz, Rieger's fourth-moment bound, divisibility-sequence averaging, and the four-dimensional Selberg sieve with Kloosterman circle-method bounds.
- Consequences: `Nat.daiPan_pos_lowerAsymptoticDensity_of_bounds`, `Nat.daiPan_pos_liminf_prefixCardIcc_div`, `Nat.daiPan_pos_lowerAsymptoticDensity_two_pow`, `Nat.liuLiuZhan_pos_lowerAsymptoticDensity`.
- Base-case and hypothesis-sharpness theorems: `Nat.primeSquareSumset_two_pow_sub_one_eq`, `Nat.divSeq_two_pow_hypotheses`, `Nat.divSeq_two_pow_sub_one_hypotheses`, `Nat.hasAsymptoticDensity_primeSquareSumset_id_one`, `Nat.hasAsymptoticDensity_primeSquareSumset_const_one_zero`, `Nat.hasAsymptoticDensity_primeSquareSumset_two_pow_sq_zero`, `Nat.witness_divSeq_growth_and_unbounded_divisorRecipSum`.

**Literature-linked results**

- *theorem, exact match* — Unconditional proof under standard Lean axioms of the Dai–Pan positive lower asymptotic density theorem for Romanoff-type prime-square sumsets. (1 declaration; Romanoff 1934; Chen & Sun 2004)

**Sources**: [Nathanson 1996](https://doi.org/10.1007/978-1-4757-3845-2), *Additive Number Theory*; [Halberstam & Roth 1983](https://doi.org/10.1007/978-1-4613-8227-0), *Sequences*; [Romanoff 1934](https://doi.org/10.1007/bf01449161), *Über einige Sätze der additiven Zahlentheorie*; [Chen & Sun 2004](https://doi.org/10.1016/j.jnt.2003.11.009), *On Romanoff's constant*


