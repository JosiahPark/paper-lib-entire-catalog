# Algorithmic Randomness

Area `PaperLib.Computability.AlgorithmicRandomness` of DeepMind's PaperLib: 40 modules, 1,720 public theorems, 372 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlgorithmicNumberTheory/FactoringReductions` | 26 | Roots and Prime-Order Elements in `(ZMod p)ˣ` and Factoring Reductions |
| `BaseForRandomness` | 4 | Bases for Martin-Löf Randomness and the Hirschfeldt–Nies–Stephan Theorem |
| `Basic` | 75 | Cantor Space, Word Cylinders, Fair-Coin Measure, and Martin-Löf Randomness |
| `BernoulliMeasure` | 29 | Computable Bernoulli Measures on Cantor Space and Subsequence Invariance |
| `BillingsleyDimension` | 81 | Effective Sequence Classes, Computable and Bernoulli Measures, and Billingsley Dimension |
| `BorelNormality` | 14 | Borel Normality of Martin-Löf Random Sequences |
| `ComputableMeasure` | 51 | Computable Probability Measures and Measure-Relative Algorithmic Randomness |
| `ComputableMetric` | 45 | Computable Metric Spaces, Effective Regular Structures, and Euclidean Examples |
| `CylinderMartingale` | 34 | Conditional Cylinder-Density Martingales and Ville–Martin-Löf Equivalence |
| `EffectiveSpace` | 48 | Effective Regular Second-Countable Spaces and Effectively Open Sets |
| `EffectiveStrongLaw` | 35 | Effective Strong Law of Large Numbers and De Finetti Credence Bridge |
| `Guessability` | 45 | Guessability, Computable Trees Avoiding Martin-Löf Tests, and Structure Oracles |
| `KTrivial` | 30 | K-Triviality and Lowness for Martin-Löf Randomness |
| `KTrivialLowness` | 11 | C.e. K-Trivial Bounding and Universal Oracle Covering of K-Trivial Sequences |
| `KjosHanssenCover` | 4 | Kjos-Hanssen's Universal-Oracle-Cover Characterization of Lowness |
| `KolmogorovLoveland` | 27 | Kolmogorov–Loveland Randomness |
| `KolmogorovLovelandSplitting` | 19 | The Kolmogorov–Loveland Splitting Theorem |
| `KraftChaitin` | 55 | Dyadic Prefix-Tree Block Allocation and the Kraft–Chaitin Machine Construction Theorem |
| `KuceraGacs` | 1 | The Kučera–Gács Theorem |
| `KurtzRandom` | 46 | Computably Enumerable Open Sets, Effective $\Pi^0_1$ Classes, and Kurtz Randomness |
| `LayerwiseComputable` | 28 | Layerwise Computable Functions and Effective Pushforward Preservation |
| `MeasureRandomness` | 28 | Measure-Relative Martin-Löf Randomness, Bernoulli Strong Law, and Exchangeable Sequences |
| `NiesBounding` | 0 | Nies's C.e. Low-for-Martin-Löf-Random Bounding Theorem |
| `OracleTest` | 98 | Relativized Oracle C.e. Open Sets and Universal Oracle Martin-Löf Tests |
| `RealRandomness` | 51 | Real-Number Martin-Löf Randomness and the Binary Expansion Bridge |
| `Relativized/Basic` | 116 | Relativized Martin-Löf Randomness, Bi-Immunity, and Pullback Invariance |
| `Relativized/EffectiveDimension` | 46 | Relativized and Unrelativized Effective Hausdorff and Packing Dimensions |
| `Relativized/KolmogorovLoveland` | 65 | Kolmogorov–Loveland Randomness and Inclusion in Computable Randomness |
| `Relativized/KolmogorovLovelandInvariance` | 6 | Bijection, Shift Invariance, and the Open van Lambalgen Question for KL Randomness |
| `Relativized/KolmogorovLovelandJoin` | 11 | Right-Shift, Generalized-Join Equivalence, and Join Theorem for Kolmogorov–Loveland Randomness |
| `Relativized/SGale` | 74 | Relativized Left-C.E. Functions, $s$-Gales, and Domination |
| `Relativized/VanLambalgen` | 56 | Parity Joins, Generalized Joins, and van Lambalgen's Theorem |
| `Schnorr` | 57 | Schnorr–Levin Theorem, Chaitin's Divergence Theorem, and Plain-Complexity Oscillation |
| `SchnorrRandom` | 61 | Schnorr Randomness and Total Solovay Tests |
| `Semimeasure` | 83 | Binary Stream Operations, Cylinder Scaling, and Semimeasures |
| `Supermartingale` | 65 | Bottom-Up Supermartingale Envelopes and Levin's Optimal Left-C.E. Supermartingale |
| `TreeMartingale` | 76 | Left-C.E. Functions, Tree Supermartingales, and Ville's Prefix-Free Inequalities |
| `UniversalSemimeasure` | 33 | Continuous Semimeasures, Computable Measures, and Levin's Universal Semimeasure |
| `UniversalTest` | 45 | Universal Martin-Löf Test and Solovay's Characterization of Randomness |
| `WeakGenericity` | 41 | Weak $n$-Genericity and Computable Stage Approximations of Prefix-Free Complexity |

### Roots and Prime-Order Elements in `(ZMod p)ˣ` and Factoring Reductions

`PaperLib.Computability.AlgorithmicRandomness.AlgorithmicNumberTheory.FactoringReductions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/AlgorithmicNumberTheory/FactoringReductions.lean) · 26 public theorems · 6 definitions · 1,008 lines

Flags: 2 formalization caveats

This module formalizes four algorithmic number-theoretic results on multiplicative groups modulo primes and composites:

1. **`q`-th powers and `q`-th roots in `(ZMod p)ˣ`** (`Computability.isQthPower_zmodUnits_iff`, `Computability.qthRootZModUnits`, `Computability.qthRootZModUnits_pow`): Euler's criterion for `q`-th powers modulo a prime `p` (`q ∣ p - 1`) and deterministic `q`-th root extraction by modular exponentiation whenever `Nat.Coprime q ((p - 1) / q)` (in particular when `q` is prime and `q ^ 2 ∤ p - 1`).
2. **Prime-order elements in `(ZMod p)ˣ` and `(ZMod n)ˣ`** (`Computability.orderOf_pow_div_eq_prime_iff`, `Computability.card_units_orderOf_pow_div_eq_prime`, `Computability.exists_orderOf_eq_prime_of_dvd_totient`): raising a uniform unit of `(ZMod p)ˣ` to `(p - 1) / q` yields an element of exact prime order `q` with exact density `(q - 1) / q`, and any prime `q ∣ φ(n)` is realized as an exact unit order in `(ZMod n)ˣ`.
3. **Black-box square-root oracle factoring reduction (Rabin)** (`Computability.nontrivial_sqrt_splits`, `Computability.card_sqrtOracleSplits_ge_half`, `Computability.sqrtOracle_factoring_amplified`): for every odd composite non-prime-power `n = p ^ e * b` (`p` odd prime, `e ≥ 1`, `b > 1` odd, `Nat.Coprime (p ^ e) b`) and every square-root oracle `A` on `(ZMod n)ˣ`, a CRT sign-flip involution shows that at least half of all units `r ∈ (ZMod n)ˣ` yield a nontrivial factor `gcd(r - A(r^2), n)` of `n`, amplifying to success probability at least `1 - 2 ^ (-t)` over `t` trials (`≥ 999 / 1000` for `t = 10`).
4. **Safe-prime discrete-log relation and even exponent-multiple factoring reductions** (`Computability.safePrime_dlog_relation_splits_or_multiple`, `Computability.card_splitsBySquaringChain_ge_half`, `Computability.rsa_even_exponent_amplified`): any discrete-log relation `α ^ M = 1` on a nontrivial quadratic residue modulo a safe-prime semiprime `n = p * q` either directly splits `n` via `gcd(α - 1, n)` or yields an even multiple `2 * M` of `lcm(p - 1, q - 1)`; and for any distinct odd primes `p, q` and any even multiple `E = 2 ^ s * u` (`s ≥ 1`, `Odd u`) of `p - 1` and `q - 1`, the Miller–Rabin squaring chain splits `n = p * q` for at least half of all units `r ∈ (ZMod n)ˣ`, amplifying to probability at least `1 - 2 ^ (-t)` over `t` trials.

**Main declarations**

- `Computability.isQthPower_zmodUnits_iff`, `Computability.qthRootZModUnits`, `Computability.qthRootZModUnits_pow`, `Computability.qthRootZModUnits_pow_of_prime`.
- `Computability.orderOf_pow_div_eq_prime_iff`, `Computability.card_units_pow_div_eq_one`, `Computability.card_units_orderOf_pow_div_eq_prime`, `Computability.exists_orderOf_eq_prime_of_dvd_totient`.
- `Computability.IsNontrivialFactor`, `Computability.IsSqrtOracle`, `Computability.SqrtOracleSplits`, `Computability.nontrivial_sqrt_splits`, `Computability.card_sqrtOracleSplits_ge_half`, `Computability.sqrtOracle_factoring_amplified`.
- `Computability.SplitsBySquaringChain`, `Computability.safePrime_dlog_relation_splits_or_multiple`, `Computability.card_splitsBySquaringChain_ge_half`, `Computability.rsa_even_exponent_amplified`.
- `Computability.exists_factoring_reduction_witness`.

**Sources**: [Shoup 2008](https://doi.org/10.1017/cbo9780511814549), *A Computational Introduction to Number Theory and Algebra*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Miller 1976](https://doi.org/10.1016/s0022-0000(76)80043-8), *Riemann's hypothesis and tests for primality*; [Rabin 1980](https://doi.org/10.1016/0022-314x(80)90084-0), *Probabilistic algorithm for testing primality*


### Bases for Martin-Löf Randomness and the Hirschfeldt–Nies–Stephan Theorem

`PaperLib.Computability.AlgorithmicRandomness.BaseForRandomness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/BaseForRandomness.lean) · 4 public theorems · 13 definitions · 1,482 lines

This module defines bases for Martin-Löf randomness (`PaperLib.Computability.IsBaseForMartinLofRandom`) and proves the **Hirschfeldt–Nies–Stephan Hungry-Sets Theorem** (2007, Theorem 3.2): every base for Martin-Löf randomness is K-trivial. Combining this with the Kučera–Gács theorem (`PaperLib.Computability.exists_isMartinLofRandom_turingReducible`) yields the standard-Lean-axioms proof that every sequence low for Martin-Löf randomness is a base for Martin-Löf randomness and therefore K-trivial.

**Main declarations**

- `PaperLib.Computability.IsBaseForMartinLofRandom`, `PaperLib.Computability.isBaseForMartinLofRandom_iff`: bases for Martin-Löf randomness on `ℕ → Bool`.
- `PaperLib.Computability.isKTrivial_of_isBaseForMartinLofRandom`: the Hirschfeldt–Nies–Stephan hungry-sets theorem (every base for Martin-Löf randomness is K-trivial).
- `PaperLib.Computability.isBaseForMartinLofRandom_of_isLowForMartinLofRandom`, `PaperLib.Computability.isKTrivial_of_isLowForMartinLofRandom`: every sequence low for Martin-Löf randomness is a base for Martin-Löf randomness and hence K-trivial.

**Sources**: [Hirschfeldt, Nies & Stephan 2007](https://doi.org/10.1112/jlms/jdm020), *Using random sets as oracles*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*


### Cantor Space, Word Cylinders, Fair-Coin Measure, and Martin-Löf Randomness

`PaperLib.Computability.AlgorithmicRandomness.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/Basic.lean) · 75 public theorems · 9 definitions · 727 lines

This module develops the topological, measure-theoretic, and effective cylinder foundations on infinite sequence spaces `ℕ → α` and binary Cantor space `ℕ → Bool` underlying algorithmic randomness, building directly on `PiNat.prependWord` and `PiNat.wordCylinder` from `TauCeti.Topology.Instances.CantorSpace` and `Computability.prefixWord` from `PaperLib.Computability.ComputableAnalysis.WordMachine`:

- Additional initial-segment and word-cylinder lemmas (`Computability.take_prefixWord`, `Computability.prefixWord_eq_iff`, `Computability.prefixWord_prependWord`, `Computability.mem_wordCylinder_iff_prefixWord`, `Computability.mem_wordCylinder_iff_isPrefix`, `Computability.wordCylinder_append_singleton`, `Computability.wordCylinder_inj`, `Computability.wordCylinder_eq_union_children`, `Computability.disjoint_wordCylinder_children`, `Computability.isCompact_wordCylinder`, `Computability.exists_prefixWord_wordCylinder_subset`) and prefix-minimal cores `Computability.minimalPrefixes`.
- Primitive-recursive fixed-length decompositions `Computability.coveredWordsOfLength` and `Computability.cylinderDiffList` for finite binary cylinder unions and relative complements.
- Fair Bernoulli bit measure `Computability.fairCoinBitMeasure`, Cantor product measure `Computability.fairCoinMeasure`, cylinder and prefix-free union formulas, and the primitive-recursive dyadic bound test `Computability.finCylinderMeasureLeTwoPowInv`.
- Uniformly c.e. open sequences `Computability.IsUniformCEOpenSeq`, Martin-Löf tests `Computability.IsMartinLofTest`, and Martin-Löf randomness `Computability.IsMartinLofRandom`, with countability of tests, non-randomness of computable sequences, full measure, and witnesses.

**Main declarations**

- `Computability.minimalPrefixes`, `Computability.coveredWordsOfLength`, `Computability.cylinderDiffList`: minimal prefix-free cores over an arbitrary alphabet `α` and primitive-recursive fixed-length decompositions of finite binary cylinder unions and cylinder-minus-union differences.
- `Computability.fairCoinBitMeasure`, `Computability.fairCoinMeasure`, `Computability.finCylinderMeasureLeTwoPowInv`: fair-coin Bernoulli and Cantor product measures, exact cylinder and prefix-free union formulas, and primitive-recursive dyadic measure comparison.
- `Computability.IsUniformCEOpenSeq`, `Computability.IsMartinLofTest`, `Computability.IsMartinLofRandom`, `Computability.fairCoinMeasure_isMartinLofRandom`, `Computability.ae_isMartinLofRandom`: Martin-Löf tests, Martin-Löf randomness, and full fair-coin measure of random sequences.

**Sources**: [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Zvonkin & Levin 1970](https://doi.org/10.1070/rm1970v025n06abeh001269), *The complexity of finite objects and the development of the concepts of information and randomness by means of the theory of algorithms*; [Schnorr 1971](https://doi.org/10.1007/bfb0112458), *Zufälligkeit und Wahrscheinlichkeit*


### Computable Bernoulli Measures on Cantor Space and Subsequence Invariance

`PaperLib.Computability.AlgorithmicRandomness.BernoulliMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/BernoulliMeasure.lean) · 29 public theorems · 8 definitions · 970 lines

This module develops computable Bernoulli measures on `Bool` and Cantor space `ℕ → Bool`, connects `IsMeasureMLRandom fairCoinMeasure` to `IsMartinLofRandom`, and proves effective `\Sigma^0_1` coordinate-pullback closure and computable injective subsequence invariance for Bernoulli and fair-coin Martin-Löf randomness, following Martin-Löf (1966), Grubba--Schröder--Weihrauch (2007), and Hoyrup--Rojas (2009).

**Main declarations**

- `Computability.bernoulliProductMeasure`, `Computability.bernoulliProductMeasure_wordCylinder`, `Computability.bernoulliProductMeasure_half_eq_fairCoinMeasure`.
- `Computability.isComputableProbabilityMeasure_bernoulliMeasure_iff`, `Computability.isComputableProbabilityMeasure_bernoulliProductMeasure_iff`, `Computability.isComputableProbabilityMeasure_fairCoinMeasure`, `Computability.isMeasureMLTest_fairCoinMeasure_iff`, `Computability.isMeasureMLRandom_fairCoinMeasure_iff`.
- `Computability.isUniformSigma01_preimage_comp_of_computable`, `Computability.isSigma01_preimage_comp_of_computable`, `Computability.bernoulliProductMeasure_map_comp_of_injective`, `Computability.isMeasureMLTest_preimage_comp_of_computable_injective`, `Computability.IsMeasureMLRandom.comp_of_computable_injective`, `Computability.IsMeasureMLRandom.comp_of_computable_strictMono`, `Computability.IsMartinLofRandom.comp_of_computable_injective`, `Computability.IsMartinLofRandom.comp_of_computable_strictMono`.

**Sources**: [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Hoyrup & Rojas 2009](https://doi.org/10.1016/j.ic.2008.12.009), *Computability of probability measures and Martin-Löf randomness over metric spaces*; [Church 1940](https://doi.org/10.1090/s0002-9904-1940-07154-x), *On the concept of a random sequence*


### Effective Sequence Classes, Computable and Bernoulli Measures, and Billingsley Dimension

`PaperLib.Computability.AlgorithmicRandomness.BillingsleyDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/BillingsleyDimension.lean) · 81 public theorems · 18 definitions · 1,479 lines

Flags: 4 formalization caveats

This module develops the topological, measure-theoretic, and Kolmogorov-complexity theory of effective Hausdorff, strong (packing), and Billingsley dimensions on symbolic sequence spaces `ℕ → α` and finite-alphabet Cantor spaces `ℕ → Fin m`:

- Downward-closed prefix trees `PaperLib.Computability.IsPrefixWordTree` and closed path spaces `PaperLib.Computability.treePaths`, König's compactness dichotomy over finite alphabets, effectively open ($\Sigma^0_1$) and effectively closed ($\Pi^0_1$) sequence classes (`PaperLib.Computability.IsEffectivelyOpenSeqSet`, `PaperLib.Computability.IsEffectivelyClosedSeqSet`), the computable-tree characterization of $\Pi^0_1$ classes and König sharpness for `∅`, and total Turing functionals `PaperLib.Computability.IsTotalTuringFunctional` via `Computability.evalWordMachine`.
- Multiplicative Bernoulli sequence measures `PaperLib.Computability.IsBernoulliSeqMeasure`, infinite product realizations `PaperLib.Computability.bernoulliSeqMeasure` from `PMF α` with finite discrete uniqueness, computable sequence probability measures `PaperLib.Computability.IsComputableSeqMeasure`, and the uniform Bernoulli measure `PaperLib.Computability.uniformFinSeqMeasure` on `ℕ → Fin m`.
- Quotient perturbation invariance (`PaperLib.Computability.liminf_div_eq_of_abs_sub_le`, `PaperLib.Computability.limsup_div_eq_of_abs_sub_le`), Mayordomo's effective Hausdorff and strong dimensions (`PaperLib.Computability.effectiveDim`, `PaperLib.Computability.effectiveStrongDim`) and Lutz–Mayordomo effective Billingsley dimensions (`PaperLib.Computability.billingsleyDim`, `PaperLib.Computability.billingsleyStrongDim`) with `ℝ≥0∞` companions, filter boundedness and `toReal` bridges, universal bounds $0 \le \dim(x) \le \mathrm{Dim}(x) \le 1$ ($m \ge 2$), coincidence for `uniformFinSeqMeasure`, dimension `0` of computable sequences, and dimension `1` of Martin-Löf random binary sequences.

**Main declarations**

- `PaperLib.Computability.IsPrefixWordTree`, `PaperLib.Computability.treePaths`, `PaperLib.Computability.IsEffectivelyOpenSeqSet`, `PaperLib.Computability.IsEffectivelyClosedSeqSet`, `PaperLib.Computability.isEffectivelyClosedSeqSet_iff_exists_computable_tree`, `PaperLib.Computability.IsTotalTuringFunctional`: prefix trees, $\Sigma^0_1$/$\Pi^0_1$ classes, computable tree representations, König sharpness, and total Turing functionals.
- `PaperLib.Computability.IsBernoulliSeqMeasure`, `PaperLib.Computability.bernoulliSeqMeasure`, `PaperLib.Computability.IsComputableSeqMeasure`, `PaperLib.Computability.uniformFinSeqMeasure`: Bernoulli and computable probability measures on sequence spaces.
- `PaperLib.Computability.liminf_div_eq_of_abs_sub_le`, `PaperLib.Computability.limsup_div_eq_of_abs_sub_le`, `PaperLib.Computability.effectiveDim`, `PaperLib.Computability.effectiveStrongDim`, `PaperLib.Computability.effectiveDimENNReal`, `PaperLib.Computability.effectiveStrongDimENNReal`, `PaperLib.Computability.billingsleyDim`, `PaperLib.Computability.billingsleyStrongDim`, `PaperLib.Computability.billingsleyDimENNReal`, `PaperLib.Computability.billingsleyStrongDimENNReal`: effective and Billingsley Hausdorff and strong dimensions in `ℝ` and `ℝ≥0∞`, boundedness and `toReal` bridges, unit-interval bounds, uniform-measure coincidence, and computable/random extremal witnesses.

**Literature-linked results**

- *theorem, exact match* — Kőnig's lemma for finite-alphabet prefix trees, tree representation of Π⁰₁ classes, and continuity/preimage preservation of total Turing functionals. (5 declarations; Downey & Hirschfeldt 2010; Nies 2009)
- *theorem, exact match* — Reduction of Billingsley dimension under the uniform measure to standard effective dimension, basic inequalities 0 ≤ dim(x) ≤ Dim(x) ≤ 1, dimension 0 for computable sequences, and dimension 1 for Martin-Löf random sequences. (9 declarations; Lutz 2003; Mayordomo 2002; Downey & Hirschfeldt 2010; Nies 2009)

**Sources**: [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Lutz 2003](https://doi.org/10.1016/s0890-5401(03)00187-1), *The dimensions of individual strings and sequences*; [Mayordomo 2002](https://doi.org/10.1016/s0020-0190(02)00343-5), *A Kolmogorov complexity characterization of constructive Hausdorff dimension*; [Billingsley 1960](https://doi.org/10.1215/ijm/1255455863), *Hausdorff dimension in probability theory*; Weihrauch 2000, *Computable Analysis: An Introduction*


### Borel Normality of Martin-Löf Random Sequences

`PaperLib.Computability.AlgorithmicRandomness.BorelNormality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/BorelNormality.lean) · 14 public theorems · 9 definitions · 815 lines

This module defines finite-word occurrence counts `Computability.wordOccurCount` on binary words and base-`2` Borel normality `Computability.IsBorelNormal` on binary Cantor space `ℕ → Bool`, and proves under standard Lean axioms that every Martin-Löf random (equivalently prefix-complexity random) binary sequence is Borel normal (`Computability.IsMartinLofRandom.isBorelNormal`).

**Main declarations**

- `Computability.wordOccurCount`: count of starting positions of a finite binary word `w` inside a finite binary string `s`, with bounds, concatenation inequalities, prefix monotonicity, and primitive recursiveness (`Computability.primrec₂_wordOccurCount`).
- `Computability.IsBorelNormal`: base-`2` Borel normality of `X : ℕ → Bool`, requiring asymptotic frequency `2⁻¹ ^ w.length` for every nonempty binary word `w`.
- `Computability.IsMartinLofRandom.isBorelNormal`, `Computability.IsPrefixComplexRandom.isBorelNormal`: every Martin-Löf random (equivalently prefix-complexity random) binary sequence is Borel normal.
- `Computability.ae_isBorelNormal`, `Computability.exists_isBorelNormal`, `Computability.not_isBorelNormal_const`: fair-coin almost-sure Borel normality (Borel's normal number theorem on Cantor space), existence, and non-normality of constant sequences.

**Sources**: [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Li & Vitányi 2019](https://doi.org/10.1007/978-3-030-11298-1), *An Introduction to Kolmogorov Complexity and Its Applications*; [Borel 1909](https://doi.org/10.1007/bf03019651), *Les probabilités dénombrables et leurs applications arithmétiques*; [Calude 1993](https://openalex.org/W1534785633), *Borel Normality and Algorithmic Randomness*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*


### Computable Probability Measures and Measure-Relative Algorithmic Randomness

`PaperLib.Computability.AlgorithmicRandomness.ComputableMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/ComputableMeasure.lean) · 51 public theorems · 9 definitions · 934 lines

This module develops computable probability measures on `EffectiveRegularSpace X`, measure-relative Martin-Löf tests and randomness (`MLR^μ`), universal `μ`-Martin-Löf tests via stage-trimmed `\Sigma^0_1` enumerations, and monotone closed randomness layers, following Martin-Löf (1966), Grubba--Schröder--Weihrauch (2007), and Hoyrup--Rojas (2009).

**Main declarations**

- `Computability.IsComputableProbabilityMeasure`, `Computability.IsComputableProbabilityMeasure.rePred_lt_measure_of_isUniformSigma01`, `Computability.IsComputableProbabilityMeasure.isLeftComputableReal_measure_of_isSigma01`, `Computability.IsComputableProbabilityMeasure.rePred_measure_biUnion_closedApprox_lt`.
- `Computability.IsMeasureMLTest`, `Computability.IsMeasureMLRandom`, `Computability.countable_isMeasureMLTest`, `Computability.measure_not_isMeasureMLRandom_eq_zero`, `Computability.measure_isMeasureMLRandom_eq_one`, `Computability.exists_isMeasureMLRandom`.
- `Computability.trimmedSigma01`, `Computability.universalMeasureMLTest`, `Computability.randomnessLayer`, `Computability.isMeasureMLTest_universalMeasureMLTest`, `Computability.computable_shift_subset_universalMeasureMLTest`, `Computability.isMeasureMLRandom_iff_not_mem_universalMeasureMLTest`, `Computability.iUnion_randomnessLayer_eq`.

**Sources**: Weihrauch 2000, *Computable Analysis: An Introduction*; [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Hoyrup & Rojas 2009](https://doi.org/10.1016/j.ic.2008.12.009), *Computability of probability measures and Martin-Löf randomness over metric spaces*


### Computable Metric Spaces, Effective Regular Structures, and Euclidean Examples

`PaperLib.Computability.AlgorithmicRandomness.ComputableMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/ComputableMetric.lean) · 45 public theorems · 12 definitions · 1,196 lines

This module develops computable metric spaces and connects them to effective regular second-countable spaces in `Computability`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- The typeclass `Computability.ComputableMetricSpace` equipping a metric space `(X, d)` with a dense sequence `denseSeq : ℕ → X` and computable rational distance approximations within `2 ^ (-(m : ℤ))`, together with computable metric points `Computability.IsComputableMetricPoint` and recursive enumerability of strict rational distance cuts on `denseSeq`.
- The canonical induced effective regular space structure `Computability.ComputableMetricSpace.toEffectiveRegularSpace` generated by finite intersections of rational-radius open balls centered at `denseSeq`, together with shrinking uniformly `\Sigma^0_1` neighborhood bases at computable metric points.
- Canonical `ComputableMetricSpace` and `EffectiveRegularSpace` instances on `ℝ` and `EuclideanSpace ℝ (Fin d)`, equivalence between `IsComputableMetricPoint` and `cauchyRepReal.IsComputablePoint` on `ℝ`, uniform `\Sigma^0_1` rational intervals, rays, and coordinate half-spaces, and positive/negative computability witnesses.

**Main definitions**

- `Computability.ComputableMetricSpace`: typeclass equipping a `MetricSpace` with a dense sequence and computable `2 ^ (-(m : ℤ))`-accurate rational distance approximations.
- `Computability.IsComputableMetricPoint`: predicate characterizing points effectively approximated at rate `2 ^ (-(m : ℤ))` by a computable sequence of dense-sequence indices.
- `Computability.metricBallRadius`, `Computability.singleMetricBallCode`: positive rational ball radii `((n : ℝ) + 1) / ((d : ℝ) + 1)` and basis codes for single metric balls.
- `Computability.ComputableMetricSpace.toEffectiveRegularSpace`: canonical `EffectiveRegularSpace` structure on any `ComputableMetricSpace`, built from finite intersections of metric balls.
- `Computability.instComputableMetricSpaceReal`, `Computability.instEffectiveRegularSpaceReal`: canonical computable metric and effective regular structures on `ℝ`.
- `Computability.instComputableMetricSpaceEuclideanSpace`, `Computability.instEffectiveRegularSpaceEuclideanSpace`: canonical computable metric and effective regular structures on `EuclideanSpace ℝ (Fin d)`.

**Main results**

- `Computability.isComputablePoint_dist_denseSeq`, `Computability.rePred_dist_denseSeq_gt`, `Computability.rePred_dist_denseSeq_lt`, `Computability.isComputableMetricPoint_denseSeq`, `Computability.exists_isComputableMetricPoint`: computability of dense-sequence distances, recursively enumerable distance cuts, and computability of dense points.
- `Computability.exists_uniformSigma01_shrinking_iInter_singleton_of_isComputableMetricPoint`: antitone uniformly `\Sigma^0_1` shrinking neighborhood bases converging to `{x}` at any computable metric point `x`.
- `Computability.isComputableMetricPoint_real_iff`, `Computability.isUniformSigma01_real_Ioo_rat`, `Computability.isUniformSigma01_real_Ioi_rat`, `Computability.isUniformSigma01_real_Iio_rat`, `Computability.isSigma01_real_Ioi_of_isRightComputableReal`, `Computability.isSigma01_real_Iio_of_isLeftComputableReal`, `Computability.isSigma01_real_Ioo_of_isComputablePoint`: Cauchy-computability equivalence and `\Sigma^0_1` intervals and rays on `ℝ`.
- `Computability.isUniformSigma01_euclideanSpace_coord_gt_rat`, `Computability.isUniformSigma01_euclideanSpace_coord_lt_rat`, `Computability.isSigma01_euclideanSpace_coord_gt_rat`, `Computability.isSigma01_euclideanSpace_coord_lt_rat`: uniform `\Sigma^0_1` rational coordinate half-spaces on `EuclideanSpace ℝ (Fin d)`.
- `Computability.exists_isComputableMetricPoint_euclideanSpace`, `Computability.exists_not_isComputableMetricPoint_real`, `Computability.exists_not_isComputableMetricPoint_euclideanSpace`: positive and negative computable metric point witnesses on `ℝ` and `EuclideanSpace ℝ (Fin d)`.

**Sources**: Weihrauch 2000, *Computable Analysis: An Introduction*; [Weihrauch 1993](https://doi.org/10.1016/0304-3975(93)90001-a), *Computability on computable metric spaces*; [Hoyrup & Rojas 2009](https://doi.org/10.1016/j.ic.2008.12.009), *Computability of probability measures and Martin-Löf randomness over metric spaces*


### Conditional Cylinder-Density Martingales and Ville–Martin-Löf Equivalence

`PaperLib.Computability.AlgorithmicRandomness.CylinderMartingale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/CylinderMartingale.lean) · 34 public theorems · 6 definitions · 606 lines

Flags: 1 formalization caveat

This module develops conditional cylinder-density martingales, series test martingales for Solovay and Martin-Löf tests, Ville's dyadic capital-threshold test, and the three-way Ville–Martin-Löf martingale characterization of algorithmic randomness on binary Cantor space `ℕ → Bool`:

- **Conditional cylinder-density martingales**: `Computability.cylinderDensity U σ` measures the conditional fair-coin density `2 ^ σ.length * (fairCoinMeasure (U ∩ PiNat.wordCylinder σ)).toReal` on `[0, 1]`, equals `1` eventually along `prefixWord X` for open neighborhoods `U` of `X`, forms a tree martingale for measurable `U`, and is uniformly left-c.e. on `ℕ × List Bool` whenever `V` is a uniformly c.e. open sequence (`Computability.IsUniformCEOpenSeq.isLeftCE_cylinderDensity`).
- **Series test martingales**: `Computability.testMartingale V` sums `cylinderDensity (V m)` across levels `m : ℕ`; for every Solovay test (and hence every Martin-Löf test), it is a left-c.e. martingale (`Computability.isCEMartingale_testMartingale_of_isSolovayTest`, with root bound `testMartingale V [] ≤ 2` for Martin-Löf tests) succeeding on every infinitely-often captured sequence (`Computability.succeedsOn_testMartingale_of_capturesSolovay`).
- **Ville threshold test and randomness equivalence**: `Computability.villeThresholdTest` converts any left-c.e. supermartingale `d` with `d [] ≤ 2 ^ k` into a Martin-Löf test capturing every sequence on which `d` succeeds, yielding the three-way equivalence `Computability.ville_martin_lof_tfae` between Martin-Löf randomness, non-success of left-c.e. supermartingales, and non-success of left-c.e. martingales.

**Main declarations**

- `Computability.cylinderDensity`, `Computability.cylinderDensity_le_one`, `Computability.eventually_cylinderDensity_prefixWord_eq_one_of_isOpen`, `Computability.isMartingale_cylinderDensity`, `Computability.IsUniformCEOpenSeq.isLeftCE_cylinderDensity`, `Computability.isCEMartingale_cylinderDensity`.
- `Computability.testMartingale`, `Computability.IsSolovayTest.summable_cylinderDensity`, `Computability.isCEMartingale_testMartingale_of_isSolovayTest`, `Computability.isCEMartingale_testMartingale`, `Computability.testMartingale_nil_le_two`, `Computability.succeedsOn_testMartingale_of_capturesSolovay`, `Computability.succeedsOn_testMartingale_of_mem_iInter`.
- `Computability.villeThresholdTest`, `Computability.isUniformCEOpenSeq_villeThresholdTest`, `Computability.fairCoinMeasure_villeThresholdTest_le`, `Computability.isMartinLofTest_villeThresholdTest`, `Computability.mem_iInter_villeThresholdTest_of_succeedsOn`.
- `Computability.IsMartinLofRandom.not_succeedsOn`, `Computability.isMartinLofRandom_iff_forall_isCESupermartingale`, `Computability.isMartinLofRandom_iff_forall_isCEMartingale`, `Computability.ville_martin_lof_tfae`, `Computability.exists_succeedsOn_isCEMartingale`, `Computability.exists_isCEMartingale_not_succeedsOn`.

**Sources**: [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Schnorr 1971](https://doi.org/10.1007/bfb0112458), *Zufälligkeit und Wahrscheinlichkeit*


### Effective Regular Second-Countable Spaces and Effectively Open Sets

`PaperLib.Computability.AlgorithmicRandomness.EffectiveSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/EffectiveSpace.lean) · 48 public theorems · 8 definitions · 1,227 lines

This module develops effective regular second-countable topological spaces and effectively open (`\Sigma^0_1`) sets in `Computability`, following Lacombe, Weihrauch (*Computable Analysis*, 2000), Grubba--Schröder--Weihrauch (2007), and Hoyrup--Rojas (2009):

- `Computability.EffectiveRegularSpace`, `Computability.basisInterList`, `Computability.secondCountableTopology_of_effectiveRegularSpace`: indexed countable open basis with computable intersection, monotone inner shrinking, closed approximations with uniformly c.e. complements, computable list intersection, and second-countability.
- `Computability.IsSigma01`, `Computability.IsUniformSigma01`, `Computability.isUniformSigma01_finInter_list`, `Computability.isUniformSigma01_compl_biUnion_closedApprox`: `\Sigma^0_1` sets and uniform families, closure under computable pullbacks, unions, finite list intersections, and complements of finite unions of closed approximations.
- `Computability.instEffectiveRegularSpaceBool`, `Computability.instEffectiveRegularSpacePiNat`, `Computability.singleCoordBasisCode`: instances on `Bool` and countable products `ℕ → Y`.
- `Computability.isUniformSigma01_iff_isUniformCEOpenSeq`, `Computability.isSigma01_iff_exists_rePred_wordCylinder`, `Computability.exists_not_isSigma01_cantor`: Cantor-space cylinder equivalence and open non-`\Sigma^0_1` witnesses under standard Lean axioms.

**Main declarations**

- `Computability.EffectiveRegularSpace`, `Computability.basisInterList`, `Computability.secondCountableTopology_of_effectiveRegularSpace`.
- `Computability.IsSigma01`, `Computability.IsUniformSigma01`, `Computability.isUniformSigma01_finInter_list`, `Computability.isUniformSigma01_compl_biUnion_closedApprox`.
- `Computability.instEffectiveRegularSpaceBool`, `Computability.instEffectiveRegularSpacePiNat`, `Computability.singleCoordBasisCode`.
- `Computability.isUniformSigma01_iff_isUniformCEOpenSeq`, `Computability.isSigma01_iff_exists_rePred_wordCylinder`, `Computability.exists_not_isSigma01_cantor`.

**Sources**: Weihrauch 2000, *Computable Analysis: An Introduction*; [Hoyrup & Rojas 2009](https://doi.org/10.1016/j.ic.2008.12.009), *Computability of probability measures and Martin-Löf randomness over metric spaces*


### Effective Strong Law of Large Numbers and De Finetti Credence Bridge

`PaperLib.Computability.AlgorithmicRandomness.EffectiveStrongLaw` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/EffectiveStrongLaw.lean) · 35 public theorems · 5 definitions · 1,426 lines

Flags: 1 formalization caveat

This module establishes effective strong laws of large numbers for measure-relative Martin-Löf random sequences on Cantor space and real product space, and connects them to de Finetti's representation theorem for exchangeable Bernoulli processes:

- Effective strong law for computable Bernoulli product measures and fair-coin Martin-Löf random binary sequences (`Computability.IsMeasureMLRandom.tendsto_boolPrefixMean_bernoulliProductMeasure`, `Computability.IsMartinLofRandom.tendsto_boolPrefixMean`), together with `false`-frequency and computable injective / strictly monotone subsequence invariance.
- Effective strong law for computable-mean bounded i.i.d. real sequences (`Computability.IsMeasureMLRandom.tendsto_realPrefixMean_infinitePi`).
- De Finetti representation and single-case credence identification: any exchangeable probability law on `ℕ → Bool` giving almost sure limiting `true`-frequency `p₀` (in particular, almost sure `bernoulliProductMeasure p₀`-Martin-Löf randomness for computable `p₀`) equals `bernoulliProductMeasure p₀` and assigns marginal single-trial probability `(p₀ : ℝ)` to `{true}` at every coordinate (`Computability.exchangeableLaw_eq_bernoulliProductMeasure_of_ae_tendsto`, `Computability.exchangeable_eq_bernoulliProductMeasure_of_ae_isMeasureMLRandom`).
- Non-vacuity and sharpness witnesses under standard Lean axioms.

**Main declarations**

- `Computability.boolPrefixMean`, `Computability.IsMeasureMLRandom.tendsto_boolPrefixMean_bernoulliProductMeasure`, `Computability.IsMeasureMLRandom.tendsto_boolPrefixMean_not_bernoulliProductMeasure`, `Computability.IsMartinLofRandom.tendsto_boolPrefixMean`, `Computability.IsMeasureMLRandom.tendsto_boolPrefixMean_comp_of_computable_injective`, `Computability.IsMartinLofRandom.tendsto_boolPrefixMean_comp_of_computable_injective`.
- `Computability.IsMeasureMLRandom.tendsto_realPrefixMean_infinitePi`.
- `Computability.exchangeableLaw_eq_bernoulliProductMeasure_of_ae_tendsto`, `Computability.exchangeableLaw_real_eval_singleton_true_eq_of_ae_tendsto`, `Computability.exchangeableLaw_eq_bernoulliProductMeasure_of_ae_isMeasureMLRandom`, `Computability.exchangeable_eq_bernoulliProductMeasure_of_ae_tendsto`, `Computability.exchangeable_eq_bernoulliProductMeasure_of_ae_isMeasureMLRandom`.
- `Computability.exists_isMartinLofRandom_tendsto_boolPrefixMean_half`, `Computability.exists_bool_seq_tendsto_one_not_isMartinLofRandom`, `Computability.exists_exchangeableLaw_ne_bernoulliProductMeasure_without_freq`.

**Sources**: [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of modern probability*; [Schnorr 1971](https://doi.org/10.1007/bfb0112458), *Zufälligkeit und Wahrscheinlichkeit*; [Hoyrup & Rojas 2009](https://doi.org/10.1016/j.ic.2008.12.009), *Computability of probability measures and Martin-Löf randomness over metric spaces*; [de Finetti 1937](https://openalex.org/W1548573677), *La prévision : ses lois logiques, ses sources subjectives*


### Guessability, Computable Trees Avoiding Martin-Löf Tests, and Structure Oracles

`PaperLib.Computability.AlgorithmicRandomness.Guessability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/Guessability.lean) · 45 public theorems · 7 definitions · 700 lines

This module develops polynomial-width c.e. prefix guessability, a computable infinite binary tree avoiding the first level of the universal Martin-Löf test, and oracle collapse for first-order structure oracles, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- **Oracle-relative and unrelativized guessability**: `Computability.IsGuessableIn` and `Computability.IsGuessable`, oracle inclusion monotonicity, guessability of oracle-computable sequences and the constant `false` sequence, and `Computability.IsMartinLofRandom.not_isGuessable` via Solovay's c.e. cylinder-series finiteness theorem.
- **Computable random-complement tree**: reusing `Computability.IsBinaryTree`, `Computability.infinitePaths`, and König's lemma (`Computability.IsBinaryTree.nonempty_infinitePaths`), the primitive-recursive stage list `Computability.universalMLStageWords` and computable tree `Computability.randomComplementTree` capturing the complement of `Computability.universalMLTest 1`, whose infinite paths are Martin-Löf random and non-guessable.
- **Structure oracles and oracle collapse**: general oracle collapse for partial-recursive oracle sets (`Nat.RecursiveIn.partrec_of_forall_partrec`, `ComputableIn.computable_of_forall_partrec`, `ComputablePredIn.computablePred_of_forall_partrec`, `REPredIn.rePred_of_forall_partrec`, `Computability.IsGuessableIn.isGuessable_of_forall_partrec`), the universe-polymorphic first-order structure oracle set `Computability.structureOracleSet`, language-homomorphism reduct inclusion, oracle collapse for computable structures, and separation witnesses.

**Main definitions**

- `Computability.IsGuessableIn`, `Computability.IsGuessable`: oracle-relative and unrelativized polynomial-width c.e. prefix guessability on `ℕ → Bool`.
- `Computability.universalMLStageWords`: primitive-recursive stage-`s` finite word list for `Computability.universalMLTest 1`.
- `Computability.randomComplementTree`: computable binary tree of words avoiding `Computability.universalMLStageWords s` for `s ≤ τ.length`.
- `Computability.structureFunOracle`, `Computability.structureRelOracle`, `Computability.structureOracleSet`: partial oracle encodings of the functions and relations of a first-order `L`-structure on a `Primcodable` carrier.

**Main results**

- `Computability.isGuessable_iff`, `Computability.IsGuessableIn.mono`, `Computability.IsGuessable.isGuessableIn`, `Computability.IsGuessableIn.of_computableIn`, `Computability.IsGuessable.of_computable`, `Computability.isGuessable_const_false`, `Computability.IsMartinLofRandom.not_isGuessable`, `Computability.IsGuessable.not_isMartinLofRandom`: structural properties of guessability and non-guessability of Martin-Löf random sequences.
- `Computability.primrec_universalMLStageWords`, `Computability.biUnion_universalMLStageWords_eq`, `Computability.primrecPred_mem_randomComplementTree`, `Computability.computablePred_mem_randomComplementTree`, `Computability.nil_mem_randomComplementTree`, `Computability.isBinaryTree_randomComplementTree`, `Computability.mem_infinitePaths_randomComplementTree_iff`, `Computability.isMartinLofRandom_of_mem_infinitePaths_randomComplementTree`, `Computability.not_isGuessable_of_mem_infinitePaths_randomComplementTree`, `Computability.infinite_randomComplementTree`, `Computability.exists_mem_infinitePaths_randomComplementTree`, `Computability.exists_isMartinLofRandom_and_not_isGuessable`: effectivity, path characterization, randomness, and non-emptiness of `Computability.randomComplementTree`.
- `Nat.RecursiveIn.partrec_of_forall_partrec`, `ComputableIn.computable_of_forall_partrec`, `ComputablePredIn.computablePred_of_forall_partrec`, `REPredIn.rePred_of_forall_partrec`, `Computability.IsGuessableIn.isGuessable_of_forall_partrec`, `Computability.structureOracleSet_reduct_subset`, `Computability.computableIn_funMap_structureOracleSet`, `Computability.computablePredIn_relMap_structureOracleSet`, `Computability.forall_partrec_structureOracleSet`, `Computability.isGuessable_of_isGuessableIn_structureOracleSet`, `Computability.isGuessableIn_structureOracleSet_iff`, `Computability.exists_computable_structure_isGuessableIn_iff`, `Computability.exists_structure_isGuessableIn_and_not_isGuessable`: oracle collapse for partial-recursive oracle sets and computable first-order structures, plus separation witnesses.

**Sources**: Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*


### K-Triviality and Lowness for Martin-Löf Randomness

`PaperLib.Computability.AlgorithmicRandomness.KTrivial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/KTrivial.lean) · 30 public theorems · 2 definitions · 315 lines

This module defines K-triviality (`Computability.IsKTrivial`) and lowness for Martin-Löf randomness (`Computability.IsLowForMartinLofRandom`) on binary Cantor space `ℕ → Bool` and establishes their foundational closure, separation, and measure-zero properties under standard Lean axioms:

- **K-triviality** (`Computability.IsKTrivial`): initial-segment prefix-free Kolmogorov complexity bounded within an additive constant of `prefixComplexity (List.replicate ℓ false)` (equivalently `prefixComplexityNat ℓ`, `AsymptoticLe`, or `AsymptoticEq`), computable sequences are K-trivial (`Computability.isKTrivial_of_computable`), and K-triviality is invariant under cofinite modifications (`Computability.isKTrivial_congr_atTop`).
- **Lowness for Martin-Löf randomness** (`Computability.IsLowForMartinLofRandom`): sequences `X` preserving every Martin-Löf random sequence (`∀ R, IsMartinLofRandom R ↔ IsOracleMartinLofRandom X R`), downward closure under `TuringReducible` (`Computability.IsLowForMartinLofRandom.mono_turingReducible`), computability sufficiency (`Computability.isLowForMartinLofRandom_of_computable`), and cofinite-modification invariance (`Computability.isLowForMartinLofRandom_congr_atTop`).
- **Disjointness from Martin-Löf randomness and full-measure non-triviality**: no Martin-Löf random sequence is K-trivial (`Computability.not_isKTrivial_of_isMartinLofRandom`) or low for Martin-Löf randomness (`Computability.not_isLowForMartinLofRandom_of_isMartinLofRandom`), yielding full fair-coin measure of non-K-trivial and non-low sequences together with explicit positive and negative witnesses.

**Main declarations**

- `Computability.IsKTrivial`, `Computability.isKTrivial_iff_prefixComplexityNat`, `Computability.isKTrivial_iff_asymptoticLe`, `Computability.isKTrivial_iff_asymptoticEq`: K-triviality on `ℕ → Bool` and equivalent complexity characterizations.
- `Computability.isKTrivial_of_computable`, `Computability.IsKTrivial.congr_atTop`, `Computability.isKTrivial_congr_atTop`: K-triviality of computable sequences and cofinite modification invariance.
- `Computability.IsLowForMartinLofRandom`, `Computability.isLowForMartinLofRandom_iff_forall_imp`, `Computability.isLowForMartinLofRandom_of_computable`, `Computability.IsLowForMartinLofRandom.mono_turingReducible`, `Computability.isLowForMartinLofRandom_congr_atTop`: lowness for Martin-Löf randomness and its basic closure properties.
- `Computability.not_isKTrivial_of_isMartinLofRandom`, `Computability.not_isLowForMartinLofRandom_of_isMartinLofRandom`, `Computability.ae_not_isKTrivial`, `Computability.ae_not_isLowForMartinLofRandom`: disjointness from Martin-Löf randomness and almost-everywhere failure under `fairCoinMeasure`.

**Sources**: [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2005](https://doi.org/10.1016/j.aim.2004.10.006), *Lowness properties and randomness*; [Hirschfeldt, Nies & Stephan 2007](https://doi.org/10.1112/jlms/jdm041), *Using random sets as oracles*


### C.e. K-Trivial Bounding and Universal Oracle Covering of K-Trivial Sequences

`PaperLib.Computability.AlgorithmicRandomness.KTrivialLowness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/KTrivialLowness.lean) · 11 public theorems · 0 definitions · 232 lines

Flags: 6 results depend on megatheorems

This module derives the canonical published theorems of Nies and Kjos-Hanssen characterizing K-trivial binary sequences via c.e. K-trivial Turing upper bounds and c.e. open coverings of a level of the relativized universal Martin-Löf test of fair-coin measure strictly below `1`, preceded by unconditional computable base cases and hypothesis-sharpness witnesses proved under standard Lean axioms:

1. **Unconditional base cases and sharpness counterexamples (standard Lean axioms)**:
- Computable base case for Nies's c.e. K-trivial bounding theorem (`Computability.exists_ce_isKTrivial_cover_of_computable_base`) and computable base case for Kjos-Hanssen–Nies's universal-oracle-test covering characterization (`Computability.exists_ceOpenSet_universalOracleMLTest_cover_of_computable_base`).
- Sharpness of the strict inequality `fairCoinMeasure V < 1` in the universal-oracle-test covering characterization (`Computability.exists_not_isKTrivial_universalOracleMLTest_subset_univ_sharpness`), showing that relaxing `< 1` to `≤ 1` admits Martin-Löf random (non-K-trivial) sequences.
- Sharpness of non-randomness for computable Turing upper bounds (`Computability.not_exists_computable_turingReducible_of_isMartinLofRandom_sharpness`).
2. **Derived Nies and Kjos-Hanssen–Nies characterizations**: Both former standalone megatheorems are now proved as `@[megatheorem_corollary]` consequences of the single consolidated pillar `PaperLib.Computability.nies_ce_isLowForMartinLofRandom_cover` together with the standard-Lean-axioms formalizations in `PaperLib.Computability.AlgorithmicRandomness.KjosHanssenCover`, `PaperLib.Computability.AlgorithmicRandomness.KuceraGacs`, and `PaperLib.Computability.AlgorithmicRandomness.BaseForRandomness`:
- **Nies's C.e. K-Trivial Bounding Theorem** (`Computability.nies_ce_ktrivial_cover`): every K-trivial binary sequence is Turing reducible to a computably enumerable K-trivial binary sequence.
- **Kjos-Hanssen–Nies Universal-Oracle-Cover Characterization** (`Computability.kjosHanssen_nies_ktrivial_iff_universalOracleCover`): `X` is K-trivial iff some level `universalOracleMLTest X i` of the universal `X`-Martin-Löf test is contained in an unrelativized c.e. open set `V` of `fairCoinMeasure V < 1`.
3. **API consequences**:
- Unconditional (standard Lean axioms) sufficient covering criterion (`Computability.isKTrivial_of_universalOracleMLTest_subset_ceOpenSet`).
- `@[megatheorem_corollary]` dot-notation projections, downward closure of `IsKTrivial` under `TuringReducible` (`Computability.IsKTrivial.mono_turingReducible`), and invariance under `TuringEquivalent` (`Computability.isKTrivial_congr_turingEquivalent`).

**Main declarations**

- `Computability.exists_ce_isKTrivial_cover_of_computable_base`, `Computability.exists_ceOpenSet_universalOracleMLTest_cover_of_computable_base`, `Computability.exists_not_isKTrivial_universalOracleMLTest_subset_univ_sharpness`, `Computability.not_exists_computable_turingReducible_of_isMartinLofRandom_sharpness`, `Computability.isKTrivial_of_universalOracleMLTest_subset_ceOpenSet`: unmarked theorems proved under standard Lean axioms.
- `Computability.nies_ce_ktrivial_cover`, `Computability.kjosHanssen_nies_ktrivial_iff_universalOracleCover`, `Computability.IsKTrivial.exists_ce_isKTrivial_turingReducible`, `Computability.IsKTrivial.exists_ceOpenSet_cover_universalOracleMLTest`, `Computability.IsKTrivial.mono_turingReducible`, `Computability.isKTrivial_congr_turingEquivalent`: `@[megatheorem_corollary]` consequences of `PaperLib.Computability.nies_ce_isLowForMartinLofRandom_cover`.

**Sources**: [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2005](https://doi.org/10.1016/j.aim.2004.10.006), *Lowness properties and randomness*; [Kjos-Hanssen 2007](https://doi.org/10.1090/s0002-9939-07-08648-0), *Low for random reals and positive-measure domination*


### Kjos-Hanssen's Universal-Oracle-Cover Characterization of Lowness

`PaperLib.Computability.AlgorithmicRandomness.KjosHanssenCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/KjosHanssenCover.lean) · 4 public theorems · 5 definitions · 1,024 lines

This module proves Kjos-Hanssen's characterization of lowness for Martin-Löf randomness (`PaperLib.Computability.isLowForMartinLofRandom_iff_exists_ceOpenSet_cover_universalOracleMLTest`) under standard Lean axioms: a binary sequence `X : ℕ → Bool` is low for Martin-Löf randomness if and only if some level `universalOracleMLTest X i` of the relativized universal Martin-Löf test is contained in an unrelativized c.e. open set `V` of fair-coin measure strictly less than `1`.

**Main results**

- `PaperLib.Computability.isCEOpenSet_preimage_prependWord`: prefix-localization preserves unrelativized c.e. open sets.
- `PaperLib.Computability.isOracleMartinLofTest_prependWord_image`: prepending a finite word preserves oracle Martin-Löf tests.
- `PaperLib.Computability.not_isOracleMartinLofRandom_dropStream`: dropping a finite prefix preserves non-randomness relative to an oracle.
- `PaperLib.Computability.isLowForMartinLofRandom_iff_exists_ceOpenSet_cover_universalOracleMLTest`: Kjos-Hanssen's universal-oracle-cover characterization of `Computability.IsLowForMartinLofRandom`.

**Sources**: [Kjos-Hanssen 2007](https://doi.org/10.1090/s0002-9939-07-08648-0), *Low for random reals and positive-measure domination*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*


### Kolmogorov–Loveland Randomness

`PaperLib.Computability.AlgorithmicRandomness.KolmogorovLoveland` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/KolmogorovLoveland.lean) · 27 public theorems · 18 definitions · 847 lines

This module develops nonmonotonic Kolmogorov–Loveland betting strategies on binary Cantor space `ℕ → Bool`, Kolmogorov–Loveland randomness (`Computability.IsKolmogorovLovelandRandom`), the inclusion of Martin-Löf random sequences inside Kolmogorov–Loveland random sequences, and the non-randomness of computable sequences, proved unconditionally under standard Lean axioms:

- Sequence join and parity splitting (`Computability.seqJoin`, `Computability.seqEven`, `Computability.seqOdd`) with equational and injectivity API.
- Nonmonotonic read-once partial recursive betting strategies (`Computability.KLBettingStrategy`), step-by-step execution state (`Computability.KLBettingStrategy.state`), unbounded capital success (`Computability.KLBettingStrategy.SucceedsOn`), and Kolmogorov–Loveland randomness (`Computability.IsKolmogorovLovelandRandom`).
- Inclusion `IsMartinLofRandom X → IsKolmogorovLovelandRandom X` via finite-fuel execution trees and discrete cylinder conservation, together with existence and computable non-randomness witnesses.

**Main definitions**

- `Computability.seqJoin`, `Computability.seqEven`, `Computability.seqOdd`: binary Cantor-space parity interleaving and even/odd projections.
- `Computability.KLBettingStrategy`, `Computability.KLBettingStrategy.state`, `Computability.KLBettingStrategy.SucceedsOn`, `Computability.IsKolmogorovLovelandRandom`: nonmonotonic read-once betting strategies, execution state, capital success, and Kolmogorov–Loveland randomness.

**Main results**

- `Computability.seqJoin_seqEven_seqOdd`, `Computability.seqJoin_injective`: recovery of a sequence from its even and odd halves and injectivity of parity interleaving.
- `Computability.KLBettingStrategy.succeedsOn_iff_forall_real`, `Computability.KLBettingStrategy.succeedsOn_iff_forall_two_pow`, `Computability.not_isKolmogorovLovelandRandom_iff`: real and dyadic-power characterizations of betting strategy success and failure of Kolmogorov–Loveland randomness.
- `Computability.IsMartinLofRandom.isKolmogorovLovelandRandom`: every Martin-Löf random sequence is Kolmogorov–Loveland random.
- `Computability.exists_isKolmogorovLovelandRandom`, `Computability.not_isKolmogorovLovelandRandom_of_computable`, `Computability.exists_not_isKolmogorovLovelandRandom`: existence of Kolmogorov–Loveland random sequences and non-randomness of computable sequences.

**Sources**: [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Merkle, Miller, Nies et al. 2006](https://doi.org/10.1016/j.apal.2005.06.011), *Kolmogorov–Loveland randomness and stochasticity*; [Loveland 1966](https://doi.org/10.1002/malq.19660120124), *A New Interpretation of the von Mises' Concept of Random Sequence*


### The Kolmogorov–Loveland Splitting Theorem

`PaperLib.Computability.AlgorithmicRandomness.KolmogorovLovelandSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/KolmogorovLovelandSplitting.lean) · 19 public theorems · 20 definitions · 1,257 lines

Flags: 1 formalization caveat

This module formalizes the Merkle–Miller–Nies–Reimann–Stephan splitting theorem (2006) for Kolmogorov–Loveland randomness on binary Cantor space `ℕ → Bool`:

- Effective finite-stage universal Martin-Löf test lists (`Computability.univTestStage`) and primitive-recursive waiting times.
- Exact rational conditional cylinder density (`Computability.finCylinderDensity`) and its real bridge to `Computability.cylinderDensity`.
- Truncated rational series (`Computability.approxMartingale`) and exact rational betting martingale (`Computability.exactRatMartingale`), preserving exact martingale conservation on `ℚ` while majorizing the ideal universal test martingale.
- Parity-interleaved MMNRS betting strategy and the splitting theorem (`Computability.isMartinLofRandom_or_of_isKolmogorovLovelandRandom_seqJoin` and `Computability.isMartinLofRandom_seqEven_or_seqOdd_of_isKolmogorovLovelandRandom`).

**Main declarations**

- `Computability.univTestStage`, `Computability.primrec₂_univTestStage`: effective finite-stage universal Martin-Löf test lists.
- `Computability.finCylinderDensity`, `Computability.computable₂_finCylinderDensity`, `Computability.cast_finCylinderDensity`, `Computability.finCylinderDensity_step_eq`: exact rational conditional cylinder density.
- `Computability.approxMartingale`, `Computability.exactRatMartingaleStep`, `Computability.exactRatMartingaleAux`, `Computability.exactRatMartingale`, `Computability.exactRatMartingale_step_eq`, `Computability.computable₂_exactRatMartingale`: computable exact rational martingale.
- `Computability.isMartinLofRandom_or_of_isKolmogorovLovelandRandom_seqJoin`, `Computability.isMartinLofRandom_seqEven_or_seqOdd_of_isKolmogorovLovelandRandom`: the 2006 Merkle–Miller–Nies–Reimann–Stephan splitting theorem.

**Sources**: [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Merkle, Miller, Nies et al. 2006](https://doi.org/10.1016/j.apal.2005.06.011), *Kolmogorov–Loveland randomness and stochasticity*


### Dyadic Prefix-Tree Block Allocation and the Kraft–Chaitin Machine Construction Theorem

`PaperLib.Computability.AlgorithmicRandomness.KraftChaitin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/KraftChaitin.lean) · 55 public theorems · 11 definitions · 930 lines

This module formalizes Chaitin's online dyadic prefix-tree free-block allocator over binary words `List Bool` and proves the **Kraft–Chaitin Machine Construction Theorem** for total computable request sequences, partial recursive request enumerations, and computably enumerable request sets, with Kraft bounds in both `ℝ≥0∞` and `ℝ`:

- Online dyadic block subdivision (`Computability.kcSiblings`, `Computability.kcSelectBlock`, `Computability.kcAllocStep`, `Computability.kcAllocList`), invariants, and **Kraft Completeness**.
- The **Kraft–Chaitin Theorem** for partial recursive streams (`Computability.partKraftWeight`), total computable sequences in `ℝ≥0∞` and `ℝ`, and c.e. request sets (`REPred`).

**Main declarations**

- `Computability.kcSiblings`, `Computability.isPrefixFree_cons_kcSiblings`, `Computability.sum_kcSiblings_two_inv_pow_length`: dyadic sibling subdivision and mass balance.
- `Computability.kcSelectBlock`, `Computability.kcAllocStep`, `Computability.kcAllocList`, `Computability.sum_free_two_inv_pow_length_lt`, `Computability.isSome_kcAllocList_of_sum_le_one`, `Computability.isSome_kcAllocList_iff`, `Computability.prefix_of_kcAllocList_append`: maximal-length dyadic allocator, invariants, Kraft completeness, and prefix stability.
- `Computability.partKraftWeight`, `Computability.exists_isPrefixFreeMachine_of_computable_kraft`, `Computability.exists_prefixComplexity_le_of_computable_kraft`, `Computability.exists_isPrefixFreeMachine_of_computable_kraft_real`, `Computability.exists_prefixComplexity_le_of_computable_kraft_real`, `Computability.exists_isPrefixFreeMachine_of_partrec_kraft`, `Computability.exists_prefixComplexity_le_of_partrec_kraft`, `Computability.exists_prefixComplexity_le_of_rePred_kraft`: Kraft–Chaitin theorems and $K$-bounds.

**Sources**: [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Li & Vitányi 2019](https://doi.org/10.1007/978-3-030-11298-1), *An Introduction to Kolmogorov Complexity and Its Applications*; [Shen, Uspensky & Vereshchagin 2017](https://doi.org/10.1090/surv/220), *Kolmogorov Complexity and Algorithmic Randomness*


### The Kučera–Gács Theorem

`PaperLib.Computability.AlgorithmicRandomness.KuceraGacs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/KuceraGacs.lean) · 1 public theorems · 2 definitions · 866 lines

This module proves the Kučera–Gács theorem (`PaperLib.Computability.exists_isMartinLofRandom_turingReducible`) under standard Lean axioms: every binary sequence `X : ℕ → Bool` is Turing reducible to a Martin-Löf random binary sequence `Z : ℕ → Bool`. The proof uses Kučera's block-coding construction inside the positive-measure `Π⁰₁` class `(universalMLTest 2)ᶜ`.

**Main results**

- `PaperLib.Computability.exists_isMartinLofRandom_turingReducible`: every binary sequence `X : ℕ → Bool` is Turing reducible to a Martin-Löf random binary sequence `Z : ℕ → Bool`.

**Sources**: [Kučera 1985](https://doi.org/10.1007/bfb0076224), *Measure, Π⁰₁-classes and complete extensions of PA*; [Gács 1986](https://doi.org/10.1016/s0019-9958(86)80004-3), *Every sequence is reducible to a random one*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*


### Computably Enumerable Open Sets, Effective $\Pi^0_1$ Classes, and Kurtz Randomness

`PaperLib.Computability.AlgorithmicRandomness.KurtzRandom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/KurtzRandom.lean) · 46 public theorems · 5 definitions · 658 lines

This module develops computably enumerable (c.e.) open sets (`Computability.IsREOpen`), effective $\Pi^0_1$ classes (`Computability.IsEffectivePi01Class`), and Kurtz (weak) randomness (`Computability.IsKurtzRandom`) on binary Cantor space `ℕ → Bool`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) on top of the Martin-Löf theory in `PaperLib.Computability.AlgorithmicRandomness.Basic`:

- **Computably enumerable open sets** (`Computability.IsREOpen`): open unions of prefix cylinders enumerated by an `REPred` predicate on `List Bool`. Closed under binary unions, uniform c.e. countable unions (`isREOpen_iUnion_of_rePred`, `isREOpen_biUnion_of_computable`), and levels of `Computability.IsUniformCEOpenSeq`.
- **Effective $\Pi^0_1$ classes** (`Computability.IsEffectivePi01Class`): subsets `P : Set (ℕ → Bool)` whose complements are c.e. open sets. Closed under finite intersections, compact and measurable, containing singletons `{X}` of computable sequences and countable intersections `⋂ m : ℕ, ⋃ σ ∈ L m, PiNat.wordCylinder σ` for computable cylinder-list sequences `L` (via `Computability.cylinderDiffList`).
- **Kurtz randomness** (`Computability.IsKurtzRandom`): `X : ℕ → Bool` avoids every measure-`0` effective $\Pi^0_1$ class (equivalently, belongs to every measure-`1` c.e. open set). Every Martin-Löf random sequence is Kurtz random (`IsMartinLofRandom.isKurtzRandom`), no computable sequence is Kurtz random (`not_isKurtzRandom_of_computable`), Kurtz random sequences have fair-coin measure `1` (`fairCoinMeasure_isKurtzRandom`, `ae_isKurtzRandom`), and both Kurtz random and non-Kurtz-random sequences exist.

**Main definitions**

- `Computability.IsREOpen`: computably enumerable open sets in `ℕ → Bool`.
- `Computability.IsEffectivePi01Class`: effective $\Pi^0_1$ classes in `ℕ → Bool`.
- `Computability.IsKurtzRandom`: Kurtz (weak) randomness for `X : ℕ → Bool`.

**Main results**

- Inside `Computability`:
- `isREOpen_def`, `isREOpen_iff`, `IsREOpen.isOpen`, `IsREOpen.measurableSet`, `isREOpen_empty`, `isREOpen_univ`, `isREOpen_wordCylinder`, `IsREOpen.union`, `isREOpen_iUnion_of_rePred`, `isREOpen_biUnion_list`, `isREOpen_biUnion_of_computable`, `IsUniformCEOpenSeq.isREOpen`, `countable_isREOpen`, `exists_isREOpen`, `exists_not_isREOpen`: topological, effective closure, countability, and witness results for c.e. open sets.
- `isEffectivePi01Class_def`, `isEffectivePi01Class_iff`, `isEffectivePi01Class_compl_iff`, `isREOpen_compl_iff`, `IsEffectivePi01Class.isClosed`, `IsEffectivePi01Class.isCompact`, `IsEffectivePi01Class.measurableSet`, `isEffectivePi01Class_empty`, `isEffectivePi01Class_univ`, `IsEffectivePi01Class.inter`, `isEffectivePi01Class_wordCylinder`, `isEffectivePi01Class_singleton_of_computable`, `isEffectivePi01Class_iInter_of_computable`, `countable_isEffectivePi01Class`, `exists_isEffectivePi01Class`, `exists_not_isEffectivePi01Class`: closure, compactness, countability, and witness results for effective $\Pi^0_1$ classes.
- `isKurtzRandom_def`, `isKurtzRandom_iff`, `not_isKurtzRandom_iff`, `isKurtzRandom_iff_forall_isREOpen`, `IsKurtzRandom.not_mem`, `IsKurtzRandom.mem_of_isREOpen`, `not_isKurtzRandom_of_computable`, `IsMartinLofRandom.isKurtzRandom`, `measurableSet_not_isKurtzRandom`, `measurableSet_isKurtzRandom`, `fairCoinMeasure_not_isKurtzRandom`, `ae_isKurtzRandom`, `fairCoinMeasure_isKurtzRandom`, `exists_isKurtzRandom`, `exists_not_isKurtzRandom`: dual characterization, Martin-Löf implication, measurability, full fair-coin measure, and existence witnesses for Kurtz randomness.

**Sources**: [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*


### Layerwise Computable Functions and Effective Pushforward Preservation

`PaperLib.Computability.AlgorithmicRandomness.LayerwiseComputable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/LayerwiseComputable.lean) · 28 public theorems · 2 definitions · 1,443 lines

This module develops layerwise computable functions on effective regular second-countable spaces, effective almost-everywhere measurability, pushforward computability and preservation of Martin-Löf randomness under layerwise computable maps, uniform sequences with projective-limit and independent-product representations, composition, and disjoint `\Sigma^0_1` partition indicators, following Hoyrup--Rojas (2009) and Hoyrup--Rute (2021).

**Main declarations**

- `Computability.IsLayerwiseComputable`, `Computability.IsUniformLayerwiseComputable`: layerwise computable maps and uniformly indexed families relative to a measure `μ`.
- `Computability.IsLayerwiseComputable.aemeasurable`, `Computability.IsUniformLayerwiseComputable.aemeasurable_pi`: effective almost-everywhere measurability relative to a computable probability measure `μ`.
- `Computability.IsLayerwiseComputable.isComputableProbabilityMeasure_map`, `Computability.IsLayerwiseComputable.isMeasureMLRandom_map`: Hoyrup--Rojas pushforward computability and preservation of `MLR^μ`.
- `Computability.IsUniformLayerwiseComputable.isLayerwiseComputable_pi`, `Computability.IsUniformLayerwiseComputable.isComputableProbabilityMeasure_map_pi`, `Computability.IsUniformLayerwiseComputable.isMeasureMLRandom_map_pi`, `Computability.isProjectiveLimit_map_pi`, `Computability.eq_of_isProjectiveLimit_map_pi`, `Computability.map_pi_eq_infinitePi_of_iIndepFun`: uniform sequence packaging, projective-limit uniqueness, and infinite-product factorization.
- `Computability.IsLayerwiseComputable.comp`, `Computability.IsLayerwiseComputable.comp_isUniformLayerwiseComputable`, `Computability.isUniformLayerwiseComputable_decide_of_disjoint_sigma01`, `Computability.isLayerwiseComputable_decide_of_disjoint_sigma01`: composition and disjoint `\Sigma^0_1` partition indicators.
- `Computability.exists_isLayerwiseComputable_bool_step`, `Computability.exists_not_isLayerwiseComputable_fairCoin`, `Computability.exists_not_isLayerwiseComputable_const_fairCoin`: non-vacuity and sharpness witnesses under standard Lean axioms.

**Sources**: Weihrauch 2000, *Computable Analysis: An Introduction*; [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Hoyrup & Rojas 2009](https://doi.org/10.1016/j.ic.2008.12.009), *Computability of probability measures and Martin-Löf randomness over metric spaces*; [Hoyrup & Rojas 2009](https://doi.org/10.1007/978-3-642-03073-4_27), *An Application of Martin-Löf Randomness to Effective Probability Theory*


### Measure-Relative Martin-Löf Randomness, Bernoulli Strong Law, and Exchangeable Sequences

`PaperLib.Computability.AlgorithmicRandomness.MeasureRandomness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/MeasureRandomness.lean) · 28 public theorems · 8 definitions · 907 lines

This module generalizes Martin-Löf tests and randomness on binary Cantor space `ℕ → Bool` from `Computability.fairCoinMeasure` to arbitrary measures `μ : MeasureTheory.Measure (ℕ → Bool)`, unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`). It establishes the computable vanishing-rate characterization and full-measure property for arbitrary probability measures, proves the effective Strong Law of Large Numbers for homogeneous Bernoulli product measures `ProbabilityTheory.bernoulliHomMeasure ℕ p` via a fourth-moment tail bound, and lifts empirical frequency convergence to every exchangeable probability law `TauCeti.Probability.ExchangeableLaw μ` via de Finetti's barycenter representation and a parameter-free Cauchy deviation test.

**Main definitions**

- `Computability.IsMartinLofTestFor`: uniformly c.e. open sequences `(V m)` satisfying `μ (V m) ≤ 2⁻¹ ^ m` for every `m : ℕ`.
- `Computability.IsMartinLofRandomFor`: `μ`-Martin-Löf randomness on `ℕ → Bool`.

**Main results**

- `Computability.isMartinLofTestFor_fairCoinMeasure`, `Computability.isMartinLofRandomFor_fairCoinMeasure`: reduction to classical Martin-Löf tests and randomness at `fairCoinMeasure`.
- `Computability.isMartinLofRandomFor_iff_forall_pos_test`, `Computability.IsMartinLofRandomFor.not_mem_iInter_of_computable_rate`, `Computability.isMartinLofRandomFor_iff_forall_computable_rate`: positive-index and computable vanishing rational-rate characterizations of `μ`-Martin-Löf randomness.
- `Computability.countable_isMartinLofTestFor`, `Computability.measurableSet_isMartinLofRandomFor`, `Computability.measure_not_isMartinLofRandomFor_eq_zero`, `Computability.ae_isMartinLofRandomFor`, `Computability.measure_isMartinLofRandomFor_eq_one`, `Computability.exists_isMartinLofRandomFor`: countability of tests, measurability, full measure, and existence of `μ`-random sequences.
- `Computability.bernoulliHomMeasure_wordCylinder`, `Computability.bernoulliHomMeasure_one_half_eq_fairCoinMeasure`: exact cylinder probabilities and fair-coin specialization for `ProbabilityTheory.bernoulliHomMeasure ℕ p`.
- `Computability.bernoulliHomMeasure_abs_freq_sub_ge_le`, `Computability.IsMartinLofRandomFor.tendsto_freq_of_bernoulliHomMeasure`: fourth-moment deviation bound and effective Strong Law of Large Numbers for homogeneous Bernoulli measures.
- `Computability.exchangeableLaw_measure_le_of_forall_bernoulliHomMeasure`, `Computability.IsMartinLofRandomFor.exists_tendsto_freq_of_exchangeableLaw`: de Finetti barycenter measure lifting and convergence of empirical frequencies for sequences random under an exchangeable probability law.

**Sources**: [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of modern probability*; [Zvonkin & Levin 1970](https://doi.org/10.1070/rm1970v025n06abeh001269), *The complexity of finite objects and the development of the concepts of information and randomness by means of the theory of algorithms*; [Hoyrup & Rojas 2009](https://doi.org/10.1016/j.ic.2008.12.009), *Computability of probability measures and Martin-Löf randomness over metric spaces*; [de Finetti 1937](https://openalex.org/W1548573677), *La prévision : ses lois logiques, ses sources subjectives*


### Nies's C.e. Low-for-Martin-Löf-Random Bounding Theorem

`PaperLib.Computability.AlgorithmicRandomness.NiesBounding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/NiesBounding.lean) · 0 public theorems · 0 definitions · 99 lines

Flags: **1 megatheorem** (stated, not proved)

This module isolates the single published megatheorem underpinning the equivalence between K-triviality, lowness for Martin-Löf randomness, and c.e. bounding in algorithmic randomness: André Nies's **C.e. Low-for-Martin-Löf-Random Bounding Theorem** (proved via the golden-run decanting method).

**Megatheorems (literature results taken as axioms)**

- `nies_ce_isLowForMartinLofRandom_cover` — Nies's C.e. Low-for-Martin-Löf-Random Bounding Theorem [Nies 2005; Nies 2009; Downey & Hirschfeldt 2010]

**Main declarations**

- `PaperLib.Computability.nies_ce_isLowForMartinLofRandom_cover`: every K-trivial binary sequence `X : ℕ → Bool` is Turing reducible to a c.e. binary sequence `A : ℕ → Bool` that is low for Martin-Löf randomness.

**Sources**: [Nies 2005](https://doi.org/10.1016/j.aim.2004.10.006), *Lowness properties and randomness*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*


### Relativized Oracle C.e. Open Sets and Universal Oracle Martin-Löf Tests

`PaperLib.Computability.AlgorithmicRandomness.OracleTest` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/OracleTest.lean) · 98 public theorems · 14 definitions · 1,222 lines

This module develops c.e. and oracle-c.e. open subsets and uniform families on binary Cantor space `ℕ → Bool`, relativized Martin-Löf randomness with respect to an arbitrary binary sequence oracle `Z : ℕ → Bool`, and the stage-trimmed universal oracle Martin-Löf test under standard Lean axioms:

- Binary sequence oracle sets `Computability.boolSeqSet` embedding `Z : ℕ → Bool` into `Set ℕ`, with bridges between `Computable`, `ComputablePred`, `ComputableIn`, and `TuringReducible` on `Set.oracle`.
- Effectively open (`Σ⁰₁`) subsets `Computability.IsCEOpenSet` of `ℕ → Bool` and their characterization via primitive-recursive prefix-monotone stage lists, together with oracle-c.e. open sets `Computability.IsOracleCEOpenSet`, uniform oracle-c.e. open families `Computability.IsUniformOracleCEOpenFamily` (with canonical universal enumeration `Computability.universalOracleCEOpenFamily`), and uniform `Z`-c.e. open sequences `Computability.IsUniformOracleCEOpenSeq`.
- Relativized Martin-Löf tests `Computability.IsOracleMartinLofTest` and relativized Martin-Löf randomness `Computability.IsOracleMartinLofRandom`, establishing unrelativized recovery at the empty oracle `fun _ ↦ false`, anti-monotonicity under `TuringReducible`, non-randomness of oracle-computable sequences (and `¬ IsOracleMartinLofRandom X X`), and full `fairCoinMeasure`.
- Stage-trimmed oracle enumerations `Computability.oracleTrimmedStageList`, trimmed open sets `Computability.oracleTrimmedOpenSet`, and the universal oracle Martin-Löf test `Computability.universalOracleMLTest` dominating every `Z`-Martin-Löf test up to an additive index shift.

**Main declarations**

- `Computability.boolSeqSet`, `Computability.computable_iff_computablePred_mem_boolSeqSet`, `Computability.turingReducible_boolSeqSet_iff_computableIn`: set-oracle representation of binary sequences and Turing-reducibility bridges.
- `Computability.IsCEOpenSet`, `Computability.isCEOpenSet_iff_exists_primrec_stageList`, `Computability.IsOracleCEOpenSet`, `Computability.IsUniformOracleCEOpenFamily`, `Computability.universalOracleCEOpenFamily`, `Computability.IsUniformOracleCEOpenSeq`: unrelativized and oracle-relativized c.e. open sets, families, and sequences in `ℕ → Bool`.
- `Computability.IsOracleMartinLofTest`, `Computability.IsOracleMartinLofRandom`, `Computability.IsOracleMartinLofRandom.mono_turingReducible`, `Computability.not_isOracleMartinLofRandom_self`, `Computability.ae_isOracleMartinLofRandom`: relativized Martin-Löf tests, degree anti-monotonicity, non-self-randomness, and full measure.
- `Computability.oracleTrimmedStageList`, `Computability.oracleTrimmedOpenSet`, `Computability.universalOracleMLTest`, `Computability.isOracleMartinLofTest_universalOracleMLTest`, `Computability.subset_universalOracleMLTest_of_isOracleMartinLofTest`, `Computability.isOracleMartinLofRandom_iff_not_mem_universalOracleMLTest`: stage-trimmed universal oracle Martin-Löf test and single-test characterization of oracle randomness.

**Sources**: [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*


### Real-Number Martin-Löf Randomness and the Binary Expansion Bridge

`PaperLib.Computability.AlgorithmicRandomness.RealRandomness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/RealRandomness.lean) · 51 public theorems · 9 definitions · 1,186 lines

This module develops the canonical bridge between Cantor-space Martin-Löf randomness (`Computability.IsMartinLofRandom` on `ℕ → Bool`) and real-number Martin-Löf randomness on `ℝ` equipped with Lebesgue measure `MeasureTheory.volume`, unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- Binary expansion `Computability.binarySeqToReal : (ℕ → Bool) → ℝ` with summability, unit-interval bounds, surjectivity onto `[0, 1]`, dyadic cylinder endpoints `Computability.dyadicLeft` and `Computability.dyadicRight` (with computability), exact cylinder characterization of preimages of open rational intervals `Set.Ioo (a : ℝ) b`, continuity, measurability, and pushforward of `fairCoinMeasure` to `MeasureTheory.volume.restrict (Set.Icc (0 : ℝ) 1)`.
- Real-number uniformly c.e. open sequences (`Computability.IsUniformCEOpenRealSeq`), real Martin-Löf tests (`Computability.IsRealMartinLofTest`), real Martin-Löf randomness (`Computability.IsRealMartinLofRandom`), real Solovay tests (`Computability.IsRealSolovayTest`), and infinitely-often capture (`Computability.CapturesRealSolovay`).
- Irrationality, rational translation and positive rational scaling invariance, exact equivalence with Cantor-space randomness under `binarySeqToReal`, Solovay's equivalence theorem on `ℝ`, closed-interval thickening helpers for Martin-Löf and Solovay tests, and non-vacuity / non-tautology witnesses in `Set.Ioo (0 : ℝ) 1`.

**Main definitions**

- `Computability.binarySeqToReal`, `Computability.dyadicLeft`, `Computability.dyadicRight`: binary expansion map and dyadic rational cylinder endpoints.
- `Computability.IsUniformCEOpenRealSeq`, `Computability.IsRealMartinLofTest`, `Computability.IsRealMartinLofRandom`, `Computability.IsRealSolovayTest`, `Computability.CapturesRealSolovay`: real-number randomness and Solovay test predicates.

**Main results**

- `Computability.summable_binarySeqToReal`, `Computability.mem_Ioo_binarySeqToReal_iff`, `Computability.measurable_binarySeqToReal`, `Computability.map_binarySeqToReal_fairCoinMeasure`, `Computability.fairCoinMeasure_preimage_binarySeqToReal`: binary expansion calculus, open-interval preimages, and Lebesgue pushforward.
- `Computability.not_isRealMartinLofRandom_rat`, `Computability.IsRealMartinLofRandom.irrational`, `Computability.isRealMartinLofRandom_add_rat_iff`, `Computability.isRealMartinLofRandom_mul_rat_pos_iff`, `Computability.isRealMartinLofRandom_binarySeqToReal_iff`, `Computability.isRealMartinLofRandom_iff_exists_binarySeqToReal`, `Computability.IsRealMartinLofRandom.not_capturesRealSolovay`, `Computability.isRealMartinLofRandom_iff_forall_realSolovay`: structural theorems, Cantor-space bridge, and Solovay's equivalence theorem on `ℝ`.
- `Computability.exists_not_mem_iUnion_Icc_of_isRealMartinLofRandom`, `Computability.not_frequently_mem_Icc_of_isRealMartinLofRandom`, `Computability.exists_isRealMartinLofRandom_Ioo`, `Computability.exists_not_isRealMartinLofRandom_Ioo`: closed-interval test helpers and unit-interval witnesses.

**Sources**: [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*


### Relativized Martin-Löf Randomness, Bi-Immunity, and Pullback Invariance

`PaperLib.Computability.AlgorithmicRandomness.Relativized.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/Relativized/Basic.lean) · 116 public theorems · 12 definitions · 1,231 lines

This module develops relativized Martin-Löf tests and Martin-Löf randomness on binary Cantor space `ℕ → Bool`, bi-immunity of Martin-Löf random sets, and closure of Martin-Löf randomness under computable injections and computable bitwise XOR perturbations:

1. **Oracle bridge between `ℕ → Bool`, `Set ℕ`, and `ℕ →. ℕ`**: `PaperLib.Computability.seqToSet` and `PaperLib.Computability.setToSeq` establish the canonical equivalence between binary sequences and sets of natural numbers, and `PaperLib.Computability.seqOracle` equips any binary oracle `O : ℕ → Bool` with the total partial-function oracle `(seqToSet O).oracle`, identifying Turing reducibility `seqOracle O₁ ≤ᵀ seqOracle O₂` with relative computability `ComputableIn {seqOracle O₂} O₁` and reducing `fun _ ↦ false` to unrelativized computability.
2. **Relativized Martin-Löf tests and randomness (`PaperLib.Computability.IsMartinLofRandomIn`)**: Uniformly `O`-c.e. open sequences (`PaperLib.Computability.IsUniformCEOpenSeqIn`), `O`-Martin-Löf tests (`PaperLib.Computability.IsMartinLofTestIn`), and `O`-Martin-Löf randomness (`PaperLib.Computability.IsMartinLofRandomIn`), together with monotonicity under Turing reducibility, coincidence with `IsMartinLofRandom` at `fun _ ↦ false`, countability of `O`-tests, non-randomness of `O`-computable sequences, full fair-coin measure `1`, and separation witnesses showing `IsMartinLofRandom O` does not imply `IsMartinLofRandomIn O O`.
3. **Bi-immunity of Martin-Löf random sequences (`PaperLib.Computability.BiImmune`)**: `PaperLib.Computability.BiImmune S` asserts that both `S` and `Sᶜ` are immune (`S.Immune ∧ Sᶜ.Immune`), characterized via infinite computable subsets (`PaperLib.Computability.biImmune_iff_forall_computablePred`). Using computable principal functions `Nat.nth (· ∈ C)` and finite-coordinate cylinder lists (`PaperLib.Computability.constrainedWords`), we prove `PaperLib.Computability.IsMartinLofRandom.biImmune`.
4. **Pullback under computable injections and computable XOR**: For any injective computable function `h : ℕ → ℕ`, pulling back binary cylinders along `h` via `PaperLib.Computability.pullbackWords h` preserves fair-coin product measure and effective test enumerability, yielding `PaperLib.Computability.IsMartinLofRandom.comp_injective`. Likewise, bitwise XOR with any computable sequence `c : ℕ → Bool` preserves fair-coin measure and Martin-Löf randomness (`PaperLib.Computability.IsMartinLofRandom.xor_computable`, `PaperLib.Computability.isMartinLofRandom_xor_computable_iff`).

**Main declarations**

- `PaperLib.Computability.seqToSet`, `PaperLib.Computability.setToSeq`, `PaperLib.Computability.seqOracle`, `PaperLib.Computability.computablePred_mem_seqToSet_iff`, `PaperLib.Computability.seqOracle_const_false`, `PaperLib.Computability.turingReducible_seqOracle_iff`: oracle bridge between `ℕ → Bool`, `Set ℕ`, and `ℕ →. ℕ`.
- `PaperLib.Computability.IsUniformCEOpenSeqIn`, `PaperLib.Computability.IsMartinLofTestIn`, `PaperLib.Computability.IsMartinLofRandomIn`, `PaperLib.Computability.IsMartinLofRandomIn.of_turingReducible`, `PaperLib.Computability.IsMartinLofRandomIn.isMartinLofRandom`, `PaperLib.Computability.fairCoinMeasure_isMartinLofRandomIn`, `PaperLib.Computability.ae_isMartinLofRandomIn`, `PaperLib._root_.Computability.exists_isMartinLofRandomIn`, `PaperLib.Computability.not_isMartinLofRandomIn_of_computableIn`: relativized Martin-Löf tests and randomness.
- `PaperLib.Computability.BiImmune`, `PaperLib.Computability.biImmune_iff_forall_computablePred`, `PaperLib.Computability.BiImmune.not_computablePred`, `PaperLib.Computability.BiImmune.compl`, `PaperLib.Computability.constrainedWords`, `PaperLib.Computability.IsMartinLofRandom.biImmune`: bi-immune sets and bi-immunity of Martin-Löf random sequences.
- `PaperLib.Computability.pullbackWords`, `PaperLib.Computability.measurePreserving_comp_injective`, `PaperLib.Computability.IsMartinLofRandom.comp_injective`, `PaperLib.Computability.IsMartinLofRandom.xor_computable`, `PaperLib.Computability.isMartinLofRandom_xor_computable_iff`: invariance of Martin-Löf randomness under computable injections and computable bitwise XOR.

**Literature-linked results**

- *theorem, exact match* — Turing antitonicity and full fair-coin measure of MLR^O, non-randomness of O-computable sequences, bi-immunity of Martin-Löf random sets, and preservation of Martin-Löf randomness under computable injections and computable bitwise XOR perturbations (originating in Martin-Löf 1966). (10 declarations; Downey & Hirschfeldt 2010; Nies 2009; Kautz 1991; van Lambalgen 1987)

**Sources**: [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Shen, Uspensky & Vereshchagin 2017](https://doi.org/10.1090/surv/220), *Kolmogorov Complexity and Algorithmic Randomness*; [Li & Vitányi 2019](https://doi.org/10.1007/978-3-030-11298-1), *An Introduction to Kolmogorov Complexity and Its Applications*; [Kautz 1991](https://openalex.org/W1608681593), *Degrees of random sets*; [van Lambalgen 1987](https://doi.org/10.1017/s0022481200029728), *Von Mises' definition of random sequences reconsidered*


### Relativized and Unrelativized Effective Hausdorff and Packing Dimensions

`PaperLib.Computability.AlgorithmicRandomness.Relativized.EffectiveDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/Relativized/EffectiveDimension.lean) · 46 public theorems · 9 definitions · 1,445 lines

Effective Hausdorff and packing dimensions on `ℕ → Bool`, built over the $s$-gale and relativized left-c.e. infrastructure in `PaperLib.Computability.AlgorithmicRandomness.Relativized.SGale`:

1. **Effective dimensions (`PaperLib.Computability.effectiveHausdorffDimIn`, `PaperLib.Computability.effectivePackingDimIn`)**: Definitions, unrelativized specializations `PaperLib.Computability.effectiveHausdorffDim` and `PaperLib.Computability.effectivePackingDim`, basic bounds `0 ≤ dim_H ≤ dim_P ≤ 1`, Turing antitonicity, and supergale-to-gale invariance (`PaperLib.Computability.effectiveHausdorffDimIn_eq_sInf_gale`, `PaperLib.Computability.effectivePackingDimIn_eq_sInf_gale`).
2. **Mayordomo's Kolmogorov complexity characterization**: `PaperLib.Computability.effectiveHausdorffDim_eq_liminf_prefixComplexity` and `PaperLib.Computability.effectivePackingDim_eq_limsup_prefixComplexity`.
3. **Extremal values and join bounds**: Computable ($0$), Martin-Löf random ($1$), non-MLR dimension-$1$, and parity-join bounds.

**Public declarations** (extracted from source; the module docstring lists none)

`effectiveHausdorffDimIn`, `effectiveHausdorffDim`, `effectivePackingDimIn`, `effectivePackingDim`, `effectiveHausdorffDimIn_nonneg`, `effectivePackingDimIn_nonneg`, `effectiveHausdorffDimIn_le_packingDimIn`, `effectivePackingDimIn_le_one`, `effectiveHausdorffDimIn_le_one`, `effectiveHausdorffDim_nonneg`, `effectivePackingDim_nonneg`, `effectiveHausdorffDim_le_packingDim`, `effectivePackingDim_le_one`, `effectiveHausdorffDim_le_one`, `effectiveHausdorffDimIn.of_turingReducible`, `effectivePackingDimIn.of_turingReducible`, `effectiveHausdorffDimIn_le_effectiveHausdorffDim`, `effectivePackingDimIn_le_effectivePackingDim`, `effectiveHausdorffDimIn_eq_sInf_gale`, `effectivePackingDimIn_eq_sInf_gale`, `effectiveHausdorffDim_le_liminf_prefixComplexity`, `effectivePackingDim_le_limsup_prefixComplexity`, `liminf_prefixComplexity_le_effectiveHausdorffDim`, `limsup_prefixComplexity_le_effectivePackingDim`, `effectiveHausdorffDim_eq_liminf_prefixComplexity`, `effectivePackingDim_eq_limsup_prefixComplexity`, `ComputableIn.effectivePackingDimIn_eq_zero`, `ComputableIn.effectiveHausdorffDimIn_eq_zero`, `Computable.effectivePackingDim_eq_zero`, `Computable.effectiveHausdorffDim_eq_zero`, `IsMartinLofRandom.effectiveHausdorffDim_eq_one`, `IsMartinLofRandom.effectivePackingDim_eq_one`, `exists_not_isMartinLofRandom_and_effectiveHausdorffDim_eq_one`, `effectiveHausdorffDim_le_two_mul_effectiveHausdorffDim_joinSeq`, `effectiveHausdorffDim_right_le_two_mul_effectiveHausdorffDim_joinSeq`, `effectiveHausdorffDim_joinSeq_ge_half_left`, `effectiveHausdorffDim_joinSeq_ge_half_right`, `effectiveHausdorffDim_joinSeq_le_add_packing_right`, `effectiveHausdorffDim_joinSeq_le_add_packing_left`, `effectiveHausdorffDim_joinSeq_le_min` …

**Literature-linked results**

- *theorem, exact match* — Bounds 0 ≤ dim^O ≤ Dim^O ≤ 1, Turing antitonicity, equivalence of supergale and gale infima, Mayordomo's liminf K(X↾n)/n theorem and Athreya–Hitchcock–Lutz–Mayordomo's limsup K(X↾n)/n theorem, existence of non-MLR dimension-1 sequences, and join dimension inequalities. (14 declarations; Mayordomo 2002; Athreya, Hitchcock, Lutz & Mayordomo 2007; Staiger 1993; Lutz 2003)

**Sources**: [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Shen, Uspensky & Vereshchagin 2017](https://doi.org/10.1090/surv/220), *Kolmogorov Complexity and Algorithmic Randomness*; [Lutz 2003](https://doi.org/10.1016/s0890-5401(03)00187-1), *The dimensions of individual strings and sequences*; [Athreya, Hitchcock, Lutz & Mayordomo 2007](https://doi.org/10.1137/s0097539703446912), *Effective Strong Dimension in Algorithmic Information and Computational Complexity*; [Mayordomo 2002](https://doi.org/10.1016/s0020-0190(02)00343-5), *A Kolmogorov complexity characterization of constructive Hausdorff dimension*; [Staiger 1993](https://doi.org/10.1006/inco.1993.1017), *Kolmogorov Complexity and Hausdorff Dimension*; [Hitchcock 2004](https://doi.org/10.1007/s00224-004-1122-1), *Correspondence Principles for Effective Dimensions*


### Kolmogorov–Loveland Randomness and Inclusion in Computable Randomness

`PaperLib.Computability.AlgorithmicRandomness.Relativized.KolmogorovLoveland` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/Relativized/KolmogorovLoveland.lean) · 65 public theorems · 23 definitions · 1,474 lines

This module develops nonmonotonic (Kolmogorov–Loveland) betting strategies, Kolmogorov–Loveland randomness ($\mathrm{KLR}^O$) and computable randomness ($\mathrm{CR}^O$) relative to an oracle `O : ℕ → Bool`, realized capital and prefix-free cut conservation, and the inclusions $\mathrm{MLR}^O \subseteq \mathrm{KLR}^O \subseteq \mathrm{CR}^O$:

- **Valid scan histories and non-contiguous cylinders**: `PaperLib.Computability.IsScanHistory`, `PaperLib.Computability.primrecPred_isScanHistory`, `PaperLib.Computability.scanCylinder`, `PaperLib.Computability.isOpen_scanCylinder`, `PaperLib.Computability.measurableSet_scanCylinder`, and `PaperLib.Computability.fairCoinMeasure_scanCylinder`.
- **Nonmonotonic KL strategies, $\mathrm{KLR}^O$, and $\mathrm{CR}^O$**: `PaperLib.Computability.IsKLBetStrategyIn`, `PaperLib.Computability.klPlay`, `PaperLib.Computability.SucceedsKL`, `PaperLib.Computability.IsKLRandomIn`, `PaperLib.Computability.IsKLRandom`, `PaperLib.Computability.IsRationalMartingale`, `PaperLib.Computability.IsComputableRandomIn`, `PaperLib.Computability.IsComputableRandom`, and `PaperLib.Computability.IsKLRandomIn.isComputableRandomIn` ($\mathrm{KLR}^O \subseteq \mathrm{CR}^O$).
- **Realized capital, cut conservation, and $\mathrm{MLR}^O \subseteq \mathrm{KLR}^O$**: `PaperLib.Computability.realizedCapital`, `PaperLib.Computability.mem_klPlay_iff`, `PaperLib.Computability.sum_two_inv_pow_mul_le_of_isPrefixFree`, `PaperLib.Computability.IsMartinLofRandomIn.isKLRandomIn`, `PaperLib.Computability.IsMartinLofRandom.isKLRandom`, and `PaperLib.Computability.not_isKLRandomIn_of_computableIn`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsScanHistory`, `primrecPred_isScanHistory`, `scanCylinder`, `scanCylinder_eq_biUnion_constrainedWords`, `isOpen_scanCylinder`, `measurableSet_scanCylinder`, `fairCoinMeasure_scanCylinder`, `exists_isScanHistory`, `exists_not_isScanHistory`, `IsKLBetStrategyIn`, `IsKLBetStrategyIn.of_turingReducible`, `klPlay`, `isScanHistory_of_mem_klPlay`, `nonneg_of_mem_klPlay`, `SucceedsKL`, `succeedsKL_iff_forall_dom`, `IsKLRandomIn`, `IsKLRandomIn.of_turingReducible`, `IsKLRandom`, `isKLRandomIn_const_false_iff`, `IsKLRandomIn.isKLRandom`, `IsRationalMartingale`, `IsComputableRandomIn`, `IsComputableRandomIn.of_turingReducible`, `IsComputableRandom`, `isComputableRandomIn_const_false_iff`, `IsComputableRandomIn.isComputableRandom`, `IsKLRandomIn.isComputableRandomIn`, `realizedCapital`, `mem_klPlay_iff`, `sum_two_inv_pow_mul_le_of_isPrefixFree`, `IsMartinLofRandomIn.isKLRandomIn`, `IsMartinLofRandom.isKLRandom`, `not_isKLRandomIn_of_computableIn`, `not_isKLRandomIn_self`, `exists_isKLRandomIn`, `exists_not_isKLRandomIn`, `not_isComputableRandomIn_of_computableIn`, `exists_isComputableRandomIn`, `exists_not_isComputableRandomIn` …

**Literature-linked results**

- *theorem, exact match* — Measure of non-contiguous scan cylinders, prefix-free capital conservation inequality, and the fundamental inclusions MLR^O ⊆ KLR^O ⊆ CR^O. (9 declarations; Muchnik, Semenov & Uspensky 1998; Merkle, Miller, Nies et al. 2006; Schnorr 1971; Downey & Hirschfeldt 2010)

**Sources**: [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Schnorr 1971](https://doi.org/10.1007/bfb0112458), *Zufälligkeit und Wahrscheinlichkeit*; [Shen, Uspensky & Vereshchagin 2017](https://doi.org/10.1090/surv/220), *Kolmogorov Complexity and Algorithmic Randomness*; [Muchnik, Semenov & Uspensky 1998](https://doi.org/10.1016/s0304-3975(98)00069-3), *Mathematical metaphysics of randomness*; [Merkle, Miller, Nies et al. 2006](https://doi.org/10.1016/j.apal.2005.06.011), *Kolmogorov–Loveland randomness and stochasticity*


### Bijection, Shift Invariance, and the Open van Lambalgen Question for KL Randomness

`PaperLib.Computability.AlgorithmicRandomness.Relativized.KolmogorovLovelandInvariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/Relativized/KolmogorovLovelandInvariance.lean) · 6 public theorems · 6 definitions · 652 lines

This module proves invariance of relativized Kolmogorov–Loveland randomness ($\mathrm{KLR}^O$) under $O$-computable equivalences, $O$-computable bijections, and left coordinate shifts, and records the open van Lambalgen conjecture for Kolmogorov–Loveland randomness:

- `PaperLib.Computability.IsKLRandomIn.comp_equiv`, `PaperLib.Computability.isKLRandomIn_comp_equiv_iff`, `PaperLib.Computability.IsKLRandomIn.comp_bijective`: precomposing `X : ℕ → Bool` with any `O`-computable bijection `π : ℕ → ℕ` preserves `IsKLRandomIn O`.
- `PaperLib.Computability.IsKLRandomIn.shift`: shifting coordinates by `n ↦ n + 1` preserves `IsKLRandomIn O`.
- `PaperLib.Computability.KolmogorovLovelandVanLambalgenConjecture`, `PaperLib.Computability.kolmogorovLovelandVanLambalgenConjecture_def`, `PaperLib.Computability.kolmogorovLovelandVanLambalgenConjecture_iff`: the open question whether van Lambalgen's theorem holds for Kolmogorov–Loveland randomness.

**Public declarations** (extracted from source; the module docstring lists none)

`IsKLRandomIn.comp_equiv`, `isKLRandomIn_comp_equiv_iff`, `IsKLRandomIn.comp_bijective`, `IsKLRandomIn.shift`, `KolmogorovLovelandVanLambalgenConjecture`

**Literature-linked results**

- *theorem, exact match* — Invariance of relativized Kolmogorov–Loveland randomness under O-computable permutations/bijections of ℕ and left coordinate shift n ↦ n + 1. (4 declarations; Muchnik, Semenov & Uspensky 1998; Merkle, Miller, Nies et al. 2006; Merkle 2003; Downey & Hirschfeldt 2010)
- *theorem, exact match* — Open question whether van Lambalgen's theorem holds for Kolmogorov–Loveland randomness (Merkle–Miller–Nies–Reimann–Stephan 2005/2006; cf. Diamondstone–Greenberg–Turetsky 2013). (1 declaration; Merkle, Miller, Nies et al. 2006; Diamondstone, Greenberg & Turetsky 2013)

**Sources**: [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Muchnik, Semenov & Uspensky 1998](https://doi.org/10.1016/s0304-3975(98)00069-3), *Mathematical metaphysics of randomness*; [Merkle, Miller, Nies et al. 2006](https://doi.org/10.1016/j.apal.2005.06.011), *Kolmogorov–Loveland randomness and stochasticity*; [Merkle 2003](https://doi.org/10.2178/jsl/1067620192), *The Kolmogorov-Loveland stochastic sequences are not closed under selecting subsequences*; [Diamondstone, Greenberg & Turetsky 2013](https://doi.org/10.1142/9789814449274_0006), *A van Lambalgen theorem for Demuth randomness*


### Right-Shift, Generalized-Join Equivalence, and Join Theorem for Kolmogorov–Loveland Randomness

`PaperLib.Computability.AlgorithmicRandomness.Relativized.KolmogorovLovelandJoin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/Relativized/KolmogorovLovelandJoin.lean) · 11 public theorems · 20 definitions · 1,499 lines

This module establishes right-shift invariance, generalized-join equivalences, and the relativized Merkle–Miller–Nies–Reimann–Stephan generalized-join theorem for Kolmogorov–Loveland randomness ($\mathrm{KLR}^O$):

- `PaperLib.Computability.IsKLRandomIn.of_shift`, `PaperLib.Computability.isKLRandomIn_shift_iff`, `PaperLib.Computability.isKLRandomIn_shift_add_iff`: right and arbitrary constant coordinate shifts preserve `IsKLRandomIn O`.
- `PaperLib.Computability.IsKLRandomIn.generalizedJoin_of_finite_compl`, `PaperLib.Computability.isKLRandomIn_generalizedJoin_iff`: for any infinite computable set `Z : Set ℕ`, `IsKLRandomIn X (generalizedJoin Z A B)` reduces to `IsKLRandomIn X B` when `Zᶜ` is finite and to `IsKLRandomIn X (joinSeq A B)` when `Zᶜ` is infinite.
- `PaperLib.Computability.IsKLRandomIn.joinSeq_of_klRandomIn_joinSeq`, `PaperLib.Computability.IsKLRandomIn.generalizedJoin_of_klRandomIn_joinSeq`, `PaperLib.Computability.IsKLRandom.joinSeq_of_klRandomIn`, `PaperLib.Computability.exists_isKLRandomIn_joinSeq`, `PaperLib.Computability.exists_isKLRandom_joinSeq`, `PaperLib.Computability.not_isKLRandomIn_joinSeq_self`: relativized Merkle–Miller–Nies–Reimann–Stephan join theorems and separation witnesses (`KolmogorovLovelandJoin.tex`, `\label{sec:kl-join}`, `\label{prop:kl-shift-and-genjoin}`, `\label{thm:kl-mmnrs-join}`).

**Public declarations** (extracted from source; the module docstring lists none)

`IsKLRandomIn.of_shift`, `isKLRandomIn_shift_iff`, `isKLRandomIn_shift_add_iff`, `IsKLRandomIn.generalizedJoin_of_finite_compl`, `isKLRandomIn_generalizedJoin_iff`, `IsKLRandomIn.joinSeq_of_klRandomIn_joinSeq`, `IsKLRandomIn.generalizedJoin_of_klRandomIn_joinSeq`, `IsKLRandom.joinSeq_of_klRandomIn`, `exists_isKLRandomIn_joinSeq`, `exists_isKLRandom_joinSeq`, `not_isKLRandomIn_joinSeq_self`

**Literature-linked results**

- *theorem, exact match* — Two-sided shift invariance, reduction of generalized computable-set joins to parity joins, and the easy/join direction of van Lambalgen's theorem for Kolmogorov–Loveland randomness (Merkle–Miller–Nies–Reimann–Stephan). (9 declarations; Merkle, Miller, Nies et al. 2006; Muchnik, Semenov & Uspensky 1998; Downey & Hirschfeldt 2010; Nies 2009)

**Sources**: [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Merkle, Miller, Nies et al. 2006](https://doi.org/10.1016/j.apal.2005.06.011), *Kolmogorov–Loveland randomness and stochasticity*; [Muchnik, Semenov & Uspensky 1998](https://doi.org/10.1016/s0304-3975(98)00069-3), *Mathematical metaphysics of randomness*


### Relativized Left-C.E. Functions, $s$-Gales, and Domination

`PaperLib.Computability.AlgorithmicRandomness.Relativized.SGale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/Relativized/SGale.lean) · 74 public theorems · 14 definitions · 1,370 lines

Relativized left-computably enumerable functions, $s$-gales and $s$-supergales, and left-c.e. rational-exponent gale domination on `ℕ → Bool`:

1. **Relativized left-c.e. functions (`PaperLib.Computability.IsLeftCEIn`)**: Real-valued functions on `[Primcodable α]` with `REPredIn {seqOracle O}` strict lower cuts, closure under sums, positive rational scaling, computable precomposition, monotone computable rational approximation, and countable exponential sums.
2. **$s$-Gales, $s$-supergales, and strong success**: `PaperLib.Computability.IsSGale`, `PaperLib.Computability.IsSSupergale`, `PaperLib.Computability.IsCESGaleIn`, `PaperLib.Computability.IsCESSupergaleIn`, `PaperLib.Computability.StronglySucceedsOn`, rescaling between $s$-(super)gales and tree (super)martingales, and the level-$n$ weighted sum bound.
3. **Gale lift and left-c.e. gale domination**: `PaperLib.Computability.galeLift`, counterexample to same-exponent left-c.e. preservation (`PaperLib.Computability.exists_isCESSupergale_galeLift_not_isLeftCE`), and pointwise domination by an $O$-left-c.e. $q'$-gale for every rational `q' > q` (`PaperLib.Computability.IsCESSupergaleIn.exists_isCESGaleIn_dominating_of_lt`).

**Public declarations** (extracted from source; the module docstring lists none)

`IsLeftCEIn`, `isLeftCEIn_const_false_iff`, `IsLeftCE.isLeftCEIn`, `IsLeftCEIn.of_turingReducible`, `isLeftCEIn_ratCast`, `IsLeftCEIn.comp_computableIn`, `IsLeftCEIn.comp`, `isLeftCEIn_const_rat`, `IsLeftCEIn.add`, `IsLeftCEIn.rat_mul_of_pos`, `IsLeftCEIn.rat_mul_of_nonneg`, `isLeftCEIn_of_tendsto_computableIn_rat`, `rePredIn_gt_rat_of_isLeftCEIn`, `shiftNum`, `low2PowQ`, `IsSGale`, `IsSSupergale`, `isSGale_one_iff`, `isSSupergale_one_iff`, `IsSSupergale.mono_exp`, `IsSSupergale.add`, `IsSGale.add`, `IsSSupergale.smul_of_nonneg`, `IsSGale.smul_of_nonneg`, `IsCESGaleIn`, `IsCESSupergaleIn`, `IsCESSupergaleIn.mono_exp`, `IsCESSupergaleIn.of_turingReducible`, `IsCESGaleIn.of_turingReducible`, `StronglySucceedsOn`, `StronglySucceedsOn.succeedsOn`, `StronglySucceedsOn.mono_const_mul`, `StronglySucceedsOn.mono`, `IsMartingale.to_isSGale`, `IsSSupergale.to_isSupermartingale`, `IsSSupergale.sum_two_rpow_neg_mul_le`, `galeLift`, `IsSSupergale.le_and_isSGale_galeLift`, `IsSSupergale.le_galeLift`, `IsSSupergale.isSGale_galeLift` …

**Literature-linked results**

- *theorem, exact match* — Rescaling between s-(super)gales and (super)martingales, Kraft-type weighted level bound, exact supergale-to-gale lift, failure of same-exponent left-c.e. preservation under exact lifting, and Hitchcock's left-c.e. s'-gale domination theorem for any rational s' > s. (11 declarations; Lutz 2003; Hitchcock 2004; Athreya, Hitchcock, Lutz & Mayordomo 2007; Downey & Hirschfeldt 2010)

**Sources**: [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Schnorr 1971](https://doi.org/10.1007/bfb0112458), *Zufälligkeit und Wahrscheinlichkeit*; [Lutz 2003](https://doi.org/10.1016/s0890-5401(03)00187-1), *The dimensions of individual strings and sequences*; [Athreya, Hitchcock, Lutz & Mayordomo 2007](https://doi.org/10.1137/s0097539703446912), *Effective Strong Dimension in Algorithmic Information and Computational Complexity*; [Hitchcock 2004](https://doi.org/10.1007/s00224-004-1122-1), *Correspondence Principles for Effective Dimensions*


### Parity Joins, Generalized Joins, and van Lambalgen's Theorem

`PaperLib.Computability.AlgorithmicRandomness.Relativized.VanLambalgen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/Relativized/VanLambalgen.lean) · 56 public theorems · 19 definitions · 1,496 lines

This module develops parity and generalized computable-set joins on binary Cantor space `ℕ → Bool`, proves fair-coin product measure preservation for the parity join, and proves van Lambalgen's theorem characterizing Martin-Löf randomness of a join `joinSeq A B`:

1. **Parity join and generalized computable-set join**: `joinSeq A B` interleaves `A` on even coordinates and `B` on odd coordinates, with coordinate projections `PaperLib.Computability.evenHalf` and `PaperLib.Computability.oddHalf`, set-join correspondence `PaperLib.Computability.seqToSet_joinSeq`, and Turing equivalence `PaperLib.Computability.seqOracle_joinSeq_turingEquivalent`. More generally, for any `Z : Set ℕ`, `PaperLib.Computability.rankInSet Z n` counts elements of `Z` strictly below `n`, and `PaperLib.Computability.generalizedJoin Z A B` places `B` along `Z` and `A` along `Zᶜ`, preserving computability whenever `Z` is computable (`ComputablePred.computableIn_generalizedJoin`).
2. **Measure preservation and swap invariance**: `PaperLib.Computability.measurePreserving_joinSeq` proves that `(A, B) ↦ joinSeq A B` preserves `fairCoinMeasure.prod fairCoinMeasure` into `fairCoinMeasure`, and `PaperLib.Computability.isMartinLofRandom_joinSeq_comm` proves `IsMartinLofRandom (joinSeq A B) ↔ IsMartinLofRandom (joinSeq B A)` via parity swapping.
3. **van Lambalgen's theorem**:
- `PaperLib.Computability.IsMartinLofRandom.of_joinSeq_left` and `PaperLib.Computability.IsMartinLofRandom.relativized_of_joinSeq` prove that if `joinSeq A B` is Martin-Löf random, then `A` is Martin-Löf random and `B` is Martin-Löf random relative to `A` via stage-trimmed oracle-prefix enumeration.
- `PaperLib.Computability.IsMartinLofRandom.joinSeq` proves the converse by Fubini/Tonelli integration and Markov's inequality on cylinder slices.
- `PaperLib.Computability.van_lambalgen_iff`, `PaperLib.Computability.IsMartinLofRandom.relativized_swap`, and `PaperLib.Computability.van_lambalgen_generalizedJoin_iff` establish the full characterization, swap symmetry, generalized-join equivalence, and non-vacuity and separation witnesses.

**Main declarations**

- `joinSeq`, `PaperLib.Computability.evenHalf`, `PaperLib.Computability.oddHalf`, `PaperLib.Computability.seqToSet_joinSeq`, `PaperLib.Computability.seqOracle_joinSeq_turingEquivalent`: parity join on `ℕ → Bool`, coordinate projections, and Turing equivalence with `PFun.turingJoin`.
- `PaperLib.Computability.rankInSet`, `PaperLib.Computability.generalizedJoin`, `PaperLib.Computability.rankInSet_nth`, `PaperLib.Computability.generalizedJoin_nth_mem`, `PaperLib.Computability.generalizedJoin_nth_compl`, `ComputablePred.computable_rankInSet`, `ComputablePred.computableIn_generalizedJoin`: ranking function and generalized join along an arbitrary set `Z : Set ℕ`.
- `PaperLib.Computability.evenWord`, `PaperLib.Computability.oddWord`, `PaperLib.Computability.interleaveWord`, `PaperLib.Computability.measurePreserving_joinSeq`, `PaperLib.Computability.measurePreserving_joinSeq_swap`, `PaperLib.Computability.isMartinLofRandom_joinSeq_comm`: word splitting/interleaving, fair-coin product measure preservation, and parity-swap invariance.
- `PaperLib.Computability.IsMartinLofRandom.of_joinSeq_left`, `PaperLib.Computability.IsMartinLofRandom.relativized_of_joinSeq`, `PaperLib.Computability.IsMartinLofRandom.joinSeq`, `PaperLib.Computability.van_lambalgen_iff`, `PaperLib.Computability.IsMartinLofRandom.relativized_swap`, `PaperLib.Computability.van_lambalgen_generalizedJoin_iff`: van Lambalgen's theorem and corollaries.

**Literature-linked results**

- *theorem, exact match* — van Lambalgen's theorem: A ⊕ B is Martin-Löf random iff A is Martin-Löf random and B is A-Martin-Löf random, together with symmetry of relative randomness and extension to generalized computable-set joins. (12 declarations; van Lambalgen 1990; van Lambalgen 1987; Downey & Hirschfeldt 2010; Nies 2009)

**Sources**: [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Shen, Uspensky & Vereshchagin 2017](https://doi.org/10.1090/surv/220), *Kolmogorov Complexity and Algorithmic Randomness*; [van Lambalgen 1990](https://doi.org/10.2307/2274480), *The axiomatization of randomness*; [van Lambalgen 1987](https://doi.org/10.1017/s0022481200029728), *Von Mises' definition of random sequences reconsidered*


### Schnorr–Levin Theorem, Chaitin's Divergence Theorem, and Plain-Complexity Oscillation

`PaperLib.Computability.AlgorithmicRandomness.Schnorr` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/Schnorr.lean) · 57 public theorems · 6 definitions · 937 lines

Prefix-free Kolmogorov complexity characterizations of Martin-Löf randomness on binary Cantor space `ℕ → Bool` (`Computability.IsPrefixComplexRandom`, `Computability.prefixDeficiencyTest`, the Schnorr–Levin equivalence, and Chaitin's prefix-complexity divergence theorem), together with upper-semicomputability (`REPred`) of conditional and unconditional $K$ and $C$, Martin-Löf's universal plain-complexity prefix oscillation theorem, and logarithmic plain-complexity lower bounds for Martin-Löf random sequences.

**Main declarations**

- `Computability.IsPrefixComplexRandom`, `Computability.isPrefixComplexRandom_iff_tsub`, `Computability.isPrefixComplexRandom_iff_bddAbove_tsub`, `Computability.isPrefixComplexRandom_iff_real`, `Computability.isPrefixComplexRandom_iff_bddAbove_sub`, `Computability.prefixDeficiencyTest`, `Computability.isMartinLofTest_prefixDeficiencyTest`, `Computability.isMartinLofRandom_iff_isPrefixComplexRandom`, `Computability.isMartinLofRandom_iff_exists_tsub_prefixComplexity_le`, `Computability.schnorr_levin_tfae`.
- `Computability.rePred_prefixComplexity_lt`, `Computability.rePred_prefixComplexity_le`, `Computability.rePred_plainComplexity_lt`, `Computability.rePred_plainComplexity_le`.
- `Computability.finite_prefixComplexity_prefixWord_le_add_of_isMartinLofRandom`, `Computability.isMartinLofRandom_iff_forall_finite_prefixComplexity_prefixWord_le_add`, `Computability.isMartinLofRandom_iff_forall_exists_add_le_prefixComplexity_prefixWord`, `Computability.isMartinLofRandom_iff_tendsto_prefixComplexity_sub_atTop`, `Computability.isMartinLofRandom_iff_tendsto_real_prefixComplexity_sub_atTop`, `Computability.chaitin_divergence_tfae`.
- `Computability.frequently_plainComplexity_prefixWord_add_le`, `Computability.not_exists_forall_le_plainComplexity_prefixWord`, `Computability.exists_le_plainComplexity_add_two_mul_prefixComplexityNat_of_isMartinLofRandom`, `Computability.exists_le_plainComplexity_add_four_mul_log2_of_isMartinLofRandom`.

**Sources**: [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Li & Vitányi 2019](https://doi.org/10.1007/978-3-030-11298-1), *An Introduction to Kolmogorov Complexity and Its Applications*; [Schnorr 1972](https://doi.org/10.1145/800152.804910), *The process complexity and effective random tests*; [Zvonkin & Levin 1970](https://doi.org/10.1070/rm1970v025n06abeh001269), *The complexity of finite objects and the development of the concepts of information and randomness by means of the theory of algorithms*


### Schnorr Randomness and Total Solovay Tests

`PaperLib.Computability.AlgorithmicRandomness.SchnorrRandom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/SchnorrRandom.lean) · 61 public theorems · 13 definitions · 1,307 lines

This module develops Schnorr tests, Schnorr randomness, finite cylinder-list unions, total Solovay tests, and the Downey–Griffiths characterization of Schnorr randomness via total Solovay tests on binary Cantor space `ℕ → Bool` under standard Lean axioms:

- **Schnorr tests and Schnorr randomness**: `Computability.IsSchnorrTest` refines `Computability.IsMartinLofTest` by requiring a uniformly computable rational approximation family `μ : ℕ → ℕ → ℚ` satisfying `|(fairCoinMeasure (V m)).toReal - μ m k| ≤ 2 ^ (-k)` for all `m, k : ℕ`. `Computability.IsSchnorrRandom` defines Schnorr randomness as avoidance of `⋂ m : ℕ, V m` for every Schnorr test `V`, proving that Martin-Löf randomness implies Schnorr randomness, no computable sequence is Schnorr random, and Schnorr randomness has fair-coin measure `1`.
- **Total Solovay tests**: `Computability.cylinderListSet L` denotes the clopen union `⋃ σ ∈ L, PiNat.wordCylinder σ`, `Computability.IsTotalSolovayTest S` requires `Computable S` together with summability of `n ↦ (fairCoinMeasure (cylinderListSet (S n))).toReal` and `cauchyRepReal.IsComputablePoint` of its sum, and `Computability.CapturesTotalSolovay S X` records infinitely-often capture `∃ᶠ n in Filter.atTop, X ∈ cylinderListSet (S n)`.
- **Downey–Griffiths characterization theorem and witnesses**: `Computability.isSchnorrRandom_iff_forall_totalSolovay` proves under standard Lean axioms that `X : ℕ → Bool` is Schnorr random if and only if no total Solovay test captures `X`, accompanied by positive and negative witnesses for Schnorr tests, total Solovay tests, and Schnorr random sequences.

**Main declarations**

- `Computability.IsSchnorrTest`, `Computability.isSchnorrTest_def`, `Computability.isSchnorrTest_iff`, `Computability.IsSchnorrTest.isMartinLofTest`, `Computability.IsSchnorrTest.isComputableMap_measure`, `Computability.IsSchnorrTest.isComputablePoint_measure`, `Computability.IsSchnorrTest.isComputablePoint_tsum_measure`.
- `Computability.IsSchnorrRandom`, `Computability.isSchnorrRandom_def`, `Computability.isSchnorrRandom_iff`, `Computability.not_isSchnorrRandom_iff`, `Computability.IsMartinLofRandom.isSchnorrRandom`, `Computability.not_isSchnorrRandom_of_computable`, `Computability.countable_isSchnorrTest`, `Computability.ae_isSchnorrRandom`, `Computability.fairCoinMeasure_isSchnorrRandom`.
- `Computability.cylinderListSet`, `Computability.cylinderListSet_def`, `Computability.mem_cylinderListSet_iff`, `Computability.cylinderListMeasureRat`, `Computability.IsTotalSolovayTest`, `Computability.isTotalSolovayTest_def`, `Computability.isTotalSolovayTest_iff`, `Computability.IsTotalSolovayTest.computable`, `Computability.IsTotalSolovayTest.summable_measure`, `Computability.IsTotalSolovayTest.isComputablePoint_tsum`, `Computability.IsTotalSolovayTest.isSolovayTest`, `Computability.CapturesTotalSolovay`, `Computability.capturesTotalSolovay_def`, `Computability.capturesTotalSolovay_iff`.
- `Computability.isSchnorrRandom_iff_forall_totalSolovay`, `Computability.not_isSchnorrRandom_iff_exists_totalSolovay`.
- `Computability.exists_isSchnorrTest`, `Computability.exists_not_isSchnorrTest`, `Computability.exists_isMartinLofTest_not_isSchnorrTest`, `Computability.exists_isTotalSolovayTest`, `Computability.exists_not_isTotalSolovayTest`, `Computability.exists_capturesTotalSolovay`, `Computability.exists_not_capturesTotalSolovay`, `Computability.exists_isSchnorrRandom`, `Computability.exists_not_isSchnorrRandom`.

**Sources**: [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Schnorr 1971](https://doi.org/10.1007/bfb0112458), *Zufälligkeit und Wahrscheinlichkeit*; [Downey & Griffiths 2004](https://doi.org/10.2178/jsl/1082418542), *Schnorr randomness*


### Binary Stream Operations, Cylinder Scaling, and Semimeasures

`PaperLib.Computability.AlgorithmicRandomness.Semimeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/Semimeasure.lean) · 83 public theorems · 10 definitions · 809 lines

This module develops shift and interleaving transformations on binary Cantor space `ℕ → Bool`, measure-preserving and cylinder-scaling identities for `Computability.fairCoinMeasure`, and binary tree semimeasures, cylinder probability measures, left-c.e. semimeasures, supermartingale duality, and countable convex mixtures on `List Bool`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) on top of `PaperLib.Computability.AlgorithmicRandomness.Basic` and `PaperLib.Computability.AlgorithmicRandomness.TreeMartingale`.

**Main definitions**

- `Computability.zeroStream`, `Computability.dropStream`: constant all-`false` binary stream and `n`-step tail shift on `ℕ → Bool`.
- `Computability.interleaveStreams`, `Computability.evenStream`, `Computability.oddStream`, `Computability.interleaveEquiv`: parity interleaving, even/odd coordinate projections, and the canonical product equivalence `(ℕ → Bool) × (ℕ → Bool) ≃ (ℕ → Bool)`.
- `Computability.IsSemimeasure`, `Computability.IsCylinderProbMeasure`, `Computability.IsCESemimeasure`: binary tree semimeasures, cylinder probability measures, and left-c.e. semimeasures on `List Bool`.
- `Computability.mixtureSemimeasure`: countable weighted mixture `∑' i : ℕ, w i * ν i x` on `List Bool`.

**Main results**

- `Computability.dropStream_prependWord`, `Computability.prependWord_dropStream_of_mem_wordCylinder`, `Computability.prependWord_prefixWord_dropStream`, `Computability.measurable_dropStream`, `Computability.measurable_evenStream`, `Computability.measurable_oddStream`, `Computability.measurable_interleaveStreams`: shift-prepend calculus and Borel measurability.
- `Computability.fairCoinMeasure_map_dropStream`, `Computability.fairCoinMeasure_preimage_dropStream`, `Computability.fairCoinMeasure_real_preimage_dropStream`, `Computability.fairCoinMeasure_inter_wordCylinder_eq`, `Computability.fairCoinMeasure_real_inter_wordCylinder_eq`, `Computability.two_inv_pow_mul_fairCoinMeasure_preimage_prependWord_le`, `Computability.two_inv_pow_mul_fairCoinMeasure_real_preimage_prependWord_le`, `Computability.fairCoinMeasure_prod_map_interleaveStreams`, `Computability.fairCoinMeasure_preimage_interleaveStreams`, `Computability.fairCoinMeasure_real_preimage_interleaveStreams`: shift invariance, cylinder-prefix scaling, and product-interleaving invariance of `Computability.fairCoinMeasure`.
- `Computability.isSemimeasure_iff_isSupermartingale`, `Computability.isCylinderProbMeasure_iff_isMartingale`, `Computability.IsSemimeasure.anti_prefix`, `Computability.IsSemimeasure.sum_stringsOfLength_le_nil`, `Computability.IsCylinderProbMeasure.sum_stringsOfLength_eq_one`, `Computability.IsSemimeasure.summable_prefixFree`, `Computability.IsSemimeasure.tsum_prefixFree_le_nil`: supermartingale/martingale duality, prefix antitonicity, level-sum bounds, and Ville-type prefix-free cut inequalities.
- `Computability.summable_mixtureSemimeasure`, `Computability.isSemimeasure_mixtureSemimeasure`, `Computability.isCylinderProbMeasure_mixtureSemimeasure`, `Computability.mul_le_mixtureSemimeasure`, `Computability.isCylinderProbMeasure_measureReal_wordCylinder`, `Computability.isCylinderProbMeasure_two_inv_pow_length`, `Computability.isCESemimeasure_two_inv_pow_length`, `Computability.isCESemimeasure_two_inv_pow_length_succ`, `Computability.not_isCylinderProbMeasure_two_inv_pow_length_succ`, `Computability.exists_isCylinderProbMeasure`, `Computability.exists_isCESemimeasure_not_isCylinderProbMeasure`, `Computability.exists_not_isSemimeasure`: closure and dominance of countable convex mixtures, induced cylinder probability measures, dyadic benchmarks, and separation witnesses.

**Sources**: [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Li & Vitányi 2019](https://doi.org/10.1007/978-3-030-11298-1), *An Introduction to Kolmogorov Complexity and Its Applications*


### Bottom-Up Supermartingale Envelopes and Levin's Optimal Left-C.E. Supermartingale

`PaperLib.Computability.AlgorithmicRandomness.Supermartingale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/Supermartingale.lean) · 65 public theorems · 10 definitions · 818 lines

Flags: 1 formalization caveat

Bottom-up rational tree-supermartingale envelopes, universal enumeration of root-bounded left-c.e. supermartingales, and Levin's multiplicatively optimal left-c.e. supermartingale on `List Bool`:

- **Bottom-up operator and horizon-$N$ envelope**: `Computability.bottomUpEnvelopeAux` ($\mathcal{B}(t, r, \sigma)$) and `Computability.horizonSuperEnvelope` ($\widehat{t}_N$), with tree-supermartingale structure, domination when $t(\sigma) \le 0$ ($|\sigma| > N$), leastness, horizon invariance ($\widehat{t}_M = \widehat{t}_N$ for $N \le M$), and computability.
- **Finite bet-table specialization**: `Computability.baseLower` ($t_L$) and `Computability.superEnvelope` ($\widehat{t}_L := \widehat{(t_L)}_{N_L}$), with computability and list-inclusion monotonicity.
- **Universal enumeration**: `Computability.stageBetPair`, `Computability.trimmedBetList`, and `Computability.enumCESupermartingale` ($d^{(e)}$), enumerating all left-c.e. supermartingales with $d(\varepsilon) \le 1$ (`Computability.exists_enumCESupermartingale_eq_of_nil_le_one`).
- **Levin's optimal left-c.e. supermartingale**: `Computability.optimalCESupermartingale` ($d_{\mathrm{univ}}(\sigma) := \sum_{e=0}^\infty 2^{-(e+1)} d^{(e)}(\sigma)$), satisfying $0 < d_{\mathrm{univ}}(\varepsilon) \le 1$ and multiplicative universality.

**Main declarations**

- `Computability.bottomUpEnvelopeAux`, `Computability.horizonSuperEnvelope`, `Computability.isSupermartingale_horizonSuperEnvelope`, `Computability.horizonSuperEnvelope_le_of_isSupermartingale`, `Computability.horizonSuperEnvelope_eq_of_le`, `Computability.computable_bottomUpEnvelopeAux`, `Computability.computable_horizonSuperEnvelope`.
- `Computability.baseLower`, `Computability.superEnvelope`, `Computability.computable_baseLower`, `Computability.isSupermartingale_superEnvelope`, `Computability.superEnvelope_mono`, `Computability.superEnvelope_le_of_isSupermartingale`, `Computability.computable_superEnvelope`.
- `Computability.stageBetPair`, `Computability.trimmedBetList`, `Computability.enumCESupermartingale`, `Computability.isCESupermartingale_enumCESupermartingale`, `Computability.exists_enumCESupermartingale_eq_of_nil_le_one`.
- `Computability.optimalCESupermartingale`, `Computability.summable_optimalCESupermartingale`, `Computability.isCESupermartingale_optimalCESupermartingale`, `Computability.optimalCESupermartingale_nil_pos`, `Computability.optimalCESupermartingale_nil_le_one`, `Computability.exists_pos_mul_le_optimalCESupermartingale`, `Computability.isMartinLofRandom_iff_not_succeedsOn_optimalCESupermartingale`, `Computability.succeedsOn_optimalCESupermartingale_iff_not_isMartinLofRandom`, `Computability.succeedsOn_optimalCESupermartingale_const_false`.

**Sources**: [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Li & Vitányi 2019](https://doi.org/10.1007/978-3-030-11298-1), *An Introduction to Kolmogorov Complexity and Its Applications*; [Zvonkin & Levin 1970](https://doi.org/10.1070/rm1970v025n06abeh001269), *The complexity of finite objects and the development of the concepts of information and randomness by means of the theory of algorithms*


### Left-C.E. Functions, Tree Supermartingales, and Ville's Prefix-Free Inequalities

`PaperLib.Computability.AlgorithmicRandomness.TreeMartingale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/TreeMartingale.lean) · 76 public theorems · 8 definitions · 799 lines

This module develops computability-theoretic and discrete probabilistic foundations for algorithmic randomness over binary strings `List Bool`, building on `Primcodable ℚ` (`Mathlib.Data.Rat.Denumerable` and `PaperLib.Computability.ComputableAnalysis.EffectiveEncoding`) and `PaperLib.Computability.KolmogorovComplexity.PrefixCode`:

- **Left-c.e. reals and functions**: `Computability.IsLeftCE` and `Computability.IsLeftCEReal` characterize functions and reals with `REPred` strict rational lower cuts, closed under computable composition, evaluation, addition, positive rational scaling, computable rational thresholds (`Computability.rePred_gt_rat_of_isLeftCE`), and monotone computable rational limits (`Computability.isLeftCE_of_tendsto_computable_rat`), with existence and separation witnesses.
- **Tree supermartingales, martingales, and Ville's inequalities**: `Computability.IsSupermartingale` and `Computability.IsMartingale` formalize nonnegative binary tree processes with closure under constants, addition, nonnegative scaling, and infinite series, path and level bounds, and Ville's prefix-free cut inequalities in `ℝ≥0∞` and `ℝ`.

**Main declarations**

- `Computability.IsLeftCE`, `Computability.IsLeftCEReal`, `Computability.isLeftCE_of_tendsto_computable_rat`, `Computability.rePred_gt_rat_of_isLeftCE`, `Computability.exists_isLeftCEReal`, `Computability.exists_not_isLeftCEReal`, `Computability.exists_isLeftCE`, `Computability.exists_not_isLeftCE`.
- `Computability.IsSupermartingale`, `Computability.IsMartingale`, `Computability.isSupermartingale_tsum`, `Computability.isMartingale_tsum`, `Computability.IsSupermartingale.sum_two_inv_pow_mul_le`, `Computability.IsSupermartingale.tsum_two_inv_pow_mul_le`, `Computability.IsSupermartingale.tsum_ennreal_two_inv_pow_mul_le`, `Computability.IsSupermartingale.tsum_ennreal_two_inv_pow_le_of_forall_ge`, `Computability.IsSupermartingale.tsum_two_inv_pow_le_of_forall_ge`, `Computability.summable_apply_of_isSupermartingale`, `Computability.summable_apply_of_isMartingale`.
- `Computability.IsCESupermartingale`, `Computability.IsCEMartingale`, `Computability.SucceedsOn`, `Computability.succeedsOn_iff_iSup_ereal_eq_top`, `Computability.succeedsOn_iff_not_bddAbove`, `Computability.succeedsOn_iff_forall_gt`, `Computability.succeedsOn_iff_forall_two_pow_gt`, `Computability.succeedsOn_iff_forall_two_pow_le`.

**Sources**: [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Williams 1991](https://doi.org/10.1017/cbo9780511813658), *Probability with Martingales*; [Schnorr 1971](https://doi.org/10.1007/bfb0112458), *Zufälligkeit und Wahrscheinlichkeit*


### Continuous Semimeasures, Computable Measures, and Levin's Universal Semimeasure

`PaperLib.Computability.AlgorithmicRandomness.UniversalSemimeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/UniversalSemimeasure.lean) · 33 public theorems · 4 definitions · 495 lines

This module develops continuous semimeasures on binary Cantor space `ℕ → Bool`, lower-semicomputable continuous semimeasures, computable probability measures on `ℕ → Bool`, and Levin's multiplicatively universal lower-semicomputable continuous semimeasure `Computability.universalSemimeasure`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Computability.IsContinuousSemimeasure`: nonnegative sub-unit functions `List Bool → ℝ` satisfying `m (w ++ [false]) + m (w ++ [true]) ≤ m w`.
- `Computability.IsLowerSemicomputableSemimeasure`: continuous semimeasures with `REPred` strict rational lower cuts.
- `Computability.IsComputableProbMeasure`: Borel probability measures on `ℕ → Bool` admitting a uniformly computable binary rational approximation to cylinder masses `μ.real [w]`.
- `Computability.universalSemimeasure`: Levin's universal lower-semicomputable continuous semimeasure `w ↦ 2⁻¹ ^ w.length * optimalCESupermartingale w`.

**Main results**

- `Computability.isContinuousSemimeasure_iff_isSupermartingale`, `Computability.IsContinuousSemimeasure.sum_stringsOfLength_le_one`, `Computability.IsContinuousSemimeasure.le_one`, `Computability.IsContinuousSemimeasure.anti_of_isPrefix`, `Computability.isContinuousSemimeasure_measureReal`: supermartingale correspondence, level-sum and unit bounds, prefix antitonicity, and realization from probability measures on `ℕ → Bool`.
- `Computability.isLowerSemicomputableSemimeasure_iff_isCESupermartingale`: equivalence between lower-semicomputable continuous semimeasures and root-bounded left-c.e. tree supermartingales.
- `Computability.IsComputableProbMeasure.isLowerSemicomputableSemimeasure`, `Computability.isComputableProbMeasure_fairCoinMeasure`, `Computability.isComputableProbMeasure_dirac_const`: computable probability measures induce lower-semicomputable continuous semimeasures, witnessed by `fairCoinMeasure` and constant Dirac point masses.
- `Computability.isContinuousSemimeasure_universalSemimeasure`, `Computability.isLowerSemicomputableSemimeasure_universalSemimeasure`, `Computability.universalSemimeasure_dominates`, `Computability.universalSemimeasure_dominates_computableProbMeasure`, `Computability.universalSemimeasure_pos`, `Computability.universalSemimeasure_le_one`: Levin's universal semimeasure is lower-semicomputable, strictly positive, bounded by `1`, and dominates every lower-semicomputable continuous semimeasure and computable probability measure.

**Sources**: [Li & Vitányi 2019](https://doi.org/10.1007/978-3-030-11298-1), *An Introduction to Kolmogorov Complexity and Its Applications*


### Universal Martin-Löf Test and Solovay's Characterization of Randomness

`PaperLib.Computability.AlgorithmicRandomness.UniversalTest` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/UniversalTest.lean) · 45 public theorems · 5 definitions · 927 lines

This module establishes Kleene-index and positive-level presentations of Martin-Löf tests, shift and cofinite-modification invariance of Martin-Löf randomness, Martin-Löf's explicit universal test via stage-trimmed effective enumeration, and Solovay's series-bounded characterization of Martin-Löf randomness on binary Cantor space `ℕ → Bool`:

- Kleene-code presentation `Computability.isUniformCEOpenSeq_iff_exists_computable_code` via `Nat.Partrec.Code.curry`, positive-level (`m ≥ 1`) test characterization `Computability.isMartinLofRandom_iff_forall_pos_test`, and coordinate-shift and cofinite-modification invariance (`Computability.IsMartinLofRandom.shift`, `Computability.isMartinLofRandom_shift_iff`, `Computability.isMartinLofRandom_congr_atTop`).
- Primitive-recursive dyadic measure-trimmed stage lists `Computability.trimmedStageList`, stage open sets `Computability.trimmedOpenSet`, and the universal Martin-Löf test `Computability.universalMLTest` dominating every Martin-Löf test up to an additive shift (`Computability.isMartinLofTest_universalMLTest`, `Computability.subset_universalMLTest_of_isMartinLofTest`, `Computability.isMartinLofRandom_iff_not_mem_universalMLTest`).
- Solovay tests `Computability.IsSolovayTest`, infinitely-often capture `Computability.CapturesSolovay`, Solovay's equivalence theorem `Computability.isMartinLofRandom_iff_forall_solovay`, and c.e. dyadic cylinder-series finiteness (`Computability.solovay_finite_of_isMartinLofRandom`, `Computability.finite_wordCylinder_of_rePred_tsum_ne_top`, `Computability.finite_prefixWord_of_rePred_tsum_ne_top`).

**Main declarations**

- `Computability.isUniformCEOpenSeq_iff_exists_computable_code`, `Computability.isMartinLofRandom_iff_forall_pos_test`, `Computability.IsMartinLofRandom.shift`, `Computability.isMartinLofRandom_shift_iff`, `Computability.isMartinLofRandom_congr_atTop`: Kleene-index and positive-level presentations and shift / cofinite-modification invariance of Martin-Löf randomness.
- `Computability.trimmedStageList`, `Computability.trimmedOpenSet`, `Computability.universalMLTest`, `Computability.isMartinLofTest_universalMLTest`, `Computability.subset_universalMLTest_of_isMartinLofTest`, `Computability.isMartinLofRandom_iff_not_mem_universalMLTest`: stage-trimmed enumeration and the universal Martin-Löf test theorem.
- `Computability.IsSolovayTest`, `Computability.CapturesSolovay`, `Computability.isMartinLofRandom_iff_forall_solovay`, `Computability.solovay_finite_of_isMartinLofRandom`, `Computability.finite_prefixWord_of_rePred_tsum_ne_top`: Solovay tests, Solovay's characterization theorem, and c.e. cylinder-series finiteness for Martin-Löf random sequences.

**Sources**: [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Zvonkin & Levin 1970](https://doi.org/10.1070/rm1970v025n06abeh001269), *The complexity of finite objects and the development of the concepts of information and randomness by means of the theory of algorithms*


### Weak $n$-Genericity and Computable Stage Approximations of Prefix-Free Complexity

`PaperLib.Computability.AlgorithmicRandomness.WeakGenericity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/WeakGenericity.lean) · 41 public theorems · 7 definitions · 729 lines

This module develops weak $n$-genericity on binary Cantor space `ℕ → Bool`, establishes existence and non-genericity of computable sequences, constructs a primitive-recursive nonincreasing stage approximation $K_s(\sigma)$ converging pointwise down to prefix-free Kolmogorov complexity $K(\sigma)$, and proves that every weakly $2$-generic sequence exhibits both low and high prefix-complexity density drops along every infinite computable set of lengths:

- Dense sets of binary strings `Computability.IsDenseStrings` and sequence meeting `Computability.MeetsStrings` via word cylinders `PiNat.wordCylinder` and initial segments `Computability.prefixWord`.
- Weak $n$-genericity `Computability.IsWeaklyGeneric`, downward monotonicity `Computability.IsWeaklyGeneric.of_le`, countability of $\Sigma^0_n(Z)$ predicates `Computability.countable_isSigma`, existence of weakly $n$-generic sequences `Computability.exists_isWeaklyGeneric` by finite-extension diagonalization, and non-genericity of computable sequences (`Computability.not_isWeaklyGeneric_of_computable`).
- Primitive-recursive nonincreasing stage approximation `Computability.prefixComplexityStage` ($K_s(\sigma)$) bounded above by $2|\sigma| + c_0$ (`Computability.prefixComplexityBoundConst`), with exact downward convergence (`Computability.prefixComplexity_le_prefixComplexityStage`, `Computability.exists_forall_prefixComplexityStage_eq`) and stage quantifier characterizations for `<` and `≤` against $K(\sigma)$.
- Density and arithmetical complexity ($\Sigma^0_1$ and $\Pi^0_1 \subseteq \Sigma^0_2$) of the low- and high-complexity prefix-density sets `Computability.lowComplexityStrings` and `Computability.highComplexityStrings`, yielding prefix-complexity density oscillations along any infinite computable set of lengths for every weakly $2$-generic sequence.

**Main declarations**

- `Computability.IsDenseStrings`, `Computability.MeetsStrings`, `Computability.meetsStrings_iff_exists_prefixWord`, `Computability.meetsStrings_iff_mem_biUnion_wordCylinder`: dense string sets and cylinder meeting.
- `Computability.IsWeaklyGeneric`, `Computability.IsWeaklyGeneric.of_le`, `Computability.countable_isSigma`, `Computability.exists_isWeaklyGeneric`, `Computability.not_isWeaklyGeneric_of_computable`, `Computability.exists_not_isWeaklyGeneric`: weak $n$-genericity, countability of $\Sigma^0_n(Z)$, existence, and computable counterexamples.
- `Computability.prefixComplexity_le_two_mul_length`, `Computability.prefixComplexityBoundConst`, `Computability.prefixComplexityStage`, `Computability.primrec₂_prefixComplexityStage`, `Computability.computable₂_prefixComplexityStage`, `Computability.prefixComplexityStage_anti`, `Computability.prefixComplexity_le_prefixComplexityStage`, `Computability.exists_forall_prefixComplexityStage_eq`, `Computability.prefixComplexity_lt_iff_exists_stage`, `Computability.lt_prefixComplexity_iff_forall_stage`, `Computability.prefixComplexity_le_iff_exists_stage`, `Computability.le_prefixComplexity_iff_forall_stage`: primitive-recursive nonincreasing stage approximation of $K$.
- `Computability.prefixComplexity_replicate_false_le`, `Computability.lowComplexityStrings`, `Computability.isDenseStrings_lowComplexityStrings`, `Computability.isSigma_one_lowComplexityStrings`, `Computability.highComplexityStrings`, `Computability.isDenseStrings_highComplexityStrings`, `Computability.isPi_one_highComplexityStrings`, `Computability.isSigma_two_highComplexityStrings`, `Computability.exists_mem_prefixComplexity_div_lt_inv_of_isWeaklyGeneric`, `Computability.exists_mem_one_sub_inv_lt_prefixComplexity_div_of_isWeaklyGeneric`: prefix-complexity density oscillations for weakly $2$-generic sequences.

**Sources**: [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Kurtz 1983](https://doi.org/10.2307/2273469), *Notions of weak genericity*


