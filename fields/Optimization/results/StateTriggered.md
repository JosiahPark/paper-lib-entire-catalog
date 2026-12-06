# State Triggered

Area `PaperLib.Optimization.StateTriggered` of DeepMind's PaperLib: 1 modules, 83 public theorems, 12 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `StateTriggered` | 83 | State-Triggered Constraints and Sigmoid Homotopy Approximations |

### State-Triggered Constraints and Sigmoid Homotopy Approximations

`PaperLib.Optimization.StateTriggered` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/StateTriggered.lean) · 83 public theorems · 12 definitions · 1,022 lines

Flags: 1 formalization caveat

Reusable Layer 3 optimization infrastructure for scalar and compound Boolean state-triggered constraints (STCs), Big-$M$ mixed-integer switching formulations, and smooth RASHS/CSC sigmoid homotopy approximations over finite index sets:

- **Scalar state-triggered constraints**: trigger-implication (`Optimization.IsTriggeredImplies`), slack (`Optimization.IsSlackSTC`), and slack-free minimum (`Optimization.IsMinSTC`) formulations, their three-way equivalence, and strict inclusion over the bidirectional complementarity constraint (`Optimization.BidirectionalLCP`).
- **Compound Boolean STCs**: exact continuous product, sum, sum-of-squares, slack, and extremal characterizations of `Optimization.IsAndAndSTC`, `Optimization.IsOrAndSTC`, `Optimization.IsAndOrSTC`, and `Optimization.IsOrOrSTC`.
- **Big-$M$ mixed-integer switching**: `Optimization.IsMipTriggered`, unconditional soundness for `AND-AND` switching, exact equivalence under box bounds `|q i| ≤ M` and `|c j| ≤ M`, and sharpness counterexamples when either bound fails even for `0 < M`.
- **Smooth sigmoid homotopies and normalized weights**: `Optimization.rashsSigmoid`, `Optimization.cscSigmoid`, the doubling identity `cscSigmoid q κ = rashsSigmoid q (2 * κ)`, strict `(0, 1)` bounds, zero-boundary evaluations, pointwise limits as `κ → +∞`, and convex-combination well-definedness of `Optimization.normalizedSigmoidWeight` in `convexHull ℝ (Set.range v)`.

**Main declarations**

- `Optimization.IsTriggeredImplies`, `Optimization.IsSlackSTC`, `Optimization.IsMinSTC`, `Optimization.BidirectionalLCP`, `Optimization.isTriggeredImplies_iff_isSlackSTC`, `Optimization.isTriggeredImplies_iff_isMinSTC`, `Optimization.bidirectionalLCP_imp_isTriggeredImplies`, `Optimization.exists_isTriggeredImplies_not_bidirectionalLCP`.
- `Optimization.IsAndAndSTC`, `Optimization.IsOrAndSTC`, `Optimization.IsAndOrSTC`, `Optimization.IsOrOrSTC`, `Optimization.isAndAndSTC_iff_prod_min_mul`, `Optimization.isAndAndSTC_iff_min_sup'_mul`, `Optimization.isOrAndSTC_iff_sum_min_mul`, `Optimization.isOrAndSTC_iff_min_inf'_mul`, `Optimization.isAndOrSTC_iff_prod_min_mul_prod`, `Optimization.isAndOrSTC_iff_min_sup'_mul_inf'_abs`, `Optimization.isOrOrSTC_iff_sum_min_mul_prod`, `Optimization.isOrOrSTC_iff_min_inf'_mul_inf'_abs`.
- `Optimization.IsMipTriggered`, `Optimization.IsMipTriggered.isAndAndSTC`, `Optimization.IsAndAndSTC.exists_isMipTriggered`, `Optimization.isAndAndSTC_iff_exists_isMipTriggered`.
- `Optimization.rashsSigmoid`, `Optimization.cscSigmoid`, `Optimization.normalizedSigmoidWeight`, `Optimization.cscSigmoid_eq_rashsSigmoid_two_mul`, `Optimization.rashsSigmoid_pos`, `Optimization.rashsSigmoid_lt_one`, `Optimization.rashsSigmoid_at_zeros`, `Optimization.tendsto_rashsSigmoid_atTop_of_nonpos`, `Optimization.tendsto_rashsSigmoid_atTop_one_of_neg`, `Optimization.tendsto_rashsSigmoid_atTop_zero_of_pos`, `Optimization.normalizedSigmoidWeight_sum_eq_one`, `Optimization.sum_normalizedSigmoidWeight_smul_mem_convexHull`, `Optimization.sum_rashsSigmoid_pos`, `Optimization.sum_normalizedSigmoidWeight_rashsSigmoid_smul_mem_convexHull`, `Optimization.sum_normalizedSigmoidWeight_cscSigmoid_smul_mem_convexHull`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Optimization.StateTriggered` covering scalar and compound Boolean state-triggered constraints, Big-M mixed-integer switching reformulations, and smooth sigmoid homotopy approximations. (83 declarations; Szmuk, Reynolds & Açıkmeşe 2020; Bemporad & Morari 1999)

**Sources**: [Borrelli, Bemporad & Morari 2017](https://doi.org/10.1017/9781139061759), *Predictive Control for Linear and Hybrid Systems*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Szmuk, Reynolds & Açıkmeşe 2020](https://doi.org/10.2514/1.g004549), *Successive Convexification for Real-Time Six-Degree-of-Freedom Powered Descent Guidance with State-Triggered Constraints*; [Bemporad & Morari 1999](https://doi.org/10.1016/s0005-1098(98)00178-2), *Control of systems integrating logic, dynamics, and constraints*


