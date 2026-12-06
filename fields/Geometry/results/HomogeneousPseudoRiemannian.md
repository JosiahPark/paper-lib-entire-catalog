# Homogeneous Pseudo Riemannian

Area `PaperLib.Geometry.HomogeneousPseudoRiemannian` of DeepMind's PaperLib: 7 modules, 500 public theorems, 85 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ClosedGeodesic` | 79 | Closed, Periodic, and Weakly Closed Geodesics on Pseudo-Riemannian Manifolds |
| `EulerArnold` | 105 | Euler–Arnold Equations and Left-Invariant Pseudo-Riemannian Geodesics |
| `IsometryAction` | 95 | Pseudo-Riemannian Isometries, Isometry Group, Identity Component, and Homogeneity |
| `KillingTorus` | 34 | Pseudo-Riemannian Killing Vector Fields, Critical Points, and Torus Approximation |
| `OscillatorGroup` | 87 | General `(2k + 2)`-Dimensional Lorentzian Oscillator Groups |
| `ProductMetric` | 41 | Orthogonal Product Pseudo-Riemannian Metrics, Geodesic Splitting, and Product Homogeneity |
| `QuotientDescent` | 59 | Pseudo-Riemannian Metric Descent, Discrete Subgroups, and Quotient Geodesics |

### Closed, Periodic, and Weakly Closed Geodesics on Pseudo-Riemannian Manifolds

`PaperLib.Geometry.HomogeneousPseudoRiemannian.ClosedGeodesic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HomogeneousPseudoRiemannian/ClosedGeodesic.lean) · 79 public theorems · 17 definitions · 1,417 lines

Intrinsic theory of closed, periodic, and weakly closed geodesics on smooth pseudo-Riemannian manifolds `(M, g)` (`TauCeti.Manifold.ContMDiffNondegenerateMetric`), local-isometry and covering pushforwards, and concrete base-case sharpness models.

**Main declarations**

- `IsClosedPseudoGeodesicOn`, `IsPeriodicPseudoGeodesic`, `IsClosedPseudoGeodesic`, `HasClosedPseudoGeodesic`, `HasSpacelikeClosedPseudoGeodesic`, `HasTimelikeClosedPseudoGeodesic`, `HasNullClosedPseudoGeodesic`, `IsWeaklyClosedPseudoGeodesicOn`, `HasWeaklyClosedPseudoGeodesic` (in `TauCeti.Manifold.ContMDiffNondegenerateMetric`).
- `exists_isPeriodicPseudoGeodesic_of_isClosedPseudoGeodesicOn`, `hasClosedPseudoGeodesic_iff_exists_isClosedPseudoGeodesicOn`, `pos_of_velocity_eq_smul`, `IsWeaklyClosedPseudoGeodesicOn.isNullAt`, `pseudoGeodesicInterval_ne_univ_of_velocity_eq_smul`, `HasWeaklyClosedPseudoGeodesic.not_isLightlikeGeodesicComplete`, `HasWeaklyClosedPseudoGeodesic.not_isPseudoGeodesicComplete`.
- `IsPseudoLocalIsometry` and its geodesic, causal, signature, and deck-pushforward theorems.
- `TauCeti.Manifold.minkowskiPlaneMetric`, `TauCeti.Manifold.flatLorentzTorus2Metric`, `TauCeti.Manifold.circleRiemannianNondegenerateMetric`, and their witness theorems.

**Literature-linked results**

- *theorem, close match* — Proves period-scaling, affine reparametrization, constancy of causal energy along geodesics, and pushforward/lift preservation of closed geodesics under pseudo-Riemannian local isometries. (79 declarations; Bott 1956)

**Sources**: [Klingenberg 1978](https://doi.org/10.1007/978-3-642-61881-9), *Lectures on Closed Geodesics*; [Bär, Ginoux & Pfäffle 2007](https://doi.org/10.4171/037), *Wave Equations on Lorentzian Manifolds and Quantization*; [Calvaruso 2006](https://doi.org/10.1016/j.geomphys.2006.10.005), *Homogeneous structures on three-dimensional Lorentzian manifolds*; [Bott 1956](https://doi.org/10.1002/cpa.3160090204), *On the Iteration of Closed Geodesics and the Sturm Intersection Theory*


### Euler–Arnold Equations and Left-Invariant Pseudo-Riemannian Geodesics

`PaperLib.Geometry.HomogeneousPseudoRiemannian.EulerArnold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HomogeneousPseudoRiemannian/EulerArnold.lean) · 105 public theorems · 15 definitions · 1,385 lines

Flags: 1 formalization caveat

This file develops the Euler–Arnold equation on finite-dimensional real Lie algebras equipped with nondegenerate (possibly indefinite) bilinear forms, the reduction of left-invariant pseudo-Riemannian geodesics on real Lie groups to Euler–Arnold trajectories, explicit incomplete radial null coset geodesics, and nontrivial 2D affine Lie algebra witnesses.

**Main declarations**

- `LinearMap.BilinForm.adAdjoint`, `LinearMap.BilinForm.apply_adAdjoint`, `LinearMap.BilinForm.eq_adAdjoint_iff`: the $q$-adjoint transpose $\mathrm{ad}_u^\top$.
- `LieAlgebra.pseudoLeviCivita_eq_adAdjoint`, `LieAlgebra.pseudoLeviCivita_self_eq_neg_adAdjoint`, `LieAlgebra.eulerArnoldField`, `LieAlgebra.IsRadialEulerArnold`, `LieAlgebra.IsRadialEulerArnold.isNullVec`: algebraic Levi-Civita diagonal, Euler–Arnold field, and isotropy of non-stationary radial vectors ($c \ne 0 \implies q(v, v) = 0$).
- `LieAlgebra.IsEulerArnoldSolutionOn`, `LieAlgebra.IsEulerArnoldSolution`, `LieAlgebra.IsDirectionPeriodicSolutionOn`: Euler–Arnold trajectories, scaling covariance, conservation of $q(u(t), u(t))$, bi-invariant and quadratic Lax reductions, and `Module.Ray ℝ L` direction-periodicity.
- `TauCeti.Manifold.leviCivitaConnection_mulInvariantVectorField_eq_pseudoLeviCivita`, `TauCeti.Manifold.isPseudoGeodesicCurveOn_leftInvariant_iff`, `TauCeti.Manifold.isPseudoGeodesicCurve_coset_iff_adAdjoint_eq_zero`: geodesic reduction and left coset geodesic criterion.
- `TauCeti.Manifold.radialDomain`, `TauCeti.Manifold.radialCosetGeodesic`, `TauCeti.Manifold.isPseudoGeodesicCurveOnFrom_radialCosetGeodesic`, `TauCeti.Manifold.pseudoGeodesicInterval_radialCosetGeodesic`, `TauCeti.Manifold.not_isPseudoGeodesicComplete_of_isRadialEulerArnold`: maximal incomplete null coset geodesics $t \mapsto x_0 \exp(-c^{-1} \log(1 - c t) v)$ on $\{t \mid 0 < 1 - c t\}$.
- `LieAlgebra.AffineLie2`, `LieAlgebra.affineHyperbolicForm`: 2D non-abelian Lorentzian witnesses.

**Literature-linked results**

- *theorem, close match* — Proves energy conservation q(u, u) = const along Euler-Arnold trajectories, equivalence between left-trivialized pseudo-Riemannian geodesics and Euler-Arnold solutions, and weakly closed / periodic geodesic criteria from radial and direction-periodic orbits. (105 declarations; Medina & Revoy 1985)

**Sources**: [Arnold & Khesin 1998](https://doi.org/10.1007/b97593), *Topological Methods in Hydrodynamics*; [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Medina & Revoy 1985](https://doi.org/10.24033/asens.1496), *Algèbres de Lie et produit scalaire invariant*


### Pseudo-Riemannian Isometries, Isometry Group, Identity Component, and Homogeneity

`PaperLib.Geometry.HomogeneousPseudoRiemannian.IsometryAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HomogeneousPseudoRiemannian/IsometryAction.lean) · 95 public theorems · 13 definitions · 922 lines

This module develops smooth pseudo-Riemannian isometries, the self-isometry group equipped with the compact-open subspace topology and its connected normal identity component, and homogeneous pseudo-Riemannian manifolds together with non-vacuity witnesses:

1. **Pseudo-Riemannian isometries** (`TauCeti.Manifold.PseudoRiemannianIsometry`): smooth diffeomorphisms `Φ : M₁ ≃ₘ^∞⟮I₁, I₂⟯ M₂` preserving metric pairings, their groupoid operations (`refl`, `symm`, `trans`), bridges to `IsPseudoLocalIsometry` and `IsLocalIsometry`, invariance of pointwise signature and causal character, and two-way equivalences for geodesics, periodic geodesics, closed geodesics (spacelike, timelike, null), and weakly closed geodesics.
2. **Self-isometry group and identity component** (`ContMDiffNondegenerateMetric.PseudoIsom`, `ContMDiffNondegenerateMetric.isomIdentityComponent`): evaluation `MulAction`, continuous embedding into `C(M, M)` with the compact-open topology, joint `ContinuousSMul` and `ContinuousMul` on locally compact manifolds, and the connected normal identity component `connectedComponent 1` with functoriality from preconnected spaces and continuous homomorphisms.
3. **Homogeneous pseudo-Riemannian manifolds** (`TauCeti.Manifold.IsHomogeneousPseudoRiemannian`): pretransitivity of `g.PseudoIsom` on `M`, global constancy of signature across `M`, invariance under `PseudoRiemannianIsometry`, signature `(finrank, 0)` of smooth Riemannian bundle metrics, a `[Nontrivial]` positive witness on `ℝ`, and a `[Nontrivial]` negative witness on `PuncturedReal` (`ℝ \ {0}`) with `x · dx²` whose signatures at `1` and `-1` are `(1, 0)` and `(0, 1)`.

**Main declarations**

- `TauCeti.Manifold.pullbackBilinSection`
- `TauCeti.Manifold.PseudoRiemannianIsometry`
- `TauCeti.Manifold.ContMDiffNondegenerateMetric.PseudoIsom`
- `TauCeti.Manifold.ContMDiffNondegenerateMetric.isomIdentityComponent`
- `TauCeti.Manifold.IsHomogeneousPseudoRiemannian`
- `TauCeti.Manifold.ContMDiffNondegenerateMetric.signature_ofRiemannianBundle`
- `TauCeti.Manifold.PuncturedReal`, `TauCeti.Manifold.puncturedRealSignedMetric`, `TauCeti.Manifold.not_isHomogeneousPseudoRiemannian_puncturedRealSignedMetric`

**Literature-linked results**

- *theorem, exact match* — Proves group structure, differential and Levi-Civita naturality, geodesic preservation under pseudo-Riemannian isometries, and transitivity properties of the identity component on connected homogeneous manifolds. (95 declarations; Kobayashi 1972)

**Sources**: [Kobayashi & Nomizu 1996](https://openalex.org/W1481420904), *Foundations of Differential Geometry*; [Kobayashi 1972](https://doi.org/10.1007/978-3-642-61981-6), *Transformation Groups in Differential Geometry*


### Pseudo-Riemannian Killing Vector Fields, Critical Points, and Torus Approximation

`PaperLib.Geometry.HomogeneousPseudoRiemannian.KillingTorus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HomogeneousPseudoRiemannian/KillingTorus.lean) · 34 public theorems · 3 definitions · 1,450 lines

This module develops intrinsic Killing vector fields on smooth pseudo-Riemannian manifolds `(M, g)` (`TauCeti.Manifold.ContMDiffNondegenerateMetric`), the Killing critical-point geodesic lemma, periodic isometric flows on compact manifolds, torus rational approximation for precompact one-parameter subgroups, and the standard Lean axioms compact Lie group base case for compact homogeneous pseudo-Riemannian manifolds:

1. **Pseudo-Riemannian Killing vector fields** (`ContMDiffNondegenerateMetric.IsPseudoKillingField`): Lie-derivative vanishing along `X`, linearity (`zero`, `add`, `const_smul`), skew-adjointness equivalence with `g.leviCivitaConnection`, generation by smooth one-parameter isometric flows, and fundamental vector fields of smooth isometric Lie group actions.
2. **Killing critical-point lemma**: for `f y := g y (X y) (X y)` with `g.IsPseudoKillingField X`, `mvfderiv I f q u = -2 * g q u (g.leviCivitaConnection X q (X q))`; every orbit `t ↦ ψ t p₀` through a critical point `p₀` of `f` (in particular any local extremum) is an all-time geodesic.
3. **Periodic isometric flows on compact manifolds**: maximizing/minimizing `f` on compact `M` produces spacelike, timelike, or null periodic closed geodesics.
4. **Torus rational approximation & precompact one-parameter subgroups**: for any faithful smooth isometric Lie group action on compact `(M, g)`, every nontrivial torus yields a closed geodesic; rational approximation in the exponential kernel lattice of a torus preserves strict spacelike or timelike sign of `g p (X_v p) (X_v p)`; and the closure of any nontrivial precompact one-parameter subgroup is a nontrivial torus.
5. **Compact Lie group base case (under standard Lean axioms)**: a compact connected positive-dimensional Lie group acting smoothly, transitively, and faithfully by isometries on compact connected `(M, g)` has surjective orbit differential (by Sard's theorem in Baire category form) and precompact one-parameter subgroups everywhere, yielding closed geodesics matching every nonzero inertia index of `g`.
6. **Nontrivial witness**: smooth transitive isometric circle action on `(AddCircle 1, circleRiemannianNondegenerateMetric)` instantiating the periodic-flow and Killing theorems.

**Main declarations**

- `TauCeti.Manifold.ContMDiffNondegenerateMetric.IsPseudoKillingField`
- `TauCeti.Manifold.ContMDiffNondegenerateMetric.flowGenerator`
- `TauCeti.Manifold.ContMDiffNondegenerateMetric.isPseudoKillingField_iff_skew`
- `TauCeti.Manifold.ContMDiffNondegenerateMetric.isPseudoKillingField_of_isometricFlow`
- `TauCeti.Manifold.ContMDiffNondegenerateMetric.isPseudoKillingField_fundamentalVectorField`
- `TauCeti.Manifold.ContMDiffNondegenerateMetric.IsPseudoKillingField.mvfderiv_apply_self`
- `TauCeti.Manifold.ContMDiffNondegenerateMetric.isPseudoGeodesicCurve_of_critical_isometricFlow`
- `TauCeti.Manifold.ContMDiffNondegenerateMetric.hasSpacelikeClosedPseudoGeodesic_of_periodicFlow`
- `TauCeti.Manifold.ContMDiffNondegenerateMetric.hasTimelikeClosedPseudoGeodesic_of_periodicFlow`
- `TauCeti.Manifold.ContMDiffNondegenerateMetric.hasNullClosedPseudoGeodesic_of_periodicFlow`
- `TauCeti.Manifold.ContMDiffNondegenerateMetric.hasClosedPseudoGeodesic_of_periodicFlow`
- `TauCeti.Manifold.ContMDiffNondegenerateMetric.hasClosedPseudoGeodesic_of_isTorus`
- `TauCeti.Manifold.ContMDiffNondegenerateMetric.hasSpacelikeClosedPseudoGeodesic_of_isTorus`
- `TauCeti.Manifold.ContMDiffNondegenerateMetric.hasTimelikeClosedPseudoGeodesic_of_isTorus`
- `TauCeti.Manifold.ContMDiffNondegenerateMetric.hasClosedPseudoGeodesic_of_precompactOneParam`
- `hasSpacelikeClosedPseudoGeodesic_of_precompactOneParam`
- `hasTimelikeClosedPseudoGeodesic_of_precompactOneParam`
- `hasSpacelikeClosedPseudoGeodesic_of_compactLieGroup`
- `hasTimelikeClosedPseudoGeodesic_of_compactLieGroup`
- `hasClosedPseudoGeodesic_of_compactLieGroup`

**Literature-linked results**

- *theorem, close match* — Proves that integral curves of Killing vector fields at critical points of their metric length-squared are geodesics, yielding closed geodesics from nontrivial isometric torus actions on compact pseudo-Riemannian manifolds. (34 declarations; Kobayashi 1972)

**Sources**: [Kobayashi & Nomizu 1996](https://openalex.org/W1481420904), *Foundations of Differential Geometry*; [Kobayashi 1972](https://doi.org/10.1007/978-3-642-61981-6), *Transformation Groups in Differential Geometry*


### General `(2k + 2)`-Dimensional Lorentzian Oscillator Groups

`PaperLib.Geometry.HomogeneousPseudoRiemannian.OscillatorGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HomogeneousPseudoRiemannian/OscillatorGroup.lean) · 87 public theorems · 25 definitions · 1,478 lines

Given `k : ℕ` and frequency parameters `lam : Fin k → ℝ`, the general oscillator group `TauCeti.Manifold.GeneralOscillatorGroup k lam` is the `(2k + 2)`-dimensional connected, simply connected, solvable real-analytic (hence smooth) Lie group modelled on `OscillatorSpace k := ℝ × (Fin k → ℂ) × ℝ` with group multiplication `(t₁, z₁, s₁) * (t₂, z₂, s₂) = (t₁ + t₂, fun j ↦ z₁ j + exp(I * (t₁ * lam j)) * z₂ j, s₁ + s₂ + (1 / 2) * ∑ j, Im(conj(z₁ j) * (exp(I * (t₁ * lam j)) * z₂ j)))`.

**Main declarations**

- `TauCeti.Manifold.OscillatorSpace`: model real normed vector space `ℝ × (Fin k → ℂ) × ℝ` of real dimension `2 * k + 2` (`finrank_oscillatorSpace`).
- `TauCeti.Manifold.GeneralOscillatorGroup`: carrier, coordinates (`toProd`, `mk`, `time`, `complex`, `central`, `toProdDiffeomorph`), topological and real-analytic/smooth manifold instances, `Group`, `LieGroup`, `Group.IsSolvable`, and tangent dimension `2 * k + 2`.
- `TauCeti.Manifold.GeneralOscillatorGroup.mulLeftLinearPart`, `TauCeti.Manifold.GeneralOscillatorGroup.mfderiv_mul_left`, `TauCeti.Manifold.GeneralOscillatorGroup.mulRightLinearPart`, `TauCeti.Manifold.GeneralOscillatorGroup.mfderiv_mul_right`: explicit differentials of left and right multiplication.
- `TauCeti.Manifold.GeneralOscillatorGroup.ofSpace`, `TauCeti.Manifold.GeneralOscillatorGroup.bracket_ofSpace`, `TauCeti.Manifold.GeneralOscillatorGroup.bracket_mk`, `TauCeti.Manifold.GeneralOscillatorGroup.instLieAlgebraIsSolvable`: exact Lie algebra bracket and 3-step derived-series solvability of `GroupLieAlgebra`.
- `TauCeti.Manifold.oscillatorBilinForm`, `TauCeti.Manifold.oscillatorLieBilinForm`, `TauCeti.Manifold.lieInvariant_oscillatorLieBilinForm`, `TauCeti.Manifold.adjoint_invariant_oscillatorLieBilinForm`: symmetric nondegenerate `ad`- and `Ad`-invariant bilinear form of signature `(2 * k + 1, 1)`.
- `TauCeti.Manifold.oscillatorMetric`, `TauCeti.Manifold.oscillatorMetric_mfderiv_mul_left`, `TauCeti.Manifold.oscillatorMetric_mfderiv_mul_right`, `TauCeti.Manifold.signature_oscillatorMetric`, `TauCeti.Manifold.isLorentzianMetric_oscillatorMetric`: bi-invariant smooth Lorentzian metric of signature `(2 * k + 1, 1)` with explicit timelike, spacelike, and null directions, plus 4D positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves three-step solvability of the oscillator group together with bi-invariance, nondegeneracy, and Lorentzian signature of the Medina oscillator metric, providing explicit timelike, spacelike, and central null vectors. (87 declarations; Medina 1985)
- *theorem, close match* — Verifies ad-invariance and nondegeneracy of the symmetric bilinear form on the oscillator Lie algebra. (15 declarations; Medina & Revoy 1985)

**Sources**: [Bär, Ginoux & Pfäffle 2007](https://doi.org/10.4171/037), *Wave Equations on Lorentzian Manifolds and Quantization*; [Medina 1985](https://doi.org/10.2748/tmj/1178228586), *Groupes de Lie munis de métriques bi-invariantes*; [Medina & Revoy 1985](https://doi.org/10.24033/asens.1496), *Algèbres de Lie et produit scalaire invariant*


### Orthogonal Product Pseudo-Riemannian Metrics, Geodesic Splitting, and Product Homogeneity

`PaperLib.Geometry.HomogeneousPseudoRiemannian.ProductMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HomogeneousPseudoRiemannian/ProductMetric.lean) · 41 public theorems · 3 definitions · 852 lines

This module constructs orthogonal products of smooth pseudo-Riemannian manifolds and proves componentwise signature additivity, Levi-Civita and geodesic splittings, slice closed-geodesic inclusions, product isometries, and homogeneity of orthogonal products:

1. **Orthogonal product metric and signature** (`ContMDiffNondegenerateMetric.prod`): smooth sum of pullbacks of `g₁` and `g₂` along `Prod.fst` and `Prod.snd`, componentwise signature additivity `(g₁.prod g₂).signature p = g₁.signature p.1 + g₂.signature p.2`, and preservation of Lorentzian signature (`IsLorentzianMetric`) under orthogonal products with `(n, 0)` Riemannian metrics (`prod_of_signature_right`, `prod_of_signature_left`, `prod_ofRiemannianBundle_right`, `prod_ofRiemannianBundle_left`).
2. **Levi-Civita and geodesic splitting**: Koszul and Levi-Civita connection splitting on product vector fields (`koszul_prodVectorField`, `leviCivitaConnection_prodVectorField`), componentwise covariant differentiation and acceleration along curves (`alongCurveWithin_prod`, `tangentSpaceProdEquiv_accelerationWithin_prod`, `accelerationWithin_prod_eq_zero_iff`, `acceleration_prod_eq_zero_iff`), two-way `iff`s for within-set and all-time geodesics (`isPseudoGeodesicCurveOn_prod_iff`, `isPseudoGeodesicCurve_prod_iff`), and slice periodic and closed geodesic equivalences and inclusions (general, spacelike, timelike, and null).
3. **Product isometries and homogeneity** (`PseudoRiemannianIsometry.prodCongr`, `PseudoRiemannianIsometry.prodCongrHom`, `instIsHomogeneousPseudoRiemannianProd`): product pseudo-Riemannian isometries, continuity of `prodCongrHom` in the compact-open subspace topology on locally compact factors, preservation of identity components, and homogeneity of orthogonal products of homogeneous pseudo-Riemannian manifolds.

**Main declarations**

- `TauCeti.Manifold.ContMDiffNondegenerateMetric.prod`
- `TauCeti.Manifold.ContMDiffNondegenerateMetric.signature_prod`
- `TauCeti.Manifold.IsLorentzianMetric.prod_of_signature_right`, `TauCeti.Manifold.IsLorentzianMetric.prod_of_signature_left`, `TauCeti.Manifold.IsLorentzianMetric.prod_ofRiemannianBundle_right`, `TauCeti.Manifold.IsLorentzianMetric.prod_ofRiemannianBundle_left`
- `TauCeti.Manifold.ContMDiffNondegenerateMetric.leviCivitaConnection_prodVectorField`
- `TauCeti.Manifold.ContMDiffNondegenerateMetric.accelerationWithin_prod_eq_zero_iff`, `TauCeti.Manifold.ContMDiffNondegenerateMetric.acceleration_prod_eq_zero_iff`
- `TauCeti.Manifold.ContMDiffNondegenerateMetric.isPseudoGeodesicCurveOn_prod_iff`, `TauCeti.Manifold.ContMDiffNondegenerateMetric.isPseudoGeodesicCurve_prod_iff`
- `TauCeti.Manifold.PseudoRiemannianIsometry.prodCongr`, `TauCeti.Manifold.PseudoRiemannianIsometry.prodCongrHom`
- `TauCeti.Manifold.instIsHomogeneousPseudoRiemannianProd`

**Literature-linked results**

- *theorem, close match* — Proves signature additivity, Lorentzian product criteria, splitting of the Levi-Civita connection and geodesic equation into factor projections, and propagation of closed spacelike/timelike/null geodesics to product manifolds. (41 declarations; Kobayashi 1972)

**Sources**: [Duggal & Bejancu 1996](https://doi.org/10.1007/978-94-017-2089-2), *Lightlike Submanifolds of Semi-Riemannian Manifolds and Applications*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Kobayashi 1972](https://doi.org/10.1007/978-3-642-61981-6), *Transformation Groups in Differential Geometry*


### Pseudo-Riemannian Metric Descent, Discrete Subgroups, and Quotient Geodesics

`PaperLib.Geometry.HomogeneousPseudoRiemannian.QuotientDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HomogeneousPseudoRiemannian/QuotientDescent.lean) · 59 public theorems · 9 definitions · 1,440 lines

Smooth descent of indefinite pseudo-Riemannian metrics along local diffeomorphisms and discrete-subgroup coverings of Lie groups, geodesic lifting, coset holonomy criteria on `Γ \ G`, and homogeneous right quotients `G ⧸ Γ`:

1. **General pseudo-Riemannian metric descent** (`ContMDiffNondegenerateMetric.descend` and `ContMDiffNondegenerateMetric.quotient`): descending any `ContMDiffNondegenerateMetric` along a surjective smooth local diffeomorphism with fibre-compatible metric, uniqueness, signature and Lorentzian preservation, and specialization to free properly discontinuous smooth isometric actions on `MulAction.orbitRel.Quotient G M`.
2. **Smooth curve and geodesic lifting**: lifting any `C^m` curve (`m ≤ ∞`) or geodesic on an open order-connected set `s ⊆ ℝ` along a covering pseudo-Riemannian local isometry.
3. **Discrete-subgroup left-quotient manifold `Γ \ G` and coset holonomy criteria**: Hausdorffness, covering projections, and the inversion homeomorphism `leftQuotientHomeomorphRightQuotient : MulAction.orbitRel.Quotient Γ G ≃ₜ G ⧸ Γ` yielding `CompactSpace (MulAction.orbitRel.Quotient Γ G) ↔ CompactSpace (G ⧸ Γ)`; unique descent `leftQuotientMetric Γ g hleft`; forward periodic closed-geodesic (stationary cosets) and weakly closed null-geodesic (radial cosets) criteria; converse lifting to direction-periodic Euler–Arnold trajectories with coset holonomy; and one-dimensional coset-conjugacy lemmas.
4. **Homogeneous right-quotient manifold `G ⧸ Γ` for bi-invariant metrics**: descent `rightQuotientMetric Γ g hright` along `QuotientGroup.mk`, left-translation isometries yielding `IsHomogeneousPseudoRiemannian`, and periodic closed geodesics from `mulInvariantExp v ∈ Γ`.
5. **Nontrivial witness**: `AddCircle 1 = ℝ ⧸ AddSubgroup.zmultiples 1` with `descendedCircleMetric` agreeing with `circleRiemannianNondegenerateMetric` (compact, nontrivial, signature `(1, 0)`).

**Main declarations**

- `TauCeti.Manifold.ContMDiffNondegenerateMetric.descend`, `descend_apply_mfderiv`, `eq_descend_of_apply_mfderiv`, `isPseudoLocalIsometry_descend`, `signature_descend`, `isLorentzianMetric_descend_iff`, `quotient`, `isPseudoLocalIsometry_quotientMk`, `signature_quotient`, `isLorentzianMetric_quotient_iff`.
- `TauCeti.Manifold.ContMDiffNondegenerateMetric.IsPseudoLocalIsometry.exists_geodesic_lift`.
- `TauCeti.Manifold.leftQuotientHomeomorphRightQuotient`, `TauCeti.Manifold.compactSpace_leftQuotient_iff_compactSpace_quotientGroup`, `TauCeti.Manifold.leftQuotientMetric`, `TauCeti.Manifold.isPseudoLocalIsometry_leftQuotientMk`, `TauCeti.Manifold.isPeriodicPseudoGeodesic_leftQuotient_coset`, `TauCeti.Manifold.isWeaklyClosedPseudoGeodesicOn_leftQuotient_radial`, `TauCeti.Manifold.exists_lift_of_isClosedPseudoGeodesicOn_leftQuotient`, `TauCeti.Manifold.exists_lift_of_isWeaklyClosedPseudoGeodesicOn_leftQuotient`, `TauCeti.Manifold.coset_holonomy_of_const_leftTrivializedVelocity`, `TauCeti.Manifold.coset_holonomy_of_radial_leftTrivializedVelocity`.
- `TauCeti.Manifold.rightQuotientMetric`, `TauCeti.Manifold.isPseudoLocalIsometry_rightQuotientMk`, `TauCeti.Manifold.isHomogeneousPseudoRiemannian_rightQuotientMetric`, `TauCeti.Manifold.isPeriodicPseudoGeodesic_rightQuotient_exp`.
- `TauCeti.Manifold.descendedCircleMetric`, `TauCeti.Manifold.descendedCircleMetric_witness`.

**Literature-linked results**

- *theorem, close match* — Proves signature preservation, local-isometry covering properties, geodesic lifting and coset holonomy formulas, and homogeneity of right quotients G / Γ under left-invariant right-Γ-invariant pseudo-Riemannian metrics. (59 declarations; Kobayashi 1972)

**Sources**: [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*; [Kobayashi & Nomizu 1996](https://openalex.org/W1481420904), *Foundations of Differential Geometry*; [Kobayashi 1972](https://doi.org/10.1007/978-3-642-61981-6), *Transformation Groups in Differential Geometry*


