# Configuration Model

Area `PaperLib.Probability.ConfigurationModel` of DeepMind's PaperLib: 7 modules, 314 public theorems, 89 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Analytic` | 38 | Analytic Bounds for the Configuration Model |
| `Basic` | 59 | Configuration Model Foundations |
| `Conductance` | 56 | Configuration Model Conductance, Connectedness, Diameter, and Vertex Splitting |
| `CutCounting` | 43 | Configuration Model Cut Counting and Entropy-Divergence Bounds |
| `Erased` | 48 | Random Stub-Count Configuration Models, Erased-Edge Loss, and Power-Law Order Statistics |
| `Exploration` | 10 | Configuration Model Sequential Avoidance, MGF Domination, and BFS Exploration |
| `GiantComponent` | 60 | Giant Component Phase Transition in the Configuration Model |

### Analytic Bounds for the Configuration Model

`PaperLib.Probability.ConfigurationModel.Analytic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConfigurationModel/Analytic.lean) · 38 public theorems · 7 definitions · 686 lines

Flags: 2 formalization caveats

Pure real-analytic Stirling, binomial, odd-double-factorial, binary-entropy, large-cut decay, Chernoff moment-generating-function, and power-law/harmonic finite-sum inequalities supporting conductance and erased-graph analyses of the configuration model. All public declarations live in namespace `ProbabilityTheory.ConfigurationModel`.

**Main declarations**

- **Conductance threshold constants**: `conductanceEps`, `conductanceBeta`, `conductanceEps_def`, `conductanceBeta_def`, `conductanceEps_pos`, `conductanceBeta_pos`, `conductanceEps_add_conductanceBeta`.
- **Stirling, binomial, and odd-double-factorial bounds**: `factorial_le_eleven_div_ten_mul`, `div_exp_one_pow_le_factorial`, `choose_le_mul_exp_div_pow`, `factorial_two_mul_div_factorial_le`, `doubleFactorial_two_mul_sub_one_eq_factorial_div`, `doubleFactorial_two_mul_sub_one_le_stirling`, `factorial_div_factorial_two_mul_le`, `factorial_div_factorial_sub_mul_le`.
- **Binary entropy factor and small-set exponent bounds**: `binaryEntropyFactor`, `binaryEntropyFactor_def`, `binaryEntropyFactor_zero`, `binaryEntropyFactor_one_half`, `binaryEntropyFactor_pos`, `strictAntiOn_binaryEntropyFactor`, `choose_le_inv_binaryEntropyFactor_pow`, `smallSetExponent_le_of_ten_le`, `smallSetExponent_le_of_lt_ten`.
- **Large-set base factor and exponential decay bounds**: `largeSetBaseFactor`, `largeSetBaseFactor_def`, `largeSetBaseFactor_pos`, `largeSetThetaFactor`, `largeSetThetaFactor_def`, `largeSetThetaFactor_pos`, `largeSetBaseFactor_one_div_theta_rpow`, `log_largeSetThetaFactor`, `largeSetThetaFactor_le_of_three_le`, `largeSetBoundBase`, `largeSetBoundBase_def`, `largeSetBoundBase_pos`, `largeSetBoundBase_eq_thetaFactor_three`, `largeSetBoundBase_le_eighty_two_div_hundred`, `two_mul_largeSetBaseFactor_one_div_theta_pow_le_largeSetBoundBase_pow`, `largeSetBoundBase_pow_le_eighty_two_div_hundred_pow`.
- **Chernoff MGF and power-law / harmonic finite-sum bounds**: `chernoff_mgf_exp_bound`, `sum_Icc_rpow_neg_le_of_one_lt`, `sum_Icc_one_rpow_neg_le_of_one_lt`, `sum_Icc_one_inv_le_one_add_log`.

**Sources**: [van der Hofstad 2016](https://doi.org/10.1017/9781316779422), *Random Graphs and Complex Networks*; [Bollobás 2001](https://doi.org/10.1017/cbo9780511814068), *Random Graphs*; [Bollobás 1988](https://doi.org/10.1016/s0195-6698(88)80014-3), *The Isoperimetric Number of Random Regular Graphs*


### Configuration Model Foundations

`PaperLib.Probability.ConfigurationModel.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConfigurationModel/Basic.lean) · 59 public theorems · 15 definitions · 798 lines

Flags: 1 formalization caveat

Domain-agnostic Layer 3 formalization of the finite configuration model $\mathbb{CM}(\mathbf{d})$ on a finite vertex type `V` with stub-count sequence `d : V → ℕ`: pairing counts and double factorials, fixed-point-free involutions with exact sequential-matching decomposition and prescribed-pair probabilities, stubs, configurations, the erased simple graph with edge-loss bound, uniform probability `configProb`, and concrete non-vacuity witnesses.

**Main declarations**

- `pairingCount`, `pairingCount_pos`, `pairingCount_mul_two_pow_mul_factorial`, `pairingCount_eq_factorial_div`, `pairingCount_eq_doubleFactorial`, `cast_pairingCount`, `pairingCount_eq_mul_prod_Icc`, `pairingCount_sub_div_pairingCount_eq_inv_prod`, `pairingCount_sub_div_pairingCount_le`.
- `FixedPointFreeInvolution`, `FixedPointFreeInvolution.ofFun`, `FixedPointFreeInvolution.even_card`, `FixedPointFreeInvolution.card_of_card_eq_two_mul`, `FixedPointFreeInvolution.peelEquiv`, `FixedPointFreeInvolution.extendPair`, `sum_fixedPointFreeInvolution_eq_sum_partner`, `pairEndpoints`, `FixedPointFreeInvolution.card_filter_prescribed_pairs`, `FixedPointFreeInvolution.prob_prescribed_pairs_eq`, `FixedPointFreeInvolution.prob_prescribed_pairs_le`.
- `degreeSequenceSum`, `Stub`, `card_filter_stub_fst_mem`, `Configuration`, `card_configuration_eq_pairingCount`, `Configuration.nonempty_of_even`, `Configuration.toSimpleGraph`, `Configuration.degree_toSimpleGraph_le`, `Configuration.card_edgeFinset_toSimpleGraph_le`, `Configuration.erasedEdgeLoss`, `Configuration.isLostStub`, `Configuration.two_mul_erasedEdgeLoss_le_card_isLostStub`, `configProb`, `configProb_nonneg`, `configProb_le_one`, `configProb_compl`, `configProb_mono`, `configProb_union_le`, `configProb_biUnion_le`, `configProb_prescribed_pairs_le`, `configProb_pair_eq`.

**Sources**: [van der Hofstad 2016](https://doi.org/10.1017/9781316779422), *Random Graphs and Complex Networks*; [Janson, Łuczak & Ruciński 2000](https://doi.org/10.1002/9781118032718), *Random Graphs*; [Bollobás 1980](https://doi.org/10.1016/s0195-6698(80)80030-8), *A Probabilistic Proof of an Asymptotic Formula for the Number of Labelled Regular Graphs*


### Configuration Model Conductance, Connectedness, Diameter, and Vertex Splitting

`PaperLib.Probability.ConfigurationModel.Conductance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConfigurationModel/Conductance.lean) · 56 public theorems · 9 definitions · 1,488 lines

Simple-graph cut comparison with erased-edge loss, uniform multigraph conductance lower bounds, $O(1 / L)$ zero-cut connectedness, deterministic conductance-to-diameter bounds, uniform $O(\log n)$ diameter for bounded maximum degree and polynomial/linear stub volume, and vertex-splitting / quotient diameter contraction for $\mathbb{CM}(\mathbf{d})$.

**Main declarations**

- **Simple-graph cuts**: `simpleCutCount`, `simpleCutCount_toSimpleGraph_le_cutStubCount`, `cutStubCount_le_simpleCutCount_add_erasedEdgeLoss`, `cutStubCount_eq_zero_iff_simpleCutCount_eq_zero`, `connected_iff_forall_simpleCutCount_pos`.
- **Conductance & connectedness**: `HasConductance`, `hasConductance_iff`, `hasConductance_iff_forall_proper`, `connected_of_conductance`, `connected_of_hasConductance`, `configProb_not_hasConductance_le`, `configProb_hasConductance_tendsto_one`, `configProb_not_connected_le`, `configProb_not_connected_le_div_card`, `configProb_connected_tendsto_one`.
- **Conductance-to-diameter**: `edist_le_of_conductance`, `diam_le_of_conductance`, `diam_real_le_of_conductance`, `edist_le_of_hasConductance`, `diam_le_of_hasConductance`, `diam_real_le_of_hasConductance`, `configProb_diam_le_of_poly_volume`, `configProb_diam_le_of_linear_volume`, `configProb_diam_le_of_bounded_degree`.
- **Vertex splitting & quotient contraction**: `quotientConfigEquiv`, `configProb_quotientConfigEquiv`, `edist_quotientConfigEquiv_le`, `ediam_quotientConfigEquiv_le`, `diam_quotientConfigEquiv_le`, `SplitVertex`, `splitDegree`, `splitDegree_mem_three_to_five`, `degreeSequenceSum_splitDegree`, `card_splitVertex_le`, `splitStubEquiv`, `splitConfigEquiv`, `configProb_splitConfigEquiv`, `edist_splitConfigEquiv_le`, `ediam_splitConfigEquiv_le`, `dist_splitConfigEquiv_le_diam`, `diam_splitConfigEquiv_le`.
- **Non-vacuity**: `exists_hasConductance_pos_fin_two`, `exists_not_hasConductance_fin_four`, `exists_splitVertex_fin_two`.

**Sources**: [van der Hofstad 2016](https://doi.org/10.1017/9781316779422), *Random Graphs and Complex Networks*; [Bollobás 2001](https://doi.org/10.1017/cbo9780511814068), *Random Graphs*; [Bollobás 1988](https://doi.org/10.1016/s0195-6698(88)80014-3), *The Isoperimetric Number of Random Regular Graphs*; [Fernholz & Ramachandran 2007](https://doi.org/10.1002/rsa.20197), *The diameter of sparse random graphs*


### Configuration Model Cut Counting and Entropy-Divergence Bounds

`PaperLib.Probability.ConfigurationModel.CutCounting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConfigurationModel/CutCounting.lean) · 43 public theorems · 8 definitions · 1,414 lines

Flags: 1 formalization caveat

Stub volume, multigraph cut counts, binary entropy and Stirling pairing-ratio estimates, exact trinomial cut distribution, and uniform KL small-cut decay for $\mathbb{CM}(\mathbf{d})$.

**Main declarations**

- **Stub volume and multigraph cuts**: `stubVolume`, `stubVolume_def`, `stubVolume_empty`, `stubVolume_univ`, `stubVolume_singleton`, `stubVolume_add_compl`, `stubVolume_compl`, `stubVolume_le_degreeSequenceSum`, `stubVolume_mono`, `stubVolume_sdiff`, `cutStubCount`, `cutStubCount_def`, `cutStubCount_empty`, `cutStubCount_univ`, `cutStubCount_compl`, `cutStubCount_le_stubVolume`, `cutStubCount_le_stubVolume_compl`.
- **Binary entropy and Stirling ratio estimates**: `binaryEntropy`, `binaryEntropy_def`, `binaryEntropy_zero`, `binaryEntropy_one`, `binaryEntropy_one_half`, `binaryEntropy_symm`, `binaryEntropy_nonneg`, `binaryEntropy_eq_neg_log_factor`, `exp_neg_binaryEntropy`, `neg_mul_log_le_binaryEntropy`, `binaryEntropy_mono_on`, `antitoneOn_binaryEntropy_div`, `two_mul_log_two_mul_le_binaryEntropy`, `choose_le_exp_binaryEntropy`, `div_three_sqrt_mul_exp_binaryEntropy_le_choose`, `volume_binaryEntropy_domination`, `choose_le_exp_volume_binaryEntropy`, `pairingCount_ratio_eq_choose_div`, `pairingCount_ratio_antitone`, `pairingCount_ratio_le_sqrt_two_mul_exp`.
- **Exact cut distribution and uniform small-cut decay**: `card_filter_cutStubCount_eq`, `cutStubCount_parity`, `configProb_cutStubCount_eq_trinomial`, `configProb_cutStubCount_eq_zero`, `configProb_cutStubCount_eq_zero_le`, `cutRateExponent`, `cutRateExponent_def`, `configProb_cutStubCount_eq_le`, `cutRateExponent_le_neg_nine_twentieths_binaryEntropy`, `configProb_cutStubCount_le_eps_le`.

**Sources**: [van der Hofstad 2016](https://doi.org/10.1017/9781316779422), *Random Graphs and Complex Networks*; [Bollobás 2001](https://doi.org/10.1017/cbo9780511814068), *Random Graphs*; [Bollobás 1988](https://doi.org/10.1016/s0195-6698(88)80014-3), *The Isoperimetric Number of Random Regular Graphs*


### Random Stub-Count Configuration Models, Erased-Edge Loss, and Power-Law Order Statistics

`PaperLib.Probability.ConfigurationModel.Erased` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConfigurationModel/Erased.lean) · 48 public theorems · 20 definitions · 1,484 lines

Flags: 1 formalization caveat

Layer 3 formalization of $\mathrm{CM}_n(p)$ and $\mathrm{ECM}_n(p)$ on `Fin n` with i.i.d. stub counts from `p : PMF ℕ` conditioned on even total stub count: parity conditioning, two-stage and erased graph probabilities, stub sorting, erased-edge loss, and power-law order statistics.

**Main declarations**

- `iidStubMeasure`, `evenCondStubMeasure`, `cmProb`, `ecmProb`, `sortedEcmProb`, `orderStatEvent`, `tendsto_cmProb_erasedEdgeLoss_lt`, `tendsto_evenCondStubMeasure_orderStatEvent`.

**Sources**: [van der Hofstad 2016](https://doi.org/10.1017/9781316779422), *Random Graphs and Complex Networks*; [Janson, Łuczak & Ruciński 2000](https://doi.org/10.1002/9781118032718), *Random Graphs*; [Bollobás 1980](https://doi.org/10.1016/s0195-6698(80)80030-8), *A Probabilistic Proof of an Asymptotic Formula for the Number of Labelled Regular Graphs*


### Configuration Model Sequential Avoidance, MGF Domination, and BFS Exploration

`PaperLib.Probability.ConfigurationModel.Exploration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConfigurationModel/Exploration.lean) · 10 public theorems · 3 definitions · 887 lines

Flags: 1 formalization caveat

Sequential peeling probability bounds for $\mathbb{CM}(\mathbf{d})$: stub-pairing avoidance, binomial MGF domination, Chernoff upper tail, and subcritical BFS component exploration in $G(C)[W]$.

**Main declarations**

- `fixedPointFreeInvolution_prob_avoid_le`, `configProb_no_edge_between_le`, `fixedPointFreeInvolution_mgf_image_inter_le`, `configProb_mgf_stubs_to_subset_le`, `configProb_stubs_to_subset_ge_le`, `inducedComponentCard`, `configProb_induced_component_gt_le`.

**Sources**: [van der Hofstad 2016](https://doi.org/10.1017/9781316779422), *Random Graphs and Complex Networks*; [Janson, Łuczak & Ruciński 2000](https://doi.org/10.1002/9781118032718), *Random Graphs*; [Molloy & Reed 1995](https://doi.org/10.1002/rsa.3240060204), *A critical point for random graphs with a given degree sequence*; [Janson & Łuczak 2009](https://doi.org/10.1002/rsa.20231), *A new approach to the giant component problem*


### Giant Component Phase Transition in the Configuration Model

`PaperLib.Probability.ConfigurationModel.GiantComponent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConfigurationModel/GiantComponent.lean) · 60 public theorems · 27 definitions · 1,438 lines

Graduate textbook exposition of the Janson–Luczak giant component theorem in $\mathbb{CM}(d)$: multigraph valencies, component observables and reindexing equivariance, $p$-regular degree sequences, PGF calculus and extinction fixed-point uniqueness, the Janson–Luczak phase-transition theorem with vertex/edge corollaries, and base-case and sharpness theorems under standard Lean axioms.

**Main declarations**

- `Configuration.toGraph`, `Configuration.toGraphSimpleIso`, `Configuration.degree_toGraph`, `componentVertFinset`, `componentDegCount`, `componentStubSum`, `componentEdgeCount`, `Configuration.largestComponentVertices`, `Configuration.secondComponentVertices`, `Configuration.largestComponentOpt`, `Configuration.largestComponentDegVertices`, `Configuration.largestComponentEdges`, `Configuration.reindexVerts`.
- `degreeCount`, `IsRegularDegreeSeq`, `pmfMean`, `pmfPGF`, `pmfPGFDeriv`, `hasDerivAt_pmfPGF`, `continuousOn_pmfPGFDeriv`, `IsSupercriticalPMF`, `halfEdgeExtinction`, `TendstoInConfigProb`, `janson_luczak_giant_component`, `oneReg_giantComponent_baseCase`, `hubLeaves_not_tendstoInConfigProb_zero`.

**Sources**: [van der Hofstad 2016](https://doi.org/10.1017/9781316779422), *Random Graphs and Complex Networks*; [Janson, Łuczak & Ruciński 2000](https://doi.org/10.1002/9781118032718), *Random Graphs*; [Janson & Łuczak 2009](https://doi.org/10.1002/rsa.20231), *A new approach to the giant component problem*; [Molloy & Reed 1995](https://doi.org/10.1002/rsa.3240060204), *A critical point for random graphs with a given degree sequence*


