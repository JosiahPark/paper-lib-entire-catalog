# Toral Mixing

Area `PaperLib.Dynamics.ToralMixing` of DeepMind's PaperLib: 11 modules, 346 public theorems, 86 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnalyticSpace` | 69 | Analytic Function Spaces and Lattice Geometric Series on the Unit Torus |
| `ErgodicEndomorphism` | 27 | Double-Exponential Mixing for Ergodic Toral Endomorphisms and Higher-Rank Actions |
| `FourierEscape` | 18 | Correlations, Quantitative Mixing, and the Fourier Escape Lemma on the Unit Torus |
| `HigherRankOrbit` | 13 | Dual-Orbit Lower Bounds for Higher-Rank Commuting Toral Actions |
| `KatznelsonDiophantine` | 52 | Spectral Splitting, Unstable Jordan Bounds, and Katznelson's Diophantine Estimate |
| `MixingHierarchy` | 28 | Mixing Hierarchy: Analytic Double-Exponential Mixing Implies $C^\infty$ Superexponential Mixing |
| `PositiveConeAnosov` | 37 | Positive-Cone Area-Preserving Anosov Diffeomorphisms on the Two-Torus |
| `PositiveConeCocycle` | 48 | Non-Autonomous Positive-Cone Matrix Cocycles and Green's Operator |
| `PositiveConeEntropy` | 25 | Metric Entropy Lower Bounds and Over-Expanding Fixed Points for Positive-Cone Anosov Maps |
| `ToralEntropy` | 25 | Topological and Metric Entropy of Positive Toral Automorphisms and Anosov Maps |
| `UniqueMME` | 4 | Unique Measure of Maximal Entropy and Strict Metric Entropy Drop on the Two-Torus |

### Analytic Function Spaces and Lattice Geometric Series on the Unit Torus

`PaperLib.Dynamics.ToralMixing.AnalyticSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ToralMixing/AnalyticSpace.lean) · 69 public theorems · 14 definitions · 1,230 lines

This module develops the Fourier-analytic spaces and geometric-series estimates on the $d$-dimensional unit torus `UnitAddTorus (Fin d) = (ℝ / ℤ)^d` equipped with its normalized Haar/Lebesgue probability measure `volume`:

1. **Integer lattice $\ell^1$ norm and higher-dimensional geometric series**: exact evaluation of $\sum_{k \in \mathbb{Z}^d} \eta^{|k|_1} = ((1+\eta)/(1-\eta))^d$, the punctured sum `UnitAddTorus.torusGeomSum`, and the tail bound $\sum_{|k|_1 \ge R} \eta^{|k|_1} \le D_{\eta, d} \eta^{R/d}$ (`UnitAddTorus.torusGeomTailConst`).
2. **Fourier criterion for Lebesgue/Haar measure invariance**: a measurable map $T : \mathbb{T}^d \to \mathbb{T}^d$ preserves `volume` if and only if $\int_{\mathbb{T}^d} e_k(T z)\, d\mu(z) = \delta_{k, 0}$ for every $k \in \mathbb{Z}^d$ (`UnitAddTorus.measurePreserving_iff_forall_integral_mFourier`).
3. **Analytic space $\mathcal{H}_\theta(\mathbb{T}^d)$ and hyperfunction space $\mathcal{H}_{\theta^{-1}}(\mathbb{T}^d)$**: modeled directly on `Lp ℂ 2 (volume : Measure (UnitAddTorus (Fin d)))` and dual sequences `(Fin d → ℤ) → ℂ`, with weighted Cauchy--Schwarz (`UnitAddTorus.norm_hyperfunctionPairing_le`), continuous embeddings $\mathcal{H}_\theta \hookrightarrow L^2 \hookrightarrow \mathcal{H}_{\theta^{-1}}$, linearity, centering, and monotonicity in $\theta$.

**Main declarations**

- `UnitAddTorus.intL1Norm`, `UnitAddTorus.torusGeomSum`, `UnitAddTorus.torusGeomTailConst`, `UnitAddTorus.summable_pow_intL1Norm`, `UnitAddTorus.tsum_pow_intL1Norm_eq`, `UnitAddTorus.tsum_pow_intL1Norm_ne_zero`, `UnitAddTorus.tsum_pow_intL1Norm_tail_le`.
- `UnitAddTorus.integral_mFourier_volume`, `UnitAddTorus.measurePreserving_iff_forall_integral_mFourier`.
- `UnitAddTorus.IsInAnalyticSpace`, `UnitAddTorus.analyticNormSq`, `UnitAddTorus.analyticNorm`, `UnitAddTorus.IsZeroMean`, `UnitAddTorus.IsHyperfunction`, `UnitAddTorus.hyperfunctionNormSq`, `UnitAddTorus.hyperfunctionNorm`, `UnitAddTorus.hyperfunctionPairing`, `UnitAddTorus.norm_hyperfunctionPairing_le`, `UnitAddTorus.norm_le_analyticNorm`, `UnitAddTorus.hyperfunctionNorm_mFourierCoeff_le_norm`, `UnitAddTorus.analyticNorm_mFourierLp`, `UnitAddTorus.isInAnalyticSpace_mFourierLp`, `UnitAddTorus.analyticNorm_le_of_le`, `UnitAddTorus.summable_mFourierCoeff_of_isInAnalyticSpace`.

**Literature-linked results**

- *theorem, close match* — Multidimensional Parseval identity on T^d, character characterization of Haar-preserving maps, geometric lattice-sum tail bounds, and Cauchy–Schwarz boundedness of the analytic-hyperfunction pairing. (7 declarations; Katznelson 2004)

**Sources**: [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*


### Double-Exponential Mixing for Ergodic Toral Endomorphisms and Higher-Rank Actions

`PaperLib.Dynamics.ToralMixing.ErgodicEndomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ToralMixing/ErgodicEndomorphism.lean) · 27 public theorems · 3 definitions · 947 lines

This module combines the Fourier escape framework (`PaperLib.Dynamics.ToralMixing.FourierEscape`), the mixing hierarchy (`PaperLib.Dynamics.ToralMixing.MixingHierarchy`), and the spectral splitting / Katznelson Diophantine estimate (`PaperLib.Dynamics.ToralMixing.KatznelsonDiophantine`) to prove double-exponential mixing on analytic spaces $\mathcal{H}_\theta(\mathbb{T}^d)$ and quantitative superexponential mixing on $C^\infty(\mathbb{T}^d)$ for every ergodic nonsingular integer toral endomorphism $T \in \mathrm{M}(d, \mathbb{Z})$ with $\det T \ne 0$:

1. **Lind's Fourier escape argument**: combining norm equivalence on $E^u$, the unstable Jordan lower bound, and Katznelson's Diophantine lemma gives $|B^n k|_1 \ge c \, n^{-q} \Lambda^n |k|_1^{-r}$ (`UnitAddTorus.exists_pow_mulVec_intL1Norm_lower_bound`) and the frequency gap `UnitAddTorus.exists_fourierGap_ergodic_matrixEndomorphism` at radius $R_n = a \, n^{-q/(r+1)} \Lambda^{n/(r+1)}$.
2. **Main theorem (double-exponential mixing)**: refined correlation decay `UnitAddTorus.torusCorrelation_le_ergodic_matrixEndomorphism`, double-exponential mixing for every $0 < \gamma < (\log \Lambda) / (r + 1)$ (`UnitAddTorus.isDoubleExpMixingWith_ergodic_matrixEndomorphism`), and attainment of the boundary exponent $\gamma = (\log \Lambda) / (r + 1)$ when $q = 0$ (`UnitAddTorus.isDoubleExpMixingWith_ergodic_matrixEndomorphism_of_jordanSlack_zero`).
3. **Quantitative $C^\infty$ superexponential mixing**: `UnitAddTorus.smooth_superexpMixing_ergodic_matrixEndomorphism` for every $\alpha > 0$ and integer $m > \alpha (r + 1) / \log \Lambda$.
4. **Higher-rank toral actions**: abstract orbit-growth-implies-mixing principle (`UnitAddTorus.torusSingleCorrelation_le_of_matrixOrbitGrowth`) and its specializations to higher-rank automorphism actions (`UnitAddTorus.torusSingleCorrelation_multiAutomorphism_le_of_orbitGrowth`) and nonsingular endomorphism actions (`UnitAddTorus.torusSingleCorrelation_multiEndomorphism_le_of_orbitGrowth`).
5. **Arnold's cat map witness**: exact spectral invariants of `TauCeti.catMap` ($r = 1$, $\Lambda = (3 + \sqrt{5}) / 2$, $q = 0$) and double-exponential mixing at $\gamma = \frac{1}{2} \log \frac{3 + \sqrt{5}}{2}$ (`UnitAddTorus.isDoubleExpMixingWith_catMap`).

**Main declarations**

- `UnitAddTorus.mFourierCoeff_mFourier_matrixEndomorphism`, `UnitAddTorus.mFourierCoeff_mFourier_matrixEndomorphism_iterate`, `UnitAddTorus.exists_pow_mulVec_intL1Norm_lower_bound`, `UnitAddTorus.exists_fourierGap_ergodic_matrixEndomorphism`.
- `UnitAddTorus.torusCorrelation_le_ergodic_matrixEndomorphism`, `UnitAddTorus.isDoubleExpMixingWith_ergodic_matrixEndomorphism`, `UnitAddTorus.isDoubleExpMixingWith_ergodic_matrixEndomorphism_of_jordanSlack_zero`, `UnitAddTorus.smooth_superexpMixing_ergodic_matrixEndomorphism`.
- `UnitAddTorus.natL1Norm`, `UnitAddTorus.multiEndomorphismMatrix`, `UnitAddTorus.multiAutomorphismGL`, `UnitAddTorus.torusSingleCorrelation_le_of_matrixOrbitGrowth`, `UnitAddTorus.torusSingleCorrelation_multiAutomorphism_le_of_orbitGrowth`, `UnitAddTorus.torusSingleCorrelation_multiEndomorphism_le_of_orbitGrowth`.
- `UnitAddTorus.charpoly_toComplexMatrix_catMap`, `UnitAddTorus.minpoly_toComplexMatrix_catMap`, `UnitAddTorus.csMinpoly_catMap`, `UnitAddTorus.uMinpoly_catMap`, `UnitAddTorus.csDegree_catMap`, `UnitAddTorus.minUnstableModulus_catMap`, `UnitAddTorus.unstableJordanSlack_catMap`, `UnitAddTorus.isDoubleExpMixingWith_catMap`, `UnitAddTorus.isDoubleExpMixingWith_catMapGL`.

**Literature-linked results**

- *theorem, close match* — Super-exponential (double-exponential on analytic observables) decay of correlations for ergodic toral endomorphisms via Katznelson dual frequency escape, multi-parameter correlation bounds, and explicit spectral rate log phi for Arnold cat map. (8 declarations; Lind 1982)

**Sources**: [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Schmidt 1995](https://doi.org/10.1007/978-3-0348-0277-2), *Dynamical Systems of Algebraic Origin*; [Lind 1982](https://doi.org/10.1017/s0143385700009573), *Dynamical properties of quasihyperbolic toral automorphisms*


### Correlations, Quantitative Mixing, and the Fourier Escape Lemma on the Unit Torus

`PaperLib.Dynamics.ToralMixing.FourierEscape` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ToralMixing/FourierEscape.lean) · 18 public theorems · 6 definitions · 873 lines

This module develops quantitative mixing and the abstract Fourier escape lemma on the $d$-dimensional unit torus `UnitAddTorus (Fin d) = (ℝ / ℤ)^d` equipped with its normalized Haar/Lebesgue probability measure `volume`, building on and publicly re-exporting `PaperLib.Dynamics.ToralMixing.AnalyticSpace`:

- The correlation function `UnitAddTorus.torusSingleCorrelation` / `UnitAddTorus.torusCorrelation` and its zero-mean reduction `UnitAddTorus.torusSingleCorrelation_eq_zeroMean`.
- Quantitative mixing predicates `UnitAddTorus.IsDoubleExpMixingWith`, `UnitAddTorus.IsDoubleExpMixing`, `UnitAddTorus.IsSharpDoubleExpMixingExponent`, and `UnitAddTorus.IsExpMixingAnalytic` (with `UnitAddTorus.IsExpMixingAnalytic.isStronglyMixing`).
- The Hilbert--Schmidt Koopman correlation bound `UnitAddTorus.torusSingleCorrelation_le_hilbertSchmidt`.
- The abstract Fourier escape lemma (`UnitAddTorus.torusSingleCorrelation_le_of_fourierGap`, `UnitAddTorus.torusCorrelation_le_of_fourierGap`).

**Main declarations**

- `UnitAddTorus.torusSingleCorrelation`, `UnitAddTorus.torusCorrelation`, `UnitAddTorus.torusSingleCorrelation_eq_zeroMean`.
- `UnitAddTorus.IsDoubleExpMixingWith`, `UnitAddTorus.IsDoubleExpMixing`, `UnitAddTorus.IsSharpDoubleExpMixingExponent`, `UnitAddTorus.IsExpMixingAnalytic`, `UnitAddTorus.IsDoubleExpMixingWith.mono`, `UnitAddTorus.IsSharpDoubleExpMixingExponent.unique`, `UnitAddTorus.IsExpMixingAnalytic.isStronglyMixing`.
- `UnitAddTorus.summable_hilbertSchmidt_koopman`, `UnitAddTorus.torusSingleCorrelation_le_hilbertSchmidt`, `UnitAddTorus.torusSingleCorrelation_le_of_fourierGap`, `UnitAddTorus.torusCorrelation_le_of_fourierGap`.

**Literature-linked results**

- *theorem, close match* — Hilbert–Schmidt Koopman bound and deduction of single-pair and higher-order double-exponential correlation decay from linear escape of dual Fourier frequencies. (6 declarations; Lind 1982)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Lind 1982](https://doi.org/10.1017/s0143385700009573), *Dynamical properties of quasihyperbolic toral automorphisms*


### Dual-Orbit Lower Bounds for Higher-Rank Commuting Toral Actions

`PaperLib.Dynamics.ToralMixing.HigherRankOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ToralMixing/HigherRankOrbit.lean) · 13 public theorems · 7 definitions · 1,406 lines

This module proves unconditional exponential-polynomial lower bounds along dual Fourier orbits for pairwise commuting higher-rank toral automorphism actions (`GL (Fin d) ℤ`) and pairwise commuting nonsingular higher-rank toral endomorphism actions (`Matrix (Fin d) (Fin d) ℤ`).

**Main declarations**

- `UnitAddTorus.ratDualGL`, `UnitAddTorus.multiRatDualGL`.
- `UnitAddTorus.exists_multiAutomorphismGL_orbit_lower_bound`.
- `UnitAddTorus.exists_multiEndomorphismMatrix_orbit_lower_bound`.
- `UnitAddTorus.exists_multiAutomorphismGL_orbit_lower_bound_catMapGL`, `UnitAddTorus.not_forall_det_one_sub_multiAutomorphismGL_one`.

**Literature-linked results**

- *theorem, close match* — Uniform exponential lower bounds on dual lattice orbits under totally irreducible (no nontrivial finite-orbit character) commuting Z^r toral automorphism and endomorphism actions. (4 declarations; Berend 1983)

**Sources**: [Schmidt 1995](https://doi.org/10.1007/978-3-0348-0277-2), *Dynamical Systems of Algebraic Origin*; [Berend 1983](https://doi.org/10.1090/s0002-9947-1983-0716835-6), *Multi-Invariant Sets on Tori*


### Spectral Splitting, Unstable Jordan Bounds, and Katznelson's Diophantine Estimate

`PaperLib.Dynamics.ToralMixing.KatznelsonDiophantine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ToralMixing/KatznelsonDiophantine.lean) · 52 public theorems · 13 definitions · 1,480 lines

Flags: 1 formalization caveat

Algebraic and spectral infrastructure for ergodic nonsingular integer toral endomorphisms $T \in \mathrm{M}(d, \mathbb{Z})$ with $\det T \ne 0$:

1. **Ergodicity characterization** (`UnitAddTorus.ergodic_matrixEndomorphism_tfae`): six-way equivalence between ergodicity, weak/strong mixing, no periodic nonzero dual vectors under `Tᵀ`, `det (1 - T ^ m) ≠ 0` (`m > 0`), and no root-of-unity eigenvalues of `Tᵀ`.
2. **Center-stable / unstable spectral splitting**: `minpoly ℂ (toComplexMatrix B) = csMinpoly B * uMinpoly B`, invariant direct sum `ℂ^d = csSubspace B ⊕ uSubspace B`, projections `csProj B` / `uProj B`, and invariants `csDegree B`, `minUnstableModulus B`, `unstableJordanSlack B`.
3. **Structural lemma** (`UnitAddTorus.exists_unstable_pow_mulVec_lower_bound`): `‖Bℂ^n v‖ ≥ C_u * n^(-q) * Λ^n * ‖v‖` for `v ∈ uSubspace B` and `n ≥ 1`.
4. **Katznelson's Diophantine estimate** (`UnitAddTorus.exists_katznelson_lower_bound`): `‖uProj B k‖ ≥ c_K * ‖k‖^(-r)` for all nonzero `k : d → ℤ`.

**Public declarations** (extracted from source; the module docstring lists none)

`ergodic_matrixEndomorphism_tfae`, `isStronglyMixing_of_ergodic_matrixEndomorphism`, `ergodic_matrixEndomorphism_iff_no_periodic_dual`, `ergodic_matrixEndomorphism_iff_det_one_sub_pow_ne_zero`, `ergodic_matrixEndomorphism_iff_no_rootOfUnity_eigenvalue`, `csFactor`, `uFactor`, `csFactor_mul_uFactor`, `isCoprime_csFactor_uFactor`, `toComplexMatrix`, `csMinpoly`, `uMinpoly`, `csDegree`, `csMinpoly_mul_uMinpoly`, `csSubspace`, `uSubspace`, `isCompl_csSubspace_uSubspace`, `csProj`, `uProj`, `aeval_eq_zero_on_csSubspace_iff`, `exists_pos_mul_norm_uProj_le`, `mem_roots_minpoly_iff_isRoot_charpoly`, `mem_roots_uMinpoly_iff`, `uSubspace_ne_bot_iff_roots_uMinpoly_nonempty`, `minUnstableModulus`, `unstableJordanSlack`, `one_lt_minUnstableModulus_of_uSubspace_ne_bot`, `minUnstableModulus_le_norm_of_mem_roots_uMinpoly`, `csDegree_lt_card_of_uSubspace_ne_bot`, `uSubspace_ne_bot_of_no_rootOfUnity_eigenvalue`, `uSubspace_ne_bot_of_ergodic`, `exists_unstable_pow_mulVec_lower_bound`, `exists_katznelson_lower_bound`

**Literature-linked results**

- *theorem, close match* — Halmos characterization of ergodicity and strong mixing for surjective toral endomorphisms by absence of periodic dual characters or root-of-unity eigenvalues. (4 declarations; Halmos 1943)
- *theorem, exact match* — Katznelson Diophantine lower bound ||pi_u(v)|| >= c ||v||^{-d_{cs}} on nonzero integer vectors for matrices without root-of-unity eigenvalues, together with iterated unstable growth. (4 declarations; Katznelson 1971)

**Sources**: [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Katznelson 1971](https://doi.org/10.1007/bf02771569), *Ergodic automorphisms of T^n are Bernoulli shifts*; [Halmos 1943](https://doi.org/10.1090/s0002-9904-1943-07995-5), *On automorphisms of compact groups*


### Mixing Hierarchy: Analytic Double-Exponential Mixing Implies $C^\infty$ Superexponential Mixing

`PaperLib.Dynamics.ToralMixing.MixingHierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ToralMixing/MixingHierarchy.lean) · 28 public theorems · 8 definitions · 1,054 lines

This module builds on `PaperLib.Dynamics.ToralMixing.FourierEscape` to establish the mixing hierarchy on `UnitAddTorus (Fin d)`:

1. **Sobolev spaces $H^m(\mathbb{T}^d)$ and Fourier truncation $P_N$**: the $H^m$ Sobolev norm `UnitAddTorus.sobolevNorm` and membership `UnitAddTorus.IsInSobolevSpace`, together with the Fourier truncation operator `UnitAddTorus.fourierTrunc`, its $L^2$ contraction (`UnitAddTorus.norm_fourierTrunc_le`), its analytic norm estimate `UnitAddTorus.analyticNorm_fourierTrunc_le`, and its Sobolev remainder bound `UnitAddTorus.norm_sub_fourierTrunc_le`.
2. **Sobolev superexponential mixing from analytic double-exponential mixing**: `UnitAddTorus.sobolev_superexpMixing_of_doubleExpMixing` shows that double-exponential mixing with exponent $\gamma > 0$ on $\mathcal{H}_\theta$ implies exponential decay at every rate $\alpha > 0$ on $H^m(\mathbb{T}^d)$ for any integer $m > \alpha / \gamma$.
3. **$C^\infty(\mathbb{T}^d)$ superexponential mixing**: smooth $\mathbb{Z}^d$-periodic functions (`UnitAddTorus.IsPeriodicSmooth`), canonical $C^m$ norms (`UnitAddTorus.periodicCmNorm`), iterated coordinate integration by parts (`UnitAddTorus.mFourierCoeff_iteratedCoordDeriv`), the embedding `UnitAddTorus.sobolevNorm_le_const_mul_periodicCmNorm`, and the $C^\infty$ superexponential mixing theorem `UnitAddTorus.smooth_superexpMixing_of_doubleExpMixing`.
4. **Nontrivial witnesses**: `UnitAddTorus.not_isDoubleExpMixing_id_fin_one` (negative witness: the identity map on `UnitAddTorus (Fin 1)` is not double exponentially mixing) and `UnitAddTorus.exists_nontrivial_analytic_zeroMean_witness` (positive witness on `UnitAddTorus (Fin 1)`).

**Main declarations**

- `UnitAddTorus.sobolevNormSq`, `UnitAddTorus.sobolevNorm`, `UnitAddTorus.IsInSobolevSpace`, `UnitAddTorus.norm_le_sobolevNorm`, `UnitAddTorus.intL1BallFinset`, `UnitAddTorus.fourierTrunc`, `UnitAddTorus.mFourierCoeff_fourierTrunc`, `UnitAddTorus.isInAnalyticSpace_fourierTrunc`, `UnitAddTorus.norm_fourierTrunc_le`, `UnitAddTorus.analyticNorm_fourierTrunc_le`, `UnitAddTorus.norm_sub_fourierTrunc_le`, `UnitAddTorus.sobolev_superexpMixing_of_doubleExpMixing`.
- `UnitAddTorus.IsPeriodicSmooth`, `UnitAddTorus.periodicCmNorm`, `UnitAddTorus.smoothToLp`, `UnitAddTorus.mFourierCoeff_iteratedCoordDeriv`, `UnitAddTorus.isInSobolevSpace_smoothToLp`, `UnitAddTorus.sobolevNorm_le_const_mul_periodicCmNorm`, `UnitAddTorus.smooth_superexpMixing_of_doubleExpMixing`.
- `UnitAddTorus.not_isDoubleExpMixing_id_fin_one`, `UnitAddTorus.exists_nontrivial_analytic_zeroMean_witness`.

**Literature-linked results**

- *theorem, close match* — Transference of double-exponential mixing on analytic observables via optimal frequency-ball truncation to super-exponential correlation decay exp(-c s e^{gamma n}) on Sobolev H^s(T^d) and C^m(T^d) observables. (5 declarations; Lind 1982)

**Sources**: [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Lind 1982](https://doi.org/10.1017/s0143385700009573), *Dynamical properties of quasihyperbolic toral automorphisms*


### Positive-Cone Area-Preserving Anosov Diffeomorphisms on the Two-Torus

`PaperLib.Dynamics.ToralMixing.PositiveConeAnosov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ToralMixing/PositiveConeAnosov.lean) · 37 public theorems · 8 definitions · 1,422 lines

This module develops smooth $\mathbb{Z}^2$-equivariant diffeomorphisms on `EuclideanTorus 2` and `UnitAddTorus (Fin 2)`, smooth Anosov splittings, and the positive-cone hyperbolicity criterion: any $C^2$ area-preserving $\mathbb{Z}^2$-equivariant diffeomorphism $F : \mathbb{R}^2 \simeq_t \mathbb{R}^2$ whose Jacobian matrix satisfies $\det DF(x) = 1$ and lies entrywise above a positive matrix $M$ with column and row sums strictly exceeding $1$ admits a continuous $\mathbb{Z}^2$-periodic invariant Anosov splitting, is two-sided expansive, satisfies two-sided shadowing (hence is topologically Anosov), and is topologically conjugate to the linear toral automorphism induced by its homology matrix $A$.

**Main declarations**

- `Dynamics.IsToralLiftEquivariant`, `Dynamics.toralHomeomorphOfLift`, `Dynamics.unitAddTorusHomeomorphOfLift`: $\mathbb{Z}^2$-equivariance of lifts and the induced toral homeomorphisms on `EuclideanTorus 2` and `UnitAddTorus (Fin 2)`.
- `Dynamics.jacobianMatrix2`, `Dynamics.IsSmoothAnosovTorusTwo`, `Dynamics.HasPositiveDetOneJacobian`: $2 \times 2$ Jacobian matrices in the standard Euclidean basis, smooth Anosov toral diffeomorphisms, and the positive-cone Jacobian criterion.
- `Dynamics.isSmoothAnosovTorusTwo_of_hasPositiveDetOneJacobian`: smooth Anosov splitting from nested positive-cone intersections.
- `Dynamics.isTwoSidedExpansive_toralHomeomorphOfLift`, `Dynamics.hasTwoSidedShadowing_toralHomeomorphOfLift`, `Dynamics.isTopologicalAnosov_of_hasPositiveDetOneJacobian`: global two-sided expansivity, Banach-contraction shadowing via the non-autonomous Green's operator, and topological Anosov property.
- `Dynamics.exists_topologicalConjugacy_toralAuto_of_hasPositiveDetOneJacobian`, `Dynamics.exists_topologicalConjugacy_matrixEndomorphism_of_hasPositiveDetOneJacobian`: topological conjugacy to `toralAuto hA` and `UnitAddTorus.matrixEndomorphism A`.
- `Dynamics.hasPositiveDetOneJacobian_catMap`, `Dynamics.isSmoothAnosovTorusTwo_catMap`, `Dynamics.not_isSmoothAnosovTorusTwo_one`: nontrivial positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Positive-cone verification of the Anosov splitting on T^2, two-sided expansiveness, shadowing, and Franks topological conjugacy to the induced hyperbolic linear toral automorphism. (7 declarations; Bowen 1970)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*; [Bowen 1970](https://doi.org/10.2307/2373370), *Markov Partitions for Axiom A Diffeomorphisms*


### Non-Autonomous Positive-Cone Matrix Cocycles and Green's Operator

`PaperLib.Dynamics.ToralMixing.PositiveConeCocycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ToralMixing/PositiveConeCocycle.lean) · 48 public theorems · 18 definitions · 1,020 lines

Flags: 2 formalization caveats

This module develops the linear-algebraic hyperbolic dichotomy engine for non-autonomous sequences $B : \mathbb{Z} \to \mathrm{SL}_2(\mathbb{R})$ of determinant-one $2 \times 2$ real matrices bounded entrywise from below by a strictly positive matrix $M$ whose column and row sums exceed $1$. Nested positive-cone intersections produce invariant unstable and stable unit vector fields `euSeq B` and `esSeq B` with uniform exponential expansion/contraction and a uniform transversality lower bound on $|\det_2(e_n^u, e_n^s)|$, yielding a uniformly bounded discrete Green's operator `greenOp B` inverting $(Lv)_n = v_{n+1} - B_n v_n$ on bounded sequences.

**Main declarations**

- `Dynamics.mulE2CLM`, `Dynamics.inv2`, `Dynamics.flipMat`, `Dynamics.flipVecCLM`, `Dynamics.det2`: planar matrix action, adjugate inverse, reflection duality, and planar determinant on `EuclideanSpace ℝ (Fin 2)`.
- `Dynamics.cocycleFwd`, `Dynamics.cocycleBwd`, `Dynamics.revSeq`: forward and backward cocycles and the time-reversed reflected sequence.
- `Dynamics.uApprox`, `Dynamics.euSeq`, `Dynamics.esSeq`: nested positive-cone approximants and the invariant unstable and stable unit vector fields.
- `Dynamics.projU`, `Dynamics.projS`, `Dynamics.greenS`, `Dynamics.greenU`, `Dynamics.greenOp`, `Dynamics.greenOp_props`: spectral projections and discrete Green's operator.

**Literature-linked results**

- *theorem, close match* — Geometric Cauchy convergence of positive-cone direction approximants, cocycle invariance and uniform exponential expansion/contraction of euSeq and esSeq, uniform angle separation, and boundedness of the discrete Green operator solving the cohomological equation. (9 declarations; Katok & Hasselblatt 1995)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Viana 2014](https://doi.org/10.1017/cbo9781139976602), *Lectures on Lyapunov Exponents*


### Metric Entropy Lower Bounds and Over-Expanding Fixed Points for Positive-Cone Anosov Maps

`PaperLib.Dynamics.ToralMixing.PositiveConeEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ToralMixing/PositiveConeEntropy.lean) · 25 public theorems · 5 definitions · 1,477 lines

This module establishes quantitative metric entropy and Bowen-ball volume estimates for smooth positive-cone area-preserving diffeomorphisms on the two-torus `UnitAddTorus (Fin 2)`:

1. **Perron–Frobenius eigenvalue** `Dynamics.perronEigenvalue2x2`: the leading eigenvalue of a $2 \times 2$ real matrix with strictly positive entries, together with its strictly positive right and left eigenvectors, strict entrywise monotonicity, and continuity.
2. **Metric entropy lower bound** (`Dynamics.kolmogorovSinaiEntropy_ge_log_perronEigenvalue2x2`): for any volume-preserving positive-cone Anosov diffeomorphism $T$ on `UnitAddTorus (Fin 2)` whose lift satisfies `HasPositiveDetOneJacobian F A M`, its Kolmogorov–Sinai metric entropy satisfies $\log \rho(M) \le h_{\mathrm{vol}}(T)$, proved via elementary Fubini/Tonelli slicing along diagonal $(1, 1)$-lines and the fundamental theorem of calculus on a fine grid partition.
3. **Over-expanding fixed-point obstruction** (`Dynamics.exists_volume_bowenBall_le_of_overexpanding_fixedPt`, `Dynamics.exists_volume_bowenBall_ge_matrixEndomorphism`, `Dynamics.not_measurePreserving_conjugacy_of_overexpanding_fixedPt`): if a $C^1$ toral diffeomorphism has a fixed point modulo $\mathbb{Z}^2$ whose positive Jacobian matrix has Perron eigenvalue strictly exceeding that of a positive matrix $A_0 \in \mathrm{SL}_2(\mathbb{Z})$, then its Bowen balls around the fixed point decay strictly faster than those of `UnitAddTorus.matrixEndomorphism A₀`, ruling out any volume-preserving topological conjugacy between the two maps.

**Main declarations**

- `Dynamics.perronEigenvalue2x2`: leading Perron–Frobenius eigenvalue of a $2 \times 2$ real matrix.
- `Dynamics.kolmogorovSinaiEntropy_ge_log_perronEigenvalue2x2`: metric entropy lower bound `ENNReal.ofReal (Real.log (perronEigenvalue2x2 M)) ≤ kolmogorovSinaiEntropy T volume`.
- `Dynamics.unitAddTorusDist`, `Dynamics.unitAddTorusBowenBall`: flat metric and open $n$-step Bowen balls on `UnitAddTorus (Fin 2)`.
- `Dynamics.exists_volume_bowenBall_le_of_overexpanding_fixedPt`: exponential upper bound on Bowen-ball volume around an over-expanding fixed point.
- `Dynamics.exists_volume_bowenBall_ge_matrixEndomorphism`: exponential lower bound on Bowen-ball volume for positive $\mathrm{SL}_2(\mathbb{Z})$ toral automorphisms.
- `Dynamics.not_measurePreserving_conjugacy_of_overexpanding_fixedPt`: no volume-preserving topological conjugacy to `UnitAddTorus.matrixEndomorphism A₀`.

**Literature-linked results**

- *theorem, close match* — Strict entrywise monotonicity of the 2x2 Perron eigenvalue, Kolmogorov–Sinai entropy lower bound log lambda_+(M), Bowen-ball Haar volume decay at an over-expanding fixed point, and non-existence of a Haar-preserving conjugacy to the linearization. (6 declarations; Sinai 1968)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*; [Sinai 1968](https://doi.org/10.1007/bf01075361), *Markov partitions and C-diffeomorphisms*


### Topological and Metric Entropy of Positive Toral Automorphisms and Anosov Maps

`PaperLib.Dynamics.ToralMixing.ToralEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ToralMixing/ToralEntropy.lean) · 25 public theorems · 3 definitions · 1,360 lines

This module establishes exact topological and Kolmogorov–Sinai metric entropy for positive $\mathrm{SL}_2(\mathbb{Z})$ toral automorphisms, conjugacy transfer to positive-cone Anosov diffeomorphisms on `UnitAddTorus (Fin 2)`, and reusable combinatorial, geometric, and partition-entropy infrastructure for the uniqueness of the measure of maximal entropy:

1. **Exact topological and metric entropy of positive $\mathrm{SL}_2(\mathbb{Z})$ toral automorphisms** (`Dynamics.coverEntropy_toralAuto`, `Dynamics.coverEntropy_matrixEndomorphism`, `Dynamics.kolmogorovSinaiEntropy_matrixEndomorphism_volume`): for every positive matrix $A_0 \in \mathrm{SL}_2(\mathbb{Z})$, both the Bowen–Dinaburg topological entropy and the Kolmogorov–Sinai metric entropy with respect to Haar measure equal $\log \rho(A_0)$.
2. **Topological-conjugacy transfer for positive-cone Anosov diffeomorphisms** (`Dynamics.coverEntropy_unitAddTorusHomeomorphOfLift`, `Dynamics.kolmogorovSinaiEntropy_unitAddTorusHomeomorphOfLift_le`): every smooth positive-cone Anosov diffeomorphism in the homology class of $A_0$ has topological entropy $\log \rho(A_0)$ and metric entropy at most $\log \rho(A_0)$.
3. **Hyperplane-arrangement cell counting, shifted grid partitions, two-sided Bowen-ball diameter, Jensen partition-entropy splitting, and grid-boundary measure bounds**: reusable estimates powering `PaperLib.Dynamics.ToralMixing.UniqueMME`.

**Main declarations**

- `Dynamics.abs_det_eq_one_of_det_eq_one`, `Dynamics.coverEntropy_toralAuto`, `Dynamics.coverEntropy_matrixEndomorphism`, `Dynamics.kolmogorovSinaiEntropy_matrixEndomorphism_volume`.
- `Dynamics.coverEntropy_unitAddTorusHomeomorphOfLift`, `Dynamics.kolmogorovSinaiEntropy_unitAddTorusHomeomorphOfLift_le`.
- `Dynamics.card_signPattern_2d_le`, `Dynamics.gl2OfDetOne`, `Dynamics.shiftedGridPartition`, `Dynamics.shiftedGridPartition_props`, `Dynamics.twoSided_bowen_diam_le`, `Dynamics.jensen_split_partitionEntropy`, `Dynamics.volume_shift_hits_grid_le`.

**Literature-linked results**

- *theorem, close match* — Exact topological and Haar Kolmogorov–Sinai entropy log lambda_+(A) for hyperbolic SL_2(Z) toral automorphisms, conjugacy-invariant topological entropy of positive-cone Anosov diffeomorphisms, and Ruelle/Goodwyn bound on Haar entropy. (5 declarations; Sinai 1968)

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Sinai 1968](https://doi.org/10.1007/bf01075361), *Markov partitions and C-diffeomorphisms*


### Unique Measure of Maximal Entropy and Strict Metric Entropy Drop on the Two-Torus

`PaperLib.Dynamics.ToralMixing.UniqueMME` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ToralMixing/UniqueMME.lean) · 4 public theorems · 1 definitions · 1,342 lines

This module builds on `PaperLib.Dynamics.ToralMixing.ToralEntropy` to prove uniqueness of the measure of maximal entropy (MME) for positive $\mathrm{SL}_2(\mathbb{Z})$ toral automorphisms in standard Lean axioms, deduce strict metric entropy drop for volume-preserving positive-cone Anosov diffeomorphisms with an over-expanding fixed point, and provide concrete positive and negative non-vacuity witnesses via Arnold's cat map:

1. **Uniqueness of the measure of maximal entropy** (`Dynamics.eq_volume_of_kolmogorovSinaiEntropy_eq_matrixEndomorphism`): Haar measure `volume` is the unique invariant Borel probability measure of maximal entropy $\log \rho(A_0)$ for `UnitAddTorus.matrixEndomorphism A₀`, proved under standard Lean axioms via two-sided Bowen-ball packing, planar hyperplane-arrangement cell counting, and randomly translated grid partitions.
2. **Strict metric entropy drop** (`Dynamics.kolmogorovSinaiEntropy_lt_of_overexpanding_fixedPt`): any volume-preserving positive-cone Anosov diffeomorphism in the homology class of $A_0$ with an over-expanding fixed point satisfies $h_{\mathrm{vol}}(T) < \log \rho(A_0)$.
3. **Arnold's cat map witnesses** (`Dynamics.kolmogorovSinaiEntropy_catMap_volume`, `Dynamics.kolmogorovSinaiEntropy_catMap_dirac_zero`): exact maximal Haar metric entropy $\log((3 + \sqrt{5}) / 2)$ and non-vacuity via the zero-entropy fixed-point Dirac measure.

**Main declarations**

- `Dynamics.eq_volume_of_kolmogorovSinaiEntropy_eq_matrixEndomorphism`.
- `Dynamics.kolmogorovSinaiEntropy_lt_of_overexpanding_fixedPt`.
- `Dynamics.kolmogorovSinaiEntropy_catMap_volume`, `Dynamics.kolmogorovSinaiEntropy_catMap_dirac_zero`.

**Literature-linked results**

- *theorem, close match* — Uniqueness of Haar volume as the sole measure of maximal entropy for hyperbolic SL_2(Z) toral automorphisms, strict entropy drop of Haar volume under an over-expanding fixed point, and exact Haar entropy of Arnold cat map. (3 declarations; Sinai 1968)

**Sources**: [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Sinai 1968](https://doi.org/10.1007/bf01075361), *Markov partitions and C-diffeomorphisms*


