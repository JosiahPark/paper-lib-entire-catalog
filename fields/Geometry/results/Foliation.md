# Foliation

Area `PaperLib.Geometry.Foliation` of DeepMind's PaperLib: 21 modules, 819 public theorems, 286 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AssociatedFormalNeighborhood` | 14 | Associated Formal Neighborhoods Along a Smooth Manifold |
| `CechDeRham` | 77 | Crainic–Moerdijk Čech–de Rham Bicomplex and Algebraic Godbillon–Vey Classes |
| `CodimOneEuclidean` | 75 | Codimension-One Foliation Differential Calculus on Euclidean Space |
| `FoliatedBundle` | 52 | Foliated Fiber Bundles, Mather–Thurston Acyclicity, and Bott Vanishing |
| `FormalCoordDiffeology` | 14 | Projective-Limit Diffeologies on Formal Power Series, Vector Fields, and Automorphisms |
| `FormalExponential` | 23 | Formal Exponential Map on Multivariate Formal Vector Fields |
| `FormalFoliation` | 54 | Formal Singular Foliations Along a Leaf, Formal Connections, and Product Witnesses |
| `FormalLogarithm` | 13 | Formal Logarithm Map on Congruence Subgroups of Formal Automorphisms |
| `FormalNeighborhood` | 99 | Formal Neighborhoods, Formal Tubular Neighborhoods, and Formal Vector Fields |
| `FormalSymmetryGroup` | 25 | Inner and Outer Symmetry Groups of Formal Singular Foliations |
| `Frobenius` | 57 | Integrable Distributions, the Frobenius Theorem, and Superderivation Involutivity |
| `GodbillonVey` | 32 | Godbillon–Vey Invariant, Foliated Tension Form, and Sullivan Foliated Currents |
| `LeafCompleteness` | 19 | Intrinsic Leaf Manifold Structure and Geodesic Completeness for Smooth Euclidean Foliations |
| `LeafRigidity` | 52 | Leaf Stability, Flat-Leaf Rigidity, and the Stable Bernstein Property for Euclidean Foliations |
| `Operators` | 60 | Leafwise Riemannian Operators, Foliated Tension, and Extrinsic Parseval Frames |
| `SecondFundamental` | 39 | Leafwise Second Fundamental Form, Mean Curvature, and Baxendale Divergence Identity |
| `SingularRiemannian` | 23 | Regular and Singular Riemannian Foliations and Concentric Sphere Orbit Witnesses |
| `SolvableStructure/Basic` | 23 | Symmetries of Distributions and Solvable Structures |
| `SolvableStructure/Pfaffian` | 16 | Triangular Exterior Derivatives and Local Exactness of Associated Pfaffian Forms |
| `SolvableStructure/PfaffianCoframe` | 23 | Solvable Structure Volume Factors, Pfaffian Coframes, and Regularity |
| `YangMillsConnection` | 29 | Diffeological Group Bundles, Restricted Holonomy, and Vertical Lie Actions |

### Associated Formal Neighborhoods Along a Smooth Manifold

`PaperLib.Geometry.Foliation.AssociatedFormalNeighborhood` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Foliation/AssociatedFormalNeighborhood.lean) · 14 public theorems · 12 definitions · 966 lines

This module constructs the **associated formal neighborhood** `(P × ℝ[[y₁, ..., y_d]]) / H` of codimension `d` along a finite-dimensional smooth manifold `L` from a diffeological principal `H`-bundle `P → L` and a smooth homomorphism `ρ : H →* MvPowerSeries.CoordAuto (Fin d) ℝ`, proved solely under standard Lean axioms.

**Main declarations**

- `FormalFoliation.AssociatedFormalSection`: smooth `H`-equivariant sections `P|_U → ℝ[[y₁, ..., y_d]]`, with `CommRing`, `Algebra ℝ`, and `@[simp]` evaluation lemmas.
- `FormalFoliation.associatedFormalNeighborhood`: the `FormalNeighborhood 𝓘(ℝ, E) L d` formed by associated formal sections, with restriction, filtration, augmentation, and local trivializations.
- `FormalFoliation.associatedSectionEquiv`: `ℝ`-algebra equivalence identifying `(associatedFormalNeighborhood P ρ hρ).Section U` with `AssociatedFormalSection P ρ U`, together with unfolding lemmas (`associatedFormalNeighborhood_carrier`, `associatedSectionEquiv_res_toFun`, `associatedSectionEquiv_aug_apply`, `associatedFormalNeighborhood_mem_fil_iff`).

**Sources**: [Candel & Conlon 1999](https://doi.org/10.1090/gsm/023), *Foliations I*; [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*; [Kamber & Tondeur 1975](https://doi.org/10.1007/bfb0081558), *Foliated Bundles and Characteristic Classes*; [Androulidakis & Skandalis 2009](https://doi.org/10.1515/crelle.2009.001), *The holonomy groupoid of a singular foliation*; [Kamber & Tondeur 1974](https://doi.org/10.1007/bf01189091), *Characteristic invariants of foliated bundles*


### Crainic–Moerdijk Čech–de Rham Bicomplex and Algebraic Godbillon–Vey Classes

`PaperLib.Geometry.Foliation.CechDeRham` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Foliation/CechDeRham.lean) · 77 public theorems · 21 definitions · 1,056 lines

Formalizes the Crainic–Moerdijk Čech–de Rham bigraded DGA over arbitrary categories, the degree-`3` CDGA Godbillon–Vey class with gauge/scaling invariance, and explicit `𝔰𝔩₂(ℚ)` and `Fin 2` witnesses.

**Main declarations**

- `TauCeti.Manifold.NerveChain`, `TauCeti.Manifold.CechCochain`, `TauCeti.Manifold.IsBideg`, `TauCeti.Manifold.cechFace`, `TauCeti.Manifold.cechHorizDiff`, `TauCeti.Manifold.cechVertDiff`, `TauCeti.Manifold.cechCup`, `TauCeti.Manifold.cechHorizDiff_comp_eq_zero`, `TauCeti.Manifold.cechVertDiff_comp_eq_zero`, `TauCeti.Manifold.cechCup_assoc`, `TauCeti.Manifold.cechHorizDiff_cechVertDiff_anticomm`, `TauCeti.Manifold.cechVertDiff_cechCup`, `TauCeti.Manifold.cechHorizDiff_cechCup`.
- `TauCeti.Manifold.cdgaGodbillonVeyClass`, `TauCeti.Manifold.cdga_godbillonVey_gauge_coboundary`, `TauCeti.Manifold.cdgaGodbillonVeyClass_gauge_invariant`, `TauCeti.Manifold.cdga_godbillonVey_scale_coboundary`, `TauCeti.Manifold.cdgaGodbillonVeyClass_scale_invariant`.
- `TauCeti.Manifold.sl2CEGrading`, `TauCeti.Manifold.sl2CEDiff`, `TauCeti.Manifold.isCommDGAlgebra_sl2CE`, `TauCeti.Manifold.sl2CEDiff_eq_zero_on_deg2`, `TauCeti.Manifold.sl2CE_godbillonVeyClass_ne_zero`, `TauCeti.Manifold.sl2CE_zero_godbillonVeyClass_eq_zero`, `TauCeti.Manifold.finTwo_sl2CE_bicomplex_witness`.

**Sources**: [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*; [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*; [Candel & Conlon 1999](https://doi.org/10.1090/gsm/023), *Foliations I*; [Kamber & Tondeur 1975](https://doi.org/10.1007/bfb0081558), *Foliated Bundles and Characteristic Classes*; [Hurder & Katok 1990](https://doi.org/10.1007/bf02699130), *Differentiability, rigidity and Godbillon-Vey classes for Anosov flows*; [Kamber & Tondeur 1974](https://doi.org/10.1007/bf01189091), *Characteristic invariants of foliated bundles*


### Codimension-One Foliation Differential Calculus on Euclidean Space

`PaperLib.Geometry.Foliation.CodimOneEuclidean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Foliation/CodimOneEuclidean.lean) · 75 public theorems · 16 definitions · 1,486 lines

Flags: 1 formalization caveat

Differential-geometric calculus for a transversely oriented codimension-one foliation `F` on a finite-dimensional Euclidean space `E` (in particular `EuclideanSpace ℝ (Fin (n + 1))`), defined by a smooth unit normal vector field `N : E → E`:

1. **Core operators**: shape operator `shapeOp`, normal curvature vector `normalCurvatureVec`, Euclidean divergence `divVec` (linked to `TauCeti.Manifold.divergence` and the divergence theorem `integral_divVec_eq_zero`), leafwise mean curvature `leafMeanCurvature`, leafwise gradient `leafGrad`, normal derivative `normalDeriv`, tangential trace `tangentialTrace`, squared norm `shapeOpNormSq`, leafwise divergence `leafDiv`, and leafwise Laplacian `leafLaplacian`, with bridges to `foliatedGrad`, `foliatedDiv`, and `foliatedLaplacian`.
2. **Symmetry, Cauchy–Schwarz, and leafwise constancy**: involutivity implies symmetry of `shapeOp` on `F.distribution` (`inner_shapeOp_comm`), Frobenius formula and nonnegativity for `shapeOpNormSq`, the pointwise bound `n * H² ≤ |A|²` (`mul_sq_leafMeanCurvature_le_shapeOpNormSq`), and `isLeafConstant_iff_forall_fderiv_eq_zero`.
3. **Differential identities for CMC and minimal foliations**: `gradient_leafMeanCurvature_eq`, `fderiv_normalDeriv_leafMeanCurvature`, `leafGrad_normalDeriv_leafMeanCurvature`, `normalDeriv_leafMeanCurvature_constant_sign_on_leaf`, `divVec_normalCurvatureVec`, `divVec_eq_leafDiv_sub_inner_normalCurvatureVec`, `leafLaplacian_eq_tangentialTrace_hessian_add`, `leafDiv_normalCurvatureVec_of_minimal`, and `oshikiri_pointwise_stability_identity`.
4. **Concrete `[Nontrivial]` witnesses**: horizontal hyperplane foliation on `EuclideanSpace ℝ (Fin (n + 1))` and a smooth non-minimal, non-CMC unit normal on `ℝ²`.

**Main declarations**

- `TauCeti.Manifold.shapeOp`, `TauCeti.Manifold.normalCurvatureVec`, `TauCeti.Manifold.divVec`, `TauCeti.Manifold.leafMeanCurvature`, `TauCeti.Manifold.normalDeriv`, `TauCeti.Manifold.leafGrad`, `TauCeti.Manifold.tangentialTrace`, `TauCeti.Manifold.shapeOpNormSq`, `TauCeti.Manifold.leafDiv`, `TauCeti.Manifold.leafLaplacian`.
- `TauCeti.Manifold.IsLeafConstant`, `TauCeti.Manifold.IsCMCFoliation`, `TauCeti.Manifold.inner_shapeOp_comm`, `TauCeti.Manifold.mul_sq_leafMeanCurvature_le_shapeOpNormSq`, `TauCeti.Manifold.gradient_leafMeanCurvature_eq`, `TauCeti.Manifold.leafGrad_normalDeriv_leafMeanCurvature`, `TauCeti.Manifold.normalDeriv_leafMeanCurvature_constant_sign_on_leaf`, `TauCeti.Manifold.divVec_normalCurvatureVec`, `TauCeti.Manifold.divVec_eq_leafDiv_sub_inner_normalCurvatureVec`, `TauCeti.Manifold.leafLaplacian_eq_tangentialTrace_hessian_add`, `TauCeti.Manifold.oshikiri_pointwise_stability_identity`.

**Sources**: [Candel & Conlon 1999](https://doi.org/10.1090/gsm/023), *Foliations I*; [Tondeur 1997](https://doi.org/10.1007/978-3-0348-8914-8), *Geometry of Foliations*; [Oshikiri 1981](https://doi.org/10.2748/tmj/1178229500), *A remark on minimal foliations*; [Sullivan 1976](https://doi.org/10.1007/bf01390011), *Cycles for the dynamical study of foliated manifolds and complex manifolds*; [Simons 1968](https://doi.org/10.2307/1970556), *Minimal Varieties in Riemannian Manifolds*


### Foliated Fiber Bundles, Mather–Thurston Acyclicity, and Bott Vanishing

`PaperLib.Geometry.Foliation.FoliatedBundle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Foliation/FoliatedBundle.lean) · 52 public theorems · 7 definitions · 953 lines

Under standard Lean axioms, infrastructure for foliated fiber bundles, cohomology-acyclic classifying maps, Pontryagin Bott vanishing, Mather–Thurston homotopy factorizations, and cobordisms of bundle classifying maps:

1. **Transverse foliations on submersions and smooth fiber bundles**: `TauCeti.IsTransverseFoliation` for a differentiable map `π : E → B` and a rank-`k` foliation `F : TauCeti.Foliation IE n E k`, rank–codimension identities `finrank_ker_add_eq_of_isTransverseFoliation` and `IsTransverseFoliation.codim_eq_finrank_ker`, surjectivity of `mfderiv` when `k = Module.finrank ℝ EB`, the `TauCeti.ManifoldTotalSpace` projection specialization, the product trivial foliation `horizontalFoliation`, and `[Nontrivial]` positive and negative witnesses on `ℝ × ℝ`.
2. **Cohomology-acyclic maps**: `TauCeti.IsSingularCohomologyIso` over any commutative ring `K`, homotopy invariance, identity/composition/homotopy-equivalence closure, the induced `K`-algebra isomorphism `singularCohomologyRingEquivOfIsSingularCohomologyIso` on `TopCat.SingularCohomologyRing`, and `[Nontrivial]` positive/negative witnesses.
3. **Pontryagin Bott vanishing and fiber-integration deduction**: `TauCeti.SatisfiesPontryaginBottVanishing`, homogeneous monomial vanishing, even-codimension specialization, graded pullback stability, and `fiberIntegration_vanishing` via projection-formula pushforward (`π_shriek (e * π^* y) = (2 : ℚ) • y`), with witnesses.
4. **Mather–Thurston acyclicity and flat bordism lifting**: `TauCeti.HasMatherThurstonFactorization` and `ne_zero_of_hasMatherThurstonFactorization` (both ring-level and degreewise), together with `TauCeti.AreCobordantFiberBundles`, cylinder reflexivity, symmetry, postcomposition functoriality, cobordism-lift nonvanishing, and `[Nontrivial]` positive/negative witnesses.

**Main declarations**

- `TauCeti.IsTransverseFoliation`, `TauCeti.finrank_ker_add_eq_of_isTransverseFoliation`, `TauCeti.IsTransverseFoliation.codim_eq_finrank_ker`, `TauCeti.IsTransverseFoliation.surjective_mfderiv`, `TauCeti.isTransverseFoliation_manifoldTotalSpace_iff`, `TauCeti.horizontalFoliation`, `TauCeti.isTransverseFoliation_horizontalFoliation`.
- `TauCeti.IsSingularCohomologyIso`, `TauCeti.isSingularCohomologyIso_id`, `TauCeti.isSingularCohomologyIso_comp`, `TauCeti.isSingularCohomologyIso_of_homotopyEquiv`, `TauCeti.bijective_singularCohomologyRingMap_of_isSingularCohomologyIso`, `TauCeti.singularCohomologyRingEquivOfIsSingularCohomologyIso`.
- `TauCeti.SatisfiesPontryaginBottVanishing`, `TauCeti.SatisfiesPontryaginBottVanishing.prod_eq_zero`, `TauCeti.SatisfiesPontryaginBottVanishing.even_codim_prod_eq_zero`, `TauCeti.SatisfiesPontryaginBottVanishing.pullback`, `TauCeti.SatisfiesPontryaginBottVanishing.fiberIntegration_vanishing`.
- `TauCeti.HasMatherThurstonFactorization`, `TauCeti.ne_zero_of_hasMatherThurstonFactorization`, `TauCeti.ne_zero_singularCohomologyMap_of_hasMatherThurstonFactorization`, `TauCeti.hasMatherThurstonFactorization_id_real`, `TauCeti.not_hasMatherThurstonFactorization_const_real_sphere`, `TauCeti.AreCobordantFiberBundles`, `TauCeti.AreCobordantFiberBundles.refl`, `TauCeti.AreCobordantFiberBundles.symm`, `TauCeti.AreCobordantFiberBundles.comp`, `TauCeti.ne_zero_of_hasMatherThurstonFactorization_of_cobordism`.

**Sources**: [Candel & Conlon 1999](https://doi.org/10.1090/gsm/023), *Foliations I*; [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*; [Kamber & Tondeur 1975](https://doi.org/10.1007/bfb0081558), *Foliated Bundles and Characteristic Classes*; [Kamber & Tondeur 1974](https://doi.org/10.1007/bf01189091), *Characteristic invariants of foliated bundles*


### Projective-Limit Diffeologies on Formal Power Series, Vector Fields, and Automorphisms

`PaperLib.Geometry.Foliation.FormalCoordDiffeology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Foliation/FormalCoordDiffeology.lean) · 14 public theorems · 3 definitions · 465 lines

This module equips multivariate formal power series `MvPowerSeries σ ℝ`, formal vector fields `MvPowerSeries.FormalVectorField σ ℝ`, and formal coordinate automorphisms `MvPowerSeries.CoordAuto σ ℝ` with their coefficientwise projective-limit diffeologies, and proves that `CoordAuto σ ℝ` is a diffeological group for every finite coordinate set `σ`.

**Main declarations**

- `MvPowerSeries.mvPowerSeriesDiffeology`, `MvPowerSeries.isPlot_mvPowerSeriesDiffeology_iff`, `MvPowerSeries.dSmooth_mvPowerSeriesDiffeology_iff`: projective-limit diffeology on `MvPowerSeries σ ℝ` induced by all monomial coefficient evaluations `coeff d`.
- `MvPowerSeries.FormalVectorField.diffeologicalSpace`, `MvPowerSeries.FormalVectorField.isPlot_diffeologicalSpace_iff`, `MvPowerSeries.FormalVectorField.dSmooth_diffeologicalSpace_iff`, `MvPowerSeries.FormalVectorField.vanishingDiffeology`, `MvPowerSeries.FormalVectorField.isPlot_vanishingDiffeology_iff`, `MvPowerSeries.FormalVectorField.dSmooth_vanishingDiffeology_iff`: projective-limit diffeology on `FormalVectorField σ ℝ` and its subspace diffeology on `vanishingLieSubalgebra σ ℝ k hk`.
- `MvPowerSeries.CoordAuto.instDiffeologicalSpace`, `MvPowerSeries.CoordAuto.isPlot_iff`, `MvPowerSeries.CoordAuto.dSmooth_iff`, `MvPowerSeries.CoordAuto.contDiff_coeff_mul`, `MvPowerSeries.CoordAuto.contDiff_coeff_substComp`, `MvPowerSeries.CoordAuto.instDSmoothMul`, `MvPowerSeries.CoordAuto.instDSmoothInv`, `MvPowerSeries.CoordAuto.instIsDiffeologicalGroup`: projective-limit diffeology on `CoordAuto σ ℝ`, coefficientwise smoothness of formal power series multiplication and substitution, and the diffeological group structure on `CoordAuto σ ℝ`.

**Sources**: [Candel & Conlon 1999](https://doi.org/10.1090/gsm/023), *Foliations I*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Iglesias-Zemmour 2013](https://doi.org/10.1090/surv/185), *Diffeology*; [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*


### Formal Exponential Map on Multivariate Formal Vector Fields

`PaperLib.Geometry.Foliation.FormalExponential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Foliation/FormalExponential.lean) · 23 public theorems · 13 definitions · 894 lines

This module develops finite-dimensional total-degree polynomial truncations and constructs the formal exponential map `MvPowerSeries.CoordAuto.formalExp : FormalVectorField.vanishingLieSubalgebra σ ℝ 1 le_rfl → CoordAuto σ ℝ` via `NormedSpace.exp` on truncated derivations, proving:

- coefficientwise operator-exponential unfolding (`CoordAuto.substAlgEquiv_formalExp`, `CoordAuto.formalExp_apply_coeff`),
- one-parameter subgroup laws (`CoordAuto.formalExp_zero`, `CoordAuto.formalExp_smul_add`, `CoordAuto.formalExp_neg`),
- conjugation equivariance under formal coordinate automorphisms (`CoordAuto.formalExp_conj`),
- origin Jacobian exponential identity and positive determinant (`CoordAuto.jacobianHom_formalExp`, `CoordAuto.det_jacobianHom_formalExp_pos`),
- diffeological smoothness (`CoordAuto.dSmooth_formalExp`), and
- preservation of higher-order vanishing filtrations into congruence subgroups (`CoordAuto.formalExp_mem_congruenceSubgroup`).

**Main declarations**

- `MvPowerSeries.TruncIdx`, `MvPowerSeries.TruncPoly`, `MvPowerSeries.truncMap`, `MvPowerSeries.truncLift`, `MvPowerSeries.truncProj`, `MvPowerSeries.truncMul`, `MvPowerSeries.truncDeriv`, `MvPowerSeries.truncAlgEquiv`: finite-dimensional total-degree truncation operators on formal power series, derivations, and coordinate automorphisms.
- `MvPowerSeries.CoordAuto.formalExp`: constructive formal exponential map sending a formal vector field vanishing at the origin to its time-`1` formal coordinate automorphism.
- `MvPowerSeries.CoordAuto.substAlgEquiv_formalExp`, `MvPowerSeries.CoordAuto.formalExp_apply_coeff`: coefficientwise unfolding formulas for `formalExp`.
- `MvPowerSeries.CoordAuto.formalExp_zero`, `MvPowerSeries.CoordAuto.formalExp_smul_add`, `MvPowerSeries.CoordAuto.formalExp_neg`: one-parameter subgroup properties of `formalExp`.
- `MvPowerSeries.CoordAuto.formalExp_conj`: conjugation equivariance `φ * formalExp D * φ⁻¹ = formalExp (pushforwardDeriv φ D)`.
- `MvPowerSeries.CoordAuto.jacobianHom_formalExp`, `MvPowerSeries.CoordAuto.det_jacobianHom_formalExp_pos`: origin Jacobian of `formalExp D` equals `NormedSpace.exp (linearPart σ ℝ D)` with positive determinant.
- `MvPowerSeries.CoordAuto.dSmooth_formalExp`: diffeological smoothness of `formalExp`.
- `MvPowerSeries.CoordAuto.formalExp_mem_congruenceSubgroup`: `formalExp D ∈ congruenceSubgroup σ ℝ (k - 1)` whenever `D` vanishes to order `k ≥ 2`.

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Warner 1983](https://doi.org/10.1007/978-1-4757-1799-0), *Foundations of Differentiable Manifolds and Lie Groups*; [Olver 1993](https://doi.org/10.1007/978-1-4612-4350-2), *Applications of Lie Groups to Differential Equations*; [Iglesias-Zemmour 2013](https://doi.org/10.1090/surv/185), *Diffeology*; [Androulidakis & Skandalis 2009](https://doi.org/10.1515/crelle.2009.001), *The holonomy groupoid of a singular foliation*


### Formal Singular Foliations Along a Leaf, Formal Connections, and Product Witnesses

`PaperLib.Geometry.Foliation.FormalFoliation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Foliation/FormalFoliation.lean) · 54 public theorems · 27 definitions · 1,384 lines

This module develops formal singular foliations along a smooth manifold `L` of codimension `d`, including canonical horizontal and vertical lifts on the trivial formal neighborhood, fiber evaluation in local trivializations, isomorphisms and isomorphism classes of formal singular foliations, transverse singular foliations, formal Ehresmann and foliation connections, curvature and flatness, and the canonical trivial product foliation together with positive and negative witnesses on `L = ℝ`.

**Public declarations** (extracted from source; the module docstring lists none)

`coeffDeriv`, `coeff_coeffDeriv`, `coeffDeriv_pderiv`, `trivialHorizontalLift`, `coeff_trivialHorizontalLift`, `trivialHorizontalLift_isTangent`, `baseDeriv_trivialHorizontalLift`, `trivialHorizontalLift_isPiCompatible`, `trivialHorizontalLift_add`, `trivialHorizontalLift_smul`, `trivialHorizontalLift_restrict`, `lie_trivialHorizontalLift`, `trivialVerticalLift`, `trivialVerticalLift_deriv_apply`, `trivialVerticalLift_isVertical`, `trivialVerticalLift_isTangent_of_vanishing`, `trivialVerticalLift_restrict`, `trivialVerticalLift_add`, `trivialVerticalLift_smul`, `lie_trivialHorizontalLift_trivialVerticalLift`, `lie_trivialVerticalLift`, `LocalTriv.IsCompatibleWith`, `LocalTriv.isCompatibleWith_iff`, `trivialLocalTriv_isCompatibleWith_trivialTubular`, `LocalTriv.fiberDeriv`, `LocalTriv.fiberDeriv_X`, `LocalTriv.fiberDeriv_zero`, `LocalTriv.fiberDeriv_add`, `LocalTriv.fiberDeriv_smul`, `LocalTriv.fiberDeriv_restrict`, `fiberDeriv_trivialVerticalLift`, `fiberDeriv_trivialHorizontalLift`, `FormalSingularFoliationAlongLeaf`, `Iso`, `refl`, `refl_nbhdIso`, `symm`, `symm_nbhdIso`, `trans`, `trans_nbhdIso` …

**Sources**: [Candel & Conlon 1999](https://doi.org/10.1090/gsm/023), *Foliations I*; [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*; [Androulidakis & Skandalis 2009](https://doi.org/10.1515/crelle.2009.001), *The holonomy groupoid of a singular foliation*; [Sussmann 1973](https://doi.org/10.1090/s0002-9947-1973-0321133-2), *Orbits of Families of Vector Fields and Integrability of Distributions*; [Kamber & Tondeur 1975](https://doi.org/10.1007/bfb0081558), *Foliated Bundles and Characteristic Classes*


### Formal Logarithm Map on Congruence Subgroups of Formal Automorphisms

`PaperLib.Geometry.Foliation.FormalLogarithm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Foliation/FormalLogarithm.lean) · 13 public theorems · 7 definitions · 886 lines

This module constructs the formal logarithm map `MvPowerSeries.CoordAuto.formalLog` from `CoordAuto.congruenceSubgroup σ ℝ 1` to `FormalVectorField.vanishingLieSubalgebra σ ℝ 2 (by omega)` via the nilpotent Mercator polynomial on finite-dimensional total-degree truncations of `(φ⁻¹)* - id`, and establishes:

- coefficientwise Mercator series expansion (`CoordAuto.formalLog_apply`, `CoordAuto.formalLog_apply_coeff`),
- vanishing on the identity (`CoordAuto.formalLog_one`),
- two-sided inverse correspondence with `MvPowerSeries.formalExp` (`CoordAuto.formalExp_formalLog`, `CoordAuto.formalLog_formalExp`),
- preservation of higher-order congruence filtrations (`CoordAuto.formalLog_mem_vanishing`),
- diffeological smoothness (`CoordAuto.dSmooth_formalLog`),
- the canonical bijection `formalExpCongruenceEquiv` between `vanishingLieSubalgebra σ ℝ k hk` and `CoordAuto.congruenceSubgroup σ ℝ (k - 1)` for `k ≥ 2`, and
- explicit quadratic-order non-triviality witnesses (`sq_pderiv_mem_vanishing_two`, `formalExp_sq_pderiv_mem_congruenceSubgroup`, `formalExp_sq_pderiv_ne_one`, `formalLog_formalExp_sq_pderiv`).

**Main declarations**

- `MvPowerSeries.CoordAuto.formalLog`: constructive formal logarithm map on `CoordAuto.congruenceSubgroup σ ℝ 1`.
- `MvPowerSeries.CoordAuto.formalLog_apply`, `MvPowerSeries.CoordAuto.formalLog_apply_coeff`: coefficientwise nilpotent logarithm expansion of `CoordAuto.formalLog φ`.
- `MvPowerSeries.CoordAuto.formalLog_one`: `CoordAuto.formalLog 1 = 0`.
- `MvPowerSeries.CoordAuto.formalExp_formalLog`, `MvPowerSeries.CoordAuto.formalLog_formalExp`: two-sided inverse identities between `formalExp` and `CoordAuto.formalLog`.
- `MvPowerSeries.CoordAuto.formalLog_mem_vanishing`: `CoordAuto.formalLog φ` vanishes to order at least `k` whenever `φ ∈ congruenceSubgroup σ ℝ (k - 1)` for `k ≥ 2`.
- `MvPowerSeries.CoordAuto.dSmooth_formalLog`: diffeological smoothness of `CoordAuto.formalLog`.
- `MvPowerSeries.formalExpCongruenceEquiv`, `MvPowerSeries.formalExpCongruenceEquiv_apply`, `MvPowerSeries.formalExpCongruenceEquiv_symm_apply`: canonical equivalence between formal vector fields vanishing to order `k ≥ 2` and the `(k - 1)`-th congruence subgroup.

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Warner 1983](https://doi.org/10.1007/978-1-4757-1799-0), *Foundations of Differentiable Manifolds and Lie Groups*; [Olver 1993](https://doi.org/10.1007/978-1-4612-4350-2), *Applications of Lie Groups to Differential Equations*; [Iglesias-Zemmour 2013](https://doi.org/10.1090/surv/185), *Diffeology*


### Formal Neighborhoods, Formal Tubular Neighborhoods, and Formal Vector Fields

`PaperLib.Geometry.Foliation.FormalNeighborhood` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Foliation/FormalNeighborhood.lean) · 99 public theorems · 44 definitions · 1,316 lines

This module develops the reusable, paper-independent theory of formal neighborhoods of a smooth manifold `L` of codimension `d`, formal tubular neighborhoods, and sheaves of formal vector fields along `L`, including tangency to the leaf, base derivations, pushforwards along isomorphisms, projected derivations, `π`-compatibility, and verticality.

**Public declarations** (extracted from source; the module docstring lists none)

`smoothRestrict`, `smoothRestrict_apply`, `smoothRestrict_refl`, `smoothRestrict_comp`, `evalAt`, `evalAt_apply`, `mvPowerSeriesRestrict`, `coeff_mvPowerSeriesRestrict`, `constantCoeff_mvPowerSeriesRestrict`, `mvPowerSeriesRestrict_C`, `mvPowerSeriesRestrict_X`, `mvPowerSeriesRestrict_refl`, `mvPowerSeriesRestrict_comp`, `mvPowerSeriesEvalAt`, `coeff_mvPowerSeriesEvalAt`, `mvPowerSeriesEvalAt_restrict`, `mvPowerSeriesConst`, `coeff_mvPowerSeriesConst`, `mvPowerSeriesRestrict_const`, `mvPowerSeriesEvalAt_const`, `smoothTopEquiv`, `smoothTopEquiv_apply`, `smoothTopEquiv_symm_apply`, `tangentSpaceInclusionEquiv`, `tangentSpaceInclusionEquiv_apply`, `tangentSpaceInclusionEquiv_symm_apply`, `contMDiff_openSection`, `smoothVectorFieldRestrict`, `smoothVectorFieldRestrict_apply`, `smoothVectorFieldToTop`, `smoothVectorFieldToTop_apply`, `smoothVectorFieldToTop_add`, `smoothVectorFieldToTop_smul`, `smoothLieBracket`, `smoothLieBracket_apply`, `vectorFieldDerivation_smoothLieBracket`, `smoothVectorFieldRestrict_smoothLieBracket`, `smoothVectorFieldToTop_smoothLieBracket`, `AlgFamily`, `AlgFamily.Section` …

**Sources**: [Candel & Conlon 1999](https://doi.org/10.1090/gsm/023), *Foliations I*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*; [Androulidakis & Skandalis 2009](https://doi.org/10.1515/crelle.2009.001), *The holonomy groupoid of a singular foliation*; [Kamber & Tondeur 1975](https://doi.org/10.1007/bfb0081558), *Foliated Bundles and Characteristic Classes*


### Inner and Outer Symmetry Groups of Formal Singular Foliations

`PaperLib.Geometry.Foliation.FormalSymmetryGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Foliation/FormalSymmetryGroup.lean) · 25 public theorems · 8 definitions · 664 lines

This module constructs and analyzes the inner and outer symmetry groups of a formal singular foliation `T : MvPowerSeries.FormalSingularFoliation σ ℝ` over a finite coordinate index set `σ`:

- every vector field `D ∈ T` integrates via `MvPowerSeries.formalExp` to a formal symmetry of `T` (`formalExp_mem_symGroup`),
- the inner symmetry group `T.innerGroup` and its order-`k` filtration `T.innerGroupGe k` are normal subgroups of `T.symGroup` (`innerSubgroupInSym_normal`, `innerGroupGe_normal_in_symGroup`),
- the outer symmetry group `T.outerGroup = T.symGroup ⧸ T.innerSubgroupInSym` inherits a diffeological group structure under the quotient diffeology (`isDiffeologicalGroup_outerGroup`, `dSmooth_outerProj`),
- preimage subgroups `T.symGroupPreimage K` along `T.outerProj` are diffeological groups sandwiched between `T.innerGroup` and `T.symGroup` (`isDiffeologicalGroup_symGroupPreimage`), and
- explicit positive and negative witnesses on the concentric-circles foliation and the zero foliation (`jacobianHom_formalExp_concentricCirclesGen`, `formalExp_concentricCirclesGen_ne_one`, `formalExp_concentricCirclesGen_mem_innerGroup`, `innerGroup_bot`, `outerGroupBotEquiv`, `outerGroup_bot_nontrivial`).

**Main declarations**

- `MvPowerSeries.FormalSingularFoliation.formalExp_mem_symGroup`: `formalExp D ∈ T.symGroup` for every `D ∈ T`.
- `MvPowerSeries.FormalSingularFoliation.innerGroup`, `innerGroup_def`, `formalExp_mem_innerGroup`: subgroup generated by `{formalExp D | D ∈ T}`.
- `MvPowerSeries.FormalSingularFoliation.innerGroupGe`, `innerGroupGe_def`, `formalExp_mem_innerGroupGe`, `innerGroupGe_le_innerGroup`, `innerGroupGe_le_congruenceSubgroup`: order-`k` inner symmetry filtration.
- `MvPowerSeries.FormalSingularFoliation.innerGroup_le_symGroup`, `innerSubgroupInSym`, `mem_innerSubgroupInSym_iff`, `innerSubgroupInSym_normal`, `innerGroupGeInSym`, `mem_innerGroupGeInSym_iff`, `innerGroupGe_normal_in_symGroup`: normality of `T.innerGroup` and `T.innerGroupGe k` inside `T.symGroup`.
- `MvPowerSeries.FormalSingularFoliation.outerGroup`, `outerProj`, `outerProj_def`, `outerProj_surjective`, `ker_outerProj`, `dSmooth_outerProj`, `isDiffeologicalGroup_outerGroup`: outer symmetry group and its quotient diffeological group structure.
- `MvPowerSeries.FormalSingularFoliation.symGroupPreimage`, `mem_symGroupPreimage_iff`, `innerGroup_le_symGroupPreimage`, `symGroupPreimage_le_symGroup`, `isDiffeologicalGroup_symGroupPreimage`: intermediate diffeological symmetry groups.

**Sources**: [Candel & Conlon 1999](https://doi.org/10.1090/gsm/023), *Foliations I*; [Olver 1993](https://doi.org/10.1007/978-1-4612-4350-2), *Applications of Lie Groups to Differential Equations*; [Androulidakis & Skandalis 2009](https://doi.org/10.1515/crelle.2009.001), *The holonomy groupoid of a singular foliation*; [Iglesias-Zemmour 2013](https://doi.org/10.1090/surv/185), *Diffeology*


### Integrable Distributions, the Frobenius Theorem, and Superderivation Involutivity

`PaperLib.Geometry.Foliation.Frobenius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Foliation/Frobenius.lean) · 57 public theorems · 13 definitions · 1,138 lines

In Lean with standard axioms, reusable differential-geometric and superalgebraic infrastructure for integrable tangent distributions, local Frobenius flat-slice embeddings, and graded involutivity of superderivation distributions:

1. **Integrable distributions and the Frobenius theorem (`Foliation`)**:
- `Foliation.IsIntegrableDistribution`: existence of a packaged `k`-dimensional `C^m` integral manifold passing through every point of `M`.
- `Foliation.IsLocallyEmbeddedIntegralDistribution`: existence around every point of `M` of a `C^m` partial diffeomorphism flattening a locally embedded `C^m` integral submanifold onto an affine subspace slice.
- `TauCeti.IsInvolutiveDistribution.exists_integralManifold`: packages the flat-chart plaque through any point of a finite-dimensional boundaryless `C^r` manifold into a `TauCeti.IntegralManifold` modelled on `EuclideanSpace ℝ (Fin k)`.
- `Foliation.isIntegrableDistribution_iff_isInvolutiveDistribution`: the Frobenius integrability theorem equating `C^m`-integrability (`2 ≤ m`, `m + 1 ≤ r`) with involutivity.
- `Foliation.isLocallyEmbeddedIntegralDistribution_iff_isInvolutiveDistribution`: the embedded flat-slice Frobenius theorem.
- `Foliation.isInvolutiveDistribution_iff_sections_closed` and `Foliation.isIntegrableDistribution_iff_sections_closed`: Lie-subalgebra characterization on local `C^m` sections via the Levi form.
- Concrete witnesses: `Foliation.isIntegrableDistribution_top`, `Foliation.isIntegrableDistribution_const`, and `Foliation.not_isIntegrableDistribution_standardContactDistribution` (showing that `TauCeti.standardContactDistribution ℝ` on `ℝ³` is `C^∞` of rank `2` yet non-integrable).
2. **Superalgebraic Frobenius involutivity (`Superalgebra`)**:
- `Superalgebra.IsInvolutiveSuperderivationDistribution`: closure of a graded `R`-submodule `𝒟 : ZMod 2 → Submodule R (A →ₗ[R] A)` of homogeneous superderivations under the Koszul supercommutator `Superalgebra.supercommutator i j`.
- `Superalgebra.not_isInvolutiveSuperderivationDistribution_of_bracket_not_mem` and `Superalgebra.not_isInvolutiveSuperderivationDistribution_of_odd_sq_not_mem`: non-involutivity criteria, including the odd self-bracket criterion `2 • D.comp D ∉ 𝒟 0`.
- Positive and negative witnesses on `R[x] ⊗[R] ExteriorAlgebra R R`, including the odd contact superderivation `D = ∂_ξ + ξ ∂_x` satisfying `[D, D]_s = 2 D² = 2 ∂_x ∉ span(D)` and the `(1|2)`-dimensional involutive super-Heisenberg distribution.

**Public declarations** (extracted from source; the module docstring lists none)

`IsIntegrableDistribution`, `isIntegrableDistribution_def`, `isIntegrableDistribution_iff`, `IsLocallyEmbeddedIntegralDistribution`, `isLocallyEmbeddedIntegralDistribution_def`, `isLocallyEmbeddedIntegralDistribution_iff`, `IsLocallyEmbeddedIntegralDistribution.isIntegrableDistribution`, `exists_integralManifold`, `isLocallyEmbeddedIntegralDistribution`, `isIntegrableDistribution`, `isIntegrableDistribution_iff_isInvolutiveDistribution`, `isLocallyEmbeddedIntegralDistribution_iff_isInvolutiveDistribution`, `isInvolutiveDistribution_iff_sections_closed`, `isIntegrableDistribution_iff_sections_closed`, `isIntegrableDistribution_of_forall_exists_integralManifold`, `isIntegrableDistribution_top`, `isIntegrableDistribution_const`, `not_isIntegrableDistribution_standardContactDistribution`, `not_isLocallyEmbeddedIntegralDistribution_standardContactDistribution`, `smooth_rank_two_not_isIntegrableDistribution_witness`, `IsInvolutiveSuperderivationDistribution`, `isInvolutiveSuperderivationDistribution_def`, `isInvolutiveSuperderivationDistribution_iff`, `IsInvolutiveSuperderivationDistribution.isSuperderivation`, `IsInvolutiveSuperderivationDistribution.supercommutator_mem`, `IsInvolutiveSuperderivationDistribution.inf`, `isInvolutiveSuperderivationDistribution_superderivationSubmodule`, `isInvolutiveSuperderivationDistribution_bot`, `not_isInvolutiveSuperderivationDistribution_of_bracket_not_mem`, `not_isInvolutiveSuperderivationDistribution_of_odd_sq_not_mem`, `PolyExtAlgebra`, `polyExtGrading`, `polyExtGrading_def`, `tmul_mem_polyExtGrading`, `polyExtEvenGen`, `polyExtEvenGen_def`, `polyExtOddGen`, `polyExtOddGen_def`, `polyExtEvenGen_mem_zero`, `polyExtOddGen_mem_one` …

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Warner 1983](https://doi.org/10.1007/978-1-4757-1799-0), *Foundations of Differentiable Manifolds and Lie Groups*; [Candel & Conlon 1999](https://doi.org/10.1090/gsm/023), *Foliations I*; [Sussmann 1973](https://doi.org/10.1090/s0002-9947-1973-0321133-2), *Orbits of Families of Vector Fields and Integrability of Distributions*


### Godbillon–Vey Invariant, Foliated Tension Form, and Sullivan Foliated Currents

`PaperLib.Geometry.Foliation.GodbillonVey` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Foliation/GodbillonVey.lean) · 32 public theorems · 7 definitions · 1,293 lines

Differential-form and de Rham cohomology infrastructure for codimension-one foliations and Sullivan foliated `p`-currents on Riemannian manifolds:

1. **Codimension-one foliation from a unit `1`-form**: for a smooth `1`-form `θ : SmoothForm I M ℝ 1` metric-dual to a unit normal field `η` (`∀ x, ‖η x‖ = 1` and `∀ x v, θ.1 x ![v] = ⟪η x, v⟫`), the kernel distribution `kerOneFormDist θ x = RoughForm.ker θ.1 x` has orthogonal complement `ℝ ∙ η x` and satisfies `foliatedTension I (kerOneFormDist θ) x = leviCivitaConnection I M η x (η x)`.
2. **Godbillon–Vey cohomology class**: for any smooth `1`-forms `θ, α` with `θ` admitting a unit transverse field `η` (`∀ x, θ.1 x ![η x] = 1`) and `mextDerivₗ I 1 θ = SmoothForm.wedge α θ`, we prove `SmoothForm.wedge α (mextDerivₗ I 1 α)` is closed (`godbillonVeyForm_mem_closedForms`), define `godbillonVeyClass I M α hclosed` in `deRhamCohomology I M 3`, and prove gauge invariance (`godbillonVeyClass_eq_of_mextDerivₗ_eq_wedge`) under replacing `α` by any other `α'` satisfying `mextDerivₗ I 1 θ = SmoothForm.wedge α' θ`.
3. **Tension-form representation (`gv(θ) = [κ♭ ∧ dκ♭]`)**: defining the smooth metric-dual `1`-form `vectorFieldFlatForm` and `tensionFlatForm` (`κ♭`), we verify `mextDerivₗ I 1 θ = (-κ♭) ∧ θ` under `TauCeti`'s exterior-derivative and wedge sign conventions and deduce `godbillonVeyClass I M α hα = deRhamCohomology.mk I 3 ⟨κ♭ ∧ dκ♭, ...⟩`.
4. **Sullivan foliated `p`-currents and frame-expansion theorem**: for a measure `μ` and a leafwise `p`-frame `υ`, we define `foliatedCurrent μ υ α := ∫ x, α.1 x (υ x) ∂μ`, the foliated-cycle predicate `IsFoliatedCycle I D μ υ`, transverse vanishing under `mlieDerivForm`, the leafwise divergence formula `(L_X (f • χ_E))(υ) = X f + f * div_D X`, the top-leafwise scaling identity `(L_{g • Y} α)(υ) = (L_Y (g • α))(υ)`, and the frame-expansion theorem reducing `IsFoliatedCycle` to testing along the extrinsic frame fields `foliatedFrameVec I D f i`.
5. **`[Nontrivial]` witnesses**: flat codimension-one foliation on `ℝ³` (`gv = 0`), nontrivial Dirac foliated current / non-cycle witness on `ℝ`, and positive rank-1 foliated cycle witness on `AddCircle p` (`p > 0`) under Haar measure via Cartan's magic formula.

**Main declarations**

- `TauCeti.Manifold.kerOneFormDist`, `TauCeti.Manifold.foliatedTension_kerOneFormDist_eq_leviCivita`.
- `TauCeti.Manifold.godbillonVeyForm_mem_closedForms`, `TauCeti.Manifold.godbillonVeyClass`, `TauCeti.Manifold.godbillonVeyClass_eq_of_mextDerivₗ_eq_wedge`.
- `TauCeti.Manifold.vectorFieldFlatForm`, `TauCeti.Manifold.tensionFlatForm`, `TauCeti.Manifold.mextDerivₗ_eq_neg_tensionFlatForm_wedge`, `TauCeti.Manifold.godbillonVeyClass_eq_tensionFlatForm`.
- `TauCeti.Manifold.foliatedCurrent`, `TauCeti.Manifold.smoothLieDerivForm`, `TauCeti.Manifold.IsFoliatedCycle`, `TauCeti.Manifold.mlieDerivForm_apply_eq_zero_of_vanishes_on_distribution`, `TauCeti.Manifold.mlieDerivForm_funSMul_apply_orthonormal`, `TauCeti.Manifold.mlieDerivForm_smul_left_eq_mlieDerivForm_funSMul`, `TauCeti.Manifold.isFoliatedCycle_of_forall_foliatedFrameVec`, `TauCeti.Manifold.isFoliatedCycle_haarAddCircle`.

**Sources**: [Candel & Conlon 1999](https://doi.org/10.1090/gsm/023), *Foliations I*; [Tondeur 1997](https://doi.org/10.1007/978-3-0348-8914-8), *Geometry of Foliations*; [Sullivan 1976](https://doi.org/10.1007/bf01390011), *Cycles for the dynamical study of foliated manifolds and complex manifolds*; [Hurder & Katok 1990](https://doi.org/10.1007/bf02699130), *Differentiability, rigidity and Godbillon-Vey classes for Anosov flows*


### Intrinsic Leaf Manifold Structure and Geodesic Completeness for Smooth Euclidean Foliations

`PaperLib.Geometry.Foliation.LeafCompleteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Foliation/LeafCompleteness.lean) · 19 public theorems · 24 definitions · 1,456 lines

Construction (under standard Lean axioms) of the canonical intrinsic leaf manifold `FoliationLeaf F x₀` of any smooth `n`-dimensional foliation `F` of `ℝ^m` (`n, m : ℕ`) through any basepoint `x₀ ∈ ℝ^m`, together with its induced smooth Riemannian metric, weak embeddedness, and metric/geodesic completeness:

1. **Flat-box plaque atlas and Lindelöf second-countability**: around each point of `ℝ^m`, Frobenius flat coordinates decompose into orthogonal tangential and transverse balls; extracting a countable subcover of `ℝ^m` and tracking locally constant transverse coordinates on Lindelöf plaque intersections shows that every connected component of the glued plaque manifold is `σ`-compact and second-countable.
2. **Intrinsic leaf manifold and weak embeddedness**: `FoliationLeaf F x₀` is a connected, Hausdorff, second-countable, `σ`-compact, boundaryless smooth `n`-manifold whose canonical injective immersion `foliationLeafInclusion F x₀ : FoliationLeaf F x₀ → ℝ^m` has range `F.leaf x₀` and tangent image `F.distribution`, and factors every continuous map from a locally connected space (and every `C^∞` map from a manifold) into `F.leaf x₀`.
3. **Induced Riemannian metric and geodesic completeness**: endowed with the Riemannian metric and distance pulled back from `ℝ^m`, `FoliationLeaf F x₀` is a complete Riemannian `n`-manifold and `foliationLeafInclusion F x₀` is a smooth isometric immersion.
4. **Affine-subspace foliation base case**: for `TauCeti.Foliation.ofSubmodule S (by simp)`, the canonical leaf inclusion is a global smooth `IsIsometricEmbedding`.

**Main declarations**

- `TauCeti.Manifold.FoliationLeaf`, `TauCeti.Manifold.foliationLeafInclusion`, `TauCeti.Manifold.foliationLeafBasepoint`, `TauCeti.Manifold.foliationLeafInducedMetric`.
- `TauCeti.Manifold.exists_foliationLeaf_chartedSpace`, `TauCeti.Manifold.foliationLeafInclusion_basepoint`, `TauCeti.Manifold.foliationLeafInclusion_injective`, `TauCeti.Manifold.range_foliationLeafInclusion`, `TauCeti.Manifold.isIntegralManifold_foliationLeafInclusion`, `TauCeti.Manifold.range_mfderiv_foliationLeafInclusion`, `TauCeti.Manifold.mfderiv_foliationLeafInclusion_mem_distribution`, `TauCeti.Manifold.isIsometricImmersion_foliationLeafInclusion`.
- `TauCeti.Manifold.foliationLeaf_continuous_lift`, `TauCeti.Manifold.foliationLeaf_contMDiff_lift`, `TauCeti.Manifold.instCompleteSpaceFoliationLeaf`, `TauCeti.Manifold.exists_complete_leaf_isIsometricImmersion`.
- `TauCeti.Manifold.isIsometricEmbedding_foliationLeafInclusion_ofSubmodule`.

**Sources**: [Candel & Conlon 1999](https://doi.org/10.1090/gsm/023), *Foliations I*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Molino 1988](https://doi.org/10.1007/978-1-4684-8670-4), *Riemannian Foliations*; [Tondeur 1997](https://doi.org/10.1007/978-3-0348-8914-8), *Geometry of Foliations*; [Reinhart 1959](https://doi.org/10.2307/1970097), *Foliated Manifolds with Bundle-Like Metrics*


### Leaf Stability, Flat-Leaf Rigidity, and the Stable Bernstein Property for Euclidean Foliations

`PaperLib.Geometry.Foliation.LeafRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Foliation/LeafRigidity.lean) · 52 public theorems · 15 definitions · 1,489 lines

Flags: 1 formalization caveat

Theory (under standard Lean axioms) of leaf stability, flat-leaf rigidity, the canonical Stable Bernstein property, and vertical-translate graphical foliations for codimension-one foliations of `ℝ^{n+1}`:

1. **Intrinsic Oshikiri leaf stability**: `pullbackNormalCurvatureVec`, Gauss divergence identity, `oshikiri_integral_stability_identity`, and `isStableMinimalLeaf_of_minimal`.
2. **Flat-leaf and parallel-hyperplane rigidity**: `isParallelHyperplaneFoliation_iff_forall_shapeOpNormSq_eq_zero` and `n = 1` rigidity.
3. **Canonical Stable Bernstein properties (`PaperLib/CONJECTURES.md` pattern)**: `StableBernsteinProperty`, `StableBernsteinFoliationProperty`, conditional bridges, and `n = 1`.
4. **Vertical-translate graphical foliations**: `graphTranslateFoliation`, unconditional `n ≤ 7` rigidity, and unconditional `n ≥ 8` counterexamples.

**Main declarations**

- `TauCeti.Manifold.pullbackNormalCurvatureVec`, `TauCeti.Manifold.IsStableMinimalLeaf`, `TauCeti.Manifold.oshikiri_integral_stability_identity`, `TauCeti.Manifold.isStableMinimalLeaf_of_minimal`.
- `TauCeti.Manifold.IsParallelHyperplaneFoliation`, `TauCeti.Manifold.isParallelHyperplaneFoliation_iff_forall_shapeOpNormSq_eq_zero`.
- `TauCeti.Manifold.hypersurfaceMeanCurvature`, `TauCeti.Manifold.hypersurfaceSecondFFNormSq`, `TauCeti.Manifold.IsStableMinimalHypersurface`, `TauCeti.Manifold.StableBernsteinProperty`, `TauCeti.Manifold.StableBernsteinFoliationProperty`, `TauCeti.Manifold.isParallelHyperplaneFoliation_of_stableBernsteinProperty`, `TauCeti.Manifold.stableBernsteinProperty_one`, `TauCeti.Manifold.stableBernsteinFoliationProperty_one`.
- `TauCeti.Manifold.graphBaseProj`, `TauCeti.Manifold.graphTranslateNormal`, `TauCeti.Manifold.graphTranslateFoliation`, `TauCeti.Manifold.exists_nonParallel_minimal_foliation_of_eight_le`, `TauCeti.Manifold.not_stableBernsteinFoliationProperty_of_eight_le`.

**Sources**: [Colding & Minicozzi 2011](https://doi.org/10.1090/gsm/121), *A Course in Minimal Surfaces*; [Tondeur 1997](https://doi.org/10.1007/978-3-0348-8914-8), *Geometry of Foliations*; [Oshikiri 1981](https://doi.org/10.2748/tmj/1178229500), *A remark on minimal foliations*; [Simons 1968](https://doi.org/10.2307/1970556), *Minimal Varieties in Riemannian Manifolds*; [Bombieri, De Giorgi & Giusti 1969](https://doi.org/10.1007/bf01404309), *Minimal cones and the Bernstein problem*


### Leafwise Riemannian Operators, Foliated Tension, and Extrinsic Parseval Frames

`PaperLib.Geometry.Foliation.Operators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Foliation/Operators.lean) · 60 public theorems · 10 definitions · 1,488 lines

Intrinsic leafwise Riemannian differential calculus for a smooth distribution `D` (and involutive foliation `F : TauCeti.Foliation I n M k`) on a Riemannian manifold, together with the extrinsic immersion frame apparatus for `f : M → EuclideanSpace ℝ (Fin N)`:

1. Regularity of the orthogonal projection `y ↦ (D y).starProjection` for any `C^n` distribution `TauCeti.IsContMDiffDistribution I n k D` (`TauCeti.Manifold.contMDiff_starProjection`).
2. Leafwise gradient `foliatedGrad`, projected connection `foliatedConn`, leafwise divergence `foliatedDiv` (with basis independence and Leibniz rule), leafwise Hessian `foliatedHessian` (symmetric for involutive distributions), leafwise Laplacian `foliatedLaplacian`, and the extension-free foliated tension / normal mean curvature vector `foliatedTension` satisfying `⟪foliatedTension I D x, X x⟫ = foliatedDiv I D X x - divergence I X x` for fields tangent to `D`.
3. Extrinsic isometric-immersion frame `ambientTangentVec` (`X̃_i`) and `foliatedFrameVec` (`X_i = P (X̃_i)`), Parseval rank-one completeness, ambient leaf projector identities, and extrinsic sum-of-squares leafwise calculus (`foliatedGrad_eq_sum`, `foliatedDiv_eq_sum`, `sum_foliatedConn_foliatedFrameVec_eq_zero`, and `foliatedLaplacian_eq_sum_sq`).
4. `[Nontrivial]` witnesses on flat `EuclideanSpace ℝ (Fin 3)` and on the hyperbolic upper half-plane `UpperHalfSpace ℝ` where `foliatedTension ≠ 0` and the exact tension sign is verified.

**Main declarations**

- `TauCeti.Manifold.contMDiff_starProjection`, `TauCeti.Manifold.contMDiff_starProjection_orthogonal`, `TauCeti.Manifold.mdifferentiableAt_starProjection`.
- `TauCeti.Manifold.foliatedGrad`, `TauCeti.Manifold.foliatedConn`, `TauCeti.Manifold.foliatedDiv`, `TauCeti.Manifold.foliatedHessian`, `TauCeti.Manifold.foliatedLaplacian`, `TauCeti.Manifold.foliatedTension`.
- `TauCeti.Manifold.inner_foliatedTension_eq_foliatedDiv_sub_divergence`.
- `TauCeti.Manifold.ambientTangentVec`, `TauCeti.Manifold.foliatedFrameVec`, `TauCeti.Manifold.ambientLeafProj`, `TauCeti.Manifold.mvfderiv_clm_apply_fun`, `TauCeti.Manifold.inner_mvfderiv_ambientLeafProj_selfAdjoint`.
- `TauCeti.Manifold.sum_foliatedConn_foliatedFrameVec_eq_zero`, `TauCeti.Manifold.foliatedLaplacian_eq_sum_sq`.

**Sources**: [Tondeur 1997](https://doi.org/10.1007/978-3-0348-8914-8), *Geometry of Foliations*; [Candel & Conlon 1999](https://doi.org/10.1090/gsm/023), *Foliations I*; [Molino 1988](https://doi.org/10.1007/978-1-4684-8670-4), *Riemannian Foliations*; [Reinhart 1959](https://doi.org/10.2307/1970097), *Foliated Manifolds with Bundle-Like Metrics*


### Leafwise Second Fundamental Form, Mean Curvature, and Baxendale Divergence Identity

`PaperLib.Geometry.Foliation.SecondFundamental` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Foliation/SecondFundamental.lean) · 39 public theorems · 3 definitions · 1,039 lines

Extrinsic leafwise curvature geometry for a smooth distribution `D` (or foliation `F`) on a Riemannian manifold `M` equipped with an isometric immersion `f : M → EuclideanSpace ℝ (Fin N)`:

1. Ambient normal projector `ambientNormalProj I D f x = id - ambientLeafProj I D f x` (`Q̃`) and its idempotence, symmetry, orthogonality to `ambientLeafProj`, and `C^n` regularity.
2. Leafwise extrinsic second fundamental form `foliatedSecondFundamental I D f x u v` (`α(u, v)`), defined extension-freely via `ambientNormalProj` and `mvfderiv I (ambientLeafProj I D f)` so that it satisfies the Weingarten identity `⟪α(u, v), N x⟫ = ⟪P̃ (dN(P u)), df (P v)⟫` for every differentiable normal section `N`, is uniquely determined by this identity, and is symmetric in `(u, v)` for any involutive foliation `F : TauCeti.Foliation I n M k`.
3. Leafwise mean curvature vector `foliatedMeanCurvature I D f x` (`H = Tr_D(α)`), basis independence, Parseval frame trace formula, and the mean-curvature/divergence identities (`inner_foliatedMeanCurvature_eq_neg_foliatedDiv`, `foliatedDiv_foliatedFrameVec_eq_neg_inner_foliatedMeanCurvature`).
4. Extrinsic frame divergence and squared-norm formulas:
- `sum_foliatedDiv_smul_foliatedFrameVec_eq_zero`: `∑ i, div_D(X_i) • X_i = 0`,
- `norm_sq_foliatedMeanCurvature_eq_sum_foliatedDiv_sq`: `‖H‖² = ∑ i, (div_D X_i)²`,
- `norm_sq_foliatedMeanCurvature_eq_neg_sum_mvfderiv_foliatedDiv`: `‖H‖² = -∑ i, X_i (div_D X_i)`.
5. **Baxendale pointwise geometric divergence identity** (`baxendale_divergence_identity_eq_foliatedMeanCurvature_and_tension`): expressing `div V + (1/2) ∑ i, X_i (div X_i)` in terms of `‖H‖²`, `div_D (2 • V - κ)`, and `⟪κ, V⟫`.
6. `[Nontrivial]` witnesses: flat `ℝ³` horizontal foliation (`H = 0`) and the round unit circle `S¹ ⊂ ℝ²` (`H(x) = x`, `‖H(x)‖ = 1 ≠ 0`).

**Main declarations**

- `TauCeti.Manifold.ambientNormalProj`, `TauCeti.Manifold.contMDiff_ambientNormalProj`.
- `TauCeti.Manifold.foliatedSecondFundamental`, `TauCeti.Manifold.inner_foliatedSecondFundamental_eq_weingarten`, `TauCeti.Manifold.foliatedSecondFundamental_unique_of_weingarten`, `TauCeti.Manifold.foliatedSecondFundamental_symm`.
- `TauCeti.Manifold.foliatedMeanCurvature`, `TauCeti.Manifold.inner_foliatedMeanCurvature_eq_neg_foliatedDiv`, `TauCeti.Manifold.foliatedDiv_foliatedFrameVec_eq_neg_inner_foliatedMeanCurvature`.
- `TauCeti.Manifold.sum_foliatedDiv_smul_foliatedFrameVec_eq_zero`, `TauCeti.Manifold.norm_sq_foliatedMeanCurvature_eq_sum_foliatedDiv_sq`, `TauCeti.Manifold.norm_sq_foliatedMeanCurvature_eq_neg_sum_mvfderiv_foliatedDiv`.
- `TauCeti.Manifold.baxendale_divergence_identity_eq_foliatedMeanCurvature_and_tension`.

**Sources**: [Tondeur 1997](https://doi.org/10.1007/978-3-0348-8914-8), *Geometry of Foliations*; [Candel & Conlon 1999](https://doi.org/10.1090/gsm/023), *Foliations I*; [Molino 1988](https://doi.org/10.1007/978-1-4684-8670-4), *Riemannian Foliations*; [Simons 1968](https://doi.org/10.2307/1970556), *Minimal Varieties in Riemannian Manifolds*; [Oshikiri 1981](https://doi.org/10.2748/tmj/1178229500), *A remark on minimal foliations*; [Reinhart 1959](https://doi.org/10.2307/1970097), *Foliated Manifolds with Bundle-Like Metrics*


### Regular and Singular Riemannian Foliations and Concentric Sphere Orbit Witnesses

`PaperLib.Geometry.Foliation.SingularRiemannian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Foliation/SingularRiemannian.lean) · 23 public theorems · 15 definitions · 1,357 lines

Foundational theory of regular and singular Riemannian foliations, verified under standard Lean axioms:

1. **Regular Riemannian foliations (`IsRiemannianFoliation`)**: transnormality of orthogonal geodesics for `TauCeti.Foliation`, and the vertical foliation `submersionFoliation` of a smooth Riemannian submersion.
2. **Singular Riemannian foliations (`SingularRiemannianFoliation`)**: varying-dimension leaf tangent spaces `tangentSpace x` locally generated by smooth tangent vector fields, closed under Lie brackets (`TauCeti.IsInvolutiveDistribution`), Stefan–Sussmann local-flow invariance (`local_flow_invariance`), leaf-wise connected immersed integral manifolds (`exists_leaf_integralManifold`), and geodesic transnormality, together with canonical tangent-curve leaf equivalence `SameLeaf`, leaves `leaf x`, leaf-dimension constancy `finrank_tangentSpace_eq_of_sameLeaf`, and the embedding `SingularRiemannianFoliation.ofRiemannianFoliation`.
3. **Concentric sphere orbit witnesses**: the general concentric-sphere singular Riemannian foliation `sphereOrbitsSingularFoliation` on any finite-dimensional real inner product space `F` with `2 ≤ Module.finrank ℝ F`, together with its specializations `so2OrbitsSingularFoliation` on `ℝ²` (generated by `so2RotationField`) and `so3OrbitsSingularFoliation` on `ℝ³` (generated by `so3CrossField w`), exhibiting jumping leaf dimensions (`0 → dim F - 1`).

**Main declarations**

- `PaperLib.RiemannianGeometry.IsRiemannianFoliation`, `PaperLib.RiemannianGeometry.submersionFoliation`, `PaperLib.RiemannianGeometry.submersionFoliation_distribution`, `PaperLib.RiemannianGeometry.isRiemannianFoliation_submersionFoliation`
- `PaperLib.RiemannianGeometry.JoinedByTangentCurveOn`, `PaperLib.RiemannianGeometry.SingularRiemannianFoliation`, `PaperLib.RiemannianGeometry.SingularRiemannianFoliation.JoinedByTangentCurve`, `PaperLib.RiemannianGeometry.SingularRiemannianFoliation.joinedByTangentCurve_iff`, `PaperLib.RiemannianGeometry.SingularRiemannianFoliation.SameLeaf`, `PaperLib.RiemannianGeometry.SingularRiemannianFoliation.sameLeaf_equivalence`, `PaperLib.RiemannianGeometry.SingularRiemannianFoliation.leaf`, `PaperLib.RiemannianGeometry.SingularRiemannianFoliation.mem_leaf_iff`, `PaperLib.RiemannianGeometry.SingularRiemannianFoliation.leaves`, `PaperLib.RiemannianGeometry.SingularRiemannianFoliation.finrank_tangentSpace_eq_of_sameLeaf`, `PaperLib.RiemannianGeometry.SingularRiemannianFoliation.ofRiemannianFoliation`, `PaperLib.RiemannianGeometry.SingularRiemannianFoliation.ofRiemannianFoliation_tangentSpace`, `PaperLib.RiemannianGeometry.SingularRiemannianFoliation.ofRiemannianFoliation_sameLeaf`, `PaperLib.RiemannianGeometry.SingularRiemannianFoliation.ofRiemannianFoliation_leaf`
- `PaperLib.RiemannianGeometry.sphereOrbitsSingularFoliation`, `PaperLib.RiemannianGeometry.sameLeaf_sphereOrbitsSingularFoliation_iff`, `PaperLib.RiemannianGeometry.leaf_sphereOrbitsSingularFoliation`, `PaperLib.RiemannianGeometry.finrank_sphereOrbitsSingularFoliation_tangentSpace_zero`, `PaperLib.RiemannianGeometry.finrank_sphereOrbitsSingularFoliation_tangentSpace_ne_zero`
- `PaperLib.RiemannianGeometry.so2RotationField`, `PaperLib.RiemannianGeometry.isKillingField_so2RotationField`, `PaperLib.RiemannianGeometry.so2OrbitsSingularFoliation`, `PaperLib.RiemannianGeometry.sameLeaf_so2OrbitsSingularFoliation_iff`, `PaperLib.RiemannianGeometry.leaf_so2OrbitsSingularFoliation`, `PaperLib.RiemannianGeometry.finrank_so2OrbitsSingularFoliation_tangentSpace_zero`, `PaperLib.RiemannianGeometry.finrank_so2OrbitsSingularFoliation_tangentSpace_ne_zero`
- `PaperLib.RiemannianGeometry.so3CrossField`, `PaperLib.RiemannianGeometry.isKillingField_so3CrossField`, `PaperLib.RiemannianGeometry.so3OrbitsSingularFoliation`, `PaperLib.RiemannianGeometry.sameLeaf_so3OrbitsSingularFoliation_iff`, `PaperLib.RiemannianGeometry.leaf_so3OrbitsSingularFoliation`, `PaperLib.RiemannianGeometry.finrank_so3OrbitsSingularFoliation_tangentSpace_zero`, `PaperLib.RiemannianGeometry.finrank_so3OrbitsSingularFoliation_tangentSpace_ne_zero`

**Sources**: [Candel & Conlon 1999](https://doi.org/10.1090/gsm/023), *Foliations I*; [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*; [Molino 1988](https://doi.org/10.1007/978-1-4684-8670-4), *Riemannian Foliations*; [Reinhart 1959](https://doi.org/10.2307/1970097), *Foliated Manifolds with Bundle-Like Metrics*; [Androulidakis & Skandalis 2009](https://doi.org/10.1515/crelle.2009.001), *The holonomy groupoid of a singular foliation*


### Symmetries of Distributions and Solvable Structures

`PaperLib.Geometry.Foliation.SolvableStructure.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Foliation/SolvableStructure/Basic.lean) · 23 public theorems · 9 definitions · 724 lines

Foundational theory of symmetries of tangent distributions and solvable structures on smooth real manifolds, formalized under standard Lean axioms on top of `TauCeti.Geometry.Manifold.Distribution`.

**Main declarations**

- `SolvableStructure.IsDistributionSymmetryOn`, `SolvableStructure.isDistributionSymmetryOn_iff`, `SolvableStructure.IsDistributionSymmetryOn.mono`, `SolvableStructure.IsDistributionSymmetryOn.linearIndependent_snoc`: basic API for distribution symmetries.
- `SolvableStructure.isDistributionSymmetryOn_iff_frame`: frame characterization of distribution symmetries.
- `SolvableStructure.IsDistributionSymmetryOn.isDistributionFrameOn_snoc`, `SolvableStructure.IsDistributionSymmetryOn.isInvolutiveDistributionOn_sup`: augmenting an involutive distribution with a `C¹` local frame by a symmetry produces an involutive distribution with a `C¹` local frame.
- `SolvableStructure.augmentedFrame`, `SolvableStructure.augmentedDistribution`, `SolvableStructure.augmentedDistribution_zero`, `SolvableStructure.augmentedDistribution_succ`: the augmented frame and distribution flag.
- `SolvableStructure.IsSolvableStructureOn`, `SolvableStructure.isSolvableStructureOn_iff`, `SolvableStructure.IsSolvableStructureOn.mono`: solvable structures on an open set `U`.
- `SolvableStructure.IsSolvableStructureOn.isDistributionFrameOn_augmented`, `SolvableStructure.IsSolvableStructureOn.isInvolutiveDistributionOn_augmented`, `SolvableStructure.IsSolvableStructureOn.linearIndependent`, `SolvableStructure.IsSolvableStructureOn.span_eq_top`, `SolvableStructure.IsSolvableStructureOn.isLocalFrameOn_top`: involutivity of intermediate distributions and parallelization of `TM` in the full-rank case.
- `SolvableStructure.isSolvableStructureOn_of_brackets`: Lie-bracket criterion for solvable structures.
- `SolvableStructure.solvableStructure_affinePlane_witness`: non-abelian, non-constant full solvable structure witness on `ℝ²`.
- `SolvableStructure.not_isSolvableStructureOn_contact`, `SolvableStructure.not_isSolvableStructureOn_dependent`: negative counterexamples showing failure of involutivity or linear independence.

**Sources**: [Olver 1993](https://doi.org/10.1007/978-1-4612-4350-2), *Applications of Lie Groups to Differential Equations*; [Bryant, Chern, Gardner et al. 1991](https://doi.org/10.1007/978-1-4613-9714-4), *Exterior Differential Systems*; [Basarab-Horwath 1991](https://doi.org/10.1007/bf01061807), *Integrability by quadratures for systems of involutive vector fields*; [Hartl & Athorne 1994](https://doi.org/10.1088/0305-4470/27/10/022), *Solvable structures and hidden symmetries*


### Triangular Exterior Derivatives and Local Exactness of Associated Pfaffian Forms

`PaperLib.Geometry.Foliation.SolvableStructure.Pfaffian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Foliation/SolvableStructure/Pfaffian.lean) · 16 public theorems · 10 definitions · 1,159 lines

Triangular exterior derivative equations `dω_m = 0` and `dω_i = ∑_{j > i} θ_j ∧ ω_j`, local exactness of `ω_m`, pullback closedness and local exactness when higher Pfaffian forms vanish, constancy of Pfaffian primitives along integral curves tangent to `span {A}`, and explicit benchmark witnesses on `ℝ²` and `ℝ³`.

**Main declarations**

- `SolvableStructure.mextDeriv_solvablePfaffianForm_last`: closedness of the top associated Pfaffian `1`-form `ω_{m-1}` on `U`.
- `SolvableStructure.exists_mextDeriv_solvablePfaffianForm_eq_sum_wedge`: triangular exterior derivative structure `dω_i = ∑_{j > i} θ_j ∧ ω_j` on `U`.
- `SolvableStructure.exists_contMDiffOn_mextDeriv_solvablePfaffianForm_eq_sum_wedge`: `C^r` regularity of the triangular wedge coefficients `θ_j` when `(A, Y, τ)` is `C^(r + 1)`.
- `SolvableStructure.exists_contMDiff_primitive_solvablePfaffianForm_last`, `SolvableStructure.exists_primitive_solvablePfaffianForm_last`: local exactness of the top Pfaffian form.
- `SolvableStructure.isClosed_mpullback_solvablePfaffianForm`, `SolvableStructure.exists_primitive_mpullback_solvablePfaffianForm`: closedness and local exactness of pullbacks `ι^* ω_i` annihilating higher Pfaffian forms `ω_j` (`j > i`).
- `SolvableStructure.const_of_tangent_span_solvablePfaffianForm`, `SolvableStructure.const_of_isMIntegralCurveOn_exact_pfaffian`: constancy of exact Pfaffian primitives along curves tangent to `span {A}` and integral curves of `A`.

**Sources**: [Olver 1993](https://doi.org/10.1007/978-1-4612-4350-2), *Applications of Lie Groups to Differential Equations*; [Bryant, Chern, Gardner et al. 1991](https://doi.org/10.1007/978-1-4613-9714-4), *Exterior Differential Systems*; [Basarab-Horwath 1991](https://doi.org/10.1007/bf01061807), *Integrability by quadratures for systems of involutive vector fields*; [Griffiths 1983](https://doi.org/10.1007/978-1-4615-8166-6), *Exterior Differential Systems and the Calculus of Variations*; [Hartl & Athorne 1994](https://doi.org/10.1088/0305-4470/27/10/022), *Solvable structures and hidden symmetries*


### Solvable Structure Volume Factors, Pfaffian Coframes, and Regularity

`PaperLib.Geometry.Foliation.SolvableStructure.PfaffianCoframe` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Foliation/SolvableStructure/PfaffianCoframe.lean) · 23 public theorems · 4 definitions · 609 lines

Definitions, iterated interior-contraction characterizations, pointwise coframe/kernel properties, and `C^r` / differentiability regularity for volume factors and Pfaffian `1`-forms associated with solvable structures of rank-`1` distributions on smooth real manifolds.

**Main declarations**

- `SolvableStructure.interiorIter`: iterated left interior contraction of a rough form with a tuple of vector fields.
- `SolvableStructure.solvableVolumeFactor`, `SolvableStructure.solvableVolumeFactor_def`: volume factor `λ` associated with `(A, Y, τ)`.
- `SolvableStructure.solvablePfaffianForm`, `SolvableStructure.solvablePfaffianForm_def`, `SolvableStructure.solvablePfaffianForm_apply`: associated Pfaffian `1`-forms `ω_i`.
- `SolvableStructure.solvableVolumeFactor_eq_interiorIter`, `SolvableStructure.solvablePfaffianForm_eq_interiorIter`: iterated `RoughForm.interior` characterizations of `λ` and `ω_i`.
- `SolvableStructure.solvableVolumeFactor_ne_zero`, `SolvableStructure.solvablePfaffianForm_apply_self`, `SolvableStructure.solvablePfaffianForm_apply_symm`, `SolvableStructure.linearIndependent_solvablePfaffianForm`, `SolvableStructure.iInf_ker_solvablePfaffianForm_eq_span`: coframe and kernel properties on `U`.
- `SolvableStructure.mdifferentiableAt_solvableVolumeFactor`, `SolvableStructure.contMDiffAt_solvableVolumeFactor`, `SolvableStructure.mdifferentiableAt_solvablePfaffianForm`, `SolvableStructure.contMDiffAt_solvablePfaffianForm`, `SolvableStructure.contMDiffOn_solvablePfaffianForm`, `SolvableStructure.mdifferentiableOn_solvablePfaffianForm`: pointwise and local differentiability and `C^r` regularity.

**Sources**: [Olver 1993](https://doi.org/10.1007/978-1-4612-4350-2), *Applications of Lie Groups to Differential Equations*; [Bryant, Chern, Gardner et al. 1991](https://doi.org/10.1007/978-1-4613-9714-4), *Exterior Differential Systems*; [Basarab-Horwath 1991](https://doi.org/10.1007/bf01061807), *Integrability by quadratures for systems of involutive vector fields*; [Hartl & Athorne 1994](https://doi.org/10.1088/0305-4470/27/10/022), *Solvable structures and hidden symmetries*


### Diffeological Group Bundles, Restricted Holonomy, and Vertical Lie Actions

`PaperLib.Geometry.Foliation.YangMillsConnection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Foliation/YangMillsConnection.lean) · 29 public theorems · 18 definitions · 812 lines

This module develops foundational structures for diffeological group bundles, fiberwise actions, functorial path parallel transport with restricted holonomy in the fiberwise smooth identity component, vertical Lie algebra actions on formal neighborhoods, field redefinitions of formal Ehresmann connections, and the inner group bundle of a diffeological principal bundle.

**Main declarations**

- `PaperLib.FormalFoliation.smoothIdentityComponent`: smooth identity component of a diffeological group.
- `PaperLib.FormalFoliation.DiffeologicalGroupBundle`: diffeological group bundle over a diffeological space, with fiberwise group/diffeological group structures, smooth identity component `idComp`, and trivial product bundle `trivial`.
- `PaperLib.FormalFoliation.FiberAction`: smooth fiberwise action of a diffeological group bundle, faithfulness `FiberAction.IsFaithful`, and canonical left action `FiberAction.trivialLeft`.
- `PaperLib.FormalFoliation.PathParallelTransport`, `PaperLib.FormalFoliation.CompatibleParallelTransport`, `PaperLib.FormalFoliation.HasRestrictedHolonomyInIdComp`, `PaperLib.FormalFoliation.CompatibleRestrictedHolonomyPair`: functorial path parallel transport, action compatibility, and restricted holonomy landing in `G.idComp x`.
- `PaperLib.FormalFoliation.VerticalLieAction`, `PaperLib.FormalFoliation.FormalEhresmannConnection.fieldRedefinition`: `C^∞(L)`-linear vertical Lie algebra actions on a formal neighborhood and affine field redefinitions of formal Ehresmann connections.
- `PaperLib.Diffeology.PrincipalBundle.innerGroupBundle`, `PaperLib.Diffeology.PrincipalBundle.innerGroupFiberAction`: inner diffeological group bundle `c_H(P) = (P × H)/H → L` of a diffeological principal bundle and its fiberwise action on associated bundles.

**Sources**: [Candel & Conlon 1999](https://doi.org/10.1090/gsm/023), *Foliations I*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Iglesias-Zemmour 2013](https://doi.org/10.1090/surv/185), *Diffeology*; [Kamber & Tondeur 1975](https://doi.org/10.1007/bfb0081558), *Foliated Bundles and Characteristic Classes*


