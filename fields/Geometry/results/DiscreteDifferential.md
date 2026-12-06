# Discrete Differential

Area `PaperLib.Geometry.DiscreteDifferential` of DeepMind's PaperLib: 11 modules, 658 public theorems, 174 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DeRhamHodgeCochainInterop/ChainHodgePairing` | 75 | Smooth Singular Chain Integration, De Rham Pairing Cocycles, and Exterior Hodge Star |
| `DiscreteExterior/CircumcentricDual` | 73 | Well-Centered Simplices, Cotangent Dual Edges, and Circumcentric Dual Cells |
| `DiscreteExterior/CochainHodgeLaplacian` | 45 | Simplicial Cochain Complexes, Discrete Hodge Decomposition, and Cotangent Laplacians |
| `DiscreteExterior/CochainOperators` | 92 | Simplicial Cochains, Discrete Exterior Derivatives, and DEC Hodge Laplacians |
| `PiecewiseFlat/ImplicitConstraint` | 29 | Positively 1-Homogeneous Implicit Constraints and Piecewise Flat Witnesses |
| `PiecewiseFlat/RicciFlow` | 72 | Regge Deficit Angles, Conboye–Miller Curvature, and Piecewise Flat Ricci Flow |
| `PiecewiseFlat/TetrahedronMetric` | 115 | Intrinsic Euclidean Tetrahedron Metrics, Dihedral Derivatives, and the 3D Schläfli Identity |
| `WhitneyFormGaussBonnet/BarycentricCochain` | 53 | Smooth Barycentric Coordinates, Iterated 1-Form Wedges, and 2-Complex Euler Double Counting |
| `WhitneyFormGaussBonnet/CotanDirichlet` | 40 | Cotangent Dirichlet Energy, Discrete Harmonic Minimizers, and P1/CR Gradient Equivalence |
| `WhitneyFormGaussBonnet/DescartesGaussBonnet` | 26 | Polyhedral Descartes–Gauss–Bonnet Theorems on 2-Dimensional Simplicial Surfaces |
| `WhitneyFormGaussBonnet/WhitneyForm` | 38 | Whitney Elementary Forms, Biorthogonal Simplicial Periods, and De Rham Cochain Isomorphism |

### Smooth Singular Chain Integration, De Rham Pairing Cocycles, and Exterior Hodge Star

`PaperLib.Geometry.DiscreteDifferential.DeRhamHodgeCochainInterop.ChainHodgePairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteDifferential/DeRhamHodgeCochainInterop/ChainHodgePairing.lean) · 75 public theorems · 18 definitions · 1,326 lines

Interoperability bridge linking `ExteriorCalculus` (`PaperLib.Geometry.ExteriorCalculus.HodgeStar`) with smooth singular chain integration, de Rham cochain maps, and integration cocycles (`TauCeti.Geometry.Manifold.SmoothSingular.{Chains,DeRham}`) on finite-dimensional oriented real inner product spaces `V` modeled via `𝓘(ℝ, V)`.

**Main declarations**

- `PaperLib.Geometry.DeRhamSimplexHodgeInterop.diffFormEquivRoughForm`, `PaperLib.Geometry.DeRhamSimplexHodgeInterop.diffFormToSmoothForm`, `PaperLib.Geometry.DeRhamSimplexHodgeInterop.smoothFormToDiffForm`: canonical transport between `ExteriorCalculus.DiffForm V k`, `TauCeti.RoughForm 𝓘(ℝ, V) V ℝ k`, and `TauCeti.SmoothForm 𝓘(ℝ, V) V ℝ k`, preserving wedges and exterior derivatives.
- `PaperLib.Geometry.DeRhamSimplexHodgeInterop.smoothHodgeStar`, `PaperLib.Geometry.DeRhamSimplexHodgeInterop.smoothInvHodgeStar`: pointwise Hodge star and inverse Hodge star lifted to `TauCeti.SmoothForm 𝓘(ℝ, V) V ℝ k`, together with involutive sign and wedge-Gram identities.
- `PaperLib.Geometry.DeRhamSimplexHodgeInterop.smoothFormIntegration_invFormHodgeStar_adj`: cochain adjointness of `ExteriorCalculus.invFormHodgeStar` and `Orientation.formHodgeStar` under `TauCeti.smoothFormIntegration`.
- `PaperLib.Geometry.DeRhamSimplexHodgeInterop.deRhamIntegration_pullback_naturality_simp`: simplified naturality law for `TauCeti.deRhamIntegration` under smooth pullback `TauCeti.deRhamComplex.map`.
- `PaperLib.Geometry.DeRhamSimplexHodgeInterop.integrationCocycle_hodgeDual_pairing`: compatibility between `TauCeti.integrationCocycle` of Hodge-dual top wedges and pointwise `TauCeti.alternatingFormInner` pairings.
- `PaperLib.Geometry.DeRhamSimplexHodgeInterop.cochainPairingLinear`, `PaperLib.Geometry.DeRhamSimplexHodgeInterop.smoothCochainPairingLinear`, `PaperLib.Geometry.DeRhamSimplexHodgeInterop.formL2Inner_formL2Riesz_cochainPairing`, `PaperLib.Geometry.DeRhamSimplexHodgeInterop.rieszWedgeSolve_cochainPairing`: discrete-to-smooth cochain inner-product compatibility via `ExteriorCalculus.formL2Riesz` and `ExteriorCalculus.rieszWedgeSolve`.

**Sources**: [Whitney 1957](https://doi.org/10.1515/9781400877577), *Geometric Integration Theory*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Dodziuk 1976](https://doi.org/10.2307/2373615), *Finite-Difference Approach to the Hodge Theory of Harmonic Forms*; [Arnold, Falk & Winther 2006](https://doi.org/10.1017/s0962492906210018), *Finite element exterior calculus, homological techniques, and applications*


### Well-Centered Simplices, Cotangent Dual Edges, and Circumcentric Dual Cells

`PaperLib.Geometry.DiscreteDifferential.DiscreteExterior.CircumcentricDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteDifferential/DiscreteExterior/CircumcentricDual.lean) · 73 public theorems · 16 definitions · 1,142 lines

Circumcentric (Voronoi) dual geometry of Euclidean simplices and affinely independent realizations of abstract simplicial complexes, forming the geometric foundation of discrete exterior calculus (DEC).

**Main declarations**

- `PaperLib.Affine.Simplex.IsWellCentered`, `PaperLib.Affine.Simplex.IsStrictlyWellCentered`, `PaperLib.Affine.Simplex.IsStrictlyWellCentered.isWellCentered`, `PaperLib.Affine.Simplex.isWellCentered_zero`, `PaperLib.Affine.Simplex.isStrictlyWellCentered_zero`, `PaperLib.Affine.Simplex.circumcenter_one_eq_midpoint`, `PaperLib.Affine.Simplex.isStrictlyWellCentered_one`, `PaperLib.Affine.Simplex.isWellCentered_one`, `PaperLib.Affine.Simplex.isWellCentered_reindex`, `PaperLib.Affine.Simplex.isStrictlyWellCentered_reindex`.
- `PaperLib.Affine.Simplex.inner_circumcenter_vsub_midpoint_vsub_eq_zero`, `PaperLib.Affine.Simplex.circumcentricDualHalfEdge`, `PaperLib.Affine.Simplex.circumcentricKiteArea`, `PaperLib.Affine.Simplex.IsNonObtuseTriangle`, `PaperLib.Affine.Simplex.IsAcuteTriangle`.
- `PaperLib.Affine.Simplex.circumcenter_eq_midpoint_of_angle_eq_pi_div_two`, `PaperLib.Affine.Simplex.circumcentricDualHalfEdge_eq_zero_of_angle_eq_pi_div_two`, `PaperLib.Affine.Simplex.circumcentricDualHalfEdge_eq_half_dist_mul_cot`, `PaperLib.Affine.Simplex.sum_circumcentricKiteArea_eq_volume`, `PaperLib.Affine.Simplex.isWellCentered_iff_isNonObtuseTriangle`, `PaperLib.Affine.Simplex.isStrictlyWellCentered_iff_isAcuteTriangle`.
- `PaperLib.AbstractSimplicialComplex.faceCircumcenter`, `PaperLib.AbstractSimplicialComplex.faceCircumradius`, `PaperLib.AbstractSimplicialComplex.IsFaceChain`, `PaperLib.AbstractSimplicialComplex.circumcentricDualCell`, `PaperLib.AbstractSimplicialComplex.faceCircumcenter_mem_circumcentricDualCell`, `PaperLib.AbstractSimplicialComplex.faceCircumcenter_singleton`, `PaperLib.AbstractSimplicialComplex.faceCircumcenter_pair`.
- `PaperLib.EuclideanGeometry.equilateralTriangle2D`, `PaperLib.EuclideanGeometry.rightTriangle2D`, `PaperLib.EuclideanGeometry.obtuseTriangle2D`.

**Sources**: [Bobenko & Suris 2008](https://doi.org/10.1090/gsm/098), *Discrete Differential Geometry: Integrable Structure*; [Bobenko, Schröder, Sullivan & Ziegler 2008](https://doi.org/10.1007/978-3-7643-8621-4), *Discrete Differential Geometry*; [Pinkall & Polthier 1993](https://doi.org/10.1080/10586458.1993.10504266), *Computing Discrete Minimal Surfaces and Their Conjugates*; [Arnold, Falk & Winther 2006](https://doi.org/10.1017/s0962492906210018), *Finite element exterior calculus, homological techniques, and applications*


### Simplicial Cochain Complexes, Discrete Hodge Decomposition, and Cotangent Laplacians

`PaperLib.Geometry.DiscreteDifferential.DiscreteExterior.CochainHodgeLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteDifferential/DiscreteExterior/CochainHodgeLaplacian.lean) · 45 public theorems · 23 definitions · 1,469 lines

This module formalizes finite-dimensional Hodge--de Rham theory and the Pinkall--Polthier cotangent-weight Dirichlet energy identity on simplicial meshes (`AbstractSimplicialComplex`):

1. **Discrete exterior cochain complex (`DiscreteExteriorComplex`) and discrete Stokes duality**: bundles an oriented simplicial complex `K : AbstractSimplicialComplex ι` with positive primal/dual Hodge cell volumes `vol : PaperLib.AbstractSimplicialComplex.HodgeVolumes K`, the categorical cochain complex `DiscreteExteriorComplex.toCochainComplex` in `CochainComplex (ModuleCat ℝ) ℕ`, the discrete exterior derivative `d_k`, codifferential `δ_{k+1}`, discrete Hodge Laplacian `discreteHodgeLaplacian`, and `discreteStokes_coboundary` combining chain--cochain Stokes duality with Hodge `L²` adjointness `⟨d_k α, β⟩_{⋆_{k+1}} = ⟨α, δ_{k+1} β⟩_{⋆_k}`.
2. **Finite-dimensional discrete Hodge--Helmholtz orthogonal decomposition and cohomology**: equips `PaperLib.AbstractSimplicialComplex.SimplicialCochain K ℝ k` with the positive-definite `InnerProductSpace ℝ` structure induced by `vol.hodgeInner k` (`HodgeCochainSpace`), characterizes harmonic `k`-cochains `ℋ^k(K) = ker Δ_k = ker d_k ⊓ ker δ_k`, proves pairwise orthogonality of harmonic, exact (`im d_{k-1}`), and coexact (`im δ_{k+1}`) subspaces, establishes the orthogonal direct sum decomposition `C^k(K; ℝ) = ℋ^k(K) ⊕ im d_{k-1} ⊕ im δ_{k+1}` together with unique orthogonal projections, and constructs the canonical linear isomorphism `harmonicLinearEquivHomology` from harmonic `k`-cochains onto simplicial cohomology `(C.toCochainComplex).homology k`.
3. **Pinkall--Polthier cotangent-weight Dirichlet energy and `discreteHodge_orthogonalDecomp_cotangent`**: for an affinely independent Euclidean triangulation `(K, emb)` with non-obtuse triangles `t : K.RealizationCell 2`, defines `cotangentHodgeVolumes` from circumcentric kite areas `A_{t, v}` and circumcentric dual half-edge lengths `h_{t, e} = (1 / 2) |e| cot(γ_{t, e})`, proves dual vertex mass conservation `∑_v |⋆v| = ∑_t Area(t)` and the cotangent edge conductance `w_{uw} = (1 / 2) ∑_{t = [u, w, v]} cot(∠ emb u, emb v, emb w)`, and establishes the Pinkall--Polthier cotangent Dirichlet energy identity `(1 / 2) ∑_t ∑_{{u,w} ⊂ t} cot(γ_{t,{u,w}}) (f u - f w)^2 = ⟪d₀ f, d₀ f⟫₁`, and combines this with the discrete Hodge--Helmholtz decomposition in `discreteHodge_orthogonalDecomp_cotangent`.

**Public declarations** (extracted from source; the module docstring lists none)

`DiscreteExteriorComplex`, `volumes_admissible`, `Cochain`, `extDeriv`, `extDeriv_apply`, `codiff`, `toCochainComplex`, `cohomology`, `HodgeCochainSpace`, `ext`, `toCochain_injective`, `hodgeInner_smul_left`, `innerCore`, `toCochain_zero`, `toCochain_add`, `toCochain_neg`, `toCochain_sub`, `toCochain_smul`, `linearEquiv`, `inner_def`, `dOp`, `deltaOp`, `toCochain_dOp`, `toCochain_deltaOp`, `dOp_comp_dOp`, `deltaOp_comp_deltaOp`, `discreteStokes_coboundary`, `incomingExtDeriv`, `incomingCodiff`, `incomingExtDeriv_zero`, `incomingExtDeriv_succ`, `incomingCodiff_zero`, `incomingCodiff_succ`, `adjoint_incomingExtDeriv`, `dOp_comp_incomingExtDeriv`, `incomingCodiff_comp_deltaOp`, `discreteHodgeLaplacian`, `discreteHodgeLaplacian_zero`, `discreteHodgeLaplacian_succ`, `toCochain_discreteHodgeLaplacian` …

**Sources**: [Bobenko & Suris 2008](https://doi.org/10.1090/gsm/098), *Discrete Differential Geometry: Integrable Structure*; [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic Topology*; [Arnold, Falk & Winther 2006](https://doi.org/10.1017/s0962492906210018), *Finite element exterior calculus, homological techniques, and applications*; [Dodziuk 1976](https://doi.org/10.2307/2373615), *Finite-Difference Approach to the Hodge Theory of Harmonic Forms*; [Pinkall & Polthier 1993](https://doi.org/10.1080/10586458.1993.10504266), *Computing Discrete Minimal Surfaces and Their Conjugates*


### Simplicial Cochains, Discrete Exterior Derivatives, and DEC Hodge Laplacians

`PaperLib.Geometry.DiscreteDifferential.DiscreteExterior.CochainOperators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteDifferential/DiscreteExterior/CochainOperators.lean) · 92 public theorems · 19 definitions · 1,456 lines

This module develops Discrete Exterior Calculus (DEC) cochain operators on abstract simplicial complexes `K : AbstractSimplicialComplex ι`: simplicial `k`-cochains over arbitrary coefficient rings, the alternating discrete exterior derivative `extDeriv` and its duality with ordered simplicial chains (`TauCeti.OrderedSimplicialChain.boundary`), signed coboundary incidence matrices and their transposes, primal/dual Hodge cell-volume pairs (`HodgeVolumes`) under strict positivity and right-triangulation admissibility (`0 ≤ dualVol 1`), diagonal discrete Hodge stars, discrete codifferentials, the DEC Hodge–de Rham Laplacian `decHodgeLaplacian`, the `0`-form scalar DEC Laplacian `decScalarLaplacian`, Hodge inner-product self-adjointness and nonnegativity, the vertex-order-invariant symmetric edge-conductance stencil on `0`-forms, mass conservation, the discrete Dirichlet energy identity, the constant-function kernel characterization on connected `1`-skeleta, the Gershgorin / maximum-modulus spectral enclosure, and concrete `Fin 3` positive and negative benchmark witnesses.

**Main declarations**

- `PaperLib.AbstractSimplicialComplex.SimplicialCochain`, `PaperLib.AbstractSimplicialComplex.extDeriv`, `PaperLib.AbstractSimplicialComplex.incidenceMatrix`, `PaperLib.AbstractSimplicialComplex.extDerivTranspose`, `PaperLib.AbstractSimplicialComplex.vertexCochainEquiv`: simplicial cochains, discrete exterior derivative, signed incidence matrix, matrix transpose operator, and degree-`0` vertex-function equivalence.
- `PaperLib.AbstractSimplicialComplex.sum_mul_extDeriv_eq_sum_boundary`, `PaperLib.AbstractSimplicialComplex.extDeriv_comp_extDeriv`, `PaperLib.AbstractSimplicialComplex.extDeriv_zero_apply`, `PaperLib.AbstractSimplicialComplex.extDeriv_eq_transpose_mulVec`: discrete Stokes chain–cochain pairing, cochain complex identity `d_{k + 1} ∘ d_k = 0`, oriented edge difference formula, and matrix transpose representation.
- `PaperLib.AbstractSimplicialComplex.HodgeVolumes`, `PaperLib.AbstractSimplicialComplex.HodgeVolumes.IsPositive`, `PaperLib.AbstractSimplicialComplex.HodgeVolumes.IsAdmissible`, `PaperLib.AbstractSimplicialComplex.HodgeVolumes.hodgeRatio`, `PaperLib.AbstractSimplicialComplex.HodgeVolumes.hodgeStar`, `PaperLib.AbstractSimplicialComplex.HodgeVolumes.invHodgeStar`, `PaperLib.AbstractSimplicialComplex.HodgeVolumes.codiff`, `PaperLib.AbstractSimplicialComplex.HodgeVolumes.decHodgeLaplacian`, `PaperLib.AbstractSimplicialComplex.HodgeVolumes.decScalarLaplacian`: primal/dual volume pairs, diagonal Hodge stars, codifferentials, and DEC Hodge and scalar Laplacians.
- `PaperLib.AbstractSimplicialComplex.HodgeVolumes.hodgeInner`, `PaperLib.AbstractSimplicialComplex.HodgeVolumes.hodgeInner_extDeriv_eq_codiff`, `PaperLib.AbstractSimplicialComplex.HodgeVolumes.hodgeInner_decHodgeLaplacian_symm`, `PaperLib.AbstractSimplicialComplex.HodgeVolumes.hodgeInner_decHodgeLaplacian_self_nonneg`: discrete Hodge inner product, `d`/`δ` adjointness, and self-adjoint positive semidefiniteness of `Δ_k`.
- `PaperLib.AbstractSimplicialComplex.HodgeVolumes.edgeConductance`, `PaperLib.AbstractSimplicialComplex.HodgeVolumes.decScalarLaplacian_apply`, `PaperLib.AbstractSimplicialComplex.HodgeVolumes.sum_dualVol_mul_decScalarLaplacian`, `PaperLib.AbstractSimplicialComplex.HodgeVolumes.sum_dualVol_mul_neg_decScalarLaplacian`, `PaperLib.AbstractSimplicialComplex.HodgeVolumes.decScalarLaplacian_const`, `PaperLib.AbstractSimplicialComplex.HodgeVolumes.decScalarLaplacian_eq_zero_iff_const`, `PaperLib.AbstractSimplicialComplex.HodgeVolumes.eigenvalue_mem_Icc_of_decScalarLaplacian`: unoriented symmetric edge conductances, vertex-order-invariant scalar Laplacian stencil, dual-cell mass conservation, Dirichlet energy identity, connected constant kernel characterization, and Gershgorin / maximum-modulus spectral interval bound.
- Concrete `Fin 3` cochain-complex, admissibility, eigenvalue, and mass-lumping witnesses in `PaperLib.AbstractSimplicialComplex` and `PaperLib.AbstractSimplicialComplex.HodgeVolumes`: `nonempty_realizationCell_two_top_fin_three`, `extDeriv_comp_extDeriv_zero_and_extDeriv_ne_zero_top_fin_three`, `HodgeVolumes.exists_isAdmissible_and_not_isPositive_top_fin_three`, `HodgeVolumes.unit_decScalarLaplacian_top_fin_three_apply`, `HodgeVolumes.eigenvalues_zero_and_neg_three_unit_top_fin_three`, `HodgeVolumes.exists_stiffness_ne_decHodgeLaplacian_top_fin_three`.

**Sources**: [Bobenko & Suris 2008](https://doi.org/10.1090/gsm/098), *Discrete Differential Geometry: Integrable Structure*; [Whitney 1957](https://doi.org/10.1515/9781400877577), *Geometric Integration Theory*; [Arnold, Falk & Winther 2006](https://doi.org/10.1017/s0962492906210018), *Finite element exterior calculus, homological techniques, and applications*; [Dodziuk 1976](https://doi.org/10.2307/2373615), *Finite-Difference Approach to the Hodge Theory of Harmonic Forms*; [Pinkall & Polthier 1993](https://doi.org/10.1080/10586458.1993.10504266), *Computing Discrete Minimal Surfaces and Their Conjugates*


### Positively 1-Homogeneous Implicit Constraints and Piecewise Flat Witnesses

`PaperLib.Geometry.DiscreteDifferential.PiecewiseFlat.ImplicitConstraint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteDifferential/PiecewiseFlat/ImplicitConstraint.lean) · 29 public theorems · 7 definitions · 694 lines

Flags: 2 formalization caveats

Positively `1`-homogeneous radial rescaling of local implicit solutions for `0`-homogeneous scalar equations and vector-valued internal-flatness constraints on finite 3-dimensional tetrahedral complexes, together with explicit unit right-corner and single-tetrahedron complex witnesses.

**Main definitions**

- `PaperLib.PiecewiseFlat.radialScale`, `PaperLib.PiecewiseFlat.radialProj`, `PaperLib.PiecewiseFlat.posHomogeneousImplicitConstraint`, `PaperLib.PiecewiseFlat.rightCornerTetMetric`, `PaperLib.PiecewiseFlat.tetEdgeEndpoints`, `PaperLib.PiecewiseFlat.singleTetComplex`.

**Main results**

- `PaperLib.PiecewiseFlat.radialScale_smul`, `PaperLib.PiecewiseFlat.radialProj_smul`, `PaperLib.PiecewiseFlat.posHomogeneousImplicitConstraint_zero`, `PaperLib.PiecewiseFlat.isInvertible_coprod_inr`, `PaperLib.PiecewiseFlat.exists_posHomogeneous_implicitScalarConstraint`, `PaperLib.PiecewiseFlat.TetrahedralComplex3D.exists_posHomogeneous_internalFlatness`.
- `PaperLib.PiecewiseFlat.rightCornerTetMetric_of_zero_mem`, `PaperLib.PiecewiseFlat.rightCornerTetMetric_of_zero_not_mem`, `PaperLib.PiecewiseFlat.rightCornerTetMetric_pos`, `PaperLib.PiecewiseFlat.tetCayleyMengerFaceMinor_rightCornerTetMetric`, `PaperLib.PiecewiseFlat.tetCayleyMengerDet_rightCornerTetMetric`, `PaperLib.PiecewiseFlat.isEuclideanTetMetric_rightCornerTetMetric`, `PaperLib.PiecewiseFlat.tetVolume_rightCornerTetMetric`, `PaperLib.PiecewiseFlat.tetDihedralAngle_rightCornerTetMetric_leg`, `PaperLib.PiecewiseFlat.tetDihedralAngle_rightCornerTetMetric_hyp`.
- `PaperLib.PiecewiseFlat.tetEdgeEndpoints_spec`, `PaperLib.PiecewiseFlat.tetEdgeEndpoints_fst_lt_snd`, `PaperLib.PiecewiseFlat.tetEdgeEndpoints_fst_ne_snd`, `PaperLib.PiecewiseFlat.singleTetComplex_edgeSrc`, `PaperLib.PiecewiseFlat.singleTetComplex_edgeTgt`, `PaperLib.PiecewiseFlat.singleTetComplex_tetVert`, `PaperLib.PiecewiseFlat.singleTetComplex_tetEdge`, `PaperLib.PiecewiseFlat.isSimplicial_singleTetComplex`, `PaperLib.PiecewiseFlat.isEuclideanMetric_singleTetComplex_rightCorner`, `PaperLib.PiecewiseFlat.vertexDualVolume_singleTetComplex_rightCorner`, `PaperLib.PiecewiseFlat.edgeDualVolume_singleTetComplex_rightCorner`, `PaperLib.PiecewiseFlat.fderiv_reggeAction_singleTetComplex`.

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Cheeger, Müller & Schrader 1984](https://doi.org/10.1007/bf01210729), *On the curvature of piecewise flat spaces*; [Regge 1961](https://doi.org/10.1007/bf02733251), *General relativity without coordinates*


### Regge Deficit Angles, Conboye–Miller Curvature, and Piecewise Flat Ricci Flow

`PaperLib.Geometry.DiscreteDifferential.PiecewiseFlat.RicciFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteDifferential/PiecewiseFlat/RicciFlow.lean) · 72 public theorems · 21 definitions · 1,244 lines

Flags: 3 formalization caveats

Combinatorial and analytic theory of finite 3-dimensional piecewise flat tetrahedral complexes, Regge edge deficit angles and variational action, barycentric vertex and capped edge dual volumes, Conboye–Miller discrete scalar, orthogonal sectional, and Ricci curvatures, the autonomous piecewise flat Ricci flow vector field, stationarity and exact product-rule linearization at flat metrics, and `(-1)`-homogeneity and `(-2)`-rescaling of unconstrained and constrained linearized flow operators.

**Main definitions**

- `PaperLib.PiecewiseFlat.TetrahedralComplex3D`, `PaperLib.PiecewiseFlat.TetrahedralComplex3D.localMetric`, `PaperLib.PiecewiseFlat.TetrahedralComplex3D.IsEuclideanMetric`, `PaperLib.PiecewiseFlat.TetrahedralComplex3D.IsSimplicial`.
- `PaperLib.PiecewiseFlat.TetrahedralComplex3D.deficitAngle`, `PaperLib.PiecewiseFlat.TetrahedralComplex3D.IsFlatMetric`, `PaperLib.PiecewiseFlat.TetrahedralComplex3D.vertexDualVolume`, `PaperLib.PiecewiseFlat.TetrahedralComplex3D.edgeDualVolume`.
- `PaperLib.PiecewiseFlat.TetrahedralComplex3D.vertEdgeMult`, `PaperLib.PiecewiseFlat.TetrahedralComplex3D.scalarCurvature`, `PaperLib.PiecewiseFlat.TetCornerTriple`, `PaperLib.PiecewiseFlat.TetrahedralComplex3D.sectionalCurvatureOrth`, `PaperLib.PiecewiseFlat.TetrahedralComplex3D.ricciCurvature`, `PaperLib.PiecewiseFlat.TetrahedralComplex3D.ricciFlowField`.
- `PaperLib.PiecewiseFlat.TetrahedralComplex3D.reggeAction`, `PaperLib.PiecewiseFlat.TetrahedralComplex3D.reducedRicciFlowField`.

**Main results**

- `PaperLib.PiecewiseFlat.TetrahedralComplex3D.isOpen_isEuclideanMetric`.
- `TetrahedralComplex3D.sectionalCurvatureOrth_eq_half_sum_of_two_tet_sharing` (in `PaperLib.PiecewiseFlat`): reduction of orthogonal sectional curvature over 2-to-1 face stars.
- `PaperLib.PiecewiseFlat.TetrahedralComplex3D.sum_vertexDualVolume`, `PaperLib.PiecewiseFlat.TetrahedralComplex3D.sum_vertexDualVolume_mul_scalarCurvature`, `PaperLib.PiecewiseFlat.TetrahedralComplex3D.sum_mul_fderiv_deficitAngle_eq_zero`, `PaperLib.PiecewiseFlat.TetrahedralComplex3D.hasFDerivAt_reggeAction`, `PaperLib.PiecewiseFlat.TetrahedralComplex3D.fderiv_reggeAction_eq_zero_iff_isFlatMetric`.
- `PaperLib.PiecewiseFlat.TetrahedralComplex3D.contDiffAt_ricciFlowField`, `PaperLib.PiecewiseFlat.TetrahedralComplex3D.ricciFlowField_eq_zero_of_isFlatMetric`, `PaperLib.PiecewiseFlat.TetrahedralComplex3D.hasFDerivAt_ricciFlowField_of_isFlatMetric`, `PaperLib.PiecewiseFlat.TetrahedralComplex3D.fderiv_ricciFlowField_of_isFlatMetric_apply`, `PaperLib.PiecewiseFlat.TetrahedralComplex3D.ricciFlowField_smul`, `PaperLib.PiecewiseFlat.TetrahedralComplex3D.fderiv_ricciFlowField_smul`, `PaperLib.PiecewiseFlat.TetrahedralComplex3D.fderiv_reducedRicciFlowField_smul`.

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*; [Conboye & Miller 2017](https://doi.org/10.4310/ajm.2017.v21.n6.a3), *Piecewise flat curvature and Ricci flow in three dimensions*; [Cheeger, Müller & Schrader 1984](https://doi.org/10.1007/bf01210729), *On the curvature of piecewise flat spaces*; [Regge 1961](https://doi.org/10.1007/bf02733251), *General relativity without coordinates*


### Intrinsic Euclidean Tetrahedron Metrics, Dihedral Derivatives, and the 3D Schläfli Identity

`PaperLib.Geometry.DiscreteDifferential.PiecewiseFlat.TetrahedronMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteDifferential/PiecewiseFlat/TetrahedronMetric.lean) · 115 public theorems · 22 definitions · 1,487 lines

Flags: 6 formalization caveats

Intrinsic edge-length parameterization of Euclidean tetrahedra on the 6-element undirected edge carrier `PaperLib.PiecewiseFlat.TetEdge`: bordered `5 × 5` Cayley–Menger matrices, determinants, face minors, and cofactors; explicit Heron and Wirth–Dreiding polynomial formulas; the open Euclidean realizability cone `PaperLib.PiecewiseFlat.IsEuclideanTetMetric`; the intrinsic Jacobi cofactor identity; intrinsic dihedral cosines and angles with bridge theorems to `Affine.Simplex`; scaling homogeneity; exact Fréchet derivatives of dihedral angles with respect to edge lengths; the 3-dimensional Euclidean Schläfli differential identity; and regular and planar-degenerate benchmark witnesses.

**Main definitions**

- `PaperLib.PiecewiseFlat.TetEdge`, `PaperLib.PiecewiseFlat.mkTetEdge`, `PaperLib.PiecewiseFlat.tetEdgeLenSq`, `PaperLib.PiecewiseFlat.tetCayleyMengerMatrix`, `PaperLib.PiecewiseFlat.tetCayleyMengerDet`, `PaperLib.PiecewiseFlat.tetCayleyMengerSubmatrix`, `PaperLib.PiecewiseFlat.tetCayleyMengerFaceMinor`, `PaperLib.PiecewiseFlat.tetCayleyMengerCofactor`, `PaperLib.PiecewiseFlat.tetVolume`, `PaperLib.PiecewiseFlat.IsEuclideanTetMetric`, `PaperLib.PiecewiseFlat.triCosSq`, `PaperLib.PiecewiseFlat.tetDihedralCosOpp`, `PaperLib.PiecewiseFlat.tetDihedralAngleOpp`, `PaperLib.PiecewiseFlat.tetOppositeFinset`, `PaperLib.PiecewiseFlat.tetOppositePair`, `PaperLib.PiecewiseFlat.tetDihedralCos`, `PaperLib.PiecewiseFlat.tetDihedralAngle`, `PaperLib.PiecewiseFlat.tetMetricOfSimplex`, `PaperLib.PiecewiseFlat.regularTetMetric`, `PaperLib.PiecewiseFlat.degenerateFlatTetMetric`.

**Main results**

- `PaperLib.PiecewiseFlat.card_tetEdge`, `PaperLib.PiecewiseFlat.sum_tetEdge`, `PaperLib.PiecewiseFlat.tetCayleyMengerFaceMinor_eq_poly`, `PaperLib.PiecewiseFlat.tetCayleyMengerCofactor_eq_poly`, `PaperLib.PiecewiseFlat.tetCayleyMengerFaceMinor_mul_eq_cofactor_sq_add`, `PaperLib.PiecewiseFlat.isOpen_isEuclideanTetMetric`, `PaperLib.PiecewiseFlat.one_sub_triCosSq_eq`, `PaperLib.PiecewiseFlat.triCosSq_lt_one`, `PaperLib.PiecewiseFlat.abs_tetDihedralCosOpp_lt_one`, `PaperLib.PiecewiseFlat.cos_tetDihedralAngleOpp`, `PaperLib.PiecewiseFlat.cos_tetDihedralAngle`, `PaperLib.PiecewiseFlat.tetDihedralAngle_pos`, `PaperLib.PiecewiseFlat.tetDihedralAngle_lt_pi`, `PaperLib.PiecewiseFlat.sin_tetDihedralAngle_mkTetEdge`, `PaperLib.PiecewiseFlat.isEuclideanTetMetric_tetMetricOfSimplex`, `PaperLib.PiecewiseFlat.tetDihedralAngle_tetMetricOfSimplex`.
- `PaperLib.PiecewiseFlat.isEuclideanTetMetric_smul`, `PaperLib.PiecewiseFlat.tetCayleyMengerDet_smul`, `PaperLib.PiecewiseFlat.tetVolume_smul`, `PaperLib.PiecewiseFlat.tetDihedralCos_smul`, `PaperLib.PiecewiseFlat.tetDihedralAngle_smul`, `PaperLib.PiecewiseFlat.contDiffAt_tetVolume`, `PaperLib.PiecewiseFlat.contDiffAt_tetDihedralAngle`, `PaperLib.PiecewiseFlat.hasFDerivAt_tetDihedralAngleOpp`, `PaperLib.PiecewiseFlat.hasFDerivAt_tetDihedralAngle`, `PaperLib.PiecewiseFlat.fderiv_tetDihedralAngle_apply`, `PaperLib.PiecewiseFlat.sum_mul_fderiv_tetDihedralAngle_eq_zero`, `PaperLib.PiecewiseFlat.isEuclideanTetMetric_regularTetMetric`, `PaperLib.PiecewiseFlat.tetVolume_regularTetMetric`, `PaperLib.PiecewiseFlat.not_isEuclideanTetMetric_degenerateFlatTetMetric`.

**Sources**: [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Wirth & Dreiding 2009](https://doi.org/10.4171/em/129), *Edge lengths determining tetrahedrons*; [Regge 1961](https://doi.org/10.1007/bf02733251), *General relativity without coordinates*; [Cheeger, Müller & Schrader 1984](https://doi.org/10.1007/bf01210729), *On the curvature of piecewise flat spaces*


### Smooth Barycentric Coordinates, Iterated 1-Form Wedges, and 2-Complex Euler Double Counting

`PaperLib.Geometry.DiscreteDifferential.WhitneyFormGaussBonnet.BarycentricCochain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteDifferential/WhitneyFormGaussBonnet/BarycentricCochain.lean) · 53 public theorems · 15 definitions · 1,301 lines

This module develops smooth affine and standard-simplex barycentric coordinate calculus, iterated wedge products of continuous `1`-forms, and combinatorial surface Euler double counting on finite 2-dimensional abstract simplicial complexes:

- **Affine barycentric 0-forms and 1-forms** (`baryCoord`, `baryDiffOneForm`): smoothness, Fréchet differentiability, partition-of-unity sum `∑ λ_i = 1`, vanishing differential sum `∑ dλ_i = 0`, closedness `d(dλ_i) = 0`, and edge evaluation `dλ_i(b_j - b_l) = δ_{ij} - δ_{il}` over an arbitrary index type `ι`.
- **Canonical standard simplex barycentric forms** (`contDiff_coordBarycentric`, `differentiable_coordBarycentric`, `stdBaryDiffOneForm`): smoothness and differentials of `Affine.Simplex.coordBarycentric` on `EuclideanSpace ℝ (Fin m)`, closedness, coordinate-sum vanishing, and standard basis evaluation.
- **Iterated wedge product of 1-forms** (`wedgeOneForms`): recursive `k`-fold wedge via `ContinuousAlternatingMap.wedge`, explicit determinant / signed-permutation expansion, antisymmetry under index swaps, vanishing under repeated factors, standard Euclidean volume-form normalization, and exterior derivative of `f • ω` for constant `ω`.
- **Simplicial Euler characteristic and 2-manifold double counting** (`simplicialEulerChar`, `incidentTriangleCount`, `vertexTriangleCount`, `isBoundaryRidgeVertex`, `boundaryVertexDegree`): bridge `simplicialEulerChar_eq_eulerChar` to `AbstractSimplicialComplex.eulerChar`, edge-ridge characterizations via `K.IsBoundaryRidge 2` / `K.IsInteriorRidge 2`, edge–triangle handshaking `3F = ∑_e deg(e)`, boundary handshaking `2 E_bd = ∑_v deg_bd(v)`, the unconditional surface defect formula `2 V_int + V_bd - F = 2 χ(K) + (E_bd - V_bd)`, and its exact `deg_bd = 2` corollary.
- **Concrete positive and negative witnesses**: `⊤ : AbstractSimplicialComplex (Fin 3)` paired with `stdEuclideanSimplex 2`, and a pinched 2-triangle bowtie on `Fin 5` exhibiting `E_bd = 6 ≠ 5`.

**Main declarations**

- `PaperLib.Combinatorics.ZaslavskyWhitneyEdmonds.baryCoord`, `PaperLib.Combinatorics.ZaslavskyWhitneyEdmonds.baryDiffOneForm`, `PaperLib.Combinatorics.ZaslavskyWhitneyEdmonds.stdBaryDiffOneForm`, `PaperLib.Combinatorics.ZaslavskyWhitneyEdmonds.wedgeOneForms`.
- `PaperLib.Combinatorics.ZaslavskyWhitneyEdmonds.extDeriv_smul_const_form`, `PaperLib.Combinatorics.ZaslavskyWhitneyEdmonds.wedgeOneForms_alternating_swap`, `PaperLib.Combinatorics.ZaslavskyWhitneyEdmonds.wedgeOneForms_apply_stdBasis`.
- `PaperLib.Combinatorics.ZaslavskyWhitneyEdmonds.simplicialEulerChar`, `PaperLib.Combinatorics.ZaslavskyWhitneyEdmonds.simplicialEulerChar_eq_eulerChar`, `PaperLib.Combinatorics.ZaslavskyWhitneyEdmonds.isBoundaryRidgeVertex`, `PaperLib.Combinatorics.ZaslavskyWhitneyEdmonds.three_mul_faceCount_eq_sum_incidentTriangleCount`, `PaperLib.Combinatorics.ZaslavskyWhitneyEdmonds.combinatorial_surface_euler_doubleCount`, and (in `PaperLib.Combinatorics.ZaslavskyWhitneyEdmonds`) `two_mul_boundaryEdgeCount_eq_sum_boundaryVertexDegree`.

**Sources**: [Whitney 1957](https://doi.org/10.1515/9781400877577), *Geometric Integration Theory*; [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic Topology*; [Arnold, Falk & Winther 2006](https://doi.org/10.1017/s0962492906210018), *Finite element exterior calculus, homological techniques, and applications*; [Dodziuk 1976](https://doi.org/10.2307/2373615), *Finite-Difference Approach to the Hodge Theory of Harmonic Forms*


### Cotangent Dirichlet Energy, Discrete Harmonic Minimizers, and P1/CR Gradient Equivalence

`PaperLib.Geometry.DiscreteDifferential.WhitneyFormGaussBonnet.CotanDirichlet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteDifferential/WhitneyFormGaussBonnet/CotanDirichlet.lean) · 40 public theorems · 12 definitions · 1,416 lines

Variational theory of the Pinkall--Polthier cotangent Dirichlet energy on embedded non-obtuse triangulated surfaces `(K, emb)`, plus single-triangle `P1` and Crouzeix--Raviart medial-triangle gradient energy equivalences on general Euclidean affine spaces (`NormedAddTorsor V P`).

**Main declarations**

- `cotanDirichletEnergy`, `cotanDirichletBilin`, `cotanDirichletEnergy_nonneg`, `cotanDirichletBilin_eq_sum_dualVol_mul_neg_decScalarLaplacian`, `cotanDirichletEnergy_eq_hodgeInner`, `cotanDirichletBilin_eq_hodgeInner`: energy, polarized form, scalar Laplacian pairing, and DEC Hodge inner-product agreement.
- `ZeroBoundarySubmodule`, `IsDirichletMinimizer`, `IsDiscreteHarmonicOn`, `cotanDirichlet_eulerLagrange_iff`, `exists_cotanDirichlet_harmonicMinimizer`, `unique_cotanDirichlet_minimizer_of_reachable`, `unique_cotanDirichlet_minimizer_of_connected`: Euler--Lagrange equivalence, `Submodule.starProjection` existence, and reachability uniqueness.
- `triangleCotanEnergy`, `triangleAffGrad`, `inner_triangleAffGrad_vsub`, `triangleAffGrad_unique`, `volume_mul_norm_sq_triangleAffGrad_eq_triangleCotanEnergy`, `sum_volume_mul_norm_sq_triangleAffGrad_eq_cotanDirichletEnergy`, `triangleAffGrad_medial`, `volume_mul_norm_sq_triangleAffGrad_medial`, `triangleAffGrad_faceOppositeCentroid_of_nodalAvg`, `medial_grad_of_nodalAvg`, `medial_energy_of_nodalAvg`: barycentric-gradient `P1` and Crouzeix--Raviart medial gradient energy equivalences.
- `discreteCotanDirichlet_harmonicMinimizer`: bundled discrete cotangent Dirichlet theorem.

**Sources**: [Bobenko & Suris 2008](https://doi.org/10.1090/gsm/098), *Discrete Differential Geometry: Integrable Structure*; [Whitney 1957](https://doi.org/10.1515/9781400877577), *Geometric Integration Theory*; [Pinkall & Polthier 1993](https://doi.org/10.1080/10586458.1993.10504266), *Computing Discrete Minimal Surfaces and Their Conjugates*; [Crouzeix & Raviart 1973](https://doi.org/10.1051/m2an/197307r300331), *Conforming and nonconforming finite element methods for solving the stationary Stokes equations I*; [Arnold, Falk & Winther 2006](https://doi.org/10.1017/s0962492906210018), *Finite element exterior calculus, homological techniques, and applications*


### Polyhedral Descartes–Gauss–Bonnet Theorems on 2-Dimensional Simplicial Surfaces

`PaperLib.Geometry.DiscreteDifferential.WhitneyFormGaussBonnet.DescartesGaussBonnet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteDifferential/WhitneyFormGaussBonnet/DescartesGaussBonnet.lean) · 26 public theorems · 10 definitions · 682 lines

This module develops Euclidean corner-angle geometry, intrinsic abstract angle-sum defects, pseudomanifold edge-incidence bridges, and the polyhedral Descartes–Gauss–Bonnet theorem on finite 2-dimensional abstract simplicial complexes:

- **Intrinsic abstract triangle-angle formulation** (`abstractVertexConeAngleSum`, `abstractInteriorAngleDefect`, `abstractBoundaryGeodesicCurvature`, `abstractAngleDefectTotal`): holds for any assignment `α : K.RealizationCell 2 → Fin 3 → ℝ` with `∑ j, α t j = π`, specializing to embedded Euclidean meshes and covering intrinsic polyhedral surfaces. Here `AbstractSimplicialComplex ι` satisfies `∀ v : ι, {v} ∈ K` (`K.singleton_mem`), so the `0`-simplices of `K` are in canonical bijection with `ι` (`K.faceCount 0 = Fintype.card ι`); `abstractAngleDefectTotal` explicitly sums over all `0`-simplices `{v : ι | {v} ∈ K}` partitioned into interior and boundary ridge vertices.
- **Euclidean triangle corner angles and cone angles** (`triangleCornerAngle`, `vertexConeAngleSum`, `interiorAngleDefect`, `boundaryGeodesicCurvature`, `totalVertexCurvature`): corner angles via `EuclideanGeometry.angle`, the triangle angle-sum identity `∑ j, θ_{t,j} = π`, cone-angle conservation `∑_v θ_v = F π`, interior angle defects `K_v = 2π - θ_v`, and boundary geodesic curvatures `κ_v = π - θ_v`.
- **Pseudomanifold compatibility and Descartes–Gauss–Bonnet theorems**: `incidentTriangleCount_le_two_of_isWeakPseudomanifold` and `no_boundaryVertex_of_isClosedWeakPseudomanifold` bridge `AbstractSimplicialComplex` pseudomanifolds into combinatorial double counting; `descartesGaussBonnet_unconditional_defect` establishes `totalVertexCurvature = 2π χ(K) + π (E_bd - V_bd)`; and the headline theorem `descartesGaussBonnet_angleDefect_twoPiChi` bundles the bounded-surface identity (`deg_bd = 2`), the closed-surface corollary (`∑_v K_v = 2π χ(K)`), and the intrinsic `α`-assignment theorem.

**Main declarations**

- In `PaperLib.Geometry.DiscreteDifferential.WhitneyFormGaussBonnet`:
- `abstractVertexConeAngleSum`, `abstractInteriorAngleDefect`, `abstractBoundaryGeodesicCurvature`, `abstractAngleDefectTotal`, `abstractAngleDefectTotal_eq_sum_add_sum`, `sum_abstractVertexConeAngleSum_eq_faceCount_mul_pi`.
- `triangleCornerAngle`, `sum_triangleCornerAngle_eq_pi`, `vertexConeAngleSum`, `sum_vertexConeAngleSum_eq_faceCount_mul_pi`, `interiorAngleDefect`, `boundaryGeodesicCurvature`, `totalVertexCurvature`, `totalVertexCurvature_eq_sum_add_sum`.
- `incidentTriangleCount_le_two_of_isWeakPseudomanifold`, `no_boundaryVertex_of_isClosedWeakPseudomanifold`, `boundaryVertexCount_eq_zero_of_isClosedWeakPseudomanifold`, `boundaryEdgeCount_eq_zero_of_isClosedWeakPseudomanifold`, `abstractAngleDefectTotal_eq_sum_of_isClosedWeakPseudomanifold`, `abstractAngleDefectTotal_unconditional_defect`, `abstractAngleDefectTotal_eq_twoPiChi`, `abstractInteriorAngleDefect_closed_eq_twoPiChi`, `totalVertexCurvature_eq_sum_of_isClosedWeakPseudomanifold`, `descartesGaussBonnet_unconditional_defect`, `descartesGaussBonnet_angleDefect_twoPiChi`.

**Sources**: [Bobenko & Suris 2008](https://doi.org/10.1090/gsm/098), *Discrete Differential Geometry: Integrable Structure*; [Kühnel 2015](https://doi.org/10.1090/stml/077), *Differential Geometry: Curves - Surfaces - Manifolds*; [Regge 1961](https://doi.org/10.1007/bf02733251), *General relativity without coordinates*; [Pinkall & Polthier 1993](https://doi.org/10.1080/10586458.1993.10504266), *Computing Discrete Minimal Surfaces and Their Conjugates*


### Whitney Elementary Forms, Biorthogonal Simplicial Periods, and De Rham Cochain Isomorphism

`PaperLib.Geometry.DiscreteDifferential.WhitneyFormGaussBonnet.WhitneyForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteDifferential/WhitneyFormGaussBonnet/WhitneyForm.lean) · 38 public theorems · 11 definitions · 1,374 lines

Defines Whitney `k`-forms `whitneyCellForm`, smooth forms `whitneyCellSmoothForm`, cochain lifting `whitneyFormMap`, geometric simplices `cellSimplex`, affine charts `cellAffineMap`, smooth singular simplices `smoothSimplexOfCell`, and `simplicialDeRhamPeriod`. Proves `dW_σ = (k+1)! ⋀ dλ`, biorthogonality `∫_τ W_σ = δ_{σ,τ}`, `P ∘ d = δ ∘ P`, `P ∘ W = id`, `d(W c) = W(δ c)` (globally on `⊤` and cell-wise on `K`), `whitneyElementForm_deRhamCochainIso`, and sharpness witnesses on `Fin 3`.

**Main declarations**

- In `PaperLib.Combinatorics.ZaslavskyWhitneyEdmonds`:
- `whitneyCellForm`, `whitneyCellSmoothForm`, `whitneyFormMap`, `cellSimplex`, `cellAffineMap`, `smoothSimplexOfCell`, `simplicialDeRhamPeriod`, `whitneyFormEquivRange`.
- `extDeriv_whitneyCellForm`, `whitneyCellForm_integral_eq`, `simplicialDeRhamPeriod_mextDeriv`, `simplicialDeRhamPeriod_whitneyFormMap`, `mextDeriv_whitneyFormMap_eq_of_top`, `mpullback_mextDeriv_whitneyFormMap_eq`, `whitneyElementForm_deRhamCochainIso`.
- `stdEuclideanAffineBasis`, `positive_witness_whitneyForm_top_fin_three`, `exists_sharpness_deRhamPeriod_kernel_witness_top_fin_three`.

**Sources**: [Whitney 1957](https://doi.org/10.1515/9781400877577), *Geometric Integration Theory*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Dodziuk 1976](https://doi.org/10.2307/2373615), *Finite-Difference Approach to the Hodge Theory of Harmonic Forms*; [Arnold, Falk & Winther 2006](https://doi.org/10.1017/s0962492906210018), *Finite element exterior calculus, homological techniques, and applications*


