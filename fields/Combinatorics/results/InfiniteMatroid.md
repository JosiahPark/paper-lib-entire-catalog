# Infinite Matroid

Area `PaperLib.Combinatorics.InfiniteMatroid` of DeepMind's PaperLib: 11 modules, 534 public theorems, 51 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AugmentingPath` | 102 | Exchange Digraphs, Augmenting Paths, and the Matroid Intersection Property |
| `CantorBernstein` | 15 | The Cantor–Bernstein Common-Base Theorem for Infinite Matroids |
| `CountableCommonBase` | 17 | Countable Common Bases, Feasible Extensions, and Countable Finitary Packing–Covering |
| `CountableIntersection` | 50 | Feasible Sets, Stabilizing Cones, and Countable Matroid Intersection |
| `DirectSum` | 32 | Direct Sums of Finite-Rank and Finite Matroids and Direct-Sum Matroid Intersection |
| `Finitarization` | 78 | Finitarization, Cofinitarization, and Nearly Finitary Infinite Matroids |
| `HallConjecture` | 20 | Matroidal Hall's Condition and the Aharoni–Ziv Conjecture |
| `Hindrance` | 57 | Matroid Intersection Hindrances and the Wasteful Hindrance Conjecture |
| `PackingCovering` | 46 | Bowler–Carmesin Packing–Covering Duality and Partition-Matroid Intersection |
| `Wave` | 97 | Aharoni Waves and Wave Conditions for Infinite Matroids |
| `WaveReduction` | 20 | Wave-Condition Reductions and Mixed Infinite Matroid Intersection |

### Exchange Digraphs, Augmenting Paths, and the Matroid Intersection Property

`PaperLib.Combinatorics.InfiniteMatroid.AugmentingPath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/InfiniteMatroid/AugmentingPath.lean) · 102 public theorems · 11 definitions · 1,408 lines

Flags: states conjecture(s)

This module develops the complementary-slackness formulation of matroid intersection on arbitrary matroids `Matroid α`, Nash-Williams' open matroid intersection conjectures, Bowler–Carmesin intersection duality, auxiliary exchange digraphs, augmenting chains and augmenting paths, arc persistence and closure formulas under symmetric-difference augmentation, reachability criteria for optimality, and Edmonds' augmenting-path proof of the finite matroid intersection property.

**Main declarations**

- `Matroid.HasIntersectionProperty`, `Matroid.hasIntersectionProperty_iff_isBasis`, `Matroid.hasIntersectionProperty_iff_restrict_isBase`, `Matroid.HasIntersectionProperty.dual`, `Matroid.dual_hasIntersectionProperty_dual_iff`: the matroid intersection property, basis and restriction characterizations, and Bowler–Carmesin duality.
- `Matroid.NashWilliamsIntersectionConjectureFor`, `Matroid.NashWilliamsFinitaryIntersectionConjectureFor`, `Matroid.NashWilliamsIntersectionConjectureFor.finitary`, `Matroid.nashWilliamsIntersectionConjectureFor_congr`, `Matroid.nashWilliamsFinitaryIntersectionConjectureFor_congr`: open-conjecture predicates for Nash-Williams' matroid intersection conjecture and its finitary specialization.
- `Matroid.exchangeArc`, `Matroid.exchangeArc_swap`, `Matroid.exchangeArc_of_subset`, `Matroid.fundCircuit_subset_of_forall_exchangeArc`, `Matroid.fundCircuit_eq_of_forall_exchangeArc_mem`: directed arcs of the auxiliary exchange digraph and fundamental-circuit persistence under superset extensions.
- `Matroid.IsAugmentingChain`, `Matroid.IsAugmentingPath`, `Matroid.augmentingPathStart`, `Matroid.augmentingPathEnd`: augmenting chains, minimal augmenting paths, absence of forward jumping arcs, uniqueness of the path ordering, and canonical start/end vertices.
- `Matroid.IsAugmentingPath.indep_symmDiff`, `Matroid.IsAugmentingPath.exchangeArc_symmDiff`, `Matroid.IsAugmentingPath.closure_symmDiff_left`, `Matroid.IsAugmentingPath.closure_symmDiff_right`: common independence, arc persistence, and span formulas under augmenting-path symmetric difference.
- `Matroid.exists_isAugmentingPath_start_eq_of_reflTransGen`, `Matroid.HasIntersectionProperty.of_not_exists_isAugmentingPath`, `Matroid.HasIntersectionProperty.of_finite`, `Matroid.nashWilliamsIntersectionConjectureFor_of_finite`: shortest-walk extraction, optimality bipartition, and the unconditional finite matroid intersection property.

**Literature-linked results**

- *conjecture, exact match* — Nash-Williams' general infinite matroid intersection conjecture for arbitrary matroids M and N. (1 declaration; Aharoni & Ziv 1998; Bowler & Carmesin 2015; Aigner-Horev, Carmesin & Fröhlich 2018)
- *conjecture, exact match* — Nash-Williams' intersection conjecture specialized to pairs of finitary infinite matroids. (1 declaration; Aharoni & Ziv 1998; Bowler & Carmesin 2015; Aigner-Horev, Carmesin & Fröhlich 2018)
- *theorem, close match* — Symmetry and duality of the intersection property, augmenting-path augmentation lemmas, and finite-corank reductions. (102 declarations; Bruhn, Diestel, Kriesell et al. 2013; Bowler & Carmesin 2015; Aharoni & Ziv 1998; Aigner-Horev, Carmesin & Fröhlich 2018)

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Aharoni & Ziv 1998](https://doi.org/10.1112/s0024610798006723), *The Intersection of Two Infinite Matroids*; [Bowler & Carmesin 2015](https://doi.org/10.1007/s00493-014-2953-2), *Matroid intersection, base packing and base covering for infinite matroids*; [Aigner-Horev, Carmesin & Fröhlich 2018](https://doi.org/10.1016/j.disc.2018.02.018), *On the intersection of infinite matroids*; [Bruhn, Diestel, Kriesell et al. 2013](https://doi.org/10.1016/j.aim.2013.01.011), *Axioms for infinite matroids*


### The Cantor–Bernstein Common-Base Theorem for Infinite Matroids

`PaperLib.Combinatorics.InfiniteMatroid.CantorBernstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/InfiniteMatroid/CantorBernstein.lean) · 15 public theorems · 14 definitions · 1,406 lines

This module establishes the Cantor–Bernstein common-base theorem of Erde, Gollin, Joó, Knappe, and Pitz for pairs of finitary or cofinitary matroids on arbitrary (possibly uncountable) ground sets, together with its Aharoni wave common-base consequences and sharpness witnesses:

1. **Countable Cantor–Bernstein common-base theorem**: when `M₀` and `M₁` are finitary matroids on a countable common ground set, an `M₁`-independent base `B₀` of `M₀` and an `M₀`-independent base `B₁'` of `M₁` determine an iterative fundamental-circuit base-exchange sequence `(I_n)` choosing the minimum-index unspanned element of `B₁'` in `M₁` and evicting the maximum-index element outside `B₁'` from its `M₀`-fundamental circuit. Well-foundedness of the colexicographic order on `Finset ℕ` and stabilization of `M₁`-fundamental circuits ensure that the limit set `(⋃ n, I_n ∩ B₁') ∪ (⋂ n, I_n \ B₁')` is a common base of `M₀` and `M₁`. Duality handles two cofinitary matroids, and a direct-sum against fiber-partition construction on `Bool × α` handles the mixed finitary–cofinitary cases.
2. **Transfinite reduction to arbitrary ground sets**: combining countable fundamental-circuit and fundamental-cocircuit closure with Zorn's lemma over compatible partial common bases extends the theorem to arbitrary ground sets in both base-inclusion form (`Matroid.exists_common_isBase_of_subset_isBase`) and independent-base form (`Matroid.exists_common_isBase_of_finitary_or_cofinitary` and the four typeclass specializations).
3. **Common bases on waves**: under Aharoni's wave condition `M.HasWaveCondition N`, whenever each of `M` and `N` is finitary or cofinitary and `W` is an `(M, N)`-wave (in particular for `W = M.maxWave N`), the minors `M ↾ W` and `N.contractTo W` share a common base.
4. **Non-vacuity and sharpness witnesses**: we construct distinct finitary matroids on `[Nontrivial α]` sharing a common base, a negative witness on `[Nontrivial α]` showing that one-sided base independence does not yield a common base, and an infinite transversal-matroid pair on `ℕ × ℕ` exhibiting strict inclusions `B₀ ⊂ B₁` and `B₁' ⊂ B₀'` with an explicit common base.

**Main declarations**

- `Matroid.instCofinitaryContractTo`: contraction `M.contractTo X` preserves `Matroid.Cofinitary`.
- `Matroid.exists_common_isBase_of_subset_isBase`, `Matroid.exists_common_isBase_of_finitary_or_cofinitary`: the Cantor–Bernstein common-base theorem for pairs of finitary or cofinitary matroids on arbitrary ground sets.
- `Matroid.exists_common_isBase_of_finitary`, `Matroid.exists_common_isBase_of_cofinitary`, `Matroid.exists_common_isBase_of_finitary_cofinitary`, `Matroid.exists_common_isBase_of_cofinitary_finitary`: typeclass specializations for all four combinations of `Finitary` and `Cofinitary`.
- `Matroid.HasWaveCondition.exists_common_isBase_of_isWave`, `Matroid.HasWaveCondition.exists_common_isBase_of_isWave_of_finitary`, `Matroid.HasWaveCondition.exists_common_isBase_of_isWave_of_cofinitary`, `Matroid.HasWaveCondition.exists_common_isBase_maxWave`, `Matroid.HasWaveCondition.exists_common_isBase_maxWave_of_finitary`, `Matroid.HasWaveCondition.exists_common_isBase_maxWave_of_cofinitary`: common bases of `M ↾ W` and `N.contractTo W` under `M.HasWaveCondition N`.
- `Matroid.exists_common_isBase_ne_of_finitary`, `Matroid.exists_isBase_indep_not_exists_common_isBase`, `Matroid.exists_ssubset_isBase_common_isBase`: positive non-vacuity, one-sided failure, and strict-inclusion sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Cantor–Bernstein common-base theorems for uncountable finitary/cofinitary matroids and wave-condition common-base implications. (15 declarations; Erde, Gollin, Joó et al. 2021; Aharoni & Ziv 1998; Aigner-Horev, Carmesin & Fröhlich 2018; Joó 2021)

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Erde, Gollin, Joó et al. 2021](https://doi.org/10.1016/j.jctb.2021.01.004), *A Cantor-Bernstein-type theorem for spanning trees in infinite graphs*; [Aharoni & Ziv 1998](https://doi.org/10.1112/s0024610798006723), *The Intersection of Two Infinite Matroids*; [Aigner-Horev, Carmesin & Fröhlich 2018](https://doi.org/10.1016/j.disc.2018.02.018), *On the intersection of infinite matroids*; [Joó 2021](https://doi.org/10.1016/j.aim.2021.107608), *Proof of Nash-Williams' intersection conjecture for countable matroids*


### Countable Common Bases, Feasible Extensions, and Countable Finitary Packing–Covering

`PaperLib.Combinatorics.InfiniteMatroid.CountableCommonBase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/InfiniteMatroid/CountableCommonBase.lean) · 17 public theorems · 0 definitions · 344 lines

This module combines Joó's countable matroid intersection and mixed intersection theorems with the Cantor–Bernstein common-base theorem and the Bowler–Carmesin partition-matroid reduction to establish four main consequences for infinite matroids:

1. **Common-base wave characterizations**: for matroids `M` and `N` on a common ground set `M.E = N.E` where each of `M, N` is finitary or cofinitary, `M` and `N` share a common base if and only if both `M.HasWaveCondition N` and `N.HasWaveCondition M` hold whenever `M.E` is countable (`Matroid.exists_common_isBase_iff_hasWaveCondition_of_countable`) or unconditionally across arbitrary ground sets in the mixed finitary–cofinitary cases (`Matroid.exists_common_isBase_iff_hasWaveCondition_of_finitary_cofinitary`, `Matroid.exists_common_isBase_iff_hasWaveCondition_of_cofinitary_finitary`).
2. **Feasible-set extension characterizations**: whenever `(M ／ I, N ／ I)` satisfies `Matroid.HasIntersectionProperty`—and hence unconditionally for countable nearly (co)finitary pairs and arbitrary-ground-set mixed nearly finitary / nearly cofinitary pairs—a set `I` is feasible for `(M, N)` if and only if `I` extends to an `M`-independent base of `N` (`Matroid.HasIntersectionProperty.isFeasible_iff_exists_isBase_indep`, `Matroid.isFeasible_iff_exists_isBase_indep_of_countable_nearly`).
3. **Unconditional countable finitary packing–covering**: every nonempty countable family of finitary matroids on a countable common ground set satisfies `Matroid.HasPackingCovering` (`Matroid.HasPackingCovering.of_countable_finitary`, `Matroid.hasPackingCovering_of_countable_finitary`).
4. **Sharpness and mixed infinite witnesses**: a `[Nontrivial α]` sharpness witness showing that one-sided `M.HasWaveCondition N` without `N.HasWaveCondition M` fails to produce a common base, and an explicit infinite direct-sum pair on `ℕ ⊕ ℕ` where `M` is finitary but not cofinitary, `N` is cofinitary but not finitary, and `M, N` satisfy both wave conditions and share a common base.

**Main declarations**

- `Matroid.hasWaveCondition_and_symm_of_exists_common_isBase`, `Matroid.HasIntersectionProperty.exists_common_isBase_iff_hasWaveCondition`, `Matroid.exists_common_isBase_iff_hasWaveCondition_of_countable`, `Matroid.exists_common_isBase_iff_hasWaveCondition_of_countable_finitary`, `Matroid.exists_common_isBase_iff_hasWaveCondition_of_countable_cofinitary`, `Matroid.exists_common_isBase_iff_hasWaveCondition_of_finitary_cofinitary`, `Matroid.exists_common_isBase_iff_hasWaveCondition_of_cofinitary_finitary`: wave-condition characterizations of common bases on countable and mixed ground sets.
- `Matroid.isFeasible_of_subset_isBase_indep`, `Matroid.HasIntersectionProperty.isFeasible_iff_exists_isBase_indep`, `Matroid.isFeasible_iff_exists_isBase_indep_of_countable_nearly`, `Matroid.isFeasible_iff_exists_isBase_indep_of_countable_finitary`, `Matroid.isFeasible_iff_exists_isBase_indep_of_nearlyFinitary_nearlyCofinitary`, `Matroid.isFeasible_iff_exists_isBase_indep_of_nearlyCofinitary_nearlyFinitary`: feasible-set characterizations via extension to an `M`-independent `N`-base.
- `Matroid.HasPackingCovering.of_countable_finitary`, `Matroid.hasPackingCovering_of_countable_finitary`: unconditional Bowler–Carmesin packing–covering theorem for countable families of finitary matroids on countable ground sets.
- `Matroid.exists_hasWaveCondition_not_symm_not_common_isBase`, `Matroid.exists_finitary_not_cofinitary_cofinitary_not_finitary_common_isBase`: one-sided wave sharpness witness on `[Nontrivial α]` and mixed non-cofinitary / non-finitary infinite common-base witness on `ℕ ⊕ ℕ`.

**Literature-linked results**

- *theorem, close match* — Wave characterizations of common bases for countable and mixed finitary/cofinitary matroids, and countable packing–covering duality. (17 declarations; Joó 2021; Bowler & Carmesin 2015; Erde, Gollin, Joó et al. 2021; Aigner-Horev, Carmesin & Fröhlich 2018)

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Joó 2021](https://doi.org/10.1016/j.aim.2021.107608), *Proof of Nash-Williams' intersection conjecture for countable matroids*; [Bowler & Carmesin 2015](https://doi.org/10.1007/s00493-014-2953-2), *Matroid intersection, base packing and base covering for infinite matroids*; [Erde, Gollin, Joó et al. 2021](https://doi.org/10.1016/j.jctb.2021.01.004), *A Cantor-Bernstein-type theorem for spanning trees in infinite graphs*; [Aigner-Horev, Carmesin & Fröhlich 2018](https://doi.org/10.1016/j.disc.2018.02.018), *On the intersection of infinite matroids*


### Feasible Sets, Stabilizing Cones, and Countable Matroid Intersection

`PaperLib.Combinatorics.InfiniteMatroid.CountableIntersection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/InfiniteMatroid/CountableIntersection.lean) · 50 public theorems · 3 definitions · 997 lines

This module develops feasible and nice feasible common independent sets (`Matroid.IsFeasible`, `Matroid.IsNiceFeasible`), pasting across contractions, nice feasibility of max-wave common bases, augmenting-path nice extensions, fundamental-circuit extraction inside `I`-spanned circuits of finitary matroids, stabilizing reachability cones (`Matroid.exchangeReachable`), and Attila Joó's countable matroid intersection and independent-base wave theorems.

**Main declarations**

- `Matroid.IsFeasible`, `Matroid.IsNiceFeasible`, `Matroid.IsFeasible.union_of_contract`, `Matroid.IsNiceFeasible.union_of_contract`, `Matroid.isNiceFeasible_of_isBase_maxWave`, `Matroid.IsNiceFeasible.exists_superset_symmDiff_isNiceFeasible`: feasible and nice feasible common independent sets, minor pasting, max-wave common bases, and augmenting-path extension.
- `Matroid.IsCircuit.exists_mem_fundCircuit_of_subset_closure`: fundamental-circuit extraction inside `I`-spanned circuits of a finitary matroid.
- `Matroid.exchangeReachable`, `Matroid.exchangeReachable_stabilize_step`, `Matroid.exchangeReachable_stabilize_of_le`, `Matroid.HasStrongWaveCondition.exists_isNiceFeasible_mem_closure`: stabilizing reachability cones and Joó's key spanning lemma.
- `Matroid.HasWaveCondition.exists_isBase_indep_of_countable_finitary`, `Matroid.HasIntersectionProperty.of_countable_finitary`, `Matroid.nashWilliamsFinitaryIntersectionConjectureFor_of_countable`, `Matroid.HasIntersectionProperty.of_countable_nearly`, `Matroid.exists_isBase_indep_iff_hasWaveCondition_of_countable_nearly`: countable finitary and nearly (co)finitary matroid intersection and independent-spanning theorems.

**Literature-linked results**

- *theorem, exact match* — Contraction pasting, augmenting-path extension preserve nice feasibility, and Nash-Williams matroid intersection on countable ground sets. (50 declarations; Joó 2021; Aharoni & Ziv 1998; Aigner-Horev, Carmesin & Fröhlich 2018)

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Joó 2021](https://doi.org/10.1016/j.aim.2021.107608), *Proof of Nash-Williams' intersection conjecture for countable matroids*; [Aharoni & Ziv 1998](https://doi.org/10.1112/s0024610798006723), *The Intersection of Two Infinite Matroids*; [Aigner-Horev, Carmesin & Fröhlich 2018](https://doi.org/10.1016/j.disc.2018.02.018), *On the intersection of infinite matroids*


### Direct Sums of Finite-Rank and Finite Matroids and Direct-Sum Matroid Intersection

`PaperLib.Combinatorics.InfiniteMatroid.DirectSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/InfiniteMatroid/DirectSum.lean) · 32 public theorems · 2 definitions · 597 lines

This module develops direct sums of finite-rank matroids (`Matroid.IsDirectSumOfFiniteRank`) and direct sums of finite matroids (`Matroid.IsDirectSumOfFinite`) on arbitrary ground sets, proves their equivalence with indexed `Matroid.disjointSigma` decompositions, establishes finitariness, cofinitariness, invariance under embeddings/equivalences and disjoint sums, and deduces both the Aharoni–Ziv countable direct-sum matroid intersection theorem and the Bowler–Carmesin arbitrary-cardinality finite-summand matroid intersection theorem.

**Main declarations**

- `Matroid.disjointSigma_restrict_eq`, `Matroid.disjointSigma_isSeparator`: restriction to any summand ground set of `Matroid.disjointSigma` recovers that summand as a separator.
- `Matroid.IsDirectSumOfFiniteRank`, `Matroid.isDirectSumOfFiniteRank_def`, `Matroid.isDirectSumOfFiniteRank_iff_exists_disjointSigma`, `Matroid.IsDirectSumOfFiniteRank.of_rankFinite`, `Matroid.isDirectSumOfFiniteRank_disjointSigma`, `Matroid.IsDirectSumOfFiniteRank.mapEmbedding`, `Matroid.IsDirectSumOfFiniteRank.mapEquiv`, `Matroid.IsDirectSumOfFiniteRank.disjointSum`, `Matroid.IsDirectSumOfFiniteRank.sum`, `Matroid.isDirectSumOfFiniteRank_sum'`, `Matroid.IsDirectSumOfFiniteRank.finitary`, `Matroid.Connected.rankFinite_of_isDirectSumOfFiniteRank`: direct sums of finite-rank matroids, structural closure, finitariness, and collapse to finite rank under connectedness.
- `Matroid.IsDirectSumOfFinite`, `Matroid.isDirectSumOfFinite_def`, `Matroid.isDirectSumOfFinite_iff_exists_disjointSigma`, `Matroid.IsDirectSumOfFinite.isDirectSumOfFiniteRank`, `Matroid.IsDirectSumOfFinite.finitary`, `Matroid.IsDirectSumOfFinite.cofinitary`, `Matroid.isDirectSumOfFinite_freeOn`, `Matroid.isDirectSumOfFiniteRank_freeOn`: direct sums of finite matroids and simultaneous finitariness and cofinitariness.
- `Matroid.IsDirectSumOfFiniteRank.hasIntersectionProperty_of_countable_finitary`, `Matroid.disjointSigma_hasIntersectionProperty_of_countable_finitary`: the Aharoni–Ziv intersection theorem for countable direct sums of finite-rank matroids against finitary matroids.
- `Matroid.IsDirectSumOfFinite.hasIntersectionProperty_of_nearlyFinitary`, `Matroid.IsDirectSumOfFinite.hasIntersectionProperty_of_nearlyCofinitary`, `Matroid.disjointSigma_hasIntersectionProperty_of_finite_nearlyFinitary`: the Bowler–Carmesin intersection theorem for direct sums of finite matroids against nearly (co)finitary matroids on arbitrary ground sets, together with non-vacuity and strict separation witnesses.

**Literature-linked results**

- *theorem, close match* — Finitariness, cofinitariness, minor closure, and matroid intersection for direct sums of finite-rank matroids. (32 declarations; Erde, Gollin, Joó et al. 2021; Bruhn, Diestel, Kriesell et al. 2013; Bowler & Carmesin 2015; Aigner-Horev, Carmesin & Fröhlich 2018)

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Erde, Gollin, Joó et al. 2021](https://doi.org/10.1007/s00493-020-4422-4), *Base Partition for Mixed Families of Finitary and Cofinitary Matroids*; [Bruhn, Diestel, Kriesell et al. 2013](https://doi.org/10.1016/j.aim.2013.01.011), *Axioms for infinite matroids*; [Bowler & Carmesin 2015](https://doi.org/10.1007/s00493-014-2953-2), *Matroid intersection, base packing and base covering for infinite matroids*; [Aigner-Horev, Carmesin & Fröhlich 2018](https://doi.org/10.1016/j.disc.2018.02.018), *On the intersection of infinite matroids*


### Finitarization, Cofinitarization, and Nearly Finitary Infinite Matroids

`PaperLib.Combinatorics.InfiniteMatroid.Finitarization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/InfiniteMatroid/Finitarization.lean) · 78 public theorems · 5 definitions · 1,178 lines

This module develops the finitarization and cofinitarization functors on arbitrary infinite matroids `Matroid α` together with the minor-closed hierarchy of finitary, cofinitary, nearly finitary, and nearly cofinitary matroids:

1. **Cofinitary matroids**: `Matroid.Cofinitary` characterizes matroids whose dual `M✶` is finitary (equivalently, every cocircuit of `M` is finite), with unconditional closure under restrictions, deletions, contractions, and arbitrary minors.
2. **Finitarization and cofinitarization**: `Matroid.finitarize` equips `M.E` with the finitary matroid whose independent sets are the subsets of `M.E` all of whose finite subsets are `M`-independent, so its circuits are precisely the finite circuits of `M` and every base of `M.finitarize` spans `M`. Dualizing defines `Matroid.cofinitarize`, whose independent sets are `M`-independent and whose cocircuits are the finite cocircuits of `M`. We establish compatibility with restrictions, deletions, and contractions, together with contraction rank comparisons.
3. **Nearly finitary and nearly cofinitary matroids**: `Matroid.NearlyFinitary` and `Matroid.NearlyCofinitary` capture matroids whose bases extend by finitely many elements to bases of `M.finitarize` (respectively, duals thereof). Via strong circuit elimination we prove the basis-trimming theorem `Matroid.NearlyFinitary.finite_diff_of_finitarize_indep_isBasis`, deduce simultaneous finite trimming for pairs of nearly finitary matroids, unconditional minor closure of all four classes (and cardinal-bounded minor closure), and finite-rank contraction transfer from `M.cofinitarize` and `M.finitarize` back to `M`.
4. **Class separations**: infinite uniform matroids `unifOn Set.univ 1` on `ℕ`, their duals, and countable direct sums `Matroid.sum'` on `ℕ × ℕ` strictly separate `Finitary`, `Cofinitary`, `NearlyFinitary`, and `NearlyCofinitary` under standard Lean axioms.

**Main declarations**

- `Matroid.Cofinitary`, `Matroid.cofinitary_iff_forall_isCocircuit_finite`: cofinitary matroid typeclass and finite-cocircuit characterization.
- `Matroid.finitarize`, `Matroid.finitarize_isCircuit_iff`, `Matroid.IsBase.spanning_of_finitarize`, `Matroid.Indep.finitarize_contract`, `Matroid.contract_eRank_le_finitarize_contract_eRank`: finitarization construction, circuit characterization, spanning bases, and contraction rank bounds.
- `Matroid.cofinitarize`, `Matroid.Indep.of_cofinitarize`, `Matroid.cofinitarize_isCocircuit_iff`: cofinitarization construction, independence transfer, and finite-cocircuit characterization.
- `Matroid.NearlyFinitary`, `Matroid.NearlyCofinitary`, `Matroid.NearlyFinitary.finite_diff_of_finitarize_indep_isBasis`, `Matroid.NearlyFinitary.exists_common_indep_finite_diff`, `Matroid.isMinor_closed_cardinal_lt`, `Matroid.NearlyCofinitary.eRank_restrict_contract_lt_top`, `Matroid.eRank_restrict_contract_lt_top_of_finite_diff`: nearly (co)finitary classes, basis trimming, minor closure, and finite-rank contraction transfer.
- `Matroid.sum_dual`, `Matroid.sum_finitarize`, `Matroid.sum_cofinitarize`, `Matroid.sum_finitary_iff`, `Matroid.sum_cofinitary_iff`, `Matroid.sum_nearlyFinitary_iff`, `Matroid.sum_nearlyCofinitary_iff`, `Matroid.mapEquiv_symm`, `Matroid.mapEquiv_finitarize`, `Matroid.mapEquiv_cofinitarize`, `Matroid.mapEquiv_finitary_iff`, `Matroid.mapEquiv_cofinitary_iff`, `Matroid.mapEquiv_nearlyFinitary_iff`, `Matroid.mapEquiv_nearlyCofinitary_iff`: direct-sum and ground-equivalence functoriality and class-invariance equivalences.
- `Matroid.exists_finitary_nearlyCofinitary_not_cofinitary`, `Matroid.exists_cofinitary_nearlyFinitary_not_finitary`, `Matroid.exists_finitary_not_nearlyCofinitary`, `Matroid.exists_cofinitary_not_nearlyFinitary`: standard Lean axioms separation witnesses on `ℕ` and `ℕ × ℕ`.

**Literature-linked results**

- *theorem, close match* — Matroid duality between finitary and cofinitary, finite-circuit/cocircuit characterizations, and minor closure. (78 declarations; Bruhn, Diestel, Kriesell et al. 2013; Aigner-Horev, Carmesin & Fröhlich 2018; Erde, Gollin, Joó et al. 2021)

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Bruhn, Diestel, Kriesell et al. 2013](https://doi.org/10.1016/j.aim.2013.01.011), *Axioms for infinite matroids*; [Aigner-Horev, Carmesin & Fröhlich 2018](https://doi.org/10.1016/j.disc.2018.02.018), *On the intersection of infinite matroids*; [Erde, Gollin, Joó et al. 2021](https://doi.org/10.1007/s00493-020-4422-4), *Base Partition for Mixed Families of Finitary and Cofinitary Matroids*


### Matroidal Hall's Condition and the Aharoni–Ziv Conjecture

`PaperLib.Combinatorics.InfiniteMatroid.HallConjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/InfiniteMatroid/HallConjecture.lean) · 20 public theorems · 2 definitions · 297 lines

Flags: states conjecture(s)

This module develops the matroidal Hall's condition (`Matroid.HasMatroidalHallCondition`) and the open Aharoni–Ziv conjecture (`Matroid.AharoniZivHallConjectureFor`) for finitary matroids, together with their equivalence to Aharoni's wave condition and Nash-Williams' finitary matroid intersection conjecture:

1. **Matroidal Hall's condition**: `M.HasMatroidalHallCondition N` asserts that `M.E = N.E` and that for every `X ⊆ M.E`, if `M ↾ X` admits a base independent in `N.contractTo X`, then `N.contractTo X` admits an `(M ↾ X)`-independent base. We establish its identity with `Matroid.HasWaveCondition`, duality, minor hereditariness under `＼ X` and `／ X`, and positive/negative witnesses on `[Nontrivial α]` and `ℕ`.
2. **Aharoni–Ziv conjecture**: `Matroid.AharoniZivHallConjectureFor α` states that every pair of finitary matroids `M, N : Matroid α` satisfying `M.HasMatroidalHallCondition N` admits an `M`-independent base of `N`. We prove equivalence with the obstruction form of Aharoni–Ziv (Conjecture 3.3), equivalence with `Matroid.NashWilliamsFinitaryIntersectionConjectureFor α`, ground-equivalence invariance, and unconditional validity on countable and finite carriers in standard Lean axioms.

**Main declarations**

- `Matroid.HasMatroidalHallCondition`, `Matroid.hasMatroidalHallCondition_iff_hasWaveCondition`, `Matroid.HasWaveCondition.delete_contract`, `Matroid.HasMatroidalHallCondition.delete_contract`, `Matroid.hasMatroidalHallCondition_dual_iff`: matroidal Hall's condition, wave equivalence, contraction–deletion hereditariness, and matroid duality.
- `Matroid.AharoniZivHallConjectureFor`, `Matroid.aharoniZivHallConjectureFor_iff`, `Matroid.aharoniZivHallConjectureFor_iff_not_exists_isBase_iff`, `Matroid.aharoniZivHallConjectureFor_iff_nashWilliamsFinitaryIntersectionConjectureFor`, `Matroid.aharoniZivHallConjectureFor_congr`, `Matroid.aharoniZivHallConjectureFor_of_countable`, `Matroid.aharoniZivHallConjectureFor_of_finite`: the Aharoni–Ziv conjecture predicate, equivalence with Nash-Williams' finitary matroid intersection conjecture, and unconditional verification on countable and finite carriers.

**Literature-linked results**

- *conjecture, exact match* — Aharoni–Ziv matroidal Hall conjecture for finitary infinite matroids M and N. (1 declaration; Aharoni & Ziv 1998; Joó 2021)
- *theorem, close match* — Equivalence between matroidal Hall condition, Aharoni's wave condition, and Nash-Williams' finitary intersection property. (20 declarations; Aharoni & Ziv 1998; Joó 2021; Bowler & Carmesin 2015)

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Aharoni & Ziv 1998](https://doi.org/10.1112/s0024610798006723), *The Intersection of Two Infinite Matroids*; [Joó 2021](https://doi.org/10.1016/j.aim.2021.107608), *Proof of Nash-Williams' intersection conjecture for countable matroids*; [Bowler & Carmesin 2015](https://doi.org/10.1007/s00493-014-2953-2), *Matroid intersection, base packing and base covering for infinite matroids*


### Matroid Intersection Hindrances and the Wasteful Hindrance Conjecture

`PaperLib.Combinatorics.InfiniteMatroid.Hindrance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/InfiniteMatroid/Hindrance.lean) · 57 public theorems · 5 definitions · 581 lines

Flags: states conjecture(s)

This module develops Aharoni–Ziv wave sets (`Matroid.IsWaveSet`), matroid-intersection hindrances (`Matroid.IsHindrance`, `Matroid.IsHindered`), their structural correspondence with Bowler–Carmesin waves (`Matroid.IsWave`) and Aharoni's wave condition (`Matroid.HasWaveCondition`), and the finitary wasteful matroid-intersection hindrance conjecture (`Matroid.WastefulHindranceConjecture`) under standard Lean axioms.

**Main declarations**

- `Matroid.Indep.contractTo_of_subset`, `Matroid.IsWave.closure`, `Matroid.maxWave_isFlat`: monotonicity of `contractTo` independence and `M`-closure stability of `(M, N)`-waves.
- `Matroid.IsWaveSet`: Aharoni–Ziv `(M, N)`-wave sets, with `Matroid.IsWaveSet.isWave`, `Matroid.IsWave.isWaveSet_of_isBase`, and `Matroid.isWave_and_isFlat_iff_exists_isWaveSet`.
- `Matroid.IsHindrance`, `Matroid.IsHindered`: `(M, N)`-hindrances and hindered matroid pairs, with `Matroid.HasStrongWaveCondition.not_isHindered`, `Matroid.isHindered_of_not_hasWaveCondition`, `Matroid.isHindered_iff_not_hasWaveCondition_of_rankFinite`, and `Matroid.hasWaveCondition_iff_forall_isWaveSet_exists_not_isHindrance`.
- `Matroid.WastefulHindranceConjectureFor`, `Matroid.WastefulHindranceConjecture`: the finitary wasteful matroid-intersection hindrance conjecture (Joó, 2025).
- `Matroid.wastefulHindranceConjectureFor_of_finite`, `Matroid.HasIntersectionProperty.isHindered_of_cRank_lt`, `Matroid.isHindered_of_contract_cRank_lt_of_countable_finitary_of_finite`, `Matroid.exists_finitary_common_isBase_and_isHindered`: unconditional special cases and infinite-rank separation under standard Lean axioms.

**Literature-linked results**

- *conjecture, exact match* — Fixed-matroid-pair wasteful hindrance conjecture characterizing intersection via hindrances. (1 declaration; Aharoni & Ziv 1998; Aigner-Horev, Carmesin & Fröhlich 2018; Joó 2021)
- *conjecture, exact match* — Universal finitary wasteful hindrance conjecture for infinite matroid intersection. (1 declaration; Aharoni & Ziv 1998; Aigner-Horev, Carmesin & Fröhlich 2018; Joó 2021)
- *theorem, close match* — Duality between hindrances and Bowler–Carmesin waves together with equivalences to the wave and Hall conditions. (57 declarations; Aharoni & Ziv 1998; Aigner-Horev, Carmesin & Fröhlich 2018; Bowler & Carmesin 2015; Joó 2021)

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Aharoni & Ziv 1998](https://doi.org/10.1112/s0024610798006723), *The Intersection of Two Infinite Matroids*; [Aigner-Horev, Carmesin & Fröhlich 2018](https://doi.org/10.1016/j.disc.2018.02.018), *On the intersection of infinite matroids*; [Joó 2021](https://doi.org/10.1016/j.aim.2021.107608), *Proof of Nash-Williams' intersection conjecture for countable matroids*; [Bowler & Carmesin 2015](https://doi.org/10.1007/s00493-014-2953-2), *Matroid intersection, base packing and base covering for infinite matroids*


### Bowler–Carmesin Packing–Covering Duality and Partition-Matroid Intersection

`PaperLib.Combinatorics.InfiniteMatroid.PackingCovering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/InfiniteMatroid/PackingCovering.lean) · 46 public theorems · 3 definitions · 827 lines

This module formalizes the Bowler–Carmesin packing–covering property for arbitrary (possibly infinite) families of matroids on a common ground set and establishes its equivalence with the matroid intersection property between a direct-sum matroid and a fiber partition matroid on the product ground carrier `α × ι`:

1. **Packing–covering property (`Matroid.HasPackingCovering`)**: a nonempty indexed family `M : ι → Matroid α` on a common ground set `E` satisfies the packing–covering property if `E` splits into disjoint sets `Ep` and `Ec` such that the restrictions `M i ↾ Ep` admit pairwise disjoint bases `B i` (`packing` on `Ep`) while the contractions `M i ／ Ep` admit independent sets `I i` covering `Ec` (`covering` on `Ec`). Shrinking a cover produces an equivalent pairwise-disjoint cover characterization (`Matroid.hasPackingCovering_iff_pairwise_disjoint`).
2. **Product direct sum and fiber partition matroids (`Matroid.indexedSum`, `Matroid.fiberPartition`)**: on `α × ι`, `indexedSum M` is the direct sum of `M i` along fibers `α × {i}`, and `fiberPartition E ι` is the rank-`1`-per-element partition matroid on `E ×ˢ Set.univ` whose circuits are pairs `{(e, i), (e, j)}` (`i ≠ j`) of size `2`. Both preserve finitariness (`Matroid.instFinitaryIndexedSum`, `Matroid.instFinitaryFiberPartition`).
3. **Equivalence with matroid intersection and conjecture corollaries**: for any nonempty family on a common ground set `E`, `HasPackingCovering M E` holds if and only if `indexedSum M` and `fiberPartition E ι` satisfy `HasIntersectionProperty`. Specializing to the two-matroid family `fun b : Bool ↦ cond b M N✶` recovers `M.HasIntersectionProperty N`, yielding the global equivalence with `Matroid.NashWilliamsIntersectionConjectureFor`, conditional finitary and countable-finitary packing–covering implications, unconditional finite packing–covering theorems, and `[Nontrivial α]` witnesses.

**Main declarations**

- `Matroid.HasPackingCovering`, `Matroid.hasPackingCovering_def`, `Matroid.hasPackingCovering_iff_pairwise_disjoint`, `Matroid.hasPackingCovering_comp_equiv_iff`: the Bowler–Carmesin packing–covering predicate, its disjoint-cover characterization, and index equivalence invariance.
- `Matroid.indexedSum`, `Matroid.indexedSum_ground`, `Matroid.indexedSum_indep_iff`, `Matroid.indexedSum_isBase_iff`, `Matroid.indexedSum_isBasis_iff`, `Matroid.mem_indexedSum_closure_iff`, `Matroid.instFinitaryIndexedSum`: direct-sum matroid on `α × ι` and its finitariness instance.
- `Matroid.fiberPartition`, `Matroid.fiberPartition_ground`, `Matroid.fiberPartition_indep_iff`, `Matroid.fiberPartition_isBase_iff`, `Matroid.fiberPartition_isCircuit_iff`, `Matroid.mem_fiberPartition_closure_iff`, `Matroid.instFinitaryFiberPartition`: fiber partition matroid on `E ×ˢ Set.univ`, circuit characterization, and finitariness instance.
- `Matroid.hasPackingCovering_iff_hasIntersectionProperty`: equivalence between packing–covering of `M` on `E` and `(indexedSum M).HasIntersectionProperty (fiberPartition E ι)`.
- `Matroid.HasPackingCovering.hasIntersectionProperty_of_dual`, `Matroid.HasIntersectionProperty.hasPackingCovering_dual`, `Matroid.hasPackingCovering_cond_dual_iff`: two-matroid equivalence via `(M, N✶)`.
- `Matroid.forall_nashWilliamsIntersectionConjectureFor_iff_packingCovering`, `Matroid.NashWilliamsFinitaryIntersectionConjectureFor.hasPackingCovering`, `Matroid.HasPackingCovering.of_finite`, `Matroid.hasPackingCovering_of_finite`: open-conjecture equivalences, conditional finitary corollaries, and unconditional finite theorems.

**Literature-linked results**

- *theorem, exact match* — Bowler–Carmesin equivalence between packing–covering duality and infinite matroid intersection on α × ι. (46 declarations; Bowler & Carmesin 2015; Joó 2021)

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Bowler & Carmesin 2015](https://doi.org/10.1007/s00493-014-2953-2), *Matroid intersection, base packing and base covering for infinite matroids*; [Bruhn, Diestel, Kriesell et al. 2013](https://doi.org/10.1016/j.aim.2013.01.011), *Axioms for infinite matroids*; [Joó 2021](https://doi.org/10.1016/j.aim.2021.107608), *Proof of Nash-Williams' intersection conjecture for countable matroids*


### Aharoni Waves and Wave Conditions for Infinite Matroids

`PaperLib.Combinatorics.InfiniteMatroid.Wave` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/InfiniteMatroid/Wave.lean) · 97 public theorems · 6 definitions · 856 lines

This module develops contraction onto a set (`Matroid.contractTo`) and Aharoni's wave machinery (`Matroid.IsWave`, `Matroid.IsTrivialWave`, `Matroid.maxWave`, `Matroid.HasWaveCondition`, and `Matroid.HasStrongWaveCondition`) for arbitrary (possibly infinite) matroids on a type `α`.

**Main declarations**

- `Matroid.contractTo`: contraction `M.contractTo X := M ／ (M.E \ X)` of `M` onto `X`, with ground set `M.E ∩ X`, dual `(M.contractTo X)✶ = M✶ ↾ (M.E ∩ X)`, iterated contraction identities, and minor base-gluing theorems (`Matroid.IsBase.union_of_restrict_isBase_contract`, `Matroid.IsBase.union_of_contractTo_isBase_delete`).
- `Matroid.IsWave`, `Matroid.IsTrivialWave`: `(M, N)`-waves and loop-supported trivial waves.
- `Matroid.IsWave.iUnion`, `Matroid.IsWave.sUnion`, `Matroid.IsWave.union`: closure of `(M, N)`-waves under arbitrary and binary unions.
- `Matroid.maxWave`: the `⊆`-maximum `(M, N)`-wave `⋃₀ {W | M.IsWave N W}`, with `Matroid.IsWave.union_of_contract_delete` and `Matroid.maxWave_contract_maxWave_delete_eq_empty`.
- `Matroid.HasWaveCondition`, `Matroid.HasStrongWaveCondition`: Aharoni's wave condition and strong wave condition, with `Matroid.hasWaveCondition_iff_maxWave`, `Matroid.HasWaveCondition.subset_closure_diff_of_loops`, `Matroid.HasWaveCondition.isBase_contractTo_of_delete_loops`, and `Matroid.hasWaveCondition_dual_iff`.

**Literature-linked results**

- *theorem, close match* — Flatness and existence of maximum waves, strong wave contraction stability, and minor monotonicity. (97 declarations; Bowler & Carmesin 2015; Aharoni & Ziv 1998; Aigner-Horev, Carmesin & Fröhlich 2018)

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Bowler & Carmesin 2015](https://doi.org/10.1007/s00493-014-2953-2), *Matroid intersection, base packing and base covering for infinite matroids*; [Aharoni & Ziv 1998](https://doi.org/10.1112/s0024610798006723), *The Intersection of Two Infinite Matroids*; [Bruhn, Diestel, Kriesell et al. 2013](https://doi.org/10.1016/j.aim.2013.01.011), *Axioms for infinite matroids*; [Aigner-Horev, Carmesin & Fröhlich 2018](https://doi.org/10.1016/j.disc.2018.02.018), *On the intersection of infinite matroids*


### Wave-Condition Reductions and Mixed Infinite Matroid Intersection

`PaperLib.Combinatorics.InfiniteMatroid.WaveReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/InfiniteMatroid/WaveReduction.lean) · 20 public theorems · 0 definitions · 707 lines

This module establishes the wave-condition and finite-corank reductions for infinite matroid intersection together with the unconditional intersection property for mixed nearly finitary and nearly cofinitary matroids on arbitrary ground sets:

1. **Single-edge contraction wave lemma**: under the strong wave condition `M.HasStrongWaveCondition N`, whenever `W ⊆ M.E \ {e}` is a wave of `(M ／ {e}, N ／ {e})` witnessed by a base `B` of `(M ／ {e}) ↾ W` independent in `(N ／ {e}).contractTo W`, the set `B` is already a base of `(N ／ {e}).contractTo W = N.contractTo W`.
2. **Minor-closed wave reductions**: when `(M, N)` satisfies `M.HasIntersectionProperty N`, Aharoni's wave condition `M.HasWaveCondition N` is necessary and sufficient for `N` to admit an `M`-independent base; conversely, across contraction-closed and deletion-closed matroid classes, existence of `M`-independent `N`-bases under `HasWaveCondition` implies `HasIntersectionProperty` via the quotient minor pair `(M ／ M.maxWave N, N ＼ M.maxWave N)`.
3. **Nearly (co)finitary reduction**: if each of `M₀, M₁` is nearly finitary or nearly cofinitary and their respective finitarizations or cofinitarizations `M₀', M₁'` satisfy `M₀'.HasIntersectionProperty M₁'`, finite trimming and finite-corank descent along augmenting paths yield `M₀.HasIntersectionProperty M₁`.
4. **Mixed intersection on arbitrary ground sets**: using Tychonoff compactness of `α → Bool` for finite-circuit independence in `M` and finite-cocircuit closure constraints in `N`, together with Zorn's lemma and augmenting-path optimality, every finitary matroid `M` and cofinitary matroid `N` on a common ground set `M.E = N.E` satisfy `M.HasIntersectionProperty N`, extending by the nearly (co)finitary reduction to all nearly finitary / nearly cofinitary pairs regardless of ground-set cardinality.

**Main declarations**

- `Matroid.HasStrongWaveCondition.isBase_contractTo_of_contract_singleton`, `Matroid.HasStrongWaveCondition.isBase_contract_singleton_contractTo`, `Matroid.HasStrongWaveCondition.exists_isBase_of_isWave_contract_singleton`: single-edge contraction wave lemma under `HasStrongWaveCondition`.
- `Matroid.HasIntersectionProperty.exists_isBase_indep_of_hasWaveCondition`, `Matroid.HasIntersectionProperty.exists_isBase_indep_iff_hasWaveCondition`, `Matroid.HasIntersectionProperty.of_exists_isBase_indep_contract_maxWave_delete`, `Matroid.forall_hasIntersectionProperty_iff_forall_exists_isBase_indep`: minor-closed equivalence between `HasIntersectionProperty` and `M`-independent `N`-bases under `HasWaveCondition`.
- `Matroid.HasIntersectionProperty.of_nearly`, `Matroid.HasIntersectionProperty.of_finitarize`, `Matroid.HasIntersectionProperty.of_finitarize_cofinitarize`, `Matroid.HasIntersectionProperty.of_cofinitarize_finitarize`, `Matroid.HasIntersectionProperty.of_cofinitarize`: reduction of `HasIntersectionProperty` from finitarizations and cofinitarizations to nearly finitary and nearly cofinitary matroids.
- `Matroid.notMem_closure_iff_exists_isCocircuit`, `Matroid.mem_closure_iff_forall_isCocircuit`, `Matroid.HasIntersectionProperty.of_finitary_cofinitary`, `Matroid.HasIntersectionProperty.of_cofinitary_finitary`, `Matroid.HasIntersectionProperty.of_nearlyFinitary_nearlyCofinitary`, `Matroid.HasIntersectionProperty.of_nearlyCofinitary_nearlyFinitary`, `Matroid.exists_isBase_indep_iff_hasWaveCondition_of_nearlyFinitary_nearlyCofinitary`, `Matroid.exists_isBase_indep_iff_hasWaveCondition_of_nearlyCofinitary_nearlyFinitary`: unconditional mixed intersection property and independent-base wave equivalences on arbitrary ground sets.

**Literature-linked results**

- *theorem, close match* — Single-edge contraction wave lemma, wave-condition reduction of intersection, and unconditional intersection of nearly finitary and nearly cofinitary pairs. (20 declarations; Bowler & Carmesin 2015; Erde, Gollin, Joó et al. 2021; Aigner-Horev, Carmesin & Fröhlich 2018; Joó 2021)

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Bowler & Carmesin 2015](https://doi.org/10.1007/s00493-014-2953-2), *Matroid intersection, base packing and base covering for infinite matroids*; [Erde, Gollin, Joó et al. 2021](https://doi.org/10.1007/s00493-020-4422-4), *Base Partition for Mixed Families of Finitary and Cofinitary Matroids*; [Aigner-Horev, Carmesin & Fröhlich 2018](https://doi.org/10.1016/j.disc.2018.02.018), *On the intersection of infinite matroids*; [Joó 2021](https://doi.org/10.1016/j.aim.2021.107608), *Proof of Nash-Williams' intersection conjecture for countable matroids*


