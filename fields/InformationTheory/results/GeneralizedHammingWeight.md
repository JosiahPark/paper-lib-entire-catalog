# Generalized Hamming Weight

Area `PaperLib.InformationTheory.GeneralizedHammingWeight` of DeepMind's PaperLib: 9 modules, 299 public theorems, 40 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Coweight` | 53 | Generalized Coweights, Threshold Profiles, and Scaled Dual Duality |
| `ErasureBoundary` | 44 | Erasure Subcodes, Downward Boundaries, and Transitive Bit-Erasure Thresholds |
| `Hierarchy` | 51 | Coordinate Support of Subcodes and Generalized Hamming Weights |
| `Locality` | 19 | Generalized Hamming Weights of Locally Repairable Codes |
| `ProjectiveColumns` | 12 | Projective Subspace and Generator-Matrix Column Characterization of Generalized Hamming Weights |
| `RMDS` | 28 | $r$-MDS Linear Codes |
| `SubspaceIntersection` | 21 | Flag and Triple Subspace Intersection Enumeration over Finite Fields |
| `SupportWeightDistribution` | 46 | Subcode Support Weight Distributions, $r$-Griesmer Codes, and Column Counting |
| `WeiDuality` | 25 | Gap Numbers and Wei's Generalized Hamming Weight Duality |

### Generalized Coweights, Threshold Profiles, and Scaled Dual Duality

`PaperLib.InformationTheory.GeneralizedHammingWeight.Coweight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/GeneralizedHammingWeight/Coweight.lean) · 53 public theorems · 8 definitions · 1,050 lines

Flags: 1 formalization caveat

This module develops the coordinate cosupport $\mathrm{Cosupp}(\mathcal{D})$ of a linear subcode $\mathcal{D}$, the generalized coweight hierarchy $M_1(\mathcal{C}) > M_2(\mathcal{C}) > \dots > M_k(\mathcal{C})$ of a linear code $\mathcal{C}$ over an arbitrary field, the coweight threshold function $E_{\mathcal{C}}(e) = \max_{|T| = e} \dim_F(\mathcal{C}_{\iota \setminus T})$, scaled Euclidean duals $\mathcal{C}^{\perp, v}$, Wei-type duality for coweight sets, one-step codimension interlacing, and extremal coweight characterizations.

**Main declarations**

- `InformationTheory.wordCosupport`, `InformationTheory.wordCoweight`, `InformationTheory.subcodeCosupport`, `InformationTheory.subcodeCosupport_def`, `InformationTheory.mem_subcodeCosupport`: word cosupport and coweight together with the coordinate cosupport $\mathrm{Cosupp}(\mathcal{D}) = \{i \in \iota \mid \forall c \in \mathcal{D},\ c_i = 0\}$ of a linear code $\mathcal{D}$.
- `InformationTheory.generalizedCoweight`, `InformationTheory.generalizedCoweight_def`, `InformationTheory.generalizedHammingWeight_add_generalizedCoweight`, `InformationTheory.generalizedCoweight_strictAntiOn`: the $s$-th generalized coweight $M_s(\mathcal{C})$, its complementarity $d_s(\mathcal{C}) + M_s(\mathcal{C}) = |\iota|$, and strict antitonicity.
- `InformationTheory.coweightFinset`, `InformationTheory.coweightSet`, `InformationTheory.coweightThreshold`, `InformationTheory.le_coweightThreshold_iff_le_generalizedCoweight`, `InformationTheory.coweightThreshold_eq_card_filter`, `InformationTheory.coweightThreshold_sub_succ`: the coweight profile $\{M_1(\mathcal{C}), \dots, M_k(\mathcal{C})\}$ and its threshold counting function.
- `InformationTheory.scaledDual`, `InformationTheory.coweightThreshold_sub_scaledDual`, `InformationTheory.coweightFinset_scaledDual`, `InformationTheory.coweightFinset_euclideanDual`: scaled Euclidean duals and Wei-type duality for generalized coweight profiles.
- `InformationTheory.generalizedCoweight_interlace`, `InformationTheory.generalizedCoweight_finrank_eq_zero_of_one_mem`, `InformationTheory.generalizedCoweight_finrank_sub_one_eq_one`: codimension-one interlacing and extremal coweight formulas for codes containing the all-ones word.

**Literature-linked results**

- *theorem, close match* — Cardinality of the coweight set, duality between the coweight sets of a code and its scaled/Euclidean dual, and interlacing inequalities. (5 declarations; Huffman & Pless 2003; Wei & Yang 1993)

**Sources**: [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Wei & Yang 1993](https://doi.org/10.1109/18.259662), *On the generalized Hamming weights of product codes*


### Erasure Subcodes, Downward Boundaries, and Transitive Bit-Erasure Thresholds

`PaperLib.InformationTheory.GeneralizedHammingWeight.ErasureBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/GeneralizedHammingWeight/ErasureBoundary.lean) · 44 public theorems · 5 definitions · 1,309 lines

This module develops the connection between generalized Hamming weights of linear codes over an arbitrary field and sharp threshold bounds for Bernoulli erasure patterns under standard Lean axioms:

1. **Unit-interval `OrderIso` area identity (`MeasureTheory`)**: for any continuous order automorphism `e : unitInterval ≃o unitInterval`, integrating `e.symm` and `e` over `[0, 1]` sums to `1` (`MeasureTheory.integral_orderIso_unitInterval_symm_add_eq_one`), yielding the horizontal-vs.-vertical area difference formula `MeasureTheory.integral_orderIso_unitInterval_symm_sub_eq`.
2. **Erasure subcodes and monotone erasure events (`TauCeti.LinearCode`)**: the erasure subcode `TauCeti.LinearCode.erasureSubcode C ω` of codewords supported on `{i | ω i = true}`, its dimension-threshold upper set `TauCeti.LinearCode.erasureDimEvent C r`, and the intrinsic and extrinsic bit-erasure events `TauCeti.LinearCode.bitErasureEvent C i` and `TauCeti.LinearCode.extrinsicBitErasureEvent C i`.
3. **Tillich–Zémor boundary and threshold-curve area bound**: the exact identification of the positive downward boundary of `erasureDimEvent C r` with configurations of residual dimension `r`, the Tillich–Zémor lower bound `d_r(C) ≤ minPosDownBoundarySize (C.erasureDimEvent r)`, the inverse-threshold order isomorphism `TauCeti.LinearCode.erasureThresholdEquiv`, and the area gap inequality `∫₀¹ (e_{r+1}⁻¹(α) - e_r⁻¹(α)) dα ≤ 1 / d_r(C)`.
4. **KKMPS 2-transitive bit-erasure decay and concrete witness**: stabilizer transitivity on `{i}ᶜ` under a 2-transitive permutation automorphism group yields exponential decay of extrinsic and total bit-erasure probabilities below the half-threshold `pStar`, existence of `pStar ∈ (0, 1)` for transitive proper nonzero codes, and a concrete `[4, 3, 2]_2` single-parity-check witness.

**Main declarations**

- `MeasureTheory.integral_orderIso_unitInterval_symm_add_eq_one`, `MeasureTheory.integral_orderIso_unitInterval_symm_sub_eq`: unit-interval inverse-curve integral identities.
- `TauCeti.LinearCode.erasureSubcode`, `TauCeti.LinearCode.erasureDimEvent`, `TauCeti.LinearCode.bitErasureEvent`, `TauCeti.LinearCode.extrinsicBitErasureEvent`: erasure subcodes and Boolean monotone erasure events.
- `TauCeti.LinearCode.tillichZemor_le_minPosDownBoundarySize`, `TauCeti.LinearCode.erasureThresholdEquiv`, `TauCeti.LinearCode.integral_erasureThresholdEquiv_symm_sub_le`: Tillich–Zémor downward boundary bound and inverse-threshold area gap inequality.
- `TauCeti.LinearCode.extrinsicBitErasure_prob_le_of_isMultiplyPretransitive`, `TauCeti.LinearCode.bitErasure_prob_le_of_isMultiplyPretransitive`, `TauCeti.LinearCode.exists_extrinsicBitThreshold_eq_half`: KKMPS 2-transitive bit-erasure exponential decay and threshold existence.
- `InformationTheory.Coding.exists_erasureBoundary_spc_four_witness`: concrete non-degenerate witness on `singleParityCheckCode (ZMod 2) (Fin 4)`.

**Literature-linked results**

- *theorem, close match* — Tillich–Zémor downward boundary lower bound from generalized Hamming weights and bit-erasure probability bounds under multiply transitive symmetry. (4 declarations; Tillich & Zémor 2000; Kumar & Pfister 2015)

**Sources**: [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Tillich & Zémor 2000](https://doi.org/10.1017/s0963548300004466), *Discrete Isoperimetric Inequalities and the Probability of a Decoding Error*; [Kumar & Pfister 2015](https://doi.org/10.48550/arxiv.1505.05123), *Reed-Muller Codes Achieve Capacity on Erasure Channels*


### Coordinate Support of Subcodes and Generalized Hamming Weights

`PaperLib.InformationTheory.GeneralizedHammingWeight.Hierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/GeneralizedHammingWeight/Hierarchy.lean) · 51 public theorems · 3 definitions · 1,059 lines

Flags: 1 formalization caveat

This module develops the coordinate support $\mathrm{Supp}(\mathcal{D})$ of a linear subcode $\mathcal{D}$ and Victor K. Wei's generalized Hamming weight hierarchy $d_1(\mathcal{C}) < d_2(\mathcal{C}) < \dots < d_k(\mathcal{C})$ of a linear code $\mathcal{C}$ over an arbitrary field, together with shortening characterizations, monomial and reindexing invariance, the generalized Singleton bound, the MDS specialization, the Tsfasman–Vlăduț generalized Plotkin bound over finite fields, and concrete binary sharpness and non-vacuity witnesses under standard Lean axioms.

**Main definitions**

- `TauCeti.subcodeSupport`: coordinate support $\mathrm{Supp}(\mathcal{D}) = \{j \mid \exists c \in \mathcal{D},\ c_j \neq 0\}$ of a linear subcode $\mathcal{D}$.
- `TauCeti.generalizedHammingWeight`: the $r$-th generalized Hamming weight $d_r(\mathcal{C})$ of a linear code $\mathcal{C}$ (returning the totalized default `0` when $r > \dim_F \mathcal{C}$ in the finite-dimensional case).

**Main results**

- Coordinate support lattice API and shortening bridges (`TauCeti.subcodeSupport_def`, `TauCeti.mem_subcodeSupport`, `TauCeti.subcodeSupport_sup`, `TauCeti.subcodeSupport_biSup`, `TauCeti.finrank_le_finrank_shorten_of_subcodeSupport_subset`, `TauCeti.exists_subcode_finrank_eq_and_subcodeSupport_subset`).
- Shortening characterization, attainment, minimum distance bridge, top weight, generalized Singleton bound, and MDS specialization (`TauCeti.generalizedHammingWeight_le_iff_exists_shorten`, `TauCeti.exists_subcode_ncard_subcodeSupport_eq`, `TauCeti.le_generalizedHammingWeight_iff`, `TauCeti.generalizedHammingWeight_one_eq_hammingMinDist`, `TauCeti.generalizedHammingWeight_lt_succ`, `TauCeti.generalizedHammingWeight_strictMonoOn`, `TauCeti.generalizedHammingWeight_finrank_eq_ncard_subcodeSupport`, `TauCeti.generalizedHammingWeight_le_card_sub_finrank_add`, `TauCeti.generalizedHammingWeight_eq_of_isMDS`).
- Additional hierarchy API, unconditional minimum distance bridge, and equivalence invariance (in `PaperLib.InformationTheory.GeneralizedHammingWeight`): `generalizedHammingWeight_eq_zero_of_finrank_lt`, `generalizedHammingWeight_bot`, `generalizedHammingWeight_le_ncard_subcodeSupport_finrank`, `generalizedHammingWeight_pos_iff`, `generalizedHammingWeight_le_ncard_subcodeSupport_self`, `generalizedHammingWeight_le_fintypeCard`, `generalizedHammingWeight_one`, `generalizedHammingWeight_eq_of_isMonomialEquivalent`, `generalizedHammingWeight_reindex`, `strictMonoOn_generalizedHammingWeight`, `generalizedHammingWeight_add_le`.
- Tsfasman–Vlăduț generalized Plotkin bound over finite fields (in `PaperLib.InformationTheory.GeneralizedHammingWeight`): `generalizedHammingWeight_mul_pow_sub_one_le_ncard`, `generalizedHammingWeight_mul_pow_sub_one_le`, `generalizedHammingWeight_le_div_pow_sub_one`, `generalizedHammingWeight_le_plotkin`.
- Concrete binary sharpness and non-vacuity witnesses on `[3, 2, 2]_2`, `[3, 1, 3]_2`, and `[3, 2, 1]_2` codes (in `PaperLib.InformationTheory.GeneralizedHammingWeight`): `generalizedHammingWeight_singleParityCheckCode_fin_three_one`, `generalizedHammingWeight_singleParityCheckCode_fin_three_two`, `generalizedHammingWeight_singleParityCheckCode_fin_three_plotkin_eq`, `generalizedHammingWeight_repetitionCode_fin_three_one`, `exists_fullSupport_generalizedHammingWeight_lt_plotkin`.

**Literature-linked results**

- *theorem, exact match* — Identification d₁(C) = d(C), equivalence invariance, strict monotonicity d_r(C) &lt; d_{r+1}(C), generalized Singleton upper/lower bounds, and exact generalized Hamming weights d_r(C) = n − k + r of MDS codes. (18 declarations; Wei 1991; Huffman & Pless 2003; Wei & Yang 1993)
- *theorem, exact match* — Tsfasman–Vlăduț generalized Plotkin bound for generalized Hamming weights over finite fields (division-free support/length forms and floor-division forms). (4 declarations; Tsfasman & Vlăduț 1995)
- *theorem, related* — Concrete binary sharpness and non-vacuity witnesses for the generalized Singleton and Tsfasman–Vlăduț Plotkin bounds. (5 declarations; Wei 1991; Tsfasman & Vlăduț 1995)

**Sources**: [Wei 1991](https://doi.org/10.1109/18.133259), *Generalized Hamming weights for linear codes*; [Tsfasman & Vlăduț 1995](https://doi.org/10.1109/18.476213), *Geometric approach to higher weights*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [van Lint & van der Geer 1988](https://doi.org/10.1007/978-3-0348-9286-5), *Introduction to Coding Theory and Algebraic Geometry*; [Wei & Yang 1993](https://doi.org/10.1109/18.259662), *On the generalized Hamming weights of product codes*


### Generalized Hamming Weights of Locally Repairable Codes

`PaperLib.InformationTheory.GeneralizedHammingWeight.Locality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/GeneralizedHammingWeight/Locality.lean) · 19 public theorems · 4 definitions · 572 lines

This module establishes the Hao--Chen generalized Hamming weight lower bound for linear locally repairable codes and Singleton-optimal LRCs, reindexing invariance, shortening and puncturing inequalities for `TauCeti.generalizedHammingWeight`, and the $(r, 2)_a$ all-symbol locality bridge to `TauCeti.HasLocality`.

**Main declarations**

- Reindexing, shortening, and puncturing: `generalizedHammingWeight_reindex` and shortening/puncturing inequalities for `TauCeti.generalizedHammingWeight` (`*_shorten_*`, `*_puncture_*`).
- Hao--Chen LRC bounds: `generalizedHammingWeight_ge_of_hasLocality`, `ceil_mul_sub_add_one_div_eq`, `generalizedHammingWeight_ge_of_isOptimalLRC`, and `generalizedHammingWeight_ge_of_isOptimalLRC_ceil`.
- $(r, 2)_a$ all-symbol locality bridge: `hasLocality_of_hasAllSymbolLocality`, `isOptimalLRC_of_isOptimalAllSymbolLocalCode`, and the corresponding Hao--Chen specializations (`*_hasAllSymbolLocality`, `*_isOptimalAllSymbolLocalCode*`).

**Literature-linked results**

- *theorem, close match* — Shortening and puncturing inequalities for generalized Hamming weights of linear codes. (4 declarations; Huffman & Pless 2003; Wei & Yang 1993)
- *theorem, close match* — Generalized Hamming weight lower bounds for linear codes with information-symbol or all-symbol locality and Singleton-optimal LRCs. (5 declarations; Tamo & Barg 2014; Huffman & Pless 2003)

**Sources**: [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*; [Wei & Yang 1993](https://doi.org/10.1109/18.259662), *On the generalized Hamming weights of product codes*; [Tamo & Barg 2014](https://doi.org/10.1109/tit.2014.2321280), *A Family of Optimal Locally Recoverable Codes*


### Projective Subspace and Generator-Matrix Column Characterization of Generalized Hamming Weights

`PaperLib.InformationTheory.GeneralizedHammingWeight.ProjectiveColumns` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/GeneralizedHammingWeight/ProjectiveColumns.lean) · 12 public theorems · 0 definitions · 587 lines

This module proves the projective-geometry and generator-matrix column characterizations of generalized Hamming weights due to Hirschfeld, Tsfasman, and Vlăduţ (1994). For an $[n, k]$-linear code $C \le (\iota \to F)$ with full-rank generator matrix $G : \rho \to \iota \to F$, $d_r(C)$ equals $n$ minus the maximum number of columns of $G$ contained in a $(k - r)$-dimensional subspace $S \le (\rho \to F)$. When every column of $G$ is nonzero (for instance when $C$ has full support), this lifts directly to subspaces of projective space $\mathbb{P}(\rho \to F)$ and to evaluations `(TauCeti.multisetOfCols G).evalSubspace S`.

**Main declarations**

- `CodingTheory.generalizedHammingWeight_eq_card_sub_sSup_commonZeros`: dual expression for $d_r(C)$ as $n$ minus the maximum number of common zeros of an $r$-dimensional subcode $D \le C$.
- `CodingTheory.generalizedHammingWeight_eq_card_sub_sSup_colMem`: generator-matrix subspace characterization via subspaces $S \le (\rho \to F)$ of codimension $r$.
- `CodingTheory.subcodeSupport_eq_univ_iff_forall_col_ne_zero`, `CodingTheory.col_ne_zero_of_subcodeSupport_eq_univ`: nondegeneracy equivalence between $\mathrm{Supp}(C) = \iota$ and nonvanishing columns of a generator matrix.
- `CodingTheory.generalizedHammingWeight_eq_card_sub_sSup_projectivization`, `CodingTheory.evalSubspace_multisetOfCols`, `CodingTheory.card_multisetOfCols`, `CodingTheory.generalizedHammingWeight_eq_card_sub_sSup_evalSubspace_multisetOfCols`: projective-space $\mathbb{P}^{k-1}$ and `TauCeti.multisetOfCols` characterizations.
- `CodingTheory.sSup_evalSubspace_multisetOfCols_zero_eq_card`, `CodingTheory.sSup_evalSubspace_multisetOfCols_finrank_eq_zero`, `CodingTheory.generalizedHammingWeight_finrank_eq_card_of_col_ne_zero`, `CodingTheory.singleParityCheckCode_zmod_two_fin_three_witness`: boundary checks at $r = 0$ and $r = k$ and a concrete witness on `TauCeti.singleParityCheckCode (ZMod 2) (Fin 3)`.

**Literature-linked results**

- *theorem, exact match* — Projective-geometry characterization d_r(C) = n − max |Π ∩ X| over codimension-r linear/projective subspaces for the multiset of generator-matrix columns. (4 declarations; Tsfasman & Vlăduț 1995; Yang, Kumar & Stichtenoth 1994; Heijnen & Pellikaan 1998)

**Sources**: [van Lint & van der Geer 1988](https://doi.org/10.1007/978-3-0348-9286-5), *Introduction to Coding Theory and Algebraic Geometry*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*; [Tsfasman & Vlăduț 1995](https://doi.org/10.1109/18.476213), *Geometric approach to higher weights*; [Yang, Kumar & Stichtenoth 1994](https://doi.org/10.1109/18.335903), *On the weight hierarchy of geometric Goppa codes*; [Heijnen & Pellikaan 1998](https://doi.org/10.1109/18.651015), *Generalized Hamming weights of q-ary Reed-Muller codes*


### $r$-MDS Linear Codes

`PaperLib.InformationTheory.GeneralizedHammingWeight.RMDS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/GeneralizedHammingWeight/RMDS.lean) · 28 public theorems · 1 definitions · 687 lines

This module formalizes $r$-MDS linear codes (`TauCeti.LinearCode.IsRMDS`, introduced by Tsfasman and Vlăduţ in 1995), which generalize Maximum Distance Separable (`IsMDS`) codes to higher weights in Victor K. Wei's generalized Hamming weight hierarchy: a linear code $\mathcal{C}$ of length $n$ and dimension $k$ is $r$-MDS ($1 \le r \le k$) if $d_r(\mathcal{C}) = n - k + r$.

**Main declarations**

- `TauCeti.LinearCode.IsRMDS`, `TauCeti.LinearCode.isRMDS_def`, `TauCeti.LinearCode.isRMDS_iff`, `TauCeti.LinearCode.IsRMDS.one_le`, `TauCeti.LinearCode.IsRMDS.le_finrank`, `TauCeti.LinearCode.IsRMDS.generalizedHammingWeight_eq`, `TauCeti.LinearCode.IsRMDS.finrank_pos`, `TauCeti.LinearCode.IsRMDS.ne_bot`, `TauCeti.LinearCode.IsRMDS.finrank_add_generalizedHammingWeight`: definition and basic projections for $r$-MDS linear codes.
- `TauCeti.LinearCode.isMDS_iff_isRMDS_one`, `TauCeti.LinearCode.IsRMDS.of_isMDS`, `TauCeti.LinearCode.IsRMDS.mono`, `TauCeti.LinearCode.isRMDS_finrank_iff_subcodeSupport_eq_univ`, `TauCeti.LinearCode.isRMDS_top`: equivalence with `IsMDS` at $r = 1$, upward monotonicity across $1 \le r \le s \le k$, full-support equivalence at $r = k$, and ambient-space $r$-MDS optimality.
- `TauCeti.LinearCode.isRMDS_iff_forall_finrank_shorten_lt`, `TauCeti.LinearCode.isRMDS_iff_forall_puncture_eq_top`, `TauCeti.LinearCode.isRMDS_iff_linearIndepOn_col_of_isGeneratorMatrix`, `TauCeti.LinearCode.isRMDS_euclideanDual_iff_linearIndepOn_col_of_isParityCheckMatrix`, `TauCeti.LinearCode.isRMDS_iff_le_generalizedHammingWeight_one_euclideanDual`, `TauCeti.LinearCode.isRMDS_iff_le_hammingMinDist_euclideanDual`, `TauCeti.LinearCode.isRMDS_euclideanDual_iff_le_hammingMinDist`: shortening, puncturing, generator/parity-check column independence, and Tsfasman–Vlăduţ dual minimum-distance characterizations.
- `TauCeti.LinearCode.not_isRMDS_binaryHammingCode_three_one`, `TauCeti.LinearCode.isRMDS_binaryHammingCode_three_two`, `TauCeti.LinearCode.isRMDS_binaryHammingCode_three_three`, `TauCeti.LinearCode.isRMDS_binaryHammingCode_three_four`, `TauCeti.LinearCode.not_isRMDS_binaryHammingCode_four_two`, `TauCeti.LinearCode.not_isRMDS_binaryHammingCode_four_one`: non-vacuity and non-tautology witnesses on binary Hamming codes (`[7, 4, 3]_2` and `[15, 11, 3]_2`).

**Literature-linked results**

- *theorem, exact match* — Monotonicity in r, shortening/puncturing and generator-column characterizations, and dual minimum-distance equivalence for r-MDS codes. (8 declarations; Tsfasman & Vlăduț 1995; Huffman & Pless 2003)

**Sources**: [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*; [van Lint & van der Geer 1988](https://doi.org/10.1007/978-3-0348-9286-5), *Introduction to Coding Theory and Algebraic Geometry*; [Tsfasman & Vlăduț 1995](https://doi.org/10.1109/18.476213), *Geometric approach to higher weights*


### Flag and Triple Subspace Intersection Enumeration over Finite Fields

`PaperLib.InformationTheory.GeneralizedHammingWeight.SubspaceIntersection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/GeneralizedHammingWeight/SubspaceIntersection.lean) · 21 public theorems · 5 definitions · 1,454 lines

This module develops closed-form enumeration formulas for subspaces of a finite-dimensional vector space $E$ over a finite field $F$ having prescribed intersection dimensions with a flag of subspaces or with a triple of subspaces $U_1 = U_2 \sqcap U_3, U_2, U_3$:

1. **Flag subspace enumeration (`Submodule.flagSubspaceCount`)**: for an ascending chain $\perp = U_0 \le U_1 \le \dots \le U_s \le E$ and nondecreasing integers $0 = v_0 \le v_1 \le \dots \le v_s$ with $v_i \le \dim_F U_i$, counts subspaces $V \le U_s$ with $\dim_F V = v_s$ and $\dim_F(U_i \sqcap V) = v_i$ for $1 \le i \le s$, proving the one-step extension formula `Submodule.card_finrank_eq_and_inf_eq_of_le` and the product formula `Submodule.flagSubspaceCount_eq_prod`.
2. **Triple subspace intersection enumeration (`Submodule.tripleSubspaceCount`)**: for subspaces $U_2, U_3 \le E$ with $U_1 = U_2 \sqcap U_3$, counts $r$-dimensional subspaces $V \le E$ satisfying $\dim_F(U_1 \sqcap V) = v_1$, $\dim_F(U_2 \sqcap V) = v_2$, and $\dim_F(U_3 \sqcap V) = v_3$:
- Complementary trivial-intersection base case (`Submodule.tripleSubspaceCount_eq_of_isCompl`, `Submodule.tripleSubspaceCount_eq_ite_of_isCompl`) when $U_2 \sqcap U_3 = \perp$ and $\dim_F U_2 + \dim_F U_3 = \dim_F E$, via quotienting by $(U_2 \sqcap V) \sqcup (U_3 \sqcap V)$ and identifying complements with graphs of linear equivalences counted by $|\mathrm{GL}_t(F)|$.
- General trivial-intersection sum formula (`Submodule.tripleSubspaceCount_eq_sum_of_inf_eq_bot`) when $U_2 \sqcap U_3 = \perp$.
- Line-intersection reductions (`Submodule.tripleSubspaceCount_eq_map_mkQ_of_finrank_inf_eq_one` for $v_1 = 1$, and `Submodule.tripleSubspaceCount_zero_eq_pow_mul`, `Submodule.tripleSubspaceCount_zero_eq_pow_mul_map_mkQ` for $v_1 = 0$) when $\dim_F(U_2 \sqcap U_3) = 1$.
- Closed-form natural-number evaluator `Submodule.tripleInterCount` and equivalence theorem `Submodule.tripleSubspaceCount_eq_tripleInterCount` whenever $\dim_F(U_2 \sqcap U_3) \le 1$.
3. **Concrete witnesses**: explicit evaluation witnesses for `flagSubspaceCount` and `tripleSubspaceCount` on `Fin 4 → ZMod 2`.

**Main declarations**

- `Submodule.flagSubspaceCount`, `Submodule.flagSubspaceCount_def`, `Submodule.flagSubspaceCount_zero`, `Submodule.card_finrank_eq_and_inf_eq_of_le`, `Submodule.flagSubspaceCount_eq_prod`: flag subspace intersection counts and product formula.
- `Submodule.tripleSubspaceCount`, `Submodule.tripleSubspaceCount_def`, `Submodule.tripleSubspaceCount_eq_of_isCompl`, `Submodule.tripleSubspaceCount_eq_ite_of_isCompl`, `Submodule.tripleSubspaceCount_eq_sum_of_inf_eq_bot`, `Submodule.tripleSubspaceCount_eq_map_mkQ_of_finrank_inf_eq_one`, `Submodule.tripleSubspaceCount_zero_eq_pow_mul`, `Submodule.tripleSubspaceCount_zero_eq_pow_mul_map_mkQ`: triple subspace intersection formulas.
- `Submodule.tripleInterCount`, `Submodule.tripleInterCount_def`, `Submodule.tripleSubspaceCount_eq_tripleInterCount`: closed-form evaluator and equality with `Submodule.tripleSubspaceCount`.
- `Submodule.flagSubspaceCount_witness_fin_four`, `Submodule.tripleSubspaceCount_witness_fin_four`: non-vacuity witnesses on `Fin 4 → ZMod 2`.

**Literature-linked results**

- *theorem, close match* — Closed-form product and summation formulas for flag and triple subspace intersection counts over finite fields. (4 declarations; Stanley 1997)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*


### Subcode Support Weight Distributions, $r$-Griesmer Codes, and Column Counting

`PaperLib.InformationTheory.GeneralizedHammingWeight.SupportWeightDistribution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/GeneralizedHammingWeight/SupportWeightDistribution.lean) · 46 public theorems · 8 definitions · 1,297 lines

This module develops subcode support weight distributions ($r$-SSWD), the $r$-Griesmer length bound and defect, $r$-Griesmer, almost Griesmer, and distance-optimal linear codes, and the generator-matrix column-subspace counting correspondence:

1. **Subcode support weight distributions (`InformationTheory.subcodeSupportWeightDist`)**: counts $r$-dimensional subcodes $U \le C$ with $|\mathrm{Supp}(U)| = j$, proving finite-filter reductions, vanishing above block length, above code dimension, or below $d_r(C)$, the $q$-binomial partition sum $\sum_{j=0}^n A_j^r(C) = \binom{k}{r}_q$, the $1$-dimensional relation $A_j(C) = (q - 1) A_j^1(C)$ for $j \ge 1$, injective-map transfer, and invariance under monomial equivalence (`InformationTheory.subcodeSupportWeightDist_eq_of_isMonomialEquivalent`, `InformationTheory.generalizedHammingWeight_eq_of_isMonomialEquivalent`).
2. **$r$-Griesmer bound, defect, almost Griesmer, and distance-optimal codes**: defines `InformationTheory.rGriesmerBound`, proves the Griesmer bound for generalized Hamming weights `InformationTheory.rGriesmerBound_le_card` ($d_r(C) + \sum_{i=1}^{k-r} \lceil (q - 1) d_r(C) / (q^i (q^r - 1)) \rceil \le n$) via hyperplane averaging and residual reduction, defines `InformationTheory.rGriesmerDefect`, `InformationTheory.IsRGriesmerCode`, `InformationTheory.IsAlmostGriesmerCode`, and `InformationTheory.IsDistanceOptimalCode`, and proves distance optimality from Griesmer-bound exceedance and for even-distance / $q$-divisible almost Griesmer codes of dimension $\ge 2$.
3. **Generator-matrix column counting (`InformationTheory.colMemSubspaceCount`)**: counts generator-matrix columns lying in a dual subspace $W \le \mathbb{F}_q^k$, proving $|\mathrm{Supp}(V G)| = n - m_G(V^{\perp})$ (`InformationTheory.ncard_subcodeSupport_map_vecMulLinear`), the dual-subspace filter formula for $A_j^r(C)$, and the maximum-column-intersection formula for $d_r(C)$.

**Main declarations**

- `InformationTheory.subcodeSupportWeightDist`, `InformationTheory.subcodeSupportWeightDist_def`, `InformationTheory.subcodeSupportWeightDist_eq_card_filter`, `InformationTheory.subcodeSupportWeightDist_eq_zero_of_card_lt`, `InformationTheory.subcodeSupportWeightDist_eq_zero_of_finrank_lt`, `InformationTheory.subcodeSupportWeightDist_eq_zero_of_lt_generalizedHammingWeight`, `InformationTheory.sum_subcodeSupportWeightDist`, `InformationTheory.weightDistribution_eq_sub_one_mul_subcodeSupportWeightDist_one`, `InformationTheory.subcodeSupportWeightDist_eq_card_submodules_map`, `InformationTheory.generalizedHammingWeight_eq_sInf_map`, `InformationTheory.subcodeSupportWeightDist_eq_of_isMonomialEquivalent`, `InformationTheory.generalizedHammingWeight_eq_of_isMonomialEquivalent`: $r$-SSWD API, sum rule, weight distribution link, and monomial-equivalence invariance.
- `InformationTheory.rGriesmerBound`, `InformationTheory.rGriesmerBound_def`, `InformationTheory.rGriesmerBound_self`, `InformationTheory.rGriesmerBound_one_eq_griesmerBound`, `InformationTheory.rGriesmerBound_le_card`: $r$-Griesmer bound and proof for all linear codes over finite fields.
- `InformationTheory.rGriesmerDefect`, `InformationTheory.rGriesmerDefect_def`, `InformationTheory.rGriesmerDefect_eq_zero_iff`, `InformationTheory.IsRGriesmerCode`, `InformationTheory.isRGriesmerCode_iff`, `InformationTheory.isRGriesmerCode_one_iff`, `InformationTheory.IsAlmostGriesmerCode`, `InformationTheory.isAlmostGriesmerCode_iff`, `InformationTheory.IsDistanceOptimalCode`, `InformationTheory.le_hammingMinDist_of_isDistanceOptimalCode`, `InformationTheory.isDistanceOptimalCode_iff_of_card_eq`, `InformationTheory.isDistanceOptimalCode_of_isPermutationEquivalent`, `InformationTheory.isDistanceOptimalCode_of_lt_griesmerBound_succ`, `InformationTheory.isDistanceOptimalCode_of_isAlmostGriesmerCode_of_dvd`: $r$-Griesmer defect, $r$-Griesmer and almost Griesmer codes, and distance optimality criteria.
- `InformationTheory.colMemSubspaceCount`, `InformationTheory.colMemSubspaceCount_def`, `InformationTheory.colMemSubspaceCount_eq_card_filter`, `InformationTheory.colMemSubspaceCount_le_card`, `InformationTheory.colMemSubspaceCount_fromCols`, `InformationTheory.colMemSubspaceCount_submatrix_equiv`, `InformationTheory.colMemSubspaceCount_submatrix_subtype_add_compl`, `InformationTheory.ncard_subcodeSupport_map_vecMulLinear`, `InformationTheory.subcodeSupportWeightDist_eq_card_filter_euclideanDual`, `InformationTheory.le_generalizedHammingWeight_of_forall_colMemSubspaceCount_le`, `InformationTheory.generalizedHammingWeight_eq_of_colMemSubspaceCount_witness`: column-subspace counting and dual-subspace formulas for subcode support weights and $r$-GHWs.

**Literature-linked results**

- *theorem, close match* — Dual column-counting identity for the r-th subcode support weight distribution and Griesmer-based distance-optimality criteria. (4 declarations; Kløve 1992; Griesmer 1960; Tsfasman & Vlăduț 1995)

**Sources**: [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Kløve 1992](https://doi.org/10.1016/0012-365x(92)90559-x), *Support weight distribution of linear codes*; [Griesmer 1960](https://doi.org/10.1147/rd.45.0532), *A Bound for Error-Correcting Codes*; [Tsfasman & Vlăduț 1995](https://doi.org/10.1109/18.476213), *Geometric approach to higher weights*


### Gap Numbers and Wei's Generalized Hamming Weight Duality

`PaperLib.InformationTheory.GeneralizedHammingWeight.WeiDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/GeneralizedHammingWeight/WeiDuality.lean) · 25 public theorems · 6 definitions · 657 lines

This module defines the generalized Hamming weight set, complementary gap set, and ordered gap numbers $g_1(\mathcal{C}) < \dots < g_{n-k}(\mathcal{C})$, proves Wei's duality theorem relating the generalized Hamming weights of $\mathcal{C}$ and $\mathcal{C}^{\perp}$, and establishes the dual-gap formulas for $d_i(\mathcal{C})$ and $d_{\min}(\mathcal{C})$.

**Main declarations**

- `TauCeti.ghwFinset`, `TauCeti.ghwSet`, `TauCeti.gapFinset`, `TauCeti.gapSet`, `TauCeti.gapNumber`: the GHW set $\{d_i : 1 \le i \le k\}$, complementary gap set $[n] \setminus \{d_i : 1 \le i \le k\}$, and 1-indexed ordered gap sequence $g_1 < \dots < g_{n-k}$.
- `TauCeti.ghwFinset_eq_sdiff_image_euclideanDual`, `TauCeti.ghwSet_eq_Icc_diff_image_euclideanDual`: Wei's duality relation $\{d_i : 1 \le i \le k\} = [n] \setminus \{n + 1 - d_j^{\perp} : 1 \le j \le n - k\}$.
- `TauCeti.generalizedHammingWeight_add_gapNumber_euclideanDual`, `TauCeti.generalizedHammingWeight_eq_sub_gapNumber_euclideanDual`, `TauCeti.hammingMinDist_eq_sub_largest_gapNumber_euclideanDual`: gap reformulations $d_i(\mathcal{C}) = (n + 1) - g^{\perp}_{k - i + 1}$ and $d_{\min}(\mathcal{C}) = (n + 1) - g^{\perp}_k$.
- `TauCeti.card_filter_gapFinset_le_of_generalizedHammingWeight_eq`, `TauCeti.largest_gapNumber_ge_of_generalizedHammingWeight_euclideanDual_le`: dual gap counting below $d_r^{\perp}$ and resulting lower bound on $g_k^{\perp}$.

**Literature-linked results**

- *theorem, exact match* — Wei's duality theorem: {d_r(C)} = {1, …, n} \ {n + 1 − d_s(C^⊥)}, and exact relation between d_r(C) and dual gap numbers. (5 declarations; Huffman & Pless 2003; Wei & Yang 1993)

**Sources**: [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Wei & Yang 1993](https://doi.org/10.1109/18.259662), *On the generalized Hamming weights of product codes*


