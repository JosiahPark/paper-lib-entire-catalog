# Waterfilling

Area `PaperLib.Optimization.Waterfilling` of DeepMind's PaperLib: 1 modules, 37 public theorems, 6 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Waterfilling` | 37 | Weighted Logarithmic Water-Filling and Separable Convex Resource Allocation |

### Weighted Logarithmic Water-Filling and Separable Convex Resource Allocation

`PaperLib.Optimization.Waterfilling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Waterfilling.lean) · 37 public theorems · 6 definitions · 1,347 lines

Flags: 4 formalization caveats

Separable constrained resource allocation over finite index sets `s : Finset ι`:

1. **Weighted Logarithmic Water-Filling**:
- `Optimization.waterLevelTotal` and `Optimization.waterfillingAlloc`: closed-form water-filling response `max 0 (w k / lam - 1 / g k)` with nonnegativity and sum identities.
- `Optimization.existsUnique_waterLevel`: existence and uniqueness of a positive water level `lam > 0` meeting a positive total budget `P > 0` when weights `w` and channel gains `g` are strictly positive on nonempty `s`.
- `Optimization.isMaxOn_waterfillingAlloc_log`, `Optimization.isMaxOn_waterfillingAlloc_logb`, `Optimization.eq_on_of_isMaxOn_waterfillingAlloc`, and `Optimization.eq_on_of_isMaxOn_waterfillingAlloc_logb`: global optimality and uniqueness on `s` for natural and base-2 logarithmic sum-rate utilities over the simplex/budget cap.
2. **Separable Linear-Over-Quadratic Resource Allocation**:
- `Optimization.quadResourceMultiplier`, `Optimization.quadResourceAlloc`, and `Optimization.IsQuadResourceKKT`: closed-form dual multiplier, primal allocation, and Karush–Kuhn–Tucker optimality conditions for maximizing `∑ k ∈ s, b k * y k` subject to `0 ≤ y k` and `∑ k ∈ s, a k * y k ^ 2 ≤ P`.
- `Optimization.isQuadResourceMax_iff_kkt` and `Optimization.existsUnique_quadResourceMax`: necessary and sufficient KKT characterization together with unique closed-form multiplier and unique-on-`s` global maximizer.
3. **Separable Linear Objective under Strictly Convex Resource Cost**:
- `Optimization.existsUnique_strictConvexResourceMax_kkt`: unique dual multiplier `nu > 0` and unique-on-`s` KKT complementarity allocation maximizing `∑ k ∈ s, y k` subject to `0 ≤ y k` and `∑ k ∈ s, φ k (y k) ≤ P` for differentiable costs `φ k` with strictly increasing nonnegative derivatives `φ' k` on `[0, ∞)` and coercive growth.
- `Optimization.existsUnique_strictConvexResourceMax_of_const_deriv_zero` and `Optimization.existsUnique_strictConvexResourceMax`: strict interior positivity `0 < x k ∧ nu * φ' k (x k) = 1` across all `k ∈ s` when `φ' k 0` is constant across `s` and, in particular, when `φ' k 0 = 0`.
4. **Concrete `Fin 2` Witnesses**:
- `Optimization.exists_waterfilling_witness_fin2`, `Optimization.exists_quadResource_witness_fin2`, `Optimization.exists_strictConvexResource_witness_fin2`, and `Optimization.exists_strictConvexResource_boundary_witness_fin2`.

**Main declarations**

- `Optimization.waterLevelTotal`, `Optimization.waterLevelTotal_def`, `Optimization.waterLevelTotal_empty`, `Optimization.waterfillingAlloc`, `Optimization.waterfillingAlloc_def`, `Optimization.waterfillingAlloc_apply`, `Optimization.waterfillingAlloc_nonneg`, `Optimization.sum_waterfillingAlloc`, `Optimization.waterfillingAlloc_mem_feasible`, `Optimization.existsUnique_waterLevel`, `Optimization.isMaxOn_waterfillingAlloc_log`, `Optimization.eq_on_of_isMaxOn_waterfillingAlloc`, `Optimization.isMaxOn_waterfillingAlloc_logb`, `Optimization.eq_on_of_isMaxOn_waterfillingAlloc_logb`.
- `Optimization.quadResourceMultiplier`, `Optimization.quadResourceMultiplier_def`, `Optimization.quadResourceMultiplier_empty`, `Optimization.quadResourceAlloc`, `Optimization.quadResourceAlloc_def`, `Optimization.quadResourceAlloc_apply`, `Optimization.IsQuadResourceKKT`, `Optimization.isQuadResourceKKT_def`, `Optimization.isQuadResourceKKT_iff`, `Optimization.quadResourceMultiplier_pos`, `Optimization.sum_mul_quadResourceAlloc_sq`, `Optimization.isQuadResourceKKT_quadResourceAlloc`, `Optimization.isQuadResourceMax_iff_kkt`, `Optimization.existsUnique_quadResourceMax`.
- `Optimization.existsUnique_strictConvexResourceMax_kkt`, `Optimization.existsUnique_strictConvexResourceMax_of_const_deriv_zero`, `Optimization.existsUnique_strictConvexResourceMax`.
- `Optimization.exists_waterfilling_witness_fin2`, `Optimization.exists_quadResource_witness_fin2`, `Optimization.exists_strictConvexResource_witness_fin2`, `Optimization.exists_strictConvexResource_boundary_witness_fin2`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Optimization.Waterfilling` covering weighted logarithmic water-filling allocations, unique positive water-level characterization, and separable linear-over-quadratic convex resource allocation. (37 declarations; Scutari, Palomar & Barbarossa 2009)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Scutari, Palomar & Barbarossa 2009](https://doi.org/10.1109/tsp.2009.2013894), *The MIMO Iterative Waterfilling Algorithm*


