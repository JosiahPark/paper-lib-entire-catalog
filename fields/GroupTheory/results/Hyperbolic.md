# Hyperbolic

Area `PaperLib.GroupTheory.Hyperbolic` of DeepMind's PaperLib: 6 modules, 251 public theorems, 39 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CoxeterHeckeBruhatInterop/HeckeBruhatCover` | 75 | Iwahori–Hecke Operators, Regular Matrices, and Bruhat Covering Interoperability |
| `CurvatureInterop/HadamardRAAGBridge` | 28 | Curvature and Geometric Group Theory Bridge: CAT(0) Spaces, Švarc–Milnor, and RAAGs |
| `CurveGraph` | 28 | Masur–Minsky–Bowditch Curve Graph Tight Geodesics and Tree-Product Embeddings |
| `GromovProductMorseLemma/GromovMorseDehn` | 45 | Gromov Four-Point Hyperbolicity, Morse Stability, Dehn Presentations & Free-Group Trees |
| `InvolutionCayleyTreeGeod/CayleyTreeBoundary` | 26 | Compact Ultrametric Cantor Visual Boundary of Regular Involution Cayley Trees |
| `InvolutionCayleyTreeGeod/CayleyTreeGeodesic` | 49 | Regular Involution Cayley Trees, Geodesics, Tripod Medians, and Translation Axes |

### Iwahori–Hecke Operators, Regular Matrices, and Bruhat Covering Interoperability

`PaperLib.GroupTheory.Hyperbolic.CoxeterHeckeBruhatInterop.HeckeBruhatCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Hyperbolic/CoxeterHeckeBruhatInterop/HeckeBruhatCover.lean) · 75 public theorems · 2 definitions · 1,368 lines

This module bridges the regular Iwahori–Hecke left and right multiplication operators (`CoxeterSystem.heckeLeftMul`, `CoxeterSystem.heckeRightMul`) and rescaled regular Hecke matrices (`CoxeterSystem.heckeLeftMatrix`, `CoxeterSystem.heckeRightMatrix`) with the strong Bruhat covering relation (`CoxeterSystem.BruhatCovBy`) and Demazure product (`CoxeterSystem.demazureProd`, `CoxeterSystem.demazureMul`) on an arbitrary Coxeter system `cs : CoxeterSystem M W`.

**Main definitions**

- `GroupTheory.CoxeterHeckeBruhatInterop.heckeLeftOp`: the left regular Hecke basis operator `T_u` associated to a group element `u : W` via Matsumoto invariance of reduced words.
- `GroupTheory.CoxeterHeckeBruhatInterop.heckeRightOp`: the right regular Hecke basis operator associated to `u : W` via reversed reduced words.

**Main results**

- **Left–right bimodule commutativity & word-product extension**:
- `heckeLeftRight_comm_bimodule`, `heckeLeftRight_comm_subalgebra`, `heckeLeftOp_wordProd`, `heckeLeftOp_mul_of_length_add`, `heckeLeftMul_mul_heckeLeftOp_of_not_isLeftDescent`, `heckeLeftMul_mul_heckeLeftOp_of_isLeftDescent`, `prod_map_heckeRightMul_braidWord`, `commute_heckeLeftOp_heckeRightOp`, `heckeLeftMatrix_commute_heckeRightMatrix_wordProd`, `heckeLeftMatrix_wordProd_eq_toMatrix_heckeLeftOp`.
- **Quadratic relations and rescalings**:
- `heckeLeftMul_quadratic_relation`, `heckeRightMul_quadratic_relation`, `heckeLeftMul_quadratic_factor_of_sq`, `heckeLeftMul_rescaled_quadratic_relation`, `heckeLeftMatrix_quadratic_relation`, `heckeRightMatrix_quadratic_relation`, `isUnit_heckeLeftMul`, `isUnit_heckeLeftOp`.
- **Bruhat covering equivalence and exact support of `T_s T_w`**:
- `bruhatCovBy_simple_mul_iff_isLeftDescent`, `bruhatCovBy_self_simple_mul_iff_not_isLeftDescent`, `bruhatCovBy_mul_simple_iff_isRightDescent`, `bruhatCovBy_self_mul_simple_iff_not_isRightDescent`, `heckeLeftMul_support_bruhatCover`, `heckeRightMul_support_bruhatCover`, `heckeLeftMatrix_ne_zero_bruhatCover`.
- **Bruhat-interval support triangularity of `T_u T_v` and regular matrices**:
- `heckeLeftMul_wordProd_apply_single_support_sublist`, `heckeLeftMul_wordProd_apply_single_bruhatLE`, `heckeLeftOp_mul_heckeLeftOp_support_bruhatInterval`, `heckeMatrix_upperTriangular_bruhat`, `heckeMatrix_wordProd_apply_one_bruhatLE`, `heckeMatrix_reduced_apply_one_bruhatLE`, `heckeMatrix_single_upperTriangular_of_isLeftDescent`, `heckeMatrix_zero_diagonal_bruhatLE`.
- **Specialization `q = 1` (`c = 0`)**:
- `heckeLeftMul_qOne_eq_groupMul`, `heckeRightMul_qOne_eq_groupMul`, `heckeLeftOp_qOne_eq_groupMul`, `heckeLeftMatrix_qOne_apply`, `heckeLeftMatrix_qOne_wordProd_apply`.
- **Non-degenerate witness on `S₃`**:
- `witness_heckeOperatorBruhatCover_permThree`.

**Sources**: [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Geck & Pfeiffer 2000](https://doi.org/10.1093/oso/9780198502500.001.0001), *Characters of Finite Coxeter Groups and Iwahori-Hecke Algebras*


### Curvature and Geometric Group Theory Bridge: CAT(0) Spaces, Švarc–Milnor, and RAAGs

`PaperLib.GroupTheory.Hyperbolic.CurvatureInterop.HadamardRAAGBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Hyperbolic/CurvatureInterop/HadamardRAAGBridge.lean) · 28 public theorems · 4 definitions · 589 lines

This module bridges nonpositive metric curvature (`CAT0MetricSpace`, `TauCeti.IsCATZeroSpace`, `Metric.IsBusemannSpace`, `Metric.catZeroProj`, and `Metric.circumcenter`), geometric group actions (`MulAction.IsGeometricSMul`, word-metric quasi-isometries via the Švarc–Milnor lemma), and the amenability dichotomy for graph products and right-angled Artin groups (`SimpleGraph.GraphProduct`, `SimpleGraph.RightAngledArtinGroup`).

**Main declarations**

- `GroupTheory.Hyperbolic.CurvatureInterop.CAT0MetricSpace`, `GroupTheory.Hyperbolic.CurvatureInterop.cat0MetricSpace_iff_isCATZeroSpace`, `GroupTheory.Hyperbolic.CurvatureInterop.instCAT0MetricSpaceOfInnerProductSpace`, `GroupTheory.Hyperbolic.CurvatureInterop.CAT0MetricSpace.toIsCATZeroSpace`, `GroupTheory.Hyperbolic.CurvatureInterop.cat0_implies_busemannSpace`: complete $\mathrm{CAT}(0)$ (Hadamard) geodesic metric spaces axiomatized by the Bruhat–Tits midpoint parallelogram inequality, proved equivalent to `CompleteSpace X ∧ TauCeti.IsCATZeroSpace X`, instantiated on all complete real inner product spaces, and implying `Metric.IsBusemannSpace X`.
- `GroupTheory.Hyperbolic.CurvatureInterop.cat0_unique_geodesicSegment`, `GroupTheory.Hyperbolic.CurvatureInterop.cat0_convexOn_dist`, `GroupTheory.Hyperbolic.CurvatureInterop.cat0NearestPointProj`, `GroupTheory.Hyperbolic.CurvatureInterop.cat0NearestPointProj_mem`, `GroupTheory.Hyperbolic.CurvatureInterop.cat0NearestPointProj_dist_le`, `GroupTheory.Hyperbolic.CurvatureInterop.cat0NearestPointProj_eq_self`, `GroupTheory.Hyperbolic.CurvatureInterop.cat0NearestPointProj_idemp`, `GroupTheory.Hyperbolic.CurvatureInterop.cat0NearestPointProj_eq_of_dist_le`, `GroupTheory.Hyperbolic.CurvatureInterop.cat0NearestPointProj_lipschitzWith_one`, `GroupTheory.Hyperbolic.CurvatureInterop.bruhatTits_fixedPoint_of_boundedOrbit`: uniqueness of geodesics, convexity of the distance function, $1$-Lipschitz nearest-point projection onto closed geodesically convex subsets, and the Bruhat–Tits circumcenter fixed-point theorem for isometric group actions with bounded orbits.
- `GroupTheory.Hyperbolic.CurvatureInterop.svarcMilnor_wordMetric_quasiIsometry`, `GroupTheory.Hyperbolic.CurvatureInterop.svarcMilnor_cat0_subexponentialGrowth_amenable`: the Švarc–Milnor fundamental lemma (proper cobounded isometric actions yield finite generation and word-metric quasi-isometries) and coarse invariance of subexponential growth and amenability.
- `GroupTheory.Hyperbolic.CurvatureInterop.raagFreeTwoEmbedding`, `GroupTheory.Hyperbolic.CurvatureInterop.raagFreeTwoEmbedding_of_zero`, `GroupTheory.Hyperbolic.CurvatureInterop.raagFreeTwoEmbedding_of_one`, `GroupTheory.Hyperbolic.CurvatureInterop.raagFreeTwoEmbedding_injective`, `GroupTheory.Hyperbolic.CurvatureInterop.raag_amenable_iff_completeGraph`, `GroupTheory.Hyperbolic.CurvatureInterop.raag_discreteMean_iff_completeGraph`, `GroupTheory.Hyperbolic.CurvatureInterop.raag_elementaryAmenable_iff_completeGraph`, `GroupTheory.Hyperbolic.CurvatureInterop.graphProductTopEquivPi`, `GroupTheory.Hyperbolic.CurvatureInterop.graphProductTopEquivPi_of`, `GroupTheory.Hyperbolic.CurvatureInterop.graphProductTopEquivPi_symm_mulSingle`, `GroupTheory.Hyperbolic.CurvatureInterop.graphProduct_top_elementaryAmenable`: canonical embedding of `FreeGroup (Fin 2)` into any right-angled Artin group $A(\Gamma)$ with non-adjacent vertices, sharp characterization that $A(\Gamma)$ is amenable if and only if $\Gamma = \top$, and complete-graph product isomorphism and amenability.
- `GroupTheory.Hyperbolic.CurvatureInterop.witness_cat0MetricSpace_real`, `GroupTheory.Hyperbolic.CurvatureInterop.witness_cat0MetricSpace_euclideanTwo`, `GroupTheory.Hyperbolic.CurvatureInterop.witness_not_cat0MetricSpace_int`, `GroupTheory.Hyperbolic.CurvatureInterop.witness_svarcMilnor_int_real`, `GroupTheory.Hyperbolic.CurvatureInterop.witness_raag_amenability_dichotomy`: non-degenerate witnesses under standard Lean axioms.

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Haglund 2008](https://doi.org/10.1007/s10711-008-9270-0), *Finite index subgroups of graph products*


### Masur–Minsky–Bowditch Curve Graph Tight Geodesics and Tree-Product Embeddings

`PaperLib.GroupTheory.Hyperbolic.CurveGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Hyperbolic/CurveGraph.lean) · 28 public theorems · 0 definitions · 508 lines

Flags: 19 results depend on megatheorems

This module bridges the canonical topological curve graph `TopologicalSpace.curveGraph` ($\mathcal{C}(X)$ on ambient-isotopy classes of essential simple closed curves) with the tight-geodesic subsurface curve graph and Bestvina–Bromberg–Fujiwara blowup hierarchy:

1. **Curve-graph and blowup utilities (under standard Lean axioms)**:
- Homeomorphism invariance `PaperLib.Homeomorph.isSubsurfaceCurveGraph_curveGraph_iff`.
- Countable combinatorial trees are subsurface curve graphs (`PaperLib.SimpleGraph.IsTree.isSubsurfaceCurveGraph`).
- Hyperbolic model extraction from any BBF subsurface blowup (`PaperLib.Group.AdmitsBBFSubsurfaceBlowup.exists_isHyperbolic_models`).
2. **Masur–Minsky–Bowditch curve-graph tight-geodesic theorem (derived corollary)**:
- `PaperLib.TopologicalSpace.isSubsurfaceCurveGraph_curveGraph`: for every closed orientable surface `X` of genus `g ≥ 2`, `curveGraph X` is a countable tight-geodesic subsurface curve graph, derived via `PaperLib.TopologicalSpace.nonempty_nonperipheralCurveGraphIsoCurveGraph_of_closed` and `PaperLib.TopologicalSpace.isSubsurfaceCurveGraph_nonperipheralCurveGraph` from the unified strong BBF–Masur–Minsky–Bowditch subsurface blowup `megatheorem` `PaperLib.Group.exists_strongBBFSubsurfaceBlowup_of_highComplexityOrBoundary`.
3. **Masur–Minsky–Bowditch & Bell–Fujiwara–Buyalo curve-graph corollaries**:
- Countability of `EssentialCurveClass X`, connectivity, Bowditch tight geodesics, Rips hyperbolicity, Gromov hyperbolicity, positive-rank qualitative and quantitative metric-tree-product embeddings, ambient-distance transfer, uniform finite-family embeddings, and specialization to `frontier (TauCeti.handlebody g)`.
4. **Mapping class group BBF blowup corollaries**:
- Countability of `RelMappingClassGroup`, generator-independent simultaneous tree-product embeddings, and closed genus `g ≥ 2` and `frontier (TauCeti.handlebody g)` specializations.
5. **Base-case witnesses and hypothesis-sharpness counterexamples (under standard Lean axioms)**:
- Countable star graph `starGraph (0 : ℕ)` and integer threshold graph `thresholdGraph (fun a b : ℤ ↦ (a - b).natAbs) 1` as unconditional subsurface curve graphs.
- Sharpness counterexamples showing `curveGraph X` fails `IsSubsurfaceCurveGraph` for any simply connected space, the two-sphere $S^2$ ($g = 0$), and the discrete space `Fin 2`, and that the meridian and longitude on the two-torus $T^2$ ($g = 1$) are not adjacent in `curveGraph (Circle × Circle)`.

**Main results**

- `PaperLib.Homeomorph.isSubsurfaceCurveGraph_curveGraph_iff`, `PaperLib.SimpleGraph.IsTree.isSubsurfaceCurveGraph`, `PaperLib.Group.AdmitsBBFSubsurfaceBlowup.exists_isHyperbolic_models`
- `PaperLib.TopologicalSpace.isSubsurfaceCurveGraph_curveGraph`
- `PaperLib.TopologicalSpace.countable_essentialCurveClass_of_two_le_genus`, `PaperLib.TopologicalSpace.connected_curveGraph_of_two_le_genus`, `PaperLib.TopologicalSpace.hasTightGeodesics_curveGraph_of_two_le_genus`, `PaperLib.TopologicalSpace.isRipsHyperbolic_curveGraph_of_two_le_genus`, `PaperLib.TopologicalSpace.isGromovHyperbolic_curveGraph_of_two_le_genus`, `PaperLib.TopologicalSpace.exists_admitsTreeProductEmbedding_curveGraph_of_two_le_genus`, `PaperLib.TopologicalSpace.exists_admitsTreeProductEmbeddingWith_curveGraph_of_two_le_genus`, `PaperLib.TopologicalSpace.exists_admitsTreeProductEmbedding_curveGraph_of_dist_eq`, `PaperLib.TopologicalSpace.exists_uniform_curveGraph_treeProduct_of_finite`, `PaperLib.TopologicalSpace.isSubsurfaceCurveGraph_curveGraph_frontier_handlebody`, `PaperLib.TopologicalSpace.exists_admitsTreeProductEmbedding_curveGraph_frontier_handlebody`
- `PaperLib.Group.countable_relMappingClassGroup_of_isOrientableSurfaceOfType`, `PaperLib.Group.exists_simultaneous_treeProduct_relMappingClassGroup_of_finite_gen`, `PaperLib.Group.fg_relMappingClassGroup_closed_of_two_le_genus`, `PaperLib.Group.exists_admitsBBFSubsurfaceBlowup_closed_of_two_le_genus`, `PaperLib.Group.exists_simultaneous_treeProduct_closed_of_two_le_genus`, `PaperLib.Group.fg_relMappingClassGroup_frontier_handlebody_of_two_le_genus`, `PaperLib.Group.exists_admitsBBFSubsurfaceBlowup_frontier_handlebody_of_two_le_genus`
- `PaperLib.SimpleGraph.isSubsurfaceCurveGraph_starGraph_nat`, `PaperLib.SimpleGraph.isSubsurfaceCurveGraph_thresholdGraph_int_natAbs_one`, `PaperLib.TopologicalSpace.not_isSubsurfaceCurveGraph_curveGraph_of_simplyConnectedSpace`, `PaperLib.TopologicalSpace.not_isSubsurfaceCurveGraph_curveGraph_sphere_two`, `PaperLib.TopologicalSpace.not_isSubsurfaceCurveGraph_curveGraph_fin_two`, `PaperLib.TopologicalSpace.not_adj_curveGraph_torusMeridian_torusLongitude`

**Literature-linked results**

- *theorem, exact match* — Masur–Minsky–Bowditch curve-graph tight-geodesic theorem for closed orientable surfaces of genus g ≥ 2, proved as a @[megatheorem_corollary] from PaperLib.Group.exists_strongBBFSubsurfaceBlowup_of_highComplexityOrBoundary via closed handlebody boundarylessness. (1 declaration; Masur & Minsky 1999; Masur & Minsky 2000; Bowditch 2008)
- *theorem, broader than source* — Curve-graph hyperbolicity, tight geodesics, Bell–Fujiwara–Buyalo tree-product embeddings, BBF mapping class group blowup specializations, tree witnesses, and genus-0/1 sharpness counterexamples. (27 declarations; Bowditch 2008; Bell & Fujiwara 2008; Buyalo & Schroeder 2007; Farb & Margalit 2011)

**Sources**: [Masur & Minsky 1999](https://doi.org/10.1007/s002220050343), *Geometry of the complex of curves I: Hyperbolicity*; [Masur & Minsky 2000](https://doi.org/10.1007/pl00001643), *Geometry of the complex of curves II: Hierarchical structure*; [Bowditch 2008](https://doi.org/10.1007/s00222-007-0081-y), *Tight geodesics in the curve complex*; [Harvey 1981](https://doi.org/10.1515/9781400881550-019), *Boundary Structure of the Modular Group*; [Bestvina, Bromberg & Fujiwara 2015](https://doi.org/10.1007/s10240-014-0067-4), *Constructing group actions on quasi-trees and applications to mapping class groups*; [Bell & Fujiwara 2008](https://doi.org/10.1112/jlms/jdm090), *The asymptotic dimension of a curve graph is finite*; [Buyalo & Schroeder 2007](https://doi.org/10.4171/036), *Elements of Asymptotic Geometry*; [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*


### Gromov Four-Point Hyperbolicity, Morse Stability, Dehn Presentations & Free-Group Trees

`PaperLib.GroupTheory.Hyperbolic.GromovProductMorseLemma.GromovMorseDehn` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Hyperbolic/GromovProductMorseLemma/GromovMorseDehn.lean) · 45 public theorems · 14 definitions · 1,268 lines

Flags: 2 formalization caveats

Self-contained development on `Mathlib`, `TauCeti`, and canonical `PaperLib` carriers under standard Lean axioms:

1. Quantitative equivalence between Gromov four-point hyperbolicity, tripod thinness, and Rips slimness on geodesic spaces (`gromovFourPoint_to_thinAndRips`, `ripsHyperbolic_to_thinAndGromov`, `gromovFourPoint_ripsThinTriangle_tfae`, `gromovFourPoint_ripsThinTriangle_equiv`).
2. Two-sided Hausdorff neighborhood stability (`WithinHausdorffDist`, `morseLemma_quasiGeodesic_hausdorffNeighborhood`, `morse_quasiGeodesic_hausdorffDist_le`), full `(L, C)`-quasi-isometry invariance on geodesic spaces (`quasiIsometry_isGromovHyperbolic_iff`), positive compact-interval witness (`withinHausdorffDist_Icc_witness`), and the Euclidean plane counterexample (`morse_euclideanFinTwo_counterexample`).
3. Dehn presentations (`IsDehnPresentation` over compiling `PaperLib.FreeMonoid.IsDehnRelatorSet`), `ℕ∞`-valued combinatorial relator area and Dehn function (`enatRelatorArea`, `relatorArea`, `enatDehnFunction`, `dehnFunction`), non-empty `ℤ / 2ℤ` Dehn presentation witness (`zmodTwo_dehnPresentation_witness`), linear isoperimetric area and decidable word problem (`dehnPresentation_linearIsoperimetric_wordProb`), and Gromov's Dehn presentation theorem (`ripsHyperbolic_cayley_exists_dehnPresentation_and_linearIsoperimetric`).
4. Zero-hyperbolic combinatorial trees and the rank-two free-group Schreier witness (`isTree_isRipsHyperbolicWith_zero`, `isTree_isGromovHyperbolicWith_zero`, `freeGroupFinTwoCayley_isTree`, `freeGroupTree_zeroHyperbolic_schreier_witness`).

**Public declarations** (extracted from source; the module docstring lists none)

`gromovFourPoint_iff_deltaHyperbolic`, `gromovFourPoint_to_thinAndRips`, `ripsHyperbolic_to_thinAndGromov`, `gromovFourPoint_ripsThinTriangle_tfae`, `gromovFourPoint_ripsThinTriangle_equiv`, `WithinHausdorffDist`, `withinHausdorffDist_iff`, `withinHausdorffDist_def`, `WithinHausdorffDist.nonneg`, `WithinHausdorffDist.symm`, `WithinHausdorffDist.mono`, `WithinHausdorffDist.hausdorffEDist_le`, `WithinHausdorffDist.hausdorffDist_le`, `morseLemma_quasiGeodesic_hausdorffNeighborhood`, `morse_quasiGeodesic_hausdorffDist_le`, `quasiIsometry_isGromovHyperbolic_iff`, `quasiIsometry_map_isGromovHyperbolic_iff`, `morse_euclideanFinTwo_counterexample`, `withinHausdorffDist_Icc_witness`, `signedConjugateRelators`, `signedConjugateRelators_def`, `mem_signedConjugateRelators_iff`, `enatRelatorArea`, `enatRelatorArea_def`, `relatorArea`, `relatorArea_def`, `relatorArea_le_of_list`, `relatorArea_one`, `HasLinearIsoperimetricIneq`, `hasLinearIsoperimetricIneq_iff`, `hasLinearIsoperimetricIneq_def`, `HasLinearIsoperimetricIneq.mono`, `enatDehnFunction`, `enatDehnFunction_def`, `dehnFunction`, `dehnFunction_def`, `enatDehnFunction_le_of_linear`, `dehnFunction_le_of_linear`, `dehnRelatorWords`, `dehnRelatorWords_def` …

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*


### Compact Ultrametric Cantor Visual Boundary of Regular Involution Cayley Trees

`PaperLib.GroupTheory.Hyperbolic.InvolutionCayleyTreeGeod.CayleyTreeBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Hyperbolic/InvolutionCayleyTreeGeod/CayleyTreeBoundary.lean) · 26 public theorems · 4 definitions · 496 lines

This module constructs and characterizes the visual boundary `∂T_I` of the regular involution Cayley tree `T_I` of the universal Coxeter group `W_I = *_{i ∈ I} (ℤ/2ℤ)` under standard Lean axioms:

1. **Infinite stutter-free rays and visual ultrametric**: `PaperLib.GroupTheory.Hyperbolic.InvolutionTreeRay` models points of `∂T_I` as sequences `r : ℕ → I` with `r n ≠ r (n + 1)`, equipped with the first disagreement index `firstDiff` (agreeing with `PiNat.firstDiff`) and the Gromov visual ultrametric `visualDist r₁ r₂ = (2 : ℝ)⁻¹ ^ (firstDiff h)` for `r₁ ≠ r₂`.
2. **Closed Cantor embedding and degree-two sharpness**: proves that `InvolutionTreeRay.toFun` is a closed topological embedding (in fact an isometry for `PiNat.metricSpace`) into `ℕ → I` with the discrete topology on `I`. Consequently `InvolutionTreeRay I` is always totally separated and totally disconnected (via `IsUltrametricDist`), compact whenever `[Finite I]`, and perfect (no isolated points) whenever `I` contains at least `3` distinct elements, while `Nat.card (InvolutionTreeRay (Fin 2)) = 2` (`PaperLib.GroupTheory.Hyperbolic.involutionTree_visualBoundary_cantorMetric`).

**Main definitions**

- `PaperLib.GroupTheory.Hyperbolic.InvolutionTreeRay`: infinite stutter-free geodesic rays from `1` in `T_I`.
- `PaperLib.GroupTheory.Hyperbolic.InvolutionTreeRay.alternating`: alternating ray on two distinct generators.
- `PaperLib.GroupTheory.Hyperbolic.InvolutionTreeRay.firstDiff`: first index where two distinct rays disagree.
- `PaperLib.GroupTheory.Hyperbolic.InvolutionTreeRay.visualDist`: visual ultrametric distance on `InvolutionTreeRay I`.
- `PaperLib.GroupTheory.Hyperbolic.InvolutionTreeRay.instMetricSpace`, `PaperLib.GroupTheory.Hyperbolic.InvolutionTreeRay.instIsUltrametricDist`, `PaperLib.GroupTheory.Hyperbolic.InvolutionTreeRay.instCompactSpace`: metric, ultrametric, and compactness instances on `InvolutionTreeRay I`.

**Main results**

- `PaperLib.GroupTheory.Hyperbolic.InvolutionTreeRay.firstDiff_eq_iff`, `PaperLib.GroupTheory.Hyperbolic.InvolutionTreeRay.min_firstDiff_le`: characterization and ultrametric inequality for the first disagreement index.
- `PaperLib.GroupTheory.Hyperbolic.InvolutionTreeRay.visualDist_ultrametric`, `PaperLib.GroupTheory.Hyperbolic.InvolutionTreeRay.dist_lt_pow_iff`: ultrametric inequality and prefix-agreement characterization of visual metric balls.
- `PaperLib.GroupTheory.Hyperbolic.InvolutionTreeRay.isClosedEmbedding_toFun`, `PaperLib.GroupTheory.Hyperbolic.InvolutionTreeRay.isClosedEmbedding_toFun_of_discrete`, `PaperLib.GroupTheory.Hyperbolic.InvolutionTreeRay.continuous_toFun`: closed topological embedding and continuity into `ℕ → I` with discrete `I`.
- `PaperLib.GroupTheory.Hyperbolic.InvolutionTreeRay.no_isolated_points_of_three_distinct`, `PaperLib.GroupTheory.Hyperbolic.involutionTree_visualBoundary_cantorMetric`: compact ultrametric Cantor space theorem for `|I| ≥ 3` and degree-two sharpness `|∂T_{Fin 2}| = 2`.

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*


### Regular Involution Cayley Trees, Geodesics, Tripod Medians, and Translation Axes

`PaperLib.GroupTheory.Hyperbolic.InvolutionCayleyTreeGeod.CayleyTreeGeodesic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Hyperbolic/InvolutionCayleyTreeGeod/CayleyTreeGeodesic.lean) · 49 public theorems · 15 definitions · 1,212 lines

Flags: 1 formalization caveat

This module develops the metric-tree geometry and isometry axis theory of the universal Coxeter group `W_I = UniversalCoxeterWord I`:

1. **Edge-`I`-colored `|I|`-regular simplicial Cayley tree `involutionCayleyGraph I`**: defines adjacency `Adj x y ↔ ∃ i : I, y = x * of i`, proves unique edge-coloring, exact `|I|`-regularity via `involutionCayleyNeighborEquiv`, left-translation automorphisms `leftTranslationAut`, connectedness, acyclicity (`SimpleGraph.IsTree`), exact word-metric distance `dist x y = (x⁻¹ * y).length`, unique reduced-word geodesics, tripod median `treeMedian`, and exact Gromov `0`-hyperbolicity (`involutionCayleyTree_uniqueGeodesic_zeroHyp`).
2. **Elliptic-vs-hyperbolic isometry trichotomy and bi-infinite invariant axis**: defines vertex displacement, vertex and geometric translation lengths, and periodic axis vertices `axisVertex`, and proves `cyclicallyReduced_translationLength_axis`.

**Main declarations**

- `GroupTheory.InvolutionCoxeterTree.involutionCayleyGraph`
- `GroupTheory.InvolutionCoxeterTree.involutionCayleyNeighborEquiv`
- `GroupTheory.InvolutionCoxeterTree.involutionCayleyTree_uniqueGeodesic_zeroHyp`
- `GroupTheory.InvolutionCoxeterTree.axisVertex`
- `GroupTheory.InvolutionCoxeterTree.cyclicallyReduced_translationLength_axis`

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*


