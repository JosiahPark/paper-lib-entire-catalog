# Exterior Calculus

Area `PaperLib.Geometry.ExteriorCalculus` of DeepMind's PaperLib: 10 modules, 361 public theorems, 56 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CartanCalculus` | 35 | Normed-Space Cartan Calculus for Differential Forms |
| `HodgeStar` | 106 | Hodge Star, $L^2$-Projectors, and Riesz Wedge Duality |
| `KoszulStability` | 6 | Uniform $L^2$-Stability of the Arnold–Falk–Winther Koszul Isomorphism |
| `KoszulTrimmed` | 51 | Koszul Differential, Arnold–Falk–Winther Decompositions, Trimmed Spaces, and Traces |
| `MorreyClosure` | 13 | Supercritical Morrey Continuous Extension on Chunky Star-Shaped Domains |
| `PolynomialForms` | 53 | Polynomial Scalar Functions and Polynomial Differential Forms |
| `PolynomialInverse` | 17 | Chunky Star-Shaped Domains, Polynomial Inverse Bounds, and $L^2$-Projector Stability |
| `SobolevForms` | 55 | Sobolev Differential Forms, Scaled Seminorms, Morrey Extension, and $L^2$-Projector Approximation |
| `StarShapedApprox` | 1 | Dupont–Scott Polynomial Approximation on Chunky Star-Shaped Domains |
| `StarShapedMorrey` | 24 | Sobolev Seminorms, Polynomial Embeddings, and Exponent Lowering on `Wkp` |

### Normed-Space Cartan Calculus for Differential Forms

`PaperLib.Geometry.ExteriorCalculus.CartanCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ExteriorCalculus/CartanCalculus.lean) · 35 public theorems · 0 definitions · 712 lines

Extends `TauCeti.Analysis.Calculus.DifferentialForm.LieDeriv` with algebraic rules, locality, scalar-function Leibniz laws, smoothness propagation, and the fundamental commutator identities of Cartan calculus on arbitrary normed spaces (with no finite-dimensionality hypothesis):

1. **Algebraic operations & locality**: zero, negation, subtraction, and scalar rules for `TauCeti.lieDerivFormWithin` and `TauCeti.lieDerivForm`, closed-form simplification `L_V ω = d(ι_V ω)`, and `Filter.EventuallyEq` congruence.
2. **Function-scalar Leibniz rules**: `L_V (c • ω) = c • L_V ω + (dc V) • ω` in every degree, and `L_{c • V} ω = c • L_V ω + dc ∧ (ι_V ω)` in positive degrees (and `c • L_V ω` in degree `0`).
3. **Regularity**: `C^p` forms and `C^q` vector fields have `C^r` Lie derivative whenever `r + 1 ≤ p` and `r + 1 ≤ q`.
4. **Cartan calculus identities**:
- Derivation law `[L_V, ι_W] = ι_{[V, W]}` (`ExteriorCalculus.lieDerivFormWithin_curryLeft`, `ExteriorCalculus.lieDerivForm_curryLeft`).
- Commutativity with `d`, `[d, L_V] = 0` (`ExteriorCalculus.extDerivWithin_lieDerivFormWithin`, `ExteriorCalculus.extDeriv_lieDerivForm`).
- Lie-derivative commutator `[L_V, L_W] = L_{[V, W]}` (`ExteriorCalculus.lieDerivFormWithin_lieDerivFormWithin_sub`, `ExteriorCalculus.lieDerivForm_lieDerivForm_sub`).

**Main declarations**

- `ExteriorCalculus.lieDerivFormWithin_smul_left`, `ExteriorCalculus.lieDerivForm_smul_left`, `ExteriorCalculus.lieDerivFormWithin_sub`, `ExteriorCalculus.lieDerivForm_sub`.
- `ExteriorCalculus.lieDerivFormWithin_congr_of_eventuallyEq`, `ExteriorCalculus.lieDerivForm_congr_of_eventuallyEq`.
- `ExteriorCalculus.lieDerivFormWithin_fun_smul`, `ExteriorCalculus.lieDerivForm_fun_smul`, `ExteriorCalculus.lieDerivFormWithin_smul_vectorField`, `ExteriorCalculus.lieDerivForm_smul_vectorField`.
- `ExteriorCalculus.contDiffWithinAt_lieDerivFormWithin`, `ExteriorCalculus.contDiffAt_lieDerivForm`, `ExteriorCalculus.contDiff_lieDerivForm`.
- `ExteriorCalculus.lieDerivFormWithin_curryLeft`, `ExteriorCalculus.lieDerivForm_curryLeft`, `ExteriorCalculus.extDerivWithin_lieDerivFormWithin`, `ExteriorCalculus.extDeriv_lieDerivForm`, `ExteriorCalculus.lieDerivFormWithin_lieDerivFormWithin_sub`, `ExteriorCalculus.lieDerivForm_lieDerivForm_sub`.
- `ExteriorCalculus.cartan_plane_commutator_witness`, `ExteriorCalculus.cartan_plane_extDeriv_witness`: nontrivial witnesses on `ℝ × ℝ`.

**Sources**: [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Warner 1983](https://doi.org/10.1007/978-1-4757-1799-0), *Foundations of Differentiable Manifolds and Lie Groups*; [Arnold, Falk & Winther 2006](https://doi.org/10.1017/s0962492906210018), *Finite element exterior calculus, homological techniques, and applications*


### Hodge Star, $L^2$-Projectors, and Riesz Wedge Duality

`PaperLib.Geometry.ExteriorCalculus.HodgeStar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ExteriorCalculus/HodgeStar.lean) · 106 public theorems · 19 definitions · 1,007 lines

Euclidean exterior calculus pairings on an oriented finite-dimensional real inner product space `V`, built on `Orientation.formHodgeStar` and `TauCeti.alternatingFormInner`.

**Main declarations**

- `ExteriorCalculus.DiffForm`, `invFormHodgeStar`, `topFormCoeff`, `topFormCoeffL`, `topFormCoeffCLM`.
- `ExteriorCalculus.DiffForm.wedge`, `hodgeStar`, `invHodgeStar`, `hodgeStarL`, `invHodgeStarL`.
- `ExteriorCalculus.formIntegral`, `formL2Inner`, `IsL2Admissible`, `formL2Gram`, `formL2Riesz`, `formL2Proj`, `formIntegral_invHodgeStar_formL2Proj_wedge`, `rieszWedgeSolve`, `stdOrientation`.

**Sources**: [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*; [Warner 1983](https://doi.org/10.1007/978-1-4757-1799-0), *Foundations of Differentiable Manifolds and Lie Groups*; [Arnold, Falk & Winther 2006](https://doi.org/10.1017/s0962492906210018), *Finite element exterior calculus, homological techniques, and applications*; [Hiptmair 2002](https://doi.org/10.1017/s0962492902000041), *Finite elements in computational electromagnetism*; [Arnold 2018](https://doi.org/10.1137/1.9781611975543), *Finite Element Exterior Calculus*


### Uniform $L^2$-Stability of the Arnold–Falk–Winther Koszul Isomorphism

`PaperLib.Geometry.ExteriorCalculus.KoszulStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ExteriorCalculus/KoszulStability.lean) · 6 public theorems · 1 definitions · 651 lines

Scale-covariant $L^2$-stability bounds for the Arnold–Falk–Winther Koszul direct-sum isomorphism `polyFormKoszulEquiv` (and its trimmed counterpart `trimmedPolyFormKoszulEquiv`) on $\theta$-chunky star-shaped open domains `U ⊆ V`, together with the resulting $L^2$ dual-pairing estimate for polynomial differential forms tested against `extDeriv μ + ν`.

**Main declarations**

- `ExteriorCalculus.extDeriv_comp_add_smul`: scaling law for `extDeriv` under an affine homothety `y ↦ x₀ + h • y`.
- `ExteriorCalculus.comp_add_smul_mem_koszulSpace`: invariance of `koszulSpace` under centering at `x₀` and rescaling by `h`.
- `ExteriorCalculus.exists_polyFormKoszulEquiv_l2_le_of_chunky`: uniform `h_U`-scaled $L^2$-boundedness of `polyFormKoszulEquiv` on $\theta$-chunky star-shaped domains `U` with basepoint `x₀ ∈ closure U`.
- `ExteriorCalculus.exists_trimmedPolyFormKoszulEquiv_l2_le_of_chunky`: uniform `h_U`-scaled $L^2$-boundedness of `trimmedPolyFormKoszulEquiv`.
- `ExteriorCalculus.exists_polyForm_l2_le_of_koszul_pairing`: $L^2$-norm control of a polynomial `k`-form from wedge pairings against `extDeriv μ + ν`.
- `ExteriorCalculus.exists_nontrivial_koszul_stability_euclideanFin2`: concrete 2D unit-disk non-vacuity witness with simultaneously nonzero `μ`, `extDeriv μ`, `ν`, and `extDeriv μ + ν`.

**Sources**: [Arnold 2018](https://doi.org/10.1137/1.9781611975543), *Finite Element Exterior Calculus*; [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Arnold, Falk & Winther 2006](https://doi.org/10.1017/s0962492906210018), *Finite element exterior calculus, homological techniques, and applications*; [Arnold, Falk & Winther 2010](https://doi.org/10.1090/s0273-0979-10-01278-4), *Finite element exterior calculus: from Hodge theory to numerical stability*


### Koszul Differential, Arnold–Falk–Winther Decompositions, Trimmed Spaces, and Traces

`PaperLib.Geometry.ExteriorCalculus.KoszulTrimmed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ExteriorCalculus/KoszulTrimmed.lean) · 51 public theorems · 12 definitions · 904 lines

Building on `PaperLib.Geometry.ExteriorCalculus.PolynomialForms`, this module develops the basis-free Koszul contraction differential $\kappa_{x_0}$, Cartan's homotopy formula, the Koszul polynomial subspaces $\mathcal{K}_r^\ell(V, x_0)$, the Arnold–Falk–Winther direct sum decompositions and isomorphisms, the trimmed polynomial differential form spaces $\mathcal{P}_r^-\Lambda^\ell(V, x_0)$, affine pullback (trace) preservation (`lem:traces.trimmed`), basepoint independence, and concrete non-vacuity witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `ExteriorCalculus.koszulDiff`, `ExteriorCalculus.koszulDiffL`: Koszul contraction `κ_{x₀}`, nilpotency `koszulDiff_koszulDiff`, and degree-raising on polynomial forms.
- `ExteriorCalculus.koszulDiff_extDeriv_of_mem_homogPolyFormAt_zero`, `ExteriorCalculus.extDeriv_koszulDiff_add_koszulDiff_extDeriv`: Cartan's homotopy formula.
- `ExteriorCalculus.koszulSpace`, `ExteriorCalculus.eq_zero_of_mem_koszulSpace_of_extDeriv_eq_zero`, `ExteriorCalculus.polyForm_zero_sup_koszulSpace_zero`, `ExteriorCalculus.range_extDerivPolyL_sup_koszulSpace`, `ExteriorCalculus.exists_mem_koszulSpace_extDeriv_eq`, `ExteriorCalculus.polyFormKoszulEquiv`: Koszul subspaces and Arnold–Falk–Winther decompositions.
- `ExteriorCalculus.trimmedPolyForm`, `ExteriorCalculus.trimmedPolyForm_succ_eq_sup`, `ExteriorCalculus.trimmedPolyForm_top_degree`, `ExteriorCalculus.trimmedPolyFormKoszulEquiv`, `ExteriorCalculus.extDeriv_mem_trimmedPolyForm`: trimmed polynomial differential form spaces.
- `ExteriorCalculus.affinePullback`, `ExteriorCalculus.extDeriv_affinePullback`, `ExteriorCalculus.affinePullback_mem_polyForm`, `ExteriorCalculus.affinePullback_mem_trimmedPolyForm`, `ExteriorCalculus.trimmedPolyForm_eq_of_basepoint`: affine pullback functoriality, trace preservation (`lem:traces.trimmed`), and basepoint independence.
- `ExteriorCalculus.koszulSpace_euclideanFin2_ne_bot`, `ExteriorCalculus.polyForm_lt_trimmedPolyForm_euclideanFin2`, `ExteriorCalculus.trimmedPolyForm_lt_polyForm_euclideanFin2`: non-vacuity and strict-inclusion witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Sources**: [Arnold 2018](https://doi.org/10.1137/1.9781611975543), *Finite Element Exterior Calculus*; [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*; [Arnold, Falk & Winther 2006](https://doi.org/10.1017/s0962492906210018), *Finite element exterior calculus, homological techniques, and applications*; [Arnold, Falk & Winther 2010](https://doi.org/10.1090/s0273-0979-10-01278-4), *Finite element exterior calculus: from Hodge theory to numerical stability*; [Hiptmair 2002](https://doi.org/10.1017/s0962492902000041), *Finite elements in computational electromagnetism*


### Supercritical Morrey Continuous Extension on Chunky Star-Shaped Domains

`PaperLib.Geometry.ExteriorCalculus.MorreyClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ExteriorCalculus/MorreyClosure.lean) · 13 public theorems · 2 definitions · 1,470 lines

For any $\theta$-chunky star-shaped open domain `U ⊆ V`, exponent `1 ≤ p ≤ ∞`, and orders `s ≤ n_ord` with `(finrank ℝ V : ℝ≥0∞) < s * p`, every `u ∈ W^{n_ord, p}(U)` admits a unique continuous representative on `closure U` via `morreyClosureScalar : Wkp volume U p n_ord →L[ℝ] C(closure (U : Set V), ℝ)`, obeying the uniform `h_U`-scaled `C^0(closure U)` Morrey estimate.

**Main declarations**

- `ExteriorCalculus.wkpDropOrderL`, `value_wkpDropOrderL`, `wkpSeminorm_wkpDropOrderL_of_le`: order-lowering projection `Wkp volume U p n_ord →L[ℝ] Wkp volume U p s`.
- `ExteriorCalculus.morreyClosureScalar`, `morreyClosureScalar_ae`, `morreyClosureScalar_ae_restrict`, `eq_morreyClosureScalar_of_ae_eq`, `eq_morreyClosureScalar_of_ae_restrict`, `morreyClosureScalar_eq_of_continuousOn`, `morreyClosureScalar_ofPolyScalar`: supercritical Morrey extension and compatibility.
- `ExteriorCalculus.exists_abs_morreyClosureScalar_le`, `exists_norm_morreyClosureScalar_le`: uniform `h_U`-scaled `C^0(closure U)` Morrey inequality across all `1 ≤ p ≤ ∞` and `d ≥ 0`.
- `ExteriorCalculus.isChunkyStarShaped_unitBall_euclideanFin2`, `exists_nontrivial_morreyClosureScalar_euclideanFin2`: 2D unit-disk non-vacuity witness.

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Maz’ja 1985](https://doi.org/10.1007/978-3-662-09922-3), *Sobolev Spaces*; [Dupont & Scott 1980](https://doi.org/10.1090/s0025-5718-1980-0559195-7), *Polynomial Approximation of Functions in Sobolev Spaces*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Polynomial Scalar Functions and Polynomial Differential Forms

`PaperLib.Geometry.ExteriorCalculus.PolynomialForms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ExteriorCalculus/PolynomialForms.lean) · 53 public theorems · 5 definitions · 925 lines

Basis-free theory of scalar polynomials $\mathcal{P}_r(V)$ and polynomial differential forms $\mathcal{P}_r \Lambda^\ell(V)$ on a real normed vector space `V`, using `Mathlib`'s canonical differential form carrier `V → V [⋀^Fin ℓ]→L[ℝ] ℝ` and exterior derivative `extDeriv`.

**Main declarations**

- `ExteriorCalculus.homogPolyScalarAt`, `ExteriorCalculus.polyScalar`, `ExteriorCalculus.polyScalar_eq_iSup_homogPolyScalarAt`: homogeneous and total-degree scalar polynomial subspaces, translation invariance, multiplication, and finite-dimensionality.
- `ExteriorCalculus.fderiv_apply_sub_of_mem_homogPolyScalarAt`, `ExteriorCalculus.iteratedFDeriv_eq_zero_of_mem_polyScalar`, `ExteriorCalculus.eq_zero_of_eqOn_zero_of_isOpen_nonempty`, `ExteriorCalculus.eq_zero_of_ae_eq_zero_of_mem_polyScalar`: Euler's homogeneous function theorem, higher-derivative vanishing, and open-set / almost-everywhere identity theorems.
- `ExteriorCalculus.homogPolyFormAt`, `ExteriorCalculus.polyForm`, `ExteriorCalculus.mem_polyForm_iff`, `ExteriorCalculus.iSupIndep_homogPolyFormAt`: polynomial differential `ℓ`-forms, evaluation criterion, finite-dimensionality, higher-derivative vanishing, almost-everywhere vanishing, homogeneous direct-sum independence, and zero-dimensional degeneracies.
- `ExteriorCalculus.formHodgeStar_mem_polyForm`, `ExteriorCalculus.formHodgeStar_symm_mem_polyForm`: invariance of `polyForm` under `Orientation.formHodgeStar` and its inverse.
- `ExteriorCalculus.extDeriv_mem_homogPolyFormAt`, `ExteriorCalculus.extDeriv_mem_polyForm`, `ExteriorCalculus.extDeriv_extDeriv_of_mem_polyForm`, `ExteriorCalculus.extDerivPolyL`: exterior derivative on polynomial differential forms.

**Sources**: [Arnold 2018](https://doi.org/10.1137/1.9781611975543), *Finite Element Exterior Calculus*; [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*; [Arnold, Falk & Winther 2006](https://doi.org/10.1017/s0962492906210018), *Finite element exterior calculus, homological techniques, and applications*; [Arnold, Falk & Winther 2010](https://doi.org/10.1090/s0273-0979-10-01278-4), *Finite element exterior calculus: from Hodge theory to numerical stability*; [Hiptmair 2002](https://doi.org/10.1017/s0962492902000041), *Finite elements in computational electromagnetism*


### Chunky Star-Shaped Domains, Polynomial Inverse Bounds, and $L^2$-Projector Stability

`PaperLib.Geometry.ExteriorCalculus.PolynomialInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ExteriorCalculus/PolynomialInverse.lean) · 17 public theorems · 1 definitions · 977 lines

Domain regularity (`IsChunkyStarShaped`), $L^2$-admissibility of polynomial differential forms, rescaled polynomial inverse inequalities in $C^0(\overline{U})$ and $W^{t,p}(U)$ ($1 \le p \le \infty$), and $L^p \to L^2$ duality bounds for `formL2Proj` onto polynomial form subspaces.

**Main declarations**

- `ExteriorCalculus.IsChunkyStarShaped`, `isChunkyStarShaped_iff`, `IsChunkyStarShaped.diam_pos`, `IsChunkyStarShaped.theta_le_one`, `isChunkyStarShaped_ball`, `IsChunkyStarShaped.measure_ne_top`, `IsChunkyStarShaped.measure_pos`.
- `ExteriorCalculus.norm_le_mul_sqrt_alternatingFormInner`, `abs_alternatingFormInner_le_mul_norm`, `continuousOn_alternatingFormInner`, `isL2Admissible_polyForm`, `IsChunkyStarShaped.isL2Admissible_polyForm`.
- `ExteriorCalculus.comp_add_smul_mem_polyForm`, `exists_polyForm_sup_inverse_le`, `exists_polyForm_inverse_le`, `exists_polyForm_inverse_le_of_chunky`.
- `ExteriorCalculus.exists_formL2Proj_l2_le_lpNorm`, `exists_formL2Proj_l2_le_lpNorm_of_chunky`.

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Arnold 2018](https://doi.org/10.1137/1.9781611975543), *Finite Element Exterior Calculus*; [Dupont & Scott 1980](https://doi.org/10.1090/s0025-5718-1980-0559195-7), *Polynomial Approximation of Functions in Sobolev Spaces*; [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Arnold, Falk & Winther 2006](https://doi.org/10.1017/s0962492906210018), *Finite element exterior calculus, homological techniques, and applications*


### Sobolev Differential Forms, Scaled Seminorms, Morrey Extension, and $L^2$-Projector Approximation

`PaperLib.Geometry.ExteriorCalculus.SobolevForms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ExteriorCalculus/SobolevForms.lean) · 55 public theorems · 11 definitions · 1,294 lines

Genuine Sobolev differential forms `WkpForm U p n_ord k` on open subsets `U ⊆ V` of a finite-dimensional real inner product space `V`, constructed via the canonical Gram-orthonormal basis `altBasisForm V k` of `V [⋀^Fin k]→L[ℝ] ℝ` induced by `stdOrthonormalBasis ℝ V` and `TauCeti.alternatingFormEquiv`.

**Main declarations**

- `ExteriorCalculus.altBasisForm`, `altFormCoord`, `alternatingForm_eq_sum_altBasisForm`, `alternatingFormInner_altBasisForm`: canonical Gram-orthonormal coframe of `V [⋀^Fin k]→L[ℝ] ℝ` and coordinate functional `altFormCoord`.
- `ExteriorCalculus.WkpForm`, `wkpFormValue`, `wkpFormDropOrderL`: Sobolev differential `k`-form space $W^{n,p}\Lambda^k(U)$, almost-everywhere differential form evaluation, and order-lowering projection.
- `ExteriorCalculus.wkpFormSeminorm`, `wkpFormScaledSeminorm`: homogeneous $W^{t,p}\Lambda^k(U)$ seminorm, equivalence with `lpNorm (iteratedFDeriv ℝ t η) p`, and scaled $W^{(r+1,s),p}\Lambda^k(U)$ seminorm.
- `ExteriorCalculus.ofPolyForm`, `ofContDiffForm`: embeddings of polynomial forms and globally $C^n$ forms into `WkpForm`.
- `ExteriorCalculus.morreyClosureForm`, `exists_norm_morreyClosureForm_le`: supercritical Morrey continuous extension up to `closure U` and uniform `h_U`-scaled $C^0(\overline{U})$ estimate.
- `ExteriorCalculus.exists_polyForm_wkpFormSeminorm_sub_le`, `wkpFormL2Proj`, `exists_wkpFormL2Proj_wkpFormSeminorm_sub_le`: Dupont–Scott polynomial form approximation and $W^{m,p}$ approximation for the $L^2$-orthogonal projector onto `polyForm V r k`.
- `ExteriorCalculus.exists_nontrivial_sobolevForm_euclideanFin2`: concrete 2D unit-disk non-vacuity witness exercising `WkpForm`, `morreyClosureForm`, `wkpFormScaledSeminorm`, and `wkpFormL2Proj`.

**Sources**: [Arnold 2018](https://doi.org/10.1137/1.9781611975543), *Finite Element Exterior Calculus*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Arnold, Falk & Winther 2006](https://doi.org/10.1017/s0962492906210018), *Finite element exterior calculus, homological techniques, and applications*; [Maz’ja 1985](https://doi.org/10.1007/978-3-662-09922-3), *Sobolev Spaces*; [Dupont & Scott 1980](https://doi.org/10.1090/s0025-5718-1980-0559195-7), *Polynomial Approximation of Functions in Sobolev Spaces*; [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*


### Dupont–Scott Polynomial Approximation on Chunky Star-Shaped Domains

`PaperLib.Geometry.ExteriorCalculus.StarShapedApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ExteriorCalculus/StarShapedApprox.lean) · 1 public theorems · 2 definitions · 1,481 lines

Ball-averaged Taylor polynomial approximation (`exists_polyScalar_wkpSeminorm_sub_le`) in `TauCeti.Wkp` for all $1 \le p \le \infty$ and $\dim V \ge 0$ (`C` depending only on `(θ, V, r)`).

**Main declarations**

- `ExteriorCalculus.exists_polyScalar_wkpSeminorm_sub_le`: Dupont–Scott approximation on $\theta$-chunky star-shaped open domains in all Sobolev orders $0 \le m \le r + 1$.

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Dupont & Scott 1980](https://doi.org/10.1090/s0025-5718-1980-0559195-7), *Polynomial Approximation of Functions in Sobolev Spaces*; [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*


### Sobolev Seminorms, Polynomial Embeddings, and Exponent Lowering on `Wkp`

`PaperLib.Geometry.ExteriorCalculus.StarShapedMorrey` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ExteriorCalculus/StarShapedMorrey.lean) · 24 public theorems · 3 definitions · 487 lines

Intermediate Sobolev seminorms (`wkpSeminorm`), canonical polynomial embeddings (`ofPolyScalar`), Hölder exponent lowering (`exists_wkp_of_exponent_le`), and cross-exponent uniqueness of weak derivatives (`wkpDerivL_ae_eq_of_value_ae_eq`) on `TauCeti.Wkp` over bounded open domains.

**Main declarations**

- `ExteriorCalculus.wkpDerivL`, `wkpDerivL_zero`, `wkpDerivL_succ_self`, `wkpDerivL_succ_of_ne`, `wkpDerivL_eq_zero_of_le`, `norm_wkpDerivL_le`.
- `ExteriorCalculus.wkpSeminorm`, `wkpSeminorm_def`, `continuous_wkpSeminorm`, `wkpSeminorm_eq_zero_of_lt`, `wkpSeminorm_eq_lpNorm_of_contDiffOn`.
- `ExteriorCalculus.ofPolyScalar`, `value_ofPolyScalar_ae`, `wkpSeminorm_ofPolyScalar_eq_lpNorm`, `wkpSeminorm_ofPolyScalar_eq_zero_of_lt`, `wkpSeminorm_sub_ofPolyScalar_eq_of_lt`.
- `ExteriorCalculus.exists_wkp_of_exponent_le`, `wkpDerivL_ae_eq_of_value_ae_eq`.

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Maz’ja 1985](https://doi.org/10.1007/978-3-662-09922-3), *Sobolev Spaces*; [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Dupont & Scott 1980](https://doi.org/10.1090/s0025-5718-1980-0559195-7), *Polynomial Approximation of Functions in Sobolev Spaces*


