# Matroid Relaxation

Area `PaperLib.Combinatorics.MatroidRelaxation` of DeepMind's PaperLib: 6 modules, 371 public theorems, 56 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 108 | Ternary Matroids, Circuit–Hyperplane Relaxation, and Two-Sum Minors |
| `BinaryTernaryObstruction` | 74 | Canonical Binary-or-Ternary Obstruction Matroids |
| `Obstruction` | 13 | Mayhew–Oporowski–Oxley–Whittle Excluded-Minor Theorem (`IsBinaryOrTernary`) |
| `ReducedMatrix` | 65 | Standard Reduced Matrix Representations, Base Determinants, and Tucker Pivoting |
| `Truemper` | 90 | Complement Total Unimodularity and Truemper's Almost-Representation Theorem |
| `Whirl` | 21 | Whirl Matroids and Small Rank-Three Simple Recognition |

### Ternary Matroids, Circuit–Hyperplane Relaxation, and Two-Sum Minors

`PaperLib.Combinatorics.MatroidRelaxation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatroidRelaxation/Basic.lean) · 108 public theorems · 13 definitions · 1,441 lines

Foundational matroid theory for ternary and binary-or-ternary classes, circuit–hyperplane relaxation on arbitrary matroids, and parallel connections and two-sums with summand minor embeddings.

**Main declarations**

- **Ternary & binary-or-ternary**: `IsTernary`, `IsBinaryOrTernary`, permanence lemmas, `isTernary_unif_two_four`, `not_isTernary_fanoMatroid`, `not_isTernary_fanoMatroid_dual`, `not_isBinaryOrTernary_of_hasIsoMinor`.
- **Circuit–hyperplane relaxation**: `IsCircuitHyperplane`, `relax`, `IsRelaxation`, `exists_matroid_relax`, base/indep/rank/circuit (`relax_isCircuit_iff`)/loop/coloop/duality/minor laws, `Iso.relax`, `IsBinary.not_indep_symmDiff_of_isCircuit`, `relax_not_isBinary_of_disjoint_isCircuitHyperplane`.
- **Parallel connections & two-sums**: `parallelConnIndep`, `parallelConn`, `parallelConnSum`, `twoSum`, `twoSumSum`, `parallelConn_isBase_iff`, `parallelConn_rk`, `twoSum_rk`, `twoSumSum_rk`, cardinality/rank formulas, `twoSum_hasIsoMinor_left`/`_right`, `twoSumSum_hasIsoMinor_left`/`_right`, `not_isBinaryOrTernary_twoSumSum`.
- **Witnesses**: `[Nontrivial α]` witnesses for `IsTernary`, `IsBinaryOrTernary`, `IsCircuitHyperplane`, and `twoSum`.

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Seymour 1979](https://doi.org/10.1016/0095-8956(79)90055-8), *Matroid representation over GF(3)*; [Bixby 1979](https://doi.org/10.1016/0095-8956(79)90056-x), *On Reid's characterization of the ternary matroids*; [Seymour 1980](https://doi.org/10.1016/0095-8956(80)90075-1), *Decomposition of regular matroids*; [Tutte 1966](https://doi.org/10.4153/cjm-1966-129-2), *Connectivity in Matroids*


### Canonical Binary-or-Ternary Obstruction Matroids

`PaperLib.Combinatorics.MatroidRelaxation.BinaryTernaryObstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatroidRelaxation/BinaryTernaryObstruction.lean) · 74 public theorems · 20 definitions · 1,286 lines

Constructs the eight canonical excluded minors for binary-or-ternary matroids ($U_{2,5}$, $U_{3,5}$, $U_{2,4} \oplus F_7$, $U_{2,4} \oplus F_7^*$, $U_{2,4} \oplus_2 F_7$, $U_{2,4} \oplus_2 F_7^*$, $\mathrm{AG}(3,2)'$, $T_{12}'$), proves their finiteness, ground-set cardinalities, ranks, and non-membership in `Matroid.IsBinaryOrTernary` unconditionally under standard Lean axioms, defines `Matroid.IsBinaryTernaryObstruction`, and establishes its isomorphism invariance, even-ground-size corollaries, and non-vacuity witnesses.

**Main declarations**

- **Eight obstructions & basepoint independence**: `unifTwoFourDirectSumFano`, `unifTwoFourDirectSumFanoDual`, `unifTwoFourTwoSumFano`, `unifTwoFourTwoSumFanoDual`, `twoSumSumIso`, `unifSwapIso`, `fanoMatroid_exists_iso_apply`, `twoSumSum_unif_two_four_fanoMatroid_isIso`, `twoSumSum_unif_two_four_fanoMatroid_dual_isIso`, `ag32Matrix`, `ag32Matroid`, `ag32PrimeMatroid`, `t12Matrix`, `t12Matroid`, `t12PrimeMatroid`.
- **Invariants & non-membership**: finiteness, `E.ncard`, `rank`, circuit–hyperplanes of `ag32Matroid` and `t12Matroid`, `not_isTernary_unif_two_five`, `not_isTernary_relax_borderedD2_of_det_eq_two`, and `not_isBinaryOrTernary_*` for all eight.
- **Obstruction predicate & parity corollaries**: `IsBinaryTernaryObstruction`, `IsIso.isBinaryTernaryObstruction_iff`, `IsBinaryTernaryObstruction.ncard_ground_eq_eight_or_twelve_of_even`, `IsBinaryTernaryObstruction.isIso_ag32PrimeMatroid_of_ncard_eq_eight`, `IsBinaryTernaryObstruction.isIso_t12PrimeMatroid_of_ncard_eq_twelve`, `IsBinaryTernaryObstruction.isIso_ag32Prime_or_t12Prime_of_even`, and `exists_isBinaryTernaryObstruction_and_not`.

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Bixby 1979](https://doi.org/10.1016/0095-8956(79)90056-x), *On Reid's characterization of the ternary matroids*; [Seymour 1979](https://doi.org/10.1016/0095-8956(79)90055-8), *Matroid representation over GF(3)*; [Tutte 1958](https://doi.org/10.1090/s0002-9947-1958-0101526-0), *A Homotopy Theorem for Matroids, I*


### Mayhew–Oporowski–Oxley–Whittle Excluded-Minor Theorem (`IsBinaryOrTernary`)

`PaperLib.Combinatorics.MatroidRelaxation.Obstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatroidRelaxation/Obstruction.lean) · 13 public theorems · 0 definitions · 459 lines

Flags: **1 megatheorem** (stated, not proved) · 4 results depend on megatheorems

Formalizes Theorem 1.1 of Mayhew–Oporowski–Oxley–Whittle (2011) as the canonical `megatheorem` `Matroid.mayhewOporowskiOxleyWhittle_isBinaryTernaryObstruction` on top of the canonical obstruction matroids in `PaperLib.Combinatorics.MatroidRelaxation.BinaryTernaryObstruction`, derives `@[megatheorem_corollary]` even-ground-size specializations, and proves unconditional base-case and hypothesis-sharpness theorems under standard Lean axioms.

**Megatheorems (literature results taken as axioms)**

- `mayhewOporowskiOxleyWhittle_isBinaryTernaryObstruction` — Mayhew–Oporowski–Oxley–Whittle Theorem (2011, Theorem 1.1) [Bixby 1979; Seymour 1979; Tutte 1958]

**Main declarations**

- **Mayhew–Oporowski–Oxley–Whittle & corollaries**: `IsIso.isExcludedMinorOf_isBinaryOrTernary_iff`, `mayhewOporowskiOxleyWhittle_isBinaryTernaryObstruction`, `ncard_ground_eq_eight_or_twelve_of_isExcludedMinor_even`, `isIso_ag32PrimeMatroid_of_isExcludedMinor_ncard_eq_eight`, `isIso_t12PrimeMatroid_of_isExcludedMinor_ncard_eq_twelve`, `isIso_ag32Prime_or_t12Prime_of_isExcludedMinor_even`.
- **Unconditional base cases & sharpness witnesses (standard Lean axioms)**: `isExcludedMinorOf_isBinaryOrTernary_unif_two_five`, `isExcludedMinorOf_isBinaryOrTernary_unif_three_five`, `isIso_unif_two_five_or_three_five_of_ncard_eq_five_not_isBinaryOrTernary`, `isBinaryTernaryObstruction_of_ncard_eq_five_not_isBinaryOrTernary`, `not_isExcludedMinorOf_isBinaryOrTernary_unif_two_four`, `not_isExcludedMinorOf_isBinaryOrTernary_fanoMatroid`, `not_isExcludedMinorOf_isBinaryOrTernary_unif_two_six`, `not_even_ncard_ground_unif_two_five`.

**Literature-linked results**

- *theorem, exact match* — Axiomatized megatheorem characterizing the eight excluded minors for the class of binary-or-ternary matroids (Mayhew–Oporowski–Oxley–Whittle, 2011; high-citation background citations used per module citation policy). (1 declaration; Bixby 1979; Seymour 1979; Tutte 1958)
- *theorem, close match* — Even-ground-size @[megatheorem_corollary] specializations derived directly from Matroid.mayhewOporowskiOxleyWhittle_isBinaryTernaryObstruction. (4 declarations; Bixby 1979; Seymour 1979; Tutte 1958)

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Bixby 1979](https://doi.org/10.1016/0095-8956(79)90056-x), *On Reid's characterization of the ternary matroids*; [Seymour 1979](https://doi.org/10.1016/0095-8956(79)90055-8), *Matroid representation over GF(3)*; [Tutte 1958](https://doi.org/10.1090/s0002-9947-1958-0101526-0), *A Homotopy Theorem for Matroids, I*


### Standard Reduced Matrix Representations, Base Determinants, and Tucker Pivoting

`PaperLib.Combinatorics.MatroidRelaxation.ReducedMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatroidRelaxation/ReducedMatrix.lean) · 65 public theorems · 10 definitions · 1,035 lines

Flags: 1 formalization caveat

This module develops Oxley's standard reduced-representation theory $M[I_r \mid A]$ on `r ⊕ c` for a matrix `A : Matrix r c K` over a division ring or field `K`, including the nonsingular submatrix base criterion, single-element exchange sets, loop and coloop criteria, existence of reduced representations, Tucker matrix pivoting, and elementary minor isomorphisms.

**Main declarations**

- `Matrix.reducedCols`, `Matroid.reducedVectorMatroid`, `Matroid.reducedVectorMatroidReindexIso`: the standard `[I | A]` column matrix, its vector matroid on `r ⊕ c`, rank/base/representability APIs, and reindexing isomorphisms.
- `Matroid.reducedVectorMatroid_isBase_iff_exists_equiv_det_ne_zero`, `Matroid.reducedVectorMatroid_isBase_iff_exists_embedding_det_ne_zero`, `Matroid.reducedVectorMatroid_eq_iff_forall_submatrix_det_ne_zero`, `Matroid.reducedVectorMatroid_isBase_iff_of_ne_singleExchangeSet_iff`: nonsingular submatrix base characterization and determinantal comparison theorems over arbitrary fields.
- `Matroid.singleExchangeSet`, `Matroid.reducedVectorMatroid_isBase_singleExchangeSet_iff`, `Matroid.reducedVectorMatroid_loopless_iff`, `Matroid.reducedVectorMatroid_isColoop_inl_iff`, `Matroid.IsRepresentableOver.exists_eq_reducedVectorMatroid`, `Matroid.IsRepresentableOver.exists_reducedVectorMatroid_iso`: single-element exchange sets, loop/coloop characterizations, and existence of standard reduced representations.
- `Matrix.tuckerPivot`, `Matrix.tuckerPivot_involutive`, `Matrix.tuckerPivot_zmod2_eq_binPivot`, `Matroid.pivotSwap`, `Matroid.reducedVectorMatroidPivotIso`, `Matroid.reducedVectorMatroidContractInlIso`, `Matroid.reducedVectorMatroidDeleteInrIso`: Tucker matrix pivoting and elementary contraction/deletion isomorphisms.

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Tucker 1960](https://doi.org/10.1090/psapm/010/0114760), *A combinatorial equivalence of matrices*; [Whitney 1935](https://doi.org/10.2307/2371182), *On the Abstract Properties of Linear Dependence*


### Complement Total Unimodularity and Truemper's Almost-Representation Theorem

`PaperLib.Combinatorics.MatroidRelaxation.Truemper` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatroidRelaxation/Truemper.lean) · 90 public theorems · 8 definitions · 1,465 lines

Complement total unimodularity for `{0, 1}`-matrices, Truemper's bordered binary and ternary matrices $D_2(U)$ and $D_3(U)$, the exceptional circuit–hyperplane $\mathcal{J}$ of $M[I \mid D_2(U)]$, and both directions of Truemper's ternary almost-representation theorem.

**Main declarations**

- **Complement TU (`Matrix`)**: `rowComplement_apply`, `colComplement_apply`, `IsBinaryMatrix.rowComplement`, `IsBinaryMatrix.colComplement`, `IsBinaryMatrix.of_isComplementEquiv`, `IsBinaryMatrix.rowComplement_involutive`, `IsBinaryMatrix.colComplement_involutive`, `IsComplementEquiv.symm`, `IsComplementEquiv.trans`, `IsComplementEquiv.transpose`, `IsComplementTU`, `IsComplementTU.isTotallyUnimodular`, `IsComplementTU.of_isComplementEquiv`, `IsComplementTU.transpose`, `IsComplementTU.submatrix`, `IsComplementTU.submatrix_equiv`.
- **Bordered matrices (`Matrix`)**: `truemperD2Ext`, `truemperD3Ext`, `finZeroSumEquiv`, `truemperD2Fin`, `truemperD3Fin`, `tuckerPivot_truemperD2Ext_inr_inl`, `tuckerPivot_truemperD2Ext_inl_inr`.
- **Exceptional circuit–hyperplane (`Matroid`)**: `reducedVectorMatroid_truemperD2Ext_isCircuit_singleExchangeSet`, `reducedVectorMatroid_truemperD2Ext_isHyperplane_singleExchangeSet`, `reducedVectorMatroid_truemperD2Ext_isCircuitHyperplane_singleExchangeSet`, `reducedVectorMatroid_truemperD3Ext_isBase_singleExchangeSet`, and their `Fin` counterparts.
- **Truemper's theorem (`Matrix`, `Matroid`)**: `IsComplementTU.truemperD2Ext_det_ne_zero_iff_truemperD3Ext`, `isComplementTU_of_truemperD2Ext_det_ne_zero_iff`, `relax_reducedVectorMatroid_truemperD2Ext_eq_truemperD3Ext`, `relax_truemperD2Ext_isTernary_iff`, `relax_truemperD2Fin_isTernary_iff`.
- **Witnesses**: `Matrix.isComplementTU_zero_fin_two`, `Matrix.not_isComplementTU_oddCycleCoreThree`, `Matroid.relax_truemperD2Fin_zero_fin_two_isTernary`, `Matroid.not_relax_truemperD2Fin_oddCycleCoreThree_isTernary`.

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Truemper 1982](https://doi.org/10.1016/0095-8956(82)90028-4), *Alpha-balanced graphs and matrices and GF(3)-representability of matroids*; [Seymour 1980](https://doi.org/10.1016/0095-8956(80)90075-1), *Decomposition of regular matroids*; [Bixby 1979](https://doi.org/10.1016/0095-8956(79)90056-x), *On Reid's characterization of the ternary matroids*


### Whirl Matroids and Small Rank-Three Simple Recognition

`PaperLib.Combinatorics.MatroidRelaxation.Whirl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatroidRelaxation/Whirl.lean) · 21 public theorems · 5 definitions · 901 lines

This module constructs the whirl matroids $\mathcal{W}^r$ (`Matroid.whirl r`) on `Fin (2 * r)` by relaxing the rim circuit–hyperplane `Matroid.wheelRim r` of the wheel cycle matroid $M(W_r)$ for $r \ge 3$ (with $\mathcal{W}^2 = U_{2,4}$ and uniform base cases for $r < 3$), establishes their rank, simplicity, non-binarity for $r \ge 2$, and the explicit ternary representation, triangle structure, and self-duality of $\mathcal{W}^3$, and proves isomorphism recognition criteria for rank-$3$ simple matroids on $4$, $5$, and $6$ elements from their $3$-element dependent sets. All results are proved under standard Lean axioms.

**Main declarations**

- **Wheel rim & circuit–hyperplane**: `Matroid.wheelRim`, `Matroid.wheelRim_def`, `Matroid.mem_wheelRim_iff`, `Matroid.wheelRim_ncard`, `Matroid.wheelRim_isCircuitHyperplane`.
- **Whirl family $\mathcal{W}^r$**: `Matroid.whirl`, `Matroid.whirl_def`, `Matroid.whirl_of_three_le`, `Matroid.whirl_of_lt_three`, `Matroid.whirl_ground`, `Matroid.instFiniteWhirl`, `Matroid.whirl_rank`, `Matroid.whirl_two_eq_unif`, `Matroid.whirl_simple_iff`, `Matroid.whirl_simple_of_two_le`, `Matroid.whirl_not_isBinary_of_two_le`.
- **Rank-$3$ whirl $\mathcal{W}^3$**: `Matroid.whirl_three_three_dep_iff`, `Matroid.whirl_three_isTernary`, `Matroid.not_isBinary_whirl_three`, `Matroid.whirl_three_dual_isIso`.
- **Small rank-$3$ simple recognition**: `Matroid.isIso_unif_two_three_sum_unif_one_one_of_unique_three_dep`, `Matroid.isIso_twoSumSum_unif_two_three_unif_two_four_of_unique_three_dep`, `Matroid.isIso_parallelConnSum_unif_two_three_of_two_three_dep`, `Matroid.isIso_whirl_three_of_three_dep`.

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Tutte 1966](https://doi.org/10.4153/cjm-1966-129-2), *Connectivity in Matroids*; [Tutte 1958](https://doi.org/10.1090/s0002-9947-1958-0101526-0), *A Homotopy Theorem for Matroids, I*


