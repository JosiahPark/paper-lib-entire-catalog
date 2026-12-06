# Young — Abacus – EdelmanGreene

Area `PaperLib.Combinatorics.Young` of DeepMind's PaperLib: 119 modules, 4,933 public theorems, 1,298 definitions. This file is part 1 of 2 (39 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Abacus` | 47 | Integer Beta-Numbers, Abacus Runners, and Core–Quotient Decomposition |
| `BarCore` | 66 | Bar-Core Partitions, Core Shifted Young Diagrams, and Doubled Distinct Cores |
| `BetaSet` | 80 | First-Column Beta-Sets, Finite-Set Inversions, and Hook-Length Divisibility |
| `BitableauOrder` | 75 | Lexicographic Order on Partitions, Last-Letter Order, and Bitableaux |
| `BoundedCoreBijection` | 36 | Bounded Partitions, $(k+1)$-Core Bijection, and $k$-Conjugation |
| `BoxDiagram` | 49 | Bounded Young Diagrams, Gaussian $q$-Binomials, and Lattice-Path Word Bijections |
| `BoxGeneratingSeries` | 64 | Box Generating Series, Self-Conjugate Odd Hooks, and Row-Multiplicity Division |
| `BoxLatticePath` | 29 | Lattice-Path Representation and First-Return Decomposition for `BoxDiagram` |
| `BoxSymmetricDiff` | 48 | Symmetric Differences, Box-Lattice Distances, and Rectangular Distance Sums |
| `BoxWienerFormula` | 30 | Closed Wiener Index Formula for Rectangular Young Diagrams |
| `CoarmColeg` | 37 | Coarms, Colegs, and Coarm/Coleg Length Geometry on Young Diagrams |
| `ColumnBumping` | 49 | Schensted Column Bumping, Multi-Column Insertion, and Bumping Route Comparison |
| `ColumnInsertion` | 72 | Canonical Highest-Weight Tableaux, Reverse Lattice Words, and Schensted Column Insertion |
| `ColumnInsertionExt` | 50 | Schensted Column Insertion and the Combinatorial Pieri Rule |
| `ColumnRMatrix` | 54 | Combinatorial R-Matrix on Single-Column Bounded Semistandard Tableaux |
| `ColumnSweep` | 17 | Single-Column Word Sweeps and Two-Sweep Dominance |
| `CoreConjectures` | 13 | Self-Conjugate $6$-Cores, the Hanusa–Nath Positivity Conjecture, and Ternary Quadratic Forms |
| `CoreHookProduct` | 23 | Zero-Sum Core Charges and Han's Hook–Vandermonde Identity |
| `CorePartition` | 91 | Core Partitions and Step-Complement Order Ideals |
| `CoreSeries` | 28 | Euler's Pentagonal Inverse and Core Partition Generating Series |
| `CoreTower` | 64 | Classification of 2-Cores, the 2-Core Tower, and Macdonald's 2-Adic Valuation Formula |
| `CoreTranspose` | 16 | Complement-Reversal of Bounded Beta-Sets and Conjugate Duality of Cores and Quotients |
| `CoreVector` | 41 | Core Vectors via Frobenius Symbols and Abaci |
| `Crystal/Charge` | 7 | Lascoux--Schützenberger Charge and Knuth Invariance |
| `Crystal/TypeACharge` | 54 | Type-`A` Kashiwara Crystal Operators, Kostka Symmetry, and `q`-Kostka Polynomials |
| `DecreasingSubsequence` | 17 | Decreasing Subsequences and Monotone Transport under Schensted Insertion |
| `DescendingPlanePartition` | 28 | Descending Plane Partitions, Class-`2` Bijections, and Set-Valued Shifted Plane Partitions |
| `DominanceKostka` | 24 | Dominance Positivity of Kostka Numbers, Two-Row Evaluations, and Corner-Removal Bounds |
| `DoubledPartition` | 91 | Strict Partitions, Signed Schubert Codes, and Doubled Young Diagrams |
| `DualTableau` | 86 | Dual Semistandard Young Tableaux, Conjugation, and Strip-Chain Decompositions |
| `DysonMacdonald` | 11 | Dyson's Expansion via Macdonald's $\widehat{A}_{t-1}$ Denominator Identity |
| `EdelmanGreene/Bump` | 40 | Strictly Increasing Tableaux and Edelman--Greene Row Bumping |
| `EdelmanGreene/CoxeterKnuth` | 11 | Coxeter--Knuth Invariance of Edelman--Greene Insertion |
| `EdelmanGreene/Dominant` | 11 | Dominant and Vexillary Edelman--Greene Tableaux and Stanley's Reduced-Word Theorem |
| `EdelmanGreene/Insertion` | 43 | Edelman--Greene Tableaux, Word Insertion, and the Reduced-Word Bijection |
| `EdelmanGreene/RowInsert` | 32 | Edelman--Greene Row Insertion and Reverse Row Insertion |
| `EdelmanGreene/TopRow` | 11 | Top-Row Characterization of Vexillary Edelman--Greene Tableaux |
| `EdelmanGreene/TripleBump` | 19 | Coxeter--Knuth Moves, Row-Bumping Word Operator, and Braid / Second Knuth Cases |
| `EdelmanGreene/Vexillary` | 32 | Inversion Diagrams and Vexillary (`2143`-Avoiding) Permutations |

### Integer Beta-Numbers, Abacus Runners, and Core–Quotient Decomposition

`PaperLib.Combinatorics.Young.Abacus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/Abacus.lean) · 47 public theorems · 10 definitions · 893 lines

Flags: 1 formalization caveat

This module develops unshifted integer $\beta$-numbers, $p$-abacus runners, $c$-shifted $\beta$-sets, Maya sets in $\mathbb{Z}$, $p$-core integer partition counts, and the canonical James–Kerber $p$-core / $p$-quotient decomposition of Young diagrams:

1. **Integer $\beta$-numbers, $p$-abacus runners, and shifted $\beta$-sets**: `YoungDiagram.intBetaNumber` ($\beta_i^{\mathbb{Z}}(\mu) = \mu_i - i \in \mathbb{Z}$), `YoungDiagram.abacusRunner`, `YoungDiagram.shiftedBetaSet`, and top-row prepending `YoungDiagram.consRow` connect directly to `TauCeti`'s bounded `YoungDiagram.betaNumber`, furnishing the Frobenius row hook-gap characterization `YoungDiagram.exists_mem_and_hookLength_eq_iff` and the three-way James–Kerber $p$-core characterization `YoungDiagram.isCore_tfae`.
2. **Core counts on integer partitions**: `Nat.Partition.numPCorePartitions` counts $p$-core partitions of $n$, with exact evaluations at $n = 0$, $n = 1$ ($p \ge 2$), and $p = 1$, and strict positivity for $n < p$.
3. **Maya sets and the $p$-core / $p$-quotient bijection**: `Abacus.IsMayaSet`, finite interval cutoffs `Abacus.mayaCutoffFinset`, and runner interleaving `Abacus.interleaveRunners` yield unique charge-diagram representations (`Abacus.IsMayaSet.existsUnique_shiftedBetaSet`) and the canonical equivalence `YoungDiagram.pCoreQuotientEquiv` with runner-charge tuple `YoungDiagram.pAbacusCharge` and exact cell-weight identity $|\mu| = |\mu_{\mathrm{core}}| + p \sum_{r = 0}^{p - 1} |\nu_r|$ (`YoungDiagram.card_eq_card_pCore_add_mul_sum_pQuotient`).

**Main declarations**

- `YoungDiagram.intBetaNumber`, `YoungDiagram.abacusRunner`, `YoungDiagram.shiftedBetaSet`, `YoungDiagram.consRow`, `YoungDiagram.exists_mem_and_hookLength_eq_iff`, `YoungDiagram.isCore_iff_intBetaNumber_sub_mem`, `YoungDiagram.isCore_iff_abacusRunner_pred_mem`, `YoungDiagram.isCore_tfae`: unshifted integer $\beta$-numbers, $p$-abacus runners, shifted $\beta$-sets, top-row prepending, and James–Kerber abacus characterizations.
- `Nat.Partition.numPCorePartitions`, `Nat.Partition.numPCorePartitions_zero`, `Nat.Partition.numPCorePartitions_one`, `Nat.Partition.numPCorePartitions_one_left`, `Nat.Partition.numPCorePartitions_pos_of_lt`: $p$-core integer partition counts and positivity.
- `Abacus.IsMayaSet`, `Abacus.IsMayaSet.existsUnique_shiftedBetaSet`, `Abacus.mayaCutoffFinset`, `Abacus.interleaveRunners`: Maya sets, unique charge-diagram decomposition, finite cutoffs, and runner interleaving.
- `YoungDiagram.pCoreQuotientEquiv`, `YoungDiagram.pAbacusCharge`, `YoungDiagram.abacusRunner_eq_shiftedBetaSet_pCoreQuotientEquiv`, `YoungDiagram.abacusRunner_pCoreQuotientEquiv_fst_eq_shiftedBetaSet_bot`, `YoungDiagram.pCoreQuotientEquiv_eq_iff`, `YoungDiagram.pCoreQuotientEquiv_symm_eq_iff`, `YoungDiagram.card_eq_card_pCore_add_mul_sum_pQuotient`: canonical $p$-core / $p$-quotient bijection, runner-charge characterizations, and cell-weight identity.

**Sources**: [James & Kerber 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Garvan, Kim & Stanton 1990](https://doi.org/10.1007/bf01231493), *Cranks and t-cores*; [Granville & Ono 1996](https://doi.org/10.1090/s0002-9947-96-01481-x), *Defect zero p-blocks for finite simple groups*


### Bar-Core Partitions, Core Shifted Young Diagrams, and Doubled Distinct Cores

`PaperLib.Combinatorics.Young.BarCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/BarCore.lean) · 66 public theorems · 19 definitions · 1,456 lines

Flags: 1 formalization caveat

This module develops shifted hook lengths, bar lengths of strict partitions, bar-core partitions, $s$-core shifted Young diagrams ($s$-CSYDs), and doubled distinct $s$-core partitions:

1. **Shifted hook lengths and $s$-CSYDs**: `ShiftedYoungDiagram.shiftedHookLength`, `ShiftedYoungDiagram.rowShiftedHooks`, `ShiftedYoungDiagram.shiftedHookSet`, and the CSYD predicates `ShiftedYoungDiagram.IsCSYD`, `ShiftedYoungDiagram.IsPairCSYD`, and `ShiftedYoungDiagram.IsMultiCSYD`.
2. **Doubled distinct partitions**: `ShiftedYoungDiagram.doubled` constructs the doubled distinct Young diagram $\lambda\lambda$ of a shifted diagram via `YoungDiagram.ofFrobenius`, alongside `YoungDiagram.IsDoubledDistinct`, `YoungDiagram.equivDoubledDistinct`, cell-size identity $|\lambda\lambda| = 2|\lambda|$, and an exact hook-set decomposition.
3. **Bar lengths, bar-core characterization, and CSYD / doubled-distinct bridges**: `YoungDiagram.barLengthsAt` and `YoungDiagram.IsBarCore` formalize bar lengths and $\overline{s}$-cores, proving the row bar-hook identity (`ShiftedYoungDiagram.barLengthsAt_eq`), the Wang--Yang characterization (`YoungDiagram.isBarCore_iff_wangYang`), and characterizations of doubled distinct $s$-cores (`ShiftedYoungDiagram.isCore_doubled_iff`) and $s$-CSYDs (`ShiftedYoungDiagram.isCSYD_iff_isBarCore`), together with concrete benchmark witnesses.

**Main declarations**

- `ShiftedYoungDiagram.shiftedHookLength`, `ShiftedYoungDiagram.shiftedHookSet`, `ShiftedYoungDiagram.IsCSYD`, `ShiftedYoungDiagram.IsPairCSYD`, `ShiftedYoungDiagram.IsMultiCSYD`.
- `ShiftedYoungDiagram.doubled`, `YoungDiagram.IsDoubledDistinct`, `YoungDiagram.equivDoubledDistinct`, `ShiftedYoungDiagram.card_doubled`, `ShiftedYoungDiagram.shiftedHookSet_union_diag_eq_doubled`.
- `YoungDiagram.barLengthsAt`, `YoungDiagram.IsBarCore`, `YoungDiagram.IsPairBarCore`, `YoungDiagram.IsMultiBarCore`, `Nat.Partition.IsBarCore`, `Nat.Partition.IsCSYD`, `Nat.Partition.IsDoubledDistinct`.
- `ShiftedYoungDiagram.barLengthsAt_eq`, `YoungDiagram.isBarCore_iff_wangYang`, `ShiftedYoungDiagram.isCore_doubled_iff`, `ShiftedYoungDiagram.isCSYD_iff_isBarCore`.

**Sources**: [James & Kerber 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Morris 1965](https://doi.org/10.4153/cjm-1965-055-0), *The Spin Representation of the Symmetric Group*; [Morris 1962](https://doi.org/10.1112/plms/s3-12.1.55), *The Spin Representation of the Symmetric Group*


### First-Column Beta-Sets, Finite-Set Inversions, and Hook-Length Divisibility

`PaperLib.Combinatorics.Young.BetaSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/BetaSet.lean) · 80 public theorems · 11 definitions · 920 lines

This module develops the combinatorics of first-column hook $\beta$-sets of Young diagrams and integer partitions, finite-set inversion statistics and $d$-quotient bounds, $M$-padded $\beta$-sets and column gaps, and the unconditional and coprime-weighted hook-length divisibility bounds:

1. **First-column hook $\beta$-sets and bijective reconstruction**: `YoungDiagram.firstColHook`, `YoungDiagram.betaSet`, and `Nat.Partition.betaSet` package the first-column hook lengths of a Young diagram or integer partition, bridging directly to `YoungDiagram.betaNumber` at $r = \mu'_0$. Using the decreasing enumeration `YoungDiagram.betaDescElem`, the reconstruction map `YoungDiagram.ofBetaSet` furnishes the canonical equivalence `YoungDiagram.equivBetaSet` between Young diagrams and finite sets of positive natural numbers, together with the size identity $|\mu| + \binom{|\beta(\mu)|}{2} = \sum_{h \in \beta(\mu)} h$ and the James–Kerber abacus characterization of hook lengths (`YoungDiagram.exists_mem_hookLength_eq_iff_betaSet`).
2. **Finite-set inversions and $d$-core quotient bounds**: `Finset.invCount`, the $d$-core model set `Finset.coreSet`, and the residue quotient set `Finset.quotSet` satisfy the inversion-sum identity `Finset.invCount_add_choose_two` and the $d$-quotient bounds `Finset.mul_sum_invCount_quotSet_le` and `Finset.sum_card_range_div_sdiff_quotSet_le`.
3. **$M$-padded $\beta$-sets, column gaps, and hook-length divisibility**: `YoungDiagram.paddedBetaSet` and `YoungDiagram.gapOfCol` relate cell hook lengths to gaps in the $M$-padded $\beta$-set (`YoungDiagram.invCount_paddedBetaSet`), yielding the hook-divisibility bounds `YoungDiagram.card_filter_dvd_hookLength_le`, `YoungDiagram.card_filter_dvd_hookLength_mul_le`, `Nat.Partition.card_filter_dvd_hookLength_le`, and `Nat.Partition.card_filter_dvd_hookLength_mul_le`.

**Main declarations**

- `YoungDiagram.firstColHook`, `YoungDiagram.betaSet`, `Nat.Partition.betaSet`, `YoungDiagram.betaDescElem`, `YoungDiagram.ofBetaSet`, `YoungDiagram.equivBetaSet`: first-column hook lengths, $\beta$-sets, diagram reconstruction, and canonical equivalence with finite subsets of $\mathbb{N}_{>0}$.
- `YoungDiagram.card_add_choose_two_betaSet`, `YoungDiagram.card_eq_sum_betaSet_sub_choose_two`, `YoungDiagram.card_ofBetaSet`: size identities for $\beta$-sets.
- `YoungDiagram.firstColHook_sub_hookLength_notMem_betaSet`, `YoungDiagram.exists_lt_rowLen_hookLength_eq_of_sub_notMem_betaSet`, `YoungDiagram.exists_mem_hookLength_eq_iff_betaSet`: James–Kerber abacus characterization of hook lengths.
- `Finset.invCount`, `Finset.coreSet`, `Finset.quotSet`, `Finset.invCount_add_choose_two`, `Finset.mul_sum_invCount_quotSet_le`, `Finset.sum_card_range_div_sdiff_quotSet_le`: finite-set inversion count, $d$-core model sets, residue quotient sets, and $d$-quotient inversion bounds.
- `YoungDiagram.paddedBetaSet`, `YoungDiagram.gapOfCol`, `YoungDiagram.invCount_paddedBetaSet`, `YoungDiagram.card_filter_dvd_hookLength_le`, `YoungDiagram.card_filter_dvd_hookLength_mul_le`, `Nat.Partition.card_filter_dvd_hookLength_le`, `Nat.Partition.card_filter_dvd_hookLength_mul_le`: $M$-padded $\beta$-sets, column gaps, and hook-length divisibility bounds on Young diagrams and integer partitions.

**Sources**: [James & Kerber 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group*; [Frame, Robinson & Thrall 1954](https://doi.org/10.4153/cjm-1954-030-1), *The Hook Graphs of the Symmetric Group*; [Granville & Ono 1996](https://doi.org/10.1090/s0002-9947-96-01481-x), *Defect zero p-blocks for finite simple groups*


### Lexicographic Order on Partitions, Last-Letter Order, and Bitableaux

`PaperLib.Combinatorics.Young.BitableauOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/BitableauOrder.lean) · 75 public theorems · 23 definitions · 833 lines

This module develops three foundational total orders in symmetric-group combinatorics:

1. Lexicographic order on `YoungDiagram` and `Nat.Partition n` (`YoungDiagram.lexLT`, `YoungDiagram.lexLE`, `Nat.Partition.lexLT`, `Nat.Partition.lexLE`, `Nat.Partition.lexLinearOrder`), with dominance compatibility `not_dominates_of_lexLT`.
2. Young's last-letter order on tableaux and tabloids (`lastLetterLT`, `lastLetterLE`, `tabloidLastLetterLT`, `tabloidLastLetterLE`) and the column-subgroup leading-term theorem.
3. `StdTableau n`, `Bitableau n`, `HalfStdBitableau n`, `StdBitableau n`, canonical linear orders on `StdTableau n` and `StdBitableau n`, `stdBitableauEquivPerm`, and `sum_sq_standardCount`.

**Public declarations** (extracted from source; the module docstring lists none)

`lexLT`, `lexLT_def`, `lexLT_iff`, `lexLE`, `lexLE_def`, `lexLE_iff`, `lexLT_irrefl`, `lexLT_asymm`, `lexLT_trans`, `lexLT_trichotomous`, `isStrictTotalOrder_lexLT`, `lexLE_refl`, `exists_sum_rowLen_lt_of_lexLT`, `not_dominates_of_lexLT`, `lexLT`, `lexLT_def`, `lexLT_iff`, `lexLE`, `lexLE_def`, `lexLE_iff`, `lexLT_irrefl`, `lexLT_asymm`, `lexLT_trans`, `lexLT_trichotomous`, `isStrictTotalOrder_lexLT`, `lexLE_refl`, `not_dominates_of_lexLT`, `lexLinearOrder`, `lexLinearOrder_lt_iff`, `lexLinearOrder_le_iff`, `lastLetterLT`, `lastLetterLT_def`, `lastLetterLT_iff`, `lastLetterLE`, `lastLetterLE_def`, `lastLetterLE_iff`, `lastLetterLT_irrefl`, `lastLetterLT_asymm`, `lastLetterLT_trans`, `lastLetterLT_trichotomous` …

**Sources**: [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group*; [James & Kerber 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Désarménien, Kung & Rota 1978](https://doi.org/10.1016/0001-8708(78)90077-4), *Invariant theory, Young bitableaux, and combinatorics*; [Schensted 1961](https://doi.org/10.4153/cjm-1961-015-3), *Longest Increasing and Decreasing Subsequences*


### Bounded Partitions, $(k+1)$-Core Bijection, and $k$-Conjugation

`PaperLib.Combinatorics.Young.BoundedCoreBijection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/BoundedCoreBijection.lean) · 36 public theorems · 10 definitions · 1,233 lines

This module formalizes the Lapointe–Morse bijection between $(k+1)$-core Young diagrams and $k$-bounded Young diagrams (diagrams whose largest row length is at most $k$), together with the induced size-preserving $k$-conjugation involution $\mu^{\omega(k)}$ and its compatibility with top-row insertion and two-column shapes:

1. **Hook-length shifts under top-row insertion and small-hook row counts**: prepending a top row of length $m \ge \mu_0$ preserves all hook lengths in rows $i + 1$, shifts existing top-row hook lengths by $(m - \mu_0) + 1$, and introduces the hook lengths $1, \dots, m - \mu_0$ in the overhanging columns. Counting cells of hook length at most $k$ in each row defines `PaperLib.YoungDiagram.smallHookRowLen`, whose row sum equals the number of cells of the diagram with hook length at most $k$.
2. **$(k+1)$-core to $k$-bounded bijection**: when $\kappa$ is a $(k+1)$-core, `PaperLib.YoungDiagram.smallHookRowLen k κ` is antitone and bounded above by $k$, defining `PaperLib.YoungDiagram.coreToBounded`. Conversely, iterating the unique valid $(k+1)$-core top-row extension from the bottom row up defines `PaperLib.YoungDiagram.boundedToCore` and yields the canonical equivalence `PaperLib.YoungDiagram.coreEquivBounded`.
3. **Lapointe–Morse $k$-conjugation and vertical-strip stability**: `PaperLib.YoungDiagram.kConjugate` transposes the associated $(k+1)$-core and reads off its small-hook row lengths, establishing boundedness, involutivity, size preservation, agreement with ordinary transposition when all hook lengths are at most $k$, vertical-strip preservation under top-row insertion, and the closed formula on two-column $(2^a, 1^b)$ shapes at level $k = 2$.

**Main declarations**

- `PaperLib.YoungDiagram.smallHookRowLen`, `PaperLib.YoungDiagram.coreToBounded`, `PaperLib.YoungDiagram.boundedToCore`, `PaperLib.YoungDiagram.coreEquivBounded`: small-hook row counts and the canonical equivalence between $(k+1)$-core Young diagrams and $k$-bounded Young diagrams.
- `PaperLib.YoungDiagram.kConjugate`, `PaperLib.YoungDiagram.rowLen_kConjugate_zero_le`, `PaperLib.YoungDiagram.kConjugate_kConjugate`, `PaperLib.YoungDiagram.card_kConjugate`, `PaperLib.YoungDiagram.kConjugate_eq_transpose_of_forall_hookLength_le`: Lapointe–Morse $k$-conjugation involution, size invariance, and small-hook reduction to `YoungDiagram.transpose`.
- `PaperLib.YoungDiagram.interlacedBy_insertRow`, `PaperLib.YoungDiagram.isVerticalStrip_kConjugate_insertRow`: prepending a row $a \in [\mu_0, k]$ produces a horizontal strip on $\mu$ and a vertical strip on $\mu^{\omega(k)}$.
- `PaperLib.YoungDiagram.twoOneDiagram`, `PaperLib.YoungDiagram.kConjugate_two_twoOneDiagram`: two-column Young diagrams $(2^a, 1^b)$ and their exact $2$-conjugation formula.

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Lapointe & Morse 2005](https://doi.org/10.1016/j.jcta.2005.01.003), *Tableaux on k+1-cores, reduced words for affine permutations, and k-Schur expansions*


### Bounded Young Diagrams, Gaussian $q$-Binomials, and Lattice-Path Word Bijections

`PaperLib.Combinatorics.Young.BoxDiagram` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/BoxDiagram.lean) · 49 public theorems · 11 definitions · 585 lines

Enumerative and bijective combinatorics of Young diagrams inside an $\ell \times k$ bounding box:

1. **Bounded Young diagrams (`YoungDiagram.boxDiagrams`)**: `YoungDiagram.isLowerSetFinset` characterizes lower sets `S : Finset (ℕ × ℕ)` by predecessor closure, constructing `YoungDiagram.boxDiagrams ℓ k` ($\mathcal{I}_{\ell, k}$) and `YoungDiagram.boxDiagramsTransposeEquiv`.
2. **Column prepending, corner peeling, and Gaussian $q$-binomials**: `YoungDiagram.prependCol` inverts `PaperLib.YoungDiagram.colDelete` on bounded diagrams, giving `YoungDiagram.boxDiagramsPeelEquiv`, `YoungDiagram.sum_pow_card_boxDiagrams`, and its `q = 1` specialization `YoungDiagram.card_boxDiagrams`.
3. **Southeast boundary words and noncommutative binomials**: `YoungDiagram.diagramToBoolList` and `YoungDiagram.boolListToDiagram` induce `YoungDiagram.boxDiagramWordEquiv` and `YoungDiagram.boxDiagramSigmaEquivVec`, yielding `YoungDiagram.sum_card_boxDiagrams_antidiag` and `YoungDiagram.add_pow_eq_sum_boxDiagrams_evalBoolList` over any `Semiring A`.

**Main declarations**

- `YoungDiagram.isLowerSetFinset`, `YoungDiagram.isLowerSet_iff_isLowerSetFinset`, `YoungDiagram.boxDiagrams`, `YoungDiagram.mem_boxDiagrams_iff_colLen`, `YoungDiagram.boxDiagramsTransposeEquiv`, `YoungDiagram.prependCol`, `YoungDiagram.boxDiagramsPeelEquiv`, `YoungDiagram.sum_boxDiagrams_succ_succ`.
- `YoungDiagram.sum_pow_card_boxDiagrams`, `YoungDiagram.card_boxDiagrams`, `YoungDiagram.diagramToBoolList`, `YoungDiagram.boolListToDiagram`, `YoungDiagram.boxDiagramWordEquiv`, `YoungDiagram.boxDiagramSigmaEquivVec`, `YoungDiagram.sum_card_boxDiagrams_antidiag`, `YoungDiagram.evalBoolList`, `YoungDiagram.add_pow_eq_sum_boxDiagrams_evalBoolList`.

**Sources**: [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Pak 2006](https://doi.org/10.1007/s11139-006-9576-1), *Partition bijections, a survey*; [Gessel & Viennot 1985](https://doi.org/10.1016/0001-8708(85)90121-5), *Binomial determinants, paths, and hook length formulae*


### Box Generating Series, Self-Conjugate Odd Hooks, and Row-Multiplicity Division

`PaperLib.Combinatorics.Young.BoxGeneratingSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/BoxGeneratingSeries.lean) · 64 public theorems · 16 definitions · 1,312 lines

Flags: 1 formalization caveat

Three classical enumerative and generating-series pillars for Young diagrams with bounded largest part or row count: Gaussian $q$-binomial box enumeration and its `(q; q)_B⁻¹` series and $m \to \infty$ limit, Sylvester's self-conjugate / distinct-odd-part bijection and `(-q; q^2)_L`, and Euclidean division of row multiplicities modulo $t$ with row-periodic cell-sum invariance.

**Main declarations**

- `YoungDiagram.BoxDiagram.sum_pow_card_eq_qBinom`, `YoungDiagram.intBoxEquivBoxDiagram`, `YoungDiagram.instFiniteColLenLeAndRowLenLe`, `YoungDiagram.tsum_pow_card_colLen_le_and_rowLen_le`.
- `PowerSeries.invQPochSeries`, `PowerSeries.powerSeriesMk_colLen_le_eq_invQPochSeries`, `PowerSeries.powerSeriesMk_rowLen_le_eq_invQPochSeries`, `PowerSeries.powerSeriesMk_colLen_le_and_rowLen_le_eq_qBinomZ`.
- `YoungDiagram.summable_pow_card_colLen_le`, `YoungDiagram.summable_pow_card_rowLen_le`, `YoungDiagram.tsum_pow_card_colLen_le`, `YoungDiagram.tsum_pow_card_rowLen_le`, `YoungDiagram.tendsto_qBinom_atTop_inv_qPochhammer`, `YoungDiagram.tendsto_qBinomZ_atTop_invQPoch`.
- `YoungDiagram.selfConjBoundedEquivPowerset`, `YoungDiagram.card_eq_sum_odd`, `YoungDiagram.selfConjBoundedEquivOddDistinct`, `YoungDiagram.forall_rowLen_le_two_mul_sub_one_iff`, `YoungDiagram.sum_pow_card_selfConjBounded`, `YoungDiagram.sum_pow_card_oddDistinctBounded`, `YoungDiagram.tsum_pow_card_selfConjBounded`, `PowerSeries.powerSeriesMk_selfConjBounded_eq_qPochhammer`.
- `YoungDiagram.repeatRows`, `YoungDiagram.IsBoundedRowMult`, `YoungDiagram.instFiniteBoundedRowMult`, `YoungDiagram.rowMultDivModEquiv`, `YoungDiagram.card_eq_mul_card_add_card`, `YoungDiagram.sum_cells_joinParts_repeatRows_of_periodic`, `YoungDiagram.card_filter_cells_content_mod_joinParts_repeatRows`.

**Sources**: [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Pak 2006](https://doi.org/10.1007/s11139-006-9576-1), *Partition bijections, a survey*


### Lattice-Path Representation and First-Return Decomposition for `BoxDiagram`

`PaperLib.Combinatorics.Young.BoxLatticePath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/BoxLatticePath.lean) · 29 public theorems · 16 definitions · 1,438 lines

This module develops the lattice-path bijection (`equivLatticePath`) for rectangular Young diagrams `YoungDiagram.BoxDiagram a b`, the diagonal slice membership characterization (`mem_iff_le_pathEastPrefix`), the East-prefix area metric identity (`symmDiffCard_eq_sum_pathEastPrefix`), and the first-return decomposition recurrences for balanced and nonnegative lattice-path pairs (`card_nonnegPathPairSet_rec`, `card_balancedPathPairs_rec`, `sum_pairArea_nonneg_rec`, `sum_pairArea_balanced_rec`).

**Main declarations**

- `YoungDiagram.BoxDiagram.northStepEmb`, `YoungDiagram.BoxDiagram.equivLatticePath`, `YoungDiagram.BoxDiagram.coe_equivLatticePath_apply`, `YoungDiagram.BoxDiagram.northStepEmb_equivLatticePath_symm`, `YoungDiagram.BoxDiagram.rowLen_equivLatticePath_symm_of_lt`, `YoungDiagram.BoxDiagram.rowLen_equivLatticePath_symm_of_ge`, `YoungDiagram.BoxDiagram.pathEastPrefix`: lattice-path representation of `BoxDiagram a b` (`false` = East, `true` = North), forward and inverse evaluation API, and East-step prefix count.
- `YoungDiagram.BoxDiagram.mem_iff_le_pathEastPrefix`, `YoungDiagram.BoxDiagram.mem_equivLatticePath_symm_iff`, `YoungDiagram.BoxDiagram.rowLen_equivLatticePath_symm_eq_card`, `YoungDiagram.BoxDiagram.symmDiffCard_eq_sum_pathEastPrefix`: diagonal slice characterizations and discrete area identity for `lam.1.symmDiffCard mu.1`.
- `YoungDiagram.BoxDiagram.balancedPathPairs`, `YoungDiagram.BoxDiagram.nonnegPathPairSet`, `YoungDiagram.BoxDiagram.pairArea`, `YoungDiagram.BoxDiagram.sum_pairArea_balancedPathPairs_eq_symmDiffSumDiag`: balanced and nonnegative lattice-path pairs, enclosed vertical area, and reduction of `symmDiffSumDiag a b`.
- `YoungDiagram.BoxDiagram.card_nonnegPathPairSet_rec`, `YoungDiagram.BoxDiagram.card_balancedPathPairs_rec`, `YoungDiagram.BoxDiagram.sum_pairArea_nonneg_rec`, `YoungDiagram.BoxDiagram.sum_pairArea_balanced_rec`: first-return decomposition recurrences.

**Sources**: [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Gessel & Viennot 1985](https://doi.org/10.1016/0001-8708(85)90121-5), *Binomial determinants, paths, and hook length formulae*; [Pak 2006](https://doi.org/10.1007/s11139-006-9576-1), *Partition bijections, a survey*


### Symmetric Differences, Box-Lattice Distances, and Rectangular Distance Sums

`PaperLib.Combinatorics.Young.BoxSymmetricDiff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/BoxSymmetricDiff.lean) · 48 public theorems · 10 definitions · 1,025 lines

This module develops the symmetric-difference geometry and combinatorics of Young diagrams fitting inside rectangular bounding boxes `YoungDiagram.BoxDiagram a b`:

- **Symmetric difference cardinality (`YoungDiagram.symmDiffCard`)**: basic properties (`symmDiffCard_self`, `symmDiffCard_comm`, `symmDiffCard_transpose`, `symmDiffCard_add_two_mul_inter`, `symmDiffCard_triangle`), addable-cell unit step, row-length and column-length absolute-difference formulas, top-row stripping (`eraseTopRow`), and the concrete `(6, 5, 2, 2, 1)` vs `(4, 4, 4, 3)` benchmark (`symmDiffCard_sixFiveTwoTwoOne_fourFourFourThree = 7`).
- **Hasse diagram of `BoxDiagram a b`**: bounds `BoxDiagram.boxBot`, `BoxDiagram.transpose`, the covering relation `BoxDiagram.covBy_iff`, connectivity `preconnected_hasse_boxDiagram` and `connected_hasse_boxDiagram`, and the exact Hasse-metric identification `dist_hasse_boxDiagram : (hasse (BoxDiagram a b)).dist lam mu = lam.1.symmDiffCard mu.1`.
- **Total symmetric difference sums (`YoungDiagram.symmDiffSum`, `YoungDiagram.symmDiffSumDiag`)**: conjugate/transpose symmetry (`symmDiffSum_transpose`), boundary evaluations, monotonicity, the inclusion–exclusion recurrence (`symmDiffSum_add_rec` and `symmDiffSum_rec`), and exact `n = 4` witnesses (`symmDiffSumDiag_one_three = 20`, `symmDiffSumDiag_two_two = 56`, `symmDiffSumDiag_three_one = 20`).

**Main declarations**

- `YoungDiagram.symmDiffCard`, `YoungDiagram.symmDiffCard_def`, `YoungDiagram.symmDiffCard_self`, `YoungDiagram.symmDiffCard_comm`, `YoungDiagram.symmDiffCard_transpose`, `YoungDiagram.symmDiffCard_add_two_mul_inter`, `YoungDiagram.symmDiffCard_eq_add_sub_two_mul_inter`, `YoungDiagram.symmDiffCard_of_le`, `YoungDiagram.symmDiffCard_triangle`, `YoungDiagram.symmDiffCard_addCell_of_isAddable`, `YoungDiagram.symmDiffCard_eq_sum_range_rowLen_abs`, `YoungDiagram.symmDiffCard_eq_sum_range_colLen_abs`, `YoungDiagram.eraseTopRow`.
- `YoungDiagram.BoxDiagram.boxBot`, `YoungDiagram.BoxDiagram.instNonempty`, `YoungDiagram.BoxDiagram.transpose`, `YoungDiagram.BoxDiagram.transpose_transpose`, `YoungDiagram.BoxDiagram.le_iff_forall_rowLen_le`, `YoungDiagram.BoxDiagram.covBy_iff`, `YoungDiagram.preconnected_hasse_boxDiagram`, `YoungDiagram.connected_hasse_boxDiagram`, `YoungDiagram.dist_hasse_boxDiagram`, `YoungDiagram.edist_hasse_boxDiagram`.
- `YoungDiagram.symmDiffSum`, `YoungDiagram.symmDiffSum_def`, `YoungDiagram.symmDiffSumDiag`, `YoungDiagram.symmDiffSumDiag_def`, `YoungDiagram.symmDiffSum_comm`, `YoungDiagram.symmDiffSum_transpose`, `YoungDiagram.symmDiffSum_zero_fst`, `YoungDiagram.symmDiffSum_zero_snd`, `YoungDiagram.symmDiffSumDiag_zero_left`, `YoungDiagram.symmDiffSumDiag_zero_right`, `YoungDiagram.symmDiffSum_mono_right`, `YoungDiagram.symmDiffSum_mono_left_snd`, `YoungDiagram.symmDiffSum_add_rec`, `YoungDiagram.symmDiffSum_rec`.
- `YoungDiagram.symmDiffCard_sixFiveTwoTwoOne_fourFourFourThree`, `YoungDiagram.symmDiffSumDiag_one_one`, `YoungDiagram.symmDiffSumDiag_one_three`, `YoungDiagram.symmDiffSumDiag_two_two`, `YoungDiagram.symmDiffSumDiag_three_one`.

**Sources**: [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group*; [Pak 2006](https://doi.org/10.1007/s11139-006-9576-1), *Partition bijections, a survey*; [Fomin 1994](https://doi.org/10.1023/a:1022412010826), *Duality of Graded Graphs*


### Closed Wiener Index Formula for Rectangular Young Diagrams

`PaperLib.Combinatorics.Young.BoxWienerFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/BoxWienerFormula.lean) · 30 public theorems · 13 definitions · 1,131 lines

Flags: 2 formalization caveats

This module bridges the Hasse-diagram Wiener invariants (`SimpleGraph.orderedWienerSum`, `SimpleGraph.posetWienerSum`, `SimpleGraph.posetWienerIndex`) of `YoungDiagram.BoxDiagram a b` with `YoungDiagram.symmDiffSumDiag a b` and proves the Defant–Kravitz–Williams closed binomial formula via bivariate lattice-path generating series in `MvPowerSeries (Fin 2) ℚ`.

**Main declarations**

- `YoungDiagram.orderedWienerSum_hasse_boxDiagram`, `YoungDiagram.posetWienerSum_boxDiagram`, `YoungDiagram.two_mul_posetWienerIndex_boxDiagram`: bridge between Hasse-diagram Wiener invariants on `BoxDiagram a b` and `symmDiffSumDiag a b`.
- `YoungDiagram.BoxDiagram.nonnegPathPairs`, `YoungDiagram.BoxDiagram.allPathPairs`, `YoungDiagram.BoxDiagram.nonnegAreaSum`, `YoungDiagram.BoxDiagram.allAreaSum`, `YoungDiagram.BoxDiagram.motzkinKernel`: bivariate generating series in `MvPowerSeries (Fin 2) ℚ` and their Motzkin/Euler differential identities via `MvPowerSeries.eulerDerivation`.
- `YoungDiagram.BoxDiagram.coeff_allAreaSum_even`, `YoungDiagram.BoxDiagram.coeff_allAreaSum_eq`, `YoungDiagram.mul_symmDiffSumDiag_eq`, `YoungDiagram.cast_symmDiffSumDiag_eq`, `YoungDiagram.mul_posetWienerSum_boxDiagram`, `YoungDiagram.cast_posetWienerSum_boxDiagram`, `YoungDiagram.cast_orderedWienerSum_hasse_boxDiagram`: exact binomial Wiener index formulas and concrete small-rectangle witnesses.

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Pak 2006](https://doi.org/10.1007/s11139-006-9576-1), *Partition bijections, a survey*; [Gessel & Viennot 1985](https://doi.org/10.1016/0001-8708(85)90121-5), *Binomial determinants, paths, and hook length formulae*


### Coarms, Colegs, and Coarm/Coleg Length Geometry on Young Diagrams

`PaperLib.Combinatorics.Young.CoarmColeg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/CoarmColeg.lean) · 37 public theorems · 4 definitions · 437 lines

This module develops the coarm and coleg statistics of a cell in a `YoungDiagram`, dual to `YoungDiagram.arm`, `YoungDiagram.leg`, `YoungDiagram.armLength`, and `YoungDiagram.legLength`:

1. **Coarm and coleg cell sets (`YoungDiagram.coarm`, `YoungDiagram.coleg`)**: the cells of `μ` strictly to the left of `c` in row `c.1` and strictly above `c` in column `c.2`, with definitional APIs, membership characterizations, cell-subset inclusions, self-non-membership, and pairwise disjointness (`disjoint_coarm_coleg`, `disjoint_coarm_arm`, `disjoint_coleg_leg`).
2. **Coarm and coleg lengths (`YoungDiagram.coarmLength`, `YoungDiagram.colegLength`)**: the cardinalities `min c.2 (μ.rowLen c.1)` and `min c.1 (μ.colLen c.2)`, recovering `c.2` and `c.1` on cells `c ∈ μ`, partitioning row and column lengths via `coarmLength + armLength + 1` and `colegLength + legLength + 1`, expressing `YoungDiagram.cellContent c` as `(μ.coarmLength c : ℤ) - (μ.colegLength c : ℤ)` alongside `hookLength_eq_armLength_add_legLength_add_one`, vanishing characterizations, and transposition duality.
3. **Row, column, and global cell-sum evaluations**: row coarm-length and column coleg-length binomial evaluations (`sum_row_coarmLength`, `sum_col_colegLength`), global sums equal to `μ.transpose.rowWeight` and `μ.rowWeight`, and the content-sum coincidence across all cells of `μ`.
4. **Concrete witnesses on `(5, 4, 4, 3, 2)`**: exact evaluation of coarm, coleg, arm, leg, hook length, content, and row weights at `(1, 2) ∈ μ`, together with a negative boundary witness at `(3, 4) ∉ μ` where `coarmLength`, `colegLength`, and their difference deviate from `(3, 4)`.

**Main declarations**

- `YoungDiagram.coarm`, `YoungDiagram.coarm_def`, `YoungDiagram.mem_coarm`, `YoungDiagram.coarm_subset_cells`, `YoungDiagram.notMem_coarm_self`, `YoungDiagram.card_coarm`, `YoungDiagram.coarm_transpose`: coarm cell set and its membership, containment, cardinality, and transposition properties.
- `YoungDiagram.coleg`, `YoungDiagram.coleg_def`, `YoungDiagram.mem_coleg`, `YoungDiagram.coleg_subset_cells`, `YoungDiagram.notMem_coleg_self`, `YoungDiagram.card_coleg`, `YoungDiagram.coleg_transpose`: coleg cell set and its membership, containment, cardinality, and transposition properties.
- `YoungDiagram.disjoint_coarm_coleg`, `YoungDiagram.disjoint_coarm_arm`, `YoungDiagram.disjoint_coleg_leg`: pairwise disjointness of coarms, colegs, arms, and legs.
- `YoungDiagram.coarmLength`, `YoungDiagram.coarmLength_def`, `YoungDiagram.colegLength`, `YoungDiagram.colegLength_def`, `YoungDiagram.coarmLength_eq_snd`, `YoungDiagram.colegLength_eq_fst`, `YoungDiagram.coarmLength_add_armLength_add_one`, `YoungDiagram.colegLength_add_legLength_add_one`, `YoungDiagram.cellContent_eq_coarmLength_sub_colegLength`, `YoungDiagram.hookLength_eq_armLength_add_legLength_add_one`, `YoungDiagram.coarmLength_transpose`, `YoungDiagram.colegLength_transpose`, `YoungDiagram.coarmLength_eq_zero_iff`, `YoungDiagram.colegLength_eq_zero_iff`, `YoungDiagram.coarmLength_eq_zero_iff_of_mem`, `YoungDiagram.colegLength_eq_zero_iff_of_mem`: coarm and coleg lengths, row/column decompositions, content and hook-length formulas, transposition invariance, and vanishing criteria.
- `YoungDiagram.sum_row_coarmLength`, `YoungDiagram.sum_col_colegLength`, `YoungDiagram.sum_cells_coarmLength`, `YoungDiagram.sum_cells_colegLength`, `YoungDiagram.sum_cells_coarmLength_sub_colegLength`, `YoungDiagram.sum_cells_coarmLength_sub_colegLength_eq_rowWeight_sub`: row, column, and diagram-wide coarm/coleg sum identities.
- `YoungDiagram.coarmLength_colegLength_fiveFourFourThreeTwo_witness`, `YoungDiagram.coarmLength_ne_snd_of_notMem_witness`: concrete positive and negative witnesses on `ofRowLensFin ![5, 4, 4, 3, 2]`.

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Frame, Robinson & Thrall 1954](https://doi.org/10.4153/cjm-1954-030-1), *The Hook Graphs of the Symmetric Group*; [Han 2010](https://doi.org/10.5802/aif.2515), *The Nekrasov-Okounkov hook length formula: refinement, elementary proof, extension and applications*


### Schensted Column Bumping, Multi-Column Insertion, and Bumping Route Comparison

`PaperLib.Combinatorics.Young.ColumnBumping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/ColumnBumping.lean) · 49 public theorems · 6 definitions · 770 lines

This module develops column-shape extensions for `List.IsTableauCols` (imported from `PaperLib.Combinatorics.Plactic.ColumnInsertion`), reverse single-column bumping on top of `Plactic.colBump`, added row indices and reverse column insertion at removable corners on top of `Plactic.colInsertCols`, and the column-insertion bumping route comparison lemmas over an arbitrary linearly ordered alphabet. All results hold under standard Lean axioms.

**Main declarations**

- `YoungDiagram.addFirstCol`: prepends a new leftmost column to a Young diagram.
- `List.IsTableauCols.colShape`, `List.IsTableauCols.length_getD_succ_le`, `List.IsTableauCols.isColLeft_getD_of_le`, `List.IsTableauCols.length_le_headD_of_mem`: column-shape Young diagram and column-order extension API for `List.IsTableauCols`.
- `Plactic.colBump_append_of_snd_eq_some`, `Schensted.reverseColBump`: right-append lemma for `Plactic.colBump` and reverse single-column bumping.
- `Schensted.colInsertRow`, `Schensted.reverseColInsert`: added row index for `Plactic.colInsertCols` and reverse column insertion at removable corners.
- `Schensted.colInsertRow_lt_of_lt`, `Schensted.colInsertRow_le_of_ge`, `Schensted.colInsertRow_lt_iff`: column-insertion bumping route comparison lemmas.

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group*; [Schensted 1961](https://doi.org/10.4153/cjm-1961-015-3), *Longest Increasing and Decreasing Subsequences*; [Knuth 1970](https://doi.org/10.2140/pjm.1970.34.709), *Permutations, matrices, and generalized Young tableaux*


### Canonical Highest-Weight Tableaux, Reverse Lattice Words, and Schensted Column Insertion

`PaperLib.Combinatorics.Young.ColumnInsertion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/ColumnInsertion.lean) · 72 public theorems · 9 definitions · 886 lines

Develops `YoungDiagram.canonicalRows`, `SemistandardYoungTableau.colWord`, Fulton's reverse lattice word characterization (`YoungDiagram.insertionTableau_eq_canonicalRows_iff`), cell tracking (`Plactic.colInsertColsIndex`, `Plactic.colInsertCell`), `Plactic.colInsertEquiv`, and column-bumping monotonicity on `PaperLib.Combinatorics.Plactic`, under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`canonicalRows`, `canonicalRows_def`, `length_canonicalRows`, `getD_getElem?_canonicalRows`, `getD_canonicalRows`, `length_getD_canonicalRows`, `toRows_highestWeight`, `eq_highestWeight_iff_toRows_eq`, `isTableauRows_canonicalRows`, `tableauShape_canonicalRows`, `count_flatten_canonicalRows`, `colWord`, `colWord_def`, `colWord_perm_flatten`, `count_colWord`, `length_colWord`, `knuthEquiv_colWord_rowReadingWord`, `insertionTableau_colWord`, `toRows_wordRSKEquiv_snd_fst_colWord`, `wordRSKEquiv_fst_colWord`, `wordRSKEquiv_snd_fst_colWord`, `KnuthStep.isLatticeWord_reverse_iff`, `KnuthEquiv.isLatticeWord_reverse_iff`, `isLatticeWord_reverse_rowReadingWord_canonicalRows`, `isLatticeWord_reverse_colWord_highestWeight`, `insertionTableau_eq_canonicalRows_iff_of_count`, `insertionTableau_eq_canonicalRows_iff`, `colInsertColsIndex`, `colInsertColsIndex_def`, `colInsertColsIndex_nil`, `colInsertColsIndex_cons_of_eq_none`, `colInsertColsIndex_cons_of_eq_some`, `colInsertColsIndex_le_length`, `length_getD_colInsertCols`, `length_getD_succ_colInsertColsIndex_lt`, `colInsertCell`, `colInsertCell_def`, `colInsertCell_nil`, `colInsertCell_fst`, `colInsertCell_snd` …

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Schensted 1961](https://doi.org/10.4153/cjm-1961-015-3), *Longest Increasing and Decreasing Subsequences*; [Knuth 1970](https://doi.org/10.2140/pjm.1970.34.709), *Permutations, matrices, and generalized Young tableaux*


### Schensted Column Insertion and the Combinatorial Pieri Rule

`PaperLib.Combinatorics.Young.ColumnInsertionExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/ColumnInsertionExt.lean) · 50 public theorems · 11 definitions · 970 lines

This module builds on `PaperLib.Combinatorics.Young.ColumnSweep` to establish iterated Schensted column Pieri insertion and reverse Pieri extraction along vertical strips, first-column concatenation, multi-column two-sweep column Pieri row-index dominance over an arbitrary linearly ordered alphabet, and bridges to `SemistandardYoungTableau` and `TauCeti.BoundedSSYT`. All results hold under standard Lean axioms.

**Main declarations**

- `Schensted.colPieri`, `Schensted.colPieriRows`, `Schensted.reverseColPieri`: iterated column Pieri insertion, added row-index sequence, and reverse Pieri extraction.
- `Schensted.isVerticalStrip_colShape_colPieri`, `Schensted.colPieri_eq_cons_of_le`, `Schensted.reverseColPieri_colPieri`, `Schensted.colPieri_reverseColPieri`: combinatorial column Pieri bijection and first-column concatenation.
- `Schensted.colPieriRows_le_iff`: two-sweep column Pieri row-index dominance theorem.
- `SemistandardYoungTableau.toCols`, `SemistandardYoungTableau.ofCols`, `SemistandardYoungTableau.colEquiv`, `SemistandardYoungTableau.colPieriTableau`, `SemistandardYoungTableau.reverseColPieriTableau`: bridges to `SemistandardYoungTableau` and `TauCeti.BoundedSSYT`.

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group*; [Schensted 1961](https://doi.org/10.4153/cjm-1961-015-3), *Longest Increasing and Decreasing Subsequences*; [Knuth 1970](https://doi.org/10.2140/pjm.1970.34.709), *Permutations, matrices, and generalized Young tableaux*


### Combinatorial R-Matrix on Single-Column Bounded Semistandard Tableaux

`PaperLib.Combinatorics.Young.ColumnRMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/ColumnRMatrix.lean) · 54 public theorems · 14 definitions · 931 lines

Flags: 2 formalization caveats

This module formalizes the Nakayashiki–Yamada (1997) combinatorial $R$-matrix on single-column bounded semistandard Young tableaux (`TauCeti.BoundedSSYT m (YoungDiagram.vertical k)`), together with its order-reversal duality, involution law, and specialized identities (Watanabe 2025, Section 4.1):

1. **Greedy cyclic pairing (`nyPickMin`, `nyPickMax`, `nyRemainMin`, `nyRemainMax`)**: iterative cyclic matching of elements of one finite set against a pool, proved permutation-invariant via pairwise commutation (`nyPickMin_comm`, `nyPickMax_comm`) and dual under order reversal `revFinset m` (`nyRemainMax_revFinset`).
2. **Finset combinatorial $R$-matrix (`columnRMatrixFinset`)**: maps `(a, b)` to `(a ∪ b'', b \ b'')` when `|a| ≤ |b|` and `(a \ a'', b ∪ a'')` when `|b| < |a|`, preserving cardinality swap, union containment, order-reversal duality (`columnRMatrixFinset_rev`), common-element cancellation (`columnRMatrixFinset_erase_mem`), and involutivity (`columnRMatrixFinset_involutive`), plus the subset swap, complement-max, complement-prefix, and camel identities.
3. **Lifted tableau combinatorial $R$-matrix (`columnRMatrix`, `columnRMatrixEquiv`)**: lifts `columnRMatrixFinset` via `SymplecticTableau.ofColFinset` to pairs of single-column bounded tableaux, together with concrete witnesses at $m = 4$.

**Main declarations**

- `SymplecticTableau.nyPickMinVal`, `SymplecticTableau.nyPickMin`, `SymplecticTableau.nyRemainMin`, `SymplecticTableau.nyPickMaxVal`, `SymplecticTableau.nyPickMax`, `SymplecticTableau.nyRemainMax`: greedy cyclic pairing operations.
- `SymplecticTableau.revFinset`, `SymplecticTableau.columnRMatrixFinset`: order-reversal involution and finite-set combinatorial $R$-matrix.
- `SymplecticTableau.columnRMatrix`, `SymplecticTableau.columnRMatrixEquiv`: combinatorial $R$-matrix and equivalence on `TauCeti.BoundedSSYT m (YoungDiagram.vertical k)`.
- `SymplecticTableau.columnRMatrix_involutive`, `SymplecticTableau.columnRMatrix_eq_swap_of_subset`, `SymplecticTableau.columnRMatrix_complement_max`, `SymplecticTableau.columnRMatrix_complement_prefix`, `SymplecticTableau.columnRMatrix_camel`, `SymplecticTableau.columnRMatrix_camel_inv`: involution law and Watanabe's Section 4.1 identities.

**Sources**: [Ariki 2002](https://doi.org/10.1090/ulect/026), *Representations of Quantum Algebras and Combinatorics of Young Tableaux*; [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Nakayashiki & Yamada 1997](https://doi.org/10.1007/s000290050020), *Kostka polynomials and energy functions in solvable lattice models*


### Single-Column Word Sweeps and Two-Sweep Dominance

`PaperLib.Combinatorics.Young.ColumnSweep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/ColumnSweep.lean) · 17 public theorems · 1 definitions · 486 lines

This module builds on `PaperLib.Combinatorics.Young.ColumnBumping` to study single-column word sweeps `Schensted.colSweep` over an arbitrary linearly ordered alphabet and proves the single-column two-sweep dominance equivalence `Schensted.colSweep_le_iff`. All results hold under standard Lean axioms.

**Main declarations**

- `Schensted.colSweep`: sweep a list of incoming letters through a single column via `Plactic.colBump`, returning the updated column and the ordered list of bumped letters.
- `Schensted.sublist_colSweep_fst`, `Schensted.sublist_colSweep_snd`, `Schensted.sortedLT_colSweep_snd`: sublist and strict-increase invariants of `colSweep`.
- `Schensted.colSweep_le_iff`: single-column two-sweep dominance equivalence.

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group*; [Schensted 1961](https://doi.org/10.4153/cjm-1961-015-3), *Longest Increasing and Decreasing Subsequences*; [Knuth 1970](https://doi.org/10.2140/pjm.1970.34.709), *Permutations, matrices, and generalized Young tableaux*


### Self-Conjugate $6$-Cores, the Hanusa–Nath Positivity Conjecture, and Ternary Quadratic Forms

`PaperLib.Combinatorics.Young.CoreConjectures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/CoreConjectures.lean) · 13 public theorems · 5 definitions · 597 lines

Flags: states conjecture(s)

This module formalizes the Hanusa–Nath positivity conjecture for self-conjugate $6$-core Young diagrams and integer partitions (`YoungDiagram.HanusaNathPositivityConjecture` and `Nat.Partition.HanusaNathPositivityConjecture`), its ternary quadratic form reformulation (`YoungDiagram.LiZhangZhuTernaryCoreConjecture`), and their unconditional equivalence via the Ford–Mai–Sze main-diagonal hook characterization (`YoungDiagram.IsSelfConjugate.isCore_iff_mainDiagHooks`):

1. **Ternary arithmetic progression decomposition of self-conjugate $6$-cores**: every self-conjugate $6$-core Young diagram decomposes its main-diagonal hook set uniquely across the three $12$-congruence pairs $\{3, 9\}$, $\{5, 7\}$, and $\{1, 11\}$ into three arithmetic progressions of step $12$, yielding an unconditional bijection between sizes of self-conjugate $6$-cores and values of $6(k_1^2 + k_2^2 + k_3^2) + 3k_1 + k_2 + 5k_3$ over $(k_1, k_2, k_3) \in \mathbb{Z}^3$ (`YoungDiagram.exists_isSelfConjugate_isCore_six_card_iff_ternary`).
2. **Canonical open conjectures (`HanusaNathPositivityConjecture` and `LiZhangZhuTernaryCoreConjecture`)**: canonical `Prop` predicates stating that every natural number outside $\{2, 12, 13, 73\}$ is the size of a self-conjugate $6$-core partition and equivalently is represented by $6(k_1^2 + k_2^2 + k_3^2) + 3k_1 + k_2 + 5k_3$, together with unfolding APIs and the unconditional equivalence `YoungDiagram.hanusaNathPositivityConjecture_iff_liZhangZhuTernaryCoreConjecture`.
3. **Unconditional witnesses and exceptional exclusions**: positive witnesses for small sizes ($0, 1, 3, 4$) and unconditional proofs that $2, 12, 13, 73$ cannot be represented by $6(k_1^2 + k_2^2 + k_3^2) + 3k_1 + k_2 + 5k_3$ or realized as sizes of self-conjugate $6$-cores.

**Main definitions**

- `YoungDiagram.HanusaNathPositivityConjecture`, `Nat.Partition.HanusaNathPositivityConjecture`: open Hanusa–Nath positivity conjecture for self-conjugate $6$-core Young diagrams and integer partitions.
- `YoungDiagram.LiZhangZhuTernaryCoreConjecture`: open ternary quadratic form conjecture asserting that $6(k_1^2 + k_2^2 + k_3^2) + 3k_1 + k_2 + 5k_3$ represents precisely $\mathbb{N} \setminus \{2, 12, 13, 73\}$.

**Main results**

- `YoungDiagram.hanusaNathPositivityConjecture_def`, `YoungDiagram.hanusaNathPositivityConjecture_iff`, `YoungDiagram.liZhangZhuTernaryCoreConjecture_def`, `YoungDiagram.liZhangZhuTernaryCoreConjecture_iff`, `Nat.Partition.hanusaNathPositivityConjecture_def`, `Nat.Partition.hanusaNathPositivityConjecture_iff`: definitional and `iff` characterizations of the conjecture predicates.
- `YoungDiagram.exists_isSelfConjugate_isCore_six_card_iff_ternary`, `YoungDiagram.exists_isSelfConjugate_isCore_six_card_iff_partition`: unconditional ternary quadratic form and partition equivalences for self-conjugate $6$-core sizes.
- `YoungDiagram.hanusaNathPositivityConjecture_iff_partition`, `YoungDiagram.hanusaNathPositivityConjecture_iff_liZhangZhuTernaryCoreConjecture`: unconditional equivalences among the diagram, partition, and ternary quadratic form formulations.
- `YoungDiagram.exists_isSelfConjugate_isCore_six_small`, `YoungDiagram.not_exists_ternary_exceptional`, `YoungDiagram.not_exists_isSelfConjugate_isCore_six_exceptional`: unconditional witnesses for `0, 1, 3, 4` and exclusions for `2, 12, 13, 73`.

**Literature-linked results**

- *conjecture, close match* — Formalizes the open Hanusa-Nath positivity conjecture asserting that a natural number n is the size of a self-conjugate 6-core Young diagram iff n ∉ {2, 12, 13, 73}. (1 declaration; Ford, Mai & Sze 2008; Garvan, Kim & Stanton 1990)
- *conjecture, close match* — Formalizes the open ternary quadratic polynomial conjecture asserting that 6(k₁² + k₂² + k₃²) + 3k₁ + k₂ + 5k₃ represents over ℤ³ precisely ℕ \ {2, 12, 13, 73}. (1 declaration; Ford, Mai & Sze 2008; Garvan, Kim & Stanton 1990)
- *conjecture, close match* — Formalizes the integer-partition formulation of the open Hanusa-Nath positivity conjecture for self-conjugate 6-core partitions. (1 declaration; Ford, Mai & Sze 2008; Garvan, Kim & Stanton 1990)

**Sources**: [James & Kerber 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Ford, Mai & Sze 2008](https://doi.org/10.1016/j.jnt.2008.09.012), *Self-conjugate simultaneous p- and q-core partitions and blocks of A n*; [Garvan, Kim & Stanton 1990](https://doi.org/10.1007/bf01231493), *Cranks and t-cores*


### Zero-Sum Core Charges and Han's Hook–Vandermonde Identity

`PaperLib.Combinatorics.Young.CoreHookProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/CoreHookProduct.lean) · 23 public theorems · 8 definitions · 1,453 lines

This module establishes the zero-sum runner charge parametrization of $t$-core Young diagrams and Han's hook–Vandermonde evaluation of the shifted Nekrasov–Okounkov hook product at $z = t^2$:

1. **Zero-sum runner charges and $t$-core bijection**: `YoungDiagram.coreZeroSumCharge` normalizes `YoungDiagram.pAbacusCharge` by cyclically shifting runner indices so that $\bot$ carries the all-zero vector and every diagram satisfies $\sum_{s = 0}^{t - 1} d_s = 0$ (`YoungDiagram.sum_coreZeroSumCharge`). For $t$-cores and $K \ge \mu'_0 + 1$, the $(K t)$-padded $\beta$-set decomposes into flushed residue progressions of lengths $n_s = K + d_s \ge 1$ (`YoungDiagram.image_betaNumber_eq_biUnion_coreZeroSumCharge`), yielding the canonical equivalence `YoungDiagram.coreZeroSumEquiv` between $t$-core Young diagrams and zero-sum integer $t$-tuples together with the exact quadratic cell-weight formula `YoungDiagram.card_eq_sum_coreZeroSumCharge`.
2. **Hook–Vandermonde evaluation at $z = t^2$**: via the polynomial row-hook factorization in $\mathbb{Q}[X]$ and telescoping runner-step induction on flushed $\beta$-sets, `YoungDiagram.prod_one_sub_sq_div_hookLength_sq_of_not_isCore`, `YoungDiagram.prod_one_sub_sq_div_hookLength_sq_of_isCore`, and `YoungDiagram.prod_one_sub_sq_div_hookLength_sq` evaluate $\prod_{c \in \mu} (1 - t^2 / h_\mu(c)^2)$ over $\mathbb{Q}$ and any characteristic-zero field, vanishing outside $t$-cores and factoring into the shifted Vandermonde ratio on $t$-cores.

**Main declarations**

- `YoungDiagram.coreZeroSumCharge`, `YoungDiagram.coreZeroSumCharge_bot`, `YoungDiagram.sum_coreZeroSumCharge`, `YoungDiagram.one_le_add_coreZeroSumCharge`, `YoungDiagram.image_betaNumber_eq_biUnion_coreZeroSumCharge`: zero-sum runner charge vector and flushed bounded $\beta$-set decomposition of $t$-cores.
- `YoungDiagram.coreZeroSumEquiv`, `YoungDiagram.card_eq_sum_coreZeroSumCharge`: canonical equivalence between $t$-core Young diagrams and zero-sum integer $t$-tuples, and exact quadratic weight identity $|\mu| = \sum_{s = 0}^{t - 1} \bigl(t \cdot d_s (d_s - 1) / 2 + s d_s\bigr)$.
- `YoungDiagram.prod_one_sub_sq_div_hookLength_sq_of_not_isCore`, `YoungDiagram.prod_one_sub_sq_div_hookLength_sq_of_isCore`, `YoungDiagram.prod_one_sub_sq_div_hookLength_sq`, `YoungDiagram.prod_one_sub_sq_div_hookLength_sq_rat`: Han's hook–Vandermonde evaluation of $\prod_{c \in \mu} (1 - t^2 / h_\mu(c)^2)$ over $\mathbb{Q}$ and arbitrary characteristic-zero fields, accompanied by concrete core and non-core witnesses.

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [James & Kerber 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Han 2010](https://doi.org/10.5802/aif.2515), *The Nekrasov-Okounkov hook length formula: refinement, elementary proof, extension and applications*; [Garvan, Kim & Stanton 1990](https://doi.org/10.1007/bf01231493), *Cranks and t-cores*


### Core Partitions and Step-Complement Order Ideals

`PaperLib.Combinatorics.Young.CorePartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/CorePartition.lean) · 91 public theorems · 11 definitions · 853 lines

This module develops single-row horizontal and single-column vertical Young diagrams, the theory of $t$-core, $(s, t)$-core, and simultaneous $A$-core Young diagrams and integer partitions, and Anderson's step-complement order-ideal characterization and bijection:

1. **Horizontal and vertical Young diagrams**: `YoungDiagram.horizontal` and `YoungDiagram.vertical` construct the single-row diagram of width $n$ and its transposed single-column diagram of height $n$, with explicit cell membership, row/column lengths, cardinalities, hook lengths, and bridges to `Nat.Partition.indiscrete` and `TauCeti.Nat.Partition.ones`.
2. **Core Young diagrams and integer partitions**: `YoungDiagram.IsCore`, `YoungDiagram.IsPairCore`, `YoungDiagram.IsMultiCore`, `Nat.Partition.IsCore`, `Nat.Partition.IsPairCore`, and `Nat.Partition.IsMultiCore` formalize $t$-cores, $(s, t)$-cores, and simultaneous $A$-cores, equipped with decidability instances, divisor monotonicity, transposition and conjugation invariance, the James–Kerber $\beta$-set characterization `YoungDiagram.isCore_iff_betaSet`, and non-vacuity and non-tautology witnesses on nontrivial carriers.
3. **Anderson's step-complement set and simultaneous $A$-core bijection**: `YoungDiagram.stepComplementSet` ($P_A = \mathbb{N}_{>0} \setminus \langle A \rangle_+$) and `YoungDiagram.IsStepOrderIdeal` characterize simultaneous $A$-cores unconditionally for every step set $A \subseteq \mathbb{N}$ (`YoungDiagram.isMultiCore_iff_isStepOrderIdeal`, without requiring $0 \notin A$), yielding Anderson's canonical equivalence `YoungDiagram.multiCoreEquivStepOrderIdeal` between simultaneous $A$-core Young diagrams and finite step order ideals of $P_A$.

**Main declarations**

- `YoungDiagram.horizontal`, `YoungDiagram.vertical`, `YoungDiagram.hookLength_horizontal`, `YoungDiagram.ofPartition_indiscrete_eq_horizontal`, `YoungDiagram.ofPartition_ones_eq_vertical`: single-row and single-column Young diagrams and their partition bridges.
- `YoungDiagram.IsCore`, `YoungDiagram.IsPairCore`, `YoungDiagram.IsMultiCore`, `Nat.Partition.IsCore`, `Nat.Partition.IsPairCore`, `Nat.Partition.IsMultiCore`: core predicates on Young diagrams and integer partitions, with decidability instances, divisor monotonicity (`YoungDiagram.IsCore.of_dvd`), transpose/conjugate invariance, and `YoungDiagram.isCore_iff_betaSet`.
- `YoungDiagram.instNontrivial`, `Nat.Partition.instNontrivialTwo`: nontriviality instances on `YoungDiagram` and `Nat.Partition 2` supporting positive and negative witnesses.
- `YoungDiagram.stepComplementSet`, `YoungDiagram.IsStepOrderIdeal`, `YoungDiagram.sub_mem_stepComplementSet`, `YoungDiagram.isMultiCore_iff_isStepOrderIdeal`, `YoungDiagram.multiCoreEquivStepOrderIdeal`: Anderson's step-complement set, finite step order ideals, unconditional simultaneous $A$-core characterization, and canonical equivalence.

**Sources**: [James & Kerber 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Anderson 2002](https://doi.org/10.1016/s0012-365x(01)00343-0), *Partitions which are simultaneously t1- and t2-core*; [Garvan, Kim & Stanton 1990](https://doi.org/10.1007/bf01231493), *Cranks and t-cores*


### Euler's Pentagonal Inverse and Core Partition Generating Series

`PaperLib.Combinatorics.Young.CoreSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/CoreSeries.lean) · 28 public theorems · 6 definitions · 540 lines

This module establishes Euler's formal pentagonal inverse identity over arbitrary commutative rings and develops the formal $p$-core generating power series and graded $p$-core / $p$-quotient equivalences:

1. **Euler's pentagonal inverse identity**: over any commutative ring $R$, combining pentagonal reciprocity (`Nat.Partition.pentagonalSeries_mul_partitionSeries`) with the unit structure of `PowerSeries.pentagonalSeries R` identifies `(PowerSeries.pentagonalSeries R).invOfUnit 1` with `Nat.Partition.partitionSeries R` (`PowerSeries.invOfUnit_pentagonalSeries_eq_partitionSeries`).
2. **Formal $p$-core generating series**: `PowerSeries.pentagonalSeriesExpand`, `PowerSeries.pCorePowerSeries` ($\mathcal{F}_p(X) = E_p(X)^p E(X)^{-1} \in R\llbracket X \rrbracket$), and the integer coefficient sequence `PowerSeries.pCoreSeq` ($a_p(n) = [X^n]\mathcal{F}_p(X)$).
3. **Graded $p$-core / $p$-quotient equivalences and exact generating series**: `YoungDiagram.tupleSumCardStepEquiv`, `YoungDiagram.coreCardEquivPartition`, and `YoungDiagram.pCoreQuotientCardEquiv` lift the James–Kerber $p$-abacus decomposition to fixed weight $n$, proving the formal Cauchy product identity `PowerSeries.powerSeriesMk_numPCorePartitions_mul_expand_pow` and the exact generating-series theorem `PowerSeries.powerSeriesMk_numPCorePartitions_eq_pCorePowerSeries` ($c_p(n) = a_p(n)$ for all $1 \le p$ and $n \in \mathbb{N}$).

**Main declarations**

- `PowerSeries.constantCoeff_pentagonalSeries`, `PowerSeries.isUnit_pentagonalSeries`, `PowerSeries.invOfUnit_pentagonalSeries_eq_partitionSeries`, `PowerSeries.invOfUnit_pentagonalSeries_coeff`: Euler's pentagonal unit-inverse identities over any commutative ring $R$ (bridging `Nat.Partition.partitionSeries`).
- `PowerSeries.pentagonalSeriesExpand`, `PowerSeries.pCorePowerSeries`, `PowerSeries.pCoreSeq`: expanded Euler pentagonal power series, formal $p$-core generating power series over $R$, and its integer coefficient sequence.
- `YoungDiagram.tupleSumCardStepEquiv`, `YoungDiagram.coreCardEquivPartition`, `YoungDiagram.pCoreQuotientCardEquiv`: graded finite-weight equivalences for tuples of Young diagrams, $p$-core partitions, and the $p$-core / $p$-quotient decomposition.
- `PowerSeries.powerSeriesMk_numPCorePartitions_mul_expand_pow`, `PowerSeries.powerSeriesMk_numPCorePartitions_eq_pCorePowerSeries`, `PowerSeries.numPCorePartitions_eq_pCoreSeq`: formal Cauchy product and exact $p$-core generating-series and coefficient identities.
- `PowerSeries.pCoreSeq_one_one`, `PowerSeries.pCorePowerSeries_two_ne_one`, `PowerSeries.pCoreSeq_two_two`: concrete sharpness, nontriviality, and separation witnesses.

**Sources**: [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [James & Kerber 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Garvan, Kim & Stanton 1990](https://doi.org/10.1007/bf01231493), *Cranks and t-cores*; [Granville & Ono 1996](https://doi.org/10.1090/s0002-9947-96-01481-x), *Defect zero p-blocks for finite simple groups*


### Classification of 2-Cores, the 2-Core Tower, and Macdonald's 2-Adic Valuation Formula

`PaperLib.Combinatorics.Young.CoreTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/CoreTower.lean) · 64 public theorems · 17 definitions · 1,458 lines

Classification of $2$-core Young diagrams and integer partitions, the $t$-quotient hook-length divisibility bijection, the $2$-core tower and $2^k$-core truncations, and Macdonald's $2$-adic valuation formula for the number of standard Young tableaux `f^μ`.

**Public declarations** (extracted from source; the module docstring lists none)

`staircase_injective`, `staircase_inj`, `betaSet_staircase`, `isCore_staircase_two`, `isCore_two_iff_exists_staircase`, `isCore_two_iff_existsUnique_staircase`, `isCore_two_isSelfConjugate`, `transpose_eq_self_of_isCore_two`, `residueDiff_two_staircase_zero`, `residueDiff_two_staircase_zero_bijective`, `isCore_two_iff_exists_staircase`, `IsCore.isSelfConjugate_of_two`, `IsCore.card_eq_choose_two_of_two`, `dvdHookLengthEquivPQuotient`, `hookLength_eq_mul_dvd_hookLength_equiv_pQuotient`, `dvdHookLengthEquivTQuotient`, `hookLength_eq_mul_dvd_hookLength_equiv_tQuotient`, `hookLength_dvd_hookLength_equiv_tQuotient_symm`, `card_filter_dvd_hookLength_eq_sum_tQuotient`, `isCore_mul_iff_forall_tQuotient_isCore`, `card_filter_dvd_hookLength_eq_sum_tQuotient`, `twoQuotient`, `twoQuotient_nil`, `twoQuotient_cons_false`, `twoQuotient_cons_true`, `twoQuotient_cons`, `twoQuotient_def`, `twoQuotient_append`, `twoQuotient_bot`, `twoTowerNode`, `twoTowerNode_nil`, `twoTowerNode_cons_false`, `twoTowerNode_cons_true`, `twoTowerNode_cons`, `twoTowerNode_def`, `twoTowerNode_eq_tCore_twoQuotient`, `twoTowerNode_append`, `twoTowerNode_bot`, `twoQuotient_transpose`, `twoTowerNode_transpose` …

**Sources**: [James & Kerber 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Granville & Ono 1996](https://doi.org/10.1090/s0002-9947-96-01481-x), *Defect zero p-blocks for finite simple groups*; [Frame, Robinson & Thrall 1954](https://doi.org/10.4153/cjm-1954-030-1), *The Hook Graphs of the Symmetric Group*


### Complement-Reversal of Bounded Beta-Sets and Conjugate Duality of Cores and Quotients

`PaperLib.Combinatorics.Young.CoreTranspose` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/CoreTranspose.lean) · 16 public theorems · 1 definitions · 1,172 lines

This module establishes the complement-reversal partition of `{0, ..., N + M - 1}` induced by bounded $\beta$-numbers of a Young diagram and its transpose, the arithmetic $\beta$-number identities relating `YoungDiagram.betaNumber` on residue classes modulo $t$ to Macdonald's $t$-quotients, and conjugate duality for `YoungDiagram.macdonaldCore`, `YoungDiagram.macdonaldQuotient`, `YoungDiagram.macdonaldQuot`, and `YoungDiagram.runnerCount`.

**Main declarations**

- `YoungDiagram.disjoint_image_betaNumber_image_sub_transpose`, `YoungDiagram.image_betaNumber_union_image_sub_transpose`: complement-reversal partition of `Finset.range (N + M)`.
- `YoungDiagram.colLen_macdonaldQuot_le_runnerCount`, `YoungDiagram.colLen_macdonaldCore_le_of_colLen_le`, `YoungDiagram.runnerCount_macdonaldCore`, `YoungDiagram.runnerCount_bot_mul`, `YoungDiagram.runnerCount_succ_mul`, `YoungDiagram.runner_betaNumber_eq`, `YoungDiagram.betaNumber_runnerSortPerm_block_offset_eq`: runner bounds, invariance under `macdonaldCore`, row-block shift, and runner $\beta$-enumeration.
- `YoungDiagram.runnerCount_add_transpose`, `YoungDiagram.macdonaldQuot_transpose`, `YoungDiagram.macdonaldQuotient_transpose`, `YoungDiagram.macdonaldCore_transpose`: conjugate duality for runner counts, Macdonald $t$-quotients, and $t$-cores.

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [James & Kerber 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Garvan, Kim & Stanton 1990](https://doi.org/10.1007/bf01231493), *Cranks and t-cores*


### Core Vectors via Frobenius Symbols and Abaci

`PaperLib.Combinatorics.Young.CoreVector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/CoreVector.lean) · 41 public theorems · 9 definitions · 1,234 lines

This module develops the Frobenius-symbol core vector of a Young diagram and integer partition, bridges it directly to the James–Kerber $p$-abacus runner charges, establishes the canonical bijection between $p$-core Young diagrams and zero-sum vectors in $\mathbb{Z}^p$, derives the quadratic cell-weight formula, and specializes to the classical $p = 3$ correspondence with the quadratic form $3 x^2 + 3 x y + 3 y^2 + x + 2 y = n$:

1. **Black/white Frobenius beads and core vectors**: `YoungDiagram.blackBeads`, `YoungDiagram.whiteBeads`, and `YoungDiagram.pCoreVec` count residue classes in the top and bottom Frobenius sets (`YoungDiagram.frobeniusTop`, `YoungDiagram.frobeniusBot`), satisfying the zero-sum identity `YoungDiagram.sum_pCoreVec_eq_zero` and transposition anti-reversal `YoungDiagram.pCoreVec_transpose`.
2. **Frobenius–abacus charge bridge**: `YoungDiagram.mem_shiftedBetaSet_zero_transpose_iff`, `YoungDiagram.mem_shiftedBetaSet_zero_pos_iff`, `YoungDiagram.notMem_shiftedBetaSet_zero_nonpos_iff`, and `YoungDiagram.pAbacusCharge_bot` establish the exact bridge `YoungDiagram.pCoreVec_eq_pAbacusCharge_sub_bot` equating the core vector of any diagram `μ` (not only $p$-cores) with the shifted difference of its `YoungDiagram.pAbacusCharge` against the empty diagram $\bot$.
3. **Bijection between $p$-cores and zero-sum vectors**: `YoungDiagram.pCoreVec_injOn_isCore` and `YoungDiagram.isCoreEquivZeroSumVec` identify $p$-core Young diagrams bijectively with zero-sum vectors in $\mathbb{Z}^p$, sending $\bot$ to $0$ and transposition to negated reversal.
4. **Quadratic weight formula and the $p = 3$ specialization**: `YoungDiagram.two_mul_card_eq_of_isCore` expresses $2 |\mu|$ as a quadratic-plus-linear form in `μ.pCoreVec p`, specializing at $p = 3$ to `YoungDiagram.card_eq_of_isCore_three` and the canonical equivalence `Nat.Partition.threeCoreEquiv` with solutions to $3 x^2 + 3 x y + 3 y^2 + x + 2 y = n$ (transforming via $(x, y) \mapsto (-x, x + y)$ under conjugation).
5. **Concrete witnesses and sharpness**: verified evaluations on the $3$-core $(5, 3, 1)$ and its conjugate $(3, 2, 2, 1, 1)$, together with non-$3$-core sharpness witnesses `YoungDiagram.horizontal 3` (which shares `pCoreVec 3 = 0` with $\bot$ while violating the weight identity) and `YoungDiagram.horizontal 4`.

**Main declarations**

- `YoungDiagram.blackBeads`, `YoungDiagram.whiteBeads`, `YoungDiagram.pCoreVec`, `YoungDiagram.blackBeads_transpose`, `YoungDiagram.whiteBeads_transpose`, `YoungDiagram.pCoreVec_transpose`, `YoungDiagram.sum_blackBeads_eq_durfee`, `YoungDiagram.sum_whiteBeads_eq_durfee`, `YoungDiagram.sum_pCoreVec_eq_zero`: Frobenius residue bead counts, core vector, transposition anti-reversal, and zero-sum law.
- `YoungDiagram.mem_shiftedBetaSet_zero_transpose_iff`, `YoungDiagram.mem_shiftedBetaSet_zero_pos_iff`, `YoungDiagram.notMem_shiftedBetaSet_zero_nonpos_iff`, `YoungDiagram.pAbacusCharge_bot`, `YoungDiagram.pCoreVec_eq_pAbacusCharge_sub_bot`, `YoungDiagram.pCoreVec_pCoreQuotientEquiv_fst`: Frobenius–abacus duality and exact bridge to `YoungDiagram.pAbacusCharge`.
- `YoungDiagram.pCoreVec_injOn_isCore`, `YoungDiagram.isCoreEquivZeroSumVec`, `YoungDiagram.isCoreEquivZeroSumVec_apply`, `YoungDiagram.pCoreVec_isCoreEquivZeroSumVec_symm`, `YoungDiagram.pAbacusCharge_isCoreEquivZeroSumVec_symm`, `YoungDiagram.isCoreEquivZeroSumVec_bot`, `YoungDiagram.isCoreEquivZeroSumVec_transpose`: bijective correspondence between $p$-cores and zero-sum vectors in $\mathbb{Z}^p$.
- `YoungDiagram.two_mul_card_eq_of_isCore`, `YoungDiagram.pCoreVec_three_zero`, `YoungDiagram.card_eq_of_isCore_three`: general $p$-core quadratic weight formula and $p = 3$ specialization.
- `Nat.Partition.pCoreVec`, `Nat.Partition.sum_pCoreVec_eq_zero`, `Nat.Partition.pCoreVec_conjugate`, `Nat.Partition.pCoreVec_three_zero`, `Nat.Partition.card_eq_of_isCore_three`, `Nat.Partition.threeCoreEquiv`, `Nat.Partition.threeCoreEquiv_conjugate`: integer-partition core vectors and the $p = 3$ quadratic equivalence.
- `YoungDiagram.isCore_fiveThreeOne_three`, `YoungDiagram.pCoreVec_fiveThreeOne_three`, `YoungDiagram.pCoreVec_threeTwoTwoOneOne_three`, `YoungDiagram.coreVec_horizontal_three_sharpness`, `YoungDiagram.coreVec_horizontal_four_sharpness`, `Nat.Partition.threeCoreEquiv_fiveThreeOne_witness`: concrete $3$-core evaluations and non-core sharpness witnesses.

**Sources**: [James & Kerber 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Garvan, Kim & Stanton 1990](https://doi.org/10.1007/bf01231493), *Cranks and t-cores*


### Lascoux--Schützenberger Charge and Knuth Invariance

`PaperLib.Combinatorics.Young.Crystal.Charge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/Crystal/Charge.lean) · 7 public theorems · 10 definitions · 1,212 lines

Flags: 1 formalization caveat

This module develops the combinatorial Lascoux--Schützenberger charge statistic on words and semistandard Young tableaux via cyclic standard-subword decomposition, proves that it agrees with the standard-word charge on permutations of `0, ..., k - 1`, vanishes on highest-weight tableaux, and is invariant under Knuth (plactic) equivalence on `List ℕ`.

**Main declarations**

- `YoungDiagram.TypeACrystal.standardCharge`: standard-word charge on permutations of `0, ..., k - 1`.
- `YoungDiagram.TypeACrystal.IsPartitionWeight`: predicate that letter multiplicities are weakly decreasing.
- `YoungDiagram.TypeACrystal.findPrevCyclic`, `extractSubwordPositions`, `positionsCharge`, `removeIndices`, `lascouxSchutzenbergerCharge`: cyclic standard-subword extraction and recursive Lascoux--Schützenberger charge.
- `YoungDiagram.TypeACrystal.lascouxSchutzenbergerCharge_of_standard`: agreement with `standardCharge` on standard words.
- `YoungDiagram.TypeACrystal.lascouxSchutzenbergerCharge_highestWeight`: vanishing on highest-weight tableaux.
- `YoungDiagram.TypeACrystal.isPartitionWeight_rowWord_of_weight_eq`: partition-weight reading word for any tableau of partition weight `μ.rowLen`.
- `YoungDiagram.TypeACrystal.lascouxSchutzenbergerCharge_eq_of_knuthCon`: invariance of `lascouxSchutzenbergerCharge` under Knuth (plactic) equivalence `FreeMonoid.knuthCon ℕ`.
- All results are proved under standard Lean axioms.

**Sources**: [Bump & Schilling 2015](https://doi.org/10.1142/9876), *Crystal Bases*; [Hong & Kang 2002](https://doi.org/10.1090/gsm/042), *Introduction to Quantum Groups and Crystal Bases*; [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Garsia & Procesi 1992](https://doi.org/10.1016/0001-8708(92)90034-i), *On certain graded Sn-modules and the q-Kostka polynomials*; [Nakayashiki & Yamada 1997](https://doi.org/10.1007/s000290050020), *Kostka polynomials and energy functions in solvable lattice models*; [Cliff 1998](https://doi.org/10.1006/jabr.1997.7244), *Crystal Bases and Young Tableaux*


### Type-`A` Kashiwara Crystal Operators, Kostka Symmetry, and `q`-Kostka Polynomials

`PaperLib.Combinatorics.Young.Crystal.TypeACharge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/Crystal/TypeACharge.lean) · 54 public theorems · 15 definitions · 897 lines

This module develops the combinatorial type-`A_n` Kashiwara crystal calculus on words and semistandard Young tableaux, proves full symmetric-group invariance of Kostka numbers via crystal string reflections, and defines the `q`-Kostka (Kostka--Foulkes) polynomials `K_{λμ}(q)` using Lascoux--Schützenberger charge, establishing their specialization, diagonal, and dominance-triangularity properties.

**Main definitions**

- `PaperLib.YoungDiagram.TypeACrystal.signaturePair`, `eps`, `phi`, `raisingOp`, `loweringOp`: computable parenthesis-matching signature rule and raising/lowering operators on `List (Fin (n + 1))`.
- `PaperLib.YoungDiagram.TypeACrystal.tableauRaisingOp`, `tableauLoweringOp`: induced type-`A_n` crystal raising and lowering operators on `SemistandardTableau μ (Fin (n + 1))`.
- `PaperLib.YoungDiagram.TypeACrystal.iterRaising`, `iterLowering`: iterated raising and lowering operators on words.
- `PaperLib.YoungDiagram.TypeACrystal.tableauReflection`, `tableauReflectionEquiv`: Lascoux--Schützenberger crystal string reflection involutions on semistandard Young tableaux.
- `PaperLib.YoungDiagram.TypeACrystal.kostkaCountFin`: finite-alphabet Kostka count.
- `PaperLib.YoungDiagram.TypeACrystal.qKostka`: the `q`-Kostka (Kostka--Foulkes) polynomial `K_{λμ}(q) ∈ Polynomial ℕ`.

**Main results**

- `PaperLib.YoungDiagram.TypeACrystal.eps_eq_wordCrystal_eps`, `PaperLib.YoungDiagram.TypeACrystal.phi_eq_wordCrystal_phi`, `PaperLib.YoungDiagram.TypeACrystal.raisingOp_map_reverse`, `PaperLib.YoungDiagram.TypeACrystal.loweringOp_map_reverse`: bridge identifying the parenthesis-matching calculus with `(standardCrystal n).wordCrystal` on reversed words.
- `PaperLib.YoungDiagram.TypeACrystal.raisingOp_eq_some_iff_loweringOp_eq_some`, `PaperLib.YoungDiagram.TypeACrystal.phi_sub_eps`: Kashiwara crystal axioms on words.
- `PaperLib.YoungDiagram.TypeACrystal.exists_tableau_of_raisingOp_rowWord`, `PaperLib.YoungDiagram.TypeACrystal.exists_tableau_of_loweringOp_rowWord`, `PaperLib.YoungDiagram.TypeACrystal.knuthCon_of_raisingOp_eq_some`, `PaperLib.YoungDiagram.TypeACrystal.knuthCon_of_loweringOp_eq_some`: stability on semistandard tableau row reading words and compatibility with Knuth/plactic equivalence.
- `PaperLib.YoungDiagram.TypeACrystal.tableauReflection_involutive`, `PaperLib.YoungDiagram.TypeACrystal.weight_tableauReflection`, `PaperLib.YoungDiagram.TypeACrystal.kostkaCountFin_comp_perm`: full `S_{n+1}`-symmetry of Kostka numbers.
- `PaperLib.YoungDiagram.TypeACrystal.eval_one_qKostka`, `PaperLib.YoungDiagram.TypeACrystal.qKostka_self`, `PaperLib.YoungDiagram.TypeACrystal.qKostka_eq_zero_of_not_dominates`: specialization at `1`, diagonal normalization, and dominance triangularity for `qKostka`.

**Sources**: [Bump & Schilling 2015](https://doi.org/10.1142/9876), *Crystal Bases*; [Hong & Kang 2002](https://doi.org/10.1090/gsm/042), *Introduction to Quantum Groups and Crystal Bases*; [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Kashiwara 1991](https://doi.org/10.1215/s0012-7094-91-06321-0), *On crystal bases of the Q-analogue of universal enveloping algebras*; [Nakayashiki & Yamada 1997](https://doi.org/10.1007/s000290050020), *Kostka polynomials and energy functions in solvable lattice models*; [Schilling & Warnaar 1999](https://doi.org/10.1007/s002200050586), *Inhomogeneous Lattice Paths, Generalized Kostka Polynomials and A_(n-1) Supernomials*; [Cliff 1998](https://doi.org/10.1006/jabr.1997.7244), *Crystal Bases and Young Tableaux*


### Decreasing Subsequences and Monotone Transport under Schensted Insertion

`PaperLib.Combinatorics.Young.DecreasingSubsequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/DecreasingSubsequence.lean) · 17 public theorems · 4 definitions · 789 lines

This module establishes two foundational results for Schensted row insertion and the Robinson--Schensted correspondence over linearly ordered alphabets, complementing `TauCeti.Combinatorics.Young.LongestSubsequence`:

1. **Monotone alphabet transport**: single-row bumping (`TauCeti.rowBump`), tableau row insertion (`TauCeti.rowInsert`), recording row indices (`TauCeti.rowInsertIndex`), and the word-level Robinson--Schensted correspondence (`TauCeti.robinsonSchensted`) commute with any strictly increasing map `f : α → β` between linearly ordered alphabets, preserving the insertion shape and recording word identically.
2. **Schensted's longest decreasing subsequence theorem**: for any word `w` over a linearly ordered alphabet `α`, `w` contains a strictly decreasing subsequence (`List.SortedGT`) of length `n` if and only if `n` is at most the number of rows `(TauCeti.robinsonSchensted w).1.length` of its insertion tableau; for duplicate-free words (`w.Nodup`), this also characterizes weakly decreasing subsequences (`List.SortedGE`). Specializing to one-line words `List.ofFn σ` of permutations `σ : Equiv.Perm (Fin n)` under `TauCeti.rsk` identifies the first-row length `rowLen 0` and first-column length `colLen 0` of the RSK shape with the maximum lengths of strictly increasing and strictly decreasing subsequences of `σ`.

**Main declarations**

- `Schensted.rowBump_map_of_strictMono`, `Schensted.rowInsert_map_of_strictMono`, `Schensted.rowInsertIndex_map_of_strictMono`, `Schensted.robinsonSchensted_map_of_strictMono`, `Schensted.map_length_robinsonSchensted_fst_map_of_strictMono`, `Schensted.robinsonSchensted_map_of_strictMonoOn`, `Schensted.map_length_robinsonSchensted_fst_map_of_strictMonoOn`: equivariance of Schensted row bumping, tableau insertion, recording row indices, and `TauCeti.robinsonSchensted` under strictly increasing maps of linearly ordered alphabets (globally and on subsets containing the word).
- `Schensted.exists_sortedGT_sublist_length_iff_le_length_robinsonSchensted_fst`: Schensted's longest decreasing subsequence theorem for general words.
- `Schensted.exists_sortedGE_sublist_length_iff_le_length_robinsonSchensted_fst`: weakly decreasing subsequence characterization for words without repeated letters.
- `Equiv.Perm.rowLen_ofPartition_rsk_apply`, `Equiv.Perm.rowLen_zero_ofPartition_rsk_apply`, `Equiv.Perm.colLen_zero_ofPartition_rsk_apply`: row and first-column lengths of the RSK partition shape in terms of word-level Robinson--Schensted insertion.
- `Equiv.Perm.exists_sortedLT_sublist_ofFn_iff_le_rowLen_zero_rsk`, `Equiv.Perm.exists_sortedGT_sublist_ofFn_iff_le_colLen_zero_rsk`: longest increasing and decreasing subsequence characterizations for permutations `σ : Equiv.Perm (Fin n)` via the first row and first column of their RSK shape.
- `Schensted.robinsonSchensted_two_five_one_four_six_three`, `Schensted.exists_sortedGE_not_sortedGT_sublist_pair_one`, `Equiv.Perm.rsk_swap_zero_two_fin_four_subsequences`: concrete word and permutation benchmarks and sharpness witnesses.

**Sources**: [Romik 2014](https://doi.org/10.1017/cbo9781139872003), *The Surprising Mathematics of Longest Increasing Subsequences*; [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Schensted 1961](https://doi.org/10.4153/cjm-1961-015-3), *Longest Increasing and Decreasing Subsequences*


### Descending Plane Partitions, Class-`2` Bijections, and Set-Valued Shifted Plane Partitions

`PaperLib.Combinatorics.Young.DescendingPlanePartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/DescendingPlanePartition.lean) · 28 public theorems · 23 definitions · 1,217 lines

Flags: 1 formalization caveat

Descending plane partitions (`DescendingPlanePartition`, `BoundedDPP`), their canonical bijection with class-`2` column-strict shifted plane partitions (`equivClassTwoCSSPP`, `equivBoundedClassTwoCSSPP`), row-wise partition conjugation between class-`(-2)` and class-`2` CSSPPs (`rowConjugate`, `equivClassMinusTwoClassTwo`, `equivRowConjugate`, `equivClassTwoOfGeOne`), and set-valued row-strict shifted plane partitions (`SetValuedRSSPP`, `BoundedSetValuedRSSPP`) following Fischer–Konvalinka.

**Main declarations**

- `DescendingPlanePartition`, `BoundedDPP`, `BoundedDPP.card_boundedDPP_three`: descending plane partitions, bounded `Fintype` enumeration, and concrete evaluation `Fintype.card (BoundedDPP 3) = 7`.
- `DescendingPlanePartition.equivClassTwoCSSPP`, `BoundedDPP.equivBoundedClassTwoCSSPP`: canonical bijection between DPPs (resp. DPPs with parts `≤ n`) and class-`2` CSSPPs (resp. class-`2` CSSPPs with parts `≤ n + 1`).
- `ColumnStrictShiftedPP.rowConjugate`, `ColumnStrictShiftedPP.equivClassMinusTwoClassTwo`, `BoundedClassCSSPP.equivRowConjugate`, `BoundedClassCSSPP.equivClassTwoOfGeOne`: row-wise partition conjugation involution swapping class `k` and class `-k`.
- `SetValuedRSSPP`, `BoundedSetValuedRSSPP`: set-valued row-strict shifted plane partitions, cell maxima `SetValuedRSSPP.cellMax`, principal projection `SetValuedRSSPP.toRSSPP`, and bounded `Fintype` table equivalence `BoundedSetValuedRSSPP.equivSetTable`.

**Sources**: [Bressoud 1999](https://doi.org/10.1017/cbo9780511613449), *Proofs and Confirmations*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Mills, Robbins & Rumsey 1983](https://doi.org/10.1016/0097-3165(83)90068-7), *Alternating sign matrices and descending plane partitions*; [Stembridge 1990](https://doi.org/10.1016/0001-8708(90)90070-4), *Nonintersecting paths, pfaffians, and plane partitions*


### Dominance Positivity of Kostka Numbers, Two-Row Evaluations, and Corner-Removal Bounds

`PaperLib.Combinatorics.Young.DominanceKostka` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/DominanceKostka.lean) · 24 public theorems · 1 definitions · 944 lines

This module develops three foundational combinatorial results linking the dominance partial order on Young diagrams and integer partitions to semistandard Young tableaux, Kostka numbers, and removable corners:

1. **Positivity of Kostka numbers under dominance (`TauCeti.kostkaNumber_pos_of_dominates`, `TauCeti.kostkaNumber_pos_iff_dominates`, `TauCeti.kostkaNumber_ne_zero_iff_dominates`)**: complementing TauCeti's vanishing theorem `TauCeti.kostkaNumber_eq_zero_of_not_dominates`, we constructively build a semistandard Young tableau of shape `μ` and content `ν` whenever `μ.Dominates ν` by peeling off a horizontal strip corresponding to the last row of `ν` and inducting on the row count `(ofPartition ν).colLen 0`.
2. **Two-row partitions and exact Kostka numbers (`Nat.Partition.twoRow`, `TauCeti.kostkaNumber_twoRow`)**: for `2 * r ≤ n`, the two-row partition `[n - r, r]` (reducing to `Nat.Partition.indiscrete n` when `r = 0`) has exact Kostka numbers `K_{λ, [n - r, r]} = 1` when `λ = [n - j, j]` for some `j ≤ r`, and `0` otherwise.
3. **Dominance-preserving corner removal with a $3/2$ content-deficit bound (`YoungDiagram.exists_corner_dominates_and_content_le`, `YoungDiagram.exists_corner_dominates_and_content_le_real`, `Nat.Partition.exists_corner_dominates_and_content_le`)**: given `α, β` of equal size `k` with `α.Dominates β` and any removable corner `b` of `β`, there exists a removable corner `a` of `α` such that `(α.erase a).Dominates (β.erase b)` and `2 * ((k - 1 : ℤ) - cellContent a) ≤ 3 * ((k - 1 : ℤ) - cellContent b)` (equivalently `((k - 1 : ℝ) - cellContent a) ≤ (3 / 2 : ℝ) * ((k - 1 : ℝ) - cellContent b)`).
4. **Concrete witnesses**: positive and zero Kostka numbers at `n = 3`, two-row Kostka evaluations, and exact sharpness of the $3/2$ corner-removal ratio on `α = [2, 2]`, `β = [2, 1, 1]`, `b = (0, 1)` (where `k = 4`).

**Main declarations**

- `TauCeti.diagramKostkaNumber_pos_of_dominates`, `TauCeti.kostkaNumber_pos_of_dominates`, `TauCeti.kostkaNumber_pos_iff_dominates`, `TauCeti.kostkaNumber_ne_zero_iff_dominates`: exact dominance characterization of positive Kostka numbers.
- `Nat.Partition.twoRow`, `Nat.Partition.twoRow_def`, `Nat.Partition.twoRow_parts`, `Nat.Partition.twoRow_zero`, `Nat.Partition.twoRow_inj`, `YoungDiagram.rowLen_ofPartition_twoRow_zero`, `YoungDiagram.rowLen_ofPartition_twoRow_one`, `YoungDiagram.rowLen_ofPartition_twoRow_add_two`, `YoungDiagram.colLen_zero_ofPartition_twoRow_le`, `TauCeti.kostkaNumber_twoRow_of_le`, `TauCeti.kostkaNumber_twoRow_eq_zero_of_not`, `TauCeti.kostkaNumber_twoRow`: two-row partition constructor and closed formula for two-row Kostka numbers.
- `YoungDiagram.exists_corner_dominates_and_content_le`, `YoungDiagram.exists_corner_dominates_and_content_le_real`, `Nat.Partition.exists_corner_dominates_and_content_le`, `Nat.Partition.exists_corner_dominates_and_content_le_real`: dominance-preserving corner removal with the sharp $3/2$ content-deficit bound.
- `TauCeti.kostkaNumber_three_witnesses`, `YoungDiagram.cornerRemoval_sharp_four_witness`: concrete positive, negative, and sharpness witnesses.

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Knuth 1970](https://doi.org/10.2140/pjm.1970.34.709), *Permutations, matrices, and generalized Young tableaux*; [Schensted 1961](https://doi.org/10.4153/cjm-1961-015-3), *Longest Increasing and Decreasing Subsequences*


### Strict Partitions, Signed Schubert Codes, and Doubled Young Diagrams

`PaperLib.Combinatorics.Young.DoubledPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/DoubledPartition.lean) · 91 public theorems · 25 definitions · 1,090 lines

Strict Young diagrams (`YoungDiagram.IsStrictPartition`), bounded strict diagrams (`YoungDiagram.StrictBoxDiagram`), Purbhoo's signed Schubert codes (`signedCode`), doubled partitions (`doubled : StrictBoxDiagram n → BoxDiagram n (n + 1)`), orthogonal jump-pivot anti-involution characterizations, and subdiagram box-removal interpolation.

**Main declarations**

- `YoungDiagram.BoxDiagram.orderIsoAntitoneFun`, `YoungDiagram.BoxDiagram.exists_le_and_card_eq`.
- `YoungDiagram.IsStrictPartition`, `YoungDiagram.FitsInStrictBox`, `YoungDiagram.StrictBoxDiagram`, `YoungDiagram.StrictBoxDiagram.equivFinsetFin`, `YoungDiagram.StrictBoxDiagram.equivFinsetIcc`, `YoungDiagram.StrictBoxDiagram.card_strictBoxDiagram`, `YoungDiagram.StrictBoxDiagram.exists_le_and_card_eq`.
- `YoungDiagram.StrictBoxDiagram.signedCode`, `YoungDiagram.StrictBoxDiagram.strictAnti_signedCode`, `YoungDiagram.StrictBoxDiagram.image_natAbs_signedCode`, `YoungDiagram.StrictBoxDiagram.eq_signedCode_of_strictAnti`, `YoungDiagram.StrictBoxDiagram.equivSignedCode`.
- `YoungDiagram.StrictBoxDiagram.doubled`, `YoungDiagram.StrictBoxDiagram.card_doubled`, `YoungDiagram.StrictBoxDiagram.doubledOrderEmbedding`, `YoungDiagram.StrictBoxDiagram.schubertFlagIndex`, `YoungDiagram.IsOrthogonalPivotSet`, `YoungDiagram.StrictBoxDiagram.equivOrthogonalPivotSet`, `YoungDiagram.BoxDiagram.mem_range_doubled_iff_oddPivotFinset`, `YoungDiagram.BoxDiagram.mem_range_doubled_iff_pivotFinset`.

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Stembridge 1989](https://doi.org/10.1016/0001-8708(89)90005-4), *Shifted tableaux and the projective representations of symmetric groups*; [Ikeda & Naruse 2009](https://doi.org/10.1090/s0002-9947-09-04879-x), *Excited Young diagrams and equivariant Schubert calculus*


### Dual Semistandard Young Tableaux, Conjugation, and Strip-Chain Decompositions

`PaperLib.Combinatorics.Young.DualTableau` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/DualTableau.lean) · 86 public theorems · 36 definitions · 979 lines

This module develops dual (row-strict, column-weak) semistandard Young tableaux for straight and skew Young diagrams, bounded-alphabet specializations over `Fin n`, conjugation equivalences with ordinary semistandard tableaux, conjugate Schur and skew Schur polynomial generating-function identities, and horizontal-strip / vertical-strip chain decompositions under standard Lean axioms.

**Main declarations**

- `YoungDiagram.DualSSYT`, `YoungDiagram.BoundedDualSSYT`, `YoungDiagram.SkewDualSSYT`, `YoungDiagram.BoundedSkewDualSSYT`, `YoungDiagram.HorizontalStripChain`, `YoungDiagram.VerticalStripChain`, `YoungDiagram.horizontalChainEquivBoundedSkewSSYT`, `YoungDiagram.verticalChainEquivBoundedSkewDualSSYT`, `YoungDiagram.boundedSkewSSYTStepEquiv`, `YoungDiagram.boundedSkewDualSSYTStepEquiv`, `YoungDiagram.diagramSchurPoly_transpose_eq_sum_boundedDualSSYT`, `YoungDiagram.skewSchurPoly_transpose_eq_sum_boundedSkewDualSSYT`, `YoungDiagram.exists_boundedSSYT_and_boundedDualSSYT_same_weight_5421`.

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Knuth 1970](https://doi.org/10.2140/pjm.1970.34.709), *Permutations, matrices, and generalized Young tableaux*; [Gessel & Viennot 1985](https://doi.org/10.1016/0001-8708(85)90121-5), *Binomial determinants, paths, and hook length formulae*


### Dyson's Expansion via Macdonald's $\widehat{A}_{t-1}$ Denominator Identity

`PaperLib.Combinatorics.Young.DysonMacdonald` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/DysonMacdonald.lean) · 11 public theorems · 7 definitions · 516 lines

This module specializes Macdonald's affine $\widehat{A}_{t-1}$ denominator identity (`YoungDiagram.macdonald_aHat_eq`) at $z_s = 1 + s T \in \mathbb{C}\llbracket T \rrbracket$ to deduce Dyson's expansion of $(X; X)_\infty^{t^2 - 1}$ over zero-sum charge fibers and over partitions via Han's $t$-core hook–Vandermonde formula.

**Main declarations**

- `YoungDiagram.dysonVandermonde`, `YoungDiagram.dysonVandermonde_def`, `YoungDiagram.dysonVandermonde_zero`, `YoungDiagram.map_dysonVandermonde`, `YoungDiagram.prod_one_sub_sq_div_hookLength_sq_eq_dysonVandermonde`.
- `YoungDiagram.dyson_coeff_eq`, `YoungDiagram.dyson_powerSeries_eq`, `YoungDiagram.dyson_qPochhammer_eq`, `YoungDiagram.dyson_core_coeff_eq`, `YoungDiagram.dyson_core_powerSeries_eq`, `YoungDiagram.dyson_powerSeries_one`, `YoungDiagram.dyson_coeff_two_three`.

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Han 2010](https://doi.org/10.5802/aif.2515), *The Nekrasov-Okounkov hook length formula: refinement, elementary proof, extension and applications*; [Westbury 2005](https://doi.org/10.1016/j.aim.2005.03.013), *Universal characters from the MacDonald identities*


### Strictly Increasing Tableaux and Edelman--Greene Row Bumping

`PaperLib.Combinatorics.Young.EdelmanGreene.Bump` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/EdelmanGreene/Bump.lean) · 40 public theorems · 4 definitions · 984 lines

Flags: 2 formalization caveats

This module develops strictly increasing tableau rows (`List.IsEGTableauRows`), Edelman--Greene forward and reverse row bumping (`EdelmanGreene.egRowBump`, `EdelmanGreene.egReverseRowBump`), bounded lifts to `Fin (n - 1)` (`EdelmanGreene.toFinWord`), and the one-row Coxeter invariance and strict-increase preservation theorems in `TauCeti.permCoxeterSystem n`:

1. **Strictly increasing tableaux (`List.IsEGTableauRows`)**: rows are nonempty and strictly increasing (`row.Pairwise (· < ·)`), and consecutive rows satisfy `List.IsRowAbove`, so `IsEGTableauRows` refines `List.IsTableauRows`.
2. **Edelman--Greene row bumping (`EdelmanGreene.egRowBump`, `EdelmanGreene.egReverseRowBump`)**: if `y` is the first entry `> x` in `row`, `egRowBump` returns `(row, some (x + 1))` when `y = x + 1` and `x ∈ row`, and otherwise replaces `y` with `x`; `egReverseRowBump` performs the inverse operation from the right. Both are proven two-sided inverses on strictly increasing rows (`EdelmanGreene.egReverseRowBump_egRowBump`, `EdelmanGreene.egRowBump_egReverseRowBump`).
3. **One-row Coxeter invariance**: via `EdelmanGreene.toFinWord`, `egRowBump` and `egReverseRowBump` preserve strict increase when the relevant word is reduced in `TauCeti.permCoxeterSystem n`, and preserve the permutation product in `Equiv.Perm (Fin n)`.

**Main declarations**

- `List.IsEGTableauRows`, `List.isEGTableauRows_def`, `List.IsEGTableauRows.isTableauRows`, `List.isEGTableauRows_cons`, `List.IsEGTableauRows.tail`: strictly increasing tableau rows.
- `EdelmanGreene.egRowBump`, `EdelmanGreene.egReverseRowBump`, `EdelmanGreene.egRowBump_eq_some_iff`, `EdelmanGreene.egReverseRowBump_eq_iff_of_exists_lt`, `EdelmanGreene.egReverseRowBump_egRowBump`, `EdelmanGreene.egRowBump_egReverseRowBump`: Edelman--Greene forward and reverse row bumping.
- `EdelmanGreene.toFinWord`, `EdelmanGreene.pairwise_lt_egRowBump_of_isReduced`, `EdelmanGreene.wordProd_toFinWord_cons_egRowBump`, `EdelmanGreene.pairwise_lt_egReverseRowBump_of_isReduced`, `EdelmanGreene.wordProd_toFinWord_egReverseRowBump_append`: bounded Coxeter word bridge and one- row invariance theorems.

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Edelman & Greene 1987](https://doi.org/10.1016/0001-8708(87)90063-6), *Balanced tableaux*; [Stanley 1984](https://doi.org/10.1016/s0195-6698(84)80039-6), *On the Number of Reduced Decompositions of Elements of Coxeter Groups*


### Coxeter--Knuth Invariance of Edelman--Greene Insertion

`PaperLib.Combinatorics.Young.EdelmanGreene.CoxeterKnuth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/EdelmanGreene/CoxeterKnuth.lean) · 11 public theorems · 0 definitions · 1,009 lines

This module completes the single-row Coxeter--Knuth bumping invariance for Edelman--Greene insertion and lifts three-letter moves down all rows of an Edelman--Greene tableau to prove Coxeter--Knuth invariance on reduced words in `Equiv.Perm (Fin n)`. All results are proved unconditionally under standard Lean axioms.

**Main results**

- `PaperLib.EdelmanGreene.egBumpWord_knuth₁`: single-row invariance up to output `IsCK3` for the first Knuth move `[x, z, y] ↔ [z, x, y]` (`x < y < z`).
- `PaperLib.EdelmanGreene.egBumpWord_isCK3`: full single-row invariance up to output `IsCK3` for any elementary three-letter Coxeter--Knuth move `IsCK3 t₁ t₂`.
- `PaperLib.EdelmanGreene.wordProd_egBumpWord`: Coxeter product and total length conservation for `egBumpWord` on reduced inputs.
- `PaperLib.EdelmanGreene.foldl_egRowInsert_eq_of_isCK3`, `PaperLib.EdelmanGreene.egInsertList_append`: full-tableau invariance under elementary three-letter moves `IsCK3` and the append formula for `egInsertList`.
- `PaperLib.EdelmanGreene.isCoxeterKnuthStep_wordProd_and_length`, `PaperLib.EdelmanGreene.isCoxeterKnuth_wordProd_and_length`, `PaperLib.EdelmanGreene.isReduced_iff_of_isCoxeterKnuth`: Coxeter product, word length, and reducedness invariance under Coxeter--Knuth equivalence.
- `PaperLib.EdelmanGreene.egInsert_fst_eq_of_isCoxeterKnuthStep`, `PaperLib.EdelmanGreene.egInsert_fst_eq_of_isCoxeterKnuth`, `PaperLib.EdelmanGreene.egInsertTableau_eq_of_isCoxeterKnuth`: Coxeter--Knuth invariance of the Edelman--Greene insertion tableau on reduced words.

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*


### Dominant and Vexillary Edelman--Greene Tableaux and Stanley's Reduced-Word Theorem

`PaperLib.Combinatorics.Young.EdelmanGreene.Dominant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/EdelmanGreene/Dominant.lean) · 11 public theorems · 6 definitions · 1,150 lines

This module proves the uniqueness and exact shape of the Edelman--Greene tableau for every `2143`-avoiding (vexillary) permutation and deduces Stanley's reduced-word enumeration theorem (`[Stanley 1984, Cor. 4.2]`):

1. **Vexillary row peeling**: peeling off `rotheRightIndices σ` yields `peelPerm σ := σ * (wordProd (toFinWord n (rotheRightIndices σ)))⁻¹`, which preserves `2143`-avoidance and drops row `0` of `leftInversionDiagram σ` via Lascoux--Schützenberger Lemma 2.3.
2. **Uniqueness and exact shape**: for every `σ : Equiv.Perm (Fin n)` avoiding `2143`, there exists a unique `P : EGTableau n` with `P.wordProd = σ` (`EdelmanGreene.existsUnique_egTableau_wordProd_eq_of_avoids_perm2143`), and its shape equals `leftInversionDiagram σ` (`EdelmanGreene.shape_eq_leftInversionDiagram_of_avoids_perm2143`).
3. **Dominant entry formula**: when `σ` avoids `132` (dominant), the unique tableau satisfies `P.rows[i][j] = i + j` (`EdelmanGreene.getElem_eq_add_of_avoids_perm132`).
4. **Stanley's theorem and witnesses**: combining uniqueness with `EdelmanGreene.card_reducedWords_eq_sum_standardCount` yields `EdelmanGreene.card_reducedWords_eq_standardCount_of_avoids_perm2143`, its inversion-diagram, hook-length, `132`-avoiding, and `213`-avoiding corollaries, plus concrete `[Nontrivial]` witnesses on `Fin 4`.

**Main declarations**

- `EdelmanGreene.existsUnique_egTableau_wordProd_eq_of_avoids_perm2143`, `EdelmanGreene.shape_eq_leftInversionDiagram_of_avoids_perm2143`: uniqueness and exact shape of the Edelman--Greene tableau for every `2143`-avoiding permutation.
- `EdelmanGreene.getElem_eq_add_of_avoids_perm132`: canonical `(i, j) ↦ i + j` tableau for dominant (`132`-avoiding) permutations.
- `EdelmanGreene.card_reducedWords_eq_standardCount_of_avoids_perm2143`, `EdelmanGreene.card_reducedWords_eq_standardCount_of_leftInversionDiagram_eq_transpose`, `EdelmanGreene.card_reducedWords_mul_prod_hookLength_of_avoids_perm2143`, `EdelmanGreene.card_reducedWords_eq_standardCount_of_avoids_perm132`, `EdelmanGreene.card_reducedWords_eq_standardCount_of_avoids_perm213`: Stanley's reduced-word enumeration theorem, hook-length identity, and pattern-avoiding specializations.
- `EdelmanGreene.perm1342_witness_four`, `EdelmanGreene.perm2413_witness_four`, `EdelmanGreene.perm2143_fails_transpose_and_has_two_tableaux`: concrete `Fin 4` witnesses.

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Stanley 1984](https://doi.org/10.1016/s0195-6698(84)80039-6), *On the Number of Reduced Decompositions of Elements of Coxeter Groups*; [Edelman & Greene 1987](https://doi.org/10.1016/0001-8708(87)90063-6), *Balanced tableaux*; [Lascoux & Schützenberger 1985](https://doi.org/10.1007/bf00398147), *Schubert polynomials and the Littlewood-Richardson rule*


### Edelman--Greene Tableaux, Word Insertion, and the Reduced-Word Bijection

`PaperLib.Combinatorics.Young.EdelmanGreene.Insertion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/EdelmanGreene/Insertion.lean) · 43 public theorems · 11 definitions · 993 lines

This module packages reduced strictly increasing tableaux (`EdelmanGreene.EGTableau`), establishes the local Edelman--Greene insertion bijection (`EdelmanGreene.egRowInsertEquiv`), defines word-level Edelman--Greene insertion (`EdelmanGreene.egInsertList`, `EdelmanGreene.egInsert`), proves the main **Edelman--Greene bijection** (`EdelmanGreene.egReducedWordEquiv`) and enumeration identity (`EdelmanGreene.card_reducedWords_eq_sum_standardCount`), and provides concrete `[Nontrivial]` witnesses on `Equiv.Perm (Fin 3)`:

1. **Edelman--Greene tableaux (`EdelmanGreene.EGTableau`)**: bundled reduced strictly increasing tableaux of order `n` equipped with shape `EGTableau.shape : YoungDiagram`, Coxeter word product `EGTableau.wordProd : Equiv.Perm (Fin n)`, decidable equality, and finiteness.
2. **Local insertion bijection (`EdelmanGreene.egRowInsertEquiv`)**: equivalence between pairs `(P, x)` with `P.finRowWord ++ [x]` reduced and pairs `(P', k)` where `k` is a corner row of `P'`.
3. **Edelman--Greene bijection (`EdelmanGreene.egReducedWordEquiv`)**: for every `σ : Equiv.Perm (Fin n)`, reduced words for `σ` biject onto pairs `(P, Q)` where `P : EGTableau n` has `P.wordProd = σ` and `Q : StandardYoungTableau P.shape`, giving `Fintype.card {ω // IsReduced ω ∧ wordProd ω = σ} = ∑ P, standardCount P.1.shape`.
4. **Concrete witnesses on `S₃` (`Fin 3`)**: `Fin.revPerm : Equiv.Perm (Fin 3)` has two reduced words (`[0, 1, 0]` and `[1, 0, 1]`), both inserting to `[[0, 1], [1]]` of shape `(2, 1)`.

**Main declarations**

- `EdelmanGreene.EGTableau`, `EdelmanGreene.EGTableau.finRowWord`, `EdelmanGreene.EGTableau.wordProd`, `EdelmanGreene.EGTableau.shape`, `EdelmanGreene.EGTableau.instDecidableEq`, `EdelmanGreene.EGTableau.instFintype`: Edelman--Greene tableaux of order `n` and their shape and permutation API.
- `EdelmanGreene.egRowInsertEquiv`: local bijection between reduced insertions and cornered tableaux.
- `EdelmanGreene.egInsertList`, `EdelmanGreene.egInsert`, `EdelmanGreene.egInsertTableau`, `EdelmanGreene.egInsertList_fst_egRowWord`, `EdelmanGreene.egInsert_finRowWord_fst`: iterated Edelman--Greene insertion on words, row-word recovery, and bundled `EGTableau` output.
- `EdelmanGreene.egInsert_injOn_isReduced`, `EdelmanGreene.exists_egInsert_eq_of_egTableau`, `EdelmanGreene.egReducedWordEquiv`, `EdelmanGreene.card_reducedWords_eq_sum_standardCount`: injectivity, surjectivity, the Edelman--Greene bijection, and the enumeration identity.
- `EdelmanGreene.isEGTableauRows_two_one_witness`, `EdelmanGreene.not_isEGTableauRows_repeated_row`, `EdelmanGreene.not_isEGTableauRows_repeated_col`, `EdelmanGreene.egInsert_revPerm_words_three`, `EdelmanGreene.EGTableau.instNontrivial_three`, `EdelmanGreene.card_reducedWords_revPerm_three`, `EdelmanGreene.egInsertTableau_revPerm_shape_three`: concrete positive, negative, and `[Nontrivial]` witnesses on `Fin 3`.

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Edelman & Greene 1987](https://doi.org/10.1016/0001-8708(87)90063-6), *Balanced tableaux*; [Stanley 1984](https://doi.org/10.1016/s0195-6698(84)80039-6), *On the Number of Reduced Decompositions of Elements of Coxeter Groups*


### Edelman--Greene Row Insertion and Reverse Row Insertion

`PaperLib.Combinatorics.Young.EdelmanGreene.RowInsert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/EdelmanGreene/RowInsert.lean) · 32 public theorems · 6 definitions · 1,000 lines

Flags: 1 formalization caveat

This module develops Edelman--Greene row insertion (`EdelmanGreene.egRowInsert`, `EdelmanGreene.egRowInsertIndex`), row-reading words (`EdelmanGreene.egRowWord`, `EdelmanGreene.egFinRowWord`), and reverse row insertion (`EdelmanGreene.egReverseRowInsert`):

1. **Row-reading words (`EdelmanGreene.egRowWord`, `EdelmanGreene.egFinRowWord`)**: `egRowWord T = T.reverse.flatten` reads rows from bottom to top and left to right; `egFinRowWord n T` lifts it to `List (Fin (n - 1))`.
2. **Forward Edelman--Greene row insertion (`EdelmanGreene.egRowInsert`, `EdelmanGreene.egRowInsertIndex`)**: iterates `EdelmanGreene.egRowBump` down the rows of a tableau, adding one cell in row `egRowInsertIndex x T`. Preserves `List.IsEGTableauRows`, multiplies `wordProd` of `egFinRowWord` on the right by `s_x`, and preserves Coxeter reducedness whenever appending `x` is reduced.
3. **Reverse Edelman--Greene row insertion (`EdelmanGreene.egReverseRowInsert`)**: removes the last entry of a corner row `k` and bumps it upward via `EdelmanGreene.egReverseRowBump`. Proven to invert `egRowInsert` on all strictly increasing row lists (`EdelmanGreene.egReverseRowInsert_egRowInsert`) and to invert from any corner of a reduced `IsEGTableauRows` (`EdelmanGreene.exists_egReverseRowInsert_of_isEGTableauRows`).

**Main declarations**

- `EdelmanGreene.egRowWord`, `EdelmanGreene.egFinRowWord`, `EdelmanGreene.egRowWord_perm_flatten`, `EdelmanGreene.length_egFinRowWord`: row-reading words and bounded lifts.
- `EdelmanGreene.egRowInsert`, `EdelmanGreene.egRowInsertIndex`, `EdelmanGreene.length_getD_egRowInsert`, `EdelmanGreene.wordProd_egFinRowWord_egRowInsert`, `EdelmanGreene.isReduced_egFinRowWord_egRowInsert`, `EdelmanGreene.isEGTableauRows_egRowInsert`: forward row insertion and preservation theorems.
- `EdelmanGreene.egReverseRowInsert`, `EdelmanGreene.egReverseRowInsert_egRowInsert`, `EdelmanGreene.exists_egReverseRowInsert_of_isEGTableauRows`: reverse row insertion and exact corner inversion.

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Edelman & Greene 1987](https://doi.org/10.1016/0001-8708(87)90063-6), *Balanced tableaux*; [Stanley 1984](https://doi.org/10.1016/s0195-6698(84)80039-6), *On the Number of Reduced Decompositions of Elements of Coxeter Groups*


### Top-Row Characterization of Vexillary Edelman--Greene Tableaux

`PaperLib.Combinatorics.Young.EdelmanGreene.TopRow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/EdelmanGreene/TopRow.lean) · 11 public theorems · 1 definitions · 710 lines

This module proves that for every `2143`-avoiding (vexillary) permutation `σ ≠ 1` and every Edelman--Greene tableau `P : EGTableau n` with `P.wordProd = σ`, the top row `P.rows.headD []` is uniquely determined as `EdelmanGreene.rotheRightIndices σ`:

1. **Rothe-right indices (`EdelmanGreene.rotheRightIndices`)**: the strictly increasing list of indices `i < n` with `0 < Equiv.Perm.lehmerCode σ i`, having length `(rightInversionDiagram σ).colLen 0`.
2. **Upper inclusion (`EdelmanGreene.headD_egTableau_subset_rotheRightIndices`)**: every entry of `P.rows.headD []` lies in `rotheRightIndices P.wordProd`, proved by tracking the rightmost run-end inversion of `wordProd (toFinWord n row_0)` through reduced concatenation.
3. **Sublist lower bound (`EdelmanGreene.length_sublist_egRowWord_le_headD`)**: every strictly increasing sublist of `egRowWord T` has length at most `(T.headD []).length`.
4. **Top-row identity (`EdelmanGreene.headD_egTableau_eq_rotheRightIndices_of_avoids_perm2143`)**: using Lascoux--Schützenberger Lemma 2.3, the common Rothe-column anchor `v₀` yields a strictly increasing sublist `[v₀, ..., σ⁻¹ v₀ - 1]` of length `(rotheRightIndices σ).length`, forcing `P.rows.headD [] = rotheRightIndices σ`.

**Main declarations**

- `EdelmanGreene.rotheRightIndices`, `EdelmanGreene.mem_rotheRightIndices_iff`, `EdelmanGreene.pairwise_lt_rotheRightIndices`, `EdelmanGreene.length_rotheRightIndices`: strictly increasing list of right-inversion active positions.
- `EdelmanGreene.headD_egTableau_subset_rotheRightIndices`: top-row subset inclusion for arbitrary Edelman--Greene tableaux.
- `EdelmanGreene.length_sublist_egRowWord_le_headD`: column-index bound on strictly increasing sublists of `egRowWord T`.
- `EdelmanGreene.headD_egTableau_eq_rotheRightIndices_of_avoids_perm2143`: exact top-row determination for `2143`-avoiding permutations.

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Edelman & Greene 1987](https://doi.org/10.1016/0001-8708(87)90063-6), *Balanced tableaux*; [Lascoux & Schützenberger 1985](https://doi.org/10.1007/bf00398147), *Schubert polynomials and the Littlewood-Richardson rule*


### Coxeter--Knuth Moves, Row-Bumping Word Operator, and Braid / Second Knuth Cases

`PaperLib.Combinatorics.Young.EdelmanGreene.TripleBump` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/EdelmanGreene/TripleBump.lean) · 19 public theorems · 4 definitions · 1,050 lines

This module defines the Coxeter--Knuth relations (`EdelmanGreene.IsCK3`, `EdelmanGreene.IsCoxeterKnuthStep`, `EdelmanGreene.IsCoxeterKnuth`), the single-row word bumping operator (`EdelmanGreene.egBumpWord`), and proves preservation under adjacent braid moves (`EdelmanGreene.egBumpWord_braid`) and second Knuth moves (`EdelmanGreene.egBumpWord_knuth₂`), together with the reduced-word commutation exclusions needed for Coxeter--Knuth invariance in `PaperLib.Combinatorics.Young.EdelmanGreene.CoxeterKnuth`.

**Main declarations**

- `EdelmanGreene.IsCK3`, `EdelmanGreene.IsCoxeterKnuthStep`, `EdelmanGreene.IsCoxeterKnuth`: three- letter and word-level Coxeter--Knuth relations.
- `EdelmanGreene.egBumpWord`, `EdelmanGreene.foldl_egRowInsert_cons`: feeding a word through a row collects the bumped letters in order.
- `EdelmanGreene.egBumpWord_braid`, `EdelmanGreene.egBumpWord_knuth₂`: single-row invariance up to output-triple `IsCK3` for braid and second Knuth moves.

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Edelman & Greene 1987](https://doi.org/10.1016/0001-8708(87)90063-6), *Balanced tableaux*; [Stanley 1984](https://doi.org/10.1016/s0195-6698(84)80039-6), *On the Number of Reduced Decompositions of Elements of Coxeter Groups*


### Inversion Diagrams and Vexillary (`2143`-Avoiding) Permutations

`PaperLib.Combinatorics.Young.EdelmanGreene.Vexillary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Young/EdelmanGreene/Vexillary.lean) · 32 public theorems · 7 definitions · 775 lines

This module develops the inversion-diagram and pattern-avoidance machinery needed for Stanley's reduced-word enumeration theorem (`[Stanley 1984, Cor. 4.2]`) and Lascoux--Schützenberger's characterization of vexillary permutations:

1. **Left and right inversion codes and diagrams**: `EdelmanGreene.leftInvCode`, `Equiv.Perm.lehmerCode`, `EdelmanGreene.sortedDiagram`, `EdelmanGreene.leftInversionDiagram`, `EdelmanGreene.rightInversionDiagram`, and the finite Rothe diagram `EdelmanGreene.rotheDiagram`, `EdelmanGreene.rotheRow`, `EdelmanGreene.rotheCol`.
2. **Lascoux--Schützenberger Lemma 2.3**: for any `σ : Equiv.Perm (Fin n)`, `leftInversionDiagram σ = (rightInversionDiagram σ).transpose` holds iff `σ.AvoidsPattern PatternPerm.perm2143` (`EdelmanGreene.leftInversionDiagram_eq_transpose_rightInversionDiagram_iff`), proved via the general nested-rows finite-grid theorem (`EdelmanGreene.sortedDiagram_colCount_eq_transpose_iff_nested`) and the Rothe-diagram non-nesting correspondence (`EdelmanGreene.rotheRow_nested_iff_avoidsPattern_perm2143`).
3. **Dominant (`132`-avoiding) and `213`-avoiding bridges**: `Antitone σ.lehmerCode ↔ σ.AvoidsPattern PatternPerm.perm132` (`EdelmanGreene.antitone_lehmerCode_iff_avoidsPattern_perm132`) and implications to `2143`-avoidance.

**Main declarations**

- `EdelmanGreene.leftInvCode`, `EdelmanGreene.sortedDiagram`, `EdelmanGreene.leftInversionDiagram`, `EdelmanGreene.rightInversionDiagram`: inversion codes and sorted Ferrers diagrams of a permutation on `Fin n`.
- `EdelmanGreene.rotheDiagram`, `EdelmanGreene.rotheRow`, `EdelmanGreene.rotheCol`: Rothe diagram of a permutation on `Fin n` and row/column cardinality identifications with `Equiv.Perm.lehmerCode` and `leftInvCode`.
- `EdelmanGreene.leftInversionDiagram_eq_transpose_rightInversionDiagram_iff`: Lascoux--Schützenberger's characterization of `2143`-avoiding (vexillary) permutations via `λ(σ) = μ(σ)ᵗ`.
- `EdelmanGreene.antitone_lehmerCode_iff_avoidsPattern_perm132`, `EdelmanGreene.avoidsPattern_perm2143_of_avoidsPattern_perm132`, `EdelmanGreene.avoidsPattern_perm2143_of_avoidsPattern_perm213`: dominant and `213`-avoiding bridges.

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Lascoux & Schützenberger 1985](https://doi.org/10.1007/bf00398147), *Schubert polynomials and the Littlewood-Richardson rule*; [Edelman & Greene 1987](https://doi.org/10.1016/0001-8708(87)90063-6), *Balanced tableaux*; [Stanley 1984](https://doi.org/10.1016/s0195-6698(84)80039-6), *On the Number of Reduced Decompositions of Elements of Coxeter Groups*


