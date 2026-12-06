# Hyperkahler Harmonic Morphisms

Area `PaperLib.Geometry.HyperkahlerHarmonicMorphisms` of DeepMind's PaperLib: 11 modules, 574 public theorems, 83 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BairdEells` | 13 | The Baird–Eells Formula for Horizontally Conformal Submersions |
| `FugledeIshihara` | 27 | The Fuglede–Ishihara Theorem and Lichnerowicz's Kähler Harmonicity Theorem |
| `HorizontalConformality` | 83 | Horizontal Weak Conformality, Dilation Calculus, and Conformal Submersions |
| `Hypercomplex` | 128 | Linear Hypercomplex Structures, Twistor Spheres, and Hyperhermitian Forms |
| `Hyperkahler` | 53 | Manifold Hyperkähler Structures, Hitchin's Integrability Theorem, and Twistor Kähler Spheres |
| `Kahler` | 36 | Real-Manifold Kähler Structures, Covariant Identities, and Complex-Manifold Bridge |
| `MomentMap` | 94 | Tri-Holomorphic Killing Fields and Hyperkähler Moment Map Calculus |
| `MomentMorphism` | 27 | Hyperkähler Moment Harmonic Morphisms and Open-Set Fiber Curvature Balance |
| `QuaternionicHopf` | 53 | The Euclidean Quaternionic Hopf Map as a Hyperkähler Moment Harmonic Morphism |
| `TensionField` | 47 | Tension Fields, Harmonic Maps, and Harmonic Morphisms on Riemannian Manifolds |
| `VerticalFiberTrace` | 13 | Vertical Fiber Trace and Minimal-Fiber Harmonicity for Riemannian Submersions |

### The Baird–Eells Formula for Horizontally Conformal Submersions

`PaperLib.Geometry.HyperkahlerHarmonicMorphisms.BairdEells` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HyperkahlerHarmonicMorphisms/BairdEells.lean) · 13 public theorems · 1 definitions · 788 lines

Smoothness of horizontal and vertical orthogonal projections for horizontally conformal maps, the **Baird–Eells tension-field identity** (`IsHorizontallyConformalWith.tensionField_eq`), its surface-target minimal-fiber harmonic map and harmonic morphism corollaries (`Module.finrank ℝ F = 2`), and `[Nontrivial]` witnesses on conformally rescaled planes.

**Main declarations**

- `IsHorizontallyConformalWith.starProjection_orthogonal_ker_apply`, `IsHorizontallyConformalWith.contMDiff_starProjection_orthogonal_ker`, and `IsHorizontallyConformalWith.verticalFiberTrace_eq_sum_vertical_fields`: horizontal projection smoothness and vertical-field trace formula for horizontally conformal submersions.
- `IsHorizontallyConformalWith.tensionField_eq`: the **Baird–Eells formula** `τ(φ)(x) = ((2 - finrank ℝ F) * (lam x)⁻¹) • dφ_x(∇^M lam(x)) - dφ_x(H_𝒱(x))`.
- `IsHorizontallyConformalWith.tensionField_eq_of_finrank_eq_two` and minimal-fiber surface corollaries `isHarmonicMap_iff_verticalFiberTrace_eq_zero_of_finrank_eq_two` and `isHarmonicMorphism_of_verticalFiberTrace_eq_zero_of_finrank_eq_two`: vanishing of the dilation-gradient term onto surfaces (`dim N = 2`) and minimal-fiber criteria.
- `IsHorizontallyConformalWith.expRescaledPlaneMetric`, `isHorizontallyConformalWith_and_verticalFiberTrace_ne_zero_expRescaledPlaneMetric`, and `not_isHarmonicMap_expNeg_fst_expRescaledPlaneMetric` (in `IsHorizontallyConformalWith`): non-constant-dilation and non-minimal-fiber witnesses on `WithMetric expRescaledPlaneMetric`.

**Literature-linked results**

- *theorem, exact match* — General Baird-Eells tension-field identity and equivalence between harmonicity and minimal fibers when target dimension is two. (4 declarations; Baird & Eells 1981; Baird & Wood 2003)

**Sources**: [Baird & Eells 1981](https://doi.org/10.1007/bfb0096222), *A conservation law for harmonic maps*; [Baird & Wood 2003](https://doi.org/10.1093/acprof:oso/9780198503620.001.0001), *Harmonic Morphisms Between Riemannian Manifolds*; [O'Neill 1966](https://doi.org/10.1307/mmj/1028999604), *The fundamental equations of a submersion*


### The Fuglede–Ishihara Theorem and Lichnerowicz's Kähler Harmonicity Theorem

`PaperLib.Geometry.HyperkahlerHarmonicMorphisms.FugledeIshihara` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HyperkahlerHarmonicMorphisms/FugledeIshihara.lean) · 27 public theorems · 3 definitions · 906 lines

Characterization of harmonic morphisms between Riemannian manifolds as horizontally weakly conformal harmonic maps (Fuglede 1978, Ishihara 1979), polynomial harmonic two-jets on flat inner product spaces, Lichnerowicz's Kähler harmonicity theorem for pseudoholomorphic maps between Kähler manifolds, and automatic Kähler parallelism and harmonic-morphism structure for pseudoholomorphic maps into two-dimensional Riemannian-Hermitian surfaces.

**Main declarations**

- `TauCeti.IsHorizontallyWeaklyConformalAtWith.laplaceBeltrami_comp`, `TauCeti.IsHorizontallyWeaklyConformalWith.laplaceBeltrami_comp_of_isHarmonicMap`, and `TauCeti.IsHorizontallyWeaklyConformal.isHarmonicMorphism_of_isHarmonicMap`: Laplacian intertwining and sufficiency of horizontally weakly conformal harmonic maps.
- `TauCeti.Manifold.AdmitsLocalHarmonicTwoJetsAt`, `TauCeti.Manifold.AdmitsLocalHarmonicTwoJets`, `TauCeti.Manifold.admitsLocalHarmonicTwoJets_modelSpace`, `TauCeti.Manifold.isHarmonicMorphism_iff_isHarmonicMap_and_isHorizontallyWeaklyConformal`, and `TauCeti.Manifold.isHarmonicMorphism_vectorSpace_orthonormalBasis_iff`: local harmonic two-jets, global flat-space polynomials, and the **Fuglede–Ishihara Theorem**.
- `TauCeti.IsPseudoholomorphic.mapSecondFundamentalForm_apply_right`, `TauCeti.IsPseudoholomorphic.mapSecondFundamentalForm_apply_apply_eq_neg`, and `TauCeti.IsPseudoholomorphic.isHarmonicMap`: **Lichnerowicz's Kähler harmonicity theorem**.
- `TauCeti.SmoothAlmostComplexStructure.IsRiemannianHermitian.isKahlerStructure_of_finrank_eq_two`, `TauCeti.IsPseudoholomorphic.isHorizontallyWeaklyConformal_of_finrank_eq_two`, and `TauCeti.IsPseudoholomorphic.isHarmonicMorphism_of_finrank_eq_two`: two-dimensional Kähler parallelism, Riemann-surface harmonic morphisms, and `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, exact match* — Lichnerowicz's theorem that holomorphic maps between Kahler manifolds are harmonic, and become harmonic morphisms onto Riemann surfaces. (4 declarations; Lichnerowicz 1969; Fuglede 1978; Ishihara 1979)

**Sources**: [Fuglede 1978](https://doi.org/10.5802/aif.691), *Harmonic morphisms between riemannian manifolds*; [Ishihara 1979](https://doi.org/10.1215/kjm/1250522428), *A mapping of Riemannian manifolds which preserves harmonic functions*; [Lichnerowicz 1969](https://doi.org/10.1007/bf02924136), *Applications harmoniques et variétés kÄhleriennes*; [Baird & Wood 2003](https://doi.org/10.1093/acprof:oso/9780198503620.001.0001), *Harmonic Morphisms Between Riemannian Manifolds*


### Horizontal Weak Conformality, Dilation Calculus, and Conformal Submersions

`PaperLib.Geometry.HyperkahlerHarmonicMorphisms.HorizontalConformality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HyperkahlerHarmonicMorphisms/HorizontalConformality.lean) · 83 public theorems · 11 definitions · 1,011 lines

Linear-algebraic and Riemannian-manifold theory of horizontally weakly conformal and horizontally conformal maps built on `TauCeti`'s partial-isometry, Riemannian gradient, conformal rescaling, and Riemannian submersion infrastructure.

**Main declarations**

- `ContinuousLinearMap.IsHorizontallyWeaklyConformalWith`, `IsHorizontallyWeaklyConformal`, `IsHorizontallyConformalWith`, `IsHorizontallyConformal`, `horizontalDilation`: linear horizontal conformality predicates and canonical Hilbert--Schmidt dilation.
- `ContinuousLinearMap.isHorizontallyWeaklyConformalWith_iff_comp_adjoint`, `isHorizontallyWeaklyConformalWith_iff_inner_adjoint`, `IsHorizontallyWeaklyConformalWith.unique`, `sum_bilinear_map_apply`, `sum_norm_map_sq`, `isHorizontallyConformalWith_one_iff`, `isHorizontallyConformal_of_ker_eq_bot_iff`, `IsHorizontallyWeaklyConformalWith.comp`.
- `TauCeti.IsHorizontallyWeaklyConformalAtWith`, `IsHorizontallyWeaklyConformalWith`, `IsHorizontallyWeaklyConformal`, `IsHorizontallyConformalWith`, `mgradient_comp_eq_mfderiv_adjoint`, `IsHorizontallyWeaklyConformalWith.inner_mgradient_comp`, `contMDiff_dilation_sq`, `IsHorizontallyConformalWith.contMDiff_dilation`, `isSubmersion`, `isHorizontallyConformalWith_one_iff_isRiemannianSubmersion`, `isHorizontallyConformalWith_iff_isRiemannianSubmersion_rescale`, `IsHorizontallyConformalWith.isRiemannianSubmersion_rescale`, and `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, exact match* — Identification of unit-dilation horizontally conformal maps with Riemannian submersions and conformal-rescaling equivalence. (4 declarations; Baird & Wood 2003; O'Neill 1966)

**Sources**: [Baird & Wood 2003](https://doi.org/10.1093/acprof:oso/9780198503620.001.0001), *Harmonic Morphisms Between Riemannian Manifolds*; [Fuglede 1978](https://doi.org/10.5802/aif.691), *Harmonic morphisms between riemannian manifolds*; [O'Neill 1966](https://doi.org/10.1307/mmj/1028999604), *The fundamental equations of a submersion*


### Linear Hypercomplex Structures, Twistor Spheres, and Hyperhermitian Forms

`PaperLib.Geometry.HyperkahlerHarmonicMorphisms.Hypercomplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HyperkahlerHarmonicMorphisms/Hypercomplex.lean) · 128 public theorems · 24 definitions · 1,036 lines

Fiberwise linear algebra of hypercomplex and hyperhermitian real vector spaces and inner product spaces: Hamilton's quaternion relations, the two-sphere of twistor almost complex structures, quaternionic commutation trace-vanishing, compatible symplectic two-forms, quaternionic orthonormal frames, and the holomorphic symplectic `(2, 0)`-form.

**Main declarations**

- `TauCeti.euclidCross`: Euclidean cross product on `EuclideanSpace ℝ (Fin 3)` bridged to `crossProduct`.
- `TauCeti.LinearHypercomplexStructure`: bundled triple `(I, J, K)` of pointwise almost complex structures satisfying `I ∘ J = K`.
- `TauCeti.LinearHypercomplexStructure.twistorEndo`: directional twistor endomorphism `J_a = a_0 • I + a_1 • J + a_2 • K` for `a : EuclideanSpace ℝ (Fin 3)`.
- `TauCeti.LinearHypercomplexStructure.toQuaternionBasis`, `TauCeti.LinearHypercomplexStructure.toQuaternionAlgHom`, `TauCeti.LinearHypercomplexStructure.quaternionModule`, and `TauCeti.LinearHypercomplexStructure.dvd_finrank`: unital `ℝ`-algebra morphism `ℍ →ₐ[ℝ] Module.End ℝ V`, induced left `ℍ`-module structure, and divisibility `4 ∣ finrank ℝ V`.
- `TauCeti.LinearHypercomplexStructure.twistorEndo_comp_twistorEndo`, `TauCeti.LinearHypercomplexStructure.twistorAlmostComplex`, and `TauCeti.LinearHypercomplexStructure.rotate`: Clifford--cross-product composition law, unit twistor two-sphere of almost complex structures, and rotated hypercomplex triples.
- `TauCeti.LinearHypercomplexStructure.trace_twistorEndo_comp_eq_zero`: trace vanishing `trace (J_a ∘ A) = 0` for endomorphisms commuting with `(I, J)`.
- `TauCeti.LinearHypercomplexStructure.IsHyperhermitian`, `TauCeti.LinearHypercomplexStructure.fundamentalForm`, `TauCeti.LinearHypercomplexStructure.IsHyperhermitian.twistorSymplecticForm`, and `TauCeti.LinearHypercomplexStructure.complexSymplecticForm`: hyperhermitian compatibility, twistor symplectic forms, quaternionic frame orthogonality, and nondegenerate `(2, 0)`-form.
- `TauCeti.leftQuatHypercomplex`, `TauCeti.rightQuatHypercomplex`, and `TauCeti.rescaledQuatHypercomplex`: canonical left/right quaternionic hyperhermitian models on `PiLp 2 (fun _ : ι ↦ ℍ)` and a concrete non-hyperhermitian witness on `ℍ`.

**Literature-linked results**

- *theorem, exact match* — Hyperhermitian compatibility of left and right quaternionic multiplication structures and anisotropic non-hyperhermitian witness. (4 declarations; Besse 1987; Joyce 2000)

**Sources**: [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; [Joyce 2000](https://doi.org/10.1093/oso/9780198506010.001.0001), *Compact Manifolds with Special Holonomy*; [Hitchin, Karlhede, Lindström & Roček 1987](https://doi.org/10.1007/bf01214418), *Hyperkähler metrics and supersymmetry*


### Manifold Hyperkähler Structures, Hitchin's Integrability Theorem, and Twistor Kähler Spheres

`PaperLib.Geometry.HyperkahlerHarmonicMorphisms.Hyperkahler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HyperkahlerHarmonicMorphisms/Hyperkahler.lean) · 53 public theorems · 14 definitions · 815 lines

Smooth hypercomplex, hyperhermitian, and hyperkähler structures on smooth Riemannian manifolds: Hitchin's exterior-derivative Nijenhuis formula and hyperkähler integrability theorem, the twistor two-sphere of Kähler structures, flat quaternionic models on `PiLp 2 (fun _ : ι ↦ ℍ)`, and a conformally rescaled non-hyperkähler integrable hyperhermitian four-manifold on `ℍ`.

**Main declarations**

- `TauCeti.SmoothHypercomplexStructure`: bundled smooth triple `(I, J, K)` of almost complex structures satisfying `I_x (J_x v) = K_x v`, with integrability predicate `IsIntegrable` (`N_I = N_J = N_K = 0`), metric predicate `IsHyperhermitian`, and Levi-Civita parallelism predicate `IsHyperkahler`.
- `TauCeti.SmoothHypercomplexStructure.IsHyperhermitian.mextDeriv_nijenhuis_identity` and `TauCeti.SmoothHypercomplexStructure.IsHyperhermitian.isHyperkahler_iff_isClosed`: Hitchin's exterior-derivative Nijenhuis formula and hyperkähler integrability theorem (`∇ I = ∇ J = ∇ K = 0` iff `dω_I = dω_J = dω_K = 0`, forcing `N_I = N_J = N_K = 0`).
- `TauCeti.SmoothHypercomplexStructure.twistorStructure` and `TauCeti.SmoothHypercomplexStructure.IsHyperkahler.isKahlerStructure_twistorStructure`: the twistor two-sphere `J_a` (`a ∈ S²`) of Kähler structures and symplectic forms `ω_{J_a} = a_0 • ω_I + a_1 • ω_J + a_2 • ω_K`.
- `TauCeti.flatLeftQuatHypercomplex`, `TauCeti.flatRightQuatHypercomplex`, and `TauCeti.conformalQuatHypercomplex`: flat hyperkähler models on `PiLp 2 (fun _ : ι ↦ ℍ)` and an integrable hyperhermitian witness on `WithMetric conformalQuatMetric` that is not hyperkähler.

**Literature-linked results**

- *theorem, exact match* — Flat quaternionic hyperkahler models and conformal deformation giving an integrable hyperhermitian non-hyperkahler structure. (4 declarations; Hitchin 1987; Besse 1987; Joyce 2000)

**Sources**: [Hitchin 1987](https://doi.org/10.1112/plms/s3-55.1.59), *The Self-Duality Equations on a Riemann Surface*; [Hitchin, Karlhede, Lindström & Roček 1987](https://doi.org/10.1007/bf01214418), *Hyperkähler metrics and supersymmetry*; [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; [Joyce 2000](https://doi.org/10.1093/oso/9780198506010.001.0001), *Compact Manifolds with Special Holonomy*


### Real-Manifold Kähler Structures, Covariant Identities, and Complex-Manifold Bridge

`PaperLib.Geometry.HyperkahlerHarmonicMorphisms.Kahler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HyperkahlerHarmonicMorphisms/Kahler.lean) · 36 public theorems · 3 definitions · 554 lines

Intrinsic real-manifold Riemannian-Hermitian and Kähler structures on smooth Riemannian manifolds: fundamental differential two-forms, covariant derivative skew-symmetries, the cyclic exterior derivative identity, the fundamental Nijenhuis--exterior Kähler identity, equivalence of `∇ J = 0` with `dω_J = 0 ∧ N_J = 0`, naturality of the Nijenhuis tensor under diffeomorphisms, and the bridge to `SmoothTwoForm.IsKahler` on complex manifolds.

**Main declarations**

- `TauCeti.SmoothAlmostComplexStructure.IsRiemannianHermitian`: orthogonality `⟪J x u, J x v⟫ = ⟪u, v⟫` of a smooth almost complex structure with respect to a Riemannian bundle metric.
- `TauCeti.SmoothAlmostComplexStructure.fundamentalTwoForm`: the smooth differential two-form `ω_J` of a smooth almost complex structure, satisfying `ω_J(u, v) = ⟪J x u, v⟫` and `ω_J.Compatible J` whenever `J` is Riemannian-Hermitian.
- `TauCeti.SmoothAlmostComplexStructure.nijenhuis_eq_covariant` and `TauCeti.SmoothAlmostComplexStructure.nijenhuis_pullback_apply`: torsion-free covariant formula and diffeomorphism naturality for the Nijenhuis tensor.
- `TauCeti.SmoothAlmostComplexStructure.IsRiemannianHermitian.mextDeriv_fundamentalTwoForm_eq` and `TauCeti.SmoothAlmostComplexStructure.IsRiemannianHermitian.two_mul_inner_hom_eq`: cyclic exterior-derivative identity and fundamental Kähler identity.
- `TauCeti.SmoothAlmostComplexStructure.IsKahlerStructure`, `TauCeti.SmoothAlmostComplexStructure.isKahlerStructure_iff_isClosed_and_nijenhuis_eq_zero`, and `TauCeti.SmoothAlmostComplexStructure.isKahlerStructure_ofComplexManifold_iff`: real-manifold Kähler structures (`IsRiemannianHermitian` and `∇ J = 0`), equivalence with `ω_J.IsClosed ∧ J.nijenhuis = 0`, and complex-manifold bridge.
- `TauCeti.SmoothAlmostComplexStructure.fromTangentSpace_ofComplexManifold`: identification of `ofComplexManifold E E` with multiplication by `Complex.I` under `NormedSpace.fromTangentSpace`.

**Literature-linked results**

- *theorem, exact match* — Characterization of Kahler structures via closedness of the fundamental two-form and vanishing Nijenhuis tensor. (3 declarations; Kobayashi & Nomizu 1963; Besse 1987)

**Sources**: [Kobayashi & Nomizu 1963](https://openalex.org/W2089465567), *Foundations of Differential Geometry*; [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; [Joyce 2000](https://doi.org/10.1093/oso/9780198506010.001.0001), *Compact Manifolds with Special Holonomy*


### Tri-Holomorphic Killing Fields and Hyperkähler Moment Map Calculus

`PaperLib.Geometry.HyperkahlerHarmonicMorphisms.MomentMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HyperkahlerHarmonicMorphisms/MomentMap.lean) · 94 public theorems · 9 definitions · 1,055 lines

Smooth tri-holomorphic and tri-holomorphic Killing vector fields, Lie-algebra and circle (scalar-triple) hyperkähler moment maps, quaternionic gradient-frame orthogonality, horizontal weak conformality with dilation `x ↦ ‖X x‖`, Levi-Civita commutation with `(I, J, K)`, and harmonicity (`τ(μ) = 0`) on hyperkähler manifolds.

**Main declarations**

- `TauCeti.SmoothHypercomplexStructure.IsTriholomorphic` and `TauCeti.SmoothHypercomplexStructure.IsTriholomorphicKilling`: smooth vector fields commuting under `mlieBracket` with `(I, J, K)` (and preserving the Riemannian metric), with two-generator criterion `isTriholomorphic_of_structI_structJ`, twistor commutation `IsTriholomorphic.twistorSection`, and real vector-space closure.
- `TauCeti.SmoothHypercomplexStructure.IsHyperkahlerMomentMap`, `TauCeti.SmoothHypercomplexStructure.IsCircleMomentMap`, `TauCeti.InfinitesimalAction.ofVectorField`, and `TauCeti.SmoothHypercomplexStructure.isHyperkahlerMomentMap_real_iff_isCircleMomentMap`: Lie-algebra hyperkähler moment map triples `(μI, μJ, μK)`, scalar-triple moment maps `μ : M → EuclideanSpace ℝ (Fin 3)`, and their exact equivalence for `𝔤 = ℝ`.
- `TauCeti.SmoothHypercomplexStructure.IsCircleMomentMap.mgradient_inner_dir`, `TauCeti.SmoothHypercomplexStructure.IsCircleMomentMap.inner_mgradient_coord`, `TauCeti.SmoothHypercomplexStructure.IsCircleMomentMap.isHorizontallyWeaklyConformalWith`, and `TauCeti.SmoothHypercomplexStructure.IsCircleMomentMap.isHorizontallyConformalWith_of_ne_zero`: gradient frame identities `∇ μ_r = J_{e_r} X`, orthogonality `⟪∇ μ_r, ∇ μ_s⟫ = δ_{r s} ‖X‖ ^ 2`, and horizontal weak conformality with dilation `x ↦ ‖X x‖`.
- `TauCeti.SmoothHypercomplexStructure.IsTriholomorphic.leviCivita_comm_structI`, `TauCeti.SmoothHypercomplexStructure.IsHyperkahler.isTriholomorphic_iff_leviCivita_comm`, `TauCeti.SmoothHypercomplexStructure.IsCircleMomentMap.laplaceBeltrami_inner_dir_eq_trace`, `TauCeti.SmoothHypercomplexStructure.IsCircleMomentMap.laplaceBeltrami_inner_dir_eq_zero`, and `TauCeti.SmoothHypercomplexStructure.IsCircleMomentMap.isHarmonicMap`: commutation of `v ↦ ∇_v X` with `(I, J, K)`, trace vanishing `Δ ⟨a, μ⟩ = tr(J_a ∘ ∇ X) = 0`, and harmonicity of `μ`.
- `TauCeti.quatUnitField`, `TauCeti.quatUnitMomentMap`, `TauCeti.quatEulerField`, and `TauCeti.quatLeftIField`: `[Nontrivial]` witnesses on `ℍ` separating `IsTriholomorphic`, `IsKillingField`, `IsTriholomorphicKilling`, and `IsCircleMomentMap`.

**Literature-linked results**

- *theorem, exact match* — Horizontal conformality and harmonicity of the flat quaternionic moment map plus separation witnesses for tri-holomorphic and Killing fields. (3 declarations; Hitchin, Karlhede, Lindström & Roček 1987; Baird & Wood 2003)

**Sources**: [Hitchin, Karlhede, Lindström & Roček 1987](https://doi.org/10.1007/bf01214418), *Hyperkähler metrics and supersymmetry*; [Baird & Wood 2003](https://doi.org/10.1093/acprof:oso/9780198503620.001.0001), *Harmonic Morphisms Between Riemannian Manifolds*; [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*


### Hyperkähler Moment Harmonic Morphisms and Open-Set Fiber Curvature Balance

`PaperLib.Geometry.HyperkahlerHarmonicMorphisms.MomentMorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HyperkahlerHarmonicMorphisms/MomentMorphism.lean) · 27 public theorems · 1 definitions · 763 lines

Synthesis of hyperkähler moment map geometry with the Fuglede–Ishihara and Baird–Eells theorems: every scalar-triple or Lie-algebra-evaluated hyperkähler moment map on a `T2Space` hyperkähler manifold is a harmonic morphism intertwining the Laplace–Beltrami operator with squared dilation `x ↦ ‖X x‖ ^ 2`, and on any open subset where `X` is nowhere vanishing its projected fiber mean curvature balances `-‖X x‖⁻¹ • dμ_x(∇ ‖X‖(x))`. Applied to the Euclidean quaternionic Hopf map `quaternionicHopf`, this yields explicit radial fiber curvature `-(2 * (‖q‖ ^ 2)⁻¹) • π_Hopf(q)` and non-minimal fibers on `ℍ \ {0}`.

**Main declarations**

- `IsHorizontallyWeaklyConformalWith.tensionField_eq_of_isOpen` and `IsHorizontallyWeaklyConformalWith.tensionField_eq_of_pos`: open-subset and pointwise non-critical Baird–Eells tension-field formulas for smooth horizontally weakly conformal maps.
- `SmoothHypercomplexStructure.momentMapAtElement`, `SmoothHypercomplexStructure.IsHyperkahlerMomentMap.isCircleMomentMap`, `SmoothHypercomplexStructure.IsCircleMomentMap.isHarmonicMorphism`, and `SmoothHypercomplexStructure.IsCircleMomentMap.laplaceBeltrami_comp`: Lie-algebra scalar-triple evaluation, harmonic morphism structure, and Laplace–Beltrami intertwining.
- `SmoothHypercomplexStructure.IsCircleMomentMap.mfderiv_verticalFiberTrace_eq_of_isOpen`, `SmoothHypercomplexStructure.IsCircleMomentMap.mfderiv_verticalFiberTrace_eq_of_ne_zero`, `SmoothHypercomplexStructure.IsCircleMomentMap.verticalFiberTrace_eq_of_ne_zero`, and `SmoothHypercomplexStructure.IsCircleMomentMap.verticalFiberTrace_eq_of_forall_ne_zero`: projected and horizontal fiber mean curvature balance on non-vanishing open subsets and points.
- `SmoothHypercomplexStructure.quaternionicHopf_laplaceBeltrami_comp`, `SmoothHypercomplexStructure.mfderiv_verticalFiberTrace_quaternionicHopf_of_ne_zero`, `SmoothHypercomplexStructure.quaternionicHopf_smul`, SmoothHypercomplexStructure.fromTangentSpace_mfderiv_verticalFiberTrace_quaternionicHopf_of_ne_zero, and `SmoothHypercomplexStructure.verticalFiberTrace_quaternionicHopfOne_one_ne_zero`: Laplacian intertwining and exact non-zero fiber mean curvature for the Euclidean quaternionic Hopf map.

**Literature-linked results**

- *theorem, exact match* — Every hyperkahler moment map evaluated on a tri-holomorphic Killing generator is a harmonic morphism intertwining Laplace-Beltrami operators. (5 declarations; Baird & Wood 2003; Pantilie & Wood 2002)

**Sources**: [Baird & Wood 2003](https://doi.org/10.1093/acprof:oso/9780198503620.001.0001), *Harmonic Morphisms Between Riemannian Manifolds*; [Hitchin, Karlhede, Lindström & Roček 1987](https://doi.org/10.1007/bf01214418), *Hyperkähler metrics and supersymmetry*; [Pantilie & Wood 2002](https://doi.org/10.1090/s0002-9947-02-03044-1), *Harmonic morphisms with one-dimensional fibres on Einstein manifolds*


### The Euclidean Quaternionic Hopf Map as a Hyperkähler Moment Harmonic Morphism

`PaperLib.Geometry.HyperkahlerHarmonicMorphisms.QuaternionicHopf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HyperkahlerHarmonicMorphisms/QuaternionicHopf.lean) · 53 public theorems · 8 definitions · 857 lines

Explicit construction and geometric verification of the Euclidean quaternionic Hopf map `quaternionicHopf : PiLp 2 (fun _ : ι ↦ ℍ) → EuclideanSpace ℝ (Fin 3)` (`π_Hopf`) generated by the right-circle tri-holomorphic Killing field `X(q) = q · i`: hyperkähler moment map property, right `S¹`-invariance, Bessel norm bound `‖π_Hopf(q)‖ ≤ (1 / 2) * ‖q‖ ^ 2`, rank-one (`ℍ`) quadratic and conjugation formulas, exact norm law `‖π_Hopf(q)‖ = (1 / 2) * ‖q‖ ^ 2`, `S³(1) → S²(1 / 2)` surjectivity, `d ≥ 2` strict inequality, harmonic morphism conclusion, and separating witnesses.

**Main declarations**

- `TauCeti.quatRightCircleField`, `TauCeti.quaternionicHopf`, `TauCeti.quatRightCircleAction`, `TauCeti.quaternionicHopfOne`, `TauCeti.piLpFinOneQuatIsometry`: right-circle field `X(q) = q i`, Euclidean quaternionic Hopf map on `PiLp 2 (fun _ : ι ↦ ℍ)` and `ℍ`, right `S¹` action, and isometric `Fin 1` bridge.
- `TauCeti.isTriholomorphicKilling_quatRightCircleField`, `TauCeti.isCircleMomentMap_quaternionicHopf`, `TauCeti.quaternionicHopf_quatRightCircleAction`: tri-holomorphic Killing property, hyperkähler moment map verification, and right `S¹`-invariance.
- `TauCeti.norm_quaternionicHopf_le`, `TauCeti.quaternionicHopfOne_eq_quadratic`, `TauCeti.quaternionicHopfOne_eq_neg_half_im`, `TauCeti.norm_quaternionicHopfOne`, `TauCeti.image_quaternionicHopfOne_sphere`, `TauCeti.exists_norm_quaternionicHopf_lt`: Bessel bound, rank-one quadratic and `-(1 / 2) Im(q i q̄)` formulas, exact norm law, `S³(1) → S²(1 / 2)` surjectivity, and `d ≥ 2` strict-inequality witness `(1, j, 0, ...)`.
- `TauCeti.isHorizontallyWeaklyConformalWith_quaternionicHopf`, `TauCeti.isHarmonicMap_quaternionicHopf`, `TauCeti.isHarmonicMorphism_quaternionicHopf`, `TauCeti.quatAnisotropicHarmonicMap`, `TauCeti.quatRadialQuadraticMap`: harmonic morphism and dilation properties of `quaternionicHopf`, plus separating counterexample maps on `ℍ`.

**Literature-linked results**

- *theorem, exact match* — Separation witnesses distinguishing harmonic maps from horizontally weakly conformal maps and harmonic morphisms on quaternionic Euclidean space. (4 declarations; Baird & Wood 2003)

**Sources**: [Baird & Wood 2003](https://doi.org/10.1093/acprof:oso/9780198503620.001.0001), *Harmonic Morphisms Between Riemannian Manifolds*; [Hitchin, Karlhede, Lindström & Roček 1987](https://doi.org/10.1007/bf01214418), *Hyperkähler metrics and supersymmetry*; [Fuglede 1978](https://doi.org/10.5802/aif.691), *Harmonic morphisms between riemannian manifolds*


### Tension Fields, Harmonic Maps, and Harmonic Morphisms on Riemannian Manifolds

`PaperLib.Geometry.HyperkahlerHarmonicMorphisms.TensionField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HyperkahlerHarmonicMorphisms/TensionField.lean) · 47 public theorems · 7 definitions · 962 lines

We construct the map second fundamental form `∇ dφ` (`TauCeti.Manifold.mapSecondFundamentalForm`) and tension field `τ(φ)` (`TauCeti.Manifold.tensionField`) on Riemannian manifolds, prove the Laplace–Beltrami chain rule, define harmonic maps and harmonic morphisms, and prove Christoffel formulas, scalar/Euclidean bridges, and two-dimensional domain conformal covariance.

**Main declarations**

- `TauCeti.Manifold.mapSecondFundamentalForm`, `TauCeti.Manifold.mvfderiv_mapSecondFundamentalForm`, `TauCeti.Manifold.mapSecondFundamentalForm_symm`, `TauCeti.Manifold.tensionField`, `TauCeti.Manifold.laplaceBeltrami_comp_manifold`, `TauCeti.Manifold.eq_tensionField_iff`.
- `TauCeti.Manifold.tangentSpaceCastModel_tensionField_model_space`, `TauCeti.Manifold.tangentSpaceCastModel_tensionField_extChartAt`.
- `TauCeti.Manifold.IsHarmonicMapAt`, `TauCeti.Manifold.IsHarmonicMap`, `TauCeti.Manifold.IsHarmonicMorphism`, `TauCeti.Manifold.tensionField_scalar`, `TauCeti.Manifold.fromTangentSpace_tensionField_eq_manifoldMeanCurvature`, `TauCeti.WithMetric.laplaceBeltrami_comp_ofWithMetric`, `TauCeti.WithMetric.tensionField_rescale_of_finrank_eq_two`.

**Literature-linked results**

- *theorem, exact match* — Identification of tension field with mean curvature for isometric immersions and conformal invariance of harmonic maps from 2-dimensional domains. (4 declarations; Eells & Sampson 1964; Eells & Lemaire 1978)

**Sources**: [Eells & Sampson 1964](https://doi.org/10.2307/2373037), *Harmonic Mappings of Riemannian Manifolds*; [Eells & Lemaire 1978](https://doi.org/10.1112/blms/10.1.1), *A Report on Harmonic Maps*; [Baird & Wood 2003](https://doi.org/10.1093/acprof:oso/9780198503620.001.0001), *Harmonic Morphisms Between Riemannian Manifolds*; [Fuglede 1978](https://doi.org/10.5802/aif.691), *Harmonic morphisms between riemannian manifolds*


### Vertical Fiber Trace and Minimal-Fiber Harmonicity for Riemannian Submersions

`PaperLib.Geometry.HyperkahlerHarmonicMorphisms.VerticalFiberTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HyperkahlerHarmonicMorphisms/VerticalFiberTrace.lean) · 13 public theorems · 2 definitions · 424 lines

Extension-free construction of the **vertical fiber trace** `TauCeti.Manifold.verticalFiberTrace` (`H_𝒱(x) ∈ ker(dφ_x)ᗮ`) of a map between smooth Riemannian manifolds via the covariant derivative of `y ↦ (mfderiv I J φ y).kerᗮ.starProjection`, together with orthonormal-basis independence, the vertical-field trace characterization, the Riemannian-submersion tension-field formula `τ(φ)(x) = -dφ_x(H_𝒱(x))`, and minimal-fiber harmonic map / harmonic morphism characterizations.

**Main declarations**

- `TauCeti.Manifold.verticalFiberTrace`, `TauCeti.Manifold.verticalFiberTrace_def`, `TauCeti.Manifold.verticalFiberTrace_mem_orthogonal_ker`, `TauCeti.Manifold.verticalFiberTrace_eq_sum`, and `TauCeti.Manifold.verticalFiberTrace_eq_sum_vertical_fields_of_mdifferentiableAt`: extension-free vertical fiber trace, horizontal membership, orthonormal-basis independence, and vertical-field trace formula.
- `TauCeti.IsRiemannianSubmersion.verticalFiberTrace_eq_sum_vertical_fields`, `TauCeti.IsRiemannianSubmersion.tensionField_eq`, `TauCeti.IsRiemannianSubmersion.isHarmonicMap_iff_verticalFiberTrace_eq_zero`, and `TauCeti.IsRiemannianSubmersion.isHarmonicMorphism_of_verticalFiberTrace_eq_zero`: tension field and minimal-fiber harmonic map / harmonic morphism characterizations for Riemannian submersions.
- `TauCeti.verticalFiberTrace_fst_eq_zero`: Euclidean plane projection witness with minimal fibers.

**Literature-linked results**

- *theorem, exact match* — Tension-field equals negative fiber mean curvature for Riemannian submersions, making minimal-fiber submersions harmonic morphisms. (4 declarations; O'Neill 1966; Baird & Eells 1981; Baird & Wood 2003)

**Sources**: [O'Neill 1966](https://doi.org/10.1307/mmj/1028999604), *The fundamental equations of a submersion*; [Baird & Eells 1981](https://doi.org/10.1007/bfb0096222), *A conservation law for harmonic maps*; [Baird & Wood 2003](https://doi.org/10.1093/acprof:oso/9780198503620.001.0001), *Harmonic Morphisms Between Riemannian Manifolds*


