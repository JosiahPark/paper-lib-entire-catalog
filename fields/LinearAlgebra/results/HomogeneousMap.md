# Homogeneous Map

Area `PaperLib.LinearAlgebra.HomogeneousMap` of DeepMind's PaperLib: 1 modules, 45 public theorems, 8 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `HomogeneousMap` | 45 | Degree-1 Homogeneous Maps Between Modules and Vector Spaces |

### Degree-1 Homogeneous Maps Between Modules and Vector Spaces

`PaperLib.LinearAlgebra.HomogeneousMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/HomogeneousMap.lean) · 45 public theorems · 8 definitions · 571 lines

Flags: 1 formalization caveat

A map `f : X → Y` between types carrying scalar actions of `R` is *homogeneous of degree `1`* (`IsHomogeneousMap R f`) if `f (r • x) = r • f x` for all `r : R` and `x : X`. This module develops `IsHomogeneousMap`, the bundled type `HomogeneousMap R X Y` with its module structure and canonical linear embedding `HomogeneousMap.linearHom`, and the field-theoretic structure over a field `F`: two-point linear interpolation (without finite-dimensionality), automatic linearity in dimension `≤ 1`, explicit rational nonlinear homogeneous maps from linearly independent dual functionals, and the exact linearity dichotomy `linearSubmodule F X Y = ⊤ ↔ finrank F X ≤ 1 ∨ Subsingleton Y`.

**Main declarations**

- `IsHomogeneousMap`: predicate `∀ r x, f (r • x) = r • f x` with `isHomogeneousMap_def`, `isHomogeneousMap_iff`, `IsHomogeneousMap.map_zero`, algebraic closure lemmas, and bridges from `IsLinearMap` and `LinearMap`.
- `HomogeneousMap`: bundled degree-`1` homogeneous maps with `FunLike`, `AddCommMonoid`, `AddCommGroup`, `Module R`, composition `HomogeneousMap.comp`, linear embedding `HomogeneousMap.ofLinearMap` / `HomogeneousMap.linearHom`, and the submodule of linear maps `HomogeneousMap.linearSubmodule`.
- `HomogeneousMap.exists_linearMap_eq_pair`: two-point linear interpolation over a field `F`.
- `HomogeneousMap.mem_linearSubmodule_of_finrank_le_one`: automatic linearity when `Module.finrank F X ≤ 1`.
- `HomogeneousMap.rational` and `HomogeneousMap.rational_notMem_linearSubmodule`: explicit nonlinear homogeneous maps from linearly independent pairs of dual functionals.
- `HomogeneousMap.linearSubmodule_eq_top_iff`: exact linearity dichotomy `linearSubmodule F X Y = ⊤ ↔ Module.finrank F X ≤ 1 ∨ Subsingleton Y`.
- `HomogeneousMap.linearSubmodule_fin_one_rat_eq_top`, `HomogeneousMap.rational_fin_two_rat_notMem_linearSubmodule`, and `HomogeneousMap.not_isHomogeneousMap_const_one_rat`: non-vacuity and non-tautology witnesses on `Fin 1 → ℚ`, `Fin 2 → ℚ`, and `ℚ`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Axler 2024](https://doi.org/10.1007/978-3-031-41026-0), *Linear Algebra Done Right*


