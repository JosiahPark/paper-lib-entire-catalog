# Jump Dirichlet Heat Kernel — Aronson

Area `PaperLib.Probability.JumpDirichletHeatKernel` of DeepMind's PaperLib: 180 modules, 2,776 public theorems, 405 definitions. This file is part 1 of 3 (24 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Aronson/AronsonBoundProof` | 1 | Assembly of Two-Sided Whole-Space Aronson Heat-Kernel Bounds |
| `Aronson/AronsonLower` | 2 | Whole-Space Aronson Heat-Kernel Lower Bounds Across All Tempering Regimes |
| `Aronson/AronsonLowerSubexp` | 11 | Whole-Space Aronson Lower Bounds for Pure-Stable, Subexponential, and Truncated Regimes |
| `Aronson/AronsonUpper` | 1 | Whole-Space Aronson Upper Bounds (All Tempering Regimes) |
| `Aronson/AronsonUpperSubexp` | 8 | Whole-Space Aronson Upper Bounds: Helpers, Pure-Stable, and Sub-Exponential Regimes |
| `Aronson/DaviesBound` | 4 | Davies $L^2 \to L^\infty$ Ultracontractivity and Tilted Bilinear Bounds |
| `Aronson/DaviesGauge` | 24 | Pointwise Davies–Meyer Bounds and Radial Davies Jump-Gauge Estimates |
| `Aronson/DaviesMoment` | 8 | Carlen–Kusuoka–Stroock $L^{2p}$ Tilted Moment Inequalities |
| `Aronson/JumpFormDensity` | 8 | Density of Compactly Supported Lipschitz Functions in $L^2(\mathbb{R}^d) \cap \mathcal{F}$ |
| `Aronson/JumpFormIdent` | 20 | Dirichlet Form Identification for Whole-Space Pure-Jump Hunt Semigroups |
| `Aronson/JumpHeatDeriv` | 30 | Reverse Dirichlet Domain Inclusion and Heat-Equation Time Derivatives |
| `Aronson/JumpSemigroup` | 30 | Jump Kernel Radial Integrals, Sub-Markov Semigroup, and Killed-Ball Survival |
| `Aronson/MeyerCompare` | 13 | Beurling–Deny Positivity, Sub-Markovianity, and Meyer's Semigroup Comparison |
| `Aronson/MeyerTrunc` | 41 | Meyer's Large-Jump Truncation and Perturbed Truncated Semigroups |
| `Aronson/NashInequality` | 8 | Small-Scale Massive and Large-Scale Two-Regime Nash Inequalities for Truncated Jump Forms |
| `Aronson/NearDiagonalLower` | 5 | Nash $G$-Bound and Scale-Invariant Near-Diagonal Heat-Kernel Lower Bound |
| `Aronson/OffDiagonalLower` | 7 | Off-Diagonal Single-Jump, Ball-Chaining, and Gaussian Heat-Kernel Lower Bounds |
| `Aronson/SemigroupCalculus` | 36 | Symmetric Contraction Semigroups and One-Sided Dini Differential Comparisons |
| `Aronson/SemigroupPerturb` | 22 | Bounded Symmetric Semigroup Perturbations via Dyson–Phillips |
| `Aronson/SemigroupResolvent` | 15 | Resolvent Variational Calculus and Exponentially-Bounded Post–Widder Inversion |
| `Aronson/TailMassDecay` | 1 | Scale-Invariant Complement-Ball Tail-Mass Decay |
| `Aronson/TensorPoincare` | 8 | Tensorized Exponential Poincaré Inequality and Weighted Nonlocal Poincaré Inequality |
| `Aronson/TentMollifier` | 19 | Compactly Supported Lipschitz Tent Mollifiers and $L^2$ Approximation |
| `Aronson/WeightedPoincare` | 27 | Weighted Nonlocal Poincaré Inequality: 1D Core and Error Bounds |

### Assembly of Two-Sided Whole-Space Aronson Heat-Kernel Bounds

`PaperLib.Probability.JumpDirichletHeatKernel.Aronson.AronsonBoundProof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/JumpDirichletHeatKernel/Aronson/AronsonBoundProof.lean) · 1 public theorems · 0 definitions · 100 lines

Combines the whole-space Aronson upper bound (`ProbabilityTheory.exists_wholeSpace_aronson_upper`) and lower bound (`ProbabilityTheory.exists_wholeSpace_aronson_lower`) across all tempering regimes $\beta \in [0, \infty]$ into the complete two-sided Aronson profile sandwich with Borel measurability of the time slices $t \mapsto p(t, x, y)$.

**Main declaration**

- `ProbabilityTheory.exists_wholeSpace_aronson_sandwich`: full two-sided whole-space Aronson comparison bounds for every `IsJumpHuntHeatKernel β α ψ κ p pD`.

**Literature-linked results**

- *theorem, exact match* — Complete two-sided whole-space Aronson heat-kernel sandwich theorem for symmetric pure-jump Hunt kernels across all tempering regimes β in [0, infinity]. (1 declaration; Chen & Kumagai 2007; Chen, Kim & Kumagai 2011; Chen & Kumagai 2003)

**Sources**: [Chen & Kumagai 2003](https://doi.org/10.1016/s0304-4149(03)00105-4), *Heat kernel estimates for stable-like processes on d-sets*; [Chen & Kumagai 2007](https://doi.org/10.1007/s00440-007-0070-5), *Heat kernel estimates for jump processes of mixed types on metric measure spaces*; [Chen, Kim & Kumagai 2008](https://doi.org/10.1007/s00208-008-0258-8), *Weighted Poincaré inequality and heat kernel estimates for finite range jump processes*; [Chen, Kim & Kumagai 2011](https://doi.org/10.1090/s0002-9947-2011-05408-5), *Global heat kernel estimates for symmetric jump processes*


### Whole-Space Aronson Heat-Kernel Lower Bounds Across All Tempering Regimes

`PaperLib.Probability.JumpDirichletHeatKernel.Aronson.AronsonLower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/JumpDirichletHeatKernel/Aronson/AronsonLower.lean) · 2 public theorems · 0 definitions · 830 lines

Proves the superexponential ($1 < \beta < \infty$) whole-space Chen--Kim--Kumagai Aronson heat-kernel lower bound and assembles all four tempering regimes $\beta \in [0, \infty]$ into the unified theorem `ProbabilityTheory.exists_wholeSpace_aronson_lower`.

**Main declarations**

- `ProbabilityTheory.stableLikeLargeTimeProfile_anti_param`: parameter antitonicity of the large-time Aronson comparison profile.
- `ProbabilityTheory.exists_wholeSpace_aronson_lower`: complete whole-space Aronson lower bound for every `IsJumpHuntHeatKernel β α ψ κ p pD`.

**Literature-linked results**

- *theorem, exact match* — Parameter antitonicity of large-time comparison profiles and unified whole-space Aronson lower bound across all tempering regimes. (2 declarations; Chen, Kim & Kumagai 2011; Chen & Kumagai 2007)

**Sources**: [Chen, Kim & Kumagai 2011](https://doi.org/10.1090/s0002-9947-2011-05408-5), *Global heat kernel estimates for symmetric jump processes*; [Chen & Kumagai 2007](https://doi.org/10.1007/s00440-007-0070-5), *Heat kernel estimates for jump processes of mixed types on metric measure spaces*; [Chen & Kumagai 2003](https://doi.org/10.1016/s0304-4149(03)00105-4), *Heat kernel estimates for stable-like processes on d-sets*


### Whole-Space Aronson Lower Bounds for Pure-Stable, Subexponential, and Truncated Regimes

`PaperLib.Probability.JumpDirichletHeatKernel.Aronson.AronsonLowerSubexp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/JumpDirichletHeatKernel/Aronson/AronsonLowerSubexp.lean) · 11 public theorems · 0 definitions · 902 lines

Proves the whole-space Chen--Kumagai / Chen--Kim--Kumagai Aronson heat-kernel lower bounds in the pure-stable ($\beta = 0$), subexponential ($0 < \beta \le 1$), and finite-range ($\beta = \infty$) regimes, together with scale, exponential, and radial-profile helpers reused in the superexponential regime ($1 < \beta < \infty$).

**Main declarations**

- `ProbabilityTheory.aronson_lower_zero`: pure-stable regime $\beta = 0$.
- `ProbabilityTheory.aronson_lower_subexp`: subexponential regime $0 < \beta \le 1$.
- `ProbabilityTheory.aronson_lower_top`: truncated / finite-range regime $\beta = \infty$.

**Literature-linked results**

- *theorem, exact match* — Whole-space Aronson heat-kernel lower bounds for β = 0, 0 &lt; β &lt;= 1, and finite-range truncated jump kernels β = infinity. (3 declarations; Chen & Kumagai 2003; Chen & Kumagai 2007; Chen, Kim & Kumagai 2008)

**Sources**: [Chen & Kumagai 2003](https://doi.org/10.1016/s0304-4149(03)00105-4), *Heat kernel estimates for stable-like processes on d-sets*; [Chen & Kumagai 2007](https://doi.org/10.1007/s00440-007-0070-5), *Heat kernel estimates for jump processes of mixed types on metric measure spaces*; [Chen, Kim & Kumagai 2008](https://doi.org/10.1007/s00208-008-0258-8), *Weighted Poincaré inequality and heat kernel estimates for finite range jump processes*


### Whole-Space Aronson Upper Bounds (All Tempering Regimes)

`PaperLib.Probability.JumpDirichletHeatKernel.Aronson.AronsonUpper` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/JumpDirichletHeatKernel/Aronson/AronsonUpper.lean) · 1 public theorems · 0 definitions · 1,066 lines

Completes the Chen–Kumagai / Chen–Kim–Kumagai whole-space Aronson upper bounds for the super-exponential ($1 < \beta < \infty$) and finite-range ($\beta = \infty$) regimes and combines all four tempering regimes into `ProbabilityTheory.exists_wholeSpace_aronson_upper`.

**Main declarations**

- `ProbabilityTheory.exists_wholeSpace_aronson_upper`: two-regime global Aronson upper bound for every `IsJumpHuntHeatKernel β α ψ κ p pD`, with tempering rate $\gamma_{\mathrm{up}} \ge 1$ independent of the time threshold $T > 0$.

**Literature-linked results**

- *theorem, exact match* — Global whole-space Chen-Kumagai / Chen-Kim-Kumagai Aronson heat-kernel upper bound across all tempering regimes β in [0, infinity]. (1 declaration; Chen & Kumagai 2007; Chen, Kim & Kumagai 2011)

**Sources**: [Chen & Kumagai 2007](https://doi.org/10.1007/s00440-007-0070-5), *Heat kernel estimates for jump processes of mixed types on metric measure spaces*; [Chen, Kim & Kumagai 2011](https://doi.org/10.1090/s0002-9947-2011-05408-5), *Global heat kernel estimates for symmetric jump processes*; [Chen, Kim & Kumagai 2008](https://doi.org/10.1007/s00208-008-0258-8), *Weighted Poincaré inequality and heat kernel estimates for finite range jump processes*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*


### Whole-Space Aronson Upper Bounds: Helpers, Pure-Stable, and Sub-Exponential Regimes

`PaperLib.Probability.JumpDirichletHeatKernel.Aronson.AronsonUpperSubexp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/JumpDirichletHeatKernel/Aronson/AronsonUpperSubexp.lean) · 8 public theorems · 0 definitions · 1,098 lines

Provides elementary analytic helpers, the small-time polynomial off-diagonal bound, and the whole-space Aronson upper bounds for the pure-stable ($\beta = 0$) and sub-exponential ($0 < \beta \le 1$) tempering regimes.

**Literature-linked results**

- *theorem, exact match* — Davies-Meyer two-regime split lemma, polynomial small-time decay, and whole-space Aronson upper bounds for β = 0 and 0 &lt; β &lt;= 1. (4 declarations; Chen & Kumagai 2003; Chen & Kumagai 2007)

**Sources**: [Chen & Kumagai 2003](https://doi.org/10.1016/s0304-4149(03)00105-4), *Heat kernel estimates for stable-like processes on d-sets*; [Chen & Kumagai 2007](https://doi.org/10.1007/s00440-007-0070-5), *Heat kernel estimates for jump processes of mixed types on metric measure spaces*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*


### Davies $L^2 \to L^\infty$ Ultracontractivity and Tilted Bilinear Bounds

`PaperLib.Probability.JumpDirichletHeatKernel.Aronson.DaviesBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/JumpDirichletHeatKernel/Aronson/DaviesBound.lean) · 4 public theorems · 0 definitions · 1,434 lines

Pure-proof under standard Lean axioms of Davies $L^2 \to L^\infty$ ultracontractivity and exponentially tilted $L^1 \to L^\infty$ bilinear estimates for the Meyer-truncated jump semigroup $Q_\rho(t)$ in both the massive single-regime ($0 < \rho$) and massless two-regime ($1 \le \rho$) Nash settings.

**Public declarations** (extracted from source; the module docstring lists none)

`davies_L2_to_Linf_massive`, `davies_L2_to_Linf_twoRegime`, `davies_truncSemigroup_inner_le_massive`, `davies_truncSemigroup_inner_le_twoRegime`

**Literature-linked results**

- *theorem, exact match* — Massive and massless two-regime Davies ultracontractivity and tilted bilinear semigroup bounds for Q_ρ(t). (4 declarations; Davies 1989; Chen & Kumagai 2007)

**Sources**: [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Chen & Kumagai 2007](https://doi.org/10.1007/s00440-007-0070-5), *Heat kernel estimates for jump processes of mixed types on metric measure spaces*; [Chen, Kim & Kumagai 2011](https://doi.org/10.1090/s0002-9947-2011-05408-5), *Global heat kernel estimates for symmetric jump processes*


### Pointwise Davies–Meyer Bounds and Radial Davies Jump-Gauge Estimates

`PaperLib.Probability.JumpDirichletHeatKernel.Aronson.DaviesGauge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/JumpDirichletHeatKernel/Aronson/DaviesGauge.lean) · 24 public theorems · 2 definitions · 1,485 lines

Passes from the $L^2$-bilinear Davies and Meyer estimates of `DaviesBound` and `MeyerCompare` to pointwise upper bounds on the ambient jump heat kernel $p(t, x, y)$, evaluates the radial Davies jump gauge across all four tempering regimes ($\beta = 0$, $0 < \beta \le 1$, $1 < \beta < \infty$, $\beta = \infty$), and derives on-diagonal upper bounds and the universal small-jump off-diagonal upper bound.

**Main declarations**

- `ProbabilityTheory.heatKernel_le_of_inner_bound`: pointwise heat-kernel passage from tilted bilinear bounds via spatial continuity of $p(t, \cdot, \cdot)$.
- `ProbabilityTheory.daviesCutoff`, `ProbabilityTheory.radialDaviesGauge`: truncated linear Davies test function and radial Davies jump gauge integral.
- `ProbabilityTheory.heatKernel_le_davies_meyer_massive`, `ProbabilityTheory.heatKernel_le_davies_meyer_twoRegime`, `ProbabilityTheory.heatKernel_le_davies_twoRegime_of_uniform_gauge`: master pointwise Davies–Meyer heat-kernel inequalities.
- `ProbabilityTheory.radialDaviesGauge_le_universal`, `ProbabilityTheory.radialDaviesGauge_le_subexp`, `ProbabilityTheory.radialDaviesGauge_le_superexp`, `ProbabilityTheory.radialDaviesGauge_le_top`: radial jump-gauge bounds in all regimes.
- `ProbabilityTheory.heatKernel_le_onDiag_zero`, `ProbabilityTheory.heatKernel_le_onDiag_twoRegime`, `ProbabilityTheory.heatKernel_le_smallJump`: on-diagonal and universal small-jump upper bounds.

**Literature-linked results**

- *theorem, exact match* — Master pointwise Davies-Meyer bounds, tempering-regime gauge bounds, and small-jump off-diagonal heat-kernel upper estimate. (7 declarations; Chen & Kumagai 2007; Chen, Kim & Kumagai 2011; Davies 1989)

**Sources**: [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Chen & Kumagai 2007](https://doi.org/10.1007/s00440-007-0070-5), *Heat kernel estimates for jump processes of mixed types on metric measure spaces*; [Chen, Kim & Kumagai 2011](https://doi.org/10.1090/s0002-9947-2011-05408-5), *Global heat kernel estimates for symmetric jump processes*; [Meyer 1975](https://doi.org/10.5802/aif.593), *Renaissance, recollements, mélanges, ralentissement de processus de Markov*


### Carlen–Kusuoka–Stroock $L^{2p}$ Tilted Moment Inequalities

`PaperLib.Probability.JumpDirichletHeatKernel.Aronson.DaviesMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/JumpDirichletHeatKernel/Aronson/DaviesMoment.lean) · 8 public theorems · 0 definitions · 1,106 lines

Pure-proof under standard Lean axioms of the Carlen–Kusuoka–Stroock $L^{2p}$ algebraic jump-tilt inequality, Dirichlet-domain closure under bounded Lipschitz exponential weights and powers, and continuity and Left-Dini $I_{2p}(t)$ differential/Grönwall inequalities for $e^\varphi Q_\rho(t) f$.

**Public declarations** (extracted from source; the module docstring lists none)

`cks_pow_tilt_lower`, `mem_dirichletDomain_exp_mul`, `mem_dirichletDomain_pow_of_bounds`, `truncSemigroup_tiltedMoment_continuousOn`, `truncSemigroup_tiltedMoment_dini_le`, `truncSemigroup_tiltedMoment_gronwall`

**Literature-linked results**

- *theorem, exact match* — Elementary Stroock-Varopoulos power inequality, L^{2p} jump-tilt lower bound, and Grönwall control of exponentially tilted moments. (4 declarations; Davies 1989; Fukushima, Oshima & Takeda 2011)

**Sources**: [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Chen & Kumagai 2007](https://doi.org/10.1007/s00440-007-0070-5), *Heat kernel estimates for jump processes of mixed types on metric measure spaces*; [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*


### Density of Compactly Supported Lipschitz Functions in $L^2(\mathbb{R}^d) \cap \mathcal{F}$

`PaperLib.Probability.JumpDirichletHeatKernel.Aronson.JumpFormDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/JumpDirichletHeatKernel/Aronson/JumpFormDensity.lean) · 8 public theorems · 0 definitions · 968 lines

Under standard Lean axioms, algebraic closure and approximation lemmas for the nonlocal Euclidean jump Dirichlet form `nonlocalEuclideanDirichletForm` on $\mathbb{R}^d$:

- Closure of `nonlocalEuclideanDirichletDomain` under addition, negation, and subtraction, together with polarization and the Minkowski inequality for $\sqrt{\mathcal{E}_{\mathbb{R}^d}(u, u)}$.
- Convergence $\mathcal{E}_{\mathbb{R}^d}(\mathrm{mollify}\,\varepsilon_n\,w - w) \to 0$ for $w \in L^2 \cap L^1 \cap \mathcal{F}(\mathbb{R}^d)$.
- Spatial cutoff convergence $\chi_n u \to u$ in both $L^2(\mathbb{R}^d)$ and $\mathcal{E}_{\mathbb{R}^d}$ for $u \in L^2 \cap \mathcal{F}(\mathbb{R}^d)$.
- Combined density `exists_lipschitzWith_hasCompactSupport_L2_and_dirichletForm_lt` of compactly supported Lipschitz functions in $L^2(\mathbb{R}^d) \cap \mathcal{F}(\mathbb{R}^d)$.

**Public declarations** (extracted from source; the module docstring lists none)

`tendsto_dirichletForm_mollify_sub`, `tendsto_dirichletForm_ballCutoff_mul_sub`, `exists_lipschitzWith_hasCompactSupport_L2_and_dirichletForm_lt`

**Literature-linked results**

- *theorem, exact match* — Minkowski subadditivity of nonlocal Dirichlet energy, mollification and cutoff convergence, and Lipschitz compactly supported core density. (4 declarations; Fukushima, Oshima & Takeda 2011)

**Sources**: [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Chen & Kumagai 2003](https://doi.org/10.1016/s0304-4149(03)00105-4), *Heat kernel estimates for stable-like processes on d-sets*


### Dirichlet Form Identification for Whole-Space Pure-Jump Hunt Semigroups

`PaperLib.Probability.JumpDirichletHeatKernel.Aronson.JumpFormIdent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/JumpDirichletHeatKernel/Aronson/JumpFormIdent.lean) · 20 public theorems · 3 definitions · 761 lines

Flags: 1 formalization caveat

Under standard Lean axioms, identification between the Hilbert-space Dirichlet form $\mathcal{E}_P$ of the whole-space pure-jump Hunt semigroup $P_t$ on $L^2(\mathbb{R}^d)$ and the nonlocal Euclidean jump Dirichlet form $\frac{1}{2}\,\mathcal{E}_{\mathbb{R}^d}$:

- Section 1: Realization `jumpContractionSemigroup` of $(P_t)_{t \ge 0}$ as a `SymmetricContractionSemigroup (Lp ℝ 2 volume)` and identification on compactly supported Lipschitz functions.
- Section 2: Exact equality $\mathcal{E}_P(u) = \frac{1}{2}\,\mathcal{E}_{\mathbb{R}^d}(u, u)$ and polarization $\mathcal{E}_P(u, v) = \frac{1}{2}\,\mathcal{E}_{\mathbb{R}^d}(u, v)$ on all of $L^2(\mathbb{R}^d) \cap \mathcal{F}(\mathbb{R}^d)$.

**Public declarations** (extracted from source; the module docstring lists none)

`jumpSemigroupLinearMap`, `jumpSemigroupLp`, `jumpContractionSemigroup`, `IsJumpHuntHeatKernel.mem_formDomain_and_form_eq_of_lipschitzWith`, `IsJumpHuntHeatKernel.mem_formDomain_and_form_le_of_mem_dirichletDomain`, `IsJumpHuntHeatKernel.mem_formDomain_and_form_eq_of_mem_dirichletDomain`, `IsJumpHuntHeatKernel.bilinearForm_eq_of_mem_dirichletDomain`

**Literature-linked results**

- *theorem, exact match* — Exact equality between the semigroup Dirichlet form and one-half of the nonlocal Euclidean jump Dirichlet form. (2 declarations; Fukushima, Oshima & Takeda 2011; Chen & Kumagai 2003)

**Sources**: [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Chen & Kumagai 2003](https://doi.org/10.1016/s0304-4149(03)00105-4), *Heat kernel estimates for stable-like processes on d-sets*


### Reverse Dirichlet Domain Inclusion and Heat-Equation Time Derivatives

`PaperLib.Probability.JumpDirichletHeatKernel.Aronson.JumpHeatDeriv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/JumpDirichletHeatKernel/Aronson/JumpHeatDeriv.lean) · 30 public theorems · 3 definitions · 1,498 lines

Under standard Lean axioms, reverse domain inclusion and semigroup/kernel time-differentiation identities for whole-space pure-jump Hunt heat kernels on $\mathbb{R}^d$:

- Section 1: Reverse Dirichlet domain inclusion — every continuous function $w \in L^2(\mathbb{R}^d) \cap \mathcal{D}(\mathcal{E}_P)$ lies in the nonlocal Euclidean Dirichlet domain $\mathcal{F}(\mathbb{R}^d)$, proved via a $\mathbb{Z}^d$ product-tent partition of unity, disjoint-support Lipschitz generator convergence, and monotone convergence.
- Section 2: Spatial continuity and $\mathcal{F}(\mathbb{R}^d)$ membership for semigroup slices $P_t f$ and heat-kernel slices $p_t(x_0, \cdot)$, together with exact time-differentiation formulas $\frac{d}{dr} \int g\,P_r f = -\frac{1}{2}\mathcal{E}_{\mathbb{R}^d}(g, P_r f)$, $\frac{d}{dr} \int (P_r f)^2 = -\mathcal{E}_{\mathbb{R}^d}(P_r f, P_r f)$, and $\frac{d}{dr} \int g(y)\,p(r, x_0, y)\,dy = -\frac{1}{2}\mathcal{E}_{\mathbb{R}^d}(g, p_r(x_0, \cdot))$.

**Public declarations** (extracted from source; the module docstring lists none)

`formQuotient_eq_half_integral_sq_mul_kernel`, `tendsto_inv_mul_integral_disjoint_lipschitz`, `tent1D`, `gridCenter`, `gridTent`, `IsJumpHuntHeatKernel.mem_dirichletDomain_of_continuous_mem_formDomain`, `IsJumpHuntHeatKernel.continuous_jumpSemigroup`, `IsJumpHuntHeatKernel.mem_dirichletDomain_jumpSemigroup`, `IsJumpHuntHeatKernel.exists_mem_dirichletDomain_of_mem_formDomain`, `IsJumpHuntHeatKernel.hasDerivAt_integral_mul_jumpSemigroup`, `IsJumpHuntHeatKernel.hasDerivAt_integral_sq_jumpSemigroup`, `IsJumpHuntHeatKernel.mem_dirichletDomain_kernel_slice`, `IsJumpHuntHeatKernel.hasDerivAt_integral_mul_kernel_slice`

**Literature-linked results**

- *theorem, exact match* — Kernel difference-quotient formula, reverse Dirichlet domain inclusion for continuous finite-energy functions, and spatial continuity of P_t f. (3 declarations; Fukushima, Oshima & Takeda 2011; Chen & Kumagai 2003)

**Sources**: [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Chen & Kumagai 2003](https://doi.org/10.1016/s0304-4149(03)00105-4), *Heat kernel estimates for stable-like processes on d-sets*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*


### Jump Kernel Radial Integrals, Sub-Markov Semigroup, and Killed-Ball Survival

`PaperLib.Probability.JumpDirichletHeatKernel.Aronson.JumpSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/JumpDirichletHeatKernel/Aronson/JumpSemigroup.lean) · 30 public theorems · 3 definitions · 1,354 lines

Under standard Lean axioms, analytic core for Euclidean stable-like jump heat kernels:

- Radial jump integral bounds (`integral_norm_sq_mul_radialProfile_ball_le`, `integral_radialProfile_compl_closedBall_le`, `integrable_norm_sq_mul_radialProfile_of_ne_zero`, `exists_integral_min_sq_mul_radialProfile_le`) controlled uniformly by `stableLikeScale β α R`.
- Pointwise and $L^2$/$L^1$/$L^\infty$ semigroup operators `jumpSemigroupOn` and `jumpSemigroup` for any symmetric sub-Markov transition density on $D \subseteq \mathbb{R}^d$, with symmetry, semigroup law, $L^2$-contractivity, $L^1$-contractivity, and spatial continuity of $P_t^D f$ for $t > 0$.
- Average killed-ball survival lower bound `IsJumpHuntHeatKernel.exists_avg_ball_survival_lower` deduced via the dyadic subadditivity identity $2 a(t) - a(2 t) = \|\varphi - P_t^B \varphi\|_2^2 \ge 0$ and the ambient Dirichlet form convergence clause.

**Public declarations** (extracted from source; the module docstring lists none)

`integral_norm_sq_mul_radialProfile_ball_le`, `integral_radialProfile_compl_closedBall_le`, `integrable_norm_sq_mul_radialProfile_of_ne_zero`, `exists_integral_min_sq_mul_radialProfile_le`, `jumpSemigroupOn`, `jumpSemigroup`, `memLp_two_jumpSemigroupOn_and_integral_sq_le`, `integrable_jumpSemigroupOn_and_integral_abs_le`, `integral_mul_jumpSemigroupOn_symm`, `jumpSemigroupOn_comp`, `continuousOn_jumpSemigroupOn`, `ballCutoff`, `exists_ballCutoff_dirichletForm_le`, `IsJumpHuntHeatKernel.exists_avg_ball_survival_lower`

**Literature-linked results**

- *theorem, exact match* — L2 and L1 contractivity, Chapman-Kolmogorov semigroup law, and spatial continuity of sub-Markov transition operators. (4 declarations; Chen & Kumagai 2003; Chen & Kumagai 2007)

**Sources**: [Chen & Kumagai 2003](https://doi.org/10.1016/s0304-4149(03)00105-4), *Heat kernel estimates for stable-like processes on d-sets*; [Chen & Kumagai 2007](https://doi.org/10.1007/s00440-007-0070-5), *Heat kernel estimates for jump processes of mixed types on metric measure spaces*; [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*


### Beurling–Deny Positivity, Sub-Markovianity, and Meyer's Semigroup Comparison

`PaperLib.Probability.JumpDirichletHeatKernel.Aronson.MeyerCompare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/JumpDirichletHeatKernel/Aronson/MeyerCompare.lean) · 13 public theorems · 0 definitions · 1,025 lines

Under standard Lean axioms, comparison and regularity theory for the Meyer-truncated jump semigroup $Q_\rho$ and killed truncated jump semigroup $S_\rho$:

- Section 1: Beurling–Deny positivity, order comparison, and sub-Markovianity on resolvents $R_\lambda^{S_\rho} f \le R_\lambda^{Q_\rho} f \le M / \lambda$.
- Section 2: Post–Widder transfer to $Q_\rho(t)$ and $S_\rho(t)$ ($t \ge 0$), $L^1$-contractivity of $Q_\rho(t)$ and $S_\rho(t)$, Meyer's comparison inequality $\langle g, P_t f \rangle \le \langle g, Q_\rho(t) f \rangle + t L_3 j(\rho) (\int f)(\int g)$, bounded nonnegative measurable Dirichlet representatives, and positive-time differentiability of $s \mapsto \langle v, Q_\rho(s) f \rangle$.

**Public declarations** (extracted from source; the module docstring lists none)

`truncSemigroup_nonneg_ae`, `killedTruncSemigroup_nonneg_ae`, `killedTruncSemigroup_le_truncSemigroup_ae`, `truncSemigroup_le_const_ae`, `truncSemigroup_integrable_and_integral_le`, `killedTruncSemigroup_integrable_and_integral_le`, `meyer_comparison_inner_le`, `truncSemigroup_exists_rep`, `truncSemigroup_hasDerivAt_inner`

**Literature-linked results**

- *theorem, exact match* — Beurling-Deny sub-Markovianity of truncated semigroups and Meyer's large-jump comparison bound &lt;g, P_t f> &lt;= &lt;g, Q_ρ(t) f> + t L3 j(ρ) (int f)(int g). (4 declarations; Meyer 1975; Chen & Kumagai 2007; Fukushima, Oshima & Takeda 2011)

**Sources**: [Meyer 1975](https://doi.org/10.5802/aif.593), *Renaissance, recollements, mélanges, ralentissement de processus de Markov*; [Chen & Kumagai 2007](https://doi.org/10.1007/s00440-007-0070-5), *Heat kernel estimates for jump processes of mixed types on metric measure spaces*; [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*


### Meyer's Large-Jump Truncation and Perturbed Truncated Semigroups

`PaperLib.Probability.JumpDirichletHeatKernel.Aronson.MeyerTrunc` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/JumpDirichletHeatKernel/Aronson/MeyerTrunc.lean) · 41 public theorems · 10 definitions · 895 lines

Flags: 2 formalization caveats

Construction (under standard Lean axioms) of Meyer's large-jump truncation for whole-space pure-jump Hunt semigroups $(P_t)_{t \ge 0}$:

- Section 1: Truncated kernel $J_\rho(x, y) = \mathbf{1}_{\{\|x - y\| \le \rho\}} J(x, y)$, tail kernel $J^\rho(x, y) = \mathbf{1}_{\{\|x - y\| > \rho\}} J(x, y)$, tail jump rate $c_\rho(x) = \int J^\rho(x, y)\,dy$, bounded symmetric operators $C_\rho, K_\rho$ on $L^2(\mathbb{R}^d)$, and the tail Dirichlet form identity $\frac{1}{2}\,\mathcal{E}_{J^\rho}(u, v) = \langle u, (C_\rho - K_\rho) v \rangle$.
- Section 2: Perturbed symmetric contraction semigroups `truncSemigroup` ($Q_\rho = P^{C_\rho - K_\rho}$) and `killedTruncSemigroup` ($S_\rho = P^{-K_\rho}$), with exact form domain equality and bilinear form identifications.

**Public declarations** (extracted from source; the module docstring lists none)

`aronsonTruncJK`, `aronsonTailJK`, `tailJumpRate`, `truncDirichletForm`, `tailDirichletForm`, `tailKernelApply`, `tailMulOp`, `tailKernelOp`, `half_tailDirichletForm_eq_inner_sub`, `truncSemigroup`, `killedTruncSemigroup`, `truncSemigroup_bilinearForm_eq`, `killedTruncSemigroup_bilinearForm_eq`

**Literature-linked results**

- *theorem, exact match* — Exact additive decomposition J = J_ρ + J^ρ and uniform L-infinity boundedness of tail jump rates. (2 declarations; Meyer 1975; Chen & Kumagai 2007)

**Sources**: [Meyer 1975](https://doi.org/10.5802/aif.593), *Renaissance, recollements, mélanges, ralentissement de processus de Markov*; [Chen & Kumagai 2007](https://doi.org/10.1007/s00440-007-0070-5), *Heat kernel estimates for jump processes of mixed types on metric measure spaces*; [Chen, Kim & Kumagai 2008](https://doi.org/10.1007/s00208-008-0258-8), *Weighted Poincaré inequality and heat kernel estimates for finite range jump processes*


### Small-Scale Massive and Large-Scale Two-Regime Nash Inequalities for Truncated Jump Forms

`PaperLib.Probability.JumpDirichletHeatKernel.Aronson.NashInequality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/JumpDirichletHeatKernel/Aronson/NashInequality.lean) · 8 public theorems · 1 definitions · 1,000 lines

standard Lean axioms Euclidean Nash inequalities for the $\rho$-truncated nonlocal Dirichlet form $\mathcal{E}_{J_\rho}$ of any admissible stable-like jump kernel $(\beta, \alpha, \psi, \kappa)$ on $\mathbb{R}^d$ ($d \ge 1$, $\alpha \in (0, 2)$, $\beta \in [0, \infty]$):

- Section 1: Lower bounds on `stableLikeRadialProfile` on $(0, 1]$ (for all $\beta$) and on $(0, \infty)$ (when $\beta = 0$).
- Section 2: Ball-averaging decomposition of $\int u^2$ into $\int_{B(0, R)} \int (u(x+z)-u(x))^2$ plus the $L^1$ term $\omega_d^{-1} R^{-d} (\int |u|)^2$, direct comparison with $\mathcal{E}_{J_\rho}$ at small scales $R \le \rho$, and straight-line telescoping at large scales $R \ge 1$ when $\rho \ge 1$.
- Section 3: Radius optimization yielding:
- `nash_massive_truncDirichletForm`: single-regime massive Nash inequality valid for every $\rho > 0$ with mass scale $\rho_0 = \rho$ ($\beta = 0$) or $\rho_0 = \min(\rho, 1)$ ($\beta \ne 0$).
- `nash_twoRegime_truncDirichletForm`: massless two-regime ($\alpha/d$ and $2/d$) Nash inequality valid for every $\rho \ge 1$.

**Public declarations** (extracted from source; the module docstring lists none)

`ballAvg`, `nash_massive_truncDirichletForm`, `nash_twoRegime_truncDirichletForm`

**Literature-linked results**

- *theorem, exact match* — Ball-averaging L2 decomposition, massive single-regime Nash inequality, and massless two-regime Nash inequality for truncated jump forms. (3 declarations; Chen & Kumagai 2003; Chen & Kumagai 2007; Davies 1989)

**Sources**: [Chen & Kumagai 2003](https://doi.org/10.1016/s0304-4149(03)00105-4), *Heat kernel estimates for stable-like processes on d-sets*; [Chen & Kumagai 2007](https://doi.org/10.1007/s00440-007-0070-5), *Heat kernel estimates for jump processes of mixed types on metric measure spaces*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*


### Nash $G$-Bound and Scale-Invariant Near-Diagonal Heat-Kernel Lower Bound

`PaperLib.Probability.JumpDirichletHeatKernel.Aronson.NearDiagonalLower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/JumpDirichletHeatKernel/Aronson/NearDiagonalLower.lean) · 5 public theorems · 1 definitions · 1,496 lines

Flags: 1 formalization caveat

Pure-proof under standard Lean axioms of the scale-invariant near-diagonal heat-kernel lower bound $$p(t, x, y) \ge c\,R^{-d} \qquad \text{for } t \in [a\,\Phi_{\beta,\alpha}(R), b\,\Phi_{\beta,\alpha}(R)],\ \|x - y\| \le R,$$ valid uniformly across all tempering regimes $\beta \in [0, \infty]$ and all radii $R > 0$.

**Public declarations** (extracted from source; the module docstring lists none)

`aronsonScaleInv`, `heatKernel_le_onDiag_scale`, `exists_nearDiagonal_lower_window`

**Literature-linked results**

- *theorem, exact match* — Scale-adapted on-diagonal upper bound and scale-invariant near-diagonal lower bound via the nonlocal Nash G-bound. (3 declarations; Fabes & Stroock 1986; Chen & Kumagai 2003; Chen & Kumagai 2007)

**Sources**: [Fabes & Stroock 1986](https://doi.org/10.1007/bf00251802), *A new proof of Moser's parabolic harnack inequality using the old ideas of Nash*; [Chen & Kumagai 2003](https://doi.org/10.1016/s0304-4149(03)00105-4), *Heat kernel estimates for stable-like processes on d-sets*; [Chen & Kumagai 2007](https://doi.org/10.1007/s00440-007-0070-5), *Heat kernel estimates for jump processes of mixed types on metric measure spaces*; [Chen, Kim & Kumagai 2008](https://doi.org/10.1007/s00208-008-0258-8), *Weighted Poincaré inequality and heat kernel estimates for finite range jump processes*


### Off-Diagonal Single-Jump, Ball-Chaining, and Gaussian Heat-Kernel Lower Bounds

`PaperLib.Probability.JumpDirichletHeatKernel.Aronson.OffDiagonalLower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/JumpDirichletHeatKernel/Aronson/OffDiagonalLower.lean) · 7 public theorems · 0 definitions · 791 lines

Pure-proof under standard Lean axioms of the core off-diagonal heat-kernel lower-bound engines built on top of the scale-invariant near-diagonal bound `exists_nearDiagonal_lower_window`:

1. Near-diagonal lower bounds specialized to the pure-stable ($\beta = 0$), small-time ($t \in (0, T]$), and large-time ($\beta \neq 0$, $t \ge T$) regimes.
2. Sharp single-jump off-diagonal lower bound `exists_singleJump_lower` via an inward-shift Ikeda–Watanabe geometry giving the unshifted radial profile $j(\|x - y\|)$ all the way up to $\|x - y\| \to 1^-$ in the truncated regime $\beta = \infty$.
3. $N$-step straight-line Chapman–Kolmogorov ball chaining `chapmanKolmogorov_ball_chain`.
4. Large-time Gaussian chaining lower bound `gaussian_chaining_lower` for $\beta \neq 0$ and $\|x - y\| \le t$.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_nearDiagonal_lower_zero`, `exists_nearDiagonal_lower_smallTime`, `exists_nearDiagonal_lower_largeTime`, `exists_singleJump_lower`, `chapmanKolmogorov_ball_chain`, `gaussian_chaining_lower`

**Literature-linked results**

- *theorem, exact match* — Ikeda-Watanabe single-jump lower bound and iterated Chapman-Kolmogorov ball-chaining Gaussian lower estimate. (4 declarations; Ikeda & Watanabe 1962; Chen & Kumagai 2007; Chen, Kim & Kumagai 2008)

**Sources**: [Ikeda & Watanabe 1962](https://doi.org/10.1215/kjm/1250524975), *On some relations between the harmonic measure and the Lévy measure for a certain class of Markov processes*; [Chen & Kumagai 2003](https://doi.org/10.1016/s0304-4149(03)00105-4), *Heat kernel estimates for stable-like processes on d-sets*; [Chen & Kumagai 2007](https://doi.org/10.1007/s00440-007-0070-5), *Heat kernel estimates for jump processes of mixed types on metric measure spaces*; [Chen, Kim & Kumagai 2008](https://doi.org/10.1007/s00208-008-0258-8), *Weighted Poincaré inequality and heat kernel estimates for finite range jump processes*


### Symmetric Contraction Semigroups and One-Sided Dini Differential Comparisons

`PaperLib.Probability.JumpDirichletHeatKernel.Aronson.SemigroupCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/JumpDirichletHeatKernel/Aronson/SemigroupCalculus.lean) · 36 public theorems · 5 definitions · 952 lines

Flags: 1 formalization caveat

standard Lean axioms Hilbert-space calculus for strongly continuous symmetric contraction semigroups and elementary one-sided left-Dini ODE comparison theorems used throughout the Chen–Kumagai heat-kernel proof:

- `ProbabilityTheory.convexOn_Ici_of_continuousOn_midpoint`: midpoint convexity plus continuity on $[0, \infty)$ implies convexity.
- `ProbabilityTheory.SymmetricContractionSemigroup`: strongly continuous symmetric contraction semigroups on a real Hilbert space, with spectral-free two-sided differentiability of $t \mapsto \langle u, T_t u \rangle$ and polarized trajectories $t \mapsto \langle v, T_t u \rangle$, plus lower semicontinuity of the associated Dirichlet form.
- `ProbabilityTheory.le_of_continuousOn_of_left_slope_lt`, `ProbabilityTheory.dini_gronwall_le`, `ProbabilityTheory.dini_antitone_le`, `ProbabilityTheory.dini_power_decay_le`, `ProbabilityTheory.dini_twoRegime_power_decay_le`, `ProbabilityTheory.dini_riccati_lower`: one-sided left-Dini comparison inequalities for Grönwall exponential growth, Carlen–Kusuoka–Stroock single- and two-regime ultracontractive power decay, and Nash's Riccati differential inequality.

**Public declarations** (extracted from source; the module docstring lists none)

`convexOn_Ici_of_continuousOn_midpoint`, `SymmetricContractionSemigroup`, `continuousOn_orbit`, `convexOn_inner_self`, `antitoneOn_inner_self`, `formQuotient`, `antitoneOn_formQuotient`, `formDomain`, `form`, `tendsto_formQuotient`, `mem_formDomain_and_form_eq_of_tendsto`, `form_le_of_tendsto`, `bilinearForm`, `tendsto_bilinearFormQuotient`, `hasDerivAt_inner_self`, `hasDerivAt_inner`, `le_of_continuousOn_of_left_slope_lt`, `dini_gronwall_le`, `dini_antitone_le`, `dini_power_decay_le`, `dini_twoRegime_power_decay_le`, `dini_riccati_lower`

**Literature-linked results**

- *theorem, exact match* — Monotonicity of Dirichlet difference quotients, orbit differentiability, and one-sided left-Dini Grönwall and power-decay comparisons. (4 declarations; Fukushima, Oshima & Takeda 2011; Pazy 1983)

**Sources**: [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*


### Bounded Symmetric Semigroup Perturbations via Dyson–Phillips

`PaperLib.Probability.JumpDirichletHeatKernel.Aronson.SemigroupPerturb` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/JumpDirichletHeatKernel/Aronson/SemigroupPerturb.lean) · 22 public theorems · 4 definitions · 1,094 lines

Dyson–Phillips series construction of bounded symmetric perturbations $T_t^V$ of a strongly continuous symmetric contraction semigroup $T_t$ on a real Hilbert space, combining the resolvent variational calculus and shifted Post–Widder inversion from `SemigroupResolvent` to prove symmetry, contractivity, left and right Duhamel equations, and exact quadratic/bilinear form identification $\mathcal{E}_{T^V}(u) = \mathcal{E}_T(u) - \langle u, V u \rangle$.

**Main declarations**

- `ProbabilityTheory.continuousOn_duhamelIntegral`: continuity of Duhamel integrals on $[0, \infty)$.
- `ProbabilityTheory.dysonOp`, `ProbabilityTheory.perturbedOp`, `ProbabilityTheory.perturbedOp_add`, `ProbabilityTheory.continuousOn_perturbedOp`, `ProbabilityTheory.perturbedOp_duhamel_left`, `ProbabilityTheory.perturbedOp_duhamel_right`: Dyson–Phillips semigroup and both Duhamel identities.
- `ProbabilityTheory.opResolventCLM_perturbedOp_eq`, `ProbabilityTheory.opResolventCLM_perturbedOp_variational`: perturbed resolvent identity and variational characterization.
- `ProbabilityTheory.perturbedSemigroup`, `ProbabilityTheory.perturbedSemigroup_form_ident`: perturbed symmetric contraction semigroup $T^V$ and exact form domain and energy identification.

**Literature-linked results**

- *theorem, exact match* — Chapman-Kolmogorov convolution for Dyson-Phillips terms, left/right Duhamel formulas, and exact quadratic form shift. (5 declarations; Phillips 1953; Pazy 1983)

**Sources**: [Phillips 1953](https://doi.org/10.1090/s0002-9947-1953-0054167-3), *Perturbation Theory for Semi-Groups of Linear Operators*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*


### Resolvent Variational Calculus and Exponentially-Bounded Post–Widder Inversion

`PaperLib.Probability.JumpDirichletHeatKernel.Aronson.SemigroupResolvent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/JumpDirichletHeatKernel/Aronson/SemigroupResolvent.lean) · 15 public theorems · 2 definitions · 1,124 lines

Abstract resolvent calculus for strongly continuous symmetric contraction semigroups and exponentially-bounded Post–Widder inversion on a real Hilbert space, providing the Laplace-side engine for Dyson–Phillips bounded semigroup perturbations and Meyer's large-jump truncation.

**Main declarations**

- `ProbabilityTheory.integrableOn_pow_mul_exp_Ioi`, `ProbabilityTheory.integral_pow_mul_exp_Ioi`, `ProbabilityTheory.integral_Ioi_integral_Ioc_eq_integral_Ioi_Ioi`: elementary Gamma-integral formulas and triangular Fubini shear on $(0, \infty)$.
- `ProbabilityTheory.SymmetricContractionSemigroup.continuousOn_op_comp`, `ProbabilityTheory.SymmetricContractionSemigroup.resolvent`, `ProbabilityTheory.SymmetricContractionSemigroup.tendsto_resolvent_diffQuotient`, `ProbabilityTheory.SymmetricContractionSemigroup.resolvent_mem_formDomain_and_bilinearForm`: resolvent operator and exact variational identity $\lambda \langle v, R_\lambda g \rangle + \mathcal{E}_T(v, R_\lambda g) = \langle v, g \rangle$.
- `ProbabilityTheory.opResolventCLM`, `ProbabilityTheory.opResolventCLM_pow_apply`, `ProbabilityTheory.tendsto_postWidder_shifted`: resolvent powers and exponentially-bounded shifted Post–Widder inversion $\left(\frac{k + N_0}{t}\,R_{(k + N_0)/t}^U\right)^{k + N_0} u \to U_t u$.

**Literature-linked results**

- *theorem, exact match* — Contractive resolvent norm bound, variational Dirichlet form identity, and shifted Post-Widder Laplace inversion. (3 declarations; Pazy 1983; Fukushima, Oshima & Takeda 2011)

**Sources**: [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Phillips 1953](https://doi.org/10.1090/s0002-9947-1953-0054167-3), *Perturbation Theory for Semi-Groups of Linear Operators*; [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*


### Scale-Invariant Complement-Ball Tail-Mass Decay

`PaperLib.Probability.JumpDirichletHeatKernel.Aronson.TailMassDecay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/JumpDirichletHeatKernel/Aronson/TailMassDecay.lean) · 1 public theorems · 0 definitions · 580 lines

Deduces the uniform scale-invariant complement-ball tail-mass decay estimate $\int_{B(x, R)^c} p(t, x, y)\,dy \le \delta$ for $t \in (0, \kappa_0 \Phi_{\beta, \alpha}(R)]$ from the small-jump upper bound (`DaviesGauge.heatKernel_le_smallJump`) and the large-time Aronson upper bound (`AronsonUpper.exists_wholeSpace_aronson_upper`).

**Main declarations**

- `ProbabilityTheory.exists_tail_mass_le`: uniform scale-invariant complement-ball tail-mass decay $\int_{B(x, R)^c} p(t, x, y)\,dy \le \delta$ for $t \in (0, \kappa_0 \Phi_{\beta,\alpha}(R)]$.

**Literature-linked results**

- *theorem, exact match* — Uniform scale-invariant complement-ball tail probability bound at scales t &lt;= κ₀ Φ_{β,α}(R). (1 declaration; Chen & Kumagai 2003; Chen & Kumagai 2007)

**Sources**: [Chen & Kumagai 2003](https://doi.org/10.1016/s0304-4149(03)00105-4), *Heat kernel estimates for stable-like processes on d-sets*; [Chen & Kumagai 2007](https://doi.org/10.1007/s00440-007-0070-5), *Heat kernel estimates for jump processes of mixed types on metric measure spaces*; [Chen, Kim & Kumagai 2011](https://doi.org/10.1090/s0002-9947-2011-05408-5), *Global heat kernel estimates for symmetric jump processes*


### Tensorized Exponential Poincaré Inequality and Weighted Nonlocal Poincaré Inequality

`PaperLib.Probability.JumpDirichletHeatKernel.Aronson.TensorPoincare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/JumpDirichletHeatKernel/Aronson/TensorPoincare.lean) · 8 public theorems · 1 definitions · 1,318 lines

Tensorizes the one-dimensional discrete exponential Poincaré inequality (`WeightedPoincare.poincare_1d_expWeight1D`) across $\mathbb{R}^d$ via Efron–Stein induction on product exponential weights, then bridges coordinate shifts through hypercubes into the truncated nonlocal Dirichlet form to establish `ProbabilityTheory.weighted_nonlocal_poincare` for all admissible jump kernels ($\beta \in [0, \infty]$) and all radii $R > 0$.

**Main declarations**

- `ProbabilityTheory.prodExpWeight`: product exponential weight on `Fin n → ℝ`.
- `ProbabilityTheory.poincare_prodExpWeight`: Efron–Stein tensorized discrete exponential Poincaré inequality on `Fin n → ℝ`.
- `ProbabilityTheory.weighted_nonlocal_poincare`: weighted nonlocal Poincaré inequality for `expWeight x₀ R` at scale `stableLikeScale β α R`.

**Literature-linked results**

- *theorem, exact match* — Tensorized discrete exponential Poincaré inequality and weighted nonlocal Poincaré inequality across all tempering regimes. (2 declarations; Efron & Stein 1981; Chen, Kim & Kumagai 2008)

**Sources**: [Efron & Stein 1981](https://doi.org/10.1214/aos/1176345462), *The Jackknife Estimate of Variance*; [Chen, Kim & Kumagai 2008](https://doi.org/10.1007/s00208-008-0258-8), *Weighted Poincaré inequality and heat kernel estimates for finite range jump processes*; [Chen & Kumagai 2007](https://doi.org/10.1007/s00440-007-0070-5), *Heat kernel estimates for jump processes of mixed types on metric measure spaces*


### Compactly Supported Lipschitz Tent Mollifiers and $L^2$ Approximation

`PaperLib.Probability.JumpDirichletHeatKernel.Aronson.TentMollifier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/JumpDirichletHeatKernel/Aronson/TentMollifier.lean) · 19 public theorems · 3 definitions · 604 lines

standard Lean axioms Euclidean tent mollifiers built from `ProbabilityTheory.unitTentProfile`, with $L^2$-contractivity, $L^2$-continuity of translations, strong $L^2$-convergence as $\varepsilon \downarrow 0$, compact-support and global Lipschitz regularity of convolutions, and density of compactly supported Lipschitz functions in $L^2(\mathbb{R}^d)$.

**Public declarations** (extracted from source; the module docstring lists none)

`tentNormConst`, `tentMollifier`, `mollify`, `memLp_two_mollify_and_integral_sq_le`, `tendsto_integral_sq_sub_translate`, `tendsto_integral_sq_mollify_sub`, `exists_lipschitzWith_hasCompactSupport_integral_sq_sub_lt`

**Literature-linked results**

- *theorem, exact match* — Young L2 contractivity, strong L2 convergence of tent mollifiers, and core density of compactly supported Lipschitz functions. (3 declarations; Fukushima, Oshima & Takeda 2011)

**Sources**: [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Chen & Kumagai 2003](https://doi.org/10.1016/s0304-4149(03)00105-4), *Heat kernel estimates for stable-like processes on d-sets*


### Weighted Nonlocal Poincaré Inequality: 1D Core and Error Bounds

`PaperLib.Probability.JumpDirichletHeatKernel.Aronson.WeightedPoincare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/JumpDirichletHeatKernel/Aronson/WeightedPoincare.lean) · 27 public theorems · 2 definitions · 1,498 lines

Establishes the Dirichlet-form error bounds and 1D discrete exponential Poincaré inequality for the normalized $\ell^1$-exponential probability weight $\varphi_{x_0, R}(z) = \prod_{i=1}^d (2 R)^{-1} \exp(-|z_i - (x_0)_i| / R)$ on $\mathbb{R}^d$.

**Main declarations**

- `ProbabilityTheory.expWeight1D`, `ProbabilityTheory.expWeight`: normalized 1D and $d$-dimensional product exponential probability densities.
- `ProbabilityTheory.expWeight_error_integral_le`: scale-invariant $O(\Phi_{\beta, \alpha}(R)^{-1})$ upper bound on the Nash–Fabes–Stroock weight-perturbation integral.
- `ProbabilityTheory.poincare_1d_expWeight1D`: 1D discrete exponential Poincaré inequality for `expWeight1D R` at step $h \in (0, R]$.

**Literature-linked results**

- *theorem, exact match* — Nash-Fabes-Stroock O(Φ_{β,α}(R)^{-1}) weight-perturbation error bound and 1D discrete exponential Poincaré inequality. (2 declarations; Fabes & Stroock 1986; Chen, Kim & Kumagai 2008)

**Sources**: [Fabes & Stroock 1986](https://doi.org/10.1007/bf00251802), *A new proof of Moser's parabolic harnack inequality using the old ideas of Nash*; [Chen, Kim & Kumagai 2008](https://doi.org/10.1007/s00208-008-0258-8), *Weighted Poincaré inequality and heat kernel estimates for finite range jump processes*; [Chen & Kumagai 2007](https://doi.org/10.1007/s00440-007-0070-5), *Heat kernel estimates for jump processes of mixed types on metric measure spaces*


