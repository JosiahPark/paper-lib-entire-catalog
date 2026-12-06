# Polymatroid

Area `PaperLib.Combinatorics.Polymatroid` of DeepMind's PaperLib: 21 modules, 1,309 public theorems, 196 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BasePolymatroid` | 90 | Signed Integer Base Polymatroids, Tight Lattices, and Herzog–Hibi Exchange |
| `Bases` | 31 | Polymatroid Discrete Bases, Matroid Bridge, and Slice Projections |
| `Basic` | 150 | Polymatroids, Minors, Direct Sums, and Isomorphisms |
| `Compression` | 63 | Polymatroid Compression, Decompression, and Minimal Excluded Minors |
| `DeletionContraction` | 57 | Slice Deletion–Contraction and Matroid Specialization of Polymatroid Tutte Polynomials |
| `Duality` | 38 | Polymatroid `k`-Duality |
| `Equiv` | 37 | Greedy Bases, Chain Tightness, and Ground-Set Bijection Pullbacks for Base Polymatroids |
| `ExteriorMaximal` | 51 | Exterior Polynomial Maximal Bounds and Fault-Tolerant Full-Rank Characterizations |
| `ExtremalCoeff` | 16 | Extremal Coefficients of Polymatroid Tutte, Interior, and Exterior Polynomials |
| `Geometry` | 118 | Polymatroid Geometry, Connectedness, and Simplification |
| `Hypergraphical` | 53 | Hypergraphical Polymatroids |
| `InducedMatroid` | 65 | Ground-Set Induced Matroids, Polymatroid Flats, and Defect |
| `MatroidMinor` | 88 | Parallel Elements, Simplification, Clones, and Minor-Closed Matroid Classes |
| `Monotonicity` | 66 | Linear Coefficients, Monotonicity, and No Internal Zeros for Interior and Exterior Polynomials |
| `NaturalClass` | 43 | Lifted Minor-Closed Polymatroid Classes |
| `NaturalDual` | 23 | Natural Duality for Finite Integer Polymatroids |
| `NaturalMatroid` | 84 | McDiarmid's Natural Matroid and `k`-Natural Matroid for Polymatroids |
| `NormTutte` | 92 | Normalized Polymatroid Tutte Invariant as Bivariate Laurent Polynomial and Rational Function |
| `Slice` | 45 | Coordinate Slices, Upper Truncations, Minors, and Bridges for Base Polymatroids |
| `SubspaceRealization` | 16 | Linear and Dual Subspace Realizations of Polymatroids |
| `Tutte` | 83 | Activities, Tight-Set Characterizations, and Tutte Polynomials of Base Polymatroids |

### Signed Integer Base Polymatroids, Tight Lattices, and Herzog–Hibi Exchange

`PaperLib.Combinatorics.Polymatroid.BasePolymatroid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Polymatroid/BasePolymatroid.lean) · 90 public theorems · 16 definitions · 1,388 lines

This module develops signed integer base polymatroids `BasePolymatroid α` on finite ground sets `E : Finset α` without requiring `[DecidableEq α]` on the carrier or core operations:

- **Signed rank functions and constructors**: `BasePolymatroid`, `BasePolymatroid.ext`, `BasePolymatroid.ofFinsetRank`, `BasePolymatroid.ofClassicalRank`, `BasePolymatroid.empty`, and `BasePolymatroid.uniformTop`.
- **Integer bases, tight sets, and greedy rank recovery**: `BasePolymatroid.IsBase`, `BasePolymatroid.minCoord`, `BasePolymatroid.maxCoord`, `BasePolymatroid.coordRange`, `BasePolymatroid.basesFinset`, `BasePolymatroid.IsTight`, uncrossing (`IsTight.union`, `IsTight.inter`), chain-tight base existence (`exists_isBase_isTight_chain`), and rank recovery `BasePolymatroid.rk_eq_sup'_sum`.
- **Elementary steps, Kálmán's step lemma, and Herzog–Hibi exchange**: `BasePolymatroid.elemStep`, `BasePolymatroid.exists_elemStep_of_not_isTight`, `BasePolymatroid.exists_isBase_apply_eq_iff_mem_coordRange`, `BasePolymatroid.IsBasePolymatroidSet`, `BasePolymatroid.isBasePolymatroidSet_basesFinset`, and `BasePolymatroid.ofBaseSet`.
- **Symmetries**: translation `BasePolymatroid.translate`, duality (`Neg`, `InvolutiveNeg`), and coordinate pushforward `BasePolymatroid.mapEquiv`.

**Main declarations**

- `BasePolymatroid`, `BasePolymatroid.ext`, `BasePolymatroid.ofFinsetRank`, `BasePolymatroid.ofClassicalRank`, `BasePolymatroid.empty`, `BasePolymatroid.uniformTop`.
- `BasePolymatroid.IsBase`, `BasePolymatroid.minCoord`, `BasePolymatroid.maxCoord`, `BasePolymatroid.coordRange`, `BasePolymatroid.basesFinset`, `BasePolymatroid.IsTight`, `BasePolymatroid.IsTight.union`, `BasePolymatroid.IsTight.inter`, `BasePolymatroid.exists_isBase_isTight_chain`, `BasePolymatroid.rk_eq_sup'_sum`, `BasePolymatroid.ext_basesFinset`.
- `BasePolymatroid.elemStep`, `BasePolymatroid.isBase_elemStep_iff`, `BasePolymatroid.exists_elemStep_of_not_isTight`, `BasePolymatroid.exists_isBase_apply_eq_iff_mem_coordRange`, `BasePolymatroid.IsBasePolymatroidSet`, `BasePolymatroid.isBasePolymatroidSet_basesFinset`, `BasePolymatroid.ofBaseSet`, `BasePolymatroid.exists_basePolymatroid_iff_isBasePolymatroidSet`.
- `BasePolymatroid.translate`, `BasePolymatroid.instNeg`, `BasePolymatroid.instInvolutiveNeg`, `BasePolymatroid.mapEquiv`.

**Literature-linked results**

- *theorem, exact match* — Lattice closure of tight subsets, nonemptiness and finiteness of integer base sets, Herzog-Hibi symmetric base-exchange equivalence, and rank recovery from integer bases. (90 declarations; Edmonds 2003; Herzog & Hibi 2002; Schrijver 2003)

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Edmonds 2003](https://doi.org/10.1007/3-540-36478-1_2), *Submodular Functions, Matroids, and Certain Polyhedra*; [Herzog & Hibi 2002](https://doi.org/10.1023/a:1021852421716), *Discrete Polymatroids*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*


### Polymatroid Discrete Bases, Matroid Bridge, and Slice Projections

`PaperLib.Combinatorics.Polymatroid.Bases` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Polymatroid/Bases.lean) · 31 public theorems · 4 definitions · 877 lines

Discrete base sets `Polymatroid.bases` and independence sets `Polymatroid.discreteSet` of finite integer polymatroids, their greedy realization and rank-supremum characterization, the minor, connectedness, and base-indicator bridge from finite matroids via `Polymatroid.ofMatroid`, and the slice-projection characterization of elementary `l`-compression bases above `Polymatroid.sliceMin`.

**Main declarations**

- `Polymatroid.discreteSet`, `Polymatroid.bases`: the discrete polymatroid `P.discreteSet` and discrete base set `P.bases` in `α → ℕ`, with finiteness, nonemptiness, greedy subset-rank attainment (`Polymatroid.exists_mem_bases_sum_eq_rk`), `sSup` rank formula (`Polymatroid.rk_eq_sSup_bases`), and base-set extensionality (`Polymatroid.eq_of_bases_eq`).
- `Polymatroid.ofMatroid_delete`, `Polymatroid.ofMatroid_contract`, `Polymatroid.ofMatroid_connected_iff`, `Polymatroid.ofMatroid_bases_iff`: compatibility of `ofMatroid` with deletion, contraction, connectedness, and `0`/`1`-indicator bases.
- `Polymatroid.sliceMin`, `Polymatroid.mem_lCompress_bases_iff`, `Polymatroid.mem_lCompress_bases_iff_update`, `Polymatroid.lCompress_eq_delete_of_sliceMin`: minimum base-slice coordinate and bijective slice-projection characterization of `l`-compression bases.

**Literature-linked results**

- *theorem, close match* — Rank-supremum recovery from discrete integer bases, indicator-vector specialization to matroid bases, and interaction with elementary polymatroid compressions. (30 declarations; Edmonds 2003; Herzog & Hibi 2002; Oxley 2011)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [Edmonds 2003](https://doi.org/10.1007/3-540-36478-1_2), *Submodular Functions, Matroids, and Certain Polyhedra*; [Herzog & Hibi 2002](https://doi.org/10.1023/a:1021852421716), *Discrete Polymatroids*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*


### Polymatroids, Minors, Direct Sums, and Isomorphisms

`PaperLib.Combinatorics.Polymatroid.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Polymatroid/Basic.lean) · 150 public theorems · 32 definitions · 1,158 lines

Finite integer polymatroids `Polymatroid α` on finite ground sets, `k`-polymatroids, canonical constructors (and the `1`-polymatroid / finite matroid equivalence), minors (`restrict`, `delete`, `contract`, `IsMinor`), direct sums, isomorphisms, minor-closed classes, and excluded minors.

**Main declarations**

- `Polymatroid`, `Polymatroid.ext`, `Polymatroid.r`, `Polymatroid.rk_mono`, `Polymatroid.rk_submod`, `Polymatroid.ofSetRank`, `Polymatroid.intRk`, `Polymatroid.ofIntRank`: finite integer polymatroids, core rank API, and integer-rank bridge.
- `Polymatroid.IsKPolymatroid`, `Polymatroid.IsKPolymatroid.rk_le_mul_ncard`: `k`-polymatroids and cardinality rank bounds.
- `Polymatroid.emptyOn`, `Polymatroid.singleton`, `Polymatroid.uniformOn`, `Polymatroid.ofMatroid`, `Polymatroid.toMatroid`, `Polymatroid.ofMatroid_toMatroid`, `Polymatroid.toMatroid_ofMatroid`, `Polymatroid.isKPolymatroid_one_iff`: canonical constructors and the equivalence between `1`-polymatroids and finite matroids.
- `Polymatroid.restrict`, `Polymatroid.delete`, `Polymatroid.contract`, `Polymatroid.delete_contract_comm`, `Polymatroid.IsMinor`, `Polymatroid.IsMinor.exists_delete_or_contract_of_ne`: minors, deletion/contraction commutation, and single-element proper-minor reduction.
- `Polymatroid.disjointSum`, `Polymatroid.sum`: internal and external direct sums.
- `Polymatroid.Iso`, `Polymatroid.IsIso`, `Polymatroid.HasIsoMinor`, `Polymatroid.IsMinorClosed`, `Polymatroid.IsExcludedMinor`, `Polymatroid.isExcludedMinor_iff_forall_elem`: isomorphisms, isomorphic minors, minor-closed classes, and excluded minors.

**Literature-linked results**

- *theorem, close match* — Submodularity and monotonicity laws, commutation of deletion and contraction minors, 1-polymatroid / matroid isomorphism equivalence, and minor-closed class properties. (150 declarations; Edmonds 2003; Oxley 2011; Herzog & Hibi 2002)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [Edmonds 2003](https://doi.org/10.1007/3-540-36478-1_2), *Submodular Functions, Matroids, and Certain Polyhedra*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Herzog & Hibi 2002](https://doi.org/10.1023/a:1021852421716), *Discrete Polymatroids*


### Polymatroid Compression, Decompression, and Minimal Excluded Minors

`PaperLib.Combinatorics.Polymatroid.Compression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Polymatroid/Compression.lean) · 63 public theorems · 9 definitions · 651 lines

Elementary `l`-compression `Polymatroid.lCompress` of a finite integer polymatroid by a ground element, its boundary identities (deletion at `l = 0` or rank `0`, contraction at rank `≤ l` or rank `1`), commutation with deletion, contraction, and isomorphism, the compression/decompression relations (`IsLCompression`, `IsCompression`, `IsLDecompression`, `IsDecompression`, `IsHighRankCompression`), compression-minimal excluded minors (`IsCompressionMinimalExcludedMinor`), and the well-founded compression descent / decompression induction principle.

**Main declarations**

- `Polymatroid.lCompress`: elementary `l`-compression on `P.E \ {e}` with rank `min (P.rk X + l) (P.rk (insert e X)) - min (P.rk {e}) l`.
- `Polymatroid.lCompress_zero`, `Polymatroid.lCompress_of_rk_le`, `Polymatroid.lCompress_of_rk_eq_zero`, `Polymatroid.lCompress_of_rk_eq_one`, `Polymatroid.lCompress_of_notMem`: boundary specializations.
- `Polymatroid.lCompress_delete_comm`, `Polymatroid.lCompress_contract_comm`, `Polymatroid.Iso.lCompress`: commutation with minors and isomorphisms.
- `Polymatroid.IsLCompression`, `Polymatroid.IsCompression`, `Polymatroid.IsLDecompression`, `Polymatroid.IsDecompression`, `Polymatroid.IsHighRankCompression`: compression relations.
- `Polymatroid.IsCompressionMinimalExcludedMinor`, `Polymatroid.IsExcludedMinorCompressionStep`, `Polymatroid.isExcludedMinor_compression_induction`, `Polymatroid.exists_reflTransGen_isCompressionMinimalExcludedMinor`: compression-minimal excluded minors and well-founded descent/induction.

**Literature-linked results**

- *theorem, close match* — Submodularity of l-compressed polymatroids, specialization to deletion and contraction at boundary thresholds, minor commutation, and excluded-minor compression induction. (63 declarations; Edmonds 2003; McDiarmid 1975; Geelen & Whittle 2001)

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Edmonds 2003](https://doi.org/10.1007/3-540-36478-1_2), *Submodular Functions, Matroids, and Certain Polyhedra*; [McDiarmid 1975](https://doi.org/10.1017/s0305004100051677), *Rado's theorem for polymatroids*; [Geelen & Whittle 2001](https://doi.org/10.1006/jctb.2001.2032), *Matroid 4-Connectivity: A Deletion–Contraction Theorem*


### Slice Deletion–Contraction and Matroid Specialization of Polymatroid Tutte Polynomials

`PaperLib.Combinatorics.Polymatroid.DeletionContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Polymatroid/DeletionContraction.lean) · 57 public theorems · 3 definitions · 1,376 lines

This module establishes the coordinate-slice deletion–contraction recurrences for the order-free polymatroid Tutte polynomial `BasePolymatroid.tuttePoly`, interior polynomial `BasePolymatroid.interiorPoly`, and exterior polynomial `BasePolymatroid.exteriorPoly` on signed integer base polymatroids `BasePolymatroid α`, together with the rational-function, polynomial, Laurent-polynomial, and coefficient specializations recovering the classical matroid Tutte polynomial `Matroid.tuttePoly` along `Matroid.toBasePolymatroid`.

**Main declarations**

- **Coordinate-slice helpers and degenerate deletion–contraction**: `BasePolymatroid.minCoord_mem_coordRange`, `BasePolymatroid.maxCoord_mem_coordRange`, `BasePolymatroid.mem_coordRange_of_mem_Ioo`, `BasePolymatroid.mem_coordRange_of_mem_Ioc`, `BasePolymatroid.mem_coordRange_of_mem_Ico`, `BasePolymatroid.slice_rk_singleton`, `BasePolymatroid.slice_minCoord_self`, `BasePolymatroid.slice_maxCoord_self`, `BasePolymatroid.eraseSlice_eq_slice_delete`, `BasePolymatroid.isBase_eraseSlice_iff`, `BasePolymatroid.delete_singleton_eq_contract_singleton_of_maxCoord_eq_minCoord`, `BasePolymatroid.tuttePoly_eq_mul_eraseSlice_of_maxCoord_eq_minCoord`, `BasePolymatroid.tuttePoly_eq_mul_delete_of_maxCoord_eq_minCoord`, `BasePolymatroid.tuttePoly_eq_mul_contract_of_maxCoord_eq_minCoord`, `BasePolymatroid.interiorPoly_eq_delete_of_maxCoord_eq_minCoord`, `BasePolymatroid.interiorPoly_eq_contract_of_maxCoord_eq_minCoord`, `BasePolymatroid.exteriorPoly_eq_delete_of_maxCoord_eq_minCoord`, `BasePolymatroid.exteriorPoly_eq_contract_of_maxCoord_eq_minCoord`.
- **Slice identities, non-degenerate deletion–contraction, and unconditional recurrences**: `BasePolymatroid.slice_tuttePoly`, `BasePolymatroid.slice_interiorPoly`, `BasePolymatroid.slice_exteriorPoly`, `BasePolymatroid.slice_minCoord_tuttePoly`, `BasePolymatroid.slice_maxCoord_tuttePoly`, `BasePolymatroid.slice_minCoord_interiorPoly`, `BasePolymatroid.slice_maxCoord_interiorPoly`, `BasePolymatroid.slice_minCoord_exteriorPoly`, `BasePolymatroid.slice_maxCoord_exteriorPoly`, `BasePolymatroid.tuttePoly_eq_of_minCoord_lt_maxCoord`, `BasePolymatroid.tuttePoly_eq_of_maxCoord_sub_minCoord_eq_one`, `BasePolymatroid.interiorPoly_eq_of_minCoord_lt_maxCoord`, `BasePolymatroid.interiorPoly_eq_of_maxCoord_sub_minCoord_eq_one`, `BasePolymatroid.exteriorPoly_eq_of_minCoord_lt_maxCoord`, `BasePolymatroid.exteriorPoly_eq_of_maxCoord_sub_minCoord_eq_one`, `BasePolymatroid.interiorPoly_eq_delete_add_sum`, `BasePolymatroid.exteriorPoly_eq_contract_add_sum`.
- **Matroid Tutte polynomial specialization**: `Matroid.toBasePolymatroid_delete`, `Matroid.toBasePolymatroid_deleteElem`, `Matroid.toBasePolymatroid_contract`, `Matroid.toBasePolymatroid_contractElem`, `Matroid.dual_toBasePolymatroid`, `Matroid.dual_toBasePolymatroid_interiorPoly`, `Matroid.dual_toBasePolymatroid_exteriorPoly`, `Matroid.aeval_tuttePoly_eq_toBasePolymatroid`, `Matroid.tuttePoly_fractionRing_denoms_ne_zero`, `Matroid.tuttePoly_eq_toBasePolymatroid_tuttePoly`, `Matroid.tuttePoly_fractionRing_rat_denoms_ne_zero`, `Matroid.tuttePoly_eq_toBasePolymatroid_tuttePoly_rat`, `Matroid.X_pow_rank_mul_aeval_one_X_tuttePoly`, `Matroid.X_pow_corank_mul_aeval_X_one_tuttePoly`, `Matroid.toLaurent_exteriorPoly_toBasePolymatroid`, `Matroid.toLaurent_interiorPoly_toBasePolymatroid`, `Matroid.toLaurent_aeval_one_X_tuttePoly_apply`, `Matroid.toLaurent_aeval_X_one_tuttePoly_apply`, `Matroid.coeff_aeval_one_X_tuttePoly_eq_coeff_exteriorPoly`, `Matroid.coeff_aeval_X_one_tuttePoly_eq_coeff_interiorPoly`, `Matroid.natDegree_exteriorPoly_toBasePolymatroid_le`, `Matroid.natDegree_interiorPoly_toBasePolymatroid_le`.

**Literature-linked results**

- *theorem, exact match* — Coordinate-slice deletion-contraction recurrences for polymatroid Tutte, interior, and exterior polynomials, and specialization to the classical matroid Tutte polynomial. (57 declarations; Bernardi, Kálmán & Postnikov 2022; Herzog & Hibi 2002; Edmonds 2003)

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Bernardi, Kálmán & Postnikov 2022](https://doi.org/10.1016/j.aim.2022.108355), *Universal Tutte polynomial*; [Herzog & Hibi 2002](https://doi.org/10.1023/a:1021852421716), *Discrete Polymatroids*; [Edmonds 2003](https://doi.org/10.1007/3-540-36478-1_2), *Submodular Functions, Matroids, and Certain Polyhedra*


### Polymatroid `k`-Duality

`PaperLib.Combinatorics.Polymatroid.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Polymatroid/Duality.lean) · 38 public theorems · 5 definitions · 789 lines

The `k`-dual `P.kDual hP` of a `k`-polymatroid `P`, its involutivity, compatibility with matroid duality (`k = 1`), deletion/contraction swap, minor and direct-sum compatibility, isomorphism transfer, self-`k`-duality and identical self-`k`-duality, excluded-minor closure under `k`-duality, and Whittle's uniqueness theorem characterizing `k`-duality as the unique involution on `k`-polymatroids swapping single-element deletion and contraction.

**Main declarations**

- `Polymatroid.kDual`: the `k`-dual polymatroid of a `k`-polymatroid `P`, with rank `X ↦ k * (X ∩ P.E).ncard + P.rk (P.E \ X) - P.r`.
- `Polymatroid.kDual_kDual`: involutivity of `k`-duality.
- `Polymatroid.kDual_ofMatroid`: agreement of `1`-duality with `Matroid.dual`.
- `Polymatroid.kDual_delete`, `Polymatroid.kDual_contract`, `Polymatroid.IsMinor.kDual`, `Polymatroid.kDual_isMinor_iff`, `Polymatroid.kDual_disjointSum`, `Polymatroid.kDual_sum`: deletion/contraction swap and compatibility with minors and direct sums.
- `Polymatroid.Iso.kDual`, `Polymatroid.IsIso.kDual`, `Polymatroid.isIso_kDual_iff`: isomorphism transfer for `k`-duality.
- `Polymatroid.IsSelfKDual`, `Polymatroid.IsIdenticallySelfKDual`: self-`k`-duality and identical self-`k`-duality predicates and their isomorphism invariance.
- `Polymatroid.IsExcludedMinor.kDual`: `k`-duality preserves excluded minors of `k`-dual-closed classes.
- `Polymatroid.kDual_unique`: Whittle's uniqueness theorem for `k`-duality.

**Literature-linked results**

- *theorem, close match* — Involutivity of polymatroid k-duality, compatibility with classical matroid duality at k = 1, swap of deletion and contraction under k-duality, and closure of excluded minors. (38 declarations; Edmonds 2003; Oxley 2011; Herzog & Hibi 2002)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [Edmonds 2003](https://doi.org/10.1007/3-540-36478-1_2), *Submodular Functions, Matroids, and Certain Polyhedra*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Herzog & Hibi 2002](https://doi.org/10.1023/a:1021852421716), *Discrete Polymatroids*


### Greedy Bases, Chain Tightness, and Ground-Set Bijection Pullbacks for Base Polymatroids

`PaperLib.Combinatorics.Polymatroid.Equiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Polymatroid/Equiv.lean) · 37 public theorems · 5 definitions · 780 lines

Flags: 2 formalization caveats

This module develops Edmonds' `<`-greedy integer base, simultaneous tightness along arbitrary-length monotone chains of subsets, and ground-set bijection pullbacks `BasePolymatroid.comapOn` for signed integer base polymatroids without requiring a global equivalence between ambient types:

- **Edmonds' `<`-greedy base and chain tightness**: `BasePolymatroid.greedyBase`, downward-closed and prefix-filter tightness, zero internal inactivity characterization, and arbitrary-length monotone chain tightness `BasePolymatroid.exists_isBase_forall_isTight_chain`.
- **Ground-set bijection pullbacks**: `BasePolymatroid.comapVec`, `BasePolymatroid.comapImage`, and `BasePolymatroid.comapOn` transporting `P : BasePolymatroid β` along `w : ↥E' ≃ ↥P.E` onto `E' : Finset α`, together with rank, base-set, and Tutte/interior/exterior polynomial invariance (`comapOn_tuttePoly`, `comapOn_interiorPoly`, `comapOn_exteriorPoly`).
- **Isomorphism bridge and witnesses**: Tutte/interior/exterior invariance under `Polymatroid.Iso` and `Polymatroid.IsIso`, plus `[Nontrivial]` separating witnesses.

**Main declarations**

- `BasePolymatroid.greedyBase`, `BasePolymatroid.isBase_greedyBase`, `BasePolymatroid.isTight_greedyBase_of_downward`, `BasePolymatroid.isTight_greedyBase_filter_le`, `BasePolymatroid.isTight_greedyBase_filter_lt`, `BasePolymatroid.intInact_greedyBase`, `BasePolymatroid.exists_isBase_forall_isTight_chain`.
- `BasePolymatroid.comapVec`, `BasePolymatroid.comapImage`, `BasePolymatroid.comapOn`, `BasePolymatroid.comapOn_E`, `BasePolymatroid.comapOn_rk_of_subset`, `BasePolymatroid.isBase_comapOn_iff`, `BasePolymatroid.isBase_comapOn_iff_exists`, `BasePolymatroid.comapOn_basesFinset`, `BasePolymatroid.comapOn_tuttePoly`, `BasePolymatroid.comapOn_interiorPoly`, `BasePolymatroid.comapOn_exteriorPoly`.
- `Polymatroid.Iso.toBasePolymatroid_tuttePoly_eq`, `Polymatroid.IsIso.toBasePolymatroid_tuttePoly_eq`, `BasePolymatroid.exists_greedyBase_ne_and_chain_isTight`, `BasePolymatroid.exists_comapOn_ne_and_tuttePoly_eq`.

**Literature-linked results**

- *theorem, close match* — Proof that Edmonds' greedy vector is an integer base tight along all initial segments, chain-tight base existence, and isomorphism invariance of polymatroid Tutte polynomials. (37 declarations; Edmonds 2003; Schrijver 2003; Bernardi, Kálmán & Postnikov 2022)

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Edmonds 2003](https://doi.org/10.1007/3-540-36478-1_2), *Submodular Functions, Matroids, and Certain Polyhedra*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [Bernardi, Kálmán & Postnikov 2022](https://doi.org/10.1016/j.aim.2022.108355), *Universal Tutte polynomial*


### Exterior Polynomial Maximal Bounds and Fault-Tolerant Full-Rank Characterizations

`PaperLib.Combinatorics.Polymatroid.ExteriorMaximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Polymatroid/ExteriorMaximal.lean) · 51 public theorems · 1 definitions · 1,277 lines

This module establishes the explicit generalized-binomial coefficient formulas for the Kálmán exterior polynomial on uniform top-rank polymatroids, together with the universal coefficientwise upper bound and $k$-fault-tolerant full-rank equality characterization for nonnegative integer base polymatroids:

- **Uniform top-rank exterior polynomial**: for `uniformTop E d hd` (`0 ≤ d`), `(uniformTop E d hd).exteriorPoly.coeff i = Ring.choose (d + i - 1) i` for `i < E.card` and `0` for `E.card ≤ i` (`E.Nonempty`), yielding explicit polynomial expansion, stars-and-bars base count, full-ground-rank signed polymatroid formulas (`2 ≤ P.E.card → 0 ≤ P.rk P.E`), and dual interior polynomial formulas when all proper subsets have rank `0`.
- **Nonnegative base polymatroids (`BasePolymatroid.IsNonneg`)**: equivalence with `Monotone P.rk` and `∀ t ∈ P.E, 0 ≤ P.minCoord t`, closure under deletion, contraction, minors, projected slices, and nonnegative translation, inclusion in `uniformTop`, and universal upper bound `P.exteriorPoly.coeff i ≤ Ring.choose (P.rk P.E + i - 1) i`.
- **Fault-tolerant full-rank characterizations & `k ≤ P.E.card` sharpness**: for `P.IsNonneg`, `∀ i ≤ k, P.exteriorPoly.coeff i = Ring.choose (P.rk P.E + i - 1) i` holds iff `∀ J ⊆ P.E, J.card ≤ k → P.rk (P.E \ J) = P.rk P.E` (and for `k ≤ P.E.card`, iff `∀ J ⊆ P.E, J.card = k → P.rk (P.E \ J) = P.rk P.E`), whereas for `P.E.card < k` and `1 ≤ P.rk P.E` the exact-size condition holds vacuously while degree-`P.E.card` equality fails.
- **Redundant non-loop positivity & sharpness**: for `P.IsNonneg`, if `J ⊆ P.E` satisfies `P.rk (P.E \ J) = P.rk P.E` and `∀ e ∈ J, 1 ≤ P.rk {e}`, then `0 < P.exteriorPoly.coeff i` for all `i ≤ J.card` (`IsNonneg.coeff_exteriorPoly_pos_of_rk_sdiff_eq`, `IsNonneg.coeff_exteriorPoly_pos_of_rk_eq`); unconditionally on signed polymatroids, `0 < P.exteriorPoly.coeff 1 ↔ ∃ e ∈ P.E, P.rk P.E < P.rk (P.E \ {e}) + P.rk {e}` (`coeff_one_exteriorPoly_pos_iff`), together with `2`-element and `3`-element sharpness and converse-failure witnesses.

**Main declarations**

- `BasePolymatroid.isBase_uniformTop_iff`, `BasePolymatroid.coeff_uniformTop_exteriorPoly_of_lt`, `BasePolymatroid.coeff_uniformTop_exteriorPoly`, `BasePolymatroid.uniformTop_exteriorPoly`, `BasePolymatroid.card_uniformTop_basesFinset`, `BasePolymatroid.rk_ground_nonneg_of_rk_eq_ground`, `BasePolymatroid.eq_uniformTop_of_rk_eq_ground`, `BasePolymatroid.coeff_exteriorPoly_of_rk_eq_ground`, `BasePolymatroid.coeff_interiorPoly_of_rk_ssubset_eq_zero`.
- `BasePolymatroid.IsNonneg`, `BasePolymatroid.isNonneg_iff_monotone_rk`, `BasePolymatroid.isNonneg_iff_minCoord_nonneg`, `BasePolymatroid.IsNonneg.basesFinset_subset_uniformTop`, `BasePolymatroid.IsNonneg.coeff_exteriorPoly_le_choose`, `BasePolymatroid.exists_isNonneg_and_not_isNonneg`.
- `BasePolymatroid.IsNonneg.forall_coeff_exteriorPoly_eq_choose_iff`, `BasePolymatroid.IsNonneg.forall_coeff_exteriorPoly_eq_choose_iff_of_card_le`, `BasePolymatroid.IsNonneg.forall_coeff_exteriorPoly_eq_choose_iff_of_le`, `BasePolymatroid.IsNonneg.forall_coeff_exteriorPoly_eq_choose_iff_of_card_eq`.
- `BasePolymatroid.IsNonneg.coeff_exteriorPoly_pos_of_rk_eq`, `BasePolymatroid.IsNonneg.sub_card_le_natDegree_exteriorPoly_of_rk_eq`, `BasePolymatroid.IsNonneg.coeff_exteriorPoly_pos_of_rk_sdiff_eq`, `BasePolymatroid.IsNonneg.card_le_natDegree_exteriorPoly_of_rk_sdiff_eq`, `BasePolymatroid.coeff_one_exteriorPoly_pos_iff`, `BasePolymatroid.exists_isNonneg_redundant_pos_sharpness`, `BasePolymatroid.exists_fin3_isNonneg_coeff_two_pos_not_rk_sdiff_eq`.
- `BasePolymatroid.coeff_exteriorPoly_card_lt_choose_of_rk_pos`, `BasePolymatroid.vacuous_sdiff_and_not_forall_coeff_exteriorPoly_eq_choose`, `BasePolymatroid.exists_isNonneg_card_one_vacuous_two_and_coeff_one_ne_choose`, `BasePolymatroid.exists_isNonneg_card_two_vacuous_three_and_coeff_two_ne_choose`, `BasePolymatroid.exists_isNonneg_coeff_one_eq_choose_and_lt_choose`.
- `Polymatroid.toBasePolymatroid_isNonneg`, `Polymatroid.coeff_exteriorPoly_toBasePolymatroid_of_rk_eq_r`, `Polymatroid.coeff_exteriorPoly_toBasePolymatroid_le_choose`, `Polymatroid.forall_coeff_exteriorPoly_toBasePolymatroid_eq_choose_iff_of_le`, `Polymatroid.forall_coeff_exteriorPoly_toBasePolymatroid_eq_choose_iff`, `Polymatroid.coeff_exteriorPoly_toBasePolymatroid_pos_of_rk_sdiff_eq`.

**Literature-linked results**

- *theorem, close match* — Binomial-coefficient formulas on uniform top-rank polymatroids, universal coefficientwise upper bounds for exterior polynomials, and k-fault-tolerant full-rank characterizations. (51 declarations; Bernardi, Kálmán & Postnikov 2022; Herzog & Hibi 2002; Edmonds 2003)

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Edmonds 2003](https://doi.org/10.1007/3-540-36478-1_2), *Submodular Functions, Matroids, and Certain Polyhedra*; [Bernardi, Kálmán & Postnikov 2022](https://doi.org/10.1016/j.aim.2022.108355), *Universal Tutte polynomial*; [Herzog & Hibi 2002](https://doi.org/10.1023/a:1021852421716), *Discrete Polymatroids*


### Extremal Coefficients of Polymatroid Tutte, Interior, and Exterior Polynomials

`PaperLib.Combinatorics.Polymatroid.ExtremalCoeff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Polymatroid/ExtremalCoeff.lean) · 16 public theorems · 2 definitions · 996 lines

This module establishes closed-form formulas for the top-degree, sub-top-degree, and codimension-`2` coefficients of the bivariate polymatroid Tutte polynomial `BasePolymatroid.tuttePoly`, together with the degree-`2` specializations of the interior polynomial `BasePolymatroid.interiorPoly` and exterior polynomial `BasePolymatroid.exteriorPoly` on signed integer base polymatroids `BasePolymatroid α`:

- **Total-degree vanishing and universal top-degree coefficients**: every monomial `x^r y^s` in `P.tuttePoly` has `r + s ≤ P.E.card` (`BasePolymatroid.coeff_tuttePoly_eq_zero_of_lt_add`, `BasePolymatroid.coeff_tuttePoly_eq_zero_of_card_lt`), and its homogeneous top-degree part equals `(x + y) ^ P.E.card`, giving `[x^k y^{n - k}] 𝒯_P(x, y) = n.choose k` independently of `P` (`BasePolymatroid.coeff_tuttePoly_of_add_eq_card`, `BasePolymatroid.coeff_tuttePoly_top`).
- **Sub-top-degree coefficients (`r + s = |E| - 1`)**: closed-form expansion of `[x^{n - k} y^{k - 1}] 𝒯_P(x, y)` in terms of subset-rank sums over `P.E.powersetCard (k - 1)` and `P.E.powersetCard k` (`BasePolymatroid.coeff_tuttePoly_subTop`, `BasePolymatroid.coeff_tuttePoly_of_add_eq_card_sub_one`) and pure specializations at `y^0` and `x^0` (`BasePolymatroid.coeff_tuttePoly_card_sub_one_zero`, `BasePolymatroid.coeff_tuttePoly_zero_card_sub_one`).
- **Codimension-`2` pure coefficients and quadratic interior/exterior coefficients**: generalized binomial (`Ring.choose · 2`) formulas over `P.E` and `P.E.powersetCard 2` for `[x^{n - 2} y^0] 𝒯_P(x, y)` (`BasePolymatroid.coeff_tuttePoly_card_sub_two_zero`), `[x^0 y^{n - 2}] 𝒯_P(x, y)` (`BasePolymatroid.coeff_tuttePoly_zero_card_sub_two`), `[x^{n - 2}] 𝒯_P(x, 1) = [x^2] I_P(x)` (`BasePolymatroid.coeff_aeval_X_one_tuttePoly_card_sub_two`, `BasePolymatroid.coeff_two_interiorPoly`), and `[y^{n - 2}] 𝒯_P(1, y) = [y^2] X_P(y)` (`BasePolymatroid.coeff_aeval_one_X_tuttePoly_card_sub_two`, `BasePolymatroid.coeff_two_exteriorPoly`), together with sign and asymmetry witnesses (`BasePolymatroid.exists_neg_coeff_tuttePoly_card_sub_two_zero`, `BasePolymatroid.uniformTop_fin_three_coeff_two`).

**Main declarations**

- **Total-degree vanishing and top-degree coefficients**: `BasePolymatroid.coeff_tuttePoly_eq_zero_of_lt_add`, `BasePolymatroid.coeff_tuttePoly_eq_zero_of_card_lt`, `BasePolymatroid.coeff_tuttePoly_of_add_eq_card`, `BasePolymatroid.coeff_tuttePoly_top`.
- **Sub-top-degree coefficients**: `BasePolymatroid.coeff_tuttePoly_subTop`, `BasePolymatroid.coeff_tuttePoly_of_add_eq_card_sub_one`, `BasePolymatroid.coeff_tuttePoly_card_sub_one_zero`, `BasePolymatroid.coeff_tuttePoly_zero_card_sub_one`.
- **Codimension-`2` coefficients and interior/exterior specializations**: `BasePolymatroid.coeff_tuttePoly_card_sub_two_zero`, `BasePolymatroid.coeff_tuttePoly_zero_card_sub_two`, `BasePolymatroid.coeff_aeval_X_one_tuttePoly_card_sub_two`, `BasePolymatroid.coeff_aeval_one_X_tuttePoly_card_sub_two`, `BasePolymatroid.coeff_two_interiorPoly`, `BasePolymatroid.coeff_two_exteriorPoly`, `BasePolymatroid.exists_neg_coeff_tuttePoly_card_sub_two_zero`, `BasePolymatroid.uniformTop_fin_three_coeff_two`.

**Literature-linked results**

- *theorem, close match* — Closed-form top-degree, sub-top-degree, and codimension-two coefficient formulas for polymatroid Tutte, interior, and exterior polynomials. (16 declarations; Bernardi, Kálmán & Postnikov 2022; Edmonds 2003)

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Bernardi, Kálmán & Postnikov 2022](https://doi.org/10.1016/j.aim.2022.108355), *Universal Tutte polynomial*; [Edmonds 2003](https://doi.org/10.1007/3-540-36478-1_2), *Submodular Functions, Matroids, and Certain Polyhedra*


### Polymatroid Geometry, Connectedness, and Simplification

`PaperLib.Combinatorics.Polymatroid.Geometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Polymatroid/Geometry.lean) · 118 public theorems · 20 definitions · 1,113 lines

Geometric element predicates and relations (`IsLoop`, `IsPoint`, `IsLine`, `IsPlane`, `Parallel`, `Collinear`, `Coplanar`, `Skew`, `LiesOn`), the closure operator `closure`, connectedness `Connected` and finite indexed direct sums `biUnionSum`, and simple polymatroids `Simple` with the canonical simplification `simplify` ($S(\rho)$).

**Main declarations**

- `Polymatroid.IsLoop`, `Polymatroid.IsPoint`, `Polymatroid.IsLine`, `Polymatroid.IsPlane`, `Polymatroid.Parallel`, `Polymatroid.Collinear`, `Polymatroid.Coplanar`, `Polymatroid.Skew`, `Polymatroid.LiesOn`: geometric element predicates, relations, and isomorphism invariance.
- `Polymatroid.closure`, `Polymatroid.closure_mono`, `Polymatroid.rk_closure`, `Polymatroid.closure_closure`, `Polymatroid.Iso.closure_image`: the polymatroid closure operator and its equivariance.
- `Polymatroid.Connected`, `Polymatroid.connected_iff_forall_r_lt_rk_add_rk_compl`, `Polymatroid.disjointSumIsoSum`, `Polymatroid.connected_iff_not_exists_sum`, `Polymatroid.biUnionSum`: connectedness, rank-splitting characterization, and finite indexed direct sums.
- `Polymatroid.Simple`, `Polymatroid.simplify`, `Polymatroid.simplify_simple`, `Polymatroid.simplify_r`, `Polymatroid.simplify_eq_self_iff`, `Polymatroid.Iso.simplify`, `Polymatroid.Iso.simplify_isIso`: simple polymatroids and canonical simplification.

**Literature-linked results**

- *theorem, close match* — Closure-operator axioms, direct-sum separator characterization of polymatroid connectedness, and simplification properties on finite integer polymatroids. (118 declarations; Oxley 2011; Edmonds 2003; Geelen & Whittle 2001)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Edmonds 2003](https://doi.org/10.1007/3-540-36478-1_2), *Submodular Functions, Matroids, and Certain Polyhedra*; [Geelen & Whittle 2001](https://doi.org/10.1006/jctb.2001.2032), *Matroid 4-Connectivity: A Deletion–Contraction Theorem*


### Hypergraphical Polymatroids

`PaperLib.Combinatorics.Polymatroid.Hypergraphical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Polymatroid/Hypergraphical.lean) · 53 public theorems · 9 definitions · 1,237 lines

Hypergraphical polymatroids associated with edge-indexed finite multi-hypergraphs `MultiHypergraph V E`, their rank identities, edge deletion and contraction realization on multi-hypergraphs, closure of the class `Polymatroid.IsHypergraphical` under isomorphism and polymatroid minors, and a three-line rank-four obstruction showing that the uniform `(2, 4)`-polymatroid on three elements is not hypergraphical.

**Main declarations**

- `MultiHypergraph.toHypergraph`, `MultiHypergraph.edgeSub`, `MultiHypergraph.edgeCompCount`, `MultiHypergraph.toPolymatroid`, `MultiHypergraph.toPolymatroid_ground`, `MultiHypergraph.toPolymatroid_rk`, `MultiHypergraph.toPolymatroid_rk_add_edgeCompCount`, `MultiHypergraph.toPolymatroid_r`, `MultiHypergraph.toPolymatroid_rk_singleton_of_mem`, `MultiHypergraph.toPolymatroid_rk_singleton_add_one`, `MultiHypergraph.contract_toPolymatroid_of_injOn`: the hypergraphical polymatroid `H.toPolymatroid` with rank `|V(H)| - c(H[S])` and its vertex-relabeling invariance.
- `MultiHypergraph.deleteEdges`, `MultiHypergraph.deleteEdge`, `MultiHypergraph.contractRel`, `MultiHypergraph.contractEdge`, `MultiHypergraph.deleteEdges_toPolymatroid`, `MultiHypergraph.deleteEdge_toPolymatroid`, `MultiHypergraph.contractEdge_toPolymatroid`: edge deletion and hyperedge vertex-identification contraction realizing polymatroid deletion and single-element contraction.
- `Polymatroid.IsHypergraphical`, `Polymatroid.isHypergraphical_toPolymatroid`, `Polymatroid.Iso.isHypergraphical_iff`, `Polymatroid.IsIso.isHypergraphical_iff`, `Polymatroid.IsHypergraphical.delete`, `Polymatroid.IsHypergraphical.contract_singleton`, `Polymatroid.IsHypergraphical.contract`, `Polymatroid.IsHypergraphical.isMinor`: the class of hypergraphical polymatroids, its invariance under isomorphism and vertex-type transfer, and its closure under polymatroid minors.
- `Polymatroid.not_isHypergraphical_of_three_lines`, `Polymatroid.exists_toPolymatroid_connected`, `Polymatroid.exists_not_isHypergraphical_of_three_ne`, `Polymatroid.exists_three_elem_not_isHypergraphical`: three-line obstruction and non-vacuity / non-tautology witnesses.

**Literature-linked results**

- *theorem, close match* — Submodularity of hypergraphical rank, realization of polymatroid deletion and contraction by multi-hypergraph operations, minor-closedness, and non-hypergraphical 3-line obstructions. (53 declarations; Edmonds 2003; Herzog & Hibi 2002; Bernardi, Kálmán & Postnikov 2022)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [Edmonds 2003](https://doi.org/10.1007/3-540-36478-1_2), *Submodular Functions, Matroids, and Certain Polyhedra*; [Herzog & Hibi 2002](https://doi.org/10.1023/a:1021852421716), *Discrete Polymatroids*; [Bernardi, Kálmán & Postnikov 2022](https://doi.org/10.1016/j.aim.2022.108355), *Universal Tutte polynomial*


### Ground-Set Induced Matroids, Polymatroid Flats, and Defect

`PaperLib.Combinatorics.Polymatroid.InducedMatroid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Polymatroid/InducedMatroid.lean) · 65 public theorems · 7 definitions · 726 lines

Greatest-equal-rank closure characterizations of matroid and polymatroid closure, the finite complete lattice `Polymatroid.Flat` of bundled polymatroid flats, the Sims–Bonin–de Mier cyclic-flat rank formula and contraction cyclic-core identity for matroids, polymatroid defect `Polymatroid.defect`, and the ground-set induced matroid `Polymatroid.inducedMatroid` with its rank, defect-independence, loop, minor, and isomorphism APIs.

**Main declarations**

- `Matroid.isGreatest_closure_of_finite`, `Polymatroid.isGreatest_closure`, `Polymatroid.IsFlat`, `Polymatroid.Flat`: greatest-equal-rank closure characterizations and the finite complete lattice of polymatroid flats.
- `Matroid.rk_le_rk_add_ncard_sdiff_of_isCyclicFlat`, `Matroid.exists_isCyclicFlat_rk_eq`, `Matroid.rk_eq_sInf_cyclicFlat`, `Matroid.contract_restrict_cyclicCore`: Sims–Bonin–de Mier cyclic-flat rank formula and contraction cyclic-core compatibility.
- `Polymatroid.defect`, `Polymatroid.defect_inter_add_defect_union_le`, `Polymatroid.defect_union_eq`, `Polymatroid.contract_defect_of_subset`, `Polymatroid.contract_defect_sdiff`: integer polymatroid defect, submodularity, and minor formulas.
- `Polymatroid.inducedMatroid`, `Polymatroid.inducedMatroid_rk_eq_sInf`, `Polymatroid.inducedMatroid_indep_iff`, `Polymatroid.restrict_inducedMatroid`, `Polymatroid.delete_inducedMatroid`, `Polymatroid.contract_inducedMatroid_of_rk_eq`, `Polymatroid.Iso.inducedMatroid`: ground-set induced matroids and minor/isomorphism permanence.

**Literature-linked results**

- *theorem, close match* — Cyclic-flat matroid rank formulas, complete lattice of polymatroid flats, Hall-Rado rank formula I &lt;= P.rk on the induced matroid, and minor/isomorphism compatibility. (65 declarations; Edmonds 2003; McDiarmid 1975; Oxley 2011)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [Edmonds 2003](https://doi.org/10.1007/3-540-36478-1_2), *Submodular Functions, Matroids, and Certain Polyhedra*; [McDiarmid 1975](https://doi.org/10.1017/s0305004100051677), *Rado's theorem for polymatroids*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*


### Parallel Elements, Simplification, Clones, and Minor-Closed Matroid Classes

`PaperLib.Combinatorics.Polymatroid.MatroidMinor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Polymatroid/MatroidMinor.lean) · 88 public theorems · 11 definitions · 1,061 lines

General matroid-minor infrastructure for polymatroid natural matroids and excluded-minor characterizations: parallel elements/classes, simplification and minor/binary invariance, disjoint-sum minor distribution for connected matroids, clones and clone-set rank symmetry, and minor-closed / dual-closed classes with the binary excluded-minor characterization.

**Main declarations**

- `Matroid.Parallel`, `Matroid.parallelClass`, `Matroid.parallel_iff_rk`, `Matroid.simple_iff_loopless_and_forall_parallel_eq`, `Matroid.Iso.parallel_iff`: parallel elements, parallel classes, rank characterization, and isomorphism invariance.
- `Matroid.simplify`, `Matroid.simplifyGround`, `Matroid.simplify_simple`, `Matroid.simplify_eq_self_of_simple`, `Matroid.simplify_rank_eq`, `Matroid.simplify_isIso_of_simple_subset`, `Matroid.Iso.simplify_isIso`: canonical matroid simplification and its universal property.
- `Matroid.hasIsoMinor_simplify_iff_of_simple`, `Matroid.isBinary_simplify_iff`, `Matroid.isBinary_disjointSum_iff`, `Matroid.exists_isMinor_disjointSum_of_connected`, `Matroid.hasIsoMinor_disjointSum_iff_of_connected`: simple-minor and binary invariance under simplification and disjoint direct sums.
- `Matroid.IsClone`, `Matroid.IsCloneSet`, `Matroid.IsClone.trans`, `Matroid.Iso.isClone_iff`, `Matroid.IsCloneSet.mapEquiv_eq_of_support_subset`, `Matroid.IsCloneSet.rk_union_eq_of_ncard_eq`: clones, clone sets, and clone-set rank symmetry.
- `Matroid.IsMinorClosedClass`, `Matroid.IsDualClosedClass`, `Matroid.IsExcludedMinorOf`, `Matroid.IsMinorClosedClass.exists_isExcludedMinorOf_of_not`, `Matroid.isMinorClosedClass_isBinary`, `Matroid.isDualClosedClass_isBinary`, `Matroid.isExcludedMinorOf_isBinary_iff`: minor-closed and dual-closed classes and the unique excluded minor `unif 2 4` for binary matroids.

**Literature-linked results**

- *theorem, close match* — Equivalence-relation properties of parallelism, minor/binary invariance of simplification, clone symmetry, and U_{2,4} excluded-minor verification for binary matroids. (88 declarations; Oxley 2011; Geelen & Whittle 2001)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Geelen & Whittle 2001](https://doi.org/10.1006/jctb.2001.2032), *Matroid 4-Connectivity: A Deletion–Contraction Theorem*


### Linear Coefficients, Monotonicity, and No Internal Zeros for Interior and Exterior Polynomials

`PaperLib.Combinatorics.Polymatroid.Monotonicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Polymatroid/Monotonicity.lean) · 66 public theorems · 5 definitions · 967 lines

This module establishes the linear coefficient formulas, containment and minor monotonicity, and the interpolatory (no internal zeros) property for the Kálmán interior and exterior polynomials `BasePolymatroid.interiorPoly` and `BasePolymatroid.exteriorPoly` of signed integer base polymatroids, together with explicit counterexamples showing that bivariate Tutte monotonicity fails on two-element ground sets:

- **Coefficientwise order (`Polynomial.CoeffLe`)**: partial-order laws (`refl`, `trans`, `antisymm`), stability under `+`, `Polynomial.X * ·`, and `Finset.sum`, and `[Nontrivial R]` witnesses.
- **Small-ground evaluations and linear coefficients**: closed forms for `P.E.card ≤ 1`, linear coefficients `coeff_one_interiorPoly` and `coeff_one_exteriorPoly`, and sub-top specialization bridges `coeff_card_sub_one_aeval_X_one_tuttePoly` and `coeff_card_sub_one_aeval_one_X_tuttePoly`.
- **Upper coordinate truncations and containment monotonicity**: `upperCoordTruncate` (`{a ∈ P | a t ≤ c}`), truncation monotonicity, and monotonicity under `P'.basesFinset ⊆ P.basesFinset`.
- **Deletion, contraction, and minor monotonicity**: coefficientwise monotonicity under deletion, contraction, and general minors `P'.IsMinor P`.
- **Interpolatory property (no internal zeros)**: downward positivity closure and exact support characterizations `0 < coeff i ↔ i ≤ natDegree`.
- **Failure of bivariate monotonicity for `tuttePoly`**: explicit two-element polymatroid witnesses refuting containment monotonicity (at `(0, 0)`) and deletion/minor monotonicity (at `(1, 0)`).

**Main declarations**

- `Polynomial.CoeffLe`, `Polynomial.coeffLe_def`, `Polynomial.coeffLe_iff`, `Polynomial.exists_coeffLe_and_not_coeffLe`.
- `BasePolymatroid.interiorPoly_eq_one_of_card_le_one`, `BasePolymatroid.tuttePoly_of_card_eq_one`, `BasePolymatroid.exteriorPoly_eq_one_of_card_le_one`, `BasePolymatroid.coeff_one_interiorPoly`, `BasePolymatroid.coeff_one_exteriorPoly`, `BasePolymatroid.coeff_one_exteriorPoly_delete`, `BasePolymatroid.coeff_one_exteriorPoly_eq_rk_sub_sum_minCoord`, `BasePolymatroid.coeff_card_sub_one_aeval_X_one_tuttePoly`, `BasePolymatroid.coeff_card_sub_one_aeval_one_X_tuttePoly`.
- `BasePolymatroid.upperCoordTruncate`, `BasePolymatroid.coeff_exteriorPoly_upperCoordTruncate_le`, `BasePolymatroid.coeff_interiorPoly_upperCoordTruncate_le`, `BasePolymatroid.coeff_interiorPoly_le_of_basesFinset_subset`, `BasePolymatroid.coeff_exteriorPoly_le_of_basesFinset_subset`.
- `BasePolymatroid.coeff_interiorPoly_delete_le`, `BasePolymatroid.coeff_interiorPoly_contract_le`, `BasePolymatroid.coeff_exteriorPoly_delete_le`, `BasePolymatroid.coeff_exteriorPoly_contract_le`, `BasePolymatroid.IsMinor.coeff_interiorPoly_le`, `BasePolymatroid.IsMinor.coeff_exteriorPoly_le`.
- `BasePolymatroid.coeff_interiorPoly_pos_of_le`, `BasePolymatroid.coeff_exteriorPoly_pos_of_le`, `BasePolymatroid.coeff_interiorPoly_pos_iff_le_natDegree`, `BasePolymatroid.coeff_exteriorPoly_pos_iff_le_natDegree`.
- `BasePolymatroid.exists_tuttePoly_coeff_lt_of_basesFinset_subset`, `BasePolymatroid.exists_tuttePoly_coeff_lt_delete_singleton`, `BasePolymatroid.exists_tuttePoly_coeff_lt_of_isMinor`.

**Literature-linked results**

- *theorem, close match* — Linear-coefficient formulas, base-inclusion and minor coefficientwise monotonicity, and absence of internal zero coefficients for polymatroid interior and exterior polynomials. (66 declarations; Bernardi, Kálmán & Postnikov 2022; Edmonds 2003)

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Bernardi, Kálmán & Postnikov 2022](https://doi.org/10.1016/j.aim.2022.108355), *Universal Tutte polynomial*; [Edmonds 2003](https://doi.org/10.1007/3-540-36478-1_2), *Submodular Functions, Matroids, and Certain Polyhedra*


### Lifted Minor-Closed Polymatroid Classes

`PaperLib.Combinatorics.Polymatroid.NaturalClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Polymatroid/NaturalClass.lean) · 43 public theorems · 3 definitions · 632 lines

Polymatroid classes lifted from matroid classes via McDiarmid's natural matroid and `k`-natural matroid (`InNatMatroidClass`, `InBoundNatMatroidClass`, `InKNatMatroidClass`), their isomorphism invariance and minor-closedness, the simplification theorem and `k = 2` equivalence, direct-sum closure and connectedness of excluded minors, `k`-duality closure for classes, excluded minors, and compression-minimal excluded minors, and the compression lemma with compression-minimal descent and decompression induction.

**Main declarations**

- `Polymatroid.simplify_kNaturalMatroid_simplify_isIso`, `Polymatroid.simplify_isKPolymatroid_iff`: simplification bridge for `k`-natural matroids and `k`-polymatroids.
- `Polymatroid.InNatMatroidClass`, `Polymatroid.InBoundNatMatroidClass`, `Polymatroid.InKNatMatroidClass`: lifted classes with isomorphism and minor-closedness APIs.
- `Polymatroid.inKNatMatroidClass_iff_kNaturalMatroid_simplify`, `Polymatroid.inKNatMatroidClass_iff_simplify`, `Polymatroid.simple_of_isExcludedMinor_inKNatMatroidClass`, `Polymatroid.inBoundNatMatroidClass_two_iff_inKNatMatroidClass`, `Polymatroid.isExcludedMinor_inBoundNatMatroidClass_two_iff`: simplification and `k = 2` bridge.
- `Polymatroid.inKNatMatroidClass_disjointSum`, `Polymatroid.inKNatMatroidClass_biUnionSum`, `Polymatroid.connected_of_isExcludedMinor_inKNatMatroidClass`: direct-sum closure and connectedness of excluded minors.
- `Polymatroid.inKNatMatroidClass_kDual_iff`, `Polymatroid.isExcludedMinor_inKNatMatroidClass_kDual_iff`, `Polymatroid.IsKPolymatroid.isCompression_kDual_iff`, `Polymatroid.IsKPolymatroid.isDecompression_kDual_iff`, `Polymatroid.isCompressionMinimalExcludedMinor_inKNatMatroidClass_kDual_iff`: `k`-duality closure for classes, excluded minors, and compressions.
- `Polymatroid.inKNatMatroidClass_lCompress`, `Polymatroid.isExcludedMinor_inKNatMatroidClass_lCompress_iff`, `Polymatroid.exists_reflTransGen_isCompressionMinimalExcludedMinor_inKNatMatroidClass`, `Polymatroid.induction_on_isExcludedMinor_inKNatMatroidClass`: compression lemma and descent.

**Literature-linked results**

- *theorem, close match* — Isomorphism invariance, closure under polymatroid minors and k-duality, simplification equivalence, and excluded-minor compression properties for lifted natural-matroid classes. (43 declarations; McDiarmid 1975; Oxley 2011; Geelen & Whittle 2001)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [McDiarmid 1975](https://doi.org/10.1017/s0305004100051677), *Rado's theorem for polymatroids*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Edmonds 2003](https://doi.org/10.1007/3-540-36478-1_2), *Submodular Functions, Matroids, and Certain Polyhedra*; [Geelen & Whittle 2001](https://doi.org/10.1006/jctb.2001.2032), *Matroid 4-Connectivity: A Deletion–Contraction Theorem*


### Natural Duality for Finite Integer Polymatroids

`PaperLib.Combinatorics.Polymatroid.NaturalDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Polymatroid/NaturalDual.lean) · 23 public theorems · 3 definitions · 648 lines

The Jowett–Mo–Whittle natural dual `Polymatroid.dual` of an arbitrary finite integer polymatroid `P : Polymatroid α`, its rank identities, agreement with `k`-duality under constant singleton rank, connectedness invariance (`dual_connected_iff`), deletion/contraction swap (`delete_dual_eq_dual_contract`), isomorphism functoriality (`Iso.dual`, `IsIso.dual`), matroid specialization for loopless matroids and matroids with a unique loop, and non-involutivity / non-commutation witnesses.

**Main declarations**

- `Polymatroid.dual`, `Polymatroid.dual_def`, `Polymatroid.dual_ground`, `Polymatroid.dual_rk`, `Polymatroid.dual_rk_add_r`, `Polymatroid.dual_rk_finset_add_r`, `Polymatroid.dual_rk_of_subset`, `Polymatroid.dual_r_add_r`, `Polymatroid.dual_r`, `Polymatroid.dual_rk_singleton_add_r`, `Polymatroid.dual_rk_singleton`, `Polymatroid.dual_rk_sdiff_singleton`, `Polymatroid.dual_eq_kDual_of_forall_rk_eq`: the Jowett–Mo–Whittle natural dual and its rank formulas.
- `Polymatroid.dual_connected_iff`, `Polymatroid.delete_dual_eq_dual_contract`, `Polymatroid.Iso.dual`, `Polymatroid.IsIso.dual`, `Polymatroid.dual_ofMatroid_of_loopless`, `Polymatroid.dual_ofMatroid_rk_of_unique_loop`, `Polymatroid.dual_ofMatroid_delete_of_unique_loop`, `Polymatroid.dual_ofMatroid_contract_of_unique_loop`: connectedness preservation, deletion and contraction swap, isomorphism functoriality, and matroid duality specializations.
- `Polymatroid.exists_dual_dual_ne`, `Polymatroid.exists_contract_dual_ne_dual_delete`, `Polymatroid.exists_dual_connected_and_not_connected`: `[Nontrivial α]` non-involutivity, contraction-dual non-equality, and connectedness non-vacuity/non-tautology witnesses.

**Literature-linked results**

- *theorem, close match* — Rank identities for the natural dual polymatroid, agreement with k-duality when all singleton ranks equal k, preservation of connectedness, and loop obstructions to involutivity. (23 declarations; Edmonds 2003; Oxley 2011; McDiarmid 1975)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [Edmonds 2003](https://doi.org/10.1007/3-540-36478-1_2), *Submodular Functions, Matroids, and Certain Polyhedra*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [McDiarmid 1975](https://doi.org/10.1017/s0305004100051677), *Rado's theorem for polymatroids*


### McDiarmid's Natural Matroid and `k`-Natural Matroid for Polymatroids

`PaperLib.Combinatorics.Polymatroid.NaturalMatroid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Polymatroid/NaturalMatroid.lean) · 84 public theorems · 10 definitions · 1,499 lines

Fiber-lift infrastructure (`kLift`, `kFiber`, `kFiberPrefix`, `natLift`), McDiarmid's induced matroid construction yielding the `k`-natural matroid `Polymatroid.kNaturalMatroid` and variable-multiplicity natural matroid `Polymatroid.naturalMatroid`, Bonin–Long uniqueness and injectivity, deletion, contraction, minor, direct-sum, and isomorphism compatibility, simplification cardinality and `1`- and `2`-polymatroid bridges, and compatibility with `k`-duality and `l`-compression.

**Main declarations**

- `Polymatroid.kLift`, `Polymatroid.kFiber`, `Polymatroid.kFiberPrefix`, `Polymatroid.natLift`: constant- and variable-multiplicity fiber lifts.
- `Polymatroid.kNaturalMatroid`, `Polymatroid.naturalMatroid`: McDiarmid's `k`-natural and variable-multiplicity natural matroids, with rank, independence, and clone-fiber APIs.
- `Polymatroid.eq_kNaturalMatroid_of_isCloneSet_of_rk_eq`, `Polymatroid.IsKPolymatroid.eq_kNaturalMatroid_iff`, `Polymatroid.IsKPolymatroid.eq_of_kNaturalMatroid_eq`: Bonin–Long uniqueness and injectivity.
- `Polymatroid.delete_kNaturalMatroid`, `Polymatroid.contract_singleton_kNaturalMatroid`, `Polymatroid.IsKPolymatroid.contract_kNaturalMatroid`, `Polymatroid.IsKPolymatroid.isMinor_kNaturalMatroid`, `Polymatroid.disjointSum_kNaturalMatroid`, `Polymatroid.naturalMatroid_delete`, `Polymatroid.naturalMatroid_contract`, `Polymatroid.Iso.kNaturalMatroid`, `Polymatroid.Iso.naturalMatroid`, `Polymatroid.kNaturalMatroid_one_ofMatroid_isIso`, `Polymatroid.naturalMatroid_ofMatroid_isIso`: minor, direct-sum, isomorphism, and `1`-polymatroid bridges.
- `Polymatroid.IsKPolymatroid.kNaturalMatroid_simplify_isIso_naturalMatroid_simplify`, `Polymatroid.Simple.kNaturalMatroid_simplify_ncard`, `Polymatroid.restrict_kNaturalMatroid_simplify_isIso`: simplification bridges and cardinality.
- `Polymatroid.IsKPolymatroid.kDual_kNaturalMatroid`, `Polymatroid.IsKPolymatroid.lCompress_kNaturalMatroid`, `Polymatroid.IsKPolymatroid.kDual_lCompress`: `k`-duality and `l`-compression compatibility.

**Literature-linked results**

- *theorem, close match* — Clone-set characterization of k-natural matroids, compatibility with polymatroid deletion, contraction, k-duality, and l-compression, and simplification isomorphism between natural and k-natural matroids. (84 declarations; McDiarmid 1975; Edmonds 2003; Oxley 2011)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [McDiarmid 1975](https://doi.org/10.1017/s0305004100051677), *Rado's theorem for polymatroids*; [Edmonds 2003](https://doi.org/10.1007/3-540-36478-1_2), *Submodular Functions, Matroids, and Certain Polyhedra*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*


### Normalized Polymatroid Tutte Invariant as Bivariate Laurent Polynomial and Rational Function

`PaperLib.Combinatorics.Polymatroid.NormTutte` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Polymatroid/NormTutte.lean) · 92 public theorems · 11 definitions · 1,459 lines

Flags: 1 formalization caveat

This module develops the Bernardi–Kálmán–Postnikov / Guan–Jin–Kálmán normalized (matroid-style) polymatroid Tutte invariant `T_P(x, y) = (x + y - x y) ^ |E| / (x ^ (|E| - rk(E)) y ^ rk(E)) * 𝒯_P(x / w, y / w)` (`w = x + y - x * y`) across both the integral bivariate Laurent polynomial algebra `AddMonoidAlgebra ℤ (Fin 2 →₀ ℤ)` and field / rational-function evaluations in `FractionRing (MvPolynomial (Fin 2) ℤ)`. Clearing the denominator `w ^ |E|` via `BasePolymatroid.homogenizeTutte` lifts `T_P(x, y)` to the bivariate Laurent polynomial `BasePolymatroid.normTutteLaurent`, which injects into `FractionRing (MvPolynomial (Fin 2) ℤ)`, satisfies slice deletion–contraction, translation, and negation-duality laws, and recovers the classical matroid Tutte polynomial `M.tuttePoly` on `M.toBasePolymatroid`.

**Main declarations**

- **Bivariate Laurent infrastructure**: `BasePolymatroid.bivExpInt`, `BasePolymatroid.toBivLaurent`, `BasePolymatroid.swapBivLaurent`, `BasePolymatroid.bivLaurentEval`, `BasePolymatroid.bivLaurentEval_fractionRing_injective`.
- **Homogenization and normalized Tutte invariants**: `BasePolymatroid.homogenizeTutte`, `BasePolymatroid.normTutteLaurent`, `BasePolymatroid.coeff_normTutteLaurent_bivExpInt`, `BasePolymatroid.normTutteEval`, `BasePolymatroid.normTuttePoly`, `BasePolymatroid.normTuttePoly_eq_bivLaurentEval`, `BasePolymatroid.normTuttePoly_eq_iff_normTutteLaurent_eq`.
- **Symmetries, recurrences, matroid bridge, and witnesses**: `BasePolymatroid.normTutteLaurent_eq_mul_delete_of_maxCoord_eq_minCoord`, `BasePolymatroid.normTutteLaurent_eq_of_minCoord_lt_maxCoord`, `BasePolymatroid.translate_normTutteLaurent`, `BasePolymatroid.translate_normTuttePoly`, `BasePolymatroid.neg_normTutteLaurent`, `BasePolymatroid.neg_normTuttePoly`, `Matroid.toBasePolymatroid_normTuttePoly`, `Matroid.toBasePolymatroid_normTutteLaurent`, `BasePolymatroid.uniformTop_pair_normTutteLaurent`, `BasePolymatroid.exists_normTutteLaurent_of_card_lt_rk`, `BasePolymatroid.exists_normTutteLaurent_neg_x_exp`.

**Literature-linked results**

- *theorem, close match* — Agreement of the normalized polymatroid Tutte Laurent invariant with the classical matroid Tutte polynomial on matroids, duality x &lt;-> y symmetry, and translation invariance. (92 declarations; Bernardi, Kálmán & Postnikov 2022; Edmonds 2003)

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Bernardi, Kálmán & Postnikov 2022](https://doi.org/10.1016/j.aim.2022.108355), *Universal Tutte polynomial*; [Edmonds 2003](https://doi.org/10.1007/3-540-36478-1_2), *Submodular Functions, Matroids, and Certain Polyhedra*


### Coordinate Slices, Upper Truncations, Minors, and Bridges for Base Polymatroids

`PaperLib.Combinatorics.Polymatroid.Slice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Polymatroid/Slice.lean) · 45 public theorems · 8 definitions · 856 lines

This module develops coordinate slices, upper truncations, deletion/contraction minors, and canonical embeddings from classical nonnegative `Polymatroid` and `Matroid` into signed integer `BasePolymatroid`:

- **Coordinate slices and upper truncations**: `BasePolymatroid.slice`, `BasePolymatroid.eraseSlice`, `BasePolymatroid.upperTruncate`, and the projected-slice rank formula `BasePolymatroid.eraseSlice_rk_of_subset` together with its `minCoord` / `maxCoord` specializations.
- **Deletion, contraction, minors, and duality**: `BasePolymatroid.delete`, `BasePolymatroid.contract`, endpoint slice identities (`eraseSlice_minCoord_eq_delete`, `eraseSlice_maxCoord_eq_contract`, `isBase_delete_singleton_iff`, `isBase_contract_singleton_iff`), `BasePolymatroid.slice_delete_singleton`, `BasePolymatroid.IsMinor`, and minor/duality identities (`delete_delete`, `contract_contract`, `delete_contract_comm`, `neg_delete`, `neg_contract`).
- **Bridges**: `Polymatroid.toBasePolymatroid` (injectivity and commutation with `delete` and `contract`) and `Matroid.toBasePolymatroid` (injectivity and `{0, 1}`-indicator base characterization `Matroid.isBase_toBasePolymatroid_iff`).

**Main declarations**

- `BasePolymatroid.slice`, `BasePolymatroid.eraseSlice`, `BasePolymatroid.upperTruncate`, `BasePolymatroid.eraseSlice_rk_of_subset`, `BasePolymatroid.eraseSlice_minCoord_eq_delete`, `BasePolymatroid.eraseSlice_maxCoord_eq_contract`, `BasePolymatroid.slice_delete_singleton`.
- `BasePolymatroid.delete`, `BasePolymatroid.contract`, `BasePolymatroid.delete_delete`, `BasePolymatroid.contract_contract`, `BasePolymatroid.delete_contract_comm`, `BasePolymatroid.IsMinor`, `BasePolymatroid.isMinor_iff_contract_delete`, `BasePolymatroid.IsMinor.refl`, `BasePolymatroid.IsMinor.trans`, `BasePolymatroid.neg_delete`, `BasePolymatroid.neg_contract`.
- `Polymatroid.toBasePolymatroid`, `Polymatroid.toBasePolymatroid_injective`, `Polymatroid.eq_of_toBasePolymatroid_basesFinset_eq`, `Polymatroid.toBasePolymatroid_delete`, `Polymatroid.toBasePolymatroid_contract`, `Matroid.toBasePolymatroid`, `Matroid.eq_of_toBasePolymatroid_eq`, `Matroid.isBase_toBasePolymatroid_iff`.

**Literature-linked results**

- *theorem, close match* — Base-set and rank formulas for coordinate slices, deletion/contraction commutation on signed base polymatroids, and faithfulness of matroid and polymatroid embeddings. (45 declarations; Edmonds 2003; Herzog & Hibi 2002; Schrijver 2003)

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Edmonds 2003](https://doi.org/10.1007/3-540-36478-1_2), *Submodular Functions, Matroids, and Certain Polyhedra*; [Herzog & Hibi 2002](https://doi.org/10.1023/a:1021852421716), *Discrete Polymatroids*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*


### Linear and Dual Subspace Realizations of Polymatroids

`PaperLib.Combinatorics.Polymatroid.SubspaceRealization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Polymatroid/SubspaceRealization.lean) · 16 public theorems · 6 definitions · 575 lines

Primal vector-subspace realizations `Polymatroid.ofSubspaces`, quotient subspace families `Polymatroid.quotientSubspaces`, quotient contraction compatibility `Polymatroid.ofSubspaces_contract`, Rado's subspace transversal theorem `Polymatroid.ofSubspaces_inducedMatroid_indep_iff_exists_linearIndependent`, dual-subspace realizations `Polymatroid.ofDualSubspaces`, dual-annihilator equivalence `Polymatroid.ofDualSubspaces_eq_ofSubspaces_dualAnnihilator_of_finiteDimensional`, and concrete positive and negative benchmarks on `Fin 3 → ℚ`.

**Main declarations**

- `Polymatroid.ofSubspaces`, `Polymatroid.quotientSubspaces`, `Polymatroid.ofSubspaces_contract`: primal subspace realizations and quotient contraction compatibility.
- `Polymatroid.ofSubspaces_inducedMatroid_indep_iff_exists_linearIndependent`: Rado's subspace transversal theorem characterizing independence in the ground-set induced matroid via linearly independent transversals.
- `Polymatroid.ofDualSubspaces`, `Polymatroid.ofDualSubspaces_eq_ofSubspaces_dualAnnihilator_of_finiteDimensional`, `Polymatroid.ofDualSubspaces_eq_ofSubspaces_dualAnnihilator`: dual subspace realizations and the dual-annihilator equivalence.
- `Polymatroid.exists_ofSubspaces_rat_three_indep`, `Polymatroid.exists_ofSubspaces_rat_three_dep_pairwise_indep`: concrete realizable subspace benchmarks on `Fin 3 → ℚ`.

**Literature-linked results**

- *theorem, close match* — Submodularity of subspace-sum dimension, quotient realization of polymatroid contraction, Rado's subspace transversal theorem on the induced matroid, and dual-annihilator duality. (16 declarations; Edmonds 2003; McDiarmid 1975; Schrijver 2003)

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Edmonds 2003](https://doi.org/10.1007/3-540-36478-1_2), *Submodular Functions, Matroids, and Certain Polyhedra*; [McDiarmid 1975](https://doi.org/10.1017/s0305004100051677), *Rado's theorem for polymatroids*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*


### Activities, Tight-Set Characterizations, and Tutte Polynomials of Base Polymatroids

`PaperLib.Combinatorics.Polymatroid.Tutte` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Polymatroid/Tutte.lean) · 83 public theorems · 26 definitions · 1,477 lines

This module develops internal and external element activities, Kálmán's interior and exterior polynomials, and the Bernardi–Kálmán–Postnikov bivariate Tutte polynomial for signed integer base polymatroids `BasePolymatroid α`: ordered activity sets and polynomials, tight-subset characterizations, order invariance via adjacent-transposition fiber decomposition, order-free invariants (`tuttePoly`, `interiorPoly`, `exteriorPoly`), Laurent and polynomial specialization bridges, symmetries, and `[Nontrivial α]` separating witnesses.

**Main declarations**

- `BasePolymatroid.IsInternallyActive`, `BasePolymatroid.IsExternallyActive`, `BasePolymatroid.intActFinset`, `BasePolymatroid.extActFinset`, `BasePolymatroid.intAct`, `BasePolymatroid.intInact`, `BasePolymatroid.extAct`, `BasePolymatroid.extInact`, `BasePolymatroid.onlyIntAct`, `BasePolymatroid.onlyExtAct`, `BasePolymatroid.bothAct`.
- `BasePolymatroid.tuttePolyOrd`, `BasePolymatroid.interiorPolyOrd`, `BasePolymatroid.exteriorPolyOrd`, `BasePolymatroid.isInternallyActive_iff_exists_isTight_sdiff`, `BasePolymatroid.isExternallyActive_iff_exists_isTight`, `BasePolymatroid.tuttePolyOrd_congr`, `BasePolymatroid.tuttePoly`, `BasePolymatroid.interiorPoly`, `BasePolymatroid.exteriorPoly`.

**Literature-linked results**

- *theorem, exact match* — Tight-prefix characterizations of activities, proof of linear-order independence via adjacent-transposition swaps, and evaluations such as T_P(1, 1) = |B(P)|. (83 declarations; Bernardi, Kálmán & Postnikov 2022; Herzog & Hibi 2002; Edmonds 2003)

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Bernardi, Kálmán & Postnikov 2022](https://doi.org/10.1016/j.aim.2022.108355), *Universal Tutte polynomial*; [Herzog & Hibi 2002](https://doi.org/10.1023/a:1021852421716), *Discrete Polymatroids*; [Edmonds 2003](https://doi.org/10.1007/3-540-36478-1_2), *Submodular Functions, Matroids, and Certain Polyhedra*


