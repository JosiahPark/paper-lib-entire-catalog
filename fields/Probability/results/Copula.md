# Copula

Area `PaperLib.Probability.Copula` of DeepMind's PaperLib: 38 modules, 1,537 public theorems, 221 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Archimedean/AliMikhailHaq` | 16 | The Ali–Mikhail–Haq Parametric Copula Family |
| `Archimedean/AmhMultivariate` | 21 | The Multivariate Ali–Mikhail–Haq Archimedean Generator Family |
| `Archimedean/Basic` | 49 | Finite Archimedean Generators, Truncated Pseudo-Inverses, and Schweizer–Sklar Theorem |
| `Archimedean/Clayton` | 24 | The Multivariate Clayton Archimedean Generator Family |
| `Archimedean/Families` | 28 | Canonical Archimedean Families, Clayton Copulas, and Subadditive Ordering |
| `Archimedean/Frank` | 15 | The Frank Parametric Archimedean Copula Family |
| `Archimedean/FrankMultivariate` | 19 | The Multivariate Frank Archimedean Generator Family |
| `Archimedean/Gumbel` | 25 | Independence Generator Calculus and the Multivariate Gumbel Archimedean Family |
| `Archimedean/GumbelBarnett` | 24 | Smooth Strict Laplace Generators and the Gumbel–Barnett Copula Family |
| `Archimedean/GumbelHougaard` | 25 | The Gumbel–Hougaard Generator and Parametric Copula Family |
| `Archimedean/Multivariate` | 75 | `d`-Monotone Generators, Multivariate Archimedean Copulas, and Concordance Ordering |
| `Archimedean/StrictLaplace` | 33 | Strict Laplace-Type Generators and Strict Archimedean Copulas |
| `Asymmetry` | 65 | Non-Exchangeability, Radial Asymmetry, and Pointwise Maximal Asymmetry of Bivariate Copulas |
| `Checkerboard` | 81 | Bistochastic Matrices and Checkerboard Copula Uniform Approximation |
| `Darsow` | 28 | Darsow–Nguyen–Olsen Fold Product and Copula-Based Markov Chains |
| `DiagonalTail` | 93 | Diagonal Sections, Fredricks–Nelsen Copulas, Co-Copulas, Blomqvist's Beta, and Tail Dependence |
| `Distortion` | 78 | Copula Distortions, Unit-Interval Pseudo-Products, and Kendall Distribution Functions |
| `Gaussian` | 43 | Bivariate Gaussian Copula, Copula Density, and Measure Representation |
| `GeneralSklar` | 47 | General Sklar's Theorem, Grid Volume Additivity, and Ordinal Sums |
| `LogisticExtremal` | 39 | Symmetric Logistic Extremal (Gumbel–Hougaard) Copulas |
| `MarkovProduct` | 23 | Markov Product of Bivariate Copulas and the $\Psi$ Transformation |
| `Measure` | 82 | Bivariate Copula Measures, Conditional CDF Kernels, and Distributional Transforms |
| `Multivariate/Basic` | 31 | Hyperrectangle Volumes, Multivariate Copulas, and Canonical Bounds |
| `Multivariate/BernsteinKantorovich` | 35 | Multivariate Bernstein–Kantorovich Copula Sieve and Uniform Density Approximation |
| `Multivariate/Calculus` | 31 | Multivariate Copula Calculus, Marginals, Permutations, Bivariate Bridge, and Bounds |
| `Multivariate/Density` | 66 | Multivariate Copula Densities and Sklar's Density Factorization Theorem |
| `Multivariate/FrechetLower` | 11 | McNeil–Nešlehová Dimension Threshold and Pointwise Sharpness of `W_d` |
| `Multivariate/GaussianMixture` | 22 | Multivariate Gaussian Mixture Copulas |
| `Multivariate/Measure` | 30 | Multivariate Copula Measures, Marginals, and Sklar's Theorem |
| `Multivariate/OrderStatistics` | 20 | Order-Statistic Laws and Sklar Joint Laws under Multivariate Copulas |
| `Multivariate/Sklar` | 41 | Multivariate Sklar's Theorem, Distributional Transforms, and Density Factorization |
| `Multivariate/Survival` | 34 | Multivariate Marginals, Survival Duality, and Multivariate FGM Copulas |
| `Multivariate/SurvivalCoupling` | 13 | Multivariate Survival Functions and Universal Survival Quantile Couplings |
| `Multivariate/Transform` | 28 | Partial Survival Flips, Coordinate Permutations, and Sklar Transformations |
| `Shuffle` | 58 | Unit-Interval Partitions and Shuffles of the Comonotonicity Copula |
| `Symmetry` | 81 | Dihedral Symmetries, Supremum Geometry, and Shuffle Reflections of Bivariate Copulas |
| `TwoIncreasing` | 16 | Two-Increasingness Criteria, Grid Additivity, and Continuity Extensions |
| `Wasserstein` | 87 | Quadratic Wasserstein Geometry of Bivariate Copulas and Monotone Dependence |

### The Ali–Mikhail–Haq Parametric Copula Family

`PaperLib.Probability.Copula.Archimedean.AliMikhailHaq` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/Archimedean/AliMikhailHaq.lean) · 16 public theorems · 4 definitions · 365 lines

This module constructs the Ali–Mikhail–Haq bivariate parametric copula family `C^{AMH}_δ(u, v) = u v / (1 + δ(1 - u)(1 - v))` for `δ ∈ [-1, 1]` (with `C^{AMH}_{-1}(0, 0) = 0`), proving copula validity uniformly across `[-1, 1]` via a multiaffine corner reduction of the planar rectangle volume, together with symmetry, survival-copula algebra, concordance antitonicity in `δ`, and quadrant dominance relative to `Copula.indep`.

**Main declarations**

- `ProbabilityTheory.Copula.aliMikhailHaqDenom`, `ProbabilityTheory.Copula.aliMikhailHaqDenom_nonneg`, `ProbabilityTheory.Copula.aliMikhailHaqDenom_pos`: the denominator kernel `1 + δ(1 - u)(1 - v)` and its sharp nonnegativity and positivity bounds on `[0, 1]²`.
- `ProbabilityTheory.Copula.aliMikhailHaq`, `ProbabilityTheory.Copula.aliMikhailHaq_apply`, `ProbabilityTheory.Copula.aliMikhailHaq_eq_ite`: bundled Ali–Mikhail–Haq copulas on `[-1, 1]`.
- `ProbabilityTheory.Copula.aliMikhailHaq_zero`, `ProbabilityTheory.Copula.swap_aliMikhailHaq`, `ProbabilityTheory.Copula.mul_survival_aliMikhailHaq`, `ProbabilityTheory.Copula.survival_aliMikhailHaq_apply`: specialization to `Copula.indep`, symmetry, and explicit survival-copula identities.
- `ProbabilityTheory.Copula.aliMikhailHaq_anti`, `ProbabilityTheory.Copula.aliMikhailHaq_strictAnti`, `ProbabilityTheory.Copula.indep_le_aliMikhailHaq`, `ProbabilityTheory.Copula.aliMikhailHaq_le_indep`, `ProbabilityTheory.Copula.aliMikhailHaq_neg_half_ne_pos_half`: concordance antitonicity in `δ`, positive/negative quadrant dominance relative to `Copula.indep`, and distinctness at `δ = ±1/2`.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Hofert, Kojadinovic, Mächler & Yan 2018](https://doi.org/10.1007/978-3-319-89635-9), *Elements of Copula Modeling with R*; [Ali, Mikhail & Haq 1978](https://doi.org/10.1016/0047-259x(78)90063-5), *A class of bivariate distributions including the bivariate logistic*; [Genest & Mackay 1986](https://doi.org/10.1080/00031305.1986.10475414), *The Joy of Copulas: Bivariate Distributions with Uniform Marginals*


### The Multivariate Ali–Mikhail–Haq Archimedean Generator Family

`PaperLib.Probability.Copula.Archimedean.AmhMultivariate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/Archimedean/AmhMultivariate.lean) · 21 public theorems · 1 definitions · 511 lines

This module develops the multivariate Ali–Mikhail–Haq (AMH) Archimedean copula generator family `amhGen γ t = (1 - γ) / (exp t - γ)` for `γ < 1`: boundary values, continuity on `[0, ∞)`, decay at infinity, complete monotonicity on `(0, ∞)` for `0 ≤ γ < 1` via geometric-series expansion in exponentials `exp (-(k + 1) t)` and pointwise closure of complete monotonicity, finite-order `2`-monotonicity for all `γ ∈ (-1, 1)` and `3`-monotonicity for `γ ∈ (-1, 1)` with `0 ≤ 1 + 4 * γ + γ ^ 2`, closed-form generalized inverse and first derivatives for all `γ ∈ (-1, 1)`, and direct algebraic super-additivity of composite generators yielding multivariate concordance ordering.

**Main declarations**

- `ProbabilityTheory.amhGen`, `ProbabilityTheory.amhGen_def`, `ProbabilityTheory.amhGen_apply`, `ProbabilityTheory.amhGen_zero`, `ProbabilityTheory.continuousOn_amhGen`, `ProbabilityTheory.tendsto_amhGen_atTop`: definition and boundary/regularity properties of the Ali–Mikhail–Haq generator for `γ < 1`.
- `ProbabilityTheory.isContinuousCompletelyMonotoneOnIoi_amhGen`, `ProbabilityTheory.isDMonotoneOn_amhGen`, `ProbabilityTheory.isArchimedeanGenerator_amhGen`: complete monotonicity and arbitrary-order `d`-dimensional Archimedean generation for `0 ≤ γ < 1`.
- `ProbabilityTheory.isDMonotoneOn_two_amhGen`, `ProbabilityTheory.isArchimedeanGenerator_two_amhGen`, `ProbabilityTheory.isDMonotoneOn_three_amhGen`, `ProbabilityTheory.isArchimedeanGenerator_three_amhGen`: finite-order `2`- and `3`-monotone generation for `γ ∈ (-1, 1)` and `0 ≤ 1 + 4 * γ + γ ^ 2`.
- `ProbabilityTheory.archimedeanInv_amhGen`, `ProbabilityTheory.hasDerivAt_amhGen`, `ProbabilityTheory.deriv_amhGen`, `ProbabilityTheory.deriv_amhGen_archimedeanInv`, `ProbabilityTheory.neg_amhGen_div_deriv`: explicit inverse, first derivative, derivative at the inverse, and negative log-derivative ratio.
- `ProbabilityTheory.isSuperadditiveOnIci_archimedeanInv_amhGen_comp_expLaplaceGen`, `ProbabilityTheory.isSuperadditiveOnIci_archimedeanInv_amhGen_comp_amhGen`, `ProbabilityTheory.MultivariateCopula.ofArchimedean_expLaplaceGen_le_amhGen`, `ProbabilityTheory.MultivariateCopula.ofArchimedean_amhGen_le_of_le`: algebraic super-additivity of composite generators and multivariate concordance ordering.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Hofert, Kojadinovic, Mächler & Yan 2018](https://doi.org/10.1007/978-3-319-89635-9), *Elements of Copula Modeling with R*; [Ali, Mikhail & Haq 1978](https://doi.org/10.1016/0047-259x(78)90063-5), *A class of bivariate distributions including the bivariate logistic*; [McNeil & Nešlehová 2009](https://doi.org/10.1214/07-aos556), *Multivariate Archimedean copulas, d-monotone functions and ℓ1-norm symmetric distributions*; [Kimberling 1974](https://doi.org/10.1007/bf01832852), *A probabilistic interpretation of complete monotonicity*


### Finite Archimedean Generators, Truncated Pseudo-Inverses, and Schweizer–Sklar Theorem

`PaperLib.Probability.Copula.Archimedean.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/Archimedean/Basic.lean) · 49 public theorems · 8 definitions · 577 lines

Flags: 1 formalization caveat

This module develops finite Archimedean pre-generators and generators `φ : ℝ → ℝ` on `[0, 1]`, their truncated pseudo-inverses `φ^{[-1]}` on `[0, ∞)`, the pseudo-inverse Galois calculus and convexity transfer, commutative associative monoid laws and positive scalar invariance for the generated binary operation `C_φ(u, v) = φ^{[-1]}(φ(u) + φ(v))`, the Schweizer–Sklar convexity characterization of bivariate copulas, bundled finite Archimedean copulas `Copula.ofFiniteArchimedean`, and canonical interior zero divisors.

**Main declarations**

- `ProbabilityTheory.IsFiniteArchimedeanPreGenerator`, `ProbabilityTheory.IsFiniteArchimedeanGenerator`, `ProbabilityTheory.archimedeanPseudoInv`, `ProbabilityTheory.archimedeanPseudoInvUnit`, `ProbabilityTheory.archimedeanOp`, `ProbabilityTheory.archimedeanOpUnit`: finite Archimedean pre-generators and generators, truncated pseudo-inverse, and generated binary operation.
- `ProbabilityTheory.archimedeanPseudoInv_le_iff`, `ProbabilityTheory.convexOn_iff_convexOn_archimedeanPseudoInv`, `ProbabilityTheory.archimedeanOp_assoc`, `ProbabilityTheory.archimedeanOp_smul`: pseudo-inverse Galois connection, convexity transfer, commutative monoid laws, and positive scale invariance.
- `ProbabilityTheory.isCopula_archimedeanOp_iff`, `ProbabilityTheory.isCopula_archimedeanOp_iff_isFiniteArchimedeanGenerator`, `ProbabilityTheory.Copula.ofFiniteArchimedean`, `ProbabilityTheory.archimedeanZeroDivisor`: Schweizer–Sklar convexity characterization, bundled finite Archimedean copulas, and canonical interior zero divisor.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Klement, Mesiar & Pap 2000](https://doi.org/10.1007/978-94-015-9540-7), *Triangular Norms*; [Genest & Mackay 1986](https://doi.org/10.1080/00031305.1986.10475414), *The Joy of Copulas: Bivariate Distributions with Uniform Marginals*; [Schweizer & Sklar 1974](https://doi.org/10.4064/sm-52-1-43-52), *Operations on distribution functions not derivable from operations on random variables*


### The Multivariate Clayton Archimedean Generator Family

`PaperLib.Probability.Copula.Archimedean.Clayton` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/Archimedean/Clayton.lean) · 24 public theorems · 1 definitions · 603 lines

This module develops the multivariate Clayton Archimedean generator family across both the positive completely monotone regime (`γ > 0`, recovering `claytonGen γ`) and the negative finite-order `d`-monotone regime (`-1 / (d - 1) ≤ γ < 0`, `d ≥ 2`), where the generator takes the truncated power form `claytonMultivariateGen γ t = (max (1 + γ * t) 0) ^ (-1 / γ)`.

**Main declarations**

- `ProbabilityTheory.claytonMultivariateGen`, `ProbabilityTheory.claytonMultivariateGen_def`, `ProbabilityTheory.claytonMultivariateGen_apply`, `ProbabilityTheory.claytonMultivariateGen_zero`, `ProbabilityTheory.claytonMultivariateGen_eq_claytonGen_of_pos`, `ProbabilityTheory.claytonMultivariateGen_eq_zero_of_ge`: truncated power Clayton generator, boundary normalization, agreement with `claytonGen` for `γ > 0`, and vanishing beyond `-1 / γ` for `γ < 0`.
- `ProbabilityTheory.archimedeanInv_claytonGen`, `ProbabilityTheory.hasDerivAt_claytonGen`, `ProbabilityTheory.deriv_claytonGen`, `ProbabilityTheory.deriv_claytonGen_archimedeanInv`, `ProbabilityTheory.neg_claytonGen_div_deriv`: explicit inverse and derivative calculus for `claytonGen γ` (`γ > 0`).
- `ProbabilityTheory.isSuperadditiveOnIci_archimedeanInv_claytonGen_comp_expLaplaceGen`, `ProbabilityTheory.isSuperadditiveOnIci_archimedeanInv_claytonGen_comp_claytonGen`, `ProbabilityTheory.MultivariateCopula.ofArchimedean_expLaplaceGen_le_claytonGen`, `ProbabilityTheory.MultivariateCopula.ofArchimedean_claytonGen_le_of_le`: super-additivity of composite generators and multivariate concordance ordering for `claytonGen`.
- `ProbabilityTheory.isDMonotoneOn_claytonMultivariateGen_of_neg`, `ProbabilityTheory.isArchimedeanGenerator_claytonMultivariateGen_of_neg`, `ProbabilityTheory.isDMonotoneOn_claytonMultivariateGen`, `ProbabilityTheory.isArchimedeanGenerator_claytonMultivariateGen`: finite-order `d`-monotonicity and `d`-dimensional Archimedean generation on `-(1 / (d - 1)) ≤ γ`, `γ ≠ 0`.
- `ProbabilityTheory.archimedeanInv_claytonMultivariateGen`, `ProbabilityTheory.hasDerivAt_claytonMultivariateGen_of_pos_arg`, `ProbabilityTheory.deriv_claytonMultivariateGen_archimedeanInv`, `ProbabilityTheory.neg_claytonMultivariateGen_div_deriv`, `ProbabilityTheory.deriv_claytonMultivariateGen_eq_zero_of_gt`, `ProbabilityTheory.MultivariateCopula.ofArchimedean_claytonMultivariateGen_eq_claytonGen`: full-range inverse and derivative identities and copula coincidence on `γ > 0`.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Hofert, Kojadinovic, Mächler & Yan 2018](https://doi.org/10.1007/978-3-319-89635-9), *Elements of Copula Modeling with R*; [Clayton 1978](https://doi.org/10.1093/biomet/65.1.141), *A Model for Association in Bivariate Life Tables and Its Application in Epidemiological Studies of Familial Tendency in Chronic Disease Incidence*; [McNeil & Nešlehová 2009](https://doi.org/10.1214/07-aos556), *Multivariate Archimedean copulas, d-monotone functions and ℓ1-norm symmetric distributions*


### Canonical Archimedean Families, Clayton Copulas, and Subadditive Ordering

`PaperLib.Probability.Copula.Archimedean.Families` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/Archimedean/Families.lean) · 28 public theorems · 5 definitions · 425 lines

This module instantiates canonical finite and strict Archimedean copula families: the Łukasiewicz generator yielding `Copula.frechetLower`, the exponential Laplace generator yielding `Copula.indep`, the Fréchet–Hoeffding upper-bound obstruction for both finite and strict generators, a strictly concave non-copula counterexample and non-vacuity/non-tautology witnesses, the Clayton parametric family `Copula.clayton θ hθ` (`θ > 0`), and the subadditive composite generator concordance ordering theorem yielding strict parameter monotonicity of the Clayton family.

**Main declarations**

- `ProbabilityTheory.lukasiewiczGen`, `ProbabilityTheory.Copula.ofFiniteArchimedean_lukasiewiczGen`, `ProbabilityTheory.expLaplaceGen`, `ProbabilityTheory.Copula.ofStrictLaplace_expLaplaceGen`: canonical generators recovering `Copula.frechetLower` and `Copula.indep`.
- `ProbabilityTheory.archimedeanOp_ne_frechetUpper`, `ProbabilityTheory.Copula.ofStrictLaplace_ne_frechetUpper`, `ProbabilityTheory.concavePreGen`, `ProbabilityTheory.not_isCopula_archimedeanOp_concavePreGen`: upper-bound obstruction and concave non-copula counterexample.
- `ProbabilityTheory.claytonGen`, `ProbabilityTheory.strictLaplaceInv_claytonGen`, `ProbabilityTheory.Copula.clayton`, `ProbabilityTheory.Copula.clayton_apply_of_pos`: the Clayton generator and parametric copula family.
- `ProbabilityTheory.subadditive_Ici_of_concaveOn`, `ProbabilityTheory.Copula.ofStrictLaplace_le_of_subadditive`, `ProbabilityTheory.Copula.indep_lt_clayton`, `ProbabilityTheory.Copula.clayton_lt_frechetUpper`, `ProbabilityTheory.Copula.clayton_strictMono`: subadditive concordance comparison and strict parameter monotonicity of the Clayton family.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*; [Clayton 1978](https://doi.org/10.1093/biomet/65.1.141), *A Model for Association in Bivariate Life Tables and Its Application in Epidemiological Studies of Familial Tendency in Chronic Disease Incidence*; [Genest & Mackay 1986](https://doi.org/10.1080/00031305.1986.10475414), *The Joy of Copulas: Bivariate Distributions with Uniform Marginals*; [Joe 1993](https://doi.org/10.1006/jmva.1993.1061), *Parametric Families of Multivariate Distributions with Given Margins*


### The Frank Parametric Archimedean Copula Family

`PaperLib.Probability.Copula.Archimedean.Frank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/Archimedean/Frank.lean) · 15 public theorems · 2 definitions · 636 lines

This module develops the Frank strict Laplace-type generator `frankGen θ` (`θ > 0`), its first and second derivatives, strict Laplace generator verification, closed-form inverse `strictLaplaceInv (frankGen θ)`, and the bundled Frank copula family `Copula.frank θ hθ`, together with closed-form evaluation, symmetry, strict positive quadrant dependence relative to `Copula.indep`, strict upper-bound separation from `Copula.frechetUpper`, strict parameter monotonicity, and right-hand convergence to `Copula.indep` as `θ → 0⁺`.

**Main declarations**

- `ProbabilityTheory.frankGen`, `ProbabilityTheory.frankGen_def`, `ProbabilityTheory.frankGen_apply`: the Frank Laplace generator `ψ_{Fr,θ}(s) = -(1 / θ) * log (1 - (1 - exp (-θ)) * exp (-s))`.
- `ProbabilityTheory.hasDerivAt_frankGen`, `ProbabilityTheory.deriv_frankGen`, `ProbabilityTheory.hasDerivAt_deriv_frankGen`, `ProbabilityTheory.deriv_deriv_frankGen`: first and second derivatives of `frankGen θ` on `[0, ∞)` and `(0, ∞)`.
- `ProbabilityTheory.isStrictLaplaceGenerator_frankGen`, `ProbabilityTheory.strictLaplaceInv_frankGen`: strict Laplace-type generator verification for `θ > 0` and closed-form inverse on `(0, 1]`.
- `ProbabilityTheory.Copula.frank`, `ProbabilityTheory.Copula.frank_def`, `ProbabilityTheory.Copula.frank_apply`, `ProbabilityTheory.Copula.swap_frank`: bundled Frank copulas on `unitInterval²`, closed-form evaluation on all of `[0, 1]²`, and symmetry.
- `ProbabilityTheory.Copula.indep_lt_frank`, `ProbabilityTheory.Copula.frank_lt_frechetUpper`, `ProbabilityTheory.Copula.frank_strictMono`, `ProbabilityTheory.Copula.tendsto_frank_nhdsGT_zero`: strict positive quadrant dependence, strict upper-bound separation, strict parameter monotonicity, and independence limit `θ → 0⁺`.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Klement, Mesiar & Pap 2000](https://doi.org/10.1007/978-94-015-9540-7), *Triangular Norms*; [Frank 1979](https://doi.org/10.1007/bf02189866), *On the simultaneous associativity of F(x, y) and x + y − F(x, y)*; [Genest & Mackay 1986](https://doi.org/10.1080/00031305.1986.10475414), *The Joy of Copulas: Bivariate Distributions with Uniform Marginals*


### The Multivariate Frank Archimedean Generator Family

`PaperLib.Probability.Copula.Archimedean.FrankMultivariate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/Archimedean/FrankMultivariate.lean) · 19 public theorems · 0 definitions · 715 lines

This module develops the multivariate Frank Archimedean copula generator family built on the canonical `ProbabilityTheory.frankGen` (`PaperLib.Probability.Copula.Archimedean.Frank`), `frankGen γ t = -(1 / γ) * log (1 - (1 - exp (-γ)) * exp (-t))` for `γ ≠ 0`: boundary values, continuity on `[0, ∞)`, decay at infinity, complete monotonicity on `(0, ∞)` for `γ > 0` via the Mercator series representation and pointwise closure of complete monotonicity, finite-order `2`-monotonicity for all `γ < 0` and `3`-monotonicity for `-log 2 ≤ γ < 0`, closed-form generalized inverse and first derivatives for all `γ ≠ 0`, and convexity-driven super-additivity of composite generators yielding multivariate concordance ordering across the entire family.

**Main declarations**

- `ProbabilityTheory.frankGen_zero`, `ProbabilityTheory.continuousOn_frankGen`, `ProbabilityTheory.tendsto_frankGen_atTop`: boundary and regularity properties of `frankGen` for all `γ ≠ 0`.
- `ProbabilityTheory.isContinuousCompletelyMonotoneOnIoi_frankGen`, `ProbabilityTheory.isDMonotoneOn_frankGen`, `ProbabilityTheory.isArchimedeanGenerator_frankGen`: complete monotonicity and arbitrary-order `d`-dimensional Archimedean generation for `0 < γ`.
- `ProbabilityTheory.isDMonotoneOn_two_frankGen`, `ProbabilityTheory.isArchimedeanGenerator_two_frankGen`, `ProbabilityTheory.isDMonotoneOn_three_frankGen`, `ProbabilityTheory.isArchimedeanGenerator_three_frankGen`: finite-order `2`- and `3`-monotone generation for negative parameters `γ < 0` and `-log 2 ≤ γ < 0`.
- `ProbabilityTheory.archimedeanInv_frankGen`, `ProbabilityTheory.hasDerivAt_frankGen_Ioi`, `ProbabilityTheory.deriv_frankGen_Ioi`, `ProbabilityTheory.deriv_frankGen_archimedeanInv`, `ProbabilityTheory.neg_frankGen_div_deriv`: explicit inverse, first derivative, derivative at the inverse, and negative log-derivative ratio for all `γ ≠ 0`.
- `ProbabilityTheory.isSuperadditiveOnIci_archimedeanInv_frankGen_comp_expLaplaceGen`, `ProbabilityTheory.isSuperadditiveOnIci_archimedeanInv_frankGen_comp_frankGen`, `ProbabilityTheory.MultivariateCopula.ofArchimedean_expLaplaceGen_le_frankGen`, `ProbabilityTheory.MultivariateCopula.ofArchimedean_frankGen_le_of_le`: super-additivity of composite generators and multivariate concordance ordering.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Hofert, Kojadinovic, Mächler & Yan 2018](https://doi.org/10.1007/978-3-319-89635-9), *Elements of Copula Modeling with R*; [Frank 1979](https://doi.org/10.1007/bf02189866), *On the simultaneous associativity of F(x, y) and x + y − F(x, y)*; [McNeil & Nešlehová 2009](https://doi.org/10.1214/07-aos556), *Multivariate Archimedean copulas, d-monotone functions and ℓ1-norm symmetric distributions*


### Independence Generator Calculus and the Multivariate Gumbel Archimedean Family

`PaperLib.Probability.Copula.Archimedean.Gumbel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/Archimedean/Gumbel.lean) · 25 public theorems · 1 definitions · 346 lines

This module supplies explicit inverse and derivative calculus for the independence (exponential) generator `expLaplaceGen` and develops the multivariate Gumbel–Hougaard Archimedean copula generator family `gumbelGen γ t = exp (-(t ^ (1 / γ)))` for `γ ≥ 1`: boundary values, decay at infinity, identification `gumbelGen 1 = expLaplaceGen`, complete monotonicity on `(0, ∞)` via the stretched-exponential Bernstein composition, `d`-monotonicity and `d`-dimensional Archimedean generation for all `d ≥ 2`, closed-form generalized inverse and first derivatives, and convexity-driven super-additivity of composite generators yielding multivariate concordance ordering across the entire Gumbel family.

**Main declarations**

- `ProbabilityTheory.archimedeanInv_expLaplaceGen`, `ProbabilityTheory.hasDerivAt_expLaplaceGen`, `ProbabilityTheory.deriv_expLaplaceGen`, `ProbabilityTheory.deriv_expLaplaceGen_archimedeanInv`, `ProbabilityTheory.neg_expLaplaceGen_div_deriv`: explicit inverse and derivative identities for the exponential generator `expLaplaceGen`.
- `ProbabilityTheory.gumbelGen`, `ProbabilityTheory.gumbelGen_def`, `ProbabilityTheory.gumbelGen_apply`, `ProbabilityTheory.gumbelGen_one_eq_expLaplaceGen`, `ProbabilityTheory.gumbelGen_zero`, `ProbabilityTheory.tendsto_gumbelGen_atTop`: definition, special case `γ = 1`, boundary normalization, and decay at infinity of the Gumbel generator.
- `ProbabilityTheory.isContinuousCompletelyMonotoneOnIoi_gumbelGen`, `ProbabilityTheory.isDMonotoneOn_gumbelGen`, `ProbabilityTheory.isArchimedeanGenerator_gumbelGen`: complete monotonicity, `d`-monotonicity, and `d`-dimensional Archimedean generation for `γ ≥ 1` and all `d ≥ 2`.
- `ProbabilityTheory.archimedeanInv_gumbelGen`, `ProbabilityTheory.hasDerivAt_gumbelGen`, `ProbabilityTheory.deriv_gumbelGen`, `ProbabilityTheory.deriv_gumbelGen_archimedeanInv`, `ProbabilityTheory.neg_gumbelGen_div_deriv`: closed-form generalized inverse, first derivative, derivative at the inverse, and negative inverse log-derivative ratio.
- `ProbabilityTheory.isSuperadditiveOnIci_archimedeanInv_gumbelGen_comp_expLaplaceGen`, `ProbabilityTheory.isSuperadditiveOnIci_archimedeanInv_gumbelGen_comp_gumbelGen`, `ProbabilityTheory.MultivariateCopula.ofArchimedean_expLaplaceGen_le_gumbelGen`, `ProbabilityTheory.MultivariateCopula.ofArchimedean_gumbelGen_le_of_le`, `ProbabilityTheory.MultivariateCopula.ofArchimedean_gumbelGen_one`, `ProbabilityTheory.MultivariateCopula.ofArchimedean_gumbelGen_lt_of_lt`, `ProbabilityTheory.MultivariateCopula.indep_lt_ofArchimedean_gumbelGen`: super-additivity of composite generators, independence specialization at `γ = 1`, and strict multivariate concordance ordering for the Gumbel family.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Hofert, Kojadinovic, Mächler & Yan 2018](https://doi.org/10.1007/978-3-319-89635-9), *Elements of Copula Modeling with R*; [Gumbel 1960](https://doi.org/10.1080/01621459.1960.10483368), *Bivariate Exponential Distributions*; [McNeil & Nešlehová 2009](https://doi.org/10.1214/07-aos556), *Multivariate Archimedean copulas, d-monotone functions and ℓ1-norm symmetric distributions*


### Smooth Strict Laplace Generators and the Gumbel–Barnett Copula Family

`PaperLib.Probability.Copula.Archimedean.GumbelBarnett` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/Archimedean/GumbelBarnett.lean) · 24 public theorems · 3 definitions · 503 lines

This module develops smoothness and mixed-partial density calculus for strict Laplace-type Archimedean copulas and constructs the Gumbel–Barnett parametric copula family for `θ ∈ (0, 1]`.

**Main declarations**

- `ProbabilityTheory.continuousOn_strictLaplaceInv`, `ProbabilityTheory.hasDerivAt_strictLaplaceInv`: continuity on `(0, 1]` and inverse-function differentiability on `(0, 1)` of `strictLaplaceInv ψ`.
- `ProbabilityTheory.hasDerivAt_ofStrictLaplace_cdf_right`, `ProbabilityTheory.hasDerivAt_deriv_ofStrictLaplace_cdf`, `ProbabilityTheory.deriv_deriv_ofStrictLaplace_cdf`: first and mixed second partial derivatives of the clamped distribution function `(Copula.ofStrictLaplace ψ hψ).cdf` on `(0, 1)²`.
- `ProbabilityTheory.gumbelBarnettGen`, `ProbabilityTheory.hasDerivAt_gumbelBarnettGen`, `ProbabilityTheory.hasDerivAt_deriv_gumbelBarnettGen`, `ProbabilityTheory.isStrictLaplaceGenerator_gumbelBarnettGen_iff`, `ProbabilityTheory.isStrictLaplaceGenerator_gumbelBarnettGen`, `ProbabilityTheory.not_isStrictLaplaceGenerator_gumbelBarnettGen_two`, `ProbabilityTheory.strictLaplaceInv_gumbelBarnettGen`: the Gumbel–Barnett generator, its first and second derivatives, sharp parameter characterization `θ ∈ (0, 1]`, counterexample at `θ = 2`, and closed-form inverse.
- `ProbabilityTheory.Copula.gumbelBarnett`, `ProbabilityTheory.Copula.gumbelBarnett_apply_of_pos`, `ProbabilityTheory.Copula.swap_gumbelBarnett`, `ProbabilityTheory.Copula.gumbelBarnett_lt_indep`, `ProbabilityTheory.Copula.frechetLower_lt_gumbelBarnett`, `ProbabilityTheory.Copula.gumbelBarnett_strictAnti`, `ProbabilityTheory.Copula.tendsto_gumbelBarnett_nhdsGT_zero`, `ProbabilityTheory.Copula.hasDerivAt_deriv_gumbelBarnett_cdf`, `ProbabilityTheory.Copula.deriv_deriv_gumbelBarnett_cdf`: bundled Gumbel–Barnett copulas, symmetry, strict negative quadrant dependence, strict lower-bound separation, strict parameter antitonicity, right-hand convergence to `Copula.indep` as `θ → 0⁺`, and interior mixed-partial density.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*; [Barnett 1980](https://doi.org/10.1080/03610928008827893), *Some bivariate uniform distributions*; [Gumbel 1960](https://doi.org/10.1080/01621459.1960.10483368), *Bivariate Exponential Distributions*; [Genest & Mackay 1986](https://doi.org/10.1080/00031305.1986.10475414), *The Joy of Copulas: Bivariate Distributions with Uniform Marginals*


### The Gumbel–Hougaard Generator and Parametric Copula Family

`PaperLib.Probability.Copula.Archimedean.GumbelHougaard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/Archimedean/GumbelHougaard.lean) · 25 public theorems · 3 definitions · 734 lines

This module develops the Gumbel–Hougaard Laplace-type generator `ψ_{GH,θ}(s) = exp(-s^{1/θ})` and the corresponding one-parameter family of strict Archimedean copulas `Copula.gumbelHougaard θ hθ` for `θ ∈ [1, ∞)`.

**Main declarations**

- `ProbabilityTheory.gumbelHougaardGen`, `ProbabilityTheory.hasDerivAt_gumbelHougaardGen`, `ProbabilityTheory.hasDerivAt_deriv_gumbelHougaardGen`, `ProbabilityTheory.isStrictLaplaceGenerator_gumbelHougaardGen_iff`, `ProbabilityTheory.isStrictLaplaceGenerator_gumbelHougaardGen`, `ProbabilityTheory.not_isStrictLaplaceGenerator_gumbelHougaardGen_half`, `ProbabilityTheory.strictLaplaceInv_gumbelHougaardGen`: the Gumbel–Hougaard generator, its first and second derivatives on `(0, ∞)`, sharp parameter characterization `1 ≤ θ`, counterexample at `θ = 1 / 2`, and closed-form inverse `(-log u)^θ`.
- `ProbabilityTheory.Copula.gumbelHougaard`, `ProbabilityTheory.Copula.gumbelHougaard_apply_of_pos`, `ProbabilityTheory.Copula.gumbelHougaard_one`, `ProbabilityTheory.Copula.swap_gumbelHougaard`, `ProbabilityTheory.Copula.gumbelHougaard_mono`, `ProbabilityTheory.Copula.gumbelHougaard_strictMono`, `ProbabilityTheory.Copula.indep_le_gumbelHougaard`, `ProbabilityTheory.Copula.indep_lt_gumbelHougaard`, `ProbabilityTheory.Copula.gumbelHougaard_lt_frechetUpper`: bundled Gumbel–Hougaard copulas, reduction to `Copula.indep` at `θ = 1`, symmetry, concordance monotonicity in `θ`, positive quadrant dominance, and strict upper-bound separation.
- `ProbabilityTheory.Copula.hasUpperTailDep_gumbelHougaard`, `ProbabilityTheory.Copula.hasLowerTailDep_gumbelHougaard`: asymmetric extremal tail dependence (`λ_U = 2 - 2^{1/θ}` and `λ_L = 0`).
- `ProbabilityTheory.Copula.hasDerivAt_gumbelHougaard_cdf_left`, `ProbabilityTheory.Copula.concaveOn_gumbelHougaard_cdf_left`: explicit first-coordinate partial derivative on `(0, 1)²` and concavity of `u ↦ C_{GH,θ}(u, v)` on `[0, 1]`.
- `ProbabilityTheory.kendallTau_of_sklarCopula_gumbelHougaard`, `ProbabilityTheory.kendallTau_of_sklarCopula_survival_gumbelHougaard`: Genest–MacKay Kendall's tau evaluation `τ = (θ - 1) / θ` for Gumbel–Hougaard Sklar and survival copulas.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Salvadori, Michele, Kottegoda & Rosso 2014](https://doi.org/10.1007/1-4020-4415-1), *Extremes in Nature: An Approach Using Copulas*; [Gumbel 1960](https://doi.org/10.1080/01621459.1960.10483368), *Bivariate Exponential Distributions*; [Hougaard 1986](https://doi.org/10.2307/2336531), *A Class of Multivariate Failure Time Distributions*


### `d`-Monotone Generators, Multivariate Archimedean Copulas, and Concordance Ordering

`PaperLib.Probability.Copula.Archimedean.Multivariate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/Archimedean/Multivariate.lean) · 75 public theorems · 6 definitions · 1,307 lines

Flags: 1 formalization caveat

This module develops `d`-monotone functions and `d`-dimensional Archimedean copulas (McNeil & Nešlehová 2009; Li & Fang 2015) on canonical `Mathlib`, `TauCeti`, and `PaperLib` carriers: `IsDMonotoneOn` regularity, order monotonicity, complete-monotonicity bridges, and signed iterated forward-difference inequalities; `IsArchimedeanGenerator` calculus and strict decrease on the positive support; the generalized inverse `archimedeanInv` with continuity, supremum representation, and inverse-function derivative for `3 ≤ d`; McNeil–Nešlehová sufficiency constructing `MultivariateCopula.ofArchimedean`; and `IsSuperadditiveOnIci` with Li–Fang Lemma A.1 concordance ordering plus exponential, Clayton, and non-strict hinge witnesses.

**Main declarations**

- `ProbabilityTheory.IsDMonotoneOn`, `ProbabilityTheory.isDMonotoneOn_iff`, `ProbabilityTheory.isDMonotoneOn_def`, `ProbabilityTheory.IsDMonotoneOn.contDiffOn`, `ProbabilityTheory.IsDMonotoneOn.mono_order`, `ProbabilityTheory.IsDMonotoneOn.neg_one_pow_mul_iterForwardDiff_nonneg`, `ProbabilityTheory.isDMonotoneOn_Ioi_of_isCompletelyMonotoneOnIoi`, `ProbabilityTheory.IsDMonotoneOn.neg_one_pow_mul_finsetForwardDiff_deriv_nonneg`, `ProbabilityTheory.IsDMonotoneOn.neg_one_pow_mul_finsetForwardDiff_deriv_pos`.
- `ProbabilityTheory.IsArchimedeanGenerator`, `ProbabilityTheory.isArchimedeanGenerator_iff`, `ProbabilityTheory.isArchimedeanGenerator_def`, `ProbabilityTheory.IsArchimedeanGenerator.antitoneOn_Ici`, `ProbabilityTheory.IsArchimedeanGenerator.convexOn_Ici`, `ProbabilityTheory.IsArchimedeanGenerator.lt_of_lt_of_pos`, `ProbabilityTheory.IsArchimedeanGenerator.deriv_lt_zero_of_pos`, `ProbabilityTheory.isArchimedeanGenerator_of_isContinuousCompletelyMonotoneOnIoi`.
- `ProbabilityTheory.archimedeanInv`, `ProbabilityTheory.archimedeanInv_eq_strictLaplaceInv`, `ProbabilityTheory.apply_archimedeanInv`, `ProbabilityTheory.archimedeanInv_apply_self`, `ProbabilityTheory.strictAntiOn_archimedeanInv`, `ProbabilityTheory.continuousOn_archimedeanInv`, `ProbabilityTheory.archimedeanInv_eq_sSup_gt`, `ProbabilityTheory.hasDerivAt_archimedeanInv`.
- `ProbabilityTheory.archimedeanCopulaFun`, `ProbabilityTheory.isMultivariateCopula_archimedeanCopulaFun`, `ProbabilityTheory.MultivariateCopula.ofArchimedean`, `ProbabilityTheory.MultivariateCopula.ofArchimedean_subset_apply`, `ProbabilityTheory.MultivariateCopula.ofArchimedean_perm`.
- `ProbabilityTheory.IsSuperadditiveOnIci`, `ProbabilityTheory.isSuperadditiveOnIci_of_convexOn`, `ProbabilityTheory.IsSuperadditiveOnIci.sum_le`, `ProbabilityTheory.MultivariateCopula.ofArchimedean_le_of_superadditive`, `ProbabilityTheory.MultivariateCopula.ofArchimedean_expLaplaceGen`, `ProbabilityTheory.MultivariateCopula.indep_lt_ofArchimedean_claytonGen`, `ProbabilityTheory.isArchimedeanGenerator_hinge_two`, `ProbabilityTheory.not_isDMonotoneOn_hinge_three`.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Hofert, Kojadinovic, Mächler & Yan 2018](https://doi.org/10.1007/978-3-319-89635-9), *Elements of Copula Modeling with R*; [McNeil & Nešlehová 2009](https://doi.org/10.1214/07-aos556), *Multivariate Archimedean copulas, d-monotone functions and ℓ1-norm symmetric distributions*; [Kimberling 1974](https://doi.org/10.1007/bf01832852), *A probabilistic interpretation of complete monotonicity*; [Li & Fang 2014](https://doi.org/10.1016/j.jmva.2014.09.016), *Ordering properties of order statistics from random variables of Archimedean copulas with applications*


### Strict Laplace-Type Generators and Strict Archimedean Copulas

`PaperLib.Probability.Copula.Archimedean.StrictLaplace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/Archimedean/StrictLaplace.lean) · 33 public theorems · 5 definitions · 345 lines

Flags: 1 formalization caveat

This module develops strict Laplace-type inverse generators `ψ : ℝ → ℝ` on `[0, ∞)`, their inverses `ψ^{-1}` on `(0, 1]`, the generated strict Archimedean binary operation `A_ψ`, and bundled strict Archimedean copulas `Copula.ofStrictLaplace`, together with `Copula.applyUnit`, symmetry, strict interior positivity, associativity, and strict negative-diagonal dominance.

**Main declarations**

- `ProbabilityTheory.IsStrictLaplaceGenerator`, `ProbabilityTheory.isStrictLaplaceGenerator_iff`, `ProbabilityTheory.strictLaplaceInv`, `ProbabilityTheory.strictArchimedeanOp`, `ProbabilityTheory.Copula.ofStrictLaplace`: strict Laplace-type inverse generators, inverse on `(0, 1]`, generated binary operation, and bundled strict Archimedean copula.
- `ProbabilityTheory.Copula.applyUnit`: bundled `unitInterval`-valued evaluation of a bivariate copula.
- `ProbabilityTheory.isCopula_strictArchimedeanOp`, `ProbabilityTheory.Copula.swap_ofStrictLaplace`, `ProbabilityTheory.Copula.ofStrictLaplace_pos`, `ProbabilityTheory.Copula.ofStrictLaplace_assoc`, `ProbabilityTheory.Copula.ofStrictLaplace_diag_lt`: copula verification, symmetry, strict interior positivity, associativity, and strict diagonal dominance.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Klement, Mesiar & Pap 2000](https://doi.org/10.1007/978-94-015-9540-7), *Triangular Norms*; [Marshall & Olkin 1988](https://doi.org/10.1080/01621459.1988.10478671), *Families of Multivariate Distributions*; [Kimberling 1974](https://doi.org/10.1007/bf01832852), *A probabilistic interpretation of complete monotonicity*; [Genest & Mackay 1986](https://doi.org/10.1080/00031305.1986.10475414), *The Joy of Copulas: Bivariate Distributions with Uniform Marginals*


### Non-Exchangeability, Radial Asymmetry, and Pointwise Maximal Asymmetry of Bivariate Copulas

`PaperLib.Probability.Copula.Asymmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/Asymmetry.lean) · 65 public theorems · 5 definitions · 890 lines

This module develops the uniform-norm non-exchangeability measure `μ_T(C)` (`Copula.nonExchangeability`) and radial asymmetry measure `μ_R(C)` (`Copula.radialAsymmetry`) of bivariate copulas, establishing their `2`-Lipschitz continuity with respect to the uniform norm on `C(unitInterval × unitInterval, ℝ)`, unsigned and signed attainment on `unitInterval × unitInterval`, vanishing characterizations, and dihedral `D₄` transformation laws (including both cosets of the Klein four-subgroup), together with the Klement–Mesiar and Nelsen closed-form pointwise maximal asymmetry functions `d_T(u, v)` (`maxNonExchangeabilityFun`) and `d_R(u, v)` (`maxRadialAsymmetryFun`), explicit evaluations at `Copula.ordinalMW (1 / 3)` and its horizontal reflection, and full-range attainment `Set.Icc 0 (1 / 3)` for both `μ_T` and `μ_R`.

**Main declarations**

- `ProbabilityTheory.Copula.nonExchangeability`, `ProbabilityTheory.Copula.radialAsymmetry`, `ProbabilityTheory.Copula.abs_nonExchangeability_sub_le`, `ProbabilityTheory.Copula.abs_radialAsymmetry_sub_le`: uniform non-exchangeability and radial asymmetry measures and their `2`-Lipschitz continuity under `‖·‖_∞`.
- `ProbabilityTheory.Copula.isGreatest_nonExchangeability`, `ProbabilityTheory.Copula.isGreatest_sub_swap_nonExchangeability`, `ProbabilityTheory.Copula.exists_sub_swap_eq_nonExchangeability`, `ProbabilityTheory.Copula.isGreatest_radialAsymmetry`, `ProbabilityTheory.Copula.isGreatest_sub_survival_radialAsymmetry`, `ProbabilityTheory.Copula.exists_sub_survival_eq_radialAsymmetry`, `ProbabilityTheory.Copula.nonExchangeability_smul_dihedral`, `ProbabilityTheory.Copula.nonExchangeability_smul_dihedral_of_not_commute`, `ProbabilityTheory.Copula.radialAsymmetry_smul_dihedral`: unsigned and signed maxima, vanishing iff symmetry, and `DihedralGroup 4` transformation laws.
- `ProbabilityTheory.maxNonExchangeabilityFun`, `ProbabilityTheory.maxRadialAsymmetryFun`, `ProbabilityTheory.maxNonExchangeabilityFun_eq`, `ProbabilityTheory.isGreatest_maxNonExchangeabilityFun`, `ProbabilityTheory.maxRadialAsymmetryFun_eq`, `ProbabilityTheory.isGreatest_maxRadialAsymmetryFun`: exact closed forms and copula attainment for the pointwise maximal asymmetry envelopes.
- `ProbabilityTheory.Copula.nonExchangeability_le_one_third`, `ProbabilityTheory.Copula.radialAsymmetry_le_one_third`, `ProbabilityTheory.Copula.radialAsymmetry_ordinalMW_one_third`, `ProbabilityTheory.Copula.nonExchangeability_ordinalMW_one_third`, `ProbabilityTheory.Copula.nonExchangeability_reflectFst_ordinalMW_one_third`, `ProbabilityTheory.Copula.radialAsymmetry_reflectFst_ordinalMW_one_third`, `ProbabilityTheory.Copula.range_nonExchangeability`, `ProbabilityTheory.Copula.range_radialAsymmetry`: sharp global `1 / 3` bounds, canonical ordinal witnesses, and exact `[0, 1 / 3]` ranges.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*; [Nelsen 2007](https://doi.org/10.1007/s00362-006-0336-5), *Extremes of nonexchangeability*; [Fuchs & Schmidt 2014](https://doi.org/10.14736/kyb-2014-1-0109), *Bivariate copulas: Transformations, asymmetry and measures of concordance*


### Bistochastic Matrices and Checkerboard Copula Uniform Approximation

`PaperLib.Probability.Copula.Checkerboard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/Checkerboard.lean) · 81 public theorems · 11 definitions · 960 lines

Flags: 1 formalization caveat

This module develops the canonical correspondence between bistochastic (doubly stochastic) matrices and piecewise bilinear checkerboard copulas on finite uniform grids over `unitInterval × unitInterval` (`[0, 1]²`), following Li, Mikusiński, and Taylor.

**Main declarations**

- `ProbabilityTheory.IsCheckerboardWeightMatrix`, `ProbabilityTheory.isCheckerboardWeightMatrix_iff_smul_mem_doublyStochastic`: checkerboard weight matrices and their exact characterization via `doublyStochastic ℝ (Fin m)`.
- `ProbabilityTheory.copulaGridPoint`, `ProbabilityTheory.cellCoverage`, `ProbabilityTheory.inv_mul_sum_cellCoverage`: uniform grid vertices, cell coverage fractions, and their partition of unity.
- `ProbabilityTheory.checkerboardFun`, `ProbabilityTheory.Copula.checkerboardOfMatrix`, `ProbabilityTheory.Copula.checkerboardOfDoublyStochastic`, `ProbabilityTheory.Copula.checkerboardPerm`: checkerboard copulas of weight, bistochastic, and permutation matrices.
- `ProbabilityTheory.Copula.gridWeightMatrix`, `ProbabilityTheory.Copula.checkerboardApprox`, `ProbabilityTheory.Copula.checkerboardApprox_copulaGridPoint`: `m`-grid discretization, checkerboard approximation, and exact vertex interpolation.
- `ProbabilityTheory.Copula.abs_checkerboardApprox_sub_le`, `ProbabilityTheory.Copula.tendstoUniformly_checkerboardApprox`: quantitative `2 / m` error bound and uniform convergence on `unitInterval × unitInterval`.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*; [Li, Mikusiński & Taylor 1998](https://doi.org/10.1006/jmaa.1998.6056), *Strong Approximation of Copulas*; [Li, Mikusiński, Sherwood & Taylor 1997](https://doi.org/10.1007/978-94-011-5532-8_13), *On Approximation of Copulas*


### Darsow–Nguyen–Olsen Fold Product and Copula-Based Markov Chains

`PaperLib.Probability.Copula.Darsow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/Darsow.lean) · 28 public theorems · 5 definitions · 1,186 lines

This module develops the Darsow–Nguyen–Olsen fold product (`*`-product) of bivariate copulas, the canonical copula transition Markov kernel `Copula.markovKernel`, and the Markov-chain Chapman–Kolmogorov correspondence equating the two-time lag-$n$ joint distribution of a stationary copula-based Markov chain to the $n$-fold copula iterate `Copula.foldPow C n`.

**Main declarations**

- `ProbabilityTheory.IsCopulaKernel.ae_eq`, `ProbabilityTheory.IsCopulaKernel.ae_eq_condCdf`, `ProbabilityTheory.IsCopulaKernel.mix`, `ProbabilityTheory.Copula.condCdf_mix_ae`, `ProbabilityTheory.Copula.condCdf_indep_ae`, `ProbabilityTheory.Copula.condCdf_frechetUpper_ae`, `ProbabilityTheory.Copula.condCdf_frechetLower_ae`: `unitUniformMeasure`-a.e. uniqueness and explicit kernel formulas for mixtures and canonical copulas.
- `ProbabilityTheory.Copula.foldProd`, `ProbabilityTheory.Copula.foldProd_def`, `ProbabilityTheory.Copula.foldProd_congr_kernel`: the Darsow–Nguyen–Olsen fold product `(C₁ * C₂)(u, v) = ∫ t in 0..1, (C₁.swap).condCdf t u * C₂.condCdf t v` and kernel invariance.
- `ProbabilityTheory.Copula.frechetUpper_foldProd`, `ProbabilityTheory.Copula.foldProd_frechetUpper`, `ProbabilityTheory.Copula.indep_foldProd`, `ProbabilityTheory.Copula.foldProd_indep`, `ProbabilityTheory.Copula.frechetLower_foldProd_frechetLower`, `ProbabilityTheory.Copula.mix_foldProd`, `ProbabilityTheory.Copula.foldProd_mix`, `ProbabilityTheory.Copula.foldProd_assoc`: identity, absorption, involution, bilinearity over convex mixtures, and associativity of the fold product.
- `ProbabilityTheory.Copula.foldPow`, `ProbabilityTheory.Copula.foldPow_mix_indep`: $n$-fold copula iterates and Longla's independence-perturbation power formula.
- `ProbabilityTheory.Copula.markovKernel`, `ProbabilityTheory.Copula.stationary_markovKernel`, `ProbabilityTheory.Copula.markovChainLaw_pair_eq_foldPow_measure`: canonical copula Markov kernel, uniformity stationarity, and lag-$n$ joint distribution theorem.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Darsow, Nguyen & Olsen 1992](https://doi.org/10.1215/ijm/1255987328), *Copulas and Markov processes*; [Chatterjee 2020](https://doi.org/10.1080/01621459.2020.1758115), *A New Coefficient of Correlation*


### Diagonal Sections, Fredricks–Nelsen Copulas, Co-Copulas, Blomqvist's Beta, and Tail Dependence

`PaperLib.Probability.Copula.DiagonalTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/DiagonalTail.lean) · 93 public theorems · 11 definitions · 903 lines

This module develops the univariate diagonal and extremal tail theory of bivariate copulas on `unitInterval × unitInterval` (`[0, 1]²`):

1. **Copula diagonals and Fredricks–Nelsen reconstruction**: diagonal sections `C.diagSection`, the four-axiom copula diagonal predicate `IsCopulaDiagonal`, the symmetric Fredricks–Nelsen copula `Copula.fredricksNelsen δ hδ`, and the exact characterization `(∃ C : Copula, C.diagSection = δ) ↔ IsCopulaDiagonal δ`.
2. **Dual of a copula, co-copula, and Blomqvist's medial correlation**: `C.dual`, `C.coCopula`, their survival duality `C.coCopula = C.survival.dual` and non-copula witnesses, and Blomqvist's medial correlation coefficient `C.blomqvistBeta` with its concordance monotonicity, transpose and survival invariance, mixture linearity, and canonical evaluations.
3. **Lower and upper tail-dependence quotients and coefficients**: `C.lowerTailQuotient`, `C.upperTailQuotient`, `C.HasLowerTailDep`, and `C.HasUpperTailDep`, together with `[0, 1]` bounds, uniqueness, survival duality, concordance monotonicity, mixture linearity, canonical evaluations on `frechetLower`, `indep`, `frechetUpper`, `fgm`, `clayton`, and `(clayton θ hθ).survival`.

**Main declarations**

- `ProbabilityTheory.Copula.diagSection`, `ProbabilityTheory.IsCopulaDiagonal`, `ProbabilityTheory.Copula.fredricksNelsen`, `ProbabilityTheory.exists_copula_diagSection_eq_iff`: diagonal sections, copula diagonals, Fredricks–Nelsen diagonal copula, and exact characterization of copula diagonals.
- `ProbabilityTheory.Copula.dual`, `ProbabilityTheory.Copula.coCopula`, `ProbabilityTheory.Copula.coCopula_eq_dual_survival`, `ProbabilityTheory.Copula.blomqvistBeta`: dual of a copula, co-copula, survival bridge, and Blomqvist's medial correlation coefficient.
- `ProbabilityTheory.Copula.lowerTailQuotient`, `ProbabilityTheory.Copula.upperTailQuotient`, `ProbabilityTheory.Copula.HasLowerTailDep`, `ProbabilityTheory.Copula.HasUpperTailDep`, `ProbabilityTheory.Copula.hasUpperTailDep_iff_survival`, `ProbabilityTheory.Copula.exists_hasLowerTailDep_and_not`, `ProbabilityTheory.Copula.exists_hasUpperTailDep_and_not`: lower and upper tail-dependence quotients, tail-dependence predicates, survival duality, and separation witnesses.
- `ProbabilityTheory.Copula.hasLowerTailDep_clayton`, `ProbabilityTheory.Copula.hasUpperTailDep_clayton`, `ProbabilityTheory.Copula.hasLowerTailDep_survival_clayton`, `ProbabilityTheory.Copula.hasUpperTailDep_survival_clayton`, `ProbabilityTheory.claytonTailDep_mem_Ioo`: asymmetric extremal tail dependence of Clayton and survival Clayton copulas (`λ_L = 2 ^ (-1 / θ) ∈ (0, 1)`, `λ_U = 0`).

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Salvadori, Michele, Kottegoda & Rosso 2014](https://doi.org/10.1007/1-4020-4415-1), *Extremes in Nature: An Approach Using Copulas*; [Fredricks & Nelsen 1997](https://doi.org/10.1007/978-94-011-5532-8_16), *Copulas Constructed from Diagonal Sections*; [Blomqvist 1950](https://doi.org/10.1214/aoms/1177729754), *On a Measure of Dependence Between two Random Variables*; [Nelsen, Quesada-Molina, Rodríguez-Lallena & Úbeda-Flores 2007](https://doi.org/10.1016/j.insmatheco.2006.11.011), *On the construction of copulas and quasi-copulas with given diagonal sections*


### Copula Distortions, Unit-Interval Pseudo-Products, and Kendall Distribution Functions

`PaperLib.Probability.Copula.Distortion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/Distortion.lean) · 78 public theorems · 7 definitions · 1,315 lines

This module develops order-automorphism distortions on `unitInterval`, strict unit-interval pseudo-products (strict triangular norms), the Durante–Foschi–Sarkoci extremal tail-dependence distortion laws for bivariate copulas, and bivariate Kendall distribution functions with their Sklar/survival-Sklar invariance, canonical closed forms, and recovery of population Kendall's tau.

**Main declarations**

- `unitInterval.rpowOrderIso`, `unitInterval.continuous_orderIso`, `ProbabilityTheory.unitPseudoProd`, `ProbabilityTheory.unitPseudoProd_comm`, `ProbabilityTheory.unitPseudoProd_assoc`, `ProbabilityTheory.continuous_unitPseudoProd`, `ProbabilityTheory.unitPseudoProd_comp_rpowOrderIso`, `ProbabilityTheory.unitPseudoProd_refl`: power order automorphisms of `unitInterval`, automatic continuity and endpoint preservation of order automorphisms, and commutative associative jointly continuous unit-interval pseudo-products with power-rescaling invariance.
- `ProbabilityTheory.Copula.distortFun`, `ProbabilityTheory.Copula.isCopula_distortFun_iff`, `ProbabilityTheory.Copula.distort`, `ProbabilityTheory.Copula.hasLowerTailDep_of_diag_distort_rpow`, `ProbabilityTheory.Copula.hasUpperTailDep_of_diag_distort_rpow`, `ProbabilityTheory.Copula.hasLowerTailDep_zero_of_diag_distort_exp`, `ProbabilityTheory.Copula.hasLowerTailDep_distort_rpow`, `ProbabilityTheory.Copula.hasUpperTailDep_distort_rpow`, `ProbabilityTheory.Copula.hasLowerTailDep_zero_distort_exp`: multiplicative copula distortions and the Durante–Foschi–Sarkoci power-law lower/upper tail transformation and exponential lower tail annihilation theorems.
- `ProbabilityTheory.kendallFun`, `ProbabilityTheory.survivalKendallFun`, `ProbabilityTheory.Copula.kendallFun`, `ProbabilityTheory.map_prodMap_cdf_eq_measure_sklarCopula`, `ProbabilityTheory.map_prodMap_survivalFun_eq_measure_survivalCopula`, `ProbabilityTheory.kendallFun_eq_sklarCopula`, `ProbabilityTheory.survivalKendallFun_eq_survivalCopula`, `ProbabilityTheory.Copula.kendallFun_frechetUpper`, `ProbabilityTheory.Copula.kendallFun_indep`, `ProbabilityTheory.kendallTau_eq_three_sub_four_mul_integral_kendallFun`, `ProbabilityTheory.kendallTau_eq_three_sub_four_mul_integral_survivalKendallFun`: Kendall and survival Kendall distribution functions, atomless Sklar and survival-Sklar invariance, explicit evaluations for comonotonicity and independence, and integral recovery of Kendall's tau.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Klement, Mesiar & Pap 2000](https://doi.org/10.1007/978-94-015-9540-7), *Triangular Norms*; [Durante, Foschi & Sarkoci 2010](https://doi.org/10.1080/03610920903039506), *Distorted Copulas: Constructions and Tail Dependence*; [Genest & Rivest 1993](https://doi.org/10.1080/01621459.1993.10476372), *Statistical Inference Procedures for Bivariate Archimedean Copulas*; [Valdez & Xiao 2010](https://doi.org/10.1080/03461238.2010.490021), *On the distortion of a copula and its margins*; [Genest & Rivest 2001](https://doi.org/10.1016/s0167-7152(01)00047-5), *On the multivariate probability integral transformation*


### Bivariate Gaussian Copula, Copula Density, and Measure Representation

`PaperLib.Probability.Copula.Gaussian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/Gaussian.lean) · 43 public theorems · 2 definitions · 811 lines

This module develops the bivariate Gaussian copula `ProbabilityTheory.bivariateGaussianCopula` and its Lebesgue copula density `ProbabilityTheory.gaussianCopulaDensity` on `[0, 1]²` for correlation parameters `ρ ∈ (-1, 1)` on top of the canonical standard bivariate normal law `ProbabilityTheory.bivariateStdNormal` and density `ProbabilityTheory.bivariateStdGaussianPDF` from `PaperLib.Probability.Distributions.BivariateGaussian.Basic` under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.cdf_quantile_gaussianReal_zero_one`, `ProbabilityTheory.quantile_cdf_gaussianReal_zero_one`, `ProbabilityTheory.bijOn_cdf_gaussianReal_zero_one`, `ProbabilityTheory.bijOn_quantile_gaussianReal_zero_one`: two-sided bijection between `ℝ` and `(0, 1)` induced by the standard normal CDF and quantile function.
- `ProbabilityTheory.bivariateStdNormal_zero`, `ProbabilityTheory.fst_bivariateStdNormal`, `ProbabilityTheory.snd_bivariateStdNormal`, `ProbabilityTheory.isCoupling_bivariateStdNormal`: standard normal marginals, atomlessness, coupling property, and zero-correlation product factorization for `ProbabilityTheory.bivariateStdNormal`.
- `ProbabilityTheory.bivariateGaussianCopula`, `ProbabilityTheory.gaussianCopulaDensity`, `ProbabilityTheory.bivariateGaussianCopula_zero`, `ProbabilityTheory.gaussianCopulaDensity_zero`: bivariate Gaussian copula via Sklar extraction on `bivariateStdNormal`, guarded copula density on `(0, 1)²`, symmetry, and specialization to `Copula.indep` and unit density at `ρ = 0`.
- `ProbabilityTheory.mul_gaussianCopulaDensity_cdf`, `ProbabilityTheory.integral_gaussianCopulaDensity_right`, `ProbabilityTheory.integral_gaussianCopulaDensity_left`, `ProbabilityTheory.measure_bivariateGaussianCopula`: Sklar density factorization, unit conditional marginal integrals over `[0, 1]`, and canonical copula measure representation via `withDensity`.
- `ProbabilityTheory.gaussianCopulaDensity_one_half`, `ProbabilityTheory.bivariateGaussianCopula_eq_iff`, `ProbabilityTheory.bivariateGaussianCopula_eq_indep_iff`, `ProbabilityTheory.bivariateGaussianCopula_ne_indep`: median copula density evaluation, full parameter identifiability, and distinctness from `Copula.indep` for nonzero correlation.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Hofert, Kojadinovic, Mächler & Yan 2018](https://doi.org/10.1007/978-3-319-89635-9), *Elements of Copula Modeling with R*; [Joe 1993](https://doi.org/10.1006/jmva.1993.1061), *Parametric Families of Multivariate Distributions with Given Margins*; [Fermanian, Radulovic & Wegkamp 2004](https://doi.org/10.3150/bj/1099579158), *Weak convergence of empirical copula processes*; [Rüschendorf 2009](https://doi.org/10.1016/j.jspi.2009.05.030), *On the distributional transform, Sklar's theorem, and the empirical copula process*


### General Sklar's Theorem, Grid Volume Additivity, and Ordinal Sums

`PaperLib.Probability.Copula.GeneralSklar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/GeneralSklar.lean) · 47 public theorems · 9 definitions · 1,031 lines

This module develops general bivariate Sklar representation theory for arbitrary (possibly atomic or mixed) marginal laws on `ℝ`, together with symmetric copula calculus, rectangular boundary and 2D grid partition additivity for `Copula.rectVol`, binary ordinal-sum copulas `Copula.ordinalSumTwo`, and non-degenerate discrete Sklar non-uniqueness with distinct extremal tail-dependence coefficients:

1. **Symmetric copulas, rectangle boundary identities, and 2D grid volume additivity**: `Copula.IsSymmetric`, transpose characterization `C.swap = C`, invariance under survival duality and convex mixtures, non-symmetric separation witness `exists_not_isSymmetric_copula`, boundary evaluations of `Copula.rectVol`, and finite 2D grid telescoping `Copula.sum_rectVol_grid`.
2. **Real-line distributional transform and general Sklar's existence theorem**: Rüschendorf's real-line distributional transform `realDistributionalTransform μ x θ = μ.real (Set.Iio x) + θ * μ.real {x}`, joint measurability, `[0, 1]` and CDF bounds, uniform law on `μ.prod unitUniformMeasure`, plateau-null sublevel equivalence, the randomized grade copula `generalSklarCopula π` proving `exists_isSklarCopula` for every bivariate probability measure `π`, uniqueness on `closure (Set.range (cdfUnit π.fst)) ×ˢ closure (Set.range (cdfUnit π.snd))`, and collapse to `sklarCopula π` for atomless marginals.
3. **Binary ordinal-sum copulas and discrete Sklar non-uniqueness**: `Copula.ordinalSumTwo a C₁ C₂`, symmetry preservation, upper tail-dependence transfer `Copula.hasUpperTailDep_ordinalSumTwo` for `(a : ℝ) < 1`, and the fair Bernoulli(`1 / 2`) diagonal coupling `bernoulliDiagCoupling` admitting two symmetric Sklar copulas with upper tail-dependence coefficients `1` and `0`.

**Main declarations**

- `ProbabilityTheory.Copula.IsSymmetric`, `ProbabilityTheory.exists_not_isSymmetric_copula`, `ProbabilityTheory.Copula.rectVol_zero_left_zero_right`, `ProbabilityTheory.Copula.rectVol_one_right_one_left_eq_survival`, `ProbabilityTheory.Copula.sum_rectVol_grid`: symmetric copulas, boundary rectangle identities, and 2D grid partition additivity.
- `ProbabilityTheory.realDistributionalTransform`, `ProbabilityTheory.measurable_realDistributionalTransform`, `ProbabilityTheory.measureReal_realDistributionalTransform_le`, `ProbabilityTheory.realDistributionalTransform_le_cdf_ae_eq`: real-line distributional transform, joint measurability, uniformity, and plateau-null sublevel equivalence.
- `ProbabilityTheory.IsSklarCopula`, `ProbabilityTheory.generalSklarCopula`, `ProbabilityTheory.isSklarCopula_generalSklarCopula`, `ProbabilityTheory.exists_isSklarCopula`, `ProbabilityTheory.IsSklarCopula.eq_of_mem_closure_range`, `ProbabilityTheory.isSklarCopula_iff_eq_sklarCopula`, `ProbabilityTheory.generalSklarCopula_eq_sklarCopula`: general Sklar representation, closure-range uniqueness, and atomless collapse.
- `ProbabilityTheory.Copula.ordinalSumTwo`, `ProbabilityTheory.Copula.hasUpperTailDep_ordinalSumTwo`, `ProbabilityTheory.bernoulliDiagCoupling`, `ProbabilityTheory.bernoulliDiagCoupling_nonunique_sklar`, `ProbabilityTheory.exists_nonunique_isSklarCopula_bernoulli`: binary ordinal sums, upper tail-dependence transfer, and discrete Sklar non-uniqueness witness.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Klement, Mesiar & Pap 2000](https://doi.org/10.1007/978-94-015-9540-7), *Triangular Norms*; [Rüschendorf 2009](https://doi.org/10.1016/j.jspi.2009.05.030), *On the distributional transform, Sklar's theorem, and the empirical copula process*; [Genest & Nešlehová 2007](https://doi.org/10.1017/s0515036100014963), *A Primer on Copulas for Count Data*


### Symmetric Logistic Extremal (Gumbel–Hougaard) Copulas

`PaperLib.Probability.Copula.LogisticExtremal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/LogisticExtremal.lean) · 39 public theorems · 3 definitions · 665 lines

This module constructs the symmetric logistic bivariate extreme-value copula family (Gumbel–Hougaard copulas) `Copula.symmLogistic γ hγ` for `γ ∈ (0, 1)` via the strict Laplace-type generator `gumbelLaplaceGen γ s = exp(-s ^ γ)` and the logistic Pickands tail-dependence functional `logisticPickands γ x y = (x ^ (-1 / γ) + y ^ (-1 / γ)) ^ γ`.

**Main declarations**

- `ProbabilityTheory.logisticPickands`, `ProbabilityTheory.logisticPickands_pos`, `ProbabilityTheory.logisticPickands_mul`, `ProbabilityTheory.logisticPickands_comm`, `ProbabilityTheory.max_inv_le_logisticPickands`, `ProbabilityTheory.logisticPickands_le_add_inv`: the logistic Pickands exponent functional, positivity, homogeneity of order `-1`, symmetry, and sharp Fréchet–independence bounds.
- `ProbabilityTheory.gumbelLaplaceGen`, `ProbabilityTheory.isStrictLaplaceGenerator_gumbelLaplaceGen`, `ProbabilityTheory.isStrictLaplaceGenerator_gumbelLaplaceGen_iff`, `ProbabilityTheory.not_isStrictLaplaceGenerator_gumbelLaplaceGen_of_one_lt`, `ProbabilityTheory.strictLaplaceInv_gumbelLaplaceGen`: the Gumbel–Hougaard Laplace-type generator, sharp characterization on `(0, 1]`, convexity counterexample for `γ > 1`, and closed-form inverse `(-log u) ^ (1 / γ)` on `(0, 1]`.
- `ProbabilityTheory.Copula.symmLogistic`, `ProbabilityTheory.Copula.symmLogistic_apply_of_pos`, `ProbabilityTheory.Copula.symmLogistic_frechet`, `ProbabilityTheory.Copula.swap_symmLogistic`, `ProbabilityTheory.Copula.symmLogistic_maxStable`, `ProbabilityTheory.Copula.symmLogistic_diagSection`, `ProbabilityTheory.Copula.indep_lt_symmLogistic`, `ProbabilityTheory.Copula.symmLogistic_lt_frechetUpper`, `ProbabilityTheory.Copula.symmLogistic_strictAnti`, `ProbabilityTheory.Copula.tendsto_symmLogistic_nhdsLT_one`, `ProbabilityTheory.Copula.tendsto_symmLogistic_nhdsGT_zero`: bundled Gumbel–Hougaard copula family, interior and unit-Fréchet representations, symmetry, max-stability, diagonal section `u ^ (2 ^ γ)`, strict concordance ordering, and boundary limits toward `indep` and `frechetUpper`.
- `ProbabilityTheory.symmLogistic_tailDep_mem_Ioo`, `ProbabilityTheory.Copula.hasUpperTailDep_symmLogistic`, `ProbabilityTheory.Copula.hasLowerTailDep_symmLogistic`, `ProbabilityTheory.Copula.hasLowerTailDep_survival_symmLogistic`, `ProbabilityTheory.Copula.hasUpperTailDep_survival_symmLogistic`, `ProbabilityTheory.exists_symmLogistic_hasUpperTailDep`, `ProbabilityTheory.exists_symmLogistic_hasUpperTailDep_eq`: upper tail dependence `2 - 2 ^ γ ∈ (0, 1)` and lower tail independence `0`, survival duality, realization of all `(0, 1)` upper tail-dependence coefficients, and parameter-sharpness witnesses.

**Sources**: [Resnick 1987](https://doi.org/10.1007/978-0-387-75953-1), *Extreme Values, Regular Variation and Point Processes*; [Salvadori, Michele, Kottegoda & Rosso 2014](https://doi.org/10.1007/1-4020-4415-1), *Extremes in Nature: An Approach Using Copulas*; [Gumbel 1960](https://doi.org/10.1080/01621459.1960.10483368), *Bivariate Exponential Distributions*; [Tawn 1988](https://doi.org/10.1093/biomet/75.3.397), *Bivariate Extreme Value Theory: Models and Estimation*; [Gudendorf & Segers 2010](https://doi.org/10.1007/978-3-642-12465-5_6), *Extreme-Value Copulas*; [Sibuya 1960](https://doi.org/10.1007/bf01682329), *Bivariate extreme statistics, I*


### Markov Product of Bivariate Copulas and the $\Psi$ Transformation

`PaperLib.Probability.Copula.MarkovProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/MarkovProduct.lean) · 23 public theorems · 2 definitions · 648 lines

This module develops the Darsow–Nguyen–Olsen **Markov product** (star product) `C.markovProd D` of two bivariate copulas `C` and `D`, together with Fuglede's symmetric dependence transformation `C.psi := C.swap.markovProd C`, and establishes its bridge to Spearman's footrule and Chatterjee's regression dependence coefficient:

1. **Copula Partial Integrability and Order**: interval integrability of horizontal partial derivatives `C.firstPartial` and their pointwise products, boundary evaluations at `v = 0` and `v = 1`, and almost-everywhere monotonicity `C.firstPartial u v₁ ≤ C.firstPartial u v₂` for `v₁ ≤ v₂` from two-increasingness.
2. **Markov Product (`C * D`)**: the copula `(C.markovProd D)(u, v) = ∫₀¹ ∂₂ C(u, t) ∂₁ D(t, v) dt` (Darsow–Nguyen–Olsen 1992, Theorem 2.1), transpose covariance `(C.markovProd D).swap = D.swap.markovProd C.swap`, identity laws for `Copula.frechetUpper`, zero laws for `Copula.indep`, and closed-form actions of `Copula.frechetLower`.
3. **Transformation `Ψ(C) = C^⊤ * C` and Spearman's Footrule**: symmetry of `C.psi`, closed-form evaluations on `indep`, `frechetUpper`, `frechetLower`, and `fgm`, Fuglede's diagonal dominance inequality `u² ≤ C.psi.diagSection u` (Fuglede 2024, Corollary 1), Spearman's footrule `C.spearmanFootrule = 6 ∫₀¹ C(u, u) du - 2`, and the identity `C.detteSiburgStoimenov = C.psi.spearmanFootrule`.

**Main declarations**

- `ProbabilityTheory.Copula.intervalIntegrable_firstPartial`, `ProbabilityTheory.Copula.intervalIntegrable_firstPartial_mul`, `ProbabilityTheory.Copula.firstPartial_zero_right`, `ProbabilityTheory.Copula.firstPartial_one_right_of_mem_Ioo`, `ProbabilityTheory.Copula.firstPartial_le_firstPartial_of_le`: interval integrability, boundary values, and a.e. monotonicity of horizontal copula partials.
- `ProbabilityTheory.Copula.markovProd`, `ProbabilityTheory.Copula.markovProd_apply`, `ProbabilityTheory.Copula.swap_markovProd`: the Markov product copula and transpose law.
- `ProbabilityTheory.Copula.markovProd_indep_left`, `ProbabilityTheory.Copula.markovProd_indep_right`, `ProbabilityTheory.Copula.markovProd_frechetUpper_left`, `ProbabilityTheory.Copula.markovProd_frechetUpper_right`, `ProbabilityTheory.Copula.markovProd_frechetLower_left`, `ProbabilityTheory.Copula.markovProd_frechetLower_right`: action of `indep`, `frechetUpper`, and `frechetLower` under the Markov product.
- `ProbabilityTheory.Copula.psi`, `ProbabilityTheory.Copula.psi_def`, `ProbabilityTheory.Copula.psi_apply`, `ProbabilityTheory.Copula.isSymmetric_psi`, `ProbabilityTheory.Copula.psi_indep`, `ProbabilityTheory.Copula.psi_frechetUpper`, `ProbabilityTheory.Copula.psi_frechetLower`, `ProbabilityTheory.Copula.psi_fgm`, `ProbabilityTheory.Copula.sq_le_diagSection_psi`, `ProbabilityTheory.Copula.exists_psi_ne_indep_ne_frechetUpper`: the `Ψ` transformation and diagonal dominance.
- `ProbabilityTheory.Copula.detteSiburgStoimenov_eq_spearmanFootrule_psi`: identity between Chatterjee/Dette–Siburg–Stoimenov dependence and Spearman's footrule via `Ψ`.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*; [Darsow, Nguyen & Olsen 1992](https://doi.org/10.1215/ijm/1255987328), *Copulas and Markov processes*; [Chatterjee 2020](https://doi.org/10.1080/01621459.2020.1758115), *A New Coefficient of Correlation*


### Bivariate Copula Measures, Conditional CDF Kernels, and Distributional Transforms

`PaperLib.Probability.Copula.Measure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/Measure.lean) · 82 public theorems · 9 definitions · 1,316 lines

Flags: 1 formalization caveat

This module constructs the canonical bivariate Borel probability measure `Copula.measure` associated with any bivariate copula `C : ProbabilityTheory.Copula` on `ℝ × ℝ`, together with the unit uniform law `unitUniformMeasure`, unit-interval distribution functions `IsUnitCdf`, their left limits `unitCdfLeft` and generalized inverses `unitQuantile`, regular conditional CDF kernels `IsCopulaKernel` (canonically realized by `Copula.condCdf`), and Rüschendorf's randomized distributional transform `distributionalTransform`.

**Main declarations**

- `ProbabilityTheory.unitUniformMeasure`: Lebesgue measure restricted to `[0, 1]`, with probability and atomless instances, CDF evaluation, and interval integral bridge.
- `ProbabilityTheory.IsUnitCdf`, `ProbabilityTheory.unitCdfLeft`, `ProbabilityTheory.unitQuantile`: unit-interval CDFs, rational-supremum left limits, generalized inverses with Galois connections, and joint measurability for parameterized kernels.
- `ProbabilityTheory.IsCopulaKernel`, `ProbabilityTheory.Copula.condCdf`, `ProbabilityTheory.Copula.isCopulaKernel_condCdf`, `ProbabilityTheory.Copula.condQuantile`, `ProbabilityTheory.jointCdf_map_condQuantile_of_isCopulaKernel`: regular conditional CDF kernels, canonical right-continuous derivative realization, and conditional-quantile construction.
- `ProbabilityTheory.Copula.measure`, `ProbabilityTheory.Copula.jointCdf_measure`, `ProbabilityTheory.Copula.isCoupling_measure`, `ProbabilityTheory.Copula.sklarCopula_measure`, `ProbabilityTheory.Copula.measure_injective`, `ProbabilityTheory.Copula.eq_measure_iff_jointCdf`, `ProbabilityTheory.Copula.measure_indep`, `ProbabilityTheory.Copula.measure_frechetUpper`, `ProbabilityTheory.Copula.measure_frechetLower`: canonical bivariate copula measure and exact identifications for `indep`, `frechetUpper`, and `frechetLower`.
- `ProbabilityTheory.distributionalTransform`, `ProbabilityTheory.distributionalTransform_measureReal_le`, `ProbabilityTheory.map_distributionalTransform_eq_unitUniformMeasure`, `ProbabilityTheory.jointCdf_map_distributionalTransform`, `ProbabilityTheory.ae_unitQuantile_distributionalTransform_eq`: Rüschendorf's randomized distributional transform, uniformity, comonotone joint CDF, and almost-sure quantile recovery.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Rüschendorf 2009](https://doi.org/10.1016/j.jspi.2009.05.030), *On the distributional transform, Sklar's theorem, and the empirical copula process*; [Rüschendorf 1981](https://doi.org/10.1080/02331888108801593), *Stochastically ordered distributions and monotonicity of the oc-function of sequential probability ratio tests*; [Deheuvels 1979](https://doi.org/10.3406/barb.1979.58521), *La fonction de dépendance empirique et ses propriétés. Un test non paramétrique d'indépendance*


### Hyperrectangle Volumes, Multivariate Copulas, and Canonical Bounds

`PaperLib.Probability.Copula.Multivariate.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/Multivariate/Basic.lean) · 31 public theorems · 10 definitions · 430 lines

This module defines axis-aligned hyperrectangle vertices `boxVertex`, alternating inclusion–exclusion hyperrectangle `C`-volumes `hyperrectVol`, the multivariate `d`-copula predicate `IsMultivariateCopula`, the bundled structure `MultivariateCopula d` with its concordance `PartialOrder`, convex mixtures `MultivariateCopula.mix`, the canonical independence and comonotonicity `d`-copulas (`indep`, `frechetUpper`), nontriviality witnesses, and the multivariate Fréchet–Hoeffding lower-bound function `frechetLowerFun`.

**Main declarations**

- `ProbabilityTheory.boxVertex`, `ProbabilityTheory.hyperrectVol`, `ProbabilityTheory.hyperrectVol_measureReal_sublevel`: hyperrectangle vertices, alternating hyperrectangle `C`-volume, and joint-CDF measure-volume identity.
- `ProbabilityTheory.IsMultivariateCopula`, `ProbabilityTheory.isMultivariateCopula_iff`, `ProbabilityTheory.MultivariateCopula`, `ProbabilityTheory.MultivariateCopula.instPartialOrder`, `ProbabilityTheory.MultivariateCopula.mix`: multivariate `d`-copula predicate, bundled structure, concordance order, and convex mixtures.
- `ProbabilityTheory.MultivariateCopula.indep`, `ProbabilityTheory.MultivariateCopula.frechetUpper`, `ProbabilityTheory.frechetLowerFun`, `ProbabilityTheory.exists_isMultivariateCopula`, `ProbabilityTheory.exists_not_isMultivariateCopula`, `ProbabilityTheory.MultivariateCopula.exists_ne_of_two_le`, `ProbabilityTheory.MultivariateCopula.instNontrivial`, `ProbabilityTheory.MultivariateCopula.instNontrivialAddTwo`: canonical `d`-copulas, lower-bound function `W_d`, and non-vacuity/non-tautology witnesses.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Hofert, Kojadinovic, Mächler & Yan 2018](https://doi.org/10.1007/978-3-319-89635-9), *Elements of Copula Modeling with R*; [Schweizer & Sklar 1974](https://doi.org/10.4064/sm-52-1-43-52), *Operations on distribution functions not derivable from operations on random variables*; [Joe 1993](https://doi.org/10.1006/jmva.1993.1061), *Parametric Families of Multivariate Distributions with Given Margins*; [Nelsen, Quesada-Molina, Rodríguez-Lallena & Úbeda-Flores 2003](https://doi.org/10.1016/j.jmva.2003.09.002), *Best-possible bounds on sets of bivariate distribution functions*


### Multivariate Bernstein–Kantorovich Copula Sieve and Uniform Density Approximation

`PaperLib.Probability.Copula.Multivariate.BernsteinKantorovich` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/Multivariate/BernsteinKantorovich.lean) · 35 public theorems · 6 definitions · 1,173 lines

This module formalizes the multivariate Bernstein–Kantorovich copula density sieve under standard Lean axioms: the constrained weight simplex `ProbabilityTheory.IsBernsteinCopulaWeights`, the smooth Bernstein–Beta mixture density `ProbabilityTheory.bernsteinKantorovichPDF` and its bundled `MultivariateCopulaDensity d` constructor `ProbabilityTheory.bernsteinKantorovichCopulaDensity`, canonical specializations recovering the independence and bivariate Farlie–Gumbel–Morgenstern (FGM) copula densities, hyperrectangle grid cell weights `ProbabilityTheory.copulaGridHyperrectWeights` from any `d`-copula (`d ≥ 1`), the tensor-product Bernstein operator `ProbabilityTheory.bernsteinKantorovichApprox`, and uniform convergence on `[0, 1]ᵈ` for both the tensor-product Bernstein approximation and the Bernstein–Kantorovich copula density sieve of any continuous copula density.

**Main declarations**

- `ProbabilityTheory.IsBernsteinCopulaWeights`, `ProbabilityTheory.isBernsteinCopulaWeights_indep`, `ProbabilityTheory.IsBernsteinCopulaWeights.mix`: Bernstein–Kantorovich weight simplex with uniform `(d - 1)`-dimensional marginal slice constraints, independence weights, and convexity.
- `ProbabilityTheory.bernsteinKantorovichPDF`, `ProbabilityTheory.bernsteinKantorovichCopulaDensity`, `ProbabilityTheory.isMultivariateCopulaDensity_bernsteinKantorovichPDF`, `ProbabilityTheory.bernsteinKantorovichCopulaDensity_indep`, `ProbabilityTheory.bernsteinKantorovichCopulaDensity_two_eq_fgm`: Bernstein–Kantorovich copula density, `C^∞` smoothness, `[0, Jᵈ]` and interior positivity bounds, copula density verification, and exact realizations of independence and bivariate FGM densities.
- `ProbabilityTheory.copulaGridHyperrectWeights`, `ProbabilityTheory.isBernsteinCopulaWeights_copulaGridHyperrectWeights`: hyperrectangle cell weights extracted from a `MultivariateCopula d` (`d ≥ 1`) and verification of the Bernstein copula weight constraints via `C.measure`.
- `ProbabilityTheory.bernsteinKantorovichApprox`, `ProbabilityTheory.tendstoUniformlyOn_bernsteinKantorovichApprox`, `ProbabilityTheory.tendstoUniformlyOn_bernsteinKantorovichPDF`: multivariate tensor-product Bernstein approximation and uniform convergence of the Bernstein–Kantorovich density sieve on `copulaUnitCube (Fin d)` (`d ≥ 1`) for continuous copula densities.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Hofert, Kojadinovic, Mächler & Yan 2018](https://doi.org/10.1007/978-3-319-89635-9), *Elements of Copula Modeling with R*; [Sancetta & Satchell 2004](https://doi.org/10.1017/s026646660420305x), *The Bernstein Copula and Its Applications to Modeling and Approximations of Multivariate Distributions*; [Segers, Sibuya & Tsukahara 2016](https://doi.org/10.1016/j.jmva.2016.11.010), *The empirical beta copula*; [Janssen, Swanepoel & Veraverbeke 2011](https://doi.org/10.1016/j.jspi.2011.11.020), *Large sample behavior of the Bernstein copula estimator*


### Multivariate Copula Calculus, Marginals, Permutations, Bivariate Bridge, and Bounds

`PaperLib.Probability.Copula.Multivariate.Calculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/Multivariate/Calculus.lean) · 31 public theorems · 5 definitions · 582 lines

This module develops structural calculus and regularity properties for multivariate `d`-copulas: degenerate hyperrectangle vanishing, permutation equivariance of `hyperrectVol`, lower-dimensional marginal slices `marginalLast`, coordinate permutation order automorphisms `reindex`, the exact order isomorphism `MultivariateCopula 2 ≃o Copula`, coordinatewise monotonicity, `[0, 1]` range, `ℓ¹` `1`-Lipschitz continuity, joint continuity, and the universal multivariate Fréchet–Hoeffding upper and lower inequalities together with `OrderTop (MultivariateCopula d)`.

**Main declarations**

- `ProbabilityTheory.hyperrectVol_eq_zero_of_eq`, `ProbabilityTheory.hyperrectVol_reindex`, `ProbabilityTheory.hyperrectVol_two_eq`, `ProbabilityTheory.isMultivariateCopula_two_iff`: degenerate-box vanishing, permutation equivariance, and planar reduction.
- `ProbabilityTheory.MultivariateCopula.hyperrectVol_snoc_zero_one`, `ProbabilityTheory.MultivariateCopula.marginalLast`, `ProbabilityTheory.MultivariateCopula.perm`, `ProbabilityTheory.MultivariateCopula.reindex`, `ProbabilityTheory.MultivariateCopula.equivBivariate`: unit-face marginal reduction, marginal slices, coordinate permutation automorphisms, and bivariate order isomorphism.
- `ProbabilityTheory.MultivariateCopula.mono_update`, `ProbabilityTheory.MultivariateCopula.mono`, `ProbabilityTheory.MultivariateCopula.mem_Icc`, `ProbabilityTheory.MultivariateCopula.sub_update_le`, `ProbabilityTheory.MultivariateCopula.abs_sub_le`, `ProbabilityTheory.MultivariateCopula.continuous`: monotonicity, range, `ℓ¹` `1`-Lipschitz bound, and joint continuity.
- `ProbabilityTheory.MultivariateCopula.le_frechetUpper`, `ProbabilityTheory.MultivariateCopula.frechetLowerFun_le`, `ProbabilityTheory.MultivariateCopula.instOrderTop`, `ProbabilityTheory.MultivariateCopula.top_eq_frechetUpper`: universal multivariate Fréchet–Hoeffding bounds and top element.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*; [Schweizer & Sklar 1974](https://doi.org/10.4064/sm-52-1-43-52), *Operations on distribution functions not derivable from operations on random variables*; [Joe 1993](https://doi.org/10.1006/jmva.1993.1061), *Parametric Families of Multivariate Distributions with Given Margins*; [Nelsen, Quesada-Molina, Rodríguez-Lallena & Úbeda-Flores 2003](https://doi.org/10.1016/j.jmva.2003.09.002), *Best-possible bounds on sets of bivariate distribution functions*


### Multivariate Copula Densities and Sklar's Density Factorization Theorem

`PaperLib.Probability.Copula.Multivariate.Density` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/Multivariate/Density.lean) · 66 public theorems · 19 definitions · 1,426 lines

This module develops multivariate copula densities on `[0, 1]ᵈ` (`Fin d → ℝ`), the induced absolutely continuous copula probability measure and bundled `MultivariateCopula d`, Fubini product factorization on `unitCubeMeasure`, canonical examples (`indep` and the multivariate Farlie–Gumbel–Morgenstern density `fgm`), non-tautology and unboundedness witnesses, and Sklar's density factorization theorem for multivariate distributions with absolutely continuous marginals.

**Main declarations**

- `ProbabilityTheory.copulaUnitCube`, `ProbabilityTheory.copulaOpenCube`, `ProbabilityTheory.splitInsert`: unit hypercube `[0, 1]^ι`, open unit hypercube `(0, 1)^ι`, and single-coordinate insertion into complement coordinates `{j : ι // j ≠ ℓ} → α`.
- `ProbabilityTheory.map_cdf_eq_unitUniformMeasure`: for every atomless real probability measure `ν`, pushing `ν` forward along `cdf ν` produces `unitUniformMeasure`.
- `ProbabilityTheory.integral_prod_unitCubeMeasure`, `ProbabilityTheory.setIntegral_univ_pi_prod_unitCubeMeasure`: Fubini product factorization on `unitCubeMeasure`.
- `ProbabilityTheory.IsMultivariateCopulaDensity`, `ProbabilityTheory.MultivariateCopulaDensity`, `ProbabilityTheory.MultivariateCopulaDensity.indep`, `ProbabilityTheory.MultivariateCopulaDensity.fgm`, `ProbabilityTheory.MultivariateCopulaDensity.copula_fgm`, `ProbabilityTheory.ae_eq_one_of_isMultivariateCopulaDensity_of_ae_le_one`, `ProbabilityTheory.exists_not_isMultivariateCopulaDensity`, `ProbabilityTheory.exists_copulaDensity_gt_one`: copula density predicate, bundled structure, independence and FGM copula densities, `[0, 1]` collapse lemma, and sharpness/non-tautology witnesses.
- `ProbabilityTheory.IsMultivariateCopulaDensity.measure`, `ProbabilityTheory.IsMultivariateCopulaDensity.copula`: canonical Borel probability measure and induced `MultivariateCopula d` from any multivariate copula density.
- `ProbabilityTheory.sklarJointPDF`, `ProbabilityTheory.sklarJointMeasure`, `ProbabilityTheory.sklar_density_factorization`, `ProbabilityTheory.log_sklarJointPDF_eq`: Sklar joint probability density, induced measure with prescribed marginals and Sklar copula, and additive log-density factorization.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Farlie 1960](https://doi.org/10.1093/biomet/47.3-4.307), *The Performance of Some Correlation Coefficients for a General Bivariate Distribution*; [Johnson & Kotz 1975](https://doi.org/10.1080/03610927508827258), *On some generalized Farlie-Gumbel-Morgenstern distributions*; [Fermanian, Radulovic & Wegkamp 2004](https://doi.org/10.3150/bj/1099579158), *Weak convergence of empirical copula processes*


### McNeil–Nešlehová Dimension Threshold and Pointwise Sharpness of `W_d`

`PaperLib.Probability.Copula.Multivariate.FrechetLower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/Multivariate/FrechetLower.lean) · 11 public theorems · 2 definitions · 343 lines

Flags: 1 formalization caveat

This module proves the McNeil–Nešlehová theorem characterizing when the multivariate Fréchet–Hoeffding lower bound `W_d` is a `d`-copula (`IsMultivariateCopula d (frechetLowerFun d) ↔ d ≤ 2`) via the exact `1 - d / 2` half-hypercube volume formula on `[1 / 2, 1]ᵈ`, constructs the modular circular-shift `d`-copula `MultivariateCopula.modularShift` attaining `W_d(u★)` at any prescribed anchor point `u★`, identifies the exact pointwise envelopes of `MultivariateCopula d`, and deduces the non-existence of a concordance-least `d`-copula for every `d ≥ 3`.

**Main declarations**

- `ProbabilityTheory.hyperrectVol_frechetLowerFun_half_one`, `ProbabilityTheory.hyperrectVol_frechetLowerFun_half_one_neg`, `ProbabilityTheory.isMultivariateCopula_frechetLowerFun_iff`: exact `1 - d / 2` half-hypercube volume and the McNeil–Nešlehová dimension threshold (`d ≤ 2`).
- `ProbabilityTheory.MultivariateCopula.shiftPrefix`, `ProbabilityTheory.MultivariateCopula.modularShift`, `ProbabilityTheory.MultivariateCopula.modularShift_self`, `ProbabilityTheory.MultivariateCopula.exists_eq_frechetLowerFun`: modular circular-shift `d`-copula attaining `W_d(u★)` at any prescribed anchor point `u★`.
- `ProbabilityTheory.MultivariateCopula.sInf_apply_eq_frechetLowerFun`, `ProbabilityTheory.MultivariateCopula.sSup_apply_eq_frechetUpper`, `ProbabilityTheory.MultivariateCopula.not_exists_least_of_three_le`: exact pointwise envelopes and non-existence of a concordance-least `d`-copula for `d ≥ 3`.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Rachev & Rüschendorf 1998](https://doi.org/10.1007/b98893), *Mass Transportation Problems*; [McNeil & Nešlehová 2009](https://doi.org/10.1214/07-aos556), *Multivariate Archimedean copulas, d-monotone functions and ℓ1-norm symmetric distributions*; [Nelsen, Quesada-Molina, Rodríguez-Lallena & Úbeda-Flores 2003](https://doi.org/10.1016/j.jmva.2003.09.002), *Best-possible bounds on sets of bivariate distribution functions*


### Multivariate Gaussian Mixture Copulas

`PaperLib.Probability.Copula.Multivariate.GaussianMixture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/Multivariate/GaussianMixture.lean) · 22 public theorems · 4 definitions · 742 lines

Constructs and characterizes the **multivariate Gaussian mixture copula** associated with a finite mixture `∑ k, pₖ • N(mₖ, Sₖ)` on `EuclideanSpace ℝ (Fin d)` whose positive-weight components have positive semidefinite covariances with positive diagonal variances.

**Main declarations**

- `ProbabilityTheory.multivariateGaussianMixturePi`, marginal laws, atomlessness, continuous strictly increasing CDFs, and full support `ℝ`.
- `ProbabilityTheory.gaussianMixtureCopula`, `EReal`/interior CDF formulas, Sklar factorization, quantile data-generating transform, Sklar identification, and `d = 2` witnesses.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Hofert, Kojadinovic, Mächler & Yan 2018](https://doi.org/10.1007/978-3-319-89635-9), *Elements of Copula Modeling with R*; [Joe 1993](https://doi.org/10.1006/jmva.1993.1061), *Parametric Families of Multivariate Distributions with Given Margins*; [Rüschendorf 2009](https://doi.org/10.1016/j.jspi.2009.05.030), *On the distributional transform, Sklar's theorem, and the empirical copula process*; [Fermanian, Radulovic & Wegkamp 2004](https://doi.org/10.3150/bj/1099579158), *Weak convergence of empirical copula processes*


### Multivariate Copula Measures, Marginals, and Sklar's Theorem

`PaperLib.Probability.Copula.Multivariate.Measure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/Multivariate/Measure.lean) · 30 public theorems · 11 definitions · 1,336 lines

This module constructs the canonical Borel probability measure `MultivariateCopula.measure` on `Fin d → ℝ` associated with any multivariate `d`-copula `C : MultivariateCopula d` for `d ≥ 1` (`[NeZero d]`), establishes its uniform atomless marginals, strict and weak sublevel identities, uniqueness, canonical evaluations (`indep` and `frechetUpper`), and proves the multivariate Sklar representation and uniqueness theorem for Borel probability measures on `Fin d → ℝ` with atomless one-dimensional marginals.

**Main declarations**

- `ProbabilityTheory.hyperrectVol_zero_left`: grounded hyperrectangle `C`-volume from the origin.
- `ProbabilityTheory.MultivariateCopula.unitProbMeasure`, `ProbabilityTheory.MultivariateCopula.unitProbMeasure_measureReal_forall_le`, `ProbabilityTheory.MultivariateCopula.unitProbMeasure_measureReal_forall_lt`: weak cluster limit probability measure on `Fin d → unitInterval` obtained by Prokhorov compactness of discrete grid measures, together with its weak and strict sublevel CDF evaluations.
- `ProbabilityTheory.MultivariateCopula.measure`, `ProbabilityTheory.MultivariateCopula.measure_def`, `ProbabilityTheory.MultivariateCopula.instIsProbabilityMeasureMeasure`, `ProbabilityTheory.MultivariateCopula.measureReal_Iic`, `ProbabilityTheory.MultivariateCopula.measureReal_forall_le`, `ProbabilityTheory.MultivariateCopula.measureReal_forall_lt`: canonical Borel probability measure on `Fin d → ℝ` and its sublevel identities.
- `ProbabilityTheory.isPiSystem_Iic_pi`, `ProbabilityTheory.generateFrom_Iic_pi`, `ProbabilityTheory.eq_of_forall_measureReal_Iic_eq`, `ProbabilityTheory.MultivariateCopula.eq_measure_iff_forall_Iic`, `ProbabilityTheory.MultivariateCopula.measure_injective`: `π`-system generation and uniqueness on `Fin d → ℝ`.
- `ProbabilityTheory.MultivariateCopula.ae_mem_Icc_measure`, `ProbabilityTheory.MultivariateCopula.map_eval_measure`, `ProbabilityTheory.MultivariateCopula.instNullSingletonClassMapEval`, `ProbabilityTheory.MultivariateCopula.measure_eval_eq_zero`, `ProbabilityTheory.MultivariateCopula.ae_mem_Ioo_measure`, `ProbabilityTheory.MultivariateCopula.measureReal_sublevel_le`, `ProbabilityTheory.MultivariateCopula.measureReal_sublevel_lt`: uniform atomless one-dimensional marginals and subset sublevel strict/weak identities.
- `ProbabilityTheory.MultivariateCopula.measure_indep`, `ProbabilityTheory.MultivariateCopula.measure_frechetUpper`: canonical measure identifications for `indep` and `frechetUpper`.
- `ProbabilityTheory.multivariateSklarCopula`, `ProbabilityTheory.multivariateSklarCopula_apply`, `ProbabilityTheory.measureReal_Iic_eq_multivariateSklarCopula`, `ProbabilityTheory.eq_multivariateSklarCopula_of_measureReal_Iic_eq`, `ProbabilityTheory.existsUnique_multivariateCopula_Iic`, `ProbabilityTheory.multivariateSklarCopula_measure`, `ProbabilityTheory.instNullSingletonClassMapEvalPi`, `ProbabilityTheory.multivariateSklarCopula_pi`, `ProbabilityTheory.isProbabilityMeasure_map_pi_map`, `ProbabilityTheory.nullSingletonClass_map_eval_pi_map`, `ProbabilityTheory.multivariateSklarCopula_map_pi_map`, `ProbabilityTheory.measureReal_Iic_dirac_eq_copula_cdfUnit`: multivariate Sklar representation, uniqueness, strict monotone invariance, and atomic non-uniqueness witness.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Rüschendorf 2009](https://doi.org/10.1016/j.jspi.2009.05.030), *On the distributional transform, Sklar's theorem, and the empirical copula process*; [Deheuvels 1979](https://doi.org/10.3406/barb.1979.58521), *La fonction de dépendance empirique et ses propriétés. Un test non paramétrique d'indépendance*


### Order-Statistic Laws and Sklar Joint Laws under Multivariate Copulas

`PaperLib.Probability.Copula.Multivariate.OrderStatistics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/Multivariate/OrderStatistics.lean) · 20 public theorems · 2 definitions · 533 lines

This module develops the quantile-pushforward Sklar joint law `C.jointLaw μ` and survival joint law `C.survivalJointLaw μ` for a multivariate `d`-copula `C : MultivariateCopula d` (`[NeZero d]`) and arbitrary univariate probability marginals `μ : Fin d → Measure ℝ` (without atomlessness assumptions), proves Charles Jordan's cardinality-threshold inclusion–exclusion sieve for finite measures, and derives exact cumulative distribution and survival formulas for the maximum (parallel system), minimum (series system), and general `m`-th order statistics under `C.jointLaw μ` and `C.survivalJointLaw μ`.

**Main declarations**

- `ProbabilityTheory.MultivariateCopula.measure_survival`: reflection pushforward law `C.survival.measure = C.measure.map (fun x i ↦ 1 - x i)`.
- `ProbabilityTheory.MultivariateCopula.jointLaw`, `ProbabilityTheory.MultivariateCopula.survivalJointLaw`, `ProbabilityTheory.MultivariateCopula.survivalJointLaw_eq_survivalCoupling`, `ProbabilityTheory.MultivariateCopula.map_eval_jointLaw`, `ProbabilityTheory.MultivariateCopula.map_eval_survivalJointLaw`, `ProbabilityTheory.MultivariateCopula.measureReal_subset_le_jointLaw`, `ProbabilityTheory.MultivariateCopula.measureReal_Iic_jointLaw`, `ProbabilityTheory.MultivariateCopula.measureReal_subset_lt_survivalJointLaw`, `ProbabilityTheory.MultivariateCopula.measureReal_Ioi_survivalJointLaw`: Sklar and survival joint laws with exact marginals and atom-free subset CDF/survival evaluations.
- `ProbabilityTheory.measureReal_card_filter_mem_ge_eq_sum_Icc`: Charles Jordan's cardinality-threshold inclusion–exclusion identity.
- `ProbabilityTheory.MultivariateCopula.cdf_map_orderStatistic_max_jointLaw`, `ProbabilityTheory.MultivariateCopula.cdf_map_orderStatistic_last_jointLaw`, `ProbabilityTheory.MultivariateCopula.one_sub_cdf_map_orderStatistic_zero_survivalJointLaw`, `ProbabilityTheory.MultivariateCopula.one_sub_cdf_map_orderStatistic_zero_jointLaw`, `ProbabilityTheory.MultivariateCopula.cdf_map_orderStatistic_jointLaw`, `ProbabilityTheory.MultivariateCopula.cdf_map_orderStatistic_sub_one_jointLaw`: parallel, series, and general `m`-th order-statistic CDF and survival formulas.

**Sources**: [David & Nagaraja 2003](https://doi.org/10.1002/0471722162), *Order Statistics*; [Spizzichino 2001](https://doi.org/10.1201/9781420036138), *Subjective Probability Models for Lifetimes*; [Navarro & Spizzichino 2010](https://doi.org/10.1002/asmb.819), *Comparisons of series and parallel systems with components sharing the same copula*; [Galambos 1977](https://doi.org/10.1214/aop/1176995765), *Bonferroni Inequalities*


### Multivariate Sklar's Theorem, Distributional Transforms, and Density Factorization

`PaperLib.Probability.Copula.Multivariate.Sklar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/Multivariate/Sklar.lean) · 41 public theorems · 11 definitions · 1,027 lines

This module develops arbitrary-dimension (`d : ℕ`) cumulative distribution functions, marginal projections, randomized probability integral transforms `realDistTransform`, Sklar's representation and uniqueness theorems for multivariate probability measures `π : Measure (Fin d → ℝ)` and `d`-tuples of real random variables, product-measure and bivariate (`d = 2`) identifications, and mixed-partial copula density factorizations via iterated coordinate derivatives `iterPartial`.

**Main declarations**

- `ProbabilityTheory.marginal`, `ProbabilityTheory.multivariateJointCdf`: coordinate marginal measures and joint cumulative distribution function on `Fin d → ℝ`.
- `ProbabilityTheory.realDistTransform`, `ProbabilityTheory.prod_unitUniformMeasure_realDistTransform_le`: Rüschendorf's randomized probability integral transform for arbitrary real probability measures and its uniform law.
- `ProbabilityTheory.sklarCopulaPi`, `ProbabilityTheory.multivariateJointCdf_eq_sklarCopulaPi`, `ProbabilityTheory.exists_multivariateCopula_jointCdf`: explicit multivariate Sklar copula and general `d`-dimensional Sklar representation theorem (for arbitrary marginals, with or without atoms).
- `ProbabilityTheory.dense_range_cdfUnit_pi`, `ProbabilityTheory.eq_sklarCopulaPi_of_multivariateJointCdf_eq`, `ProbabilityTheory.existsUnique_multivariateCopula_jointCdf`, `ProbabilityTheory.sklarCopulaPi_pi`, `ProbabilityTheory.equivBivariate_sklarCopulaPi`: density of atomless CDF ranges in `Fin d → unitInterval`, uniqueness of Sklar's `d`-copula for atomless marginals, product-measure identification, and `d = 2` reduction to `sklarCopula`.
- `ProbabilityTheory.rvJointCdf`, `ProbabilityTheory.rvSklarCopula`, `ProbabilityTheory.rvJointCdf_eq_rvSklarCopula`, `ProbabilityTheory.existsUnique_rvSklarCopula`: random-variable formulations of multivariate Sklar existence and uniqueness.
- `ProbabilityTheory.MultivariateCopula.cdf`, `ProbabilityTheory.iterPartial`, `ProbabilityTheory.iterPartial_multivariateJointCdf_of_copula`, `ProbabilityTheory.iterPartial_multivariateJointCdf_eq_sklarCopulaPi`: clamped `ℝᵈ` extension and iterated mixed-partial copula density factorization.
- `ProbabilityTheory.multivariateJointCdf_dirac_eq_copula_cdfUnit`: atomic non-uniqueness witness on `Fin d → ℝ`.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Hofert, Kojadinovic, Mächler & Yan 2018](https://doi.org/10.1007/978-3-319-89635-9), *Elements of Copula Modeling with R*; [Rüschendorf 2009](https://doi.org/10.1016/j.jspi.2009.05.030), *On the distributional transform, Sklar's theorem, and the empirical copula process*; [Rüschendorf 1981](https://doi.org/10.1080/02331888108801593), *Stochastically ordered distributions and monotonicity of the oc-function of sequential probability ratio tests*; [Genest & Nešlehová 2007](https://doi.org/10.1017/s0515036100014963), *A Primer on Copulas for Count Data*


### Multivariate Marginals, Survival Duality, and Multivariate FGM Copulas

`PaperLib.Probability.Copula.Multivariate.Survival` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/Multivariate/Survival.lean) · 34 public theorems · 5 definitions · 887 lines

This module develops subset marginal slices `marginalSlice`, bundled lower-dimensional `m`-copula marginals `marginal` along coordinate embeddings `Fin m ↪ Fin d`, the multivariate survival `d`-copula `survival` with its hyperrectangle volume duality and involution equivalence, and the multivariate Farlie–Gumbel–Morgenstern (FGM) parametric `d`-copula family `fgm` (`d ≥ 2`).

**Main declarations**

- `ProbabilityTheory.MultivariateCopula.marginalSlice`, `ProbabilityTheory.MultivariateCopula.marginalSlice_univ`, `ProbabilityTheory.MultivariateCopula.marginalSlice_empty`, `ProbabilityTheory.MultivariateCopula.marginalSlice_singleton`, `ProbabilityTheory.MultivariateCopula.marginalSlice_indep`, `ProbabilityTheory.MultivariateCopula.marginalSlice_frechetUpper`: subset marginal slices of `d`-copulas and canonical evaluations.
- `ProbabilityTheory.MultivariateCopula.marginal`, `ProbabilityTheory.MultivariateCopula.marginal_apply_comp`, `ProbabilityTheory.MultivariateCopula.marginal_indep`, `ProbabilityTheory.MultivariateCopula.marginal_frechetUpper`: bundled lower-dimensional `m`-copula marginals along `e : Fin m ↪ Fin d`.
- `ProbabilityTheory.MultivariateCopula.survival`, `ProbabilityTheory.MultivariateCopula.hyperrectVol_survival`, `ProbabilityTheory.MultivariateCopula.survival_survival`, `ProbabilityTheory.MultivariateCopula.survivalEquiv`, `ProbabilityTheory.MultivariateCopula.survival_indep`, `ProbabilityTheory.MultivariateCopula.survival_frechetUpper`, `ProbabilityTheory.MultivariateCopula.survival_mix`, `ProbabilityTheory.MultivariateCopula.equivBivariate_survival`, `ProbabilityTheory.MultivariateCopula.survival_three_apply`: multivariate survival `d`-copula, volume duality, involution equivalence, canonical evaluations, and 3D formula.
- `ProbabilityTheory.MultivariateCopula.fgm`, `ProbabilityTheory.MultivariateCopula.hyperrectVol_fgm`, `ProbabilityTheory.MultivariateCopula.fgm_zero`, `ProbabilityTheory.MultivariateCopula.marginalSlice_fgm_of_ssubset`, `ProbabilityTheory.MultivariateCopula.marginal_fgm_of_lt`, `ProbabilityTheory.MultivariateCopula.survival_fgm`, `ProbabilityTheory.MultivariateCopula.equivBivariate_fgm`, `ProbabilityTheory.MultivariateCopula.not_isMultivariateCopula_fgm_one`: multivariate FGM `d`-copula (`d ≥ 2`), volume factorization, proper-marginal independence collapse, survival sign-flip formula, bivariate identification, and `d = 1` sharpness counterexample.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Spizzichino 2001](https://doi.org/10.1201/9781420036138), *Subjective Probability Models for Lifetimes*; [Johnson & Kotz 1975](https://doi.org/10.1080/03610927508827258), *On some generalized Farlie-Gumbel-Morgenstern distributions*; [Farlie 1960](https://doi.org/10.1093/biomet/47.3-4.307), *The Performance of Some Correlation Coefficients for a General Bivariate Distribution*; [Navarro & Spizzichino 2010](https://doi.org/10.1002/asmb.819), *Comparisons of series and parallel systems with components sharing the same copula*


### Multivariate Survival Functions and Universal Survival Quantile Couplings

`PaperLib.Probability.Copula.Multivariate.SurvivalCoupling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/Multivariate/SurvivalCoupling.lean) · 13 public theorems · 3 definitions · 278 lines

This module defines the product-space multivariate cumulative distribution function `piCdf` and multivariate survival function `multivariateSurvival` for Borel measures on `Fin d → ℝ`, proves the bivariate compatibility bridge `MultivariateCopula.measure_equivBivariate`, and constructs the universal multivariate survival quantile coupling `MultivariateCopula.survivalCoupling` realizing arbitrary univariate probability marginals `ν : Fin d → Measure ℝ` with joint survival function `x ↦ C (fun i ↦ survivalUnit (ν i) (x i))` without atomlessness assumptions on `ν`.

**Main declarations**

- `ProbabilityTheory.piCdf`, `ProbabilityTheory.piCdf_def`, `ProbabilityTheory.eq_of_piCdf_eq`: multivariate cumulative distribution function on `Fin d → ℝ` and uniqueness for Borel probability measures.
- `ProbabilityTheory.multivariateSurvival`, `ProbabilityTheory.multivariateSurvival_def`, `ProbabilityTheory.multivariateSurvival_nonneg`, `ProbabilityTheory.multivariateSurvival_le_one`, `ProbabilityTheory.multivariateSurvival_pi`: multivariate survival function on `Fin d → ℝ` and product evaluation.
- `ProbabilityTheory.MultivariateCopula.measure_equivBivariate`: compatibility of `MultivariateCopula.measure` with the bivariate order isomorphism `MultivariateCopula.equivBivariate`.
- `ProbabilityTheory.MultivariateCopula.survivalCoupling`, `ProbabilityTheory.MultivariateCopula.survivalCoupling_def`, `ProbabilityTheory.MultivariateCopula.instIsProbabilityMeasureSurvivalCoupling`, `ProbabilityTheory.MultivariateCopula.map_eval_survivalCoupling`, `ProbabilityTheory.MultivariateCopula.multivariateSurvival_survivalCoupling`, `ProbabilityTheory.MultivariateCopula.ae_pos_survivalCoupling`, `ProbabilityTheory.MultivariateCopula.multivariateSurvival_survivalCoupling_zero`, `ProbabilityTheory.MultivariateCopula.survivalCoupling_indep`: universal survival quantile coupling with exact univariate marginals, survival Sklar evaluation, and strict positivity on `(0, ∞)ᵈ`.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Spizzichino 2001](https://doi.org/10.1201/9781420036138), *Subjective Probability Models for Lifetimes*; [Rüschendorf 2009](https://doi.org/10.1016/j.jspi.2009.05.030), *On the distributional transform, Sklar's theorem, and the empirical copula process*; [Navarro & Spizzichino 2010](https://doi.org/10.1002/asmb.819), *Comparisons of series and parallel systems with components sharing the same copula*


### Partial Survival Flips, Coordinate Permutations, and Sklar Transformations

`PaperLib.Probability.Copula.Multivariate.Transform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/Multivariate/Transform.lean) · 28 public theorems · 2 definitions · 1,262 lines

This module develops coordinatewise partial-survival flips `MultivariateCopula.flipSet` on multivariate `d`-copulas, pushforward characterizations of `C.flipSet S` and `C.perm σ` on the canonical copula measure `MultivariateCopula.measure`, multivariate Sklar transformation theorems under mixed strictly monotone / strictly anti-monotone coordinate transformations and coordinate permutations, extreme comonotonic / antimonotonic dependence characterizations, weak-convergence continuity of `multivariateSklarCopula`, and explicit family and atomic non-invariance witnesses. All results in this module hold under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.MultivariateCopula.flipSet`, `ProbabilityTheory.MultivariateCopula.flipSet_def`, `ProbabilityTheory.MultivariateCopula.flipSet_apply`, `ProbabilityTheory.MultivariateCopula.hyperrectVol_flipSet`, `ProbabilityTheory.MultivariateCopula.flipSet_empty`, `ProbabilityTheory.MultivariateCopula.flipSet_univ`, `ProbabilityTheory.MultivariateCopula.flipSet_flipSet_symmDiff`, `ProbabilityTheory.MultivariateCopula.flipSet_flipSet`, `ProbabilityTheory.MultivariateCopula.flipSet_indep`, `ProbabilityTheory.MultivariateCopula.equivBivariate_frechetUpper_flipSet_one`: partial survival operator `C.flipSet S`, hyperrectangle volume duality, involution and symmetric-difference laws, and planar Fréchet–Hoeffding lower-bound identification.
- `ProbabilityTheory.MultivariateCopula.measure_flipSet`, `ProbabilityTheory.MultivariateCopula.measure_perm`, `ProbabilityTheory.MultivariateCopula.measure_perm_inv`: pushforward identifications for canonical measures of flipped and permuted copulas.
- `ProbabilityTheory.nullSingletonClass_map_strictAnti`, `ProbabilityTheory.nullSingletonClass_map_eval_pi_map_monotone`, `ProbabilityTheory.multivariateSklarCopula_map_pi_map_monotone`, `ProbabilityTheory.isProbabilityMeasure_map_comp_perm`, `ProbabilityTheory.nullSingletonClass_map_eval_comp_perm`, `ProbabilityTheory.multivariateSklarCopula_map_comp_perm`: Sklar transformation formulas under mixed strictly monotone / strictly anti-monotone coordinate maps and coordinate permutations.
- `ProbabilityTheory.multivariateSklarCopula_eq_flipSet_frechetUpper_of_ae_comp`, `ProbabilityTheory.MultivariateCopula.eq_frechetUpper_two_iff_ae_eq`, `ProbabilityTheory.MultivariateCopula.eq_frechetUpper_two_flipSet_one_iff_ae_eq`: almost-sure monotone/antimonotone dependence characterizations of `(frechetUpper d).flipSet S` and planar Fréchet–Hoeffding bounds.
- `ProbabilityTheory.tendsto_multivariateSklarCopula_apply`, `ProbabilityTheory.tendsto_multivariateSklarCopula_measure`: weak-convergence continuity of `multivariateSklarCopula` and its canonical measure.
- `ProbabilityTheory.MultivariateCopula.flipSet_fgm`, `ProbabilityTheory.MultivariateCopula.flipSet_fgm_zero_singleton`, `ProbabilityTheory.MultivariateCopula.fgm_flipSet_singleton_ne_self`, `ProbabilityTheory.not_isMultivariateCopula_sublevel_dirac`, `ProbabilityTheory.dirac_strictMono_nonunique_witness`: explicit FGM flip formulas and atomic non-invariance / non-uniqueness witnesses.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Hofert, Kojadinovic, Mächler & Yan 2018](https://doi.org/10.1007/978-3-319-89635-9), *Elements of Copula Modeling with R*; [Fuchs & Schmidt 2014](https://doi.org/10.14736/kyb-2014-1-0109), *Bivariate copulas: Transformations, asymmetry and measures of concordance*; [Schweizer & Sklar 1974](https://doi.org/10.4064/sm-52-1-43-52), *Operations on distribution functions not derivable from operations on random variables*; [Rüschendorf 2009](https://doi.org/10.1016/j.jspi.2009.05.030), *On the distributional transform, Sklar's theorem, and the empirical copula process*


### Unit-Interval Partitions and Shuffles of the Comonotonicity Copula

`PaperLib.Probability.Copula.Shuffle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/Shuffle.lean) · 58 public theorems · 13 definitions · 954 lines

This module develops finite partitions of `unitInterval` (`[0, 1]`) and Nelsen's **shuffles of `M`** (Nelsen 2006, §3.2.3), the class of bivariate copulas obtained by slicing `[0, 1]²` along a finite horizontal partition `P : UnitPartition n`, permuting the `n` vertical strips according to a permutation `π : Equiv.Perm (Fin n)` to form the induced vertical partition `P.reindex π`, and placing probability mass `P.pieceLen i` uniformly along either the main diagonal (`ω i = 1`) or the opposite diagonal (`ω i = -1`, with orientation signs `ω : Fin n → ℤˣ`) of each active square `[P.pts i.castSucc, P.pts i.succ] × [(P.reindex π).pts (π i).castSucc, (P.reindex π).pts (π i).succ]`.

**Main declarations**

- `ProbabilityTheory.UnitPartition`: finite nondecreasing partitions `0 = u₀ ≤ u₁ ≤ ⋯ ≤ uₙ = 1` of `unitInterval`, equipped with piece lengths `UnitPartition.pieceLen`, permuted vertical partitions `UnitPartition.reindex`, reversed partitions `UnitPartition.rev`, the canonical 1-piece partition `UnitPartition.unit`, uniform partitions `UnitPartition.uniform`, and interior-splitting-point constructors `UnitPartition.ofSplits`, `UnitPartition.two`, and `UnitPartition.three`.
- `ProbabilityTheory.shuffleBlock`, `ProbabilityTheory.Copula.shuffleM`: individual diagonal/opposite-diagonal block contributions and the bundled shuffle-of-`M` copula `M(n, P, π, ω)`.
- `ProbabilityTheory.Copula.shuffleM_pts_reindex_pts`, `ProbabilityTheory.Copula.shuffleM_of_mem_cell`, `ProbabilityTheory.Copula.rectVol_shuffleM_cell`: exact grid-vertex, cellwise, and elementary grid-rectangle formulas for `Copula.shuffleM`.
- `ProbabilityTheory.Copula.swap_shuffleM`, `ProbabilityTheory.Copula.survival_shuffleM`: exact transpose and survival equivariance formulas for shuffles of `M`.
- `ProbabilityTheory.Copula.shuffleM_one_one`, `ProbabilityTheory.Copula.shuffleM_revPerm_neg_one`, `ProbabilityTheory.Copula.shuffleM_unit_one`, `ProbabilityTheory.Copula.shuffleM_unit_neg_one`: recovery of `Copula.frechetUpper` and `Copula.frechetLower` as shuffles of `M`.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*; [Durante, Sarkoci & Sempi 2008](https://doi.org/10.1016/j.jmaa.2008.11.064), *Shuffles of copulas*; [Li, Mikusiński & Taylor 1998](https://doi.org/10.1006/jmaa.1998.6056), *Strong Approximation of Copulas*


### Dihedral Symmetries, Supremum Geometry, and Shuffle Reflections of Bivariate Copulas

`PaperLib.Probability.Copula.Symmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/Symmetry.lean) · 81 public theorems · 13 definitions · 912 lines

This module develops the dihedral `D₄` transformation group on bivariate copulas `ProbabilityTheory.Copula`, uniform-norm (`L^∞`) isometries of the eight dihedral transformations, symmetry predicates (exchangeability, radial symmetry, and full `D₄` symmetry), nonemptiness, convexity, closedness, and Arzelà–Ascoli supremum-norm compactness of the space of bivariate copulas in `C(unitInterval × unitInterval, ℝ)`, the extremal ordinal-sum copula `Copula.ordinalMW` (`C_{(a)}`) and its `2`-piece shuffle representation, and reflection equivariance and full `D₄` closure of Nelsen's shuffles of `M`.

**Main declarations**

- `ProbabilityTheory.Copula.reflectFst`, `ProbabilityTheory.Copula.dihedralHom`, `ProbabilityTheory.Copula.instMulActionDihedralGroup`, `ProbabilityTheory.Copula.dihedralHom_injective`, `ProbabilityTheory.Copula.dihedralSubgroupEquiv`, `ProbabilityTheory.Copula.setOf_coe_dihedralHom_eq`: horizontal reflection and the faithful action of `DihedralGroup 4` on bivariate copulas.
- `ProbabilityTheory.Copula.IsExchangeable`, `ProbabilityTheory.Copula.IsRadiallySymmetric`, `ProbabilityTheory.Copula.IsDihedralSymmetric`: copula symmetry predicates and independence of exchangeability and radial symmetry.
- `ProbabilityTheory.Copula.toContinuousMap`, `ProbabilityTheory.Copula.dist_toContinuousMap_smul_dihedral`, `ProbabilityTheory.Copula.toContinuousMap_mix`, `ProbabilityTheory.Copula.nonempty_range_toContinuousMap`, `ProbabilityTheory.Copula.convex_range_toContinuousMap`, `ProbabilityTheory.Copula.isClosed_range_toContinuousMap`, `ProbabilityTheory.Copula.isCompact_range_toContinuousMap`: uniform-norm (`L^∞`) isometry of the `DihedralGroup 4` action and convexity, closedness, and compactness of the copula space.
- `ProbabilityTheory.Copula.ordinalMW`, `ProbabilityTheory.Copula.swap_ordinalMW`, `ProbabilityTheory.Copula.shuffleM_two_one_neg_one`, `ProbabilityTheory.Copula.reflectFst_shuffleM`, `ProbabilityTheory.Copula.reflectSnd_shuffleM`, `ProbabilityTheory.Copula.exists_shuffleM_smul_dihedral`: the ordinal-sum copula `C_{(a)}` of `M` and `W`, its `2`-piece shuffle recovery, horizontal and vertical reflection formulas for `Copula.shuffleM`, and closure of `n`-piece shuffles of `M` under `DihedralGroup 4`.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*; [Fuchs & Schmidt 2014](https://doi.org/10.14736/kyb-2014-1-0109), *Bivariate copulas: Transformations, asymmetry and measures of concordance*; [Nelsen 2007](https://doi.org/10.1007/s00362-006-0336-5), *Extremes of nonexchangeability*; [Durante, Sarkoci & Sempi 2008](https://doi.org/10.1016/j.jmaa.2008.11.064), *Shuffles of copulas*


### Two-Increasingness Criteria, Grid Additivity, and Continuity Extensions

`PaperLib.Probability.Copula.TwoIncreasing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/TwoIncreasing.lean) · 16 public theorems · 1 definitions · 370 lines

This module develops general criteria for bivariate two-increasingness (`rectVolOn ≥ 0`) on rectangles and on `[0, 1]²`: finite grid additivity (telescoping sums over sub-rectangles), uniform grid refinement, continuity extension from interior subsquares `[ε, 1 - ε]²` to `[0, 1]²`, the Durante–Jaworski smooth partial-derivative and mixed-derivative criteria, and a slope-comparison lemma for crossing boxes along unit-slope edges.

**Main declarations**

- `ProbabilityTheory.rectVolOn`, `ProbabilityTheory.rectVolOn_eq_rectVol`, `ProbabilityTheory.isCopula_iff_rectVolOn`: planar rectangle difference on arbitrary domains and its bridge to `ProbabilityTheory.Copula.rectVol` and `ProbabilityTheory.IsCopula`.
- `ProbabilityTheory.rectVolOn_add_left`, `ProbabilityTheory.rectVolOn_add_right`, `ProbabilityTheory.rectVolOn_sum_grid`, `ProbabilityTheory.rectVolOn_nonneg_of_uniform_grid`: horizontal/vertical rectangle splitting, finite grid telescoping, and uniform-mesh nonnegativity reduction.
- `ProbabilityTheory.rectVolOn_nonneg_of_interior_eps`: continuous extension of two-increasingness from `[ε, 1 - ε]²` (`0 < ε < 1/2`) to `[0, 1]²`.
- `ProbabilityTheory.rectVolOn_nonneg_of_deriv_mono`, `ProbabilityTheory.rectVolOn_nonneg_of_mixedDeriv_nonneg`, `ProbabilityTheory.rectVolOn_nonneg_of_deriv_le_one`: smooth partial-derivative monotonicity, nonnegative mixed-derivative, and top-edge slope-`1` criteria for two-increasingness.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*; [Durante & Jaworski 2010](https://doi.org/10.1080/03610920903151459), *A New Characterization of Bivariate Copulas*; [Schweizer & Sklar 1974](https://doi.org/10.4064/sm-52-1-43-52), *Operations on distribution functions not derivable from operations on random variables*


### Quadratic Wasserstein Geometry of Bivariate Copulas and Monotone Dependence

`PaperLib.Probability.Copula.Wasserstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Copula/Wasserstein.lean) · 87 public theorems · 11 definitions · 1,100 lines

This module equips bivariate copulas `C : ProbabilityTheory.Copula` with the canonical Euclidean quadratic Wasserstein distance via `TauCeti.wassersteinEDist 2` on `WithLp 2 (ℝ × ℝ)`, establishes its metric axioms, coupling-infimum and random-variable representations, optimal coupling attainment, reflection and transpose symmetries, the exact value `W₂²(M, W) = 1 / 3`, and the Sklar-copula characterizations of independence, comonotonicity, and countermonotonicity.

**Main declarations**

- `ProbabilityTheory.Copula.lpMeasure`, `ProbabilityTheory.Copula.memLp_id_lpMeasure`, `ProbabilityTheory.Copula.wasserstein2EDist`, `ProbabilityTheory.Copula.wasserstein2Dist`, `ProbabilityTheory.Copula.wasserstein2Sq`: canonical `WithLp 2 (ℝ × ℝ)` copula measure and Euclidean quadratic Wasserstein distances with finiteness, metric axioms, and separation.
- `ProbabilityTheory.Copula.wasserstein2Sq_le_integral_of_isCoupling`, `ProbabilityTheory.Copula.wasserstein2Sq_le_integral_rv`, `ProbabilityTheory.Copula.exists_optimal_coupling`, `ProbabilityTheory.Copula.wasserstein2Sq_eq_sInf_coupling`: coupling bounds, attainment of an optimal coupling, and exact infimum characterization.
- `ProbabilityTheory.Copula.reflectSnd`, `ProbabilityTheory.Copula.measure_reflectSnd`, `ProbabilityTheory.Copula.measure_swap`, `ProbabilityTheory.Copula.wasserstein2Sq_reflectSnd`, `ProbabilityTheory.Copula.wasserstein2Sq_swap`, `ProbabilityTheory.Copula.wasserstein2Sq_frechetLower_indep`, `ProbabilityTheory.Copula.wasserstein2Sq_frechetUpper_frechetLower`: vertical reflection, coordinate swap, Wasserstein isometries, and the exact squared distance `W₂²(M, W) = 1 / 3`.
- `ProbabilityTheory.IsComonotoneLaw`, `ProbabilityTheory.IsCountermonotoneLaw`, `ProbabilityTheory.IsComonotone`, `ProbabilityTheory.IsCountermonotone`, `ProbabilityTheory.nullSingletonClass_of_continuous_cdf`, `ProbabilityTheory.continuous_cdf_iff_forall_singleton_zero`, `ProbabilityTheory.nullSingletonClass_fst_map_prodMk`, `ProbabilityTheory.nullSingletonClass_snd_map_prodMk`, `ProbabilityTheory.indepFun_iff_sklarCopula_eq_indep`, `ProbabilityTheory.isComonotone_iff_sklarCopula_eq_frechetUpper`, `ProbabilityTheory.isCountermonotone_iff_sklarCopula_eq_frechetLower`, `ProbabilityTheory.isComonotone_iff_ae_cdf_eq`, `ProbabilityTheory.isCountermonotone_iff_ae_cdf_add_eq_one`: comonotone and countermonotone dependence, atomless-marginal bridges, and characterizations via Sklar's copula and marginal CDF transforms.

**Sources**: [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Vallender 1974](https://doi.org/10.1137/1118101), *Calculation of the Wasserstein Distance Between Probability Distributions on the Line*; [Cuesta & Matran 1989](https://doi.org/10.1214/aop/1176991269), *Notes on the Wasserstein Metric in Hilbert Spaces*; [Cambanis, Simons & Stout 1976](https://doi.org/10.1007/bf00532695), *Inequalities for E k(X, Y) when the marginals are fixed*


