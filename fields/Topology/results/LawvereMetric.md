# Lawvere Metric

Area `PaperLib.Topology.LawvereMetric` of DeepMind's PaperLib: 4 modules, 431 public theorems, 52 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Completeness` | 114 | Completeness, Cocompleteness, Tensors, and Cotensors of Lawvere Metric Spaces |
| `Defs` | 194 | Lawvere Metric Spaces, Weights, Yoneda Lemma, and Function Pairing |
| `Ideal` | 69 | Forward Cauchy Nets, `[0, ∞]`-Ideals, and `[0, ∞]`-Filters in Lawvere Metric Spaces |
| `Scott` | 54 | `[0, ∞]`-Scott Continuity, Open `[0, ∞]`-Filters, and Smyth Completeness |

### Completeness, Cocompleteness, Tensors, and Cotensors of Lawvere Metric Spaces

`PaperLib.Topology.LawvereMetric.Completeness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/LawvereMetric/Completeness.lean) · 114 public theorems · 8 definitions · 1,006 lines

This module develops the theory of weighted colimits, weighted limits, tensors, cotensors, cocompleteness, and completeness for Lawvere metric spaces (categories enriched over $([0, \infty], \ge, +, 0)$), following Lawvere (1973) and Stubbe (2005, 2006).

**Main declarations**

- **Colimits, limits, and Yoneda adjunction**: `LawvereMetric.IsColimit`, `LawvereMetric.IsLimit`, `LawvereMetric.IsCocomplete`, `LawvereMetric.IsComplete`, `LawvereMetric.IsColimit.specializationLE_of_isColimit`, `LawvereMetric.IsColimit.eq_of_isColimit`, `LawvereMetric.IsLimit.specializationLE_of_isLimit`, `LawvereMetric.IsLimit.eq_of_isLimit`, `LawvereMetric.isCocomplete_iff_exists_leftAdjoint`.
- **Tensors and cotensors**: `LawvereMetric.IsTensor`, `LawvereMetric.IsTensored`, `LawvereMetric.IsCotensor`, `LawvereMetric.IsCotensored`, `LawvereMetric.isColimit_const_add_yonedaMap_iff`, `LawvereMetric.IsColimit.isTensor`, `LawvereMetric.IsCocomplete.isTensored`, `LawvereMetric.IsComplete.isCotensored`.
- **Stubbe's characterization and completeness equivalence**: `LawvereMetric.isCocomplete_iff_isTensored_and_join`, `LawvereMetric.isComplete_iff_isCotensored_and_meet`, `LawvereMetric.isCocomplete_iff_isComplete`, `LawvereMetric.isCocomplete_lawvereOp_iff`, `LawvereMetric.isComplete_lawvereOp_iff`.
- **Canonical complete spaces and closed subfamilies**: `LawvereMetric.isCocomplete_rhoDist`, `LawvereMetric.isComplete_rhoDist`, `LawvereMetric.isCocomplete_subtype_rhoDist_of_iInf`, `LawvereMetric.isComplete_subtype_rhoDist_of_iSup`, `LawvereMetric.isCocomplete_lawvereLeft`, `LawvereMetric.isComplete_lawvereLeft`, `LawvereMetric.isCocomplete_lawvereRight`, `LawvereMetric.isComplete_lawvereRight`.
- **Non-expansiveness via tensors and cotensors**: `LawvereMetric.isNonExpansive_iff_monotone_and_tensor`, `LawvereMetric.isNonExpansive_iff_monotone_and_cotensor`.
- **Non-vacuity and separation witnesses**: `LawvereMetric.nontrivial_separated_isCocomplete_rhoDist_bool`, `LawvereMetric.nontrivial_separated_isCocomplete_lawvereLeft`, `LawvereMetric.not_isTensored_discrete_bool`, `LawvereMetric.not_isCocomplete_discrete_bool`, `LawvereMetric.exists_nontrivial_separated_isTensored_not_isCocomplete`.

**Literature-linked results**

- *theorem, exact match* — Completeness/cocompleteness of the canonical [0, ∞] Lawvere metric and characterization of non-expansive maps via monotonicity and tensor/cotensor lax preservation. (4 declarations; Stubbe 2004; Stubbe 2005; Lawvere 1973)

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Lawvere 1973](https://doi.org/10.1007/bf02924844), *Metric spaces, generalized logic, and closed categories*; [Stubbe 2004](https://doi.org/10.48550/arxiv.math/0411366), *Categorical structures enriched in a quantaloid: tensored and cotensored categories*; [Stubbe 2005](https://doi.org/10.70930/tac/3d34lf7w), *Categorical structures enriched in a quantaloid: categories, distributors and functors*


### Lawvere Metric Spaces, Weights, Yoneda Lemma, and Function Pairing

`PaperLib.Topology.LawvereMetric.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/LawvereMetric/Defs.lean) · 194 public theorems · 24 definitions · 1,088 lines

This module develops foundational definitions and basic calculus for Lawvere metric spaces (categories enriched over $([0, \infty], \ge, +, 0)$), following Lawvere (1973), Borceux (1994), and Stubbe (2005). A Lawvere metric on a type `X` is a function `d : X → X → ℝ≥0∞` satisfying `d x x = 0` and the triangle inequality `d x z ≤ d x y + d y z`, with no symmetry, separation, or finiteness assumptions required.

**Main declarations**

- **Lawvere metric spaces and morphisms**: `LawvereMetric.IsLawvereMetric`, `LawvereMetric.lawvereOp`, `LawvereMetric.IsSymmetric`, `LawvereMetric.IsSeparated`, `LawvereMetric.IsFinitary`, `LawvereMetric.IsNonExpansive`, `LawvereMetric.IsIsometry`, `LawvereMetric.specializationLE`, `LawvereMetric.specializationPreorder`, `LawvereMetric.specializationPartialOrder`, `LawvereMetric.isSeparated_iff_antisymm`.
- **Canonical spaces and function indicators**: `LawvereMetric.lawvereLeft`, `LawvereMetric.lawvereRight`, `LawvereMetric.rhoDist`, `LawvereMetric.constAt`, `LawvereMetric.isLawvereMetric_lawvereLeft`, `LawvereMetric.isSeparated_lawvereLeft`, `LawvereMetric.isLawvereMetric_lawvereRight`, `LawvereMetric.isSeparated_lawvereRight`, `LawvereMetric.isLawvereMetric_rhoDist`, `LawvereMetric.isSeparated_rhoDist`, `LawvereMetric.rhoDist_unique`.
- **Adjunctions, weights, and coweights**: `LawvereMetric.IsLeftAdjoint`, `LawvereMetric.IsWeight`, `LawvereMetric.IsCoweight`, `LawvereMetric.isWeight_iff_isNonExpansive`, `LawvereMetric.isCoweight_iff_isNonExpansive`, closure of weights and coweights under constants, translation (`+ r`, `- r`), `⨆`, `⨅`, `sSup`, `sInf`, `min`, `max`, complements `b - φ`, and representable weights `d (-, x)` and coweights `d (x, -)`.
- **Yoneda lemma and weight push/pull adjunction**: `LawvereMetric.yoneda_lemma`, `LawvereMetric.yoneda_lemma_coweight`, `LawvereMetric.yonedaMap`, `LawvereMetric.isIsometry_yonedaMap`, `LawvereMetric.yonedaEmbedding`, `LawvereMetric.isIsometry_yonedaEmbedding`, `LawvereMetric.pushWeight`, `LawvereMetric.pullWeight`, `LawvereMetric.rhoDist_pushWeight_eq`, `LawvereMetric.pushWeight_isLeftAdjoint_pullWeight`.
- **Function pairing and subtraction-vs-tensor duality**: `LawvereMetric.fork`, `LawvereMetric.fork_eq_iSup_min_const`, `LawvereMetric.rhoDist_sub_eq_sub_fork`, `LawvereMetric.fork_eq_sub_rhoDist`, `LawvereMetric.IsInhabitedWeight`, `LawvereMetric.isInhabitedWeight_iff_iInf_eq_zero`, `LawvereMetric.IsVacuousWeight`, `LawvereMetric.isVacuousWeight_iff_eq_top`.
- **Non-vacuity and separation witnesses**: `LawvereMetric.not_isSymmetric_lawvereLeft`, `LawvereMetric.not_isFinitary_lawvereLeft`, `LawvereMetric.not_isSeparated_const_zero_bool`.

**Literature-linked results**

- *theorem, close match* — Non-symmetry of the canonical truncated-subtraction Lawvere metrics on [0, ∞] and basic structural witnesses. (3 declarations; Lawvere 1973; Stubbe 2005)

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Lawvere 1973](https://doi.org/10.1007/bf02924844), *Metric spaces, generalized logic, and closed categories*; [Stubbe 2005](https://doi.org/10.70930/tac/3d34lf7w), *Categorical structures enriched in a quantaloid: categories, distributors and functors*


### Forward Cauchy Nets, `[0, ∞]`-Ideals, and `[0, ∞]`-Filters in Lawvere Metric Spaces

`PaperLib.Topology.LawvereMetric.Ideal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/LawvereMetric/Ideal.lean) · 69 public theorems · 12 definitions · 975 lines

This module develops forward and backward Cauchy nets, net weight limits, `[0, ∞]`-ideals, irreducible weights, flat weights, and `[0, ∞]`-filters on Lawvere metric spaces, establishing the three-way equivalence between `[0, ∞]`-ideals, inhabited irreducible weights, and inhabited flat weights, together with its dual for `[0, ∞]`-filters, order-ideal weights, and pushforward preservation along non-expansive maps.

**Main declarations**

- **Forward Cauchy nets and net weight limits**: `LawvereMetric.IsForwardCauchy`, `LawvereMetric.isForwardCauchy_iff_forall_pos`, `LawvereMetric.isForwardCauchy_iff_forall_pos_lt`, `LawvereMetric.netWeightLimit`, `LawvereMetric.isWeight_netWeightLimit`, `LawvereMetric.isInhabitedWeight_netWeightLimit_of_isForwardCauchy`, `LawvereMetric.fork_netWeightLimit_coweight`.
- **`[0, ∞]`-ideals, irreducibility, and flatness**: `LawvereMetric.IsWeightIdeal`, `LawvereMetric.IsIrreducibleWeight`, `LawvereMetric.IsFlatWeight`, `LawvereMetric.exists_small_and_near_of_isIrreducibleWeight`, `LawvereMetric.isWeightIdeal_of_isForwardCauchy`, `LawvereMetric.isWeightIdeal_tfae`.
- **Backward Cauchy nets and `[0, ∞]`-filters**: `LawvereMetric.IsBackwardCauchy`, `LawvereMetric.netCoweightLimit`, `LawvereMetric.IsWeightFilter`, `LawvereMetric.IsIrreducibleCoweight`, `LawvereMetric.IsFlatCoweight`, `LawvereMetric.isWeightFilter_of_isBackwardCauchy`, `LawvereMetric.isWeightFilter_tfae`.
- **Ideal and filter calculus**: `LawvereMetric.isWeightIdeal_yonedaMap`, `LawvereMetric.isWeightFilter_dist_left`, `LawvereMetric.idealWeight`, `LawvereMetric.isWeightIdeal_idealWeight`, `LawvereMetric.fork_pushWeight_coweight`, `LawvereMetric.IsWeightIdeal.pushWeight`.
- **Non-vacuity and separation witnesses**: `LawvereMetric.isWeightIdeal_const_zero_natLe`, `LawvereMetric.not_isIrreducibleWeight_const_zero_boolDiscrete`.

**Literature-linked results**

- *theorem, exact match* — Three-way equivalence between [0, ∞]-filters, inhabited irreducible coweights, and inhabited flat coweights, plus representable ideals and forward-push preservation. (4 declarations; Bonsangue, van Breugel & Rutten 1998; Goubault-Larrecq 2013)

**Sources**: [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra*; [Bonsangue, van Breugel & Rutten 1998](https://doi.org/10.1016/s0304-3975(97)00042-x), *Generalized metric spaces: Completion, topology, and powerdomains via the Yoneda embedding*; [Stubbe 2005](https://doi.org/10.70930/tac/3d34lf7w), *Categorical structures enriched in a quantaloid: categories, distributors and functors*


### `[0, ∞]`-Scott Continuity, Open `[0, ∞]`-Filters, and Smyth Completeness

`PaperLib.Topology.LawvereMetric.Scott` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/LawvereMetric/Scott.lean) · 54 public theorems · 8 definitions · 993 lines

This module develops zero-sets of `[0, ∞]`-ideals, the tensor/join characterization of `[0, ∞]`-ideals and cotensor/meet characterization of `[0, ∞]`-filters on cocomplete/complete Lawvere metric spaces, Yoneda limits, `[0, ∞]`-Scott continuity and its order-theoretic equivalence on cocomplete spaces, open `[0, ∞]`-filters, precompactness, and Smyth completeness, following Vickers (2005), Antoniuk–Waszkiewicz (2011), Goubault-Larrecq (2013), and Lai–Zhang (2020).

**Main declarations**

- **Zero-sets of `[0, ∞]`-ideals and colimits as joins**: `LawvereMetric.weightZeroSet`, `LawvereMetric.isLowerSet_weightZeroSet`, `LawvereMetric.weightZeroSet_nonempty_of_isWeightIdeal`, `LawvereMetric.directedOn_weightZeroSet`, `LawvereMetric.idealWeight_weightZeroSet_eq`, `LawvereMetric.isColimit_iff_isLUB_weightZeroSet`.
- **Tensor/join and cotensor/meet characterizations**: `LawvereMetric.IsWeightIdeal.tensor_eq_sub`, `LawvereMetric.IsWeightIdeal.sup_eq_max`, `LawvereMetric.isWeightIdeal_iff_tensor_and_sup`, `LawvereMetric.isWeightIdeal_iff_tensor_and_sup_of`, `LawvereMetric.IsWeightFilter.cotensor_eq_sub`, `LawvereMetric.IsWeightFilter.inf_eq_max`, `LawvereMetric.isWeightFilter_iff_cotensor_and_inf`, `LawvereMetric.isWeightFilter_iff_cotensor_and_inf_of`.
- **Yoneda limits and `[0, ∞]`-Scott continuity**: `LawvereMetric.IsYonedaLimit`, `LawvereMetric.isYonedaLimit_iff_isColimit`, `LawvereMetric.IsLawvereScottContinuous`, `LawvereMetric.isLawvereScottContinuous_id`, `LawvereMetric.IsLawvereScottContinuous.comp`, `LawvereMetric.IsLawvereScottContinuous.isYonedaLimit_comp`, `LawvereMetric.isLawvereScottContinuous_iff_isYonedaLimit`, `LawvereMetric.isLawvereScottContinuous_iff_scottContinuous`, `LawvereMetric.IsLawvereLimitPreserving`, `LawvereMetric.isLawvereLimitPreserving_iff_lawvereOp`, `LawvereMetric.isLawvereLimitPreserving_iff_scottContinuous_op`, `LawvereMetric.isLawvereLimitPreserving_lawvereLeft_iff`.
- **Open `[0, ∞]`-filters, precompactness, and Smyth completeness**: `LawvereMetric.IsOpenWeightFilter`, `LawvereMetric.isOpenWeightFilter_iff_scottContinuous`, `LawvereMetric.isOpenWeightFilter_iff_forall_directed_isLUB`, `LawvereMetric.IsPrecompact`, `LawvereMetric.isPrecompact_of_finite`, `LawvereMetric.IsPrecompactSubset`, `LawvereMetric.isPrecompactSubset_iff`, `LawvereMetric.IsSmythComplete`, `LawvereMetric.isSmythComplete_iff_forall_isWeightIdeal_yonedaMap`, `LawvereMetric.IsSmythComplete.symmetrized_limit_of_isForwardCauchy`.
- **Non-vacuity and separation witnesses**: `LawvereMetric.isOpenWeightFilter_const_zero_lawvereLeft`, `LawvereMetric.exists_isWeightFilter_not_isOpenWeightFilter_rhoDist_nat`, `LawvereMetric.isSmythComplete_discrete_bool`, `LawvereMetric.not_isSmythComplete_unitIntervalRat`.

**Literature-linked results**

- *theorem, exact match* — Scott-continuity characterization of open weight filters and characterization of Smyth completeness via representability of all weight ideals / convergence of forward Cauchy nets in the symmetrized metric. (4 declarations; Smyth 1988; Bonsangue, van Breugel & Rutten 1998; Goubault-Larrecq 2013)

**Sources**: [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A compendium of continuous lattices*; [Smyth 1988](https://doi.org/10.1007/3-540-19020-1_12), *Quasi-uniformities: Reconciling domains with metric spaces*; [Bonsangue, van Breugel & Rutten 1998](https://doi.org/10.1016/s0304-3975(97)00042-x), *Generalized metric spaces: Completion, topology, and powerdomains via the Yoneda embedding*


