# Source Coding

Area `PaperLib.InformationTheory.SourceCoding` of DeepMind's PaperLib: 25 modules, 909 public theorems, 251 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArithmeticCoding` | 72 | Base-$b$ Softmax, Shannon–Fano–Elias Interval Coding, and Causal Source Duality |
| `Core/HuffmanCoding` | 42 | Huffman Prefix Trees and Optimality of Bottom-Up Sibling Merging |
| `Core/KraftShannon` | 21 | Kraft-McMillan Characterization and Shannon Noiseless Source Coding |
| `Core/TypicalityAEP` | 22 | Weak Typicality, the I.I.D. Asymptotic Equipartition Property, and Block Source Coding |
| `CoverKing` | 26 | Process Entropy Rate, Shannon–McMillan–Breiman, and the Cover–King Lower Bound |
| `EliasKraftOmega` | 90 | Prefix-Free Encodable Combinators, Elias Codes ($\gamma, \delta, \omega$), and Kraft–McMillan |
| `GolayAperiodicPeriodicInterop/GolayComplementaryAperiodicToPeriodicCazacBridge` | 41 | Aperiodic-to-Periodic Golay Folding, DFT Flatness, and OFDM Crest Factor |
| `GolayPunctureCarrierInterop/TernaryBinaryGolayPuncturedCodeEquiv` | 40 | Ternary and Binary Golay Puncturing Carrier Equivalences and Sphere-Packing Perfection |
| `GolombGeometricOptimality` | 3 | Gallager–van Voorhis Geometric Optimality of Golomb–Rice Codes |
| `HuffmanPrefixCodes` | 58 | D-ary Huffman Prefix Trees, Optimality, and Shannon Bounds |
| `IntervalBinning/Convergence` | 15 | Piecewise-Monotonic PMF Interval Binning Convergence |
| `IntervalBinning/Defs` | 75 | Contiguous Interval Partitions and Binned Entropy |
| `IntervalBinning/Monotonic` | 5 | Monotonic PMF Interval Binning and Convergence Bound |
| `KraftHuffmanShannonFano/KraftMcMillanEntropyLowerBoundHuffman` | 38 | Kraft--McMillan, Shannon Source Coding, Shannon--Fano--Elias, and Huffman Optimality |
| `LempelZiv/Basic` | 53 | Lempel--Ziv (LZ76) Reproducibility, Exhaustive Parsing, and Periodicity Bounds |
| `LempelZiv/LZ77Code` | 29 | Elias-Delta Coding, LZ77 Prefix-Free Encoding, and Compression Bounds |
| `LempelZiv78` | 54 | Lempel–Ziv (LZ78) Incremental Parsing, Prefix-Tree Invariants, and Subsequence Bounds |
| `LempelZiv78Asymptotics` | 5 | Asymptotic Sublinearity of the Lempel–Ziv (LZ78) Phrase Count |
| `Local/Expander` | 12 | Unbalanced Bipartite Expanders and Zero-Error Sparse-Vector Compression |
| `Local/SourceCode` | 4 | Typical-Set Tail Bounds and Strongly Local Block Source Coding |
| `OneToOneCode/Basic` | 37 | One-to-One Source Codes, Radix Unranking, and Optimal Expected Length |
| `OneToOneCode/Bounds` | 44 | Entropic Length Bounds for One-to-One Source Codes |
| `SlidingWindow` | 45 | Sliding-Window Longest Prefix Match and Lempel–Ziv Codelengths |
| `UniversalPrefixCodes` | 40 | Sardinas–Patterson Unique Decodability, Elias γ/δ, and Golomb–Rice Codes |
| `WeightShellMonomialInterop/WeightShellEnumerator` | 38 | Constant-Weight Shells, Zero-Count Shells, and Semilinear Weight Enumerators |

### Base-$b$ Softmax, Shannon–Fano–Elias Interval Coding, and Causal Source Duality

`PaperLib.InformationTheory.SourceCoding.ArithmeticCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/SourceCoding/ArithmeticCoding.lean) · 72 public theorems · 16 definitions · 1,140 lines

This module develops base-$b$ log-sum-exp and softmax probability distributions, complete binary prefix codes and their sequential context-dependent compositions, Shannon–Fano–Elias dyadic interval coding, and the prediction–compression duality for causal sequential probability processes:

1. **Base-$b$ log-sum-exp, softmax, and finite softmax `PMF`s**: `PaperLib.Finset.logSumExpBase` and `PaperLib.Finset.softmaxBase` with base-$b$ shift, ratio, and monotonicity properties, together with the normalized finite probability mass functions `PaperLib.PMF.ofSoftmax` and `PaperLib.PMF.ofSoftmaxBase`.
2. **Complete binary prefix codes and sequential composition**: Kraft-equality prefix codes (`PaperLib.InformationTheory.IsCompletePrefixCode`), stateless block concatenation (`PaperLib.InformationTheory.iterEncode`), and context-dependent sequential prefix encoding (`PaperLib.InformationTheory.seqIterEncodeAux`, `PaperLib.InformationTheory.seqIterEncode`) with global injectivity over nontrivial alphabets.
3. **Shannon–Fano–Elias dyadic interval coding**: dyadic ceiling lengths `PaperLib.InformationTheory.shannonFanoEliasLength`, Kraft half-sum bound, dyadic subinterval containment (`PaperLib.InformationTheory.dyadicInterval_subset_Ico`), and binary prefix-free / uniquely decodable existence with pointwise and expected $H_2(p) + 2$ redundancy bounds.
4. **Causal sequential sources and prediction–compression duality**: causal conditional kernels `PaperLib.InformationTheory.CausalSource`, sequence prefixes `PaperLib.InformationTheory.seqPrefix`, joint trajectory laws `PaperLib.InformationTheory.CausalSource.seqPMF`, empirical cross-entropy rates in nats and bits (`crossEntropyRate`, `crossEntropyRateBits`), induced softmax sources from complete prefix codes (`ofCompletePrefixCode`), and sequential block-code achievability within $2 / n$ bits per symbol.
5. **Concrete positive and negative witnesses**: complete ternary Huffman-tree prefix code on `Fin 3`, strict $> H_2(p) + 1$ Shannon–Fano–Elias redundancy on `Bool`, and an incomplete prefix-free binary code on `Bool`.

**Main declarations**

- `PaperLib.Finset.logSumExpBase`, `PaperLib.Finset.logSumExpBase_def`, `PaperLib.Finset.logSumExpBase_empty`, `PaperLib.Finset.logSumExpBase_singleton`, `PaperLib.Finset.logSumExpBase_add_const`, `PaperLib.Finset.le_logSumExpBase`: base-$b$ finite log-sum-exp functional and its basic shift and lower-bound properties.
- `PaperLib.Finset.softmaxBase`, `PaperLib.Finset.softmaxBase_def`, `PaperLib.Finset.softmaxBase_apply`, `PaperLib.Finset.softmaxBase_empty`, `PaperLib.Finset.softmaxBase_nonneg`, `PaperLib.Finset.softmaxBase_pos`, `PaperLib.Finset.softmaxBase_le_one`, `PaperLib.Finset.sum_softmaxBase`, `PaperLib.Finset.logb_softmaxBase`, `PaperLib.Finset.softmaxBase_add_const`, `PaperLib.Finset.softmaxBase_eq_softmax`, `PaperLib.Finset.softmaxBase_ratio_eq`, `PaperLib.Finset.softmaxBase_ratio_lt_of_lt`: base-$b$ softmax weights and pairwise ratio identities.
- `PaperLib.PMF.ofSoftmax`, `PaperLib.PMF.ofSoftmax_def`, `PaperLib.PMF.ofSoftmax_apply`, `PaperLib.PMF.ofSoftmax_ne_zero`, `PaperLib.PMF.toReal_ofSoftmax_apply`, `PaperLib.PMF.ofSoftmax_add_const`, `PaperLib.PMF.ofSoftmaxBase`, `PaperLib.PMF.ofSoftmaxBase_def`, `PaperLib.PMF.ofSoftmaxBase_apply`, `PaperLib.PMF.ofSoftmaxBase_ne_zero`, `PaperLib.PMF.toReal_ofSoftmaxBase_apply`, `PaperLib.PMF.ofSoftmaxBase_add_const`, `PaperLib.PMF.ofSoftmaxBase_exp_one`: finite softmax probability mass functions in natural and arbitrary positive bases.
- `PaperLib.InformationTheory.IsCompletePrefixCode`, `PaperLib.InformationTheory.isCompletePrefixCode_def`, `PaperLib.InformationTheory.isCompletePrefixCode_iff`, `PaperLib.InformationTheory.IsCompletePrefixCode.isPrefixFreeCode`, `PaperLib.InformationTheory.IsCompletePrefixCode.sum_pow_length_eq_one`, `PaperLib.InformationTheory.iterEncode`, `PaperLib.InformationTheory.iterEncode_def`, `PaperLib.InformationTheory.iterEncode_nil`, `PaperLib.InformationTheory.iterEncode_cons`, `PaperLib.InformationTheory.iterEncode_append`, `PaperLib.InformationTheory.length_iterEncode`, `PaperLib.InformationTheory.IsPrefixFreeCode.iterEncode_injective`, `PaperLib.InformationTheory.seqIterEncodeAux`, `PaperLib.InformationTheory.seqIterEncode`, `PaperLib.InformationTheory.seqIterEncode_def`, `PaperLib.InformationTheory.seqIterEncode_nil`, `PaperLib.InformationTheory.seqIterEncode_append_singleton`, `PaperLib.InformationTheory.length_seqIterEncode_append_singleton`, `PaperLib.InformationTheory.seqIterEncode_injective`: complete binary prefix codes and sequential concatenation encoders.
- `PaperLib.InformationTheory.shannonFanoEliasLength`, `PaperLib.InformationTheory.shannonFanoEliasLength_def`, `PaperLib.InformationTheory.shannonFanoEliasLength_of_eq_zero`, `PaperLib.InformationTheory.shannonFanoEliasLength_of_ne_zero`, `PaperLib.InformationTheory.one_le_shannonFanoEliasLength_of_ne_zero`, `PaperLib.InformationTheory.shannonFanoEliasLength_lt_neg_logb_add_two`, `PaperLib.InformationTheory.sum_one_div_two_pow_shannonFanoEliasLength_le_half`, `PaperLib.InformationTheory.dyadicInterval_subset_Ico`, `PaperLib.InformationTheory.exists_isPrefixFreeCode_dyadic_bounds`, `PaperLib.InformationTheory.exists_isUniquelyDecodableCode_dyadic_bounds`: Shannon–Fano–Elias dyadic interval coding and redundancy bounds.
- `PaperLib.InformationTheory.CausalSource`, `PaperLib.InformationTheory.seqPrefix`, `PaperLib.InformationTheory.seqPrefix_def`, `PaperLib.InformationTheory.seqPrefix_zero`, `PaperLib.InformationTheory.length_seqPrefix`, `PaperLib.InformationTheory.seqPrefix_snoc`, `PaperLib.InformationTheory.CausalSource.seqPMF`, `PaperLib.InformationTheory.CausalSource.seqPMF_zero`, `PaperLib.InformationTheory.CausalSource.seqPMF_succ`, `PaperLib.InformationTheory.CausalSource.toReal_seqPMF_apply`, `PaperLib.InformationTheory.CausalSource.seqPMF_ne_zero_iff`, `PaperLib.InformationTheory.CausalSource.crossEntropyRate`, `PaperLib.InformationTheory.CausalSource.crossEntropyRate_def`, `PaperLib.InformationTheory.CausalSource.crossEntropyRateBits`, `PaperLib.InformationTheory.CausalSource.crossEntropyRateBits_def`, `PaperLib.InformationTheory.CausalSource.crossEntropyRateBits_eq_div_log_two`, `PaperLib.InformationTheory.CausalSource.crossEntropyRate_nonneg`, `PaperLib.InformationTheory.CausalSource.crossEntropyRateBits_nonneg`, `PaperLib.InformationTheory.CausalSource.neg_logb_seqPMF_div_eq_crossEntropyRateBits`, `PaperLib.InformationTheory.CausalSource.ofCompletePrefixCode`, `PaperLib.InformationTheory.CausalSource.toReal_ofCompletePrefixCode_apply`, `PaperLib.InformationTheory.CausalSource.crossEntropyRateBits_ofCompletePrefixCode`, `PaperLib.InformationTheory.CausalSource.exists_isPrefixFreeCode_rate_le_add_two_div`: causal sources, cross-entropy rates, and prediction–compression duality.
- `PaperLib.InformationTheory.exists_fin_three_isCompletePrefixCode`, `PaperLib.InformationTheory.exists_bool_shannonFanoElias_strict_gt_one`, `PaperLib.InformationTheory.exists_bool_not_isCompletePrefixCode`: concrete positive and negative witnesses.

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Said 2023](https://doi.org/10.48550/arxiv.2302.00819), *Introduction to arithmetic coding -- theory and practice*


### Huffman Prefix Trees and Optimality of Bottom-Up Sibling Merging

`PaperLib.InformationTheory.SourceCoding.Core.HuffmanCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/SourceCoding/Core/HuffmanCoding.lean) · 42 public theorems · 18 definitions · 966 lines

Flags: 1 formalization caveat

Full binary prefix-code trees (`HuffmanTree`), prefix-freeness of induced leaf codewords (`HuffmanTree.isPrefixFreeCode_codeword`), weighted external path length identities, the Huffman exchange lemma (`HuffmanTree.huffmanTree_exchange_le`), merge reduction identities (`HuffmanTree.weightedPathLength_expandLeaf`, `HuffmanTree.weightedPathLength_collapseSiblings`), recursive bottom-up sibling merging (`huffmanBuild`, `huffmanTree`, `huffmanCode`), and Huffman optimality (`huffmanSiblingMerge_optimalPrefixCode`).

**Public declarations** (extracted from source; the module docstring lists none)

`HuffmanTree`, `leaves`, `UniqueLeavesOn`, `maxDepth`, `findCodeword`, `codeword`, `depth`, `isPrefixFreeCode_codeword`, `sumWeights`, `weightedPathLength`, `weightedPathLength_eq_sum_mul_depth`, `weightedPathLength_eq_expectedCodeLength`, `AreSiblings`, `AreDeepestSiblings`, `exists_deepest_siblings`, `swapLeaves`, `weightedPathLength_swapLeaves_sub`, `huffmanTree_exchange_le`, `huffmanTree_optimal_exchange_siblings`, `expandLeaf`, `collapseSiblings`, `weightedPathLength_expandLeaf`, `weightedPathLength_collapseSiblings`, `exists_huffmanTree_depth_le_of_isPrefixFree`, `popMinPair`, `huffmanBuild`, `huffmanTree`, `huffmanCode`, `isPrefixFreeCode_huffmanCode`, `huffmanSiblingMerge_optimalPrefixCode`, `exists_huffman_witness`

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Huffman 2006](https://doi.org/10.1007/bf02837279), *A method for the construction of minimum-redundancy codes*


### Kraft-McMillan Characterization and Shannon Noiseless Source Coding

`PaperLib.InformationTheory.SourceCoding.Core.KraftShannon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/SourceCoding/Core/KraftShannon.lean) · 21 public theorems · 2 definitions · 576 lines

Constructive Kraft existence (`kraftExist_prefixFree_of_sum_le_one`), explicit McMillan $k$-th tensor-power bound (`mcmillan_tensorPower_bound`), prefix-free / uniquely decodable length-realizability equivalence (`kraftMcMillan_uniquelyDecodable_iff`), optimal $D$-ary prefix-free expected length (`optimalPrefixExpectedLength`), Shannon noiseless source coding sandwich (`shannonSourceCoding_expectedLength_sandwich`), Cover--Thomas competitive optimality (`shannonCompetitiveOptimality_le`), and concrete separating witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`kraftExist_prefixFree_of_sum_le_one`, `kraftExist_prefixFree_fin_of_sum_le_one`, `mcmillan_tensorPower_bound`, `mcmillan_le_one_of_tensorPower`, `exists_isPrefixFreeCode_length_iff_sum_le_one`, `exists_isUniquelyDecodableCode_length_iff_sum_le_one`, `kraftMcMillan_uniquelyDecodable_iff`, `kraftMcMillan_uniquelyDecodable_iff_of_pos_length`, `optimalPrefixExpectedLength`, `optimalPrefixExpectedLength_nonneg`, `optimalPrefixExpectedLength_le_expectedCodeLength`, `optimalPrefixExpectedLength_le_expectedCodeLength_of_uniquelyDecodable`, `optimalPrefixExpectedLength_eq_sInf_kraft`, `exists_isPrefixFreeCode_shannon_le_base`, `shannonSourceCoding_expectedLength_sandwich`, `shannonSourceCoding_expectedLength_le`, `expectedCodeLength_eq_pmfEntropyBase_iff_code`, `shannonCompetitiveOptimality_ideal_le`, `shannonCompetitiveOptimality_le`, `IsUniquelyDecodableCode.shannonCompetitiveOptimality_le`, `exists_kraftShannon_witness`

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Shannon 1948](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x), *A Mathematical Theory of Communication*


### Weak Typicality, the I.I.D. Asymptotic Equipartition Property, and Block Source Coding

`PaperLib.InformationTheory.SourceCoding.Core.TypicalityAEP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/SourceCoding/Core/TypicalityAEP.lean) · 22 public theorems · 3 definitions · 937 lines

Weakly typical sets $\mathcal{A}_\varepsilon^{(n)}(p)$ over finite alphabets via the normalized sample surprisal $-\frac{1}{n}\log_D p^{\otimes n}(x^n)$, second-moment / Chebyshev proof of the i.i.d. asymptotic equipartition property (`PaperLib.InformationTheory.SourceCoding.typicalSet_shannonMcMillan_aep`), probability concentration $\Pr\{X^n \in \mathcal{A}_\varepsilon^{(n)}(p)\} \to 1$, typical-set cardinality sandwich $(1-\varepsilon) D^{n(H_D(p)-\varepsilon)} \le |\mathcal{A}_\varepsilon^{(n)}(p)| \le D^{n(H_D(p)+\varepsilon)}$, and asymptotically optimal typical-set block source coding (`PaperLib.InformationTheory.SourceCoding.blockCoding_rate_tendsto_entropy`, `PaperLib.InformationTheory.SourceCoding.exists_typicalSet_blockCode_of_lt`).

**Main definitions**

- `PaperLib.InformationTheory.SourceCoding.sampleSurprisal`: normalized base-$D$ sample surprisal $-\frac{1}{n} \log_D p^{\otimes n}(x)$ of a block `x : Fin n → X`.
- `PaperLib.InformationTheory.SourceCoding.weaklyTypicalSet`: the $\varepsilon$-weakly typical set $\mathcal{A}_\varepsilon^{(n)}(p)$ in base $D$.

**Main results**

- `PaperLib.InformationTheory.SourceCoding.sampleSurprisal_nonneg`, `PaperLib.InformationTheory.SourceCoding.sampleSurprisal_expectation`, `PaperLib.InformationTheory.SourceCoding.sampleSurprisal_secondMoment_sub_le`: nonnegativity, expectation $H_D(p)$, and $O(1/n)$ second-moment concentration of sample surprisal.
- `PaperLib.InformationTheory.SourceCoding.rpow_le_toReal_pi_of_mem_weaklyTypicalSet`, `PaperLib.InformationTheory.SourceCoding.toReal_pi_le_rpow_of_mem_weaklyTypicalSet`: uniform pointwise probability bounds on $\mathcal{A}_\varepsilon^{(n)}(p)$.
- `PaperLib.InformationTheory.SourceCoding.toOuterMeasure_compl_weaklyTypicalSet_le`, `PaperLib.InformationTheory.SourceCoding.tendsto_toOuterMeasure_weaklyTypicalSet_one`: Chebyshev complement tail bound and weak-law concentration for weakly typical sets.
- `PaperLib.InformationTheory.SourceCoding.ncard_weaklyTypicalSet_le`, `PaperLib.InformationTheory.SourceCoding.eventually_le_ncard_weaklyTypicalSet`, `PaperLib.InformationTheory.SourceCoding.typicalSet_shannonMcMillan_aep`: cardinality sandwich and combined i.i.d. asymptotic equipartition property.
- `PaperLib.InformationTheory.SourceCoding.blockCoding_rate_tendsto_entropy`, `PaperLib.InformationTheory.SourceCoding.exists_typicalSet_blockCode_of_lt`: block source-coding rate convergence to $H_{|A|}(p)$ and typical-set prefix-free block code achievability.

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Shannon 1948](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x), *A Mathematical Theory of Communication*


### Process Entropy Rate, Shannon–McMillan–Breiman, and the Cover–King Lower Bound

`PaperLib.InformationTheory.SourceCoding.CoverKing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/SourceCoding/CoverKing.lean) · 26 public theorems · 7 definitions · 1,110 lines

Flags: 1 formalization caveat

This module formalizes the process-level Shannon–McMillan–Breiman theorem in nats and bits, the Cover–King / Barron sequential cross-entropy lower bound for ergodic finite-alphabet processes, the ergodic limit theorem for stationary finite-memory causal predictors, and non-degenerate binary Bernoulli witnesses:

1. **Base-$2$ process entropy rate and process Shannon–McMillan–Breiman**: `PaperLib.InformationTheory.coordFinpartition`, `PaperLib.InformationTheory.processEntropyRate`, and `PaperLib.InformationTheory.processEntropyRateBits`, together with the exact cylinder-fiber identification for the partition information function, nonnegativity, the alphabet bound $\log_2 |A|$, almost-everywhere positivity of realized prefix probabilities, and almost-everywhere convergence of $-\frac{1}{n}\log_2 p_n(X_0^{n-1})$ to `processEntropyRateBits μ X`.
2. **Cover–King (1978) / Barron (1985) sequential cross-entropy lower bound**: for any full-support causal source `src : CausalSource A` and any ergodic finite-alphabet process, the likelihood ratio $q_n(X_0^{n-1}) / p_n(X_0^{n-1})$ has expectation at most $1$, yielding the unconditional extended-real `liminf` bound `PaperLib.InformationTheory.CausalSource` `.ae_processEntropyRateBits_le_liminf_ereal_crossEntropyRateBits`, the real-valued `liminf` bound `PaperLib.InformationTheory.CausalSource` `.ae_processEntropyRateBits_le_liminf_crossEntropyRateBits` (together with its uniform-positivity specialization), and the convergent-rate bound `PaperLib.InformationTheory.CausalSource.ae_processEntropyRateBits_le_of_tendsto`.
3. **Stationary finite-memory causal predictors**: `PaperLib.InformationTheory.CausalSource.ofFiniteMemory` embeds any memory-$M$ predictor `(Fin M → A) → PMF A` into `CausalSource A`, and Birkhoff's pointwise ergodic theorem yields almost-everywhere convergence of its empirical cross-entropy rate to the stationary expected log-loss, bounded below by `processEntropyRateBits μ X`.
4. **Concrete non-degenerate witnesses**: on the fair coin-flip Bernoulli shift on `ℕ → Bool`, the process entropy rate is $1$ bit, the uniform predictor attains equality $1$, and the biased $(1/4, 3/4)$ predictor converges a.s. to a deterministic limit strictly greater than $1$.

**Main declarations**

- `PaperLib.InformationTheory.coordFinpartition`, `PaperLib.InformationTheory.coordFinpartition_def`, `PaperLib.InformationTheory.measurableSet_of_mem_coordFinpartition`, `PaperLib.InformationTheory.dynamicalRefinement_coordFinpartition`, `PaperLib.InformationTheory.infoFun_pathLaw_dynamicalRefinement_coordFinpartition`
- `PaperLib.InformationTheory.processEntropyRate`, `PaperLib.InformationTheory.processEntropyRate_def`, `PaperLib.InformationTheory.processEntropyRateBits`, `PaperLib.InformationTheory.processEntropyRateBits_def`, `PaperLib.InformationTheory.processEntropyRate_nonneg`, `PaperLib.InformationTheory.processEntropyRateBits_nonneg`, `PaperLib.InformationTheory.processEntropyRateBits_le_logb_card`, `PaperLib.InformationTheory.ae_prefixLaw_pos`, `PaperLib.InformationTheory.ae_tendsto_neg_log_prefixLaw_div`, `PaperLib.InformationTheory.ae_tendsto_neg_logb_prefixLaw_div`
- `PaperLib.InformationTheory.CausalSource.ae_processEntropyRateBits_le_liminf_*` (`ereal_crossEntropyRateBits`, `crossEntropyRateBits`, `crossEntropyRateBits_of_pos`, and `ae_processEntropyRateBits_le_of_tendsto`)
- `PaperLib.InformationTheory.CausalSource.ofFiniteMemory`, `PaperLib.InformationTheory.CausalSource.ofFiniteMemory_def`, `PaperLib.InformationTheory.CausalSource.ofFiniteMemory_of_le`, `PaperLib.InformationTheory.CausalSource.ofFiniteMemory_of_lt`, `PaperLib.InformationTheory.CausalSource.ofFiniteMemory_zero`, `PaperLib.InformationTheory.CausalSource.ofFiniteMemory_ne_zero`, `PaperLib.InformationTheory.CausalSource.ae_tendsto_crossEntropyRateBits_ofFiniteMemory`, `PaperLib.InformationTheory.CausalSource.processEntropyRateBits_le_integral_ofFiniteMemory`
- `PaperLib.InformationTheory.processEntropyRateBits_uniformBoolShift`, `PaperLib.InformationTheory.exists_causalSource_uniformBoolShift_eq_processEntropyRateBits`, `PaperLib.InformationTheory.exists_causalSource_uniformBoolShift_strict_gt_processEntropyRateBits`

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Cover & King 1978](https://doi.org/10.1109/tit.1978.1055912), *A convergent gambling estimate of the entropy of English*; [Barron 1985](https://doi.org/10.1214/aop/1176992813), *The Strong Ergodic Theorem for Densities: Generalized Shannon-McMillan-Breiman Theorem*


### Prefix-Free Encodable Combinators, Elias Codes ($\gamma, \delta, \omega$), and Kraft–McMillan

`PaperLib.InformationTheory.SourceCoding.EliasKraftOmega` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/SourceCoding/EliasKraftOmega.lean) · 90 public theorems · 33 definitions · 1,404 lines

Flags: 2 formalization caveats

This module develops self-delimiting prefix-free encodings, algebraic and inductive type combinators, Elias's universal integer codes ($\gamma, \delta, \omega$), and the countable Kraft–McMillan characterization over binary alphabets under standard Lean axioms:

1. **`PaperLib.InformationTheory.SourceCoding.PrefixFreeEncoding`**: Typeclass equipping `α : Type*` with nonempty `encode : α → List Bool` and streaming `decodeStep : List Bool → Option (α × List Bool)` satisfying `decodeStep (encode a ++ rest) = some (a, rest)`, yielding `toEncodable`, `isPrefixFree_range`, `isUniquelyDecodable_range`, `concatEncode`, `concatDecode`, `concatEncodeEmb`, and closures under `PUnit`, `Bool`, `Fin n`, `α × β`, `α ⊕ β`, `List α`, `BinaryTree α`, and `Equiv`.
2. **`eliasGammaDeltaOmega_prefixFree_uniqueConcat`**: Textbook Elias $\gamma$, $\delta$, and recursive $\omega$ codes on `ℕ+` (and shifted `ℕ`), verified via `omegaDecodeAux 1 (omegaBody n ++ r) = omegaDecodeAux n r`, sharp length formulas, `Real.logb 2` bounds, stream embeddings, and separation witnesses.
3. **`kraftMcMillan_countablePrefixFree_iff`**: For `[Countable ι]` and `ℓ : ι → ℕ`, `(∃ c : ι → List Bool, Function.Injective c ∧ InformationTheory.IsPrefixFree (Set.range c) ∧ ∀ i, (c i).length = ℓ i) ↔ ∑' i : ι, (2 : ℝ≥0∞)⁻¹ ^ ℓ i ≤ 1`, plus `ℝ`, `InformationTheory.IsUniquelyDecodable` (`[Nontrivial ι]`), and `tsum_real_two_inv_pow_length_le_one_of_isUniquelyDecodable` bounds.

**Public declarations** (extracted from source; the module docstring lists none)

`bitsMSB`, `stepMSB`, `foldl_stepMSB_bitsMSB`, `foldl_stepMSB_bitsMSB_log`, `foldl_stepMSB_bitsMSB_lt`, `bitsEquivNat`, `log_bitsEquivNat_add_one`, `PrefixFreeEncoding`, `decodeStep_encode`, `encode_length_pos`, `encode_prefix_iff`, `encode_injective`, `isPrefixFree_range`, `isUniquelyDecodable_range`, `toEncodable`, `log_toEncodable_encode_add_one`, `concatEncode`, `concatDecodeAux`, `concatDecode`, `concatDecode_concatEncode`, `concatEncode_injective`, `concatEncodeEmb`, `ofEquiv`, `listEncode`, `listDecodeAux`, `binaryTreeEncode`, `binaryTreeDecodeAux`, `eliasGamma`, `eliasGammaDecodeStep`, `eliasGamma_ne_nil`, `eliasGammaDecodeStep_append`, `eliasGamma_length`, `eliasGamma_length_le_logb`, `logb_lt_eliasGamma_length`, `eliasGammaEncoding`, `eliasGammaNat`, `eliasGammaNatEncoding`, `eliasGammaNat_length`, `eliasDelta`, `eliasDeltaDecodeStep` …

**Literature-linked results**

- *theorem, close match* — Exact codeword-length formulas, iterated logarithm length sum for Elias omega, prefix-freeness, and unique concatenation decoding. (4 declarations; Li & Vitányi 2019)
- *theorem, close match* — Countable binary Kraft-McMillan equivalence characterizing prefix-free and uniquely decodable codeword length families by sum_i 2^(-l_i) &lt;= 1. (4 declarations; Cover & Thomas 2006)

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; Li & Vitányi 2019, *An Introduction to Kolmogorov Complexity and Its Applications*


### Aperiodic-to-Periodic Golay Folding, DFT Flatness, and OFDM Crest Factor

`PaperLib.InformationTheory.SourceCoding.GolayAperiodicPeriodicInterop.GolayComplementaryAperiodicToPeriodicCazacBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/SourceCoding/GolayAperiodicPeriodicInterop/GolayComplementaryAperiodicToPeriodicCazacBridge.lean) · 41 public theorems · 5 definitions · 995 lines

This module bridges the aperiodic Golay complementary sequence theory on `Fin N → ℂ` (`PaperLib.InformationTheory.Coding.ComplementarySeq.Basic`), the periodic correlation and CAZAC theory on `ZMod N → ℂ` (`PaperLib.InformationTheory.Coding.Cazac.Basic`, `PaperLib.InformationTheory.Coding.Cazac.Bjorck`), and the discrete ambiguity framework (`PaperLib.InformationTheory.Coding.Cazac.Ambiguity`, `PaperLib.InformationTheory.Coding.AmbiguitySequence.Basic`):

1. **Aperiodic-to-periodic modulo-$N$ folding**: relates `PaperLib.InformationTheory.ComplementarySeq.aperiodicCrossCorr` and `PaperLib.InformationTheory.ComplementarySeq.aperiodicAutoCorr` wrapped over lags $\tau$ and $\tau - N$ ($0 \le \tau < N$) to `PaperLib.ZMod.periodicCrossCorr`, `PaperLib.ZMod.periodicAutoCorr`, and the zero-Doppler slice of `PaperLib.InformationTheory.periodicAmbiguity`.
2. **Induced periodic complementary pairs and sets + DFT flatness**: defines `InformationTheory.CazacGolaySiloInterop.IsPeriodicComplementaryPair` and `InformationTheory.CazacGolaySiloInterop.IsPeriodicComplementarySet`, proves closure under symmetry, conjugation, and unit-modulus scaling, shows that every Golay complementary pair or set folds to a periodic complementary pair or set, and establishes the Wiener--Khinchin DFT flatness characterization.
3. **Continuous trigonometric spectrum and OFDM PAPR / crest factor**: defines `InformationTheory.CazacGolaySiloInterop.trigSpectrum` and `InformationTheory.CazacGolaySiloInterop.peakToMeanPowerRatio`, aligns the DFT grid with `ZMod.dft`, expands the power spectrum in aperiodic autocorrelations, proves the constant-spectrum characterization of Golay pairs via roots-of-unity sampling over $\mathrm{Fin}(2N + 1)$, and derives the $\mathrm{PAPR} \le 2$ (amplitude crest factor $\le \sqrt{2}$) and GCS $\le M$ bounds.
4. **Joint concrete witnesses and negative counterexamples**: certifies the length-$2$ Golay pair and length-$3$ Björck CAZAC sequence jointly under standard Lean axioms, and refutes periodic complementarity and the $\mathrm{PAPR} \le 2$ bound on constant-one sequences.

**Main declarations**

- `InformationTheory.CazacGolaySiloInterop.aperiodicCrossCorr_wrapSum_eq_periodicCrossCorr`, `InformationTheory.CazacGolaySiloInterop.aperiodicAutoCorr_wrapSum_eq_periodicAutoCorr`, `InformationTheory.CazacGolaySiloInterop.aperiodicAutoCorr_wrapSum_eq_periodicZeroDoppler`: modulo-$N$ folding identities from aperiodic correlation to periodic correlation and ambiguity.
- `InformationTheory.CazacGolaySiloInterop.IsPeriodicComplementaryPair`, `InformationTheory.CazacGolaySiloInterop.IsPeriodicComplementarySet`, `InformationTheory.CazacGolaySiloInterop.isPeriodicComplementaryPair_of_isGolayComplementaryPair`, `InformationTheory.CazacGolaySiloInterop.isPeriodicComplementaryPair_iff_dft_norm_sq_sum_const`: periodic complementary sequences, induced Golay folding, and DFT spectral flatness.
- `InformationTheory.CazacGolaySiloInterop.trigSpectrum`, `InformationTheory.CazacGolaySiloInterop.peakToMeanPowerRatio`, `InformationTheory.CazacGolaySiloInterop.isGolayComplementaryPair_iff_powerSpectrum_const`, `InformationTheory.CazacGolaySiloInterop.golayPair_crestFactor_peakToMean_le_two`, `InformationTheory.CazacGolaySiloInterop.golayPair_amplitudeCrestFactor_le_sqrt_two`: continuous trigonometric spectrum, constant-spectrum criterion, and OFDM crest-factor bounds.
- `InformationTheory.CazacGolaySiloInterop.lengthTwoGolay_bjorckThree_witness`, `InformationTheory.CazacGolaySiloInterop.not_isPeriodicComplementaryPair_constOne_two`, `InformationTheory.CazacGolaySiloInterop.peakToMeanPowerRatio_constOne_four`: concrete joint witness and negative sharpness counterexamples.

**Sources**: [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Golay 1961](https://doi.org/10.1109/tit.1961.1057620), *Complementary series*


### Ternary and Binary Golay Puncturing Carrier Equivalences and Sphere-Packing Perfection

`PaperLib.InformationTheory.SourceCoding.GolayPunctureCarrierInterop.TernaryBinaryGolayPuncturedCodeEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/SourceCoding/GolayPunctureCarrierInterop/TernaryBinaryGolayPuncturedCodeEquiv.lean) · 40 public theorems · 11 definitions · 981 lines

This module establishes explicit linear-code carrier equivalences, systematic encoding compatibility, additive-code puncturing/shortening identifications, Hamming sphere-packing perfection, and dual self-orthogonality parameters bridging the extended ternary Golay code `[12, 6, 6]_3`, the canonical punctured ternary Golay code `[11, 6, 5]_3`, and the extended and punctured binary Golay codes `[24, 12, 8]_2` and `[23, 12, 7]_2`. All results are proved under standard Lean axioms on canonical `TauCeti.TernaryGolay`, `InformationTheory.TernaryGolay`, and `TauCeti.BinaryGolay` carriers.

**Main definitions**

- `PaperLib.InformationTheory.SourceCoding.ternaryGolayPunctureEquiv`: Hamming-isometric linear equivalence between `TauCeti.punctureAt TauCeti.TernaryGolay.code (Fin.last 11)` and `InformationTheory.TernaryGolay.puncturedCode`.
- `PaperLib.InformationTheory.SourceCoding.ternaryGolayPuncturedEncodingEquiv`: systematic encoding equivalence `(Fin 6 → ZMod 3) ≃ₗ[ZMod 3] InformationTheory.TernaryGolay.puncturedCode`.
- `PaperLib.InformationTheory.SourceCoding.ternaryGolayEncodingToPunctureAtEquiv`: coordinate restriction equivalence from `TauCeti.TernaryGolay.code` onto `TauCeti.punctureAt code i`.
- `PaperLib.InformationTheory.SourceCoding.ternaryGolayShortenEquiv`: dual linear equivalence between `TauCeti.shortenAt TauCeti.TernaryGolay.code (Fin.last 11)` and `InformationTheory.TernaryGolay.puncturedCode.euclideanDual`.
- `PaperLib.InformationTheory.SourceCoding.binaryGolayPuncturedCoordEquiv`, `PaperLib.InformationTheory.SourceCoding.binaryGolayPuncturedCode`, `PaperLib.InformationTheory.SourceCoding.binaryGolayPuncturedGenerator`: canonical `Fin 23` punctured binary Golay code and its `12 × 23` systematic generator matrix.
- `PaperLib.InformationTheory.SourceCoding.binaryGolayPunctureEquiv`, `PaperLib.InformationTheory.SourceCoding.binaryGolayEncodingToPunctureAtEquiv`: Hamming-isometric linear equivalence onto `binaryGolayPuncturedCode` and coordinate-restriction equivalence at every `i : Fin 24`.

**Main results**

- `PaperLib.InformationTheory.SourceCoding.isPerfectCode_reindex_iff`, `PaperLib.InformationTheory.SourceCoding.coveringRadius_reindex`: universe-polymorphic transport of Hamming sphere-packing perfection and covering radius along coordinate reindexing `TauCeti.reindex`.
- `PaperLib.InformationTheory.SourceCoding.ternaryGolay_puncture_carrierEquiv`, `PaperLib.InformationTheory.SourceCoding.ternaryGolayPunctureEquiv_comp_encodingEquiv`, `PaperLib.InformationTheory.SourceCoding.ternaryGolay_puncture_additiveCarrier_eq`: commutative diagram and carrier identifications for puncturing and shortening the extended ternary Golay code.
- `PaperLib.InformationTheory.SourceCoding.hammingBallVolume_ternaryGolay_two`, `PaperLib.InformationTheory.SourceCoding.ternaryGolay_perfectSpherePacking`, `PaperLib.InformationTheory.SourceCoding.ternaryGolay_uniqueDecodingRadius_two`, `PaperLib.InformationTheory.SourceCoding.ternaryGolay_dual_selfOrthogonal_params`: `[11, 6, 5]_3` sphere-packing perfection, unique radius-`2` decoding, `[11, 5, 6]_3` self-orthogonal dual non-perfection, and ternary Griesmer bound attainment.
- `PaperLib.InformationTheory.SourceCoding.generatedBy_binaryGolayPuncturedGenerator`, `PaperLib.InformationTheory.SourceCoding.binaryGolay_puncture_additiveCarrier_eq`: row-span and additive-code identifications for the punctured and shortened binary Golay codes.
- `PaperLib.InformationTheory.SourceCoding.finrank_shortenAt_binaryGolay`, `PaperLib.InformationTheory.SourceCoding.hammingNorm_mem_shortenAt_binaryGolay`, `PaperLib.InformationTheory.SourceCoding.hammingMinDist_shortenAt_binaryGolay`, `PaperLib.InformationTheory.SourceCoding.hammingBallVolume_binaryGolay_three`, `PaperLib.InformationTheory.SourceCoding.binaryGolay_dim_selfOrthogonal_params`, `PaperLib.InformationTheory.SourceCoding.binaryGolay_puncturedCode_params_and_perfect`: Griesmer-bound proof of `[23, 11, 8]_2` shortened binary Golay parameters, `[23, 12, 7]_2` radius-`3` sphere-packing perfection `2^12 * (1 + 23 + 253 + 1771) = 2^23`, and self-orthogonal dual parameters.

**Sources**: [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*


### Gallager–van Voorhis Geometric Optimality of Golomb–Rice Codes

`PaperLib.InformationTheory.SourceCoding.GolombGeometricOptimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/SourceCoding/GolombGeometricOptimality.lean) · 3 public theorems · 6 definitions · 1,181 lines

Proves the Gallager–van Voorhis (1975) theorem that for a geometric source `Geom(p)` (`0 < p < 1`) and Golomb parameter `m ≥ 1` satisfying `p ^ m + p ^ (m + 1) ≤ 1 ≤ p ^ (m - 1) + p ^ m`, the Golomb prefix code `golombEncode m` minimizes expected codeword length over all uniquely decodable and prefix-free binary codes on `ℕ`, together with the unified Golomb–Rice bijection, complete Kraft partition, expected-length formulas, and optimality theorem `PaperLib.InformationTheory.SourceCoding.golombRice_geometricSource_prefixBijection`.

**Main results**

- `PaperLib.InformationTheory.SourceCoding.golombEncode_geometric_optimalUniquelyDecodable`: Gallager–van Voorhis optimality over all uniquely decodable binary codes on `ℕ`.
- `PaperLib.InformationTheory.SourceCoding.golombEncode_geometric_optimalPrefixCode`: specialization to prefix-free binary codes.
- `PaperLib.InformationTheory.SourceCoding.golombRice_geometricSource_prefixBijection`: unified Golomb–Rice prefix bijection, complete Kraft partition, Rice and general-`m` geometric expected length, Gallager–van Voorhis optimality, and concrete optimal witnesses.

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*


### D-ary Huffman Prefix Trees, Optimality, and Shannon Bounds

`PaperLib.InformationTheory.SourceCoding.HuffmanPrefixCodes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/SourceCoding/HuffmanPrefixCodes.lean) · 58 public theorems · 20 definitions · 1,388 lines

Flags: 3 formalization caveats

Self-contained theory of full `D`-ary prefix-code trees (`DaryTree`), leaf codewords and prefix-freeness (`DaryTree.isPrefixFreeCode_codeword`), sibling-leaf exchange induction (`DaryTree.daryTree_exchange_le`), zero-padded `D`-ary Huffman optimality over prefix-free and uniquely decodable codes (`daryHuffmanCode_optimalPrefixCode`, `daryHuffmanCode_optimalUniquelyDecodable`), binary equivalence with `huffmanCode`, and Shannon expected-length bounds (`huffmanTree_minimalExpectedLength_shannon`) under standard Lean axioms.

**Main declarations**

- Tree & code API: `DaryTree`, `DaryTree.leaves`, `DaryTree.UniqueLeavesOn`, `DaryTree.maxDepth`, `DaryTree.findCodeword`, `DaryTree.codeword`, `DaryTree.codeword_def`, `DaryTree.depth`, `DaryTree.depth_def`, `DaryTree.map`, `DaryTree.sumWeights`, `DaryTree.weightedPathLength`, `DaryTree.isPrefixFreeCode_codeword`, `DaryTree.weightedPathLength_eq_sum_mul_depth`, `DaryTree.weightedPathLength_swap_sub`.
- Exchange & collapse: `DaryTree.AreSiblingGroup`, `DaryTree.AreDeepestSiblingGroup`, `DaryTree.areDeepestSiblingGroup_iff`, `DaryTree.exists_deepest_siblingGroup`, `DaryTree.daryTree_exchange_le`, `DaryTree.expandLeaf`, `DaryTree.collapseSiblingGroup`, `DaryTree.collapseSiblingGroup_spec`.
- Huffman & Shannon: `daryPadCount`, `daryPadCount_spec`, `daryPadWeight`, `daryHuffmanTree`, `daryHuffmanTree_spec`, `daryHuffmanTree_wpl_eq`, `daryHuffmanCode`, `daryHuffmanCode_def`, `isPrefixFreeCode_daryHuffmanCode`, `daryHuffmanCode_optimalPrefixCode`, `daryHuffmanCode_optimalUniquelyDecodable`, `huffmanTree_minimalExpectedLength_shannon`.

**Literature-linked results**

- *theorem, exact match* — D-ary sibling-group exchange lemma and optimality of zero-padded D-ary Huffman codes over all prefix-free and uniquely decodable D-ary codes. (4 declarations; Huffman 2006; Cover & Thomas 2006)
- *theorem, close match* — Shannon expected codeword-length sandwich bounds H(p) &lt;= L(Huffman) &lt; H(p) + 1. (1 declaration; Shannon 1948; Cover & Thomas 2006)

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Huffman 2006](https://doi.org/10.1007/bf02837279), *A method for the construction of minimum-redundancy codes*; [Shannon 1948](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x), *A Mathematical Theory of Communication*


### Piecewise-Monotonic PMF Interval Binning Convergence

`PaperLib.InformationTheory.SourceCoding.IntervalBinning.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/SourceCoding/IntervalBinning/Convergence.lean) · 15 public theorems · 4 definitions · 782 lines

Piecewise-monotonic probability mass functions `PaperLib.InformationTheory.IsPiecewiseMonotone` and disjoint-interval monotonic mixture distributions `PaperLib.InformationTheory.DisjointIntervalMixture` on finite alphabets `Fin T`, together with non-asymptotic $\mathcal{O}\bigl((s \log_2 T) / (k - 2s)\bigr)$ base-$2$ binned bit-cost redundancy bounds and a unimodal sharpness/non-vacuity witness on $\mathrm{Fin}\,8$. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.InformationTheory.IsPiecewiseMonotone`, `PaperLib.InformationTheory.isPiecewiseMonotone_def`, `PaperLib.InformationTheory.isPiecewiseMonotone_iff`, `PaperLib.InformationTheory.isPiecewiseMonotone_blockPMF`, `PaperLib.InformationTheory.isPiecewiseMonotone_single_iff`: piecewise monotonicity on an interval partition, block conditional monotonicity, and single-bin equivalence.
- `PaperLib.InformationTheory.DisjointIntervalMixture`, `PaperLib.InformationTheory.disjointIntervalMixture_def`, `PaperLib.InformationTheory.disjointIntervalMixture_iff`, `PaperLib.InformationTheory.exists_isPiecewiseMonotone_of_disjointIntervalMixture`, `PaperLib.InformationTheory.disjointIntervalMixture_of_isPiecewiseMonotone`: disjoint-interval monotonic mixtures and equivalence with piecewise-monotonic PMFs.

**Main results**

- `PaperLib.InformationTheory.logb_mul_div_sub_one_mono`: monotonicity of $m \mapsto \frac{m \log_2 m}{m - 1}$ on integers $m \ge 2$.
- `PaperLib.InformationTheory.exists_intervalPartition_piecewiseMonotone_bound`, `PaperLib.InformationTheory.exists_intervalPartition_disjointIntervalMixture_bound`, `PaperLib.InformationTheory.exists_intervalPartition_piecewiseMonotone_simplified_bound`, `PaperLib.InformationTheory.exists_intervalPartition_disjointIntervalMixture_simplified_bound`, `PaperLib.InformationTheory.exists_intervalPartition_piecewiseMonotone_bound_of_le`: base-$2$ binned bit-cost redundancy bounds for $s$-piecewise-monotonic and $s$-component disjoint-interval monotonic mixture distributions using at most $k > 2s$ bins.
- `PaperLib.InformationTheory.exists_fin_eight_bimodal_piecewiseMonotone`: explicit $s = 2$ unimodal distribution on $\mathrm{Fin}\,8$ (strictly increasing on $[0, 3]$ and strictly decreasing on $[4, 7]$, neither globally monotone nor globally antitone).

**Literature-linked results**

- *theorem, close match* — Equivalence between piecewise-monotonic PMFs and disjoint-interval monotonic mixtures, plus non-asymptotic contiguous-binning bit-cost redundancy bounds. (4 declarations; Cover & Thomas 2006; Kurkoski & Yagi 2014)

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Kurkoski & Yagi 2014](https://doi.org/10.1109/tit.2014.2327016), *Quantization of Binary-Input Discrete Memoryless Channels*


### Contiguous Interval Partitions and Binned Entropy

`PaperLib.InformationTheory.SourceCoding.IntervalBinning.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/SourceCoding/IntervalBinning/Defs.lean) · 75 public theorems · 15 definitions · 1,340 lines

Contiguous interval partitions `PaperLib.InformationTheory.IntervalPartition T` of `{0, ..., T - 1}`, canonical constructors and combinators (`single`, `discrete`, `reverse`, `bind`), bin weights, partial entropies, binned bit costs, conditional block distributions `blockPMF`, and exact mixture-decomposition and entropy-comparison theorems. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.InformationTheory.IntervalPartition`, `PaperLib.InformationTheory.IntervalPartition.binSet`, `PaperLib.InformationTheory.IntervalPartition.length`, `PaperLib.InformationTheory.IntervalPartition.IsTrivial`: contiguous interval partitions of `{0, ..., T - 1}`, bin support finsets, bin lengths, and singleton-bin predicate.
- `PaperLib.InformationTheory.IntervalPartition.single`, `PaperLib.InformationTheory.IntervalPartition.discrete`, `PaperLib.InformationTheory.IntervalPartition.reverse`, `PaperLib.InformationTheory.IntervalPartition.blockEmbed`, `PaperLib.InformationTheory.IntervalPartition.bind`, `PaperLib.InformationTheory.IntervalPartition.blockPMF`: canonical interval partitions, order reversal, block coordinate embeddings, partition gluing, and conditional block laws.
- `PaperLib.InformationTheory.IntervalPartition.weight`, `PaperLib.InformationTheory.IntervalPartition.partialEntropyBase`, `PaperLib.InformationTheory.IntervalPartition.binBitCostBase`, `PaperLib.InformationTheory.IntervalPartition.bitCostBase`: bin probability weights, partial base-`D` Shannon entropies, and binned bit costs.

**Main results**

- `PaperLib.InformationTheory.IntervalPartition.sum_length`, `PaperLib.InformationTheory.IntervalPartition.sum_weight`, `PaperLib.InformationTheory.IntervalPartition.sum_partialEntropyBase`: partition sum laws for bin lengths, weights, and partial entropies.
- `PaperLib.InformationTheory.IntervalPartition.binBitCostBase_eq_partialEntropyBase_of_isTrivial`, `PaperLib.InformationTheory.IntervalPartition.partialEntropyBase_le_binBitCostBase`, `PaperLib.InformationTheory.IntervalPartition.pmfEntropyBase_le_bitCostBase`, `PaperLib.InformationTheory.IntervalPartition.binBitCostBase_sub_partialEntropyBase_le`, `PaperLib.InformationTheory.IntervalPartition.bitCostBase_discrete`, `PaperLib.InformationTheory.IntervalPartition.bitCostBase_single_sub_le`: trivial-bin exactness, binwise and global Gibbs' inequalities, and extreme-partition redundancy bounds.
- `PaperLib.InformationTheory.IntervalPartition.bitCostBase_bind_sub_pmfEntropyBase`, `PaperLib.InformationTheory.IntervalPartition.bitCostBase_bind_sub_pmfEntropyBase_blockPMF`, `PaperLib.InformationTheory.IntervalPartition.bitCostBase_bind_sub_pmfEntropyBase_of_forall`, `PaperLib.InformationTheory.IntervalPartition.exists_fin_four_partition_strict_bitCost_gap`: exact grouping-axiom mixture decomposition under gluing and a strict-gap witness on `Fin 4`.

**Literature-linked results**

- *theorem, close match* — Lower bound H_D(p) ≤ bitCostBase and exact grouping-axiom decomposition of binning redundancy under interval-partition refinement. (4 declarations; Shannon 1948; Cover & Thomas 2006)

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Hu & Tucker 1971](https://doi.org/10.1137/0121057), *Optimal Computer Search Trees and Variable-Length Alphabetical Codes*; [Shannon 1948](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x), *A Mathematical Theory of Communication*


### Monotonic PMF Interval Binning and Convergence Bound

`PaperLib.InformationTheory.SourceCoding.IntervalBinning.Monotonic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/SourceCoding/IntervalBinning/Monotonic.lean) · 5 public theorems · 8 definitions · 1,480 lines

Greedy and paired-singleton contiguous interval partitions for monotonic probability mass functions `p : PMF (Fin T)` on finite alphabets, together with non-asymptotic $\mathcal{O}((\log_2 T) / (k - 1))$ base-$2$ binned bit-cost redundancy bounds and a uniform sharpness witness on $\mathrm{Fin}\,9$. All results are proved under standard Lean axioms.

**Main results**

- `PaperLib.InformationTheory.exists_intervalPartition_weight_le`: pure-threshold greedy partition into at most $k \ge 2$ bins whose nontrivial bins each have weight at most $2 / (k - 1)$.
- `PaperLib.InformationTheory.exists_intervalPartition_paired`: paired-singleton greedy partition into at most $k \ge 2$ bins whose nontrivial bins either have weight at most $3 / (2(k - 1))$ or are $2$-element intervals with point masses in $(3 / (4(k - 1)),\, 3 / (2(k - 1))]$.
- `PaperLib.InformationTheory.exists_intervalPartition_monotonic_bound`, `PaperLib.InformationTheory.exists_intervalPartition_monotonic_bound_of_pos`: base-$2$ binned bit-cost redundancy bound $\hat{H}_2(B, p) - H_2(p) \le \frac{3 \log_2 T}{k - 1} \cdot \frac{T}{T - 1}$ for monotonic distributions using at most $k \ge 2$ bins.
- `PaperLib.InformationTheory.exists_fin_nine_uniform_no_small_nontrivial_bin`: sharpness witness on $\mathrm{Fin}\,9$ with $k = 8$ showing every partition has a nontrivial bin of weight at least $2 / 9 > 3 / (2(8 - 1))$.

**Literature-linked results**

- *theorem, close match* — Existence of balanced/paired contiguous interval partitions and O((log₂ T)/(k − 1)) binned entropy redundancy bound for monotonic discrete distributions. (4 declarations; Cover & Thomas 2006; Hu & Tucker 1971)

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Hu & Tucker 1971](https://doi.org/10.1137/0121057), *Optimal Computer Search Trees and Variable-Length Alphabetical Codes*


### Kraft--McMillan, Shannon Source Coding, Shannon--Fano--Elias, and Huffman Optimality

`PaperLib.InformationTheory.SourceCoding.KraftHuffmanShannonFano.KraftMcMillanEntropyLowerBoundHuffman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/SourceCoding/KraftHuffmanShannonFano/KraftMcMillanEntropyLowerBoundHuffman.lean) · 38 public theorems · 6 definitions · 965 lines

Unified theory of variable-length noiseless source coding on finite alphabets, proved under standard Lean axioms:

1. McMillan's tensor-power bound and limit $\sum_x |A|^{-|c(x)|} \le 1$, Kraft's constructive tree-allocation theorem, and the prefix-free $\leftrightarrow$ uniquely decodable $\leftrightarrow$ Kraft-sum equivalence.
2. Shannon's source-coding lower bound $H_{|A|}(p) \le L(p, |c|)$ via Gibbs's KL-divergence nonnegativity, exact $D$-adic equality characterization, and exact Kraft--Gibbs redundancy decomposition separating KL mismatch from Kraft-sum slack $-\log_D K(\ell)$.
3. Shannon--Fano ceiling code upper bound $H_D(p) \le L(p, |c|) < H_D(p) + 1$ (on full support, support-restricted sources, and $n$-fold block codes) together with the explicit cumulative-distribution Shannon--Fano--Elias binary prefix code and its $H_2(p) + 2$ bound.
4. Optimality of Huffman's bottom-up minimum-pair merging over all binary prefix-free and uniquely decodable codes, probability--depth monotonicity, Huffman sandwich bounds, dyadic exactness, and tree depth upper bound `t.maxDepth ≤ S.card - 1`.

**Main definitions**

- `PaperLib.InformationTheory.SourceCoding.kraftSum`: the $D$-ary Kraft sum $\sum_{x \in X} D^{-\ell(x)}$.
- `PaperLib.InformationTheory.SourceCoding.codeRedundancy`: base-$D$ source-coding redundancy $R_D(p, \ell) = L(p, \ell) - H_D(p)$.
- `PaperLib.InformationTheory.SourceCoding.modifiedCumDist`: modified cumulative distribution $\bar{F}(x) = \sum_{y < x} p(y) + \tfrac{1}{2} p(x)$ on a linearly ordered finite alphabet.
- `PaperLib.InformationTheory.SourceCoding.binaryPrefixBits`: first `L` fractional binary bits of a real number.
- `PaperLib.InformationTheory.SourceCoding.sfeCodeword`: explicit Shannon--Fano--Elias binary prefix codeword.

**Main results**

- `PaperLib.InformationTheory.SourceCoding.mcmillan_tensorPower_ineq`, `PaperLib.InformationTheory.SourceCoding.kraftMcMillan_uniquelyDecodable_sum_le_one`, `PaperLib.InformationTheory.SourceCoding.kraft_prefixFreeCode_exists_iff`, `PaperLib.InformationTheory.SourceCoding.kraftMcMillan_prefixFree_uniquelyDecodable_equiv` (and its positive-length variant): McMillan's tensor-power bound, Kraft existence, and realizability equivalences.
- `PaperLib.InformationTheory.SourceCoding.prefixCode_expectedLength_ge_shannonEntropy`, `PaperLib.InformationTheory.SourceCoding.uniquelyDecodableCode_expectedLength_ge_shannonEntropy`, `PaperLib.InformationTheory.SourceCoding.expectedCodeLength_eq_shannonEntropy_iff` (and the uniquely decodable characterization), `PaperLib.InformationTheory.SourceCoding.codeRedundancy_nonneg`, `PaperLib.InformationTheory.SourceCoding.codeRedundancy_mono`, `PaperLib.InformationTheory.SourceCoding.codeRedundancy_eq_klDiv_sub_log_kraftSum`: Shannon source-coding lower bound, $D$-adic equality criterion, and Kraft--Gibbs redundancy decomposition.
- `PaperLib.InformationTheory.SourceCoding.shannonFano_expectedLength_lt_entropy_add_one` (with support-restricted and block-rate variants), `PaperLib.InformationTheory.SourceCoding.isPrefixFreeCode_sfeCodeword`, `PaperLib.InformationTheory.SourceCoding.shannonFanoElias_expectedLength_lt_entropy_add_two`: Shannon--Fano single-symbol, support-restricted, and block-rate bounds, and explicit Shannon--Fano--Elias coding.
- `PaperLib.InformationTheory.SourceCoding.huffmanSiblingMerge_optimalPrefixCode`, `PaperLib.InformationTheory.SourceCoding.huffmanSiblingMerge_optimalUniquelyDecodableCode`, `PaperLib.InformationTheory.SourceCoding.huffmanTree_depth_anti_of_lt`, `PaperLib.InformationTheory.SourceCoding.huffmanCode_expectedLength_le_entropy_add_one`, `PaperLib.InformationTheory.SourceCoding.huffmanCode_expectedLength_lt_entropy_add_one`, `PaperLib.InformationTheory.SourceCoding.huffmanCode_expectedLength_eq_of_dyadic`, `PaperLib.InformationTheory.SourceCoding.huffmanTree_maxDepth_le_card_sub_one`, `PaperLib.InformationTheory.SourceCoding.huffmanCode_length_le_card_sub_one_of_ne_zero`, `PaperLib.InformationTheory.SourceCoding.exists_optimalPrefixCode_length_le_card_sub_one`: Huffman optimality over prefix-free and uniquely decodable codes, depth monotonicity, sandwich bounds, dyadic exactness, and depth cap.

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Shannon 1948](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x), *A Mathematical Theory of Communication*


### Lempel--Ziv (LZ76) Reproducibility, Exhaustive Parsing, and Periodicity Bounds

`PaperLib.InformationTheory.SourceCoding.LempelZiv.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/SourceCoding/LempelZiv/Basic.lean) · 53 public theorems · 9 definitions · 752 lines

This module develops the Lempel--Ziv (1976) exhaustive phrase decomposition (LZ76) over an arbitrary alphabet $\alpha$, establishing structural invariants, injectivity/bit-flip invariance, the periodicity complexity upper bound, the non-final phrase distinctness lower bound, and concrete periodic and aperiodic binary witnesses.

**Main declarations**

- `PaperLib.InformationTheory.lzReproducible`, `PaperLib.InformationTheory.lzReproducible_def`, `PaperLib.InformationTheory.lzReproducible_iff`, `PaperLib.InformationTheory.instDecidableLzReproducible`, `PaperLib.InformationTheory.lzReproducible_iff_isInfix`.
- `PaperLib.InformationTheory.lzPhraseLen`, `PaperLib.InformationTheory.lzPhraseLen_of_le`, `PaperLib.InformationTheory.one_le_lzPhraseLen`, `PaperLib.InformationTheory.add_lzPhraseLen_le`, `PaperLib.InformationTheory.lzReproducible_pred_lzPhraseLen`, `PaperLib.InformationTheory.not_lzReproducible_lzPhraseLen_of_lt`, `PaperLib.InformationTheory.lt_lzPhraseLen_iff`.
- `PaperLib.InformationTheory.lzParseAux`, `PaperLib.InformationTheory.lzParse`, `PaperLib.InformationTheory.lzComplexity`, `PaperLib.InformationTheory.lzParse_flatten`, `PaperLib.InformationTheory.forall_ne_nil_mem_lzParse`, `PaperLib.InformationTheory.lzComplexity_nil`, `PaperLib.InformationTheory.lzComplexity_singleton`, `PaperLib.InformationTheory.one_le_lzComplexity_of_ne_nil`, `PaperLib.InformationTheory.lzComplexity_le_length`, `PaperLib.InformationTheory.lzComplexity_map_of_injective`, `PaperLib.InformationTheory.lzComplexity_replicate`.
- `PaperLib.InformationTheory.lzComplexity_le_of_periodic`, `PaperLib.InformationTheory.nodup_dropLast_lzParse`, `PaperLib.InformationTheory.not_periodic_of_lt_lzComplexity`.
- `PaperLib.InformationTheory.altBoolList`, `PaperLib.InformationTheory.lzComplexity_altBoolList_le`, `PaperLib.InformationTheory.aperiodicBoolWitness`, `PaperLib.InformationTheory.six_le_lzComplexity_aperiodicBoolWitness`, `PaperLib.InformationTheory.not_periodic_aperiodicBoolWitness`.

**Literature-linked results**

- *theorem, exact match* — Proves structural invariants of the LZ76 exhaustive parse (reconstruction by concatenation, distinctness of non-final phrases, and periodicity upper bounds on LZ complexity). (7 declarations; Jacquet & Szpankowski 1995; Louchard & Szpankowski 1995; Ziv & Merhav 1993)

**Sources**: [Jacquet & Szpankowski 1995](https://doi.org/10.1016/0304-3975(94)00298-w), *Asymptotic behavior of the Lempel-Ziv parsing scheme and digital search trees*; [Ziv & Merhav 1993](https://doi.org/10.1109/18.243444), *A measure of relative entropy between individual sequences with application to universal classification*; [Louchard & Szpankowski 1995](https://doi.org/10.1109/18.370149), *Average profile and limiting distribution for a phrase size in the Lempel-Ziv parsing algorithm*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Shields 1996](https://doi.org/10.1090/gsm/013), *The Ergodic Theory of Discrete Sample Paths*


### Elias-Delta Coding, LZ77 Prefix-Free Encoding, and Compression Bounds

`PaperLib.InformationTheory.SourceCoding.LempelZiv.LZ77Code` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/SourceCoding/LempelZiv/LZ77Code.lean) · 29 public theorems · 18 definitions · 1,210 lines

Flags: 1 formalization caveat

This module constructs the Elias-delta prefix-free integer code `PaperLib.InformationTheory.eliasDelta`, the self-overlapping LZ77 pair representation and prefix-free encoder `PaperLib.InformationTheory.lz77Code` built on the Lempel--Ziv exhaustive parse `PaperLib.InformationTheory.lzParse`, and establishes its Ziv--Lempel phrase-count bound, universal asymptotic length bound, and doubled-suffix compression bound under standard Lean axioms.

**Main declarations**

- `PaperLib.InformationTheory.eliasGammaUnary`, `PaperLib.InformationTheory.eliasDelta`, `PaperLib.InformationTheory.decodeEliasDeltaPrefix`, `PaperLib.InformationTheory.decodeEliasDeltaPrefix_append`, `PaperLib.InformationTheory.eliasDelta_injective`, `PaperLib.InformationTheory.isPrefixFree_range_eliasDelta`, `PaperLib.InformationTheory.length_eliasDelta`, `PaperLib.InformationTheory.length_eliasDelta_le`, `PaperLib.InformationTheory.length_eliasDelta_le_real`.
- `PaperLib.InformationTheory.lz77Copy`, `PaperLib.InformationTheory.lz77Step`, `PaperLib.InformationTheory.lz77DecodePairs`, `PaperLib.InformationTheory.lz77EncodePairs`, `PaperLib.InformationTheory.decodeLZ77PairsPrefix`, `PaperLib.InformationTheory.decodeLZ77PairsPrefix_append`, `PaperLib.InformationTheory.lz77EncodePairs_injective`, `PaperLib.InformationTheory.isPrefixFree_range_lz77EncodePairs`.
- `PaperLib.InformationTheory.lz77FindPos`, `PaperLib.InformationTheory.lz77ParseAux`, `PaperLib.InformationTheory.lz77Parse`, `PaperLib.InformationTheory.lz77Code`, `PaperLib.InformationTheory.lz77DecodePairs_lz77Parse`, `PaperLib.InformationTheory.lz77Code_injective`, `PaperLib.InformationTheory.isPrefixFree_range_lz77Code`.
- `PaperLib.InformationTheory.lzComplexity_le_div_add_two_pow`, `PaperLib.InformationTheory.lz77Code_length_asymptotic`, `PaperLib.InformationTheory.length_lz77Code_append_dup_le`.

**Literature-linked results**

- *theorem, exact match* — Proves lossless prefix decoding and length bounds for Elias-delta coding, exact invertibility and prefix-freeness of the LZ77 encoder, the O(n / log₂ n) phrase-count bound, and asymptotic LZ77 codeword length. (8 declarations; Cover & Thomas 2006; Jacquet & Szpankowski 1995; Kärkkäinen, Kempa & Puglisi 2013)

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Kärkkäinen, Kempa & Puglisi 2013](https://doi.org/10.1007/978-3-642-38905-4_19), *Linear Time Lempel-Ziv Factorization: Simple, Fast, Small*; [Jacquet & Szpankowski 1995](https://doi.org/10.1016/0304-3975(94)00298-w), *Asymptotic behavior of the Lempel-Ziv parsing scheme and digital search trees*; [Shields 1996](https://doi.org/10.1090/gsm/013), *The Ergodic Theory of Discrete Sample Paths*


### Lempel–Ziv (LZ78) Incremental Parsing, Prefix-Tree Invariants, and Subsequence Bounds

`PaperLib.InformationTheory.SourceCoding.LempelZiv78` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/SourceCoding/LempelZiv78.lean) · 54 public theorems · 11 definitions · 1,150 lines

This module develops the combinatorial theory of the incremental Lempel–Ziv (LZ78) parsing algorithm over arbitrary alphabets, together with its phrase-tree invariants and context-conditioned subsequence decomposition:

1. **Incremental LZ78 parser, phrase list, dictionary, and context subsequences**: `PaperLib.InformationTheory.LZ78State`, `PaperLib.InformationTheory.lz78Step`, `PaperLib.InformationTheory.lz78Parse`, `PaperLib.InformationTheory.lz78Phrases`, `PaperLib.InformationTheory.lz78Dict`, `PaperLib.InformationTheory.lz78Count`, `PaperLib.InformationTheory.lz78Blocks`, `PaperLib.InformationTheory.lz78Context`, `PaperLib.InformationTheory.lz78Subseq`, and `PaperLib.InformationTheory.symbolCount` formalize online incremental parsing of `xs : List α`, the prefix-closed dictionary of parsed phrases rooted at `[]`, the block decomposition of `xs`, and the context-conditioned subsequences $Y(x^n, z)$.
2. **Phrase-tree invariants and block context decomposition**: `PaperLib.InformationTheory.lz78Phrases_nodup`, `PaperLib.InformationTheory.ne_nil_of_mem_lz78Phrases`, `PaperLib.InformationTheory.lz78Dict_nodup`, `PaperLib.InformationTheory.take_mem_lz78Dict`, `PaperLib.InformationTheory.lz78Parse_current_mem_dict`, `PaperLib.InformationTheory.lz78Context_mem_dict`, `PaperLib.InformationTheory.lz78Phrases_flatten_append_current`, and `PaperLib.InformationTheory.lz78Context_eq_take_of_block` establish pairwise distinctness, nonemptiness, prefix closure, reconstruction of the source sequence, and exact block-coordinate contexts.
3. **Context-subsequence partition and tail inequalities**: `PaperLib.InformationTheory.lz78Subseq_append_singleton`, `PaperLib.InformationTheory.sum_length_lz78Subseq`, `PaperLib.InformationTheory.length_lz78Subseq_eq_card_blocks`, `PaperLib.InformationTheory.card_filter_length_lz78Context_lt`, `PaperLib.InformationTheory.length_lz78Subseq_le_root`, `PaperLib.InformationTheory.length_lz78Subseq_le_count`, `PaperLib.InformationTheory.le_length_lz78Subseq_of_block`, `PaperLib.InformationTheory.le_length_lz78Subseq_of_mem_dict`, `PaperLib.InformationTheory.card_filter_lz78Blocks_subseq_le`, and `PaperLib.InformationTheory.card_filter_length_lz78Subseq_le_add` bound short-context and short-subsequence occurrences across blocks.

**Main declarations**

- `PaperLib.InformationTheory.LZ78State`, `PaperLib.InformationTheory.lz78Step`, `PaperLib.InformationTheory.lz78Step_def`, `PaperLib.InformationTheory.lz78Step_of_mem`, `PaperLib.InformationTheory.lz78Step_of_notMem`, `PaperLib.InformationTheory.lz78Parse`, `PaperLib.InformationTheory.lz78Parse_def`, `PaperLib.InformationTheory.lz78Parse_nil`, `PaperLib.InformationTheory.lz78Parse_append_singleton`, `PaperLib.InformationTheory.lz78Parse_append`, `PaperLib.InformationTheory.lz78Phrases`, `PaperLib.InformationTheory.lz78Phrases_def`, `PaperLib.InformationTheory.lz78Phrases_nil`, `PaperLib.InformationTheory.lz78Dict`, `PaperLib.InformationTheory.lz78Dict_def`, `PaperLib.InformationTheory.lz78Dict_nil`, `PaperLib.InformationTheory.mem_lz78Dict_iff`, `PaperLib.InformationTheory.nil_mem_lz78Dict`, `PaperLib.InformationTheory.lz78Count`, `PaperLib.InformationTheory.lz78Count_def`, `PaperLib.InformationTheory.lz78Count_nil`, `PaperLib.InformationTheory.lz78Count_eq_succ`, `PaperLib.InformationTheory.one_le_lz78Count`, `PaperLib.InformationTheory.lz78Blocks`, `PaperLib.InformationTheory.lz78Blocks_def`, `PaperLib.InformationTheory.lz78Blocks_nil`, `PaperLib.InformationTheory.length_lz78Blocks`, `PaperLib.InformationTheory.lz78Context`, `PaperLib.InformationTheory.lz78Context_def`, `PaperLib.InformationTheory.lz78Context_zero`, `PaperLib.InformationTheory.lz78Context_take`, `PaperLib.InformationTheory.lz78Subseq`, `PaperLib.InformationTheory.lz78Subseq_def`, `PaperLib.InformationTheory.lz78Subseq_nil`, `PaperLib.InformationTheory.lz78Subseq_append_singleton`, `PaperLib.InformationTheory.symbolCount`, `PaperLib.InformationTheory.symbolCount_def`, `PaperLib.InformationTheory.symbolCount_nil`, `PaperLib.InformationTheory.symbolCount_cons`, `PaperLib.InformationTheory.symbolCount_append`, `PaperLib.InformationTheory.symbolCount_le_length`, `PaperLib.InformationTheory.sum_symbolCount`.
- `PaperLib.InformationTheory.lz78Phrases_nodup`, `PaperLib.InformationTheory.nil_notMem_lz78Phrases`, `PaperLib.InformationTheory.ne_nil_of_mem_lz78Phrases`, `PaperLib.InformationTheory.lz78Dict_nodup`, `PaperLib.InformationTheory.take_mem_lz78Dict`, `PaperLib.InformationTheory.lz78Parse_current_mem_dict`, `PaperLib.InformationTheory.lz78Dict_take_subset`, `PaperLib.InformationTheory.lz78Context_mem_dict`, `PaperLib.InformationTheory.lz78Phrases_flatten_append_current`, `PaperLib.InformationTheory.lz78Blocks_flatten`, `PaperLib.InformationTheory.mem_lz78Dict_of_mem_lz78Blocks`, `PaperLib.InformationTheory.lz78Context_eq_take_of_block`.
- `PaperLib.InformationTheory.length_lz78Subseq_eq_card_filter`, `PaperLib.InformationTheory.sum_length_lz78Subseq`, `PaperLib.InformationTheory.length_lz78Subseq_eq_card_blocks`, `PaperLib.InformationTheory.card_filter_length_lz78Context_lt`, `PaperLib.InformationTheory.length_lz78Subseq_le_root`, `PaperLib.InformationTheory.length_lz78Subseq_le_count`, `PaperLib.InformationTheory.le_length_lz78Subseq_of_block`, `PaperLib.InformationTheory.le_length_lz78Subseq_of_mem_dict`, `PaperLib.InformationTheory.card_filter_lz78Blocks_subseq_le`, `PaperLib.InformationTheory.card_filter_length_lz78Subseq_le_add`.

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Jacquet & Szpankowski 1995](https://doi.org/10.1016/0304-3975(94)00298-w), *Asymptotic behavior of the Lempel-Ziv parsing scheme and digital search trees*


### Asymptotic Sublinearity of the Lempel–Ziv (LZ78) Phrase Count

`PaperLib.InformationTheory.SourceCoding.LempelZiv78Asymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/SourceCoding/LempelZiv78Asymptotics.lean) · 5 public theorems · 0 definitions · 385 lines

This module derives non-asymptotic upper bounds and the uniform sublinear convergence rate `lz78Count xs / xs.length → 0` for incremental LZ78 parsing over arbitrary finite alphabets:

1. **Block-cutoff phrase bound**: `PaperLib.InformationTheory.lz78Count_le_cutoff` partitions `lz78Blocks xs` at any threshold `L ≥ 1` into long blocks (`≥ L`) and distinct nonempty short phrases (`< L`).
2. **Unary / singleton-alphabet square-root bound**: `PaperLib.InformationTheory.lz78Count_le_sqrt_add_one` gives `lz78Count xs ≤ 2 * Nat.sqrt xs.length + 1` when `Fintype.card α ≤ 1`.
3. **Logarithmic Ziv–Lempel upper bound**: `PaperLib.InformationTheory.lz78Count_le_mul_div_log` proves `lz78Count xs ≤ (4 * log |α| + 3) * n / log n` whenever `2 ≤ |α|` and `|α| ^ 2 ≤ n`.
4. **Uniform sublinearity**: `PaperLib.InformationTheory.tendsto_lz78Count_div_atTop` and `PaperLib.InformationTheory.tendsto_lz78Count_div_ofFn` establish `C(x^n) / n → 0` uniformly over all sequences of length `n` and along infinite streams.

**Main declarations**

- `PaperLib.InformationTheory.lz78Count_le_cutoff`
- `PaperLib.InformationTheory.lz78Count_le_sqrt_add_one`
- `PaperLib.InformationTheory.lz78Count_le_mul_div_log`
- `PaperLib.InformationTheory.tendsto_lz78Count_div_atTop`
- `PaperLib.InformationTheory.tendsto_lz78Count_div_ofFn`

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Jacquet & Szpankowski 1995](https://doi.org/10.1016/0304-3975(94)00298-w), *Asymptotic behavior of the Lempel-Ziv parsing scheme and digital search trees*


### Unbalanced Bipartite Expanders and Zero-Error Sparse-Vector Compression

`PaperLib.InformationTheory.SourceCoding.Local.Expander` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/SourceCoding/Local/Expander.lean) · 12 public theorems · 11 definitions · 1,011 lines

Probabilistic existence of left-regular unbalanced bipartite expanders with expansion factor strictly exceeding $(5 / 6) d$ on subsets of size up to $3 k$, together with zero-error sparse-vector compression via Hall's Marriage Theorem and majority-vote decoding (Buhrman, Miltersen, Radhakrishnan, and Venkatesh, 2002).

**Main definitions**

- `PaperLib.InformationTheory.bipartiteNeighborhood`: right neighborhood of a left subset in a left-regular bipartite graph.
- `PaperLib.InformationTheory.bitWidth`, `PaperLib.InformationTheory.natToBoolVec`, `PaperLib.InformationTheory.boolVecToNat`, `PaperLib.InformationTheory.finToBits`, `PaperLib.InformationTheory.bitsToFin`, `PaperLib.InformationTheory.symToBits`, `PaperLib.InformationTheory.bitsToSym`: fixed-width binary encoding helpers.

**Main results**

- `PaperLib.InformationTheory.bipartiteNeighborhood_def`, `PaperLib.InformationTheory.mem_bipartiteNeighborhood`, `PaperLib.InformationTheory.bipartiteNeighborhood_empty`, `PaperLib.InformationTheory.bipartiteNeighborhood_subset_of_subset`.
- `PaperLib.InformationTheory.exists_bipartite_expander`: existence of left-regular $(d, B)$ bipartite expanders with $|N_f(U)| > 5 t |U|$ for $1 \le |U| \le 3 k$.
- `PaperLib.InformationTheory.one_le_bitWidth`, `PaperLib.InformationTheory.le_two_pow_bitWidth`, `PaperLib.InformationTheory.bitWidth_le`, `PaperLib.InformationTheory.boolVecToNat_natToBoolVec`, `PaperLib.InformationTheory.bitsToFin_finToBits`, `PaperLib.InformationTheory.bitsToSym_symToBits`.
- `PaperLib.InformationTheory.exists_sparse_vector_compressor`: zero-error locally decodable compression of $k$-sparse vectors in $\beta^m$ into $O(k \log(m / k) \log |\beta|)$ bits with $O(\log(m / k) \log |\beta|)$ bit probes per coordinate.

**Literature-linked results**

- *theorem, close match* — Probabilistic existence of left-regular unbalanced bipartite expanders with > (5/6)d expansion and zero-error constant-probe sparse-vector compression via Hall's marriage theorem and majority decoding. (12 declarations; Buhrman, Miltersen, Radhakrishnan & Venkatesh 2002)

**Sources**: [Buhrman, Miltersen, Radhakrishnan & Venkatesh 2002](https://doi.org/10.1137/s0097539702405292), *Are Bitvectors Optimal?*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*


### Typical-Set Tail Bounds and Strongly Local Block Source Coding

`PaperLib.InformationTheory.SourceCoding.Local.SourceCode` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/SourceCoding/Local/SourceCode.lean) · 4 public theorems · 1 definitions · 1,001 lines

I.i.d. typical-set exponential tail bounds via tilted moment-generating estimates, single-source strongly local block source coding at any rate strictly above the base-$2$ Shannon entropy $H_2(p)$ with constant query locality $r = O(1)$ and exponentially decaying per-symbol and block error probabilities $2^{-c n}$ ($c > 0$) (Mazumdar, Chandar, and Wornell, 2015), and concrete non-vacuity and sub-one-bit compression witnesses.

**Main results**

- `PaperLib.InformationTheory.exists_strongly_local_source_code`: existence of strongly local source codes at any rate $R > H_2(p)$ with constant bit-probe locality $r \in \mathbb{N}$ and error exponent $c > 0$.
- `PaperLib.InformationTheory.exists_bipartite_expander_three_one`, `PaperLib.InformationTheory.exists_bool_sparse_vector_compressor`, `PaperLib.InformationTheory.exists_biased_bool_strongly_local_source_code`: concrete benchmark witnesses for bipartite expansion, sparse-vector compression, and sub-one-bit strongly local source coding on a biased binary source.

**Literature-linked results**

- *theorem, close match* — Concrete unbalanced bipartite expander and Boolean sparse-vector local compressor witnesses. (2 declarations; Buhrman, Miltersen, Radhakrishnan & Venkatesh 2002)
- *theorem, broader than source* — Fixed-length i.i.d. block source coding at any rate strictly above base-2 Shannon entropy H₂(p) refined with constant O(1) bit-probe decoding locality and exponentially decaying error probability. (2 declarations; Shannon 1948)

**Sources**: [Buhrman, Miltersen, Radhakrishnan & Venkatesh 2002](https://doi.org/10.1137/s0097539702405292), *Are Bitvectors Optimal?*; [Shannon 1948](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x), *A Mathematical Theory of Communication*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*


### One-to-One Source Codes, Radix Unranking, and Optimal Expected Length

`PaperLib.InformationTheory.SourceCoding.OneToOneCode.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/SourceCoding/OneToOneCode/Basic.lean) · 37 public theorems · 12 definitions · 924 lines

Flags: 3 formalization caveats

Injective (one-to-one) and nonempty one-to-one source codes $d : X \to A^*$ without prefix-freeness or unique decodability constraints, radix-order unranking constructions attaining the minimum possible codeword lengths $\lfloor \log_k((k-1)(i+1)) \rfloor$ and $\lfloor \log_k((k-1)(i+1)+1) \rfloor$, rearrangement optimality under antitone probability mass functions, and the exact threshold relation between nonempty and general one-to-one optimal expected codeword lengths.

**Main declarations**

- `PaperLib.InformationTheory.IsOneToOneCode`, `PaperLib.InformationTheory.IsNonemptyOneToOneCode`: injective and nonempty-codeword one-to-one source code predicates and relation to uniquely decodable / prefix-free codes.
- `PaperLib.InformationTheory.oneToOneEmptyLength`, `PaperLib.InformationTheory.oneToOneNonemptyLength`: optimal $k$-ary codeword length profiles for general and nonempty one-to-one codes.
- `PaperLib.InformationTheory.radixOneToOneCode`, `PaperLib.InformationTheory.nonemptyRadixOneToOneCode`: explicit radix-order unranking codes attaining `oneToOneEmptyLength` and `oneToOneNonemptyLength`.
- `PaperLib.InformationTheory.expectedCodeLength_oneToOneEmptyLength_le`, `PaperLib.InformationTheory.expectedCodeLength_oneToOneNonemptyLength_le`: optimality of radix-order one-to-one codes for antitone probability mass functions.
- `PaperLib.InformationTheory.optimalOneToOneEmptyLength`, `PaperLib.InformationTheory.optimalOneToOneNonemptyLength`, `PaperLib.InformationTheory.optimalOneToOneNonemptyLength_eq_add_sum`: optimal expected lengths and exact threshold-sum identity.

**Literature-linked results**

- *theorem, broader than source* — Defines injective (one-to-one) and nonempty one-to-one source codes, radix-order unranking codes, and minimum expected codeword lengths. (8 declarations; Sason & Verdú 2018; Cover & Thomas 2006)
- *theorem, close match* — Proves optimality of radix-order unranking codes among one-to-one source codes and the exact geometric-shell identity relating nonempty and general one-to-one lengths. (9 declarations; Sason & Verdú 2018; Cover & Thomas 2006)

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Sason & Verdú 2018](https://doi.org/10.1109/tit.2018.2803162), *Improved Bounds on Lossless Source Coding and Guessing Moments via Rényi Measures*


### Entropic Length Bounds for One-to-One Source Codes

`PaperLib.InformationTheory.SourceCoding.OneToOneCode.Bounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/SourceCoding/OneToOneCode/Bounds.lean) · 44 public theorems · 6 definitions · 1,385 lines

Flags: 4 formalization caveats

Upper and lower bounds on the minimum expected codeword length `optimalOneToOneEmptyLength k p` of $k$-ary one-to-one source codes (allowing the empty codeword) in terms of base-$k$ Shannon entropy `pmfEntropyBase k p`, base-$k$ binary entropy `binEntropyBase k q`, and the maximum symbol probability $p_1$:

- **Wyner's upper bound**: $L_\epsilon(p) \le H_k(p) + \log_k(k - 1)$ for general $k \ge 2$, sharpening to $L_\epsilon(p) \le H_2(p)$ for binary one-to-one codes ($k = 2$), together with the general unsorted existence theorem over arbitrary finite source and code alphabets.
- **Blundo–De Prisco maximum-mass upper bounds**: tail-mass domination $p_i \le (1 - p_1)/(i - 1)$ and level-endpoint floor slack $\Delta_k = 1 + \log_k(1 - k^{-2}) > 1/2$ yield the sharpened upper bounds `blundoUpperOne` and `blundoUpperTwo` (with and without explicit geometric-shell slack sums) and their piecewise combination across $p_1 \le 1/2$ and $p_1 > 1/2$.
- **Alon–Orlitsky and Blundo–De Prisco entropic lower bounds**: the shifted Kraft sum bound $\sum_{i=1}^n k^{-(1+\alpha)\ell_i^\epsilon - \alpha} \le (1 - (kn)^{-\alpha})/(k^\alpha - 1)$ and Gibbs' inequality establish the self-bounding inequality and the strict lower bounds in terms of `alonOrlitskyLower`, sharpened by `blundoUpperOne`, `blundoUpperTwo`, and $1 - p_1$.
- **Boundary behavior, attainment, and comparison**: degenerate boundary equality at $(k, p) = (2, \delta_0)$, exact attainment $L_\epsilon(p) = 1 - p_1 = U_2(p)$ for binary two-symbol sources, and strict improvement chains among the bounds.

**Main declarations**

- `PaperLib.InformationTheory.binEntropyBase`, `PaperLib.InformationTheory.pmfEntropyBase_pos_of_antitone`: base-$k$ binary entropy function and strict positivity of base-$k$ Shannon entropy for non-degenerate antitone distributions.
- `PaperLib.InformationTheory.optimalOneToOneEmptyLength_le_pmfEntropyBase_add_logb`, `PaperLib.InformationTheory.optimalOneToOneEmptyLength_two_le_pmfEntropyBase`, `PaperLib.InformationTheory.exists_isOneToOneCode_expectedCodeLength_le`: Wyner's $k$-ary and binary upper bounds.
- `PaperLib.InformationTheory.blundoUpperOne`, `PaperLib.InformationTheory.blundoUpperTwo`, `PaperLib.InformationTheory.optimalOneToOneEmptyLength_le_blundoUpperOne_sub_slack`, `PaperLib.InformationTheory.optimalOneToOneEmptyLength_le_blundoUpperTwo_sub_slack`, `PaperLib.InformationTheory.optimalOneToOneEmptyLength_le_blundoUpper_piecewise`: Blundo–De Prisco maximum-mass upper bounds.
- `PaperLib.InformationTheory.alonOrlitskyLower`, `PaperLib.InformationTheory.alonOrlitskyLower_self_lt`, `PaperLib.InformationTheory.alonOrlitskyLower_lt_optimalOneToOneEmptyLength`: Alon–Orlitsky self-bounding and entropic lower bounds.
- `PaperLib.InformationTheory.one_sub_le_optimalOneToOneEmptyLength`, `PaperLib.InformationTheory.alonOrlitskyLower_blundoUpperOne_lt`, `PaperLib.InformationTheory.alonOrlitskyLower_blundoUpperTwo_lt`, `PaperLib.InformationTheory.max_one_sub_alonOrlitskyLower_blundoUpperOne_le`, `PaperLib.InformationTheory.max_one_sub_alonOrlitskyLower_blundoUpperTwo_le`: Blundo–De Prisco maximum-mass lower bounds.

**Literature-linked results**

- *theorem, broader than source* — Defines base-k binary entropy, Blundo–De Prisco upper-bound functionals, and the Alon–Orlitsky lower-bound functional. (4 declarations; Sason & Verdú 2018; Cover & Thomas 2006)
- *theorem, close match* — Proves Wyner's upper bound L &lt;= H(p), Blundo–De Prisco maximum-mass upper and lower bounds, and the Alon–Orlitsky k-ary lower bound. (9 declarations; Sason & Verdú 2018; Cover & Thomas 2006)

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Sason & Verdú 2018](https://doi.org/10.1109/tit.2018.2803162), *Improved Bounds on Lossless Source Coding and Guessing Moments via Rényi Measures*


### Sliding-Window Longest Prefix Match and Lempel–Ziv Codelengths

`PaperLib.InformationTheory.SourceCoding.SlidingWindow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/SourceCoding/SlidingWindow.lean) · 45 public theorems · 7 definitions · 878 lines

This module develops the combinatorial and information-theoretic foundations of sliding-window (LZ77/LZSS-style) universal string matching and incremental codelengths over arbitrary finite or countable alphabets:

1. **Longest prefix match length and backward distance**: `PaperLib.InformationTheory.longestMatchLen`, `PaperLib.InformationTheory.longestMatchDist`, and `PaperLib.InformationTheory.findLongestMatch` compute the maximum prefix length $L \le \min(|y|, |w|)$ of a lookahead buffer $y$ occurring as an infix of a sliding window $w$, together with the smallest backward distance $D \in [L, |w|]$ (when $L \ge 1$) from the end of $w$ to a matching slice $(w.\mathrm{drop}\,(|w| - D)).\mathrm{take}\,L = y.\mathrm{take}\,L$. The module proves infix admissibility, strict maximality (`PaperLib.InformationTheory.not_infix_take_succ_longestMatchLen`), zero-match membership criteria (`PaperLib.InformationTheory.longestMatchLen_eq_zero_iff`, `PaperLib.InformationTheory.one_le_longestMatchLen_iff`), distance minimality (`PaperLib.InformationTheory.longestMatchDist_minimal`), and single-symbol left-extension bounds (`PaperLib.InformationTheory.longestMatchLen_cons_le_succ`, `PaperLib.InformationTheory.longestMatchLen_cons_of_eq_zero`, `PaperLib.InformationTheory.longestMatchDist_cons_of_unique`).
2. **Recursive sliding-window bit-string encoder and unique decodability**: `PaperLib.InformationTheory.lzWindowBitCode` recursively parses a lookahead buffer $b$ against a fixed window $w$, emitting literal tokens when $L = 0$ and $(D, L)$ match tokens when $L \ge 1$. `PaperLib.InformationTheory.lzWindowBitCode_injective` proves that prefixing literal tokens with `false` and match tokens with `true` yields an injective map `List α → List Bool` whenever the literal and match sub-encoders have fixed lengths and are injective on their respective domains.
3. **Idealized LZSS codelengths and exact marginal decomposition**: `PaperLib.InformationTheory.lzssMatchBits`, `PaperLib.InformationTheory.lzssLiteralBits`, and `PaperLib.InformationTheory.lzWindowCodeLength` model logarithmic token and total window codelengths in base $b$, and `PaperLib.InformationTheory.lzWindowCodeLength_cons_sub` (together with its specialized corollaries across all match-extension cases) establishes the exact marginal codelength difference between `a :: b` and `b`.
4. **Ternary concrete witnesses**: `PaperLib.InformationTheory.exists_fin_three_intermediate_match_length` and `PaperLib.InformationTheory.exists_fin_three_left_extension_dist_succ` exhibit concrete words over `Fin 3` realizing intermediate left-extension match lengths and strict distance increments.

**Main declarations**

- `PaperLib.InformationTheory.longestMatchLen`, `PaperLib.InformationTheory.longestMatchDist`, `PaperLib.InformationTheory.findLongestMatch`, `PaperLib.InformationTheory.longestMatchLen_def`, `PaperLib.InformationTheory.longestMatchDist_def`, `PaperLib.InformationTheory.findLongestMatch_def`, `PaperLib.InformationTheory.longestMatchLen_nil_left`, `PaperLib.InformationTheory.longestMatchLen_nil_right`, `PaperLib.InformationTheory.longestMatchDist_nil_left`, `PaperLib.InformationTheory.longestMatchDist_nil_right`, `PaperLib.InformationTheory.longestMatchLen_le_min`, `PaperLib.InformationTheory.longestMatchLen_le_left`, `PaperLib.InformationTheory.longestMatchLen_le_right`, `PaperLib.InformationTheory.longestMatch_infix`, `PaperLib.InformationTheory.not_infix_take_succ_longestMatchLen`, `PaperLib.InformationTheory.longestMatchLen_eq_zero_iff`, `PaperLib.InformationTheory.one_le_longestMatchLen_iff`, `PaperLib.InformationTheory.one_le_longestMatchDist_of_pos`, `PaperLib.InformationTheory.longestMatchDist_le_length`, `PaperLib.InformationTheory.longestMatch_le_dist`, `PaperLib.InformationTheory.longestMatch_slice_eq`, `PaperLib.InformationTheory.longestMatchDist_minimal`, `PaperLib.InformationTheory.longestMatchLen_cons_le_succ`, `PaperLib.InformationTheory.longestMatchLen_cons_of_eq_zero`, `PaperLib.InformationTheory.longestMatchDist_cons_of_unique`.
- `PaperLib.InformationTheory.lzWindowBitCode`, `PaperLib.InformationTheory.lzWindowBitCode_def`, `PaperLib.InformationTheory.lzWindowBitCode_nil`, `PaperLib.InformationTheory.lzWindowBitCode_of_len_eq_zero`, `PaperLib.InformationTheory.lzWindowBitCode_of_len_eq_length`, `PaperLib.InformationTheory.lzWindowBitCode_of_len_lt`, `PaperLib.InformationTheory.lzWindowBitCode_injective`.
- `PaperLib.InformationTheory.lzssMatchBits`, `PaperLib.InformationTheory.lzssMatchBits_def`, `PaperLib.InformationTheory.lzssMatchBits_eq_logb_mul`, `PaperLib.InformationTheory.lzssLiteralBits`, `PaperLib.InformationTheory.lzssLiteralBits_def`, `PaperLib.InformationTheory.lzWindowCodeLength`, `PaperLib.InformationTheory.lzWindowCodeLength_def`, `PaperLib.InformationTheory.lzWindowCodeLength_nil`, `PaperLib.InformationTheory.lzWindowCodeLength_of_len_eq_zero`, `PaperLib.InformationTheory.lzWindowCodeLength_of_len_pos`, `PaperLib.InformationTheory.lzWindowCodeLength_of_len_eq_length`, `PaperLib.InformationTheory.lzWindowCodeLength_cons_sub`, `PaperLib.InformationTheory.lzWindowCodeLength_cons_sub_of_len_eq_zero`, `PaperLib.InformationTheory.lzWindowCodeLength_cons_sub_of_ext_eq_zero`, `PaperLib.InformationTheory.lzWindowCodeLength_cons_sub_of_ext_eq_one`, `PaperLib.InformationTheory.lzWindowCodeLength_cons_sub_of_ext_eq_succ`, `PaperLib.InformationTheory.lzWindowCodeLength_cons_sub_of_ext_eq_succ_of_one_lt`, `PaperLib.InformationTheory.lzWindowCodeLength_cons_sub_general`.
- `PaperLib.InformationTheory.exists_fin_three_intermediate_match_length`, `PaperLib.InformationTheory.exists_fin_three_left_extension_dist_succ`.

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*


### Sardinas–Patterson Unique Decodability, Elias γ/δ, and Golomb–Rice Codes

`PaperLib.InformationTheory.SourceCoding.UniversalPrefixCodes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/SourceCoding/UniversalPrefixCodes.lean) · 40 public theorems · 16 definitions · 1,118 lines

Self-contained theory of variable-length uniquely decodable and universal prefix codes under standard Lean axioms:

1. The Sardinas–Patterson residual-suffix decision algorithm for unique decodability and McMillan's inequality (`PaperLib.InformationTheory.SourceCoding.spDecideUniquelyDecodable`, `PaperLib.InformationTheory.SourceCoding.sardinasPatterson_uniquelyDecodable_iff`).
2. Elias γ and δ universal prefix codes over `ℕ+`, exact lengths, finite Kraft inequalities, and asymptotic `1 + o(1)` universal length ratio for Elias δ (`PaperLib.InformationTheory.SourceCoding.tendsto_eliasDeltaPNat_length_div_logb`, `PaperLib.InformationTheory.SourceCoding.eliasGammaDelta_universalPrefix_asymptotic`).
3. Golomb and Rice prefix codes over `ℕ`, prefix-decoding bijection, complete Kraft partition (`∑' n, 2^(-ℓ(n)) = 1`), and exact expected code length under geometric sources (`PaperLib.InformationTheory.SourceCoding.golombEncode_kraft_tsum`, `PaperLib.InformationTheory.SourceCoding.golombEncode_geometric_expectedLength`).

**Main definitions**

- `PaperLib.InformationTheory.SourceCoding.spQuotient`, `PaperLib.InformationTheory.SourceCoding.spDangling`, `PaperLib.InformationTheory.SourceCoding.spProperSuffixes`, `PaperLib.InformationTheory.SourceCoding.spCumulative`, `PaperLib.InformationTheory.SourceCoding.spDecideUniquelyDecodable`: left-quotient residuals, Sardinas–Patterson sequence, proper-suffix universe, and computable unique-decodability test.
- `PaperLib.InformationTheory.SourceCoding.eliasDeltaPNat`, `PaperLib.InformationTheory.SourceCoding.eliasDeltaPNatDecode`: Elias δ prefix code and stream prefix decoder on `ℕ+`.
- `PaperLib.InformationTheory.SourceCoding.golombTruncBin`, `PaperLib.InformationTheory.SourceCoding.golombTruncBinDecode`, `PaperLib.InformationTheory.SourceCoding.golombEncode`, `PaperLib.InformationTheory.SourceCoding.golombDecode`: truncated binary remainder coding and Golomb–Rice prefix code with stream decoder on `ℕ`.

**Main results**

- `PaperLib.InformationTheory.SourceCoding.spDangling_subset_spCumulative_card`, `PaperLib.InformationTheory.SourceCoding.spDecide_eq_true_iff`, `PaperLib.InformationTheory.SourceCoding.sardinasPatterson_uniquelyDecodable_iff`, `PaperLib.InformationTheory.SourceCoding.isUniquelyDecodable_of_spDecide`, `PaperLib.InformationTheory.SourceCoding.spDecideUniquelyDecodable_eq_true_iff`, `PaperLib.InformationTheory.SourceCoding.sardinasPatterson_mcmillan_le_one`: Sardinas–Patterson finite stabilization, decision soundness/completeness, and McMillan bound.
- `PaperLib.InformationTheory.SourceCoding.eliasDeltaPNatDecode_append`, `PaperLib.InformationTheory.SourceCoding.isPrefixFreeCode_eliasDeltaPNat`, `PaperLib.InformationTheory.SourceCoding.eliasDeltaPNat_length`, `PaperLib.InformationTheory.SourceCoding.tendsto_eliasDeltaPNat_length_div_logb`, `PaperLib.InformationTheory.SourceCoding.eliasGammaDelta_universalPrefix_asymptotic`: Elias γ/δ stream decoding, exact lengths, finite Kraft bounds, and universal asymptotic ratio.
- `PaperLib.InformationTheory.SourceCoding.golombTruncBin_length`, `PaperLib.InformationTheory.SourceCoding.golombTruncBinDecode_append`, `PaperLib.InformationTheory.SourceCoding.truncBin_kraft_sum`, `PaperLib.InformationTheory.SourceCoding.golombDecode_append`, `PaperLib.InformationTheory.SourceCoding.isPrefixFreeCode_golombEncode`, `PaperLib.InformationTheory.SourceCoding.golombEncode_kraft_tsum`, `PaperLib.InformationTheory.SourceCoding.golombEncode_length_eq`, `PaperLib.InformationTheory.SourceCoding.golombEncode_geometric_summable`, `PaperLib.InformationTheory.SourceCoding.golombEncode_geometric_expectedLength`, `PaperLib.InformationTheory.SourceCoding.riceEncode_length`, `PaperLib.InformationTheory.SourceCoding.riceEncode_geometric_expectedLength`: Golomb–Rice prefix bijection, complete Kraft partition, and geometric-source expected length.

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*


### Constant-Weight Shells, Zero-Count Shells, and Semilinear Weight Enumerators

`PaperLib.InformationTheory.SourceCoding.WeightShellMonomialInterop.WeightShellEnumerator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/SourceCoding/WeightShellMonomialInterop/WeightShellEnumerator.lean) · 38 public theorems · 6 definitions · 844 lines

This module bridges the combinatorial Hamming shell framework (`TauCeti.weightShell`, `TauCeti.weightAtLeastShell`, `TauCeti.zeroCountShell`, `TauCeti.weightOrthShell`, `TauCeti.nowhereZeroDotFiber`) with `InformationTheory.wordCoweight` and the semilinear equivalence and weight-enumerator APIs (`TauCeti.semilinearMonomialEquiv`, `TauCeti.semilinearMonomialGroup`, `TauCeti.semilinearAut`, `Set.weightDistribution`, `Set.weightEnumerator`). All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.InformationTheory.SourceCoding.weightShellEquivZeroCountShell`: explicit bijection `weightShell ι F w ≃ zeroCountShell ι F (Fintype.card ι - w)` for `w ≤ Fintype.card ι`.
- `PaperLib.InformationTheory.SourceCoding.semilinearMonomialEquivWeightShellEquiv`, `PaperLib.InformationTheory.SourceCoding.semilinearMonomialEquivZeroCountShellEquiv`, `PaperLib.InformationTheory.SourceCoding.semilinearMonomialEquivWeightAtLeastShellEquiv`: explicit bijections on weight shells, zero-count shells, and tail shells induced by `semilinearMonomialEquiv u e σ`.
- `PaperLib.InformationTheory.SourceCoding.semilinearMonomialGroupWeightShellAction`, `PaperLib.InformationTheory.SourceCoding.semilinearMonomialGroupZeroCountShellAction`: `MulAction` of `semilinearMonomialGroup R ι` on `weightShell ι R w` and `zeroCountShell ι R k`.

**Main results**

- `PaperLib.InformationTheory.SourceCoding.mem_zeroCountShell_iff_wordCoweight`, `PaperLib.InformationTheory.SourceCoding.mem_weightShell_iff_wordCoweight`, `PaperLib.InformationTheory.SourceCoding.mem_weightAtLeastShell_iff_wordCoweight`, `PaperLib.InformationTheory.SourceCoding.weightShell_zeroCountShell_complement_eq`, `PaperLib.InformationTheory.SourceCoding.card_weightShell_eq_card_zeroCountShell`: word-coweight shell characterizations and complementarity.
- `PaperLib.InformationTheory.SourceCoding.semilinearMonomialEquiv_weightShell_bij`, `PaperLib.InformationTheory.SourceCoding.image_semilinearMonomialEquiv_weightShell`, `PaperLib.InformationTheory.SourceCoding.semilinearMonomialEquiv_mem_weightOrthShell_iff`, `PaperLib.InformationTheory.SourceCoding.card_weightOrthShell_semilinearMonomialEquiv`, `PaperLib.InformationTheory.SourceCoding.semilinearMonomialEquiv_mem_nowhereZeroDotFiber_iff`, `PaperLib.InformationTheory.SourceCoding.card_nowhereZeroDotFiber_semilinearMonomialEquiv`: semilinear shell bijections and cardinality invariance of orthogonal shells and fibers.
- `PaperLib.InformationTheory.SourceCoding.weightAtLeastShell_card_sum_weightShell`, `PaperLib.InformationTheory.SourceCoding.weightDistribution_eq_card_inter_weightShell`, `PaperLib.InformationTheory.SourceCoding.weightDistribution_eq_card_inter_zeroCountShell`, `PaperLib.InformationTheory.SourceCoding.weightAtLeastShell_tailPartition_sum`, `PaperLib.InformationTheory.SourceCoding.ncard_inter_weightAtLeastShell_eq_sum`, `PaperLib.InformationTheory.SourceCoding.weightEnumerator_eq_sum_weightShell`, `PaperLib.InformationTheory.SourceCoding.card_inter_weightAtLeastShell_hammingMinDist`: shell-intersection formulas and tail-shell partition sums for weight distributions and enumerators.
- `PaperLib.InformationTheory.SourceCoding.semilinearAut_codeWeightShell_bij`, `PaperLib.InformationTheory.SourceCoding.isSemilinearEquivalent_constantWeight_iff`: semilinear automorphism bijection on code shells and constant-weight characterization.

**Sources**: [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*


