# Network Information

Area `PaperLib.InformationTheory.NetworkInformation` of DeepMind's PaperLib: 13 modules, 442 public theorems, 132 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AcyclicNetwork` | 39 | Finite Acyclic Capacitated Networks, Cuts, Local Encoding Schemes, and Cut-Set Bounds |
| `CodedCaching/Basic` | 32 | Coded Caching Networks, Rate Metrics, and Entropic Cut-Set Bounds |
| `CodedCaching/ContinuousRate` | 22 | Continuous-Parameter Maddah-Ali--Niesen Coded Caching Rate |
| `CodedCaching/Defs` | 22 | Coded Caching Foundations: Subfile Partitions, General Row Position, and Zero-Forcing Precoders |
| `CodedCaching/MaddahAliNiesen` | 43 | Maddah-Ali--Niesen Coded Caching Scheme and Redundant-Demand Cancellation |
| `CodedCaching/MultiAntennaPDA` | 53 | Multi-Antenna Placement Delivery Arrays |
| `CodedCaching/PDA` | 38 | Placement Delivery Arrays and Centralized Coded Caching |
| `DistributedComputing/Basic` | 70 | MapReduce Coded Distributed Computing: Binary Words, Schemes, Task Evaluation, and Loads |
| `DistributedComputing/CutSetBound` | 32 | Information-Theoretic Cut-Set Lower Bound and Super-Node Reduction for MapReduce |
| `LinearNetworkCoding` | 3 | Linear Network Coding Multicast Max-Flow Min-Cut Theorem |
| `MulticastCoding` | 31 | Max-Flow Min-Cut, Linear Network Coding, Butterfly Gap, and Slepian–Wolf Coding |
| `RandomLinearMulticast` | 18 | Linear Network Coding, Transfer Determinants, RLNC Multicast Capacity, and the Butterfly Network |
| `SlepianWolfMac` | 39 | Slepian-Wolf Distributed Source Coding and 2-User Multiple-Access Channels |

### Finite Acyclic Capacitated Networks, Cuts, Local Encoding Schemes, and Cut-Set Bounds

`PaperLib.InformationTheory.NetworkInformation.AcyclicNetwork` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/NetworkInformation/AcyclicNetwork.lean) · 39 public theorems · 12 definitions · 716 lines

Flags: 1 formalization caveat

This module develops finite acyclic capacitated directed networks (`IsAcyclicCapacity`), ancestor topological depth (`ancestorDepth`), directed edge cuts (`IsDirectedEdgeCut`, `edgeCutCapacity`, `minEdgeCut`, `multicastMinCut`), vertex-partition cut duality, unit-wire bundle Menger path packing (`UnitCapHom`, `le_minEdgeCut_iff_exists_unitCapPaths`), deterministic/nonlinear local network coding schemes (`LocalEncodingScheme`, `evalEdgeMsg`, `receivedAt`, `DecodesAt`, `IsMulticastScheme`), conditional Shannon entropy characterization of decodability, and the information-theoretic cut-set upper bound.

**Main definitions**

- `PaperLib.InformationTheory.IsAcyclicCapacity`, `PaperLib.InformationTheory.ancestorDepth`: acyclicity of non-negative integer edge capacities and strict ancestor topological ranking.
- `PaperLib.InformationTheory.IsDirectedEdgeCut`, `PaperLib.InformationTheory.edgeCutCapacity`, `PaperLib.InformationTheory.minEdgeCut`, `PaperLib.InformationTheory.multicastMinCut`: directed edge cuts and single-sink / multicast minimum-cut capacities.
- `PaperLib.InformationTheory.UnitCapHom`: unit-wire quiver expansion of an integer capacity assignment.
- `PaperLib.InformationTheory.LocalEncodingScheme`, `PaperLib.InformationTheory.evalEdgeMsg`, `PaperLib.InformationTheory.receivedAt`, `PaperLib.InformationTheory.DecodesAt`, `PaperLib.InformationTheory.IsMulticastScheme`: local encoding schemes, well-founded global edge evaluation, and single-receiver / multicast decodability.

**Main results**

- `PaperLib.InformationTheory.isAcyclicCapacity_iff_exists_lt_map`, `PaperLib.InformationTheory.IsAcyclicCapacity.wellFounded`: topological ranking equivalence and well-foundedness of acyclic networks.
- `PaperLib.InformationTheory.minEdgeCut_eq_sInf_vertexCut`: vertex-partition cut duality.
- `PaperLib.InformationTheory.le_minEdgeCut_iff_exists_unitCapPaths`, `PaperLib.InformationTheory.exists_unitCapPaths_and_lastWires`: equivalence between minimum cut capacity and pairwise arrow-disjoint simple directed paths.
- `PaperLib.InformationTheory.decodesAt_iff_condEntropyRVReal_eq_zero`, `PaperLib.InformationTheory.le_edgeCutCapacity_of_decodesAt`, `PaperLib.InformationTheory.le_minEdgeCut_of_decodesAt`, `PaperLib.InformationTheory.le_multicastMinCut_of_isMulticastScheme`: conditional Shannon entropy criterion for decodability and information-theoretic cut-set upper bounds.

**Literature-linked results**

- *theorem, exact match* — Proves that acyclicity is equivalent to a strictly increasing topological map, characterizes decodability by zero conditional Shannon entropy, and establishes the cut-set converse k ≤ minEdgeCut and k ≤ multicastMinCut. (5 declarations; Li, Soljanin & Spasojević 2011)

**Sources**: [Li, Soljanin & Spasojević 2011](https://doi.org/10.1109/tit.2010.2095111), *Effects of the Generation Size and Overlap on Throughput and Complexity in Randomized Linear Network Coding*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*


### Coded Caching Networks, Rate Metrics, and Entropic Cut-Set Bounds

`PaperLib.InformationTheory.NetworkInformation.CodedCaching.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/NetworkInformation/CodedCaching/Basic.lean) · 32 public theorems · 9 definitions · 998 lines

Flags: 4 formalization caveats

Abstract centralized coded caching schemes with arbitrary admissible demand sets, normalized delivery rates, peak, average, and uniform-average rate metrics, uniform independent file libraries `uniformFilePMF`, general zero-error and $\varepsilon$-error Fano entropic cut-set lower bounds, the homogeneous cut-set specialization $R_{\mathrm{peak}}(S) \ge s - \frac{s M}{\lfloor N / s \rfloor}$, and tight finite non-degenerate coding witnesses.

**Main definitions**

- `PaperLib.InformationTheory.CachingScheme`: centralized zero-error coded caching scheme with arbitrary admissible demand set.
- `PaperLib.InformationTheory.CachingScheme.rate`, `PaperLib.InformationTheory.CachingScheme.peakRate`, `PaperLib.InformationTheory.CachingScheme.avgRate`, `PaperLib.InformationTheory.CachingScheme.uniformAvgRate`: normalized delivery, peak, average, and uniform-average rate metrics.
- `PaperLib.InformationTheory.uniformFilePMF`: independent uniform probability mass function on the file library `File → W`.
- `PaperLib.InformationTheory.uncodedBroadcastScheme`, `PaperLib.InformationTheory.twoUserCodedXorScheme`, `PaperLib.InformationTheory.dedupBroadcastScheme`: finite non-degenerate caching witnesses.

**Main results**

- `PaperLib.InformationTheory.shannonEntropy_uniformFilePMF_restrict`, `PaperLib.InformationTheory.cut_set_entropy_bound`, `PaperLib.InformationTheory.cut_set_rate_sum_bound`, `PaperLib.InformationTheory.cut_set_peakRate_bound`, `PaperLib.InformationTheory.cut_set_div_peakRate_bound`, `PaperLib.InformationTheory.homogeneous_cut_set_bound`, `PaperLib.InformationTheory.cut_set_eps_rate_bound`.
- `PaperLib.InformationTheory.uncodedBroadcastScheme_tight`, `PaperLib.InformationTheory.twoUserCodedXorScheme_tight`, `PaperLib.InformationTheory.dedupBroadcastScheme_uniformAvgRate_lt_peakRate`.

**Sources**: [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Maddah-Ali & Niesen 2014](https://doi.org/10.1109/TIT.2014.2306938), *Fundamental Limits of Caching*; [Niesen & Maddah-Ali 2014](https://doi.org/10.1109/infcomw.2014.6849235), *Coded Caching With Nonuniform Demands*


### Continuous-Parameter Maddah-Ali--Niesen Coded Caching Rate

`PaperLib.InformationTheory.NetworkInformation.CodedCaching.ContinuousRate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/NetworkInformation/CodedCaching/ContinuousRate.lean) · 22 public theorems · 1 definitions · 954 lines

Flags: 1 formalization caveat

This module develops the continuous-parameter Maddah-Ali--Niesen coded caching rate `PaperLib.InformationTheory.continuousMNRate`, together with its continuity, antitonicity in the cache-sharing parameter `t`, monotonicity and concavity in the demand parameter `m`, peak-rate closed forms and hyperbolic lower bound, and integer specialization theorems.

**Main definitions**

- `PaperLib.InformationTheory.continuousMNRate`: continuous-parameter extension of the Maddah-Ali--Niesen coded caching rate function.

**Main results**

- `PaperLib.InformationTheory.continuousMNRate_def`, `PaperLib.InformationTheory.continuousMNRate_of_nonpos`, `PaperLib.InformationTheory.continuousMNRate_zero_right`, `PaperLib.InformationTheory.continuousMNRate_of_ge`, `PaperLib.InformationTheory.continuousMNRate_self_right`, `PaperLib.InformationTheory.continuousMNRate_zero_mid`, `PaperLib.InformationTheory.continuousMNRate_natCast`.
- `PaperLib.InformationTheory.continuousMNRate_peak_of_le_one`, `PaperLib.InformationTheory.continuousMNRate_peak_eq_div`, `PaperLib.InformationTheory.continuousMNRate_peak_of_ge_sub_one`, `PaperLib.InformationTheory.continuousMNRate_peak_of_one_lt`, `PaperLib.InformationTheory.continuousMNRate_peak_ge_div`, `PaperLib.InformationTheory.continuousMNRate_peak_antitoneOn`, `PaperLib.InformationTheory.continuousMNRate_peak_antitone`.
- `PaperLib.InformationTheory.continuousMNRate_continuousOn_right`, `PaperLib.InformationTheory.continuousMNRate_antitoneOn_right`, `PaperLib.InformationTheory.continuousMNRate_antitone_right_of_nat`, `PaperLib.InformationTheory.continuousMNRate_monotone_mid`, `PaperLib.InformationTheory.continuousMNRate_concave_mid`.
- Non-vacuity and sharpness witnesses: `PaperLib.InformationTheory.continuousMNRate_four_four_two`, `PaperLib.InformationTheory.continuousMNRate_four_two_one`, `PaperLib.InformationTheory.not_antitoneOn_continuousMNRate_peak_three_halves`.

**Sources**: [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Maddah-Ali & Niesen 2014](https://doi.org/10.1109/TIT.2014.2306938), *Fundamental Limits of Caching*; [Yu, Maddah-Ali & Avestimehr 2018](https://arxiv.org/abs/1609.07817), *The Exact Rate-Memory Tradeoff for Caching With Uncoded Prefetching*


### Coded Caching Foundations: Subfile Partitions, General Row Position, and Zero-Forcing Precoders

`PaperLib.InformationTheory.NetworkInformation.CodedCaching.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/NetworkInformation/CodedCaching/Defs.lean) · 22 public theorems · 3 definitions · 842 lines

This module develops the foundational combinatorial and linear-algebraic infrastructure for wireless coded caching with uncoded cache placement and zero-forcing linear precoding under standard Lean axioms:

1. **Subfile index partitions** (`PaperLib.InformationTheory.CodedCaching.subfileIndex`, `PaperLib.InformationTheory.CodedCaching.userMissingPositions`): partitions the `F` subfile positions of each file `n : Fin N` across cache-membership subsets `S : Finset (Fin K)`, proves pairwise disjointness and exact cardinality sum `F`, and decomposes the positions missing from user `r`'s cache by the subset size `α ∈ Finset.Icc 1 K` of users who together hold or request each subfile.
2. **General row position (`PaperLib.InformationTheory.CodedCaching.IsGeneralRowPosition`) and zero-forcing precoder existence**: defines full rank for every row subset of size at most `min K L`, proves existence of zero-forcing vectors annihilating `(T \ U)` while staying nonzero on `U` both over arbitrary fields when `α + L - 1 ≤ K` (`IsGeneralRowPosition.exists_zf_vector_of_le`) and over finite fields when `α + L - 1 ≤ K ∨ α < Fintype.card 𝔽` (`IsGeneralRowPosition.exists_zf_vector`).
3. **Deterministic and probabilistic constructions of general-row-position matrices**: constructs explicit general-row-position matrices when `K ≤ L` (coordinate embedding) and when `L ≤ K ≤ Fintype.card 𝔽` (transpose Reed–Solomon Vandermonde matrices via MDS generator-column independence), and bounds the fraction of matrices over `𝔽` failing `IsGeneralRowPosition` above by `Nat.choose K (min K L) * min K L / Fintype.card 𝔽`.
4. **Concrete finite-field witnesses over `ZMod 5`**: exhibits explicit `3 × 2` matrices over `ZMod 5` both satisfying and failing `IsGeneralRowPosition` (`exists_isGeneralRowPosition_zmod_five`, `exists_not_isGeneralRowPosition_zmod_five`).

**Main definitions**

- `PaperLib.InformationTheory.CodedCaching.subfileIndex`
- `PaperLib.InformationTheory.CodedCaching.userMissingPositions`
- `PaperLib.InformationTheory.CodedCaching.IsGeneralRowPosition`

**Main results**

- `PaperLib.InformationTheory.CodedCaching.subfileIndex_def`, `PaperLib.InformationTheory.CodedCaching.mem_subfileIndex_iff`, `PaperLib.InformationTheory.CodedCaching.subfileIndex_subset_of_mem`, `PaperLib.InformationTheory.CodedCaching.subfileIndex_disjoint_of_ne`, `PaperLib.InformationTheory.CodedCaching.biUnion_subfileIndex_eq_univ`, `PaperLib.InformationTheory.CodedCaching.sum_card_subfileIndex`
- `PaperLib.InformationTheory.CodedCaching.userMissingPositions_def`, `PaperLib.InformationTheory.CodedCaching.mem_userMissingPositions_iff`, `PaperLib.InformationTheory.CodedCaching.userMissingPositions_eq_biUnion`, `PaperLib.InformationTheory.CodedCaching.card_userMissingPositions_eq_sum`
- `PaperLib.InformationTheory.CodedCaching.isGeneralRowPosition_def`, `PaperLib.InformationTheory.CodedCaching.isGeneralRowPosition_iff`, `PaperLib.InformationTheory.CodedCaching.IsGeneralRowPosition.linearIndependent_sub`, `PaperLib.InformationTheory.CodedCaching.IsGeneralRowPosition.exists_zf_vector_of_le`, `PaperLib.InformationTheory.CodedCaching.IsGeneralRowPosition.exists_zf_vector`
- `PaperLib.InformationTheory.CodedCaching.exists_isGeneralRowPosition_of_le`, `PaperLib.InformationTheory.CodedCaching.exists_isGeneralRowPosition_of_card_le`, `PaperLib.InformationTheory.CodedCaching.exists_isGeneralRowPosition`
- `PaperLib.InformationTheory.CodedCaching.card_not_linearIndependent_row_le`, `PaperLib.InformationTheory.CodedCaching.card_not_isGeneralRowPosition_le`
- `PaperLib.InformationTheory.CodedCaching.exists_isGeneralRowPosition_zmod_five`, `PaperLib.InformationTheory.CodedCaching.exists_not_isGeneralRowPosition_zmod_five`

**Sources**: [Roth 2006](https://doi.org/10.1017/cbo9780511808968), *Introduction to Coding Theory*; [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Maddah-Ali & Niesen 2014](https://doi.org/10.1109/TIT.2014.2306938), *Fundamental Limits of Caching*; [Shariatpanahi, Motahari & Khalaj 2016](https://doi.org/10.1109/tit.2016.2614722), *Multi-Server Coded Caching*; [Tolli, Shariatpanahi, Kaleva & Khalaj 2020](https://arxiv.org/abs/1711.03364), *Multi-Antenna Interference Management for Coded Caching*


### Maddah-Ali--Niesen Coded Caching Scheme and Redundant-Demand Cancellation

`PaperLib.InformationTheory.NetworkInformation.CodedCaching.MaddahAliNiesen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/NetworkInformation/CodedCaching/MaddahAliNiesen.lean) · 43 public theorems · 13 definitions · 995 lines

Flags: 1 formalization caveat

This module constructs the centralized Maddah-Ali--Niesen (MN) uncoded-prefetching and XOR coded delivery scheme over $\mathbb{F}_2^B$ on arbitrary finite user and file index types `User` and `File` (`mnScheme`), together with the Yu--Maddah-Ali--Avestimehr leader-set redundant-demand cancellation rule, zero-error decoding over all demand vectors, exact rate formulas matching `PaperLib.InformationTheory.continuousMNRate`, and non-degenerate concrete instantiations.

**Main definitions**

- `PaperLib.InformationTheory.mnFileWord`, `PaperLib.InformationTheory.mnCacheType`, `PaperLib.InformationTheory.mnPlace`: subfile-indexed file alphabet and uncoded cache placement.
- `PaperLib.InformationTheory.mnLeader`, `PaperLib.InformationTheory.mnLeaderSet`, `PaperLib.InformationTheory.mnXorPacket`, `PaperLib.InformationTheory.mnBlock`, `PaperLib.InformationTheory.mnCancelFamily`, `PaperLib.InformationTheory.mnMsgType`, `PaperLib.InformationTheory.mnDeliver`, `PaperLib.InformationTheory.mnReconstructPacket`, `PaperLib.InformationTheory.mnDecode`: leader-set selection, XOR packets, cancellation family, and broadcast/decoding maps.
- `PaperLib.InformationTheory.mnScheme`: centralized Maddah-Ali--Niesen `CachingScheme` instance.

**Main results**

- `PaperLib.InformationTheory.mnFileWord_card`, `PaperLib.InformationTheory.two_le_card_mnFileWord`, `PaperLib.InformationTheory.mnCacheType_log_card`.
- `PaperLib.InformationTheory.mnLeaderSet_card`, `PaperLib.InformationTheory.mnLeaderSet_injOn`, `PaperLib.InformationTheory.exists_mem_mnLeaderSet_eq`.
- `PaperLib.InformationTheory.mnXorPacket_eq_sum_leader_intersect`, `PaperLib.InformationTheory.mnDecode_correct`.
- `PaperLib.InformationTheory.mnScheme_rate`, `PaperLib.InformationTheory.mnScheme_rate_eq_continuousMNRate`, `PaperLib.InformationTheory.mnScheme_peakRate`, `PaperLib.InformationTheory.mnScheme_peakRate_eq_continuousMNRate`, `PaperLib.InformationTheory.mnScheme_peakRate_of_le`, `PaperLib.InformationTheory.mnScheme_peakRate_eq_div`.
- Concrete non-degenerate witnesses: `PaperLib.InformationTheory.mnScheme_four_four_two_peakRate`, `PaperLib.InformationTheory.mnScheme_three_three_one_const_lt_peakRate`, `PaperLib.InformationTheory.mnScheme_two_two_one_tight`.

**Sources**: [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Maddah-Ali & Niesen 2014](https://doi.org/10.1109/TIT.2014.2306938), *Fundamental Limits of Caching*; [Yu, Maddah-Ali & Avestimehr 2018](https://arxiv.org/abs/1609.07817), *The Exact Rate-Memory Tradeoff for Caching With Uncoded Prefetching*


### Multi-Antenna Placement Delivery Arrays

`PaperLib.InformationTheory.NetworkInformation.CodedCaching.MultiAntennaPDA` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/NetworkInformation/CodedCaching/MultiAntennaPDA.lean) · 53 public theorems · 9 definitions · 933 lines

This module formalizes $(L, K, F, Z, N)$ multi-antenna placement delivery arrays (MLPDAs) introduced for cache-aided multiple-input single-output (MISO) broadcast channels:

1. **Structural sets** (`PaperLib.InformationTheory.pdaCacheSet`, `PaperLib.InformationTheory.pdaUserSet`, `PaperLib.InformationTheory.pdaSubfileSet`, `PaperLib.InformationTheory.pdaTempIndexSet`): row cache sets, slot active-user sets, slot subfile sets, and user temporal index sets on a placement delivery matrix `Q : Matrix (Fin F) (Fin K) (Option (Fin N))`, where `none` represents the cache star symbol $\ast$ and `some n` represents transmission slot $n$.
2. **Defining axioms** (`PaperLib.InformationTheory.IsMLPDA`): the four Yang–Wan–Cheng–Qiu–Caire conditions (C1)–(C4) ensuring constant column cache count $Z$, slot nonemptiness, unique column occurrence (no successive interference cancellation), and multi-antenna interference cardinality at most $L$, together with basic combinatorial consequences including temporal index cardinality $F - Z$, nonemptiness of slot sets, unique transmission rows `PaperLib.InformationTheory.pdaTxRow`, and no-SIC uniqueness.
3. **Interference sets and zero-forcing feasibility** (`PaperLib.InformationTheory.pdaInterferenceSet`, `PaperLib.InformationTheory.pdaRecvInterferenceSet`, `PaperLib.InformationTheory.IsMLPDA.exists_nonzero_zeroForcing`): transmit and receive interference sets, interference cardinality bound `#(pdaInterferenceSet Q n k) + 1 ≤ L`, cache-complementarity of non-interfering users, and existence of a nonzero (and unit-norm) zero-forcing complex precoding vector $v \in \mathbb{C}^L$ orthogonal to all interfered channel vectors via rank–nullity.
4. **Double counting and the sum-DoF upper bound** (`PaperLib.InformationTheory.IsMLPDA.sum_card_pdaUserSet_eq`, `PaperLib.InformationTheory.IsMLPDA.sumDoF_mul_le_nat`, `PaperLib.InformationTheory.IsMLPDA.sumDoF_le`): exact double counting $\sum_n |\mathcal{U}_n(Q)| = K(F - Z)$ and the sum degrees-of-freedom bound $\frac{K(F - Z)}{N} \le K \frac{Z}{F} + L$ via Cauchy–Schwarz and discrete variance.
5. **Concrete witnesses** (`PaperLib.InformationTheory.cyclicMLPDAExample`): a cyclic $(2, 4, 4, 2, 2)$-MLPDA witnessing positive feasibility, equality in `sumDoF_le`, and a negative $L = 1$ witness violating condition (C4).

**Main declarations**

- `PaperLib.InformationTheory.pdaCacheSet`, `PaperLib.InformationTheory.pdaUserSet`, `PaperLib.InformationTheory.pdaSubfileSet`, `PaperLib.InformationTheory.pdaTempIndexSet`
- `PaperLib.InformationTheory.IsMLPDA`, `PaperLib.InformationTheory.isMLPDA_def`, `PaperLib.InformationTheory.isMLPDA_iff`
- `PaperLib.InformationTheory.IsMLPDA.card_pdaTempIndexSet`, `PaperLib.InformationTheory.IsMLPDA.nonempty_pdaUserSet`, `PaperLib.InformationTheory.IsMLPDA.nonempty_pdaSubfileSet`, `PaperLib.InformationTheory.IsMLPDA.existsUnique_row_of_mem_pdaUserSet`
- `PaperLib.InformationTheory.pdaTxRow`, `PaperLib.InformationTheory.pdaTxRow_spec`, `PaperLib.InformationTheory.IsMLPDA.pdaTxRow_eq`
- `PaperLib.InformationTheory.pdaInterferenceSet`, `PaperLib.InformationTheory.pdaRecvInterferenceSet`, `PaperLib.InformationTheory.IsMLPDA.card_pdaInterferenceSet_add_one_le`, `PaperLib.InformationTheory.mem_pdaCacheSet_of_notMem_pdaInterferenceSet`, `PaperLib.InformationTheory.IsMLPDA.mem_pdaCacheSet_of_notMem_pdaInterferenceSet`, `PaperLib.InformationTheory.IsMLPDA.exists_nonzero_zeroForcing`
- `PaperLib.InformationTheory.IsMLPDA.sum_card_pdaUserSet_eq`, `PaperLib.InformationTheory.IsMLPDA.sumDoF_mul_le_nat`, `PaperLib.InformationTheory.IsMLPDA.sumDoF_le`
- `PaperLib.InformationTheory.cyclicMLPDAExample`, `PaperLib.InformationTheory.isMLPDA_cyclicMLPDAExample`, `PaperLib.InformationTheory.not_isMLPDA_one_cyclicMLPDAExample`, `PaperLib.InformationTheory.sumDoF_cyclicMLPDAExample_eq`

**Literature-linked results**

- *theorem, exact match* — Defines an explicit cyclic multi-antenna placement delivery array construction. (1 declaration; Yan, Cheng, Tang & Chen 2017; Yang, Wan, Cheng & Caire 2022; Cheng, Xie, Huang et al. 2024; Maddah-Ali & Niesen 2012)
- *theorem, exact match* — Proves the four MLPDA design conditions, interference-set cardinality bound &lt; L, zero-forcing precoding feasibility, and sum-DoF upper bound. (11 declarations; Yan, Cheng, Tang & Chen 2017; Yang, Wan, Cheng & Caire 2022; Cheng, Xie, Huang et al. 2024; Maddah-Ali & Niesen 2012)

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Yan, Cheng, Tang & Chen 2017](https://doi.org/10.1109/tit.2017.2725272), *On the Placement Delivery Array Design for Centralized Coded Caching Scheme*; [Yang, Wan, Cheng & Caire 2022](https://doi.org/10.48550/arxiv.2201.11462), *Multiple-antenna Placement Delivery Array for Cache-aided MISO Systems*; [Cheng, Xie, Huang et al. 2024](https://doi.org/10.1109/tcomm.2024.3416888), *Coded Caching Scheme for Partially Connected Linear Networks via Multi-Antenna Placement Delivery Array*; [Maddah-Ali & Niesen 2012](https://doi.org/10.48550/arxiv.1209.5807), *Fundamental Limits of Caching*


### Placement Delivery Arrays and Centralized Coded Caching

`PaperLib.InformationTheory.NetworkInformation.CodedCaching.PDA` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/NetworkInformation/CodedCaching/PDA.lean) · 38 public theorems · 15 definitions · 910 lines

Flags: 4 formalization caveats

This module develops the combinatorial theory of Placement Delivery Arrays (PDAs) and centralized coded caching systems over arbitrary packet alphabets and finite fields:

1. **Placement Delivery Arrays (`PaperLib.InformationTheory.IsPDA`)**: $(K, F, Z, S)$ arrays over `Option (Fin S)` encoding both uncoded cache placement (`none` / $\ast$) and multicast delivery schedules (`some s`), with positivity, column star-count, row/column injectivity of slots, strict inequality $Z < F$, non-star counts, decidability (`instDecidableIsPDA`), and equivalence reindexing (`IsPDA.reindex`).
2. **Useless Stars (`PaperLib.InformationTheory.IsUselessStar`)**: stars that participate in no $2 \times 2$ C3 subarray, characterized via `IsPDA.isUselessStar_iff_not_in_c3_subarray`.
3. **Centralized Coded Caching Schemes (`PaperLib.InformationTheory.CodedCachingScheme`, `PaperLib.InformationTheory.IsDecodable`)**: formal model of $F_{\mathrm{div}}$-division $(K, M, N)$ centralized coded caching schemes with cache placement maps, delivery broadcast maps, normalized memory ratio `memoryRatio`, normalized transmission rate `transmissionRate`, and the confusion-free characterization `isDecodable_iff_confusionFree`.
4. **PDA Realization (`IsPDA.toCodedCachingScheme`, `IsPDA.isDecodable_toCodedCachingScheme`)**: explicit realization of any $(K, F, Z, S)$ PDA as an $F$-division coded caching scheme over any additive commutative group alphabet with memory ratio $Z / F$ and transmission rate $S / F$.
5. **MDS Coded Placement (`IsPDA.toCodedPlacementScheme`, `IsPDA.isDecodable_toCodedPlacementScheme`)**: deleting $Z'$ useless stars per column and pre-encoding each $(F - Z')$-packet file via an $[F, F - Z']$ Reed--Solomon MDS code over $\mathbb{F}_{2^F}$ (`TauCeti.grsEvalLinearMap`, `TauCeti.isMDS_reedSolomonCode`, and `Set.injective_restrict_of_ncard_compl_lt_hammingMinDist`) to realize an $(F - Z')$-division scheme with memory ratio $(Z - Z') / (F - Z')$ and transmission rate $S / (F - Z')$, together with strict improvement `IsPDA.codedPlacement_improvement`.
6. **Cut-Set Lower Bound (`PaperLib.InformationTheory.cutSet_rate_lower_bound`)**: information-theoretic counting lower bound $s F_{\mathrm{div}} \le s Z_{\mathrm{cache}} + S$ and $s - s (Z_{\mathrm{cache}} / F_{\mathrm{div}}) \le S / F_{\mathrm{div}}$ for any decodable scheme over a finite nontrivial packet alphabet and any $s \le \min(K, N)$.
7. **Concrete Witnesses (`PaperLib.InformationTheory.examplePDAFourFourTwoFour`, `PaperLib.InformationTheory.isPDA_examplePDAFourFourTwoFour`)**: explicit $(4, 4, 2, 4)$ PDA witness realizing a $4$-division $(4, 2, 4)$ coded caching scheme with $M / N = 1 / 2$ and $R = 1$, together with a concrete useless-star coded-placement witness.

**Main definitions**

- `PaperLib.InformationTheory.IsPDA`, `PaperLib.InformationTheory.IsUselessStar`
- `PaperLib.InformationTheory.CodedCachingScheme`, `PaperLib.InformationTheory.memoryRatio`, `PaperLib.InformationTheory.transmissionRate`, `PaperLib.InformationTheory.IsDecodable`
- `PaperLib.InformationTheory.IsPDA.toCodedCachingScheme`, `PaperLib.InformationTheory.galoisFieldEvalPoints`, `PaperLib.InformationTheory.mdsPacketEncode`, `PaperLib.InformationTheory.IsPDA.toCodedPlacementScheme`
- `PaperLib.InformationTheory.examplePDAFourFourTwoFour`, `PaperLib.InformationTheory.exampleSchemeFourTwoFour`, `PaperLib.InformationTheory.examplePDAUselessStar`, `PaperLib.InformationTheory.exampleUselessStarEmbedding`, `PaperLib.InformationTheory.exampleCodedPlacementScheme`

**Main results**

- `PaperLib.InformationTheory.isPDA_def`, `PaperLib.InformationTheory.isPDA_iff`, `PaperLib.InformationTheory.instDecidableIsPDA`, `PaperLib.InformationTheory.IsPDA.pos_users`, `PaperLib.InformationTheory.IsPDA.pos_rows`, `PaperLib.InformationTheory.IsPDA.pos_stars`, `PaperLib.InformationTheory.IsPDA.pos_syms`, `PaperLib.InformationTheory.IsPDA.star_count`, `PaperLib.InformationTheory.IsPDA.sym_surj`, `PaperLib.InformationTheory.IsPDA.pda_cond`, `PaperLib.InformationTheory.IsPDA.star_lt_rows`, `PaperLib.InformationTheory.IsPDA.col_injective_of_some`, `PaperLib.InformationTheory.IsPDA.row_injective_of_some`, `PaperLib.InformationTheory.IsPDA.nonStar_count`, `PaperLib.InformationTheory.IsPDA.reindex`
- `PaperLib.InformationTheory.isUselessStar_def`, `PaperLib.InformationTheory.isUselessStar_iff`, `PaperLib.InformationTheory.instDecidableIsUselessStar`, `PaperLib.InformationTheory.IsPDA.isUselessStar_iff_not_in_c3_subarray`
- `PaperLib.InformationTheory.memoryRatio_def`, `PaperLib.InformationTheory.memoryRatio_zero_right`, `PaperLib.InformationTheory.memoryRatio_mul_left`, `PaperLib.InformationTheory.transmissionRate_def`, `PaperLib.InformationTheory.transmissionRate_zero`, `PaperLib.InformationTheory.transmissionRate_self`, `PaperLib.InformationTheory.isDecodable_def`, `PaperLib.InformationTheory.isDecodable_iff`, `PaperLib.InformationTheory.IsDecodable.eq_of_cacheMap_eq_of_deliver_eq`, `PaperLib.InformationTheory.isDecodable_iff_confusionFree`
- `PaperLib.InformationTheory.IsPDA.isDecodable_toCodedCachingScheme`, `PaperLib.InformationTheory.IsPDA.le_of_uselessStar_embedding`, `PaperLib.InformationTheory.IsPDA.isDecodable_toCodedPlacementScheme`, `PaperLib.InformationTheory.IsPDA.codedPlacement_improvement`
- `PaperLib.InformationTheory.cutSet_rate_lower_bound`
- `PaperLib.InformationTheory.isPDA_examplePDAFourFourTwoFour`, `PaperLib.InformationTheory.isDecodable_exampleSchemeFourTwoFour`, `PaperLib.InformationTheory.memoryRatio_and_rate_exampleSchemeFourTwoFour`, `PaperLib.InformationTheory.isPDA_examplePDAUselessStar`, `PaperLib.InformationTheory.isUselessStar_examplePDAUselessStar`, `PaperLib.InformationTheory.isDecodable_exampleCodedPlacementScheme`

**Sources**: [Roth 2006](https://doi.org/10.1017/cbo9780511808968), *Introduction to Coding Theory*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*; [Yan, Cheng, Tang & Chen 2017](https://doi.org/10.1109/tit.2017.2725272), *On the Placement Delivery Array Design for Centralized Coded Caching Scheme*; [Cheng, Wang, Zhong & Wang 2021](https://arxiv.org/abs/1908.05865), *A Framework of Constructing Placement Delivery Arrays for Centralized Coded Caching*; [Wu, Cheng, Li & Chen 2022](https://arxiv.org/abs/2106.00480), *Design of Placement Delivery Arrays for Coded Caching With Small Subpacketizations and Flexible Memory Sizes*; [Maddah-Ali & Niesen 2014](https://doi.org/10.1109/TIT.2014.2306938), *Fundamental Limits of Caching*


### MapReduce Coded Distributed Computing: Binary Words, Schemes, Task Evaluation, and Loads

`PaperLib.InformationTheory.NetworkInformation.DistributedComputing.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/NetworkInformation/DistributedComputing/Basic.lean) · 70 public theorems · 24 definitions · 1,107 lines

Flags: 2 formalization caveats

This module develops the foundational mathematical framework for MapReduce-type coded distributed computing over finite fields $\mathbb{F}_{2^V}$:

1. **Binary words and finite-field vector space bridge**: defines `PaperLib.InformationTheory.BitWord`, proves exact cardinality (`PaperLib.InformationTheory.card_bitWord`) and zero-length subsingleton structure (`PaperLib.InformationTheory.instSubsingletonBitWordZero`), constructs the canonical $\mathbb{F}_2$-linear isomorphism `PaperLib.InformationTheory.bitWordEquivGaloisField` with `GaloisField 2 ℓ` for `1 ≤ ℓ`, and defines the dependent concatenation equivalence `PaperLib.InformationTheory.bitWordSigmaEquiv` with product-cardinality formula `PaperLib.InformationTheory.card_pi_bitWord`.
2. **MapReduce coded distributed computing schemes and task evaluation**: defines `PaperLib.InformationTheory.MapReduceScheme` for `Q` output Reduce functions, `N` input files, intermediate-value bit-length `V`, and `K` computing nodes over `GaloisField 2 V`, proves exact task-level evaluation (`PaperLib.InformationTheory.MapReduceScheme.evalTask`, `PaperLib.InformationTheory.MapReduceScheme.evalTask_eq`), and constructs the converse task-to-scheme bridges (`PaperLib.InformationTheory.MapReduceScheme.ofTaskCodec`, `PaperLib.InformationTheory.MapReduceScheme.ofTaskCodecOfPos`).
3. **Storage, computation, communication, and execution-time metrics**: defines `PaperLib.InformationTheory.MapReduceScheme.totalStorage`, `PaperLib.InformationTheory.MapReduceScheme.peakCompLoad`, `PaperLib.InformationTheory.MapReduceScheme.totalCommBits`, `PaperLib.InformationTheory.MapReduceScheme.commLoad`, `PaperLib.InformationTheory.MapReduceScheme.maxReduceLoad`, and `PaperLib.InformationTheory.MapReduceScheme.execTime`, proving the file-coverage storage lower bound (`totalStorage_ge_of_cover`), the node-subset average-to-peak bound (`div_le_peakCompLoad_of_subset`), the per-node Reduce-load bound (`card_reduceFuncs_le_maxReduceLoad`), and nonnegativity.
4. **Canonical benchmark schemes and coded multicast gain**: constructs full replication (`PaperLib.InformationTheory.MapReduceScheme.replicateAll`), modular uncoded partitioning (`PaperLib.InformationTheory.MapReduceScheme.uncodedPartition`), and the 3-node coded MapReduce scheme (`PaperLib.InformationTheory.MapReduceScheme.codedTriad`) achieving communication load `1 / 6` at peak computation load `2 / 3`.

**Main definitions**

- `PaperLib.InformationTheory.BitWord`, `PaperLib.InformationTheory.galoisFieldFinBasis`, `PaperLib.InformationTheory.bitWordEquivGaloisField`, `PaperLib.InformationTheory.bitWordSigmaIndexEquiv`, `PaperLib.InformationTheory.bitWordSigmaEquiv`
- `PaperLib.InformationTheory.MapReduceScheme`, `PaperLib.InformationTheory.MapReduceScheme.evalTask`, `PaperLib.InformationTheory.MapReduceScheme.ofTaskCodec`, `PaperLib.InformationTheory.MapReduceScheme.ofTaskCodecOfPos`
- `PaperLib.InformationTheory.MapReduceScheme.totalStorage`, `PaperLib.InformationTheory.MapReduceScheme.peakCompLoad`, `PaperLib.InformationTheory.MapReduceScheme.totalCommBits`, `PaperLib.InformationTheory.MapReduceScheme.commLoad`, `PaperLib.InformationTheory.MapReduceScheme.maxReduceLoad`, `PaperLib.InformationTheory.MapReduceScheme.execTime`
- `PaperLib.InformationTheory.MapReduceScheme.replicateAll`, `PaperLib.InformationTheory.MapReduceScheme.packFieldTuple`, `PaperLib.InformationTheory.MapReduceScheme.unpackFieldTuple`, `PaperLib.InformationTheory.MapReduceScheme.uncodedPartition`, `PaperLib.InformationTheory.MapReduceScheme.codedTriad`

**Main results**

- `PaperLib.InformationTheory.card_bitWord`, `PaperLib.InformationTheory.natCard_bitWord`, `PaperLib.InformationTheory.card_pi_bitWord`
- `PaperLib.InformationTheory.MapReduceScheme.decode_encode`, `PaperLib.InformationTheory.MapReduceScheme.evalTask_eq`, `PaperLib.InformationTheory.MapReduceScheme.decode_ofTaskCodec`, `PaperLib.InformationTheory.MapReduceScheme.decode_ofTaskCodecOfPos`
- `PaperLib.InformationTheory.MapReduceScheme.totalStorage_ge_of_cover`, `PaperLib.InformationTheory.MapReduceScheme.peakCompLoad_le_one`, `PaperLib.InformationTheory.MapReduceScheme.div_le_peakCompLoad_of_subset`, `PaperLib.InformationTheory.MapReduceScheme.totalReduceFuncs_ge_of_cover`, `PaperLib.InformationTheory.MapReduceScheme.maxReduceLoad_le`, `PaperLib.InformationTheory.MapReduceScheme.card_reduceFuncs_le_maxReduceLoad`
- `PaperLib.InformationTheory.MapReduceScheme.commLoad_replicateAll`, `PaperLib.InformationTheory.MapReduceScheme.totalCommBits_uncodedPartition`, `PaperLib.InformationTheory.MapReduceScheme.commLoad_codedTriad`

**Sources**: [Li, Maddah-Ali, Yu & Avestimehr 2018](https://doi.org/10.1109/tit.2017.2756959), *A fundamental tradeoff between computation and communication in distributed computing*; [Li, Maddah-Ali & Avestimehr 2016](https://doi.org/10.1109/glocomw.2016.7848828), *A Unified Coding Framework for Distributed Computing with Straggling Servers*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*


### Information-Theoretic Cut-Set Lower Bound and Super-Node Reduction for MapReduce

`PaperLib.InformationTheory.NetworkInformation.DistributedComputing.CutSetBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/NetworkInformation/DistributedComputing/CutSetBound.lean) · 32 public theorems · 19 definitions · 1,441 lines

Flags: 1 formalization caveat

This module develops the information-theoretic converse bound and heterogeneous super-node reduction for MapReduce coded distributed computing over finite fields $\mathbb{F}_{2^V}$:

1. **Availability and demand node sets, counts, and cut-set functional**: defines the local-availability node set `PaperLib.InformationTheory.MapReduceScheme.availNodes` ($\mathcal{A}(n)$), the remote-demand node set `PaperLib.InformationTheory.MapReduceScheme.demandNodes` ($\mathcal{D}(q, n)$), the availability--demand pair counts `PaperLib.InformationTheory.MapReduceScheme.availDemandCount` ($a_{j, d}$), and the cut-set lower-bound functional `PaperLib.InformationTheory.MapReduceScheme.cutSetBound`, establishing disjointness, coverage bounds, and the exact partition identity `sum_availDemandCount`.
2. **Uniform intermediate-value entropy and the Li--Maddah-Ali--Yu--Avestimehr cut-set bound**: defines coordinate restriction `PaperLib.InformationTheory.MapReduceScheme.restrictPairs` under the uniform probability measure on $\mathbb{F}_{2^V}^{Q \times N}$, proves exact unconditional and conditional entropy formulas (`shannonEntropyRVReal_restrictPairs`, `condEntropyRVReal_restrictPairs`), establishes the inductive leave-one-out subset conditional entropy inequality (`subset_condEntropy_cutSet_bound`), and deduces both the bit-level bound (`mul_cutSetBound_sum_le_totalCommBits`) and the normalized communication load bound `PaperLib.InformationTheory.MapReduceScheme.cutSetBound_le_commLoad`.
3. **Super-node reduction for non-reducing helpers and concrete tightness**: proves solver nonemptiness (`one_le_card_compl_of_reduceFuncs_empty`), constructs the merged super-node scheme `PaperLib.InformationTheory.MapReduceScheme.mergeHelpers` preserving exact decoding, total communication bits, normalized communication load, and maximum Reduce load, defines two-subsystem helper--solver counts (`solverAvailHelperCount`), proves the helper--solver cut-set lower bound (`helperSolver_cutSetBound_le_commLoad`), and verifies exact tightness `cutSetBound_codedTriad` on `codedTriad`.

**Main definitions**

- `PaperLib.InformationTheory.MapReduceScheme.availNodes`, `PaperLib.InformationTheory.MapReduceScheme.demandNodes`, `PaperLib.InformationTheory.MapReduceScheme.availDemandCount`, `PaperLib.InformationTheory.MapReduceScheme.cutSetBound`
- `PaperLib.InformationTheory.MapReduceScheme.restrictPairs`
- `PaperLib.InformationTheory.MapReduceScheme.mergeHelpers`, `PaperLib.InformationTheory.MapReduceScheme.solverAvailHelperCount`

**Main results**

- `PaperLib.InformationTheory.MapReduceScheme.one_le_card_availNodes`, `PaperLib.InformationTheory.MapReduceScheme.disjoint_availNodes_demandNodes`, `PaperLib.InformationTheory.MapReduceScheme.sum_availDemandCount`, `PaperLib.InformationTheory.MapReduceScheme.cutSetBound_nonneg`
- `PaperLib.InformationTheory.MapReduceScheme.shannonEntropyRVReal_restrictPairs`, `PaperLib.InformationTheory.MapReduceScheme.condEntropyRVReal_restrictPairs`, `PaperLib.InformationTheory.MapReduceScheme.subset_condEntropy_cutSet_bound`, `PaperLib.InformationTheory.MapReduceScheme.mul_cutSetBound_sum_le_totalCommBits`, `PaperLib.InformationTheory.MapReduceScheme.cutSetBound_le_commLoad`
- `PaperLib.InformationTheory.MapReduceScheme.one_le_card_compl_of_reduceFuncs_empty`, `PaperLib.InformationTheory.MapReduceScheme.totalCommBits_mergeHelpers`, `PaperLib.InformationTheory.MapReduceScheme.commLoad_mergeHelpers`, `PaperLib.InformationTheory.MapReduceScheme.maxReduceLoad_mergeHelpers`, `PaperLib.InformationTheory.MapReduceScheme.helperSolver_cutSetBound_le_commLoad`, `PaperLib.InformationTheory.MapReduceScheme.cutSetBound_codedTriad`

**Sources**: [Li, Maddah-Ali, Yu & Avestimehr 2018](https://doi.org/10.1109/tit.2017.2756959), *A fundamental tradeoff between computation and communication in distributed computing*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*


### Linear Network Coding Multicast Max-Flow Min-Cut Theorem

`PaperLib.InformationTheory.NetworkInformation.LinearNetworkCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/NetworkInformation/LinearNetworkCoding.lean) · 3 public theorems · 3 definitions · 387 lines

This module formalizes the Li–Yeung–Cai finite-field linear network-coding multicast max-flow min-cut theorem (`linearNetworkCoding_multicast_minCut`) over finite fields with `T.card < Fintype.card F`, together with finite-field union-of-subspaces avoidance (`exists_mem_notMem_of_card_le`) and a concrete butterfly-network witness over `ZMod 3`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_mem_notMem_of_card_le`, `linearNetworkCoding_multicast_minCut`, `exists_butterfly_linearMulticast_zmod3`

**Literature-linked results**

- *theorem, exact match* — Proves finite-field subspace avoidance and the Li–Yeung–Cai linear network coding multicast min-cut theorem with butterfly witness. (3 declarations; El Gamal & Kim 2010; Avestimehr, Diggavi & Tse 2011; Schwartz 1980; Zippel 1979)

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [El Gamal & Kim 2010](https://doi.org/10.48550/arxiv.1001.3404), *Lecture Notes on Network Information Theory*; [Avestimehr, Diggavi & Tse 2011](https://doi.org/10.1109/tit.2011.2110110), *Wireless Network Information Flow: A Deterministic Approach*; [Schwartz 1980](https://doi.org/10.1145/322217.322225), *Fast probabilistic algorithms for verification of polynomial identities*; [Zippel 1979](https://doi.org/10.1007/3-540-09519-5_73), *Probabilistic algorithms for sparse polynomials*


### Max-Flow Min-Cut, Linear Network Coding, Butterfly Gap, and Slepian–Wolf Coding

`PaperLib.InformationTheory.NetworkInformation.MulticastCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/NetworkInformation/MulticastCoding.lean) · 31 public theorems · 1 definitions · 1,309 lines

This module unifies the information-theoretic cut-set upper bound, Koetter–Médard algebraic transfer-matrix / Schwartz–Zippel polynomial framework, the Ahlswede–Cai–Li–Yeung / Li–Yeung–Cai multicast capacity theorem, the strict coding-over-routing gap on the 7-vertex butterfly network, and the Slepian–Wolf distributed source-coding random-binning error bound and rate region.

**Main definitions**

- `PaperLib.InformationTheory.NetworkInformation.IsRoutingScheme`: store-and-forward routing predicate on local encoding schemes over an arbitrary alphabet.

**Main results**

- All results below live in `PaperLib.InformationTheory.NetworkInformation`:
- **Cut-Set Bounds & Min-Cut Calculus**: `cutSetBound_le_edgeCutCapacity`, `cutSetBound_singleSink_le_minEdgeCut`, `cutSetBound_multicastRate_le_minCut`, `cutSetBound_le_vertexCut`, `receivedEntropy_le_edgeCutCapacity_mul_log_card`, `multicastMinCut_singleton`, `multicastMinCut_antitone_sinks`, `minEdgeCut_mono_capacity`, `multicastMinCut_mono_capacity`, `add_minEdgeCut_le_minEdgeCut_add`, `add_multicastMinCut_le_multicastMinCut_add`.
- **Koetter–Médard, Schwartz–Zippel, & Linear Multicast Capacity**: `koetterMedard_transferDet_poly_schwartzZippel`, `exists_koetterMedard_nonsingular_transferMatrix`, `acyclicMulticast_linearCoding_jagatPolynomial`, `multicastLinearCapacity_eq_minCut`, `exists_linearDecoder_of_decodesAt_rlncLocalScheme`.
- **Routing Schemes & Butterfly Coding-vs.-Routing Gap**: `isRoutingScheme_def`, `isRoutingScheme_iff`, `evalEdgeMsg_of_isRoutingScheme`, `not_isMulticastScheme_butterflyCap_of_isRoutingScheme`, `butterflyCap_routing_rate_le_one`, `exists_butterflyCap_routing_rate_one`, `butterflyCap_routingCapacity_eq_one`, `exists_rlnc_eq_butterflyXORScheme`, `butterflyCap_linearCoding_strictly_beats_routing`.
- **Slepian–Wolf Random Binning & Rate Region**: `slepianWolf_randomBinning_errorBound`, `exists_slepianWolfCode_randomBinning_errorBound`, `slepianWolf_achievable_iff_mem_rateRegion`, `slepianWolf_rateRegion_convex_and_upwardClosed`, `slepianWolfRateRegion_prod_eq`, `slepianWolfRateRegion_diag_eq`.

**Sources**: [Zippel 1979](https://doi.org/10.1007/3-540-09519-5_73), *Probabilistic algorithms for sparse polynomials*; [Schwartz 1980](https://doi.org/10.1145/322217.322225), *Fast probabilistic algorithms for verification of polynomial identities*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*


### Linear Network Coding, Transfer Determinants, RLNC Multicast Capacity, and the Butterfly Network

`PaperLib.InformationTheory.NetworkInformation.RandomLinearMulticast` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/NetworkInformation/RandomLinearMulticast.lean) · 18 public theorems · 5 definitions · 898 lines

This module formalizes linear network coding coefficient assignments (`RLNCVar`, `rlncLocalScheme`), edge transfer matrices (`rlncTransfer`), functoriality under ring homomorphisms, Koetter–Médard polynomial transfer determinants and path-routing identity specializations, the Ahlswede–Cai–Li–Yeung and Ho–Médard–Koetter–Karger–Effros–Shi–Leong random linear network coding multicast theorem (`natCard_not_isMulticastScheme_rlnc_le`, `exists_rlnc_isMulticastScheme`, `multicastCapacity_eq_multicastMinCut`), and the binary butterfly network benchmark (`butterflyCap`, `butterflyXORScheme`, `isMulticastScheme_butterflyXORScheme`).

**Main definitions**

- `PaperLib.InformationTheory.RLNCVar`, `PaperLib.InformationTheory.rlncLocalScheme`, `PaperLib.InformationTheory.rlncTransfer`: local linear coding variable index type, induced local encoding scheme, and global edge transfer matrices.
- `PaperLib.InformationTheory.butterflyCap`, `PaperLib.InformationTheory.butterflyXORScheme`: 7-vertex butterfly network capacities and binary XOR coding scheme over `ZMod 2`.

**Main results**

- `PaperLib.InformationTheory.evalEdgeMsg_rlncLocalScheme_eq`, `PaperLib.InformationTheory.map_rlncTransfer`, `PaperLib.InformationTheory.decodesAt_rlncLocalScheme_of_isUnit_det`: linear evaluation identity, ring-hom functoriality, and minor determinant criterion for decodability.
- `PaperLib.InformationTheory.totalDegree_rlncTransfer_le`, `PaperLib.InformationTheory.exists_wires_and_det_poly_ne_zero`: ancestor-depth degree bound and non-zero `M × M` polynomial transfer determinant via unit-wire Menger path routing.
- `PaperLib.InformationTheory.natCard_not_isMulticastScheme_rlnc_le`, `PaperLib.InformationTheory.prob_not_isMulticastScheme_rlnc_le`, `PaperLib.InformationTheory.exists_rlnc_isMulticastScheme`, `PaperLib.InformationTheory.multicastCapacity_eq_multicastMinCut`: quantitative RLNC failure bound, simultaneous linear multicast achievability, and exact equality of multicast capacity with `multicastMinCut`.
- `PaperLib.InformationTheory.isAcyclicCapacity_butterflyCap`, `PaperLib.InformationTheory.multicastMinCut_butterflyCap_eq_two`, `PaperLib.InformationTheory.isMulticastScheme_butterflyXORScheme`: binary XOR multicast on the 7-vertex butterfly network achieving `multicastMinCut = 2` over `ZMod 2`.

**Literature-linked results**

- *theorem, exact match* — Proves that a nonzero multivariate polynomial of total degree d over a finite field F vanishes on at most d · |F|^{n-1} points. (1 declaration; Schwartz 1980)
- *theorem, exact match* — Proves full-rank RLNC decoding, non-vanishing of sink transfer determinant polynomials via edge-disjoint paths, the finite-field RLNC failure probability bound, existence of achieving linear schemes over sufficiently large fields, equality of multicast capacity and multicast min-cut, and rate-2 optimality on the butterfly network. (7 declarations; Li, Soljanin & Spasojević 2011)

**Sources**: [Li, Soljanin & Spasojević 2011](https://doi.org/10.1109/tit.2010.2095111), *Effects of the Generation Size and Overlap on Throughput and Complexity in Randomized Linear Network Coding*; [Lucani, Stojanovic & Médard 2009](https://doi.org/10.1109/infcom.2009.5062100), *Random Linear Network Coding For Time Division Duplexing: When To Stop Talking And Start Listening*; [Schwartz 1980](https://doi.org/10.1145/322217.322225), *Fast probabilistic algorithms for verification of polynomial identities*; [Zippel 1979](https://doi.org/10.1007/3-540-09519-5_73), *Probabilistic algorithms for sparse polynomials*


### Slepian-Wolf Distributed Source Coding and 2-User Multiple-Access Channels

`PaperLib.InformationTheory.NetworkInformation.SlepianWolfMac` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/NetworkInformation/SlepianWolfMac.lean) · 39 public theorems · 18 definitions · 1,456 lines

This module formalizes two foundational theorems of multi-terminal information theory under standard Lean axioms:

1. **Slepian–Wolf Distributed Source Coding Theorem** (`slepianWolf_converse_fano`, `slepianWolf_randomBinning_achievable`, `isSlepianWolfAchievable_iff`) in nats.
2. **2-User Discrete Memoryless Multiple-Access Channel** (`macPentagonRegion_polymatroid`, `mac_converse_fano`, `isMACAchievable_mem_closure_convexHull`).

**Public declarations** (extracted from source; the module docstring lists none)

`slepianWolfRateRegion`, `slepianWolfRateRegion_def`, `mem_slepianWolfRateRegion_iff`, `convex_slepianWolfRateRegion`, `slepianWolfRateRegion_mono`, `mem_slepianWolfRateRegion_swap_iff`, `corner_fst_mem_slepianWolfRateRegion`, `corner_snd_mem_slepianWolfRateRegion`, `SlepianWolfCode`, `slepianWolfErrorProb`, `slepianWolfErrorProb_def`, `slepianWolfErrorProb_nonneg`, `slepianWolfErrorProb_le_one`, `IsSlepianWolfAchievable`, `isSlepianWolfAchievable_def`, `slepianWolf_converse_fano_block`, `slepianWolf_converse_fano`, `slepianWolf_randomBinning_achievable`, `isSlepianWolfAchievable_iff`, `DiscreteMAC`, `macJointPMF`, `macJointPMF_def`, `macJointPMF_apply`, `macMutInfo₁`, `macMutInfo₂`, `macMutInfoSum`, `macMarginalMutInfo₁`, `macMarginalMutInfo₂`, `macRankFun`, `macMutInfo₁_def`, `macMutInfo₂_def`, `macMutInfoSum_def`, `macMarginalMutInfo₁_def`, `macMarginalMutInfo₂_def`, `macRankFun_def`, `macPentagonRegion`, `macPentagonRegion_def`, `mem_macPentagonRegion_iff`, `macPentagonRegion_polymatroid`, `MACBlockCode` …

**Literature-linked results**

- *theorem, close match* — Defines Slepian–Wolf distributed source codes, achievable rate regions, two-user discrete MACs, and the MAC polymatroid pentagon region. (6 declarations; El Gamal & Kim 2010; Cover & Thomas 2006; Yassaee & Aref 2011)
- *theorem, exact match* — Proves the Slepian–Wolf Fano converse and random-binning achievability theorem together with the 2-user MAC capacity region characterization and binary-adder MAC witness. (7 declarations; El Gamal & Kim 2010; Cover & Thomas 2006; Csiszár & Körner 2011; Yassaee & Aref 2011)

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [El Gamal & Kim 2010](https://doi.org/10.48550/arxiv.1001.3404), *Lecture Notes on Network Information Theory*; [Yassaee & Aref 2011](https://doi.org/10.1109/tit.2011.2143990), *Slepian–Wolf Coding Over Cooperative Relay Networks*


