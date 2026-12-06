# Support Vector Machine

Area `PaperLib.Optimization.SupportVectorMachine` of DeepMind's PaperLib: 1 modules, 98 public theorems, 20 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 98 | Binary and Multi-Class Support Vector Machines in Inner Product Feature Spaces |

### Binary and Multi-Class Support Vector Machines in Inner Product Feature Spaces

`PaperLib.Optimization.SupportVectorMachine.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SupportVectorMachine/Basic.lean) · 98 public theorems · 20 definitions · 1,025 lines

Flags: 1 formalization caveat

Coordinate-free, dimension-independent mathematical foundations of binary and multi-class Support Vector Machines (SVMs; Boser, Guyon, and Vapnik 1992; Cortes and Vapnik 1995) over arbitrary real inner product feature spaces `H` (requiring zero finite-dimensionality or completeness hypotheses on `H`) and finite sample and class index types `ι` and `κ`:

1. **Hinge loss & minimal margin slacks**: `hingeLoss`, nonnegativity, affine lower bound, zero locus (`1 ≤ m`), positivity locus (`m < 1`), affine branch (`m ≤ 1`), antitonicity, perturbation subadditivity, `LipschitzWith 1`, continuity, convexity on `ℝ`, minimal slack `hingeSlack`, and epigraph variational characterization (`isLeast_hingeSlack`).
2. **Soft-margin binary & kernel-feature SVM primal program**: linear decision score `svmScore` (built directly on `PaperLib.Optimization.svrLinearPredictor`), binary sign classifier `svmBinaryPredict`, slack feasibility `IsSVMPrimalFeasible` / `svmPrimalFeasibleSet` (nonemptiness, closedness, and convexity), slack objective `svmPrimalSlackObj` and unconstrained hinge-loss objective `svmPrimalObj`, joint convexity via `PaperLib.Optimization.half_norm_combo_sq_eq`, exact variational equivalence for `0 ≤ C` (`isMinOn_svmPrimalObj_iff_svmPrimalSlackObj`), uniqueness of the optimal hyperplane normal `w*` via `PaperLib.Optimization.strictConvexOn_half_norm_sq` (`eq_fst_of_isMinOn_svmPrimalObj`), and kernel-feature Gram/representer identities.
3. **Hard-margin linear separability & geometric margin**: `IsLinearlySeparableWithMargin`, zero hinge loss, exact binary prediction (`svmBinaryPredict w b (x i) = y i`), signed geometric margin lower bound (`1 / ‖w‖ ≤ y i * svmScore w b (x i) / ‖w‖`), nonvanishing normal `w ≠ 0` and inter-class distance bound `1 / ‖w‖ ≤ (1 / 2) * ‖x i - x j‖` when both classes are represented, and exact single-class characterization when `w = 0`.
4. **Multi-class one-vs-rest SVM, empirical accuracy & concrete witnesses**: class-conditional score `svmClassScore`, one-vs-rest binary encoding `svmOvRTarget` and primal objective `svmOvRPrimalObj` (joint convexity, componentwise optimality equivalence, and weight uniqueness), winner-takes-all prediction `svmOvRPredict`, empirical accuracy `classificationAccuracy` (`0 ≤ acc ≤ 1`, unit-accuracy characterization for `[Nonempty ι]`, and unit accuracy under margin separation), and concrete `Fin 2` / `EuclideanSpace ℝ (Fin 2)` hard-margin, active soft-margin, and non-separable witnesses.

**Main declarations**

- `Optimization.hingeLoss`, `Optimization.hingeSlack`, `Optimization.hingeLoss_nonneg`, `Optimization.hingeLoss_eq_zero_iff`, `Optimization.hingeLoss_of_le_one`, `Optimization.antitone_hingeLoss`, `Optimization.lipschitzWith_hingeLoss`, `Optimization.continuous_hingeLoss`, `Optimization.convexOn_hingeLoss`, `Optimization.hingeLoss_le_of_slack`, `Optimization.hingeLoss_le_iff_exists_slack`, `Optimization.isLeast_hingeSlack`.
- `Optimization.svmScore`, `Optimization.svmBinaryPredict`, `Optimization.IsSVMPrimalFeasible`, `Optimization.svmPrimalFeasibleSet`, `Optimization.svmPrimalSlackObj`, `Optimization.svmPrimalObj`, `Optimization.convex_svmPrimalFeasibleSet`, `Optimization.isClosed_svmPrimalFeasibleSet`, `Optimization.convexOn_svmPrimalObj`, `Optimization.convexOn_svmPrimalSlackObj`, `Optimization.isMinOn_svmPrimalObj_iff_svmPrimalSlackObj`, `Optimization.eq_fst_of_isMinOn_svmPrimalObj`, `Optimization.eq_fst_of_isMinOn_svmPrimalSlackObj`, `Optimization.svmKernelWeight`, `Optimization.svrLinearPredictor_svmKernelWeight`, `Optimization.norm_svmKernelWeight_sq`, `Optimization.posSemidef_svmKernelGram_of_inner_eq`.
- `Optimization.IsLinearlySeparableWithMargin`, `Optimization.IsLinearlySeparableWithMargin.predict_eq`, `Optimization.IsLinearlySeparableWithMargin.inv_norm_le_signed_dist`, `Optimization.IsLinearlySeparableWithMargin.ne_zero`, `Optimization.IsLinearlySeparableWithMargin.ne_zero_of_ne`, `Optimization.IsLinearlySeparableWithMargin.margin_le_half_dist`, `Optimization.IsLinearlySeparableWithMargin.all_labels_eq_of_eq_zero`.
- `Optimization.svmClassScore`, `Optimization.svmOvRTarget`, `Optimization.svmOvRPrimalObj`, `Optimization.convexOn_svmOvRPrimalObj`, `Optimization.isMinOn_svmOvRPrimalObj_iff`, `Optimization.eq_fst_of_isMinOn_svmOvRPrimalObj`, `Optimization.IsSVMClassWinner`, `Optimization.svmOvRPredict`, `Optimization.classificationAccuracy`, `Optimization.classificationAccuracy_nonneg`, `Optimization.classificationAccuracy_le_one`, `Optimization.classificationAccuracy_eq_one_iff`, `Optimization.exists_hardMargin_svm_witness_fin2`, `Optimization.exists_softMargin_svm_witness_fin2`, `Optimization.exists_nonseparable_svm_witness_fin3`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in SupportVectorMachine.Basic (Binary and Multi-Class Support Vector Machines in Inner Product Feature Spaces). (15 declarations; Crammer & Singer 2002; Smola & Schölkopf 2004; Rockafellar 1970)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SupportVectorMachine.Basic (Binary and Multi-Class Support Vector Machines in Inner Product Feature Spaces). (15 declarations; Crammer & Singer 2002; Smola & Schölkopf 2004; Rockafellar 1970)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SupportVectorMachine.Basic (Binary and Multi-Class Support Vector Machines in Inner Product Feature Spaces). (15 declarations; Crammer & Singer 2002; Smola & Schölkopf 2004; Rockafellar 1970)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SupportVectorMachine.Basic (Binary and Multi-Class Support Vector Machines in Inner Product Feature Spaces). (15 declarations; Crammer & Singer 2002; Smola & Schölkopf 2004; Rockafellar 1970)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SupportVectorMachine.Basic (Binary and Multi-Class Support Vector Machines in Inner Product Feature Spaces). (15 declarations; Crammer & Singer 2002; Smola & Schölkopf 2004; Rockafellar 1970)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SupportVectorMachine.Basic (Binary and Multi-Class Support Vector Machines in Inner Product Feature Spaces). (15 declarations; Crammer & Singer 2002; Smola & Schölkopf 2004; Rockafellar 1970)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SupportVectorMachine.Basic (Binary and Multi-Class Support Vector Machines in Inner Product Feature Spaces). (8 declarations; Crammer & Singer 2002; Smola & Schölkopf 2004; Rockafellar 1970)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Suykens, Van Gestel, De Brabanter et al. 2002](https://doi.org/10.1142/9789812776655), *Least Squares Support Vector Machines*; [Crammer & Singer 2002](https://doi.org/10.5555/944790.944813), *On the algorithmic implementation of multiclass kernel-based vector machines*; [Smola & Schölkopf 2004](https://doi.org/10.1023/b:stco.0000035301.49549.88), *A tutorial on support vector regression*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


