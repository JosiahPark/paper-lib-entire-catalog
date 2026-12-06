# Geometric Group Theory

Area `PaperLib.GroupTheory.GeometricGroupTheory` of DeepMind's PaperLib: 33 modules, 1,467 public theorems, 442 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BabaiContraction` | 84 | Planar and Minor-Excluded Groups, Periodic Ribbons, and Babai's Contraction Theorem |
| `Biautomatic` | 26 | Word-Labeled Finite State Automata and Biautomatic Groups |
| `CayleyGraph` | 60 | Right-Action Cayley Graphs, Walk-Word Correspondences, and Closed-Walk Presentations |
| `CentralAmalgam` | 61 | Centrally Amalgamated Direct Products and Higher Discrete Heisenberg Groups |
| `CoarseBoundedness` | 52 | Rosendal Coarse Boundedness in Topological Groups |
| `ConjugacyDiameter` | 77 | Conjugation-Invariant Norms, Conjugacy Word Lengths, and Conjugacy Diameters |
| `DeadEnds` | 52 | Dead Ends, Almost Dead Ends, Saddle Elements, and Warshall Promotion |
| `Distortion` | 56 | Word Translation Length and Distorted Elements in Groups |
| `FellowTraveller` | 76 | Asynchronous Fellow Travelling and the Falsification by Fellow Traveller Property |
| `GraphBicombing` | 64 | Globally Stable Graph Bicombings, Lazarovich's Bounds, and Graph End / Ray Invariants |
| `GraphMinor` | 46 | Connected Branch-Set Graph Minors, Clique Minors, and Wagner Planarity |
| `GraphOneChain` | 126 | Rational Graph $1$-Chains, Boundary Maps, and $\ell^1$ / $\ell^\infty$ Norms |
| `HalfTreeDensity` | 12 | Half-Tree Density Dichotomy for Cocompact Trees, Base Case, and Sharpness Witnesses |
| `HyperbolicStraightening/ChainContraction` | 44 | Rational $0$-Chain Markov Operators, Doeblin $\ell^1$-Contraction, and $1$-Chain Expectations |
| `HyperbolicStraightening/RightStability` | 4 | Optional Stopping and Uniform Right-Lipschitz Stability of Raw Straightening |
| `HyperbolicStraightening/SphereFlower` | 25 | Concentric Sphere Flowers, Geodesic Pinching, and Stage-1 Busemann Contraction |
| `HyperbolicStraightening/StepChain` | 20 | Stage-2 Smeared Hat Kernels and Raw Straightened Rational Bicombings |
| `HyperbolicStraightening/StraightenedBicombing` | 10 | Symmetric Leg Contraction, Antisymmetrization, and Mineyev's Globally Stable Bicombing |
| `InvolutionCayleyTree` | 46 | Cayley Trees of Free Products of Involutions and Parity Subgroups |
| `MarkovCoding` | 71 | Quiver Path Evaluation and Cannon--Gromov Markov Semigroup Codings |
| `MilnorSchwarz` | 53 | The Milnor--Schwarz Lemma for Transitive Graph Actions |
| `MineyevBicombing` | 6 | Mineyev's Globally Stable Bicombing Theorem, Models, and Sharpness |
| `NormalCayley` | 40 | Normal Cayley Graphs and Automorphism Normalizer Decomposition |
| `QuiverQuotient` | 42 | Non-Edge-Collapsing Equivalence Relations, Quiver Quotients, and Unfolding Isomorphisms |
| `RoughlyGeodesic` | 29 | Roughly Geodesic Spaces, Discrete Morse Stability, and Non-Elementary Hyperbolicity |
| `SchreierGraph` | 51 | Schreier Graphs, Combinatorial End Counts, and Ends of Group Pairs |
| `Shortlex` | 40 | Shortlex-Minimal Words and the Shortlex Geodesic Normal Form |
| `SpiderClassification` | 4 | Classification of Almost Isomorphisms for Spider Unfolding Trees |
| `SpiderDecomposition` | 5 | Multi-Spider Decomposition of Sink-Free Rooted Finite Quivers |
| `SpiderUnfolding` | 33 | Spider Products, Unfolding Forests, and Graph-Monoid Almost Isomorphisms |
| `UnfoldingTree` | 45 | Directed Unfolding Trees, Half-Trees, Geometric Density, and Focal Unfolding Cycles |
| `VirtuallyFree` | 24 | Finite Presentation Criteria and Virtually Free Groups |
| `WordMetric` | 83 | Subset Word Lengths, Word Spheres, and Group Word Metrics |

### Planar and Minor-Excluded Groups, Periodic Ribbons, and Babai's Contraction Theorem

`PaperLib.GroupTheory.GeometricGroupTheory.BabaiContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricGroupTheory/BabaiContraction.lean) · 84 public theorems · 20 definitions · 1,065 lines

Flags: 1 formalization caveat

This module defines planar groups, minor-excluded groups, and $K_\infty$-minor-free groups, proves their generating-set normalization, isomorphism invariance, hierarchy, and concrete integer and direct-product witnesses, and establishes Babai's contraction theorem via periodic ribbons and Voronoi coset branch sets together with subgroup heredity to finitely generated subgroups:

1. **Planar, minor-excluded, and $K_\infty$-minor-free groups (`Group.IsPlanarGroup`, `Group.IsMinorExcludedGroup`, `Group.IsKInfMinorFreeGroup`)**: arbitrary finite generating-set characterizations, `MulEquiv` invariance, hierarchy `IsPlanarGroup → IsMinorExcludedGroup → IsKInfMinorFreeGroup → Group.FG`, finite group instances, `SimpleGraph.rightCayley Group.intSymmetricGenSet ≃g SimpleGraph.hasse ℤ`, `IsPlanarGroup (Multiplicative ℤ)`, and `¬ IsKInfMinorFreeGroup (ℕ → Multiplicative ℤ)`.
2. **Periodic ribbons and Voronoi coset branch sets (`Group.babaiCoreRadius`, `Group.babaiCoreBall`, `Group.babaiRibbon`, `Group.babaiRibbonGraph`, `Group.babaiCosetSet`, `Group.babaiCosetDist`, `Group.babaiCosetRep`, `Group.babaiBaseBranch`, `Group.babaiBranch`, `Group.babaiSubgroupGenSet`)**: recursive Voronoi coset representatives along shortest ribbon walks, connectedness of the ribbon graph and each Voronoi branch set, finiteness of the coset set and base branch, disjoint Voronoi partition of the ribbon, and the connected branch-set minor model of $\mathrm{Cay}(H, S')$ inside $\mathrm{Cay}(\Gamma, S)$.
3. **Babai's contraction theorem, sharpness, and subgroup heredity**: `Group.exists_cayley_isMinor_of_fg`, the sharpness counterexample on `Multiplicative ℤ` showing $\mathrm{Cay}(\mathbb{Z}, \{\pm 1, \pm 2\}) \npreceq_{\mathrm{m}} \mathrm{Cay}(\mathbb{Z}, \{\pm 1\})$, and subgroup heredity on finitely generated subgroups.

**Main declarations**

- `Group.IsPlanarGroup`, `Group.IsMinorExcludedGroup`, `Group.IsKInfMinorFreeGroup`, `SimpleGraph.rightCayleyIntSymmetricGenSetIsoHasse`, `Group.isPlanarGroup_multiplicative_int`, `Group.not_isKInfMinorFreeGroup_pi_int`.
- `Group.babaiCoreRadius`, `Group.babaiCoreBall`, `Group.babaiRibbon`, `Group.babaiRibbonGraph`, `Group.babaiCosetSet`, `Group.babaiCosetDist`, `Group.babaiCosetRep`, `Group.babaiBaseBranch`, `Group.babaiBranch`, `Group.babaiSubgroupGenSet`.
- `Group.connected_babaiRibbonGraph`, `Group.isMinorModel_babaiBranch`, `Group.exists_cayley_isMinor_of_fg`, `Group.not_isMinor_rightCayley_intOneTwoGenSet`, `Group.IsPlanarGroup.subgroup`, `Group.IsMinorExcludedGroup.subgroup`, `Group.IsKInfMinorFreeGroup.subgroup`.

**Literature-linked results**

- *theorem, exact match* — Babai's contraction theorem and subgroup heredity of planarity, minor exclusion, and K_∞-minor-freeness. (5 declarations; Babai 1977)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Meier 2008](https://doi.org/10.1017/cbo9781139167505), *Groups, Graphs and Trees*; [Babai 1977](https://doi.org/10.1002/jgt.3190010207), *Some applications of graph contractions*


### Word-Labeled Finite State Automata and Biautomatic Groups

`PaperLib.GroupTheory.GeometricGroupTheory.Biautomatic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricGroupTheory/Biautomatic.lean) · 26 public theorems · 9 definitions · 954 lines

This module introduces word-labeled finite state automata (`Language.WordFSA`), establishes their exact equivalence with Mathlib's `Language.IsRegular` along with closure of regular languages under alphabetic homomorphisms (`Language.IsRegular.map`), and develops biautomatic structures and biautomatic groups (`Group.IsBiautomaticStructure`, `Group.IsBiautomatic`).

**Main declarations**

- **Word-labeled finite state automata**: `Language.WordFSA`, `Language.WordFSA.AcceptsFrom`, `Language.WordFSA.AcceptsFrom.trans`, `Language.WordFSA.AcceptsFrom.snoc`, `Language.WordFSA.accepts`, `Language.WordFSA.isRegular_accepts`, `Language.IsRegular.exists_wordFSA`, and `Language.IsRegular.map`.
- **Biautomatic structures and groups**: `Group.IsBiautomaticStructure`, `Group.IsBiautomatic`, `Group.isBiautomaticStructure_of_alphabet`, `Group.isBiautomatic_of_alphabet`, `Group.isBiautomatic_of_finite`, `Group.isBiautomatic_of_mulEquiv_iff`, `Group.IsBiautomatic.fg`, `Group.isBiautomatic_multiplicative_int`, and `Group.not_isBiautomatic_multiplicative_rat`.

**Literature-linked results**

- *theorem, exact match* — Biautomaticity of finite groups and ℤ, isomorphism invariance, finite generation, and non-biautomaticity of ℚ. (5 declarations; Epstein, Cannon, Holt et al. 1992)

**Sources**: [Epstein, Cannon, Holt et al. 1992](https://doi.org/10.1201/9781439865699), *Word Processing in Groups*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*


### Right-Action Cayley Graphs, Walk-Word Correspondences, and Closed-Walk Presentations

`PaperLib.GroupTheory.GeometricGroupTheory.CayleyGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricGroupTheory/CayleyGraph.lean) · 60 public theorems · 11 definitions · 837 lines

This module develops right-action simple Cayley graphs $\mathrm{Cay}(\Gamma, S)$, their isomorphism with Mathlib's left-invariant `SimpleGraph.mulCayley`, shortest-path word-length metrics, walk-to-word correspondences, and the closed-walk relator criterion for `Group.IsFinitelyPresented`:

1. **Reversed free-group words and right-action Cayley graphs**: `FreeGroup.wordOfList`, edge-labelled right-action Cayley arcs `Group.IsRightCayleyArc`, the right-action simple Cayley graph `SimpleGraph.rightCayley`, and right-multiplication graph automorphisms `SimpleGraph.rightCayleyMulRightIso`.
2. **Symmetrization, inversion isomorphism, local finiteness, and word-length metric**: `SimpleGraph.rightCayley_union_inv`, `SimpleGraph.rightCayley_sdiff_one`, `SimpleGraph.rightCayley_inv`, `SimpleGraph.rightCayley_symmUnit`, the inversion isomorphism `SimpleGraph.rightCayleyInvIso` onto `SimpleGraph.mulCayley S`, `MulEquiv.rightCayleyIso`, vertex transitivity and distance invariance of right multiplication, local finiteness, connectedness, exact identity `(rightCayley S).dist u v = Group.wordLength S (v * u⁻¹)` for symmetric generating sets, finite closed balls, and bi-Lipschitz equivalence across finite symmetric generating sets.
3. **Sequential left action, walk-label correspondence, and closed-walk presentations**: `SimpleGraph.rightCayleySeqAct`, `SimpleGraph.rightCayleyWalkOfList`, `SimpleGraph.rightCayleyWalkLabels`, `SimpleGraph.rightCayleyWalkWord`, right-translation uniqueness of walks with identical step labels, and `Group.isFinitelyPresented_of_closedWalk_words`.

**Main declarations**

- `FreeGroup.wordOfList`, `FreeGroup.wordOfList_nil`, `FreeGroup.wordOfList_cons`, `FreeGroup.wordOfList_singleton`, `FreeGroup.wordOfList_append`.
- `Group.IsRightCayleyArc`, `SimpleGraph.rightCayley`, `SimpleGraph.rightCayleyMulRightIso`, `SimpleGraph.rightCayleyInvIso`, `MulEquiv.rightCayleyIso`.
- `SimpleGraph.rightCayley_union_inv`, `SimpleGraph.rightCayley_sdiff_one`, `SimpleGraph.rightCayley_inv`, `SimpleGraph.rightCayley_symmUnit`, `SimpleGraph.locallyFiniteRightCayley`, `SimpleGraph.instLocallyFiniteRightCayley`, `SimpleGraph.connected_rightCayley`, `SimpleGraph.dist_rightCayley_eq_wordLength`, `SimpleGraph.finite_closedBall_rightCayley`, `SimpleGraph.exists_biLipschitz_dist_rightCayley`.
- `SimpleGraph.rightCayleySeqAct`, `SimpleGraph.rightCayleyWalkOfList`, `SimpleGraph.rightCayleyWalkLabels`, `SimpleGraph.rightCayleyWalkWord`, `SimpleGraph.rightCayleyWalkLabels_eq_iff`, `Group.isFinitelyPresented_of_closedWalk_words`.

**Literature-linked results**

- *theorem, exact match* — Connectedness, equality of Cayley graph distance with word length, bi-Lipschitz equivalence across finite generating sets, and finite presentation from bounded closed walks. (5 declarations; Bridson & Haefliger 1999; Löh 2017)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Löh 2017](https://doi.org/10.1007/978-3-319-72254-2), *Geometric Group Theory*; [Meier 2008](https://doi.org/10.1017/cbo9781139167505), *Groups, Graphs and Trees*


### Centrally Amalgamated Direct Products and Higher Discrete Heisenberg Groups

`PaperLib.GroupTheory.GeometricGroupTheory.CentralAmalgam` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricGroupTheory/CentralAmalgam.lean) · 61 public theorems · 19 definitions · 893 lines

Centrally amalgamated direct products $\bigotimes_Z G_i$ (Neumann, Stoll, Bagnoud–Bodart §3.3), factor embeddings, universal property, quotient kernel characterization, standard-like and cubical-like lengths and generating sets, almost-dead-end inheritance, and higher Heisenberg groups $H_{2m+1}(R)$ over `TauCeti.HeisenbergGroup R`.

**Main declarations**

- `Group.isMulCommutative_of_injective_center`, `Group.centralAmalgamSubgroup`, `Group.CentralAmalgam`, `Group.CentralAmalgam.mk`, `Group.CentralAmalgam.inl`, `Group.CentralAmalgam.zMap`, `Group.CentralAmalgam.centralMap`, `Group.CentralAmalgam.inl_injective`, `Group.CentralAmalgam.homEquiv`, `Group.CentralAmalgam.mk_eq_mk_iff`, `Group.CentralAmalgam.mulEquivPiOfSubsingleton`.
- `Group.CentralAmalgam.stdLikeLength`, `Group.CentralAmalgam.cubeLikeLength`, `Group.CentralAmalgam.stdLikeGenSet`, `Group.CentralAmalgam.cubeLikeGenSet`, `Group.CentralAmalgam.wordLength_stdLikeGenSet`, `Group.CentralAmalgam.wordLength_cubeLikeGenSet`, `Group.CentralAmalgam.stdLikeLength_mul_le_of_isMin`, `Group.CentralAmalgam.cubeLikeLength_mul_le_of_isMin`.
- `Group.HigherHeisenbergGroup`, `Group.HigherHeisenbergGroup.zGen`, `Group.HigherHeisenbergGroup.cubeStdGenFinset`, `Group.HigherHeisenbergGroup.nontrivial_of_pos`, `Group.HigherHeisenbergGroup.instFG`.

**Literature-linked results**

- *theorem, close match* — Exact word-length formula for cubical generating sets on central products and nontrivial central generator of higher Heisenberg groups. (3 declarations; Stoll 1996; Neumann 1954)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Neumann 1954](https://doi.org/10.1098/rsta.1954.0007), *An essay on free products of groups with amalgamations*; [Stoll 1996](https://doi.org/10.1007/s002220050090), *Rational and transcendental growth series for the higher Heisenberg groups*


### Rosendal Coarse Boundedness in Topological Groups

`PaperLib.GroupTheory.GeometricGroupTheory.CoarseBoundedness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricGroupTheory/CoarseBoundedness.lean) · 52 public theorems · 9 definitions · 984 lines

This module develops Rosendal's framework of coarse boundedness in groups equipped with a topology (`namespace Group`), providing the topological foundation for extending word-metric generation bounds and the Milnor--Schwarz lemma beyond locally compact groups:

1. **Continuous left-invariant pseudometrics and coarse boundedness**: continuous left-invariant pseudometrics (`Group.IsContLeftInvPseudoMetric`), coarse boundedness of subsets (`Group.IsCoarselyBounded`), local coarse boundedness (`Group.IsLocallyCoarselyBounded`), neighborhood word-boundedness (`Group.IsCoarselyBoundedNhds`), and open-subgroup neighborhood bases at the identity (`Group.HasOpenSubgroupNhdsBasis`), with projection, hereditary, algebraic-closure, discrete-topology, and preconnected-obstruction properties.
2. **Word-power generation bounds and the Rosendal--Birkhoff--Kakutani characterization**: implication from neighborhood word-boundedness to coarse boundedness, finite and compact sufficiency criteria (`Set.Finite.isCoarselyBoundedNhds`, `IsCompact.isCoarselyBoundedNhds`), word-power inclusions into $(B \cup B^{-1} \cup \{1\})^n$ from identity-neighborhood powers or open subgroups via coset-graph shortest-walk pseudometrics, and equivalence of coarse boundedness with neighborhood word-boundedness on separable topological groups and separable groups with continuous multiplication and an open-subgroup neighborhood basis.
3. **Domain-authentic `[Nontrivial]` witnesses**: concrete and existential positive and negative witnesses across discrete `Multiplicative ℤ`, `ℕ → Multiplicative ℤ`, and `Multiplicative ℝ`.

**Main declarations**

- `Group.IsContLeftInvPseudoMetric`, `Group.isContLeftInvPseudoMetric_def`, `Group.isContLeftInvPseudoMetric_iff`, `Group.IsContLeftInvPseudoMetric.self_eq_zero`, `Group.IsContLeftInvPseudoMetric.comm`, `Group.IsContLeftInvPseudoMetric.triangle`, `Group.IsContLeftInvPseudoMetric.mul_left`, `Group.IsContLeftInvPseudoMetric.ball_mem_nhds`, `Group.IsContLeftInvPseudoMetric.nonneg`, `Group.IsContLeftInvPseudoMetric.one_inv`, `Group.IsContLeftInvPseudoMetric.one_mul_le`, `Group.isContLeftInvPseudoMetric_zero`.
- `Group.IsCoarselyBounded`, `Group.isCoarselyBounded_def`, `Group.isCoarselyBounded_iff`, `Group.IsCoarselyBounded.mono`, `Group.IsCoarselyBounded.empty`, `Group.IsCoarselyBounded.singleton`, `Group.IsCoarselyBounded.union`, `Group.IsCoarselyBounded.inv`, `Group.IsCoarselyBounded.mul`.
- `Group.IsLocallyCoarselyBounded`, `Group.isLocallyCoarselyBounded_iff`, `Group.instIsLocallyCoarselyBoundedOfDiscreteTopology`.
- `Group.IsCoarselyBoundedNhds`, `Group.isCoarselyBoundedNhds_def`, `Group.isCoarselyBoundedNhds_iff`, `Group.IsCoarselyBoundedNhds.mono`.
- `Group.HasOpenSubgroupNhdsBasis`, `Group.hasOpenSubgroupNhdsBasis_def`, `Group.hasOpenSubgroupNhdsBasis_iff`, `Group.hasOpenSubgroupNhdsBasis_of_discreteTopology`, `Group.not_hasOpenSubgroupNhdsBasis_of_preconnectedSpace`.
- `Group.IsCoarselyBoundedNhds.isCoarselyBounded`, `Set.Finite.isCoarselyBoundedNhds`, `Set.Finite.isCoarselyBounded`, `IsCompact.isCoarselyBoundedNhds`, `IsCompact.isCoarselyBounded`, `Group.IsCoarselyBoundedNhds.exists_subset_symmUnit_pow`, `Group.IsCoarselyBounded.exists_subset_symmUnit_pow_of_openSubgroup`, `Group.IsCoarselyBounded.isCoarselyBoundedNhds`, `Group.isCoarselyBounded_iff_isCoarselyBoundedNhds`, `Group.isCoarselyBounded_iff_isCoarselyBoundedNhds_of_hasOpenSubgroupNhdsBasis`.
- `Group.isContLeftInvPseudoMetric_abs_sub_multiplicative_int`, `Group.not_isContLeftInvPseudoMetric_const_one`, `Group.not_isCoarselyBounded_univ_multiplicative_int`, `Group.not_isCoarselyBoundedNhds_univ_multiplicative_int`, `Group.not_isLocallyCoarselyBounded_pi_multiplicative_int`, `Group.exists_nontrivial_isContLeftInvPseudoMetric`, `Group.exists_nontrivial_not_isContLeftInvPseudoMetric`, `Group.exists_nontrivial_isCoarselyBounded`, `Group.exists_nontrivial_not_isCoarselyBounded`, `Group.exists_nontrivial_isCoarselyBoundedNhds`, `Group.exists_nontrivial_not_isCoarselyBoundedNhds`, `Group.exists_nontrivial_isLocallyCoarselyBounded`, `Group.exists_nontrivial_not_isLocallyCoarselyBounded`, `Group.exists_nontrivial_hasOpenSubgroupNhdsBasis`, `Group.exists_nontrivial_not_hasOpenSubgroupNhdsBasis`.

**Literature-linked results**

- *theorem, exact match* — Characterization of coarse boundedness in non-Archimedean groups with open-subgroup bases and unboundedness witnesses on ℤ and ℤ^ℕ. (3 declarations; Rosendal 2021)

**Sources**: [Rosendal 2021](https://doi.org/10.1017/9781108903547), *Coarse Geometry of Topological Groups*


### Conjugation-Invariant Norms, Conjugacy Word Lengths, and Conjugacy Diameters

`PaperLib.GroupTheory.GeometricGroupTheory.ConjugacyDiameter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricGroupTheory/ConjugacyDiameter.lean) · 77 public theorems · 15 definitions · 965 lines

This module develops conjugation-invariant group norms, normal generation, conjugation word balls, conjugation word lengths, and boundedness invariants of groups (`namespace GroupNorm` and `namespace Group`) following Burago--Ivanov--Polterovich (2008) and Kędra--Libman--Martin (2022):

- **Conjugation-invariant group norms and boundedness**: `GroupNorm.IsConjInvariant`, `Group.normDiam`, `Group.IsBoundedGroup`, and `Group.isBoundedGroup_of_finite`.
- **Normal generation, conjugate symmetrization, conjugation word balls, and conjugation word length**: `Group.NormallyGenerates`, `Group.conjSymm`, `Group.conjBall`, `Group.conjLength`, `Group.conjWordNorm`, equational and algebraic APIs (including `Group.conjBall_mul_conjBall`, `Group.conjLength_inv`, `Group.conjLength_conj`, `Group.conjLength_mul_le`, `Group.isConjInvariant_conjWordNorm`, and `Group.conjLength_map_mulEquiv`).
- **Conjugacy diameters, strong boundedness, and uniform boundedness**: `Group.conjDiamSet`, `Group.normalGenSetsBounded`, `Group.normalGenSets`, `Group.boundedConjDiameter`, `Group.conjugacyDiameter`, `Group.IsStronglyBounded`, `Group.IsUniformlyBounded`, isomorphism invariance, subset reduction (`Group.boundedConjDiameter_eq_conjugacyDiameter_of_exists_subset`), finiteness criterion (`Group.isUniformlyBounded_of_finite`), the equivalence between boundedness and finite conjugacy diameter (`Group.isBoundedGroup_iff_conjDiamSet_lt_top`), and concrete `[Nontrivial]` witnesses on `Multiplicative (ZMod 2)` and `Multiplicative ℤ`.

**Main declarations**

- `GroupNorm.IsConjInvariant`, `GroupNorm.isConjInvariant_def`, `GroupNorm.isConjInvariant_iff`, `GroupNorm.IsConjInvariant.conj_left`, `Group.normDiam`, `Group.normDiam_def`, `Group.le_normDiam`, `Group.normDiam_le_iff`, `Group.normDiam_lt_top_iff_bddAbove`, `Group.IsBoundedGroup`, `Group.isBoundedGroup_def`, `Group.isBoundedGroup_iff`, `Group.isBoundedGroup_of_finite`.
- `Group.NormallyGenerates`, `Group.normallyGenerates_def`, `Group.normallyGenerates_iff`, `Group.NormallyGenerates.mono`, `Group.NormallyGenerates.map_mulEquiv`.
- `Group.conjSymm`, `Group.conjSymm_def`, `Group.mem_conjSymm_iff`, `Group.conjSymm_inv_eq`, `Group.conjSymm_conj_mem`, `Group.submonoid_closure_conjSymm_eq_normalClosure`, `Group.conjSymm_mono`, `Group.conjSymm_image_mulEquiv`, `Group.conjSymm_union`, `Group.mem_conjSymm_of_mem`, `Group.inv_mem_conjSymm_of_mem`.
- `Group.conjBall`, `Group.conjBall_def`, `Group.mem_conjBall_iff`, `Group.conjBall_zero`, `Group.one_mem_conjBall`, `Group.conjBall_mono_nat`, `Group.conjBall_mono_set`, `Group.conjBall_one`, `Group.conjSymm_subset_conjBall_one`, `Group.conjBall_mul_conjBall`, `Group.conjBall_inv`, `Group.conj_mem_conjBall`.
- `Group.conjLength`, `Group.conjLength_def`, `Group.conjLength_one`, `Group.conjLength_eq_zero_iff`, `Group.conjLength_le_iff`, `Group.conjLength_eq_one_of_mem_conjSymm`, `Group.conjLength_eq_one_iff`, `Group.conjLength_inv`, `Group.conjLength_conj`, `Group.conjLength_mul_le`, `Group.conjLength_anti`, `Group.conjWordNorm`, `Group.isConjInvariant_conjWordNorm`, `Group.conjLength_map_mulEquiv`.
- `Group.conjDiamSet`, `Group.conjDiamSet_def`, `Group.conjLength_le_conjDiamSet`, `Group.conjDiamSet_le_iff`, `Group.conjDiamSet_le_coe_iff`, `Group.le_conjDiamSet_of_exists`, `Group.conjDiamSet_anti`, `Group.conjDiamSet_map_mulEquiv`.
- `Group.normalGenSetsBounded`, `Group.normalGenSets`, `Group.boundedConjDiameter`, `Group.conjugacyDiameter`, `Group.IsStronglyBounded`, `Group.IsUniformlyBounded`, `Group.normalGenSetsBounded_subset_normalGenSets`, `Group.boundedConjDiameter_le_conjugacyDiameter`, `Group.boundedConjDiameter_eq_conjugacyDiameter_of_exists_subset`, `Group.boundedConjDiameter_congr`, `Group.conjugacyDiameter_congr`, `Group.isUniformlyBounded_of_finite`, `Group.isBoundedGroup_iff_conjDiamSet_lt_top`.
- `Group.conjugacyDiameter_zmod_two`, `Group.not_isBoundedGroup_multiplicative_int`, `Group.conjDiamSet_singleton_one_int`.

**Literature-linked results**

- *theorem, exact match* — Comparison between bounded and full conjugacy diameters, boundedness of finite groups, equivalence with finite conjugacy-norm diameter, and unboundedness of ℤ. (5 declarations; Burago, Ivanov & Polterovich 2019; Trost 2022)

**Sources**: [Löh 2017](https://doi.org/10.1007/978-3-319-72254-2), *Geometric Group Theory*; [Gromov 1993](https://openalex.org/W1520357511), *Asymptotic Invariants of Infinite Groups*; [Burago, Ivanov & Polterovich 2019](https://doi.org/10.2969/aspm/05210221), *Conjugation-invariant norms on groups of geometric origin*; [Trost 2022](https://doi.org/10.1007/s11856-022-2344-0), *Strong boundedness of split Chevalley groups*


### Dead Ends, Almost Dead Ends, Saddle Elements, and Warshall Promotion

`PaperLib.GroupTheory.GeometricGroupTheory.DeadEnds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricGroupTheory/DeadEnds.lean) · 52 public theorems · 7 definitions · 878 lines

This module develops dead ends, almost dead ends, saddle elements, deep pockets, rough-isometry transfer, Warshall's promotion lemma, and direct-product criteria for word metrics:

- **Length predicates & witnesses**: `Group.IsDeadEnd`, `Group.IsAlmostDeadEnd`, `Group.IsSaddleElement`, `Group.HasDeepPockets`, `Group.HasAlmostDeepPockets`, finite-group deep pockets, and witnesses on `Multiplicative ℤ` and `Multiplicative (ZMod 2)`.
- **Rough-isometry transfer**: preservation of almost dead ends and `Group.HasAlmostDeepPockets` along $(1, K)$-quasi-isometries (`Group.IsAlmostDeadEnd.of_isQuasiIsometry`, `Group.HasAlmostDeepPockets.of_isQuasiIsometry`) and `Group.WithWordDist` specializations.
- **Warshall promotion**: `Metric.exists_max_closedBall_of_lt_add` and word-metric corollary `Group.exists_isDeadEnd_of_isAlmostDeadEnd`.
- **Direct products**: `Group.prodStdGenSet`, `Group.prodCubeGenSet`, exact word-length formulas, `Group.hasDeepPockets_prodCubeGenSet`, and `Group.not_hasDeepPockets_prodStdGenSet`.

**Main declarations**

- `Group.IsDeadEnd`, `Group.IsAlmostDeadEnd`, `Group.IsSaddleElement`, `Group.HasDeepPockets`, `Group.HasAlmostDeepPockets`, `Group.isDeadEnd_iff_isAlmostDeadEnd_zero`, `Group.exists_isDeadEnd_of_finite`, `Group.hasDeepPockets_of_finite`.
- `Group.wordLength_intSymmetricGenSet`, `Group.not_isDeadEnd_intSymmetricGenSet`, `Group.not_hasAlmostDeepPockets_intSymmetricGenSet`, `Group.not_hasDeepPockets_intSymmetricGenSet`, `Group.isSaddleElement_intSymmetricGenSet_one`, `Group.not_isSaddleElement_intSymmetricGenSet`, `Group.hasDeepPockets_zmodTwo`, `Group.isDeadEnd_zmodTwo_ofAdd_one`, `Group.not_isDeadEnd_zmodTwo_one`.
- `Group.IsAlmostDeadEnd.of_isQuasiIsometry_of_map_one`, `Group.IsAlmostDeadEnd.of_isQuasiIsometry`, `Group.HasAlmostDeepPockets.of_isQuasiIsometry`, `Group.IsAlmostDeadEnd.to_wordLength_of_isQuasiIsometry_of_map_one`, `Group.HasAlmostDeepPockets.to_wordLength_of_isQuasiIsometry`.
- `Metric.exists_max_closedBall_of_lt_add`, `Group.exists_isDeadEnd_of_isAlmostDeadEnd`.
- `Group.prodStdGenSet`, `Group.prodCubeGenSet`, `Group.wordLength_prodStdGenSet`, `Group.wordLength_prodCubeGenSet`, `Group.exists_wordLength_eq`, `Group.le_wordLength_of_isDeadEnd`, `Group.hasDeepPockets_prodCubeGenSet`, `Group.not_hasDeepPockets_prodStdGenSet`.

**Literature-linked results**

- *theorem, exact match* — Warshall's promotion from almost dead ends to dead ends and direct-product deep-pocket contrast between cubical and standard generating sets. (6 declarations; Warshall 2010; Cleary & Taback 2005)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Meier 2008](https://doi.org/10.1017/cbo9781139167505), *Groups, Graphs and Trees*; [Warshall 2010](https://doi.org/10.1090/s0002-9947-09-04954-x), *Deep pockets in lattices and other groups*; [Cleary & Taback 2005](https://doi.org/10.1093/qmath/hah030), *Dead end words in lamplighter groups and other wreath products*


### Word Translation Length and Distorted Elements in Groups

`PaperLib.GroupTheory.GeometricGroupTheory.Distortion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricGroupTheory/Distortion.lean) · 56 public theorems · 6 definitions · 736 lines

This module develops Gromov's asymptotic word translation length $\tau_S(g)$ and element distortion in groups on top of `Group.wordLength`: Fekete convergence, integer-power homogeneity, conjugation invariance, logarithmic vanishing criteria (with the outside-closure subadditivity counterexample), homomorphism and generator-change bounds, finitely generated subgroup characterizations, closure laws, the real-character obstruction on `Multiplicative ℤ`, and `Group.dyadicTransPerm`.

**Main declarations**

- **Word translation length**: `Group.wordTranslationLength`, `Group.wordTranslationLength_def`, nonnegativity, division/word-length/identity/inversion/finite-order lemmas, `Group.subadditive_wordLength_pow` and `Group.not_subadditive_wordLength_pow_two_zpowers`, `Group.tendsto_wordTranslationLength`, `Group.mul_wordTranslationLength_le_wordLength_pow`, `Group.mul_wordTranslationLength_le_wordLength_zpow`, `Group.wordTranslationLength_pow`, `Group.wordTranslationLength_zpow`, `Group.wordTranslationLength_conj`, `Group.wordTranslationLength_eq_zero_iff_exists_strictMono_tendsto`, and `Group.wordTranslationLength_eq_zero_of_zpow_mul_le_log`.
- **Homomorphism & generator-change bounds**: `Group.wordLength_map_le`, `Group.wordTranslationLength_map_le`, `Group.wordLength_image_subtypeVal`, `Group.wordTranslationLength_image_subtypeVal`, `Group.exists_wordLength_le_mul_of_subset_closure`, `Group.exists_wordTranslationLength_le_mul_of_subset_closure`, and `Group.wordTranslationLength_eq_zero_iff_of_closure_eq`.
- **Element distortion & witnesses**: `Group.IsDistortedElement`, `Group.IsDistortedIn`, `Group.IsInfiniteOrderDistorted`, `Group.isDistortedElement_iff_exists_fg_subgroup`, `Group.isDistortedIn_iff_exists_finite_subset`, `Group.isDistortedIn_top_iff`, closure laws (`one`, `of_isOfFinOrder`, `inv`, `zpow`, `conj`, `map`, `map_injective`, `mono`), logarithmic criteria (`isDistorted*_of_zpow_mul_le_log`), real-character obstruction (`wordTranslationLength_pos_of_hom_multiplicative_real`, `not_isDistortedElement_of_hom_multiplicative_real`, `isDistortedElement_multiplicative_int_iff`, `not_isInfiniteOrderDistorted_multiplicative_int`), and the dyadic affine witness (`dyadicTransPerm`, `dyadicDoublePerm`, `dyadicDoublePerm_pow_conj_dyadicTransPerm`, `not_isOfFinOrder_dyadicTransPerm`, `isDistortedElement_dyadicTransPerm`, `isInfiniteOrderDistorted_dyadicTransPerm`, `not_isDistortedIn_zpowers_dyadicTransPerm`).

**Literature-linked results**

- *theorem, exact match* — Logarithmic distortion criterion, positivity of translation length under nonzero homomorphisms to ℝ, undistortedness of ℤ, and exponential distortion of dyadic translation. (5 declarations; Gromov 1993; Bridson & Haefliger 1999)

**Sources**: [Gromov 1993](https://openalex.org/W1520357511), *Asymptotic Invariants of Infinite Groups*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Löh 2017](https://doi.org/10.1007/978-3-319-72254-2), *Geometric Group Theory*


### Asynchronous Fellow Travelling and the Falsification by Fellow Traveller Property

`PaperLib.GroupTheory.GeometricGroupTheory.FellowTraveller` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricGroupTheory/FellowTraveller.lean) · 76 public theorems · 9 definitions · 971 lines

This module develops bounded walk distances, geodesic walk extensions, asynchronous fellow travelling of combinatorial walks, and the Neumann--Shapiro falsification by fellow traveller property (FFTP) for simple graphs and groups, building on `SimpleGraph.Walk.IsGeodesic` from `PaperLib.GroupTheory.HyperbolicProjectionHierarchy.TightGeodesic.RipsHyperbolic` and `SimpleGraph.mulCayleyMulLeftIso` from `PaperLib.Combinatorics.SimpleGraph.CayleyHamiltonian`:

1. **Bounded walk distance (`SimpleGraph.WalkDistLe`)**: totalization-safe bounded walk distance witnessing both reachability and distance at most $K \in \mathbb{R}$, reflexivity, symmetry, triangle inequality, monotonicity, graph-isomorphism invariance, and exact characterizations via `SimpleGraph.Reachable` and `SimpleGraph.Connected`.
2. **Geodesic walk API (`SimpleGraph.Walk.isGeodesic_iff_forall_length_le`)**: length-minimality characterization, single-edge geodesic, `take`/`drop` closure, and graph-isomorphism equivalence.
3. **Asynchronous fellow travelling (`SimpleGraph.Walk.AsyncFellowTravels`)**: monotone reparametrizations keeping walk vertices within bounded walk distance $K$, equivalence-like calculus (`refl`, `symm`, `trans`), monotonicity, `Walk.copy` compatibility, graph-isomorphism invariance, and concatenation congruence (`append`, `append_left`, `append_right`).
4. **Falsification by fellow traveller property for graphs (`SimpleGraph.HasFFTPWith`, `SimpleGraph.HasFFTP`)**: quantitative and existential graph FFTP, natural-number constant reduction, isomorphism invariance, iterated shortening to a geodesic within excess length $m$ at fellow-travelling constant $m K$ (and $2 K$ for excess $2$), finite connected graph FFTP, combinatorial tree FFTP with constant $1$, and sharpness of the constant $1$ on $K_2$.
5. **Cayley graph word distance and FFTP for groups (`Group.HasFFTPWith`, `Group.HasFFTP`)**: inversion isomorphism onto `SimpleGraph.rightCayley`, connectedness and word-length distance formulas from `Subgroup.closure S = ⊤`, `MulEquiv` invariance, finite-group FFTP, and FFTP with constant $1$ for `Multiplicative ℤ` over `Group.intSymmetricGenSet`.

**Main declarations**

- `SimpleGraph.WalkDistLe`, `SimpleGraph.walkDistLe_def`, `SimpleGraph.walkDistLe_iff`, `SimpleGraph.walkDistLe_iff_reachable_and_dist_le`, `SimpleGraph.Connected.walkDistLe_iff_dist_le`, `SimpleGraph.Iso.walkDistLe_iff`.
- `SimpleGraph.Walk.isGeodesic_iff_forall_length_le`, `SimpleGraph.Walk.isGeodesic_of_adj`, `SimpleGraph.Walk.IsGeodesic.take`, `SimpleGraph.Walk.IsGeodesic.drop`, `SimpleGraph.Walk.isGeodesic_map_iso_iff`.
- `SimpleGraph.Walk.AsyncFellowTravels`, `SimpleGraph.Walk.asyncFellowTravels_def`, `SimpleGraph.Walk.asyncFellowTravels_iff`, `SimpleGraph.Walk.AsyncFellowTravels.refl`, `SimpleGraph.Walk.AsyncFellowTravels.symm`, `SimpleGraph.Walk.AsyncFellowTravels.trans`, `SimpleGraph.Walk.AsyncFellowTravels.append`, `SimpleGraph.Walk.AsyncFellowTravels.append_left`, `SimpleGraph.Walk.AsyncFellowTravels.append_right`, `SimpleGraph.Walk.AsyncFellowTravels.map_iso`.
- `SimpleGraph.HasFFTPWith`, `SimpleGraph.HasFFTP`, `SimpleGraph.hasFFTP_iff_exists_nat`, `SimpleGraph.Iso.hasFFTPWith_iff`, `SimpleGraph.Iso.hasFFTP_iff`, `SimpleGraph.HasFFTPWith.exists_isGeodesic_of_length_le_dist_add`, `SimpleGraph.HasFFTPWith.exists_isGeodesic_of_length_le_dist_add_two`, `SimpleGraph.Connected.hasFFTP_of_finite`, `SimpleGraph.IsTree.hasFFTPWith_one`, `SimpleGraph.not_hasFFTPWith_zero_completeGraph_fin_two`.
- `SimpleGraph.mulCayleyRightCayleyInvIso`, `SimpleGraph.connected_mulCayley_of_closure_eq_top`, `SimpleGraph.dist_mulCayley_eq_wordLength`, `SimpleGraph.walkDistLe_mulCayley_iff_wordLength_le`, `MulEquiv.mulCayleyIso`, `Group.HasFFTPWith`, `Group.HasFFTP`, `MulEquiv.hasFFTPWith_iff`, `MulEquiv.hasFFTP_iff`, `Group.hasFFTP_of_finite`, `SimpleGraph.isTree_mulCayley_intSymmetricGenSet`, `Group.hasFFTPWith_one_intSymmetricGenSet`, `Group.hasFFTP_intSymmetricGenSet`.

**Literature-linked results**

- *theorem, exact match* — FFTP for finite groups and ℤ with its standard generating set, and group-isomorphism invariance. (3 declarations; Neumann & Shapiro 1995)

**Sources**: [Epstein, Cannon, Holt et al. 1992](https://doi.org/10.1201/9781439865699), *Word Processing in Groups*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Neumann & Shapiro 1995](https://doi.org/10.1007/bf01241129), *Automatic structures, rational growth, and geometrically finite hyperbolic groups*


### Globally Stable Graph Bicombings, Lazarovich's Bounds, and Graph End / Ray Invariants

`PaperLib.GroupTheory.GeometricGroupTheory.GraphBicombing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricGroupTheory/GraphBicombing.lean) · 64 public theorems · 19 definitions · 1,409 lines

Flags: 1 formalization caveat

This module develops rational bicombings on simple graphs `X : SimpleGraph V`, globally stable bicombings (`GSB1`--`GSB5`), Lazarovich's $\ell^\infty$ and local $\ell^1$ lower-bound lemmas, unconditional globally stable bicombings on trees and finite connected graphs, quasi-isometry invariance of `SimpleGraph.endCount`, König's isometric geodesic ray lemma (with nonemptiness of the sequential Gromov boundary), and Mineyev's bicombing predicate.

**Main declarations**

- `SimpleGraph.geodesicInterval`, `SimpleGraph.edgeNbhd`, `SimpleGraph.edgeBall`: graph geodesic intervals $[x, y]$ and combinatorial $r$-edge neighborhoods $\mathcal{N}_r(A)$ and balls.
- `SimpleGraph.IsRatBicombing`, `SimpleGraph.IsQuasigeodesicBicombingWith`, `SimpleGraph.IsQuasigeodesicBicombing`, `SimpleGraph.IsEquivariantBicombing`, `SimpleGraph.IsAntisymmetricBicombing`, `SimpleGraph.HasBoundedDefectWith`, `SimpleGraph.HasBoundedDefect`, `SimpleGraph.IsGloballyStableBicombing`: axioms `(GSB1)`--`(GSB5)` and their bundled conjunction, together with Remark 3.2 (`l1Norm_le_mul_dist_of_boundedDefect`), Remark 3.4 (`geodesicAvgBicombing`), tree bicombings (`IsTree.isGloballyStableBicombing_geodesicAvgBicombing`), and finite-graph bicombings (`Connected.isGloballyStableBicombing_geodesicAvgBicombing_of_finite`).
- `SimpleGraph.exists_linfNorm_bound_of_bicombing`, `SimpleGraph.one_le_l1Norm_restrictUnoriented_edgeBall`, `SimpleGraph.exists_posCoeff_lower_bound_edgeBall_of_isQuasiTransitive`: Lazarovich's Section 3 lemmas (uniform $\ell^\infty$ bound, local $\ell^1 \ge 1$ lower bound on balls of radius $2\delta_1 + 1$, and uniform positive single-dart weight lower bound $\lambda^{-1}$).
- `SimpleGraph.endEquivOfQuasiIsometry`, `SimpleGraph.endCount_eq_of_isQuasiIsometry`, `SimpleGraph.Connected.exists_isometric_ray`, `SimpleGraph.nonempty_gromovBoundary_withGraphDist_of_infinite`, `SimpleGraph.HasMineyevBicombing`: quasi-isometry invariance of ends, König geodesic rays, nonempty Gromov boundaries, and Mineyev's bicombing predicate.

**Literature-linked results**

- *theorem, close match* — Global stability of geodesic-average bicombings on trees and finite graphs, l^∞/l^1 bounds, QI invariance of end counts, and König's isometric ray lemma. (6 declarations; Mineyev 2001; Mineyev 2002; Bridson & Haefliger 1999)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Ghys & de la Harpe 1990](https://doi.org/10.1007/978-1-4684-9167-8), *Sur les Groupes Hyperboliques d'après Mikhael Gromov*; [Mineyev 2001](https://doi.org/10.1007/pl00001686), *Straightening and bounded cohomology of hyperbolic groups*; [Mineyev 2002](https://doi.org/10.1093/qjmath/53.1.59), *Bounded cohomology characterizes hyperbolic groups*; [Mineyev, Monod & Shalom 2004](https://doi.org/10.1016/j.top.2004.01.008), *Ideal bicombings for hyperbolic groups and applications*; [Descombes & Lang 2015](https://doi.org/10.1007/s10711-014-9994-y), *Convex geodesic bicombings and hyperbolicity*


### Connected Branch-Set Graph Minors, Clique Minors, and Wagner Planarity

`PaperLib.GroupTheory.GeometricGroupTheory.GraphMinor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricGroupTheory/GraphMinor.lean) · 46 public theorems · 6 definitions · 561 lines

This module develops the theory of connected branch-set graph minors on `SimpleGraph`, finite and countably infinite clique minors, and Wagner planarity (exclusion of $K_5$ and $K_{3,3}$ as graph minors), together with planarity of the doubly infinite integer Hasse path graph `SimpleGraph.hasse` on `ℤ`:

1. **Connected branch-set minor models (`SimpleGraph.IsMinorModel`, `SimpleGraph.IsMinor`)**: reflexivity, full transitivity via unions of connected branch sets along witness edges, extension of injective adjacency-preserving maps, invariance under graph isomorphisms on both sides, and vertex-cardinality monotonicity on finite graphs.
2. **Finite and countably infinite clique minors (`SimpleGraph.HasCliqueMinor`, `SimpleGraph.HasInfiniteCliqueMinor`, `SimpleGraph.IsKInfMinorFree`)**: minor monotonicity and heredity, embedding of arbitrary finite simple graphs into the countably infinite complete graph $K_\infty$ on `ℕ`, and $K_\infty$-minor-freeness of every finite graph and every graph excluding some finite minor.
3. **Wagner planarity and the integer Hasse path (`SimpleGraph.IsWagnerPlanar`, `SimpleGraph.hasse` on `ℤ`)**: minor heredity and isomorphism invariance of Wagner planarity, planarity of all graphs on at most `4` vertices, non-planarity of $K_5$, exclusion of $K_3$ in `SimpleGraph.hasse ℤ` via discrete intermediate-value interval convexity, and Wagner planarity of `SimpleGraph.hasse ℤ`.

**Main declarations**

- `SimpleGraph.IsMinorModel`, `SimpleGraph.IsMinor`: connected branch-set minor models and the graph minor relation, together with `SimpleGraph.isMinorModel_def`, `SimpleGraph.isMinorModel_iff`, `SimpleGraph.IsMinorModel.nonempty`, `SimpleGraph.IsMinorModel.connected`, `SimpleGraph.IsMinorModel.disjoint`, `SimpleGraph.IsMinorModel.exists_adj`, `SimpleGraph.IsMinorModel.connected_biUnion`, `SimpleGraph.IsMinorModel.comp`, `SimpleGraph.isMinor_def`, `SimpleGraph.isMinor_iff`, `SimpleGraph.IsMinor.refl`, `SimpleGraph.IsMinor.trans`, `SimpleGraph.IsMinor.of_injective_of_adj`, `SimpleGraph.Iso.isMinor_congr_left`, `SimpleGraph.Iso.isMinor_congr_right`, and `SimpleGraph.IsMinor.card_le`.
- `SimpleGraph.HasCliqueMinor`, `SimpleGraph.HasInfiniteCliqueMinor`, `SimpleGraph.IsKInfMinorFree`: finite $K_k$-minors, countably infinite $K_\infty$-minors, and $K_\infty$-minor-free graphs, together with `SimpleGraph.hasCliqueMinor_def`, `SimpleGraph.hasCliqueMinor_iff`, `SimpleGraph.HasCliqueMinor.le_card`, `SimpleGraph.hasInfiniteCliqueMinor_def`, `SimpleGraph.hasInfiniteCliqueMinor_iff`, `SimpleGraph.isKInfMinorFree_def`, `SimpleGraph.isKInfMinorFree_iff`, `SimpleGraph.HasInfiniteCliqueMinor.of_isMinor`, `SimpleGraph.IsKInfMinorFree.of_isMinor`, `SimpleGraph.Iso.hasInfiniteCliqueMinor_iff`, `SimpleGraph.Iso.isKInfMinorFree_iff`, `SimpleGraph.isMinor_top_nat_of_finite`, `SimpleGraph.isKInfMinorFree_of_not_isMinor_of_finite`, `SimpleGraph.isKInfMinorFree_of_not_hasCliqueMinor`, `SimpleGraph.isKInfMinorFree_of_finite`, `SimpleGraph.hasInfiniteCliqueMinor_top_nat`, and `SimpleGraph.not_isKInfMinorFree_top_nat`.
- `SimpleGraph.IsWagnerPlanar`: Wagner planarity (excluding $K_5$ and $K_{3,3}$ as minors), together with `SimpleGraph.isWagnerPlanar_def`, `SimpleGraph.isWagnerPlanar_iff`, `SimpleGraph.IsWagnerPlanar.not_isMinor_completeGraph_fin5`, `SimpleGraph.IsWagnerPlanar.not_isMinor_completeBipartiteGraph_fin3`, `SimpleGraph.IsWagnerPlanar.of_isMinor`, `SimpleGraph.Iso.isWagnerPlanar_iff`, `SimpleGraph.IsWagnerPlanar.isKInfMinorFree`, `SimpleGraph.isWagnerPlanar_of_card_le_four`, and `SimpleGraph.not_isWagnerPlanar_completeGraph_fin5`.
- `SimpleGraph.adj_hasse_int_iff`, `SimpleGraph.Walk.mem_support_hasse_of_min_le_of_le_max`, `SimpleGraph.not_isMinor_completeGraph_fin3_hasse_int`, `SimpleGraph.isWagnerPlanar_hasse_int`: adjacency characterization, discrete intermediate value property for linear Hasse walks, $K_3$-minor exclusion, and Wagner planarity of the doubly infinite integer Hasse path `SimpleGraph.hasse ℤ`.

**Literature-linked results**

- *theorem, exact match* — Minor closure of Wagner planarity, exclusion of K_∞ minors, non-planarity of K₅, and planarity of the doubly infinite integer path. (6 declarations; Diestel 2025; Wagner 1937)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Wagner 1937](https://doi.org/10.1007/bf01594196), *Über eine Eigenschaft der ebenen Komplexe*


### Rational Graph $1$-Chains, Boundary Maps, and $\ell^1$ / $\ell^\infty$ Norms

`PaperLib.GroupTheory.GeometricGroupTheory.GraphOneChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricGroupTheory/GraphOneChain.lean) · 126 public theorems · 15 definitions · 1,015 lines

This module formalizes the rational $1$-chain space $C_1(X; \mathbb{Q})$ on a simple graph `X : SimpleGraph V`, together with its oriented and unoriented supports, $\ell^1$ and $\ell^\infty$ norms, walk chains, unoriented-edge restrictions, equivariant group actions, the rational boundary map $\partial : C_1(X; \mathbb{Q}) \to C_0(X; \mathbb{Q})$, and $0$-chain $\ell^1$ norm identities.

**Main declarations**

- `SimpleGraph.RatOneChain`, `SimpleGraph.RatOneChain.signedCoeff`, `SimpleGraph.RatOneChain.posCoeff`, `SimpleGraph.RatOneChain.orientedSupport`, `SimpleGraph.RatOneChain.unorientedSupport`: skew-symmetric finitely supported rational dart functions (`c d.symm = -c d`) forming a `ℚ`-vector space, with positive weights and supports.
- `SimpleGraph.RatOneChain.singleDart`, `SimpleGraph.RatOneChain.walkChain`, `SimpleGraph.RatOneChain.restrictUnoriented`, `SimpleGraph.RatOneChain.mapIso`, `SimpleGraph.RatOneChain.smulChain`: elementary dart chains, walk $1$-chains, restriction to an unoriented edge set, isomorphism pushforward, and isometric group action on $1$-chains.
- `SimpleGraph.RatOneChain.l1Norm`, `SimpleGraph.RatOneChain.linfNorm`: $\ell^1$ and $\ell^\infty$ norms on $C_1(X; \mathbb{Q})$, with `l1Norm_eq_half_sum_abs`, triangle inequality, scalar homogeneity, and `posCoeff_le_linfNorm` / `linfNorm_le_l1Norm`.
- `SimpleGraph.RatOneChain.boundary`, `SimpleGraph.zeroChainAugmentation`, `SimpleGraph.zeroChainL1Norm`: rational boundary map $\partial(d) = d_+ - d_-$, $0$-chain augmentation $\varepsilon$, $0$-chain $\ell^1$ norm, disjoint-support $\ell^1$ additivity, and `SimpleGraph.RatOneChain.zeroChainL1Norm_boundary_le_two_mul_l1Norm`.

**Literature-linked results**

- *theorem, exact match* — Norm inequalities, telescoping boundary of walk chains, augmentation vanishing ε ∘ ∂ = 0, and boundedness ‖∂c‖₁ ≤ 2‖c‖₁. (4 declarations; Mineyev 2001; Geoghegan 2008)

**Sources**: [Geoghegan 2008](https://doi.org/10.1007/978-0-387-74614-2), *Topological Methods in Group Theory*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Mineyev 2001](https://doi.org/10.1007/pl00001686), *Straightening and bounded cohomology of hyperbolic groups*


### Half-Tree Density Dichotomy for Cocompact Trees, Base Case, and Sharpness Witnesses

`PaperLib.GroupTheory.GeometricGroupTheory.HalfTreeDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricGroupTheory/HalfTreeDensity.lean) · 12 public theorems · 27 definitions · 1,469 lines

This module proves the half-tree density dichotomy for cocompact trees together with its half-tree nesting corollaries, the regular involution Cayley tree base case, and hypothesis-sharpness counterexamples, under standard Lean axioms:

1. **Half-tree density dichotomy (`SimpleGraph.cocompactTree_isGeometricallyDense_or_focalCycle`)**: any nonempty, locally finite, leafless, cocompact simple tree `T` that is not isomorphic as an unrooted simple graph to any focal unfolding cycle tree `focalCycleTree hN k` (`N ≥ 1`, `∀ i, 1 ≤ k i`) has geometrically dense automorphism group (`T.IsGeometricallyDense`), yielding proper half-tree embeddings (`SimpleGraph.exists_aut_image_halfTree_ssubset_of_not_focalCycle`) and adjacent-endpoint capture (`SimpleGraph.exists_aut_adj_image_mem_halfTree_of_not_focalCycle`).
2. **Regular Cayley tree base case (`SimpleGraph.involutionCayleyTree`)**: `involutionCayleyTree α` is leafless whenever `2 ≤ Fintype.card α` (`SimpleGraph.isLeafless_involutionCayleyTree`), cocompact (`SimpleGraph.isCocompact_involutionCayleyTree`), and geometrically dense via generator permutations and left translations (`SimpleGraph.isGeometricallyDense_involutionCayleyTree`), instantiated on `*_{i : Fin 3} (ℤ/2ℤ)` (`SimpleGraph.involutionCayleyTree_fin_three_witness`).
3. **Hypothesis-sharpness counterexamples**: `SimpleGraph.pathGraph_three_sharpness` shows that `pathGraph 3` is a cocompact tree that fails leaflessness and geometric density, and `SimpleGraph.threeRayTree_sharpness` shows that the $3$-ray spider tree `SimpleGraph.threeRayTree` on `SimpleGraph.ThreeRayVertex` is a leafless tree that fails cocompactness and geometric density.

**Main declarations**

- `SimpleGraph.cocompactTree_isGeometricallyDense_or_focalCycle`
- `SimpleGraph.exists_aut_image_halfTree_ssubset_of_not_focalCycle`
- `SimpleGraph.exists_aut_adj_image_mem_halfTree_of_not_focalCycle`
- `SimpleGraph.isLeafless_involutionCayleyTree`
- `SimpleGraph.isCocompact_involutionCayleyTree`
- `SimpleGraph.isGeometricallyDense_involutionCayleyTree`
- `SimpleGraph.involutionCayleyTree_fin_three_witness`
- `SimpleGraph.pathGraph_three_sharpness`
- `SimpleGraph.ThreeRayVertex`, `SimpleGraph.threeRayTree`, `SimpleGraph.threeRayTree_adj_none_left`, `SimpleGraph.threeRayTree_adj_none_right`, `SimpleGraph.threeRayTree_adj_some`, `SimpleGraph.instLocallyFiniteThreeRayTree`, `SimpleGraph.threeRayTree_sharpness`

**Literature-linked results**

- *theorem, close match* — Half-tree density dichotomy for cocompact trees, proper half-tree nesting, geometric density of regular involution Cayley trees, and sharpness witnesses. (4 declarations; Caprace & De Medts 2011)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Meier 2008](https://doi.org/10.1017/cbo9781139167505), *Groups, Graphs and Trees*; [Caprace & De Medts 2011](https://doi.org/10.1007/s00031-011-9131-z), *Simple locally compact groups acting on trees and their germs of automorphisms*


### Rational $0$-Chain Markov Operators, Doeblin $\ell^1$-Contraction, and $1$-Chain Expectations

`PaperLib.GroupTheory.GeometricGroupTheory.HyperbolicStraightening.ChainContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricGroupTheory/HyperbolicStraightening/ChainContraction.lean) · 44 public theorems · 4 definitions · 579 lines

This module develops finitely supported rational $0$-chain operators (`V →₀ ℚ`), uniform finite-set probability $0$-chains (`SimpleGraph.unifZeroChain`), Markov kernel pushforwards on $0$-chains (`SimpleGraph.pushZeroChain`) and $1$-chains (`SimpleGraph.pushOneChain`), graph-isomorphism pushforwards (`SimpleGraph.Iso.mapZeroChain`), elementary finite geometric and arithmetico-geometric series bounds (`SimpleGraph.sum_pow_le_inv_one_sub`, `SimpleGraph.sum_succ_mul_pow_le_inv_sq_one_sub`), and the multivariate Doeblin $\ell^1$ contraction theorem (`SimpleGraph.zeroChainL1Norm_pushZeroChain_le_one_sub`) for augmentation-zero rational $0$-chains sharing a common positive-weight target vertex.

**Main declarations**

- `SimpleGraph.sum_pow_le_inv_one_sub`, `SimpleGraph.sum_succ_mul_pow_le_inv_sq_one_sub`: elementary finite partial-sum bounds $\sum_{k < n} r^k \le (1 - r)^{-1}$ and $\sum_{k < n} (k + 1) r^k \le (1 - r)^{-2}$ for $0 \le r < 1$.
- `SimpleGraph.zeroChainL1Norm_sub_le`, `SimpleGraph.zeroChainL1Norm_smul`, `SimpleGraph.zeroChainL1Norm_sum_le`, `SimpleGraph.zeroChainL1Norm_eq_augmentation_of_nonneg`: $\ell^1$ seminorm calculus on finitely supported rational $0$-chains.
- `SimpleGraph.Iso.mapZeroChain`, `SimpleGraph.RatOneChain.boundary_mapIso`: graph-isomorphism pushforward on rational $0$-chains and compatibility with `SimpleGraph.RatOneChain.boundary`.
- `SimpleGraph.unifZeroChain`: uniform rational probability $0$-chain on a finite vertex set, with augmentation $1$, $\ell^1$ norm $1$, and uniform point-mass lower bound.
- `SimpleGraph.pushZeroChain`, `SimpleGraph.zeroChainL1Norm_pushZeroChain_le_one_sub`: linear Markov kernel pushforward on $0$-chains and multivariate Doeblin $(1 - \eta)$ contraction on augmentation-zero $0$-chains.
- `SimpleGraph.pushOneChain`, `SimpleGraph.boundary_pushOneChain`, `SimpleGraph.l1Norm_pushOneChain_le`, `SimpleGraph.unorientedSupport_pushOneChain_subset`: linear expectation of rational $1$-chains against a rational $0$-chain, boundary commutation, $\ell^1$ bound, and support containment, together with concrete `Fin 2` non-vacuity witness `SimpleGraph.nonvacuity_zeroChainL1Norm_pushZeroChain_fin2`.

**Literature-linked results**

- *theorem, close match* — l¹ non-expansiveness, Doeblin contraction bound, boundary commutation, and l¹ norm bound for Markov pushforwards. (4 declarations; Mineyev 2001; Mineyev 2002)

**Sources**: [Ghys & de la Harpe 1990](https://doi.org/10.1007/978-1-4684-9167-8), *Sur les Groupes Hyperboliques d'après Mikhael Gromov*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Mineyev 2001](https://doi.org/10.1007/pl00001686), *Straightening and bounded cohomology of hyperbolic groups*; [Mineyev 2002](https://doi.org/10.1093/qjmath/53.1.59), *Bounded cohomology characterizes hyperbolic groups*


### Optional Stopping and Uniform Right-Lipschitz Stability of Raw Straightening

`PaperLib.GroupTheory.GeometricGroupTheory.HyperbolicStraightening.RightStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricGroupTheory/HyperbolicStraightening/RightStability.lean) · 4 public theorems · 2 definitions · 836 lines

This module establishes uniform right-Lipschitz stability of the raw straightened rational bicombing `SimpleGraph.rawStraighten` (`SimpleGraph.exists_l1Norm_rawStraighten_sub_le_mul_dist`) on locally finite connected quasi-transitive Gromov hyperbolic simple graphs. By stopping the `SimpleGraph.hatStepKernel` Markov walk upon first entry into concentric closed balls around `a` of shell spacing `120 * (30 * δ)` (`SimpleGraph.hitZeroChain`, `SimpleGraph.stoppedOneChain`) and exhibiting an $11$-step common-vertex Doeblin lower bound `(M₂⁻¹) ^ 11` across every shell, differences of augmentation $0$ contract exponentially as they travel toward `a`.

**Main declarations**

- `SimpleGraph.hitZeroChain`, `SimpleGraph.stoppedOneChain`, `SimpleGraph.hitZeroChain_zero`, `SimpleGraph.stoppedOneChain_zero`, `SimpleGraph.rawStraighten_eq_stoppedOneChain_add_hitZeroChain`: optional-stopping $0$-chain and $1$-chain operators and exact decomposition of `SimpleGraph.rawStraighten`.
- `SimpleGraph.exists_l1Norm_rawStraighten_sub_le_mul_dist`: uniform right-Lipschitz stability `(rawStraighten X δ a u - rawStraighten X δ a v).l1Norm ≤ C_R * X.dist u v`.

**Literature-linked results**

- *theorem, exact match* — Uniform right-Lipschitz l¹ stability ‖q(x, y) − q(x, y')‖₁ ≤ C · d(y, y') of raw straightened 1-chains. (2 declarations; Mineyev 2001; Mineyev 2002)

**Sources**: [Ghys & de la Harpe 1990](https://doi.org/10.1007/978-1-4684-9167-8), *Sur les Groupes Hyperboliques d'après Mikhael Gromov*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Mineyev 2001](https://doi.org/10.1007/pl00001686), *Straightening and bounded cohomology of hyperbolic groups*; [Mineyev 2002](https://doi.org/10.1093/qjmath/53.1.59), *Bounded cohomology characterizes hyperbolic groups*


### Concentric Sphere Flowers, Geodesic Pinching, and Stage-1 Busemann Contraction

`PaperLib.GroupTheory.GeometricGroupTheory.HyperbolicStraightening.SphereFlower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricGroupTheory/HyperbolicStraightening/SphereFlower.lean) · 25 public theorems · 6 definitions · 853 lines

This module develops combinatorial concentric-sphere flowers and inward Markov contractions on locally finite connected Gromov hyperbolic simple graphs `X : SimpleGraph V`. Starting from a unified positive integer hyperbolicity constant `δ ≥ 1` witnessing both Gromov four-point hyperbolicity of `X.WithGraphDist` and combinatorial `δ`-Rips slimness of geodesic triangles (`SimpleGraph.exists_rips_and_gromov_nat`), we prove:

1. **Closed vertex balls and quasi-transitive volume bounds (`SimpleGraph.closedVertBall`, `SimpleGraph.exists_card_closedVertBall_le_of_isQuasiTransitive`)**: finite closed metric balls in `V`, automorphism equivariance, and uniform cardinality bounds under `X.IsQuasiTransitive`.
2. **Symmetric tripod centers and concentric geodesic pinching (`SimpleGraph.IsRipsHyperbolicWith.exists_tripod_center`, `SimpleGraph.dist_sphereSlice_le_four_mul`)**: existence of a symmetric `2δ`-center `m` for any vertex triple `(a, b, c)`, and `4δ`-pinching on `SimpleGraph.sphereSlice X r u ·` whenever the integer Gromov product at `u` is at least `r`.
3. **Stage-1 sphere flowers and inward flow (`SimpleGraph.sphereFlower`, `SimpleGraph.sphereFlow`)**: `Aut(X)`-equivariant rational probability $0$-chains on `S(u, k_stop * (30 * δ))` staying within `8δ` of `[u, a]` and satisfying exponential left-basepoint contraction `zeroChainL1Norm (sphereFlow X δ k_stop u a - sphereFlow X δ k_stop u c) ≤ 2 * (1 - (M₁ : ℝ)⁻¹) ^ (M - 1 - k_stop)` whenever `2 * M * (30 * δ) + X.dist a c ≤ X.dist u a + X.dist u c` (`SimpleGraph.zeroChainL1Norm_sphereFlow_sub_le`).

**Main declarations**

- `SimpleGraph.exists_rips_and_gromov_nat`, `SimpleGraph.nat_gromov_four_point`, `SimpleGraph.IsRipsHyperbolicWith.exists_tripod_center`: unified integer Gromov/Rips hyperbolicity, integer Gromov-product ultrametric inequality, and symmetric tripod centers.
- `SimpleGraph.closedVertBall`, `SimpleGraph.mem_closedVertBall_iff`, `SimpleGraph.Iso.map_closedVertBall`, `SimpleGraph.exists_card_closedVertBall_le_of_isQuasiTransitive`: finite vertex balls and quasi-transitive cardinality bounds.
- `SimpleGraph.sphereSlice`, `SimpleGraph.sphereFlower`, `SimpleGraph.dist_sphereSlice_le_four_mul`, `SimpleGraph.sphereFlower_nonempty`, `SimpleGraph.card_sphereFlower_le`: geodesic sphere slices, `4δ`-thickened sphere flowers, pinching, and uniform cardinality bounds.
- `SimpleGraph.sphereFlow`, `SimpleGraph.sphereFlow_nonneg`, `SimpleGraph.zeroChainAugmentation_sphereFlow`, `SimpleGraph.zeroChainL1Norm_sphereFlow`, `SimpleGraph.Iso.mapZeroChain_sphereFlow`, `SimpleGraph.mem_support_sphereFlow_dist_and_slice`, `SimpleGraph.zeroChainL1Norm_sphereFlow_sub_le`: Stage-1 inward Markov flow and exponential contraction in the far basepoint.

**Literature-linked results**

- *theorem, close match* — Hyperbolic pinching diameter bounds on sphere slices/flowers and exponential l¹ contraction of the inward flow. (3 declarations; Mineyev 2001; Mineyev 2002)

**Sources**: [Ghys & de la Harpe 1990](https://doi.org/10.1007/978-1-4684-9167-8), *Sur les Groupes Hyperboliques d'après Mikhael Gromov*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Mineyev 2001](https://doi.org/10.1007/pl00001686), *Straightening and bounded cohomology of hyperbolic groups*; [Mineyev 2002](https://doi.org/10.1093/qjmath/53.1.59), *Bounded cohomology characterizes hyperbolic groups*


### Stage-2 Smeared Hat Kernels and Raw Straightened Rational Bicombings

`PaperLib.GroupTheory.GeometricGroupTheory.HyperbolicStraightening.StepChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricGroupTheory/HyperbolicStraightening/StepChain.lean) · 20 public theorems · 4 definitions · 650 lines

This module constructs the Stage-2 ball-smeared transition kernel `SimpleGraph.hatStepKernel`, the elementary step $1$-chain `SimpleGraph.hatStepChain`, and the fuel-stabilized raw straightened rational bicombing `SimpleGraph.rawStraighten` on locally finite connected Gromov hyperbolic simple graphs `X : SimpleGraph V`. We establish radial progress, $3 L_1$ geodesic-tube and index monotonicity, geodesic-step Doeblin lower bounds, exponential left-basepoint contraction, `(GSB1)`, `(GSB3)`, linear $\ell^1$ bounds, and uniform geodesic-neighborhood support containment.

**Main declarations**

- `SimpleGraph.hatStepKernel`, `SimpleGraph.hatStepKernel_nonneg`, `SimpleGraph.zeroChainAugmentation_hatStepKernel`, `SimpleGraph.zeroChainL1Norm_hatStepKernel`, `SimpleGraph.Iso.mapZeroChain_hatStepKernel`, `SimpleGraph.mem_support_hatStepKernel_bounds`, `SimpleGraph.mem_support_hatStepKernel_tube`, `SimpleGraph.inv_le_hatStepKernel_near_getVert`, `SimpleGraph.zeroChainL1Norm_hatStepKernel_sub_le`: Stage-2 smeared rational probability kernel, strict radial progress, geodesic-tube invariance, geodesic-step lower bound, and exponential left-basepoint contraction.
- `SimpleGraph.hatStepChain`, `SimpleGraph.boundary_hatStepChain`, `SimpleGraph.l1Norm_hatStepChain_le`, `SimpleGraph.mapIso_hatStepChain`: one-step rational $1$-chain, boundary identity, $\ell^1$ bound, and automorphism equivariance.
- `SimpleGraph.rawStraighten`, `SimpleGraph.rawStraighten_of_lt`, `SimpleGraph.rawStraighten_of_ge`, `SimpleGraph.rawStraighten_self`, `SimpleGraph.isRatBicombing_rawStraighten`, `SimpleGraph.isEquivariantBicombing_rawStraighten`, `SimpleGraph.l1Norm_rawStraighten_le`, `SimpleGraph.unorientedSupport_rawStraighten_subset_edgeNbhd`: raw straightened rational bicombing, unfolding equations, `(GSB1)`, `(GSB3)`, linear $\ell^1$ bound, and support tube.

**Literature-linked results**

- *theorem, close match* — Equivariance, boundary condition, and uniform geodesic-tube support of the raw straightened bicombing. (4 declarations; Mineyev 2001; Mineyev 2002)

**Sources**: [Ghys & de la Harpe 1990](https://doi.org/10.1007/978-1-4684-9167-8), *Sur les Groupes Hyperboliques d'après Mikhael Gromov*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Mineyev 2001](https://doi.org/10.1007/pl00001686), *Straightening and bounded cohomology of hyperbolic groups*; [Mineyev 2002](https://doi.org/10.1093/qjmath/53.1.59), *Bounded cohomology characterizes hyperbolic groups*


### Symmetric Leg Contraction, Antisymmetrization, and Mineyev's Globally Stable Bicombing

`PaperLib.GroupTheory.GeometricGroupTheory.HyperbolicStraightening.StraightenedBicombing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricGroupTheory/HyperbolicStraightening/StraightenedBicombing.lean) · 10 public theorems · 2 definitions · 634 lines

This module completes the finitary rational construction of Mineyev's globally stable bicombing on locally finite connected quasi-transitive Gromov hyperbolic simple graphs `X : SimpleGraph V`. Combining Stage-1 left-basepoint exponential contraction (`SimpleGraph.zeroChainL1Norm_hatStepKernel_sub_le`) with Stage-2 uniform right-Lipschitz stability (`SimpleGraph.exists_l1Norm_rawStraighten_sub_le_mul_dist`), we prove:

1. **Symmetric Tripod Leg Contraction (`SimpleGraph.exists_l1Norm_rawStraighten_leg_sub_le`)**: for any vertex quadruple `(x, y, z, m)` such that `m` lies within `2 * δ` of `[x, z]` and satisfies the approximate tree equality `X.dist y m + X.dist m z ≤ X.dist y z + 4 * δ`, the tripod leg difference between `(x, z, m)` and `(y, z, m)` of `SimpleGraph.rawStraighten` has uniformly bounded $\ell^1$ norm.
2. **Antisymmetrized Straightened Bicombing (`SimpleGraph.mineyevBicombing`)**: `mineyevBicombing X δ x y := (1 / 2 : ℚ) • (rawStraighten X δ x y - rawStraighten X δ y x)` satisfies `(GSB1)`--`(GSB5)` (`SimpleGraph.isGloballyStableBicombing_mineyevBicombing`), where bounded triangle defect `(GSB5)` follows from an exact three-fold cyclic cancellation identity around the symmetric tripod center `m` of `(a, b, c)`.
3. **Existence Theorem (`SimpleGraph.exists_isGloballyStableBicombing_of_isGromovHyperbolic`)**: every locally finite connected quasi-transitive Gromov hyperbolic simple graph supports a globally stable rational bicombing.

**Main declarations**

- `SimpleGraph.exists_l1Norm_rawStraighten_leg_sub_le`: uniform $\ell^1$ bound on tripod leg differences of `SimpleGraph.rawStraighten`.
- `SimpleGraph.mineyevBicombing`, `SimpleGraph.mineyevBicombing_def`, `SimpleGraph.mineyevBicombing_self`: antisymmetrized rational straightened bicombing.
- `SimpleGraph.isRatBicombing_mineyevBicombing`, `SimpleGraph.isEquivariantBicombing_mineyevBicombing`, `SimpleGraph.isAntisymmetricBicombing_mineyevBicombing`, `SimpleGraph.hasBoundedDefect_mineyevBicombing`, `SimpleGraph.isQuasigeodesicBicombingWith_mineyevBicombing`, `SimpleGraph.isGloballyStableBicombing_mineyevBicombing`: verification of `(GSB1)`--`(GSB5)`.
- `SimpleGraph.exists_isGloballyStableBicombing_of_isGromovHyperbolic`: main existence theorem.

**Literature-linked results**

- *theorem, exact match* — Verification of all five global stability axioms for Mineyev's rational bicombing on quasi-transitive Gromov hyperbolic graphs. (6 declarations; Mineyev 2001; Mineyev 2002)

**Sources**: [Ghys & de la Harpe 1990](https://doi.org/10.1007/978-1-4684-9167-8), *Sur les Groupes Hyperboliques d'après Mikhael Gromov*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Mineyev 2001](https://doi.org/10.1007/pl00001686), *Straightening and bounded cohomology of hyperbolic groups*; [Mineyev 2002](https://doi.org/10.1093/qjmath/53.1.59), *Bounded cohomology characterizes hyperbolic groups*


### Cayley Trees of Free Products of Involutions and Parity Subgroups

`PaperLib.GroupTheory.GeometricGroupTheory.InvolutionCayleyTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricGroupTheory/InvolutionCayleyTree.lean) · 46 public theorems · 8 definitions · 855 lines

This module develops the group-theoretic and combinatorial structure of the free product of order-$2$ cyclic groups $G_\alpha = *_{i \in \alpha} (\mathbb{Z}/2\mathbb{Z})$ together with its standard involutive generating set and Cayley graph $\Gamma_\alpha$:

1. **Free product of involutions (`Group.InvolutionFreeProduct`, `Group.involutionGen`, `Group.involutionGenSet`)**: canonical representation on `Monoid.CoprodI (fun _ : α ↦ Multiplicative (ZMod 2))`, order-$2$ and self-inverse laws, injectivity of generators, full generation `Subgroup.closure (involutionGenSet α) = ⊤`, and exact single-generator left/right reduced-word step and cancellation rules.
2. **Cayley tree and metric geometry (`SimpleGraph.involutionCayleyTree`, `SimpleGraph.isTree_involutionCayleyTree`)**: proof that `involutionCayleyTree α` is a connected acyclic simple graph (a combinatorial tree) for any generator type `α`, transitive left-multiplication graph automorphisms `SimpleGraph.involutionCayleyMulLeftIso`, exact geodesic distance `dist u v = Monoid.CoprodI.wordLen (u⁻¹ * v)`, local finiteness for `[Finite α]`, and exact regularity `(involutionCayleyTree α).IsRegularOfDegree (Fintype.card α)` for `[Fintype α]`.
3. **Subset parity homomorphisms (`Group.subsetParityHom`, `Group.subsetParitySubgroup`, `Group.evenParitySubgroup`)**: normal subgroups defined by parity of generator occurrences over any subset $A \subseteq \alpha$, having index $2$ when $A$ is nonempty and index $1$ when $A = \emptyset$, with `evenParitySubgroup α` coinciding with words of even length and inducing the tree's canonical bipartition across edges.
4. **Concrete witnesses**: regularity of degree $3$, tree structure, adjacency, non-adjacency, index-$2$ parity subgroups, and bipartition witness on `Fin 3`, plus degree-$0$ and index-$1$ degenerate boundary witnesses.

**Main declarations**

- `Group.InvolutionFreeProduct`, `Group.involutionGen`, `Group.involutionGenSet`, `Group.involutionGen_sq`, `Group.involutionGen_inv`, `Group.involutionGen_ne_one`, `Group.involutionGen_injective`, `Group.closure_involutionGenSet`, `Group.wordLen_involutionGen`, `Group.toWord_involutionGen_mul`, `Group.wordLen_mul_involutionGen_le_iff`.
- `SimpleGraph.involutionCayleyTree`, `SimpleGraph.involutionCayleyTree_adj`, `SimpleGraph.involutionCayleyMulLeftIso`, `SimpleGraph.dist_involutionCayleyTree_mul_left`, `SimpleGraph.connected_involutionCayleyTree`, `SimpleGraph.isAcyclic_involutionCayleyTree`, `SimpleGraph.isTree_involutionCayleyTree`, `SimpleGraph.dist_involutionCayleyTree_eq_wordLen`, `SimpleGraph.instLocallyFiniteInvolutionCayleyTree`, `SimpleGraph.degree_involutionCayleyTree`, `SimpleGraph.isRegularOfDegree_involutionCayleyTree`.
- `Group.subsetParityHom`, `Group.subsetParitySubgroup`, `Group.evenParitySubgroup`, `Group.instNormalSubsetParitySubgroup`, `Group.subsetParityHom_eq_ofAdd_countP`, `Group.index_subsetParitySubgroup_of_nonempty`, `Group.index_subsetParitySubgroup_empty`, `Group.mem_evenParitySubgroup_iff_even_wordLen`, `Group.not_mem_evenParitySubgroup_mul_involutionGen_iff`, `Group.mul_involutionGen_mem_subsetParitySubgroup_iff`, `SimpleGraph.adj_involutionCayleyTree_wordLen_cases`, `SimpleGraph.existsUnique_adj_wordLen_lt_of_ne_one`.

**Literature-linked results**

- *theorem, exact match* — Proof that the Cayley graph of *_{i ∈ α} (ℤ/2ℤ) is an |α|-regular tree with graph distance equal to reduced word length. (3 declarations; Serre 1980; Meier 2008)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Meier 2008](https://doi.org/10.1017/cbo9781139167505), *Groups, Graphs and Trees*


### Quiver Path Evaluation and Cannon--Gromov Markov Semigroup Codings

`PaperLib.GroupTheory.GeometricGroupTheory.MarkovCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricGroupTheory/MarkovCoding.lean) · 71 public theorems · 28 definitions · 964 lines

This module develops multiplicative path evaluation on quivers, finite rooted-path spheres, induced subquivers, bundled quiver isomorphisms, and Cannon--Gromov Markov codings for finitely generated monoids:

1. **Rooted quiver paths, finite path `Finset`s, and induced subquivers (`namespace Quiver`)**: rooted paths `Quiver.RootedPath` and `Quiver.RootedPath.weight` (built on Mathlib's `Quiver.Path.weight`), finite fixed-length path sets `Quiver.pathsOfLength` and `Quiver.rootedPathsOfLength` with `Quiver.card_rootedPathsOfLength`, and induced subquivers on `U : Set V` with canonical inclusion `Quiver.inducedIncl` and unique path lifting `Quiver.existsUnique_mapPath_inducedIncl`.
2. **Functoriality and quiver isomorphisms (`Quiver.Iso`)**: monoid-homomorphism compatibility `MonoidHom.map_quiverPath_weight` (building on `TauCeti`'s `Prefunctor.length_mapPath`, `Prefunctor.weight_mapPath`, and `Quiver.Path.weight_toPath`), bundled quiver isomorphisms `Quiver.Iso` with `Quiver.Iso.pathEquiv`, `Quiver.Iso.rootedPathEquiv`, `Quiver.Iso.rootedPathsOfLengthEquiv`, weight transport along `Quiver.Iso.pullbackLabelling`, and canonical finite index reindexing `Quiver.FinReindex` and `Quiver.finReindexIso`.
3. **Markov codings, spherical growth, and `[Nontrivial]` witnesses (`namespace Monoid`)**: arrow-label words `Quiver.Path.labelList`, `Monoid.IsMarkovCoding`, `Monoid.IsMarkovSemigroup`, submonoid generation `Monoid.IsMarkovCoding.closure_eq_top`, word-sphere equivalence `Monoid.IsMarkovCoding.wordSphereEquiv` and spherical growth identities `Monoid.IsMarkovCoding.card_wordSphere`, `Quiver.Iso` and canonical `Fin`-reindexing invariance, and the explicit 2-vertex Markov coding of `(Multiplicative ℕ, {Multiplicative.ofAdd 1})` paired with negative witnesses on `(Multiplicative ℕ, ∅)`.

**Main declarations**

- `Quiver.RootedPath`, `Quiver.RootedPath.weight`, `Quiver.pathsOfLength`, `Quiver.mem_pathsOfLength`, `Quiver.rootedPathsOfLength`, `Quiver.mem_rootedPathsOfLength`, `Quiver.card_rootedPathsOfLength`.
- `Quiver.instQuiverSetElem`, `Quiver.inducedIncl`, `MonoidHom.map_quiverPath_weight`, `Prefunctor.mapPath_injective`, `Quiver.weight_mapPath_inducedIncl`, `Quiver.existsUnique_mapPath_inducedIncl`.
- `Quiver.Iso`, `Quiver.Iso.toPrefunctor`, `Quiver.Iso.refl`, `Quiver.Iso.symm`, `Quiver.Iso.trans`, `Quiver.Iso.pullbackLabelling`, `Quiver.Iso.pathEquiv`, `Quiver.Iso.rootedPathEquiv`, `Quiver.Iso.rootedPathsOfLengthEquiv`, `Quiver.Iso.card_rootedPathsOfLength`, `Quiver.FinReindex`, `Quiver.finReindexIso`.
- `Quiver.Path.labelList`, `Quiver.Path.isWordOver_labelList`, `Quiver.Path.weight_mem_closure`, `Monoid.IsMarkovCoding`, `Monoid.IsMarkovSemigroup`, `Monoid.IsMarkovCoding.closure_eq_top`, `Monoid.IsMarkovCoding.wordSphereEquiv`, `Monoid.IsMarkovCoding.card_wordSphere`, `Monoid.IsMarkovCoding.map_iso`, `Monoid.IsMarkovCoding.finReindex`, `Monoid.IsMarkovCoding.isMarkovSemigroup`.
- `Monoid.NatMarkovQuiver`, `Monoid.natMarkovRoot`, `Monoid.natMarkovLabel`, `Monoid.isMarkovCoding_natMarkov`, `Monoid.isMarkovSemigroup_singleton_ofAdd_one`, `Monoid.not_isMarkovCoding_empty`, `Monoid.not_isMarkovSemigroup_empty`, `Monoid.exists_nontrivial_isMarkovCoding`, `Monoid.exists_nontrivial_not_isMarkovCoding`, `Monoid.exists_nontrivial_isMarkovSemigroup`, `Monoid.exists_nontrivial_not_isMarkovSemigroup`.

**Literature-linked results**

- *theorem, exact match* — Cardinality equality between n-spheres in a Markov monoid and length-n rooted paths in its coding quiver. (2 declarations; Cannon 1984; Gromov 1987)

**Sources**: [Epstein, Cannon, Holt et al. 1992](https://doi.org/10.1201/9781439865699), *Word Processing in Groups*; [Ghys & de la Harpe 1990](https://doi.org/10.1007/978-1-4684-9167-8), *Sur les Groupes Hyperboliques d'après Mikhael Gromov*; [Cannon 1984](https://doi.org/10.1007/bf00146825), *The combinatorial structure of cocompact discrete hyperbolic groups*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*


### The Milnor--Schwarz Lemma for Transitive Graph Actions

`PaperLib.GroupTheory.GeometricGroupTheory.MilnorSchwarz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricGroupTheory/MilnorSchwarz.lean) · 53 public theorems · 6 definitions · 690 lines

This module establishes $0$-rough geodesicity of group word-metric spaces (`Group.WithWordDist`) and connected simple-graph edge-path metric spaces (`SimpleGraph.WithGraphDist`), formalizes isometric group actions on simple graphs (`SimpleGraph.IsIsometricAction`) together with the unit displacement subset (`SimpleGraph.unitDisplacementSet`), and proves the combinatorial, topological, and hyperbolic forms of the Milnor--Schwarz lemma for vertex-transitive graph actions.

**Main declarations**

- `Group.isRoughlyGeodesicWith_zero_withWordDist`, `Group.instIsRoughlyGeodesicWithWordDist`: $0$-rough geodesicity of `(G, d_A)` for any generating subset $A \subseteq G$.
- `SimpleGraph.realDist`, `SimpleGraph.WithGraphDist`, `SimpleGraph.metricSpaceWithGraphDist`, `SimpleGraph.instMetricSpaceWithGraphDist`, `SimpleGraph.isRoughlyGeodesicWith_zero_withGraphDist`, `SimpleGraph.instIsRoughlyGeodesicWithGraphDist`: real edge-path distance and $0$-roughly geodesic metric space structure on connected simple graphs.
- `SimpleGraph.IsIsometricAction`, `SimpleGraph.mulActionIso`, `SimpleGraph.unitDisplacementSet`, `SimpleGraph.isIsometricAction_completeGraph_perm_fin2`, `SimpleGraph.not_isIsometricAction_singleEdge_perm_fin3`: isometric graph actions, bundled automorphisms, the unit displacement subset $S_{v_0}$, and `[Nontrivial]` witnesses.
- `SimpleGraph.exists_mem_unitDisplacementSet_pow_smul_eq`, `SimpleGraph.Connected.mem_unitDisplacementSet_pow_dist_succ`, `SimpleGraph.Connected.closure_unitDisplacementSet_eq_top`, `SimpleGraph.Connected.isSymmetricGeneratingSet_unitDisplacementSet`, `SimpleGraph.Connected.wordDist_unitDisplacementSet_sub_one_le_realDist`, `SimpleGraph.Connected.realDist_le_wordDist_unitDisplacementSet`, `SimpleGraph.isQuasiIsometry_orbit_unitDisplacementSet`: walk lifting, symmetric generation by $S_{v_0}$, exact two-sided orbit-distance bounds, and $(1, 1)$-quasi-isometry of the orbit map.
- `SimpleGraph.isQuasiIsometry_orbit_of_bounded`, `SimpleGraph.exists_isQuasiIsometry_orbit_of_bounded`, `SimpleGraph.isQuasiIsometric_withWordDist_of_bounded`, `SimpleGraph.exists_isQuasiIsometry_orbit_of_isCoarselyBoundedNhds`, `SimpleGraph.exists_isQuasiIsometry_orbit_of_separableSpace`, `SimpleGraph.exists_isQuasiIsometry_orbit_of_openSubgroup`, `SimpleGraph.isNonElementaryHyperbolic_withWordDist_iff_of_bounded`, `SimpleGraph.isNonElementaryHyperbolic_withWordDist_of_bounded`: combinatorial, Rosendal topological, and non-elementary Gromov hyperbolic Milnor--Schwarz theorems.

**Literature-linked results**

- *theorem, exact match* — Švarc–Milnor quasi-isometry between orbit map and word metric, Rosendal coarse-boundedness variant, and transfer of non-elementary hyperbolicity. (5 declarations; Milnor 1968; Bridson & Haefliger 1999; Rosendal 2021)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Löh 2017](https://doi.org/10.1007/978-3-319-72254-2), *Geometric Group Theory*; [Rosendal 2021](https://doi.org/10.1017/9781108903547), *Coarse Geometry of Topological Groups*; [Milnor 1968](https://doi.org/10.4310/jdg/1214501132), *A note on curvature and fundamental group*


### Mineyev's Globally Stable Bicombing Theorem, Models, and Sharpness

`PaperLib.GroupTheory.GeometricGroupTheory.MineyevBicombing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricGroupTheory/MineyevBicombing.lean) · 6 public theorems · 0 definitions · 141 lines

This module proves Mineyev's rational straightening theorem (`SimpleGraph.mineyev_exists_isGloballyStableBicombing`) on locally finite connected quasi-transitive Gromov hyperbolic simple graphs via the finitary rational Markov straightening construction in `PaperLib.GroupTheory.GeometricGroupTheory.HyperbolicStraightening.*`, derives its cocompact group-action corollary (`SimpleGraph.exists_isGloballyStableBicombing_of_action`), and proves base-case witnesses (finite connected graphs via `geodesicAvgBicombing`, combinatorial trees via `geodesicAvgBicombing` with $0$-hyperbolicity) and hypothesis-sharpness counterexamples (dropping `[Fact X.Connected]` on `⊥ : SimpleGraph (Fin 2)` and more generally on any disconnected graph) under standard Lean axioms.

**Main declarations**

- `SimpleGraph.mineyev_exists_isGloballyStableBicombing`, `SimpleGraph.exists_isGloballyStableBicombing_of_action`: Mineyev's globally stable rational bicombing theorem and its cocompact group-action corollary.
- `SimpleGraph.exists_isGloballyStableBicombing_of_finite`, `SimpleGraph.IsTree.exists_isGloballyStableBicombing`, `SimpleGraph.not_exists_isGloballyStableBicombing_of_not_preconnected`, `SimpleGraph.not_exists_isGloballyStableBicombing_bot_fin_two`: base-case theorems and connectedness-sharpness counterexamples proved under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Mineyev's existence theorem for globally stable rational bicombings on hyperbolic graphs and necessity of connectedness. (5 declarations; Mineyev 2001; Mineyev 2002)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Ghys & de la Harpe 1990](https://doi.org/10.1007/978-1-4684-9167-8), *Sur les Groupes Hyperboliques d'après Mikhael Gromov*; [Mineyev 2001](https://doi.org/10.1007/pl00001686), *Straightening and bounded cohomology of hyperbolic groups*; [Mineyev 2002](https://doi.org/10.1093/qjmath/53.1.59), *Bounded cohomology characterizes hyperbolic groups*


### Normal Cayley Graphs and Automorphism Normalizer Decomposition

`PaperLib.GroupTheory.GeometricGroupTheory.NormalCayley` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricGroupTheory/NormalCayley.lean) · 40 public theorems · 11 definitions · 1,192 lines

This module develops Xu's and Godsil's characterization of normal Cayley graphs on arbitrary (possibly infinite, not necessarily finitely generated) groups $H$ via the right-action simple Cayley graph `SimpleGraph.rightCayley S`:

1. **Right regular representation**: `SimpleGraph.rightCayleyRightRegHom` embeds $H$ into `rightCayley S ≃g rightCayley S` via $\gamma \mapsto (x \mapsto x \gamma^{-1})$, with image `SimpleGraph.rightCayleyRightRegSubgroup S`.
2. **Setwise-stabilizing group automorphisms**: `MulAut.stabilizingSetSubgroup S` consists of all $f \in \mathrm{Aut}(H)$ satisfying $f(S) = S$, embedding via `MulAut.stabilizingSetHom S` onto `SimpleGraph.rightCayleyAutSetSubgroup S`. Conjugating `rightCayleyRightRegHom S γ` by `stabilizingSetHom S f` produces `rightCayleyRightRegHom S (f γ)`, placing both subgroups in the normalizer of `rightCayleyRightRegSubgroup S` with trivial intersection; when $S^{-1} = S$, `rightCayleyAutSetSubgroup S` equals the intersection of the stabilizer of $1_H$ with the normalizer of `rightCayleyRightRegSubgroup S`.
3. **Normality and semidirect-product decompositions**: `SimpleGraph.IsNormalCayley S` holds when `rightCayleyRightRegSubgroup S` is normal in `rightCayley S ≃g rightCayley S`. Whenever $S^{-1} = S$, the normalizer of `rightCayleyRightRegSubgroup S` decomposes constructively as the internal semidirect product of `rightCayleyRightRegSubgroup S` and `rightCayleyAutSetSubgroup S`, and is computably isomorphic to $H \rtimes \mathrm{Aut}(H, S)$ (`SimpleGraph.normalizerMulEquivSemidirectProduct`), yielding equivalent criteria and the full automorphism isomorphism `SimpleGraph.mulEquivSemidirectProductOfIsNormalCayley` when `IsNormalCayley S` holds.
4. **Concrete and sharpness witnesses**: on `Equiv.Perm (Fin 3)`, the $2$-transposition generating set $\{ (0\; 1), (1\; 2) \}$ gives a normal Cayley graph ($C_6$) on a non-abelian group, whereas all $3$ transpositions yield a non-normal symmetric generating set ($K_{3,3}$); on `Multiplicative (ZMod 3)` with $S = \{1\}$, $S^{-1} \neq S$ and inversion witnesses strict failure of the normalizer decomposition without symmetry.

**Main declarations**

- `SimpleGraph.rightCayleyRightRegHom`, `SimpleGraph.rightCayleyRightRegHom_def`, `SimpleGraph.rightCayleyRightRegHom_apply`, `SimpleGraph.rightCayleyRightRegHom_symm_apply`, `SimpleGraph.rightCayleyRightRegHom_injective`, `SimpleGraph.rightCayleyRightRegSubgroup`, `SimpleGraph.rightCayleyRightRegSubgroup_def`, `SimpleGraph.mem_rightCayleyRightRegSubgroup_iff`.
- `MulAut.stabilizingSetSubgroup`, `MulAut.stabilizingSetSubgroup_def`, `MulAut.mem_stabilizingSetSubgroup_iff`, `MulAut.stabilizingSetHom`, `MulAut.stabilizingSetHom_def`, `MulAut.stabilizingSetHom_apply`, `MulAut.stabilizingSetHom_apply_one`, `MulAut.stabilizingSetHom_symm_apply`, `MulAut.stabilizingSetHom_injective`.
- `SimpleGraph.rightCayleyAutSetSubgroup`, `SimpleGraph.rightCayleyAutSetSubgroup_def`, `SimpleGraph.mem_rightCayleyAutSetSubgroup_iff`, `SimpleGraph.mem_rightCayleyAutSetSubgroup_of_fix_one_mulAut`, `SimpleGraph.stabilizingSetHom_mul_rightCayleyRightRegHom_mul_inv`, `SimpleGraph.rightCayleyRightRegSubgroup_le_normalizer`, `SimpleGraph.rightCayleyAutSetSubgroup_le_normalizer`, `SimpleGraph.disjoint_rightCayleyRightRegSubgroup_autSetSubgroup`, `SimpleGraph.rightCayleyAutSetSubgroup_eq_stabilizer_inf_normalizer`.
- `SimpleGraph.IsNormalCayley`, `SimpleGraph.isNormalCayley_def`, `SimpleGraph.isNormalCayley_iff`, `SimpleGraph.normalizer_rightCayleyRightRegSubgroup`, `SimpleGraph.isComplement'_normalizer_rightCayleyRightRegSubgroup`, `SimpleGraph.existsUnique_mem_normalizer_eq_mul`, `SimpleGraph.normalizerMulEquivSemidirectProduct`, `SimpleGraph.isNormalCayley_iff_sup_eq_top`, `SimpleGraph.isNormalCayley_iff_isComplement'`, `SimpleGraph.mulEquivSemidirectProductOfIsNormalCayley`, `SimpleGraph.card_aut_rightCayley_of_isNormalCayley`.
- `SimpleGraph.isSymmetricGeneratingSet_perm_fin_three_path`, `SimpleGraph.isNormalCayley_perm_fin_three_path`, `SimpleGraph.isSymmetricGeneratingSet_perm_fin_three_isSwap`, `SimpleGraph.not_isNormalCayley_perm_fin_three_isSwap`, `SimpleGraph.zmod_three_singleton_one_hSymm_sharpness`.

**Literature-linked results**

- *theorem, exact match* — Godsil's normalizer theorem, Xu's characterization of normal Cayley graphs, automorphism-order formula, and S₃ witnesses. (5 declarations; Godsil 1981; Xu 1998)

**Sources**: [Meier 2008](https://doi.org/10.1017/cbo9781139167505), *Groups, Graphs and Trees*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Xu 1998](https://doi.org/10.1016/s0012-365x(97)00152-0), *Automorphism groups and isomorphisms of Cayley digraphs*; [Godsil 1981](https://doi.org/10.1007/bf02579330), *On the full automorphism group of a graph*


### Non-Edge-Collapsing Equivalence Relations, Quiver Quotients, and Unfolding Isomorphisms

`PaperLib.GroupTheory.GeometricGroupTheory.QuiverQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricGroupTheory/QuiverQuotient.lean) · 42 public theorems · 38 definitions · 1,134 lines

This module develops rooted quiver isomorphisms, non-edge-collapsing equivalence relations, quotient quivers, and the unfolding-tree isomorphism criterion for arbitrary universe-polymorphic quivers (`Quiver.{v} V`):

1. **Quiver and rooted quiver isomorphisms (`Quiver.Equiv`, `Quiver.RootedEquiv`, `Quiver.IsRootedGraph`, `Quiver.IsSourceFree`)**: composition, underlying simple-graph isomorphisms, outgoing-star bijectivity, rootedness, source-freeness, and strong-connectivity bridges.
2. **Non-edge-collapsing relations and quotients (`Quiver.NonEdgeCollapsingRel`, `Quiver.NecQuotient`, `Quiver.IsNonRedundant`)**: quotient quiver `NecQuotient rel` with outgoing-star bijective projection `NecQuotient.proj rel`, preservation of rootedness, sink-freeness, and source-freeness, and the factorisation theorem for star-bijective epimorphisms (`Quiver.necQuotientEquivOfSurjectiveStarBij`).
3. **Coarsest n.e.c. relation and unfolding equivalence (`Quiver.UnfoldingEquivRel`, `Quiver.coarsestNecRel`, `Quiver.unfolding_iso_iff_exists_necQuotient_iso`, `Quiver.isNonRedundant_iff_unfolding_injective`, `Quiver.exists_rootPreserving_nonRedundant_necQuotient`)**: two rooted graphs have isomorphic unfolding trees iff they admit isomorphic rooted n.e.c. quotients, a quiver is non-redundant iff distinct vertices have non-isomorphic unfolding trees, and isolating a root with no incoming arrows yields a quotient non-redundant away from the root.
4. **Concrete witnesses (`Quiver.twoCycleNecQuotient_equiv_oneLoop`, `Quiver.twoLoopQuiver_isNonRedundant`)**: quotient collapse of a 2-vertex directed cycle onto a 1-vertex single-loop quiver and non-redundancy of a disconnected 2-loop quiver.

**Main declarations**

- `Quiver.homCongr`, `Quiver.starTransport`, `Quiver.Equiv.comp`, `Quiver.Equiv.underlyingGraphIso`, `Quiver.Equiv.star_bijective`.
- `Quiver.RootedEquiv`, `Quiver.RootedEquiv.refl`, `Quiver.RootedEquiv.symm`, `Quiver.RootedEquiv.trans`.
- `Quiver.IsRootedGraph`, `Quiver.IsSourceFree`, `Quiver.hasNoSinks_iff_nonempty_star`, `Quiver.subsingleton_weaklyConnectedComponent_of_isStronglyConnected`, `Quiver.IsStronglyConnected.isSourceFree_of_hasNoSinks`.
- `Quiver.NonEdgeCollapsingRel`, `Quiver.NonEdgeCollapsingRel.id`, `Quiver.NecQuotient`, `Quiver.NecQuotient.proj`, `Quiver.NecQuotient.proj_star_bijective`, `Quiver.IsNonRedundant`, `Quiver.necQuotientEquivOfSurjectiveStarBij`.
- `Quiver.unfoldingEquivOfStarBij`, `Quiver.unfoldingEquivOfNecQuotient`, `Quiver.unfoldingEquivOfRootedEquiv`, `Quiver.UnfoldingEquivRel`, `Quiver.coarsestNecRel`, `Quiver.unfolding_iso_iff_exists_necQuotient_iso`, `Quiver.isNonRedundant_iff_unfolding_injective`, `Quiver.isNonRedundant_necQuotient_coarsestNecRel`, `Quiver.exists_rootPreserving_nonRedundant_necQuotient`.
- `Quiver.twoCycleNecQuotient_equiv_oneLoop`, `Quiver.twoLoopQuiver_isNonRedundant`.

**Literature-linked results**

- *theorem, close match* — Unfolding-tree isomorphism iff existence of isomorphic rooted n.e.c. quotients, and characterization of non-redundancy via distinct vertex unfoldings. (4 declarations; Abrams, Ara & Siles Molina 2017)

**Sources**: [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*


### Roughly Geodesic Spaces, Discrete Morse Stability, and Non-Elementary Hyperbolicity

`PaperLib.GroupTheory.GeometricGroupTheory.RoughlyGeodesic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricGroupTheory/RoughlyGeodesic.lean) · 29 public theorems · 6 definitions · 1,005 lines

This module develops roughly geodesic pseudometric spaces (`Metric.IsRoughlyGeodesicWith`, `Metric.IsRoughlyGeodesic`), elementary embeddability into $\mathbb{R}$ (`Metric.IsElementarilyEmbeddable`), and non-elementary Gromov hyperbolicity (`Metric.IsNonElementaryHyperbolic`). We prove dyadic chain Gromov-product bounds, discrete Morse stability of quasi-geodesics in $\delta$-hyperbolic spaces, pullback of Gromov hyperbolicity along quasi-isometric embeddings between roughly geodesic spaces, invariance of non-elementary hyperbolicity under rough isometries and quasi-isometries, and `[Nontrivial]` positive and negative witnesses on $\mathbb{R}$, $\mathbb{Z}$, $\{2^n : n \in \mathbb{N}\}$, and `Metric.ThreeRayStar`.

**Main declarations**

- `Metric.IsRoughlyGeodesicWith`, `Metric.IsRoughlyGeodesic`, `Metric.isRoughlyGeodesicWith_one_real`, `Real.instIsRoughlyGeodesic`, `Metric.isRoughlyGeodesicWith_zero_int`, `Int.instIsRoughlyGeodesic`, `Metric.instNontrivialSubtypeTwoPow`, `Metric.not_isRoughlyGeodesic_subtype_two_pow`.
- `Metric.IsElementarilyEmbeddable`, `Metric.IsQuasiIsometricEmbedding.isElementarilyEmbeddable`, `Metric.IsQuasiIsometry.isElementarilyEmbeddable_iff`, `Metric.IsQuasiIsometric.isElementarilyEmbeddable_iff`, `Metric.isElementarilyEmbeddable_real`, `Metric.isElementarilyEmbeddable_int`, `Metric.IsNonElementaryHyperbolic`.
- `Metric.IsGromovHyperbolicWith.le_gromovProduct_of_chain`, `Metric.IsGromovHyperbolicWith.exists_morse_bound`, `Metric.IsQuasiIsometricEmbedding.isGromovHyperbolic_of_isRoughlyGeodesic`, `Metric.IsQuasiIsometry.isGromovHyperbolic_iff`, `Metric.IsQuasiIsometric.isGromovHyperbolic_iff`, `Metric.IsQuasiIsometry.isNonElementaryHyperbolic_iff_of_one`, `Metric.IsQuasiIsometry.isNonElementaryHyperbolic_iff`, `Metric.IsQuasiIsometric.isNonElementaryHyperbolic_iff`.
- `Metric.not_isNonElementaryHyperbolic_int`, `Metric.ThreeRayStar`, `Metric.instMetricSpaceThreeRayStar`, `Metric.instNontrivialThreeRayStar`, `Metric.isRoughlyGeodesicWith_zero_threeRayStar`, `Metric.instIsRoughlyGeodesicThreeRayStar`, `Metric.isGromovHyperbolicWith_zero_threeRayStar`, `Metric.instIsGromovHyperbolicThreeRayStar`, `Metric.not_isElementarilyEmbeddable_threeRayStar`, `Metric.instIsNonElementaryHyperbolicThreeRayStar`.

**Literature-linked results**

- *theorem, exact match* — Morse quasigeodesic stability lemma and quasi-isometry invariance of Gromov hyperbolicity and non-elementary hyperbolicity. (5 declarations; Bridson & Haefliger 1999; Gromov 1987)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Ghys & de la Harpe 1990](https://doi.org/10.1007/978-1-4684-9167-8), *Sur les Groupes Hyperboliques d'après Mikhael Gromov*; [Löh 2017](https://doi.org/10.1007/978-3-319-72254-2), *Geometric Group Theory*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*


### Schreier Graphs, Combinatorial End Counts, and Ends of Group Pairs

`PaperLib.GroupTheory.GeometricGroupTheory.SchreierGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricGroupTheory/SchreierGraph.lean) · 51 public theorems · 18 definitions · 1,381 lines

Flags: 1 formalization caveat

This module develops combinatorial end counts of simple graphs and multigraphs, their exact identification with inverse-limit and Halin--Diestel ends on locally finite preconnected graphs, stabilization of finite end spaces, star-of-rays end counts, right-action and right-coset Schreier graphs (both as edge-labelled `Graph` multigraphs and as `SimpleGraph`s), Scott's generating-set invariance theorem for ends of group pairs `(Γ, H)`, and concrete witnesses (`K₂`, `ℤ`, `ℤ × ℤ`):

1. **Combinatorial end count**: `SimpleGraph.endCount`, `Graph.endCount`, isomorphism invariance, finiteness vanishing, and multigraph invariance under loops and parallel edges.
2. **Inverse-limit and ray ends**: universe-polymorphic surjectivity of evaluation on infinite complement components (`SimpleGraph.eval_end_surjective_infinite_componentCompl`), exact cardinality identity `SimpleGraph.endCount_eq_enatCard_end` and `SimpleGraph.endCount_eq_enatCard_graphEnd`, finite-end stabilization `SimpleGraph.exists_finset_end_bijective_infinite_componentCompl`, one-ended characterization `SimpleGraph.endCount_eq_one_iff_isOneEnded`, and the ray-decomposition formula `SimpleGraph.endCount_eq_of_ray_decomposition`.
3. **Schreier graphs**: edge-labelled multigraph `Graph.rightSchreier` and simple graph `SimpleGraph.rightSchreier` for a right group action `MulAction Γᵐᵒᵖ X`, canonical `toSimpleGraph` isomorphism, trivial-action invariance `SimpleGraph.rightSchreier_union_of_trivial`, local finiteness and connectedness, right-coset action on `Quotient (QuotientGroup.rightRel H)`, `Graph.cosetSchreier`, `SimpleGraph.cosetSchreier`, and isomorphism `SimpleGraph.cosetSchreierBotIsoRightCayley` onto `SimpleGraph.rightCayley`.
4. **Bounded-distance invariance and Scott's theorem**: `SimpleGraph.endEquivOfBoundedDist`, `SimpleGraph.endCount_eq_of_boundedDist`, `SimpleGraph.endCount_rightSchreier_eq_of_closure_eq`, `SimpleGraph.endCount_cosetSchreier_eq`, and `Group.pairEndCount` with `Group.pairEndCount_eq_endCount_cosetSchreier`.
5. **Concrete witnesses**: `SimpleGraph.endCount_completeGraph_fin2`, `SimpleGraph.endCount_hasse_int`, `SimpleGraph.endCount_rightCayley_int_singleton`, `Group.pairEndCount_int_bot`, `SimpleGraph.endCount_rightCayley_intProd`, `SimpleGraph.isOneEnded_rightCayley_intProd`, and `Group.pairEndCount_intProd_bot`.

**Main declarations**

- `SimpleGraph.endCount`, `SimpleGraph.endCount_def`, `SimpleGraph.Iso.endCount_eq`, `SimpleGraph.endCount_eq_zero_of_finite`, `Graph.endCount`, `Graph.endCount_def`, `Graph.endCount_eq_of_toSimpleGraph_eq`.
- `SimpleGraph.endEval`, `SimpleGraph.eval_end_surjective_infinite_componentCompl`, `SimpleGraph.endCount_eq_enatCard_end`, `SimpleGraph.endCount_eq_enatCard_graphEnd`, `SimpleGraph.finite_end_iff_endCount_lt_top`, `SimpleGraph.one_le_endCount_of_infinite`, `SimpleGraph.endCount_eq_one_iff_isOneEnded`, `SimpleGraph.exists_finset_end_bijective_infinite_componentCompl`, `SimpleGraph.endCount_eq_of_ray_decomposition`.
- `Graph.rightSchreier`, `SimpleGraph.rightSchreier`, `Graph.rightSchreierToSimpleGraphIso`, `SimpleGraph.rightSchreier_union_inv`, `SimpleGraph.rightSchreier_union_of_trivial`, `SimpleGraph.locallyFiniteRightSchreier`, `SimpleGraph.connected_rightSchreier`, `QuotientGroup.instMulActionOpRightRel`, `QuotientGroup.instIsPretransitiveOpRightRel`, `Graph.cosetSchreier`, `SimpleGraph.cosetSchreier`, `SimpleGraph.cosetSchreierBotIsoRightCayley`.
- `SimpleGraph.endEquivOfBoundedDist`, `SimpleGraph.endCount_eq_of_boundedDist`, `SimpleGraph.endCount_rightSchreier_eq_of_closure_eq`, `SimpleGraph.endCount_cosetSchreier_eq`, `Group.pairEndCount`, `Group.pairEndCount_eq_endCount_cosetSchreier`.
- `SimpleGraph.endCount_completeGraph_fin2`, `SimpleGraph.endCount_hasse_int`, `SimpleGraph.endCount_rightCayley_int_singleton`, `Group.pairEndCount_int_bot`, `SimpleGraph.endCount_rightCayley_intProd`, `SimpleGraph.isOneEnded_rightCayley_intProd`, `Group.pairEndCount_intProd_bot`.

**Literature-linked results**

- *theorem, exact match* — Bounded-distance invariance of graph end counts, generator independence of coset Schreier ends, and one-endedness of ℤ². (4 declarations; Scott 1977; Halin 1964; Diestel 2025)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Meier 2008](https://doi.org/10.1017/cbo9781139167505), *Groups, Graphs and Trees*; [Geoghegan 2008](https://doi.org/10.1007/978-0-387-74614-2), *Topological Methods in Group Theory*; [Halin 1964](https://doi.org/10.1007/bf01362670), *Über unendliche Wege in Graphen*; [Scott 1977](https://doi.org/10.1016/0022-4049(77)90051-2), *Ends of pairs of groups*


### Shortlex-Minimal Words and the Shortlex Geodesic Normal Form

`PaperLib.GroupTheory.GeometricGroupTheory.Shortlex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricGroupTheory/Shortlex.lean) · 40 public theorems · 4 definitions · 402 lines

Flags: 1 formalization caveat

This module develops shortlex-minimal word representatives and the shortlex geodesic normal form for monoids equipped with a linear order:

- **Shortlex order properties**: strict total order structure `Monoid.isStrictTotalOrder_shortlex` and left/right concatenation invariance `Monoid.shortlex_append_left_iff` and `Monoid.shortlex_append_right_iff` for `List.Shortlex (· < ·)`.
- **Shortlex-minimal words and canonical shortlex normal forms**: `Monoid.IsShortlexMinWord`, uniqueness, existence over finite subsets without assuming well-foundedness of the ambient linear order, `Monoid.shortlexWord`, `Monoid.IsShortlexGeodesic`, and the normal-form bijection `Monoid.shortlexGeodesicEquiv`.
- **Subword closure and nontrivial witnesses**: prefix, suffix, infix, `List.take`, and `List.drop` closure of `Monoid.IsShortlexGeodesic`, together with positive and negative witnesses over `Monoid.natZeroOneGenSet` in `Multiplicative ℕ`.

**Main declarations**

- `Monoid.isStrictTotalOrder_shortlex`, `Monoid.shortlex_append_left_iff`, `Monoid.shortlex_append_right_iff`.
- `Monoid.IsShortlexMinWord`, `Monoid.IsShortlexMinWord.unique`, `Monoid.exists_isShortlexMinWord_of_mem_closure`, `Monoid.shortlexWord`, `Monoid.IsShortlexGeodesic`, `Monoid.shortlexGeodesicEquiv`.
- `Monoid.IsShortlexGeodesic.of_append_left`, `Monoid.IsShortlexGeodesic.of_append_right`, `Monoid.IsShortlexGeodesic.of_infix`, `Monoid.IsShortlexGeodesic.take`, `Monoid.IsShortlexGeodesic.drop`.
- `Monoid.isShortlexGeodesic_natZeroOneGenSet_one`, `Monoid.not_isShortlexGeodesic_natZeroOneGenSet_zero`.

**Literature-linked results**

- *theorem, exact match* — Shortlex-minimal words are geodesic and shortlex-geodesicity is closed under infixes, prefixes, and suffixes. (5 declarations; Epstein, Cannon, Holt et al. 1992)

**Sources**: [Epstein, Cannon, Holt et al. 1992](https://doi.org/10.1201/9781439865699), *Word Processing in Groups*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*


### Classification of Almost Isomorphisms for Spider Unfolding Trees

`PaperLib.GroupTheory.GeometricGroupTheory.SpiderClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricGroupTheory/SpiderClassification.lean) · 4 public theorems · 13 definitions · 1,188 lines

This module proves the bidirectional graph-monoid classification of almost isomorphisms for unfolding trees of rooted multi-component and single-component spider products, together with hypothesis-sharpness witnesses:

1. **Multi-spider classification (`Quiver.almostIsomorphicUnfoldingTrees_multiSpider_iff`)**: two rooted multi-component spider products `MultiSpiderGraph G₁ ρ₁` and `MultiSpiderGraph G₂ ρ₂` whose components `G₁ i` and `G₂ j` are nonempty, finite, source-free, sink-free, and weakly connected with `IsNonRedundant (DisjointUnionQuiver G₁)` and `IsNonRedundant (DisjointUnionQuiver G₂)` have almost isomorphic unfolding trees if and only if there exist a component index equivalence `eIdx : Fin n₁ ≃ Fin n₂` and quiver isomorphisms `eComp i : Quiver.Equiv (G₁ i) (G₂ (eIdx i))` matching attaching sums in `Quiver.GraphMonoid (G₂ (eIdx i))`.
2. **Single-spider classification (`Quiver.almostIsomorphicUnfoldingTrees_spiderGraph_iff`)**: specialization to `n = 1` (`SpiderGraph V₁ γ₁` and `SpiderGraph V₂ γ₂`).
3. **Sharpness witnesses**:
- `Quiver.exists_spiderGraph_almostIsomorphic_nonIso_without_isSourceFree`: omitting `IsSourceFree` allows non-isomorphic components `V₁ ≄q V₂` to yield almost isomorphic spider unfolding trees.
- `Quiver.exists_spiderGraph_not_isNonRedundant_with_complRoot_isNonRedundant`: non-redundancy of `V` does not imply non-redundancy of `SpiderGraph V γ`.

**Main declarations**

- `Quiver.almostIsomorphicUnfoldingTrees_multiSpider_iff`
- `Quiver.almostIsomorphicUnfoldingTrees_spiderGraph_iff`
- `Quiver.exists_spiderGraph_almostIsomorphic_nonIso_without_isSourceFree`
- `Quiver.exists_spiderGraph_not_isNonRedundant_with_complRoot_isNonRedundant`

**Literature-linked results**

- *theorem, close match* — Bidirectional classification of almost-isomorphic spider unfolding trees via component quiver isomorphisms matching attaching sums in the graph monoid. (3 declarations; Ara, Moreno & Pardo 2007; Abrams, Ara & Siles Molina 2017)

**Sources**: [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Ara, Moreno & Pardo 2007](https://doi.org/10.1007/s10468-006-9044-z), *Nonstable K-theory for Graph Algebras*


### Multi-Spider Decomposition of Sink-Free Rooted Finite Quivers

`PaperLib.GroupTheory.GeometricGroupTheory.SpiderDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricGroupTheory/SpiderDecomposition.lean) · 5 public theorems · 26 definitions · 992 lines

This module proves the multi-spider decomposition theorem `Quiver.exists_multiSpider_almostIsomorphic_of_hasNoSinks`: every finite sink-free rooted quiver `(H, S)` has unfolding tree almost isomorphic to a rooted multi-component spider product `MultiSpiderGraph G ρ` (`0 < n`, `∀ i, 0 < m i`) whose components `G i` are nonempty, finite, source-free, sink-free, weakly connected, pairwise non-isomorphic, and satisfy `IsNonRedundant (DisjointUnionQuiver G)`.

**Main declarations**

- `Quiver.exists_multiSpider_almostIsomorphic_of_hasNoSinks`
- `Quiver.almostIsomorphic_unfoldingComplRoot'`
- `Quiver.prefixClosed_length_bound`
- `Quiver.finite_unfoldingVertex_length_lt`
- `Quiver.path_of_complSubquiver_equiv_reach`

**Literature-linked results**

- *theorem, close match* — Reduction of the unfolding tree of any finite sink-free rooted quiver to a canonical non-redundant multi-spider product. (3 declarations; Ara, Moreno & Pardo 2007; Abrams, Ara & Siles Molina 2017)

**Sources**: [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Ara, Moreno & Pardo 2007](https://doi.org/10.1007/s10468-006-9044-z), *Nonstable K-theory for Graph Algebras*


### Spider Products, Unfolding Forests, and Graph-Monoid Almost Isomorphisms

`PaperLib.GroupTheory.GeometricGroupTheory.SpiderUnfolding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricGroupTheory/SpiderUnfolding.lean) · 33 public theorems · 50 definitions · 1,474 lines

This module develops prefix-closed quiver subsets, almost isomorphism of quivers and unfolding trees, multi-component and single-component spider products, unfolding forests, and the graph-monoid sufficiency theorem for almost-isomorphic spider unfolding trees:

1. **Prefix-closed subsets and almost isomorphism (`Quiver.IsPrefixClosed`, `Quiver.AlmostIsomorphic`, `Quiver.AlmostIsomorphicUnfoldingTrees`)**: equivalence relation of quiver isomorphism after deleting finite prefix-closed vertex subsets (`refl`, `symm`, `trans`, `ofEquiv`, `ofRootedEquiv`, `ofNecQuotient`).
2. **Disjoint unions, spider products, and unfolding forests (`Quiver.DisjointUnionQuiver`, `Quiver.MultiSpiderGraph`, `Quiver.SpiderGraph`, `Quiver.UnfoldingForest`)**: disjoint-union quivers, multi-component and single-component spider graphs, and root-deletion decompositions.
3. **Graph-monoid almost-isomorphism sufficiency (`Quiver.almostIsomorphic_unfoldingForest_of_graphMonoid_eq`, `Quiver.almostIsomorphicUnfoldingTrees_spiderGraph_of_graphMonoid_eq`)**: equal sums in `Quiver.GraphMonoid V` induce almost-isomorphic unfolding forests and spider unfolding trees.

**Main declarations**

- `Quiver.IsPrefixClosed`, `Quiver.AlmostIsomorphic`, `Quiver.AlmostIsomorphicUnfoldingTrees`.
- `Quiver.DisjointUnionQuiver`, `Quiver.MultiSpiderGraph`, `Quiver.SpiderGraph`, `Quiver.MultiSpiderGraph.oneEquivSpiderGraph`, `Quiver.UnfoldingForest`.
- `Quiver.unfoldingComplRootEquiv`, `Quiver.unfoldingComplRootSpiderGraphEquiv`, `Quiver.unfoldingComplRootMultiSpiderGraphEquiv`, `Quiver.almostIsomorphic_unfoldingForest_of_graphMonoid_eq`, `Quiver.almostIsomorphicUnfoldingTrees_spiderGraph_of_graphMonoid_eq`.

**Literature-linked results**

- *theorem, close match* — Sufficiency of equality in the graph monoid for almost isomorphism of unfolding forests and spider unfolding trees. (2 declarations; Ara, Moreno & Pardo 2007; Abrams, Ara & Siles Molina 2017)

**Sources**: [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Ara, Moreno & Pardo 2007](https://doi.org/10.1007/s10468-006-9044-z), *Nonstable K-theory for Graph Algebras*


### Directed Unfolding Trees, Half-Trees, Geometric Density, and Focal Unfolding Cycles

`PaperLib.GroupTheory.GeometricGroupTheory.UnfoldingTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricGroupTheory/UnfoldingTree.lean) · 45 public theorems · 28 definitions · 1,028 lines

This module develops foundational combinatorial and group-theoretic structures for trees arising as directed unfoldings of quivers, half-tree decompositions of trees, geometric density of tree automorphism groups, and focal unfolding cycles:

1. **Directed unfolding tree of a quiver (`Quiver.UnfoldingVertex`, `Quiver.UnfoldingHom`, `Quiver.unfoldingRoot`, `Quiver.unfoldingUnderlyingGraph`)**: vertices are directed paths starting at a base vertex `R`, arrows are one-step path extensions, the underlying simple graph is a combinatorial tree (`Quiver.isTree_unfoldingUnderlyingGraph`), locally finite whenever the quiver has finitely many vertices and arrows (`Quiver.instLocallyFiniteUnfoldingUnderlyingGraph`), with root degree equal to `Fintype.card (Quiver.Star R)` (`Quiver.degree_unfoldingUnderlyingGraph_root`) and non-root degrees equal to `1 + Fintype.card (Quiver.Star v)` (`Quiver.degree_unfoldingUnderlyingGraph_cons`).
2. **Leaflessness, cocompactness, half-trees, and geometric density (`SimpleGraph.IsLeafless`, `SimpleGraph.IsCocompact`, `SimpleGraph.orientedHalfTree`, `SimpleGraph.IsGeometricallyDense`)**: degree-at-least-$2$ graphs, finiteness of vertex orbits under `G ≃g G`, connected components after deleting a single edge in a tree (`SimpleGraph.orientedHalfTree_disjoint_symm`, `SimpleGraph.orientedHalfTree_union_symm`, `SimpleGraph.orientedHalfTree_mono_step`, `SimpleGraph.orientedHalfTree_ssubset_step`, `SimpleGraph.Iso.image_orientedHalfTree`), strict nesting under geometric density (`SimpleGraph.IsGeometricallyDense.exists_ssubset_of_isLeafless`), and endpoint containment for nested half-trees (`SimpleGraph.orientedHalfTree_ssubset_parent_of_tree`).
3. **Focal unfolding cycles (`Quiver.FocalCycleVertex`, `Quiver.FocalCycleQuiver`, `SimpleGraph.focalCycleTree`)**: unfolding trees of periodic focal cycle quivers of period `N ≥ 1` with multiplicity function `k : Fin N → ℕ`, shown to be locally finite trees (`SimpleGraph.isTree_focalCycleTree`, `SimpleGraph.instLocallyFiniteFocalCycleTree`) that are leafless whenever `∀ i, 1 ≤ k i` (`SimpleGraph.isLeafless_focalCycleTree`).

**Main declarations**

- `Quiver.UnfoldingVertex`, `Quiver.UnfoldingHom`, `Quiver.instQuiverUnfoldingVertex`, `Quiver.unfoldingRoot`, `Quiver.unfoldingUnderlyingGraph`, `Quiver.isTree_unfoldingUnderlyingGraph`, `Quiver.instLocallyFiniteUnfoldingUnderlyingGraph`, `Quiver.degree_unfoldingUnderlyingGraph_root`, `Quiver.degree_unfoldingUnderlyingGraph_cons`.
- `SimpleGraph.IsLeafless`, `SimpleGraph.isLeafless_def`, `SimpleGraph.isLeafless_iff`, `SimpleGraph.Iso.isLeafless_iff`.
- `SimpleGraph.IsCocompact`, `SimpleGraph.isCocompact_def`, `SimpleGraph.isCocompact_iff`, `SimpleGraph.isCocompact_of_isPretransitive`, `SimpleGraph.isCocompact_of_finite`, `SimpleGraph.Iso.isCocompact_iff`.
- `SimpleGraph.orientedHalfTree`, `SimpleGraph.orientedHalfTree_def`, `SimpleGraph.mem_orientedHalfTree_iff`, `SimpleGraph.self_mem_orientedHalfTree`, `SimpleGraph.fst_notMem_orientedHalfTree`, `SimpleGraph.orientedHalfTree_disjoint_symm`, `SimpleGraph.orientedHalfTree_union_symm`, `SimpleGraph.orientedHalfTree_mono_step`, `SimpleGraph.orientedHalfTree_ssubset_step`, `SimpleGraph.Iso.mem_orientedHalfTree_iff`, `SimpleGraph.Iso.image_orientedHalfTree`.
- `SimpleGraph.IsGeometricallyDense`, `SimpleGraph.isGeometricallyDense_def`, `SimpleGraph.isGeometricallyDense_iff`, `SimpleGraph.IsGeometricallyDense.exists_ssubset_of_isLeafless`, `SimpleGraph.orientedHalfTree_ssubset_parent_of_tree`.
- `Quiver.FocalCycleVertex`, `Quiver.FocalCycleQuiver`, `Quiver.FocalCycleHom`, `SimpleGraph.focalCycleTree`, `SimpleGraph.focalCycleTree_def`, `SimpleGraph.isTree_focalCycleTree`, `SimpleGraph.instLocallyFiniteFocalCycleTree`, `SimpleGraph.isLeafless_focalCycleTree`.

**Literature-linked results**

- *theorem, close match* — Proper half-tree nesting from geometric density and verification that focal cycle unfoldings are leafless trees. (4 declarations; Caprace & De Medts 2011; Serre 1980)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Meier 2008](https://doi.org/10.1017/cbo9781139167505), *Groups, Graphs and Trees*; [Caprace & De Medts 2011](https://doi.org/10.1007/s00031-011-9131-z), *Simple locally compact groups acting on trees and their germs of automorphisms*


### Finite Presentation Criteria and Virtually Free Groups

`PaperLib.GroupTheory.GeometricGroupTheory.VirtuallyFree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricGroupTheory/VirtuallyFree.lean) · 24 public theorems · 2 definitions · 506 lines

This module establishes group-presentation criteria for `Group.IsFinitelyPresented` (independent of Cayley graphs) and develops the theory of virtually free groups (`Group.IsVirtuallyFree`, defined via `IsFreeGroup` to encompass arbitrary universes and ranks):

1. **Finite presentation generalities**: characterization of `Group.IsFinitelyPresented` via `PresentedGroup` over a finite generator type and finite relator set, implication to `Group.FG`, the canonical isomorphism `Group.presentedGroupEquivOfKerLeNormalClosure` when relators evaluate to `1` and normally generate $\ker(\mathrm{FreeGroup}(S) \to \Gamma)$, and non-finite-generation and non-finite-presentability of the uncountable direct product `ℕ → Multiplicative ℤ`.
2. **Virtually free groups (`Group.IsVirtuallyFree`)**: invariance under `MulEquiv`, instances for all free groups (`IsFreeGroup`) and all finite groups (including `Multiplicative ℤ`), equivalence to containing a finite-index subgroup isomorphic to `FreeGroup (Fin n)` under `Group.FG` (via Schreier's lemma and `FreeGroupBasis.finite_of_fg`), closure under finite-index extensions, and closure under arbitrary subgroups via finite-index intersection and the Nielsen--Schreier theorem (`Subgroup.isFreeGroupOfIsFreeGroup`).
3. **Rank-two free abelian obstruction and non-vacuity witnesses**: finite generation and non-virtual-freeness of `Multiplicative (ℤ × ℤ)`, together with `[Nontrivial]` positive and negative witnesses.

**Main declarations**

- `Group.isFinitelyPresented_iff_exists_fintype_presentedGroup`, `Group.fg_of_isFinitelyPresented`, `Group.presentedGroupEquivOfKerLeNormalClosure`, `Group.presentedGroupEquivOfKerLeNormalClosure_apply_of`, `Group.presentedGroupEquivOfKerLeNormalClosure_symm_apply_coe`, `Group.isFinitelyPresented_of_ker_lift_le_normalClosure`, `Group.isFinitelyPresented_of_finset_relators`, `Group.not_fg_pi_multiplicative_int`, `Group.not_isFinitelyPresented_pi_int`: `PresentedGroup` characterizations and relator-kernel criteria for `Group.IsFinitelyPresented`, together with uncountable product obstructions on `ℕ → Multiplicative ℤ`.
- `Group.IsVirtuallyFree`, `Group.isVirtuallyFree_iff`, `Group.IsVirtuallyFree.of_mulEquiv`, `MulEquiv.isVirtuallyFree_iff`, `Group.isVirtuallyFree_of_isFreeGroup`, `Group.isVirtuallyFree_freeGroup`, `Group.isVirtuallyFree_freeGroup_fin`, `Group.isVirtuallyFree_of_finite`, `Group.isVirtuallyFree_multiplicative_int`: the `Prop`-valued class of virtually free groups, isomorphism invariance, and free and finite instances.
- `Group.isVirtuallyFree_of_exists_mulEquiv_freeGroupFin`, `Group.fg_of_exists_mulEquiv_freeGroupFin`, `Group.isVirtuallyFree_iff_exists_mulEquiv_freeGroupFin`, `Group.fg_and_isVirtuallyFree_iff_exists_mulEquiv_freeGroupFin`: finite-rank free subgroup characterizations of finitely generated virtually free groups.
- `Group.IsVirtuallyFree.of_finiteIndex`, `Group.isVirtuallyFree_of_finiteIndex_mulEquiv_multiplicative_int`, `Group.IsVirtuallyFree.subgroup`, `Subgroup.instIsVirtuallyFree`: upward closure across finite-index subgroups and downward heredity to arbitrary subgroups.
- `Group.fg_multiplicative_prod_int`, `Group.not_isVirtuallyFree_multiplicative_prod_int`, `Group.exists_nontrivial_isVirtuallyFree`, `Group.exists_nontrivial_not_isVirtuallyFree`: non-virtual-freeness of `Multiplicative (ℤ × ℤ)` and `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, exact match* — Closure of virtually free groups under subgroups and finite-index supergroups, finite-rank characterization, and witness that ℤ² is not virtually free. (5 declarations; Serre 1980; Karrass, Pietrowski & Solitar 1973; Muller & Schupp 1983)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Löh 2017](https://doi.org/10.1007/978-3-319-72254-2), *Geometric Group Theory*; [Karrass, Pietrowski & Solitar 1973](https://doi.org/10.1017/s1446788700015445), *Finite and infinite cyclic extensions of free groups*; [Muller & Schupp 1983](https://doi.org/10.1016/0022-0000(83)90003-x), *Groups, the theory of ends, and context-free languages*


### Subset Word Lengths, Word Spheres, and Group Word Metrics

`PaperLib.GroupTheory.GeometricGroupTheory.WordMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricGroupTheory/WordMetric.lean) · 83 public theorems · 14 definitions · 869 lines

Flags: 2 formalization caveats

This module develops combinatorial and metric foundations of monoid subset word lengths, word spheres, and left-invariant group word metrics:

- **Monoid subset words, word lengths, geodesic words, and word spheres**: `Monoid.IsWordOver`, `Monoid.setWordLength`, `Monoid.setWordLength_eq_wordLength`, `Monoid.IsGeodesicWord`, nontrivial witnesses over `Monoid.natZeroOneGenSet`, `Monoid.finsetWordsOfLength`, `Monoid.wordsProdOfLength`, and `Monoid.wordSphere`.
- **Symmetric generating sets, group word lengths, and Mathlib generator bridge**: `Group.IsSymmetricGeneratingSet`, `Group.symmUnit`, `Group.wordLength`, and `Group.Generators.wordLength_eq_groupWordLength` bridging Mathlib's `Group.Generators.wordLength` to `Group.wordLength`.
- **Group word metrics, discrete geodesics, and quasi-isometry invariance**: `Group.wordDist`, `Group.WithWordDist`, `Group.metricSpaceWithWordDist`, discrete isometric word geodesics, finite closed balls, and $(K, 0)$-quasi-isometry across mutually word-bounded generating sets.

**Main declarations**

- `Monoid.IsWordOver`, `Monoid.setWordLength`, `Monoid.setWordLength_eq_wordLength`, `Monoid.IsGeodesicWord`, `Monoid.natZeroOneGenSet`, `Monoid.isGeodesicWord_natZeroOneGenSet_one`, `Monoid.not_isGeodesicWord_natZeroOneGenSet_zero`, `Monoid.finsetWordsOfLength`, `Monoid.wordsProdOfLength`, `Monoid.wordSphere`, `Monoid.mem_wordSphere_iff`.
- `Group.IsSymmetricGeneratingSet`, `Group.symmUnit`, `Group.wordLength`, `Group.Generators.wordLength_eq_groupWordLength`, `Group.exists_wordLength_le_mul_wordLength`.
- `Group.wordDist`, `Group.WithWordDist`, `Group.metricSpaceWithWordDist`, `Group.exists_isometric_geodesic_withWordDist`, `Group.wordDist_le_mul_of_subset_symmUnit_pow`, `Group.isQuasiIsometry_withWordDist_of_bounded`, `Group.isQuasiIsometric_withWordDist_of_bounded`.

**Literature-linked results**

- *theorem, exact match* — Finiteness of word balls, left-invariance and triangle inequality of word metrics, discrete geodesics, and quasi-isometry invariance across finite generating sets. (5 declarations; Bridson & Haefliger 1999; Löh 2017)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Löh 2017](https://doi.org/10.1007/978-3-319-72254-2), *Geometric Group Theory*; [Gromov 1993](https://openalex.org/W1520357511), *Asymptotic Invariants of Infinite Groups*


