# Birkhoff

Area `PaperLib.Dynamics.Birkhoff` of DeepMind's PaperLib: 9 modules, 350 public theorems, 40 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BochnerErgodic` | 25 | Banach-Valued Bochner–Birkhoff Ergodic Theorems |
| `Center` | 69 | Transfinite Nonwandering Hierarchy and Birkhoff's Center Theorem |
| `FlowErgodic/Basic` | 35 | Continuous-Time Birkhoff Orbital Integrals, Semiflow Invariants, and Fubini Bounds |
| `FlowErgodic/Disintegration` | 23 | Ergodic Disintegration for Continuous-Time Flows and Semiflows |
| `FlowErgodic/ErgodicTheorem` | 19 | Continuous-Time Bochner–Birkhoff Flow Ergodic Theorems and Circle Witnesses |
| `OrderedOrbit` | 75 | Birkhoff Ordered Orbits, Sturmian Discrepancy, and Rotation Numbers |
| `RatioErgodic/Basic` | 29 | Birkhoff Divergence Locus, Ratio Sequence, and Halmos's Conservative Divergence Theorem |
| `RatioErgodic/HopfTheorem` | 21 | Hopf's Ratio Ergodic Theorem, Conservative Ergodic Collapse, and Infinite-Measure Witnesses |
| `WeightedAverage` | 54 | Exponentially Weighted Birkhoff Averages and Super-Polynomial Convergence |

### Banach-Valued Bochner–Birkhoff Ergodic Theorems

`PaperLib.Dynamics.Birkhoff.BochnerErgodic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Birkhoff/BochnerErgodic.lean) · 25 public theorems · 2 definitions · 731 lines

This module extends Birkhoff's pointwise and mean ergodic theorems from scalar observables to Bochner-integrable observables $f : \Omega \to E$ valued in an arbitrary real Banach space $E$:

- Pointwise norm domination of Banach-valued Birkhoff sums and time averages by scalar Birkhoff sums and time averages of the pointwise norm observable $y \mapsto \|f(y)\|$ (`MeasureTheory.norm_birkhoffSum_le_birkhoffSum_norm`, `MeasureTheory.norm_birkhoffAverage_le_birkhoffAverage_norm`), together with the weak-type $(1, 1)$ maximal inequality on finite measure spaces (`MeasureTheory.MeasurePreserving.mul_measureReal_norm_birkhoffAverage_gt_le_integral_norm`).
- The **Bochner–Birkhoff Pointwise Ergodic Theorem** on finite measure spaces (`MeasureTheory.MeasurePreserving.ae_tendsto_bochner_birkhoffAverage_condExp`), proving $\mu$-almost-everywhere convergence of $A_n^T f(x)$ to the Bochner conditional expectation $\mu[f \mid \mathcal{I}_T](x)$ given `MeasurableSpace.invariants T`.
- **Bochner $L^p$ Mean Ergodic Convergence** for $1 \le p < \infty$ (`MeasureTheory.MeasurePreserving.tendsto_eLpNorm_bochner_birkhoffAverage_sub_condExp`) and its $L^1$ norm-integral specialization (`MeasureTheory.MeasurePreserving.tendsto_integral_norm_birkhoffAverage_sub_condExp`), together with ergodic conditional-expectation collapse to the space average (`Ergodic.condExp_invariants_bochner_ae_eq_average`, `Ergodic.ae_tendsto_bochner_birkhoffAverage_average`, `Ergodic.tendsto_integral_norm_birkhoffAverage_sub_average`) and probability-space specializations (`Ergodic.ae_tendsto_bochner_birkhoffAverage_integral`, `Ergodic.tendsto_integral_norm_birkhoffAverage_sub_integral`).
- Concrete two-dimensional Euclidean witnesses on $\Omega = \mathrm{Fin}\,2$ equipped with the uniform probability measure `MeasureTheory.uniformFinTwoMeasure` and basis observable `MeasureTheory.bochnerFinTwoObs`, contrasting ergodic convergence to $(1/2, 1/2)$ under the swap $x \mapsto 1 - x$ against non-ergodic stationary persistence under $\mathrm{id}$.

**Main declarations**

- `MeasureTheory.norm_birkhoffSum_le_birkhoffSum_norm`: pointwise norm domination $\|S_n^T f(x)\| \le S_n^T \|f\|(x)$.
- `MeasureTheory.norm_birkhoffAverage_le_birkhoffAverage_norm`: pointwise norm domination $\|A_n^T f(x)\| \le A_n^T \|f\|(x)$.
- `MeasureTheory.MeasurePreserving.mul_measureReal_norm_birkhoffAverage_gt_le_integral_norm`: Banach-space weak-type $(1, 1)$ maximal inequality for Birkhoff time averages.
- `MeasureTheory.MeasurePreserving.ae_tendsto_bochner_birkhoffAverage_condExp`: Bochner–Birkhoff pointwise ergodic theorem on finite measure spaces.
- `MeasureTheory.MeasurePreserving.tendsto_eLpNorm_bochner_birkhoffAverage_sub_condExp`: Bochner $L^p$ mean ergodic convergence ($1 \le p < \infty$).
- `MeasureTheory.MeasurePreserving.tendsto_integral_norm_birkhoffAverage_sub_condExp`: Bochner $L^1$ norm-integral mean ergodic convergence.
- `Ergodic.condExp_invariants_bochner_ae_eq_average`: $\mu$-a.e. identification of $\mu[f \mid \mathcal{I}_T]$ with the constant space average $\fint_\Omega f\,\mathrm{d}\mu$ under ergodicity.
- `Ergodic.ae_tendsto_bochner_birkhoffAverage_average`, `Ergodic.tendsto_integral_norm_birkhoffAverage_sub_average`, `Ergodic.ae_tendsto_bochner_birkhoffAverage_integral`, `Ergodic.tendsto_integral_norm_birkhoffAverage_sub_integral`: pointwise and $L^1$ ergodic specializations on finite measure spaces and probability spaces.
- `MeasureTheory.uniformFinTwoMeasure`, `MeasureTheory.bochnerFinTwoObs`, `MeasureTheory.ergodic_swap_uniformFinTwoMeasure`, `MeasureTheory.integral_bochnerFinTwoObs_uniformFinTwoMeasure`, `MeasureTheory.tendsto_birkhoffAverage_swap_bochnerFinTwoObs`, `MeasureTheory.not_ergodic_id_uniformFinTwoMeasure`, `MeasureTheory.birkhoffAverage_id_bochnerFinTwoObs`, `MeasureTheory.tendsto_birkhoffAverage_id_bochnerFinTwoObs`: two-dimensional Euclidean ergodic and non-ergodic witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves weak-type (1, 1) maximal inequalities and the Banach-valued Bochner–Birkhoff pointwise and L¹ mean ergodic theorems. (25 declarations; Birkhoff 1931; Yosida 1938; Yosida & Kakutani 1941; Kakutani 1941)

**Sources**: [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Diestel & Uhl 1977](https://doi.org/10.1090/surv/015), *Vector Measures*; [Mikusiński 1978](https://doi.org/10.1007/978-3-0348-5567-9), *The Bochner Integral*; [Birkhoff 1931](https://doi.org/10.1073/pnas.17.2.656), *Proof of the Ergodic Theorem*; [Yosida 1938](https://doi.org/10.3792/pia/1195579607), *Mean ergodic theorem in Banach spaces*; [Yosida & Kakutani 1941](https://doi.org/10.2307/1968993), *Operator-Theoretical Treatment of Markoff's Process and Mean Ergodic Theorem*; [Kakutani 1941](https://doi.org/10.2307/1968915), *Concrete Representation of Abstract (L)-Spaces and the Mean Ergodic Theorem*


### Transfinite Nonwandering Hierarchy and Birkhoff's Center Theorem

`PaperLib.Dynamics.Birkhoff.Center` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Birkhoff/Center.lean) · 69 public theorems · 7 definitions · 932 lines

This module develops George D. Birkhoff's transfinite nonwandering hierarchy, regional Baire recurrence, countable ordinal stabilization, and Birkhoff's center theorem for self-maps $f : X \to X$ on topological spaces, together with compact metric and finite Alexandrov upper-set depth separation witnesses.

**Main declarations**

- `Dynamics.restrictedNonwanderingSet`, `Dynamics.transfiniteNonwanderingSet`, `Dynamics.transfiniteNonwanderingCore`, `Dynamics.birkhoffCenter`: restricted nonwandering set, transfinite nonwandering hierarchy, transfinite core, and Birkhoff center.
- `IsClosed.restrictedNonwanderingSet`, `Dynamics.antitone_transfiniteNonwanderingSet`, `Dynamics.isClosed_transfiniteNonwanderingSet`, `Dynamics.mapsTo_transfiniteNonwanderingSet`, `Dynamics.birkhoffCenter_subset_transfiniteNonwanderingCore`: closedness, antitonicity, forward invariance, and containment of Birkhoff's center.
- `Dynamics.recurrentSet_mem_residual`, `Dynamics.nonwanderingSet_eq_univ_iff_birkhoffCenter_eq_univ`: Baire residual recurrence.
- `Dynamics.exists_countable_stabilization_transfiniteNonwanderingSet`, `Dynamics.transfiniteNonwanderingCore_eq_birkhoffCenter_of_isClosed_baire`, `Dynamics.transfiniteNonwanderingCore_eq_birkhoffCenter_of_polishSpace`, `Dynamics.transfiniteNonwanderingCore_eq_birkhoffCenter_of_compactSpace`: countable stabilization and Birkhoff's center theorem.
- `Dynamics.dyadicCompactSet`, `Dynamics.dyadicHalvingMap`, `Dynamics.upperFinPred`, `Dynamics.transfiniteNonwanderingSet_upperFinPred`: separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves countable ordinal stabilization on second-countable spaces, Birkhoff's center theorem, regional Baire recurrence, and ordinal depth separation. (69 declarations; Birkhoff 1927; Birkhoff 1922)

**Sources**: [Birkhoff 1927](https://doi.org/10.1090/coll/009), *Dynamical Systems*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Brin & Stuck 2002](https://doi.org/10.1017/cbo9780511755316), *Introduction to Dynamical Systems*; [Birkhoff 1922](https://doi.org/10.1007/bf02401754), *Surface transformations and their dynamical applications*


### Continuous-Time Birkhoff Orbital Integrals, Semiflow Invariants, and Fubini Bounds

`PaperLib.Dynamics.Birkhoff.FlowErgodic.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Birkhoff/FlowErgodic/Basic.lean) · 35 public theorems · 4 definitions · 639 lines

This module develops the foundational layer of continuous-time Birkhoff ergodic theory: orbital integrals, continuous-time Birkhoff time averages, semiflow-invariant $\sigma$-algebras, semiflow ergodicity, deterministic cocycle additivity and unit-block discretization formulas, Fubini integrability and $L^1$ contractions, and almost-everywhere sublinear decay of the fractional unit-block remainder (`MeasureTheory.flowOrbitalIntegral`, `MeasureTheory.flowBirkhoffAverage`, `MeasureTheory.semiflowInvariants`, `MeasureTheory.IsErgodicSemiflow`, `MeasureTheory.flowOrbitalIntegral_add_horizon`, `MeasureTheory.flowOrbitalIntegral_eq_birkhoffSum_add_rem`, `MeasureTheory.integrable_flowOrbitalIntegral_one`, `MeasureTheory.setIntegral_flowOrbitalIntegral_one_eq`, and `MeasureTheory.ae_tendsto_inv_mul_norm_rem_semiflow`).

**Main declarations**

- `MeasureTheory.flowOrbitalIntegral`, `MeasureTheory.flowBirkhoffAverage`: continuous-time Birkhoff orbital integral $\int_0^T f(\phi_t(x))\,\mathrm{d}t$ and average $T^{-1} I_T^\phi f(x)$.
- `MeasureTheory.semiflowInvariants`, `MeasureTheory.IsErgodicSemiflow`: semiflow-invariant $\sigma$-algebra $\bigcap_{t \ge 0} \mathcal{I}_{\phi_t}$ and semiflow ergodicity.
- `MeasureTheory.flowOrbitalIntegral_add_horizon`, `MeasureTheory.flowOrbitalIntegral_comm_sub`, `MeasureTheory.flowOrbitalIntegral_eq_birkhoffSum_add_rem`: deterministic cocycle additivity, commutator identity, and unit-block discretization.
- `MeasureTheory.ae_locallyIntegrableOn_semiflow`, `MeasureTheory.integrable_flowOrbitalIntegral_of_nonneg`, `MeasureTheory.integrable_flowOrbitalIntegral_one`, `MeasureTheory.integral_norm_flowOrbitalIntegral_le_of_nonneg`, `MeasureTheory.setIntegral_flowOrbitalIntegral_one_eq`, `MeasureTheory.norm_rem_le_flowNormIntegral_one_iterate`, `MeasureTheory.ae_tendsto_inv_mul_norm_rem_semiflow`: Fubini integrability, $L^1$ contraction, invariant-set integral preservation, and remainder decay.

**Literature-linked results**

- *theorem, close match* — Proves cocycle additivity, unit-block discretization, Fubini L¹ contractions, and almost-everywhere sublinear decay of fractional remainders. (35 declarations; Birkhoff 1931; Wiener 1939; Krengel 1985)

**Sources**: [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Petersen 1983](https://doi.org/10.1017/cbo9780511608728), *Ergodic Theory*; [Birkhoff 1931](https://doi.org/10.1073/pnas.17.2.656), *Proof of the Ergodic Theorem*; [Wiener 1939](https://doi.org/10.1215/s0012-7094-39-00501-6), *The ergodic theorem*


### Ergodic Disintegration for Continuous-Time Flows and Semiflows

`PaperLib.Dynamics.Birkhoff.FlowErgodic.Disintegration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Birkhoff/FlowErgodic/Disintegration.lean) · 23 public theorems · 4 definitions · 1,407 lines

On a standard Borel space $(\Omega, \mathcal{B})$, regular conditional probability given the semiflow-invariant $\sigma$-algebra $\mathcal{I}_\phi = \bigcap_{t \ge 0} \mathcal{I}_{\phi_t}$ (`MeasureTheory.semiflowInvariants`) disintegrates any finite $\phi$-invariant measure $\mu$ into probability fibers almost every one of which is $\Phi$-invariant and $\Phi$-ergodic, and decomposes time-one Kolmogorov--Sinai partition entropy over those fibers:

1. **Flow ergodic component kernel and mixing measure**: `MeasureTheory.flowErgodicComponentKernel`, `MeasureTheory.flowErgodicComponentProbMeasure`, and `MeasureTheory.flowErgodicMixingMeasure` package regular conditional probability given `semiflowInvariants φ` as a Markov kernel on $(\Omega, \mathcal{B})$ and push $\mu$ forward to `ProbabilityMeasure Ω`, together with disintegration (`MeasureTheory.flowErgodicComponentKernel_comp_self`, `MeasureTheory.flowErgodicMixingMeasure_bind`) and conditional expectation representation (`MeasureTheory.condExp_semiflowInvariants_ae_eq_integral_flowErgodicComponentKernel`).
2. **Almost-everywhere flow invariance**: for a continuous flow $\Phi : \mathbb{R} \to \Omega \to \Omega$ preserving a finite measure $\mu$ on a standard Borel space with outer continuous approximations to closed sets, $\mu$-almost every fiber is preserved by $\Phi_t$ for all $t \in \mathbb{R}$ (`MeasureTheory.ae_measurePreserving_flowErgodicComponentKernel`).
3. **Generating set-algebra criterion and almost-everywhere semiflow ergodicity**: continuous-time Cesàro decorrelation criterion (`MeasurePreserving.isErgodicSemiflow_prob_iff_tendsto_cesaro_of_generateFrom_isSetAlgebra`), $\mu$-almost-everywhere and mixing-law-almost-everywhere semiflow ergodicity (`MeasureTheory.ae_isErgodicSemiflow_flowErgodicComponentKernel`, `MeasureTheory.ae_isErgodicSemiflow_flowErgodicMixingMeasure`), and fiberwise Birkhoff convergence (`MeasureTheory.ae_tendsto_flowBirkhoffAverage_integral_flowErgodicComponentKernel`).
4. **Jacobs ergodic disintegration for time-one partition entropy**: for any finite measurable partition $P$ and $\phi_1$-preserving probability measure $\mu$, $h_\mu(\phi_1, P) = \int_\Omega h_{\kappa_{\mu,\phi}(\omega)}(\phi_1, P)\,\mathrm{d}\mu(\omega)$ (`MeasureTheory.MeasurePreserving.dynamicalPartitionEntropy_eq_integral_flowErgodicComponent`, `MeasureTheory.MeasurePreserving.setIntegral_dynamicalPartitionEntropy_flowErgodicComponent`).

**Main declarations**

- `MeasureTheory.flowErgodicComponentKernel`, `MeasureTheory.flowErgodicComponentProbMeasure`, `MeasureTheory.flowErgodicMixingMeasure`: conditional component kernel, bundled fiber probability measure, and Giry mixing measure with respect to `semiflowInvariants`.
- `MeasureTheory.ae_measurePreserving_flowErgodicComponentKernel`: $\mu$-almost-everywhere simultaneous invariance of fibers under all flow times $t \in \mathbb{R}$.
- `MeasurePreserving.isErgodicSemiflow_prob_iff_tendsto_cesaro_of_generateFrom_isSetAlgebra`, `MeasureTheory.ae_tendsto_cesaro_flowErgodicComponentKernel_inter`, `MeasureTheory.ae_isErgodicSemiflow_flowErgodicComponentKernel`, `MeasureTheory.ae_isErgodicSemiflow_flowErgodicMixingMeasure`: continuous-time Cesàro ergodicity criterion, almost-everywhere semiflow ergodicity of fibers and mixing law.
- `MeasureTheory.MeasurePreserving.dynamicalPartitionEntropy_eq_integral_flowErgodicComponent`, `MeasureTheory.MeasurePreserving.setIntegral_dynamicalPartitionEntropy_flowErgodicComponent`: Jacobs disintegration of time-one dynamical partition entropy over flow ergodic components.

**Literature-linked results**

- *theorem, exact match* — Proves ergodic disintegration of finite semiflow-invariant measures into invariant ergodic probability fibers and time-one partition entropy decomposition. (23 declarations; Varadarajan 1963; Einsiedler & Ward 2010; Walters 1982)

**Sources**: [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Petersen 1983](https://doi.org/10.1017/cbo9780511608728), *Ergodic Theory*; [Varadarajan 1963](https://doi.org/10.1090/s0002-9947-1963-0159923-5), *Groups of Automorphisms of Borel Spaces*


### Continuous-Time Bochner–Birkhoff Flow Ergodic Theorems and Circle Witnesses

`PaperLib.Dynamics.Birkhoff.FlowErgodic.ErgodicTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Birkhoff/FlowErgodic/ErgodicTheorem.lean) · 19 public theorems · 2 definitions · 726 lines

This module proves the semiflow-invariant measurable modification lemma, the continuous-time Banach-valued Bochner–Birkhoff pointwise and $L^1$ mean ergodic theorems (both conditional-expectation and ergodic-semiflow forms on finite and probability measure spaces), and unit-speed circle translation flow witnesses separating semiflow ergodicity from time-one ergodicity (`MeasureTheory.exists_stronglyMeasurable_semiflowInvariants_eq_ae`, `MeasureTheory.ae_tendsto_flowBirkhoffAverage_condExp`, `MeasureTheory.tendsto_integral_norm_flowBirkhoffAverage_sub_condExp`, `MeasureTheory.IsErgodicSemiflow.ae_tendsto_flowBirkhoffAverage_average`, and `MeasureTheory.circleTranslationFlow`).

**Main declarations**

- `MeasureTheory.exists_stronglyMeasurable_semiflowInvariants_eq_ae`, `MeasureTheory.aestronglyMeasurable_semiflowInvariants_of_ae_eq`: semiflow-invariant measurable modification.
- `MeasureTheory.ae_tendsto_flowBirkhoffAverage_condExp`, `MeasureTheory.tendsto_integral_norm_flowBirkhoffAverage_sub_condExp`, `MeasureTheory.tendsto_eLpNorm_one_flowBirkhoffAverage_sub_condExp`, `MeasureTheory.IsErgodicSemiflow.condExp_ae_eq_average`, `MeasureTheory.IsErgodicSemiflow.ae_tendsto_flowBirkhoffAverage_average`, `MeasureTheory.IsErgodicSemiflow.tendsto_integral_norm_flowBirkhoffAverage_sub_average`, `MeasureTheory.IsErgodicSemiflow.ae_tendsto_flowBirkhoffAverage_integral`, `MeasureTheory.IsErgodicSemiflow.tendsto_integral_norm_flowBirkhoffAverage_sub_integral`: continuous-time Bochner–Birkhoff pointwise and $L^1$ mean ergodic theorems.
- `MeasureTheory.circleTranslationFlow`, `MeasureTheory.not_ergodic_circleTranslationFlow_one`, `MeasureTheory.isErgodicSemiflow_circleTranslationFlow`, `MeasureTheory.ae_tendsto_flowBirkhoffAverage_circleTranslationFlow`, `MeasureTheory.tendsto_integral_norm_flowBirkhoffAverage_circleTranslationFlow`, `MeasureTheory.not_isErgodicSemiflow_stationary_addCircle`: unit-circle ergodic flow and non-ergodic witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves the continuous-time Banach-valued Bochner–Birkhoff pointwise and L¹ mean ergodic theorems and circle-flow separation witnesses. (19 declarations; Birkhoff 1931; Wiener 1939; Krengel 1985)

**Sources**: [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Diestel & Uhl 1977](https://doi.org/10.1090/surv/015), *Vector Measures*; [Birkhoff 1931](https://doi.org/10.1073/pnas.17.2.656), *Proof of the Ergodic Theorem*; [Wiener 1939](https://doi.org/10.1215/s0012-7094-39-00501-6), *The ergodic theorem*


### Birkhoff Ordered Orbits, Sturmian Discrepancy, and Rotation Numbers

`PaperLib.Dynamics.Birkhoff.OrderedOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Birkhoff/OrderedOrbit.lean) · 75 public theorems · 7 definitions · 977 lines

Flags: 1 formalization caveat

In circle dynamics, annular twist maps, and Aubry–Mather theory, individual trajectories lifted to the universal cover $\mathbb{R}$ of $\mathbb{R}/\mathbb{Z}$ preserve the cyclic order of integer translates even when no global circle homeomorphism is specified. This module develops the order, discrepancy, and rotation-number theory of bi-infinite sequences $x : \mathbb{Z} \to \mathbb{R}$ satisfying Birkhoff's non-crossing condition:

- **Birkhoff and strictly Birkhoff orbits**: weak (`Dynamics.IsBirkhoffOrbit`), strict (`Dynamics.IsStrictlyBirkhoffOrbit`), and $(p, q)$-periodic (`Dynamics.IsPeriodicBirkhoffOrbit`) orbit predicates, the asymptotic rotation number (`Dynamics.birkhoffRotationNumber`), rigid linear orbits (`Dynamics.linearBirkhoffOrbit`), Sturmian mechanical orbits (`Dynamics.sturmianOrbit`), and the unit-step orbit (`Dynamics.stepBirkhoffOrbit`).
- **Symmetries, circle lifts, and Sturmian increments**: characterization of strictly Birkhoff orbits via two-sided invariance of $x(n_1) + m \le x(n_2)$, closure under additive constants, time shifts, time-space reversal, and integer linear shears, generation from monotone unit-periodic lifts and `CircleDeg1Lift` / `CircleDeg1Liftˣ`, and balanced Sturmian increments.
- **Uniform unit discrepancy and rotation numbers**: uniform $\le 1$ (and $< 1$ for strictly Birkhoff orbits) discrepancy of increments, Cauchy convergence and basepoint independence of $(x(n_0 + n) - x(n_0))/n \to \rho(x)$, uniform deviation $|x(n + k) - x(n) - k\rho(x)| \le 1$ (strict $< 1$ for strictly Birkhoff orbits), sharp integer-part bounds, and symmetry formulas.
- **Periodic orbits, `CircleDeg1Lift` bridge, and separation**: rational rotation number $p/q$ of $(p, q)$-periodic Birkhoff orbits, single-index periodicity propagation for strictly Birkhoff orbits, agreement $\rho(x) = \tau(F)$ along `CircleDeg1Lift` orbits, periodic-orbit existence for continuous `CircleDeg1Lift`s of rational translation number, and separation witnesses.

**Main declarations**

- `Dynamics.IsBirkhoffOrbit`, `Dynamics.IsStrictlyBirkhoffOrbit`, `Dynamics.IsPeriodicBirkhoffOrbit`, `Dynamics.birkhoffRotationNumber`.
- `Dynamics.linearBirkhoffOrbit`, `Dynamics.sturmianOrbit`, `Dynamics.stepBirkhoffOrbit`.
- `Dynamics.isStrictlyBirkhoffOrbit_iff_le_iff`, `Dynamics.isBirkhoffOrbit_of_circleDeg1Lift`, `Dynamics.isBirkhoffOrbit_of_monotone_periodic`, `Dynamics.isStrictlyBirkhoffOrbit_circleDeg1LiftUnits_zpow`, `Dynamics.isStrictlyBirkhoffOrbit_of_leftInverse_rightInverse`.
- `Dynamics.IsBirkhoffOrbit.abs_sub_sub_le_one`, `Dynamics.IsStrictlyBirkhoffOrbit.abs_sub_sub_lt_one`, `Dynamics.IsBirkhoffOrbit.tendsto_birkhoffRotationNumber`, `Dynamics.IsBirkhoffOrbit.tendsto_birkhoffRotationNumber_add`, `Dynamics.IsBirkhoffOrbit.abs_sub_sub_mul_birkhoffRotationNumber_le_one`.
- `Dynamics.IsPeriodicBirkhoffOrbit.birkhoffRotationNumber_eq`, `Dynamics.IsStrictlyBirkhoffOrbit.isPeriodicBirkhoffOrbit_of_eq`, `Dynamics.birkhoffRotationNumber_eq_translationNumber`, `Dynamics.exists_isPeriodicBirkhoffOrbit_of_translationNumber_eq_div`.

**Literature-linked results**

- *theorem, exact match* — Proves Sturmian discrepancy bounds, existence and uniformity of Birkhoff orbit rotation numbers, and separation from degree-one circle lifts. (75 declarations; Mather 1982; Aubry & Le Daeron 1983; Birkhoff 1922)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Birkhoff 1927](https://doi.org/10.1090/coll/009), *Dynamical Systems*; [Mather 1982](https://doi.org/10.1016/0040-9383(82)90023-4), *Existence of quasi-periodic orbits for twist homeomorphisms of the annulus*; [Aubry & Le Daeron 1983](https://doi.org/10.1016/0167-2789(83)90233-6), *The discrete Frenkel-Kontorova model and its extensions*; [Birkhoff 1922](https://doi.org/10.1007/bf02401754), *Surface transformations and their dynamical applications*


### Birkhoff Divergence Locus, Ratio Sequence, and Halmos's Conservative Divergence Theorem

`PaperLib.Dynamics.Birkhoff.RatioErgodic.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Birkhoff/RatioErgodic/Basic.lean) · 29 public theorems · 3 definitions · 528 lines

Flags: 1 formalization caveat

This module introduces the Birkhoff divergence locus $D_\infty(T, g)$, the Birkhoff ratio sequence $R_n^T(f, g)$, and the forward-orbit limsup locus, establishes their algebraic, order, shift-invariance, congruence, and measurability properties, and proves Halmos's conservative divergence theorem on arbitrary (not necessarily finite or $\sigma$-finite) measure spaces.

**Main declarations**

- `MeasureTheory.birkhoffDivergenceLocus`, `MeasureTheory.birkhoffRatio`, `MeasureTheory.orbitLimsupSet`: divergence locus, Birkhoff ratio sequence, and forward-orbit limsup locus.
- `MeasureTheory.preimage_birkhoffDivergenceLocus`, `MeasureTheory.ereal_limsup_birkhoffRatio_comp`, `MeasureTheory.ereal_liminf_birkhoffRatio_comp`, `MeasureTheory.tendsto_birkhoffRatio_congr_of_notMem_orbitLimsupSet`, `MeasureTheory.tendsto_birkhoffRatio_of_no_oscillation`: shift-invariance, congruence, and oscillation-free convergence criteria for Birkhoff ratios.
- `MeasureTheory.measurableSet_birkhoffDivergenceLocus`, `MeasureTheory.measurableSet_invariants_birkhoffDivergenceLocus`, `MeasureTheory.measurable_birkhoffRatio`, `MeasureTheory.exists_invariants_subset_birkhoffDivergenceLocus`: ambient and invariant $\sigma$-algebra measurability.
- `MeasureTheory.Conservative.measure_pos_diff_birkhoffDivergenceLocus_eq_zero`, `MeasureTheory.Conservative.measure_pos_diff_birkhoffDivergenceLocus_eq_zero_of_aemeasurable`, `MeasureTheory.Conservative.ae_mem_birkhoffDivergenceLocus_of_integral_pos`: Halmos's conservative divergence theorem and its ergodic consequences.

**Literature-linked results**

- *theorem, close match* — Proves shift-invariance, congruence, oscillation-free convergence, and measurability of Birkhoff ratio sequences and divergence loci. (21 declarations; Aaronson 1997; Hopf 1954; Krengel 1985)
- *theorem, exact match* — Proves Halmos's conservative divergence theorem for Birkhoff sums of nonnegative observables on arbitrary measure spaces. (8 declarations; Halmos 1956; Aaronson 1997; Krengel 1985)

**Sources**: [Aaronson 1997](https://doi.org/10.1090/surv/050), *An Introduction to Infinite Ergodic Theory*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Hopf 1954](https://doi.org/10.1512/iumj.1954.3.53002), *The General Temporally Discrete Markoff Process*; [Halmos 1956](https://openalex.org/W1593303415), *Lectures on ergodic theory*


### Hopf's Ratio Ergodic Theorem, Conservative Ergodic Collapse, and Infinite-Measure Witnesses

`PaperLib.Dynamics.Birkhoff.RatioErgodic.HopfTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Birkhoff/RatioErgodic/HopfTheorem.lean) · 21 public theorems · 1 definitions · 723 lines

Flags: 1 formalization caveat

This module proves Hopf's ratio ergodic theorem on arbitrary (not necessarily finite or $\sigma$-finite) measure spaces, defines the canonical invariant ratio limit `MeasureTheory.hopfRatioLimit`, deduces the ergodic collapse of Birkhoff ratios on conservative ergodic spaces, and provides infinite-measure dissipative versus conservative separation witnesses on $(\mathbb{Z}, \mathrm{count})$.

**Main declarations**

- `MeasureTheory.hopfRatioLimit`, `MeasureTheory.MeasurePreserving.exists_hopf_ratio_limit`, `MeasureTheory.MeasurePreserving.hopfRatioLimit_spec`: Hopf's ratio ergodic theorem and canonical invariant ratio limit on arbitrary measure spaces.
- `MeasureTheory.Conservative.ae_tendsto_birkhoffRatio`, `MeasureTheory.Conservative.ae_tendsto_birkhoffSum_div`: conservative ergodic ratio collapse.
- `MeasureTheory.birkhoffDivergenceLocus_int_add_one_singleton_zero`, `MeasureTheory.not_conservative_int_add_one_count`, `MeasureTheory.conservative_int_neg_count`, `MeasureTheory.birkhoffDivergenceLocus_int_neg_singleton_zero`, `MeasureTheory.birkhoffRatio_int_neg_singleton_zero`: infinite-measure separation witnesses on $(\mathbb{Z}, \mathrm{count})$.

**Literature-linked results**

- *theorem, exact match* — Proves Hopf's ratio ergodic theorem, conservative ergodic ratio collapse, and infinite-measure dissipative/conservative separation on (ℤ, count). (21 declarations; Hopf 1954; Zweimüller 2004; Aaronson 1997; Krengel 1985)

**Sources**: [Aaronson 1997](https://doi.org/10.1090/surv/050), *An Introduction to Infinite Ergodic Theory*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Hopf 1937](https://doi.org/10.1007/978-3-642-86630-2), *Ergodentheorie*; [Hopf 1954](https://doi.org/10.1512/iumj.1954.3.53002), *The General Temporally Discrete Markoff Process*; [Zweimüller 2004](https://doi.org/10.4064/cm101-2-11), *Hopf's ratio ergodic theorem by inducing*


### Exponentially Weighted Birkhoff Averages and Super-Polynomial Convergence

`PaperLib.Dynamics.Birkhoff.WeightedAverage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Birkhoff/WeightedAverage.lean) · 54 public theorems · 10 definitions · 963 lines

Smooth compactly supported exponential bump weights (`Dynamics.birkhoffBumpWeight`), normalized discrete bump weights (`Dynamics.birkhoffWeightSum`, `Dynamics.birkhoffNormWeight`), the exponentially weighted Birkhoff operator (`Dynamics.expWeightedBirkhoffAvg`), universal $O_M(B N^{-M})$ iterated-coboundary bounds on arbitrary real normed spaces, and Das–Sander–Yorke super-polynomial $O_M(N^{-M})$ convergence along Diophantine quasiperiodic rotations and smoothly conjugate circle maps, paired with rational breakdown at $\rho = 1/2$ vs. $\rho = \sqrt{2} - 1$.

**Main declarations**

- `Dynamics.birkhoffBumpWeight`, `Dynamics.support_birkhoffBumpWeight`, `Dynamics.hasCompactSupport_birkhoffBumpWeight`, `Dynamics.contDiff_birkhoffBumpWeight`, `Dynamics.exists_bound_iteratedDeriv_birkhoffBumpWeight`, `Dynamics.birkhoffWeightSum`, `Dynamics.birkhoffWeightSum_pos`, `Dynamics.exists_mul_le_birkhoffWeightSum`, `Dynamics.birkhoffNormWeight`, `Dynamics.sum_birkhoffNormWeight_eq_one`
- `Dynamics.expWeightedBirkhoffAvg`, `Function.Semiconj.expWeightedBirkhoffAvg_eq`, `Dynamics.koopmanDiff`, `Dynamics.birkhoffCoboundaryConst`, `Dynamics.norm_expWeightedBirkhoffAvg_sub_le_birkhoffCoboundaryConst`, `Dynamics.norm_expWeightedBirkhoffAvg_sub_le_of_iterated_koopmanDiff`
- `Dynamics.norm_expWeightedBirkhoffAvg_periodic_complex_sub_integral_le`, `Dynamics.norm_expWeightedBirkhoffAvg_periodic_real_sub_integral_le`, `Dynamics.norm_expWeightedBirkhoffAvg_periodic_prod_sub_integral_le`, `Dynamics.norm_expWeightedBirkhoffAvg_periodic_sub_integral_le`, `Dynamics.tendsto_expWeightedBirkhoffAvg_periodic`, `Dynamics.norm_expWeightedBirkhoffAvg_circleRotation_sub_integral_le`, `Dynamics.tendsto_expWeightedBirkhoffAvg_circleRotation`, `Dynamics.norm_expWeightedBirkhoffAvg_semiconj_circleRotation_sub_integral_le`, `Dynamics.tendsto_expWeightedBirkhoffAvg_semiconj_circleRotation`
- `Dynamics.integral_cos_four_pi_zero_one`, `Dynamics.expWeightedBirkhoffAvg_half_cos_four_pi`, `Dynamics.not_tendsto_expWeightedBirkhoffAvg_half_cos_four_pi`, `Dynamics.exists_bound_expWeightedBirkhoffAvg_sqrt_two_sub_one_cos_four_pi`

**Literature-linked results**

- *theorem, exact match* — Proves O_M(N⁻ᴹ) iterated-coboundary bounds, Das–Sander–Yorke super-polynomial convergence for Diophantine rotations, and rational breakdown at ρ = 1/2. (54 declarations; Das, Saiki, Sander & Yorke 2017; Das & Yorke 2018; Tong & Li 2024)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Das, Saiki, Sander & Yorke 2017](https://doi.org/10.1088/1361-6544/aa84c2), *Quantitative quasiperiodicity*; [Das & Yorke 2018](https://doi.org/10.1088/1361-6544/aa99a0), *Super convergence of ergodic averages for quasiperiodic orbits*; [Tong & Li 2024](https://doi.org/10.1016/j.matpur.2024.06.003), *Exponential convergence of the weighted Birkhoff average*


