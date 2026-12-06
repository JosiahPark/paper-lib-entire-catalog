# Topological Group

Area `PaperLib.Topology.TopologicalGroup` of DeepMind's PaperLib: 32 modules, 742 public theorems, 231 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BirkhoffKakutaniHaarDiscrete/BirkhoffKakutaniProfinite` | 51 | Separation, Subgroup Topology, Van Dantzig Profiniteness, and Left-Invariant Metrization |
| `BohrCompactC0GroupInterop/UniversalBohrAlmostPeriodicVsC0Bridge` | 130 | Universal Bohr Almost-Periodic Functions and `C₀` Group Interoperability |
| `CartanSecondHomotopy` | 2 | Cartan's Vanishing Theorem for the Second Homotopy Group of Compact Lie Groups |
| `ConjugationQuotient` | 11 | Topological Diagonal Conjugation Quotients and Subgroup Orbit Embeddings |
| `FellAmenableKazhdanIsol/FellAbsorption` | 8 | Fell's Absorption Principle and Weak Containment in the Left-Regular Representation |
| `FellAmenableKazhdanIsol/HulanickiReiter` | 26 | Hulanicki--Reiter Characterization, Almost-Invariant Vectors, and Reiter's $(P_2)$ Property |
| `FellAmenableKazhdanIsol/KazhdanIsolation` | 23 | Kazhdan's Property `(T)`, Fell--Wang Isolation, Compactness Dichotomy, and Permanence |
| `FourierAlgebra/Basic` | 44 | The Fourier Algebra `A(G)` of a Locally Compact Group |
| `FourierAlgebra/ConvolutionOperators` | 58 | Regular Representations, Convolution Operators, and Approximate Identities in `A(G)` |
| `FourierAlgebra/GroupVonNeumann` | 9 | Group von Neumann Algebra Predual Duality and Single-Coefficient Realization |
| `FourierAlgebra/HerzRestriction` | 4 | Herz–Arsac Restriction and Extension Theorems for the Fourier Algebra `A(G)` |
| `FourierAlgebra/PointwiseProduct` | 13 | Pointwise Multiplication Closure of the Fourier Algebra |
| `FourierAlgebra/UnimodularSquareRoot` | 2 | Godement's Square-Root Theorem and Unimodular Single-Vector Realization in `A(G)` |
| `HeisenbergPlancherel/CentralAveraging` | 1 | Conjugation Averaging and Central Fourier Vanishing on the Heisenberg Group |
| `HeisenbergPlancherel/GaussianKernel` | 29 | Frequency-Localized Gaussian Twisted Kernels on the Heisenberg Group |
| `HeisenbergPlancherel/GaussianTwisted` | 10 | Integrated Gaussian Twisted Operators on the Heisenberg Group |
| `HeisenbergPlancherel/IntegralKernel` | 17 | Integral-Kernel Hilbert–Schmidt Operators and the Heisenberg Plancherel Identity |
| `HeisenbergPlancherel/TypeI` | 2 | Type I Property of the 3-Dimensional Heisenberg Group |
| `MalcevIwasawaStructure` | 5 | The Malcev--Iwasawa Structure Theorem for Connected Locally Compact Groups |
| `MooreGroup` | 9 | Central Groups, Compact Overgroups of Abelian Groups, and Moore Groups |
| `PolishIsometryGroup/Basic` | 104 | Normalizer Quotients, Kwiatkowska–Solecki Property $(*)$, and Pointwise Isometry Groups |
| `PolishIsometryGroup/CompactBallDecomposition` | 19 | Compact-Ball Chain Decomposition and Local Compactness of Stabilized Isometry Groups |
| `PolishIsometryGroup/CosetMetric` | 3 | Raïkov Completeness, Bounded Coset Metrics, and Universe Transfer |
| `PolishIsometryGroup/IsometryEquiv` | 18 | Topological Group Equivalence Between `PointwiseIsometryGroup M` and `M ≃ᵢ M` |
| `PolishIsometryGroup/KwiatkowskaSolecki` | 9 | The Kwiatkowska–Solecki Characterization of Polish Isometry Groups |
| `PolishIsometryGroup/LieTower` | 1 | Local Compactness of Quotients in Projective Lie Towers |
| `PolishIsometryGroup/Necessity` | 1 | Necessity Direction of the Kwiatkowska–Solecki Characterization |
| `PolishIsometryGroup/Sufficiency` | 1 | Sufficiency Direction of the Kwiatkowska–Solecki Characterization |
| `ProLieGroup/Basic` | 46 | Proto-Lie Groups, Pro-Lie Groups, and Closed Lie Quotient Kernels |
| `ProLieGroup/LieQuotient` | 8 | Commutative Lie Group Quotients, Finite Products, and Raïkov Completeness |
| `ProLieGroup/ProjectiveLimit` | 14 | Projective Limit Representation and Universal Lift for Pro-Lie Groups |
| `ProLieGroup/TopGrpCat` | 64 | Topological Groups and the Category of Abelian Pro-Lie Groups |

### Separation, Subgroup Topology, Van Dantzig Profiniteness, and Left-Invariant Metrization

`PaperLib.Topology.TopologicalGroup.BirkhoffKakutaniHaarDiscrete.BirkhoffKakutaniProfinite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalGroup/BirkhoffKakutaniHaarDiscrete/BirkhoffKakutaniProfinite.lean) · 51 public theorems · 5 definitions · 1,020 lines

This module develops four foundational pillars of topological group theory on top of `Mathlib`, `TauCeti`, and `PaperLib.Topology.Algebra.Group.BirkhoffKakutani` under standard Lean axioms:

1. **Uniformizability and separation**: every topological group carries canonical left and right uniformities (`IsTopologicalGroup.leftUniformSpace`, `IsTopologicalGroup.rightUniformSpace`) inducing its topology and making it completely regular (`IsTopologicalGroup.completelyRegularSpace`, `IsTopologicalGroup.regularSpace`). For topological groups, $T_0$, $T_1$, $T_2$ (Hausdorff), $T_3$, $T_{3.5}$ (Tychonoff), and closedness of $\{1\}$ are all equivalent (`PaperLib.Topology.TopologicalGroup.topologicalGroup_separation_tfae`).
2. **Open, discrete, and locally compact subgroups**: characterization of open subgroups via neighborhoods of `1` (`PaperLib.Topology.TopologicalGroup.subgroup_isOpen_iff_mem_nhds_one`), compact-group finite-index criteria (`PaperLib.Topology.TopologicalGroup.openSubgroup_iff_isClosed_and_finite_quotient`), triviality in preconnected groups (`PaperLib.Topology.TopologicalGroup.openSubgroup_eq_top_of_preconnectedSpace`), and closedness of locally compact subgroups in Hausdorff groups (`PaperLib.Topology.TopologicalGroup.locallyCompactSubgroup_isClosed`, derived via `TauCeti.isLocallyClosed_of_locallyCompactSpace`).
3. **Identity component and Van Dantzig's profinite characterization**: structural properties of `Subgroup.connectedComponentOfOne G` (`PaperLib.Topology.TopologicalGroup.connectedComponentOfOne_closed_normal_quotient`), the evaluation homomorphism `PaperLib.Topology.TopologicalGroup.openNormalEvalHom` into finite discrete quotients, Van Dantzig's six-way characterization of compact profinite groups (`PaperLib.Topology.TopologicalGroup.vanDantzig_compact_totallyDisconnected_profinite`), topological group isomorphism onto the closed evaluation range (`PaperLib.Topology.TopologicalGroup.vanDantzigCompactContinuousMulEquivRange`), and Van Dantzig's characterization of locally profinite groups (`PaperLib.Topology.TopologicalGroup.vanDantzig_locallyProfinite_tfae`).
4. **Left-invariant Birkhoff–Kakutani metrization**: an explicit dyadic symmetric-chain premetric `PaperLib.Topology.TopologicalGroup.birkhoffKakutaniLeftPreNNDist` generating a compatible left-invariant pseudometric (`PaperLib.Topology.TopologicalGroup.leftInvariantPseudoMetricSpaceOfBasis`) with two-sided dyadic comparison bounds, full left-invariant metrizability equivalences (`PaperLib.Topology.TopologicalGroup.birkhoffKakutani_leftInvariant_tfae`), and concrete positive and negative examples (`Multiplicative ℝ`, `ℝ → Multiplicative (ZMod 2)`, `Circle`, `CantorGroup`, indiscrete `Multiplicative (ZMod 2)`, and `ℚ ≤ Multiplicative ℝ`).

**Main definitions**

- `PaperLib.Topology.TopologicalGroup.openNormalEvalHom`: canonical homomorphism from `G` into the product of discrete normal quotients `∀ U : OpenNormalSubgroup G, G ⧸ U.toSubgroup`.
- `PaperLib.Topology.TopologicalGroup.vanDantzigCompactContinuousMulEquivRange`: topological group isomorphism `G ≃ₜ* (openNormalEvalHom G).range` for compact Hausdorff totally disconnected `G`.
- `PaperLib.Topology.TopologicalGroup.birkhoffKakutaniLeftPreNNDist`: left-invariant dyadic pre-distance `(1 / 2) ^ n` associated to a sequence of identity neighborhoods `V : ℕ → Set G`.
- `PaperLib.Topology.TopologicalGroup.leftInvariantPseudoMetricSpaceOfBasis`: compatible left-invariant `PseudoMetricSpace G` built from a symmetric cubed-shrinking neighborhood basis.
- `PaperLib.Topology.TopologicalGroup.multiplicativeRatSubgroup`: dense non-closed rational subgroup `ℚ ≤ Multiplicative ℝ`.

**Main results**

- `PaperLib.Topology.TopologicalGroup.isTopologicalGroup_uniformizable`, `PaperLib.Topology.TopologicalGroup.topologicalGroup_separation_tfae`: uniformizability and six-way equivalence of separation axioms on topological groups.
- `PaperLib.Topology.TopologicalGroup.locallyCompactSubgroup_isClosed`, `PaperLib.Topology.TopologicalGroup.locallyCompactSpace_subgroup_iff_isClosed`, `PaperLib.Topology.TopologicalGroup.openSubgroup_isClosed_clopen_quotientDiscrete`: open, discrete, and locally compact subgroup topology.
- `PaperLib.Topology.TopologicalGroup.connectedComponentOfOne_closed_normal_quotient`, `PaperLib.Topology.TopologicalGroup.vanDantzig_compact_totallyDisconnected_profinite`, `PaperLib.Topology.TopologicalGroup.isClosed_range_openNormalEvalHom`, `PaperLib.Topology.TopologicalGroup.vanDantzig_locallyProfinite_tfae`, `PaperLib.Topology.TopologicalGroup.vanDantzig_locallyProfinite_compact_openNormalSubgroup_basis`: identity connected component and Van Dantzig's theorems for compact and locally profinite groups.
- `PaperLib.Topology.TopologicalGroup.leftInvariantPseudoMetricSpaceOfBasis_dist_le`, `PaperLib.Topology.TopologicalGroup.half_mul_birkhoffKakutaniLeftPreNNDist_le_dist`, `PaperLib.Topology.TopologicalGroup.birkhoffKakutani_firstCountable_leftInvariantPseudoMetric`, `PaperLib.Topology.TopologicalGroup.birkhoffKakutani_firstCountable_leftInvariantMetric`, `PaperLib.Topology.TopologicalGroup.birkhoffKakutani_firstCountable_iff_metrizable`, `PaperLib.Topology.TopologicalGroup.metrizableSpace_iff_firstCountable_and_t0`, `PaperLib.Topology.TopologicalGroup.birkhoffKakutani_leftInvariant_tfae`: left-invariant Birkhoff–Kakutani pseudometrization, dyadic bounds, and metrization characterizations.

**Sources**: [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54002), *Elements of Mathematics. General Topology. Part 2*; Engelking 1989, *General Topology*


### Universal Bohr Almost-Periodic Functions and `C₀` Group Interoperability

`PaperLib.Topology.TopologicalGroup.BohrCompactC0GroupInterop.UniversalBohrAlmostPeriodicVsC0Bridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalGroup/BohrCompactC0GroupInterop/UniversalBohrAlmostPeriodicVsC0Bridge.lean) · 130 public theorems · 24 definitions · 1,352 lines

Bridges `UniversalBohrCompactification` (`AddUniversalBohrCompactification`), discrete group wrappers (`TopologicalGroup.DiscreteGroup` / `TopologicalAddGroup.DiscreteAddGroup`), and spaces of continuous functions vanishing at infinity `C₀(G, E)`.

**Main declarations**

- `discreteGroupPullback`, `discreteGroupHomeomorph`, `discreteGroupC0Equiv`, `discreteGroup_equiv_continuousPullback` (and additive counterparts): pullback along `DiscreteGroup.equiv G` on `C(G, E)` and isometric bijection on `C₀` for discrete `G`.
- `leftTranslateCLIE`, `rightTranslateCLIE`, `continuous_leftTranslate`, `continuous_rightTranslate`, `continuous_uncurry_leftTranslate`, `continuous_uncurry_rightTranslate` (and additive counterparts): strong and joint continuity of left/right translations on `C₀(G, E)` for arbitrary topological groups `G`.
- `compactGroup_c0_eq_allContinuous`, `compactGroupC0Equiv` (and additive counterparts): collapse `C₀(G, E) = C(G, E)` for compact topological groups, commuting with translations and matching `ContinuousMap.liftZeroAtInftyStarAlgEquiv`.
- `IsBohrAlmostPeriodic`, `bohrPullbackLinearIsometry`, `IsLeftSyndeticAlmostPeriodic`, `IsBohrAlmostPeriodic.isLeftSyndeticAlmostPeriodic`, `bohrPeriodic_inter_c0_eq_zero_noncompact`, `bohrPeriodic_inter_c0_eq_zero_discreteGroup`, `isBohrAlmostPeriodic_iff_continuous_of_compact` (and additive counterparts): Bohr almost-periodicity, syndeticity, `AP(G) ∩ C₀(G, E) = {0}` on noncompact groups (including infinite discrete groups), compact Hausdorff collapse `AP(G) = C(G) = C₀(G)`, and concrete examples on `Circle`, `TopologicalGroup.DiscreteGroup (Multiplicative ℤ)`, and `ℤ`.

**Sources**: [von Neumann 1934](https://doi.org/10.1090/s0002-9947-1934-1501752-3), *Almost Periodic Functions in a Group. I*; [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Deitmar & Echterhoff 2014](https://doi.org/10.1007/978-3-319-05792-7), *Principles of Harmonic Analysis*


### Cartan's Vanishing Theorem for the Second Homotopy Group of Compact Lie Groups

`PaperLib.Topology.TopologicalGroup.CartanSecondHomotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalGroup/CartanSecondHomotopy.lean) · 2 public theorems · 8 definitions · 1,499 lines

This module proves É. Cartan's theorem that the second homotopy group `π_ 2 K (1 : K)` of every compact connected Hausdorff finite-dimensional smooth real Lie group `K` is trivial, purely under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), and establishes the unconditional reduction from any real Lie group whose identity component splits homeomorphically as `K × ℝ^m`.

**Main results**

- `PaperLib.TopologicalGroup.subsingleton_secondHomotopyGroup_of_compactSpace`: for every compact connected Hausdorff finite-dimensional smooth real Lie group `K`, `Subsingleton (π_ 2 K (1 : K))` (standard Lean axioms).
- `PaperLib.TopologicalGroup.subsingleton_secondHomotopyGroup_of_homeomorph_compact_prod_euclidean`: if a topological group `G` has its identity component homeomorphic to `K × ℝ^m` for a compact connected finite-dimensional real Lie group `K`, then `Subsingleton (π_ 2 G (1 : G))` (standard Lean axioms).

**Literature-linked results**

- *theorem, exact match* — Proved unconditionally under standard Lean axioms. É. Cartan's vanishing theorem (Bröcker--tom Dieck 1985 Ch. V Section 7; Hilgert--Neeb 2012 Remark 11.1.17): every compact connected Hausdorff finite-dimensional smooth real Lie group K has trivial second homotopy group pi_2(K, 1). (1 declaration; Bröcker & tom Dieck 1985; Hilgert & Neeb 2012)
- *theorem, exact match* — Proved unconditionally under standard Lean axioms. Reduction of pi_2(G, 1) to a compact connected Lie factor K when the identity component G^0 is homeomorphic to K x R^m (Hilgert--Neeb 2012 Remark 11.1.17). (1 declaration; Hilgert & Neeb 2012)

**Sources**: [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [Hilgert & Neeb 2012](https://doi.org/10.1007/978-0-387-84794-8), *Structure and Geometry of Lie Groups*


### Topological Diagonal Conjugation Quotients and Subgroup Orbit Embeddings

`PaperLib.Topology.TopologicalGroup.ConjugationQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalGroup/ConjugationQuotient.lean) · 11 public theorems · 6 definitions · 595 lines

Given a group `G`, a subgroup `H ≤ G`, and an index type `ι`, this module constructs the diagonal `H`-conjugation setoid on `ι → G` and the intrinsic conjugation setoid on `ι → H`, together with the induced orbit comparison map `subgroupOrbitMap ι H : ConjOrbitQuotient ι H → SubgroupConjQuotient ι H`.

**Main definitions**

- `PaperLib.TopologicalGroup.subgroupConjSetoid`: the diagonal `H`-conjugation setoid on `ι → G`.
- `PaperLib.TopologicalGroup.conjOrbitSetoid`: the intrinsic diagonal conjugation setoid on `ι → H`.
- `PaperLib.TopologicalGroup.SubgroupConjQuotient`: the quotient `(ι → G)` modulo diagonal `H`-conjugation.
- `PaperLib.TopologicalGroup.ConjOrbitQuotient`: the quotient `(ι → H)` modulo diagonal `H`-conjugation.
- `PaperLib.TopologicalGroup.subgroupOrbitMap`: the canonical map `ConjOrbitQuotient ι H → SubgroupConjQuotient ι H` induced by `(w : ι → H) ↦ (fun i ↦ (w i : G))`.

**Main results**

- `PaperLib.TopologicalGroup.injective_subgroupOrbitMap`: unconditional injectivity of `subgroupOrbitMap ι H`.
- `PaperLib.TopologicalGroup.preimage_range_subgroupOrbitMap`: saturation of `{w : ι → G | ∀ i, w i ∈ H}` as the quotient preimage of `Set.range (subgroupOrbitMap ι H)`.
- `PaperLib.TopologicalGroup.isClosedEmbedding_subgroupOrbitMap`: if `IsClosed (H : Set G)`, then `subgroupOrbitMap ι H` is a closed embedding.
- `PaperLib.TopologicalGroup.isClosedEmbedding_subgroupOrbitMap_iff`: for nonempty `ι`, `Topology.IsClosedEmbedding (subgroupOrbitMap ι H) ↔ IsClosed (H : Set G)`.
- `PaperLib.TopologicalGroup.isClosedEmbedding_subgroupOrbitMap_bot`: for `T1Space G` (in particular Hausdorff `G`), `subgroupOrbitMap ι (⊥ : Subgroup G)` is a closed embedding.
- `PaperLib.TopologicalGroup.isClosed_singleton_quotientGroup_one_iff`: `IsClosed ({(QuotientGroup.mk 1 : G ⧸ H)} : Set (G ⧸ H)) ↔ IsClosed (H : Set G)`.
- `PaperLib.TopologicalGroup.injective_quotientGroupOne_prod_subgroupOrbitMap`, `PaperLib.TopologicalGroup.isClosedEmbedding_quotientGroupOne_prod_subgroupOrbitMap`: unconditional injectivity and, when `IsClosed (H : Set G)`, closed embedding of `fun q ↦ (QuotientGroup.mk (1 : G), subgroupOrbitMap ι H q)` into `(G ⧸ H) × SubgroupConjQuotient ι H`.

**Sources**: [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Arhangel'skii & Tkachenko 2008](https://doi.org/10.2991/978-94-91216-35-0), *Topological Groups and Related Structures*; Engelking 1989, *General Topology*; Munkres 2000, *Topology*


### Fell's Absorption Principle and Weak Containment in the Left-Regular Representation

`PaperLib.Topology.TopologicalGroup.FellAmenableKazhdanIsol.FellAbsorption` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalGroup/FellAmenableKazhdanIsol/FellAbsorption.lean) · 8 public theorems · 9 definitions · 1,416 lines

For a locally compact Hausdorff topological group $G$ with left Haar measure $\mu$ (inner regular on sets of finite measure) and any strongly continuous unitary representation $\pi$ of $G$ on a complex Hilbert space $H$, Fell's absorption principle establishes a unitary equivalence $$ \pi \otimes \lambda_G \;\cong\; 1_H \otimes \lambda_G, $$ where $\lambda_G = \mu.\mathrm{leftRegular}\;\mathbb{C}\;\mathbb{C}\;2$ is the left-regular representation on $L^2(G, \mu)$ and $1_H$ is the trivial representation on $H$.

**Main definitions**

- None (operates on `MeasureTheory.Measure.leftRegular`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.tensorRep`, and `PaperLib.RepresentationTheory.FellUnitaryDualTop.WeaklyContained`).

**Main results**

- `PaperLib.RepresentationTheory.FellUnitaryDualTop.isUnitary_leftRegular`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.isStronglyContinuousRep_leftRegular`: unitarity and strong continuity of the left-regular representation `μ.leftRegular ℂ ℂ 2`.
- `PaperLib.RepresentationTheory.FellUnitaryDualTop.fellAbsorption_unitarilyEquiv`: Fell's absorption principle `π ⊗ λ_G ≅ 1_H ⊗ λ_G`.
- `PaperLib.RepresentationTheory.FellUnitaryDualTop.weaklyContained_trivial_tensorRep`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.weaklyContained_trivial_tensor_leftRegular`: weak containment of trivial amplifications `1_H ⊗ σ ≺ σ` and `1_H ⊗ λ_G ≺ λ_G`.
- `PaperLib.RepresentationTheory.FellUnitaryDualTop.weaklyContained_tensorRep_leftRegular` and `weaklyContained_leftRegular_of_trivialWeaklyInRegular` (in the same namespace): weak containment of `π ⊗ λ_G` in `λ_G`, and of every strongly continuous unitary `π` when `1_G ≺ λ_G`.
- `isUnitarilyEquivRep_tensorRep_leftRegular_hilbertSum` (in `PaperLib.RepresentationTheory.FellUnitaryDualTop`): multiplicity form identifying `π ⊗ λ_G` with a finite Hilbert direct sum of copies of `λ_G`.

**Sources**: [Fell 1962](https://doi.org/10.4153/cjm-1962-016-6), *Weak Containment and Induced Representations of Groups*; [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*; [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*


### Hulanicki--Reiter Characterization, Almost-Invariant Vectors, and Reiter's $(P_2)$ Property

`PaperLib.Topology.TopologicalGroup.FellAmenableKazhdanIsol.HulanickiReiter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalGroup/FellAmenableKazhdanIsol/HulanickiReiter.lean) · 26 public theorems · 3 definitions · 804 lines

This module develops $(K, \varepsilon)$-almost-invariant unit vectors for unitary representations of topological groups, proves the exact equivalence $$ 1_G \prec \pi \;\Longleftrightarrow\; \pi \text{ has compactly almost-invariant unit vectors} $$ for every strongly continuous unitary representation $\pi$ of a locally compact Hausdorff group $G$ (using the Milman--Raikov extreme-point approximation theorem), establishes Reiter's $(P_2)$ property and its equivalence with the existence of compactly almost-invariant unit vectors in the left-regular representation $\lambda_G$, and combines this with Fell's absorption principle to obtain the Hulanicki--Reiter theorem: $$ (P_2) \;\Longleftrightarrow\; \lambda_G \text{ has almost-invariant unit vectors} \;\Longleftrightarrow\; 1_G \prec \lambda_G \;\Longleftrightarrow\; \forall \pi,\; \pi \prec \lambda_G. $$

**Main definitions**

- `PaperLib.Topology.TopologicalGroup.IsAlmostInvariantVec`: $(K, \varepsilon)$-almost-invariant unit vectors for a continuous linear representation.
- `PaperLib.Topology.TopologicalGroup.HasCompactAlmostInvariantVectors`: existence of $(K, \varepsilon)$-almost-invariant unit vectors for compact $K \subseteq G$ and $\varepsilon > 0$ (delegating to `ContRepresentation.HasCompactAlmostInvariantVectors`).
- `PaperLib.Topology.TopologicalGroup.HasReiterP2`: Reiter's $(P_2)$ property for a left-invariant measure $\mu$ on $G$.

**Main results**

- `PaperLib.Topology.TopologicalGroup.norm_rep_sub_self_sq`, `PaperLib.Topology.TopologicalGroup.norm_rep_sub_self_sq_of_norm_eq_one`: displacement-norm identities via diagonal matrix coefficients.
- `PaperLib.Topology.TopologicalGroup.weaklyContained_trivial_of_hasCompactAlmostInvariantVectors`, `exists_isAlmostInvariantVec_of_finite_of_weaklyContained_trivial`, `PaperLib.Topology.TopologicalGroup.weaklyContained_trivial_iff_hasCompactAlmostInvariantVectors`, `PaperLib.Topology.TopologicalGroup.HasCompactAlmostInvariantVectors.of_weaklyContained_left`: exact equivalence $1_G \prec \pi \iff$ compactly almost-invariant unit vectors and forward transfer along weak containment.
- `PaperLib.Topology.TopologicalGroup.hasReiterP2_iff_realLp`, `PaperLib.Topology.TopologicalGroup.hasReiterP2_iff_hasCompactAlmostInvariantVectors_leftRegular`, `PaperLib.Topology.TopologicalGroup.hulanickiReiter_trivialWeaklyInRegular_iff`: real-$L^2$ formulation, modulus-contraction equivalence, and the Hulanicki--Reiter theorem.
- `PaperLib.Topology.TopologicalGroup.hasReiterP2_of_compactSpace`, `PaperLib.Topology.TopologicalGroup.weaklyContained_trivial_leftRegular_of_compactSpace`: Reiter's $(P_2)$ property and $1_G \prec \lambda_G$ for compact Hausdorff topological groups.

**Sources**: [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*; [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*


### Kazhdan's Property `(T)`, Fell--Wang Isolation, Compactness Dichotomy, and Permanence

`PaperLib.Topology.TopologicalGroup.FellAmenableKazhdanIsol.KazhdanIsolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalGroup/FellAmenableKazhdanIsol/KazhdanIsolation.lean) · 23 public theorems · 3 definitions · 1,365 lines

This module develops Kazhdan's property `(T)` for topological groups via compact Kazhdan pairs `(Q, ε)` and establishes the main structural and topological characterizations:

1. **Invariant vectors, Kazhdan pairs, and representation characterization**: `PaperLib.Topology.TopologicalGroup.HasNonzeroInvariantVec`, `PaperLib.Topology.TopologicalGroup.IsCompactKazhdanPair`, universe-independence via GNS cyclic subrepresentations (`IsCompactKazhdanPair.hasNonzeroInvariantVec_of_any_univ`), `PaperLib.Topology.TopologicalGroup.HasTopologicalPropertyT`, and the Bekka--de la Harpe--Valette characterization `PaperLib.Topology.TopologicalGroup.hasTopologicalPropertyT_iff_forall_rep`.
2. **Fell--Wang isolation criterion** (`kazhdanPropertyT_iff_trivialFellIsolated`): for any locally compact Hausdorff topological group $G$, $G$ has property `(T)` if and only if the trivial representation $1_G$ is an isolated point of the unitary dual $\widehat{G}$ in the Fell topology.
3. **Compact groups and the amenability dichotomy**: every compact Hausdorff topological group has property `(T)` (`hasTopologicalPropertyT_of_compactSpace`), and every locally compact Hausdorff group satisfying both Reiter's $(P_2)$ (or $1_G \prec \lambda_G$) and property `(T)` is compact (`compactSpace_of_hasReiterP2_of_hasTopologicalPropertyT`).
4. **Permanence properties**: preservation under continuous surjective homomorphisms, quotients, direct products, and passage from finite-index subgroups.

**Main definitions**

- `PaperLib.Topology.TopologicalGroup.HasNonzeroInvariantVec`: existence of a nonzero $G$-invariant vector for a continuous representation.
- `PaperLib.Topology.TopologicalGroup.IsCompactKazhdanPair`: compact Kazhdan pairs `(Q, ε)` for a topological group.
- `PaperLib.Topology.TopologicalGroup.HasTopologicalPropertyT`: Kazhdan's property `(T)` for topological groups.

**Main results**

- `PaperLib.Topology.TopologicalGroup.IsCompactKazhdanPair.hasNonzeroInvariantVec_of_any_univ`: universe-independence of compact Kazhdan pairs via GNS cyclic subrepresentations.
- `PaperLib.Topology.TopologicalGroup.hasTopologicalPropertyT_iff_forall_rep`: representation characterization via compactly almost-invariant unit vectors.
- `PaperLib.Topology.TopologicalGroup.kazhdanPropertyT_iff_trivialFellIsolated`, `hasTopologicalPropertyT_iff_trivialFellIsolated_and_forall_rep`: the Fell--Wang isolation criterion for locally compact Hausdorff groups.
- `PaperLib.Topology.TopologicalGroup.hasTopologicalPropertyT_of_compactSpace`: every compact Hausdorff topological group has property `(T)`.
- `PaperLib.Topology.TopologicalGroup.compactSpace_of_hasReiterP2_of_hasTopologicalPropertyT`, `compactSpace_of_trivialWeaklyInRegular_of_hasTopologicalPropertyT`: amenable locally compact Hausdorff groups with property `(T)` are compact.
- `PaperLib.Topology.TopologicalGroup.hasTopologicalPropertyT_of_surjective_continuousMonoidHom`, `PaperLib.Topology.TopologicalGroup.hasTopologicalPropertyT_quotient`, `PaperLib.Topology.TopologicalGroup.hasTopologicalPropertyT_prod`, `PaperLib.Topology.TopologicalGroup.hasTopologicalPropertyT_of_finiteIndex`: permanence under continuous surjections, quotients, products, and finite-index subgroups.

**Sources**: [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*; [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*


### The Fourier Algebra `A(G)` of a Locally Compact Group

`PaperLib.Topology.TopologicalGroup.FourierAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalGroup/FourierAlgebra/Basic.lean) · 44 public theorems · 20 definitions · 1,492 lines

This module constructs Eymard's Fourier algebra `PaperLib.TopologicalGroup.FourierAlgebra G μ` of a locally compact Hausdorff group `G` equipped with a left Haar measure `μ` under standard Lean axioms, realized concretely as the quotient Banach space of the projective tensor product `L²(G, μ) ⊗̂ L²(G, μ)*` embedded into `C₀(G, ℂ)` via coefficient functions of the left regular representation:

1. **Check map `f ↦ f(·⁻¹)`**: `PaperLib.TopologicalGroup.checkFn` on arbitrary functions and `PaperLib.ZeroAtInftyContinuousMap.check` as a `ℂ`-linear isometric involution on `C₀(G, ℂ)`.
2. **Left regular coefficient functions in `C₀(G, ℂ)`**: `PaperLib.TopologicalGroup.leftRegularCoeff μ ξ η g = ⟪η, μ.leftRegular ℂ ℂ 2 g ξ⟫_ℂ` is continuous, bounded by `‖ξ‖ * ‖η‖`, vanishes at infinity on `G` (`PaperLib.TopologicalGroup.leftRegularCoeffC0`), and lifts via `TauCeti.CompletedProjectiveTensor.liftIsometry` to a contractive `ℂ`-linear map `PaperLib.TopologicalGroup.fourierCoeffMap μ` from `TauCeti.CompletedProjectiveTensor ℂ (Lp ℂ 2 μ) (ContinuousLinearMap.HilbertDual ℂ (Lp ℂ 2 μ))` into `C₀(G, ℂ)`.
3. **The Fourier algebra `PaperLib.TopologicalGroup.FourierAlgebra G μ`**: defined as the range of `fourierCoeffMap μ` in `C₀(G, ℂ)` endowed with the quotient Banach space norm of `CompletedProjectiveTensor / ker (fourierCoeffMap μ)`, together with canonical embedding `FourierAlgebra.toC0CLM`, coefficient map `FourierAlgebra.coeff`, and the inversion involution `FourierAlgebra.check`, which sends `u ↦ u(·⁻¹)` and preserves `A(G)` on any locally compact Hausdorff group without assuming unimodularity or inversion-invariance of `μ`.

**Main declarations**

- `PaperLib.TopologicalGroup.checkFn`, `PaperLib.ZeroAtInftyContinuousMap.check`: group-inversion involution on functions and `C₀(G, ℂ)`.
- `PaperLib.TopologicalGroup.leftRegularCoeff`, `PaperLib.TopologicalGroup.leftRegularCoeffC0`, `PaperLib.TopologicalGroup.fourierCoeffMap`: coefficient functions of the left regular representation and their projective tensor product lift into `C₀(G, ℂ)`.
- `PaperLib.TopologicalGroup.FourierAlgebra`, `PaperLib.TopologicalGroup.FourierAlgebra.toC0CLM`, `PaperLib.TopologicalGroup.FourierAlgebra.coeff`, `PaperLib.TopologicalGroup.FourierAlgebra.check`, `PaperLib.TopologicalGroup.FourierAlgebra.comapLIE`: the Banach space `A(G)`, its contractive embedding into `C₀(G, ℂ)`, coefficient realization, inversion involution, and isometric transport along topological group isomorphisms.

**Literature-linked results**

- *theorem, exact match* — Establishes algebraic, isometric, continuity, and vanishing-at-infinity properties of the check map and left-regular coefficient functions. (22 declarations; Eymard 1964; Kaniuth & Lau 2018)
- *theorem, exact match* — Establishes the quotient Banach space norm, contractive embedding A(G) → C₀(G), coefficient bounds and density, inversion involution, and isometric transport along topological group isomorphisms. (21 declarations; Eymard 1964; Kaniuth & Lau 2018)

**Sources**: [Kaniuth & Lau 2018](https://doi.org/10.1090/surv/231), *Fourier and Fourier-Stieltjes Algebras on Locally Compact Groups*; [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Eymard 1964](https://doi.org/10.24033/bsmf.1607), *L'algèbre de Fourier d'un groupe localement compact*


### Regular Representations, Convolution Operators, and Approximate Identities in `A(G)`

`PaperLib.Topology.TopologicalGroup.FourierAlgebra.ConvolutionOperators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalGroup/FourierAlgebra/ConvolutionOperators.lean) · 58 public theorems · 11 definitions · 1,218 lines

This module develops the foundational `L²(G, μ)` operator calculus and approximate identity machinery on any locally compact Hausdorff Borel topological group `G` equipped with a regular left Haar measure `μ` (without assuming `SecondCountableTopology G` or `SigmaFinite μ`), under standard Lean axioms:

1. **Unimodular inversion invariance**: `isInvInvariant_of_isMulRightInvariant` proves `μ.IsInvInvariant` from `μ.IsHaarMeasure`, `μ.Regular`, and `μ.IsMulRightInvariant`.
2. **Regular and conjugation involutions**: `invLp`, `rightRegular`, `conjLp`, and `invConj` on `Lp ℂ 2 μ`.
3. **Convolution algebra and pairing bound**: `ccStar`, `ccConv`, `leftConvOp`, `rightConvOp`, adjoint and multiplicative homomorphisms, and `norm_integral_cc_mul_le`.
4. **Approximate identity net**: `exists_approxId_nhds` and `L²` convergence of right/left convolutions against compactly supported symmetric Dirac nets.

**Public declarations** (extracted from source; the module docstring lists none)

`isInvInvariant_of_isMulRightInvariant`, `invLp`, `coeFn_invLp`, `invLp_invLp`, `rightRegular`, `coeFn_rightRegular`, `rightRegular_mul`, `rightRegular_one`, `rightRegular_symm_eq`, `invLp_rightRegular`, `continuous_rightRegular_apply`, `conjLp`, `coeFn_conjLp`, `conjLp_conjLp`, `conjLp_add`, `conjLp_smul`, `conjLp_sub`, `norm_conjLp`, `inner_conjLp`, `continuous_conjLp`, `conjLpRealCLM`, `conjLp_leftRegular`, `rightRegular_comm_leftRegular`, `invConj`, `coeFn_invConj`, `invConj_invConj`, `invConj_add`, `invConj_smul`, `invConj_sub`, `inner_invConj`, `continuous_invConj`, `invLp_eq_conjLp_of_invConj_eq`, `ccStar`, `ccStar_apply`, `ccConj`, `ccConj_apply`, `ccConv`, `ccConv_apply`, `leftConvOp`, `leftConvOp_apply` …

**Literature-linked results**

- *theorem, exact match* — Proves inversion invariance of regular unimodular Haar measures, the *-algebra homomorphism properties of leftConvOp, the Fourier algebra pairing bound against operator closures, and L² convergence of compactly supported approximate identity nets. (7 declarations; Godement 1948; Eymard 1964; Kaniuth & Lau 2018)

**Sources**: [Eymard 1964](https://doi.org/10.24033/bsmf.1607), *L'algèbre de Fourier d'un groupe localement compact*; [Kaniuth & Lau 2018](https://doi.org/10.1090/surv/231), *Fourier and Fourier-Stieltjes Algebras on Locally Compact Groups*; [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Godement 1948](https://doi.org/10.1090/s0002-9947-1948-0023243-1), *Les fonctions de type positif et la théorie des groupes*


### Group von Neumann Algebra Predual Duality and Single-Coefficient Realization

`PaperLib.Topology.TopologicalGroup.FourierAlgebra.GroupVonNeumann` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalGroup/FourierAlgebra/GroupVonNeumann.lean) · 9 public theorems · 16 definitions · 1,495 lines

For an arbitrary locally compact Hausdorff Borel group `G` equipped with a regular left Haar measure `μ`, this module establishes (strictly under standard Lean axioms):

1. **Left regular von Neumann algebra** (`PaperLib.TopologicalGroup.leftRegularVNA`): the concrete von Neumann algebra `λ(G)''` on `Lp ℂ 2 μ` generated by the left regular representation `μ.leftRegular ℂ 2`.
2. **Eymard's isometric predual duality** (`PaperLib.TopologicalGroup.fourierAlgebraPredualEquiv`): `FourierAlgebra G μ ≃ₗᵢ[ℂ] VonNeumannAlgebra.Predual (leftRegularVNA μ)` sending `u` to the unique normal functional evaluating to `u g` on `λ(g)`.
3. **Scaled right regular unitary representation** (`PaperLib.TopologicalGroup.rightRegularEquiv`, `PaperLib.TopologicalGroup.rightRegularCLM`): on any `(G, μ)` (without unimodularity), the right-translation modular factor `c(g)` yields unitaries `ρ(g)` in `(leftRegularVNA μ).commutant` whose matrix coefficients `g ↦ ⟪η, ρ(g) ξ⟫_ℂ` belong to `C₀(G, ℂ)` (`PaperLib.TopologicalGroup.rightRegularMatrixCoeffC0`).
4. **Proper infiniteness of `VN(G)'` for non-unimodular groups** (`isProperlyInfinite_commutant_leftRegularVNA_of_not_isMulRightInvariant`): if `¬ μ.IsMulRightInvariant`, then `(leftRegularVNA μ).commutant.IsProperlyInfinite`.
5. **Single-coefficient realization** (`FourierAlgebra.exists_coeff_norm_eq_of_not_isMulRightInvariant`, `FourierAlgebra.exists_coeff_norm_eq_unconditional`): every `u : FourierAlgebra G μ` equals `FourierAlgebra.coeff μ ξ η` with `‖u‖ = ‖ξ‖ * ‖η‖`.

**Public declarations** (extracted from source; the module docstring lists none)

`leftRegularVNA`, `leftRegular_mem_leftRegularVNA`, `fourierAlgebraPredualEquiv`, `fourierAlgebraPredualEquiv_apply`, `rightRegularEquiv`, `rightRegularCLM`, `rightRegularCLM_apply`, `rightRegularEquiv_mul`, `rightRegularCLM_mem_commutant_leftRegularVNA`, `rightRegularMatrixCoeffC0`, `rightRegularMatrixCoeffC0_apply`, `isProperlyInfinite_commutant_leftRegularVNA_of_not_isMulRightInvariant`, `FourierAlgebra.exists_coeff_norm_eq_of_not_isMulRightInvariant`, `FourierAlgebra.exists_coeff_norm_eq_unconditional`

**Literature-linked results**

- *theorem, exact match* — Proves Eymard's isometric predual isomorphism A(G) ≃ VN(G)_* with evaluation at left regular operators λ(g). (3 declarations; Eymard 1964; Kaniuth & Lau 2018)
- *theorem, exact match* — Proves evaluation/composition laws for the scaled right regular representation, that VN(G)' is properly infinite whenever μ is not right-invariant, and deduces Eymard's single-coefficient realization u = ξ *_λ η with ‖u‖ = ‖ξ‖ * ‖η‖ unconditionally for all locally compact Hausdorff Borel groups. (7 declarations; Eymard 1964; Kaniuth & Lau 2018; Takesaki 1979)

**Sources**: [Eymard 1964](https://doi.org/10.24033/bsmf.1607), *L'algèbre de Fourier d'un groupe localement compact*; [Kaniuth & Lau 2018](https://doi.org/10.1090/surv/231), *Fourier and Fourier-Stieltjes Algebras on Locally Compact Groups*; [Takesaki 1979](https://doi.org/10.1007/978-1-4612-6188-9), *Theory of Operator Algebras I*


### Herz–Arsac Restriction and Extension Theorems for the Fourier Algebra `A(G)`

`PaperLib.Topology.TopologicalGroup.FourierAlgebra.HerzRestriction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalGroup/FourierAlgebra/HerzRestriction.lean) · 4 public theorems · 3 definitions · 1,441 lines

We prove the full Herz–Arsac restriction and near-isometric extension theorems for the Fourier algebra `A(G)` of an arbitrary locally compact Hausdorff group `G` and any closed subgroup `H ≤ G`, equipped with arbitrary regular left Haar measures `μG` and `μH`, directly under standard Lean axioms (with no `SecondCountableTopology`, `SigmaFinite`, `NormalSpace`, unimodularity, or quotient-measure assumptions):

- `PaperLib.TopologicalGroup.FourierAlgebra.exists_restrict_norm_le`: every `u ∈ A(G)` restricts to an element `w ∈ A(H)` with `‖w‖ ≤ ‖u‖`.
- `PaperLib.TopologicalGroup.FourierAlgebra.restrictCLM`: the resulting contractive continuous linear restriction map `A(G) →L[ℂ] A(H)`.
- `PaperLib.TopologicalGroup.FourierAlgebra.exists_extend_norm_le`: for every `w ∈ A(H)` and `ε > 0`, there exists `u ∈ A(G)` extending `w` with `‖u‖ ≤ ‖w‖ + ε`.

**Public declarations** (extracted from source; the module docstring lists none)

`subgroupAvg`, `exists_restrict_norm_le`, `restrictCLM`, `restrictCLM_apply`, `norm_restrictCLM_le`, `exists_extend_norm_le`

**Sources**: [Herz 1973](https://doi.org/10.5802/aif.473), *Harmonic synthesis for subgroups*; [Arsac 1976](https://openalex.org/W2635282249), *Sur l'espace de Banach engendré par les coefficients d'une représentation unitaire*; [Kaniuth & Lau 2018](https://doi.org/10.1090/surv/231), *Fourier and Fourier-Stieltjes Algebras on Locally Compact Groups*; [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*


### Pointwise Multiplication Closure of the Fourier Algebra

`PaperLib.Topology.TopologicalGroup.FourierAlgebra.PointwiseProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalGroup/FourierAlgebra/PointwiseProduct.lean) · 13 public theorems · 2 definitions · 1,193 lines

This module proves Eymard's submultiplicative pointwise multiplication theorem for `PaperLib.TopologicalGroup.FourierAlgebra G μ` on any locally compact Hausdorff group `G` with regular left Haar measure `μ`, strictly under standard Lean axioms.

**Main results**

- `PaperLib.TopologicalGroup.continuous_integral_of_compact_support`: continuity of parameter integrals `x ↦ ∫ y, f x y ∂ν` when `f : X → Y → E` is continuous and uniformly supported in a compact set `K₂ ⊆ Y`.
- `PaperLib.TopologicalGroup.integral_integral_swap_of_compact_support`: Fubini theorem for continuous compactly supported functions on arbitrary Hausdorff Borel spaces with measures finite on compact sets (via Stone–Weierstrass on compact products, without second countability or `SigmaFinite`).
- `PaperLib.TopologicalGroup.FourierAlgebra.exists_hasSum_coeff_of_norm_lt`: series expansion of elements of `FourierAlgebra G μ` into left-regular coefficients with cost arbitrarily close to `‖u‖`.
- `PaperLib.TopologicalGroup.FourierAlgebra.exists_cc_norm_sub_lt`: density of compactly supported continuous functions in `Lp ℂ 2 μ`.
- `PaperLib.TopologicalGroup.FourierAlgebra.exists_mul_norm_le`: for `u, v : FourierAlgebra G μ`, there exists `w : FourierAlgebra G μ` with `∀ g, w g = u g * v g` and `‖w‖ ≤ ‖u‖ * ‖v‖`.

**Sources**: [Eymard 1964](https://doi.org/10.24033/bsmf.1607), *L'algèbre de Fourier d'un groupe localement compact*; [Kaniuth & Lau 2018](https://doi.org/10.1090/surv/231), *Fourier and Fourier-Stieltjes Algebras on Locally Compact Groups*; [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*


### Godement's Square-Root Theorem and Unimodular Single-Vector Realization in `A(G)`

`PaperLib.Topology.TopologicalGroup.FourierAlgebra.UnimodularSquareRoot` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalGroup/FourierAlgebra/UnimodularSquareRoot.lean) · 2 public theorems · 3 definitions · 1,497 lines

Building on `PaperLib.TopologicalGroup.FourierAlgebra.ConvolutionOperators`, this module proves Godement's square-root theorem for finite sums of compactly supported positive-definite coefficients, the Powers–Størmer inequality in `L²(G, μ)`, and the unimodular single-vector realization theorem for `ℓ²`-series of diagonal coefficients in `PaperLib.TopologicalGroup.FourierAlgebra G μ` under standard Lean axioms (without assuming `SecondCountableTopology G` or `SigmaFinite μ`).

**Main results**

- `PaperLib.TopologicalGroup.FourierAlgebra.exists_cc_sum_coeff_eq`: Godement's square-root theorem and Powers–Størmer inequality for finite `C_c(G, ℂ)` positive-definite sums.
- `PaperLib.TopologicalGroup.FourierAlgebra.exists_coeff_eq_tsum_of_isMulRightInvariant`: every `ℓ²`-series `∑' n, coeff μ (ξ n) (ξ n)` in `A(G)` is realized by a single vector `η : Lp ℂ 2 μ` with `∀ g, coeff μ η η g = ∑' n, coeff μ (ξ n) (ξ n) g`.

**Literature-linked results**

- *theorem, exact match* — Proves Godement's square-root theorem and the Powers–Størmer inequality ‖g₁ - g₂‖² ≤ ‖u₁ - u₂‖_{A(G)} for finite sums of compactly supported diagonal coefficients on unimodular locally compact groups. (1 declaration; Godement 1948; Powers & Størmer 1970; Kaniuth & Lau 2018)
- *theorem, exact match* — Proves that every ℓ²-series ∑' n, coeff μ (ξ n) (ξ n) in the Fourier algebra A(G) of a unimodular locally compact Hausdorff Borel group is realized pointwise by a single vector η ∈ L²(G, μ). (1 declaration; Eymard 1964; Kaniuth & Lau 2018)

**Sources**: [Godement 1948](https://doi.org/10.1090/s0002-9947-1948-0023243-1), *Les fonctions de type positif et la théorie des groupes*; [Powers & Størmer 1970](https://doi.org/10.1007/bf01645492), *Free states of the canonical anticommutation relations*; [Eymard 1964](https://doi.org/10.24033/bsmf.1607), *L'algèbre de Fourier d'un groupe localement compact*; [Kaniuth & Lau 2018](https://doi.org/10.1090/surv/231), *Fourier and Fourier-Stieltjes Algebras on Locally Compact Groups*


### Conjugation Averaging and Central Fourier Vanishing on the Heisenberg Group

`PaperLib.Topology.TopologicalGroup.HeisenbergPlancherel.CentralAveraging` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalGroup/HeisenbergPlancherel/CentralAveraging.lean) · 1 public theorems · 0 definitions · 1,035 lines

This module establishes a uniform second-order integration-by-parts decay bound for the Gaussian-regularized conjugation-averaged kernels on `HeisenbergGroupN 1`, and proves that if `z * gaussianTwistedOp π φ = 0` for every frequency profile `φ` compactly supported away from zero, then the central one-parameter subgroup action `τ ↦ z (π (0, 0, τ) v)` annihilates the inverse Fourier transform of every such profile.

**Main declarations**

- `PaperLib.HeisenbergGroupN.central_fourier_vanishing_of_gaussianTwistedOp_zero`: vanishing of central Fourier integrals against `τ ↦ z (π ⟨0, 0, τ⟩ v)` whenever `z * gaussianTwistedOp π φ = 0` for all `IsCompactAwayFromZero φ`.

**Sources**: [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*


### Frequency-Localized Gaussian Twisted Kernels on the Heisenberg Group

`PaperLib.Topology.TopologicalGroup.HeisenbergPlancherel.GaussianKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalGroup/HeisenbergPlancherel/GaussianKernel.lean) · 29 public theorems · 3 definitions · 879 lines

This module constructs frequency-localized Gaussian twisted kernels on the 3-dimensional real Heisenberg group `HeisenbergGroupN 1` and establishes their integrability, involution symmetry, and central Fourier slice inversion under standard Lean axioms.

**Main declarations**

- `PaperLib.HeisenbergGroupN.measurableEquivRealTriple`, `PaperLib.HeisenbergGroupN.integral_heisenbergOne_eq_prod`
- `PaperLib.HeisenbergGroupN.norm_integral_mul_cexp_le_ibp`, `PaperLib.HeisenbergGroupN.fourier_inversion_angular`
- `PaperLib.HeisenbergGroupN.IsCompactAwayFromZero`, `PaperLib.HeisenbergGroupN.gaussianTwistedKernel`, `PaperLib.HeisenbergGroupN.gaussianTwistedKernel_def`
- `PaperLib.HeisenbergGroupN.continuous_gaussianTwistedKernel`, `PaperLib.HeisenbergGroupN.exists_bound_norm_gaussianTwistedKernel`, `PaperLib.HeisenbergGroupN.integrable_gaussianTwistedKernel`, `PaperLib.HeisenbergGroupN.integral_gaussianTwistedKernel_mul_cexp`

**Sources**: [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*


### Integrated Gaussian Twisted Operators on the Heisenberg Group

`PaperLib.Topology.TopologicalGroup.HeisenbergPlancherel.GaussianTwisted` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalGroup/HeisenbergPlancherel/GaussianTwisted.lean) · 10 public theorems · 1 definitions · 603 lines

This module proves the exact twisted-convolution identity for frequency-localized Gaussian kernels on `HeisenbergGroupN 1` and develops the corresponding integrated operators `gaussianTwistedOp` for strongly continuous unitary representations, including membership in the generated von Neumann algebra, adjoints, the exact sandwich multiplication identity, and five-factor commutativity.

**Main declarations**

- `PaperLib.HeisenbergGroupN.integral_gaussianTwistedKernel_mul_left_translate`
- `PaperLib.HeisenbergGroupN.gaussianTwistedOp`, `PaperLib.HeisenbergGroupN.gaussianTwistedOp_apply`, `PaperLib.HeisenbergGroupN.gaussianTwistedOp_mem_adjoin`, `PaperLib.HeisenbergGroupN.star_gaussianTwistedOp`, `PaperLib.HeisenbergGroupN.gaussianTwistedOp_mul_rep_mul`, `PaperLib.HeisenbergGroupN.gaussianTwistedOp_mul_rep_mul_comm`

**Sources**: [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*


### Integral-Kernel Hilbert–Schmidt Operators and the Heisenberg Plancherel Identity

`PaperLib.Topology.TopologicalGroup.HeisenbergPlancherel.IntegralKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalGroup/HeisenbergPlancherel/IntegralKernel.lean) · 17 public theorems · 8 definitions · 1,447 lines

This module establishes three foundational analytic ingredients for the Schrödinger representations and Plancherel theorem of the 3-dimensional real Heisenberg group `HeisenbergGroupN 1`, proved unconditionally under standard Lean axioms:

1. **Integral-kernel Hilbert–Schmidt criterion (`PaperLib.MeasureTheory`)**: If `K ∈ L²(ℝ × ℝ, ℂ)` and `T : L²(ℝ) →L[ℂ] L²(ℝ)` acts on the Hermite orthonormal basis `TauCeti.hermiteHilbertBasis ℂ` as the integral operator with kernel `K`, then `T` is Hilbert–Schmidt with exact Hilbert–Schmidt energy `T.hilbertSchmidtEnergy (TauCeti.hermiteHilbertBasis ℂ) = ENNReal.ofReal (∫ p, ‖K p‖ ^ 2)` and squared Hilbert–Schmidt norm `T.hilbertSchmidtNorm ^ 2 = ∫ p, ‖K p‖ ^ 2`.
2. **Schrödinger integral kernel and Plancherel identity (`PaperLib.HeisenbergGroupN`)**: For `f : C_c(HeisenbergGroupN 1, ℂ)` and `t : ℝ`, the Schrödinger integral kernel `PaperLib.HeisenbergGroupN.schrodingerKernel t f` represents the integrated Schrödinger operator on `L²(ℝ)`, lies in `L²(ℝ × ℝ)` for every `t ≠ 0`, and satisfies the exact Plancherel identity `∫ η, ‖f η‖ ^ 2 = ∫ t : {t : ℝ // t ≠ 0}, (∫ p, ‖schrodingerKernel t.1 f p‖ ^ 2) ∂μPl` with respect to the Plancherel measure `μPl = (1 / 4) |t| dt`.
3. **Gaussian rank-one projection and irreducibility helpers (`PaperLib.HeisenbergGroupN`)**: The unit-norm ground-state Gaussian `PaperLib.HeisenbergGroupN.schrodingerGaussianVec` yields an explicit integrable Gaussian phase-space weight `PaperLib.HeisenbergGroupN.schrodingerGaussianWeight t` whose integrated Schrödinger matrix coefficients produce the rank-one projection `⟪ψ, γ⟫_ℂ * ⟪γ, φ⟫_ℂ`, and any `h ∈ L²(ℝ)` orthogonal to all Schrödinger translates of `γ` vanishes identically.

**Main declarations**

- `PaperLib.MeasureTheory.hilbertSchmidtEnergy_of_integralKernel`, `PaperLib.MeasureTheory.isHilbertSchmidt_of_integralKernel`, `PaperLib.MeasureTheory.hilbertSchmidtNorm_sq_of_integralKernel`: Hilbert–Schmidt identity for `L²` integral-kernel operators on `Lp ℂ 2 (volume : Measure ℝ)`.
- `PaperLib.HeisenbergGroupN.schrodingerKernel`, `PaperLib.HeisenbergGroupN.ae_eq_integral_schrodingerKernel`, `PaperLib.HeisenbergGroupN.memLp_schrodingerKernel`, `PaperLib.HeisenbergGroupN.integral_norm_sq_schrodingerKernel`, `PaperLib.HeisenbergGroupN.integrable_plancherel_schrodingerKernel`, `PaperLib.HeisenbergGroupN.plancherel_identity_schrodingerKernel`: Schrödinger integral kernel and exact Plancherel identity on `HeisenbergGroupN 1`.
- `PaperLib.HeisenbergGroupN.schrodingerGaussianVec`, `PaperLib.HeisenbergGroupN.norm_schrodingerGaussianVec`, `PaperLib.HeisenbergGroupN.schrodingerGaussianWeight`, `PaperLib.HeisenbergGroupN.integrable_schrodingerGaussianWeight`, `PaperLib.HeisenbergGroupN.schrodinger_gaussian_rankOne_inner`, `PaperLib.HeisenbergGroupN.eq_zero_of_orthogonal_schrodinger_gaussian`: Gaussian ground-state rank-one projection and cyclicity/irreducibility identities.

**Sources**: [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*


### Type I Property of the 3-Dimensional Heisenberg Group

`PaperLib.Topology.TopologicalGroup.HeisenbergPlancherel.TypeI` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalGroup/HeisenbergPlancherel/TypeI.lean) · 2 public theorems · 0 definitions · 1,152 lines

This module proves unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) that every strongly continuous unitary representation of the 3-dimensional real Heisenberg group `HeisenbergGroupN 1` on an arbitrary complete complex Hilbert space `H` generates a Type I von Neumann algebra, and consequently that `HeisenbergGroupN 1` is a Type I locally compact group (`TopologicalGroup.IsTypeIGroup (HeisenbergGroupN 1)`).

**Main declarations**

- `PaperLib.HeisenbergGroupN.isTypeI_adjoin_of_isUnitary_isStronglyContinuous`: for any strongly continuous unitary representation `π` of `HeisenbergGroupN 1` on a complete complex Hilbert space `H`, the generated von Neumann algebra `π(HeisenbergGroupN 1)''` has Murray–von Neumann Type I.
- `PaperLib.HeisenbergGroupN.isTypeIGroup_heisenbergOne`: `HeisenbergGroupN 1` is a Type I topological group (`TopologicalGroup.IsTypeIGroup (HeisenbergGroupN 1)`).

**Sources**: [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Sakai 1998](https://doi.org/10.1007/978-3-642-61993-9), *C*-Algebras and W*-Algebras*


### The Malcev--Iwasawa Structure Theorem for Connected Locally Compact Groups

`PaperLib.Topology.TopologicalGroup.MalcevIwasawaStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalGroup/MalcevIwasawaStructure.lean) · 5 public theorems · 2 definitions · 904 lines

Flags: **1 megatheorem** (stated, not proved) · 2 results depend on megatheorems

This module states the canonical Malcev--Iwasawa--Montgomery--Zippin structure theorem for connected locally compact Hausdorff topological groups as a single published megatheorem, establishes under standard Lean axioms its unconditional base cases, hypothesis-sharpness counterexamples, a Serre fibration five-lemma for bases, and a mod-2 top-homology dimension bound for weak homotopy equivalences between compact connected topological manifolds, and derives the pointed subgroup-fixing Euclidean decomposition of connected finite-dimensional real Lie groups.

**Megatheorems (literature results taken as axioms)**

- `malcev_iwasawa_connected_locallyCompact` — Malcev--Iwasawa Structure Theorem for Connected Locally Compact Groups [Malcev 1945; Iwasawa 1949; Montgomery & Zippin 1955; Hilgert & Neeb 2012]

**Main results**

- `PaperLib.TopologicalGroup.malcev_iwasawa_connected_locallyCompact`: every connected locally compact Hausdorff topological group `G` admits a maximal compact subgroup `K`, a natural number `r`, and subgroups `H : Fin r → Subgroup G` each isomorphic as a topological group to `Multiplicative ℝ` such that ordered multiplication `K × (∀ i, H i) → G` is a homeomorphism and every compact subgroup of `G` conjugates into `K`.
- `PaperLib.TopologicalGroup.isWeakHomotopyEquivalence_base_of_commSq` (standard Lean axioms): Serre fibration five-lemma for bases over path-connected spaces with path-connected fibers.
- `PaperLib.TopologicalGroup.finrank_le_of_isWeakHomotopyEquivalence_compact_connected` (standard Lean axioms): if a compact connected `d₁`-manifold maps by a weak homotopy equivalence to a compact connected `d₂`-manifold, then `d₂ ≤ d₁`.
- `PaperLib.TopologicalGroup.exists_maxCompact_prod_euclidean_fixing_subgroup`: for a connected finite-dimensional real Lie group `G` and compact subgroup `C ≤ G`, there exist a maximal compact subgroup `K ≥ C` and a homeomorphism `e : K × EuclideanSpace ℝ (Fin (lieDim G - lieDim K)) ≃ₜ G` satisfying `e (k, 0) = k` for all `k : K`.
- `PaperLib.TopologicalGroup.isWeakHomotopyEquivalence_subtype_of_isMaximalCompact`: the inclusion of a maximal compact subgroup into a connected finite-dimensional real Lie group is a weak homotopy equivalence.

**Literature-linked results**

- *theorem, exact match* — Axiomatized as a PaperLib megatheorem. Malcev--Iwasawa--Montgomery--Zippin structure theorem (Iwasawa 1949 Theorems 6 and 13; Montgomery--Zippin 1955 Section 4.13 p. 188; Hilgert--Neeb 2012 Theorem 14.1.3): every connected locally compact Hausdorff group decomposes topologically as a product of a maximal compact subgroup K and finitely many one-parameter subgroups isomorphic to R, with every compact subgroup conjugate into K. (1 declaration; Malcev 1945; Iwasawa 1949; Montgomery & Zippin 1955; Hilgert & Neeb 2012)
- *theorem, close match* — Serre fibration five-lemma for induced maps on bases over path-connected spaces and mod-2 top-homology dimension bound for weak homotopy equivalences between compact connected manifolds (Hatcher 2002 Sections 3.3, 4.1, and 4.2), proved under standard Lean axioms. (2 declarations; Hatcher 2002)
- *theorem, exact match* — Subgroup-fixing Malcev--Iwasawa Euclidean decomposition for connected finite-dimensional real Lie groups, derived from malcev_iwasawa_connected_locallyCompact and invariance of domain. (1 declaration; Malcev 1945; Iwasawa 1949; Hilgert & Neeb 2012)

**Sources**: [Malcev 1945](https://openalex.org/W2625933143), *On the theory of the Lie groups in the large*; [Iwasawa 1949](https://doi.org/10.2307/1969548), *On Some Types of Topological Groups*; [Montgomery & Zippin 1955](https://openalex.org/W2012588304), *Topological Transformation Groups*; [Hilgert & Neeb 2012](https://doi.org/10.1007/978-0-387-84794-8), *Structure and Geometry of Lie Groups*; [Tao 2014](https://doi.org/10.1090/gsm/153), *Hilbert's Fifth Problem and Related Topics*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*


### Central Groups, Compact Overgroups of Abelian Groups, and Moore Groups

`PaperLib.Topology.TopologicalGroup.MooreGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalGroup/MooreGroup.lean) · 9 public theorems · 4 definitions · 320 lines

Building on `TopologicalGroup.IsSINGroup` from `PaperLib.Topology.Algebra.RoelckeUniformity`, this module develops three classes of topological groups central to noncommutative harmonic analysis and duality theory:

1. **Central groups** (`TopologicalGroup.IsCentralGroup G`, `[Z]`-groups): topological groups whose quotient `G ⧸ Subgroup.center G` by the center is compact.
2. **Compact overgroups of abelian groups** (`TopologicalGroup.IsCompactOvergroupOfAbelian G`): topological groups admitting closed subgroups `Z` (abelian) and `K` (compact) that commute elementwise and satisfy `G = Z · K`.
3. **Moore groups** (`TopologicalGroup.IsMooreGroup G`): topological groups for which every strongly continuous unitary topologically irreducible Hilbert-space representation is finite-dimensional.

**Main declarations**

- `TopologicalGroup.IsCentralGroup`, `TopologicalGroup.IsCentralGroup.of_commGroup`, `TopologicalGroup.IsCentralGroup.of_compactSpace`, `TopologicalGroup.IsCentralGroup.isSINGroup`: central topological groups (`CompactSpace (G ⧸ Subgroup.center G)`) and the theorem that every central topological group is a SIN group (`TopologicalGroup.IsSINGroup`).
- `TopologicalGroup.IsCompactOvergroupOfAbelian`, `TopologicalGroup.IsCompactOvergroupOfAbelian.isCentralGroup`, `TopologicalGroup.IsCompactOvergroupOfAbelian.isSINGroup`, `TopologicalGroup.instIsCompactOvergroupOfAbelianProd`: compact overgroups of abelian groups, their inclusion in central and SIN groups, and the product model `Z × K`.
- `TopologicalGroup.IsTopologicallyIrreducible`, `TopologicalGroup.IsMooreGroup`, `TopologicalGroup.IsMooreGroup.of_finite`, `TopologicalGroup.IsMooreGroup.of_surjective`, `TopologicalGroup.IsMooreGroup.quotient`: topologically irreducible continuous representations, Moore groups, finite-group theorem, and quotient permanence.

**Sources**: [Moore 1972](https://doi.org/10.1090/s0002-9947-1972-0302817-8), *Groups with Finite Dimensional Irreducible Representations*; [Grosser & Moskowitz 1971](https://doi.org/10.1515/crll.1971.246.1), *Compactness conditions in topological groups*; [Kaniuth & Lau 2018](https://doi.org/10.1090/surv/231), *Fourier and Fourier-Stieltjes Algebras on Locally Compact Groups*; [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*


### Normalizer Quotients, Kwiatkowska–Solecki Property $(*)$, and Pointwise Isometry Groups

`PaperLib.Topology.TopologicalGroup.PolishIsometryGroup.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalGroup/PolishIsometryGroup/Basic.lean) · 104 public theorems · 18 definitions · 1,477 lines

Standard Lean axioms topological-group and metric foundations for Polish isometry groups and the Kwiatkowska–Solecki characterization: normalizer quotients `PaperLib.Subgroup.NormalizerQuotient H`, Kwiatkowska–Solecki Property $(*)$ (`PaperLib.TopologicalGroup.IsKwiatkowskaSoleckiSubgroup`, `PaperLib.TopologicalGroup.HasKwiatkowskaSoleckiProperty`), the pointwise isometry group `PaperLib.Metric.PointwiseIsometryGroup M`, `{0, 1}`-discrete metric spaces `PaperLib.Metric.DiscreteZeroOne α`, Polishness via double dense restriction and Cauchy completion, proper and discrete sufficient conditions, finite base cases, and four sharpness counterexamples (under standard Lean axioms).

**Main declarations**

- `PaperLib.Subgroup.NormalizerQuotient`, `PaperLib.Subgroup.NormalizerQuotient.toQuotient`, `PaperLib.Subgroup.NormalizerQuotient.locallyCompactSpace_iff`, `PaperLib.Subgroup.NormalizerQuotient.continuousMulEquivMap`.
- `PaperLib.TopologicalGroup.IsKwiatkowskaSoleckiSubgroup`, `PaperLib.TopologicalGroup.HasKwiatkowskaSoleckiProperty`, `PaperLib.TopologicalGroup.hasKwiatkowskaSoleckiProperty_congr`, `PaperLib.TopologicalGroup.hasKwiatkowskaSoleckiProperty_of_locallyCompactSpace`, `PaperLib.TopologicalGroup.hasKwiatkowskaSoleckiProperty_of_nonarchimedeanGroup`.
- `PaperLib.Metric.PointwiseIsometryGroup`, `PaperLib.Metric.PointwiseIsometryGroup.congr`, `PaperLib.Metric.PointwiseIsometryGroup.uliftContinuousMulEquiv`, `PaperLib.Metric.PointwiseIsometryGroup.instPolishSpaceOfCompleteSpace`, `PaperLib.Metric.PointwiseIsometryGroup.toCompletion`, `PaperLib.Metric.PointwiseIsometryGroup.instPolishSpace`, `PaperLib.Metric.locallyCompactSpace_pointwiseIsometryGroup_of_properSpace`, `PaperLib.Metric.hasKwiatkowskaSoleckiProperty_pointwiseIsometryGroup_of_properSpace`, `PaperLib.Metric.PointwiseIsometryGroup.instNonarchimedeanGroupOfDiscreteTopology`, `PaperLib.Metric.DiscreteZeroOne`, `PaperLib.Metric.pointwiseIsometryGroupDiscreteZeroOneBoolEquiv`.
- `PaperLib.TopologicalGroup.hasKwiatkowskaSoleckiProperty_multiplicative_normedSpace_iff`, `PaperLib.TopologicalGroup.not_hasKwiatkowskaSoleckiProperty_multiplicative_lp_two`, `PaperLib.TopologicalGroup.not_hasKwiatkowskaSoleckiProperty_multiplicative_rat`, `PaperLib.Metric.not_secondCountableTopology_pointwiseIsometryGroup_of_uncountable_discrete`, `PaperLib.Metric.not_polishSpace_pointwiseIsometryGroup_rat`.

**Sources**: [Gao 2009](https://doi.org/10.1201/9781584887942), *Invariant Descriptive Set Theory*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Kwiatkowska & Solecki 2011](https://doi.org/10.1017/s0143385709001138), *Spatial models of Boolean actions and groups of isometries*; [Gao & Kechris 2003](https://doi.org/10.1090/memo/0766), *On the classification of Polish metric spaces up to isometry*


### Compact-Ball Chain Decomposition and Local Compactness of Stabilized Isometry Groups

`PaperLib.Topology.TopologicalGroup.PolishIsometryGroup.CompactBallDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalGroup/PolishIsometryGroup/CompactBallDecomposition.lean) · 19 public theorems · 5 definitions · 509 lines

For a locally compact metric space `M`, this module constructs the canonical isometry-invariant compact-ball radius function `PaperLib.Metric.compactRadius`, the associated clopen equivalence relation `PaperLib.Metric.compactChainRel` whose classes partition `M` into countably many clopen pieces when `M` is separable, and proves that for every finite subset `F : Finset M` the pointwise isometry group of the finite union of classes `⋃ x ∈ F, compactChainClass x` is locally compact (under standard Lean axioms).

**Main declarations**

- `PaperLib.Metric.compactRadius`: maximal radius in $[0, 1]$ whose closed ball is compact.
- `PaperLib.Metric.compactRadius_pos`, `PaperLib.Metric.compactRadius_le_one`, `PaperLib.Metric.isCompact_closedBall_of_lt_compactRadius`, `PaperLib.Metric.compactRadius_map`, `PaperLib.Metric.abs_compactRadius_sub_le`.
- `PaperLib.Metric.compactChainRel`, `PaperLib.Metric.compactChainSetoid`, `PaperLib.Metric.compactChainClass`: the isometry-invariant clopen chain equivalence relation.
- `PaperLib.Metric.isOpen_compactChainClass`, `PaperLib.Metric.isClosed_compactChainClass`, `PaperLib.Metric.compactChainRel_map`, `PaperLib.Metric.countable_quotient_compactChainSetoid`.
- `PaperLib.Metric.locallyCompactSpace_pointwiseIsometryGroup_of_finset_classes`: local compactness of `PointwiseIsometryGroup (⋃ x ∈ F, compactChainClass x)`.

**Sources**: [Gao & Kechris 2003](https://doi.org/10.1090/memo/0766), *On the classification of Polish metric spaces up to isometry*; [Kwiatkowska & Solecki 2011](https://doi.org/10.1017/s0143385709001138), *Spatial models of Boolean actions and groups of isometries*


### Raïkov Completeness, Bounded Coset Metrics, and Universe Transfer

`PaperLib.Topology.TopologicalGroup.PolishIsometryGroup.CosetMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalGroup/PolishIsometryGroup/CosetMetric.lean) · 3 public theorems · 1 definitions · 552 lines

This module provides three foundational ingredients for the sufficiency direction of the Kwiatkowska–Solecki characterization of Polish isometry groups:

1. `PaperLib.TopologicalGroup.isRaikovComplete_of_polishSpace`: every Polish topological group is Raïkov-complete (complete in its two-sided uniformity), proved via Baire category inside `RaikovCompletion G`.
2. `PaperLib.TopologicalGroup.exists_leftInvariant_bounded_metricSpace_quotient`: for any Kwiatkowska–Solecki subgroup $H \le G$ of a Polish group $G$, the coset space $G / H$ admits a compatible left-$G$-invariant metric of diameter at most $1 / 10$.
3. `PaperLib.Metric.exists_isometryEquiv_in_universe_of_separableSpace`: every separable metric space in universe `u` is isometrically equivalent to a metric space in any prescribed universe `v`.

**Public declarations** (extracted from source; the module docstring lists none)

`TopologicalGroup.isRaikovComplete_of_polishSpace`, `TopologicalGroup.exists_leftInvariant_bounded_metricSpace_quotient`, `Metric.exists_isometryEquiv_in_universe_of_separableSpace`

**Sources**: [Gao 2009](https://doi.org/10.1201/9781584887942), *Invariant Descriptive Set Theory*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Kwiatkowska & Solecki 2011](https://doi.org/10.1017/s0143385709001138), *Spatial models of Boolean actions and groups of isometries*


### Topological Group Equivalence Between `PointwiseIsometryGroup M` and `M ≃ᵢ M`

`PaperLib.Topology.TopologicalGroup.PolishIsometryGroup.IsometryEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalGroup/PolishIsometryGroup/IsometryEquiv.lean) · 18 public theorems · 1 definitions · 276 lines

Flags: 5 results depend on megatheorems

For any pseudo-metric space $M$, surjective isometries are $1$-Lipschitz and therefore form an equicontinuous family on $M$. By the equicontinuity direction of the Arzelà–Ascoli theorem (`IsometryEquiv.isInducing_coe`), the compact-open topology placed on `M ≃ᵢ M` in `TauCeti.Topology.MetricSpace.Isometry.Group` coincides with the topology of pointwise convergence on `PaperLib.Metric.PointwiseIsometryGroup M`.

**Main declarations**

- `PaperLib.Metric.PointwiseIsometryGroup.continuousMulEquivIsometryEquiv`: canonical topological group isomorphism `PaperLib.Metric.PointwiseIsometryGroup M ≃ₜ* (M ≃ᵢ M)`.
- `PaperLib.IsometryEquiv.polishSpace_of_completeSpace`, `PaperLib.IsometryEquiv.instPolishSpace`: Polishness of `M ≃ᵢ M` when $M$ is a complete separable or locally compact separable metric space.
- `PaperLib.IsometryEquiv.locallyCompactSpace_of_properSpace`, `PaperLib.IsometryEquiv.hasKwiatkowskaSoleckiProperty_of_properSpace`, `PaperLib.IsometryEquiv.hasKwiatkowskaSoleckiProperty_of_discreteTopology`: local compactness and Kwiatkowska–Solecki Property $(*)$ base cases on `M ≃ᵢ M` (under standard Lean axioms).
- `PaperLib.IsometryEquiv.not_polishSpace_discreteZeroOne`, `PaperLib.IsometryEquiv.not_polishSpace_of_uncountable_discrete`, `PaperLib.IsometryEquiv.not_polishSpace_rat`: hypothesis-sharpness counterexamples (under standard Lean axioms) on `M ≃ᵢ M`.
- `PaperLib.TopologicalGroup.kwiatkowska_solecki_isometryEquiv_iff`, `PaperLib.IsometryEquiv.hasKwiatkowskaSoleckiProperty`, `hasKwiatkowskaSoleckiProperty_of_continuousMulEquiv_isometryEquiv`, `exists_locallyCompact_separable_isometryEquiv_of_hasKwiatkowskaSoleckiProperty`, `not_exists_locallyCompact_separable_isometryEquiv_multiplicative_lp_two` (in `PaperLib.TopologicalGroup`): `@[megatheorem_corollary]` forms of the Kwiatkowska–Solecki characterization and its corollaries on `M ≃ᵢ M`.

**Sources**: [Gao 2009](https://doi.org/10.1201/9781584887942), *Invariant Descriptive Set Theory*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Kwiatkowska & Solecki 2011](https://doi.org/10.1017/s0143385709001138), *Spatial models of Boolean actions and groups of isometries*; [Gao & Kechris 2003](https://doi.org/10.1090/memo/0766), *On the classification of Polish metric spaces up to isometry*


### The Kwiatkowska–Solecki Characterization of Polish Isometry Groups

`PaperLib.Topology.TopologicalGroup.PolishIsometryGroup.KwiatkowskaSolecki` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalGroup/PolishIsometryGroup/KwiatkowskaSolecki.lean) · 9 public theorems · 0 definitions · 242 lines

This module proves the Kwiatkowska–Solecki characterization theorem (`PaperLib.TopologicalGroup.kwiatkowska_solecki_isometryGroup_iff`, Theorem 1.2 of Kwiatkowska and Solecki, *Ergodic Theory Dynam. Systems* **31** (2011), no. 2, 405–421; necessity originally due to Gao and Kechris, *Mem. Amer. Math. Soc.* **161** (2003), no. 766, Theorem 5.4) unconditionally under standard Lean axioms, derives its principal consequences, and proves the accompanying Polishness transfer, positive two-element base-case realization, and non-Polish sharpness counterexample.

**Main results**

- `PaperLib.TopologicalGroup.kwiatkowska_solecki_isometryGroup_iff`: a Polish topological group `G : Type u` is topologically isomorphic to `PaperLib.Metric.PointwiseIsometryGroup M` for some locally compact separable metric space `M : Type v` if and only if $G$ satisfies `PaperLib.TopologicalGroup.HasKwiatkowskaSoleckiProperty` (stated across arbitrary universes `u, v`).
- `PaperLib.Metric.hasKwiatkowskaSoleckiProperty_pointwiseIsometryGroup`: for every locally compact separable metric space $M$, `PaperLib.Metric.PointwiseIsometryGroup M` satisfies Property $(*)$.
- `hasKwiatkowskaSoleckiProperty_of_continuousMulEquiv_pointwiseIsometryGroup` (in `PaperLib.TopologicalGroup`): any topological group $G$ topologically isomorphic (across arbitrary universes) to `PaperLib.Metric.PointwiseIsometryGroup M` for a locally compact separable metric space $M$ satisfies Property $(*)$.
- `exists_locallyCompact_separable_isometryGroup_of_hasKwiatkowskaSoleckiProperty` (in `PaperLib.TopologicalGroup`) realizes every Polish topological group `G : Type u` satisfying Property $(*)$ as `PaperLib.Metric.PointwiseIsometryGroup M` for some locally compact separable metric space `M : Type u`.
- `PaperLib.TopologicalGroup.exists_locallyCompact_separable_isometryGroup_in_universe`: every Polish topological group `G : Type u` satisfying Property $(*)$ is realized as `PaperLib.Metric.PointwiseIsometryGroup M` for some locally compact separable metric space `M : Type v` in any prescribed universe `v`.
- `not_exists_locallyCompact_separable_isometryGroup_multiplicative_lp_two` (in `PaperLib.TopologicalGroup`): the Polish group `Multiplicative (lp (fun _ : ℕ ↦ ℝ) 2)` ($(\ell^2(\mathbb{N}, \mathbb{R}), +)$) is not topologically isomorphic to `PaperLib.Metric.PointwiseIsometryGroup M` for any locally compact separable metric space $M$ in any universe.
- `PaperLib.TopologicalGroup.polishSpace_of_continuousMulEquiv_pointwiseIsometryGroup`: under standard Lean axioms, any group topologically isomorphic to `PaperLib.Metric.PointwiseIsometryGroup M` for a locally compact separable metric space $M$ is a Polish space.
- `exists_locallyCompact_separable_isometryGroup_multiplicative_zmod_two` (in `PaperLib.TopologicalGroup`): under standard Lean axioms, `Multiplicative (ZMod 2)` is nontrivial, satisfies Property $(*)$, and is realized as `PaperLib.Metric.PointwiseIsometryGroup M` for a locally compact separable metric space `M : Type v` in every universe `v`.
- `PaperLib.TopologicalGroup.not_exists_locallyCompact_separable_isometryGroup_discreteZeroOne`: under standard Lean axioms, `PaperLib.Metric.PointwiseIsometryGroup (PaperLib.Metric.DiscreteZeroOne (ℝ × Bool))` satisfies Property $(*)$ yet fails `PolishSpace` and is not topologically isomorphic to `PaperLib.Metric.PointwiseIsometryGroup M` for any locally compact separable metric space `M : Type v`.

**Sources**: [Gao 2009](https://doi.org/10.1201/9781584887942), *Invariant Descriptive Set Theory*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Kwiatkowska & Solecki 2011](https://doi.org/10.1017/s0143385709001138), *Spatial models of Boolean actions and groups of isometries*; [Gao & Kechris 2003](https://doi.org/10.1090/memo/0766), *On the classification of Polish metric spaces up to isometry*


### Local Compactness of Quotients in Projective Lie Towers

`PaperLib.Topology.TopologicalGroup.PolishIsometryGroup.LieTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalGroup/PolishIsometryGroup/LieTower.lean) · 1 public theorems · 9 definitions · 1,120 lines

This module proves an abstract local-compactness criterion for quotients arising from projective towers of finite-dimensional smooth real Lie groups: given a first-countable topological group `G`, an antitone sequence of open subgroups `O : ℕ → Subgroup G`, finite-dimensional smooth real Lie groups `L n`, and continuous homomorphisms `φ n : O n →* L n` that separate points on `⋂ n, O n` and satisfy sequential completeness along the tower, the quotient `O 0 ⧸ (φ 0).ker` is locally compact.

**Main declarations**

- `PaperLib.TopologicalGroup.locallyCompactSpace_quotient_ker_of_lieTower`: local compactness of `O 0 ⧸ (φ 0).ker` for a complete point-separating Lie tower.

**Sources**: [Gao & Kechris 2003](https://doi.org/10.1090/memo/0766), *On the classification of Polish metric spaces up to isometry*; [Montgomery & Zippin 1955](https://openalex.org/W2012588304), *Topological Transformation Groups*


### Necessity Direction of the Kwiatkowska–Solecki Characterization

`PaperLib.Topology.TopologicalGroup.PolishIsometryGroup.Necessity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalGroup/PolishIsometryGroup/Necessity.lean) · 1 public theorems · 3 definitions · 786 lines

This module proves unconditionally (under standard Lean axioms) the Gao–Kechris / Kwiatkowska–Solecki necessity theorem: for every locally compact separable metric space $M$, the Polish pointwise isometry group `PaperLib.Metric.PointwiseIsometryGroup M` satisfies Kwiatkowska–Solecki Property $(*)$ (`PaperLib.TopologicalGroup.HasKwiatkowskaSoleckiProperty`).

**Main declaration**

- `PaperLib.Metric.hasKwiatkowskaSoleckiProperty_pointwiseIsometryGroup_direct`: unconditional standard-Lean-axioms proof that `PaperLib.Metric.PointwiseIsometryGroup M` satisfies `PaperLib.TopologicalGroup.HasKwiatkowskaSoleckiProperty` for every locally compact separable metric space $M$.

**Sources**: [Gao & Kechris 2003](https://doi.org/10.1090/memo/0766), *On the classification of Polish metric spaces up to isometry*; [Kwiatkowska & Solecki 2011](https://doi.org/10.1017/s0143385709001138), *Spatial models of Boolean actions and groups of isometries*


### Sufficiency Direction of the Kwiatkowska–Solecki Characterization

`PaperLib.Topology.TopologicalGroup.PolishIsometryGroup.Sufficiency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalGroup/PolishIsometryGroup/Sufficiency.lean) · 1 public theorems · 18 definitions · 1,481 lines

This module proves the sufficiency direction (and arbitrary-universe transfer) of the Kwiatkowska–Solecki characterization of Polish isometry groups of locally compact separable metric spaces under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

**Main declarations**

- `PaperLib.TopologicalGroup.exists_locallyCompact_separable_isometryGroup_direct`

**Sources**: [Kwiatkowska & Solecki 2011](https://doi.org/10.1017/s0143385709001138), *Spatial models of Boolean actions and groups of isometries*


### Proto-Lie Groups, Pro-Lie Groups, and Closed Lie Quotient Kernels

`PaperLib.Topology.TopologicalGroup.ProLieGroup.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalGroup/ProLieGroup/Basic.lean) · 46 public theorems · 4 definitions · 919 lines

This module introduces closed normal Lie quotient kernels (`PaperLib.Subgroup.IsClosedLieKernel`), proto-Lie topological groups (`PaperLib.TopologicalGroup.IsProtoLieGroup`), and pro-Lie topological groups (`PaperLib.TopologicalGroup.IsProLieGroup`), following the Hofmann–Morris theory of pro-Lie groups:

1. **Closed Lie quotient kernels (`PaperLib.Subgroup.IsClosedLieKernel`)**: closed normal subgroups `N ≤ G` whose quotient `G ⧸ N` is a Hausdorff finite-dimensional smooth real Lie group. Unlike the locally compact case (`Subgroup.IsLieQuotientKernel`), $N$ itself need not be compact (for example in $\mathbb{R}^{\mathbb{N}}$). We establish permanence under continuous topological group equivalences, quotients of commutative Lie quotients, and finite intersections on commutative proto-Lie groups (`PaperLib.Subgroup.IsClosedLieKernel.inf_of_isMulCommutative`).
2. **Proto-Lie groups (`PaperLib.TopologicalGroup.IsProtoLieGroup`)**: Hausdorff topological groups admitting a filter basis of closed Lie quotient kernels converging to the identity. Under commutativity, existence of arbitrarily small closed Lie quotient kernels already guarantees intersection stability (`PaperLib.TopologicalGroup.isProtoLieGroup_iff_of_isMulCommutative`). Proto-Lie groups are closed under arbitrary Cartesian products (`PaperLib.TopologicalGroup.IsProtoLieGroup.pi`) and binary products (`PaperLib.TopologicalGroup.IsProtoLieGroup.prod`).
3. **Pro-Lie groups (`PaperLib.TopologicalGroup.IsProLieGroup`)**: Raïkov-complete proto-Lie groups, including all finite-dimensional real Lie groups, discrete groups, `Circle`, `Multiplicative (EuclideanSpace ℝ (Fin d))`, `Multiplicative ℝ`, commutative locally profinite groups (`CantorGroup`), and arbitrary Cartesian products (`PaperLib.TopologicalGroup.IsProLieGroup.pi`), together with negative separation witnesses (`Multiplicative (ZMod 2)` with the indiscrete topology, `Multiplicative ℚ`, and `ℕ → Circle` not being a finite-dimensional Lie group).

**Main definitions**

- `PaperLib.Subgroup.IsClosedLieKernel`: closed normal subgroup whose quotient is a finite-dimensional real Lie group.
- `PaperLib.TopologicalGroup.IsProtoLieGroup`: Hausdorff topological group with a filter basis of closed Lie quotient kernels converging to the identity.
- `PaperLib.TopologicalGroup.IsProLieGroup`: Raïkov-complete proto-Lie group.

**Main results**

- `PaperLib.Subgroup.IsClosedLieKernel.of_continuousMulEquiv`, `PaperLib.Subgroup.IsClosedLieKernel.quotient_of_isMulCommutative_of_le`, `PaperLib.Subgroup.IsClosedLieKernel.inf_of_isMulCommutative`, `PaperLib.Subgroup.IsClosedLieKernel.finsetInf_of_isMulCommutative`
- `PaperLib.TopologicalGroup.isProtoLieGroup_iff_of_isMulCommutative`, `PaperLib.TopologicalGroup.IsProtoLieGroup.iInf_isClosedLieKernel_eq_bot`, `PaperLib.TopologicalGroup.IsProtoLieGroup.pi`, `PaperLib.TopologicalGroup.IsProtoLieGroup.prod`
- `PaperLib.TopologicalGroup.IsProLieGroup.of_isFiniteDimRealLieGroup`, `PaperLib.TopologicalGroup.isProLieGroup_of_isLocallyProfinite_of_isMulCommutative`, `PaperLib.TopologicalGroup.IsProLieGroup.pi`, `PaperLib.TopologicalGroup.IsProLieGroup.prod`

**Literature-linked results**

- *theorem, exact match* — Closed normal Lie quotient kernels, proto-Lie topological groups, finite intersection stability in the commutative setting, and product closure. (28 declarations; Hofmann & Morris 2007; Hofmann & Morris 2003)
- *theorem, exact match* — Pro-Lie groups as Raïkov-complete proto-Lie groups, finite-dimensional Lie, locally profinite, and Cartesian-product instances, and non-pro-Lie counterexamples. (18 declarations; Hofmann & Morris 2007; Hofmann & Morris 2003)

**Sources**: [Hofmann & Morris 2007](https://doi.org/10.4171/032), *The Lie Theory of Connected Pro-Lie Groups*; [Arhangel'skii & Tkachenko 2008](https://doi.org/10.2991/978-94-91216-35-0), *Topological Groups and Related Structures*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Hofmann & Morris 2003](https://doi.org/10.1112/s0024611503014254), *Projective Limits of Finite-Dimensional Lie Groups*


### Commutative Lie Group Quotients, Finite Products, and Raïkov Completeness

`PaperLib.Topology.TopologicalGroup.ProLieGroup.LieQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalGroup/ProLieGroup/LieQuotient.lean) · 8 public theorems · 3 definitions · 508 lines

This module establishes the structural Lie-group and Raïkov-completeness building blocks needed for the general theory of pro-Lie groups (and especially abelian pro-Lie groups):

1. **Raïkov completeness**: every weakly locally compact topological group is Raïkov-complete (`PaperLib.TopologicalGroup.IsRaikovComplete.of_weaklyLocallyCompactSpace`), and every closed subgroup of a Raïkov-complete group is Raïkov-complete (`PaperLib.Subgroup.isRaikovComplete_of_isClosed`).
2. **Closed subgroups of finite-dimensional real vector spaces**: the largest real linear subspace contained in a closed additive subgroup `M ≤ E` (`PaperLib.AddSubgroup.realLineSubmodule M`), discreteness when `realLineSubmodule M = ⊥` (`PaperLib.AddSubgroup.discreteTopology_of_realLineSubmodule_eq_bot`), and the smooth finite-dimensional Lie group structure on `Multiplicative (E ⧸ M)` (`PaperLib.TopologicalGroup.isFiniteDimRealLieGroup_multiplicative_quotient_of_isClosed`).
3. **Commutative Lie quotients and finite products**: every Hausdorff quotient `G ⧸ K` of a commutative finite-dimensional smooth real Lie group by a closed subgroup is itself a finite-dimensional smooth real Lie group (`PaperLib.TopologicalGroup.IsFiniteDimRealLieGroup.quotient_of_isClosed`), and every finite product of finite-dimensional smooth real Lie groups is a finite-dimensional smooth real Lie group (`PaperLib.TopologicalGroup.IsFiniteDimRealLieGroup.pi`).

**Main definitions**

- `PaperLib.AddSubgroup.realLineSubmodule`: largest real linear subspace contained in an additive subgroup of a real normed space.

**Main results**

- `PaperLib.TopologicalGroup.IsRaikovComplete.of_weaklyLocallyCompactSpace`, `PaperLib.Subgroup.isRaikovComplete_of_isClosed`
- `PaperLib.AddSubgroup.discreteTopology_of_realLineSubmodule_eq_bot`, `PaperLib.TopologicalGroup.isFiniteDimRealLieGroup_multiplicative_quotient_of_isClosed`
- `PaperLib.TopologicalGroup.IsFiniteDimRealLieGroup.quotient_of_isClosed`
- `PaperLib.TopologicalGroup.IsFiniteDimRealLieGroup.pi`

**Literature-linked results**

- *theorem, exact match* — Raïkov completeness of weakly locally compact topological groups and inheritance of Raïkov completeness by closed subgroups. (2 declarations; Arhangel'skii & Tkachenko 2008; Bourbaki 1966)
- *theorem, exact match* — Maximal real linear subspace of a closed additive subgroup of ℝⁿ and smooth finite-dimensional Lie group structures on Hausdorff quotients and finite products of commutative Lie groups. (6 declarations; Hofmann & Morris 2007; Bourbaki 1966)

**Sources**: [Hofmann & Morris 2007](https://doi.org/10.4171/032), *The Lie Theory of Connected Pro-Lie Groups*; [Arhangel'skii & Tkachenko 2008](https://doi.org/10.2991/978-94-91216-35-0), *Topological Groups and Related Structures*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*


### Projective Limit Representation and Universal Lift for Pro-Lie Groups

`PaperLib.Topology.TopologicalGroup.ProLieGroup.ProjectiveLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalGroup/ProLieGroup/ProjectiveLimit.lean) · 14 public theorems · 5 definitions · 611 lines

This module develops the Raïkov-complete projective-limit representation and universal mapping property for pro-Lie groups, without assuming compact quotient kernels:

1. **Raïkov-complete projective-limit isomorphism** (`PaperLib.Subgroup.continuousMulEquivProjectiveLimitOfIsRaikovComplete`): for any Raïkov-complete topological group `G` and any antitone directed family `N : J → Subgroup G` of closed normal subgroups with trivial intersection and neighborhood concentration, the canonical map $g \mapsto (g N_j)_{j \in J}$ is a topological group isomorphism $G \simeqₜ* \varprojlim_{j \in J} G / N_j$.
2. **Projective-limit coordinates and universal cone lifts (`PaperLib.Subgroup.ProjectiveLimit.proj`, `PaperLib.Subgroup.ProjectiveLimit.lift`, `PaperLib.Subgroup.ProjectiveLimit.lift_unique`)**: continuous coordinate homomorphisms and unique universal lifts into `Subgroup.ProjectiveLimit N hanti`, together with `PaperLib.Subgroup.ProjectiveLimit.isProLieGroup` showing that any projective limit along quotients by finite-dimensional Lie kernels is a pro-Lie group.
3. **Canonical projective-limit representation of abelian pro-Lie groups**: using the closed Lie-kernel filter basis $\{N \le H \mid N.\mathrm{IsClosedLieKernel}\}$, we establish `PaperLib.TopologicalGroup.IsProLieGroup.continuousMulEquivProjectiveLimit` and the quotient-wise universal lift theorem `PaperLib.TopologicalGroup.IsProLieGroup.liftOfQuotients` for commutative pro-Lie groups.

**Main definitions**

- `PaperLib.Subgroup.continuousMulEquivProjectiveLimitOfIsRaikovComplete`: canonical topological group isomorphism $G \simeqₜ* \varprojlim_{j \in J} G / N_j$ for a Raïkov-complete group `G`.
- `PaperLib.Subgroup.ProjectiveLimit.proj`: continuous coordinate projection $\varprojlim_{j \in J} G / N_j \to G / N_j$.
- `PaperLib.Subgroup.ProjectiveLimit.lift`: universal cone lift $P \to \varprojlim_{j \in J} G / N_j$.
- `PaperLib.TopologicalGroup.closedLieKernelTower`: order-dual tower of all closed Lie quotient kernels of a topological group.
- `PaperLib.TopologicalGroup.IsProLieGroup.continuousMulEquivProjectiveLimit`: canonical projective-limit isomorphism $H \simeqₜ* \varprojlim_{N \in \mathcal{N}(H)} H / N$ for a commutative pro-Lie group `H`.

**Main results**

- `PaperLib.Subgroup.continuousMulEquivProjectiveLimitOfIsRaikovComplete_def`, `PaperLib.Subgroup.continuousMulEquivProjectiveLimitOfIsRaikovComplete_apply_coe`
- `PaperLib.Subgroup.ProjectiveLimit.proj_def`, `PaperLib.Subgroup.ProjectiveLimit.proj_apply`, `PaperLib.Subgroup.ProjectiveLimit.lift_def`, `PaperLib.Subgroup.ProjectiveLimit.lift_apply_coe`, `PaperLib.Subgroup.ProjectiveLimit.proj_lift`, `PaperLib.Subgroup.ProjectiveLimit.lift_unique`
- `PaperLib.Subgroup.ProjectiveLimit.isClosed_range_val`, `PaperLib.Subgroup.ProjectiveLimit.isProLieGroup`
- `PaperLib.TopologicalGroup.closedLieKernelTower_apply`, `PaperLib.TopologicalGroup.antitone_closedLieKernelTower`, `PaperLib.TopologicalGroup.instNormalClosedLieKernelTower`, `PaperLib.TopologicalGroup.IsProLieGroup.continuousMulEquivProjectiveLimit_apply_coe`, `PaperLib.TopologicalGroup.IsProLieGroup.liftOfQuotients`

**Literature-linked results**

- *theorem, exact match* — Projective-limit closure of pro-Lie groups and canonical projective-limit isomorphism and quotient-wise universal lift for commutative pro-Lie groups. (6 declarations; Hofmann & Morris 2007; Hofmann & Morris 2003)
- *theorem, exact match* — Projective-limit topological group isomorphism for Raïkov-complete groups along directed filter bases of closed normal subgroups without compactness hypotheses. (9 declarations; Hofmann & Morris 2007; Bourbaki 1966)

**Sources**: [Hofmann & Morris 2007](https://doi.org/10.4171/032), *The Lie Theory of Connected Pro-Lie Groups*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Hofmann & Morris 2003](https://doi.org/10.1112/s0024611503014254), *Projective Limits of Finite-Dimensional Lie Groups*


### Topological Groups and the Category of Abelian Pro-Lie Groups

`PaperLib.Topology.TopologicalGroup.ProLieGroup.TopGrpCat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalGroup/ProLieGroup/TopGrpCat.lean) · 64 public theorems · 33 definitions · 842 lines

This module constructs the concrete categories of topological groups (`PaperLib.TopGrpCat`) and abelian pro-Lie groups (`PaperLib.AbProLieGrpCat`), together with continuous product homomorphisms, coordinate embeddings, forgetful functors, isomorphisms, and arbitrary Cartesian products:

1. **Continuous product homomorphisms (`PaperLib.ContinuousMonoidHom.pi`, `PaperLib.ContinuousMonoidHom.mulSingle`)**: universal product lifts $P \to \prod_i G_i$ and coordinate embeddings $G_j \to \prod_i G_i$ (defined without `[DecidableEq]` assumptions), compatible with `ContinuousMonoidHom.proj`.
2. **Concrete category `PaperLib.TopGrpCat`**: realized cleanly without `Prop` fields on structures via the underlying object-and-topology category `PaperLib.TopPreGrpCat` and `ObjectProperty.FullSubcategory` for `IsTopologicalGroup`, equipped with `ConcreteCategory (· →ₜ* ·)`, isomorphisms from `ContinuousMulEquiv`, forgetful functors to `GrpCat` and `TopCat`, and morphism helpers for arbitrary full subcategories `P.FullSubcategory` (`P : ObjectProperty PaperLib.TopGrpCat`).
3. **Full subcategory `PaperLib.AbProLieGrpCat`**: abelian pro-Lie groups (`IsMulCommutative` and `PaperLib.TopologicalGroup.IsProLieGroup`), closed under arbitrary Cartesian products `PaperLib.AbProLieGrpCat.piObj`, categorical product cones `PaperLib.AbProLieGrpCat.piFan`, and natural coordinate embeddings `PaperLib.AbProLieGrpCat.piEmbedding`, verified on concrete inhabitants (`Circle`, `Multiplicative ℝ`, `TopologicalGroup.CantorGroup`, and `ℕ → Circle`).

**Main definitions**

- `PaperLib.ContinuousMonoidHom.pi`, `PaperLib.ContinuousMonoidHom.mulSingle`: universal product lifts and coordinate embeddings for continuous monoid homomorphisms.
- `PaperLib.TopPreGrpCat`, `PaperLib.TopPreGrpCat.isTopologicalGroupProp`, `PaperLib.TopGrpCat`, `PaperLib.TopGrpCat.of`, `PaperLib.TopGrpCat.toContinuousMonoidHom`, `PaperLib.TopGrpCat.homMk`, `PaperLib.TopGrpCat.ofHom`, `PaperLib.TopGrpCat.fullSubcategoryToHom`, `PaperLib.TopGrpCat.fullSubcategoryOfHom`: the concrete category of topological groups and full-subcategory morphism API.
- `PaperLib.ContinuousMulEquiv.toTopGrpCatIso`, `PaperLib.CategoryTheory.Iso.toContinuousMulEquiv`: equivalence between topological group isomorphisms and categorical isomorphisms in `PaperLib.TopGrpCat`.
- `PaperLib.TopGrpCat.isAbelianProLieProp`, `PaperLib.AbProLieGrpCat`, `PaperLib.AbProLieGrpCat.of`, `PaperLib.AbProLieGrpCat.piObj`, `PaperLib.AbProLieGrpCat.piProj`, `PaperLib.AbProLieGrpCat.piLift`, `PaperLib.AbProLieGrpCat.piEmbedding`, `PaperLib.AbProLieGrpCat.piFan`, `PaperLib.AbProLieGrpCat.piFanIsLimit`, `PaperLib.ContinuousMulEquiv.toAbProLieGrpCatIso`: the full subcategory of abelian pro-Lie groups and its categorical products.
- `PaperLib.AbProLieGrpCat.circle`, `PaperLib.AbProLieGrpCat.multiplicativeReal`, `PaperLib.AbProLieGrpCat.cantorGroup`, `PaperLib.AbProLieGrpCat.natCircle`: concrete inhabitants of `PaperLib.AbProLieGrpCat`.

**Main results**

- `PaperLib.ContinuousMonoidHom.proj_comp_pi`, `PaperLib.ContinuousMonoidHom.pi_unique`, `PaperLib.ContinuousMonoidHom.proj_comp_mulSingle_same`, `PaperLib.ContinuousMonoidHom.proj_comp_mulSingle_of_ne`: universal property of product homomorphisms and projection identities for coordinate embeddings.
- `PaperLib.TopGrpCat.hom_ext`, `PaperLib.TopGrpCat.instHasForget₂GrpCat`, `PaperLib.TopGrpCat.instHasForget₂TopCat`, `PaperLib.toContinuousMulEquiv_toTopGrpCatIso`, `PaperLib.toTopGrpCatIso_toContinuousMulEquiv`: extensionality, forgetful functors, and round-trip isomorphism identities in `PaperLib.TopGrpCat`.
- `PaperLib.AbProLieGrpCat.piLift_comp_piProj`, `PaperLib.AbProLieGrpCat.piLift_unique`, `PaperLib.AbProLieGrpCat.piEmbedding_comp_piProj_same`, `PaperLib.AbProLieGrpCat.piEmbedding_comp_piProj_of_ne`, `PaperLib.AbProLieGrpCat.instHasProduct`, `PaperLib.AbProLieGrpCat.natCircle_not_isFiniteDimRealLieGroup`: existence of arbitrary categorical products in `PaperLib.AbProLieGrpCat` and separation from finite-dimensional real Lie groups.

**Literature-linked results**

- *theorem, close match* — Full concrete subcategory AbProLieGrpCat of abelian pro-Lie groups, categorical product cones, coordinate embeddings, and canonical inhabitants. (36 declarations; Hofmann & Morris 2007; Hofmann & Morris 2003)
- *theorem, close match* — Continuous product homomorphisms, coordinate singletons, and the concrete category TopGrpCat of topological groups with forgetful functors. (45 declarations; Arhangel'skii & Tkachenko 2008; Bourbaki 1966)

**Sources**: [Hofmann & Morris 2007](https://doi.org/10.4171/032), *The Lie Theory of Connected Pro-Lie Groups*; [Arhangel'skii & Tkachenko 2008](https://doi.org/10.2991/978-94-91216-35-0), *Topological Groups and Related Structures*; [Hofmann & Morris 2003](https://doi.org/10.1112/s0024611503014254), *Projective Limits of Finite-Dimensional Lie Groups*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*


