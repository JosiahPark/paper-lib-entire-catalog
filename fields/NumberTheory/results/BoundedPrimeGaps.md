# Bounded Prime Gaps

Area `PaperLib.NumberTheory.BoundedPrimeGaps` of DeepMind's PaperLib: 15 modules, 259 public theorems, 47 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 28 | Prime-Admissible Finite Sets, Primorial Pigeonhole Extraction, and Prime Difference Sets |
| `ConsecutiveClusters` | 12 | Consecutive Prime Clusters (Banks–Freiberg–Turnage-Butterbaugh) and Huang–Wu 721 Theorem |
| `ConsecutivePrimes` | 47 | Consecutive Primes, de Polignac Numbers, Kronecker Numbers, and Classical Conjectures |
| `ElliottHalberstam` | 32 | The Elliott–Halberstam and Generalized Elliott–Halberstam Conjectures |
| `IsolatedPrimes` | 21 | Sierpiński's Theorem on Isolated Primes with Prescribed Bilateral Prime Gaps |
| `LegendreConjecture` | 12 | Legendre's Conjecture |
| `MaynardProgressionSieve` | 3 | Unweighted Maynard Five-Tuple Progression Sieve under Distribution Level $40005 / 40006$ |
| `MaynardSimplexFive` | 7 | Discretized Maynard Five-Tuple Simplex Weights and Variational Ratio Bound |
| `MaynardTao` | 5 | The Maynard–Tao Prime Clusters Theorem, Bounded Prime Gaps, and Prime Differences |
| `NumberFieldAdmissible` | 34 | Ideal-Admissible Sets and Norm Diameters in Number Fields |
| `NumberFieldClusters` | 9 | Prime-Norm Pairs and Bounded Prime Gaps in Class-Number-One Imaginary Quadratic Fields |
| `Polymath8b` | 16 | Polymath8b Quantitative Prime Clusters, Bounded Prime Gaps, and Conditional Refinements |
| `PrimeCountingDistribution` | 5 | Mertens Geometric Windows and Cross-Coprime Selberg Error Bounds under Distribution Level |
| `PrimeProducingChain` | 18 | Prime-Producing Tuples and the Tao–Ziegler Prime-Producing Chain Theorem |
| `PrimeProducingCompactness` | 10 | Factorial Admissible Blocks and Probability Compactness for Prime-Producing Chains |

### Prime-Admissible Finite Sets, Primorial Pigeonhole Extraction, and Prime Difference Sets

`PaperLib.NumberTheory.BoundedPrimeGaps.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BoundedPrimeGaps/Basic.lean) · 28 public theorems · 2 definitions · 392 lines

This module develops the arithmetic and combinatorial foundations of prime-admissible finite subsets of `ℕ` and the integer prime difference set `Int.primeSet - Int.primeSet` in Lean with standard axioms:

- **Prime-admissible finite sets (`Finset.IsPrimeAdmissible`)**: finite subsets `H ⊆ ℕ` omitting at least one residue class modulo every prime `p`, finite-prime reduction to `p ∈ Finset.Icc 2 H.card` and computable `DecidablePred` instance, downward subset heredity, rightward additive translation invariance, positive witnesses (`∅`, `{a}`, `{0, 2}`), and non-admissible discrete intervals (`{0, 1}` and `Finset.range m` for `2 ≤ m`);
- **Arbitrarily large prime-admissible sets and primorial pigeonhole extraction**: unconditional existence of prime-admissible sets of every cardinality `k : ℕ` via primes strictly above `k`, and pigeonhole extraction modulo `primorial k` of a `k`-element subset `T ⊆ S` whose minimum-shifted translate `T.image (· - t₀)` is prime-admissible whenever `primorial k * (k - 1) + 1 ≤ S.card`;
- **Integer prime set and prime difference set (`Int.primeSet`)**: membership characterizations for `Int.primeSet` and `Int.primeSet - Int.primeSet`, negation symmetry, small differences `0, 1, 2`, the parity obstruction `7 ∉ Int.primeSet - Int.primeSet`, and the `2`-element counterexample `S = {1, 8}` avoiding `Int.primeSet - Int.primeSet`;
- **Unconditional prime-cluster base cases and sharpness**: unconditional validity of the prime-cluster property at `m = 0` and `m = 1`, local congruence obstruction on non-admissible sets and `Finset.range m` (`2 ≤ m`), failure of universal cluster existence without `Finset.IsPrimeAdmissible`, and necessity of `m ≤ H.card`.

**Main declarations**

- `Finset.IsPrimeAdmissible`, `Finset.isPrimeAdmissible_def`, `Finset.isPrimeAdmissible_iff`, `Finset.isPrimeAdmissible_iff_le_card`, `Finset.instDecidablePredIsPrimeAdmissible`: prime-admissibility of finite subsets of `ℕ`, finite-prime characterization, and decidability.
- `Finset.IsPrimeAdmissible.subset`, `Finset.card_image_add_right_mod`, `Finset.isPrimeAdmissible_image_add_right`, `Finset.isPrimeAdmissible_empty`, `Finset.isPrimeAdmissible_singleton`, `Finset.isPrimeAdmissible_zero_two`, `Finset.not_isPrimeAdmissible_zero_one`, `Finset.not_isPrimeAdmissible_range`: closure properties and small positive/negative benchmarks.
- `Nat.exists_isPrimeAdmissible_card_eq`, `Finset.exists_translate_isPrimeAdmissible_of_primorial`: existence of prime-admissible sets of every cardinality and primorial pigeonhole extraction.
- `Int.primeSet`, `Int.primeSet_def`, `Int.mem_primeSet_iff`, `Int.mem_primeSet_sub_self_iff`, `Int.zero_mem_primeSet_sub_self`, `Int.neg_primeSet_sub_self`, `Int.one_mem_primeSet_sub_self`, `Int.two_mem_primeSet_sub_self`, `Int.seven_notMem_primeSet_sub_self`, `Int.exists_finset_card_two_diff_notMem_primeSet_sub_self`: integer prime set, prime difference set, small elements, and parity obstruction at `7`.
- `Nat.admissible_prime_clusters_zero`, `Nat.admissible_prime_clusters_one`, `Nat.not_prime_clusters_card_of_not_isPrimeAdmissible`, `Nat.not_prime_clusters_range_of_two_le`, `Nat.not_forall_prime_clusters_without_admissible`, `Nat.not_prime_clusters_of_card_lt`: unconditional `m = 0, 1` base cases and hypothesis-sharpness counterexamples.

**Literature-linked results**

- *theorem, close match* — Translation invariance of admissibility and necessity of admissibility for infinitely many simultaneous prime shifts. (4 declarations; Maynard 2014)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Maynard 2014](https://doi.org/10.4007/annals.2015.181.1.7), *Small gaps between primes*


### Consecutive Prime Clusters (Banks–Freiberg–Turnage-Butterbaugh) and Huang–Wu 721 Theorem

`PaperLib.NumberTheory.BoundedPrimeGaps.ConsecutiveClusters` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BoundedPrimeGaps/ConsecutiveClusters.lean) · 12 public theorems · 1 definitions · 462 lines

Flags: 5 results depend on megatheorems

This module proves the Banks–Freiberg–Turnage-Butterbaugh consecutive primes in tuples theorem under standard Lean axioms (from unconditional Maynard–Tao prime clusters in arithmetic progressions and CRT composite-sieving progressions), derives its de Polignac difference corollaries, proves the explicit Huang–Wu `r = 721` Kronecker theorem as a `@[megatheorem_corollary]` of the Polymath8b `k = 50` pillar, and records unconditional base-case and sharpness theorems under standard Lean axioms:

1. **Banks–Freiberg–Turnage-Butterbaugh Consecutive Primes in Tuples (`Nat.banks_freiberg_turnage_butterbaugh_consecutive_primes`, proved under standard Lean axioms)**: for every `m : ℕ`, there exists `k ≥ m` such that every prime-admissible finite set `H ⊆ ℕ` with `k ≤ H.card` contains an `m`-element subset `H' ⊆ H` whose translates `n + H'` consist of `m` consecutive primes for arbitrarily large `n : ℕ` (Banks, Freiberg, & Turnage-Butterbaugh 2015, Theorem 1).
2. **de Polignac difference corollaries (`Nat.exists_dePolignac_mem_of_isPrimeAdmissible`, `Nat.dePolignacSet_nonempty`, proved under standard Lean axioms)**: specializing `m = 2` extracts a de Polignac difference `b - a ∈ Nat.dePolignacSet` from any sufficiently large prime-admissible finite set `H`, and establishes `Nat.dePolignacSet.Nonempty`.
3. **Huang–Wu Explicit `r = 721` Kronecker Theorem (`Nat.huang_wu_kronecker_isDeltaStar`, `@[megatheorem_corollary]`)**: proved from `Nat.polymath8b_prime_clusters_fifty` via greedy residue-class elimination modulo all primes `p ≤ 47`, together with `IsDeltaStar r`, `IsIPrStar r`, `IsIPStar`, and `Set.IsAddSyndeticSet` corollaries for `r ≥ 721`.
4. **Unconditional base cases and sharpness witnesses**: `Nat.consecutive_prime_clusters_zero`, `Nat.consecutive_prime_clusters_one`, `Nat.not_consecutive_prime_clusters_zero_one`, and `Nat.not_kroneckerSet_isDeltaStar_two`, all proved under standard Lean axioms.

**Main declarations**

- `Nat.banks_freiberg_turnage_butterbaugh_consecutive_primes`: BFTB consecutive-primes theorem (proved under standard Lean axioms).
- `Nat.exists_dePolignac_mem_of_isPrimeAdmissible`, `Nat.dePolignacSet_nonempty`: extraction of de Polignac differences from large prime-admissible sets.
- `Nat.huang_wu_kronecker_isDeltaStar`: Huang–Wu `721` `Δ_721*` theorem for `Nat.kroneckerSet` (`@[megatheorem_corollary]` of `Nat.polymath8b_prime_clusters_fifty`).
- `Nat.kroneckerSet_isDeltaStar_of_le`, `Nat.kroneckerSet_isIPrStar_of_le`, `Nat.kroneckerSet_isIPStar`, `Nat.kroneckerSet_isAddSyndeticSet`.
- `Nat.consecutive_prime_clusters_zero`, `Nat.consecutive_prime_clusters_one`, `Nat.not_consecutive_prime_clusters_zero_one`, `Nat.not_kroneckerSet_isDeltaStar_two`.

**Literature-linked results**

- *theorem, close match* — Banks-Freiberg-Turnage-Butterbaugh consecutive primes in tuples theorem, non-emptiness of de Polignac numbers, and syndeticity/Delta* properties of Kronecker prime differences. (5 declarations; Banks, Freiberg & Turnage-Butterbaugh 2015)

**Sources**: [Guy 1981](https://doi.org/10.1007/978-1-4757-1738-9), *Unsolved Problems in Number Theory*; [Banks, Freiberg & Turnage-Butterbaugh 2015](https://doi.org/10.4064/aa167-3-4), *Consecutive primes in tuples*


### Consecutive Primes, de Polignac Numbers, Kronecker Numbers, and Classical Conjectures

`PaperLib.NumberTheory.BoundedPrimeGaps.ConsecutivePrimes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BoundedPrimeGaps/ConsecutivePrimes.lean) · 47 public theorems · 9 definitions · 503 lines

Flags: states conjecture(s)

This module develops consecutive prime pairs and consecutive prime tuples in `ℕ`, defines the sets of de Polignac numbers, Kronecker numbers, and Maillet numbers in `ℕ+`, establishes parity obstructions and unconditional equivalences, and states the classical open conjectures as canonical Lean `Prop` predicates:

1. **Consecutive primes and finite consecutive-prime clusters (`Nat`, `Finset`)**: `Nat.ConsecutivePrimes p q`, `Finset.IsConsecutivePrimes P`, interval-filter equivalence `Finset.isConsecutivePrimes_iff_filter_Icc`, two-element consecutive-prime extraction `Finset.IsConsecutivePrimes.exists_consecutivePrimes_of_two_le`, and parity of gaps between odd consecutive primes.
2. **de Polignac, Kronecker, and Maillet sets (`Nat`)**: `Nat.dePolignacSet` ($\mathbf{POL}$, positive differences occurring infinitely often between consecutive primes), `Nat.kroneckerSet` ($\mathcal{K}$, positive differences occurring infinitely often between primes), and `Nat.mailletSet` (positive differences of two primes), together with `Nat.dePolignacSet_subset_kroneckerSet`, `Nat.kroneckerSet_subset_mailletSet`, parity theorems `Nat.even_of_mem_dePolignacSet` and `Nat.even_of_mem_kroneckerSet`, separating witnesses `(1 : ℕ+) ∈ Nat.mailletSet \ Nat.kroneckerSet` and `(7 : ℕ+) ∉ Nat.mailletSet`, and the de Polignac extraction lemma `Nat.mem_dePolignacSet_of_consecutivePrimes_image`.
3. **Canonical open conjectures (`Nat`)**: `Nat.MailletConjecture` (Maillet 1905), `Nat.KroneckerConjecture` (Kronecker 1901), `Nat.DePolignacConjecture` (de Polignac 1849), and `Nat.DePolignacDeltaStarQuestion` (Goswami 2024), together with their formal implications to `PaperLib.Nat.TwinPrimeConjecture` (`PaperLib.NumberTheory.Prime.GoldbachTwin`) proved under standard Lean axioms.

**Main declarations**

- `Nat.ConsecutivePrimes`, `Nat.consecutivePrimes_def`, `Nat.consecutivePrimes_iff`, `Nat.ConsecutivePrimes.even_sub_of_ne_two`, `Nat.ConsecutivePrimes.sub_eq_one_iff`.
- `Finset.IsConsecutivePrimes`, `Finset.isConsecutivePrimes_def`, `Finset.isConsecutivePrimes_iff`, `Finset.isConsecutivePrimes_pair_iff`, `Finset.isConsecutivePrimes_iff_filter_Icc`, `Finset.IsConsecutivePrimes.exists_consecutivePrimes_of_two_le`, `Finset.IsConsecutivePrimes.consecutivePrimes_of_card_eq_two`.
- `Nat.dePolignacSet`, `Nat.kroneckerSet`, `Nat.mailletSet`, `Nat.dePolignacSet_subset_kroneckerSet`, `Nat.kroneckerSet_subset_mailletSet`, `Nat.even_of_mem_dePolignacSet`, `Nat.even_of_mem_kroneckerSet`, `Nat.one_mem_mailletSet_notMem_kroneckerSet`, `Nat.seven_notMem_mailletSet`, `Nat.mem_dePolignacSet_of_consecutivePrimes_image`.
- `Nat.MailletConjecture`, `Nat.KroneckerConjecture`, `Nat.DePolignacConjecture`, `Nat.dePolignacConjecture_iff_forall`, `Nat.DePolignacDeltaStarQuestion`, `Nat.twinPrimeConjecture_iff_two_mem_dePolignacSet`, `Nat.dePolignacConjecture_imp_twinPrimeConjecture`, `Nat.dePolignacConjecture_imp_kroneckerConjecture`, `Nat.kroneckerConjecture_imp_mailletConjecture`, `Nat.dePolignacDeltaStarQuestion_imp_isIPStar`.

**Literature-linked results**

- *conjecture, exact match* — Maillet's open conjecture that every positive even integer is expressible as a difference of two primes. (1 declaration; Guy 1981)
- *conjecture, exact match* — Kronecker's open conjecture that every positive even integer is expressible in infinitely many ways as a difference of two primes. (1 declaration; Guy 1981)
- *conjecture, exact match* — De Polignac's open conjecture that every positive even integer occurs infinitely often as a gap between consecutive primes. (1 declaration; Hardy & Littlewood 1923)
- *conjecture, exact match* — Open combinatorial question asking whether the set of de Polignac numbers is a Delta* set. (1 declaration; Guy 1981)
- *theorem, close match* — Logical implications linking de Polignac's conjecture to twin primes, Kronecker's conjecture, and Maillet's conjecture. (4 declarations; Guy 1981)

**Sources**: [Guy 1981](https://doi.org/10.1007/978-1-4757-1738-9), *Unsolved Problems in Number Theory*; [Hardy & Littlewood 1923](https://doi.org/10.1007/bf02403921), *Some problems of 'Partitio numerorum'; III: On the expression of a number as a sum of primes*


### The Elliott–Halberstam and Generalized Elliott–Halberstam Conjectures

`PaperLib.NumberTheory.BoundedPrimeGaps.ElliottHalberstam` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BoundedPrimeGaps/ElliottHalberstam.lean) · 32 public theorems · 8 definitions · 1,035 lines

Flags: states conjecture(s)

This module defines the canonical Layer 3 open-conjecture predicates for the distribution of primes and Siegel–Walfisz bilinear convolutions in arithmetic progressions to large moduli:

- **Prime distribution level (`Nat.HasPrimeDistributionLevel`) & Elliott–Halberstam conjecture (`ElliottHalberstamConjecture`)**: asserts for every exponent `0 < θ < 1` and every `A > 0` that the cumulative prime-counting error `∑ q ∈ Finset.Icc 1 ⌊x ^ θ⌋₊, Nat.maxPrimeCountingModError x q` is `O_A(x / (log x) ^ A)` (Elliott–Halberstam 1968).
- **Siegel–Walfisz property & bilinear progression error (`Nat.HasSiegelWalfiszCondition`, `Nat.bilinearModSum`, `Nat.bilinearCoprimeSum`, `Nat.maxBilinearModError`, `Nat.HasBilinearDistributionLevel`)**: progression discrepancy for Dirichlet convolutions of divisor-bounded arithmetic sequences `α, β : ℕ → ℝ` satisfying uniform Siegel–Walfisz bounds at scales `x ^ ε ≤ N, M` with `N * M ≤ x`, defining the Generalized Elliott–Halberstam conjecture (`GeneralizedElliottHalberstamConjecture`, Motohashi–Pintz 2008; Polymath8b 2014).
- **Unconditional base cases, monotonicity, non-vacuity, and sharpness (Lean with standard axioms)**: validity at nonpositive exponents `θ ≤ 0`, monotonicity in `θ`, positive and negative witnesses for `Nat.HasSiegelWalfiszCondition` (`fun _ ↦ 1` and modulo-3 biased indicators), and unconditional refutations of both `Nat.HasPrimeDistributionLevel θ` and `Nat.HasBilinearDistributionLevel θ` for all `1 ≤ θ`.

**Main declarations**

- `Nat.maxPrimeCountingModError_one_right`: exact vanishing of `Nat.maxPrimeCountingModError` at modulus `q = 1`.
- `Nat.HasPrimeDistributionLevel`, `Nat.hasPrimeDistributionLevel_def`, `Nat.hasPrimeDistributionLevel_iff`, `Nat.hasPrimeDistributionLevel_of_nonpos`, `Nat.HasPrimeDistributionLevel.mono`, `Nat.not_hasPrimeDistributionLevel_of_one_le`, `Nat.not_hasPrimeDistributionLevel_one`: prime distribution level predicate, unfolding API, monotonicity, and `θ ≥ 1` sharpness refutation.
- `ElliottHalberstamConjecture`, `elliottHalberstamConjecture_def`, `elliottHalberstamConjecture_iff`, `elliottHalberstamConjecture_iff_lt_one`, `ElliottHalberstamConjecture.level`: canonical Elliott–Halberstam conjecture predicate and API.
- `Nat.HasSiegelWalfiszCondition`, `Nat.hasSiegelWalfiszCondition_def`, `Nat.hasSiegelWalfiszCondition_iff`, `Nat.hasSiegelWalfiszCondition_const_one`, `Nat.not_hasSiegelWalfiszCondition_modThree`: Siegel–Walfisz condition on `[1, N]`, unfolding API, and positive/negative witnesses.
- `Nat.bilinearModSum`, `Nat.bilinearCoprimeSum`, `Nat.maxBilinearModError`, `Nat.HasBilinearDistributionLevel`, `GeneralizedElliottHalberstamConjecture`: bilinear progression errors, distribution-level predicate with `θ ≤ 0` and `1 ≤ θ` sharpness bounds, and the Generalized Elliott–Halberstam conjecture.

**Literature-linked results**

- *conjecture, exact match* — Elliott-Halberstam open conjecture asserting that the primes have level of distribution theta for every 0 &lt; theta &lt; 1. (1 declaration; Montgomery & Vaughan 2006)
- *conjecture, exact match* — Generalized Elliott-Halberstam open conjecture asserting arbitrary level of distribution below 1 for Siegel-Walfisz bilinear convolutions. (1 declaration; Polymath 2014)
- *theorem, close match* — Monotonicity of distribution levels, failure at level 1, and implication from the generalized to the classical Elliott-Halberstam conjecture. (4 declarations; Polymath 2014)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Polymath 2014](https://doi.org/10.1186/s40687-014-0012-7), *Variants of the Selberg sieve, and bounded intervals containing many primes*


### Sierpiński's Theorem on Isolated Primes with Prescribed Bilateral Prime Gaps

`PaperLib.NumberTheory.BoundedPrimeGaps.IsolatedPrimes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BoundedPrimeGaps/IsolatedPrimes.lean) · 21 public theorems · 1 definitions · 308 lines

This module formalizes isolated primes with prescribed bilateral prime-free neighborhoods and proves Sierpiński's unconditional 1948 theorem (W. Sierpiński, *Remarque sur la répartition des nombres premiers*, Colloq. Math. 1 (1948), 193–194) under standard Lean axioms:

- **Bilateral isolated primes (`Nat.IsIsolatedPrime`)**: a natural number `q` is an `H`-isolated prime if `H < q`, `q` is prime, and every prime `p` satisfying `q - H ≤ p ≤ q + H` equals `q`. We establish closed-interval characterizations on `Finset.Icc (q - H) (q + H)`, composite-shift consequences `¬ (q - k).Prime` and `¬ (q + k).Prime` for `1 ≤ k ≤ H`, strict bilateral prime-gap bounds `p < q - H` (`p < q`) and `q + H < p` (`q < p`), downward monotonicity in `H`, and the degenerate `H = 0` characterization `Nat.IsIsolatedPrime 0 q ↔ q.Prime`.
- **Sierpiński's theorem (`Nat.exists_prime_gt_isIsolatedPrime`)**: for every gap parameter `H : ℕ` and threshold `B : ℕ`, there exists a prime `q > B` that is `H`-isolated. The proof combines the Chinese Remainder Theorem (`Nat.chineseRemainderOfFinset`) over `2 * H` distinct primes strictly exceeding `H` with Dirichlet's theorem on primes in arithmetic progressions (`Nat.forall_exists_prime_gt_and_modEq`) so that each neighbor `q ± k` (`1 ≤ k ≤ H`) is a proper multiple of one of the chosen primes.
- **Infinitude, cofinality, and explicit benchmarks**: infinitude and filter cofinality of `H`-isolated primes (`Nat.infinite_isIsolatedPrime`, `Nat.infinite_gt_and_isIsolatedPrime`, `Nat.frequently_isIsolatedPrime`), obstructions at `q = 2` (`1 ≤ H`) and `(H, q) = (1, 3)`, and explicit isolated-prime witnesses `(1, 5)` and `(6, 211)`.

**Main declarations**

- `Nat.IsIsolatedPrime`, `Nat.isIsolatedPrime_def`, `Nat.isIsolatedPrime_iff`, `Nat.isIsolatedPrime_iff_Icc`, `Nat.filter_prime_Icc_eq_singleton_of_isIsolatedPrime`: definition of `H`-isolated primes and finite-interval characterizations.
- `Nat.IsIsolatedPrime.gt`, `Nat.IsIsolatedPrime.prime`, `Nat.IsIsolatedPrime.eq_of_prime_mem`, `Nat.IsIsolatedPrime.not_prime_sub`, `Nat.IsIsolatedPrime.not_prime_add`, `Nat.IsIsolatedPrime.add_lt_of_prime_gt`, `Nat.IsIsolatedPrime.lt_sub_of_prime_lt`, `Nat.IsIsolatedPrime.mono_left`, `Nat.isIsolatedPrime_zero_iff`: projections, composite neighbors, bilateral prime-gap inequalities, and monotonicity in `H`.
- `Nat.exists_prime_gt_isIsolatedPrime`, `Nat.infinite_isIsolatedPrime`, `Nat.infinite_gt_and_isIsolatedPrime`, `Nat.frequently_isIsolatedPrime`: Sierpiński's unconditional existence, infinitude, and cofinality theorems for `H`-isolated primes.
- `Nat.not_isIsolatedPrime_two`, `Nat.not_isIsolatedPrime_one_three`, `Nat.isIsolatedPrime_one_five`, `Nat.isIsolatedPrime_six_211`: small prime-gap obstructions and concrete isolated-prime benchmarks.

**Literature-linked results**

- *theorem, close match* — Sierpinski's theorem proving the infinitude of primes with arbitrarily large prescribed prime-free intervals on both sides. (3 declarations; Sierpiński 1948)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Sierpiński 1948](https://doi.org/10.4064/cm-1-3-193-194), *Remarque sur la répartition des nombres premiers*


### Legendre's Conjecture

`PaperLib.NumberTheory.BoundedPrimeGaps.LegendreConjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BoundedPrimeGaps/LegendreConjecture.lean) · 12 public theorems · 2 definitions · 145 lines

Flags: states conjecture(s)

This module defines the canonical open-conjecture predicates `Nat.LegendreConjectureAt` and `Nat.LegendreConjecture`, together with unconditional base cases, sharpness at `m = 0`, and an equivalence in terms of Mathlib's prime-counting function `Nat.primeCounting`.

**Main declarations**

- `Nat.LegendreConjectureAt`: pointwise predicate asserting the existence of a prime `p` with `m ^ 2 < p` and `p < (m + 1) ^ 2`.
- `Nat.legendreConjectureAt_def`, `Nat.legendreConjectureAt_iff`: unfolding lemmas for `Nat.LegendreConjectureAt`.
- `Nat.LegendreConjecture`: Legendre's conjecture (`∀ m : ℕ, 1 ≤ m → LegendreConjectureAt m`).
- `Nat.legendreConjecture_def`, `Nat.legendreConjecture_iff`, `Nat.LegendreConjecture.at`: unfolding and specialization API for `Nat.LegendreConjecture`.
- `Nat.not_legendreConjectureAt_zero`: unconditional sharpness at `m = 0` (no prime lies in `(0, 1)`).
- `Nat.legendreConjectureAt_one`, `Nat.legendreConjectureAt_two`, `Nat.legendreConjectureAt_three`, `Nat.legendreConjectureAt_four`, `Nat.legendreConjectureAt_five`: unconditional verification of `LegendreConjectureAt m` for `1 ≤ m ≤ 5`.
- `Nat.legendreConjecture_iff_primeCounting`: equivalence between `Nat.LegendreConjecture` and strict growth `Nat.primeCounting (m ^ 2) < Nat.primeCounting ((m + 1) ^ 2)` for all `m ≥ 1`.

**Literature-linked results**

- *conjecture, exact match* — Pointwise instance of Legendre's open conjecture asserting the existence of a prime strictly between m^2 and (m + 1)^2. (1 declaration; Guy 1981)
- *conjecture, exact match* — Legendre's open conjecture that for every positive integer m there is a prime strictly between m^2 and (m + 1)^2. (1 declaration; Guy 1981)
- *theorem, close match* — Small-m base cases, sharpness at m = 0, and prime-counting equivalence for Legendre's conjecture. (4 declarations; Guy 1981)

**Sources**: [Guy 1981](https://doi.org/10.1007/978-1-4757-1738-9), *Unsolved Problems in Number Theory*


### Unweighted Maynard Five-Tuple Progression Sieve under Distribution Level $40005 / 40006$

`PaperLib.NumberTheory.BoundedPrimeGaps.MaynardProgressionSieve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BoundedPrimeGaps/MaynardProgressionSieve.lean) · 3 public theorems · 2 definitions · 1,197 lines

This module combines the discretized five-tuple Maynard simplex weight of `PaperLib.NumberTheory.BoundedPrimeGaps.MaynardSimplexFive`, the Mertens geometric-window and cross-coprime Selberg progression error bounds of `PaperLib.NumberTheory.BoundedPrimeGaps.PrimeCountingDistribution`, and the multidimensional Selberg quadratic-form diagonalizations of `PaperLib.NumberTheory.CongruentPrimes.SelbergMatrix` to prove under standard Lean axioms that prime distribution level $\theta' = 40005 / 40006 < 1$ implies infinitely many two-prime clusters in every prime-admissible $5$-tuple:

- **Concrete prime-quintuplet witnesses (`Nat.card_prime_quintuplet_at_five`, `Nat.card_prime_quintuplet_at_eleven`)**: at $n = 5$ and $n = 11$, all five shifts of the narrow admissible tuple $\{0, 2, 6, 8, 12\}$ are prime ($\{5, 7, 11, 13, 17\}$ and $\{11, 13, 17, 19, 23\}$).
- **Conditional five-tuple prime clusters at fixed level $\theta' = 40005 / 40006$ (`Nat.prime_clusters_five_of_hasPrimeDistributionLevel`)**: every prime-admissible $5$-tuple $H$ produces $n \ge N$ with at least two primes in $n + H$.

**Main declarations**

- `Nat.card_prime_quintuplet_at_five`, `Nat.card_prime_quintuplet_at_eleven`: explicit prime quintuplet evaluations for $\{0, 2, 6, 8, 12\}$.
- `Nat.prime_clusters_five_of_hasPrimeDistributionLevel`: five-tuple prime clusters from `Nat.HasPrimeDistributionLevel (40005 / 40006)`.

**Literature-linked results**

- *theorem, close match* — Five-tuple Maynard progression sieve proving infinitely many prime pairs inside any admissible 5-tuple under distribution level 40005/40006. (3 declarations; Maynard 2014)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Maynard 2014](https://doi.org/10.4007/annals.2015.181.1.7), *Small gaps between primes*


### Discretized Maynard Five-Tuple Simplex Weights and Variational Ratio Bound

`PaperLib.NumberTheory.BoundedPrimeGaps.MaynardSimplexFive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BoundedPrimeGaps/MaynardSimplexFive.lean) · 7 public theorems · 10 definitions · 1,473 lines

This module constructs an explicit piecewise-constant discretization of Maynard's symmetric five-variable polynomial $5 P_2 - 15(1 - P_1) + 70(1 - P_1) P_2 + 49(1 - P_1)^2$ on a logarithmic grid of resolution $A = 10000$ over squarefree $W$-coprime integers, and proves under standard Lean axioms via discrete Vandermonde convolution on integer simplices that the associated diagonal Selberg sieve ratio exceeds $2$:

- **Logarithmic grid five-tuple weight (`Nat.maynardFiveGridTuple`)**: bounded in $[0, 1]$, supported on squarefree $W$-coprime products strictly below $R$, and invariant under inserting a coordinate at any index `j : Fin 5` versus appending via `Fin.snoc`.
- **Quantitative diagonal variational bound (`Nat.exists_maynardFiveGridTuple_concentration`)**: supplies positive constants $c_D, c_N, B_{\min} > 0$ satisfying $\frac{20003}{10000}\, c_D \le 5\, c_N$ such that for every $W$-tricked modulus $W \ge 2$ divisible by all primes $p \le B_0$ ($B_0 \ge B_{\min}$) and all sufficiently large $R$, the diagonal $S_1$ and $S_2$ forms satisfy $(c_D / 64)\, S_W(R)^5 \le D \le c_D L^5$ and $c_N L^6 \le N_{\mathrm{diag}}$ where $L = (\varphi(W) / W) \log R$.
- **Boundary evaluation witnesses (`Nat.maynardFiveGridTuple_of_le_one`, `Nat.maynardFiveGridTuple_ones`)**: explicit vanishing when $R \le 1$ or on the unit tuple.

**Main declarations**

- `Nat.maynardFiveGridTuple`: discretized Maynard five-tuple sieve weight on `Fin 5 → ℕ`.
- `Nat.maynardFiveGridTuple_support`, `Nat.maynardFiveGridTuple_nonneg`, `Nat.maynardFiveGridTuple_le_one`, `Nat.maynardFiveGridTuple_insertNth`: support, $[0, 1]$ bounds, and coordinate-insertion symmetry.
- `Nat.exists_maynardFiveGridTuple_concentration`: quantitative variational bound achieving $5 N_{\mathrm{diag}} / (L D) \ge 20003 / 10000 > 2$.
- `Nat.maynardFiveGridTuple_of_le_one`, `Nat.maynardFiveGridTuple_ones`: concrete boundary evaluations.

**Literature-linked results**

- *theorem, close match* — Support, boundedness, and diagonal concentration ratio bound for the discretized five-tuple Maynard simplex weight. (3 declarations; Maynard 2014)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Maynard 2014](https://doi.org/10.4007/annals.2015.181.1.7), *Small gaps between primes*


### The Maynard–Tao Prime Clusters Theorem, Bounded Prime Gaps, and Prime Differences

`PaperLib.NumberTheory.BoundedPrimeGaps.MaynardTao` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BoundedPrimeGaps/MaynardTao.lean) · 5 public theorems · 0 definitions · 193 lines

This module proves the Maynard–Tao prime clusters theorem (`Nat.maynard_tao_admissible_prime_clusters`) unconditionally under standard Lean axioms on prime-admissible finite subsets of `ℕ` by specializing the arithmetic-progression prime-cluster theorem (`Nat.maynard_tao_admissible_prime_clusters_modEq`) at modulus `W₀ = 1` and residue `b₀ = 0`, and derives its classical consequences:

- **Maynard–Tao prime clusters (`Nat.maynard_tao_admissible_prime_clusters`)**: for every `m : ℕ`, there exists `k ≥ m` such that every prime-admissible `H : Finset ℕ` of cardinality `k` yields at least `m` primes in `n + H` for arbitrarily large `n` (Maynard 2015; Tao; Polymath8b 2014);
- **Monotone cardinality form (`Nat.maynard_tao_admissible_prime_clusters_ge`)**: extension from `H.card = k` to `k ≤ H.card` by downward subset heredity of `Finset.IsPrimeAdmissible`;
- **Bounded-length prime clusters and bounded prime gaps** (`Nat.exists_bounded_prime_cluster`, `Nat.exists_bounded_prime_gap`): existence of `B ≥ 1` such that `[n, n + B]` contains at least `m` primes for infinitely many `n`, and existence of `B ≥ 2` such that arbitrarily large prime pairs `p < q` satisfy `q ≤ p + B`;
- **Huang–Wu prime-difference theorem** (`Int.exists_forall_finset_card_exists_sub_mem_primeSet_sub_self`): existence of `r ≥ 3` such that every `r`-element subset `S ⊆ ℕ` determines a positive difference in `Int.primeSet - Int.primeSet` (Huang–Wu 2017).

**Main declarations**

- `Nat.maynard_tao_admissible_prime_clusters`: unconditional Maynard–Tao prime clusters theorem.
- `Nat.maynard_tao_admissible_prime_clusters_ge`: monotone cardinality corollary (`k ≤ H.card`).
- `Nat.exists_bounded_prime_cluster`: bounded-diameter prime `m`-clusters (`1 ≤ m`).
- `Nat.exists_bounded_prime_gap`: bounded gaps between primes (`2 ≤ B`).
- `Int.exists_forall_finset_card_exists_sub_mem_primeSet_sub_self`: Huang–Wu prime-difference intersection theorem (`3 ≤ r`).

**Literature-linked results**

- *theorem, close match* — Unconditional Maynard-Tao prime clusters theorem, bounded gaps between arbitrarily many primes, and finite prime-difference patterns. (4 declarations; Maynard 2014)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Maynard 2014](https://doi.org/10.4007/annals.2015.181.1.7), *Small gaps between primes*


### Ideal-Admissible Sets and Norm Diameters in Number Fields

`PaperLib.NumberTheory.BoundedPrimeGaps.NumberFieldAdmissible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BoundedPrimeGaps/NumberFieldAdmissible.lean) · 34 public theorems · 4 definitions · 880 lines

Flags: states conjecture(s)

This module develops the reusable arithmetic and combinatorial foundations of ideal-admissible finite subsets and norm diameters in the ring of integers `𝓞 K` of a number field `K` under standard Lean axioms:

- **Ideal-admissible finite sets (`NumberField.RingOfIntegers.IsIdealAdmissible`)**: finite subsets `H ⊆ 𝓞 K` whose reduction modulo every prime ideal `P : Ideal (𝓞 K)` omits at least one residue class in `𝓞 K ⧸ P`, together with reductions to nonzero prime ideals (`P ≠ ⊥`), absolute-norm bounds `(H.image (Ideal.Quotient.mk P)).card < Ideal.absNorm P`, and bounded-norm checks `Ideal.absNorm P ≤ H.card`;
- **Closure, affine transformations, and ring-isomorphism transport**: downward subset heredity, empty and singleton witnesses, additive translation invariance on both sides, left scaling by any nonzero `γ : 𝓞 K`, and transport along any ring isomorphism `e : 𝓞 K ≃+* S` including the finite-quotient missing-residue criterion `∃ s : S, ∀ h ∈ H, e h - s ∉ Q`;
- **Rational-integer lifting and degree-one prime characterization**: lifting prime-admissible finite sets `H : Finset ℕ` to `𝓞 K` via `Nat.cast`, and characterizing ideal-admissibility of `H.image Int.cast` for `H : Finset ℤ` solely via rational primes `p ≤ H.card` admitting a prime ideal of `𝓞 K` of absolute norm `p`;
- **Norm diameter (`NumberField.RingOfIntegers.normDiam`)**: the maximum absolute norm `|(Algebra.norm ℤ (x - y))|` over distinct pairs `x ≠ y` in `H`, upper-bound equivalence, attainment for `2 ≤ H.card`, subset monotonicity, translation invariance, and multiplicative homogeneity under nonzero left scaling;
- **Prime norms, the first Hardy–Littlewood conjecture, unconditional base cases, and sharpness**: primality of algebraic integers whose integer norm has prime absolute value, the number-field first Hardy–Littlewood prime `k`-tuples conjecture predicate `NumberField.RingOfIntegers.FirstHardyLittlewoodConjecture`, unconditional cluster base cases at `m = 0` (general `K`) and `m = 1` (`K = ℚ`), general non-admissibility and cardinality obstructions, and a concrete `m = 2` sharpness counterexample `{0, 1}` in `𝓞 (ℚ(i))` modeled via `QuadraticAlgebra ℚ (-1 : ℚ) 0`.

**Main declarations**

- `NumberField.RingOfIntegers.IsIdealAdmissible`, `NumberField.RingOfIntegers.isIdealAdmissible_def`, `NumberField.RingOfIntegers.isIdealAdmissible_iff`, `NumberField.RingOfIntegers.isIdealAdmissible_iff_ne_bot`, `NumberField.RingOfIntegers.isIdealAdmissible_iff_card_lt_absNorm`, `NumberField.RingOfIntegers.isIdealAdmissible_iff_absNorm_le_card`: ideal-admissibility of finite subsets of `𝓞 K` and finite-quotient / bounded-norm characterizations.
- `NumberField.RingOfIntegers.IsIdealAdmissible.subset`, `NumberField.RingOfIntegers.isIdealAdmissible_empty`, `NumberField.RingOfIntegers.isIdealAdmissible_singleton`, `NumberField.RingOfIntegers.isIdealAdmissible_image_add_left`, `NumberField.RingOfIntegers.isIdealAdmissible_image_add_right`, `NumberField.RingOfIntegers.IsIdealAdmissible.image_mul_left`, `NumberField.RingOfIntegers.isIdealAdmissible_iff_of_ringEquiv`, `NumberField.RingOfIntegers.isIdealAdmissible_of_ringEquiv_forall_finite_quotient`: closure properties, affine invariances, and ring-equivalence criteria.
- `NumberField.RingOfIntegers.isIdealAdmissible_natCast_of_isPrimeAdmissible`, `NumberField.RingOfIntegers.isIdealAdmissible_intCast_iff_forall_prime_absNorm_eq`: lifting from `ℕ` and exact degree-one rational-prime characterization on `ℤ`.
- `NumberField.RingOfIntegers.normDiam`, `NumberField.RingOfIntegers.normDiam_def`, `NumberField.RingOfIntegers.normDiam_empty`, `NumberField.RingOfIntegers.normDiam_singleton`, `NumberField.RingOfIntegers.natAbs_norm_sub_le_normDiam`, `NumberField.RingOfIntegers.normDiam_le_iff`, `NumberField.RingOfIntegers.exists_natAbs_norm_sub_eq_normDiam`, `NumberField.RingOfIntegers.normDiam_subset`, `NumberField.RingOfIntegers.normDiam_image_add_left`, `NumberField.RingOfIntegers.normDiam_image_add_right`, `NumberField.RingOfIntegers.normDiam_image_mul_left`: norm diameter and its algebraic properties.
- `NumberField.RingOfIntegers.prime_of_natPrime_natAbs_norm`, `NumberField.RingOfIntegers.FirstHardyLittlewoodConjecture`, `NumberField.RingOfIntegers.firstHardyLittlewoodConjecture_def`, `NumberField.RingOfIntegers.firstHardyLittlewoodConjecture_iff`, `NumberField.RingOfIntegers.idealAdmissible_prime_norm_clusters_zero`, `NumberField.RingOfIntegers.idealAdmissible_prime_norm_clusters_one_rat`, `NumberField.RingOfIntegers.exists_mem_prime_ideal_of_not_isIdealAdmissible`, `NumberField.RingOfIntegers.not_prime_norm_clusters_of_card_lt`, `NumberField.RingOfIntegers.not_isIdealAdmissible_zero_one_gaussian`, `NumberField.RingOfIntegers.not_exists_prime_norm_pair_zero_one_gaussian`: prime-norm bridge, Hardy–Littlewood predicate, unconditional base cases, and sharpness counterexamples.

**Literature-linked results**

- *conjecture, exact match* — Number-field generalization of the first Hardy-Littlewood prime k-tuples conjecture for ideal-admissible finite subsets. (1 declaration; Hardy & Littlewood 1923)
- *theorem, close match* — Ideal-norm cardinality criterion for admissibility, local prime-ideal obstruction, and non-admissibility of {0, 1} in Z[i]. (3 declarations; Huxley 1971)

**Sources**: [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Huxley 1971](https://doi.org/10.1112/jlms/s2-3.2.233), *The Large Sieve Inequality for Algebraic Number Fields III. Zero-Density Results*; [Hardy & Littlewood 1923](https://doi.org/10.1007/bf02403921), *Some problems of 'Partitio numerorum'; III: On the expression of a number as a sum of primes*


### Prime-Norm Pairs and Bounded Prime Gaps in Class-Number-One Imaginary Quadratic Fields

`PaperLib.NumberTheory.BoundedPrimeGaps.NumberFieldClusters` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BoundedPrimeGaps/NumberFieldClusters.lean) · 9 public theorems · 0 definitions · 536 lines

Flags: 6 results depend on megatheorems

This module specializes the general number-field fifty-element ideal-admissible prime-norm pairs `megatheorem` (`PaperLib.NumberField.exists_prime_norm_pair_of_isIdealAdmissible_card_fifty`) to class-number-one imaginary quadratic number fields (`NumberField.exists_prime_norm_pair_of_isIdealAdmissible_card_fifty`), proves companion non-vacuity and sharpness witnesses under standard Lean axioms, and derives its `@[megatheorem_corollary]` consequences on bounded-norm-diameter prime pairs and rational-integer-shifted prime-norm pairs:

- **Prime-norm pairs in `50`-element ideal-admissible sets (`NumberField.exists_prime_norm_pair_of_isIdealAdmissible_card_fifty`)**: in any imaginary quadratic field `K` (`Module.finrank ℚ K = 2`, `NumberField.discr K < 0`) with `NumberField.classNumber K = 1`, every `50`-element ideal-admissible finite subset `H ⊆ 𝓞 K` and threshold `N : ℕ` admit `α : 𝓞 K` with `(N : ℤ) ≤ Algebra.trace ℤ (𝓞 K) α`, `N ≤ (Algebra.norm ℤ α).natAbs`, and at least two elements `h ∈ H` for which `(Algebra.norm ℤ (α + h)).natAbs` is prime (derived directly from the general number-field pillar `PaperLib.NumberField.exists_prime_norm_pair_of_isIdealAdmissible_card_fifty`, combining the number-field Bombieri–Vinogradov equidistribution theorem of level `1/2` of Huxley 1971 and Hinz 1988, cf. Coleman 1990 for imaginary quadratic Hecke `L`-functions and binary quadratic forms, with the number-field multidimensional Selberg sieve of Castillo–Hall–Lemke Oliver–Pollack–Thompson 2015, Thm. 1.2 & §2, and the `ε`-enlarged Polymath8b sieve optimization `M_50^[ε] > 4` of Polymath 2014, Thm. 1.4(i) & §5, as carried out explicitly for `ℤ[i]` by Vatwani 2017, Thm. 1.1);
- **Companion standard-Lean-axiom witnesses (`NumberField.exists_isIdealAdmissible_card_fifty_gaussian`, `NumberField.not_exists_prime_norm_pair_of_card_lt_two`, `NumberField.not_exists_prime_norm_pair_zero_one_gaussian_cluster`)**: non-degenerate joint satisfaction of all hypotheses on `ℚ(i) = QuadraticAlgebra ℚ (-1 : ℚ) 0`, together with cardinality (`H.card < 2`) and ideal-admissibility (`H = {0, 1}` in `𝓞 (ℚ(i))`) sharpness;
- **Monotone cardinality form (`NumberField.exists_prime_norm_pair_of_isIdealAdmissible_fifty_le_card`)**: extension from `H.card = 50` to `50 ≤ H.card` by downward subset heredity of `IsIdealAdmissible`;
- **Bounded-norm-diameter prime pairs and infinitude (`NumberField.exists_prime_pair_norm_sub_le_normDiam_of_isIdealAdmissible`, `NumberField.infinite_prime_pairs_norm_sub_le_normDiam_of_isIdealAdmissible`)**: existence for arbitrarily large anchor norms and infinitude of distinct prime pairs `(π₁, π₂)` in `𝓞 K` with `(Algebra.norm ℤ (π₁ - π₂)).natAbs ≤ NumberField.RingOfIntegers.normDiam H`;
- **Bounded rational-integer-shifted prime-norm pairs and ordered prime-norm pairs (`NumberField.exists_bounded_int_shift_prime_norm_pair`, `NumberField.infinite_prime_norm_int_shift_pairs_of_isIdealAdmissible`)**: unconditional existence of `B ≥ 1` yielding arbitrarily large prime-norm pairs `α + h₁`, `α + h₂` with `h₁ < h₂ ≤ B`, and infinitude of ordered rational prime pairs `(p₁, p₂)` with `p₁ < p₂` realized as `(Algebra.norm ℤ α, Algebra.norm ℤ (α + h))` with `0 < h ≤ D` from any ideal-admissible integer shift set `S : Finset ℤ` of cardinality `50 ≤ S.card` and diameter at most `D`.

**Main declarations**

- `NumberField.exists_prime_norm_pair_of_isIdealAdmissible_card_fifty`: `50`-tuple prime-norm pairs `@[megatheorem_corollary]` for class-number-one imaginary quadratic fields, specialized from `PaperLib.NumberField.exists_prime_norm_pair_of_isIdealAdmissible_card_fifty`.
- `NumberField.exists_isIdealAdmissible_card_fifty_gaussian`: unconditional non-degenerate joint-hypothesis witness on `QuadraticAlgebra ℚ (-1 : ℚ) 0` (`ℚ(i)`).
- `NumberField.not_exists_prime_norm_pair_of_card_lt_two`: unconditional cardinality sharpness witness (`H.card < 2`).
- `NumberField.not_exists_prime_norm_pair_zero_one_gaussian_cluster`: unconditional ideal-admissibility sharpness witness for `H = {0, 1}` in `𝓞 (ℚ(i))`.
- `NumberField.exists_prime_norm_pair_of_isIdealAdmissible_fifty_le_card`: monotone cardinality corollary (`50 ≤ H.card`).
- `NumberField.exists_prime_pair_norm_sub_le_normDiam_of_isIdealAdmissible`: arbitrarily large prime pairs in `𝓞 K` with positive norm difference bounded by `normDiam H`.
- `NumberField.infinite_prime_pairs_norm_sub_le_normDiam_of_isIdealAdmissible`: infinitude of distinct prime pairs `(π₁, π₂)` in `𝓞 K` with norm difference at most `normDiam H`.
- `NumberField.exists_bounded_int_shift_prime_norm_pair`: unconditional bounded natural-integer shift bound `B ≥ 1` producing prime-norm pairs.
- `NumberField.infinite_prime_norm_int_shift_pairs_of_isIdealAdmissible`: infinitude of ordered prime-norm pairs `(Algebra.norm ℤ α, Algebra.norm ℤ (α + h))` (`0 < h ≤ D`) from ideal-admissible integer shift sets of cardinality at least `50`.

**Literature-linked results**

- *theorem, close match* — Fifty-element ideal-admissible Gaussian witness and derived infinitude of bounded-norm-gap prime pairs in class-number-one imaginary quadratic fields. (4 declarations; Huxley 1971)
- *theorem, exact match* — Derived specialization of the general number-field k = 50 prime-norm pairs megatheorem to class-number-one imaginary quadratic rings of integers. (1 declaration; Huxley 1971)

**Sources**: [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Huxley 1971](https://doi.org/10.1112/jlms/s2-3.2.233), *The Large Sieve Inequality for Algebraic Number Fields III. Zero-Density Results*


### Polymath8b Quantitative Prime Clusters, Bounded Prime Gaps, and Conditional Refinements

`PaperLib.NumberTheory.BoundedPrimeGaps.Polymath8b` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BoundedPrimeGaps/Polymath8b.lean) · 16 public theorems · 1 definitions · 280 lines

Flags: **1 megatheorem** (stated, not proved) · 5 results depend on megatheorems

This module records the quantitative `k = 50` unconditional, `k = 5` (under `ElliottHalberstamConjecture`), and `k = 3` (under `GeneralizedElliottHalberstamConjecture`) bounded-prime-gap results of Maynard (2015) and Polymath8b (2014) on `Finset.IsPrimeAdmissible`, together with their monotone-cardinality and bounded-gap consequences (`246`, `12`, `6`) and unmarked witnesses and sharpness bounds under standard Lean axioms:

- **Explicit narrow admissible tuples (`Nat.polymath8bTuple50`, `{0, 2, 6, 8, 12}`, `{0, 2, 6}`)**: concrete prime-admissible sets of cardinalities `50`, `5`, and `3` with diameters `246`, `12`, and `6`, verified unconditionally from standard Lean axioms.
- **Unmarked sharpness and gap obstructions (standard Lean axioms)**: unconditional lower bound `2 ≤ q - p` for odd primes `3 ≤ p < q` (`Nat.not_prime_gap_le_one`), non-admissibility and `3`-prime failure of `{0, 2, 4}` (`Nat.not_isPrimeAdmissible_zero_two_four`, `Nat.not_prime_clusters_three_zero_two_four`), and failure of `2`-prime clusters for sets of cardinality at most `1` (`Nat.not_prime_clusters_two_of_card_le_one`).
- **Maynard `k = 5` conditional prime clusters (proved from standard Lean axioms)**:
- `Nat.maynard_prime_clusters_five`: `k = 5` prime clusters assuming `ElliottHalberstamConjecture` (Maynard 2015, Theorem 1.3; Polymath8b 2014, Theorem 1.4(ii)), proved unconditionally from standard Lean axioms via `Nat.prime_clusters_five_of_hasPrimeDistributionLevel` at level `40005 / 40006 < 1`, yielding `Nat.maynard_prime_clusters_five_ge` and `Nat.maynard_prime_gap_le_12`.
- **Polymath8b `k = 50` specialization and `k = 3` `megatheorem` pillar with `@[megatheorem_corollary]` consequences**:
- `Nat.polymath8b_prime_clusters_fifty`: unconditional `k = 50` prime clusters (Polymath8b 2014, Theorem 1.4(i)), derived as a `@[megatheorem_corollary]` by specializing `PaperLib.NumberField.exists_prime_norm_pair_of_isIdealAdmissible_card_fifty` to `K = ℚ`, yielding `Nat.polymath8b_prime_gap_le_246`.
- `Nat.polymath8b_prime_clusters_three`: `k = 3` prime clusters assuming `GeneralizedElliottHalberstamConjecture` (Polymath8b 2014, Theorem 1.4(iii)), yielding `Nat.polymath8b_prime_gap_le_6`.

**Megatheorems (literature results taken as axioms)**

- `polymath8b_prime_clusters_three` — Polymath8b `k = 3` Conditional Prime Clusters Theorem [Polymath 2014]

**Main declarations**

- `Nat.polymath8bTuple50`, `Nat.polymath8bTuple50_card`, `Nat.isPrimeAdmissible_polymath8bTuple50`: explicit `50`-element admissible tuple of diameter `246` (`Engelsma` / Polymath8b 2014).
- `Nat.isPrimeAdmissible_five_zero_two_six_eight_twelve`, `Nat.isPrimeAdmissible_three_zero_two_six`: explicit admissible `5`-tuple and `3`-tuple of diameters `12` and `6`.
- `Nat.not_prime_gap_le_one`, `Nat.not_isPrimeAdmissible_zero_two_four`, `Nat.not_prime_clusters_three_zero_two_four`, `Nat.not_prime_clusters_two_of_card_le_one`: unmarked base and hypothesis-sharpness results from standard Lean axioms.
- `Nat.maynard_prime_clusters_five`, `Nat.maynard_prime_clusters_five_ge`, `Nat.maynard_prime_gap_le_12`: Maynard `k = 5` conditional prime clusters and prime gaps `≤ 12` proved from standard Lean axioms.
- `Nat.polymath8b_prime_clusters_fifty`: `@[megatheorem_corollary]` specialization of `PaperLib.NumberField.exists_prime_norm_pair_of_isIdealAdmissible_card_fifty` at `K = ℚ`, with `@[megatheorem_corollary]` consequences `Nat.polymath8b_prime_clusters_fifty_ge` and `Nat.polymath8b_prime_gap_le_246`.
- `Nat.polymath8b_prime_clusters_three`: canonical Polymath8b `k = 3` conditional `megatheorem`, with `@[megatheorem_corollary]` consequences `Nat.polymath8b_prime_clusters_three_ge` and `Nat.polymath8b_prime_gap_le_6`.

**Literature-linked results**

- *theorem, close match* — Admissibility of the 50-tuple of diameter 246 and unconditional/conditional bounded prime gaps at most 246, 12, and 6. (5 declarations; Polymath 2014)
- *theorem, exact match* — Polymath8b unconditional k = 50 prime clusters theorem derived by specializing the general number-field k = 50 prime-norm pairs megatheorem to K = Q. (1 declaration; Polymath 2014)
- *theorem, exact match* — Axiomatized Polymath8b conditional k = 3 prime clusters theorem under the Generalized Elliott-Halberstam conjecture. (1 declaration; Polymath 2014)

**Sources**: [Guy 1981](https://doi.org/10.1007/978-1-4757-1738-9), *Unsolved Problems in Number Theory*; [Polymath 2014](https://doi.org/10.1186/s40687-014-0012-7), *Variants of the Selberg sieve, and bounded intervals containing many primes*


### Mertens Geometric Windows and Cross-Coprime Selberg Error Bounds under Distribution Level

`PaperLib.NumberTheory.BoundedPrimeGaps.PrimeCountingDistribution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BoundedPrimeGaps/PrimeCountingDistribution.lean) · 5 public theorems · 0 definitions · 714 lines

This module develops two analytic number theory ingredients for unweighted progression sieves under standard Lean axioms, avoiding the Prime Number Theorem:

- **Mertens geometric-window prime-counting lower bound (`Nat.exists_primeCounting_geom_window_ge`)**: along $x_m = (200001 / 200000)^m$, infinitely many indices $m \ge M_0$ satisfy $\pi(\lfloor x_{m + 1} \rfloor_+) - \pi(\lfloor x_m \rfloor_+) \ge (99999 / 100000) \cdot (x_m / (200000 \log x_m))$, deduced by telescoping prime reciprocals against `Nat.abs_sum_primesLE_one_div_sub_log_log_le`.
- **Trivial pointwise bound on `Nat.maxPrimeCountingModError` (`Nat.totient_mul_maxPrimeCountingModError_le`)**: $\varphi(q)\, E_\pi(x; q) \le 4 x$ for $1 \le q$, $2 \le x$, and $(q : \mathbb{R}) \le x$, together with concrete evaluations `Nat.maxPrimeCountingModError_three_two` and `Nat.maxPrimeCountingModError_five_two`.
- **Cross-coprime Selberg double-sum error bound (`Nat.exists_sum_selbergSupport_maxPrimeCountingModError_le`)**: combines fiberwise divisor counting, Landau's squarefree moment bound, and Cauchy–Schwarz to bound the cross-coprime $4$-tuple error sum under `Nat.HasPrimeDistributionLevel θ'` ($\theta' \le 1$).

**Main declarations**

- `Nat.exists_primeCounting_geom_window_ge`: Mertens pigeonhole lower bound for prime counts in short geometric windows.
- `Nat.totient_mul_maxPrimeCountingModError_le`: pointwise upper bound $\varphi(q)\, E_\pi(x; q) \le 4 x$.
- `Nat.exists_sum_selbergSupport_maxPrimeCountingModError_le`: cross-coprime $4$-tuple progression error bound under `Nat.HasPrimeDistributionLevel`.
- `Nat.maxPrimeCountingModError_three_two`, `Nat.maxPrimeCountingModError_five_two`: concrete evaluation witnesses $E_\pi(3; 2) = 1$ and $E_\pi(5; 2) = 1$.

**Literature-linked results**

- *theorem, close match* — Mertens geometric-window prime-counting lower bound and cross-coprime Selberg-support modular error bounds. (3 declarations; Maynard 2014)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Maynard 2014](https://doi.org/10.4007/annals.2015.181.1.7), *Small gaps between primes*


### Prime-Producing Tuples and the Tao–Ziegler Prime-Producing Chain Theorem

`PaperLib.NumberTheory.BoundedPrimeGaps.PrimeProducingChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BoundedPrimeGaps/PrimeProducingChain.lean) · 18 public theorems · 1 definitions · 264 lines

This module formalizes *prime-producing tuples* `h : Fin k → ℕ` — finite shift tuples for which infinitely many `n : ℕ` make `n + h i` simultaneously prime for all `i : Fin k` — together with their elementary structural properties, local congruence obstructions, and the **Tao–Ziegler prime-producing chain theorem** (Tao and Ziegler 2023) proved unconditionally under standard Lean axioms:

- **Prime-producing tuples (`Nat.IsPrimeProducingTuple`)**: definition as infinitude of `{n : ℕ | ∀ i : Fin k, Nat.Prime (n + h i)}`, cofinal characterizations (`∀ N, ∃ n > N, ...` and `∀ N, ∃ n ≥ N, ...`), unconditional base cases at `k = 0` and `k = 1` (via Euclid's theorem on the infinitude of primes), functoriality under index reindexing (`h ∘ f`), and invariance under downward and upward constant shift translations (`fun i ↦ h i - c` when `∀ i, c ≤ h i`, and `fun i ↦ h i + c`);
- **Prime-admissibility necessity and sharpness under standard Lean axioms**: every prime-producing tuple has prime-admissible image `(Finset.univ.image h).IsPrimeAdmissible` and constant parity across coordinates (`h i % 2 = h j % 2`), yielding concrete unconditional non-existence results for `![0, 1]` and for `fun i : Fin k ↦ (i : ℕ)` whenever `2 ≤ k`;
- **Tao–Ziegler prime-producing chain (`Nat.tao_ziegler_exists_primeProducing_chain`) and corollaries**: proved under standard Lean axioms by combining the multi-block positive prime-hit density theorem (`Nat.exists_block_sieve_positive_density`) on factorial admissible blocks `Nat.factorialBlock Nat.blockSize` with the weak-* compactness and Bergelson intersectivity extraction theorem (`Nat.exists_strictMono_infinite_primes_of_block_density`), yielding a strictly increasing sequence `h : ℕ → ℕ` whose every initial `k`-tuple is prime-producing, tail-shifted chains with `m ≤ h 0`, normalized chains with `h 0 = 0`, strictly increasing prime-producing `k`-tuples for every `k : ℕ`, and `k`-element prime-admissible finite subsets `H ⊆ ℕ` realizing simultaneous primality of `n + H` infinitely often.

**Main declarations**

- `Nat.IsPrimeProducingTuple`, `Nat.isPrimeProducingTuple_def`, `Nat.isPrimeProducingTuple_iff`, `Nat.isPrimeProducingTuple_iff_forall_exists_gt`, `Nat.isPrimeProducingTuple_iff_forall_exists_ge`: prime-producing tuples and cofinal characterizations.
- `Nat.isPrimeProducingTuple_empty`, `Nat.isPrimeProducingTuple_singleton`, `Nat.IsPrimeProducingTuple.comp`, `Nat.IsPrimeProducingTuple.sub_const`, `Nat.IsPrimeProducingTuple.add_const`: unconditional `k = 0, 1` base cases, reindexing closure, and additive/subtractive shift invariance under standard Lean axioms.
- `Nat.IsPrimeProducingTuple.isPrimeAdmissible_image`, `Nat.IsPrimeProducingTuple.mod_two_eq`, `Nat.not_isPrimeProducingTuple_zero_one`, `Nat.not_isPrimeProducingTuple_val_of_two_le`: necessity of `Finset.IsPrimeAdmissible`, parity constancy, and sharpness counterexamples under standard Lean axioms.
- `Nat.tao_ziegler_exists_primeProducing_chain`: Tao–Ziegler prime-producing chain theorem, proved unconditionally under standard Lean axioms.
- `Nat.exists_primeProducing_chain_ge`, `Nat.exists_primeProducing_chain_zero_eq_zero`, `Nat.exists_isPrimeProducingTuple_strictMono`, `Nat.exists_finset_isPrimeAdmissible_infinite_forall_prime`: normalized chains and finite prime-producing tuple/set corollaries.

**Literature-linked results**

- *theorem, close match* — Unconditional proof of the Tao-Ziegler infinite chain of strictly increasing prime-producing tuples. (4 declarations; Tao & Ziegler 2023)

**Sources**: [Guy 1981](https://doi.org/10.1007/978-1-4757-1738-9), *Unsolved Problems in Number Theory*; [Tao & Ziegler 2023](https://doi.org/10.1007/s11854-023-0323-y), *Infinite partial sumsets in the primes*


### Factorial Admissible Blocks and Probability Compactness for Prime-Producing Chains

`PaperLib.NumberTheory.BoundedPrimeGaps.PrimeProducingCompactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BoundedPrimeGaps/PrimeProducingCompactness.lean) · 10 public theorems · 6 definitions · 439 lines

This module develops two general ingredients for assembling strictly increasing infinite chains of prime-producing tuples from uniform positive-density block estimates under standard Lean axioms:

- **Factorial admissible sets and disjoint monotone blocks (`Nat.factorialShift`, `Nat.factorialBlock`)**: the shifted factorial map `n ↦ (n + 2)!` is strictly increasing and maps every finite set `s : Finset ℕ` to a prime-admissible finite set `(s.image factorialShift).IsPrimeAdmissible`, inducing an infinite sequence of disjoint strictly ordered prime-admissible blocks of arbitrary prescribed sizes `k : ℕ → ℕ`;
- **Weak-* probability compactness + Bergelson intersectivity (`Nat.exists_strictMono_infinite_primes_of_block_density`)**: given any strictly increasing block sequence `H : ℕ → Finset ℕ` of nonempty sets and positive density lower bound `c₀ > 0` satisfied on finitely many blocks `j < M` for arbitrarily large shift thresholds `M`, weak-* compactness on `ProbabilityMeasure (ℕ → Bool)` (`CompactSpace`), Bergelson's intersectivity lemma (`MeasureTheory.bergelson'`), and Cantor's intersection theorem yield a strictly increasing infinite sequence `h : ℕ → ℕ` whose every finite initial segment `Fin r → ℕ` is simultaneously shifted into primes infinitely often.

**Main declarations**

- `Nat.factorialShift`, `Nat.factorialShift_def`, `Nat.factorialShift_strictMono`, `Nat.isPrimeAdmissible_image_factorialShift`: factorial shift map, strict monotonicity, and universal prime-admissibility of finite images.
- `Nat.factorialBlockStart`, `Nat.factorialBlockStart_zero`, `Nat.factorialBlockStart_succ`, `Nat.factorialBlock`, `Nat.factorialBlock_def`, `Nat.card_factorialBlock`, `Nat.factorialBlock_lt_of_lt`, `Nat.isPrimeAdmissible_biUnion_factorialBlock`: disjoint strictly ordered prime-admissible blocks of prescribed lengths.
- `Nat.exists_strictMono_infinite_primes_of_block_density`: extraction of an infinite strictly increasing prime-producing chain from uniform positive block density.

**Literature-linked results**

- *theorem, close match* — Prime admissibility of factorial blocks and probabilistic compactness extraction of an infinite strictly increasing prime-producing chain. (3 declarations; Tao & Ziegler 2023)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Tao & Ziegler 2023](https://doi.org/10.1007/s11854-023-0323-y), *Infinite partial sumsets in the primes*


