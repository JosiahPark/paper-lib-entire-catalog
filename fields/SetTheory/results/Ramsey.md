# Ramsey

Area `PaperLib.SetTheory.Ramsey` of DeepMind's PaperLib: 9 modules, 484 public theorems, 103 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CanonicalNashWilliams` | 56 | Infinite Ramsey, Erdős–Rado Canonical Ramsey, and Nash–Williams Barriers |
| `ClopenBarrierRamsey` | 30 | Nash–Williams and Galvin–Prikry Clopen and Open Ramsey Theory |
| `DushnikCanonicalRamsey` | 47 | Dushnik–Miller, Sierpiński, Specker, and Erdős–Rado Canonical Partition Calculus |
| `ErdosRadoPartition` | 56 | Erdős–Rado Stepping-Up, Sierpiński Coloring, Erdős–Dushnik–Miller, and Carlson–Simpson |
| `ErdosRadoSierpinski` | 47 | Erdős–Rado Partition Calculus, Polarized Stepping-Up, and Sierpiński Negative Relations |
| `MillikenTaylor` | 54 | Milliken–Taylor Block Ramsey Theory, Ultrafilter Tensor Powers, and Folkman–Rado–Sanders |
| `TopologicalRamseySpace/Basic` | 98 | Topological Ramsey Spaces: Axioms, Polish Structure, Ellentuck Topology, and Fusion Sequences |
| `TopologicalRamseySpace/Ellentuck` | 57 | The Abstract Ellentuck Theorem, Finite Borel Colorings, and the Canonical Ellentuck Space |
| `TopologicalRamseySpace/StrictFinitization` | 39 | Strict Finitization, Approximation Images, and General Fusion Sequences |

### Infinite Ramsey, Erdős–Rado Canonical Ramsey, and Nash–Williams Barriers

`PaperLib.SetTheory.Ramsey.CanonicalNashWilliams` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ramsey/CanonicalNashWilliams.lean) · 56 public theorems · 23 definitions · 1,427 lines

This module develops foundational results of infinite Ramsey theory on `ℕ` under standard Lean axioms.

**Main definitions**

- `PaperLib.SetTheory.Ramsey.IsInitialSegmentOf`, `IsFinsetInitialSegment`, `IsProperInitialSegment`: finite initial segment relations on `ℕ`.
- `PaperLib.SetTheory.Ramsey.kElementSubsets`: the family `[M]^k` of `k`-element finite subsets.
- `PaperLib.SetTheory.Ramsey.IsCanonicalColoringOn`: canonical colorings of strictly increasing `k`-tuples with an essential coordinate pattern.
- `PaperLib.SetTheory.Ramsey.IsThinFamily`, `IsSpernerFamily`, `IsNashWilliamsFront`, `IsNashWilliamsBarrier`: thin and Sperner families, Nash–Williams fronts, and barriers.
- `PaperLib.SetTheory.Ramsey.restrictFamily`, `schreierFamily`, `frontNotBarrier`: family restriction, the Schreier barrier, and a front separating fronts from barriers.

**Main results**

- `PaperLib.SetTheory.Ramsey.infiniteRamsey_finTuple_coloring` and `infiniteRamsey_kSubset_coloring`: infinite hypergraph Ramsey theorem (`ω → (ω)^k_c`).
- `PaperLib.SetTheory.Ramsey.konig_tree_infinite_branch`: König's infinity lemma for finitely branching prefix-closed trees of finite sequences of natural numbers.
- `PaperLib.SetTheory.Ramsey.finiteRamsey_multicolor_compactness` and `finiteRamsey_symmetric`: finite multicolor hypergraph Ramsey theorem via compactness.
- `PaperLib.SetTheory.Ramsey.erdosRado_canonicalRamsey_general` and `erdosRado_canonicalRamsey_fourTypes`: Erdős–Rado canonical Ramsey theorem and its four-type specialization for pairs.
- `PaperLib.SetTheory.Ramsey.schreierFamily_isNashWilliamsBarrier`, `kElementSubsets_isNashWilliamsBarrier`, and `frontNotBarrier_isFront_not_isBarrier`: barrier examples and strict separation of fronts from barriers.
- `PaperLib.SetTheory.Ramsey.nashWilliams_frontPartition_monochromatic`, `nashWilliams_barrierPartition_monochromatic`, and `nashWilliams_schreierPartition_monochromatic`: Nash–Williams partition theorem for fronts, barriers, and the Schreier family.

**Sources**: [Todorcevic 2010](https://doi.org/10.1515/9781400835409), *Introduction to Ramsey Spaces*; [Graham 1981](https://doi.org/10.1090/cbms/045), *Rudiments of Ramsey Theory*; [Ramsey 1930](https://doi.org/10.1112/plms/s2-30.1.264), *On a Problem of Formal Logic*; [Erdős & Rado 1950](https://doi.org/10.1112/jlms/s1-25.4.249), *A Combinatorial Theorem*; [Nash-Williams 1965](https://doi.org/10.1017/s0305004100038603), *On well-quasi-ordering transfinite sequences*; [Argyros & Todorčević 2005](https://doi.org/10.1007/3-7643-7360-1), *Ramsey Methods in Analysis*


### Nash–Williams and Galvin–Prikry Clopen and Open Ramsey Theory

`PaperLib.SetTheory.Ramsey.ClopenBarrierRamsey` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ramsey/ClopenBarrierRamsey.lean) · 30 public theorems · 3 definitions · 505 lines

This module develops clopen and open Ramsey theory on `Descriptive.InfSubNat` (`[ℕ]^∞`) under standard Lean axioms, bridging `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.abstractEllentuck_partition` and `PaperLib.SetTheory.Ramsey` (`IsNashWilliamsFront`, `IsNashWilliamsBarrier`, `schreierFamily`).

**Main definitions**

- `PaperLib.SetTheory.Ramsey.IsClopenInfSubPartition`: indexed clopen partitions of `Descriptive.InfSubNat`.
- `PaperLib.SetTheory.Ramsey.frontColorFiber`: open fiber of a coloring on a family of finite subsets of `ℕ`.
- `PaperLib.SetTheory.Ramsey.frontInducedPartition`: extension of `frontColorFiber` to a global clopen partition of `Descriptive.InfSubNat`.

**Main results**

- `PaperLib.SetTheory.Ramsey.isClopenInfSubPartition_of_isOpen`: any pairwise disjoint open cover of `Descriptive.InfSubNat` is a clopen partition.
- `PaperLib.SetTheory.Ramsey.isClopenInfSubPartition_frontColorFiber_univ` and `PaperLib.SetTheory.Ramsey.isClopenInfSubPartition_frontInducedPartition`: Nash–Williams fronts on `ℕ` or any infinite `M ⊆ ℕ` induce clopen partitions of `Descriptive.InfSubNat`.
- `PaperLib.SetTheory.Ramsey.nashWilliams_openPartition_infSubNat`, `PaperLib.SetTheory.Ramsey.nashWilliams_openRamsey_infSubNat`, and `PaperLib.SetTheory.Ramsey.nashWilliams_openPartition_infSubNat_rel`: Galvin–Prikry open partition and open Ramsey theorems on `Descriptive.InfSubNat`.
- `PaperLib.SetTheory.Ramsey.nashWilliams_clopenPartition_cone` and `PaperLib.SetTheory.Ramsey.nashWilliams_clopenPartition_cone_rel`: clopen partition cone homogeneity.
- `PaperLib.SetTheory.Ramsey.nashWilliams_clopenFront_ramseyTheorem` and `PaperLib.SetTheory.Ramsey.nashWilliams_clopenBarrier_ramseyTheorem`: Nash–Williams clopen front and barrier Ramsey theorems with Schreier barrier applications.

**Sources**: [Todorcevic 2010](https://doi.org/10.1515/9781400835409), *Introduction to Ramsey Spaces*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Nash-Williams 1965](https://doi.org/10.1017/s0305004100038603), *On well-quasi-ordering transfinite sequences*; [Galvin & Prikry 1973](https://doi.org/10.2307/2272055), *Borel sets and Ramsey's theorem*


### Dushnik–Miller, Sierpiński, Specker, and Erdős–Rado Canonical Partition Calculus

`PaperLib.SetTheory.Ramsey.DushnikCanonicalRamsey` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ramsey/DushnikCanonicalRamsey.lean) · 47 public theorems · 10 definitions · 1,426 lines

This module develops four pillars of infinitary partition calculus under standard Lean axioms.

**Main definitions**

- `PaperLib.SetTheory.Ramsey.UnbalancedPartitionArrow`: unbalanced binary cardinal partition arrow `κ → (lam₀, lam₁)^2`.
- `PaperLib.SetTheory.Ramsey.BinarySeqLexLt`: strict lexicographic order on infinite binary sequences `ℕ → Bool`.
- `PaperLib.SetTheory.Ramsey.IsCanonicalFinsetColoring`: canonical colorings of `r`-element finite subsets of `ℕ` with an essential coordinate mask `I : Finset (Fin r)`.

**Main results**

- `PaperLib.SetTheory.Ramsey.dushnikMiller_of_isRegular`, `dushnikMiller_of_isSingular`, `dushnikMiller_infiniteCardinal_selfOmega`, and `dushnikMiller_ord_selfOmega`: Dushnik–Miller theorem `κ → (κ, ℵ₀)^2` (and initial-ordinal form `κ → (κ, ω)^2`) for all infinite cardinals `κ`, together with sharpness `not_unbalancedPartitionArrow_card_succ_aleph0`.
- `PaperLib.SetTheory.Ramsey.sierpinski_not_uncountable_wellOrder_lex`, `sierpinski_continuum_notArrow_omega1Two`, `sierpinski_continuum_notUnbalancedArrow`, and `sierpinski_bethOne_notArrow_omega1Two`: Sierpiński's continuum coloring `2^{ℵ₀} ↛ (ℵ₁)^2_2`.
- `PaperLib.SetTheory.Ramsey.specker_omegaSq_arrow_omegaSq_nat`, `specker_omegaSq_arrow_omegaSq_three`, and `not_partitionArrow₂_omegaSq_add_one_three`: Specker's ordinal partition theorem `ω² → (ω², m)^2` and sharpness `ω² + 1 ↛ (ω² + 1, 3)^2`.
- `PaperLib.SetTheory.Ramsey.erdosRado_canonicalRamsey_twoPowerSubset`, `card_canonicalMask_eq_two_pow`, `exists_coloring_for_every_canonicalMask`, and `isMonochromatic_of_isCanonicalFinsetColoring_of_finite`: Erdős–Rado canonical Ramsey theorem on `[ℕ]^r` with `2^r` coordinate masks and finite-color monochromatic recovery.

**Sources**: [Erdős, Hajnal, Máté & Rado 1984](https://doi.org/10.1016/s0049-237x(08)x7083-1), *Combinatorial Set Theory: Partition Relations for Cardinals*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Dushnik & Miller 1941](https://doi.org/10.2307/2371374), *Partially Ordered Sets*; [Sierpiński 1937](https://doi.org/10.4064/fm-28-1-71-74), *Sur un problème de la théorie des relations*; [Specker 1957](https://doi.org/10.1007/bf02564361), *Teilmengen von Mengen mit Relationen*; [Erdős & Rado 1950](https://doi.org/10.1112/jlms/s1-25.4.249), *A Combinatorial Theorem*; [Graham 1981](https://doi.org/10.1090/cbms/045), *Rudiments of Ramsey Theory*


### Erdős–Rado Stepping-Up, Sierpiński Coloring, Erdős–Dushnik–Miller, and Carlson–Simpson

`PaperLib.SetTheory.Ramsey.ErdosRadoPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ramsey/ErdosRadoPartition.lean) · 56 public theorems · 18 definitions · 1,346 lines

This module develops four central pillars of infinite and finite-word Ramsey theory over standard Lean axioms:

1. **End-homogeneous ramification stepping-up and transfinite Erdős–Rado** (`IsEndHomogeneous`, `erdosRadoTheorem_bethRPlus_monochromaticSucc`): formalizes end-homogeneity on linear orders, the ramification-tree extraction and contraction bridge, and the full transfinite Erdős–Rado partition theorem `(\beth_r(\kappa))^+ \to (\kappa^+)^{r+1}_\kappa` together with pair, countable, and continuum specializations.
2. **Sharpness via Sierpiński's explicit coloring** (`sierpinskiColoring`, `sierpinskiColoring_continuumPairs_noUncountMono`): compares a well-ordering with lexicographic order `Pi.Lex` on `α → Bool`, establishes the transfinite no-`StrictMono` / no-`StrictAnti` theorem into `Lex (β.ToType → Bool)` for `β.card ≤ κ`, and deduces `2^κ ↛ (κ⁺)²_2` and `𝔠 ↛ (ℵ₁)²_2`.
3. **Erdős–Dushnik–Miller theorem** (`PairAsymmArrow`, `erdosDushnikMiller_infinite`): proves `κ → (κ, ω)²` for all infinite cardinals `κ`, handling regular cardinals by transfinite neighborhood avoidance and singular cardinals by well-founded recursion along a cofinal sequence of regular cardinals.
4. **Carlson–Simpson infinite variable-word Hales–Jewett theorem** (`VariableWord`, `carlsonSimpson_dualRamsey_variableWordHales`): uses finite Hales–Jewett, compactness in `Ultrafilter (VariableWord A)`, and the Ellis–Numakura idempotent lemma to construct an infinite sequence of variable words with monochromatic strictly increasing concatenations.

**Public declarations** (extracted from source; the module docstring lists none)

`IsEndHomogeneous`, `isEndHomogeneous_def`, `isEndHomogeneous_iff`, `IsEndHomogeneous.mono`, `isEndHomogeneous_of_isMonochromatic`, `isEndHomogeneous_zero_iff_isMonochromatic`, `exists_nontrivial_nat_isEndHomogeneous`, `exists_nontrivial_nat_not_isEndHomogeneous`, `endHomogeneous_stepDown_monochromatic`, `cardPartitionArrow_of_isEndHomogeneous`, `erdosRado_steppingUp_cardPartitionArrow`, `erdosRadoTheorem_bethRPlus_monochromaticSucc`, `erdosRado_twoPowSucc_pair`, `erdosRado_bethRPlus_alephOne`, `erdosRado_continuumSucc_pair`, `erdosRado_continuumSucc_pair_fin`, `sierpinskiColoring`, `sierpinskiColoring_def`, `sierpinskiColoring_eq_zero_iff`, `sierpinskiColoring_eq_one_iff`, `sierpinskiColoring_pair_eq_zero_iff`, `sierpinskiColoring_pair_eq_one_iff`, `sierpinskiColoring_monochromatic_zero_strictMono`, `sierpinskiColoring_monochromatic_one_strictAnti`, `noStrictMono_toType_succ_piLex_bool`, `noStrictAnti_toType_succ_piLex_bool`, `sierpinskiColoring_twoPow_noSuccMono`, `sierpinskiColoring_twoPow_noSuccMono_card`, `sierpinskiColoring_continuumPairs_noUncountMono`, `sierpinskiColoring_continuumPairs_noUncountMono_card`, `PairAsymmArrow`, `pairAsymmArrow_def`, `pairAsymmArrow_iff`, `PairAsymmArrow.mono_left`, `PairAsymmArrow.mono_right_left`, `PairAsymmArrow.mono_right_right`, `pairAsymmArrow_symm_iff`, `PairAsymmArrow.of_partitionArrow`, `pairAsymmArrow_two_two_two`, `not_pairAsymmArrow_five_three_three` …

**Sources**: [Erdős, Hajnal, Máté & Rado 1984](https://doi.org/10.1016/s0049-237x(08)x7083-1), *Combinatorial Set Theory: Partition Relations for Cardinals*; [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Erdős & Rado 1956](https://doi.org/10.1090/s0002-9904-1956-10036-0), *A partition calculus in set theory*; [Sierpiński 1937](https://doi.org/10.4064/fm-28-1-71-74), *Sur un problème de la théorie des relations*; [Dushnik & Miller 1941](https://doi.org/10.2307/2371374), *Partially Ordered Sets*; [Carlson & Simpson 1984](https://doi.org/10.1016/0001-8708(84)90026-4), *A dual form of Ramsey's Theorem*; [Hales & Jewett 1963](https://doi.org/10.1090/s0002-9947-1963-0143712-1), *Regularity and positional games*


### Erdős–Rado Partition Calculus, Polarized Stepping-Up, and Sierpiński Negative Relations

`PaperLib.SetTheory.Ramsey.ErdosRadoSierpinski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ramsey/ErdosRadoSierpinski.lean) · 47 public theorems · 4 definitions · 807 lines

This module develops balanced and polarized cardinal partition calculus together with classical negative partition relations under standard Lean axioms:

1. **Iterated Beth Numbers and Partition Arrows**: `iterBeth` (compatible with `Cardinal.bethFrom`), `CardPartitionArrow` (reusing `Cardinal.CardPartitionArrow` from `PaperLib.SetTheory.Cardinal.ErdosRado`), and `PolarizedPartitionArrow` with definitional characterizations and monotonicity lemmas.
2. **Erdős–Rado Partition Theorem and Polarized Stepping-Up**: deriving `erdosRado_bethSucc_partitionTheorem` ($(\beth_r(\kappa))^+ \to (\kappa^+)^{r+1}_\kappa$ for all infinite $\kappa$ and $r \in \mathbb{N}$), `erdosRado_continuumSucc_pairs_aleph0`, `erdosRado_beth_omega_partitionTheorem`, and polarized stepping-up theorems from `PaperLib.SetTheory.Cardinal.ErdosRado`.
3. **Sierpiński Negative Relations and First-Difference Obstructions**: comparing lexicographic order on $\kappa \to \mathrm{Bool}$ against a well-ordering via coordinate stabilization using regularity of $\kappa^+$ to prove $2^\kappa \not\to (\kappa^+)^2_2$, Sierpiński's theorem on $\mathbb{R}$ (`sierpinskiColoring_continuumPairs_negative`, $\mathfrak{c} \not\to (\aleph_1)^2_2$), and first-difference obstructions $2^\kappa \not\to (3)^2_\kappa$ and $\mathfrak{c} \not\to (3)^2_{\aleph_0}$.

**Public declarations** (extracted from source; the module docstring lists none)

`iterBeth`, `iterBeth_def`, `iterBeth_zero`, `iterBeth_succ`, `iterBeth_eq_bethFrom`, `le_iterBeth`, `iterBeth_lt_iterBeth_succ`, `iterBeth_strictMono`, `iterBeth_mono`, `aleph0_le_iterBeth`, `CardPartitionArrow`, `cardPartitionArrow_def`, `cardPartitionArrow_iff`, `cardPartitionArrow_natCast_iff`, `cardPartitionArrow_zero`, `CardPartitionArrow.mono_left`, `CardPartitionArrow.mono_right`, `CardPartitionArrow.mono_colors`, `not_cardPartitionArrow_of_lt`, `not_cardPartitionArrow_zero_one`, `PolarizedPartitionArrow`, `polarizedPartitionArrow_def`, `polarizedPartitionArrow_iff`, `PolarizedPartitionArrow.symm`, `polarizedPartitionArrow_comm`, `PolarizedPartitionArrow.mono_left`, `PolarizedPartitionArrow.mono_right`, `PolarizedPartitionArrow.anti_target_left`, `PolarizedPartitionArrow.anti_target_right`, `PolarizedPartitionArrow.anti_colors`, `polarizedPartitionArrow_zero_left`, `polarizedPartitionArrow_one_left`, `not_polarizedPartitionArrow_of_lt_left`, `not_polarizedPartitionArrow_aleph0_aleph0_two_aleph0`, `cardPartitionArrow_succ_one`, `cardPartitionArrow_twoPowSucc_step`, `erdosRado_bethSucc_partitionTheorem`, `erdosRado_continuumSucc_pairs_aleph0`, `erdosRado_beth_omega_partitionTheorem`, `erdosRado_beth_omega_aleph0` …

**Sources**: [Erdős, Hajnal, Máté & Rado 1984](https://doi.org/10.1016/s0049-237x(08)x7083-1), *Combinatorial Set Theory: Partition Relations for Cardinals*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Erdős & Rado 1956](https://doi.org/10.1090/s0002-9904-1956-10036-0), *A partition calculus in set theory*; [Sierpiński 1937](https://doi.org/10.4064/fm-28-1-71-74), *Sur un problème de la théorie des relations*


### Milliken–Taylor Block Ramsey Theory, Ultrafilter Tensor Powers, and Folkman–Rado–Sanders

`PaperLib.SetTheory.Ramsey.MillikenTaylor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ramsey/MillikenTaylor.lean) · 54 public theorems · 18 definitions · 1,255 lines

This module develops the block-sequence Ramsey calculus on `FIN` (the collection of nonempty finite subsets of `ℕ`), constructs cofinal idempotent ultrafilters on `(β(FIN), ∪)` and their tensor powers `U^{⊗ k}`, and proves the Milliken–Taylor Theorem together with its principal combinatorial corollaries:

1. **Block Precedence, Block Sequences, and `blockSubsequenceFINk`**: We define `FinNonemptyNat`, the strict block precedence relation `BlockLt`, infinite block sequences `IsBlockSequence`, finite unions `finiteUnions`, and unmeshed `k`-block tuples `blockSubsequenceFINk`, together with monotonicity, characterizations via `max'` and `min'`, and non-vacuity and sharpness witnesses.
2. **Union Convolution on `β(FIN)`, Cofinal Idempotent Ultrafilters, and Tensor Powers**: We define union convolution `finUnionConv` on `Ultrafilter FinNonemptyNat`, establish its associativity and right-topological continuity, prove that cofinal ultrafilters `IsCofinalFinUltrafilter` form a nonempty compact Hausdorff subsemigroup, and deduce the existence of a cofinal idempotent ultrafilter `U` via the Ellis–Numakura lemma. We then define ultrafilter tensor powers `finTensorPow U k` and show that unmeshed `k`-block sequences belong to `finTensorPow U k`.
3. **Complete Milliken–Taylor Theorem and Corollaries**: Using the idempotent ultrafilter `U` and its tensor power `finTensorPow U k`, we prove the full `k`-block Milliken–Taylor theorem for finite unions (`millikenTaylor_finiteUnions_monochromatic`), deduce the finite-sum tuple Milliken–Taylor theorem (`millikenTaylor_finiteSumTuple_monochromatic`) via binary encoding, and recover Infinite Ramsey's Theorem (`infiniteRamsey_of_millikenTaylor`) as well as Hindman's finite-unions and finite-sums theorems (`k = 1`).
4. **Folkman–Rado–Sanders Finite-Sum Ramsey Theorem**: We deduce both the unbounded finite-sum Ramsey theorem (`folkmanRadoSanders_finiteSum_ramsey`) and its finite-bound version (`folkmanRadoSanders_finiteBound`) via Tychonoff compactness of `ℕ → Fin r`.

**Public declarations** (extracted from source; the module docstring lists none)

`FinNonemptyNat`, `BlockLt`, `blockLt_def`, `blockLt_iff`, `blockLt_iff_max'_lt_min'`, `BlockLt.disjoint`, `BlockLt.trans`, `BlockLt.irrefl`, `BlockLt.union_left`, `BlockLt.union_right`, `BlockLt.subset_left`, `BlockLt.subset_right`, `blockLt_singleton_iff`, `IsBlockSequence`, `isBlockSequence_def`, `isBlockSequence_iff`, `isBlockSequence_of_succ`, `IsBlockSequence.pairwise_disjoint`, `IsBlockSequence.biUnion_blockLt`, `finiteUnions`, `finiteUnions_def`, `mem_finiteUnions_iff`, `apply_mem_finiteUnions`, `finiteUnions_nonempty_of_isBlockSequence`, `blockSubsequenceFINk`, `blockSubsequenceFINk_def`, `mem_blockSubsequenceFINk_iff`, `blockSubsequenceFINk_mono`, `biUnion_mem_blockSubsequenceFINk`, `isBlockSequence_singleton_nat`, `blockSubsequenceFINk_singleton_nonempty`, `not_isBlockSequence_overlapping`, `not_mem_blockSubsequenceFINk_overlapping`, `finUnion`, `finUnion_val`, `finUnion_assoc`, `finUnionConv`, `finUnionConv_def`, `mem_finUnionConv_iff`, `finUnionConv_assoc` …

**Sources**: [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Todorcevic 2010](https://doi.org/10.1515/9781400835409), *Introduction to Ramsey Spaces*; [Graham 1981](https://doi.org/10.1090/cbms/045), *Rudiments of Ramsey Theory*; [Milliken 1975](https://doi.org/10.1016/0097-3165(75)90039-4), *Ramsey's theorem with sums or unions*; [Taylor 1976](https://doi.org/10.1016/0097-3165(76)90058-3), *A canonical partition relation for finite subsets of ω*; [Hindman 1974](https://doi.org/10.1016/0097-3165(74)90023-5), *Finite sums from sequences within cells of a partition of N*; [Ramsey 1930](https://doi.org/10.1112/plms/s2-30.1.264), *On a Problem of Formal Logic*


### Topological Ramsey Spaces: Axioms, Polish Structure, Ellentuck Topology, and Fusion Sequences

`PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ramsey/TopologicalRamseySpace/Basic.lean) · 98 public theorems · 16 definitions · 1,240 lines

Flags: 1 formalization caveat

This module develops Todorčević's axiomatic theory of topological Ramsey spaces `(R, ≤, approx)`:

1. **Axiomatic framework (`PaperLib.SetTheory.Ramsey.TopologicalRamseySpace`)**: Todorčević's Axioms A.1–A.4 on a nonempty preordered topological space `(R, ≤)` equipped with finite-approximation maps `approx : ℕ → R → AR` into a preordered approximation set `(AR, ≤_fin)`, together with metric product topology compatibility from `ℕ → AR` (discrete `AR`) and closedness of `R` in `ℕ → AR`.
2. **Initial segments, basic sets, and depth**: unique approximation length `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.lengthAR`, initial-segment partial order `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.IsInitSegAR`, cones `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.cone`, basic Ellentuck sets `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.matSet` (`[a, B]`) and `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.approxSet` (`[n, B]`), and depth `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.depth` in `ℕ∞` together with its finite-depth nonemptiness and stability characterizations.
3. **Metric topology, Polish cones, and the Ellentuck topology**: clopenness of metric cylinders, Hausdorff and totally disconnected metric structure on `R`, closedness of `cone B`, `matSet a B`, and `approxSet n B`, automatic countability of `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.approxBelow B` yielding `PolishSpace` and `StandardBorelSpace` on every `cone B` and `matSet a B` without assuming `[Countable AR]` (and `PolishSpace R` when `[Countable AR]`), and the clopen basis `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.ellentuckBasis` generating `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.ellentuckTopology R` refining `‹TopologicalSpace R›`.
4. **Fusion sequences**: `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.IsFusionSeq`, existence and uniqueness of the fusion limit `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.fusionLim`, `fusionLim_le`, and the infinite-covering property on `cone (fusionLim hA)` at exact depths `depth (A n) s = n`.
5. **Concrete finite benchmark witness**: concrete realization `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.boolTopologicalRamseySpace` on `Bool` with discrete equality preorders on `Bool` and `Option (ℕ × Bool)` and disjoint cones `cone true ≠ cone false`.

**Main definitions**

- `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace`
- `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.lengthAR`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.IsInitSegAR`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.cone`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.matSet`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.approxSet`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.depth`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.approxBelow`
- `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.ellentuckBasis`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.ellentuckTopology`
- `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.IsFusionSeq`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.fusionLim`
- `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.eqPreorder`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.boolApprox`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.boolTopologicalRamseySpace`

**Main results**

- `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.instT2Space`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.instTotallyDisconnectedSpace`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.instPolishSpace`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.instPolishSpaceCone`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.instStandardBorelSpaceCone`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.instPolishSpaceMatSet`
- `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.isTopologicalBasis_ellentuckBasis`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.isOpen_ellentuckTopology_matSet`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.isClopen_ellentuckTopology_matSet`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.ellentuckTopology_le_instTopologicalSpace`
- `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.fusionLim_mem_approxSet`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.eq_fusionLim_of_forall_mem_approxSet`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.fusionLim_le`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.frequently_mem_matSet_of_mem_cone_fusionLim`, and `TopologicalRamseySpace.frequently_le_approx_mem_matSet_of_mem_cone_fusionLim`
- `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.exists_nontrivial_topologicalRamseySpace`

**Literature-linked results**

- *theorem, exact match* — Intrinsic Polish and standard Borel structure on cones [B] and basic sets [a, B], refinement of the metric topology by the Ellentuck topology, existence and uniqueness of fusion limits, and infinite exact-depth covering along fusion cones. (18 declarations; Todorcevic 2010)

**Sources**: [Todorcevic 2010](https://doi.org/10.1515/9781400835409), *Introduction to Ramsey Spaces*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*


### The Abstract Ellentuck Theorem, Finite Borel Colorings, and the Canonical Ellentuck Space

`PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.Ellentuck` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ramsey/TopologicalRamseySpace/Ellentuck.lean) · 57 public theorems · 5 definitions · 1,412 lines

This module builds the infinite-dimensional Ramsey theory of Todorčević's topological Ramsey spaces on top of `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.Basic`:

1. **Combinatorial Ramsey predicates**: acceptance (`PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.Accepts`), rejection (`PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.Rejects`), decision (`PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.Decides`), completely Ramsey sets (`PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.IsCompletelyRamsey`), and Ramsey-null sets (`PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.IsRamseyNull`), together with Axiom A.3(2) downward transfer, `approxSet`-monotonicity, and `(matSet a B).Nonempty` characterizations.
2. **Todorčević's Abstract Ellentuck Theorem**: stage-by-stage fusion diagonalization, decision fusion (`PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.exists_approxSet_forall_decides`), Axiom A.4 rejection-propagation fusion (`PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.Rejects.exists_approxSet_forall_rejects`), complete Ramseyness of `ellentuckTopology R`-open sets, $\sigma$-ideal closure of `IsRamseyNull`, nowhere-dense and meager collapse (`TopologicalRamseySpace.isRamseyNull_iff_isNowhereDense_ellentuckTopology`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.isRamseyNull_iff_isMeagre_ellentuckTopology`), Baireness of `ellentuckTopology R` (`PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.baireSpace_ellentuckTopology`), $\sigma$-algebra closure of `IsCompletelyRamsey`, the exact Ellentuck equivalence `TopologicalRamseySpace.isCompletelyRamsey_iff_baireMeasurableSet_ellentuckTopology`, and `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.IsCompletelyRamsey.of_measurableSet` for metric-Borel sets.
3. **Finite Borel coloring Ramsey property**: `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.exists_approxSet_monochromatic_of_depth_eq` and `TopologicalRamseySpace.exists_approxSet_depth_monochromatic_of_le_approx` producing a monochromatic `[s, B]` with `B ∈ approxSet (depth A s) A` (and `B ∈ approxSet n A` when `depth A s = n`).
4. **Canonical Ellentuck space and depth-sharpness counterexample**: the `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace Descriptive.InfSubNat (Finset ℕ)` instance (`PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.instTopologicalRamseySpaceInfSubNat`), bridge identities with `Descriptive.infSubCube` and `Descriptive.ellentuckSet`, and the explicit counterexample `TopologicalRamseySpace.not_forall_le_approx_exists_approxSet_monochromatic_infSubNat` showing why `B ∈ approxSet n A` fails when `depth A s < n`.

**Main definitions**

- `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.Accepts`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.Rejects`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.Decides`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.IsCompletelyRamsey`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.IsRamseyNull`
- `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.instTopologicalRamseySpaceInfSubNat`

**Main results**

- `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.isCompletelyRamsey_iff_matSet_nonempty`
- `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.exists_approxSet_forall_decides`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.Rejects.exists_approxSet_forall_rejects`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.isCompletelyRamsey_of_isOpen_ellentuckTopology`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.isCompletelyRamsey_of_isOpen`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.IsRamseyNull.iUnion`, `TopologicalRamseySpace.isRamseyNull_iff_isNowhereDense_ellentuckTopology`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.isRamseyNull_iff_isMeagre_ellentuckTopology`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.baireSpace_ellentuckTopology`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.IsCompletelyRamsey.compl`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.IsCompletelyRamsey.iUnion`, `TopologicalRamseySpace.isCompletelyRamsey_iff_baireMeasurableSet_ellentuckTopology`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.IsCompletelyRamsey.of_measurableSet`
- `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.exists_approxSet_monochromatic_of_depth_eq`, `TopologicalRamseySpace.exists_approxSet_color_monochromatic_of_depth_eq`, `TopologicalRamseySpace.exists_approxSet_depth_monochromatic_of_le_approx`
- `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.approx_infSubNat`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.cone_infSubNat_eq_infSubCube`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.matSet_infSubNat_eq`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.matSet_infSubNat_appendFinset`, `TopologicalRamseySpace.not_forall_le_approx_exists_approxSet_monochromatic_infSubNat`

**Literature-linked results**

- *theorem, exact match* — Todorčević's Abstract Ellentuck Theorem: fusion diagonalization, collapse of meager and nowhere-dense sets to Ramsey-null sets, Baireness of the Ellentuck topology, equivalence of complete Ramseyness with the Ellentuck property of Baire, and monochromatic basic sets for finite metric-Borel colorings. (16 declarations; Todorcevic 2010)
- *theorem, close match* — Canonical topological Ramsey space instance on [ℕ]^∞ (InfSubNat) identifying cones and basic matSets with classical Ellentuck/Mathias neighborhoods and recovering the Galvin–Prikry and Ellentuck theorems. (5 declarations; Ellentuck 1974; Galvin & Prikry 1973; Mathias 1977)

**Sources**: [Todorcevic 2010](https://doi.org/10.1515/9781400835409), *Introduction to Ramsey Spaces*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Ellentuck 1974](https://doi.org/10.2307/2272356), *A new proof that analytic sets are Ramsey*; [Galvin & Prikry 1973](https://doi.org/10.2307/2272055), *Borel sets and Ramsey's theorem*; [Mathias 1977](https://doi.org/10.1016/0003-4843(77)90006-7), *Happy families*


### Strict Finitization, Approximation Images, and General Fusion Sequences

`PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.StrictFinitization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Ramsey/TopologicalRamseySpace/StrictFinitization.lean) · 39 public theorems · 6 definitions · 547 lines

This module extends `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace` with:

1. **Strict initial segments (`IsStrictInitSegAR`)** and **approximation images (`approxImage`)**, together with neighborhood characterizations in `ellentuckTopology R` and the **abstract Baire property (`HasAbstractBaire`)**.
2. **General fusion sequences (`IsGenFusionSeq`)** along arbitrary strictly increasing index sequences `n : ℕ → ℕ`, with existence and uniqueness of the fusion limit (`IsGenFusionSeq.limit`).
3. **Strict finitization (`HasStrictFinitization`)** (Todorčević's strict Axiom **A.2(3)**: `a ⊏ b → b ≤ c → ∃ d ⊏ c, a ≤ d`), yielding the fundamental length–depth bound `lengthAR_le_depth`, `depth_approx_self`, strict depth monotonicity along proper initial segments, finiteness of bounded-depth approximation sets, and the canonical instance `instHasStrictFinitizationInfSubNat` on `Descriptive.InfSubNat`.
4. **TFAE and partition corollaries**: three-way equivalences `isRamseyNull_tfae`, `isCompletelyRamsey_tfae`, and finite Baire-measurable partition homogeneity `abstractEllentuck_partition`.

**Main definitions**

- `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.IsStrictInitSegAR`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.approxImage`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.HasAbstractBaire`
- `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.IsGenFusionSeq`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.IsGenFusionSeq.limit`
- `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.HasStrictFinitization`

**Main results**

- `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.IsGenFusionSeq.existsUnique_limit`
- `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.lengthAR_le_of_le_approx`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.lengthAR_le_depth`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.depth_approx_self`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.depth_lt_depth_of_isStrictInitSegAR`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.finite_depth_le`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.instHasStrictFinitizationInfSubNat`
- `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.isRamseyNull_tfae`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.isCompletelyRamsey_tfae`, `PaperLib.SetTheory.Ramsey.TopologicalRamseySpace.abstractEllentuck_partition`

**Literature-linked results**

- *theorem, exact match* — Unique limits of general fusion sequences, length–depth inequality |a| ≤ depth_B(a) and strict depth monotonicity under strict finitization, strict finitization on [ℕ]^∞, and three-way Abstract Ellentuck equivalences. (11 declarations; Todorcevic 2010)

**Sources**: [Todorcevic 2010](https://doi.org/10.1515/9781400835409), *Introduction to Ramsey Spaces*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*


