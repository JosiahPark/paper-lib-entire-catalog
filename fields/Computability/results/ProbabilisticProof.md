# Probabilistic Proof

Area `PaperLib.Computability.ProbabilisticProof` of DeepMind's PaperLib: 7 modules, 212 public theorems, 93 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `GowersCrossInfluence` | 6 | Gowers Box Inner Products, Linear Gowers Forms, and Cross-Influence Bounds |
| `GowersInfluence` | 30 | Gowers Uniformity Norms, Four-Function Fourier Sums, and Low-Influence Bounds |
| `KhotRegev` | 8 | Khot–Regev Reduction (under standard Lean axioms) from Unique Games to $d$-Ary Unique Games |
| `LongCodeComposition` | 19 | Long Codes, Folding, Coordinate Permutations, and Outer–Inner PCP Composition |
| `PCPVerifier` | 33 | Non-Adaptive PCP Verifiers, Logarithmic-Randomness PCPs, and Max-$k$-CSP Reductions |
| `ProductInfluence` | 59 | Product-Space Coordinate Influences, Cross-Influences, and Subadditivity |
| `UniqueGames` | 57 | Unique Games, Promise $\mathrm{NP}$-Hardness, and the Unique Games Conjecture |

### Gowers Box Inner Products, Linear Gowers Forms, and Cross-Influence Bounds

`PaperLib.Computability.ProbabilisticProof.GowersCrossInfluence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ProbabilisticProof/GowersCrossInfluence.lean) · 6 public theorems · 3 definitions · 1,229 lines

This module establishes the quantitative Samorodnitsky–Trevisan direct and inverse bounds between $2^d$-argument Gowers box inner products (both affine and linear) and coordinate cross-influences:

1. **Low $4$-way cross-influence implies small Gowers box inner product**:
- `AddCommGroup.norm_gowersBoxInner_le_of_prodCrossInf_le`: $\|\langle F \rangle_{U^d}\| \le (5^{d-1} - 3^{d-1})\sqrt{\varepsilon}$ on any finite abelian product group $\prod_{j \in \iota} G_j$.
- `BooleanFunction.norm_gowersBoxInner_boolToZModComplex_le`: sharp $2(3^{d-1} - 2^{d-1})\sqrt{\varepsilon} \le 4(3^{d-1} - 2^{d-1})\sqrt{\varepsilon}$ bound for $[-1, 1]$-valued functions on the Boolean hypercube.
2. **Linear Gowers inner product and dimension-free pairwise cross-influence inverse theorem**:
- `AddCommGroup.linearGowersInner` and `AddCommGroup.norm_linearGowersInner_sq_le_gowersBoxInner_re`: Cauchy–Schwarz reduction from the linear Gowers inner product to the affine Gowers box inner product.
- `AddCommGroup.exists_prodCrossInf_two_ge_of_norm_linearGowersInner_ge` and `BooleanFunction.exists_prodCrossInf_two_ge_of_norm_linearGowersInner_boolToZModComplex_ge`: existence of a shared influential coordinate with pairwise cross-influence bounded below independently of the ambient dimension $|\iota|$.

**Main declarations**

- `AddCommGroup.norm_gowersBoxInner_le_of_prodCrossInf_le`, `BooleanFunction.norm_gowersBoxInner_boolToZModComplex_le`.
- `AddCommGroup.linearGowersInner`, `AddCommGroup.norm_linearGowersInner_sq_le_gowersBoxInner_re`, `AddCommGroup.exists_prodCrossInf_two_ge_of_norm_linearGowersInner_ge`, `BooleanFunction.exists_prodCrossInf_two_ge_of_norm_linearGowersInner_boolToZModComplex_ge`.

**Literature-linked results**

- *theorem, close match* — Makes the 2^{O(d)} factor in Samorodnitsky-Trevisan explicit as (5^{d-1} - 3^{d-1})*sqrt(ε) on any finite abelian product group. (1 declaration; Samorodnitsky & Trevisan 2005)
- *theorem, close match* — Journal version states the 2^{O(d)}*sqrt(ε) bound; Lean establishes the explicit geometric factor 5^{d-1} - 3^{d-1}. (1 declaration; Samorodnitsky & Trevisan 2009)
- *theorem, broader than source* — Introduces the 2^d-function Gowers box inner product &lt;F>_{U^d} bounded here via coordinate cross-influence. (1 declaration; Green & Tao 2008)
- *theorem, close match* — Sharpens the 2^{O(d)}*sqrt(ε) bound on [-1, 1]-valued Boolean cube functions (stated for d >= 2 in Lemma 8) to 2*(3^{d-1} - 2^{d-1})*sqrt(ε) for all d >= 1. (1 declaration; Samorodnitsky & Trevisan 2005)
- *theorem, close match* — Generalizes the Cauchy-Schwarz squaring inequality |&lt;f>_{LU^d}|^2 &lt;= &lt;g>_{U^d} from [-1, 1] on the Boolean cube to unit-disk functions on arbitrary finite abelian groups. (1 declaration; Samorodnitsky & Trevisan 2005)
- *theorem, close match* — Establishes the explicit dimension-free bound 2-XInf_i(F) >= ε^4 / 5^{4(d-1)} over arbitrary finite abelian product groups. (1 declaration; Samorodnitsky & Trevisan 2009)
- *theorem, close match* — Establishes the explicit dimension-free constant ε^4 / 16^d on the Boolean cube (and corrects a typo 2^{O(n)} in the preprint statement of Lemma 16 to 2^{O(d)} as in its proof). (1 declaration; Samorodnitsky & Trevisan 2005)

**Sources**: [Tao 2012](https://doi.org/10.1090/gsm/142), *Higher Order Fourier Analysis*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Samorodnitsky & Trevisan 2005](https://doi.org/10.48550/arxiv.math/0510264), *Gowers Uniformity, Influence of Variables, and PCPs*; [Samorodnitsky & Trevisan 2009](https://doi.org/10.1137/070681612), *Gowers Uniformity, Influence of Variables, and PCPs*; [Green & Tao 2008](https://doi.org/10.4007/annals.2008.167.481), *The primes contain arbitrarily long arithmetic progressions*


### Gowers Uniformity Norms, Four-Function Fourier Sums, and Low-Influence Bounds

`PaperLib.Computability.ProbabilisticProof.GowersInfluence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ProbabilisticProof/GowersInfluence.lean) · 30 public theorems · 3 definitions · 761 lines

Flags: 1 formalization caveat

This module establishes the four-function Fourier correlation identity, $L^1$ character-product estimates, and the quantitative Samorodnitsky–Trevisan bounds relating Gowers $U^d$ uniformity functionals to maximum coordinate influence on finite abelian product groups $\prod_{j \in \iota} G_j$ and Boolean hypercubes $(\iota \to \mathrm{Bool}) \to \mathbb{R}$:

1. **Four-function Fourier correlation identity and $L^1$ spectral bound**:
- `AddCommGroup.expect_four_shift_eq_sum_charFourierCoeff`: exact character expansion of $\mathbb{E}_{x, y, z}[f_0(x)\,\overline{f_1(x + y)}\,\overline{f_2(x + z)}\,f_3(x + y + z)]$.
- `AddCommGroup.sum_four_norm_charFourierCoeff_le` and `AddCommGroup.sum_ne_zero_four_charFourierCoeff_le_of_prodCrossInf_le`: four-function Fourier product bounds under small Fourier modulus or small $4$-way cross-influence.
2. **Low influence implies small Gowers uniformity**:
- `AddCommGroup.gowersBoxDiag_two_re_le`, `AddCommGroup.gowersBoxDiag_re_le_of_norm_le_one`, and `AddCommGroup.gowersBoxDiag_re_le_six_pow`: $(6^{d-1} - 1)/5 \le 6^{d-1}$ bound on any finite abelian product group.
- `BooleanFunction.gowersBoxDiag_re_boolToZModComplex_le_of_isBoolValued` and `BooleanFunction.gowersBoxDiag_re_boolToZModComplex_le`: sharp $(2^{d-1} - 1)$ bound on $\{-1, 1\}$ and $(4^{d-1} - 1)/3$ bound on $[-1, 1]$.

**Main declarations**

- `AddCommGroup.expect_four_shift_eq_sum_charFourierCoeff`, `AddCommGroup.sum_four_norm_charFourierCoeff_le`, `AddCommGroup.sum_ne_zero_four_charFourierCoeff_le_of_prodCrossInf_le`.
- `AddCommGroup.gowersBoxDiag_two_re_le`, `AddCommGroup.gowersBoxDiag_re_le_of_norm_le_one`, `AddCommGroup.gowersBoxDiag_re_le_six_pow`.
- `BooleanFunction.coordInf_shift_zmodTwo`, `BooleanFunction.gowersBoxDiag_re_boolToZModComplex_le_of_isBoolValued`, `BooleanFunction.gowersBoxDiag_re_boolToZModComplex_le`.
- `BooleanFunction.longCode`, `BooleanFunction.foldBoolFun`, `BooleanFunction.cubeExpect_foldBoolFun`, `BooleanFunction.foldBoolFun_longCode`, `BooleanFunction.permBoolFun`, `BooleanFunction.permBoolFun_longCode`, `BooleanFunction.lowDegCoordInf_permBoolFun`.

**Literature-linked results**

- *theorem, close match* — Sharpens the four-function Fourier L^1 bound from 4*η (in Lemmas 9 and 14) to 2*η via pairwise AM-GM / Cauchy-Schwarz splitting. (1 declaration; Samorodnitsky & Trevisan 2005)
- *theorem, broader than source* — Uses the U^2 Fourier l^4 identity introduced by Gowers to bound U^2(f) &lt;= U^1(f) + max_i Inf_i(f) on product groups. (1 declaration; Gowers 1998)
- *theorem, close match* — Replaces the asymptotic 2^{O(d)} constant in Theorem 12 with the explicit geometric sum ((6^{d-1} - 1) / 5). (1 declaration; Samorodnitsky & Trevisan 2005)
- *theorem, close match* — Gives the clean 6^{d-1} * maxProdCoordInf upper bound realizing the 2^{O(d)} bound of Samorodnitsky-Trevisan. (1 declaration; Samorodnitsky & Trevisan 2006)
- *theorem, exact match* — Exact match including the sharp (2^{d-1} - 1) factor for {-1, 1}-valued Boolean functions. (1 declaration; Samorodnitsky & Trevisan 2005)
- *theorem, close match* — Sharpens Lemma 6's 4^d factor for [-1, 1]-valued Boolean cube functions to (4^{d-1} - 1) / 3. (1 declaration; Samorodnitsky & Trevisan 2005)
- *theorem, broader than source* — Gowers (2001) introduced the dimension-d uniformity functional U^d(f) over finite abelian groups. (1 declaration; Gowers 2001)
- *theorem, hasPart* — Formalizes property (ii) of folding: every antipodally folded function has expectation 0. (1 declaration; Samorodnitsky & Trevisan 2005)
- … 2 more in `data/results.jsonl.gz`

**Sources**: [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; Tao & Vu 2006, *Additive combinatorics*; [Samorodnitsky & Trevisan 2005](https://doi.org/10.48550/arxiv.math/0510264), *Gowers Uniformity, Influence of Variables, and PCPs*; [Gowers 1998](https://doi.org/10.1007/s000390050065), *A New Proof of Szemerédi's Theorem for Arithmetic Progressions of Length Four*; [Samorodnitsky & Trevisan 2006](https://doi.org/10.1145/1132516.1132519), *Gowers uniformity, influence of variables, and PCPs*; [Gowers 2001](https://doi.org/10.1007/s00039-001-0332-9), *A new proof of Szemerédi's theorem*


### Khot–Regev Reduction (under standard Lean axioms) from Unique Games to $d$-Ary Unique Games

`PaperLib.Computability.ProbabilisticProof.KhotRegev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ProbabilisticProof/KhotRegev.lean) · 8 public theorems · 14 definitions · 1,384 lines

Flags: 2 formalization caveats

This module constructs the explicit polynomial-time gap reduction `Computability.khotRegevMap` transforming any bipartite `UniqueGame σ` into a distinct-variable `DAryUniqueGame d σ`, proving the Khot–Regev $d$-ary Unique Games theorem unconditionally under standard Lean axioms:

1. **Polynomial-time extractors for `encodeUniqueGame` (`UniqueGames` API)**:
- Uses `computableInPolyTime_ugNumVars`, `computableInPolyTime_ugNumConstraints`, `computableInPolyTime_ugConstraintSrc`, `computableInPolyTime_ugConstraintDst`, and `computableInPolyTime_ugConstraintInvPermAt` to decode vertex, edge, and permutation fields.
2. **Explicit $d$-ary blow-up `khotRegevMap` (`V' = V × Fin d`, multiplicity $W_u = \lfloor 2 m^d / d_u^{d-1} \rfloor$)**:
- Distinct-variable guarantee `(khotRegevMap d σ G).HasDistinctConstraints` and nonemptiness `(khotRegevMap d σ G).constraints ≠ []` (for $d \ge 1$).
- Polynomial-time computability `computableInPolyTime_khotRegevMap` built purely from `PaperLib.Computability.Complexity.PolynomialTime.ArrayMachine` combinators.
- Completeness: `1 - δ ≤ G.optValue` implies `1 - 2 * d * δ ≤ (khotRegevMap d σ G).strongValue`.
- Soundness: on bipartite games, `G.optValue ≤ δ` implies `(khotRegevMap d σ G).weakValue ≤ 2 * d ^ 2 * δ`.
- Conditional corollary `khotRegev_dAryUniqueGame_promiseNPHard_of_uniqueGamesConjecture`: under `UniqueGamesConjecture`, distinguishing strong value $\ge 1 - \gamma$ from weak value $\le \gamma$ on distinct-variable $d$-ary Unique Games is `IsPromiseNPHard`.

**Main declarations**

- `Computability.trivialSatDAryUG`, `Computability.baseMDigit`, `Computability.finTupleEquivPow`, `Computability.ugOutDeg`, `Computability.khotRegevWeight`, `Computability.khotRegevSlot`, `Computability.khotRegevMap`.
- `Computability.computableInPolyTime_khotRegevMap`, `Computability.khotRegevMap_hasDistinctConstraints`, `Computability.khotRegevMap_constraints_ne_nil`, `Computability.khotRegevMap_strongValue_ge`, `Computability.khotRegevMap_weakValue_le`, `Computability.khotRegev_dAryUniqueGame_promiseNPHard_of_uniqueGamesConjecture`.

**Literature-linked results**

- *theorem, close match* — Gives strongValue >= 1 - 2*d*δ from optValue >= 1 - δ (with an extra factor of 2 arising from integer floor discretization of star weights W_u). (1 declaration; Khot & Regev 2007)
- *theorem, close match* — Bounds weakValue &lt;= 2*d^2*δ on nonempty bipartite Unique Games with optValue &lt;= δ. (1 declaration; Khot & Regev 2007)
- *theorem, exact match* — Proves Theorem 2 of Samorodnitsky-Trevisan in ZFC conditional on UniqueGamesConjecture, including pairwise-distinct variables per constraint and nonempty constraint lists. (1 declaration; Samorodnitsky & Trevisan 2005)

**Sources**: [Trevisan 2011](https://doi.org/10.1090/s0273-0979-2011-01361-1), *On Khot’s unique games conjecture*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Khot & Regev 2007](https://doi.org/10.1016/j.jcss.2007.06.019), *Vertex cover might be hard to approximate to within 2−ε*; [Samorodnitsky & Trevisan 2005](https://doi.org/10.48550/arxiv.math/0510264), *Gowers Uniformity, Influence of Variables, and PCPs*; [Samorodnitsky & Trevisan 2009](https://doi.org/10.1137/070681612), *Gowers Uniformity, Influence of Variables, and PCPs*


### Long Codes, Folding, Coordinate Permutations, and Outer–Inner PCP Composition

`PaperLib.Computability.ProbabilisticProof.LongCodeComposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ProbabilisticProof/LongCodeComposition.lean) · 19 public theorems · 10 definitions · 1,441 lines

Flags: 2 formalization caveats

This module develops the Boolean long code, antipodal folding, coordinate-permutation spectral calculus, abstract $q$-query inner long-code tests, and the polynomial-time outer–inner PCP composition compiler turning distinct-variable $q$-ary Unique Games hardness plus a $q$-function long-code test into `InLogPCP`:

1. **Inner $q$-function long-code tests (`Computability.InnerLongCodeTest`)**:
- `InnerLongCodeTest`, `evalBoolOracle`, `foldedPermBoolOracle`, and exact sign correspondence `boolSign_foldedPermBoolOracle` (building on `BooleanFunction.longCode`, `BooleanFunction.foldBoolFun`, and `BooleanFunction.permBoolFun` from `GowersInfluence`).
2. **Outer–inner PCP composition (`Computability.composeDAryUGVerifier`)**:
- Oversampled logarithmic-coin constraint selection (`bitLenNat`, `decodeCoinSlice`, `expect_mod_fin_bounds`), exact randomized low-degree-influence decoding soundness, and `inLogPCP_threeSAT_of_dAryUniqueGame_and_innerTest`.

**Main declarations**

- `Computability.InnerLongCodeTest`, `Computability.foldedPermBoolOracle`, `Computability.boolSign_foldedPermBoolOracle`.
- `Computability.composeDAryUGVerifier`, `Computability.composeDAryUGVerifier_completeness`, `Computability.composeDAryUGVerifier_soundness`, `Computability.inLogPCP_threeSAT_of_dAryUniqueGame_and_innerTest`.

**Literature-linked results**

- *theorem, close match* — Includes the explicit -2^{-B} dyadic coin-sampling rounding term alongside (1 - γ)*c_in. (1 declaration; Samorodnitsky & Trevisan 2005)
- *theorem, close match* — Formalizes randomized low-degree-influence decoding from acceptance >= s_in + 2*ε_in + 2^{-B} to weakValue >= ε_in * τ^2 / d_deg^2. (1 declaration; Samorodnitsky & Trevisan 2005)
- *theorem, close match* — Abstracts the outer-inner composition engine of Theorem 29 over any q-query InnerLongCodeTest with low-degree cross-influence soundness; Theorem 29 further instantiates the inner test with the noisy hypergraph test. (1 declaration; Samorodnitsky & Trevisan 2005)

**Sources**: [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Håstad & Wigderson 2003](https://doi.org/10.1002/rsa.10068), *Simple analysis of graph tests for linearity and PCP*; [Samorodnitsky & Trevisan 2005](https://doi.org/10.48550/arxiv.math/0510264), *Gowers Uniformity, Influence of Variables, and PCPs*; [Samorodnitsky & Trevisan 2009](https://doi.org/10.1137/070681612), *Gowers Uniformity, Influence of Variables, and PCPs*


### Non-Adaptive PCP Verifiers, Logarithmic-Randomness PCPs, and Max-$k$-CSP Reductions

`PaperLib.Computability.ProbabilisticProof.PCPVerifier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ProbabilisticProof/PCPVerifier.lean) · 33 public theorems · 17 definitions · 1,078 lines

Flags: 2 formalization caveats

This module formalizes non-adaptive Boolean probabilistically checkable proof (PCP) verifiers, logarithmic-randomness PCP classes, unconditional $\mathrm{PCP} \subseteq \mathrm{NP}$ and $s < 2^{-q}$ derandomization theorems, amortized query complexity, and the exact gap-preserving reduction from $q$-query logarithmic-randomness PCPs to `MaxKCSP q`:

1. **Binary coin conversion and $O(\log n)$-coin enumeration in polynomial time**:
- `two_pow_le_of_le_mul_log`, `computableInPolyTime_two_pow_of_log_bound`, `computableInPolyTime_div_two_pow`, `natToCoinBits`, `computableInPolyTime_natToCoinBits`, and `coinVecEquivFinPow`.
2. **Non-adaptive $q$-query Boolean PCP verifiers (`Computability.PCPVerifier`)**:
- `evalOnCoins`, `acceptProb`, `maxAcceptProb`, `InPCP`, `InLogPCP`, and `amortizedQueryComplexity`.
- `InLogPCP.of_manyOneReducible`, `inNP_of_inLogPCP`, `inNP_iff_inLogPCP_of_threeSAT`, and `inP_of_inLogPCP_complete_soundness_lt_two_zpow`.
3. **Boolean `MaxKCSP k` and exact PCP-to-CSP compilation**:
- `MaxKCSPConstraint`, `MaxKCSP`, `assignValue`, `optValue`, `encodeMaxKCSP`, `pcpToMaxKCSP`, `pcpToMaxKCSP_optValue`, and `isPromiseNPHard_maxKCSP_of_inLogPCP_threeSAT`.

**Main declarations**

- `Computability.PCPVerifier`, `Computability.PCPVerifier.acceptProb`, `Computability.PCPVerifier.maxAcceptProb`, `Computability.InPCP`, `Computability.InLogPCP`, `Computability.amortizedQueryComplexity`.
- `Computability.InLogPCP.of_manyOneReducible`, `Computability.inNP_of_inLogPCP`, `Computability.inNP_iff_inLogPCP_of_threeSAT`, `Computability.inP_of_inLogPCP_complete_soundness_lt_two_zpow`.
- `Computability.MaxKCSPConstraint`, `Computability.MaxKCSP`, `Computability.encodeMaxKCSP`, `Computability.pcpToMaxKCSP`, `Computability.isPromiseNPHard_maxKCSP_of_inLogPCP_threeSAT`.

**Literature-linked results**

- *theorem, exact match* — Proves unconditionally that any language in PCP_{1, s}[O(log n), q] with s &lt; 2^{-q} lies in P. (1 declaration; Samorodnitsky & Trevisan 2005)
- *theorem, broader than source* — Trevisan (1998) strengthens the 2^{-q} random-assignment barrier to 2 * 2^{-q} via positive linear programming. (1 declaration; Trevisan 1998)

**Sources**: [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Arora 2003](https://doi.org/10.48550/arxiv.cs/0304038), *How NP got a new definition: a survey of probabilistically checkable proofs*; [Radhakrishnan & Sudan 2006](https://doi.org/10.1090/s0273-0979-06-01143-8), *On Dinur’s proof of the PCP theorem*; [Samorodnitsky & Trevisan 2005](https://doi.org/10.48550/arxiv.math/0510264), *Gowers Uniformity, Influence of Variables, and PCPs*; [Trevisan 1998](https://doi.org/10.1007/pl00009209), *Parallel Approximation Algorithms by Positive Linear Programming*


### Product-Space Coordinate Influences, Cross-Influences, and Subadditivity

`PaperLib.Computability.ProbabilisticProof.ProductInfluence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ProbabilisticProof/ProductInfluence.lean) · 59 public theorems · 10 definitions · 1,383 lines

Flags: 3 formalization caveats

This module develops coordinate variance, coordinate influence, $t$-way cross-influence, and degree-truncated Boolean influence for complex-valued functions on finite product spaces $\prod_{i \in \iota} \alpha_i \to \mathbb{C}$ and real-valued functions on Boolean hypercubes $(\iota \to \mathrm{Bool}) \to \mathbb{R}$:

1. **Finite-space complex variance and product subadditivity**:
- `AddCommGroup.finVar`: uniform complex variance $\mathrm{Var}[f] = \mathbb{E}_x \|f(x) - \mathbb{E} f\|^2$, pairwise-difference identity $2\,\mathrm{Var}[f] = \mathbb{E}_{x,y}\|f(x) - f(y)\|^2$, and the bounded-product inequality $\mathrm{Var}[f g] \le 3(\mathrm{Var}[f] + \mathrm{Var}[g])$ for $\|f\|_\infty, \|g\|_\infty \le 1$.
2. **Product-space coordinate influences and Fourier expansion**:
- `AddCommGroup.prodCoordVar`, `AddCommGroup.prodCoordInf`, `AddCommGroup.maxProdCoordInf`: coordinate variance and coordinate influence on $\prod_{i \in \iota} \alpha_i \to \mathbb{C}$, bounded binary and $k$-ary product inequalities, translation and conjugation invariance on product abelian groups $\prod_{i \in \iota} G_i$, character Fourier expansion via `AddChar.DependsOnCoord`, and the $(\iota \to \mathrm{Bool}) \to \mathbb{R}$ bridge `BooleanFunction.boolToZModComplex` together with the $\pm 1$ union bound and $[-1, 1]$ hybrid bound.
3. **$t$-way cross-influence and degree-truncated Boolean influence**:
- `AddCommGroup.prodCrossInf`: $t$-way cross-influence across an indexed family of functions, threshold characterizations, and $2$-to-$1$ fiber compression.
- `BooleanFunction.lowDegCoordInf`, `BooleanFunction.lowDegCrossInf`: degree-$\le d$ Walsh influence and cross-influence, total low-degree influence bound $\sum_i \mathrm{Inf}_i^{\le d}(f) \le d$, high-influence coordinate count bound, and Beckner noise-operator tail comparison.

**Main declarations**

- `AddCommGroup.finVar`, `AddCommGroup.finVar_mul_le`: uniform complex variance and $3$-factor bounded-product inequality.
- `AddCommGroup.prodCoordVar`, `AddCommGroup.prodCoordInf`, `AddCommGroup.maxProdCoordInf`, `AddCommGroup.prodCoordInf_mul_le`, `AddCommGroup.prodCoordInf_cube_prod_le`, `AddCommGroup.prodCoordInf_fin_prod_le`: product-space coordinate influence and product bounds.
- `AddChar.DependsOnCoord`, `AddCommGroup.prodCoordInf_eq_sum_charFourierCoeff`, `AddCommGroup.norm_charFourierCoeff_sq_le_maxProdCoordInf`: character Fourier decomposition of coordinate influence on finite abelian product groups.
- `BooleanFunction.boolToZModComplex`, `BooleanFunction.prodCoordInf_boolToZModComplex`, `BooleanFunction.coordInf_prod_le_sum`, `BooleanFunction.coordInf_prod_le_card_mul_sum`, `BooleanFunction.lowDegCoordInf`, `BooleanFunction.lowDegCrossInf`, `BooleanFunction.sum_lowDegCoordInf_le`: Boolean bridge, product bounds, and low-degree influences.
- `AddCommGroup.prodCrossInf`, `AddCommGroup.prodCrossInf_le_iff`: $t$-way cross-influence and threshold equivalence.

**Literature-linked results**

- *theorem, broader than source* — Bridges product-space complex fiber variance influence back to classical Kahn-Kalai-Linial Boolean coordinate influence. (1 declaration; Kahn, Kalai & Linial 1988)
- *theorem, broader than source* — Uses Fourier multiplier attenuation of the Bonami-Beckner noise operator T_ρ on the Boolean hypercube. (1 declaration; Beckner 1975)
- *theorem, close match* — Proves the sharp squared tail ρ^{2(d+1)} + Inf_i^{&lt;=d}(f) for |ρ| &lt;= 1, whereas Lemma 28's proof display wrote (1 - 2γ)^d without squaring the Fourier multiplier. (1 declaration; Samorodnitsky & Trevisan 2005)

**Sources**: [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Samorodnitsky & Trevisan 2005](https://doi.org/10.48550/arxiv.math/0510264), *Gowers Uniformity, Influence of Variables, and PCPs*; [Mossel, O'Donnell & Oleszkiewicz 2010](https://doi.org/10.4007/annals.2010.171.295), *Noise stability of functions with low influences: Invariance and optimality*; [Samorodnitsky & Trevisan 2009](https://doi.org/10.1137/070681612), *Gowers Uniformity, Influence of Variables, and PCPs*; [Kahn, Kalai & Linial 1988](https://doi.org/10.1109/sfcs.1988.21923), *The influence of variables on Boolean functions*; [Beckner 1975](https://doi.org/10.2307/1970980), *Inequalities in Fourier Analysis*


### Unique Games, Promise $\mathrm{NP}$-Hardness, and the Unique Games Conjecture

`PaperLib.Computability.ProbabilisticProof.UniqueGames` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ProbabilisticProof/UniqueGames.lean) · 57 public theorems · 36 definitions · 1,075 lines

Flags: 6 formalization caveats · states conjecture(s)

This module develops promise-problem $\mathrm{NP}$-hardness, Khot's Unique Games, the Unique Games Conjecture (following the `Mathlib` `RiemannHypothesis` / `PaperLib/CONJECTURES.md` pattern), and $d$-ary Unique Games:

1. **Gap promise $\mathrm{NP}$-hardness (`Computability.IsPromiseNPHard`)**:
- Polynomial-time reductions separating `Yes` and `No` promise sets for all `InNP` languages, Cook–Levin equivalence with `ThreeSATInstance` reductions, monotonicity, transitivity, and $\mathrm{P} = \mathrm{NP}$ separation collapse.
2. **Unique Games and `Computability.UniqueGamesConjecture` (`Prop`)**:
- `Computability.UniqueGameConstraint`, `Computability.UniqueGame`, `IsBipartite`, `IsSimple`, `assignValue`, `optValue`, and prefix-free unary bit-string encoding `encodeUniqueGame`.
- Concrete $4$-vertex alphabet-$3$ witness (`samorodnitskyTrevisanExampleUG`) with exact optimum value $3/4$.
- `Computability.UniqueGamesConjectureBipartiteAt`, `Computability.UniqueGamesConjectureGeneralAt`, and `Computability.UniqueGamesConjecture : Prop`, paired with `_def`/`_iff` unfoldings, `ThreeSAT` equivalence, unconditional $\gamma \ge 1$ validity, and unconditional $\sigma = 1$ ($\gamma < 1$) and $\gamma < 0$ refutations.
3. **$d$-ary Unique Games**:
- `Computability.DAryUniqueGameConstraint`, `Computability.DAryUniqueGame`, `HasDistinctConstraints`, `strongValue`, `weakValue`, `strongValue_le_weakValue`, and `encodeDAryUniqueGame`.

**Main declarations**

- `Computability.IsPromiseNPHard`, `Computability.isPromiseNPHard_iff_threeSAT_reducible`, `Computability.IsPromiseNPHard.trans`, `Computability.inP_of_isPromiseNPHard_separator`.
- `Computability.UniqueGameConstraint`, `Computability.UniqueGame`, `Computability.encodeUniqueGame`, `Computability.samorodnitskyTrevisanExampleUG`, `Computability.samorodnitskyTrevisanExampleUG_optValue`.
- `Computability.UniqueGamesConjectureBipartiteAt`, `Computability.UniqueGamesConjectureGeneralAt`, `Computability.UniqueGamesConjecture`, `Computability.uniqueGamesConjecture_iff_threeSAT`, `Computability.uniqueGamesConjectureBipartiteAt_of_one_le`, `Computability.not_uniqueGamesConjectureBipartiteAt_one_of_lt_one`, `Computability.not_uniqueGamesConjectureBipartiteAt_of_neg`.
- `Computability.DAryUniqueGameConstraint`, `Computability.DAryUniqueGame`, `Computability.DAryUniqueGame.strongValue_le_weakValue`, `Computability.encodeDAryUniqueGame`.

**Literature-linked results**

- *conjecture, exact match* — Formulates Khot's (2002) Unique Games Conjecture over bipartite Unique Games for every γ > 0 (Khot's original STOC 2002 paper is absent from the local OpenAlex math subset). (1 declaration; Samorodnitsky & Trevisan 2005)
- *conjecture, close match* — Trevisan states the general Unique Games Conjecture; Lean's UniqueGamesConjecture quantifies over bipartite instances and proves general-instance hardness from bipartite hardness in uniqueGamesConjectureGeneralAt_of_bipartite. (1 declaration; Trevisan 2011)
- *theorem, exact match* — Includes the explicit arity hypothesis 2 &lt;= d required for a strongly satisfied constraint to have a distinct pair p != q. (1 declaration; Samorodnitsky & Trevisan 2005)

**Sources**: [Trevisan 2011](https://doi.org/10.1090/s0273-0979-2011-01361-1), *On Khot’s unique games conjecture*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Karp 2009](https://doi.org/10.1007/978-3-540-68279-0_8), *Reducibility Among Combinatorial Problems*; [Samorodnitsky & Trevisan 2005](https://doi.org/10.48550/arxiv.math/0510264), *Gowers Uniformity, Influence of Variables, and PCPs*; [Khot & Vishnoi 2015](https://doi.org/10.1145/2629614), *The Unique Games Conjecture, Integrality Gap for Cut Problems and Embeddability of Negative-Type Metrics into ℓ 1*; [Dinur & Safra 2005](https://doi.org/10.4007/annals.2005.162.439), *On the hardness of approximating vertex cover*


