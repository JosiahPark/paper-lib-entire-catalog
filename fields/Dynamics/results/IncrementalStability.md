# Incremental Stability

Area `PaperLib.Dynamics.IncrementalStability` of DeepMind's PaperLib: 1 modules, 17 public theorems, 3 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `IncrementalStability` | 17 | Feedthrough State-Space Rollout and Exponential Incremental Output Stability |

### Feedthrough State-Space Rollout and Exponential Incremental Output Stability

`PaperLib.Dynamics.IncrementalStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/IncrementalStability.lean) · 17 public theorems · 3 definitions · 384 lines

Reusable discrete-time nonlinear state-space rollout with direct input feedthrough in the readout map, exponential incremental output stability, Lipschitz contraction sufficiency, Hilbert-space quadratic tracking polarization and bounded Lipschitz estimates, and geometric tail sum bounds:

1. **Feedthrough state-space output (`Dynamics.feedthroughOutput`)**: `g (stateRollout f h₀ u (k + 1)) (u k)` with causality (`feedthroughOutput_congr`, `feedthroughOutput_congr_input`), Markov time-shift (`feedthroughOutput_add`), and joint continuity in parameters and initial state (`continuous_stateRollout_param`, `continuous_feedthroughOutput_param`).
2. **Exponential incremental output stability (`Dynamics.IsExpOutputStable`, `Dynamics.IsExpOutputStableOn`)**: horizon-restricted and global exponential forgetting of initial states, together with Lipschitz contraction sufficiency (`Dynamics.isExpOutputStable_of_lipschitz`).
3. **Hilbert-space quadratic tracking and geometric tail bounds**: polarization difference (`Dynamics.norm_sub_sq_sub_norm_sub_sq_eq`), bounded Lipschitz bound (`Dynamics.abs_norm_sub_sq_sub_le`), discrete Cauchy--Schwarz square-root bound (`Dynamics.sum_norm_le_sqrt_card_mul_sqrt_sum_sq`), and geometric tail sums (`Dynamics.sum_Ico_pow_succ_le`, `Dynamics.sum_Ico_pow_two_mul_succ_le`).
4. **Contractive and expansive witnesses**: scalar contractive stability (`Dynamics.scalarContractive_isExpOutputStable`) and expansive instability (`Dynamics.exists_unstable_not_isExpOutputStable`).

**Main declarations**

- `Dynamics.feedthroughOutput`, `Dynamics.feedthroughOutput_def`, `Dynamics.feedthroughOutput_apply`, `Dynamics.feedthroughOutput_congr`, `Dynamics.feedthroughOutput_congr_input`, `Dynamics.feedthroughOutput_add`, `Dynamics.continuous_stateRollout_param`, `Dynamics.continuous_feedthroughOutput_param`.
- `Dynamics.IsExpOutputStable`, `Dynamics.IsExpOutputStableOn`, `Dynamics.IsExpOutputStable.isExpOutputStableOn`, `Dynamics.isExpOutputStable_of_lipschitz`.
- `Dynamics.norm_sub_sq_sub_norm_sub_sq_eq`, `Dynamics.abs_norm_sub_sq_sub_le`, `Dynamics.norm_add_sq_le_two_mul`, `Dynamics.sum_norm_le_sqrt_card_mul_sqrt_sum_sq`, `Dynamics.sum_Ico_pow_succ_le`, `Dynamics.sum_Ico_pow_two_mul_succ_le`.
- `Dynamics.scalarContractive_isExpOutputStable`, `Dynamics.exists_unstable_not_isExpOutputStable`.

**Literature-linked results**

- *theorem, exact match* — Sufficiency of uniform state-transition Lipschitz contraction for exponential incremental output stability, with scalar contractive and unstable witnesses. (3 declarations; Tran, Rüffer & Kellett 2018; Pham, Tabareau & Slotine 2009)

**Sources**: [Vidyasagar 2002](https://doi.org/10.1137/1.9780898719185), *Nonlinear Systems Analysis*; [Sastry 1999](https://doi.org/10.1007/978-1-4757-3108-8), *Nonlinear Systems*; [Tran, Rüffer & Kellett 2018](https://doi.org/10.1109/tac.2018.2879951), *Convergence Properties for Discrete-Time Nonlinear Systems*; [Lohmiller & Slotine 1998](https://doi.org/10.1016/s0005-1098(98)00019-3), *On Contraction Analysis for Non-linear Systems*; [Pham, Tabareau & Slotine 2009](https://doi.org/10.1109/tac.2008.2009619), *A Contraction Theory Approach to Stochastic Incremental Stability*


