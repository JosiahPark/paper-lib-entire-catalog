# Geometric Structures

Area `PaperLib.Geometry.GeometricStructures` of DeepMind's PaperLib: 7 modules, 255 public theorems, 77 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineStructures` | 11 | `(G, X)`-Structures and Invariant Affine Structures on `S¹` |
| `ConfocalQuadric/Basic` | 76 | Complex Quadric Hypersurfaces, Polarity, and Confocal Families |
| `ConfocalQuadric/Stereographic` | 44 | Complexified Stereographic Projection, Cayley Absolute, and Reflections |
| `ProlongedSymbol` | 32 | Jet-Projection Epimorphism Criteria and Prolonged-Symbol Exactness |
| `Pseudogroups` | 7 | Pseudogroups and Failure of the Unique Extension Property |
| `QuadricProjective` | 18 | Projectivized Quadric Hypersurfaces and Complex Projective Space |
| `SpencerDelta` | 67 | Spencer $\delta$-Sequences, Algebraic Curvature Spaces, and Planar Ricci Contraction |

### `(G, X)`-Structures and Invariant Affine Structures on `S¹`

`PaperLib.Geometry.GeometricStructures.AffineStructures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/GeometricStructures/AffineStructures.lean) · 11 public theorems · 3 definitions · 629 lines

This module develops foundational results on radiant vector fields, `(G, X)`-manifolds, and invariant affine structures on the circle following W. M. Goldman, *Geometric Structures on Manifolds* (AMS GSM 227, 2022), Chapters 5–6:

- **Euler's radiant vector field and homogeneous functions**: the coordinate-free radiant derivative `Manifold.radDeriv f x = fderiv ℝ f x x` on any real normed space `E`, its coordinate formula `∑ i, x i * ∂_i f(x)` on `Fin n → ℝ` (`Manifold.radDeriv_pi_eq_sum`), and Euler's homogeneous function theorem `Manifold.euler_homogeneous_iff`.
- **`(G, X)`-manifold invariant open subsets**: for a `(G, X)`-manifold with covering map `proj : M_tilde → M`, transitive deck group `π`, developing map `dev : M_tilde → X`, holonomy `h : π →* G`, and `h.range`-invariant open set `Ω ⊆ X`, the subset `M_Ω = proj '' (dev ⁻¹' Ω)` is open in `M`, satisfies `proj ⁻¹' M_Ω = dev ⁻¹' Ω` (hence matching connected components), and is independent of the choice of developing pair and covering isomorphism (`Manifold.gx_manifold_invariant_open_subset`).
- **Classification of invariant affine structures on `S¹`**: we define affine developing maps (`Manifold.IsAffineDevelopingMapCircle`) and `S¹`-invariant affine developing maps (`Manifold.IsInvariantAffineDevelopingMapCircle`) with respect to the universal cover `Circle.exp : ℝ → Circle`, and prove the complete classification theorem `Manifold.isInvariantAffineDevelopingMapCircle_iff`: a smooth developing map defines an `S¹`-invariant affine structure on `S¹` if and only if it is affine-equivalent to either `θ ↦ θ` or `θ ↦ exp(c θ)` (`c ≠ 0`). We deduce `Manifold.invariant_affine_structures_on_circle` and exhibit `θ ↦ 2 θ + sin θ` as a non-invariant affine developing map on `S¹` (`Manifold.exists_affineDevelopingMapCircle_not_invariant`).

**Main declarations**

- `Manifold.radDeriv`, `Manifold.radDeriv_pi_eq_sum`, `Manifold.euler_homogeneous_iff`
- `Manifold.gx_manifold_invariant_open_subset`
- `Manifold.IsAffineDevelopingMapCircle`, `Manifold.IsInvariantAffineDevelopingMapCircle`, `Manifold.isInvariantAffineDevelopingMapCircle_iff`, `Manifold.invariant_affine_structures_on_circle`, `Manifold.exists_affineDevelopingMapCircle_not_invariant`

**Sources**: [Goldman 2022](https://doi.org/10.1090/gsm/227), *Geometric Structures on Manifolds*; [Kobayashi 1972](https://doi.org/10.1007/978-3-642-61981-6), *Transformation Groups in Differential Geometry*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Complex Quadric Hypersurfaces, Polarity, and Confocal Families

`PaperLib.Geometry.GeometricStructures.ConfocalQuadric.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/GeometricStructures/ConfocalQuadric/Basic.lean) · 76 public theorems · 18 definitions · 1,009 lines

Flags: 1 formalization caveat

This module develops the affine and projective algebra of complex quadric hypersurfaces, polarity and nonsingularity criteria, orthogonal equivariance, confocal and dual confocal families, Darboux– Chasles tangent orthogonality, and Ivory's theorem:

1. **Complex quadrics and projective homogenization (`Geometry.ComplexQuadric`)**: symmetric quadratic-form, linear, and constant data (`quadPart`, `linPart`, `constPart`), affine evaluation (`ComplexQuadric.eval`), block-bordered homogenization (`ComplexQuadric.homogMatrix`), degree-2 homogeneous polynomial (`ComplexQuadric.homogPoly`), projective and affine loci (`ComplexQuadric.projLocus`, `ComplexQuadric.affineLocus`), chart compatibility via `TauCeti.dehomogenize` and `TauCeti.complexProjectiveZeroLocus`, and the complex unit sphere `ComplexQuadric.unitSphere`.
2. **Tangent hyperplanes and polarity**: symmetric polar pairing (`ComplexQuadric.polarEval`), polar normal (`ComplexQuadric.polarLinear`) and constant (`ComplexQuadric.polarConst`), affine tangent hyperplane (`ComplexQuadric.tangentHyperplane`), quadratic Taylor expansion, and the nonsingularity criterion (`ComplexQuadric.polarLinear_ne_zero_of_det_ne_zero`).
3. **Complex orthogonal action, confocal family, and Ivory's theorem**: action of `Matrix.orthogonalGroup (Fin n) ℂ` on quadrics (`ComplexQuadric.orthAct`), confocal and dual confocal pencils (`ComplexQuadric.confocal`, `ComplexQuadric.diagConfocal`, `ComplexQuadric.dualConfocal`), resolvent identity (`Geometry.confocal_resolvent`), confocal tangent orthogonality (`Geometry.confocal_orthogonal_of_mem_inter`), tangential polarity (`Geometry.polarLinear_confocal_mem_dualConfocal_iff`), and Ivory's theorem both in general commuting-square-root matrix form (`Geometry.ivory_theorem`) and diagonal complex form (`Geometry.diagIvory_theorem`, `Geometry.exists_diagIvory_isometry`).

**Main declarations**

- `Geometry.ComplexQuadric`, `Geometry.ComplexQuadric.eval`, `Geometry.ComplexQuadric.homogMatrix`, `Geometry.ComplexQuadric.homogPoly`, `Geometry.ComplexQuadric.projLocus`, `Geometry.ComplexQuadric.affineLocus`, `Geometry.ComplexQuadric.unitSphere`
- `Geometry.ComplexQuadric.polarEval`, `Geometry.ComplexQuadric.polarLinear`, `Geometry.ComplexQuadric.polarConst`, `Geometry.ComplexQuadric.tangentHyperplane`, `Geometry.ComplexQuadric.polarLinear_ne_zero_of_det_ne_zero`
- `Geometry.ComplexQuadric.orthAct`, `Geometry.ComplexQuadric.confocal`, `Geometry.ComplexQuadric.diagConfocal`, `Geometry.ComplexQuadric.dualConfocal`, `Geometry.ivoryMatrix`, `Geometry.ivoryMap`, `Geometry.diagIvoryMap`, `Geometry.confocal_resolvent`, `Geometry.confocal_orthogonal_of_mem_inter`, `Geometry.ivory_theorem`, `Geometry.diagIvory_theorem`, `Geometry.exists_diagIvory_isometry`

**Sources**: [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*; [Berger 1987](https://doi.org/10.1007/978-3-540-93816-3), *Geometry II*; [Goldman 2022](https://doi.org/10.1090/gsm/227), *Geometric Structures on Manifolds*


### Complexified Stereographic Projection, Cayley Absolute, and Reflections

`PaperLib.Geometry.GeometricStructures.ConfocalQuadric.Stereographic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/GeometricStructures/ConfocalQuadric/Stereographic.lean) · 44 public theorems · 11 definitions · 796 lines

Flags: 1 formalization caveat

This module constructs the complexified stereographic compactification onto the complex projective unit sphere, characterizes its boundary at infinity via the Cayley absolute, develops complex Householder reflections via `TauCeti.oneSubVecMulVecGL`, shows equivariance under orthogonal transformations and complex unit-sphere inversion, and provides non-vacuity and sharpness witnesses:

1. **Stereographic compactification and Cayley absolute**: homogeneous and affine stereographic maps (`Geometry.stereoSphereHomog`, `Geometry.stereoSphere`, `Geometry.stereoSphereProj`), bijection onto `(ComplexQuadric.unitSphere (n + 1)).projLocus ∩ Geometry.stereoChart n` (`Geometry.range_stereoSphereProj`), and identification of the boundary at infinity as the cone with vertex `Geometry.northPoleProj n` over `Geometry.cayleyAbsolute n` (`Geometry.mem_projLocus_unitSphere_compl_stereoChart_iff`).
2. **Conformal reflections and equivariance**: complex Householder reflections (`Geometry.householderGL`) built from `TauCeti.oneSubVecMulVecGL`, orthogonal extensions `Geometry.liftOrthogonal` preserving the projective unit sphere, and complex unit-sphere inversion `Geometry.sphereInversion` lifting to the projective orthogonal reflection `Geometry.sphereInvMatrix` (`Geometry.stereoSphereProj_sphereInversion`).
3. **Non-vacuity and sharpness witnesses**: concrete confocal conic intersection and Ivory witness on `ℂ²`, stereographic witness, classification of `cayleyAbsolute 2` as `{[1 : i], [1 : -i]}`, and a singular quadric witness showing sharpness of the nonsingularity determinant hypothesis.

**Main declarations**

- `Geometry.stereoSphereHomog`, `Geometry.stereoSphere`, `Geometry.stereoSphereProj`, `Geometry.stereoChart`, `Geometry.stereoSphereInv`, `Geometry.northPoleProj`, `Geometry.cayleyAbsolute`, `Geometry.householderGL`, `Geometry.liftOrthogonal`, `Geometry.sphereInversion`, `Geometry.sphereInvMatrix`
- `Geometry.stereoSphereProj_mem_unitSphere`, `Geometry.stereoSphereProj_mem_stereoChart`, `Geometry.stereoSphere_mem_unitSphere_affine`, `Geometry.stereoSphereInv_stereoSphereHomog`, `Geometry.stereoSphereProj_injective`, `Geometry.range_stereoSphereProj`, `Geometry.mem_projLocus_unitSphere_compl_stereoChart_iff`
- `Geometry.householderGL_mem_orthogonalGroup`, `Geometry.householderGL_det`, `Geometry.householderGL_sq`, `Geometry.householderGL_mulVec`, `Geometry.liftOrthogonal_mem_orthogonalGroup`, `Geometry.liftOrthogonal_mulVec_stereoSphereHomog`, `Geometry.liftOrthogonal_preserves_unitSphere`, `Geometry.stereoSphereProj_sphereInversion`, `Geometry.sphereInvMatrix_mem_orthogonalGroup`, `Geometry.sphereInvMatrix_eq_householder`
- `Geometry.exists_confocal_intersection_and_ivory_witness`, `Geometry.exists_stereoSphere_witness`, `Geometry.cayleyAbsolute_fin_two`, `Geometry.exists_mem_cayleyAbsolute_fin_two`, `Geometry.exists_singular_quadric_witness`

**Sources**: [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*; [Berger 1987](https://doi.org/10.1007/978-3-540-93816-3), *Geometry II*; [Goldman 2022](https://doi.org/10.1090/gsm/227), *Geometric Structures on Manifolds*


### Jet-Projection Epimorphism Criteria and Prolonged-Symbol Exactness

`PaperLib.Geometry.GeometricStructures.ProlongedSymbol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/GeometricStructures/ProlongedSymbol.lean) · 32 public theorems · 9 definitions · 586 lines

Jet-projection epimorphism criteria, first and second prolongations of first-order linear PDE symbols, the prolonged snake-lemma second compatibility isomorphism in dimension 2, and the planar Euclidean Killing symbol benchmark following D. C. Spencer, *Bull. Amer. Math. Soc.* 75 (1969), 179–239, H. Goldschmidt, *Ann. of Math.* 86 (1967), 246–270, and J.-F. Pommaret, *Systems of Partial Differential Equations and Lie Pseudogroups* (Gordon and Breach, 1978).

**Main declarations**

- `LinearMap.ker_le_ker_of_comp_eq`, `LinearMap.jetKerRestrict`, `LinearMap.jetKerRestrictKerEquiv`, `LinearMap.jetProjection_surjective_iff`: jet-projection epimorphism criterion over arbitrary rings.
- `LinearMap.prolongSymbol2`, `LinearMap.prolongSymbol3`, `LinearMap.ker_prolongSymbol3_eq_bot_of_ker_prolongSymbol2_eq_bot`, `LinearMap.surjective_of_ker_prolongSymbol2_eq_bot`, `LinearMap.prolongSymbol2Equiv`, `LinearMap.covSymTwoToMultilinearEquiv`, `LinearMap.prolongSymbol3SnakeMap`, `LinearMap.prolongSymbol3CokerEquiv`, `LinearMap.finrank_quotient_prolongSymbol3`, `LinearMap.finrank_quotient_prolongSymbol3_eq_one`: prolonged symbols and second compatibility.
- `LinearMap.planarKillingSymbol`, `LinearMap.mem_ker_planarKillingSymbol_iff`, `LinearMap.mem_ker_planarKillingSymbol_iff_mem_so`, `LinearMap.finrank_ker_planarKillingSymbol`, `LinearMap.ker_prolongSymbol2_planarKillingSymbol`, `LinearMap.surjective_planarKillingSymbol`, `LinearMap.finrank_quotient_prolongSymbol3_planarKillingSymbol`: planar Euclidean Killing benchmark with 1-dimensional kernel $\mathfrak{so}(2)$.

**Sources**: [Kobayashi 1972](https://doi.org/10.1007/978-3-642-61981-6), *Transformation Groups in Differential Geometry*; [Goldman 2022](https://doi.org/10.1090/gsm/227), *Geometric Structures on Manifolds*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Spencer 1969](https://doi.org/10.1090/s0002-9904-1969-12129-4), *Overdetermined systems of linear partial differential equations*


### Pseudogroups and Failure of the Unique Extension Property

`PaperLib.Geometry.GeometricStructures.Pseudogroups` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/GeometricStructures/Pseudogroups.lean) · 7 public theorems · 12 definitions · 1,068 lines

This module formalizes pseudogroups of local homeomorphisms, the global extension property, and quasianalyticity following W. M. Goldman, *Geometric Structures on Manifolds* (AMS GSM 227, 2022), Chapter 5, and S. Kobayashi, *Transformation Groups in Differential Geometry* (Springer, 1972):

- **Pseudogroups**: `Manifold.Pseudogroup X` packages a collection of `OpenPartialHomeomorph X X` closed under the identity, inversion, composition, open restriction, and local gluing (sheaf condition).
- **Global extension and quasianalyticity**: `Manifold.Pseudogroup.HasGlobalExtensionProperty` and `Manifold.Pseudogroup.IsQuasianalytic`.
- **Positive witness**: the locally constant translation pseudogroup `Manifold.translationPseudogroup` satisfies both the global extension property and quasianalyticity (`Manifold.translationPseudogroup_hasGlobalExtension_and_isQuasianalytic`).
- **Negative theorems**: the `C^r` local diffeomorphism (`n ≥ 1`), local biholomorphism (`n ≥ 1`), volume-preserving (`n ≥ 2`), and symplectic (`2m ≥ 2`) pseudogroups all fail the global extension property (`Manifold.pseudogroups_not_hasGlobalExtensionProperty`), and smooth local diffeomorphisms (`n ≥ 1`) also fail quasianalyticity (`Manifold.not_isQuasianalytic_diffPseudogroup`).

**Main declarations**

- `Manifold.Pseudogroup`, `Manifold.Pseudogroup.HasGlobalExtensionProperty`, `Manifold.Pseudogroup.IsQuasianalytic`
- `Manifold.translationPseudogroup`, `Manifold.diffPseudogroup`, `Manifold.biholomorphicPseudogroup`, `Manifold.volumePreservingPseudogroup`, `Manifold.symplecticPseudogroup`
- `Manifold.translationPseudogroup_hasGlobalExtension_and_isQuasianalytic`, `Manifold.pseudogroups_not_hasGlobalExtensionProperty`, `Manifold.not_isQuasianalytic_diffPseudogroup`

**Sources**: [Goldman 2022](https://doi.org/10.1090/gsm/227), *Geometric Structures on Manifolds*; [Kobayashi 1972](https://doi.org/10.1007/978-3-642-61981-6), *Transformation Groups in Differential Geometry*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Projectivized Quadric Hypersurfaces and Complex Projective Space

`PaperLib.Geometry.GeometricStructures.QuadricProjective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/GeometricStructures/QuadricProjective.lean) · 18 public theorems · 9 definitions · 1,118 lines

Flags: 1 formalization caveat

This module develops two foundational geometric constructions in projective geometry following W. M. Goldman, *Geometric Structures on Manifolds* (AMS GSM 227, 2022), Chapter 2:

- **Projectivized quadric hypersurfaces**: for a nondegenerate real symmetric bilinear form `B` of signature `(p, q)` on a real finite-dimensional topological vector space `W`, the projectivized level sets `Projectivization.quadricNeg B`, `Projectivization.quadricNull B`, and `Projectivization.quadricPos B` partition `ℙ ℝ W` into three pairwise disjoint subsets (`Projectivization.projectivized_quadric_hypersurfaces`). In the definite cases (`p = 0` or `q = 0`) two strata are empty; in the indefinite case (`0 < p ∧ 0 < q`), `ℙ(Q⁻)` and `ℙ(Q⁺)` are nonempty and connected, while the null quadric `ℙ(Q⁰)` is nonempty, connected whenever `¬(p = 1 ∧ q = 1)`, homeomorphic to `(S^{p-1} × S^{q-1}) / {±1}` when `1 < p ∧ 1 < q`, and homeomorphic to `S^{q-1}` when `p = 1`. We also record the sharp `(1, 1)` witness showing that `ℙ(Q⁰)` is disconnected in signature `(1, 1)` (`Projectivization.not_isConnected_quadricNull_one_one`).
- **Complex projective space**: we construct the canonical homeomorphism `Projectivization.homeomorphComplexProjectiveSpace` identifying the algebraic projectivization `ℙ ℂ (EuclideanSpace ℂ (Fin (d + 1)))` with the circle-quotient model `TauCeti.ComplexProjectiveSpace d = S^{2d+1} / S¹`, the explicit Hopf homeomorphism `Projectivization.cp1HomeomorphSphereTwo : ℙ ℂ (EuclideanSpace ℂ (Fin 2)) ≃ₜ S²`, simple connectivity `Projectivization.simplyConnectedSpace_complex`, and the bundled theorem `Projectivization.complexProjectiveSpace_quotient_and_properties` combining the sphere-quotient homeomorphism, the Riemann sphere identification `ℂℙ¹ ≃ₜ S²`, simple connectivity, and the canonical smooth orientable complex manifold structure via `TauCeti.complexManifoldOrientation`.

**Main declarations**

- `Projectivization.quadricNeg`, `Projectivization.quadricNull`, `Projectivization.quadricPos`
- `Projectivization.projectivized_quadric_hypersurfaces`
- `Projectivization.not_isConnected_quadricNull_one_one`
- `Projectivization.homeomorphComplexProjectiveSpace`
- `Projectivization.cp1HomeomorphSphereTwo`
- `Projectivization.simplyConnectedSpace_complex`
- `Projectivization.complexProjectiveSpace_quotient_and_properties`

**Sources**: [Goldman 2022](https://doi.org/10.1090/gsm/227), *Geometric Structures on Manifolds*; [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*; [Berger 1987](https://doi.org/10.1007/978-3-540-93816-3), *Geometry II*


### Spencer $\delta$-Sequences, Algebraic Curvature Spaces, and Planar Ricci Contraction

`PaperLib.Geometry.GeometricStructures.SpencerDelta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/GeometricStructures/SpencerDelta.lean) · 67 public theorems · 15 definitions · 1,150 lines

Low-degree homological algebra of the Spencer $\delta$-complex on multilinear maps, algebraic curvature spaces, and planar Ricci trace contractions following D. C. Spencer, *Bull. Amer. Math. Soc.* 75 (1969), 179–239, H. Goldschmidt, *Ann. of Math.* 86 (1967), 246–270, and J.-F. Pommaret, *Systems of Partial Differential Equations and Lie Pseudogroups* (Gordon and Breach, 1978).

**Main declarations**

- `LinearMap.spencerDelta2`, `LinearMap.ker_spencerDelta2_eq_symmSubmodule`, `LinearMap.exact_subtype_spencerDelta2`, `LinearMap.spencerDelta2_surjective`, `LinearMap.BilinMap.finrank_symmSubmodule`, `LinearMap.BilinMap.finrank_bilinForm_eq_alt_add_symm`, `LinearMap.BilinMap.finrank_bilinForm_spencer_of_finrank_eq_two`: degree-2 Spencer sequence on bilinear forms, splitting bridge, and dimension counts.
- `MultilinearMap.spencerDelta2Vec`, `MultilinearMap.mem_symmetricSubmodule_finTwo_iff`, `MultilinearMap.finrank_symmetricSubmodule_finTwo`: vector-valued degree-2 Spencer sequence.
- `MultilinearMap.covSymTwoSubmodule`, `MultilinearMap.skewTwoCovOneSubmodule`, `MultilinearMap.spencerDelta31`, `MultilinearMap.spencerDelta32`, `MultilinearMap.spencerDelta33`, `MultilinearMap.algCurvatureSubmodule`, `MultilinearMap.finrank_symmetricSubmodule_finThree`, `MultilinearMap.finrank_algCurvatureSubmodule`: degree-3 Spencer complex and algebraic curvature.
- `MultilinearMap.ricciTraceSwap`, `MultilinearMap.skewTwoCovOneEquivBilinForm`, `MultilinearMap.skewTwoCovOneSpencerDecompEquiv`: planar ($n = 2$) Ricci trace contraction.

**Sources**: [Kobayashi 1972](https://doi.org/10.1007/978-3-642-61981-6), *Transformation Groups in Differential Geometry*; [Goldman 2022](https://doi.org/10.1090/gsm/227), *Geometric Structures on Manifolds*; [Spencer 1969](https://doi.org/10.1090/s0002-9904-1969-12129-4), *Overdetermined systems of linear partial differential equations*


