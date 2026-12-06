# Lyapunov

Area `PaperLib.Dynamics.Lyapunov` of DeepMind's PaperLib: 8 modules, 140 public theorems, 51 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnnularGluing` | 1 | Monotone Smooth-Max Gluing Across Sublevel Annuli |
| `ConverseLyapunov` | 5 | Wilson's Smooth Converse Lyapunov Theorem for Globally Asymptotically Stable Systems |
| `Defs` | 43 | Global Asymptotic Stability, Smooth and Morse Lyapunov Functions, and $C^r$ Vector Field Spaces |
| `Isotopy` | 29 | Smooth Diffeomorphism Isotopies on $\mathbb{R}^n$ and Paths in $\mathcal{S}^r_0(\mathbb{R}^n)$ |
| `MarginalStability` | 5 | Marginal Stability, Semisimple Imaginary Eigenvalues, and Semidefinite Lyapunov Equations |
| `MasseraLyapunov` | 25 | Massera's Locally Lipschitz Converse Lyapunov Function |
| `MorseLyapunov` | 6 | Morse Lyapunov Functions for Hyperbolic Globally Asymptotically Stable Equilibria |
| `SmoothMollification` | 26 | Local Smooth Mollification of Massera's Lyapunov Function on Compact Sets |

### Monotone Smooth-Max Gluing Across Sublevel Annuli

`PaperLib.Dynamics.Lyapunov.AnnularGluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Lyapunov/AnnularGluing.lean) · 1 public theorems · 6 definitions · 1,257 lines

This module glues local `C^∞` strict Lyapunov approximations to Massera's locally Lipschitz Lyapunov function (`ODE.locallyLipschitzMassera`) across nested sublevel annuli `{2^{-(k+1)} ≤ W(x) ≤ 2^{k+1}}` using monotone `smoothMin` and `smoothMax` regularizations, producing a `C^∞` strict Lyapunov function on the punctured space `EuclideanSpace ℝ (Fin n) \ {0}` that vanishes continuously at the origin and remains comparable to `W(x)` on `{W(x) ≤ 1}`.

**Main declarations**

- `ODE.exists_open_smooth_lyapunov`: constructs `V_open : EuclideanSpace ℝ (Fin n) → ℝ` with `V_open 0 = 0`, `C^∞` away from `0`, `⟪gradient V_open x, g x⟫_ℝ < 0` for all `x ≠ 0`, and two-sided linear comparison with `ODE.locallyLipschitzMassera` on `{W(x) ≤ 1}`.

**Sources**: [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Wilson 1969](https://doi.org/10.1090/s0002-9947-1969-0251747-9), *Smoothing Derivatives of Functions and Applications*


### Wilson's Smooth Converse Lyapunov Theorem for Globally Asymptotically Stable Systems

`PaperLib.Dynamics.Lyapunov.ConverseLyapunov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Lyapunov/ConverseLyapunov.lean) · 5 public theorems · 1 definitions · 719 lines

This module proves Wilson's smooth converse Lyapunov theorem (Wilson 1969; Bacciotti and Rosier 2005, Theorem 2.4): if an autonomous vector field `f : EuclideanSpace ℝ (Fin n) → EuclideanSpace ℝ (Fin n)` of class `C^r` (`1 ≤ r`) is forward-complete globally asymptotically stable (`ODE.IsForwardCompleteGAS`) at an equilibrium `x₀`, then there exists a `C^∞`, coercive, positive-definite strict Lyapunov function `V : EuclideanSpace ℝ (Fin n) → ℝ` (`ODE.IsSmoothLyapunovFor f x₀ V`).

**Main declarations**

- `ODE.exists_isSmoothLyapunovFor_of_isForwardCompleteGAS`: every forward-complete globally asymptotically stable `C^r` (`1 ≤ r`) autonomous vector field on `EuclideanSpace ℝ (Fin n)` admits a smooth, coercive, strict Lyapunov function.
- `ODE.isForwardCompleteGAS_iff_exists_isSmoothLyapunovFor`: equivalence between forward-complete global asymptotic stability and existence of a smooth Lyapunov function for `C^r` (`1 ≤ r`) vector fields.
- `ODE.exists_isSmoothLyapunovFor_neg_id`, `ODE.not_exists_isSmoothLyapunovFor_zero`, `ODE.not_exists_isSmoothLyapunovFor_one`: active linear contraction witness and sharpness counterexamples showing attractivity and equilibrium vanishing cannot be omitted.

**Sources**: [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Massera 1956](https://doi.org/10.2307/1969955), *Contributions to Stability Theory*; [Wilson 1969](https://doi.org/10.1090/s0002-9947-1969-0251747-9), *Smoothing Derivatives of Functions and Applications*


### Global Asymptotic Stability, Smooth and Morse Lyapunov Functions, and $C^r$ Vector Field Spaces

`PaperLib.Dynamics.Lyapunov.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Lyapunov/Defs.lean) · 43 public theorems · 12 definitions · 913 lines

Flags: 1 formalization caveat

This module provides reusable foundations in `namespace ODE` for global asymptotic stability of autonomous ordinary differential equations $\dot{x} = f(x)$ on Euclidean spaces `EuclideanSpace ℝ (Fin n)`:

1. **Forward-complete global asymptotic stability (`ODE.IsForwardCompleteGAS`)**: forward completeness on $[0, \infty)$, Lyapunov stability, and global attractivity on $\mathbb{R}^n$.
2. **Smooth and Morse Lyapunov functions (`ODE.IsSmoothLyapunovFor`, `ODE.IsMorseFunction`, `ODE.IsMorseLyapunovFor`)**: smooth proper strict Lyapunov functions, non-degenerate critical point regularity, positive-definite Hessian at the equilibrium, and the global Lyapunov converse sufficiency theorem `ODE.IsForwardCompleteGAS.of_isSmoothLyapunovFor`.
3. **Global quadraticizable class (`ODE.quadLyapunovClass`) and diffeomorphism pushforward (`ODE.pushforwardVectorField`)**: smooth nonnegative functions globally conjugate via $C^\infty$ diffeomorphisms to $y \mapsto \inf V + \|y\|_2^2$, and invariance of smooth and Morse Lyapunov certificates under diffeomorphisms.
4. **Compact-open $C^r$ spaces of stable vector fields (`ODE.crCompactOpenTopology`, `ODE.GasVectorFieldSpace`, `ODE.HyperbolicGasVectorFieldSpace`)**: the weak (compact-open) $C^r$ topology induced by iterated Fréchet derivatives up to order $r \in \mathbb{N}_{\ge 1} \cup \{\infty\}$, and the subspace of systems with hyperbolic equilibrium at the origin.
5. **External conditional hypotheses (`ODE.BoumalCriscitielloRebjockQuadraticization`, `ODE.KvalheimPathConnectedGasFiveImpliesSPC4`)**: canonical `Prop` predicates capturing the global quadraticization of coercive Morse functions (Boumal, Criscitiello, and Rebjock, 2026) and the dimension-five path-connectedness implication for the smooth four-dimensional Poincaré conjecture (Kvalheim, 2025).

**Main declarations**

- `ODE.IsForwardCompleteGAS`: forward-complete global asymptotic stability of an equilibrium.
- `ODE.IsSmoothLyapunovFor`: smooth, coercive, strict Lyapunov function certifying stability.
- `ODE.IsForwardCompleteGAS.of_isSmoothLyapunovFor`: existence of a smooth Lyapunov function implies forward-complete global asymptotic stability for $C^1$ vector fields.
- `ODE.IsMorseFunction`, `ODE.IsMorseLyapunovFor`: Morse functions and Lyapunov functions with positive-definite Hessian at the equilibrium.
- `ODE.quadLyapunovClass`: class $\mathscr{V}$ of $C^\infty$ functions globally quadraticizable by a $C^\infty$ diffeomorphism.
- `ODE.pushforwardVectorField`: pushforward $(\varphi_* f)(y) = D\varphi(\varphi^{-1}(y)) (f(\varphi^{-1}(y)))$ of a vector field under a global diffeomorphism.
- `ODE.crCompactOpenTopology`, `ODE.GasVectorFieldSpace`, `ODE.HyperbolicGasVectorFieldSpace`: spaces $\mathcal{S}^r_0(\mathbb{R}^n)$ and $\mathcal{HS}^r_0(\mathbb{R}^n)$ equipped with the compact-open $C^r$ topology.
- `ODE.BoumalCriscitielloRebjockQuadraticization`, `ODE.KvalheimPathConnectedGasFiveImpliesSPC4`: explicit `Prop` predicates for the external global quadraticization and dimension-five SPC4 implications.

**Sources**: [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Milnor 1963](https://doi.org/10.1515/9781400881802), *Morse Theory*; [Wilson 1967](https://doi.org/10.1016/0022-0396(67)90035-6), *The structure of the level surfaces of a Lyapunov function*


### Smooth Diffeomorphism Isotopies on $\mathbb{R}^n$ and Paths in $\mathcal{S}^r_0(\mathbb{R}^n)$

`PaperLib.Dynamics.Lyapunov.Isotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Lyapunov/Isotopy.lean) · 29 public theorems · 12 definitions · 1,387 lines

This module develops smooth isotopy results on Euclidean space `EuclideanSpace ℝ (Fin n)` and their applications to spaces of globally asymptotically stable vector fields:

1. **Orientation-reversing hyperplane reflection (`ODE.reflectionDiffeomorph`)**: the involutive linear isometry negating the first coordinate, used to orient global quadraticizing diffeomorphisms (`ODE.exists_orientationPreserving_quadLyapunov_diffeo`).
2. **Smooth diffeomorphism isotopies (`ODE.SmoothDiffeomorphIsotopy`)**: smooth one-parameter families of global $C^\infty$ diffeomorphisms with jointly $C^\infty$ forward and inverse evaluation maps, closed under smooth reparameterized concatenation (`trans`).
3. **Smooth isotopy to the identity on $\mathbb{R}^n$ (Milnor 1965, p. 34; `ODE.exists_smoothDiffeomorphIsotopy_id_of_pos_det`)**: every orientation-preserving global $C^\infty$ diffeomorphism $\varphi : \mathbb{R}^n \to \mathbb{R}^n$ fixing $0$ is smoothly isotopic to $\mathrm{id}_{\mathbb{R}^n}$ through diffeomorphisms fixing $0$, constructed via Hadamard radial scaling to $D\varphi(0)$ (`ODE.hadamardLinearizationIsotopy`) followed by a smooth path in $\mathrm{GL}^+_n(\mathbb{R})$ (`ODE.exists_smoothPath_posDet_matrix`).
4. **Paths in $\mathcal{S}^r_0(\mathbb{R}^n)$ (`ODE.continuous_pushforwardVectorField_isotopy`, `ODE.pathConnectedSpace_gasVectorFieldSpace_of_forall_quadLyapunov`)**: pushing forward a stable vector field along a smooth isotopy fixing $0$ yields a continuous path in the compact-open $C^r$ topology, and straight-line interpolation to $f_c(y) = -y$ proves path-connectedness of $\mathcal{S}^r_0(\mathbb{R}^n)$ whenever every system admits a smooth Lyapunov function in $\mathscr{V}$.

**Main declarations**

- `ODE.reflectionDiffeomorph`, `ODE.exists_orientationPreserving_quadLyapunov_diffeo`: orienting global quadraticizing diffeomorphisms by reflection.
- `ODE.SmoothDiffeomorphIsotopy`: bundled smooth isotopy of global $C^\infty$ diffeomorphisms.
- `ODE.hadamardLinearizationIsotopy`: Hadamard radial isotopy from $D\varphi(0)$ to $\varphi$.
- `ODE.exists_smoothPath_posDet_matrix`: smooth path-connectedness of $\mathrm{GL}^+_n(\mathbb{R})$.
- `ODE.exists_smoothDiffeomorphIsotopy_id_of_pos_det`: smooth isotopy from $\mathrm{id}_{\mathbb{R}^n}$ to any $\varphi \in \mathrm{Diff}^+(\mathbb{R}^n)$ fixing $0$.
- `ODE.pathConnectedSpace_gasVectorFieldSpace_of_forall_quadLyapunov`: path-connectedness of $\mathcal{S}^r_0(\mathbb{R}^n)$ under universal quadraticizable Lyapunov certificates.

**Sources**: [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Milnor 1963](https://doi.org/10.1515/9781400881802), *Morse Theory*; [Wilson 1967](https://doi.org/10.1016/0022-0396(67)90035-6), *The structure of the level surfaces of a Lyapunov function*


### Marginal Stability, Semisimple Imaginary Eigenvalues, and Semidefinite Lyapunov Equations

`PaperLib.Dynamics.Lyapunov.MarginalStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Lyapunov/MarginalStability.lean) · 5 public theorems · 3 definitions · 1,099 lines

This module develops the linear-algebraic characterization of continuous-time marginal stability for real matrices $A \in \mathbb{R}^{n \times n}$:

**Main declarations**

- `Matrix.IsSemisimpleComplexEigenvalue`: predicate asserting that a complex eigenvalue $\lambda$ of a real matrix $A$ is semisimple, i.e., $\ker((A_{\mathbb{C}} - \lambda I)^2) = \ker(A_{\mathbb{C}} - \lambda I)$ (equivalently, geometric multiplicity equals algebraic multiplicity and no nontrivial Jordan block occurs at $\lambda$).
- `Matrix.isSemisimpleComplexEigenvalue_iff_finrank_eq_rootMultiplicity`: equivalence between kernel stabilization at order $1$ and equality of geometric and algebraic multiplicities.
- `Matrix.exists_posDef_lyapunovSemidef_iff`: necessary and sufficient spectral condition for existence of a symmetric positive-definite matrix $H \succ 0$ solving $HA + A^{\mathsf{T}} H \preceq 0$.
- `Matrix.not_exists_posDef_lyapunovSemidef_jordanBlockZero`: sharpness witness showing the nilpotent Jordan block $\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ admits no $H \succ 0$ with $HA + A^{\mathsf{T}} H \preceq 0$.

**Sources**: [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*


### Massera's Locally Lipschitz Converse Lyapunov Function

`PaperLib.Dynamics.Lyapunov.MasseraLyapunov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Lyapunov/MasseraLyapunov.lean) · 25 public theorems · 8 definitions · 1,420 lines

This module constructs Massera's locally Lipschitz, coercive, positive-definite converse Lyapunov function (Massera 1949, *Ann. of Math.* 50, 705–721) for forward-complete globally asymptotically stable (`ODE.IsForwardCompleteGAS`) autonomous vector fields on `EuclideanSpace ℝ (Fin n)`, together with equilibrium translation and speed-normalization reductions.

**Main declarations**

- `ODE.isForwardCompleteGAS_shift_zero`, `ODE.isSmoothLyapunovFor_of_shift_zero`: translation invariance of global asymptotic stability and smooth Lyapunov functions to the origin.
- `ODE.normalizedVectorField`, `ODE.isForwardCompleteGAS_normalizedVectorField`, `ODE.isSmoothLyapunovFor_of_normalizedVectorField`: smooth speed normalization `g(x) = (1 + ‖x‖^2 + ‖f(x)‖^2)⁻¹ • f(x)` preserving forward-complete global asymptotic stability and smooth Lyapunov functions.
- `ODE.locallyLipschitzMassera`: Massera's locally Lipschitz, coercive, positive-definite Lyapunov function for bounded locally Lipschitz globally asymptotically stable systems.
- `ODE.locallyLipschitzMassera_flow_sub_le`, `ODE.locallyLipschitzMassera_coercive`, `ODE.exists_lipschitzOnWith_locallyLipschitzMassera`: quantitative decay, coercivity, and local Lipschitz bounds for `ODE.locallyLipschitzMassera`.

**Sources**: [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Massera 1949](https://doi.org/10.2307/1969558), *On Liapounoff's Conditions of Stability*; [Massera 1956](https://doi.org/10.2307/1969955), *Contributions to Stability Theory*


### Morse Lyapunov Functions for Hyperbolic Globally Asymptotically Stable Equilibria

`PaperLib.Dynamics.Lyapunov.MorseLyapunov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Lyapunov/MorseLyapunov.lean) · 6 public theorems · 5 definitions · 1,273 lines

This module proves the global existence of smooth Morse Lyapunov functions for $C^r$ ($r \ge 1$) autonomous vector fields on `EuclideanSpace ℝ (Fin n)` admitting a hyperbolic globally asymptotically stable equilibrium, together with the underlying spectral-stability and local quadratic Lyapunov constructions:

1. **Hyperbolic Lyapunov-stable equilibria are Hurwitz stable (`ODE.isHurwitzStable_fderiv_of_isLyapunovStable`)**: if $f \in C^1(\mathbb{R}^n, \mathbb{R}^n)$ has a Lyapunov-stable equilibrium $x_0$ with spectrally hyperbolic linearization $Df(x_0)$, then $Df(x_0)$ is Hurwitz stable (proved via real block-diagonalization and a Chetaev quadratic energy barrier on the unstable block).
2. **Local quadratic Lyapunov functions (`ODE.exists_local_quadratic_lyapunov_of_isHurwitzStable`)**: when $f(x_0) = 0$ and $Df(x_0)$ is Hurwitz stable, the continuous-time Lyapunov quadratic form $V_q(x) = Df(x_0).\mathrm{lyapunovQuadratic}(x - x_0)$ is $C^\infty$, positive definite with positive-definite Hessian at $x_0$, and strictly decreasing along $f$ on an open ball $B(x_0, r_0) \setminus \{x_0\}$.
3. **Global Morse Lyapunov gluing (`ODE.exists_isMorseLyapunovFor_of_isSmoothLyapunovFor`)**: combining a global smooth Lyapunov function $V_\infty$ with a local quadratic Lyapunov function $V_q$ via a monotone smooth step transition on a compact sublevel annulus yields a global $C^\infty$ Morse Lyapunov function $V_M$ satisfying $V_M(x) = \varepsilon V_q(x)$ near $x_0$ and $V_M(x) = V_\infty(x)$ outside a compact neighborhood of $x_0$.

**Main declarations**

- `ODE.isHurwitzStable_fderiv_of_isLyapunovStable`: spectral hyperbolicity plus Lyapunov stability implies Hurwitz stability of $Df(x_0)$.
- `ODE.exists_local_quadratic_lyapunov_of_isHurwitzStable`: local $C^\infty$ quadratic Lyapunov function with positive-definite Hessian at a Hurwitz-stable equilibrium.
- `ODE.exists_isMorseLyapunovFor_of_isSmoothLyapunovFor`: global smooth Morse Lyapunov function obtained by monotone annulus gluing of $V_q$ and $V_\infty$.
- `ODE.exists_isMorseLyapunovFor_of_isSpectrallyHyperbolic`: global smooth Morse Lyapunov function for any $C^r$ ($1 \le r$) forward-complete globally asymptotically stable vector field with spectrally hyperbolic linearization at $x_0$, combining Wilson's smooth converse Lyapunov theorem with `ODE.exists_isMorseLyapunovFor_of_isSmoothLyapunovFor`.
- `ODE.exists_isMorseLyapunovFor_neg_id_witness`, `ODE.not_isHurwitzStable_fderiv_negCube_witness`: base-case and non-hyperbolic sharpness witnesses.

**Sources**: [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Wilson 1967](https://doi.org/10.1016/0022-0396(67)90035-6), *The structure of the level surfaces of a Lyapunov function*; [Wilson 1969](https://doi.org/10.1090/s0002-9947-1969-0251747-9), *Smoothing Derivatives of Functions and Applications*


### Local Smooth Mollification of Massera's Lyapunov Function on Compact Sets

`PaperLib.Dynamics.Lyapunov.SmoothMollification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Lyapunov/SmoothMollification.lean) · 26 public theorems · 4 definitions · 850 lines

This module constructs `C^∞` strict Lyapunov approximations to Massera's locally Lipschitz Lyapunov function (`ODE.locallyLipschitzMassera`) on compact subsets of `EuclideanSpace ℝ (Fin n) \ {0}` by short-time flow averaging followed by convolution with a radial `C^∞` bump function.

**Main declarations**

- `ODE.exists_smooth_lyapunov_on_compact`: for any compact set `K` not containing the origin and any `ε > 0`, there exists `V : EuclideanSpace ℝ (Fin n) → ℝ` of class `C^∞` within `ε` of `ODE.locallyLipschitzMassera` on `K` and satisfying `⟪gradient V x, g x⟫_ℝ < 0` on `K`.

**Sources**: [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Wilson 1969](https://doi.org/10.1090/s0002-9947-1969-0251747-9), *Smoothing Derivatives of Functions and Applications*


