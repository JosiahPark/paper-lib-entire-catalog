# Gaussian Discrepancy

Area `PaperLib.Probability.GaussianDiscrepancy` of DeepMind's PaperLib: 17 modules, 255 public theorems, 120 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BakryLedoux` | 3 | Multivariate Bakry–Ledoux Functional Gaussian Isoperimetric Inequality |
| `BoundaryRounding` | 16 | Separation Oracles, Boundary Rounding, and the Löwner–John Half-Ball Step |
| `CubeProjection` | 11 | Nearest-Cube Gaussian Projection on Full Spaces, Subspaces, and Translates |
| `EllipsoidRounding` | 4 | Oracle-Only Central-Cut Ellipsoid Projection onto Convex Bodies in the Cube |
| `EntropyCubeDistance` | 15 | Inactive-Constraint Convex Minimization, Binary Entropy, and Cube Distance |
| `GaussianScaling` | 33 | Symmetric Gaussian Strips, Subspace Restriction, and Coordinate Scaling |
| `IsoperimetricProfile` | 37 | Standard Gaussian Isoperimetric Profile, Bobkov's Inequality, and Bakry–Ledoux Inequality |
| `Isoperimetry` | 13 | Borell–Sudakov–Tsirelson Gaussian Isoperimetry and Distance-from-Body Concentration |
| `LinearPullback` | 8 | Gaussian Linear-Combination Pullbacks, Norm-Expanding Subspaces, and Gluskin–Giannopoulos |
| `MollifiedDistance` | 1 | Smooth Distance Mollification and Subinterval Gaussian Isoperimetric Step |
| `OracleColoring` | 10 | Polynomial-Query $O_\alpha(1)$-Blowup Shrinking-Body Coloring and Spencer's Theorem |
| `OracleLogColoring` | 25 | Multi-Round Seed Tape, Adaptive Subspace Round Engine, and $O(\log n)$-Blowup Coloring |
| `OracleProjection` | 25 | Uniform-Budget Separation-Oracle Cube Projection, Translated Maps, and Vector Balancing |
| `OracleTranslated` | 12 | General-$\varepsilon$ Uniform Polynomial-Query Cube and Translated Projections |
| `QuantizedBoost` | 18 | Quantized and Block-Boosted Single-Round Translated Oracle Step |
| `SubspaceColoring` | 19 | Iterated Axis-Parallel Subspace Coloring, Spencer's Theorem, and Vector Balancing |
| `TranslatedProjection` | 5 | Unconditional Nearest-Cube Existence and Translated Convex-Body Projections |

### Multivariate Bakry–Ledoux Functional Gaussian Isoperimetric Inequality

`PaperLib.Probability.GaussianDiscrepancy.BakryLedoux` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianDiscrepancy/BakryLedoux.lean) · 3 public theorems · 4 definitions · 777 lines

Building on the one-dimensional inequality in `PaperLib.Probability.GaussianDiscrepancy.IsoperimetricProfile`, this module proves the multivariate Bakry–Ledoux functional Gaussian isoperimetric inequality on `EuclideanSpace ℝ (Fin n)` and on arbitrary finite-dimensional real inner product spaces $E$:

**Main declarations**

- `ProbabilityTheory.gaussianIsoperimetricProfile_integral_euclideanSpace_le`: multivariate Bakry–Ledoux functional inequality on `EuclideanSpace ℝ (Fin n)`.
- `ProbabilityTheory.gaussianIsoperimetricProfile_integral_stdGaussian_le`: multivariate Bakry–Ledoux functional inequality on any finite-dimensional real inner product space $E$.

**Sources**: [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Bakry & Ledoux 1996](https://doi.org/10.1007/s002220050026), *Lévy-Gromov's isoperimetric inequality for an infinite dimensional diffusion generator*; [Bobkov 1997](https://doi.org/10.1214/aop/1024404285), *An isoperimetric inequality on the discrete cube, and an elementary proof of the isoperimetric inequality in Gauss space*


### Separation Oracles, Boundary Rounding, and the Löwner–John Half-Ball Step

`PaperLib.Probability.GaussianDiscrepancy.BoundaryRounding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianDiscrepancy/BoundaryRounding.lean) · 16 public theorems · 8 definitions · 772 lines

Building on `PaperLib.Probability.GaussianDiscrepancy.CubeProjection`, this module formalizes three convex-optimization and rounding components for constructive Gaussian discrepancy minimization:

1. **Separation oracles (`ProbabilityTheory.SeparationOracle`, `ProbabilityTheory.canonicalSeparationOracle`, `ProbabilityTheory.polytopeSeparationOracle`)**: abstract separation oracle interface for a set $K \subseteq \mathbb{R}^n$ (closed under positive scaling and nonvanishing diagonal pullbacks), together with the canonical Hilbert-projection oracle for any nonempty closed convex set and an explicit constraint-scanning oracle for symmetric-slab polytopes $\bigcap_{i \in I} \{|\langle v_i, x \rangle| \le \lambda_i\}$.
2. **Coordinate boundary rounding and Minkowski-gauge perturbation (`ProbabilityTheory.roundCoord`, `ProbabilityTheory.roundNearCube`, `ProbabilityTheory.gauge_roundNearCube_le`, `ProbabilityTheory.roundNearCube_mem_of_shrunk`)**: snaps near-$\pm 1$ coordinates within accuracy $\eta \in (0, 1)$ to $\pm 1$, preserves all $\pm 1$ coordinates of $y^*$, bounds $\mathrm{gauge}_K(\bar y) \le 1 + (n + 1) \eta / r$, and proves exact membership $\bar y \in K \cap [-1, 1]^n$ when $y^* \in (1 - (n + 1)\eta / r) K \cap [-1, 1]^n$.
3. **Löwner–John half-ball step (`ProbabilityTheory.lownerJohnHalfBallEquiv`, `ProbabilityTheory.lownerJohnHalfBallEquiv_encloses`, `ProbabilityTheory.det_lownerJohnHalfBallEquiv_le`)**: explicit rank-one linear equivalence $M_u$ enclosing the unit half-ball $\{z \in \overline{B}(0, 1) : \langle u, z \rangle \le 0\}$ around $-(n + 1)^{-1} u$ for $n \ge 2$, with determinant contraction $0 < \det M_u \le \exp(-1 / (2(n + 1)))$.

**Main declarations**

- `ProbabilityTheory.SeparationOracle`, `ProbabilityTheory.canonicalSeparationOracle`, `ProbabilityTheory.polytopeSeparationOracle`: separation oracle interface and canonical instances.
- `ProbabilityTheory.roundCoord`, `ProbabilityTheory.roundNearCube`, `ProbabilityTheory.roundNearCube_mem_stdCube`, `ProbabilityTheory.tightCubeCoords_subset_roundNearCube`, `ProbabilityTheory.gauge_roundNearCube_le`, `ProbabilityTheory.roundNearCube_mem_of_shrunk`: boundary rounding and Minkowski-gauge error analysis.
- `ProbabilityTheory.lownerJohnHalfBallEquiv`, `ProbabilityTheory.lownerJohnHalfBallEquiv_encloses`, `ProbabilityTheory.det_lownerJohnHalfBallEquiv_le`: Löwner–John half-ball rank-one update, half-ball enclosure, and exponential determinant contraction $0 < \det M_u \le \exp(-1 / (2(n + 1)))$.

**Sources**: [Chazelle 2000](https://doi.org/10.1017/cbo9780511626371), *The Discrepancy Method*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Lovett & Meka 2015](https://doi.org/10.1137/130929400), *Constructive Discrepancy Minimization by Walking on the Edges*; [Banaszczyk 1998](https://doi.org/10.1002/(sici)1098-2418(199807)12:4<351::aid-rsa3>3.0.co;2-s), *Balancing vectors and Gaussian measures of n-dimensional convex bodies*; [Dadush, Garg, Lovett & Nikolov 2016](https://doi.org/10.4230/lipics.approx-random.2016.28), *Towards a Constructive Version of Banaszczyk's Vector Balancing Theorem*


### Nearest-Cube Gaussian Projection on Full Spaces, Subspaces, and Translates

`PaperLib.Probability.GaussianDiscrepancy.CubeProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianDiscrepancy/CubeProjection.lean) · 11 public theorems · 3 definitions · 813 lines

Flags: 1 formalization caveat

Building on `PaperLib.Probability.GaussianDiscrepancy.EntropyCubeDistance`, this module proves Rothvoss's nearest-cube Gaussian projection theorems on $\mathbb{R}^n$, low-codimension subspaces $H \subseteq \mathbb{R}^n$, and translated bodies $c + K$ with $c \in (-1, 1)^n$:

1. **Euclidean cube-body projection (`ProbabilityTheory.nearestCubePoint`, `ProbabilityTheory.tightCubeCoords`)**: unique nearest-point projection onto $K \cap [-1, 1]^n$, $1$-Lipschitz continuity, and inactive-constraint reduction showing $\mathrm{dist}(x^*, [-1, 1]^n) \le \mathrm{dist}(x^*, K(I^*(x^*)))$ where $K(I) = K \cap \{z : \forall i \in I, |z_i| \le 1\}$.
2. **Full-space nearest-cube projection (`ProbabilityTheory.stdGaussian_tightCubeCoords_ge`)**: for $0 < \varepsilon \le 1 / 9000$ and $\gamma_n(K) \ge e^{-\delta(\varepsilon) n}$, at least $\varepsilon n$ coordinates of $y^*(x^*)$ lie in $\{-1, 1\}$ with probability $\ge 1 - e^{-n / 800} - e^{-\delta(\varepsilon) n}$.
3. **Low-codimension subspace nearest-cube projection (`ProbabilityTheory.stdGaussian_subspace_tightCubeCoords_ge`)**: extends the projection theorem to subspaces $H \subseteq \mathbb{R}^n$ of codimension $\le 2\delta n$ for $0 < \varepsilon \le 1 / 60000$.

**Main declarations**

- `ProbabilityTheory.nearestCubePoint`, `ProbabilityTheory.tightCubeCoords`, `ProbabilityTheory.cubeFaceSlab`: nearest-point projection onto $K \cap [-1, 1]^n$, tight $\pm 1$ coordinate finset, and partial-slab intersection $K(I)$.
- `ProbabilityTheory.stdGaussian_tightCubeCoords_ge`: full-space nearest-cube Gaussian projection theorem ($\varepsilon \le 1 / 9000$).
- `ProbabilityTheory.stdGaussian_subspace_tightCubeCoords_ge`: subspace nearest-cube Gaussian projection theorem ($\varepsilon \le 1 / 60000$).

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Chazelle 2000](https://doi.org/10.1017/cbo9780511626371), *The Discrepancy Method*; [Lovett & Meka 2015](https://doi.org/10.1137/130929400), *Constructive Discrepancy Minimization by Walking on the Edges*; [Gluskin 1989](https://doi.org/10.1070/sm1989v064n01abeh003295), *Extremal Properties of Orthogonal Parallelepipeds and Their Applications to the Geometry of Banach Spaces*; [Dadush, Garg, Lovett & Nikolov 2016](https://doi.org/10.4230/lipics.approx-random.2016.28), *Towards a Constructive Version of Banaszczyk's Vector Balancing Theorem*


### Oracle-Only Central-Cut Ellipsoid Projection onto Convex Bodies in the Cube

`PaperLib.Probability.GaussianDiscrepancy.EllipsoidRounding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianDiscrepancy/EllipsoidRounding.lean) · 4 public theorems · 9 definitions · 941 lines

Flags: 1 formalization caveat

Building on `PaperLib.Probability.GaussianDiscrepancy.BoundaryRounding`, this module implements and proves the correctness and polynomial query bound of the oracle-only central-cut ellipsoid method (`ProbabilityTheory.ellipsoidNearestCube`, `ProbabilityTheory.ellipsoidQueryCount`, `ProbabilityTheory.ellipsoidNearestCube_spec`) for computing an $\eta$-approximate Euclidean projection onto $K \cap [-1, 1]^n$ using solely separation-oracle queries `orc.query`.

**Main declarations**

- `ProbabilityTheory.ellipsoidQueryBudget`: polynomial separation-oracle query bound $O\bigl(n^2 (\log n + \log(1 / \eta) + \log R + \log(1 / r))\bigr)$.
- `ProbabilityTheory.ellipsoidNearestCubeRun`, `ProbabilityTheory.ellipsoidNearestCube`, `ProbabilityTheory.ellipsoidQueryCount`: oracle-only central-cut ellipsoid method (with 1D bisection base case) and exact query counter.
- `ProbabilityTheory.ellipsoidNearestCube_spec`: membership $\tilde y \in K \cap [-1, 1]^n$, projection accuracy $\|\tilde y - y^*(x^*)\|_2 \le \eta$, and polynomial query bound.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Chazelle 2000](https://doi.org/10.1017/cbo9780511626371), *The Discrepancy Method*; [Lovett & Meka 2015](https://doi.org/10.1137/130929400), *Constructive Discrepancy Minimization by Walking on the Edges*; [Dadush, Garg, Lovett & Nikolov 2016](https://doi.org/10.4230/lipics.approx-random.2016.28), *Towards a Constructive Version of Banaszczyk's Vector Balancing Theorem*


### Inactive-Constraint Convex Minimization, Binary Entropy, and Cube Distance

`PaperLib.Probability.GaussianDiscrepancy.EntropyCubeDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianDiscrepancy/EntropyCubeDistance.lean) · 15 public theorems · 3 definitions · 642 lines

Flags: 2 formalization caveats

This module provides the optimization, combinatorial, and sub-Gaussian building blocks for nearest-cube Gaussian discrepancy minimization:

1. **Inactive-constraint removal (`Convex.isMinOn_of_isMinOn_inter_of_mem_interior`, `StrictConvexOn.isMinOn_of_isMinOn_inter_of_mem_interior`)**: if $x_0 \in P \cap \mathrm{int}(Q)$ minimizes a convex (or strictly convex) objective $g$ on $P \cap Q$, then $x_0$ minimizes $g$ on $P$.
2. **Binary entropy subset bounds (`ProbabilityTheory.binEntropy`, `ProbabilityTheory.rothvossDelta`, `ProbabilityTheory.card_filter_card_le_le_two_rpow_binEntropy`, `ProbabilityTheory.two_rpow_binEntropy_le_exp`)**: $|\{I \subseteq [n] : |I| \le \varepsilon n\}| \le 2^{h(\varepsilon) n} \le e^{\frac{3}{2}\varepsilon \log_2(1/\varepsilon) n}$ for $0 < \varepsilon \le 1 / 2$.
3. **Gaussian distance concentration from $[-1, 1]^n$ (`ProbabilityTheory.stdCube`, `ProbabilityTheory.stdGaussian_infDist_stdCube_lt_le`)**: $\gamma_n(\{x : \mathrm{dist}(x, [-1, 1]^n) < \frac{1}{5}\sqrt{n}\}) \le e^{-n / 31250}$ for all $n \in \mathbb{N}$.

**Main declarations**

- `Convex.isMinOn_of_isMinOn_inter_of_mem_interior`, `StrictConvexOn.isMinOn_of_isMinOn_inter_of_mem_interior`: inactive-constraint removal for convex minimization.
- `ProbabilityTheory.binEntropy`, `ProbabilityTheory.rothvossDelta`, `ProbabilityTheory.card_filter_card_le_le_two_rpow_binEntropy`, `ProbabilityTheory.two_rpow_binEntropy_le_exp`, `ProbabilityTheory.card_filter_card_le_le_exp_rothvossDelta`: binary entropy combinatorial tail bounds.
- `ProbabilityTheory.stdCube`, `ProbabilityTheory.stdGaussian_infDist_stdCube_lt_le`: standard hypercube $[-1, 1]^n$ and Gaussian distance concentration.

**Sources**: [Chazelle 2000](https://doi.org/10.1017/cbo9780511626371), *The Discrepancy Method*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Spencer 1985](https://doi.org/10.1090/s0002-9947-1985-0784009-0), *Six Standard Deviations Suffice*; [Gluskin 1989](https://doi.org/10.1070/sm1989v064n01abeh003295), *Extremal Properties of Orthogonal Parallelepipeds and Their Applications to the Geometry of Banach Spaces*


### Symmetric Gaussian Strips, Subspace Restriction, and Coordinate Scaling

`PaperLib.Probability.GaussianDiscrepancy.GaussianScaling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianDiscrepancy/GaussianScaling.lean) · 33 public theorems · 5 definitions · 937 lines

This module develops the convex-geometric Gaussian measure toolkit underlying constructive discrepancy minimization:

1. **Symmetric Gaussian strips and inscribed balls (`ProbabilityTheory.gaussianSymStripMass`, `ProbabilityTheory.gaussianStrip`)**: symmetric strip mass $\Phi_{\mathrm{sym}}(r) = \gamma_1([-r, r])$, Gaussian tail bounds $\Phi_{\mathrm{sym}}(r) \ge 1 - e^{-r^2/2}$, $\Phi_{\mathrm{sym}}(r) \ge \exp(-2 e^{-r^2/2})$ for $r \ge 1$, $\Phi_{\mathrm{sym}}(1) \ge e^{-1/2}$, $\Phi_{\mathrm{sym}}(r) < r$ for $r > 0$, Šidák–Khatri single-strip and multi-slab polytope lower bounds, and the inscribed ball and Minkowski gauge bounds $\overline{B}(0, r) \subseteq K$ and $\mathrm{gauge}_K(z) \le \|z\| / r$ whenever $\gamma_E(K) \ge r > 0$.
2. **Prékopa–Leindler slice monotonicity and subspace restriction (`ProbabilityTheory.stdGaussian_subspace_slice_symm_and_mono`, `ProbabilityTheory.stdGaussian_subspace_preimage_ge`)**: for every linear subspace $H \subseteq E$ and measurable origin-symmetric convex set $K \subseteq E$, fiber measures $f(u) = \gamma_H(\{w \in H : u + w \in K\})$ ($u \in H^\perp$) are even and radially nonincreasing, so $\gamma_H(K \cap H) \ge \gamma_E(K)$.
3. **Directional and multi-coordinate Gaussian scaling (`ProbabilityTheory.stdGaussian_dirScale_preimage_ge`, `ProbabilityTheory.stdGaussian_coordScale_preimage_ge`, `ProbabilityTheory.stdGaussian_diagScale_preimage_ge`)**: scaling $K$ along one or all coordinates changes its Gaussian measure by at least $\prod_i \max(1, |\lambda_i|)^{-1}$.

**Main declarations**

- `ProbabilityTheory.gaussianSymStripMass`, `ProbabilityTheory.gaussianStrip`: 1D symmetric strip mass $\gamma_1([-r, r])$ and symmetric affine strip $\{x \in E : |\langle v, x \rangle| \le \lambda\}$.
- `ProbabilityTheory.stdGaussian_real_inter_gaussianStrip_ge`, `ProbabilityTheory.stdGaussian_real_polytope_ge`: Šidák–Khatri single-strip and multi-slab polytope Gaussian measure lower bounds.
- `ProbabilityTheory.closedBall_subset_of_stdGaussian_real_ge`, `ProbabilityTheory.gauge_le_norm_div_of_stdGaussian_real_ge`: inscribed Euclidean ball and Minkowski gauge bound for symmetric convex bodies of Gaussian measure $\ge r$.
- `ProbabilityTheory.stdGaussian_subspace_preimage_ge`: subspace restriction monotonicity $\gamma_H(K \cap H) \ge \gamma_E(K)$.
- `ProbabilityTheory.stdGaussian_coordScale_preimage_ge`, `ProbabilityTheory.stdGaussian_diagScale_preimage_ge`: single- and multi-coordinate Gaussian scaling inequalities.

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*; [Banaszczyk 1998](https://doi.org/10.1002/(sici)1098-2418(199807)12:4<351::aid-rsa3>3.0.co;2-s), *Balancing vectors and Gaussian measures of n-dimensional convex bodies*; [Gluskin 1989](https://doi.org/10.1070/sm1989v064n01abeh003295), *Extremal Properties of Orthogonal Parallelepipeds and Their Applications to the Geometry of Banach Spaces*; [Ball 1993](https://doi.org/10.1007/bf02573986), *The reverse isoperimetric problem for Gaussian measure*


### Standard Gaussian Isoperimetric Profile, Bobkov's Inequality, and Bakry–Ledoux Inequality

`PaperLib.Probability.GaussianDiscrepancy.IsoperimetricProfile` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianDiscrepancy/IsoperimetricProfile.lean) · 37 public theorems · 6 definitions · 1,479 lines

Flags: 1 formalization caveat

This module defines the standard Gaussian isoperimetric profile $I(p) = \varphi(\Phi^{-1}(p))$ on $(0, 1)$ (extended by $0$ outside), proves its closed-form formula, symmetry, ODE $I(p)\,I''(p) = -1$, two-sided logarithmic bounds, global continuity, concavity, and Lipschitz bounds, and proves Bobkov's two-point inequality and maximality theorem as well as the one-dimensional Bakry–Ledoux functional Gaussian isoperimetric inequality under standard Lean axioms.

**Main definitions**

- `ProbabilityTheory.gaussianIsoperimetricProfile`: standard Gaussian isoperimetric profile $I(p) = \varphi(\Phi^{-1}(p))$ on $(0, 1)$ and $0$ outside $(0, 1)$.

**Main results**

- `ProbabilityTheory.gaussianIsoperimetricProfile_eq_exp_erfInv`, `ProbabilityTheory.gaussianIsoperimetricProfile_one_sub`, `ProbabilityTheory.gaussianQ_neg_stdNormalQuantile`: closed-form formula, symmetry, and tail bridge.
- `ProbabilityTheory.hasDerivAt_gaussianIsoperimetricProfile`, `ProbabilityTheory.mul_iteratedDeriv_two_gaussianIsoperimetricProfile`, `ProbabilityTheory.continuous_gaussianIsoperimetricProfile`, `ProbabilityTheory.concaveOn_gaussianIsoperimetricProfile`, `ProbabilityTheory.abs_gaussianIsoperimetricProfile_sub_le`: ODE $I(p)\,I''(p) = -1$, continuity, concavity on $[0, 1]$, and compact-subinterval Lipschitz bounds.
- `ProbabilityTheory.half_mul_min_sqrt_log_le_gaussianIsoperimetricProfile`, `ProbabilityTheory.gaussianIsoperimetricProfile_le_two_sqrt_two_mul_min_sqrt_log`: two-sided logarithmic bounds on $[0, 1]$.
- `ProbabilityTheory.gaussianIsoperimetricProfile_midpoint_le`, `ProbabilityTheory.le_gaussianIsoperimetricProfile_of_two_point`: Bobkov's two-point inequality and maximality theorem.
- `ProbabilityTheory.gaussianIsoperimetricProfile_integral_gaussianReal_le`: one-dimensional Bakry–Ledoux functional Gaussian isoperimetric inequality.

**Sources**: [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Borell 1975](https://doi.org/10.1007/bf01425510), *The Brunn-Minkowski inequality in Gauss space*; [Bobkov 1997](https://doi.org/10.1214/aop/1024404285), *An isoperimetric inequality on the discrete cube, and an elementary proof of the isoperimetric inequality in Gauss space*; [Ledoux 1998](https://doi.org/10.1007/978-3-0348-8829-5_12), *A Short Proof of the Gaussian Isoperimetric Inequality*; [Bakry & Ledoux 1996](https://doi.org/10.1007/s002220050026), *Lévy-Gromov's isoperimetric inequality for an infinite dimensional diffusion generator*


### Borell–Sudakov–Tsirelson Gaussian Isoperimetry and Distance-from-Body Concentration

`PaperLib.Probability.GaussianDiscrepancy.Isoperimetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianDiscrepancy/Isoperimetry.lean) · 13 public theorems · 1 definitions · 636 lines

Building on `PaperLib.Probability.GaussianDiscrepancy.MollifiedDistance`, this module proves the Borell–Sudakov–Tsirelson Gaussian isoperimetric inequality on arbitrary finite-dimensional real inner product spaces and derives quantitative Gaussian distance-from-body tail bounds:

1. **Affine halfspaces (`ProbabilityTheory.gaussianHalfspace`)**: Gaussian measure $\gamma_E(\{x : \langle v, x \rangle \le t\}) = \Phi(t)$ for unit vectors $v$, and exact closed metric thickening $H(v, t)_\delta = H(v, t + \delta)$ for $\delta \ge 0$.
2. **Borell–Sudakov–Tsirelson Gaussian isoperimetric inequality (`ProbabilityTheory.stdGaussian_cthickening_ge_cdf`, `ProbabilityTheory.stdGaussian_cthickening_ge_of_halfspace`)**: for every Borel-measurable set $K \subseteq E$ and $\delta \ge 0$, $\gamma_E(K_\delta) \ge \Phi(\Phi^{-1}(\gamma_E(K)) + \delta)$ when $0 < \gamma_E(K) < 1$, and $\gamma_E(K_\delta) \ge \gamma_E(H_\delta)$ whenever $H = H(v, \lambda)$ is an affine halfspace with $\gamma_E(K) \ge \gamma_E(H)$.
3. **Distance-from-body Gaussian tail bound (`ProbabilityTheory.stdGaussian_cthickening_three_sqrt_ge`, `ProbabilityTheory.stdGaussian_cthickening_three_mul_ge`)**: whenever $\gamma_E(K) \ge e^{-t^2}$ with $t \ge 0$, $\gamma_E(K_{3t}) \ge 1 - e^{-t^2}$; in particular, if $\gamma_E(K) \ge e^{-\delta s}$ with $\delta, s \ge 0$, then $\gamma_E(K_{3\sqrt{\delta s}}) \ge 1 - e^{-\delta s}$.

**Main declarations**

- `ProbabilityTheory.gaussianHalfspace`: closed affine halfspace $\{x \in E : \langle v, x \rangle \le \lambda\}$.
- `ProbabilityTheory.stdGaussian_cthickening_ge_cdf`: CDF-quantile Borell–Sudakov–Tsirelson inequality $\gamma_E(K_\delta) \ge \Phi(\Phi^{-1}(\gamma_E(K)) + \delta)$.
- `ProbabilityTheory.stdGaussian_cthickening_ge_of_halfspace`: halfspace-comparison Borell–Sudakov–Tsirelson theorem $\gamma_E(K) \ge \gamma_E(H) \implies \gamma_E(K_\delta) \ge \gamma_E(H_\delta)$.
- `ProbabilityTheory.stdGaussian_cthickening_three_mul_ge`, `ProbabilityTheory.stdGaussian_cthickening_three_sqrt_ge`: quantitative $3\sqrt{\delta s}$ distance-from-body concentration bound.
- `ProbabilityTheory.exists_gaussianHalfspace_cthickening_eq`: `[Nontrivial]` halfspace optimality witness.

**Sources**: [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Borell 1975](https://doi.org/10.1007/bf01425510), *The Brunn-Minkowski inequality in Gauss space*; [Bobkov 1997](https://doi.org/10.1214/aop/1024404285), *An isoperimetric inequality on the discrete cube, and an elementary proof of the isoperimetric inequality in Gauss space*


### Gaussian Linear-Combination Pullbacks, Norm-Expanding Subspaces, and Gluskin–Giannopoulos

`PaperLib.Probability.GaussianDiscrepancy.LinearPullback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianDiscrepancy/LinearPullback.lean) · 8 public theorems · 2 definitions · 861 lines

Building on `PaperLib.Probability.GaussianDiscrepancy.GaussianScaling`, this module establishes:

1. **Spectral Gaussian linear-map pullback (`ProbabilityTheory.stdGaussian_contraction_preimage_ge`, `ProbabilityTheory.stdGaussian_subspace_linearImage_ge`, `ProbabilityTheory.stdGaussian_linearCombo_preimage_ge`)**: diagonalizing $L \circ L^\dagger$ on the target inner product space yields both the contraction preimage inequality $\gamma_W(L^{-1}(K_0)) \ge \gamma_H(K_0)$ (hence norm-expanding subspace monotonicity $\gamma_{F(H)}(F(K \cap H)) \ge \gamma_H(K \cap H)$) and Rothvoss's linear-combination pullback bound $\gamma_m(\{x \in \mathbb{R}^m : \sum_{i=1}^m x_i v_i \in K\}) \ge \gamma_E(K) \exp(-\sum_{i=1}^m \|v_i\|^2) \ge \gamma_E(K) e^{-\beta m}$.
2. **Symmetric Gaussian shift lower bound and Gluskin–Giannopoulos partial-sign theorem (`ProbabilityTheory.stdGaussian_vadd_ge_exp_neg_norm_sq_div_two`, `ProbabilityTheory.exists_partialSignVector_mem_two_smul`)**: combining the symmetric-body shift inequality $\gamma_E(w + K) \ge e^{-\|w\|^2 / 2} \gamma_E(K)$, tangent-line Jensen averaging on the hypercube, and McDiarmid antipodal concentration yields a partial sign vector $y \in \{-1, 0, 1\}^m$ with $|\mathrm{supp}(y)| \ge m / 2$ and $\sum_{i=1}^m y_i v_i \in 2 K$ whenever $\gamma_E(K) \ge e^{-\delta m}$, $\|v_i\| \le \delta$, and $0 < \delta \le 1 / 9$.

**Main declarations**

- `ProbabilityTheory.stdGaussian_contraction_preimage_ge`, `ProbabilityTheory.stdGaussian_subspace_linearImage_ge`: Gaussian measure monotonicity under linear contractions and norm-expanding subspace maps.
- `ProbabilityTheory.linearComboCLM`, `ProbabilityTheory.stdGaussian_linearCombo_preimage_ge_exp_sum`, `ProbabilityTheory.stdGaussian_linearCombo_preimage_ge`: Gaussian measure of linear-combination pullbacks $Q = \{x \in \mathbb{R}^m : \sum_{i=1}^m x_i v_i \in K\}$.
- `ProbabilityTheory.stdGaussian_vadd_ge_exp_neg_norm_sq_div_two`: symmetric Gaussian shift lower bound $\gamma_E(w + K) \ge e^{-\|w\|^2 / 2} \gamma_E(K)$.
- `ProbabilityTheory.exists_partialSignVector_mem_two_smul`: Gluskin–Giannopoulos partial-sign pigeonhole theorem.

**Sources**: [Chazelle 2000](https://doi.org/10.1017/cbo9780511626371), *The Discrepancy Method*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Banaszczyk 1998](https://doi.org/10.1002/(sici)1098-2418(199807)12:4<351::aid-rsa3>3.0.co;2-s), *Balancing vectors and Gaussian measures of n-dimensional convex bodies*; [Spencer 1985](https://doi.org/10.1090/s0002-9947-1985-0784009-0), *Six Standard Deviations Suffice*


### Smooth Distance Mollification and Subinterval Gaussian Isoperimetric Step

`PaperLib.Probability.GaussianDiscrepancy.MollifiedDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianDiscrepancy/MollifiedDistance.lean) · 1 public theorems · 5 definitions · 777 lines

This module bridges the smooth functional Bakry–Ledoux inequality in `PaperLib.Probability.GaussianDiscrepancy.BakryLedoux` to non-smooth closed metric thickenings $K_\tau = \mathrm{cthickening}\,\tau\,K$ in $\mathbb{R}^n$ via $C^3$ log-sum-exp distance mollification (`softMinDist`) composed with compact-transition $C^3$ monotone ramps (`smoothRamp1D`), proving the subinterval difference inequality `ProbabilityTheory.stdGaussian_cthickening_subinterval_le`.

**Main declarations**

- `ProbabilityTheory.stdGaussian_cthickening_subinterval_le`: subinterval Gaussian isoperimetric difference inequality $(\beta - \alpha)\min(I(P(\alpha)), I(P(\beta))) \le (1 + (\beta - \alpha)(2\pi)^{-1/2})(P(\beta) - P(\alpha))$ for $P(\tau) = \gamma_n(K_\tau)$.

**Sources**: [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Borell 1975](https://doi.org/10.1007/bf01425510), *The Brunn-Minkowski inequality in Gauss space*; [Nesterov & Spokoiny 2015](https://doi.org/10.1007/s10208-015-9296-2), *Random Gradient-Free Minimization of Convex Functions*


### Polynomial-Query $O_\alpha(1)$-Blowup Shrinking-Body Coloring and Spencer's Theorem

`PaperLib.Probability.GaussianDiscrepancy.OracleColoring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianDiscrepancy/OracleColoring.lean) · 10 public theorems · 8 definitions · 685 lines

Building on `PaperLib.Probability.GaussianDiscrepancy.OracleLogColoring`, this module proves constructive randomized polynomial-query theorems for constant-blowup shrinking-body full colorings and Spencer's $O(\sqrt{n})$ set-system discrepancy bound:

1. **Oracle-only $O_\alpha(1)$-blowup shrinking-body coloring (`ProbabilityTheory.oracleConstColoring_spec`, `ProbabilityTheory.oracleConstColoring_all_spec`)**: deterministically outputs a point in $(c_\alpha \cdot K) \cap [-1, 1]^n$ within `oracleColoringQueryBudget n` ($O(n^3 \log n \log \log n)$) oracle queries for every seed tape, and produces a full sign vector $y \in \{-1, 1\}^n$ with probability $\ge 3 / 4$.
2. **Constructive Spencer $O(\sqrt{n})$ set-system discrepancy coloring (`ProbabilityTheory.spencerPolytopeOracle`, `ProbabilityTheory.oracleSpencerColoring`, `ProbabilityTheory.oracleSpencerColoring_spec`)**: combines `polytopeSeparationOracle` on `spencerPolytope S` with `oracleConstColoring (1 / 5)`.

**Main declarations**

- `ProbabilityTheory.oracleConstColoringRun`, `ProbabilityTheory.oracleConstColoring`, `ProbabilityTheory.oracleConstColoringQueries`, `ProbabilityTheory.oracleConstColoring_spec`, `ProbabilityTheory.oracleConstColoring_all_spec`: constructive $O_\alpha(1)$-blowup full colorings (both nonzero-subspace and all-subspaces formulations).
- `ProbabilityTheory.spencerPolytopeOracle`, `ProbabilityTheory.oracleSpencerColoring`, `ProbabilityTheory.oracleSpencerColoringQueries`, `ProbabilityTheory.oracleSpencerColoring_spec`: constructive Spencer $O(\sqrt{n})$ coloring.

**Sources**: [Chazelle 2000](https://doi.org/10.1017/cbo9780511626371), *The Discrepancy Method*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Lovett & Meka 2015](https://doi.org/10.1137/130929400), *Constructive Discrepancy Minimization by Walking on the Edges*; [Spencer 1985](https://doi.org/10.1090/s0002-9947-1985-0784009-0), *Six Standard Deviations Suffice*; [Dadush, Garg, Lovett & Nikolov 2016](https://doi.org/10.4230/lipics.approx-random.2016.28), *Towards a Constructive Version of Banaszczyk's Vector Balancing Theorem*


### Multi-Round Seed Tape, Adaptive Subspace Round Engine, and $O(\log n)$-Blowup Coloring

`PaperLib.Probability.GaussianDiscrepancy.OracleLogColoring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianDiscrepancy/OracleLogColoring.lean) · 25 public theorems · 17 definitions · 890 lines

Building on `PaperLib.Probability.GaussianDiscrepancy.QuantizedBoost`, this module formalizes the multi-round product-Gaussian seed space, discrete Markov union bound, and polynomial-query $O(\log n)$-blowup full coloring algorithm:

1. **Product Gaussian seed tape (`ProbabilityTheory.ColoringTape`, `ProbabilityTheory.coloringTapeMeasure`, `ProbabilityTheory.discrete_markov_fail_measure_le`)**: $T = \mathrm{logColoringSteps}\,n$ rounds of $L = \lceil \log_2(4 T) \rceil + 1$ quantized trials with overall failure probability $\le T \cdot (1 / 2)^L \le 1 / 4$ for arbitrary separation oracles.
2. **Oracle-only $O(\log n)$-blowup full coloring (`ProbabilityTheory.oracleLogColoring`, `ProbabilityTheory.oracleLogColoring_spec`)**: deterministically outputs a point in $T \cdot K \cap [-1, 1]^n$ within `oracleColoringQueryBudget n` queries for every tape, and produces a full sign vector $y \in \{-1, 1\}^n$ with probability $\ge 3 / 4$.

**Main declarations**

- `ProbabilityTheory.seedDim`, `ProbabilityTheory.coloringTrials`, `ProbabilityTheory.ColoringTape`, `ProbabilityTheory.coloringTapeMeasure`, `ProbabilityTheory.singleRoundOracleBudget`, `ProbabilityTheory.oracleColoringQueryBudget`: multi-round Gaussian seed space and $O(n^3 \log n \log \log n)$ query budget.
- `ProbabilityTheory.runGood`, `ProbabilityTheory.discrete_markov_fail_measure_le`, `ProbabilityTheory.axisOracleRound`, `ProbabilityTheory.axisOracleRound_spec`: adaptive discrete Markov union-bound engine and single-round subspace coloring step.
- `ProbabilityTheory.oracleLogColoring`, `ProbabilityTheory.oracleLogColoringQueries`, `ProbabilityTheory.oracleLogColoring_spec`: constructive $O(\log n)$-blowup full coloring.

**Sources**: [Chazelle 2000](https://doi.org/10.1017/cbo9780511626371), *The Discrepancy Method*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Lovett & Meka 2015](https://doi.org/10.1137/130929400), *Constructive Discrepancy Minimization by Walking on the Edges*; [Banaszczyk 1998](https://doi.org/10.1002/(sici)1098-2418(199807)12:4<351::aid-rsa3>3.0.co;2-s), *Balancing vectors and Gaussian measures of n-dimensional convex bodies*; [Dadush, Garg, Lovett & Nikolov 2016](https://doi.org/10.4230/lipics.approx-random.2016.28), *Towards a Constructive Version of Banaszczyk's Vector Balancing Theorem*


### Uniform-Budget Separation-Oracle Cube Projection, Translated Maps, and Vector Balancing

`PaperLib.Probability.GaussianDiscrepancy.OracleProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianDiscrepancy/OracleProjection.lean) · 25 public theorems · 16 definitions · 908 lines

Building on `PaperLib.Probability.GaussianDiscrepancy.SubspaceColoring`, this module develops uniform polynomial-query separation-oracle algorithms and explicit high-probability projection maps:

1. **Gaussian Euclidean norm-cap tail bounds (`ProbabilityTheory.stdGaussian_norm_gt_four_sqrt_le`, `ProbabilityTheory.stdGaussian_norm_gt_sixteen_fifths_sqrt_le`)**: via Royen's inequality on $[-1, 1]^n$ and Gaussian isoperimetry, $\gamma_n(\{\|x^*\|_2 > \frac{16}{5}\sqrt{n}\}) \le e^{-n / 2}$ and $\gamma_n(\{\|x^*\|_2 > 4\sqrt{n}\}) \le e^{-n / 2}$.
2. **Explicit translated subspace and full-space projection map (`ProbabilityTheory.translatedNearestCubePoint`, `ProbabilityTheory.stdGaussian_translated_subspace_tightCubeCoords_ge`)**: coordinate stretching by $(1 - |c_i|)^{-1}$ composed with deterministic sign mirroring produces $y(x^*) \in (c + K) \cap [-1, 1]^n$ fixing $\ge (\varepsilon / 2) n$ coordinates with probability $\ge 1 - e^{-n / 800} - 2 e^{-\delta(\varepsilon) n}$.
3. **Uniform $O(n^3)$-query separation-oracle cube projection and vector balancing (`ProbabilityTheory.oracleCubePoint`, `ProbabilityTheory.oracleCubeQueryBudget`, `ProbabilityTheory.oracleCubePoint_spec`, `ProbabilityTheory.oracleVectorBalancingPoint_spec`)**: norm truncation $\|x^*\|_2 \le 4\sqrt{n}$ yields a worst-case query bound $55 (n + 1)^3$ independent of $x^*$.

**Main declarations**

- `ProbabilityTheory.stdGaussian_norm_gt_sixteen_fifths_sqrt_le`, `ProbabilityTheory.stdGaussian_norm_gt_four_sqrt_le`: Gaussian Euclidean norm tail bounds.
- `ProbabilityTheory.mirrorSignChoice`, `ProbabilityTheory.translatedShrinkVec`, `ProbabilityTheory.translatedCubeLift`, `ProbabilityTheory.translatedNearestCubePoint`, `ProbabilityTheory.stdGaussian_translated_subspace_tightCubeCoords_ge`: explicit high-probability translated subspace cube projection.
- `ProbabilityTheory.oracleCubePoint`, `ProbabilityTheory.oracleCubeQueryCount`, `ProbabilityTheory.oracleCubeQueryBudget`, `ProbabilityTheory.oracleCubeQueryBudget_le_poly`, `ProbabilityTheory.oracleCubePoint_spec`: uniform polynomial-query cube projection.
- `ProbabilityTheory.oracleVectorBalancingPoint`, `ProbabilityTheory.oracleVectorBalancingQueryCount`, `ProbabilityTheory.oracleVectorBalancingPoint_spec`: uniform polynomial-query vector balancing.

**Sources**: [Chazelle 2000](https://doi.org/10.1017/cbo9780511626371), *The Discrepancy Method*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Lovett & Meka 2015](https://doi.org/10.1137/130929400), *Constructive Discrepancy Minimization by Walking on the Edges*; [Gluskin 1989](https://doi.org/10.1070/sm1989v064n01abeh003295), *Extremal Properties of Orthogonal Parallelepipeds and Their Applications to the Geometry of Banach Spaces*; [Dadush, Garg, Lovett & Nikolov 2016](https://doi.org/10.4230/lipics.approx-random.2016.28), *Towards a Constructive Version of Banaszczyk's Vector Balancing Theorem*


### General-$\varepsilon$ Uniform Polynomial-Query Cube and Translated Projections

`PaperLib.Probability.GaussianDiscrepancy.OracleTranslated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianDiscrepancy/OracleTranslated.lean) · 12 public theorems · 10 definitions · 569 lines

Building on `PaperLib.Probability.GaussianDiscrepancy.OracleProjection`, this module establishes uniform polynomial-query separation-oracle algorithms for arbitrary $0 < \varepsilon \le 1 / 9000$:

1. **General-$\varepsilon$ uniform polynomial-query cube projection (`ProbabilityTheory.oracleCubePointEps_spec`)**: for all $0 < \varepsilon \le 1 / 9000$ and $\gamma_n(K) \ge e^{-\delta(\varepsilon) n}$, shrinking $K$ by $(1 + \delta / 10000)^{-1}$ and truncating $\|x^*\|_2 \le 4\sqrt{n}$ preserves the $e^{-\delta(\varepsilon) n}$ slab union bound in uniform polynomial queries.
2. **Constructive translated full-space projection (`ProbabilityTheory.oracleTranslatedPointEps_spec`)**: for $c \in (-1, 1)^n$, pulling back the separation oracle along $F^{-1}$ and lifting via `translatedCubeLift` finds $y \in (c + K) \cap [-1, 1]^n$ fixing $\ge (\varepsilon / 2) n$ coordinates in uniform polynomial queries.

**Main declarations**

- `ProbabilityTheory.oracleCubePointEps`, `ProbabilityTheory.oracleCubeQueryCountEps`, `ProbabilityTheory.oracleCubeQueryBudgetEps`, `ProbabilityTheory.oracleCubePointEps_spec`: general-$\varepsilon$ uniform polynomial-query cube projection.
- `ProbabilityTheory.diagScaleQuery`, `ProbabilityTheory.oracleTranslatedPointEps`, `ProbabilityTheory.oracleTranslatedQueryCountEps`, `ProbabilityTheory.oracleTranslatedPointEps_spec`: constructive translated full-space projection.

**Sources**: [Chazelle 2000](https://doi.org/10.1017/cbo9780511626371), *The Discrepancy Method*; [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*; [Banaszczyk 1998](https://doi.org/10.1002/(sici)1098-2418(199807)12:4<351::aid-rsa3>3.0.co;2-s), *Balancing vectors and Gaussian measures of n-dimensional convex bodies*; [Lovett & Meka 2015](https://doi.org/10.1137/130929400), *Constructive Discrepancy Minimization by Walking on the Edges*; [Dadush, Garg, Lovett & Nikolov 2016](https://doi.org/10.4230/lipics.approx-random.2016.28), *Towards a Constructive Version of Banaszczyk's Vector Balancing Theorem*


### Quantized and Block-Boosted Single-Round Translated Oracle Step

`PaperLib.Probability.GaussianDiscrepancy.QuantizedBoost` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianDiscrepancy/QuantizedBoost.lean) · 18 public theorems · 13 definitions · 868 lines

Building on `PaperLib.Probability.GaussianDiscrepancy.OracleTranslated`, this module constructs a Borel-measurable quantized and dimension-boosted single-round translated projection step with uniform success probability $\ge 3 / 4$ for every dimension $m \ge 1$:

1. **Grid quantization (`ProbabilityTheory.quantizeVec`, `ProbabilityTheory.dequantizeVec`, `ProbabilityTheory.stdGaussian_quantized_oracleCubePoint_ge`)**: quantizing $x \in \mathbb{R}^M$ ($M \ge 24000$) to $\frac{1}{100}\mathbb{Z}^M$ perturbs Euclidean distances by at most $\frac{1}{100}\sqrt{M}$, preserving the $\ge \frac{3}{100}\sqrt{M}$ slab-thickening gap and factoring through a countable discrete space.
2. **Cartesian block boosting (`ProbabilityTheory.boostFactor`, `ProbabilityTheory.boostDim`, `ProbabilityTheory.boostedTranslatedStep`, `ProbabilityTheory.boostedTranslatedStep_spec`)**: replicates $K \subseteq \mathbb{R}^m$ across $B_m$ blocks ($B_m m \ge 24000$) so single-draw failure probability is at most $1 / 2$ uniformly for all $m \ge 1$ and arbitrary separation oracles.

**Main declarations**

- `ProbabilityTheory.quantizeVec`, `ProbabilityTheory.dequantizeVec`, `ProbabilityTheory.dequantizePrefix`, `ProbabilityTheory.stdGaussian_quantized_oracleCubePoint_ge`: $\frac{1}{100}$-grid quantization and high-dimension success probability $\ge 3 / 4$.
- `ProbabilityTheory.foldlMaxBy`, `ProbabilityTheory.boostFactor`, `ProbabilityTheory.boostDim`, `ProbabilityTheory.blockSlice`, `ProbabilityTheory.blockEmbed`, `ProbabilityTheory.blockBoostQuery`, `ProbabilityTheory.bestBlockPoint`: Cartesian block boosting and deterministic argmax block extraction.
- `ProbabilityTheory.boostedTranslatedStep`, `ProbabilityTheory.boostedTranslatedQueryBound`, `ProbabilityTheory.boostedTranslatedStep_spec`: uniform all-$m \ge 1$ single-draw step.

**Sources**: [Chazelle 2000](https://doi.org/10.1017/cbo9780511626371), *The Discrepancy Method*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Spencer 1985](https://doi.org/10.1090/s0002-9947-1985-0784009-0), *Six Standard Deviations Suffice*; [Gluskin 1989](https://doi.org/10.1070/sm1989v064n01abeh003295), *Extremal Properties of Orthogonal Parallelepipeds and Their Applications to the Geometry of Banach Spaces*; [Lovett & Meka 2015](https://doi.org/10.1137/130929400), *Constructive Discrepancy Minimization by Walking on the Edges*


### Iterated Axis-Parallel Subspace Coloring, Spencer's Theorem, and Vector Balancing

`PaperLib.Probability.GaussianDiscrepancy.SubspaceColoring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianDiscrepancy/SubspaceColoring.lean) · 19 public theorems · 7 definitions · 987 lines

Building on `PaperLib.Probability.GaussianDiscrepancy.TranslatedProjection` and `PaperLib.Probability.GaussianDiscrepancy.EllipsoidRounding`, this module establishes:

1. **Axis-parallel subspaces (`ProbabilityTheory.axisParallelSubspace`, `ProbabilityTheory.axisParallelEquiv`)**: isometric identification of $U_J = \{x \in \mathbb{R}^n : \forall i \in J,\, x_i = 0\}$ with $\mathbb{R}^{n - |J|}$.
2. **Iterated logarithmic-blowup and constant-blowup full colorings (`ProbabilityTheory.exists_signVector_mem_log_smul`, `ProbabilityTheory.exists_signVector_mem_const_smul`)**: turning translated cube projections on shrinking axis-parallel subspaces into full sign vectors $y \in \{-1, 1\}^n$ in $O(\log n) \cdot K$ or $c_\alpha \cdot K$.
3. **Constructive Spencer $O(\sqrt{n})$ set-system discrepancy and vector balancing (`ProbabilityTheory.exists_signVector_spencer_discrepancy_le`, `ProbabilityTheory.setDiscrepancy_le_spencerConst_mul_sqrt`, `ProbabilityTheory.SeparationOracle.linearCombo`, `ProbabilityTheory.exists_vectorBalancing_partialColoring`)**: $O(\sqrt{n})$ discrepancy for any $n$ sets on $n$ elements via $\alpha = 1 / 5$ shrinking-body Gaussian measure bounds, together with partial vector balancing via Gaussian linear pullbacks.

**Main declarations**

- `ProbabilityTheory.axisParallelSubspace`, `ProbabilityTheory.axisParallelEquiv`, `ProbabilityTheory.finrank_axisParallelSubspace`: axis-parallel subspaces and isometric coordinate equivalences.
- `ProbabilityTheory.logColoringSteps`, `ProbabilityTheory.exists_signVector_mem_log_smul`: $O(\log n)$-blowup iterated full sign coloring.
- `ProbabilityTheory.constColoringBlowup`, `ProbabilityTheory.exists_signVector_mem_const_smul`: $O_\alpha(1)$-blowup shrinking-body full sign coloring.
- `ProbabilityTheory.spencerPolytope`, `ProbabilityTheory.spencerConst`, `ProbabilityTheory.stdGaussian_axisParallel_spencerPolytope_ge`, `ProbabilityTheory.exists_signVector_spencer_discrepancy_le`, `ProbabilityTheory.setDiscrepancy_le_spencerConst_mul_sqrt`: Spencer's $O(\sqrt{n})$ discrepancy theorem via iterated Gaussian projection.
- `ProbabilityTheory.SeparationOracle.linearCombo`, `ProbabilityTheory.stdGaussian_vectorBalancing_pullback_ge`, `ProbabilityTheory.exists_vectorBalancing_partialColoring`: fractional partial vector balancing via Gaussian linear pullbacks.

**Sources**: [Chazelle 2000](https://doi.org/10.1017/cbo9780511626371), *The Discrepancy Method*; [Travaglini 2014](https://doi.org/10.1017/cbo9781107358379), *Number Theory, Fourier Analysis and Geometric Discrepancy*; [Spencer 1985](https://doi.org/10.1090/s0002-9947-1985-0784009-0), *Six Standard Deviations Suffice*; [Lovett & Meka 2015](https://doi.org/10.1137/130929400), *Constructive Discrepancy Minimization by Walking on the Edges*; [Gluskin 1989](https://doi.org/10.1070/sm1989v064n01abeh003295), *Extremal Properties of Orthogonal Parallelepipeds and Their Applications to the Geometry of Banach Spaces*


### Unconditional Nearest-Cube Existence and Translated Convex-Body Projections

`PaperLib.Probability.GaussianDiscrepancy.TranslatedProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianDiscrepancy/TranslatedProjection.lean) · 5 public theorems · 3 definitions · 799 lines

Building on `PaperLib.Probability.GaussianDiscrepancy.CubeProjection` and `PaperLib.Probability.GaussianDiscrepancy.LinearPullback`, this module establishes:

1. **Unconditional subspace and full-space nearest-cube existence for all $n \in \mathbb{N}$ (`ProbabilityTheory.exists_subspace_mem_inter_stdCube_tightCubeCoords_ge`, `ProbabilityTheory.exists_mem_inter_stdCube_tightCubeCoords_ge`)**: combines the high-probability Gaussian projection bounds in high dimension with iterated binary block doubling $(n, H, K) \mapsto (n + n, H \times H, K \times K)$ to eliminate all large-$n$ side conditions.
2. **Translated subspace and full-space cube-face projections (`ProbabilityTheory.exists_vadd_mem_inter_stdCube_tightCubeCoords_ge`, `ProbabilityTheory.exists_vadd_mem_inter_stdCube_tightCubeCoords_ge_of_finrank`, `ProbabilityTheory.exists_vadd_full_mem_inter_stdCube_tightCubeCoords_ge`)**: stretches coordinates by $(1 - |c_i|)^{-1} \ge 1$ around any interior cube center $c \in (-1, 1)^n$ and mirrors signs to find $y \in (c + K) \cap [-1, 1]^n$ with at least $(\varepsilon / 2) n$ coordinates in $\{-1, 1\}$.

**Main declarations**

- `ProbabilityTheory.exists_subspace_mem_inter_stdCube_tightCubeCoords_ge`: unconditional existence of $y \in K \cap [-1, 1]^n$ with $|I^*(y)| \ge \varepsilon n$ for $K \subseteq H$.
- `ProbabilityTheory.exists_mem_inter_stdCube_tightCubeCoords_ge`: unconditional full-space existence of $y \in K \cap [-1, 1]^n$ with $|I^*(y)| \ge \varepsilon n$.
- `ProbabilityTheory.exists_vadd_mem_inter_stdCube_tightCubeCoords_ge`, `ProbabilityTheory.exists_vadd_mem_inter_stdCube_tightCubeCoords_ge_of_finrank`: translated subspace projection.
- `ProbabilityTheory.exists_vadd_full_mem_inter_stdCube_tightCubeCoords_ge`: translated full-space projection.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*; [Banaszczyk 1998](https://doi.org/10.1002/(sici)1098-2418(199807)12:4<351::aid-rsa3>3.0.co;2-s), *Balancing vectors and Gaussian measures of n-dimensional convex bodies*; [Gluskin 1989](https://doi.org/10.1070/sm1989v064n01abeh003295), *Extremal Properties of Orthogonal Parallelepipeds and Their Applications to the Geometry of Banach Spaces*


