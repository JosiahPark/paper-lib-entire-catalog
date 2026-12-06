# Locally Repairable Code

Area `PaperLib.InformationTheory.LocallyRepairableCode` of DeepMind's PaperLib: 11 modules, 255 public theorems, 54 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Availability` | 16 | Multiply Available Locally Repairable Codes and Interleaved Codes |
| `BlockLocality` | 29 | Locality of Block and Linear Codes and the Singleton-Type Bound |
| `CadambeMazumdar` | 19 | The Generalized Cadambe--Mazumdar Bound and $k$-Optimal $(r, \delta)$-LRCs |
| `CoordLocality` | 28 | Coordinate $(r, \delta)$-Locality, Local Parity Subcodes, and Systematic Parity Rank |
| `CyclicBCH` | 16 | Reciprocal Equivalence, the BCH Bound, Transitive Codes, and Dual-Distance Locality |
| `DisjointPartition` | 18 | Disjoint Repair-Group Partitions for Optimal All-Symbol $(r, \delta)_a$ Codes |
| `DisjointRepairMatrix` | 25 | Coordinate Repair Groups, Disjoint Repair Parity-Check Matrices, and Spread Counting |
| `DualCheckLocality` | 20 | Dual-Check Locality, Linear Locality Equivalence, and Disjoint Repair Groups |
| `FieldSizeBound` | 5 | Minimal Field-Size Bound for Optimal All-Symbol $(r, \delta)_a$ Locally Repairable Codes |
| `InfoLocality` | 25 | Information-Locality Minimum-Distance Bound and High-Index Dual GHWs |
| `MaximalRecoverability` | 54 | Maximally Recoverable Locally Repairable Codes |

### Multiply Available Locally Repairable Codes and Interleaved Codes

`PaperLib.InformationTheory.LocallyRepairableCode.Availability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/LocallyRepairableCode/Availability.lean) · 16 public theorems · 5 definitions · 462 lines

This module develops $t$-available $r$-locally repairable linear codes (`IsAvailableLocallyRepairable`) and $s$-way interleaved linear codes (`interleavedCode`), establishing dimension scaling, minimum Hamming distance preservation, $(t, r)$-availability preservation, and the polynomial-expansion identity `cyclicCodeOfGenPoly (m₀ * s) (expand F s g₀) = interleavedCode s (cyclicCodeOfGenPoly m₀ g₀)`.

**Main declarations**

- `TauCeti.IsAvailableLocallyRepairable`, `TauCeti.isAvailableLocallyRepairable_one_iff`: $t$-available $r$-local predicate and equivalence at $t = 1$ with `IsLocallyRepairable`.
- `TauCeti.interleavedSlice`, `TauCeti.interleavedCode`: $s$-way interleaved linear code scaling length and dimension by $s$ while preserving minimum distance and $(t, r)$-availability.
- `TauCeti.cyclicCodeOfGenPoly_expand_eq_interleavedCode`, `TauCeti.cyclicCodeOfGenPoly_X_pow_sub_one_eq_interleavedCode`: polynomial-expansion and single-parity-check tensor identities.

**Literature-linked results**

- *theorem, close match* — Characterizations, monotonicity in availability and locality, and t = 1 specialization of multiply available locally repairable codes. (7 declarations; Rawat, Papailiopoulos, Dimakis & Vishwanath 2014)
- *theorem, close match* — Dimension scaling, minimum Hamming distance preservation, (t, r)-availability preservation, and polynomial-expansion cyclic interleaving identities. (9 declarations; Pàmies-Juàrez, Hollmann & Oggier 2013)

**Sources**: [Rawat, Papailiopoulos, Dimakis & Vishwanath 2014](https://doi.org/10.1109/isit.2014.6874919), *Locality and Availability in Distributed Storage*; [Pàmies-Juàrez, Hollmann & Oggier 2013](https://doi.org/10.1109/isit.2013.6620355), *Locally repairable codes with multiple repair alternatives*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*


### Locality of Block and Linear Codes and the Singleton-Type Bound

`PaperLib.InformationTheory.LocallyRepairableCode.BlockLocality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/LocallyRepairableCode/BlockLocality.lean) · 29 public theorems · 6 definitions · 783 lines

This module develops coordinate repair locality for block and linear codes, equivalence invariance, the Gopalan--Huang--Simitci--Yekhanin Singleton-type upper bound on minimum Hamming distance, and Singleton-optimal linear locally repairable codes.

**Main declarations**

- `TauCeti.codeSlice`, `TauCeti.codeProjSlice`, `TauCeti.HasLocality`: coordinate value slices, their projections, and $r$-locality of a block code.
- `TauCeti.hasLocality_iff_forall_eq_of_eq_on`, `TauCeti.LinearCode.hasLocality_iff_forall_eq_zero`, `TauCeti.IsMonomialEquivalent.hasLocality_iff`, `TauCeti.IsPermutationEquivalent.hasLocality_iff`: functional, zero-kernel, and monomial/permutation equivalence characterizations of locality.
- `TauCeti.hammingMinDist_add_finrank_add_ceil_le`, `TauCeti.hammingMinDist_le_singletonLRCBound`, `TauCeti.hammingMinDist_le_singletonLRCBound_int`: the Singleton-type bound $d(C) \le n - k - \lceil k / r \rceil + 2$ for nonzero linear codes of locality $r \ge 1$.
- `TauCeti.IsOptimalLRC`, `TauCeti.singletonLRCBound_dist_three_eq`, `TauCeti.singletonLRCBound_dist_four_eq`: Singleton-optimal linear locally repairable codes and parameter identities for distances $3$ and $4$.

**Literature-linked results**

- *theorem, close match* — Functional and zero-kernel characterizations of coordinate locality, monomial/permutation equivalence invariance, the Singleton-type bound d + k + ⌈k/r⌉ ≤ n + 2, and distance-3/4 specializations. (29 declarations; Tamo & Barg 2014)

**Sources**: [Tamo & Barg 2014](https://doi.org/10.1109/tit.2014.2321280), *A Family of Optimal Locally Recoverable Codes*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*


### The Generalized Cadambe--Mazumdar Bound and $k$-Optimal $(r, \delta)$-LRCs

`PaperLib.InformationTheory.LocallyRepairableCode.CadambeMazumdar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/LocallyRepairableCode/CadambeMazumdar.lean) · 19 public theorems · 5 definitions · 580 lines

This module develops the field-dependent upper bound on the dimension of an $(r, \delta)$-locally repairable code due to Cadambe and Mazumdar (and its $(r, \delta)$ generalization by Prakash et al.), together with $k$-optimality with respect to this bound:

1. **Optimal fixed-length linear code dimension**: `InformationTheory.optimalCodeDim F n d`, defined as the maximum `F`-dimension of a linear code in `Fin n → F` of minimum Hamming distance at least `d`, with boundedness, monotonicity, coordinate-reindex transfer, and vanishing for `n < d`.
2. **Support locality and the generalized Cadambe--Mazumdar bound**: `InformationTheory.HasSupportLocality` (coordinate $(r, \delta)$-locality on every active coordinate in `TauCeti.subcodeSupport C`), hereditary invariance of support locality under shortening `TauCeti.shorten C Wᶜ`, the local rank bound `Module.finrank F (TauCeti.puncture C W) ≤ r` for extensions `W ⊇ S` of size `r + δ - 1`, and the full generalized Cadambe--Mazumdar bound $$\dim_F C \le s r + k_{\mathrm{opt}}^{(q)}(n - s(r + \delta - 1), d)$$ for every positive integer $s \ge 1$ (`InformationTheory.finrank_le_generalizedCMBoundTerm`).
3. **Cadambe--Mazumdar $k$-optimality**: `InformationTheory.IsCadambeMazumdarOptimal`, exact attainment of the minimum over all positive integers $s \ge 1$ (`InformationTheory.isCadambeMazumdarOptimal_iff`), and a concrete witness on the binary repetition code.

**Main declarations**

- `InformationTheory.optimalCodeDimSet`, `InformationTheory.optimalCodeDim`, `InformationTheory.optimalCodeDim_def`, `InformationTheory.optimalCodeDim_le`, `InformationTheory.finrank_le_optimalCodeDim`, `InformationTheory.optimalCodeDim_le_of_forall`, `InformationTheory.optimalCodeDim_eq_zero_of_lt`, `InformationTheory.optimalCodeDim_antitone_right`, `InformationTheory.optimalCodeDim_lt_of_plotkin`: maximum dimension $k_{\mathrm{opt}}^{(q)}(n, d)$ of a linear code over `F` of length `n` and minimum distance at least `d`, and its Plotkin criterion.
- `InformationTheory.generalizedCMBoundTerm`, `InformationTheory.generalizedCMBoundTerm_def`, `InformationTheory.HasSupportLocality`, `InformationTheory.HasAllSymbolLocality.hasSupportLocality`, `InformationTheory.finrank_le_generalizedCMBoundTerm`: the $s$-th term of the generalized Cadambe--Mazumdar bound and the universal upper bound on `Module.finrank F C`.
- `InformationTheory.IsCadambeMazumdarOptimal`, `InformationTheory.isCadambeMazumdarOptimal_def`, `InformationTheory.isCadambeMazumdarOptimal_iff`, `InformationTheory.isCadambeMazumdarOptimal_of_le`, `InformationTheory.isCadambeMazumdarOptimal_repetitionCode_fin_three`: C-M $k$-optimal $(r, \delta)$-LRCs, minimum-attainment equivalence, and concrete witness.

**Literature-linked results**

- *theorem, close match* — Hereditary support locality under shortening, the field-dependent generalized Cadambe-Mazumdar dimension bound dim C ≤ s r + k_opt^(q)(n - s(r + δ - 1), d), and binary repetition optimality. (19 declarations; Cadambe & Mazumdar 2015)

**Sources**: [Cadambe & Mazumdar 2015](https://doi.org/10.1109/tit.2015.2477406), *Bounds on the size of locally recoverable codes*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*


### Coordinate $(r, \delta)$-Locality, Local Parity Subcodes, and Systematic Parity Rank

`PaperLib.InformationTheory.LocallyRepairableCode.CoordLocality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/LocallyRepairableCode/CoordLocality.lean) · 28 public theorems · 6 definitions · 649 lines

Flags: 1 formalization caveat

This module develops $(r, \delta)$ coordinate locality, $(r, \delta)_i$ information locality, and $(r, \delta)_a$ all-symbol locality for linear codes, the dual shortened-code and parity-check submatrix characterization of locality, support-increment bounds for local parity subcodes, and the systematic parity-rank lemma.

**Main declarations**

- `TauCeti.localityBound`, `TauCeti.localityBound_def`, `TauCeti.ceil_rat_div_eq`: the minimum-distance upper bound $n - k + 1 - (\lceil k / r \rceil - 1)(\delta - 1)$.
- `TauCeti.HasCoordLocality`, `TauCeti.HasInfoLocalityOn`, `TauCeti.HasInfoLocality`, `TauCeti.HasAllSymbolLocality`: coordinate locality $(r, \delta)$, information locality $(r, \delta)_i$, and all-symbol locality $(r, \delta)_a$.
- `TauCeti.localParitySubcode`, `TauCeti.hasCoordLocality_iff_exists_parityCheck_submatrix`, `TauCeti.ncard_diff_subcodeSupport_le_finrank_sup_sub`: local parity subcode $V_S \le C^{\perp}$, parity-check column-independence equivalence, and support-increment bound.
- `TauCeti.finrank_puncture_compl_eq_and_le_ncard_sub_of_isInformationSet`, `TauCeti.rank_submatrix_compl_eq_and_le_ncard_sub_of_isInformationSet`: systematic parity-rank identities.

**Literature-linked results**

- *theorem, close match* — Dual shortened-code and parity-check submatrix characterizations of (r, δ)-locality, local parity subcode dimension and support bounds, and the systematic parity-rank lemma. (28 declarations; Rawat, Koyluoglu, Silberstein & Vishwanath 2014)

**Sources**: [Rawat, Koyluoglu, Silberstein & Vishwanath 2014](https://doi.org/10.1109/tit.2013.2288784), *Optimal Locally Repairable and Secure Codes for Distributed Storage Systems*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*


### Reciprocal Equivalence, the BCH Bound, Transitive Codes, and Dual-Distance Locality

`PaperLib.InformationTheory.LocallyRepairableCode.CyclicBCH` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/LocallyRepairableCode/CyclicBCH.lean) · 16 public theorems · 2 definitions · 537 lines

This module establishes reciprocal permutation equivalence for cyclic codes and their Euclidean duals, the Bose--Chaudhuri--Hocquenghem consecutive-root lower bound on Hamming weight and minimum distance, automorphism-transitive linear codes, and dual-distance locality ($d^{\perp} \le r + 1$ implies locality $r$).

**Main declarations**

- `TauCeti.revCoordPerm`, `TauCeti.isPermutationEquivalent_cyclicCodeOfGenPoly_reverse`, `TauCeti.isPermutationEquivalent_euclideanDual_cyclicCodeOfGenPoly`, `TauCeti.hammingMinDist_euclideanDual_cyclicCodeOfGenPoly`: reciprocal permutation equivalence and Euclidean dual distance identity.
- `TauCeti.det_pow_eq_zero_of_mem_cyclicCodeOfGenPoly`, `TauCeti.le_hammingNorm_of_consecutive_roots_of_mem_cyclicCodeOfGenPoly`, `TauCeti.bch_le_hammingMinDist_cyclicCodeOfGenPoly`: the BCH consecutive-root bound.
- `TauCeti.IsTransitiveCode`, `TauCeti.IsCyclicCode.isTransitiveCode`, `TauCeti.IsTransitiveCode.hasLocality_of_euclideanDual_hammingMinDist_le`, `TauCeti.hasLocality_cyclicCodeOfGenPoly_of_hammingNorm_checkPoly`: transitive codes and dual-distance locality.

**Literature-linked results**

- *theorem, close match* — Reciprocal equivalence of cyclic and Euclidean-dual cyclic codes, transitivity of cyclic codes, and dual-distance locality d^⊥ ≤ r + 1 ⇒ locality r. (12 declarations; Tamo & Barg 2014)
- *theorem, close match* — Vandermonde determinant non-vanishing and the Bose-Chaudhuri-Hocquenghem consecutive-root lower bound on cyclic code minimum Hamming distance. (4 declarations; Bose & Ray-Chaudhuri 1960)

**Sources**: [Tamo & Barg 2014](https://doi.org/10.1109/tit.2014.2321280), *A Family of Optimal Locally Recoverable Codes*; [Bose & Ray-Chaudhuri 1960](https://doi.org/10.1016/s0019-9958(60)90287-4), *On a class of error correcting binary group codes*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*


### Disjoint Repair-Group Partitions for Optimal All-Symbol $(r, \delta)_a$ Codes

`PaperLib.InformationTheory.LocallyRepairableCode.DisjointPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/LocallyRepairableCode/DisjointPartition.lean) · 18 public theorems · 2 definitions · 1,200 lines

This module defines `InformationTheory.smallestPrimePowerAbove` (the smallest prime power $\ge x$), bridges Singleton-optimal $(r, 2)_a$ all-symbol locality with `TauCeti.IsOptimalLRC`, provides zero-extension and local-subcode dimension helpers, and proves that any optimal $(r, \delta)_a$ linear code with $r \ge 1$, $\delta \ge 2$, $n = m(r + \delta - 1)$, $k = u r$, $u \ge 2$, and $m \ge u + 1$ admits a partition of its coordinates into $m$ pairwise disjoint $(r, \delta)$-local repair groups of cardinality $r + \delta - 1$.

**Main declarations**

- `InformationTheory.smallestPrimePowerAbove`, `InformationTheory.isPrimePow_smallestPrimePowerAbove`, `InformationTheory.le_smallestPrimePowerAbove`, `InformationTheory.smallestPrimePowerAbove_le_iff`, `InformationTheory.smallestPrimePowerAbove_mono`, `InformationTheory.isPrimePow_card_finiteField`: smallest prime power above a real threshold and its order-theoretic characterization.
- `InformationTheory.hasBoundedLocality_of_hasAllSymbolLocality`, `InformationTheory.isOptimalLRC_iff_isOptimalAllSymbolLocalCode`: equivalence between Singleton-optimal single-erasure LRCs and optimal $(r, 2)_a$ all-symbol local codes.
- `InformationTheory.extendZero`, `InformationTheory.mem_map_extendZero_puncture_iff`, `InformationTheory.finrank_iSup_of_pairwiseDisjoint_support`: zero-extension of punctured subcodes and direct-sum dimension of support-disjoint local parity subcodes.
- `InformationTheory.exists_disjoint_repair_partition_of_isOptimalAllSymbolLocalCode`: disjoint repair-group partition for divisible-parameter optimal $(r, \delta)_a$ codes.

**Literature-linked results**

- *theorem, close match* — Equivalence between Singleton-optimal LRC and optimal (r, 2)_a all-symbol local codes, pairwise-disjoint support dimension additivity, and existence of disjoint (r, δ)-repair-group partitions. (18 declarations; Guruswami, Xing & Yuan 2019)

**Sources**: [Guruswami, Xing & Yuan 2019](https://doi.org/10.1109/tit.2019.2891765), *How long can optimal locally repairable codes be?*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*


### Coordinate Repair Groups, Disjoint Repair Parity-Check Matrices, and Spread Counting

`PaperLib.InformationTheory.LocallyRepairableCode.DisjointRepairMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/LocallyRepairableCode/DisjointRepairMatrix.lean) · 25 public theorems · 4 definitions · 1,242 lines

This module bridges coordinate-recovery repair groups and disjoint repair-group partitions to `TauCeti.HasBoundedLocality` and `TauCeti.HasDisjointRepairGroups`, characterizes codes with disjoint repair groups via block-structured parity-check matrices up to monomial equivalence, proves the Guruswami--Xing--Yuan parameter identity and Xing--Yuan non-existence criterion, and provides finite-field spread cardinality specializations in `Fin m → F`.

**Main declarations**

- `InformationTheory.HasCoordinateRepairGroups`, `InformationTheory.hasCoordinateRepairGroups_iff_hasBoundedLocality`, `InformationTheory.hasCoordinateRepairGroups_iff_hasLocality`: explicit nonzero-coefficient coordinate recovery groups and their equivalence with bounded dual-check and block locality.
- `InformationTheory.HasDisjointLocalRepairGroups`, `InformationTheory.hasDisjointLocalRepairGroups_iff_hasDisjointRepairGroups`, `InformationTheory.isMonomialEquivalent_hasDisjointRepairGroups_iff`: partition into size-`(r + 1)` repair groups and monomial-equivalence invariance.
- `InformationTheory.disjointRepairParityMatrix`, `InformationTheory.disjointRepairParityMatrixFin`, `InformationTheory.hasDisjointRepairGroups_iff_monomialEquiv_disjointRepairMatrix`, `InformationTheory.hasDisjointRepairGroups_iff_monomialEquiv_disjointRepairMatrixFin`: canonical block parity-check matrix form for codes with disjoint repair groups.
- `InformationTheory.guruswami_xing_yuan_parameter_eq_iff`, `InformationTheory.not_isOptimalLRC_of_dvd_sub_two_sub`: parameter identity for divisible-length LRCs and non-existence of Singleton-optimal LRCs when `(r + 1) ∣ (d - 2 - r)`.
- `InformationTheory.exists_isSpread_fin_ncard_eq`, `InformationTheory.exists_two_spread_fin_four`: spread cardinality formulas on `Fin m → F` and `Fin 4 → F`.

**Literature-linked results**

- *theorem, close match* — Monomial-equivalence characterization via block-structured parity-check matrices, the Guruswami-Xing-Yuan parameter identity, and non-existence criteria for Singleton-optimal LRCs. (25 declarations; Guruswami, Xing & Yuan 2019)

**Sources**: [Guruswami, Xing & Yuan 2019](https://doi.org/10.1109/tit.2019.2891765), *How long can optimal locally repairable codes be?*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*; [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*


### Dual-Check Locality, Linear Locality Equivalence, and Disjoint Repair Groups

`PaperLib.InformationTheory.LocallyRepairableCode.DualCheckLocality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/LocallyRepairableCode/DualCheckLocality.lean) · 20 public theorems · 4 definitions · 401 lines

This module develops exact-weight $(r + 1)$ and bounded-weight $\le r + 1$ dual parity-check locality predicates, proves the exact equivalence between bounded dual-check locality (`TauCeti.HasBoundedLocality`) and coordinate recovery locality (`TauCeti.HasLocality`) on linear codes (bridging `TauCeti.IsSingletonOptimalLRC` and `TauCeti.IsOptimalLRC`), establishes pairwise-disjoint repair-group divisibility, and derives the bounded-dual-check Gopalan Singleton bound and consecutive-root BCH bound from `BlockLocality` and `CyclicBCH`.

**Main declarations**

- `TauCeti.IsLocallyRepairable`, `TauCeti.HasBoundedLocality`, `TauCeti.IsSingletonOptimalLRC`, `TauCeti.HasDisjointRepairGroups`: exact-weight $(r + 1)$ dual-check locality, bounded-weight $\le r + 1$ locality, Singleton-optimal LRCs, and pairwise-disjoint repair-group partitions.
- `TauCeti.LinearCode.hasBoundedLocality_iff_hasLocality`, `TauCeti.isSingletonOptimalLRC_iff_isOptimalLRC`: exact equivalence between bounded dual-check locality / Singleton-optimality and coordinate-recovery locality / `IsOptimalLRC` on linear codes.
- `TauCeti.hammingMinDist_add_finrank_add_ceil_le_of_hasBoundedLocality`, `TauCeti.hammingMinDist_le_singleton_lrc_bound`: the LRC Singleton-type bound $d + k + \lceil k / r \rceil \le n + 2$.
- `TauCeti.consecutive_roots_le_hammingMinDist_cyclicCodeOfGenPoly`: BCH consecutive-root bound on `TauCeti.cyclicCodeOfGenPoly` for natural-number starting exponents.

**Literature-linked results**

- *theorem, close match* — Exact equivalence between bounded dual-check locality and block coordinate locality on linear codes, disjoint repair-group divisibility (r + 1) | n, and the LRC Singleton-type bound. (19 declarations; Tamo & Barg 2014)
- *theorem, close match* — Consecutive-root BCH lower bound on minimum Hamming distance of cyclic codes. (1 declaration; Hocquenghem 1959)

**Sources**: [Tamo & Barg 2014](https://doi.org/10.1109/tit.2014.2321280), *A Family of Optimal Locally Recoverable Codes*; [Hocquenghem 1959](https://zbmath.org/?q=an:0090.34608), *Codes correcteurs d'erreurs*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*


### Minimal Field-Size Bound for Optimal All-Symbol $(r, \delta)_a$ Locally Repairable Codes

`PaperLib.InformationTheory.LocallyRepairableCode.FieldSizeBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/LocallyRepairableCode/FieldSizeBound.lean) · 5 public theorems · 3 definitions · 1,361 lines

This module establishes the Cai--Schwartz minimal field-size lower bound for optimal all-symbol $(r, \delta)_a$ locally repairable codes over finite fields (for both even and odd locality $r$) via partial spreads in quotients of the dual code, and specializes the bound to Singleton-optimal single-erasure LRCs (`TauCeti.IsOptimalLRC`).

**Main declarations**

- `InformationTheory.cai_schwartz_field_size_bound_even`, `InformationTheory.cai_schwartz_field_size_bound_odd`, `InformationTheory.cai_schwartz_field_size_bound`, `InformationTheory.cai_schwartz_field_size_bound_isOptimalLRC`: the Cai--Schwartz minimal field-size lower bound for optimal $(r, \delta)_a$ codes and its $\delta = 2$ specialization.

**Literature-linked results**

- *theorem, close match* — Cai-Schwartz minimal field-size lower bounds for optimal all-symbol (r, δ)_a locally repairable codes (for even and odd r) via partial spreads in dual quotients, δ = 2 specialization, and ternary tetracode witness. (5 declarations; Cai & Schwartz 2021)

**Sources**: [Cai & Schwartz 2021](https://doi.org/10.1109/tit.2020.3037268), *On optimal locally repairable codes and generalized sector-disk codes*; [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*


### Information-Locality Minimum-Distance Bound and High-Index Dual GHWs

`PaperLib.InformationTheory.LocallyRepairableCode.InfoLocality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/LocallyRepairableCode/InfoLocality.lean) · 25 public theorems · 4 definitions · 789 lines

This module defines $(\delta - 1)$-independent local parity families and their maximum count $a$, proves $\lceil k / r \rceil \le a$, establishes the Prakash--Kamath--Lalitha--Kumar minimum-distance bound $$d \le n - k + 1 - \left(\left\lceil \frac{k}{r} \right\rceil - 1\right)(\delta - 1)$$ for $(r, \delta)_i$ and $(r, \delta)_a$ codes (together with Gopalan's $\delta = 2$ specialization), and determines the top dual generalized Hamming weights of optimal $(r, \delta)_i$ codes.

**Main declarations**

- `TauCeti.IsIndepLocalFamily`, `TauCeti.maxIndepLocalCount`, `TauCeti.ceil_div_le_maxIndepLocalCount`: $(\delta - 1)$-independent local parity families and $\lceil k / r \rceil \le a$.
- `TauCeti.dual_ghw_index_lt_and_le_of_hasInfoLocality`, `TauCeti.hammingMinDist_le_localityBound_of_hasInfoLocality`, `TauCeti.hammingMinDist_le_localityBound_of_hasAllSymbolLocality`, `TauCeti.hammingMinDist_le_gopalan_bound_of_hasInfoLocality`: $(r, \delta)_i$ and $(r, \delta)_a$ minimum-distance bounds and Gopalan's $\delta = 2$ bound.
- `TauCeti.IsOptimalInfoLocalCode`, `TauCeti.IsOptimalAllSymbolLocalCode`, `TauCeti.le_hammingMinDist_of_isOptimalInfoLocalCode`, `TauCeti.generalizedHammingWeight_euclideanDual_eq_of_isOptimalInfoLocalCode`: optimal $(r, \delta)_i$ and $(r, \delta)_a$ codes, $\delta \le d_{\min}(C)$, and top dual GHWs.

**Literature-linked results**

- *theorem, close match* — Lower bound ⌈k/r⌉ ≤ a on independent local parity families and the minimum-distance bound d ≤ n - k + 1 - (⌈k/r⌉ - 1)(δ - 1) for (r, δ)_i and (r, δ)_a linear codes. (23 declarations; Rawat, Koyluoglu, Silberstein & Vishwanath 2014)
- *theorem, close match* — Dual generalized Hamming weight bounds under information locality and exact top dual generalized Hamming weights of optimal (r, δ)_i codes. (2 declarations; Wei 1991)

**Sources**: [Rawat, Koyluoglu, Silberstein & Vishwanath 2014](https://doi.org/10.1109/tit.2013.2288784), *Optimal Locally Repairable and Secure Codes for Distributed Storage Systems*; [Wei 1991](https://doi.org/10.1109/18.133259), *Generalized Hamming weights for linear codes*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*


### Maximally Recoverable Locally Repairable Codes

`PaperLib.InformationTheory.LocallyRepairableCode.MaximalRecoverability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/LocallyRepairableCode/MaximalRecoverability.lean) · 54 public theorems · 13 definitions · 1,471 lines

This module formalizes block-structured Maximally Recoverable Locally Repairable Codes (MR-LRCs) via their two-layer parity-check matrix $H = [\mathrm{diag}(A_0, \dots, A_{g-1}) ; B]$, correctable erasure patterns, parity-check column-independence and square-submatrix invertibility characterizations, the all-symbol $(r - a, a + 1)_a$ locality bridge, structural redundancy of local parity checks when $h \le (g - 1)(r - a)$, dimension and minimum-distance bounds, and concrete positive and negative witnesses over $\mathbb{F}_3$ and $\mathbb{F}_2$.

**Main declarations**

- `CodingTheory.lrcParityCheckMatrix`, `CodingTheory.lrcCode`: the block-diagonal local parity-check plus dense global parity-check matrix and its checked linear code.
- `TauCeti.LinearCode.IsCorrectableErasure`, `TauCeti.LinearCode.isCorrectableErasure_checkedBy_iff_linearIndepOn_col`, `TauCeti.LinearCode.isCorrectableErasure_checkedBy_finset_iff_linearIndependent`: linear erasure recoverability and its parity-check column-independence equivalence.
- `CodingTheory.IsLocalErasurePattern`, `CodingTheory.IsLocalErasureFinset`, `CodingTheory.IsBlockMRLRC`, `TauCeti.LinearCode.IsMRLRC`: canonical MR-LRC erasure patterns, block-structured MR-LRCs, and coordinate-partition-invariant MR-LRCs.
- `CodingTheory.isBlockMRLRC_iff_linearIndepOn_col`, `CodingTheory.isBlockMRLRC_iff_finset`, `CodingTheory.isBlockMRLRC_iff_isUnit_submatrix`: column-independence and square-submatrix invertibility / determinant characterizations of MR-LRCs, together with the local MDS characterization `CodingTheory.isMDS_checkedBy_of_forall_card_eq_linearIndependent`.
- `CodingTheory.hasAllSymbolLocality_lrcCode_of_puncture_ne_bot`, `CodingTheory.hasAllSymbolLocality_lrcCode_of_isBlockMRLRC`, `TauCeti.LinearCode.IsMRLRC.hasAllSymbolLocality`: the $(r - a, a + 1)_a$ all-symbol locality bridge.
- `CodingTheory.forall_card_eq_linearIndependent_of_forall_isLocalErasureFinset`, `CodingTheory.isBlockMRLRC_iff_forall_isLocalErasurePattern`: structural redundancy of local MDS checks under $h \le (g - 1)(r - a)$ and $a \le r$.
- `CodingTheory.finrank_lrcCode_of_isBlockMRLRC`, `CodingTheory.le_hammingMinDist_lrcCode_of_isBlockMRLRC`, `CodingTheory.hammingMinDist_lrcCode_eq_of_isBlockMRLRC_of_lt`: dimension and minimum-distance bounds and Singleton-type bound attainment for MR-LRCs.
- `CodingTheory.exists_isBlockMRLRC_zmod3`, `CodingTheory.exists_isMRLRC_zmod3`, `CodingTheory.exists_not_isBlockMRLRC_zmod2`: positive MR-LRC witness over $\mathbb{F}_3$ and negative witness over $\mathbb{F}_2$.

**Literature-linked results**

- *theorem, close match* — Block-row multiplication formulas and parity-check characterization of two-layer locally repairable codes. (13 declarations; Blaum, Hafner & Hetzler 2013)
- *theorem, close match* — Parity-check column-independence and square-submatrix invertibility characterizations of MR-LRCs, all-symbol (r - a, a + 1)_a locality, dimension and Singleton-type optimality, and F_3 / F_2 witnesses. (41 declarations; Gopalan, Huang, Jenkins & Yekhanin 2014)

**Sources**: [Blaum, Hafner & Hetzler 2013](https://doi.org/10.1109/tit.2013.2252395), *Partial-MDS codes and their application to RAID type of architectures*; [Gopalan, Huang, Jenkins & Yekhanin 2014](https://doi.org/10.1109/tit.2014.2332338), *Explicit maximally recoverable codes with locality*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*


