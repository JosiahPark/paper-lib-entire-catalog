# Increasing Subsequence

Area `PaperLib.Probability.IncreasingSubsequence` of DeepMind's PaperLib: 10 modules, 245 public theorems, 53 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Asymptotics` | 13 | Asymptotic Laws for Longest Increasing Subsequences |
| `Basic` | 72 | Longest Increasing Subsequences, Planar Sampling, and the Deuschel–Zeitouni Variational Constant |
| `BernoulliBurke` | 52 | Discrete Strict-Grid Burke Stationarity and Efron–Stein Variance Bound |
| `InhomogeneousCoupling` | 3 | Inhomogeneous Planar LIS Coupling and Convergence in Probability |
| `PoissonAsymptotics` | 4 | Homogeneous Planar Poisson LIS Limit and Convergence in Probability |
| `PoissonLIS` | 46 | Planar Longest Increasing Subsequences on Point Measures |
| `PoissonScaling` | 16 | Homogeneous Planar Poisson LIS Scaling, Burke Upper Bound, and Superadditivity |
| `SliceTemplates` | 5 | Quantized Slice-Chain Templates for Planar LIS Upper Bounds |
| `Variational` | 33 | Variational Equivalence and $C_b^1$ Extension for Planar LIS Densities |
| `VariationalApproximation` | 1 | Riemann Box Variational Approximation for Planar LIS |

### Asymptotic Laws for Longest Increasing Subsequences

`PaperLib.Probability.IncreasingSubsequence.Asymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/IncreasingSubsequence/Asymptotics.lean) · 13 public theorems · 0 definitions · 681 lines

Unconditional standard Lean axioms proofs of the asymptotic laws for the longest increasing subsequence of uniform random permutations and inhomogeneous planar point configurations in $[0, 1]^2$:

1. **Deuschel–Zeitouni theorem** (`ProbabilityTheory.deuschelZeitouni_planar_lis_tendstoInProb`): proved under standard Lean axioms from `ProbabilityTheory.tendsto_pi_measureReal_abs_finPointLIS_div_sqrt_sub` (`InhomogeneousCoupling`) via `(hX_indep N).hasLaw_pi (hX_law N)`, showing $N^{-1/2} \mathrm{LIS}_{\mathrm{pt}}(X_0^{(N)}, \dots, X_{N - 1}^{(N)}) \to K_\rho$ in probability for any $C_b^1$ bounded-below probability density $\rho$ on $[0, 1]^2$, together with rank-permutation convergence, convergence in `MeasureTheory.TendstoInMeasure` on a common probability space, and the uniform permutation law $N^{-1/2}\mathrm{LIS}(\sigma_N) \to 2$ in probability.
2. **Joint-hypothesis witness (under standard Lean axioms)**: non-vacuous instantiation of `deuschelZeitouni_planar_lis_tendstoInProb` for the uniform density $\rho \equiv 1$ on $[0, 1]^2$ and standard i.i.d. coordinate projections.
3. **Vershik–Kerov and Logan–Shepp theorem** (`Equiv.Perm.vershikKerov_uniformExpectedLis_tendsto`): derived from `ProbabilityTheory.deuschelZeitouni_planar_lis_tendstoInProb` specialized to the constant uniform density $\rho \equiv 1$ ($K_1 = 2$) by upgrading convergence in probability $N^{-1/2}\mathrm{LIS}(\sigma_N) \to 2$ to $L^1$ expectation $\ell_N / (2\sqrt{N}) \to 1$ via uniform integrability from the union bound $\mathbb{P}(\mathrm{LIS}(\sigma_N) \ge k) \le \binom{N}{k} / k! \le N^k / (k!)^2$, together with asymptotic equivalence $\ell_N \sim 2\sqrt{N}$, two-sided $(2 \pm \varepsilon)\sqrt{N}$ bounds, and the planar uniform square expectation limit.

**Main declarations**

- `ProbabilityTheory.deuschelZeitouni_planar_lis_tendstoInProb`, `ProbabilityTheory.deuschelZeitouni_finPointPerm_lis_tendstoInProb`, `ProbabilityTheory.deuschelZeitouni_samplePerm_lis_tendstoInProb`, `ProbabilityTheory.deuschelZeitouni_tendstoInMeasure`, `ProbabilityTheory.deuschelZeitouni_finPointPerm_tendstoInMeasure`, `ProbabilityTheory.uniformPerm_lis_div_sqrt_tendstoInProb`.
- `ProbabilityTheory.isCb1PosSquareDensity_one_and_iIndepFun_eval`.
- `Equiv.Perm.vershikKerov_uniformExpectedLis_tendsto`, `Equiv.Perm.isEquivalent_uniformExpectedLis`, `Equiv.Perm.tendsto_uniformExpectedLis_div_sqrt`, `Equiv.Perm.tendsto_uniformExpectedLis_sub_two_sqrt_div_sqrt`, `Equiv.Perm.eventually_uniformExpectedLis_bounds`, `ProbabilityTheory.tendsto_integral_finPointLIS_uniformSquare`.

**Sources**: [Romik 2014](https://doi.org/10.1017/cbo9781139872003), *The Surprising Mathematics of Longest Increasing Subsequences*; [Steele 1997](https://doi.org/10.1137/1.9781611970029), *Probability Theory and Combinatorial Optimization*; [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Logan & Shepp 1977](https://doi.org/10.1016/0001-8708(77)90030-5), *A variational problem for random Young tableaux*; [Aldous & Diaconis 1995](https://doi.org/10.1007/bf01204214), *Hammersley's interacting particle process and longest increasing subsequences*; [Baik, Deift & Johansson 1999](https://doi.org/10.1090/s0894-0347-99-00307-0), *On the distribution of the length of the longest increasing subsequence of random permutations*; [Deuschel & Zeitouni 1995](https://doi.org/10.1214/aop/1176988293), *Limiting Curves for I.I.D. Records*


### Longest Increasing Subsequences, Planar Sampling, and the Deuschel–Zeitouni Variational Constant

`PaperLib.Probability.IncreasingSubsequence.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/IncreasingSubsequence/Basic.lean) · 72 public theorems · 13 definitions · 971 lines

Flags: 1 formalization caveat

Standard Lean axioms for longest increasing subsequences of permutations and inhomogeneous planar point configurations on $[0, 1]^2$:

1. **Permutation subsequences and Erdős–Szekeres duality**: canonical definitions `Equiv.Perm.lis`, `Equiv.Perm.lds`, and `Equiv.Perm.uniformExpectedLis` ($\ell_N$), inversion and reversal symmetries, the Erdős–Szekeres inequality $N \le \mathrm{LIS}(\sigma)\,\mathrm{LDS}(\sigma)$ (deduced from `PaperLib.Order.Monotone.ErdosSzekeres`), the unconditional lower bound $\sqrt{N} \le \ell_N$, and exact small-$N$ values $\ell_0 = 0$, $\ell_1 = 1$, $\ell_2 = 3/2$.
2. **Planar increasing subsets and rank-permutation sampling**: `ProbabilityTheory.closedUnitSquare`, `ProbabilityTheory.finPointPerm`, `ProbabilityTheory.finPointLIS`, `ProbabilityTheory.unitSquareSamplePerm`, measurability, and coincidence of planar and permutation LIS under `ProbabilityTheory.IsDistinctCoords`.
3. **Smooth positive square densities and the variational functional**: `ProbabilityTheory.IsCb1PosSquareDensity`, `ProbabilityTheory.unitSquareDensityMeasure`, and `ProbabilityTheory.variationalSquareLISConst` ($K_\rho$), including atomless marginals, almost-sure distinctness of coordinates, two-sided bounds $2\sqrt{c} \le K_\rho \le 2\sqrt{M}$, strict positivity $K_\rho > 0$, exact evaluation $K_1 = 2$ for the unit density, and sharpness witnesses at $\rho \equiv 0$ ($K_0 = 0$) and at the diagonal singular measure `ProbabilityTheory.unitSquareDiagMeasure` (where `finPointLIS X = N` almost surely and no $\sqrt{N}$-rescaled convergence in probability holds).

**Main declarations**

- `Equiv.Perm.lis`, `Equiv.Perm.lds`, `Equiv.Perm.le_lis_mul_lds`, `Equiv.Perm.uniformExpectedLis`, `Equiv.Perm.sqrt_le_uniformExpectedLis`, `Equiv.Perm.uniformExpectedLis_zero`, `Equiv.Perm.uniformExpectedLis_one`, `Equiv.Perm.uniformExpectedLis_two`.
- `ProbabilityTheory.closedUnitSquare`, `ProbabilityTheory.finPointPerm`, `ProbabilityTheory.IsPlanarIncreasingFinset`, `ProbabilityTheory.finPointLIS`, `ProbabilityTheory.lis_finPointPerm_eq_finPointLIS`, `ProbabilityTheory.unitSquareSamplePerm`.
- `ProbabilityTheory.IsCb1PosSquareDensity`, `ProbabilityTheory.unitSquareDensityMeasure`, `ProbabilityTheory.IsCb1PosSquareDensity.isProbabilityMeasure_unitSquareDensityMeasure`, `ProbabilityTheory.IsCb1PosSquareDensity.ae_isDistinctCoords`, `ProbabilityTheory.variationalSquareLISConst`, `ProbabilityTheory.IsCb1PosSquareDensity.two_mul_sqrt_le_variationalSquareLISConst`, `ProbabilityTheory.IsCb1PosSquareDensity.variationalSquareLISConst_pos`, `ProbabilityTheory.variationalSquareLISConst_one`, `ProbabilityTheory.variationalSquareLISConst_zero`, `ProbabilityTheory.unitSquareDiagMeasure`, `ProbabilityTheory.ae_finPointLIS_eq_of_unitSquareDiagMeasure`, `ProbabilityTheory.not_tendsto_measureReal_abs_finPointLIS_div_sqrt_sub_unitSquareDiagMeasure`.

**Sources**: [Romik 2014](https://doi.org/10.1017/cbo9781139872003), *The Surprising Mathematics of Longest Increasing Subsequences*; [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Steele 1997](https://doi.org/10.1137/1.9781611970029), *Probability Theory and Combinatorial Optimization*; [Erdős & Szekeres 2009](https://doi.org/10.1007/978-0-8176-4842-8_3), *A Combinatorial Problem in Geometry*; [Logan & Shepp 1977](https://doi.org/10.1016/0001-8708(77)90030-5), *A variational problem for random Young tableaux*; [Baik, Deift & Johansson 1999](https://doi.org/10.1090/s0894-0347-99-00307-0), *On the distribution of the length of the longest increasing subsequence of random permutations*; [Deuschel & Zeitouni 1995](https://doi.org/10.1214/aop/1176988293), *Limiting Curves for I.I.D. Records*; [Aldous & Diaconis 1995](https://doi.org/10.1007/bf01204214), *Hammersley's interacting particle process and longest increasing subsequences*


### Discrete Strict-Grid Burke Stationarity and Efron–Stein Variance Bound

`PaperLib.Probability.IncreasingSubsequence.BernoulliBurke` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/IncreasingSubsequence/BernoulliBurke.lean) · 52 public theorems · 12 definitions · 1,426 lines

Standard Lean axioms formalization of the discrete strict binary-weight grid longest increasing subsequence (`ProbabilityTheory.gridLIS`, `ProbabilityTheory.boxGridLIS`), the exact 8-state Burke stationarity property for strict diagonal-step growth (`ProbabilityTheory.burkeBoolCell`, `ProbabilityTheory.burkeBoolRow`, `ProbabilityTheory.statGridAux`), its stationary expectation formula, the discrete exit-point upper bound (`ProbabilityTheory.statGridAux_coarsened_exit_le`), the weight-difference Lipschitz bound, and the Efron–Stein variance inequality `Var ≤ E` on independent binary grids (`ProbabilityTheory.variance_boxGridLIS_bool_le`, `ProbabilityTheory.variance_boxGridLIS_iIndepFun_le`).

**Main declarations**

- `ProbabilityTheory.IsGridChain`, `ProbabilityTheory.gridLIS`, `ProbabilityTheory.boxGridLIS`, `ProbabilityTheory.boxGridLIS_eq_sup_chain`, `ProbabilityTheory.exists_isGridChain_boxGridLIS_of_le_one`, `ProbabilityTheory.boxGridLIS_le_add_sum_sub`, `ProbabilityTheory.boxGridLIS_le_add_one_of_update`, `ProbabilityTheory.burkeBoolCell`, `ProbabilityTheory.measurePreserving_burkeBoolCell`, `ProbabilityTheory.burkeEdgeProb`, `ProbabilityTheory.burkeWeightProb`, `ProbabilityTheory.burkeProb_balance`, `ProbabilityTheory.burkeBoolRow`, `ProbabilityTheory.measurePreserving_burkeBoolRow`, `ProbabilityTheory.statGridAux`, `ProbabilityTheory.topHorEdge`, `ProbabilityTheory.hasLaw_topHorEdge_statGridAux`, `ProbabilityTheory.integral_statGridAux_eq`, `ProbabilityTheory.integral_statGridAux_burke_eq`, `ProbabilityTheory.statGridAux_exit_le`, `ProbabilityTheory.statGridAux_coarsened_exit_le`, `ProbabilityTheory.variance_boxGridLIS_bool_le`, `ProbabilityTheory.variance_boxGridLIS_iIndepFun_le`.

**Sources**: [Romik 2014](https://doi.org/10.1017/cbo9781139872003), *The Surprising Mathematics of Longest Increasing Subsequences*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Steele 1997](https://doi.org/10.1137/1.9781611970029), *Probability Theory and Combinatorial Optimization*; [Cator & Groeneboom 2005](https://doi.org/10.1214/009117905000000053), *Hammersley’s process with sources and sinks*; [Burke 1956](https://doi.org/10.1287/opre.4.6.699), *The Output of a Queuing System*; [Efron & Stein 1981](https://doi.org/10.1214/aos/1176345462), *The Jackknife Estimate of Variance*; [Seppäläinen 1997](https://doi.org/10.1214/aoap/1043862416), *Increasing sequences of independent points on the planar lattice*; [Johansson 2000](https://doi.org/10.1007/s002200050027), *Shape Fluctuations and Random Matrices*


### Inhomogeneous Planar LIS Coupling and Convergence in Probability

`PaperLib.Probability.IncreasingSubsequence.InhomogeneousCoupling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/IncreasingSubsequence/InhomogeneousCoupling.lean) · 3 public theorems · 2 definitions · 1,150 lines

Unconditional standard Lean axioms de-Poissonization, inhomogeneous Poisson thinning/majorization coupling, and two-sided convergence in probability for `finPointLIS` under product measures `Measure.pi (fun _ : Fin N ↦ unitSquareDensityMeasure ρ)` when `IsCb1PosSquareDensity ρ`:

1. **Poisson Chernoff tails** (`tendsto_poissonMeasure_real_lt`, `tendsto_poissonMeasure_real_gt`): exponential upper and lower tail decay via `measure_{le,ge}_le_exp_cgf` and `cgf_id_map_cast_poissonMeasure`.
2. **De-Poissonization space and Dirac coupling**: on `(poissonMeasure r).prod (Measure.infinitePi fun _ : ℕ ↦ μ_ρ)`, the first `N` coordinates follow `(μ_ρ)^{\otimes N}` while the Poissonized Dirac sum follows `((r : ℝ≥0∞) • μ_ρ).finitePoissonLawOf` and dominates/is dominated by `finPointLIS` on the events `{p.1 ≤ N}` and `{N ≤ p.1}`.
3. **Variational lower and upper tails** (`ProbabilityTheory.tendsto_pi_measureReal_finPointLIS_div_sqrt_le`, `ProbabilityTheory.tendsto_pi_measureReal_le_finPointLIS_div_sqrt`): lower bound via `exists_admissible_riemann_boxes` + `IsPoissonRandomMeasure.exists_monotone_coupling` + `tendstoInProb_measurePointLIS_rect`, and upper bound via `exists_slice_chain_upper_bound` + finite template-box union bound + one-box `IsPoissonRandomMeasure.exists_monotone_coupling` + `tendstoInProb_measurePointLIS_rect`.
4. **Two-sided convergence in probability** (`ProbabilityTheory.tendsto_pi_measureReal_abs_finPointLIS_div_sqrt_sub`).

**Main declarations**

- `ProbabilityTheory.tendsto_pi_measureReal_finPointLIS_div_sqrt_le`, `ProbabilityTheory.tendsto_pi_measureReal_le_finPointLIS_div_sqrt`, `ProbabilityTheory.tendsto_pi_measureReal_abs_finPointLIS_div_sqrt_sub`.

**Sources**: [Romik 2014](https://doi.org/10.1017/cbo9781139872003), *The Surprising Mathematics of Longest Increasing Subsequences*; [Last & Penrose 2017](https://doi.org/10.1017/9781316104477), *Lectures on the Poisson Process*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Deuschel & Zeitouni 1995](https://doi.org/10.1214/aop/1176988293), *Limiting Curves for I.I.D. Records*; [Aldous & Diaconis 1995](https://doi.org/10.1007/bf01204214), *Hammersley's interacting particle process and longest increasing subsequences*; [Talagrand 1995](https://doi.org/10.1007/bf02699376), *Concentration of measure and isoperimetric inequalities in product spaces*


### Homogeneous Planar Poisson LIS Limit and Convergence in Probability

`PaperLib.Probability.IncreasingSubsequence.PoissonAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/IncreasingSubsequence/PoissonAsymptotics.lean) · 4 public theorems · 0 definitions · 1,152 lines

Unconditional proof under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) of the exact limit $\lim_{T \to \infty} T^{-1} \mathbb{E}[\mathrm{LIS}_{\mathrm{meas}}(\Pi_{T^2})] = 2$ and convergence in probability on arbitrary non-degenerate rectangles for homogeneous planar Poisson point processes:

1. **Fekete limit (`c ≤ 2`)**: superadditivity and the Burke upper bound from `PoissonScaling` combine with `PositiveFekete` (`Subadditive.tendsto_div_of_bdd`) to yield `homogPoissonLISMean T / T → c ∈ [0, 2]` with `homogPoissonLISMean T ≤ c * T`.
2. **Aldous–Diaconis hydrodynamic lower bound (`c = 2`)**: the coarsened Burke exit-point bound (`statGridAux_coarsened_exit_le`) together with Efron–Stein variance control and block-boundary optimization yields `2 ≤ 1 + c^2 / 4`, forcing `c = 2`.
3. **Chebyshev concentration and convergence in probability** (`tendstoInProb_measurePointLIS_rect`).

**Main declarations**

- `ProbabilityTheory.exists_fekete_homogPoissonLISMean`, `ProbabilityTheory.tendsto_homogPoissonLISMean_div`, `ProbabilityTheory.measureReal_abs_measurePointLIS_sub_homog_le`, `ProbabilityTheory.tendstoInProb_measurePointLIS_rect`.

**Sources**: [Romik 2014](https://doi.org/10.1017/cbo9781139872003), *The Surprising Mathematics of Longest Increasing Subsequences*; [Steele 1997](https://doi.org/10.1137/1.9781611970029), *Probability Theory and Combinatorial Optimization*; [Kingman 1992](https://doi.org/10.1093/oso/9780198536932.001.0001), *Poisson Processes*; [Aldous & Diaconis 1995](https://doi.org/10.1007/bf01204214), *Hammersley's interacting particle process and longest increasing subsequences*; [Cator & Groeneboom 2005](https://doi.org/10.1214/009117905000000053), *Hammersley’s process with sources and sinks*; [Seppäläinen 1996](https://doi.org/10.1214/ejp.v1-5), *A Microscopic Model for the Burgers Equation and Longest Increasing Subsequences*; [Deuschel & Zeitouni 1995](https://doi.org/10.1214/aop/1176988293), *Limiting Curves for I.I.D. Records*


### Planar Longest Increasing Subsequences on Point Measures

`PaperLib.Probability.IncreasingSubsequence.PoissonLIS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/IncreasingSubsequence/PoissonLIS.lean) · 46 public theorems · 5 definitions · 1,404 lines

Flags: 2 formalization caveats

Measurable grid-refinement formulation `ProbabilityTheory.measurePointLIS` for the longest increasing subsequence of a point measure `μ : Measure (ℝ × ℝ)` on a half-open rectangle $[a, b) \times [c, d)$:

1. **Finite-set planar chains (`IsPlanarChain`, `finsetPointLIS`)**: longest strict chain length on `S : Finset (ℝ × ℝ)`, coincidence `finPointLIS X = finsetPointLIS (Finset.univ.image X)` even without distinct coordinates, superadditivity across northeast boxes, and positive affine coordinate invariance.
2. **Dyadic grid approximation (`planarGridCell`, `rectGridLIS`, `measurePointLIS`)**: partition of $[a, b) \times [c, d)$ into `nx × ny` disjoint half-open cells, binary occupancy `boxGridLIS`, and supremum over `nx = ny = 2 ^ m`; exact equality with `finsetPointLIS` on finite Dirac measures, monotone convergence for `IsIntegerValued` measures, measurability, positive affine invariance, and uniform count domination by `⌊(μ B).toNNReal⌋₊`.
3. **Poisson random measure $L^2$ properties and Efron–Stein variance bound**: `Λ.finitePoissonLawOf` realizes the canonical Poisson random measure for finite intensity `Λ`, every `IsPoissonRandomMeasure` restricted to `B = [a, b) × [c, d)` with `Λ B < ∞` has law `(Λ.restrict B).finitePoissonLawOf`, `measurePointLIS (N ω) a b c d` belongs to $L^2(P)$, dyadic `rectGridLIS` approximations converge in $L^2(P)$, and `Var[measurePointLIS (N ω) a b c d; P] ≤ E[measurePointLIS (N ω) a b c d; P]`.

**Main declarations**

- `ProbabilityTheory.IsPlanarChain`, `ProbabilityTheory.finsetPointLIS`, `ProbabilityTheory.finPointLIS_eq_finsetPointLIS`, `ProbabilityTheory.finsetPointLIS_add_le_of_box`, `ProbabilityTheory.finsetPointLIS_image_affine`.
- `ProbabilityTheory.planarGridCell`, `ProbabilityTheory.rectGridLIS`, `ProbabilityTheory.measurePointLIS`, `ProbabilityTheory.measurePointLIS_mono`, `ProbabilityTheory.measurePointLIS_le_natFloor`, `ProbabilityTheory.measurePointLIS_sum_dirac_eq`, `ProbabilityTheory.measurePointLIS_sum_dirac_fin_eq_finPointLIS`, `ProbabilityTheory.measurePointLIS_add_le_of_sum_dirac`, `ProbabilityTheory.measurePointLIS_map_affine`, `ProbabilityTheory.measurable_measurePointLIS`.
- `ProbabilityTheory.isPoissonRandomMeasure_finitePoissonLawOf`, `ProbabilityTheory.hasLaw_restrict_finitePoissonLawOf`, `ProbabilityTheory.ae_of_forall_sum_dirac_finitePoissonLawOf`, `ProbabilityTheory.ae_of_forall_sum_dirac_restrict`, `ProbabilityTheory.memLp_natFloor_of_isPoisson`, `ProbabilityTheory.memLp_rectGridLIS_of_isPoisson`, `ProbabilityTheory.memLp_measurePointLIS_of_isPoisson`, `ProbabilityTheory.integral_rectGridLIS_tendsto_of_isPoisson`, `ProbabilityTheory.variance_rectGridLIS_tendsto_of_isPoisson`, `ProbabilityTheory.variance_measurePointLIS_le_of_isPoisson`.

**Sources**: [Last & Penrose 2017](https://doi.org/10.1017/9781316104477), *Lectures on the Poisson Process*; [Kingman 1992](https://doi.org/10.1093/oso/9780198536932.001.0001), *Poisson Processes*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Aldous & Diaconis 1995](https://doi.org/10.1007/bf01204214), *Hammersley's interacting particle process and longest increasing subsequences*; [Efron & Stein 1981](https://doi.org/10.1214/aos/1176345462), *The Jackknife Estimate of Variance*; [Deuschel & Zeitouni 1995](https://doi.org/10.1214/aop/1176988293), *Limiting Curves for I.I.D. Records*; [Seppäläinen 1996](https://doi.org/10.1214/ejp.v1-5), *A Microscopic Model for the Burgers Equation and Longest Increasing Subsequences*


### Homogeneous Planar Poisson LIS Scaling, Burke Upper Bound, and Superadditivity

`PaperLib.Probability.IncreasingSubsequence.PoissonScaling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/IncreasingSubsequence/PoissonScaling.lean) · 16 public theorems · 2 definitions · 756 lines

Flags: 1 formalization caveat

Canonical homogeneous planar Poisson point-process longest increasing subsequence law (`ProbabilityTheory.unitSquarePoissonLaw`), mean length `ProbabilityTheory.homogPoissonLISMean`, affine rectangle law and expectation scaling invariance, monotone acceptance coupling, the Burke-stationarity upper bound `homogPoissonLISMean T ≤ 2 * T`, and box superadditivity.

**Main declarations**

- `ProbabilityTheory.unitSquarePoissonLaw`, `ProbabilityTheory.unitSquarePoissonLaw_def`, `ProbabilityTheory.isPoissonRandomMeasure_unitSquarePoissonLaw`.
- `ProbabilityTheory.homogPoissonLISMean`, `ProbabilityTheory.homogPoissonLISMean_def`, `ProbabilityTheory.measurePointLIS_eq_zero_of_bad`, `ProbabilityTheory.homogPoissonLISMean_zero`, `ProbabilityTheory.homogPoissonLISMean_nonneg`, `ProbabilityTheory.homogPoissonLISMean_le_sq`, `ProbabilityTheory.homogPoissonLISMean_mono`.
- `ProbabilityTheory.hasLaw_measurePointLIS_of_restrict_eq`, `ProbabilityTheory.integral_measurePointLIS_eq_homog`, `ProbabilityTheory.variance_measurePointLIS_le_homog`.
- `ProbabilityTheory.boxGridLIS_congr_weights`, `ProbabilityTheory.measureReal_ge_one_of_isPoisson`, `ProbabilityTheory.hasLaw_bool_of_measureReal_true`.
- `ProbabilityTheory.homogPoissonLISMean_le_two_mul`, `ProbabilityTheory.homogPoissonLISMean_add_le`.

**Sources**: [Last & Penrose 2017](https://doi.org/10.1017/9781316104477), *Lectures on the Poisson Process*; [Romik 2014](https://doi.org/10.1017/cbo9781139872003), *The Surprising Mathematics of Longest Increasing Subsequences*; [Kingman 1992](https://doi.org/10.1093/oso/9780198536932.001.0001), *Poisson Processes*; [Aldous & Diaconis 1995](https://doi.org/10.1007/bf01204214), *Hammersley's interacting particle process and longest increasing subsequences*; [Cator & Groeneboom 2005](https://doi.org/10.1214/009117905000000053), *Hammersley’s process with sources and sinks*; [Burke 1956](https://doi.org/10.1287/opre.4.6.699), *The Output of a Queuing System*; [Seppäläinen 1996](https://doi.org/10.1214/ejp.v1-5), *A Microscopic Model for the Burgers Equation and Longest Increasing Subsequences*


### Quantized Slice-Chain Templates for Planar LIS Upper Bounds

`PaperLib.Probability.IncreasingSubsequence.SliceTemplates` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/IncreasingSubsequence/SliceTemplates.lean) · 5 public theorems · 8 definitions · 1,249 lines

Flags: 2 formalization caveats

Combinatorial and piecewise-linear variational discretization for planar point configurations in $[0, 1)^2$:

1. **Quantized slice-chain templates** (`ProbabilityTheory.SliceChainTemplate`, `ProbabilityTheory.sliceChainTemplateBox`, `ProbabilityTheory.sliceChainBoxDensityBound`, `ProbabilityTheory.IsSliceChainTemplate`): finite family of $M \times M$ grid boxes indexed by $K$ anti-diagonal slices $x + y \in [2s/K, 2(s+1)/K)$ satisfying slice diameter and inter-slice monotonicity bounds.
2. **Upper variational slice-chain reduction** (`ProbabilityTheory.exists_slice_chain_upper_bound`): slicing any strict planar chain in $[0, 1)^2$ along $K$ anti-diagonals and rounding endpoints to an $M \times M$ grid produces a valid template whose box density upper-bound variational sum is at most $K_\rho + \eta / 2$ (via piecewise-linear interpolation and `monotonePathVariationalScore_le`), yielding a finite template pigeonhole implication whenever $\mathrm{LIS}_{\mathrm{fin}}(S) \ge \sqrt{R}(K_\rho + \eta)$.

**Main declarations**

- `ProbabilityTheory.SliceChainTemplate`, `ProbabilityTheory.sliceChainTemplateBox`, `ProbabilityTheory.sliceChainTemplateBox_def`, `ProbabilityTheory.mem_sliceChainTemplateBox`, `ProbabilityTheory.sliceChainBoxDensityBound`, `ProbabilityTheory.sliceChainBoxDensityBound_def`, `ProbabilityTheory.IsSliceChainTemplate`, `ProbabilityTheory.isSliceChainTemplate_def`, `ProbabilityTheory.exists_slice_chain_upper_bound`.

**Sources**: [Romik 2014](https://doi.org/10.1017/cbo9781139872003), *The Surprising Mathematics of Longest Increasing Subsequences*; [Steele 1997](https://doi.org/10.1137/1.9781611970029), *Probability Theory and Combinatorial Optimization*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Deuschel & Zeitouni 1995](https://doi.org/10.1214/aop/1176988293), *Limiting Curves for I.I.D. Records*; [Logan & Shepp 1977](https://doi.org/10.1016/0001-8708(77)90030-5), *A variational problem for random Young tableaux*; [Johansson 1998](https://doi.org/10.4310/mrl.1998.v5.n1.a6), *The longest increasing subsequence in a random permutation and a unitary random matrix model*


### Variational Equivalence and $C_b^1$ Extension for Planar LIS Densities

`PaperLib.Probability.IncreasingSubsequence.Variational` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/IncreasingSubsequence/Variational.lean) · 33 public theorems · 11 definitions · 985 lines

Flags: 1 formalization caveat

Standard Lean axioms analytic foundations establishing all three parts of the Deuschel–Zeitouni regularity and variational equivalence lemma for $C_b^1$ bounded-below probability densities on $[0, 1]^2$:

1. **Automatic $C_b^1([0, 1]^2)$ boundedness and Lipschitz continuity**: every density satisfying `ProbabilityTheory.IsCb1PosSquareDensity` is bounded on $[0, 1]^2$, has bounded Fréchet derivative within $[0, 1]^2$, and is globally Lipschitz on $[0, 1]^2$ (`ProbabilityTheory.IsCb1PosSquareDensity.exists_abs_le`, `ProbabilityTheory.IsCb1PosSquareDensity.exists_norm_fderivWithin_le`, `ProbabilityTheory.IsCb1PosSquareDensity.exists_lipschitzOnWith`).
2. **Global $C^1(\mathbb{R})$ extension of paths**: every $C^1$ coordinatewise non-decreasing path $\psi : [0, 1] \to \mathbb{R}^2$ joining $(0, 0)$ to $(1, 1)$ (`ProbabilityTheory.IsC1OnUnitIntervalSquarePath`) extends via affine tangent rays (`ProbabilityTheory.extendSquarePath`) to a globally $C^1(\mathbb{R})$ admissible path (`ProbabilityTheory.contDiff_extendSquarePath`), yielding exact equality of `ProbabilityTheory.variationalSquareLISConst` with the supremum over $C^1([0, 1])$ paths (`ProbabilityTheory.variationalSquareLISConst_eq_sSup_c1On`).
3. **Equivalence with Lipschitz and arbitrary monotone curves**: using double-Steklov smoothing of coordinatewise clamped monotone paths and Fatou's lemma, every monotone path $\gamma : [0, 1] \to [0, 1]^2$ from $(0, 0)$ to $(1, 1)$ (`ProbabilityTheory.IsMonotoneSquarePath`) has variational score `ProbabilityTheory.monotonePathVariationalScore` bounded above by `ProbabilityTheory.variationalSquareLISConst` (`ProbabilityTheory.IsCb1PosSquareDensity.monotonePathVariationalScore_le`), establishing equality of the variational suprema over $C^1$, Lipschitz (`ProbabilityTheory.IsLipschitzSquarePath`), and arbitrary monotone paths (`ProbabilityTheory.IsCb1PosSquareDensity.variationalSquareLISConst_eq_sSup_lipschitz`, `ProbabilityTheory.IsCb1PosSquareDensity.variationalSquareLISConst_eq_sSup_monotone`), illustrated on discontinuous jump (`ProbabilityTheory.jumpSquarePath`), piecewise-linear corner (`ProbabilityTheory.cornerSquarePath`), and diagonal benchmark paths.

**Main declarations**

- `ProbabilityTheory.IsCb1PosSquareDensity.exists_abs_le`, `ProbabilityTheory.IsCb1PosSquareDensity.exists_norm_fderivWithin_le`, `ProbabilityTheory.IsCb1PosSquareDensity.exists_lipschitzOnWith`.
- `ProbabilityTheory.IsC1OnUnitIntervalSquarePath`, `ProbabilityTheory.extendSquarePath`, `ProbabilityTheory.contDiff_extendSquarePath`, `ProbabilityTheory.deriv_fst_extendSquarePath`, `ProbabilityTheory.deriv_snd_extendSquarePath`, `ProbabilityTheory.IsC1OnUnitIntervalSquarePath.isAdmissibleSquarePath_extendSquarePath`, `ProbabilityTheory.variationalSquareLISConst_eq_sSup_c1On`.
- `ProbabilityTheory.IsMonotoneSquarePath`, `ProbabilityTheory.IsLipschitzSquarePath`, `ProbabilityTheory.monotonePathVariationalScore`, `ProbabilityTheory.IsCb1PosSquareDensity.monotonePathVariationalScore_le`, `ProbabilityTheory.IsCb1PosSquareDensity.variationalSquareLISConst_eq_sSup_lipschitz`, `ProbabilityTheory.IsCb1PosSquareDensity.variationalSquareLISConst_eq_sSup_monotone`, `ProbabilityTheory.jumpSquarePath`, `ProbabilityTheory.cornerSquarePath`.

**Sources**: [Romik 2014](https://doi.org/10.1017/cbo9781139872003), *The Surprising Mathematics of Longest Increasing Subsequences*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Steele 1997](https://doi.org/10.1137/1.9781611970029), *Probability Theory and Combinatorial Optimization*; [Deuschel & Zeitouni 1995](https://doi.org/10.1214/aop/1176988293), *Limiting Curves for I.I.D. Records*; [Logan & Shepp 1977](https://doi.org/10.1016/0001-8708(77)90030-5), *A variational problem for random Young tableaux*


### Riemann Box Variational Approximation for Planar LIS

`PaperLib.Probability.IncreasingSubsequence.VariationalApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/IncreasingSubsequence/VariationalApproximation.lean) · 1 public theorems · 0 definitions · 412 lines

Deterministic analytic discretization lemma approximating the variational supremum `ProbabilityTheory.variationalSquareLISConst` from below by monotone axis-aligned box partitions on $[0, 1]^2$.

**Main declarations**

- `ProbabilityTheory.exists_admissible_riemann_boxes`.

**Sources**: [Romik 2014](https://doi.org/10.1017/cbo9781139872003), *The Surprising Mathematics of Longest Increasing Subsequences*; [Steele 1997](https://doi.org/10.1137/1.9781611970029), *Probability Theory and Combinatorial Optimization*; [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Deuschel & Zeitouni 1995](https://doi.org/10.1214/aop/1176988293), *Limiting Curves for I.I.D. Records*; [Logan & Shepp 1977](https://doi.org/10.1016/0001-8708(77)90030-5), *A variational problem for random Young tableaux*


