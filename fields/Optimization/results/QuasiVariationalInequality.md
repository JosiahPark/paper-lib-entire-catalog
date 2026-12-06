# Quasi Variational Inequality

Area `PaperLib.Optimization.QuasiVariationalInequality` of DeepMind's PaperLib: 1 modules, 21 public theorems, 3 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `QuasiVariationalInequality` | 21 | Quasi-Variational Inequalities in Hilbert Spaces |

### Quasi-Variational Inequalities in Hilbert Spaces

`PaperLib.Optimization.QuasiVariationalInequality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/QuasiVariationalInequality.lean) · 21 public theorems · 3 definitions · 627 lines

Flags: 1 formalization caveat

This module develops foundational theory for quasi-variational inequalities (QVIs) in real inner product and Hilbert spaces on top of `PaperLib.Optimization.GameTheory.VariationalInequality`:

1. **Quasi-variational inequality solutions (`Optimization.IsQuasiVariationalInequalitySol`)**: a point `x` solves `QVI(K, F)` when `x ∈ K x` and `0 ≤ inner ℝ (F x) (y - x)` for all `y ∈ K x`. When `K` is constant, `QVI(K, F)` reduces to the Stampacchia variational inequality `GameTheory.IsVariationalInequalitySol`; for nonempty complete convex values `K x` and any step size `0 < α`, solutions are characterized by the implicit projection fixed-point equation `GameTheory.hilbertProjection (K x) ... (x - α • F x) = x`.
2. **Moving-set projections**: for a translated nonempty complete convex set `m +ᵥ K`, we prove the exact shift identity `hilbertProjection_vadd` (`P_{m +ᵥ K}(z) = m + P_K(z - m)`) together with the sharp non-expansiveness bound `‖P_{m₁ +ᵥ K}(z) - P_{m₂ +ᵥ K}(z)‖ ≤ ‖m₁ - m₂‖` (via firm non-expansiveness of `GameTheory.hilbertProjection`) and the `2 * ‖m₁ - m₂‖` bound.
3. **Noor–Oettli contraction and unique existence**: under `L`-Lipschitz continuity and `ρ`-strong monotonicity of `F`, uniform `l`-Lipschitz projection dependence `‖P_{K x}(z) - P_{K y}(z)‖ ≤ l * ‖x - y‖`, and the strict Noor–Oettli threshold `0 ≤ l < Optimization.noorOettliThreshold (L / ρ) := 1 / (γ * (γ + √(γ ^ 2 - 1)))`, the implicit projected forward-backward operator is a strict contraction at step `ρ / L ^ 2`, yielding a unique QVI solution (`Optimization.existsUnique_isQuasiVariationalInequalitySol`).
4. **Nontrivial and sharpness witnesses**: an anisotropic moving-ball witness on `EuclideanSpace ℝ (Fin 2)` with `L = 3`, `ρ = 2`, `l = 1 / 10`, and endpoint counterexamples on `ℝ` at `γ = 1`, `l = 1 = noorOettliThreshold 1` showing failure of both existence and uniqueness when strict inequality is relaxed to `≤`.

**Main declarations**

- `Optimization.IsQuasiVariationalInequalitySol`, `Optimization.isQuasiVariationalInequalitySol_def`, `Optimization.isQuasiVariationalInequalitySol_iff`, `Optimization.IsQuasiVariationalInequalitySol.mem`, `Optimization.IsQuasiVariationalInequalitySol.inner_nonneg`, `Optimization.isQuasiVariationalInequalitySol_iff_isVariationalInequalitySol`, `Optimization.isQuasiVariationalInequalitySol_const_iff`, `Optimization.isQuasiVariationalInequalitySol_iff_hilbertProjection_eq`.
- `Optimization.isComplete_vadd`, `Optimization.nonempty_vadd`, `Optimization.hilbertProjection_vadd`, `Optimization.norm_hilbertProjection_vadd_sub_le`, `Optimization.norm_hilbertProjection_vadd_sub_le_two_mul`.
- `Optimization.norm_hilbertProjection_sub_smul_sub_le`, `Optimization.noorOettliThreshold`, `Optimization.noorOettliThreshold_def`, `Optimization.noorOettliThreshold_eq_one_sub_sqrt`, `Optimization.existsUnique_isQuasiVariationalInequalitySol`, `Optimization.eq_of_isQuasiVariationalInequalitySol_of_lt_inv_cond`, `Optimization.existsUnique_isQuasiVariationalInequalitySol_of_lt_inv_cond`.
- `Optimization.existsUnique_isQuasiVariationalInequalitySol_fin2_witness`, `Optimization.not_exists_isQuasiVariationalInequalitySol_real_shift_one`, `Optimization.isQuasiVariationalInequalitySol_real_singleton_self`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Optimization.QuasiVariationalInequality` covering quasi-variational inequalities in real Hilbert spaces, projected fixed-point reformulations, and Noor-Oettli contraction existence and uniqueness thresholds. (21 declarations; Chan & Pang 1982; Noor & Oettli 1994; Noor 1988)

**Sources**: [Bensoussan & Lions 1984](https://openalex.org/W1524099673), *Impulse Control and Quasi-Variational Inequalities*; [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*; [Chan & Pang 1982](https://doi.org/10.1287/moor.7.2.211), *The Generalized Quasi-Variational Inequality Problem*; [Noor & Oettli 1994](https://openalex.org/W1606451595), *On general nonlinear complementarity problems and quasi-equilibria*; [Noor 1988](https://doi.org/10.1016/0893-9659(88)90152-8), *Quasi variational inequalities*


