# List Decodable Deletion Code

Area `PaperLib.InformationTheory.ListDecodableDeletionCode` of DeepMind's PaperLib: 19 modules, 244 public theorems, 87 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 57 | Fractional Deletion Channels, List-Decodable Deletion Codes, Concatenation, and the Binary Barrier |
| `BufferSynchronization` | 7 | Zero-Buffer Synchronization for High-Rate Binary Deletion Codes |
| `BufferWindows` | 28 | Zero-Buffered Binary Concatenation and Decoding-Window Segmentation |
| `GreedyPacking` | 14 | Greedy Fractional Deletion Packing and Window-Dense Deletion Codes |
| `GridPassage` | 28 | Planar Grid Passage Percolation and Finite Bernoulli Tail Bounds |
| `HeaderSynchronization` | 12 | Modulo-Header Synchronization for High-Noise Deletion Codes |
| `HighRateBufferedCode` | 1 | High-Rate Zero-Buffered Binary Deletion Codes Approaching Capacity `1` |
| `ListRecovery` | 15 | Reed–Solomon Errors-and-Erasures Decoding, Index Pruning, and Frobenius Parvaresh–Vardy Codes |
| `MaskedConcentration` | 14 | Masked Word-Pair LCS Certifiability and Lower-Tail Concentration |
| `PlanarPercolation` | 7 | Seppäläinen's Burke Identity and Rectangle Upper Tails for Planar Percolation |
| `RandomExistence` | 5 | Probabilistic and Explicit Binary List-Decodable Deletion Codes |
| `RookCoupling` | 2 | Bernoulli-to-Rook Coupling and Permutation LIS `2 √t` Asymptotics |
| `RookMatrices` | 8 | Rook Matrices and Permutation Longest Increasing Subsequences |
| `RunDecomposition` | 14 | Maximal Contiguous Run Decomposition and Monotone Sublist Embeddings |
| `SquarePercolation` | 1 | Square Asymptotic Lower Expectation for Planar Bernoulli Percolation |
| `SubsequenceAsymptotics` | 2 | Large-Alphabet Random-Word LCS Concentration and High-Noise Deletion Codes |
| `SupersequenceCount` | 16 | Supersequence Enumeration, LCS Ball Bounds, and Fractional Binomial-Entropy Bounds |
| `WindowListSynchronization` | 11 | Sliding-Window Synchronization and Parvaresh–Vardy Binary List-Decodable Deletion Codes |
| `WordBlockCoupling` | 2 | Uniform Word-Pair Block Expectations via Rook-Matrix Coupling |

### Fractional Deletion Channels, List-Decodable Deletion Codes, Concatenation, and the Binary Barrier

`PaperLib.InformationTheory.ListDecodableDeletionCode.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ListDecodableDeletionCode/Basic.lean) · 57 public theorems · 14 definitions · 878 lines

Flags: 2 formalization caveats

This module develops the foundational carrier and structural theory of fractional unique-decoding and list-decodable adversarial deletion codes on fixed-length words `Fin m → α`, together with code rate, code concatenation, index labeling, and the sharp $1/2$-deletion zero-rate barrier for binary alphabets:

1. **Longest common subsequence on fixed-length words (`TauCeti.wordCommonSubseqs`, `TauCeti.wordLcsLen`)**: defines the set of common subsequences of `u : Fin m → α` and `v : Fin n → α` and its attained supremum length without requiring `[DecidableEq α]`, proves symmetry, length bounds, exact attainment, and computable finset evaluation when `[DecidableEq α]` is available.
2. **Fractional deletion outputs and unique-decoding deletion codes (`TauCeti.fracDeletionOutputs`, `TauCeti.IsFracDeletionCode`, `TauCeti.decodeFracDeletion`)**: characterizes unique decodability against a `δ`-fraction of worst-case deletions via pairwise disjointness of surviving subword sets, proves the exact equivalence with `(wordLcsLen u v : ℝ) < (1 - δ) * m` (and integer ceiling form `wordLcsLen u v < ⌈(1 - δ) * m⌉₊` when `δ ≤ 1`), and constructs an explicit total recovery map `decodeFracDeletion`.
3. **List-decodable deletion codes (`TauCeti.IsListDeletionCode`, `TauCeti.listDecodeDeletion`)**: defines `(δ, L)` list-decodability from deletions via `Set.encard ≤ L` (avoiding infinite-set cardinality junk on arbitrary alphabets), proves exact equivalence with fixed-length subword queries of length `⌈(1 - δ) * m⌉₊` when `δ ≤ 1`, establishes equivalence of `(δ, 1)` list-decodability with `IsFracDeletionCode δ`, and constructs the explicit finset list decoder `listDecodeDeletion`.
4. **Normalized block-code rate, concatenation, and index labeling (`TauCeti.blockCodeRate`, `TauCeti.concatWord`, `TauCeti.concatCode`, `TauCeti.indexLabelWord`)**: defines base-$2$ normalized code rate $\frac{\log_2 |C|}{m \log_2 |\Sigma|}$, block concatenation into `Fin (n * m) → α` with flatten characterization `ofFn (concatWord w) = (ofFn ...).flatten`, multiplicativity of concatenated rates for injective encoders, and coordinate-index pairing `i ↦ (i, c i)`.
5. **Binary $1/2$-deletion pigeonhole barrier and concrete `[Nontrivial]` witnesses**: proves that every binary word `u : Fin m → Bool` contains either `0^{⌈m/2⌉}` or `1^{⌈m/2⌉}` in its `(1 / 2)`-deletion output set, yielding `C.encard ≤ 2` for every `(1 / 2)`-unique-decodable binary code and `C.encard ≤ 2 * L` for every `(1 / 2, L)`-list-decodable binary code, together with non-degenerate binary witnesses separating unique and list decoding.

**Main declarations**

- `TauCeti.wordCommonSubseqs`, `TauCeti.wordLcsLen`, `TauCeti.exists_mem_wordCommonSubseqs_length_eq`, `TauCeti.le_wordLcsLen_iff`, `TauCeti.wordLcsLen_lt_iff`
- `TauCeti.fracDeletionOutputs`, `TauCeti.IsFracDeletionCode`, `TauCeti.isFracDeletionCode_iff_forall_wordLcsLen_lt`, `TauCeti.decodeFracDeletion`, `TauCeti.decodeFracDeletion_eq`
- `TauCeti.IsListDeletionCode`, `TauCeti.isListDeletionCode_iff_forall_length_eq_ceil`, `TauCeti.isListDeletionCode_one_iff_isFracDeletionCode`, `TauCeti.listDecodeDeletion`, `TauCeti.card_listDecodeDeletion_le`
- `TauCeti.blockCodeRate`, `TauCeti.concatWord`, `TauCeti.ofFn_concatWord`, `TauCeti.concatCode`, `TauCeti.indexLabelWord`, `TauCeti.blockCodeRate_concat_eq`
- `TauCeti.replicate_false_or_true_mem_fracDeletionOutputs_half`, `TauCeti.encard_le_two_of_isFracDeletionCode_half`, `TauCeti.encard_le_two_mul_of_isListDeletionCode_half`

**Literature-linked results**

- *theorem, close match* — Subsequence symmetry and attainment properties of word LCS length, equivalence between low pairwise LCS and unique fractional deletion decoding, and concatenation rate identities. (41 declarations; Levenshtein 1966)
- *theorem, close match* — Plotkin-type zero-rate barrier at deletion fraction 1/2 for binary unique-decoding and list-decodable deletion codes. (16 declarations; Guruswami, Haeupler & Shahrasbi 2021)

**Sources**: [Levenshtein 1966](https://zbmath.org/?q=an:3240929), *Binary codes capable of correcting deletions, insertions, and reversals*; [Guruswami, Haeupler & Shahrasbi 2021](https://doi.org/10.1109/tit.2021.3120910), *Optimally Resilient Codes for List-Decoding From Insertions and Deletions*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*


### Zero-Buffer Synchronization for High-Rate Binary Deletion Codes

`PaperLib.InformationTheory.ListDecodableDeletionCode.BufferSynchronization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ListDecodableDeletionCode/BufferSynchronization.lean) · 7 public theorems · 4 definitions · 1,348 lines

This file develops the two-stage zero-buffer synchronization decoder and concatenated Reed–Solomon outer / window-dense binary inner code construction achieving rate `1 - O(√ε log₂(1 / ε))` against an `ε` fraction of worst-case binary deletions:

- `TauCeti.bufferConcatCandidates` and `TauCeti.bufferConcatDecode`: segments a received binary word via `TauCeti.bufferWindows B_min y`, decodes each window against the inner code, prunes coordinate conflicts via `TauCeti.pruneIndexPairs`, and applies Reed–Solomon errors-and-erasures decoding via `TauCeti.rsDecodeErrorsErasures`.
- `TauCeti.length_bufferWindows_sandwich` and `TauCeti.card_incorrect_bufferWindows_le`: proves that under an `ε` deletion fraction (`B = ⌈40 * √ε * m⌉₊`, `B_min = ⌈20 * √ε * m⌉₊`, `w_len = ⌊10 * √ε * m⌋₊`, `d = ⌈w_len / 10⌉₊`), the number of decoding windows lies in `[(1 - 2 * √ε) * n, (1 + 2 * √ε) * n]` and at most `4 * √ε * n` windows fail to decode to a true labeled outer symbol.
- `TauCeti.bufferConcatDecode_eq_some` and `TauCeti.isFracDeletionCode_zeroBufferedFinset`: proves exact unique recovery whenever the outer Reed–Solomon code satisfies `(k : ℝ) + 5 * √ε * n ≤ n` (in particular for `k = ⌈(1 - 24 * √ε) * n⌉₊`).
- `TauCeti.qaryEntropyBase_two_le`: elementary upper bound `Real.qaryEntropyBase 2 δ ≤ δ * Real.logb 2 (1 / δ) + 2 * δ` for `δ ∈ (0, 1)`.

**Public declarations** (extracted from source; the module docstring lists none)

`bufferConcatCandidates`, `bufferConcatCandidates_def`, `bufferConcatDecode`, `bufferConcatDecode_def`, `length_bufferWindows_sandwich`, `card_incorrect_bufferWindows_le`, `bufferConcatDecode_eq_some`, `isFracDeletionCode_zeroBufferedFinset`, `qaryEntropyBase_two_le`

**Literature-linked results**

- *theorem, close match* — Window-count sandwich bounds, incorrect-window upper bounds, and unique fractional deletion recovery for zero-buffered concatenated binary codes. (6 declarations; Haeupler, Shahrasbi & Sudan 2018)
- *theorem, close match* — Elementary upper bound on the binary Shannon entropy function in terms of x log₂(1 / x). (1 declaration; Cover & Thomas 2006)

**Sources**: [Haeupler, Shahrasbi & Sudan 2018](https://doi.org/10.4230/lipics.icalp.2018.76), *Synchronization Strings: List Decoding for Insertions and Deletions*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*


### Zero-Buffered Binary Concatenation and Decoding-Window Segmentation

`PaperLib.InformationTheory.ListDecodableDeletionCode.BufferWindows` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ListDecodableDeletionCode/BufferWindows.lean) · 28 public theorems · 6 definitions · 605 lines

This file develops the carrier and segmentation primitives for binary concatenated codes separated by contiguous `false` (`0`) buffers:

- `TauCeti.zeroBufferedWord` and `TauCeti.zeroBufferedFinset`: interleaves `n` inner binary words `w i : Fin m → Bool` with `n - 1` contiguous buffers of `B` `false` bits, yielding a word of length `n * m + (n - 1) * B`, together with exact coordinate lookup on codewords and buffers, injectivity, and the rate identity (`TauCeti.blockCodeRate_zeroBufferedFinset`).
- `TauCeti.groupOnesIntoWindows`, `TauCeti.onesPositions`, `TauCeti.bufferWindowBounds`, and `TauCeti.bufferWindows`: segments any received word `y : List Bool` into maximal non-empty `true`-anchored windows separated by runs of at least `B_min` contiguous `false`s while trimming leading and trailing `false`s.
- `TauCeti.isChain_gap_bufferWindowBounds`, `TauCeti.false_between_bufferWindowBounds`, and `TauCeti.exact_window_mem_bufferWindowBounds`: establishes inter-window `false`-gap separation and exact window isolation for any contiguous block of `true`-positions bounded by `B_min`-gaps outside and free of `B_min`-gaps inside.

**Public declarations** (extracted from source; the module docstring lists none)

`div_lt_of_buffered_idx`, `zeroBufferedWord`, `zeroBufferedWord_def`, `codeword_idx_lt`, `buffer_idx_lt`, `zeroBufferedWord_codeword`, `zeroBufferedWord_buffer`, `zeroBufferedWord_injective`, `zeroBufferedFinset`, `zeroBufferedFinset_def`, `card_zeroBufferedFinset_eq`, `blockCodeRate_zeroBufferedFinset`, `groupOnesIntoWindows`, `groupOnesIntoWindows_nil`, `groupOnesIntoWindows_cons`, `onesPositions`, `onesPositions_def`, `mem_onesPositions_iff`, `pairwise_lt_onesPositions`, `bufferWindowBounds`, `bufferWindowBounds_def`, `bufferWindows`, `bufferWindows_def`, `length_bufferWindows`, `head_fst_groupOnesIntoWindows`, `mem_bounds_of_mem_groupOnesIntoWindows`, `isChain_gap_groupOnesIntoWindows`, `exists_mem_groupOnesIntoWindows_of_mem`, `chain_window_lt_of_lt`, `false_between_bufferWindowBounds`, `not_straddle_of_gap_groupOnesIntoWindows`, `not_mem_between_groupOnesIntoWindows`, `exact_window_mem_groupOnesIntoWindows`, `exact_window_mem_bufferWindowBounds`

**Literature-linked results**

- *theorem, close match* — Coordinate lookup, injectivity, and rate formulas for zero-buffered concatenated codes together with inter-window zero-gap separation and exact window isolation. (28 declarations; Haeupler, Shahrasbi & Sudan 2018)

**Sources**: [Haeupler, Shahrasbi & Sudan 2018](https://doi.org/10.4230/lipics.icalp.2018.76), *Synchronization Strings: List Decoding for Insertions and Deletions*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*


### Greedy Fractional Deletion Packing and Window-Dense Deletion Codes

`PaperLib.InformationTheory.ListDecodableDeletionCode.GreedyPacking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ListDecodableDeletionCode/GreedyPacking.lean) · 14 public theorems · 4 definitions · 1,224 lines

This module constructs explicit greedy fractional-deletion codes inside arbitrary candidate finsets and establishes rate lower bounds for $q$-ary, binary, high-deletion, and window-dense endpoint-anchored binary deletion codes:

1. **Greedy fractional deletion packing (`TauCeti.greedyDeletionList`, `TauCeti.greedyFracDeletionCode`, `TauCeti.isFracDeletionCode_greedyFracDeletionCode`, `TauCeti.card_le_card_greedyFracDeletionCode_mul`)**: greedily selects pairwise low-LCS codewords from a candidate finset `S : Finset (Fin m → α)` and proves covering-to-packing cardinality bounds.
2. **Rate bounds (`TauCeti.exists_qary_fracDeletionCode_rate`, `TauCeti.exists_binary_fracDeletionCode_rate`, `TauCeti.exists_highNoise_fracDeletionCode_rate`)**: proves $q$-ary rate $1 - \delta - \gamma$ for $q \ge 2^{2 h(\delta) / \gamma}$, binary rate $1 - 2 h(\delta) - \log_2(\delta m + 1) / m$ for $\delta \in (0, 1 / 2)$, and high-deletion rate $\epsilon \theta$ against $1 - \epsilon$ deletions for $q \ge 64 / \epsilon^{2 / (1 - \theta)}$.
3. **Window-dense endpoint-anchored binary deletion codes (`TauCeti.IsWindowDenseWord`, `TauCeti.windowDenseFinset`, `TauCeti.card_windowDenseFinset_ge`, `TauCeti.exists_windowDense_fracDeletionCode`)**: bounds the number of binary words failing contiguous-window `true`-density via `TauCeti.binomLeTailProb_le_rpow_qaryEntropyBase` and constructs greedy dense binary deletion codes starting and ending with `true`.

**Main declarations**

- `TauCeti.greedyDeletionList`, `TauCeti.greedyDeletionList_def`
- `TauCeti.greedyFracDeletionCode`, `TauCeti.greedyFracDeletionCode_def`, `TauCeti.greedyFracDeletionCode_subset`, `TauCeti.isFracDeletionCode_greedyFracDeletionCode`, `TauCeti.card_le_card_greedyFracDeletionCode_mul`
- `TauCeti.exists_qary_fracDeletionCode_rate`, `TauCeti.exists_binary_fracDeletionCode_rate`, `TauCeti.exists_highNoise_fracDeletionCode_rate`
- `TauCeti.IsWindowDenseWord`, `TauCeti.isWindowDenseWord_def`, `TauCeti.instDecidablePredIsWindowDenseWord`
- `TauCeti.windowDenseFinset`, `TauCeti.windowDenseFinset_def`, `TauCeti.mem_windowDenseFinset_iff`, `TauCeti.card_windowDenseFinset_ge`, `TauCeti.exists_windowDense_fracDeletionCode`

**Literature-linked results**

- *theorem, close match* — Covering-to-packing cardinality bounds for greedy fractional deletion codes and existential rate bounds for q-ary, binary, high-noise, and window-dense deletion codes. (14 declarations; Bukh & Ma 2014)

**Sources**: [Bukh & Ma 2014](https://doi.org/10.1137/140975000), *Longest Common Subsequences in Sets of Words*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*


### Planar Grid Passage Percolation and Finite Bernoulli Tail Bounds

`PaperLib.InformationTheory.ListDecodableDeletionCode.GridPassage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ListDecodableDeletionCode/GridPassage.lean) · 28 public theorems · 11 definitions · 1,146 lines

This module defines two-dimensional directed passage percolation on Boolean grids `Fin R → Fin C → Bool`, connects zero-boundary passage values to longest common subsequences of words, establishes the tropical boundary-exit inequality on suffix sub-grids, and proves upper and lower exponential moment-generating-function tail bounds on finite Bernoulli product spaces:

1. **Planar grid dynamic programming (`TauCeti.gridPassage`, `TauCeti.gridLcsLen`, `TauCeti.le_gridLcsLen_iff`, `TauCeti.wordLcsLen_eq_gridLcsLen`)**: defines directed passage tables with arbitrary top and left boundary increments, characterizes `k ≤ gridLcsLen η` via strictly increasing row/column chains, and proves `wordLcsLen u v = gridLcsLen (matchGrid u v)` for rectangular word pairs `u : Fin R → α`, `v : Fin C → α`.
2. **Suffix sub-grids and tropical boundary-exit inequality (`TauCeti.subGridFrom`, `TauCeti.gridPassage_le_boundary_exit_sup`)**: proves that any boundary-augmented passage value is bounded above by a top-axis or left-axis exit coordinate's boundary prefix sum plus zero-boundary passage on the complementary suffix rectangle.
3. **Finite Bernoulli product weights and MGF tails (`TauCeti.bernoulliVecWeight`, `TauCeti.bernoulliGridWeight`, `TauCeti.sum_bernoulliVecWeight_prefix`, `TauCeti.sum_bernoulliGridWeight_subGridFrom`, `TauCeti.bernoulliVec_tail_le_exp`, `TauCeti.bernoulliVec_lower_tail_le_exp`)**: proves normalization, first-moment identities, prefix/sub-grid marginal invariance, and explicit exponential upper and lower tail bounds.

**Main declarations**

- `TauCeti.gridPassageAux`, `TauCeti.gridPassage`, `TauCeti.gridPassage_zero_zero`, `TauCeti.gridPassage_zero_succ`, `TauCeti.gridPassage_succ_zero`, `TauCeti.gridPassage_succ_succ`, `TauCeti.gridPassage_zero_top_eq`, `TauCeti.gridPassage_zero_left_eq`, `TauCeti.gridPassage_mono`
- `TauCeti.gridLcsLen`, `TauCeti.gridLcsLen_def`, `TauCeti.le_gridLcsLen_iff`, `TauCeti.matchGrid`, `TauCeti.matchGrid_def`, `TauCeti.wordLcsLen_eq_gridLcsLen`
- `TauCeti.subGridFrom`, `TauCeti.subGridFrom_def`, `TauCeti.gridLcsLen_subGridFrom_le`, `TauCeti.gridPassage_le_boundary_exit_sup`
- `TauCeti.boolVecCount`, `TauCeti.boolVecCount_def`, `TauCeti.boolGridCount`, `TauCeti.boolGridCount_def`, `TauCeti.gridLcsLen_le_boolGridCount`
- `TauCeti.bernoulliVecWeight`, `TauCeti.bernoulliVecWeight_def`, `TauCeti.bernoulliVecWeight_nonneg`, `TauCeti.sum_bernoulliVecWeight`, `TauCeti.sum_bernoulliVecWeight_count`, `TauCeti.sum_bernoulliVecWeight_prefix`
- `TauCeti.bernoulliGridWeight`, `TauCeti.bernoulliGridWeight_def`, `TauCeti.bernoulliGridWeight_nonneg`, `TauCeti.sum_bernoulliGridWeight`, `TauCeti.sum_bernoulliGridWeight_subGridFrom`
- `TauCeti.bernoulliVec_tail_le_exp`, `TauCeti.bernoulliVec_lower_tail_le_exp`

**Literature-linked results**

- *theorem, close match* — Equivalence between word LCS length and planar match-grid passage value together with the tropical boundary-exit inequality on suffix rectangles. (14 declarations; Seppäläinen 1997)
- *theorem, close match* — Normalization, marginal invariance, and Chernoff moment-generating-function upper and lower tail bounds for finite Bernoulli product weights. (14 declarations; Kiwi, Loebl & Matoušek 2005)

**Sources**: [Seppäläinen 1997](https://doi.org/10.1214/aoap/1043862416), *Increasing sequences of independent points on the planar lattice*; [Kiwi, Loebl & Matoušek 2005](https://doi.org/10.1016/j.aim.2004.10.012), *Expected length of the longest common subsequence for large alphabets*; [Romik 2015](https://doi.org/10.1017/cbo9781139872003), *The Surprising Mathematics of Longest Increasing Subsequences*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Modulo-Header Synchronization for High-Noise Deletion Codes

`PaperLib.InformationTheory.ListDecodableDeletionCode.HeaderSynchronization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ListDecodableDeletionCode/HeaderSynchronization.lean) · 12 public theorems · 6 definitions · 1,214 lines

This file develops the concatenated synchronization scheme via periodic coordinate headers modulo `D` for worst-case adversarial deletions approaching fraction `1`:

- `TauCeti.headerConcatWord` and `TauCeti.headerConcatFinset`: tags every inner symbol of the `i`-th concatenated block with the modulo-`D` block header `i mod D ∈ Fin D`.
- `TauCeti.blockCodeRate_headerConcatFinset`: rate identity relating the header-tagged concatenated code to its outer code rate, inner symbol capacity, and header alphabet overhead.
- `TauCeti.headerConcatCandidates` and `TauCeti.headerConcatDecode`: partitions a received word into maximal constant-header runs, retains runs of length in `[⌈(ε / 2) * m⌉₊, m]`, strips headers to decode inner codewords into `(index, value)` pairs, prunes index conflicts via `TauCeti.pruneIndexPairs`, and decodes the resulting erased/corrupted word via `TauCeti.rsDecodeErrorsErasures`.
- `TauCeti.headerConcatDecode_eq_some`: proves exact unique recovery from up to a `1 - ε` fraction of worst-case deletions whenever `D ≥ ⌈8 / ε⌉₊`, the inner code corrects a `1 - ε / 2` fraction of deletions, and the outer Reed–Solomon code has dimension `k ≤ ⌊(ε / 2) * n⌋₊`.
- `TauCeti.exists_highNoise_headerConcat_fracDeletionCode`: combines Reed–Solomon outer codes over a finite field `F` of size `q` with greedy inner `(1 - ε / 2)`-deletion codes over `Fin k` (`k = ⌈512 / ε ^ 3⌉₊`) to obtain `(1 - ε)`-deletion-correcting codes over `Fin D × Fin k` of alphabet size `O(1 / ε ^ 4)` and rate `Ω(ε ^ 2)`.

**Public declarations** (extracted from source; the module docstring lists none)

`headerConcatWord`, `headerConcatWord_def`, `headerConcatWord_mul_add`, `headerConcatWord_apply`, `headerConcatFinset`, `headerConcatFinset_def`, `card_headerConcatFinset_eq`, `blockCodeRate_headerConcatFinset`, `headerConcatCandidates`, `headerConcatCandidates_def`, `headerConcatDecode`, `headerConcatDecode_def`, `missed_add_spurious_headerConcatCandidates_le`, `headerConcatDecode_eq_some`, `isFracDeletionCode_headerConcatFinset`, `exists_highNoise_headerConcat_fracDeletionCode`

**Literature-linked results**

- *theorem, close match* — Rate identity, missed-plus-spurious candidate accounting under adversarial deletions, and positive-rate high-noise deletion code existence via modulo-header synchronization. (12 declarations; Haeupler, Shahrasbi & Sudan 2018)

**Sources**: [Haeupler, Shahrasbi & Sudan 2018](https://doi.org/10.4230/lipics.icalp.2018.76), *Synchronization Strings: List Decoding for Insertions and Deletions*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*


### High-Rate Zero-Buffered Binary Deletion Codes Approaching Capacity `1`

`PaperLib.InformationTheory.ListDecodableDeletionCode.HighRateBufferedCode` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ListDecodableDeletionCode/HighRateBufferedCode.lean) · 1 public theorems · 0 definitions · 500 lines

This file combines the zero-buffer synchronization framework of `PaperLib.InformationTheory.ListDecodableDeletionCode.BufferSynchronization` with outer Reed–Solomon codes over finite field extensions of size `q ^ ⌈1 / ε⌉₊` and greedy window-dense binary `(40 * √ε)`-deletion inner codes to construct binary `ε`-deletion codes of rate `1 - O(√ε log₂(1 / ε))`:

- `TauCeti.exists_binary_highRate_bufferConcat_fracDeletionCode`: for every `ε ∈ (0, 1 / 10 ^ 8]`, every `q : ℕ` with `1 / √ε ≤ q`, and every finite field `F` of cardinality `q ^ ⌈1 / ε⌉₊`, constructs a nonempty zero-buffered binary `ε`-deletion code of rate at least `1 - 250 * √ε * log₂(1 / ε)` equipped with exact unique two-stage decoding via `TauCeti.bufferConcatDecode`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_binary_highRate_bufferConcat_fracDeletionCode`

**Literature-linked results**

- *theorem, close match* — Existence of high-rate zero-buffered concatenated binary ε-deletion codes of rate 1 - O(√ε log₂(1/ε)) with unique two-stage decoding. (1 declaration; Haeupler, Shahrasbi & Sudan 2018)

**Sources**: [Haeupler, Shahrasbi & Sudan 2018](https://doi.org/10.4230/lipics.icalp.2018.76), *Synchronization Strings: List Decoding for Insertions and Deletions*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*


### Reed–Solomon Errors-and-Erasures Decoding, Index Pruning, and Frobenius Parvaresh–Vardy Codes

`PaperLib.InformationTheory.ListDecodableDeletionCode.ListRecovery` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ListDecodableDeletionCode/ListRecovery.lean) · 15 public theorems · 9 definitions · 1,360 lines

This module develops two algebraic outer-code primitives underlying concatenated synchronization codes against adversarial deletions:

1. Unique errors-and-erasures decoding (`TauCeti.rsDecodeErrorsErasures`) for `TauCeti.reedSolomonCode` whenever `erasureCount r + 2 * errorCount c r + k ≤ Fintype.card ι` (in particular whenever `r_0 + 2 * t < n - k`), paired with index-conflict pruning (`TauCeti.pruneIndexPairs`) on candidate `(index, symbol)` sets produced by inner decoders.
2. Explicit `Fr`-linear Frobenius Parvaresh–Vardy evaluation maps (`TauCeti.frobeniusPVLinearMap`) over finite field extensions `F / Fr` modulo monic irreducible polynomials `E ∈ F[X]`, together with weighted-simplex list-recovery (`TauCeti.card_agree_frobeniusPV_lt_pow` and `TauCeti.exists_frobeniusPV_listRecover`) via root counting in `AdjoinRoot E`.

**Main declarations**

- `TauCeti.erasureCount`, `TauCeti.errorCount`, `TauCeti.agreeCount`, `TauCeti.rsDecodeErrorsErasures`, `TauCeti.pruneIndexPairs`: errors-and-erasures counts, unique Reed–Solomon errors-and-erasures decoder, and conflict-pruning map from `Set (ι × β)` to `ι → Option β`.
- `TauCeti.eq_of_mem_reedSolomonCode_of_erasure_add_error_le`, `TauCeti.rsDecodeErrorsErasures_eq_some_of_mem`, `TauCeti.erasureCount_add_two_mul_errorCount_pruneIndexPairs_le`: uniqueness and conflict-pruning error-erasure accounting bounds.
- `TauCeti.exists_monic_irreducible_natDegree`: existence of a monic irreducible polynomial of any prescribed degree `K ≥ 1` over any finite field.
- `TauCeti.frobeniusPVLinearMap`, `TauCeti.injective_frobeniusPVLinearMap`, `TauCeti.exists_frobeniusPV_listRecover`: explicit `Fr`-linear Frobenius Parvaresh–Vardy encoding and list-recovery theorem.

**Literature-linked results**

- *theorem, close match* — Unique Reed-Solomon recovery under r₀ + 2e + k ≤ n and erasure-plus-twice-error bound after coordinate-conflict pruning. (10 declarations; Reed & Solomon 1960)
- *theorem, close match* — Existence of monic irreducibles of prescribed degree and weighted-simplex list-recovery for Frobenius Parvaresh-Vardy codes. (5 declarations; Guruswami & Rudra 2008)

**Sources**: [Reed & Solomon 1960](https://doi.org/10.1137/0108018), *Polynomial Codes Over Certain Finite Fields*; [Guruswami & Rudra 2008](https://doi.org/10.1109/tit.2007.911222), *Explicit Codes Achieving List Decoding Capacity: Error-Correction With Optimal Redundancy*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*


### Masked Word-Pair LCS Certifiability and Lower-Tail Concentration

`PaperLib.InformationTheory.ListDecodableDeletionCode.MaskedConcentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ListDecodableDeletionCode/MaskedConcentration.lean) · 14 public theorems · 6 definitions · 1,009 lines

Flags: 1 formalization caveat

This module develops Talagrand certifiability and mean-centered exponential tail bounds for masked longest common subsequence observables `maskedWordLcs mask` on uniform independent word pairs over `Fin k`, subword expectation projection, and the diagonal-block lower-tail concentration inequality for `wordLcsLen`.

**Main declarations**

- `TauCeti.wordLcsLen_comp_equiv`: invariance of `wordLcsLen` under alphabet equivalences without `[DecidableEq]`.
- `TauCeti.uniformFinMeasure`, `TauCeti.uniformWordPairMeasure`, `TauCeti.maskedWordLcs`, `TauCeti.maskedWordLcsMean`, `TauCeti.subwordSlice`: uniform word-pair product measure, masked LCS, its finite expectation, and contiguous subword slicing.
- `TauCeti.maskedWordLcs_hamming_lipschitz`, `TauCeti.isCertifiable_maskedWordLcs`, `TauCeti.maskedWordLcs_mean_tails`: `1`-Hamming Lipschitz continuity, Talagrand certifiability, and two-sided mean-centered exponential tail bounds.
- `TauCeti.wordLcs_lower_tail_fin`: exponential lower-tail bound around `2 * m / √k` via diagonal square-block concatenation.

**Literature-linked results**

- *theorem, close match* — Alphabet-equivalence invariance of word LCS, subword expectation projection, and diagonal-block exponential lower-tail concentration around 2m/√k. (11 declarations; Kiwi, Loebl & Matoušek 2005)
- *theorem, close match* — Hamming-Lipschitz continuity, Talagrand witness certifiability, and two-sided exponential concentration around the mean for masked LCS. (3 declarations; Talagrand 1995)

**Sources**: [Kiwi, Loebl & Matoušek 2005](https://doi.org/10.1016/j.aim.2004.10.012), *Expected length of the longest common subsequence for large alphabets*; [Talagrand 1995](https://doi.org/10.1007/bf02699376), *Concentration of measure and isoperimetric inequalities in product spaces*; [Romik 2015](https://doi.org/10.1017/cbo9781139872003), *The Surprising Mathematics of Longest Increasing Subsequences*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Seppäläinen's Burke Identity and Rectangle Upper Tails for Planar Percolation

`PaperLib.InformationTheory.ListDecodableDeletionCode.PlanarPercolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ListDecodableDeletionCode/PlanarPercolation.lean) · 7 public theorems · 4 definitions · 1,065 lines

This module proves Seppäläinen's exact 4-state Burke stationarity identity for directed planar longest-common-subsequence percolation and establishes universal upper expectation and exponential upper-tail bounds for `TauCeti.gridLcsLen` on `Ber(p)^⊗(R × C)` grids:

1. **Seppäläinen's 4-state Burke invariance (`TauCeti.burkeOutTop`, `TauCeti.burkeOutRight`, `TauCeti.burke_cell_weight_eq`, `TauCeti.sum_burkeGridRightBoundary_weight_eq`, `TauCeti.expected_stationary_gridPassage_eq`)**: proves that whenever `α * β = p * (1 - α) * (1 - β)`, sweeping independent `Ber(α)^⊗C` top increments and `Ber(p)^⊗(R × C)` bulk indicators through `Ber(β)^⊗R` left increments outputs an exact `Ber(β)^⊗R` right-boundary increment vector, giving exact stationary expectation `R * β + C * α`.
2. **Universal rectangle upper expectation and exponential tail (`TauCeti.bernoulliGrid_expected_le`, `TauCeti.bernoulliGrid_upper_tail_le`)**: optimizes the tilted balance parameters `(α_θ, β_θ)` at `θ = √(R / C)` to prove `𝔼[gridLcsLen] ≤ 2 * √(R C p)` and its Bernstein exponential upper tail on arbitrary rectangles.

**Main declarations**

- `TauCeti.burkeOutTop`, `TauCeti.burkeOutRight`, `TauCeti.burke_cell_weight_eq`
- `TauCeti.burkeColSweep`, `TauCeti.sum_burkeColSweep_weight_eq`
- `TauCeti.burkeGridRightBoundary`, `TauCeti.sum_burkeGridRightBoundary_weight_eq`
- `TauCeti.gridPassage_bool_eq_top_add_right`, `TauCeti.expected_stationary_gridPassage_eq`
- `TauCeti.bernoulliGrid_expected_le`, `TauCeti.bernoulliGrid_upper_tail_le`

**Literature-linked results**

- *theorem, close match* — Exact four-state Burke stationarity under αβ = p(1 - α)(1 - β), stationary passage expectation Rβ + Cα, and universal rectangle upper expectation and exponential upper-tail bounds. (7 declarations; Seppäläinen 1998)

**Sources**: [Seppäläinen 1998](https://doi.org/10.1214/aop/1022855751), *Exact limiting shape for a simplified model of first-passage percolation on the plane*; [Romik 2015](https://doi.org/10.1017/cbo9781139872003), *The Surprising Mathematics of Longest Increasing Subsequences*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Probabilistic and Explicit Binary List-Decodable Deletion Codes

`PaperLib.InformationTheory.ListDecodableDeletionCode.RandomExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ListDecodableDeletionCode/RandomExistence.lean) · 5 public theorems · 1 definitions · 1,089 lines

This module establishes the random-coding union bound and existence theorems for binary list-decodable deletion codes:

1. **Tuple and subset list-decodability predicates (`TauCeti.IsTupleListDeletionCode`, `TauCeti.instDecidablePredIsTupleListDeletionCode`, `TauCeti.instDecidablePredFinsetIsListDeletionCode`, `TauCeti.isListDeletionCode_image_of_isTupleListDeletionCode`)**: relates indexed $M$-codeword tuples `Fin M → Fin m → α` to subset codes `Finset (Fin m → α)` and provides constructive decidability instances via canonical length-$\lceil(1 - \delta)m\rceil$ witnesses.
2. **Probabilistic random list-decodability bounds (`TauCeti.card_isTupleListDeletionCode_ge`, `TauCeti.card_powersetCard_isListDeletionCode_ge`)**: proves that for all `1 ≤ m`, `δ ∈ (0, 1 / 2]`, `1 ≤ L`, and `M ≤ 2 ^ ((1 - h(δ) - 3 / L) * m)`, at least a `1 - 2 ^ (-m)` fraction of both uniform $M$-tuples and uniform $M$-subsets (`powersetCard M univ`) are `(δ, L)` list-decodable from deletions.
3. **Near-$1/2$ binary list-decodable codes (`TauCeti.exists_binary_listDeletionCode_half_sub`)**: proves $1 - h(1 / 2 - \epsilon) \ge (2 / \ln 2) \epsilon^2$ via convexity and constructs binary $(1 / 2 - \epsilon, \lceil 6 / \epsilon^2 \rceil)$ list-decodable deletion codes of rate at least $\epsilon^2 / 4$.

**Main declarations**

- `TauCeti.IsTupleListDeletionCode`, `TauCeti.isTupleListDeletionCode_def`, `TauCeti.instDecidablePredIsTupleListDeletionCode`, `TauCeti.instDecidablePredFinsetIsListDeletionCode`, `TauCeti.isListDeletionCode_image_of_isTupleListDeletionCode`
- `TauCeti.card_isTupleListDeletionCode_ge`, `TauCeti.card_powersetCard_isListDeletionCode_ge`
- `TauCeti.exists_binary_listDeletionCode_half_sub`

**Literature-linked results**

- *theorem, close match* — Random-coding union bound achieving binary list-deletion rate 1 - h(δ) - O(1/L) and positive-rate list-decodability up to deletion fraction 1/2 - ε. (5 declarations; Guruswami, Haeupler & Shahrasbi 2021)

**Sources**: [Guruswami, Haeupler & Shahrasbi 2021](https://doi.org/10.1109/tit.2021.3120910), *Optimally Resilient Codes for List-Decoding From Insertions and Deletions*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*


### Bernoulli-to-Rook Coupling and Permutation LIS `2 √t` Asymptotics

`PaperLib.InformationTheory.ListDecodableDeletionCode.RookCoupling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ListDecodableDeletionCode/RookCoupling.lean) · 2 public theorems · 0 definitions · 910 lines

This module evaluates the asymptotic mean `(2 + o(1)) * √t` of longest increasing subsequences of uniform random permutations (`TauCeti.rookLcsMean`) by coupling sparse planar Bernoulli grids `Ber(p)^⊗(N × N)` at `p = λ / N ^ 2` with the rook slices `rookFinset N N s`:

1. **Subset marginals, count variance, and non-rook collision bounds**: proves exact `p ^ S.card` subset-occupation marginals for `bernoulliGridWeight p`, bounds `Var(boolGridCount) ≤ R * C * p`, and bounds both `ℙ(¬ IsRookGrid η)` and `𝔼[boolGridCount η · 1_{¬ IsRookGrid η}]`.
2. **Universal `6 * √t` bound (`TauCeti.rookLcsMean_le_six_sqrt`)**: establishes `rookLcsMean t ≤ 6 * √t` for every `t : ℕ`.
3. **Sharp `(2 ± ε) * √t` asymptotic sandwich (`TauCeti.rookLcsMean_sandwich`)**: combines `bernoulliGrid_expected_le`, `bernoulliGrid_expected_square_ge`, and `rookLcsMean_mono` to prove `(2 - ε) * √t ≤ rookLcsMean t ≤ (2 + ε) * √t` for all sufficiently large `t`.

**Main declarations**

- `TauCeti.rookLcsMean_le_six_sqrt`
- `TauCeti.rookLcsMean_sandwich`

**Literature-linked results**

- *theorem, close match* — Universal 6√t upper bound on the expected longest increasing subsequence length of a uniform random permutation. (1 declaration; Aldous & Diaconis 1995)
- *theorem, close match* — Asymptotic (2 ± ε)√t sandwich for the expected longest increasing subsequence length of uniform random permutations via sparse planar Bernoulli-to-rook coupling. (1 declaration; Logan & Shepp 1977)

**Sources**: [Aldous & Diaconis 1995](https://doi.org/10.1007/bf01204214), *Hammersley's interacting particle process and longest increasing subsequences*; [Logan & Shepp 1977](https://doi.org/10.1016/0001-8708(77)90030-5), *A variational problem for random Young tableaux*; [Romik 2015](https://doi.org/10.1017/cbo9781139872003), *The Surprising Mathematics of Longest Increasing Subsequences*


### Rook Matrices and Permutation Longest Increasing Subsequences

`PaperLib.InformationTheory.ListDecodableDeletionCode.RookMatrices` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ListDecodableDeletionCode/RookMatrices.lean) · 8 public theorems · 6 definitions · 520 lines

This module classifies boolean `R × C` rook matrices and establishes the `(R × C)`-independence and monotonicity of expected longest increasing subsequence length over the symmetric group:

1. **Rook grids and permutation LIS (`TauCeti.IsRookGrid`, `TauCeti.rookFinset`, `TauCeti.permRookGrid`, `TauCeti.permLisLen`, `TauCeti.rookLcsMean`)**: classifies boolean `R × C` matrices with `t` `true` entries and at most one `true` entry per row and column via order-preserving row/column embeddings `Fin t ↪o Fin R`, `Fin t ↪o Fin C` and permutations `Equiv.Perm (Fin t)`.
2. **Transitive `Perm (Fin R) × Perm (Fin C)` action (`TauCeti.sum_rookFinset_mul_gridLcsLen`)**: proves that under any row/column-permutation-invariant weight `w`, the weighted sum of `gridLcsLen` over `rookFinset R C t` factors as `(∑ η ∈ rookFinset R C t, w η) * rookLcsMean t`.
3. **Monotonicity (`TauCeti.rookLcsMean_mono`)**: proves `Monotone rookLcsMean` via the row-deletion bijection `Equiv.Perm (Fin (t + 1)) → rookFinset t (t + 1) t`.

**Main declarations**

- `TauCeti.IsRookGrid`
- `TauCeti.rookFinset`
- `TauCeti.permRookGrid`
- `TauCeti.permLisLen`
- `TauCeti.rookLcsMean`
- `TauCeti.sum_rookFinset_mul_gridLcsLen`
- `TauCeti.rookLcsMean_mono`

**Literature-linked results**

- *theorem, close match* — Characterization of t-entry rook grids, factorization of row/column-invariant weighted sums via rookLcsMean t, and monotonicity of expected LIS length in t. (8 declarations; Romik 2015)

**Sources**: [Romik 2015](https://doi.org/10.1017/cbo9781139872003), *The Surprising Mathematics of Longest Increasing Subsequences*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Maximal Contiguous Run Decomposition and Monotone Sublist Embeddings

`PaperLib.InformationTheory.ListDecodableDeletionCode.RunDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ListDecodableDeletionCode/RunDecomposition.lean) · 14 public theorems · 1 definitions · 352 lines

This module establishes general list-combinatorial primitives underlying block-synchronization decoders for adversarial deletion channels:

- `TauCeti.runsByKey`: partitions any `xs : List γ` into maximal non-empty contiguous runs on which a key function `key : γ → δ` is constant, together with exact flatten (`flatten_runsByKey`), non-emptiness (`ne_nil_of_mem_runsByKey`), within-run key constancy (`key_eq_of_mem_runsByKey`), and adjacent-run key inequality (`isChain_runsByKey`).
- `TauCeti.exists_strictMono_of_sublist_ofFn` and `TauCeti.ofFn_comp_strictMono_sublist`: exact correspondence between sublists `y <+ List.ofFn X` of a fixed-length word and strictly monotone coordinate embeddings `φ : Fin y.length → Fin N`.
- `TauCeti.flatten_getElem_add`, `TauCeti.slice_eq_getElem_runsByKey`, and `TauCeti.cover_runsByKey_index`: cumulative prefix-length indexing and contiguous slice reconstruction for flattened run decompositions.

**Public declarations** (extracted from source; the module docstring lists none)

`runsByKey`, `runsByKey_nil`, `ne_nil_of_mem_runsByKey`, `flatten_runsByKey`, `key_eq_of_mem_runsByKey`, `isChain_runsByKey`, `exists_strictMono_of_sublist_ofFn`, `ofFn_comp_strictMono_sublist`, `getElem_of_eq_ofFn`, `flatten_getElem_add`, `prefix_flatten_add_le`, `prefix_flatten_succ_eq`, `slice_eq_getElem_runsByKey`, `cover_runsByKey_index`, `fin_filter_Icc_card`

**Literature-linked results**

- *theorem, close match* — Exact flatten, non-emptiness, key constancy, and adjacent-run key distinctness for runsByKey together with strictly monotone coordinate characterizations of fixed-length word sublists. (14 declarations; Levenshtein 1966)

**Sources**: [Levenshtein 1966](https://zbmath.org/?q=an:3240929), *Binary codes capable of correcting deletions, insertions, and reversals*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*


### Square Asymptotic Lower Expectation for Planar Bernoulli Percolation

`PaperLib.InformationTheory.ListDecodableDeletionCode.SquarePercolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ListDecodableDeletionCode/SquarePercolation.lean) · 1 public theorems · 3 definitions · 767 lines

This module establishes Seppäläinen's asymptotic lower expectation bound `𝔼[gridLcsLen] ≥ (2 - ε) * L * √p` on square `Ber(p)^⊗(L × L)` grids when `p` is small and the macro-scale `L * √p` is large:

1. **Two-scale checkpoint gap (`checkpoint_gap_bound`)**: proves the algebraic concavity gap `x + 2 * √(1 - x) = 2 - (1 - √(1 - x)) ^ 2 ≤ 2 - δ ^ 2 / 64` uniformly for `x ∈ [δ / 4, 1]`.
2. **Stationary-to-zero-boundary event coupling (`TauCeti.bernoulliGrid_expected_square_ge`)**: couples `Ber(p)^⊗(L × L)` with balanced `Ber(α)^⊗L` top and left boundaries at `α = √p / (1 + √p)`, concentrates `G_stat = boolVecCount top + boolVecCount right` from below via `TauCeti.bernoulliVec_lower_tail_le_exp`, rules out boundary exits past `⌊δ / 2 * L⌋` via `TauCeti.gridPassage_le_boundary_exit_sup` and `M` checkpoints, and concludes `𝔼[gridLcsLen] ≥ (2 - ε) * L * √p`.

**Main declarations**

- `TauCeti.bernoulliGrid_expected_square_ge`

**Literature-linked results**

- *theorem, close match* — Asymptotic (2 - ε)L√p lower bound on expected planar Bernoulli LCS passage length on L × L grids via balanced Burke boundary coupling and checkpoint exit control. (1 declaration; Seppäläinen 1997)

**Sources**: [Seppäläinen 1997](https://doi.org/10.1214/aoap/1043862416), *Increasing sequences of independent points on the planar lattice*; [Romik 2015](https://doi.org/10.1017/cbo9781139872003), *The Surprising Mathematics of Longest Increasing Subsequences*


### Large-Alphabet Random-Word LCS Concentration and High-Noise Deletion Codes

`PaperLib.InformationTheory.ListDecodableDeletionCode.SubsequenceAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ListDecodableDeletionCode/SubsequenceAsymptotics.lean) · 2 public theorems · 5 definitions · 1,334 lines

This module completes the monotone corridor covering upper-tail bound and establishes exponential concentration around `2 * m / √k` for the longest common subsequence length `wordLcsLen u v` of two independent uniformly random words `u, v : Fin m → α` over a large alphabet `α` (`k = Fintype.card α`) when `√k` and `m / √k` are sufficiently large (Kiwi, Loebl, and Matoušek 2004, Theorem 1), together with its probabilistic consequence for high-noise `(1 - ε)`-deletion codes of positive rate `Ω(ε / log₂(1 / ε))` over alphabets of size `Θ(1 / ε ^ 2)`.

**Main declarations**

- `TauCeti.kiwi_loebl_matousek_wordLcsLen`: exponential concentration `Pr[|wordLcsLen u v - 2 * m / √k| ≥ γ * m / √k] ≤ exp (- c * m / √k)` for independent uniform words `u, v : Fin m → α`.
- `TauCeti.exists_highNoise_fracDeletionCode_sqrt_alphabet`: existence of `(1 - ε)`-deletion codes over alphabets of size in `[(4 / ε) ^ 2, 2 * (4 / ε) ^ 2]` achieving normalized rate at least `c₀ * (ε / log₂(1 / ε))` for every `m ≥ 1`.

**Literature-linked results**

- *theorem, exact match* — Kiwi-Loebl-Matoušek exponential concentration of longest common subsequence length around 2m/√k for independent uniform random words over a k-letter alphabet. (1 declaration; Kiwi, Loebl & Matoušek 2005)
- *theorem, close match* — Probabilistic existence of positive-rate Ω(ε/log₂(1/ε)) codes correcting a 1 - ε fraction of deletions over alphabets of size Θ(1/ε²). (1 declaration; Bukh & Ma 2014)

**Sources**: [Kiwi, Loebl & Matoušek 2005](https://doi.org/10.1016/j.aim.2004.10.012), *Expected length of the longest common subsequence for large alphabets*; [Bukh & Ma 2014](https://doi.org/10.1137/140975000), *Longest Common Subsequences in Sets of Words*; [Romik 2015](https://doi.org/10.1017/cbo9781139872003), *The Surprising Mathematics of Longest Increasing Subsequences*


### Supersequence Enumeration, LCS Ball Bounds, and Fractional Binomial-Entropy Bounds

`PaperLib.InformationTheory.ListDecodableDeletionCode.SupersequenceCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ListDecodableDeletionCode/SupersequenceCount.lean) · 16 public theorems · 3 definitions · 600 lines

This module establishes exact supersequence enumeration over arbitrary finite alphabets together with universal $q$-ary and sharp binary supersequence bounds, longest-common-subsequence ball cardinality bounds, and fractional ceiling binomial-entropy bounds:

1. **Levenshtein–Hirschberg exact supersequence identity (`TauCeti.superseqFinset`, `TauCeti.superseqCountSum`, `TauCeti.card_superseqFinset_eq_superseqCountSum`)**: proves that for every nonempty word `s : Fin ℓ → α` (`1 ≤ ℓ`) over a finite alphabet `α` of size `q`, the number of words `u : Fin m → α` containing `List.ofFn s` as a subsequence depends only on `(q, m, ℓ)` and equals $\sum_{t = \ell}^m \binom{t - 1}{\ell - 1} q^{m - t} (q - 1)^{t - \ell}$.
2. **Universal $q$-ary and sharp binary supersequence bounds (`TauCeti.superseqCountSum_le_pow_mul_choose`, `TauCeti.card_superseqFinset_le_pow_mul_choose`, `TauCeti.superseqCountSum_two_le`, `TauCeti.card_superseqFinset_two_le`, `TauCeti.card_superseqFinset_two_le_mul_choose`, `TauCeti.mul_choose_pred_le_sub_mul_choose_iff`)**: proves $\le q^{m - \ell} \binom{m}{\ell}$ for all `1 ≤ ℓ`, proves $\le (m - \ell + 1) \binom{m - 1}{\ell - 1} \le (m - \ell + 1) \binom{m}{\ell}$ for binary alphabets when `m + 1 ≤ 2 * ℓ`, and characterizes when the stricter factor `m - ℓ` holds (`ℓ ≤ (m - ℓ) ^ 2`).
3. **LCS ball cardinality and fractional ceiling binomial bounds (`TauCeti.wordOfList`, `TauCeti.card_filter_le_wordLcsLen_le`, `TauCeti.qaryEntropyBase_two_one_sub`, `TauCeti.choose_ceil_one_sub_le_rpow_mul_shift`, `TauCeti.choose_ceil_one_sub_le_two_rpow`)**: bounds the number of length-`m` words sharing a common subsequence of length `ℓ` with a fixed word and bounds $\binom{m}{\lceil(1 - \delta)m\rceil}$ in terms of binary Shannon entropy.

**Main declarations**

- `TauCeti.superseqFinset`, `TauCeti.superseqFinset_def`, `TauCeti.mem_superseqFinset_iff`
- `TauCeti.superseqCountSum`, `TauCeti.superseqCountSum_def`, `TauCeti.card_superseqFinset_eq_superseqCountSum`
- `TauCeti.superseqCountSum_le_pow_mul_choose`, `TauCeti.card_superseqFinset_le_pow_mul_choose`, `TauCeti.superseqCountSum_two_le`, `TauCeti.card_superseqFinset_two_le`, `TauCeti.card_superseqFinset_two_le_mul_choose`, `TauCeti.mul_choose_pred_le_sub_mul_choose_iff`
- `TauCeti.wordOfList`, `TauCeti.wordOfList_def`, `TauCeti.ofFn_wordOfList`, `TauCeti.card_filter_le_wordLcsLen_le`
- `TauCeti.qaryEntropyBase_two_one_sub`, `TauCeti.choose_ceil_one_sub_le_rpow_mul_shift`, `TauCeti.choose_ceil_one_sub_le_two_rpow`

**Literature-linked results**

- *theorem, close match* — Word-independent exact supersequence count ∑_{t=ℓ}^m C(t-1, ℓ-1) q^{m-t}(q-1)^{t-ℓ} together with universal q-ary and sharp binary upper bounds. (10 declarations; Hirschberg 1999)
- *theorem, close match* — Upper bounds on LCS ball cardinalities and binary-entropy exponential bounds on ceiling binomial coefficients. (6 declarations; Wachter-Zeh 2018)

**Sources**: [Hirschberg 1999](https://doi.org/10.1007/3-540-48452-3_9), *Bounds on the Number of String Subsequences*; [Wachter-Zeh 2018](https://doi.org/10.1109/tit.2017.2777471), *List Decoding of Insertions and Deletions*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*


### Sliding-Window Synchronization and Parvaresh–Vardy Binary List-Decodable Deletion Codes

`PaperLib.InformationTheory.ListDecodableDeletionCode.WindowListSynchronization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ListDecodableDeletionCode/WindowListSynchronization.lean) · 11 public theorems · 3 definitions · 1,210 lines

This file develops the sliding-window synchronization decoder and concatenated Parvaresh–Vardy outer / binary list-decodable inner code construction against a `1 / 2 - ε` fraction of worst-case deletions over the binary alphabet:

- `TauCeti.ceil_add_floor_le_ceil_add`: for `x, y ≥ 0`, `⌈x⌉₊ + ⌊y⌋₊ ≤ ⌈x + y⌉₊`, ensuring exact discrete window-plus-stride containment inside surviving inner blocks without rounding loss.
- `TauCeti.slidingWindows`: extracts fixed-width `W` windows spaced at stride `S` across a received word `y : List α` together with the trailing width-`W` suffix window, and proves that every contiguous subslice `(y.drop a).take b` of length `b ≥ W + S` contains at least one window in `slidingWindows W S y` (`TauCeti.exists_mem_slidingWindows_sublist`).
- `TauCeti.windowListRecoverSets`: aggregates per-coordinate outer-symbol candidate sets across all sliding windows, bounding the total candidate list size (`TauCeti.sum_card_windowListRecoverSets_le`) and lower-bounding the number of outer blocks whose true symbol is recovered (`TauCeti.ncard_agree_windowListRecoverSets_ge`).
- `TauCeti.isListDeletionCode_concat_windowListRecover` and `TauCeti.exists_binary_windowPV_listDeletionCode`: combines Frobenius Parvaresh–Vardy list recovery over an extension of `ZMod 2` with binary `(1 / 2 - ε / 4)`-list-decodable inner codes to produce binary `(1 / 2 - ε)`-list-decodable codes of rate `Ω(ε ^ 3 / (log₂ (1 / ε)) ^ 2)` and list size `(1 / ε) ^ O(log₂ log₂ (1 / ε))`.

**Public declarations** (extracted from source; the module docstring lists none)

`ceil_add_floor_le_ceil_add`, `slidingWindows`, `slidingWindows_def`, `length_eq_of_mem_slidingWindows`, `length_slidingWindows_le`, `exists_mem_slidingWindows_sublist`, `windowListRecoverSets`, `windowListRecoverSets_def`, `mem_windowListRecoverSets_iff`, `sum_card_windowListRecoverSets_le`, `ncard_agree_windowListRecoverSets_ge`, `isListDeletionCode_concat_windowListRecover`, `exists_binary_windowPV_listDeletionCode`

**Literature-linked results**

- *theorem, close match* — Subslice containment in sliding windows, candidate list-size sum bounds, and concatenated Frobenius Parvaresh-Vardy binary list-decodable deletion codes resilient to a 1/2 - ε deletion fraction. (11 declarations; Guruswami, Haeupler & Shahrasbi 2021)

**Sources**: [Guruswami, Haeupler & Shahrasbi 2021](https://doi.org/10.1109/tit.2021.3120910), *Optimally Resilient Codes for List-Decoding From Insertions and Deletions*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*


### Uniform Word-Pair Block Expectations via Rook-Matrix Coupling

`PaperLib.InformationTheory.ListDecodableDeletionCode.WordBlockCoupling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ListDecodableDeletionCode/WordBlockCoupling.lean) · 2 public theorems · 1 definitions · 1,200 lines

This module transfers the permutation-LIS asymptotics (`TauCeti.rookLcsMean_le_six_sqrt`, `TauCeti.rookLcsMean_sandwich`) from rook grids to uniform random word pairs `(u, v) ∈ (Fin H → α) × (Fin W → α)` over any finite nonempty alphabet `α` of cardinality `k = Fintype.card α`:

1. **Pinned-coordinate fiber cardinalities (`card_wordPair_pin1`, `card_wordPair_pin2_uv`, `card_wordPair_pin2_uu`, `card_wordPair_pin3_uv`)**: computes exact `k ^ (H + W - d)` match-fiber sizes via `Function.update` product bijections without subtraction preconditions.
2. **Pairwise-independent match statistics and non-rook collision bounds (`wordPair_matchCount_mean_var`, `wordPair_nonRook_prob_le`, `wordPair_nonRook_count_le`)**: proves `𝔼[X] = H * W / k`, `Var(X) ≤ H * W / k`, and bounds `𝔼[X · 1_{¬ IsRookGrid}]` by `H * W * (H + W) / k ^ 2 + H ^ 2 * W ^ 2 * (H + W) / k ^ 3`.
3. **Rectangular upper and square lower block expectation bounds (`TauCeti.wordLcs_block_expected_le`, `TauCeti.wordLcs_block_expected_square_ge`)**: derives universal rectangular upper bounds and macro-block square `(2 - ε) * L / √k` lower bounds for `𝔼[wordLcsLen u v]`.

**Main declarations**

- `TauCeti.wordLcs_block_expected_le`
- `TauCeti.wordLcs_block_expected_square_ge`

**Literature-linked results**

- *theorem, close match* — Rectangular upper bound and asymptotic (2 - ε)L/√k square macro-block lower bound on expected word-pair LCS length via rook-matrix coupling. (2 declarations; Kiwi, Loebl & Matoušek 2005)

**Sources**: [Kiwi, Loebl & Matoušek 2005](https://doi.org/10.1016/j.aim.2004.10.012), *Expected length of the longest common subsequence for large alphabets*; [Romik 2015](https://doi.org/10.1017/cbo9781139872003), *The Surprising Mathematics of Longest Increasing Subsequences*


