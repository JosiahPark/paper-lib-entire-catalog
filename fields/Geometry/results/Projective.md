# Projective

Area `PaperLib.Geometry.Projective` of DeepMind's PaperLib: 28 modules, 595 public theorems, 278 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ConnectionLiftAnomaly` | 20 | Multidimensional Affine-Connection Miura Lift Anomaly and Covariant Gelfand–Fuchs Cocycle |
| `FubiniStudyMetric` | 48 | Geodesic Fubini–Study Metrics on Real, Complex, and Quaternionic Projective Spaces |
| `HillCurve` | 22 | Projective Curves on $\mathbb{RP}^1$, Hill Operators, and Connection Miura Maps |
| `OctonionicProjectiveMeasure` | 21 | Invariant Probability Measure and Zonal Integral on `𝕆ℙ²` |
| `OctonionicProjectiveMetric` | 42 | Metric, Two-Point Homogeneity, and Topology on `𝕆ℙ²` |
| `OctonionicProjectivePlane` | 98 | The Octonionic Projective Plane (`𝕆ℙ²`) |
| `OrbitHilbertMumfordInterop/OrbitMumfordBridge` | 42 | Orbit Schemes, Orbit Closures, and the Hilbert–Mumford Numerical Criterion |
| `ProjectiveCorrelations` | 19 | Projective Correlations, Duality, and Affine Cross-Ratios |
| `ProjectiveDynamics` | 25 | Projective Transformations and Convergence Dynamics |
| `ProjectiveEmbedding` | 39 | Rank-One Projector Embeddings, Geodesics, and Orthogonal Actions on Projective Spaces |
| `ProjectiveEqualPartition` | 4 | Diameter-Bounded Equal-Measure Partitions on Compact Projective Spaces |
| `ProjectiveHarmonicSpaces` | 22 | Compact Projective Harmonic Space Instances and Spectral Multiplicities |
| `ProjectiveMetricMeasure` | 23 | Measures, Two-Point Homogeneity, and Zonal Integration on Projective Spaces |
| `TopologicalLineArrangements/ApexTriangles` | 31 | Ordinary-Apex Triangles, Crosscut Rotations, and Semicircle Bounds |
| `TopologicalLineArrangements/BadLeftSweep` | 1 | Left Half-Plane Sweep Extraction and Exclusion of Adjacent Bad Lines |
| `TopologicalLineArrangements/BadLinePair` | 32 | Crosscut and Wiring-Diagram Setup for Adjacent Bad Lines |
| `TopologicalLineArrangements/BadLineStructure` | 5 | BAD-Line Neighborhood Structure for Csima–Sawyer Discharging |
| `TopologicalLineArrangements/BadRightSweep` | 12 | Right Half-Plane Sweep Extraction for a Bad-Line Pair |
| `TopologicalLineArrangements/CrosscutReduction` | 18 | Stereographic Reduction of Topological Line Arrangements to Antipodal Crosscut Systems |
| `TopologicalLineArrangements/CrosscutSweep` | 3 | Sweeping Antipodal Crosscut Systems to Projective Wiring Diagrams |
| `TopologicalLineArrangements/CsimaSawyerDischarging` | 3 | Csima–Sawyer Discharging Argument and Full Proof |
| `TopologicalLineArrangements/HalfPlaneSweep` | 11 | Combinatorial Half-Plane Sweeps and Exclusion of Adjacent Bad Lines |
| `TopologicalLineArrangements/InteriorApexTriangles` | 3 | Bottom-Boundary and Interior Jordan Apex Triangles |
| `TopologicalLineArrangements/ProjectiveCellSurgery` | 17 | Combinatorial Surface Surgery for Projective Cellulations |
| `TopologicalLineArrangements/PseudolineLift` | 12 | Antipodal Jordan-Curve Lifts of Pseudolines on the 2-Sphere |
| `TopologicalLineArrangements/SemicircleBounds` | 14 | Sweep-Endpoint Ordering and Semicircle Apex-Triangle Bounds |
| `TopologicalLineArrangements/SmallCases` | 6 | Small-Cardinality and Near-Pencil Cases of the Csima–Sawyer Theorem |
| `TopologicalLineArrangements/WiringCellulation` | 2 | Projective Cellulations of Wiring Diagrams |

### Multidimensional Affine-Connection Miura Lift Anomaly and Covariant Gelfand–Fuchs Cocycle

`PaperLib.Geometry.Projective.ConnectionLiftAnomaly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Projective/ConnectionLiftAnomaly.lean) · 20 public theorems · 13 definitions · 1,468 lines

Extends the one-dimensional affine-connection Miura correspondence of `PaperLib.Geometry.Projective.HillCurve` to higher dimensions and to circle Lie algebra cohomology:

1. **Yano's affine-connection Lie-derivative identity**: for any smooth torsion-free coordinate connection `Γ` on `ℝ^n` and smooth vector field `ξ`, the coordinate Lie derivative `connectionLieDeriv ξ Γ` equals the difference between the second covariant derivative `covariantHessianVec Γ ξ` and the Riemann curvature contraction `ξ^ρ R^μ_{νλρ}` (`connectionLieDeriv_eq_covariantHessianVec_sub_riemann`).
2. **Multidimensional quadratic connection lift anomaly and $n \ge 2$ obstruction theorem**: computes the exact second-order coordinate anomaly `rankTwoConnectionAnomaly` of the general six-parameter rank-two quadratic connection functional `rankTwoConnectionLift a b c d e f Γ` relative to the centrally extended rank-two Lie derivative of central charge `q = a + b + c` (`rankTwoConnectionLiftVar_eq_extendedLieDeriv_add_anomaly`), proves that in dimension `1` the anomaly vanishes universally if and only if `a + b + c + 2 (d + e + f) = 0`, and proves the complete multidimensional obstruction theorem (`rankTwoConnectionAnomaly_eq_zero_iff_of_two_le`): for `n ≥ 2`, universal vanishing holds if and only if `d = a ∧ e = -a ∧ f = 0 ∧ b + c = -a`, which forces `a + b + c = 0` and `d + e + f = 0`.
3. **Courant's covariant Gelfand–Fuchs cocycle**: proves that for any smooth circle connection `Γ ∈ SmoothCircleVect`, the skew-symmetrized third-order covariant operator `(∂ - Γ) ∂ (∂ + Γ)` defines a 2-cocycle `covariantGelfandFuchsCocycle Γ` cohomologous to `LieAlgebra.Virasoro.gelfandFuchsCocycle` via `ProjectiveGeometry.connectionMiura Γ`, coinciding with the centrally extended Virasoro Kirillov form at `(connectionMiura Γ, 1)`.

**Main declarations**

- `ProjectiveGeometry.coordPartial`, `ProjectiveGeometry.riemannCoord`, `ProjectiveGeometry.ricciCoord`, `ProjectiveGeometry.covariantDerivVec`, `ProjectiveGeometry.covariantHessianVec`, `ProjectiveGeometry.connectionLieDeriv`, `ProjectiveGeometry.connectionLieDeriv_eq_covariantHessianVec_sub_riemann`.
- `ProjectiveGeometry.rankTwoConnectionLift`, `ProjectiveGeometry.rankTwoConnectionLiftVar`, `ProjectiveGeometry.rankTwoExtendedLieDeriv`, `ProjectiveGeometry.rankTwoConnectionAnomaly`, `ProjectiveGeometry.rankTwoConnectionLiftVar_eq_extendedLieDeriv_add_anomaly`, `ProjectiveGeometry.rankTwoConnectionAnomaly_dim_one_eq_zero_iff`, `ProjectiveGeometry.rankTwoConnectionAnomaly_eq_zero_iff_of_two_le`.
- `ProjectiveGeometry.covariantCircleOp`, `ProjectiveGeometry.covariantGelfandFuchsCocycle`, `ProjectiveGeometry.connectionMiuraVect`, `ProjectiveGeometry.covariantGelfandFuchsCocycle_eq_add_miura_pairing`, `ProjectiveGeometry.covariantGelfandFuchsCocycle_eq_kirillov`, `ProjectiveGeometry.covariantGelfandFuchsCocycle_jacobi`.

**Sources**: [Ovsienko & Tabachnikov 2004](https://doi.org/10.1017/cbo9780511543142), *Projective Differential Geometry Old and New: From the Schwarzian Derivative to the Cohomology of Diffeomorphism Groups*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Geodesic Fubini–Study Metrics on Real, Complex, and Quaternionic Projective Spaces

`PaperLib.Geometry.Projective.FubiniStudyMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Projective/FubiniStudyMetric.lean) · 48 public theorems · 8 definitions · 822 lines

This module defines the geodesic Fubini–Study distances `realDist` on `TauCeti.RealProjectiveSpace n` (`ℝℙ^n`) and `quaternionicDist` on `TauCeti.QuaternionicProjectiveSpace n` (`ℍℙ^n`), reuses the canonical `TauCeti.ComplexProjectiveSpace.fubiniStudyDist` on `TauCeti.ComplexProjectiveSpace n` (`ℂℙ^n`), proves their metric axioms (nonnegativity, diameter bound `≤ π / 2`, symmetry, definiteness, triangle inequality, and joint continuity), and packages compatible `MetricSpace` structures `realProjectiveMetricSpace`, `complexProjectiveMetricSpace`, and `quaternionicProjectiveMetricSpace` via `MetricSpace.replaceTopology` so that their underlying topologies match `TauCeti`'s quotient topologies definitionally.

**Main declarations**

- `ProjectiveSpaceMetric.realOverlap`, `ProjectiveSpaceMetric.realDist`, `ProjectiveSpaceMetric.realDist_triangle`, `ProjectiveSpaceMetric.realDist_sin_bounds`, `ProjectiveSpaceMetric.realProjectiveMetricSpace`: real projective overlap, Fubini–Study metric on `ℝℙ^n`, Jordan bounds, and topology-compatible `MetricSpace` structure.
- `ProjectiveSpaceMetric.complexProjectiveMetricSpace`, `ProjectiveSpaceMetric.complexProjectiveMetricSpace_toTopologicalSpace`, `ProjectiveSpaceMetric.complexProjectiveMetricSpace_dist`: topology-compatible `MetricSpace` structure on `ℂℙ^n` wrapping `TauCeti.ComplexProjectiveSpace.fubiniStudyDist`.
- `ProjectiveSpaceMetric.quaternionicOverlap`, `ProjectiveSpaceMetric.quaternionicDist`, `ProjectiveSpaceMetric.quaternionicDist_triangle`, `ProjectiveSpaceMetric.quaternionicDist_sin_bounds`, `ProjectiveSpaceMetric.quaternionicProjectiveMetricSpace`: quaternionic projective overlap, Fubini–Study metric on `ℍℙ^n`, Jordan bounds, and topology-compatible `MetricSpace` structure.

**Sources**: [Besse 1978](https://doi.org/10.1007/978-3-642-61876-5), *Manifolds all of whose Geodesics are Closed*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Goldman 2022](https://doi.org/10.1090/gsm/227), *Geometric Structures on Manifolds*


### Projective Curves on $\mathbb{RP}^1$, Hill Operators, and Connection Miura Maps

`PaperLib.Geometry.Projective.HillCurve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Projective/HillCurve.lean) · 22 public theorems · 17 definitions · 1,464 lines

Flags: 1 formalization caveat

Develops the classical correspondence between smooth nondegenerate curves in the real projective line `ℙ ℝ (Fin 2 → ℝ)` modulo `PGL(2, ℝ)` and smooth 1D Hill operators `∂² + u(t)`, together with:

1. **Bol–Scherer density equivariance and Appell's quadratic product identity**:
- Weight-`p` density pullback `densityPullback` and Hill operator `hillOperator`.
- `hillOperator_bol_scherer`: under `ũ = (f')² (u ∘ f) + (1/2) S(f)` for `f' > 0`, `L_ũ ((f')^(-1/2) (ψ ∘ f)) = (f')^(3/2) ((L_u ψ) ∘ f)`.
- `bolOperator3_quadratic_of_hillOperator_eq_zero` (**Appell's identity**): any quadratic combination `g = a ψ₁² + b ψ₁ ψ₂ + c ψ₂²` of smooth solutions of `L_u ψ_i = 0` satisfies the third-order Virasoro/Bol equation `g''' + 4 u g' + 2 u' g = 0` (`LieAlgebra.Virasoro.bolOperator3 u (1 / 2) g = 0`).
2. **1D affine connection Miura map and Schwarzian geodetic reparametrization**:
- `connectionMiura Γ = Γ' - (1/2) Γ²` transforms as a Virasoro coadjoint element of central charge `1` under `affineConnectionPullback1D`, whereas `Γ' + k Γ²` has cross-term anomaly `(1 + 2 k) x'' (Γ ∘ x)`.
- `schwarzian_eq_two_mul_of_log_deriv_scale` (**Thomas–Whitehead Schwarzian identity**): if `f'' / f' = -2 λ' / λ` near `τ` and `λ''(τ) + λ(τ) Q(τ) = 0`, then `S(f)(τ) = 2 Q(τ)`.
3. **Global smooth Hill fundamental lifts and Sturm–Ovsienko–Tabachnikov classification**:
- `exists_smooth_hill_fundamental_lift`: global `C^∞` fundamental solution lift `Φ : ℝ → ℝ²` of `ψ'' + u ψ = 0` on all of `ℝ` with `W(Φ) ≡ 1`, constructed by gluing forward and backward Cauchy–Lipschitz–Picard rays and bootstrapping `ContDiff ℝ ∞`.
- `nondegenProjCurveQuotientEquivHillPotential`: canonical `Equiv` between `PGL(2, ℝ)`-classes of smooth nondegenerate curves `ℝ → ℙ ℝ (Fin 2 → ℝ)` and smooth potentials `{u : ℝ → ℝ // ContDiff ℝ ∞ u}`, with affine-coordinate formula `u(t) = (1/2) S(f)(t)` (`hillPotentialOfLift_eq_half_schwarzian`).

**Main declarations**

- `ProjectiveGeometry.densityPullback`, `ProjectiveGeometry.hillOperator`, `ProjectiveGeometry.hillOperator_bol_scherer`, `ProjectiveGeometry.bolOperator3_quadratic_of_hillOperator_eq_zero`.
- `ProjectiveGeometry.affineConnectionPullback1D`, `ProjectiveGeometry.connectionMiura`, `ProjectiveGeometry.connectionMiura_affineConnectionPullback1D`, `ProjectiveGeometry.connectionQuadratic_pullback_anomaly`, `ProjectiveGeometry.schwarzian_eq_two_mul_of_log_deriv_scale`.
- `ProjectiveGeometry.NondegenProjLift`, `ProjectiveGeometry.NondegenProjCurve`, `ProjectiveGeometry.pglCurveSetoid`, `ProjectiveGeometry.exists_smooth_hill_fundamental_lift`, `ProjectiveGeometry.hillPotentialOfLift`, `ProjectiveGeometry.hillPotentialOfLift_eq_half_schwarzian`, `ProjectiveGeometry.nondegenProjCurveQuotientEquivHillPotential`.

**Sources**: [Ovsienko & Tabachnikov 2004](https://doi.org/10.1017/cbo9780511543142), *Projective Differential Geometry Old and New: From the Schwarzian Derivative to the Cohomology of Diffeomorphism Groups*; [Goldman 2022](https://doi.org/10.1090/gsm/227), *Geometric Structures on Manifolds*


### Invariant Probability Measure and Zonal Integral on `𝕆ℙ²`

`PaperLib.Geometry.Projective.OctonionicProjectiveMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Projective/OctonionicProjectiveMeasure.lean) · 21 public theorems · 11 definitions · 1,363 lines

This module equips the octonionic projective plane `OctonionicProjectivePlane.CayleyPlane` (`𝕆ℙ²`) with its scoped Borel measurable structure, constructs the unique `F₄`-invariant probability measure `octonionicProjectiveMeasure` as the pushforward of the normalized density `(11! / (3! π⁸)) (1 + ‖x‖² + ‖y‖²)⁻¹²` on the standard affine chart `𝕆 × 𝕆 ≃ ℝ¹⁶`, proves that every generated Jordan automorphism in `IsGeneratedJordanAut` is measure-preserving, and establishes the `(α = 7, β = 3)` zonal integral formula on `𝕆ℙ²`. All results use only the standard Lean axioms.

**Main declarations**

- `OctonionicProjectivePlane.instMeasurableSpaceCayleyPlane`, `OctonionicProjectivePlane.instBorelSpaceCayleyPlane`: scoped Borel structure on `CayleyPlane`.
- `OctonionicProjectivePlane.octPairEquiv`: `ℝ`-linear equivalence `EuclideanSpace ℝ (Fin 16) ≃ₗ[ℝ] DivisionOctonionReal × DivisionOctonionReal`.
- `OctonionicProjectivePlane.octChartMap`, `OctonionicProjectivePlane.octNormalizingConst`, `OctonionicProjectivePlane.octChartDensity`, `OctonionicProjectivePlane.octChartMeasure`.
- `OctonionicProjectivePlane.octonionicProjectiveMeasure`: invariant probability measure on `𝕆ℙ²`.
- `OctonionicProjectivePlane.instIsProbabilityMeasureOctonionicProjectiveMeasure`: `IsProbabilityMeasure octonionicProjectiveMeasure`.
- `OctonionicProjectivePlane.measurePreserving_toPlane_of_isGeneratedJordanAut`: every `Φ` satisfying `IsGeneratedJordanAut Φ` preserves `octonionicProjectiveMeasure`.
- `OctonionicProjectivePlane.map_octonionicDist_octonionicProjectiveMeasure`, `OctonionicProjectivePlane.lintegral_zonal_octonionicProjectiveMeasure`, `OctonionicProjectivePlane.integral_zonal_octonionicProjectiveMeasure`: radial distribution and `(α = 7, β = 3)` zonal integral formula on `𝕆ℙ²`.

**Sources**: [Besse 1978](https://doi.org/10.1007/978-3-642-61876-5), *Manifolds all of whose Geodesics are Closed*; [Helgason 2000](https://doi.org/10.1090/surv/083), *Groups and Geometric Analysis*; [Baez 2001](https://doi.org/10.1090/s0273-0979-01-00934-x), *The octonions*


### Metric, Two-Point Homogeneity, and Topology on `𝕆ℙ²`

`PaperLib.Geometry.Projective.OctonionicProjectiveMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Projective/OctonionicProjectiveMetric.lean) · 42 public theorems · 2 definitions · 759 lines

This module defines the Frobenius overlap and Fubini–Study geodesic distance on the octonionic projective plane `OctonionicProjectivePlane.CayleyPlane` (`𝕆ℙ²`), proves two-point homogeneity under the generated Jordan automorphism group `IsGeneratedJordanAut`, establishes the triangle inequality and `MetricSpace CayleyPlane` structure, and proves that `embed` is a closed bilipschitz embedding, yielding `CompactSpace CayleyPlane` and `SecondCountableTopology CayleyPlane`. All results use only the standard Lean axioms.

**Main declarations**

- `OctonionicProjectivePlane.octonionicOverlap`: Frobenius overlap `frobInner P.1 Q.1 ∈ [0, 1]`.
- `OctonionicProjectivePlane.octonionicDist`: Fubini–Study distance `Real.arccos (Real.sqrt (frobInner P.1 Q.1)) ∈ [0, π / 2]`.
- `OctonionicProjectivePlane.exists_generatedJordanAut_toPlane_eq_basePoint`: transitivity of `IsGeneratedJordanAut` on `CayleyPlane`.
- `OctonionicProjectivePlane.exists_generatedJordanAut_fix_basePoint_eq_geodesicPoint`: stabilizer transitivity on spheres around `basePoint`.
- `OctonionicProjectivePlane.octonionic_exists_generatedJordanAut_pair_eq`: two-point homogeneity of `CayleyPlane` under `IsGeneratedJordanAut`.
- `OctonionicProjectivePlane.octonionicDist_triangle`: triangle inequality for `octonionicDist`.
- `OctonionicProjectivePlane.instMetricSpaceCayleyPlane`: `MetricSpace CayleyPlane`.
- `OctonionicProjectivePlane.lipschitzWith_embed`, `OctonionicProjectivePlane.antilipschitzWith_embed`, `OctonionicProjectivePlane.isClosedEmbedding_embed`, `OctonionicProjectivePlane.instCompactSpaceCayleyPlane`, `OctonionicProjectivePlane.instSecondCountableTopologyCayleyPlane`, `OctonionicProjectivePlane.continuous_affineChartPoint`.

**Sources**: [Besse 1978](https://doi.org/10.1007/978-3-642-61876-5), *Manifolds all of whose Geodesics are Closed*; [Helgason 2000](https://doi.org/10.1090/surv/083), *Groups and Geometric Analysis*; [Baez 2001](https://doi.org/10.1090/s0273-0979-01-00934-x), *The octonions*


### The Octonionic Projective Plane (`𝕆ℙ²`)

`PaperLib.Geometry.Projective.OctonionicProjectivePlane` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Projective/OctonionicProjectivePlane.lean) · 98 public theorems · 27 definitions · 1,491 lines

This module constructs the octonionic projective plane `CayleyPlane` (`𝕆ℙ²`, the Cayley plane) as the space of rank-one idempotents in the compact formally real Albert algebra `TauCeti.CompactAlbertAlgebra ℝ` over `TauCeti.DivisionOctonionReal`, constructs its Frobenius embedding into `EuclideanSpace ℝ (Fin 27)`, standard affine chart, real geodesic ray, and explicit generating orthogonal Jordan automorphisms, and bridges `frobInner` and `CayleyPlane` to `PaperLib.Algebra.AlbertAlgebra.CompactHermitian` (`CompactAlbertAlgebra.traceBilin ℝ` and `CubicJordan.IsRankOneIdempotent ℝ`). All results use only the standard Lean axioms.

**Main declarations**

- `OctonionicProjectivePlane.frobInner`: the Frobenius inner product `trace (A * B)`, bridged to `CompactAlbertAlgebra.traceBilin ℝ` via `OctonionicProjectivePlane.frobInner_eq_traceBilin`.
- `OctonionicProjectivePlane.frobCoordEquiv`: isometric linear equivalence from `CompactAlbertAlgebra ℝ` onto `EuclideanSpace ℝ (Fin 27)`.
- `OctonionicProjectivePlane.CayleyPlane`: the carrier subtype `{ P : CompactAlbertAlgebra ℝ // P * P = P ∧ CompactAlbertAlgebra.trace P = 1 }`, bridged to `CubicJordan.IsRankOneIdempotent ℝ` via `cayleyPlane_iff_isRankOneIdempotent` and `CayleyPlane.isRankOneIdempotent`.
- `OctonionicProjectivePlane.embed`: isometric Frobenius embedding into `EuclideanSpace ℝ (Fin 27)`.
- `OctonionicProjectivePlane.basePoint`, `OctonionicProjectivePlane.diagPoint`, `OctonionicProjectivePlane.affineChartPoint`, `OctonionicProjectivePlane.geodesicPoint`.
- `OctonionicProjectivePlane.JordanAut`: linear Jordan automorphisms of `CompactAlbertAlgebra ℝ`, with explicit generators `cycleAut`, `swap01Aut`, `swap12Aut`, `rot01Aut`, `rot12Aut`, `triality0`, `triality1`, `triality2`, and `signFlipAut`.
- `OctonionicProjectivePlane.IsGeneratedJordanAut`: inductive closure of the explicit generating Jordan automorphisms.

**Sources**: [Besse 1978](https://doi.org/10.1007/978-3-642-61876-5), *Manifolds all of whose Geodesics are Closed*; [Helgason 2000](https://doi.org/10.1090/surv/083), *Groups and Geometric Analysis*; [Baez 2001](https://doi.org/10.1090/s0273-0979-01-00934-x), *The octonions*


### Orbit Schemes, Orbit Closures, and the Hilbert–Mumford Numerical Criterion

`PaperLib.Geometry.Projective.OrbitHilbertMumfordInterop.OrbitMumfordBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Projective/OrbitHilbertMumfordInterop/OrbitMumfordBridge.lean) · 42 public theorems · 21 definitions · 1,433 lines

This module connects the locally closed orbit scheme `orbitScheme` and scheme-theoretic orbit closure `orbitClosureScheme` with GIT stability criteria (`mumfordMinWeight`, `mumfordMaxWeight`, `IsPairingSemistable`, `IsPairingStable`, `IsPairingUnstable`, and the projective binary quadric discriminant locus).

**Public declarations** (extracted from source; the module docstring lists none)

`orbitToClosure`, `orbitToClosure_ι`, `orbitToClosure_unique`, `toOrbit_comp_closureImmersion_eq`, `orbitToClosure_toBase`, `isImmersion_orbitToClosure`, `range_orbitToClosure`, `image_orbitClosureι_range_orbitToClosure`, `compl_range_orbitToClosure`, `surjective_orbitToClosure_iff_isClosed`, `isIso_orbitToClosure_iff_isClosed`, `isIso_orbitToClosure_iff_orbitBoundary_eq_empty`, `orbitSchemeClosureIso`, `orbitSchemeClosureIso_hom`, `orbitSchemeClosureIso_inv_ι`, `orbitTranslation_hom_orbitToClosure_ι`, `exists_isIso_orbitToClosure_subset_orbitClosure`, `isProper_orbitToBase_iff_isIso_orbitToClosure`, `mumfordMinMaxWeight_negation_duality`, `mumfordMinWeight_le_mumfordMaxWeight`, `mumfordMinStateWeight_le_mumfordStateWeight`, `mumfordMinWeight_neg_cochar`, `mumfordMaxWeight_neg_cochar`, `mumfordMinStateWeight_neg_cochar`, `mumfordStateWeight_neg_cochar`, `mumfordMinWeight_add_neg_le_zero`, `mumfordMaxWeight_add_neg_nonneg`, `isPairingSemistable_iff_forall_mumfordMaxWeight_nonneg`, `isPairingStable_iff_forall_mumfordMaxWeight_pos`, `hilbertMumfordWeight_neg_cochar_eq_mumfordMaxWeight`, `gmScheme`, `gmGrpObj`, `diagTorusAffineScheme`, `diagTorusModObj`, `specBasePoint`, `specBasePoint_eq_closedPoint`, `affineRaySection`, `affineZeroSection`, `diagTorusAffinePairing`, `diagTorusAffinePairing_def` …

**Sources**: [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Dolgachev 2003](https://doi.org/10.1017/cbo9780511615436), *Lectures on Invariant Theory*; [Kempf 1978](https://doi.org/10.2307/1971168), *Instability in Invariant Theory*


### Projective Correlations, Duality, and Affine Cross-Ratios

`PaperLib.Geometry.Projective.ProjectiveCorrelations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Projective/ProjectiveCorrelations.lean) · 19 public theorems · 10 definitions · 449 lines

Flags: 1 formalization caveat

This module develops linear correlations, projective duality, and one-dimensional affine/projective invariants following W. M. Goldman, *Geometric Structures on Manifolds* (AMS GSM 227, 2022), Chapters 2–3, proved under standard Lean axioms:

- **Linear correlations and projective duality**: over any field `K`, a linear correlation of `ℙ K W` is a map `ℙ K W → ℙ K (Module.Dual K W)` induced by a linear isomorphism `W ≃ₗ[K] Module.Dual K W` (`PaperLib.Projectivization.LinearCorrelation`). We prove that two injective linear maps induce the same projective map if and only if they differ by a nonzero scalar (`PaperLib.Projectivization.map_eq_map_iff`), and establish canonical identifications of linear correlations with projective equivalence classes of linear isomorphisms `W ≃ₗ[K] Module.Dual K W` and of nondegenerate bilinear forms on `W` (`PaperLib.Projectivization.linearCorrelation_identifications`).
- **Correlation matrix inverse and synthetic duality**: the matrix of the inverse correlation `C_B⁻¹ : V* → V` with respect to dual bases equals `(toMatrix 𝓑 B)⁻¹` (`PaperLib.LinearMap.BilinForm.toMatrix_toDual_symm_eq_inv`), and for any incidence-reversing correlation between projective planes, `(ℓ ∩ m)* = \overleftrightarrow{pq}` (`PaperLib.Configuration.ProjectivePlane.correlation_inter_eq_mkLine`).
- **Affine cross-ratio and relative midpoints**: the three-point affine cross-ratio `[x, y, w, ∞] = (x - w) / (y - w)` (`PaperLib.Projectivization.crossRatioInf`) characterizes orbits of ordered triples under the affine group `Aff(A¹(K))` (`PaperLib.Projectivization.crossRatioInf_eq_iff_exists_affLine`), and the projective relative midpoint `R_{[a,b]}(x) ∈ ℝℙ¹ ≅ OnePoint ℝ` (`PaperLib.Projectivization.relativeMidpoint`) satisfies `T(R_{[a,b]}(x)) = ∞ → T(x) = (T(a) + T(b)) / 2` for every `T ∈ GL(2, ℝ)` (`PaperLib.Projectivization.relative_midpoint_rp1`).

**Main definitions**

- `PaperLib.Projectivization.LinearCorrelation`, `PaperLib.Projectivization.toLinearCorrelation`, `PaperLib.Projectivization.projEquivLinearIso`, `PaperLib.Projectivization.projEquivNondegenBilinForm`, `PaperLib.Projectivization.equivQuotLinearIso`, `PaperLib.Projectivization.nondegenBilinFormEquivLinearIso`, `PaperLib.Projectivization.equivQuotBilinForm`
- `PaperLib.Projectivization.crossRatioInf`, `PaperLib.Projectivization.AffLine`, `PaperLib.Projectivization.relativeMidpoint`

**Main results**

- `PaperLib.Projectivization.map_eq_map_iff`, `PaperLib.Projectivization.linearCorrelation_identifications`
- `PaperLib.Projectivization.crossRatioInf_eq_iff_exists_affLine`, `PaperLib.Projectivization.relative_midpoint_rp1`
- `PaperLib.LinearMap.BilinForm.toMatrix_toDual_symm_eq_inv`
- `PaperLib.Configuration.ProjectivePlane.correlation_inter_eq_mkLine`

**Sources**: [Goldman 2022](https://doi.org/10.1090/gsm/227), *Geometric Structures on Manifolds*; [Richter-Gebert 2011](https://doi.org/10.1007/978-3-642-17286-1), *Perspectives on Projective Geometry*; [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*


### Projective Transformations and Convergence Dynamics

`PaperLib.Geometry.Projective.ProjectiveDynamics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Projective/ProjectiveDynamics.lean) · 25 public theorems · 9 definitions · 840 lines

Flags: 1 formalization caveat

This module develops projective endomorphisms and convergence dynamics following W. M. Goldman, *Geometric Structures on Manifolds* (AMS GSM 227, 2022), Chapters 2–3, proved under standard Lean axioms:

- The indeterminacy locus `PaperLib.Projectivization.indeterminacyLocus`, singular and automorphic projective transformations (`PaperLib.Projectivization.IsSingularProj`, `PaperLib.Projectivization.IsAutProj`), and the partially defined evaluation map `PaperLib.Projectivization.projEval` on `ℙ F (V →L[F] V)`.
- The explicit parabolic sequence `φₙ(x) = x / (1 - n x)` on `ℙ¹(F)` (`PaperLib.Projectivization.phiEnd`), showing pointwise convergence to `[0 : 1]` everywhere, failure of uniform convergence on any subset containing a sequence approaching `[0 : 1]`, and convergence in `End(ℙ¹(F))` to the singular transformation `φ_∞` (`PaperLib.Projectivization.phiInfty`).
- In arbitrary finite dimension over `ℝ` or `ℂ`, any sequence of projective automorphisms converging in `End(ℙ(V))` to a singular limit fails to converge uniformly on any open set meeting the indeterminacy locus (`PaperLib.Projectivization.not_tendstoUniformly_of_tendsto_singular`, `PaperLib.Projectivization.projective_transformations_convergence`).

**Main definitions**

- `PaperLib.Projectivization.indeterminacyLocus`, `PaperLib.Projectivization.IsSingularProj`, `PaperLib.Projectivization.IsAutProj`, `PaperLib.Projectivization.projEval`
- `PaperLib.Projectivization.affineCoord`, `PaperLib.Projectivization.phiMap`, `PaperLib.Projectivization.phiEnd`, `PaperLib.Projectivization.phiInftyMap`, `PaperLib.Projectivization.phiInfty`

**Main results**

- `PaperLib.Projectivization.continuous_projEval_of_isAutProj`, `PaperLib.Projectivization.isAutProj_phiEnd`
- `PaperLib.Projectivization.tendsto_projEval_phiEnd`, `PaperLib.Projectivization.not_tendstoUniformly_projEval_phiEnd`, `PaperLib.Projectivization.phiInfty_properties_and_tendsto`, `PaperLib.Projectivization.not_tendstoUniformly_of_tendsto_singular`, `PaperLib.Projectivization.projective_transformations_convergence`, `PaperLib.Projectivization.exists_isAutProj_and_isSingularProj`

**Sources**: [Goldman 2022](https://doi.org/10.1090/gsm/227), *Geometric Structures on Manifolds*; [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*


### Rank-One Projector Embeddings, Geodesics, and Orthogonal Actions on Projective Spaces

`PaperLib.Geometry.Projective.ProjectiveEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Projective/ProjectiveEmbedding.lean) · 39 public theorems · 35 definitions · 1,179 lines

Building on `PaperLib.Geometry.Projective.FubiniStudyMetric`, this module constructs:

1. **Canonical rank-one Hermitian projector embeddings**: `realEmbed`, `complexEmbed`, and `quaternionicEmbed` from `ℝℙ^n`, `ℂℙ^n`, and `ℍℙ^n` into Frobenius Euclidean spaces `EuclideanSpace ℝ (Fin M)` (`M = (n + 1) ^ 2`, `2 * (n + 1) ^ 2`, `4 * (n + 1) ^ 2`), proving continuity, injectivity, and the exact inner-product identity `⟪embed x, embed y⟫ = Real.cos (dist x y) ^ 2`.
2. **Isometric group actions and linear orthogonal ambient extensions**: `realAction` of `O(n + 1)` on `ℝℙ^n` together with the `TauCeti` actions of `U(n + 1)` on `ℂℙ^n` and `Sp(n + 1)` on `ℍℙ^n`, preserving geodesic distances and extending equivariantly to linear orthogonal equivalences `realEmbedAction`, `complexEmbedAction`, and `quaternionicEmbedAction` on `EuclideanSpace ℝ (Fin M)`.
3. **Canonical unit-speed geodesics and sign-flip isometries** (`1 ≤ n`): `realGeodesicPoint`, `complexGeodesicPoint`, `quaternionicGeodesicPoint` with `dist (geodesicPoint 0) (geodesicPoint θ) = θ` on `[0, π / 2]`, trigonometric projector expansion `embed (geodesicPoint θ) = cos² θ • E₀ + sin² θ • E₁ + (sin θ * cos θ) • E₂`, and sign-flip isometries fixing `geodesicPoint 0` and negating `θ`.

**Main declarations**

- `ProjectiveSpaceMetric.realMatrixToEuclidean`, `ProjectiveSpaceMetric.complexMatrixToEuclidean`, `ProjectiveSpaceMetric.quaternionicMatrixToEuclidean`, `ProjectiveSpaceMetric.inner_realMatrixToEuclidean`, `ProjectiveSpaceMetric.inner_complexMatrixToEuclidean`, `ProjectiveSpaceMetric.inner_quaternionicMatrixToEuclidean`: Frobenius matrix-to-Euclidean linear equivalences and inner product formulas.
- `ProjectiveSpaceMetric.realEmbed`, `ProjectiveSpaceMetric.complexEmbed`, `ProjectiveSpaceMetric.quaternionicEmbed`, `ProjectiveSpaceMetric.inner_realEmbed`, `ProjectiveSpaceMetric.inner_complexEmbed`, `ProjectiveSpaceMetric.inner_quaternionicEmbed`, `ProjectiveSpaceMetric.continuous_realEmbed`, `ProjectiveSpaceMetric.continuous_complexEmbed`, `ProjectiveSpaceMetric.continuous_quaternionicEmbed`, `ProjectiveSpaceMetric.injective_realEmbed`, `ProjectiveSpaceMetric.injective_complexEmbed`, `ProjectiveSpaceMetric.injective_quaternionicEmbed`: canonical rank-one projector embeddings.
- `ProjectiveSpaceMetric.realAction`, `ProjectiveSpaceMetric.realDist_realAction`, `ProjectiveSpaceMetric.quaternionicDist_smul`, `ProjectiveSpaceMetric.realEmbedAction`, `ProjectiveSpaceMetric.complexEmbedAction`, `ProjectiveSpaceMetric.quaternionicEmbedAction`, `ProjectiveSpaceMetric.realEmbed_realAction`, `ProjectiveSpaceMetric.complexEmbed_smul`, `ProjectiveSpaceMetric.quaternionicEmbed_smul`: isometric group actions and equivariance.
- `ProjectiveSpaceMetric.realGeodesicPoint`, `ProjectiveSpaceMetric.complexGeodesicPoint`, `ProjectiveSpaceMetric.quaternionicGeodesicPoint`, `ProjectiveSpaceMetric.realE₀`, `ProjectiveSpaceMetric.realE₁`, `ProjectiveSpaceMetric.realE₂`, `ProjectiveSpaceMetric.complexE₀`, `ProjectiveSpaceMetric.complexE₁`, `ProjectiveSpaceMetric.complexE₂`, `ProjectiveSpaceMetric.quaternionicE₀`, `ProjectiveSpaceMetric.quaternionicE₁`, `ProjectiveSpaceMetric.quaternionicE₂`, `ProjectiveSpaceMetric.realEmbed_geodesicPoint`, `ProjectiveSpaceMetric.complexEmbed_geodesicPoint`, `ProjectiveSpaceMetric.quaternionicEmbed_geodesicPoint`, `ProjectiveSpaceMetric.realSignFlip`, `ProjectiveSpaceMetric.complexSignFlip`, `ProjectiveSpaceMetric.quaternionicSignFlip`: canonical geodesics, projector frame, and sign-flip reflections.

**Sources**: [Besse 1978](https://doi.org/10.1007/978-3-642-61876-5), *Manifolds all of whose Geodesics are Closed*; [Helgason 2000](https://doi.org/10.1090/surv/083), *Groups and Geometric Analysis*


### Diameter-Bounded Equal-Measure Partitions on Compact Projective Spaces

`PaperLib.Geometry.Projective.ProjectiveEqualPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Projective/ProjectiveEqualPartition.lean) · 4 public theorems · 6 definitions · 1,134 lines

This module proves the existence of equal-measure partitions with optimal diameter bound `O(N ^ (-1 / D))` on the four compact rank-one symmetric projective spaces (the Gigante–Leopardi equal-measure partition construction specialized to projective spaces):

- `ℝℙ^n` (`1 ≤ n`, real dimension `D = n`, Fubini–Study metric `realProjectiveMetricSpace n`, probability measure `realProjectiveMeasure n`);
- `ℂℙ^n` (`1 ≤ n`, real dimension `D = 2 * n`, Fubini–Study metric `complexProjectiveMetricSpace n`, probability measure `complexProjectiveMeasure n`);
- `ℍℙ^n` (`1 ≤ n`, real dimension `D = 4 * n`, Fubini–Study metric `quaternionicProjectiveMetricSpace n`, probability measure `quaternionicProjectiveMeasure n`);
- `𝕆ℙ²` (the Cayley plane `OctonionicProjectivePlane.CayleyPlane`, real dimension `D = 16`, metric `instMetricSpaceCayleyPlane`, probability measure `octonionicProjectiveMeasure`).

**Main declarations**

- `ProjectiveSpaceMetric.exists_equalMeasure_boundedDiam_partition_real`: equal-measure bounded-diameter partitions on `ℝℙ^n` (`1 ≤ n`).
- `ProjectiveSpaceMetric.exists_equalMeasure_boundedDiam_partition_complex`: equal-measure bounded-diameter partitions on `ℂℙ^n` (`1 ≤ n`).
- `ProjectiveSpaceMetric.exists_equalMeasure_boundedDiam_partition_quaternionic`: equal-measure bounded-diameter partitions on `ℍℙ^n` (`1 ≤ n`).
- `ProjectiveSpaceMetric.exists_equalMeasure_boundedDiam_partition_octonionic`: equal-measure bounded-diameter partitions on `𝕆ℙ²`.

**Sources**: [Besse 1978](https://doi.org/10.1007/978-3-642-61876-5), *Manifolds all of whose Geodesics are Closed*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Gigante & Leopardi 2016](https://doi.org/10.1007/s00454-016-9834-y), *Diameter Bounded Equal Measure Partitions of Ahlfors Regular Metric Measure Spaces*


### Compact Projective Harmonic Space Instances and Spectral Multiplicities

`PaperLib.Geometry.Projective.ProjectiveHarmonicSpaces` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Projective/ProjectiveHarmonicSpaces.lean) · 22 public theorems · 9 definitions · 627 lines

This module instantiates `ProjectiveZonal.CompactProjectiveHarmonicSpace` for all four families of compact rank-one symmetric projective spaces (two-point homogeneous projective spaces):

1. Real projective spaces `ℝℙ^n` (`1 ≤ n`, `α = (n - 2) / 2`, `β = -1 / 2`),
2. Complex projective spaces `ℂℙ^n` (`1 ≤ n`, `α = n - 1`, `β = 0`),
3. Quaternionic projective spaces `ℍℙ^n` (`1 ≤ n`, `α = 2n - 1`, `β = 1`),
4. The octonionic projective (Cayley) plane `𝕆ℙ²` (`α = 7`, `β = 3`).

**Main definitions**

- `PaperLib.ProjectiveSpaceMetric.realProjectiveHarmonicSpace`, `PaperLib.ProjectiveSpaceMetric.complexProjectiveHarmonicSpace`, `PaperLib.ProjectiveSpaceMetric.quaternionicProjectiveHarmonicSpace`, `PaperLib.ProjectiveSpaceMetric.octonionicProjectiveHarmonicSpace`: canonical `ProjectiveZonal.CompactProjectiveHarmonicSpace` structures on `ℝℙ^n`, `ℂℙ^n`, `ℍℙ^n`, and `𝕆ℙ²`.

**Main results**

- `PaperLib.ProjectiveSpaceMetric.realProjective_eigenvalue`, `PaperLib.ProjectiveSpaceMetric.complexProjective_eigenvalue`, `PaperLib.ProjectiveSpaceMetric.quaternionicProjective_eigenvalue`, `PaperLib.ProjectiveSpaceMetric.octonionicProjective_eigenvalue`: radial Laplace--Beltrami eigenvalues across all four projective families.
- `PaperLib.ProjectiveSpaceMetric.projJacobiMult_nat`, `PaperLib.ProjectiveSpaceMetric.projJacobiMult_realProjective`, `PaperLib.ProjectiveSpaceMetric.projJacobiMult_realProjectiveOne`, `PaperLib.ProjectiveSpaceMetric.projJacobiMult_complexProjective`, `PaperLib.ProjectiveSpaceMetric.projJacobiMult_quaternionicProjective`, `PaperLib.ProjectiveSpaceMetric.projJacobiMult_octonionicProjective`: closed-form Jacobi spectral multiplicities.

**Sources**: [Besse 1978](https://doi.org/10.1007/978-3-642-61876-5), *Manifolds all of whose Geodesics are Closed*; [Helgason 2000](https://doi.org/10.1090/surv/083), *Groups and Geometric Analysis*


### Measures, Two-Point Homogeneity, and Zonal Integration on Projective Spaces

`PaperLib.Geometry.Projective.ProjectiveMetricMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Projective/ProjectiveMetricMeasure.lean) · 23 public theorems · 10 definitions · 1,193 lines

Building on `PaperLib.Geometry.Projective.ProjectiveEmbedding`, this module develops the canonical metric-measure and harmonic-analytic geometry of `TauCeti.RealProjectiveSpace n` (`ℝℙ^n`), `TauCeti.ComplexProjectiveSpace n` (`ℂℙ^n`), and `TauCeti.QuaternionicProjectiveSpace n` (`ℍℙ^n`):

1. **Normalized invariant probability measures and two-point homogeneity**: Borel `MeasurableSpace` definitions (scoped to `ProjectiveSpaceMetric`, with no global orphan instances on upstream `TauCeti` types), pushforward probability measures `realProjectiveMeasure`, `complexProjectiveMeasure`, `quaternionicProjectiveMeasure` from `uniformSphereMeasure` on `EuclideanSpace ℝ (Fin (n + 1))`, `Fin (2 * (n + 1))`, `Fin (4 * (n + 1))`, and two-point homogeneity by measure-preserving isometries extending to linear orthogonal maps on `EuclideanSpace ℝ (Fin M)`.
2. **Polar-product sphere integration and zonal integral formulas**: polar-product integration on `S^{p+q-1} ⊂ ℝ^p × ℝ^q` (`1 ≤ p`, `1 ≤ q`) and exact zonal integral formulas around arbitrary centers on `ℝℙ^n`, `ℂℙ^n`, and `ℍℙ^n`, together with explicit distance and ball-volume witnesses on `ℝℙ^1` and `ℂℙ^1`.

**Main declarations**

- `ProjectiveSpaceMetric.realProjectiveMeasurableSpace`, `ProjectiveSpaceMetric.complexProjectiveMeasurableSpace`, `ProjectiveSpaceMetric.quaternionicProjectiveMeasurableSpace`, `ProjectiveSpaceMetric.instBorelSpaceRealProjective`, `ProjectiveSpaceMetric.instBorelSpaceComplexProjective`, `ProjectiveSpaceMetric.instBorelSpaceQuaternionicProjective`, `ProjectiveSpaceMetric.quaternionicRealLinearIsometryEquiv`: scoped Borel measurable structures and quaternionic Euclidean identification.
- `ProjectiveSpaceMetric.realProjectiveMeasure`, `ProjectiveSpaceMetric.complexProjectiveMeasure`, `ProjectiveSpaceMetric.quaternionicProjectiveMeasure`, `ProjectiveSpaceMetric.isProbabilityMeasure_realProjectiveMeasure`, `ProjectiveSpaceMetric.isProbabilityMeasure_complexProjectiveMeasure`, `ProjectiveSpaceMetric.isProbabilityMeasure_quaternionicProjectiveMeasure`, `ProjectiveSpaceMetric.measurePreserving_realAction`, `ProjectiveSpaceMetric.measurePreserving_complexSMul`, `ProjectiveSpaceMetric.measurePreserving_quaternionicSMul`: invariant probability measures.
- `ProjectiveSpaceMetric.real_exists_orthogonalGroup_pair_eq`, `ProjectiveSpaceMetric.complex_exists_unitaryGroup_pair_eq`, `ProjectiveSpaceMetric.quaternionic_exists_unitary_pair_eq`, `ProjectiveSpaceMetric.real_twoPoint_homogeneous`, `ProjectiveSpaceMetric.complex_twoPoint_homogeneous`, `ProjectiveSpaceMetric.quaternionic_twoPoint_homogeneous`: two-point transitivity and two-point homogeneity with ambient orthogonal extensions.
- `ProjectiveSpaceMetric.integral_sphere_comp_norm_proj`, `ProjectiveSpaceMetric.integral_realDist_eq`, `ProjectiveSpaceMetric.integral_complexDist_eq`, `ProjectiveSpaceMetric.integral_quaternionicDist_eq`: polar-product sphere integral and zonal integration formulas on `ℝℙ^n`, `ℂℙ^n`, and `ℍℙ^n`.
- `ProjectiveSpaceMetric.realDist_orthogonal_rp1`, `ProjectiveSpaceMetric.complexProjectiveMeasure_real_closedBall_cp1`: concrete distance and closed-ball volume witnesses on `ℝℙ^1` and `ℂℙ^1`.

**Sources**: [Besse 1978](https://doi.org/10.1007/978-3-642-61876-5), *Manifolds all of whose Geodesics are Closed*; [Helgason 2000](https://doi.org/10.1090/surv/083), *Groups and Geometric Analysis*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*


### Ordinary-Apex Triangles, Crosscut Rotations, and Semicircle Bounds

`PaperLib.Geometry.Projective.TopologicalLineArrangements.ApexTriangles` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Projective/TopologicalLineArrangements/ApexTriangles.lean) · 31 public theorems · 10 definitions · 1,467 lines

This module develops the topological triangle infrastructure needed for the Csima–Sawyer bound $6n \le 13 t_2$ on finite non-pencil crossing pseudoline arrangements in $\mathbb{P}_{\mathbb{R}}(\mathbb{R}^3)$:

1. **Ordinary-apex triangles and global counting**: `IsApexTriangle`, `apexTriangleCount`, uniqueness of the base line for a given `(F, v)`, the local 4-quadrant bound around every ordinary vertex (via `TopologicalSpace.CrossesAt`), yielding $\sum_{L \in \mathcal{A}} a_2(L) \le 4 t_2(\mathcal{A})$ and $\sum_{L \in \mathcal{A}} t_2(L) = 2 t_2(\mathcal{A})$.
2. **Crosscut rotation**: `AntipodalCrosscutRealization.rotate` shifts the boundary cut angle modulo $\pi$ while preserving `curve`, `Φ`, and `eL`, allowing any chosen line to be placed at the minimum angle (`AntipodalCrosscutRealization.exists_cut_before`).
3. **Unified Jordan triangle lemma**: constructs ordinary-apex triangles both on the line at infinity (at the start or end of a wiring-diagram sweep) and on any affine line.
4. **Semicircle / extreme-vertex bounds**: proves $t_2(L_0) = 0 \Rightarrow a_2(L_0) \ge 3$, $t_2(L_0) = 1 \Rightarrow a_2(L_0) \ge 2$, and the multiplicity-$3$ extreme-event structure around BAD lines ($t_2(L_0) = 2$ and $a_2(L_0) = 0$).

**Public declarations** (extracted from source; the module docstring lists none)

`arrangementCompl`, `IsApexTriangle`, `apexTrianglesOn`, `apexTriangleCount`, `ordinaryVerticesOn`, `ordinaryCountOn`, `IsApexTriangle.unique_base`, `finite_apexTrianglesOn`, `sum_apexTriangleCount_le_four_mul_t2`, `sum_ordinaryCountOn_eq_two_mul_t2`, `AntipodalCrosscutRealization.rotate`, `AntipodalCrosscutRealization.exists_cut_before`, `subPath`, `boundaryArc`, `isApexTriangle_of_jordanTriangle`, `exists_apexTriangle_boundary_top`

**Sources**: [Csima & Sawyer 1993](https://doi.org/10.1007/bf02189318), *There exist 6n/13 ordinary points*; [Grünbaum 1972](https://doi.org/10.1090/cbms/010), *Arrangements and Spreads*


### Left Half-Plane Sweep Extraction and Exclusion of Adjacent Bad Lines

`PaperLib.Geometry.Projective.TopologicalLineArrangements.BadLeftSweep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Projective/TopologicalLineArrangements/BadLeftSweep.lean) · 1 public theorems · 12 definitions · 1,119 lines

This module constructs the left half-plane sweep `HL` (with reversed slope rank `sMax + 1 - s`) from `BadLinePair` and combines it with `BadLinePair.buildRightSweep` and `not_both_halfPlaneSweeps` to prove `PaperLib.LineArrangement.not_adjacent_bad_lines`: no two distinct BAD lines ($t_2 = 2$, $a_2 = 0$) can meet at an ordinary vertex in a finite non-pencil, non-near-pencil crossing pseudoline arrangement with at least $8$ lines.

**Main definitions**

- `PaperLib.LineArrangement.BadLinePair.sL`: reversed `s`-rank on `P.D` (`P.sMax + 1 - P.s d`).
- `PaperLib.LineArrangement.BadLinePair.s1L`: reversed singleton `s`-rank (`P.sMax + 1 - P.s1`), satisfying the sentinel invariant that `s1L = P.sMax + 1` lies strictly outside `[1, P.sMax]` when `P.s1 = 0` (no singleton `s`-group).
- `PaperLib.LineArrangement.BadLinePair.buildLeftSweep`: constructs the left half-plane sweep `HL` from `BadLinePair`.

**Main results**

- `PaperLib.LineArrangement.not_adjacent_bad_lines`: rules out two distinct BAD lines meeting at an ordinary vertex.

**Sources**: [Csima & Sawyer 1993](https://doi.org/10.1007/bf02189318), *There exist 6n/13 ordinary points*


### Crosscut and Wiring-Diagram Setup for Adjacent Bad Lines

`PaperLib.Geometry.Projective.TopologicalLineArrangements.BadLinePair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Projective/TopologicalLineArrangements/BadLinePair.lean) · 32 public theorems · 7 definitions · 1,478 lines

This module packages the geometric and wiring-diagram setup when two BAD lines $L_1 \ne L_2$ ($t_2 = 2$, $a_2 = 0$) in a non-near-pencil crossing pseudoline arrangement of size $n + 1 \ge 8$ meet at an ordinary vertex $q$.

**Main declarations**

- `PaperLib.LineArrangement.rankOf`, `PaperLib.LineArrangement.rankOf_bounds`, `PaperLib.LineArrangement.rankOf_lt_iff`, `PaperLib.LineArrangement.rankOf_eq_iff`, `PaperLib.LineArrangement.exists_rankOf_eq_one`, `PaperLib.LineArrangement.exists_rankOf_eq_card`: 1-based strictly monotone rank compression on a finite type into `ℕ`.
- `PaperLib.LineArrangement.permAt_succ_of_not_inEvent`, `PaperLib.LineArrangement.permAt_eq_of_no_event`, `PaperLib.LineArrangement.permAt_lt_before_of_crossing`, `PaperLib.LineArrangement.permAt_gt_after_of_crossing`, `PaperLib.LineArrangement.crossing_lt_of_parallel`: slot-invariance and crossing-order helpers for `WiringDiagram`.
- `PaperLib.LineArrangement.BadLinePair`: packaged crosscut sweep data for two adjacent BAD lines.
- `PaperLib.LineArrangement.BadLinePair.w0`, `PaperLib.LineArrangement.BadLinePair.w1`, `PaperLib.LineArrangement.BadLinePair.w2`, `PaperLib.LineArrangement.BadLinePair.wn2`, `PaperLib.LineArrangement.BadLinePair.wn1`, `PaperLib.LineArrangement.BadLinePair.w0_val`, `PaperLib.LineArrangement.BadLinePair.w1_val`, `PaperLib.LineArrangement.BadLinePair.w2_val`, `PaperLib.LineArrangement.BadLinePair.wn2_val`, `PaperLib.LineArrangement.BadLinePair.wn1_val`, `PaperLib.LineArrangement.BadLinePair.w0_lt`, `PaperLib.LineArrangement.BadLinePair.slope_0_ne`: distinguished wire indices (`0`, `1`, `2`, `n - 2`, `n - 1`) and slope non-parallelism with `0`.
- `PaperLib.LineArrangement.BadLinePair.permAt_lt_0_iff`, `PaperLib.LineArrangement.BadLinePair.slot_0_eq_card_crossed`, `PaperLib.LineArrangement.BadLinePair.tmin_le_t0`, `PaperLib.LineArrangement.BadLinePair.t0_le_tmax`, `PaperLib.LineArrangement.BadLinePair.slot_0_le_tmin`, `PaperLib.LineArrangement.BadLinePair.slot_0_gt_tmax`: slot evolution of wire `0` and extremal bounds on `t0`.
- `PaperLib.LineArrangement.BadLinePair.not_inEvent_w1_lt_tmin`, `PaperLib.LineArrangement.BadLinePair.slot_w1_le_tmin`, `PaperLib.LineArrangement.BadLinePair.not_inEvent_wn2_gt_tmin`, `PaperLib.LineArrangement.BadLinePair.slot_wn2_gt_tmin`, `PaperLib.LineArrangement.BadLinePair.not_inEvent_wn1_lt_tmax`, `PaperLib.LineArrangement.BadLinePair.slot_wn1_le_tmax`, `PaperLib.LineArrangement.BadLinePair.not_inEvent_w2_gt_tmax`, `PaperLib.LineArrangement.BadLinePair.slot_w2_gt_tmax`: freezing lemmas for wires `1, n - 2, n - 1, 2`.
- `PaperLib.LineArrangement.exists_badLinePair`: constructs `BadLinePair` from two BAD lines meeting at an ordinary vertex.

**Literature-linked results**

- *theorem, related* — Properties of rank compression, wiring-diagram slot and crossing-order helpers, wire-0 and boundary freezing lemmas, and existence of normalized bad-line-pair sweep data (32 declarations; Csima & Sawyer 1993)

**Sources**: [Csima & Sawyer 1993](https://doi.org/10.1007/bf02189318), *There exist 6n/13 ordinary points*


### BAD-Line Neighborhood Structure for Csima–Sawyer Discharging

`PaperLib.Geometry.Projective.TopologicalLineArrangements.BadLineStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Projective/TopologicalLineArrangements/BadLineStructure.lean) · 5 public theorems · 1 definitions · 992 lines

This module analyzes the local neighborhood of an ordinary vertex `q = L₀ ∩ L_q` on a BAD pseudoline `L₀` ($t_2(L_0) = 2$, $a_2(L_0) = 0$) in a non-near-pencil crossing pseudoline arrangement:

1. `PaperLib.LineArrangement.IsLineAdjacent`: topological adjacency of two vertices along a pseudoline `L` (invariant across crosscut realizations).
2. `PaperLib.LineArrangement.mem_pair_of_isLineAdjacent_at_arc` and `PaperLib.LineArrangement.mem_pair_of_isLineAdjacent_at_boundary`: characterize line-adjacent vertices inside any antipodal crosscut realization.
3. `PaperLib.LineArrangement.bad_line_adjacent_multiplicity_three`: the two vertices adjacent to `q` along `L_q` both have multiplicity `3`, and the four extra lines through them meet `L₀` in pairs at the two vertices adjacent to `q` along `L₀`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsLineAdjacent`, `bad_line_adjacent_multiplicity_three`

**Sources**: [Csima & Sawyer 1993](https://doi.org/10.1007/bf02189318), *There exist 6n/13 ordinary points*


### Right Half-Plane Sweep Extraction for a Bad-Line Pair

`PaperLib.Geometry.Projective.TopologicalLineArrangements.BadRightSweep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Projective/TopologicalLineArrangements/BadRightSweep.lean) · 12 public theorems · 18 definitions · 1,128 lines

Given `P : BadLinePair hL₂` (normalized crosscut and wiring-diagram data for two distinct BAD lines $L_1 \ne L_2$ with $t_2 = 2$ and $a_2 = 0$ meeting at an ordinary vertex $q$ in a finite non-near-pencil crossing pseudoline arrangement of size $\ge 8$), this module defines the 1-based compressed ranks on the interior wires `P.D = {3, ..., n - 3}` and extracts the right half-plane sweep witness `HR : HalfPlaneSweep P.D P.yMax P.sMax P.y P.s P.y1 P.s1`:

- `BadLinePair.D`: the subtype of interior wires `3 ≤ k ≤ n - 3` (`|P.D| = n - 5 ≥ 2`).
- `BadLinePair.yMax`, `BadLinePair.sMax`, `BadLinePair.y`, `BadLinePair.s`: counts of distinct crossing-time and crosscut-angle groups on `P.D` and the corresponding 1-based order-preserving rank functions (`1 ≤ y d ≤ yMax` and `1 ≤ s d ≤ sMax`).
- `BadLinePair.y1`, `BadLinePair.s1`: unique singleton `y`- and `s`-ranks on `P.D`, using `0` as an out-of-range sentinel strictly below `[1, P.yMax]` / `[1, P.sMax]` whenever no singleton fiber exists (in which case `HalfPlaneSweep.hy1_uniq` / `hs1_uniq` holds vacuously).
- `BadLinePair.slot_0_mono`, `BadLinePair.slot_0_of_inEvent`: monotonicity and crossing-step slot formulas for wire `0` ($L_1$).
- `BadLinePair.buildRightSweep`: constructs `HR` on the high-slot side of wire `0` by restricting `P.S.W` to right-half-plane events (strictly below wire `0`) and compressing them in reverse chronological order via `PaperLib.Geometry.HyperplaneArrangement.Pseudoline.WiringEvolution`.

**Main definitions**

- `PaperLib.LineArrangement.BadLinePair.D`: interior wires `3, ..., n - 3`.
- `PaperLib.LineArrangement.BadLinePair.yMax`, `PaperLib.LineArrangement.BadLinePair.sMax`: numbers of distinct `y`- and `s`-rank groups on `P.D`.
- `PaperLib.LineArrangement.BadLinePair.y`, `PaperLib.LineArrangement.BadLinePair.s`: 1-based compressed `y`- and `s`-ranks on `P.D`.
- `PaperLib.LineArrangement.BadLinePair.y1`, `PaperLib.LineArrangement.BadLinePair.s1`: unique singleton `y`- and `s`-ranks (with `0`-sentinel when no singleton exists).
- `PaperLib.LineArrangement.BadLinePair.buildRightSweep`: constructs the right half-plane sweep `HR` from `BadLinePair`.

**Main results**

- `PaperLib.LineArrangement.BadLinePair.hy_bounds`, `PaperLib.LineArrangement.BadLinePair.hs_bounds`: rank range bounds `[1, yMax]` / `[1, sMax]`.
- `PaperLib.LineArrangement.BadLinePair.hy_lt_iff`, `PaperLib.LineArrangement.BadLinePair.hs_lt_iff`: order preservation of `y` and `s`.
- `PaperLib.LineArrangement.BadLinePair.hy1_uniq`, `PaperLib.LineArrangement.BadLinePair.hs1_uniq`: uniqueness of singleton `y`- and `s`-ranks (`y1` and `s1`).
- `PaperLib.LineArrangement.BadLinePair.hy1_ne`, `PaperLib.LineArrangement.BadLinePair.hyG_ne`, `PaperLib.LineArrangement.BadLinePair.hs1_ne`, `PaperLib.LineArrangement.BadLinePair.hsG_ne`: attainment of the extremal ranks `1` and `yMax` / `sMax`.
- `PaperLib.LineArrangement.BadLinePair.slot_0_mono`, `PaperLib.LineArrangement.BadLinePair.slot_0_of_inEvent`: slot monotonicity and transitions of wire `0`.

**Sources**: [Csima & Sawyer 1993](https://doi.org/10.1007/bf02189318), *There exist 6n/13 ordinary points*


### Stereographic Reduction of Topological Line Arrangements to Antipodal Crosscut Systems

`PaperLib.Geometry.Projective.TopologicalLineArrangements.CrosscutReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Projective/TopologicalLineArrangements/CrosscutReduction.lean) · 18 public theorems · 7 definitions · 1,055 lines

This module defines planar antipodal crosscut systems inside a Jordan domain in $\mathbb{C}$ and proves that every finite non-pencil topological line arrangement in $\mathbb{P}_{\mathbb{R}}(\mathbb{R}^3)$ is incidence-isomorphic to an antipodal crosscut system:

1. **Antipodal crosscut systems (`PaperLib.LineArrangement.AntipodalCrosscut`)**: A Jordan curve $C \subseteq \mathbb{C}$ parameterized by $S^1 \simeq_t C$, together with $n \ge 2$ injective crosscuts joining antipodal parameter points $\exp(i\theta_j)$ and $-\exp(i\theta_j)$ ($\theta_j \in (0, \pi)$) through $\mathrm{Int}(C)$ that meet pairwise uniquely inside $\mathrm{Int}(C)$ when $\theta_j \neq \theta_k$ and are internally disjoint when $\theta_j = \theta_k$.
2. **Stereographic reduction**: Using the antipodal spherical lift and hemisphere decomposition from `PseudolineLift`, every finite non-pencil topological line arrangement $\mathcal{A}$ in $\mathbb{P}_{\mathbb{R}}(\mathbb{R}^3)$ with $|\mathcal{A}| \ge 2$ is incidence-isomorphic to an `AntipodalCrosscut n` with $n + 1 = |\mathcal{A}|$.

**Main definitions**

- `PaperLib.LineArrangement.AntipodalCrosscut`: planar carrier for an antipodal crosscut arrangement inside a Jordan curve in $\mathbb{C}$, together with `affineVertices`, `VertexIndex`, and `MemVertex`.

**Main results**

- `PaperLib.LineArrangement.exists_antipodalCrosscut_of_isTopologicalLineArrangement`: incidence reduction of finite non-pencil topological line arrangements in $\mathbb{P}_{\mathbb{R}}(\mathbb{R}^3)$ to `AntipodalCrosscut`.

**Sources**: [Björner, Las Vergnas, Sturmfels et al. 1999](https://doi.org/10.1017/cbo9780511586507), *Oriented Matroids*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Grünbaum 1972](https://doi.org/10.1090/cbms/010), *Arrangements and Spreads*; [Goodman 1980](https://doi.org/10.1016/0012-365x(80)90096-5), *Proof of a conjecture of Burr, Grünbaum, and Sloane*


### Sweeping Antipodal Crosscut Systems to Projective Wiring Diagrams

`PaperLib.Geometry.Projective.TopologicalLineArrangements.CrosscutSweep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Projective/TopologicalLineArrangements/CrosscutSweep.lean) · 3 public theorems · 13 definitions · 1,289 lines

This module proves that every planar antipodal crosscut system (`AntipodalCrosscut n`) admits an incidence-isomorphic projective wiring diagram (`WiringDiagram n`), and deduces that every finite non-pencil topological line arrangement in $\mathbb{P}_{\mathbb{R}}(\mathbb{R}^3)$ with at least two lines is combinatorially isomorphic to `W.arrangement` for some `W : WiringDiagram n`.

**Main results**

- `PaperLib.LineArrangement.AntipodalCrosscut.exists_wiringDiagram`: every antipodal crosscut system admits an incidence-isomorphic projective wiring diagram.
- `PaperLib.LineArrangement.exists_wiringDiagram_of_isTopologicalLineArrangement`: every finite non-pencil topological line arrangement in $\mathbb{P}_{\mathbb{R}}(\mathbb{R}^3)$ with at least two lines is combinatorially isomorphic to the realized arrangement of a wiring diagram.

**Sources**: [Björner, Las Vergnas, Sturmfels et al. 1999](https://doi.org/10.1017/cbo9780511586507), *Oriented Matroids*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Goodman 1980](https://doi.org/10.1016/0012-365x(80)90096-5), *Proof of a conjecture of Burr, Grünbaum, and Sloane*; [Grünbaum 1972](https://doi.org/10.1090/cbms/010), *Arrangements and Spreads*


### Csima–Sawyer Discharging Argument and Full Proof

`PaperLib.Geometry.Projective.TopologicalLineArrangements.CsimaSawyerDischarging` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Projective/TopologicalLineArrangements/CsimaSawyerDischarging.lean) · 3 public theorems · 0 definitions · 254 lines

This module completes the unconditional proof of the Csima–Sawyer inequality $6 |\mathcal{A}| \le 13\, t_2(\mathcal{A})$ for every finite non-pencil crossing pseudoline arrangement $\mathcal{A}$ not combinatorially isomorphic to the $7$-line Kelly–Moser configuration `LineArrangement.kellyMoserArrangement`, under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Public declarations** (extracted from source; the module docstring lists none)

`csima_sawyer_of_eight_le_not_nearPencil`, `csima_sawyer_projPlane`, `csima_sawyer_crossing_pseudoline_bound_proof`

**Sources**: [Csima & Sawyer 1993](https://doi.org/10.1007/bf02189318), *There exist 6n/13 ordinary points*; [Kelly & Moser 1958](https://doi.org/10.4153/cjm-1958-024-6), *On the Number of Ordinary Lines Determined by n Points*


### Combinatorial Half-Plane Sweeps and Exclusion of Adjacent Bad Lines

`PaperLib.Geometry.Projective.TopologicalLineArrangements.HalfPlaneSweep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Projective/TopologicalLineArrangements/HalfPlaneSweep.lean) · 11 public theorems · 10 definitions · 1,221 lines

This module formalizes an abstract combinatorial half-plane sweep (`PaperLib.LineArrangement.HalfPlaneSweep`) modeling the crossings of a family of pseudolines `D` together with two bounding lines `topA` and `botC` in one open half-plane bounded by two adjacent crossing lines $L_1, L_2$ that each carry $t_2 = 2$ ordinary vertices and $a_2 = 0$ ordinary-apex triangles.

**Main declarations**

- `PaperLib.LineArrangement.SweepStrand`: strands `topA`, `mid d`, `botC` in a half-plane sweep.
- `PaperLib.LineArrangement.HalfPlaneSweep`: combinatorial half-plane sweep structure with unique singleton $y$- and $s$-groups and no ordinary fresh-at-start or fresh-at-end crossings.
- `PaperLib.LineArrangement.HalfPlaneSweep.clause_I`, `PaperLib.LineArrangement.HalfPlaneSweep.clause_II`, `PaperLib.LineArrangement.HalfPlaneSweep.clause_III`: the three necessary extremal-order clauses.
- `PaperLib.LineArrangement.not_both_halfPlaneSweeps`: impossibility of simultaneous half-plane sweeps on opposite sides (for `s` and `G_s + 1 - s`).

**Sources**: [Csima & Sawyer 1993](https://doi.org/10.1007/bf02189318), *There exist 6n/13 ordinary points*; [Grünbaum 1972](https://doi.org/10.1090/cbms/010), *Arrangements and Spreads*


### Bottom-Boundary and Interior Jordan Apex Triangles

`PaperLib.Geometry.Projective.TopologicalLineArrangements.InteriorApexTriangles` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Projective/TopologicalLineArrangements/InteriorApexTriangles.lean) · 3 public theorems · 1 definitions · 1,029 lines

This module extends `ApexTriangles.lean` with the remaining two topological triangle builders inside an antipodal crosscut realization:

1. `PaperLib.LineArrangement.exists_apexTriangle_boundary_bot`: mirrors `exists_apexTriangle_boundary_top` at the $s = 1$ (lower semicircle) boundary.
2. `PaperLib.LineArrangement.exists_apexTriangle_interior`: constructs an ordinary-apex triangle inside `jordanInside R.C.curve` bounded by three wires `i, j, k` meeting at an ordinary (size-`2`) vertex `t_ij` and two other vertices `t_ik, t_jk` with empty open sides.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_apexTriangle_boundary_bot`, `exists_apexTriangle_interior`

**Sources**: [Csima & Sawyer 1993](https://doi.org/10.1007/bf02189318), *There exist 6n/13 ordinary points*; [Kelly & Moser 1958](https://doi.org/10.4153/cjm-1958-024-6), *On the Number of Ordinary Lines Determined by n Points*


### Combinatorial Surface Surgery for Projective Cellulations

`PaperLib.Geometry.Projective.TopologicalLineArrangements.ProjectiveCellSurgery` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Projective/TopologicalLineArrangements/ProjectiveCellSurgery.lean) · 17 public theorems · 5 definitions · 1,154 lines

This module provides elementary combinatorial surgery operations and invariant formulas on finite polygonal surface models (`TauCeti.SurfaceModel`), including face boundary lists, edge addition, edge subdivision, face splitting at arbitrary corner pairs, combined split-and-subdivide steps, pocket peeling, nested chord peeling, and the subdivided single-face $\mathbb{RP}^2$ cycle.

**Main definitions**

- `PaperLib.LineArrangement.faceSides`, `PaperLib.LineArrangement.faceCorners`: boundary dart and corner-vertex lists of a face.
- `PaperLib.LineArrangement.splitFaceAt`, `PaperLib.LineArrangement.splitAndRotate`, `PaperLib.LineArrangement.splitAndSubdivide`: splitting a face between two arbitrary corner indices, rotating the resulting faces, and subdividing the newly inserted chord.

**Main results**

- `PaperLib.LineArrangement.vertexDegree_addEdge`, `PaperLib.LineArrangement.vertexDegree_subdivide_some`, `PaperLib.LineArrangement.vertexDegree_subdivide_none`: vertex degree updates under graph edge addition and edge subdivision.
- `PaperLib.LineArrangement.eulerChar_splitAndSubdivide`, `PaperLib.LineArrangement.isOrientable_splitAndSubdivide_iff`, `PaperLib.LineArrangement.boundaryDarts_splitAndSubdivide_of_empty`: topological invariance under split-and-subdivide surgery.
- `PaperLib.LineArrangement.peelPocket`, `PaperLib.LineArrangement.peelChords`: inductive chord-peeling lemmas preserving Euler characteristic, non-orientability, closedness, and face-size lower bounds.
- `PaperLib.LineArrangement.baseProjectiveCycle`: subdividing `TauCeti.SurfaceModel.projectivePlane` into a single `2 * m`-gon face with `m` degree-`2` vertices visited twice in cyclic order.

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Björner, Las Vergnas, Sturmfels et al. 1999](https://doi.org/10.1017/cbo9780511586507), *Oriented Matroids*; [Grünbaum 1972](https://doi.org/10.1090/cbms/010), *Arrangements and Spreads*


### Antipodal Jordan-Curve Lifts of Pseudolines on the 2-Sphere

`PaperLib.Geometry.Projective.TopologicalLineArrangements.PseudolineLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Projective/TopologicalLineArrangements/PseudolineLift.lean) · 12 public theorems · 9 definitions · 953 lines

This module establishes the two-sheeted spherical lift of pseudolines in the real projective plane $\mathbb{RP}^2$, together with stereographic projection helpers from the punctured unit 2-sphere $S^2 \setminus \{q\}$ onto $\mathbb{C}$:

1. **Stereographic projection on $S^2$**: Homeomorphism `PaperLib.LineArrangement.sphere2StereoHomeomorph q : ({q}ᶜ : Set S²) ≃ₜ ℂ` and inverse embedding `PaperLib.LineArrangement.sphere2StereoEmb q : ℂ → S²`, together with continuity, injectivity, openness, and round-trip lemmas.
2. **Antipodal Jordan-curve lift on $S^2$**: For every pseudoline $L \subseteq \mathbb{RP}^2$ (`TopologicalSpace.IsPseudoline L`), the double-cover preimage $\pi^{-1}(L) \subseteq S^2$ admits an antipodally equivariant homeomorphism $S^1 \simeq_t \pi^{-1}(L)$, and its spherical complement $S^2 \setminus \pi^{-1}(L)$ splits into two disjoint antipodal open connected hemispheres $H^+$ and $H^- = -H^+$.
3. **Hemisphere identification under stereographic projection**: For any puncture point $q_0 \in H^-$, the Jordan interior of the stereographic image of $\pi^{-1}(L)$ coincides with the preimage of $H^+$ under `sphere2StereoEmb q₀`.

**Main definitions**

- `PaperLib.LineArrangement.sphere2StereoHomeomorph`, `PaperLib.LineArrangement.sphere2StereoEmb`: stereographic homeomorphism `({q}ᶜ : Set S²) ≃ₜ ℂ` and inverse embedding `ℂ → S²`.

**Main results**

- `PaperLib.LineArrangement.exists_antipodal_homeomorph_circle_preimage_of_isPseudoline`: antipodally equivariant homeomorphism `Circle ≃ₜ ↥(TauCeti.RealProjectiveSpace.mk 2 ⁻¹' L)` for any pseudoline `L` in $\mathbb{RP}^2$.
- `PaperLib.LineArrangement.exists_antipodal_hemispheres_of_isPseudoline`: decomposition of the complement of `TauCeti.RealProjectiveSpace.mk 2 ⁻¹' L` in $S^2$ into two disjoint antipodal open connected hemispheres.
- `PaperLib.LineArrangement.jordanInside_sphere2StereoEmb_eq_hemisphere`: identification of the Jordan interior of `sphere2StereoEmb q₀ ⁻¹' (mk 2 ⁻¹' L)` with `sphere2StereoEmb q₀ ⁻¹' Hpos`.

**Sources**: [Björner, Las Vergnas, Sturmfels et al. 1999](https://doi.org/10.1017/cbo9780511586507), *Oriented Matroids*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic Topology*; [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*; [Grünbaum 1972](https://doi.org/10.1090/cbms/010), *Arrangements and Spreads*


### Sweep-Endpoint Ordering and Semicircle Apex-Triangle Bounds

`PaperLib.Geometry.Projective.TopologicalLineArrangements.SemicircleBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Projective/TopologicalLineArrangements/SemicircleBounds.lean) · 14 public theorems · 0 definitions · 643 lines

This module proves the Kelly–Moser / Csima–Sawyer semicircle lower bounds on the number of ordinary-apex triangles incident to a pseudoline `L₀` in a crossing pseudoline arrangement:

1. Strictly interior wires at the first event (`t = 0`) or last event (`t = numEvents - 1`) of a `SweepWitness` correspond to unique angles and hence ordinary vertices on `L₀`.
2. `PaperLib.LineArrangement.three_le_apexTriangleCount_of_ordinaryCountOn_eq_zero`: $t_2(L_0) = 0 \implies a_2(L_0) \ge 3$.
3. `PaperLib.LineArrangement.two_le_apexTriangleCount_of_ordinaryCountOn_eq_one`: $t_2(L_0) = 1 \implies a_2(L_0) \ge 2$.

**Public declarations** (extracted from source; the module docstring lists none)

`three_le_apexTriangleCount_of_ordinaryCountOn_eq_zero`, `two_le_apexTriangleCount_of_ordinaryCountOn_eq_one`

**Sources**: [Csima & Sawyer 1993](https://doi.org/10.1007/bf02189318), *There exist 6n/13 ordinary points*; [Kelly & Moser 1958](https://doi.org/10.4153/cjm-1958-024-6), *On the Number of Ordinary Lines Determined by n Points*


### Small-Cardinality and Near-Pencil Cases of the Csima–Sawyer Theorem

`PaperLib.Geometry.Projective.TopologicalLineArrangements.SmallCases` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Projective/TopologicalLineArrangements/SmallCases.lean) · 6 public theorems · 2 definitions · 929 lines

This module proves the Csima–Sawyer inequality $6 |\mathcal{A}| \le 13\, t_2(\mathcal{A})$ under standard Lean axioms for finite non-pencil topological line arrangements $\mathcal{A}$ in $\mathbb{P}_{\mathbb{R}}(\mathbb{R}^3)$ in three regimes:

1. $|\mathcal{A}| \le 6$ (directly from Melchior's inequality $t_2(\mathcal{A}) \ge 3$);
2. near-pencil arrangements ($\exists p \in \mathrm{vertices}(\mathcal{A}), \mathrm{mult}_{\mathcal{A}}(p) = |\mathcal{A}| - 1$);
3. $|\mathcal{A}| = 7$ not combinatorially isomorphic to `LineArrangement.kellyMoserArrangement`, via Melchior's sharpness rigidity (`t_2 = 3` forces every vertex to have multiplicity `2` or `3`) and combinatorial uniqueness of the $7$-line configuration with $t_2 = 3, t_3 = 6$.

**Main declarations**

- `PaperLib.LineArrangement.three_le_pointCountOfMultiplicity_two_of_isTopologicalLineArrangement`: Melchior's lower bound $3 \le t_2(\mathcal{A})$ for every finite non-pencil topological line arrangement in $\mathbb{P}_{\mathbb{R}}(\mathbb{R}^3)$.
- `PaperLib.LineArrangement.csima_sawyer_of_ncard_le_six`: Csima–Sawyer bound for $|\mathcal{A}| \le 6$.
- `PaperLib.LineArrangement.csima_sawyer_of_nearPencil`: Csima–Sawyer bound for near-pencil line arrangements.
- `PaperLib.LineArrangement.isCombIso_kellyMoserArrangement_of_ncard_seven_t2_three`: combinatorial uniqueness of the $7$-line Kelly–Moser configuration.
- `PaperLib.LineArrangement.csima_sawyer_of_ncard_eq_seven`: Csima–Sawyer bound for $|\mathcal{A}| = 7$ excluding `LineArrangement.kellyMoserArrangement`.

**Sources**: [Csima & Sawyer 1993](https://doi.org/10.1007/bf02189318), *There exist 6n/13 ordinary points*; [Kelly & Moser 1958](https://doi.org/10.4153/cjm-1958-024-6), *On the Number of Ordinary Lines Determined by n Points*


### Projective Cellulations of Wiring Diagrams

`PaperLib.Geometry.Projective.TopologicalLineArrangements.WiringCellulation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Projective/TopologicalLineArrangements/WiringCellulation.lean) · 2 public theorems · 5 definitions · 1,424 lines

This module proves that projective cellulations of topological line arrangements are invariant under combinatorial isomorphism, and constructs an explicit polygonal surface cellulation of $\mathbb{RP}^2$ realizing any projective wiring diagram `LineArrangement.WiringDiagram n` by an elementary combinatorial sweep using `PaperLib.LineArrangement.baseProjectiveCycle`, `PaperLib.LineArrangement.splitAndSubdivide`, `PaperLib.LineArrangement.peelPocket`, and `PaperLib.LineArrangement.peelChords`.

**Main results**

- `PaperLib.LineArrangement.hasProjectiveCellulation_of_isCombIso`: transfer of projective cellulations across combinatorial isomorphisms of topological line arrangements.
- `PaperLib.LineArrangement.exists_hasProjectiveCellulation_of_wiringDiagram`: existence of a projective arrangement cellulation `S : TauCeti.SurfaceModel.{0, 0, 0}` for `W.arrangement`.

**Sources**: [Björner, Las Vergnas, Sturmfels et al. 1999](https://doi.org/10.1017/cbo9780511586507), *Oriented Matroids*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Goodman 1980](https://doi.org/10.1016/0012-365x(80)90096-5), *Proof of a conjecture of Burr, Grünbaum, and Sloane*; [Grünbaum 1972](https://doi.org/10.1090/cbms/010), *Arrangements and Spreads*


