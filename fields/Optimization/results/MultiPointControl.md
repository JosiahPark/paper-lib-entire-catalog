# Multi Point Control

Area `PaperLib.Optimization.MultiPointControl` of DeepMind's PaperLib: 1 modules, 5 public theorems, 1 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdjointGradient` | 5 | Adjoint Variational Gradient Identities and Parametric ODE Sensitivity |

### Adjoint Variational Gradient Identities and Parametric ODE Sensitivity

`PaperLib.Optimization.MultiPointControl.AdjointGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MultiPointControl/AdjointGradient.lean) · 5 public theorems · 1 definitions · 758 lines

This module develops first-order adjoint gradient identities and unconditional smooth parameter dependence for parametric controlled ordinary differential equations `x'(t) = F(p, x(t))` on real Banach and Hilbert spaces:

1. **First-order variational ODE and adjoint gradient identity**: differentiating `γ p t = x₀ + ∫ r in a..t, F(p, γ p r)` in `C(Icc a b, E)` via local superposition (`ContinuousMap.hasFDerivAt_of_eventually_apply_eq`) yields the variational ODE for `Dγ v`. Pairing against a backward co-state `V` solving `V'(t) = -(D_x F(p₀, γ p₀ t))^* V(t)` with `V(b) = ∇g(γ p₀ b)` via `Dynamics.adjoint_variational_identity` gives `∇_p (g(γ p b))|_{p=p₀} = ∫ t in a..b, (D_p F(p₀, γ p₀ t))^* V(t)`.
2. **Unconditional smooth parameter dependence on open domains**: applying the Banach-space implicit function theorem (`ContDiffOn.exists_isOpen_contDiffOn_implicitFunction`) to the Picard residual on `C(Icc a b, E)` with linearized Volterra invertibility via `ODE.nonautFlow` yields a `C¹` solution family `γ` around `x_star` inside open `s ⊆ P × E`, and combining with `ODE.existsUnique_backward_linear_sol_on_Icc` gives `(γ, V)` and the adjoint gradient formula unconditionally.

**Main declarations**

- `Dynamics.variational_ode_of_hasFDerivAt_param_ode`: variational ODE for `Dγ v`.
- `Dynamics.hasGradientAt_terminalCost_of_adjoint`, `Dynamics.gradient_terminalCost_of_adjoint`: adjoint gradient identity for differentiable terminal costs of parametric ODE trajectories.
- `Dynamics.exists_contDiffOn_autonomous_param_ode`: local `C¹` parameter dependence and uniqueness on open domains via the Banach-space implicit function theorem.
- `Dynamics.exists_adjoint_and_hasGradientAt_terminalCost`: combined existence, uniqueness, and adjoint gradient identity for parametric ODEs and backward co-states.

**Literature-linked results**

- *theorem, close match* — Proves the linearized variational ODE, smooth parameter dependence for autonomous ODEs, and the adjoint costate representation of the exact terminal-cost gradient. (5 declarations; Hager 1979; Zeidler 1989)

**Sources**: [Zeidler 1989](https://openalex.org/W2582171088), *Nonlinear Functional Analysis and Its Applications, II/A: Linear Monotone Operators*; [Aubin & Frankowska 2009](https://doi.org/10.1007/978-0-8176-4848-0), *Set-Valued Analysis*; [Hager 1979](https://doi.org/10.1137/0317026), *Lipschitz Continuity for Constrained Processes*


