# Median Filter

Area `PaperLib.NumericalAnalysis.MedianFilter` of DeepMind's PaperLib: 1 modules, 58 public theorems, 4 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 58 | Odd-Window Median Operators and One-Dimensional Spatial Median Filters |

### Odd-Window Median Operators and One-Dimensional Spatial Median Filters

`PaperLib.NumericalAnalysis.MedianFilter.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/MedianFilter/Basic.lean) · 58 public theorems · 4 definitions · 946 lines

Reusable order-statistic and nonlinear digital-filtering theory for odd-window median operators and one-dimensional discrete and continuous spatial median filters:

1. **Odd-Window Median Operator (`NumericalAnalysis.oddMedian`)**: Defined on any linear order `α` and half-window radius `m : ℕ` for tuples `v : Fin (2 * m + 1) → α` via `Tuple.sort`, with rank characterization (`oddMedian_eq_iff`), upper/lower half-sample counting inequalities (`card_le_oddMedian_ge`, `card_ge_oddMedian_ge`), permutation invariance (`oddMedian_comp_equiv`), monotone equivariance (`oddMedian_comp_monotone`), pointwise monotonicity (`oddMedian_monotone`), extrema bounds (`inf'_le_oddMedian`, `oddMedian_le_sup'`, `oddMedian_mem_Icc`), real shift/scale/negation equivariance, $\ell_\infty$ $1$-Lipschitz non-expansiveness (`abs_oddMedian_sub_le`), and majority outlier immunity (`oddMedian_eq_of_card_ne_le`).
2. **One-Dimensional Discrete and Spatial Median Filters**: Bi-infinite integer-grid filter `discreteMedianFilter`, boundary-guarded finite-vector filter `finMedianFilter` (agreeing with `discreteMedianFilter` on interior indices `m ≤ i.1` and `i.1 + m < N`), and continuous-space slice filter `spatialMedianFilter` at spacing `h : ℝ`, with range preservation (`spatialMedianFilter_mem_Icc`), monotonicity (`spatialMedianFilter_monotone`), and uniform $1$-Lipschitz stability (`abs_spatialMedianFilter_sub_le`).
3. **Exact Step-Edge Preservation vs. Impulsive and Narrow-Feature Filtering**: Exact preservation of arbitrary step profiles (`discreteMedianFilter_heaviside_eq`, `spatialMedianFilter_heaviside_eq`) and one-sided local plateaus (`discreteMedianFilter_plateau_eq`, `spatialMedianFilter_plateau_eq`), complete erasure of arbitrary-amplitude outlier spikes supported on at most `m` stencil nodes (`discreteMedianFilter_impulse_erasure`, `spatialMedianFilter_impulse_erasure`), and concrete `m = 1` positive and negative benchmark witnesses demonstrating single-node spike removal alongside narrow physical spike clipping.

**Main declarations**

- `NumericalAnalysis.oddMedian`, `NumericalAnalysis.oddMedian_eq_iff`, `NumericalAnalysis.card_le_oddMedian_ge`, `NumericalAnalysis.card_ge_oddMedian_ge`, `NumericalAnalysis.oddMedian_mem_range`.
- `NumericalAnalysis.oddMedian_comp_equiv`, `NumericalAnalysis.oddMedian_comp_monotone`, `NumericalAnalysis.oddMedian_monotone`, `NumericalAnalysis.oddMedian_of_monotone`, `NumericalAnalysis.inf'_le_oddMedian`, `NumericalAnalysis.oddMedian_le_sup'`, `NumericalAnalysis.oddMedian_mem_Icc`.
- `NumericalAnalysis.oddMedian_add_const`, `NumericalAnalysis.oddMedian_const_mul`, `NumericalAnalysis.oddMedian_neg`, `NumericalAnalysis.abs_oddMedian_sub_le`, `NumericalAnalysis.oddMedian_eq_of_card_ne_le`.
- `NumericalAnalysis.discreteMedianFilter`, `NumericalAnalysis.finMedianFilter`, `NumericalAnalysis.finMedianFilter_eq_discreteMedianFilter`, `NumericalAnalysis.spatialMedianFilter`, `NumericalAnalysis.spatialMedianFilter_mem_Icc`, `NumericalAnalysis.spatialMedianFilter_monotone`, `NumericalAnalysis.abs_spatialMedianFilter_sub_le`.
- `NumericalAnalysis.discreteMedianFilter_heaviside_eq`, `NumericalAnalysis.spatialMedianFilter_heaviside_eq`, `NumericalAnalysis.discreteMedianFilter_plateau_eq`, `NumericalAnalysis.spatialMedianFilter_plateau_eq`, `NumericalAnalysis.discreteMedianFilter_impulse_erasure`, `NumericalAnalysis.spatialMedianFilter_impulse_erasure`, `NumericalAnalysis.oddMedian_fin_three`, `NumericalAnalysis.discreteMedianFilter_one_singleSpike_erasure`, `NumericalAnalysis.discreteMedianFilter_one_twoNodePlateau_preserved`, `NumericalAnalysis.discreteMedianFilter_one_narrowPhysicalSpike_clipped`, `NumericalAnalysis.spatialMedianFilter_one_narrowPhysicalSpike_clipped`.

**Literature-linked results**

- *theorem, exact match* — Proves half-sample counting characterization, permutation and monotone equivariance, ℓ^∞ non-expansiveness, preservation of Heaviside steps and constant plateaus (root signals), and erasure of isolated impulses. (10 declarations; Süli & Mayers 2003)

**Sources**: [Süli & Mayers 2003](https://doi.org/10.1017/cbo9780511801181), *An Introduction to Numerical Analysis*; [Quarteroni, Sacco & Saleri 2006](https://doi.org/10.1007/b98885), *Numerical Mathematics*


