# High Rank Cone

Area `PaperLib.Dynamics.HighRankCone` of DeepMind's PaperLib: 6 modules, 252 public theorems, 45 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Cone` | 82 | Cones of Rank $k$, $k$-Solidity, Complementation, Probes, and Quadratic Cones |
| `Defs` | 68 | Smooth Cone-Monotone Flows, $k$-Exponential Separation, and $k$-Lyapunov Exponents |
| `ExponentialSeparation` | 29 | $k$-Exponential Separation, Stationary Regularity, Velocity Alignment, and Uniform Repulsion |
| `MonotoneFlow` | 32 | Regularity, Openness, Borel Measurability, and Collinearity for Cone-Monotone Flows |
| `QuadraticDominance` | 35 | Quadratic Lyapunov-Cone Inequalities, Matrix Inertia Congruence, and Strong Monotonicity |
| `StrongStableManifold` | 6 | Local Strong-Stable Graphs Along Exponential Separations |

### Cones of Rank $k$, $k$-Solidity, Complementation, Probes, and Quadratic Cones

`PaperLib.Dynamics.HighRankCone.Cone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HighRankCone/Cone.lean) · 82 public theorems · 12 definitions · 987 lines

This module develops the geometric and spectral-linear-algebraic foundations of Fusco–Oliva and Krasnosel'skiĭ cones of rank $k$ for monotone smooth dynamical systems:

- cones of rank $k$ (`Dynamics.IsKCone`), $k$-solid cones (`Dynamics.IsKSolid`), $k$-complemented cones (`Dynamics.IsComplementedCone`), punctured $k$-probes (`Dynamics.IsKProbe`), affine probe translates and balls (`Dynamics.probeTranslate`, `Dynamics.probeBall`), and pointwise and setwise cone orderings (`Dynamics.ConeOrdered`, `Dynamics.ConeStronglyOrdered`, `Dynamics.SetConeOrdered`, `Dynamics.SetConeStronglyOrdered`);
- structural properties of $k$-cones (`Dynamics.IsKCone.zero_mem`, `Dynamics.IsKCone.neg_mem`, `Dynamics.IsKCone.smul_mem_interior`, `Dynamics.IsKCone.le_finrank`), punctured-origin exclusion for $k < \dim_{\mathbb{R}} E$ (`Dynamics.IsKCone.zero_notMem_interior_of_lt`, `Dynamics.IsKCone.not_exists_submodule_subset_interior_of_lt`), full-rank rigidity (`Dynamics.isKCone_finrank_iff`, `Dynamics.isKSolid_univ`, `Dynamics.isComplementedCone_univ`), and Hausdorff separation of strongly cone-ordered points (`Dynamics.exists_disjoint_open_setConeStronglyOrdered`);
- symmetric quadratic cones $C^-(Q) = \{x \in \mathbb{R}^n \mid \langle x, Q x\rangle \le 0\}$ (`Dynamics.quadraticCone`) and the spectral signature theorem showing via the real spectral theorem and Grassmann's dimension formula that every nonsingular real symmetric $n \times n$ matrix $Q$ with $k$ strictly negative and $n - k$ strictly positive eigenvalues defines a $k$-complemented, $k$-solid cone of rank $k$ (`Dynamics.isKCone_quadraticCone`, `Dynamics.isKSolid_quadraticCone`, `Dynamics.isComplementedCone_quadraticCone`, `Dynamics.interior_quadraticCone_eq_of_lt`).

**Main declarations**

- `Dynamics.IsKCone`, `Dynamics.isKCone_iff_of_finiteDimensional`, `Dynamics.sSup_finrank_eq_of_isKCone`: Fusco–Oliva cones of rank $k$ and finite-dimensional supremum characterization.
- `Dynamics.IsKSolid`, `Dynamics.IsComplementedCone`, `Dynamics.IsKProbe`, `Dynamics.probeTranslate`, `Dynamics.probeBall`: $k$-solid cones, $k$-complemented cones, $k$-probes, affine probe translates, and probe balls.
- `Dynamics.ConeOrdered`, `Dynamics.ConeStronglyOrdered`, `Dynamics.SetConeOrdered`, `Dynamics.SetConeStronglyOrdered`: pointwise and setwise cone orderings and strong orderings.
- `Dynamics.IsKCone.zero_notMem_interior_of_lt`, `Dynamics.isKCone_finrank_iff`, `Dynamics.exists_disjoint_open_setConeStronglyOrdered`: punctured-origin obstruction, full-rank rigidity, and separated strongly ordered open neighborhoods.
- `Dynamics.quadraticCone`, `Dynamics.subset_interior_quadraticCone`, `Dynamics.interior_quadraticCone_eq_of_lt`, `Dynamics.eigenvalues_ne_zero_of_card_neg_pos`, `Dynamics.isUnit_det_of_card_neg_pos`, `Dynamics.card_pos_eigenvalues_of_isUnit_det`, `Dynamics.isKCone_quadraticCone`, `Dynamics.isKSolid_quadraticCone`, `Dynamics.isComplementedCone_quadraticCone`, `Dynamics.mem_quadraticCone_diagonal_iff`, `Dynamics.card_eigenvalues_diagonal`, `Dynamics.isKCone_quadraticCone_diagonal`, `Dynamics.isKSolid_quadraticCone_diagonal`, `Dynamics.isComplementedCone_quadraticCone_diagonal`: spectral signature theorem for symmetric and diagonal quadratic cones.
- `Dynamics.isKSolid_quadraticCone_fin3_rank2`, `Dynamics.isKSolid_quadraticCone_fin3_rank1`: concrete complemented $2$-solid and $1$-solid quadratic cones in $\mathbb{R}^3$.

**Sources**: [Smith 2008](https://doi.org/10.1090/surv/041), *Monotone Dynamical Systems: An Introduction to the Theory of Competitive and Cooperative Systems*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Fusco & Oliva 1991](https://doi.org/10.1007/bf01764120), *A perron theorem for the existence of invariant subspaces*; [Sanchez 2008](https://doi.org/10.1016/j.jde.2008.10.015), *Cones of rank 2 and the Poincaré–Bendixson property for a new class of monotone systems*; [Feng, Wang & Wu 2017](https://doi.org/10.1137/16m1064295), *Semiflows "Monotone with Respect to High-Rank Cones" on a Banach Space*; [Forni & Sepulchre 2018](https://doi.org/10.1109/tac.2018.2867920), *Differential Dissipativity Theory for Dominance Analysis*


### Smooth Cone-Monotone Flows, $k$-Exponential Separation, and $k$-Lyapunov Exponents

`PaperLib.Dynamics.HighRankCone.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HighRankCone/Defs.lean) · 68 public theorems · 18 definitions · 606 lines

Flags: 2 formalization caveats

This module formulates the core analytical, topological, and linear-skew-product carriers for smooth flows monotone with respect to Fusco–Oliva cones of rank $k$:

- forward orbits and forward orbit sets of continuous $\mathbb{R}$-flows (`Flow.posOrbit`, `Flow.posOrbitSet`);
- $C^{1,\alpha}$-smooth flows (`Dynamics.IsC1AlphaFlow`, reusing `PaperLib.ContDiffHolder` and `PaperLib.IsLocallyHolder`), cone monotonicity (`Dynamics.IsConeMonotone`), strong cone monotonicity (`Dynamics.IsStronglyConeMonotone`), linearized cone contraction (`Dynamics.HasLinearizedConeContraction`), and the bundled high-rank cone hypothesis (`Dynamics.SatisfiesHighRankConeHyp`);
- $\omega$-compactness (`Dynamics.IsOmegaCompactIn`), the pseudo-ordered locus (`Dynamics.pseudoOrderedSet`), and the singleton-$\omega$-limit locus (`Dynamics.singletonOmegaSet`);
- Grassmannian invariant vector-bundle splittings and Tereščák $k$-exponential separations along subsets of $\mathbb{R}^n$ (`Dynamics.KExpSeparation`, `Dynamics.KExpSeparation.IsAssociatedWithCone`, `Dynamics.AdmitsKExpSeparation`), the subspace infimum norm (`Dynamics.subspaceInfNorm`), $k$-Lyapunov exponents (`Dynamics.KExpSeparation.kLyapunovExp`), and Lyapunov-regular points (`Dynamics.KExpSeparation.IsKLyapunovRegular`).

**Main declarations**

- `Flow.posOrbit`, `Flow.posOrbitSet`: forward orbit $\mathcal{O}^+(x)$ and forward orbit set $\mathcal{O}^+(D)$ of a continuous $\mathbb{R}$-flow.
- `Dynamics.IsC1AlphaFlow`, `Dynamics.isC1AlphaFlow_iff_fderiv`: $C^{1,\alpha}$-smooth flows with $\alpha \in (0, 1]$.
- `Dynamics.IsConeMonotone`, `Dynamics.IsStronglyConeMonotone`, `Dynamics.HasLinearizedConeContraction`, `Dynamics.SatisfiesHighRankConeHyp`: monotonicity, strong monotonicity, linearized cone contraction, and the high-rank cone hypothesis.
- `Dynamics.IsOmegaCompactIn`, `Dynamics.isOmegaCompactIn_of_isBounded_posOrbitSet`, `Dynamics.pseudoOrderedSet`, `Dynamics.singletonOmegaSet`: $\omega$-compactness and asymptotic dynamical loci.
- `Dynamics.KExpSeparation`, `Dynamics.KExpSeparation.IsAssociatedWithCone`, `Dynamics.AdmitsKExpSeparation`, `Dynamics.subspaceInfNorm`, `Dynamics.KExpSeparation.kLyapunovExp`, `Dynamics.KExpSeparation.IsKLyapunovRegular`: $k$-exponential separations, subspace infimum norms, $k$-Lyapunov exponents, and regular points.

**Sources**: [Smith 2008](https://doi.org/10.1090/surv/041), *Monotone Dynamical Systems: An Introduction to the Theory of Competitive and Cooperative Systems*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Poláčik & Tereščák 1993](https://doi.org/10.1007/bf01053163), *Exponential separation and invariant bundles for maps in ordered Banach spaces with applications to parabolic equations*; [Sanchez 2008](https://doi.org/10.1016/j.jde.2008.10.015), *Cones of rank 2 and the Poincaré–Bendixson property for a new class of monotone systems*; [Fusco & Oliva 1991](https://doi.org/10.1007/bf01764120), *A perron theorem for the existence of invariant subspaces*; [Mierczyński 2000](https://doi.org/10.1006/jdeq.2000.3893), *The Principal Spectrum for Linear Nonautonomous Parabolic PDEs of Second Order: Basic Properties*


### $k$-Exponential Separation, Stationary Regularity, Velocity Alignment, and Uniform Repulsion

`PaperLib.Dynamics.HighRankCone.ExponentialSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HighRankCone/ExponentialSeparation.lean) · 29 public theorems · 5 definitions · 1,320 lines

This module establishes the analytical, ergodic, and geometric consequences of Tereščák $k$-exponential separations along compact invariant sets of $C^1$ flows on $\mathbb{R}^n$, together with unconditional full-rank and hyperbolic linear base cases and weak-invariance sharpness: all-time dominating-bundle invariance, positivity and supermultiplicativity of subspace infimum norms, uniform two-sided finite-time $k$-Lyapunov bounds, stationary-point regularity via Fekete's lemma, complementary exponential decay, asymptotic cone-interior alignment, the continuous oblique projection `KExpSeparation.projDom`, and uniform repulsion of cone-ordered trajectories.

**Main declarations**

- `Dynamics.KExpSeparation.map_domBundle_all`, `Dynamics.KExpSeparation.subspaceInfNorm_pos`, `Dynamics.KExpSeparation.subspaceInfNorm_mul_le`, `Dynamics.KExpSeparation.exists_uniform_bounds_log_subspaceInfNorm`, `Dynamics.KExpSeparation.isBoundedUnder_log_subspaceInfNorm`, `Dynamics.KExpSeparation.isCoboundedUnder_log_subspaceInfNorm`, `Dynamics.KExpSeparation.isKLyapunovRegular_of_isStationaryPt`.
- `Dynamics.KExpSeparation.norm_fderiv_comp_le_mul_subspaceInfNorm`, `Dynamics.KExpSeparation.limsup_log_norm_fderiv_comp_le`, `Dynamics.KExpSeparation.notMem_compBundle_of_nonpos_kLyapunovExp`, `Dynamics.KExpSeparation.eventually_fderiv_mem_interior_of_notMem_compBundle`.
- `Dynamics.KExpSeparation.projDom`, `Dynamics.KExpSeparation.continuous_projDom`, `Dynamics.KExpSeparation.projDom_fderiv_eq`, `Dynamics.KExpSeparation.exists_pos_frequently_norm_sub_ge`.
- `Dynamics.admitsKExpSeparation_univ`, `Dynamics.diagonalLinearFlow`, `Dynamics.isConeMonotone_diagonalLinearFlow`, `Dynamics.admitsKExpSeparation_diagonalLinearFlow`, `Dynamics.isEmpty_kExpSeparation_flowId`, `Dynamics.isEmpty_kExpSeparation_id_fin2`.

**Sources**: [Smith 2008](https://doi.org/10.1090/surv/041), *Monotone Dynamical Systems: An Introduction to the Theory of Competitive and Cooperative Systems*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Poláčik & Tereščák 1993](https://doi.org/10.1007/bf01053163), *Exponential separation and invariant bundles for maps in ordered Banach spaces with applications to parabolic equations*; [Mierczyński 2000](https://doi.org/10.1006/jdeq.2000.3893), *The Principal Spectrum for Linear Nonautonomous Parabolic PDEs of Second Order: Basic Properties*; [Lian & Wang 2015](https://doi.org/10.1016/j.jde.2015.04.003), *K-dimensional invariant cones of random dynamical systems in Rn with applications*; [Feng, Wang & Wu 2020](https://doi.org/10.1016/j.jde.2020.11.004), *Generic behavior of flows strongly monotone with respect to high-rank cones*


### Regularity, Openness, Borel Measurability, and Collinearity for Cone-Monotone Flows

`PaperLib.Dynamics.HighRankCone.MonotoneFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HighRankCone/MonotoneFlow.lean) · 32 public theorems · 2 definitions · 800 lines

This module develops the analytical, topological, and Borel-measurability properties of smooth flows monotone with respect to Fusco–Oliva cones of rank $k$:

- $C^2$ flows are $C^{1,\alpha}$-smooth for every $\alpha \in (0, 1]$, and in particular $C^{1,1}$-smooth (`Dynamics.isC1AlphaFlow_of_contDiff_two`, `Dynamics.isC1AlphaFlow_one_of_contDiff_two`);
- strong cone monotonicity implies cone monotonicity when $0 \in C$ (`Dynamics.IsStronglyConeMonotone.isConeMonotone`, `Dynamics.IsKCone.isConeMonotone_of_isStronglyConeMonotone`), and under cone monotonicity the pseudo-ordered locus $Q_C(\Phi)$ admits a two-sided real-time characterization (`Dynamics.mem_pseudoOrderedSet_iff_exists_real`) and is $\Phi$-invariant (`Dynamics.apply_mem_pseudoOrderedSet_iff`, `Dynamics.isInvariant_pseudoOrderedSet`);
- under strong cone monotonicity, $Q_C(\Phi)$ is open (`Dynamics.isOpen_pseudoOrderedSet`), Borel measurable (`Dynamics.measurableSet_pseudoOrderedSet`), and inherited from $\omega$-limit points (`Dynamics.mem_pseudoOrderedSet_of_mem_omegaLimitPt`), and any point with nonzero initial velocity in $\mathrm{int}(C)$ lies in $Q_C(\Phi)$ (`Dynamics.mem_pseudoOrderedSet_of_hasDerivAt_mem_interior`);
- on every separable proper metric space with an opens-measurable structure (and in particular on $\mathbb{R}^n$), the singleton-$\omega$-limit locus $S(\Phi)$ of any continuous flow is Borel measurable (`Dynamics.measurableSet_singletonOmegaSet_of_proper`, `Dynamics.measurableSet_singletonOmegaSet`), and for bounded forward orbits membership in $S(\Phi)$ is equivalent to convergence to an equilibrium (`Dynamics.mem_singletonOmegaSet_iff_exists_stationaryPt_tendsto`, `Dynamics.not_mem_singletonOmegaSet_of_disjoint_stationarySet`);
- the Hirsch–Sanchez–Feng–Wang–Wu collinearity lemma (`Dynamics.mem_pseudoOrderedSet_or_stationarySet_of_tendsto`), showing that any common sequential limit $z$ of distinct cone-ordered trajectories under a strongly cone-monotone flow belongs to $Q_C(\Phi) \cup \mathcal{E}(\Phi)$;
- a concrete diagonal linear flow on $\mathbb{R}^3$ (`Dynamics.rankTwoLinearConeFlow`) satisfying `Dynamics.SatisfiesHighRankConeHyp` for the $2$-solid quadratic cone $C^-(\mathrm{diag}(-1, -1, 1))$ with nonempty `pseudoOrderedSet` and `singletonOmegaSet`.

**Main declarations**

- `Dynamics.IsC1AlphaFlow.mono_exponent`, `Dynamics.isC1AlphaFlow_of_contDiff_two`, `Dynamics.isC1AlphaFlow_one_of_contDiff_two`: Hölder-exponent monotonicity and $C^2 \implies C^{1,1}$ regularity for continuous flows.
- `Dynamics.IsStronglyConeMonotone.isConeMonotone`, `Dynamics.IsKCone.isConeMonotone_of_isStronglyConeMonotone`, `Dynamics.mem_pseudoOrderedSet_iff_exists_real`, `Dynamics.apply_mem_pseudoOrderedSet_iff`, `Dynamics.isInvariant_pseudoOrderedSet`: cone monotonicity and two-sided invariance of `Dynamics.pseudoOrderedSet`.
- `Dynamics.isOpen_pseudoOrderedSet`, `Dynamics.measurableSet_pseudoOrderedSet`, `Dynamics.mem_pseudoOrderedSet_of_mem_omegaLimitPt`, `Dynamics.mem_pseudoOrderedSet_of_hasDerivAt_mem_interior`: openness, measurability, $\omega$-limit inheritance, and initial-velocity criterion for `Dynamics.pseudoOrderedSet`.
- `Dynamics.nonempty_omegaLimitPt_of_isBounded_posOrbit`, `Dynamics.mem_singletonOmegaSet_iff_exists_stationaryPt_tendsto`, `Dynamics.not_mem_singletonOmegaSet_of_disjoint_stationarySet`, `Dynamics.measurableSet_singletonOmegaSet_of_proper`, `Dynamics.measurableSet_singletonOmegaSet`: equilibrium convergence for bounded orbits and universal Borel measurability of `Dynamics.singletonOmegaSet`.
- `Dynamics.mem_pseudoOrderedSet_or_stationarySet_of_tendsto`, `Dynamics.IsKCone.mem_pseudoOrderedSet_or_stationarySet_of_tendsto`: the Hirsch–Sanchez–Feng–Wang–Wu collinearity lemma.
- `Dynamics.rankTwoDiagLin`, `Dynamics.rankTwoLinearConeFlow`, `Dynamics.satisfiesHighRankConeHyp_rankTwoLinearConeFlow`, `Dynamics.nonempty_pseudoOrderedSet_rankTwoLinearConeFlow`, `Dynamics.nonempty_singletonOmegaSet_rankTwoLinearConeFlow`: concrete rank-$2$ strongly monotone smooth flow witness in $\mathbb{R}^3$.

**Sources**: [Smith 2008](https://doi.org/10.1090/surv/041), *Monotone Dynamical Systems: An Introduction to the Theory of Competitive and Cooperative Systems*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Sanchez 2008](https://doi.org/10.1016/j.jde.2008.10.015), *Cones of rank 2 and the Poincaré–Bendixson property for a new class of monotone systems*; [Feng, Wang & Wu 2017](https://doi.org/10.1137/16m1064295), *Semiflows "Monotone with Respect to High-Rank Cones" on a Banach Space*; [Feng, Wang & Wu 2020](https://doi.org/10.1016/j.jde.2020.11.004), *Generic behavior of flows strongly monotone with respect to high-rank cones*


### Quadratic Lyapunov-Cone Inequalities, Matrix Inertia Congruence, and Strong Monotonicity

`PaperLib.Dynamics.HighRankCone.QuadraticDominance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HighRankCone/QuadraticDominance.lean) · 35 public theorems · 5 definitions · 1,192 lines

Quadratic linear-matrix-inequality (LMI) and matrix-inertia congruence foundations for smooth dynamical systems monotone with respect to symmetric quadratic cones $C^-(Q) = \{x \in \mathbb{R}^n \mid \langle x, Q x\rangle \le 0\}$:

1. **Quadratic Lyapunov-cone inequalities (`Dynamics.QuadConeLMI`)**: the symmetric LMI $P A + A^\top P \preceq -2 s P - \sigma I_n$, with inner-product, `dotProduct`, convexity, Bochner-integral averaging, index reindexing, and congruence pullback lemmas (`Dynamics.QuadConeLMI.congr`).
2. **Real symmetric matrix inertia (`Dynamics.HasMatrixInertia`)**: the inertia triple $\mathrm{In}(Q) = (\nu(Q), \zeta(Q), \pi(Q))$ linked to `Dynamics.quadraticCone`, positive definiteness, `Matrix.signature`, congruence invariance (`Dynamics.HasMatrixInertia.congr`), and block-diagonal / lower-triangular congruences (`Dynamics.HasMatrixInertia.fromBlocks_zero`, `Dynamics.HasMatrixInertia.lowerTriangularCongr`).
3. **Time-varying quadratic Lyapunov-cone inequalities (`Dynamics.TimeVaryingQuadConeLMI`) and strong cone monotonicity**: differential Lyapunov-cone dissipation along nonautonomous linear and convex-domain nonlinear ODEs (`Dynamics.mem_interior_quadraticCone_of_timeVaryingQuadConeLMI`, `Dynamics.mem_interior_quadraticCone_of_quadConeLMI`, `Dynamics.exists_exp_decay_of_quadConeLMI_posDef`, `Dynamics.stronglyConeMonotone_of_quadConeLMI_fderiv`, `Dynamics.coneStronglyOrdered_of_quadConeLMI_flow`), plus a rank-$1$ $\mathbb{R}^3$ witness (`Dynamics.rankOneLMIWitness_spec`).

**Public declarations** (extracted from source; the module docstring lists none)

`QuadConeLMI`, `quadConeLMI_def`, `quadConeLMI_iff`, `quadConeLMI_iff_inner_mul`, `quadConeLMI_iff_dotProduct`, `quadConeLMI_reindex_iff`, `QuadConeLMI.mono_sigma`, `QuadConeLMI.add`, `QuadConeLMI.smul_nonneg`, `QuadConeLMI.integral_Icc`, `QuadConeLMI.congr`, `HasMatrixInertia`, `hasMatrixInertia_def`, `hasMatrixInertia_iff`, `HasMatrixInertia.isHermitian`, `HasMatrixInertia.sum_eq`, `HasMatrixInertia.isUnit_det`, `HasMatrixInertia.isKCone`, `HasMatrixInertia.isKSolid`, `HasMatrixInertia.isComplementedCone`, `HasMatrixInertia.interior_quadraticCone_eq`, `HasMatrixInertia.posDef_inner_pos`, `HasMatrixInertia.posDef_inner_nonneg`, `hasMatrixInertia_diagonal`, `HasMatrixInertia.of_signature`, `HasMatrixInertia.congr`, `HasMatrixInertia.fromBlocks_zero`, `HasMatrixInertia.lowerTriangularCongr`, `TimeVaryingQuadConeLMI`, `timeVaryingQuadConeLMI_def`, `timeVaryingQuadConeLMI_iff`, `mem_interior_quadraticCone_of_timeVaryingQuadConeLMI`, `mem_interior_quadraticCone_of_quadConeLMI`, `exists_exp_decay_of_quadConeLMI_posDef`, `stronglyConeMonotone_of_timeVaryingQuadConeLMI_fderiv`, `stronglyConeMonotone_of_quadConeLMI_fderiv`, `coneStronglyOrdered_of_quadConeLMI_flow`, `rankOneLMIWitnessMetric`, `rankOneLMIWitnessDynamics`, `rankOneLMIWitness_spec` …

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Smith 2008](https://doi.org/10.1090/surv/041), *Monotone Dynamical Systems: An Introduction to the Theory of Competitive and Cooperative Systems*; [Forni & Sepulchre 2018](https://doi.org/10.1109/tac.2018.2867920), *Differential Dissipativity Theory for Dominance Analysis*; [Sanchez 2008](https://doi.org/10.1016/j.jde.2008.10.015), *Cones of rank 2 and the Poincaré–Bendixson property for a new class of monotone systems*


### Local Strong-Stable Graphs Along Exponential Separations

`PaperLib.Dynamics.HighRankCone.StrongStableManifold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HighRankCone/StrongStableManifold.lean) · 6 public theorems · 3 definitions · 1,194 lines

This module constructs local strong-stable invariant graphs at fixed points with non-dominated expanding direction (`β < α` and `β < 1`, permitting zero or negative Lyapunov exponents along the complementary factor $E_0$), transfers $k$-Lyapunov bounds along convergent trajectories, and discharges the Feng–Wang–Wu non-positive $k$-Lyapunov alternative under standard Lean axioms.

**Main declarations**

- `Dynamics.exists_invariant_strong_stable_graph_of_hasStrictFDerivAt`: abstract Banach-space local strong-stable graph theorem via radial cutoff and contraction in a weighted $1$-Lipschitz graph metric.
- `Dynamics.KExpSeparation.exists_local_strong_stable_graph_of_isStationaryPt`: local $1$-Lipschitz strong-stable graph at a stationary point $p \in K$ with $\lambda_{k, p} \le 0$.
- `Dynamics.KExpSeparation.mem_pseudoOrderedSet_union_singletonOmegaSet_of_isStationaryPt`: non-positive $k$-Lyapunov alternative when $\omega(x)$ contains a stationary point in $K$.
- `Dynamics.KExpSeparation.kLyapunovExp_le_of_tendsto`: lower transfer $\lambda_{k, p} \le \lambda_{k, z}$ along convergent orbits $\Phi_t(z) \to p$ inside $K$.
- `Dynamics.KExpSeparation.exists_tendsto_isStationaryPt_or_mem_pseudoOrderedSet`: case split at a regular point $z \in K \cap \omega(x)$ with $\lambda_{k, z} \le 0$ between convergence to a stationary limit and $x \in Q_C(\Phi)$.
- `Dynamics.KExpSeparation.fww_mem_pseudoOrderedSet_union_singletonOmegaSet_of_nonpos_kLyapunovExp`: Feng–Wang–Wu non-positive $k$-Lyapunov alternative discharged under standard Lean axioms.

**Sources**: [Smith 2008](https://doi.org/10.1090/surv/041), *Monotone Dynamical Systems: An Introduction to the Theory of Competitive and Cooperative Systems*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Wiggins 1994](https://doi.org/10.1007/978-1-4612-4312-0), *Normally Hyperbolic Invariant Manifolds in Dynamical Systems*; [Feng, Wang & Wu 2017](https://doi.org/10.1137/16m1064295), *Semiflows "Monotone with Respect to High-Rank Cones" on a Banach Space*; [Feng, Wang & Wu 2020](https://doi.org/10.1016/j.jde.2020.11.004), *Generic behavior of flows strongly monotone with respect to high-rank cones*; [Poláčik & Tereščák 1993](https://doi.org/10.1007/bf01053163), *Exponential separation and invariant bundles for maps in ordered Banach spaces with applications to parabolic equations*


