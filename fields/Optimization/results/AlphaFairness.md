# Alpha Fairness

Area `PaperLib.Optimization.AlphaFairness` of DeepMind's PaperLib: 1 modules, 49 public theorems, 4 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlphaFairness` | 49 | Alpha-Fair Utility Functions and Variational Optimality |

### Alpha-Fair Utility Functions and Variational Optimality

`PaperLib.Optimization.AlphaFairness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AlphaFairness.lean) · 49 public theorems · 4 definitions · 945 lines

Flags: 1 formalization caveat

Foundational theory of the $\alpha$-fair utility family $\psi_\alpha : \mathbb{R} \to [-\infty, \infty)$ and the separable network/resource allocation objective $\Psi_\alpha(x) = \sum_{k \in K} \psi_\alpha(x_k)$ for $\alpha \ge 0$:

1. **Definitions and evaluation API (`alphaUtilityReal`, `alphaUtility`, `alphaFairnessObj`)**: $\psi_\alpha(x) = \ln x$ for $\alpha = 1$, $\psi_\alpha(x) = x^{1-\alpha}/(1-\alpha)$ for $\alpha \neq 1$ on $x > 0$, extended by $0$ at $x = 0$ for $\alpha < 1$ and $-\infty$ elsewhere (never attaining $+\infty$).
2. **Differentiability, concavity, tangent bounds, and upper semicontinuity**: exact derivative $\psi_\alpha'(x) = x^{-\alpha}$ (`hasDerivAt_alphaUtilityReal`), concavity on $(0, \infty)$ (`concaveOn_Ioi_alphaUtilityReal`) and $[0, \infty)$ for $0 \le \alpha < 1$ (`concaveOn_Ici_alphaUtilityReal`), strict concavity for $\alpha > 0$ (`strictConcaveOn_Ioi_alphaUtilityReal`), real/extended-real tangent bounds (`alphaUtilityReal_sub_le`, `alphaUtility_sub_le`), and upper semicontinuity of both `alphaUtility` and `alphaFairnessObj` (`upperSemicontinuous_alphaUtility`, `upperSemicontinuous_alphaFairnessObj`).
3. **First-order variational optimality, interior positivity, and uniqueness**: equivalence between maximizing `alphaFairnessObj α` over a convex nonnegative set $S$ and the variational inequality $\sum_{k \in K} (x_k - x_k^\star)/(x_k^\star)^\alpha \le 0$ (`forall_sum_sub_div_rpow_le_of_isMaxOn`, `isMaxOn_alphaFairnessObj_of_forall_sum_le`), automatic positivity of maximizers when $\alpha > 0$ and $S$ meets $(0, \infty)^K$ (`pos_of_isMaxOn_alphaFairnessObj`), and uniqueness of maximizers (`eq_of_isMaxOn_alphaFairnessObj`).
4. **Two-coordinate witnesses and sharpness**: explicit positive, negative, and boundary-sharpness witnesses on `Fin 2 → ℝ` (`budgetSimplexTwo`).

**Main declarations**

- `Optimization.alphaUtilityReal`, `Optimization.alphaUtility`, `Optimization.alphaFairnessObj`.
- `Optimization.hasDerivAt_alphaUtilityReal`, `Optimization.strictConcaveOn_Ioi_alphaUtilityReal`, `Optimization.concaveOn_Ioi_alphaUtilityReal`, `Optimization.concaveOn_Ici_alphaUtilityReal`, `Optimization.alphaUtilityReal_sub_le`, `Optimization.alphaUtility_sub_le`, `Optimization.upperSemicontinuous_alphaUtility`, `Optimization.upperSemicontinuous_alphaFairnessObj`, `Optimization.exists_isMaxOn_alphaFairnessObj`.
- `Optimization.forall_sum_sub_div_rpow_le_of_isMaxOn`, `Optimization.isMaxOn_alphaFairnessObj_of_forall_sum_le`, `Optimization.isMaxOn_alphaFairnessObj_iff_forall_sum_le`, `Optimization.pos_of_isMaxOn_alphaFairnessObj`, `Optimization.eq_of_isMaxOn_alphaFairnessObj`, `Optimization.isMaxOn_alphaFairnessObj_iff_pos_and_forall_sum_le`.
- `Optimization.budgetSimplexTwo`, `Optimization.isMaxOn_alphaFairnessObj_budgetSimplexTwo_oneVec`, `Optimization.eq_oneVec_of_isMaxOn_budgetSimplexTwo`, `Optimization.not_isMaxOn_alphaFairnessObj_budgetSimplexTwo_threeHalves`, `Optimization.exists_ne_isMaxOn_alphaFairnessObj_zero_budgetSimplexTwo`, `Optimization.exists_isMaxOn_alphaFairnessObj_half_not_pos`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Optimization.AlphaFairness` covering the alpha-fair utility family, concavity and upper semicontinuity on nonnegative orthants, and first-order variational optimality and uniqueness. (49 declarations; Massoulié 2007; Nicosia, Pacifici & Pferschy 2016)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Massoulié 2007](https://doi.org/10.1214/105051606000000907), *Structural properties of proportional fairness: Stability and insensitivity*; [Nicosia, Pacifici & Pferschy 2016](https://doi.org/10.1016/j.ejor.2016.08.013), *Price of Fairness for allocating a bounded resource*


