# Ergodic

Area `PaperLib.Probability.Ergodic` of DeepMind's PaperLib: 41 modules, 1,469 public theorems, 254 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ActionInvariants` | 65 | Action-Invariant σ-Algebras and Alaoglu–Birkhoff Projection Criteria |
| `BilateralGaussianSpectral` | 15 | Bilateral Stationary Gaussian Systems, Spectral Weak Mixing, and Quadrant Bounds |
| `BurchardFortier` | 33 | Stationary Sequences, Open Support, and the Burchard–Fortier Ball-Hitting Criterion |
| `CountableErgodicDecomposition` | 48 | Ergodic Decomposition and Choquet Mixing Uniqueness for Countable Group Actions |
| `CyclostationaryProcess` | 51 | Cyclostationary Discrete-Time Processes and Periodic Markov Chains |
| `ErgodicDecomposition` | 31 | Ergodic Decomposition of Invariant Probability Measures |
| `ExtendedSubadditive` | 55 | Extended-Valued Subadditive Cocycles, Reversed Limits, and Orbit Growth |
| `GaussianErgodicity` | 8 | Stationarity and Maruyama's Ergodicity Theorem for Gaussian Vector Sequences |
| `GaussianSpectral` | 25 | Spectral Measures and Maruyama–Grenander–Rozanov Ergodicity Sufficiency |
| `GaussianSpectralEquivalence` | 7 | Maruyama–Grenander–Rozanov Equivalence and Additive Mixing of Stationary Processes |
| `GroupErgodicDecomposition` | 6 | Ergodic Decomposition of Group-Invariant Probability Measures |
| `HarmonicSLLN` | 54 | Bounded Harmonic Functions, Universal Markov Strong Law, and Poisson-Equation CLT |
| `KingmanSubadditive` | 15 | Kingman's Subadditive Ergodic Theorem |
| `LiggettSubadditive` | 33 | Liggett's Subadditive Ergodic Theorem: Fekete Limits, $L^1$ Regime, and Witnesses |
| `LiggettSubadditive/Ergodic` | 57 | Liggett's Improved Superadditive and Subadditive Ergodic Theorems |
| `LiggettSubadditive/Tiling` | 130 | Fekete Asymptotics, Steele–Liggett Greedy Tiling, and Guarded Extended Expectations |
| `LiggettSubadditive/Witnesses` | 9 | Nontrivial Witnesses and Sharpness Counterexamples for Liggett's Ergodic Theorems |
| `LiggettSubadditiveBase` | 27 | Liggett's Subadditive Ergodic Theorem — Definitions and Almost-Sure Convergence |
| `LinearGaussianSpectral` | 25 | Power Spectral Densities and Spectral Ergodicity of Linear-Gaussian Systems |
| `LyapunovExponent` | 69 | Invertible Linear Operator Cocycles and Top Lyapunov Exponents |
| `MarkovErgodic` | 67 | Ergodic Theory of Stationary Markov Chains |
| `ParzenCriterion` | 10 | Parzen's Characteristic-Function Criterion and Maruyama–Itô Ergodicity |
| `PhiPsiMixing` | 85 | $\phi$- and $\psi$-Mixing Processes, Symbolic Cylinders, Hitting Times, and Cylinder Decay |
| `PoissonMixing` | 7 | Spatial Shift Mixing and Ergodicity of Poisson Random Measures |
| `Riesz/CondExp` | 38 | Conditional Riesz Triples and the Averaging Property |
| `Riesz/L1Space` | 29 | The $L^1(T)$ Space and Extended Conditional Expectation of a Conditional Riesz Triple |
| `Riesz/LInftyIdentification` | 1 | Norm Identification on $L^\infty(T)$ from $L^q(T)$ Norms |
| `Riesz/LInftySpace` | 22 | Riesz-Space $L^\infty(T)$ Space, Averaging, and Hölder Inequality |
| `Riesz/LpSpace` | 6 | Riesz-Space $L^p(T)$ Spaces ($1 \le p < \infty$) |
| `Riesz/OrthPartition` | 25 | Band Projection Calculus and Orthogonal Partitions |
| `Riesz/TUniversalComplete` | 10 | $T$-Universal Completeness of $L^1(T)$ |
| `Riesz/UniversalCompleteness` | 1 | Dedekind and Lateral Completeness of the Universal Completion $E^u$ |
| `Riesz/UniversalCompletion` | 17 | Universal Completion $E^u$ of a Dedekind Complete Vector Lattice |
| `Riesz/UniversalEmbed` | 12 | Canonical Riesz Embedding into the Universal Completion $E^u$ |
| `Riesz/UniversalRpow` | 13 | Real Power Functional Calculus on the Positive Cone of a Universal Completion |
| `SpatialErgodic` | 38 | Convex Averaging Sequences and Marked Poisson Spatial Ergodic Theorems |
| `StationaryProcess` | 52 | Strictly Stationary and Ergodic Stochastic Processes |
| `SubadditiveCocycle` | 50 | Dynamical Subadditive Cocycles and Asymptotic Time Constants |
| `SublinearTracking` | 76 | Sublinear Tracking, Monotone Ergodic Divergence, Filtered Singularity, and Group Random Walks |
| `TwoSidedProcess` | 72 | Two-Sided Stationary and Ergodic Processes, Bilateral Completion, and Banach Ergodic Laws |
| `WeakDependence` | 75 | Weak Dependence, Rosenblatt Strong Mixing, and Lipschitz Indicator Smoothing |

### Action-Invariant σ-Algebras and Alaoglu–Birkhoff Projection Criteria

`PaperLib.Probability.Ergodic.ActionInvariants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/ActionInvariants.lean) · 65 public theorems · 10 definitions · 1,459 lines

Flags: 2 formalization caveats

This file develops the invariant $\sigma$-algebra of a measurable scalar or additive action and the $L^2$-projection criteria underlying ergodic decomposition for countable group actions:

1. **Action-invariant $\sigma$-algebras (`MeasurableSpace.smulInvariants` from `PaperLib.Dynamics.Ergodic.QuasiErgodicMarkov` and `MeasurableSpace.vaddInvariants`)**: sub-$\sigma$-algebras of measurable sets strictly invariant under every group element, coinciding with $\bigsqcap_{g \in G} \mathcal{I}_g$ when $G$ is nonempty, together with `IterateMulAct`/`IterateAddAct` and `Multiplicative` bridges.
2. **Countable-group ergodicity and measurable representatives**: testing `ErgodicSMul` / `ErgodicVAdd` on `smulInvariants` / `vaddInvariants` and constructing strictly invariant measurable representatives of almost-invariant real observables.
3. **Alaoglu–Birkhoff $L^2$ projection and rational convex approximations**: characterizing the orthogonal projection onto the fixed subspace of the Koopman action on $L^2(\nu)$ as the unique norm-minimizer in the closed convex hull of orbit translates, giving Giry-measurable near-minimizing rational convex combinations and a generating set-algebra projection criterion for `ErgodicSMul`.

**Main declarations**

- `MeasurableSpace.vaddInvariants`: invariant $\sigma$-algebra of an additive action (extending `MeasurableSpace.smulInvariants`).
- `MeasureTheory.measurableConstSMul_multiplicative`, `MeasureTheory.smulInvariantMeasure_multiplicative_iff`, `MeasureTheory.ergodicSMul_multiplicative_iff`: multiplicative/additive action transport bridges.
- `ErgodicSMul.iff_forall_measurableSet_smulInvariants`, `ErgodicVAdd.iff_forall_measurableSet_vaddInvariants`: testing ergodicity of a countable group action on the invariant $\sigma$-algebra.
- `MeasureTheory.aestronglyMeasurable_smulInvariants_iff_forall_comp_ae_eq`, `MeasureTheory.aestronglyMeasurable_vaddInvariants_iff_forall_comp_ae_eq`: invariant measurable representative of an almost-invariant real observable.
- `MeasureTheory.koopmanFixedSubmodule`, `MeasureTheory.indicatorLp`, `MeasureTheory.indicatorLp_def`, `MeasureTheory.convexEvalLp`, `MeasureTheory.convexEvalLp_def`, `MeasureTheory.convexEval_approx_starProjection`, `MeasureTheory.measurable_nearMinIdx`, `MeasureTheory.tendsto_convexEvalLp_nearMin_starProjection`, `MeasureTheory.ae_tendsto_nearMin_starProjection`: Alaoglu–Birkhoff $L^2$-projection and near-minimizer convergence infrastructure for countable group actions.
- `MeasureTheory.starProjection_indicatorLp_ae_eq_const_of_ergodicSMul`, `MeasureTheory.ergodicSMul_of_forall_starProjection_const`, `MeasureTheory.ergodicSMul_iff_forall_starProjection_const`, `MeasureTheory.norm_sq_starProjection_indicatorLp_eq_iff_ae_const`, `MeasureTheory.ergodicSMul_iff_forall_norm_sq_starProjection_eq`, `MeasureTheory.ergodicSMul_of_forall_approx_convexEval`: generating set-algebra projection and rational convex approximation criteria for countable-group ergodicity.

**Sources**: [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Alaoglu & Birkhoff 1940](https://doi.org/10.2307/1969004), *General Ergodic Theorems*; [Birkhoff 1931](https://doi.org/10.1073/pnas.17.2.656), *Proof of the Ergodic Theorem*


### Bilateral Stationary Gaussian Systems, Spectral Weak Mixing, and Quadrant Bounds

`PaperLib.Probability.Ergodic.BilateralGaussianSpectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/BilateralGaussianSpectral.lean) · 15 public theorems · 2 definitions · 1,033 lines

This module (in `namespace PaperLib.ProbabilityTheory`) constructs bilateral (`ℤ`-indexed) stationary centered Gaussian processes from any finite Borel spectral measure `σ` on `AddCircle (2 * Real.pi)` using `ProbabilityTheory.gaussianProcessLaw`, proves ergodicity and weak mixing of the bilateral coordinate shift `MeasureTheory.bilateralCoordShift ℝ` whenever `NullSingletonClass σ` holds, establishes the negative-correlation bivariate Gaussian quadrant bound, packages a universe-polymorphic weakly mixing half-space realization, and exhibits concrete positive and negative witnesses under standard Lean axioms.

**Main definitions**

- `PaperLib.ProbabilityTheory.spectralCosKernel`: real cosine covariance kernel `(s, t) ↦ ∫ θ, (fourier (s - t) θ).re ∂σ` on `ℤ × ℤ`.
- `PaperLib.ProbabilityTheory.spectralCosGaussianProcessLaw`: canonical bilateral centered Gaussian probability measure on `ℤ → ℝ` with covariance kernel `spectralCosKernel σ`.

**Main results**

- `PaperLib.ProbabilityTheory.spectralCosKernel_def`, `PaperLib.ProbabilityTheory.spectralCosKernel_apply`, `PaperLib.ProbabilityTheory.spectralCosKernel_diag`, `PaperLib.ProbabilityTheory.spectralCosKernel_symm`, `PaperLib.ProbabilityTheory.spectralCosKernel_add`, `PaperLib.ProbabilityTheory.spectralCosKernel_shift`, `PaperLib.ProbabilityTheory.isCovarianceKernel_spectralCosKernel`.
- `PaperLib.ProbabilityTheory.spectralCosGaussianProcessLaw_def`, `PaperLib.ProbabilityTheory.instIsProbabilityMeasureSpectralCosGaussianProcessLaw`.
- `PaperLib.ProbabilityTheory.measurePreserving_bilateralCoordShift_gaussianProcessLaw`, `PaperLib.ProbabilityTheory.ergodic_bilateralCoordShift_gaussianProcessLaw`, `PaperLib.ProbabilityTheory.isWeaklyMixing_bilateralCoordShift_gaussianProcessLaw`.
- `PaperLib.ProbabilityTheory.gaussianReal_prod_quadrant_le_of_cov_le_neg`, `PaperLib.ProbabilityTheory.exists_isWeaklyMixing_gaussian_halfSpace_of_nullSingletonClass`.
- `PaperLib.ProbabilityTheory.exists_nontrivial_bilateralCoordShift_isWeaklyMixing_gaussian`, `PaperLib.ProbabilityTheory.not_isWeaklyMixing_bilateralCoordShift_dirac_zero`.

**Sources**: [Maruyama 1949](https://doi.org/10.2206/kyushumfs.4.45), *The harmonic analysis of stationary stochastic processes*; [Cornfeld, Fomin & Sinai 1982](https://doi.org/10.1007/978-1-4615-6927-5), *Ergodic Theory*; [Zelada 2023](https://doi.org/10.3934/dcds.2023152), *Failure of Khintchine-type results along the polynomial image of IP₀ sets*


### Stationary Sequences, Open Support, and the Burchard–Fortier Ball-Hitting Criterion

`PaperLib.Probability.Ergodic.BurchardFortier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/BurchardFortier.lean) · 33 public theorems · 3 definitions · 843 lines

This module provides foundational ergodic and Borel–Cantelli infrastructure for random sequences taking values in topological and metric spaces, with emphasis on the Burchard–Fortier divergence criterion for adapted random ball hitting:

1. **Shift-stationary random sequences** (`PaperLib.MeasureTheory.IsStationarySeq`): a sequence `U : ℕ → Ω → S` is stationary under `P : Measure Ω` if every shift `ω ↦ (n ↦ U (k + n) ω)` has the same path law as `ω ↦ (n ↦ U n ω)`. We provide `_def`, `_iff`, shift-invariance, marginal law and event-probability invariance, and nontrivial positive and negative witnesses on `Bool`.
2. **Open-support measures and compactness uniform ball bounds** (`PaperLib.MeasureTheory.HasOpenSupport`): a measure `μ` on a topological space has open support if `(interior μ.support).Nonempty` (i.e., `μ.support` contains a nonempty open set). On a compact metric space, full support (`μ.support = Set.univ`) yields a uniform positive lower bound on `μ.real (Metric.ball x r)` for every `r > 0`, and any nonempty open `V ⊆ μ.support` yields uniform positive lower bounds on compact subsets of `V`. We also include nontrivial positive and negative witnesses on `ℝ`.
3. **Burchard–Fortier divergence condition** (`PaperLib.ProbabilityTheory.SatisfiesBurchardFortier`): a sequence `U : ℕ → Ω → S` satisfies the Burchard–Fortier condition if for every radius `r > 0` and every deterministic center sequence `v : ℕ → S`, `∑' n : ℕ, P {ω | U n ω ∈ Metric.ball (v n) r} = ∞`. We establish equivalence with non-summability of `P.real {ω | U n ω ∈ Metric.ball (v n) r}` on finite measure spaces, sufficient criteria from full-support identical distributions, nontrivial positive and negative witnesses, and the compact-metric uniform infimum divergence theorem.
4. **Adapted conditional Borel–Cantelli ball-hitting theorem** (`PaperLib.ProbabilityTheory.ae_frequently_mem_ball_of_iIndepFun_of_satisfiesBurchardFortier`): for an independent measurable sequence `U` satisfying `SatisfiesBurchardFortier P U` in a compact metric space `S` and any adapted target sequence `V : ℕ → Ω → S`, almost surely `U n ω ∈ Metric.ball (V n ω) r` for infinitely many `n`, together with the deterministic-target and natural-filtration corollaries.

**Main definitions**

- `PaperLib.MeasureTheory.IsStationarySeq`: shift-stationary random sequences.
- `PaperLib.MeasureTheory.HasOpenSupport`: measures whose topological support has nonempty interior.
- `PaperLib.ProbabilityTheory.SatisfiesBurchardFortier`: divergence of ball-hitting probabilities along every deterministic center sequence.

**Main results**

- `PaperLib.MeasureTheory.IsStationarySeq.shift`, `PaperLib.MeasureTheory.IsStationarySeq.map_apply_eq`, `PaperLib.MeasureTheory.IsStationarySeq.measure_preimage_eq`, `PaperLib.MeasureTheory.IsStationarySeq.measure_shift_preimage_eq`, `PaperLib.MeasureTheory.IsStationarySeq.identDistrib`.
- `PaperLib.MeasureTheory.hasOpenSupport_iff_exists_isOpen`, `PaperLib.MeasureTheory.exists_pos_le_measureReal_ball_of_support_univ`, `PaperLib.MeasureTheory.exists_pos_le_measureReal_ball_subset`.
- `PaperLib.ProbabilityTheory.satisfiesBurchardFortier_iff_not_summable_real`, `PaperLib.ProbabilityTheory.SatisfiesBurchardFortier.shift`, `PaperLib.ProbabilityTheory.satisfiesBurchardFortier_of_support_eq_univ`, `PaperLib.ProbabilityTheory.satisfiesBurchardFortier_of_isStationarySeq_of_support_eq_univ`, `PaperLib.ProbabilityTheory.tsum_iInf_ball_eq_top_of_satisfiesBurchardFortier`, `PaperLib.ProbabilityTheory.satisfiesBurchardFortier_iff_not_summable_iInf`.
- `PaperLib.ProbabilityTheory.ae_frequently_mem_ball_of_iIndepFun`, `PaperLib.ProbabilityTheory.ae_frequently_mem_ball_of_iIndepFun_of_satisfiesBurchardFortier`, and the natural-filtration corollary `ae_frequently_mem_ball_of_iIndepFun_natural_of_satisfiesBurchardFortier`.

**Literature-linked results**

- *theorem, close match* — Establishes shift invariance of stationary sequence marginals, open-support uniform ball-mass lower bounds, equivalence between divergence of infimal ball probabilities and the random polarization criterion, and almost-sure infinitely-often ball hitting for independent driving sequences. (33 declarations; Brock & Solynin 2000; Van Schaftingen 2005; Volčič 2012)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Meyn & Tweedie 1993](https://doi.org/10.1007/978-1-4471-3267-7), *Markov Chains and Stochastic Stability*; [Brock & Solynin 2000](https://doi.org/10.1090/s0002-9947-99-02558-1), *An approach to symmetrization via polarization*; [Van Schaftingen 2005](https://doi.org/10.1090/s0002-9939-05-08325-5), *Universal approximation of symmetrizations by polarizations*; [Volčič 2012](https://doi.org/10.1007/s00526-012-0493-4), *Random Steiner symmetrizations of sets and functions*


### Ergodic Decomposition and Choquet Mixing Uniqueness for Countable Group Actions

`PaperLib.Probability.Ergodic.CountableErgodicDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/CountableErgodicDecomposition.lean) · 48 public theorems · 8 definitions · 1,465 lines

This file proves the ergodic decomposition theorem, Giry measurability of $G$-ergodic laws, and Choquet mixing uniqueness for countable measurable group actions on standard Borel spaces:

1. **Ergodic component kernel and mixing measure**: on a standard Borel space $(\Omega, \mathcal{B})$, regular conditional probability given `MeasurableSpace.smulInvariants G Ω` (resp. `vaddInvariants G`) defines the Markov kernel `ProbabilityTheory.ergodicSMulComponentKernel` (resp. `ergodicVAddComponentKernel`), bundled probability measure `ergodicSMulComponentProbMeasure`, and Giry mixing law `ergodicSMulMixingMeasure` on `ProbabilityMeasure Ω`. Fibers are strictly $G$-orbit invariant, disintegrate $\mu$, represent conditional expectations, and are $\mu$-almost everywhere $G$-invariant and $G$-ergodic.
2. **Giry measurability and Choquet uniqueness**: Giry measurability of the set of $G$-ergodic probability measures (`measurableSet_ergodicSMul_probabilityMeasure_of_countable`, `measurableSet_ergodicVAdd_probabilityMeasure`), Choquet uniqueness among all mixing measures with barycenter $\mu$ supported a.e. on $G$-ergodic laws (`eq_ergodicSMulMixingMeasure_of_bind_eq_of_ae_ergodicSMul`, `eq_ergodicVAddMixingMeasure_of_bind_eq_of_ae_ergodicVAdd`), and the Dirac characterization of ergodicity (`ergodicSMul_iff_ergodicSMulMixingMeasure_eq_dirac`).
3. **Concrete `ZMod 2` example**: on `ZMod 2` with its uniform probability measure, comparing the full regular action (ergodic, Dirac mixing measure) against the trivial subgroup `(⊥ : AddSubgroup (ZMod 2))` (non-ergodic, symmetric two-point mixing measure).

**Main declarations**

- `ProbabilityTheory.ergodicSMulComponentKernel`, `ProbabilityTheory.ergodicSMulComponentProbMeasure`, `ProbabilityTheory.ergodicSMulMixingMeasure` (and `ergodicVAdd*` counterparts).
- `ProbabilityTheory.ae_smulInvariantMeasure_ergodicSMulComponentKernel`, `ProbabilityTheory.ae_ergodicSMul_ergodicSMulComponentKernel` (and `VAdd` counterparts).
- `ProbabilityTheory.measurableSet_ergodicSMul_probabilityMeasure_of_countable`, `ProbabilityTheory.smulInvariantMeasure_of_bind_eq_of_ae_ergodicSMul`, `ProbabilityTheory.eq_ergodicSMulMixingMeasure_of_bind_eq_of_ae_ergodicSMul`, `ProbabilityTheory.ergodicSMul_iff_ergodicSMulMixingMeasure_eq_dirac` (and `VAdd` counterparts).
- `ProbabilityTheory.exists_nontrivial_ergodicVAddMixingMeasure_dirac_and_not_dirac`.

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Varadarajan 1963](https://doi.org/10.1090/s0002-9947-1963-0159923-5), *Groups of Automorphisms of Borel Spaces*; [Birkhoff 1931](https://doi.org/10.1073/pnas.17.2.656), *Proof of the Ergodic Theorem*


### Cyclostationary Discrete-Time Processes and Periodic Markov Chains

`PaperLib.Probability.Ergodic.CyclostationaryProcess` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/CyclostationaryProcess.lean) · 51 public theorems · 7 definitions · 875 lines

This module develops the measure-theoretic foundations of discrete-time strictly cyclostationary stochastic processes on arbitrary measurable state spaces and characterizes time-inhomogeneous and $T$-periodic Markov chain trajectory measures (`PaperLib.ProbabilityTheory.inhomogMarkovLaw` from `PaperLib.Probability.MarkovChain.InhomogeneousChain`):

- **Strict discrete-time cyclostationarity** (`PaperLib.ProbabilityTheory.IsCyclostationary`): invariance of all finite-lag joint distributions `(X (t + m 0), …, X (t + m (k - 1)))` under time shifts by an integer period `T : ℕ`, coordinatewise almost-everywhere measurability, almost-everywhere congruence invariance, and equivalence with arbitrary signed integer lag offsets `m : Fin k → ℤ` satisfying `0 ≤ (t : ℤ) + m i` (`PaperLib.ProbabilityTheory.isCyclostationary_iff_int_offsets`).
- **Structural permanence and path-shift characterization**: stability under harmonic period multiples `T * c` and `c * T`, fixed time translations, periodic single-time and two-time lag marginals, measurable preimage probabilities, Bochner expectations, time-periodic pointwise and sliding-block measurable observation maps (`PaperLib.ProbabilityTheory.IsCyclostationary.comp_periodic`, `PaperLib.ProbabilityTheory.IsCyclostationary.comp_periodic_block`), and the dynamical bridge and finite-measure characterization via invariance of the path law under the $T$-step trajectory shift `fun ω n ↦ ω (n + T)`.
- **Time-inhomogeneous and $T$-periodic Markov chains**: recursive marginals `PaperLib.ProbabilityTheory.inhomogMarginal` for `PaperLib.ProbabilityTheory.inhomogMarkovLaw`, prefix Markov recursion, single-time and one-step uniqueness and time-shift pushforward laws, strict $T$-cyclostationarity of $T$-periodic Markov chains started from cycle-invariant initial laws (`inhomogMarginal μ₀ κ T = μ₀`), and an explicit two-state $2$-periodic non-stationary Markov chain witness on `Bool`.

**Main declarations**

- `PaperLib.ProbabilityTheory.IsCyclostationary`, `PaperLib.ProbabilityTheory.isCyclostationary_iff_int_offsets`: strict cyclostationarity with period `T` and equivalence with signed integer lag offsets.
- `PaperLib.ProbabilityTheory.IsCyclostationary.mul_right`, `PaperLib.ProbabilityTheory.IsCyclostationary.mul_left`, `PaperLib.ProbabilityTheory.IsCyclostationary.identDistrib_apply`, `PaperLib.ProbabilityTheory.IsCyclostationary.map_eq`, `PaperLib.ProbabilityTheory.IsCyclostationary.identDistrib_pair`, `PaperLib.ProbabilityTheory.IsCyclostationary.measure_preimage_eq`, `PaperLib.ProbabilityTheory.IsCyclostationary.integral_comp_eq`, `PaperLib.ProbabilityTheory.IsCyclostationary.comp_periodic`: structural permanence, marginal and expectation periodicity, and periodic observation invariance.
- `PaperLib.ProbabilityTheory.isCyclostationary_of_hasLaw_of_measurePreserving_shift`, `PaperLib.ProbabilityTheory.isCyclostationary_of_measurePreserving_shift`, `PaperLib.ProbabilityTheory.isCyclostationary_iff_measurePreserving_shift_pathLaw`, `PaperLib.ProbabilityTheory.isCyclostationary_coord_iff_measurePreserving_shift`: canonical path-space $T$-step shift bridges and finite-measure characterizations.
- `PaperLib.ProbabilityTheory.inhomogMarginal`, `PaperLib.ProbabilityTheory.map_eval_inhomogMarkovLaw`, `PaperLib.ProbabilityTheory.map_pair_succ_inhomogMarkovLaw`, `PaperLib.ProbabilityTheory.eq_inhomogMarkovLaw`, `PaperLib.ProbabilityTheory.map_shift_inhomogMarkovLaw`: recursive marginals and finite-dimensional laws for time-inhomogeneous Markov trajectory measures.
- `PaperLib.ProbabilityTheory.inhomogMarginal_add_period`, `PaperLib.ProbabilityTheory.inhomogMarginal_eq_mod`, `PaperLib.ProbabilityTheory.measurePreserving_shift_inhomogMarkovLaw`, `PaperLib.ProbabilityTheory.isCyclostationary_inhomogMarkovLaw`, `PaperLib.ProbabilityTheory.isCyclostationary_inhomogMarkovLaw_iff`: cyclostationarity of $T$-periodic Markov chains under cycle-invariant initial distributions.
- `PaperLib.ProbabilityTheory.alternatingBoolKernel`, `PaperLib.ProbabilityTheory.alternatingBoolLaw`, `PaperLib.ProbabilityTheory.isCyclostationary_alternatingBoolLaw`, `PaperLib.ProbabilityTheory.not_isCyclostationary_one_alternatingBoolLaw`: concrete $2$-periodic strictly non-stationary two-state Markov chain witness.

**Literature-linked results**

- *theorem, close match* — Proves equivalence between strict T-cyclostationarity and measure-preserving T-step shift invariance on trajectory space, characterizes T-cyclostationary inhomogeneous Markov chains via periodic marginals and transition kernels, and separates period 2 from stationarity. (51 declarations; Gardner, Napolitano & Paura 2005; Gardner & Franks 1975; Gladyshev 1963)

**Sources**: [Hurd & Miamee 2007](https://doi.org/10.1002/9780470182833), *Periodically Correlated Random Sequences: Spectral Theory and Practice*; [Gardner, Napolitano & Paura 2005](https://doi.org/10.1016/j.sigpro.2005.06.016), *Cyclostationarity: Half a century of research*; [Gardner & Franks 1975](https://doi.org/10.1109/tit.1975.1055338), *Characterization of cyclostationary random signal processes*; [Gladyshev 1963](https://doi.org/10.1137/1108016), *Periodically and Almost-Periodically Correlated Random Processes with a Continuous Time Parameter*


### Ergodic Decomposition of Invariant Probability Measures

`PaperLib.Probability.Ergodic.ErgodicDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/ErgodicDecomposition.lean) · 31 public theorems · 4 definitions · 900 lines

On a standard Borel space $(\Omega, \mathcal{B})$, regular conditional probability given the invariant $\sigma$-algebra $\mathcal{I}_T$ (`MeasurableSpace.invariants T`) disintegrates any finite $T$-invariant measure $\mu$ into $T$-invariant probability fibers almost every one of which is ergodic, while the induced mixing law on the Giry space `ProbabilityMeasure Ω` is uniquely determined by Choquet barycenter reconstruction:

1. **Generating set-algebra criterion**: for a $\nu$-preserving map $T : \Omega \to \Omega$ on a finite measure space and a generating set algebra $\mathcal{A}$, $T$ is ergodic iff $\frac{1}{n}\sum_{k=0}^{n-1} \nu_{\mathbb{R}}(A \cap T^{-k} A)\,\nu_{\mathbb{R}}(\Omega) \to \nu_{\mathbb{R}}(A)^2$ for all $A \in \mathcal{A}$ (`MeasureTheory.MeasurePreserving.ergodic_iff_tendsto_cesaro_of_generateFrom_isSetAlgebra`).
2. **Ergodic component kernel and mixing measure**: `ProbabilityTheory.ergodicComponentKernel`, `ProbabilityTheory.ergodicComponentProbMeasure`, and `ProbabilityTheory.ergodicMixingMeasure` package regular conditional probability given `MeasurableSpace.invariants T` as a Markov kernel on $(\Omega, \mathcal{B})$ and push $\mu$ forward to `ProbabilityMeasure Ω`.
3. **Ergodic decomposition theorem**: pointwise $T$-orbit invariance of fibers (`ProbabilityTheory.ergodicComponentKernel_comp_apply`), disintegration and conditional expectation representation (`ProbabilityTheory.ergodicComponentKernel_comp_self`, `ProbabilityTheory.ergodicMixingMeasure_bind`, `ProbabilityTheory.condExp_invariants_ae_eq_integral_ergodicComponentKernel`), and $\mu$-almost-everywhere $T$-invariance, ergodicity, and fiberwise Birkhoff convergence (`ProbabilityTheory.ae_measurePreserving_ergodicComponentKernel`, `ProbabilityTheory.ae_ergodic_ergodicComponentKernel`, `ProbabilityTheory.ae_tendsto_birkhoffAverage_integral_ergodicComponentKernel`).
4. **Giry measurability, Choquet uniqueness, and witnesses**: Giry measurability of $T$-ergodic probability measures (`ProbabilityTheory.measurableSet_ergodic_probabilityMeasure`), Choquet barycenter uniqueness (`ProbabilityTheory.eq_ergodicMixingMeasure_of_bind_eq_of_ae_ergodic`), Dirac characterization (`ProbabilityTheory.ergodic_iff_ergodicMixingMeasure_eq_dirac`), and proper-mixture vs Dirac witnesses on `(Bool, uniformBoolMeasure)`.

**Main declarations**

- `MeasureTheory.MeasurePreserving.ergodic_iff_tendsto_cesaro_of_generateFrom_isSetAlgebra`, `MeasureTheory.MeasurePreserving.ergodic_prob_iff_tendsto_cesaro_of_generateFrom_isSetAlgebra`: generating set-algebra criterion for ergodicity.
- `ProbabilityTheory.ergodicComponentKernel`, `ProbabilityTheory.ergodicComponentProbMeasure`, `ProbabilityTheory.ergodicMixingMeasure`: invariant conditional component kernel, bundled fiber probability measure, and Giry mixing measure.
- `ProbabilityTheory.ergodicComponentKernel_comp_apply`, `ProbabilityTheory.ergodicComponentKernel_comp_self`, `ProbabilityTheory.ergodicMixingMeasure_bind`, `ProbabilityTheory.ae_measurePreserving_ergodicComponentKernel`, `ProbabilityTheory.ae_ergodic_ergodicComponentKernel`, `ProbabilityTheory.ae_tendsto_birkhoffAverage_integral_ergodicComponentKernel`: the ergodic decomposition theorem.
- `ProbabilityTheory.measurableSet_ergodic_probabilityMeasure`, `ProbabilityTheory.eq_ergodicMixingMeasure_of_bind_eq_of_ae_ergodic`, `ProbabilityTheory.ergodic_iff_ergodicMixingMeasure_eq_dirac`: Giry measurability and Choquet uniqueness of the ergodic mixing measure.
- `ProbabilityTheory.ergodicMixingMeasure_uniformBoolMeasure_id`, `ProbabilityTheory.ergodicMixingMeasure_uniformBoolMeasure_not`, `ProbabilityTheory.forall_ne_dirac_ergodicMixingMeasure_uniformBoolMeasure_id`, `ProbabilityTheory.exists_nontrivial_ergodicMixingMeasure_dirac_and_not_dirac`: concrete non-Dirac and Dirac decomposition witnesses on `Bool`.

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Varadarajan 1963](https://doi.org/10.1090/s0002-9947-1963-0159923-5), *Groups of Automorphisms of Borel Spaces*; [Birkhoff 1931](https://doi.org/10.1073/pnas.17.2.656), *Proof of the Ergodic Theorem*


### Extended-Valued Subadditive Cocycles, Reversed Limits, and Orbit Growth

`PaperLib.Probability.Ergodic.ExtendedSubadditive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/ExtendedSubadditive.lean) · 55 public theorems · 8 definitions · 953 lines

Flags: 1 formalization caveat

This module extends Kingman's subadditive ergodic theorem from integrable real-valued cocycles to $[-\infty, \infty)$-valued subadditive cocycles via lower truncation, establishes the forward--backward limit identification for invertible measure-preserving transformations, and derives sublinear orbit growth for integrable observables:

- Extended real logarithm (`MeasureTheory.erealLog`) taking value `⊥` on $(-\infty, 0]$ and `(Real.log t : EReal)` on $(0, \infty)$, with monotonicity, multiplicativity on $[0, \infty)$, measurability, and comparison with `Real.posLog`.
- $[-\infty, \infty)$-valued subadditive cocycles (`MeasureTheory.IsExtendedSubadditiveCocycle`) and finite-valued lower truncations (`MeasureTheory.truncatedCocycle`) satisfying `MeasureTheory.IsSubadditiveCocycle` with bounded-below normalized expectations on finite measure spaces.
- Extended-valued Kingman subadditive ergodic theorem (`MeasureTheory.MeasurePreserving.exists_extended_subadditive_limit`) and the canonical $\mathcal{I}_T$-measurable extended limit (`MeasureTheory.extendedSubadditiveLimit`), defined as the countable infimum of truncated limits, together with `MeasureTheory.ae_tendsto_extendedSubadditiveLimit`.
- Forward--backward limit theorem (`MeasureTheory.reversedCocycle`, `MeasureTheory.isExtendedSubadditiveCocycle_reversedCocycle`, `MeasureTheory.extendedSubadditiveLimit_reversed_ae_eq`, `MeasureTheory.ae_tendsto_extendedSubadditiveLimit_reversed`) showing that for a measure-preserving measurable equivalence `θ`, `F n (θ.symm^[n] ω) / n` converges $\mu$-a.e. to `extendedSubadditiveLimit θ F μ ω`.
- Sublinear orbit growth (`MeasureTheory.MeasurePreserving.ae_tendsto_iterate_div_zero_of_integrable`, `MeasureTheory.MeasurePreserving.ae_tendsto_posLog_iterate_div_zero`) for integrable observables and `Real.posLog` on finite measure-preserving systems.
- Nontrivial `⊥`-valued, finite negative, and non-cocycle separation witnesses on `(Bool, uniformBoolMeasure)` under `Bool.not`.

**Main declarations**

- `MeasureTheory.erealLog`: extended-real logarithm sending $(-\infty, 0]$ to `⊥`.
- `MeasureTheory.IsExtendedSubadditiveCocycle`: measurable $[-\infty, \infty)$-valued cocycle with integrable positive part at horizon $1$ and $\mu$-a.e. subadditivity.
- `MeasureTheory.truncatedCocycle`: real-valued lower truncation $\max(F_n(\omega), -M n)$, with `MeasureTheory.MeasurePreserving.isSubadditiveCocycle_truncatedCocycle`.
- `MeasureTheory.extendedSubadditiveLimit`, `MeasureTheory.ae_tendsto_extendedSubadditiveLimit`, `MeasureTheory.MeasurePreserving.exists_extended_subadditive_limit`: extended-valued Kingman limit theorem.
- `MeasureTheory.reversedCocycle`, `MeasureTheory.isExtendedSubadditiveCocycle_reversedCocycle`, `MeasureTheory.ae_tendsto_extendedSubadditiveLimit_reversed`: forward--backward subadditive limit theorem for invertible measure-preserving maps.
- `MeasureTheory.MeasurePreserving.ae_tendsto_iterate_div_zero_of_integrable`, `MeasureTheory.MeasurePreserving.ae_tendsto_posLog_iterate_div_zero`: sublinear orbit-growth lemmas.

**Sources**: [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Kingman 1968](https://doi.org/10.1111/j.2517-6161.1968.tb00749.x), *The Ergodic Theory of Subadditive Stochastic Processes*; [Liggett 1985](https://doi.org/10.1214/aop/1176992811), *An Improved Subadditive Ergodic Theorem*


### Stationarity and Maruyama's Ergodicity Theorem for Gaussian Vector Sequences

`PaperLib.Probability.Ergodic.GaussianErgodicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/GaussianErgodicity.lean) · 8 public theorems · 6 definitions · 1,282 lines

Stationarity, Maruyama's ergodicity theorem, 1-indexed Cesàro strong laws, and second/fourth moment laws of large numbers for discrete-time centered Gaussian vector sequences `Y : ℕ → Ω → (ι → ℝ)` with lag-covariance matrices `Γ : ℤ → Matrix ι ι ℝ`:

1. **Finite-Dimensional Gaussian Laws and Strict Stationarity**:
- `ProbabilityTheory.hasLaw_toLp_of_gaussian_cov` identifies the pushforward law of any finite tuple `ω ↦ WithLp.toLp 2 (fun p : κ × ι ↦ Y (idx p.1) ω p.2)` as `multivariateGaussian 0 S` with `S.PosSemidef`.
- `ProbabilityTheory.isStationaryProcess_of_gaussian_cov` derives strict stationarity (`ProbabilityTheory.IsStationaryProcess`) from joint Gaussianity, zero means, and shift-invariant lag covariances.
2. **Maruyama's Ergodicity Theorem and Moment Strong Laws**:
- `ProbabilityTheory.isErgodicProcess_of_gaussian_cov_tendsto_zero` establishes Maruyama's theorem: if `Γ (k : ℤ) i j → 0` as `k → ∞` for all `i, j`, then `Y` is ergodic (`ProbabilityTheory.IsErgodicProcess`).
- `ProbabilityTheory.isErgodicProcess_real_of_gaussian_cov_tendsto_zero`, `ProbabilityTheory.IsErgodicProcess.ae_tendsto_inv_mul_sum_Icc_integral`, `ProbabilityTheory.ae_tendsto_inv_mul_sum_Icc_sq_of_gaussian_cov_tendsto_zero`, and `ProbabilityTheory.ae_tendsto_inv_mul_sum_Icc_pow_four_of_gaussian_cov_tendsto_zero` yield almost-sure convergence of 1-indexed time averages of squares and fourth powers.
3. **Sharpness Counterexample**:
- `ProbabilityTheory.exists_nontrivial_not_isErgodicProcess_gaussian_const` exhibits a constant-path stationary centered Gaussian sequence on `(ℝ, gaussianReal 0 1)` with unit covariance (`Γ k = 1 ⊬ 0`) that fails to be ergodic.

**Main declarations**

- `ProbabilityTheory.hasLaw_toLp_of_gaussian_cov`
- `ProbabilityTheory.isStationaryProcess_of_gaussian_cov`
- `ProbabilityTheory.isErgodicProcess_of_gaussian_cov_tendsto_zero`
- `ProbabilityTheory.isErgodicProcess_real_of_gaussian_cov_tendsto_zero`
- `ProbabilityTheory.IsErgodicProcess.ae_tendsto_inv_mul_sum_Icc_integral`
- `ProbabilityTheory.ae_tendsto_inv_mul_sum_Icc_sq_of_gaussian_cov_tendsto_zero`
- `ProbabilityTheory.ae_tendsto_inv_mul_sum_Icc_pow_four_of_gaussian_cov_tendsto_zero`
- `ProbabilityTheory.exists_nontrivial_not_isErgodicProcess_gaussian_const`

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Maruyama 1949](https://doi.org/10.2206/kyushumfs.4.45), *The harmonic analysis of stationary stochastic processes*; [Birkhoff 1931](https://doi.org/10.1073/pnas.17.2.656), *Proof of the Ergodic Theorem*


### Spectral Measures and Maruyama–Grenander–Rozanov Ergodicity Sufficiency

`PaperLib.Probability.Ergodic.GaussianSpectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/GaussianSpectral.lean) · 25 public theorems · 8 definitions · 1,493 lines

Develops Wiener's Cesàro Fourier atom characterization on `AddCircle T` (`tendsto_cesaro_norm_integral_fourier_sq`, `nullSingletonClass_iff_tendsto_cesaro_fourier_sq_zero`), spectral measures (`IsStationaryGaussianProcess`, `HasScalarSpectralMeasure`, `HasSpectralMeasureFamily`, `spectralMeasureOfDensity`, `hasSpectralMeasureFamily_spectralMeasureOfDensity`) for discrete-time stationary Gaussian processes, and the sufficiency direction of the Maruyama–Grenander–Rozanov theorem (`IsStationaryGaussianProcess.isWeaklyMixing_shift_of_forall_nullSingletonClass`, `IsStationaryGaussianProcess.isErgodicProcess_of_forall_nullSingletonClass`): atomlessness of the spectral measure family implies weak mixing of the one-sided shift and ergodicity of the process.

**Public declarations** (extracted from source; the module docstring lists none)

`tendsto_cesaro_norm_integral_fourier_sq`, `nullSingletonClass_iff_tendsto_cesaro_fourier_sq_zero`, `nullSingletonClass_haarAddCircle`, `nullSingletonClass_withDensity_haarAddCircle`, `IsStationaryGaussianProcess`, `isStationaryGaussianProcess_iff_forall_isGaussian_map`, `HasScalarSpectralMeasure`, `HasScalarSpectralMeasure.cov_add_eq`, `HasSpectralMeasureFamily`, `spectralMeasureOfDensity`, `nullSingletonClass_spectralMeasureOfDensity`, `hasSpectralMeasureFamily_spectralMeasureOfDensity`, `IsStationaryGaussianProcess.isWeaklyMixing_shift_of_forall_nullSingletonClass`, `IsStationaryGaussianProcess.isErgodicProcess_of_forall_nullSingletonClass`

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Maruyama 1949](https://doi.org/10.2206/kyushumfs.4.45), *The harmonic analysis of stationary stochastic processes*; [Birkhoff 1931](https://doi.org/10.1073/pnas.17.2.656), *Proof of the Ergodic Theorem*


### Maruyama–Grenander–Rozanov Equivalence and Additive Mixing of Stationary Processes

`PaperLib.Probability.Ergodic.GaussianSpectralEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/GaussianSpectralEquivalence.lean) · 7 public theorems · 0 definitions · 703 lines

This module completes the necessity direction and full equivalence of the Maruyama–Grenander–Rozanov spectral ergodicity theorem for discrete-time stationary Gaussian processes, establishes a mean- and covariance-invariance characterization of `IsStationaryGaussianProcess`, and proves that adding an independent i.i.d. disturbance to a weakly mixing stationary process preserves weak mixing and ergodicity.

**Main declarations**

- `ProbabilityTheory.IsStationaryGaussianProcess.forall_nullSingletonClass_of_isErgodicProcess`, `ProbabilityTheory.IsStationaryGaussianProcess.isErgodicProcess_iff_forall_nullSingletonClass`, `ProbabilityTheory.IsStationaryGaussianProcess.isWeaklyMixing_shift_iff_forall_nullSingletonClass` (necessity and full equivalence of atomless spectral measures, ergodicity, and weak mixing).
- `ProbabilityTheory.not_isErgodicProcess_constGaussianReal`: sharpness witness showing a constant non-degenerate Gaussian process has an atomic spectral measure at `0` and is not ergodic.
- `ProbabilityTheory.isStationaryGaussianProcess_of_cov_shift_invariant`: mean- and covariance-invariance criterion for `IsStationaryGaussianProcess`.
- `ProbabilityTheory.isWeaklyMixing_shift_add_of_indep_iIndepFun`, `ProbabilityTheory.isErgodicProcess_add_of_indep_iIndepFun`: preservation of weak mixing and ergodicity when adding an independent i.i.d. process.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Maruyama 1949](https://doi.org/10.2206/kyushumfs.4.45), *The harmonic analysis of stationary stochastic processes*; [Birkhoff 1931](https://doi.org/10.1073/pnas.17.2.656), *Proof of the Ergodic Theorem*


### Ergodic Decomposition of Group-Invariant Probability Measures

`PaperLib.Probability.Ergodic.GroupErgodicDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/GroupErgodicDecomposition.lean) · 6 public theorems · 5 definitions · 882 lines

Regular conditional probability given `MeasurableSpace.invariantsAction G Ω` disintegrates any finite $G$-invariant measure on a standard Borel space $(\Omega, \mathcal{B})$ into $G$-invariant probability fibers that are a.e. $G$-ergodic under a countable discrete group $G$ with a tempered compact left Følner sequence, with Choquet uniqueness on `MeasureTheory.ProbabilityMeasure Ω`.

**Main declarations**

- `MeasurableSpace.invariantsAction` and API (`invariantsAction_le`, `measurableSet_invariantsAction_iff`, `smul_comp_eq_of_measurable_invariantsAction`).
- `MeasureTheory.aestronglyMeasurable_invariantsAction_of_forall_smul_ae_eq`, `MeasureTheory.tendsto_folnerAverage_count_ae_condExp`, `MeasureTheory.ergodicSMul_prob_iff_tendsto_folner_of_generateFrom_isSetAlgebra`.
- `ProbabilityTheory.groupErgodicComponentKernel`, `ProbabilityTheory.groupErgodicMixingMeasure`, `ProbabilityTheory.ae_ergodicSMul_groupErgodicComponentKernel`, `ProbabilityTheory.measurableSet_ergodicSMul_probabilityMeasure`, `ProbabilityTheory.eq_groupErgodicMixingMeasure_of_bind_eq_of_ae_ergodicSMul`, `ProbabilityTheory.ergodicSMul_iff_groupErgodicMixingMeasure_eq_dirac`.
- `MeasureTheory.isCompactLeftFolnerSeq_count_univ`, `MeasureTheory.isTemperedSeq_count_univ`, `ProbabilityTheory.groupErgodicMixingMeasure_uniformFin2Measure_perm`, `ProbabilityTheory.exists_nontrivial_groupErgodicMixingMeasure_dirac_and_not_dirac`.

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Varadarajan 1963](https://doi.org/10.1090/s0002-9947-1963-0159923-5), *Groups of Automorphisms of Borel Spaces*; [Alaoglu & Birkhoff 1940](https://doi.org/10.2307/1969004), *General Ergodic Theorems*


### Bounded Harmonic Functions, Universal Markov Strong Law, and Poisson-Equation CLT

`PaperLib.Probability.Ergodic.HarmonicSLLN` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/HarmonicSLLN.lean) · 54 public theorems · 4 definitions · 1,469 lines

Universal strong law of large numbers (`Kernel.HasUniversalSLLN`) from arbitrary initial probability distributions on general measurable state spaces $(E, \mathcal{E})$, its equivalence with constancy of bounded everywhere-harmonic observables (`Kernel.HasConstBoundedHarmonic`), almost-sure finite visits to stationary null sets, random-index $L^2$ vanishing, and the universal martingale and discrete Poisson-equation central limit theorems for homogeneous Markov chains.

**Main declarations**

- `ProbabilityTheory.Kernel.HasUniversalSLLN`, `ProbabilityTheory.Kernel.IsBoundedHarmonic`, `ProbabilityTheory.Kernel.HasConstBoundedHarmonic`.
- `ProbabilityTheory.Kernel.HasUniversalSLLN.eq_of_invariant`, `ProbabilityTheory.Kernel.Invariant.hasUniversalSLLN_iff_hasConstBoundedHarmonic`.
- `ProbabilityTheory.Kernel.HasUniversalSLLN.ae_eventually_notMem_of_measure_eq_zero`, `ProbabilityTheory.Kernel.HasUniversalSLLN.ae_tendsto_sq_div_nat`, `ProbabilityTheory.Kernel.HasUniversalSLLN.tendstoInMeasure_eval_randomIndex_div_sqrt`.
- `ProbabilityTheory.Kernel.sum_range_sub_eq_sum_Icc_sub`, `ProbabilityTheory.Kernel.Invariant.integral_condVar_eq_sub`, `ProbabilityTheory.Kernel.Invariant.integral_condVar_eq_two_mul_sub`, `ProbabilityTheory.Kernel.HasUniversalSLLN.tendstoInDistribution_martingale_Icc`, `ProbabilityTheory.Kernel.HasUniversalSLLN.tendstoInDistribution_poisson`.
- `ProbabilityTheory.hasUniversalSLLN_swapBoolKernel_uniformBoolMeasure`, `ProbabilityTheory.not_hasUniversalSLLN_id_uniformBoolMeasure`, `ProbabilityTheory.exists_nontrivial_hasUniversalSLLN_and_not`.

**Sources**: [Meyn & Tweedie 1993](https://doi.org/10.1007/978-1-4471-3267-7), *Markov Chains and Stochastic Stability*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Breiman 1960](https://doi.org/10.1214/aoms/1177705810), *The Strong Law of Large Numbers for a Class of Markov Chains*; [Kipnis & Varadhan 1986](https://doi.org/10.1007/bf01210789), *Central limit theorem for additive functionals of reversible Markov processes and applications to simple exclusions*; [Birkhoff 1931](https://doi.org/10.1073/pnas.17.2.656), *Proof of the Ergodic Theorem*


### Kingman's Subadditive Ergodic Theorem

`PaperLib.Probability.Ergodic.KingmanSubadditive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/KingmanSubadditive.lean) · 15 public theorems · 5 definitions · 979 lines

Flags: 1 formalization caveat

This module proves Kingman's pointwise and $L^1$ subadditive ergodic theorem on finite measure spaces via Steele's greedy finite-horizon block-tiling argument for nonpositive subadditive cocycles, constructs the canonical invariant subadditive limit function, and deduces the ergodic constant-limit collapse on probability spaces:

- Nonpositive subadditive cocycle convergence (`MeasureTheory.MeasurePreserving.exists_nonpos_subadditive_limit`) establishing $\mu$-a.e. and $L^1(\mu)$ convergence of $\frac{1}{n} G_n$ to a nonpositive integrable $\mathcal{I}_T$-measurable limit with integral $\gamma(G, \mu)$.
- Kingman's subadditive ergodic theorem (`MeasureTheory.MeasurePreserving.exists_subadditive_limit`) and the extracted $\mathcal{I}_T$-measurable limit (`MeasureTheory.subadditiveLimit`) satisfying $\mu$-a.e. and $L^1(\mu)$ convergence, exact $T$-invariance, conditional expectation domination $F_* \le \frac{1}{n} \mu[F_n \mid \mathcal{I}_T]$ $\mu$-a.e., and $\int F_* \, d\mu = \gamma(F, \mu)$.
- Ergodic subadditive limit collapse (`Ergodic.ae_tendsto_div_subadditiveConstant`, `Ergodic.tendsto_integral_abs_div_sub_subadditiveConstant`) and strict subadditivity limit witnesses on `(Bool, uniformBoolMeasure)`.

**Main declarations**

- `MeasureTheory.MeasurePreserving.exists_nonpos_subadditive_limit`, `MeasureTheory.MeasurePreserving.exists_subadditive_limit`: Steele's nonpositive block-tiling convergence lemma and Kingman's pointwise and $L^1$ subadditive ergodic theorem.
- `MeasureTheory.subadditiveLimit`: canonical $\mathcal{I}_T$-measurable limit of $\frac{1}{n} F_n$, with `MeasureTheory.measurable_invariants_subadditiveLimit`, `MeasureTheory.integrable_subadditiveLimit`, `MeasureTheory.subadditiveLimit_comp`, `MeasureTheory.ae_tendsto_subadditiveLimit`, `MeasureTheory.tendsto_integral_abs_sub_subadditiveLimit`, `MeasureTheory.subadditiveLimit_ae_le_condExp_div`, and `MeasureTheory.integral_subadditiveLimit`.
- `Ergodic.ae_tendsto_div_subadditiveConstant`, `Ergodic.tendsto_integral_abs_div_sub_subadditiveConstant`: ergodic collapse to `MeasureTheory.subadditiveConstant F μ` $\mu$-a.e. and in $L^1(\mu)$.

**Sources**: [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Kingman 1968](https://doi.org/10.1111/j.2517-6161.1968.tb00749.x), *The Ergodic Theory of Subadditive Stochastic Processes*; [Birkhoff 1931](https://doi.org/10.1073/pnas.17.2.656), *Proof of the Ergodic Theorem*


### Liggett's Subadditive Ergodic Theorem: Fekete Limits, $L^1$ Regime, and Witnesses

`PaperLib.Probability.Ergodic.LiggettSubadditive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/LiggettSubadditive.lean) · 33 public theorems · 3 definitions · 1,084 lines

This module builds on `PaperLib.Probability.Ergodic.LiggettSubadditiveBase` to establish, under standard Lean axioms:

- Extended and integrable Fekete expectation limits (`IsLiggettSubadditiveArray.tendsto_extendedExpectation_div_liggettTimeConstant`, `IsLiggettSubadditiveArray.liggettTimeConstant_eq_iInf_integral_div`, and `IsLiggettSubadditiveArray.tendsto_integral_div_liggettTimeConstant`).
- Characterization of finiteness (`liggettTimeConstant X P ≠ ⊥ ↔ BddBelow ...`) and real-valued almost-sure, expectation, and $L^1(P)$ convergence in the finite-constant integrable regime.
- Concrete nontrivial witnesses on the fair coin-flip Bernoulli shift `(ℕ → Bool, coinFlipMeasure)` and on `(Bool, uniformBoolMeasure)` demonstrating:
1. strict subadditivity with nontrivial finite real limit (`liggettStrictWitnessArray`);
2. $-\infty$ almost-sure limit under $\mathbb{E}[X_{0,1}^+] < \infty$ (`liggettNegInfWitnessArray`);
3. failure of almost-sure constant convergence when diagonal block ergodicity is dropped (`liggettNonErgodicArray`).

**Main definitions**

- `PaperLib.ProbabilityTheory.liggettStrictWitnessArray`: strictly subadditive array on `ℕ → Bool` with `liggettTimeConstant = 1 / 2` and `∫ X 0 1 = 3 / 2`.
- `PaperLib.ProbabilityTheory.liggettNegInfWitnessArray`: deterministic array on `Bool` with `X 0 1 ^ + ≡ 0` and `liggettTimeConstant = ⊥`.
- `PaperLib.ProbabilityTheory.liggettNonErgodicArray`: random-slope array on `Bool` satisfying all hypotheses of `IsLiggettSubadditiveArray` except diagonal block ergodicity.

**Main results**

- Inside `PaperLib.ProbabilityTheory`:
- `IsLiggettSubadditiveArray.tendsto_extendedExpectation_div_liggettTimeConstant`, `IsLiggettSubadditiveArray.liggettTimeConstant_eq_iInf_integral_div`, `IsLiggettSubadditiveArray.tendsto_integral_div_liggettTimeConstant`, `IsLiggettSubadditiveArray.liggettTimeConstant_ne_bot_iff_bddBelow`.
- `IsLiggettSubadditiveArray.liggettRealConstant_eq_ciInf`, `IsLiggettSubadditiveArray.tendsto_integral_div_liggettRealConstant`, `IsLiggettSubadditiveArray.ae_tendsto_div_liggettRealConstant`, `IsLiggettSubadditiveArray.tendsto_l1_div_liggettRealConstant`.
- `PaperLib.ProbabilityTheory.ae_tendsto_div_liggettTimeConstant_of_iIndepFun_blocks`, `PaperLib.ProbabilityTheory.tendsto_extendedExpectation_div_of_iIndepFun_blocks`, `PaperLib.ProbabilityTheory.tendsto_l1_div_liggettRealConstant_of_iIndepFun_blocks`: almost-sure, extended expectation, and $L^1(P)$ convergence under mutually independent diagonal blocks.
- `PaperLib.ProbabilityTheory.isLiggettSubadditiveArray_liggettStrictWitnessArray`, `PaperLib.ProbabilityTheory.integral_liggettStrictWitnessArray_zero`, `PaperLib.ProbabilityTheory.liggettExtendedExpectation_liggettStrictWitnessArray_one`, `PaperLib.ProbabilityTheory.exists_nontrivial_isLiggettSubadditiveArray_strict`, `PaperLib.ProbabilityTheory.exists_nontrivial_isLiggettSubadditiveArray_bot`, `PaperLib.ProbabilityTheory.liggettNonErgodicArray_add`, `PaperLib.ProbabilityTheory.exists_nontrivial_not_constant_limit_without_ergodicity`.

**Sources**: [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Liggett 1985](https://doi.org/10.1214/aop/1176992811), *An Improved Subadditive Ergodic Theorem*; [Kingman 1968](https://doi.org/10.1111/j.2517-6161.1968.tb00749.x), *The Ergodic Theory of Subadditive Stochastic Processes*


### Liggett's Improved Superadditive and Subadditive Ergodic Theorems

`PaperLib.Probability.Ergodic.LiggettSubadditive.Ergodic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/LiggettSubadditive/Ergodic.lean) · 57 public theorems · 6 definitions · 1,208 lines

Flags: 2 formalization caveats

This module develops Liggett's improved superadditive ergodic theorem and its dual subadditive theorem on probability spaces under Liggett's four minimal hypotheses (zero-anchored superadditivity/subadditivity only, block ergodicity via `ProbabilityTheory.IsErgodicProcess`, stationary increment laws via `IdentDistrib`, and one-step negative-part or positive-part integrability):

- **Superadditive interface and asymptotic slope**: `PaperLib.ProbabilityTheory.IsLiggettSuperadditive`, `PaperLib.ProbabilityTheory.superadditiveGamma`, `PaperLib.ProbabilityTheory.superadditiveGammaReal`, finiteness characterization (`PaperLib.ProbabilityTheory.superadditiveGamma_ne_top_iff`), Fekete expectation convergence (`PaperLib.ProbabilityTheory.liggett_superadditive_tendsto_integral_div`), almost-sure extended-real convergence (`PaperLib.ProbabilityTheory.liggett_superadditive_tendsto_ereal`), almost-sure `+∞` divergence when `γ = ⊤` (`PaperLib.ProbabilityTheory.liggett_superadditive_tendsto_atTop`), and almost-sure and $L^1(\mu)$ convergence when `γ < ⊤` (`PaperLib.ProbabilityTheory.liggett_superadditive_tendsto_real`).
- **Dual subadditive interface and asymptotic slope**: `PaperLib.ProbabilityTheory.IsLiggettSubadditive`, `PaperLib.ProbabilityTheory.subadditiveGamma`, `PaperLib.ProbabilityTheory.subadditiveGammaReal`, negation duality (`PaperLib.ProbabilityTheory.isLiggettSubadditive_neg_iff`, `PaperLib.ProbabilityTheory.subadditiveGamma_neg`), finiteness characterization (`PaperLib.ProbabilityTheory.subadditiveGamma_ne_bot_iff`), Fekete expectation convergence (`PaperLib.ProbabilityTheory.liggett_subadditive_tendsto_integral_div`), almost-sure `EReal` convergence (`PaperLib.ProbabilityTheory.liggett_subadditive_tendsto_ereal`), almost-sure `-∞` divergence when `γ = ⊥` (`PaperLib.ProbabilityTheory.liggett_subadditive_tendsto_atBot`), and almost-sure and $L^1(\mu)$ convergence when `⊥ < γ` (`PaperLib.ProbabilityTheory.liggett_subadditive_tendsto_real`).
- **Nonnegative i.i.d.-block specialization**: `PaperLib.ProbabilityTheory.isLiggettSuperadditive_of_nonneg_iid` and `PaperLib.ProbabilityTheory.liggett_superadditive_of_nonneg_iid`.

**Main declarations**

- `PaperLib.ProbabilityTheory.IsLiggettSuperadditive`, `PaperLib.ProbabilityTheory.isLiggettSuperadditive_iff`, `PaperLib.ProbabilityTheory.IsLiggettSuperadditive.of_ae_pairwise`, `PaperLib.ProbabilityTheory.superadditiveGamma`, `PaperLib.ProbabilityTheory.superadditiveGammaReal`: superadditive Liggett hypotheses and canonical asymptotic slope.
- `PaperLib.ProbabilityTheory.liggett_superadditive_gamma_ne_bot`, `PaperLib.ProbabilityTheory.superadditiveGamma_ne_top_iff`, `PaperLib.ProbabilityTheory.liggett_superadditive_tendsto_integral_div`, `PaperLib.ProbabilityTheory.liggett_superadditive_tendsto_ereal`, `PaperLib.ProbabilityTheory.liggett_superadditive_tendsto_atTop`, `PaperLib.ProbabilityTheory.liggett_superadditive_tendsto_ae_real`, `PaperLib.ProbabilityTheory.liggett_superadditive_tendsto_L1`, `PaperLib.ProbabilityTheory.liggett_superadditive_tendsto_real`: Liggett's superadditive ergodic theorem.
- `PaperLib.ProbabilityTheory.IsLiggettSubadditive`, `PaperLib.ProbabilityTheory.isLiggettSubadditive_iff`, `PaperLib.ProbabilityTheory.IsLiggettSubadditive.of_ae_pairwise`, `PaperLib.ProbabilityTheory.subadditiveGamma`, `PaperLib.ProbabilityTheory.subadditiveGammaReal`, `PaperLib.ProbabilityTheory.liggett_subadditive_gamma_ne_top`, `PaperLib.ProbabilityTheory.subadditiveGamma_ne_bot_iff`, `PaperLib.ProbabilityTheory.liggett_subadditive_tendsto_integral_div`, `PaperLib.ProbabilityTheory.liggett_subadditive_tendsto_ereal`, `PaperLib.ProbabilityTheory.liggett_subadditive_tendsto_atBot`, `PaperLib.ProbabilityTheory.liggett_subadditive_tendsto_ae_real`, `PaperLib.ProbabilityTheory.liggett_subadditive_tendsto_L1`, `PaperLib.ProbabilityTheory.liggett_subadditive_tendsto_real`: dual subadditive ergodic theorem.
- `PaperLib.ProbabilityTheory.isLiggettSuperadditive_of_nonneg_iid`, `PaperLib.ProbabilityTheory.superadditiveGamma_nonneg_of_nonneg`, `PaperLib.ProbabilityTheory.liggett_superadditive_of_nonneg_iid`: nonnegative i.i.d.-block specialization.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in Ergodic.LiggettSubadditive.Ergodic (Liggett's Improved Superadditive and Subadditive Ergodic Theorems). (15 declarations; Liggett 1985; Kingman 1973)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in Ergodic.LiggettSubadditive.Ergodic (Liggett's Improved Superadditive and Subadditive Ergodic Theorems). (15 declarations; Liggett 1985; Kingman 1973)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in Ergodic.LiggettSubadditive.Ergodic (Liggett's Improved Superadditive and Subadditive Ergodic Theorems). (15 declarations; Liggett 1985; Kingman 1973)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in Ergodic.LiggettSubadditive.Ergodic (Liggett's Improved Superadditive and Subadditive Ergodic Theorems). (12 declarations; Liggett 1985; Kingman 1973)

**Sources**: [Liggett 1985](https://doi.org/10.1007/978-1-4613-8542-4), *Interacting Particle Systems*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Liggett 1985](https://doi.org/10.1214/aop/1176992811), *An Improved Subadditive Ergodic Theorem*; [Kingman 1973](https://doi.org/10.1214/aop/1176996798), *Subadditive Ergodic Theory*


### Fekete Asymptotics, Steele–Liggett Greedy Tiling, and Guarded Extended Expectations

`PaperLib.Probability.Ergodic.LiggettSubadditive.Tiling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/LiggettSubadditive/Tiling.lean) · 130 public theorems · 16 definitions · 1,326 lines

Flags: 5 formalization caveats

Deterministic combinatorial, asymptotic, measurability, and extended-real expectation infrastructure underlying Liggett's improved superadditive and subadditive ergodic theorems:

- Positive-horizon superadditive and subadditive real sequences (`PaperLib.ProbabilityTheory.IsSuperadditiveSeq`, `PaperLib.ProbabilityTheory.IsSubadditiveSeq`), guarded real slopes (`PaperLib.ProbabilityTheory.superadditiveSeqLim`, `PaperLib.ProbabilityTheory.subadditiveSeqLim`), and Fekete sequence limit lemmas on `ℝ` and `EReal` (including extended-valued sequences avoiding `⊥` or `⊤`).
- Zero-anchored superadditive and subadditive deterministic arrays (`PaperLib.ProbabilityTheory.IsZeroSuperadditiveArray`, `PaperLib.ProbabilityTheory.IsZeroSubadditiveArray`), fixed-scale block decompositions (`PaperLib.ProbabilityTheory.superadditiveBlockAvg`, `PaperLib.ProbabilityTheory.subadditiveBlockAvg`), Steele–Liggett finite-lookahead greedy tiling lower and upper bounds (`PaperLib.ProbabilityTheory.superadditive_greedy_lower_bound`, `PaperLib.ProbabilityTheory.subadditive_greedy_upper_bound`), and shift monotonicity of asymptotic upper growth rates (`PaperLib.ProbabilityTheory.upperGrowthRate_shift_le`).
- Guarded extended-real expectations (`PaperLib.ProbabilityTheory.posExpectation`, `PaperLib.ProbabilityTheory.negExpectation`, `PaperLib.ProbabilityTheory.erealIntegral`) avoiding `⊤ - ⊤` indeterminacy whenever either positive or negative part has finite Lebesgue integral, together with Bochner integral agreement, monotonicity, additivity, superadditivity/subadditivity, and distributional invariance.
- Nontrivial positive and negative separation witnesses for sequences, arrays, and extended-real integrals.

**Main declarations**

- `PaperLib.ProbabilityTheory.IsSuperadditiveSeq`, `PaperLib.ProbabilityTheory.IsSubadditiveSeq`, `PaperLib.ProbabilityTheory.superadditiveSeqLim`, `PaperLib.ProbabilityTheory.subadditiveSeqLim`, `PaperLib.ProbabilityTheory.IsSuperadditiveSeq.tendsto_div_superadditiveSeqLim`, `PaperLib.ProbabilityTheory.IsSuperadditiveSeq.tendsto_ereal_div_iSup`, `PaperLib.ProbabilityTheory.IsSubadditiveSeq.tendsto_div_subadditiveSeqLim`, `PaperLib.ProbabilityTheory.IsSubadditiveSeq.tendsto_ereal_div_iInf`, `PaperLib.ProbabilityTheory.tendsto_ereal_div_iSup_of_superadditive`, `PaperLib.ProbabilityTheory.tendsto_ereal_div_iInf_of_subadditive`: real and `EReal` Fekete limit lemmas.
- `PaperLib.ProbabilityTheory.IsZeroSuperadditiveArray`, `PaperLib.ProbabilityTheory.IsZeroSubadditiveArray`, `PaperLib.ProbabilityTheory.superadditive_block_decomp_le`, `PaperLib.ProbabilityTheory.subadditive_block_decomp_ge`, `PaperLib.ProbabilityTheory.superadditiveBlockAvg`, `PaperLib.ProbabilityTheory.subadditiveBlockAvg`: fixed-scale deterministic block decompositions.
- `PaperLib.ProbabilityTheory.greedyStepDefect`, `PaperLib.ProbabilityTheory.greedyStepPenalty`, `PaperLib.ProbabilityTheory.superadditive_greedy_lower_bound`, `PaperLib.ProbabilityTheory.subadditive_greedy_upper_bound`, `PaperLib.ProbabilityTheory.upperGrowthRate`, `PaperLib.ProbabilityTheory.clampedUpperRate`, `PaperLib.ProbabilityTheory.seqGreedyPenalty`: Steele–Liggett finite-lookahead greedy tiling and clamped upper growth rates.
- `PaperLib.ProbabilityTheory.posExpectation`, `PaperLib.ProbabilityTheory.negExpectation`, `PaperLib.ProbabilityTheory.erealIntegral`, `PaperLib.ProbabilityTheory.erealIntegral_eq_integral_of_integrable`, `PaperLib.ProbabilityTheory.erealIntegral_add`, `PaperLib.ProbabilityTheory.erealIntegral_add_le`, `PaperLib.ProbabilityTheory.erealIntegral_le_add`: guarded extended-real expectation API.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in Ergodic.LiggettSubadditive.Tiling (Fekete Asymptotics, Steele-Liggett Greedy Tiling, and Guarded Extended Expectations). (15 declarations; Liggett 1985; Kingman 1973)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in Ergodic.LiggettSubadditive.Tiling (Fekete Asymptotics, Steele-Liggett Greedy Tiling, and Guarded Extended Expectations). (15 declarations; Liggett 1985; Kingman 1973)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in Ergodic.LiggettSubadditive.Tiling (Fekete Asymptotics, Steele-Liggett Greedy Tiling, and Guarded Extended Expectations). (15 declarations; Liggett 1985; Kingman 1973)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in Ergodic.LiggettSubadditive.Tiling (Fekete Asymptotics, Steele-Liggett Greedy Tiling, and Guarded Extended Expectations). (15 declarations; Liggett 1985; Kingman 1973)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in Ergodic.LiggettSubadditive.Tiling (Fekete Asymptotics, Steele-Liggett Greedy Tiling, and Guarded Extended Expectations). (15 declarations; Liggett 1985; Kingman 1973)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in Ergodic.LiggettSubadditive.Tiling (Fekete Asymptotics, Steele-Liggett Greedy Tiling, and Guarded Extended Expectations). (15 declarations; Liggett 1985; Kingman 1973)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in Ergodic.LiggettSubadditive.Tiling (Fekete Asymptotics, Steele-Liggett Greedy Tiling, and Guarded Extended Expectations). (15 declarations; Liggett 1985; Kingman 1973)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in Ergodic.LiggettSubadditive.Tiling (Fekete Asymptotics, Steele-Liggett Greedy Tiling, and Guarded Extended Expectations). (15 declarations; Liggett 1985; Kingman 1973)
- … 1 more in `data/results.jsonl.gz`

**Sources**: [Liggett 1985](https://doi.org/10.1007/978-1-4613-8542-4), *Interacting Particle Systems*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Liggett 1985](https://doi.org/10.1214/aop/1176992811), *An Improved Subadditive Ergodic Theorem*; [Kingman 1973](https://doi.org/10.1214/aop/1176996798), *Subadditive Ergodic Theory*


### Nontrivial Witnesses and Sharpness Counterexamples for Liggett's Ergodic Theorems

`PaperLib.Probability.Ergodic.LiggettSubadditive.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/LiggettSubadditive/Witnesses.lean) · 9 public theorems · 2 definitions · 373 lines

Concrete separation witnesses and sharpness counterexamples for `PaperLib.ProbabilityTheory.IsLiggettSuperadditive` and `PaperLib.ProbabilityTheory.IsLiggettSubadditive`:

- `PaperLib.ProbabilityTheory.partialSumCoord`: additive coordinate partial-sum array on `ℕ → ℝ`, satisfying `PaperLib.ProbabilityTheory.IsLiggettSuperadditive` under any i.i.d. law with integrable negative part (`PaperLib.ProbabilityTheory.isLiggettSuperadditive_partialSumCoord`), with exact asymptotic slope `PaperLib.ProbabilityTheory.superadditiveGamma_partialSumCoord`.
- `PaperLib.ProbabilityTheory.exists_isLiggettSuperadditive_finite`: symmetric Bernoulli partial sums achieving finite positive slope `1 / 2`.
- `PaperLib.ProbabilityTheory.exists_isLiggettSuperadditive_top`: heavy-tailed dyadic i.i.d. partial sums achieving infinite slope `⊤`.
- `PaperLib.ProbabilityTheory.exists_isLiggettSubadditive_bot`: negated heavy-tailed dyadic i.i.d. partial sums satisfying `PaperLib.ProbabilityTheory.IsLiggettSubadditive` with infinite slope `⊥`.
- `PaperLib.ProbabilityTheory.exists_not_isLiggettSuperadditive`: non-tautology witness on any nonzero measure space.
- `PaperLib.ProbabilityTheory.exists_superadditiveGamma_eq_bot`: sharpness counterexample showing that dropping one-step negative-part integrability allows `superadditiveGamma = ⊥`.

**Main declarations**

- `PaperLib.ProbabilityTheory.partialSumCoord`, `PaperLib.ProbabilityTheory.partialSumCoord_def`, `PaperLib.ProbabilityTheory.partialSumCoord_self`, `PaperLib.ProbabilityTheory.isLiggettSuperadditive_partialSumCoord`, `PaperLib.ProbabilityTheory.superadditiveGamma_partialSumCoord`
- `PaperLib.ProbabilityTheory.exists_isLiggettSuperadditive_finite`, `PaperLib.ProbabilityTheory.exists_isLiggettSuperadditive_top`, `PaperLib.ProbabilityTheory.exists_isLiggettSubadditive_bot`, `PaperLib.ProbabilityTheory.exists_not_isLiggettSuperadditive`, `PaperLib.ProbabilityTheory.exists_superadditiveGamma_eq_bot`

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in Ergodic.LiggettSubadditive.Witnesses (Nontrivial Witnesses and Sharpness Counterexamples for Liggett's Ergodic Theorems). (9 declarations; Liggett 1985; Kingman 1973)

**Sources**: [Liggett 1985](https://doi.org/10.1007/978-1-4613-8542-4), *Interacting Particle Systems*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Liggett 1985](https://doi.org/10.1214/aop/1176992811), *An Improved Subadditive Ergodic Theorem*; [Kingman 1973](https://doi.org/10.1214/aop/1176996798), *Subadditive Ergodic Theory*


### Liggett's Subadditive Ergodic Theorem — Definitions and Almost-Sure Convergence

`PaperLib.Probability.Ergodic.LiggettSubadditiveBase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/LiggettSubadditiveBase.lean) · 27 public theorems · 9 definitions · 1,297 lines

This module establishes the core definitions, truncation and expectation bounds, upper Birkhoff– Borel–Cantelli bound, Levental row-invariance and greedy stopping-horizon lower bound, and main almost-sure limit theorem for Liggett subadditive arrays (Liggett 1985, *Ann. Probab.* 13, 1279–1285, Theorem 1.10) in Lean with standard axioms:

- Definition of Liggett subadditive arrays (`ProbabilityTheory.IsLiggettSubadditiveArray`) under strict-upper-triangle measurability, $\mathbb{E}[X_{0,1}^+] < \infty$, origin-anchored almost-sure subadditivity $X_{0,n} \le X_{0,m} + X_{m,n}$ ($0 < m < n$), row distribution stationarity, and diagonal block stationarity and ergodicity, together with the independent-block constructor `ProbabilityTheory.IsLiggettSubadditiveArray.of_iIndepFun_blocks`.
- Extended expectation (`ProbabilityTheory.liggettExtendedExpectation`) and asymptotic time constant (`ProbabilityTheory.liggettTimeConstant`) in `EReal`, avoiding `⊤`, together with the finite real projection (`ProbabilityTheory.liggettRealConstant`).
- Complete proof of the extended almost-sure limit (`ProbabilityTheory.IsLiggettSubadditiveArray.ae_tendsto_div_liggettTimeConstant`) via diagonal block Birkhoff ergodic bounds, Borel–Cantelli control of arithmetic-progression remainders, and Levental's (1988) row-invariance and greedy stopping-horizon block-tiling lower bound using only origin-anchored subadditivity.

**Main declarations**

- `ProbabilityTheory.IsLiggettSubadditiveArray`, `ProbabilityTheory.IsLiggettSubadditiveArray.of_iIndepFun_blocks`.
- `ProbabilityTheory.liggettExtendedExpectation`, `ProbabilityTheory.liggettTimeConstant`, `ProbabilityTheory.liggettRealConstant`.
- `ProbabilityTheory.IsLiggettSubadditiveArray.ae_limsup_div_le_liggettTimeConstant`, `ProbabilityTheory.IsLiggettSubadditiveArray.ae_tendsto_div_liggettTimeConstant`.

**Sources**: [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Liggett 1985](https://doi.org/10.1214/aop/1176992811), *An Improved Subadditive Ergodic Theorem*; [Kingman 1968](https://doi.org/10.1111/j.2517-6161.1968.tb00749.x), *The Ergodic Theory of Subadditive Stochastic Processes*


### Power Spectral Densities and Spectral Ergodicity of Linear-Gaussian Systems

`PaperLib.Probability.Ergodic.LinearGaussianSpectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/LinearGaussianSpectral.lean) · 25 public theorems · 9 definitions · 1,278 lines

This module develops frequency-domain resolvents, transfer matrices, power spectral densities, Lyapunov–Fourier covariance identities, and spectral ergodicity for Schur-stable discrete-time linear state-space systems: \[ \xi_{t+1} = F \xi_t + G \varepsilon_t, \qquad y_t = H \xi_t + J \varepsilon_t, \] including the uncorrelated-noise specialization $\xi_{t+1} = F \xi_t + G w_t$, $y_t = H \xi_t + J r_t$.

**Main declarations**

- `ProbabilityTheory.schurCircleResolvent`, `ProbabilityTheory.linearTransferMatrix`, `ProbabilityTheory.linearInnovationSpectralDensity`, `ProbabilityTheory.linearStateSpaceSpectralDensity`: frequency-domain resolvents, transfer matrices, and Hermitian positive-semidefinite power spectral densities on `AddCircle (2 * Real.pi)`.
- `ProbabilityTheory.integral_fourier_linearInnovationSpectralDensity`: Lyapunov–Fourier covariance identity linking Fourier modes of the spectral density to `Matrix.steinSeries`.
- `ProbabilityTheory.linearInnovationState`, `ProbabilityTheory.linearInnovationOutput`, `ProbabilityTheory.isStationaryGaussianProcess_linearInnovationOutput`, `ProbabilityTheory.hasSpectralMeasureFamily_linearInnovationOutput`, `ProbabilityTheory.isWeaklyMixing_shift_linearInnovationOutput`, `ProbabilityTheory.isErgodicProcess_linearInnovationOutput`, `ProbabilityTheory.exists_stationaryLinearInnovationRealization`: stationary Gaussianity, spectral density representation, weak mixing, ergodicity, and realizability of Schur-stable linear-Gaussian outputs.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Meyn & Tweedie 1993](https://doi.org/10.1007/978-1-4471-3267-7), *Markov Chains and Stochastic Stability*; [Maruyama 1949](https://doi.org/10.2206/kyushumfs.4.45), *The harmonic analysis of stationary stochastic processes*; [Birkhoff 1931](https://doi.org/10.1073/pnas.17.2.656), *Proof of the Ergodic Theorem*


### Invertible Linear Operator Cocycles and Top Lyapunov Exponents

`PaperLib.Probability.Ergodic.LyapunovExponent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/LyapunovExponent.lean) · 69 public theorems · 7 definitions · 929 lines

This module develops invertible continuous linear operator cocycles over dynamical systems, subadditivity and two-sided Birkhoff domination of their log-norm sequences, strong and almost-everywhere strong measurability of iterated operator compositions, the Furstenberg--Kesten top Lyapunov exponent theorem (both subadditive expectation asymptotics and Kingman pointwise and $L^1$ convergence with ergodic constant collapse), scalar homothety reductions, and concrete positive and negative top Lyapunov exponent witnesses:

- Recursive forward cocycles of continuous linear automorphisms (`MeasureTheory.linearEquivCocycle`) and continuous linear endomorphisms (`MeasureTheory.operatorCocycle`) over an arbitrary self-map $T : \Omega \to \Omega$ on a seminormed space $V$ over a nontrivially normed field $\mathbb{K}$, with composition cocycle laws $A^{(m+n)}(\omega) = A^{(n)}(T^m \omega) \circ A^{(m)}(\omega)$ and inverse telescoping $(A^{(n+1)}(\omega))^{-1} = (A^{(n)}(\omega))^{-1} \circ A(T^n \omega)^{-1}$.
- Operator-norm strict positivity $\|A^{(n)}(\omega)\| > 0$ on nontrivial normed spaces, guarded log-norm cocycles (`MeasureTheory.logOperatorCocycle`), pointwise subadditivity $F_{m+n}(\omega) \le F_m(\omega) + F_n(T^m \omega)$, and two-sided Birkhoff sum bounds $-S_n(\log \|A^{-1}\|)(\omega) \le F_n(\omega) \le S_n(\log \|A\|)(\omega)$.
- Strong measurability and $\mu$-almost-everywhere strong measurability of forward and inverse operator cocycles, together with the Furstenberg--Kesten theorem: under a $\mu$-preserving map $T$ and $L^1(\mu)$ integrability of $\log \|A\|$ and $\log \|A^{-1}\|$, `MeasureTheory.logOperatorCocycle` is an integrable subadditive cocycle bounded below by $-\int \log \|A^{-1}\| \, d\mu$, and on finite measure spaces $\frac{1}{n} \log \|A^{(n)}(\omega)\|$ converges $\mu$-a.e. and in $L^1(\mu)$ to the $\mathcal{I}_T$-measurable integrable top Lyapunov exponent (`MeasureTheory.topLyapunovExponent`, `MeasureTheory.MeasurePreserving.exists_topLyapunovExponent`), collapsing $\mu$-almost everywhere to `MeasureTheory.subadditiveConstant` under ergodicity on probability spaces.
- Exact Birkhoff reduction for scalar unit cocycles (`MeasureTheory.logOperatorCocycle_smulLeft`) and concrete expanding and contracting witnesses on `(Bool, uniformBoolMeasure)` under the ergodic flip `Bool.not` with exact asymptotic and almost-everywhere top Lyapunov exponents $(\log 2 + \log 3) / 2 > 0$ and $-(\log 2 + \log 3) / 2 < 0$.

**Main declarations**

- `MeasureTheory.linearEquivCocycle`: iterated continuous linear equivalence cocycle $A^{(n)}(\omega) \in V \simeq_L[\mathbb{K}] V$.
- `MeasureTheory.operatorCocycle`: iterated continuous linear operator cocycle $A^{(n)}(\omega) \in V \to_L[\mathbb{K}] V$.
- `MeasureTheory.logOperatorCocycle`: log-norm sequence $F_n(\omega) := \log \|A^{(n)}(\omega)\|$.
- `MeasureTheory.topLyapunovExponent`: canonical $\mathcal{I}_T$-measurable top Lyapunov exponent $\lambda_1(\omega) = \lim_{n \to \infty} \frac{1}{n} \log \|A^{(n)}(\omega)\|$.
- `MeasureTheory.norm_operatorCocycle_pos`: strict positivity $\|A^{(n)}(\omega)\| > 0$ for all $n \in \mathbb{N}$ and $\omega \in \Omega$ when $V$ is nontrivial.
- `MeasureTheory.MeasurePreserving.isSubadditiveCocycle_logOperatorCocycle`: `logOperatorCocycle T A` is a subadditive cocycle over $T$ with respect to $\mu$.
- `MeasureTheory.MeasurePreserving.neg_integral_log_symm_le_integral_logOperatorCocycle_div`, `MeasureTheory.MeasurePreserving.bddBelow_integral_logOperatorCocycle_div`: normalized log-norm expectation lower bound and bounded-belowness on `Set.Ici 1`.
- `MeasureTheory.MeasurePreserving.exists_topLyapunovExponent`, `MeasureTheory.ae_tendsto_logOperatorCocycle_div_topLyapunovExponent`, `MeasureTheory.tendsto_integral_abs_logOperatorCocycle_div_sub_topLyapunovExponent`, `MeasureTheory.integral_topLyapunovExponent`: Furstenberg--Kesten pointwise and $L^1$ convergence to the top Lyapunov exponent on finite measure spaces.
- `Ergodic.topLyapunovExponent_ae_eq_subadditiveConstant`, `Ergodic.ae_tendsto_logOperatorCocycle_div_subadditiveConstant`, `Ergodic.tendsto_integral_abs_logOperatorCocycle_div_sub_subadditiveConstant`: ergodic collapse of the top Lyapunov exponent to `subadditiveConstant (logOperatorCocycle T A) μ`.
- `MeasureTheory.expandingBoolLinearEquiv`, `MeasureTheory.contractingBoolLinearEquiv`, `MeasureTheory.ae_tendsto_expandingBoolLinearEquiv_div`, `MeasureTheory.exists_nontrivial_pos_and_neg_lyapunovExponent`: concrete ergodic witnesses with strictly positive and strictly negative top Lyapunov exponents.

**Sources**: [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Furstenberg & Kesten 1960](https://doi.org/10.1214/aoms/1177705909), *Products of Random Matrices*; [Oseledec 1968](https://openalex.org/W2346714215), *A multiplicative ergodic theorem. Ljapunov characteristic numbers for dynamical systems*; [Kingman 1968](https://doi.org/10.1111/j.2517-6161.1968.tb00749.x), *The Ergodic Theory of Subadditive Stochastic Processes*


### Ergodic Theory of Stationary Markov Chains

`PaperLib.Probability.Ergodic.MarkovErgodic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/MarkovErgodic.lean) · 67 public theorems · 5 definitions · 1,001 lines

Ergodic theory of canonical homogeneous Markov path measures `markovChainLaw ν κ` on arbitrary measurable state spaces $(E, \mathcal{E})$, counting-measure irreducible strong laws, and periodic ergodicity-versus-mixing separation on `(Bool, uniformBoolMeasure)`.

**Main declarations**

- `ProbabilityTheory.Kernel.IsAEHarmonic`, `ProbabilityTheory.Kernel.IsAEAbsorbing`, `ProbabilityTheory.Kernel.pathEventProb`, `ProbabilityTheory.swapBoolKernel`.
- `ProbabilityTheory.Kernel.Invariant.ergodic_shift_markovChainLaw_tfae`, `ProbabilityTheory.Kernel.Invariant.ergodic_markovChainLaw_of_isIrreducible`, `ProbabilityTheory.Kernel.Invariant.eq_of_isIrreducible`, `ProbabilityTheory.Kernel.Invariant.ae_tendsto_cesaro_of_isIrreducible`, `ProbabilityTheory.Kernel.Invariant.tendsto_integral_abs_cesaro_of_isIrreducible`.

**Sources**: [Meyn & Tweedie 1993](https://doi.org/10.1007/978-1-4471-3267-7), *Markov Chains and Stochastic Stability*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Breiman 1960](https://doi.org/10.1214/aoms/1177705810), *The Strong Law of Large Numbers for a Class of Markov Chains*; [Birkhoff 1931](https://doi.org/10.1073/pnas.17.2.656), *Proof of the Ergodic Theorem*


### Parzen's Characteristic-Function Criterion and Maruyama–Itô Ergodicity

`PaperLib.Probability.Ergodic.ParzenCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/ParzenCriterion.lean) · 10 public theorems · 1 definitions · 1,196 lines

This module establishes Parzen's characteristic-function criterion for ergodicity of discrete-time strictly stationary real-valued stochastic processes, proves the Maruyama–Itô ergodicity theorem for stationary centered Gaussian sequences, and applies it to canonical fractional Gaussian noise:

- **Parzen's criterion** (`ProbabilityTheory.isErgodicProcess_iff_parzen`, `ProbabilityTheory.isErgodicProcess_iff_parzen_shift`, `ProbabilityTheory.isErgodicProcess_iff_parzen_range`): a strictly stationary process `X : ℕ → Ω → ℝ` on a probability space `(Ω, μ)` is ergodic if and only if for every `K : ℕ`, `t : Fin K → ℕ`, and `z : Fin K → ℝ`, the Cesàro averages of `∫ ω, exp (I * ∑ j, z j * (X (t j) ω - X (t j + τ) ω)) ∂μ` converge to `‖∫ ω, exp (I * ∑ j, z j * X (t j) ω) ∂μ‖ ^ 2`.
- **Stationary Gaussian stationarity and Maruyama–Itô bridge** (`ProbabilityTheory.IsStationaryCenteredGaussianSeq.isStationaryProcess`, `ProbabilityTheory.IsStationaryCenteredGaussianSeq.isErgodicProcess_of_cesaro_abs_tendsto_zero`, `ProbabilityTheory.IsStationaryCenteredGaussianSeq.isErgodicProcess_of_tendsto_zero`): every stationary centered unit-variance Gaussian sequence is strictly stationary, and is ergodic whenever `n⁻¹ * ∑ τ < n, |r τ| → 0` (in particular whenever `r τ → 0`).
- **Fractional Gaussian noise ergodicity** (`ProbabilityTheory.tendsto_fbmIncrementCorr_atTop_zero`, `ProbabilityTheory.isErgodicProcess_eval_fbmIncrementLaw`): for every Hurst exponent `0 < H < 1`, canonical fractional Gaussian noise under `fbmIncrementLaw` is ergodic.
- **Nontrivial separation witnesses** (`ProbabilityTheory.exists_nontrivial_isErgodicProcess_gaussian`, `ProbabilityTheory.not_isErgodicProcess_parzen_constReal`): a concrete ergodic long-range dependent Gaussian process at `H = 3 / 4` and a direct Parzen refutation of ergodicity for a constant `±1` process under `uniformBoolMeasure`.

**Main declarations**

- `ProbabilityTheory.isErgodicProcess_iff_parzen`, `ProbabilityTheory.isErgodicProcess_iff_parzen_shift`, `ProbabilityTheory.isErgodicProcess_iff_parzen_range`: Parzen's characteristic-function characterizations of ergodicity.
- `ProbabilityTheory.IsStationaryCenteredGaussianSeq.isStationaryProcess`: strict stationarity of stationary centered Gaussian sequences.
- `ProbabilityTheory.IsStationaryCenteredGaussianSeq.isErgodicProcess_of_cesaro_abs_tendsto_zero`, `ProbabilityTheory.IsStationaryCenteredGaussianSeq.isErgodicProcess_of_tendsto_zero`: Maruyama–Itô ergodicity criteria via Cesàro and pointwise autocovariance decay.
- `ProbabilityTheory.tendsto_fbmIncrementCorr_atTop_zero`, `ProbabilityTheory.isErgodicProcess_eval_fbmIncrementLaw`: ergodicity of fractional Gaussian noise for `0 < H < 1`.
- `ProbabilityTheory.exists_nontrivial_isErgodicProcess_gaussian`, `ProbabilityTheory.not_isErgodicProcess_parzen_constReal`: separation witnesses.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Parzen 1958](https://doi.org/10.1214/aoms/1177706731), *Conditions That a Stochastic Process be Ergodic*; [Maruyama 1949](https://doi.org/10.2206/kyushumfs.4.45), *The harmonic analysis of stationary stochastic processes*


### $\phi$- and $\psi$-Mixing Processes, Symbolic Cylinders, Hitting Times, and Cylinder Decay

`PaperLib.Probability.Ergodic.PhiPsiMixing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/PhiPsiMixing.lean) · 85 public theorems · 14 definitions · 1,330 lines

Flags: 2 formalization caveats

Uniform ($\phi$-) and multiplicative ($\psi$-) mixing for discrete-time processes, symbolic cylinders, first hitting times, shortest return times, the potential well parameter, and exponential cylinder decay for stationary $\phi$-mixing processes on measurable alphabets with measurable singletons.

**Main declarations**

- `ProbabilityTheory.processPastSigma`, `processFutureSigma`, `phiMixingCoeff`, `psiMixingCoeff`, `IsProcessPhiMixing`, `IsSummableProcessPhiMixing`, `IsProcessPsiMixing`, `psiMixingDelay`, quantitative mixing inequalities, bridges to `natPastSigma`/`natFutureSigma`/ `natProcessPhiMixing`/`IsPsiMixing`, and i.i.d. vanishing (`phiMixingCoeff_infinitePi_eq_zero`, `psiMixingCoeff_infinitePi_eq_zero`, `isProcessPsiMixing_infinitePi`, `isSummableProcessPhiMixing_infinitePi`).
- `SymbolicDynamics.wordCylinder`, `prefixCylinder`, `suffixCylinder`, `wordCylinder_eq_PiNat_wordCylinder`, `prefixCylinder_eq_PiNat_wordCylinder_reverse_res`, `ProbabilityTheory.hittingTime`, `shortestReturn`, `potentialWell`, `measureReal_hittingTime_le_le`, `measureReal_hittingTime_eq_eq`, `measureReal_hittingTime_gt_eq_prod`, `shortestReturn_pos`, `measureReal_inter_shortestReturn_pos`, `cond_hittingTime_ge_shortestReturn`, `one_sub_potentialWell_eq`.
- `ProbabilityTheory.measureReal_wordCylinder_le_exp`, `ProbabilityTheory.exists_dirac_isProcessPsiMixing_wordCylinder_eq_one`.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Bradley 2005](https://doi.org/10.1214/154957805100000104), *Basic Properties of Strong Mixing Conditions. A Survey and Some Open Questions*; [Rosenblatt 1956](https://doi.org/10.1073/pnas.42.1.43), *A Central Limit Theorem and a Strong Mixing Condition*


### Spatial Shift Mixing and Ergodicity of Poisson Random Measures

`PaperLib.Probability.Ergodic.PoissonMixing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/PoissonMixing.lean) · 7 public theorems · 1 definitions · 322 lines

Strong shift mixing, invariant 0–1 law, and ergodicity for stationary marked and unmarked Poisson random measures on finite-dimensional real inner product spaces, with witnesses on `ℝ`.

**Main declarations**

- `ProbabilityTheory.tendsto_poissonLaw_prod_inter_preimage_markedShift`, `ProbabilityTheory.poissonLaw_prod_eq_zero_or_one_of_markedShift_invariant`, `ProbabilityTheory.isErgodicAddAction_markedShift_poissonLaw_prod`
- `ProbabilityTheory.tendsto_poissonLaw_inter_preimage_shift`, `ProbabilityTheory.isErgodicAddAction_shift_poissonLaw`
- `ProbabilityTheory.isErgodicAddAction_markedShift_poissonLaw_real`, `ProbabilityTheory.not_isErgodicAddAction_markedShift_mixture_real`

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Nguyen & Zessin 1979](https://doi.org/10.1007/bf01886869), *Ergodic theorems for spatial processes*; [Birkhoff 1931](https://doi.org/10.1073/pnas.17.2.656), *Proof of the Ergodic Theorem*


### Conditional Riesz Triples and the Averaging Property

`PaperLib.Probability.Ergodic.Riesz.CondExp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/Riesz/CondExp.lean) · 38 public theorems · 2 definitions · 840 lines

Foundational Riesz-space operator theory for vector lattice (Riesz) homomorphisms, strictly positive operators (`PaperLib.LinearMap.IsStrictlyPositive`), conditional Riesz triples `(E, e, T)`, regularity and Dedekind completeness of the conditional expectation range `LinearMap.range T`, commutation of `T` with range-valued principal band projections, and the multiplicative averaging property `T (u * g) = u * T g` on the positive cone of `principalOrderIdeal e`:

1. **Vector lattice (Riesz) homomorphisms (`PaperLib.VectorLattice.IsLatticeHom`)**: add `VectorLattice.IsLatticeHom.map_disjoint` alongside the canonical `PaperLib.Analysis.BanachLattice.LocallySolid.Sublattice` API.
2. **Strictly positive linear operators (`PaperLib.LinearMap.IsStrictlyPositive`)**: extend `PaperLib.Algebra.VectorLattice.ExtensiveQuantity` with strict-positivity equivalence (`LinearMap.isStrictlyPositive_iff_pos`), monotonicity (`LinearMap.IsStrictlyPositive.monotone`), and order-comparison cancellation (`LinearMap.IsStrictlyPositive.eq_of_le_of_map_eq`).
3. **Conditional Riesz triples (`VectorLattice.ConditionalRieszTriple`)**: Dedekind complete real vector lattice `E` with weak order unit `e ≥ 0` and strictly positive, order-continuous, idempotent, unit-preserving linear projection `T : E →ₗ[ℝ] E` with Dedekind complete range.
4. **Range regularity and averaging property**: closure of `LinearMap.range T` under `|·|`, `⊔`, `⊓`, `posPart`, `negPart`, `e`, and arbitrary existing suprema and infima in `E`; commutation `T (principalBandProj p g) = principalBandProj p (T g)` for fragments `p` of `e` in `LinearMap.range T`; and the averaging identity `T (idealPosMul e u g) = idealPosMul e u (T g)` for `0 ≤ u ∈ LinearMap.range T ∩ principalOrderIdeal e` and `0 ≤ g ∈ principalOrderIdeal e`.
5. **Non-vacuity and separation witnesses**: the identity conditional expectation on `ℝ`, the two-coordinate averaging operator on `Fin 2 → ℝ`, and a negative witness for the zero operator.

**Main declarations**

- `VectorLattice.IsLatticeHom.map_disjoint`
- `LinearMap.isStrictlyPositive_iff_pos`, `LinearMap.IsStrictlyPositive.eq_of_le_of_map_eq`, `LinearMap.IsStrictlyPositive.monotone`
- `VectorLattice.ConditionalRieszTriple`, `VectorLattice.conditionalRieszTriple_def`, `VectorLattice.conditionalRieszTriple_iff`, `VectorLattice.ConditionalRieszTriple.isDedekindComplete`, `VectorLattice.ConditionalRieszTriple.isOrderedAddMonoid`, `VectorLattice.ConditionalRieszTriple.posSMulMono`
- `VectorLattice.ConditionalRieszTriple.mem_range_self`, `VectorLattice.ConditionalRieszTriple.abs_mem_range`, `VectorLattice.ConditionalRieszTriple.isVectorSublattice_range`, `VectorLattice.ConditionalRieszTriple.sup_mem_range`, `VectorLattice.ConditionalRieszTriple.inf_mem_range`, `VectorLattice.ConditionalRieszTriple.posPart_mem_range`, `VectorLattice.ConditionalRieszTriple.negPart_mem_range`, `VectorLattice.ConditionalRieszTriple.unit_mem_range`, `VectorLattice.ConditionalRieszTriple.latticeSup_mem_range`, `VectorLattice.ConditionalRieszTriple.latticeInf_mem_range`, `VectorLattice.ConditionalRieszTriple.isRegularSublattice_range`, `VectorLattice.ConditionalRieszTriple.isWeakOrderUnit_range`, `VectorLattice.ConditionalRieszTriple.map_principalBandProj_of_mem_range`, `VectorLattice.ConditionalRieszTriple.map_idealPosMul_fragment_of_mem_range`, `VectorLattice.ConditionalRieszTriple.averaging_posMul`, `VectorLattice.ConditionalRieszTriple.averaging_posMul_map`
- `VectorLattice.conditionalRieszTriple_real`, `VectorLattice.avgFin2`, `VectorLattice.conditionalRieszTriple_fin2`, `VectorLattice.not_conditionalRieszTriple_zero_real`

**Sources**: [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Kuo, Labuschagne & Watson 2004](https://doi.org/10.1016/j.jmaa.2004.08.050), *Conditional expectations on Riesz spaces*; [Grobler 2013](https://doi.org/10.1016/j.indag.2013.02.003), *Jensen's and martingale inequalities in Riesz spaces*


### The $L^1(T)$ Space and Extended Conditional Expectation of a Conditional Riesz Triple

`PaperLib.Probability.Ergodic.Riesz.L1Space` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/Riesz/L1Space.lean) · 29 public theorems · 6 definitions · 1,125 lines

For a conditional Riesz triple `(E, e, T)` with universal completion `E^u = UniversalCompletion e he` and canonical Riesz embedding `univEmbed e : E →ₗ[ℝ] E^u`, this module constructs the natural domain `L^1(T)` of the extended conditional expectation `extCondExp` (following Kuo, Labuschagne, and Watson, *Conditional expectations on Riesz spaces*, J. Math. Anal. Appl. 303 (2005), 509–521):

1. **Positive domain cone `l1Cone` and positive extension `extCondExpPos`**: `hT.l1Cone` consists of all `u ≥ 0` in `E^u` for which `{univEmbed e (T y) | 0 ≤ y ∧ univEmbed e y ≤ u}` is bounded above in `E^u`, with `hT.extCondExpPos u = latticeSup {univEmbed e (T y) | 0 ≤ y ∧ univEmbed e y ≤ u}`. We prove order density of the lower-approximating set `{y : E | 0 ≤ y ∧ univEmbed e y ≤ u}`, additivity, positive homogeneity, strict positivity, invariance of `hT.l1Cone` and idempotence of `extCondExpPos`, and order continuity from below (monotone convergence / Beppo Levi) on `hT.l1Cone`.
2. **The vector lattice `l1Space` ($L^1(T) = D - D$) and embedding `l1Embed`**: `hT.l1Space : Submodule ℝ (UniversalCompletion e hT.nonneg_unit)` consists of all `f` with `|f| ∈ hT.l1Cone`. It is an order ideal and regular sublattice of `E^u`, hence Dedekind complete, and receives an order-continuous, injective Riesz embedding `hT.l1Embed : E →ₗ[ℝ] ↥hT.l1Space` onto an order-dense order ideal.
3. **Extended conditional expectation `extCondExp`**: `hT.extCondExp : ↥hT.l1Space →ₗ[ℝ] ↥hT.l1Space` extends `T` (`extCondExp_l1Embed`) and makes `(↥hT.l1Space, hT.l1Unit, hT.extCondExp)` a conditional Riesz triple (`conditionalRieszTriple_extCondExp`).

**Main declarations**

- `VectorLattice.ConditionalRieszTriple.l1Cone`, `VectorLattice.ConditionalRieszTriple.extCondExpPos`, `VectorLattice.ConditionalRieszTriple.extCondExpPos_nonneg`, `VectorLattice.ConditionalRieszTriple.extCondExpPos_mem_l1Cone`, `VectorLattice.ConditionalRieszTriple.extCondExpPos_idem`, `VectorLattice.ConditionalRieszTriple.univEmbed_mem_l1Cone`, `VectorLattice.ConditionalRieszTriple.extCondExpPos_univEmbed`, `VectorLattice.ConditionalRieszTriple.extCondExpPos_mono`, `VectorLattice.ConditionalRieszTriple.extCondExpPos_add`, `VectorLattice.ConditionalRieszTriple.extCondExpPos_smul`, `VectorLattice.ConditionalRieszTriple.extCondExpPos_eq_zero_iff`, `VectorLattice.ConditionalRieszTriple.extCondExpPos_orderContinuous_below`
- `VectorLattice.ConditionalRieszTriple.l1Space`, `VectorLattice.ConditionalRieszTriple.isOrderIdeal_l1Space`, `VectorLattice.ConditionalRieszTriple.isRegularSublattice_l1Space`, `VectorLattice.ConditionalRieszTriple.instIsDedekindCompleteL1Space`, `VectorLattice.ConditionalRieszTriple.mem_l1Space_iff_sub_l1Cone`
- `VectorLattice.ConditionalRieszTriple.l1Unit`, `VectorLattice.ConditionalRieszTriple.l1Embed`, `VectorLattice.ConditionalRieszTriple.isLatticeHom_l1Embed`, `VectorLattice.ConditionalRieszTriple.l1Embed_unit`, `VectorLattice.ConditionalRieszTriple.l1Embed_injective`, `VectorLattice.ConditionalRieszTriple.isOrderIdeal_range_l1Embed`, `VectorLattice.ConditionalRieszTriple.isOrderDense_range_l1Embed`, `VectorLattice.ConditionalRieszTriple.isOrderContinuous_l1Embed`
- `VectorLattice.ConditionalRieszTriple.extCondExp`, `VectorLattice.ConditionalRieszTriple.extCondExp_of_nonneg`, `VectorLattice.ConditionalRieszTriple.extCondExp_l1Embed`, `VectorLattice.ConditionalRieszTriple.conditionalRieszTriple_extCondExp`

**Sources**: [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Kuo, Labuschagne & Watson 2004](https://doi.org/10.1016/j.jmaa.2004.08.050), *Conditional expectations on Riesz spaces*; [Grobler 2013](https://doi.org/10.1016/j.indag.2013.02.003), *Jensen's and martingale inequalities in Riesz spaces*


### Norm Identification on $L^\infty(T)$ from $L^q(T)$ Norms

`PaperLib.Probability.Ergodic.Riesz.LInftyIdentification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/Riesz/LInftyIdentification.lean) · 1 public theorems · 0 definitions · 1,106 lines

Following Azouzi and Trabelsi (*$L_p$-spaces with respect to conditional expectation on Riesz spaces*, J. Math. Anal. Appl. 447 (2017), 798–816, Theorem 3.13), this module proves that two elements `f, g ∈ hT.lInftySpace` with identical `L^q(T)` norms for all `1 < q` have equal `L^\infty(T)` norms (`VectorLattice.ConditionalRieszTriple.eq_of_lpNorm_eq`).

**Main declarations**

- `VectorLattice.ConditionalRieszTriple.eq_of_lpNorm_eq`

**Sources**: [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Kuo, Labuschagne & Watson 2004](https://doi.org/10.1016/j.jmaa.2004.08.050), *Conditional expectations on Riesz spaces*; [Grobler, Labuschagne & Marraffa 2013](https://doi.org/10.1016/j.jmaa.2013.08.037), *Quadratic variation of martingales in Riesz spaces*


### Riesz-Space $L^\infty(T)$ Space, Averaging, and Hölder Inequality

`PaperLib.Probability.Ergodic.Riesz.LInftySpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/Riesz/LInftySpace.lean) · 22 public theorems · 2 definitions · 734 lines

Following Azouzi and Trabelsi (*$L_p$-spaces with respect to conditional expectation on Riesz spaces*, J. Math. Anal. Appl. 447 (2017), 798–816), for a conditional Riesz triple `(E, e, T)` with universal completion `E^u = UniversalCompletion e hT.nonneg_unit`, this module develops the space $L^\infty(T)$ and its vector-valued norm:

1. **The space $L^\infty(T)$ (`hT.lInftySpace`, `hT.lInftyNorm`)**: `hT.lInftySpace` is the order ideal `{f : E^u | ∃ u ∈ LinearMap.range hT.extCondExp, |f| ≤ u.1}`, equipped with the `E^u`-valued norm `hT.lInftyNorm f = latticeInf {w | (∃ u ∈ LinearMap.range hT.extCondExp, u.1 = w) ∧ |f| ≤ w}`. It contains `principalOrderIdeal (1 : E^u)` and `LinearMap.range hT.extCondExp`, embeds into `hT.lpSpace p` for every `1 ≤ p`, and `hT.lInftyNorm f` is attained in `LinearMap.range hT.extCondExp`.
2. **Pull-out averaging and $L^\infty(T)$–$L^1(T)$ Hölder inequality**: For `u ∈ LinearMap.range hT.extCondExp` and `g ∈ hT.l1Space`, `u.1 * g ∈ hT.l1Space` and `(hT.extCondExp ⟨u.1 * g, _⟩).1 = u.1 * (hT.extCondExp ⟨g, _⟩).1`, yielding `|(hT.extCondExp ⟨f * g, hfg⟩).1| ≤ hT.lInftyNorm f * hT.lpNorm 1 g` for all `f ∈ hT.lInftySpace`, `g ∈ hT.l1Space` (`ConditionalRieszTriple.holder_lInfty_l1`).

**Main declarations**

- `VectorLattice.ConditionalRieszTriple.lInftySpace`, `VectorLattice.ConditionalRieszTriple.lInftySpace_def`, `VectorLattice.ConditionalRieszTriple.mem_lInftySpace_iff`, `VectorLattice.ConditionalRieszTriple.isOrderIdeal_lInftySpace`, `VectorLattice.ConditionalRieszTriple.instIsVectorSublatticeLInftySpace`, `VectorLattice.ConditionalRieszTriple.isRegularSublattice_lInftySpace`, `VectorLattice.ConditionalRieszTriple.lInftySpace_le_l1Space`, `VectorLattice.ConditionalRieszTriple.principalOrderIdeal_one_le_lInftySpace`, `VectorLattice.ConditionalRieszTriple.univEmbed_mem_lInftySpace`, `VectorLattice.ConditionalRieszTriple.range_extCondExp_mem_lInftySpace`, `VectorLattice.ConditionalRieszTriple.extCondExp_mem_lInftySpace`, `VectorLattice.ConditionalRieszTriple.range_extCondExp_univRpow_mem_l1Cone`, `VectorLattice.ConditionalRieszTriple.lInftySpace_le_lpSpace`
- `VectorLattice.ConditionalRieszTriple.lInftyNorm`, `VectorLattice.ConditionalRieszTriple.lInftyNorm_def`, `VectorLattice.ConditionalRieszTriple.isGLB_lInftyNorm`, `VectorLattice.ConditionalRieszTriple.lInftyNorm_nonneg`, `VectorLattice.ConditionalRieszTriple.abs_le_lInftyNorm`, `VectorLattice.ConditionalRieszTriple.lInftyNorm_le_of_abs_le_mem_range`, `VectorLattice.ConditionalRieszTriple.lInftyNorm_le_of_abs_le_smul`, `VectorLattice.ConditionalRieszTriple.lInftyNorm_mem_range_extCondExp`
- `VectorLattice.ConditionalRieszTriple.extCondExpPos_mul_of_mem_range_extCondExp`, `VectorLattice.ConditionalRieszTriple.mul_mem_l1Space_of_mem_range_extCondExp`, `VectorLattice.ConditionalRieszTriple.extCondExp_mul_of_mem_range_extCondExp`, `VectorLattice.ConditionalRieszTriple.holder_lInfty_l1`

**Sources**: [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Kuo, Labuschagne & Watson 2004](https://doi.org/10.1016/j.jmaa.2004.08.050), *Conditional expectations on Riesz spaces*; [Grobler 2013](https://doi.org/10.1016/j.indag.2013.02.003), *Jensen's and martingale inequalities in Riesz spaces*


### Riesz-Space $L^p(T)$ Spaces ($1 \le p < \infty$)

`PaperLib.Probability.Ergodic.Riesz.LpSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/Riesz/LpSpace.lean) · 6 public theorems · 2 definitions · 131 lines

Following Azouzi and Trabelsi (*$L_p$-spaces with respect to conditional expectation on Riesz spaces*, J. Math. Anal. Appl. 447 (2017), 798–816), for a conditional Riesz triple `(E, e, T)` with universal completion `E^u = UniversalCompletion e hT.nonneg_unit`, this module defines the vector-valued $L^p(T)$ spaces (`hT.lpSpace p`) and $E^u$-valued norms (`hT.lpNorm p`):

- For `1 ≤ p`, `hT.lpSpace p` consists of all `f : E^u` with `univRpow e |f| p ∈ hT.l1Cone`, equipped with `hT.lpNorm p f = univRpow e (hT.extCondExpPos (univRpow e |f| p)) (1 / p)`.
- At `p = 1`, `hT.lpSpace 1 = hT.l1Space` and `hT.lpNorm 1 f.1 = (hT.extCondExp |f|).1`.

**Main declarations**

- `VectorLattice.ConditionalRieszTriple.lpSpace`, `VectorLattice.ConditionalRieszTriple.mem_lpSpace_iff`, `VectorLattice.ConditionalRieszTriple.lpSpace_one_eq`, `VectorLattice.ConditionalRieszTriple.lpNorm`, `VectorLattice.ConditionalRieszTriple.lpNorm_def`, `VectorLattice.ConditionalRieszTriple.lpNorm_nonneg`, `VectorLattice.ConditionalRieszTriple.lpNorm_one_of_nonneg`, `VectorLattice.ConditionalRieszTriple.lpNorm_one_eq_extCondExp_abs`

**Sources**: [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Grobler 2013](https://doi.org/10.1016/j.indag.2013.02.003), *Jensen's and martingale inequalities in Riesz spaces*; [Grobler, Labuschagne & Marraffa 2013](https://doi.org/10.1016/j.jmaa.2013.08.037), *Quadratic variation of martingales in Riesz spaces*; [Kuo, Labuschagne & Watson 2004](https://doi.org/10.1016/j.jmaa.2004.08.050), *Conditional expectations on Riesz spaces*


### Band Projection Calculus and Orthogonal Partitions

`PaperLib.Probability.Ergodic.Riesz.OrthPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/Riesz/OrthPartition.lean) · 25 public theorems · 7 definitions · 729 lines

Foundational lattice-theoretic tools for universal completions of Dedekind complete real vector lattices:

1. **Principal band projection calculus**: composition of principal band projections onto fragments (`principalBandProj_principalBandProj`), interaction with order ideals and `compOf`, and `isLatticeHom_principalBandProj`.
2. **Orthogonal partitions of unity (`VectorLattice.CountableOrthPartition`, `VectorLattice.OrthPartition`)**: trivial partitions, common refinements, orthogonal recovery (`eq_of_orthPartition_proj_eq`, `eq_of_principalBandProj_partition_eq`), and orthogonal gluing (`exists_glue_of_orthPartition`, `exists_glue_of_partition`).

**Main declarations**

- `VectorLattice.principalBandProj_zero_left`, `VectorLattice.isLatticeHom_principalBandProj`, `VectorLattice.principalBandProj_principalBandProj`, `VectorLattice.mem_principalBand_of_mem_principalOrderIdeal`, `VectorLattice.principalBandProj_eq_zero_of_disjoint_of_mem_principalOrderIdeal`, `VectorLattice.principalBandProj_mem_principalOrderIdeal`, `VectorLattice.principalBandProj_self_of_isFragment`, `VectorLattice.principalBandProj_compOf_of_mem_principalOrderIdeal`, `VectorLattice.principalBandProj_compOf_eq_compOf`
- `VectorLattice.CountableOrthPartition`, `VectorLattice.CountableOrthPartition.trivial`, `VectorLattice.CountableOrthPartition.refine`, `VectorLattice.CountableOrthPartition.toOrthPartition`
- `VectorLattice.OrthPartition`, `VectorLattice.OrthPartition.trivial`, `VectorLattice.OrthPartition.refine`
- `VectorLattice.principalBandProj_eq_of_orthPartition_eq`, `VectorLattice.eq_of_orthPartition_proj_eq`, `VectorLattice.eq_of_principalBandProj_partition_eq`, `VectorLattice.isLUB_principalBandProj_of_nonneg`, `VectorLattice.exists_glue_of_orthPartition`, `VectorLattice.exists_glue_of_partition`

**Sources**: [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Kuo, Labuschagne & Watson 2004](https://doi.org/10.1016/j.jmaa.2004.08.050), *Conditional expectations on Riesz spaces*; [Grobler 2013](https://doi.org/10.1016/j.indag.2013.02.003), *Jensen's and martingale inequalities in Riesz spaces*


### $T$-Universal Completeness of $L^1(T)$

`PaperLib.Probability.Ergodic.Riesz.TUniversalComplete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/Riesz/TUniversalComplete.lean) · 10 public theorems · 1 definitions · 477 lines

Following Kuo, Labuschagne, and Watson (*Conditional expectations on Riesz spaces*, J. Math. Anal. Appl. 303 (2005), 509–521, Theorem 3.7), a Dedekind complete real Riesz space `E` equipped with a linear operator `T : E →ₗ[ℝ] E` is *$T$-universally complete* if every nonempty upwards-directed family `(fᵢ)` in `E⁺` whose `T`-images `(T fᵢ)` are order bounded above in `E` is itself order bounded above in `E`.

**Main definitions**

- `PaperLib.VectorLattice.IsTUniversallyComplete`: predicate expressing that a Dedekind complete ordered real vector lattice `(E, T)` satisfies the $T$-universal completeness condition.

**Main results**

- `PaperLib.VectorLattice.isTUniversallyComplete_def`, `PaperLib.VectorLattice.isTUniversallyComplete_iff`: definitional and logical characterizations of `PaperLib.VectorLattice.IsTUniversallyComplete`.
- `PaperLib.VectorLattice.IsTUniversallyComplete.isOrderedAddMonoid`, `PaperLib.VectorLattice.IsTUniversallyComplete.posSMulMono`, `PaperLib.VectorLattice.IsTUniversallyComplete.isDedekindComplete`, `PaperLib.VectorLattice.IsTUniversallyComplete.bddAbove`: projection and accessor theorems for `PaperLib.VectorLattice.IsTUniversallyComplete`.
- `PaperLib.VectorLattice.ConditionalRieszTriple.isTUniversallyComplete_l1Space`: for every conditional Riesz triple `(E, e, T)`, `(↥hT.l1Space, hT.extCondExp)` is `hT.extCondExp`-universally complete (Kuo–Labuschagne–Watson 2005, Theorem 3.7).
- `PaperLib.VectorLattice.isTUniversallyComplete_id_real`, `PaperLib.VectorLattice.not_isTUniversallyComplete_zero_real`, `PaperLib.VectorLattice.not_isTUniversallyComplete_id_realLexProd`: positive non-vacuity and negative separation witnesses.

**Sources**: [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Kuo, Labuschagne & Watson 2004](https://doi.org/10.1016/j.jmaa.2004.08.050), *Conditional expectations on Riesz spaces*; [Grobler 2013](https://doi.org/10.1016/j.indag.2013.02.003), *Jensen's and martingale inequalities in Riesz spaces*


### Dedekind and Lateral Completeness of the Universal Completion $E^u$

`PaperLib.Probability.Ergodic.Riesz.UniversalCompleteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/Riesz/UniversalCompleteness.lean) · 1 public theorems · 4 definitions · 596 lines

This module establishes the order-completeness properties of `VectorLattice.UniversalCompletion` for any Dedekind complete real vector lattice `E` and `e ≥ 0`:

1. **Dedekind completeness (`VectorLattice.instIsDedekindCompleteUniversalCompletion`)**: every nonempty bounded-above subset of `UniversalCompletion e he` admits a least upper bound, constructed sectionwise over an upper-bound orthogonal partition of `e`.
2. **Lateral completeness (`VectorLattice.isLaterallyComplete_universalCompletion`)**: every nonempty pairwise disjoint subset of nonnegative elements in `UniversalCompletion e he` admits a least upper bound, constructed by gluing carrier fragments `compOf p (a.val p)` and completing by `e - r₀`.

**Main declarations**

- `VectorLattice.instIsDedekindCompleteUniversalCompletion`
- `VectorLattice.isLaterallyComplete_universalCompletion`

**Sources**: [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Kuo, Labuschagne & Watson 2004](https://doi.org/10.1016/j.jmaa.2004.08.050), *Conditional expectations on Riesz spaces*; [Grobler 2013](https://doi.org/10.1016/j.indag.2013.02.003), *Jensen's and martingale inequalities in Riesz spaces*


### Universal Completion $E^u$ of a Dedekind Complete Vector Lattice

`PaperLib.Probability.Ergodic.Riesz.UniversalCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/Riesz/UniversalCompletion.lean) · 17 public theorems · 21 definitions · 1,150 lines

This module constructs the universal completion $E^u$ (`VectorLattice.UniversalCompletion`) of a Dedekind complete real vector lattice $E$ with nonnegative element $e \ge 0$ via orthogonal partitions of unity (`VectorLattice.OrthPartition`), and equips $E^u$ with its canonical Dedekind complete, laterally complete, unital commutative $f$-algebra structure.

**Main declarations**

- `VectorLattice.PreUniversalElem`, `VectorLattice.PreUniversalElem.Rel`, `VectorLattice.PreUniversalElem.setoid`, `VectorLattice.UniversalCompletion`, `VectorLattice.UniversalCompletion.mk`, `VectorLattice.UniversalCompletion.mk_sound`, `VectorLattice.UniversalCompletion.mk_eq_mk_iff`, `VectorLattice.UniversalCompletion.exists_rep`, `VectorLattice.UniversalCompletion.exists_common_rep₂`, `VectorLattice.UniversalCompletion.exists_common_rep₃`, `VectorLattice.UniversalCompletion.le_mk_iff`, `VectorLattice.UniversalCompletion.zero_eq_mk_on`, `VectorLattice.UniversalCompletion.one_eq_mk_on`, `VectorLattice.UniversalCompletion.add_mk`, `VectorLattice.UniversalCompletion.sup_mk`, `VectorLattice.UniversalCompletion.inf_mk`, `VectorLattice.UniversalCompletion.mul_mk`
- `VectorLattice.instLatticeUniversalCompletion`, `VectorLattice.instCommRingUniversalCompletion`, `VectorLattice.instAlgebraRealUniversalCompletion`, `VectorLattice.instIsFAlgebraUniversalCompletion`, `VectorLattice.instIsWeakOrderUnitOneUniversalCompletion`

**Sources**: [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Kuo, Labuschagne & Watson 2004](https://doi.org/10.1016/j.jmaa.2004.08.050), *Conditional expectations on Riesz spaces*; [Grobler 2013](https://doi.org/10.1016/j.indag.2013.02.003), *Jensen's and martingale inequalities in Riesz spaces*


### Canonical Riesz Embedding into the Universal Completion $E^u$

`PaperLib.Probability.Ergodic.Riesz.UniversalEmbed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/Riesz/UniversalEmbed.lean) · 12 public theorems · 6 definitions · 748 lines

This module constructs the canonical order-continuous Riesz embedding `VectorLattice.univEmbed e : E →ₗ[ℝ] UniversalCompletion e ‹IsWeakOrderUnit e›.nonneg` of a Dedekind complete real vector lattice `E` with weak order unit `e` into its universal completion $E^u$, and proves its fundamental order-ideal, order-density, order-continuity, and multiplicative intertwining properties:

1. **Archimedean orthogonal partition (`VectorLattice.archPart`)**: for every `x : E`, the fragments `archSeq e x n = compOf e (((n + 1 : ℕ) : ℝ) • e - |x|)⁺ - compOf e ((n : ℝ) • e - |x|)⁺` form a `CountableOrthPartition e` on each piece of which `x` is bounded.
2. **Canonical Riesz embedding (`VectorLattice.univEmbed`)**: `univEmbed e` is an injective order-continuous Riesz homomorphism mapping `e` to `1 : UniversalCompletion e he`, with order-dense order-ideal range `LinearMap.range (univEmbed e)`.
3. **Order-ideal identification and multiplication intertwining**: `principalOrderIdeal (1 : UniversalCompletion e he)` corresponds bijectively via `univEmbed e` to `principalOrderIdeal e` (`principalOrderIdeal_one_eq_range`), and `univEmbed e` intertwines `idealPosMul e` with multiplication in `UniversalCompletion e he` (`univEmbed_idealPosMul`).

**Main declarations**

- `VectorLattice.archCum`, `VectorLattice.archSeq`, `VectorLattice.isFragment_archSeq`, `VectorLattice.archSeq_disjoint`, `VectorLattice.isLUB_archSeq`, `VectorLattice.archPart`
- `VectorLattice.univEmbed`, `VectorLattice.isLatticeHom_univEmbed`, `VectorLattice.univEmbed_unit`, `VectorLattice.univEmbed_injective`, `VectorLattice.principalOrderIdeal_one_eq_range`, `VectorLattice.isOrderIdeal_range_univEmbed`, `VectorLattice.isOrderDense_range_univEmbed`, `VectorLattice.isOrderContinuous_univEmbed`, `VectorLattice.univEmbed_idealPosMul`, `VectorLattice.univEmbed_real_surjective`

**Sources**: [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Kuo, Labuschagne & Watson 2004](https://doi.org/10.1016/j.jmaa.2004.08.050), *Conditional expectations on Riesz spaces*; [Grobler 2013](https://doi.org/10.1016/j.indag.2013.02.003), *Jensen's and martingale inequalities in Riesz spaces*


### Real Power Functional Calculus on the Positive Cone of a Universal Completion

`PaperLib.Probability.Ergodic.Riesz.UniversalRpow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/Riesz/UniversalRpow.lean) · 13 public theorems · 1 definitions · 1,289 lines

This module extends the principal-ideal real power calculus `idealRpow 1 · q` (`q > 0`) from `principalOrderIdeal (1 : UniversalCompletion e he)` to the entire positive cone `(UniversalCompletion e he)⁺` via monotone truncation: `univRpow e u q := latticeSup (Set.range fun n : ℕ ↦ idealRpow 1 (u ⊓ ((n : ℝ) • 1)) q)`.

**Main declarations**

- `VectorLattice.univRpow`, `VectorLattice.isLUB_univRpow`, `VectorLattice.univRpow_nonneg`, `VectorLattice.univRpow_eq_idealRpow`
- `VectorLattice.univRpow_zero`, `VectorLattice.univRpow_one`, `VectorLattice.univRpow_mono`, `VectorLattice.univRpow_fragment`, `VectorLattice.univRpow_step_fn`, `VectorLattice.univRpow_smul`, `VectorLattice.univRpow_orderContinuous_below`, `VectorLattice.univRpow_univEmbed`
- `VectorLattice.mul_le_young_univ`, `VectorLattice.univRpow_add_le_rpow_two`

**Sources**: [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Grobler 2013](https://doi.org/10.1016/j.indag.2013.02.003), *Jensen's and martingale inequalities in Riesz spaces*; [Grobler, Labuschagne & Marraffa 2013](https://doi.org/10.1016/j.jmaa.2013.08.037), *Quadratic variation of martingales in Riesz spaces*


### Convex Averaging Sequences and Marked Poisson Spatial Ergodic Theorems

`PaperLib.Probability.Ergodic.SpatialErgodic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/SpatialErgodic.lean) · 38 public theorems · 8 definitions · 1,023 lines

Convex averaging sequences (`Convex.IsAveragingSeq`), spatial Birkhoff averages (`MeasureTheory.spatialBirkhoffAvg`), Tempelman transfer to finite-dimensional inner product spaces, Daley–Vere-Jones Proposition 13.4.I for stationary marked Poisson random measures with `SigmaFinite` mark measure `ν`, Matthes–Mecke marked Palm equivalence, and witnesses on `ℝ`, `ℝ²`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsAveragingSeq`, `isAveragingSeq_def`, `isAveragingSeq_iff`, `IsAveragingSeq.convex`, `IsAveragingSeq.isCompact`, `IsAveragingSeq.monotone`, `IsAveragingSeq.exists_ball_subset`, `IsAveragingSeq.eventually_exists_closedBall_subset`, `IsAveragingSeq.isConvexBody_eventually`, `IsAveragingSeq.add_closedBall`, `IsAveragingSeq.eroded`, `IsAveragingSeq.eroded_shift`, `IsAveragingSeq.volume_pos`, `IsAveragingSeq.volumeReal_pos`, `IsAveragingSeq.volume_ne_top`, `IsAveragingSeq.tendsto_volume_atTop`, `IsAveragingSeq.tendsto_volumeReal_atTop`, `IsAveragingSeq.tendsto_volumeReal_add_closedBall_ratio`, `IsAveragingSeq.tendsto_volumeReal_eroded_ratio`, `spatialBirkhoffAvg`, `spatialBirkhoffAvg_def`, `spatialBirkhoffAvg_eq_addActionSetAvg`, `spatialBirkhoffAvg_empty`, `spatialBirkhoffAvg_zero_fun`, `spatialBirkhoffAvg_smul`, `spatialBirkhoffAvg_neg`, `spatialBirkhoffAvg_const`, `isPointwiseAveragingSetSeq_of_isAveragingSeq`, `isMeanAveragingSetSeq_of_isAveragingSeq`, `IsAveragingSeq.ae_tendsto_spatialBirkhoffAvg_condExp`, `IsAveragingSeq.ae_tendsto_spatialBirkhoffAvg_integral`, `IsAveragingSeq.tendsto_l2_spatialBirkhoffAvg_integral`, `ae_tendsto_spatialAvg_markedShift_poissonLaw_ennreal`, `lintegral_markedPalmMeasure_poissonLaw_prod`, `IsPoissonRandomMeasure.ae_tendsto_spatialAvg_markedShift_ennreal`, `IsPoissonRandomMeasure.ae_tendsto_spatialAvg_markedShift`, `IsPoissonRandomMeasure.ae_tendsto_reduced_spatialAvg_markedShift_ennreal`, `isAveragingSeq_closedBall`, `ae_tendsto_count_div_volume_poissonLaw_real`, `ae_tendsto_count_div_volume_poissonLaw_plane` …

**Sources**: [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Nguyen & Zessin 1979](https://doi.org/10.1007/bf01886869), *Ergodic theorems for spatial processes*; [Birkhoff 1931](https://doi.org/10.1073/pnas.17.2.656), *Proof of the Ergodic Theorem*


### Strictly Stationary and Ergodic Stochastic Processes

`PaperLib.Probability.Ergodic.StationaryProcess` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/StationaryProcess.lean) · 52 public theorems · 4 definitions · 928 lines

This module develops discrete-time strictly stationary and ergodic stochastic processes via the canonical one-sided shift dynamical system on trajectory space:

- Coordinatewise almost-everywhere measurable strictly stationary and ergodic process predicates (`ProbabilityTheory.IsStationaryProcess`, `ProbabilityTheory.IsErgodicProcess`) and their almost-everywhere congruence invariance.
- Finite-dimensional marginal and shifted-path characterizations of strict stationarity on finite measure spaces (`ProbabilityTheory.isStationaryProcess_tfae`, `ProbabilityTheory.isStationaryProcess_iff_forall_map_processShift_eq`, `ProbabilityTheory.isStationaryProcess_iff_forall_blockLaw_eq_prefixLaw`), single-coordinate distributional and real-normed-space integral invariance, and lag-covariance stationarity (`ProbabilityTheory.IsStationaryProcess.identDistrib_mul_lag`, `ProbabilityTheory.IsStationaryProcess.integrable_mul_coord`, `ProbabilityTheory.IsStationaryProcess.integral_mul_lag_eq`).
- Dynamical orbit codings, sliding-block and instantaneous factor codings (`ProbabilityTheory.slidingBlockFactor`), contractability and exchangeability bridges, homogeneous Markov chain stationarity characterizations, and Kolmogorov–Bernoulli ergodicity of mutually independent identically distributed sequences.
- Pointwise and $L^1$ mean ergodic theorems for strictly stationary and ergodic processes, both in general coordinatewise almost-everywhere measurable form and in explicit pulled-back shift invariant conditional-expectation form.
- Concrete separation witnesses on the two-element discrete state space `Bool` and nontrivial existential separation witnesses.

**Main declarations**

- `ProbabilityTheory.IsStationaryProcess`, `ProbabilityTheory.IsErgodicProcess`: strict stationarity and ergodicity of `X : ℕ → Ω → α` under `μ`.
- `ProbabilityTheory.isStationaryProcess_tfae`, `ProbabilityTheory.isStationaryProcess_iff_forall_map_processShift_eq`, `ProbabilityTheory.isStationaryProcess_iff_forall_blockLaw_eq_prefixLaw`: equivalent path-shift and finite-block characterizations of strict stationarity on finite measure spaces.
- `ProbabilityTheory.IsStationaryProcess.identDistrib_coord`, `ProbabilityTheory.IsStationaryProcess.integral_eq`, `ProbabilityTheory.IsStationaryProcess.identDistrib_mul_lag`, `ProbabilityTheory.IsStationaryProcess.integrable_mul_coord`, `ProbabilityTheory.IsStationaryProcess.integral_mul_lag_eq`: marginal, expectation, and $L^2$ autocovariance invariance.
- `ProbabilityTheory.slidingBlockFactor`, `ProbabilityTheory.IsStationaryProcess.slidingBlockFactor`, `ProbabilityTheory.IsErgodicProcess.slidingBlockFactor`: sliding-block factor codings.
- `ProbabilityTheory.isStationaryProcess_orbit`, `ProbabilityTheory.isErgodicProcess_orbit`, `ProbabilityTheory.isStationaryProcess_of_contractable`, `ProbabilityTheory.isStationaryProcess_of_exchangeable`, `ProbabilityTheory.isStationaryProcess_markovChainLaw_iff`, `ProbabilityTheory.isErgodicProcess_of_iIndepFun_identDistrib`: dynamical, symmetry, Markov, and independence bridges.
- `ProbabilityTheory.IsStationaryProcess.exists_ae_and_l1_tendsto_cesaro`, `ProbabilityTheory.IsStationaryProcess.ae_tendsto_cesaro_condExp`, `ProbabilityTheory.IsStationaryProcess.tendsto_l1_cesaro_condExp`, `ProbabilityTheory.IsErgodicProcess.ae_tendsto_cesaro_integral`, `ProbabilityTheory.IsErgodicProcess.tendsto_l1_cesaro_integral`: pointwise and $L^1$ mean ergodic theorems for processes.
- `ProbabilityTheory.isErgodicProcess_coinFlip`, `ProbabilityTheory.isStationaryProcess_constBool`, `ProbabilityTheory.not_isErgodicProcess_constBool`, `ProbabilityTheory.not_isStationaryProcess_impulseBool`, `ProbabilityTheory.exists_nontrivial_isErgodicProcess`, `ProbabilityTheory.exists_nontrivial_isStationaryProcess_and_not_isErgodicProcess`, `ProbabilityTheory.exists_nontrivial_not_isStationaryProcess`: separation witnesses.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Birkhoff 1931](https://doi.org/10.1073/pnas.17.2.656), *Proof of the Ergodic Theorem*; [Maruyama 1949](https://doi.org/10.2206/kyushumfs.4.45), *The harmonic analysis of stationary stochastic processes*


### Dynamical Subadditive Cocycles and Asymptotic Time Constants

`PaperLib.Probability.Ergodic.SubadditiveCocycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/SubadditiveCocycle.lean) · 50 public theorems · 5 definitions · 695 lines

Flags: 1 formalization caveat

This module develops the foundational theory of integrable dynamical subadditive cocycles over self-maps of measure spaces and their asymptotic time constants, preparing the algebraic normalization, Fekete expectation asymptotics, and forward-orbit realization machinery underlying Kingman's subadditive ergodic theorem:

- Definition of integrable subadditive cocycles (`MeasureTheory.IsSubadditiveCocycle`) for horizons $n \ge 1$ and the asymptotic time constant (`MeasureTheory.subadditiveConstant`), guarded on bounded-below normalized expectations.
- Quasi-measure-preserving almost-everywhere congruence (`MeasureTheory.IsSubadditiveCocycle.congr_ae`), additive and negated Birkhoff sum cocycles (`MeasureTheory.MeasurePreserving.isSubadditiveCocycle_birkhoffSum`, `MeasureTheory.MeasurePreserving.isSubadditiveCocycle_neg_birkhoffSum`), closure under addition, nonnegative scalar multiplication, nonnegative linear combinations, pointwise maxima, and $k$-step orbit sampling (`MeasureTheory.IsSubadditiveCocycle.iterate`), together with nonpositive additive normalization (`MeasureTheory.nonposSubadditiveNormalization`).
- Expectation subadditivity and Fekete convergence of normalized expectations (`MeasureTheory.IsSubadditiveCocycle.subadditive_expectationSeq`, `MeasureTheory.bddBelow_integral_div_Ici_iff`, `MeasureTheory.IsSubadditiveCocycle.tendsto_integral_div_subadditiveConstant`, `MeasureTheory.IsSubadditiveCocycle.subadditiveConstant_iterate`).
- Forward-invariant full-measure realization of the cocycle inequality along all forward orbits (`MeasureTheory.IsSubadditiveCocycle.exists_forwardInvariant_ae_orbit_subadditive`) and $k$-block Birkhoff domination (`MeasureTheory.IsSubadditiveCocycle.apply_mul_ae_le_birkhoffSum`).
- Concrete strict subadditivity witness and nontrivial positive and negative cocycle witnesses on `(Bool, uniformBoolMeasure)` (`MeasureTheory.strictSubadditiveWitnessCocycle`, `MeasureTheory.subadditiveConstant_strictSubadditiveWitnessCocycle_lt_integral_one`, `MeasureTheory.exists_nontrivial_isSubadditiveCocycle`, `MeasureTheory.exists_nontrivial_not_isSubadditiveCocycle`).

**Main declarations**

- `MeasureTheory.IsSubadditiveCocycle`: integrable $\mu$-a.e. subadditive cocycle over $T$ for horizons $n \ge 1$.
- `MeasureTheory.subadditiveConstant`: asymptotic time constant $\inf_{n \ge 1} \frac{1}{n} \int F_n \, d\mu$.
- `MeasureTheory.nonposSubadditiveNormalization`: nonpositive normalized cocycle $F_n(\omega) - S_n F_1(\omega)$.
- `MeasureTheory.IsSubadditiveCocycle.tendsto_integral_div_subadditiveConstant`: Fekete convergence $\lim_{n \to \infty} \frac{1}{n} \int F_n \, d\mu = \gamma(F, \mu)$.
- `MeasureTheory.IsSubadditiveCocycle.exists_forwardInvariant_ae_orbit_subadditive`: existence of a forward-invariant full-measure set realizing the subadditive inequality along all forward orbits.
- `MeasureTheory.IsSubadditiveCocycle.apply_mul_ae_le_birkhoffSum`: block Birkhoff domination $F_{mk} \le S_m^{(T^k)} F_k$ $\mu$-almost everywhere.
- `MeasureTheory.strictSubadditiveWitnessCocycle`: nonnegative subadditive cocycle over the ergodic flip on `Bool` with $\gamma(F, \nu_{\mathrm{unif}}) = 0 < \frac{1}{2} = \int F_1 \, d\nu_{\mathrm{unif}}$.

**Sources**: [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Kingman 1968](https://doi.org/10.1111/j.2517-6161.1968.tb00749.x), *The Ergodic Theory of Subadditive Stochastic Processes*; [Liggett 1985](https://doi.org/10.1214/aop/1176992811), *An Improved Subadditive Ergodic Theorem*


### Sublinear Tracking, Monotone Ergodic Divergence, Filtered Singularity, and Group Random Walks

`PaperLib.Probability.Ergodic.SublinearTracking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/SublinearTracking.lean) · 76 public theorems · 10 definitions · 1,301 lines

Flags: 1 formalization caveat

Four reusable ergodic-theoretic tools built directly on `Mathlib`, `TauCeti`, and `PaperLib`:

- **Tiozzo's sublinear tracking lemma**: on any finite measure-preserving system $(\Omega, \mu, T)$, if $f : \Omega \to \mathbb{R}$ is $\mu$-a.e. measurable and $f \circ T - f \in L^1(\mu)$, then $\mu[f \circ T - f \mid \mathcal{I}_T] = 0$ $\mu$-a.e., $\int (f \circ T - f)\,d\mu = 0$ (even when $f \notin L^1(\mu)$), and $f(T^n \omega)/n \to 0$ $\mu$-a.e. (no sign assumption on $f$), with $L^1$-dominated, bounded-step, and ergodic corollaries plus an infinite-measure sharpness counterexample on $(\mathbb{Z}, \mathrm{count})$.
- **Monotone truncation ergodic divergence**: discrete-time (`Ergodic`) and continuous-time semiflow (`IsErgodicSemiflow`) divergence of Birkhoff time averages to $+\infty$ when an observable dominates integrable observables whose integrals diverge to $+\infty$, with infinite-Lebesgue- integral corollaries and a St. Petersburg witness on the fair coin-flip Bernoulli shift.
- **Mutual singularity via filtered asymptotic limits**: `MeasureTheory.atTopOn` restricting `Filter.atTop` to visits of $r : \mathbb{R} \to X$ to $S \subseteq X$, and measurability-free mutual singularity criteria via `Measure.mutuallySingular_iff_disjoint_ae` with positive and `NeBot`-sharpness witnesses.
- **Multiplicative group random walks, Kingman drift, and stationary pushforwards**: `Group.mulRandomWalk`, unconditional Kingman drift convergence (a.e. and $L^1$) for subadditive nonnegative lengths, `GroupSeminorm`, `GroupNorm`, and `Group.Generators.wordLength` over the ergodic Bernoulli shift, plus the stationary pushforward integral identity for shift-equivariant measurable maps and positive/negative witnesses.

**Main declarations**

- `MeasureTheory.MeasurePreserving.condExp_sub_comp_ae_eq_zero`, `MeasureTheory.MeasurePreserving.integral_sub_eq_zero_of_integrable_sub`, `MeasureTheory.MeasurePreserving.ae_tendsto_iterate_div_zero_of_integrable_sub`, `Ergodic.ae_tendsto_iterate_div_zero_of_integrable_sub`, `MeasureTheory.MeasurePreserving.ae_tendsto_iterate_div_zero_of_abs_sub_le`, `MeasureTheory.MeasurePreserving.ae_tendsto_iterate_div_zero_of_abs_sub_le_const`.
- `Ergodic.ae_tendsto_birkhoffAverage_atTop_of_tendsto_integral`, `Ergodic.ae_tendsto_birkhoffAverage_atTop_of_lintegral_eq_top`, `MeasureTheory.IsErgodicSemiflow.ae_tendsto_flowBirkhoffAverage_atTop_of_tendsto_integral`, `MeasureTheory.IsErgodicSemiflow.ae_tendsto_flowBirkhoffAverage_atTop_of_lintegral_eq_top`.
- `MeasureTheory.atTopOn`, `MeasureTheory.Measure.mutuallySingular_of_ae_tendsto_disjoint`, `MeasureTheory.Measure.mutuallySingular_of_ae_tendsto_atTop_and_exists_nhds`, `MeasureTheory.Measure.mutuallySingular_of_ae_tendsto_atTop_and_exists_nhds_mono`, `MeasureTheory.Measure.mutuallySingular_of_ae_tendsto_atTop_and_nhds`, `MeasureTheory.Measure.mutuallySingular_of_ae_tendsto_atTop_and_atTopOn`, `MeasureTheory.Measure.mutuallySingular_of_ae_tendsto_nhds_ne`.
- `Group.mulRandomWalk`, `MeasureTheory.isSubadditiveCocycle_mulRandomWalk`, `MeasureTheory.ae_tendsto_len_mulRandomWalk_div`, `MeasureTheory.tendsto_integral_abs_len_mulRandomWalk_div`, `MeasureTheory.ae_tendsto_groupSeminorm_mulRandomWalk_div`, `MeasureTheory.ae_tendsto_groupNorm_mulRandomWalk_div`, `MeasureTheory.ae_tendsto_wordLength_mulRandomWalk_div`, `MeasureTheory.map_infinitePi_head_shift_eq_prod`, `MeasureTheory.lintegral_map_preimage_smul_eq_of_equivariant_ae`, `MeasureTheory.lintegral_map_preimage_smul_eq_of_equivariant`.

**Sources**: [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Kingman 1968](https://doi.org/10.1111/j.2517-6161.1968.tb00749.x), *The Ergodic Theory of Subadditive Stochastic Processes*; [Furstenberg & Kesten 1960](https://doi.org/10.1214/aoms/1177705909), *Products of Random Matrices*; [Birkhoff 1931](https://doi.org/10.1073/pnas.17.2.656), *Proof of the Ergodic Theorem*


### Two-Sided Stationary and Ergodic Processes, Bilateral Completion, and Banach Ergodic Laws

`PaperLib.Probability.Ergodic.TwoSidedProcess` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/TwoSidedProcess.lean) · 72 public theorems · 10 definitions · 993 lines

This module develops discrete-time two-sided ($\mathbb{Z}$-indexed) strictly stationary and ergodic stochastic processes via the canonical invertible shift on $E^{\mathbb{Z}}$, proves two-sided Bernoulli-shift ergodicity and Rokhlin bilateral completion on standard Borel spaces, and derives Banach-valued Bochner--Birkhoff Cesàro laws for ergodic processes together with negative-drift upper bounds for extended subadditive cocycles.

**Main declarations**

- `ProbabilityTheory.twoSidedShift`, `ProbabilityTheory.twoSidedPathLaw`, `ProbabilityTheory.twoSidedProcessShift`, `ProbabilityTheory.twoSidedSlidingFactor`: invertible shift on `ℤ → α`, path pushforward law, integer trajectory shift, and sliding-block factor.
- `ProbabilityTheory.IsTwoSidedStationaryProcess`, `ProbabilityTheory.IsTwoSidedErgodicProcess`: strict stationarity and ergodicity of `Z : ℤ → Ω → α` under `μ`, with integer translation, time-reversal (`reflect_sub`, `reflect`), and one-sided restrictions (`toOneSided`).
- `MeasureTheory.Measure.ergodic_twoSidedShift_infinitePi_const`, `ProbabilityTheory.isTwoSidedErgodicProcess_of_iIndepFun_identDistrib`: ergodicity of the two-sided Bernoulli shift and mutually independent identically distributed $\mathbb{Z}$-processes.
- `ProbabilityTheory.IsStationaryProcess.exists_isTwoSidedStationaryProcess_extension`, `ProbabilityTheory.IsErgodicProcess.exists_isTwoSidedErgodicProcess_extension`: Doob--Kolmogorov / Rokhlin bilateral natural completion on standard Borel state spaces.
- `ProbabilityTheory.IsErgodicProcess.ae_tendsto_bochner_cesaro_integral`, `ProbabilityTheory.IsErgodicProcess.ae_tendsto_bochner_cesaro_id`, `ProbabilityTheory.IsErgodicProcess.ae_tendsto_bochner_cesaro_Icc`, `ProbabilityTheory.IsTwoSidedErgodicProcess.ae_tendsto_bochner_cesaro_Icc`: Banach-valued strong law of large numbers for one-sided and two-sided ergodic processes.
- `Ergodic.exists_neg_bound_extendedSubadditiveLimit`, `Ergodic.exists_neg_bound_extendedSubadditiveLimit_of_integral_lt_zero`: negative-drift strict negativity upper bound for `MeasureTheory.extendedSubadditiveLimit`.
- `ProbabilityTheory.isTwoSidedErgodicProcess_coinFlip`, `ProbabilityTheory.isTwoSidedStationaryProcess_constBool`, `ProbabilityTheory.not_isTwoSidedErgodicProcess_constBool`, `ProbabilityTheory.exists_nontrivial_isTwoSidedErgodicProcess`: concrete witnesses on `Bool`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Birkhoff 1931](https://doi.org/10.1073/pnas.17.2.656), *Proof of the Ergodic Theorem*; [Alaoglu & Birkhoff 1940](https://doi.org/10.2307/1969004), *General Ergodic Theorems*


### Weak Dependence, Rosenblatt Strong Mixing, and Lipschitz Indicator Smoothing

`PaperLib.Probability.Ergodic.WeakDependence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Ergodic/WeakDependence.lean) · 75 public theorems · 22 definitions · 1,481 lines

Flags: 1 formalization caveat

Reusable Layer 3 theory for Doukhan–Louhichi weak dependence ($\alpha, \theta, \eta, \kappa, \lambda$), Rosenblatt strong ($\alpha$-)mixing, $m$-dependence, marginal CDF concentration, and Lipschitz smoothing of lower-threshold block-maximum indicators.

**Main declarations**

- `l1Dist`, `IsBoundedMeasurableUnit`, `HasL1Lipschitz`, `l1LipConst`, `hasL1Lipschitz_iff_l1LipConst_le`: $\ell^1$-geometry and Lipschitz constants on `Fin s → ℝ`.
- `IsSeparatedIndexPair`, `pastSigmaAt`, `futureSigmaAt`, `rosenblattAlphaCoeff`, `IsAlphaMixing`, `IsAlphaMDependent`, `isAlphaMDependent_iff_forall_indep`, `isAlphaMDependent_zero_of_iIndepFun`: past/future $\sigma$-algebras, Rosenblatt strong mixing, and $m$-dependence.
- `HasAlphaMixingBound`, `HasThetaDepBound`, `HasEtaDepBound`, `HasKappaDepBound`, `HasLambdaDepBound`, `IsThetaWeaklyDependent`, `IsEtaWeaklyDependent`, `IsKappaWeaklyDependent`, `IsLambdaWeaklyDependent`: Doukhan–Louhichi weak dependence.
- `abs_covariance_le_four_mul_rosenblattAlphaCoeff`, `hasAlphaMixingBound_rosenblattAlphaCoeff`, `rosenblattAlphaCoeff_le_of_hasAlphaMixingBound`, `isAlphaMixing_iff_exists_hasAlphaMixingBound`: Davydov–Rio covariance inequality and equivalence with Rosenblatt $\alpha$-mixing.
- `HasCdfConcentration`, `HasCdfConcentration.continuous`, `HasCdfConcentration.le_one`, `hasCdfConcentration_of_bounded_density`: CDF concentration assumption and sharpness `b ≤ 1`.
- `smoothThresholdFun`, `smoothBlockMaxFun`, `hasL1Lipschitz_smoothBlockMaxFun`, `integral_abs_smoothBlockMaxFun_sub_indicator_le`, `HasThetaDepBound.abs_covariance_indicator_le`, `HasEtaDepBound.abs_covariance_indicator_le`, `HasKappaDepBound.abs_covariance_indicator_le`, `HasLambdaDepBound.abs_covariance_indicator_le`: Lipschitz indicator smoothing and smoothed covariance transfer bounds (plus `_opt` variants).
- `isAlphaMDependent_zero_realCoinFlip`, `isAlphaMixing_realCoinFlip`, `not_isAlphaMixing_constRealBool`, `exists_nontrivial_isAlphaMixing`, `exists_nontrivial_not_isAlphaMixing`: positive and negative separation witnesses.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Doukhan & Louhichi 1999](https://doi.org/10.1016/s0304-4149(99)00055-1), *A new weak dependence condition and applications to moment inequalities*; [Rosenblatt 1956](https://doi.org/10.1073/pnas.42.1.43), *A Central Limit Theorem and a Strong Mixing Condition*; [Bradley 2005](https://doi.org/10.1214/154957805100000104), *Basic Properties of Strong Mixing Conditions. A Survey and Some Open Questions*


