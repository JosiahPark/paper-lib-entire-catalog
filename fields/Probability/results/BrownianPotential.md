# Brownian Potential

Area `PaperLib.Probability.BrownianPotential` of DeepMind's PaperLib: 9 modules, 236 public theorems, 28 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ControlledConvergence` | 41 | Cornea's Controlled Boundary Convergence and Harmonic Dirichlet Uniqueness |
| `FeynmanKacBoundary` | 3 | Chen–Williams–Zhao Boundary Feynman–Kac Duhamel Representation and Regularity |
| `FeynmanKacPotential` | 36 | Stopped Feynman–Kac Multiplicative Functionals, Semigroups, and Gauge Bounds |
| `FeynmanKacResolvent` | 3 | Chung–Zhao Feynman–Kac Resolvent Identity and Controlled Schrödinger Uniqueness |
| `GreenKernel` | 40 | Ambient Brownian Newtonian Kernel, Killed Green Kernel, and Occupation Times |
| `GreenPotentialRegularity` | 39 | Chung–Zhao Green Potential Regularity, Weak Schrödinger Operators, and Radial Eigenfunctions |
| `HarmonicMeasure` | 29 | Brownian Harmonic Measure, Stopped Reproduction, and Ball Exit Moments |
| `HarmonicResolutivity` | 13 | Port–Stone Harmonicity and Controlled Resolutivity of Brownian Harmonic Measure |
| `KatoGreen` | 32 | Kato-Class Weights, Green-Tight Operators, and Three-Dimensional Sharpness |

### Cornea's Controlled Boundary Convergence and Harmonic Dirichlet Uniqueness

`PaperLib.Probability.BrownianPotential.ControlledConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianPotential/ControlledConvergence.lean) · 41 public theorems · 3 definitions · 1,459 lines

This module develops A. Cornea's filter-theoretic calculus of controlled boundary convergence $h \xrightarrow{k} f$ on open domains and establishes uniqueness for the Dirichlet problem with extended-real discontinuous boundary data under lower-semicontinuous superharmonic control functions, proved under standard Lean axioms.

**Main declarations**

- `Filter.TendstoControlled`: Cornea's controlled boundary convergence $h \xrightarrow{k} f$ on a set $D \subseteq X$ with nonnegative control $k$ and extended-real boundary data $f \colon X \to \mathrm{EReal}$.
- `Filter.eventually_le_iff_limsup_lt_top`: equivalence between eventual upper boundedness of $k$ along $\mathcal{N}_A(y)$ and $\limsup_{A \ni x \to y} (k(x) : \mathrm{EReal}) < \top$.
- `Filter.TendstoControlled.tendsto_sub_div_one_add`: global damped ratio limit $\lim_{D \ni x \to y} \frac{h(x) - f(y)}{1 + k(x)} = 0$ on first-countable $T_1$ spaces.
- `Filter.TendstoControlled.sub_self_zero`: difference cancellation $h_1 - h_2 \xrightarrow{k_1 + k_2} 0$ for arbitrary extended-real boundary data $f \colon X \to \mathrm{EReal}$.
- `Filter.TendstoControlled.linear_combination`, `Filter.TendstoControlled.mono_control`, `Filter.TendstoControlled.add_zero_limit`: linearity, affine control domination, and stability under boundary-vanishing perturbations.
- `Filter.tendstoControlled_iff_tendsto_nhdsWithin_of_bddAbove` and `Filter.continuousOn_frontier_of_tendsto_nhdsWithin`: equivalence with classical boundary convergence for bounded controls and automatic continuity of classical boundary traces.
- `Filter.tendstoControlled_of_monotone_series`: Cornea's monotone series-control convergence theorem for nondecreasing sequences with summable remainder majorant.
- `InnerProductSpace.IsSuperharmonicOn` and `InnerProductSpace.IsResolutiveControlled`: lower-semicontinuous locally integrable superharmonic functions on inner product spaces, convex cone closure, inclusion of harmonic and continuous superharmonic functions, and resolutive boundary data.
- `InnerProductSpace.HarmonicOnNhd.eqOn_zero_of_tendstoControlled` and `InnerProductSpace.HarmonicOnNhd.eqOn_of_tendstoControlled`: uniqueness of harmonic solutions to the Dirichlet problem under superharmonic-controlled boundary convergence on bounded open sets.

**Sources**: [Armitage & Gardiner 2001](https://doi.org/10.1007/978-1-4471-0233-5), *Classical Potential Theory*; [Doob 2001](https://doi.org/10.1007/978-3-642-56573-1), *Classical Potential Theory and Its Probabilistic Counterpart*; [Beznea & Boboc 2004](https://doi.org/10.1007/978-1-4020-2497-9), *Potential Theory and Right Processes*; [Cornea 1998](https://doi.org/10.1142/9789812817297_0013), *Applications of Controlled Convergence in Analysis*; [Port & Stone 1978](https://doi.org/10.1016/b978-0-125-61850-2.x5001-1), *Brownian Motion and Classical Potential Theory*


### Chen–Williams–Zhao Boundary Feynman–Kac Duhamel Representation and Regularity

`PaperLib.Probability.BrownianPotential.FeynmanKacBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianPotential/FeynmanKacBoundary.lean) · 3 public theorems · 1 definitions · 828 lines

This module proves the boundary Duhamel representation for the stopped Brownian Feynman–Kac boundary operator $H_D^q \phi$ on a bounded open set $D \subseteq \mathbb{R}^d$ ($d \ge 3$) with nonpositive Green-tight potential $q \le 0$ and bounded Borel boundary data $\phi$: \[ (H_D^q \phi)(x) - (H_D \phi)(x) = G_D\bigl(q \cdot H_D^q \phi\bigr)(x) \qquad (x \in D), \] together with interior continuity, weak Schrödinger regularity $\frac{1}{2}\Delta(H_D^q \phi) + q H_D^q \phi = 0$, and the existence of a nonnegative Borel harmonic control $k = H_D g$ such that $H_D^q \phi \xrightarrow{k} \phi$ on connected bounded regular domains, proved in Lean with standard axioms.

**Main declarations**

- `ProbabilityTheory.brownianFeynmanKacBoundaryOp_sub_harmonicOp_eq_greenPotential`: Chen–Williams–Zhao boundary Duhamel formula $(H_D^q \phi)(x) - (H_D \phi)(x) = G_D(q \cdot H_D^q \phi)(x)$.
- `ProbabilityTheory.isWeakSchrodingerOn_brownianFeynmanKacBoundaryOp`: interior continuity, uniform bound, and weak Schrödinger equation $\frac{1}{2}\Delta(H_D^q \phi) + q H_D^q \phi = 0$ on bounded regular open sets.
- `ProbabilityTheory.exists_harmonicControl_brownianFeynmanKacBoundaryOp`: existence of a nonnegative Borel function $g$ with harmonic $k = H_D g$ controlling $H_D^q \phi \xrightarrow{k} \phi$ on connected bounded regular open sets.

**Sources**: [Chung & Zhao 1995](https://doi.org/10.1007/978-3-642-57856-4), *From Brownian Motion to Schrödinger's Equation*; [Port & Stone 1978](https://doi.org/10.1016/b978-0-125-61850-2.x5001-1), *Brownian Motion and Classical Potential Theory*; [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Zhao 1986](https://doi.org/10.1016/s0022-247x(86)80001-4), *Green function for Schrödinger operator and conditioned Feynman-Kac gauge*; [Aizenman & Simon 1982](https://doi.org/10.1002/cpa.3160350206), *Brownian motion and Harnack inequality for Schrödinger operators*; [Chung & Rao 1981](https://doi.org/10.1007/978-1-4612-3938-3_1), *Feynman-Kac Functional and the Schrödinger Equation*


### Stopped Feynman–Kac Multiplicative Functionals, Semigroups, and Gauge Bounds

`PaperLib.Probability.BrownianPotential.FeynmanKacPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianPotential/FeynmanKacPotential.lean) · 36 public theorems · 4 definitions · 1,025 lines

Flags: 1 formalization caveat

This module constructs the stopped Brownian Feynman–Kac multiplicative functional $e_q(t)$, the killed Feynman–Kac semigroup $T_t^q$, its potential operator $V^q$, and the boundary Feynman–Kac gauge operator $H_D^q$ on open subsets $D \subseteq \mathbb{R}^d$. For nonpositive Green-tight potentials $q \le 0$ on bounded open sets in transient dimensions $d \ge 3$, we establish joint measurability, Tonelli/Fubini semigroup-time representation, Green-potential domination, mean-exit-time upper bounds, Jensen's gauge lower bound $\mathrm{e}^{-c_d \|U\|_D} \le \mathbb{E}^x[e_{-U}(\tau_D)]$, two-sided boundary sandwich bounds, and exponential Lipschitz contraction estimates, proved under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.brownianStoppedFeynmanKacExp`, `ProbabilityTheory.brownianFeynmanKacSemigroup`, `ProbabilityTheory.brownianFeynmanKacPotential`, `ProbabilityTheory.brownianFeynmanKacBoundaryOp`: stopped Feynman–Kac functional $e_q(t)$, killed semigroup $T_t^q$, potential operator $V^q$, and boundary Feynman–Kac operator $H_D^q$.
- `ProbabilityTheory.brownianFeynmanKacPotential_eq_integral_semigroup_of_three_le`, `ProbabilityTheory.brownianFeynmanKacPotential_eq_integral_semigroup_of_isBounded`, `ProbabilityTheory.brownianFeynmanKacPotential_one_le_exitTime`: Tonelli/Fubini semigroup-time representation, domination $|(V^q f)(x)| \le (G_D |f|)(x)$, and exit-time bound $(V^q 1)(x) \le \mathbb{E}^x[\tau_D] \le R^2 / d$.
- `ProbabilityTheory.exp_neg_le_brownianFeynmanKacBoundaryOp_one`, `ProbabilityTheory.brownianFeynmanKacBoundaryOp_sandwich`, `ProbabilityTheory.abs_sub_brownianFeynmanKacBoundaryOp_le`: Jensen gauge lower bound, two-sided slice bounds for $H_D^q \phi$, and exponential-difference contraction bound.

**Sources**: [Chung & Zhao 1995](https://doi.org/10.1007/978-3-642-57856-4), *From Brownian Motion to Schrödinger's Equation*; [Doob 2001](https://doi.org/10.1007/978-3-642-56573-1), *Classical Potential Theory and Its Probabilistic Counterpart*; [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Aizenman & Simon 1982](https://doi.org/10.1002/cpa.3160350206), *Brownian motion and Harnack inequality for Schrödinger operators*; [Zhao 1986](https://doi.org/10.1016/s0022-247x(86)80001-4), *Green function for Schrödinger operator and conditioned Feynman-Kac gauge*; [Chung & Rao 1981](https://doi.org/10.1007/978-1-4612-3938-3_1), *Feynman-Kac Functional and the Schrödinger Equation*


### Chung–Zhao Feynman–Kac Resolvent Identity and Controlled Schrödinger Uniqueness

`PaperLib.Probability.BrownianPotential.FeynmanKacResolvent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianPotential/FeynmanKacResolvent.lean) · 3 public theorems · 1 definitions · 1,155 lines

This module establishes the two analytic-probabilistic results linking stopped Brownian Feynman–Kac potentials to weak Schrödinger boundary value problems on bounded open domains $D \subseteq \mathbb{R}^d$ ($d \ge 3$) for nonpositive Green-tight potentials $q \le 0$:

1. **Chung–Zhao Feynman–Kac resolvent identity**: $(V^q f)(x) = (G_D f)(x) + V^q(q \cdot G_D f)(x)$ whenever $G_D |f|$ is finite and bounded on $D$, proved via the exponential fundamental theorem of calculus and Wiener path gluing (`gluePathD`).
2. **Controlled Schrödinger Dirichlet uniqueness**: any two bounded continuous weak solutions on a bounded regular open set $D$ to $\frac{1}{2}\Delta u + q u = 0$ converging to an extended-real boundary datum $\phi$ controlled by superharmonic functions $k_1, k_2$ coincide on $D$, proved in standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.brownianFeynmanKacPotential_resolvent_eq`, `ProbabilityTheory.brownianFeynmanKacPotential_resolvent_eq_of_isGreenTight`: Chung–Zhao nonpositive Feynman–Kac resolvent equation $V^q f = G_D f + V^q(q \cdot G_D f)$.
- `ProbabilityTheory.eqOn_of_isWeakSchrodingerOn_tendstoControlled`: uniqueness of bounded continuous weak solutions of $\frac{1}{2}\Delta u + q u = 0$ under superharmonic-controlled boundary convergence.

**Sources**: [Chung & Zhao 1995](https://doi.org/10.1007/978-3-642-57856-4), *From Brownian Motion to Schrödinger's Equation*; [Port & Stone 1978](https://doi.org/10.1016/b978-0-125-61850-2.x5001-1), *Brownian Motion and Classical Potential Theory*; [Doob 2001](https://doi.org/10.1007/978-3-642-56573-1), *Classical Potential Theory and Its Probabilistic Counterpart*; [Zhao 1986](https://doi.org/10.1016/s0022-247x(86)80001-4), *Green function for Schrödinger operator and conditioned Feynman-Kac gauge*; [Chung & Rao 1981](https://doi.org/10.1007/978-1-4612-3938-3_1), *Feynman-Kac Functional and the Schrödinger Equation*; [Aizenman & Simon 1982](https://doi.org/10.1002/cpa.3160350206), *Brownian motion and Harnack inequality for Schrödinger operators*


### Ambient Brownian Newtonian Kernel, Killed Green Kernel, and Occupation Times

`PaperLib.Probability.BrownianPotential.GreenKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianPotential/GreenKernel.lean) · 40 public theorems · 4 definitions · 1,178 lines

Flags: 1 formalization caveat

This module develops the killed Green kernel and occupation-time representation for standard $d$-dimensional Brownian motion killed upon exiting an open domain $D \subseteq \mathbb{R}^d$, proved under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.brownianNewtonianConst`, `ProbabilityTheory.brownianNewtonianKernel`: the Brownian Newtonian constant $c_d = \Gamma(d / 2 - 1) / (2 \pi^{d / 2}) = 2 / (d (d - 2) \omega_d)$ and ambient Brownian Newtonian kernel $N_d(z) = c_d \|z\|^{2 - d}$ ($d \ge 3$), equal to twice `TauCeti.newtonianKernel`.
- `ProbabilityTheory.greenFunction_gaussianWholeSpaceKernel`: ambient Gaussian time-integral identity $\int_0^\infty p(t, x, y)\,\mathrm{d}t = N_d(x - y)$ for $d \ge 3$ and $x \neq y$.
- `ProbabilityTheory.brownianGreenFunction`, `ProbabilityTheory.brownianGreenPotential`: killed Brownian Green kernel $G_D(x, y) = \int_0^\infty p_D(t, x, y)\,\mathrm{d}t$ and Green potential operator $(G_D f)(x) = \int_D G_D(x, y) f(y)\,\mathrm{d}y$.
- `ProbabilityTheory.brownianGreenFunction_le_newtonian`, `ProbabilityTheory.brownianGreenFunction_eq_sub`: Newtonian domination $0 \le G_D(x, y) \le N_d(x - y)$ (including diagonal vanishing $G_D(x, x) = 0$ via on-diagonal short-time divergence) and the Hunt–Doob Green subtraction identity on $D$.
- `ProbabilityTheory.lintegral_occupation_eq_green`, `ProbabilityTheory.integral_occupation_eq_brownianGreenPotential`: extended-nonnegative and signed Bochner occupation-time identities $\mathbb{E}^x[\int_0^{\tau_D} f(X_t)\,\mathrm{d}t] = (G_D f)(x)$.

**Sources**: [Port & Stone 1978](https://doi.org/10.1016/b978-0-125-61850-2.x5001-1), *Brownian Motion and Classical Potential Theory*; [Chung & Zhao 1995](https://doi.org/10.1007/978-3-642-57856-4), *From Brownian Motion to Schrödinger's Equation*; [Doob 2001](https://doi.org/10.1007/978-3-642-56573-1), *Classical Potential Theory and Its Probabilistic Counterpart*; [Hunt 1957](https://doi.org/10.1215/ijm/1255378505), *Markoff processes and potentials I*; [Zhao 1986](https://doi.org/10.1016/s0022-247x(86)80001-4), *Green function for Schrödinger operator and conditioned Feynman-Kac gauge*; [Aizenman & Simon 1982](https://doi.org/10.1002/cpa.3160350206), *Brownian motion and Harnack inequality for Schrödinger operators*


### Chung–Zhao Green Potential Regularity, Weak Schrödinger Operators, and Radial Eigenfunctions

`PaperLib.Probability.BrownianPotential.GreenPotentialRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianPotential/GreenPotentialRegularity.lean) · 39 public theorems · 4 definitions · 1,227 lines

Flags: 1 formalization caveat

This module establishes the Hunt–Doob stochastic Dirichlet representation of the killed Brownian Green kernel, Chung–Zhao continuity, boundary vanishing, and the distributional Poisson equation $\frac{1}{2}\Delta(G_D q) = -q$ for Green potentials of Green-tight weights on bounded regular open sets $D \subseteq \mathbb{R}^d$ ($d \ge 3$), develops weak (distributional) solutions of the steady Schrödinger equation $\frac{1}{2}\Delta u + q u = 0$ with Weyl Green-potential cancellation, and proves exterior-sphere regularity of Euclidean balls together with the smooth three-dimensional radial Dirichlet eigenfunction counterexample on $B(0, 1) \subset \mathbb{R}^3$, proved under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.brownianGreenFunction_eq_sub_brownianHarmonicOp`, `ProbabilityTheory.continuousOn_brownianGreenFunction_left_offDiag`, `ProbabilityTheory.tendsto_brownianGreenFunction_nhdsWithin_zero`: Hunt–Doob Green subtraction via `brownianHarmonicOp`, off-diagonal continuity, and boundary vanishing of $G_D(\cdot, y)$.
- `ProbabilityTheory.continuousOn_brownianGreenPotential_of_isGreenTight`, `ProbabilityTheory.tendsto_brownianGreenPotential_nhdsWithin_zero_of_isGreenTight`, `ProbabilityTheory.measurable_brownianGreenPotential_of_isGreenTight`, `ProbabilityTheory.integral_brownianGreenPotential_mul_laplacian_testFunction`, `ProbabilityTheory.integral_brownianGreenPotential_mul_laplacian_of_isGreenTight`: Chung–Zhao interior continuity, boundary vanishing, measurability, and distributional Poisson identity for Green potentials of Green-tight weights on bounded regular open sets.
- `ProbabilityTheory.IsWeakSchrodingerOn`, `ProbabilityTheory.isWeakSchrodingerOn_iff_testFunction`, `ProbabilityTheory.isWeakSchrodingerOn_brownianGreenPotential`, `ProbabilityTheory.isWeakSchrodingerOn_of_contDiffOn`, `ProbabilityTheory.harmonicOnNhd_sub_brownianGreenPotential_of_isWeakSchrodingerOn`: distributional solutions of $\frac{1}{2}\Delta u + q u = 0$, linearity, Duhamel and classical $C^2$ bridges, and Weyl harmonicity of $v - G_D(q v)$.
- `ProbabilityTheory.isBarrier_ball`, `ProbabilityTheory.radialSchrodingerEigenfun`, `ProbabilityTheory.contDiff_radialSchrodingerEigenfun`, `ProbabilityTheory.laplacian_radialSchrodingerEigenfun`, `ProbabilityTheory.radialSchrodingerEigenfun_counterexample_unitBall_three`: exterior-sphere barrier regularity of Euclidean balls ($d \ge 3$) and the smooth 3D radial eigenfunction showing failure of Schrödinger Dirichlet uniqueness for resonant positive Kato potentials.

**Sources**: [Chung & Zhao 1995](https://doi.org/10.1007/978-3-642-57856-4), *From Brownian Motion to Schrödinger's Equation*; [Port & Stone 1978](https://doi.org/10.1016/b978-0-125-61850-2.x5001-1), *Brownian Motion and Classical Potential Theory*; [Armitage & Gardiner 2001](https://doi.org/10.1007/978-1-4471-0233-5), *Classical Potential Theory*; [Aizenman & Simon 1982](https://doi.org/10.1002/cpa.3160350206), *Brownian motion and Harnack inequality for Schrödinger operators*; [Zhao 1986](https://doi.org/10.1016/s0022-247x(86)80001-4), *Green function for Schrödinger operator and conditioned Feynman-Kac gauge*; [Chung & Rao 1981](https://doi.org/10.1007/978-1-4612-3938-3_1), *Feynman-Kac Functional and the Schrödinger Equation*; [Hunt 1957](https://doi.org/10.1215/ijm/1255378505), *Markoff processes and potentials I*


### Brownian Harmonic Measure, Stopped Reproduction, and Ball Exit Moments

`PaperLib.Probability.BrownianPotential.HarmonicMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianPotential/HarmonicMeasure.lean) · 29 public theorems · 4 definitions · 683 lines

This module constructs Brownian harmonic measure $\omega_D^x$ and the stochastic Dirichlet operator $H_D f$ on open subsets $D \subseteq \mathbb{R}^d$, proves stopped harmonic reproduction $(H_V u)(z) = u(z)$ for functions harmonic near $\overline{V}$, and establishes the exact ball mean exit time $\mathbb{E}^x[\tau_{B(0, R)}] = (R^2 - \|x\|^2) / d$ together with bounded-domain exit-time bounds, proved under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.brownianHarmonicMeasure`, `ProbabilityTheory.brownianHarmonicMeasure_def`, `ProbabilityTheory.brownianHarmonicMeasure_isProbabilityMeasure`, `ProbabilityTheory.stableExitTime_ae_eval_mem_frontier`, `ProbabilityTheory.brownianHarmonicMeasure_compl_frontier_eq_zero`: Brownian harmonic measure and almost-sure frontier concentration.
- `ProbabilityTheory.brownianHarmonicOp`, `ProbabilityTheory.brownianHarmonicOp_def`, `ProbabilityTheory.brownianHarmonicOp_apply`, `ProbabilityTheory.abs_brownianHarmonicOp_le`, `ProbabilityTheory.brownianHarmonicOp_eq_self_of_harmonicOnNhd_closure`: stochastic Dirichlet operator $H_D f$, $L^\infty$ contraction, and stopped harmonic reproduction.
- `ProbabilityTheory.integral_stableExitTime_ball`, `ProbabilityTheory.integral_stableExitTime_ball_center`, `ProbabilityTheory.integrable_stableExitTime_toReal_of_isBounded`, `ProbabilityTheory.integral_stableExitTime_le_of_subset_ball`, `ProbabilityTheory.integral_stableExitTime_le_sq_div_dim`: ball mean exit time and bounds.

**Sources**: [Port & Stone 1978](https://doi.org/10.1016/b978-0-125-61850-2.x5001-1), *Brownian Motion and Classical Potential Theory*; [Doob 2001](https://doi.org/10.1007/978-3-642-56573-1), *Classical Potential Theory and Its Probabilistic Counterpart*; [Armitage & Gardiner 2001](https://doi.org/10.1007/978-1-4471-0233-5), *Classical Potential Theory*; [Kakutani 1944](https://doi.org/10.3792/pia/1195572706), *Two-dimensional Brownian motion and harmonic functions*; [Doob 1954](https://doi.org/10.1090/s0002-9947-1954-0064347-x), *Semimartingales and Subharmonic Functions*; [Hunt 1957](https://doi.org/10.1215/ijm/1255378505), *Markoff processes and potentials I*


### Port–Stone Harmonicity and Controlled Resolutivity of Brownian Harmonic Measure

`PaperLib.Probability.BrownianPotential.HarmonicResolutivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianPotential/HarmonicResolutivity.lean) · 13 public theorems · 3 definitions · 915 lines

This module proves Port–Stone harmonicity and classical boundary attainment of the stochastic Dirichlet operator $H_D f$ on bounded open subsets $D \subseteq \mathbb{R}^d$, Harnack integrability propagation across connected bounded regular domains, and Cornea–Beznea controlled resolutivity $H_D f \xrightarrow{H_D g} f$ with uniqueness for $\omega_D^{x_0}$-integrable Borel boundary data, proved under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.eqOn_brownianHarmonicOp_of_harmonicOnNhd_continuousOn_closure`: exhaustion representation for classical harmonic functions.
- `ProbabilityTheory.harmonicOnNhd_brownianHarmonicOp_of_continuousOn`, `ProbabilityTheory.tendsto_brownianHarmonicOp_nhdsWithin_of_continuousOn`: Port–Stone harmonicity and classical boundary attainment for continuous boundary data on regular domains.
- `ProbabilityTheory.harmonicOnNhd_brownianHarmonicOp_of_bdd`, `ProbabilityTheory.integrable_brownianHarmonicMeasure_of_isConnected`, `ProbabilityTheory.harmonicOnNhd_brownianHarmonicOp_of_integrable`: bounded and integrable Borel harmonicity and Harnack integrability propagation.
- `ProbabilityTheory.exists_harmonicOnNhd_tendstoControlled_brownianHarmonicOp`, `ProbabilityTheory.isResolutiveControlled_of_integrable_brownianHarmonicMeasure`, `ProbabilityTheory.eqOn_brownianHarmonicOp_of_tendstoControlled`: Cornea–Beznea controlled resolutivity and uniqueness.

**Sources**: [Port & Stone 1978](https://doi.org/10.1016/b978-0-125-61850-2.x5001-1), *Brownian Motion and Classical Potential Theory*; [Doob 2001](https://doi.org/10.1007/978-3-642-56573-1), *Classical Potential Theory and Its Probabilistic Counterpart*; [Beznea & Boboc 2004](https://doi.org/10.1007/978-1-4020-2497-9), *Potential Theory and Right Processes*; [Cornea 1998](https://doi.org/10.1142/9789812817297_0013), *Applications of Controlled Convergence in Analysis*; [Kakutani 1944](https://doi.org/10.3792/pia/1195572706), *Two-dimensional Brownian motion and harmonic functions*; [Doob 1954](https://doi.org/10.1090/s0002-9947-1954-0064347-x), *Semimartingales and Subharmonic Functions*


### Kato-Class Weights, Green-Tight Operators, and Three-Dimensional Sharpness

`PaperLib.Probability.BrownianPotential.KatoGreen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianPotential/KatoGreen.lean) · 32 public theorems · 4 definitions · 1,360 lines

Flags: 2 formalization caveats

This module develops Chung–Zhao Kato-class weights $K_d$ on $\mathbb{R}^d$, Green-tightness and the Green-tight norm $\|w\|_D$ on bounded open domains $D \subseteq \mathbb{R}^d$ ($d \ge 3$), proves $w$ Green-tight on $D \iff \mathbf{1}_D w \in K_d$ together with the uniform Green potential bound $|(G_D w)(x)| \le c_d \|w\|_D$, and verifies a 3D radial sharpness benchmark, proved under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.katoGreenProfile`, `ProbabilityTheory.IsKatoClass`, `ProbabilityTheory.isKatoClass_iff_tendsto_sSup`: dimension-dependent Kato singularity kernel $g_d$, the Kato class $K_d$ on $\mathbb{R}^d$, and its uniform small-ball supremum limit characterization.
- `ProbabilityTheory.greenTightNorm`, `ProbabilityTheory.IsGreenTight`, `ProbabilityTheory.isGreenTight_iff_isKatoClass_indicator`: Green-tight norm $\|w\|_D$, Green-tightness on bounded open sets $D \subseteq \mathbb{R}^d$ ($d \ge 3$), $L^1(D)$ inclusion, and equivalence $w \text{ Green-tight on } D \iff \mathbf{1}_D w \in K_d$.
- `ProbabilityTheory.abs_brownianGreenPotential_le_greenTightNorm`, `ProbabilityTheory.integral_occupation_abs_le_greenTightNorm`: uniform Green potential and occupation-time bounds $|(G_D w)(x)| \le c_d \|w\|_D$ for Green-tight weights.
- `ProbabilityTheory.not_isGreenTight_rpow_neg_five_halves_unitBall_three`: explicit benchmark in dimension $d = 3$ showing $w(y) = \|y\|^{-5/2}$ on $B(0, 1)$ lies in $L^1(B(0, 1))$ yet fails Green-tightness and Kato membership, whereas replacing $\|x - y\|^{2 - d}$ by $\|x - y\|^{d - 2}$ collapses the small-ball limit to zero.

**Sources**: [Chung & Zhao 1995](https://doi.org/10.1007/978-3-642-57856-4), *From Brownian Motion to Schrödinger's Equation*; [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Port & Stone 1978](https://doi.org/10.1016/b978-0-125-61850-2.x5001-1), *Brownian Motion and Classical Potential Theory*; [Aizenman & Simon 1982](https://doi.org/10.1002/cpa.3160350206), *Brownian motion and Harnack inequality for Schrödinger operators*; [Zhao 1986](https://doi.org/10.1016/s0022-247x(86)80001-4), *Green function for Schrödinger operator and conditioned Feynman-Kac gauge*


