# Zero Dim Baire

Area `PaperLib.Topology.ZeroDimBaire` of DeepMind's PaperLib: 6 modules, 165 public theorems, 15 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BaireEmbedding` | 17 | Pears--Stone Embedding and Closed-Embedding Theorems in Generalized Baire Space |
| `EllisPartition` | 9 | Ellis's Clopen Refinement Theorem for Ultranormal Paracompact Spaces |
| `PollardExtension` | 22 | Nowhere Locally Compact Polish Spaces, Alexandrov--Urysohn, and Pollard's Theorem |
| `UbiquitousDense` | 30 | Ubiquitously Dense Sets and Countable-Dense Partitions |
| `Ultrametric` | 9 | Ultranormality and Disjoint Clopen Refinements for Ultrametric Spaces |
| `ZeroDimSelection` | 78 | Zero-Dimensional Compactifications, Michael Selection, and Bilateral Metrics |

### Pears--Stone Embedding and Closed-Embedding Theorems in Generalized Baire Space

`PaperLib.Topology.ZeroDimBaire.BaireEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ZeroDimBaire/BaireEmbedding.lean) · 17 public theorems · 3 definitions · 618 lines

This module defines the canonical discrete space of continuum cardinality `TopologicalSpace.ContinuumDiscrete` (`#ContinuumDiscrete = 𝔠`), develops minimal disjoint word-cylinder decompositions of open subsets of generalized Baire spaces `ℕ → Ω`, establishes a general closed-embedding upgrade for completely metrizable subspaces of `ℕ → Ω` when `Ω` is infinite and discrete, and proves both parts of the Pears--Stone theorem (Pears 1975, Ch. 7, Thm. 3.1; Stone 1962, Thm. 2):

1. Every ultranormal metrizable space `X : Type u` of cardinality at most `continuum.{u}` embeds topologically into `ℕ → Ω` for any discrete space `Ω : Type v` of cardinality `continuum.{v}`.
2. If `X` is furthermore completely metrizable, then `X` admits a closed topological embedding into `ℕ → Ω`.

**Main declarations**

- `TopologicalSpace.ContinuumDiscrete`, `TopologicalSpace.ContinuumDiscrete.equivReal`, `TopologicalSpace.ContinuumDiscrete.equivReal_apply`, `TopologicalSpace.ContinuumDiscrete.equivReal_symm_apply`, `TopologicalSpace.card_continuumDiscrete`.
- `PiNat.prodHomeomorphSelf`, `PiNat.prodHomeomorphSelf_apply`, `PiNat.prodHomeomorphSelf_symm_apply`, `PiNat.exists_pairwiseDisjoint_wordCylinder_of_isOpen`, `PiNat.exists_pairwiseDisjoint_sigmaFin_cylinder_of_isOpen`, `Topology.IsEmbedding.exists_isClosedEmbedding_pi_nat`.
- `UltranormalSpace.exists_isEmbedding_pi_nat`, `UltranormalSpace.exists_isEmbedding_pi_nat_continuumDiscrete`, `UltranormalSpace.exists_isClosedEmbedding_pi_nat`, `UltranormalSpace.exists_isClosedEmbedding_pi_nat_continuumDiscrete`.
- `UltranormalSpace.exists_isClosedEmbedding_cantor_continuumDiscrete`, `UltranormalSpace.exists_isClosedEmbedding_baire_continuumDiscrete`, `UltranormalSpace.exists_isEmbedding_rat_continuumDiscrete`, `UltranormalSpace.not_exists_isEmbedding_real_continuumDiscrete`, `UltranormalSpace.not_exists_isClosedEmbedding_rat_continuumDiscrete`.

**Sources**: [Pears 1975](https://openalex.org/W1515859842), *Dimension Theory of General Spaces*; Engelking 1989, *General Topology*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*


### Ellis's Clopen Refinement Theorem for Ultranormal Paracompact Spaces

`PaperLib.Topology.ZeroDimBaire.EllisPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ZeroDimBaire/EllisPartition.lean) · 9 public theorems · 0 definitions · 315 lines

This module proves Ellis's theorem (1954): every open covering of an ultranormal paracompact space (in particular, any ultranormal metrizable or pseudometrizable space, via Stone's theorem `TopologicalSpace.PseudoMetrizableSpace.toParacompactSpace`) admits both a precise pairwise-disjoint clopen refinement and a pairwise-disjoint refinement by nonempty clopen subsets indexed by a type `J : Type u` admitting an injection into `X`. As a metric specialization, every ultranormal metrizable space equipped with a compatible metric admits, for every `ε > 0`, a pairwise-disjoint cover by nonempty bounded clopen subsets of diameter at most `ε`. Positive witnesses on `Bool`, `ℕ`, and Cantor space `ℕ → Bool`, together with a negative witness on `ℝ`, demonstrate non-vacuity and sharpness of ultranormality.

**Main declarations**

- `UltranormalSpace.exists_precise_pairwiseDisjoint_isClopen_refinement`: precise pairwise-disjoint clopen refinement indexed on the same type `ι`.
- `UltranormalSpace.exists_pairwiseDisjoint_isClopen_refinement`: pairwise-disjoint refinement by nonempty clopen sets indexed by `J : Type u` with `Nonempty (J ↪ X)`.
- `UltranormalSpace.exists_pairwiseDisjoint_isClopen_cover_of_pseudoMetric`, `UltranormalSpace.exists_pairwiseDisjoint_isClopen_cover_of_metric`, `UltranormalSpace.exists_pairwiseDisjoint_isClopen_cover_of_metricSpace`: diameter-`ε` pairwise-disjoint nonempty clopen covers for ultranormal (pseudo)metrizable spaces.
- `UltranormalSpace.exists_pairwiseDisjoint_isClopen_refinement_bool`, `UltranormalSpace.exists_pairwiseDisjoint_isClopen_refinement_nat`, `UltranormalSpace.exists_pairwiseDisjoint_isClopen_cover_cantor`, `UltranormalSpace.not_exists_pairwiseDisjoint_isClopen_refinement_real`: positive and negative witnesses.

**Sources**: [Ellis 1970](https://doi.org/10.1007/bf01350686), *Extending continuous functions on zero-dimensional spaces*; [Pears 1975](https://openalex.org/W1515859842), *Dimension Theory of General Spaces*; Engelking 1989, *General Topology*


### Nowhere Locally Compact Polish Spaces, Alexandrov--Urysohn, and Pollard's Theorem

`PaperLib.Topology.ZeroDimBaire.PollardExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ZeroDimBaire/PollardExtension.lean) · 22 public theorems · 2 definitions · 1,161 lines

This module develops the topological theory of nowhere locally compact spaces, proves the Alexandrov--Urysohn characterization of Baire space `ℕ → ℕ`, and establishes Pollard's homeomorphism extension theorem (1970) under standard Lean axioms:

1. **Nowhere locally compact spaces**: `TopologicalSpace.NowhereLocallyCompactSpace X` asserts that no point of `X` admits a compact neighborhood (`∀ x {K}, IsCompact K → K ∉ 𝓝 x`), equivalently that every compact subset of `X` has empty interior. Permanence under homeomorphisms, open and clopen subspaces, and finite products, together with positive instances on `I → ℕ` for infinite `I` (in particular `ℕ → ℕ`) and negative witnesses on `ℕ → Bool` and `Unit → ℕ`, are established.
2. **Alexandrov--Urysohn characterization of Baire space**: a topological space `X` is homeomorphic to `ℕ → ℕ` if and only if `X` is nonempty, Polish, zero-dimensional, and nowhere locally compact, proved by iterating countable infinite clopen mesh splittings into a Lusin scheme.
3. **Pollard's homeomorphism extension theorem (1970)**: for nonempty, Polish, zero-dimensional, nowhere locally compact spaces `X` and `Y` and closed nowhere dense subsets `P ⊆ X` and `K ⊆ Y`, every homeomorphism `P ≃ₜ K` extends to a homeomorphism `X ≃ₜ Y`. Compact-subset corollaries on clopen subspaces of `ℕ → ℕ` and sharpness witnesses for `Nonempty` and `IsNowhereDense` complete the module.

**Main declarations**

- `TopologicalSpace.NowhereLocallyCompactSpace`, `TopologicalSpace.nowhereLocallyCompactSpace_iff`, `TopologicalSpace.NowhereLocallyCompactSpace.interior_eq_empty_of_isCompact`, `TopologicalSpace.nowhereLocallyCompactSpace_iff_forall_isCompact_interior_eq_empty`, `IsCompact.isClosed_and_isNowhereDense`, `IsCompact.isNowhereDense`, `Homeomorph.nowhereLocallyCompactSpace`, `Homeomorph.nowhereLocallyCompactSpace_iff`, `IsOpen.nowhereLocallyCompactSpace`, `IsClopen.nowhereLocallyCompactSpace`, `TopologicalSpace.NowhereLocallyCompactSpace.prod_left`, `TopologicalSpace.NowhereLocallyCompactSpace.prod_right`, `TopologicalSpace.instNowhereLocallyCompactSpacePiNat`, `TopologicalSpace.not_nowhereLocallyCompactSpace_cantor`, `TopologicalSpace.not_nowhereLocallyCompactSpace_pi_unit_nat`.
- `TopologicalSpace.exists_nat_isClopen_partition_dist_lt`, `TopologicalSpace.nonempty_homeomorph_baire_of_nowhereLocallyCompactSpace`, `TopologicalSpace.nonempty_homeomorph_baire_iff`.
- `TopologicalSpace.pollard_homeomorph_extension`, `TopologicalSpace.pollard_homeomorph_extension_isCompact`, `PiNat.exists_homeomorph_clopen_extending_isCompact`, `PiNat.exists_homeomorph_extending_isCompact`, `TopologicalSpace.not_exists_homeomorph_extension_empty_baire`, `TopologicalSpace.not_exists_homeomorph_extension_univ_baire`.

**Sources**: [Alexandrov & Urysohn 1928](https://doi.org/10.1007/bf01451614), *Über nulldimensionale Punktmengen*; [Pollard 1970](https://doi.org/10.4064/fm-67-1-39-48), *On extending homeomorphisms on zero-dimensional spaces*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Pears 1975](https://openalex.org/W1515859842), *Dimension Theory of General Spaces*; Engelking 1989, *General Topology*


### Ubiquitously Dense Sets and Countable-Dense Partitions

`PaperLib.Topology.ZeroDimBaire.UbiquitousDense` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ZeroDimBaire/UbiquitousDense.lean) · 30 public theorems · 1 definitions · 681 lines

This module defines ubiquitously dense subsets `TopologicalSpace.IsUbiquitouslyDense` of a topological space---subsets meeting every nonempty open set in full cardinality---establishes density, infinitude, non-isolation (`PerfectSpace` / `Preperfect`), and homeomorphism/scaling transfer, proves the transfinite partition theorem decomposing any ubiquitously dense subset of a second-countable Hausdorff (or separable pseudometrizable Hausdorff) space with at least two points into `#S` pairwise disjoint countable dense subsets, and records positive and negative witnesses on `ℝ`, `[0, ∞)`, `(0, ∞)`, and `ℚ`.

**Main declarations**

- `TopologicalSpace.IsUbiquitouslyDense`, `TopologicalSpace.isUbiquitouslyDense_def`, `TopologicalSpace.isUbiquitouslyDense_iff`, `TopologicalSpace.isUbiquitouslyDense_empty`, `TopologicalSpace.IsUbiquitouslyDense.inter_open_card_eq`, `TopologicalSpace.IsUbiquitouslyDense.dense`, `TopologicalSpace.IsUbiquitouslyDense.not_isOpen_singleton_of_one_lt_card`, `TopologicalSpace.IsUbiquitouslyDense.aleph0_le_card`, `TopologicalSpace.IsUbiquitouslyDense.infinite`, `TopologicalSpace.IsUbiquitouslyDense.noIsolatedPoints`, `TopologicalSpace.IsUbiquitouslyDense.perfectSpace`, `TopologicalSpace.IsUbiquitouslyDense.preperfect`.
- `Homeomorph.isUbiquitouslyDense_image_iff`, `Homeomorph.isUbiquitouslyDense_preimage_iff`, `TopologicalSpace.IsUbiquitouslyDense.smul_real`, `TopologicalSpace.IsUbiquitouslyDense.smul_Ici_zero_real`.
- `TopologicalSpace.IsUbiquitouslyDense.exists_disjoint_countable_dense_partition_of_sc`, `TopologicalSpace.IsUbiquitouslyDense.exists_disjoint_countable_dense_partition_of_card_eq`, `TopologicalSpace.IsUbiquitouslyDense.exists_disjoint_countable_dense_partition`, `TopologicalSpace.IsUbiquitouslyDense.exists_disjoint_countable_dense_partition_subtype`.
- `Dense.infinite_inter_open`, `Dense.isUbiquitouslyDense_of_countable`, `TopologicalSpace.isUbiquitouslyDense_univ_real`, `TopologicalSpace.isUbiquitouslyDense_univ_Ici_zero_real`, `TopologicalSpace.isUbiquitouslyDense_Ioi_in_Ici_zero_real`, `TopologicalSpace.isUbiquitouslyDense_univ_Ioi_zero_real`, `TopologicalSpace.isUbiquitouslyDense_rat_real`, `TopologicalSpace.not_isUbiquitouslyDense_Ici_zero_real`, `TopologicalSpace.not_isUbiquitouslyDense_singleton_real`, `TopologicalSpace.not_isUbiquitouslyDense_rat_union_Ioi_zero_real`.

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; Engelking 1989, *General Topology*


### Ultranormality and Disjoint Clopen Refinements for Ultrametric Spaces

`PaperLib.Topology.ZeroDimBaire.Ultrametric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ZeroDimBaire/Ultrametric.lean) · 9 public theorems · 0 definitions · 157 lines

This module proves the classical theorem of de Groot (1956) and Ellis (1970) that every pseudo-ultrametric space `(X, d)` (`[PseudoMetricSpace X] [IsUltrametricDist X]`), without any separability or countability hypothesis, is ultranormal (`UltranormalSpace X`): any two disjoint closed subsets can be separated by a clopen subset. Combining this with Stone's paracompactness theorem for pseudometrizable spaces and Ellis's clopen refinement theorem yields precise and nonempty-block pairwise-disjoint clopen refinements of arbitrary open coverings of pseudo-ultrametric spaces. We also deduce ultranormality of countable products `ℕ → A` of discrete spaces (including Cantor space `ℕ → Bool` and the non-separable product `ℕ → ℝ` with discrete `ℝ`), and note that the Euclidean metric on `ℝ` is not an ultrametric.

**Main declarations**

- `UltranormalSpace.of_isUltrametricDist`: every `[PseudoMetricSpace X] [IsUltrametricDist X]` is an `UltranormalSpace`.
- `UltranormalSpace.of_pseudoMetricSpace_isUltrametricDist`, `UltranormalSpace.of_metricSpace_isUltrametricDist`: ultranormality for topological spaces admitting a compatible pseudo-ultrametric or ultrametric.
- `UltranormalSpace.exists_precise_pairwiseDisjoint_isClopen_refinement_of_isUltrametricDist`, `UltranormalSpace.exists_pairwiseDisjoint_isClopen_refinement_of_isUltrametricDist`: pairwise-disjoint clopen refinements of open coverings in pseudo-ultrametric spaces.
- `UltranormalSpace.ultranormalSpace_pi_nat_of_discrete`: ultranormality of countable products `ℕ → A` of discrete spaces, together with examples `ultranormalSpace_pi_nat_bool`, `ultranormalSpace_pi_nat_real`, and `not_isUltrametricDist_real`.

**Sources**: [de Groot 1956](https://doi.org/10.1090/s0002-9939-1956-0080905-8), *Non-Archimedean Metrics in Topology*; [Ellis 1970](https://doi.org/10.1007/bf01350686), *Extending continuous functions on zero-dimensional spaces*; [Pears 1975](https://openalex.org/W1515859842), *Dimension Theory of General Spaces*; Engelking 1989, *General Topology*


### Zero-Dimensional Compactifications, Michael Selection, and Bilateral Metrics

`PaperLib.Topology.ZeroDimBaire.ZeroDimSelection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ZeroDimBaire/ZeroDimSelection.lean) · 78 public theorems · 9 definitions · 1,384 lines

Flags: 1 formalization caveat

This module develops four interconnected pillars of zero-dimensional general and metric topology in standard Lean axioms:

1. **Banaschewski's zero-dimensional compactification characterization**: inducing, embedding, and homeomorphism permanence of `ZeroDimensionalSpace`, ultranormality and covering dimension at most `0` for compact zero-dimensional spaces, the predicate `TopologicalSpace.HasZeroDimCompactification`, and the four-way equivalence (`List.TFAE`) between $T_0$, $T_2$, and $T_{3\frac{1}{2}}$ zero-dimensionality and existence of a same-universe Hausdorff compactification of covering dimension at most `0` via the clopen evaluation embedding into `Clopens X → Bool`.
2. **Michael's zero-dimensional selection theorem (1956)**: every lower hemicontinuous set-valued map from an ultranormal paracompact space (in particular, any compact zero-dimensional space) to a complete metric space with nonempty closed values admits a continuous selection, without any convexity hypothesis, together with a connectedness sharpness counterexample on `unitInterval → Set Bool`.
3. **Compact-metric continuous extension over zero-dimensional spaces**: every continuous map from a compact subset of a zero-dimensional Hausdorff space into a nonempty metric space extends to a continuous map on the ambient space, proved via Banaschewski compactification, finite clopen refinements extended by ultranormality, quotient factorization onto a compact image in a countable product of finite discrete spaces, and continuous prefix retraction.
4. **Complete bilateral uniform metric on autohomeomorphisms**: the wrapper `Homeomorph.UniformBilateral M` around `M ≃ₜ M` equipped, for any bounded metric space `M`, with the bilateral uniform metric `dist h₁ h₂ = supDist h₁ h₂ + supDist h₁.symm h₂.symm`, isometric inversion, completeness when `M` is complete, fibered product homeomorphisms `Homeomorph.UniformBilateral.fiberedHomeomorph`, and countable clopen-partition neighborhoods on nonempty Lindelöf zero-dimensional bounded metric spaces.

**Main declarations**

- `Topology.IsInducing.zeroDimensionalSpace`, `Topology.IsEmbedding.zeroDimensionalSpace`, `Homeomorph.zeroDimensionalSpace`, `ultranormalSpace_of_compactSpace_zeroDimensionalSpace`, `hasCoveringDimLE_zero_of_compactSpace_zeroDimensionalSpace`.
- `TopologicalSpace.HasZeroDimCompactification`, `TopologicalSpace.hasZeroDimCompactification_def`, `TopologicalSpace.hasZeroDimCompactification_iff`, `TopologicalSpace.hasZeroDimCompactification_tfae`, `TopologicalSpace.hasZeroDimCompactification_iff_t0Space_and_zeroDimensionalSpace`, `TopologicalSpace.hasZeroDimCompactification_iff_t2Space_and_zeroDimensionalSpace`, `TopologicalSpace.hasZeroDimCompactification_iff_t35Space_and_zeroDimensionalSpace`, `TopologicalSpace.hasZeroDimCompactification_iff_exists_coveringDim_eq_zero`, `TopologicalSpace.HasZeroDimCompactification.subtype`, `TopologicalSpace.HasZeroDimCompactification.prod`, `TopologicalSpace.HasZeroDimCompactification.pi`, `TopologicalSpace.hasZeroDimCompactification_pi_nat`, `TopologicalSpace.not_hasZeroDimCompactification_real`.
- `LowerHemicontinuous.exists_continuous_selection_of_ultranormalSpace`, `LowerHemicontinuous.exists_continuous_selection_of_compact_zeroDimensional`, `LowerHemicontinuous.unitIntervalBoolCorr`, `LowerHemicontinuous.not_exists_continuous_selection_unitIntervalBoolCorr`, `LowerHemicontinuous.exists_unitInterval_bool_no_continuous_selection`.
- `TopologicalSpace.exists_continuous_extension_of_isCompact_zeroDimensional`, `TopologicalSpace.exists_continuous_extension_baire_real`, `TopologicalSpace.not_forall_continuous_extension_unitInterval_bool`.
- `Homeomorph.UniformBilateral`, `Homeomorph.UniformBilateral.supDist`, `Homeomorph.UniformBilateral.instMetricSpace`, `Homeomorph.UniformBilateral.instBoundedSpace`, `Homeomorph.UniformBilateral.isometry_symm`, `Homeomorph.UniformBilateral.instCompleteSpace`, `Homeomorph.UniformBilateral.continuous_eval`, `Homeomorph.UniformBilateral.fiberedHomeomorph`, `Homeomorph.UniformBilateral.exists_clopen_partition_dist_lt`, `Homeomorph.UniformBilateral.harmonicCompactSet`, `Homeomorph.UniformBilateral.exists_clopen_partition_dist_lt_harmonicCompactSet`.

**Sources**: [Michael 1956](https://doi.org/10.2307/1969615), *Continuous Selections. I*; [Pears 1975](https://openalex.org/W1515859842), *Dimension Theory of General Spaces*; Engelking 1989, *General Topology*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*


