# Hermitian Manifold

Area `PaperLib.Geometry.HermitianManifold` of DeepMind's PaperLib: 13 modules, 543 public theorems, 198 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BalancedRigidity` | 28 | Balanced–SKT Rigidity in Low Complex Dimension and the Iwasawa Balanced Witness |
| `Basic` | 55 | Smooth Hermitian Metrics, Wirtinger Volume, Non-Kähler Metric Classes, and Gauduchon's Theorem |
| `BottChernAeppli` | 33 | Formal Adjoints, Fourth-Order Bott–Chern / Aeppli Laplacians, and Schweitzer Star Duality |
| `BundleDolbeault` | 41 | Bundle-Valued `(p, q)`-Forms and Coupled Dolbeault Cohomology |
| `ChernCurvature` | 37 | Chern Curvature and the First Chern `(1, 1)`-Form |
| `ChernCurvaturePositivity` | 88 | Griffiths and Nakano Curvature Positivity, Rank-1 / Curve Equivalences, and Line-Bundle Witnesses |
| `CohomologyPairing` | 34 | Complex Top-Form Stokes Theory and Cohomological Bott–Chern, Aeppli, and Serre Pairings |
| `ComplexFormsDolbeault` | 69 | Complexified Splittings, Bigraded Differential Identities, and Analytic Integrability |
| `ComplexHodgeStar` | 41 | Complex and Conjugate Hodge Stars and Hermitian `L²` Inner Products on Forms |
| `GauduchonDDbar` | 33 | The Real $dd^c$ Operator on Forms, Stokes Symmetry without Closedness, and Gauduchon Drift |
| `GauduchonExistence` | 9 | Gauduchon's Conformal Metric Theorem |
| `HermitianHolomorphicBundles` | 51 | Hermitian Holomorphic Vector Bundles and the Canonical Chern Connection |
| `SpecialHermitianMetrics` | 24 | Strict Separation Witnesses and the Punctured-`ℂ²` Hopf SKT and LCK Metric |

### Balanced–SKT Rigidity in Low Complex Dimension and the Iwasawa Balanced Witness

`PaperLib.Geometry.HermitianManifold.BalancedRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HermitianManifold/BalancedRigidity.lean) · 28 public theorems · 7 definitions · 1,426 lines

Establishes under standard Lean axioms the Matsuo–Takahashi / Alexandrov–Ivanov rigidity theorem for balanced and strong Kähler with torsion (SKT / pluriclosed) metrics on smooth complex manifolds of complex dimension `n ≤ 3`, together with its sharpness in complex dimension `3` via the left-invariant Heisenberg / Iwasawa Hermitian `2`-form on `ℂ × (ℂ × ℂ)`:

1. **Pointwise algebraic Hodge–Riemann positivity for primitive `(2, 1)`-forms (`dim_ℂ = 3`)**: on a `6`-dimensional real inner product space `(V, J)` carrying an orthogonal complex structure `J` and fundamental `2`-form `ω(u, v) = ⟪J u, v⟫_ℝ`, expanding any `ω`-primitive `(2, 1)`-form `α : V [⋀^Fin 3]→L[ℝ] ℂ` on an adapted `g`-orthonormal basis `(e₀, J e₀, e₁, J e₁, e₂, J e₂)` expresses `(-i) (α ∧ ᾱ)(e₀, J e₀, e₁, J e₁, e₂, J e₂)` as a strictly positive-definite sum of squared norms capturing all `20` basis evaluations of `α` (`primitiveTwoOneWedgeConj_adaptedBasis`), whence `ω_ℂ ∧ α = 0` and `α ∧ ᾱ = 0` imply `α = 0` (`eq_zero_of_isOfType_two_one_of_wedge_eq_zero`, `eq_zero_of_isOfType_two_one_at_point`).
2. **Matsuo–Takahashi / Alexandrov–Ivanov balanced + SKT → Kähler rigidity (`n ≤ 3`)**: on any smooth complex manifold `M` modelled without boundary on `E` with `finrank ℂ E = 3`, if `σ` is balanced (`d(σ²) = 0`) and SKT (`∂∂̄ σ_ℂ = 0`), then `(3, 2)`-type projection of `σ ∧ dσ = 0` yields `σ_ℂ ∧ ∂σ_ℂ = 0`, while the bigraded Leibniz rule on `∂∂̄(σ_ℂ²) = 0` yields `∂σ_ℂ ∧ ∂̄σ_ℂ = 0`; pointwise primitive `(2, 1)` positivity forces `∂σ_ℂ = 0`, `∂̄σ_ℂ = 0`, `dσ = 0`, and `σ.IsKahler E` (`isKahler_of_isBalanced_of_isSKT_of_finrank_eq_three`). Combining with `n = 0, 1, 2` proves `isKahler_of_isBalanced_of_isSKT` and `isBalanced_and_isSKT_iff_isKahler` for all `n ≤ 3`, plus the `n = 3` astheno-Kähler corollary `isKahler_of_isBalanced_of_isAsthenoKahler_of_finrank_eq_three`.
3. **Heisenberg / Iwasawa balanced non-SKT non-Kähler witness on `ℂ × (ℂ × ℂ)` (`n = 3`)**: from the left-invariant `(1, 0)`-coframe `φ₁ = dz₁`, `φ₂ = dz₂`, `φ₃ = dz₃ - z₁ dz₂` satisfying the Maurer–Cartan structure equations `dφ₁ = dφ₂ = 0` and `dφ₃ = ∂φ₃ = -φ₁ ∧ φ₂`, the smooth `2`-form `iwasawaHermitianForm` representing `(i / 2)(dz₁ ∧ dz̄₁ + dz₂ ∧ dz̄₂ + (dz₃ - z₁ dz₂) ∧ (dz̄₃ - z̄₁ dz̄₂))` is proved Hermitian, balanced (`d(ω_Iw²) = 0`), and Gauduchon, yet neither SKT (`∂∂̄(ω_Iw)_ℂ ≠ 0`), astheno-Kähler, nor Kähler, establishing sharpness of the `IsSKT` hypothesis in Matsuo–Takahashi rigidity.

**Main declarations**

- `HermitianManifold.primitiveTwoOneWedgeConj_adaptedBasis`, `HermitianManifold.eq_zero_of_isOfType_two_one_of_wedge_eq_zero`, `HermitianManifold.eq_zero_of_isOfType_two_one_at_point`.
- `HermitianManifold.wedge_mextDerivₗ_eq_zero_of_wedgePow_two_isClosed`, `HermitianManifold.wedge_del_eq_zero_of_isBalanced_of_finrank_eq_three`, `HermitianManifold.del_wedge_delBar_eq_zero_of_isBalanced_of_isSKT_of_finrank_eq_three`, `HermitianManifold.isKahler_of_isBalanced_of_isSKT_of_finrank_eq_three`, `HermitianManifold.isKahler_of_isBalanced_of_isAsthenoKahler_of_finrank_eq_three`, `HermitianManifold.isKahler_of_isHermitian_of_finrank_eq_zero`, `HermitianManifold.isKahler_of_isBalanced_of_isSKT`, `HermitianManifold.isBalanced_and_isSKT_iff_isKahler`.
- `HermitianManifold.iwasawaCoframe₁`, `HermitianManifold.iwasawaCoframe₂`, `HermitianManifold.iwasawaCoframe₃`, `HermitianManifold.iwasawaHermitianForm`, `HermitianManifold.isHermitian_iwasawaHermitianForm`, `HermitianManifold.isBalanced_iwasawaHermitianForm`, `HermitianManifold.isGauduchon_iwasawaHermitianForm`, `HermitianManifold.not_isSKT_iwasawaHermitianForm`, `HermitianManifold.not_isAsthenoKahler_iwasawaHermitianForm`, `HermitianManifold.not_isKahler_iwasawaHermitianForm`, `HermitianManifold.isBalanced_and_not_isSKT_and_not_isKahler_iwasawaHermitianForm`.

**Literature-linked results**

- *theorem, exact match* — Proves that any Hermitian metric simultaneously balanced and pluriclosed (SKT) is Kähler, whereas the Iwasawa manifold carries non-Kähler balanced metrics. (28 declarations; Alexandrov & Ivanov 2001)
- *theorem, close match* — Establishes rigidity of compact Hermitian manifolds satisfying simultaneous balanced and astheno-Kähler conditions. (8 declarations; Matsuo & Takahashi 2001)

**Sources**: [Moroianu 2007](https://doi.org/10.1017/cbo9780511618666), *Lectures on Kähler Geometry*; [Alexandrov & Ivanov 2001](https://doi.org/10.1016/s0926-2245(01)00044-4), *Vanishing theorems on Hermitian manifolds*; [Matsuo & Takahashi 2001](https://doi.org/10.4064/cm89-2-6), *On compact astheno-Kähler manifolds*


### Smooth Hermitian Metrics, Wirtinger Volume, Non-Kähler Metric Classes, and Gauduchon's Theorem

`PaperLib.Geometry.HermitianManifold.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HermitianManifold/Basic.lean) · 55 public theorems · 15 definitions · 1,080 lines

Develops the manifold-level metric/form dictionary and non-Kähler special Hermitian hierarchy on smooth complex manifolds modelled without boundary on a complex normed space `E`:

1. **Smooth Hermitian metrics and the fundamental `2`-form bijection**: `IsHermitianTangentMetric`, bundled `HermitianMetric`, construction of the smooth `2`-form `ω_g(u, v) = g(J u, v)` (`IsHermitianTangentMetric.fundamentalForm`), mutually inverse equivalence `hermitianFormEquivMetric`, conformal rescaling compatibility, and the canonical Levi-Civita connection `SmoothTwoForm.IsHermitian.leviCivitaConnection` of a Hermitian `2`-form.
2. **Partition-of-unity existence and Wirtinger's volume identity**: every `σ`-compact Hausdorff finite-dimensional smooth complex manifold admits a smooth Hermitian metric and Hermitian fundamental `2`-form (`exists_isHermitianTangentMetric`, `nonempty_hermitianMetric`, `exists_isHermitian_smoothTwoForm`), and `(σ.volumeForm n).1 = riemannianVolumeForm o` holds identically (`SmoothTwoForm.IsHermitian.volumeForm_eq_riemannianVolumeForm`).
3. **Non-Kähler special Hermitian metric classes**: balanced (`SmoothTwoForm.IsBalanced`), strong Kähler with torsion / pluriclosed (`SmoothTwoForm.IsSKT`), astheno-Kähler (`SmoothTwoForm.IsAsthenoKahler`), locally conformally Kähler (`SmoothTwoForm.IsLCKWith`), Vaisman (`SmoothTwoForm.IsVaismanWith`), `∂∂̄` characterization of Gauduchon forms, hierarchy implications `IsKahler → IsBalanced → IsGauduchon → IsHermitian`, low-dimensional coincidences (`n = 1, 2, 3`), conformal covariance of LCK forms, and exact-Lee-form conformal Kähler equivalence.
4. **Gauduchon's conformal metric theorem**: unconditional proof under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) of `gauduchon_conformal_form_exists` and its ergonomic interfaces (`IsHermitian.exists_conformal_gauduchon`, `IsHermitian.conformal_gauduchon_unique_up_to_const`, `HermitianMetric.exists_conformal_gauduchon`), together with the dimension-`1` base case and hypothesis-sharpness counterexample to uniqueness in dimension `1` on the compact connected projective line `ℙ ℂ (Fin 2 → ℂ)`.

**Main declarations**

- `HermitianManifold.IsHermitianTangentMetric`, `HermitianManifold.HermitianMetric`, `HermitianManifold.IsHermitianTangentMetric.fundamentalForm`, `HermitianManifold.hermitianFormEquivMetric`, `TauCeti.SmoothTwoForm.IsHermitian.leviCivitaConnection`.
- `HermitianManifold.exists_isHermitianTangentMetric`, `HermitianManifold.nonempty_hermitianMetric`, `HermitianManifold.exists_isHermitian_smoothTwoForm`, `TauCeti.SmoothTwoForm.IsHermitian.volumeForm_eq_riemannianVolumeForm`.
- `TauCeti.SmoothTwoForm.IsBalanced`, `TauCeti.SmoothTwoForm.IsSKT`, `TauCeti.SmoothTwoForm.IsAsthenoKahler`, `TauCeti.SmoothTwoForm.IsLCKWith`, `TauCeti.SmoothTwoForm.IsVaismanWith`, `TauCeti.SmoothTwoForm.isGauduchon_iff_del_delBar_eq_zero`, `HermitianManifold.del_delBar_mapCoeff_of_isClosed`, `TauCeti.SmoothTwoForm.IsHermitian.isKahler_of_finrank_eq_one`, `TauCeti.SmoothTwoForm.isBalanced_iff_isKahler_of_finrank_eq_two`, `TauCeti.SmoothTwoForm.isSKT_iff_isGauduchon_of_finrank_eq_two`, `TauCeti.SmoothTwoForm.isAsthenoKahler_iff_isSKT_of_finrank_eq_three`, `TauCeti.SmoothTwoForm.IsLCKWith.conformal_exp`, `TauCeti.SmoothTwoForm.IsLCKWith.isKahler_conformal_exp_neg`.
- `HermitianManifold.gauduchon_conformal_form_exists`, `TauCeti.SmoothTwoForm.IsHermitian.exists_conformal_gauduchon`, `TauCeti.SmoothTwoForm.IsHermitian.conformal_gauduchon_unique_up_to_const`, `HermitianManifold.HermitianMetric.exists_conformal_gauduchon`.
- `TauCeti.SmoothTwoForm.IsHermitian.isGauduchon_conformal_exp_of_finrank_eq_one`, `HermitianManifold.exists_nonconstant_gauduchon_conformal_projectiveLine`.

**Literature-linked results**

- *theorem, close match* — Establishes implications and wedge-power identities relating Kähler, balanced, pluriclosed (SKT), astheno-Kähler, and Gauduchon metrics across complex dimensions. (49 declarations; Michelsohn 1982)
- *theorem, close match* — Proves characterizations and conformal transformation properties of locally conformally Kähler and Vaisman metrics and their Lee forms. (55 declarations; Vaisman 1976)

**Sources**: [Wells 1980](https://doi.org/10.1007/978-1-4757-3946-6), *Differential Analysis on Complex Manifolds*; [Dragomir & Ornea 1998](https://doi.org/10.1007/978-1-4612-2026-8), *Locally Conformal Kähler Geometry*; [Michelsohn 1982](https://doi.org/10.1007/bf02392356), *On the existence of special metrics in complex geometry*; [Vaisman 1976](https://doi.org/10.1007/bf02834764), *On locally conformal almost Kähler manifolds*


### Formal Adjoints, Fourth-Order Bott–Chern / Aeppli Laplacians, and Schweitzer Star Duality

`PaperLib.Geometry.HermitianManifold.BottChernAeppli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HermitianManifold/BottChernAeppli.lean) · 33 public theorems · 25 definitions · 1,251 lines

Flags: 4 formalization caveats

For a smooth complex manifold `M` without boundary modelled on a finite-dimensional complex normed space `E` (`Module.finrank ℂ E = n`) equipped with a smooth Hermitian `2`-form `σ` (`hσ : σ.IsHermitian E`), this module develops under standard Lean axioms:

1. **Formal `L²`-adjoints `∂*` and `∂̄*`** (`delAdjointSucc`, `delBarAdjointSucc`, `delAdjointType`, `delBarAdjointType`), nilpotency `(∂*)² = 0` and `(∂̄*)² = 0`, anticommutativity `∂* ∂̄* + ∂̄* ∂* = 0`, and Stokes `L²`-adjointness on compact Hausdorff Hermitian manifolds.
2. **Dolbeault and fourth-order Bott–Chern / Aeppli Laplacians** (`dolbeaultLaplacian`, `delLaplacian`, `bottChernLaplacian`, `aeppliLaplacian`), harmonic subspaces (`dolbeaultHarmonicForms`, `delHarmonicForms`, `bottChernHarmonicForms`, `aeppliHarmonicForms`), and compact harmonic kernel characterizations (`mem_dolbeaultHarmonicForms_iff`, `mem_delHarmonicForms_iff`, `mem_bottChernHarmonicForms_iff`, `mem_aeppliHarmonicForms_iff`).
3. **Schweitzer star duality and cohomological injectivity**: the `ℝ`-linear (`ℂ`-antilinear) equivalence `conjHodgeStarBottChernHarmonicEquiv : ℋ^{p, q}_BC(M, σ) ≃ₗ[ℝ] ℋ^{n - p, n - q}_A(M, σ)`, the `ℂ`-linear equivalence `complexHodgeStarBottChernHarmonicEquiv : ℋ^{p, q}_BC(M, σ) ≃ₗ[ℂ] ℋ^{n - q, n - p}_A(M, σ)`, complex dimension identities, canonical injective maps from harmonic forms into Dolbeault, Bott–Chern, and Aeppli cohomology, and non-degenerate Fubini–Study harmonic witnesses on `OnePoint ℂ`.

**Main declarations**

- `HermitianManifold.delAdjointSucc`, `HermitianManifold.delBarAdjointSucc`, `HermitianManifold.delAdjointType`, `HermitianManifold.delBarAdjointType`, `HermitianManifold.hermitianL2Inner_delType_right`, `HermitianManifold.hermitianL2Inner_delBarType_right`
- `HermitianManifold.dolbeaultLaplacian`, `HermitianManifold.delLaplacian`, `HermitianManifold.bottChernLaplacian`, `HermitianManifold.aeppliLaplacian`, `HermitianManifold.bottChernHarmonicForms`, `HermitianManifold.aeppliHarmonicForms`, `HermitianManifold.mem_bottChernHarmonicForms_iff`, `HermitianManifold.mem_aeppliHarmonicForms_iff`
- `HermitianManifold.conjHodgeStarBottChernHarmonicEquiv`, `HermitianManifold.complexHodgeStarBottChernHarmonicEquiv`, `HermitianManifold.finrank_bottChernHarmonicForms_eq_aeppliHarmonicForms`, `HermitianManifold.dolbeaultHarmonicToCohomology_injective`, `HermitianManifold.bottChernHarmonicToCohomology_injective`, `HermitianManifold.aeppliHarmonicToCohomology_injective`, `HermitianManifold.exists_nonzero_harmonicForms_onePoint`

**Literature-linked results**

- *theorem, close match* — Proves formal L² self-adjointness, nonnegativity, and kernel characterizations of the Dolbeault, Bott-Chern, and Aeppli Laplacians on compact Hermitian manifolds. (33 declarations; Bismut, Gillet & Soulé 1988)
- *theorem, close match* — Establishes Hodge-star conjugation relations and harmonic-space properties for Bott-Chern and Aeppli operators on compact complex manifolds. (8 declarations; Angella & Tomassini 2012)

**Sources**: [Wells 1980](https://doi.org/10.1007/978-1-4757-3946-6), *Differential Analysis on Complex Manifolds*; [Bismut, Gillet & Soulé 1988](https://doi.org/10.1007/bf01238853), *Analytic torsion and holomorphic determinant bundles I. Bott-Chern forms and analytic torsion*; [Angella & Tomassini 2012](https://doi.org/10.1007/s00222-012-0406-3), *On the ∂∂̄-Lemma and Bott-Chern cohomology*


### Bundle-Valued `(p, q)`-Forms and Coupled Dolbeault Cohomology

`PaperLib.Geometry.HermitianManifold.BundleDolbeault` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HermitianManifold/BundleDolbeault.lean) · 41 public theorems · 17 definitions · 1,439 lines

On a smooth complex manifold `M` modelled without boundary on a complex normed space `E`, this module develops differential-geometric foundations for holomorphic vector bundles `V → M` with model complex normed fiber `F` under standard Lean axioms:

1. **Bundle-valued `(p, q)`-forms and local holomorphic trivializations**: `HermitianManifold.BundleTypeForms`, local fiber-coordinate forms `localSmoothForm` and `localTrivForm`, `isOfType_iff_forall_holomorphicTrivialization`, and `ofContMDiffSection`.
2. **Coupled Cauchy–Riemann operator and graded Leibniz calculus**: `HermitianManifold.bundleDelBar` (`∂̄_V : Ω^{p, q}(M, V) →ₗ[ℂ] Ω^{p, q + 1}(M, V)`), `localTrivForm_bundleDelBar`, nilpotency `bundleDelBar_comp_bundleDelBar`, scalar-bundle wedge `bundleWedgeType` with graded Leibniz rule `bundleDelBar_bundleWedgeType`, and section compatibility `bundleDelBar_zero_zero_apply_eq_holomorphicDbar`.
3. **Coupled bundle Dolbeault cohomology, trivial bundles, and global holomorphic sections**: `HermitianManifold.BundleDolbeault.closedForms`, `exactForms`, quotient `ℂ`-vector space `HermitianManifold.bundleDolbeaultCohomology`, trivial-bundle isomorphism `trivialEquiv`, and degree-`(0, 0)` global holomorphic-section isomorphism `zeroZeroEquivHolomorphicSections`.

**Main declarations**

- `HermitianManifold.BundleTypeForms`, `HermitianManifold.BundleTypeForms.localSmoothForm`, `HermitianManifold.BundleTypeForms.localTrivForm`, `HermitianManifold.BundleTypeForms.isOfType_iff_forall_holomorphicTrivialization`, `HermitianManifold.BundleTypeForms.ofContMDiffSection`
- `HermitianManifold.bundleDelBar`, `HermitianManifold.localTrivForm_bundleDelBar`, `HermitianManifold.bundleDelBar_comp_bundleDelBar`, `HermitianManifold.bundleWedgeType`, `HermitianManifold.bundleDelBar_bundleWedgeType`, `HermitianManifold.bundleDelBar_zero_zero_apply_eq_holomorphicDbar`
- `HermitianManifold.BundleDolbeault.closedForms`, `HermitianManifold.BundleDolbeault.exactForms`, `HermitianManifold.bundleDolbeaultCohomology`, `HermitianManifold.bundleDolbeaultCohomology.trivialEquiv`, `HermitianManifold.bundleDolbeaultCohomology.zeroZeroEquivHolomorphicSections`

**Literature-linked results**

- *theorem, close match* — Proves ∂̄_V² = 0, Leibniz rules over scalar smooth (p,q)-forms, holomorphic section characterizations in bidegree (0,0), and functoriality of bundle Dolbeault cohomology. (41 declarations; Griffiths 2015)

**Sources**: [Kobayashi 1987](https://doi.org/10.1515/9781400858682), *Differential Geometry of Complex Vector Bundles*; [Wells 1980](https://doi.org/10.1007/978-1-4757-3946-6), *Differential Analysis on Complex Manifolds*; [Griffiths 2015](https://doi.org/10.1515/9781400871230-011), *Hermitian differential geometry, Chern classes, and positive vector bundles*


### Chern Curvature and the First Chern `(1, 1)`-Form

`PaperLib.Geometry.HermitianManifold.ChernCurvature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HermitianManifold/ChernCurvature.lean) · 37 public theorems · 8 definitions · 1,442 lines

Under standard Lean axioms, this module develops the Chern curvature theory of finite-rank smooth Hermitian holomorphic vector bundles `(V, h, hI)` over smooth Hausdorff finite-dimensional complex manifolds `M` modelled without boundary on `E`:

1. **Chern curvature operator, smooth curvature `2`-form, `(1, 1)`-bidegree, and second Bianchi**: pointwise `ℂ`-linear curvature endomorphism `chernCurvatureOp` and smooth bundle-valued `2`-form `chernCurvatureForm`, skew-Hermitianness `chernCurvatureOp_skewHermitian`, pure `(1, 1)`-bidegree / `J`-invariance `chernCurvatureOp_J_invariant` (from `∂̄_V² = 0` and integrability of `ofComplexManifold E M`), and the differential second Bianchi identities `secondBianchi_chernCurvature_commutator`, `secondBianchi_chernCurvature`, and `exteriorCovariantDerivativeTwo_chernCurvatureForm`.
2. **Real closed first Chern `(1, 1)`-form and Gaussian line-bundle witness**: vanishing real part of `tr_ℂ Θ(V, h)` (`re_trace_chernCurvatureOp`), smooth real `(1, 1)`-form `firstChernForm` representing `(i / 2π) tr_ℂ Θ(V, h)`, `isRealOneOne_firstChernForm`, `d`-closedness `isClosed_firstChernForm` proved from the second Bianchi identity, and the explicit Gaussian Hermitian metric `gaussianTrivialLineBundleMetric` (`e^{-|z|²}`) on `Bundle.Trivial ℂ ℂ` over `ℂ` whose `firstChernForm` equals `π⁻¹ • complexPlaneKahlerForm` and is Kähler (`isKahler_firstChernForm_gaussianTrivialLineBundle`).

**Main declarations**

- `HermitianManifold.chernCurvatureOp`, `HermitianManifold.chernCurvatureForm`, `HermitianManifold.chernCurvatureOp_skewHermitian`, `HermitianManifold.chernCurvatureOp_zero_two_eq_zero`, `HermitianManifold.chernCurvatureOp_J_invariant`
- `HermitianManifold.secondBianchi_chernCurvature_commutator`, `HermitianManifold.secondBianchi_chernCurvature`, `HermitianManifold.exteriorCovariantDerivativeTwo_chernCurvatureForm`
- `HermitianManifold.firstChernForm`, `HermitianManifold.isRealOneOne_firstChernForm`, `HermitianManifold.isClosed_firstChernForm`, `HermitianManifold.gaussianTrivialLineBundleMetric`, `HermitianManifold.firstChernForm_gaussianTrivialLineBundleMetric`, `HermitianManifold.isKahler_firstChernForm_gaussianTrivialLineBundle`

**Literature-linked results**

- *theorem, exact match* — Proves uniqueness of the metric-compatible (0,1)-holomorphic Chern connection, skew-Hermiticity of its curvature, and local frame formulas. (37 declarations; Griffiths 2015)

**Sources**: [Kobayashi 1987](https://doi.org/10.1515/9781400858682), *Differential Geometry of Complex Vector Bundles*; [Griffiths 2015](https://doi.org/10.1515/9781400871230-011), *Hermitian differential geometry, Chern classes, and positive vector bundles*


### Griffiths and Nakano Curvature Positivity, Rank-1 / Curve Equivalences, and Line-Bundle Witnesses

`PaperLib.Geometry.HermitianManifold.ChernCurvaturePositivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HermitianManifold/ChernCurvaturePositivity.lean) · 88 public theorems · 13 definitions · 1,302 lines

Under standard Lean axioms, this module develops the curvature positivity hierarchy of smooth Hermitian holomorphic vector bundles `(V, h, hI)` over finite-dimensional complex manifolds `M`:

1. **Griffiths and Nakano positivity**: the Nakano sesquilinear curvature pairing `nakanoSesquilinearForm`, the Griffiths quadratic form `griffithsQuadraticForm`, the Nakano quadratic form `nakanoQuadraticForm`, pointwise and global positivity/semipositivity predicates `IsGriffithsPositiveAt`, `IsGriffithsSemipositiveAt`, `IsGriffithsPositive`, `IsGriffithsSemipositive`, `IsNonzeroNakanoTensor`, `IsNakanoSemipositiveAt`, `IsNakanoPositiveAt`, `IsNakanoPositive`, and `IsNakanoSemipositive`, the implications `IsNakanoSemipositive → IsGriffithsSemipositive` and `IsNakanoPositive → IsGriffithsPositive`, and exact equivalences `Nakano ↔ Griffiths` both for holomorphic line bundles (`Module.finrank ℂ F ≤ 1`) and over complex curves (`Module.finrank ℂ E ≤ 1`).
2. **Positivity and flatness witnesses on `Bundle.Trivial ℂ ℂ` over `ℂ`**: strict positivity (`IsGriffithsPositive` and `IsNakanoPositive`) of the Gaussian Hermitian line bundle metric `gaussianTrivialLineBundleMetric` (`e^{-|z|²}`) together with a concrete nonzero Nakano tensor witness, and a flat trivial Hermitian line bundle metric `flatTrivialLineBundleMetric` proving strict separation between semipositivity and positivity (`IsNakanoSemipositive` and `IsGriffithsSemipositive` while `¬ IsGriffithsPositiveAt` and `¬ IsNakanoPositiveAt`).

**Main declarations**

- `HermitianManifold.nakanoSesquilinearForm`, `HermitianManifold.griffithsQuadraticForm`, `HermitianManifold.nakanoQuadraticForm`.
- `HermitianManifold.IsGriffithsPositiveAt`, `HermitianManifold.IsGriffithsSemipositiveAt`, `HermitianManifold.IsGriffithsPositive`, `HermitianManifold.IsGriffithsSemipositive`, `HermitianManifold.IsNonzeroNakanoTensor`, `HermitianManifold.IsNakanoSemipositiveAt`, `HermitianManifold.IsNakanoPositiveAt`, `HermitianManifold.IsNakanoPositive`, `HermitianManifold.IsNakanoSemipositive`.
- `HermitianManifold.IsNakanoSemipositiveAt.isGriffithsSemipositiveAt`, `HermitianManifold.IsNakanoSemipositive.isGriffithsSemipositive`, `HermitianManifold.IsNakanoPositiveAt.isGriffithsPositiveAt`, `HermitianManifold.IsNakanoPositive.isGriffithsPositive`.
- `HermitianManifold.isNakanoSemipositive_iff_isGriffithsSemipositive_of_lineBundle`, `HermitianManifold.isNakanoPositive_iff_isGriffithsPositive_of_lineBundle`, `HermitianManifold.isNakanoSemipositive_iff_isGriffithsSemipositive_of_curve`, `HermitianManifold.isNakanoPositive_iff_isGriffithsPositive_of_curve`.
- `HermitianManifold.griffithsQuadraticForm_gaussianTrivialLineBundleMetric`, `HermitianManifold.isGriffithsPositive_gaussianTrivialLineBundleMetric`, `HermitianManifold.isNakanoPositive_gaussianTrivialLineBundleMetric`, `HermitianManifold.flatTrivialLineBundleMetric`, `HermitianManifold.isNakanoSemipositive_flatTrivialLineBundleMetric`, `HermitianManifold.not_isGriffithsPositiveAt_flatTrivialLineBundleMetric`, `HermitianManifold.not_isNakanoPositiveAt_flatTrivialLineBundleMetric`.

**Literature-linked results**

- *theorem, exact match* — Proves that Nakano positivity implies Griffiths positivity, establishes their equivalence in rank one (line bundles) and complex dimension one (curves), and computes Gaussian and flat line-bundle curvature forms. (88 declarations; Griffiths 2015)

**Sources**: [Kobayashi 1987](https://doi.org/10.1515/9781400858682), *Differential Geometry of Complex Vector Bundles*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Griffiths 2015](https://doi.org/10.1515/9781400871230-011), *Hermitian differential geometry, Chern classes, and positive vector bundles*


### Complex Top-Form Stokes Theory and Cohomological Bott–Chern, Aeppli, and Serre Pairings

`PaperLib.Geometry.HermitianManifold.CohomologyPairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HermitianManifold/CohomologyPairing.lean) · 34 public theorems · 17 definitions · 1,037 lines

Let `M` be a smooth complex manifold without boundary modelled on a finite-dimensional complex normed space `E` of complex dimension `n = Module.finrank ℂ E`. Building on `PaperLib.Geometry.Hodge.AeppliCurrent`, this module develops under standard Lean axioms:

1. **Complex-valued top-form integration and boundaryless Stokes' theorem**: `HermitianManifold.integralComplexTopForm`, its real and complex scalar homogeneity, conjugation equivariance, `ℂ`-linearity (`HermitianManifold.integralComplexTopFormₗ`) on compact oriented smooth manifolds, and boundaryless `d`-exact Stokes vanishing (`HermitianManifold.integralComplexTopForm_mextDerivₗ_eq_zero`).
2. **Complex-dimension bidegree vanishing and complex `(∂, ∂̄)` Stokes' theorem**: canonical top orientation `HermitianManifold.complexTopOrientation`, vanishing (`Subsingleton`) of `(p, q)`-forms and of scalar Dolbeault, Bott–Chern, and Aeppli cohomologies whenever `n < p` or `n < q`, and complex Stokes vanishing `∫_M ∂η = 0` and `∫_M ∂̄η = 0` for arbitrary smooth `(2n - 1)`-forms `η` on compact Hausdorff complex `n`-manifolds.
3. **Metric-independent Bott–Chern/Aeppli, Dolbeault–Serre, and real `(p, p)` wedge pairings**: form-level top-bidegree wedge integration `HermitianManifold.typeWedgeIntegral`, coboundary orthogonality, canonical `ℂ`-bilinear cohomological pairings `HermitianManifold.bottChernAeppliPairing` on `H^{p, q}_BC(M; ℂ) × H^{n - p, n - q}_A(M; ℂ)` and `HermitianManifold.dolbeaultSerrePairing` on `H^{p, q}_{∂̄}(M; ℂ) × H^{n - p, n - q}_{∂̄}(M; ℂ)`, compatibility with the comparison maps `toDolbeault` and `toAeppli`, conjugation equivariance on diagonal bidegrees, and the induced real `(p, p)` pairing `HermitianManifold.bottChernAeppliRealPairing` on `H^{p, p}_BC(M; ℝ) × H^{n - p, n - p}_A(M; ℝ)`.
4. **Kähler curve pairing positivity and Riemann sphere evaluation**: strict positivity of top-form integration and of both `(0, 0) × (1, 1)` and `(1, 1) × (0, 0)` Bott–Chern/Aeppli and Dolbeault–Serre pairings on any compact nonempty Hausdorff Kähler curve, instantiated unconditionally on the Riemann sphere `OnePoint ℂ` via the Fubini–Study form.

**Main declarations**

- `HermitianManifold.integralComplexTopForm`, `HermitianManifold.integralComplexTopFormₗ`, `HermitianManifold.integralComplexTopForm_mextDerivₗ_eq_zero`, `HermitianManifold.integralComplexTopForm_del_eq_zero`, `HermitianManifold.integralComplexTopForm_delBar_eq_zero`
- `HermitianManifold.complexTopOrientation`, `HermitianManifold.subsingleton_typeForms_of_finrank_lt`, `HermitianManifold.subsingleton_dolbeaultCohomology_of_finrank_lt`, `HermitianManifold.subsingleton_bottChernCohomology_of_finrank_lt`, `HermitianManifold.subsingleton_aeppliCohomology_of_finrank_lt`
- `HermitianManifold.typeWedgeIntegral`, `HermitianManifold.bottChernAeppliPairing`, `HermitianManifold.dolbeaultSerrePairing`, `HermitianManifold.bottChernAeppliRealPairing`, `HermitianManifold.bottChernAeppliPairing_toAeppli_eq_dolbeaultSerrePairing`, `HermitianManifold.bottChernAeppliPairing_conjEquiv_diag`
- `HermitianManifold.exists_pos_cohomologyPairings_of_isKahler_curve`, `HermitianManifold.exists_pos_cohomologyPairings_onePoint`

**Literature-linked results**

- *theorem, close match* — Proves Stokes vanishing on ∂- and ∂̄-exact top forms, well-definedness of the Bott-Chern-Aeppli and Dolbeault pairings, compatibility with natural maps, and reality on real classes. (34 declarations; Angella & Tomassini 2012)

**Sources**: [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*; [Angella & Tomassini 2012](https://doi.org/10.1007/s00222-012-0406-3), *On the ∂∂̄-Lemma and Bott-Chern cohomology*


### Complexified Splittings, Bigraded Differential Identities, and Analytic Integrability

`PaperLib.Geometry.HermitianManifold.ComplexFormsDolbeault` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HermitianManifold/ComplexFormsDolbeault.lean) · 69 public theorems · 23 definitions · 1,392 lines

On a smooth manifold `(M, J)` carrying a smooth almost-complex structure, this module develops:

1. **`(1, 0) ⊕ (0, 1)` complexified tangent and cotangent splittings**:
- `TauCeti.AlmostComplexStructure.complexifiedSplittingEquiv` decomposes `ℂ ⊗[ℝ] V` into the `±i`-eigenspaces of `J.baseChange`, with conjugation symmetry `eigenspaceConjEquiv` and `ℝ`-linear real-part isomorphisms `holomorphicPartEquiv` and `antiholomorphicPartEquiv`.
- `TauCeti.SmoothAlmostComplexStructure.cotangentSplittingEquiv` decomposes the Banach space `TangentSpace I x →L[ℝ] F` of continuous `ℝ`-linear `F`-valued covectors into the closed `ℂ`-submodules `oneZeroSubmodule` and `zeroOneSubmodule`, characterized by vanishing of the `ℂ`-linear extension on `T_x^{0,1} M` and `T_x^{1,0} M`.
2. **Four-component exterior derivative, `BV_∞` identities, and algebraic integrability**:
- `TauCeti.SmoothAlmostComplexStructure.nijenhuisDel` (`μ`, bidegree `(2, -1)`) and `nijenhuisDelBar` (`μ̄`, bidegree `(-1, 2)`), satisfying `d = μ + ∂ + ∂̄ + μ̄`, conjugation exchange, and all seven quadratic bigraded differential identities from `d² = 0`.
- Six-way algebraic integrability equivalence (`algebraic_integrability_tfae`) on Hausdorff finite-dimensional smooth almost-complex manifolds relating `N_J = 0`, `μ = μ̄ = 0`, `d = ∂ + ∂̄`, `∂̄² = 0` on `0`- and `1`-forms, and `T^{0,1}` Lie-bracket involutivity.
3. **Analytic integrability, low-dimensional base cases, and glued complex manifolds**:
- `TauCeti.SmoothAlmostComplexStructure.IsAnalyticallyIntegrable`, complex-manifold charts, pullback vanishing of `N_J`, glued complex `n`-manifold structure `HermitianManifold.AnalyticallyIntegrableManifold`, unconditional `n = 0` and `n = 1` integrability under standard Lean axioms, and an `ℝ⁴` witness with `N_J ≠ 0` and `¬ IsAnalyticallyIntegrable` under standard Lean axioms.

**Main declarations**

- `TauCeti.AlmostComplexStructure.complexifiedSplittingEquiv`, `TauCeti.AlmostComplexStructure.eigenspaceConjEquiv`, `TauCeti.AlmostComplexStructure.holomorphicPartEquiv`, `TauCeti.AlmostComplexStructure.antiholomorphicPartEquiv`
- `TauCeti.SmoothAlmostComplexStructure.oneZeroSubmodule`, `TauCeti.SmoothAlmostComplexStructure.zeroOneSubmodule`, `TauCeti.SmoothAlmostComplexStructure.cotangentSplittingEquiv`
- `TauCeti.SmoothAlmostComplexStructure` (`nijenhuisDel`, `nijenhuisDelBar`, `mextDerivₗ_eq_nijenhuisDel_add_del_add_delBar_add_nijenhuisDelBar`, `algebraic_integrability_tfae`)
- `TauCeti.SmoothAlmostComplexStructure.IsAnalyticallyIntegrable`, `HermitianManifold.isAnalyticallyIntegrable_ofComplexManifold`, `TauCeti.SmoothAlmostComplexStructure.isAnalyticallyIntegrable_zero`, `TauCeti.SmoothAlmostComplexStructure.isAnalyticallyIntegrable_one`, `HermitianManifold.exists_not_isAnalyticallyIntegrable_real_four`, `HermitianManifold.AnalyticallyIntegrableManifold`

**Literature-linked results**

- *theorem, close match* — Proves the four-term exterior derivative decomposition d = N_∂ + ∂ + ∂̄ + N_∂̄, algebraic integrability equivalences (d = ∂ + ∂̄ iff ∂̄² = 0 iff Nijenhuis components vanish), and analytic integrability of complex manifolds. (69 declarations; Newlander & Nirenberg 1957)

**Sources**: [Wells 1980](https://doi.org/10.1007/978-1-4757-3946-6), *Differential Analysis on Complex Manifolds*; [Newlander & Nirenberg 1957](https://doi.org/10.2307/1970051), *Complex Analytic Coordinates in Almost Complex Manifolds*


### Complex and Conjugate Hodge Stars and Hermitian `L²` Inner Products on Forms

`PaperLib.Geometry.HermitianManifold.ComplexHodgeStar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HermitianManifold/ComplexHodgeStar.lean) · 41 public theorems · 15 definitions · 1,121 lines

Flags: 1 formalization caveat

For a smooth complex manifold `M` without boundary modelled on a finite-dimensional complex normed space `E` (`Module.finrank ℂ E = n`) equipped with a smooth Hermitian `2`-form `σ` (`hσ : σ.IsHermitian E`), this module develops under standard Lean axioms:

1. **Bidegree transport and conjugation compatibility** (`typeFormsCast`), building on `AlgebraicGeometry.Kollar.conjForm`.
2. **Complex and conjugate Hodge stars** (`hermitianVolumeForm`, `complexHodgeStar`, `conjHodgeStar`, `hodgeStarType`, `conjHodgeStarType`), graded involutivity, conjugation equivariance, and bidegree laws `(p, q) ↦ (n - q, n - p)` and `(p, q) ↦ (n - p, n - q)`.
3. **Pointwise and global `L²` Hermitian inner products** (`pointwiseFormInner`, `hermitianL2Inner`), sesquilinearity, conjugate symmetry, the pointwise wedge identities `conj(α) ∧ ⋆_σ β = ⟨α, β⟩_σ vol_σ` and `α ∧ ⋆̄_σ β = ⟨β, α⟩_σ vol_σ`, nonnegativity, and global positive definiteness on compact Hermitian manifolds.

**Main declarations**

- `HermitianManifold.typeFormsCast`, `HermitianManifold.hermitianVolumeForm`
- `HermitianManifold.complexHodgeStar`, `HermitianManifold.conjHodgeStar`, `HermitianManifold.hodgeStarType`, `HermitianManifold.conjHodgeStarType`, `HermitianManifold.complexHodgeStar_complexHodgeStar`, `HermitianManifold.complexHodgeStar_isOfType`
- `HermitianManifold.pointwiseFormInner`, `HermitianManifold.hermitianL2Inner`, `HermitianManifold.wedgeWith_conjForm_complexHodgeStar_apply`, `HermitianManifold.wedgeWith_conjHodgeStar_apply`, `HermitianManifold.re_hermitianL2Inner_self_nonneg`, `HermitianManifold.hermitianL2Inner_self_eq_zero_iff`

**Literature-linked results**

- *theorem, close match* — Proves bidegree mapping properties, signed involution identities ⋆² = (-1)^{k(2n-k)}, wedge-star compatibility, and strict positivity of the pointwise and L² Hermitian inner products. (41 declarations; Michelsohn 1982)

**Sources**: [Wells 1980](https://doi.org/10.1007/978-1-4757-3946-6), *Differential Analysis on Complex Manifolds*; [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*; [Michelsohn 1982](https://doi.org/10.1007/bf02392356), *On the existence of special metrics in complex geometry*


### The Real $dd^c$ Operator on Forms, Stokes Symmetry without Closedness, and Gauduchon Drift

`PaperLib.Geometry.HermitianManifold.GauduchonDDbar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HermitianManifold/GauduchonDDbar.lean) · 33 public theorems · 5 definitions · 1,478 lines

Analytic and differential-geometric infrastructure for the linear Gauduchon operator $f \mapsto \frac{1}{2} d d^c(f \Theta)$ and its formal $L^2$-adjoint on Hermitian manifolds under standard Lean axioms:

1. **Real $dd^c$-wedge and Gauduchon rescaling**: `HermitianManifold.realDDcWedge`, `HermitianManifold.realDDcWedge_ofFunction_one`, `HermitianManifold.funSMulₗ_wedgePow`, `HermitianManifold.isGauduchon_iff_realDDcWedge_eq_zero`, `HermitianManifold.smoothRootReal`, and `HermitianManifold.isGauduchon_funSMulₗ_smoothRootReal_iff`.
2. **Stokes symmetry without $d\Theta = 0$**: `HermitianManifold.funSMul_realDDcWedge_sub_mem_exactForms` and `HermitianManifold.integralTopForm_funSMul_realDDcWedge_eq` for `(m, m)`-forms `Θ` (specialized to `σ^m`).
3. **Gauduchon torsion drift**: `HermitianManifold.gauduchonDrift`, `HermitianManifold.contMDiff_gauduchonDrift`, and `HermitianManifold.topFormRatio_realIDelDelBar_wedge_eq` (`m! * ((1/2) Δ φ + dφ(drift))`).
4. **Top-form pairing non-degeneracy**: `HermitianManifold.eq_zero_of_forall_integralTopForm_funSMul_eq_zero` and `HermitianManifold.realDDcWedge_wedgePow_eq_zero_iff_forall_integral`.

**Public declarations** (extracted from source; the module docstring lists none)

`realDDcWedge`, `realDDcWedge_def`, `realDDcWedge_zero_left`, `realDDcWedge_zero_right`, `realDDcWedge_add_left`, `realDDcWedge_smul_left`, `realDDcWedge_add_right`, `realDDcWedge_smul_right`, `realDDcWedge_ofFunction_one`, `mapCoeff_ofReal_realDDcWedge_eq_half_d_dC`, `mapCoeff_ofReal_realDDcWedge`, `funSMulₗ_wedgePow`, `isHermitian_funSMulₗ_iff_of_pos`, `isGauduchon_iff_realDDcWedge_eq_zero`, `isGauduchon_self_iff_realDDcWedge_eq_zero`, `isGauduchon_funSMulₗ_iff_of_finrank_eq_one`, `smoothRootReal`, `smoothRootReal_def`, `smoothRootReal_apply`, `smoothRootReal_pos`, `smoothRootReal_pow`, `isGauduchon_funSMulₗ_smoothRootReal_iff`, `isOfType_wedgePow_of_invariant`, `isOfType_wedgePow_of_isHermitian`, `funSMul_realDDcWedge_sub_mem_exactForms`, `integralTopForm_funSMul_realDDcWedge_eq`, `integralTopForm_funSMul_realDDcWedge_wedgePow_eq`, `gauduchonDrift`, `gauduchonDrift_def`, `gauduchonDrift_eq_sum_orthonormal`, `contMDiff_gauduchonDrift`, `gauduchonDrift_eq_zero_of_isKahler`, `realIDelDelBar_eval₂_J_hermitian`, `topFormRatio_realIDelDelBar_wedge_eq`, `eq_zero_of_forall_integralTopForm_funSMul_eq_zero`, `realDDcWedge_wedgePow_eq_zero_iff_forall_integral`

**Literature-linked results**

- *theorem, exact match* — Proves conformal rescaling identities for ω^{n-1}, integration-by-parts formulas for dd^c(f ω^{n-1}), and the elliptic drift PDE characterization of Gauduchon metrics. (33 declarations; Gauduchon 1984)

**Sources**: [Moroianu 2007](https://doi.org/10.1017/cbo9780511618666), *Lectures on Kähler Geometry*; [Gauduchon 1984](https://doi.org/10.1007/bf01455968), *La 1-forme de torsion d'une variété hermitienne compacte*


### Gauduchon's Conformal Metric Theorem

`PaperLib.Geometry.HermitianManifold.GauduchonExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HermitianManifold/GauduchonExistence.lean) · 9 public theorems · 12 definitions · 1,440 lines

Unconditional proof of Gauduchon's Conformal Metric Theorem under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), constructing a smooth positive conformal factor `exp(u)` making `exp(u) • σ` Gauduchon (`d d^c ((exp(u) • σ)^{n-1}) = 0`) on any compact Hausdorff complex manifold `(M, σ)` and proving uniqueness of the exponent `u` up to an additive real constant on connected components when `2 ≤ n`.

**Public declarations** (extracted from source; the module docstring lists none)

`gauduchonDirichletDriftForm`, `gauduchonDirichletDriftForm_def`, `gauduchonDirichletDriftForm_ofSmooth`, `mem_ker_flip_gauduchonDirichletDriftForm_iff`, `exists_smooth_gauduchon_density_connected`, `unique_smooth_gauduchon_density_connected`, `gauduchon_conformal_form_exists_of_finrank_eq_zero`, `gauduchon_conformal_form_exists_connected`, `conformal_gauduchon_unique_of_connected`, `exists_conformal_gauduchon_of_compact`

**Literature-linked results**

- *theorem, exact match* — Proves Gauduchon existence and uniqueness up to positive constant scaling of a smooth conformal Gauduchon metric in every Hermitian conformal class on a compact connected complex manifold. (9 declarations; Gauduchon 1984)

**Sources**: [Kobayashi 1987](https://doi.org/10.1515/9781400858682), *Differential Geometry of Complex Vector Bundles*; [Gauduchon 1984](https://doi.org/10.1007/bf01455968), *La 1-forme de torsion d'une variété hermitienne compacte*


### Hermitian Holomorphic Vector Bundles and the Canonical Chern Connection

`PaperLib.Geometry.HermitianManifold.HermitianHolomorphicBundles` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HermitianManifold/HermitianHolomorphicBundles.lean) · 51 public theorems · 9 definitions · 1,461 lines

Under standard Lean axioms, this module develops the sesquilinear Hermitian bundle pairing and the canonical smooth Chern connection of finite-rank smooth Hermitian holomorphic vector bundles over smooth complex manifolds modelled without boundary on a complex normed space `E`:

1. **Sesquilinear bundle pairing, Wirtinger identity, and uniqueness**: explicit sesquilinear Hermitian pairing `hermitianInner`, algebraic/positivity/nondegeneracy laws, smoothness on `C^n` sections, Wirtinger formula `wirtinger_oneZeroPart_of_isBundleChernConnection`, uniqueness `eq_of_isBundleChernConnection` on differentiable sections, and the complex Leibniz rule `leibniz_complex_of_isComplexConnection`.
2. **Existence, smoothness, and local holomorphic Gram-matrix formulas**: Hermitian Gram matrix `holomorphicFrameGramMatrix` (Hermitian symmetry, strict positive definiteness, entrywise smoothness of `H` and `H⁻¹`), explicit construction of `chernConnection`, proof of `isBundleChernConnection_chernConnection`, smooth covariant derivative instance `instContMDiffCovariantDerivativeChernConnection`, and local holomorphic frame Gram-matrix equations `∂ H = H * θ` (`delHolomorphicFrameGramMatrix_eq_mul`) and `θ = H⁻¹ * ∂ H` (`holomorphicFrameConnectionForm_matrix_eq_inv_mul`).

**Main declarations**

- `HermitianManifold.hermitianInner`, `HermitianManifold.wirtinger_oneZeroPart_of_isBundleChernConnection`, `HermitianManifold.eq_of_isBundleChernConnection`, `HermitianManifold.leibniz_complex_of_isComplexConnection`
- `HermitianManifold.holomorphicFrameGramMatrix`, `HermitianManifold.posDef_holomorphicFrameGramMatrix`, `HermitianManifold.delHolomorphicFrameGramMatrix`, `HermitianManifold.chernConnection`
- `HermitianManifold.isBundleChernConnection_chernConnection`, `HermitianManifold.instContMDiffCovariantDerivativeChernConnection`, `HermitianManifold.delHolomorphicFrameGramMatrix_eq_mul`, `HermitianManifold.holomorphicFrameConnectionForm_matrix_eq_inv_mul`

**Literature-linked results**

- *theorem, exact match* — Proves existence and uniqueness of the Chern connection on Hermitian holomorphic vector bundles together with Leibniz and metric-compatibility identities. (51 declarations; Griffiths 2015)

**Sources**: [Kobayashi 1987](https://doi.org/10.1515/9781400858682), *Differential Geometry of Complex Vector Bundles*; [Griffiths 2015](https://doi.org/10.1515/9781400871230-011), *Hermitian differential geometry, Chern classes, and positive vector bundles*


### Strict Separation Witnesses and the Punctured-`ℂ²` Hopf SKT and LCK Metric

`PaperLib.Geometry.HermitianManifold.SpecialHermitianMetrics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HermitianManifold/SpecialHermitianMetrics.lean) · 24 public theorems · 32 definitions · 1,456 lines

Constructs explicit smooth separating witnesses under standard Lean axioms on `ℂ × ℂ` (`n = 2`), `ℂ × (ℂ × ℂ)` (`n = 3`), and `(ℂ × ℂ) \ {0}` (`n = 2`), proving strictness of every inclusion in `IsKahler ⊊ IsBalanced ⊊ IsGauduchon ⊊ IsHermitian` and exhibiting simultaneous strong Kähler with torsion (`IsSKT`) and locally conformally Kähler (`IsLCKWith`) non-Kähler geometry:

1. **`IsGauduchon ⊊ IsHermitian` (`ℂ × ℂ`)**: `(1 + |z₁|²)(dx₁ ∧ dy₁ + dx₂ ∧ dy₂)` is Hermitian everywhere yet fails `d d^c σ = 0`.
2. **`IsBalanced ⊊ IsSKT = IsGauduchon` (`ℂ × ℂ`)**: `4 ω_std + Re(∂(cos(Re z₂) d z̄₁))` is SKT and Gauduchon yet neither balanced nor Kähler.
3. **`IsKahler ⊊ IsBalanced` (`ℂ × (ℂ × ℂ)`)**: `u⁻¹ ω₁ + u ω₂ + u ω₃` (`u = 2 + sin(Re z₂)`) is balanced and Gauduchon (`d(σ²) = 0`) while `dσ ≠ 0`.
4. **Punctured-`ℂ²` Hopf SKT & LCK metric (`(ℂ × ℂ) \ {0}`)**: `hopfTwoForm` (`(|z₁|² + |z₂|²)⁻¹`) is Hermitian, LCK with Lee `1`-form `-du`, SKT, and Gauduchon (`Δ(|z|⁻²) = 0` in `ℝ⁴`), yet neither balanced nor Kähler.

**Main declarations**

- `HermitianManifold.isKahler_complexTwoSpaceStdKahlerForm`, `HermitianManifold.not_isGauduchon_complexTwoSpaceNonKahlerHermitianForm`, `HermitianManifold.complexTwoSpaceAeppliPerturbation`, `HermitianManifold.complexTwoSpaceGauduchonNotKahlerForm`, `HermitianManifold.complexThreeSpaceWeight`, `HermitianManifold.complexThreeSpaceInvWeight`, `HermitianManifold.complexThreeSpaceBalancedNotKahlerForm`, `HermitianManifold.isGauduchon_and_not_isBalanced_complexTwoSpaceGauduchonNotKahlerForm`, `HermitianManifold.isSKT_and_not_isBalanced_complexTwoSpaceGauduchonNotKahlerForm`, `HermitianManifold.isBalanced_and_not_isKahler_complexThreeSpaceBalancedNotKahlerForm`
- `HermitianManifold.hopfPuncturedSurface`, `HermitianManifold.hopfLogNormSq`, `HermitianManifold.hopfTwoForm`, `HermitianManifold.isLCKWith_hopfTwoForm`, `HermitianManifold.isHermitian_hopfTwoForm`, `HermitianManifold.not_isKahler_hopfTwoForm`, `HermitianManifold.not_isBalanced_hopfTwoForm`, `HermitianManifold.isSKT_hopfTwoForm`, `HermitianManifold.isGauduchon_hopfTwoForm`, `HermitianManifold.isSKT_and_isLCKWith_and_not_isKahler_hopfTwoForm`

**Literature-linked results**

- *theorem, exact match* — Proves that the Hopf Hermitian form on punctured C² is simultaneously pluriclosed (SKT) and locally conformally Kähler (LCK) with nonzero Lee form, hence non-Kähler and non-balanced. (24 declarations; Vaisman 1982)

**Sources**: [Dragomir & Ornea 1998](https://doi.org/10.1007/978-1-4612-2026-8), *Locally Conformal Kähler Geometry*; [Vaisman 1982](https://doi.org/10.1007/bf00148231), *Generalized Hopf manifolds*


