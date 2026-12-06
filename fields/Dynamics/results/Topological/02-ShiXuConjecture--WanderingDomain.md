# Topological — ShiXuConjecture – WanderingDomain

Area `PaperLib.Dynamics.Topological` of DeepMind's PaperLib: 97 modules, 4,214 public theorems, 853 definitions. This file is part 2 of 2 (25 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ShiXuConjecture` | 12 | Quadratic Box-Separation Property and the Shi–Xu Question |
| `SmallBoundary` | 58 | Orbit Capacity and the Small Boundary Property |
| `StretchingAlongPaths` | 49 | Stretching Along the Paths, Planar Continuum Crossing, and Coin-Tossing Chaos |
| `SubsystemErgodic` | 10 | Unique Ergodicity and Weak Mixing Genericity on Subsystem Spaces |
| `SubsystemGenericity` | 11 | Topological Genericity ($G_\delta$) and Expansive Entropy Semicontinuity on Subsystem Spaces |
| `SubsystemSpace` | 80 | Hyperspace of Compact Invariant Subsystems, Total Transitivity, and Topological Weak Mixing |
| `SunDichotomy` | 22 | Sun's Zero-Entropy Classification and the Gluing-Orbit Auslander–Yorke Dichotomy |
| `TopologicalFoliation` | 48 | Topological Foliations, Intrinsic Plaque Leaf Topology, and Euclidean Leaves |
| `TopologicalShadowing` | 33 | Positive Continuous Functions and Topological Shadowing |
| `Transfinite/Attractors` | 59 | Transfinite Limit Sets, Attractors, Equicontinuity, and Sensitivity |
| `Transfinite/Basic` | 66 | Foundations for Transfinite Topological Dynamics |
| `Transfinite/Conjugacy` | 85 | Transfinite, Sequential, and Orbital Conjugacy |
| `Transfinite/ExtendedIteration` | 58 | Extended Transfinite Iterations and Ordinal Degrees |
| `Transfinite/Iteration` | 31 | Basic Transfinite Iterations and Composition Laws |
| `Transfinite/PerfectAttractors` | 50 | Minimal, Partial, Complete, and Perfect Transfinite Attractors |
| `Transfinite/Relations` | 75 | Transfinite Dynamical Relations, Recurrence, Shadowing, and Attractors |
| `Transfinite/System` | 71 | Transfinite Dynamical Systems, Cycles, and Regularity |
| `Transitivity` | 22 | Topological Transitivity, Mixing, Sensitivity, and Torus Rotations |
| `UnitaryLieSubgroups` | 16 | Closed Subgroups of Unitary Groups and One-Parameter Subgroups |
| `UnitaryQuaternionIntegration` | 9 | Symmetric-Power Integration of $\mathfrak{so}(3)$-Triples |
| `UnitaryQuaternionReps` | 8 | Unitary Representations of $\mathcal{U}(\mathbb{H})$: Equicontinuity and Section Lifting |
| `Unpredictable` | 64 | Poisson Stability and Unpredictability in Discrete and Continuous Time |
| `UnpredictableFilter` | 19 | Exponentially Filtered Unpredictable Functions and Expanding Horseshoe Coding |
| `UtzFinite` | 11 | Utz–Schwartzman Finiteness Theorem for Positively Expansive Homeomorphisms |
| `WanderingDomain` | 66 | Wandering Domains, Metric Contraction, and Historic Points |

### Quadratic Box-Separation Property and the Shi–Xu Question

`PaperLib.Dynamics.Topological.ShiXuConjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Topological/ShiXuConjecture.lean) · 12 public theorems · 2 definitions · 269 lines

This module formalizes the quadratic box-separation property `Dynamics.HasQuadraticBoxSeparation` for additive `(Fin k → ℤ)`-actions on pseudometric spaces, proves its finite-box witness characterization, Meyerovitch–Tsukamoto linear box-separation consequence, and metric expansivity implication on metric spaces, states the open quadratic expansive action question of Enhui Shi and Hui Xu (*A dynamical argument for a Ramsey property*, 2021, Question 3.1) as the canonical open-problem predicate `Dynamics.ShiXuQuadraticExpansiveQuestion`, and establishes positive and negative sharpness witnesses on `Bool` and `Set.Icc (0 : ℝ) 1`.

**Main definitions**

- `Dynamics.HasQuadraticBoxSeparation` (with `Dynamics.hasQuadraticBoxSeparation_def` and `Dynamics.hasQuadraticBoxSeparation_iff`): quadratic box-separation property with base `α > 1` over centered integer cubes `Dynamics.intBox k n`.
- `Dynamics.ShiXuQuadraticExpansiveQuestion` (with `Dynamics.shiXuQuadraticExpansiveQuestion_def` and `Dynamics.shiXuQuadraticExpansiveQuestion_iff`): open quadratic expansive action question of Shi and Xu (2021) asking whether a compact infinite-dimensional metric space admits a jointly continuous expansive `ℤ²`-action satisfying quadratic box separation.

**Main results**

- `Dynamics.hasQuadraticBoxSeparation_iff_exists`, `Dynamics.HasQuadraticBoxSeparation.one_lt`, `Dynamics.HasQuadraticBoxSeparation.exists_mem_intBox`: base-bound projection and pointwise `intBox` witness characterization.
- `Dynamics.HasQuadraticBoxSeparation.linear_of_one_le`, `Dynamics.HasQuadraticBoxSeparation.isExpansiveAddActionWith`, `Dynamics.HasQuadraticBoxSeparation.isExpansiveAddAction`: implication from quadratic box separation to linear box separation (`n ≥ 1`) and to metric expansivity with constant `1 / (5 * α)` on metric spaces.
- `Dynamics.hasQuadraticBoxSeparation_trivial_bool`, `Dynamics.not_hasQuadraticBoxSeparation_of_trivial_unitInterval`: positive discrete witness on `Bool` at `α = 2` and negative witness on `Set.Icc (0 : ℝ) 1`.

**Sources**: Engelking 1989, *General Topology*; Munkres 2000, *Topology*


### Orbit Capacity and the Small Boundary Property

`PaperLib.Dynamics.Topological.SmallBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Topological/SmallBoundary.lean) · 58 public theorems · 5 definitions · 908 lines

Flags: 2 formalization caveats

This module develops orbit capacity, small sets, the small boundary property (SBP) for discrete-time topological dynamical systems, and the Lindenstrauss–Weiss small-boundary partition of unity, all proved unconditionally under standard Lean axioms:

1. **Orbit capacity**: finite-time visitation sums `Dynamics.orbitCapSum`, uniform finite-time suprema `Dynamics.orbitCapSeq`, subadditivity `Dynamics.subadditive_orbitCapSeq`, asymptotic orbit capacity `Dynamics.orbitCap` defined via `Filter.limUnder` and identified with `⨅ n : ℕ+, orbitCapSeq T E n / n` via Fekete's lemma (`Subadditive.tendsto_lim`), basic bounds and finite subadditivity, and the uniform finite-time threshold equivalence `Dynamics.orbitCap_lt_iff_exists_forall_ge`.
2. **Small sets and the small boundary property**: `Dynamics.IsSmallSet`, closure under subsets, finite unions, and interior/closure frontiers, `Dynamics.HasSmallBoundaryProperty`, equivalence to open neighborhood bases (`Dynamics.hasSmallBoundaryProperty_iff_isOpen`), zero-dimensionality implying SBP (`Dynamics.HasSmallBoundaryProperty.of_zeroDimensional`), and examples on `Bool` (`Dynamics.hasSmallBoundaryProperty_id_bool`) and `[0, 1]` (`Dynamics.not_hasSmallBoundaryProperty_id_unitInterval`).
3. **Lindenstrauss–Weiss small-boundary partition of unity**: upper-semicontinuous open neighborhood shrinking for closed sets (`Dynamics.exists_isOpen_orbitCap_lt_of_isClosed`) and the existence of subordinate partitions of unity whose overlap-interior locus has arbitrarily small orbit capacity (`Dynamics.HasSmallBoundaryProperty.exists_partitionOfUnity` and `Dynamics.HasSmallBoundaryProperty.exists_partitionOfUnity_iterate_bound`).

**Main definitions**

- `Dynamics.orbitCapSum`: finite-time orbit visitation count $\sum_{i=0}^{n-1} \mathbf{1}_E(T^i x)$.
- `Dynamics.orbitCapSeq`: uniform finite-time visitation supremum $\sup_{x \in X} S_n(T, E, x)$.
- `Dynamics.orbitCap`: asymptotic orbit capacity $\mathrm{ocap}_T(E) = \lim_{n \to \infty} \sigma_n(T, E) / n$.
- `Dynamics.IsSmallSet`: predicate `orbitCap T E = 0` characterizing small subsets.
- `Dynamics.HasSmallBoundaryProperty`: the small boundary property (SBP) for a self-map $T : X \to X$ on a topological space $X$.

**Main results**

- `Dynamics.orbitCapSum_eq_sum_indicator`, `Dynamics.orbitCapSum_eq_sum_ite`, `Dynamics.orbitCapSum_zero`, `Dynamics.orbitCapSum_add`, `Dynamics.orbitCapSum_succ`, `Dynamics.orbitCapSum_nonneg`, `Dynamics.orbitCapSum_le`, `Dynamics.orbitCapSum_empty`, `Dynamics.orbitCapSum_univ`, `Dynamics.orbitCapSum_mono`, `Dynamics.orbitCapSum_union_le`: algebraic, monotonicity, and subadditivity laws for finite-time visitation sums.
- `Dynamics.subadditive_orbitCapSeq`, `Dynamics.tendsto_orbitCapSeq_div`, `Dynamics.orbitCap_eq_iInf`, `Dynamics.orbitCap_le_div`, `Dynamics.orbitCap_nonneg`, `Dynamics.orbitCap_le_one`, `Dynamics.orbitCap_empty`, `Dynamics.orbitCap_univ`, `Dynamics.orbitCap_mono`, `Dynamics.orbitCap_union_le`, `Dynamics.orbitCap_biUnion_finset_le`, `Dynamics.orbitCap_id_of_nonempty`, `Dynamics.orbitCap_lt_iff_exists_forall_ge`: Fekete limit characterization, bounds, subadditivity, and uniform finite-time threshold equivalence for orbit capacity.
- `Dynamics.isSmallSet_empty`, `Dynamics.isSmallSet_of_isEmpty`, `Dynamics.IsSmallSet.mono`, `Dynamics.IsSmallSet.union`, `Dynamics.IsSmallSet.biUnion_finset`, `Dynamics.IsSmallSet.frontier_interior`, `Dynamics.IsSmallSet.frontier_closure`: closure and frontier invariance of small sets.
- `Dynamics.hasSmallBoundaryProperty_iff_isOpen`, `Dynamics.HasSmallBoundaryProperty.of_zeroDimensionalSpace`, `Dynamics.HasSmallBoundaryProperty.of_zeroDimensional`, `Dynamics.hasSmallBoundaryProperty_id_bool`, `Dynamics.not_hasSmallBoundaryProperty_id_of_connectedSpace`, `Dynamics.not_hasSmallBoundaryProperty_id_unitInterval`: open-neighborhood characterization, zero-dimensional sufficiency, and discrete/connected examples for SBP.
- `Dynamics.exists_isOpen_orbitCap_lt_of_isClosed`, `Dynamics.HasSmallBoundaryProperty.exists_partitionOfUnity`, `Dynamics.HasSmallBoundaryProperty.exists_partitionOfUnity_iterate_bound`: upper semicontinuity of orbit capacity on closed sets and Lindenstrauss–Weiss small-boundary partitions of unity.

**Literature-linked results**

- *theorem, exact match* — Proves subadditive convergence of orbit capacity, SBP for zero-dimensional spaces, and the Lindenstrauss-Weiss small-boundary partition-of-unity theorem. (5 declarations; Lindenstrauss & Weiss 2000)

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; Engelking 1989, *General Topology*; [Lindenstrauss & Weiss 2000](https://doi.org/10.1007/bf02810577), *Mean topological dimension*


### Stretching Along the Paths, Planar Continuum Crossing, and Coin-Tossing Chaos

`PaperLib.Dynamics.Topological.StretchingAlongPaths` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Topological/StretchingAlongPaths.lean) · 49 public theorems · 20 definitions · 966 lines

This module develops the topological method of *stretching along the paths* (SAP) for discrete-time dynamical systems on topological and Hausdorff spaces, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Two-dimensional Bolzano--Miranda and planar continuum wall-crossing**: the two-dimensional Bolzano--Miranda theorem on `[0, 1]^2` and arbitrary rectangles `[a₁, b₁] × [a₂, b₂]`, deduced from Brouwer's fixed-point theorem (`TauCeti.brouwerFixedPoint_compactConvex`), together with the planar continuum wall-crossing theorem (`Dynamics.exists_continuum_crossing_of_bdy_avoid`) via Šura-Bura clopen separation and exact planar primal--dual grid crossing complementarity.
2. **Oriented topological rectangles (`Dynamics.OrientedRect`)**: injective continuous embeddings of `[0, 1]^2` into a topological space `X`, marked boundary sides (`leftSide`, `rightSide`, `boundaryMinus`), the opposite-side joining relation `JoinsSides`, the canonical Hausdorff homeomorphism `homeomorphUnitSquare : [0, 1]^2 ≃ₜ carrier`, and the canonical unit square `OrientedRect.unitSquare`.
3. **Stretching along the paths, composition, and fixed points**: single-branch (`Dynamics.StretchesAlongOn`, `Dynamics.StretchesAlong`) and multi-branch (`Dynamics.StretchesAlongMulti`) path-stretching relations, time-reversal symmetry, functorial composition on Hausdorff spaces (`Dynamics.stretchesAlongOn_comp`), and fixed-point existence (`Dynamics.exists_fixedPoint_of_stretchesAlongOn`).
4. **Symbolic coin-tossing chaos and Hénon horseshoe witness**: the coin-tossing chaos predicate `Dynamics.InducesCoinTossingChaos`, minimal-period periodic orbits, full two-sided itineraries and periodic orbits from multi-branch SAP (`Dynamics.inducesCoinTossingChaos_of_stretchesAlongMulti`), and the concrete quadratic Hénon horseshoe `Dynamics.henonHorseshoeHomeo` plus constant-map non-stretching sharpness witness.

**Main definitions**

- `Dynamics.OrientedRect`: oriented topological rectangle in `X` parametrizing `[0, 1]^2`.
- `Dynamics.OrientedRect.carrier`, `Dynamics.OrientedRect.leftSide`, `Dynamics.OrientedRect.rightSide`, `Dynamics.OrientedRect.boundaryMinus`, `Dynamics.OrientedRect.JoinsSides`, `Dynamics.OrientedRect.homeomorphUnitSquare`, `Dynamics.OrientedRect.unitSquare`: rectangle geometry and canonical unit square.
- `Dynamics.StretchesAlongOn`, `Dynamics.StretchesAlong`, `Dynamics.StretchesAlongMulti`: single- and multi-branch stretching along the paths relations.
- `Dynamics.InducesCoinTossingChaos`: symbolic coin-tossing chaos on `m ≥ 2` disjoint compact strips with arbitrary two-sided itineraries and periodic orbits of every period.
- `Dynamics.henonHorseshoeHomeo`, `Dynamics.henonHorseshoeStrip`: concrete quadratic Hénon-type planar homeomorphism and vertical horseshoe strips.

**Main results**

- `Dynamics.exists_zero_of_opposite_bdy_signs_unitSquare`, `Dynamics.exists_zero_of_opposite_bdy_signs_rect`: two-dimensional Bolzano--Miranda theorem.
- `Dynamics.exists_continuum_crossing_of_bdy_avoid`: planar continuum wall-crossing theorem.
- `Dynamics.stretchesAlongOn_of_left_to_right`, `Dynamics.stretchesAlongOn_comp`, `Dynamics.stretchesAlong_comp`, `Dynamics.stretchesAlong_comp_of_continuous`, `Dynamics.stretchesAlongMulti_comp_stretchesAlong`: SAP time-reversal and functorial composition.
- `Dynamics.exists_fixedPoint_of_stretchesAlongOn`, `Dynamics.exists_fixedPoint_of_stretchesAlong`: fixed-point theorem for self-stretching maps.
- `Dynamics.exists_minimalPeriod_of_inducesCoinTossingChaos`, `Dynamics.inducesCoinTossingChaos_of_stretchesAlongMulti`, `Dynamics.inducesCoinTossingChaos_comp_of_stretchesAlongMulti`: coin-tossing chaos from multi-branch SAP.
- `Dynamics.stretchesAlongMulti_henonHorseshoeHomeo`, `Dynamics.inducesCoinTossingChaos_henonHorseshoeHomeo`, `Dynamics.not_stretchesAlong_const_unitSquare`: concrete non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves the planar continuum-crossing lemma, coin-tossing chaos with periodic orbits of all periods from multi-strip SAP, and explicit Hénon horseshoe chaos. (5 declarations; Pascoletti, Pireddu & Zanolin 2007; Ruiz-Herrera & Zanolin 2012)

**Sources**: [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; Munkres 2000, *Topology*; [Pascoletti, Pireddu & Zanolin 2007](https://doi.org/10.14232/ejqtde.2007.7.14), *Multiple periodic solutions and complex dynamics for second order ODEs via linked twist maps*; [Ruiz-Herrera & Zanolin 2012](https://doi.org/10.1007/s10231-012-0271-0), *An example of chaotic dynamics in 3D systems via stretching along paths*


### Unique Ergodicity and Weak Mixing Genericity on Subsystem Spaces

`PaperLib.Dynamics.Topological.SubsystemErgodic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Topological/SubsystemErgodic.lean) · 10 public theorems · 1 definitions · 847 lines

This module develops the ergodic-theoretic descriptive ($G_\delta$) and weak-$*$ continuity results on the hyperspace `Dynamics.SubsystemSpace f` of compact invariant subsystems of a compact metric Borel homeomorphism $(X, f)$:

1. **Unique ergodicity $G_\delta$ and continuity of unique invariant measures**: `Dynamics.isGδ_uniquelyErgodicSubsystems` via Furstenberg–Oxtoby oscillation on a countable dense sequence in $C(X, \mathbb{R})$, the ambient pushforward `Dynamics.SubsystemSpace.uniqueInvariantMeasure`, and weak-$*$ continuity `Dynamics.continuous_uniqueInvariantMeasure` / `Dynamics.continuousOn_uniqueInvariantMeasure_uniquelyErgodicSubsystems`.
2. **Weak mixing $G_\delta$ and minimal weakly mixing criterion**: `Dynamics.isGδ_isWeaklyMixing_invariantProbabilityMeasure` via mean ergodic $L^1$ convergence on $X \times X$, the subsystem corollary `Dynamics.isGδ_weaklyMixingMeasureSubsystems`, and `Dynamics.isTopologicallyWeaklyMixing_of_mem_minimal_inter_weaklyMixingMeasure` (every minimal uniquely ergodic subsystem with a weakly mixing measure is topologically weakly mixing).

**Main declarations**

- `Dynamics.isGδ_uniquelyErgodicSubsystems`: $G_\delta$ property of `uniquelyErgodicSubsystems f`.
- `Dynamics.SubsystemSpace.uniqueInvariantMeasure`, `Dynamics.SubsystemSpace.coe_uniqueInvariantMeasure`, `Dynamics.SubsystemSpace.measurePreserving_uniqueInvariantMeasure`, `Dynamics.SubsystemSpace.uniqueInvariantMeasure_apply_self`: canonical ambient pushforward of the unique invariant probability measure of a uniquely ergodic subsystem.
- `Dynamics.continuous_uniqueInvariantMeasure`, `Dynamics.continuousOn_uniqueInvariantMeasure_uniquelyErgodicSubsystems`: weak-$*$ continuity of `Y ↦ μ_Y` on `uniquelyErgodicSubsystems f`.
- `Dynamics.isGδ_isWeaklyMixing_invariantProbabilityMeasure`: $G_\delta$ property of weakly mixing measures among `f`-invariant Borel probability measures.
- `Dynamics.isGδ_weaklyMixingMeasureSubsystems`: $G_\delta$ property of `weaklyMixingMeasureSubsystems f`.
- `Dynamics.isTopologicallyWeaklyMixing_of_mem_minimal_inter_weaklyMixingMeasure`, `Dynamics.minimal_inter_weaklyMixingMeasure_subset_topologicallyWeaklyMixing`: minimal uniquely ergodic weakly mixing subsystems are topologically weakly mixing.

**Literature-linked results**

- *theorem, close match* — Proves G_δ descriptiveness of uniquely ergodic and weakly mixing subsystems, weak-* continuity of the unique invariant measure map, and promotion of minimal uniquely ergodic weak mixing to topological weak mixing. (5 declarations; Sigmund 1970; Sigmund 1974; Glasner & Weiss 2006)

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Glasner & Weiss 2006](https://doi.org/10.1016/s1874-575x(06)80035-4), *On the Interplay between Measurable and Topological Dynamics*; [Sigmund 1970](https://doi.org/10.1007/bf01404606), *Generic properties of invariant measures for Axiom A-diffeomorphisms*; [Sigmund 1974](https://doi.org/10.1090/s0002-9947-1974-0352411-x), *On dynamical systems with the specification property*


### Topological Genericity ($G_\delta$) and Expansive Entropy Semicontinuity on Subsystem Spaces

`PaperLib.Dynamics.Topological.SubsystemGenericity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Topological/SubsystemGenericity.lean) · 11 public theorems · 0 definitions · 766 lines

This module establishes the topological descriptive ($G_\delta$) and entropy semicontinuity theorems on the hyperspace `Dynamics.SubsystemSpace f` of compact invariant subsystems of a self-homeomorphism $f : X \simeq_t X$:

1. **Clopen partitions of compact metric totally disconnected spaces**: `Dynamics.exists_clopen_partition_diam_lt` partitions any compact metric totally disconnected space into finitely many pairwise-disjoint clopen subsets of diameter strictly less than `ε`.
2. **Topological $G_\delta$ loci in `SubsystemSpace f`**: `Dynamics.isGδ_infiniteSubsystems`, `Dynamics.isGδ_transitiveSubsystems`, `Dynamics.isGδ_infiniteTransitiveSubsystems`, `Dynamics.isGδ_totallyTransitiveSubsystems`, `Dynamics.isGδ_infiniteTotallyTransitiveSubsystems`, `Dynamics.isGδ_minimalSubsystems`, and `Dynamics.isGδ_totallyDisconnectedSubsystems`.
3. **Upper semicontinuity of topological entropy for two-sided expansive homeomorphisms**: equality `Dynamics.coverEntropy_restrictHomeomorph_univ`, upper semicontinuity `Dynamics.upperSemicontinuous_coverEntropy_of_isTwoSidedExpansive`, and the zero-entropy $G_\delta$ corollary `Dynamics.isGδ_zeroEntropySubsystems_of_isTwoSidedExpansive`.

**Main declarations**

- `Dynamics.exists_clopen_partition_diam_lt`: finite pairwise-disjoint clopen partition of a compact metric totally disconnected space into sets of diameter `< ε`.
- `Dynamics.isGδ_infiniteSubsystems`, `Dynamics.isGδ_transitiveSubsystems`, `Dynamics.isGδ_infiniteTransitiveSubsystems`, `Dynamics.isGδ_totallyTransitiveSubsystems`, `Dynamics.isGδ_infiniteTotallyTransitiveSubsystems`, `Dynamics.isGδ_minimalSubsystems`, `Dynamics.isGδ_totallyDisconnectedSubsystems`.
- `Dynamics.coverEntropy_restrictHomeomorph_univ`, `Dynamics.upperSemicontinuous_coverEntropy_of_isTwoSidedExpansive`, `Dynamics.isGδ_zeroEntropySubsystems_of_isTwoSidedExpansive`.

**Literature-linked results**

- *theorem, close match* — Establishes G_δ descriptiveness of transitive, totally transitive, minimal, and totally disconnected loci in the hyperspace of subsystems together with upper semicontinuity of topological entropy under expansivity. (7 declarations; Akin, Auslander & Berg 1996; Glasner & Weiss 2006; Keynes & Robertson 1969)

**Sources**: [Akin 2010](https://doi.org/10.1090/gsm/001), *The General Topology of Dynamical Systems*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Akin, Auslander & Berg 1996](https://doi.org/10.1515/9783110889383.25), *When is a Transitive Map Chaotic?*; [Glasner & Weiss 2006](https://doi.org/10.1016/s1874-575x(06)80035-4), *On the Interplay between Measurable and Topological Dynamics*; [Keynes & Robertson 1969](https://doi.org/10.1007/bf01695625), *Generators for topological entropy and expansiveness*


### Hyperspace of Compact Invariant Subsystems, Total Transitivity, and Topological Weak Mixing

`PaperLib.Dynamics.Topological.SubsystemSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Topological/SubsystemSpace.lean) · 80 public theorems · 20 definitions · 1,133 lines

This module introduces the hyperspace `Dynamics.SubsystemSpace f` of nonempty compact $f$-invariant subsets of a topological space $X$ under a self-homeomorphism $f : X \simeq_t X$, equipped with the Vietoris / Hausdorff topology and metric, together with total transitivity, topological weak mixing, transitivity bridges for homeomorphisms, and the canonical families of dynamical subsystems:

1. **The subsystem hyperspace `Dynamics.SubsystemSpace f`**: compact nonempty subsets $Y \subseteq X$ satisfying $f(Y) = Y$, carrying `SetLike`, `PartialOrder`, `TopologicalSpace`, `UniformSpace`, `MetricSpace` (Hausdorff metric), `CompactSpace` (when $X$ is compact Hausdorff), and `CompleteSpace` (when $X$ is complete metric), together with restricted homeomorphisms `SubsystemSpace.restrictHomeomorph`, iterate inclusions `SubsystemSpace.iteratePow`, and functorial image/preimage maps `SubsystemSpace.map` and `SubsystemSpace.preimage` along continuous semiconjugacies.
2. **Total transitivity and topological weak mixing**: `Dynamics.IsTotallyTransitive` and `Dynamics.IsTopologicallyWeaklyMixing`, implications from topological mixing, and `[Nontrivial]` positive and negative witnesses on `ℕ → Bool` and `Bool`.
3. **Exact transitivity bridges for homeomorphisms**: strictly positive hitting-time equivalence on Hausdorff spaces (`Dynamics.isTopologicallyTransitive_iff_exists_pos`), Birkhoff point-transitivity equivalence (`Dynamics.isTopologicallyTransitive_iff_isPointTransitive`), and the dense $G_\delta$ characterization of totally transitive points (`Dynamics.isTotallyTransitive_iff_exists_totallyTransitivePoint`).
4. **Canonical subsets of `SubsystemSpace f`**: transitive, infinite, non-isolated, infinite transitive, totally transitive, infinite totally transitive, minimal, uniquely ergodic, zero-entropy, totally disconnected, weakly-mixing uniquely-ergodic, and topologically weakly mixing subsystems, with complete membership APIs.

**Main declarations**

- `Dynamics.SubsystemSpace`: hyperspace of nonempty compact $f$-invariant subsets of $X$.
- `Dynamics.SubsystemSpace.restrictHomeomorph`: restriction $Y \simeq_t Y$ of $f$ to a subsystem.
- `Dynamics.SubsystemSpace.top`: the full space as a subsystem of a nonempty compact space.
- `Dynamics.SubsystemSpace.map`, `Dynamics.SubsystemSpace.continuous_map`, `Dynamics.SubsystemSpace.preimage`, `Dynamics.SubsystemSpace.surjective_map_of_surjective`: factor map on subsystem spaces induced by a continuous semiconjugacy.
- `Dynamics.IsTotallyTransitive`, `Dynamics.IsTopologicallyWeaklyMixing`: total transitivity and topological weak mixing of discrete maps.
- `Dynamics.isTopologicallyTransitive_iff_exists_pos`, `Dynamics.isTopologicallyTransitive_iff_isPointTransitive`, `Dynamics.isTotallyTransitive_iff_exists_totallyTransitivePoint`: exact transitivity bridges.
- `Dynamics.transitiveSubsystems`, `Dynamics.infiniteSubsystems`, `Dynamics.nonIsolatedSubsystems`, `Dynamics.infiniteTransitiveSubsystems`, `Dynamics.totallyTransitiveSubsystems`, `Dynamics.infiniteTotallyTransitiveSubsystems`, `Dynamics.minimalSubsystems`, `Dynamics.uniquelyErgodicSubsystems`, `Dynamics.zeroEntropySubsystems`, `Dynamics.totallyDisconnectedSubsystems`, `Dynamics.weaklyMixingMeasureSubsystems`, `Dynamics.topologicallyWeaklyMixingSubsystems`: canonical dynamical loci in `SubsystemSpace f`.

**Literature-linked results**

- *theorem, close match* — Proves closedness of K_f(X) inside NonemptyCompacts X and Baire-category point-transitivity characterizations of transitivity and total transitivity. (5 declarations; Akin 2010; Glasner & Weiss 2006; Akin, Auslander & Berg 1996)

**Sources**: [Akin 2010](https://doi.org/10.1090/gsm/001), *The General Topology of Dynamical Systems*; Engelking 1989, *General Topology*; [Glasner & Weiss 2006](https://doi.org/10.1016/s1874-575x(06)80035-4), *On the Interplay between Measurable and Topological Dynamics*; [Akin, Auslander & Berg 1996](https://doi.org/10.1515/9783110889383.25), *When is a Transitive Map Chaotic?*


### Sun's Zero-Entropy Classification and the Gluing-Orbit Auslander–Yorke Dichotomy

`PaperLib.Dynamics.Topological.SunDichotomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Topological/SunDichotomy.lean) · 22 public theorems · 0 definitions · 943 lines

This module formalizes Sun's zero-entropy classification theorem (2020) and the positive-entropy sensitivity and Auslander–Yorke dichotomy for continuous maps with the gluing-orbit property on compact metric spaces:

1. **Sun's non-rigidity separation lemma** (`exists_pos_dist_iterate_gt_of_not_isUniformlyRigid`): if a continuous map $f : X \to X$ on a pseudometric space fails uniform rigidity, some $\gamma > 0$ separates every transitive point $p$ from every forward shift $f^m(p)$ ($m \ge 1$) along some iterate $\tau \in \mathbb{N}$.
2. **Transitive non-rigid sensitivity and minimal Auslander–Yorke dichotomy** (`IsTopologicallyTransitive.isSensitive_of_not_isUniformlyRigid`, `IsMinimalMap.equicontinuous_or_isSensitive`, `IsTopologicallyTransitive.isMinimalMap_of_equicontinuous`).
3. **Sun's zero-entropy equivalence** (`HasGluingOrbit.zero_entropy_tfae` and its six pairwise `↔` corollaries): on a nonempty compact metric space, zero Bowen–Dinaburg topological entropy (`Dynamics.coverEntropy f Set.univ = 0`), minimality, equicontinuity, and uniform rigidity are all equivalent under `Dynamics.HasGluingOrbit`.
4. **Positive-entropy sensitivity and gluing-orbit Auslander–Yorke dichotomy** (`HasGluingOrbit.isSensitive_of_pos_coverEntropy`, `HasGluingOrbit.minimal_and_equicontinuous_or_isSensitive`, `HasGluingOrbit.dichotomy_of_nonempty`, `HasGluingOrbit.isSensitive_iff_pos_coverEntropy`, `HasGluingOrbit.isSensitive_iff_not_minimal_and_equicontinuous`, `not_isMinimalMap_and_equicontinuous_and_isSensitive`).
5. **Concrete `[Nontrivial]` witnesses**: $x \mapsto x + 1$ on $\mathrm{ZMod}\,3$ (zero-entropy minimal equicontinuous branch) and `Dynamics.twoSidedShift Bool` on `ℤ → Bool` (positive-entropy sensitive branch).

**Main declarations**

- `Dynamics.exists_pos_dist_iterate_gt_of_not_isUniformlyRigid`, `Dynamics.IsTopologicallyTransitive.isSensitive_of_not_isUniformlyRigid`, `Dynamics.IsMinimalMap.equicontinuous_or_isSensitive`, `Dynamics.IsTopologicallyTransitive.isMinimalMap_of_equicontinuous`.
- `Dynamics.HasGluingOrbit.zero_entropy_tfae`, `Dynamics.HasGluingOrbit.coverEntropy_eq_zero_iff_isMinimalMap`, `Dynamics.HasGluingOrbit.coverEntropy_eq_zero_iff_equicontinuous`, `Dynamics.HasGluingOrbit.coverEntropy_eq_zero_iff_isUniformlyRigid`, `Dynamics.HasGluingOrbit.isMinimalMap_iff_equicontinuous`, `Dynamics.HasGluingOrbit.isMinimalMap_iff_isUniformlyRigid`, `Dynamics.HasGluingOrbit.equicontinuous_iff_isUniformlyRigid`.
- `Dynamics.HasGluingOrbit.isSensitive_of_pos_coverEntropy`, `Dynamics.HasGluingOrbit.minimal_and_equicontinuous_or_isSensitive`, `Dynamics.HasGluingOrbit.dichotomy_of_nonempty`, `Dynamics.HasGluingOrbit.isSensitive_iff_pos_coverEntropy`, `Dynamics.HasGluingOrbit.isSensitive_iff_not_minimal_and_equicontinuous`, `Dynamics.not_isMinimalMap_and_equicontinuous_and_isSensitive`.
- `Dynamics.zero_entropy_dichotomy_add_one_zmod_three`, `Dynamics.hasGluingOrbit_twoSidedShift_bool`, `Dynamics.pos_coverEntropy_and_isSensitive_twoSidedShift_bool`, `Dynamics.exists_nontrivial_hasGluingOrbit_zero_coverEntropy`, `Dynamics.exists_nontrivial_hasGluingOrbit_pos_coverEntropy`.

**Literature-linked results**

- *theorem, exact match* — Formalizes the Auslander-Yorke minimal sensitivity dichotomy and Sun's (2020) theorem classifying zero-entropy systems with the gluing-orbit property as minimal, equicontinuous, and uniformly rigid. (5 declarations; Sun 2020; Auslander & Yorke 1980; Bomfim & Varandas 2019; Akin, Auslander & Berg 1996)

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Akin 2010](https://doi.org/10.1090/gsm/001), *The General Topology of Dynamical Systems*; [Sun 2020](https://doi.org/10.1016/j.aim.2020.107294), *Zero-entropy dynamical systems with the gluing orbit property*; [Auslander & Yorke 1980](https://doi.org/10.2748/tmj/1178229634), *Interval maps, factors of maps, and chaos*; [Bomfim & Varandas 2019](https://doi.org/10.1016/j.jde.2019.01.010), *The gluing orbit property, uniform hyperbolicity and large deviations principles for semiflows*; [Akin, Auslander & Berg 1996](https://doi.org/10.1515/9783110889383.25), *When is a Transitive Map Chaotic?*


### Topological Foliations, Intrinsic Plaque Leaf Topology, and Euclidean Leaves

`PaperLib.Dynamics.Topological.TopologicalFoliation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Topological/TopologicalFoliation.lean) · 48 public theorems · 9 definitions · 878 lines

This module develops $C^0$ topological foliations of split $(r, u)$, their intrinsic plaque leaf topology generated by chart plaques, codimension-one Euclidean foliations, and the stable and unstable foliations of homeomorphisms with uniform local product structure on compact metric spaces. Using Morton Brown's monotone open-cell union theorem, we prove that every global stable leaf (and dually every global unstable leaf) equipped with its intrinsic plaque leaf topology is homeomorphic to Euclidean space.

**Main declarations**

- `Dynamics.plaqueLeafBasis`, `Dynamics.plaqueLeafTopology`, `Dynamics.IsFoliationAtlas`, `Dynamics.IsTopologicalFoliationOfSplit`, `Dynamics.AdmitsCodimOneEuclideanFoliation`: $C^0$ foliation atlases, topological foliations, intrinsic plaque leaf topologies, and codimension-one Euclidean foliations.
- `Dynamics.IsFoliationAtlas.isTopologicalBasis_plaqueLeafBasis`, `Dynamics.IsFoliationAtlas.isOpen_plaque_preimage`, `Dynamics.IsFoliationAtlas.isOpenEmbedding_plaqueMap`, `Dynamics.IsFoliationAtlas.nonempty_homeomorph_plaque`, `Dynamics.IsFoliationAtlas.continuous_subtypeVal_plaqueLeafTopology`, `Dynamics.IsFoliationAtlas.plaqueLeafTopology_le_subtype`, `Dynamics.IsFoliationAtlas.t2Space_plaqueLeafTopology`, `Dynamics.IsFoliationAtlas.map_homeomorph`, `Dynamics.AdmitsCodimOneEuclideanFoliation.of_homeomorph`, `Dynamics.admitsCodimOneEuclideanFoliation_iff_of_homeomorph`: plaque-topology basis, Euclidean plaque charts, subspace comparison, Hausdorff separation, and homeomorphism invariance.
- `Dynamics.stableFoliationAtlas`, `Dynamics.unstableFoliationAtlas`, `Dynamics.HasUniformLocalProductSplit.isFoliationAtlas_stableFoliationAtlas`, `Dynamics.HasUniformLocalProductSplit.isTopologicalFoliationOfSplit_stableSet`, `Dynamics.HasUniformLocalProductSplit.continuous_zpow_stableLeaf`, `Dynamics.HasUniformLocalProductSplit.zpowStableLeafHomeomorph`, `Dynamics.HasUniformLocalProductSplit.nonempty_homeomorph_euclideanSpace_stableLeaf`, `Dynamics.HasUniformLocalProductSplit.isFoliationAtlas_unstableFoliationAtlas`, `Dynamics.HasUniformLocalProductSplit.isTopologicalFoliationOfSplit_unstableSet`, `Dynamics.HasUniformLocalProductSplit.nonempty_homeomorph_euclideanSpace_unstableLeaf`, `Dynamics.HasUniformLocalProductIndex.admitsCodimOneEuclideanFoliation`, `Dynamics.HasUniformLocalProductIndex.admitsCodimOneEuclideanFoliation_of_one`: stable and unstable foliation atlases, Euclidean leaves, and codimension-one corollaries.
- Concrete nontrivial positive and negative witnesses on Euclidean products, Arnold's cat map on `EuclideanTorus 2`, `Bool`, and `Homeomorph.refl`.

**Literature-linked results**

- *theorem, close match* — Establishes Hausdorff plaque leaf topology properties and Euclidean leaf homeomorphisms for uniform local-product and hyperbolic toral foliations. (4 declarations; Moerdijk & Mrčun 2003; Aoki & Hiraide 1994; Brown 1961)

**Sources**: [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*; [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Brown 1961](https://doi.org/10.1090/s0002-9939-1961-0126835-6), *The Monotone Union of Open n-Cells is an Open n-Cell*


### Positive Continuous Functions and Topological Shadowing

`PaperLib.Dynamics.Topological.TopologicalShadowing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Topological/TopologicalShadowing.lean) · 33 public theorems · 17 definitions · 793 lines

This module develops positive continuous functions $C^+(X) = \{f \in C(X, \mathbb{R}) \mid \forall x, f(x) > 0\}$, bounded positive Tietze extensions on normal topological spaces, two-sided and positive topological shadowing for dynamical systems on metric and pseudometric spaces, Lipeomorphism conjugacy invariance, inverse symmetry, and the equivalence between topological shadowing and topological positive shadowing on locally compact metric spaces:

1. **Positive continuous maps (`Dynamics.PositiveContinuousMap`)**: bundled continuous functions $X \to \mathbb{R}$ taking strictly positive values everywhere, equipped with `FunLike`, `ContinuousMapClass`, `@[ext]`, constants, pointwise `min`/`max`, scalar division, precomposition with continuous maps, subspace restriction, and bounded Tietze extension from closed subsets of normal spaces.
2. **Topological shadowing and positive topological shadowing (`Dynamics.HasTopologicalShadowing`, `Dynamics.HasTopologicalPositiveShadowing`)**: $\delta$-pseudo-orbits, $\delta$-shadowing, positive $\delta$-pseudo-orbits, positive $\delta$-shadowing, and Lipeomorphism conjugacies (`Dynamics.IsLipeomorphism`).
3. **Rescaling, inverse symmetry, and local-compactness equivalence**: continuous rescaling `Dynamics.exists_posContinuousMap_dist_map_lt`, `Dynamics.exists_posContinuousMap_lt_sInf_ball`, and `Dynamics.exists_posContinuousMap_dist_lt`, inverse symmetry `Dynamics.hasTopologicalShadowing_symm_iff`, Lipeomorphism conjugacy invariance `Dynamics.hasTopologicalShadowing_conj_iff_of_isLipeomorphism`, and the equivalence `Dynamics.hasTopologicalShadowing_iff_hasTopologicalPositiveShadowing` on locally compact metric spaces.

**Main declarations**

- `Dynamics.PositiveContinuousMap`: continuous strictly positive real-valued functions on a topological space `X`, with `exists_bounded_extension_of_isClosed`.
- `Dynamics.IsTopologicalPseudoOrbit`, `Dynamics.TopologicalShadows`, `Dynamics.HasTopologicalShadowing`: two-sided $\delta$-pseudo-orbits, $\delta$-shadowing, and the topological shadowing property for bijective maps `X ≃ X`.
- `Dynamics.IsPositiveTopologicalPseudoOrbit`, `Dynamics.PositiveTopologicalShadows`, `Dynamics.HasTopologicalPositiveShadowing`: positive $\delta$-pseudo-orbits, positive $\delta$-shadowing, and the topological positive shadowing property for self-maps `X → X`.
- `Dynamics.IsLipeomorphism`: bijective maps with Lipschitz forward and inverse maps.
- `Dynamics.exists_posContinuousMap_lt_sInf_ball`, `Dynamics.exists_posContinuousMap_dist_lt`: continuous rescaling tolerances in $C^+(X)$.
- `Dynamics.hasTopologicalShadowing_iff_hasTopologicalPositiveShadowing`: equivalence of topological shadowing and topological positive shadowing on locally compact metric spaces.
- `Dynamics.hasTopologicalShadowing_symm_iff`, `Dynamics.hasTopologicalShadowing_conj_iff_of_isLipeomorphism`: inverse symmetry and Lipeomorphism conjugacy invariance of topological shadowing.

**Literature-linked results**

- *theorem, close match* — Proves bounded positive Tietze extension, Lipeomorphism conjugacy and inversion invariance, and equivalence of two-sided and positive topological shadowing on locally compact metric spaces. (4 declarations; Ahmadi, Wu & Chen 2020; Das & Das 2017; Munkres 2000)

**Sources**: [Palmer 2000](https://doi.org/10.1007/978-1-4757-3210-8), *Shadowing in Dynamical Systems*; Engelking 1989, *General Topology*; [Ahmadi, Wu & Chen 2020](https://doi.org/10.1016/j.topol.2020.107153), *Topological chain and shadowing properties of dynamical systems on uniform spaces*; [Das & Das 2017](https://doi.org/10.1007/s10883-017-9388-1), *Various Types of Shadowing and Specification on Uniform Spaces*; Munkres 2000, *Topology*


### Transfinite Limit Sets, Attractors, Equicontinuity, and Sensitivity

`PaperLib.Dynamics.Topological.Transfinite.Attractors` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Topological/Transfinite/Attractors.lean) · 59 public theorems · 15 definitions · 765 lines

This module develops proper and extended transfinite limit sets (`properLimit`, `extendedLimit`), inward and uniformly inward sets (`IsLambdaInward`, `IsUniformlyLambdaInward`), proper and extended transfinite attractors and their basins, `μ`-attracting sets, and `μ`-equicontinuity and `μ`-sensitivity (`IsSensitiveStar`, `IsLambdaSensitive`).

**Main declarations**

- `Dynamics.properLimit`, `Dynamics.extendedLimit`: proper and extended transfinite limit sets.
- `Dynamics.IsLambdaInward`, `Dynamics.IsUniformlyLambdaInward`, `Dynamics.IsProperLambdaAttractor`, `Dynamics.IsExtendedLambdaAttractor`, `Dynamics.IsUniformProperLambdaAttractor`, `Dynamics.IsUniformExtendedLambdaAttractor`, `Dynamics.attractorBasin`, `Dynamics.extendedBasin`, `Dynamics.IsLambdaAttracting`: inward sets, transfinite attractors, and basins.
- `Dynamics.IsLambdaEquicontinuousAt`, `Dynamics.transfiniteEquicontinuousSet`, `Dynamics.IsSensitiveStar`, `Dynamics.IsLambdaSensitive`: equicontinuity and sensitivity.

**Literature-linked results**

- *theorem, related* — Establishes closedness of proper/extended transfinite limit sets, basin attraction for uniform proper attractors, and mutual exclusion of μ-equicontinuity and μ-sensitivity. (5 declarations; Akin 2010; Conley 1978)

**Sources**: [Akin 2010](https://doi.org/10.1090/gsm/001), *The General Topology of Dynamical Systems*; [Conley 1978](https://doi.org/10.1090/cbms/038), *Isolated Invariant Sets and the Morse Index*; [Glasner & Weiss 1993](https://doi.org/10.1088/0951-7715/6/6/014), *Sensitive dependence on initial conditions*


### Foundations for Transfinite Topological Dynamics

`PaperLib.Dynamics.Topological.Transfinite.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Topological/Transfinite/Basic.lean) · 66 public theorems · 11 definitions · 693 lines

Flags: 1 formalization caveat

This module develops basic concepts for sequences of self-maps $(f_n)_{n \in \mathbb{N}}$ on a space $X$ converging finitely to a map $f \colon X \to X$:

1. **Finite convergence and equicontinuity**: `Dynamics.IsFinitelyConvergent` ($\forall x,\, \exists N,\, \forall n > N,\, f_n(x) = f(x)$), finite-iterate convergence, and asymptotic equicontinuity predicates `Dynamics.IsSeqEquicontinuousAt` and `Dynamics.IsStronglySeqEquicontinuousAt`.
2. **Orbits and asymptotic hitting order**: positive forward orbits `Dynamics.mapOrbit`, two-sided bijection orbits `Dynamics.fullOrbit`, all-index orbit union `Dynamics.allOrbits`, set-theoretic limit-inferior orbit `Dynamics.asymptoticOrbit`, and strict hitting-time orders `Dynamics.orbitLt`, `Dynamics.asymptoticLt`, and `Dynamics.asymptoticLe`, together with countability and strict-order proofs.
3. **Extended-real set distance**: `Dynamics.setInfEDist` via `Metric.infEDist`, handling empty sets as $\infty$ without truncated defaults.
4. **Concrete separation witnesses**: an explicit finitely convergent sequence on $[0, 1]$ witnessing strict inclusion of the limit-map orbit inside the asymptotic orbit and strict asymptotic ordering above every finite iterate.

**Main declarations**

- `Dynamics.IsFinitelyConvergent`, `Dynamics.IsFinitelyConvergent.iterate`: pointwise finite convergence and closure under finite iteration.
- `Dynamics.mapOrbit`, `Dynamics.fullOrbit`, `Dynamics.allOrbits`, `Dynamics.asymptoticOrbit`: positive orbits, bi-infinite orbits, union of approximant orbits, and limit-inferior orbits.
- `Dynamics.orbitLt`, `Dynamics.asymptoticLt`, `Dynamics.asymptoticLe`: finite and asymptotic first-hitting orders, with `Dynamics.isStrictOrder_orbitLt` and `Dynamics.isStrictOrder_asymptoticLt`.
- `Dynamics.setInfEDist`: extended-real distance between subsets of a pseudo-emetric space.
- `Dynamics.IsSeqEquicontinuousAt`, `Dynamics.IsStronglySeqEquicontinuousAt`: sequential equicontinuity at a point.
- `Dynamics.exists_isFinitelyConvergent_strict_asymptoticOrbit_Icc`: non-trivial witness on `Set.Icc (0 : ℝ) 1`.

**Literature-linked results**

- *theorem, related* — Proves finite-iterate closure of finite convergence, orbit countability, symmetry and monotonicity of setInfEDist, and strict asymptotic-orbit separation on [0, 1]. (5 declarations; Akin 2010; Engelking 1989)

**Sources**: [Akin 2010](https://doi.org/10.1090/gsm/001), *The General Topology of Dynamical Systems*; Engelking 1989, *General Topology*; [Gottschalk & Hedlund 1955](https://doi.org/10.1090/coll/036), *Topological Dynamics*


### Transfinite, Sequential, and Orbital Conjugacy

`PaperLib.Dynamics.Topological.Transfinite.Conjugacy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Topological/Transfinite/Conjugacy.lean) · 85 public theorems · 15 definitions · 958 lines

This module develops conjugacy notions for transfinite dynamical systems `(X, (fₙ), f)` on a space `X` and proves their equivalence and preservation properties under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Transfinite `μ`-conjugacy and complete conjugacy**: `Dynamics.IsLambdaConjugacyEquiv`, `Dynamics.IsLambdaConjugate`, `Dynamics.IsTopLambdaConjugacy`, `Dynamics.IsTopLambdaConjugate`, `Dynamics.IsCompletelyConjugate`, and `Dynamics.IsTopCompletelyConjugate`.
2. **Sequential conjugacy**: `Dynamics.IsSeqConjugacyEquiv`, `Dynamics.IsSeqConjugate`, `Dynamics.IsTopSeqConjugacy`, and `Dynamics.IsTopSeqConjugate`, together with propagation of sequential conjugacy to transfinite iterates, ordinal degrees, and complete conjugacy under finite convergence.
3. **Orbital extended distance and convergence**: `Dynamics.orbitalEDist` and `Dynamics.IsOrbitallyConvergent`, establishing extended metric axioms, stabilization for finite sequences, and pointwise convergence of all finite iterates.
4. **Concrete `[0, 1]` and `[0, 2]` witnesses**: constant-map conjugacies, a non-finite orbitally convergent scaling conjugacy between `[0, 1]` and `[0, 2]`, and a negative witness separating the identity and constant-`0` systems on `[0, 1]`.

**Main definitions**

- `Dynamics.IsLambdaConjugacyEquiv`, `Dynamics.IsLambdaConjugate`: bijective `μ`-conjugacy up to ordinal `μ`.
- `Dynamics.IsTopLambdaConjugacy`, `Dynamics.IsTopLambdaConjugate`: topological `μ`-conjugacy via a homeomorphism.
- `Dynamics.IsCompletelyConjugate`, `Dynamics.IsTopCompletelyConjugate`: conjugacy at a shared system ordinal degree `μ ≤ ω₁`.
- `Dynamics.IsSeqConjugacyEquiv`, `Dynamics.IsSeqConjugate`, `Dynamics.IsTopSeqConjugacy`, `Dynamics.IsTopSeqConjugate`: bijective and topological sequential conjugacies along `seqX` and `seqY`.
- `Dynamics.orbitalEDist`, `Dynamics.IsOrbitallyConvergent`: orbital extended distance `⨆ k x, edist (f^[k] x) (g^[k] x)` and orbital convergence `orbitalEDist (seq n) f → 0`.

**Main results**

- `Dynamics.isLambdaConjugacyEquiv_iff_optionMap`, `Dynamics.isLambdaConjugacyEquiv_omega0_iff`, `Dynamics.isTopLambdaConjugacy_omega0_iff`, `Dynamics.isTopLambdaConjugate_omega0_iff`: characterizations of `μ`-conjugacy and specialization at `ω` to classical conjugacy under finite convergence.
- `Dynamics.IsSeqConjugacyEquiv.isLambdaConjugacyEquiv`, `Dynamics.IsSeqConjugacyEquiv.pointDegree_eq`, `Dynamics.IsSeqConjugacyEquiv.systemDegree_eq`, `Dynamics.IsTopSeqConjugate.isTopCompletelyConjugate`: propagation of sequential conjugacy to transfinite iterates, ordinal degrees, and complete conjugacy.
- `Dynamics.orbitalEDist_eq_zero_iff`, `Dynamics.IsFiniteTransfiniteSeq.isOrbitallyConvergent`, `Dynamics.IsOrbitallyConvergent.tendsto_iterate`: metric separation, stabilization, and pointwise iterate convergence.
- `Dynamics.exists_isTopSeqConjugate_scaling_Icc`, `Dynamics.exists_not_isTopLambdaConjugate_Icc`: positive and negative interval witnesses.

**Literature-linked results**

- *theorem, related* — Establishes equivalence-relation laws and iterate intertwining for transfinite and sequential conjugacies together with interval witnesses. (5 declarations; Akin 2010; Gottschalk & Hedlund 1955)

**Sources**: [Akin 2010](https://doi.org/10.1090/gsm/001), *The General Topology of Dynamical Systems*; [Gottschalk & Hedlund 1955](https://doi.org/10.1090/coll/036), *Topological Dynamics*


### Extended Transfinite Iterations and Ordinal Degrees

`PaperLib.Dynamics.Topological.Transfinite.ExtendedIteration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Topological/Transfinite/ExtendedIteration.lean) · 58 public theorems · 10 definitions · 1,122 lines

Flags: 1 formalization caveat

This module defines the full composition closure of basic transfinite iterations `{f}^β(x)` for a finitely convergent sequence of self-maps `(f_n) → f`, establishes uniqueness, prefix-orbit equivalence with basic iterations, and periodic vanishing, and develops the ordinal degree `D(x)` together with domain and image/preimage operators.

**Main declarations**

- `Dynamics.HasTransfiniteIterate`, `Dynamics.transfiniteIterate`: extended transfinite iterates.
- `Dynamics.transfiniteOrbitPrefix`, `Dynamics.transfiniteOrbit`, `Dynamics.transfiniteDomain`, `Dynamics.transfiniteImage`, `Dynamics.transfinitePreimage`, `Dynamics.IsBetaSaturated`: transfinite orbits, domain sets `X^μ`, image/preimage operators, and saturation.
- `Dynamics.transfiniteOrbitPrefix_eq_basicOrbitPrefix`, `Dynamics.transfiniteOrbit_eq_basicOrbit`, `Dynamics.transfiniteIterate_eq_none_of_finite_mapOrbit`: orbit and periodic characterizations.
- `Dynamics.pointDegree`, `Dynamics.omega0_le_pointDegree`, `Dynamics.pointDegree_lt_omega_one`, `Dynamics.isSuccLimit_pointDegree`: ordinal degree properties.

**Literature-linked results**

- *theorem, related* — Proves uniqueness and countable-ordinal boundedness (&lt; ω₁) of extended transfinite iterates and shows that every pointwise ordinal degree is a countable limit ordinal ≥ ω₀. (5 declarations; Akin 2010; Engelking 1989)

**Sources**: [Akin 2010](https://doi.org/10.1090/gsm/001), *The General Topology of Dynamical Systems*; Engelking 1989, *General Topology*


### Basic Transfinite Iterations and Composition Laws

`PaperLib.Dynamics.Topological.Transfinite.Iteration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Topological/Transfinite/Iteration.lean) · 31 public theorems · 6 definitions · 976 lines

Flags: 1 formalization caveat

This module constructs basic transfinite iterations `[f]^β(x)` for finitely convergent sequences of self-maps $(f_n)_{n \in \mathbb{N}} \to f$ on a type $X$, together with basic prefix orbits and the splitting and additive composition laws.

**Main declarations**

- `Dynamics.IsNextBasicIterate`, `Dynamics.basicIterate`, `Dynamics.basicOrbitPrefix`, `Dynamics.basicOrbit`: basic transfinite iterations $[f]^\beta(x)$ and basic orbits.
- `Dynamics.asymptoticOrbit_subset_of_basicIterate`, `Dynamics.asymptoticOrbit_diff_subset_basicOrbitPrefix`, `Dynamics.basicIterate_succ_eq_some`, `Dynamics.basicIterate_split`, `Dynamics.basicIterate_add_isSome_iff`, `Dynamics.basicIterate_add_eq`: inclusion, successor, splitting, and additive composition laws.

**Literature-linked results**

- *theorem, related* — Establishes uniqueness, countable-ordinal vanishing at ω₁, ordinal splitting, and additive composition laws for basic transfinite iterates. (5 declarations; Akin 2010; Engelking 1989)

**Sources**: [Akin 2010](https://doi.org/10.1090/gsm/001), *The General Topology of Dynamical Systems*; Engelking 1989, *General Topology*


### Minimal, Partial, Complete, and Perfect Transfinite Attractors

`PaperLib.Dynamics.Topological.Transfinite.PerfectAttractors` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Topological/Transfinite/PerfectAttractors.lean) · 50 public theorems · 10 definitions · 1,042 lines

This module develops minimal proper $\mu$-attractors (`Dynamics.IsMinimalProperAttractor`), partial attractors (`Dynamics.partialAttractor`), completely $\mu$-inward sets and complete $\mu$-attractors (`Dynamics.IsCompletelyLambdaInward`, `Dynamics.IsCompleteLambdaAttractor`), algebraically closed ordinals and attractors (`Dynamics.IsAlgebraicallyClosedOrdinal`, `Dynamics.IsAlgebraicallyClosedAttractor`), almost perfect and perfect attractors (`Dynamics.IsAlmostPerfectAttractor`, `Dynamics.IsPerfectAttractor`), $\mu$-reachability (`Dynamics.IsLambdaReachable`), $\mu$-stability (`Dynamics.IsLambdaStable`), and concrete witnesses on $[0, 1]$.

**Main declarations**

- `Dynamics.IsMinimalProperAttractor`, `Dynamics.partialAttractor`: minimal proper attractors and partial attractors.
- `Dynamics.IsCompletelyLambdaInward`, `Dynamics.IsCompleteLambdaAttractor`: completely inward sets and complete transfinite attractors.
- `Dynamics.IsAlgebraicallyClosedOrdinal`, `Dynamics.IsAlgebraicallyClosedAttractor`, `Dynamics.IsAlmostPerfectAttractor`, `Dynamics.IsPerfectAttractor`: algebraically closed, almost perfect, and perfect transfinite attractors.
- `Dynamics.IsLambdaReachable`, `Dynamics.IsLambdaStable`: reachability criterion for perfectness and $\omega$-stability of uniform extended and complete $\omega$-attractors.
- `Dynamics.exists_complete_perfect_omega0_attractor_Icc`, `Dynamics.exists_uniformProper_omega0_attractor_nontrivial_Icc`, `Dynamics.exists_isSensitiveStar_and_isLambdaSensitive_Icc`: concrete interval witnesses.

**Literature-linked results**

- *theorem, related* — Proves intersection representations of complete attractors, equivalence of algebraically closed and additively principal ordinals, and ω₀-stability of complete attractors. (5 declarations; Akin 2010; Conley 1978)

**Sources**: [Akin 2010](https://doi.org/10.1090/gsm/001), *The General Topology of Dynamical Systems*; [Conley 1978](https://doi.org/10.1090/cbms/038), *Isolated Invariant Sets and the Morse Index*


### Transfinite Dynamical Relations, Recurrence, Shadowing, and Attractors

`PaperLib.Dynamics.Topological.Transfinite.Relations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Topological/Transfinite/Relations.lean) · 75 public theorems · 29 definitions · 982 lines

This module develops Akin-style dynamical relations and shadowing for transfinite topological dynamical systems generated by a sequence of self-maps `(f_n)` and a limit map `f : X → X`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Dynamics.relImage`, `Dynamics.relDiagonal`, `Dynamics.IsRelInvariant`: post-image, diagonal, and invariance of subsets under a binary relation `R : Set (X × X)`.
- `Dynamics.lambdaOrbitRel`, `Dynamics.lambdaRecurrenceRel`, `Dynamics.lambdaNonwanderingRel`, `Dynamics.EpsilonLambdaChain`, `Dynamics.lambdaChainRel`: the transfinite orbit (`μ{H}`), recurrence (`μ{R}`), nonwandering (`μ{N}`), `(ε, μ)`-chain, and chain-recurrence (`μ{C}`) relations for an ordinal `μ`.
- `Dynamics.totalOrbitRel`, `Dynamics.totalRecurrenceRel`, `Dynamics.totalNonwanderingRel`, `Dynamics.totalChainRel`: total unions (`{H}`, `{R}`, `{N}`, `{C}`) over limit ordinals `μ ≤ ω₁`.
- `Dynamics.IsProperlyLambdaRecurrent`, `Dynamics.IsStrictlyLambdaRecurrent`: proper and strict `μ`-recurrence predicates.
- `Dynamics.IsLambdaMinimal`, `Dynamics.IsLambdaBetaTransitive`, `Dynamics.IsLambdaTransitive`, `Dynamics.IsEpsilonLambdaShadowed`, `Dynamics.HasLambdaShadowing`, `Dynamics.IsLambdaInvariant`, `Dynamics.IsStronglyLambdaInvariant`, `Dynamics.IsLambdaSubsystem`: transfinite minimality, `(μ, β)`-transitivity, shadowing, invariance, and closed invariant subsystems.
- `Dynamics.lambdaBRel`, `Dynamics.lambdaDRel`, `Dynamics.lambdaFRel`, `Dynamics.lambdaGRel`, `Dynamics.lambdaChainNeighborhood`: attractor relations (`μ{B}`, `μ{D}`, `μ{F}`, `μ{G}`) and `(δ, μ)`-chain neighborhoods `μ{C}_δ(S)`.

**Main results**

- `Dynamics.lambdaOrbitRel_subset_lambdaRecurrenceRel`, `Dynamics.lambdaRecurrenceRel_subset_lambdaNonwanderingRel`, `Dynamics.lambdaNonwanderingRel_eq_closure_lambdaOrbitRel`: the transfinite Akin hierarchy `μ{H} ⊆ μ{R} ⊆ μ{N} = closure (μ{H})`.
- `Dynamics.EpsilonLambdaChain.concat`, `Dynamics.lambdaChainRel_trans`: concatenation of `(ε, μ)`-chains and transitivity of `μ{C}`.
- `Dynamics.mem_totalOrbitRel_iff_lt_omega_one`, `Dynamics.mem_totalRecurrenceRel_iff_lt_omega_one`, `Dynamics.mem_totalNonwanderingRel_iff_lt_omega_one`, `Dynamics.mem_totalChainRel_iff_lt_omega_one`: countable-ordinal collapse from `μ ≤ ω₁` to `μ < ω₁` for `{H}`, `{R}`, `{N}` (on first-countable spaces), and `{C}`.
- `Dynamics.HasLambdaShadowing.lambdaChainRel_subset_lambdaNonwanderingRel`: `μ`-shadowing implies `μ{C} ⊆ μ{N}`.
- `Dynamics.lambdaBRel_subset_lambdaNonwanderingRel`, `Dynamics.lambdaFRel_subset_lambdaChainRel`, `Dynamics.isOpen_lambdaChainNeighborhood`: attractor relation inclusions and openness of chain neighborhoods `μ{C}_δ(S)`.
- `Dynamics.exists_not_lambdaOrbitRel_mem_lambdaRecurrenceRel_Icc`, `Dynamics.exists_lambdaOrbitRel_omega_not_omega0_Icc`, `Dynamics.exists_hasLambdaShadowing_Icc`: non-degenerate separating witnesses on `[0, 1]`.

**Literature-linked results**

- *theorem, related* — Proves the Akin inclusion hierarchy μℋ ⊆ μℛ ⊆ μ𝒩 = cl(μℋ) ⊆ μ𝒞, transitivity of ε-λ-chains, and openness of chain neighborhoods. (6 declarations; Akin 2010; Palmer 2000)

**Sources**: [Akin 2010](https://doi.org/10.1090/gsm/001), *The General Topology of Dynamical Systems*; [Conley 1978](https://doi.org/10.1090/cbms/038), *Isolated Invariant Sets and the Morse Index*; [Palmer 2000](https://doi.org/10.1007/978-1-4757-3210-8), *Shadowing in Dynamical Systems*


### Transfinite Dynamical Systems, Cycles, and Regularity

`PaperLib.Dynamics.Topological.Transfinite.System` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Topological/Transfinite/System.lean) · 71 public theorems · 19 definitions · 764 lines

This module characterizes transfinite dynamical systems via `Dynamics.IsTransfiniteSystem`, develops open orbits, transfinite cycles, system ordinal degrees, domain restrictions `{f}^β : X^{β+1} → X`, `μ`-regularity/closedness/normality and their `μ*`-Baire strengthenings, finite-system `ω*`-normality, and concrete `[0, 1]` witnesses.

**Main declarations**

- `Dynamics.IsTransfiniteSystem`, `Dynamics.IsSeqContinuousSeq`, `Dynamics.IsFiniteTransfiniteSeq`: transfinite dynamical systems, sequential continuity, and eventual stabilization.
- `Dynamics.IsOpenTransfiniteOrbitUpTo`, `Dynamics.IsOpenTransfiniteOrbit`, `Dynamics.IsTransfiniteCycleAt`, `Dynamics.transfiniteCycleSet`, `Dynamics.IsTransfiniteCycle`, `Dynamics.IsLeastOrderTransfiniteCycle`: open orbits and transfinite cycles.
- `Dynamics.systemDegree`, `Dynamics.transfiniteRestriction`, `Dynamics.isTransfiniteClosedMap_iff_forall_isTransfiniteClosedSet`: system degree and domain restrictions.
- `Dynamics.isTransfiniteStarNormal_omega0`: `ω*`-normality on compact Hausdorff Baire spaces.

**Literature-linked results**

- *theorem, related* — Proves agreement of basic and extended iterates along open orbits, uniqueness of cycle orders, and ω₀-star-normality of standard continuous systems on compact Hausdorff spaces. (5 declarations; Akin 2010; Engelking 1989)

**Sources**: [Akin 2010](https://doi.org/10.1090/gsm/001), *The General Topology of Dynamical Systems*; Engelking 1989, *General Topology*


### Topological Transitivity, Mixing, Sensitivity, and Torus Rotations

`PaperLib.Dynamics.Topological.Transitivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Topological/Transitivity.lean) · 22 public theorems · 5 definitions · 674 lines

We formalize the classical hierarchy of topological recurrence and mixing properties for discrete topological dynamical systems `(X, T)` under standard Lean axioms: open-set topological transitivity, existence of a dense forward orbit, the Birkhoff transitivity theorem on second-countable Baire spaces without isolated points, topological mixing, topological exactness, sensitive dependence on initial conditions, and topological transitivity (without mixing or sensitivity) of irrational rotations on `AddCircle p` and on finite-dimensional tori.

**Main definitions**

- `PaperLib.Dynamics.IsTopologicallyTransitive`: every pair of nonempty open sets `U, V` admits `n ≥ 1` with `(T^[n] '' U) ∩ V` nonempty.
- `PaperLib.Dynamics.HasDenseForwardOrbit`: some point `x : X` has dense forward orbit `{T^[n] x | n : ℕ}`.
- `PaperLib.Dynamics.IsTopologicallyMixing`: every pair of nonempty open sets `U, V` admits `N` such that `(T^[n] '' U) ∩ V` is nonempty for all `n ≥ N`.
- `PaperLib.Dynamics.IsTopologicallyExact`: every nonempty open set `U` admits `n` with `T^[n] '' U = Set.univ`.
- `PaperLib.Dynamics.HasSensitiveDependence`: uniform orbit separation parameter `δ > 0` achieved arbitrarily close to every point.

**Main results**

- `PaperLib.Dynamics.birkhoff_transitivity`: on a nonempty second-countable `T₁` Baire space without isolated points, a continuous map is topologically transitive if and only if it admits a dense forward orbit.
- `PaperLib.Dynamics.IsTopologicallyExact.isTopologicallyMixing` and `PaperLib.Dynamics.IsTopologicallyMixing.isTopologicallyTransitive`: exact implies mixing and mixing implies transitive.
- `PaperLib.Dynamics.not_hasSensitiveDependence_of_lipschitzWith_one` and `PaperLib.Dynamics.not_isTopologicallyMixing_of_isometry`: non-expansive maps are never sensitive, and isometries of spaces with three distinct points are never topologically mixing.
- `PaperLib.Dynamics.dense_forwardOrbit_of_dense_zsmul`: in a compact topological additive group, density of the two-sided subgroup `{z • g | z : ℤ}` implies density of every positive forward orbit `{x + (n + 1) • g | n : ℕ}`.
- `PaperLib.Dynamics.isTopologicallyTransitive_addCircle_add` and `PaperLib.Dynamics.isTopologicallyTransitive_torus_add`: irrational circle and rationally independent torus translations are topologically transitive.

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Brin & Stuck 2002](https://doi.org/10.1017/cbo9780511755316), *Introduction to Dynamical Systems*


### Closed Subgroups of Unitary Groups and One-Parameter Subgroups

`PaperLib.Dynamics.Topological.UnitaryLieSubgroups` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Topological/UnitaryLieSubgroups.lean) · 16 public theorems · 6 definitions · 1,188 lines

Self-contained Banach-algebraic Lie theory for closed subgroups of the unitary group $\mathcal{U}(V)$ on a finite-dimensional complex Hilbert space $V$:

1. **Lie--Trotter product formula**: for any $A, B$ in a complete real normed algebra with $\|1\| \le 1$, $\lim_{n \to \infty} (\exp(\tfrac{1}{n} A)\exp(\tfrac{1}{n} B))^n = \exp(A + B)$.
2. **Closed subgroup theorem in $\mathcal{U}(V)$**: for any closed subgroup $L \le \mathcal{U}(V)$, its tangent subspace $\mathfrak{l}(L) = \{A \in \mathfrak{u}(V) : \forall t \in \mathbb{R}, \exp(t A) \in L\}$ is a real Lie subalgebra of $\mathfrak{u}(V)$ whose exponential image contains an open neighborhood of $1$ in $L$, and every continuous one-parameter subgroup $(\mathbb{R}, +) \to \mathcal{U}(V)$ is $t \mapsto \exp(t A)$ for a unique $A \in \mathfrak{u}(V)$.
3. **Hilbert--Schmidt real inner product**: Ad-invariant inner product and orthogonal complements on real subspaces of $\mathrm{End}_{\mathbb{C}}(V)$.

**Main definitions**

- `PaperLib.Dynamics.Topological.skewAdjointSubmodule`
- `PaperLib.Dynamics.Topological.closedSubgroupLieSubmodule`
- `PaperLib.Dynamics.Topological.opRealInner`
- `PaperLib.Dynamics.Topological.opOrthComp`

**Main results**

- `PaperLib.Dynamics.Topological.tendsto_exp_div_mul_exp_div_pow`
- `PaperLib.Dynamics.Topological.commutator_mem_closedSubgroupLieSubmodule`
- `PaperLib.Dynamics.Topological.exp_closedSubgroupLieSubmodule_mem_nhds_one`
- `PaperLib.Dynamics.Topological.exists_eq_exp_smul_of_continuous_hom`

**Sources**: [Hofmann & Morris 2006](https://doi.org/10.1515/9783110199772), *The Structure of Compact Groups*; [Bröcker & Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*


### Symmetric-Power Integration of $\mathfrak{so}(3)$-Triples

`PaperLib.Dynamics.Topological.UnitaryQuaternionIntegration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Topological/UnitaryQuaternionIntegration.lean) · 9 public theorems · 6 definitions · 1,205 lines

Explicit integration of skew-adjoint $\mathfrak{so}(3)$-triples $(e_1, e_2, e_3)$ on a finite-dimensional complex Hilbert space $V$ to continuous unitary homomorphisms $\psi \colon \mathcal{U}(\mathbb{H}) \to \mathcal{U}(V)$ via the symmetric-power representations $\mathrm{Sym}^m(\mathbb{C}^2)$ of $\mathrm{SU}(2) \simeq \mathcal{U}(\mathbb{H})$.

**Main definitions**

- `PaperLib.Dynamics.Topological.quatToMat`

**Main results**

- `PaperLib.Dynamics.Topological.exists_hom_unitaryQuaternion_of_isSO3Triple`

**Sources**: [Bröcker & Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*


### Unitary Representations of $\mathcal{U}(\mathbb{H})$: Equicontinuity and Section Lifting

`PaperLib.Dynamics.Topological.UnitaryQuaternionReps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Topological/UnitaryQuaternionReps.lean) · 8 public theorems · 1 definitions · 1,073 lines

Two key representation-theoretic tools for continuous unitary representations of the unit Hamilton quaternions $\mathcal{U}(\mathbb{H}) \simeq \mathrm{SU}(2)$ on a finite-dimensional complex Hilbert space $V$:

1. **Uniform equicontinuity**: for every $\varepsilon > 0$, there is a neighborhood $U$ of $1$ in $\mathcal{U}(\mathbb{H})$ such that $\|\psi(q) - 1\| < \varepsilon$ for every continuous homomorphism $\psi \colon \mathcal{U}(\mathbb{H}) \to \mathcal{U}(V)$ and every $q \in U$.
2. **Surjective section lifting**: every surjective continuous homomorphism $\pi \colon E \to \mathcal{U}(\mathbb{H})$ from a closed subgroup $E \le \mathcal{U}(V)$ admits a continuous homomorphism section $s \colon \mathcal{U}(\mathbb{H}) \to E$ with $\pi \circ s = \mathrm{id}$.

**Main definitions**

- `PaperLib.Dynamics.Topological.quatToOp`

**Main results**

- `PaperLib.Dynamics.Topological.exists_nhds_one_unitaryQuaternion_forall_hom_norm_sub_lt`
- `PaperLib.Dynamics.Topological.exists_hom_unitaryQuaternion_section_of_surjective`

**Sources**: [Lam 1970](https://doi.org/10.1090/s0002-9947-1970-0263056-0), *On expansive transformation groups*; [Hofmann & Morris 2006](https://doi.org/10.1515/9783110199772), *The Structure of Compact Groups*; [Bröcker & Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*


### Poisson Stability and Unpredictability in Discrete and Continuous Time

`PaperLib.Dynamics.Topological.Unpredictable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Topological/Unpredictable.lean) · 64 public theorems · 11 definitions · 982 lines

This module develops discrete-time and continuous-time Poisson stability and unpredictability for sequences `s : ℤ → X` and functions `f : ℝ → X` valued in pseudometric and seminormed spaces:

1. **Discrete-time theory** (`[PseudoMetricSpace X]`): `IsPoissonStableSeqAlong`, `IsPoissonStableSeq`, `HasUnpredictabilityPropertySeqAlong`, `IsUnpredictableSeq`, reindexing, isometry, `ContinuousLinearEquiv`, and nonzero scalar-multiple invariance.
2. **Canonical 2-adic binary witness**: `unpredictableBoolSeq` and `unpredictableZeroOneSeq` via parity of `padicValNat 2 n.natAbs`, shift-invariance modulo `2 ^ (2 * k)`, and unpredictability.
3. **Continuous-time theory** (`[PseudoMetricSpace X]`, `[SeminormedAddCommGroup E]`): `IsPoissonStableAlong`, `IsPoissonStable`, `HasUnpredictabilityPropertyAlong`, `IsUnpredictable`, compact-interval characterization, reindexing, time-shift, uniformly continuous/Lipschitz and algebraic closure, `ContinuousLinearEquiv` invariance, and non-unpredictability of periodic maps.
4. **Periodic-perturbation invariance**: uniform continuity and boundedness of continuous periodic functions (`uniformContinuous_of_continuous_periodic`, `isBounded_range_of_continuous_periodic`) and `IsUnpredictable (f + g) ↔ IsUnpredictable f` (`IsUnpredictable.add_periodic`, `isUnpredictable_add_periodic_iff`).
5. **Continuous and `[Nontrivial]` witnesses**: `piecewiseLinearOfSeq`, continuity, boundedness, unpredictability for `unpredictableZeroOneSeq`, and nontrivial existence/nonexistence witnesses.

**Main declarations**

- `Dynamics.IsPoissonStableSeqAlong`, `Dynamics.IsPoissonStableSeq`, `Dynamics.HasUnpredictabilityPropertySeqAlong`, `Dynamics.IsUnpredictableSeq` (`_def`/`_iff`), and invariance lemmas (`comp_tendsto`, `comp`, `comp_isometry`, `comp_continuousLinearEquiv`, `smul_const`, `not_isUnpredictableSeq_const`).
- `Dynamics.unpredictableBoolSeq`, `Dynamics.unpredictableZeroOneSeq` (`_def`), `Dynamics.unpredictableBoolSeq_add_pow_four_eq`, `Dynamics.unpredictableBoolSeq_pow_four`, `Dynamics.unpredictableBoolSeq_two_mul_pow_four`, and `Dynamics.isUnpredictableSeq_unpredictableZeroOneSeq`.
- `Dynamics.IsPoissonStableAlong`, `Dynamics.IsPoissonStable`, `Dynamics.HasUnpredictabilityPropertyAlong`, `Dynamics.IsUnpredictable` (`_def`/`_iff`), `Dynamics.isPoissonStableAlong_iff_forall_Icc`, closure/invariance lemmas (`comp_tendsto`, `comp`, `comp_add_right`, `comp_uniformContinuous`, `comp_lipschitzWith`, `neg`, `add`, `sub`, `smul`, `isUnpredictable_smul_const`, `*_comp_continuousLinearEquiv_iff`), and `Dynamics.not_isUnpredictable_of_periodic`.
- `Dynamics.uniformContinuous_of_continuous_periodic`, `Dynamics.isBounded_range_of_continuous_periodic`, `Dynamics.IsUnpredictable.add_periodic`, `Dynamics.isUnpredictable_add_periodic_iff`.
- `Dynamics.piecewiseLinearOfSeq` (`_def`/`_int`/`_add_int`), `Dynamics.continuous_piecewiseLinearOfSeq`, `Dynamics.piecewiseLinearOfSeq_mem_Icc`, `Dynamics.isUnpredictable_piecewiseLinearOfSeq_unpredictableZeroOneSeq`, `Dynamics.exists_isUnpredictable_continuous_bdd`, `Dynamics.exists_not_isUnpredictable_continuous_bdd`.

**Literature-linked results**

- *theorem, exact match* — Proves closure of unpredictability under isometries, continuous linear equivalences, and periodic perturbations, and constructs explicit bounded continuous unpredictable functions. (5 declarations; Akhmet & Fen 2016)

**Sources**: [Birkhoff 1927](https://doi.org/10.1090/coll/009), *Dynamical Systems*; [Gottschalk & Hedlund 1955](https://doi.org/10.1090/coll/036), *Topological Dynamics*; [Akhmet & Fen 2016](https://doi.org/10.1016/j.cnsns.2016.04.007), *Unpredictable points and chaos*


### Exponentially Filtered Unpredictable Functions and Expanding Horseshoe Coding

`PaperLib.Dynamics.Topological.UnpredictableFilter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Topological/UnpredictableFilter.lean) · 19 public theorems · 3 definitions · 723 lines

This module constructs piecewise-smooth, globally Lipschitz, bounded, unpredictable functions in Banach spaces via exponential convolution filtering of discrete unpredictable sequences, and proves general contracting two-branch horseshoe coding and iterate-2 orbit lifting theorems yielding two-sided unpredictable orbits.

**Main declarations**

- `Dynamics.stepOfSeq` (`_def`, `_int`, `_eq_of_mem_Ico`), `Dynamics.expFilteredStep` (`_def`, `_zero`), `Dynamics.integrableOn_expFilteredStep`, `Dynamics.norm_expFilteredStep_le`, `Dynamics.expFilteredStep_mem_Icc_of_mem_Icc`, `Dynamics.isBounded_range_expFilteredStep`, `Dynamics.expFilteredStep_comp_add_int`, `Dynamics.hasDerivAt_expFilteredStep_of_mem_Ioo`, `Dynamics.lipschitzWith_expFilteredStep`, `Dynamics.uniformContinuous_expFilteredStep`, `Dynamics.continuous_expFilteredStep`, `Dynamics.isPoissonStableAlong_expFilteredStep`, `Dynamics.hasUnpredictabilityPropertyAlong_expFilteredStep`, `Dynamics.isUnpredictable_expFilteredStep`.
- `Dynamics.exists_twoSided_orbit_unpredictable_of_twoBranch_expanding`, `Dynamics.exists_twoSided_orbit_unpredictable_of_iterate_two`.

**Literature-linked results**

- *theorem, close match* — Proves Lipschitz smoothness and unpredictability of exponentially filtered step functions together with two-sided unpredictable orbit coding for expanding two-branch horseshoes. (5 declarations; Akhmet & Fen 2016)

**Sources**: [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Barreira & Valls 2008](https://doi.org/10.1007/978-3-540-74775-8), *Stability of Nonautonomous Differential Equations*; [Akhmet & Fen 2016](https://doi.org/10.1016/j.cnsns.2016.04.007), *Unpredictable points and chaos*


### Utz–Schwartzman Finiteness Theorem for Positively Expansive Homeomorphisms

`PaperLib.Dynamics.Topological.UtzFinite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Topological/UtzFinite.lean) · 11 public theorems · 0 definitions · 294 lines

This module proves the Utz–Schwartzman finiteness theorem on compact metric spaces: every positively expansive self-homeomorphism `f : X ≃ₜ X` of a compact metric space `X` acts on a finite space `X` (equivalently, no infinite compact metric space admits a positively expansive self-homeomorphism). As immediate dynamical consequences on any infinite compact metric space, every self-homeomorphism admits distinct points in a common `ε`-local forward stable (and backward unstable) plaque for every `ε > 0`, and every two-sided expansive self-homeomorphism admits distinct points that are forward (and backward) asymptotically proximal in `Dynamics.stableSet` (and `Dynamics.unstableSet`). Finally, concrete witnesses establish the sharpness of both the invertibility and compactness hypotheses as well as non-vacuity on finite compact spaces.

**Main declarations**

- `Dynamics.IsPositivelyExpansiveWith.finite`, `Dynamics.IsPositivelyExpansive.finite`: every positively expansive self-homeomorphism of a compact metric space has a finite phase space.
- `Dynamics.not_isPositivelyExpansive_homeomorph_of_infinite`: no self-homeomorphism of an infinite compact metric space is positively expansive.
- `Dynamics.exists_ne_mem_localStableSet_of_infinite`, `Dynamics.exists_ne_mem_localUnstableSet_of_infinite`: on an infinite compact metric space, every self-homeomorphism and every `ε > 0` admit distinct points `x ≠ y` with `y ∈ localStableSet f ε x` (respectively `y ∈ localUnstableSet f ε x`).
- `Dynamics.IsTwoSidedExpansive.exists_ne_mem_stableSet_of_infinite`, `Dynamics.IsTwoSidedExpansive.exists_ne_mem_unstableSet_of_infinite`: on an infinite compact metric space, every two-sided expansive self-homeomorphism admits distinct points `x ≠ y` with `y ∈ stableSet f x` (respectively `y ∈ unstableSet f x`).
- `Dynamics.isPositivelyExpansive_refl_Icc_zero_one_int`, `Dynamics.exists_infinite_compact_isPositivelyExpansive_not_bijective`, `Dynamics.isPositivelyExpansive_addRight_one_int`: sharpness and non-vacuity witnesses via the identity on `Set.Icc (0 : ℤ) 1`, the non-bijective one-sided shift `oneSidedShift Bool` on `ℕ → Bool`, and the unit translation `Homeomorph.addRight (1 : ℤ)` on `ℤ`.

**Literature-linked results**

- *theorem, exact match* — Proves the Utz-Schwartzman theorem that every positively expansive homeomorphism of a compact metric space acts on a finite set, deducing nontriviality of stable/unstable sets on infinite compacta. (6 declarations; Utz 1950; Keynes & Robertson 1969)

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Utz 1950](https://doi.org/10.1090/s0002-9939-1950-0038022-3), *Unstable Homeomorphisms*; [Keynes & Robertson 1969](https://doi.org/10.1007/bf01695625), *Generators for topological entropy and expansiveness*


### Wandering Domains, Metric Contraction, and Historic Points

`PaperLib.Dynamics.Topological.WanderingDomain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Topological/WanderingDomain.lean) · 66 public theorems · 6 definitions · 1,279 lines

This module develops topological wandering domains, nontrivial and metrically contracting wandering domains, historic (Birkhoff-irregular) points, weak-$*$ empirical occupation characterizations, and historic wandering domain propagation for discrete-time dynamical systems $f : X \to X$:

1. **Open wandering domains** (`Dynamics.IsOpenWanderingDomain`): open connected subsets $D \subseteq X$ with pairwise disjoint forward-iterate images $\{f^{[n]}(D)\}_{n \in \mathbb{N}}$, disjointness from the nonwandering set `Dynamics.nonwanderingSet` and periodic points `Function.periodicPts`, bridges to `MeasureTheory.IsWanderingSet` (unconditional forward inclusion and full equivalence under injectivity of $f$), and topological conjugacy invariance under `Homeomorph`.
2. **Nontrivial wandering domains** (`Dynamics.IsNontrivialWanderingDomain`): wandering domains whose union of pointwise $\omega$-limit sets $\bigcup_{x \in D} \omega_f(x)$ does not reduce to the forward orbit of a single periodic point, together with homeomorphism conjugacy invariance.
3. **Contracting wandering domains** (`Dynamics.IsContractingWanderingDomain`): defined via extended diameter `Metric.ediam` tending to $0$ on `[PseudoEMetricSpace X]`, accompanied by the explicit eventual-boundedness guard `Dynamics.isContractingWanderingDomain_iff_metric_diam` for Mathlib's totalized `Metric.diam`, pairwise asymptotic orbit synchronization (`Dynamics.IsContractingWanderingDomain.tendsto_dist_iterate_zero`), coincidence of pointwise $\omega$-limit sets (`Dynamics.IsContractingWanderingDomain.omegaLimit_eq`), asymptotic synchronization of Birkhoff averages and `birkhoffIrregularSet` membership for continuous Banach-valued observables on compact spaces, and invariance under uniform equivalences and compact-space homeomorphisms.
4. **Historic points and historic wandering domains** (`Dynamics.IsHistoricPt`, `Dynamics.IsHistoricWanderingDomain`): orbit-shift invariance, periodic-point exclusion, subsequence divergence criteria for Birkhoff averages and empirical occupation measures, the exact weak-$*$ empirical occupation characterization `Dynamics.isHistoricPt_iff_not_exists_tendsto_occupationProbMeasure` on compact Hausdorff Borel spaces, automatic nontriviality of wandering domains admitting historic points on compact spaces (`Dynamics.IsOpenWanderingDomain.isNontrivialWanderingDomain_of_forall_isHistoricPt`), and single-witness historic propagation on contracting wandering domains (`Dynamics.IsContractingWanderingDomain.isHistoricWanderingDomain_of_exists_isHistoricPt`).
5. **Concrete positive and negative examples**: examples on $\mathbb{R}$ under $x \mapsto x + 1$, on the compact unit interval $[0, 1]$ under $x \mapsto x^2$, and on the compact metric full shift $\mathbb{N} \to \mathrm{Bool}$.

**Main declarations**

- `Dynamics.IsOpenWanderingDomain`, `Dynamics.IsOpenWanderingDomain.disjoint_nonwanderingSet`, `Dynamics.IsOpenWanderingDomain.disjoint_periodicPts`, `Dynamics.IsOpenWanderingDomain.isWanderingSet`, `Dynamics.isOpenWanderingDomain_iff_isWanderingSet_of_injective`, `Dynamics.isOpenWanderingDomain_image_homeomorph_iff`: wandering domains, nonwandering and measure-theoretic bridges, and homeomorphism conjugacy transfer.
- `Dynamics.IsNontrivialWanderingDomain`, `Dynamics.isNontrivialWanderingDomain_image_homeomorph_iff`: nontrivial wandering domains and conjugacy invariance.
- `Dynamics.IsContractingWanderingDomain`, `Dynamics.isContractingWanderingDomain_iff_metric_diam`, `Dynamics.isContractingWanderingDomain_iff_metric_diam_of_compactSpace`, `Dynamics.IsContractingWanderingDomain.tendsto_dist_iterate_zero`, `Dynamics.IsContractingWanderingDomain.omegaLimit_eq`, `Dynamics.IsContractingWanderingDomain.mem_birkhoffIrregularSet_iff`, `Dynamics.isContractingWanderingDomain_image_homeomorph_iff_of_compactSpace`: contracting wandering domains, real-diameter boundedness guard, orbit and Birkhoff synchronization, and compact conjugacy invariance.
- `Dynamics.IsHistoricPt`, `Dynamics.isHistoricPt_apply_iff`, `Dynamics.isHistoricPt_iterate_iff`, `Dynamics.not_isHistoricPt_of_mem_periodicPts`, `Dynamics.isHistoricPt_of_subseq_tendsto_ne`, `Dynamics.isHistoricPt_iff_not_exists_tendsto_occupationProbMeasure`: historic points and their weak-$*$ empirical occupation characterization.
- `Dynamics.IsHistoricWanderingDomain`, `Dynamics.IsOpenWanderingDomain.isNontrivialWanderingDomain_of_forall_isHistoricPt`, `Dynamics.IsOpenWanderingDomain.isHistoricWanderingDomain_of_forall_isHistoricPt`, `Dynamics.IsContractingWanderingDomain.isHistoricWanderingDomain_of_exists_isHistoricPt`: historic wandering domains, automatic nontriviality, and contracting propagation.
- `Dynamics.isOpenWanderingDomain_Ioo_add_one_real`, `Dynamics.not_isOpenWanderingDomain_univ_add_one_real`, `Dynamics.isHistoricWanderingDomain_Ioo_add_one_real`, `Dynamics.isContractingWanderingDomain_Ioo_unitIntervalSq`, `Dynamics.not_isNontrivialWanderingDomain_Ioo_unitIntervalSq`, `Dynamics.exists_isHistoricPt_oneSidedShift_bool`, `Dynamics.not_isHistoricPt_oneSidedShift_const_false`: concrete positive and negative examples.

**Literature-linked results**

- *theorem, close match* — Establishes topological and metric invariance of wandering domains, diameter contraction, and historic point/domain witnesses. (5 declarations; Kiriki & Soma 2016; Sullivan 1985; Thompson 2012)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Sullivan 1985](https://doi.org/10.2307/1971308), *Quasiconformal Homeomorphisms and Dynamics I. Solution of the Fatou-Julia Problem on Wandering Domains*; [Baker 1984](https://doi.org/10.1112/plms/s3-49.3.563), *Wandering Domains in the Iteration of Entire Functions*; [Kiriki & Soma 2016](https://doi.org/10.1016/j.aim.2016.10.019), *Takens' last problem and existence of non-trivial wandering domains*; [Thompson 2012](https://doi.org/10.1090/s0002-9947-2012-05540-1), *Irregular sets, the β-transformation and the almost specification property*


