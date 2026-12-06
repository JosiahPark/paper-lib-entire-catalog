# Input Convex Network

Area `PaperLib.Optimization.InputConvexNetwork` of DeepMind's PaperLib: 9 modules, 448 public theorems, 111 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 59 | Input Convex Neural Networks, Big-$M$ ReLU Reformulations, and Orthant Projection |
| `Composition` | 48 | PICNN Epigraph Tightness and Composed Encoder–Decoder Input Convex Networks |
| `Epigraph` | 51 | Epigraph Reformulations and Optimality Tightness for Input Convex Neural Networks |
| `LayerConvexification` | 72 | Sequential Multi-Layer Networks, Partial Layer Convexification, and Architecture Bridges |
| `NonnegPenalty` | 39 | Coordinatewise Nonnegative-Weight Penalties and Cone Barriers |
| `Partial` | 72 | Partially Input Convex Neural Networks (PICNN Type I and Type II) |
| `Recurrent` | 49 | Input Convex Recurrent Neural Networks and Unrolled ReLU Epigraph Tightness |
| `Smooth` | 23 | Smooth Softplus Regularity, Spectral Curvature Bounds, and Gradient Lipschitzness |
| `UniversalApprox` | 35 | Universal Approximation of Continuous Convex Functions by ReLU FICNNs |

### Input Convex Neural Networks, Big-$M$ ReLU Reformulations, and Orthant Projection

`PaperLib.Optimization.InputConvexNetwork.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/InputConvexNetwork/Basic.lean) · 59 public theorems · 12 definitions · 897 lines

Optimization infrastructure for fully input convex neural networks (FICNNs), exact mixed-integer Big-$M$ reformulations of multilayer ReLU perceptrons (bridged directly to `TauCeti.Neuromanifold.MLPSpec`), and Euclidean projection onto the nonnegative orthant.

**Main declarations**

- **ReLU convexity and nonnegative matrix-vector helpers**: `Optimization.convexOn_relu`, `Optimization.convexOn_comp_monotone`, `Optimization.mulVec_mono_of_nonneg`, `Optimization.convexOn_mulVec`, `Optimization.convexOn_mulVec_add_affine`.
- **Fully input convex neural networks**: `Optimization.Ficnn`, `Optimization.Ficnn.evalHidden`, `Optimization.Ficnn.preAct`, `Optimization.Ficnn.evalHidden_eq_comp_preAct`, `Optimization.Ficnn.eval`, `Optimization.Ficnn.evalScalar`, `Optimization.Ficnn.totalHiddenNeurons`, `Optimization.Ficnn.IsNonnegWeights`, `Optimization.Ficnn.IsNonnegInputWeights`, `Optimization.Ficnn.IsSkipFree`, `Optimization.Ficnn.isNonnegInputWeights_of_isSkipFree`.
- **FICNN convexity, monotonicity, and composition**: `Optimization.Ficnn.convexOn_evalHidden`, `Optimization.Ficnn.convexOn_eval`, `Optimization.Ficnn.convexOn_eval_relu`, `Optimization.Ficnn.convexOn_evalScalar`, `Optimization.Ficnn.convexOn_evalScalar_relu`, `Optimization.Ficnn.monotone_evalHidden`, `Optimization.Ficnn.monotone_eval`, `Optimization.Ficnn.convexOn_eval_comp`.
- **Big-$M$ MILP ReLU reformulation on `TauCeti.Neuromanifold.MLPSpec`**: `Optimization.IsReluBigMNeuron`, `Optimization.IsReluBigMNeuron.eq_relu`, `Optimization.IsReluBigMNeuron.slack_eq_relu_neg`, `Optimization.exists_isReluBigMNeuron_of_bounds`, `Optimization.IsMlpBigMFeasible`, `Optimization.evalPrefix_eq_of_isMlpBigMFeasible`, `Optimization.eq_realize_of_isMlpBigMFeasible`, `Optimization.exists_isMlpBigMFeasible_of_bounds`, `Optimization.exists_isMlpBigMFeasible_iff`.
- **Nonnegative orthant Euclidean projection**: `Optimization.nonnegProj`, `Optimization.nonnegProj_nonneg`, `Optimization.nonnegProj_eq_self`, `Optimization.nonnegProj_idem`, `Optimization.nonnegProj_mono`, `Optimization.half_sum_sq_nonnegProj_add_le`, `Optimization.isMinOn_half_sum_sq_nonnegProj`, `Optimization.eq_nonnegProj_of_isMinOn_half_sum_sq`.
- **Nontrivial `Fin 2` witnesses**: `Optimization.exists_ficnn_isNonnegWeights_fin2`, `Optimization.exists_ficnn_not_isNonnegWeights_not_convex_fin2`, `Optimization.exists_ficnn_isNonnegInputWeights_fin2`, `Optimization.exists_ficnn_not_isNonnegInputWeights_fin2`, `Optimization.exists_ficnn_isSkipFree_fin2`, `Optimization.exists_ficnn_not_isSkipFree_fin2`, `Optimization.exists_isReluBigMNeuron_witness`, `Optimization.not_isReluBigMNeuron_fractional_witness`, `Optimization.exists_isMlpBigMFeasible_fin2`, `Optimization.not_isMlpBigMFeasible_fractional_fin2`.

**Literature-linked results**

- *theorem, exact match* — Proves ReLU convexity, nonnegative matrix-vector monotonicity, and global input convexity, monotonicity, and convex composition laws for Ficnn. (44 declarations; Amos, Xu & Kolter 2016; Boyd & Vandenberghe 2004)
- *theorem, close match* — Proves exact Big-M MILP ReLU soundness and completeness under valid activation bounds together with closest-point optimality of nonnegative orthant projection. (15 declarations; Tjeng, Xiao & Tedrake 2017; Fischetti & Jo 2018; Boyd & Vandenberghe 2004)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Amos, Xu & Kolter 2016](https://arxiv.org/abs/1609.07152), *Input Convex Neural Networks*; [Tjeng, Xiao & Tedrake 2017](https://arxiv.org/abs/1711.07356), *Evaluating Robustness of Neural Networks with Mixed Integer Programming*; [Fischetti & Jo 2018](https://doi.org/10.1007/s10601-018-9285-6), *Deep neural networks and mixed integer linear optimization*


### PICNN Epigraph Tightness and Composed Encoder–Decoder Input Convex Networks

`PaperLib.Optimization.InputConvexNetwork.Composition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/InputConvexNetwork/Composition.lean) · 48 public theorems · 10 definitions · 969 lines

Reusable optimization infrastructure extending the FICNN, ICRNN, and PICNN modules to:

1. **PICNN Type I & Type II LP and Softplus epigraph reformulations** and ICRNN scalar epigraph dominance (`PicnnGated.IsEpigraphFeasible`, `PicnnGated.IsActEpigraphFeasible`, `PicnnAdditive.IsEpigraphFeasible`, `PicnnAdditive.IsActEpigraphFeasible`, `Icrnn.isEpigraphDominated_evalScalar`), where the output-activation predicates forward transparently to the canonical `Optimization.Ficnn.IsActEpigraphFeasible` from `PaperLib.Optimization.InputConvexNetwork.Epigraph` via `toFicnn`, enabling direct plug-in to multi-surrogate tightness.
2. **Coordinatewise (vector-valued) epigraph dominance, affine pre-composition, and concatenation** (`IsVecEpigraphDominated`, `IsVecEpigraphDominated.comp`, `convex_precomp_epigraphSet`, `IsConcatEpigraph`, `isVecEpigraphDominated_concat`, `convex_concatEpigraphSet`), covering heterogeneous multi-branch encoders such as concatenated ICRNN + FICNN architectures.
3. **Composed encoder–decoder epigraph convexity and exactness** (`IsComposedEpigraph`, `convex_composedEpigraphSet`, `isEpigraphDominated_composed`, `composed_epigraph_tight_at_opt`, and skip-free PICNN Type I / Type II + `Real.softplus` specializations).
4. **Sharpness counterexample and nontrivial `Fin 2` witnesses**: an explicit `Fin 2` composition where a single negative skip connection in the decoder destroys both convexity of the composed map and lower-boundedness (tightness) of the coupled epigraph relaxation, together with positive and negative witnesses for all new predicates.

**Main declarations**

- **PICNN & ICRNN epigraph bridges**: `Optimization.PicnnGated.IsEpigraphFeasible`, `Optimization.PicnnGated.IsActEpigraphFeasible`, `Optimization.PicnnGated.convex_epigraphSet`, `Optimization.PicnnGated.isEpigraphDominated_evalScalar`, `Optimization.PicnnGated.epigraph_lp_tightness`, `Optimization.PicnnGated.softplus_epigraph_convex`, `Optimization.PicnnGated.isEpigraphDominated_softplus`, `Optimization.PicnnGated.softplus_epigraph_tight_at_opt`, `Optimization.PicnnAdditive.IsEpigraphFeasible`, `Optimization.PicnnAdditive.IsActEpigraphFeasible`, `Optimization.PicnnAdditive.convex_epigraphSet`, `Optimization.PicnnAdditive.isEpigraphDominated_evalScalar`, `Optimization.PicnnAdditive.epigraph_lp_tightness`, `Optimization.PicnnAdditive.softplus_epigraph_convex`, `Optimization.PicnnAdditive.isEpigraphDominated_softplus`, `Optimization.PicnnAdditive.softplus_epigraph_tight_at_opt`, `Optimization.Icrnn.isEpigraphDominated_evalScalar`.
- **Vector-valued epigraph dominance and concatenation**: `Optimization.IsVecEpigraphDominated`, `Optimization.IsVecEpigraphDominated.fwd_mem`, `Optimization.IsVecEpigraphDominated.le_of_epigraph`, `Optimization.Ficnn.isVecEpigraphDominated_eval`, `Optimization.Icrnn.isVecEpigraphDominated_eval`, `Optimization.IsVecEpigraphDominated.comp`, `Optimization.convex_precomp_epigraphSet`, `Optimization.IsConcatEpigraph`, `Optimization.isVecEpigraphDominated_concat`, `Optimization.convex_concatEpigraphSet`.
- **Composed encoder–decoder theorems**: `Optimization.IsComposedEpigraph`, `Optimization.convex_composedEpigraphSet`, `Optimization.isEpigraphDominated_composed`, `Optimization.composed_epigraph_tight_at_opt`, `Optimization.convex_composed_picnnGated_softplus_set`, `Optimization.isEpigraphDominated_composed_picnnGated_softplus`, `Optimization.convex_composed_picnnAdditive_softplus_set`, `Optimization.isEpigraphDominated_composed_picnnAdditive_softplus`.
- **Sharpness counterexample and `Fin 2` witnesses**: `Optimization.exists_neg_skip_decoder_breaks_convexity_and_tightness_fin2`, `Optimization.exists_isVecEpigraphDominated_fin2`, `Optimization.exists_not_isVecEpigraphDominated_fin2`, `Optimization.exists_isConcatEpigraph_and_not_fin2`, `Optimization.exists_isComposedEpigraph_and_not_fin2`, `Optimization.exists_picnn_epigraph_witnesses_fin2`.

**Literature-linked results**

- *theorem, close match* — Proves convexity and slack-tightening exactness at optimality for concatenated and encoder-decoder composed FICNN/PICNN/ICRNN epigraph relaxations, together with negative-skip sharpness counterexamples. (48 declarations; Amos, Xu & Kolter 2016; Chen, Shi & Zhang 2018; Boyd & Vandenberghe 2004)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Amos, Xu & Kolter 2016](https://arxiv.org/abs/1609.07152), *Input Convex Neural Networks*; [Chen, Shi & Zhang 2018](https://arxiv.org/abs/1805.11835), *Optimal Control Via Neural Networks: A Convex Approach*


### Epigraph Reformulations and Optimality Tightness for Input Convex Neural Networks

`PaperLib.Optimization.InputConvexNetwork.Epigraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/InputConvexNetwork/Epigraph.lean) · 51 public theorems · 10 definitions · 965 lines

Optimization infrastructure for exact epigraph relaxations of input convex neural networks (FICNNs) and general multi-surrogate composite objectives:

1. **Abstract multi-surrogate and single-surrogate epigraph tightness**: for any finite family of epigraph-dominated surrogates `IsEpigraphDominated` combined with an analytical term `g` and positive weights `lam r > 0`, every minimizer of the relaxed epigraph problem attains exact forward-pass outputs, yields a canonical tightened minimizer, projects onto an exact minimizer on `S`, and preserves infima unconditionally.
2. **FICNN ReLU LP epigraph reformulation**: linear hidden-layer epigraph inequalities `Ficnn.IsEpigraphHidden`, full LP feasibility `Ficnn.IsEpigraphFeasible`, exact ReLU equations `Ficnn.IsExactReluHidden`, convexity of the LP epigraph set, slack-tightening dominance under `Ficnn.IsNonnegWeights`, single-surrogate LP tightness, and multi-surrogate FICNN tightness.
3. **Convex monotone output activation epigraph and `Real.softplus`**: epigraph feasibility `Ficnn.IsActEpigraphFeasible`, convexity for convex `ψ`, dominance and binding optimality for monotone `ψ`, and the `Real.softplus` specialization (tightness of both Softplus and ReLU).
4. **Nontrivial `Fin 2` witnesses and sharpness counterexamples**: positive and negative witnesses for `IsEpigraphDominated`, `Ficnn.IsEpigraphFeasible`, `Ficnn.IsExactReluHidden`, and `Ficnn.IsActEpigraphFeasible Real.softplus`, together with explicit `Fin 2` counterexamples demonstrating sharpness of `Ficnn.IsNonnegWeights` and positivity of the weight `λ > 0`.

**Main declarations**

- **Abstract epigraph tightness**: `Optimization.IsEpigraphDominated`, `Optimization.IsEpigraphDominated.fwd_mem`, `Optimization.IsEpigraphDominated.le_of_epigraph`, `Optimization.multiSurrogate_epigraph_nonempty_iff`, `Optimization.multiSurrogate_epigraph_obj_le`, `Optimization.multiSurrogate_epigraph_bddBelow_iff`, `Optimization.multiSurrogate_epigraph_isMinOn_iff`, `Optimization.multiSurrogate_epigraph_tight_at_opt`, `Optimization.multiSurrogate_epigraph_sInf_eq`, `Optimization.singleSurrogate_epigraph_obj_le`, `Optimization.singleSurrogate_epigraph_isMinOn_iff`, `Optimization.singleSurrogate_epigraph_tight_at_opt`, `Optimization.singleSurrogate_epigraph_sInf_eq`.
- **FICNN ReLU LP epigraph reformulation**: `Optimization.Ficnn.HiddenState`, `Optimization.Ficnn.epigraphOutput`, `Optimization.Ficnn.epigraphOutput_evalHidden`, `Optimization.Ficnn.IsEpigraphHidden`, `Optimization.Ficnn.IsEpigraphFeasible`, `Optimization.Ficnn.IsExactReluHidden`, `Optimization.Ficnn.isExactReluHidden_evalHidden`, `Optimization.Ficnn.isExactReluHidden_iff_eq_evalHidden`, `Optimization.Ficnn.isEpigraphHidden_evalHidden`, `Optimization.Ficnn.isEpigraphFeasible_eval`, `Optimization.Ficnn.convex_epigraphSet`, `Optimization.Ficnn.evalHidden_le_of_isEpigraphHidden`, `Optimization.Ficnn.eval_le_of_isEpigraphFeasible`, `Optimization.Ficnn.isEpigraphDominated_evalScalar`, `Optimization.Ficnn.epigraph_lp_tightness`, `Optimization.Ficnn.epigraph_lp_isMinOn_iff`, `Optimization.Ficnn.epigraph_lp_sInf_eq`, `Optimization.Ficnn.multiSurrogate_lp_tightness`, `Optimization.Ficnn.multiSurrogate_lp_isMinOn_iff`.
- **Output activation epigraph and `Real.softplus`**: `Optimization.Ficnn.IsActEpigraphFeasible`, `Optimization.Ficnn.convex_actEpigraphSet`, `Optimization.Ficnn.isEpigraphDominated_act`, `Optimization.Ficnn.actEpigraph_tight_at_opt`, `Optimization.Ficnn.softplus_epigraph_convex`, `Optimization.Ficnn.isEpigraphDominated_softplus`, `Optimization.Ficnn.softplus_epigraph_tight_at_opt`.
- **Nontrivial `Fin 2` witnesses and sharpness counterexamples**: `Optimization.exists_isEpigraphDominated_fin2`, `Optimization.exists_not_isEpigraphDominated_fin2`, `Optimization.exists_ficnn_isEpigraphFeasible_fin2`, `Optimization.exists_ficnn_not_isEpigraphFeasible_fin2`, `Optimization.exists_ficnn_softplus_epigraph_witnesses_fin2`, `Optimization.exists_ficnn_epigraph_unbounded_of_neg_weight_fin2`, `Optimization.exists_ficnn_epigraph_unbounded_of_neg_coeff_fin2`.

**Literature-linked results**

- *theorem, close match* — Proves convexity of FICNN LP and Softplus epigraph sets and exact forward-pass attainment and infimum preservation at minimizers of single- and multi-surrogate epigraph relaxations. (51 declarations; Amos, Xu & Kolter 2016; Chen, Shi & Zhang 2018; Boyd & Vandenberghe 2004)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Amos, Xu & Kolter 2016](https://arxiv.org/abs/1609.07152), *Input Convex Neural Networks*; [Chen, Shi & Zhang 2018](https://arxiv.org/abs/1805.11835), *Optimal Control Via Neural Networks: A Convex Approach*


### Sequential Multi-Layer Networks, Partial Layer Convexification, and Architecture Bridges

`PaperLib.Optimization.InputConvexNetwork.LayerConvexification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/InputConvexNetwork/LayerConvexification.lean) · 72 public theorems · 20 definitions · 1,165 lines

Flags: 1 formalization caveat

Sequential multi-layer network (`Optimization.SeqNet`), partial layer convexification from any cutoff layer `l₀ : Fin (L + 1)`, canonical bridges to `TauCeti.Neuromanifold.MLPSpec` and skip-free `Optimization.Ficnn`, and concrete `Fin 2` convexity-separation witnesses:

1. **Sequential Multi-Layer Network (`Optimization.SeqNet`)**:
- `Optimization.SeqNet`, `evalPrefix`, `eval`, `IsNonnegFrom`, `IsNonneg`, `convexOn_evalPrefix`, `convexOn_eval`, `convexOn_eval_relu`.
2. **Partial Layer Convexification**:
- Suffix evaluation `evalPrefixFrom`, `tailEval`, forward decomposition `eval_eq_tailEval`, truncated suffix network `suffixWidth`, `suffixNet`, `isNonneg_suffixNet_iff`, `suffixAct`, `suffixNet_evalPrefix`, `suffixNet_eval`, and coordinatewise global convexity `convexOn_evalPrefixFrom`, `convexOn_tailEval_of_isNonnegFrom`.
- Flattened weight index correspondence `WeightIdx`, `weightVec`, `weightIndicesFrom`, `isNonnegFrom_iff_partialNonnegPenaltyL1_eq_zero`, `isNonnegFrom_iff_partialNonnegPenaltyL2_eq_zero`, `convexOn_tailEval_of_partialNonnegPenalty`, `convexOn_tailEval_of_partialNonnegPenaltyL2`, and `convexOn_tailEval_relu_of_partialNonnegPenalty`.
3. **Upstream `TauCeti.Neuromanifold.MLPSpec` & `Optimization.Ficnn` Bridges**:
- `Optimization.SeqNet.ofMLPParameters`, `Optimization.SeqNet.toMLPParameters`, `Optimization.SeqNet.equivMLPParameters`, `Optimization.SeqNet.ofMLPParameters_evalPrefix`, `Optimization.SeqNet.ofMLPParameters_eval`, `Optimization.SeqNet.mlpSpec_convexOn_tailEval_of_partialNonnegPenalty`.
- `Optimization.Ficnn.seqWidth`, `Optimization.Ficnn.seqAct`, `Optimization.Ficnn.toSeqNet`, `Optimization.Ficnn.toSeqNet_eval`, `Optimization.Ficnn.isNonnegFrom_one_toSeqNet`, `Optimization.Ficnn.isNonneg_toSeqNet`.
4. **Concrete `Fin 2` Partial Convexification Witnesses**:
- `Optimization.exists_seqNet_fin2_partial_convex_witness` and `Optimization.exists_seqNet_fin2_nonconvex_eval_partial_convex_witness`.

**Main declarations**

- `Optimization.SeqNet`, `Optimization.SeqNet.evalPrefix`, `Optimization.SeqNet.eval`, `Optimization.SeqNet.IsNonnegFrom`, `Optimization.SeqNet.IsNonneg`, `Optimization.SeqNet.convexOn_eval`.
- `Optimization.SeqNet.evalPrefixFrom`, `Optimization.SeqNet.tailEval`, `Optimization.SeqNet.eval_eq_tailEval`, `Optimization.SeqNet.suffixNet`, `Optimization.SeqNet.suffixNet_eval`, `Optimization.SeqNet.convexOn_tailEval_of_isNonnegFrom`, `Optimization.SeqNet.convexOn_tailEval_of_partialNonnegPenalty`, `Optimization.SeqNet.convexOn_tailEval_of_partialNonnegPenaltyL2`, `Optimization.SeqNet.convexOn_tailEval_relu_of_partialNonnegPenalty`.
- `Optimization.SeqNet.ofMLPParameters`, `Optimization.SeqNet.equivMLPParameters`, `Optimization.SeqNet.ofMLPParameters_eval`, `Optimization.SeqNet.mlpSpec_convexOn_tailEval_of_partialNonnegPenalty`.
- `Optimization.Ficnn.toSeqNet`, `Optimization.Ficnn.toSeqNet_eval`, `Optimization.Ficnn.isNonnegFrom_one_toSeqNet`, `Optimization.Ficnn.isNonneg_toSeqNet`.
- `Optimization.exists_seqNet_fin2_partial_convex_witness`, `Optimization.exists_seqNet_fin2_nonconvex_eval_partial_convex_witness`.

**Literature-linked results**

- *theorem, close match* — Proves coordinatewise tail convexity from any layer cutoff under nonnegative suffix weights or vanishing partial negative-part penalties. (72 declarations; Amos, Xu & Kolter 2016; Boyd & Vandenberghe 2004)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Amos, Xu & Kolter 2016](https://arxiv.org/abs/1609.07152), *Input Convex Neural Networks*; [Bach 2014](https://arxiv.org/abs/1412.8690), *Breaking the Curse of Dimensionality with Convex Neural Networks*


### Coordinatewise Nonnegative-Weight Penalties and Cone Barriers

`PaperLib.Optimization.InputConvexNetwork.NonnegPenalty` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/InputConvexNetwork/NonnegPenalty.lean) · 39 public theorems · 7 definitions · 413 lines

Coordinatewise $\ell_1$ and $\ell_2$ negative-weight regularizers and partial subset penalties on finite-dimensional parameter spaces:

1. **Full and partial negative-part penalties**:
- `Optimization.negPartL1`, `Optimization.negPartL2Sq`, `Optimization.negPartL2`, `Optimization.nonnegPenaltyL1`, `Optimization.nonnegPenaltyL2`, `Optimization.partialNonnegPenaltyL1`, and `Optimization.partialNonnegPenaltyL2`.
2. **Nonnegativity, cone indicator characterizations, convexity, and barrier divergence**:
- Exact nonnegative-orthant and subset-orthant characterizations (`negPartL1_eq_zero_iff`, `negPartL2Sq_eq_zero_iff`, `negPartL2_eq_zero_iff`, `nonnegPenaltyL1_eq_zero_iff`, `nonnegPenaltyL2_eq_zero_iff`, `partialNonnegPenaltyL1_eq_zero_iff`, `partialNonnegPenaltyL2_eq_zero_iff`).
- Global convexity (`convexOn_relu_neg`, `convexOn_negPartL1`, `convexOn_nonnegPenaltyL1`, `convexOn_partialNonnegPenaltyL1`, `convexOn_negPartL2Sq`, `convexOn_negPartL2` via the Euclidean `PiLp 2` triangle inequality, `convexOn_nonnegPenaltyL2`, `convexOn_partialNonnegPenaltyL2`).
- Exact barrier divergence as `γ → Filter.atTop` (`tendsto_nonnegPenaltyL1_atTop`, `tendsto_nonnegPenaltyL2_atTop`, `tendsto_partialNonnegPenaltyL1_atTop`, `tendsto_partialNonnegPenaltyL2_atTop`).

**Main declarations**

- `Optimization.negPartL1`, `Optimization.negPartL1_def`, `Optimization.negPartL1_nonneg`, `Optimization.negPartL1_eq_zero_iff`, `Optimization.negPartL1_pos_of_lt`.
- `Optimization.negPartL2Sq`, `Optimization.negPartL2Sq_def`, `Optimization.negPartL2Sq_nonneg`, `Optimization.negPartL2Sq_eq_zero_iff`, `Optimization.negPartL2Sq_pos_of_lt`.
- `Optimization.negPartL2`, `Optimization.negPartL2_def`, `Optimization.negPartL2_nonneg`, `Optimization.negPartL2_sq`, `Optimization.negPartL2_eq_zero_iff`, `Optimization.negPartL2_pos_of_lt`.
- `Optimization.nonnegPenaltyL1`, `Optimization.nonnegPenaltyL1_def`, `Optimization.nonnegPenaltyL1_nonneg`, `Optimization.nonnegPenaltyL1_eq_zero_iff`, `Optimization.nonnegPenaltyL2`, `Optimization.nonnegPenaltyL2_def`, `Optimization.nonnegPenaltyL2_nonneg`, `Optimization.nonnegPenaltyL2_eq_zero_iff`.
- `Optimization.partialNonnegPenaltyL1`, `Optimization.partialNonnegPenaltyL1_def`, `Optimization.partialNonnegPenaltyL1_nonneg`, `Optimization.partialNonnegPenaltyL1_univ`, `Optimization.partialNonnegPenaltyL1_eq_zero_iff`, `Optimization.partialNonnegPenaltyL2`, `Optimization.partialNonnegPenaltyL2_def`, `Optimization.partialNonnegPenaltyL2_nonneg`, `Optimization.partialNonnegPenaltyL2_univ`, `Optimization.partialNonnegPenaltyL2_eq_zero_iff`.
- `Optimization.convexOn_relu_neg`, `Optimization.convexOn_negPartL1`, `Optimization.convexOn_nonnegPenaltyL1`, `Optimization.convexOn_partialNonnegPenaltyL1`, `Optimization.convexOn_negPartL2Sq`, `Optimization.convexOn_negPartL2`, `Optimization.convexOn_nonnegPenaltyL2`, `Optimization.convexOn_partialNonnegPenaltyL2`.
- `Optimization.tendsto_nonnegPenaltyL1_atTop`, `Optimization.tendsto_nonnegPenaltyL2_atTop`, `Optimization.tendsto_partialNonnegPenaltyL1_atTop`, `Optimization.tendsto_partialNonnegPenaltyL2_atTop`.

**Literature-linked results**

- *theorem, close match* — Proves zero-locus orthant characterizations, global convexity of l1 and l2 negative-part penalties, and barrier divergence to infinity outside the nonnegative cone. (39 declarations; Boyd & Vandenberghe 2004; Bauschke & Combettes 2017; Amos, Xu & Kolter 2016)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Amos, Xu & Kolter 2016](https://arxiv.org/abs/1609.07152), *Input Convex Neural Networks*


### Partially Input Convex Neural Networks (PICNN Type I and Type II)

`PaperLib.Optimization.InputConvexNetwork.Partial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/InputConvexNetwork/Partial.lean) · 72 public theorems · 26 definitions · 951 lines

Reusable optimization infrastructure for partially input convex neural networks (PICNNs) with an unconstrained auxiliary feature stream `v^{(l)}` and an input-convex decision-variable stream `h^{(l)}`, covering both the gated architecture (Type I, `PicnnGated`) and the simplified additive architecture (Type II, `PicnnAdditive`), together with their exact fixed-auxiliary-input reductions to `Ficnn`.

**Main declarations**

- **Hadamard product and diagonal scaling**: `Optimization.hadamard`, `hadamard_one_right`, `hadamard_one_left`, `hadamard_comm`, `mulVec_hadamard_eq_mul_diagonal`, `mul_diagonal_nonneg`.
- **PICNN Type I (`PicnnGated`)**: `Optimization.PicnnGated`, `PicnnGated.evalAux`, `PicnnGated.evalFirstXGate`, `PicnnGated.evalInterHGate`, `PicnnGated.evalInterXGate`, `PicnnGated.evalHidden`, `PicnnGated.eval`, `PicnnGated.evalScalar`, `PicnnGated.IsNonnegWeights`, `PicnnGated.IsSkipFree`, `PicnnGated.IsNonnegFirstSkip`, `PicnnGated.toFicnn`, `PicnnGated.evalHidden_eq_toFicnn`, `PicnnGated.eval_eq_toFicnn`, `PicnnGated.evalScalar_eq_toFicnn`, `PicnnGated.totalHiddenNeurons_toFicnn`, `PicnnGated.isNonnegWeights_toFicnn`, `PicnnGated.isSkipFree_toFicnn`, `PicnnGated.isNonnegInputWeights_toFicnn`, `PicnnGated.convexOn_evalHidden`, `PicnnGated.convexOn_eval`, `PicnnGated.convexOn_eval_relu`, `PicnnGated.convexOn_evalScalar`, `PicnnGated.convexOn_evalScalar_relu`, `PicnnGated.monotone_eval_of_isSkipFree`, `PicnnGated.convexOn_eval_comp_of_isSkipFree`.
- **PICNN Type II (`PicnnAdditive`)**: `Optimization.PicnnAdditive`, `PicnnAdditive.evalAux`, `PicnnAdditive.evalHidden`, `PicnnAdditive.eval`, `PicnnAdditive.evalScalar`, `PicnnAdditive.IsNonnegWeights`, `PicnnAdditive.IsSkipFree`, `PicnnAdditive.IsNonnegFirstSkip`, `PicnnAdditive.toPicnnGated`, `PicnnAdditive.eval_eq_toPicnnGated`, `PicnnAdditive.toFicnn`, `PicnnAdditive.evalHidden_eq_toFicnn`, `PicnnAdditive.eval_eq_toFicnn`, `PicnnAdditive.evalScalar_eq_toFicnn`, `PicnnAdditive.totalHiddenNeurons_toFicnn`, `PicnnAdditive.isNonnegWeights_toFicnn`, `PicnnAdditive.isSkipFree_toFicnn`, `PicnnAdditive.isNonnegInputWeights_toFicnn`, `PicnnAdditive.convexOn_evalHidden`, `PicnnAdditive.convexOn_eval`, `PicnnAdditive.convexOn_eval_relu`, `PicnnAdditive.convexOn_evalScalar`, `PicnnAdditive.convexOn_evalScalar_relu`, `PicnnAdditive.monotone_eval_of_isSkipFree`, `PicnnAdditive.convexOn_eval_comp_of_isSkipFree`.
- **Nontrivial `Fin 2` witnesses**: `exists_picnnGated_isNonnegWeights_fin2`, `exists_picnnGated_not_isNonnegWeights_fin2`, `exists_picnnGated_isSkipFree_and_not_fin2`, `exists_picnnGated_isNonnegFirstSkip_and_not_fin2`, `exists_picnnAdditive_isNonnegWeights_fin2`, `exists_picnnAdditive_not_isNonnegWeights_fin2`, `exists_picnnAdditive_isSkipFree_and_not_fin2`, `exists_picnnAdditive_isNonnegFirstSkip_and_not_fin2`, `exists_picnn_convex_in_x_not_convex_in_y_fin2`, `exists_picnnGated_neg_gate_not_convex_fin2`.

**Literature-linked results**

- *theorem, close match* — Proves exact forward equivalence with fixed-auxiliary Ficnn reductions and partial input convexity, monotonicity, and composition laws for Type I and Type II PICNNs. (72 declarations; Amos, Xu & Kolter 2016; Makkuva, Taghvaei, Oh & Lee 2019)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Amos, Xu & Kolter 2016](https://arxiv.org/abs/1609.07152), *Input Convex Neural Networks*; [Makkuva, Taghvaei, Oh & Lee 2019](https://arxiv.org/abs/1908.10962), *Optimal transport mapping via input convex neural networks*


### Input Convex Recurrent Neural Networks and Unrolled ReLU Epigraph Tightness

`PaperLib.Optimization.InputConvexNetwork.Recurrent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/InputConvexNetwork/Recurrent.lean) · 49 public theorems · 15 definitions · 892 lines

Reusable optimization infrastructure for many-to-one input convex recurrent neural networks (ICRNNs): architectural definition with unconstrained input and skip weights, recursive state evaluation, global input convexity and monotonicity, unrolled ReLU linear programming (LP) epigraph reformulation, slack-tightening optimality exactness (including additive analytical objective terms), and nontrivial `Fin 2` witnesses.

**Main declarations**

- **Many-to-one ICRNN architecture**: `Optimization.Icrnn`, `Optimization.Icrnn.evalState`, `Optimization.Icrnn.eval`, `Optimization.Icrnn.evalScalar`, `Optimization.Icrnn.epigraphVarCount`, `Optimization.Icrnn.epigraphIneqCount`, `Optimization.Icrnn.IsNonnegWeights`, `Optimization.Icrnn.IsNonnegInputWeights`.
- **ICRNN convexity, monotonicity, and composition**: `Optimization.Icrnn.convexOn_evalState`, `Optimization.Icrnn.convexOn_eval`, `Optimization.Icrnn.convexOn_eval_relu`, `Optimization.Icrnn.convexOn_evalScalar`, `Optimization.Icrnn.convexOn_evalScalar_relu`, `Optimization.Icrnn.monotone_evalState`, `Optimization.Icrnn.monotone_eval`, `Optimization.Icrnn.convexOn_eval_comp`.
- **Unrolled ReLU LP epigraph reformulation and tightness**: `Optimization.Icrnn.epigraphOutput`, `Optimization.Icrnn.IsEpigraphState`, `Optimization.Icrnn.IsEpigraphFeasible`, `Optimization.Icrnn.IsExactReluState`, `Optimization.Icrnn.epigraphSet`, `Optimization.Icrnn.isExactReluState_evalState`, `Optimization.Icrnn.isExactReluState_iff_eq_evalState`, `Optimization.Icrnn.isEpigraphState_evalState`, `Optimization.Icrnn.isEpigraphFeasible_eval`, `Optimization.Icrnn.convex_epigraphSet`, `Optimization.Icrnn.evalState_le_of_isEpigraphState`, `Optimization.Icrnn.eval_le_of_isEpigraphFeasible`, `Optimization.Icrnn.evalScalar_le_of_isEpigraphFeasible`, `Optimization.Icrnn.epigraph_lp_tightness_add`, `Optimization.Icrnn.epigraph_lp_tightness`, `Optimization.Icrnn.epigraph_lp_isMinOn_add_iff`, `Optimization.Icrnn.epigraph_lp_isMinOn_iff`, `Optimization.Icrnn.epigraph_lp_exists_isMinOn_iff`.
- **Nontrivial `Fin 2` witnesses**: `Optimization.exists_icrnn_isNonnegWeights_fin2`, `Optimization.exists_icrnn_not_isNonnegWeights_not_convex_fin2`, `Optimization.exists_icrnn_isNonnegInputWeights_fin2`, `Optimization.exists_icrnn_not_isNonnegInputWeights_fin2`, `Optimization.exists_icrnn_isEpigraphFeasible_fin2`, `Optimization.exists_icrnn_not_isEpigraphFeasible_fin2`.

**Literature-linked results**

- *theorem, close match* — Proves global input convexity and monotonicity of Icrnn rollouts and exactness of unrolled ReLU LP epigraph relaxations under nonnegative state-transition and output weights. (49 declarations; Chen, Shi & Zhang 2018; Amos, Xu & Kolter 2016; Boyd & Vandenberghe 2004)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Chen, Shi & Zhang 2018](https://arxiv.org/abs/1805.11835), *Optimal Control Via Neural Networks: A Convex Approach*; [Amos, Xu & Kolter 2016](https://arxiv.org/abs/1609.07152), *Input Convex Neural Networks*


### Smooth Softplus Regularity, Spectral Curvature Bounds, and Gradient Lipschitzness

`PaperLib.Optimization.InputConvexNetwork.Smooth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/InputConvexNetwork/Smooth.lean) · 23 public theorems · 8 definitions · 878 lines

This module establishes global $C^\infty$ regularity, global convexity, explicit recursive spectral-norm Jacobian and Hessian bounds, and global gradient Lipschitz constants for Softplus-activated fully input convex neural networks (`Optimization.Ficnn`) on `EuclideanSpace ℝ (Fin nIn)`:

1. **Smoothness and convexity of Softplus FICNNs**: every hidden pre-activation `WithLp.toLp 2 (net.preAct Real.softplus x.ofLp l)`, hidden activation `WithLp.toLp 2 (net.evalHidden Real.softplus x.ofLp l)`, and scalar output `net.evalScalar Real.softplus x.ofLp` is `ContDiff ℝ ∞`, and `net.IsNonnegWeights` implies global convexity of the scalar output on `EuclideanSpace ℝ (Fin nIn)`.
2. **Recursive spectral-norm Jacobian and Hessian bounds**: `Ficnn.jacobianBound`, `Ficnn.hessianBound`, and `Ficnn.softplusLipschitzBound` defined inductively using the Euclidean $\ell^2$ matrix operator norm (`Matrix.Norms.L2Operator`).
3. **Derivative bounds and global gradient Lipschitzness**: uniform operator-norm bounds on the first Fréchet derivatives of hidden pre-activations and activations (`Ficnn.opNorm_fderiv_preAct_softplus_le`, `Ficnn.opNorm_fderiv_evalHidden_softplus_le`), inductive bilinear bounds on the second derivative of hidden layers (`Ficnn.norm_sndFDeriv_evalHidden_softplus_le`), scalar output Hessian bound (`Ficnn.abs_sndFDeriv_evalScalar_softplus_le`), operator-norm bound on `fderiv ℝ (gradient ...)` (`Ficnn.opNorm_fderiv_gradient_evalScalar_softplus_le`), and global `LipschitzWith` regularity of the gradient (`Ficnn.lipschitzWith_gradient_evalScalar_softplus`).
4. **Nontrivial witnesses and curvature sharpness**: a concrete two-hidden-layer `Ficnn (k := 1) 2 1 (fun _ ↦ 2)` witness with nonnegative nonzero weights, convexity, positive `softplusLipschitzBound`, and gradient Lipschitzness; a 1D sharpness witness attaining `‖w_Y‖ * H_Y = 1 / 4` at `0` (`deriv (deriv Real.softplus) 0 = 1 / 4`); and a negative-weight `Fin 2` witness showing that `IsNonnegWeights` is essential for convexity while gradient Lipschitzness persists unconditionally.

**Main declarations**

- **Smoothness and convexity**: `Optimization.Ficnn.contDiff_preAct_softplus`, `Optimization.Ficnn.contDiff_evalHidden_softplus`, `Optimization.Ficnn.contDiff_evalScalar_softplus`, `Optimization.Ficnn.convexOn_evalScalar_softplus`.
- **Spectral-norm Jacobian and Hessian bounds**: `Optimization.Ficnn.jacobianBound`, `Optimization.Ficnn.jacobianBound_def`, `Optimization.Ficnn.jacobianBound_zero`, `Optimization.Ficnn.jacobianBound_succ`, `Optimization.Ficnn.jacobianBound_nonneg`, `Optimization.Ficnn.hessianBound`, `Optimization.Ficnn.hessianBound_def`, `Optimization.Ficnn.hessianBound_zero`, `Optimization.Ficnn.hessianBound_succ`, `Optimization.Ficnn.hessianBound_nonneg`, `Optimization.Ficnn.softplusLipschitzBound`, `Optimization.Ficnn.softplusLipschitzBound_def`, `Optimization.Ficnn.softplusLipschitzBound_nonneg`.
- **Derivative bounds and gradient Lipschitzness**: `Optimization.Ficnn.opNorm_fderiv_preAct_softplus_le`, `Optimization.Ficnn.opNorm_fderiv_evalHidden_softplus_le`, `Optimization.Ficnn.norm_sndFDeriv_evalHidden_softplus_le`, `Optimization.Ficnn.abs_sndFDeriv_evalScalar_softplus_le`, `Optimization.Ficnn.opNorm_fderiv_gradient_evalScalar_softplus_le`, `Optimization.Ficnn.lipschitzWith_gradient_evalScalar_softplus`.
- **Nontrivial witnesses and sharpness**: `Optimization.exists_ficnn_softplus_lipschitz_grad_fin2`, `Optimization.exists_ficnn_softplus_curvature_sharpness`, `Optimization.exists_ficnn_not_isNonnegWeights_softplus_not_convex_fin2`.

**Literature-linked results**

- *theorem, close match* — Proves C^infinity smoothness, global convexity, recursive operator-norm first- and second-derivative bounds, and global gradient Lipschitz continuity for Softplus-activated FICNNs. (23 declarations; Amos, Xu & Kolter 2016; Boyd & Vandenberghe 2004; Horn & Johnson 2012)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Amos, Xu & Kolter 2016](https://arxiv.org/abs/1609.07152), *Input Convex Neural Networks*


### Universal Approximation of Continuous Convex Functions by ReLU FICNNs

`PaperLib.Optimization.InputConvexNetwork.UniversalApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/InputConvexNetwork/UniversalApprox.lean) · 35 public theorems · 3 definitions · 891 lines

Reusable optimization and approximation theory for fully input convex neural networks (`Ficnn`), establishing exact finite max-affine representation, the Chen–Shi–Zhang universal approximation theorem (and converse convexity/continuity characterization) for scalar and vector-valued continuous convex maps, and quantitative Jensen sharpness barriers:

1. **Forward continuity and exact max-affine representation**: every `Ficnn` with continuous scalar activation is continuous (`Ficnn.continuous_eval`, `Ficnn.continuous_evalScalar`), and any finite coordinatewise maximum of affine functions on `Fin nIn → ℝ` is realized identically on all of `Fin nIn → ℝ` by an explicit uniform-width-`nOut` ReLU `Ficnn` (`Ficnn.ofMaxAffine`, `Ficnn.ofMaxAffineScalar`) with nonnegative inter-layer and output weights (`IsNonnegWeights`).
2. **Strict affine support via epigraph Hahn–Banach separation**: on any closed convex subset `K ⊆ Fin nIn → ℝ`, a convex lower-semicontinuous function admits at every `x₀ ∈ K` and `ε > 0` a strict affine minorant `x ↦ a ⬝ᵥ x + c < f x` on `K` exceeding `f x₀ - ε / 2` at `x₀` (`exists_affine_strict_lt_of_convexOn_closed`, `exists_affine_strict_lt_of_convexOn_compact`).
3. **Scalar and vector-valued universal approximation and characterization**:
- On compact convex `K`, every continuous convex scalar `f` can be strictly under-approximated within `ε` by a width-`1` nonnegative-weight ReLU `Ficnn` (`exists_ficnn_width_one_lt_and_abs_sub_lt_of_convexOn_compact`, `exists_ficnn_abs_sub_lt_of_convexOn_compact`), and uniform approximability by nonnegative-weight ReLU `Ficnn`s holds if and only if `ConvexOn ℝ K f ∧ ContinuousOn f K` (`forall_exists_ficnn_abs_sub_lt_iff`).
- Every globally convex `f` on `Fin nIn → ℝ` is automatically continuous and uniformly approximable on any arbitrary (not necessarily convex) compact set `K` (`exists_ficnn_abs_sub_lt_of_convexOn_univ_compact`).
- Vector-valued maps with convex coordinates admit simultaneous coordinatewise, `ℓ^∞`, and Euclidean `ℓ²` uniform approximation by a single uniform-width-`nOut` nonnegative-weight ReLU `Ficnn` (`exists_ficnn_eval_norm_sub_lt_of_convexOn_compact`, `exists_ficnn_eval_norm_sub_lt_of_convexOn_univ_compact`).
4. **Quantitative Jensen sharpness and concrete witnesses**: general three-point and supremum Jensen defect lower bounds (`le_max_abs_sub_of_convexOn`, `exists_mem_le_abs_sub_of_convexOn`, `le_sup_abs_sub_of_convexOn`), the sharp minimax `1 / 2` approximation barrier for `x ↦ -(x 0) ^ 2` on `[-1, 1]` (`exists_mem_half_le_abs_evalScalar_sub_neg_sq`, `not_exists_ficnn_approx_neg_sq`, `exists_ficnn_abs_sub_neg_sq_le_half`), and an exact global width-`1` ReLU `Ficnn` representation of the `ℓ¹` norm on `ℝ²` (`exists_ficnn_exact_l1_norm_fin2`).

**Main declarations**

- **Forward continuity and exact max-affine `Ficnn` construction**: `Optimization.Ficnn.continuous_evalHidden`, `Optimization.Ficnn.continuous_eval`, `Optimization.Ficnn.continuous_evalScalar`, `Optimization.Ficnn.continuous_eval_relu`, `Optimization.Ficnn.continuous_evalScalar_relu`, `Optimization.relu_sub_add_eq_max`, `Optimization.maxAffineHiddenDepth`, `Optimization.Ficnn.ofMaxAffine`, `Optimization.Ficnn.isNonnegWeights_ofMaxAffine`, `Optimization.Ficnn.totalHiddenNeurons_ofMaxAffine`, `Optimization.Ficnn.eval_ofMaxAffine_relu`, `Optimization.Ficnn.ofMaxAffineScalar`, `Optimization.Ficnn.isNonnegWeights_ofMaxAffineScalar`, `Optimization.Ficnn.totalHiddenNeurons_ofMaxAffineScalar`, `Optimization.Ficnn.evalScalar_ofMaxAffineScalar_relu`, `Optimization.exists_ficnn_eval_eq_finset_sup_affine`, `Optimization.exists_ficnn_evalScalar_eq_finset_sup_affine`.
- **Epigraph separation and universal approximation**: `Optimization.exists_affine_strict_lt_of_convexOn_closed`, `Optimization.exists_affine_strict_lt_of_convexOn_compact`, `Optimization.exists_ficnn_width_one_lt_and_abs_sub_lt_of_convexOn_compact`, `Optimization.exists_ficnn_abs_sub_lt_of_convexOn_compact`, `Optimization.convexOn_and_continuousOn_of_forall_exists_ficnn`, `Optimization.forall_exists_ficnn_abs_sub_lt_iff`, `Optimization.exists_ficnn_abs_sub_lt_of_convexOn_univ_compact`, `Optimization.exists_ficnn_eval_norm_sub_lt_of_convexOn_compact`, `Optimization.exists_ficnn_eval_norm_sub_lt_of_convexOn_univ_compact`.
- **Quantitative Jensen lower bounds and sharpness witnesses**: `Optimization.le_max_abs_sub_of_convexOn`, `Optimization.exists_mem_le_abs_sub_of_convexOn`, `Optimization.le_sup_abs_sub_of_convexOn`, `Optimization.exists_mem_half_le_abs_evalScalar_sub_neg_sq`, `Optimization.not_exists_ficnn_approx_neg_sq`, `Optimization.exists_ficnn_abs_sub_neg_sq_le_half`, `Optimization.exists_ficnn_exact_l1_norm_fin2`.

**Literature-linked results**

- *theorem, exact match* — Proves exact max-affine realization by nonnegative-weight ReLU FICNNs and the Chen-Shi-Zhang uniform universal approximation theorem and convexity/continuity characterization on compact convex sets. (35 declarations; Chen, Shi & Zhang 2018; Amos, Xu & Kolter 2016; Rockafellar 1970)

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Chen, Shi & Zhang 2018](https://arxiv.org/abs/1805.11835), *Optimal Control Via Neural Networks: A Convex Approach*; [Amos, Xu & Kolter 2016](https://arxiv.org/abs/1609.07152), *Input Convex Neural Networks*


