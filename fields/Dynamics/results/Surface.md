# Surface

Area `PaperLib.Dynamics.Surface` of DeepMind's PaperLib: 39 modules, 2,044 public theorems, 556 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BranchedCatCover/Basic` | 67 | Explicit Branched Double Cover of the 2-Torus and Lifted Pseudo-Anosov Homeomorphism |
| `BranchedCatCover/Dynamics` | 7 | Hyperbolic Periodic Points and 4-Prong Singular Set of the Branched Cat Cover |
| `CatEigenfoliation` | 51 | Arnold's Cat Map Eigencoordinates, Eigenfoliations, and Lifted Transverse Measures |
| `CoverRamification` | 74 | Covering Ramification Data, Subdivision Affine Lifts, and Quotient Hodge Bundles |
| `CoveringHomology` | 53 | Covering Pushforward, Transfer Pullback, and Symplectic Holonomy Splitting |
| `GeometricOrigami/Basic` | 32 | Quadrangulation Ribbon Graph and Equilateral Surface Realization of Origamis |
| `GeometricOrigami/Complement` | 22 | Surface Classification and Open-Disc Vertex Decomposition of Origamis |
| `GeometricOrigami/CoreCurves` | 14 | Cylinder Core Curves, Circle Parametrizations, and Transverse Bicollars on Origamis |
| `GeometricOrigami/Intersection` | 22 | Essentiality, Exact Geometric Intersection Numbers, and Single-Cylinder Origami Witnesses |
| `GeometricOrigami/Neighborhood` | 14 | Thickened Regular Core Neighborhood of Origamis |
| `GeometricOrigami/SquareMap` | 15 | Unit-Square Parametrization and Canonical Circle Projections of Origamis |
| `IntersectionForm` | 20 | Algebraic Intersection Form and Cellular Poincaré Duality of Origamis |
| `IntervalExchange` | 72 | Interval Exchange Transformations and First-Return Subinterval Induction |
| `KeaneMinimality` | 24 | Keane's Minimality Theorem for Interval Exchange Transformations |
| `KontsevichZorich` | 23 | Kontsevich–Zorich Lifted Zero-Holonomy Submodules and Covering-Tower Isotropic Subspaces |
| `MeasuredFoliation` | 55 | Measured Foliations, Pushforward Functoriality, and Minimal Kronecker Foliations |
| `NovikovSection/Basic` | 152 | Novikov Planar Sections on the 3-Torus: Lifts, Homology Rank, Foliations, and Regimes |
| `NovikovSection/HeegaardGenus` | 58 | Morse Homology and Genus of Heegaard Level Surfaces on the Three-Torus |
| `NovikovSection/PlanarLeafType` | 42 | Canonical Planar Leaf Discs and Electron/Hole Leaf Types |
| `NovikovSection/SchwarzPGeometry` | 14 | Height Critical Points and Geometry of Schwarz's P-Surface |
| `NovikovSection/SkewPolyhedron` | 96 | Coxeter's `{4,6 ∣ 4}` Skew Polyhedron (`μ`-Cube) and the Levitt–Yoccoz Gasket |
| `Origami` | 96 | Combinatorial Origamis, Euler–Genus Stratum Identity, and Origami Coverings |
| `Ornithorynque` | 94 | The Ornithorynque Origami $M_4$: Automorphisms, Full Veech Group, and Zero-Holonomy Action |
| `PlanarFoliation` | 37 | Planar Coordinate, One-Prong Spine, and Four-Prong Saddle Singular Foliations |
| `PolygonGluing` | 16 | Constructive Euclidean Polygon Gluings |
| `Polysquare` | 117 | Planar Polysquare Regions, Origami Streets, Symmetries, and Boundary Gluing |
| `ProngSaddle` | 20 | General `p`-Prong Orientation-Preserving Affine Saddles, Semigroup Law, and Fixed-Point Indices |
| `PseudoAnosovIndex` | 57 | Pseudo-Anosov Prong Saddle Fixed-Point Indices, Equi-Cycle Permutations, and Pole-Free Covers |
| `Pullback` | 50 | Orbit Sub-Origamis, Pullback Origamis, and Abhyankar–Hurwitz Ramification |
| `RankTwoAut` | 67 | Special Automorphisms of the Rank-Two Free Group and Crisp--Paoluzzi Generation |
| `SchreierHomology` | 74 | Cellular Schreier Homology and First Betti Rank of Origamis |
| `SingularFoliation` | 96 | Singular Foliations, Transverse Arcs, Leaf Isotopy, and the Euler–Poincaré Formula |
| `SlitCover` | 48 | Twisted Sheet (Slit) Origami Coverings and Corner Holonomy |
| `Subdivision` | 56 | Torus Origamis and Square Subdivisions of Combinatorial Origamis |
| `SubdivisionHomology` | 53 | Subdivision Chain Maps and Symplectic Homology Isomorphism of Origamis |
| `SymplecticAction` | 47 | Symplectic Homology Representation of Combinatorial Affine Groups |
| `VeechGroup/Basic` | 63 | Combinatorial Affine Groups, Veech Groups, and Vertex Actions |
| `VeechGroup/Descent` | 41 | Subdivided Torus Affine Groups, Covering Descent, and Proper Veech Witnesses |
| `Wollmilchsau` | 85 | The Eierlegende Wollmilchsau Origami $M_3$ and Its Level-$4$ Kontsevich–Zorich Action |

### Explicit Branched Double Cover of the 2-Torus and Lifted Pseudo-Anosov Homeomorphism

`PaperLib.Dynamics.Surface.BranchedCatCover.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/BranchedCatCover/Basic.lean) · 67 public theorems · 17 definitions · 1,443 lines

This module constructs an explicit elementary model of the $2$-fold branched double cover $\Sigma \to \mathbb{T}^2$ branched over the four $2$-torsion points $P_4 \subset \mathbb{T}^2$, together with an explicit lifted hyperbolic pseudo-Anosov homeomorphism $\widetilde{B} : \Sigma \simeq_t \Sigma$ covering $B = \begin{pmatrix} 5 & 2 \\ 2 & 1 \end{pmatrix}$.

**Main declarations**

- `Dynamics.torusBranchFun`, `Dynamics.torusBranchLocus`, `Dynamics.torusBranchFun_eq_zero_iff`, `Dynamics.torusBranchLocus_eq_twoTorsion`, `Dynamics.ncard_torusBranchLocus`.
- `Dynamics.BranchedTorusSurface`, `Dynamics.branchedTorusProj`, `Dynamics.branchedOrigin`, `Dynamics.branchedTorusSwap`, `Dynamics.instCompactSpaceBranchedTorusSurface`, `Dynamics.instPathConnectedSpaceBranchedTorusSurface`, `Dynamics.instChartedSpaceBranchedTorusSurface`.
- `Dynamics.branchedShearMat₁`, `Dynamics.branchedShearMat₁_def`, `Dynamics.abs_det_branchedShearMat₁`, `Dynamics.branchedShearMat₂`, `Dynamics.branchedShearMat₂_def`, `Dynamics.abs_det_branchedShearMat₂`, `Dynamics.branchedBaseMat`, `Dynamics.isEuclideanHyperbolicMatrix_branchedBaseMat`, `Dynamics.branchedSlitLift`, `Dynamics.branchedShear₁`, `Dynamics.branchedShear₂`, `Dynamics.branchedShearMap`, `Dynamics.semiconj_branchedTorusProj_branchedShearMap`.
- `Dynamics.isTwoSidedExpansive_branchedShearMap`.

**Sources**: [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Gerber & Katok 1982](https://doi.org/10.24033/asens.1424), *Smooth models of Thurston's pseudo-Anosov maps*; [Thurston 1988](https://doi.org/10.1090/s0273-0979-1988-15685-6), *On the geometry and dynamics of diffeomorphisms of surfaces*


### Hyperbolic Periodic Points and 4-Prong Singular Set of the Branched Cat Cover

`PaperLib.Dynamics.Surface.BranchedCatCover.Dynamics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/BranchedCatCover/Dynamics.lean) · 7 public theorems · 3 definitions · 989 lines

Establishes the dynamical properties of the lifted pseudo-Anosov homeomorphism `Dynamics.branchedShearMap` on `Dynamics.BranchedTorusSurface`:

1. Every regular (`q.1.2 ≠ 0`) periodic point of `Dynamics.branchedShearMap` is a topologically hyperbolic periodic point of split `(1, 1)` (`Dynamics.IsTopHyperbolicPeriodicPtOfSplit 1 1`), hence lies in `Dynamics.topHyperbolicPeriodicPtsOfIndex 2 1 branchedShearMap`.
2. Regular index-`1` topologically hyperbolic periodic points of `Dynamics.branchedShearMap` are dense in `Dynamics.BranchedTorusSurface`, yielding density and nonemptiness of both `Dynamics.topHyperbolicPeriodicPtsOfIndex 2 1 branchedShearMap` and `Dynamics.topHyperbolicPeriodicPts 2 branchedShearMap`.
3. The distinguished $4$-prong branch point `Dynamics.branchedOrigin` fails to admit any $2$-dimensional local product structure of split `(r, 2 - r)` (`r ∈ {0, 1, 2}`), so `Dynamics.branchedOrigin` lies in `Dynamics.localProductSingularSet 2 branchedShearMap`, the singular set is nonempty, and `Dynamics.HasUniformLocalProduct 2 branchedShearMap` fails.

**Main declarations**

- `Dynamics.isTopHyperbolicPeriodicPtOfSplit_branchedShearMap_of_regular_periodic`: every regular (`q.1.2 ≠ 0`) periodic point of `Dynamics.branchedShearMap` is topologically hyperbolic of split `(1, 1)`.
- `Dynamics.dense_topHyperbolicPeriodicPtsOfIndex_branchedShearMap`: density of `Dynamics.topHyperbolicPeriodicPtsOfIndex 2 1 branchedShearMap`.
- `Dynamics.dense_topHyperbolicPeriodicPts_branchedShearMap`: density of `Dynamics.topHyperbolicPeriodicPts 2 branchedShearMap`.
- `Dynamics.nonempty_topHyperbolicPeriodicPtsOfIndex_branchedShearMap`: nonemptiness of `Dynamics.topHyperbolicPeriodicPtsOfIndex 2 1 branchedShearMap`.
- `Dynamics.mem_localProductSingularSet_origin_branchedShearMap`: `Dynamics.branchedOrigin` lies in `Dynamics.localProductSingularSet 2 branchedShearMap`.
- `Dynamics.localProductSingularSet_branchedShearMap_nonempty`: nonemptiness of `Dynamics.localProductSingularSet 2 branchedShearMap`.
- `Dynamics.not_hasUniformLocalProduct_branchedShearMap`: failure of $2$-dimensional uniform local product structure for `Dynamics.branchedShearMap`.

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Casson & Bleiler 1988](https://doi.org/10.1017/cbo9780511623912), *Automorphisms of Surfaces after Nielsen and Thurston*; [Gerber & Katok 1982](https://doi.org/10.24033/asens.1424), *Smooth models of Thurston's pseudo-Anosov maps*; [Thurston 1988](https://doi.org/10.1090/s0273-0979-1988-15685-6), *On the geometry and dynamics of diffeomorphisms of surfaces*


### Arnold's Cat Map Eigencoordinates, Eigenfoliations, and Lifted Transverse Measures

`PaperLib.Dynamics.Surface.CatEigenfoliation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/CatEigenfoliation.lean) · 51 public theorems · 12 definitions · 1,029 lines

Flags: 2 formalization caveats

This module constructs the golden-ratio eigencoordinate covering projection, stable and unstable linear eigenfoliations, quarter-turn symmetry, Arnold's cat map homeomorphism, and lifted-path variation measured eigenfoliations on the flat two-torus `UnitAddCircle × UnitAddCircle`:

1. `Dynamics.catEigenHomeomorph` and `Dynamics.catEigenCovering`: the golden-ratio eigencoordinate change `(u, v) ↦ (u - φ v, φ u + v)` (`φ = Real.goldenRatio`) and universal covering projection `π : ℝ × ℝ → UnitAddCircle × UnitAddCircle`.
2. `Dynamics.catQuarterTurn` and `Dynamics.catTorusHomeomorph`: the quarter-turn symmetry `(a, b) ↦ (-b, a)` and Arnold's cat map `(a, b) ↦ (2 a + b, a + b)` induced by the integer matrix `!![2, 1; 1, 1]`, satisfying `f_cat(π(x, y)) = π(φ⁻² x, φ² y)`.
3. `Dynamics.catStableFoliation` and `Dynamics.catUnstableFoliation`: minimal linear eigenfoliations invariant under `Dynamics.catTorusHomeomorph`.
4. `Dynamics.catStableMeasuredFoliation` and `Dynamics.catUnstableMeasuredFoliation`: lifted-path variation transverse measures `μ^s_cat, μ^u_cat` and measured eigenfoliations on `UnitAddCircle × UnitAddCircle`.

**Main declarations**

- `Dynamics.catEigenHomeomorph`, `Dynamics.catEigenCovering`, `Dynamics.catQuarterTurn`, `Dynamics.catTorusHomeomorph`: eigencoordinate homeomorphism, universal covering projection onto `UnitAddCircle × UnitAddCircle`, quarter-turn symmetry, and Arnold's cat map homeomorphism.
- `Dynamics.catStableFoliation`, `Dynamics.catUnstableFoliation`: stable and unstable minimal singular eigenfoliations on `UnitAddCircle × UnitAddCircle`.
- `Dynamics.catStableLiftVariations`, `Dynamics.catStableMeasure`, `Dynamics.catUnstableLiftVariations`, `Dynamics.catUnstableMeasure`, `Dynamics.catStableMeasuredFoliation`, `Dynamics.catUnstableMeasuredFoliation`: lifted-path variation transverse measure functionals and measured eigenfoliations on `UnitAddCircle × UnitAddCircle`.

**Sources**: [Brin & Stuck 2002](https://doi.org/10.1017/cbo9780511755316), *Introduction to Dynamical Systems*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Adler & Weiss 1970](https://doi.org/10.1090/memo/0098), *Similarity of automorphisms of the torus*


### Covering Ramification Data, Subdivision Affine Lifts, and Quotient Hodge Bundles

`PaperLib.Dynamics.Surface.CoverRamification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/CoverRamification.lean) · 74 public theorems · 23 definitions · 1,335 lines

Reusable origami covering, affine-group, and Hodge-bundle theory on top of `PaperLib.Dynamics.Surface.*` and `PaperLib.Topology.VectorBundle.Equivariant`:

1. `IsCovering.ramificationData`, affine invariance, unique-ramification fixed points, composition, Abhyankar–Hurwitz pullbacks, and slit-cover holonomy-orbit formula.
2. Torus congruence stabilizers (`CongruenceSubgroup.Gamma`).
3. Crisp–Paoluzzi two-generator `Aff` decomposition and subdivision affine lifting/descent.
4. $\mathrm{SL}(2, \mathbb{R})$-orbit quotient Hodge bundle `HodgeOrbitBundle O`, KZ flow, fiberwise symplectic form, and nontrivial invariant isotropic subbundle witnesses.

**Main declarations**

- Ramification data: `Dynamics.Origami.IsCovering.ramificationData`, `Dynamics.Origami.AffDescendsAlong.ramificationData_affVertexHom`, `Dynamics.Origami.AffDescendsAlong.affVertexHom_eq_of_unique_ramificationData`, `Dynamics.Origami.IsCovering.ramificationData_comp`, `Dynamics.Origami.ramificationData_pullbackSnd`, `Dynamics.Origami.ramificationData_pullbackBase`, `Dynamics.Origami.ramificationData_slitProj`.
- Torus congruence stabilizers: `Dynamics.Origami.torus_affDerivative_mem_Gamma_of_fix_basis`, `Dynamics.Origami.torus_affVertexHom_eq_of_mem_Gamma_of_fix_zero`.
- Subdivision affine lifting: `Dynamics.Origami.aff_eq_autToAff_mul_closure_of_lifts_cpGenAB`, `Dynamics.Origami.subdivideLiftAPerm`, `Dynamics.Origami.subdivideLiftBPerm`, `Dynamics.Origami.exists_aff_of_subdivide_aff_of_lifts_cpGenAB`.
- Quotient Hodge bundles & KZ flow: `Dynamics.Origami.HodgeOrbitBundle`, `Dynamics.Origami.kzFlow`, `Dynamics.Origami.hodgeOrbitSymplecticForm`, `Dynamics.Origami.hodgeOrbitSubbundle`, `Dynamics.Origami.IsCovering.exists_sl2R_invariant_isotropic_hodgeSubbundle`.

**Sources**: [Forster 1981](https://doi.org/10.1007/978-1-4612-5961-9), *Lectures on Riemann Surfaces*; [Miranda 1995](https://doi.org/10.1090/gsm/005), *Algebraic Curves and Riemann Surfaces*; [Forni, Matheus & Zorich 2014](https://doi.org/10.4171/cmh/325), *Zero Lyapunov exponents of the Hodge bundle*; [Schmithüsen 2004](https://doi.org/10.1080/10586458.2004.10504555), *An Algorithm for Finding the Veech Group of an Origami*; [Matheus & Yoccoz 2010](https://doi.org/10.3934/jmd.2010.4.453), *The action of the affine diffeomorphisms on the relative homology group of certain exceptionally symmetric origamis*


### Covering Pushforward, Transfer Pullback, and Symplectic Holonomy Splitting

`PaperLib.Dynamics.Surface.CoveringHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/CoveringHomology.lean) · 53 public theorems · 8 definitions · 835 lines

Building on `PaperLib.Dynamics.Surface.IntersectionForm`, this module develops the covariant homological pushforward $p_* : H_1(O_1; R) \to_R H_1(O_2; R)$ and contravariant preimage-sum transfer pullback $p^* : H_1(O_2; R) \to_R H_1(O_1; R)$ along combinatorial origami coverings $p : O_1 \to O_2$, establishes projection adjointness $\omega_{O_1}(p^*(\alpha), \beta) = \omega_{O_2}(\alpha, p_*(\beta))$ and the fiber-degree identity $p_* \circ p^* = d \cdot \mathrm{id}_{H_1(O_2; R)}$, defines the torus holonomy map $\mathrm{hol}_O : H_1(O; R) \to_R (\mathrm{Fin}\,2 \to R)$, the zero-holonomy submodule $H_1^{(0)}(O; R)$, and the standard holonomy submodule $H_1^{\mathrm{st}}(O; R)$, and proves the $\omega_O$-orthogonal symplectic direct-sum decomposition $H_1(O; K) = H_1^{\mathrm{st}}(O; K) \oplus H_1^{(0)}(O; K)$ of dimensions $2 + (2 g(O) - 2)$ over characteristic-zero fields.

**Main declarations**

- `Dynamics.Origami.chain1Pushforward`, `Dynamics.Origami.IsCovering.homologyPushforward`: chain-level and homological pushforward along an origami covering, with identity and composition functoriality.
- `Dynamics.Origami.chain1Pullback`, `Dynamics.Origami.IsCovering.homologyPullback`: preimage-sum chain and homological transfer pullback on finite square carriers, with identity and composition functoriality.
- `Dynamics.Origami.IsCovering.intersectionForm_pullback_left`, `Dynamics.Origami.IsCovering.intersectionForm_pullback_right`, `Dynamics.Origami.IsCovering.homologyPushforward_comp_homologyPullback`, `Dynamics.Origami.IsCovering.homologyPushforward_homologyPullback`, `Dynamics.Origami.IsCovering.intersectionForm_pullback_pullback`: projection adjointness and fiber-degree transfer formulas.
- `Dynamics.Origami.IsCovering.injective_homologyPullback`, `Dynamics.Origami.IsCovering.isCompl_range_homologyPullback_ker_homologyPushforward`, `Dynamics.Origami.IsCovering.orthogonal_range_homologyPullback`, `Dynamics.Origami.IsCovering.orthogonal_ker_homologyPushforward`: general symplectic splitting along coverings over characteristic-zero fields.
- `Dynamics.Origami.chain1Holonomy`, `Dynamics.Origami.holonomyMap`, `Dynamics.Origami.zeroHolonomySubmodule`, `Dynamics.Origami.stdHolonomySubmodule`, `Dynamics.Origami.isCompl_stdHolonomySubmodule_zeroHolonomySubmodule`, `Dynamics.Origami.orthogonal_stdHolonomySubmodule`, `Dynamics.Origami.orthogonal_zeroHolonomySubmodule`, `Dynamics.Origami.finrank_stdHolonomySubmodule`, `Dynamics.Origami.finrank_zeroHolonomySubmodule`, `Dynamics.Origami.nondegenerate_restrict_zeroHolonomySubmodule`: torus holonomy and symplectic direct-sum decomposition $H_1(O; K) = H_1^{\mathrm{st}}(O; K) \oplus H_1^{(0)}(O; K)$.

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Farkas & Kra 1992](https://doi.org/10.1007/978-1-4612-2034-3), *Riemann Surfaces*; [Forni, Matheus & Zorich 2014](https://doi.org/10.4171/cmh/325), *Zero Lyapunov exponents of the Hodge bundle*; [Matheus & Yoccoz 2010](https://doi.org/10.3934/jmd.2010.4.453), *The action of the affine diffeomorphisms on the relative homology group of certain exceptionally symmetric origamis*


### Quadrangulation Ribbon Graph and Equilateral Surface Realization of Origamis

`PaperLib.Dynamics.Surface.GeometricOrigami.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/GeometricOrigami/Basic.lean) · 32 public theorems · 9 definitions · 687 lines

Realizes every connected finite combinatorial origami `O : Dynamics.Origami Sq` (`Sq : Type`) as an equilateral translation surface `O.Surface hconn` via its canonical quadrangulation ribbon graph `O.toRibbonGraph : PaperLib.RibbonGraph.{0}`, establishes the face and vertex bijections, vertex ramification scaling $4 e_O(v)$, cone angles $2\pi e_O(v)$, Euler characteristic $|V(O)| - |\mathrm{Sq}| = 2 - 2 g(O)$, connectedness equivalence, and discrete Gauss--Bonnet total curvature.

**Main declarations**

- `Dynamics.Origami.toRibbonGraph`, `Dynamics.Origami.toRibbonGraph_def`, `Dynamics.Origami.rot_toRibbonGraph_apply`, `Dynamics.Origami.rot_inv_toRibbonGraph_apply`, `Dynamics.Origami.edgeRev_toRibbonGraph_apply`, `Dynamics.Origami.facePerm_toRibbonGraph_apply`, `Dynamics.Origami.faceOf_toRibbonGraph_eq_iff`, `Dynamics.Origami.toRibbonGraphFaceEquiv`, `Dynamics.Origami.faceCount_toRibbonGraph`, `Dynamics.Origami.edgeCount_toRibbonGraph`, `Dynamics.Origami.faceDegree_toRibbonGraph`, `Dynamics.Origami.isQuadrangulation_toRibbonGraph`, `Dynamics.Origami.three_le_faceDegree_toRibbonGraph`, `Dynamics.Origami.toRibbonGraphVertexEquiv`, `Dynamics.Origami.vertexCount_toRibbonGraph`, `Dynamics.Origami.vertexDegree_toRibbonGraph`, `Dynamics.Origami.equilateralVertexAngle_toRibbonGraph`, `Dynamics.Origami.eulerChar_toRibbonGraph`, `Dynamics.Origami.genus_toRibbonGraph`, `Dynamics.Origami.isConnected_toRibbonGraph_iff`, `Dynamics.Origami.toRibbonGraph_isConnected`: combinatorial quadrangulation ribbon graph of `O`, vertex/face correspondences, and cone angles.
- `Dynamics.Origami.Surface`, `Dynamics.Origami.surface_def`, `Dynamics.Origami.surfaceChartedSpace`, `Dynamics.Origami.surfaceIsManifold`, `Dynamics.Origami.surfaceConeSurface`, `Dynamics.Origami.surfaceVertexPoint`, `Dynamics.Origami.surfaceVertexPoint_def`, `Dynamics.Origami.surfaceVertexPoint_injective`, `Dynamics.Origami.surfaceFaceCenter`, `Dynamics.Origami.surfaceFaceCenter_def`, `Dynamics.Origami.surfaceFaceCenter_injective`, `Dynamics.Origami.eulerChar_surface`, `Dynamics.Origami.coneAngle_surfaceVertexPoint`, `Dynamics.Origami.totalCurvature_surface`: canonical equilateral Euclidean cone-surface carrier and geometric invariants.

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Stillwell 1993](https://doi.org/10.1007/978-1-4612-4372-4), *Classical Topology and Combinatorial Group Theory*; [Zorich 2007](https://doi.org/10.1007/978-3-540-31347-2_13), *Flat Surfaces*


### Surface Classification and Open-Disc Vertex Decomposition of Origamis

`PaperLib.Dynamics.Surface.GeometricOrigami.Complement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/GeometricOrigami/Complement.lean) · 22 public theorems · 14 definitions · 1,408 lines

Establishes the surface classification of connected finite origamis `O : Origami Sq` and analyzes the complement of the horizontal/vertical core skeleton on `O.Surface hconn`:

1. **Topological classification bridges**: identifies `O.Surface hconn` with `Circle × Circle` (`O.genus = 1`) and `TopologicalSpace.HyperbolicSurface O.genus hg` (`2 ≤ O.genus`).
2. **Core skeleton and open-disc vertex decomposition**: defines `O.coreSkeleton hconn`, decomposes `(O.coreSkeleton hconn)ᶜ` into pairwise disjoint open stars `O.vertexOpenDisc hconn v`, constructs explicit radial-sector homeomorphisms onto `Metric.ball (0 : ℂ) 1` sending vertex centers to `0` (and punctured-disc homeomorphisms), and characterizes single-vertex complements.

**Public declarations** (extracted from source; the module docstring lists none)

`eulerChar_surface_eq_two_sub_two_mul_genus`, `surfaceHomeomorphHyperbolicSurface`, `surfaceHomeomorphTorus`, `surfaceHomeomorphHyperbolicSurface_of_singleVertex`, `coreSkeleton`, `coreSkeleton_eq_preimage_circleProj`, `coreSkeleton_eq_of_isCycleOn`, `isClosed_coreSkeleton`, `isOpen_compl_coreSkeleton`, `vertexOpenDisc`, `isOpen_vertexOpenDisc`, `pairwise_disjoint_vertexOpenDisc`, `surfaceVertexPoint_mem_vertexOpenDisc`, `iUnion_vertexOpenDisc_eq_compl`, `vertexOpenDiscHomeomorphBall`, `vertexOpenDiscHomeomorphBall_surfaceVertexPoint`, `norm_vertexOpenDiscHomeomorphBall_squareMap`, `puncturedVertexOpenDiscHomeomorph`, `complCoreSkeletonHomeomorphBall`, `card_vertices_eq_one_iff_single_compl_disc`

**Sources**: [Stillwell 1993](https://doi.org/10.1007/978-1-4612-4372-4), *Classical Topology and Combinatorial Group Theory*; [Massey 1991](https://doi.org/10.1007/978-1-4939-9063-4), *A Basic Course in Algebraic Topology*; [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*


### Cylinder Core Curves, Circle Parametrizations, and Transverse Bicollars on Origamis

`PaperLib.Dynamics.Surface.GeometricOrigami.CoreCurves` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/GeometricOrigami/CoreCurves.lean) · 14 public theorems · 14 definitions · 964 lines

Constructs the canonical horizontal and vertical cylinder core curves `O.horizCoreCurve hconn s` and `O.vertCoreCurve hconn s` on the equilateral translation surface `O.Surface hconn` of a connected finite origami `O`, establishes their circle homeomorphisms `horizCoreCurveParam` and `vertCoreCurveParam`, proves they are simple closed curves, and constructs canonical transverse bicollars `horizBicollar` and `vertBicollar` with strip and interior-band characterizations.

**Main declarations**

- `Dynamics.Origami.horizCoreCurve`, `Dynamics.Origami.vertCoreCurve`, `Dynamics.Origami.mem_horizCoreCurve_iff`, `Dynamics.Origami.mem_vertCoreCurve_iff`: midline horizontal and vertical cylinder core curves on `O.Surface hconn`.
- `Dynamics.Origami.horizCoreCurveParam`, `Dynamics.Origami.vertCoreCurveParam`, `Dynamics.Origami.horizCoreCurveParam_one`, `Dynamics.Origami.vertCoreCurveParam_one`, `Dynamics.Origami.horizCoreCurveParam_unitToCircle_of_strip`, `Dynamics.Origami.vertCoreCurveParam_unitToCircle_of_strip`: circle homeomorphisms `Circle ≃ₜ O.horizCoreCurve hconn s` and `Circle ≃ₜ O.vertCoreCurve hconn s` and strip evaluation formulas.
- `Dynamics.Origami.horizBicollar`, `Dynamics.Origami.vertBicollar`, `Dynamics.Origami.mem_horizBicollar_interior_iff`, `Dynamics.Origami.mem_vertBicollar_interior_iff`, `Dynamics.Origami.horizBicollar_apply_squareMap`, `Dynamics.Origami.vertBicollar_apply_squareMap`: canonical transverse bicollars around horizontal and vertical core curves.

**Sources**: [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; Munkres 2000, *Topology*; [Zorich 2007](https://doi.org/10.1007/978-3-540-31347-2_13), *Flat Surfaces*


### Essentiality, Exact Geometric Intersection Numbers, and Single-Cylinder Origami Witnesses

`PaperLib.Dynamics.Surface.GeometricOrigami.Intersection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/GeometricOrigami/Intersection.lean) · 22 public theorems · 13 definitions · 812 lines

Proves essentiality of horizontal and vertical origami core curves via nonzero projected circle degrees under `O.horizCircleProj hconn` and `O.vertCircleProj hconn`, computes the exact intersection set `horizCoreCurve_inter_vertCoreCurve` and bicollar mapping degree `circleDegree_horizBicollar_vertCoreCurve`, and proves the exact geometric intersection formula

**Main declarations**

- `Dynamics.Origami.circleDegree_horizCircleProj_horizCoreCurve`, `Dynamics.Origami.circleDegree_vertCircleProj_vertCoreCurve`, `Dynamics.Origami.isEssentialSimpleClosedCurve_horizCoreCurve`, `Dynamics.Origami.isEssentialSimpleClosedCurve_vertCoreCurve`: projected circle degrees equal street lengths and certify essentiality.
- `Dynamics.Origami.horizCoreCurve_inter_vertCoreCurve`, `Dynamics.Origami.encard_horizCoreCurve_inter_vertCoreCurve`, `Dynamics.Origami.circleDegree_horizBicollar_vertCoreCurve`, `Dynamics.Origami.geomIntersectionNum_horizCoreCurve_vertCoreCurve`, `Dynamics.Origami.geomIntersectionNum_horizCoreCurve_vertCoreCurve_of_isCycleOn`: exact intersection set, bicollar degree, and exact geometric intersection number.
- `Dynamics.Origami.fourSquareGenusTwo`, `Dynamics.Origami.isConnected_fourSquareGenusTwo`, `Dynamics.Origami.genus_fourSquareGenusTwo`, `Dynamics.Origami.fiveSquareGenusThree`, `Dynamics.Origami.isConnected_fiveSquareGenusThree`, `Dynamics.Origami.genus_fiveSquareGenusThree`, `Dynamics.Origami.geomIntersectionNum_horizCoreCurve_vertCoreCurve_trivial`, `Dynamics.Origami.geomIntersectionNum_horizCoreCurve_vertCoreCurve_fourSquareGenusTwo`, `Dynamics.Origami.geomIntersectionNum_horizCoreCurve_vertCoreCurve_fiveSquareGenusThree`: explicit $(1, 1)$ genus-$1$, genus-$2$, and genus-$3$ geometric intersection witnesses.

**Sources**: [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Zorich 2007](https://doi.org/10.1007/978-3-540-31347-2_13), *Flat Surfaces*; [Zorich 2002](https://doi.org/10.1007/978-3-662-04743-9_25), *Square Tiled Surfaces and Teichmüller Volumes of the Moduli Spaces of Abelian Differentials*


### Thickened Regular Core Neighborhood of Origamis

`PaperLib.Dynamics.Surface.GeometricOrigami.Neighborhood` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/GeometricOrigami/Neighborhood.lean) · 14 public theorems · 10 definitions · 650 lines

Constructs the closed regular neighborhood `O.coreNeighborhood hconn` of the core skeleton `O.coreSkeleton hconn` on the equilateral surface `O.Surface hconn`, proves that it is a compact topological $2$-manifold with boundary (`TopologicalSpace.IsSurfaceWithBoundary`), identifies its intrinsic manifold boundary (`TopologicalSpace.manifoldBoundary2`) with the pairwise disjoint union of boundary circles `O.coreNeighborhoodBoundary hconn v ≃ₜ Circle`, and records non-vacuity witnesses on `Origami.trivial` and `fiveSquareGenusThree`, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Dynamics.Origami.coreNeighborhood`: thickened regular neighborhood of the horizontal and vertical core curves on `O.Surface hconn`.
- `Dynamics.Origami.coreNeighborhoodBoundary`: $v$-th boundary circle of `O.coreNeighborhood hconn` at $L^\infty$-radius `1 / 2` in `O.vertexOpenDisc hconn v`.
- `Dynamics.Origami.coreNeighborhoodBoundaryEquivCircle`: explicit radial homeomorphism `O.coreNeighborhoodBoundary hconn v ≃ₜ Circle`.

**Main results**

- `Dynamics.Origami.mem_coreNeighborhood_iff_squareMap`, `Dynamics.Origami.isClosed_coreNeighborhood`, `Dynamics.Origami.isCompact_coreNeighborhood`, `Dynamics.Origami.coreSkeleton_subset_coreNeighborhood`: square-coordinate membership, closedness, compactness, and inclusion of `O.coreSkeleton hconn`.
- `Dynamics.Origami.mem_coreNeighborhoodBoundary_iff`, `Dynamics.Origami.pairwise_disjoint_coreNeighborhoodBoundary`: square-coordinate boundary criterion and pairwise disjointness across vertices.
- `Dynamics.Origami.isSurfaceWithBoundary_coreNeighborhood`, `Dynamics.Origami.manifoldBoundary2_coreNeighborhood`: topological $2$-manifold-with-boundary structure and identification of `TopologicalSpace.manifoldBoundary2` with `⋃ v, O.coreNeighborhoodBoundary hconn v`.
- `Dynamics.Origami.witness_trivial`, `Dynamics.Origami.witness_fiveSquareGenusThree`: concrete non-vacuity witnesses on the $1$-square torus and a $5$-square genus-$3$ single-vertex origami.

**Sources**: [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*; [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*


### Unit-Square Parametrization and Canonical Circle Projections of Origamis

`PaperLib.Dynamics.Surface.GeometricOrigami.SquareMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/GeometricOrigami/SquareMap.lean) · 15 public theorems · 12 definitions · 990 lines

Constructs the continuous unit-square parametrizations `O.squareMap hconn s : C(I × I, O.Surface hconn)` of a connected finite combinatorial origami `O : Dynamics.Origami Sq`, establishes their boundary gluing identities across `(σa, σb)`, face-center and corner evaluations, surjectivity, quotient topology criterion, joint injectivity on interiors and horizontal/vertical half-open bands, and the canonical horizontal and vertical circle projections `O.horizCircleProj hconn` and `O.vertCircleProj hconn`.

**Main declarations**

- `Dynamics.Origami.squareMap`, `Dynamics.Origami.squareMap_one_right`, `Dynamics.Origami.squareMap_top`, `Dynamics.Origami.squareMap_half_half`, `Dynamics.Origami.squareMap_zero_zero`, `Dynamics.Origami.squareMap_one_zero`, `Dynamics.Origami.squareMap_one_one`, `Dynamics.Origami.squareMap_zero_one`, `Dynamics.Origami.squareMap_surjective`, `Dynamics.Origami.isOpen_surface_iff_preimage_squareMap`, `Dynamics.Origami.squareMap_eq_of_mem_interior`, `Dynamics.Origami.squareMap_injOn_interior`, `Dynamics.Origami.squareMap_eq_of_mem_horizBand`, `Dynamics.Origami.squareMap_eq_of_mem_vertBand`: unit-square coordinate maps, quotient-topology characterization, and interior/band injectivity.
- `Dynamics.Origami.horizCircleProj`, `Dynamics.Origami.vertCircleProj`, `Dynamics.Origami.horizCircleProj_squareMap`, `Dynamics.Origami.vertCircleProj_squareMap`: canonical horizontal and vertical circle projections.

**Sources**: Munkres 2000, *Topology*; [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Zorich 2007](https://doi.org/10.1007/978-3-540-31347-2_13), *Flat Surfaces*


### Algebraic Intersection Form and Cellular Poincaré Duality of Origamis

`PaperLib.Dynamics.Surface.IntersectionForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/IntersectionForm.lean) · 20 public theorems · 4 definitions · 750 lines

Building on `PaperLib.Dynamics.Surface.SchreierHomology`, this module constructs the chain-level intersection pairing $\beta_O : C_1(O; R) \to_R C_1(O; R) \to_R R$ and the algebraic intersection bilinear form $\omega_O : H_1(O; R) \to_R H_1(O; R) \to_R R$ of a combinatorial origami $O$ over an arbitrary commutative ring $R$, computes $\omega_E$ on the trivial torus origami, proves skew-symmetry and alternatingness over arbitrary commutative rings (including characteristic $2$), and establishes cellular Poincaré duality (`LinearMap.SeparatingLeft`, `LinearMap.SeparatingRight`, and `LinearMap.BilinForm.Nondegenerate`) on finite square sets over arbitrary fields.

**Main declarations**

- `Dynamics.Origami.chainIntersectionPairing`, `Dynamics.Origami.chainIntersectionPairing_apply_fintype`, `Dynamics.Origami.chainIntersectionPairing_boundary2_left`, `Dynamics.Origami.chainIntersectionPairing_boundary2_right`, `Dynamics.Origami.chainIntersectionPairing_add_swap_of_mem_cycle1`: chain-level intersection pairing $\beta_O$, boundary annihilation against $1$-cycles, and skew-symmetry on $Z_1(O; R)$.
- `Dynamics.Origami.intersectionForm`, `Dynamics.Origami.intersectionForm_trivial`, `Dynamics.Origami.intersectionForm_add_swap`, `Dynamics.Origami.intersectionForm_swap`, `Dynamics.Origami.isAlt_intersectionForm`, `Dynamics.Origami.intersectionForm_self`: descended algebraic intersection form $\omega_O$ on $H_1(O; R)$, torus determinant formula, skew-symmetry, and alternatingness over every commutative ring.
- `Dynamics.Origami.separatingLeft_intersectionForm`, `Dynamics.Origami.separatingRight_intersectionForm`, `Dynamics.Origami.nondegenerate_intersectionForm`: cellular Poincaré duality on finite origamis over arbitrary fields.

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Farkas & Kra 1992](https://doi.org/10.1007/978-1-4612-2034-3), *Riemann Surfaces*; [Matheus & Yoccoz 2010](https://doi.org/10.3934/jmd.2010.4.453), *The action of the affine diffeomorphisms on the relative homology group of certain exceptionally symmetric origamis*


### Interval Exchange Transformations and First-Return Subinterval Induction

`PaperLib.Dynamics.Surface.IntervalExchange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/IntervalExchange.lean) · 72 public theorems · 13 definitions · 1,167 lines

Flags: 2 formalization caveats

This module develops one-dimensional interval exchange transformations $T = T_{(\lambda, \pi)}$ on half-open real intervals $I = [0, |\lambda|)$:

1. **Bundled interval exchange transformations (`Dynamics.IntervalExchange`)**: positive length vectors $\lambda : \mathrm{Fin}\,d \to \mathbb{R}$ ($d \ge 1$), permutations $\pi \in \mathrm{Sym}(\mathrm{Fin}\,d)$, cumulative partition endpoints $\beta_i = \sum_{j < i} \lambda_j$, half-open continuity subintervals $I_i = [\beta_i, \beta_{i+1})$, interior discontinuity set $D_T = \{\beta_1, \dots, \beta_{d-1}\}$, translation vectors $w_i = \sum_{\pi(j) < \pi(i)} \lambda_j - \sum_{j < i} \lambda_j$, explicit piecewise-translation evaluation on $\mathbb{R}$ (identity outside $I$), and the inverse interval exchange transformation $T^{-1} = T_{(\lambda \circ \pi^{-1}, \pi^{-1})}$.
2. **Measure-preserving bijectivity**: bijectivity `Set.BijOn T T.domain T.domain`, global and restricted Borel Lebesgue measure preservation (`MeasureTheory.MeasurePreserving`), and explicit inversion via `T.symm`.
3. **First-return recurrence and Rauzy--Veech subinterval induction**: Poincaré recurrence of every point of any nonempty half-open subinterval $J = [a, b) \subseteq I$, the induced first-return time `T.firstReturnTime a b` and first-return map `T.firstReturnMap a b`, bijectivity of `T.firstReturnMap a b` on $J$, and decomposition of $J$ into $1 \le M \le d + 2$ half-open intervals on each of which the first-return time is constant and the first-return map acts by translation (`T.exists_firstReturn_partition`, `T.exists_firstReturn_partition_with_steps`).

**Main declarations**

- `Dynamics.IntervalExchange`: interval exchange transformation on $d \ge 1$ half-open subintervals.
- `Dynamics.IntervalExchange.totalLength`, `Dynamics.IntervalExchange.domain`, `Dynamics.IntervalExchange.partEndpoint`, `Dynamics.IntervalExchange.subinterval`, `Dynamics.IntervalExchange.discontinuities`, `Dynamics.IntervalExchange.translation`, `Dynamics.IntervalExchange.symm`: geometric partition data, translations, and explicit inverse.
- `Dynamics.IntervalExchange.bijOn_domain`, `Dynamics.IntervalExchange.measurePreserving_volume`, `Dynamics.IntervalExchange.measurePreserving_restrict_domain`: bijectivity and Lebesgue measure preservation.
- `Dynamics.IntervalExchange.exists_iterate_mem_Ico`, `Dynamics.IntervalExchange.firstReturnTime`, `Dynamics.IntervalExchange.firstReturnMap`, `Dynamics.IntervalExchange.bijOn_firstReturnMap`, `Dynamics.IntervalExchange.exists_firstReturn_partition`, `Dynamics.IntervalExchange.exists_firstReturn_partition_with_steps`: first-return recurrence and piecewise-translation induction on $M \le d + 2$ subintervals.
- `Dynamics.IntervalExchange.exists_nontrivial_intervalExchange`: nontrivial two-interval exchange witness on $[0, 1)$ with nonempty discontinuity set and non-identity action.

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Keane 1975](https://doi.org/10.1007/bf01236981), *Interval exchange transformations*; [Rauzy 1979](https://doi.org/10.4064/aa-34-4-315-328), *Échanges d'intervalles et transformations induites*


### Keane's Minimality Theorem for Interval Exchange Transformations

`PaperLib.Dynamics.Surface.KeaneMinimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/KeaneMinimality.lean) · 24 public theorems · 4 definitions · 973 lines

This module formalizes irreducible permutations, Keane's infinite distinct orbit condition (IDOC), and Keane's minimality theorem for interval exchange transformations on $I = [0, |\lambda|)$:

1. **Irreducible permutations (`Dynamics.IsIrreduciblePerm`)**: permutations $\pi \in \mathrm{Sym}(\mathrm{Fin}\,d)$ admitting no nontrivial invariant prefix $\{0, \dots, k - 1\}$ ($1 \le k < d$).
2. **Keane's infinite distinct orbit condition (`Dynamics.IntervalExchange.SatisfiesKeaneIDOC`)**: for $d \ge 2$, every interior discontinuity forward orbit $\mathcal{O}_+(\beta_i) = \{T^n(\beta_i) \mid n \in \mathbb{N}\}$ ($1 \le i < d$) is infinite and distinct interior discontinuities have disjoint forward orbits.
3. **Keane's minimality theorem**: under `SatisfiesKeaneIDOC`, $\pi$ is irreducible (`SatisfiesKeaneIDOC.isIrreduciblePerm`), $T$ admits no periodic points in $I$ (`SatisfiesKeaneIDOC.iterate_ne_self`), and every forward orbit in $I$ visits every nonempty half-open subinterval $[a, b) \subseteq I$ (`SatisfiesKeaneIDOC.exists_iterate_mem_Ico`), hence is dense in $I$ (`SatisfiesKeaneIDOC.domain_subset_closure_orbit`).
4. **Irrational rotation witness and rational counterexample**: for every irrational $\alpha \in (0, 1) \setminus \mathbb{Q}$, the two-interval exchange `irrationalRotationIET α hα0 hα1` on $[0, 1)$ satisfies Keane's condition and is minimal, while for $\alpha = 1 / 2$ it fails Keane's condition and consists entirely of period-$2$ points on $[0, 1)$.

**Main declarations**

- `Dynamics.IsIrreduciblePerm`: irreducibility of a permutation of $\mathrm{Fin}\,d$.
- `Dynamics.IntervalExchange.forwardOrbit`, `Dynamics.IntervalExchange.SatisfiesKeaneIDOC`: forward orbits and Keane's infinite distinct orbit condition.
- `Dynamics.IntervalExchange.SatisfiesKeaneIDOC.isIrreduciblePerm`: Keane's condition implies irreducibility of $\pi$.
- `Dynamics.IntervalExchange.SatisfiesKeaneIDOC.iterate_ne_self`: Keane's condition rules out periodic points in $I$.
- `Dynamics.IntervalExchange.SatisfiesKeaneIDOC.exists_iterate_mem_Ico`, `Dynamics.IntervalExchange.SatisfiesKeaneIDOC.domain_subset_closure_orbit`: Keane's minimality theorem.
- `Dynamics.irrationalRotationIET`, `Dynamics.satisfiesKeaneIDOC_irrationalRotationIET`, `Dynamics.exists_iterate_irrationalRotationIET_mem_Ico`, `Dynamics.not_satisfiesKeaneIDOC_irrationalRotationIET_half`, `Dynamics.exists_periodicPt_irrationalRotationIET_half`, `Dynamics.exists_nontrivial_satisfiesKeaneIDOC_and_not`: irrational 2-IET minimality witness and rational period-2 counterexample.

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Brin & Stuck 2002](https://doi.org/10.1017/cbo9780511755316), *Introduction to Dynamical Systems*; [Keane 1975](https://doi.org/10.1007/bf01236981), *Interval exchange transformations*; [Viana 2006](https://doi.org/10.5209/rev_rema.2006.v19.n1.16621), *Ergodic Theory of Interval Exchange Maps*


### Kontsevich–Zorich Lifted Zero-Holonomy Submodules and Covering-Tower Isotropic Subspaces

`PaperLib.Dynamics.Surface.KontsevichZorich` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/KontsevichZorich.lean) · 23 public theorems · 6 definitions · 593 lines

Building on `PaperLib.Dynamics.Surface.SymplecticAction`, this module defines the lifted zero-holonomy submodule $H_p(R) := p^*(H_1^{(0)}(O_M; R)) \le H_1(O_X; R)$ along finite origami coverings $p : O_X \to O_M$, proves its symplectic orthogonal-complement characterization $p^*(H_1^{(0)}(O_M; K)) = H_1^{(0)}(O_X; K) \cap (\ker p_*)^{\perp_{\omega_{O_X}}}$, its dimension formula $\dim_K H_p(K) = 2 g(O_M) - 2$, and the nondegeneracy of the restricted intersection form $\omega_{O_X}|_{H_p(K)}$ over characteristic-zero fields, and establishes the existence of nonzero $\mathrm{Aff}(O_X)$-invariant $\omega_{O_X}$-isotropic subspaces $E \le H_p(K)$ of every dimension $1 \le r \le g(O_M) - 1$ whenever $\mathrm{Aff}(O_X)$ descends into a subgroup $\Gamma \le \mathrm{Aff}(O_M)$ acting by $\pm \mathrm{id}$ on $H_1^{(0)}(O_M; K)$.

**Main declarations**

- `Dynamics.Origami.IsCovering.liftedZeroHolonomySubmodule`, `Dynamics.Origami.IsCovering.liftedZeroHolonomySubmodule_le_zeroHolonomySubmodule`: lifted zero-holonomy submodule $H_p(R) = p^*(H_1^{(0)}(O_M; R))$ and inclusion into $H_1^{(0)}(O_X; R)$.
- `Dynamics.Origami.IsCovering.liftedZeroHolonomySubmodule_eq_inf_orthogonal`, `Dynamics.Origami.IsCovering.finrank_liftedZeroHolonomySubmodule`, `Dynamics.Origami.IsCovering.isAlt_restrict_liftedZeroHolonomySubmodule`, `Dynamics.Origami.IsCovering.nondegenerate_restrict_liftedZeroHolonomySubmodule`: orthogonal characterization, dimension $2 g(O_M) - 2$, and symplectic nondegeneracy of $H_p(K)$.
- `Dynamics.Origami.IsCovering.exists_subgroupInvariant_isotropic_subspace`, `Dynamics.Origami.IsCovering.exists_affInvariant_isotropic_subspace`, `Dynamics.Origami.IsCovering.exists_maximal_affInvariant_isotropic_subspace`: Kontsevich–Zorich isotropic invariant subspaces in origami covering towers.
- `Dynamics.Origami.lThree`, `Dynamics.Origami.lThreeDouble`, `Dynamics.Origami.exists_nontrivial_liftedZeroHolonomy_mem_and_notMem`, `Dynamics.Origami.exists_nontrivial_isotropic_invariant_subspace_witness`: genus-$2$ L-shaped origami, connected degree-$2$ double cover, and `[Nontrivial]` non-vacuity and non-tautology witnesses.

**Sources**: [Viana 2014](https://doi.org/10.1017/cbo9781139976602), *Lectures on Lyapunov Exponents*; [Farkas & Kra 1992](https://doi.org/10.1007/978-1-4612-2034-3), *Riemann Surfaces*; [Forni, Matheus & Zorich 2014](https://doi.org/10.4171/cmh/325), *Zero Lyapunov exponents of the Hodge bundle*; [Forni 2006](https://doi.org/10.1016/s1874-575x(06)80033-0), *On the Lyapunov Exponents of the Kontsevich–Zorich Cocycle*; [Forni, Matheus & Zorich 2011](https://doi.org/10.3934/jmd.2011.5.285), *Square-tiled cyclic covers*


### Measured Foliations, Pushforward Functoriality, and Minimal Kronecker Foliations

`PaperLib.Dynamics.Surface.MeasuredFoliation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/MeasuredFoliation.lean) · 55 public theorems · 10 definitions · 915 lines

Flags: 2 formalization caveats

This module develops measured foliations `(F, μ)` on topological spaces, positive scaling and functorial homeomorphism pushforward of measured foliations, the standard horizontal and vertical planar measured foliations on `ℝ × ℝ` via truncated real metric diameters, leaf saturations and minimal singular foliations (`Dynamics.SingularFoliation.IsMinimal`), open-set and clopen leaf-saturation minimality criteria, and the linear Kronecker foliation `K_α` of slope `α ∈ ℝ` on the two-torus `UnitAddCircle × UnitAddCircle`, proving regular `2`-separatrix local plaques for all slopes and minimality with proper distinct leaves for irrational slopes.

**Main declarations**

- `Dynamics.MeasuredFoliation`: bundled measured foliation `(F, μ)` on a topological space `S` with non-negativity, empty/singleton vanishing, transverse-arc positivity, interior arc-splitting additivity, and leaf-isotopy invariance.
- `Dynamics.MeasuredFoliation.scale`, `Dynamics.MeasuredFoliation.map`: positive scalar multiplication and functorial homeomorphism pushforward `(e_* μ)(J) = μ(e⁻¹(J))` of measured foliations.
- `Dynamics.planarHorizontalMeasuredFoliation`, `Dynamics.planarVerticalMeasuredFoliation`: standard horizontal and vertical measured foliations on `ℝ × ℝ` with truncated coordinate-diameter transverse measures and explicit segment evaluations.
- `Dynamics.SingularFoliation.leafSaturation`, `Dynamics.SingularFoliation.IsMinimal`: leaf saturation `⋃ y ∈ A, L_y` and minimality (`∀ x, Dense L_x`) of singular foliations, with pushforward invariance and clopen leaf-saturation characterizations on connected spaces.
- `Dynamics.kroneckerFoliation`: linear Kronecker foliation `K_α` of slope `α ∈ ℝ` on `UnitAddCircle × UnitAddCircle`, together with local `2`-separatrix plaque realization for every `α ∈ ℝ`, minimality and proper distinct leaves for `Irrational α`, and non-minimality at `α = 0`.

**Sources**: [Casson & Bleiler 1988](https://doi.org/10.1017/cbo9780511623912), *Automorphisms of Surfaces after Nielsen and Thurston*; [Penner & Harer 1992](https://doi.org/10.1515/9781400882458), *Combinatorics of Train Tracks*; [Thurston 1988](https://doi.org/10.1090/s0273-0979-1988-15685-6), *On the geometry and dynamics of diffeomorphisms of surfaces*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*


### Novikov Planar Sections on the 3-Torus: Lifts, Homology Rank, Foliations, and Regimes

`PaperLib.Dynamics.Surface.NovikovSection.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/NovikovSection/Basic.lean) · 152 public theorems · 27 definitions · 1,467 lines

Foundational geometric, differential-topological, and homological infrastructure for S. P. Novikov's problem of hyperplane sections of triply-periodic surfaces in `ℝ³` (`M ⊆ 𝕋³ = ℝ³ / ℤ³`):

1. **Lattice embedding, torus projection, smooth descent, and periodic lifts**: `intVec`, open quotient map `torusProj`, smooth and Morse descent `descendToTorus` with regular-value criterion `isRegularValue_descendToTorus_iff`, `zeroSurface`, `periodicLift`, `HasNoHeightLocalExtrema`.
2. **First singular homology pushforward into `H₁(𝕋³; ℤ) ≅ ℤ³` and topological rank**: `inclusionHomologyMap`, `inclusionHomologySubmodule`, `inclusionHomologySubgroup`, `topologicalRank`, vanishing on balls (`R ≤ 1 / 2`) and compact/bounded injective lifts, path-lifting criteria, rank-`3` criterion for path-connected periodic lifts, slab-orthogonality criterion, and rank-`2` formula for unimodular orthogonal sublattices.
3. **Planar foliation `ℱ_H(M)`, cylinders, carriers, regimes, and stability zones**: `orthoPlane`, `liftedLeaf`, `IsEssentialCylinderLeaf`, `liftedCylinderUnion`, `essentialCylinderUnion`, `liftedCylinders`, `torusCylinders`, `nonCylinderComponents`, `liftedCarriers`, `torusCarriers`, `HasCappedGenusOne`, regime trichotomy (`IsTrivialRegime`, `IsIntegrableWithSoul`, `IsIntegrableFoliation`, `IsChaoticRegime`), and `stabilityZone` / `IsStabilityZoneSoul`.

**Main definitions**

- `PaperLib.Dynamics.intVec`, `PaperLib.Dynamics.torusProj`, `PaperLib.Dynamics.descendToTorus`, `PaperLib.Dynamics.zeroSurface`, `PaperLib.Dynamics.periodicLift`, `PaperLib.Dynamics.HasNoHeightLocalExtrema`
- `PaperLib.Dynamics.inclusionHomologyMap`, `PaperLib.Dynamics.inclusionHomologySubmodule`, `PaperLib.Dynamics.inclusionHomologySubgroup`, `PaperLib.Dynamics.topologicalRank`
- `PaperLib.Dynamics.orthoPlane`, `PaperLib.Dynamics.liftedLeaf`, `PaperLib.Dynamics.IsEssentialCylinderLeaf`, `PaperLib.Dynamics.liftedCylinderUnion`, `PaperLib.Dynamics.essentialCylinderUnion`, `PaperLib.Dynamics.liftedCylinders`, `PaperLib.Dynamics.torusCylinders`, `PaperLib.Dynamics.nonCylinderComponents`, `PaperLib.Dynamics.liftedCarriers`, `PaperLib.Dynamics.torusCarriers`, `PaperLib.Dynamics.HasCappedGenusOne`
- `PaperLib.Dynamics.IsTrivialRegime`, `PaperLib.Dynamics.IsIntegrableWithSoul`, `PaperLib.Dynamics.IsIntegrableFoliation`, `PaperLib.Dynamics.IsChaoticRegime`, `PaperLib.Dynamics.stabilityZone`, `PaperLib.Dynamics.IsStabilityZoneSoul`

**Main results**

- `PaperLib.Dynamics.contMDiff_descendToTorus`, `PaperLib.Dynamics.isMorse_descendToTorus`, `PaperLib.Dynamics.isRegularValue_descendToTorus_iff`
- `PaperLib.Dynamics.inclusionHomologySubmodule_eq_bot_of_subset_image_ball`, `PaperLib.Dynamics.inclusionHomologySubmodule_torusProj_image_of_isBounded`, `PaperLib.Dynamics.mem_inclusionHomologySubgroup_of_joinedIn_periodicLift`, `PaperLib.Dynamics.inclusionHomologySubmodule_eq_top_of_isPathConnected_periodicLift`, `PaperLib.Dynamics.inclusionHomologySubgroup_le_of_forall_joinedIn_periodicLift`, `PaperLib.Dynamics.inclusionHomologySubgroup_le_orthSubgroup_of_slab_bounded`, `PaperLib.Dynamics.topologicalRank_eq_two_of_inclusionHomologySubgroup_eq_orthSubgroup`
- `PaperLib.Dynamics.regime_trichotomy`, `PaperLib.Dynamics.eq_or_eq_neg_of_isIntegrableWithSoul`, `PaperLib.Dynamics.isTrivialRegime_smallSphere`, `PaperLib.Dynamics.topologicalRank_horizontalTwoTorus`, `PaperLib.Dynamics.not_isStabilityZoneSoul_zero`

**Literature-linked results**

- *theorem, close match* — Proves openness of cylinder leaf unions, mutual exclusivity and exhaustiveness of the Novikov regime trichotomy, unimodularity and sign-uniqueness of primitive integer souls in integrable regimes, and concrete torus/sphere witnesses. (9 declarations; Novikov 1982; Zorich 1984; Dynnikov 1999)

**Sources**: [Farber 2004](https://doi.org/10.1090/surv/108), *Topology of Closed One-Forms*; [Molino 1988](https://doi.org/10.1007/978-1-4684-8670-4), *Riemannian Foliations*; [Novikov 1982](https://doi.org/10.1070/rm1982v037n05abeh004020), *The Hamiltonian formalism and a many-valued analogue of Morse theory*; [Zorich 1984](https://doi.org/10.1070/rm1984v039n05abeh004091), *A problem of Novikov on the semiclassical motion of an electron in a uniform almost rational magnetic field*; [Dynnikov 1999](https://doi.org/10.1070/rm1999v054n01abeh000116), *The geometry of stability regions in Novikov's problem on the semiclassical motion of an electron*


### Morse Homology and Genus of Heegaard Level Surfaces on the Three-Torus

`PaperLib.Dynamics.Surface.NovikovSection.HeegaardGenus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/NovikovSection/HeegaardGenus.lean) · 58 public theorems · 7 definitions · 1,206 lines

Morse-homological determination of path-connectedness, rational singular Betti numbers, and homological surface genus for regular zero-level surfaces `zeroSurface f ⊆ 𝕋³ = ℝ³ / ℤ³` with genus-`g` Heegaard critical-point counts:

1. **Heegaard critical-point counts and antiperiodic index duality**: `negCritCount`, `posCritCount`, `HasHeegaardNegCounts`, `HasHeegaardPosCounts`, translation equivariance of manifold critical points and Morse indices on `UnitAddTorus (Fin 3)`, antiperiodic index reversal `posCritCount f i = negCritCount f (3 - i)` (`i ≤ 3`), automatic transfer `HasHeegaardNegCounts g f → HasHeegaardPosCounts g f`, and automatic nonemptiness of `zeroSurface f` for continuous antiperiodic `f`.
2. **Connectedness, rational Betti numbers, and homological surface genus**: via Milnor cobordism Morse inequalities on `(W⁻, ∅)` and `(W⁻, M_f)`, collar/excision identification with `H_*(𝕋³, W⁺; ℚ)`, `dim_ℚ H₃(𝕋³; ℚ) = 1`, and the long exact sequence of `(W⁻, M_f, ∅)`, every regular nonempty zero-level set `zeroSurface f` with `HasHeegaardNegCounts g f` and `HasHeegaardPosCounts g f` (or merely `posCritCount f 0 = 0`) is path-connected with rational Betti numbers `(1, 2g, 1, 0)` and `TauCeti.surfaceGenus ↥(zeroSurface f) = g`, together with the sharp global Heegaard-genus lower bound `3 ≤ g` on `𝕋³`.
3. **Level-surface witnesses (under standard Lean axioms)**: the standard cosine-sum potential `unitTorusCos` (`∑ i, cos(2π xᵢ)`) is a smooth antiperiodic Morse function with regular value `0` and `HasHeegaardNegCounts 3 unitTorusCos`, yielding a path-connected surface of genus `3` achieving the minimum Heegaard genus of `𝕋³`; its shifted counterpart `shiftedUnitTorusCos` (`unitTorusCos + 2`) has `HasHeegaardNegCounts 0`, `posCritCount 0 = 0`, and `¬ HasHeegaardPosCounts 0`, realizing a path-connected genus-`0` level sphere while demonstrating sharpness of antiperiodicity in `hasHeegaardPosCounts_of_antiperiodic`.

**Main definitions**

- `PaperLib.Dynamics.negCritCount`, `PaperLib.Dynamics.posCritCount`, `PaperLib.Dynamics.HasHeegaardNegCounts`, `PaperLib.Dynamics.HasHeegaardPosCounts`, `PaperLib.Dynamics.unitTorusCos`, `PaperLib.Dynamics.shiftedUnitTorusCos`

**Main results**

- `PaperLib.Dynamics.posCritCount_eq_negCritCount_of_antiperiodic`, `PaperLib.Dynamics.hasHeegaardPosCounts_of_antiperiodic`, `PaperLib.Dynamics.nonempty_zeroSurface_of_antiperiodic`
- `PaperLib.Dynamics.pathConnectedSpace_zeroSurface_of_hasHeegaardCounts`, `PaperLib.Dynamics.isPathConnected_zeroSurface_of_hasHeegaardCounts`, `PaperLib.Dynamics.isConnected_zeroSurface_of_hasHeegaardCounts`, `PaperLib.Dynamics.finite_singularHomology_zeroSurface_of_hasHeegaardCounts`, `PaperLib.Dynamics.bettiNumber_zeroSurface_zero_of_hasHeegaardCounts`, `PaperLib.Dynamics.bettiNumber_zeroSurface_one_of_hasHeegaardCounts`, `PaperLib.Dynamics.bettiNumber_zeroSurface_two_of_hasHeegaardCounts`, `PaperLib.Dynamics.bettiNumber_zeroSurface_three_of_hasHeegaardCounts`, `PaperLib.Dynamics.surfaceGenus_zeroSurface_eq_of_hasHeegaardCounts`, `PaperLib.Dynamics.heegaard_zeroSurface_homology_and_genus`, `PaperLib.Dynamics.three_le_of_hasHeegaardCounts`, `PaperLib.Dynamics.isPathConnected_zeroSurface_of_antiperiodic`, `PaperLib.Dynamics.surfaceGenus_zeroSurface_eq_of_antiperiodic`
- `PaperLib.Dynamics.isMorse_unitTorusCos`, `PaperLib.Dynamics.isRegularValue_unitTorusCos_zero`, `PaperLib.Dynamics.unitTorusCos_antiperiodic`, `PaperLib.Dynamics.hasHeegaardNegCounts_three_unitTorusCos`, `PaperLib.Dynamics.isPathConnected_zeroSurface_unitTorusCos`, `PaperLib.Dynamics.bettiNumber_zeroSurface_unitTorusCos_one`, `PaperLib.Dynamics.surfaceGenus_zeroSurface_unitTorusCos`
- `PaperLib.Dynamics.isMorse_shiftedUnitTorusCos`, `PaperLib.Dynamics.isRegularValue_shiftedUnitTorusCos_zero`, `PaperLib.Dynamics.hasHeegaardNegCounts_zero_shiftedUnitTorusCos`, `PaperLib.Dynamics.not_hasHeegaardPosCounts_zero_shiftedUnitTorusCos`, `PaperLib.Dynamics.isPathConnected_zeroSurface_shiftedUnitTorusCos`, `PaperLib.Dynamics.surfaceGenus_zeroSurface_shiftedUnitTorusCos`

**Literature-linked results**

- *theorem, close match* — Proves that Morse functions on 𝕋³ with Heegaard critical counts cut out connected orientable zero-level surfaces of genus g ≥ 3, with the cosine Schwarz P Fermi surface realizing genus 3. (9 declarations; Dynnikov 1999; Novikov 1982; Karcher 1989)

**Sources**: [Farber 2004](https://doi.org/10.1090/surv/108), *Topology of Closed One-Forms*; [Molino 1988](https://doi.org/10.1007/978-1-4684-8670-4), *Riemannian Foliations*; [Dynnikov 1999](https://doi.org/10.1070/rm1999v054n01abeh000116), *The geometry of stability regions in Novikov's problem on the semiclassical motion of an electron*; [Novikov 1982](https://doi.org/10.1070/rm1982v037n05abeh004020), *The Hamiltonian formalism and a many-valued analogue of Morse theory*; [Karcher 1989](https://doi.org/10.1007/bf01165824), *The triply periodic minimal surfaces of Alan Schoen and their constant mean curvature companions*


### Canonical Planar Leaf Discs and Electron/Hole Leaf Types

`PaperLib.Dynamics.Surface.NovikovSection.PlanarLeafType` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/NovikovSection/PlanarLeafType.lean) · 42 public theorems · 9 definitions · 711 lines

Coordinate-free planar regions bounded by compact planar leaves in `ℝ³`, together with both the differential projected-gradient normal leaf type and the topological collar leaf type for level sets `{F = 0}`:

1. **Canonical planar leaf disc and interior**: for a plane normal `H : EuclideanSpace ℝ (Fin 3)` and a subset `γ ⊆ ℝ³`, `planarLeafDisc H γ` is the union of `γ` with all bounded connected components of `orthoPlane H y \ γ` in planes `orthoPlane H x` meeting `γ`, and `planarLeafInterior H γ = planarLeafDisc H γ \ γ`. Both commute strictly with arbitrary translations `(· + u)` and are invariant under nonzero rescalings of `H`.
2. **Differential normal leaf type**: `IsElectronLikeLeaf`, `IsHoleLikeLeaf`, and `normalLeafType : ℤ` (`+1`, `-1`, or `0`) via `Function.planeGradient H F` and `Set.IsOutwardNormalAt (planarLeafDisc H γ)`.
3. **Topological collar leaf type**: `IsTopologicalElectronLeaf`, `IsTopologicalHoleLeaf`, and `topologicalLeafType : ℤ` (`+1`, `-1`, or `0`) determined by the sign of `F` on `planarLeafInterior H γ` in a neighborhood of `γ` (immune to horizontal inflection circles and applicable to piecewise-linear surfaces), together with mutual-exclusivity and compatibility lemmas against `IsElectronLikeLeaf` / `IsHoleLikeLeaf`.
4. **Lattice equivariance and sign reversal**: translating `γ` by a period of `F` preserves both `normalLeafType` and `topologicalLeafType`, while translating `γ` by an antiperiod reverses sign.
5. **Concrete witnesses (under standard Lean axioms)**: explicit computation of `planarLeafDisc` and `planarLeafInterior` for the horizontal unit circle in `ℝ³`, realizing both electron-like (`+1`) and hole-like (`-1`) differential and topological leaf types.

**Main definitions**

- `PaperLib.Dynamics.planarLeafDisc`, `PaperLib.Dynamics.planarLeafInterior`
- `PaperLib.Dynamics.IsElectronLikeLeaf`, `PaperLib.Dynamics.IsHoleLikeLeaf`, `PaperLib.Dynamics.normalLeafType`
- `PaperLib.Dynamics.IsTopologicalElectronLeaf`, `PaperLib.Dynamics.IsTopologicalHoleLeaf`, `PaperLib.Dynamics.topologicalLeafType`

**Main results**

- `PaperLib.Dynamics.subset_planarLeafDisc`, `PaperLib.Dynamics.planarLeafDisc_translate`, `PaperLib.Dynamics.planarLeafInterior_translate`, `PaperLib.Dynamics.planarLeafDisc_smul_left`, `PaperLib.Dynamics.planarLeafInterior_smul_left`
- `PaperLib.Dynamics.not_isElectronLikeLeaf_and_isHoleLikeLeaf`, `PaperLib.Dynamics.normalLeafType_translate_of_periodic`
- `PaperLib.Dynamics.not_isTopologicalElectronLeaf_and_isTopologicalHoleLeaf`, `PaperLib.Dynamics.not_isTopologicalElectronLeaf_and_isHoleLikeLeaf`, `PaperLib.Dynamics.not_isTopologicalHoleLeaf_and_isElectronLikeLeaf`, `PaperLib.Dynamics.topologicalLeafType_translate_of_periodic`
- `PaperLib.Dynamics.planarLeafDisc_horizontalUnitCircle`, `PaperLib.Dynamics.normalLeafType_horizontalUnitCircle`, `PaperLib.Dynamics.topologicalLeafType_horizontalUnitCircle`

**Literature-linked results**

- *theorem, close match* — Proves translation equivariance, magnetic-field rescaling invariance, sign reversal under f ↦ -f, and equivalence between normal-gradient and topological electron/hole leaf types. (8 declarations; Dynnikov 1999; Zorich 1984)

**Sources**: [Farber 2004](https://doi.org/10.1090/surv/108), *Topology of Closed One-Forms*; [Molino 1988](https://doi.org/10.1007/978-1-4684-8670-4), *Riemannian Foliations*; [Dynnikov 1999](https://doi.org/10.1070/rm1999v054n01abeh000116), *The geometry of stability regions in Novikov's problem on the semiclassical motion of an electron*; [Zorich 1984](https://doi.org/10.1070/rm1984v039n05abeh004091), *A problem of Novikov on the semiclassical motion of an electron in a uniform almost rational magnetic field*; [Novikov 1982](https://doi.org/10.1070/rm1982v037n05abeh004020), *The Hamiltonian formalism and a many-valued analogue of Morse theory*


### Height Critical Points and Geometry of Schwarz's P-Surface

`PaperLib.Dynamics.Surface.NovikovSection.SchwarzPGeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/NovikovSection/SchwarzPGeometry.lean) · 14 public theorems · 3 definitions · 1,366 lines

Differential-topological and analytic geometry of linear height functionals `⟨H, ·⟩` on triply-periodic level surfaces in `𝕋³ = ℝ³ / ℤ³`, specialized to Schwarz's P-surface `zeroSurface unitTorusCos`:

1. **Height critical points (`heightCritPoints H f`)**: definition as the torus projection of `{x ∈ periodicLift (zeroSurface f) | ∃ c : ℝ, gradient (f ∘ torusProj) x = c • H}`, membership criteria, nonzero scaling and negation invariance, and equivalence with `Function.planeGradient H (f ∘ torusProj) x = 0` when `‖H‖ = 1`.
2. **Path-connectedness and topological rank of Schwarz's P-surface**: explicit quarter-integer grid paths and cosine-branch homotopy proving `isPathConnected_periodicLift_unitTorusCos` and `topologicalRank_zeroSurface_unitTorusCos = 3`.
3. **Absence of height local extrema**: full proof (under standard Lean axioms) of `hasNoHeightLocalExtrema_periodicLift_unitTorusCos` across non-critical points (tangent-plane perturbation), ordinary saddles (strictly indefinite bordered Hessian on `(∇F)ᗮ`), and monkey saddles (`cos = 0`, cubic harmonic perturbation).
4. **Sharp four-saddle upper bound**: proof that `heightCritPoints H unitTorusCos` is finite with `ncard ≤ 4` for every `H ≠ 0`, attained with equality `ncard = 4` at `H = e₂`.

**Main definitions**

- `PaperLib.Dynamics.heightCritPoints`

**Main results**

- `PaperLib.Dynamics.mem_heightCritPoints_iff`, `PaperLib.Dynamics.torusProj_mem_heightCritPoints_iff`, `PaperLib.Dynamics.heightCritPoints_subset_zeroSurface`, `PaperLib.Dynamics.heightCritPoints_smul_left`, `PaperLib.Dynamics.heightCritPoints_neg_left`, `PaperLib.Dynamics.torusProj_mem_heightCritPoints_iff_planeGradient_eq_zero`
- `PaperLib.Dynamics.hasGradientAt_unitTorusCos_comp`, `PaperLib.Dynamics.gradient_unitTorusCos_comp_apply`, `PaperLib.Dynamics.isPathConnected_periodicLift_unitTorusCos`, `PaperLib.Dynamics.topologicalRank_zeroSurface_unitTorusCos`, `PaperLib.Dynamics.hasNoHeightLocalExtrema_periodicLift_unitTorusCos`, `PaperLib.Dynamics.heightCritPoints_unitTorusCos_finite_and_ncard_le_four`, `PaperLib.Dynamics.heightCritPoints_unitTorusCos_e2_ncard`

**Literature-linked results**

- *theorem, close match* — Proves topological rank 3, absence of local height extrema, and the sharp upper bound of at most four height critical points on the cosine Schwarz P Fermi surface. (6 declarations; Dynnikov 1999; Karcher 1989; Novikov 1982)

**Sources**: [Farber 2004](https://doi.org/10.1090/surv/108), *Topology of Closed One-Forms*; [Molino 1988](https://doi.org/10.1007/978-1-4684-8670-4), *Riemannian Foliations*; [Dynnikov 1999](https://doi.org/10.1070/rm1999v054n01abeh000116), *The geometry of stability regions in Novikov's problem on the semiclassical motion of an electron*; [Karcher 1989](https://doi.org/10.1007/bf01165824), *The triply periodic minimal surfaces of Alan Schoen and their constant mean curvature companions*; [Novikov 1982](https://doi.org/10.1070/rm1982v037n05abeh004020), *The Hamiltonian formalism and a many-valued analogue of Morse theory*


### Coxeter's `{4,6 | 4}` Skew Polyhedron (`μ`-Cube) and the Levitt–Yoccoz Gasket

`PaperLib.Dynamics.Surface.NovikovSection.SkewPolyhedron` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/NovikovSection/SkewPolyhedron.lean) · 96 public theorems · 19 definitions · 1,298 lines

Piecewise-linear defining potential, torus level surface, horizontal cylinder leaves, and Levitt–Yoccoz ternary gasket recursion for Coxeter's `{4,6 | 4}` regular skew apeirohedron (`μ`-cube):

1. **Median of three and the `1`-periodic tent function**: `midThree` with symmetry, order equivariance, and continuity; `tentFunc` (`g(t) = |2{t} - 1|`) with `ℤ`-periodicity, half-period reflection `g(t + 1/2) = 1 - g(t)`, local affine formulas, and continuity on `ℝ`.
2. **Coxeter's `μ`-cube potential and torus surface**: `halfPeriodVec`, `allOnesInt`, `muCubePotential`, `muCubePotentialTorus`, and `muCubeSurface ⊆ 𝕋³`; path-connectedness of `periodicLift muCubeSurface` and `muCubeSurface`, `topologicalRank muCubeSurface = 3`, generic absence of height local extrema (`H 0 * H 1 * H 2 ≠ 0`), and sharpness at `H = e₂` via the horizontal face center `(0, 1/2, 1/4)`.
3. **Horizontal square cylinder leaves**: `muCubeHorizontalSquare` as a `liftedLeaf` and `IsEssentialCylinderLeaf` of electron-like `topologicalLeafType = 1`, its half-period translate as an `IsEssentialCylinderLeaf`, and `¬ IsStabilityZoneSoul muCubeSurface 0`.
4. **Levitt–Yoccoz gasket recursion**: `coordSum`, `lyChild0`, `lyChild1`, `lyChild2`, `lySeed`, `IsLYReachable`, `lySoul`, and `IsMuCubeSoul`, with negation invariance and explicit low-depth witnesses (`![1, 0, 0]`, `![1, 1, 1]`, `![2, 2, 1]`, `![1, -1, 1]`).

**Main definitions**

- `PaperLib.Dynamics.midThree`, `PaperLib.Dynamics.tentFunc`, `PaperLib.Dynamics.halfPeriodVec`, `PaperLib.Dynamics.allOnesInt`, `PaperLib.Dynamics.muCubePotential`, `PaperLib.Dynamics.muCubePotentialTorus`, `PaperLib.Dynamics.muCubeSurface`, `PaperLib.Dynamics.muCubeHorizontalSquare`
- `PaperLib.Dynamics.coordSum`, `PaperLib.Dynamics.lyChild0`, `PaperLib.Dynamics.lyChild1`, `PaperLib.Dynamics.lyChild2`, `PaperLib.Dynamics.lySeed`, `PaperLib.Dynamics.IsLYReachable`, `PaperLib.Dynamics.lySoul`, `PaperLib.Dynamics.IsMuCubeSoul`

**Main results**

- `PaperLib.Dynamics.midThree_order_reversing`, `PaperLib.Dynamics.midThree_one_sub`, `PaperLib.Dynamics.midThree_neg`, `PaperLib.Dynamics.continuous_midThree`, `PaperLib.Dynamics.Continuous.midThree`
- `PaperLib.Dynamics.tentFunc_periodic_one`, `PaperLib.Dynamics.tentFunc_add_int`, `PaperLib.Dynamics.tentFunc_add_half`, `PaperLib.Dynamics.tentFunc_nonneg`, `PaperLib.Dynamics.tentFunc_le_one`, `PaperLib.Dynamics.continuous_tentFunc`
- `PaperLib.Dynamics.two_smul_halfPeriodVec`, `PaperLib.Dynamics.isPathConnected_periodicLift_muCubeSurface`, `PaperLib.Dynamics.isPathConnected_muCubeSurface`, `PaperLib.Dynamics.topologicalRank_muCubeSurface`, `PaperLib.Dynamics.not_isLocalExtrema_muCubeSurface_of_mul_ne_zero`, `PaperLib.Dynamics.isLocalMaxOn_muCubeSurface_faceCenter`, `PaperLib.Dynamics.not_hasNoHeightLocalExtrema_periodicLift_muCubeSurface`
- `PaperLib.Dynamics.isJordanCurve_muCubeHorizontalSquare`, `PaperLib.Dynamics.liftedLeaf_muCubeHorizontalSquare`, `PaperLib.Dynamics.isEssentialCylinderLeaf_muCubeHorizontalSquare`, `PaperLib.Dynamics.planarLeafDisc_muCubeHorizontalSquare`, `PaperLib.Dynamics.topologicalLeafType_muCubeHorizontalSquare`, `PaperLib.Dynamics.muCubeHorizontalSquare_translate_halfPeriodVec`, `PaperLib.Dynamics.isEssentialCylinderLeaf_muCubeHorizontalSquare_translate_halfPeriodVec`, `PaperLib.Dynamics.not_isStabilityZoneSoul_muCubeSurface_zero`
- `PaperLib.Dynamics.IsLYReachable.neg`, `PaperLib.Dynamics.IsMuCubeSoul.neg`

**Literature-linked results**

- *theorem, exact match* — Proves lattice periodicity, half-period antiperiodicity, topological rank 3, horizontal square cylinder leaf properties, and symmetry/seed formulas for stability-zone souls of the {4, 6 | 4} skew polyhedron. (10 declarations; De Leo & Dynnikov 2008; Levitt 1993)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Farber 2004](https://doi.org/10.1090/surv/108), *Topology of Closed One-Forms*; [De Leo & Dynnikov 2008](https://doi.org/10.1007/s10711-008-9298-1), *Geometry of plane sections of the infinite regular skew polyhedron {4, 6 | 4}*; [Levitt 1993](https://doi.org/10.1007/bf01244321), *La dynamique des pseudogroupes de rotations*


### Combinatorial Origamis, Euler–Genus Stratum Identity, and Origami Coverings

`PaperLib.Dynamics.Surface.Origami` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/Origami.lean) · 96 public theorems · 19 definitions · 951 lines

This module develops combinatorial origamis (square-tiled translation surfaces) on arbitrary and finite square sets, monodromy groups, corner commutator cycles and vertices, vertex ramification indices and Abelian differential zero orders, parity of $|\mathrm{Sq}| - |V(O)|$, topological genus and the stratum identity $\sum_v k_O(v) + 2 = 2 g(O)$, origami coverings and translation automorphisms, monodromy lifting and square-fiber equivalences over connected bases, and the combinatorial Riemann–Hurwitz formula.

**Main declarations**

- `Dynamics.Origami`, `Dynamics.Origami.trivial`, `Dynamics.Origami.twoSquareId`, `Dynamics.Origami.monodromySubgroup`, `Dynamics.Origami.IsConnected`: combinatorial origamis, standard witnesses, monodromy subgroup $\langle \sigma_a, \sigma_b \rangle$, and connectedness.
- `Dynamics.Origami.cornerPerm`, `Dynamics.Origami.Vertices`, `Dynamics.Origami.vertexMk`, `Dynamics.Origami.vertexRamification`, `Dynamics.Origami.vertexZeroOrder`, `Dynamics.Origami.genus`: corner commutator $\sigma_c = \sigma_a^{-1} \sigma_b^{-1} \sigma_a \sigma_b$, vertex orbit quotient, ramification index $e_O(v)$, zero order $k_O(v)$, and genus.
- `Dynamics.Origami.sum_vertexRamification_eq_card`, `Dynamics.Origami.sum_vertexZeroOrder_add_card_vertices`, `Dynamics.Origami.card_vertices_le_card`, `Dynamics.Origami.card_vertices_eq_orbitCount`, `Dynamics.Origami.sign_cornerPerm`, `Dynamics.Origami.even_card_sub_card_vertices`, `Dynamics.Origami.two_mul_genus`, `Dynamics.Origami.sum_vertexZeroOrder_add_two_eq_two_mul_genus`: orbit-sum identity, parity of $|\mathrm{Sq}| - |V(O)|$, and stratum identity.
- `Dynamics.Origami.IsCovering`, `Dynamics.Origami.unitProjection`, `Dynamics.Origami.IsTranslationAut`, `Dynamics.Origami.autSubgroup`, `Dynamics.Origami.IsCovering.vertexMap`, `Dynamics.Origami.IsCovering.vertexBranchingIndex`, `Dynamics.Origami.IsCovering.fiberEquiv`, `Dynamics.Origami.IsCovering.card_eq_card_mul_fiber_card`, `Dynamics.Origami.IsCovering.sum_vertexBranchingIndex_fiber_eq`, `Dynamics.Origami.IsCovering.riemann_hurwitz_int`, `Dynamics.Origami.IsCovering.riemann_hurwitz_nat`: origami coverings, translation automorphisms, relative vertex branching, fiber equivalences, and combinatorial Riemann–Hurwitz formula.

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Miranda 1995](https://doi.org/10.1090/gsm/005), *Algebraic Curves and Riemann Surfaces*; [Schmithüsen 2004](https://doi.org/10.1080/10586458.2004.10504555), *An Algorithm for Finding the Veech Group of an Origami*; [Forster 1981](https://doi.org/10.1007/978-1-4612-5961-9), *Lectures on Riemann Surfaces*


### The Ornithorynque Origami $M_4$: Automorphisms, Full Veech Group, and Zero-Holonomy Action

`PaperLib.Dynamics.Surface.Ornithorynque` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/Ornithorynque.lean) · 94 public theorems · 49 definitions · 1,386 lines

Construction and analysis of the $12$-square genus-$4$ Ornithorynque origami $M_4$ in $\mathcal{H}(2, 2, 2)$ (Matheus–Weitze-Schmithüsen / Matheus–Yoccoz) on `Fin 12`: connectedness, six vertices $A_1, A_2, A_3, \mathbf{X}_1, \mathbf{Y}_1, \mathbf{Z}_1$, genus $4$, degree-$3$ normal covering $\pi_2 : M_4 \to T_2$, $\mathrm{Aut}(M_4) \cong \mathbb{Z}/3\mathbb{Z}$, full Veech group $\mathrm{SL}(M_4) = \mathrm{SL}_2(\mathbb{Z})$, $A_3$-rigidity, explicit $6$-element integer basis of $H_1^{(0)}(M_4; K)$ over any characteristic-zero field $K$, exact $48$-element $\mathrm{SL}_2(\mathbb{Z}/3\mathbb{Z}) \times \{\pm 1\}$ action parametrization, sharp trivial-action characterization, singularity-permuting counterexample $\widetilde{A}^3 \widetilde{B}^3$, and Kontsevich–Zorich / subdivision corollaries.

**Main declarations**

- Combinatorics & covering: `ornithorynque`, `isConnected_ornithorynque`, `ornithorynqueA1`–`Z1`, `ornithorynqueVerticesEquiv`, `card_vertices_ornithorynque`, `genus_ornithorynque`, `vertexRamification_ornithorynque`, `vertexZeroOrder_ornithorynque`, `ornithorynqueProj`, `isCovering_ornithorynqueProj`, `isNormalCovering_ornithorynqueProj`, `ornithorynqueAutGen`, `card_autSubgroup_ornithorynque`, `autSubgroup_eq_one_of_fix_A3`.
- Veech group & rigidity: `ornithorynqueLiftA`, `ornithorynqueLiftB`, `veechSubgroup_ornithorynque`, `exists_autToAff_mul_mem_closure_ornithorynque`, `ornithorynque_fix_A1_A2_of_fix_A3`.
- Zero-holonomy action & corollaries: `ornithorynqueH0Chain`, `ornithorynqueH0Basis`, `ornithorynqueMatA`, `ornithorynqueMatB`, `ornithorynqueMatZ`, `ornithorynque_acts_trivially_zeroHolonomy_iff`, `ornithorynque_acts_trivially_zeroHolonomy_iff_fix_A123`, `ornithorynque_acts_trivially_of_mem_Gamma3_of_fix_all`, `ornithorynque_exists_trivial_action_not_fixing_singularities`, `exists_affInvariant_isotropic_subspace_of_ornithorynque`, `finrank_zeroHolonomySubmodule_ornithorynque_subdivide`.

**Sources**: [Viana 2014](https://doi.org/10.1017/cbo9781139976602), *Lectures on Lyapunov Exponents*; [Farkas & Kra 1992](https://doi.org/10.1007/978-1-4612-2034-3), *Riemann Surfaces*; [Matheus & Yoccoz 2010](https://doi.org/10.3934/jmd.2010.4.453), *The action of the affine diffeomorphisms on the relative homology group of certain exceptionally symmetric origamis*; [Forni, Matheus & Zorich 2011](https://doi.org/10.3934/jmd.2011.5.285), *Square-tiled cyclic covers*


### Planar Coordinate, One-Prong Spine, and Four-Prong Saddle Singular Foliations

`PaperLib.Dynamics.Surface.PlanarFoliation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/PlanarFoliation.lean) · 37 public theorems · 12 definitions · 905 lines

This module constructs concrete singular foliations on `ℝ × ℝ` accompanying `PaperLib.Dynamics.Surface.SingularFoliation`:

1. `Dynamics.planarHorizontalFoliation` and `Dynamics.planarVerticalFoliation`: the regular coordinate-line foliations (`Sing = ∅`, `P ≡ 2`, `I = 0`, `2` global plaque separatrices at every point), intertwined by `Homeomorph.prodComm ℝ ℝ`.
2. `Dynamics.planarOneProngFoliation`: the planar `1`-prong spine given by level sets of `φ(x, y) = √(x² + y²) - x`, with `Sing = {(0, 0)}`, `P(0, 0) = 1`, `I = 1`, and `1` plaque separatrix at `(0, 0)` both globally and on every open square `(-r, r)²`.
3. `Dynamics.planarFourProngFoliation`: the planar `4`-prong hyperbolic saddle `x y = const` with merged coordinate axes at `(0, 0)`, `Sing = {(0, 0)}`, `P(0, 0) = 4`, `I = -2`, and `4` plaque separatrices at `(0, 0)` both globally and on every open square `(-r, r)²`.
4. Explicit transverse/non-transverse arc, leaf-isotopic/non-leaf-isotopic arc, and adapted sphere (`χ = 2`), torus (`χ = 0`), and genus-`2` (`χ = -2`) `FoliatedRectComplex` witnesses.

**Main declarations**

- `Dynamics.ncard_punctured_eq_two_of_retraction`: topological retraction criterion showing that puncturing a plaque parametrized by a real subset with two nonempty preconnected sides yields exactly two connected components.
- `Dynamics.planarHorizontalFoliation`, `Dynamics.planarVerticalFoliation`: regular horizontal and vertical coordinate singular foliations on `ℝ × ℝ`.
- `Dynamics.planarSpinePotential`, `Dynamics.planarOneProngFoliation`: planar `1`-prong spine level-set potential `√(x² + y²) - x` and singular foliation on `ℝ × ℝ`.
- `Dynamics.planarFourProngLeaf`, `Dynamics.planarFourProngFoliation`: planar `4`-prong hyperbolic saddle leaves and singular foliation on `ℝ × ℝ`.
- `Dynamics.instNontrivialFoliatedRectComplexPlanarHorizontal`, `Dynamics.exists_foliatedRectComplex_sphere_torus_genusTwo`: nontriviality and closed-surface realization witnesses for `Dynamics.FoliatedRectComplex`.

**Sources**: [Casson & Bleiler 1988](https://doi.org/10.1017/cbo9780511623912), *Automorphisms of Surfaces after Nielsen and Thurston*; [Strebel 1984](https://doi.org/10.1007/978-3-662-02414-0), *Quadratic Differentials*; [Thurston 1988](https://doi.org/10.1090/s0273-0979-1988-15685-6), *On the geometry and dynamics of diffeomorphisms of surfaces*


### Constructive Euclidean Polygon Gluings

`PaperLib.Dynamics.Surface.PolygonGluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/PolygonGluing.lean) · 16 public theorems · 16 definitions · 745 lines

Constructive polygonal presentation of translation and half-translation surfaces (of finite or infinite topological type) obtained by gluing an at most countable collection of compact simply connected planar polygons in `ℂ` along paired boundary segments via translations or point reflections.

**Main definitions**

- `PaperLib.Dynamics.EuclideanPolygonGluing`: countable system of compact simply connected planar polygons in `ℂ` with a fixed-point-free involutive boundary-segment pairing by translations (`sideFlip = false`) or point reflections (`sideFlip = true`).
- `PaperLib.Dynamics.EuclideanPolygonGluing.IsPureTranslation`: pure translation gluing predicate (`∀ e, G.sideFlip e = false`).
- `PaperLib.Dynamics.EuclideanPolygonGluing.HasSimplePolygonalPieces`: simple closed `n + 3`-gon boundary cycle predicate on every polygonal piece.
- `PaperLib.Dynamics.EuclideanPolygonGluing.DisjointPieces`, `PaperLib.Dynamics.EuclideanPolygonGluing.SideRel`, `PaperLib.Dynamics.EuclideanPolygonGluing.gluingSetoid`, `PaperLib.Dynamics.EuclideanPolygonGluing.FullQuotient`, `PaperLib.Dynamics.EuclideanPolygonGluing.quotMk`: disjoint union of polygonal pieces, boundary identification relation, induced setoid, quotient space, and canonical quotient projection.
- `PaperLib.Dynamics.EuclideanPolygonGluing.vertexPieceSet`, `PaperLib.Dynamics.EuclideanPolygonGluing.vertexQuotientSet`, `PaperLib.Dynamics.EuclideanPolygonGluing.infiniteDegreeVertexSet`, `PaperLib.Dynamics.EuclideanPolygonGluing.ConstructiveCarrier`, `PaperLib.Dynamics.EuclideanPolygonGluing.VertexFreeCarrier`: vertex loci and surface carriers obtained by removing infinite-degree vertices or all vertex orbits.
- `PaperLib.Dynamics.EuclideanPolygonGluing.EdgeAdj`: combinatorial edge-pairing adjacency on polygon indices.

**Main results**

- `PaperLib.Dynamics.EuclideanPolygonGluing.isPureTranslation_iff`, `PaperLib.Dynamics.EuclideanPolygonGluing.hasSimplePolygonalPieces_iff`, `PaperLib.Dynamics.EuclideanPolygonGluing.sideRel_iff`, `PaperLib.Dynamics.EuclideanPolygonGluing.quotMk_eq_iff`, `PaperLib.Dynamics.EuclideanPolygonGluing.mem_vertexPieceSet_iff`, `PaperLib.Dynamics.EuclideanPolygonGluing.mem_vertexQuotientSet_iff`, `PaperLib.Dynamics.EuclideanPolygonGluing.mem_infiniteDegreeVertexSet_iff`, `PaperLib.Dynamics.EuclideanPolygonGluing.edgeAdj_iff`: characterization equivalences.
- `PaperLib.Dynamics.EuclideanPolygonGluing.sideRel_symm`, `PaperLib.Dynamics.EuclideanPolygonGluing.edgeAdj_symm`: symmetry of `SideRel` and `EdgeAdj`.
- `PaperLib.Dynamics.EuclideanPolygonGluing.pairedSide_sub_eq`, `PaperLib.Dynamics.EuclideanPolygonGluing.pairedSide_add_eq`: translation and point-reflection identities along paired boundary segments.
- `PaperLib.Dynamics.EuclideanPolygonGluing.continuous_quotMk`, `PaperLib.Dynamics.EuclideanPolygonGluing.quotMk_eq_of_sideRel`, `PaperLib.Dynamics.EuclideanPolygonGluing.quotMk_interior_not_mem_vertexQuotientSet`: quotient continuity, boundary identification, and exclusion of polygon interiors from the vertex locus.
- `PaperLib.Dynamics.EuclideanPolygonGluing.preconnected_of_edgeChain_and_converse`: combinatorial edge-chain connectivity implies preconnectedness of the full glued quotient, and preconnectedness of the vertex-free carrier implies combinatorial edge-chain connectivity.

**Literature-linked results**

- *theorem, close match* — Boundary-identification symmetry, translation/point-reflection identities, vertex-locus characterizations, quotient continuity, edge-adjacency symmetry, and equivalence between combinatorial edge-chain connectivity and preconnectedness. (16 declarations; Zorich 2007)

**Sources**: [Zorich 2007](https://doi.org/10.1007/978-3-540-31347-2_13), *Flat Surfaces*


### Planar Polysquare Regions, Origami Streets, Symmetries, and Boundary Gluing

`PaperLib.Dynamics.Surface.Polysquare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/Polysquare.lean) · 117 public theorems · 37 definitions · 1,039 lines

Planar polysquare regions on $\mathbb{Z}^2$ with optional horizontal and vertical interior walls, street orbits/lengths/LCM and orientation symmetries on `Dynamics.Origami`, and canonical boundary gluing `PolysquareRegion.toOrigami`.

**Main declarations**

- `Dynamics.atomicSquareSet`, `Dynamics.SharesCorner`, `Dynamics.SharesHorizEdge`, `Dynamics.SharesVertEdge`, `Dynamics.SharesEdge`, `Dynamics.SharesCorner.inter_atomicSquareSet`, `Dynamics.disjoint_or_sharesCorner_or_sharesEdge_of_ne`: closed unit grid squares and planar disjoint / corner / edge trichotomy.
- `Dynamics.PolysquareRegion`, `Dynamics.PolysquareRegion.CanStepHoriz`, `Dynamics.PolysquareRegion.CanStepVert`, `Dynamics.PolysquareRegion.CanStep`, `Dynamics.PolysquareRegion.IsConnected`, `Dynamics.unitSquareRegion`, `Dynamics.lShapeRegion`, `Dynamics.fiveSquareRegion`, `Dynamics.twoDisjointSquareRegion`: planar polysquare regions with wall barriers, unblocked step adjacency, connectivity, and standard witnesses.
- `Dynamics.Origami.horizStreet`, `Dynamics.Origami.vertStreet`, `Dynamics.Origami.horizStreetLength`, `Dynamics.Origami.vertStreetLength`, `Dynamics.Origami.streetLCM`, `Dynamics.Origami.monodromySubgroup_eq_closure_σb_mul`, `Dynamics.Origami.IsConnected.not_invariant_proper_finset`, `Dynamics.Origami.transpose`, `Dynamics.Origami.reflectHoriz`, `Dynamics.Origami.reflectVert`: street orbits and lengths, street-LCM, monodromy generator equivalence, proper-finset non-invariance, and origami symmetries.
- `Dynamics.PolysquareRegion.toOrigami`, `Dynamics.PolysquareRegion.IsConnected.isConnected_toOrigami`, `Dynamics.isConnected_unitSquareRegion_toOrigami`, `Dynamics.streetLCM_unitSquareRegion_toOrigami`, `Dynamics.isConnected_lShapeRegion_toOrigami`, `Dynamics.streetLCM_lShapeRegion_toOrigami`, `Dynamics.card_vertices_lShapeRegion_toOrigami`, `Dynamics.genus_lShapeRegion_toOrigami`: canonical boundary gluing and unit-square / L-shape computations.

**Sources**: [Tabachnikov 2005](https://doi.org/10.1090/stml/030), *Geometry and Billiards*; [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Zorich 2007](https://doi.org/10.1007/978-3-540-31347-2_13), *Flat Surfaces*; [Bainbridge 2010](https://doi.org/10.1007/s00039-010-0065-8), *Billiards in L-Shaped Tables with Barriers*


### General `p`-Prong Orientation-Preserving Affine Saddles, Semigroup Law, and Fixed-Point Indices

`PaperLib.Dynamics.Surface.ProngSaddle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/ProngSaddle.lean) · 20 public theorems · 1 definitions · 1,159 lines

Flags: 1 formalization caveat

This module constructs the global branch-cut-free orientation-preserving `p`-prong affine saddle normal forms `Dynamics.prongSaddlePos p lam j : ℂ → ℂ` for arbitrary prong counts `p` (covering both even and odd prong multiplicities `p ≥ 2`, such as `3`-prong singularities of quadratic differentials), establishes their exact composition and iterate semigroup laws, proves compatibility with the `(2k + 2)`-prong normal form `Dynamics.affineSaddlePos`, and computes their boundary circle mapping degrees and intrinsic Poincaré–Hopf fixed-point indices.

**Main declarations**

- `Dynamics.prongSaddlePos`, `Dynamics.prongSaddlePos_def`, `Dynamics.prongSaddlePos_zero`: branch-cut-free `p`-prong orientation-preserving affine saddle normal form on `ℂ`.
- `Dynamics.prongSaddlePos_two_mul_succ`: exact specialization to `Dynamics.affineSaddlePos` at even prong count `2 * (k + 1)` and even prong shift `2 * j`.
- `Dynamics.continuous_prongSaddlePos`, `Dynamics.prongSaddlePos_one_zero`, `Dynamics.prongSaddlePos_comp_apply`, `Dynamics.prongSaddlePos_iterate`, `Dynamics.affineSaddlePos_iterate`: continuity, identity at `(1, 0)`, composition semigroup law, and exact `m`-fold iterate formulas.
- `Dynamics.prongSaddlePos_pow`, `Dynamics.prongSaddlePos_eq_self_iff`: `p`-th power identity and uniqueness of the fixed point `0` for `1 < lam`.
- `Dynamics.circleDegree_prongSaddlePos_zero_rot`, `Dynamics.vectorFieldIndex_prongSaddlePos_zero_rot`, `Dynamics.circleDegree_prongSaddlePos_nonzero_rot`, `Dynamics.vectorFieldIndex_prongSaddlePos_nonzero_rot`, `Dynamics.vectorFieldIndex_threeProngSaddle_zero_rot`, `Dynamics.vectorFieldIndex_threeProngSaddle_one_rot`: boundary circle mapping degrees, intrinsic Poincaré–Hopf fixed-point indices for all `2 ≤ p`, and concrete `3`-prong witnesses.

**Sources**: [Strebel 1984](https://doi.org/10.1007/978-3-662-02414-0), *Quadratic Differentials*; [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Gerber & Katok 1982](https://doi.org/10.24033/asens.1424), *Smooth models of Thurston's pseudo-Anosov maps*; [Thurston 1988](https://doi.org/10.1090/s0273-0979-1988-15685-6), *On the geometry and dynamics of diffeomorphisms of surfaces*


### Pseudo-Anosov Prong Saddle Fixed-Point Indices, Equi-Cycle Permutations, and Pole-Free Covers

`PaperLib.Dynamics.Surface.PseudoAnosovIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/PseudoAnosovIndex.lean) · 57 public theorems · 9 definitions · 1,449 lines

This module develops three reusable components for fixed-point index computations of surface homeomorphisms and pseudo-Anosov maps:

1. **Local `(2k + 2)`-prong affine saddle normal forms and fixed-point indices (`namespace Dynamics`)**: Lifting the planar hyperbolic stretch `(x, y) ↦ (r x, r⁻¹ y)` (`1 < r`) along the branched covering `z ↦ z ^ (k + 1)` yields the continuous orientation-preserving affine saddle maps `Dynamics.affineSaddlePos k r j : ℂ → ℂ` (for separatrix rotation shift `j : ℤ`) together with their orientation-reversing counterparts `Dynamics.affineSaddleRevPos k r` (fixing the positive real separatrix) and `Dynamics.affineSaddleRevNeg k r` (reversing orientation with half-prong rotation `π / (k + 1)`). We establish global continuity, the exact `(k + 1)`-power branched-cover lift identities, uniqueness of the fixed point `0`, and exact values of both the boundary circle mapping degree `ContinuousMap.circleDegree` and the intrinsic local Poincaré–Hopf index `PaperLib.PoincareHopf.vectorFieldIndex` at `0` for `z ↦ φ z - z`:
- `1 - 2 * (k + 1)` for `affineSaddlePos k r j` when `(k + 1 : ℤ) ∣ j`;
- `1` for `affineSaddlePos k r j` when `¬ (k + 1 : ℤ) ∣ j`;
- `-1` for `affineSaddleRevPos k r`;
- `1` for `affineSaddleRevNeg k r`.
2. **Equi-cycle permutation theorem (`namespace Equiv.Perm`)**: If a permutation `σ : Equiv.Perm α` satisfies `∀ m x, (σ ^ m) x = x → σ ^ m = 1`, then every `x : α` has minimal period `orderOf σ`, and when `α` is finite, `orderOf σ ∣ Fintype.card α`.
3. **Pole-free orientation double-cover stratum bounds (`namespace Dynamics`)**: For an admissible quadratic stratum profile `(g, μ)` (`Dynamics.IsAdmissibleQuadStratum g μ`) with `∀ s, 0 < μ s`, we prove `oddSingularityCard μ ≤ 4 * g - 4`, `doubleCoverGenus g μ ≤ 4 * g - 3`, `2 * (doubleCoverGenus g μ - g) ≤ 6 * g - 6`, `Fintype.card (LiftedSingularity μ) ≤ 4 * g - 4`, `doubleCoverGenus g μ = 4 * g - 3 ↔ ∀ s, μ s = 1`, and `0 < liftedAbelianOrder μ x`, together with concrete genus-`2` witnesses.

**Main declarations**

- `Dynamics.saddleRadius`, `Dynamics.saddleDeflection`, `Dynamics.saddleAngle`, `Dynamics.affineSaddlePos`, `Dynamics.affineSaddleRevPos`, `Dynamics.affineSaddleRevNeg`: polar amplitude, angular deflection, lifted angle, and global `(2k + 2)`-prong affine saddle normal forms on `ℂ`.
- `Dynamics.continuous_affineSaddlePos`, `Dynamics.continuous_affineSaddleRevPos`, `Dynamics.continuous_affineSaddleRevNeg`, `Dynamics.affineSaddlePos_pow_succ`, `Dynamics.affineSaddleRevPos_pow_succ`, `Dynamics.affineSaddleRevNeg_pow_succ`, `Dynamics.affineSaddlePos_eq_self_iff`, `Dynamics.affineSaddleRevPos_eq_self_iff`, `Dynamics.affineSaddleRevNeg_eq_self_iff`: continuity, branched-cover lift identities, and unique fixed point at `0`.
- `Dynamics.normalizeCircleField`, `Dynamics.normalizeCircleField_def`, `Dynamics.normalizeCircleField_apply`, `Dynamics.circleDegree_normalize_eq_of_homotopy`, `Dynamics.circleDegree_normalize_eq_of_linear_ne_zero`, `Dynamics.circleDegree_eq_normalize`, `Dynamics.vectorFieldIndex_zero_eq_normalize`, `Dynamics.circleDegree_normalize_neg_id`, `Dynamics.circleDegree_normalize_zpow`, `Dynamics.circleDegree_affineSaddlePos_zero_rot`, `Dynamics.vectorFieldIndex_affineSaddlePos_zero_rot`, `Dynamics.circleDegree_affineSaddlePos_nonzero_rot`, `Dynamics.vectorFieldIndex_affineSaddlePos_nonzero_rot`, `Dynamics.circleDegree_affineSaddleRevPos`, `Dynamics.vectorFieldIndex_affineSaddleRevPos`, `Dynamics.circleDegree_affineSaddleRevNeg`, `Dynamics.vectorFieldIndex_affineSaddleRevNeg`: circle field normalization helpers, boundary circle degrees, and Poincaré–Hopf indices.
- `Equiv.Perm.minimalPeriod_eq_orderOf_of_fixedPt_imp_eq_one`, `Equiv.Perm.orderOf_dvd_card_of_fixedPt_imp_eq_one`, `Equiv.Perm.equiCycleTwoThreeCycles`, `Equiv.Perm.equiCycle_witness_fin_six`, `Equiv.Perm.not_fixedPt_imp_eq_one_swap_fin_three`: equi-cycle permutation theorem and witnesses.
- `Dynamics.two_mul_doubleCoverGenus_sub_two_mul_eq`, `Dynamics.two_le_genus_of_pos`, `Dynamics.oddSingularityCard_le_of_pos`, `Dynamics.doubleCoverGenus_le_of_pos`, `Dynamics.two_mul_doubleCoverGenus_sub_le_of_pos`, `Dynamics.card_liftedSingularity_le_of_pos`, `Dynamics.doubleCoverGenus_eq_four_mul_sub_three_iff`, `Dynamics.liftedAbelianOrder_pos_of_pos`, `Dynamics.genusTwoQuadrupleOneOrder`, `Dynamics.poleFree_doubleCover_genus_two_witness`: pole-free orientation double-cover stratum bounds, equality characterization, and witnesses.

**Sources**: [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Gerber & Katok 1982](https://doi.org/10.24033/asens.1424), *Smooth models of Thurston's pseudo-Anosov maps*; [Thurston 1988](https://doi.org/10.1090/s0273-0979-1988-15685-6), *On the geometry and dynamics of diffeomorphisms of surfaces*; [Masur & Smillie 1993](https://doi.org/10.1007/bf02565820), *Quadratic differentials with prescribed singularities and pseudo-Anosov diffeomorphisms*


### Orbit Sub-Origamis, Pullback Origamis, and Abhyankar–Hurwitz Ramification

`PaperLib.Dynamics.Surface.Pullback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/Pullback.lean) · 50 public theorems · 8 definitions · 818 lines

This module develops monodromy-orbit restrictions (`Dynamics.Origami.orbitSuborigami`) of combinatorial origamis, the pullback origami (`Dynamics.Origami.pullback`, or fake fibre product on connected components) of two origami coverings $\pi_1 : O_1 \to B$ and $\pi_2 : O_2 \to B$ over a common base origami $B$, its canonical covering projections onto $O_1$, $O_2$, and $B$, a fiber-linking criterion for connectedness of `Dynamics.Origami.pullback` alongside both connected and disconnected pullback witnesses (`Dynamics.Origami.twoSquareDoubleCover`, `Dynamics.Origami.twoSquareVerticalCover`), the exact $\mathrm{lcm}$ vertex ramification formula on arbitrary square sets, and the Abhyankar–Hurwitz $\gcd$ joint vertex-fiber cardinality formula on finite square sets.

**Main declarations**

- `Dynamics.Origami.orbitSuborigami`, `Dynamics.Origami.isCovering_orbitSuborigami_val`, `Dynamics.Origami.isConnected_orbitSuborigami`: restriction $O|_{M(O) \cdot s_0}$ of an origami to a monodromy orbit, its subtype covering map into $O$, and its unconditional connectedness.
- `Dynamics.Origami.PullbackSq`, `Dynamics.Origami.pullback`, `Dynamics.Origami.pullbackFst`, `Dynamics.Origami.pullbackSnd`, `Dynamics.Origami.pullbackBase`, `Dynamics.Origami.isCovering_pullbackFst`, `Dynamics.Origami.isCovering_pullbackSnd`, `Dynamics.Origami.isCovering_pullbackBase`: square-level fibre product $\mathrm{Sq}_1 \times_{\mathrm{Sq}_B} \mathrm{Sq}_2$, componentwise pullback origami $O_1 \times_B O_2$, and its three canonical covering projections.
- `Dynamics.Origami.cornerPerm_pullback_zpow_coe`, `Dynamics.Origami.isConnected_pullback`, `Dynamics.Origami.twoSquareDoubleCover`, `Dynamics.Origami.not_isConnected_pullback_self`, `Dynamics.Origami.twoSquareVerticalCover`, `Dynamics.Origami.isConnected_pullback_horizontal_vertical`: componentwise integer-iterate formula for $\sigma_{c, P}^k$, fiber-linking connectedness criterion, disconnected self-pullback witness justifying "fake fibre product", and connected transverse double-cover pullback witness.
- `Dynamics.Origami.vertexRamification_pullback`, `Dynamics.Origami.natCard_jointVertexFiber_pullback`, `Dynamics.Origami.card_filter_jointVertexFiber_pullback`: exact $\mathrm{lcm}$ ramification identity $e_P([x]_P) = \mathrm{lcm}(e_{O_1}([s_1]_{O_1}), e_{O_2}([s_2]_{O_2}))$ on arbitrary square sets and Abhyankar–Hurwitz $\gcd$ joint vertex-fiber count on finite square sets.

**Sources**: [Forster 1981](https://doi.org/10.1007/978-1-4612-5961-9), *Lectures on Riemann Surfaces*; [Miranda 1995](https://doi.org/10.1090/gsm/005), *Algebraic Curves and Riemann Surfaces*; [Schmithüsen 2004](https://doi.org/10.1080/10586458.2004.10504555), *An Algorithm for Finding the Veech Group of an Origami*


### Special Automorphisms of the Rank-Two Free Group and Crisp--Paoluzzi Generation

`PaperLib.Dynamics.Surface.RankTwoAut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/RankTwoAut.lean) · 67 public theorems · 34 definitions · 1,166 lines

Orientation-preserving automorphisms `FreeGroup.specialAutTwo` ($\mathrm{SAut}(F_2)$) of `FreeGroup (Fin 2)`, abelianization to $\mathrm{GL}_2(\mathbb{Z})$ and $\mathrm{SL}_2(\mathbb{Z})$, Crisp--Paoluzzi generation, $\ker(\mathrm{ab}) = \mathrm{Inn}(F_2)$, injectivity of `MulAut.conj`, and commutator conjugacy and centralizer of $c_0 = x_0^{-1} x_1^{-1} x_0 x_1$.

**Main declarations**

- `FreeGroup.cornerWordTwo`, `FreeGroup.cornerWordTwo_ne_one`, `FreeGroup.not_isProperPower_cornerWordTwo`: corner commutator word $x_0^{-1} x_1^{-1} x_0 x_1$.
- `FreeGroup.expVecTwo`, `FreeGroup.abMatrixTwo`, `FreeGroup.abGLTwoHom`, `FreeGroup.specialAutTwo`, `FreeGroup.specialAutTwoToSL`: exponent vector, abelianization homomorphisms, and $\mathrm{SAut}(F_2)$.
- `FreeGroup.cpAutA`, `FreeGroup.cpAutB`, `FreeGroup.cpAutC`, `FreeGroup.cpGenA`, `FreeGroup.cpGenB`, `FreeGroup.cpGenC`, `FreeGroup.closure_cpGen_eq_top`, `FreeGroup.nielsenSwap`: Crisp--Paoluzzi generators and orientation-reversing swap witness.
- `FreeGroup.ker_abGLTwoHom_eq_range_conj`, `FreeGroup.abMatrixTwo_eq_one_iff`, `FreeGroup.conj_injective_two`, `FreeGroup.specialAutTwoToSL_surjective`, `FreeGroup.exists_conj_cornerWordTwo`, `FreeGroup.centralizer_cornerWordTwo`, `FreeGroup.commute_cornerWordTwo_iff`: the five rank-two free-group theorems.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Stillwell 1993](https://doi.org/10.1007/978-1-4612-4372-4), *Classical Topology and Combinatorial Group Theory*; [Nielsen 1917](https://doi.org/10.1007/bf01457113), *Die Isomorphismen der allgemeinen, unendlichen Gruppe mit zwei Erzeugenden*; [Crisp & Paoluzzi 2005](https://doi.org/10.1307/mmj/1114021090), *On the classification of CAT(0) structures for the 4-string braid group*


### Cellular Schreier Homology and First Betti Rank of Origamis

`PaperLib.Dynamics.Surface.SchreierHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/SchreierHomology.lean) · 74 public theorems · 22 definitions · 997 lines

This module develops the cellular first homology $H_1(O; R)$ of a combinatorial origami $O = (\sigma_a, \sigma_b)$ via its dual Schreier cellular chain complex, establishes the multiplicative $1$-cocycle and boundary laws for Fox–Schreier word chains, constructs the explicit $R$-linear isomorphism $H_1(E; R) \simeq_R (\mathrm{Fin}\,2 \to R)$ on the trivial one-square torus origami, and proves the cycle, boundary, and first Betti rank formulas $\dim_K Z_1(O; K) = |\mathrm{Sq}| + 1$, $\dim_K B_1(O; K) = |V(O)| - 1$, and $\dim_K H_1(O; K) = 2 g(O)$ for connected finite origamis over arbitrary fields.

**Main declarations**

- `Dynamics.Origami.freeMonodromyHom`, `Dynamics.Origami.cornerWord`: free-group monodromy homomorphism $\rho_O : F_2 \to^* \mathrm{Sym}(\mathrm{Sq})$ and universal corner commutator word $c_0 = x_0^{-1} x_1^{-1} x_0 x_1$.
- `Dynamics.Origami.Chain0`, `Dynamics.Origami.Chain1`, `Dynamics.Origami.Chain2`, `Dynamics.Origami.chain0Single`, `Dynamics.Origami.chain1Basis`, `Dynamics.Origami.chain2Basis`, `Dynamics.Origami.schreierChain`: dual Schreier chain modules and Fox–Schreier word chains.
- `Dynamics.Origami.boundary1`, `Dynamics.Origami.vertexBoundaryChain`, `Dynamics.Origami.boundary2`, `Dynamics.Origami.Cycle1`, `Dynamics.Origami.Boundary1`, `Dynamics.Origami.Homology1`, `Dynamics.Origami.homologyMk`, `Dynamics.Origami.homologyLift`: cellular boundary operators, $1$-cycles, $1$-boundaries, and cellular first homology $H_1(O; R)$.
- `Dynamics.Origami.homology1TrivialEquiv`, `Dynamics.Origami.finrank_cycle1`, `Dynamics.Origami.finrank_boundary1`, `Dynamics.Origami.finrank_homology1`: explicit torus isomorphism $H_1(E; R) \simeq_R (\mathrm{Fin}\,2 \to R)$ and cycle, boundary, and first Betti ranks $\dim_K H_1(O; K) = 2 g(O)$.

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Munkres 2018](https://doi.org/10.1201/9780429493911), *Elements of Algebraic Topology*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Matheus & Yoccoz 2010](https://doi.org/10.3934/jmd.2010.4.453), *The action of the affine diffeomorphisms on the relative homology group of certain exceptionally symmetric origamis*


### Singular Foliations, Transverse Arcs, Leaf Isotopy, and the Euler–Poincaré Formula

`PaperLib.Dynamics.Surface.SingularFoliation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/SingularFoliation.lean) · 96 public theorems · 16 definitions · 1,043 lines

This module develops topological singular foliations on arbitrary topological spaces, local plaque components and local plaque separatrices, topological and transverse arc parametrizations, affine arc splitting, leaf-preserving isotopies, functorial pushforward under homeomorphisms, and cellular foliated rectangular complexes with the combinatorial Euler–Poincaré index formula and its genus consequences on the sphere, torus, and higher-genus closed surfaces. Concrete planar coordinate, one-prong spine, and four-prong hyperbolic saddle models on `ℝ × ℝ` are formalized in `PaperLib.Dynamics.Surface.PlanarFoliation`.

**Main declarations**

- `Dynamics.SingularFoliation`: bundled singular foliation on a topological space `S` with path-connected leaves partitioning `S`, finite singular set, and prong-multiplicity law.
- `Dynamics.SingularFoliation.eulerPoincareSum`: Euler–Poincaré singular index sum `∑ s ∈ Sing(F), (2 - P_F(s))`.
- `Dynamics.SingularFoliation.plaqueComponent`, `Dynamics.SingularFoliation.plaqueSeparatrices`: connected local leaf plaque `C_U(x)` in `U ⊆ S` and connected components of `C_U(x) \ {x}`.
- `Dynamics.IsTopologicalArc`, `Dynamics.splitArcLeft`, `Dynamics.splitArcRight`: topological arc parametrizations and affine left/right arc splittings at `t ∈ (0, 1)`.
- `Dynamics.SingularFoliation.IsTransverseArc`, `Dynamics.SingularFoliation.IsLeafIsotopy`, `Dynamics.SingularFoliation.AreLeafIsotopic`: transverse arcs and the leaf-isotopy equivalence relation on transverse arcs.
- `Dynamics.SingularFoliation.map`: functorial pushforward of singular foliations along homeomorphisms `S ≃ₜ S'`.
- `Dynamics.FoliatedRectComplex`, `Dynamics.FoliatedRectComplex.eulerChar`, `Dynamics.FoliatedRectComplex.two_mul_eulerChar_eq_eulerPoincareSum`: foliated rectangular complexes adapted to `F`, combinatorial Euler characteristic, the Euler–Poincaré formula `2 χ = I(F)`, and closed-surface genus corollaries for `g = 0`, `g = 1`, and `g ≥ 2`.

**Sources**: [Casson & Bleiler 1988](https://doi.org/10.1017/cbo9780511623912), *Automorphisms of Surfaces after Nielsen and Thurston*; [Strebel 1984](https://doi.org/10.1007/978-3-662-02414-0), *Quadratic Differentials*; [Thurston 1988](https://doi.org/10.1090/s0273-0979-1988-15685-6), *On the geometry and dynamics of diffeomorphisms of surfaces*


### Twisted Sheet (Slit) Origami Coverings and Corner Holonomy

`PaperLib.Dynamics.Surface.SlitCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/SlitCover.lean) · 48 public theorems · 12 definitions · 774 lines

This module develops combinatorial twisted sheet (slit) origami coverings `Dynamics.Origami.slitCover` on `Sq × K` defined by edge monodromy cocycles `α β : Sq → Equiv.Perm K` over an arbitrary base origami `O : Origami Sq` and sheet set `K`, together with single-step, `ℤ`-iterated, and full vertex holonomy permutations, the fiber monodromy subgroup, multiplicative vertex ramification and relative branching formulas, the unconditional bijection between holonomy orbits and vertex fibers, the fiber-monodromy connectedness characterization, and the concrete connected genus-$2$ slit cover of the $2 \times 2$ torus origami.

**Main declarations**

- `Dynamics.Origami.slitCover`, `Dynamics.Origami.slitProj`, `Dynamics.Origami.isCovering_slitProj`: twisted sheet (slit) origami covering $O(\alpha, \beta)$ on `Sq × K` and its canonical base covering `Prod.fst`.
- `Dynamics.Origami.cornerStepHolonomy`, `Dynamics.Origami.cornerIterHolonomy`, `Dynamics.Origami.vertexHolonomy`, `Dynamics.Origami.fiberMonodromySubgroup`: single-step, `ℤ`-iterated, and full vertex holonomy permutations in `Equiv.Perm K`, cocycle law, corner commutator iterate formula, and fiber monodromy subgroup $M_{s_0}(O(\alpha, \beta))$.
- `Dynamics.Origami.vertexRamification_slitCover_vertexMk`, `Dynamics.Origami.vertexBranchingIndex_slitProj_vertexMk`, `Dynamics.Origami.slitVertexFiberEquiv`, `Dynamics.Origami.isConnected_slitCover_iff`, `Dynamics.Origami.isConnected_slitCover_of_isPretransitive_vertexHolonomy`: multiplicative period formula, relative branching index, unconditional vertex-fiber orbit bijection, and connectedness characterizations.
- `Dynamics.Origami.torusTwoSlitOrigami`, `Dynamics.Origami.isConnected_torusTwoSlitOrigami`, `Dynamics.Origami.card_vertices_torusTwoSlitOrigami`, `Dynamics.Origami.genus_torusTwoSlitOrigami`, `Dynamics.Origami.not_isConnected_torusTwoTrivialSlit`: connected degree-$2$, genus-$2$ slit cover of $T_2$ with $6$ vertices, and disconnected trivial-cocycle witness.

**Sources**: [Forster 1981](https://doi.org/10.1007/978-1-4612-5961-9), *Lectures on Riemann Surfaces*; [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [McMullen 2005](https://doi.org/10.1007/s00208-005-0666-y), *Teichmüller curves in genus two: Discriminant and spin*


### Torus Origamis and Square Subdivisions of Combinatorial Origamis

`PaperLib.Dynamics.Surface.Subdivision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/Subdivision.lean) · 56 public theorems · 11 definitions · 781 lines

This module develops the $m \times m$ torus origami `Dynamics.Origami.torus` on `ZMod m × ZMod m` (with vertical row `i` and horizontal column `j`), the $m \times m$ square subdivision `Dynamics.Origami.subdivide` of a combinatorial origami $O$ on `Sq × ZMod m × ZMod m`, the canonical grid-position covering `Dynamics.Origami.subdivideProj` onto `Dynamics.Origami.torus m`, the corner commutator and vertex decomposition of $O^{(m)}$ into `O.Vertices` plus regular interior subsquare vertices, and invariance of connectedness and topological genus under positive square subdivision.

**Main declarations**

- `Dynamics.Origami.torus`, `Dynamics.Origami.cornerPerm_torus`, `Dynamics.Origami.torusVerticesEquivProd`, `Dynamics.Origami.vertexRamification_torus`, `Dynamics.Origami.isConnected_torus`, `Dynamics.Origami.card_vertices_torus`, `Dynamics.Origami.genus_torus`: the $m \times m$ torus origami $T_m$, its trivial corner commutator, vertex equivalence `(Origami.torus m).Vertices ≃ ZMod m × ZMod m`, connectedness, vertex cardinality $m^2$, and genus $1$ for $m > 0$.
- `Dynamics.Origami.subdivide`, `Dynamics.Origami.subdivideProj`, `Dynamics.Origami.isCovering_subdivideProj`: the $m \times m$ square subdivision $O^{(m)}$ of an origami $O$ and its canonical origami covering onto $T_m$.
- `Dynamics.Origami.cornerPerm_subdivide_apply`, `Dynamics.Origami.cornerPerm_subdivide_zpow_apply`, `Dynamics.Origami.subdivideVertexEmbed`, `Dynamics.Origami.subdivideVerticesEquiv`: explicit corner commutator formula on $O^{(m)}$, corner vertex embedding preserving ramification indices and zero orders, and disjoint-union equivalence `O.Vertices ⊕ {x : Sq × ZMod m × ZMod m // x.2 ≠ (-1, -1)} ≃ (O.subdivide m).Vertices`.
- `Dynamics.Origami.isConnected_subdivide_iff`, `Dynamics.Origami.card_vertices_subdivide`, `Dynamics.Origami.genus_subdivide`: connectedness equivalence, vertex count formula $|V(O^{(m)})| = |V(O)| + |\mathrm{Sq}|(m^2 - 1)$, and genus invariance $g(O^{(m)}) = g(O)$.

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Stillwell 1993](https://doi.org/10.1007/978-1-4612-4372-4), *Classical Topology and Combinatorial Group Theory*; [Schmithüsen 2004](https://doi.org/10.1080/10586458.2004.10504555), *An Algorithm for Finding the Veech Group of an Origami*


### Subdivision Chain Maps and Symplectic Homology Isomorphism of Origamis

`PaperLib.Dynamics.Surface.SubdivisionHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/SubdivisionHomology.lean) · 53 public theorems · 8 definitions · 947 lines

Building on `PaperLib.Dynamics.Surface.Subdivision` and `PaperLib.Dynamics.Surface.CoveringHomology`, this module develops the cellular chain collapse map $\kappa_m : C_1(O^{(m)}; R) \to_R C_1(O; R)$ and cellular chain embedding $\iota_m : C_1(O; R) \to_R C_1(O^{(m)}; R)$ on the $m \times m$ square subdivision $O^{(m)}$ of a combinatorial origami $O$, descends them to first-homology maps $(\kappa_m)_* : H_1(O^{(m)}; R) \to_R H_1(O; R)$ and $(\iota_m)_* : H_1(O; R) \to_R H_1(O^{(m)}; R)$, proves the left-inverse identity $(\kappa_m)_* \circ (\iota_m)_* = \mathrm{id}_{H_1(O; R)}$, holonomy scaling by $m$, and exact symplecticity $\omega_{O^{(m)}}((\iota_m)_*(\alpha), (\iota_m)_*(\beta)) = \omega_O(\alpha, \beta)$ over arbitrary commutative rings, and establishes the symplectic $K$-linear isomorphism $H_1(O; K) \simeq_K H_1(O^{(m)}; K)$ (and its zero-holonomy restriction $H_1^{(0)}(O; K) \simeq_K H_1^{(0)}(O^{(m)}; K)$ in characteristic zero) for connected finite origamis.

**Main declarations**

- `Dynamics.Origami.subdivideChainCollapse`, `Dynamics.Origami.subdivideHomologyCollapse`: cellular chain collapse $\kappa_m$ and induced first-homology map $(\kappa_m)_*$ for every $m \in \mathbb{N}$.
- `Dynamics.Origami.subdivideChainEmbed`, `Dynamics.Origami.subdivideHomologyEmbed`: cellular chain embedding $\iota_m$ and induced first-homology map $(\iota_m)_*$ for positive $m$ (`[NeZero m]`).
- `Dynamics.Origami.subdivideHomologyCollapse_comp_subdivideHomologyEmbed`, `Dynamics.Origami.injective_subdivideHomologyEmbed`, `Dynamics.Origami.holonomyMap_subdivideHomologyEmbed`, `Dynamics.Origami.holonomyMap_subdivideProj_subdivideHomologyEmbed`, `Dynamics.Origami.intersectionForm_subdivideHomologyEmbed`: left-inverse property, injectivity, holonomy scaling, `subdivideProj` holonomy compatibility, and preservation of the algebraic intersection form over arbitrary commutative rings.
- `Dynamics.Origami.subdivideHomologyEquiv`, `Dynamics.Origami.intersectionForm_subdivideHomologyEquiv`, `Dynamics.Origami.subdivideZeroHolonomyEquiv`, `Dynamics.Origami.intersectionForm_restrict_subdivideZeroHolonomyEquiv`: symplectic linear isomorphism $H_1(O; K) \simeq_K H_1(O^{(m)}; K)$ over arbitrary fields and zero-holonomy symplectic isomorphism $H_1^{(0)}(O; K) \simeq_K H_1^{(0)}(O^{(m)}; K)$ in characteristic zero.
- `Dynamics.Origami.IsCovering.subdivide`, `Dynamics.Origami.IsCovering.subdivideHomologyEmbed_comp_homologyPushforward`, `Dynamics.Origami.IsCovering.subdivideHomologyCollapse_comp_homologyPushforward`: functoriality of square subdivision and naturality of $(\iota_m)_*$ and $(\kappa_m)_*$ along origami coverings.

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Munkres 2018](https://doi.org/10.1201/9780429493911), *Elements of Algebraic Topology*; [Matheus & Yoccoz 2010](https://doi.org/10.3934/jmd.2010.4.453), *The action of the affine diffeomorphisms on the relative homology group of certain exceptionally symmetric origamis*


### Symplectic Homology Representation of Combinatorial Affine Groups

`PaperLib.Dynamics.Surface.SymplecticAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/SymplecticAction.lean) · 47 public theorems · 6 definitions · 995 lines

Building on `CoveringHomology` and `VeechGroup`, this module constructs the Schreier chain action of intertwining pairs and `Origami.AffineLiftSubgroup` on $C_1(O; R)$, proves preservation of $Z_1(O; R)$ and $B_1(O; R)$ on arbitrary square sets, shows via a chain homotopy that inner monodromy lifts $\iota_O(u) = (\mathrm{conj}(u), \rho_O(u))$ act trivially on $H_1(O; R)$, and descends the action to $\rho_{O, R}^{\mathrm{hom}} : \mathrm{Aff}(O) \to^* \mathrm{Aut}_R(H_1)$. It establishes holonomy equivariance, invariance of $H_1^{(0)}$ and $H_1^{\mathrm{st}}$, covering pushforward and pullback equivariance, and symplecticity for $\omega_O$.

**Main declarations**

- `Dynamics.Origami.affChainMap`, `Dynamics.Origami.affLiftChainMap`, `Dynamics.Origami.affLiftHomologyRep`, `Dynamics.Origami.affHomologyRep`: Schreier $1$-chain actions and homological representation $\rho_{O, R}^{\mathrm{hom}}$.
- `Dynamics.Origami.affLiftChainMap_innerAffineHom_sub_id`, `Dynamics.Origami.affLiftHomologyRep_innerAffineHom`: chain homotopy and inner triviality.
- `Dynamics.Origami.holonomyMap_affHomologyRep`, `Dynamics.Origami.map_affHomologyRep_zeroHolonomySubmodule`, `Dynamics.Origami.map_affHomologyRep_stdHolonomySubmodule`: holonomy equivariance and invariant holonomy submodules.
- `Dynamics.Origami.AffDescendsAlong.affHomologyRep_homologyPushforward`, `Dynamics.Origami.AffDescendsAlong.affHomologyRep_homologyPullback`: covering equivariance.
- `Dynamics.Origami.chainIntersectionPairing_affLiftChainMap_of_mem_cycle1`, `Dynamics.Origami.intersectionForm_affHomologyRep`, `Dynamics.Origami.exists_nontrivial_affHomologyRep_ne_one`: symplecticity and `[Nontrivial]` non-vacuity witness.

**Sources**: [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Viana 2014](https://doi.org/10.1017/cbo9781139976602), *Lectures on Lyapunov Exponents*; [Forni, Matheus & Zorich 2014](https://doi.org/10.4171/cmh/325), *Zero Lyapunov exponents of the Hodge bundle*


### Combinatorial Affine Groups, Veech Groups, and Vertex Actions

`PaperLib.Dynamics.Surface.VeechGroup.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/VeechGroup/Basic.lean) · 63 public theorems · 15 definitions · 669 lines

Building on `PaperLib.Dynamics.Surface.Origami`, `PaperLib.Dynamics.Surface.SchreierHomology`, and `PaperLib.Dynamics.Surface.RankTwoAut`, this module develops the combinatorial affine group $\mathrm{Aff}(O)$ and Veech group $\mathrm{SL}(O) \le \mathrm{SL}_2(\mathbb{Z})$ of an origami $O = (\sigma_a, \sigma_b)$, proves the exact Veech sequence $1 \to \mathrm{Aut}(O) \xrightarrow{j_O} \mathrm{Aff}(O) \xrightarrow{D_O} \mathrm{SL}(O) \to 1$ and the trivial-origami isomorphism $\mathrm{Aff}(E) \simeq^* \mathrm{SL}_2(\mathbb{Z})$, and constructs the canonical vertex action $\Psi_O : \mathrm{Aff}(O) \to^* \mathrm{Sym}(V(O))$ preserving vertex ramification indices and zero orders.

**Main declarations**

- `Dynamics.Origami.IsAffineIntertwining`, `Dynamics.Origami.AffineLiftSubgroup`, `Dynamics.Origami.innerAffineHom`, `Dynamics.Origami.affineInnerSubgroup`, `Dynamics.Origami.Aff`, `Dynamics.Origami.affMk`, `Dynamics.Origami.affLift`: affine intertwining relation, lift subgroup $\widetilde{\mathrm{Aff}}(O)$, normal inner monodromy subgroup $N_{\mathrm{inn}}(O)$, and quotient combinatorial affine group $\mathrm{Aff}(O)$.
- `Dynamics.Origami.affDerivative`, `Dynamics.Origami.veechSubgroup`, `Dynamics.Origami.autToAff`, `Dynamics.Origami.autToAff_injective`, `Dynamics.Origami.ker_affDerivative_eq_range_autToAff`, `Dynamics.Origami.surjective_affDerivative_rangeRestrict`, `Dynamics.Origami.affTrivialMulEquivSL`, `Dynamics.Origami.veechSubgroup_trivial`: affine derivative $D_O$, Veech group $\mathrm{SL}(O)$, exact Veech sequence, and trivial-origami isomorphism $\mathrm{Aff}(E) \simeq^* \mathrm{SL}_2(\mathbb{Z})$.
- `Dynamics.Origami.affVertexHom`, `Dynamics.Origami.affVertexHom_affMk_vertexMk`, `Dynamics.Origami.affVertexHom_autToAff`, `Dynamics.Origami.vertexRamification_affVertexHom`, `Dynamics.Origami.vertexZeroOrder_affVertexHom`: canonical vertex action $\Psi_O$ preserving ramification indices and zero orders.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Schmithüsen 2004](https://doi.org/10.1080/10586458.2004.10504555), *An Algorithm for Finding the Veech Group of an Origami*; [Gutkin & Judge 2000](https://doi.org/10.1215/s0012-7094-00-10321-3), *Affine mappings of translation surfaces: geometry and arithmetic*


### Subdivided Torus Affine Groups, Covering Descent, and Proper Veech Witnesses

`PaperLib.Dynamics.Surface.VeechGroup.Descent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/VeechGroup/Descent.lean) · 41 public theorems · 11 definitions · 791 lines

Building on `PaperLib.Dynamics.Surface.Subdivision` and `PaperLib.Dynamics.Surface.VeechGroup.Basic`, this module classifies the combinatorial affine group $\mathrm{Aff}(T_m)$ on subdivided tori via affine maps on $(\mathbb{Z}/m\mathbb{Z})^2$, establishes universal torus descent and intermediate normal-covering descent along origami coverings, and exhibits the horizontal domino origami whose Veech group is a proper subgroup of $\mathrm{SL}_2(\mathbb{Z})$ together with non-vacuity and non-tautology witnesses.

**Main declarations**

- `Dynamics.Origami.torusVertexCornerEquiv`, `Dynamics.Origami.torusAffTranslation`, `Dynamics.Origami.torusVertexCornerEquiv_affVertexHom_symm`, `Dynamics.Origami.existsUnique_torusAff`, `Dynamics.Origami.veechSubgroup_torus`: corner bijection $V(T_m) \simeq (\mathbb{Z}/m\mathbb{Z})^2$, affine classification of $\mathrm{Aff}(T_m)$, and $\mathrm{SL}(T_m) = \mathrm{SL}_2(\mathbb{Z})$.
- `Dynamics.Origami.AffDescendsAlong`, `Dynamics.Origami.deckSubgroup`, `Dynamics.Origami.IsNormalCovering`, `Dynamics.Origami.AffDescendsAlong.affDerivative_eq`, `Dynamics.Origami.AffDescendsAlong.vertexMap_comp_affVertexHom`, `Dynamics.Origami.AffDescendsAlong.vertexBranchingIndex_affVertexHom`, `Dynamics.Origami.existsUnique_affDescendsAlong_torus`, `Dynamics.Origami.exists_affDescendsAlong_intermediate_of_isNormalCovering`: covering descent, normal origami coverings, unique descent to $T_m$, and intermediate normal-covering descent.
- `Dynamics.Origami.domino`, `Dynamics.Origami.modularS_notMem_veechSubgroup_domino`, `Dynamics.Origami.veechSubgroup_domino_ne_top`: horizontal domino proper Veech subgroup witness.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Forster 1981](https://doi.org/10.1007/978-1-4612-5961-9), *Lectures on Riemann Surfaces*; [Schmithüsen 2004](https://doi.org/10.1080/10586458.2004.10504555), *An Algorithm for Finding the Veech Group of an Origami*; [Schmithüsen 2006](https://doi.org/10.1090/conm/397/07473), *Examples for Veech groups of origamis*


### The Eierlegende Wollmilchsau Origami $M_3$ and Its Level-$4$ Kontsevich–Zorich Action

`PaperLib.Dynamics.Surface.Wollmilchsau` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Surface/Wollmilchsau.lean) · 85 public theorems · 33 definitions · 1,270 lines

This module constructs the genus-$3$ $8$-square Eierlegende Wollmilchsau origami $M_3 = (\sigma_a, \sigma_b)$ on `Fin 8` with $\sigma_a = (0, 5, 2, 7)(1, 4, 3, 6)$ and $\sigma_b = (0, 1, 2, 3)(4, 5, 6, 7)$ (zero-based indexing), establishes its combinatorial invariants, quaternion automorphism group $Q_8$, normal covering projection onto the unit torus, full Veech group $\mathrm{SL}(M_3) = \mathrm{SL}_2(\mathbb{Z})$, and two-generator decomposition of $\mathrm{Aff}(M_3)$, and proves the Matheus–Yoccoz level-$4$ homological rigidity theorem: over any characteristic-zero field $K$, every $f \in \mathrm{Aff}(M_3)$ with $D_{M_3}(f) \in \Gamma(4)$ fixing $\circ$ (in particular every $f \in \Gamma_{EW}(4)$) acts on $H_1^{(0)}(M_3; K)$ as $\pm \mathrm{id}$.

**Main declarations**

- `Dynamics.Origami.wollmilchsauσa`, `Dynamics.Origami.wollmilchsauσb`, `Dynamics.Origami.wollmilchsau`, `Dynamics.Origami.isConnected_wollmilchsau`: $M_3$ and connectedness.
- `Dynamics.Origami.wollmilchsauCirc`, `Dynamics.Origami.wollmilchsauSquare`, `Dynamics.Origami.wollmilchsauBullet`, `Dynamics.Origami.wollmilchsauFilledSquare`, `Dynamics.Origami.wollmilchsauVerticesEquiv`, `Dynamics.Origami.card_vertices_wollmilchsau`, `Dynamics.Origami.vertexRamification_wollmilchsau`, `Dynamics.Origami.genus_wollmilchsau`: the four simple zeroes in $\mathcal{H}(1, 1, 1, 1)$ and genus $g(M_3) = 3$.
- `Dynamics.Origami.wollmilchsauAutNegOne`, `Dynamics.Origami.wollmilchsauAutI`, `Dynamics.Origami.wollmilchsauAutJ`, `Dynamics.Origami.card_autSubgroup_wollmilchsau`, `Dynamics.Origami.isNormalCovering_unitProjection_wollmilchsau`, `Dynamics.Origami.wollmilchsau_autSubgroup_fix_circ_iff`: $\mathrm{Aut}(M_3) \cong Q_8$, normality of $M_3 \to E$, and stabilizer of $\circ$.
- `Dynamics.Origami.wollmilchsauLiftA`, `Dynamics.Origami.wollmilchsauLiftB`, `Dynamics.Origami.veechSubgroup_wollmilchsau`, `Dynamics.Origami.wollmilchsau_aff_eq_aut_mul_closure`: Crisp–Paoluzzi lifts fixing $\circ$, $\mathrm{SL}(M_3) = \mathrm{SL}_2(\mathbb{Z})$, and two-generator decomposition.
- `Dynamics.Origami.wollmilchsauFixZeroesSubgroup`, `Dynamics.Origami.wollmilchsauGamma4Subgroup`, `Dynamics.Origami.wollmilchsauH0BasisVec`, `Dynamics.Origami.wollmilchsauH0Basis`: $\mathrm{Aff}_{(1)}(M_3)$, $\Gamma_{EW}(4)$, and explicit integral basis of $H_1^{(0)}(M_3; K)$.
- `Dynamics.Origami.wollmilchsau_affHomologyRep_eq_pm_id_of_mem_Gamma4_of_fix_circ`, `Dynamics.Origami.wollmilchsau_affHomologyRep_eq_pm_id_of_mem_Gamma4`, `Dynamics.Origami.IsCovering.exists_wollmilchsau_affInvariant_isotropic_subspace`: $\pm\mathrm{id}$ rigidity and $2$-dimensional Kontsevich–Zorich isotropic subspaces.
- `Dynamics.Origami.wollmilchsauAutNegOne_mem_gamma4Subgroup`, `Dynamics.Origami.wollmilchsauAutNegOne_acts_neg_id`, `Dynamics.Origami.wollmilchsauAutI_not_pm_id`: `[Nontrivial]` non-vacuity and sharpness witnesses.

**Sources**: [Viana 2014](https://doi.org/10.1017/cbo9781139976602), *Lectures on Lyapunov Exponents*; [Farkas & Kra 1992](https://doi.org/10.1007/978-1-4612-2034-3), *Riemann Surfaces*; [Herrlich & Schmithüsen 2008](https://doi.org/10.1002/mana.200510597), *An extraordinary origami curve*; [Matheus & Yoccoz 2010](https://doi.org/10.3934/jmd.2010.4.453), *The action of the affine diffeomorphisms on the relative homology group of certain exceptionally symmetric origamis*


