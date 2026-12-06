# Difference System

Area `PaperLib.Optimization.DifferenceSystem` of DeepMind's PaperLib: 1 modules, 39 public theorems, 13 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DifferenceSystem` | 39 | Difference-Inequality Systems: Countable Feasibility, Path-Boundedness, and Zorn Obstructions |

### Difference-Inequality Systems: Countable Feasibility, Path-Boundedness, and Zorn Obstructions

`PaperLib.Optimization.DifferenceSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DifferenceSystem.lean) · 39 public theorems · 13 definitions · 1,424 lines

Flags: 1 formalization caveat

This module develops the general theory of difference-inequality systems \[ \alpha_{i,j} \le x_i - x_j \qquad (i, j \in I) \] for an arbitrary index type `I` and extended lower-bound matrix `α : I → I → WithBot ℝ` (taking values in `[-\infty, \infty)`), together with:

1. **Path-sum characterization and transitive closure**:
- `DifferenceSystem.HasSolution α`: existence of a real vector `x : I → ℝ` satisfying `α i j ≤ ((x i - x j : ℝ) : WithBot ℝ)` for all `i, j`.
- `DifferenceSystem.IsPathBounded α`: every pair `(i, j)` admits a real upper bound `M` on the finite path sums `∑ k : Fin m, α (p k.castSucc) (p k.succ)` over all paths `p : Fin (m + 1) → I` from `i` to `j` (`m ≥ 1`).
- `DifferenceSystem.IsTriangleClosed α`: `(∀ i, α i i ≤ 0) ∧ ∀ i k j, α i k + α k j ≤ α i j`.
- `DifferenceSystem.pathClosure α`: the transitive path-supremum matrix `sSup {pathSum α p | m ≥ 1, p : Fin (m + 1) → I, p 0 = i, p (Fin.last m) = j}` whenever `α` is path-bounded, proving `IsTriangleClosed (pathClosure α)` and `HasSolution (pathClosure α) ↔ HasSolution α`.
2. **Countable feasibility theorems (via box topology + Ky Fan + DAG path decomposition)**: For any `[Countable I]`:
- `DifferenceSystem.hasSolution_of_isTriangleClosed_of_countable`: every triangle-closed system on a countable index type has a real solution `x : I → ℝ`.
- `DifferenceSystem.hasSolution_iff_isPathBounded_of_countable`: any system `α` on a countable index type has a real solution if and only if it is path-bounded. The proof works by equipping the finitely supported subspace `I →₀ ℝ` with the box topology (`BoxSpace I`), proving it is a locally convex real topological vector space (`LocallyConvexSpace ℝ (BoxSpace I)`), and applying Ky Fan's theorem `LocallyConvex.exists_strongDual_le_iff_exists_nhds_disjoint` together with `Digraph.exists_acyclic_cycle_peeling` and `Digraph.exists_weightedPath_decomposition_of_nearlyBalanced`.
3. **Exact uncountable counterexample (disproving the unrestricted Zorn claim)**: On the uncountable index type `I := (ℕ → ℝ) ⊕ ℕ`, there exists an explicit triangle-closed matrix `α` with `α i i = 0` for all `i` (hence path-bounded) that admits **no** real solution (`DifferenceSystem.exists_uncountable_isTriangleClosed_not_hasSolution`).
4. **Bounded-degree / finite-step / single-class criteria & concrete witnesses**: Domain-agnostic sufficient conditions under which `HasSolution` holds for arbitrary, possibly uncountable `I` (basepoints and finite-path connectivity), plus concrete `[Nontrivial]` positive and negative witnesses on `Fin 2` (`DifferenceSystem.exists_nontrivial_differenceSystem_witnesses`).

**Main declarations**

- `DifferenceSystem.HasSolution`, `DifferenceSystem.IsPathBounded`, `DifferenceSystem.IsTriangleClosed`, `DifferenceSystem.pathSum`, `DifferenceSystem.pathClosure`.
- `DifferenceSystem.BoxSpace`: `I →₀ ℝ` endowed with the box topology (`IsTopologicalAddGroup`, `ContinuousSMul ℝ`, `LocallyConvexSpace ℝ`, `T2Space`, and explicit basis of box neighborhoods `∏ i, (-ε i, ε i)` on finitely supported vectors).
- `DifferenceSystem.hasSolution_of_isTriangleClosed_of_countable`, `DifferenceSystem.hasSolution_iff_isPathBounded_of_countable`.
- `DifferenceSystem.exists_uncountable_isTriangleClosed_not_hasSolution`: explicit counterexample on `(ℕ → ℝ) ⊕ ℕ` showing countability cannot be dropped.
- `DifferenceSystem.exists_nontrivial_differenceSystem_witnesses`: `[Nontrivial]` `Fin 2` positive and negative separation witnesses.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Optimization.DifferenceSystem` covering difference-inequality systems, path-sum boundedness and transitive path closures, countable feasibility via box-topology separation, and uncountable obstructions. (39 declarations; Bellman 1958)

**Sources**: [Korte & Vygen 2018](https://doi.org/10.1007/978-3-662-56039-6), *Combinatorial Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Bellman 1958](https://doi.org/10.1090/qam/102435), *On a routing problem*


