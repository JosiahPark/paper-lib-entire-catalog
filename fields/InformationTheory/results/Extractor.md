# Extractor

Area `PaperLib.InformationTheory.Extractor` of DeepMind's PaperLib: 4 modules, 146 public theorems, 18 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlgebraicSource` | 38 | Algebraic Sources over Finite Fields |
| `Basic` | 43 | Min-Entropy Sources, Flat $K$-Sources, and Seeded Randomness Extractors |
| `Deterministic` | 41 | Deterministic Extractors, Conditioning Approximation, and Affine Sources |
| `Existence` | 24 | Probabilistic Existence and Entropy-Loss Sharpness of Randomness Extractors |

### Algebraic Sources over Finite Fields

`PaperLib.InformationTheory.Extractor.AlgebraicSource` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Extractor/AlgebraicSource.lean) · 38 public theorems · 5 definitions · 723 lines

This module develops the theory of algebraic sources over finite fields: probability distributions on `Fin n → F` obtained as polynomial pushforwards of the uniform distribution on the `F`-rational points of an affine variety `V ⊆ (AlgebraicClosure F)^r` defined over `F`, with controlled dimension `k` and algebraic degree complexity `d`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsAlgebraicSourceFrom`, `isAlgebraicSourceFrom_def`, `isAlgebraicSourceFrom_iff`, `IsAlgebraicSourceFrom.isAffineVariety`, `IsAlgebraicSourceFrom.rationalPoints_nonempty`, `IsAlgebraicSourceFrom.eq_map_flatKSource`, `IsAlgebraicSourceFrom.antitone_totalDegree`, `IsAlgebraicSourceFrom.mem_polySpan`, `IsAlgebraicSourceFrom.exists_absIrreducible_component`, `IsAlgebraicSourceFrom.le_dim_image`, `IsAlgebraicSourceFrom.degree_mul_prod_le`, `IsAlgebraicSourceFrom.mono_degree`, `IsAlgebraicSourceFrom.isAbsIrreducible_of_isIrreducible`, `IsAlgebraicSourceFrom.one_le_totalDegree_of_lt`, `IsAlgebraicSourceFrom.one_le_prod_totalDegree`, `IsAlgebraicSourceFrom.varietyDegree_le`, `IsAlgebraicSourceFrom.le_of_le_k`, `IsAlgebraicSource`, `isAlgebraicSource_def`, `isAlgebraicSource_iff`, `IsIrreducibleAlgebraicSource`, `isIrreducibleAlgebraicSource_def`, `isIrreducibleAlgebraicSource_iff`, `IsMinimalAlgebraicSource`, `isMinimalAlgebraicSource_def`, `isMinimalAlgebraicSource_iff`, `IsIrreduciblyMinimalAlgebraicSource`, `isIrreduciblyMinimalAlgebraicSource_def`, `isIrreduciblyMinimalAlgebraicSource_iff`, `IsIrreduciblyMinimalAlgebraicSource.isIrreducible`, `IsIrreduciblyMinimalAlgebraicSource.isMinimal`, `IsIrreducibleAlgebraicSource.isAlgebraicSource`, `IsMinimalAlgebraicSource.isAlgebraicSource`, `IsIrreduciblyMinimalAlgebraicSource.isAlgebraicSource`, `IsAlgebraicSource.mono_degree`, `IsIrreducibleAlgebraicSource.mono_degree`, `IsMinimalAlgebraicSource.mono_degree`, `IsIrreduciblyMinimalAlgebraicSource.mono_degree`, `IsAlgebraicSource.anti_dim`, `IsIrreducibleAlgebraicSource.anti_dim` …

**Literature-linked results**

- *theorem, close match* — Bézout degree control deg(V) ≤ d^r, existence of absolutely irreducible F_q-components, and monotonicity of algebraic-source families in degree and dimension. (4 declarations; Dvir 2012)

**Sources**: [Vadhan 2012](https://doi.org/10.1561/0400000010), *Pseudorandomness*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Dvir 2012](https://doi.org/10.1007/s00037-011-0023-3), *Extractors for varieties*


### Min-Entropy Sources, Flat $K$-Sources, and Seeded Randomness Extractors

`PaperLib.InformationTheory.Extractor.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Extractor/Basic.lean) · 43 public theorems · 7 definitions · 988 lines

Foundational finite-alphabet theory of min-entropy sources (`InformationTheory.IsKSource`), flat $K$-sources (`InformationTheory.IsFlatKSource` and `InformationTheory.flatKSource`), the Chor--Goldreich convex-hull decomposition of every $K$-source into flat $K$-sources, weak, average-case strong, and high-probability strong seeded extractors (`InformationTheory.IsWeakExtractor`, `InformationTheory.IsAvgStrongExtractor`, `InformationTheory.IsStrongExtractor`) with their quantitative equivalences and flat-source reductions, and the impossibility of deterministic (seedless) extraction.

**Main declarations**

- `IsKSource`, `isKSource_def`, `isKSource_iff`, `IsKSource.apply_le`, `IsKSource.mono`, `IsKSource.pmfMinEntropy_ge`, `isKSource_iff_pmfMinEntropy_ge`, `IsKSource.uniformFintype`.
- `IsFlatKSource`, `isFlatKSource_def`, `isFlatKSource_iff`, `flatKSource`, `flatKSource_def`, `flatKSource_apply`, `isFlatKSource_flatKSource`, `isFlatKSource_uniformOfFinset`, `IsFlatKSource.isKSource`.
- `exists_convexComb_isFlatKSource`: convex-hull decomposition into flat $K$-sources.
- `IsWeakExtractor`, `isWeakExtractor_def`, `isWeakExtractor_iff`, `IsAvgStrongExtractor`, `isAvgStrongExtractor_def`, `isAvgStrongExtractor_iff`, `IsStrongExtractor`, `isStrongExtractor_def`, `isStrongExtractor_iff`, `IsAvgStrongExtractor.isWeakExtractor`, `IsStrongExtractor.isAvgStrongExtractor`, `IsAvgStrongExtractor.isStrongExtractor`, `statisticalDistance_convex`, `isWeakExtractor_of_forall_isFlatKSource`, `isAvgStrongExtractor_of_forall_isFlatKSource`.
- `not_exists_isWeakExtractor_singleton_seed`, `exists_nontrivial_isAvgStrongExtractor`, `exists_nontrivial_isWeakExtractor`, `exists_nontrivial_isStrongExtractor`, `not_exists_isWeakExtractor_fin_two_bool`.

**Literature-linked results**

- *theorem, exact match* — Chor–Goldreich convex decomposition of every min-entropy k-source into flat k-sources and reduction of weak/strong extractor verification to flat sources. (3 declarations; Chor & Goldreich 1988)
- *theorem, close match* — Equivalence between pointwise probability cap e^{-k} and min-entropy ≥ k, Markov equivalence of average-case and per-seed strong extractors, and impossibility of seedless extraction. (4 declarations; Nisan & Zuckerman 1996)

**Sources**: [Vadhan 2012](https://doi.org/10.1561/0400000010), *Pseudorandomness*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Nisan & Zuckerman 1996](https://doi.org/10.1006/jcss.1996.0004), *Randomness is linear in space*; [Chor & Goldreich 1988](https://doi.org/10.1137/0217015), *Unbiased bits from sources of weak randomness and probabilistic communication complexity*


### Deterministic Extractors, Conditioning Approximation, and Affine Sources

`PaperLib.InformationTheory.Extractor.Deterministic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Extractor/Deterministic.lean) · 41 public theorems · 6 definitions · 819 lines

Reusable finite-alphabet foundations for deterministic and seeded randomness extractors over arbitrary classes of source distributions (`InformationTheory.IsDetExtractor`, `InformationTheory.IsSeededClassExtractor`), the max-event characterization of statistical distance (`InformationTheory.pmfFinsetProb`, `InformationTheory.statisticalDistance_eq_sup_finset`), the data-processing inequality (`InformationTheory.statisticalDistance_map_le`), conditional second-coordinate distributions (`InformationTheory.condSndPMF`), product-distribution statistical distance identities, the conditioning approximation lemma (`InformationTheory.statisticalDistance_le_of_condSndPMF`), the min-entropy equivalence bridge (`InformationTheory.isKSource_iff_isMinEntropySource`), and affine sources over finite fields (`InformationTheory.IsAffineSource`).

**Main declarations**

- Event probabilities and statistical distance: `pmfFinsetProb`, `pmfFinsetProb_def`, `pmfFinsetProb_empty`, `pmfFinsetProb_nonneg`, `pmfFinsetProb_le_one`, `pmfFinsetProb_univ`, `pmfFinsetProb_compl`, `pmfFinsetProb_map`, `abs_pmfFinsetProb_sub_le_statisticalDistance`, `exists_finset_abs_pmfFinsetProb_sub_eq_statisticalDistance`, `statisticalDistance_eq_sup_finset`.
- Data-processing inequality: `statisticalDistance_map_le`, `statisticalDistance_map_le_of_le`.
- Conditional distributions, products, and conditioning approximation: `condSndPMF`, `condSndPMF_def`, `condSndPMF_apply`, `toReal_condSndPMF_apply`, `mul_toReal_condSndPMF_apply`, `support_condSndPMF`, `condSndPMF_prod`, `statisticalDistance_prod_left`, `statisticalDistance_prod_right`, `statisticalDistance_prod_le`, `statisticalDistance_le_of_condSndPMF`.
- Min-entropy equivalence bridge: `isKSource_iff_isMinEntropySource`.
- Deterministic and seeded extractors for general source classes: `uniformBitString`, `uniformBitString_def`, `uniformBitString_apply`, `IsDetExtractor`, `isDetExtractor_def`, `isDetExtractor_iff`, `IsDetExtractor.mono`, `IsDetExtractor.of_subset`, `IsDetExtractor.convexComb`, `IsSeededClassExtractor`, `isSeededClassExtractor_def`, `isSeededClassExtractor_iff`, `IsSeededClassExtractor.mono`, `IsSeededClassExtractor.of_subset`, `isSeededClassExtractor_kSource_iff_isWeakExtractor`.
- Affine sources over finite fields: `IsAffineSource`, `isAffineSource_def`, `isAffineSource_iff`, `isKSource_of_isAffineSource`, `exists_isAffineSource`.
- Non-vacuity and sharpness witnesses: `exists_nontrivial_isDetExtractor_affineSource`, `not_isDetExtractor_const_of_nontrivial`.

**Literature-linked results**

- *theorem, close match* — Convex-hull closure of deterministic extractors, min-entropy k = d log q of d-dimensional affine sources over F_q, and existence of nontrivial seedless affine extractors. (4 declarations; Gabizon & Raz 2008)

**Sources**: [Vadhan 2012](https://doi.org/10.1561/0400000010), *Pseudorandomness*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Gabizon & Raz 2008](https://doi.org/10.1007/s00493-008-2259-3), *Deterministic extractors for affine sources over large fields*


### Probabilistic Existence and Entropy-Loss Sharpness of Randomness Extractors

`PaperLib.InformationTheory.Extractor.Existence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Extractor/Existence.lean) · 24 public theorems · 0 definitions · 1,082 lines

Foundational non-asymptotic existence theorems and zero-entropy-loss obstructions for seeded randomness extractors on finite alphabets and bitstring domains:

1. **Hoeffding probabilistic existence**: using the product uniform measure on `α × β → γ`, Hoeffding's inequality (`PaperLib.ProbabilityTheory.iIndepFun.measureReal_abs_sum_ge_le_of_mem_Icc`), and flat-$K$-source reductions from `PaperLib.InformationTheory.Extractor.Basic`, we prove `exists_isWeakExtractor_of_exp_lt`, `exists_isAvgStrongExtractor_of_exp_lt`, and `exists_isStrongExtractor_of_exp_lt` (via `IsAvgStrongExtractor.isStrongExtractor`).
2. **Bitstring existence (`{0,1}^n' × {0,1}^d → {0,1}^m`)**: via `Real.choose_le_exp_mul_div_pow`, we derive exponential (`*_of_pow`), logarithmic (`*_of_logb`), and existential-seed (`exists_bitstring_*`) existence bounds for weak, average-case strong, and strong extractors.
3. **Zero-entropy-loss impossibility (`m = k`)**: averaging missed-element counts over all $K$-element subsets via discrete binomial convexity rules out `(k, ε)`-average-strong extractors for `K = |γ| ≥ 2`, `2 * K ≤ |α|`, `k ≤ log₂ K`, and `ε < 1 / 6` when `K ∣ |α|` (or `ε < 1 / 18` in general), and strong extractors for `ε < 1 / 12` (or `ε < 1 / 36`), plus bitstring and boundary (`n' = k = m`) sharpness witnesses.
4. **Concrete `[Nontrivial]` witnesses**: nontrivial finite-domain and bitstring instantiations.

**Main declarations**

- `exists_isWeakExtractor_of_exp_lt`, `exists_isAvgStrongExtractor_of_exp_lt`, `exists_isStrongExtractor_of_exp_lt`.
- `exists_bitstring_isWeakExtractor_of_pow`, `exists_bitstring_isAvgStrongExtractor_of_pow`, `exists_bitstring_isStrongExtractor_of_pow`, `exists_bitstring_isWeakExtractor_of_logb`, `exists_bitstring_isAvgStrongExtractor_of_logb`, `exists_bitstring_isStrongExtractor_of_logb`, `exists_bitstring_isWeakExtractor`, `exists_bitstring_isAvgStrongExtractor`, `exists_bitstring_isStrongExtractor`, `exists_bitstring_isStrongExtractor_pow_seed`.
- `not_exists_isAvgStrongExtractor_of_dvd_eq_card`, `not_exists_isAvgStrongExtractor_eq_card`, `not_exists_isStrongExtractor_of_dvd_eq_card`, `not_exists_isStrongExtractor_eq_card`, `not_exists_bitstring_isAvgStrongExtractor_eq`, `not_exists_bitstring_isStrongExtractor_eq`, `isStrongExtractor_bitstring_fst_self`.
- `exists_nontrivial_weakExtractor_witness`, `exists_nontrivial_avgStrongExtractor_witness`, `exists_nontrivial_bitstring_strongExtractor_witness`, `exists_nontrivial_bitstring_strongExtractor_seed_witness`.

**Literature-linked results**

- *theorem, exact match* — Radhakrishnan–Ta-Shma probabilistic existence of seeded weak and strong extractors with O(log(n - k) + log(1/ε)) seed length and 2 log(1/ε) + O(1) entropy loss, plus impossibility of zero-entropy-loss strong extraction. (5 declarations; Radhakrishnan & Ta-Shma 2000)

**Sources**: [Vadhan 2012](https://doi.org/10.1561/0400000010), *Pseudorandomness*; Vershynin 2018, *High-dimensional probability: An introduction with applications in data science*; [Radhakrishnan & Ta-Shma 2000](https://doi.org/10.1137/s0895480197329508), *Bounds for Dispersers, Extractors, and Depth-Two Superconcentrators*


