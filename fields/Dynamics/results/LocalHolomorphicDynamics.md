# Local Holomorphic Dynamics

Area `PaperLib.Dynamics.LocalHolomorphicDynamics` of DeepMind's PaperLib: 13 modules, 520 public theorems, 47 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbelFatou` | 46 | Parabolic Germs, Julia Dichotomy, and Half-Plane Abel–Fatou Coordinates |
| `Boettcher` | 61 | Superattracting Fixed Points and Böttcher Coordinates |
| `BrjunoMajorant` | 56 | Combinatorial Schröder–Catalan and Brjuno Tree Majorants |
| `BrjunoMultiplier/Basic` | 52 | Irrationally Indifferent Points and the Small-Divisor Hierarchy |
| `BrjunoMultiplier/FormalSchroeder` | 27 | Formal Schröder Conjugacy and Linearization Power Series |
| `BrjunoMultiplier/Witnesses` | 21 | Explicit Diophantine and Cremer Multiplier Witnesses |
| `CremerCycle` | 34 | Cremer's Periodic-Point Accumulation and Non-Linearizability Theorem |
| `HolomorphicIndex` | 42 | The Holomorphic Fixed-Point Index and Global Residue Relations |
| `ParabolicPetal` | 4 | Leau–Fatou Attracting and Repelling Petals |
| `RationalFixedPoint` | 48 | The Holomorphic Fixed-Point Index on the Riemann Sphere and Julia's Lemma |
| `RealNormalForm` | 64 | Real-Analytic Local Normal Forms and Parabolic Obstructions |
| `SiegelDisk` | 47 | Bochner–Montel Characterization of Indifferent Holomorphic Linearization and Siegel Disks |
| `SiegelLinearization` | 18 | Siegel–Brjuno Analytic Linearization Theorem |

### Parabolic Germs, Julia Dichotomy, and Half-Plane Abel–Fatou Coordinates

`PaperLib.Dynamics.LocalHolomorphicDynamics.AbelFatou` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LocalHolomorphicDynamics/AbelFatou.lean) · 46 public theorems · 3 definitions · 974 lines

At a parabolic fixed point $z_0 \in \mathbb{C}$ whose multiplier $f'(z_0)$ is a $q$-th root of unity ($q \ge 1$), $f^{[q]}$ is tangent to the identity. When $f^{[q]} \ne \mathrm{id}$ near $z_0$, the contact multiplicity $\nu + 1 \ge 2$ of $z \mapsto f^{[q]}(z) - z$ defines the parabolic petal number $\nu \ge 1$. This module develops tangent-to-identity germs, parabolic petal numbers, univalent Abel–Fatou coordinates, iterate scaling and conjugacy/inverse invariance, the Fatou–Julia dichotomy for parabolic periodic points of entire maps, and Abel–Fatou coordinates on open right half-planes.

**Main declarations**

- `Dynamics.IsTangentToIdentityAt`, `Dynamics.HasParabolicPetalNumber`, `Dynamics.IsAbelFatouCoordOn`, `Dynamics.HasParabolicPetalNumber.cofactor_ne_zero`: germs tangent to the identity, parabolic petal numbers, cofactor nonvanishing, and univalent Abel–Fatou coordinates on forward-invariant open domains.
- `Dynamics.isParabolicFixedPt_iff_exists_isTangentToIdentityAt_iterate`, `Dynamics.HasParabolicPetalNumber.iterate_cofactor`, `Dynamics.HasParabolicPetalNumber.iterate`, `Dynamics.HasParabolicPetalNumber.of_eventuallyEq_comp`, `Dynamics.HasParabolicPetalNumber.of_left_inv_eventuallyEq`: iterate characterization, linear cofactor scaling, biholomorphic conjugacy invariance, and local inverse cofactor negation.
- `Dynamics.IsParabolicPeriodicPt.mem_juliaSet_iff`, `Polynomial.mem_juliaSet_of_isParabolicPeriodicPt`, `Dynamics.isParabolicFixedPt_mul_I_zero_and_mem_fatouSet`: Julia-set dichotomy for parabolic periodic points of entire maps, polynomial specialization ($\deg P \ge 2$), and rotation witness.
- `Dynamics.exists_isAbelFatouCoordOn_halfPlane`: Abel–Fatou coordinate on open right half-planes.
- `Dynamics.isTangentToIdentityAt_id`, `Dynamics.not_isTangentToIdentityAt_two_mul_zero`, `Dynamics.hasParabolicPetalNumber_add_pow_zero`, `Dynamics.not_hasParabolicPetalNumber_id`, `Dynamics.not_hasParabolicPetalNumber_zero`, `Dynamics.isAbelFatouCoordOn_add_one_id`, `Dynamics.not_isAbelFatouCoordOn_id`: domain-authentic positive and negative witnesses.

**Sources**: [Milnor 2000](https://doi.org/10.1007/978-3-663-08092-3), *Dynamics in One Complex Variable*; [Carleson & Gamelin 1993](https://doi.org/10.1007/978-1-4612-4364-9), *Complex Dynamics*; [Abate 2010](https://doi.org/10.1007/978-3-642-13171-4_1), *Discrete Holomorphic Local Dynamical Systems*; [Blanchard 1984](https://doi.org/10.1090/s0273-0979-1984-15240-6), *Complex analytic dynamics on the Riemann sphere*


### Superattracting Fixed Points and Böttcher Coordinates

`PaperLib.Dynamics.LocalHolomorphicDynamics.Boettcher` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LocalHolomorphicDynamics/Boettcher.lean) · 61 public theorems · 2 definitions · 939 lines

Near a fixed point $z_0 \in \mathbb{C}$ of a holomorphic germ $f \colon \mathbb{C} \to \mathbb{C}$ with vanishing multiplier $f'(z_0) = 0$ and finite analytic local degree $d \ge 2$, the nonlinear dynamics of $f$ is biholomorphically conjugate to the pure power map $w \mapsto w^d$ near $0$ via a Böttcher coordinate $\varphi$ satisfying $\varphi(z_0) = 0$, $\varphi'(z_0) \ne 0$, and $\varphi(f(z)) = \varphi(z)^d$. This module develops superattracting local degree, Böttcher coordinates, iterate multiplication and biholomorphic conjugacy invariance, Böttcher's existence theorem on an invariant attracting disc via holomorphic logarithmic series, local univalent inverse coordinates inside the attracting basin, germ uniqueness up to $(d - 1)$-th roots of unity, and concrete complex witnesses.

**Main declarations**

- `Dynamics.HasSuperattractingDegree`, `Dynamics.IsBoettcherCoord`: superattracting local degree $d \ge 2$ at $z_0$ and Böttcher coordinates solving $\varphi \circ f = \varphi^d$ near $z_0$.
- `Dynamics.hasSuperattractingDegree_iff_exists_eventuallyEq_pow_mul`: cofactor characterization $f(z) - z_0 = (z - z_0)^d g(z)$ with $g$ analytic at $z_0$ and $g(z_0) \ne 0$.
- `Dynamics.HasSuperattractingDegree.isSuperattractingFixedPt`, `Dynamics.HasSuperattractingDegree.iterate`, `Dynamics.HasSuperattractingDegree.of_eventuallyEq_comp`, `Dynamics.IsBoettcherCoord.hasSuperattractingDegree`: multiplier vanishing, iterate degree multiplication $d^n$, biholomorphic invariance, and recovery of superattracting degree from a Böttcher coordinate.
- `Dynamics.exists_pow_sub_one_eq_of_ne_zero`, `Dynamics.HasSuperattractingDegree.exists_boettcher_ball`, `Dynamics.HasSuperattractingDegree.exists_boettcher_ball_of_eq_one`, `Dynamics.HasSuperattractingDegree.exists_isBoettcherCoord`, `Dynamics.IsBoettcherCoord.exists_inverse_ball`: existence of Böttcher coordinates on an invariant disc inside `Dynamics.attractingBasin` and univalent local inverse coordinates on $B(0, r_0)$ ($0 < r_0 < 1$).
- `Dynamics.IsBoettcherCoord.deriv_div_pow_eq_one_and_eventuallyEq`, `Dynamics.IsBoettcherCoord.eventuallyEq_iff_deriv_eq`: uniqueness of Böttcher germs up to multiplication by $(d - 1)$-th roots of unity, together with concrete witnesses on $\mathbb{C}$.

**Sources**: [Milnor 2000](https://doi.org/10.1007/978-3-663-08092-3), *Dynamics in One Complex Variable*; [Beardon 1991](https://doi.org/10.1007/978-1-4612-4422-6), *Iteration of Rational Functions: Complex Analytic Dynamical Systems*; [Abate 2010](https://doi.org/10.1007/978-3-642-13171-4_1), *Discrete Holomorphic Local Dynamical Systems*; [Blanchard 1984](https://doi.org/10.1090/s0273-0979-1984-15240-6), *Complex analytic dynamics on the Riemann sphere*; [Ritt 1920](https://doi.org/10.1090/s0002-9947-1920-1501149-6), *On the Iteration of Rational Functions*


### Combinatorial Schröder–Catalan and Brjuno Tree Majorants

`PaperLib.Dynamics.LocalHolomorphicDynamics.BrjunoMajorant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LocalHolomorphicDynamics/BrjunoMajorant.lean) · 56 public theorems · 9 definitions · 1,202 lines

Flags: 1 formalization caveat

This module develops the combinatorial and small-divisor majorant machinery underlying the Siegel–Brjuno analytic linearization theorem:

1. **Numerical Schröder majorant (`Dynamics.schroederMajorant`)**: `σ_0 = 0`, `σ_1 = 1`, and `σ_n = ∑_{k=2}^n [X^n] (∑_{m=1}^{n-1} σ_m X^m)^k` for `n ≥ 2`, satisfying the binary convolution bound `σ_n ≤ 2 ∑_{j=1}^{n-1} σ_j σ_{n-j}`, Catalan comparison `σ_n ≤ 2^{n-1} C_{n-1}`, and exponential bound `σ_n ≤ 8^{n-1}`.
2. **Rooted multi-way Brjuno trees (`Dynamics.BrjunoTree`) and bad-scale counting**: ordered trees whose internal nodes have at least `2` children, equipped with `leafWeight`, `internalNodeCount`, `badCount`, and `invDivisorProd`. Under absence of bad weights in `[2, L + 1]` and resonance separation at scale `L`, every valid tree of leaf-weight `n` satisfies `badCount = 0` for `n ≤ L + 1` and `badCount + 1 ≤ 2 n / (L + 1)` for `n ≥ L + 2`.
3. **Subadditive small-divisor sequences (`Dynamics.IsSubadditiveDivisorSeq`) and exponential recurrence majorant**: when `∑_j 2^{-j} log(2 / seqMinScale d (2^{j+1}))` converges, every valid tree satisfies `invDivisorProd d ≤ exp(B * leafWeight)` uniformly, and every nonnegative sequence obeying the nonlinear Schröder recurrence satisfies `c n ≤ M ^ n` for some `M ≥ 1`.

**Main declarations**

- `Dynamics.schroederMajorant`, `Dynamics.coeff_mk_schroederMajorant_of_two_le`, `Dynamics.schroederMajorant_pos`, `Dynamics.schroederMajorant_le_two_mul_sum`, `Dynamics.schroederMajorant_le_two_pow_mul_catalan`, `Dynamics.schroederMajorant_le_eight_pow`.
- `Dynamics.BrjunoTree`, `Dynamics.BrjunoTree.IsValid`, `Dynamics.BrjunoTree.leafWeight`, `Dynamics.BrjunoTree.internalNodeCount`, `Dynamics.BrjunoTree.badCount`, `Dynamics.BrjunoTree.invDivisorProd`, `Dynamics.BrjunoTree.IsValid.badCount_eq_zero_of_le`, `Dynamics.BrjunoTree.IsValid.badCount_add_one_le`, `Dynamics.BrjunoTree.IsValid.badCount_le`.
- `Dynamics.IsSubadditiveDivisorSeq`, `Dynamics.isSubadditiveDivisorSeq_norm_pow_sub_one`, `Dynamics.seqMinScale`, `Dynamics.exists_exp_bound_invDivisorProd_of_summable`, `Dynamics.exists_brjunoTree_bound_of_recurrence`, `Dynamics.exists_pow_bound_of_brjuno_recurrence`.
- `Dynamics.isSubadditiveDivisorSeq_const_one`, `Dynamics.not_isSubadditiveDivisorSeq_const_three`, `Dynamics.not_isSubadditiveDivisorSeq_const_zero`, `Dynamics.exists_and_exists_not_isSubadditiveDivisorSeq`, `Dynamics.exists_and_exists_not_brjunoTree_isValid`.

**Sources**: [Milnor 2000](https://doi.org/10.1007/978-3-663-08092-3), *Dynamics in One Complex Variable*; [Carleson & Gamelin 1993](https://doi.org/10.1007/978-1-4612-4364-9), *Complex Dynamics*; [Bryuno 1969](https://doi.org/10.1007/bf01146416), *An analytic form of differential equations*; [Yoccoz 2018](https://doi.org/10.24033/ast.306), *Petits diviseurs en dimension 1*; [Marmi, Moussa & Yoccoz 1997](https://doi.org/10.1007/s002200050110), *The Brjuno Functions and Their Regularity Properties*


### Irrationally Indifferent Points and the Small-Divisor Hierarchy

`PaperLib.Dynamics.LocalHolomorphicDynamics.BrjunoMultiplier.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LocalHolomorphicDynamics/BrjunoMultiplier/Basic.lean) · 52 public theorems · 7 definitions · 492 lines

This module formalizes irrationally indifferent fixed and periodic points over nontrivially normed fields, the minimal small-divisor scale $\omega(\mu, m)$, and the Diophantine–Brjuno–Cremer small-divisor hierarchy over $\mathbb{C}$.

**Main declarations**

- `Dynamics.IsIrrationallyIndifferentFixedPt`, `Dynamics.IsIrrationallyIndifferentPeriodicPt`: irrationally indifferent fixed and positive-period periodic points over $\mathbb{K}$, with explicit derivative characterization, parabolic/irrationally-indifferent dichotomy, orbit invariance, and local/global/affine-linear conjugacy invariance.
- `Dynamics.smallDivisorMin`: minimal small-divisor scale $\omega(\mu, m) := \min_{1 \le k \le m} \lVert \mu^k - 1 \rVert$ for $m \ge 1$ (with $\omega(\mu, 0) := 0$), together with attainment, antitonicity, positivity characterization, and unimodular upper bound $\omega(\mu, m) \le 2$.
- `Dynamics.IsDiophantineMultiplierWith`, `Dynamics.IsDiophantineMultiplier`, `Dynamics.IsBrjunoMultiplier`, `Dynamics.IsCremerMultiplier`: Diophantine, Brjuno, and degree-$d$ Cremer multiplier classes over $\mathbb{C}$.
- `Dynamics.IsDiophantineMultiplierWith.isBrjunoMultiplier`, `Dynamics.IsDiophantineMultiplier.isBrjunoMultiplier`, `Dynamics.IsBrjunoMultiplier.not_isCremerMultiplier`, `Dynamics.IsDiophantineMultiplier.not_isCremerMultiplier`: inclusion of Diophantine multipliers into Brjuno multipliers and disjointness from Cremer multipliers.

**Sources**: [Milnor 2000](https://doi.org/10.1007/978-3-663-08092-3), *Dynamics in One Complex Variable*; [Carleson & Gamelin 1993](https://doi.org/10.1007/978-1-4612-4364-9), *Complex Dynamics*; [Bryuno 1969](https://doi.org/10.1007/bf01146416), *An analytic form of differential equations*; [Yoccoz 2018](https://doi.org/10.24033/ast.306), *Petits diviseurs en dimension 1*; [Marmi, Moussa & Yoccoz 1997](https://doi.org/10.1007/s002200050110), *The Brjuno Functions and Their Regularity Properties*


### Formal Schröder Conjugacy and Linearization Power Series

`PaperLib.Dynamics.LocalHolomorphicDynamics.BrjunoMultiplier.FormalSchroeder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LocalHolomorphicDynamics/BrjunoMultiplier/FormalSchroeder.lean) · 27 public theorems · 5 definitions · 444 lines

This module develops univariate normalized formal Schröder conjugacy and linearization power series over commutative rings and fields: compositional-inverse equivalence between conjugacies and linearizers, the resonant obstruction for $\mu X + X^{q + 1}$ when $\mu^q = 1$, explicit recursive construction, and unique existence over fields under the non-resonance condition $\mu \ne 0$ and $\mu^m \ne 1$ ($m \ge 1$).

**Main declarations**

- `PowerSeries.IsFormalSchroederConj`, `PowerSeries.IsFormalSchroederLin`: normalized formal Schröder conjugacy $F(H(X)) = H(\mu X)$ and linearizer $\Phi(F(X)) = \mu \Phi(X)$ predicates over commutative rings.
- `PowerSeries.IsFormalSchroederConj.isFormalSchroederLin_substInvOfIsUnit`, `PowerSeries.IsFormalSchroederLin.isFormalSchroederConj_substInvOfIsUnit`, `PowerSeries.exists_isFormalSchroederConj_iff_exists_isFormalSchroederLin`: compositional-inverse equivalence between normalized formal Schröder conjugacies and linearizers.
- `PowerSeries.not_exists_isFormalSchroederConj_resonant`, `PowerSeries.not_exists_isFormalSchroederLin_resonant`: resonant obstruction for $\mu X + X^{q + 1}$ when $\mu^q = 1$ over any nontrivial commutative ring.
- `PowerSeries.formalSchroederCoeff`, `PowerSeries.formalSchroederConj`, `PowerSeries.formalSchroederLin`, `PowerSeries.coeff_formalSchroederConj_of_two_le`, `PowerSeries.existsUnique_isFormalSchroederConj`, `PowerSeries.existsUnique_isFormalSchroederLin`: explicit recursive series and unique existence over fields for non-resonant nonzero multipliers.

**Sources**: [Milnor 2000](https://doi.org/10.1007/978-3-663-08092-3), *Dynamics in One Complex Variable*; [Carleson & Gamelin 1993](https://doi.org/10.1007/978-1-4612-4364-9), *Complex Dynamics*; [Siegel 1942](https://doi.org/10.2307/1968952), *Iteration of Analytic Functions*; [Abate 2010](https://doi.org/10.1007/978-3-642-13171-4_1), *Discrete Holomorphic Local Dynamical Systems*; [Yoccoz 2018](https://doi.org/10.24033/ast.306), *Petits diviseurs en dimension 1*


### Explicit Diophantine and Cremer Multiplier Witnesses

`PaperLib.Dynamics.LocalHolomorphicDynamics.BrjunoMultiplier.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LocalHolomorphicDynamics/BrjunoMultiplier/Witnesses.lean) · 21 public theorems · 5 definitions · 439 lines

This module constructs explicit unimodular witnesses separating the Diophantine–Brjuno–Cremer small-divisor hierarchy over $\mathbb{C}$: the $(1, 1)$-Diophantine (hence Brjuno) quadratic-irrational multiplier $\exp(2\pi\mathrm{i}\sqrt{2})$, and the super-exponentially approximable Liouville–Cremer multipliers $\exp(2\pi\mathrm{i}\theta_d)$ for every degree $d \ge 2$.

**Main declarations**

- `Dynamics.sqrtTwoMultiplier`, `Dynamics.isDiophantineMultiplierWith_sqrtTwoMultiplier`, `Dynamics.isDiophantineMultiplier_sqrtTwoMultiplier`, `Dynamics.isBrjunoMultiplier_sqrtTwoMultiplier`: explicit $(1, 1)$-Diophantine and Brjuno multiplier $\exp(2\pi\mathrm{i}\sqrt{2})$.
- `Dynamics.cremerDenom`, `Dynamics.cremerAngle`, `Dynamics.cremerMultiplier`: super-exponentially growing denominator sequence $b_k$, Liouville–Cremer angle $\theta_d = \sum_{k=0}^\infty b_k^{-1}$, and unimodular multiplier $\exp(2\pi\mathrm{i}\theta_d)$.
- `Dynamics.summable_inv_cremerDenom`, `Dynamics.cremerMultiplier_pow_ne_one`, `Dynamics.isCremerMultiplier_cremerMultiplier`, `Dynamics.not_isBrjunoMultiplier_cremerMultiplier`, `Dynamics.not_isDiophantineMultiplier_cremerMultiplier`: proof that $\exp(2\pi\mathrm{i}\theta_d)$ is a degree-$d$ Cremer multiplier and hence neither Brjuno nor Diophantine.

**Sources**: [Milnor 2000](https://doi.org/10.1007/978-3-663-08092-3), *Dynamics in One Complex Variable*; [Carleson & Gamelin 1993](https://doi.org/10.1007/978-1-4612-4364-9), *Complex Dynamics*; [Cremer 1928](https://doi.org/10.1007/bf01451586), *Zum Zentrumproblem*; [Yoccoz 2018](https://doi.org/10.24033/ast.306), *Petits diviseurs en dimension 1*; [Marmi, Moussa & Yoccoz 1997](https://doi.org/10.1007/s002200050110), *The Brjuno Functions and Their Regularity Properties*


### Cremer's Periodic-Point Accumulation and Non-Linearizability Theorem

`PaperLib.Dynamics.LocalHolomorphicDynamics.CremerCycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LocalHolomorphicDynamics/CremerCycle.lean) · 34 public theorems · 1 definitions · 811 lines

When a complex polynomial $P \in \mathbb{C}[X]$ of degree $d \ge 2$ is monic and fixes the origin with a degree-$d$ Cremer multiplier $\mu = P'(0)$, small-divisor powers $\lVert \mu^q - 1 \rVert < \varepsilon^{d^q - 1}$ force the $q$-th composition iterate $P^{[q]}$ to have nontrivial periodic points accumulating at $0$. Because no local analytic rotation disk with an irrationally indifferent multiplier can contain periodic points other than its center, the origin admits neither a local analytic rotation disk nor a normalized Koenigs linearizer and lies in the Julia set $\mathcal{J}(P)$. Moreover, although $P$ possesses unique normalized formal Schröder conjugacy and linearizer power series in $\mathbb{C}\llbracket X \rrbracket$, both formal series have convergence radius $0$ (in sharp contrast to both the Brjuno/Diophantine Siegel regime and the linear rotation $z \mapsto \lambda_2 z$).

**Main declarations**

- `Dynamics.IsCremerMultiplier.two_le`, `norm_eq_one`, `ne_zero`, `pow_ne_one`, `exists_pow_sub_one_lt`, `anti_degree`, `not_isCremerMultiplier_zero`, `not_isCremerMultiplier_one`: projection API, degree antitonicity, and low-degree guards.
- `Dynamics.IsCremerMultiplier.isIrrationallyIndifferentFixedPt_eval_zero`, `exists_isPeriodicPt_lt`, `not_exists_isLocalRotationDisk_eval_zero`, `not_exists_isKoenigsLinearizer_eval_zero`, `zero_mem_juliaSet_eval`: **Cremer's theorem** (periodic-point accumulation, non-linearizability, $0 \in \mathcal{J}(P)$).
- `Dynamics.IsCremerMultiplier.existsUnique_isFormalSchroederConj_coe`, `existsUnique_isFormalSchroederLin_coe`, `exists_isLocalRotationDisk_evalAt_of_isFormalSchroederConj`, `isKoenigsLinearizer_evalAt_of_isFormalSchroederLin`, `Dynamics.IsCremerMultiplier.radius_formalSchroederConj_eq_zero`, `Dynamics.IsCremerMultiplier.radius_formalSchroederLin_eq_zero`: unique formal Schröder conjugacy and linearizer series, analytic bridges, and **Cremer radius-$0$ divergence** for monic degree-$d$ Cremer polynomials.
- `Dynamics.isIrrationallyIndifferentFixedPt_cremerMultiplier_two_quadratic_zero`, `exists_isPeriodicPt_lt_cremerMultiplier_two_quadratic`, `not_exists_isLocalRotationDisk_cremerMultiplier_two_quadratic_zero`, `not_exists_isKoenigsLinearizer_cremerMultiplier_two_quadratic_zero`, `zero_mem_juliaSet_cremerMultiplier_two_quadratic`, `radius_formalSchroederConj_cremerMultiplier_two_quadratic_eq_zero`, `radius_formalSchroederLin_cremerMultiplier_two_quadratic_eq_zero`: quadratic Cremer specialization for $q_{\lambda_2}(z) = \lambda_2 z + z^2$ at $0$.
- `Dynamics.isIrrationallyIndifferentFixedPt_cremerMultiplier_two_mul_zero`, `isLocalRotationDisk_cremerMultiplier_two_mul_id_zero_one`, `isKoenigsLinearizer_cremerMultiplier_two_mul_id_zero`, `zero_mem_fatouSet_cremerMultiplier_two_mul`, `formalSchroederConj_cremerMultiplier_two_mul_eq_X`, `radius_formalSchroederConj_cremerMultiplier_two_mul_eq_top`, `formalSchroederLin_cremerMultiplier_two_mul_eq_X`, `radius_formalSchroederLin_cremerMultiplier_two_mul_eq_top`: linear contrast $z \mapsto \lambda_2 z$ showing $d \ge 2$ is essential for radius-$0$ divergence.

**Sources**: [Milnor 2000](https://doi.org/10.1007/978-3-663-08092-3), *Dynamics in One Complex Variable*; [Carleson & Gamelin 1993](https://doi.org/10.1007/978-1-4612-4364-9), *Complex Dynamics*; [Cremer 1928](https://doi.org/10.1007/bf01451586), *Zum Zentrumproblem*; [Pérez-Marco 1997](https://doi.org/10.1007/bf02392745), *Fixed points and circle maps*; [Pérez-Marco 1995](https://doi.org/10.1007/bf01245175), *Non linearizable holomorphic dynamics having an uncountable number of symmetries*


### The Holomorphic Fixed-Point Index and Global Residue Relations

`PaperLib.Dynamics.LocalHolomorphicDynamics.HolomorphicIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LocalHolomorphicDynamics/HolomorphicIndex.lean) · 42 public theorems · 3 definitions · 1,107 lines

At an isolated fixed point $z_0 \in \mathbb{C}$ of a holomorphic germ $f \colon \mathbb{C} \to \mathbb{C}$, the meromorphic differential $(z - f(z))^{-1}\,\mathrm{d}z$ carries the holomorphic fixed-point index $\iota(f, z_0) = \mathrm{Res}_{z = z_0}((z - f(z))^{-1})$. This module develops the local and global theory of $\iota(f, z_0)$:

- isolated holomorphic fixed points, punctured isolation, finite positive contact order, and small circle integral representations via Cauchy's residue theorem;
- evaluation $\iota(f, z_0) = (1 - f'(z_0))^{-1}$ at simple fixed points ($f'(z_0) \ne 1$), specialization $\iota(f, z_0) = 1$ at superattracting fixed points, the real-part identity for $(1 - w)^{-1}$, and the real-part trichotomy around $1 / 2$ characterizing attracting, indifferent, and repelling fixed points;
- parabolic residue formulas $\iota(f, z_0) = a_3 / a_2^2$ for multiplicity-$2$ jets and $\iota(f, z_0) = \beta$ for prepared multiplicity-$(\nu + 1)$ normal-form jets;
- local biholomorphic conjugacy invariance $\iota(g, \varphi(z_0)) = \iota(f, z_0)$ across all isolated holomorphic fixed points (including parabolic fixed points of arbitrary multiplicity) via small-shift morsification;
- the global polynomial fixed-point formula $\sum_{z \in \mathrm{Fix}(P)} \iota(P, z) = 0$ for $\deg(P) \ge 2$, its simple-fixed-point specialization, the fixed-point dichotomy (every complex polynomial of degree at least $2$ has either a repelling fixed point or a fixed point of multiplier $1$), and quadratic/cubic witnesses.

**Main declarations**

- `Dynamics.IsIsolatedHolomorphicFixedPt`, `Dynamics.holomorphicFixedPtIndex`: isolated holomorphic fixed points and the residue invariant $\iota(f, z_0)$.
- `Dynamics.IsIsolatedHolomorphicFixedPt.eventually_eq_circleIntegral`, `Dynamics.holomorphicFixedPtIndex_of_deriv_ne_one`, `Dynamics.IsSuperattractingFixedPt.holomorphicFixedPtIndex_eq_one`: contour integral representation and simple/superattracting index formulas.
- `Complex.re_inv_one_sub`, `Dynamics.isAttractingFixedPt_iff_one_half_lt_re_holomorphicFixedPtIndex`, `Dynamics.isIndifferentFixedPt_iff_re_holomorphicFixedPtIndex_eq_one_half`, `Dynamics.isRepellingFixedPt_iff_re_holomorphicFixedPtIndex_lt_one_half`: multiplier real-part identity and dynamical trichotomy.
- `Dynamics.holomorphicFixedPtIndex_of_parabolic_jet_two`, `Dynamics.holomorphicFixedPtIndex_of_parabolic_normalForm`: parabolic residue formulas.
- `Dynamics.IsIsolatedHolomorphicFixedPt.of_eventuallyEq_comp`, `Dynamics.holomorphicFixedPtIndex_eq_of_eventuallyEq_comp`: local biholomorphic conjugacy invariance.
- `Polynomial.fixedPointFinset`, `Polynomial.sum_holomorphicFixedPtIndex_fixedPointFinset_eq_zero`, `Polynomial.card_fixedPointFinset_eq_natDegree`, `Polynomial.sum_inv_one_sub_derivative_fixedPointFinset_eq_zero`, `Polynomial.exists_isRepellingFixedPt_or_isFixedPt_and_derivative_eq_one`: global polynomial residue formula and fixed-point dichotomy.

**Sources**: [Milnor 2000](https://doi.org/10.1007/978-3-663-08092-3), *Dynamics in One Complex Variable*; [Beardon 1991](https://doi.org/10.1007/978-1-4612-4422-6), *Iteration of Rational Functions: Complex Analytic Dynamical Systems*; [Abate 2010](https://doi.org/10.1007/978-3-642-13171-4_1), *Discrete Holomorphic Local Dynamical Systems*; [Blanchard 1984](https://doi.org/10.1090/s0273-0979-1984-15240-6), *Complex analytic dynamics on the Riemann sphere*


### Leau–Fatou Attracting and Repelling Petals

`PaperLib.Dynamics.LocalHolomorphicDynamics.ParabolicPetal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LocalHolomorphicDynamics/ParabolicPetal.lean) · 4 public theorems · 0 definitions · 640 lines

When a holomorphic germ $f \colon \mathbb{C} \to \mathbb{C}$ has parabolic petal number $\nu \ge 1$ at a fixed point $z_0 \in \mathbb{C}$ with local cofactor $g$ ($g(z_0) = a \ne 0$), sectorial power-log inversion conjugates $f$ on attracting directions to an asymptotic unit translation on a right half-plane, pulling back half-plane Abel–Fatou coordinates to disjoint nonempty open attracting and repelling Leau–Fatou petals $\mathcal{P}_+, \mathcal{P}_- \subseteq \mathbb{C}$ accumulating at $z_0$ with Écalle–Fatou orbit asymptotics $n \nu a (f^{[n]}(z) - z_0)^\nu \to -1$.

**Main declarations**

- `Dynamics.HasParabolicPetalNumber.exists_attracting_and_repelling_petals`: full Leau–Fatou petal theorem constructing disjoint attracting and repelling petals $\mathcal{P}_+, \mathcal{P}_-$ with Abel–Fatou coordinates $\varphi_+, \varphi_-$, an analytic local inverse $f_{\mathrm{inv}}$ fixing $z_0$, and Écalle–Fatou orbit asymptotics on $\mathcal{P}_+$.
- `Dynamics.HasParabolicPetalNumber.exists_attracting_petal`, `Dynamics.HasParabolicPetalNumber.exists_repelling_petal`: convenience projections extracting the attracting petal $\mathcal{P}_+$ and the repelling petal $\mathcal{P}_-$.
- `Dynamics.exists_attracting_and_repelling_petals_add_pow_zero`: concrete petal witness for the canonical parabolic polynomial $z \mapsto z + z^{\nu + 1}$ ($\nu \ge 1$) at $0 \in \mathbb{C}$.

**Sources**: [Milnor 2000](https://doi.org/10.1007/978-3-663-08092-3), *Dynamics in One Complex Variable*; [Carleson & Gamelin 1993](https://doi.org/10.1007/978-1-4612-4364-9), *Complex Dynamics*; [Abate 2010](https://doi.org/10.1007/978-3-642-13171-4_1), *Discrete Holomorphic Local Dynamical Systems*; [Blanchard 1984](https://doi.org/10.1090/s0273-0979-1984-15240-6), *Complex analytic dynamics on the Riemann sphere*


### The Holomorphic Fixed-Point Index on the Riemann Sphere and Julia's Lemma

`PaperLib.Dynamics.LocalHolomorphicDynamics.RationalFixedPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LocalHolomorphicDynamics/RationalFixedPoint.lean) · 48 public theorems · 5 definitions · 1,323 lines

Flags: 1 formalization caveat

This module extends `Dynamics.holomorphicFixedPtIndex` from complex polynomials to rational functions $R \in \mathbb{C}(X)$ acting as holomorphic endomorphisms $f \colon \widehat{\mathbb{C}} \to \widehat{\mathbb{C}}$ of the Riemann sphere `OnePoint ℂ` via `TauCeti.RiemannSurface.MeromorphicFunction.ratFuncEquiv`, under standard Lean axioms.

**Main declarations**

- `RatFunc.sphereDegree`, `RatFunc.finiteFixedPoints`, `RatFunc.sphereFixedPoints`: projective degree, finite fixed-point finset, and Riemann sphere fixed-point finset.
- `Dynamics.sphereMultiplier`, `Dynamics.rationalFixedPtIndex`: multiplier and holomorphic fixed-point index on `OnePoint ℂ` at finite points and at $\infty$.
- `Dynamics.sum_rationalFixedPtIndex_eq_one`: the global rational fixed-point index formula $\sum_{x \in \mathrm{Fix}(R)} \iota(R, x) = 1$ for every $R \ne X$.
- `Dynamics.card_sphereFixedPoints_eq_sphereDegree_add_one`: cardinality $\deg(R) + 1$ when all fixed points are simple and $\deg(R) \ge 2$.
- `Dynamics.exists_isRepellingFixedPt_or_multiplier_eq_one_of_ratFunc`: Julia's lemma (1918), showing every rational map of degree at least $2$ has a fixed point on `OnePoint ℂ` that is either repelling ($\lVert \mu \rVert > 1$) or has multiplier $1$, together with its affine specialization.

**Sources**: [Milnor 2000](https://doi.org/10.1007/978-3-663-08092-3), *Dynamics in One Complex Variable*; [Beardon 1991](https://doi.org/10.1007/978-1-4612-4422-6), *Iteration of Rational Functions: Complex Analytic Dynamical Systems*; [Blanchard 1984](https://doi.org/10.1090/s0273-0979-1984-15240-6), *Complex analytic dynamics on the Riemann sphere*; [Ljubich 1983](https://doi.org/10.1017/s0143385700002030), *Entropy properties of rational endomorphisms of the Riemann sphere*; [Ritt 1920](https://doi.org/10.1090/s0002-9947-1920-1501149-6), *On the Iteration of Rational Functions*


### Real-Analytic Local Normal Forms and Parabolic Obstructions

`PaperLib.Dynamics.LocalHolomorphicDynamics.RealNormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LocalHolomorphicDynamics/RealNormalForm.lean) · 64 public theorems · 5 definitions · 1,316 lines

Flags: 1 formalization caveat

Near a fixed point $x_0 \in \mathbb{R}$ of a one-dimensional real-analytic germ $f \colon \mathbb{R} \to \mathbb{R}$, complexification and Schwarz reflection descend the complex hyperbolic Koenigs linearization and superattracting Böttcher monomialization normal forms to the real line. At a parabolic fixed point $f(0) = 0$, $f'(0) = 1$, the cubic jet invariant $I_3(g) := g'''(0) / 6 - (g''(0) / 2)^2$ transforms by $(\alpha'(0))^2$ under local $C^3$ conjugacy and vanishes on every fractional-linear transformation regular at the origin, obstructing local $C^3$-conjugacy of parabolic polynomial germs such as $x \mapsto x - x^2$ and $x \mapsto x - x^3$ (and their iterates) to real Möbius maps.

**Main declarations**

- **Complexification & Schwarz reflection**: `Dynamics.analyticAt_star_comp_star`, `Dynamics.deriv_star_comp_star`, `Dynamics.analyticAt_conj_star`, `Dynamics.eventuallyEq_of_eventually_real_univariate`, `Dynamics.exists_complexification_real`, `Dynamics.deriv_complexification_eq`, `Dynamics.analyticOrderAt_eq_of_eventuallyEq_ofReal`, `Dynamics.analyticOrderAt_complexification_eq`, `Dynamics.analyticAt_re_ofReal_of_analyticAt`.
- **Real Koenigs linearization**: `Dynamics.IsRealKoenigsLinearizer`, `Dynamics.IsRealKoenigsLinearizer.eventuallyEq`, `Dynamics.exists_isRealKoenigsLinearizer`, `Dynamics.exists_realAnalytic_linear_conj_of_abs_deriv_ne`, `Dynamics.not_isRealKoenigsLinearizer_of_deriv_eq_zero`.
- **Real Böttcher coordinates**: `Dynamics.IsRealBoettcherCoord`, `Dynamics.IsRealBoettcherCoord.deriv_eq_zero`, `Dynamics.IsRealBoettcherCoord.eventuallyEq_iff_deriv_eq`, `Dynamics.exists_isRealBoettcherCoord_of_cofactor`, `Dynamics.exists_isRealBoettcherCoord`, `Dynamics.exists_realAnalytic_monomial_conj_of_deriv_eq_zero`.
- **Parabolic cubic invariant & obstruction**: `Dynamics.fracLinear1D`, `Dynamics.parabolicCubicInvariant`, `Dynamics.parabolicCubicInvariant_div_one_add_mul`, `Dynamics.parabolicCubicInvariant_conj`, `Dynamics.parabolicCubicInvariant_eq_zero_of_conj_fracLinear`, `Dynamics.parabolicCubicInvariant_eq_zero_of_conj_fracLinear_general`.
- **Concrete witnesses**: `Dynamics.exists_isRealKoenigsLinearizer_half_mul_add_sq`, `Dynamics.isRealKoenigsLinearizer_neg_two_mul`, `Dynamics.not_exists_isRealKoenigsLinearizer_sq`, `Dynamics.isRealBoettcherCoord_id_sq`, `Dynamics.exists_isRealBoettcherCoord_neg_sq_add_cube`, `Dynamics.not_exists_isRealBoettcherCoord_half_mul`, `Dynamics.parabolicCubicInvariant_sub_sq_iterate_two`, `Dynamics.not_exists_conj_fracLinear_sub_sq_iterate_two`, `Dynamics.parabolicCubicInvariant_sub_cube_iterate`, `Dynamics.parabolicCubicInvariant_sub_cube_iterate_two`, `Dynamics.not_exists_conj_fracLinear_sub_cube_iterate`, `Dynamics.not_exists_conj_fracLinear_sub_cube_iterate_two`, `Dynamics.parabolicCubicInvariant_div_one_add`.

**Sources**: [Milnor 2000](https://doi.org/10.1007/978-3-663-08092-3), *Dynamics in One Complex Variable*; [de Melo & van Strien 1993](https://doi.org/10.1007/978-3-642-78043-1), *One-Dimensional Dynamics*; [Abate 2010](https://doi.org/10.1007/978-3-642-13171-4_1), *Discrete Holomorphic Local Dynamical Systems*; [Blanchard 1984](https://doi.org/10.1090/s0273-0979-1984-15240-6), *Complex analytic dynamics on the Riemann sphere*


### Bochner–Montel Characterization of Indifferent Holomorphic Linearization and Siegel Disks

`PaperLib.Dynamics.LocalHolomorphicDynamics.SiegelDisk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LocalHolomorphicDynamics/SiegelDisk.lean) · 47 public theorems · 2 definitions · 751 lines

This module formalizes Bochner's Cesàro averaging operators along rescaled forward orbits, normalized local analytic rotation disks (Siegel disks), and the Bochner–Montel characterization of indifferent holomorphic linearization over `ℂ`: for an analytic germ `f` at an indifferent fixed point `z₀`, normalized Koenigs linearizability, existence of a local rotation disk, existence of a bounded `f`-invariant open neighborhood, and uniform iterate boundedness on a ball around `z₀` are equivalent (and equivalent to `z₀ ∈ fatouSet f` when `f` is entire).

**Main declarations**

- `Dynamics.bochnerCesaroApprox`: Bochner's `N`-th Cesàro average `(N : ℂ)⁻¹ * ∑ k ∈ Finset.range N, (deriv f z₀)⁻¹ ^ k * (f^[k] z - z₀)`.
- `Dynamics.differentiableOn_bochnerCesaroApprox`, `Dynamics.deriv_bochnerCesaroApprox_self`, `Dynamics.norm_bochnerCesaroApprox_le`, `Dynamics.bochnerCesaroApprox_comp_sub_mul`: holomorphicity, unit derivative normalization at a fixed point, uniform `L^∞` stability under unimodular multipliers, and exact `O(1 / N)` Schröder telescoping identity.
- `Dynamics.IsLocalRotationDisk`: normalized local analytic rotation disk `ψ` of radius `r₀ > 0` conjugating `w ↦ deriv f z₀ * w` to `f` around `z₀`.
- `Dynamics.IsLocalRotationDisk.iterate_apply`, `Dynamics.IsLocalRotationDisk.isOpen_image_ball`, `Dynamics.IsLocalRotationDisk.eq_of_isPeriodicPt_mem_image`: iterated rotation conjugacy, open mapping openness of sub-disk images, and periodic-cycle exclusion inside a rotation disk when `deriv f z₀ ^ q ≠ 1`.
- `Dynamics.IsIndifferentFixedPt.tfae_linearizable`, `Dynamics.IsIndifferentFixedPt.exists_isKoenigsLinearizer_iff_exists_isLocalRotationDisk`, `Dynamics.IsIndifferentFixedPt.exists_isKoenigsLinearizer_iff_exists_bounded_invariant_open`, `Dynamics.IsIndifferentFixedPt.exists_isKoenigsLinearizer_iff_exists_ball_iterate_bounded`: 4-way Bochner–Montel equivalence and named pairwise characterizations.
- `Dynamics.IsIndifferentFixedPt.exists_isKoenigsLinearizer_iff_mem_fatouSet`, `Dynamics.IsIndifferentFixedPt.not_exists_isKoenigsLinearizer_iff_mem_juliaSet`, `Dynamics.IsIndifferentFixedPt.tfae_linearizable_entire`: entire Fatou/Julia characterizations and 5-way equivalence.
- `Dynamics.isLocalRotationDisk_mul_I_id_zero_one`, `Dynamics.isKoenigsLinearizer_mul_I_id_zero`, `Dynamics.zero_mem_fatouSet_mul_I`, `Dynamics.not_exists_isKoenigsLinearizer_add_sq_zero`, `Dynamics.not_exists_isLocalRotationDisk_add_sq_zero`, `Dynamics.zero_mem_juliaSet_add_sq`: domain-authentic positive (`z ↦ Complex.I * z`) and negative (`z ↦ z + z ^ 2`) witnesses at `0`.

**Sources**: [Milnor 2000](https://doi.org/10.1007/978-3-663-08092-3), *Dynamics in One Complex Variable*; [Branner & Fagella 2014](https://doi.org/10.1017/cbo9781107337602), *Quasiconformal Surgery in Holomorphic Dynamics*; [Siegel 1942](https://doi.org/10.2307/1968952), *Iteration of Analytic Functions*; [McMullen 1998](https://doi.org/10.1007/bf02392901), *Self-similarity of Siegel disks and Hausdorff dimension of Julia sets*; [Petersen & Zakeri 2004](https://doi.org/10.4007/annals.2004.159.1), *On the Julia set of a typical quadratic polynomial with a Siegel disk*; [Avila, Buff & Chéritat 2004](https://doi.org/10.1007/bf02392549), *Siegel disks with smooth boundaries*


### Siegel–Brjuno Analytic Linearization Theorem

`PaperLib.Dynamics.LocalHolomorphicDynamics.SiegelLinearization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LocalHolomorphicDynamics/SiegelLinearization.lean) · 18 public theorems · 0 definitions · 724 lines

This module formalizes the **Siegel–Brjuno analytic linearization theorem** for one-dimensional holomorphic germs over `ℂ`. Given an analytic germ `f : ℂ → ℂ` fixing `z₀ ∈ ℂ` whose multiplier `λ = deriv f z₀` satisfies the Brjuno small-divisor condition `Dynamics.IsBrjunoMultiplier` (and in particular whenever `λ` satisfies `Dynamics.IsDiophantineMultiplier` or `Dynamics.IsDiophantineMultiplierWith`), the unique normalized formal Schröder conjugacy power series `PowerSeries.formalSchroederConj` converges on an open disc around `0`, producing a normalized local analytic rotation disk (Siegel disk) `Dynamics.IsLocalRotationDisk` and a normalized Koenigs linearizer `Dynamics.IsKoenigsLinearizer` at `z₀` (and `z₀ ∈ fatouSet f` when `f` is entire).

**Main declarations**

- `Dynamics.smallDivisorMin_eq_seqMinScale`: identification of `Dynamics.smallDivisorMin μ m` with `Dynamics.seqMinScale (fun r ↦ ‖μ ^ r - 1‖) m` for all `m : ℕ`.
- `Dynamics.IsBrjunoMultiplier.exists_pow_bound_norm_coeff_formalSchroederConj`: exponential growth bound `‖coeff n (formalSchroederConj F μ)‖ ≤ M ^ n` (`n ≥ 1`) when `μ` is Brjuno and `‖coeff k F‖ ≤ 1` for `k ≥ 2`.
- `Dynamics.IsBrjunoMultiplier.isIrrationallyIndifferentFixedPt`, `Dynamics.IsBrjunoMultiplier.exists_isLocalRotationDisk`, `Dynamics.IsBrjunoMultiplier.exists_isKoenigsLinearizer`, `Dynamics.IsBrjunoMultiplier.mem_fatouSet`: Siegel–Brjuno analytic linearization theorem for Brjuno multipliers.
- `Dynamics.IsDiophantineMultiplierWith.isIrrationallyIndifferentFixedPt`, `Dynamics.IsDiophantineMultiplierWith.exists_isLocalRotationDisk`, `Dynamics.IsDiophantineMultiplierWith.exists_isKoenigsLinearizer`, `Dynamics.IsDiophantineMultiplierWith.mem_fatouSet`, `Dynamics.IsDiophantineMultiplier.isIrrationallyIndifferentFixedPt`, `Dynamics.IsDiophantineMultiplier.exists_isLocalRotationDisk`, `Dynamics.IsDiophantineMultiplier.exists_isKoenigsLinearizer`, `Dynamics.IsDiophantineMultiplier.mem_fatouSet`: Siegel's Diophantine analytic linearization theorem.
- `Dynamics.isIrrationallyIndifferentFixedPt_sqrtTwoMultiplier_quadratic_zero`, `Dynamics.exists_isLocalRotationDisk_sqrtTwoMultiplier_quadratic_zero`, `Dynamics.exists_isKoenigsLinearizer_sqrtTwoMultiplier_quadratic_zero`, `Dynamics.zero_mem_fatouSet_sqrtTwoMultiplier_quadratic`: positive nonlinear quadratic witness `z ↦ sqrtTwoMultiplier * z + z ^ 2` at `0`.

**Sources**: [Milnor 2000](https://doi.org/10.1007/978-3-663-08092-3), *Dynamics in One Complex Variable*; [Carleson & Gamelin 1993](https://doi.org/10.1007/978-1-4612-4364-9), *Complex Dynamics*; [Siegel 1942](https://doi.org/10.2307/1968952), *Iteration of Analytic Functions*; [Bryuno 1969](https://doi.org/10.1007/bf01146416), *An analytic form of differential equations*; [Yoccoz 2018](https://doi.org/10.24033/ast.306), *Petits diviseurs en dimension 1*


