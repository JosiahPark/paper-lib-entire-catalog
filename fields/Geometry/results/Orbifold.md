# Orbifold

Area `PaperLib.Geometry.Orbifold` of DeepMind's PaperLib: 18 modules, 522 public theorems, 244 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnalyticToricConeInterop/ZeroConeTorus` | 70 | Zero-Cone Analytic-Algebraic Torus Bridge, Dense Torus Orbit, and Simplicial Orbifold Quotient |
| `Bundle` | 21 | Effective Orbifolds, Orbifold Bundles, Triangulation, and Amenable Category |
| `Chart` | 32 | Effective Smooth Orbifold Charts and Orbifold Chart Embeddings |
| `ConicalSurface` | 11 | Conical Surface Divisor Weights, Euler Characteristic, and Hyperbolic Area |
| `Examples` | 41 | Concrete Effective Smooth Orbifold Chart Witnesses |
| `RiemannSurface` | 157 | Orbifold Riemann Surface Signatures, Fundamental Group Presentations, and Differentials |
| `Triangulation/AtlasSubdivision` | 10 | Atlas Star-Immersion Lifts, Affine Pullback, and Lebesgue Star-Cover Transfer |
| `Triangulation/BredonQuotient` | 14 | Abstract Conversion and Bredon Quotient Lemma for Simplicial Complexes |
| `Triangulation/CenteredAtlas` | 20 | Equivariant Smooth Chart Transitions and Centered Polytopal Orbifold Atlases |
| `Triangulation/ChartGluing` | 2 | Chart Gluing Step for Orbifold Triangulation |
| `Triangulation/ChartStraightening` | 1 | Local Chart Straightening and Subdivision Extension |
| `Triangulation/ChartTransfer` | 14 | Chart Transfer of Stratified and Star-Immersion Lifts and Iterated Subdivision |
| `Triangulation/EquivariantComplex` | 29 | Equivariant Simplicial Lifting on Orbifold Charts |
| `Triangulation/EquivariantEdgewise` | 28 | Equivariant Edgewise Subdivision and Smooth Straightening |
| `Triangulation/InductionStep` | 14 | Orbifold Triangulation: Zero-Dimensional Case, Brouwer Coverage, and Affine Gluing |
| `Triangulation/OrbifoldInduction` | 1 | Finite-Atlas Triangulation of Compact Hausdorff Effective Orbifolds |
| `Triangulation/PolytopalSubdivision` | 18 | Equivariant Polytopal Subdivision and Brouwer Perturbation Covering |
| `Triangulation/SubdivisionExtension` | 39 | Affine Realization Maps, Subdivision Extension, and Simplicial Gluing |

### Zero-Cone Analytic-Algebraic Torus Bridge, Dense Torus Orbit, and Simplicial Orbifold Quotient

`PaperLib.Geometry.Orbifold.AnalyticToricConeInterop.ZeroConeTorus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Orbifold/AnalyticToricConeInterop/ZeroConeTorus.lean) · 70 public theorems · 18 definitions · 1,389 lines

Bridges the coordinate-free complex torus, the algebraic and analytic zero-cone toric varieties `Φ₀ := Fan.ofCone hi (isToricCone_bot i)`, the dense torus orbit in regular affine charts, and the finite abelian orbifold stabilizer of a simplicial toric cone, under standard Lean axioms:

1. **Zero-cone GAGA group isomorphism (`zeroCone_gagaTorus_groupIso`)**: Transporting the group law of `ComplexTorus N` along `Fan.zeroConeAlgebraicComplexPointEquiv` and `Fan.analyticZeroConeHomeomorph` yields topological `CommGroup` structures on `(Φ₀).AlgebraicComplexPoint` and `(Φ₀).analyticRealization h₀` compatible with global characters, making `Fan.algebraicAnalyticEquiv h₀` a topological group isomorphism.
2. **Torus equivariance of zero-cone biholomorphisms**: Equivariance and character evaluation for `Fan.analyticZeroConeDiffeomorph`, `Fan.zeroConeAlgebraicComplexPointHomeomorph`, `Fan.zeroConeAlgebraicComplexPointDiffeomorph`, and `Fan.analyticTorusPartialDiffeomorph`.
3. **Dense zero-cone orbit (`zeroConeOrbit_dense_in_affineCone`)**: In a regular affine chart, `affineConeOrbit hi (⊥ : σ.Face)` equals the `default` orbit (`zeroConeOrbit_eq_default_orbit`), is open and dense (`Set.univ` when `σ = ⊥`), with trivial stabilizer and `ComplexTorus N` chart.
4. **Simplicial orbifold quotient (`simplicialCone_finiteAbelianQuotient`)**: `raySublatticeInclusion` induces a surjective torus map with finite abelian kernel `simplicialConeOrbifoldStabilizer` of order `coneMultiplicity` isomorphic to `Multiplicative (simplicialConeOrbifoldGroup hi hσ)`, trivial iff `σ` is regular.
5. **Non-vacuity witnesses**: `quadricCone` (order `2`) and `⊥ ⊆ ℝ¹`.

**Main declarations**

- `zeroConeAlgebraicCommGroup`, `zeroConeAnalyticCommGroup`, `zeroConeGagaTorusGroupIso`, `zeroCone_gagaTorus_groupIso`.
- `analyticZeroConeDiffeomorph_mul_eq_smul`, `analyticTorusPartialDiffeomorph_mul_eq_smul`, `zeroConeAlgebraicComplexPointDiffeomorph_mul_eq_smul`, `analyticZeroConeDiffeomorph_eq_algebraicAnalyticDiffeomorph`.
- `zeroConeOrbit_dense_in_affineCone`, `isOpen_zeroConeOrbit_in_affineCone`, `zeroConeOrbit_stabilizer_eq_bot`, `zeroConeOrbitHomeomorphTorus`.
- `simplicialConeOrbifoldGroup`, `simplicialConeOrbifoldStabilizer`, `simplicialConeOrbifoldStabilizerEquiv`, `simplicialCone_finiteAbelianQuotient`.

**Sources**: [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Vistoli 1989](https://doi.org/10.1007/bf01388892), *Intersection theory on algebraic stacks and on their moduli spaces*; [Satake 1956](https://doi.org/10.1073/pnas.42.6.359), *On a generalization of the notion of manifold*


### Effective Orbifolds, Orbifold Bundles, Triangulation, and Amenable Category

`PaperLib.Geometry.Orbifold.Bundle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Orbifold/Bundle.lean) · 21 public theorems · 26 definitions · 1,496 lines

This module develops smooth effective Satake orbifold structures, orbifold bundles with locally trivialized finite-group quotient charts, the Lebesgue-number mesh-shrinking theorem for iterated barycentric subdivisions, the Moerdijk–Pronk triangulation theorem for compact effective orbifolds, and its consequences for the amenable Lusternik–Schnirelmann category.

**Main declarations**

- `PaperLib.Geometry.SmoothOrbifoldChartEmbedding`: smooth (`C^∞`) equivariant orbifold chart embedding and immersion (with injective `mfderiv` everywhere and injective isotropy equivariance), with `ofAnalytic` lifting `OrbifoldChartEmbedding`, plus equal-dimension `isLocalDiffeomorph`, `isOpenEmbedding`, and `isOpen_range`.
- `PaperLib.Geometry.EffectiveOrbifoldStructure`: smooth effective `dim`-dimensional orbifold atlas with faithful orthogonal isotropy actions and smooth chart-embedding compatibility, together with canonical manifold constructors `ofEuclidean`, `ofSmoothManifold`, and the compact mirror interval orbifold `unitInterval`.
- `PaperLib.Geometry.OrbifoldBundleChart`, `PaperLib.Geometry.OrbifoldBundle`: orbifold bundles `f : C(M, B)` with general fiber `F` locally trivialized as `(F × X_U) / G_U`, together with `trivialProd` and `ofSmoothManifold`.
- `PaperLib.Geometry.OrbifoldBundle.isAmenableSubset_preimage_targetSet`: theorem (under standard Lean axioms) showing that preimages of orbifold bundle chart neighborhoods are `π₁`-amenable when `π₁(F)` admits Følner sets.
- `PaperLib.Geometry.barycentric_mesh_shrink_star_subset`: Lebesgue-number subdivision theorem (under standard Lean axioms) shrinking open vertex star pullbacks into any open cover of a triangulated compact space.
- `PaperLib.Geometry.exists_triangulation_of_compact_effectiveOrbifold`: Moerdijk–Pronk triangulation theorem (proved under standard Lean axioms) for compact Hausdorff effective orbifolds.
- `PaperLib.Geometry.OrbifoldBundle.amenableCategory_le_dim_add_one` and `PaperLib.Geometry.amenableCategory_le_finrank_add_one`: upper bounds `cat_Am(M) ≤ dim + 1` for orbifold bundles with amenable-`π₁` fiber and compact smooth manifolds (under standard Lean axioms).
- `PaperLib.Geometry.amenableCategory_circle_le_two`, `PaperLib.Geometry.barycentric_mesh_shrink_star_subset_simplex`, `PaperLib.Geometry.exists_triangulation_unitInterval_effectiveOrbifold`, `PaperLib.Geometry.not_exists_smoothOrbifoldChartEmbedding_cubic`, and `PaperLib.Geometry.not_exists_finite_triangulation_euclideanSpace`: concrete witnesses and sharpness theorems under standard Lean axioms.

**Sources**: [Ádem, Leida & Ruan 2007](https://doi.org/10.1017/cbo9780511543081), *Orbifolds and Stringy Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Moerdijk & Pronk 1999](https://doi.org/10.1016/s0019-3577(99)80021-4), *Simplicial cohomology of orbifolds*; [Satake 1956](https://doi.org/10.1073/pnas.42.6.359), *On a generalization of the notion of manifold*; [Hillman 2002](https://doi.org/10.48550/arxiv.math/0212142), *Four-manifolds, geometries and knots*


### Effective Smooth Orbifold Charts and Orbifold Chart Embeddings

`PaperLib.Geometry.Orbifold.Chart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Orbifold/Chart.lean) · 32 public theorems · 15 definitions · 663 lines

Reusable geometric infrastructure for Satake-style effective smooth orbifold charts and real-analytic (`C^⊤`) equivariant orbifold chart embeddings on topological spaces:

- `PaperLib.Geometry.OrbifoldChart`: an effective smooth orbifold chart `(X_U, G_U, Γ_U)` of dimension `n` on a topological space `X`, consisting of an open subset `X_U ⊆ ℝⁿ`, a finite group `G_U` acting faithfully and real-analytically (`C^⊤`) on `X_U`, an open subset `U ⊆ X`, and a homeomorphism `X_U / G_U ≃ₜ U` inducing the chart projection `Γ_U : X_U → X`.
- `PaperLib.Geometry.OrbifoldChartEmbedding`: a real-analytic (`C^⊤`) strongly equivariant topological embedding and immersion `f : X_U ↪ X_{U'}` between orbifold charts on `X` compatible with the chart projections (`Γ_{U'} ∘ f = Γ_U`), having injective differential (`mfderiv`) at every point and equivariant with respect to an injective isotropy homomorphism `G_U →* G_{U'}` inducing isomorphisms on point stabilizers. Every deck transformation `g • ·` yields a self-embedding `OrbifoldChartEmbedding C C`, and when `dim₁ = dim₂`, every embedding is automatically a local diffeomorphism and an open embedding.
- Canonical Euclidean manifold charts (`OrbifoldChart.ofOpenEuclidean`) and open-subset chart embeddings (`OrbifoldChartEmbedding.ofOpenSubset`). Concrete half-line, unit-interval, and cubic counterexample witnesses reside in `PaperLib.Geometry.Orbifold.Examples`.

**Main declarations**

- `PaperLib.Geometry.OrbifoldChart`: orbifold chart structure, `chartOpens`, `targetOpens`, `continuous_smul`, `continuousConstSMul`, `quotientMap`, `inducedMap`, `proj`, `proj_smul`, `range_proj`, `isOpenMap_proj`, `isQuotientMap_proj_codRestrict`.
- `PaperLib.Geometry.OrbifoldChartEmbedding`: strongly equivariant orbifold chart embedding structure, `toContinuousMap`, `proj_comp`, `injective`, `toHomeomorphRange`, `toHomeomorphRange_apply`, `apply_toHomeomorphRange_symm`, `id`, `comp`, `smul`, `smul_one`, `smul_mul`, `equivariant_mem_range`, `stabilizerMulEquiv`, `stabilizerMulEquiv_apply`, `stabilizerMulEquiv_symm_apply`, `isLocalDiffeomorph`, `isOpenEmbedding`, `isOpen_range`.
- `PaperLib.Geometry.OrbifoldChart.ofOpenEuclidean`, `PaperLib.Geometry.OrbifoldChartEmbedding.ofOpenSubset`: Euclidean open-set manifold charts and subset embeddings.

**Sources**: [Ádem, Leida & Ruan 2007](https://doi.org/10.1017/cbo9780511543081), *Orbifolds and Stringy Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Satake 1956](https://doi.org/10.1073/pnas.42.6.359), *On a generalization of the notion of manifold*; [Moerdijk & Pronk 1999](https://doi.org/10.1016/s0019-3577(99)80021-4), *Simplicial cohomology of orbifolds*


### Conical Surface Divisor Weights, Euler Characteristic, and Hyperbolic Area

`PaperLib.Geometry.Orbifold.ConicalSurface` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Orbifold/ConicalSurface.lean) · 11 public theorems · 4 definitions · 219 lines

This module formalizes conical divisor weights $\alpha = (\alpha_1, \dots, \alpha_n) \in (0, 1]^n$ on a marked compact Riemann surface of genus $g$ (encoding cone angles $\theta_i = 2\pi(1 - \alpha_i) \in [0, 2\pi)$), the conical divisor degree $\sum_{i=1}^n \alpha_i$, the conical Euler characteristic $\chi(g, \alpha) = 2 - 2g - \sum_{i=1}^n \alpha_i$, the McOwen--Troyanov conical hyperbolic area $A(g, \alpha) = -\pi \chi(g, \alpha)$ (equivalently $2\pi$ times half-area under Gauss--Bonnet normalization $\kappa = -1$, matching the sign of $-\chi(g, \alpha)$), the log-canonical positivity criterion $A(g, \alpha) > 0 \iff 2 - 2g < \sum_{i=1}^n \alpha_i$, and the bridge equating $\chi(\sigma.\mathrm{genus}, \alpha)$ with the orbifold Euler characteristic $\chi_{\mathrm{orb}}(\sigma)$ when weights match $1 - 1/m_i$ at elliptic cone points and $1$ at cusps.

**Main declarations**

- `Orbifold.ConicalDivisorWeights`: structure of conical divisor weights $\alpha : \mathrm{Fin}\,n \to (0, 1]$, with `mk_weights` and `instInhabited`.
- `Orbifold.conicalDivisorDegree`: total weight $\sum_{i=1}^n \alpha_i$.
- `Orbifold.conicalEulerChar`: conical Euler characteristic $2 - 2g - \sum_{i=1}^n \alpha_i$.
- `Orbifold.conicalHyperbolicArea`: conical hyperbolic area $-\pi \chi(g, \alpha)$.
- `Orbifold.conicalHyperbolicArea_pos_iff`, `Orbifold.conicalHyperbolicArea_genus_zero_iff`: McOwen--Troyanov log-canonical positivity criterion.
- `Orbifold.conicalEulerChar_eq_orbifoldEulerChar`: agreement with `RiemannSurfaceSignature.orbifoldEulerChar`.
- `Orbifold.exists_nondegenerate_conicalDivisorWeights`, `Orbifold.exists_nonhyperbolic_conicalDivisorWeights_le_two`: positive and negative non-vacuity witnesses.

**Sources**: [Forster 1981](https://doi.org/10.1007/978-1-4612-5961-9), *Lectures on Riemann Surfaces*; [Ádem, Leida & Ruan 2007](https://doi.org/10.1017/cbo9780511543081), *Orbifolds and Stringy Topology*; [Troyanov 1991](https://doi.org/10.1090/s0002-9947-1991-1005085-9), *Prescribing curvature on compact surfaces with conical singularities*; [McOwen 1988](https://doi.org/10.1090/s0002-9939-1988-0938672-x), *Point Singularities and Conformal Metrics on Riemann Surfaces*


### Concrete Effective Smooth Orbifold Chart Witnesses

`PaperLib.Geometry.Orbifold.Examples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Orbifold/Examples.lean) · 41 public theorems · 32 definitions · 1,242 lines

Concrete effective real-analytic (`C^⊤`) orbifold charts, equivariant chart embeddings, and immersion-sharpness counterexamples built on `PaperLib.Geometry.Orbifold.Chart`.

**Main declarations**

- `PaperLib.Geometry.HalfLine`, `PaperLib.Geometry.OrbifoldChart.halfLineReflection`, `PaperLib.Geometry.OrbifoldChart.halfLineReflectionLinearAction`, `PaperLib.Geometry.OrbifoldChartEmbedding.halfLineReflectionInclusion`: an `r > 0`-parameterized family of `1`-dimensional reflection charts on `[0, ∞)` with isotropy group `Equiv.Perm (Fin 2)` acting by `x ↦ ±x` on `(-r, r)` and projecting via `x ↦ x^2` onto `[0, r^2)`.
- `PaperLib.Geometry.OrbifoldChart.halfLineRegular`, `PaperLib.Geometry.OrbifoldChartEmbedding.halfLineRegularToReflection`: regular-locus manifold charts `(0, r) ⊆ [0, ∞)` and real-analytic (`C^⊤`) equivariant embeddings into the reflection charts.
- `PaperLib.Geometry.OrbifoldChart.unitIntervalLeftChart`, `PaperLib.Geometry.OrbifoldChart.unitIntervalRightChart`, `PaperLib.Geometry.OrbifoldChart.unitIntervalRegularChart`, `PaperLib.Geometry.OrbifoldChart.unitIntervalLeftLinearAction`, `PaperLib.Geometry.OrbifoldChart.unitIntervalRightLinearAction`, `PaperLib.Geometry.OrbifoldChartEmbedding.unitIntervalRegularToLeft`, `PaperLib.Geometry.OrbifoldChartEmbedding.unitIntervalRegularToRight`: mirror orbifold charts on the closed unit interval `[0, 1]` and real-analytic (`C^⊤`) involution overlap embeddings `x ↦ √(1 - x²)`.
- `PaperLib.Geometry.OrbifoldChart.cubicRealChart`, `PaperLib.Geometry.not_exists_orbifoldChartEmbedding_cubic`: sharpness of `mfderiv_injective` via the cubic homeomorphism `t ↦ t^3`.

**Sources**: [Ádem, Leida & Ruan 2007](https://doi.org/10.1017/cbo9780511543081), *Orbifolds and Stringy Topology*; [Satake 1956](https://doi.org/10.1073/pnas.42.6.359), *On a generalization of the notion of manifold*; [Moerdijk & Pronk 1999](https://doi.org/10.1016/s0019-3577(99)80021-4), *Simplicial cohomology of orbifolds*


### Orbifold Riemann Surface Signatures, Fundamental Group Presentations, and Differentials

`PaperLib.Geometry.Orbifold.RiemannSurface` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Orbifold/RiemannSurface.lean) · 157 public theorems · 53 definitions · 1,358 lines

Flags: 2 formalization caveats

This module formalizes non-cocompact orbifold Riemann surface signatures $\sigma = (g; [m_1, \dots, m_r]; p)$, branching orders $\widehat{\mathbb{N}}^{>1}$, the Euler measure and orbifold Euler characteristic, stratum counts, the finitely presented orbifold surface fundamental group `Orbifold.OrbifoldSurfaceGroup`, canonical group isomorphism bridges to `PaperLib.FuchsianSignature.CocompactGroup` ($p = 0$) and `PaperLib.PresentedGroup.PuncturedSurfaceGroup` ($r = 0$), and the Riemann--Roch dimension formula for holomorphic orbifold $k$-differentials.

**Main declarations**

- `Orbifold.BranchOrder`, `Orbifold.BranchOrder.ofFinite`, `Orbifold.BranchOrder.cusp`, `Orbifold.BranchOrder.invRat`, `Orbifold.BranchOrder.ramificationDefect`, `Orbifold.BranchOrder.conformalWeight`: branching orders in $\mathbb{N}_{\ge 2} \cup \{\infty\}$ with rational defect and conformal weight bounds.
- `Orbifold.RiemannSurfaceSignature`, `Orbifold.RiemannSurfaceSignature.IsOrdered`, `Orbifold.RiemannSurfaceSignature.ofRaw`, `Orbifold.RiemannSurfaceSignature.eulerMeasure`, `Orbifold.RiemannSurfaceSignature.orbifoldEulerChar`, `Orbifold.RiemannSurfaceSignature.IsHyperbolic`, `Orbifold.RiemannSurfaceSignature.stratumCount`: orbifold signatures, bridges to `PaperLib.FuchsianSignature`, hyperbolicity, and stratum counts.
- `Orbifold.OrbifoldGeneratingVector`, `Orbifold.OrbifoldSurfaceGroup`, `Orbifold.OrbifoldSurfaceGroup.lift`, `Orbifold.OrbifoldSurfaceGroup.homEquiv`, `Orbifold.OrbifoldSurfaceGroup.equivFuchsianCocompact`, `Orbifold.OrbifoldSurfaceGroup.equivPuncturedSurface`: orbifold generating vectors, presented surface groups, universal property, and cocompact/punctured bridges.
- `Orbifold.holomorphicDiffDim`, `Orbifold.holomorphicDiffDim_two`: Riemann--Roch dimension for holomorphic orbifold $k$-differentials and $k = 2$ quadratic differentials.

**Sources**: [Forster 1981](https://doi.org/10.1007/978-1-4612-5961-9), *Lectures on Riemann Surfaces*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Ádem, Leida & Ruan 2007](https://doi.org/10.1017/cbo9780511543081), *Orbifolds and Stringy Topology*; [Scott 1983](https://doi.org/10.1112/blms/15.5.401), *The Geometries of 3-Manifolds*; [Satake 1956](https://doi.org/10.1073/pnas.42.6.359), *On a generalization of the notion of manifold*


### Atlas Star-Immersion Lifts, Affine Pullback, and Lebesgue Star-Cover Transfer

`PaperLib.Geometry.Orbifold.Triangulation.AtlasSubdivision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Orbifold/Triangulation/AtlasSubdivision.lean) · 10 public theorems · 4 definitions · 1,295 lines

This module bridges local single-chart star-immersion lifts (`ChartTransfer`) with global finite-atlas induction (`OrbifoldInduction`):

1. **Atlas-level star-immersion lifts (`HasAtlasStarImmersionLifts`)**: every vertex `v` of a simplicial complex `K` admits a chart `C j` of a finite atlas over which every closed simplex containing `v` has a stratified `C^∞` lift and every pair of simplices containing `v` satisfies closed-star right-derivative injectivity.
2. **Pullback along injective affine realization maps**: `HasAtlasStarImmersionLifts` (and single-chart `HasStarImmersionLifts`) pulls back along any injective `affineRealizationMap`, and in particular is preserved by barycentric and iterated barycentric subdivisions as well as `subdivExtHomeomorph`.
3. **Lebesgue star-mesh shrinking (`exists_iterBary_star_subset_cover`)**: for any finite complex `K`, any open cover of `|K|` (or finite family of open covers), and any `m₀`, there exists `m ≥ m₀` such that the entire closed star of every vertex of `iterBaryComplex K m` maps into a single member of each open cover.
4. **Local chart transfer on compact targets (`exists_iterBary_chart_transfer`)**: combining Lebesgue star-mesh shrinking with `exists_overlap_cover_transfer` and one additional barycentric subdivision produces `n ≥ 1` such that every subcomplex of `iterBaryComplex K n` mapping into a compact subset `S ⊆ (C k).targetSet` inherits both `HasStarImmersionLifts` and `HasTopVertexIsotropy` over `C k`.

**Public declarations** (extracted from source; the module docstring lists none)

`HasAtlasStarImmersionLifts`, `hasAtlasStarImmersionLifts_of_hasStarImmersionLifts`, `exists_stratifiedLift_comp_affineRealizationMap`, `starDeriv_comp_affineRealizationMap`, `hasAtlasStarImmersionLifts_comp_affineRealizationMap`, `hasStarImmersionLifts_comp_affineRealizationMap`, `hasAtlasStarImmersionLifts_barycentricSubdivision`, `hasAtlasStarImmersionLifts_iterBary`, `exists_iterBary_star_subset_cover`, `exists_iterBary_star_subset_fin_covers`, `exists_iterBary_chart_transfer`

**Sources**: [Moerdijk & Pronk 1999](https://doi.org/10.1016/s0019-3577(99)80021-4), *Simplicial cohomology of orbifolds*; [Munkres 2018](https://doi.org/10.1201/9780429493911), *Elements of Algebraic Topology*


### Abstract Conversion and Bredon Quotient Lemma for Simplicial Complexes

`PaperLib.Geometry.Orbifold.Triangulation.BredonQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Orbifold/Triangulation/BredonQuotient.lean) · 14 public theorems · 15 definitions · 1,000 lines

This module converts finite geometric simplicial complexes `Geometry.SimplicialComplex ℝ E` into `AbstractSimplicialComplex` and proves the **Bredon quotient lemma** (Bredon, Ch. III): for a simplicial group action `H` on a finite simplicial complex `K` satisfying the Bredon condition (if `v ∈ σ` and `h • v ∈ σ`, then `h • v = v`), the orbit space `Quotient (MulAction.orbitRel H K.Realization)` is homeomorphic to the realization of the orbit-quotient complex `sd(K) / H`, and for every `H`-invariant subcomplex `A ≤ K`, `sd(A) / H` is a full subcomplex of `sd(K) / H`.

**Main definitions**

- `PaperLib.Geometry.Orbifold.GeometricVertex`: vertex subtype `{v : E // {v} ∈ T.faces}`.
- `PaperLib.Geometry.Orbifold.toAbstractSimplicialComplex`: abstract simplicial complex of `T`.
- `PaperLib.Geometry.Orbifold.realizationHomeomorphSpace`: affine homeomorphism `|T_abs| ≃ₜ T.space`.
- `PaperLib.Geometry.Orbifold.IsFullSubcomplex`: full subcomplex predicate.
- `PaperLib.Geometry.Orbifold.bredonQuotientComplex`: the orbit-quotient complex `sd(K) / H`.
- `PaperLib.Geometry.Orbifold.bredonQuotientHomeomorph`: homeomorphism `Quotient (MulAction.orbitRel H K.Realization) ≃ₜ (sd(K) / H).Realization`.
- `PaperLib.Geometry.Orbifold.geometricBredonQuotientHomeomorph`: geometric version for `T : Geometry.SimplicialComplex ℝ (EuclideanSpace ℝ (Fin dim))`.

**Main results**

- `PaperLib.Geometry.Orbifold.barycentricSubdivisionRealizationHomeomorph_equivariant`: `H`-equivariance of `barycentricSubdivisionRealizationHomeomorph`.
- `PaperLib.Geometry.Orbifold.bredonQuotientRealizationMap_properties`: surjectivity, `H`-invariance, and orbit-separation of `q_real : sd(K).Realization → (sd(K) / H).Realization`.
- `PaperLib.Geometry.Orbifold.bredonQuotient_subdivisionSubcomplex_isFull`: `sd(A) / H` is a full subcomplex of `sd(K) / H` for every `H`-invariant subcomplex `A`.
- `PaperLib.Geometry.Orbifold.geometricBredonQuotient_card_le`: every face of `sd(T_abs) / H` has cardinality `≤ dim + 1`.

**Sources**: [Ádem, Leida & Ruan 2007](https://doi.org/10.1017/cbo9780511543081), *Orbifolds and Stringy Topology*; [Munkres 2018](https://doi.org/10.1201/9780429493911), *Elements of Algebraic Topology*; [Moerdijk & Pronk 1999](https://doi.org/10.1016/s0019-3577(99)80021-4), *Simplicial cohomology of orbifolds*


### Equivariant Smooth Chart Transitions and Centered Polytopal Orbifold Atlases

`PaperLib.Geometry.Orbifold.Triangulation.CenteredAtlas` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Orbifold/Triangulation/CenteredAtlas.lean) · 20 public theorems · 12 definitions · 1,026 lines

This module develops smooth (`C^∞`) equivariant chart transitions between equal-dimension orbifold charts, centered orthogonal ball charts, ball restriction, and finite centered polytopal atlases on compact orbifolds:

1. **`ChartTransition`**: a smooth (`C^∞`) equivariant immersion and topological embedding between two equal-dimension orbifold charts `C₁, C₂`, automatically a `C^∞` local diffeomorphism and open embedding. Under `FaithfulSMul` and a linear orthogonal action on `C₂`, stabilizers are automatically surjective (`ChartTransition.exists_hom_eq_of_smul_eq`).
2. **Centered orthogonal ball charts & ball restriction**: around any point `x₀` in a linear orthogonal orbifold chart `C`, constructs a centered ball chart `centeredBallChart` on `Metric.ball 0 r` with isotropy group `MulAction.stabilizer C.IsotropyGroup x₀`, linear orthogonal action, `FaithfulSMul`, and canonical `ChartTransition` into `C`; plus `restrictBallChart` for shrinking the radius `0 < r' ≤ r`.
3. **Finite centered polytopal atlas**: on any compact space covered by linear orthogonal faithful orbifold charts, extracts a finite centered ball atlas `(C_j, r_j, ρ_j, e_j)` equipped with `H_j`-invariant compact convex polytopes `Q_j ⊆ Metric.ball 0 (r_j)` such that `⋃ j, (C_j).proj '' {z | z.1 ∈ interior ((1 / 2 : ℝ) • Q_j)} = Set.univ`.

**Main definitions**

- `PaperLib.Geometry.Orbifold.ChartTransition`: smooth (`C^∞`) equivariant chart transition.
- `PaperLib.Geometry.Orbifold.centeredBallChart`: centered ball chart around a chart point `x₀`.
- `PaperLib.Geometry.Orbifold.centeredBallLinearAction`: restricted orthogonal representation on the stabilizer subgroup.
- `PaperLib.Geometry.Orbifold.centeredBallChartTransition`: canonical translation transition `centeredBallChart → C`.
- `PaperLib.Geometry.Orbifold.restrictBallChart`: shrunk ball chart on `Metric.ball 0 r'`.
- `PaperLib.Geometry.Orbifold.restrictBallChartTransition`: canonical inclusion transition.

**Main results**

- `PaperLib.Geometry.Orbifold.ChartTransition.isLocalDiffeomorph`, `PaperLib.Geometry.Orbifold.ChartTransition.isOpenEmbedding`, `PaperLib.Geometry.Orbifold.ChartTransition.isOpen_range`: local diffeomorphism and open embedding properties of chart transitions.
- `PaperLib.Geometry.Orbifold.ChartTransition.exists_hom_eq_of_smul_eq`: automatic stabilizer surjectivity for transitions into faithful linear orthogonal charts.
- `PaperLib.Geometry.Orbifold.exists_centeredBallRadius`, `PaperLib.Geometry.Orbifold.exists_centeredBallChart`: existence of centered orthogonal ball charts around every point in a chart target.
- `PaperLib.Geometry.Orbifold.exists_finite_centered_polytope_atlas`: finite centered polytopal atlas covering a compact orbifold.

**Sources**: [Ádem, Leida & Ruan 2007](https://doi.org/10.1017/cbo9780511543081), *Orbifolds and Stringy Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Moerdijk & Pronk 1999](https://doi.org/10.1016/s0019-3577(99)80021-4), *Simplicial cohomology of orbifolds*; [Satake 1956](https://doi.org/10.1073/pnas.42.6.359), *On a generalization of the notion of manifold*


### Chart Gluing Step for Orbifold Triangulation

`PaperLib.Geometry.Orbifold.Triangulation.ChartGluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Orbifold/Triangulation/ChartGluing.lean) · 2 public theorems · 1 definitions · 1,481 lines

This module completes the inductive chart-extension step in the finite-atlas triangulation of compact effective smooth orbifolds:

1. **Affine star-immersion lift helpers (`GluingHelpers`)**:
- A vertex whose incident faces all admit affine stratified `C^∞` lifts into a fixed chart `C k` automatically satisfies the `HasAtlasStarImmersionLifts` condition at `C k` (combining `exists_smul_eq_lift` with `affine_star_deriv_injective`).
- Affine stratified lifts transport along injective simplicial vertex embeddings, and `HasAtlasStarImmersionLifts` transports from `K₁` to `gluedComplex K₁ K₂ j₁ j₂` at every vertex outside the gluing interface.
2. **Disjoint chart extension (`exists_chart_extension_disjoint`)**: when the current partial triangulation `(K, f)` is disjoint from `P_b (4 / 5)` in chart `C k`, glues the Bredon quotient `sd(T) / H` of an equivariant polytopal subdivision of `(4 / 5) • Q k` disjointly onto `K`.
3. **Overlap chart extension (`exists_chart_extension_overlap`)**: invokes `exists_overlap_straightened_extension` to obtain a straightened triangulation `(K_ext, f_ext)` whose closed star around `P_b (4 / 5)` has affine stratified lifts into `C k`, builds a common `H`-invariant polytopal subdivision `T` refining `(4 / 5) • Q k` together with all `H`-translates of the straightened simplex images, extends the induced full subcomplex induced full subcomplex `Q_A ≤ sd(T) / H` across `K_ext` via `subdivExtHomeomorph`, and glues the result with `sd(T) / H` along `Q_A`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_chart_extension_disjoint`, `exists_chart_extension_overlap`

**Sources**: [Moerdijk & Pronk 1999](https://doi.org/10.1016/s0019-3577(99)80021-4), *Simplicial cohomology of orbifolds*; [Munkres 2018](https://doi.org/10.1201/9780429493911), *Elements of Algebraic Topology*


### Local Chart Straightening and Subdivision Extension

`PaperLib.Geometry.Orbifold.Triangulation.ChartStraightening` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Orbifold/Triangulation/ChartStraightening.lean) · 1 public theorems · 1 definitions · 1,315 lines

This module implements the straightening half of the single-chart induction step in the triangulation of compact Hausdorff effective orbifolds (Moerdijk--Pronk, Proposition 1.2.1):

**Public declarations** (extracted from source; the module docstring lists none)

`exists_overlap_straightened_extension`

**Sources**: [Moerdijk & Pronk 1999](https://doi.org/10.1016/s0019-3577(99)80021-4), *Simplicial cohomology of orbifolds*; [Munkres 2018](https://doi.org/10.1201/9780429493911), *Elements of Algebraic Topology*


### Chart Transfer of Stratified and Star-Immersion Lifts and Iterated Subdivision

`PaperLib.Geometry.Orbifold.Triangulation.ChartTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Orbifold/Triangulation/ChartTransfer.lean) · 14 public theorems · 10 definitions · 1,485 lines

This module establishes the chart-transfer and subdivision machinery connecting local orbifold charts to global simplicial lifts:

1. **`HasStarImmersionLifts`**: extends `HasStratifiedLifts` with closed-star right-derivative injectivity across pairs of simplices.
2. **Smooth ambient transition maps & single-simplex transfer**: given `ChartTransition`s `e₁ : C_k → C₁` and `e₂ : C_k → C₂`, constructs the ambient smooth transition map `transitionMap e₁ e₂ : ℝ^dim → ℝ^dim` with invertible `fderiv` on `Subtype.val '' range e₁`, and proves `transfer_stratifiedLift_via_transition`.
3. **Overlap clopen ball transitions (`exists_overlap_ball_transitions` & `exists_overlap_cover_transfer`)**: on any overlap point `b ∈ C₁.targetSet ∩ C₂.targetSet`, builds an open neighborhood `U_b` and centered ball chart `C_b` with transitions into `C₁, C₂` whose ranges are clopen in the preimages of `U_b`, yielding transfer of both single-simplex stratified lifts and pair-of-simplices star-immersion properties.
4. **Global lift star immersion & barycentric subdivision**: proves `isStarImmersion_liftedMap_of_hasStarImmersionLifts` and `hasStarImmersionLifts_barycentricSubdivision`.
5. **Iterated barycentric subdivision & Lebesgue mesh shrink**: defines `iterBaryComplex` and `iterBaryHomeomorph`, proves preservation of dimension bound, `HasStratifiedLifts`, `HasTopVertexIsotropy`, `HasStarImmersionLifts`, and `IsStarImmersion`, and proves `exists_iterBary_simplex_subset_cover`.

**Main definitions**

- `PaperLib.Geometry.Orbifold.HasStarImmersionLifts`: stratified lifts with closed-star right-derivative injectivity across pairs of simplices.
- `PaperLib.Geometry.Orbifold.transitionMap`: ambient smooth transition map induced by a span of `ChartTransition`s.
- `PaperLib.Geometry.Orbifold.iterBaryVertex`, `PaperLib.Geometry.Orbifold.iterBaryComplex`, `PaperLib.Geometry.Orbifold.iterBaryHomeomorph`: `n`-fold iterated barycentric subdivision.

**Main results**

- `PaperLib.Geometry.Orbifold.transfer_stratifiedLift_via_transition`: transfer of a stratified simplex lift across a span of `ChartTransition`s.
- `PaperLib.Geometry.Orbifold.exists_overlap_ball_transitions`, `PaperLib.Geometry.Orbifold.exists_overlap_cover_transfer`: local overlap neighborhoods transferring stratified lifts and star-immersion lift pairs between compatible charts.
- `PaperLib.Geometry.Orbifold.isStarImmersion_liftedMap_of_hasStarImmersionLifts`: global lifted map `liftedMap L C f` is a `C^∞` star immersion under `HasStarImmersionLifts` and `HasTopVertexIsotropy`.
- `PaperLib.Geometry.Orbifold.hasStarImmersionLifts_barycentricSubdivision`: barycentric subdivision preserves `HasStarImmersionLifts`.
- `PaperLib.Geometry.Orbifold.exists_iterBary_simplex_subset_cover`: Lebesgue-number mesh-shrink theorem for iterated barycentric subdivisions.

**Sources**: [Ádem, Leida & Ruan 2007](https://doi.org/10.1017/cbo9780511543081), *Orbifolds and Stringy Topology*; [Munkres 1966](https://openalex.org/W1496383623), *Elementary Differential Topology. (AM-54)*; [Moerdijk & Pronk 1999](https://doi.org/10.1016/s0019-3577(99)80021-4), *Simplicial cohomology of orbifolds*


### Equivariant Simplicial Lifting on Orbifold Charts

`PaperLib.Geometry.Orbifold.Triangulation.EquivariantComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Orbifold/Triangulation/EquivariantComplex.lean) · 29 public theorems · 16 definitions · 1,486 lines

This module develops equivariant simplicial lifting on linear orthogonal orbifold charts:

1. Construction of `G`-invariant `C^∞` cutoff functions on `ℝ^dim` for finite orthogonal group actions.
2. Uniqueness of continuous lifts of a simplex into a linear orthogonal orbifold chart when the isotropy group is constant on the open simplex and matches a distinguished top vertex (as holds automatically after barycentric subdivision).
3. Lifting an isotropy-stratified simplicial complex with the top-vertex isotropy property over an orbifold chart to a finite `G`-simplicial complex `liftedComplex` with an injective `G`-equivariant global lift `liftedMap`, plus preservation of `IsStarImmersion` under injective linear subdivisions.

**Main definitions**

- `PaperLib.Geometry.Orbifold.stdSimplexVertex`: vertex of a standard closed simplex.
- `PaperLib.Geometry.Orbifold.HasStratifiedLifts`: simplexwise smooth lifts with constant interior stabilizers into a linear orthogonal orbifold chart.
- `PaperLib.Geometry.Orbifold.HasTopVertexIsotropy`: every simplex has a vertex whose stabilizer matches the open-simplex stabilizer.
- `PaperLib.Geometry.Orbifold.LiftedVertex`, `PaperLib.Geometry.Orbifold.liftedComplex`, `PaperLib.Geometry.Orbifold.liftedProj`, `PaperLib.Geometry.Orbifold.liftedMap`: lifted `G`-simplicial complex and global equivariant lift over a linear orbifold chart.

**Main results**

- `PaperLib.Geometry.Orbifold.exists_contDiff_invariant_cutoff`: existence of `G`-invariant `C^∞` bump/cutoff functions separating a closed `G`-invariant set from the exterior of a `G`-invariant neighborhood.
- `PaperLib.Geometry.Orbifold.lift_eq_of_eq_at_interior`, `PaperLib.Geometry.Orbifold.lift_eq_of_eq_at_top`, `PaperLib.Geometry.Orbifold.exists_smul_eq_lift`: uniqueness of continuous simplex lifts.
- `PaperLib.Geometry.Orbifold.hasStratifiedLifts_and_topVertex_barycentricSubdivision`: barycentric subdivision preserves stratified lifts and yields the top-vertex isotropy property.
- `PaperLib.Geometry.Orbifold.isStarImmersion_comp_linear_subdivision`: preservation of `IsStarImmersion` under injective linear subdivisions.
- `PaperLib.Geometry.Orbifold.liftedMap_injective`, `PaperLib.Geometry.Orbifold.liftedMap_smul`, `PaperLib.Geometry.Orbifold.liftedMapChart_proj`, `PaperLib.Geometry.Orbifold.liftedMap_continuous`: properties of the global lift.

**Sources**: [Ádem, Leida & Ruan 2007](https://doi.org/10.1017/cbo9780511543081), *Orbifolds and Stringy Topology*; [Munkres 2018](https://doi.org/10.1201/9780429493911), *Elements of Algebraic Topology*; [Moerdijk & Pronk 1999](https://doi.org/10.1016/s0019-3577(99)80021-4), *Simplicial cohomology of orbifolds*


### Equivariant Edgewise Subdivision and Smooth Straightening

`PaperLib.Geometry.Orbifold.Triangulation.EquivariantEdgewise` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Orbifold/Triangulation/EquivariantEdgewise.lean) · 28 public theorems · 13 definitions · 1,338 lines

This module develops `G`-equivariant edgewise subdivision and smooth secant straightening for lifted `G`-simplicial complexes over linear orthogonal orbifold charts:

1. **Cardinality-first and lifted linear orders**: given a complex `L₀`, construct a `LinearOrder` on `Face L₀` ordering faces by cardinality first (`faceCardLinearOrder`), and given any linearly ordered complex `L` over an orbifold chart `C`, lift its vertex order lexicographically to `LiftedVertex L C f` (`liftedVertexLinearOrder`) so that the `C.IsotropyGroup`-action preserves the order on every simplex of `liftedComplex L C f`.
2. **Combinatorial dimension bound**: edgewise subdivision preserves any face-cardinality bound `σ.card ≤ dim + 1` (`edgewiseSubdivision_card_le`).
3. **Equivariant edgewise subdivision and projection**: define the `C.IsotropyGroup`-action (`edgewiseSmulVertex`, `edgewiseRealizationSmul`) and base projection (`edgewiseProjVertex`, `edgewiseProj`) on the `p`-th edgewise subdivision `liftedEdgewiseSubdivision L C f p`, prove commutativity with `edgewiseSubdivisionRealizationMap`, and lift every base edgewise face to the lifted edgewise subdivision (`exists_liftedEdgewiseFace`).
4. **Equivariant secant maps and cutoff straightening**: show that `secantMap` and `lineMap` with a `G`-invariant cutoff `χ : ℝ^dim → [0, 1]` commute with the `C.IsotropyGroup`-action.
5. **Main equivariant straightening theorem**: produce a fine subdivision `p ≠ 0`, an equivariant injective `C^∞` star immersion `fl'` within `ε` of `liftedMap`, preserving exact pointwise stabilizers, agreeing with `liftedMap` where `χ = 0` and affine-linear where `χ = 1`, and descending to an injective stratified map `f'` on `|L.edgewiseSubdivision p|` with star-immersion lifts.

**Main definitions**

- `PaperLib.Geometry.Orbifold.faceCardLinearOrder`: cardinality-first `LinearOrder` on `Face L₀`.
- `PaperLib.Geometry.Orbifold.liftedVertexLinearOrder`: order-lifting `LinearOrder` on `LiftedVertex L C f`.
- `PaperLib.Geometry.Orbifold.LiftedEdgewiseVertex`, `PaperLib.Geometry.Orbifold.liftedEdgewiseSubdivision`, `PaperLib.Geometry.Orbifold.liftedEdgewiseRealizationMap`: edgewise subdivision of `liftedComplex L C f` with respect to `liftedVertexLinearOrder`.
- `PaperLib.Geometry.Orbifold.edgewiseSmulVertex`, `PaperLib.Geometry.Orbifold.edgewiseRealizationSmul`, `PaperLib.Geometry.Orbifold.edgewiseProjVertex`, `PaperLib.Geometry.Orbifold.edgewiseProj`, `PaperLib.Geometry.Orbifold.equivariantLineMap`: `C.IsotropyGroup`-action, projection, and equivariant `lineMap` interpolation on the lifted edgewise subdivision.

**Main results**

- `PaperLib.Geometry.Orbifold.edgewiseSubdivision_card_le`: edgewise subdivision preserves the face-cardinality bound `σ.card ≤ dim + 1`.
- `PaperLib.Geometry.Orbifold.exists_liftedEdgewiseFace`, `PaperLib.Geometry.Orbifold.edgewiseProj_surjective`, `PaperLib.Geometry.Orbifold.exists_smul_eq_of_edgewiseProj_eq`: face lifting, surjectivity, and orbit identification for `edgewiseProj`.
- `PaperLib.Geometry.Orbifold.secantMap_edgewiseRealizationSmul`: `G`-equivariance of `secantMap`.
- `PaperLib.Geometry.Orbifold.exists_equivariant_edgewise_straightening`: equivariant edgewise straightening preserving injectivity, `IsStarImmersion ∞`, exact pointwise stabilizers, and stratified star-immersion lifts on the quotient.

**Sources**: [Ádem, Leida & Ruan 2007](https://doi.org/10.1017/cbo9780511543081), *Orbifolds and Stringy Topology*; [Munkres 2018](https://doi.org/10.1201/9780429493911), *Elements of Algebraic Topology*; [Moerdijk & Pronk 1999](https://doi.org/10.1016/s0019-3577(99)80021-4), *Simplicial cohomology of orbifolds*


### Orbifold Triangulation: Zero-Dimensional Case, Brouwer Coverage, and Affine Gluing

`PaperLib.Geometry.Orbifold.Triangulation.InductionStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Orbifold/Triangulation/InductionStep.lean) · 14 public theorems · 1 definitions · 956 lines

This module collects the self-contained geometric building blocks used in the chart-by-chart inductive triangulation of compact Hausdorff effective smooth orbifolds:

1. **Zero-dimensional triangulation**: a compact Hausdorff `0`-dimensional orbifold is finite and discrete, hence triangulated by the `0`-dimensional complex of singletons.
2. **Concentric polytope separation**: nested positive dilates `a • Q ⊆ interior (b • Q)` of a `0`-centered compact convex polytope have uniform positive Euclidean separation and preserve polytopality, compactness, and orthogonal group invariance.
3. **Single-chart Brouwer perturbation coverage**: any compact subset `K` of the interior of the image of a continuous injective map `g : X → EuclideanSpace ℝ (Fin dim)` on a compact space `X` remains covered by `Set.range g'` for every sufficiently small uniform perturbation `g'` of `g`.
4. **Affine simplex lifts and star-derivative injectivity**: injective affine lifts into an orbifold chart are automatically `C^∞` simplex immersions and satisfy the `TauCeti` star-immersion ray-derivative injectivity condition across shared points.
5. **Bredon quotient chart map**: descending an `H`-invariant geometric simplicial complex `T.space ⊆ C.chartSet` (satisfying the Bredon and constant open-simplex isotropy conditions) to `Q_T = sd(T) / H → B` produces a continuous, injective map whose simplices lift affinely with constant open-simplex isotropy into `C.chartSet`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_triangulation_of_compact_orbifold_dim_zero`, `smul_polytope_subset_interior`, `exists_pos_ball_subset_interior_smul_polytope`, `image_smul_interior_invariant`, `exists_invariant_smooth_cutoff`, `exists_pos_subset_range_of_norm_sub_le`, `isSimplexImmersion_of_affine_injective`, `hasDerivWithinAt_affine_lineMap`, `affine_star_deriv_injective`, `bredonQuotientChartMap`, `bredonQuotientChartMap_apply_mk`, `bredonQuotientChartMap_continuous`, `bredonQuotientChartMap_injective`, `bredonQuotientChartMap_range`, `exists_affine_stratifiedLift_bredonQuotientChartMap`

**Sources**: [Ádem, Leida & Ruan 2007](https://doi.org/10.1017/cbo9780511543081), *Orbifolds and Stringy Topology*; [Munkres 2018](https://doi.org/10.1201/9780429493911), *Elements of Algebraic Topology*; [Moerdijk & Pronk 1999](https://doi.org/10.1016/s0019-3577(99)80021-4), *Simplicial cohomology of orbifolds*


### Finite-Atlas Triangulation of Compact Hausdorff Effective Orbifolds

`PaperLib.Geometry.Orbifold.Triangulation.OrbifoldInduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Orbifold/Triangulation/OrbifoldInduction.lean) · 1 public theorems · 1 definitions · 211 lines

This module completes the finite-atlas induction proving the Moerdijk–Pronk triangulation theorem for compact Hausdorff effective orbifolds. Given a smooth effective orbifold atlas on a compact Hausdorff space `B`, we extract a finite centered orthogonal polytopal atlas `(C_j, ρ_j, Q_j)` via `exists_finite_centered_polytope_atlas` and inductively extend a finite partial triangulation `(K_s, f_s)` with `HasAtlasStarImmersionLifts` across the `m` charts using `exists_chart_extension_overlap` at strictly decreasing dilate scales `c_s ∈ [1/2, 3/4]`. At `s = m` the map `f_m : |K_m| → B` is a continuous bijection from a compact space to a Hausdorff space, hence a homeomorphism; relabeling the finite vertex set into the universe of `B` via `relabel_triangulation_ulift` concludes the proof.

**Main results**

- `PaperLib.Geometry.Orbifold.exists_triangulation_of_compact_orbifoldAtlas`: every compact Hausdorff space `B` equipped with a smooth effective `dim`-dimensional orbifold atlas admits a finite triangulation `|K| ≃ₜ B` whose simplices all have cardinality at most `dim + 1`.

**Sources**: [Moerdijk & Pronk 1999](https://doi.org/10.1016/s0019-3577(99)80021-4), *Simplicial cohomology of orbifolds*


### Equivariant Polytopal Subdivision and Brouwer Perturbation Covering

`PaperLib.Geometry.Orbifold.Triangulation.PolytopalSubdivision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Orbifold/Triangulation/PolytopalSubdivision.lean) · 18 public theorems · 2 definitions · 865 lines

This module provides three geometric and polytopal building blocks for orbifold triangulation:

1. **Brouwer perturbation covering lemma** on `EuclideanSpace ℝ (Fin dim)`: a continuous map close to the identity on a coordinate box (or closed ball) covers a concentric box (or ball) of half the radius.
2. **Equivariant compact convex polytope neighborhoods**: given a finite orthogonal group action `ρ : H →* (E ≃ₗᵢ[ℝ] E)` and `r > 0`, constructs an `H`-invariant compact convex polytope `Q ⊆ Metric.ball 0 r` with `0 ∈ interior Q`, together with scaling and interior contraction properties.
3. **Equivariant hyperplane-sliced polytopal complexes and isotropy-separated barycentric subdivision**: constructs an `H`-invariant `Cslib.Polyhedra.PolytopalComplex E` refining a finite `H`-invariant family of polytopes along all bounding hyperplanes and isotropy walls, so that its barycentric subdivision satisfies the Bredon condition and isotropy constancy on open simplices.

**Main definitions**

- `PaperLib.Geometry.Orbifold.coordBox`: closed coordinate box `{z | ∀ a, |z.ofLp a - y.ofLp a| ≤ ρ}`.

**Main results**

- `PaperLib.Geometry.Orbifold.coordBox_subset_image_of_norm_sub_le` and `PaperLib.Geometry.Orbifold.exists_ball_subset_image_of_norm_sub_le`: Brouwer perturbation covering lemmas on boxes and balls.
- `PaperLib.Geometry.Orbifold.exists_equivariant_polytope_nhds`: existence of an `H`-invariant polytope neighborhood inside any ball around `0`.
- `PaperLib.Geometry.Orbifold.exists_equivariant_polytopal_barycentricSubdivision`: equivariant hyperplane-sliced polytopal complex with the isotropy wall property and its Bredon barycentric subdivision.

**Sources**: [Ádem, Leida & Ruan 2007](https://doi.org/10.1017/cbo9780511543081), *Orbifolds and Stringy Topology*; [Munkres 2018](https://doi.org/10.1201/9780429493911), *Elements of Algebraic Topology*; [Moerdijk & Pronk 1999](https://doi.org/10.1016/s0019-3577(99)80021-4), *Simplicial cohomology of orbifolds*


### Affine Realization Maps, Subdivision Extension, and Simplicial Gluing

`PaperLib.Geometry.Orbifold.Triangulation.SubdivisionExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Orbifold/Triangulation/SubdivisionExtension.lean) · 39 public theorems · 20 definitions · 1,493 lines

This module provides four self-contained combinatorial and topological building blocks for simplicial triangulations:

1. **Affine extension and `IsStarImmersion` pullback**: given vertex positions `pos : κ → |M|` mapping each face of `K'` into a single closed simplex of `M`, extend affinely to a continuous map `|K'| → |M|`, bound face cardinalities when injective, and pull back `TauCeti.IsStarImmersion` along any injective affine realization map.
2. **Subdivision Extension Lemma** (Munkres Lemma 7.8 / Rourke--Sanderson Lemma 2.9): given a subdivision `A'` of a subcomplex `Afaces ⊆ M.faces`, extend `A'` to a triangulation `subdivExtComplex` of all of `M` by coning each simplex `σ ∈ M.faces \ Afaces` from its barycenter in increasing dimension order, preserving the dimension bound and keeping `A'` as a full subcomplex.
3. **Simplicial Gluing along a Common Full Subcomplex**: given two finite simplicial complexes `K₁`, `K₂` sharing an isomorphic full subcomplex via injections `j₁ : A → V₁`, `j₂ : A → V₂`, construct the glued complex `gluedComplex`, continuous closed embeddings of `|K₁|` and `|K₂|`, pasted continuous maps `gluedMap` (with an injectivity criterion), and a star-disjointness lemma.
4. **Universe relabeling**: relabel any finite triangulation into `ULift.{u} (Fin (Fintype.card V))` so that its vertex type lives in the same universe as the target space.

**Main definitions**

- `PaperLib.Geometry.Orbifold.affineRealizationMap`: affine map `|K'| → |M|` from vertex positions.
- `PaperLib.Geometry.Orbifold.SubdivExtVertex`, `PaperLib.Geometry.Orbifold.subdivExtComplex`, `PaperLib.Geometry.Orbifold.subdivExtPos`, `PaperLib.Geometry.Orbifold.subdivExtHomeomorph`: the subdivision-extension complex and its homeomorphism onto `|M|`.
- `PaperLib.Geometry.Orbifold.GluedVertex`, `PaperLib.Geometry.Orbifold.glueInl`, `PaperLib.Geometry.Orbifold.glueInr`, `PaperLib.Geometry.Orbifold.gluedComplex`, `PaperLib.Geometry.Orbifold.glueMapLeft`, `PaperLib.Geometry.Orbifold.glueMapRight`, `PaperLib.Geometry.Orbifold.gluedMap`: simplicial gluing along a common full subcomplex.

**Main results**

- `PaperLib.Geometry.Orbifold.affineRealizationMap_continuous`, `PaperLib.Geometry.Orbifold.affineRealizationMap_vertex`, `PaperLib.Geometry.Orbifold.affineRealizationMap_card_le`, `PaperLib.Geometry.Orbifold.isStarImmersion_comp_affineRealizationMap`.
- `PaperLib.Geometry.Orbifold.subdivExtComplex_card_le`, `PaperLib.Geometry.Orbifold.subdivExtComplex_inl_mem_iff`, `PaperLib.Geometry.Orbifold.subdivExtHomeomorph_inl`.
- `PaperLib.Geometry.Orbifold.gluedComplex_card_le`, `PaperLib.Geometry.Orbifold.gluedMap_continuous`, `PaperLib.Geometry.Orbifold.gluedMap_injective`, `PaperLib.Geometry.Orbifold.gluedComplex_star_disjoint`.
- `PaperLib.Geometry.Orbifold.relabel_triangulation_ulift`.

**Sources**: [Ádem, Leida & Ruan 2007](https://doi.org/10.1017/cbo9780511543081), *Orbifolds and Stringy Topology*; [Munkres 2018](https://doi.org/10.1201/9780429493911), *Elements of Algebraic Topology*; [Moerdijk & Pronk 1999](https://doi.org/10.1016/s0019-3577(99)80021-4), *Simplicial cohomology of orbifolds*


