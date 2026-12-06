# Index Coding

Area `PaperLib.InformationTheory.IndexCoding` of DeepMind's PaperLib: 7 modules, 359 public theorems, 64 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 88 | Index Coding on Digraphs and Graphs: Bit Length, Clique-Cover Codes, and Rate |
| `CodingHypergraph` | 19 | VP Coding Hypergraphs and Edge-Cover Equivalence |
| `Generalized` | 77 | Generalized Index Coding, Clique-Cover Concatenation, Expanding Sequences, and Round Reduction |
| `Linear` | 32 | Linear Pliable and Very-Pliable Index Coding |
| `MAIS` | 21 | Maximum Acyclic Induced Subgraph Converse for Randomized Index Coding |
| `MinRank` | 50 | Directed Index-Coding Minrank, MAIS Lower Bound, and Linear Achievability |
| `Pliable` | 72 | Pliable and Very-Pliable Index Coding |

### Index Coding on Digraphs and Graphs: Bit Length, Clique-Cover Codes, and Rate

`PaperLib.InformationTheory.IndexCoding.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/IndexCoding/Basic.lean) · 88 public theorems · 10 definitions · 1,063 lines

Flags: 1 formalization caveat

This module develops the foundational theory of index coding over arbitrary finite alphabets on directed and undirected side-information graphs:

1. **Binary bit length** (`InformationTheory.bitLength`): ceiling base-`2` logarithm `Nat.clog 2 (Fintype.card α)` measuring broadcast length in bits, with exact evaluations on `Fin k → Bool`, zero characterization, monotonicity under injections, and subadditivity under cartesian products (`InformationTheory.bitLength_prod_le`).
2. **Side information and index encodings** (`Digraph.sideInfo`, `Digraph.IsIndexEncoding`): loopless out-neighborhood side information `D.loopless.outNeighborSet i`, receiver-decoding index encodings, confusion characterization `Digraph.isIndexEncoding_iff_forall_eq_of_eq_sideInfo`, equivalence and injective codomain transport, identity encodings, and tensor-product encodings `Digraph.IsIndexEncoding.prod`.
3. **Clique-cover index codes** (`Digraph.xorBoolFinset`, `Digraph.cliqueCoverEncoder`, `Digraph.IsCliqueCoverIndexCode`): bitwise XOR encodings over clique partitions of `D.toSimpleGraphStrict`, valid decoding and exact bit-length evaluation, and existence from `Digraph.IsCliqueCoverable` and `List` clique covers.
4. **Finite-block index coding cost and asymptotic rate** (`Digraph.blockIndexCodingCost`, `Digraph.indexCodingRate`): the finite-block optimum $\beta_t(D)$ over all alphabets of size $2^t$, canonical binary reduction `Digraph.blockIndexCodingCost_eq_sInf_fin_bool`, positive-index (and global) subadditivity, asymptotic rate $\beta(D) = \lim_{t \to \infty} \beta_t(D)/t$ via `Subadditive.tendsto_div_of_pos`, and the MAIS--clique-cover sandwich $\mathrm{MAIS}(D) \le \beta(D) \le \mathrm{CC}(D)$.
5. **Undirected wrappers and non-vacuity / boundary witnesses**: `SimpleGraph.blockIndexCodingCost`, `SimpleGraph.indexCodingRate`, the classical sandwich $\alpha(G) \le \beta(G) \le \overline{\chi}(G)$ (`SimpleGraph.indepNum_le_indexCodingRate`, `SimpleGraph.indexCodingRate_le_cliqueCoverNumber`, `SimpleGraph.IsCliqueCoverable.exists_cliqueCoverIndexCode`), and exact witnesses on `K₂`, empty digraphs, and self-looped digraphs.

**Main declarations**

- `InformationTheory.bitLength`, `InformationTheory.bitLength_fin_fun_bool`, `InformationTheory.bitLength_eq_zero_iff`, `InformationTheory.bitLength_le_of_injective`, `InformationTheory.bitLength_prod_le`
- `Digraph.sideInfo`, `Digraph.notMem_sideInfo_self`, `Digraph.sideInfo_eq_outNeighborSet_of_isLoopless`, `Digraph.Iso.sideInfo`
- `Digraph.IsIndexEncoding`, `Digraph.isIndexEncoding_iff_forall_eq_of_eq_sideInfo`, `Digraph.isIndexEncoding_id`, `Digraph.IsIndexEncoding.prod`, `Digraph.Iso.isIndexEncoding_comp_iff`
- `Digraph.xorBoolFinset`, `Digraph.cliqueCoverEncoder`, `Digraph.IsCliqueCoverIndexCode`, `Digraph.IsCliqueCoverIndexCode.isIndexEncoding`, `Digraph.IsCliqueCoverIndexCode.bitLength_eq`, `Digraph.isCliqueCoverable_toSimpleGraphStrict_exists_cliqueCoverIndexCode`, `Digraph.IsCliqueCoverable.exists_cliqueCoverIndexCode`, `Digraph.exists_cliqueCoverIndexCode_of_list`
- `Digraph.blockIndexCodingCost`, `Digraph.blockIndexCodingCost_eq_sInf_fin_bool`, `Digraph.blockIndexCodingCost_le_mul`, `Digraph.blockIndexCodingCost_posSubadditive`, `Digraph.t_mul_card_le_blockIndexCodingCost_of_isAcyclic`
- `Digraph.indexCodingRate`, `Digraph.tendsto_blockIndexCodingCost_div_indexCodingRate`, `Digraph.indexCodingRate_le_blockIndexCodingCost_one`, `Digraph.card_le_indexCodingRate_of_isAcyclic`, `Digraph.mais_le_indexCodingRate`, `Digraph.indexCodingRate_le_of_isCliqueCoverable_toSimpleGraphStrict`, `Digraph.indexCodingRate_le_cliqueCoverNumber`
- `SimpleGraph.blockIndexCodingCost`, `SimpleGraph.indexCodingRate`, `SimpleGraph.indepNum_le_indexCodingRate`, `SimpleGraph.indexCodingRate_le_cliqueCoverNumber`, `SimpleGraph.IsCliqueCoverable.exists_cliqueCoverIndexCode`
- `SimpleGraph.indexCodingRate_top_fin_two`, `Digraph.indexCodingRate_bot_fin_two`, `Digraph.sideInfo_top_unit_and_indexCodingRate`

**Literature-linked results**

- *theorem, exact match* — Sandwich inequalities MAIS(D) ≤ β(D) ≤ χ̄(D) (and α(G) ≤ β(G) ≤ χ̄(G) for undirected graphs), with exact equality β(D) = |V| on acyclic digraphs. (6 declarations; Alon, Hassidim, Lubetzky et al. 2008; Arbabjolfaei, Bandemer, Kim et al. 2013; Jafar 2013)

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Alon, Hassidim, Lubetzky et al. 2008](https://doi.org/10.1109/focs.2008.41), *Broadcasting with Side Information*; [El Rouayheb, Sprintson & Georghiades 2010](https://doi.org/10.1109/tit.2010.2048502), *On the Index Coding Problem and Its Relation to Network Coding and Matroid Theory*; [Arbabjolfaei, Bandemer, Kim et al. 2013](https://doi.org/10.1109/isit.2013.6620369), *On the capacity region for index coding*; [Jafar 2013](https://doi.org/10.1109/tit.2013.2285151), *Topological Interference Management Through Index Coding*


### VP Coding Hypergraphs and Edge-Cover Equivalence

`PaperLib.InformationTheory.IndexCoding.CodingHypergraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/IndexCoding/CodingHypergraph.lean) · 19 public theorems · 1 definitions · 354 lines

This module constructs the **coding hypergraph** `InformationTheory.vpCodingHypergraph U α` associated to a receiver collection `U` over an alphabet `α`, whose vertices are all message realizations `Fin m → α` and whose hyperedges are the inclusion-maximal VP-valid fibers (`Maximal (IsVPValidFiber U)`), and establishes its equivalence with minimum broadcast sizes and VP coding rates:

1. **Coding hypergraph construction and Sperner property** (`InformationTheory.vpCodingHypergraph`, `InformationTheory.isVPValidFiber_singleton`, `InformationTheory.exists_mem_vpCodingHypergraph_edgeSet_superset`, `InformationTheory.isAntichain_vpCodingHypergraph_edgeSet`, `InformationTheory.vpCodingHypergraph_isEdgeCover_edgeSet`, `InformationTheory.vpCodingHypergraph_edgeCoverNum_lt_top`): absence of isolated vertices, finiteness of the edge-cover number, and the antichain (Sperner) property of maximal valid fibers.
2. **Covering-number equivalence for VP codes** (`InformationTheory.vpMinSize_le_iff_edgeCoverNum_le`, `InformationTheory.coe_vpMinSize_eq_edgeCoverNum`, `InformationTheory.vpRate_eq_toNat_edgeCoverNum`): conversion of finite edge covers and ordered hyperedge lists (assigning each realization to the first covering hyperedge) into VP encodings, extension of VP encoding fibers to hyperedges, and the exact identity `(vpMinSize U k : ℕ∞) = (vpCodingHypergraph U (Fin k)).edgeCoverNum` and corresponding rate formula.
3. **Non-vacuity and boundary witnesses** (`InformationTheory.vpCodingHypergraph_empty_edgeCoverNum`, `InformationTheory.vpCodingHypergraph_singletonReceivers_two_edgeCoverNum`): exact evaluations for the empty receiver set (`edgeCoverNum = 1`) and `singletonReceivers 2` over `Fin 2` (`edgeCoverNum = 2`).

**Main declarations**

- `InformationTheory.vpCodingHypergraph`, `InformationTheory.vpCodingHypergraph_def`, `InformationTheory.vpCodingHypergraph_vertexSet`, `InformationTheory.vpCodingHypergraph_edgeSet`, `InformationTheory.mem_vpCodingHypergraph_edgeSet_iff`, `InformationTheory.isVPValidFiber_of_mem_vpCodingHypergraph_edgeSet`, `InformationTheory.isAntichain_vpCodingHypergraph_edgeSet`
- `InformationTheory.isVPValidFiber_singleton`, `InformationTheory.exists_mem_vpCodingHypergraph_edgeSet_superset`, `InformationTheory.sUnion_edgeSet_vpCodingHypergraph`, `InformationTheory.vpCodingHypergraph_isEdgeCover_edgeSet`, `InformationTheory.vpCodingHypergraph_edgeCoverNum_lt_top`
- `InformationTheory.isVPEncoding_of_vpCodingHypergraph_listCover`, `InformationTheory.exists_isVPEncoding_of_vpCodingHypergraph_isEdgeCover`, `InformationTheory.IsVPEncoding.exists_vpCodingHypergraph_isEdgeCover`, `InformationTheory.vpMinSize_le_iff_edgeCoverNum_le`, `InformationTheory.coe_vpMinSize_eq_edgeCoverNum`, `InformationTheory.vpRate_eq_toNat_edgeCoverNum`
- `InformationTheory.vpCodingHypergraph_empty_edgeCoverNum`, `InformationTheory.vpCodingHypergraph_singletonReceivers_two_edgeCoverNum`

**Literature-linked results**

- *theorem, close match* — Exact equivalence between minimum VP index-code broadcast size/rate and the edge-cover number of the VP coding hypergraph. (5 declarations; Arbabjolfaei, Bandemer, Kim et al. 2013; Stanley 1997)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Arbabjolfaei, Bandemer, Kim et al. 2013](https://doi.org/10.1109/isit.2013.6620369), *On the capacity region for index coding*


### Generalized Index Coding, Clique-Cover Concatenation, Expanding Sequences, and Round Reduction

`PaperLib.InformationTheory.IndexCoding.Generalized` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/IndexCoding/Generalized.lean) · 77 public theorems · 15 definitions · 1,037 lines

Flags: 2 formalization caveats

This module develops the generalized index coding model with $n$ symbols and $m$ receivers, generalized clique-cover XOR codes and list concatenation, the Blasiak–Kleinberg–Lubetzky expanding-sequence lower bound ($\mathrm{MES}(H) \le \beta(H)$), the literal-source erratum witness on non-distinct requests, and the active-symbol digraph reduction for multi-round coding:

1. **Generalized instances and encodings** (`InformationTheory.GenIndexCoding`, `InformationTheory.GenIndexCoding.IsLoopless`, `InformationTheory.GenIndexCoding.HasFullDemand`, `InformationTheory.GenIndexCoding.IsIndexEncoding`): confusion characterization, identity codes, equivalence/injective transport, and tensor-product encodings.
2. **Generalized clique covers and concatenation** (`InformationTheory.GenIndexCoding.IsGenCliqueCoverOn`, `InformationTheory.GenIndexCoding.IsGenCliqueCover`, `InformationTheory.GenIndexCoding.genCliqueCoverEncoder`, `InformationTheory.GenIndexCoding.IsGenCliqueCoverIndexCode`): partial covers on receiver subsets, concatenation via `List.append` and `List.flatten`, singleton covers, and valid binary decoding of bit length `C.length`.
3. **Generalized finite-block cost and asymptotic rate** (`InformationTheory.GenIndexCoding.genBlockIndexCodingCost`, `InformationTheory.GenIndexCoding.genIndexCodingRate`): canonical binary reduction, linear upper bound `β_t(H) ≤ t * n`, global and positive-index subadditivity, Fekete convergence $\beta(H) = \lim_{t \to \infty} \beta_t(H) / t \le \beta_1(H) \le |C|$.
4. **Expanding sequences and BKL lower bound** (`InformationTheory.GenIndexCoding.IsExpandingSeq`, `InformationTheory.GenIndexCoding.mes`, `InformationTheory.GenIndexCoding.mes_le_genIndexCodingRate`, `InformationTheory.GenIndexCoding.IsNaiveExpandingSeq`): repaired Blasiak–Kleinberg–Lubetzky expanding-sequence definition (requiring both $r(s(b)) \neq r(s(a))$ and $r(s(b)) \notin N(s(a))$ for $a < b$), standard Lean axioms forward-induction proof of $\mathrm{MES}(H) \le \beta(H)$ under looplessness, and the explicit $(n, m) = (1, 2)$ erratum separation witness against the naive literal phrasing.
5. **Standard-to-generalized bridge and active-symbol round reduction** (`InformationTheory.GenIndexCoding.ofDigraph`, `InformationTheory.GenIndexCoding.activeDigraph`): lossless embedding of standard digraph instances, looplessness inheritance, reverse-topological extraction of expanding sequences from acyclic induced subdigraphs of `activeDigraph`, and projection of strict clique covers onto partial generalized clique covers.

**Main declarations**

- `InformationTheory.GenIndexCoding`, `InformationTheory.GenIndexCoding.IsLoopless`, `InformationTheory.GenIndexCoding.HasFullDemand`, `InformationTheory.GenIndexCoding.IsIndexEncoding`, `InformationTheory.GenIndexCoding.isIndexEncoding_iff_forall_eq_of_eq_sideInfo`, `InformationTheory.GenIndexCoding.IsIndexEncoding.prod`
- `InformationTheory.GenIndexCoding.IsGenCliqueCoverOn`, `InformationTheory.GenIndexCoding.IsGenCliqueCoverOn.append`, `InformationTheory.GenIndexCoding.IsGenCliqueCover`, `InformationTheory.GenIndexCoding.genCliqueCoverEncoder`, `InformationTheory.GenIndexCoding.IsGenCliqueCoverIndexCode`, `InformationTheory.GenIndexCoding.IsGenCliqueCoverIndexCode.isIndexEncoding`, `InformationTheory.GenIndexCoding.IsGenCliqueCoverIndexCode.bitLength_eq`
- `InformationTheory.GenIndexCoding.genBlockIndexCodingCost`, `InformationTheory.GenIndexCoding.genIndexCodingRate`, `InformationTheory.GenIndexCoding.tendsto_genBlockIndexCodingCost_div_genIndexCodingRate`, `InformationTheory.GenIndexCoding.IsGenCliqueCover.genIndexCodingRate_le`
- `InformationTheory.GenIndexCoding.IsExpandingSeq`, `InformationTheory.GenIndexCoding.mes`, `InformationTheory.GenIndexCoding.IsExpandingSeq.card_le_genIndexCodingRate`, `InformationTheory.GenIndexCoding.mes_le_genIndexCodingRate`, `InformationTheory.GenIndexCoding.IsNaiveExpandingSeq`, `InformationTheory.GenIndexCoding.exists_genIndexCoding_isNaiveExpandingSeq_gt_rate`, `InformationTheory.GenIndexCoding.exists_not_isLoopless_mes_gt_genIndexCodingRate`
- `InformationTheory.GenIndexCoding.ofDigraph`, `InformationTheory.GenIndexCoding.genIndexCodingRate_ofDigraph`, `InformationTheory.GenIndexCoding.activeDigraph`, `InformationTheory.GenIndexCoding.isLoopless_activeDigraph`, `InformationTheory.GenIndexCoding.activeDigraph_isAcyclic_induce_isExpandingSeq`, `InformationTheory.GenIndexCoding.isCliqueCoverable_activeDigraph_exists_isGenCliqueCoverOn`

**Literature-linked results**

- *theorem, close match* — Expanding-sequence lower bound MES(H) ≤ β(H), reduction from classical digraph index coding, and acyclic active-digraph bound. (4 declarations; Alon, Hassidim, Lubetzky et al. 2008; Arbabjolfaei, Bandemer, Kim et al. 2013)

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Alon, Hassidim, Lubetzky et al. 2008](https://doi.org/10.1109/focs.2008.41), *Broadcasting with Side Information*; [Arbabjolfaei, Bandemer, Kim et al. 2013](https://doi.org/10.1109/isit.2013.6620369), *On the capacity region for index coding*; [El Rouayheb, Sprintson & Georghiades 2010](https://doi.org/10.1109/tit.2010.2048502), *On the Index Coding Problem and Its Relation to Network Coding and Matroid Theory*


### Linear Pliable and Very-Pliable Index Coding

`PaperLib.InformationTheory.IndexCoding.Linear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/IndexCoding/Linear.lean) · 32 public theorems · 11 definitions · 658 lines

Flags: 6 formalization caveats

This module develops the theory of additive and linear pliable / very-pliable (VP) index coding and proves that linear VP index codes achieve no rate advantage over linear pliable index codes:

1. **Additive and linear VP-to-pliable equivalence** (`InformationTheory.isVPEncoding_addMonoidHom_iff_isPliableEncoding`, `InformationTheory.isVPEncoding_linearMap_iff_isPliableEncoding`, `InformationTheory.isVPEncoding_mulVec_iff_isPliableEncoding`): for every additive group homomorphism `(Fin m → α) →+ β` (in particular every linear map and every matrix multiplication map `x ↦ E *ᵥ x` over a ring), VP validity coincides with pliable validity by reducing arbitrary pairs `(x, y)` to the difference `x - y`.
2. **Constraint row-span and explicit linear pliable decoders** (`InformationTheory.receiverConstraintSpan`, `InformationTheory.euclideanDual_receiverConstraintSpan_iff`, `InformationTheory.exists_linear_decoder_tfae`, `InformationTheory.exists_linear_decoder_of_isVPEncoding_mulVec`): over any field `F`, receiver `H` recovers coordinate `i` from `E *ᵥ x` and `x|_H` if and only if `Pi.single i 1` lies in the span of the rows of `E` and `{Pi.single j 1 | j ∈ H}`, if and only if an explicit `F`-linear decoder recovers `x i`.
3. **Linear broadcast dimensions and rates over finite fields** (`InformationTheory.linearVPMinDim`, `InformationTheory.linearPliableMinDim`, `InformationTheory.linearVPMinDim_eq_linearPliableMinDim`, `InformationTheory.linearFieldVPMinDim`, `InformationTheory.linearFieldPliableMinDim`, `InformationTheory.linearFieldVPRate`, `InformationTheory.linearFieldPliableRate`, `InformationTheory.linearFieldVPOptRate`, `InformationTheory.linearFieldPliableOptRate`, `InformationTheory.linearFieldVPAsympRate`, `InformationTheory.linearFieldPliableAsympRate`): equivalence `α_q^linear = β_q^linear` for all prime powers `q`, `α_*^linear = β_*^linear`, `α_∞^linear = β_∞^linear`, comparisons against nonlinear VP/pliable rates, and exact computations on `singletonReceivers 2` and `singletonReceivers m` (`m ≥ 3`).

**Main declarations**

- `InformationTheory.isVPEncoding_addMonoidHom_iff_isPliableEncoding`, `InformationTheory.isVPEncoding_linearMap_iff_isPliableEncoding`, `InformationTheory.isVPEncoding_mulVec_iff_isPliableEncoding`
- `InformationTheory.receiverConstraintSpan`, `InformationTheory.receiverConstraintSpan_def`, `InformationTheory.row_mem_receiverConstraintSpan`, `InformationTheory.single_mem_receiverConstraintSpan`, `InformationTheory.euclideanDual_receiverConstraintSpan_iff`, `InformationTheory.exists_linear_decoder_tfae`, `InformationTheory.exists_linear_decoder_of_isVPEncoding_mulVec`
- `InformationTheory.linearVPMinDim`, `InformationTheory.linearVPMinDim_def`, `InformationTheory.linearPliableMinDim`, `InformationTheory.linearPliableMinDim_def`, `InformationTheory.linearVPMinDim_eq_linearPliableMinDim`, `InformationTheory.linearVPMinDim_eq_of_ringEquiv`, `InformationTheory.linearVPMinDim_le_of_isProperReceiverSet`
- `InformationTheory.linearFieldVPMinDim`, `InformationTheory.linearFieldPliableMinDim`, `InformationTheory.linearFieldVPMinDim_eq_linearVPMinDim`, `InformationTheory.linearFieldVPRate`, `InformationTheory.linearFieldPliableRate`, `InformationTheory.linearFieldVPOptRate`, `InformationTheory.linearFieldPliableOptRate`, `InformationTheory.linearFieldVPAsympRate`, `InformationTheory.linearFieldPliableAsympRate`, `InformationTheory.linearFieldVPRate_eq_linearFieldPliableRate`, `InformationTheory.linearFieldVPOptRate_eq_linearFieldPliableOptRate`, `InformationTheory.linearFieldVPAsympRate_eq_linearFieldPliableAsympRate`, `InformationTheory.vpRate_le_linearFieldVPRate`, `InformationTheory.pliableRate_le_linearFieldPliableRate`, `InformationTheory.linearFieldVPRate_singletonReceivers_two`, `InformationTheory.linearFieldVPRate_singletonReceivers_eq`

**Literature-linked results**

- *theorem, close match* — Dual-span characterization of linear decodability and equality of linear VP and linear pliable index coding dimensions and rates. (5 declarations; El Rouayheb, Sprintson & Georghiades 2010; Huffman & Pless 2003)

**Sources**: [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [El Rouayheb, Sprintson & Georghiades 2010](https://doi.org/10.1109/tit.2010.2048502), *On the Index Coding Problem and Its Relation to Network Coding and Matroid Theory*; [Alon, Hassidim, Lubetzky et al. 2008](https://doi.org/10.1109/focs.2008.41), *Broadcasting with Side Information*


### Maximum Acyclic Induced Subgraph Converse for Randomized Index Coding

`PaperLib.InformationTheory.IndexCoding.MAIS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/IndexCoding/MAIS.lean) · 21 public theorems · 7 definitions · 777 lines

This module formalizes the randomized $\delta$-error Maximum Acyclic Induced Subgraph (MAIS) converse lower bound for binary index coding (Bar-Yossef--Birk--Jayram--Kol 2011, Theorem 3): for any finite directed side-information graph $D$ on vertex set $V$, any error tolerance $\delta \in [0, 1/2]$, and any $\delta$-error randomized binary index code for $D$ with message alphabet $\mathcal{M}$ and shared randomness $R$, $$\log_2 |\mathcal{M}| \ge H_2(M) \ge H_2(M \mid R) \ge \mathrm{MAIS}(D) \cdot (1 - h_2(\delta)),$$ together with the bit-length corollary for binary strings of length $\ell$ and the zero-error deterministic specializations.

**Main declarations**

- `Digraph.RandomIndexCode`, `Digraph.RandomIndexCode.sourceRandPMF`, `Digraph.RandomIndexCode.sourceRandPMF_def`, `Digraph.RandomIndexCode.sourceRandPMF_apply`
- `Digraph.RandomIndexCode.userErrorProb`, `Digraph.RandomIndexCode.userErrorProb_def`, `Digraph.RandomIndexCode.userErrorProb_eq_sum`, `Digraph.RandomIndexCode.userErrorProb_nonneg`, `Digraph.RandomIndexCode.userErrorProb_le_one`, `Digraph.RandomIndexCode.userErrorProb_eq_measureReal`
- `Digraph.RandomIndexCode.IsDeltaError`, `Digraph.RandomIndexCode.isDeltaError_def`, `Digraph.RandomIndexCode.isDeltaError_iff`
- `Digraph.RandomIndexCode.ofIsIndexEncoding`, `Digraph.RandomIndexCode.ofIsIndexEncoding_def`, `Digraph.RandomIndexCode.ofIsIndexEncoding_enc`, `Digraph.RandomIndexCode.isDeltaError_zero_ofIsIndexEncoding`
- `Digraph.card_mul_one_sub_binEntropy_le_condEntropyRVBase`
- `Digraph.mais_mul_one_sub_binEntropy_le_condEntropyRVBase`, `Digraph.mais_mul_one_sub_binEntropy_le_shannonEntropyRVBase`, `Digraph.mais_mul_one_sub_binEntropy_le_logb_card`, `Digraph.mais_mul_one_sub_binEntropy_le_length`
- `Digraph.mais_le_logb_card_of_isIndexEncoding`, `Digraph.mais_le_bitLength_of_isIndexEncoding`
- `Digraph.exists_fin_three_zero_error_mais_attained`, `Digraph.exists_fin_two_quarter_error_mais_pos`

**Literature-linked results**

- *theorem, close match* — Fano-based randomized δ-error MAIS converse MAIS(D)·(1 − h₂(δ)) ≤ length and zero-error specialization. (4 declarations; Alon, Hassidim, Lubetzky et al. 2008; Arbabjolfaei, Bandemer, Kim et al. 2013; Cover & Thomas 2006)

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Alon, Hassidim, Lubetzky et al. 2008](https://doi.org/10.1109/focs.2008.41), *Broadcasting with Side Information*; [Arbabjolfaei, Bandemer, Kim et al. 2013](https://doi.org/10.1109/isit.2013.6620369), *On the capacity region for index coding*


### Directed Index-Coding Minrank, MAIS Lower Bound, and Linear Achievability

`PaperLib.InformationTheory.IndexCoding.MinRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/IndexCoding/MinRank.lean) · 50 public theorems · 6 definitions · 603 lines

Flags: 2 formalization caveats

This module develops the linear-algebraic minrank theory of index coding over arbitrary fields on directed side-information graphs (Haemers 1979; Bar-Yossef--Birk--Jayram--Kol 2011; Alon--Lubetzky--Stav--Weinstein--Hassidim 2020), together with the coded-side-information linear-demand minrank:

1. **Side-information digraph constructor** (`Digraph.ofSideInfo`): constructs a digraph from a per-receiver side-information map `side : V → Set V`, with exact evaluation `(Digraph.ofSideInfo side).sideInfo i = side i \ {i}` and round-trip identity with `Digraph.loopless`.
2. **Fitting matrices** (`Digraph.FitsMatrix`): a matrix `A : Matrix V V F` fits a digraph `D` if every diagonal entry `A i i` is nonzero and every off-diagonal entry `A i j` vanishes whenever `¬ D.Adj i j`. We establish identity fitting, loopless invariance, monotonicity under spanning subdigraph inclusion, induced-subdigraph restriction, and isomorphism reindexing invariance.
3. **Minrank** (`Digraph.minRank`): the minimum rank over `F` among all matrices fitting `D`, with witness attainment, rank upper bound, lower-bound characterization, cardinality upper bound, antitonicity, loopless invariance, induced-subdigraph monotonicity, isomorphism invariance, and exact values on empty (`⊥`) and complete (`⊤`) digraphs.
4. **MAIS lower bound** (`Digraph.mais_le_minRank`): for every finite digraph `D` and field `F`, the maximum acyclic induced subgraph size satisfies `D.mais ≤ D.minRank F`, proved by ordering an acyclic induced vertex subset into an upper-triangular nonsingular principal submatrix.
5. **Scalar linear index coding achievability** (`Digraph.exists_linear_isIndexEncoding_minRank`): for every finite digraph `D` and field `F`, there exists a linear encoding matrix `E : Matrix (Fin (D.minRank F)) V F` such that `fun x ↦ E *ᵥ x` is a valid index encoding for `D`.
6. **Linear-demand minrank** (`InformationTheory.linearDemandMatrix`, `InformationTheory.linearDemandMinRank`): the minimum rank of `V + diag(λ) V'` over choices of scalar multipliers `λ : Fin K → F`, with attainment, characterization, and `min K N` upper bound.
7. **Concrete witnesses**: exact evaluations on the directed `3`-cycle `0 → 1 → 2 → 0` (`mais = 2` and `minRank F = 2` over any field `F`, specialized to `ZMod 2`), together with `(⊥ : Digraph (Fin 3)).minRank (ZMod 2) = 3` and `(⊤ : Digraph (Fin 3)).minRank (ZMod 2) = 1`.

**Main declarations**

- `Digraph.ofSideInfo`, `Digraph.ofSideInfo_def`, `Digraph.ofSideInfo_adj`, `Digraph.sideInfo_ofSideInfo`, `Digraph.ofSideInfo_sideInfo`
- `Digraph.FitsMatrix`, `Digraph.fitsMatrix_def`, `Digraph.fitsMatrix_iff`, `Digraph.fitsMatrix_one`, `Digraph.fitsMatrix_loopless_iff`, `Digraph.FitsMatrix.mono`, `Digraph.Iso.fitsMatrix_reindex_iff`
- `Digraph.minRank`, `Digraph.minRank_def`, `Digraph.exists_fitsMatrix_rank_eq_minRank`, `Digraph.minRank_le_rank`, `Digraph.le_minRank_iff`, `Digraph.minRank_le_card`, `Digraph.minRank_anti`, `Digraph.minRank_loopless`, `Digraph.minRank_bot`, `Digraph.minRank_top`, `Digraph.Iso.minRank_eq`
- `Digraph.card_le_rank_of_isAcyclic_induce`, `Digraph.mais_le_minRank`
- `Digraph.isIndexEncoding_mulVec_of_fitsMatrix_eq_mul`, `Digraph.exists_linear_isIndexEncoding_minRank`
- `InformationTheory.linearDemandMatrix`, `InformationTheory.linearDemandMatrix_def`, `InformationTheory.linearDemandMatrix_apply`, `InformationTheory.linearDemandMinRank`, `InformationTheory.linearDemandMinRank_def`, `InformationTheory.exists_eq_linearDemandMinRank`, `InformationTheory.linearDemandMinRank_le_rank`, `InformationTheory.le_linearDemandMinRank_iff`, `InformationTheory.linearDemandMinRank_le_min`
- `Digraph.directedCycle3`, `Digraph.directedCycle3_mais`, `Digraph.directedCycle3_minRank`, `Digraph.directedCycle3_minRank_zmod_two`, `Digraph.minRank_bot_fin_three_zmod_two`, `Digraph.minRank_top_fin_three_zmod_two`

**Literature-linked results**

- *theorem, exact match* — Acyclic-submatrix rank lower bound MAIS(D) ≤ minrk_F(D), linear index-code achievability at rank minrk_F(D), and exact minrank of the directed 3-cycle. (5 declarations; Haemers 1979; Alon, Hassidim, Lubetzky et al. 2008; El Rouayheb, Sprintson & Georghiades 2010)

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*; [Haemers 1979](https://doi.org/10.1109/tit.1979.1056027), *On Some Problems of Lovász Concerning the Shannon Capacity of a Graph*; [Alon, Hassidim, Lubetzky et al. 2008](https://doi.org/10.1109/focs.2008.41), *Broadcasting with Side Information*; [El Rouayheb, Sprintson & Georghiades 2010](https://doi.org/10.1109/tit.2010.2048502), *On the Index Coding Problem and Its Relation to Network Coding and Matroid Theory*


### Pliable and Very-Pliable Index Coding

`PaperLib.InformationTheory.IndexCoding.Pliable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/IndexCoding/Pliable.lean) · 72 public theorems · 14 definitions · 1,187 lines

Flags: 4 formalization caveats

This module develops the general theory of pliable and very-pliable (VP) index coding over arbitrary finite alphabets:

1. **Problem instances and encodings** (`InformationTheory.IsProperReceiverSet`, `InformationTheory.IsVPEncoding`, `InformationTheory.IsPliableEncoding`, `InformationTheory.toGenIndexCoding`, `InformationTheory.IsPliableEncoding.pi`): proper receiver sets $H \subsetneq [m]$, VP encodings whose decoded coordinate may vary with the broadcast and side information, pliable encodings with fixed per-receiver target coordinates, transport along alphabet/codomain equivalences and injective post-compositions, equivalence to loopless `GenIndexCoding` instances, and parallel product encodings for pliable codes.
2. **Valid fibers and confusion characterization** (`InformationTheory.IsVPValidFiber`, `InformationTheory.isVPEncoding_iff_forall_isVPValidFiber`, `InformationTheory.isPliableEncoding_iff_forall_eq_of_eq_sideInfo`, `InformationTheory.card_le_pow_sub_one_of_isVPValidFiber`): fiber-validity characterization of VP encodings and the counting bound $|S| \le |\Sigma|^{m-1}$ for every VP-valid fiber $S$.
3. **Minimum broadcast size, rates, and optimal/asymptotic limits** (`InformationTheory.vpMinSize`, `InformationTheory.pliableMinSize`, `InformationTheory.vpRate`, `InformationTheory.pliableRate`, `InformationTheory.vpOptRate`, `InformationTheory.pliableOptRate`, `InformationTheory.vpAsympRate`, `InformationTheory.pliableAsympRate`): finite-alphabet minimum codeword counts, logarithmic rates $\alpha_k, \beta_k$, infimal rates $\alpha_*, \beta_*$, asymptotic $\liminf$ rates $\alpha_\infty, \beta_\infty$, and comparison inequalities.
4. **General lower bounds, asymptotic equality $\beta_* = \beta_\infty$, and singleton witnesses** (`InformationTheory.le_vpMinSize_of_nonempty`, `InformationTheory.one_le_vpRate`, `InformationTheory.tendsto_pliableRate_pliableOptRate`, `InformationTheory.pliableOptRate_eq_pliableAsympRate`, `InformationTheory.vpRate_pow_eq_one_of_pliableRate_eq_one`, `InformationTheory.singletonReceivers`): the general lower bound $\alpha_k \ge 1$, power amplification of rate-$1$ pliable codes to VP codes, convergence $\beta_k \to \beta_* = \beta_\infty$, exact rate $2$ for singleton receiver sets with $m \ge 3$, and concrete non-vacuity witnesses at $(m, k) = (3, 2)$ and $(m, k) = (2, 2)$.

**Main declarations**

- `InformationTheory.IsProperReceiverSet`, `InformationTheory.IsVPEncoding`, `InformationTheory.IsPliableEncoding`, `InformationTheory.IsPliableEncoding.isVPEncoding`, `InformationTheory.isPliableEncoding_iff_exists_const_idx_isVPEncoding`, `InformationTheory.toGenIndexCoding`, `InformationTheory.isPliableEncoding_iff_exists_genIndexCoding`, `InformationTheory.IsPliableEncoding.pi`
- `InformationTheory.IsVPValidFiber`, `InformationTheory.isVPEncoding_iff_forall_isVPValidFiber`, `InformationTheory.isPliableEncoding_iff_forall_eq_of_eq_sideInfo`, `InformationTheory.card_le_pow_sub_one_of_isVPValidFiber`
- `InformationTheory.vpMinSize`, `InformationTheory.pliableMinSize`, `InformationTheory.vpRate`, `InformationTheory.pliableRate`, `InformationTheory.vpOptRate`, `InformationTheory.pliableOptRate`, `InformationTheory.vpAsympRate`, `InformationTheory.pliableAsympRate`
- `InformationTheory.le_vpMinSize_of_nonempty`, `InformationTheory.one_le_vpRate`, `InformationTheory.pliableMinSize_mono`, `InformationTheory.pliableMinSize_pow_le`, `InformationTheory.tendsto_pliableRate_pliableOptRate`, `InformationTheory.pliableOptRate_eq_pliableAsympRate`, `InformationTheory.vpRate_pow_eq_one_of_pliableRate_eq_one`, `InformationTheory.singletonReceivers`, `InformationTheory.pliableMinSize_singletonReceivers_eq`, `InformationTheory.pliableRate_singletonReceivers_eq`, `InformationTheory.pliableOptRate_singletonReceivers_eq`, `InformationTheory.pliableAsympRate_singletonReceivers_eq`, `InformationTheory.pliableRate_and_vpRate_singletonReceivers_three`, `InformationTheory.vpMinSize_and_pliableMinSize_singletonReceivers_two`

**Literature-linked results**

- *theorem, close match* — Submultiplicativity of pliable minimum broadcast size under alphabet powers and equality between optimal and asymptotic pliable index-coding rates. (4 declarations; Arbabjolfaei, Bandemer, Kim et al. 2013; Cover & Thomas 2006)

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Arbabjolfaei, Bandemer, Kim et al. 2013](https://doi.org/10.1109/isit.2013.6620369), *On the capacity region for index coding*; [Alon, Hassidim, Lubetzky et al. 2008](https://doi.org/10.1109/focs.2008.41), *Broadcasting with Side Information*


