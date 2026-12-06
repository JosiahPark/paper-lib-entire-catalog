# Q Expansion

Area `PaperLib.NumberTheory.QExpansion` of DeepMind's PaperLib: 8 modules, 259 public theorems, 33 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 102 | Foundations of Real $q$-Expansions |
| `DoublyUnivoqueIsolated` | 3 | Topological Structure of Univoque Closure and Doubly Univoque Isolated Bases |
| `Greedy` | 58 | Greedy and Quasi-Greedy Real $q$-Expansions |
| `KomornikLoreti` | 14 | Komornik--Loreti Base and Univoque Base-Set Characterizations |
| `Univoque` | 42 | Univoque Sets, Generalized Golden Ratios, and Word Doubling |
| `UnivoqueClosure` | 4 | Closure of the Univoque Base Set and One-Sided Approximations |
| `UnivoqueComponents` | 7 | Closedness and Local Constancy of Univoque Sets |
| `WordDoubleComponent` | 29 | Word-Doubling Connected Components and Block Transition Rules |

### Foundations of Real $q$-Expansions

`PaperLib.NumberTheory.QExpansion.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QExpansion/Basic.lean) · 102 public theorems · 11 definitions · 807 lines

Flags: 2 formalization caveats

Foundational symbolic, lexicographic, analytic, and ultrametric infrastructure for real $q$-expansions over $\{0, \dots, m\}$: word/sequence reflection, lexicographic comparison, tail-support classes (`IsInfiniteSeq`, `IsFiniteSeq`, `IsDoublyInfinite`), the evaluation map `qEval`, joint continuity, greedy surjectivity onto `qInterval`, prefix ultrametric `qDist`, and concrete `m = 2` separation witnesses.

**Main declarations**

- Reflection & word ops: `wordReflect`, `qReflect`, `wordInc`, `wordDec`, `toLex_qReflect_lt_iff`, `toLex_prependWord_lt_prependWord_iff`, `wordReflect_wordInc`, `wordInc_wordDec`, `toLex_prependWord_lt_wordInc`, `toLex_wordDec_prependWord_lt`.
- Sequences: `IsInfiniteSeq`, `IsFiniteSeq`, `IsDoublyInfinite`, `not_isInfiniteSeq_iff_isFiniteSeq`, `isInfiniteSeq_shift_iff`, `isInfiniteSeq_prependWord_iff`, `isDoublyInfinite_qReflect_iff`.
- Evaluation & ultrametric: `qInterval`, `qEval`, `summable_qEval`, `qEval_mem_qInterval`, `qEval_eq_zero_iff`, `qEval_eq_upper_iff`, `qEval_qReflect`, `qEval_eq_head_add_shift`, `qEval_prependWord`, `qEval_periodic`, `qEval_lt_of_le_of_lt`, `qEval_tail_bound`, `continuousOn_qEval_prod`, `exists_qEval_eq`, `qDist`, `qDist_ultrametric`, `tendsto_iff_qDist`.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in QExpansion.Basic (Foundations of Real q-Expansions). (15 declarations; Parry 1960; Erdős, Joó & Komornik 1990)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in QExpansion.Basic (Foundations of Real q-Expansions). (15 declarations; Parry 1960; Erdős, Joó & Komornik 1990)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in QExpansion.Basic (Foundations of Real q-Expansions). (15 declarations; Parry 1960; Erdős, Joó & Komornik 1990)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in QExpansion.Basic (Foundations of Real q-Expansions). (15 declarations; Parry 1960; Erdős, Joó & Komornik 1990)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in QExpansion.Basic (Foundations of Real q-Expansions). (15 declarations; Parry 1960; Erdős, Joó & Komornik 1990)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in QExpansion.Basic (Foundations of Real q-Expansions). (15 declarations; Parry 1960; Erdős, Joó & Komornik 1990)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in QExpansion.Basic (Foundations of Real q-Expansions). (12 declarations; Parry 1960; Erdős, Joó & Komornik 1990)

**Sources**: [Dajani & Kraaikamp 2002](https://doi.org/10.5948/upo9781614440277), *Ergodic Theory of Numbers*; [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Parry 1960](https://doi.org/10.1007/bf02020954), *On the beta-expansions of real numbers*; [Erdős, Joó & Komornik 1990](https://doi.org/10.24033/bsmf.2151), *Characterization of the unique expansions 1 = sum_{i=1}^infinity q^{-n_i} and related problems*


### Topological Structure of Univoque Closure and Doubly Univoque Isolated Bases

`PaperLib.NumberTheory.QExpansion.DoublyUnivoqueIsolated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QExpansion/DoublyUnivoqueIsolated.lean) · 3 public theorems · 0 definitions · 441 lines

Topological perfection of `closure (univoqueBaseSet m)` for `m ≥ 1`, connected-component decomposition of `(((m / 2 : ℕ) : ℝ) + 1, (m : ℝ) + 1] \ closure (univoqueBaseSet m)`, and the word-doubling characterization of isolated bases in `doublyUnivoqueBaseSet m \ (closure (univoqueBaseSet m) ∪ {generalizedGoldenRatio m})`.

**Main declarations**

- `perfect_closure_univoqueBaseSet`: for every `m ≥ 1`, `closure (univoqueBaseSet m)` is a perfect subset of `ℝ`.
- `exists_component_of_mem_Ioc_diff_closure`: every base in `(((m / 2 : ℕ) : ℝ) + 1, (m : ℝ) + 1] \ closure (univoqueBaseSet m)` lies in a maximal open component `(q₀, q₀Star)` disjoint from `closure (univoqueBaseSet m)`.
- `exists_alphaSeq_doublyUnivoqueBaseSet_diff`: every `q ∈ doublyUnivoqueBaseSet m \ (closure (univoqueBaseSet m) ∪ {generalizedGoldenRatio m})` satisfies `alphaSeq m q = (wordInc a ++ wordReflect (wordInc a))^∞` for a nonempty block `a` with `a.getLast < Fin.last m`, `GoodWord (wordInc a)`, and `qReflect (a^∞) ≤ σ^n (a^∞) ≤ a^∞` for all `n ≥ 1`.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in QExpansion.DoublyUnivoqueIsolated (Topological Structure of Univoque Closure and Doubly Univoque Isolated Bases). (3 declarations; de Vries & Komornik 2009; Komornik & Loreti 1998; Glendinning & Sidorov 2001)

**Sources**: [Dajani & Kraaikamp 2002](https://doi.org/10.5948/upo9781614440277), *Ergodic Theory of Numbers*; [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [de Vries & Komornik 2009](https://doi.org/10.1016/j.aim.2008.12.008), *Unique expansions of real numbers*; [Komornik & Loreti 1998](https://doi.org/10.1080/00029890.1998.12004937), *Unique Developments in Non-Integer Bases*; [Glendinning & Sidorov 2001](https://doi.org/10.4310/mrl.2001.v8.n4.a12), *Unique Representations of Real Numbers in Non-Integer Bases*


### Greedy and Quasi-Greedy Real $q$-Expansions

`PaperLib.NumberTheory.QExpansion.Greedy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QExpansion/Greedy.lean) · 58 public theorems · 6 definitions · 1,320 lines

Greedy and quasi-greedy expansion algorithms in non-integer bases $q \in (1, m + 1]$ over $\{0, \dots, m\}$, lexicographic extremality, shift-domination, and Parry--Baiocchi--Komornik characterizations of $\alpha(q)$ and $\beta(q)$.

**Main declarations**

- Algorithms: `greedyRem`, `greedySeq`, `betaSeq`, `quasiGreedyRem`, `quasiGreedySeq`, `alphaSeq`, `greedyRem_add`, `quasiGreedyRem_add`, `shift_iterate_greedySeq`, `shift_iterate_quasiGreedySeq`.
- Extremality & periodicity: `qEval_split_shift`, `qEval_greedySeq`, `qEval_betaSeq`, `greedySeq_eq_max`, `greedySeq_strictMono`, `qEval_quasiGreedySeq`, `isInfiniteSeq_quasiGreedySeq`, `qEval_alphaSeq`, `quasiGreedySeq_eq_max`, `quasiGreedySeq_strictMono`, `shift_iterate_alphaSeq_le`, `shift_iterate_betaSeq_lt`, `prependWord_one_lt_betaSeq`, `alphaSeq_of_betaSeq_prependWord`, `betaSeq_of_minimal_periodic_alphaSeq`.
- Shift-domination & Parry/BK: `qEval_lt_of_base_lt`, `shift_domination_le`, `shift_domination_eq_one`, `alphaSeq_strictMonoOn`, `betaSeq_strictMonoOn`, `exists_alphaSeq_eq`, `exists_betaSeq_eq`, `tendsto_alphaSeq_within_Iio`, `tendsto_betaSeq_within_Ioi`.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in QExpansion.Greedy (Greedy and Quasi-Greedy Real q-Expansions). (15 declarations; de Vries & Komornik 2009; Komornik & Loreti 1998; Glendinning & Sidorov 2001)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in QExpansion.Greedy (Greedy and Quasi-Greedy Real q-Expansions). (15 declarations; de Vries & Komornik 2009; Komornik & Loreti 1998; Glendinning & Sidorov 2001)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in QExpansion.Greedy (Greedy and Quasi-Greedy Real q-Expansions). (15 declarations; de Vries & Komornik 2009; Komornik & Loreti 1998; Glendinning & Sidorov 2001)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in QExpansion.Greedy (Greedy and Quasi-Greedy Real q-Expansions). (13 declarations; de Vries & Komornik 2009; Komornik & Loreti 1998; Glendinning & Sidorov 2001)

**Sources**: [Dajani & Kraaikamp 2002](https://doi.org/10.5948/upo9781614440277), *Ergodic Theory of Numbers*; [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [de Vries & Komornik 2009](https://doi.org/10.1016/j.aim.2008.12.008), *Unique expansions of real numbers*; [Komornik & Loreti 1998](https://doi.org/10.1080/00029890.1998.12004937), *Unique Developments in Non-Integer Bases*; [Glendinning & Sidorov 2001](https://doi.org/10.4310/mrl.2001.v8.n4.a12), *Unique Representations of Real Numbers in Non-Integer Bases*


### Komornik--Loreti Base and Univoque Base-Set Characterizations

`PaperLib.NumberTheory.QExpansion.KomornikLoreti` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QExpansion/KomornikLoreti.lean) · 14 public theorems · 1 definitions · 1,013 lines

Flags: 1 formalization caveat

Properties of the Komornik--Loreti sequence `komornikLoretiSeq m` and base `komornikLoretiBase m`, together with shift characterizations of `univoqueBaseSet m` and `doublyUnivoqueBaseSet m`.

**Main declarations**

- Komornik--Loreti constant: `goodWord_singleton_mid`, `komornikLoretiSeq_eq_wordDoubleSeq`, `komornikLoretiBase`, `komornikLoretiBase_def`, `komornikLoretiBase_mem_Ioc`, `komornikLoretiBase_mem_Ioo`, `alphaSeq_komornikLoretiBase`, `komornikLoretiBase_mem_univoqueBaseSet`, `generalizedGoldenRatio_lt_komornikLoretiBase`, `komornikLoretiBase_le_of_mem_univoqueBaseSet`.
- Base-set characterizations: `qReflect_mem_univoqueSeqSet_iff`, `alphaSeq_eq_betaSeq_of_mem_univoqueBaseSet`, `mem_univoqueBaseSet_iff_lt`, `mem_doublyUnivoqueBaseSet_iff`, `generalizedGoldenRatio_lt_of_mem_doublyUnivoqueBaseSet_ne`.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in QExpansion.KomornikLoreti (Komornik--Loreti Base and Univoque Base-Set Characterizations). (14 declarations; Komornik & Loreti 1998; Allouche & Cosnard 2000; de Vries & Komornik 2009)

**Sources**: [Dajani & Kraaikamp 2002](https://doi.org/10.5948/upo9781614440277), *Ergodic Theory of Numbers*; [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Komornik & Loreti 1998](https://doi.org/10.1080/00029890.1998.12004937), *Unique Developments in Non-Integer Bases*; [Allouche & Cosnard 2000](https://doi.org/10.1080/00029890.2000.12005220), *The Komornik-Loreti Constant is Transcendental*; [de Vries & Komornik 2009](https://doi.org/10.1016/j.aim.2008.12.008), *Unique expansions of real numbers*


### Univoque Sets, Generalized Golden Ratios, and Word Doubling

`PaperLib.NumberTheory.QExpansion.Univoque` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QExpansion/Univoque.lean) · 42 public theorems · 11 definitions · 1,439 lines

Flags: 3 formalization caveats

Baiocchi--Komornik shift characterizations of unique and doubly infinite real $q$-expansions over $\{0, \dots, m\}$, the generalized golden ratios $\mathcal{G}(m)$, the Komornik--Loreti sequence $\kappa_m$, and the word-doubling admissibility hierarchy.

**Main declarations**

- Sets & constants: `univoqueSet`, `univoqueSeqSet`, `doublyUnivoqueSet`, `univoqueBaseSet`, `doublyUnivoqueBaseSet`, `generalizedGoldenRatio`, `komornikLoretiSeq`, `wordDouble`, `wordDoubleIter`, `wordDoubleSeq`, `GoodWord`.
- Generalized golden ratio: `generalizedGoldenRatio_zero`, `generalizedGoldenRatio_even`, `generalizedGoldenRatio_odd`, `generalizedGoldenRatio_sq_odd`, `generalizedGoldenRatio_mem_Ioo`, `one_add_half_le_generalizedGoldenRatio`, `half_add_one_lt_generalizedGoldenRatio`, `generalizedGoldenRatio_lt_half_add_two`, `alphaSeq_generalizedGoldenRatio_even`, `alphaSeq_generalizedGoldenRatio_odd`.
- Baiocchi--Komornik: `univoqueSet_subset_doublyUnivoqueSet`, `univoqueBaseSet_subset_doublyUnivoqueBaseSet`, `mem_univoqueSeqSet_iff_shift`, `mem_univoqueSeqSet_iff_prefix_ne`, `univoqueSeqSet_mono`, `mem_doublyUnivoqueSet_of_shift_le_betaSeq`, `univoqueSet_eq_endpoints_of_le_generalizedGoldenRatio`.
- Word doubling: `goodWord_wordDouble`, `goodWord_wordDoubleIter`, `wordDoubleSeq_apply_eq_iter`, `wordDoubleSeq_shift_bounds`, `wordDoubleSeq_isDoublyInfinite`, `wordDoubleSeq_mem_univoqueSeqSet`.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in QExpansion.Univoque (Univoque Sets, Generalized Golden Ratios, and Word Doubling). (15 declarations; de Vries & Komornik 2009; Komornik & Loreti 1998; Glendinning & Sidorov 2001)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in QExpansion.Univoque (Univoque Sets, Generalized Golden Ratios, and Word Doubling). (15 declarations; de Vries & Komornik 2009; Komornik & Loreti 1998; Glendinning & Sidorov 2001)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in QExpansion.Univoque (Univoque Sets, Generalized Golden Ratios, and Word Doubling). (12 declarations; de Vries & Komornik 2009; Komornik & Loreti 1998; Glendinning & Sidorov 2001)

**Sources**: [Dajani & Kraaikamp 2002](https://doi.org/10.5948/upo9781614440277), *Ergodic Theory of Numbers*; [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [de Vries & Komornik 2009](https://doi.org/10.1016/j.aim.2008.12.008), *Unique expansions of real numbers*; [Komornik & Loreti 1998](https://doi.org/10.1080/00029890.1998.12004937), *Unique Developments in Non-Integer Bases*; [Glendinning & Sidorov 2001](https://doi.org/10.4310/mrl.2001.v8.n4.a12), *Unique Representations of Real Numbers in Non-Integer Bases*


### Closure of the Univoque Base Set and One-Sided Approximations

`PaperLib.NumberTheory.QExpansion.UnivoqueClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QExpansion/UnivoqueClosure.lean) · 4 public theorems · 1 definitions · 1,140 lines

Shift characterization of `closure (univoqueBaseSet m)`, periodicity of `closure (univoqueBaseSet m) \ univoqueBaseSet m`, and left/right sequence approximations in `univoqueBaseSet m`.

**Main declarations**

- `exists_tendsto_within_univoqueBaseSet`: left approximation in `univoqueBaseSet m` for periodic `alphaSeq m q` satisfying the closure shift bounds.
- `mem_closure_univoqueBaseSet_iff`: shift characterization of `closure (univoqueBaseSet m)`.
- `periodic_alphaSeq_of_mem_closure_diff`: periodicity of `alphaSeq m q` on `closure (univoqueBaseSet m) \ univoqueBaseSet m`.
- `exists_tendsto_Ioi_univoqueBaseSet`: right approximation in `univoqueBaseSet m` for every `q ∈ univoqueBaseSet m \ {m + 1}`.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in QExpansion.UnivoqueClosure (Closure of the Univoque Base Set and One-Sided Approximations). (4 declarations; de Vries & Komornik 2009; Komornik & Loreti 1998; Glendinning & Sidorov 2001)

**Sources**: [Dajani & Kraaikamp 2002](https://doi.org/10.5948/upo9781614440277), *Ergodic Theory of Numbers*; [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [de Vries & Komornik 2009](https://doi.org/10.1016/j.aim.2008.12.008), *Unique expansions of real numbers*; [Komornik & Loreti 1998](https://doi.org/10.1080/00029890.1998.12004937), *Unique Developments in Non-Integer Bases*; [Glendinning & Sidorov 2001](https://doi.org/10.4310/mrl.2001.v8.n4.a12), *Unique Representations of Real Numbers in Non-Integer Bases*


### Closedness and Local Constancy of Univoque Sets

`PaperLib.NumberTheory.QExpansion.UnivoqueComponents` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QExpansion/UnivoqueComponents.lean) · 7 public theorems · 1 definitions · 1,421 lines

Topological closedness criteria for `univoqueSeqSet m q`, `univoqueSet m q`, and `doublyUnivoqueBaseSet m`; characterization of `univoqueSet m q = doublyUnivoqueSet m q`; and local and interval constancy of `univoqueSeqSet m q` outside `doublyUnivoqueBaseSet m`.

**Main declarations**

- `isClosed_univoqueSeqSet_of_not_mem_closure`: `univoqueSeqSet m q` is closed in Cantor space when `q ∈ (1, m + 1] \ closure (univoqueBaseSet m)`.
- `isClosed_univoqueSet_of_not_mem_closure`: `univoqueSet m q` is closed in `ℝ` when `q ∈ (1, m + 1] \ closure (univoqueBaseSet m)`.
- `isClosed_univoqueSet_iff`: for `0 < m` and `q ∈ (1, m + 1]`, `univoqueSet m q` is closed iff `q ∉ closure (univoqueBaseSet m)`.
- `univoqueSet_eq_doublyUnivoqueSet_iff`: for `0 < m` and `q ∈ (1, m + 1]`, `univoqueSet m q = doublyUnivoqueSet m q` iff `q ∉ doublyUnivoqueBaseSet m`.
- `isClosed_doublyUnivoqueBaseSet`: `doublyUnivoqueBaseSet m` is closed in `ℝ`.
- `univoqueSeqSet_eqOn_nhds_of_not_mem_doublyUnivoqueBaseSet`: local constancy of `univoqueSeqSet m` on neighborhoods of points in `(1, m + 1] \ doublyUnivoqueBaseSet m`.
- `univoqueSeqSet_eq_of_Ioo_disjoint_doublyUnivoqueBaseSet`: interval constancy of `univoqueSeqSet m` on `(p₁, p₂]` when `(p₁, p₂)` avoids `doublyUnivoqueBaseSet m` and `p₂ ∉ closure (univoqueBaseSet m)`.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in QExpansion.UnivoqueComponents (Closedness and Local Constancy of Univoque Sets). (7 declarations; de Vries & Komornik 2009; Komornik & Loreti 1998; Glendinning & Sidorov 2001)

**Sources**: [Dajani & Kraaikamp 2002](https://doi.org/10.5948/upo9781614440277), *Ergodic Theory of Numbers*; [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [de Vries & Komornik 2009](https://doi.org/10.1016/j.aim.2008.12.008), *Unique expansions of real numbers*; [Komornik & Loreti 1998](https://doi.org/10.1080/00029890.1998.12004937), *Unique Developments in Non-Integer Bases*; [Glendinning & Sidorov 2001](https://doi.org/10.4310/mrl.2001.v8.n4.a12), *Unique Representations of Real Numbers in Non-Integer Bases*


### Word-Doubling Connected Components and Block Transition Rules

`PaperLib.NumberTheory.QExpansion.WordDoubleComponent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QExpansion/WordDoubleComponent.lean) · 29 public theorems · 2 definitions · 1,429 lines

Flags: 2 formalization caveats

Word-doubling structure of connected components `(q₀, q₀*)` of `(((m / 2 : ℕ) : ℝ) + 1, (m : ℝ) + 1] \ closure (univoqueBaseSet m)`, two-way block transition rules in `univoqueSeqSet m q₀*`, and the strictly increasing sequence `wordDoubleVBase w` of doubly univoque bases inside `(q₀, q₀*)` converging to `wordDoubleEndpoint w`.

**Main declarations**

- `univoqueSeqSet_wordDouble_right`, `univoqueSeqSet_wordDouble_left`: two-way word-doubling block transition rules in `univoqueSeqSet m q` when `alphaSeq m q = wordDoubleSeq w`.
- `wordDoubleEndpoint`, `wordDoubleVBase`: right endpoint in `univoqueBaseSet m \ {m + 1}` and approximating sequence in `doublyUnivoqueBaseSet m \ closure (univoqueBaseSet m)` generated by an admissible word `GoodWord w`.
- `Ioo_inter_doublyUnivoqueBaseSet_eq_range_wordDoubleVBase`, `disjoint_Ioo_wordDoubleEndpoint_closure`, `disjoint_Ioo_wordDoubleVBase_succ_doublyUnivoqueBaseSet`: component exhaustiveness of `wordDoubleVBase w` inside `(q₀, wordDoubleEndpoint w)`.
- `exists_goodWord_of_component`, `exists_goodWord_endpoint_of_component`: characterization of every connected component `(q₀, q₀*)` of `(((m / 2 : ℕ) : ℝ) + 1, (m : ℝ) + 1] \ closure (univoqueBaseSet m)`.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in QExpansion.WordDoubleComponent (Word-Doubling Connected Components and Block Transition Rules). (15 declarations; de Vries & Komornik 2009; Komornik & Loreti 1998; Glendinning & Sidorov 2001)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in QExpansion.WordDoubleComponent (Word-Doubling Connected Components and Block Transition Rules). (14 declarations; de Vries & Komornik 2009; Komornik & Loreti 1998; Glendinning & Sidorov 2001)

**Sources**: [Dajani & Kraaikamp 2002](https://doi.org/10.5948/upo9781614440277), *Ergodic Theory of Numbers*; [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [de Vries & Komornik 2009](https://doi.org/10.1016/j.aim.2008.12.008), *Unique expansions of real numbers*; [Komornik & Loreti 1998](https://doi.org/10.1080/00029890.1998.12004937), *Unique Developments in Non-Integer Bases*; [Glendinning & Sidorov 2001](https://doi.org/10.4310/mrl.2001.v8.n4.a12), *Unique Representations of Real Numbers in Non-Integer Bases*


