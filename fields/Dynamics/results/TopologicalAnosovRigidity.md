# Topological Anosov Rigidity

Area `PaperLib.Dynamics.TopologicalAnosovRigidity` of DeepMind's PaperLib: 47 modules, 888 public theorems, 171 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CoverDynamics` | 11 | Lifted Hyperbolic Dynamics and Small-Diameter Local Product Charts |
| `CoverFoliation` | 13 | Global `W^s`-Orientation and Euclidean Leaf Immersions on the Universal Cover |
| `CoverMetric` | 4 | Hyperbolic Metric Compatibility and Locally Isometric Universal Cover Metric |
| `DeckRank` | 8 | Deck Group Rank, Free Line Actions, and Finite Generation of Manifold Fundamental Groups |
| `DiskFilling` | 11 | Disk Filling and Convex Chart Boxes |
| `Examples` | 61 | Base Cases and Hypothesis-Sharpness Counterexamples for Topological Anosov Rigidity |
| `GlobalLeafIntersection` | 1 | Global Leaf Intersection on the Universal Cover |
| `GlobalProduct/Basic` | 29 | Global Bracket, Global Product Structure, and the Global Product Homeomorphism |
| `GlobalProduct/Covers` | 22 | Euclidean Leaf Exhaustion, Franks Periodic-Point Uniqueness, and Covering Quotients |
| `GlobalProduct/LinearLift` | 14 | Model Scaling Homeomorphism, Identity Non-Witness, and Euclidean Hyperbolic Linear Lifts |
| `GlobalProductAssembly` | 7 | Global Product Assembly from Leaf Intersection |
| `GridCycle` | 14 | Foliated Grid Level Traces and Limit Holonomy Cycles |
| `GridFoliation` | 35 | Planar Polygonal Crossings and Simple Return Loops |
| `GridTriangulation` | 38 | Standard `N × N` Grid Triangulation Geometry |
| `HolderAction` | 3 | Periodic Unstable Saturation and Hölder Semiconjugacy for Free Line Actions |
| `HyperbolicMetric` | 27 | Hyperbolic Metrics for Topological Anosov Homeomorphisms |
| `HyperbolicTorus/Basic` | 55 | Euclidean Quotient Tori, Unimodular Toral Automorphisms, and Periodic Density |
| `HyperbolicTorus/Hyperbolic` | 40 | Euclidean Hyperbolic Integer Matrices, Two-Sided Expansivity, and Arnold's Cat Map |
| `InvariantLamination` | 5 | Proper Invariant Unstable-Saturated Laminations and One-Sided Fixed Points |
| `LeafHolonomy` | 9 | Plaque Uniqueness and Trivial Local Unstable Holonomy |
| `LeafOrder` | 18 | Unstable-Leaf Half-Space Separation, Leaf Order, and Global Intersection under Hausdorffness |
| `LeafQuotient` | 12 | Leaf Quotient, Orientation-Preserving Deck Group, and Global Intersection under Hausdorffness |
| `LeafSeparation` | 7 | Single-Intersection Theorem, Closedness, and Subspace Leaf Topology |
| `LeafTranslation` | 1 | Global Leaf Intersection from Hausdorff Unstable Leaf Space |
| `LeafTransversality` | 1 | Impossibility of Positively Transverse Loops |
| `LocalProduct/Basic` | 44 | Pointwise and Uniform Local Product Structure: Definitions and Uniformization |
| `LocalProduct/IndexConstancy` | 21 | Linear Hyperbolic Model, Compact Conjugacy Invariance, Index Constancy, and Vacuity |
| `MonotoneCellUnion` | 66 | Morton Brown's Monotone Open-Cell Union Theorem and Universal-Cover Rigidity Invariants |
| `Rigidity/Descent` | 44 | Toral Universal-Cover Descent, Codimension-One Predicates, and Low-Dimensional Rigidity |
| `Shadowing/Basic` | 38 | Stable and Unstable Sets, Local Product Charts, and Uniform Plaque Contraction |
| `Shadowing/BowenWalters` | 34 | Two-Sided Shadowing, Canonical Coordinates, Bowen–Walters Theorem, and Shift Witnesses |
| `Shadowing/OneManifold` | 2 | Jacobi's One-Manifold Non-Expansivity Theorem |
| `StableTube` | 11 | Stable-Segment Tubes and Orientation-Flipping Tools |
| `ToralConjugacy` | 4 | Injectivity of the Franks Semiconjugacy and Toral Topological Anosov Classification |
| `ToralDegree` | 20 | Toral and Euclidean Homological Orientations, Degree, and Local Index |
| `ToralHyperbolicity` | 2 | Real Hyperbolic Splitting and Conjugacy Transfer |
| `ToralIndex` | 4 | Fixed-Point Index Formula and Matrix Hyperbolicity for Toral Topological Anosov Maps |
| `ToralKunneth` | 18 | Relative Künneth, rational local homology, and compact connected restriction |
| `ToralLeaves` | 4 | Dense Linear Leaves, Recurrence, and Dense Stable/Unstable Manifolds |
| `ToralLift` | 18 | Universal-Cover Lifts, Lifted Canonical Coordinates, and Orientation Covers |
| `ToralOrient` | 32 | Unstable Orientation Scalars and Orientation Double Cover |
| `ToralPlaque` | 29 | Unstable Plaque Local Homology and Uniform Dimensions |
| `ToralSemiconj` | 16 | Toral Anosov Semiconjugacy and Singleton Periodic Fibers |
| `ToralSpectrum` | 7 | Periodic-Orbit Counting, Torsion Density, and Spectrum Absence on the Unit Circle |
| `ToralSwapIndex` | 13 | The Swap Map Index of a Toral Local Bracket |
| `ToralTriv` | 12 | Flat Unstable Local Homology Trivialization |
| `UnstableLeafDensity` | 3 | Density of Deck Orbits of Unstable Leaves |

### Lifted Hyperbolic Dynamics and Small-Diameter Local Product Charts

`PaperLib.Dynamics.TopologicalAnosovRigidity.CoverDynamics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/CoverDynamics.lean) · 11 public theorems · 1 definitions · 795 lines

This module develops Stage 1 lifted dynamics on the universal cover `(E, d̃)` of a compact connected metric topological `n`-manifold `M` (`n ≥ 2`) equipped with a hyperbolic metric homeomorphism `f : M ≃ₜ M` having uniform local product structure of split `(r, u)`:

1. **Lifted homeomorphism and deck equivariance**: `f : M ≃ₜ M` lifts to `f̃ : E ≃ₜ E` with `P ∘ f̃ = f ∘ P`, conjugating deck transformations via an automorphism of `deck P`. Hence no nontrivial deck transformation maps any point `u : E` into `W^s(f̃, u)` or `W^u(f̃, u)`.
2. **Lifted contraction and small-diameter local product charts**: uniform local product charts on `M` at a small scale `ε > 0` lift isometrically to centered charts `h̃_u : ℝ^r × ℝ^u → E` with `B(u, r₀) ⊆ range(h̃_u) ⊆ B(u, ε / 4)` and exponential `λ`-contraction on `ε`-local plaques.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_lift_homeomorph`, `exists_deck_conj_zpow`, `deck_smul_notMem_stableSet`, `deck_smul_notMem_unstableSet`, `exists_path_in_ball_of_chartedSpace`, `exists_small_dist_lift_eq`, `exists_shrunk_uniform_charts`, `exists_lifted_uniform_charts_and_contraction`, `localStableSet_subset_stableSet_of_exp`, `localUnstableSet_subset_unstableSet_of_exp`, `eq_of_mem_localStableSet_and_localUnstableSet_of_exp`

**Literature-linked results**

- *theorem, close match* — Establishes universal-cover lifting, deck-equivariant iterate identities, and small-diameter local product charts with exponential plaque contraction. (5 declarations; Newhouse 1970; Hiraide 1989; Hiraide 2001)

**Sources**: [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Newhouse 1970](https://doi.org/10.2307/2373372), *On Codimension One Anosov Diffeomorphisms*; [Hiraide 1989](https://doi.org/10.2969/jmsj/04130357), *Expansive homeomorphisms with the pseudo-orbit tracing property of n-tori*; [Hiraide 2001](https://doi.org/10.1017/s0143385701001390), *A simple proof of the Franks–Newhouse theorem on codimension-one Anosov diffeomorphisms*


### Global `W^s`-Orientation and Euclidean Leaf Immersions on the Universal Cover

`PaperLib.Dynamics.TopologicalAnosovRigidity.CoverFoliation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/CoverFoliation.lean) · 13 public theorems · 6 definitions · 1,480 lines

This module builds on `CoverDynamics`:

1. **Global `W^s`-orientation**: using triviality of the 2-sheeted `W^s`-orientation cover on simply connected `E`, upgrades lifted `(1, u)` local product charts to a globally positively oriented atlas whose horizontal `W^s`-transitions are strictly increasing on every overlap.
2. **Euclidean leaf immersions**: equips `W^s(f, x)` and `W^u(f, x)` with their intrinsic leaf topologies and applies Morton Brown's monotone open-cell union theorem to prove `(W^s(f, x), τ_s) ≃ₜ ℝ^r` and `(W^u(f, x), τ_u) ≃ₜ ℝ^u`.

**Public declarations** (extracted from source; the module docstring lists none)

`realEquivEuclideanOne`, `chartCoordS`, `chartCoordU`, `exists_positively_oriented_charts`, `stableLeafTopology`, `exists_stableLeaf_homeomorph_euclideanSpace`, `unstableLeafTopology`, `exists_unstableLeaf_homeomorph_euclideanSpace`, `exists_positively_oriented_stableLeaf_homeomorph_real`

**Literature-linked results**

- *theorem, close match* — Upgrades lifted (1, u) local product charts on a simply connected cover to a globally positively W^s-oriented atlas and establishes Euclidean leaf homeomorphisms. (4 declarations; Newhouse 1970; Hiraide 2001; Brown 1961)

**Sources**: [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*; [Newhouse 1970](https://doi.org/10.2307/2373372), *On Codimension One Anosov Diffeomorphisms*; [Hiraide 2001](https://doi.org/10.1017/s0143385701001390), *A simple proof of the Franks–Newhouse theorem on codimension-one Anosov diffeomorphisms*; [Brown 1961](https://doi.org/10.1090/s0002-9939-1961-0126835-6), *The Monotone Union of Open n-Cells is an Open n-Cell*


### Hyperbolic Metric Compatibility and Locally Isometric Universal Cover Metric

`PaperLib.Dynamics.TopologicalAnosovRigidity.CoverMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/CoverMetric.lean) · 4 public theorems · 3 definitions · 643 lines

This module builds the Stage 1 metric and covering-space infrastructure for the Franks–Newhouse–Hiraide codimension-one global-product cover theorem:

1. **Metric compatibility**: On a compact space `M`, `HasUniformLocalProductSplit r u f` is invariant under changing to any topology-compatible metric. In particular, every compact homeomorphism with `HasUniformLocalProductSplit r u f` admits a compatible Reddy–Fathi hyperbolic metric (`IsHyperbolicMetric f`) that simultaneously satisfies `HasUniformLocalProductSplit r u f`.
2. **Locally isometric complete metric on the universal cover**: For a compact connected metric topological `n`-manifold `M` and basepoint `x₀ : M`, we equip `TauCeti.UniversalCover x₀` with a canonical complete chain metric `d̃` inducing the covering topology such that:
- `P : M̃ → M` is `1`-Lipschitz and is a local isometry at a uniform scale `r₁ > 0`,
- every deck transformation `g : deck P` is an isometry of `(M̃, d̃)`, and
- every nontrivial deck transformation moves every point by at least `r₁`.

**Public declarations** (extracted from source; the module docstring lists none)

`hasUniformLocalProductSplit_of_compatible_metric`, `exists_hyperbolicMetric_of_hasUniformLocalProductSplit`, `semilocallySimplyConnectedSpace_of_chartedSpace`, `exists_locallyIsometric_coverMetric`

**Literature-linked results**

- *theorem, close match* — Proves metric-invariance of uniform local product structure on compacta, existence of a Fathi hyperbolic metric, and construction of a locally isometric universal-cover metric. (4 declarations; Fathi 1989; Reddy 1983; Aoki & Hiraide 1994)

**Sources**: [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; Munkres 2000, *Topology*; [Fathi 1989](https://doi.org/10.1007/bf02125125), *Expansiveness, hyperbolicity and Hausdorff dimension*; [Reddy 1983](https://doi.org/10.1016/0166-8641(83)90038-x), *Expansive canonical coordinates are hyperbolic*


### Deck Group Rank, Free Line Actions, and Finite Generation of Manifold Fundamental Groups

`PaperLib.Dynamics.TopologicalAnosovRigidity.DeckRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/DeckRank.lean) · 8 public theorems · 1 definitions · 1,150 lines

This module provides (under standard Lean axioms) algebraic and topological scaffolding for Stages 4–5 of the Franks–Newhouse–Hiraide codimension-one global-product cover theorem:

1. **Universe lowering for compact metric spaces**: every compact metric space `M : Type u` is `Small.{0} M`, and `AdmitsCodimensionOneGlobalProductCover` transports along homeomorphisms across universes.
2. **Free actions on the real line**: any group `G` acting freely by homeomorphisms on `ℝ` automatically acts by orientation-preserving homeomorphisms and carries an Archimedean bi-order, hence is abelian and torsion-free via Hölder's theorem (`IsArchimedeanGroup.mul_comm`). If `G` is moreover finitely generated, `G ≃* Multiplicative (Fin r → ℤ)` for some `r : ℕ`.
3. **Finite generation of `π₁` of closed topological manifolds**: every compact connected metric topological `n`-manifold `M` has finitely generated fundamental group `Group.FG (FundamentalGroup M x₀)`.
4. **Cohomological rank pinning**: if a compact connected topological `n`-manifold `M : Type` admits a contractible universal covering map `P : X → M` with `deck P ≃* Multiplicative (Fin r → ℤ)`, then `r = n` (proved using `ZMod 2` local homology, avoiding orientability assumptions).

**Public declarations** (extracted from source; the module docstring lists none)

`small_zero_of_separableSpace`, `HasGlobalProductSplit.of_isometryEquiv`, `AdmitsCodimensionOneGlobalProductCover.ulift_of_homeomorph`, `strictMono_or_strictAnti_of_continuous_injective`, `strictMono_of_no_fixedPt_real`, `exists_mulEquiv_multiplicative_pi_int_of_free_line_action`, `group_fg_fundamentalGroup_of_compactManifold`, `multiplicativePiIntMulEquivPiMultiplicativeInt`, `rank_eq_dim_of_contractible_universalCover`

**Literature-linked results**

- *theorem, close match* — Proves Hölder's free-abelianization theorem for finitely generated groups acting freely on ℝ without fixed points, finite generation of compact-manifold fundamental groups, and equality r = n on closed aspherical n-manifolds. (4 declarations; Newhouse 1970; Hiraide 2001; Hatcher 2002; Dold 1995)

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Dold 1995](https://doi.org/10.1007/978-3-642-67821-9), *Lectures on Algebraic Topology*; [Newhouse 1970](https://doi.org/10.2307/2373372), *On Codimension One Anosov Diffeomorphisms*; [Hiraide 2001](https://doi.org/10.1017/s0143385701001390), *A simple proof of the Franks–Newhouse theorem on codimension-one Anosov diffeomorphisms*


### Disk Filling and Convex Chart Boxes

`PaperLib.Dynamics.TopologicalAnosovRigidity.DiskFilling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/DiskFilling.lean) · 11 public theorems · 2 definitions · 651 lines

Provides:

- `strictMonoOn_Icc_of_locally`: local-to-global strict monotonicity on compact intervals.
- `exists_disk_filling_of_loop`: filling any continuous loop in a simply connected space by a continuous disk `D : [0, 1]² → E`.
- `segChart`, `chartCoordS_lt_iff_of_convexBox`, `segChart_strictMono_or_strictAnti`, and `exists_convexBox_ball`: straight chart segments and order compatibility inside convex chart boxes.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_disk_filling_of_loop`, `segChart`

**Literature-linked results**

- *theorem, close match* — Establishes continuous disk fillings [0, 1]^2 → E of loops in simply connected spaces and convex chart-box monotonicity for Haefliger transverse-loop elimination. (5 declarations; Haefliger 1958; Hatcher 2002)

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; Munkres 2000, *Topology*; [Haefliger 1958](https://doi.org/10.1007/bf02564582), *Structures feuilletées et cohomologie à valeur dans un faisceau de groupoïdes*; [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*


### Base Cases and Hypothesis-Sharpness Counterexamples for Topological Anosov Rigidity

`PaperLib.Dynamics.TopologicalAnosovRigidity.Examples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/Examples.lean) · 61 public theorems · 3 definitions · 690 lines

This module provides completely unconditional (under standard Lean axioms) base-case witnesses and hypothesis-sharpness counterexamples accompanying the topological Anosov rigidity library:

1. **Base cases**: codimension-one uniform local product structure and codimension-one global-product covers for arbitrary $2$-dimensional Euclidean hyperbolic toral automorphisms, Arnold's cat map $F_P$ and its inverse $F_{P^\sharp}$ on $\mathbb{T}^2$, the transported cat map on `UnitAddTorus (Fin 2)` (including compatible hyperbolic-metric witnesses), and aspherical toral rigidity witnesses for `UnitAddTorus (Fin d)`.
2. **Non-hyperbolic unimodular toral automorphisms**: the parabolic shear $S = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ and the elliptic quarter-turn $R = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ in $\mathrm{SL}_2(\mathbb{Z})$, neither of which is Euclidean hyperbolic, two-sided expansive, topological Anosov, conjugate to a linear Anosov toral automorphism in any dimension, endowed with uniform local product structure, or capable of admitting a compatible hyperbolic metric.
3. **Hypothesis-sharpness counterexamples**: witnesses refuting the conclusions of the three rigidity theorems when individual critical hypotheses are dropped — dimension $n = 0$ on $\mathbb{T}^0$, non-toral full shift $\{0, 1\}^{\mathbb{Z}}$, noncompact Euclidean linear lift $\widetilde{F}_P$ on $E_2$, simply connected spaces including $S^n$ ($n \ge 2$) and $E_n$ ($n \ge 1$), disconnected $\mathrm{Bool} \times \mathbb{T}^n$, and mismatched torus dimensions $\mathbb{T}^m \not\simeq \mathbb{T}^n$ ($m \neq n$).

**Main declarations**

- `Dynamics.IsEuclideanHyperbolicMatrix.hasCodimensionOneUniformLocalProduct_two`, `Dynamics.IsEuclideanHyperbolicMatrix.admitsCodimensionOneGlobalProductCover_two`, `Dynamics.isTopologicalAnosov_toralAuto_catMap`, `Dynamics.admitsHyperbolicMetric_toralAuto_catMap`, `Dynamics.hasUniformLocalProduct_toralAuto_catMap`, `Dynamics.isTopologicalAnosov_and_isConjugateToLinearAnosov_catMap`, `Dynamics.isTopologicalAnosov_toralAuto_catMap_inv`, `Dynamics.admitsHyperbolicMetric_toralAuto_catMap_inv`, `Dynamics.isConjugateToLinearAnosov_toralAuto_catMap_inv`, `Dynamics.catMapUnitTorusAuto`, `Dynamics.isTopologicalAnosov_catMapUnitTorusAuto`, `Dynamics.admitsHyperbolicMetric_catMapUnitTorusAuto`, `Dynamics.isConjugateToLinearAnosov_catMapUnitTorusAuto`, `Dynamics.hasCodimensionOneUniformLocalProduct_catMapUnitTorusAuto`, `Dynamics.admitsCodimensionOneGlobalProductCover_catMapUnitTorusAuto`, `Dynamics.aspherical_toral_rigidity_unitAddTorus`: proved under standard Lean axioms, base-case witnesses.
- `Dynamics.shearMatrix`, `Dynamics.not_isEuclideanHyperbolicMatrix_shearMatrix`, `Dynamics.not_isTwoSidedExpansive_toralAuto_shearMatrix`, `Dynamics.not_isTopologicalAnosov_toralAuto_shearMatrix`, `Dynamics.not_admitsHyperbolicMetric_toralAuto_shearMatrix`, `Dynamics.not_isConjugateToLinearAnosov_toralAuto_shearMatrix`, `Dynamics.not_hasUniformLocalProductSplit_toralAuto_shearMatrix`, `Dynamics.not_hasUniformLocalProduct_toralAuto_shearMatrix`, `Dynamics.not_hasCodimensionOneUniformLocalProduct_toralAuto_shearMatrix`, `Dynamics.quarterTurnMatrix`, `Dynamics.not_isEuclideanHyperbolicMatrix_quarterTurnMatrix`, `Dynamics.not_isTwoSidedExpansive_toralAuto_quarterTurnMatrix`, `Dynamics.not_isTopologicalAnosov_toralAuto_quarterTurnMatrix`, `Dynamics.not_admitsHyperbolicMetric_toralAuto_quarterTurnMatrix`, `Dynamics.not_isConjugateToLinearAnosov_toralAuto_quarterTurnMatrix`, `Dynamics.not_hasUniformLocalProductSplit_toralAuto_quarterTurnMatrix`, `Dynamics.not_hasUniformLocalProduct_toralAuto_quarterTurnMatrix`, `Dynamics.not_hasCodimensionOneUniformLocalProduct_toralAuto_quarterTurnMatrix`: parabolic shear and elliptic quarter-turn non-hyperbolic toral automorphism counterexamples.
- `Dynamics.not_isConjugateToLinearAnosov_refl_euclideanTorus_zero`, `Dynamics.sharpness_franks_manning_hiraide_dim_zero`, `Dynamics.sharpness_franks_manning_hiraide_nonToral`, `Dynamics.sharpness_franks_newhouse_hiraide_nonCompact`, `Dynamics.not_admitsCodimensionOneGlobalProductCover_of_simplyConnectedSpace`, `Dynamics.not_nonempty_homeomorph_euclideanTorus_of_simplyConnectedSpace`, `Dynamics.not_nonempty_homeomorph_euclideanTorus_sphere`, `Dynamics.not_admitsCodimensionOneGlobalProductCover_sphere`, `Dynamics.not_nonempty_homeomorph_euclideanTorus_sphere_two`, `Dynamics.not_admitsCodimensionOneGlobalProductCover_sphere_two`, `Dynamics.not_nonempty_homeomorph_euclideanTorus_euclideanSpace`, `Dynamics.not_nonempty_homeomorph_euclideanTorus_bool_prod`, `Dynamics.not_nonempty_homeomorph_euclideanTorus_of_ne`: hypothesis-sharpness counterexamples.

**Literature-linked results**

- *theorem, close match* — Verifies unconditional 2D cat-map Anosov rigidity and establishes sharpness counterexamples dropping hyperbolicity, manifold structure, compactness, or asphericity. (5 declarations; Katok & Hasselblatt 1995; Franks 1969; Newhouse 1970)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Brin & Stuck 2002](https://doi.org/10.1017/cbo9780511755316), *Introduction to Dynamical Systems*; [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Franks 1969](https://doi.org/10.1090/s0002-9947-1969-0253352-7), *Anosov Diffeomorphisms on Tori*; [Newhouse 1970](https://doi.org/10.2307/2373372), *On Codimension One Anosov Diffeomorphisms*


### Global Leaf Intersection on the Universal Cover

`PaperLib.Dynamics.TopologicalAnosovRigidity.GlobalLeafIntersection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/GlobalLeafIntersection.lean) · 1 public theorems · 0 definitions · 789 lines

This module proves Link B of the Franks–Newhouse–Hiraide codimension-one global-product cover theorem: using the density of deck orbits of unstable leaves (`Dynamics.dense_deck_orbit_unstableSet`) together with a Sacksteder–Imanishi holonomy boundary argument and one-dimensional intermediate value theorem, every stable leaf intersects every unstable leaf on the universal cover `E`.

**Main declarations**

- `Dynamics.global_leaf_intersection`: under the universal-cover lifting hypotheses of `Dynamics.admitsCodimensionOneGlobalProductCover_of_global_inter`, every stable leaf `W^s(ft, x)` intersects every unstable leaf `W^u(ft, y)`.

**Literature-linked results**

- *theorem, exact match* — Proves Franks-Newhouse-Hiraide global leaf intersection: every stable leaf meets every unstable leaf on the universal cover of a codimension-one topological Anosov manifold. (1 declaration; Newhouse 1970; Franks 1970; Hiraide 2001)

**Sources**: [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*; [Newhouse 1970](https://doi.org/10.2307/2373372), *On Codimension One Anosov Diffeomorphisms*; [Franks 1970](https://doi.org/10.1090/pspum/014/0271990), *Anosov diffeomorphisms*; [Hiraide 2001](https://doi.org/10.1017/s0143385701001390), *A simple proof of the Franks–Newhouse theorem on codimension-one Anosov diffeomorphisms*


### Global Bracket, Global Product Structure, and the Global Product Homeomorphism

`PaperLib.Dynamics.TopologicalAnosovRigidity.GlobalProduct.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/GlobalProduct/Basic.lean) · 29 public theorems · 3 definitions · 407 lines

Flags: 1 formalization caveat

This module develops global brackets `[x, y]_f` and global product structure of split `(r, u)` for homeomorphisms of metric spaces, proves rectangular band algebra, equivariance, inversion duality, promotion to two-sided expansivity and uniform local product structure, and constructs the global product homeomorphism `W^s(f, p₀) × W^u(f, p₀) ≃ₜ X`.

**Main declarations**

- `Dynamics.globalBracket`, `Dynamics.HasGlobalProductSplit`: global bracket `[x, y]_f` and global product structure of split `(r, u)`.
- `Dynamics.HasGlobalProductSplit.eq_globalBracket_iff`, `Dynamics.HasGlobalProductSplit.globalBracket_globalBracket_left`, `Dynamics.HasGlobalProductSplit.globalBracket_globalBracket_right`, `Dynamics.HasGlobalProductSplit.zpow_globalBracket`, `Dynamics.HasGlobalProductSplit.globalBracket_symm`, `Dynamics.HasGlobalProductSplit.symm`: rectangular band algebra, iterate equivariance, and inversion duality.
- `Dynamics.HasGlobalProductSplit.isTwoSidedExpansive`, `Dynamics.HasGlobalProductSplit.hasLocalProductAt`, `Dynamics.HasGlobalProductSplit.hasUniformLocalProductSplit`: promotion to two-sided expansivity and pointwise/uniform local product structure.
- `Dynamics.HasGlobalProductSplit.leafProdHomeomorph`: the global product homeomorphism `W^s(f, p₀) × W^u(f, p₀) ≃ₜ X`.

**Literature-linked results**

- *theorem, exact match* — Proves rectangular-band bracket identities, equivariance, two-sided expansivity, and promotion to uniform local product structure. (4 declarations; Franks 1970; Newhouse 1970; Aoki & Hiraide 1994)

**Sources**: [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Franks 1970](https://doi.org/10.1090/pspum/014/0271990), *Anosov diffeomorphisms*; [Newhouse 1970](https://doi.org/10.2307/2373372), *On Codimension One Anosov Diffeomorphisms*


### Euclidean Leaf Exhaustion, Franks Periodic-Point Uniqueness, and Covering Quotients

`PaperLib.Dynamics.TopologicalAnosovRigidity.GlobalProduct.Covers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/GlobalProduct/Covers.lean) · 22 public theorems · 3 definitions · 461 lines

This module establishes no-homoclinic open plaque cutouts and Euclidean leaf and ambient homeomorphisms `W^s(f, p₀) ≃ₜ E_r`, `W^u(f, p₀) ≃ₜ E_u`, and `X ≃ₜ E_{r + u}` via Morton Brown's monotone open-cell union theorem, deduces contractibility and simple connectivity of `X`, and proves Franks periodic-point uniqueness, deck centralizer triviality, universal-cover promotion, infinite deck and fundamental groups, and non-simple-connectivity on compact quotients.

**Main declarations**

- `Dynamics.HasGlobalProductSplit.stableSet_inter_range_chart`, `Dynamics.HasGlobalProductSplit.unstableSet_inter_range_chart`, `Dynamics.HasGlobalProductSplit.stableChartSliceHomeomorph`, `Dynamics.HasGlobalProductSplit.unstableChartSliceHomeomorph`: no-homoclinic open plaque cutouts and chart-slice Euclidean homeomorphisms.
- `Dynamics.HasGlobalProductSplit.nonempty_stableSet_homeomorph`, `Dynamics.HasGlobalProductSplit.nonempty_unstableSet_homeomorph`, `Dynamics.HasGlobalProductSplit.homeomorphEuclideanSpace`, `Dynamics.HasGlobalProductSplit.nonempty_homeomorph_euclideanSpace`, `Dynamics.HasGlobalProductSplit.contractibleSpace`, `Dynamics.HasGlobalProductSplit.simplyConnectedSpace`: Euclidean leaf and ambient homeomorphisms and homotopy invariants.
- `Dynamics.HasGlobalProductSplit.eq_of_mem_periodicPts`, `Dynamics.HasGlobalProductSplit.subsingleton_periodicPts`, `Dynamics.HasGlobalProductSplit.subsingleton_fixedPoints`, `Dynamics.HasGlobalProductSplit.deck_eq_one_of_commute`: Franks periodic-point uniqueness and deck centralizer triviality.
- `Dynamics.HasGlobalProductSplit.isUniversalCoveringMap`, `Dynamics.HasGlobalProductSplit.admitsEuclideanUniversalCover`, `Dynamics.HasGlobalProductSplit.admitsContractibleUniversalCover`, `Dynamics.HasGlobalProductSplit.infinite_deck_of_compactSpace`, `Dynamics.HasGlobalProductSplit.infinite_fundamentalGroup_of_compactSpace`, `Dynamics.HasGlobalProductSplit.not_simplyConnectedSpace_of_compactSpace`: universal-cover promotion and infinite `π₁` on compact quotients.

**Literature-linked results**

- *theorem, exact match* — Proves Euclidean homeomorphism and contractibility via Morton Brown's monotone open-cell union theorem, uniqueness of periodic points under global product structure, and infinitude of π₁ on compact quotients. (5 declarations; Franks 1970; Brown 1961; Aoki & Hiraide 1994)

**Sources**: [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Franks 1970](https://doi.org/10.1090/pspum/014/0271990), *Anosov diffeomorphisms*; [Brown 1961](https://doi.org/10.1090/s0002-9939-1961-0126835-6), *The Monotone Union of Open n-Cells is an Open n-Cell*


### Model Scaling Homeomorphism, Identity Non-Witness, and Euclidean Hyperbolic Linear Lifts

`PaperLib.Dynamics.TopologicalAnosovRigidity.GlobalProduct.LinearLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/GlobalProduct/LinearLift.lean) · 14 public theorems · 1 definitions · 608 lines

This module establishes the identity non-witness `not_hasGlobalProductSplit_refl`, explicit global stable/unstable leaves, global bracket, and global product structure for the model linear hyperbolic homeomorphism `Dynamics.linearHyperbolicModel r u` on `E_r × E_u`, explicit leaves, projection bracket, centered local product charts, and global product structure for Euclidean hyperbolic linear lifts `widetilde{F}_A` on `E_d`, and nontrivial positive and negative witnesses via Arnold's cat map (`TauCeti.catMap`).

**Main declarations**

- `Dynamics.not_hasGlobalProductSplit_refl`: the identity homeomorphism on any nontrivial metric space fails global product structure of any split `(r, u)`.
- `Dynamics.stableSet_linearHyperbolicModel`, `Dynamics.unstableSet_linearHyperbolicModel`, `Dynamics.globalBracket_linearHyperbolicModel`, `Dynamics.hasGlobalProductSplit_linearHyperbolicModel`: global leaves, bracket, and global product structure for `Dynamics.linearHyperbolicModel r u`.
- `IsEuclideanHyperbolicMatrixWith.localStableSet_euclideanLinearHomeomorph_subset`, `IsEuclideanHyperbolicMatrixWith.localUnstableSet_euclideanLinearHomeomorph_subset`, `IsEuclideanHyperbolicMatrixWith.stableSet_euclideanLinearHomeomorph`, `IsEuclideanHyperbolicMatrixWith.unstableSet_euclideanLinearHomeomorph`, `IsEuclideanHyperbolicMatrixWith.globalBracket_euclideanLinearHomeomorph`, `IsEuclideanHyperbolicMatrixWith.exists_centered_isLocalProductChart_euclideanLinearHomeomorph`, `IsEuclideanHyperbolicMatrixWith.hasGlobalProductSplit_euclideanLinearHomeomorph`: local plaques, global leaves, projection bracket, centered charts, and global product structure for Euclidean hyperbolic linear lifts `widetilde{F}_A`.
- `Dynamics.exists_nontrivial_hasGlobalProductSplit`, `Dynamics.exists_nontrivial_not_hasGlobalProductSplit`: nontrivial positive and negative witnesses via `TauCeti.catMap` and `Homeomorph.refl`.

**Literature-linked results**

- *theorem, exact match* — Identifies global stable and unstable sets with complementary contracting/expanding eigenspaces and proves global product structure for hyperbolic linear lifts on Euclidean space. (5 declarations; Franks 1969; Franks 1970; Katok & Hasselblatt 1995)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Brin & Stuck 2002](https://doi.org/10.1017/cbo9780511755316), *Introduction to Dynamical Systems*; [Franks 1969](https://doi.org/10.1090/s0002-9947-1969-0253352-7), *Anosov Diffeomorphisms on Tori*; [Franks 1970](https://doi.org/10.1090/pspum/014/0271990), *Anosov diffeomorphisms*


### Global Product Assembly from Leaf Intersection

`PaperLib.Dynamics.TopologicalAnosovRigidity.GlobalProductAssembly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/GlobalProductAssembly.lean) · 7 public theorems · 0 definitions · 627 lines

Assembles `Dynamics.HasGlobalProductSplit 1 u ftilde` and `Dynamics.AdmitsCodimensionOneGlobalProductCover n f` from global leaf intersection `∀ x y : E, (stableSet ftilde x ∩ unstableSet ftilde y).Nonempty` on the universal cover, using open plaque saturations for continuity of the global bracket, `DeckRank` for Hölder's theorem and homological rank equality, and `f.symm` duality for index `n - 1`.

**Public declarations** (extracted from source; the module docstring lists none)

`isOpen_unstableSaturation_plaque`, `isOpen_stableSaturation_plaque`, `continuous_globalBracket_of_global_inter`, `hasGlobalProductSplit_of_global_inter`, `exists_deck_mulEquiv_of_globalProductSplit`, `admitsCodimensionOneGlobalProductCover_of_index_one_type0`, `admitsCodimensionOneGlobalProductCover_of_global_inter`

**Literature-linked results**

- *theorem, exact match* — Assembles global bracket continuity, global product split (1, u), and free abelian deck rank n from universal-cover global leaf intersection. (5 declarations; Newhouse 1970; Franks 1970; Hiraide 2001)

**Sources**: [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*; [Newhouse 1970](https://doi.org/10.2307/2373372), *On Codimension One Anosov Diffeomorphisms*; [Franks 1970](https://doi.org/10.1090/pspum/014/0271990), *Anosov diffeomorphisms*; [Hiraide 2001](https://doi.org/10.1017/s0143385701001390), *A simple proof of the Franks–Newhouse theorem on codimension-one Anosov diffeomorphisms*


### Foliated Grid Level Traces and Limit Holonomy Cycles

`PaperLib.Dynamics.TopologicalAnosovRigidity.GridCycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/GridCycle.lean) · 14 public theorems · 4 definitions · 1,182 lines

Given continuous strictly monotone edge data `GridFoliation N` on the 1-skeleton of the standard `N × N` grid triangulation of `[0, N]²` increasing counterclockwise on `∂([0, N]²)`, a vertex-avoiding level trace enters `[0, N]²`, never exits the boundary, and spirals into a fixed return cycle (`GridFoliation.exists_limit_holonomy_cycle`).

**Public declarations** (extracted from source; the module docstring lists none)

`GridFoliation`, `ValidEntry`, `stepState`, `iterState`, `GridFoliation.exists_limit_holonomy_cycle`

**Literature-linked results**

- *theorem, close match* — Proves that an inward boundary-monotone foliated grid admits a vertex-avoiding level trace spiraling into a periodic limit holonomy cycle. (4 declarations; Haefliger 1958; Moerdijk & Mrčun 2003)

**Sources**: [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*; Munkres 2000, *Topology*; [Haefliger 1958](https://doi.org/10.1007/bf02564582), *Structures feuilletées et cohomologie à valeur dans un faisceau de groupoïdes*


### Planar Polygonal Crossings and Simple Return Loops

`PaperLib.Dynamics.TopologicalAnosovRigidity.GridFoliation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/GridFoliation.lean) · 35 public theorems · 6 definitions · 1,366 lines

Pure 2D planar topology (independent of dynamical systems) used to prove Haefliger's non-existence of closed transverse loops in simply connected codimension-1 foliated spaces:

**Public declarations** (extracted from source; the module docstring lists none)

`det2`, `seg`, `polyRay`, `polyPath`, `segPath`, `CrossingEdge`, `monotone_crossing_and_separation`, `simple_return_loop`

**Literature-linked results**

- *theorem, close match* — Proves strict monotonicity of one-way polygonal crossings along a transverse segment and constructs simple closed return loops for Haefliger's argument. (3 declarations; Haefliger 1958)

**Sources**: [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*; Munkres 2000, *Topology*; [Haefliger 1958](https://doi.org/10.1007/bf02564582), *Structures feuilletées et cohomologie à valeur dans un faisceau de groupoïdes*


### Standard `N × N` Grid Triangulation Geometry

`PaperLib.Dynamics.TopologicalAnosovRigidity.GridTriangulation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/GridTriangulation.lean) · 38 public theorems · 9 definitions · 647 lines

Combinatorial and planar geometry of the standard `N × N` grid triangulation of `[0, N]²`: vertices `GridPt N`, counterclockwise triangles `GridTri N`, edge involution `triNeighbor`, pairwise disjoint open interiors `inTriInt`, disjointness of open edges (`triEdge_open_disjoint`), and disjointness of non-crossing chords inside a triangle.

**Public declarations** (extracted from source; the module docstring lists none)

`GridPt`, `gridPtC`, `GridTri`, `triVert`, `triVertC`, `triEdgeSeg`, `triNeighbor`, `inTriInt`

**Literature-linked results**

- *theorem, related* — Proves involutivity of triangle adjacency, pairwise disjointness of open grid edges, and non-crossing chord disjointness inside grid triangles. (5 declarations; Haefliger 1958; Munkres 2000)

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; Munkres 2000, *Topology*; [Haefliger 1958](https://doi.org/10.1007/bf02564582), *Structures feuilletées et cohomologie à valeur dans un faisceau de groupoïdes*


### Periodic Unstable Saturation and Hölder Semiconjugacy for Free Line Actions

`PaperLib.Dynamics.TopologicalAnosovRigidity.HolderAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/HolderAction.lean) · 3 public theorems · 0 definitions · 876 lines

This module provides two foundational ingredients for deducing global leaf intersection from Hausdorffness of the unstable leaf space `E / W^u(F)`:

1. **Full saturation of lifted periodic points (`unstableSaturation_eq_univ_of_periodic_of_t2`)**: Under Hausdorffness of `E / W^u(F)`, for every orientation-preserving lifted periodic map `H = g • F^k` (`k ≥ 1`) fixing `x₀`, the unstable saturation `U(x₀) = {y | (W^s(F, x₀) ∩ W^u(F, y)).Nonempty}` equals `Set.univ`.
2. **Hölder real embedding and semiconjugacy (`exists_holder_semiconjugacy_or_discrete`)**: Any nontrivial group `G` acting freely by homeomorphisms `φ : G →* (ℝ ≃ₜ ℝ)` admits an injective order-preserving homomorphism `τ : G → ℝ` such that either `τ(G)` is discrete (`∃ δ > 0, ∀ g ≠ 1, δ ≤ |τ g|`), or `τ(G)` is dense in `ℝ` and `ψ t := sInf {τ g | t ≤ φ g 0}` is a continuous monotone equivariant semiconjugacy (`ψ (φ g t) = ψ t + τ g`) scaled by every normalizing homeomorphism fixing `0`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_centered_leafLt_stableSet_homeomorph`, `unstableSaturation_eq_univ_of_periodic_of_t2`, `exists_holder_semiconjugacy_or_discrete`

**Literature-linked results**

- *theorem, exact match* — Proves full unstable saturation of lifted periodic stable leaves under Hausdorffness of E / W^u(F) and the Hölder translation semiconjugacy dichotomy. (3 declarations; Newhouse 1970; Hiraide 2001; Moerdijk & Mrčun 2003)

**Sources**: [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*; [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Newhouse 1970](https://doi.org/10.2307/2373372), *On Codimension One Anosov Diffeomorphisms*; [Hiraide 2001](https://doi.org/10.1017/s0143385701001390), *A simple proof of the Franks–Newhouse theorem on codimension-one Anosov diffeomorphisms*


### Hyperbolic Metrics for Topological Anosov Homeomorphisms

`PaperLib.Dynamics.TopologicalAnosovRigidity.HyperbolicMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/HyperbolicMetric.lean) · 27 public theorems · 5 definitions · 902 lines

Reddy's (1983) and Fathi's (1989) hyperbolic-metric characterization of topological Anosov homeomorphisms on compact metric spaces: $f : M \simeq_t M$ is topological Anosov iff $M$ admits a compatible hyperbolic metric (uniform plaque contraction + unique local brackets). The hard direction is proved under standard Lean axioms via Frink's (1937) metrization lemma and Fathi's adapted supremum metric.

**Main declarations**

- `Dynamics.IsHyperbolicMetric`, `Dynamics.AdmitsHyperbolicMetric`, `_def`/`_iff`, `symm`, `*_symm_iff`, `of_homeomorph`, `*_iff_of_homeomorph`.
- `Dynamics.IsHyperbolicMetric.isTwoSidedExpansive`, `hasCanonicalCoordinates_of_compactSpace`, `isTopologicalAnosov_of_compactSpace`, `Dynamics.AdmitsHyperbolicMetric.isTopologicalAnosov`.
- `Dynamics.IsTopologicalAnosov.admitsHyperbolicMetric`, `Dynamics.isTopologicalAnosov_iff_admitsHyperbolicMetric`, `Dynamics.IsTwoSidedExpansive.admitsHyperbolicMetric_iff_hasTwoSidedShadowing`, `Dynamics.isTopologicalAnosov_admitsHyperbolicMetric_tfae`, `Dynamics.admitsHyperbolicMetric_pow_iff_of_compactSpace`.
- `Dynamics.admitsHyperbolicMetric_twoSidedShift`, `Dynamics.not_admitsHyperbolicMetric_refl`, `Dynamics.not_admitsHyperbolicMetric_of_chartedSpace_one`, and `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves the Reddy (1983) and Fathi (1989) theorem that a compact homeomorphism is topological Anosov if and only if it admits a compatible hyperbolic metric. (4 declarations; Fathi 1989; Reddy 1983; Frink 1937)

**Sources**: [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Palmer 2000](https://doi.org/10.1007/978-1-4757-3210-8), *Shadowing in Dynamical Systems*; [Fathi 1989](https://doi.org/10.1007/bf02125125), *Expansiveness, hyperbolicity and Hausdorff dimension*; [Reddy 1983](https://doi.org/10.1016/0166-8641(83)90038-x), *Expansive canonical coordinates are hyperbolic*; [Frink 1937](https://doi.org/10.1090/s0002-9904-1937-06509-8), *Distance functions and the metrization problem*


### Euclidean Quotient Tori, Unimodular Toral Automorphisms, and Periodic Density

`PaperLib.Dynamics.TopologicalAnosovRigidity.HyperbolicTorus.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/HyperbolicTorus/Basic.lean) · 55 public theorems · 16 definitions · 771 lines

This module develops the $d$-dimensional Euclidean quotient torus $\mathbb{T}^d = E_d / \Lambda_d$ over the standard integer lattice $\Lambda_d \le E_d$, unimodular linear toral automorphisms $F_A$, local isometries on open balls of radius $\tau \le 1 / 4$, the canonical homeomorphism with $(\mathbb{R} / \mathbb{Z})^d$ together with universal-cover, deck-group, and fundamental-group identifications, small-orbit lifting, and dense periodic points.

**Main declarations**

- `Dynamics.euclideanIntCastHom`, `Dynamics.euclideanIntLattice`, `Dynamics.EuclideanTorus`, `Dynamics.euclideanTorusMk`: coordinatewise inclusion $\iota_d : \mathbb{Z}^d \to E_d$, the standard integer lattice $\Lambda_d$, the quotient normed additive group $\mathbb{T}^d$, and canonical projection $\pi_d : E_d \to \mathbb{T}^d$.
- `Dynamics.euclideanMatrixCLM`, `Dynamics.unimodularInvMatrix`, `Dynamics.toralEndo`, `Dynamics.euclideanLinearCLE`, `Dynamics.euclideanLinearHomeomorph`, `Dynamics.toralAuto`: linear operators $L_A$, signed adjugates $A^\sharp = (\det A)\,\mathrm{adj}(A)$, additive toral endomorphisms $\overline{F}_A$, Euclidean linear lifts $\widetilde{F}_A$, and unimodular toral automorphisms $F_A$.
- `Dynamics.dist_euclideanTorusMk_eq_of_mem_ball`, `Dynamics.bijOn_euclideanTorusMk_ball`, `Dynamics.instChartedSpaceEuclideanTorus`, `Dynamics.euclideanTorusHomeomorphUnitAddTorus`, `Dynamics.isCoveringMap_euclideanTorusMk`, `Dynamics.euclideanTorusDeckMulEquiv`, `Dynamics.euclideanTorusFundamentalGroupMulEquiv`: small-ball local isometry, manifold charts, unit-torus homeomorphism, and universal-cover/deck/fundamental-group structure.
- `Dynamics.norm_iterate_euclideanMatrixCLM_lt_of_forall_toralEndo_mem`, `Dynamics.dense_periodicPts_toralAuto`, `Dynamics.closure_periodicPts_toralAuto`: small-orbit lifting and dense periodic points of $F_A$.

**Literature-linked results**

- *theorem, exact match* — Proves the universal covering property of ℝ^d → 𝕋^d and density of rational/periodic points for unimodular toral automorphisms. (3 declarations; Katok & Hasselblatt 1995; Walters 1982; Hatcher 2002)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Brin & Stuck 2002](https://doi.org/10.1017/cbo9780511755316), *Introduction to Dynamical Systems*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*


### Euclidean Hyperbolic Integer Matrices, Two-Sided Expansivity, and Arnold's Cat Map

`PaperLib.Dynamics.TopologicalAnosovRigidity.HyperbolicTorus.Hyperbolic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/HyperbolicTorus/Hyperbolic.lean) · 40 public theorems · 7 definitions · 640 lines

This module develops Euclidean hyperbolic integer matrices $A \in M_d(\mathbb{Z})$, topological conjugacy to linear Anosov toral automorphisms, dimension bounds ($d \ge 2$), two-sided expansivity and dense periodic points for hyperbolic toral automorphisms, and explicit positive and negative witnesses in dimension $2$ via Arnold's cat map (`TauCeti.catMap`).

**Main declarations**

- `Dynamics.IsEuclideanHyperbolicMatrixWith`, `Dynamics.IsEuclideanHyperbolicMatrix`, `Dynamics.IsConjugateToLinearAnosov`, `Dynamics.isConjugateToLinearAnosov_iff_of_homeomorph`: Euclidean hyperbolic integer matrices, conjugacy to linear Anosov toral automorphisms, and conjugacy invariance.
- `Dynamics.IsEuclideanHyperbolicMatrixWith.unimodularInvMatrix`, `Dynamics.IsEuclideanHyperbolicMatrixWith.one_le_finrank_left`, `Dynamics.IsEuclideanHyperbolicMatrixWith.one_le_finrank_right`, `Dynamics.IsEuclideanHyperbolicMatrixWith.finrank_add_finrank`, `Dynamics.IsEuclideanHyperbolicMatrixWith.two_le_dim`, `Dynamics.IsEuclideanHyperbolicMatrix.two_le_dim`, `Dynamics.not_isEuclideanHyperbolicMatrix_zero`, `Dynamics.not_isEuclideanHyperbolicMatrix_one`, `Dynamics.not_isConjugateToLinearAnosov_zero`, `Dynamics.not_isConjugateToLinearAnosov_one`: inversion duality and dimension bounds $d \ge 2$.
- `Dynamics.IsEuclideanHyperbolicMatrix.isTwoSidedExpansive_toralAuto`, `Dynamics.IsConjugateToLinearAnosov.dense_periodicPts`, `Dynamics.IsConjugateToLinearAnosov.closure_periodicPts`: two-sided expansivity and dense periodic points.
- `Dynamics.catStableVec`, `Dynamics.catUnstableVec`, `Dynamics.catStableSubmodule`, `Dynamics.catUnstableSubmodule`, `Dynamics.isEuclideanHyperbolicMatrixWith_catMap`, `Dynamics.isEuclideanHyperbolicMatrix_catMap`, `Dynamics.isTwoSidedExpansive_toralAuto_catMap`, `Dynamics.isConjugateToLinearAnosov_toralAuto_catMap`, `Dynamics.not_isEuclideanHyperbolicMatrix_one_matrix_two`, `Dynamics.not_isConjugateToLinearAnosov_refl_two`: hyperbolicity and two-sided expansivity of Arnold's cat map `TauCeti.catMap`, alongside negative witnesses in dimension $2$.

**Literature-linked results**

- *theorem, exact match* — Proves dimension lower bounds d ≥ 2, two-sided expansivity and periodic-point density for hyperbolic toral automorphisms, and hyperbolicity of Arnold's cat map. (5 declarations; Katok & Hasselblatt 1995; Franks 1969; Arnold 1989)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Brin & Stuck 2002](https://doi.org/10.1017/cbo9780511755316), *Introduction to Dynamical Systems*; [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Franks 1969](https://doi.org/10.1090/s0002-9947-1969-0253352-7), *Anosov Diffeomorphisms on Tori*


### Proper Invariant Unstable-Saturated Laminations and One-Sided Fixed Points

`PaperLib.Dynamics.TopologicalAnosovRigidity.InvariantLamination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/InvariantLamination.lean) · 5 public theorems · 0 definitions · 1,346 lines

This module establishes the first half of unstable-leaf orbit density (Link A, Steps A1–A2) on the universal cover `E` of a codimension-one topological Anosov homeomorphism:

- `Dynamics.closure_unstableSaturated`: the closure of any `W^u`-saturated set is `W^u`-saturated.
- `Dynamics.mem_unstableSet_of_posRay_disjoint_of_dist_lt`: two `< r₀`-close points in a `W^u`-saturated set `Λ` whose positive stable rays avoid `Λ` lie on the same unstable leaf.
- `Dynamics.exists_proper_invariant_unstableSaturated_of_not_dense`: if the `Γ`-orbit of an unstable leaf `W^u(z₀)` is not dense, the closing lemma yields a proper closed nonempty `Γ`-invariant `W^u`-saturated set `Λ` invariant under an orientation-preserving iterate `F^m`.
- `Dynamics.exists_boundary_stable_gap`: every proper closed nonempty `W^u`-saturated set admits a maximal open complementary stable interval `(a₀, b₀)` (in either the positive or negative `LeafLt` direction).
- `Dynamics.exists_fixedPt_posRay_disjoint_of_boundary_gap`: transporting a positive stable gap backward under `F^{-m}` and closing up produces a lifted periodic point `p₁ ∈ Λ` fixed by an orientation- and `Λ`-preserving map `H₁ = g₁ • F^{k₁}` (`k₁ > 0`, `g₁ ∈ Γ`) whose entire open positive stable ray `W^s_+(p₁)` is disjoint from `Λ`.

**Public declarations** (extracted from source; the module docstring lists none)

`closure_unstableSaturated`, `mem_unstableSet_of_posRay_disjoint_of_dist_lt`, `exists_proper_invariant_unstableSaturated_of_not_dense`, `exists_boundary_stable_gap`, `exists_fixedPt_posRay_disjoint_of_boundary_gap`

**Literature-linked results**

- *theorem, exact match* — Proves Newhouse-Hiraide construction of a proper closed deck-invariant W^u-lamination and a boundary fixed point with lamination-disjoint positive stable ray when deck orbits fail to be dense. (5 declarations; Newhouse 1970; Hiraide 2001)

**Sources**: [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*; [Newhouse 1970](https://doi.org/10.2307/2373372), *On Codimension One Anosov Diffeomorphisms*; [Hiraide 2001](https://doi.org/10.1017/s0143385701001390), *A simple proof of the Franks–Newhouse theorem on codimension-one Anosov diffeomorphisms*


### Plaque Uniqueness and Trivial Local Unstable Holonomy

`PaperLib.Dynamics.TopologicalAnosovRigidity.LeafHolonomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/LeafHolonomy.lean) · 9 public theorems · 0 definitions · 743 lines

This module establishes the Stage 2C local foliation and holonomy results on the universal cover:

1. **Local plaque characterization**: inside any `(1, u)` local product chart `h`, membership in `localUnstableSet` / `localStableSet` is equivalent to equality of `chartCoordS` / `chartCoordU`, and equality of `chartCoordS` is chart-independent on chart overlaps.
2. **Trivial local `W^u`-holonomy**: because every global unstable leaf `(W^u(f, x), τ_u)` is homeomorphic to `ℝ^u` (hence simply connected / contractible), any closed chain of local `W^u`-plaques in `(1, u)` local product charts has trivial local transverse holonomy — ruling out the limit holonomy cycles produced by `GridFoliation.exists_limit_holonomy_cycle`.

**Public declarations** (extracted from source; the module docstring lists none)

`not_exists_nontrivial_local_unstable_holonomy`

**Literature-linked results**

- *theorem, close match* — Proves local plaque coordinate characterizations and triviality of local holonomy along Euclidean unstable leaves. (3 declarations; Haefliger 1958; Newhouse 1970; Hiraide 2001)

**Sources**: [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*; [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Haefliger 1958](https://doi.org/10.1007/bf02564582), *Structures feuilletées et cohomologie à valeur dans un faisceau de groupoïdes*; [Newhouse 1970](https://doi.org/10.2307/2373372), *On Codimension One Anosov Diffeomorphisms*; [Hiraide 2001](https://doi.org/10.1017/s0143385701001390), *A simple proof of the Franks–Newhouse theorem on codimension-one Anosov diffeomorphisms*


### Unstable-Leaf Half-Space Separation, Leaf Order, and Global Intersection under Hausdorffness

`PaperLib.Dynamics.TopologicalAnosovRigidity.LeafOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/LeafOrder.lean) · 18 public theorems · 3 definitions · 1,363 lines

Establishes half-space separation `E \ W^u(f, y) = V_-(y) ⊔ V_+(y)` for every unstable leaf in a simply connected locally path-connected metric space `E` carrying positively oriented `(1, u)` local product charts with exponential contraction, derives connectedness of each half-space, the strict leaf partial order `LeafLt`, and uniform metric separation `r₀ ≤ dist a b` for incomparable leaves.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_unstableSet_halfSpaces`, `unstableHalfPos`, `unstableHalfNeg`, `LeafLt`, `unstableHalfSpaces_spec`, `unstableHalfSpaces_eq_of_mem_unstableSet`, `unstableHalfSpaces_saturated`, `unstableHalfSpaces_subset_of_leafLt`, `leafLt_trans`, `leafLt_asymm`, `leafLt_of_mem_unstableSet`, `leafLt_of_chartCoordS_lt`, `mem_unstableSet_or_leafLt_of_dist_lt`, `leafLt_of_positively_oriented_stableSet_homeomorph`, `leafLt_iff_mem_unstableHalfPos_of_t2`

**Literature-linked results**

- *theorem, close match* — Establishes two-component separation E \ W^u(f, y) = V_-(y) ⊔ V_+(y), strict partial-order properties of LeafLt, and characterization under leaf-space Hausdorffness. (4 declarations; Newhouse 1970; Hiraide 2001; Haefliger 1958)

**Sources**: [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*; [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Newhouse 1970](https://doi.org/10.2307/2373372), *On Codimension One Anosov Diffeomorphisms*; [Hiraide 2001](https://doi.org/10.1017/s0143385701001390), *A simple proof of the Franks–Newhouse theorem on codimension-one Anosov diffeomorphisms*; [Haefliger 1958](https://doi.org/10.1007/bf02564582), *Structures feuilletées et cohomologie à valeur dans un faisceau de groupoïdes*


### Leaf Quotient, Orientation-Preserving Deck Group, and Global Intersection under Hausdorffness

`PaperLib.Dynamics.TopologicalAnosovRigidity.LeafQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/LeafQuotient.lean) · 12 public theorems · 0 definitions · 1,451 lines

Establishes the orientation-preserving deck subgroup `Γ⁺ ≤ deck P` of index at most `2`, cocompactness of `Γ⁺` on the universal cover `E`, existence of periodic points from two-sided expansivity and shadowing on compact `M`, fixed points in `H`-invariant unstable leaves via backward contraction, and the reduction from Hausdorffness of the unstable leaf space `E / W^u(F)` to global intersection `∀ x y : E, (W^s(F, x) ∩ W^u(F, y)).Nonempty`.

**Public declarations** (extracted from source; the module docstring lists none)

`leafPreserving_halfSpaces_dichotomy`, `leafPreserving_leafLt_dichotomy`, `deck_preserves_stableSet_and_unstableSet`, `zpow_preserves_stableSet_and_unstableSet`, `exists_orientationPreservingDeck_subgroup`, `exists_deck_smul_eq`, `exists_compact_fundamental_domain`, `exists_periodicPt_of_expansive_shadowing`, `exists_fixedPt_in_unstableSet_of_map_mem`, `exists_lifted_periodic_orientationPreserving`, `leafLt_trichotomy_of_t2`, `isOpen_unstableSaturation_stableSet`

**Literature-linked results**

- *theorem, close match* — Establishes the index-≤ 2 orientation-preserving deck subgroup Γ⁺, cocompact fundamental domains, lifted periodic points, and linear order trichotomy on Hausdorff leaf quotients. (5 declarations; Newhouse 1970; Hiraide 2001; Bowen 1975)

**Sources**: [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*; [Newhouse 1970](https://doi.org/10.2307/2373372), *On Codimension One Anosov Diffeomorphisms*; [Hiraide 2001](https://doi.org/10.1017/s0143385701001390), *A simple proof of the Franks–Newhouse theorem on codimension-one Anosov diffeomorphisms*; [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*


### Single-Intersection Theorem, Closedness, and Subspace Leaf Topology

`PaperLib.Dynamics.TopologicalAnosovRigidity.LeafSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/LeafSeparation.lean) · 7 public theorems · 0 definitions · 1,282 lines

Derives the fundamental geometric consequences of `not_exists_posTransverse_loop`:

- `subsingleton_stableSet_inter_unstableSet`: every stable leaf meets every unstable leaf in at most one point.
- `unstableSet_inter_range_chart_eq_plaque` and `stableSet_inter_range_chart_eq_plaque`: single- plaque cutout in every local product chart.
- `isClosed_unstableSet` and `isClosed_stableSet`: every leaf is closed in `E`.
- `exists_positively_oriented_stableSet_homeomorph_real` and `exists_unstableSet_homeomorph_euclideanSpace`: the intrinsic leaf topology agrees with the subspace topology inherited from `E`.

**Public declarations** (extracted from source; the module docstring lists none)

`subsingleton_stableSet_inter_unstableSet`, `unstableSet_inter_range_chart_eq_plaque`, `stableSet_inter_range_chart_eq_plaque`, `isClosed_unstableSet`, `isClosed_stableSet`, `exists_positively_oriented_stableSet_homeomorph_real`, `exists_unstableSet_homeomorph_euclideanSpace`

**Literature-linked results**

- *theorem, exact match* — Deduces from absence of transverse loops that stable and unstable leaves meet in at most one point, cut every local product chart in a single plaque, and are closed Euclidean subspaces. (7 declarations; Newhouse 1970; Franks 1970; Hiraide 2001)

**Sources**: [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*; [Newhouse 1970](https://doi.org/10.2307/2373372), *On Codimension One Anosov Diffeomorphisms*; [Franks 1970](https://doi.org/10.1090/pspum/014/0271990), *Anosov diffeomorphisms*; [Hiraide 2001](https://doi.org/10.1017/s0143385701001390), *A simple proof of the Franks–Newhouse theorem on codimension-one Anosov diffeomorphisms*


### Global Leaf Intersection from Hausdorff Unstable Leaf Space

`PaperLib.Dynamics.TopologicalAnosovRigidity.LeafTranslation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/LeafTranslation.lean) · 1 public theorems · 0 definitions · 1,370 lines

This module completes the proof of `global_leaf_intersection_of_t2`: whenever the unstable leaf space `E / W^u(F)` of the lifted codimension-one Anosov homeomorphism `F : E ≃ₜ E` is Hausdorff (`ht2`), every global stable leaf intersects every global unstable leaf: `∀ x y : E, (stableSet F x ∩ unstableSet F y).Nonempty`.

**Public declarations** (extracted from source; the module docstring lists none)

`global_leaf_intersection_of_t2`

**Literature-linked results**

- *theorem, exact match* — Proves that Hausdorffness of the unstable leaf space E / W^u(F) implies global intersection of every stable leaf with every unstable leaf. (1 declaration; Newhouse 1970; Franks 1970; Hiraide 2001)

**Sources**: [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*; [Newhouse 1970](https://doi.org/10.2307/2373372), *On Codimension One Anosov Diffeomorphisms*; [Franks 1970](https://doi.org/10.1090/pspum/014/0271990), *Anosov diffeomorphisms*; [Hiraide 2001](https://doi.org/10.1017/s0143385701001390), *A simple proof of the Franks–Newhouse theorem on codimension-one Anosov diffeomorphisms*


### Impossibility of Positively Transverse Loops

`PaperLib.Dynamics.TopologicalAnosovRigidity.LeafTransversality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/LeafTransversality.lean) · 1 public theorems · 2 definitions · 980 lines

Proves `not_exists_posTransverse_loop`: in a simply connected metric space carrying a globally positively oriented `(1, u)` local product atlas with uniform local exponential contraction along `W^u`, no continuous loop can be everywhere locally strictly increasing in `chartCoordS`.

**Public declarations** (extracted from source; the module docstring lists none)

`not_exists_posTransverse_loop`

**Literature-linked results**

- *theorem, exact match* — Proves the topological Haefliger theorem that a simply connected metric space with a positively oriented (1, u) local product atlas and uniform W^u contraction admits no closed positively transverse loop. (1 declaration; Haefliger 1958; Newhouse 1970; Hiraide 2001)

**Sources**: [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*; [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Haefliger 1958](https://doi.org/10.1007/bf02564582), *Structures feuilletées et cohomologie à valeur dans un faisceau de groupoïdes*; [Newhouse 1970](https://doi.org/10.2307/2373372), *On Codimension One Anosov Diffeomorphisms*; [Hiraide 2001](https://doi.org/10.1017/s0143385701001390), *A simple proof of the Franks–Newhouse theorem on codimension-one Anosov diffeomorphisms*


### Pointwise and Uniform Local Product Structure: Definitions and Uniformization

`PaperLib.Dynamics.TopologicalAnosovRigidity.LocalProduct.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/LocalProduct/Basic.lean) · 44 public theorems · 9 definitions · 732 lines

This module develops pointwise and uniform local product structure for homeomorphisms of metric spaces, the local-product regular and singular loci, the Euclidean linear hyperbolic model, unconditional two-sided expansivity from uniform local product charts, compact chart uniformization, and Bowen–Walters promotions to canonical coordinates, two-sided shadowing, and the topological Anosov property.

**Main declarations**

- `Dynamics.HasLocalProductAt`, `Dynamics.localProductLocus`, `Dynamics.localProductIndexLocus`, `Dynamics.localProductRegularLocus`, `Dynamics.localProductSingularSet`: pointwise local product structure of split `(r, u)` and the index, regular, and singular loci in dimension `n`.
- `Dynamics.HasUniformLocalProductSplit`, `Dynamics.HasUniformLocalProductIndex`, `Dynamics.HasUniformLocalProduct`, `Dynamics.linearHyperbolicModel`: uniform local product predicates and the Euclidean linear hyperbolic model `(a, b) ↦ ((1 / 2) • a, 2 • b)`.
- `Dynamics.isTwoSidedExpansiveWith_of_forall_isLocalProductChart`, `Dynamics.HasUniformLocalProductSplit.isTwoSidedExpansive`, `Dynamics.IsTwoSidedExpansiveWith.hasUniformLocalProductSplit_of_charts`, `Dynamics.IsTwoSidedExpansiveWith.hasUniformLocalProductSplit_iff_exists_charts`, `Dynamics.IsTwoSidedExpansiveWith.hasUniformLocalProductSplit_tfae`, `Dynamics.IsTwoSidedExpansive.hasUniformLocalProductSplit_iff_localProductLocus_eq_univ`: unconditional two-sided expansivity and compact equivalences for uniform local product structure.
- `Dynamics.HasUniformLocalProductSplit.hasCanonicalCoordinates`, `Dynamics.HasUniformLocalProductSplit.hasTwoSidedShadowing`, `Dynamics.HasUniformLocalProductSplit.isTopologicalAnosov`, `Dynamics.HasUniformLocalProductIndex.hasUniformLocalProduct`, `Dynamics.HasUniformLocalProduct.isTopologicalAnosov`: promotions from uniform local product structure to canonical coordinates, two-sided shadowing, and topological Anosov homeomorphisms.

**Literature-linked results**

- *theorem, exact match* — Proves two-sided expansivity, compact chart uniformization, canonical coordinates, two-sided shadowing, and promotion to the topological Anosov property. (5 declarations; Aoki & Hiraide 1994; Bowen 1975)

**Sources**: [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Smale 1967](https://doi.org/10.1090/s0002-9904-1967-11798-1), *Differentiable dynamical systems*


### Linear Hyperbolic Model, Compact Conjugacy Invariance, Index Constancy, and Vacuity

`PaperLib.Dynamics.TopologicalAnosovRigidity.LocalProduct.IndexConstancy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/LocalProduct/IndexConstancy.lean) · 21 public theorems · 0 definitions · 709 lines

This module establishes the dynamics and uniform local product structure of the Euclidean linear hyperbolic model, the connected-identity non-tautology witness, compact topological conjugacy invariance of pointwise and uniform local product structure, openness of local-product loci, Brouwer index uniqueness via invariance of domain, clopen index constancy on compact connected spaces, and boundary-index vacuity on nonempty compact metric spaces.

**Main declarations**

- `Dynamics.linearHyperbolicModel_zpow_natCast`, `Dynamics.linearHyperbolicModel_zpow_neg_natCast`, `Dynamics.exists_isLocalProductChart_linearHyperbolicModel`, `Dynamics.hasUniformLocalProductSplit_linearHyperbolicModel`, `Dynamics.not_hasUniformLocalProductSplit_refl`: Euclidean linear hyperbolic model realization and connected-identity negative witness.
- `Dynamics.hasLocalProductAt_iff_of_homeomorph_compactSpace`, `Dynamics.image_localProductLocus_of_homeomorph_compactSpace`, `Dynamics.hasUniformLocalProductSplit_iff_of_homeomorph_compactSpace`, `Dynamics.hasUniformLocalProductIndex_iff_of_homeomorph_compactSpace`, `Dynamics.hasUniformLocalProduct_iff_of_homeomorph_compactSpace`: compact topological conjugacy invariance of pointwise and uniform local product structure.
- `Dynamics.isOpen_localProductLocus`, `Dynamics.isOpen_localProductIndexLocus`, `Dynamics.isOpen_localProductRegularLocus`, `Dynamics.isClosed_localProductSingularSet`, `Dynamics.IsTwoSidedExpansive.eq_of_mem_localProductIndexLocus`, `Dynamics.IsTwoSidedExpansive.hasUniformLocalProduct_iff_localProductSingularSet_eq_empty`, `Dynamics.HasUniformLocalProduct.exists_hasUniformLocalProductIndex_of_connectedSpace`, `Dynamics.not_hasUniformLocalProductSplit_zero_left`, `Dynamics.not_hasUniformLocalProductSplit_zero_right`, `Dynamics.not_hasUniformLocalProductIndex_zero`, `Dynamics.not_hasUniformLocalProductIndex_self`: openness, Brouwer index uniqueness, singular-set criterion, connected index constancy, and boundary-index vacuity.

**Literature-linked results**

- *theorem, exact match* — Proves openness of index loci, Brouwer invariance-of-domain uniqueness and connected constancy of the local-product index, and vacuity of boundary indices 0 and d. (6 declarations; Aoki & Hiraide 1994; Dold 1995; Smale 1967)

**Sources**: [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Dold 1995](https://doi.org/10.1007/978-3-642-67821-9), *Lectures on Algebraic Topology*; [Smale 1967](https://doi.org/10.1090/s0002-9904-1967-11798-1), *Differentiable dynamical systems*


### Morton Brown's Monotone Open-Cell Union Theorem and Universal-Cover Rigidity Invariants

`PaperLib.Dynamics.TopologicalAnosovRigidity.MonotoneCellUnion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/MonotoneCellUnion.lean) · 66 public theorems · 12 definitions · 1,117 lines

This module develops compactly supported piecewise-radial engulfing homeomorphisms on real normed spaces, proves Morton Brown's 1961 theorem that any topological space exhausted by a countable monotone sequence of open subsets homeomorphic to $d$-dimensional Euclidean space is itself homeomorphic to $d$-dimensional Euclidean space, and establishes universal-cover, deck-monodromy, Euclidean-dimension, and free-abelian fundamental-group invariants for topological spaces.

**Main declarations**

- `Homeomorph.radialTwoZone`, `Homeomorph.radialThreeZone`: compactly supported two-zone radial scaling and three-zone annular compression self-homeomorphisms of a real normed space $E$.
- `TopologicalSpace.homeomorphEuclideanOfMonotoneOpenUnion`, `TopologicalSpace.nonempty_homeomorph_euclideanSpace_of_monotone_isOpen_iUnion`, `TopologicalSpace.nonempty_homeomorph_euclideanSpace_of_monotone_subspace_iUnion`: Morton Brown's monotone open-cell union theorem in ambient and subspace formulations.
- `TopologicalSpace.IsUniversalCoveringMap`, `TopologicalSpace.AdmitsContractibleUniversalCover`, `TopologicalSpace.AdmitsEuclideanUniversalCover`, `TopologicalSpace.HasFreeAbelianFundamentalGroup`: universal covering maps, contractible and $n$-dimensional Euclidean universal-cover predicates, and rank-$n$ free abelian fundamental groups.
- `TopologicalSpace.IsUniversalCoveringMap.surjective`, `TopologicalSpace.IsUniversalCoveringMap.isRegular`, `TopologicalSpace.IsUniversalCoveringMap.isQuotientCoveringMap`, `TopologicalSpace.IsUniversalCoveringMap.deckMulEquivFundamentalGroup`, `TopologicalSpace.IsUniversalCoveringMap.deckMulEquivFundamentalGroup_eq_fromPath`, `TopologicalSpace.IsUniversalCoveringMap.hasFreeAbelianFundamentalGroup_iff`, `TopologicalSpace.IsUniversalCoveringMap.exists_homeomorph_comp_eq`, `TopologicalSpace.AdmitsContractibleUniversalCover.pathConnectedSpace`, `TopologicalSpace.AdmitsContractibleUniversalCover.locallyPathConnectedSpace`, `TopologicalSpace.AdmitsEuclideanUniversalCover.pathConnectedSpace`, `TopologicalSpace.AdmitsEuclideanUniversalCover.locallyPathConnectedSpace`, `TopologicalSpace.HasFreeAbelianFundamentalGroup.pathConnectedSpace`, `TopologicalSpace.AdmitsEuclideanUniversalCover.eq_of_admitsEuclideanUniversalCover`, `Homeomorph.admitsContractibleUniversalCover_iff`, `Homeomorph.admitsEuclideanUniversalCover_iff`, `Homeomorph.hasFreeAbelianFundamentalGroup_iff`, `TopologicalSpace.eq_of_pi_int_addEquiv`, `TopologicalSpace.eq_of_multiplicative_pi_int_mulEquiv`, `TopologicalSpace.HasFreeAbelianFundamentalGroup.eq_of_hasFreeAbelianFundamentalGroup`: regularity, quotient-covering presentation, deck monodromy isomorphism, universal-cover uniqueness, base-space connectedness projections, homeomorphism invariance across universes, Brouwer dimension uniqueness, and free-abelian rank uniqueness, together with concrete `[Nontrivial]` positive and negative witnesses on `AddCircle (1 : ℝ)`, `EuclideanSpace ℝ (Fin d)`, `unitInterval`, and `Bool`.

**Literature-linked results**

- *theorem, exact match* — Proves Morton Brown's (1961) theorem that a countable monotone union of open n-cells is homeomorphic to ℝ^n, together with universal-cover invariance properties. (4 declarations; Brown 1961; Hatcher 2002)

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; Munkres 2000, *Topology*; [Brown 1961](https://doi.org/10.1090/s0002-9939-1961-0126835-6), *The Monotone Union of Open n-Cells is an Open n-Cell*


### Toral Universal-Cover Descent, Codimension-One Predicates, and Low-Dimensional Rigidity

`PaperLib.Dynamics.TopologicalAnosovRigidity.Rigidity.Descent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/Rigidity/Descent.lean) · 44 public theorems · 2 definitions · 730 lines

This module establishes the unconditional, (under standard Lean axioms) descent of uniform local product structure, canonical coordinates, two-sided shadowing, and the topological Anosov property from Euclidean hyperbolic linear lifts $\widetilde{F}_A$ on $E_d$ to unimodular hyperbolic toral automorphisms $F_A$ on $\mathbb{T}^d$ and their topological conjugates; defines codimension-one uniform local product structure and codimension-one global-product covers with unconditional positive, negative, and nontrivial witnesses; and proves unconditional zero-dimensional toral rigidity and one-dimensional Franks–Manning–Hiraide classification.

**Main declarations**

- `Dynamics.isUniversalCoveringMap_euclideanTorusMk`, `Dynamics.admitsEuclideanUniversalCover_euclideanTorus`, `Dynamics.admitsContractibleUniversalCover_euclideanTorus`, `Dynamics.hasFreeAbelianFundamentalGroup_euclideanTorus`, `Dynamics.admitsEuclideanUniversalCover_unitAddTorus`, `Dynamics.admitsContractibleUniversalCover_unitAddTorus`, `Dynamics.hasFreeAbelianFundamentalGroup_unitAddTorus`: universal-cover and fundamental-group invariants of `EuclideanTorus d` and `UnitAddTorus (Fin d)`.
- `Dynamics.IsEuclideanHyperbolicMatrixWith.exists_centered_isLocalProductChart_toralAuto`, `Dynamics.IsEuclideanHyperbolicMatrixWith.hasUniformLocalProductSplit_toralAuto`, `Dynamics.IsEuclideanHyperbolicMatrixWith.hasUniformLocalProductIndex_toralAuto`, `Dynamics.IsEuclideanHyperbolicMatrix.hasUniformLocalProduct_toralAuto`, `Dynamics.IsEuclideanHyperbolicMatrix.hasCanonicalCoordinates_toralAuto`, `Dynamics.IsEuclideanHyperbolicMatrix.hasTwoSidedShadowing_toralAuto`, `Dynamics.IsEuclideanHyperbolicMatrix.isTopologicalAnosov_toralAuto`, `Dynamics.IsConjugateToLinearAnosov.admitsEuclideanUniversalCover`, `Dynamics.IsConjugateToLinearAnosov.hasFreeAbelianFundamentalGroup`, `Dynamics.IsConjugateToLinearAnosov.hasUniformLocalProduct`, `Dynamics.IsConjugateToLinearAnosov.isTopologicalAnosov`: descent of uniform local product structure and topological Anosov properties to hyperbolic toral automorphisms and conjugates.
- `Dynamics.HasCodimensionOneUniformLocalProduct`, `Dynamics.AdmitsCodimensionOneGlobalProductCover`: codimension-one uniform local product and global-product cover predicates with unconditional positive, negative, and nontrivial witnesses.
- `Dynamics.subsingleton_of_chartedSpace_zero`, `Dynamics.nonempty_homeomorph_euclideanTorus_zero`, `Dynamics.not_isTwoSidedExpansive_of_homeomorph_euclideanTorus_one`, `Dynamics.not_isTopologicalAnosov_of_homeomorph_euclideanTorus_one`, `Dynamics.isTopologicalAnosov_iff_isConjugateToLinearAnosov_one`: unconditional zero-dimensional toral rigidity and one-dimensional Franks–Manning–Hiraide classification.

**Literature-linked results**

- *theorem, exact match* — Proves descent of uniform local product structure, shadowing, and topological Anosov properties to hyperbolic toral automorphisms together with 0D and 1D toral base cases. (4 declarations; Franks 1969; Newhouse 1970; Aoki & Hiraide 1994; Jakobsen & Utz 1960)

**Sources**: [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Franks 1970](https://doi.org/10.1090/pspum/014/0271990), *Anosov diffeomorphisms*; [Newhouse 1970](https://doi.org/10.2307/2373372), *On Codimension One Anosov Diffeomorphisms*; [Franks 1969](https://doi.org/10.1090/s0002-9947-1969-0253352-7), *Anosov Diffeomorphisms on Tori*; [Jakobsen & Utz 1960](https://doi.org/10.2140/pjm.1960.10.1319), *The non-existence of expansive homeomorphisms on a closed 2-cell*


### Stable and Unstable Sets, Local Product Charts, and Uniform Plaque Contraction

`PaperLib.Dynamics.TopologicalAnosovRigidity.Shadowing.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/Shadowing/Basic.lean) · 38 public theorems · 5 definitions · 384 lines

This module develops global and local stable and unstable sets, Euclidean local product charts, and compact uniform plaque contraction for two-sided expansive homeomorphisms.

**Main declarations**

- `Dynamics.stableSet`, `Dynamics.unstableSet`, `Dynamics.localStableSet`, `Dynamics.localUnstableSet`, `Dynamics.IsLocalProductChart`: global and `ε`-local stable/unstable sets and Euclidean local product charts of `f : X ≃ₜ X`.
- `Dynamics.unstableSet_eq_stableSet_symm`, `Dynamics.stableSet_eq_of_mem`, `Dynamics.zpow_mem_stableSet_zpow_iff`, `Dynamics.localUnstableSet_eq_localStableSet_symm`, `Dynamics.IsLocalProductChart.symm`: symmetry, equivalence-relation, and iterate-invariance properties of global and local plaques and local product charts.
- `Dynamics.IsTwoSidedExpansiveWith.eq_of_mem_localStableSet_inter_localUnstableSet`, `Dynamics.IsTwoSidedExpansiveWith.subsingleton_localStableSet_inter_localUnstableSet`, `Dynamics.IsTwoSidedExpansiveWith.exists_dist_lt_of_forall_abs_le`, `Dynamics.IsTwoSidedExpansiveWith.exists_uniform_plaque_contraction`, `Dynamics.IsTwoSidedExpansiveWith.localStableSet_subset_stableSet`, `Dynamics.IsTwoSidedExpansiveWith.localUnstableSet_subset_unstableSet`: unique local plaque intersection, finite-window separation, uniform plaque contraction, and inclusion of local plaques into global stable/unstable sets on compact spaces.

**Literature-linked results**

- *theorem, exact match* — Proves subsingleton local plaque intersection and uniform plaque contraction promoting ε-local stable/unstable sets into global stable/unstable leaves on compact spaces. (5 declarations; Bowen 1975; Aoki & Hiraide 1994)

**Sources**: [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*; [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Palmer 2000](https://doi.org/10.1007/978-1-4757-3210-8), *Shadowing in Dynamical Systems*


### Two-Sided Shadowing, Canonical Coordinates, Bowen–Walters Theorem, and Shift Witnesses

`PaperLib.Dynamics.TopologicalAnosovRigidity.Shadowing.BowenWalters` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/Shadowing/BowenWalters.lean) · 34 public theorems · 5 definitions · 686 lines

This module develops two-sided pseudo-orbits and shadowing, canonical coordinates, the Bowen–Walters equivalence between shadowing and canonical coordinates under two-sided expansivity on compact spaces, topological Anosov homeomorphisms with their symmetries and conjugacy/power invariances, and symbolic shift and connected-identity witnesses.

**Main declarations**

- `Dynamics.IsTwoSidedPseudoOrbit`, `Dynamics.TwoSidedShadows`, `Dynamics.HasTwoSidedShadowing`, `Dynamics.HasCanonicalCoordinates`: two-sided pseudo-orbits, shadowing, and canonical coordinates.
- `Dynamics.hasTwoSidedShadowing_symm_iff`, `Dynamics.hasTwoSidedShadowing_pow_iff_of_compactSpace`, `Dynamics.hasTwoSidedShadowing_iff_of_homeomorph_compactSpace`, `Dynamics.hasCanonicalCoordinates_symm_iff`, `Dynamics.HasTwoSidedShadowing.hasCanonicalCoordinates`, `Dynamics.IsTwoSidedExpansive.hasTwoSidedShadowing_iff_hasCanonicalCoordinates`: symmetries, power and conjugacy invariances, and the Bowen–Walters equivalence.
- `Dynamics.IsTopologicalAnosov`, `Dynamics.isTopologicalAnosov_symm_iff`, `Dynamics.isTopologicalAnosov_iff_hasCanonicalCoordinates`, `Dynamics.isTopologicalAnosov_tfae`, `Dynamics.isTopologicalAnosov_pow_iff_of_compactSpace`, `Dynamics.isTopologicalAnosov_iff_of_homeomorph_compactSpace`: topological Anosov homeomorphisms and their characterizations and invariances.
- `Dynamics.hasTwoSidedShadowing_twoSidedShift`, `Dynamics.isTopologicalAnosov_twoSidedShift`, `Dynamics.not_isTwoSidedExpansive_refl`, `Dynamics.not_isTopologicalAnosov_refl`, `Dynamics.exists_nontrivial_isTopologicalAnosov`, `Dynamics.exists_nontrivial_not_isTopologicalAnosov`: bilateral full-shift realization and nontrivial positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves equivalence between two-sided shadowing and canonical coordinates under two-sided expansivity on compact spaces, iterate-power invariance, and symbolic shift realization. (4 declarations; Bowen 1975; Aoki & Hiraide 1994; Bowen & Walters 1972)

**Sources**: [Palmer 2000](https://doi.org/10.1007/978-1-4757-3210-8), *Shadowing in Dynamical Systems*; [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*; [Bowen & Walters 1972](https://doi.org/10.1016/0022-0396(72)90013-7), *Expansive one-parameter flows*


### Jacobi's One-Manifold Non-Expansivity Theorem

`PaperLib.Dynamics.TopologicalAnosovRigidity.Shadowing.OneManifold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/Shadowing/OneManifold.lean) · 2 public theorems · 0 definitions · 439 lines

This module proves Jacobi's theorem prohibiting two-sided expansive homeomorphisms and topological Anosov homeomorphisms on nonempty compact metric topological `1`-manifolds without boundary.

**Main declarations**

- `Dynamics.not_isTwoSidedExpansive_of_chartedSpace_one`: a nonempty compact metric topological `1`-manifold without boundary admits no two-sided expansive homeomorphism.
- `Dynamics.not_isTopologicalAnosov_of_chartedSpace_one`: no homeomorphism of a nonempty compact metric topological `1`-manifold without boundary is topological Anosov.

**Literature-linked results**

- *theorem, exact match* — Proves Jacobi's theorem that no nonempty compact boundaryless topological 1-manifold admits a two-sided expansive or topological Anosov homeomorphism. (2 declarations; Jakobsen & Utz 1960; O'Brien & Reddy 1965; Aoki & Hiraide 1994)

**Sources**: [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Jakobsen & Utz 1960](https://doi.org/10.2140/pjm.1960.10.1319), *The non-existence of expansive homeomorphisms on a closed 2-cell*; [O'Brien & Reddy 1965](https://doi.org/10.1215/s0012-7094-65-03267-9), *The existence of expansive homeomorphisms on manifolds*


### Stable-Segment Tubes and Orientation-Flipping Tools

`PaperLib.Dynamics.TopologicalAnosovRigidity.StableTube` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/StableTube.lean) · 11 public theorems · 1 definitions · 1,141 lines

This module provides geometric utilities on the universal cover `E` of a codimension-one topological Anosov homeomorphism:

- `Dynamics.flipPosCharts` and `Dynamics.leafLt_flipPosCharts_iff`: flipping the `ℝ¹` stable coordinate of positively oriented local product charts reverses `LeafLt` while preserving all chart axioms.
- `Dynamics.exists_stableSegment_tube`: builds a continuous local-product tube `Φ(y, t)` around any compact stable segment `[a, b]` (`LeafLt a b`) whose slices `Φ(y, t)` lie in `W^u(Φ(0, t))` and `W^s(Φ(y, 0))` and sweep out the exact closed stable segment `[Φ(y, 0), Φ(y, 1)]`.
- `Dynamics.isOpen_stableSaturation_unstableSet` and `Dynamics.isOpen_unstableSaturation_posRay`: openness of saturations of leaves and open half-leaves.
- `Dynamics.tendsto_stableSet_of_fixedPt`, `Dynamics.tendsto_unstableSet_of_fixedPt`, and `Dynamics.exists_invariant_component_punctured_unstableSet`: dynamical contraction and invariant connected component of a punctured unstable leaf `W^u(p) \ {p}` (`1 ≤ u`).

**Public declarations** (extracted from source; the module docstring lists none)

`flipPosCharts`, `leafLt_flipPosCharts_iff`, `exists_stableSegment_tube`, `isOpen_stableSaturation_unstableSet`, `isOpen_unstableSaturation_posRay`, `tendsto_stableSet_of_fixedPt`, `tendsto_unstableSet_of_fixedPt`, `exists_invariant_component_punctured_unstableSet`

**Literature-linked results**

- *theorem, close match* — Constructs compact stable-segment product tubes, proves openness of W^s/W^u saturations, and extracts iterate-invariant components of punctured unstable leaves. (4 declarations; Newhouse 1970; Hiraide 2001)

**Sources**: [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*; [Newhouse 1970](https://doi.org/10.2307/2373372), *On Codimension One Anosov Diffeomorphisms*; [Hiraide 2001](https://doi.org/10.1017/s0143385701001390), *A simple proof of the Franks–Newhouse theorem on codimension-one Anosov diffeomorphisms*


### Injectivity of the Franks Semiconjugacy and Toral Topological Anosov Classification

`PaperLib.Dynamics.TopologicalAnosovRigidity.ToralConjugacy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/ToralConjugacy.lean) · 4 public theorems · 0 definitions · 535 lines

This module completes the proof of the Franks–Manning–Hiraide classification theorem for toral topological Anosov homeomorphisms:

1. Using periodic shadowing and injectivity on periodic points, any two points in the same fiber of the semiconjugacy `h_g` approach each other arbitrarily closely along both positive and negative iterates of `g`.
2. Splicing two orbits through the fixed point `p₀` with dense stable and unstable manifolds `W^s(g, p₀)` and `W^u(g, p₀)` proves `Function.Injective h_g`.
3. Descending via uniqueness of bounded-displacement semiconjugacies from the finite-cover iterate `g = fHat ^ (2 * k₀)` to `fHat` and then to `f` yields a topological conjugacy `e : 𝕋^n ≃ₜ 𝕋^n` between `f` and `F_A`.
4. Transferring along any homeomorphism `M ≃ₜ 𝕋^n` establishes `Dynamics.franks_manning_hiraide_toral_anosov_proof`.

**Main declarations**

- `Dynamics.exists_pos_zpow_dist_lt_of_semiconj_eq`: forward fiber-closeness via periodic shadowing.
- `Dynamics.injective_of_semiconj_dense_leaves`: injectivity of a semiconjugacy with periodic injectivity and dense stable/unstable manifolds at a fixed point.
- `Dynamics.isConjugateToLinearAnosov_of_isTopologicalAnosov_torus`: classification on `EuclideanTorus n` (`1 ≤ n`).
- `Dynamics.franks_manning_hiraide_toral_anosov_proof`: full Franks–Manning–Hiraide theorem on compact metric spaces homeomorphic to `EuclideanTorus n` (`1 ≤ n`).

**Literature-linked results**

- *theorem, exact match* — Proves injectivity of the Franks semiconjugacy via periodic shadowing and dense leaves, completing the proof of the Franks-Manning-Hiraide toral topological Anosov classification theorem. (4 declarations; Franks 1969; Franks 1970; Manning 1974; Hiraide 1989)

**Sources**: [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Franks 1969](https://doi.org/10.1090/s0002-9947-1969-0253352-7), *Anosov Diffeomorphisms on Tori*; [Franks 1970](https://doi.org/10.1090/pspum/014/0271990), *Anosov diffeomorphisms*; [Manning 1974](https://doi.org/10.2307/2373551), *There are No New Anosov Diffeomorphisms on Tori*; [Hiraide 1989](https://doi.org/10.2969/jmsj/04130357), *Expansive homeomorphisms with the pseudo-orbit tracing property of n-tori*


### Toral and Euclidean Homological Orientations, Degree, and Local Index

`PaperLib.Dynamics.TopologicalAnosovRigidity.ToralDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/ToralDegree.lean) · 20 public theorems · 8 definitions · 1,399 lines

This module constructs canonical homological orientations on `EuclideanTorus n` and `EuclideanSpace ℝ (Fin n)` for `1 ≤ n`, establishes that the degree of `toralEndo M` equals `M.det`, proves local-index lifting, composition, homotopy invariance, local-surjectivity (open-ball covering from nonzero local index), and global surjectivity for bounded perturbations of invertible linear maps.

**Public declarations** (extracted from source; the module docstring lists none)

`stdOrientation`, `euclideanOrientationSucc`, `euclideanOrientation`, `torusOrientationSucc`, `torusOrientation`, `isOpenEmbedding_euclideanTorusMk_ball`, `torusOrientation_comap_ball`, `degree_toralEndo_eq_det`, `localIndex_comp_of_isolated`, `localIndex_comp_homeomorph_left`, `localIndex_comp_homeomorph_right`, `localIndex_addRight_comp`, `localIndex_comp_addRight`, `localIndex_toral_eq_lift`, `sum_localIndex_sub_eq_det`, `localIndex_toralSub_eq_liftSub`, `localIndex_eq_of_isolated_homotopy`, `localIndex_eq_of_boundary_homotopy`, `exists_ball_subset_image_of_localIndex_ne_zero`, `exists_preimage_of_bounded_sub_linear`, `surjective_of_bounded_displacement_equivariant`

**Literature-linked results**

- *theorem, exact match* — Proves deg(toralEndo M) = det M, local-index homotopy/additivity formulas, and surjectivity of bounded-displacement equivariant Euclidean maps. (5 declarations; Dold 1995; Hatcher 2002; Hiraide 1989)

**Sources**: [Dold 1995](https://doi.org/10.1007/978-3-642-67821-9), *Lectures on Algebraic Topology*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Hiraide 1989](https://doi.org/10.2969/jmsj/04130357), *Expansive homeomorphisms with the pseudo-orbit tracing property of n-tori*


### Real Hyperbolic Splitting and Conjugacy Transfer

`PaperLib.Dynamics.TopologicalAnosovRigidity.ToralHyperbolicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/ToralHyperbolicity.lean) · 2 public theorems · 1 definitions · 995 lines

This module proves that any unimodular integer matrix `A` (`n ≥ 1`) with no complex eigenvalue of modulus `1` satisfies `IsEuclideanHyperbolicMatrix A`, via irreducible real factorization, Bézout complementarity, and telescoping contraction on complexified generalized eigenspaces. It also transfers hyperbolicity from a power `B ^ m` back to a rationally conjugate matrix `A` (`A * P = P * B`, `P.det ≠ 0`).

**Public declarations** (extracted from source; the module docstring lists none)

`isEuclideanHyperbolicMatrix_of_no_unit_circle_eigenvalue`, `isEuclideanHyperbolicMatrix_of_conj_pow`

**Literature-linked results**

- *theorem, exact match* — Proves that every unimodular integer matrix without unit-circle eigenvalues admits a real Euclidean hyperbolic splitting and transfers hyperbolicity across rationally conjugate matrix powers. (2 declarations; Franks 1969; Hiraide 1989; Katok & Hasselblatt 1995)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Franks 1969](https://doi.org/10.1090/s0002-9947-1969-0253352-7), *Anosov Diffeomorphisms on Tori*; [Hiraide 1989](https://doi.org/10.2969/jmsj/04130357), *Expansive homeomorphisms with the pseudo-orbit tracing property of n-tori*


### Fixed-Point Index Formula and Matrix Hyperbolicity for Toral Topological Anosov Maps

`PaperLib.Dynamics.TopologicalAnosovRigidity.ToralIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/ToralIndex.lean) · 4 public theorems · 0 definitions · 1,151 lines

Using the unit-valued swap index `D.swapIndex hn` (`(D.swapIndex hn) ^ 2 = 1`) from `ToralSwapIndex` and the positive unstable orientation scalars on the index-`≤ 2` orientation sublattice cover from `ToralOrient`, this file establishes:

1. A uniform positive lower bound `m₀ > 0` for `‖D.swapMap p z‖` on `sphere p D.r₀`.
2. Identification of the local index of the bracket-shearing map `φ(z) = D.br (ψ (D.br z p)) (D.br p z)` at a fixed point `ψ p = p` with `unstableScalar D hψ` via Künneth factorization (`localIndex_eq_unstableScalar_of_prodMap`).
3. Uniform constancy of the fixed-point index `localIndex (id - h) p = D.swapIndex hn` for sufficiently large iterates `M ≥ N₀` with positive unstable scalar (`ToralLocalBracket.exists_threshold_localIndex_sub_eq_swapIndex`).
4. The exact periodic-point count `Nat.card (Fix (g ^ m)) = |(1 - C ^ m).det|` on an even iterate of the orientation sublattice cover, and hence hyperbolicity `IsEuclideanHyperbolicMatrix A` of the induced matrix `A ∈ GL(n, ℤ)` of any topological Anosov toral homeomorphism.

**Public declarations** (extracted from source; the module docstring lists none)

`ToralLocalBracket.exists_pos_norm_swapMap_sphere`, `ToralLocalBracket.exists_threshold_localIndex_sub_eq_swapIndex`, `exists_cover_pow_card_fixedPoints_eq_abs_det`, `isEuclideanHyperbolicMatrix_of_isTopologicalAnosov`

**Literature-linked results**

- *theorem, exact match* — Proves constancy of fixed-point indices on the orientation cover, deduces |Fix(g^m)| = |det(I - C^m)|, and concludes hyperbolicity of the induced homology matrix A. (4 declarations; Hiraide 1989; Aoki & Hiraide 1994)

**Sources**: [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Dold 1995](https://doi.org/10.1007/978-3-642-67821-9), *Lectures on Algebraic Topology*; [Hiraide 1989](https://doi.org/10.2969/jmsj/04130357), *Expansive homeomorphisms with the pseudo-orbit tracing property of n-tori*


### Relative Künneth, rational local homology, and compact connected restriction

`PaperLib.Dynamics.TopologicalAnosovRigidity.ToralKunneth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/ToralKunneth.lean) · 18 public theorems · 20 definitions · 1,490 lines

This module supplies the algebraic-topology toolkit needed to orient unstable plaques of a toral topological Anosov homeomorphism and compute fixed-point indices:

1. **Two-pair relative cubical Eilenberg–Zilber and Künneth over `ℚ`**: for open subspaces `A ⊆ X` and `B ⊆ Y`, a natural isomorphism `⨁_{p+q=n} H_p(X, A; ℚ) ⊗_ℚ H_q(Y, B; ℚ) ≅ H_n(X × Y, A × Y ∪ X × B; ℚ)`.
2. **Algebraic Künneth concentration**: if `⨁_{p+q=k} V_p ⊗_ℚ W_q` vanishes for `k ≠ n` and is 1-dimensional for `k = n`, then there exist unique `d_u + d_s = n` with `V_{d_u}` and `W_{d_s}` 1-dimensional and all other degrees zero; moreover tensoring with `W_{d_s}` reflects isomorphisms and preserves scalar endomorphisms.
3. **Integral-to-rational change of coefficients**: natural isomorphism `ℚ ⊗_ℤ H_n(X, A; ℤ) ≅ H_n(X, A; ℚ)` via exact extension of scalars, showing that a local self-map of Euclidean space acts on `H_n(U, U \ {x}; ℚ)` by its integer local index.
4. **Compact connected local homology on `ℝ^n`**: for any nonempty compact connected subset `K ⊆ ℝ^n` and `x ∈ K`, the restriction `H_n(ℝ^n, ℝ^n \ K; ℚ) ⟶ H_n(ℝ^n, ℝ^n \ {x}; ℚ)` is an isomorphism.

**Public declarations** (extracted from source; the module docstring lists none)

`topPairProdRight`, `topPairProdRightMap`, `shortExact_tensorRightShortComplex_cubicalChainComplexShortComplex`, `cubicalCrossProductRelLeft`, `whiskerRight_π_cubicalCrossProductRelLeft`, `cubicalCrossProductRelLeft_naturality`, `prodOpenPair`, `prodOpenPairMap`, `cubicalCrossProductRelPair`, `cubicalCrossProductRelPair_naturality`, `quasiIso_cubicalCrossProductRelPair`, `singularHomologyKunnethRelPair`, `singularHomologyKunnethRelPair_hom_naturality`, `tensorObjConcentratedIso`, `existsUnique_dims_of_kunneth_concentrated`, `isoRatOfFinrankOne`, `isIso_of_isIso_whiskerRight_finrank_one`, `existsUnique_scalar_of_finrank_one`, `eq_smul_id_iff_whiskerRight`, `extendIntRat`, `topPairSingularHomologyExtendIntRatIso`, `topPairSingularHomologyExtendIntRatIso_hom_naturality`, `localHomologyMap_rat_eq_localIndex_smul`, `isIso_localHomologyRestriction_of_isCompact_isConnected`

**Literature-linked results**

- *theorem, close match* — Proves the relative Künneth quasi-isomorphism, dimension concentration for product factors, local-index scalar identification, and local homology trivialization over compact connected subsets. (4 declarations; Dold 1995; Hatcher 2002; Hiraide 1989)

**Sources**: [Dold 1995](https://doi.org/10.1007/978-3-642-67821-9), *Lectures on Algebraic Topology*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Hiraide 1989](https://doi.org/10.2969/jmsj/04130357), *Expansive homeomorphisms with the pseudo-orbit tracing property of n-tori*


### Dense Linear Leaves, Recurrence, and Dense Stable/Unstable Manifolds

`PaperLib.Dynamics.TopologicalAnosovRigidity.ToralLeaves` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/ToralLeaves.lean) · 4 public theorems · 1 definitions · 1,079 lines

This module proves that the stable and unstable eigenspaces `Fs, Fu` of a Euclidean hyperbolic integer matrix project densely onto `𝕋^n`, develops `ω`-limit recurrence via Zorn's lemma, and shows that the distinguished fixed point `p₀ ∈ Fix(g)` over `0` of the finite-cover iterate `g` has dense stable and unstable manifolds `W^s(g, p₀)` and `W^u(g, p₀)`.

**Main declarations**

- `Dynamics.dense_euclideanTorusMk_image_Fu`, `Dynamics.dense_euclideanTorusMk_image_Fs`: density of the projections of `Fu` and `Fs` in `𝕋^n`.
- `Dynamics.unstableSet_subset_closure_periodicPts_of_subset_closure_stableSet`: periodic-shadowing splicing showing `W^u(g, p₀) ⊆ closure (Per(g))`.
- `Dynamics.exists_toralSemiconj_periodic_and_dense_leaves`: full semiconjugacy package on the finite-cover iterate `g` with periodic injectivity and dense stable/unstable manifolds at `p₀`.

**Literature-linked results**

- *theorem, exact match* — Proves density of projected stable and unstable linear eigenspaces on 𝕋^n and density of W^s(g, p₀) and W^u(g, p₀) on the finite orientation cover. (4 declarations; Franks 1969; Franks 1970; Hiraide 1989)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Franks 1969](https://doi.org/10.1090/s0002-9947-1969-0253352-7), *Anosov Diffeomorphisms on Tori*; [Franks 1970](https://doi.org/10.1090/pspum/014/0271990), *Anosov diffeomorphisms*; [Hiraide 1989](https://doi.org/10.2969/jmsj/04130357), *Expansive homeomorphisms with the pseudo-orbit tracing property of n-tori*


### Universal-Cover Lifts, Lifted Canonical Coordinates, and Orientation Covers

`PaperLib.Dynamics.TopologicalAnosovRigidity.ToralLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/ToralLift.lean) · 18 public theorems · 1 definitions · 1,351 lines

This module develops the universal-cover infrastructure on `EuclideanTorus n` needed for the Franks–Manning–Hiraide classification theorem:

1. Unique lifting of continuous maps and homeomorphisms of `EuclideanTorus n` to `EuclideanSpace ℝ (Fin n)`, extraction of the induced integer matrix `M ∈ M_n(ℤ)` (with `|det A| = 1` for homeomorphisms), bounded displacement from `euclideanMatrixCLM M`, uniform continuity, and homotopy to `toralEndo M`.
2. Lifting of two-sided expansivity, two-sided shadowing, uniform plaque contraction, finite-window separation, and a uniformly continuous, lattice-equivariant local bracket `[·, ·]` to `ℝ^n`.
3. Explicit index-1-or-2 sublattice covers associated to any `A`-invariant homomorphism `σ : (Fin n → ℤ) →+ ZMod 2`, producing an explicit matrix `P` with `det P ∈ {1, 2}` and a lifted topological Anosov homeomorphism `fHat : EuclideanTorus n ≃ₜ EuclideanTorus n` with matrix `B` satisfying `A * P = P * B`.

**Main declarations**

- `Dynamics.existsUnique_toralMap_lift`, `Dynamics.existsUnique_toralLift_matrix`, `Dynamics.exists_toralHomeomorph_lift`, `Dynamics.toralLift_zpow_semiconj`, `Dynamics.toralLift_symm_equivariant`, `Dynamics.toralLift_pow_equivariant`, `Dynamics.toralLift_bounded_displacement`, `Dynamics.toralLift_uniformContinuous`, `Dynamics.toralMap_homotopic_toralEndo`.
- `Dynamics.isTwoSidedExpansiveWith_toralLift`, `Dynamics.hasTwoSidedShadowing_toralLift`, `Dynamics.exists_dist_lt_of_forall_abs_le_toralLift`, `Dynamics.exists_uniform_plaque_contraction_toralLift`, `Dynamics.exists_toralBracket`.
- `Dynamics.exists_index_le_two_sublattice_matrix`, `Dynamics.exists_sublattice_cover_toralAnosov`.

**Literature-linked results**

- *theorem, exact match* — Proves unique universal-cover lifting, bounded displacement from the induced integer matrix A, lifted expansivity/shadowing/brackets, and index-≤ 2 sublattice cover descent. (7 declarations; Franks 1969; Manning 1974; Hiraide 1989; Aoki & Hiraide 1994)

**Sources**: [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Franks 1969](https://doi.org/10.1090/s0002-9947-1969-0253352-7), *Anosov Diffeomorphisms on Tori*; [Manning 1974](https://doi.org/10.2307/2373551), *There are No New Anosov Diffeomorphisms on Tori*; [Hiraide 1989](https://doi.org/10.2969/jmsj/04130357), *Expansive homeomorphisms with the pseudo-orbit tracing property of n-tori*


### Unstable Orientation Scalars and Orientation Double Cover

`PaperLib.Dynamics.TopologicalAnosovRigidity.ToralOrient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/ToralOrient.lean) · 32 public theorems · 5 definitions · 1,355 lines

For bracket-intertwining homeomorphisms `ψ : ℝ^n ≃ₜ ℝ^n` between `ToralLocalBracket` structures:

1. Constructs the canonical induced unstable local homology isomorphism `inducedUnstableIso hψ x : D₁.uFiber x ≅ D₂.uFiber (ψ x)` and proves its functoriality and commutativity with `localTransport` and `globalTriv`.
2. Defines the multiplicative nonzero rational scalar `unstableScalar D hψ : ℚ` of any self-intertwining homeomorphism `ψ` and proves its conjugacy invariance (`unstableScalar_conj`).
3. Constructs the `A`-invariant orientation character `orientHom : (Fin n → ℤ) →+ ZMod 2` and proves that on the index-`≤ 2` orientation sublattice cover `fHat`, every deck translation acts with strictly positive unstable scalar.

**Public declarations** (extracted from source; the module docstring lists none)

`IsBracketIntertwining`, `isBracketIntertwining_addRight`, `isBracketIntertwining_fLift`, `isBracketIntertwining_of_linear_conj`, `inducedUnstableIsoDeg`, `inducedUnstableIso`, `inducedUnstableIso_natural_localTransport`, `inducedUnstableIso_natural_globalTriv`, `unstableScalar`, `unstableScalar_spec`, `unstableScalar_eq_iff`, `unstableScalar_apply_at`, `inducedUnstableIso_hom_eq_unstableScalar_smul_of_fixed`, `unstableScalar_ne_zero`, `unstableScalar_refl`, `unstableScalar_congr`, `unstableScalar_trans`, `unstableScalar_symm`, `unstableScalar_zpow`, `unstableScalar_even_zpow_pos`, `unstableScalar_conj`, `ToralLocalBracket.orientHom`, `ToralLocalBracket.orientHom_mulVec`, `unstableScalar_pos_of_sublattice_cover`

**Literature-linked results**

- *theorem, exact match* — Proves multiplicativity of unstable orientation scalars and positivity after passing to an even iterate on the orientation sublattice cover. (5 declarations; Hiraide 1989; Aoki & Hiraide 1994)

**Sources**: [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Dold 1995](https://doi.org/10.1007/978-3-642-67821-9), *Lectures on Algebraic Topology*; [Hiraide 1989](https://doi.org/10.2969/jmsj/04130357), *Expansive homeomorphisms with the pseudo-orbit tracing property of n-tori*


### Unstable Plaque Local Homology and Uniform Dimensions

`PaperLib.Dynamics.TopologicalAnosovRigidity.ToralPlaque` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/ToralPlaque.lean) · 29 public theorems · 16 definitions · 1,099 lines

For a topological Anosov homeomorphism `f : 𝕋^n ≃ₜ 𝕋^n` lifted to `fLift : ℝ^n ≃ₜ ℝ^n`, this module constructs the local plaque geometry and rational local homology foundations needed for the Franks–Manning–Hiraide fixed-point index computation:

1. **Nested bracket data (`ToralLocalBracket`)**: packages a canonical lifted bracket `br` with four nested uniform radii `r₀ ≤ rHol ≤ rMax ≤ ηDom`, absorption identities, continuity, and uniform plaque contraction.
2. **Product charts, holonomies, and product local Künneth**: open product charts `plaqueU x r × plaqueS x r ≃ₜ prodNbhd x r`, open holonomy embeddings `holU`, and natural relative Künneth isomorphisms on closed product subsets.
3. **Uniform plaque dimensions and compact connected restriction**: via Künneth concentration against `H_*(ℝ^n, ℝ^n \ {x}; ℚ)`, establishes uniform `dimU + dimS = n` with 1-dimensional rational local homology `uFiber x` and `sFiber x`, and proves compact connected restriction is an isomorphism on unstable plaques.

**Public declarations** (extracted from source; the module docstring lists none)

`ToralLocalBracket`, `exists_toralBracketData`, `ToralLocalBracket.br_left_absorb`, `ToralLocalBracket.br_right_absorb`, `ToralLocalBracket.br_reconstruct`, `ToralLocalBracket.continuousOn_br`, `ToralLocalBracket.exists_uniform_plaque_contraction`, `ToralLocalBracket.plaqueU`, `ToralLocalBracket.plaqueS`, `ToralLocalBracket.prodNbhd`, `ToralLocalBracket.prodChart`, `ToralLocalBracket.prodEmbed`, `ToralLocalBracket.plaqueUIncl`, `ToralLocalBracket.holU`, `prodOpenPairComplIso`, `localHomologyKunnethIso`, `localHomologyKunnethIso_hom_naturality`, `localHomologyKunnethIso_hom_restriction`, `localHomologySetEqIso`, `ToralLocalBracket.pointKunnethIso`, `ToralLocalBracket.existsUnique_point_dims`, `ToralLocalBracket.dimU`, `ToralLocalBracket.dimS`, `ToralLocalBracket.uFiber`, `ToralLocalBracket.sFiber`, `ToralLocalBracket.uniform_plaque_dims`, `ToralLocalBracket.isIso_localHomologyRestriction_plaqueU`

**Literature-linked results**

- *theorem, exact match* — Proves Künneth concentration of rational plaque local homology in complementary uniform dimensions dimU + dimS = n with 1-dimensional fibers. (5 declarations; Hiraide 1989; Aoki & Hiraide 1994; Dold 1995)

**Sources**: [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Dold 1995](https://doi.org/10.1007/978-3-642-67821-9), *Lectures on Algebraic Topology*; [Hiraide 1989](https://doi.org/10.2969/jmsj/04130357), *Expansive homeomorphisms with the pseudo-orbit tracing property of n-tori*


### Toral Anosov Semiconjugacy and Singleton Periodic Fibers

`PaperLib.Dynamics.TopologicalAnosovRigidity.ToralSemiconj` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/ToralSemiconj.lean) · 16 public theorems · 0 definitions · 1,270 lines

This module constructs the canonical Franks semiconjugacy `h : 𝕋^n → 𝕋^n` from a toral topological Anosov homeomorphism `f : 𝕋^n ≃ₜ 𝕋^n` to its induced hyperbolic toral automorphism `F_A`, establishes uniqueness of bounded-displacement semiconjugacy lifts and compatibility with the local bracket, and proves exact fixed-point counting for `F_C^m`, periodic lift surjectivity, and singleton fibers over periodic points.

**Main declarations**

- `Dynamics.exists_toralSemiconj`: Neumann-series construction of the continuous semiconjugacy `h : 𝕋^n → 𝕋^n` with bounded-displacement `ℤ^n`-equivariant lift `hLift : ℝ^n → ℝ^n`.
- `Dynamics.eq_of_bounded_displacement_semiconj`: uniqueness of bounded-displacement lifts semiconjugating `fLift` to `L_A`.
- `Dynamics.semiconj_br_eq`: compatibility of a bounded-displacement semiconjugacy lift with the canonical local bracket.
- `Dynamics.exists_fixedPoint_shadowing_periodic`: periodic shadowing helper yielding a periodic point of period `r` shadowing any `r`-periodic pseudo-orbit.
- `Dynamics.card_fixedPoints_toralAuto_eq_abs_det`: exact fixed-point cardinality `#Fix(F_C^m) = |det(I - C^m)|` for hyperbolic `C`.
- `Dynamics.exists_fixedPoint_lift_over_periodic`: surjectivity on periodic points with exact lift matching under `hLift`.
- `Dynamics.eq_of_semiconj_eq_periodic`: singleton fibers over periodic points for a continuous semiconjugacy injective on all periodic point sets.

**Literature-linked results**

- *theorem, exact match* — Constructs the unique bounded-displacement Franks semiconjugacy h : 𝕋^n → 𝕋^n to F_A, proves |Fix(F_C^m)| = |det(I - C^m)|, and establishes bijectivity of h_g on periodic points. (5 declarations; Franks 1969; Franks 1970; Manning 1974; Hiraide 1989)

**Sources**: [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Franks 1969](https://doi.org/10.1090/s0002-9947-1969-0253352-7), *Anosov Diffeomorphisms on Tori*; [Franks 1970](https://doi.org/10.1090/pspum/014/0271990), *Anosov diffeomorphisms*; [Manning 1974](https://doi.org/10.2307/2373551), *There are No New Anosov Diffeomorphisms on Tori*; [Hiraide 1989](https://doi.org/10.2969/jmsj/04130357), *Expansive homeomorphisms with the pseudo-orbit tracing property of n-tori*


### Periodic-Orbit Counting, Torsion Density, and Spectrum Absence on the Unit Circle

`PaperLib.Dynamics.TopologicalAnosovRigidity.ToralSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/ToralSpectrum.lean) · 7 public theorems · 0 definitions · 1,356 lines

This module establishes the algebraic and dynamical core of Franks–Manning–Hiraide hyperbolicity:

1. **Shadowing counts** (`ShadowingCounts`): for any topological Anosov homeomorphism `g` on a nonempty compact metric space, `Fix(g^m)` is finite for every `m ≥ 1`, nonempty for some `p ≥ 1`, and satisfies the supermultiplicative bound `N_m ^ r ≤ K ^ r * N_{r * m}`.
2. **Torsion density** (`TorsionDensity`): in the closure of the cyclic subgroup generated by a vector of unit-modulus non-roots-of-unity on the complex torus, there exists a torsion point with no coordinate equal to `1`.
3. **Determinant-eigenvalue formula and no unit-circle eigenvalues** (`DetEigenvaluesAndNoUnitCircle`): `|(1 - C^m).det| = ∏ ‖1 - μ^m‖` over complex characteristic roots `μ`, and supermultiplicativity of `|(1 - C^m).det|` forces `‖μ‖ ≠ 1` for every root `μ`.

**Public declarations** (extracted from source; the module docstring lists none)

`finite_fixedPoints_pow_of_isTopologicalAnosov`, `exists_fixedPoint_pow_of_isTopologicalAnosov`, `exists_supermultiplicative_fixedPoints_of_isTopologicalAnosov`, `exists_torsion_approx_in_toralClosure`, `matrix_charpoly_map`, `abs_det_one_sub_pow_eq_prod_roots`, `no_unit_circle_eigenvalue_of_supermultiplicative_det`

**Literature-linked results**

- *theorem, exact match* — Proves finiteness and supermultiplicativity of |Fix(g^m)| under expansivity and shadowing and rules out unit-circle eigenvalues via Kronecker toral torsion approximation. (4 declarations; Hiraide 1989; Manning 1974; Aoki & Hiraide 1994)

**Sources**: [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Hiraide 1989](https://doi.org/10.2969/jmsj/04130357), *Expansive homeomorphisms with the pseudo-orbit tracing property of n-tori*; [Manning 1974](https://doi.org/10.2307/2373551), *There are No New Anosov Diffeomorphisms on Tori*


### The Swap Map Index of a Toral Local Bracket

`PaperLib.Dynamics.TopologicalAnosovRigidity.ToralSwapIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/ToralSwapIndex.lean) · 13 public theorems · 3 definitions · 684 lines

Flags: 1 formalization caveat

For any `D : ToralLocalBracket f fLift A` on `ℝ^n` (`1 ≤ n`), we define:

1. `clampBall p r`: radial projection of `ℝ^n` onto `Metric.closedBall p r`.
2. `D.swapMap p`: the clamped bracket-swap map `z ↦ [p, c(z)] - [c(z), p]`, which vanishes on `closedBall p D.r₀` only at `p`.
3. `D.swapIndex hn`: the integer local index of `D.swapMap 0` at `0`, shown to equal the local index of `D.swapMap p` at every `p : ℝ^n` via a global shift homotopy.
4. `D.swapIndex_sq`: `(D.swapIndex hn) ^ 2 = 1`, proved via the involutive product-swap homeomorphism `Σ` on `W × W` (`W ≅ U₀ × S₀`) and the product Thom pair isomorphism.

**Public declarations** (extracted from source; the module docstring lists none)

`clampBall`, `ToralLocalBracket.swapMap`, `ToralLocalBracket.localIndex_swapMap_eq`, `ToralLocalBracket.swapIndex`, `localIndex_restrict_opens_of_isolated`, `ToralLocalBracket.swapIndex_sq`

**Literature-linked results**

- *theorem, close match* — Proves isolation of zeros of swapMap, translation constancy of its local index across ℝ^n, and the unit-square identity (swapIndex)^2 = 1. (3 declarations; Hiraide 1989; Aoki & Hiraide 1994; Dold 1995)

**Sources**: [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Dold 1995](https://doi.org/10.1007/978-3-642-67821-9), *Lectures on Algebraic Topology*; [Hiraide 1989](https://doi.org/10.2969/jmsj/04130357), *Expansive homeomorphisms with the pseudo-orbit tracing property of n-tori*


### Flat Unstable Local Homology Trivialization

`PaperLib.Dynamics.TopologicalAnosovRigidity.ToralTriv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/ToralTriv.lean) · 12 public theorems · 7 definitions · 1,070 lines

Constructs the canonical local transport `localTransport hxy : D.uFiber x ≅ D.uFiber y` on unstable plaques of a toral topological Anosov homeomorphism, proves the triangle identity `localTransport hxy ≪≫ localTransport hyz = localTransport hxz`, and builds the global flat trivialization `globalTriv x : D.uFiber 0 ≅ D.uFiber x` over `ℝ^n`.

**Public declarations** (extracted from source; the module docstring lists none)

`ToralLocalBracket.projPlaqueU`, `ToralLocalBracket.plaqueCompareIso`, `ToralLocalBracket.localTransport`, `ToralLocalBracket.localTransport_trans`, `ToralLocalBracket.chainTransport`, `ToralLocalBracket.radialSteps`, `ToralLocalBracket.radialTransport`, `ToralLocalBracket.globalTriv`, `ToralLocalBracket.globalTriv_comp_localTransport`

**Literature-linked results**

- *theorem, close match* — Proves the flat cocycle triangle identity localTransport hxy ≪≫ localTransport hyz = localTransport hxz and compatibility of globalTriv with local transport. (4 declarations; Hiraide 1989; Aoki & Hiraide 1994)

**Sources**: [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Dold 1995](https://doi.org/10.1007/978-3-642-67821-9), *Lectures on Algebraic Topology*; [Hiraide 1989](https://doi.org/10.2969/jmsj/04130357), *Expansive homeomorphisms with the pseudo-orbit tracing property of n-tori*


### Density of Deck Orbits of Unstable Leaves

`PaperLib.Dynamics.TopologicalAnosovRigidity.UnstableLeafDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TopologicalAnosovRigidity/UnstableLeafDensity.lean) · 3 public theorems · 0 definitions · 1,213 lines

This module completes the proof of unstable-leaf orbit density (Link A, Steps A3–A4) on the universal cover `E` of a codimension-one topological Anosov homeomorphism:

- `Dynamics.posRay_disjoint_locus_eq_singleton`: inside the unstable leaf `W^u(p₁)` of a one-sided fixed point `p₁ ∈ Λ`, the locus of points whose positive stable ray avoids `Λ` is reduced to `{p₁}`.
- `Dynamics.not_exists_fixedPt_posRay_disjoint`: no lifted periodic point `p₁ ∈ Λ` can have its entire open positive stable ray disjoint from a closed `Γ`- and `H₁`-invariant `W^u`-saturated set `Λ` (for `1 ≤ u`).
- `Dynamics.dense_deck_orbit_unstableSet`: for every `z₀ : E`, the `Γ`-orbit of `W^u(F, z₀)` is dense in `E`.

**Public declarations** (extracted from source; the module docstring lists none)

`posRay_disjoint_locus_eq_singleton`, `not_exists_fixedPt_posRay_disjoint`, `dense_deck_orbit_unstableSet`

**Literature-linked results**

- *theorem, exact match* — Eliminates one-sided boundary fixed points via unstable expansion on W^u(p₁) \ {p₁} and concludes density of the deck-group orbit of every unstable leaf on the universal cover. (3 declarations; Newhouse 1970; Hiraide 2001; Aoki & Hiraide 1994)

**Sources**: [Aoki & Hiraide 1994](https://openalex.org/W585139544), *Topological Theory of Dynamical Systems: Recent Advances*; [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*; [Newhouse 1970](https://doi.org/10.2307/2373372), *On Codimension One Anosov Diffeomorphisms*; [Hiraide 2001](https://doi.org/10.1017/s0143385701001390), *A simple proof of the Franks–Newhouse theorem on codimension-one Anosov diffeomorphisms*


