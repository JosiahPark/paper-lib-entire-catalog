# Current

Area `PaperLib.MeasureTheory.Current` of DeepMind's PaperLib: 2 modules, 131 public theorems, 36 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `FiniteOTCurvatureInterop/FiniteKantorovichBridge` | 34 | Finite Kantorovich Optimal Transport, Convex Channels, and Curvature-Dimension Bridges |
| `MetricCurrentMass/AmbrosioKirchheimCurrent` | 97 | Ambrosio-Kirchheim Metric Currents: Boundary, Mass, Pushforward, and Flat Norm |

### Finite Kantorovich Optimal Transport, Convex Channels, and Curvature-Dimension Bridges

`PaperLib.MeasureTheory.Current.FiniteOTCurvatureInterop.FiniteKantorovichBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Current/FiniteOTCurvatureInterop/FiniteKantorovichBridge.lean) · 34 public theorems · 6 definitions · 873 lines

This module bridges the finite $1$-Wasserstein space `OptimalTransport.FiniteProbMeasure` (`PaperLib.MeasureTheory.OptimalTransport.FiniteKantorovich`) with the synthetic metric-measure and Lott--Sturm--Villani curvature-dimension framework `TauCeti.MetricMeasureSpace` (`TauCeti.MeasureTheory.OptimalTransport.MetricMeasure.Basic` and `TauCeti.MeasureTheory.OptimalTransport.MetricMeasure.CurvatureDimension.Basic`).

**Main constructions and results**

- Inside `PaperLib.MeasureTheory.Current.FiniteOTCurvatureInterop`:
- **Finite-support metric-measure embedding (`metricMeasureOfFinite`)**: embeds `μ : OptimalTransport.FiniteProbMeasure X` as `TauCeti.MetricMeasureSpace.ofFinite μ.toPMF.toMeasure` on any complete separable Borel metric space `X`, establishes probability-measure properties on both `reference` and `supportMeasure`, identifies `(metricMeasureOfFinite μ).support` with `(μ.support : Set X)`, proves compatibility with `finsetConvexComb`, and lifts any `Isometry` to a `TauCeti.MeasurePreservingIsometry`.
- **Curvature-dimension obstructions and Bonnet--Myers TV bounds**: proves that no finitely supported probability measure with `2 ≤ μ.support.card` can satisfy `CurvatureDimensionInfinity K` for any `K : ℝ` (`not_curvatureDimensionInfinity_metricMeasureOfFinite_of_nontrivial_support`), and bridges `CurvatureDimension.dist_le` on an arbitrary `M : TauCeti.MetricMeasureSpace X` with `FiniteProbMeasure.dist_le_of_forall_dist_le_mul_tvDist` to derive the Bonnet--Myers total-variation and diameter upper bounds (`finiteKantorovich_dist_le_bonnetMyers_mul_tvDist`, `finiteKantorovich_dist_le_bonnetMyers`) for finitely supported laws supported in `M.support`.
- **Convex-combination and monadic calculus**: establishes left and right convexity of finite $1$-Wasserstein distance under `finsetConvexComb`, functorial compatibility with `map`, `bind`, and `prodWithLp`, Lipschitz contraction under monadic bind, and Dirac-mixture decomposition `finsetConvexComb_eq_sum_dirac`.
- **Permutation-channel equivariance, idempotence, and $\ell^1$-equivalence bridges**: proves coordinate-permutation equivariance, pointwise and measure-level idempotence, uniform convex-combination decomposition, and i.i.d. `piFinLp` invariance for `permChannel`, lifts `zipPiLpEquiv` and `appendPiLpEquiv` to `TauCeti.MeasurePreservingIsometry` and $W_1$-tensorization identities, and proves block-permutation absorption `bind_permChannel_appendPiLpEquiv_blockPerm`.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, broader than source* — Metric-measure embedding of finitely supported laws, nontrivial-support obstruction to CD(K, ∞), and Bonnet-Myers W_1-to-total-variation diameter bounds on CD(K, N) spaces. (12 declarations; Lott & Villani 2009; Sturm 2006; Sturm 2006; Villani 2009)
- *theorem, broader than source* — Convexity and monadic bind compatibility of finite convex combinations, coordinate-permutation channel equivariance/idempotence, and PiLp zip/append isometries. (23 declarations; Villani 2009; Santambrogio 2015)

**Sources**: [Villani 2009](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Santambrogio 2015](https://doi.org/10.1007/978-3-319-20828-2), *Optimal Transport for Applied Mathematicians*; [Lott & Villani 2009](https://doi.org/10.4007/annals.2009.169.903), *Ricci curvature for metric-measure spaces via optimal transport*; [Sturm 2006](https://doi.org/10.1007/s11511-006-0002-8), *On the geometry of metric measure spaces*; [Sturm 2006](https://doi.org/10.1007/s11511-006-0003-7), *On the geometry of metric measure spaces. II*


### Ambrosio-Kirchheim Metric Currents: Boundary, Mass, Pushforward, and Flat Norm

`PaperLib.MeasureTheory.Current.MetricCurrentMass.AmbrosioKirchheimCurrent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Current/MetricCurrentMass/AmbrosioKirchheimCurrent.lean) · 97 public theorems · 30 definitions · 1,406 lines

Flags: 1 formalization caveat

General-$k$ theory of Ambrosio-Kirchheim metric currents on pseudometric spaces under standard Lean axioms, building on `PaperLib.MeasureTheory.MetricCurrent`: vector-space operations, minimal mass measure and dual supremum characterization, weak* lower semicontinuity, boundary operator with $\partial^2 = 0$, Lipschitz pushforward with sharp mass bound and boundary naturality, normal currents, flat-norm semi-metric, Dirac/interval/segment currents, Stokes' theorem, and linear homotopy bounds.

**Public declarations** (extracted from source; the module docstring lists none)

`MetricCurrent`, `MetricForm`, `zero`, `smul`, `neg`, `add`, `sub`, `finsetSum`, `IsAdmissibleMassSeqK`, `massMeasure_isMassDominatingMeasure`, `eTotalMass`, `totalMass`, `totalMass_le_of_isMassDominatingMeasure`, `massMeasure_smul`, `massMeasure_add_le`, `totalMass_add_le`, `totalMass_sub_le`, `abs_eval_le_totalMass`, `totalMass_eq_zero_iff`, `eTotalMass_eq_iSup_admissible`, `tsum_ofReal_abs_eval_le_eTotalMass`, `eTotalMass_le_liminf_of_tendsto`, `totalMass_le_liminf_of_tendsto`, `boundary`, `boundary_boundary_zero`, `boundary_locality`, `lipConst_comp_le`, `pullbackForm`, `pushforward`, `massMeasure_pushforward_le`, `totalMass_pushforward_le`, `boundary_pushforward`, `IsNormal`, `boundaryCurrent`, `boundary_boundaryCurrent_zero`, `isNormal_zero`, `isNormal_smul`, `isNormal_neg`, `normalMass`, `isNormal_add` …

**Literature-linked results**

- *theorem, close match* — Flat-norm semimetric on normal metric currents, 0-dimensional Dirac currents, 1-dimensional interval/segment Stokes' theorem, and linear homotopy flat-distance bounds. (24 declarations; Ambrosio & Kirchheim 2000; Federer 1996)
- *theorem, exact match* — Ambrosio-Kirchheim k-dimensional metric currents, dual mass-measure supremum and lower semicontinuity, boundary operator ∂^2 = 0, Lipschitz pushforward, and normal currents. (73 declarations; Ambrosio & Kirchheim 2000; Federer 1996)

**Sources**: [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on analysis on metric spaces*; [Ambrosio & Kirchheim 2000](https://doi.org/10.1007/bf02392711), *Currents in metric spaces*


