# Bass Diffusion

Area `PaperLib.Dynamics.BassDiffusion` of DeepMind's PaperLib: 1 modules, 47 public theorems, 5 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BassDiffusion` | 47 | Bass Innovation–Imitation Diffusion Model |

### Bass Innovation–Imitation Diffusion Model

`PaperLib.Dynamics.BassDiffusion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/BassDiffusion.lean) · 47 public theorems · 5 definitions · 765 lines

This module develops the mathematical theory of the Bass (1969) innovation–imitation diffusion model $$ \frac{d\chi}{dt} = (p + q \chi(t))(1 - \chi(t)), \qquad \chi(0) = 0, $$ for innovation rate $p > 0$ and imitation rate $q \ge 0$, together with its forward-Euler discrete-time approximation:

1. **Closed-form cumulative adoption and adoption rate**: definitions of `Dynamics.bassCdf` and `Dynamics.bassPdf`, initial values at $t = 0$, denominator positivity, range in $[0, 1)$, strict positivity of the adoption rate, and long-time asymptotics as $t \to \infty$.
2. **Exact ODE and uniqueness**: verification that `Dynamics.bassCdf` solves the Bass initial-value problem everywhere on $\mathbb{R}$, strict monotonicity of `Dynamics.bassCdf`, integrating-factor uniqueness for solutions avoiding $1$ on $\mathbb{R}$ or $[0, \infty)$, and unconditional global uniqueness on $\mathbb{R}$ via local Lipschitz ODE uniqueness.
3. **Peak adoption time and unimodality**: definition of `Dynamics.bassPeakTime`, derivative of `Dynamics.bassPdf`, exact peak adoption level and peak rate when $q > 0$, positivity criterion $t^* > 0 \iff p < q$, strict unimodality around $t^*$, and monotone decay on $[0, \infty)$ when $q \le p$.
4. **Forward-Euler discrete Bass scheme**: definitions of `Dynamics.bassEulerCdf` and `Dynamics.bassEulerPdf`, forward invariance of $[0, 1]$ and monotonicity under $h (p + q) \le 1$, forward invariance of $[0, 1)$, strict positivity of the discrete rate, and strict monotonicity under the sharp non-degenerate step condition $h p < 1$ and $h (p + q) \le 1$ (equivalently $h (p + q) \le 1$ with $q > 0$ or $h p < 1$), together with convergence to $(1, 0)$ for all $h (p + q) \le 1$.
5. **Non-vacuity and sharpness witnesses**: concrete parameter evaluation at $(p, q, h) = (1 / 50, 2 / 5, 1)$, overshoot witness at $(p, q, h) = (1, 1, 2)$ showing $1 < \chi_1$ when $h (p + q) > 1$, and boundary-saturation witness at $(p, q, h) = (1, 0, 1)$ where $h (p + q) = 1$ with $q = 0$ hits $\chi_1 = 1$ in a single step.

**Main declarations**

- `Dynamics.bassCdf`, `Dynamics.bassPdf`, `Dynamics.bassCdf_zero`, `Dynamics.bassPdf_zero`, `Dynamics.bassDenom_pos`, `Dynamics.bassCdf_lt_one`, `Dynamics.bassCdf_nonneg`, `Dynamics.bassCdf_pos`, `Dynamics.bassCdf_mem_Ico`, `Dynamics.bassPdf_pos`, `Dynamics.tendsto_bassCdf_atTop`, `Dynamics.tendsto_bassPdf_atTop`.
- `Dynamics.bassPdf_eq_ode_rhs`, `Dynamics.hasDerivAt_bassCdf`, `Dynamics.hasDerivAt_bassCdf_ode`, `Dynamics.strictMono_bassCdf`, `Dynamics.eq_bassCdf_of_hasDerivAt_of_ne_one`, `Dynamics.eq_bassCdf_of_hasDerivAt_on_Ici`, `Dynamics.eq_bassCdf_of_hasDerivAt`.
- `Dynamics.bassPeakTime`, `Dynamics.hasDerivAt_bassPdf`, `Dynamics.bassCdf_bassPeakTime`, `Dynamics.bassPdf_bassPeakTime`, `Dynamics.bassPeakTime_pos_iff`, `Dynamics.strictMonoOn_bassPdf_Iic`, `Dynamics.strictAntiOn_bassPdf_Ici`, `Dynamics.isMaxOn_bassPdf_bassPeakTime`, `Dynamics.strictAntiOn_bassPdf_Ici_zero_of_le`, `Dynamics.isMaxOn_bassPdf_Ici_zero_of_le`.
- `Dynamics.bassEulerCdf`, `Dynamics.bassEulerPdf`, `Dynamics.bassEulerCdf_mem_Icc`, `Dynamics.bassEulerPdf_nonneg`, `Dynamics.monotone_bassEulerCdf`, `Dynamics.bassEulerCdf_mem_Ico`, `Dynamics.bassEulerPdf_pos`, `Dynamics.strictMono_bassEulerCdf`, `Dynamics.tendsto_bassEulerCdf`, `Dynamics.tendsto_bassEulerPdf`.
- `Dynamics.bassPeakTime_pos_witness`, `Dynamics.bassPdf_bassPeakTime_witness`, `Dynamics.bassEulerCdf_one_witness`, `Dynamics.bassEulerPdf_one_witness`, `Dynamics.one_lt_bassEulerCdf_sharpness`, `Dynamics.bassEulerCdf_one_boundary_saturation`.

**Literature-linked results**

- *theorem, exact match* — Existence and uniqueness of the closed-form Bass ODE solution, peak adoption-rate formula, and monotone convergence of the discrete forward-Euler Bass scheme. (4 declarations; Boswijk & Franses 2005; Satoh 2001)

**Sources**: [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Hairer, Nørsett & Wanner 1987](https://doi.org/10.1007/978-3-662-12607-3), *Solving Ordinary Differential Equations I*; [Boswijk & Franses 2005](https://doi.org/10.1198/073500104000000604), *On the Econometrics of the Bass Diffusion Model*; [Satoh 2001](https://doi.org/10.15807/jorsj.44.1), *A Discrete Bass Model and Its Parameter Estimation*


