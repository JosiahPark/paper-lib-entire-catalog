# Antichain

Area `PaperLib.Order.Antichain` of DeepMind's PaperLib: 7 modules, 294 public theorems, 104 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AhlswedeZhangBollobasAZ/AhlswedeZhangSkew` | 17 | Ahlswede–Zhang Identity, Skew Set-Pair Comparisons, and Erdős–Ko–Rado Examples |
| `DilworthMirskySperner` | 44 | Dilworth, Mirsky, Hall–Kőnig, LYM, and Sperner Poset Duality |
| `GreeneKleitmanDuality` | 58 | Greene--Kleitman Duality, Conjugate Young Diagrams, and the RSK Shape Bridge |
| `GreeneKleitmanKFamily/GreeneKleitmanSaturationBollobasSetPairs` | 36 | Greene–Kleitman `k`-Saturation Duality and Bollobás Set-Pairs |
| `KruskalKatonaKleitman/ShadowDownsetCorrelation` | 59 | Kruskal–Katona Shadow Optimality, Lovász Shadow Bounds, and Kleitman Correlation |
| `MaximumAntichainLattice/DilworthMaximumAntichainDistributiveLatticeLYM` | 37 | Dilworth's Maximum-Antichain Distributive Lattice, Greene--Kleitman Duality, Mirsky, and LYM |
| `SpernerLYMKleitman/SpernerSymmetricChains` | 43 | LYM Inequality, Sperner's Theorem, Symmetric Chain Decompositions, and Katona's Cycle Proof |

### Ahlswede–Zhang Identity, Skew Set-Pair Comparisons, and Erdős–Ko–Rado Examples

`PaperLib.Order.Antichain.AhlswedeZhangBollobasAZ.AhlswedeZhangSkew` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Antichain/AhlswedeZhangBollobasAZ/AhlswedeZhangSkew.lean) · 17 public theorems · 2 definitions · 698 lines

This module develops the Ahlswede–Zhang nonempty truncated-infimum identity and its refinement of the Lubell–Yamamoto–Meshalkin (LYM) inequality, cross-library symmetric-vs-ordered skew set-pair comparisons building on Frankl–Kalai and Tuza, and sharpness and regime-failure examples for the Erdős–Ko–Rado theorem under standard Lean axioms.

**Main definitions**

- `PaperLib.Order.azNonemptyInfSum`: nonempty truncated-infimum Ahlswede–Zhang sum on finite set families.
- `PaperLib.Order.azRemainderSum`: Ahlswede–Zhang remainder sum over nonempty subsets outside `𝒜`.

**Main results**

- `PaperLib.Order.azNonemptyInfSum_eq_infSum`: coincidence of `azNonemptyInfSum` with `AhlswedeZhang.infSum`.
- `PaperLib.Order.lym_sum_add_azRemainderSum_eq_azNonemptyInfSum`, `PaperLib.Order.ahlswedeZhang_exactIdentity_lymRefinement`: exact Ahlswede–Zhang decomposition and nonnegative-remainder refinement of the LYM inequality.
- `PaperLib.Order.sperner_antichain_bound_of_az`: Sperner's antichain bound deduced from the Ahlswede–Zhang identity.
- `PaperLib.Order.tuza_symmetricSkew_ordered_comparison`, `PaperLib.Order.tuza_symmetricSkew_vs_orderedSkew_twoBound`: comparison between Tuza's symmetric skew condition and Frankl–Kalai's ordered skew bound, including the `(2, 2)` separation `6 < 25`.
- `PaperLib.Order.azRemainderSum_pair_finThree`, `PaperLib.Order.exists_symmetricSkew_not_orderedSkew_finThree`, `PaperLib.Order.exists_erdosKoRado_sharp_and_regime_failure`: concrete finite sharpness and separation examples on `Fin 3`, `Fin 4`, and `Fin 5`.

**Literature-linked results**

- *theorem, exact match* — Exact Ahlswede–Zhang identity refining the LYM inequality via the nonnegative remainder deficit, with Sperner's antichain bound as a corollary. (4 declarations; Ahlswede & Zhang 1990; Lubell 1966; Sperner 1928)
- *theorem, close match* — Comparison between Tuza's symmetric cross-intersecting set-pair condition and Frankl's ordered skew Bollobás bound, including the factor-of-two gap example. (3 declarations; Tuza 1985; Frankl 1982; Bollobás 1965)
- *theorem, narrower than source* — Finite-ground-set sharpness and n &lt; 2k regime-failure example for the Erdős–Ko–Rado intersecting k-family bound. (1 declaration; Erdős, Ko & Rado 1961)

**Sources**: [Engel 1997](https://doi.org/10.1017/cbo9780511574719), *Sperner theory*; [Bollobás 1986](https://openalex.org/W97263645), *Combinatorics: Set Systems, Hypergraphs, Families of Vectors and Combinatorial Probability*; [Ahlswede & Zhang 1990](https://doi.org/10.1016/0001-8708(90)90023-g), *An identity in combinatorial extremal theory*; [Lubell 1966](https://doi.org/10.1016/s0021-9800(66)80035-2), *A short proof of Sperner's lemma*; [Sperner 1928](https://doi.org/10.1007/bf01171114), *Ein Satz über Untermengen einer endlichen Menge*; [Tuza 1985](https://doi.org/10.1016/0095-8956(85)90043-7), *Critical hypergraphs and intersecting set-pair systems*; [Frankl 1982](https://doi.org/10.1016/s0195-6698(82)80025-5), *An Extremal Problem for two Families of Sets*; [Bollobás 1965](https://doi.org/10.1007/bf01904851), *On generalized graphs*; [Erdős, Ko & Rado 1961](https://doi.org/10.1093/qmath/12.1.313), *INTERSECTION THEOREMS FOR SYSTEMS OF FINITE SETS*


### Dilworth, Mirsky, Hall–Kőnig, LYM, and Sperner Poset Duality

`PaperLib.Order.Antichain.DilworthMirskySperner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Antichain/DilworthMirskySperner.lean) · 44 public theorems · 15 definitions · 1,356 lines

Flags: 2 formalization caveats

Unified development of finite and infinite poset duality theorems in `PaperLib.Order.HigmanBourbakiDilworth`: Mirsky's chain-height vs. antichain-partition duality, Perles's inductive proof of Dilworth's theorem and its compactness extension, Hall's Marriage and Kőnig's Bipartite Matching theorems deduced from Dilworth, `lym_inequality_finset` and de Bruijn– Tengbergen–Kruyswijk symmetric-chain decomposition of `Finset (Fin n)`, and concrete witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`IsAntichainCover`, `isAntichainCover_def`, `isAntichainCover_iff`, `IsAntichainPartition`, `isAntichainPartition_def`, `isAntichainPartition_iff`, `HasAntichainPartition`, `hasAntichainPartition_def`, `hasAntichainPartition_iff`, `minAntichainCover`, `minAntichainCover_def`, `maxChainCard`, `maxChainCard_def`, `IsAntichainPartition.isAntichainCover`, `IsAntichainPartition.exists_unique_mem`, `HasAntichainPartition.mono`, `IsAntichainCover.exists_isAntichainPartition`, `hasAntichainPartition_iff_exists_antichainCover`, `hasAntichainPartition_iff_of_orderIso`, `minAntichainCover_eq_of_orderIso`, `maxChainCard_eq_of_orderIso`, `card_le_card_of_subset_antichain_cover`, `card_le_card_of_isAntichainCover`, `card_le_maxChainCard`, `exists_isChain_card_eq_maxChainCard`, `maxChainCard_le_minAntichainCover`, `exists_antichain_partition_of_forall_chain_le`, `exists_antichain_partition_card_eq_maxChainCard`, `hasAntichainPartition_iff_maxChainCard_le`, `mirsky_height_eq_minAntichainCover`, `dilworth_perles_finset_partition`, `dilworth_width_eq_minChainCover`, `dilworth_infinite_width_chainCover`, `hallMarriage_of_dilworth`, `konigBipartite_of_dilworth`, `konigBipartite_matchingNumber_eq_vertexCoverNum`, `lym_inequality_finset`, `lym_inequality_finset_rat`, `sperner_maxAntichain_card`, `liftCastSucc` …

**Literature-linked results**

- *theorem, exact match* — Mirsky's theorem that the maximum cardinality of a chain in a finite poset equals the minimum number of antichains partitioning it. (3 declarations; Mirsky 1971)
- *theorem, exact match* — Perles's inductive proof of Dilworth's chain-partition theorem on finite posets together with extension to infinite posets of finite width. (3 declarations; Dilworth 1950; Perles 1963)
- *theorem, close match* — Deduction of Philip Hall's marriage theorem and Kőnig's bipartite matching / vertex-cover theorem on height-2 posets from Dilworth's theorem. (3 declarations; Hall 1935; Dilworth 1950)
- *theorem, exact match* — LYM inequality, Sperner's theorem, and constructive de Bruijn–Tengbergen–Kruyswijk symmetric chain decomposition of the Boolean lattice. (5 declarations; Lubell 1966; Sperner 1928; de Bruijn, van Ebbenhorst Tengbergen & Kruyswijk 1951)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Engel 1997](https://doi.org/10.1017/cbo9780511574719), *Sperner theory*; [Bollobás 1986](https://openalex.org/W97263645), *Combinatorics: Set Systems, Hypergraphs, Families of Vectors and Combinatorial Probability*; [Mirsky 1971](https://doi.org/10.1080/00029890.1971.11992886), *A Dual of Dilworth's Decomposition Theorem*; [de Bruijn, van Ebbenhorst Tengbergen & Kruyswijk 1951](https://openalex.org/W2097834100), *On the set of divisors of a number*; [Dilworth 1950](https://doi.org/10.2307/1969503), *A Decomposition Theorem for Partially Ordered Sets*; [Perles 1963](https://doi.org/10.1007/bf02759805), *A proof of dilworth’s decomposition theorem for partially ordered sets*; [Hall 1935](https://doi.org/10.1112/jlms/s1-10.37.26), *On Representatives of Subsets*; [Lubell 1966](https://doi.org/10.1016/s0021-9800(66)80035-2), *A short proof of Sperner's lemma*; [Sperner 1928](https://doi.org/10.1007/bf01171114), *Ein Satz über Untermengen einer endlichen Menge*


### Greene--Kleitman Duality, Conjugate Young Diagrams, and the RSK Shape Bridge

`PaperLib.Order.Antichain.GreeneKleitmanDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Antichain/GreeneKleitmanDuality.lean) · 58 public theorems · 24 definitions · 1,476 lines

For a finite partially ordered set `P`, this module develops the full Greene--Kleitman--Saks duality between `k`-chain families, `k`-antichain families, chain partitions, and antichain partitions, constructs the conjugate chain and antichain Young diagrams associated to `P`, and derives Dilworth's theorem, Mirsky's theorem, the Erdős--Szekeres monotone subsequence theorem, and the Robinson--Schensted shape theorem for permutation posets. All proofs use only standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`IsKChainFamily`, `isKChainFamily_def`, `IsKAntichainFamily`, `isKAntichainFamily_def`, `kChainMax`, `kChainMax_def`, `kAntichainMax`, `kAntichainMax_def`, `IsAntichainPartition`, `isAntichainPartition_def`, `chainCutWeight`, `chainCutWeight_def`, `antichainCutWeight`, `antichainCutWeight_def`, `isKChainFamily_empty`, `isKAntichainFamily_empty`, `IsKChainFamily.mono`, `IsKAntichainFamily.mono`, `isKChainFamily_one_iff`, `isKAntichainFamily_one_iff`, `IsKChainFamily.card_le_kChainMax`, `IsKAntichainFamily.card_le_kAntichainMax`, `exists_isKChainFamily_card_eq_kChainMax`, `exists_isKAntichainFamily_card_eq_kAntichainMax`, `kChainMax_zero`, `kAntichainMax_zero`, `kChainMax_mono`, `kAntichainMax_mono`, `kChainMax_le_card`, `kAntichainMax_le_card`, `kChainMax_eq_card_of_card_le`, `kAntichainMax_eq_card_of_card_le`, `card_le_chainCutWeight_of_isKAntichainFamily`, `card_le_antichainCutWeight_of_isKChainFamily`, `kAntichainMax_le_chainCutWeight`, `kChainMax_le_antichainCutWeight`, `chainCutWeight_one_of_isChainPartition`, `antichainCutWeight_one_of_isAntichainPartition`, `kAntichainMax_one_eq_antichainWidth`, `greeneKleitman_kChain_eq_minAntichainCut` …

**Literature-linked results**

- *theorem, exact match* — Greene–Kleitman and Greene min-max dualities, concavity of c_k(P) and a_k(P), conjugacy of the Greene chain and antichain Young diagrams, and Dilworth/Mirsky specializations. (7 declarations; Greene & Kleitman 1976; Greene 1976; Frank 1980)
- *theorem, close match* — Derivation of the Erdős–Szekeres monotone subsequence theorem on finite sequences from Greene's poset partition bounds. (2 declarations; Greene 1976)
- *theorem, exact match* — Schensted–Greene theorem identifying row and column partial sums of the Robinson–Schensted insertion tableau shape with maximum unions of k increasing and k decreasing subsequences. (3 declarations; Schensted 1961; Greene 1974)

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Engel 1997](https://doi.org/10.1017/cbo9780511574719), *Sperner theory*; [Greene & Kleitman 1976](https://doi.org/10.1016/0097-3165(76)90077-7), *The structure of sperner k-families*; [Greene 1976](https://doi.org/10.1016/0097-3165(76)90078-9), *Some partitions associated with a partially ordered set*; [Frank 1980](https://doi.org/10.1016/0095-8956(80)90079-9), *On chain and antichain families of a partially ordered set*; [Schensted 1961](https://doi.org/10.4153/cjm-1961-015-3), *Longest Increasing and Decreasing Subsequences*; [Greene 1974](https://doi.org/10.1016/0001-8708(74)90031-0), *An extension of Schensted's theorem*


### Greene–Kleitman `k`-Saturation Duality and Bollobás Set-Pairs

`PaperLib.Order.Antichain.GreeneKleitmanKFamily.GreeneKleitmanSaturationBollobasSetPairs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Antichain/GreeneKleitmanKFamily/GreeneKleitmanSaturationBollobasSetPairs.lean) · 36 public theorems · 20 definitions · 1,400 lines

This module develops two central pillars of extremal poset and set-family theory under standard Lean axioms:

1. **Greene–Kleitman `k`-Saturation Duality**: For a finite partially ordered set `P` and `k : ℕ`, a subset `S : Finset P` is a union of `k` antichains (`IsKAntichainUnion`) if and only if it contains no chain of size `k + 1` (`IsKFamily`). Its maximum cardinality `MaxKAntichainUnionSize P k` equals the minimum of the chain-partition `k`-norm `chainPartitionKNorm 𝒞 k = ∑ C ∈ 𝒞, min C.card k` over all chain partitions `𝒞` of `P`. Moreover, for every `k ≥ 1`, there exists a single chain partition simultaneously `k`-saturated and `(k + 1)`-saturated, proved via Frank's minimum-cost network flow and Bellman–Ford potential construction. Setting `k = 1` recovers Dilworth's theorem.
2. **Bollobás Set-Pairs, LYM, Sperner, and Lovász Skew Set-Pairs**: The cross-disjoint set-pairs inequality (`bollobas_setPairs_inequality`), its LYM (`lym_inequality`) and Sperner (`sperner_theorem`) corollaries on the Boolean lattice, and Lovász's exterior-algebra bound for ordered skew set-pair systems (`bollobas_twoFamilies_skewSetPair_bound`), accompanied by concrete sharpness and non-vacuity witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`IsKAntichainUnion`, `isKAntichainUnion_def`, `IsKFamily`, `isKFamily_def`, `isKFamily_iff_no_chain_card_add_one`, `isKAntichainUnion_empty`, `isKAntichainUnion_zero_iff`, `isKAntichainUnion_one_iff`, `IsKAntichainUnion.mono`, `IsKAntichainUnion.subset`, `isKAntichainUnion_iff_isKFamily`, `MaxKAntichainUnionSize`, `card_le_maxKAntichainUnionSize`, `exists_isKAntichainUnion_card_eq`, `maxKAntichainUnionSize_def`, `maxKAntichainUnionSize_zero`, `maxKAntichainUnionSize_mono`, `maxKAntichainUnionSize_le_card`, `maxKAntichainUnionSize_orderIso`, `maxKAntichainUnionSize_one_eq_antichainWidth`, `chainPartitionKNorm`, `chainPartitionKNorm_def`, `chainPartitionKNorm_zero`, `chainPartitionKNorm_one_of_isChainPartition`, `IsKSaturated`, `isKSaturated_def`, `card_le_chainPartitionKNorm`, `maxKAntichainUnionSize_le_chainPartitionKNorm`, `greeneKleitman_kSaturated_chainPartition`, `greeneKleitman_duality`, `greeneKleitman_dilworth_corollary`, `bollobas_setPairs_inequality`, `lym_inequality`, `sperner_theorem`, `bollobas_twoFamilies_skewSetPair_bound`, `exists_simultaneous_1_2_saturated_fin2_prod_fin3`, `exists_sharp_bollobas_lovasz_fin_four`, `exists_skew_setPairs_sum_inv_choose_gt_one`

**Literature-linked results**

- *theorem, exact match* — Equivalence between unions of at most k antichains and subsets free of (k + 1)-element chains. (3 declarations; Mirsky 1971; Greene & Kleitman 1976)
- *theorem, exact match* — Greene–Kleitman k-saturation min-max theorem (proved via min-cost network flow as in Frank 1980) and its k = 1 specialization to Dilworth's theorem. (5 declarations; Greene & Kleitman 1976; Frank 1980; Dilworth 1950)
- *theorem, exact match* — Bollobás's set-pairs inequality and Frankl's uniform skew set-pair upper bound C(a + b, a), with sharpness and non-uniform counterexample witnesses. (4 declarations; Bollobás 1965; Frankl 1982)
- *theorem, exact match* — Derivation of the Lubell–Yamamoto–Meshalkin inequality and Sperner's theorem from Bollobás's set-pairs inequality. (2 declarations; Lubell 1966; Yamamoto 1954; Meshalkin 1963; Sperner 1928)

**Sources**: [Engel 1997](https://doi.org/10.1017/cbo9780511574719), *Sperner theory*; [Bollobás 1986](https://openalex.org/W97263645), *Combinatorics: Set Systems, Hypergraphs, Families of Vectors and Combinatorial Probability*; [Greene & Kleitman 1976](https://doi.org/10.1016/0097-3165(76)90077-7), *The structure of sperner k-families*; [Mirsky 1971](https://doi.org/10.1080/00029890.1971.11992886), *A Dual of Dilworth's Decomposition Theorem*; [Frank 1980](https://doi.org/10.1016/0095-8956(80)90079-9), *On chain and antichain families of a partially ordered set*; [Dilworth 1950](https://doi.org/10.2307/1969503), *A Decomposition Theorem for Partially Ordered Sets*; [Bollobás 1965](https://doi.org/10.1007/bf01904851), *On generalized graphs*; [Frankl 1982](https://doi.org/10.1016/s0195-6698(82)80025-5), *An Extremal Problem for two Families of Sets*; [Lubell 1966](https://doi.org/10.1016/s0021-9800(66)80035-2), *A short proof of Sperner's lemma*; [Yamamoto 1954](https://doi.org/10.2969/jmsj/00630343), *Logarithmic order of free distributive lattice*; …


### Kruskal–Katona Shadow Optimality, Lovász Shadow Bounds, and Kleitman Correlation

`PaperLib.Order.Antichain.KruskalKatonaKleitman.ShadowDownsetCorrelation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Antichain/KruskalKatonaKleitman/ShadowDownsetCorrelation.lean) · 59 public theorems · 7 definitions · 1,107 lines

This module develops four interconnected pillars of extremal order theory on Boolean lattices and finite linear orders inside `namespace PaperLib.Order.Antichain.KruskalKatonaKleitman`, proved unconditionally under standard Lean axioms while reusing `Mathlib.Combinatorics.SetFamily` foundations (`KruskalKatona`, `HarrisKleitman`, `Kleitman`, `FourFunctions`):

1. **Binomial $k$-cascade representations**: the predicate `IsBinomialCascade` for descending binomial expansions $m = \sum_{r=t}^{k} \binom{a_r}{r}$ with $a_k > \cdots > a_t \ge t \ge 1$, structural properties, existence and uniqueness bridged to `Nat.cascadeExp` and `Nat.kruskalKatonaLowerShadow`, and exact cardinality and shadow identities for colexicographic initial segments.
2. **Kruskal–Katona lower-shadow optimality on finite linear orders and $UV$-compression**: order-isomorphism transport from `Fin n` to `[Finite α] [LinearOrder α]` and arbitrary finite subsets (`[DecidableEq α]`), together with public `IsUsefulUVCompression`, `colexMeasure`, and strict colex-measure decrease under nontrivial $UV$-compressions.
3. **Lovász real-valued shadow theorem and Erdős–Ko–Rado intersecting antichain corollary**: real binomial shadow bounds and integer rigidity on `M.powersetCard r`, the Erdős–Ko–Rado bound for intersecting $r$-uniform families on arbitrary finite types, and `starFamily` extremality.
4. **Kleitman downset/upset correlation and intersecting union bounds**: `LowerSet (Finset α)` lattice correlation, multi-family iterated Kleitman correlation for downsets and upsets, and Kleitman's union bound for $k$ intersecting families without requiring `[Nonempty α]`.

**Main definitions**

- `PaperLib.Order.Antichain.KruskalKatonaKleitman.IsBinomialCascade`: predicate for a valid descending $k$-binomial cascade list `[(a_k, k), ..., (a_t, t)]`.
- `PaperLib.Order.Antichain.KruskalKatonaKleitman.binomialCascadeSum`: sum $\sum_{(a, r) \in L} \binom{a}{r}$ of a binomial cascade list.
- `PaperLib.Order.Antichain.KruskalKatonaKleitman.binomialCascadeLowerShadow`: lower-shadow sum $\sum_{(a, r) \in L} \binom{a}{r - 1}$ of a binomial cascade list.
- `PaperLib.Order.Antichain.KruskalKatonaKleitman.IsUsefulUVCompression`: useful $UV$-compression condition on a linear order (`Disjoint U V`, `#U = #V`, and `U.max' < V.max'`).
- `PaperLib.Order.Antichain.KruskalKatonaKleitman.colexMeasure`: colexicographic binary-weight measure of a set family on a finite linear order.
- `PaperLib.Order.Antichain.KruskalKatonaKleitman.starFamily`: canonical $r$-uniform star family centered at an element `x₀ : α`.

**Main results**

- `PaperLib.Order.Antichain.KruskalKatonaKleitman.colexCascade_binomialRepresentation_unique`, `PaperLib.Order.Antichain.KruskalKatonaKleitman.existsUnique_colexCascade_binomialRepresentation`: existence and uniqueness of the $k$-binomial cascade representation.
- `PaperLib.Order.Antichain.KruskalKatonaKleitman.colexCascade_initSeg_card`, `PaperLib.Order.Antichain.KruskalKatonaKleitman.colexCascade_initSeg_shadow_card`, `PaperLib.Order.Antichain.KruskalKatonaKleitman.colexInitSeg_shadow_card_eq_lowerShadow`: exact cardinality and lower-shadow formulas for colex initial segments.
- `PaperLib.Order.Antichain.KruskalKatonaKleitman.kruskalKatona_lowerShadow_colexOptimal`, `PaperLib.Order.Antichain.KruskalKatonaKleitman.kruskalKatona_iteratedShadow_colexOptimal`, `PaperLib.Order.Antichain.KruskalKatonaKleitman.kruskalKatona_lowerShadow_ge_cascade`, `PaperLib.Order.Antichain.KruskalKatonaKleitman.kruskalKatona_lowerShadow_ge_cascade_finset`: Kruskal–Katona colex optimality and cascade lower bounds on arbitrary finite linear orders and ground types.
- `PaperLib.Order.Antichain.KruskalKatonaKleitman.uvCompression_shadow_card_le`, `PaperLib.Order.Antichain.KruskalKatonaKleitman.uvCompression_colexMeasure_lt`: shadow reduction and strict colex-measure decrease under useful $UV$-compressions.
- Lovász real-valued shadow inequalities and integer equality rigidity: `PaperLib.Order.Antichain.KruskalKatonaKleitman.lovaszReal_kruskalKatona_shadowBound`, `PaperLib.Order.Antichain.KruskalKatonaKleitman.lovaszReal_kruskalKatona_iteratedShadowBound`, and `PaperLib.Order.Antichain.KruskalKatonaKleitman.lovaszReal_kruskalKatona_equality_iff_powersetCard`.
- `PaperLib.Order.Antichain.KruskalKatonaKleitman.erdosKoRado_intersectingAntichain`, `PaperLib.Order.Antichain.KruskalKatonaKleitman.erdosKoRado_star_attainment`: Erdős–Ko–Rado bound and star-family attainment on arbitrary finite types.
- `PaperLib.Order.Antichain.KruskalKatonaKleitman.kleitman_lowerSet_correlation`, `PaperLib.Order.Antichain.KruskalKatonaKleitman.kleitman_multiDownset_correlation`, `PaperLib.Order.Antichain.KruskalKatonaKleitman.kleitman_multiUpset_correlation`, `PaperLib.Order.Antichain.KruskalKatonaKleitman.kleitman_union_intersecting_bound`: `LowerSet` Kleitman correlation, multi-family iterated Kleitman correlation, and union bound for $k$ intersecting families.

**Sources**: [Kleitman 1966](https://doi.org/10.1016/s0021-9800(66)80012-1), *Families of non-disjoint subsets*; [Bollobás 1986](https://openalex.org/W97263645), *Combinatorics: Set Systems, Hypergraphs, Families of Vectors and Combinatorial Probability*


### Dilworth's Maximum-Antichain Distributive Lattice, Greene--Kleitman Duality, Mirsky, and LYM

`PaperLib.Order.Antichain.MaximumAntichainLattice.DilworthMaximumAntichainDistributiveLatticeLYM` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Antichain/MaximumAntichainLattice/DilworthMaximumAntichainDistributiveLatticeLYM.lean) · 37 public theorems · 19 definitions · 1,394 lines

Flags: 1 formalization caveat

This module develops four central pillars of extremal order theory on finite posets and Boolean lattices under standard Lean axioms:

1. **Submodularity and Dilworth's Distributive Lattice of Maximum-Sized Antichains**: Direct cardinality submodularity of `Maximal (· ∈ A ∪ B)` and `Minimal (· ∈ A ∪ B)`, ideal-dominance equivalence `A ≤ B ↔ lowerClosure (A : Set P) ≤ lowerClosure (B : Set P)` on `Order.MaxSizeAntichain P`, preservation of both `⊔` and `⊓` by `lowerClosure`, and the canonical `DistribLattice` / `BoundedOrder` characterization `maximumSizedAntichains_distributiveLattice`.
2. **Greene--Kleitman `k`-Family Antichain Duality**: Self-contained proof via Frank's (1980) residual shortest-path potential on `Unit ⊕ Unit ⊕ P ⊕ P` establishing `kFamilyMaxCard P k = sInf {chainPartitionKSum k 𝒞 | ...}`, specializing at `k = 1` to Dilworth's theorem.
3. **Mirsky's Dual Height = Minimum Antichain Partition Theorem**: Equality `maxChainCard P = minAntichainCover P` together with a maximum chain hitting every antichain in a minimum antichain partition (`mirskyHeight_minAntichainPartition_eq`).
4. **LYM Inequality and Sperner Sharp Middle-Layer Characterization**: `lubellYamamotoMeshalkin_chainWeight_leOne`, `lubellYamamotoMeshalkin_chainWeight_eq_one_iff`, `spernerMiddleLayer_card_le`, `spernerMiddleLayer_eq_iff`, `spernerMiddleLayer_eq_iff_of_even`, and `spernerMiddleLayer_eq_iff_of_odd`, plus witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`antichainMaxMin_union_eq`, `antichainInter_subset_maxMin`, `antichain_submodular_ncard_add`, `isMaxSizeAntichain_maximal_minimal_union`, `maxSizeAntichain_le_iff_lowerClosure_le`, `maxSizeAntichain_lowerClosure_sup`, `maxSizeAntichain_lowerClosure_inf`, `maxSizeAntichainLowerEmbedding`, `maxSizeAntichainLowerEmbedding_apply`, `maximumSizedAntichains_distributiveLattice`, `IsKFamily`, `isKFamily_def`, `isKFamily_iff`, `isKFamily_zero_iff`, `isKFamily_one_iff`, `isKFamily_iff_exists_antichain_cover`, `kFamilyMaxCard`, `kFamilyMaxCard_def`, `card_le_kFamilyMaxCard`, `exists_isKFamily_card_eq_kFamilyMaxCard`, `chainPartitionKSum`, `chainPartitionKSum_def`, `chainPartitionKSum_empty`, `chainPartitionKSum_zero`, `chainPartitionKSum_one_of_isChainPartition`, `card_le_chainPartitionKSum_of_isKFamily`, `greeneKleitman_kFamily_duality`, `kFamilyMaxCard_eq_sInf_chainPartitionKSum`, `kFamilyMaxCard_one_eq_antichainWidth`, `greeneKleitman_one_eq_dilworth`, `mirskyHeight_minAntichainPartition_eq`, `lubellYamamotoMeshalkin_chainWeight_leOne`, `lubellYamamotoMeshalkin_chainWeight_eq_one_iff`, `spernerMiddleLayer_card_le`, `spernerMiddleLayer_eq_iff`, `spernerMiddleLayer_eq_iff_of_even`, `spernerMiddleLayer_eq_iff_of_odd`, `kFamilyMaxCard_bool_prod_two_sharp`, `kFamilyMaxCard_fin_three_sum_unit_sharp`, `maxSizeAntichain_fin_two_sum_fin_two_nontrivial` …

**Literature-linked results**

- *theorem, exact match* — Dilworth's theorem that the maximum-sized antichains of a finite poset form a distributive lattice under down-set inclusion via extremal union/intersection operations. (9 declarations; Dilworth 1960)
- *theorem, exact match* — Greene–Kleitman k-family min-max duality and specialization at k = 1 to Dilworth's chain-partition theorem. (6 declarations; Greene & Kleitman 1976; Frank 1980; Dilworth 1950)
- *theorem, exact match* — Mirsky's theorem equating maximum chain cardinality with minimum antichain-partition size. (1 declaration; Mirsky 1971)
- *theorem, exact match* — LYM inequality with uniform-rank equality characterization and Sperner's theorem with complete even/odd middle-layer rigidity. (7 declarations; Lubell 1966; Yamamoto 1954; Meshalkin 1963; Sperner 1928)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Engel 1997](https://doi.org/10.1017/cbo9780511574719), *Sperner theory*; [Dilworth 1960](https://doi.org/10.1090/psapm/010/0115940), *Some combinatorial problems on partially ordered sets*; [Greene & Kleitman 1976](https://doi.org/10.1016/0097-3165(76)90077-7), *The structure of sperner k-families*; [Frank 1980](https://doi.org/10.1016/0095-8956(80)90079-9), *On chain and antichain families of a partially ordered set*; [Dilworth 1950](https://doi.org/10.2307/1969503), *A Decomposition Theorem for Partially Ordered Sets*; [Mirsky 1971](https://doi.org/10.1080/00029890.1971.11992886), *A Dual of Dilworth's Decomposition Theorem*; [Lubell 1966](https://doi.org/10.1016/s0021-9800(66)80035-2), *A short proof of Sperner's lemma*; [Yamamoto 1954](https://doi.org/10.2969/jmsj/00630343), *Logarithmic order of free distributive lattice*; [Meshalkin 1963](https://doi.org/10.1137/1108023), *Generalization of Sperner’s Theorem on the Number of Subsets of a Finite Set*; …


### LYM Inequality, Sperner's Theorem, Symmetric Chain Decompositions, and Katona's Cycle Proof

`PaperLib.Order.Antichain.SpernerLYMKleitman.SpernerSymmetricChains` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Antichain/SpernerLYMKleitman/SpernerSymmetricChains.lean) · 43 public theorems · 17 definitions · 1,402 lines

Flags: 2 formalization caveats

This module develops four cornerstone theorems of extremal set theory on the Boolean lattice `Finset (Fin n)` under standard Lean axioms:

1. **Lubell–Yamamoto–Meshalkin (LYM) inequality**: maximal-chain double counting on `Equiv.Perm (Fin n)` (`permPrefixChain`, `card_filter_permPrefixChain_eq`, `lym_antichain_sum_le_one`, `lym_antichain_sum_eq_one_iff`).
2. **Sperner's theorem**: deduced from LYM (`sperner_antichain_card_le_centralBinom`), with full equality characterization (`sperner_antichain_card_eq_iff`, even/odd specializations) and middle-layer attainment.
3. **Greene–Kleitman parenthesis-pairing symmetric chain decomposition**: inductive construction `kleitmanParenDecomp` and stack-scan equivalence `parenUnpaired` / `parenChain`, proving `kleitman_boolean_symmetricChainDecomp`, Erdős's $k$-Sperner theorem (`erdos_kSperner_card_le`), and Littlewood–Offord bounds (`littlewoodOfford_card_le_centralBinom`, `littlewoodOfford_k_card_le`, `littlewoodOfford_k_unitIntervals_card_le`).
4. **Katona's cycle proof of Erdős–Ko–Rado**: cyclic arcs (`cyclicArc`), Katona's Cycle Lemma (`katona_cycle_intersecting_le`), Erdős–Ko–Rado (`katona_erdosKoRado_card_le`), and star-family attainment (`starFamily`, `card_starFamily`), plus sharpness witnesses on `Fin 3`, `Fin 4`, `Fin 5`.

**Public declarations** (extracted from source; the module docstring lists none)

`permPrefixChain`, `permPrefixChain_def`, `mem_permPrefixChain`, `permPrefixChain_mono`, `card_permPrefixChain`, `permPrefixChain_ssubset_of_lt`, `card_filter_permPrefixChain_eq`, `card_antichain_filter_permPrefixChain_le_one`, `lym_antichain_sum_le_one`, `lym_antichain_sum_eq_one_iff`, `sperner_antichain_card_le_centralBinom`, `sperner_antichain_card_eq_iff`, `sperner_antichain_card_eq_iff_of_even`, `sperner_antichain_card_eq_iff_of_odd`, `isAntichain_powersetCard_univ`, `sperner_middleLayer_attainment`, `IsBooleanSymmetricChain`, `isBooleanSymmetricChain_def`, `isBooleanSymmetricChain_iff`, `IsBooleanSymmetricChainDecomp`, `isBooleanSymmetricChainDecomp_def`, `isBooleanSymmetricChainDecomp_iff`, `kleitmanParenDecomp`, `kleitmanParenDecomp_zero`, `kleitmanParenDecomp_succ`, `kleitman_boolean_symmetricChainDecomp`, `parenUnpaired`, `parenUnpaired_def`, `parenUnpairedList`, `parenUnpairedList_def`, `parenChain`, `parenChain_def`, `kleitmanParenDecomp_eq_image_parenChain`, `mem_kleitmanParenDecomp_iff_eq_parenChain`, `chainFree_card_le_sum_min_kleitmanParenDecomp`, `erdos_kSperner_card_le`, `littlewoodOfford_k_unitIntervals_card_le`, `littlewoodOfford_k_card_le`, `littlewoodOfford_card_le_centralBinom`, `cyclicArc` …

**Literature-linked results**

- *theorem, exact match* — Lubell's permutation-counting proof of the LYM inequality and Sperner's theorem with complete equality characterization. (7 declarations; Lubell 1966; Yamamoto 1954; Meshalkin 1963; Sperner 1928)
- *theorem, exact match* — Symmetric chain decomposition of the Boolean lattice via inductive chain splitting and explicit Greene–Kleitman parenthesis pairing. (6 declarations; de Bruijn, van Ebbenhorst Tengbergen & Kruyswijk 1951; Greene & Kleitman 1976; Kleitman 1966)
- *theorem, exact match* — Erdős's k-Sperner bound via largest binomial coefficients and the combinatorial Littlewood–Offord concentration inequalities. (4 declarations; Erdös 1945)
- *theorem, exact match* — Katona's cyclic-arc double-counting proof of the Erdős–Ko–Rado theorem and sharpness via star families. (5 declarations; Katona 1972; Erdős, Ko & Rado 1961)

**Sources**: [Engel 1997](https://doi.org/10.1017/cbo9780511574719), *Sperner theory*; [Bollobás 1986](https://openalex.org/W97263645), *Combinatorics: Set Systems, Hypergraphs, Families of Vectors and Combinatorial Probability*; [de Bruijn, van Ebbenhorst Tengbergen & Kruyswijk 1951](https://openalex.org/W2097834100), *On the set of divisors of a number*; [Greene & Kleitman 1976](https://doi.org/10.1016/0097-3165(76)90077-7), *The structure of sperner k-families*; [Katona 1972](https://doi.org/10.1016/0095-8956(72)90054-8), *A simple proof of the Erdös-Chao Ko-Rado theorem*; [Erdős, Ko & Rado 1961](https://doi.org/10.1093/qmath/12.1.313), *INTERSECTION THEOREMS FOR SYSTEMS OF FINITE SETS*; [Lubell 1966](https://doi.org/10.1016/s0021-9800(66)80035-2), *A short proof of Sperner's lemma*; [Yamamoto 1954](https://doi.org/10.2969/jmsj/00630343), *Logarithmic order of free distributive lattice*; [Meshalkin 1963](https://doi.org/10.1137/1108023), *Generalization of Sperner’s Theorem on the Number of Subsets of a Finite Set*; [Sperner 1928](https://doi.org/10.1007/bf01171114), *Ein Satz über Untermengen einer endlichen Menge*; …


