# Pseudo Convex

Area `PaperLib.Optimization.PseudoConvex` of DeepMind's PaperLib: 1 modules, 27 public theorems, 2 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `PseudoConvex` | 27 | Smooth Pseudo-Convex Optimization and Karamardian Equivalences |

### Smooth Pseudo-Convex Optimization and Karamardian Equivalences

`PaperLib.Optimization.PseudoConvex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PseudoConvex.lean) · 27 public theorems · 2 definitions · 589 lines

Domain-agnostic theory of Mangasarian pseudo-convex differentiable potentials `(f, g)` on real inner product spaces, bridging `ConvexOn`, `GameTheory.IsPseudoMonotoneOperatorOn`, and `TauCeti.HasLipschitzGrad`:

1. **Pseudo-convexity predicates and algebraic API** (`Optimization.IsPseudoConvexOn`, `Optimization.IsPseudoConvex`): subset and global pseudo-convexity with explicit Fréchet gradient `g : E → E`, `_def` and `@[simp, grind =] _iff` unfolding lemmas, subset monotonicity (`.mono`), positive scalar-weight transfer (`.smul_pos`), and monotone value composition (`.comp_monotone`).
2. **Karamardian equivalences and convexity bridges**: every convex function with Fréchet gradient `g` on a convex set `K` is pseudo-convex on `K` (`ConvexOn.isPseudoConvexOn_of_hasFDerivWithinAt`, `ConvexOn.isPseudoConvex_of_hasFDerivAt`), every operator-pseudo-monotone gradient on convex `K` yields pseudo-convexity (`isPseudoConvexOn_of_isPseudoMonotoneOperatorOn`), and on `Set.univ` global pseudo-convexity is equivalent to global pseudo-monotonicity of the gradient (`isPseudoConvex_iff_isPseudoMonotoneOperatorOn`).
3. **Stationarity and anchored Baillon–Haddad bound**: stationary points equal global minimizers (`IsPseudoConvexOn.isMinOn_of_eq_zero`, `IsPseudoConvex.isMinOn_iff_eq_zero`), Minty monotonicity holds at minimizers, and any globally `L`-smooth pseudo-convex pair `(f, g)` with `0 < L` and stationary anchor `g xStar = 0` satisfies the unit-constant anchored Baillon–Haddad bound `‖g x‖ ^ 2 ≤ L * ⟪g x, x - xStar⟫_ℝ` (`IsPseudoConvex.norm_sq_le_mul_inner`).
4. **Nontrivial positive and separation witnesses**: on any nontrivial real inner product space `E`, `x ↦ 1 - Real.exp (-‖x‖ ^ 2 / 2)` is `1`-smooth, globally pseudo-convex, and has a pseudo-monotone gradient yet is neither convex nor monotone-gradient, whereas `x ↦ -‖x‖ ^ 2 / 2` is `1`-smooth yet fails both pseudo-convexity and pseudo-monotonicity.

**Main declarations**

- `Optimization.IsPseudoConvexOn`, `Optimization.isPseudoConvexOn_def`, `Optimization.isPseudoConvexOn_iff`, `Optimization.IsPseudoConvexOn.mono`, `Optimization.IsPseudoConvexOn.comp_monotone`, `Optimization.IsPseudoConvexOn.smul_pos`: subset pseudo-convexity and algebraic closure properties.
- `Optimization.IsPseudoConvex`, `Optimization.isPseudoConvex_def`, `Optimization.isPseudoConvex_iff`, `Optimization.isPseudoConvex_iff_isPseudoConvexOn_univ`, `Optimization.IsPseudoConvex.isPseudoConvexOn`: global pseudo-convexity on `Set.univ`.
- `ConvexOn.isPseudoConvexOn_of_hasFDerivWithinAt`, `ConvexOn.isPseudoConvex_of_hasFDerivAt`, `Optimization.isPseudoConvexOn_of_isPseudoMonotoneOperatorOn`, `Optimization.isPseudoConvex_of_isPseudoMonotoneOperatorOn`, `Optimization.isPseudoConvex_iff_isPseudoMonotoneOperatorOn`: convex-to-pseudo-convex and Karamardian equivalences.
- `Optimization.IsPseudoConvexOn.isMinOn_of_eq_zero`, `Optimization.IsPseudoConvex.isMinOn_iff_eq_zero`, `Optimization.IsPseudoConvex.norm_sq_le_mul_inner`, `GameTheory.IsPseudoMonotoneOperatorOn.norm_sq_le_mul_inner`: stationarity-optimality equivalence and the anchored smooth pseudo-convex Baillon–Haddad bound.
- `Optimization.hasLipschitzGrad_one_sub_exp`, `Optimization.isPseudoConvex_one_sub_exp`, `Optimization.isPseudoMonotoneOperatorOn_exp_smul`, `Optimization.not_convexOn_one_sub_exp`, `Optimization.not_isMonotoneOperatorOn_exp_smul`, `Optimization.not_isPseudoConvex_neg_half_norm_sq`, `Optimization.not_isPseudoMonotoneOperatorOn_neg`: non-convex smooth pseudo-convex and non-pseudo-convex separation witnesses.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Optimization.PseudoConvex` covering smooth Mangasarian pseudo-convex functions, Karamardian pseudo-monotonicity equivalences for gradients, and global optimality of stationary points. (27 declarations; Mangasarian 1965; Bianchi & Schaible 1996)

**Sources**: [Mangasarian 1994](https://doi.org/10.1137/1.9781611971255), *Nonlinear Programming*; [Avriel, Diewert, Schaible & Zang 1988](https://doi.org/10.1007/978-1-4684-7600-2), *Generalized Concavity*; [Mangasarian 1965](https://doi.org/10.1137/0303020), *Pseudo-Convex Functions*; [Bianchi & Schaible 1996](https://doi.org/10.1007/bf02192244), *Generalized monotone bifunctions and equilibrium problems*


