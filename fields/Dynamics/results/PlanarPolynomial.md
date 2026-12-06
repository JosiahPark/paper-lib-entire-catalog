# Planar Polynomial

Area `PaperLib.Dynamics.PlanarPolynomial` of DeepMind's PaperLib: 9 modules, 304 public theorems, 105 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `EquilibriumClassification` | 24 | Planar Equilibrium Classification, Lyapunov Stability, and Matrix Normal-Form Primitives |
| `GlobalEquivalence` | 95 | Global Topological Equivalence, Parallel Pullbacks, and Fibration Bifurcation Sets |
| `HyperbolicSectorBifurcation` | 6 | Bifurcation Values from Non-Degenerate Hyperbolic Sectors at Infinity |
| `LinearClassification` | 25 | Planar Linear and Hyperbolic Equilibrium Classification |
| `ParallelPullback` | 6 | Parallel Vector Field Pullbacks and Global Diffeomorphisms |
| `PoincareCompactification` | 100 | Planar Polynomial Vector Fields, Pullbacks, Poincaré Compactification, and Root Bounds |
| `PoincareSphere` | 37 | Poincaré Sphere, Compactified Vector Fields, and Hyperbolic Sectors at Infinity |
| `SaddleInvariantManifolds` | 3 | Local Stable and Unstable Invariant Manifolds of Planar Hyperbolic Saddles |
| `TraceDetClassification` | 8 | Trace--Determinant Classification of Planar Hyperbolic Equilibria and Linear Centers |

### Planar Equilibrium Classification, Lyapunov Stability, and Matrix Normal-Form Primitives

`PaperLib.Dynamics.PlanarPolynomial.EquilibriumClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PlanarPolynomial/EquilibriumClassification.lean) · 24 public theorems · 20 definitions · 1,207 lines

Qualitative phase-portrait predicates for planar equilibria, strict Lyapunov asymptotic stability and repelling criteria, $2 \times 2$ Jacobian matrix equilibrium predicates, and diagonal/ODE normal-form building blocks for planar singular-point classification.

**Main declarations**

- `PaperLib.Dynamics.IsSaddlePortraitAt`, `PaperLib.Dynamics.IsAttractingNodePortraitAt`, `PaperLib.Dynamics.IsRepellingNodePortraitAt`, `PaperLib.Dynamics.IsAttractingFocusPortraitAt`, `PaperLib.Dynamics.IsRepellingFocusPortraitAt`, `PaperLib.Dynamics.IsCuspAt`, `PaperLib.Dynamics.IsSaddleNodeAt`, `PaperLib.Dynamics.HasOneHyperbolicOneEllipticSectorAt`, `PaperLib.Dynamics.IsLocallyAsymptoticallyStableAt`, `PaperLib.Dynamics.IsLocallyRepellingAt`: qualitative phase-portrait and stability predicates.
- `PaperLib.Dynamics.isLocallyAsymptoticallyStableAt_of_lyapunov`, `PaperLib.Dynamics.isLocallyRepellingAt_of_lyapunov`: strict Lyapunov function criteria for local asymptotic stability and repelling equilibria.
- `PaperLib.Dynamics.planarDerivMatrix`, `PaperLib.Dynamics.IsHyperbolicSaddleAt`, `PaperLib.Dynamics.IsAttractingNodeAt`, `PaperLib.Dynamics.IsRepellingNodeAt`, `PaperLib.Dynamics.IsAttractingFocusAt`, `PaperLib.Dynamics.IsRepellingFocusAt`, `PaperLib.Dynamics.IsLinearCenterAt`: $2 \times 2$ Jacobian matrix and analytic equilibrium predicates.
- `PaperLib.Dynamics.matToPlanarCLM`, `PaperLib.Dynamics.fderiv_eq_matToPlanarCLM`, `PaperLib.Dynamics.charpoly_roots_re_ne_zero_of_det_trace`, `PaperLib.Dynamics.linearEquivOfDetNeZero`, `PaperLib.Dynamics.linearConj_symm_of_matrix_eq`, `PaperLib.Dynamics.exists_diag_matrix_conj`, `PaperLib.Dynamics.linear_ode_const_or_ne_zero`, `PaperLib.Dynamics.diag_saddle_equiv_stdSaddle`, `PaperLib.Dynamics.diag_attractingNode_equiv_stdAttractingNode`: $2 \times 2$ normal-form and topological-conjugacy primitives.

**Sources**: [Dumortier, Llibre & Artés 2006](https://doi.org/10.1007/978-3-540-32902-2), *Qualitative Theory of Planar Differential Systems*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*


### Global Topological Equivalence, Parallel Pullbacks, and Fibration Bifurcation Sets

`PaperLib.Dynamics.PlanarPolynomial.GlobalEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PlanarPolynomial/GlobalEquivalence.lean) · 95 public theorems · 28 definitions · 1,459 lines

Domain-agnostic topological dynamics infrastructure for planar vector fields `X : ℝ × ℝ → ℝ × ℝ`, pullbacks under planar local diffeomorphisms, first integrals, inseparable orbits, and general fibration local triviality / bifurcation sets:

1. **Planar integral curves, maximal orbits, and topological equivalence**: `Dynamics.IsPlanarIntegralCurveOn`, `Dynamics.IsPlanarMaximalIntegralCurve`, `Dynamics.IsPlanarOrbit`, `Dynamics.IsPlanarTopologicallyEquivalent`, `Dynamics.IsPlanarAnnular`, `Dynamics.IsPlanarRadial`, `Dynamics.IsPlanarStrip`, `Dynamics.IsPlanarParallel`, `Dynamics.IsPlanarAnnularSurrounding`, and `Dynamics.IsPlanarRadialSurrounding`.
2. **Pullbacks and global diffeomorphisms**: `Dynamics.planarPullbackVF`, `Dynamics.IsPlanarGlobalDiffeomorphism`, local conjugation, global conjugation `(b) → (a)`, polynomial Jacobian invertibility and `pullbackField` bridges, and global diffeomorphism obstructions.
3. **Locally trivial fibrations, bifurcation sets, and component counts**: `Topology.IsFiberLocallyTrivialAt`, `Topology.fibrationBifurcationSet`, `Topology.IsCompactComponent`, `Topology.connectedComponentsEquiv`, `Topology.componentCount`, `Topology.unboundedComponentCount`, `Topology.compactComponentCount`, local constancy, and bifurcation criteria.
4. **Inseparable orbits, first integrals, and Hamiltonian monotonicity**: `Dynamics.PlanarInseparableOrbits`, `Dynamics.IsPlanarFirstIntegral`, `Dynamics.planarInseparableOrbits_subset_same_fiber`, `Dynamics.planarGradVec`, `Dynamics.planarHamVec`, and transverse monotonicity along curves.

**Main declarations**

- `Dynamics.IsPlanarIntegralCurveOn`, `Dynamics.IsPlanarMaximalIntegralCurve`, `Dynamics.IsPlanarOrbit`, `Dynamics.IsPlanarTopologicallyEquivalent`, `Dynamics.IsPlanarAnnular`, `Dynamics.IsPlanarRadial`, `Dynamics.IsPlanarStrip`, `Dynamics.IsPlanarParallel`, `Dynamics.IsPlanarAnnularSurrounding`, `Dynamics.IsPlanarRadialSurrounding`.
- `Dynamics.planarPullbackVF`, `Dynamics.IsPlanarGlobalDiffeomorphism`, `Dynamics.exists_localConjugation_planarPullbackVF`, `Dynamics.IsPlanarGlobalDiffeomorphism.isPlanarTopologicallyEquivalent_planarPullbackVF`, `Dynamics.isInvertible_fderiv_eval_iff_planarJacobian_ne_zero`, `Dynamics.planarPullbackVF_poly_eq_pullbackField`.
- `Topology.IsFiberLocallyTrivialAt`, `Topology.fibrationBifurcationSet`, `Topology.IsCompactComponent`, `Topology.connectedComponentsEquiv`, `Topology.componentCount`, `Topology.unboundedComponentCount`, `Topology.compactComponentCount`.
- `Dynamics.PlanarInseparableOrbits`, `Dynamics.IsPlanarFirstIntegral`, `Dynamics.planarInseparableOrbits_subset_same_fiber`, `Dynamics.planarGradVec`, `Dynamics.planarHamVec`, `Dynamics.strictMonoOn_comp_of_transverse_pos`.

**Sources**: [Dumortier, Llibre & Artés 2006](https://doi.org/10.1007/978-3-540-32902-2), *Qualitative Theory of Planar Differential Systems*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Cobo, Gutierrez & Llibre 2002](https://doi.org/10.4153/cjm-2002-045-0), *On the Injectivity of C1 Maps of the Real Plane*


### Bifurcation Values from Non-Degenerate Hyperbolic Sectors at Infinity

`PaperLib.Dynamics.PlanarPolynomial.HyperbolicSectorBifurcation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PlanarPolynomial/HyperbolicSectorBifurcation.lean) · 6 public theorems · 4 definitions · 1,488 lines

Proves that if `H : MvPolynomial (Fin 2) ℝ` is a planar polynomial and `h` is a non-degenerate hyperbolic sector of an infinite equilibrium `q ∈ poincareEquator` of `hamiltonianSphereVF H`, then the two boundary separatrices project into a single fiber `H ⁻¹' {c}` and `c ∈ Topology.fibrationBifurcationSet (fun p ↦ MvPolynomial.eval ![p.1, p.2] H)`.

**Main declarations**

- `Topology.isFiberLocallyTrivialAt_comp_homeomorph`
- `Dynamics.exists_isSphereIntegralCurve_poincareNorthLift_of_ode_on`
- `Dynamics.hamiltonian_nondegenerate_hyperbolic_sector_mem_bifurcationSet`
- `Dynamics.PoincareHyperbolicSector.mem_fibrationBifurcationSet`
- `Dynamics.hamiltonian_nondegenerate_hyperbolic_sector_witness`
- `Dynamics.hamiltonian_degenerate_hyperbolic_sector_no_bifurcation_witness`

**Sources**: [Dumortier, Llibre & Artés 2006](https://doi.org/10.1007/978-3-540-32902-2), *Qualitative Theory of Planar Differential Systems*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Cobo, Gutierrez & Llibre 2002](https://doi.org/10.4153/cjm-2002-045-0), *On the Injectivity of C1 Maps of the Real Plane*


### Planar Linear and Hyperbolic Equilibrium Classification

`PaperLib.Dynamics.PlanarPolynomial.LinearClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PlanarPolynomial/LinearClassification.lean) · 25 public theorems · 10 definitions · 598 lines

Canonical planar normal-form vector fields, local topological equivalence of planar differential equations, qualitative phase-portrait and dynamical stability predicates (saddles, nodes, foci, linear centers, cusps, saddle-nodes, and hyperbolic-elliptic sectors), unconditional pairwise topological non-equivalence separations, the planar hyperbolic singular point classification, and $C^n$ local stable and unstable manifold graph extraction via Lyapunov--Perron theory.

**Main declarations**

- `Dynamics.stdSaddleField`, `Dynamics.stdAttractingNodeField`, `Dynamics.stdRepellingNodeField`, `Dynamics.stdAttractingFocusField`, `Dynamics.stdRepellingFocusField`, `Dynamics.stdCenterField`, `Dynamics.stdCuspField`, `Dynamics.stdSaddleNodeField`, `Dynamics.stdHyperbolicEllipticField`: canonical planar normal-form vector fields on $\mathbb{R} \times \mathbb{R}$.
- `Dynamics.LocallyTopologicallyEquivalentAt`, `Dynamics.locallyTopologicallyEquivalentAt_refl`, `Dynamics.LocallyTopologicallyEquivalentAt.symm`, `Dynamics.LocallyTopologicallyEquivalentAt.trans`, `Dynamics.locallyTopologicallyEquivalentAt_of_linearConj`, `Dynamics.locallyTopologicallyEquivalentAt_of_diffConj`, `Dynamics.locallyTopologicallyEquivalentAt_fderiv_of_contDiffAt`: local topological equivalence of planar vector fields, linear and smooth conjugacy transfer, and local continuous-time Hartman--Grobman linearization.

**Sources**: [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Dumortier, Llibre & Artés 2006](https://doi.org/10.1007/978-3-540-32902-2), *Qualitative Theory of Planar Differential Systems*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*


### Parallel Vector Field Pullbacks and Global Diffeomorphisms

`PaperLib.Dynamics.PlanarPolynomial.ParallelPullback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PlanarPolynomial/ParallelPullback.lean) · 6 public theorems · 2 definitions · 457 lines

Establishes the Braun–Llibre global diffeomorphism theorem for planar polynomial local diffeomorphisms pulling back parallel (`annular`, `radial`, or `strip`) vector fields under standard Lean axioms, together with its full two-sided characterization and base-case / hypothesis-sharpness theorems:

1. **Braun–Llibre global diffeomorphism theorem**: `Dynamics.braun_llibre_parallel_pullback_global_diffeomorphism` (Braun & Llibre, *Pacific J. Math.* **333** (2024), 1–15, Theorem 5 and Remark 6): if a polynomial local diffeomorphism `F = (P, Q) : ℝ² → ℝ²` pulls back a `C¹` parallel (`annular` or `radial` surrounding a singular point, or `strip`) vector field `X` to a vector field topologically equivalent to `X` on `ℝ²`, then `F` is a global diffeomorphism of `ℝ²`. Proved unconditionally under standard Lean axioms by combining parallel pullback global injectivity (`PaperLib.Dynamics.injective_of_isPlanarTopologicallyEquivalent_planarPullbackVF_parallel`) with the planar Białynicki-Birula–Rosenlicht surjectivity theorem (`PaperLib.RealAlgebraic.surjective_of_injective_planarPolyMap_of_jacobian_ne_zero`).
2. **Two-sided characterization**: `Dynamics.isPlanarTopologicallyEquivalent_planarPullbackVF_iff_isGlobalDiffeomorphism`.
3. **Unconditional base cases and sharpness witnesses**:
- `Dynamics.isPlanarTopologicallyEquivalent_planarPullbackVF_of_isPlanarGlobalDiffeomorphism` (`(b) → (a)` direction);
- `Dynamics.isPlanarTopologicallyEquivalent_planarPullbackVF_affine` (two-sided `(a) ↔ (b)` for arbitrary affine planar maps);
- `Dynamics.not_isPlanarGlobalDiffeomorphism_arctan_witness` (sharpness of polynomiality via `F(x, y) = (arctan x, y)` and `stripField`);
- `Dynamics.not_isPlanarGlobalDiffeomorphism_cubed_witness` (sharpness of nowhere-vanishing Jacobian via `F(x, y) = (x(x² + y²), y(x² + y²))` and `annularField`).

**Main results**

- `Dynamics.braun_llibre_parallel_pullback_global_diffeomorphism`, `Dynamics.isPlanarTopologicallyEquivalent_planarPullbackVF_iff_isGlobalDiffeomorphism`, `Dynamics.isPlanarTopologicallyEquivalent_planarPullbackVF_of_isPlanarGlobalDiffeomorphism`, `Dynamics.isPlanarTopologicallyEquivalent_planarPullbackVF_affine`, `Dynamics.not_isPlanarGlobalDiffeomorphism_arctan_witness`, `Dynamics.not_isPlanarGlobalDiffeomorphism_cubed_witness`.

**Sources**: [Dumortier, Llibre & Artés 2006](https://doi.org/10.1007/978-3-540-32902-2), *Qualitative Theory of Planar Differential Systems*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Cobo, Gutierrez & Llibre 2002](https://doi.org/10.4153/cjm-2002-045-0), *On the Injectivity of C1 Maps of the Real Plane*


### Planar Polynomial Vector Fields, Pullbacks, Poincaré Compactification, and Root Bounds

`PaperLib.Dynamics.PlanarPolynomial.PoincareCompactification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PlanarPolynomial/PoincareCompactification.lean) · 100 public theorems · 21 definitions · 1,019 lines

Reusable algebraic and analytic infrastructure for planar polynomial vector fields modeled directly on `MvPolynomial (Fin 2) R` (`X 0` for $x$, `X 1` for $y$) and maps `R × R → R × R`.

**Main declarations**

- `MvPolynomial.planarJacobian`, `MvPolynomial.planarJacobian_eq_det_jacobiMatrixAt`, `MvPolynomial.hamiltonianField`, `MvPolynomial.hamiltonianField_orthogonal`, `Dynamics.annularField`, `Dynamics.radialField`, `Dynamics.stripField`, `MvPolynomial.scaledPullback`, `MvPolynomial.smul_scaledPullback_annular`, `MvPolynomial.scaledPullback_annular`, `MvPolynomial.scaledPullback_strip`, `MvPolynomial.scaledPullback_radial`, `Dynamics.pullbackField`, `Dynamics.jacobiMatrix_mulVec_pullbackField`, `Dynamics.pullbackField_eq_zero_iff`, `Dynamics.eval_planarJacobian_smul_pullbackField`: planar Jacobians, Hamiltonian and canonical parallel vector fields, and adjugate-scaled / pointwise pullbacks.
- `MvPolynomial.negCoordSubst`, `MvPolynomial.IsOddBivariate`, `MvPolynomial.IsEvenBivariate`, `MvPolynomial.hamiltonianField_negCoordSubst_of_even`, `MvPolynomial.hamiltonianField_negCoordSubst_of_odd`, `MvPolynomial.scaledPullback_radial_negCoordSubst_of_odd`: central-inversion symmetry transfer.
- `MvPolynomial.homogU1`, `MvPolynomial.homogU2`, `MvPolynomial.poincareChartU1`, `MvPolynomial.poincareChartU2`, `MvPolynomial.eval_homogU1_of_totalDegree_le`, `MvPolynomial.eval_homogU2_of_totalDegree_le`, `MvPolynomial.eval_poincareChartU1_snd_at_inf`, `MvPolynomial.eval_poincareChartU2_snd_at_inf`, `MvPolynomial.eval_poincareChartU1_fst_at_inf`, `MvPolynomial.eval_poincareChartU2_fst_at_inf`, `MvPolynomial.euler_bivariate_homogeneousComponent`, `MvPolynomial.eval_poincareChartU1_hamiltonian_at_inf`, `MvPolynomial.eval_poincareChartU2_hamiltonian_at_inf`, `MvPolynomial.eval_poincareChartU1_radialPullback_at_inf`, `MvPolynomial.eval_poincareChartU2_radialPullback_at_inf`: Poincaré compactification charts $U_1$ and $U_2$, Euler's bivariate identity, and infinite singular points.
- `MvPolynomial.charPoly`, `MvPolynomial.wBlowupSubst`, `MvPolynomial.zBlowupSubst`, `MvPolynomial.translateSubst`, `MvPolynomial.translateField`, `Polynomial.IsRoot.norm_lt_one_add_sum_norm_div_leadingCoeff`, `Polynomial.aeval_eq_zero_norm_lt_one_add_sum`: characteristic polynomial, directional blow-ups, translations, and Cauchy's $L^1$ root bound.

**Sources**: [Dumortier, Llibre & Artés 2006](https://doi.org/10.1007/978-3-540-32902-2), *Qualitative Theory of Planar Differential Systems*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Li 2003](https://doi.org/10.1142/s0218127403006352), *Hilbert's 16th problem and bifurcations of planar polynomial vector fields*


### Poincaré Sphere, Compactified Vector Fields, and Hyperbolic Sectors at Infinity

`PaperLib.Dynamics.PlanarPolynomial.PoincareSphere` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PlanarPolynomial/PoincareSphere.lean) · 37 public theorems · 18 definitions · 1,420 lines

Flags: 3 formalization caveats

Develops the global Poincaré compactification on the unit sphere `poincareSphere ⊆ EuclideanSpace ℝ (Fin 3)`, hemisphere projections and lifts, integral curves and equator invariance, hyperbolic sectors at infinite equilibria, and the common-fiber part of the Hamiltonian separatrix theorem (Braun–Filho–Machado–Sabatini, Proposition 3.6) under standard Lean axioms:

1. **Poincaré sphere, hemispheres, and compactified vector fields**: `Dynamics.poincareSphere`, `Dynamics.poincareNorth`, `Dynamics.poincareSouth`, `Dynamics.poincareEquator`, `Dynamics.poincareNorthProj`, `Dynamics.poincareSouthProj`, `Dynamics.poincareProjInv`, `Dynamics.poincareNorthLift`, `Dynamics.poincareSouthLift`, `Dynamics.homogS2`, `Dynamics.poincareSphereVF`, `Dynamics.hamiltonianSphereDeg`, and `Dynamics.hamiltonianSphereVF`.
2. **Integral curves on the Poincaré sphere and Hamiltonian invariance**: `Dynamics.IsSphereIntegralCurve`, `Dynamics.isSphereIntegralCurve_poincareEquator_or_disjoint`, `Dynamics.eval_poincareSphereVF_hamiltonian_at_equator`, `Dynamics.eval_const_along_hamiltonianSphere_integralCurve`, and `Dynamics.exists_isSphereIntegralCurve_poincareNorthLift_of_ode`.
3. **Hyperbolic sectors at infinity and common-fiber theorem**: `Dynamics.canonicalHyperbolicDomain`, `Dynamics.PoincareHyperbolicSector`, `Dynamics.PoincareHyperbolicSector.IsDegenerate`, `Dynamics.hamiltonian_sector_edges_not_equator`, `Dynamics.hamiltonian_sector_constant_hemisphere_sign`, `Dynamics.hamiltonian_nondegenerate_hyperbolic_sector_same_fiber`, and `Dynamics.PoincareHyperbolicSector.same_fiber`.

**Main declarations**

- `Dynamics.poincareSphere`, `Dynamics.poincareEquator`, `Dynamics.poincareNorth`, `Dynamics.poincareSouth`, `Dynamics.poincareNorthProj`, `Dynamics.poincareSouthProj`, `Dynamics.poincareProjInv`, `Dynamics.poincareNorthLift`, `Dynamics.poincareSouthLift`, `Dynamics.homogS2`, `Dynamics.poincareSphereVF`, `Dynamics.hamiltonianSphereDeg`, `Dynamics.hamiltonianSphereVF`.
- `Dynamics.IsSphereIntegralCurve`, `Dynamics.isSphereIntegralCurve_poincareEquator_or_disjoint`, `Dynamics.eval_poincareSphereVF_hamiltonian_at_equator`, `Dynamics.eval_const_along_hamiltonianSphere_integralCurve`, `Dynamics.exists_isSphereIntegralCurve_poincareNorthLift_of_ode`.
- `Dynamics.canonicalHyperbolicDomain`, `Dynamics.PoincareHyperbolicSector`, `Dynamics.PoincareHyperbolicSector.IsDegenerate`, `Dynamics.hamiltonian_sector_edges_not_equator`, `Dynamics.hamiltonian_sector_constant_hemisphere_sign`, `Dynamics.hamiltonian_nondegenerate_hyperbolic_sector_same_fiber`, `Dynamics.PoincareHyperbolicSector.same_fiber`.

**Sources**: [Dumortier, Llibre & Artés 2006](https://doi.org/10.1007/978-3-540-32902-2), *Qualitative Theory of Planar Differential Systems*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*


### Local Stable and Unstable Invariant Manifolds of Planar Hyperbolic Saddles

`PaperLib.Dynamics.PlanarPolynomial.SaddleInvariantManifolds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PlanarPolynomial/SaddleInvariantManifolds.lean) · 3 public theorems · 0 definitions · 322 lines

This module establishes the existence and $C^n$ regularity of the one-dimensional local stable and unstable invariant manifolds of a hyperbolic saddle equilibrium $x_0 \in \mathbb{R}^2$ of a $C^n$ ($n \ge 1$) planar vector field $V : \mathbb{R}^2 \to \mathbb{R}^2$.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_planar_saddle_invariant_graphs`, `exists_planar_saddle_stable_graph`, `exists_planar_saddle_unstable_graph`

**Sources**: [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Dumortier, Llibre & Artés 2006](https://doi.org/10.1007/978-3-540-32902-2), *Qualitative Theory of Planar Differential Systems*


### Trace--Determinant Classification of Planar Hyperbolic Equilibria and Linear Centers

`PaperLib.Dynamics.PlanarPolynomial.TraceDetClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PlanarPolynomial/TraceDetClassification.lean) · 8 public theorems · 2 definitions · 792 lines

Completes the topological classification of planar hyperbolic equilibria (saddles, attracting and repelling nodes including degenerate Jordan nodes, attracting and repelling foci) and linear centers directly from the determinant and trace of the $2 \times 2$ Jacobian matrix.

**Main declarations**

- `Dynamics.isSaddlePortraitAt_of_isHyperbolicSaddleAt`: hyperbolic saddles have topological saddle phase portraits.
- `Dynamics.isAttractingNodePortraitAt_of_isAttractingNodeAt`, `Dynamics.isRepellingNodePortraitAt_of_isRepellingNodeAt`: attracting and repelling nodes (both distinct-eigenvalue and Jordan blocks) have topological node portraits.
- `Dynamics.isAttractingFocusPortraitAt_of_isAttractingFocusAt`, `Dynamics.isRepellingFocusPortraitAt_of_isRepellingFocusAt`: attracting and repelling foci have topological focus portraits via radial scaling.
- `Dynamics.linearCenter_fderiv_equiv_stdCenter`: the linearization at a linear center is topologically equivalent to `Dynamics.stdCenterField`.
- `Dynamics.hyperbolic_singular_point_classification`, `Dynamics.hyperbolic_singular_point_classification_of_trace_det`: bundled trace--determinant classification theorems.

**Sources**: [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Dumortier, Llibre & Artés 2006](https://doi.org/10.1007/978-3-540-32902-2), *Qualitative Theory of Planar Differential Systems*; [Hubbard & West 1991](https://doi.org/10.1007/978-1-4612-0937-9), *Differential Equations: A Dynamical Systems Approach*


