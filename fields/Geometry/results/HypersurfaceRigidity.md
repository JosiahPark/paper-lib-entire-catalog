# Hypersurface Rigidity

Area `PaperLib.Geometry.HypersurfaceRigidity` of DeepMind's PaperLib: 20 modules, 660 public theorems, 150 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnisotropicHeintzeKarcher` | 1 | Anisotropic Heintze–Karcher Volume Squeeze and Wulff Rigidity |
| `AnisotropicMinkowski` | 5 | Outward Gauss–Green and First Minkowski Identity on `C^2` Bounded Open Sets |
| `AnisotropicSecondMinkowski` | 2 | Second Anisotropic Minkowski Identity and Inward Wulff Contact |
| `AnisotropicWeingarten` | 4 | Anisotropic Weingarten Operator and Wulff Touching Bounds |
| `AnisotropicWulff` | 62 | Anisotropic Norms, Wulff Shapes, and Anisotropic Mean Curvature |
| `CurvatureCones` | 64 | Curvature Cones, Symmetric Curvature Operators, and Gårding Admissibility |
| `DirectionalStability` | 2 | Concentric-Ball and Radial-Graph Stability from Directional Approximate Symmetry |
| `EuclideanDomains` | 55 | Euclidean `C^2` Bounded Domains, Perimeter, and Volume |
| `EuclideanMeanCurvature` | 22 | Outward Unit Normals, Euclidean Mean Curvature, and Enclosing-Sphere Positivity |
| `HeintzeKarcherAlmgren` | 27 | The Heintze–Karcher–Ros Inequality, Almgren's Principle, and Alexandrov's Theorem |
| `ImmersedCMC` | 39 | Immersed Constant-Mean-Curvature Hypersurfaces and the Planar Counterexample |
| `MovingPlaneGeometry` | 77 | Moving-Plane Geometry, Touching Balls, and Coordinate Central Inversion |
| `NonlocalPerimeter` | 55 | Nonlocal $s$-Perimeter and Fractional Mean Curvature |
| `QuantitativeMovingPlanes` | 29 | Quantitative Moving-Plane Stability in Euclidean Space |
| `SpaceFormBalls` | 14 | Geodesic Balls, Boundary Spheres, Area, Touching Balls, and Principal Curvatures in Space Forms |
| `SpaceFormHypersurface` | 20 | Space-Form Hypersurface Area, Touching Balls, and Coupled Principal Curvatures |
| `SpaceFormModels` | 109 | Space-Form Models `ℝⁿ`, `ℍⁿ`, and `𝕊ⁿ₊`, Isometric Bridges, and Geodesic Balls |
| `TorsionDeficit` | 50 | Almost-CMC Functionals, Torsion Potentials, Tangential Gradients, and Frobenius Norms |
| `TouchingBallBounds` | 5 | Touching-Ball Normal Lipschitz Continuity, Boundary Area Lower Bounds, and Hop Chains |
| `WulffDuality` | 18 | Anisotropic Legendre Duality and Open Wulff Shapes |

### Anisotropic Heintze–Karcher Volume Squeeze and Wulff Rigidity

`PaperLib.Geometry.HypersurfaceRigidity.AnisotropicHeintzeKarcher` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HypersurfaceRigidity/AnisotropicHeintzeKarcher.lean) · 1 public theorems · 4 definitions · 1,455 lines

Establishes the `(n + 1)`-dimensional boundary-chart Jacobian formula for the inward Cahn–Hoffman map `Φ(x, s) = x - s • Ξ(x)`, the anisotropic Heintze–Karcher volume squeeze via the first and second Minkowski integral identities, and the core constant-anisotropic-mean-curvature Wulff rigidity theorem `anisotropic_alexandrov_core`.

**Main declarations**

- `HypersurfaceRigidity.anisotropic_alexandrov_core`: every connected `C^2` bounded domain `Ω ⊆ ℝ^{n+1}` (`1 ≤ n`) with constant anisotropic mean curvature is an open Wulff shape `{x | dualNorm F (x - x₀) < t}` (`t > 0`) whose closure equals `wulffShape F x₀ t`.

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [He, Li, Ma & Ge 2009](https://doi.org/10.1512/iumj.2009.58.3515), *Compact embedded hypersurfaces with constant higher order anisotropic mean curvatures*; [Heintze & Karcher 1978](https://doi.org/10.24033/asens.1354), *A general comparison theorem with applications to volume estimates for submanifolds*; [Schuster & Weberndorfer 2012](https://doi.org/10.4310/jdg/1352297808), *Volume inequalities for asymmetric Wulff shapes*


### Outward Gauss–Green and First Minkowski Identity on `C^2` Bounded Open Sets

`PaperLib.Geometry.HypersurfaceRigidity.AnisotropicMinkowski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HypersurfaceRigidity/AnisotropicMinkowski.lean) · 5 public theorems · 0 definitions · 1,387 lines

Adapted rigid `C^2` boundary graph charts, global compactly supported `C^1` Cahn–Hoffman vector field extensions, outward Gauss–Green divergence theorem, and the first Minkowski integral identity on `IsC2BoundedOpen` domains in `ℝ^{n+1}` (`1 ≤ n`).

**Main declarations**

- `HypersurfaceRigidity.exists_c2GraphChart_of_isC2BoundedOpen`: at every boundary point of an `IsC2BoundedOpen` set in `ℝ^{n+1}` (`1 ≤ n`), constructs an adapted affine isometry frame and compactly supported `C^2` normal graph representing `Ω`, `frontier Ω`, `closure Ω`, and the outward unit normal `ν`.
- `HypersurfaceRigidity.exists_global_c1_outwardNormal`, `HypersurfaceRigidity.exists_global_cahnHoffman_extension`: global `C^1` compactly supported extensions of `ν` and `∇F ∘ ν` off `frontier Ω`.
- `HypersurfaceRigidity.gaussGreen_c2BoundedOpen`, `HypersurfaceRigidity.first_minkowski_c2BoundedOpen`: outward Gauss–Green divergence theorem and first Minkowski identity.

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [He, Li, Ma & Ge 2009](https://doi.org/10.1512/iumj.2009.58.3515), *Compact embedded hypersurfaces with constant higher order anisotropic mean curvatures*; [Wang & Xia 2010](https://doi.org/10.1007/s00205-010-0323-9), *A Characterization of the Wulff Shape by an Overdetermined Anisotropic PDE*


### Second Anisotropic Minkowski Identity and Inward Wulff Contact

`PaperLib.Geometry.HypersurfaceRigidity.AnisotropicSecondMinkowski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HypersurfaceRigidity/AnisotropicSecondMinkowski.lean) · 2 public theorems · 2 definitions · 573 lines

Proves the second anisotropic Minkowski integral identity `n * anisotropicPerimeter n F Ω ν = ∫_{x ∈ frontier Ω} HF(x) ⟪x, ν(x)⟫ dμHE[n](x)` on any `IsC2BoundedOpen` domain `Ω ⊆ ℝ^{n+1}` (`1 ≤ n`) via smooth bump convolution of a global `C^1` Cahn–Hoffman extension, together with inward Wulff contact surjectivity `exists_inward_wulff_contact` on connected `C^2` bounded domains of constant positive anisotropic mean curvature.

**Main declarations**

- `HypersurfaceRigidity.second_anisotropic_minkowski_c2BoundedOpen`: second anisotropic Minkowski identity on `C^2` bounded nonempty open sets in `ℝ^{n+1}` (`1 ≤ n`).
- `HypersurfaceRigidity.exists_inward_wulff_contact`: every interior point `z ∈ Ω` is realized as `x - s • Ξ x` (`0 < s ≤ n / c`) by a maximal inscribed open Wulff shape touching `frontier Ω` at `x`.

**Sources**: [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [He, Li, Ma & Ge 2009](https://doi.org/10.1512/iumj.2009.58.3515), *Compact embedded hypersurfaces with constant higher order anisotropic mean curvatures*; [Wang & Xia 2010](https://doi.org/10.1007/s00205-010-0323-9), *A Characterization of the Wulff Shape by an Overdetermined Anisotropic PDE*; [Bianchini & Ciraolo 2018](https://doi.org/10.1080/03605302.2018.1475488), *Wulff shape characterizations in overdetermined anisotropic elliptic problems*


### Anisotropic Weingarten Operator and Wulff Touching Bounds

`PaperLib.Geometry.HypersurfaceRigidity.AnisotropicWeingarten` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HypersurfaceRigidity/AnisotropicWeingarten.lean) · 4 public theorems · 1 definitions · 1,191 lines

Spectral representation of the anisotropic Weingarten operator `W_x^F = D(∇F)(ν(x)) ∘ dν_x` via conjugation by `(D(∇F)(ν(x))|_{T_x ∂Ω})^{1/2}`, enclosing Wulff positivity of anisotropic mean curvature, and inscribed Wulff Jacobian determinant and equality-umbilicity bounds.

**Main declarations**

- `HypersurfaceRigidity.fderiv_cahnHoffman_mem_orth`: for any local `C^1` Cahn–Hoffman extension `Ξ` agreeing with `∇F ∘ ν` along `frontier Ω`, `fderiv ℝ Ξ x` maps `(ℝ ∙ ν x)ᗮ` into `(ℝ ∙ ν x)ᗮ`.
- `HypersurfaceRigidity.exists_pos_anisotropicMeanCurvature`: every `C^2` bounded nonempty open set in `ℝ^{n+1}` (`1 ≤ n`) admits a boundary point where `0 < HF x₀`.
- `HypersurfaceRigidity.inscribed_wulff_det_bound`, `HypersurfaceRigidity.inscribed_wulff_umbilic_of_det_eq`: at any boundary point `x ∈ frontier Ω` admitting an inscribed open Wulff shape of radius `s > 0` centered at `x - s • ∇F(ν x)`, `s * HF x ≤ n` and `0 ≤ det(Id - s W_x^F) ≤ (1 - s * HF x / n) ^ n`, with equality for `s * HF x < n` forcing `fderiv ℝ Ξ x v = (HF x / n) • v` on `(ℝ ∙ ν x)ᗮ`.

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [He, Li, Ma & Ge 2009](https://doi.org/10.1512/iumj.2009.58.3515), *Compact embedded hypersurfaces with constant higher order anisotropic mean curvatures*; [Taylor 1978](https://doi.org/10.1090/s0002-9904-1978-14499-1), *Crystalline variational problems*; [Wang & Xia 2010](https://doi.org/10.1007/s00205-010-0323-9), *A Characterization of the Wulff Shape by an Overdetermined Anisotropic PDE*


### Anisotropic Norms, Wulff Shapes, and Anisotropic Mean Curvature

`PaperLib.Geometry.HypersurfaceRigidity.AnisotropicWulff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HypersurfaceRigidity/AnisotropicWulff.lean) · 62 public theorems · 11 definitions · 1,046 lines

Flags: 1 formalization caveat

Anisotropic surface tensions (positively `1`-homogeneous sublinear gauges), uniform convexity of `1 / 2 * F ^ 2`, dual norms, Wulff shapes, anisotropic perimeter, and anisotropic mean curvature via the tangential divergence of the Cahn–Hoffman field `∇F ∘ ν`, together with isotropic Euclidean specializations and the genuinely non-isotropic two-dimensional ellipsoid Wulff model with constant anisotropic mean curvature `1 / t`.

**Main declarations**

- `HypersurfaceRigidity.IsAnisotropicNorm`, `HypersurfaceRigidity.isAnisotropicNorm_norm`, `HypersurfaceRigidity.IsAnisotropicNorm.convexOn`, `HypersurfaceRigidity.IsAnisotropicNorm.continuous`, `HypersurfaceRigidity.IsAnisotropicNorm.exists_bounds`, `HypersurfaceRigidity.not_isAnisotropicNorm_zero`: positively `1`-homogeneous, subadditive, positive-definite surface tensions `F : E → ℝ` and finite-dimensional continuity and norm equivalence.
- `HypersurfaceRigidity.IsUniformlyConvexSq`, `HypersurfaceRigidity.isUniformlyConvexSq_norm`, `HypersurfaceRigidity.not_isUniformlyConvexSq_zero`: `C^2`-regularity away from `0` and uniform Hessian positivity of `1 / 2 * F ^ 2`.
- `HypersurfaceRigidity.dualNorm`, `HypersurfaceRigidity.inner_le_dualNorm_mul`, `HypersurfaceRigidity.isAnisotropicNorm_dualNorm`, `HypersurfaceRigidity.dualNorm_norm`, `HypersurfaceRigidity.wulffShape`, `HypersurfaceRigidity.IsWulffShape`, `HypersurfaceRigidity.wulffShape_norm`, `HypersurfaceRigidity.isWulffShape_closedBall`, `HypersurfaceRigidity.convex_wulffShape`, `HypersurfaceRigidity.isClosed_wulffShape`, `HypersurfaceRigidity.isCompact_wulffShape`, `HypersurfaceRigidity.wulffShape_smul_add`, `HypersurfaceRigidity.not_isWulffShape_empty`: dual norms `F_*` and Wulff shapes `{x | F_*(x - x₀) ≤ t}`.
- `HypersurfaceRigidity.anisotropicPerimeter`, `HypersurfaceRigidity.anisotropicPerimeter_norm_eq`, `HypersurfaceRigidity.ofReal_anisotropicPerimeter_norm_eq`, `HypersurfaceRigidity.anisotropicPerimeter_nonneg`, `HypersurfaceRigidity.anisotropicPerimeter_const_mul`, `HypersurfaceRigidity.HasAnisotropicMeanCurvature`, `HypersurfaceRigidity.hasAnisotropicMeanCurvature_norm_iff`, `HypersurfaceRigidity.hasAnisotropicMeanCurvature_norm_of_hasMeanCurvature`, `HypersurfaceRigidity.hasAnisotropicMeanCurvature_norm_ball`, `HypersurfaceRigidity.not_hasAnisotropicMeanCurvature_zero_normal`: anisotropic perimeter `P_F(Ω)` and anisotropic mean curvature `H_F`, with exact isotropic reduction to `euclideanPerimeter` and `HasMeanCurvature`.
- `HypersurfaceRigidity.anisotropicEllipsoidNorm`, `HypersurfaceRigidity.isAnisotropicNorm_anisotropicEllipsoidNorm`, `HypersurfaceRigidity.isUniformlyConvexSq_anisotropicEllipsoidNorm`, `HypersurfaceRigidity.anisotropicEllipsoidNorm_ne_norm`, `HypersurfaceRigidity.dualNorm_anisotropicEllipsoidNorm`, `HypersurfaceRigidity.openEllipsoidWulff`, `HypersurfaceRigidity.isC2BoundedDomain_openEllipsoidWulff`, `HypersurfaceRigidity.closure_openEllipsoidWulff`, `HypersurfaceRigidity.isWulffShape_closure_openEllipsoidWulff`, `HypersurfaceRigidity.exists_hasAnisotropicMeanCurvature_openEllipsoidWulff`: explicit non-isotropic `2`D ellipsoid Wulff witness with constant `H_F = 1 / t`.

**Sources**: [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Taylor 1978](https://doi.org/10.1090/s0002-9904-1978-14499-1), *Crystalline variational problems*; [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [He, Li, Ma & Ge 2009](https://doi.org/10.1512/iumj.2009.58.3515), *Compact embedded hypersurfaces with constant higher order anisotropic mean curvatures*; [Schuster & Weberndorfer 2012](https://doi.org/10.4310/jdg/1352297808), *Volume inequalities for asymmetric Wulff shapes*


### Curvature Cones, Symmetric Curvature Operators, and Gårding Admissibility

`PaperLib.Geometry.HypersurfaceRigidity.CurvatureCones` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HypersurfaceRigidity/CurvatureCones.lean) · 64 public theorems · 10 definitions · 802 lines

Flags: 2 formalization caveats

Euclidean cone geometry and symmetric curvature operator theory on principal-curvature tuples in `EuclideanSpace ℝ (Fin m)`: the ordered cone `orderedTupleSet`, positive orthant `positiveOrthant`, normalized mean curvature `normalizedMeanCurvatureFun`, elementary symmetric curvatures `higherOrderCurvature` (`Hᵣ`) and positively `1`-homogeneous roots `higherOrderCurvatureRoot` (`Hᵣ^{1/r}`), the Lorentz cone `lorentzCone` (`Γ₂`), Gårding components `gardingPositiveComponent`, and the admissible curvature class `IsAdmissibleCurvatureFun` (`IsAdmissibleCurvatureTypeI` and `IsAdmissibleCurvatureTypeII`, requiring openness of `Γ`, continuity on `closure Γ`, vanishing on `frontier Γ`, and strict coordinate ellipticity on `Γ`), with admissibility of `H`, `H₁`, `H₂^{1/2}` and sharpness counterexamples.

**Main declarations**

- `HypersurfaceRigidity.orderedTupleSet`, `HypersurfaceRigidity.positiveOrthant`, `HypersurfaceRigidity.convex_orderedTupleSet`, `HypersurfaceRigidity.convex_positiveOrthant`, `HypersurfaceRigidity.zero_mem_frontier_positiveOrthant`.
- `HypersurfaceRigidity.normalizedMeanCurvatureFun`, `HypersurfaceRigidity.higherOrderCurvature`, `HypersurfaceRigidity.higherOrderCurvatureRoot`, `HypersurfaceRigidity.higherOrderCurvature_two_eq`, `HypersurfaceRigidity.concaveOn_higherOrderCurvatureRoot_one`, `HypersurfaceRigidity.concaveOn_higherOrderCurvatureRoot_self`.
- `HypersurfaceRigidity.lorentzCone`, `HypersurfaceRigidity.mem_lorentzCone_iff_norm_lt_sum`, `HypersurfaceRigidity.convex_lorentzCone`, `HypersurfaceRigidity.gardingPositiveComponent`, `HypersurfaceRigidity.concaveOn_higherOrderCurvatureRoot_two`, `HypersurfaceRigidity.lorentzCone_eq_gardingPositiveComponent`.
- `HypersurfaceRigidity.IsAdmissibleCurvatureTypeI`, `HypersurfaceRigidity.IsAdmissibleCurvatureTypeII`, `HypersurfaceRigidity.IsAdmissibleCurvatureFun`, `HypersurfaceRigidity.higherOrderCurvature_perm`, `HypersurfaceRigidity.higherOrderCurvatureRoot_perm`, `HypersurfaceRigidity.isAdmissibleCurvatureFun_normalizedMeanCurvatureFun`, `HypersurfaceRigidity.isAdmissibleCurvatureFun_higherOrderCurvatureRoot_one`, `HypersurfaceRigidity.isAdmissibleCurvatureFun_higherOrderCurvatureRoot_two`, `HypersurfaceRigidity.not_isAdmissibleCurvatureFun_zero`, `HypersurfaceRigidity.not_isAdmissibleCurvatureFun_const`, `HypersurfaceRigidity.higherOrderCurvatureRoot_two_not_differentiableAt_zero`, `HypersurfaceRigidity.not_isAdmissibleCurvatureTypeII_jump_on_positiveOrthant`, `HypersurfaceRigidity.not_isAdmissibleCurvatureTypeII_asymmetric_linear`.

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Caffarelli, Nirenberg & Spruck 1985](https://doi.org/10.1007/bf02392544), *The Dirichlet problem for nonlinear second order elliptic equations, III: Functions of the eigenvalues of the Hessian*; [Gårding 1959](https://doi.org/10.1512/iumj.1959.8.58061), *An Inequality for Hyperbolic Polynomials*


### Concentric-Ball and Radial-Graph Stability from Directional Approximate Symmetry

`PaperLib.Geometry.HypersurfaceRigidity.DirectionalStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HypersurfaceRigidity/DirectionalStability.lean) · 2 public theorems · 0 definitions · 1,394 lines

Deduction under standard Lean axioms of quantitative concentric-ball containment and linear `C^1` radial-graph hypersurface diffeomorphism bounds from uniform directional approximate reflection symmetry across critical moving hyperplanes, following Ciraolo–Vezzoni (2018, §4.2).

**Main declarations**

- `HypersurfaceRigidity.abs_inner_coordCenter_sub_criticalMovingParam_le`: bound `|⟪c, ω⟫ - criticalMovingParam Ω ω| ≤ ((n + 2) / 2) * C₁ * oscillationOn H (frontier Ω)` relating the coordinate critical center `c` to every directional critical hyperplane.
- `HypersurfaceRigidity.exists_concentric_radial_graph_of_directional_symmetry`: deduction of concentric-ball containment and `C^1` radial-graph hypersurface diffeomorphism bounds from uniform directional approximate reflection symmetry under standard Lean axioms.

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Ciraolo & Vezzoni 2018](https://doi.org/10.4171/jems/766), *A sharp quantitative version of Alexandrov's theorem via the method of moving planes*; [Alexandrov 1962](https://doi.org/10.1007/bf02413056), *A characteristic property of spheres*


### Euclidean `C^2` Bounded Domains, Perimeter, and Volume

`PaperLib.Geometry.HypersurfaceRigidity.EuclideanDomains` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HypersurfaceRigidity/EuclideanDomains.lean) · 55 public theorems · 9 definitions · 634 lines

Flags: 2 formalization caveats

Euclidean geometric measure theory (`n`-perimeter and `(n + 1)`-volume), spheres, balls, and `C^2` bounded open sets and connected domains on `EuclideanSpace ℝ (Fin (n + 1))`.

**Main declarations**

- `HypersurfaceRigidity.euclideanPerimeter`, `HypersurfaceRigidity.euclideanVolume`, `HypersurfaceRigidity.unitBallVolume`, `HypersurfaceRigidity.unitBallPerimeter`, `HypersurfaceRigidity.unitBallPerimeter_eq_succ_mul_unitBallVolume`: Euclidean `n`-perimeter, `(n + 1)`-volume, scaling/isometry laws, and `P(B_1) = (n + 1) |B_1|`.
- `HypersurfaceRigidity.IsSphere`, `HypersurfaceRigidity.IsOpenBall`, `HypersurfaceRigidity.IsEmbeddedSphereImage`, `HypersurfaceRigidity.IsC2BoundedOpen`, `HypersurfaceRigidity.IsC2BoundedDomain`, `HypersurfaceRigidity.isOpenBall_of_isC2BoundedDomain_of_isSphere_frontier`: spheres, balls, `C^2` bounded open sets/domains, and topological ball recovery from spheres.
- `HypersurfaceRigidity.IsC2BoundedOpen.euclideanVolume_pos`, `HypersurfaceRigidity.IsC2BoundedOpen.frontier_nonempty`, `HypersurfaceRigidity.IsC2BoundedOpen.isCompact_frontier`, `HypersurfaceRigidity.IsC2BoundedOpen.measure_frontier_lt_top`, `HypersurfaceRigidity.IsC2BoundedOpen.euclideanPerimeter_pos`: positivity and finiteness of volume and boundary `μHE[n]`-perimeter on `C^2` bounded open sets.

**Sources**: [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Alexandrov 1962](https://doi.org/10.1007/bf02413056), *A characteristic property of spheres*


### Outward Unit Normals, Euclidean Mean Curvature, and Enclosing-Sphere Positivity

`PaperLib.Geometry.HypersurfaceRigidity.EuclideanMeanCurvature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HypersurfaceRigidity/EuclideanMeanCurvature.lean) · 22 public theorems · 4 definitions · 734 lines

Intrinsic uniqueness, existence, and continuity of outward unit normals and unnormalized/normalized mean curvature on `C^2` bounded open sets in `ℝ^{n+1}`, together with the sharp enclosing-sphere lower bound `H(x₀) ≥ n / R > 0` at every boundary point maximizing distance to an interior point.

**Main declarations**

- `HypersurfaceRigidity.IsOutwardUnitNormal`, `HypersurfaceRigidity.HasMeanCurvature`, `HypersurfaceRigidity.HasNormalizedMeanCurvature`: outward unit normals and unnormalized/normalized Euclidean mean curvature.
- `HypersurfaceRigidity.IsOutwardUnitNormal.eqOn_frontier`, `HypersurfaceRigidity.HasMeanCurvature.eqOn_frontier`, `HypersurfaceRigidity.IsC2BoundedOpen.exists_hasMeanCurvature`, `HypersurfaceRigidity.HasMeanCurvature.continuousOn_frontier`: intrinsic uniqueness, existence, and boundary continuity of `(ν, H)`.
- `HypersurfaceRigidity.IsC2BoundedOpen.enclosing_sphere_meanCurvature_ge`, `HypersurfaceRigidity.IsC2BoundedOpen.exists_pos_meanCurvature`: sharp enclosing-sphere bound `ν(x₀) = R⁻¹ • (x₀ - c)` and `n / R ≤ H(x₀)`, yielding `∃ x₀ ∈ frontier Ω, 0 < H x₀` for `n ≥ 1`.

**Sources**: [Lee 2018](https://doi.org/10.1007/978-3-319-91755-9), *Introduction to Riemannian Manifolds*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Heintze & Karcher 1978](https://doi.org/10.24033/asens.1354), *A general comparison theorem with applications to volume estimates for submanifolds*; [Alexandrov 1962](https://doi.org/10.1007/bf02413056), *A characteristic property of spheres*


### The Heintze–Karcher–Ros Inequality, Almgren's Principle, and Alexandrov's Theorem

`PaperLib.Geometry.HypersurfaceRigidity.HeintzeKarcherAlmgren` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HypersurfaceRigidity/HeintzeKarcherAlmgren.lean) · 27 public theorems · 1 definitions · 711 lines

Standard Lean axioms Ros–Reilly torsion rigidity (`isOpenBall_of_satisfiesRosReillyEquality`), base cases, and hypothesis-sharpness counterexamples, together with standard Lean axioms proofs of the Minkowski flux identities, the Heintze–Karcher–Ros inequality and ball rigidity (`heintze_karcher_ros`), Almgren's mean-curvature isoperimetric principle (`almgren_isoperimetric_principle`), and their consequences (Alexandrov's soap bubble theorem, zero-deficit characterization `δ(Ω, H) = 0 ↔ IsOpenBall Ω`, the embedded Hopf conjecture, and normalized Almgren principle).

**Main declarations**

- `HypersurfaceRigidity.SatisfiesRosReillyEquality`, `HypersurfaceRigidity.satisfiesRosReillyEquality_ball`, `HypersurfaceRigidity.not_satisfiesRosReillyEquality_zero`, `HypersurfaceRigidity.isOpenBall_of_satisfiesRosReillyEquality`, `HypersurfaceRigidity.exists_torsion_satisfiesRosReillyEquality_iff_isOpenBall`: standard Lean axioms Ros–Reilly torsion characterization of open Euclidean balls.
- `HypersurfaceRigidity.heintzeKarcher_eq_of_isOpenBall`, `HypersurfaceRigidity.almgren_equality_unitBall`, `HypersurfaceRigidity.almgren_strict_ineq_large_ball`, `HypersurfaceRigidity.exists_small_ball_perimeter_lt_unitBallPerimeter`, `HypersurfaceRigidity.two_disjoint_balls_heintzeKarcher_eq_not_isOpenBall`, `HypersurfaceRigidity.almgren_equality_counterexample_dim_zero`: base-case (under standard Lean axioms) witnesses and connectedness/dimension sharpness counterexamples.
- `HypersurfaceRigidity.heintze_karcher_ros`, `HypersurfaceRigidity.almgren_isoperimetric_principle`: standard Lean axioms proofs of the Minkowski identities / Heintze–Karcher–Ros rigidity and Almgren's mean-curvature isoperimetric principle.
- `HypersurfaceRigidity.minkowski_first_identity`, `HypersurfaceRigidity.minkowski_second_identity`, `HypersurfaceRigidity.heintzeKarcher_inequality`, `HypersurfaceRigidity.heintzeKarcher_eq_iff_isOpenBall`, `HypersurfaceRigidity.heintzeKarcher_eq_iff_exists_torsion_rosReilly`, `HypersurfaceRigidity.heintzeKarcherDeficit_nonneg`, `HypersurfaceRigidity.heintzeKarcherDeficit_eq_zero_iff_isOpenBall`, `HypersurfaceRigidity.alexandrov_soap_bubble_rigidity`, `HypersurfaceRigidity.alexandrov_soap_bubble`, `HypersurfaceRigidity.const_meanCurvature_iff_isOpenBall`, `HypersurfaceRigidity.cmcDeficit_eq_zero_iff_isOpenBall`, `HypersurfaceRigidity.isEmbeddedSphereImage_of_const_meanCurvature`, `HypersurfaceRigidity.almgren_isoperimetric_normalized`: Minkowski, Alexandrov, Hopf, and normalized Almgren consequences under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Proved under standard Lean axioms. First and second Minkowski integral flux identities together with the Heintze-Karcher-Ros volume inequality and Euclidean ball equality characterization on C^2 bounded domains. (1 declaration; Heintze & Karcher 1978; Ros 1987)
- *theorem, exact match* — Proved under standard Lean axioms. Almgren's mean-curvature isoperimetric principle bounding boundary perimeter from below by unit-ball perimeter when unnormalized mean curvature is at most n, with equality iff Omega is a unit ball. (1 declaration; Almgren 1985; Kleiner 1992)
- *theorem, close match* — Standard Lean axioms corollaries deriving Alexandrov's soap bubble theorem, Heintze-Karcher and CMC zero-deficit characterizations, the embedded Hopf theorem, and normalized Almgren perimeter bounds. (14 declarations; Alexandrov 1962; Heintze & Karcher 1978; Ros 1987; Almgren 1985)

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Heintze & Karcher 1978](https://doi.org/10.24033/asens.1354), *A general comparison theorem with applications to volume estimates for submanifolds*; [Ros 1987](https://doi.org/10.4171/rmi/58), *Compact Hypersurfaces with Constant Higher Order Mean Curvatures*; [Almgren 1985](https://doi.org/10.1090/s0273-0979-1985-15393-5), *Optimal isoperimetric inequalities*; [Kleiner 1992](https://doi.org/10.1007/bf02100598), *An isoperimetric comparison theorem*; [Alexandrov 1962](https://doi.org/10.1007/bf02413056), *A characteristic property of spheres*


### Immersed Constant-Mean-Curvature Hypersurfaces and the Planar Counterexample

`PaperLib.Geometry.HypersurfaceRigidity.ImmersedCMC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HypersurfaceRigidity/ImmersedCMC.lean) · 39 public theorems · 12 definitions · 916 lines

Coupled `C^2` oriented hypersurface immersions `(ι, N) : M → ℝ^{n+1}`, shape-operator curvatures `H = \mathrm{tr}(S)` and `|A|^2 = \mathrm{tr}(S^2)`, induced Riemannian area measures, Barbosa–do Carmo volume-preserving stability, enclosing-sphere nonvanishing of mean curvature on compact nonempty immersions (`n ≥ 1`), and the standard Lean axioms planar double-circle refutation of Hopf's question in dimension `n = 1`.

**Main declarations**

- `HypersurfaceRigidity.IsC2ImmersionChart`, `HypersurfaceRigidity.IsC2OrientedImmersion`, `HypersurfaceRigidity.HasImmersionCurvature`, `HypersurfaceRigidity.HasImmersionMeanCurvature`, `HypersurfaceRigidity.HasImmersionGradSq`, `HypersurfaceRigidity.chartGramMatrix`, `HypersurfaceRigidity.chartAreaDensity`, `HypersurfaceRigidity.IsImmersionAreaMeasure`, `HypersurfaceRigidity.IsVolumePreservingStableImmersion`, `HypersurfaceRigidity.HopfQuestionFor`: coupled `C^2` oriented immersions, shape-operator curvatures, intrinsic squared gradient, area measure, volume-preserving Jacobi stability, and Hopf's question in dimension `n`.
- `HypersurfaceRigidity.hasImmersionCurvature_unique`, `HypersurfaceRigidity.hasImmersionMeanCurvature_unique`, `HypersurfaceRigidity.hasImmersionGradSq_unique`, `HypersurfaceRigidity.hasImmersionGradSq_nonneg`, `HypersurfaceRigidity.isC2OrientedImmersion_sphere`, `HypersurfaceRigidity.hasImmersionCurvature_sphere`, `HypersurfaceRigidity.hasImmersionMeanCurvature_sphere`, `HypersurfaceRigidity.isVolumePreservingStableImmersion_hyperplane`, `HypersurfaceRigidity.not_isC2OrientedImmersion_unit`: intrinsic uniqueness, nonnegativity, and sphere, hyperplane, and one-point witnesses.
- `HypersurfaceRigidity.exists_immersionMeanCurvature_ne_zero_of_compact`, `HypersurfaceRigidity.exists_ne_zero_const_immersionMeanCurvature_iff`, `HypersurfaceRigidity.hopfQuestionFor_iff_forall_const`: enclosing-sphere proof that every compact nonempty `C^2` oriented immersion (`n ≥ 1`) has a point of nonzero mean curvature, eliminating the `c ≠ 0` side condition for constant `H`.
- `HypersurfaceRigidity.planarDoubleCircle`, `HypersurfaceRigidity.connectedSpace_unitCircle`, `HypersurfaceRigidity.isC2OrientedImmersion_planarDoubleCircle`, `HypersurfaceRigidity.hasImmersionCurvature_planarDoubleCircle`, `HypersurfaceRigidity.hasImmersionMeanCurvature_planarDoubleCircle`, `HypersurfaceRigidity.not_injective_planarDoubleCircle`, `HypersurfaceRigidity.not_isEmbeddedSphereImage_planarDoubleCircle`, `HypersurfaceRigidity.not_hopfQuestionFor_one`: the planar double-covering immersion `S^1 → ℝ^2` with `H ≡ 1` and `|A|^2 ≡ 1` refuting `HopfQuestionFor 1` under standard Lean axioms.

**Sources**: [Lee 2018](https://doi.org/10.1007/978-3-319-91755-9), *Introduction to Riemannian Manifolds*; [Hopf 1989](https://doi.org/10.1007/3-540-39482-6), *Differential Geometry in the Large*; [Barbosa & Carmo 1984](https://doi.org/10.1007/bf01215045), *Stability of hypersurfaces with constant mean curvature*; [Hopf 1950](https://doi.org/10.1002/mana.3210040122), *Über Flächen mit einer Relation zwischen den Hauptkrümmungen. Meinem Lehrer Erhard Schmidt in Verehrung und Freundschaft zum 75. Geburtstag gewidmet*


### Moving-Plane Geometry, Touching Balls, and Coordinate Central Inversion

`PaperLib.Geometry.HypersurfaceRigidity.MovingPlaneGeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HypersurfaceRigidity/MovingPlaneGeometry.lean) · 77 public theorems · 16 definitions · 973 lines

Flags: 3 formalization caveats

Reusable Layer 3 geometric infrastructure (`namespace HypersurfaceRigidity`) for Alexandrov's method of moving planes in real inner product spaces and finite-dimensional Euclidean spaces: affine moving hyperplanes and caps, linear and affine orthogonal reflections, initial and critical moving-plane parameters with exact ball evaluations, interior and boundary critical tangency predicates, uniform interior/exterior touching balls (ball satisfaction, radius monotonicity, and unit-cube corner failure), setwise oscillation, the divergence-form Euclidean graph mean curvature operator, and composition of coordinate hyperplane reflections as central point inversion with iterated approximate central symmetry.

**Main declarations**

- `HypersurfaceRigidity.movingHyperplane`, `HypersurfaceRigidity.movingCap`, `HypersurfaceRigidity.reflectHyperplane`, `HypersurfaceRigidity.reflectLinear`, `HypersurfaceRigidity.reflectHyperplaneIsometryEquiv`: affine hyperplanes, moving caps, and orthogonal reflections bundled as isometric equivalences.
- `HypersurfaceRigidity.initialTangentParam`, `HypersurfaceRigidity.admissibleMovingParams`, `HypersurfaceRigidity.criticalMovingParam`, `HypersurfaceRigidity.initialTangentParam_ball`, `HypersurfaceRigidity.reflectHyperplane_movingCap_ball_subset_iff`, `HypersurfaceRigidity.admissibleMovingParams_ball`, `HypersurfaceRigidity.criticalMovingParam_ball`, `HypersurfaceRigidity.IsInteriorCriticalTangency`, `HypersurfaceRigidity.IsBoundaryCriticalTangency`: critical moving-plane parameters, exact ball evaluations, and interior/boundary critical tangency predicates.
- `HypersurfaceRigidity.HasTouchingBallCondition`, `HypersurfaceRigidity.hasTouchingBallCondition_ball`, `HypersurfaceRigidity.hasTouchingBallCondition_mono`, `HypersurfaceRigidity.openUnitCube`, `HypersurfaceRigidity.not_hasTouchingBallCondition_unitCube`: uniform interior/exterior touching-ball condition, ball satisfaction, monotonicity, and polyhedral corner failure.
- `HypersurfaceRigidity.oscillationOn`, `HypersurfaceRigidity.graphMeanCurvatureOp`, `HypersurfaceRigidity.graphMeanCurvatureOp_const`, `HypersurfaceRigidity.graphMeanCurvatureOp_affine`, `HypersurfaceRigidity.graphMeanCurvatureOp_lowerHemisphere`: setwise oscillation and the divergence-form Euclidean graph mean curvature operator.
- `HypersurfaceRigidity.coordCenter`, `HypersurfaceRigidity.mem_iInter_coordHyperplanes_iff`, `HypersurfaceRigidity.coordReflectionComp`, `HypersurfaceRigidity.coordReflectionComp_eq_pointReflection`, `HypersurfaceRigidity.approximate_central_symmetry_of_coord_reflections`, `HypersurfaceRigidity.approximate_central_symmetry_unitSphere`: coordinate hyperplane centers, central point inversion from coordinate reflections, and iterated approximate central symmetry.

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Alexandrov 1962](https://doi.org/10.1007/bf02413056), *A characteristic property of spheres*; [Ciraolo & Vezzoni 2018](https://doi.org/10.4171/jems/766), *A sharp quantitative version of Alexandrov's theorem via the method of moving planes*


### Nonlocal $s$-Perimeter and Fractional Mean Curvature

`PaperLib.Geometry.HypersurfaceRigidity.NonlocalPerimeter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HypersurfaceRigidity/NonlocalPerimeter.lean) · 55 public theorems · 16 definitions · 1,328 lines

Flags: 3 formalization caveats

Euclidean theory of the nonlocal $s$-perimeter functional, principal-value fractional mean curvature ($\omega_{n-2}$-normalized for `2 ≤ n` and unnormalized for `1 ≤ n`), boundary divergence representation, existence and positivity of constant nonlocal mean curvature on balls for $s \in (0, 1/2)$, $C^{1,\gamma}$ bounded open sets, the one-dimensional nonlocal Alexandrov characterisation for preconnected sets, and strict non-constancy on two disjoint balls.

**Main declarations**

- `nonlocalPerimeter`, `signedIndicator`, `unitSphereArea`, `unitSphereArea_pos`.
- `nonlocalMeanCurvatureUnnormTrunc`, `nonlocalMeanCurvatureTrunc`, `HasNonlocalMeanCurvatureUnnorm`, `HasNonlocalMeanCurvature`, `nonlocalMeanCurvature`, `nonlocalMeanCurvature_ball_const_on_sphere`, `exists_hasNonlocalMeanCurvatureUnnorm_ball`, `exists_hasNonlocalMeanCurvature_ball`.
- `nonlocalMeanCurvatureBoundary`, `nonlocalDivField`, `div_nonlocalDivField`, `integrableOn_signedIndicator_div_norm_rpow`.
- `nonlocalMeanCurvatureUnnormTrunc_two_disjoint_balls_sub_eq`, `nonlocalMeanCurvatureTrunc_two_disjoint_balls_sub_eq`, `nonlocalMeanCurvatureUnnorm_two_disjoint_balls_lt`, `nonlocalMeanCurvature_two_disjoint_balls_lt`, `not_constant_nonlocalMeanCurvatureUnnorm_two_disjoint_balls`, `not_constant_nonlocalMeanCurvature_two_disjoint_balls`, `hasNonlocalMeanCurvature_halfSpace_zero`, `not_exists_hasNonlocalMeanCurvature_empty`.
- `IsC1HolderBoundedOpen`, `isC1HolderBoundedOpen_ball`, `isC1HolderBoundedOpen_two_disjoint_balls`, `nonlocal_alexandrov_unnorm_dim_one`, `two_disjoint_balls_isC1HolderBoundedOpen_and_not_const_nonlocal`, `two_disjoint_balls_isC1HolderBoundedOpen_and_not_const_nonlocalUnnorm`.

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Caffarelli, Roquejoffre & Savin 2010](https://doi.org/10.1002/cpa.20331), *Nonlocal minimal surfaces*; [Ciraolo, Figalli, Maggi & Novaga 2016](https://doi.org/10.1515/crelle-2015-0088), *Rigidity and sharp stability estimates for hypersurfaces with constant and almost-constant nonlocal mean curvature*; [Cabré, Fall, Solà-Morales & Weth 2018](https://doi.org/10.1515/crelle-2015-0117), *Curves and surfaces with constant nonlocal mean curvature: Meeting Alexandrov and Delaunay*


### Quantitative Moving-Plane Stability in Euclidean Space

`PaperLib.Geometry.HypersurfaceRigidity.QuantitativeMovingPlanes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HypersurfaceRigidity/QuantitativeMovingPlanes.lean) · 29 public theorems · 2 definitions · 949 lines

Flags: 5 results depend on megatheorems

Euclidean quantitative Alexandrov stability via the method of moving planes (Ciraolo–Vezzoni), normalized mean curvature continuity and oscillation guards, directional approximate reflection symmetry across critical moving hyperplanes, standard Lean axioms synthesis of approximate central point inversion about the coordinate critical center, concentric-annulus Hausdorff proximity to the midpoint sphere, standard Lean axioms disconnected two-ball sharpness counterexamples, and `@[megatheorem_corollary]` consequences derived from `ciraolo_roncoroni_vezzoni_spaceForm_linear`.

**Main declarations**

- `HypersurfaceRigidity.HasNormalizedMeanCurvature.isOutwardUnitNormal`, `HypersurfaceRigidity.HasNormalizedMeanCurvature.eqOn_frontier`, `HypersurfaceRigidity.HasNormalizedMeanCurvature.continuousOn_frontier`, `HypersurfaceRigidity.HasNormalizedMeanCurvature.bddAbove_image_frontier`, `HypersurfaceRigidity.HasNormalizedMeanCurvature.bddBelow_image_frontier`, `HypersurfaceRigidity.HasNormalizedMeanCurvature.oscillationOn_frontier_nonneg`, `HypersurfaceRigidity.oscillationOn_normalized_eq`: normalized mean curvature uniqueness, boundary continuity, compactness boundedness guards, and unnormalized-to-normalized oscillation scaling.
- `HypersurfaceRigidity.DirectionalApproxSymmetry`, `HypersurfaceRigidity.directionalApproxSymmetry_iff`, `HypersurfaceRigidity.directionalApproxSymmetry_ball`, `HypersurfaceRigidity.not_directionalApproxSymmetry_neg_const`, `HypersurfaceRigidity.not_directionalApproxSymmetry_const_normal_ball`, `HypersurfaceRigidity.central_approx_symmetry_of_directional`: directional approximate reflection symmetry across critical moving hyperplanes and standard Lean axioms iterated synthesis of central point-inversion symmetry about `coordCenter`.
- `HypersurfaceRigidity.CiraoloVezzoniStabilityConclusion`, `HypersurfaceRigidity.ciraoloVezzoniStabilityConclusion_iff`, `HypersurfaceRigidity.ciraoloVezzoniStabilityConclusion_ball`, `HypersurfaceRigidity.not_ciraoloVezzoniStabilityConclusion_empty`, `HypersurfaceRigidity.exists_sphere_nonempty_homeomorph_of_ciraoloVezzoniStabilityConclusion`, `HypersurfaceRigidity.frontier_subset_annulus_of_concentric_balls`, `HypersurfaceRigidity.hausdorffDist_frontier_sphere_le_of_concentric_balls`, `HypersurfaceRigidity.hausdorffDist_frontier_innerSphere_le_of_concentric_balls`, `HypersurfaceRigidity.hausdorffDist_frontier_midSphere_le_of_concentric_balls`, `HypersurfaceRigidity.exists_sphere_hausdorffDist_le_of_ciraoloVezzoniStabilityConclusion`, `HypersurfaceRigidity.not_ciraoloVezzoniStabilityConclusion_of_disjoint_balls`, `HypersurfaceRigidity.not_ciraoloVezzoniStabilityConclusion_two_disjoint_balls`, `HypersurfaceRigidity.ciraolo_vezzoni_joint_hypotheses_ball`: concentric-ball and linear `C^1` radial-graph stability conclusion, midpoint-sphere Hausdorff bounds, standard Lean axioms disconnected two-ball sharpness counterexamples, and joint intended-domain ball hypothesis verification.
- `HypersurfaceRigidity.ciraolo_vezzoni_directional`, `HypersurfaceRigidity.ciraolo_vezzoni_euclidean`, `HypersurfaceRigidity.ciraolo_vezzoni_central_symmetry`, `HypersurfaceRigidity.ciraolo_vezzoni_hausdorff_midSphere`, `HypersurfaceRigidity.ciraolo_vezzoni_unnormalized`: `@[megatheorem_corollary]` quantitative moving-plane directional reflection symmetry, sharp Euclidean stability, central-inversion, midpoint-sphere Hausdorff, and unnormalized mean curvature corollaries derived from `ciraolo_roncoroni_vezzoni_spaceForm_linear`.

**Literature-linked results**

- *theorem, exact match* — Megatheorem corollary derived under standard Lean axioms from ciraolo_roncoroni_vezzoni_spaceForm_linear via EuclideanPrincipalCurvatures and SpaceFormBridge. (1 declaration; Ciraolo & Vezzoni 2018; Ciraolo, Roncoroni & Vezzoni 2021)
- *theorem, close match* — Megatheorem corollaries deriving sharp concentric-ball pinching, C^1 radial normal-graph bounds, approximate central inversion, and midpoint-sphere Hausdorff proximity. (4 declarations; Ciraolo & Vezzoni 2018)

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Ciraolo & Vezzoni 2018](https://doi.org/10.4171/jems/766), *A sharp quantitative version of Alexandrov's theorem via the method of moving planes*; [Ciraolo, Roncoroni & Vezzoni 2021](https://doi.org/10.1007/s10231-021-01069-7), *Quantitative stability for hypersurfaces with almost constant curvature in space forms*; [Alexandrov 1962](https://doi.org/10.1007/bf02413056), *A characteristic property of spheres*


### Geodesic Balls, Boundary Spheres, Area, Touching Balls, and Principal Curvatures in Space Forms

`PaperLib.Geometry.HypersurfaceRigidity.SpaceFormBalls` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HypersurfaceRigidity/SpaceFormBalls.lean) · 14 public theorems · 11 definitions · 1,208 lines

Verification (under standard Lean axioms) of geodesic balls in all three simply connected model space forms `SpaceForm k n` (`ℝⁿ`, `ℍⁿ`, `𝕊ⁿ₊`) for `2 ≤ n`:

- frontier identification `frontier (spaceFormBall c r) = spaceFormSphere c r`;
- positive finite `(n - 1)`-dimensional Riemannian hypersurface area `0 < spaceFormHypersurfaceArea k n (frontier (spaceFormBall c r))` and `spaceFormHypersurfaceAreaENNReal k n (frontier (spaceFormBall c r)) < ⊤`;
- coupled `C²` principal-curvature package `HasSpaceFormPrincipalCurvatures` with constant positive principal curvatures `r⁻¹` (in `ℝⁿ`), `cosh r / sinh r` (in `ℍⁿ`), and `cos r / sin r` (in `𝕊ⁿ_+`);
- uniform compact geodesic touching-ball condition `HasSpaceFormTouchingBallCondition` (for `0 < ρ ≤ r` in `ℝⁿ` and `ℍⁿ`, and for `0 < ρ ≤ r` with `r + 2 * ρ < π / 2` in `𝕊ⁿ_+`).

**Main declarations**

- `HypersurfaceRigidity.frontier_spaceFormBall_euclidean`, `HypersurfaceRigidity.spaceFormHypersurfaceAreaENNReal_euclidean_sphere_lt_top`, `HypersurfaceRigidity.spaceFormHypersurfaceArea_euclidean_sphere_pos`, `HypersurfaceRigidity.hasSpaceFormPrincipalCurvatures_euclidean_ball`: Euclidean geodesic ball frontier, area, and principal curvatures `r⁻¹`.
- `HypersurfaceRigidity.frontier_spaceFormBall_hyperbolic_origin`, `HypersurfaceRigidity.spaceFormHypersurfaceAreaENNReal_hyperbolic_sphere_lt_top`, `HypersurfaceRigidity.spaceFormHypersurfaceArea_hyperbolic_sphere_pos`, `HypersurfaceRigidity.hasSpaceFormPrincipalCurvatures_hyperbolic_ball`, `HypersurfaceRigidity.hasSpaceFormTouchingBallCondition_hyperbolic_ball`: hyperbolic geodesic ball frontier, area, principal curvatures `coth r`, and touching balls.
- `HypersurfaceRigidity.frontier_spaceFormBall_openHemisphere_northPole`, `HypersurfaceRigidity.spaceFormHypersurfaceAreaENNReal_openHemisphere_sphere_lt_top`, `HypersurfaceRigidity.spaceFormHypersurfaceArea_openHemisphere_sphere_pos`, `HypersurfaceRigidity.hasSpaceFormPrincipalCurvatures_openHemisphere_ball`, `HypersurfaceRigidity.hasSpaceFormTouchingBallCondition_openHemisphere_ball`: open-hemisphere geodesic ball frontier, area, principal curvatures `cot r`, and touching balls.

**Sources**: [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Lee 2018](https://doi.org/10.1007/978-3-319-91755-9), *Introduction to Riemannian Manifolds*; [Ciraolo & Vezzoni 2020](https://doi.org/10.1512/iumj.2020.69.7952), *Quantitative stability for hypersurfaces with almost constant mean curvature in the hyperbolic space*; [Heintze & Karcher 1978](https://doi.org/10.24033/asens.1354), *A general comparison theorem with applications to volume estimates for submanifolds*


### Space-Form Hypersurface Area, Touching Balls, and Coupled Principal Curvatures

`PaperLib.Geometry.HypersurfaceRigidity.SpaceFormHypersurface` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HypersurfaceRigidity/SpaceFormHypersurface.lean) · 20 public theorems · 7 definitions · 430 lines

Flags: 1 formalization caveat

Intrinsic hypersurface geometry in the unified model space forms `SpaceForm k n` (`ℝⁿ`, `ℍⁿ`, `𝕊ⁿ₊`): connectedness and non-compactness of ambient space forms (`1 ≤ n`), stereographic Poincaré ball coordinates `poincareBallMap`, extended-real and real `(n - 1)`-dimensional Riemannian hypersurface area (`spaceFormHypersurfaceAreaENNReal`, `spaceFormHypersurfaceArea`), uniform interior and exterior compact geodesic touching balls `HasSpaceFormTouchingBallCondition` (coinciding with `HasTouchingBallCondition` in `ℝⁿ`), and coupled `C²` relatively compact domains `HasSpaceFormPrincipalCurvatures` with finite boundary area, continuous ordered principal curvatures, boundary compactness and nonemptiness, and Gårding-admissible boundary continuity and boundedness guards.

**Main declarations**

- `HypersurfaceRigidity.instConnectedSpaceSpaceForm`, `HypersurfaceRigidity.not_isCompact_univ_spaceForm`: connectedness of all three space forms and non-compactness of `Set.univ` for `1 ≤ n`.
- `HypersurfaceRigidity.poincareBallMap`, `HypersurfaceRigidity.poincareBallMap_apply`, `HypersurfaceRigidity.poincareBallMap_hypOrigin`: stereographic Poincaré ball coordinate map.
- `HypersurfaceRigidity.spaceFormHypersurfaceAreaENNReal`, `HypersurfaceRigidity.spaceFormHypersurfaceArea`, `HypersurfaceRigidity.spaceFormHypersurfaceArea_def`, `HypersurfaceRigidity.spaceFormHypersurfaceArea_nonneg`, `HypersurfaceRigidity.spaceFormHypersurfaceArea_euclidean`: extended-real and real intrinsic `(n - 1)`-dimensional Riemannian hypersurface area.
- `HypersurfaceRigidity.HasSpaceFormTouchingBallCondition`, `HypersurfaceRigidity.hasSpaceFormTouchingBallCondition_iff`, `HypersurfaceRigidity.hasSpaceFormTouchingBallCondition_euclidean_iff`, `HypersurfaceRigidity.not_hasSpaceFormTouchingBallCondition_of_nonpos`, `HypersurfaceRigidity.hasSpaceFormTouchingBallCondition_euclidean_ball`: compact geodesic touching-ball condition and Euclidean specialization.
- `HypersurfaceRigidity.HasSpaceFormPrincipalCurvatures`, `HypersurfaceRigidity.hasSpaceFormPrincipalCurvatures_iff`, `HypersurfaceRigidity.not_hasSpaceFormPrincipalCurvatures_empty`, `HypersurfaceRigidity.HasSpaceFormPrincipalCurvatures.isCompact_frontier`, `HypersurfaceRigidity.HasSpaceFormPrincipalCurvatures.frontier_nonempty`, `HypersurfaceRigidity.HasSpaceFormPrincipalCurvatures.continuousOn_comp_frontier`, `HypersurfaceRigidity.HasSpaceFormPrincipalCurvatures.bddAbove_image_frontier`, `HypersurfaceRigidity.HasSpaceFormPrincipalCurvatures.bddBelow_image_frontier`: coupled `C²` domains with ordered principal curvatures and admissible curvature boundary guards.

**Sources**: [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Lee 2018](https://doi.org/10.1007/978-3-319-91755-9), *Introduction to Riemannian Manifolds*; [Ciraolo & Vezzoni 2020](https://doi.org/10.1512/iumj.2020.69.7952), *Quantitative stability for hypersurfaces with almost constant mean curvature in the hyperbolic space*; [Ciraolo, Roncoroni & Vezzoni 2021](https://doi.org/10.1007/s10231-021-01069-7), *Quantitative stability for hypersurfaces with almost constant curvature in space forms*


### Space-Form Models `ℝⁿ`, `ℍⁿ`, and `𝕊ⁿ₊`, Isometric Bridges, and Geodesic Balls

`PaperLib.Geometry.HypersurfaceRigidity.SpaceFormModels` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HypersurfaceRigidity/SpaceFormModels.lean) · 109 public theorems · 29 definitions · 1,235 lines

Flags: 1 formalization caveat

Unified Layer 3 differential-geometric infrastructure (`namespace HypersurfaceRigidity`) for the three simply connected constant-curvature model space forms `SpaceForm k n` (`ℝⁿ`, `ℍⁿ`, `𝕊ⁿ₊`): geodesic distances and parallel transport, isometric bridges to `SpaceForm.HyperbolicSpace n (-1)` and `SpaceForm.SphereSpace n 1` transferring the triangle inequality, geodesic balls and spheres, closed-ball compactness, tangent spaces, projections, exponential map, sphere outward normals, and intrinsic/tangential gradients.

**Main declarations**

- `HypersurfaceRigidity.minkowskiInner`, `HypersurfaceRigidity.HyperbolicSpace`, `HypersurfaceRigidity.hypOrigin`, `HypersurfaceRigidity.hypDist`, `HypersurfaceRigidity.hyperbolicToModelMetric`, `HypersurfaceRigidity.hypDist_triangle`, `HypersurfaceRigidity.hypParallelTransport`, `HypersurfaceRigidity.OpenHemisphere`, `HypersurfaceRigidity.hemisphereNorthPole`, `HypersurfaceRigidity.hemisphereDist`, `HypersurfaceRigidity.openHemisphereToSphereSpace`, `HypersurfaceRigidity.hemisphereDist_triangle`, `HypersurfaceRigidity.hemisphereParallelTransport`.
- `HypersurfaceRigidity.SpaceFormKind`, `HypersurfaceRigidity.SpaceForm`, `HypersurfaceRigidity.SpaceFormAmbient`, `HypersurfaceRigidity.spaceFormDist`, `HypersurfaceRigidity.spaceFormDist_triangle`, `HypersurfaceRigidity.spaceFormBall`, `HypersurfaceRigidity.spaceFormClosedBall`, `HypersurfaceRigidity.spaceFormSphere`, `HypersurfaceRigidity.isCompact_spaceFormClosedBall_euclidean`, `HypersurfaceRigidity.isCompact_spaceFormClosedBall_hyperbolic`, `HypersurfaceRigidity.isCompact_spaceFormClosedBall_openHemisphere`.
- `HypersurfaceRigidity.spaceFormParallelTransport`, `HypersurfaceRigidity.spaceFormVal`, `HypersurfaceRigidity.spaceFormInner`, `HypersurfaceRigidity.spaceFormTangentNorm`, `HypersurfaceRigidity.IsSpaceFormTangent`, `HypersurfaceRigidity.spaceFormTangentProj`, `HypersurfaceRigidity.spaceFormExp`, `HypersurfaceRigidity.spaceFormSphereOutwardNormal`, `HypersurfaceRigidity.minkowskiGrad`, `HypersurfaceRigidity.spaceFormGrad`, `HypersurfaceRigidity.spaceFormSphereTangentialGrad`.

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Lee 2018](https://doi.org/10.1007/978-3-319-91755-9), *Introduction to Riemannian Manifolds*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Ciraolo & Vezzoni 2020](https://doi.org/10.1512/iumj.2020.69.7952), *Quantitative stability for hypersurfaces with almost constant mean curvature in the hyperbolic space*


### Almost-CMC Functionals, Torsion Potentials, Tangential Gradients, and Frobenius Norms

`PaperLib.Geometry.HypersurfaceRigidity.TorsionDeficit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HypersurfaceRigidity/TorsionDeficit.lean) · 50 public theorems · 11 definitions · 528 lines

Flags: 5 formalization caveats

Scale-invariant almost-CMC functionals (`referenceMeanCurvature`, `cmcDeficit`, `bubblingRatio`), Dirichlet torsion potentials (`IsTorsionPotential`, `ballTorsionPotential`), the Heintze–Karcher integral and deficit, tangential gradients, hypersurface `C^k`-diffeomorphisms, and Frobenius norms.

**Main declarations**

- `HypersurfaceRigidity.referenceMeanCurvature`, `HypersurfaceRigidity.cmcDeficit`, `HypersurfaceRigidity.bubblingRatio`, `HypersurfaceRigidity.IsC2BoundedOpen.cmcDeficit_eq_zero_iff`: almost-CMC functionals, dilation laws, disjoint-ball bubbling ratios, and zero-deficit equivalence.
- `HypersurfaceRigidity.IsTorsionPotential`, `HypersurfaceRigidity.ballTorsionPotential`, `HypersurfaceRigidity.isTorsionPotential_ballTorsionPotential`, `HypersurfaceRigidity.heintzeKarcherIntegral`, `HypersurfaceRigidity.heintzeKarcherDeficit`, `HypersurfaceRigidity.heintzeKarcherDeficit_le_cmcDeficit`: torsion potentials, explicit ball verification, and Heintze–Karcher deficit bounds.
- `HypersurfaceRigidity.tangentialGrad`, `HypersurfaceRigidity.tangentialGrad_eq_of_eqOn_sphere`, `HypersurfaceRigidity.IsHypersurfaceDiffeo`, `HypersurfaceRigidity.frobeniusNormSq`, `HypersurfaceRigidity.frobeniusNorm`, `HypersurfaceRigidity.opNorm_le_frobeniusNorm`: tangential gradients, hypersurface diffeomorphisms, and Frobenius norms.

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Ciraolo & Maggi 2017](https://doi.org/10.1002/cpa.21683), *On the Shape of Compact Hypersurfaces with Almost-Constant Mean Curvature*; [Heintze & Karcher 1978](https://doi.org/10.24033/asens.1354), *A general comparison theorem with applications to volume estimates for submanifolds*; [Ros 1987](https://doi.org/10.4171/rmi/58), *Compact Hypersurfaces with Constant Higher Order Mean Curvatures*


### Touching-Ball Normal Lipschitz Continuity, Boundary Area Lower Bounds, and Hop Chains

`PaperLib.Geometry.HypersurfaceRigidity.TouchingBallBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HypersurfaceRigidity/TouchingBallBounds.lean) · 5 public theorems · 1 definitions · 569 lines

Geometric consequences of the uniform interior and exterior touching-ball condition `HasTouchingBallCondition Ω ρ` under standard Lean axioms, used in the quantitative concentric-ball and radial-graph deduction of Ciraolo–Vezzoni (2018, §4.2).

**Main declarations**

- `HypersurfaceRigidity.touchingBall_centers_of_isOutwardUnitNormal`: canonical identification `c_in = x - ρ • ν x` and `c_out = x + ρ • ν x` of the interior and exterior touching balls at every boundary point `x ∈ frontier Ω`.
- `HypersurfaceRigidity.abs_inner_sub_normal_le_of_touchingBall`, `HypersurfaceRigidity.norm_normal_sub_le_of_touchingBall`: global quadratic normal-height bound `|⟪y - x, ν x⟫| ≤ ‖y - x‖^2 / (2 ρ)` and global `(2 / ρ)` Lipschitz continuity of the outward unit normal along `frontier Ω`.
- `HypersurfaceRigidity.frontier_ball_measure_ge_of_touchingBall`: uniform local lower bound on `μHE[n] (frontier Ω ∩ ball x ρ')` under `HasTouchingBallCondition`.
- `HypersurfaceRigidity.dist_and_sub_le_of_isPreconnected_sep`: quantitative hop-chain diameter and step-oscillation bounds on preconnected metric sets whose separated finite subsets have bounded cardinality.

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Ciraolo & Vezzoni 2018](https://doi.org/10.4171/jems/766), *A sharp quantitative version of Alexandrov's theorem via the method of moving planes*; [Alexandrov 1962](https://doi.org/10.1007/bf02413056), *A characteristic property of spheres*


### Anisotropic Legendre Duality and Open Wulff Shapes

`PaperLib.Geometry.HypersurfaceRigidity.WulffDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HypersurfaceRigidity/WulffDuality.lean) · 18 public theorems · 3 definitions · 949 lines

Euler homogeneity, Legendre–Fenchel duality for `1 / 2 * F ^ 2`, `C^2` regularity of `dualNorm F` away from the origin, and connected `C^2` domain geometry of open Wulff shapes.

**Main declarations**

- `HypersurfaceRigidity.gradient_anisotropicNorm_smul_pos`, `HypersurfaceRigidity.inner_gradient_anisotropicNorm_self`, `HypersurfaceRigidity.fderiv_gradient_anisotropicNorm_self`, `HypersurfaceRigidity.fderiv_gradient_anisotropicNorm_symm`, `HypersurfaceRigidity.hessian_anisotropicNorm_orth_pos`, `HypersurfaceRigidity.dualNorm_gradient_eq_one`: Euler homogeneity, radial kernel, symmetry, tangential strict positivity of `D(∇F)`, and unit dual norm of the Cahn–Hoffman vector `∇F(x)`.
- `HypersurfaceRigidity.contDiffOn_dualNorm_sq`, `HypersurfaceRigidity.contDiffOn_dualNorm`, `HypersurfaceRigidity.hasGradientAt_dualNorm_sq_smul`, `HypersurfaceRigidity.anisotropicNorm_gradient_dualNorm`, `HypersurfaceRigidity.gradient_F_gradient_dualNorm`, `HypersurfaceRigidity.gradient_dualNorm_gradient_F`: global Legendre–Fenchel inversion of `x ↦ F(x) ∇F(x)` and `C^2` regularity and Cahn–Hoffman reciprocity of `dualNorm F` on `E \ {0}`.
- `HypersurfaceRigidity.closure_openWulff_eq_wulffShape`, `HypersurfaceRigidity.frontier_openWulff_eq`, `HypersurfaceRigidity.isPreconnected_frontier_openWulff`, `HypersurfaceRigidity.isC2BoundedDomain_openWulff`: topological and `C^2` domain properties of open Wulff shapes `{x | dualNorm F (x - x₀) < t}`.

**Sources**: [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Taylor 1978](https://doi.org/10.1090/s0002-9904-1978-14499-1), *Crystalline variational problems*; [He, Li, Ma & Ge 2009](https://doi.org/10.1512/iumj.2009.58.3515), *Compact embedded hypersurfaces with constant higher order anisotropic mean curvatures*


