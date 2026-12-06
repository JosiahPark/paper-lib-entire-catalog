# Fractional Coloring

Area `PaperLib.Combinatorics.FractionalColoring` of DeepMind's PaperLib: 9 modules, 399 public theorems, 52 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 86 | Fractional and Integral Vertex Colorings of Finite Simple Graphs |
| `Duality` | 42 | Linear-Programming Duality, Rationality, and Fractional Vertex-Criticality |
| `Geometric` | 81 | Geometric Fractional Colorings, Distance Compatibility, and Additive Coset Structure |
| `HallRatio` | 64 | Weighted Independence Number, the Hall Ratio, and Subgraph Degree Weights |
| `Lebesgue` | 28 | Lebesgue-Measurable Fractional Colorings of Finite Simple Graphs |
| `LocalDemand` | 45 | Independent-Set Distributions, Local Demand Colorings, and Peeling Bounds |
| `MultiColoring` | 34 | `(a, b)`-Multicolorings and Weighted Independent-Set Duality |
| `TriangleFree` | 10 | Independence, Chromatic, and Fractional Chromatic Bounds for Triangle-Free Graphs |
| `VertexTransitive` | 9 | Fractional Chromatic Number and Greedy Coloring Bounds on Vertex-Transitive Graphs |

### Fractional and Integral Vertex Colorings of Finite Simple Graphs

`PaperLib.Combinatorics.FractionalColoring.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FractionalColoring/Basic.lean) · 86 public theorems · 14 definitions · 894 lines

Reusable Layer-3 foundations for fractional and integral vertex colorings of finite simple graphs on canonical Mathlib `SimpleGraph` carriers (`SimpleGraph.IsIndepSet` and `SimpleGraph.Coloring`).

**Main declarations**

- **Independent sets and weights**: `SimpleGraph.indepSets`, `SimpleGraph.vertexWeight`, `SimpleGraph.totalWeight`, `SimpleGraph.subsetContainerWeight`, `SimpleGraph.activeIndepSets`, with `_def`, `@[simp]` membership, nonnegativity, congruence, and antitonicity APIs.
- **Fractional and integral colorings**: `SimpleGraph.IsFractionalColoring`, `SimpleGraph.IsSupportedOnIndepSets`, `SimpleGraph.fractionalChromaticNumber`, `SimpleGraph.IsIntegralColoring`, and cardinality characterizations of `totalWeight`, `vertexWeight`, and `subsetContainerWeight` for integral colorings.
- **Singleton coloring and universal bounds**: `SimpleGraph.singletonWeight`, `SimpleGraph.fractionalChromaticNumber_nonneg`, `SimpleGraph.le_fractionalChromaticNumber_of_forall`, `SimpleGraph.fractionalChromaticNumber_le_totalWeight`, `SimpleGraph.fractionalChromaticNumber_le_card`, `SimpleGraph.fractionalChromaticNumber_bot_of_nonempty`, `SimpleGraph.fractionalChromaticNumber_top`.
- **Bridge with `SimpleGraph.Coloring`**: `SimpleGraph.Coloring.colorClassFinset`, `SimpleGraph.Coloring.integralWeight`, `SimpleGraph.Coloring.vertexWeight_integralWeight`, `SimpleGraph.Coloring.isIntegralColoring_integralWeight`, `SimpleGraph.Coloring.subsetContainerWeight_integralWeight_of_nonempty`, `SimpleGraph.Coloring.subsetContainerWeight_integralWeight_pair`, `SimpleGraph.Coloring.totalWeight_integralWeight_eq_ncard`, `SimpleGraph.Coloring.totalWeight_integralWeight_le`, `SimpleGraph.Coloring.totalWeight_integralWeight_eq_card`, `SimpleGraph.Coloring.fractionalChromaticNumber_le`; and conversely `SimpleGraph.IsIntegralColoring.existsUnique_activeIndepSet`, `SimpleGraph.IsIntegralColoring.toColoring`, `SimpleGraph.IsIntegralColoring.toColoring_mem`, `SimpleGraph.IsIntegralColoring.toColoring_eq_iff`, `SimpleGraph.IsIntegralColoring.subsetContainerWeight_of_nonempty`, `SimpleGraph.IsIntegralColoring.subsetContainerWeight_pair`, `SimpleGraph.IsIntegralColoring.inducedColoring`, `SimpleGraph.IsIntegralColoring.inducedColoring_eq_iff`, `SimpleGraph.IsIntegralColoring.subsetContainerWeight_pair_inducedColoring`.
- **Nontrivial witnesses**: `SimpleGraph.fractionalChromaticNumber_top_fin_two`, `SimpleGraph.fractionalChromaticNumber_bot_fin_two`, `SimpleGraph.exists_isIntegralColoring_one_lt_vertexWeight_bot_fin_two`, and positive/negative witnesses for `SimpleGraph.IsFractionalColoring`, `SimpleGraph.IsIntegralColoring`, and `SimpleGraph.IsSupportedOnIndepSets`.

**Literature-linked results**

- *theorem, exact match* — Proves nonnegativity, attainment, subgraph/homomorphism monotonicity, bijection between {0, 1} unit-weight fractional colorings and proper colorings, and χ_f(G) ≤ χ(G). (86 declarations; Lovász 1975; Stahl 1976)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Berge 1989](https://doi.org/10.1016/s0924-6509(08)x7007-2), *Hypergraphs - Combinatorics of Finite Sets*; [Lovász 1975](https://doi.org/10.1016/0012-365x(75)90058-8), *On the ratio of optimal integral and fractional covers*; [Stahl 1976](https://doi.org/10.1016/0095-8956(76)90010-1), *n-Tuple colorings and associated graphs*


### Linear-Programming Duality, Rationality, and Fractional Vertex-Criticality

`PaperLib.Combinatorics.FractionalColoring.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FractionalColoring/Duality.lean) · 42 public theorems · 7 definitions · 1,000 lines

This module develops linear-programming duality for fractional vertex colorings of finite simple graphs, rationality and reduced-denominator divisibility via extreme-point bases of the fractional clique polytope, functorial monotonicity under graph morphisms, and structural properties of fractionally vertex-critical graphs.

**Main declarations**

- **Fractional cliques and weak/strong LP duality**: `SimpleGraph.IsFractionalClique`, `SimpleGraph.fractionalCliqueNumber`, `SimpleGraph.IsFractionalClique.sum_le_totalWeight`, `SimpleGraph.fractionalCliqueNumber_le_fractionalChromaticNumber`, `SimpleGraph.fractionalCliqueNumber_eq_fractionalChromaticNumber`, `SimpleGraph.exists_isFractionalClique_eq_fractionalChromaticNumber`, `SimpleGraph.exists_isFractionalColoring_eq_fractionalChromaticNumber`, `SimpleGraph.IsFractionalColoring.complementary_slackness`, and `SimpleGraph.IsFractionalColoring.totalWeight_eq_sum_iff`.
- **Rationality, reduced denominator, and optimal independent-set basis**: `SimpleGraph.fractionalChromaticNumber_mem_range_ratCast`, `SimpleGraph.fractionalChromaticNumberRat`, `SimpleGraph.fractionalChromaticNumberDen`, `SimpleGraph.exists_indepSet_matrix_det_dvd_den`, and `SimpleGraph.exists_indepSet_matrix_den_le_det_natAbs`.
- **Functoriality and fractional vertex-criticality**: `SimpleGraph.Iso.fractionalChromaticNumber_eq`, `SimpleGraph.Iso.fractionalChromaticNumberRat_eq`, `SimpleGraph.Iso.fractionalChromaticNumberDen_eq`, `SimpleGraph.fractionalChromaticNumber_induce_le`, `SimpleGraph.fractionalChromaticNumber_mono`, `SimpleGraph.IsFractionallyVertexCritical`, `SimpleGraph.exists_isFractionallyVertexCritical_induce`, `SimpleGraph.isFractionallyVertexCritical_of_forall_optimal_clique_pos`, `SimpleGraph.IsFractionallyVertexCritical.not_neighborFinset_subset`, and `SimpleGraph.IsFractionallyVertexCritical.nonempty_neighborFinset`.
- **Nontrivial witnesses**: `SimpleGraph.fractionalChromaticNumber_cycleGraph_five`, `SimpleGraph.fractionalChromaticNumberDen_cycleGraph_five`, `SimpleGraph.isFractionallyVertexCritical_cycleGraph_five`, `SimpleGraph.fractionalChromaticNumberDen_bot_fin_two`, `SimpleGraph.not_isFractionallyVertexCritical_bot_fin_two`, and `SimpleGraph.exists_isFractionalClique_and_not_bot_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Proves strong LP duality χ_f(G) = ω_f(G), attainment of both optima, rationality and extreme-point denominator bounds for χ_f(G), homomorphism monotonicity, and structural properties of fractionally critical graphs. (42 declarations; Lovász 1975; Stahl 1976)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Lovász 1975](https://doi.org/10.1016/0012-365x(75)90058-8), *On the ratio of optimal integral and fractional covers*; [Stahl 1976](https://doi.org/10.1016/0095-8956(76)90010-1), *n-Tuple colorings and associated graphs*


### Geometric Fractional Colorings, Distance Compatibility, and Additive Coset Structure

`PaperLib.Combinatorics.FractionalColoring.Geometric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FractionalColoring/Geometric.lean) · 81 public theorems · 14 definitions · 975 lines

Reusable Layer-3 metric and algebraic theory for geometric fractional colorings, distance-compatible proper vertex colorings, and their subgroup/coset characterization on seminormed and normed additive commutative groups.

**Main declarations**

- **Isometric finite subsets** (`Metric`): `Metric.IsIsometricSubsets`, `Metric.IsIsometricSubsets.refl`, `Metric.IsIsometricSubsets.symm`, `Metric.IsIsometricSubsets.trans`, `Metric.IsIsometricSubsets.card_eq`, `Metric.IsIsometricSubsets.nonempty_iff`, `Metric.isIsometricSubsets_empty_iff`, `Metric.isIsometricSubsets_singleton`, `Metric.isIsometricSubsets_pair_iff`.
- **Geometric fractional colorings** (`SimpleGraph`): `SimpleGraph.IsGeometricFractionalColoring`, `SimpleGraph.IsIndepGeometricFractionalColoring`, `SimpleGraph.IsIntegralGeometricColoring`, `SimpleGraph.geometricFractionalChromaticNumber`, `SimpleGraph.isGeometricFractionalColoring_singletonWeight`, `SimpleGraph.isIntegralGeometricColoring_singletonWeight`, `SimpleGraph.geometricFractionalChromaticNumber_nonneg`, `SimpleGraph.fractionalChromaticNumber_le_geometricFractionalChromaticNumber`, `SimpleGraph.geometricFractionalChromaticNumber_le_totalWeight`, `SimpleGraph.geometricFractionalChromaticNumber_le_card`, `SimpleGraph.le_geometricFractionalChromaticNumber_of_forall`, `SimpleGraph.isIndepSet_iff_of_isIsometricSubsets`, `SimpleGraph.isGeometricFractionalColoring_iff_isIndepGeometricFractionalColoring`, `SimpleGraph.unitDistGraph_induce_adj_iff`, `SimpleGraph.isGeometricFractionalColoring_unitDistGraph_induce_iff`.
- **Distance compatibility and integral geometric characterization** (`Metric`, `SimpleGraph`): `Metric.IsDistanceCompatible`, `Metric.IsDistanceCompatible.comp_injective`, `Metric.IsDistanceCompatible.comp_equiv`, `Metric.IsDistanceCompatible.of_comp_injective`, `Metric.IsDistanceCompatible.comp_isometry`, `Metric.IsDistanceCompatible.restrict`, `SimpleGraph.Coloring.IsGeometric`, `SimpleGraph.Coloring.IsGeometric.comp_equiv`, `SimpleGraph.Coloring.IsGeometric.comap_isometry`, `SimpleGraph.Coloring.IsGeometric.induce`, `SimpleGraph.Coloring.isGeometricFractionalColoring_integralWeight_iff`, `SimpleGraph.Coloring.isIntegralGeometricColoring_integralWeight_iff`, `SimpleGraph.Coloring.geometricFractionalChromaticNumber_le_of_isGeometric`, `SimpleGraph.IsIntegralColoring.isGeometricFractionalColoring_iff_toColoring`, `SimpleGraph.IsIntegralColoring.isGeometricFractionalColoring_iff_inducedColoring`.
- **Zero-color subgroups, cosets, and quotient unit-distance colorings** (`Metric`, `AddSubgroup`): `Metric.zeroColorSubgroup`, `Metric.mem_zeroColorSubgroup_iff`, `Metric.eq_iff_sub_mem_zeroColorSubgroup`, `Metric.colorPreimage_eq_leftCoset`, `Metric.colorPreimage_eq_leftAddCoset`, `Metric.quotientColorEquivRange`, `Metric.quotientColorEquiv`, `Metric.index_zeroColorSubgroup_eq_ncard_range`, `Metric.index_zeroColorSubgroup_eq_card`, `Metric.finiteIndex_zeroColorSubgroup`, `Metric.index_zeroColorSubgroup_le_card`, `Metric.eq_zeroColorSubgroup_of_le_of_index_eq`, `Metric.colorEquivOfZeroColorSubgroupEq`, `Metric.existsUnique_equiv_of_zeroColorSubgroup_eq`, `Metric.existsUnique_perm_of_zeroColorSubgroup_eq`, `AddSubgroup.IsNormSaturated`, `AddSubgroup.isDistanceCompatible_quotientMk_iff`, `AddSubgroup.zeroColorSubgroup_quotientMk`, `AddSubgroup.unitDistColoring`, `AddSubgroup.isGeometric_unitDistColoring_iff`.
- **Nontrivial witnesses**: positive and negative witnesses on `ℂ` and `ℝ` for `SimpleGraph.geometricFractionalChromaticNumber`, `SimpleGraph.Coloring.IsGeometric`, `SimpleGraph.IsGeometricFractionalColoring`, `Metric.IsDistanceCompatible`, and `AddSubgroup.IsNormSaturated`.

**Literature-linked results**

- *theorem, close match* — Proves χ_f(G) ≤ χ_{gf}(G) ≤ |V|, characterization of distance-compatible colorings on seminormed additive groups via cosets of zeroColorSubgroup, quotient unit-distance coloring criteria, and witnesses on ℝ and ℂ. (81 declarations; Falconer 1981; Shelah & Soifer 2003; Lovász 1975)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Falconer 1981](https://doi.org/10.1016/0097-3165(81)90014-5), *The realization of distances in measurable subsets covering Rn*; [Shelah & Soifer 2003](https://doi.org/10.1016/s0097-3165(03)00102-x), *Axiom of choice and chromatic number of the plane*; [Lovász 1975](https://doi.org/10.1016/0012-365x(75)90058-8), *On the ratio of optimal integral and fractional covers*


### Weighted Independence Number, the Hall Ratio, and Subgraph Degree Weights

`PaperLib.Combinatorics.FractionalColoring.HallRatio` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FractionalColoring/HallRatio.lean) · 64 public theorems · 3 definitions · 1,185 lines

Flags: 1 formalization caveat

Weighted independence numbers of finite simple graphs, the scale-invariant ratio characterization of `χ_f(G)`, the Hall ratio `ρ(G)` with induced-subgraph and `{0, 1}`-weight characterizations, `ω(G) ≤ ρ(G) ≤ χ_f(G) ≤ χ(G)`, the harmonic/logarithmic bound `χ_f(G) ≤ (1 + log |V|) ρ(G)`, disjoint-sum and isolated-vertex invariance, and subgraph degree weights.

**Main declarations**

- **Weighted independence number**: `SimpleGraph.weightedIndepNum`, `SimpleGraph.weightedIndepNum_zero`, `SimpleGraph.weightedIndepNum_one`, `SimpleGraph.weightedIndepNum_const_one`, `SimpleGraph.sum_le_weightedIndepNum`, `SimpleGraph.weightedIndepNum_le_iff`, `SimpleGraph.exists_mem_indepSets_sum_eq_weightedIndepNum`, `SimpleGraph.weightedIndepNum_nonneg`, `SimpleGraph.weightedIndepNum_pos`, `SimpleGraph.weightedIndepNum_smul`, `SimpleGraph.weightedIndepNum_mono_weight`, `SimpleGraph.weightedIndepNum_anti_graph`, `SimpleGraph.Iso.weightedIndepNum_eq`, `SimpleGraph.weightedIndepNum_ite_mem`, `SimpleGraph.weightedIndepNum_sum`.
- **Ratio representation**: `SimpleGraph.div_weightedIndepNum_le_fractionalChromaticNumber`, `SimpleGraph.exists_div_weightedIndepNum_eq_fractionalChromaticNumber`, `SimpleGraph.fractionalChromaticNumber_eq_sSup_div_weightedIndepNum`.
- **Hall ratio, bounds, and disjoint sums**: `SimpleGraph.one_le_indepNum_of_nonempty`, `SimpleGraph.hallRatio`, `SimpleGraph.hallRatio_eq_sSup_induce`, `SimpleGraph.hallRatio_eq_sSup_zero_one_weight`, `SimpleGraph.exists_induce_eq_hallRatio`, `SimpleGraph.exists_subgraph_eq_hallRatio`, `SimpleGraph.div_indepNum_le_hallRatio_of_subgraph`, `SimpleGraph.div_indepNum_induce_le_hallRatio`, `SimpleGraph.hallRatio_of_isEmpty`, `SimpleGraph.hallRatio_nonneg`, `SimpleGraph.one_le_hallRatio`, `SimpleGraph.hallRatio_le_of_forall_subgraph`, `SimpleGraph.hallRatio_le_of_forall_induce`, `SimpleGraph.hallRatio_le_iff_forall_subgraph`, `SimpleGraph.hallRatio_le_iff_forall_induce`, `SimpleGraph.hallRatio_le_card`, `SimpleGraph.hallRatio_bot_of_nonempty`, `SimpleGraph.hallRatio_top`, `SimpleGraph.Iso.hallRatio_eq`, `SimpleGraph.hallRatio_induce_le`, `SimpleGraph.hallRatio_mono`, `SimpleGraph.cliqueNum_le_hallRatio`, `SimpleGraph.hallRatio_le_fractionalChromaticNumber`, `SimpleGraph.fractionalChromaticNumber_le_natCast_of_colorable`, `SimpleGraph.fractionalChromaticNumber_le_chromaticNumber`, `SimpleGraph.fractionalChromaticNumber_le_harmonic_mul_hallRatio`, `SimpleGraph.fractionalChromaticNumber_le_one_add_log_mul_hallRatio`, `SimpleGraph.fractionalChromaticNumber_sum`, `SimpleGraph.fractionalChromaticNumber_sum_bot_of_nonempty`, `SimpleGraph.hallRatio_sum`, `SimpleGraph.hallRatio_sum_bot_of_nonempty`.
- **Subgraph degree weights**: `SimpleGraph.Subgraph.degWeight`, `SimpleGraph.Subgraph.degWeight_nonneg`, `SimpleGraph.Subgraph.degWeight_eq_degree`, `SimpleGraph.Subgraph.degWeight_of_notMem_verts`, `SimpleGraph.Subgraph.sum_degWeight_eq_two_mul_ncard_edgeSet`, `SimpleGraph.Subgraph.sum_degWeight_eq_ncard_touched_edges`, `SimpleGraph.Subgraph.le_weightedIndepNum_degWeight_iff_exists_indepSet_touched`, `SimpleGraph.Subgraph.weightedIndepNum_degWeight_le_coe`, `SimpleGraph.Iso.forall_subgraph_degWeight_iff`, `SimpleGraph.forall_subgraph_degWeight_sum_bot`, `SimpleGraph.forall_subgraph_degWeight_div_le_iff_mul_ncard_edgeSet`.
- **Nontrivial witnesses**: `SimpleGraph.hallRatio_cycleGraph_five`, `SimpleGraph.cliqueNum_lt_hallRatio_cycleGraph_five`, `SimpleGraph.fractionalChromaticNumber_lt_chromaticNumber_cycleGraph_five`, `SimpleGraph.exists_strict_lt_weightedIndepNum_degWeight_coe`.

**Literature-linked results**

- *theorem, exact match* — Proves the ratio characterization of χ_f(G), equivalence of induced-subgraph and {0, 1}-weight definitions of ρ(G), the sandwich ω(G) ≤ ρ(G) ≤ χ_f(G) ≤ (1 + log |V|) ρ(G), and disjoint-sum invariance. (64 declarations; Cropper, Gyárfás & Lehel 2006; Johnson 2008; Lovász 1975)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Cropper, Gyárfás & Lehel 2006](https://doi.org/10.1016/j.disc.2005.09.020), *Hall ratio of the Mycielski graphs*; [Johnson 2008](https://doi.org/10.1016/j.disc.2008.05.049), *The fractional chromatic number, the Hall ratio, and the lexicographic product*; [Lovász 1975](https://doi.org/10.1016/0012-365x(75)90058-8), *On the ratio of optimal integral and fractional covers*


### Lebesgue-Measurable Fractional Colorings of Finite Simple Graphs

`PaperLib.Combinatorics.FractionalColoring.Lebesgue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FractionalColoring/Lebesgue.lean) · 28 public theorems · 3 definitions · 706 lines

This module develops the Lebesgue-measurable formulation of fractional vertex colorings on `ℝ` and establishes its exact equivalence with the linear-programming weight formulation `SimpleGraph.fractionalChromaticNumber`. It also derives scaled lower-measure bounds, disjoint-sum and clique bounds, and exact values on complete bipartite graphs.

**Main declarations**

- **Measurable fractional colorings**: `SimpleGraph.IsMeasurableFractionalColoring`, `SimpleGraph.isMeasurableFractionalColoring_def`, `SimpleGraph.IsMeasurableFractionalColoring.mono`, `SimpleGraph.IsMeasurableFractionalColoring.comp_hom`, `SimpleGraph.IsMeasurableFractionalColoring.comp_equiv`, `SimpleGraph.IsMeasurableFractionalColoring.volume_iUnion_le_card`, `SimpleGraph.IsMeasurableFractionalColoring.volume_iUnion_ne_top`, `SimpleGraph.measurableFractionalChromaticNumber`, `SimpleGraph.measurableFractionalChromaticNumber_def`, `SimpleGraph.measurableFractionalChromaticNumber_nonneg`.
- **Venn-atom LP extraction (`χ_f ≤ χ_{f,μ}` and scaled bounds)**: `SimpleGraph.fractionalChromaticNumber_le_toReal_volume_iUnion`, `SimpleGraph.fractionalChromaticNumber_le_of_volume_iUnion_le`, `SimpleGraph.fractionalChromaticNumber_le_of_scaled`, `SimpleGraph.IsMeasurableFractionalColoring.fractionalChromaticNumber_le`.
- **Interval packing and equivalence (`χ_{f,μ} = χ_f`)**: `SimpleGraph.IsFractionalColoring.exists_isMeasurableFractionalColoring_subset_Ioo`, `SimpleGraph.exists_isMeasurableFractionalColoring_subset_Ioo`, `SimpleGraph.exists_isMeasurableFractionalColoring_eq_fractionalChromaticNumber`, `SimpleGraph.fractionalChromaticNumber_le_measurableFractionalChromaticNumber`, `SimpleGraph.measurableFractionalChromaticNumber_eq_fractionalChromaticNumber`.
- **Cliques, disjoint sums, and complete bipartite graphs**: `SimpleGraph.IsNClique.le_fractionalChromaticNumber`, `SimpleGraph.cliqueNum_le_fractionalChromaticNumber`, `SimpleGraph.measurableFractionalChromaticNumber_sum`, `SimpleGraph.fractionalChromaticNumber_completeBipartiteGraph`.
- **Nontrivial witnesses**: `SimpleGraph.measurableFractionalChromaticNumber_cycleGraph_five`, `SimpleGraph.fractionalChromaticNumber_completeBipartiteGraph_fin_two_three`, `SimpleGraph.fractionalChromaticNumber_top_fin_two_sum_top_fin_three`, and `SimpleGraph.exists_isMeasurableFractionalColoring_and_not_top_fin_two`.

**Literature-linked results**

- *theorem, close match* — Proves exact equality between the Lebesgue-measurable fractional chromatic number and the linear-programming fractional chromatic number χ_f(G), together with clique, disjoint-sum, and complete-bipartite evaluations. (28 declarations; Falconer 1981; Stahl 1976; Lovász 1975)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Falconer 1981](https://doi.org/10.1016/0097-3165(81)90014-5), *The realization of distances in measurable subsets covering Rn*; [Stahl 1976](https://doi.org/10.1016/0095-8956(76)90010-1), *n-Tuple colorings and associated graphs*; [Lovász 1975](https://doi.org/10.1016/0012-365x(75)90058-8), *On the ratio of optimal integral and fractional covers*


### Independent-Set Distributions, Local Demand Colorings, and Peeling Bounds

`PaperLib.Combinatorics.FractionalColoring.LocalDemand` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FractionalColoring/LocalDemand.lean) · 45 public theorems · 4 definitions · 1,008 lines

This module develops the probabilistic and measure-theoretic formulations of fractional vertex coloring on simple graphs, together with structural upper bounds and reductions for the fractional chromatic number.

**Main declarations**

- **Independent-set probability distributions**: `SimpleGraph.indepVertexProb`, `SimpleGraph.indepVertexProb_def`, `SimpleGraph.indepVertexProb_nonneg`, `SimpleGraph.indepVertexProb_le_one`, `SimpleGraph.sum_indepVertexProb_eq_sum_card`, `SimpleGraph.exists_isIndepSet_sum_indepVertexProb_le_card`, `SimpleGraph.one_le_fractionalChromaticNumber_of_nonempty`, `SimpleGraph.fractionalChromaticNumber_le_of_indepProb`, `SimpleGraph.fractionalChromaticNumber_le_inv_of_indepProb`, `SimpleGraph.exists_indepProb_fractionalChromaticNumber`, and `SimpleGraph.fractionalChromaticNumber_le_iff_exists_indepProb`.
- **Measurable local demand colorings ($h$-colorings)**: `SimpleGraph.IsDemandFunction`, `SimpleGraph.IsDemandColoring`, `SimpleGraph.HasDemandColoring`, monotonicity and graph-isomorphism invariance (`SimpleGraph.HasDemandColoring.mono_demand`, `SimpleGraph.HasDemandColoring.anti_graph`, `SimpleGraph.HasDemandColoring.induce`, `SimpleGraph.Iso.hasDemandColoring_iff`), and the Dvořák–Sereni–Volec / Kelly–Postle equivalence `SimpleGraph.hasDemandColoring_iff_exists_indepProb`.
- **Structural bounds and reductions for `SimpleGraph.fractionalChromaticNumber`**: `SimpleGraph.fractionalChromaticNumber_le_max_deleteVertex`, `SimpleGraph.exists_induce_minDegree_ge_and_fractionalChromaticNumber_le`, `SimpleGraph.fractionalChromaticNumber_eq_induce_pos_degree`, `SimpleGraph.fractionalChromaticNumber_le_of_forall_connectedComponent`, and `SimpleGraph.fractionalChromaticNumber_eq_sup'_connectedComponent`.
- **Complete-graph demand criterion and concrete nontrivial witnesses**: `SimpleGraph.hasDemandColoring_completeGraph_iff`, `SimpleGraph.hasDemandColoring_cycleGraph_five_two_fifths`, `SimpleGraph.not_hasDemandColoring_cycleGraph_five_one_half`, `SimpleGraph.hasDemandColoring_completeGraph_fin_three_one_third`, and `SimpleGraph.not_hasDemandColoring_completeGraph_fin_three_one_half`.

**Literature-linked results**

- *theorem, exact match* — Proves equivalence between χ_f(G) ≤ k and independent-set distributions covering each vertex with probability ≥ 1/k, the Kelly-Postle local-demand duality equivalence, degeneracy/component reductions, and C₅/K₃ witnesses. (45 declarations; Kelly & Postle 2024; Lovász 1975; Stahl 1976)

**Sources**: [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Kelly & Postle 2024](https://doi.org/10.1016/j.jctb.2024.07.002), *Fractional coloring with local demands and applications to degree-sequence bounds on the independence number*; [Lovász 1975](https://doi.org/10.1016/0012-365x(75)90058-8), *On the ratio of optimal integral and fractional covers*; [Stahl 1976](https://doi.org/10.1016/0095-8956(76)90010-1), *n-Tuple colorings and associated graphs*


### `(a, b)`-Multicolorings and Weighted Independent-Set Duality

`PaperLib.Combinatorics.FractionalColoring.MultiColoring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FractionalColoring/MultiColoring.lean) · 34 public theorems · 2 definitions · 743 lines

This module develops `(a, b)`-fractional vertex colorings (also called `b`-fold `a`-colorings or multicolorings) of simple graphs, bridges them with `SimpleGraph.MultiColoring`, `SimpleGraph.MultiColorable`, and `SimpleGraph.multiChromaticNumber`, establishes their equivalence with the linear-programming fractional chromatic number `SimpleGraph.fractionalChromaticNumber` via strong LP duality over `ℚ`, and proves the weighted independent-set LP duality characterization of fractional chromatic number upper bounds.

**Main declarations**

- **`(a, b)`-fractional colorings**: `SimpleGraph.IsABFractionalColoring`, `SimpleGraph.isABFractionalColoring_def`, `SimpleGraph.isABFractionalColoring_iff`, `SimpleGraph.IsABFractionalColoring.isIndepSet`, `SimpleGraph.IsABFractionalColoring.card_ge`, `SimpleGraph.IsABFractionalColoring.anti_right`, `SimpleGraph.HasABFractionalColoring`, `SimpleGraph.hasABFractionalColoring_def`, `SimpleGraph.hasABFractionalColoring_iff`, `SimpleGraph.HasABFractionalColoring.mono_left`, `SimpleGraph.HasABFractionalColoring.anti_right`, and `SimpleGraph.Iso.hasABFractionalColoring_iff`.
- **Canonical `SimpleGraph.MultiColorable` bridges**: `SimpleGraph.MultiColoring.isABFractionalColoring_colorClassFinset`, `SimpleGraph.HasABFractionalColoring.multiColorable`, `SimpleGraph.MultiColorable.hasABFractionalColoring`, and `SimpleGraph.hasABFractionalColoring_iff_multiColorable`.
- **Equivalence with `SimpleGraph.fractionalChromaticNumber`**: `SimpleGraph.HasABFractionalColoring.fractionalChromaticNumber_le`, `SimpleGraph.MultiColorable.fractionalChromaticNumber_le`, `SimpleGraph.fractionalChromaticNumber_le_multiChromaticNumber_div`, `SimpleGraph.exists_hasABFractionalColoring_eq_fractionalChromaticNumber`, `SimpleGraph.exists_multiColorable_eq_fractionalChromaticNumber`, `SimpleGraph.exists_multiChromaticNumber_div_eq_fractionalChromaticNumber`, `SimpleGraph.fractionalChromaticNumber_eq_sInf_ab`, `SimpleGraph.fractionalChromaticNumber_eq_sInf_multiColorable`, `SimpleGraph.exists_hasABFractionalColoring_le`, and `SimpleGraph.exists_multiColorable_le`.
- **Weighted independent-set LP duality characterization**: `SimpleGraph.fractionalChromaticNumber_le_of_forall_weighted_indepSet`, `SimpleGraph.exists_weighted_indepSet_of_fractionalChromaticNumber_le`, `SimpleGraph.fractionalChromaticNumber_le_inv_iff_forall_weighted_indepSet`, and `SimpleGraph.fractionalChromaticNumber_le_iff_forall_weighted_indepSet`.
- **Nontrivial witnesses**: `SimpleGraph.isABFractionalColoring_cycleGraph_five`, `SimpleGraph.not_isABFractionalColoring_cycleGraph_five_empty`, `SimpleGraph.hasABFractionalColoring_cycleGraph_five`, `SimpleGraph.not_hasABFractionalColoring_cycleGraph_five_four_two`, `SimpleGraph.multiColorable_cycleGraph_five`, and `SimpleGraph.not_multiColorable_cycleGraph_five_four_two`.

**Literature-linked results**

- *theorem, exact match* — Proves equivalence between integral b-fold colorings and b-element set colorings, rationality attainment χ_f(G) = min {a / b | G is (a, b)-colorable}, and weighted independent-set duality. (34 declarations; Stahl 1976; Lovász 1975)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Berge 1989](https://doi.org/10.1016/s0924-6509(08)x7007-2), *Hypergraphs - Combinatorics of Finite Sets*; [Stahl 1976](https://doi.org/10.1016/0095-8956(76)90010-1), *n-Tuple colorings and associated graphs*; [Lovász 1975](https://doi.org/10.1016/0012-365x(75)90058-8), *On the ratio of optimal integral and fractional covers*


### Independence, Chromatic, and Fractional Chromatic Bounds for Triangle-Free Graphs

`PaperLib.Combinatorics.FractionalColoring.TriangleFree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FractionalColoring/TriangleFree.lean) · 10 public theorems · 4 definitions · 1,059 lines

Elementary Shearer-type independence number bounds, Ajtai–Komlós–Szemerédi-type asymptotic independence and chromatic bounds, and fractional chromatic number bounds for finite triangle-free simple graphs.

**Main declarations**

- `SimpleGraph.CliqueFree.isIndepSet_neighborSet`, `SimpleGraph.CliqueFree.isIndepSet_neighborFinset`: neighborhoods in triangle-free graphs are independent sets.
- `SimpleGraph.CliqueFree.indepNum_ge_avgDegree_log`: every nonempty finite triangle-free graph on `n` vertices with average degree `d` satisfies `α(G) ≥ (n / 5) * log (d + 10) / (d + 10)`.
- `SimpleGraph.CliqueFree.indepNum_ge_sqrt_mul_log`: every finite triangle-free graph on `n ≥ 2` vertices satisfies `α(G) ≥ (1 / 25) * √(n * log n)`.
- `SimpleGraph.CliqueFree.chromaticNumber_le_sqrt_div_log`, `SimpleGraph.CliqueFree.fractionalChromaticNumber_le_sqrt_div_log`: greedy coloring bound `χ_f(G) ≤ χ(G) ≤ 200 * √(n / log n)` for finite triangle-free graphs on `n ≥ 2` vertices.
- `SimpleGraph.CliqueFree.fractionalChromaticNumber_le_card_div_minDegree`: neighborhood fractional coloring bound `χ_f(G) ≤ |V(G)| / δ(G)` for triangle-free graphs with `δ(G) ≥ 1`.
- `SimpleGraph.CliqueFree.fractionalChromaticNumber_le_min_sqrt_div_log_div_minDegree`: combined bound `χ_f(G) ≤ 200 * min (√(n / log n)) (n / δ(G))`.
- `SimpleGraph.cycleGraph_four_cliqueFree_and_fractionalChromaticNumber_le`, `SimpleGraph.cycleGraph_five_cliqueFree_and_fractionalChromaticNumber_eq`: non-vacuity and sharpness witnesses on `cycleGraph 4` and `cycleGraph 5`.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Proves neighborhood independence in triangle-free graphs together with elementary Shearer/Ajtai-Komlós-Szemerédi-type independence, chromatic, and fractional chromatic bounds. (10 declarations; Shearer 1983; Ajtai, Komlós & Szemerédi 1980; Lovász 1975)

**Sources**: [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Shearer 1983](https://doi.org/10.1016/0012-365x(83)90273-x), *A note on the independence number of triangle-free graphs*; [Ajtai, Komlós & Szemerédi 1980](https://doi.org/10.1016/0097-3165(80)90030-8), *A note on Ramsey numbers*; [Lovász 1975](https://doi.org/10.1016/0012-365x(75)90058-8), *On the ratio of optimal integral and fractional covers*


### Fractional Chromatic Number and Greedy Coloring Bounds on Vertex-Transitive Graphs

`PaperLib.Combinatorics.FractionalColoring.VertexTransitive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FractionalColoring/VertexTransitive.lean) · 9 public theorems · 1 definitions · 473 lines

Flags: 1 formalization caveat

This module establishes the foundational relationship between fractional chromatic number, independence number, and integral chromatic number on finite vertex-transitive simple graphs (Scheinerman and Ullman, *Fractional Graph Theory*, Proposition 3.1.1 and Corollary 1.3.2):

1. **Universal fractional clique lower bound**: the constant vertex weight `1 / α(G)` (`SimpleGraph.constantFractionalClique`) is a fractional clique of any finite simple graph `G`, giving `|V| / α(G) ≤ χ_f(G)` (`SimpleGraph.card_div_indepNum_le_fractionalChromaticNumber`), while proper coloring gives `χ_f(G) ≤ χ(G)` (`SimpleGraph.fractionalChromaticNumber_le_chromaticNumber_toNat`).
2. **Scheinerman--Ullman vertex-transitive identity**: when `G.IsVertexTransitive`, averaging automorphism translates of a maximum independent set yields `χ_f(G) = |V| / α(G)` (`SimpleGraph.IsVertexTransitive.fractionalChromaticNumber_eq`).
3. **Greedy vertex-transitive chromatic bound**: iteratively extracting automorphism translates of a maximum independent set yields `χ(G) ≤ χ_f(G) log |V| + 2` (`SimpleGraph.IsVertexTransitive.chromaticNumber_toNat_le`).
4. **Hypothesis-sharpness counterexample**: the single-edge graph on `Fin 3` is not vertex-transitive and satisfies `|V| / α(G) = 3 / 2 < 2 = χ_f(G)` (`SimpleGraph.exists_not_isVertexTransitive_fractionalChromaticNumber_gt`).

**Main declarations**

- `SimpleGraph.constantFractionalClique`, `SimpleGraph.indepNum_pos`, `SimpleGraph.isFractionalClique_constantFractionalClique`, `SimpleGraph.card_div_indepNum_le_fractionalChromaticNumber`, `SimpleGraph.fractionalChromaticNumber_le_chromaticNumber_toNat`.
- `SimpleGraph.IsVertexTransitive.fractionalChromaticNumber_eq`, `SimpleGraph.IsVertexTransitive.chromaticNumber_toNat_le`.
- `SimpleGraph.exists_not_isVertexTransitive_fractionalChromaticNumber_gt`.

**Literature-linked results**

- *theorem, exact match* — Proves the universal lower bound |V| / α(G) ≤ χ_f(G), exact equality χ_f(G) = |V| / α(G) on finite nonempty vertex-transitive graphs, and greedy logarithmic integral coloring bounds. (9 declarations; Lovász 1975; Stahl 1976)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [Lovász 1975](https://doi.org/10.1016/0012-365x(75)90058-8), *On the ratio of optimal integral and fractional covers*; [Stahl 1976](https://doi.org/10.1016/0095-8956(76)90010-1), *n-Tuple colorings and associated graphs*


