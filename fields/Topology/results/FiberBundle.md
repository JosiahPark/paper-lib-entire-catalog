# Fiber Bundle

Area `PaperLib.Topology.FiberBundle` of DeepMind's PaperLib: 20 modules, 1,098 public theorems, 283 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AssociatedLinear` | 43 | Adjoint Bundles and Linear Section Equivalences for Associated Vector Bundles |
| `AssociatedSection` | 73 | Global Sections of Associated Bundles and Frame-Equivariant Maps |
| `DoubleBundleBridge` | 67 | Continuum, Compact-Open, and Associated-Bundle Pullback Interoperability for Topological Doubles |
| `GroupCocycle/Basic` | 43 | Topological Nonabelian First Čech Cohomology and Functoriality |
| `GroupCocycle/Classification` | 14 | Cocycle Classification and Cover Reconstruction of Principal Bundles |
| `GroupCocycle/Mobius` | 28 | The Möbius `ℤˣ`-Cocycle and Bundle Witnesses on the Circle |
| `HomotopyPullback` | 75 | Homotopy Invariance of Pullback Bundles and Feldbau's Theorem |
| `IntervalTrivial` | 60 | Triviality of Fiber Bundles over Real Intervals and Radial Ball Homeomorphisms |
| `PrincipalCocyclePullback` | 60 | Topological Principal Bundles, Čech Transition Cocycles, Pullback, and Associated Bundles |
| `PrincipalEquiv/Basic` | 59 | Principal Bundle Morphisms, Automatic Invertibility, and Triviality Criteria |
| `PrincipalEquiv/GaugeGroup` | 43 | The Gauge Group of a Principal Bundle and Conjugation-Equivariant Maps |
| `RankOneLocalSystem/Basic` | 138 | Rank-One Transition Cocycles and Locally Constant Sections |
| `RankOneLocalSystem/Iso` | 69 | Rank-One Transition Cocycle and Local System Isomorphisms |
| `RankOneLocalSystem/Positive` | 92 | Positive Real Rank-One Local Systems and Complex Norm Reduction |
| `RankOneLocalSystem/Pushout` | 56 | Norm-Power Push-Outs and Section Conjugation Equivalences |
| `RankOneLocalSystem/Torsor` | 61 | Torsor Sections of Rank-One Transition Cocycles |
| `StructureGroup` | 56 | Extension of Structure Group and Balanced Associativity for Principal and Associated Bundles |
| `StructureReduction` | 44 | Reduction of Structure Group, Coset Orbit Spaces, and Section Criteria |
| `TwistorSectionObstruction` | 12 | Twistor Section Obstruction and Closed Complex Projective Embedding |
| `TwistorTrivialization` | 5 | Local Trivializations and Serre Fibration Property of the Twistor Projection |

### Adjoint Bundles and Linear Section Equivalences for Associated Vector Bundles

`PaperLib.Topology.FiberBundle.AssociatedLinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FiberBundle/AssociatedLinear.lean) · 43 public theorems · 13 definitions · 979 lines

Continuing `PaperLib.Topology.FiberBundle.AssociatedSection`, this module develops the algebraic and linear structures on global sections of associated bundles:

1. The adjoint bundle $\mathrm{Ad}(P) = P \times_{\mathrm{Ad}} G$ associated with the left conjugation action of a topological group $G$ on itself, together with the canonical group isomorphisms identifying its continuous global sections with conjugation-equivariant maps and with the gauge group $\mathcal{G}(P)$.
2. The $\mathbb{K}$-vector space and $C(B, \mathbb{K})$-module structures on continuous global sections `Bundle.ContSection 𝕜 F (AssociatedBundle G P F)` of an associated normed vector bundle (in arbitrary dimension), and their $\mathbb{K}$-linear and $C(B, \mathbb{K})$-linear isomorphisms with `frameEquivariantSubmodule 𝕜 G P F`, accompanied by nontrivial positive and negative witnesses over $B = \mathbb{R}$, $G = \mathbb{Z}^\times$, $F = \mathbb{R}$.

**Main declarations**

- `Bundle.AssociatedBundle.AdjointFiber`, `Bundle.AssociatedBundle.AdjointBundle`, `Bundle.AssociatedBundle.adjointContSectionEquiv`, `Bundle.AssociatedBundle.adjointContSectionMulEquiv`, `Bundle.AssociatedBundle.adjointContSectionMulEquivGaugeGroup`
- `Bundle.AssociatedBundle.frameEquivariantSubmodule`, `Bundle.AssociatedBundle.contSectionLinearEquiv`, `Bundle.AssociatedBundle.contSectionContinuousMapLinearEquiv`
- `Bundle.AssociatedBundle.realUnitsEquivariantWitness`, `Bundle.AssociatedBundle.realUnitsConstOneMap`

**Literature-linked results**

- *theorem, close match* — Adjoint bundle Ad(P) = P ×_Ad G of a topological principal G-bundle, group isomorphism of its continuous global sections with the gauge group G(P), and K-linear and C(B, K)-module section equivalences for associated vector bundles. (43 declarations; Husemöller 1994; Kobayashi & Nomizu 1996)

**Sources**: [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*; [Kobayashi & Nomizu 1996](https://openalex.org/W1481420904), *Foundations of Differential Geometry, Vol. I*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Global Sections of Associated Bundles and Frame-Equivariant Maps

`PaperLib.Topology.FiberBundle.AssociatedSection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FiberBundle/AssociatedSection.lean) · 73 public theorems · 14 definitions · 1,200 lines

Given a principal $G$-bundle $P \to B$ and a continuous left $G$-space $F$, global sections of the associated fiber bundle $P \times_G F \to B$ correspond bijectively to frame-equivariant maps $\varphi : P \to F$ satisfying $\varphi(p \cdot g) = g^{-1} \cdot \varphi(p)$, restricting when inversion in $G$ is continuous to a bijection between continuous global sections and continuous frame-equivariant maps. This module establishes the set-theoretic and topological correspondences, naturality under equivariant fiber maps and pullbacks, and trivial-bundle and fiberwise-product identifications. Adjoint bundles, linear section modules, and separation witnesses are developed in `PaperLib.Topology.FiberBundle.AssociatedLinear`.

**Main declarations**

- `Bundle.AssociatedBundle.IsFrameEquivariant`, `Bundle.AssociatedBundle.toEquivariant`, `Bundle.AssociatedBundle.ofEquivariant`, `Bundle.AssociatedBundle.sectionEquivFrameEquivariant`, `Bundle.AssociatedBundle.contSectionEquivFrameEquivariant`
- `Bundle.AssociatedBundle.mapContSection`, `Bundle.AssociatedBundle.pullbackContSection`, `Bundle.AssociatedBundle.trivialPrincipalHomeomorph`, `Bundle.AssociatedBundle.trivialContSectionEquiv`, `Bundle.AssociatedBundle.trivialFrameEquivariantEquiv`, `Bundle.AssociatedBundle.prodEquiv`, `Bundle.AssociatedBundle.prodHomeomorph`, `Bundle.AssociatedBundle.prodContSectionEquiv`, `Bundle.AssociatedBundle.frameEquivariantProdEquiv`

**Literature-linked results**

- *theorem, exact match* — Bijection between (continuous) global sections of an associated fiber bundle P ×_G F → B and (continuous) frame-equivariant maps P → F, naturality under equivariant fiber maps and pullbacks, and trivial/product bundle identifications. (73 declarations; Husemöller 1994; Kobayashi & Nomizu 1996; Steenrod 1951)

**Sources**: [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*; [Kobayashi & Nomizu 1996](https://openalex.org/W1481420904), *Foundations of Differential Geometry, Vol. I*; [Steenrod 1951](https://doi.org/10.1515/9781400883875), *The Topology of Fibre Bundles*


### Continuum, Compact-Open, and Associated-Bundle Pullback Interoperability for Topological Doubles

`PaperLib.Topology.FiberBundle.DoubleBundleBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FiberBundle/DoubleBundleBridge.lean) · 67 public theorems · 14 definitions · 1,382 lines

This module relates topological doubles (`TauCeti.DoubleAlong`), continuum preservation and directed intersections (`TauCeti.isConnected_iInter_of_directed`), compact-open topologies on homeomorphism spaces (`PaperLib.Topology.Homeomorph.CompactOpen`), and associated-bundle pullbacks (`TauCeti.AssociatedBundle.pullbackHomeomorph`).

**Main declarations**

- **Continuum and directed intersections**: `doubleAlong_compactConnected_univ`, `doubleAlong_compactConnected_continuum`, `doubleAlong_union_pair_compactConnected`, and `doubleAlong_iInter_compactConnected_of_directed`.
- **Compact-open and Arens coincidence**: `doubleAlong_swap_symm`, `doubleAlong_mapHomeomorph_trans`, `doubleAlong_bilateralCompactOpen_eq_forwardCompactOpen`, and `doubleAlong_isTopologicalGroup_forwardCompactOpen`.
- **Associated-bundle pullbacks and naturality**: `associatedBundle_pullbackHomeomorph_toContMap`, `pullbackFiberwiseHomeomorph`, `pullbackProdCommHomeomorph`, `pullbackAssociatedMapHomeomorph`, `pullbackHomeomorph_natural_homeomorph`, `pullbackHomeomorph_natural_prodHomeomorph`, and `pullbackHomeomorph_natural_assocHomeomorph`.
- **Trivial bundles, swap lift, and interval boundary**: `associatedBundleTrivialHomeomorph`, `pullbackTrivialAssociatedHomeomorph`, `doubleAlongFoldTrivialPullbackHomeomorph`, `doubleAlongFoldPullbackSwapLift`, `doubleAlongAssociatedBundleSwapLift`, `intervalBoundary`, and `intervalMidpoint`.

**Literature-linked results**

- *theorem, close match* — Pullback homeomorphisms for associated fiber bundles and canonical sheet-swap involutive bundle lifts over topological doubles. (7 declarations; Spanier 1981; Hatcher 2001)
- *theorem, close match* — Continuum and directed-intersection preservation on topological doubles and involutive fixed-locus properties of the associated-bundle swap lift. (5 declarations; Spanier 1981; Engelking 1989)

**Sources**: [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*; [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic Topology*; Engelking 1989, *General Topology*


### Topological Nonabelian First Čech Cohomology and Functoriality

`PaperLib.Topology.FiberBundle.GroupCocycle.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FiberBundle/GroupCocycle/Basic.lean) · 43 public theorems · 10 definitions · 398 lines

Continuous group-valued `1`-cocycles (`TauCeti.IsContinuousGroupCocycle`), continuous `0`-cochain cohomology (`TauCeti.IsContinuousCohomologous`), and the pointed topological nonabelian first Čech cohomology set `TauCeti.TopologicalCechH1 G U` for arbitrary indexed families `U : ι → Set B` and topological groups `G`. We establish cocycle algebra, the bridge to `TauCeti.fiberBundleCoreOfGroupCocycle`, contravariant index-independent refinement maps, base-map pullbacks, and covariant coefficient homomorphisms.

**Main declarations**

- `TauCeti.IsContinuousGroupCocycle`, `TauCeti.IsContinuousCohomologous`, `TauCeti.continuousCohomologousSetoid`, `TauCeti.TopologicalCechH1`: continuous `G`-cocycles, `0`-cochain cohomology, and pointed topological first Čech cohomology with `mk`, `ind`, `lift`, `one`, `refine`, `refine_eq_refine`, `pullback`, and `map`.

**Literature-linked results**

- *theorem, exact match* — Continuous nonabelian group-valued Čech 1-cocycles, 0-cochain cohomology relation, the pointed nonabelian Čech set H¹(U, G), bundle-core construction, cover refinement, base pullback, and coefficient functoriality. (43 declarations; Steenrod 1951; Husemöller 1994)

**Sources**: [Steenrod 1951](https://doi.org/10.1515/9781400883875), *The Topology of Fibre Bundles*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


### Cocycle Classification and Cover Reconstruction of Principal Bundles

`PaperLib.Topology.FiberBundle.GroupCocycle.Classification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FiberBundle/GroupCocycle/Classification.lean) · 14 public theorems · 3 definitions · 612 lines

Building on `PaperLib.Topology.FiberBundle.GroupCocycle.Basic` and `PaperLib.Topology.FiberBundle.PrincipalEquiv.Basic`, this module establishes the complete classification of topological principal `G`-bundles trivialized over an open cover `U : ι → Set B` by `TauCeti.TopologicalCechH1 G U`: glued-bundle isomorphism and global-section criteria, transition cocycles of arbitrary atlas trivializations, explicit bundle reconstruction from transition cocycles, and the cover-classification bijection without pre-fixing `indexAt`.

**Main declarations**

- `TauCeti.IsContinuousCohomologous.principalEquiv`, `TauCeti.IsContinuousCohomologous.of_equivariant`, `TauCeti.TopologicalCechH1.mk_eq_mk_iff_exists_equivariant`, `TauCeti.TopologicalCechH1.mk_eq_mk_iff_nonempty_principalEquiv`, `TauCeti.TopologicalCechH1.mk_eq_one_iff_exists_continuous_section`, `TauCeti.TopologicalCechH1.mk_eq_one_iff_nonempty_equiv_trivial`, `TauCeti.TopologicalCechH1.mk_eq_one_iff_isHomeomorphicTrivialFiberBundle`: classification and global-section criteria for glued principal `G`-bundles.
- `TauCeti.isContinuousGroupCocycle_coordChange`, `TauCeti.isContinuousGroupCocycle_coordChange_of_baseSet_eq`, `TauCeti.principalEquivOfGroupCocycleCoordChange`, `TauCeti.principalEquivOfGroupCocycleCoordChangeOfBaseSetEq`, `TauCeti.TopologicalCechH1.nonempty_principalEquiv_iff_mk_coordChange_eq`: transition cocycles, reconstruction, and cover classification of arbitrary principal `G`-bundles.

**Literature-linked results**

- *theorem, exact match* — Complete classification of topological principal G-bundles trivialized over an open cover U by nonabelian Čech cohomology H¹(U, G), transition-cocycle bundle reconstruction, and section/triviality criteria. (14 declarations; Steenrod 1951; Husemöller 1994)

**Sources**: [Steenrod 1951](https://doi.org/10.1515/9781400883875), *The Topology of Fibre Bundles*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*


### The Möbius `ℤˣ`-Cocycle and Bundle Witnesses on the Circle

`PaperLib.Topology.FiberBundle.GroupCocycle.Mobius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FiberBundle/GroupCocycle/Mobius.lean) · 28 public theorems · 9 definitions · 342 lines

Building on `PaperLib.Topology.FiberBundle.GroupCocycle.Classification`, this module constructs the two-arc open cover `TauCeti.twoArcCircleCover` of `AddCircle (1 : ℝ)` (`ℝ / ℤ`) and the Möbius `ℤˣ`-valued transition cocycle `TauCeti.mobiusCircleCocycle`, proves non-triviality of its Čech cohomology class `mobiusCircleClass ≠ 1` in `TopologicalCechH1 ℤˣ twoArcCircleCover`, constructs the glued Möbius principal `ℤˣ`-bundle `TauCeti.MobiusCircleBundle`, proves that it admits no continuous global section, and gives a negative sharpness witness (`TauCeti.constNegOneCircleFamily`) violating the cocycle identity.

**Main declarations**

- `TauCeti.twoArcCircleCover`, `TauCeti.twoArcOverlapPos`, `TauCeti.twoArcOverlapNeg`, `TauCeti.isOpen_twoArcCircleCover`, `TauCeti.isConnected_twoArcCircleCover`, `TauCeti.twoArcCircleIndexAt`, `TauCeti.iUnion_twoArcCircleCover`, `TauCeti.disjoint_twoArcOverlapPos_twoArcOverlapNeg`, `TauCeti.twoArcCircleCover_inter_eq_union`: the two-arc open cover of `AddCircle (1 : ℝ)` and its two-component overlap decomposition.
- `TauCeti.mobiusCircleCocycle`, `TauCeti.isContinuousGroupCocycle_mobiusCircleCocycle`, `TauCeti.mobiusCircleClass`, `TauCeti.mobiusCircleClass_ne_one`, `TauCeti.instNontrivialTopologicalCechH1TwoArcCircle`, `TauCeti.mobiusCircleBundleCore`, `TauCeti.MobiusCircleBundle`, `TauCeti.not_exists_continuous_section_mobiusCircleBundle`: non-triviality of the Möbius `ℤˣ`-cocycle and non-existence of a continuous global section.
- `TauCeti.constNegOneCircleFamily`, `TauCeti.not_isContinuousGroupCocycle_constNegOneCircleFamily`: negative cocycle witness.

**Literature-linked results**

- *theorem, close match* — Two-arc open cover of S¹ = ℝ/ℤ, the Möbius ℤˣ-valued transition 1-cocycle, nontriviality of its Čech class in H¹(U, ℤˣ), and nonexistence of continuous global sections on the glued Möbius principal ℤˣ-bundle. (28 declarations; Steenrod 1951; Husemöller 1994)

**Sources**: [Steenrod 1951](https://doi.org/10.1515/9781400883875), *The Topology of Fibre Bundles*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Homotopy Invariance of Pullback Bundles and Feldbau's Theorem

`PaperLib.Topology.FiberBundle.HomotopyPullback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FiberBundle/HomotopyPullback.lean) · 75 public theorems · 28 definitions · 1,131 lines

Pulling back a Hurewicz fibration `p : E → B` along homotopic maps `f₀, f₁ : C(X, B)` produces a canonical fiber homotopy equivalence over `X` between the topological fiber products `FibrationPullback p f₀` and `FibrationPullback p f₁`, requiring neither manifold smoothness, separation axioms, nor structure-group hypotheses. For any topological fiber bundle `E → B` with model fiber `F`, `TotalSpace F ((⇑f) *ᵖ E)` is canonically homeomorphic over `X` to `FibrationPullback (FiberBundle.projContinuousMap F E) f`; combining this with Dold's Hurewicz fibration theorem yields fiber homotopy invariance of numerable and normal-paracompact pullback bundles, Feldbau's trivialization theorem over contractible bases, global triviality criteria, and sharp geometric witnesses over `ℝ` and `AddCircle (1 : ℝ)`.

**Main declarations**

- `FibrationPullback`, `FibrationPullback.proj`, `FibrationPullback.lift`, `FibrationPullback.congrMap`, `FibrationPullback.idHomeomorph`, `FibrationPullback.constHomeomorph`: topological pullback `{z : X × E // f z.1 = p z.2}` and canonical base-change homeomorphisms.
- `FibrationPullback.sliceFiberHomotopyEquiv`, `FibrationPullback.fiberHomotopyEquivOfHomotopy`, `ContinuousMap.Homotopic.nonempty_fibrationPullback_fiberHomotopyEquiv`: interval-contraction homotopy lifts and canonical fiber homotopy equivalence `f₀^* E ≃_X f₁^* E`.
- `FiberBundle.projContinuousMap`, `FiberBundle.fiberHomeomorphPreimage`, `Bundle.Pullback.fiberHomeomorphPreimage`, `Bundle.Pullback.homeomorphFibrationPullback`, `FiberBundle.pullbackFiberHomotopyEquivOfPartitionOfUnity`, `FiberBundle.pullbackFiberHomotopyEquivOfPartitionOfUnityAt`, `FiberBundle.pullbackFiberHomotopyEquivOfHomotopy`, `FiberBundle.pullbackFiberHomotopyEquivAt`, `FiberBundle.pullbackTotalSpaceHomotopyEquiv`: homeomorphism between bundle and Hurewicz pullbacks and bundle pullback homotopy invariance.
- `FibrationPullback.feldbauFiberHomotopyEquiv`, `FiberBundle.feldbauFiberHomotopyEquivOfPartitionOfUnity`, `FiberBundle.feldbauFiberHomotopyEquiv`, `FiberBundle.realFiberHomotopyEquiv`: Feldbau's contractible-base fiber homotopy trivialization.
- `FiberBundle.isHomeomorphicTrivialFiberBundle_iff_exists_global_trivialization`: global trivialization characterization of `IsHomeomorphicTrivialFiberBundle F proj`.
- `FiberBundle.instConnectedSpaceMobiusCircleBundle`, `FiberBundle.MobiusLineBundle`, `FiberBundle.not_isHomeomorphicTrivialFiberBundle_mobiusCircleBundle`, `FiberBundle.mobiusLineZeroSection`, `FiberBundle.not_exists_nowhere_vanishing_contSection_mobiusLineBundle`: connectedness and non-triviality of `TauCeti.MobiusCircleBundle` and its associated real line bundle over `AddCircle (1 : ℝ)`.

**Literature-linked results**

- *theorem, exact match* — Feldbau's theorem establishing canonical fiber homotopy triviality of Hurewicz fibrations and locally trivial fiber bundles over contractible bases (and ℝ). (9 declarations; Feldbau 1939; Dold 1963)
- *theorem, exact match* — Topological fibration pullbacks, fiber homotopy invariance of pullbacks along homotopic base maps without smoothness or structure-group hypotheses, Dold partition-of-unity bundle upgrades, and Möbius bundle witnesses. (66 declarations; Dold 1963; Husemöller 1994)

**Sources**: [Feldbau 1939](https://zbmath.org/?q=an%3A0021.16304), *Sur la classification des espaces fibrés*; [Dold 1963](https://doi.org/10.2307/1970341), *Partitions of Unity in the Theory of Fibrations*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Steenrod 1951](https://doi.org/10.1515/9781400883875), *The Topology of Fibre Bundles*


### Triviality of Fiber Bundles over Real Intervals and Radial Ball Homeomorphisms

`PaperLib.Topology.FiberBundle.IntervalTrivial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FiberBundle/IntervalTrivial.lean) · 60 public theorems · 13 definitions · 986 lines

Map-based trivial and locally trivial topological fiber bundles (`Topology.IsTrivialFiberBundle`, `Topology.IsLocallyTrivialFiberBundle`), gluing across locally finite closed covers and single-point seams, global triviality over compact, open, half-open, and unbounded real intervals, and radial homeomorphism criteria recognizing Euclidean balls, Euclidean spaces, and closed balls.

**Main declarations**

- `Topology.IsTrivialFiberBundle`, `Topology.IsLocallyTrivialFiberBundle`, `Topology.isOpenMap_restrictPreimage`, `Topology.IsTrivialFiberBundle.restrict`, `Topology.IsLocallyTrivialFiberBundle.restrict`, `Topology.IsTrivialFiberBundle.congr`, `Topology.IsLocallyTrivialFiberBundle.congr`, `FiberBundle.isLocallyTrivialFiberBundle_proj`.
- `Topology.isTrivialFiberBundle_of_locallyFinite_closed_cover`, `Topology.isTrivialFiberBundle_of_closed_union_inter_singleton`, `Topology.isTrivialFiberBundle_Icc_pasting`, `Topology.isTrivialFiberBundle_Icc`, `Topology.isTrivialFiberBundle_Iic`, `Topology.isTrivialFiberBundle_Ici`, `Topology.isTrivialFiberBundle_real`, `Topology.isTrivialFiberBundle_Ioo`, `Topology.isTrivialFiberBundle_Ioi`, `Topology.isTrivialFiberBundle_Iio`, `Topology.isTrivialFiberBundle_Ioc`, `Topology.isTrivialFiberBundle_Ico`.
- `Topology.normedBallHomeomorphUniv`, `Topology.homeomorph_euclidean_ball_univ`, `Topology.homeomorph_ball_euclidean_of_punctured`, `Topology.homeomorph_euclidean_of_punctured`, `Topology.homeomorph_closedBall_of_compl_point`.
- `Topology.normPuncturedProj`, `Topology.isTrivialFiberBundle_normPuncturedProj`, `Topology.absIciProj`, `Topology.not_isLocallyTrivialFiberBundle_absIciProj`.

**Literature-linked results**

- *theorem, close match* — Radial homeomorphisms between open Euclidean balls and ℝⁿ, punctured-space and punctured-closed-ball homeomorphisms, and punctured radial sphere-bundle triviality vs. folded half-line failure. (13 declarations; Lee 2012)
- *theorem, exact match* — Map-based trivial and locally trivial topological fiber bundles, gluing of trivializations across locally finite closed covers and single-point seams, and global triviality of fiber bundles over compact, open, half-open, and unbounded real intervals. (47 declarations; Steenrod 1951; Husemöller 1994)

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Steenrod 1951](https://doi.org/10.1515/9781400883875), *The Topology of Fibre Bundles*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*; Munkres 2000, *Topology*


### Topological Principal Bundles, Čech Transition Cocycles, Pullback, and Associated Bundles

`PaperLib.Topology.FiberBundle.PrincipalCocyclePullback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FiberBundle/PrincipalCocyclePullback.lean) · 60 public theorems · 34 definitions · 1,142 lines

This module provides a unified, universe-polymorphic foundation for topological principal `G`-bundles, Čech transition `1`-cocycles and coboundary equivalence, Steenrod gluing constructions, global-section triviality criteria, functorial pullback along continuous base maps, and balanced-product associated fiber bundles `P ×_G F`, built on top of `Mathlib`, `TauCeti`, and `PaperLib` fiber-bundle carriers.

**Main definitions**

- `PaperLib.AlgebraicTopology.FiberBundle.TransitionCocycle`: Čech transition `1`-cocycles `g : ι → ι → B → G` on a cover `U : ι → Set B`, with identity (`id`), continuous base pullback (`pullback`), group-homomorphism pushforward (`map`), cover refinement (`refine`), coboundary equivalence (`IsCohomologous`), and Čech cohomology class (`toCechClass`).
- `PaperLib.AlgebraicTopology.FiberBundle.PrincipalGBundle`: bundled interface for topological principal `G`-bundles (over `TauCeti.PrincipalBundle`), Steenrod gluing (`TransitionCocycle.gluedCore`, `TransitionCocycle.gluedBundle`, `PrincipalGBundle.ofCocycle`), coboundary bundle isomorphisms (`TransitionCocycle.coboundaryHomeomorph`, `TransitionCocycle.coboundaryEquiv`), and extraction from atlas trivializations (`TransitionCocycle.ofTrivializations`, `TransitionCocycle.ofTrivializationsOfBaseSetEq`).
- `PaperLib.AlgebraicTopology.FiberBundle.pullbackIdHomeomorph`, `PaperLib.AlgebraicTopology.FiberBundle.pullbackCompHomeomorph`, `PaperLib.AlgebraicTopology.FiberBundle.pullbackFiberHomeomorph`, `PaperLib.AlgebraicTopology.FiberBundle.principalBundlePullbackIdEquiv`, `PaperLib.AlgebraicTopology.FiberBundle.principalBundlePullbackCompEquiv`: canonical pullback homeomorphisms and principal-bundle equivalences.
- `PaperLib.AlgebraicTopology.FiberBundle.associatedFiberBundleEquivAt`, `PaperLib.AlgebraicTopology.FiberBundle.associatedFiberBundlePullbackStep`, `PaperLib.AlgebraicTopology.FiberBundle.associatedFiberBundlePullbackCompHomeomorph`, `PaperLib.AlgebraicTopology.FiberBundle.associatedFiberBundlePullbackFiberHomeomorph`: comparison and covariance homeomorphisms for associated-bundle pullbacks.
- `PaperLib.AlgebraicTopology.FiberBundle.mobiusTransitionCocycle`, `PaperLib.AlgebraicTopology.FiberBundle.mobiusPrincipalGBundle`, `PaperLib.AlgebraicTopology.FiberBundle.coboundarySignCocycle`: concrete circle cocycle and principal-bundle constructions on `AddCircle (1 : ℝ)` and `ℤˣ`.

**Main results**

- `PaperLib.AlgebraicTopology.FiberBundle.TransitionCocycle.apply_self`, `PaperLib.AlgebraicTopology.FiberBundle.TransitionCocycle.apply_symm`, `PaperLib.AlgebraicTopology.FiberBundle.TransitionCocycle.eq_mul_inv`, `PaperLib.AlgebraicTopology.FiberBundle.TransitionCocycle.isCohomologous_refine`, `PaperLib.AlgebraicTopology.FiberBundle.TransitionCocycle.mk_eq_one_iff`: cocycle algebra, refinement coherence, and coboundary triviality characterization.
- `PaperLib.AlgebraicTopology.FiberBundle.TransitionCocycle.gluedBundle_equiv_iff_isCohomologous`, `PaperLib.AlgebraicTopology.FiberBundle.TransitionCocycle.ofTrivializationsGluedEquiv`: Steenrod classification of glued bundles up to coboundary and reconstruction from atlas charts.
- `PaperLib.AlgebraicTopology.FiberBundle.principalBundle_trivial_iff_globalSection`, `PaperLib.AlgebraicTopology.FiberBundle.PrincipalGBundle.trivial_iff_globalSection`, `PaperLib.AlgebraicTopology.FiberBundle.principalBundle_pullback_trivial_of_trivial`, `PaperLib.AlgebraicTopology.FiberBundle.principalBundle_pullback_const_trivial`, and `TransitionCocycle.gluedBundle_trivial_iff_isCohomologous_id`: global-section triviality criteria and pullback triviality theorems.
- `PaperLib.AlgebraicTopology.FiberBundle.associatedFiberBundle_pullback_functorial`, `PaperLib.AlgebraicTopology.FiberBundle.associatedFiberBundle_pullback_id_mk`, `PaperLib.AlgebraicTopology.FiberBundle.associatedFiberBundle_pullback_map_comm`, `PaperLib.AlgebraicTopology.FiberBundle.associatedFiberBundle_pullback_homeomorph_comm`: composition and identity functoriality and fiber covariance for associated-bundle pullbacks.
- `PaperLib.AlgebraicTopology.FiberBundle.not_isCohomologous_mobius_id`, `PaperLib.AlgebraicTopology.FiberBundle.not_exists_transitionCocycle_constNegOne`, `PaperLib.AlgebraicTopology.FiberBundle.coboundarySignCocycle_ne_id_and_isCohomologous`, `PaperLib.AlgebraicTopology.FiberBundle.mobiusPrincipalGBundle_not_trivial`, `PaperLib.AlgebraicTopology.FiberBundle.mobiusPrincipalGBundle_pullback_const_trivial`: non-triviality, negative sharpness, and constant-pullback trivialization witnesses.

**Literature-linked results**

- *theorem, exact match* — Steenrod clutching classification up to cocycle coboundary, pullback functoriality of principal and associated fiber bundles, global-section triviality criterion, and non-triviality of the Möbius principal bundle. (61 declarations; Steenrod 1951; Husemöller 1994)

**Sources**: [Steenrod 1951](https://doi.org/10.1515/9781400883875), *The Topology of Fibre Bundles*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*


### Principal Bundle Morphisms, Automatic Invertibility, and Triviality Criteria

`PaperLib.Topology.FiberBundle.PrincipalEquiv.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FiberBundle/PrincipalEquiv/Basic.lean) · 59 public theorems · 9 definitions · 804 lines

Every morphism of topological principal `G`-bundles over a common base `B`—requiring neither manifold smoothness, Lie-group structure, nor separation hypotheses on `B` or `G`—is unconditionally bijective on fibers and, when `G` is a topological group, automatically has a continuous inverse on total spaces. Building on `TauCeti.PrincipalBundle` and `TauCeti.PrincipalBundle.GlobalTrivialization`, this module establishes unconditional fiberwise bijectivity, automatic inverse continuity, bundled principal-bundle isomorphisms `Equiv G P Q` with pullbacks, the identification with `GlobalTrivialization G P`, and the four-way equivalence characterizing global triviality of principal bundles.

**Main declarations**

- `TauCeti.PrincipalBundle.division_map_eq`, `TauCeti.PrincipalBundle.injective_of_equivariant`, `TauCeti.PrincipalBundle.surjective_of_equivariant`, `TauCeti.PrincipalBundle.bijective_of_equivariant`, `TauCeti.PrincipalBundle.equivOfEquivariant`: unconditional division preservation, fiberwise bijectivity, and explicit choice-free fiberwise equivalence `P b ≃ Q b` of any right `G`-equivariant fiber family `ϕ : ∀ b, P b → Q b`, together with the universal inverse formula `(equivOfEquivariant G ϕ hϕ b).symm q = op (division G (ϕ b p) q) • p` for every reference point `p : P b`.
- `TauCeti.PrincipalBundle.continuous_symm_of_equivariant`, `TauCeti.PrincipalBundle.continuous_symm_of_equivAt`: automatic continuity on total spaces of the fiberwise inverse of any continuous right `G`-equivariant map of principal `G`-bundles when `G` is a topological group.
- `TauCeti.PrincipalBundle.Equiv`: bundled right `G`-equivariant homeomorphisms of principal bundles over `B`, equipped with `equivAt`, `toHomeomorph`, `refl`, `symm`, `trans`, `ofEquivariant`, `pullback`, and `globalTrivializationEquiv`.
- `TauCeti.PrincipalBundle.principal_triviality_tfae`: four-way equivalence between existence of a continuous global section, existence of a `GlobalTrivialization G P`, existence of a principal bundle isomorphism `Equiv G P (Bundle.Trivial B G)`, and topological triviality `IsHomeomorphicTrivialFiberBundle G (π G P)`.

**Literature-linked results**

- *theorem, exact match* — Automatic fiberwise bijectivity and total-space homeomorphism invertibility of topological principal G-bundle morphisms over a common base, bundled principal-bundle isomorphisms and pullbacks, and the TFAE equivalence between global sections and triviality. (59 declarations; Husemöller 1994; Steenrod 1951)

**Sources**: [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*; [Steenrod 1951](https://doi.org/10.1515/9781400883875), *The Topology of Fibre Bundles*; [Kobayashi & Nomizu 1996](https://openalex.org/W1481420904), *Foundations of Differential Geometry, Vol. I*


### The Gauge Group of a Principal Bundle and Conjugation-Equivariant Maps

`PaperLib.Topology.FiberBundle.PrincipalEquiv.GaugeGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FiberBundle/PrincipalEquiv/GaugeGroup.lean) · 43 public theorems · 12 definitions · 819 lines

Building on `PaperLib.Topology.FiberBundle.PrincipalEquiv.Basic`, this module develops the gauge automorphism group `GaugeGroup G P` (`Equiv G P P`) of a topological principal `G`-bundle `P → B`, its canonical group isomorphism `gaugeGroupMulEquivConjEquivariant` with the subgroup `conjEquivariantSubgroup G P ≤ C(TotalSpace G P, G)` of conjugation-equivariant continuous maps `P → G`, its specializations to abelian structure groups (`𝒢(P) ≃* C(B, G)`) and trivial or globally trivialized principal bundles (`𝒢(B × G) ≃* C(B, G)`), and domain-authentic witnesses over `ℝ` with discrete structure group `ℤˣ`.

**Main declarations**

- `Bundle.PrincipalBundle.GaugeGroup`, `Bundle.PrincipalBundle.instGroupGaugeGroup`, `Bundle.PrincipalBundle.GaugeGroup.pullbackMonoidHom`, `Bundle.PrincipalBundle.Equiv.gaugeGroupMulEquiv`: the gauge automorphism group `𝒢(P)` under composition, functorial pullbacks along continuous base maps, and conjugation isomorphisms induced by principal-bundle equivalences.
- `Bundle.PrincipalBundle.conjEquivariantSubgroup`, `Bundle.PrincipalBundle.gaugeGroupMulEquivConjEquivariant`, `Bundle.PrincipalBundle.conjEquivariantSubgroupMulEquivContinuousMapOfComm`, `Bundle.PrincipalBundle.gaugeGroupMulEquivContinuousMapOfComm`, `Bundle.PrincipalBundle.gaugeGroupTrivialMulEquiv`, `Bundle.PrincipalBundle.GlobalTrivialization.gaugeGroupMulEquiv`: the subgroup `C_Ad(P, G) ≤ C(TotalSpace G P, G)`, the canonical group isomorphism `𝒢(P) ≃* C_Ad(P, G)`, the abelian specialization `𝒢(P) ≃* C(B, G)`, and the trivial-bundle identification `𝒢(B × G) ≃* C(B, G)` for arbitrary topological groups.
- `Bundle.PrincipalBundle.realIntUnitsFlipGauge`, `Bundle.PrincipalBundle.instNontrivialGaugeGroupRealIntUnits`, `Bundle.PrincipalBundle.instNontrivialConjEquivariantSubgroupRealIntUnits`, `Bundle.PrincipalBundle.realIntUnitsConstOneMap`, `Bundle.PrincipalBundle.not_equivariant_realIntUnitsConstOneMap`, `Bundle.PrincipalBundle.not_bijective_realIntUnitsConstOneMap`: nontrivial order-`2` gauge witnesses and non-equivariant sharpness witnesses on `ℝ × ℤˣ → ℝ`.

**Literature-linked results**

- *theorem, close match* — The gauge automorphism group GaugeGroup G P of a topological principal G-bundle, its group isomorphism with conjugation-equivariant continuous maps P → G, and specializations to abelian structure groups and trivial principal bundles. (43 declarations; Husemöller 1994; Kobayashi & Nomizu 1996)

**Sources**: [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*; [Kobayashi & Nomizu 1996](https://openalex.org/W1481420904), *Foundations of Differential Geometry, Vol. I*


### Rank-One Transition Cocycles and Locally Constant Sections

`PaperLib.Topology.FiberBundle.RankOneLocalSystem.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FiberBundle/RankOneLocalSystem/Basic.lean) · 138 public theorems · 30 definitions · 1,406 lines

Open-cover rank-one transition cocycles ($R^\times$-torsor $1$-cocycles) relative to an open cover $U : I \to \mathrm{Opens}(X)$, locally constant cocycles, Čech $1$-cocycles in `LocallyConstant ↥(U i ⊓ U j) Rˣ`, clopen transition fibers, coboundary cocycles, local/global sections, locally constant and compactly supported locally constant sections and $R$-submodules, the canonical $R$-linear equivalence over a unique chart, the non-coboundary Möbius local system on `AddCircle (1 : ℝ)`, and separating realizations on $\mathbb{Z} \times [0, 1]$, all inside `namespace PaperLib.RankOneLocalSystem`.

**Main definitions**

- `PaperLib.RankOneLocalSystem.RankOneCocycle`, `PaperLib.RankOneLocalSystem.IsLocallyConstantCocycle`, `PaperLib.RankOneLocalSystem.RankOneCocycle.trivial`, `PaperLib.RankOneLocalSystem.RankOneCocycle.pullback`, `PaperLib.RankOneLocalSystem.RankOneCocycle.mapUnits`, `PaperLib.RankOneLocalSystem.RankOneCocycle.tensor`, `PaperLib.RankOneLocalSystem.RankOneCocycle.inv`, `PaperLib.RankOneLocalSystem.RankOneCocycle.ofLocallyConstant`, `PaperLib.RankOneLocalSystem.RankOneCocycle.transitionLocallyConstant`, `PaperLib.RankOneLocalSystem.RankOneCocycle.transitionFiberClopens`, `PaperLib.RankOneLocalSystem.RankOneCocycle.ofCoboundary`
- `PaperLib.RankOneLocalSystem.IsSectionOn`, `PaperLib.RankOneLocalSystem.IsSection`, `PaperLib.RankOneLocalSystem.IsLocallyConstantSection`, `PaperLib.RankOneLocalSystem.sectionSupport`, `PaperLib.RankOneLocalSystem.IsCompactlySupportedLocallyConstantSection`, `PaperLib.RankOneLocalSystem.pullbackSection`, `PaperLib.RankOneLocalSystem.locallyConstantSectionSubmodule`, `PaperLib.RankOneLocalSystem.compactlySupportedLocallyConstantSectionSubmodule`, `PaperLib.RankOneLocalSystem.trivialLocallyConstantSectionLinearEquiv`

**Main results**

- `PaperLib.RankOneLocalSystem.RankOneCocycle.iSup_toOpens_transitionFiberClopens`, `PaperLib.RankOneLocalSystem.RankOneCocycle.comap_toOpens_transitionFiberClopens`
- `PaperLib.RankOneLocalSystem.RankOneCocycle.tensor_inv_eq_trivial`, `PaperLib.RankOneLocalSystem.RankOneCocycle.inv_tensor_eq_trivial`
- `PaperLib.RankOneLocalSystem.exists_isLocallyConstantCocycle_not_isCoboundary`

**Literature-linked results**

- *theorem, close match* — Open-cover rank-one transition cocycles valued in Rˣ, locally constant cocycles and clopen transition fibers, coboundaries, tensor/dual operations, modules of locally constant and compactly supported locally constant sections, and the Möbius non-coboundary witness. (138 declarations; Deligne 1970; Kashiwara & Schapira 2006; Husemöller 1994)

**Sources**: [Deligne 1970](https://doi.org/10.1007/bfb0061194), *Equations Différentielles à Points Singuliers Réguliers*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*


### Rank-One Transition Cocycle and Local System Isomorphisms

`PaperLib.Topology.FiberBundle.RankOneLocalSystem.Iso` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FiberBundle/RankOneLocalSystem/Iso.lean) · 69 public theorems · 13 definitions · 899 lines

Building on `PaperLib.RankOneLocalSystem.RankOneCocycle`, this module formalizes open-cover cocycle isomorphisms (chartwise unit gauge transformations $\alpha_i : U_i \to R^\times$) between rank-one transition cocycles relative to an open cover $U : I \to \mathrm{Opens}(X)$, locally constant local system isomorphisms on topological spaces, groupoid operations (`refl`, `symm`, `trans`), functorial pullbacks along continuous maps and unit push-outs, coboundary trivializations attached to `∀ i : I, LocallyConstant ↥(U i) Rˣ` families, section transport, hom-bundle section realizations in $\mathcal{L}_2 \otimes_R \mathcal{L}_1^{-1}$, and induced $R$-linear equivalences on locally constant and compactly supported locally constant section submodules, all inside `namespace PaperLib.RankOneLocalSystem`.

**Main definitions**

- `PaperLib.RankOneLocalSystem.RankOneCocycleIso`, `PaperLib.RankOneLocalSystem.IsLocallyConstantIso`: cocycle isomorphisms with chartwise intertwining unit scalings on $U_i$ and the mixin class characterizing locally constant isomorphisms on topological spaces.
- `PaperLib.RankOneLocalSystem.RankOneCocycleIso.refl`, `PaperLib.RankOneLocalSystem.RankOneCocycleIso.symm`, `PaperLib.RankOneLocalSystem.RankOneCocycleIso.trans`, `PaperLib.RankOneLocalSystem.RankOneCocycleIso.pullback`, `PaperLib.RankOneLocalSystem.RankOneCocycleIso.mapUnits`, `PaperLib.RankOneLocalSystem.RankOneCocycleIso.ofCoboundary`: groupoid, functorial, and coboundary trivialization constructions.
- `PaperLib.RankOneLocalSystem.RankOneCocycleIso.mapSection`, `PaperLib.RankOneLocalSystem.RankOneCocycleIso.toHomSection`, `PaperLib.RankOneLocalSystem.RankOneCocycleIso.locallyConstantSectionLinearEquiv`, and `compactlySupportedLocallyConstantSectionLinearEquiv` (in `PaperLib.RankOneLocalSystem.RankOneCocycleIso`): section transport, hom-bundle realization, and induced $R$-linear equivalences on locally constant and compactly supported locally constant section submodules.

**Main results**

- `PaperLib.RankOneLocalSystem.RankOneCocycleIso.map_sectionOn`, `PaperLib.RankOneLocalSystem.RankOneCocycleIso.map_section`, `PaperLib.RankOneLocalSystem.RankOneCocycleIso.sectionSupport_mapSection`, `PaperLib.RankOneLocalSystem.RankOneCocycleIso.isSection_toHomSection`
- `PaperLib.RankOneLocalSystem.IsLocallyConstantIso.map_locallyConstantSection`, `PaperLib.RankOneLocalSystem.IsLocallyConstantIso.map_compactlySupportedLocallyConstantSection`, `PaperLib.RankOneLocalSystem.IsLocallyConstantIso.isLocallyConstantSection_toHomSection`
- `PaperLib.RankOneLocalSystem.exists_isLocallyConstantIso_nontrivial`, `PaperLib.RankOneLocalSystem.exists_not_isLocallyConstantIso`

**Literature-linked results**

- *theorem, close match* — Groupoid laws, functoriality, section transport and global support invariance, hom-bundle section realizations in L₂ ⊗ L₁⁻¹, and induced R-linear equivalences on locally constant and compactly supported locally constant section modules. (69 declarations; Deligne 1970; Kashiwara & Schapira 2006; Husemöller 1994)

**Sources**: [Deligne 1970](https://doi.org/10.1007/bfb0061194), *Equations Différentielles à Points Singuliers Réguliers*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*


### Positive Real Rank-One Local Systems and Complex Norm Reduction

`PaperLib.Topology.FiberBundle.RankOneLocalSystem.Positive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FiberBundle/RankOneLocalSystem/Positive.lean) · 92 public theorems · 8 definitions · 1,021 lines

Building on `PaperLib.RankOneLocalSystem.RankOneCocycle`, `PaperLib.RankOneLocalSystem.RankOneCocycleIso`, and `NormedDivisionRing.complexNormUnitsHom`, this module formalizes open-cover positive real rank-one transition cocycles (locally constant $\mathbb{R}^\times$-cocycles relative to an open cover $U : I \to \mathrm{Opens}(X)$ with strictly positive chart transitions), non-negative and strictly positive local and global section cones, positive cocycle isomorphisms, the pointwise norm section map `PaperLib.RankOneLocalSystem.absSection` over seminormed and normed additive commutative groups, and the canonical real norm reduction `PaperLib.RankOneLocalSystem.RankOneCocycle.absReal` ($|\mathcal{L}|_{\mathbb{R}}$) of complex rank-one transition cocycles, together with separating witnesses and counterexamples on $\mathbb{Z} \times [0, 1]$, all inside `namespace PaperLib.RankOneLocalSystem`.

**Main definitions**

- `PaperLib.RankOneLocalSystem.IsPositiveCocycle`, `PaperLib.RankOneLocalSystem.IsPositiveCocycleIso`: mixin classes characterizing positive real rank-one transition cocycles and positive real cocycle isomorphisms on topological spaces.
- `PaperLib.RankOneLocalSystem.IsNonnegSectionOn`, `PaperLib.RankOneLocalSystem.IsPosSectionOn`, `PaperLib.RankOneLocalSystem.IsNonnegSection`, `PaperLib.RankOneLocalSystem.IsPosSection`: local and global non-negative and strictly positive section predicates for real rank-one transition cocycles.
- `PaperLib.RankOneLocalSystem.absSection`, `PaperLib.RankOneLocalSystem.RankOneCocycle.absReal`: pointwise norm chart family $|\varphi|$ over seminormed additive commutative groups and norm real push-out $|\mathcal{L}|_{\mathbb{R}}$ of complex rank-one transition cocycles along `NormedDivisionRing.complexNormUnitsHom`.

**Main results**

- `PaperLib.RankOneLocalSystem.IsPositiveCocycle.absReal`, `PaperLib.RankOneLocalSystem.IsPositiveCocycle.isLocallyConstantSection_absSection`, and `isCompactlySupportedLocallyConstantSection_absSection` (in `PaperLib.RankOneLocalSystem.IsPositiveCocycle`)
- `PaperLib.RankOneLocalSystem.IsLocallyConstantSection.absReal_absSection`, `PaperLib.RankOneLocalSystem.IsCompactlySupportedLocallyConstantSection.absReal_absSection`, `PaperLib.RankOneLocalSystem.sectionSupport_absSection`
- `PaperLib.RankOneLocalSystem.exists_isPositiveCocycle_nontrivial`, `PaperLib.RankOneLocalSystem.exists_not_isPositiveCocycle`, `PaperLib.RankOneLocalSystem.exists_isPositiveCocycleIso_nontrivial`, `PaperLib.RankOneLocalSystem.exists_not_isPositiveCocycleIso`

**Literature-linked results**

- *theorem, broader than source* — Closure laws, pullback functoriality, section transport equivalences, pointwise norm bounds and support invariance, complex-to-real norm reduction |L| and |φ|, and separating realizations on ℤ × [0, 1]. (92 declarations; Deligne 1970; Kashiwara & Schapira 2006)

**Sources**: [Deligne 1970](https://doi.org/10.1007/bfb0061194), *Equations Différentielles à Points Singuliers Réguliers*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Norm-Power Push-Outs and Section Conjugation Equivalences

`PaperLib.Topology.FiberBundle.RankOneLocalSystem.Pushout` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FiberBundle/RankOneLocalSystem/Pushout.lean) · 56 public theorems · 10 definitions · 781 lines

Building on `PaperLib.RankOneLocalSystem.RankOneCocycle`, `PaperLib.RankOneLocalSystem.RankOneCocycleIso`, `PaperLib.RankOneLocalSystem.TorsorSection`, `PaperLib.RankOneLocalSystem.IsPositiveCocycle`, and the multiplicative norm-power characters `NormedDivisionRing.chiKappa` and `NormedDivisionRing.chiRealUnits`, this module formalizes open-cover complex and real norm-power push-outs $|\mathcal{L}|^\kappa$ and $|\mathcal{L}|^s_{\mathbb{R}}$ of rank-one transition cocycles, cocycle isomorphisms, and torsor sections over an arbitrary normed division ring $K$ relative to an open cover $U : I \to \mathrm{Opens}(X)$, their compatibility with complex norm reduction $|\cdot|_{\mathbb{R}}$ and pointwise norm `absSection`, pointwise complex conjugation `conjSection` and its induced $\mathbb{R}$-linear and $\mathbb{C}$-antilinear equivalences on locally constant and compactly supported locally constant section submodules, and separating realizations on $\mathbb{Z} \times [0, 1]$, all under `namespace PaperLib.RankOneLocalSystem`.

**Main definitions**

- `PaperLib.RankOneLocalSystem.RankOneCocycle.pushoutKappa`, `PaperLib.RankOneLocalSystem.RankOneCocycle.pushoutReal`: complex and real norm-power push-out cocycles $|\mathcal{L}|^\kappa$ and $|\mathcal{L}|^s_{\mathbb{R}}$ over a normed division ring $K$ relative to an open cover $U : I \to \mathrm{Opens}(X)$.
- `PaperLib.RankOneLocalSystem.RankOneCocycleIso.pushoutKappa`, `PaperLib.RankOneLocalSystem.RankOneCocycleIso.pushoutReal`: complex and real norm-power push-outs $|\alpha|^\kappa$ and $|\alpha|^s$ of cocycle isomorphisms.
- `PaperLib.RankOneLocalSystem.TorsorSection.pushoutKappa`, `PaperLib.RankOneLocalSystem.TorsorSection.pushoutReal`: induced complex and real norm-power global section families $|s|^\kappa$ and $|s|^r$ associated to a torsor section $s$.
- `PaperLib.RankOneLocalSystem.conjSection`, `PaperLib.RankOneLocalSystem.conjSectionRealLinearEquiv`, `PaperLib.RankOneLocalSystem.conjSectionSemilinearEquiv`, `PaperLib.RankOneLocalSystem.conjCompactlySupportedSectionSemilinearEquiv`: pointwise complex conjugation on chart-domain families and induced $\mathbb{R}$-linear and $\mathbb{C}$-antilinear equivalences between locally constant and compactly supported locally constant section submodules at $\kappa$ and $\bar{\kappa}$.

**Main results**

- `PaperLib.RankOneLocalSystem.RankOneCocycle.pushoutKappa_add_exp`, `PaperLib.RankOneLocalSystem.RankOneCocycle.pushoutKappa_neg_exp`, `PaperLib.RankOneLocalSystem.RankOneCocycle.pushoutReal_add_exp`, `PaperLib.RankOneLocalSystem.RankOneCocycle.pushoutReal_neg_exp`: exponential additivity and duality of complex and real norm-power push-outs.
- `PaperLib.RankOneLocalSystem.RankOneCocycle.absReal_pushoutKappa_eq_pushoutReal`, `PaperLib.RankOneLocalSystem.RankOneCocycle.absReal_tensor_pushoutKappa_eq`, `PaperLib.RankOneLocalSystem.TorsorSection.absSection_pushoutKappa`, `PaperLib.RankOneLocalSystem.absSection_mul_pushoutKappa_eq`: norm-reduction identities $\bigl||\mathcal{L}|^\kappa\bigr|_{\mathbb{R}} = |\mathcal{L}|^{\mathrm{Re}(\kappa)}_{\mathbb{R}}$ and $\bigl||s|^\kappa\bigr| = |s|^{\mathrm{Re}(\kappa)}$, together with their tensor/product corollaries.
- `PaperLib.RankOneLocalSystem.IsSection.conjSection_pushoutKappa`, `PaperLib.RankOneLocalSystem.IsLocallyConstantSection.conjSection_pushoutKappa`, `PaperLib.RankOneLocalSystem.IsCompactlySupportedLocallyConstantSection.conjSection_pushoutKappa`: compatibility of pointwise complex conjugation with global, locally constant, and compactly supported locally constant sections of $|\mathcal{L}|^\kappa$.
- `PaperLib.RankOneLocalSystem.pushoutReal_intUnitIntervalTorsor_transition_ne_one`, `PaperLib.RankOneLocalSystem.pushoutKappa_intUnitIntervalTorsor_transition_ne_one`: nontrivial separating realizations of real and complex norm-power push-outs on $\mathbb{Z} \times [0, 1]$.

**Literature-linked results**

- *theorem, broader than source* — Exponential additivity, duality, continuous pullback functoriality, complex norm reduction identities, conjugation invariance of global, locally constant, and compactly supported locally constant sections, and separating realizations on ℤ × [0, 1]. (56 declarations; Husemöller 1994; Kashiwara & Schapira 2006)

**Sources**: [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


### Torsor Sections of Rank-One Transition Cocycles

`PaperLib.Topology.FiberBundle.RankOneLocalSystem.Torsor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FiberBundle/RankOneLocalSystem/Torsor.lean) · 61 public theorems · 13 definitions · 765 lines

Building on `PaperLib.RankOneLocalSystem.RankOneCocycle` and `PaperLib.RankOneLocalSystem.RankOneCocycleIso`, this module formalizes open-cover unit-valued torsor sections (nonvanishing sections) of rank-one transition cocycles relative to an open cover $U : I \to \mathrm{Opens}(X)$ over a semiring $R$, their functorial pullbacks along continuous maps, unit push-outs, transport along cocycle isomorphisms, pointwise products and inverses over commutative semirings, canonical equivalence with cocycle trivializations $\underline{R} \to \mathcal{L}$, locally constant torsor sections on topological spaces, coboundary torsor sections attached to `∀ i : I, LocallyConstant ↥(U i) Rˣ` families, the canonical equivalence with `LocallyConstant X Rˣ` over a unique chart, and separating realizations on $\mathbb{Z} \times [0, 1]$, all inside `namespace PaperLib.RankOneLocalSystem`.

**Main definitions**

- `PaperLib.RankOneLocalSystem.TorsorSection`, `PaperLib.RankOneLocalSystem.IsLocallyConstantTorsorSection`: open-cover unit-valued global torsor sections satisfying the chart transition identity $s_i(x) = g_{ij}(x) s_j(x)$ on $U_i \cap U_j$, together with the mixin class characterizing locally constant torsor sections on topological spaces.
- `PaperLib.RankOneLocalSystem.TorsorSection.trivial`, `PaperLib.RankOneLocalSystem.TorsorSection.pullback`, `PaperLib.RankOneLocalSystem.TorsorSection.mapUnits`, `PaperLib.RankOneLocalSystem.TorsorSection.toSection`, `PaperLib.RankOneLocalSystem.TorsorSection.equivTrivialIso`, `PaperLib.RankOneLocalSystem.RankOneCocycleIso.mapTorsorSection`, `PaperLib.RankOneLocalSystem.TorsorSection.mul`, `PaperLib.RankOneLocalSystem.TorsorSection.inv`, `PaperLib.RankOneLocalSystem.TorsorSection.ofCoboundary`: algebraic, functorial, trivialization, and coboundary constructions on torsor sections.
- `PaperLib.RankOneLocalSystem.trivialLocallyConstantTorsorSectionEquiv`: canonical equivalence between locally constant torsor sections of $\underline{R}$ over a unique chart index and `LocallyConstant X Rˣ`.

**Main results**

- `PaperLib.RankOneLocalSystem.TorsorSection.val_mul_inv_eq_transition`, `PaperLib.RankOneLocalSystem.TorsorSection.isSection_toSection`, `PaperLib.RankOneLocalSystem.TorsorSection.toSection_pullback`, `PaperLib.RankOneLocalSystem.RankOneCocycleIso.toSection_mapTorsorSection`
- `PaperLib.RankOneLocalSystem.IsLocallyConstantTorsorSection.isLocallyConstantSection_toSection`, `PaperLib.RankOneLocalSystem.IsLocallyConstantTorsorSection.mapUnits`, `PaperLib.RankOneLocalSystem.IsLocallyConstantTorsorSection.pullback`, `PaperLib.RankOneLocalSystem.IsLocallyConstantIso.map_torsorSection`
- `PaperLib.RankOneLocalSystem.exists_isLocallyConstantTorsorSection_nontrivial`, `PaperLib.RankOneLocalSystem.exists_not_isLocallyConstantTorsorSection`

**Literature-linked results**

- *theorem, close match* — Coboundary identities, functoriality under continuous pullbacks, unit push-outs, and cocycle isomorphism transport, locally constant torsor section closure, and unique-chart equivalence with LocallyConstant X Rˣ. (61 declarations; Deligne 1970; Kashiwara & Schapira 2006; Husemöller 1994)

**Sources**: [Deligne 1970](https://doi.org/10.1007/bfb0061194), *Equations Différentielles à Points Singuliers Réguliers*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*


### Extension of Structure Group and Balanced Associativity for Principal and Associated Bundles

`PaperLib.Topology.FiberBundle.StructureGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FiberBundle/StructureGroup.lean) · 56 public theorems · 25 definitions · 1,260 lines

Changing the structure group of a topological principal bundle along a continuous group homomorphism `φ : H →ₜ* G` unifies frame extensions, subgroup inclusions, and functorial associated-bundle constructions without requiring manifold smoothness, Lie-group differentiability, or separation hypotheses. Given a principal `H`-bundle `P → B`, extending along `φ` produces a canonical principal `G`-bundle `ExtendStructureGroup φ P` (`P ×_φ G`) equipped with a universal `φ`-equivariant map `etaExtension`, functorial identity and composition isomorphisms, and balanced associativity `(P ×_φ G) ×_G F ≃ₜ P ×_φ F` for associated fiber bundles.

**Main declarations**

- `Bundle.PrincipalBundle.ExtensionFiber`, `Bundle.PrincipalBundle.ExtendStructureGroup`, `Bundle.PrincipalBundle.etaExtension`, `Bundle.PrincipalBundle.equivExtendOfEquivariant`, `Bundle.PrincipalBundle.extendEquivUniversal`: the `H`-`G`-bimodule fiber of a continuous homomorphism `φ : H →ₜ* G`, the extended principal `G`-bundle `P ×_φ G`, its canonical `φ`-equivariant morphism `P → P ×_φ G`, and the universal bijection with continuous `φ`-equivariant fiber families into any principal `G`-bundle `Q`.
- `Bundle.PrincipalBundle.extendIdEquiv`, `Bundle.PrincipalBundle.extendHomMap`, `Bundle.PrincipalBundle.extendCompEquiv`: principal-bundle isomorphisms `P ×_{id_H} H ≃ P` and `(P ×_φ G) ×_ψ K ≃ P ×_{ψ ∘ φ} K` over `B`.
- `Bundle.AssociatedBundle.PullbackAction`, `Bundle.AssociatedBundle.balancedAssocEquiv`, `Bundle.AssociatedBundle.balancedAssocHomeomorph`: pulled-back continuous left `H`-action along `φ : H →ₜ* G` and balanced associativity homeomorphism `(P ×_φ G) ×_G F ≃ₜ P ×_φ F` over `B`.

**Literature-linked results**

- *theorem, exact match* — Extension of structure group P ×_φ G of a topological principal H-bundle along a continuous homomorphism φ : H →ₜ* G, universal φ-equivariant lift, identity and composition functoriality, and balanced-product associativity (P ×_φ G) ×_G F ≃ₜ P ×_H φ*F. (56 declarations; Husemöller 1994; Kobayashi & Nomizu 1996; Steenrod 1951)

**Sources**: [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*; [Kobayashi & Nomizu 1996](https://openalex.org/W1481420904), *Foundations of Differential Geometry, Vol. I*; [Steenrod 1951](https://doi.org/10.1515/9781400883875), *The Topology of Fibre Bundles*


### Reduction of Structure Group, Coset Orbit Spaces, and Section Criteria

`PaperLib.Topology.FiberBundle.StructureReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FiberBundle/StructureReduction.lean) · 44 public theorems · 18 definitions · 1,086 lines

Reducing the structure group of a topological principal `G`-bundle `Q → B` to a subgroup `H ≤ G` corresponds geometrically to continuous global sections of the homogeneous left-coset bundle `Q ×_G (G ⧸ H) ≃ₜ Q / H` whenever the quotient projection `G → G ⧸ H` admits continuous local sections around `1` (including all open subgroups, discrete groups, and locally trivial subgroup quotients). We establish the coset orbit homeomorphism, the forward reduction-to-section map, the converse reduced-subbundle construction, and sharp non-triviality and subgroup-reduction witnesses for Möbius `ℤˣ`- and `ℚˣ`-bundles over `AddCircle (1 : ℝ)`.

**Main definitions**

- `PaperLib.Bundle.PrincipalBundle.IsStructureGroupReduction`: predicate expressing that a fiber family `ρ : ∀ b, P b → Q b` is a continuous `H.subtype`-equivariant reduction of structure group.
- `PaperLib.Bundle.PrincipalBundle.StructureGroupReduction`: bundled reduction of a principal `G`-bundle `Q → B` to a subgroup `H ≤ G`.
- `PaperLib.Bundle.PrincipalBundle.isStructureGroupReductionEquivExtend`, `PaperLib.Bundle.PrincipalBundle.StructureGroupReduction.extendEquiv`, `PaperLib.Bundle.PrincipalBundle.StructureGroupReduction.ofExtendEquiv`: bijection between `H`-reductions and principal `G`-bundle isomorphisms `P ×_{ι_H} G ≃ Q`.
- `PaperLib.Bundle.PrincipalBundle.cosetQuotientMap`, `PaperLib.Bundle.PrincipalBundle.cosetOrbitHomeomorph`: canonical open quotient projection `Q → Q ×_G (G ⧸ H)` and orbit-space homeomorphism `Q / H ≃ₜ Q ×_G (G ⧸ H)`.
- `PaperLib.Bundle.PrincipalBundle.StructureGroupReduction.cosetSection`, `PaperLib.Bundle.PrincipalBundle.StructureGroupReduction.cosetFrameMap`: global section of `Q ×_G (G ⧸ H)` and frame-equivariant map `Q → G ⧸ H` associated to an `H`-reduction.
- `PaperLib.Bundle.PrincipalBundle.HasQuotientLocalSectionAtOne`, `PaperLib.Bundle.PrincipalBundle.ReducedFiber`, `PaperLib.Bundle.PrincipalBundle.reductionOfCosetSection`: local-section hypothesis on `G → G ⧸ H` and converse construction of a reduced principal `H`-subbundle from a global coset section.
- `PaperLib.Bundle.PrincipalBundle.trivialBotReduction`, `PaperLib.Bundle.PrincipalBundle.intUnitsToRatUnitsHom`, `PaperLib.Bundle.PrincipalBundle.MobiusRatPrincipalBundle`, `PaperLib.Bundle.PrincipalBundle.mobiusRatRangeReduction`: trivial-bundle reductions to `⊥` and the Möbius `ℚˣ`-bundle over `AddCircle (1 : ℝ)` reducing to `{±1} ≤ ℚˣ`.

**Main results**

- `PaperLib.Bundle.PrincipalBundle.isOpenQuotientMap_cosetQuotientMap`, `PaperLib.Bundle.PrincipalBundle.cosetQuotientMap_eq_iff`: `cosetQuotientMap` is an open quotient map whose fibers are the right `H`-orbits in `TotalSpace G Q`.
- `PaperLib.Bundle.PrincipalBundle.StructureGroupReduction.continuous_cosetSection`, `PaperLib.Bundle.PrincipalBundle.StructureGroupReduction.preimage_cosetFrameMap_one`: continuity of `cosetSection` and identification of `cosetFrameMap ⁻¹' {1}` with the image of the reduction morphism.
- `PaperLib.Bundle.PrincipalBundle.hasQuotientLocalSectionAtOne_of_isOpen`, `PaperLib.Bundle.PrincipalBundle.hasQuotientLocalSectionAtOne_of_discreteTopology`, `PaperLib.Bundle.PrincipalBundle.hasQuotientLocalSectionAtOne_of_trivialization`: sufficient criteria for `HasQuotientLocalSectionAtOne`.
- `PaperLib.Bundle.PrincipalBundle.nonempty_structureGroupReduction_iff_exists_coset_section`: equivalence between reductions of structure group to `H` and continuous global sections of `Q ×_G (G ⧸ H)` under `HasQuotientLocalSectionAtOne H`.
- `PaperLib.Bundle.PrincipalBundle.not_nonempty_mobiusCircle_bot_reduction`, `PaperLib.Bundle.PrincipalBundle.not_exists_continuous_section_mobiusRat`: non-reducibility of the Möbius `ℤˣ`-bundle to `⊥` and non-triviality of its `ℚˣ`-extension despite reducing to `{±1} ≤ ℚˣ`.

**Literature-linked results**

- *theorem, exact match* — Reduction of structure group of a topological principal G-bundle Q → B to a subgroup H ≤ G, homeomorphism Q ×_G (G ⧸ H) ≃ₜ Q / H, and equivalence between H-reductions and continuous global sections of the homogeneous coset bundle when G → G ⧸ H admits local sections. (44 declarations; Steenrod 1951; Kobayashi & Nomizu 1996; Husemöller 1994)

**Sources**: [Steenrod 1951](https://doi.org/10.1515/9781400883875), *The Topology of Fibre Bundles*; [Kobayashi & Nomizu 1996](https://openalex.org/W1481420904), *Foundations of Differential Geometry, Vol. I*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*


### Twistor Section Obstruction and Closed Complex Projective Embedding

`PaperLib.Topology.FiberBundle.TwistorSectionObstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FiberBundle/TwistorSectionObstruction.lean) · 12 public theorems · 2 definitions · 324 lines

Comparing fourth homotopy groups $\pi_4(\mathbb{CP}^{2n+1}) = 0$ and $\pi_4(\mathbb{HP}^n) \neq 0$ for $n \ge 1$ shows that the Penrose–Calabi twistor projection $\pi_{\mathrm{tw}} : \mathbb{CP}^{2n+1} \to \mathbb{HP}^n$ admits neither a continuous global section nor a continuous homotopy right inverse whenever $n \ge 1$, yielding a three-way equivalence with $n = 0$.

**Main declarations**

- `TauCeti.QuaternionicProjectiveSpace.not_exists_homotopic_id_twistorProj` and `TauCeti.QuaternionicProjectiveSpace.not_exists_section_twistorProj`: obstruction to continuous homotopy right inverses and global sections of `twistorProj n` for $n \ge 1$.
- `TauCeti.QuaternionicProjectiveSpace.tfae_exists_section_twistorProj`: three-way equivalence between continuous global sections of `twistorProj n`, continuous homotopy right inverses of `twistorProj n`, and `n = 0`.
- `TauCeti.QuaternionicProjectiveSpace.exists_section_twistorProj_iff` and `TauCeti.QuaternionicProjectiveSpace.exists_homotopic_id_twistorProj_iff`: sharp iff characterizations of sections and homotopy right inverses.
- `TauCeti.QuaternionicProjectiveSpace.complexToQuaternionicProj`: canonical complex projective inclusion `ComplexProjectiveSpace n → QuaternionicProjectiveSpace n`, proved to be a closed embedding (`isClosedEmbedding_complexToQuaternionicProj`) with sharp surjectivity/proper-image dichotomy (`surjective_complexToQuaternionicProj_iff`, `range_complexToQuaternionicProj_ssubset_univ_iff`).

**Literature-linked results**

- *theorem, close match* — Homotopy-group obstruction (π₄(ℂP²ⁿ⁺¹) = 0 vs. π₄(ℍPⁿ) ≠ 0) proving that the Penrose–Calabi twistor projection ℂP²ⁿ⁺¹ → ℍPⁿ admits neither a continuous global section nor a homotopy right inverse for n ≥ 1, alongside the closed embedding ℂPⁿ ↪ ℍPⁿ. (12 declarations; Atiyah, Hitchin & Singer 1978; Salamon 1982)

**Sources**: [Atiyah, Hitchin & Singer 1978](https://doi.org/10.1098/rspa.1978.0143), *Self-duality in four-dimensional Riemannian geometry*; [Salamon 1982](https://doi.org/10.1007/bf01393378), *Quaternionic Kähler manifolds*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Steenrod 1951](https://doi.org/10.1515/9781400883875), *The Topology of Fibre Bundles*


### Local Trivializations and Serre Fibration Property of the Twistor Projection

`PaperLib.Topology.FiberBundle.TwistorTrivialization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FiberBundle/TwistorTrivialization.lean) · 5 public theorems · 5 definitions · 324 lines

Over each standard affine open set $U_k = \{X_k \neq 0\} \subseteq \mathbb{HP}^n$, the normalized $k$-th quaternionic coordinate $\lVert \Phi_n(z)_k \rVert^{-1} \Phi_n(z)_k \in S^3$ descends under left $S^1$-multiplication to a continuous fiber coordinate into $\mathbb{CP}^1$, yielding explicit local trivializations $T_k : \pi_{\mathrm{tw}}^{-1}(U_k) \simeq_t U_k \times \mathbb{CP}^1$ of the Penrose–Calabi twistor projection `twistorProj n`. Consequently, `twistorProj n` is locally trivial with fiber $\mathbb{CP}^1$ and is a Serre fibration for every $n \in \mathbb{N}$.

**Main declarations**

- `TauCeti.QuaternionicProjectiveSpace.twistorTrivialization`: explicit local trivialization `Bundle.Trivialization (ComplexProjectiveSpace 1) (twistorProj n)` over `affineOpen k`.
- `TauCeti.QuaternionicProjectiveSpace.twistorTrivialization_baseSet`, `TauCeti.QuaternionicProjectiveSpace.twistorTrivialization_apply_mk`, `TauCeti.QuaternionicProjectiveSpace.twistorTrivialization_symm_apply_mk`: base-set and forward/inverse evaluation formulas on homogeneous representatives.
- `TauCeti.QuaternionicProjectiveSpace.exists_trivialization_twistorProj`: local triviality of `twistorProj n` over $\mathbb{HP}^n$ with fiber $\mathbb{CP}^1$.
- `TauCeti.QuaternionicProjectiveSpace.twistorProj_mem_serreFibrations`: Serre fibration property of `twistorProj n` for every $n \in \mathbb{N}$.

**Literature-linked results**

- *theorem, close match* — Explicit local trivializations of the Penrose–Calabi twistor projection ℂP²ⁿ⁺¹ → ℍPⁿ with fiber ℂP¹ over the standard quaternionic affine open charts, establishing local triviality and the Serre fibration property. (5 declarations; Atiyah, Hitchin & Singer 1978; Salamon 1982)

**Sources**: [Atiyah, Hitchin & Singer 1978](https://doi.org/10.1098/rspa.1978.0143), *Self-duality in four-dimensional Riemannian geometry*; [Salamon 1982](https://doi.org/10.1007/bf01393378), *Quaternionic Kähler manifolds*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*


