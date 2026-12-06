# Heffter Array

Area `PaperLib.Combinatorics.HeffterArray` of DeepMind's PaperLib: 11 modules, 470 public theorems, 120 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArchdeaconEmbedding` | 36 | Archdeacon Embeddings of Complete Graphs from Heffter Arrays |
| `Basic` | 101 | Heffter Arrays, Quasi-Heffter Arrays, Simple Orderings, and Cycle Permutations |
| `BurattiConstruction` | 39 | Dinitz--Mattern Compatible Orderings and Buratti's Rank-One Heffter Arrays |
| `Defs` | 140 | Relative Heffter Arrays: Subgroups, Partial Arrays, Diagonals, and Integer Equivalence |
| `DiagonalExistence` | 11 | Diagonal Existence Characterization for Integer Relative Heffter Arrays `H_k(n; k)` |
| `DiagonalShift` | 66 | Balanced Shiftable Arrays, Four-Diagonal Blocks, and List Overlays |
| `EvenBlock` | 17 | Even-Order Integer Relative Heffter Arrays `H_6(n; 6)` |
| `FiveDiagonal` | 18 | Five-Diagonal Relative Heffter Arrays `H_5(n; 5)` for `n ≡ 3 (mod 4)` |
| `Necessary` | 10 | Necessary Conditions for Integer Relative Heffter Arrays |
| `ShiftExtension` | 14 | Shift-Overlay Extension Criteria and Support Arithmetic for Heffter Arrays |
| `ThreeDiagonal` | 18 | Three-Diagonal Relative Heffter Arrays |

### Archdeacon Embeddings of Complete Graphs from Heffter Arrays

`PaperLib.Combinatorics.HeffterArray.ArchdeaconEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HeffterArray/ArchdeaconEmbedding.lean) · 36 public theorems · 7 definitions · 1,137 lines

This module formalizes Archdeacon's construction of orientable embeddings (rotation systems) of the complete graph `K_G` on a finite additive abelian group `G` from a quasi-Heffter array `QH(m, n; h, k)` equipped with row and column permutations `ωr, ωc : Equiv.Perm (entrySet A)`:

1. **Local rotation (`archdeaconLocalRot`)**: on `G \ {0}`, sends `a ∈ entrySet A` to `-ωr a` and `-a ∉ entrySet A` (with `a ∈ entrySet A`) to `ωc a`, forming a single cycle whenever `IsCompatibleOrdering ωr ωc` holds (`isSingleCycle_archdeaconLocalRot`).
2. **Global rotation (`archdeaconRot`)**: translates the local rotation across all vertices of `(⊤ : SimpleGraph G)`, yielding a valid graph rotation system (`isGraphRotation_archdeaconRot`) invariant under right translation `translationGraphIso g` (`translationGraphIso_comm_archdeaconRot`).
3. **Facial walks, face degrees, and biembeddings**: computes the `SimpleGraph.rotationFacePerm` and `archFacePerm` orbits, proves that every face incident to a dart `d` has degree `h` when `d.snd - d.fst ∈ entrySet A` and `k` otherwise (`rotationFaceDegree_archdeaconRot_of_mem`, `rotationFaceDegree_archdeaconRot_of_notMem`), and deduces that every undirected edge carries one `h`-face and one `k`-face (`exists_faceDegree_eq_h_and_k`).
4. **Simple-cycle boundary walks**: defines `faceBoundaryWalk` along `SimpleGraph.faceCycleEquiv`, proves `isCycle_faceBoundaryWalk_of_injOn`, and deduces that every face boundary walk of `archdeaconRot` is a simple cycle when `IsCompatibleOrdering ωr ωc` and all row and column orderings are simple (`isCycle_faceBoundaryWalk_archdeaconRot`).

**Main declarations**

- `HeffterArray.archdeaconLocalRot`, `HeffterArray.coe_archdeaconLocalRot_of_mem`, `HeffterArray.coe_archdeaconLocalRot_of_notMem`, `HeffterArray.coe_archdeaconLocalRot_symm_of_mem`, `HeffterArray.coe_archdeaconLocalRot_symm_of_notMem`, `HeffterArray.isSingleCycle_archdeaconLocalRot`.
- `HeffterArray.archdeaconRot`, `HeffterArray.archdeaconRot_fst`, `HeffterArray.archdeaconRot_snd`, `HeffterArray.archdeaconRot_symm_fst`, `HeffterArray.archdeaconRot_symm_snd`, `HeffterArray.isGraphRotation_archdeaconRot`.
- `HeffterArray.rotationFacePerm_archdeaconRot_fst`, `HeffterArray.rotationFacePerm_archdeaconRot_snd_of_mem`, `HeffterArray.rotationFacePerm_archdeaconRot_snd_of_notMem`, `HeffterArray.rotationFacePerm_archdeaconRot_pow_sub_of_mem`, `HeffterArray.rotationFacePerm_archdeaconRot_pow_fst_of_mem`, `HeffterArray.rotationFacePerm_archdeaconRot_pow_sub_of_notMem`, `HeffterArray.rotationFacePerm_archdeaconRot_pow_fst_of_notMem`, `HeffterArray.rotationFaceDegree_archdeaconRot_of_mem`, `HeffterArray.rotationFaceDegree_archdeaconRot_of_notMem`, `HeffterArray.exists_faceDegree_eq_h_and_k`.
- `HeffterArray.archFacePerm`, `HeffterArray.archFacePerm_def`, `HeffterArray.archFacePerm_apply`, `HeffterArray.archFacePerm_conj_rotationFacePerm`, `HeffterArray.archFacePerm_pow_fst_of_mem`, `HeffterArray.archFacePerm_pow_fst_of_notMem`.
- `HeffterArray.translationGraphIso`, `HeffterArray.translationGraphIso_apply`, `HeffterArray.translationGraphIso_symm_apply`, `HeffterArray.translationGraphIso_comm_archdeaconRot`, `HeffterArray.translationGraphIso_sharplyTransitive`, `HeffterArray.translationGraphIso_zero_apply`.
- `HeffterArray.faceBoundaryWalk`, `HeffterArray.length_faceBoundaryWalk`, `HeffterArray.isCycle_faceBoundaryWalk_of_injOn`, `HeffterArray.length_faceBoundaryWalk_archdeaconRot_of_mem`, `HeffterArray.length_faceBoundaryWalk_archdeaconRot_of_notMem`, `HeffterArray.isCycle_faceBoundaryWalk_archdeaconRot`.

**Literature-linked results**

- *theorem, exact match* — Formalizes Archdeacon's construction of orientable rotation-system biembeddings of complete graphs on finite abelian groups from quasi-Heffter arrays with compatible simple row and column orderings. (36 declarations; Archdeacon 2015; Archdeacon, Dinitz, Donovan & Yazıcı 2015)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Archdeacon 2015](https://doi.org/10.37236/4874), *Heffter Arrays and Biembedding Graphs on Surfaces*; [Archdeacon, Dinitz, Donovan & Yazıcı 2015](https://doi.org/10.1007/s10623-015-0076-4), *Square integer Heffter arrays with empty cells*


### Heffter Arrays, Quasi-Heffter Arrays, Simple Orderings, and Cycle Permutations

`PaperLib.Combinatorics.HeffterArray.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HeffterArray/Basic.lean) · 101 public theorems · 34 definitions · 1,230 lines

Flags: 2 formalization caveats

Foundational combinatorial and algebraic theory of partially filled arrays, quasi-Heffter arrays `QH(m, n; h, k)`, Heffter arrays `H(m, n; h, k)`, totally filled rectangular Heffter arrays `H(m, n)`, rank-one arrays over rings, simple and globally simple orderings, cycle permutations on row and column entry sets, and compatible ordering pairs for Archdeacon biembeddings.

**Main declarations**

- **Partially filled arrays**: `PartiallyFilledArray`, `partiallyFilledArray_def`, `ofMatrix`, `ofMatrix_apply`, `filledCells`, `filledCells_def`, `mem_filledCells_iff`, `filledCells_ofMatrix`, `rowFilledCount`, `rowFilledCount_def`, `rowFilledCount_ofMatrix`, `colFilledCount`, `colFilledCount_def`, `colFilledCount_ofMatrix`, `entries`, `entries_def`, `mem_entries_iff`, `entrySet`, `entrySet_def`, `mem_entrySet_iff`, `rowEntrySet`, `rowEntrySet_def`, `mem_rowEntrySet_iff`, `rowEntrySet_subset_entrySet`, `colEntrySet`, `colEntrySet_def`, `mem_colEntrySet_iff`, `colEntrySet_subset_entrySet`, `rowEntrySum`, `rowEntrySum_def`, `rowEntrySum_ofMatrix`, `colEntrySum`, `colEntrySum_def`, `colEntrySum_ofMatrix`.
- **Predicates**: `IsQuasiHeffterArray`, `isQuasiHeffterArray_def`, `isQuasiHeffterArray_iff`, `IsHeffterArray`, `isHeffterArray_def`, `isHeffterArray_iff`, `IsSquareHeffterArray`, `isSquareHeffterArray_def`, `isSquareHeffterArray_iff`, `IsRankOne`, `isRankOne_def`, `isRankOne_iff`, `isRankOne_ofMatrix_iff`.
- **Structural theorems**: `IsQuasiHeffterArray.card_entries_eq`, `IsQuasiHeffterArray.mul_eq_mul`, `IsQuasiHeffterArray.card_group_eq`, `IsQuasiHeffterArray.nodup_entries`, `IsQuasiHeffterArray.cell_inj`, `IsQuasiHeffterArray.zero_notMem_entrySet`, `IsQuasiHeffterArray.neg_notMem_entrySet`, `IsQuasiHeffterArray.mem_or_neg_mem`, `IsQuasiHeffterArray.entrySet_union_neg`, `IsQuasiHeffterArray.disjoint_entrySet_neg`, `isQuasiHeffterArray_iff_mem_or_neg`, `IsQuasiHeffterArray.card_rowEntrySet`, `IsQuasiHeffterArray.card_colEntrySet`, `IsQuasiHeffterArray.disjoint_rowEntrySet`, `IsQuasiHeffterArray.disjoint_colEntrySet`, `IsQuasiHeffterArray.biUnion_rowEntrySet`, `IsQuasiHeffterArray.biUnion_colEntrySet`, `IsHeffterArray.sum_rowEntrySet`, `IsHeffterArray.sum_colEntrySet`, `IsHeffterArray.three_le_of_pos`.
- **Orderings, cycles, and compatibility**: `SetOrdering`, `setOrdering_def`, `partialSum`, `partialSum_def`, `IsSimpleOrdering`, `isSimpleOrdering_def`, `isSimpleOrdering_iff`, `IsSimpleOrdering.sub_ne_zero`, `IsSimpleOrdering.sub_ne_zero_symm`, `isSimpleOrdering_iff_sub_ne_zero`, `IsSimpleOrdering.partialSum_ne_zero`, `cyclePerm`, `cyclePerm_apply`, `cyclePerm_symm_apply`, `cyclePerm_sameCycle`, `minimalPeriod_cyclePerm`, `sum_cyclePerm_orbit`, `coe_partitionPerm_apply_of_mem`, `rowPerm`, `coe_rowPerm_apply_of_mem`, `coe_rowPerm_symm_apply_of_mem`, `rowPerm_mem_rowEntrySet_iff`, `minimalPeriod_rowPerm`, `sum_rowPerm_orbit`, `colPerm`, `coe_colPerm_apply_of_mem`, `coe_colPerm_symm_apply_of_mem`, `colPerm_mem_colEntrySet_iff`, `minimalPeriod_colPerm`, `sum_colPerm_orbit`, `IsSingleCycle`, `isSingleCycle_def`, `isSingleCycle_iff`, `isSingleCycle_iff_minimalPeriod_eq_card`, `IsCompatibleOrdering`, `isCompatibleOrdering_def`, `isCompatibleOrdering_iff`, `isCompatibleOrdering_comm`, `naturalRowOrdering`, `reverseRowOrdering`, `naturalColOrdering`, `IsGloballySimple`, `isGloballySimple_def`, `isGloballySimple_iff`, `isGloballySimple_ofMatrix_iff`.

**Literature-linked results**

- *theorem, exact match* — Develops partially filled arrays, quasi-Heffter, Heffter, square Heffter, and rank-one arrays, simple and globally simple orderings, row and column cycle permutations, and compatible ordering pairs. (101 declarations; Archdeacon 2015; Archdeacon, Dinitz, Donovan & Yazıcı 2015; Cavenagh, Dinitz, Donovan & Yazıcı 2019)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Horadam 2007](https://doi.org/10.1515/9781400842902), *Hadamard Matrices and Their Applications*; [Archdeacon 2015](https://doi.org/10.37236/4874), *Heffter Arrays and Biembedding Graphs on Surfaces*; [Archdeacon, Dinitz, Donovan & Yazıcı 2015](https://doi.org/10.1007/s10623-015-0076-4), *Square integer Heffter arrays with empty cells*; [Cavenagh, Dinitz, Donovan & Yazıcı 2019](https://doi.org/10.26493/1855-3974.1817.b97), *The existence of square non-integer Heffter arrays*


### Dinitz--Mattern Compatible Orderings and Buratti's Rank-One Heffter Arrays

`PaperLib.Combinatorics.HeffterArray.BurattiConstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HeffterArray/BurattiConstruction.lean) · 39 public theorems · 10 definitions · 930 lines

Combinatorial compatibility of row and column cycle permutations via the Dinitz--Mattern construction and Buratti's rank-one globally simple Heffter arrays over finite fields of odd order `2 * m * n + 1`.

**Main declarations**

- **Dinitz--Mattern compatible orderings**: `dmRowStep`, `dmRowStep_def`, `dmRowStep_apply`, `dmRowStep_symm_apply`, `dmColStep`, `dmColStep_def`, `dmColStep_apply`, `dmColStep_symm_apply`, `isSingleCycle_dmColStep_mul_dmRowStep`, `row_injective_of_uncurry_injective`, `col_injective_of_uncurry_injective`, `dinitzMatternRowOrderings`, `dinitzMatternRowOrderings_def`, `dinitzMatternRowOrderings_of_lt`, `dinitzMatternRowOrderings_of_not_lt`, `dinitzMatternRowOrderings_zero`, `biUnion_rowEntrySet_ofMatrix`, `disjoint_rowEntrySet_ofMatrix`, `biUnion_colEntrySet_ofMatrix`, `disjoint_colEntrySet_ofMatrix`, `matrixRowPerm`, `coe_matrixRowPerm_apply_of_mem`, `matrixColPerm`, `coe_matrixColPerm_apply_of_mem`, `matrixRowPerm_eq_rowPerm`, `matrixColPerm_eq_colPerm`, `dinitzMattern_isCompatibleOrdering`, `natural_isCompatibleOrdering`.
- **Buratti's finite-field construction**: `burattiMatrix`, `burattiMatrix_def`, `burattiMatrix_apply`, `burattiArray`, `burattiArray_def`, `burattiArray_apply`, `burattiMatrix_row_injective`, `burattiMatrix_col_injective`, `burattiMatrix_injective`, `burattiMatrix_ne_neg`, `burattiArray_isRankOne`, `burattiArray_isQuasiHeffterArray`, `burattiArray_isSquareHeffterArray`, `burattiArray_isGloballySimple`, `exists_orderOf_eq_of_card_eq`, `witnessEps31`, `witnessXi31`, `burattiWitness_isSquareHeffterArray`, `burattiWitness_isRankOne`, `burattiWitness_isGloballySimple`.

**Literature-linked results**

- *theorem, close match* — Proves the Dinitz-Mattern compatible-ordering theorem for rectangular arrays and constructs rank-one globally simple Heffter arrays over finite fields of odd order. (39 declarations; Archdeacon 2015; Dinitz & Wanless 2017; Cavenagh, Dinitz, Donovan & Yazıcı 2019)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Horadam 2007](https://doi.org/10.1515/9781400842902), *Hadamard Matrices and Their Applications*; [Archdeacon 2015](https://doi.org/10.37236/4874), *Heffter Arrays and Biembedding Graphs on Surfaces*; [Dinitz & Wanless 2017](https://doi.org/10.26493/1855-3974.1121.fbf), *The existence of square integer Heffter arrays*; [Cavenagh, Dinitz, Donovan & Yazıcı 2019](https://doi.org/10.26493/1855-3974.1817.b97), *The existence of square non-integer Heffter arrays*


### Relative Heffter Arrays: Subgroups, Partial Arrays, Diagonals, and Integer Equivalence

`PaperLib.Combinatorics.HeffterArray.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HeffterArray/Defs.lean) · 140 public theorems · 33 definitions · 1,083 lines

Flags: 3 formalization caveats

Foundations for relative Heffter arrays `H_t(n; k)` over `ZMod (2 * n * k + t)`:

- `relativeStep`, `relativeSubgroup`, `mem_relativeSubgroup_iff`, `card_relativeSubgroup`, and `ZMod.valMinAbs` bounds outside `relativeSubgroup`.
- Partially filled `n × n` arrays (`rowCount`, `colCount`, `rowSum`, `colSum`, `AppearsIn`, `mapArray`, `transposeArray`, `negArray`, `DisjointCells`, `overlayArray`, `supportFinset`, `allowedSupport`, `card_allowedSupport`) and diagonal fills (`diagSet`, `diagCell`, `diagFill`).
- `IsRelativeHeffterArray`, `liftSigned`, `IsIntRelativeHeffterArray`, `IsIntRelativeHeffterArrayInt`, `ofIntArray`, bidirectional lifting equivalence, `.transpose`/ `.neg` invariance, bundled `RelativeHeffterArray` / `IntRelativeHeffterArray`, `isIntRelativeHeffterBool`, and `3 × 3` positive and negative witnesses.

**Main declarations**

- `HeffterArray.relativeStep`, `HeffterArray.relativeSubgroup`, `HeffterArray.mem_relativeSubgroup_iff`, `HeffterArray.card_relativeSubgroup`, `HeffterArray.neg_ne_self_of_notMem_relativeSubgroup`, `HeffterArray.valMinAbs_neg_of_notMem_relativeSubgroup`, `HeffterArray.natAbs_valMinAbs_pos_of_notMem_relativeSubgroup`, `HeffterArray.not_dvd_natAbs_valMinAbs_of_notMem_relativeSubgroup`.
- `HeffterArray.rowCount`, `HeffterArray.colCount`, `HeffterArray.rowSum`, `HeffterArray.colSum`, `HeffterArray.AppearsIn`, `HeffterArray.mapArray`, `HeffterArray.transposeArray`, `HeffterArray.negArray`, `HeffterArray.DisjointCells`, `HeffterArray.overlayArray`, `HeffterArray.supportFinset`, `HeffterArray.allowedSupport`, `HeffterArray.card_allowedSupport`, `HeffterArray.diagSet`, `HeffterArray.diagFill`.
- `HeffterArray.IsRelativeHeffterArray`, `HeffterArray.liftSigned`, `HeffterArray.IsIntRelativeHeffterArray`, `HeffterArray.IsIntRelativeHeffterArrayInt`, `HeffterArray.ofIntArray`, `HeffterArray.IsIntRelativeHeffterArrayInt.toIsIntRelativeHeffterArray`, `HeffterArray.IsIntRelativeHeffterArray.toIsIntRelativeHeffterArrayInt`, `HeffterArray.exists_isIntRelativeHeffterArray_iff_int`, `HeffterArray.RelativeHeffterArray`, `HeffterArray.IntRelativeHeffterArray`, `HeffterArray.isIntRelativeHeffterBool`, `HeffterArray.isIntRelativeHeffterArrayInt_of_bool`, `HeffterArray.witnessIntRelativeHeffterThree`, `HeffterArray.not_isIntRelativeHeffterArray_empty_three`.

**Literature-linked results**

- *theorem, close match* — Develops relative subgroups in cyclic groups, partially filled square arrays, diagonal fills, modular and integer relative Heffter arrays, and bidirectional lifting equivalences between modular and integer formulations. (140 declarations; Archdeacon 2015; Archdeacon, Dinitz, Donovan & Yazıcı 2015; Archdeacon, Boothby & Dinitz 2016)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Horadam 2007](https://doi.org/10.1515/9781400842902), *Hadamard Matrices and Their Applications*; [Archdeacon 2015](https://doi.org/10.37236/4874), *Heffter Arrays and Biembedding Graphs on Surfaces*; [Archdeacon, Dinitz, Donovan & Yazıcı 2015](https://doi.org/10.1007/s10623-015-0076-4), *Square integer Heffter arrays with empty cells*; [Archdeacon, Boothby & Dinitz 2016](https://doi.org/10.1002/jcd.21520), *Tight Heffter Arrays Exist for all Possible Values*


### Diagonal Existence Characterization for Integer Relative Heffter Arrays `H_k(n; k)`

`PaperLib.Combinatorics.HeffterArray.DiagonalExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HeffterArray/DiagonalExistence.lean) · 11 public theorems · 1 definitions · 707 lines

Unconditional formalization of the Costa–Morini–Pasotti–Pellegrini (2020) characterization of diagonal integer relative Heffter arrays `H_k(n; k)` for `3 ≤ k ≤ n`:

- Case-by-case shifted overlay constructions realizing `IsIntRelativeHeffterArrayInt n k k`:
- `k % 4 = 0` (`4 ≤ k ≤ n`) via shifted `sh1Array`;
- `k % 4 = 2` with `Even n` (`6 ≤ k ≤ n`) via `heffter6Even` and shifted `sh1BlockArray`;
- `k % 4 = 3` with `n % 4 = 0 ∨ n % 4 = 3` (`3 ≤ k ≤ n`) via `heffter3Mod0`/`heffter3Mod3` and shifted `sh2Array`;
- `k % 4 = 1` with `n % 4 = 3` (`5 ≤ k ≤ n`) via `heffter5Mod3` and non-wrapping shifted `sh2Array` layers;
- `k % 4 = 1` with `4 ∣ n` (`9 ≤ k ≤ n`) via `heffter3Mod0`, shifted `sh3BlockArray`, and shifted `sh2BlockArray`.
- Full necessary-and-sufficient characterization `exists_intRelativeHeffterArray_diag_iff_ne_five` for `3 ≤ k ≤ n` with `k ≠ 5`, together with `exists_intRelativeHeffterArray_five_of_mod_four_eq_three` for `k = 5, n % 4 = 3`, concrete positive witness (`n = k = 4`), and sharpness counterexamples (`n = 7, k = 6` and `n = 6, k = 5`).

**Main declarations**

- `HeffterArray.exists_intRelativeHeffterArrayInt_mod_four_zero`, `HeffterArray.exists_intRelativeHeffterArrayInt_mod_four_two`, `HeffterArray.exists_intRelativeHeffterArrayInt_mod_four_three`, `HeffterArray.exists_intRelativeHeffterArrayInt_mod_four_one_mod_three`, `HeffterArray.exists_intRelativeHeffterArrayInt_mod_four_one_mod_zero`.
- `HeffterArray.exists_intRelativeHeffterArray_diag_of_ne_five`, `HeffterArray.exists_intRelativeHeffterArray_diag_iff_ne_five`, `HeffterArray.exists_intRelativeHeffterArray_five_of_mod_four_eq_three`.
- `HeffterArray.exists_intRelativeHeffterArray_four_four`, `HeffterArray.not_exists_intRelativeHeffterArray_seven_six`, `HeffterArray.not_exists_intRelativeHeffterArray_six_five`.

**Literature-linked results**

- *theorem, exact match* — Proves the necessary and sufficient existence characterization for diagonal integer relative Heffter arrays across residue classes modulo four via shifted diagonal block overlays. (11 declarations; Costa, Pasotti & Pellegrini 2020; Morini & Pellegrini 2020; Archdeacon, Dinitz, Donovan & Yazıcı 2015)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Horadam 2007](https://doi.org/10.1515/9781400842902), *Hadamard Matrices and Their Applications*; [Costa, Pasotti & Pellegrini 2020](https://doi.org/10.26493/1855-3974.2110.6f2), *Relative Heffter arrays and biembeddings*; [Morini & Pellegrini 2020](https://doi.org/10.1016/j.disc.2020.112088), *On the existence of integer relative Heffter arrays*; [Archdeacon, Dinitz, Donovan & Yazıcı 2015](https://doi.org/10.1007/s10623-015-0076-4), *Square integer Heffter arrays with empty cells*


### Balanced Shiftable Arrays, Four-Diagonal Blocks, and List Overlays

`PaperLib.Combinatorics.HeffterArray.DiagonalShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HeffterArray/DiagonalShift.lean) · 66 public theorems · 20 definitions · 1,327 lines

Infrastructure for shiftable partial integer arrays used to construct relative Heffter arrays:

- `IsBalancedShiftable`, `shiftEntry`, `shiftArray`, sign/count/disjointness/support invariance, and row/column sum preservation under shifting.
- Four-diagonal balanced shiftable arrays `sh1Array` (4 consecutive diagonals, support `[1, 4n + 1] \ {2n + 1}`) and `sh2Array` (two pairs of adjacent diagonals, support `[1, 4n + 2] \ {n + 1, 3n + 2}`).
- Block-diagonal index `blockDiagIdx`, `disjointCells_of_blockDiag`, and `2 × 2` block-diagonal balanced shiftable arrays `sh1BlockArray`, `sh2BlockArray`, and `sh3BlockArray`.
- List overlay `overlayList` with `Pairwise DisjointCells` additivity for counts, sums, supports, and cell disjointness against external arrays.

**Main declarations**

- `HeffterArray.IsBalancedShiftable`, `HeffterArray.shiftEntry`, `HeffterArray.shiftArray`, `HeffterArray.isBalancedShiftable_shiftArray`, `HeffterArray.rowSum_shiftArray`, `HeffterArray.colSum_shiftArray`, `HeffterArray.rowSum_shiftArray_eq_zero`, `HeffterArray.colSum_shiftArray_eq_zero`, `HeffterArray.supportFinset_shiftArray`.
- `HeffterArray.sh1Array`, `HeffterArray.isBalancedShiftable_sh1Array`, `HeffterArray.rowSum_sh1Array`, `HeffterArray.colSum_sh1Array`, `HeffterArray.supportFinset_sh1Array`, `HeffterArray.sh2Array`, `HeffterArray.isBalancedShiftable_sh2Array`, `HeffterArray.rowSum_sh2Array`, `HeffterArray.colSum_sh2Array`, `HeffterArray.supportFinset_sh2Array`.
- `HeffterArray.blockDiagIdx`, `HeffterArray.disjointCells_of_blockDiag`, `HeffterArray.sh1BlockArray`, `HeffterArray.isBalancedShiftable_sh1BlockArray`, `HeffterArray.supportFinset_sh1BlockArray`, `HeffterArray.sh2BlockArray`, `HeffterArray.isBalancedShiftable_sh2BlockArray`, `HeffterArray.supportFinset_sh2BlockArray`, `HeffterArray.sh3BlockArray`, `HeffterArray.isBalancedShiftable_sh3BlockArray`, `HeffterArray.supportFinset_sh3BlockArray`.
- `HeffterArray.overlayList`, `HeffterArray.disjointCells_overlayList_left`, `HeffterArray.disjointCells_overlayList_right`, `HeffterArray.rowCount_overlayList`, `HeffterArray.colCount_overlayList`, `HeffterArray.rowSum_overlayList`, `HeffterArray.colSum_overlayList`, `HeffterArray.supportFinset_overlayList`.

**Literature-linked results**

- *theorem, exact match* — Develops balanced shiftable partial integer arrays, entry shifting preserving zero row and column sums, four-diagonal and two-by-two block-diagonal shiftable building blocks, and disjoint list overlays. (66 declarations; Costa, Pasotti & Pellegrini 2020; Morini & Pellegrini 2020; Archdeacon, Dinitz, Donovan & Yazıcı 2015)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Horadam 2007](https://doi.org/10.1515/9781400842902), *Hadamard Matrices and Their Applications*; [Costa, Pasotti & Pellegrini 2020](https://doi.org/10.26493/1855-3974.2110.6f2), *Relative Heffter arrays and biembeddings*; [Morini & Pellegrini 2020](https://doi.org/10.1016/j.disc.2020.112088), *On the existence of integer relative Heffter arrays*; [Archdeacon, Dinitz, Donovan & Yazıcı 2015](https://doi.org/10.1007/s10623-015-0076-4), *Square integer Heffter arrays with empty cells*


### Even-Order Integer Relative Heffter Arrays `H_6(n; 6)`

`PaperLib.Combinatorics.HeffterArray.EvenBlock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HeffterArray/EvenBlock.lean) · 17 public theorems · 4 definitions · 574 lines

Flags: 1 formalization caveat

Universal `2 × 2`-block construction `heffter6Even n` realizing an integer relative Heffter array `H_6(n; 6)` for every even integer `n ≥ 6`.

**Main declarations**

- `HeffterArray.heffter6Even`: universal `2 × 2`-block `Option ℤ` array for `H_6(n; 6)`.
- `HeffterArray.heffter6Even_mem_blockDiags`: filled cells lie on block diagonals `0, 1, 2`.
- `HeffterArray.rowCount_heffter6Even`, `HeffterArray.colCount_heffter6Even`: every row and column has `6` filled cells.
- `HeffterArray.rowSum_heffter6Even`, `HeffterArray.colSum_heffter6Even`: every row and column sums to `0` in `ℤ`.
- `HeffterArray.heffter6Even_ne_zero`: every filled entry of `heffter6Even n` is nonzero.
- `HeffterArray.supportFinset_heffter6Even`: support equals `allowedSupport n 6 6`.
- `HeffterArray.isIntRelativeHeffterArrayInt_heffter6Even`: `heffter6Even n` satisfies `IsIntRelativeHeffterArrayInt n 6 6` whenever `Even n` and `6 ≤ n`.
- `HeffterArray.isIntRelativeHeffterArray_heffter6Even`: modular reduction of `heffter6Even n` satisfies `IsIntRelativeHeffterArray n 6 6` whenever `Even n` and `6 ≤ n`.
- `HeffterArray.heffter6EvenArray`: bundled `IntRelativeHeffterArray n 6 6` for `Even n`, `6 ≤ n`.
- `HeffterArray.isIntRelativeHeffterArrayInt_heffter6Even_six`, `HeffterArray.not_isIntRelativeHeffterArrayInt_heffter6Even_four`, `HeffterArray.not_isIntRelativeHeffterArrayInt_heffter6Even_seven`: positive `n = 6` witness and hypothesis-sharpness checks for `6 ≤ n` and `Even n`.

**Literature-linked results**

- *theorem, exact match* — Constructs universal two-by-two block-diagonal integer relative Heffter arrays with six filled cells per row and column for all even orders at least six. (17 declarations; Costa, Pasotti & Pellegrini 2020; Morini & Pellegrini 2020; Dinitz & Wanless 2017)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Horadam 2007](https://doi.org/10.1515/9781400842902), *Hadamard Matrices and Their Applications*; [Costa, Pasotti & Pellegrini 2020](https://doi.org/10.26493/1855-3974.2110.6f2), *Relative Heffter arrays and biembeddings*; [Morini & Pellegrini 2020](https://doi.org/10.1016/j.disc.2020.112088), *On the existence of integer relative Heffter arrays*; [Dinitz & Wanless 2017](https://doi.org/10.26493/1855-3974.1121.fbf), *The existence of square integer Heffter arrays*


### Five-Diagonal Relative Heffter Arrays `H_5(n; 5)` for `n ≡ 3 (mod 4)`

`PaperLib.Combinatorics.HeffterArray.FiveDiagonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HeffterArray/FiveDiagonal.lean) · 18 public theorems · 8 definitions · 732 lines

Flags: 1 formalization caveat

Explicit construction of integer relative Heffter arrays `H_5(n; 5)` over `ZMod (10 * n + 5)` (represented in `Option ℤ` via `IsIntRelativeHeffterArrayInt n 5 5`) for every `n ≥ 7` with `n % 4 = 3`:

- An explicit `7 × 7` base array `heffter5Order7` supported on the five diagonals `c - r ∈ {0, 1, 2, 3, 4}` in `Fin 7`.
- A uniform five-diagonal formula `heffter5Mod3 n` for `n = 4 * m + 3` (`m = (n - 3) / 4 ≥ 2`, i.e., `11 ≤ n`) supported on the five pairwise distinct diagonals `{0, 1, ⟨m, _⟩, -1, -⟨m, _⟩}` in `Fin n`.

**Main declarations**

- `HeffterArray.heffter5Order7`, `HeffterArray.heffter5Order7_mem_diags`, `HeffterArray.isIntRelativeHeffterArrayInt_heffter5Order7`: explicit `7 × 7` integer relative Heffter array `H_5(7; 5)` and its verification.
- `HeffterArray.heffter5Mod3`, `HeffterArray.heffter5Mod3_seven`, `HeffterArray.heffter5Mod3_mem_diags`, `HeffterArray.rowCount_heffter5Mod3`, `HeffterArray.colCount_heffter5Mod3`, `HeffterArray.rowSum_heffter5Mod3`, `HeffterArray.colSum_heffter5Mod3`, `HeffterArray.supportFinset_heffter5Mod3`, `HeffterArray.isIntRelativeHeffterArrayInt_heffter5Mod3`, `HeffterArray.isIntRelativeHeffterArray_heffter5Mod3`: general five-diagonal construction of `H_5(n; 5)` for `n % 4 = 3`, `7 ≤ n`, and its verification.

**Literature-linked results**

- *theorem, exact match* — Constructs explicit five-diagonal integer relative Heffter arrays for order seven and for all orders at least eleven congruent to three modulo four. (18 declarations; Costa, Pasotti & Pellegrini 2020; Morini & Pellegrini 2020; Archdeacon, Dinitz, Donovan & Yazıcı 2015)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Horadam 2007](https://doi.org/10.1515/9781400842902), *Hadamard Matrices and Their Applications*; [Costa, Pasotti & Pellegrini 2020](https://doi.org/10.26493/1855-3974.2110.6f2), *Relative Heffter arrays and biembeddings*; [Morini & Pellegrini 2020](https://doi.org/10.1016/j.disc.2020.112088), *On the existence of integer relative Heffter arrays*; [Archdeacon, Dinitz, Donovan & Yazıcı 2015](https://doi.org/10.1007/s10623-015-0076-4), *Square integer Heffter arrays with empty cells*


### Necessary Conditions for Integer Relative Heffter Arrays

`PaperLib.Combinatorics.HeffterArray.Necessary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HeffterArray/Necessary.lean) · 10 public theorems · 0 definitions · 444 lines

Parity and modular divisibility obstructions for integer relative Heffter arrays `H_t(n; k)` and their diagonal specialization `t = k`:

- Parity of the sum of `allowedSupport n k t` (`even_sum_allowedSupport_of_isIntRelativeHeffterArrayInt`) and closed-form identity for `2 * ∑ m ∈ allowedSupport n k t, m` (`two_mul_sum_allowedSupport`).
- The three necessary conditions of Costa–Morini–Pasotti–Pellegrini (2020) for `IsIntRelativeHeffterArrayInt` and `IsIntRelativeHeffterArray`:
1. When `t ∣ n * k`, either `4 ∣ n * k`, or `4 ∣ n * k + t` with `t % 4 = 1 ∨ t % 4 = 3`.
2. When `t = 2 * n * k`, `Even k`.
3. When `t ≠ 2 * n * k` and `¬ t ∣ n * k`, `8 ∣ t + 2 * n * k`.
- Diagonal specialization `t = k` for `3 ≤ k ≤ n` (`IsIntRelativeHeffterArray.diag_necessity`) and nonexistence of integer `H_5(n; 5)` for `n % 4 = 1 ∨ n % 4 = 2`.

**Main declarations**

- `HeffterArray.even_sum_allowedSupport_of_isIntRelativeHeffterArrayInt`, `HeffterArray.two_mul_sum_allowedSupport`.
- `HeffterArray.IsIntRelativeHeffterArrayInt.nec_of_dvd`, `HeffterArray.IsIntRelativeHeffterArrayInt.even_of_eq_two_mul`, `HeffterArray.IsIntRelativeHeffterArrayInt.eight_dvd_of_not_dvd`.
- `HeffterArray.IsIntRelativeHeffterArray.nec_of_dvd`, `HeffterArray.IsIntRelativeHeffterArray.even_of_eq_two_mul`, `HeffterArray.IsIntRelativeHeffterArray.eight_dvd_of_not_dvd`.
- `HeffterArray.IsIntRelativeHeffterArray.diag_necessity`, `HeffterArray.not_exists_intRelativeHeffterArray_five_of_mod_four_eq_one_or_two`.

**Literature-linked results**

- *theorem, exact match* — Proves parity and modulo-four/modulo-eight divisibility obstructions for integer relative Heffter arrays and their diagonal specializations. (10 declarations; Costa, Pasotti & Pellegrini 2020; Morini & Pellegrini 2020; Archdeacon 2015)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Horadam 2007](https://doi.org/10.1515/9781400842902), *Hadamard Matrices and Their Applications*; [Costa, Pasotti & Pellegrini 2020](https://doi.org/10.26493/1855-3974.2110.6f2), *Relative Heffter arrays and biembeddings*; [Morini & Pellegrini 2020](https://doi.org/10.1016/j.disc.2020.112088), *On the existence of integer relative Heffter arrays*; [Archdeacon 2015](https://doi.org/10.37236/4874), *Heffter Arrays and Biembedding Graphs on Surfaces*


### Shift-Overlay Extension Criteria and Support Arithmetic for Heffter Arrays

`PaperLib.Combinatorics.HeffterArray.ShiftExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HeffterArray/ShiftExtension.lean) · 14 public theorems · 1 definitions · 496 lines

General machinery for extending diagonal integer relative Heffter arrays `H_k(n; k)` via cell-disjoint overlays of shifted balanced shiftable arrays:

- Overlay extension theorem `isIntRelativeHeffterArrayInt_overlayList` unifying shifted constructions with and without a non-balanced base array.
- Cell-disjointness criteria `disjointCells_of_diagOffset` (by diagonal offset in `Fin n`) and `blockDiagIdx_mem_three_diags` (mapping single tridiagonal offsets `{0, 1, -1}` in `Fin n` into block-diagonal offsets `{0, 1, -1}` in `Fin (n / 2)` for even `n ≥ 4`).
- Closed-form `allowedSupport n k k` characterizations and inductive extension identities (`allowedSupport_diag_even_add_four`, `allowedSupport_diag_odd_add_four`, `allowedSupport_diag_three_add_six`) matching shifted `sh1Array`, `sh1BlockArray`, `sh2Array`, `sh2BlockArray`, and `sh3BlockArray` supports.

**Main declarations**

- `HeffterArray.overlayList_eq_some_iff`, `HeffterArray.isIntRelativeHeffterArrayInt_overlayList`, `HeffterArray.overlayChain`, `HeffterArray.isIntRelativeHeffterArrayInt_overlayChain`.
- `HeffterArray.disjointCells_of_diagOffset`, `HeffterArray.blockDiagIdx_mem_three_diags`.
- `HeffterArray.relativeStep_diag`, `HeffterArray.mem_allowedSupport_diag`, `HeffterArray.allowedSupport_diag_zero`, `HeffterArray.allowedSupport_diag_even_add_four`, `HeffterArray.allowedSupport_diag_odd_add_four`, `HeffterArray.allowedSupport_diag_three_add_six`.

**Literature-linked results**

- *theorem, exact match* — Develops inductive overlay chains combining base integer relative Heffter arrays with shifted balanced arrays to increment the filled degree by multiples of four. (14 declarations; Costa, Pasotti & Pellegrini 2020; Morini & Pellegrini 2020; Archdeacon, Boothby & Dinitz 2016)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Horadam 2007](https://doi.org/10.1515/9781400842902), *Hadamard Matrices and Their Applications*; [Costa, Pasotti & Pellegrini 2020](https://doi.org/10.26493/1855-3974.2110.6f2), *Relative Heffter arrays and biembeddings*; [Morini & Pellegrini 2020](https://doi.org/10.1016/j.disc.2020.112088), *On the existence of integer relative Heffter arrays*; [Archdeacon, Boothby & Dinitz 2016](https://doi.org/10.1002/jcd.21520), *Tight Heffter Arrays Exist for all Possible Values*


### Three-Diagonal Relative Heffter Arrays

`PaperLib.Combinatorics.HeffterArray.ThreeDiagonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HeffterArray/ThreeDiagonal.lean) · 18 public theorems · 2 definitions · 978 lines

Explicit integer constructions of three-diagonal relative Heffter arrays `H_3(n; 3)` over `ZMod (6 * n + 3)` on diagonals `D_1` (`c - r = 0`), `D_2` (`c - r = 1`), and `D_n` (`c - r = -1`):

- `heffter3Mod0` for `4 ∣ n` and `4 ≤ n` (with explicit diagonal, lower subdiagonal, and upper superdiagonal evaluations, separated diagonal/outer support theorems, and full `IsIntRelativeHeffterArrayInt n 3 3` verification).
- `heffter3Mod3` for `n % 4 = 3` and `3 ≤ n` (with diagonal membership and full `IsIntRelativeHeffterArrayInt n 3 3` verification).

**Main declarations**

- `HeffterArray.heffter3Mod0`, `HeffterArray.heffter3Mod0_def`, `HeffterArray.heffter3Mod0_mem_diags`, `HeffterArray.heffter3Mod0_diag_apply`, `HeffterArray.heffter3Mod0_sub_apply`, `HeffterArray.heffter3Mod0_sup_apply`, `HeffterArray.heffter3Mod0_apply_of_ne`, `HeffterArray.supportFinset_heffter3Mod0_diag`, `HeffterArray.supportFinset_heffter3Mod0_outer`, `HeffterArray.isIntRelativeHeffterArrayInt_heffter3Mod0`.
- `HeffterArray.heffter3Mod3`, `HeffterArray.heffter3Mod3_def`, `HeffterArray.heffter3Mod3_mem_diags`, `HeffterArray.heffter3Mod3_diag_apply`, `HeffterArray.heffter3Mod3_sub_apply`, `HeffterArray.heffter3Mod3_sup_apply`, `HeffterArray.heffter3Mod3_apply_of_ne`, `HeffterArray.supportFinset_heffter3Mod3_diag`, `HeffterArray.supportFinset_heffter3Mod3_outer`, `HeffterArray.isIntRelativeHeffterArrayInt_heffter3Mod3`.

**Literature-linked results**

- *theorem, exact match* — Constructs explicit three-diagonal integer relative Heffter arrays for all orders at least three congruent to zero or three modulo four. (18 declarations; Costa, Pasotti & Pellegrini 2020; Morini & Pellegrini 2020; Archdeacon, Dinitz, Donovan & Yazıcı 2015)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Horadam 2007](https://doi.org/10.1515/9781400842902), *Hadamard Matrices and Their Applications*; [Costa, Pasotti & Pellegrini 2020](https://doi.org/10.26493/1855-3974.2110.6f2), *Relative Heffter arrays and biembeddings*; [Morini & Pellegrini 2020](https://doi.org/10.1016/j.disc.2020.112088), *On the existence of integer relative Heffter arrays*; [Archdeacon, Dinitz, Donovan & Yazıcı 2015](https://doi.org/10.1007/s10623-015-0076-4), *Square integer Heffter arrays with empty cells*


