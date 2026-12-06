# Superiorization

Area `PaperLib.Optimization.Superiorization` of DeepMind's PaperLib: 1 modules, 63 public theorems, 10 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Superiorization` | 63 | Superiorization, Agmon–Motzkin–Schönberg Relaxation, and Bounded Perturbation Resilience |

### Superiorization, Agmon–Motzkin–Schönberg Relaxation, and Bounded Perturbation Resilience

`PaperLib.Optimization.Superiorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Superiorization.lean) · 63 public theorems · 10 definitions · 1,463 lines

Flags: 2 formalization caveats

Bounded-perturbation-resilient projected cyclic Agmon–Motzkin–Schönberg (AMS) half-space relaxation with overshoot in real Hilbert spaces and extended-real Euclidean boxes:

1. **Single AMS half-space relaxation with overshoot**: `Optimization.amsHalfSpaceStep`, including active/inactive branch lemmas, zero-normal and self-evaluation identities, idempotence, squared-distance descent with `‖T x - x‖ ^ 2` dissipation relative to `r`-interior points, strict step lower bounds `r < ‖T x - x‖` for `r > 0`, and positive-part residual bounds `max (⟪a, x⟫_ℝ - b) 0 ≤ ‖a‖ * ‖T x - x‖`.
2. **Cyclic AMS sweep across finitely many half-spaces**: prefix iteration `Optimization.amsSweepPrefix`, full cyclic sweep `Optimization.amsCyclicSweep`, and sweep dissipation energy `Optimization.amsSweepEnergy`, establishing `r`-interior squared-distance contraction, triangle-inequality displacement bounds, fixed-point invariance on feasible points, strict energy lower bounds `r ^ 2 < amsSweepEnergy a b r x` upon constraint violation, and full-sweep residual bounds.
3. **Restarted exponential step-size schedule**: `Optimization.restartedExpStepSize` and the three-register generator state `Optimization.RestartedExpState` with `RestartedExpState.step`, proving exact Euclidean division-remainder correspondence `restartedExpState_iterate_eq`, summability, explicit geometric upper bound `η₀ * τReset / (1 - α)`, and vanishing limit.
4. **Bounded-perturbation-resilient projected cyclic sweep and box superiorization**: `Optimization.superiorizedProjectedSweep` on nonempty complete convex subsets `Ω` of a real inner product space and `Optimization.superiorizedBoxSweep` on extended-real coordinate boxes `BoxProjection.extendedBox l u`, establishing iterate feasibility, uniform boundedness, quasi-Fejér monotonicity and summable sweep energy via `quasi_fejer_additive`, vanishing constraint violation and consecutive-step residuals for all `r ≥ 0`, finite-time termination of half-space corrections (`amsCyclicSweep a b r (x k + η k • d k) = x k + η k • d k`) and strong Hilbert-space convergence to a feasible point in `Ω` when `0 < r`, and concrete `EuclideanSpace ℝ (Fin 2)` positive and negative witnesses.

**Main declarations**

- `Optimization.amsHalfSpaceStep`, `Optimization.amsHalfSpaceStep_def`, `Optimization.amsHalfSpaceStep_of_gt`, `Optimization.amsHalfSpaceStep_of_le`, `Optimization.amsHalfSpaceStep_zero_left`, `Optimization.amsHalfSpaceStep_self`, `Optimization.amsHalfSpaceStep_idem`, `Optimization.amsHalfSpaceStep_sq_dist_le`, `Optimization.norm_amsHalfSpaceStep_sub_le`, `Optimization.norm_amsHalfSpaceStep_sub_self_gt`, `Optimization.posPart_inner_sub_le_norm_mul`.
- `Optimization.amsSweepPrefix`, `Optimization.amsSweepPrefix_def`, `Optimization.amsSweepPrefix_zero`, `Optimization.amsSweepPrefix_succ`, `Optimization.amsCyclicSweep`, `Optimization.amsCyclicSweep_def`, `Optimization.amsCyclicSweep_zero`, `Optimization.amsSweepEnergy`, `Optimization.amsSweepEnergy_def`, `Optimization.amsCyclicSweep_sq_dist_le`, `Optimization.norm_amsCyclicSweep_sub_le`, `Optimization.norm_amsCyclicSweep_sub_self_le`, `Optimization.amsCyclicSweep_eq_self_of_forall_le`, `Optimization.amsSweepEnergy_gt_sq_of_exists_gt`, `Optimization.posPart_inner_sub_le_sum_sweep`.
- `Optimization.restartedExpStepSize`, `Optimization.restartedExpStepSize_def`, `Optimization.restartedExpStepSize_zero`, `Optimization.restartedExpStepSize_nonneg`, `Optimization.RestartedExpState`, `Optimization.RestartedExpState.step`, `Optimization.restartedExpState_iterate_eq`, `Optimization.summable_restartedExpStepSize`, `Optimization.tsum_restartedExpStepSize_le`, `Optimization.tendsto_restartedExpStepSize_zero`.
- `Optimization.superiorizedProjectedSweep`, `Optimization.superiorizedProjectedSweep_def`, `Optimization.superiorizedProjectedSweep_zero`, `Optimization.superiorizedProjectedSweep_succ`, `Optimization.superiorizedBoxSweep`, `Optimization.superiorizedBoxSweep_def`, `Optimization.superiorizedBoxSweep_zero`, `Optimization.superiorizedBoxSweep_succ`, `Optimization.superiorizedBoxSweep_eq_superiorizedProjectedSweep`, `Optimization.superiorizedProjectedSweep_mem`, `Optimization.norm_superiorizedProjectedSweep_sub_le`, `Optimization.isQuasiFejerMonotone_superiorizedProjectedSweep`, `Optimization.tendsto_posPart_inner_sub_superiorizedProjectedSweep`, `Optimization.tendsto_norm_sub_superiorizedProjectedSweep`, `Optimization.eventually_amsCyclicSweep_eq_self`, `Optimization.exists_tendsto_superiorizedProjectedSweep`, `Optimization.eventually_feasible_and_norm_sub_lt`.
- Concrete `EuclideanSpace ℝ (Fin 2)` witnesses: `Optimization.exists_superiorizedBoxSweep_convergent_fin2`, `Optimization.exists_amsCyclicSweep_not_nonexpansive_without_interior_fin2`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Optimization.Superiorization` covering Agmon-Motzkin-Schönberg half-space relaxation sweeps, restarted exponential step-size schedules, and bounded-perturbation-resilient superiorized projection methods. (63 declarations; Censor, Davidi & Herman 2010; Agmon 1954; Motzkin & Schoenberg 1954)

**Sources**: [Cegielski 2012](https://doi.org/10.1007/978-3-642-30901-4), *Iterative Methods for Fixed Point Problems in Hilbert Spaces*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Censor, Davidi & Herman 2010](https://doi.org/10.1088/0266-5611/26/6/065008), *Perturbation resilience and superiorization of iterative algorithms*; [Agmon 1954](https://doi.org/10.4153/cjm-1954-037-2), *The Relaxation Method for Linear Inequalities*; [Motzkin & Schoenberg 1954](https://doi.org/10.4153/cjm-1954-038-x), *The Relaxation Method for Linear Inequalities*


