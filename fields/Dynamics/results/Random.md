# Random

Area `PaperLib.Dynamics.Random` of DeepMind's PaperLib: 13 modules, 436 public theorems, 75 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `MetricCocycle/CocycleFurstenbergKesten` | 69 | Random Dynamical Cocycles, Random Compact Attractors, and Furstenberg–Kesten Exponents |
| `OseledetsLyapunovFilter/ExteriorSingularValues` | 7 | Exterior-Power Operator Norms and Horn–Weyl Singular-Value Inequalities |
| `OseledetsLyapunovFilter/OseledetsLyapunovFlag` | 24 | Oseledets Multiplicative Ergodic Theorem and Lyapunov Filtrations |
| `OseledetsLyapunovFilter/RaghunathanLyapunovFlag` | 1 | Raghunathan's Deterministic Multiplicative Ergodic Filtration |
| `OseledetsLyapunovFilter/SubadditiveKingmanErgodic` | 4 | Borel–Cantelli Subexponential Growth, Birkhoff, and Kingman Subadditive Ergodic Theorems |
| `PullbackAttractorSkewProd/CrauelPullbackAttractor` | 42 | Random Dynamical Skew Products, Tempered Universes, and Crauel–Flandoli Attractors |
| `PullbackAttractorSkewProd/SkewFiberEntropy` | 16 | Conditional Sub-σ-Algebra Entropy and Abramov–Rokhlin Skew-Product Fiber Entropy |
| `RandomAttractor/Basic` | 73 | Random Dynamical Systems, Castaing Selectors, and Random Pullback Attractors |
| `RandomAttractor/Criteria` | 7 | Strong Random Attractor Criteria on Polish Metric Spaces |
| `RandomAttractor/Defs` | 104 | Metric Dynamical Systems, Continuous RDS, and Strong Random Attractors |
| `RandomAttractor/OmegaLimit` | 28 | Random Pullback Omega-Limit Sets, Measurability, Invariance, and Attraction |
| `RandomAttractor/RandomSet` | 12 | Compact Random Sets, Vietoris–Effros Measurability, Tightness, and Essential Suprema |
| `RandomAttractor/TemperedLattice` | 49 | Tempered Attraction Universes and Asymptotically Null Cocycles in $\ell^2(\mathbb{Z})$ |

### Random Dynamical Cocycles, Random Compact Attractors, and Furstenberg–Kesten Exponents

`PaperLib.Dynamics.Random.MetricCocycle.CocycleFurstenbergKesten` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Random/MetricCocycle/CocycleFurstenbergKesten.lean) · 69 public theorems · 17 definitions · 1,381 lines

Flags: 1 formalization caveat

This module develops a unified foundation for discrete-time random dynamical systems over measurable driving systems and their asymptotic invariants, proved entirely under standard Lean axioms:

1. **Random dynamical cocycles** (`Dynamics.NonautonomousRandom.RandomDynamicalCocycle`): jointly measurable, fiberwise continuous cocycles `φ : ℕ → Ω → X → X` over a measurable map `θ : Ω → Ω`, together with their skew-product dynamics (`randomSkewProduct`), single-step generators (`RandomDynamicalCocycle.ofStep`), and linear continuous-equivalence cocycles (`RandomDynamicalCocycle.ofLinearEquivCocycle`) bridging `MeasureTheory.operatorCocycle`.
2. **Pullback random compact attractors** (`Dynamics.NonautonomousRandom.IsRandomCompactAttractor`): pullback `ω`-limit sets (`randomPullbackOmegaLimit`), pullback Hausdorff attraction, invariance, absorption, tempered random radii (`IsTempered`), the Crauel–Flandoli existence and uniqueness theorem (`existsUnique_randomCompactAttractor_of_absorbing`), nonemptiness, and measurability of fiberwise distance to the random attractor under a countable measurable dense selection.
3. **Kingman subadditive cocycle convergence** (`Dynamics.NonautonomousRandom.kingman_subadditive_cocycle_limit`): unified ergodic and measure-preserving limit theorems for subadditive cocycles, together with a metric Lipschitz-constant subadditive cocycle construction (`randomLipConst`).
4. **Furstenberg–Kesten top Lyapunov exponent** (`Dynamics.NonautonomousRandom.furstenbergKesten_topLyapunovExponent`): ergodic convergence of normalized logarithmic operator norms for linear cocycles, exponential orbit decay when the top Lyapunov exponent is strictly negative, and explicit positive and negative Lyapunov exponent witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`RandomDynamicalCocycle`, `RandomDynamicalCocycle.ext`, `RandomDynamicalCocycle.map_succ`, `RandomDynamicalCocycle.map_succ_right`, `RandomDynamicalCocycle.image_zero`, `RandomDynamicalCocycle.image_add`, `RandomDynamicalCocycle.image_succ`, `RandomDynamicalCocycle.measurable_map`, `RandomDynamicalCocycle.measurable_omega`, `randomSkewProduct`, `randomSkewProduct_def`, `randomSkewProduct_apply`, `randomSkewProduct_iterate`, `measurable_randomSkewProduct`, `RandomDynamicalCocycle.ofStep`, `RandomDynamicalCocycle.ofStep_one`, `RandomDynamicalCocycle.ofStep_succ`, `RandomDynamicalCocycle.ofLinearEquivCocycle`, `RandomDynamicalCocycle.ofLinearEquivCocycle_apply`, `boolNotMeasurableEquiv`, `boolNotMeasurableEquiv_apply`, `boolNotMeasurableEquiv_symm_apply`, `contractingAffineStep`, `contractingAffineStep_def`, `contractingAffineStep_apply`, `contractingAffineCocycle`, `exists_nontrivial_randomDynamicalCocycle`, `exists_non_cocycle_family`, `IsTempered`, `isTempered_def`, `isTempered_iff`, `isTempered_const`, `isTempered_of_bdd`, `IsTempered.add`, `IsTempered.const_mul`, `temperedUniverse`, `mem_temperedUniverse_iff`, `temperedUniverse_downward_closed`, `randomPullbackOmegaLimit`, `randomPullbackOmegaLimit_def` …

**Literature-linked results**

- *theorem, exact match* — Lipschitz constant observable randomLipConst and Furstenberg–Kesten top Lyapunov exponent convergence for random Lipschitz cocycles. (10 declarations; Furstenberg & Kesten 1960; Viana 2014; Arnold 1998)
- *theorem, exact match* — Kingman subadditive cocycle almost-everywhere convergence over measure-preserving base dynamics. (2 declarations; Kingman 1968; Kingman 1973; Krengel 1985)
- *theorem, exact match* — Tempered random radii, pullback absorption, and the Crauel–Flandoli existence and uniqueness theorem for random compact attractors. (32 declarations; Crauel & Flandoli 1994; Crauel, Debussche & Flandoli 1997; Arnold 1998)
- *theorem, exact match* — Discrete metric-space random dynamical cocycles, one-step generation, skew-product iteration, measurability, and non-triviality/non-cocycle witnesses. (25 declarations; Arnold 1998; Kifer 1986)

**Sources**: [Arnold 1998](https://doi.org/10.1007/978-3-662-12878-7), *Random Dynamical Systems*; [Viana 2014](https://doi.org/10.1017/cbo9781139976602), *Lectures on Lyapunov Exponents*; [Furstenberg & Kesten 1960](https://doi.org/10.1214/aoms/1177705909), *Products of Random Matrices*; [Kingman 1968](https://doi.org/10.1111/j.2517-6161.1968.tb00749.x), *The Ergodic Theory of Subadditive Stochastic Processes*; [Kingman 1973](https://doi.org/10.1214/aop/1176996798), *Subadditive Ergodic Theory*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Crauel & Flandoli 1994](https://doi.org/10.1007/bf01193705), *Attractors for random dynamical systems*; [Crauel, Debussche & Flandoli 1997](https://doi.org/10.1007/bf02219225), *Random attractors*; [Kifer 1986](https://doi.org/10.1007/978-1-4684-9175-3), *Ergodic Theory of Random Transformations*


### Exterior-Power Operator Norms and Horn–Weyl Singular-Value Inequalities

`PaperLib.Dynamics.Random.OseledetsLyapunovFilter.ExteriorSingularValues` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Random/OseledetsLyapunovFilter/ExteriorSingularValues.lean) · 7 public theorems · 0 definitions · 365 lines

This module establishes the exact operator norm formula for the `k`-th exterior power of a linear endomorphism on a finite-dimensional real inner product space, together with the Horn–Weyl multiplicative and log-subadditive inequalities for partial products of singular values and continuity of the exterior-power map.

**Main results**

- `Dynamics.LivsicOseledetsBSG.norm_exteriorPowerMap_eq_prod_singularValues`: operator norm of `⋀^k L` equals `∏ i < k, σ_i(L)`.
- `Dynamics.LivsicOseledetsBSG.exteriorPower_singularValue_submultiplicative` and `Dynamics.LivsicOseledetsBSG.exteriorPower_singularValue_subadditive`: Horn–Weyl submultiplicativity and log-subadditivity of partial products of singular values.
- `Dynamics.LivsicOseledetsBSG.abs_det_eq_prod_singularValues`, `Dynamics.LivsicOseledetsBSG.singularValue_bounds_of_equiv`, `Dynamics.LivsicOseledetsBSG.abs_log_singularValue_le_posLog`, and `Dynamics.LivsicOseledetsBSG.continuous_exteriorPowerMap_toCLM`.

**Literature-linked results**

- *theorem, exact match* — Operator norm of ∧^k A as the product of the top k singular values, Horn–Weyl submultiplicativity and log-subadditivity, determinant product identity, and continuity. (7 declarations; Horn & Johnson 1991; Raghunathan 1979; Viana 2014; Arnold 1998)

**Sources**: [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Viana 2014](https://doi.org/10.1017/cbo9781139976602), *Lectures on Lyapunov Exponents*; [Raghunathan 1979](https://doi.org/10.1007/bf02760464), *A proof of Oseledec's multiplicative ergodic theorem*; [Arnold 1998](https://doi.org/10.1007/978-3-662-12878-7), *Random Dynamical Systems*


### Oseledets Multiplicative Ergodic Theorem and Lyapunov Filtrations

`PaperLib.Dynamics.Random.OseledetsLyapunovFilter.OseledetsLyapunovFlag` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Random/OseledetsLyapunovFilter/OseledetsLyapunovFlag.lean) · 24 public theorems · 8 definitions · 1,400 lines

This module proves Raghunathan's one-sided Oseledets multiplicative ergodic theorem for invertible real linear cocycles on finite-dimensional real inner product spaces over a measure-preserving probability space, under standard Lean axioms, building on `ExteriorSingularValues`, `SubadditiveKingmanErgodic`, and `RaghunathanLyapunovFlag`.

**Main results**

- `Dynamics.LivsicOseledetsBSG.raghunathan_deterministic_lyapunovFlag`: deterministic Raghunathan Lyapunov filtration theorem packaged as an `OseledetsLyapunovFlag`.
- `Dynamics.LivsicOseledetsBSG.raghunathanOseledets_oneSidedLyapunovFlag`: existence of a `T`-equivariant strictly decreasing Lyapunov flag with exact directional Lyapunov limits almost everywhere.
- `Dynamics.LivsicOseledetsBSG.oseledets_detLogRate_eq_sumMultiplicity`: Liouville determinant growth-rate formula relating `n⁻¹ log |det A^{(n)}(ω)|` to the multiplicity-weighted sum of Lyapunov exponents and its global integral.
- `Dynamics.LivsicOseledetsBSG.raghunathanOseledets_ergodic_constantExponents`: almost-everywhere constancy of Lyapunov exponents and multiplicities for ergodic base transformations.

**Literature-linked results**

- *theorem, exact match* — Deterministic and one-sided stochastic Raghunathan–Oseledets multiplicative ergodic theorems, Liouville determinant log-rate identity, ergodic constancy of exponents, and diagonal witnesses. (7 declarations; Oseledets 1968; Raghunathan 1979; Ruelle 1979; Viana 2014)
- *theorem, exact match* — Invertible linear/operator cocycles, OseledetsLyapunovFlag structure, subspace antitonicity, multiplicities, and uniqueness of Lyapunov filtration data. (17 declarations; Oseledets 1968; Viana 2014; Arnold 1998)

**Sources**: [Arnold 1998](https://doi.org/10.1007/978-3-662-12878-7), *Random Dynamical Systems*; [Viana 2014](https://doi.org/10.1017/cbo9781139976602), *Lectures on Lyapunov Exponents*; [Oseledets 1968](https://openalex.org/W2346714215), *A multiplicative ergodic theorem. Lyapunov characteristic numbers for dynamical systems*; [Raghunathan 1979](https://doi.org/10.1007/bf02760464), *A proof of Oseledec's multiplicative ergodic theorem*; [Ruelle 1979](https://doi.org/10.1007/bf02684768), *Ergodic theory of differentiable dynamical systems*


### Raghunathan's Deterministic Multiplicative Ergodic Filtration

`PaperLib.Dynamics.Random.OseledetsLyapunovFilter.RaghunathanLyapunovFlag` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Random/OseledetsLyapunovFilter/RaghunathanLyapunovFlag.lean) · 1 public theorems · 0 definitions · 1,391 lines

This module proves Raghunathan's deterministic theorem constructing the Lyapunov filtration `⊤ = V₀ > V₁ > ⋯ > V_r = ⊥` and exact directional exponential growth rates for any sequence of invertible real operators `P n = B (n - 1) ∘ ⋯ ∘ B 0` with subexponential step growth and convergent normalized logarithmic singular values.

**Main results**

- `Dynamics.LivsicOseledetsBSG.raghunathan_deterministic_filtration`: existence of a strictly decreasing flag `V_sub` and strictly decreasing Lyapunov exponents `lamExp` with exact directional growth rates and singular-value multiplicities.

**Literature-linked results**

- *theorem, exact match* — Raghunathan's deterministic multiplicative ergodic filtration theorem constructing the strictly decreasing Lyapunov subspace flag from asymptotic singular-value growth rates. (1 declaration; Raghunathan 1979; Oseledets 1968; Viana 2014)

**Sources**: [Viana 2014](https://doi.org/10.1017/cbo9781139976602), *Lectures on Lyapunov Exponents*; [Arnold 1998](https://doi.org/10.1007/978-3-662-12878-7), *Random Dynamical Systems*; [Raghunathan 1979](https://doi.org/10.1007/bf02760464), *A proof of Oseledec's multiplicative ergodic theorem*; [Oseledets 1968](https://openalex.org/W2346714215), *A multiplicative ergodic theorem. Lyapunov characteristic numbers for dynamical systems*


### Borel–Cantelli Subexponential Growth, Birkhoff, and Kingman Subadditive Ergodic Theorems

`PaperLib.Dynamics.Random.OseledetsLyapunovFilter.SubadditiveKingmanErgodic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Random/OseledetsLyapunovFilter/SubadditiveKingmanErgodic.lean) · 4 public theorems · 0 definitions · 877 lines

This module provides self-contained proofs (under standard Lean axioms) of three foundational almost-everywhere ergodic limit theorems over any probability-measure-preserving system `(Ω, μ, T)` without assuming ergodicity:

- `Dynamics.LivsicOseledetsBSG.ae_tendsto_iterate_div_zero`: Borel–Cantelli subexponential growth `f (T^[n] ω) / n → 0` a.e. for every nonnegative `L¹` observable `f`.
- `Dynamics.LivsicOseledetsBSG.birkhoff_ae_tendsto_measurePreserving`: Birkhoff's pointwise ergodic theorem for `MeasurePreserving S μ μ`, yielding an `S`-invariant `L¹` limit `h` with `∫ h = ∫ f`.
- `Dynamics.LivsicOseledetsBSG.kingman_subadditive_ae_tendsto`: Kingman's subadditive ergodic theorem via Steele's maximal/greedy decomposition, yielding an integrable `T`-invariant a.e. limit `g` of `F n ω / n`.

**Public declarations** (extracted from source; the module docstring lists none)

`ae_tendsto_iterate_div_zero`, `birkhoff_ae_tendsto_measurePreserving`, `kingman_subadditive_ae_tendsto`, `kingman_subadditive_swap_witness`

**Literature-linked results**

- *theorem, exact match* — Kingman's subadditive almost-everywhere ergodic theorem and non-trivial swap-map witness. (2 declarations; Kingman 1968; Kingman 1973; Krengel 1985; Einsiedler & Ward 2010)
- *theorem, exact match* — Birkhoff's pointwise ergodic theorem for measure-preserving transformations and Borel–Cantelli subexponential growth lemma. (2 declarations; Birkhoff 1931; Walters 1982; Krengel 1985)

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Kingman 1968](https://doi.org/10.1111/j.2517-6161.1968.tb00749.x), *The Ergodic Theory of Subadditive Stochastic Processes*; [Kingman 1973](https://doi.org/10.1214/aop/1176996798), *Subadditive Ergodic Theory*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Birkhoff 1931](https://doi.org/10.1073/pnas.17.2.656), *Proof of the Ergodic Theorem*


### Random Dynamical Skew Products, Tempered Universes, and Crauel–Flandoli Attractors

`PaperLib.Dynamics.Random.PullbackAttractorSkewProd.CrauelPullbackAttractor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Random/PullbackAttractorSkewProd/CrauelPullbackAttractor.lean) · 42 public theorems · 10 definitions · 914 lines

This module develops continuous- and discrete-time random dynamical skew products, tempered random universes, the Crauel–Flandoli random pullback attractor theorem, and the Banach pullback fixed-point theorem for discrete random contraction cocycles. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Dynamics.Random.rdsSkewProduct`, `PaperLib.Dynamics.Random.discreteSkewProduct`, `PaperLib.Dynamics.Random.fiberGraph`: continuous- and discrete-time skew-product maps and fiber graphs of random sets.
- `PaperLib.Dynamics.Random.IsTemperedRadius`, `PaperLib.Dynamics.Random.temperedRandomUniverse`, `PaperLib.Dynamics.Random.temperedRandomFamilyUniverse`: subexponentially growing random radii and the induced tempered attraction universes.
- `PaperLib.Dynamics.Random.rdsPullbackOmegaLimit`: pullback random $\omega$-limit set for a one-parameter random dynamical system.
- `PaperLib.Dynamics.Random.forcedAffineCocycle`, `PaperLib.Dynamics.Random.contractionPullbackPoint`, `PaperLib.Dynamics.Random.affineContractionCocycle`: forced affine contraction cocycles and pullback limit points of discrete random contractions.

**Main results**

- `PaperLib.Dynamics.Random.rdsSkewProduct_zero`, `PaperLib.Dynamics.Random.rdsSkewProduct_add`, `PaperLib.Dynamics.Random.discreteSkewProduct_iterate`, `PaperLib.Dynamics.Random.measurable_rdsSkewProduct`, `PaperLib.Dynamics.Random.measurable_discreteSkewProduct`, `PaperLib.Dynamics.Random.invariant_fibers_iff_skewProduct_graph_invariant`: semiflow, iterate, measurability, and fiber/graph invariance equivalences for skew products.
- `PaperLib.Dynamics.Random.isNonemptyFamily_of_mem_temperedRandomFamilyUniverse`, `PaperLib.Dynamics.Random.isInclusionClosed_temperedRandomUniverse`, `PaperLib.Dynamics.Random.isTemperedRadius_const`, `PaperLib.Dynamics.Random.not_isTemperedRadius_exp`: structural properties and separation examples for tempered random universes.
- `PaperLib.Dynamics.Random.crauelFlandoli_omegaLimit_randomPullbackAttr`, `PaperLib.Dynamics.Random.crauelFlandoli_omegaLimit_of_isCompact_absorbing`: Crauel–Flandoli random pullback attractor theorem (existence, compactness, null-measurability, strict and skew-product graph invariance, minimality, and uniqueness) and its compact-absorption specialization.
- `PaperLib.Dynamics.Random.existsUnique_temperedPullbackAttractor_forcedAffine`, `PaperLib.Dynamics.Random.not_exists_pullbackAttractor_expExpanding`: non-constant tempered pullback attractor and exponential-expansion nonexistence examples.
- `PaperLib.Dynamics.Random.randomContractionCocycle_uniqueStationaryPt`, `PaperLib.Dynamics.Random.randomContractionCocycle_uniqueStationaryPt_of_bounded`: Banach pullback fixed-point theorem for discrete random contraction cocycles and its uniformly bounded specialization, together with nontrivial and rate-one sharpness examples.

**Literature-linked results**

- *theorem, exact match* — Continuous and discrete RDS skew products, measurability, fiber graphs, and equivalence between fiber invariance and skew-product graph invariance. (12 declarations; Arnold 1998; Kifer 1986)
- *theorem, exact match* — Tempered random universes, pullback ω-limits, the Crauel–Flandoli random pullback attractor theorem, and forced affine contraction fixed-point witnesses. (30 declarations; Crauel & Flandoli 1994; Crauel, Debussche & Flandoli 1997; Wang 2012; Arnold 1998)

**Sources**: [Arnold 1998](https://doi.org/10.1007/978-3-662-12878-7), *Random Dynamical Systems*; [Kloeden & Rasmussen 2011](https://doi.org/10.1090/surv/176), *Nonautonomous Dynamical Systems*; [Kifer 1986](https://doi.org/10.1007/978-1-4684-9175-3), *Ergodic Theory of Random Transformations*; [Crauel & Flandoli 1994](https://doi.org/10.1007/bf01193705), *Attractors for random dynamical systems*; [Crauel, Debussche & Flandoli 1997](https://doi.org/10.1007/bf02219225), *Random attractors*; [Wang 2012](https://doi.org/10.1016/j.jde.2012.05.015), *Sufficient and necessary criteria for existence of pullback attractors for non-compact random dynamical systems*


### Conditional Sub-σ-Algebra Entropy and Abramov–Rokhlin Skew-Product Fiber Entropy

`PaperLib.Dynamics.Random.PullbackAttractorSkewProd.SkewFiberEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Random/PullbackAttractorSkewProd/SkewFiberEntropy.lean) · 16 public theorems · 3 definitions · 1,389 lines

Conditional Shannon entropy of a finite measurable partition given an arbitrary sub-σ-algebra `m ≤ m₀`, together with fiberwise dynamical partition entropy, fiberwise Kolmogorov–Sinai entropy, and the Abramov–Rokhlin skew-product entropy addition theorem for general measurable skew products.

**Main declarations**

- `Dynamics.PullbackDichotomySewing.condSubalgebraEntropy`: conditional Shannon entropy of a finite measurable partition given a sub-σ-algebra, with monotonicity, chain rule, subadditivity, and measure-preserving invariance.
- `Dynamics.PullbackDichotomySewing.fiberPartitionEntropy`, `Dynamics.PullbackDichotomySewing.fiberKolmogorovSinaiEntropy`, `Dynamics.PullbackDichotomySewing.measurePreserving_base_marginal`: fiberwise dynamical entropy and base marginal preservation.
- `Dynamics.PullbackDichotomySewing.abramovRohlin_skewProduct_fiberEntropy_add`, `Dynamics.PullbackDichotomySewing.fiberKolmogorovSinaiEntropy_prodMap`: Abramov–Rokhlin skew-product entropy addition and direct-product specialization.

**Literature-linked results**

- *theorem, exact match* — Fiberwise dynamical partition entropy, fiberwise Kolmogorov–Sinai entropy, Abramov–Rokhlin skew-product entropy addition formula, direct-product specialization, and witnesses. (8 declarations; Abramov & Rohlin 1965; Kifer 1986; Walters 1982; Einsiedler & Ward 2010)

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Kifer 1986](https://doi.org/10.1007/978-1-4684-9175-3), *Ergodic Theory of Random Transformations*; [Abramov & Rohlin 1965](https://doi.org/10.1090/trans2/048/12), *The entropy of a skew product of measure-preserving transformations*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*


### Random Dynamical Systems, Castaing Selectors, and Random Pullback Attractors

`PaperLib.Dynamics.Random.RandomAttractor.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Random/RandomAttractor/Basic.lean) · 73 public theorems · 16 definitions · 1,278 lines

Two-parametric random dynamical systems on complete separable metric spaces (Polish spaces) and unique existence of $\mathcal{D}(X)$-pullback attractors for inclusion-closed universes:

1. **Kolmogorov $\varepsilon$-entropy (`PaperLib.Metric`)**: `PaperLib.Metric.epsilonCoverNumber`, `PaperLib.Metric.kolmogorovEpsilonEntropy`, monotonicity/antitonicity, singleton evaluation, covering bounds, and an exact bridge to `Metric.openCoveringNumber`.
2. **Parametric flows and random sets (`PaperLib.Dynamics`)**: `PaperLib.Dynamics.IsParametricFlow`, `PaperLib.Dynamics.IsMeasurableParametricFlow`, `PaperLib.Dynamics.IsMeasurableRandomSet`, `PaperLib.Dynamics.IsNullMeasurableRandomSet`, and Castaing's measurable dense-selector theorem (`PaperLib.Dynamics.exists_measurable_castaing_selectors`, `PaperLib.Dynamics.exists_nullMeasurable_castaing_selectors`).
3. **Continuous cocycles and pullback attractors**: `PaperLib.Dynamics.IsContinuousCocycle`, `PaperLib.Dynamics.IsNonemptyFamily`, `PaperLib.Dynamics.IsInclusionClosed`, `PaperLib.Dynamics.IsPullbackAbsorbing`, `PaperLib.Dynamics.IsPullbackAsymptoticallyCompact`, `PaperLib.Dynamics.IsPullbackAttractor`, `PaperLib.Dynamics.pullbackRandomOmegaLimit`, and `PaperLib.Dynamics.existsUnique_isPullbackAttractor`.
4. **Non-vacuity and sharpness witnesses**: exponential contraction cocycle on $\mathbb{R}$, inclusion-closure sharpness counterexample (`PaperLib.Dynamics.not_exists_isPullbackAttractor_of_not_isInclusionClosed`), and forced shift cocycle on $(\mathbb{R}, \mathrm{volume})$.

**Main declarations**

- `PaperLib.Metric.epsilonCoverNumber`, `PaperLib.Metric.kolmogorovEpsilonEntropy`, `PaperLib.Metric.one_le_epsilonCoverNumber`, `PaperLib.Metric.epsilonCoverNumber_le_of_cover`, `PaperLib.Metric.kolmogorovEpsilonEntropy_le_of_cover`, `PaperLib.Metric.kolmogorovEpsilonEntropy_mono_set`, `PaperLib.Metric.kolmogorovEpsilonEntropy_anti_radius`, `PaperLib.Metric.kolmogorovEpsilonEntropy_singleton`, `PaperLib.Metric.epsilonCoverNumber_eq_max_openCoveringNumber_one`, `PaperLib.Metric.epsilonCoverNumber_eq_openCoveringNumber`, `PaperLib.Metric.kolmogorovEpsilonEntropy_eq_log_openCoveringNumber`.
- `PaperLib.Dynamics.IsParametricFlow`, `PaperLib.Dynamics.IsMeasurableParametricFlow`, `PaperLib.Dynamics.IsMeasurableRandomSet`, `PaperLib.Dynamics.IsNullMeasurableRandomSet`, `PaperLib.Dynamics.isNullMeasurableRandomSet_iff_measurable_completion`, `PaperLib.Dynamics.exists_measurable_castaing_selectors`, `PaperLib.Dynamics.exists_nullMeasurable_castaing_selectors`.
- `PaperLib.Dynamics.IsContinuousCocycle`, `PaperLib.Dynamics.IsNonemptyFamily`, `PaperLib.Dynamics.IsInclusionClosed`, `PaperLib.Dynamics.IsPullbackAbsorbing`, `PaperLib.Dynamics.IsPullbackAsymptoticallyCompact`, `PaperLib.Dynamics.IsPullbackAttractor`, `PaperLib.Dynamics.isPullbackAttractor_iff_hausdorffSemidist`, `PaperLib.Dynamics.pullbackRandomOmegaLimit`, `PaperLib.Dynamics.IsPullbackAttractor.eq_of_isPullbackAttractor`, `PaperLib.Dynamics.isPullbackAttractor_pullbackRandomOmegaLimit`, `PaperLib.Dynamics.existsUnique_isPullbackAttractor`.
- `PaperLib.Dynamics.expContractionCocycle`, `PaperLib.Dynamics.boundedNonemptyFamilySet`, `PaperLib.Dynamics.isPullbackAttractor_expContractionCocycle_singleton_zero`, `PaperLib.Dynamics.existsUnique_isPullbackAttractor_expContractionCocycle`, `PaperLib.Dynamics.not_exists_isPullbackAttractor_of_not_isInclusionClosed`, `PaperLib.Dynamics.forcedShiftCocycle`, `PaperLib.Dynamics.existsUnique_isPullbackAttractor_forcedShiftCocycle`.

**Literature-linked results**

- *theorem, exact match* — Metric ε-covering numbers, Kolmogorov ε-entropy log N_ε(Y), monotonicity/antitonicity, covering-number bridges, and finiteness on totally bounded sets. (20 declarations; Kolmogorov & Tikhomirov 1961; Arnold 1998)
- *theorem, exact match* — Measurable and null-measurable random closed sets and Castaing's countable dense measurable selector theorems. (10 declarations; Castaing & Valadier 1977; Crauel 2002; Molchanov 2017)
- *theorem, exact match* — Parametric flows, continuous cocycles, pullback absorption, asymptotic compactness, pullback random ω-limits/attractors, and contraction/shift witnesses. (43 declarations; Crauel & Flandoli 1994; Crauel, Debussche & Flandoli 1997; Wang 2012; Arnold 1998)

**Sources**: [Arnold 1998](https://doi.org/10.1007/978-3-662-12878-7), *Random Dynamical Systems*; [Molchanov 2017](https://doi.org/10.1007/978-1-4471-7349-6), *Theory of Random Sets*; [Kolmogorov & Tikhomirov 1961](https://doi.org/10.1090/trans2/017/10), *ε-entropy and ε-capacity of sets in functional spaces*; [Castaing & Valadier 1977](https://doi.org/10.1007/bfb0087685), *Convex Analysis and Measurable Multifunctions*; [Crauel 2002](https://doi.org/10.1201/b12601), *Random Probability Measures on Polish Spaces*; [Crauel & Flandoli 1994](https://doi.org/10.1007/bf01193705), *Attractors for random dynamical systems*; [Crauel, Debussche & Flandoli 1997](https://doi.org/10.1007/bf02219225), *Random attractors*; [Wang 2012](https://doi.org/10.1016/j.jde.2012.05.015), *Sufficient and necessary criteria for existence of pullback attractors for non-compact random dynamical systems*


### Strong Random Attractor Criteria on Polish Metric Spaces

`PaperLib.Dynamics.Random.RandomAttractor.Criteria` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Random/RandomAttractor/Criteria.lean) · 7 public theorems · 0 definitions · 772 lines

This module proves the main characterization criteria for strong $B$-attractors and strong $C$-attractors of continuous random dynamical systems (RDS) on Polish metric spaces:

1. **Attractors from compact strongly attracting random sets**: - `PaperLib.Dynamics.IsContinuousRDS.exists_isStrongBAttractor_iff_exists_stronglyAttractsBounded` gives that a continuous RDS over a metric dynamical system admits an $\mathcal{F}$-measurable strong $B$-attractor if and only if there exists a closed-valued, $\overline{\mathcal{F}}$-Effros-measurable, $P$-a.s. compact random set strongly attracting all bounded subsets of $E$. - `PaperLib.Dynamics.IsContinuousRDS.exists_isStrongCAttractor_iff_exists_stronglyAttractsCompact` gives the corresponding characterization for strong $C$-attractors, constructed via the essential smallest closed random set over all compact subsets of $E$ (`PaperLib.MeasureTheory.exists_essSup_closed_randomSet`).
2. **Five-way equivalent criteria (Crauel–Geiss–Scheutzow)**:
- `PaperLib.Dynamics.IsContinuousRDS.strongBAttractor_tfae`: equivalence among (1) existence of an $\mathcal{F}$-measurable strong $B$-attractor, (2) existence of an $\overline{\mathcal{F}}$-measurable $P$-a.s. compact strong $B$-attractor, (3) uniform compactness plus pullback-tail absorption into $\delta$-neighborhoods with probability at least $1 - \varepsilon$, (4) existence of a closed-valued $\overline{\mathcal{F}}$-Effros-measurable $P$-a.s. compact strongly $B$-attracting random set, and (5) existence of an $\mathcal{F}$-measurable random compact variable $K' : \Omega \to \mathcal{K}(E)$ strongly attracting all bounded subsets.
- `PaperLib.Dynamics.IsContinuousRDS.strongCAttractor_tfae`: the corresponding 5-way equivalence for strong $C$-attractors.
3. **Nontrivial positive and negative witnesses**:
- Positive witness on any real Polish normed space (`PaperLib.Dynamics.strongBAttractor_tfae_expContraction`, `PaperLib.Dynamics.strongCAttractor_tfae_expContraction`).
- Negative drift witness showing the uniform-tail condition (3) directly fails for $\varphi(t, \omega, x) = x + t$ on $\mathbb{R}$ (`PaperLib.Dynamics.not_tailCompactAbsorption_add_right`).

**Main declarations**

- `PaperLib.Dynamics.IsContinuousRDS.exists_isStrongBAttractor_iff_exists_stronglyAttractsBounded`
- `PaperLib.Dynamics.IsContinuousRDS.exists_isStrongCAttractor_iff_exists_stronglyAttractsCompact`
- `PaperLib.Dynamics.IsContinuousRDS.strongBAttractor_tfae`
- `PaperLib.Dynamics.IsContinuousRDS.strongCAttractor_tfae`
- `PaperLib.Dynamics.strongBAttractor_tfae_expContraction`
- `PaperLib.Dynamics.strongCAttractor_tfae_expContraction`
- `PaperLib.Dynamics.not_tailCompactAbsorption_add_right`

**Literature-linked results**

- *theorem, exact match* — Five-way equivalent criteria (TFAE) for existence of strong B-attractors and strong C-attractors of continuous RDS, with exponential-contraction and translation witnesses. (7 declarations; Crauel 1999; Crauel 2001; Scheutzow 2002; Crauel, Debussche & Flandoli 1997)

**Sources**: [Arnold 1998](https://doi.org/10.1007/978-3-662-12878-7), *Random Dynamical Systems*; [Crauel 2002](https://doi.org/10.1201/b12601), *Random Probability Measures on Polish Spaces*; [Crauel 1999](https://doi.org/10.1007/bf02505989), *Global random attractors are uniquely determined by attracting deterministic compact sets*; [Crauel 2001](https://doi.org/10.1017/s0024610700001915), *Random Point Attractors Versus Random Set Attractors*; [Scheutzow 2002](https://doi.org/10.1007/s00013-002-8241-1), *Comparison of various concepts of a random attractor:¶ A case study*; [Crauel, Debussche & Flandoli 1997](https://doi.org/10.1007/bf02219225), *Random attractors*; [Wang 2012](https://doi.org/10.1016/j.jde.2012.05.015), *Sufficient and necessary criteria for existence of pullback attractors for non-compact random dynamical systems*


### Metric Dynamical Systems, Continuous RDS, and Strong Random Attractors

`PaperLib.Dynamics.Random.RandomAttractor.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Random/RandomAttractor/Defs.lean) · 104 public theorems · 10 definitions · 1,151 lines

This module develops the foundational definitions, measurability and cocycle properties, and attraction predicates for continuous random dynamical systems (RDS) and strong random attractors under standard Lean axioms:

1. **Metric dynamical systems (`PaperLib.Dynamics.IsRealMetricDynamicalSystem`)**: probability-preserving measurable real-time flows $\vartheta : \mathbb{R} \to \Omega \to \Omega$, together with time-reversal identities (`PaperLib.Dynamics.IsRealMetricDynamicalSystem.map_neg_add`, `PaperLib.Dynamics.IsRealMetricDynamicalSystem.neg_apply_self`, `PaperLib.Dynamics.IsRealMetricDynamicalSystem.apply_neg_self`), measurability and measure-preservation projections, the trivial one-point system `PaperLib.Dynamics.IsRealMetricDynamicalSystem.trivial_unit`, and non-MDS witnesses.
2. **Continuous random dynamical systems (`PaperLib.Dynamics.IsContinuousRDS`)**: continuous-in-time-and-space, jointly measurable cocycles $\varphi : \mathbb{R} \to \Omega \to E \to E$ over $\vartheta$, with slice continuity, cocycle image identities (`PaperLib.Dynamics.IsContinuousRDS.image_add`, `PaperLib.Dynamics.IsContinuousRDS.image_pullback_add`), joint pullback measurability (`PaperLib.Dynamics.IsContinuousRDS.measurable_pullback_joint`, `PaperLib.Dynamics.IsContinuousRDS.measurable_eval_pullback`), autonomous semigroup bridges (`PaperLib.Dynamics.IsContinuousRDS.const_semigroup`), and positive/negative witnesses.
3. **Strong pullback attraction and strong random attractors**:
- Extended Hausdorff semidistance pullback attraction (`PaperLib.Dynamics.StronglyAttracts`, `PaperLib.Dynamics.StronglyAttractsBounded`, `PaperLib.Dynamics.StronglyAttractsCompact`), ensuring empty target fibers yield $\top$ on nonempty sets.
- Almost-sure strict invariance (`PaperLib.Dynamics.IsRandomInvariant`).
- Strong $B$-attractors and $C$-attractors (`PaperLib.Dynamics.IsStrongBAttractor`, `PaperLib.Dynamics.IsStrongCAttractor`) and their $P$-completion Effros-measurable counterparts (`PaperLib.Dynamics.IsStrongBAttractorOnNull`, `PaperLib.Dynamics.IsStrongCAttractorOnNull`), together with monotonicity hierarchies and domain-authentic positive and negative examples.

**Main declarations**

- `PaperLib.Dynamics.IsRealMetricDynamicalSystem`, `PaperLib.Dynamics.isRealMetricDynamicalSystem_def`, `PaperLib.Dynamics.isRealMetricDynamicalSystem_iff`, `PaperLib.Dynamics.IsRealMetricDynamicalSystem.map_neg_add`, `PaperLib.Dynamics.IsRealMetricDynamicalSystem.neg_apply_self`, `PaperLib.Dynamics.IsRealMetricDynamicalSystem.apply_neg_self`, `PaperLib.Dynamics.IsRealMetricDynamicalSystem.measurable_apply`, `PaperLib.Dynamics.IsRealMetricDynamicalSystem.measurable_neg`, `PaperLib.Dynamics.IsRealMetricDynamicalSystem.measurePreserving_neg`, `PaperLib.Dynamics.IsRealMetricDynamicalSystem.trivial_unit`.
- `PaperLib.Dynamics.IsContinuousRDS`, `PaperLib.Dynamics.isContinuousRDS_def`, `PaperLib.Dynamics.isContinuousRDS_iff`, `PaperLib.Dynamics.IsContinuousRDS.continuous_space`, `PaperLib.Dynamics.IsContinuousRDS.continuousOn_time`, `PaperLib.Dynamics.IsContinuousRDS.image_add`, `PaperLib.Dynamics.IsContinuousRDS.image_pullback_add`, `PaperLib.Dynamics.IsContinuousRDS.measurable_pullback_joint`, `PaperLib.Dynamics.IsContinuousRDS.measurable_eval_pullback`, `PaperLib.Dynamics.IsContinuousRDS.const_semigroup`.
- `PaperLib.Dynamics.StronglyAttracts`, `PaperLib.Dynamics.StronglyAttractsBounded`, `PaperLib.Dynamics.StronglyAttractsCompact`, `PaperLib.Dynamics.IsRandomInvariant`, `PaperLib.Dynamics.IsStrongBAttractor`, `PaperLib.Dynamics.IsStrongCAttractor`, `PaperLib.Dynamics.IsStrongBAttractorOnNull`, `PaperLib.Dynamics.IsStrongCAttractorOnNull`, `PaperLib.Dynamics.isStrongBAttractor_expContraction`, `PaperLib.Dynamics.isStrongCAttractor_expContraction`, `PaperLib.Dynamics.not_stronglyAttracts_singleton_zero_add_right`, `PaperLib.Dynamics.not_isStrongCAttractor_add_right_unit`, `PaperLib.Dynamics.not_isStrongBAttractor_add_right_unit`.

**Literature-linked results**

- *theorem, exact match* — Real-time measure-preserving metric dynamical systems, flow group laws, measurability, trivial witnesses, and counterexamples. (18 declarations; Arnold 1998; Kallenberg 2021; Walters 1982)
- *theorem, exact match* — Continuous RDS cocycles, random invariance, strong bounded/compact attraction, strong B- and C-random attractors (everywhere and up to null sets), and witnesses. (86 declarations; Arnold 1998; Crauel & Flandoli 1994; Crauel 1999; Scheutzow 2002)

**Sources**: [Arnold 1998](https://doi.org/10.1007/978-3-662-12878-7), *Random Dynamical Systems*; [Crauel 2002](https://doi.org/10.1201/b12601), *Random Probability Measures on Polish Spaces*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Crauel & Flandoli 1994](https://doi.org/10.1007/bf01193705), *Attractors for random dynamical systems*; [Crauel 1999](https://doi.org/10.1007/bf02505989), *Global random attractors are uniquely determined by attracting deterministic compact sets*; [Scheutzow 2002](https://doi.org/10.1007/s00013-002-8241-1), *Comparison of various concepts of a random attractor:¶ A case study*


### Random Pullback Omega-Limit Sets, Measurability, Invariance, and Attraction

`PaperLib.Dynamics.Random.RandomAttractor.OmegaLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Random/RandomAttractor/OmegaLimit.lean) · 28 public theorems · 2 definitions · 755 lines

This module develops pullback tail sets `PaperLib.Dynamics.pullbackTail`, random $\Omega$-limit sets `PaperLib.Dynamics.randomOmegaLimit`, their measurable-projection regularity into the completed $\sigma$-algebra, pointwise forward invariance, and invariance/attraction under compact attraction in metric spaces:

1. **Pullback tails and random $\Omega$-limit sets**: $\mathrm{Tail}_B(T, \omega) = \bigcup_{t \ge T} \varphi(t, \vartheta_{-t}\omega)(B)$ and $\Omega_B(\omega) = \bigcap_{T \ge 0} \overline{\mathrm{Tail}_B(T, \omega)}$, with monotonicity, sequential characterization (`PaperLib.Dynamics.mem_randomOmegaLimit_iff_exists_seq`), and countable intersection representation (`PaperLib.Dynamics.randomOmegaLimit_eq_iInter_nat`).
2. **Measurable-projection regularity**:
- `PaperLib.Dynamics.nullMeasurableSet_pullbackTail_subset_of_isClosed`: for Suslin (analytic) $B$, $T \ge 0$, and closed $F$, $\{\omega \mid \mathrm{Tail}_B(T, \omega) \subseteq F\} \in \overline{\mathcal{F}}$.
- `PaperLib.Dynamics.isEffrosMeasurable_null_closure_pullbackTail`, `PaperLib.Dynamics.measurableSet_graph_null_closure_pullbackTail`, `PaperLib.Dynamics.measurableSet_graph_null_randomOmegaLimit`, and `PaperLib.Dynamics.isEffrosMeasurable_null_randomOmegaLimit`: $\overline{\mathcal{F}}$-Effros measurability and $(\overline{\mathcal{F}} \otimes \mathcal{B}(E))$-graph measurability (and swapped $(\mathcal{B}(E) \otimes \overline{\mathcal{F}})$-graph measurability).
- `PaperLib.Dynamics.nullMeasurableSet_pullbackTail_subset_cthickening`: for closed-valued $\mathcal{F}$-Effros-measurable $A$, $\{\omega \mid \mathrm{Tail}_B(T, \omega) \subseteq A(\omega)^\delta\} \in \overline{\mathcal{F}}$.
3. **Invariance and compact attraction**:
- `PaperLib.Dynamics.IsContinuousRDS.image_subset_randomOmegaLimit`: unconditional forward invariance $\varphi(s, \omega)(\Omega_B(\omega)) \subseteq \Omega_B(\vartheta_s\omega)$ for $s \ge 0$.
- `PaperLib.Dynamics.randomOmegaLimit_subset_of_tendsto_compact`, `PaperLib.Dynamics.isCompact_randomOmegaLimit_of_tendsto_compact`, `PaperLib.Dynamics.tendsto_hausdorffESemidist_randomOmegaLimit_of_tendsto_compact`, `PaperLib.Dynamics.IsContinuousRDS.image_randomOmegaLimit_eq_of_tendsto_compact`, and `PaperLib.Dynamics.tendsto_hausdorffESemidist_of_subset_randomOmegaLimit`: full invariance and pullback attraction whenever a compact deterministic set attracts the pullback tail.
4. **Nontrivial witnesses**: positive contraction witness (`PaperLib.Dynamics.randomOmegaLimit_expContraction`) and empty-limit drift witness (`PaperLib.Dynamics.randomOmegaLimit_add_right`).

**Main declarations**

- `PaperLib.Dynamics.pullbackTail`, `PaperLib.Dynamics.pullbackTail_def`, `PaperLib.Dynamics.mem_pullbackTail_iff`, `PaperLib.Dynamics.randomOmegaLimit`, `PaperLib.Dynamics.randomOmegaLimit_def`, `PaperLib.Dynamics.mem_randomOmegaLimit_iff`, `PaperLib.Dynamics.isClosed_randomOmegaLimit`, `PaperLib.Dynamics.randomOmegaLimit_eq_iInter_nat`, `PaperLib.Dynamics.mem_randomOmegaLimit_iff_exists_seq`.
- `PaperLib.Dynamics.nullMeasurableSet_pullbackTail_subset_of_isClosed`, `PaperLib.Dynamics.isEffrosMeasurable_null_closure_pullbackTail`, `PaperLib.Dynamics.measurableSet_graph_null_closure_pullbackTail`, `PaperLib.Dynamics.measurableSet_graph_null_randomOmegaLimit`, `PaperLib.Dynamics.isEffrosMeasurable_null_randomOmegaLimit`, `PaperLib.Dynamics.nullMeasurableSet_pullbackTail_subset_cthickening`.
- `PaperLib.Dynamics.IsContinuousRDS.image_subset_randomOmegaLimit`, `PaperLib.Dynamics.randomOmegaLimit_subset_of_tendsto_compact`, `PaperLib.Dynamics.isCompact_randomOmegaLimit_of_tendsto_compact`, `PaperLib.Dynamics.tendsto_hausdorffESemidist_randomOmegaLimit_of_tendsto_compact`, `PaperLib.Dynamics.IsContinuousRDS.image_randomOmegaLimit_eq_of_tendsto_compact`, `PaperLib.Dynamics.tendsto_hausdorffESemidist_of_subset_randomOmegaLimit`.
- `PaperLib.Dynamics.randomOmegaLimit_expContraction`, `PaperLib.Dynamics.randomOmegaLimit_add_right`.

**Literature-linked results**

- *theorem, exact match* — Null-measurability, Effros measurability, and product-graph measurability of pullback-tail closures and random ω-limit sets. (7 declarations; Castaing & Valadier 1977; Crauel 2002; Molchanov 2017)
- *theorem, exact match* — Pullback tails, random ω-limit sets, countable-intersection and sequential characterizations, invariance, compactness, and Hausdorff semidistance attraction. (21 declarations; Crauel & Flandoli 1994; Crauel, Debussche & Flandoli 1997; Crauel 1999; Arnold 1998)

**Sources**: [Arnold 1998](https://doi.org/10.1007/978-3-662-12878-7), *Random Dynamical Systems*; [Crauel 2002](https://doi.org/10.1201/b12601), *Random Probability Measures on Polish Spaces*; [Castaing & Valadier 1977](https://doi.org/10.1007/bfb0087685), *Convex Analysis and Measurable Multifunctions*; [Molchanov 2017](https://doi.org/10.1007/978-1-4471-7349-6), *Theory of Random Sets*; [Crauel & Flandoli 1994](https://doi.org/10.1007/bf01193705), *Attractors for random dynamical systems*; [Crauel, Debussche & Flandoli 1997](https://doi.org/10.1007/bf02219225), *Random attractors*; [Crauel 1999](https://doi.org/10.1007/bf02505989), *Global random attractors are uniquely determined by attracting deterministic compact sets*


### Compact Random Sets, Vietoris–Effros Measurability, Tightness, and Essential Suprema

`PaperLib.Dynamics.Random.RandomAttractor.RandomSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Random/RandomAttractor/RandomSet.lean) · 12 public theorems · 0 definitions · 646 lines

This module develops the measure-theoretic foundations of compact and closed random sets in Polish metric spaces:

1. **Compact unions and Vietoris–Effros equivalence**: compact unions of compact families in `TopologicalSpace.Compacts E` (`PaperLib.TopologicalSpace.Compacts.isCompact_biUnion_coe`, `PaperLib.TopologicalSpace.Compacts.isCompact_sUnion_coe`), and equivalence between Borel measurability into `Compacts E` and Effros measurability (`PaperLib.TopologicalSpace.Compacts.measurable_borel_iff_isEffrosMeasurable`).
2. **Tightness and measurable modifications of compact random sets**: tightness of Effros-measurable compact random sets (`PaperLib.MeasureTheory.exists_isCompact_measure_subset_ge_of_isEffrosMeasurable`), extension to $\overline{\mathcal{F}}$-Effros-measurable $P$-a.s. compact closed random sets (`PaperLib.MeasureTheory.exists_isCompact_measure_subset_ge_of_ae_isCompact`), existence of $\mathcal{F}$-measurable compact modifications (`PaperLib.MeasureTheory.exists_isEffrosMeasurable_compacts_ae_eq`), and joint measurability of the extended distance to a closed Effros-measurable set (`PaperLib.MeasureTheory.measurable_infEDist_of_isEffrosMeasurable`).
3. **Essential smallest closed random sets (Crauel–Scheutzow)**: existence and countable-union representation of the essential supremum of an arbitrary family of closed $\overline{\mathcal{F}}$-Effros-measurable random sets (`PaperLib.MeasureTheory.exists_essSup_closed_randomSet`), together with $P$-a.s. compactness under directedness and uniform tightness (`PaperLib.MeasureTheory.ae_isCompact_of_essSup_tight`).
4. **Nontrivial witnesses**: positive and sharpness witnesses on $\mathbb{R}$.

**Main declarations**

- `PaperLib.TopologicalSpace.Compacts.isCompact_biUnion_coe`, `PaperLib.TopologicalSpace.Compacts.isCompact_sUnion_coe`, `PaperLib.TopologicalSpace.Compacts.measurable_borel_iff_isEffrosMeasurable`.
- `PaperLib.MeasureTheory.exists_isCompact_measure_subset_ge_of_isEffrosMeasurable`, `PaperLib.MeasureTheory.exists_isCompact_measure_subset_ge_of_ae_isCompact`, `PaperLib.MeasureTheory.exists_isEffrosMeasurable_compacts_ae_eq`, `PaperLib.MeasureTheory.measurable_infEDist_of_isEffrosMeasurable`.
- `PaperLib.MeasureTheory.exists_essSup_closed_randomSet`, `PaperLib.MeasureTheory.ae_isCompact_of_essSup_tight`.

**Literature-linked results**

- *theorem, exact match* — Existence of the essential supremum (smallest closed random set), almost-sure compactness under tightness, and real-line witness. (3 declarations; Crauel 2002; Molchanov 2017; Scheutzow 2002)
- *theorem, exact match* — Equivalence of Borel/Vietoris and Effros measurability on Compacts, inner compact approximation, infEDist measurability, and concrete witnesses. (9 declarations; Castaing & Valadier 1977; Crauel 2002; Molchanov 2017; Bogachev 2007)

**Sources**: [Molchanov 2017](https://doi.org/10.1007/978-1-4471-7349-6), *Theory of Random Sets*; [Crauel 2002](https://doi.org/10.1201/b12601), *Random Probability Measures on Polish Spaces*; [Scheutzow 2002](https://doi.org/10.1007/s00013-002-8241-1), *Comparison of various concepts of a random attractor:¶ A case study*; [Castaing & Valadier 1977](https://doi.org/10.1007/bfb0087685), *Convex Analysis and Measurable Multifunctions*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Tempered Attraction Universes and Asymptotically Null Cocycles in $\ell^2(\mathbb{Z})$

`PaperLib.Dynamics.Random.RandomAttractor.TemperedLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Random/RandomAttractor/TemperedLattice.lean) · 49 public theorems · 9 definitions · 1,238 lines

Flags: 1 formalization caveat

Specializes the random pullback attractor theory (`PaperLib.Dynamics.Random.RandomAttractor.Basic`) to tempered universes on normed spaces and asymptotically null cocycles on the bilateral Hilbert sequence space $\ell^2(\mathbb{Z}, \mathbb{R})$ (`lp (fun _ : ℤ ↦ ℝ) 2`):

1. **Tempered attraction universe (`PaperLib.Dynamics.familyNorm`, `PaperLib.Dynamics.temperedUniverse`)**: fiber norm `sSup ((norm : X → ℝ) '' D ω₁ ω₂)` (with nonemptiness and `Bornology.IsBounded` guards against totalization), subexponential backward growth universe $\mathcal{D}(\theta_1, \theta_2; X)$, inclusion-closure, and membership criteria for constant balls and tempered-radius balls.
2. **Tail squared energy and asymptotic nullity (`PaperLib.Dynamics.tailSqEnergy`, `PaperLib.Dynamics.IsAsymptoticallyNullOn`, `PaperLib.Dynamics.IsAsymptoticallyNull`)**: tail squared $\ell^2$ energy $\sum_{|i| > I} |u_i|^2$, decomposition with finite boxes `Finset.Icc (-I) I`, antitonicity, vanishing as $I \to \infty$, and both linear ($\le \varepsilon$) and squared ($\le \varepsilon^2$) asymptotic nullity characterizations.
3. **Finite-box covering and Kolmogorov $\varepsilon$-entropy (`PaperLib.Metric.epsilonCoverNumber_le_of_tailSqEnergy_le`, `PaperLib.Metric.kolmogorovEpsilonEntropy_le_of_tailSqEnergy_le`, `PaperLib.Metric.totallyBounded_of_forall_tailSqEnergy_le`)**: explicit grid cover by $\bigl(\lfloor 2 r_0 \sqrt{2 I_0 + 1} / \varepsilon \rfloor + 1\bigr)^{2 I_0 + 1}$ open $\varepsilon$-balls on bounded uniformly tail-small subsets of $\ell^2(\mathbb{Z}, \mathbb{R})$.
4. **Tempered $\ell^2(\mathbb{Z})$ pullback attractors and entropy estimate (`PaperLib.Dynamics.isPullbackAsymptoticallyCompact_of_isAsymptoticallyNullOn`, `PaperLib.Dynamics.existsUnique_isPullbackAttractor_of_isAsymptoticallyNullOn`, `PaperLib.Dynamics.kolmogorovEpsilonEntropy_pullbackRandomOmegaLimit_le`, `PaperLib.Dynamics.existsUnique_isPullbackAttractor_nonautonomous`)**: asymptotic compactness, unique existence and $P$-completion measurability of the pullback attractor $\Omega_K$, explicit Kolmogorov $\varepsilon$-entropy upper bound, and specialization to non-autonomous shifts on $\Omega_1 = \mathbb{R}$.
5. **Infinite-dimensional positive and negative witnesses (`PaperLib.Dynamics.geomAffineCocycle`, `PaperLib.Dynamics.radialUnitBallCocycle`)**: asymptotically null affine contraction to the geometric sequence $((1/2)^{|i|})_{i \in \mathbb{Z}}$ vs. radial unit-ball contraction absorbing all tempered sets into $\overline{B}(0, 1)$ yet failing asymptotic nullity and pullback attractor existence.

**Main declarations**

- `PaperLib.Dynamics.familyNorm`, `PaperLib.Dynamics.familyNorm_def`, `PaperLib.Dynamics.familyNorm_nonneg`, `PaperLib.Dynamics.norm_le_familyNorm`, `PaperLib.Dynamics.familyNorm_le_of_forall_norm_le`, `PaperLib.Dynamics.familyNorm_mono`, `PaperLib.Dynamics.familyNorm_closedBall_zero`, `PaperLib.Dynamics.familyNorm_singleton`.
- `PaperLib.Dynamics.temperedUniverse`, `PaperLib.Dynamics.mem_temperedUniverse_iff`, `PaperLib.Dynamics.isInclusionClosed_temperedUniverse`, `PaperLib.Dynamics.closedBall_mem_temperedUniverse_of_tendsto`, `PaperLib.Dynamics.const_mem_temperedUniverse_of_isBounded`, `PaperLib.Dynamics.const_closedBall_mem_temperedUniverse`.
- `PaperLib.Dynamics.tailSqEnergy`, `PaperLib.Dynamics.tailSqEnergy_def`, `PaperLib.Dynamics.tailSqEnergy_nonneg`, `PaperLib.Dynamics.sum_Icc_sq_add_tailSqEnergy`, `PaperLib.Dynamics.tailSqEnergy_le_norm_sq`, `PaperLib.Dynamics.tailSqEnergy_anti`, `PaperLib.Dynamics.tailSqEnergy_zero`, `PaperLib.Dynamics.tailSqEnergy_smul`, `PaperLib.Dynamics.tailSqEnergy_add_le`, `PaperLib.Dynamics.tailSqEnergy_single`, `PaperLib.Dynamics.tendsto_tailSqEnergy_atTop`.
- `PaperLib.Dynamics.IsAsymptoticallyNullOn`, `PaperLib.Dynamics.isAsymptoticallyNullOn_iff`, `PaperLib.Dynamics.isAsymptoticallyNullOn_iff_sq`, `PaperLib.Dynamics.IsAsymptoticallyNull`, `PaperLib.Dynamics.isAsymptoticallyNull_iff`.
- `PaperLib.Metric.epsilonCoverNumber_le_of_tailSqEnergy_le`, `PaperLib.Metric.kolmogorovEpsilonEntropy_le_of_tailSqEnergy_le`, `PaperLib.Metric.totallyBounded_of_forall_tailSqEnergy_le`.
- `PaperLib.Dynamics.pullbackRandomOmegaLimit_eq_iInter_ge`, `PaperLib.Dynamics.isPullbackAsymptoticallyCompact_of_isAsymptoticallyNullOn`, `PaperLib.Dynamics.isPullbackAttractor_pullbackRandomOmegaLimit_of_isAsymptoticallyNullOn`, `PaperLib.Dynamics.existsUnique_isPullbackAttractor_of_isAsymptoticallyNullOn`, `PaperLib.Dynamics.kolmogorovEpsilonEntropy_pullbackRandomOmegaLimit_le`, `PaperLib.Dynamics.isParametricFlow_add_right`, `PaperLib.Dynamics.existsUnique_isPullbackAttractor_nonautonomous`, `PaperLib.Dynamics.kolmogorovEpsilonEntropy_pullbackRandomOmegaLimit_nonautonomous_le`.
- `PaperLib.Dynamics.geomHalfSeq`, `PaperLib.Dynamics.geomHalfSeq_apply`, `PaperLib.Dynamics.geomAffineCocycle`, `PaperLib.Dynamics.geomAffineCocycle_apply`, `PaperLib.Dynamics.existsUnique_isPullbackAttractor_geomAffineCocycle`, `PaperLib.Dynamics.radialUnitBallCocycle`, `PaperLib.Dynamics.radialUnitBallCocycle_apply`, `PaperLib.Dynamics.isContinuousCocycle_radialUnitBallCocycle`, `PaperLib.Dynamics.isPullbackAbsorbing_radialUnitBallCocycle_closedBall`, `PaperLib.Dynamics.not_isAsymptoticallyNullOn_radialUnitBallCocycle_closedBall`, `PaperLib.Dynamics.not_exists_isPullbackAttractor_radialUnitBallCocycle`.

**Literature-linked results**

- *theorem, exact match* — Family norm sup_{x ∈ D} ‖x‖ and tempered random attraction universes, inclusion closure, and subexponential growth bounds. (16 declarations; Arnold 1998; Wang 2012; Bates, Lu & Wang 2008; Han, Shen & Zhou 2010)
- *theorem, exact match* — Finite-box covering estimates and Kolmogorov ε-entropy upper bounds for pullback random ω-limit sets from uniform tail-energy decay. (4 declarations; Kolmogorov & Tikhomirov 1961; Han, Shen & Zhou 2010; Wang 2012)
- *theorem, exact match* — Weighted lattice tail square energy, asymptotic nullity predicates, and geometric-affine / radial unit-ball cocycle witnesses. (29 declarations; Han, Shen & Zhou 2010; Bates, Lu & Wang 2008; Wang 2012)

**Sources**: [Arnold 1998](https://doi.org/10.1007/978-3-662-12878-7), *Random Dynamical Systems*; [Kloeden & Rasmussen 2011](https://doi.org/10.1090/surv/176), *Nonautonomous Dynamical Systems*; [Wang 2012](https://doi.org/10.1016/j.jde.2012.05.015), *Sufficient and necessary criteria for existence of pullback attractors for non-compact random dynamical systems*; [Bates, Lu & Wang 2008](https://doi.org/10.1016/j.jde.2008.05.017), *Random attractors for stochastic reaction–diffusion equations on unbounded domains*; [Han, Shen & Zhou 2010](https://doi.org/10.1016/j.jde.2010.10.018), *Random attractors for stochastic lattice dynamical systems in weighted spaces*; [Kolmogorov & Tikhomirov 1961](https://doi.org/10.1090/trans2/017/10), *ε-entropy and ε-capacity of sets in functional spaces*


