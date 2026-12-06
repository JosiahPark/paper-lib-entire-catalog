# Lattice Free

Area `PaperLib.Optimization.LatticeFree` of DeepMind's PaperLib: 12 modules, 266 public theorems, 37 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 36 | Lattice-Free Convex Sets, Lovász Characterization, and Lineality Rationality |
| `CornerRay` | 11 | BCCZ Corner-Ray Extremality and Lattice-Vertex Polyhedra |
| `CornerRayHull` | 7 | Corner-Ray Simplicial Cone Decomposition and Bounded Cut-Facet Equivalence |
| `Gauge` | 41 | Minkowski Gauge Duality for Lattice-Free Convex Sets and Minimal CCGFs |
| `IntersectionCut` | 28 | General Intersection Cuts from $S$-Free Convex Sets |
| `Planar` | 24 | Planar Classification of Maximal Lattice-Free Convex Sets and Split Polyhedra |
| `PlanarDensity` | 8 | Planar Extremality Characterization and Density of Extreme CCGFs |
| `PlanarQuad` | 35 | Planar Triangle and Quadrilateral Geometry for Continuous Relaxations |
| `PlanarQuadFacet` | 3 | Lattice-Free Planar Quadrilateral Facet Characterization |
| `Polyhedron` | 50 | Polyhedral Facet Theory, Lineality Decomposition, and Simplex Duality |
| `SimplexExtremality` | 7 | Simplex CCGF Extremality and Isolation of Affine-Deficient Simplices |
| `SimplexFacetDuality` | 16 | Simplex Facet Duality, Barycentric Coordinates, and Cut-Facet Rank Equivalence |

### Lattice-Free Convex Sets, Lovász Characterization, and Lineality Rationality

`PaperLib.Optimization.LatticeFree.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LatticeFree/Basic.lean) · 36 public theorems · 5 definitions · 1,481 lines

Foundational theory of $S$-free convex sets and maximal $S$-free convex sets on real topological vector spaces and finite-dimensional coordinate spaces `Fin n → ℝ`:

1. **Core predicates and invariance** (`\label{def:lf-basic}`): `IsLatticeFreeOn`, `IsMaximalLatticeFreeConvex`, monotonicity/antitonicity, translation invariance, linear equivalence invariance, and closedness of maximal $S$-free convex sets in finite-dimensional real normed spaces.
2. **Lovász polyhedral facet characterization** (`\label{thm:geoCGF}` part 2): `isMaximalLatticeFreeConvex_halfspaceInter_of_facet_points`, `isMaximalLatticeFreeConvex_affineLattice_iff_polyhedron_facets`, and `exists_isIrredundantHalfspaceRep_of_isMaximalLatticeFreeConvex`.
3. **Lineality rationality and orthogonal slice polytopality** (`\label{thm:corner-rays}` structural part): `recessionCone_eq_linealitySubmodule_of_maximalLatticeFree`, `span_int_inter_linealitySubmodule`, `span_rational_inter_linealitySubmodule`, `exists_rational_basis_linealitySubmodule`, `isBounded_orthogonalSlice_of_maximalLatticeFree`, and `isPolytope_orthogonalSlice_of_maximalLatticeFree`.
4. **Bounded lattice perturbation stability** (`\label{prop:lf-lattice-perturbation}`): `exists_pos_perturbed_halfspaceInter_inter_affineLattice_subset`.
5. **Nontrivial separation witnesses on `Fin 2 → ℝ`**.

**Main declarations**

- `Optimization.LatticeFree.IsLatticeFreeOn`, `Optimization.LatticeFree.IsMaximalLatticeFreeConvex`, `Optimization.LatticeFree.IsMaximalLatticeFreeConvex.isClosed`
- `Optimization.LatticeFree.isMaximalLatticeFreeConvex_halfspaceInter_of_facet_points`, `Optimization.LatticeFree.isMaximalLatticeFreeConvex_affineLattice_iff_polyhedron_facets`, `Optimization.LatticeFree.exists_isIrredundantHalfspaceRep_of_isMaximalLatticeFreeConvex`
- `Optimization.LatticeFree.recessionCone_eq_linealitySubmodule_of_maximalLatticeFree`, `Optimization.LatticeFree.span_int_inter_linealitySubmodule`, `Optimization.LatticeFree.span_rational_inter_linealitySubmodule`, `Optimization.LatticeFree.exists_rational_basis_linealitySubmodule`, `Optimization.LatticeFree.isBounded_orthogonalSlice_of_maximalLatticeFree`, `Optimization.LatticeFree.isPolytope_orthogonalSlice_of_maximalLatticeFree`
- `Optimization.LatticeFree.exists_pos_perturbed_halfspaceInter_inter_affineLattice_subset`

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Basu, Conforti, Cornuéjols & Zambelli 2010](https://doi.org/10.1287/moor.1100.0461), *Maximal Lattice-Free Convex Sets in Linear Subspaces*; [Borozan & Cornuéjols 2009](https://doi.org/10.1287/moor.1080.0370), *Minimal Valid Inequalities for Integer Constraints*; [Andersen, Louveaux, Weismantel & Wolsey 2007](https://doi.org/10.1007/978-3-540-72792-7_1), *Inequalities from Two Rows of a Simplex Tableau*; [Schnorr 1988](https://doi.org/10.1007/bfb0035826), *Geometry of numbers and integer programming*


### BCCZ Corner-Ray Extremality and Lattice-Vertex Polyhedra

`PaperLib.Optimization.LatticeFree.CornerRay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LatticeFree/CornerRay.lean) · 11 public theorems · 2 definitions · 1,045 lines

Basu–Conforti–Cornuéjols–Zambelli (BCCZ) corner-ray extremality characterization for maximal affine-lattice-free convex sets $K = P + L \subseteq \mathbb{R}^n$ ($0 \in \mathrm{int}(K)$, $L = \mathrm{lin}(K)$, $P = K \cap L^\perp$), together with polytope/bounded specializations, sharp lattice-vertex extremality theorems, and `Fin 2 → ℝ` witnesses:

1. **BCCZ corner-ray extremality equivalence** (`\label{thm:corner-rays}`): for a maximal $(b + \mathbb{Z}^n)$-free convex set $K$ with $0 \in \mathrm{int}(K)$, $r : \mathrm{Fin}\,k \to \mathbb{R}^n$ enumerating $P.\mathrm{extremePoints}\,\mathbb{R}$, and $l : \mathrm{Fin}\,h \to \mathbb{R}^n$ a rational spanning family (in particular, rational basis) of $L$, `gauge K` is an extreme continuous cut-generating function for `affineLattice b` if and only if $\sum_{i=1}^k s_i \ge 1$ is an extreme cut inequality on $\mathrm{conv}(C_{b + \mathbb{Z}^n}(r, l))$ (and equivalently on the signed ray family $(r, l, -l)$), specializing for bounded sets and polytopes to $\mathrm{conv}(C_{b + \mathbb{Z}^n}(r))$ and to `IsCutFacet` (`isExtremeCCGF_gauge_iff_isExtremeCutIneq_cornerRays`, `isExtremeCCGF_gauge_iff_extremePoints_and_rationalBasis`, `isExtremeCCGF_gauge_iff_extremePoints_and_signedBasis`, `isExtremeCCGF_gauge_iff_isExtremeCutIneq_of_isBounded`, `isExtremeCCGF_gauge_iff_isExtremeCutIneq_of_isPolytope`, `isExtremeCCGF_gauge_iff_isCutFacet_of_isBounded`).
2. **Lattice-vertex extremality** (sharp repair of the lattice-vertex remark): every maximal $(b + \mathbb{Z}^n)$-free convex set $K$ with $0 \in \mathrm{int}(K)$ whose orthogonal-slice extreme points lie in $b + \mathbb{Z}^n$ (in particular, every maximal $(b + \mathbb{Z}^n)$-free polytope with $K.\mathrm{extremePoints}\,\mathbb{R} \subseteq b + \mathbb{Z}^n$) yields an extreme CCGF `gauge K` (`isExtremeCCGF_gauge_of_slice_extremePoints_subset`, `isExtremeCCGF_gauge_of_isBounded_extremePoints_subset`, `isExtremeCCGF_gauge_of_isPolytope_extremePoints_subset`).
3. **Nontrivial witnesses on `Fin 2 → ℝ`**: positive witness via the centered unit strip $[-1/2, 1/2] \times \mathbb{R}$, and sharpness counterexample via the non-maximal lattice-vertex square $[-1/2, 1/2]^2$ for $b = (1/2, 1/2)$.

**Main declarations**

- `Optimization.LatticeFree.isExtremeCCGF_gauge_iff_isExtremeCutIneq_cornerRays`, `Optimization.LatticeFree.isExtremeCCGF_gauge_iff_extremePoints_and_rationalBasis`, `Optimization.LatticeFree.isExtremeCCGF_gauge_iff_extremePoints_and_signedBasis`, `Optimization.LatticeFree.isExtremeCCGF_gauge_iff_isExtremeCutIneq_of_isBounded`, `Optimization.LatticeFree.isExtremeCCGF_gauge_iff_isExtremeCutIneq_of_isPolytope`, `Optimization.LatticeFree.isExtremeCCGF_gauge_iff_isCutFacet_of_isBounded`.
- `Optimization.LatticeFree.isExtremeCCGF_gauge_of_slice_extremePoints_subset`, `Optimization.LatticeFree.isExtremeCCGF_gauge_of_isBounded_extremePoints_subset`, `Optimization.LatticeFree.isExtremeCCGF_gauge_of_isPolytope_extremePoints_subset`.
- `Optimization.LatticeFree.exists_maximalLatticeFree_isExtremeCCGF_gauge_fin_two`, `Optimization.LatticeFree.exists_isPolytope_extremePoints_subset_not_isExtremeCCGF_fin_two`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Basu, Conforti, Cornuéjols & Zambelli 2010](https://doi.org/10.1287/moor.1100.0461), *Maximal Lattice-Free Convex Sets in Linear Subspaces*; [Basu, Conforti, Cornuéjols & Zambelli 2010](https://doi.org/10.1137/090756375), *Minimal Inequalities for an Infinite Relaxation of Integer Programs*; [Borozan & Cornuéjols 2009](https://doi.org/10.1287/moor.1080.0370), *Minimal Valid Inequalities for Integer Constraints*


### Corner-Ray Simplicial Cone Decomposition and Bounded Cut-Facet Equivalence

`PaperLib.Optimization.LatticeFree.CornerRayHull` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LatticeFree/CornerRayHull.lean) · 7 public theorems · 0 definitions · 712 lines

Polyhedral corner-ray decomposition of Minkowski gauges on maximal affine-lattice-free convex sets $K = P + L \subseteq \mathbb{R}^n$ ($L = \mathrm{lin}(K)$, $P = K \cap L^\perp$) and cut-facet equivalence for bounded corner-ray feasible sets:

1. **Orthogonal-slice vertices and simplicial corner-ray decomposition**: every extreme point of $P = K \cap L^\perp$ lies outside $\mathrm{int}(K)$ and satisfies $\gamma_K(v) = 1$; every $x \in \mathbb{R}^n$ decomposes as a nonnegative conic combination of extreme points of $P$ and signed basis vectors $\pm l_j$ of $L$ supported on an active-facet simplicial cone where $\gamma_K$ is linear (`notMem_interior_of_mem_extremePoints_orthogonalSlice`, `gauge_eq_one_of_mem_extremePoints_orthogonalSlice`, `exists_orthogonal_conic_rep_gauge_eq`, `exists_conic_decomp_orthogonalSlice_add_lineality`, `exists_simplicialCone_gauge_linear_decomp`).
2. **Cut-facet convex-hull invariance and bounded equivalence**: `IsCutFacet (convexHull ℝ P) c ↔ IsCutFacet P c` unconditionally for any $P \subseteq \mathbb{R}^k$, and for every bounded maximal $(b + \mathbb{Z}^n)$-free convex set $K$ with $0 \in \mathrm{int}(K)$ and vertices $r : \mathrm{Fin}\,k \to \mathbb{R}^n$, extremality of $\sum_{i=1}^k s_i \ge 1$ on $C_{b + \mathbb{Z}^n}(r)$ is equivalent to defining a cut facet (`isCutFacet_convexHull_iff`, `isExtremeCutIneq_continuousFeasibleSet_iff_isCutFacet_of_isBounded`).

**Main declarations**

- `Optimization.LatticeFree.notMem_interior_of_mem_extremePoints_orthogonalSlice`, `Optimization.LatticeFree.gauge_eq_one_of_mem_extremePoints_orthogonalSlice`, `Optimization.LatticeFree.exists_orthogonal_conic_rep_gauge_eq`, `Optimization.LatticeFree.exists_conic_decomp_orthogonalSlice_add_lineality`, `Optimization.LatticeFree.exists_simplicialCone_gauge_linear_decomp`.
- `Optimization.LatticeFree.isCutFacet_convexHull_iff`, `Optimization.LatticeFree.isExtremeCutIneq_continuousFeasibleSet_iff_isCutFacet_of_isBounded`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Basu, Conforti, Cornuéjols & Zambelli 2010](https://doi.org/10.1287/moor.1100.0461), *Maximal Lattice-Free Convex Sets in Linear Subspaces*; [Basu, Conforti, Cornuéjols & Zambelli 2010](https://doi.org/10.1137/090756375), *Minimal Inequalities for an Infinite Relaxation of Integer Programs*; [Conforti, Cornuéjols, Daniilidis et al. 2014](https://doi.org/10.1287/moor.2014.0670), *Cut-Generating Functions and S -Free Sets*


### Minkowski Gauge Duality for Lattice-Free Convex Sets and Minimal CCGFs

`PaperLib.Optimization.LatticeFree.Gauge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LatticeFree/Gauge.lean) · 41 public theorems · 1 definitions · 987 lines

Minkowski gauge duality between minimal continuous cut-generating functions (CCGFs) on an affine lattice $b + \mathbb{Z}^\iota$ and maximal $(b + \mathbb{Z}^\iota)$-free convex sets containing the origin in their interior, together with exact polyhedral gauge and $\ell_1$-sphere norm formulas and perturbation stability estimates:

1. **Gauge invariance, sublevel sets, and lineality**: linear-equivalence invariance of `gauge`, `IsContinuousCGF`, `IsMinimalCCGF`, and `IsExtremeCCGF`; sublinearity of `gauge K`; closed-convex sublevel recovery `{x | gauge K x ≤ 1} = K` and `{x | gauge K x ≤ c} = c • K`; recession-cone and lineality-space kernel characterizations (`gauge K v = 0`).
2. **Minkowski gauge duality**: nonnegativity of sublinear / minimal CCGFs on `affineLattice b`, maximal lattice-freeness of the unit sublevel set `{x | ψ x ≤ 1}`, minimality of `gauge K` for maximal `(affineLattice b)`-free convex sets with `0 ∈ interior K`, and full existence and unique-existence equivalences (`isMinimalCCGF_affineLattice_iff_exists_maximalLatticeFree_gauge`, `isMinimalCCGF_affineLattice_iff_existsUnique_maximalLatticeFree_gauge`).
3. **Polyhedral gauge and $\ell_1$-sphere norm formulas**: unit-RHS normalization of irredundant half-space representations with `0 ∈ interior K`, general formulas `gauge (halfspaceInter a (fun _ ↦ 1)) r = max 0 (sup' i, a i ⬝ᵥ r)` and `l1SphereSup (gauge (halfspaceInter a (fun _ ↦ 1))) = sup' i, ‖a i‖` (plus `⨆` forms), and unconditional nonnegativity of `sup' i, a i ⬝ᵥ r` for any `(affineLattice b)`-free polyhedron.
4. **$\ell_1$-sphere perturbation and sublevel inclusion bounds**: Lipschitz dependence of polyhedral gauges on normal vectors in `l1SphereNorm` and `l1SphereSup`, bounded-set $\ell_1$-norm vs gauge inequality, and sublevel containment `{x | ψ x ≤ 1} ⊆ (1 - ε M)⁻¹ • K` under $\ell_1$-sphere approximation.
5. **Nontrivial separation witnesses on `Fin 2 → ℝ`**.

**Main declarations**

- `Optimization.LatticeFree.gauge_image_linearEquiv`, `Optimization.LatticeFree.gauge_image_linearEquiv_apply`, `Optimization.LatticeFree.isSublinear_gauge`, `Optimization.LatticeFree.isContinuousCGF_image_linearEquiv_iff`, `Optimization.LatticeFree.isMinimalCCGF_image_linearEquiv_iff`, `Optimization.LatticeFree.isExtremeCCGF_image_linearEquiv_iff`.
- `Optimization.LatticeFree.gauge_le_one_iff_mem`, `Optimization.LatticeFree.setOf_gauge_le_one_eq`, `Optimization.LatticeFree.setOf_gauge_le_eq_smul`, `Optimization.LatticeFree.gauge_eq_zero_iff_mem_recessionCone`, `Optimization.LatticeFree.gauge_eq_zero_iff_mem_linealitySubmodule`, `Optimization.LatticeFree.gauge_add_of_mem_linealitySubmodule`.
- `Optimization.LatticeFree.nonneg_of_isSublinear_isContinuousCGF_affineLattice`, `Optimization.LatticeFree.nonneg_of_isMinimalCCGF_affineLattice`, `Optimization.LatticeFree.isMaximalLatticeFreeConvex_sublevel_of_isMinimalCCGF`, `Optimization.LatticeFree.isMinimalCCGF_gauge_of_isMaximalLatticeFreeConvex`, `Optimization.LatticeFree.eq_of_isMaximalLatticeFreeConvex_gauge_eq`, `Optimization.LatticeFree.isMinimalCCGF_affineLattice_iff_exists_maximalLatticeFree_gauge`, `Optimization.LatticeFree.isMinimalCCGF_affineLattice_iff_existsUnique_maximalLatticeFree_gauge`.
- `Optimization.LatticeFree.zero_mem_interior_halfspaceInter_one`, `Optimization.LatticeFree.halfspaceInter_normalize_one`, `Optimization.LatticeFree.isIrredundantHalfspaceRep_normalize_one`, `Optimization.LatticeFree.exists_isIrredundantHalfspaceRep_one_of_isMaximalLatticeFreeConvex`, `Optimization.LatticeFree.gauge_halfspaceInter_one_eq_max_sup'`, `Optimization.LatticeFree.gauge_halfspaceInter_one_eq_max_iSup`, `Optimization.LatticeFree.l1SphereSup_gauge_halfspaceInter_one`, `Optimization.LatticeFree.l1SphereNorm_gauge_halfspaceInter_one`, `Optimization.LatticeFree.l1SphereSup_gauge_halfspaceInter_one_eq_iSup`, `Optimization.LatticeFree.nonempty_univ_of_isLatticeFreeOn_halfspaceInter_one`, `Optimization.LatticeFree.nonneg_sup'_dotProduct_of_isLatticeFreeOn_halfspaceInter_one`, `Optimization.LatticeFree.gauge_halfspaceInter_one_eq_sup'_of_isLatticeFreeOn`, `Optimization.LatticeFree.gauge_halfspaceInter_one_eq_iSup_of_isLatticeFreeOn`.
- `Optimization.LatticeFree.abs_gauge_halfspaceInter_one_sub_le`, `Optimization.LatticeFree.l1SphereNorm_gauge_halfspaceInter_one_sub_le`, `Optimization.LatticeFree.l1SphereSup_gauge_halfspaceInter_one_sub_le`, `Optimization.LatticeFree.l1Norm_le_mul_gauge`, `Optimization.LatticeFree.sublevel_subset_smul_of_l1SphereSup_sub_le`, `Optimization.LatticeFree.sublevel_subset_smul_of_l1SphereNorm_sub_le`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Borozan & Cornuéjols 2009](https://doi.org/10.1287/moor.1080.0370), *Minimal Valid Inequalities for Integer Constraints*; [Basu, Conforti, Cornuéjols & Zambelli 2010](https://doi.org/10.1137/090756375), *Minimal Inequalities for an Infinite Relaxation of Integer Programs*; [Conforti, Cornuéjols, Daniilidis et al. 2014](https://doi.org/10.1287/moor.2014.0670), *Cut-Generating Functions and S -Free Sets*; [Basu, Conforti & Di Summa 2015](https://doi.org/10.1007/s10107-015-0890-5), *A geometric approach to cut-generating functions*


### General Intersection Cuts from $S$-Free Convex Sets

`PaperLib.Optimization.LatticeFree.IntersectionCut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LatticeFree/IntersectionCut.lean) · 28 public theorems · 3 definitions · 738 lines

Boundary exit distances, inverse step-length functionals, Balas's general intersection cut theorem for $S$-free closed convex sets in real topological vector spaces, closed-form half-space specializations, and nontrivial `Fin 2 → ℝ` witnesses and sharpness counterexamples:

1. **Boundary exit distance (`stepLength` and `invStepLength`)** (`\label{def:lf-intersection-cut-step}`): for a subset `B : Set E`, base point `xbar : E`, and ray direction `r : E`, `stepLength B xbar r` is the extended nonnegative supremum of step lengths `η : ℝ≥0` keeping `xbar + (η : ℝ) • r ∈ B`, and `invStepLength B xbar r` is its real reciprocal `(stepLength B xbar r)⁻¹.toReal` (vanishing on infinite recession rays). Includes convexity characterization of `stepLength = ⊤`, strict positivity from `xbar ∈ interior B`, boundary attainment when `B` is closed and `stepLength ≠ ⊤`, recession-cone membership when `B` is closed convex and `stepLength = ⊤`, and closed-form half-space and dot-product formulas (`\label{prop:lf-halfspace-intersection-cut}`).
2. **Balas's Intersection Cut Theorem** (`\label{thm:lf-intersection-cut}`): for any closed convex $S$-free set `B` with `xbar ∈ interior B`, any finite conic representation `xbar + ∑ j, s j • r j ∈ S` with `s j ≥ 0` satisfies the valid cut `1 ≤ ∑ j, invStepLength B xbar (r j) * s j` (`intersectionCut_valid_of_conic`), handling mixed finite and infinite (`⊤`) rays cleanly via `Set.recessionCone ℝ B` and `Convex.combo_interior_self_mem_interior`. Yields tableau validity and strict violation at `xbar` (`intersectionCut_valid_and_violated_of_tableau`) and explicit half-space / dot-product forms (`halfspace_intersectionCut_valid_and_violated`, `halfspace_dotProduct_intersectionCut_valid_and_violated`).
3. **Nontrivial `Fin 2 → ℝ` witnesses and sharpness counterexamples** (`\label{rem:lf-intersection-cut-witness}`): a concrete mixed half-space intersection cut with one finite ray and one infinite ray (`exists_intersectionCut_mixed_fin_two`), together with counterexamples showing that neither `IsLatticeFreeOn` (`exists_not_intersectionCut_valid_of_not_isLatticeFreeOn`) nor `Convex ℝ B` (`exists_not_intersectionCut_valid_of_not_convex`) can be dropped.

**Main declarations**

- `Optimization.LatticeFree.stepLength`, `Optimization.LatticeFree.stepLength_def`, `Optimization.LatticeFree.stepLength_eq_top_iff`, `Optimization.LatticeFree.pos_stepLength_of_mem_interior`, `Optimization.LatticeFree.add_toReal_stepLength_smul_mem`, `Optimization.LatticeFree.add_smul_mem_recessionCone_of_stepLength_eq_top`
- `Optimization.LatticeFree.invStepLength`, `Optimization.LatticeFree.invStepLength_def`, `Optimization.LatticeFree.invStepLength_nonneg`, `Optimization.LatticeFree.invStepLength_eq_zero_of_stepLength_eq_top`, `Optimization.LatticeFree.invStepLength_pos_of_mem_interior_of_ne_top`
- `Optimization.LatticeFree.stepLength_halfspace_le_of_nonpos`, `Optimization.LatticeFree.stepLength_halfspace_le_of_pos`, `Optimization.LatticeFree.invStepLength_halfspace_le`, `Optimization.LatticeFree.invStepLength_halfspace_dotProduct`
- `Optimization.LatticeFree.intersectionCut_valid_of_conic`, `Optimization.LatticeFree.intersectionCut_valid_and_violated_of_tableau`, `Optimization.LatticeFree.halfspace_intersectionCut_valid_and_violated`, `Optimization.LatticeFree.halfspace_dotProduct_intersectionCut_valid_and_violated`
- `Optimization.LatticeFree.exists_intersectionCut_mixed_fin_two`, `Optimization.LatticeFree.exists_not_intersectionCut_valid_of_not_isLatticeFreeOn`, `Optimization.LatticeFree.exists_not_intersectionCut_valid_of_not_convex`

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Balas 1971](https://doi.org/10.1287/opre.19.1.19), *Intersection Cuts—A New Type of Cutting Planes for Integer Programming*; [Andersen, Louveaux, Weismantel & Wolsey 2007](https://doi.org/10.1007/978-3-540-72792-7_1), *Inequalities from Two Rows of a Simplex Tableau*; [Conforti, Cornuéjols, Daniilidis et al. 2014](https://doi.org/10.1287/moor.2014.0670), *Cut-Generating Functions and S -Free Sets*


### Planar Classification of Maximal Lattice-Free Convex Sets and Split Polyhedra

`PaperLib.Optimization.LatticeFree.Planar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LatticeFree/Planar.lean) · 24 public theorems · 1 definitions · 976 lines

Split polyhedra in arbitrary finite dimension `Fin n → ℝ`, the Cornuéjols–Margot planar trichotomy for full-dimensional maximal `(b + ℤ^2)`-free convex sets, and structural and extremality properties of maximal lattice-free split polyhedra:

1. **Split polyhedra (`IsSplitPolyhedron`)**: general definition in `Fin n → ℝ` as a nondegenerate parallel slab `{x | c₁ ≤ a ⬝ᵥ x ∧ a ⬝ᵥ x ≤ c₂}` (`a ≠ 0`, `c₁ < c₂`), canonical two-row irredundant half-space representation (`IsSplitPolyhedron.exists_irredundant_halfspaceInter`), basic convexity, topology, polyhedrality, and lineality API (`convex`, `isClosed`, `interior_nonempty`, `isConvexPolyhedron`, `finrank_linealitySubmodule`, `not_isBounded_of_two_le`), and nontrivial positive and negative witnesses on `Fin 2 → ℝ`.
2. **Planar maximal lattice-free trichotomy (`planar_maximalLatticeFree_trichotomy`)**: every full-dimensional (`(interior K).Nonempty`) maximal `(b + ℤ^2)`-free convex set `K ⊆ (Fin 2 → ℝ)` is a split polyhedron (`IsSplitPolyhedron K`), a full-dimensional triangle (`IsFullDimSimplex K`), or a planar quadrilateral (`IsPlanarQuad K`).
3. **Maximal lattice-free split structure and extremality**:
- Integer normal characterization (`IsSplitPolyhedron.exists_int_normal_of_maximalLatticeFree`): every maximal `(b + ℤ^n)`-free split polyhedron admits a nonzero integer normal `p ∈ ℤ^n` with slab bounds `c₁ < c₂` each attained by points of `b + ℤ^n`.
- Explicit gauge formula (`IsSplitPolyhedron.gauge_eq_max_of_zero_mem_interior`): for any split polyhedron `K = {x | -c₁ ≤ a ⬝ᵥ x ∧ a ⬝ᵥ x ≤ c₂}` with `0 < c₁, c₂`, `gauge K r = max ((a ⬝ᵥ r) / c₂) (-(a ⬝ᵥ r) / c₁)`.
- Extremality of split gauges (`isExtremeCCGF_gauge_of_isSplitPolyhedron`): for any `b : Fin n → ℝ` and any maximal `(b + ℤ^n)`-free split polyhedron `K` with `0 ∈ interior K`, `gauge K` is an extreme continuous cut-generating function (`IsExtremeCCGF`) for `affineLattice b` (in arbitrary dimension `n`).

**Main declarations**

- `Optimization.LatticeFree.IsSplitPolyhedron`, `Optimization.LatticeFree.isSplitPolyhedron_def`, `Optimization.LatticeFree.isSplitPolyhedron_iff`, `Optimization.LatticeFree.isSplitPolyhedron_iff_unitWidth`, `Optimization.LatticeFree.isIrredundantHalfspaceRep_split`, `Optimization.LatticeFree.IsSplitPolyhedron.exists_irredundant_halfspaceInter`, `Optimization.LatticeFree.IsSplitPolyhedron.convex`, `Optimization.LatticeFree.IsSplitPolyhedron.isClosed`, `Optimization.LatticeFree.IsSplitPolyhedron.interior_nonempty`, `Optimization.LatticeFree.IsSplitPolyhedron.isConvexPolyhedron`, `Optimization.LatticeFree.IsSplitPolyhedron.finrank_linealitySubmodule`, `Optimization.LatticeFree.IsSplitPolyhedron.not_isBounded_of_two_le`, `Optimization.LatticeFree.IsSplitPolyhedron.eq_slab_of_zero_mem_interior`, `Optimization.LatticeFree.gauge_split_slab`, `Optimization.LatticeFree.IsSplitPolyhedron.gauge_eq_max_of_zero_mem_interior`
- `Optimization.LatticeFree.planar_maximalLatticeFree_trichotomy`
- `Optimization.LatticeFree.IsSplitPolyhedron.exists_int_normal_of_maximalLatticeFree`, `Optimization.LatticeFree.IsSplitPolyhedron.exists_int_normal_of_zero_mem_interior`, `Optimization.LatticeFree.isMinimalCCGF_gauge_of_isSplitPolyhedron`, `Optimization.LatticeFree.isExtremeCCGF_gauge_of_isSplitPolyhedron`
- `Optimization.LatticeFree.exists_isSplitPolyhedron_fin_two`, `Optimization.LatticeFree.exists_not_isSplitPolyhedron_fin_two`

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Dey & Wolsey 2010](https://doi.org/10.1007/s10107-010-0362-x), *Two row mixed-integer cuts via lifting*; [Cornuéjols & Margot 2008](https://doi.org/10.1007/s10107-008-0221-1), *On the facets of mixed integer programs with two integer variables and two constraints*; [Andersen, Louveaux, Weismantel & Wolsey 2007](https://doi.org/10.1007/978-3-540-72792-7_1), *Inequalities from Two Rows of a Simplex Tableau*; [Basu, Conforti, Cornuéjols & Zambelli 2010](https://doi.org/10.1287/moor.1100.0461), *Maximal Lattice-Free Convex Sets in Linear Subspaces*


### Planar Extremality Characterization and Density of Extreme CCGFs

`PaperLib.Optimization.LatticeFree.PlanarDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LatticeFree/PlanarDensity.lean) · 8 public theorems · 3 definitions · 945 lines

Cornuéjols–Margot extremality characterizations for maximal $(b + \mathbb{Z}^2)$-free planar triangles and quadrilaterals, single-facet tilt perturbation of maximal $(b + \mathbb{Z}^2)$-free quadrilaterals, and density of extreme continuous cut-generating functions in the set of minimal continuous cut-generating functions on `Fin 2 → ℝ`:

1. **Maximal planar triangle extremality**: every maximal `(affineLattice b)`-free triangle (`IsFullDimSimplex K`) in `Fin 2 → ℝ` with `0 ∈ interior K` induces an extreme continuous CGF `gauge K` (`isExtremeCCGF_gauge_of_isFullDimSimplex_planar`).
2. **Maximal planar quadrilateral extremality**: on a maximal `(affineLattice b)`-free ordered planar quadrilateral `K` with vertices `r : Fin 4 → Fin 2 → ℝ`, every lattice point on a closed edge `[r i, r (i + 1)]` lies strictly in the open edge (`IsOrderedPlanarQuad.mem_openSegment_of_maximalLatticeFree`), and when `0 ∈ interior K`, `gauge K` is an extreme continuous CGF if and only if the alternating edge-ratio condition `HasAlternatingQuadRatio r w` fails (`isExtremeCCGF_gauge_of_isPlanarQuad_iff`).
3. **Single-facet tilt perturbation and planar density**: tilting one facet of a maximal `(affineLattice b)`-free planar quadrilateral around its unique edge lattice point yields an arbitrarily close extreme maximal `(affineLattice b)`-free planar quadrilateral (`exists_isExtremeCCGF_isPlanarQuad_l1SphereSup_lt`), establishing density of extreme CCGFs among minimal CCGFs on `Fin 2 → ℝ` in both `l1SphereNorm` and `l1SphereSup` (`exists_isExtremeCCGF_l1SphereNorm_lt_planar`, `exists_isExtremeCCGF_l1SphereSup_lt_planar`).
4. **Nontrivial witnesses on `Fin 2 → ℝ`**: explicit maximal `((1/2, 1/2) + ℤ²)`-free planar quadrilateral whose gauge is minimal but non-extreme (`exists_nonExtreme_isMinimalCCGF_planar_quad_fin_two`) and maximal `((1/2, 1/2) + ℤ²)`-free planar triangle whose gauge is both minimal and extreme (`exists_extreme_isMinimalCCGF_planar_triangle_fin_two`).

**Main declarations**

- `Optimization.LatticeFree.isExtremeCCGF_gauge_of_isFullDimSimplex_planar`
- `Optimization.LatticeFree.IsOrderedPlanarQuad.mem_openSegment_of_maximalLatticeFree`
- `Optimization.LatticeFree.isExtremeCCGF_gauge_of_isPlanarQuad_iff`
- `Optimization.LatticeFree.exists_isExtremeCCGF_isPlanarQuad_l1SphereSup_lt`
- `Optimization.LatticeFree.exists_isExtremeCCGF_l1SphereNorm_lt_planar`
- `Optimization.LatticeFree.exists_isExtremeCCGF_l1SphereSup_lt_planar`
- `Optimization.LatticeFree.exists_nonExtreme_isMinimalCCGF_planar_quad_fin_two`
- `Optimization.LatticeFree.exists_extreme_isMinimalCCGF_planar_triangle_fin_two`

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Cornuéjols & Margot 2008](https://doi.org/10.1007/s10107-008-0221-1), *On the facets of mixed integer programs with two integer variables and two constraints*; [Basu, Conforti, Cornuéjols & Zambelli 2010](https://doi.org/10.1137/090756375), *Minimal Inequalities for an Infinite Relaxation of Integer Programs*; [Conforti, Cornuéjols, Daniilidis et al. 2014](https://doi.org/10.1287/moor.2014.0670), *Cut-Generating Functions and S -Free Sets*; [Basu, Conforti & Di Summa 2015](https://doi.org/10.1007/s10107-015-0890-5), *A geometric approach to cut-generating functions*


### Planar Triangle and Quadrilateral Geometry for Continuous Relaxations

`PaperLib.Optimization.LatticeFree.PlanarQuad` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LatticeFree/PlanarQuad.lean) · 35 public theorems · 5 definitions · 987 lines

Reusable two-dimensional convex polygon geometry, alternating edge ratios, and the Cornuéjols–Margot planar triangle facet theorem for continuous cut relaxations on `Fin 2 → ℝ`, formulated directly in terms of interior disjointness `Disjoint (interior K) S`:

1. **Planar quadrilaterals and cyclic edge order**: `IsPlanarQuad`, `IsOrderedPlanarQuad`, facet–vertex incidence counting on `Fin 2 → ℝ`, and the equivalence bridges `IsOrderedPlanarQuad.isPlanarQuad`, `IsOrderedPlanarQuad.exists_ordered_halfspaceRep`, and `IsPlanarQuad.exists_isOrderedPlanarQuad`.
2. **Alternating quadrilateral edge ratios**: `HasAlternatingQuadRatio`, its open-segment barycentric characterization (`hasAlternatingQuadRatio_iff_of_openSegment_weights`), and norm-independence across arbitrary linear equivalences (`hasAlternatingQuadRatio_iff_linearEquiv_norm`).
3. **Vertex gauges and planar triangle facets**: `gauge_planar_triangle_vertex_eq_one`, `gauge_planar_quad_vertex_eq_one`, and the triangle facet theorem `isCutFacet_continuousFeasibleSet_planar_triangle`.
4. **Nontrivial separation witnesses**: positive and negative witnesses on `Fin 2 → ℝ` for `IsPlanarQuad`, `IsOrderedPlanarQuad`, and `HasAlternatingQuadRatio`.

**Main declarations**

- `Optimization.LatticeFree.IsPlanarQuad`, `Optimization.LatticeFree.IsOrderedPlanarQuad`, `Optimization.LatticeFree.IsOrderedPlanarQuad.eq_convexHull`, `Optimization.LatticeFree.IsOrderedPlanarQuad.injective`, `Optimization.LatticeFree.IsOrderedPlanarQuad.extremePoints_eq`, `Optimization.LatticeFree.IsOrderedPlanarQuad.isFacet_edge`, `Optimization.LatticeFree.IsOrderedPlanarQuad.isPlanarQuad`, `Optimization.LatticeFree.IsOrderedPlanarQuad.exists_ordered_halfspaceRep`, `Optimization.LatticeFree.IsPlanarQuad.exists_isOrderedPlanarQuad`
- `Optimization.LatticeFree.HasAlternatingQuadRatio`, `Optimization.LatticeFree.norm_sub_div_norm_sub_eq_of_openSegment_weight`, `Optimization.LatticeFree.hasAlternatingQuadRatio_iff_of_openSegment_weights`, `Optimization.LatticeFree.hasAlternatingQuadRatio_iff_linearEquiv_norm`
- `Optimization.LatticeFree.gauge_planar_triangle_vertex_eq_one`, `Optimization.LatticeFree.gauge_planar_quad_vertex_eq_one`, `Optimization.LatticeFree.isCutFacet_continuousFeasibleSet_planar_triangle`

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Cornuéjols & Margot 2008](https://doi.org/10.1007/s10107-008-0221-1), *On the facets of mixed integer programs with two integer variables and two constraints*; [Dey & Wolsey 2010](https://doi.org/10.1007/s10107-010-0362-x), *Two row mixed-integer cuts via lifting*; [Andersen, Louveaux, Weismantel & Wolsey 2007](https://doi.org/10.1007/978-3-540-72792-7_1), *Inequalities from Two Rows of a Simplex Tableau*


### Lattice-Free Planar Quadrilateral Facet Characterization

`PaperLib.Optimization.LatticeFree.PlanarQuadFacet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LatticeFree/PlanarQuadFacet.lean) · 3 public theorems · 2 definitions · 939 lines

Cornuéjols–Margot lattice-point classification and cut-facet equivalence for cyclically ordered lattice-free planar quadrilaterals on `Fin 2 → ℝ`:

1. **Unimodular parallelogram structure**: any four lattice points `w i ∈ affineLattice b ∩ openSegment ℝ (r i) (r (i + 1))` on the open edges of a lattice-free ordered planar quadrilateral form a unimodular parallelogram `w 0 + w 2 = w 1 + w 3` (`IsOrderedPlanarQuad.edge_points_parallelogram`).
2. **Complete boundary lattice-point classification**: no quadrilateral vertices and no second edge points lie in `affineLattice b`, so `K ∩ affineLattice b = Set.range w` (`IsOrderedPlanarQuad.inter_affineLattice_eq_range`).
3. **Planar quadrilateral facet equivalence**: `∑ i, s i ≥ 1` defines a cut facet of `continuousFeasibleSet (affineLattice b) r` if and only if the alternating edge-ratio condition `HasAlternatingQuadRatio r w` fails (`isCutFacet_continuousFeasibleSet_planar_quad_iff`).

**Main declarations**

- `Optimization.LatticeFree.IsOrderedPlanarQuad.edge_points_parallelogram`
- `Optimization.LatticeFree.IsOrderedPlanarQuad.inter_affineLattice_eq_range`
- `Optimization.LatticeFree.isCutFacet_continuousFeasibleSet_planar_quad_iff`

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Cornuéjols & Margot 2008](https://doi.org/10.1007/s10107-008-0221-1), *On the facets of mixed integer programs with two integer variables and two constraints*; [Dey & Wolsey 2010](https://doi.org/10.1007/s10107-010-0362-x), *Two row mixed-integer cuts via lifting*; [Basu, Conforti, Cornuéjols & Zambelli 2010](https://doi.org/10.1137/090756375), *Minimal Inequalities for an Infinite Relaxation of Integer Programs*


### Polyhedral Facet Theory, Lineality Decomposition, and Simplex Duality

`PaperLib.Optimization.LatticeFree.Polyhedron` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LatticeFree/Polyhedron.lean) · 50 public theorems · 11 definitions · 1,242 lines

Reusable polyhedral geometry on finite coordinate spaces `n → ℝ` and `Fin n → ℝ`, built on `Matrix.halfspacePolyhedron`, `TauCeti.IsConvexPolyhedron`, `Set.recessionCone`, `Convex.IsPolytope`, `Convex.IsFace`, and `Convex.IsFacet`:

- Half-space intersections, active-row facets, irredundant H-representations, interior/frontier and facet relative-interior characterizations, bijection with `Convex.IsFacet`, and existence of irredundant H-representations for full-dimensional polyhedra.
- Lineality subspace, dot-product orthogonal complement, Minkowski sum decomposition $K = (K \cap L^\perp) + L$, and pointedness of bounded sets and orthogonal slices.
- Full-dimensional simplex facet–vertex duality (`IsFullDimSimplex`), matrix full-column-rank product preservation, uniform bounded perturbation stability, and `Fin 2 → ℝ` witnesses.

**Main declarations**

- `Optimization.LatticeFree.halfspaceInter`, `Optimization.LatticeFree.halfspaceFacet`, `Optimization.LatticeFree.IsIrredundantHalfspaceRep`
- `Optimization.LatticeFree.interior_halfspaceInter_eq`, `Optimization.LatticeFree.mem_intrinsicInterior_halfspaceFacet_iff`, `Optimization.LatticeFree.frontier_halfspaceInter_eq_iUnion_halfspaceFacet`, `Optimization.LatticeFree.halfspaceFacet_isFacet`, `Optimization.LatticeFree.isFacet_halfspaceInter_iff`, `Optimization.LatticeFree.exists_isIrredundantHalfspaceRep_of_isConvexPolyhedron`
- `Optimization.LatticeFree.linealitySubmodule`, `Optimization.LatticeFree.dotOrthogonal`, `Optimization.LatticeFree.isCompl_linealitySubmodule_dotOrthogonal`, `Optimization.LatticeFree.eq_orthogonalSlice_add_linealitySubmodule`, `Optimization.LatticeFree.linealitySubmodule_halfspaceInter`, `Optimization.LatticeFree.linealitySubmodule_eq_bot_of_isBounded`, `Optimization.LatticeFree.linealitySubmodule_orthogonalSlice_eq_bot`
- `Optimization.LatticeFree.IsFullDimSimplex`, `Optimization.LatticeFree.isFullDimSimplex_iff_exists_irredundant_halfspaceInter`, `Optimization.LatticeFree.rank_mul_eq_right_of_full_col_rank`, `exists_affineIndependent_convexHull_of_isIrredundantHalfspaceRep_fin_succ`
- `Optimization.LatticeFree.exists_pos_perturbed_halfspaceInter_subset`

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Basu, Conforti, Cornuéjols & Zambelli 2010](https://doi.org/10.1287/moor.1100.0461), *Maximal Lattice-Free Convex Sets in Linear Subspaces*; [Borozan & Cornuéjols 2009](https://doi.org/10.1287/moor.1080.0370), *Minimal Valid Inequalities for Integer Constraints*


### Simplex CCGF Extremality and Isolation of Affine-Deficient Simplices

`PaperLib.Optimization.LatticeFree.SimplexExtremality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LatticeFree/SimplexExtremality.lean) · 7 public theorems · 1 definitions · 562 lines

Extremality criteria and perturbation isolation theorems for full-dimensional maximal affine-lattice-free simplices $K \subseteq \mathbb{R}^n$:

1. **Affine-hull extremality characterization for maximal lattice-free simplices** (`\label{thm:extreme-simplices}`): combining the bounded BCCZ cut-facet equivalence (`isExtremeCCGF_gauge_iff_isCutFacet_of_isBounded`) with simplex barycentric matrix-rank duality (`IsFullDimSimplex.isCutFacet_continuousFeasibleSet_iff_affineSpan_eq_top`), for every full-dimensional maximal `(affineLattice b)`-free simplex `K ⊆ (Fin n → ℝ)` with `0 ∈ interior K`, `gauge K` is an extreme continuous cut-generating function for `affineLattice b` if and only if `affineSpan ℝ (K ∩ affineLattice b) = ⊤` (`isExtremeCCGF_gauge_simplex_iff_affineSpan_eq_top`), equivalently `Module.finrank ℝ (affineSpan ℝ (K ∩ affineLattice b)).direction = n` (`isExtremeCCGF_gauge_simplex_iff_finrank_eq`). Note that this generalizes the paper's statement by omitting the superfluous unique-lattice-point-per-facet hypothesis.
2. **Lattice-vertex convex hull extremality**: every maximal `(affineLattice b)`-free convex hull `convexHull ℝ (Set.range v)` of finitely many points `v j ∈ affineLattice b` with `0 ∈ interior (convexHull ℝ (Set.range v))` has extreme gauge (`isExtremeCCGF_gauge_convexHull_of_forall_mem`).
3. **Open-ball isolation of affine-deficient maximal lattice-free simplices** (`\label{thm:negative}`): if `K` is a full-dimensional maximal `(affineLattice b)`-free simplex with `0 ∈ interior K`, a unique point of `affineLattice b` on each facet, and `affineSpan ℝ (frontier K ∩ affineLattice b) < ⊤`, then there exists `ε > 0` such that no minimal CCGF `ψ` within one-sided `ℓ₁`-sphere distance `l1SphereSup (gauge K - ψ) < ε` is extreme (`exists_pos_not_isExtremeCCGF_of_l1SphereSup_lt`), yielding a uniform positive lower bound `ε ≤ l1SphereSup (fun r ↦ |gauge K r - ψ r|)` and `ε ≤ l1SphereNorm (gauge K - ψ)` over all extreme CCGFs `ψ` (`exists_pos_not_isExtremeCCGF_of_simplex_affineSpan_lt_top`).
4. **Nontrivial witness on `Fin 2 → ℝ`**: the centered maximal `((1/2, 1/2) + ℤ²)`-free triangle with facets `-2 x₀ ≤ 1`, `-2 x₁ ≤ 1`, `x₀ + x₁ ≤ 1` has extreme gauge and full lattice affine span (`exists_maximalLatticeFree_simplex_extreme_fin_two`).

**Main declarations**

- `Optimization.LatticeFree.inter_eq_frontier_inter_of_isMaximalLatticeFreeConvex`
- `Optimization.LatticeFree.isExtremeCCGF_gauge_simplex_iff_affineSpan_eq_top`
- `Optimization.LatticeFree.isExtremeCCGF_gauge_simplex_iff_finrank_eq`
- `Optimization.LatticeFree.isExtremeCCGF_gauge_convexHull_of_forall_mem`
- `Optimization.LatticeFree.exists_pos_not_isExtremeCCGF_of_l1SphereSup_lt`
- `Optimization.LatticeFree.exists_pos_not_isExtremeCCGF_of_simplex_affineSpan_lt_top`
- `Optimization.LatticeFree.exists_maximalLatticeFree_simplex_extreme_fin_two`

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Basu, Conforti, Cornuéjols & Zambelli 2010](https://doi.org/10.1287/moor.1100.0461), *Maximal Lattice-Free Convex Sets in Linear Subspaces*; [Basu, Conforti, Cornuéjols & Zambelli 2010](https://doi.org/10.1137/090756375), *Minimal Inequalities for an Infinite Relaxation of Integer Programs*; [Cornuéjols & Margot 2008](https://doi.org/10.1007/s10107-008-0221-1), *On the facets of mixed integer programs with two integer variables and two constraints*; [Basu, Conforti & Di Summa 2015](https://doi.org/10.1007/s10107-015-0890-5), *A geometric approach to cut-generating functions*


### Simplex Facet Duality, Barycentric Coordinates, and Cut-Facet Rank Equivalence

`PaperLib.Optimization.LatticeFree.SimplexFacetDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LatticeFree/SimplexFacetDuality.lean) · 16 public theorems · 3 definitions · 528 lines

Paired vertex–half-space representations, barycentric coordinates, and matrix-rank cut-facet characterizations for full-dimensional simplices $K \subseteq \mathbb{R}^n$:

1. **Paired simplex representations**: every full-dimensional simplex `K ⊆ (Fin n → ℝ)` (`IsFullDimSimplex K`, `[NeZero n]`) admits a simultaneously paired affinely independent vertex family `v` and irredundant half-space representation `(a, c)` where each facet `halfspaceFacet a c i` is the convex hull of `{v j | j ≠ i}` (`IsFullDimSimplex.exists_barycentricRep`), and when `0 ∈ interior K`, normalized to unit right-hand side `c = 1` (`IsFullDimSimplex.exists_barycentricRep_one_of_zero_mem_interior`).
2. **Barycentric coordinate API**: every point `x : Fin n → ℝ` has unique barycentric coordinates `simplexCoords hv x : Fin (n + 1) → ℝ` with respect to an affinely independent family `v : Fin (n + 1) → Fin n → ℝ` (`exists_unique_simplexCoords`), nonnegative precisely on `convexHull ℝ (Set.range v)` (`simplexCoords_nonneg_of_mem`), vanishing on the opposite facet (`simplexCoords_eq_zero_of_mem_halfspaceFacet`), and strictly positive on all other vertices for points in a facet's intrinsic interior (`simplexCoords_pos_of_mem_intrinsicInterior_halfspaceFacet`).
3. **Augmented matrix rank identity and cut-facet equivalence** (`\label{lem:linear-algebra}`): applying `rank_mul_eq_right_of_full_col_rank` to the augmented vertex matrix gives that a full-dimensional simplex `K = convexHull ℝ (Set.range v)` admits `n + 1` feasible barycentric coordinate vectors in `continuousFeasibleSet S v` whose column matrix has full rank `n + 1` if and only if `affineSpan ℝ (K ∩ S) = ⊤` (`IsFullDimSimplex.exists_dotProduct_eq_one_matrix_rank_iff`), which immediately characterizes when `∑ i, s i ≥ 1` defines a cut facet of `continuousFeasibleSet S v` (`IsFullDimSimplex.isCutFacet_continuousFeasibleSet_iff_affineSpan_eq_top`).

**Main declarations**

- `Optimization.LatticeFree.IsFullDimSimplex.affineIndependent_of_eq_convexHull_range`, `Optimization.LatticeFree.IsFullDimSimplex.exists_barycentricRep`, `Optimization.LatticeFree.IsFullDimSimplex.exists_barycentricRep_one_of_zero_mem_interior`
- `Optimization.LatticeFree.simplexCoords`, `Optimization.LatticeFree.simplexCoords_def`, `Optimization.LatticeFree.exists_unique_simplexCoords`, `Optimization.LatticeFree.simplexCoords_nonneg_iff_mem`, `Optimization.LatticeFree.simplexCoords_nonneg_of_mem`, `Optimization.LatticeFree.simplexCoords_eq_zero_of_mem_halfspaceFacet`, `Optimization.LatticeFree.simplexCoords_pos_of_mem_intrinsicInterior_halfspaceFacet`
- `Optimization.LatticeFree.IsFullDimSimplex.exists_dotProduct_eq_one_matrix_rank_iff`, `Optimization.LatticeFree.IsFullDimSimplex.isCutFacet_continuousFeasibleSet_iff_affineSpan_eq_top`

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Basu, Conforti, Cornuéjols & Zambelli 2010](https://doi.org/10.1287/moor.1100.0461), *Maximal Lattice-Free Convex Sets in Linear Subspaces*; [Basu, Conforti, Cornuéjols & Zambelli 2010](https://doi.org/10.1137/090756375), *Minimal Inequalities for an Infinite Relaxation of Integer Programs*; [Cornuéjols & Margot 2008](https://doi.org/10.1007/s10107-008-0221-1), *On the facets of mixed integer programs with two integer variables and two constraints*


