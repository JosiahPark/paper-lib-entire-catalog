# Kahler

Area `PaperLib.Geometry.Kahler` of DeepMind's PaperLib: 26 modules, 708 public theorems, 161 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DelzantGuilleminPotentialInterop/DelzantQuotientGuilleminKahlerPotentialBridge` | 60 | Delzant Quotient and Guillemin–Abreu Kähler Potential Bridge |
| `KahlerIdentities` | 11 | Kähler Identities and Anticommutation Relations |
| `KahlerOperators` | 24 | Complexified Hodge Star, Dolbeault Codifferentials, and Laplacians |
| `KodairaHyperkahlerInterop/ParaKahlerBridge` | 23 | Para-Kähler Metric and Neutral Split-Signature `(n, n)` Bridge |
| `KolodziejCapacity/BedfordTaylorCap` | 23 | Global Bedford–Taylor Capacity and Berman Penalized Monge–Ampère |
| `KolodziejCapacity/BedfordTaylorComparison` | 12 | Contact-Set Orthogonality, Chern–Levine–Nirenberg Inequality, and Comparison Principle |
| `KolodziejCapacity/DeGiorgiDecay` | 5 | Alexander–Taylor Domination and Quantitative De Giorgi Capacity Decay |
| `KolodziejCapacity/KolodziejApriori` | 4 | Kołodziej $L^\infty$ A Priori Estimate, $L^1 \to L^\infty$ Stability, and Continuous Solutions |
| `KolodziejCapacity/OmegaPSHCone` | 28 | Upper Semicontinuous Regularization and Quasi-Plurisubharmonic Cones |
| `KolodziejCapacity/RooftopSiciakEnvelope` | 29 | Skoda Exponential Integrability, Rooftop Envelopes, and Alexander–Taylor Capacity |
| `LinearHodge/AdaptedLefschetzAction` | 4 | Conjugation and Lefschetz Action on the Adapted Hermitian Exterior Basis |
| `LinearHodge/HardLefschetz` | 51 | Linear Hard Lefschetz Isomorphism, Primitive Decomposition, and Kähler Hodge Star |
| `LinearHodge/HermitianAdaptedBasis` | 33 | Adapted Hermitian Exterior Basis on Kähler Vector Spaces |
| `LinearHodge/HermitianLefschetzSl2` | 8 | The Linear Hodge–Riemann Bilinear Relations |
| `LinearHodge/KahlerBidegree` | 36 | Compatible Kähler Vector Spaces and Bidegree `(p, q)` Exterior Decomposition |
| `LinearHodge/LefschetzCommutator` | 24 | Lefschetz Operators and the $\mathfrak{sl}_2$-Commutation Relations |
| `LinearHodge/WeilIdentity` | 10 | The Weil Operator and Weil's Hodge Star Identity |
| `LinearHodge/WirtingerCalibration` | 34 | Wirtinger Calibration Inequality and Complex Plane Rigidity |
| `OrientedLines/Basic` | 81 | Oriented Affine Lines in Euclidean 3-Space |
| `OrientedLines/Congruences` | 54 | Graphical Line Congruences in Neutral Kähler Space |
| `Submanifold/Basic` | 41 | Kähler Submanifold Foundations and Complex Space Forms |
| `Submanifold/EinsteinHypersurface` | 2 | Nonexistence of Einstein Real Hypersurfaces in Nonflat Complex Space Forms |
| `Submanifold/EinsteinHypersurfaceAlgebra` | 12 | Pointwise Spectral Algebra of Einstein Real Hypersurfaces |
| `Submanifold/ExtrinsicRicci` | 30 | Extrinsic Ricci Operator, Hessian Endomorphism, and Submanifold Ricci–Gauss Equations |
| `Submanifold/RealHypersurface` | 23 | Real Hypersurfaces in Kähler Manifolds and Complex Space Forms |
| `Submanifold/TangentialOperator` | 46 | Tangential and Normal Kähler Operators for Smooth Isometric Immersions |

### Delzant Quotient and Guillemin–Abreu Kähler Potential Bridge

`PaperLib.Geometry.Kahler.DelzantGuilleminPotentialInterop.DelzantQuotientGuilleminKahlerPotentialBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Kahler/DelzantGuilleminPotentialInterop/DelzantQuotientGuilleminKahlerPotentialBridge.lean) · 60 public theorems · 9 definitions · 1,056 lines

Flags: 2 formalization caveats

Higher-dimensional interoperability bridge connecting the `TauCeti.Toric` Delzant polytope and reduced-quotient API (`facetPairing`, `facetPolyhedron`, `activeSet`, `IsSmoothVertex`, `IsDelzant`, `DelzantQuotient`, `reducedMomentMap`) with the `ToricSymplectic` Guillemin potential, Legendre–Kähler duality, and `PaperLib.Geometry.Complex` action-angle Kähler block algebra.

**Main declarations**

- All declarations live in `namespace Geometry.DelzantGuilleminPotentialInterop`:
- **Facet slack, interior, and Guillemin potential**: `facetSlack`, `delzantInterior`, `guilleminPotential`, `facetPairing_toricFacetPotential_eq`, `delzantInterior_eq_interior_facetPolyhedron`, `reducedMomentMap_mem_delzantInterior_iff_forall_ne_zero`, `vadd_eq_self_iff_of_reducedMomentMap_mem_delzantInterior`.
- **Fréchet calculus, Hessian positive-definiteness, Abreu block Kähler identities, and strict convexity**: `guilleminGrad`, `hasFDerivAt_guilleminPotential`, `guilleminHessianForm`, `hasFDerivAt_guilleminGrad`, `guilleminHessianMatrix`, `delzantInterior_guilleminHessian_posDef`, `delzantInterior_toricBlockKahler_identities`, `strictConvexOn_toricFacetPotential`, `strictConvexOn_guilleminPotential`.
- **1D shifted-interval specialization and Legendre–Kähler complex coordinate identification**: `guilleminPotential_shifted_interval`, `guilleminIntervalLegendreInv`, `guilleminInterval_legendreDual_complexCoord`, `hasDerivAt_guilleminIntervalLegendreDual`, `hasDerivAt_deriv_guilleminIntervalLegendreDual`.
- **Smooth vertex ray decomposition and boundary logarithmic asymptotics**: `guilleminSmoothVertexRemainder`, `smoothVertex_guilleminRay_decomposition`, `contDiffAt_guilleminSmoothVertexRemainder`, `tendsto_guilleminPotential_smoothVertex_ray`, `tendsto_mul_guilleminHessianForm_smoothVertex_ray`.
- **Non-vacuity witnesses**: `unitInterval_delzantGuillemin_witness`, `fubiniStudy_legendreDual_witness`.

**Literature-linked results**

- *theorem, exact match* — Guillemin-Abreu symplectic potential, gradient, Hessian metric, smooth vertex remainder, and Legendre-Kähler duality. (35 declarations; Guillemin 1994; Abreu 1998; Székelyhidi 2014; Guillemin 1994)
- *theorem, exact match* — Delzant polytope facet slack functions, polytope interior, active facet sets, and reduced moment-map interoperability. (25 declarations; Delzant 1988; Guillemin 1994; Cannas da Silva 2008)

**Sources**: [Guillemin 1994](https://doi.org/10.1007/978-1-4612-0269-1), *Moment Maps and Combinatorial Invariants of Hamiltonian Tn-spaces*; [Cannas da Silva 2008](https://doi.org/10.1007/978-3-540-45330-7), *Lectures on Symplectic Geometry*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Guillemin 1994](https://doi.org/10.4310/jdg/1214455538), *Kaehler structures on toric varieties*; [Abreu 1998](https://doi.org/10.1142/s0129167x98000282), *Kähler Geometry of Toric Varieties and Extremal Metrics*; [Székelyhidi 2014](https://doi.org/10.1090/gsm/152), *An Introduction to Extremal Kähler Metrics*; [Delzant 1988](https://doi.org/10.24033/bsmf.2100), *Hamiltoniens périodiques et images convexes de l'application moment*


### Kähler Identities and Anticommutation Relations

`PaperLib.Geometry.Kahler.KahlerIdentities` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Kahler/KahlerIdentities.lean) · 11 public theorems · 3 definitions · 1,499 lines

Under standard Lean axioms, this module proves the first-order Kähler commutator identities and second-order anticommutation relations on any Hausdorff Kähler manifold `(M, σ)`:

1. **First-order Kähler commutator identities**: `[L_σ, d*] = d^c`, `[L_σ, ∂̄*] = -i ∂`, and `[L_σ, ∂*] = i ∂̄`, proved via `C^∞(M, ℝ)`-linearity, locality, and geodesic normal coframes (`∇ J = 0`).
2. **Second-order anticommutation relations**: `∂ ∂̄* + ∂̄* ∂ = 0` and `∂̄ ∂* + ∂* ∂̄ = 0`.

**Public declarations** (extracted from source; the module docstring lists none)

`kahler_commutator_lefschetz_codifferential_zero`, `kahler_commutator_lefschetz_codifferential`, `isOfType_kahlerLefschetz`, `kahler_commutator_lefschetz_delBarStar_zero`, `kahler_commutator_lefschetz_delStar_zero`, `kahler_commutator_lefschetz_delBarStar`, `kahler_commutator_lefschetz_delStar`, `delBarStar_del_zero`, `delStar_delBar_zero`, `del_delBarStar_add_delBarStar_del`, `delBar_delStar_add_delStar_delBar`

**Literature-linked results**

- *theorem, exact match* — Proves the real and Dolbeault first-order Kähler commutator identities and deduces the mixed anticommutation identities ∂∂̄* + ∂̄*∂ = 0 and ∂̄∂* + ∂*∂̄ = 0. (11 declarations; Voisin 2002)

**Sources**: [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*


### Complexified Hodge Star, Dolbeault Codifferentials, and Laplacians

`PaperLib.Geometry.Kahler.KahlerOperators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Kahler/KahlerOperators.lean) · 24 public theorems · 12 definitions · 905 lines

Under standard Lean axioms, this module defines the complexified Riemannian and Dolbeault operators on a Kähler manifold `(M, σ)` and establishes their algebraic properties:

1. **Definitions**: `PaperLib.Geometry.Kahler.complexHodgeStar` (`⋆_ℂ`), `PaperLib.Geometry.Kahler.kahlerLefschetz` (`L_σ`), `PaperLib.Geometry.Kahler.complexCodifferential` (`d*`), `PaperLib.Geometry.Kahler.delStar` (`∂*`), `PaperLib.Geometry.Kahler.delBarStar` (`∂̄*`), `PaperLib.Geometry.Kahler.complexHodgeLaplacian` (`Δ_d`), `PaperLib.Geometry.Kahler.delLaplacian` (`Δ_∂`), and `PaperLib.Geometry.Kahler.delBarLaplacian` (`Δ_∂̄`).
2. **Hodge star involutivity and bidegree law**: `⋆_ℂ ∘ ⋆_ℂ = (-1)^k` and `⋆_ℂ : A^{p, q}(M) → A^{n-q, n-p}(M)`.
3. **Dolbeault codifferential algebra**: `d* = ∂* + ∂̄*`, `(∂*)² = 0`, `(∂̄*)² = 0`, `∂* ∂̄* + ∂̄* ∂* = 0`, and the bidegree shifts `∂* : A^{p+1, q} → A^{p, q}`, `∂̄* : A^{p, q+1} → A^{p, q}`.

**Public declarations** (extracted from source; the module docstring lists none)

`kahlerLefschetz`, `kahlerOrientation`, `complexHodgeStar`, `complexCodifferential`, `delStar`, `delBarStar`, `complexHodgeLaplacian`, `delLaplacian`, `delBarLaplacian`, `kahlerLefschetz_apply`, `complexCodifferential_eq_zero_of_lt`, `delStar_apply_of_le`, `delStar_eq_zero_of_lt`, `delBarStar_apply_of_le`, `delBarStar_eq_zero_of_lt`, `complexHodgeLaplacian_zero`, `complexHodgeLaplacian_succ`, `delLaplacian_zero`, `delLaplacian_succ`, `delBarLaplacian_zero`, `delBarLaplacian_succ`, `complexHodgeStar_complexHodgeStar`, `isOfType_complexHodgeStar`, `complexCodifferential_eq_delStar_add_delBarStar`, `delStar_delStar`, `delBarStar_delBarStar`, `delStar_delBarStar_add_delBarStar_delStar`, `isOfType_delStar`, `delStar_eq_zero_of_isOfType_zero`, `isOfType_delBarStar`, `delBarStar_eq_zero_of_isOfType_zero`, `complexCodifferential_mapCoeff_ofReal`, `complexHodgeLaplacian_mapCoeff_ofReal`

**Literature-linked results**

- *theorem, exact match* — Proves the involution and bidegree shift of the complex Hodge star, decomposition d* = ∂* + ∂̄*, nilpotency and anticommutation of formal Dolbeault adjoints, bidegree shifts, and real-to-complex compatibility. (24 declarations; Voisin 2002)

**Sources**: [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*


### Para-Kähler Metric and Neutral Split-Signature `(n, n)` Bridge

`PaperLib.Geometry.Kahler.KodairaHyperkahlerInterop.ParaKahlerBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Kahler/KodairaHyperkahlerInterop/ParaKahlerBridge.lean) · 23 public theorems · 6 definitions · 629 lines

Under standard Lean axioms, this module develops the bidirectional equivalence between bi-Lagrangian foliations, para-Kähler symplectic structures, and para-Kähler pseudo-Riemannian metrics of neutral split signature `(dim E / 2, dim E / 2)`:

1. **`paraKahlerFormOfMetric` and `IsParaKahlerMetric`**: constructs the fundamental smooth `2`-form `ω_x(u, v) = (g_x(u, K_x v) - g_x(v, K_x u)) / 2`, proves nondegeneracy under skew-adjointness, and derives total isotropy, Lagrangian eigendistributions, and neutral split signature `g.signature x = (dim E / 2, dim E / 2)`.
2. **`paraKahlerMetricOfIsParaKahler` and `paraKahlerMetricOfBiLagrangian`**: builds the smooth nondegenerate neutral metric `g_x(u, v) = σ_x(u, K_x v)` from either a `SymplecticGeometry.IsParaKahler` structure or a `SymplecticGeometry.IsBiLagrangian` foliation pair, proving round-trip recovery `paraKahlerFormOfMetric g K = σ` and `biLagrangian_paraKahler_signatureSplit`.
3. **Concrete non-vacuity witness**: `prodSplitComplex_paraKahlerMetric_witness` instantiates `IsParaKahlerMetric` on `(ℝ × ℝ, stdSymplecticForm)` with split-complex structure `SymplecticGeometry.prodSplitComplex` and neutral signature `(1, 1)`.

**Public declarations** (extracted from source; the module docstring lists none)

`paraKahlerFormOfMetric`, `paraKahlerFormOfMetric_def`, `paraKahlerFormOfMetric_eval₂`, `paraKahlerFormOfMetric_eval₂_of_skew`, `paraKahlerFormOfMetric_isNondegenerate_of_skew`, `IsParaKahlerMetric`, `isParaKahlerMetric_def`, `isParaKahlerMetric_iff`, `IsParaKahlerMetric.eval₂_paraKahlerFormOfMetric`, `IsParaKahlerMetric.isSymplectic_paraKahlerFormOfMetric`, `IsParaKahlerMetric.isParaKahler`, `IsParaKahlerMetric.isTotallyIsotropic_plusDistribution`, `IsParaKahlerMetric.isTotallyIsotropic_minusDistribution`, `IsParaKahlerMetric.isLagrangian_plusDistribution`, `IsParaKahlerMetric.isLagrangian_minusDistribution`, `IsParaKahlerMetric.signature_eq`, `paraKahlerMetricOfIsParaKahler`, `paraKahlerMetricOfIsParaKahler_apply`, `paraKahlerFormOfMetric_paraKahlerMetricOfIsParaKahler`, `isParaKahlerMetric_paraKahlerMetricOfIsParaKahler`, `isParaKahlerMetric_iff_isParaKahler`, `paraKahlerMetricOfBiLagrangian`, `paraKahlerMetricOfBiLagrangian_apply`, `paraKahlerFormOfMetric_paraKahlerMetricOfBiLagrangian`, `isParaKahlerMetric_paraKahlerMetricOfBiLagrangian`, `biLagrangian_paraKahler_signatureSplit`, `prodSplitComplex_paraKahlerMetric_witness`

**Literature-linked results**

- *theorem, exact match* — Fundamental two-forms and bidirectional equivalence between bi-Lagrangian foliations and split-signature para-Kähler metrics. (23 declarations; Cruceanu, Fortuny & Gadea 1996; Libermann 1954; Alekseevsky, Medori & Tomassini 2009)

**Sources**: [McDuff & Salamon 2017](https://doi.org/10.1093/oso/9780198794899.001.0001), *Introduction to Symplectic Topology*; [Cannas da Silva 2008](https://doi.org/10.1007/978-3-540-45330-7), *Lectures on Symplectic Geometry*; [Cruceanu, Fortuny & Gadea 1996](https://doi.org/10.1216/rmjm/1181072105), *A Survey on Paracomplex Geometry*; [Libermann 1954](https://doi.org/10.1007/bf02412833), *Sur le problème d'équivalence de certaines structures infinitésimales*; [Alekseevsky, Medori & Tomassini 2009](https://doi.org/10.1070/rm2009v064n01abeh004591), *Homogeneous para-Kähler Einstein manifolds*


### Global Bedford–Taylor Capacity and Berman Penalized Monge–Ampère

`PaperLib.Geometry.Kahler.KolodziejCapacity.BedfordTaylorCap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Kahler/KolodziejCapacity/BedfordTaylorCap.lean) · 23 public theorems · 2 definitions · 1,374 lines

This module develops the global Bedford–Taylor capacity and Berman's penalized Monge–Ampère approximation on compact Kähler manifolds `(M, σ)` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Smooth maximum principle & determinant monotonicity**: global extremum sign tests for `realIDelDelBar` (`realIDelDelBar_nonpos_of_isMax`, `realIDelDelBar_nonneg_of_isMin`), pointwise `maRatio` monotonicity (`maRatio_le_of_pointwise_le`), and uniform chart-wise comparison of smooth `(1,1)`-forms (`exists_pos_smul_ge_eval₂`).
2. **Berman's penalized Monge–Ampère approximation**: unconditional smooth solutions `φ_β` to `(σ + i∂∂̄ φ_β)^n = e^{β(φ_β - h)} σ^n` via `aubinYau_mongeAmpere_pos`, satisfying sharp two-sided `C^0` bounds and exponential contact-set decay.
3. **Global Bedford–Taylor capacity & Portmanteau equality**: `bedfordTaylorCap hσ S` over bounded `IsFullMassMASolution` potentials and equality `bedfordTaylorCap hσ U = kahlerMongeAmpereCap hσ U` on every open set `U ⊆ M`.

**Main definitions**

- `PaperLib.Geometry.Kahler.KolodziejCapacity.IsBoundedKahlerPSH`: bounded global `σ`-PSH functions.
- `PaperLib.Geometry.Kahler.KolodziejCapacity.bedfordTaylorCap`: global Bedford–Taylor capacity defined over bounded full-mass Monge–Ampère potentials.

**Main results**

- `PaperLib.Geometry.Kahler.KolodziejCapacity.existsUnique_bermanPenalizedSol`, `PaperLib.Geometry.Kahler.KolodziejCapacity.bermanPenalizedSol_le_add_div`: Berman's penalized Monge–Ampère approximation and uniform estimates.
- `PaperLib.Geometry.Kahler.KolodziejCapacity.bedfordTaylorCap_eq_kahlerMongeAmpereCap_of_isOpen`: Portmanteau equality between smooth and bounded-pluripotential capacities on open sets.

**Sources**: [Kołodziej 1998](https://doi.org/10.1007/bf02392879), *The complex Monge-Ampère equation*


### Contact-Set Orthogonality, Chern–Levine–Nirenberg Inequality, and Comparison Principle

`PaperLib.Geometry.Kahler.KolodziejCapacity.BedfordTaylorComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Kahler/KolodziejCapacity/BedfordTaylorComparison.lean) · 12 public theorems · 0 definitions · 1,458 lines

This module establishes the global pluripotential comparison theory on compact Kähler manifolds `(M, σ)` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), building on `PaperLib.Geometry.Kahler.KolodziejCapacity.BedfordTaylorCap`:

1. **Berman contact-set decay and orthogonality**: exponential Monge–Ampère measure decay on non-contact sublevels `{φ_β ≤ h - ε}` and contact-set orthogonality `μ({u < h}) = 0` for uniform/weak limits of Berman penalized solutions.
2. **Global Bedford–Taylor capacity API, CLN inequality, and comparison principle**: proves `μ_σ ≤ Cap_σ ≤ Vol(M, σ)`, pluripolar vanishing, the Chern–Levine–Nirenberg potential integral inequality, the smooth and continuous Bedford–Taylor comparison principle `μ_ψ({φ < ψ}) ≤ μ_φ({φ < ψ})`, and sublevel capacity comparison inequalities.

**Main definitions**

- Uses `PaperLib.Geometry.Kahler.KolodziejCapacity.bedfordTaylorCap` and `PaperLib.Geometry.Kahler.KolodziejCapacity.rooftopEnvelope` from upstream modules.

**Main results**

- `PaperLib.Geometry.Kahler.KolodziejCapacity.bermanPenalizedSol_sublevel_measure_le`, `PaperLib.Geometry.Kahler.KolodziejCapacity.contactSet_orthogonality_of_tendsto_berman`: exponential contact-set decay and contact-set orthogonality.
- `PaperLib.Geometry.Kahler.KolodziejCapacity.kahlerMeasure_le_bedfordTaylorCap`, `PaperLib.Geometry.Kahler.KolodziejCapacity.bedfordTaylorCap_eq_zero_of_isPluripolar`: volume bound and pluripolar vanishing of global Bedford–Taylor capacity.
- `PaperLib.Geometry.Kahler.KolodziejCapacity.chernLevineNirenberg_integral_neg_le`, `PaperLib.Geometry.Kahler.KolodziejCapacity.bedfordTaylor_comparison_smooth`, `PaperLib.Geometry.Kahler.KolodziejCapacity.bedfordTaylor_comparison_continuous`, `PaperLib.Geometry.Kahler.KolodziejCapacity.bedfordTaylorCap_sublevel_le_smooth`, `PaperLib.Geometry.Kahler.KolodziejCapacity.bedfordTaylorCap_sublevel_diff_le_continuous`: Chern–Levine–Nirenberg inequality, comparison principle, and sublevel capacity comparison.

**Sources**: [Kołodziej 1998](https://doi.org/10.1007/bf02392879), *The complex Monge-Ampère equation*


### Alexander–Taylor Domination and Quantitative De Giorgi Capacity Decay

`PaperLib.Geometry.Kahler.KolodziejCapacity.DeGiorgiDecay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Kahler/KolodziejCapacity/DeGiorgiDecay.lean) · 5 public theorems · 0 definitions · 977 lines

This module establishes the quantitative Alexander–Taylor volume-capacity domination and De Giorgi iteration lemmas on compact Kähler manifolds `(M, σ)` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), building on `PaperLib.Geometry.Kahler.KolodziejCapacity.BedfordTaylorComparison`:

1. **Alexander–Taylor exponential volume domination and $L^p$ density domination**: derives `μ_σ(U) ≤ A * exp(-c / Cap_σ(U)^{1/n})` on open sets via Berman penalized solutions and Skoda exponential integrability, yielding `∫_U f dμ_σ ≤ C ‖f‖_{L^p} Cap_σ(U)^{1 + δ}` for `p > 1`.
2. **Quantitative De Giorgi capacity-decay vanishing lemma**: geometric iteration proving finite-step vanishing for antitone nonnegative functions satisfying superlinear capacity decay.

**Main definitions**

- Uses `PaperLib.Geometry.Kahler.KolodziejCapacity.bedfordTaylorCap` from upstream modules.

**Main results**

- `alexanderTaylor_exp_volume_le_bedfordTaylorCap_of_isOpen`, `alexanderTaylor_rpow_volume_le_bedfordTaylorCap_of_isOpen`, `PaperLib.Geometry.Kahler.KolodziejCapacity.setLIntegral_lp_le_bedfordTaylorCap_one_add_delta`: Alexander–Taylor exponential/polynomial volume domination and $L^p$ (`p > 1`) density domination with exponent `1 + δ`.
- `PaperLib.Geometry.Kahler.KolodziejCapacity.deGiorgi_decay_vanishing_unit`, `PaperLib.Geometry.Kahler.KolodziejCapacity.deGiorgi_decay_vanishing`: quantitative De Giorgi capacity-decay vanishing lemmas.

**Sources**: [Kołodziej 1998](https://doi.org/10.1007/bf02392879), *The complex Monge-Ampère equation*


### Kołodziej $L^\infty$ A Priori Estimate, $L^1 \to L^\infty$ Stability, and Continuous Solutions

`PaperLib.Geometry.Kahler.KolodziejCapacity.KolodziejApriori` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Kahler/KolodziejCapacity/KolodziejApriori.lean) · 4 public theorems · 4 definitions · 1,458 lines

This module completes the Bedford–Taylor capacity and De Giorgi iteration derivation of Kołodziej's $L^\infty$ a priori bounds, $L^1 \to L^\infty$ / $L^p \to L^\infty$ stability, and continuous Monge–Ampère existence on compact Kähler manifolds `(M, σ)` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Kołodziej $L^p \to L^\infty$ a priori oscillation bound**: derived directly from uniform sublevel capacity decay (`kolodziej_sublevel_capacity_uniform_decay`), smooth sublevel capacity comparison (`bedfordTaylorCap_sublevel_le_smooth`), Alexander–Taylor $L^p$ density domination (`setLIntegral_lp_le_bedfordTaylorCap_one_add_delta`), and De Giorgi capacity-decay vanishing (`deGiorgi_decay_vanishing_unit`).
2. **Kołodziej $L^1 \to L^\infty$ and $L^p \to L^\infty$ stability**: capacity-comparison $L^1 \to L^\infty$ stability for continuous full-mass Monge–Ampère solutions, combined with Błocki's $L^2$ stability inequality to yield $L^p \to L^\infty$ stability for normalized smooth Kähler potentials.
3. **Continuous existence and uniqueness via Yau's theorem**: existence, uniqueness, and uniform oscillation bounds for continuous finite-energy Monge–Ampère solutions with $L^p$ (`p > 1`) right-hand sides.

**Main definitions**

- Uses `PaperLib.Geometry.Kahler.KolodziejCapacity.bedfordTaylorCap` and `PaperLib.Geometry.Complex.Pluripotential.IsFullMassMASolution` from upstream modules.

**Main results**

- `PaperLib.Geometry.Kahler.KolodziejCapacity.kolodziej_linfty_apriori_osc_bound`: Kołodziej $L^p \to L^\infty$ a priori oscillation estimate via Bedford–Taylor capacity and De Giorgi decay.
- `PaperLib.Geometry.Kahler.KolodziejCapacity.kolodziej_l1_to_linfty_stability`, `PaperLib.Geometry.Kahler.KolodziejCapacity.kolodziej_lp_to_linfty_stability`: quantitative $L^1 \to L^\infty$ stability for continuous full-mass solutions and $L^p \to L^\infty$ stability for normalized smooth Kähler potentials.
- `PaperLib.Geometry.Kahler.KolodziejCapacity.kolodziej_continuous_existence_via_yau`: continuous finite-energy existence, uniqueness, and uniform $L^\infty$ bound for $L^p$ (`p > 1`) densities.

**Sources**: [Kołodziej 1998](https://doi.org/10.1007/bf02392879), *The complex Monge-Ampère equation*


### Upper Semicontinuous Regularization and Quasi-Plurisubharmonic Cones

`PaperLib.Geometry.Kahler.KolodziejCapacity.OmegaPSHCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Kahler/KolodziejCapacity/OmegaPSHCone.lean) · 28 public theorems · 3 definitions · 1,304 lines

This module develops upper semicontinuous regularization and global quasi-plurisubharmonic cones on compact Kähler manifolds `(M, σ)` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), building on `PaperLib.Geometry.Complex.Pluripotential.IsKahlerPSH`, `Complex.IsPlurisubharmonicOn`, and `TauCeti.regMax₂`:

1. **Upper semicontinuous regularization (`uscRegularization`)**: defines the canonical `EReal` upper semicontinuous envelope `u^*(x) = ⨅ U open ∋ x, ⨆ y ∈ U, u(y)` on arbitrary topological spaces `X`, with idempotence, monotonicity, additivity under real constants, and equality for upper semicontinuous functions.
2. **Extended-real exponential weight (`erealExpNegMul`)**: defines `r ↦ exp(-α * r)` in `ℝ≥0∞` with antitonicity, measurability, and pointwise convergence for Skoda integrability.
3. **Quasi-plurisubharmonic cones (`IsKahlerPSH`, `IsLocallyKahlerPSH`)**: proves lattice (`⊔`) closure of `IsKahlerPSH` via `TauCeti.regMax₂`, introduces the chartwise local `σ`-PSH cone `IsLocallyKahlerPSH`, proves every `IsKahlerPSH` is `IsLocallyKahlerPSH`, and establishes closure of `IsLocallyKahlerPSH` under `⊔`, decreasing limits, and bounded-above supremum envelopes.

**Main definitions**

- `PaperLib.Geometry.Kahler.KolodziejCapacity.uscRegularization`: upper semicontinuous regularization of an `EReal`-valued function on a topological space.
- `PaperLib.Geometry.Kahler.KolodziejCapacity.erealExpNegMul`: extended-real exponential weight `r ↦ exp(-α * r)` valued in `ℝ≥0∞`.
- `PaperLib.Geometry.Kahler.KolodziejCapacity.IsLocallyKahlerPSH`: local chart `σ`-PSH cone on a complex manifold `(M, σ)`.

**Main results**

- `PaperLib.Geometry.Kahler.KolodziejCapacity.upperSemicontinuous_uscRegularization`, `PaperLib.Geometry.Kahler.KolodziejCapacity.uscRegularization_eq_self_of_upperSemicontinuous`: regularization is upper semicontinuous and acts identically on upper semicontinuous functions.
- `PaperLib.Geometry.Kahler.KolodziejCapacity.isKahlerPSH_sup`, `PaperLib.Geometry.Kahler.KolodziejCapacity.IsKahlerPSH.isLocallyKahlerPSH`, `PaperLib.Geometry.Kahler.KolodziejCapacity.isLocallyKahlerPSH_iInf_of_antitone`, `PaperLib.Geometry.Kahler.KolodziejCapacity.isLocallyKahlerPSH_uscRegularization_iSup`: lattice, decreasing-limit, and envelope closure of quasi-plurisubharmonic cones.

**Sources**: [Kołodziej 1998](https://doi.org/10.1007/bf02392879), *The complex Monge-Ampère equation*


### Skoda Exponential Integrability, Rooftop Envelopes, and Alexander–Taylor Capacity

`PaperLib.Geometry.Kahler.KolodziejCapacity.RooftopSiciakEnvelope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Kahler/KolodziejCapacity/RooftopSiciakEnvelope.lean) · 29 public theorems · 4 definitions · 817 lines

This module develops Skoda exponential integrability, uniform `L^Q`/`L^1` bounds, rooftop envelopes, Siciak–Zeriahi extremal functions, and Alexander–Taylor capacity on compact Kähler manifolds `(M, σ)` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), building on `PaperLib.Geometry.Kahler.KolodziejCapacity.OmegaPSHCone` and `TauCeti.BandoMabuchi.exists_tian_alpha_invariant`:

1. **Uniform Skoda exponential integrability and `L^Q`/`L^1` bounds**: extends Tian's `α`-invariant to all supremum-normalized `u ∈ PSH(M, σ)` via monotone convergence, deducing uniform `L^Q` (`Q ≥ 1`) and `L^1` bounds, uniform equi-integrability, and monotone `L^1` convergence.
2. **Rooftop envelopes (`rooftopEnvelope`, `rooftopMin`), Siciak–Zeriahi extremal functions (`siciakExtremal`), and Alexander–Taylor capacity (`alexanderTaylorCap`)**: establishes their lattice/monotonicity/pluripolar-vanishing API and Alexander–Taylor volume domination.

**Main definitions**

- `PaperLib.Geometry.Kahler.KolodziejCapacity.rooftopEnvelope`, `PaperLib.Geometry.Kahler.KolodziejCapacity.rooftopMin`: obstacle and rooftop envelopes `P_σ(h)` and `P_σ(min u v)`.
- `PaperLib.Geometry.Kahler.KolodziejCapacity.siciakExtremal`, `PaperLib.Geometry.Kahler.KolodziejCapacity.alexanderTaylorCap`: global Siciak–Zeriahi extremal function `V_{K, σ}^*` and Alexander–Taylor capacity `T_σ(K)`.

**Main results**

- `PaperLib.Geometry.Kahler.KolodziejCapacity.exists_skoda_exp_integrable_of_isKahlerPSH`, `PaperLib.Geometry.Kahler.KolodziejCapacity.exists_lintegral_abs_le_of_isKahlerPSH`: uniform Skoda exponential integrability and uniform `L^1` bounds.
- `PaperLib.Geometry.Kahler.KolodziejCapacity.isLocallyKahlerPSH_rooftopEnvelope`, `PaperLib.Geometry.Kahler.KolodziejCapacity.siciakExtremal_eq_top_of_isPluripolar`, `PaperLib.Geometry.Kahler.KolodziejCapacity.alexanderTaylorCap_eq_zero_of_isPluripolar`, `PaperLib.Geometry.Kahler.KolodziejCapacity.alexanderTaylor_volume_le_of_isKahlerPSH`: plurisubharmonicity of envelopes, vanishing on pluripolar sets, and Alexander–Taylor volume domination.

**Sources**: [Kołodziej 1998](https://doi.org/10.1007/bf02392879), *The complex Monge-Ampère equation*


### Conjugation and Lefschetz Action on the Adapted Hermitian Exterior Basis

`PaperLib.Geometry.Kahler.LinearHodge.AdaptedLefschetzAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Kahler/LinearHodge/AdaptedLefschetzAction.lean) · 4 public theorems · 2 definitions · 644 lines

Extends `HermitianAdaptedBasis` with explicit formulas for complex conjugation and Lefschetz powers on the adapted orthonormal `(p, q)`-basis `adaptedExteriorVec` of a finite-dimensional Kähler vector space `(V, g, ω, J)`:

1. `kahlerConj_adaptedExteriorVec`: conjugation acts on `adaptedExteriorVec K b s hs` by `(-1)^{(adaptedBothSet s).card}` times `adaptedExteriorVec K b (s.image adaptedSwapParity)`.
2. `lefschetzPow_adaptedExteriorVec` and `lefschetzMap_adaptedExteriorVec`: `L^r` inserts all `r`-element subsets `T ⊆ adaptedNoneSet s` of missing paired planes with coefficient `r! * (-i)^r`.

**Main declarations**

- `Geometry.Kahler.LinearHodge.kahlerConj_adaptedExteriorVec`: sign-tracked parity-swapping formula for coefficient conjugation on `adaptedExteriorVec`.
- `Geometry.Kahler.LinearHodge.disjoint_pairedFinset_of_subset_adaptedNoneSet`: disjointness of omitted-plane index insertions with `s`.
- `Geometry.Kahler.LinearHodge.lefschetzPow_adaptedExteriorVec`, `Geometry.Kahler.LinearHodge.lefschetzMap_adaptedExteriorVec`: exact combinatorial formulas for `L^r` and `L_k` on `adaptedExteriorVec`.

**Literature-linked results**

- *theorem, exact match* — Action of complex conjugation and iterated Lefschetz wedge powers on the adapted Hermitian (p, q)-basis. (4 declarations; Huybrechts 2005; Voisin 2002; Wells 2007)

**Sources**: [Huybrechts 2005](https://doi.org/10.1007/b137952), *Complex Geometry*; [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*; [Wells 2007](https://doi.org/10.1007/978-0-387-73892-5), *Differential Analysis on Complex Manifolds*


### Linear Hard Lefschetz Isomorphism, Primitive Decomposition, and Kähler Hodge Star

`PaperLib.Geometry.Kahler.LinearHodge.HardLefschetz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Kahler/LinearHodge/HardLefschetz.lean) · 51 public theorems · 13 definitions · 1,111 lines

Builds on `KahlerBidegree` and `LefschetzCommutator` to establish the linear Hard Lefschetz theorem, orthogonal primitive decomposition, and canonical Kähler Hodge star pairing on a finite-dimensional Kähler vector space `(V, g, ω, J)` of complex dimension `n = K.complexDim`:

1. **Iterated Lefschetz powers and primitive subspaces**: defines `lefschetzPow` (`L^r : ⋀^k → ⋀^{k + 2r}`), its adjoint `lambdaPow` (`Λ^r`), the primitive subspace `primitiveSubspace K k = ker Λ_k`, primitive `(p, q)`-subspaces `primitiveBidegreeSubspace`, and the Lefschetz summands `lefschetzImageSubspace K k r = L^r P^{k - 2r}`.
2. **Hard Lefschetz isomorphism and orthogonal primitive decomposition (`hardLefschetz_primitiveDecomposition`)**: proves the `𝔰𝔩_2` power commutator `[Λ, L^{r+1}]`, norm identity on primitive forms, vanishing of `P^k` for `k > n`, kernel characterization `P^k = ker L^{n - k + 1}` for `k ≤ n`, bijectivity `hardLefschetzEquiv : ⋀^k ≃ₗ[ℂ] ⋀^{2n - k}`, and the orthogonal internal direct-sum decomposition `⋀^k = ⨁_{r ≤ k/2} L^r P^{k - 2r}`.
3. **Canonical Kähler orientation, Hodge star, and wedge pairing**: defines `kahlerOrientation`, complex/conjugate Hodge star operators `kahlerHodgeStar` and `kahlerBarHodgeStar`, and the Kähler wedge pairing `kahlerWedgePairing`, proving positive orientation of adapted orthonormal bases, conjugation compatibility, and graded/Lefschetz pairing symmetries.

**Main declarations**

- `Geometry.Kahler.LinearHodge.exteriorComplexCast`, `realLefschetzPow`, `lefschetzPow`, `lambdaPow`, `primitiveSubspace`, `primitiveBidegreeSubspace`, `lefschetzImageSubspace`: degree casts, iterated Lefschetz powers, primitive subspaces, and Lefschetz summands.
- `Geometry.Kahler.LinearHodge.hardLefschetzEquiv`, `hardLefschetz_primitiveDecomposition`: Hard Lefschetz isomorphism and orthogonal primitive decomposition.
- `Geometry.Kahler.LinearHodge.kahlerConj`, `kahlerOrientation`, `kahlerHodgeStar`, `kahlerBarHodgeStar`, `kahlerWedgePairing`: coefficient conjugation, canonical Kähler orientation, Hodge stars, and wedge pairing.

**Literature-linked results**

- *theorem, exact match* — Iterated Lefschetz powers, primitive subspaces, linear Hard Lefschetz isomorphism, primitive decomposition, and Kähler Hodge star. (51 declarations; Huybrechts 2005; Voisin 2002; Griffiths & Harris 1994; Moroianu 2007)

**Sources**: [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*; [Huybrechts 2005](https://doi.org/10.1007/b137952), *Complex Geometry*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Moroianu 2007](https://doi.org/10.1017/cbo9780511618666), *Lectures on Kähler Geometry*


### Adapted Hermitian Exterior Basis on Kähler Vector Spaces

`PaperLib.Geometry.Kahler.LinearHodge.HermitianAdaptedBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Kahler/LinearHodge/HermitianAdaptedBasis.lean) · 33 public theorems · 17 definitions · 1,437 lines

Constructs the `(1, 0)`- and `(0, 1)`-adapted unitary frame and the induced orthonormal basis of `ExteriorComplexSpace V k` associated with a `J`-adapted orthonormal basis `b` of a Kähler vector space `(V, g, ω, J)`:

1. **Unitary frame and exterior basis (`adaptedComplexVec`, `adaptedExteriorVec`)**: defines `f_{2a} = (b_{2a} - i b_{2a+1}) / √2` (of type `(1, 0)`) and `f_{2a+1} = (b_{2a} + i b_{2a+1}) / √2` (of type `(0, 1)`), and proves that their wedge products `adaptedExteriorVec K b s hs` form an orthonormal basis of `ExteriorComplexSpace V k` adapted to `bidegreeSubspace K k p q`.
2. **Wedge pairing and bidegree vanishing (`kahlerWedgePairing_adaptedExteriorVec`, `kahlerWedgePairing_eq_zero_of_bidegree`)**: computes `kahlerWedgePairing` on `adaptedExteriorVec` via the inversion count `adaptedFinsetInv` and proves that the wedge pairing vanishes unless total bidegree `(p + p', q + q') = (dim_ℂ V, dim_ℂ V)`.

**Main declarations**

- `Geometry.Kahler.LinearHodge.kahlerWedgePairing_exteriorComplexCast_right`, `kahlerWedgePairing_exteriorComplexCast_left`, `exteriorComplexCast_mem_bidegreeSubspace_iff`, `exteriorComplexCast_mem_primitiveSubspace_iff`, `baseChange_exteriorComplexSpace_injective`: degree-cast invariance and base-change injectivity.
- `Geometry.Kahler.LinearHodge.adaptedSwapParity`, `adaptedBothSet`, `adaptedEvenOnly`, `adaptedOddOnly`, `adaptedNoneSet`: parity-swapping involution and adapted index partitions.
- `Geometry.Kahler.LinearHodge.adaptedComplexVec`, `adaptedExteriorAlg`, `adaptedExteriorVec`, `adaptedExteriorVec_congr`, `inner_adaptedExteriorVec_eq_ite`, `span_adaptedExteriorVec_eq_top`, `adaptedExteriorVec_mem_bidegreeSubspace`, `expansion_adaptedExteriorVec`: orthonormal adapted `(p, q)`-basis construction and Fourier expansion.
- `Geometry.Kahler.LinearHodge.adaptedFinsetInv`, `kahlerWedgePairing_adaptedExteriorVec`, `kahlerWedgePairing_eq_zero_of_bidegree`: wedge pairing on the adapted basis and `(p + p', q + q') ≠ (n, n)` vanishing.

**Literature-linked results**

- *theorem, close match* — Unitary frame and induced orthonormal exterior (p, q)-basis associated with a J-adapted orthonormal basis. (33 declarations; Huybrechts 2005; Wells 2007; Ballmann 2006)

**Sources**: [Huybrechts 2005](https://doi.org/10.1007/b137952), *Complex Geometry*; [Wells 2007](https://doi.org/10.1007/978-0-387-73892-5), *Differential Analysis on Complex Manifolds*; [Ballmann 2006](https://doi.org/10.4171/025), *Lectures on Kähler Manifolds*


### The Linear Hodge–Riemann Bilinear Relations

`PaperLib.Geometry.Kahler.LinearHodge.HermitianLefschetzSl2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Kahler/LinearHodge/HermitianLefschetzSl2.lean) · 8 public theorems · 1 definitions · 647 lines

This module establishes the linear Hodge–Riemann bilinear relations on a finite-dimensional Kähler vector space `(V, g, ω, J)`, building on Weil's Hodge star identity (`WeilIdentity`), the Hard Lefschetz decomposition (`HardLefschetz`), and the bidegree decomposition (`KahlerBidegree`).

**Main definitions**

- `PaperLib.Geometry.Kahler.LinearHodge.hodgeRiemannPairing`: the Hermitian Hodge–Riemann pairing `Q_K` on `ExteriorComplexSpace V k` for `k ≤ K.complexDim`.

**Main results**

- `PaperLib.Geometry.Kahler.LinearHodge.hodgeRiemannPairing_def`: explicit evaluation formula for `hodgeRiemannPairing`.
- `PaperLib.Geometry.Kahler.LinearHodge.hodgeRiemannPairing_bidegree_orthogonal`: orthogonality of distinct bidegree subspaces under `Q_K`.
- `PaperLib.Geometry.Kahler.LinearHodge.hodgeRiemannPairing_conj_symm`: conjugate (Hermitian) symmetry of `Q_K`.
- `PaperLib.Geometry.Kahler.LinearHodge.hodgeRiemannPairing_of_mem_primitive`, `PaperLib.Geometry.Kahler.LinearHodge.hodgeRiemannPairing_self_primitive`: coincidence of `Q_K` with the Hermitian inner product on primitive forms and positivity `Q_K(α, α) = ‖α‖²`.
- `PaperLib.Geometry.Kahler.LinearHodge.hodgeRiemannPairing_lefschetz_orthogonal`: orthogonality of distinct Lefschetz components `L^r P^{k - 2r}`.
- `PaperLib.Geometry.Kahler.LinearHodge.hodgeRiemannPairing_self_lefschetz`: alternating Lefschetz signature `Q_K(L^r γ, L^r γ) = (-1)^r (n - k + 2r)_{2r} ‖γ‖²`.
- `PaperLib.Geometry.Kahler.LinearHodge.hodgeRiemann_bilinear_posDef`: combined statement of the linear Hodge–Riemann bilinear relations.

**Sources**: [Huybrechts 2005](https://doi.org/10.1007/b137952), *Complex Geometry*; [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*


### Compatible Kähler Vector Spaces and Bidegree `(p, q)` Exterior Decomposition

`PaperLib.Geometry.Kahler.LinearHodge.KahlerBidegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Kahler/LinearHodge/KahlerBidegree.lean) · 36 public theorems · 16 definitions · 1,060 lines

Pointwise and linear-algebraic foundations of Kähler geometry on finite-dimensional real inner product spaces:

1. **Compatible Kähler vector spaces (`KahlerVectorSpace`)**: packages a finite-dimensional real inner product space `(V, g)` with an almost complex structure `J` and a symplectic form `ω` satisfying `ω.Compatible J` and `g(u, v) = ω(u, J v)`, together with its induced complex structure `J.complexModule`, Hermitian inner product `h(u, v) = g(u, v) + i ω(u, v)`, Kähler bivector `ω_Biv ∈ ⋀² V`, and Kähler `2`-form.
2. **Unitary two-out-of-three compatibility (`hermitian_symplectic_complex_twoOfThree`)**: establishes the pairwise compatibility equivalences linking `(g, ω, J)` and reconstructions from any compatible pair `(g, J)`, `(ω, J)`, or `(g, ω)`.
3. **Bidegree `(p, q)` decomposition (`bidegreeDecomposition_exterior`)**: proves the internal direct-sum decomposition `ℂ ⊗[ℝ] ⋀^k V = ⨁_{p + q = k} ⋀^{p, q}`, projection idempotence and self-adjointness, Hodge conjugation symmetry `⋀^{p, q} ↔ ⋀^{q, p}`, orthogonality under the induced Hermitian Gram metric, and the dimension formula `dim_ℂ ⋀^{p, q} = binom(n, p) binom(n, q)`.

**Main declarations**

- `Geometry.Kahler.LinearHodge.KahlerVectorSpace`, `KahlerVectorSpace.mkOfMetricJInvariant`, `KahlerVectorSpace.hermitianForm`, `KahlerVectorSpace.kahlerBivector`, `KahlerVectorSpace.kahlerTwoForm`: compatible Kähler triples `(g, ω, J)` and associated forms.
- `Geometry.Kahler.LinearHodge.hermitian_symplectic_complex_twoOfThree`, `twoOfThree_of_symplecticCompatible`, `twoOfThree_of_metricSkewSquareNeg`: two-out-of-three compatibility equivalences and unique reconstructions.
- `Geometry.Kahler.LinearHodge.ExteriorComplexSpace`, `bidegreeSubmodule`, `bidegreeSubspace`, `bidegreeProjection`, `bidegreeSubspace_orthogonal`, `bidegreeDecomposition_exterior`: complexified exterior bidegree spaces, projections, and direct-sum decomposition.

**Literature-linked results**

- *theorem, exact match* — Compatible Kähler vector spaces, induced Hermitian inner products, complexified exterior powers, and (p, q)-bidegree projections. (36 declarations; Huybrechts 2005; Voisin 2002; Ballmann 2006)

**Sources**: [Huybrechts 2005](https://doi.org/10.1007/b137952), *Complex Geometry*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*; [Ballmann 2006](https://doi.org/10.4171/025), *Lectures on Kähler Manifolds*


### Lefschetz Operators and the $\mathfrak{sl}_2$-Commutation Relations

`PaperLib.Geometry.Kahler.LinearHodge.LefschetzCommutator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Kahler/LinearHodge/LefschetzCommutator.lean) · 24 public theorems · 10 definitions · 1,017 lines

Constructs the degree-wise and global Lefschetz wedge operator `L = ω ∧ ·`, its Hermitian metric adjoint `Λ = L*`, and the degree-counting Cartan operator `H = (k - n) · id` on `TotalExteriorSpace K = ⨁_{k=0}^{2n} (ℂ ⊗[ℝ] ⋀^k V)`, proves bidegree shifts `(p, q) ↦ (p ± 1, q ± 1)`, and establishes the exact `𝔰𝔩_2(ℂ)` commutation relations `[L, Λ] = H`, `[H, L] = 2 L`, `[H, Λ] = -2 Λ`, and `IsSl2Triple H L Λ` (for `0 < dim_ℂ V`).

**Main declarations**

- `Geometry.Kahler.LinearHodge.TotalExteriorSpace`, `realLefschetzMap`, `lefschetzMap`, `lambdaMap`, `lefschetzL`, `lefschetzLambda`, `lefschetzH`: degree-wise and global Lefschetz, dual Lefschetz, and Cartan degree-counting operators.
- `Geometry.Kahler.LinearHodge.lefschetzMap_mem_bidegreeSubspace`, `lambdaMap_mem_bidegreeSubspace`: `(±1, ±1)` bidegree shifts.
- `Geometry.Kahler.LinearHodge.lefschetzL_comp_lefschetzLambda_sub`, `lefschetzH_comp_lefschetzL_sub`, `lefschetzH_comp_lefschetzLambda_sub`, `isSelfAdjoint_lefschetzH`, `lefschetzOperators_sl2_commutation`: the exact `𝔰𝔩_2(ℂ)` commutation relations and `IsSl2Triple` realization.

**Literature-linked results**

- *theorem, exact match* — Lefschetz operators L, Λ, and H on the total complexified exterior algebra, bidegree shifts, and exact sl₂(C) commutation relations. (24 declarations; Huybrechts 2005; Voisin 2002; Wells 2007; Moroianu 2007)

**Sources**: [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*; [Wells 2007](https://doi.org/10.1007/978-0-387-73892-5), *Differential Analysis on Complex Manifolds*; [Huybrechts 2005](https://doi.org/10.1007/b137952), *Complex Geometry*; [Moroianu 2007](https://doi.org/10.1017/cbo9780511618666), *Lectures on Kähler Geometry*


### The Weil Operator and Weil's Hodge Star Identity

`PaperLib.Geometry.Kahler.LinearHodge.WeilIdentity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Kahler/LinearHodge/WeilIdentity.lean) · 10 public theorems · 2 definitions · 1,464 lines

Builds on `AdaptedLefschetzAction`, `HermitianAdaptedBasis`, and `HardLefschetz` to establish the Weil operator and Weil's Hodge star identity on a finite-dimensional Kähler vector space `(V, g, ω, J)`.

**Main declarations**

- `Geometry.Kahler.LinearHodge.weilOperator`, `weilOperator_def`, `weilOperator_apply_of_mem`, `weilOperator_kahlerConj`, `weilOperator_lefschetzPow`, `bidegreeProjection_mem_primitiveSubspace`, `weilOperator_mem_primitiveSubspace`: Weil operator `C_K = ∑ p, i^{p - q} π^{p, q}`, conjugation/Lefschetz equivariance, and primitivity preservation.
- `Geometry.Kahler.LinearHodge.weil_hodgeStar_primitive`, `weil_hodgeStar_primitive_eq_weilOperator`, `weil_barHodgeStar_primitive`: Weil's Hodge star identity on primitive `(p, q)`-forms and operator forms on `P^k`.
- `Geometry.Kahler.LinearHodge.stdKahlerVectorSpace_weil_witness`: non-degenerate witness on `stdKahlerVectorSpace 2` (`ℝ⁴`).

**Literature-linked results**

- *theorem, exact match* — Definition of the Weil operator and proof of Weil's Hodge star identity on primitive (p, q)-forms. (10 declarations; Huybrechts 2005; Voisin 2002; Griffiths & Harris 1994)

**Sources**: [Huybrechts 2005](https://doi.org/10.1007/b137952), *Complex Geometry*; [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*


### Wirtinger Calibration Inequality and Complex Plane Rigidity

`PaperLib.Geometry.Kahler.LinearHodge.WirtingerCalibration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Kahler/LinearHodge/WirtingerCalibration.lean) · 34 public theorems · 6 definitions · 1,375 lines

Pointwise calibration theory for normalized exterior powers of the Kähler form on a finite-dimensional Kähler vector space `(V, g, ω, J)`:

1. **Normalized Kähler exterior powers (`kahlerPowerBivector`, `kahlerPowerForm`)**: defines `ω^[m] := ω^{∧ m} / m! ∈ ⋀[ℝ]^(2 * m) V` and the associated continuous alternating `2m`-form, together with its explicit expansion on any adapted orthonormal basis and its Hilbert–Schmidt norm `‖ω^[m]‖² = binom(dim_ℂ V, m)`.
2. **Sharp Wirtinger inequality and comass (`wirtinger_inequality`, `wirtinger_comass_eq_one`)**: proves `|⟨ω^[m], v₁ ∧ ⋯ ∧ v_{2m}⟩| ≤ ‖v₁ ∧ ⋯ ∧ v_{2m}‖` for all `2m`-tuples of vectors, deducing comass `‖ω^[m]‖ ≤ 1` in all degrees and `‖ω^[m]‖ = 1` for `m ≤ dim_ℂ V`.
3. **Wirtinger equality characterization (`wirtinger_equality_iff_complex`)**: proves that a nonzero simple `2m`-vector `v₁ ∧ ⋯ ∧ v_{2m}` saturates the Wirtinger inequality if and only if its spanned `2m`-plane is `J`-invariant (a complex `m`-plane).
4. **Canonical standard Kähler witness (`stdKahlerVectorSpace`, `stdKahlerVectorSpace_wirtinger_witness`)**: constructs the standard Kähler structure on `EuclideanSpace ℝ (Fin (2 * n))` via `TauCeti.complexEuclideanRealLinearIsometryEquiv` and exhibits both a calibrated complex `2`-plane and a non-calibrated Lagrangian `2`-plane in `ℝ⁴`.

**Main declarations**

- `Geometry.Kahler.LinearHodge.kahlerPowerBivector`, `kahlerPowerForm`, `kahlerPowerBivector_eq_sum_adapted`, `norm_sq_kahlerPowerBivector`: normalized exterior powers of the Kähler form and their Hilbert–Schmidt norms.
- `Geometry.Kahler.LinearHodge.wirtinger_inequality`, `wirtinger_comass_le_one`, `wirtinger_comass_eq_one`, `wirtinger_equality_iff_complex`: Wirtinger inequality, exact comass `1`, and complex-plane rigidity.
- `Geometry.Kahler.LinearHodge.stdKahlerVectorSpace`, `stdKahlerVectorSpace_wirtinger_witness`: canonical `ℝ^{2n}` Kähler witness.

**Literature-linked results**

- *theorem, exact match* — Normalized Kähler power forms ω^[m], Wirtinger calibration inequality, and equality characterization by complex subspaces. (34 declarations; Wirtinger 1936; Harvey & Lawson 1982; Federer 1996)

**Sources**: [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Huybrechts 2005](https://doi.org/10.1007/b137952), *Complex Geometry*; [Wirtinger 1936](https://doi.org/10.1007/bf01699328), *Eine Determinantenidentität und ihre Anwendung auf analytische Gebilde in euklidischer und Hermitescher Maßbestimmung*; [Harvey & Lawson 1982](https://doi.org/10.1007/bf02392726), *Calibrated geometries*


### Oriented Affine Lines in Euclidean 3-Space

`PaperLib.Geometry.Kahler.OrientedLines.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Kahler/OrientedLines/Basic.lean) · 81 public theorems · 18 definitions · 1,282 lines

Flags: 1 formalization caveat

Differential-geometric infrastructure for the space $\mathbb{L} \cong TS^2$ of oriented affine lines in Euclidean $3$-space $\mathbb{R}^3$, equipped with its canonical Guilfoyle–Klingenberg neutral Kähler structure $(\mathbb{G}, \mathbb{J}, \omega)$ invariant under the Euclidean rigid-motion group $SE(3)$.

**Main definitions**

- `PaperLib.Geometry.OrientedLines.OrientedLine3`: canonical global carrier for oriented affine lines in $\mathbb{R}^3$ as pairs `(direction, basePoint)` in $TS^2$.
- `PaperLib.Geometry.OrientedLines.OrientedLine3.pointAt`, `PaperLib.Geometry.OrientedLines.OrientedLine3.lineSet`, `PaperLib.Geometry.OrientedLines.OrientedLine3.reverse`, `PaperLib.Geometry.OrientedLines.OrientedLine3.ofPointDirection`, `PaperLib.Geometry.OrientedLines.OrientedLine3.translate`, `PaperLib.Geometry.OrientedLines.OrientedLine3.zAxis`: affine parametrization $r \mapsto p + r u$, underlying line set, orientation reversal, point-direction constructor, translation, and the $x^3$-axis.
- `PaperLib.Geometry.OrientedLines.OrientedLine3.ofHolomorphicCoords`, `PaperLib.Geometry.OrientedLines.OrientedLine3.toHolomorphicCoords`: stereographic holomorphic coordinate chart $(\xi, \eta) \in \mathbb{C} \times \mathbb{C}$.
- `PaperLib.Geometry.OrientedLines.OrientedLine3.complexStruct`, `PaperLib.Geometry.OrientedLines.OrientedLine3.neutralMetric`, `PaperLib.Geometry.OrientedLines.OrientedLine3.symplecticForm`, `PaperLib.Geometry.OrientedLines.OrientedLine3.stdNeutralFrame`, `PaperLib.Geometry.OrientedLines.OrientedLine3.rotX3Coords`, `PaperLib.Geometry.OrientedLines.OrientedLine3.rotX3`: neutral Kähler structure $(\mathbb{G}, \mathbb{J}, \omega)$, signature $(2, 2)$ frame, and $x^3$-rotational symmetry.

**Main results**

- `PaperLib.Geometry.OrientedLines.OrientedLine3.norm_sq_pointAt`, `PaperLib.Geometry.OrientedLines.OrientedLine3.norm_pointAt_eq_norm_basePoint_iff`: Pythagorean norm-squared identity and unique closest-point property at $r = 0$.
- `PaperLib.Geometry.OrientedLines.OrientedLine3.toHolomorphicCoords_ofHolomorphicCoords`, `PaperLib.Geometry.OrientedLines.OrientedLine3.ofHolomorphicCoords_toHolomorphicCoords`, `PaperLib.Geometry.OrientedLines.OrientedLine3.norm_sq_basePoint_ofHolomorphicCoords`: mutual inverse identities away from the south pole and $\|p(\xi, \eta)\|^2 = 4|\eta|^2/(1 + |\xi|^2)^2$.
- `PaperLib.Geometry.OrientedLines.OrientedLine3.neutralMetric_complexStruct`, `PaperLib.Geometry.OrientedLines.OrientedLine3.symplecticForm_comm`, `PaperLib.Geometry.OrientedLines.OrientedLine3.neutralMetric_stdNeutralFrame`, `PaperLib.Geometry.OrientedLines.OrientedLine3.neutralMetric_rotX3Coords`, `PaperLib.Geometry.OrientedLines.OrientedLine3.symplecticForm_rotX3Coords`, `PaperLib.Geometry.OrientedLines.OrientedLine3.norm_sq_basePoint_rotX3Coords`: neutral Kähler compatibility, signature $(2, 2)$ pseudo-orthonormal frame, and $x^3$-rotational invariance.

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Duggal & Bejancu 1996](https://doi.org/10.1007/978-94-017-2089-2), *Lightlike Submanifolds of Semi-Riemannian Manifolds and Applications*; [Guilfoyle & Klingenberg 2005](https://doi.org/10.1112/s0024610705006605), *An Indefinite Kähler Metric on the Space of Oriented Lines*; [Hitchin 1982](https://doi.org/10.1007/bf01208717), *Monopoles and geodesics*


### Graphical Line Congruences in Neutral Kähler Space

`PaperLib.Geometry.Kahler.OrientedLines.Congruences` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Kahler/OrientedLines/Congruences.lean) · 54 public theorems · 19 definitions · 1,458 lines

Flags: 5 formalization caveats

Differential-geometric theory of graphical line congruences $\eta = F(\xi, \bar{\xi})$ in the stereographic chart $\mathbb{L}_+ \cong \mathbb{C} \times \mathbb{C}$ of the space $\mathbb{L} \cong TS^2$ of oriented affine lines in $\mathbb{R}^3$ equipped with the Guilfoyle–Klingenberg neutral Kähler structure $(\mathbb{G}, \mathbb{J}, \omega)$.

**Main definitions**

- `PaperLib.Geometry.OrientedLines.wirtingerDeriv`, `PaperLib.Geometry.OrientedLines.wirtingerConjDeriv`: Wirtinger derivatives $\partial F$ and $\bar{\partial} F$.
- `PaperLib.Geometry.OrientedLines.lineCongruenceShear`, `PaperLib.Geometry.OrientedLines.lineCongruenceRho`, `PaperLib.Geometry.OrientedLines.lineCongruenceDivergence`, `PaperLib.Geometry.OrientedLines.lineCongruenceTwist`, `PaperLib.Geometry.OrientedLines.IsLagrangianLineCongruenceAt`, `PaperLib.Geometry.OrientedLines.IsHolomorphicLineCongruenceAt`, `PaperLib.Geometry.OrientedLines.IsDefiniteLineCongruenceAt`: complex shear $\sigma$, complex slope $\rho = \varepsilon + i\lambda$, and pointwise causal/holomorphic conditions.
- `PaperLib.Geometry.OrientedLines.lineCongruenceTangent`, `PaperLib.Geometry.OrientedLines.lineCongruenceInducedMetric`, `PaperLib.Geometry.OrientedLines.conformalFactorU`, `PaperLib.Geometry.OrientedLines.lineCongruenceMeanCurvXi`: induced metric $g = \iota_F^* \mathbb{G}$, conformal factor $u(\xi)$, and normal mean curvature component $H^\xi$.
- `PaperLib.Geometry.OrientedLines.rotSymmLineCongruence`, `PaperLib.Geometry.OrientedLines.purelyTwistingProfile`, `PaperLib.Geometry.OrientedLines.purelyTwistingLineCongruence`, `PaperLib.Geometry.OrientedLines.purelyTwistingTwist`, `PaperLib.Geometry.OrientedLines.purelyTwistingShear`, `PaperLib.Geometry.OrientedLines.rotSymmGraphFn`: rotationally symmetric and purely twisting graphical congruences.

**Main results**

- `PaperLib.Geometry.OrientedLines.lineCongruenceInducedMetric_eq`, `PaperLib.Geometry.OrientedLines.lineCongruenceMeanCurvXi_eq_zero_of_eventually_holomorphic`: coordinate formula and causal signature of $g = \iota_F^* \mathbb{G}$, and maximality ($H^\xi = 0$) of non-degenerate holomorphic congruences.
- `PaperLib.Geometry.OrientedLines.maximal_purelyTwisting_iff`, `PaperLib.Geometry.OrientedLines.holomorphic_purelyTwisting_iff`: classification of stationary maximal and holomorphic purely twisting graphical line congruences on open colatitude intervals.

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Duggal & Bejancu 1996](https://doi.org/10.1007/978-94-017-2089-2), *Lightlike Submanifolds of Semi-Riemannian Manifolds and Applications*; [Guilfoyle & Klingenberg 2005](https://doi.org/10.1112/s0024610705006605), *An Indefinite Kähler Metric on the Space of Oriented Lines*; [Guilfoyle & Klingenberg 2004](https://doi.org/10.3318/pria.2004.104.2.199), *Generalised Surfaces in R3*; [Hitchin 1982](https://doi.org/10.1007/bf01208717), *Monopoles and geodesics*


### Kähler Submanifold Foundations and Complex Space Forms

`PaperLib.Geometry.Kahler.Submanifold.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Kahler/Submanifold/Basic.lean) · 41 public theorems · 3 definitions · 1,402 lines

Foundational real-manifold theory for pseudoholomorphic (holomorphic) isometric immersions into Kähler manifolds and complex space forms `(N, h, J_N)` of constant holomorphic sectional curvature `c`, together with Kähler immersions into flat `ℂ` / `ℂⁿ` and normalized Fubini–Study complex projective space `(ℙ ℂ (Fin (d + 1) → ℂ), (2 / c) • g_FS)`:

1. **Kähler immersions and second fundamental form identities**: `PaperLib.KahlerSubmanifold.IsKahlerImmersion` (`IsIsometricImmersion I_M I_N ∞ φ` and `IsPseudoholomorphic J_M J_N φ`), tangential and normal `J_N`-invariance of `dφ_x(T_x M)` and `(dφ_x(T_x M))ᗮ`, complex bilinearity of the second fundamental form (`II(J u, v) = J(II(u, v))`, `II(u, J v) = J(II(u, v))`, `II(J u, J v) = -II(u, v)`), minimality (`tensionField = 0`, `meanCurvatureVector = 0`, `IsHarmonicMap`), and `J`-anticommutation of the shape operator (`A_ξ ∘ J_M = -J_M ∘ A_ξ` and `tr(A_ξ) = 0`).
2. **Complex space forms and curvature identities**: `PaperLib.KahlerSubmanifold.IsComplexSpaceForm` (`J_N.IsKahlerStructure` and `R^N(X, Y) Z = kahlerModelCurvatureTensor c (J_N.almostComplexStructureAt y) X Y Z`), algebraic Kähler polarization equivalence with constant holomorphic sectional curvature `c`, preservation under positive constant rescaling and pseudoholomorphic local Riemannian isometries, tangential closure of `R^N(dφ u, dφ v) dφ w` (so the Codazzi normal term vanishes), and the Kähler Gauss, Ricci–Gauss, and scalar-curvature identities: `Ric^M(u, v) = ((n + 1) / 2) * c * ⟪u, v⟫ - ∑_i ⟪II(u, e_i), II(v, e_i)⟫` and `Scal^M(x) = n * (n + 1) * c - ∑_{i, j} ‖II(e_i, e_j)‖²`.
3. **Canonical Kähler ambient space-form witnesses**: flat `ℂ` (`c = 0`), Fubini–Study complex projective space `ℙ ℂ (Fin (d + 1) → ℂ)` (`c = 2`), rescaled Fubini–Study projective space `(ℙ ℂ (Fin (d + 1) → ℂ), (2 / c) • g_FS)` (`c > 0`), and identity/non-vacuity Kähler immersion witnesses.

**Main declarations**

- `PaperLib.KahlerSubmanifold.IsKahlerImmersion`, `PaperLib.KahlerSubmanifold.isKahlerImmersion_iff`, `PaperLib.KahlerSubmanifold.isKahlerImmersion_id`, `PaperLib.KahlerSubmanifold.IsKahlerImmersion.isKahlerStructure`, `PaperLib.KahlerSubmanifold.IsKahlerImmersion.manifoldSecondFundamentalForm_apply_left`, `PaperLib.KahlerSubmanifold.IsKahlerImmersion.manifoldSecondFundamentalForm_apply_right`, `PaperLib.KahlerSubmanifold.IsKahlerImmersion.manifoldSecondFundamentalForm_apply_apply`, `PaperLib.KahlerSubmanifold.IsKahlerImmersion.tensionField_eq_zero`, `PaperLib.KahlerSubmanifold.IsKahlerImmersion.meanCurvatureVector_eq_zero`, `PaperLib.KahlerSubmanifold.IsKahlerImmersion.isHarmonicMap`, `PaperLib.KahlerSubmanifold.IsKahlerImmersion.immersionShapeOperator_apply_J`, `PaperLib.KahlerSubmanifold.IsKahlerImmersion.immersionShapeOperator_J_left`, `PaperLib.KahlerSubmanifold.IsKahlerImmersion.trace_immersionShapeOperator_eq_zero`.
- `PaperLib.KahlerSubmanifold.kahler_curvature_eq_zero_of_holomorphic_eq_zero`, `PaperLib.KahlerSubmanifold.IsComplexSpaceForm`, `PaperLib.KahlerSubmanifold.isComplexSpaceForm_iff`, `PaperLib.KahlerSubmanifold.isComplexSpaceForm_iff_holomorphicSectionalCurvature`, `PaperLib.KahlerSubmanifold.IsComplexSpaceForm.curvatureTensor_eq`, `PaperLib.KahlerSubmanifold.IsComplexSpaceForm.holomorphicSectionalCurvature_eq`, `PaperLib.KahlerSubmanifold.IsComplexSpaceForm.ricciTensor_eq`, `PaperLib.KahlerSubmanifold.IsComplexSpaceForm.scalarCurvature_eq`, `PaperLib.KahlerSubmanifold.isComplexSpaceForm_rescale_const`, `PaperLib.KahlerSubmanifold.IsComplexSpaceForm.of_isLocalRiemannianIsometry`, `PaperLib.KahlerSubmanifold.IsKahlerImmersion.curvatureTensor_mfderiv_eq_of_isComplexSpaceForm`, `PaperLib.KahlerSubmanifold.IsKahlerImmersion.curvatureTensor_mem_range_of_isComplexSpaceForm`, `PaperLib.KahlerSubmanifold.IsKahlerImmersion.codazzi_eq_of_isComplexSpaceForm`, `PaperLib.KahlerSubmanifold.IsKahlerImmersion.inner_curvatureTensor_eq_kahlerModel_add_sff`, `PaperLib.KahlerSubmanifold.IsKahlerImmersion. inner_curvatureTensor_apply_J_eq_sub_two_norm_sq_sff`, `PaperLib.KahlerSubmanifold.IsKahlerImmersion. holomorphicSectionalCurvature_eq_sub_two_norm_sq_sff`, `PaperLib.KahlerSubmanifold.IsKahlerImmersion.ricciTensor_eq_sub_sum_inner_sff`, `PaperLib.KahlerSubmanifold.IsKahlerImmersion.scalarCurvature_eq_sub_sum_norm_sq_sff`.
- `PaperLib.KahlerSubmanifold.isComplexSpaceForm_complex_zero`, `PaperLib.KahlerSubmanifold.isComplexSpaceForm_fubiniStudy_two`, `PaperLib.KahlerSubmanifold.isComplexSpaceForm_fubiniStudy_rescale`, `PaperLib.KahlerSubmanifold.isKahlerImmersion_complex_id`, `PaperLib.KahlerSubmanifold.isKahlerImmersion_fubiniStudy_id`.

**Literature-linked results**

- *theorem, exact match* — Holomorphic isometric immersions into Kähler manifolds and complex space forms of constant holomorphic sectional curvature. (41 declarations; Ogiue 1974; Yano & Kon 1985; Cecil & Ryan 2015)

**Sources**: [Cecil & Ryan 2015](https://doi.org/10.1007/978-1-4939-3246-7), *Geometry of Hypersurfaces*; [Yano & Kon 1985](https://doi.org/10.1142/0067), *Structures on Manifolds*; [Ogiue 1974](https://doi.org/10.1016/0001-8708(74)90066-8), *Differential geometry of Kaehler submanifolds*


### Nonexistence of Einstein Real Hypersurfaces in Nonflat Complex Space Forms

`PaperLib.Geometry.Kahler.Submanifold.EinsteinHypersurface` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Kahler/Submanifold/EinsteinHypersurface.lean) · 2 public theorems · 0 definitions · 1,257 lines

Proof of the classical theorem of Cecil–Ryan (and Kon / Ryan): any open nonempty region of a `C^∞` codimension-one isometric immersion `φ : Mⁿ → Nⁿ⁺¹` of dimension `n ≥ 3` into a nonflat complex space form `(N, J_N, c)` (`c ≠ 0`) cannot be Einstein.

**Main declarations**

- `PaperLib.KahlerSubmanifold.not_forall_mem_isEinsteinAt_of_isComplexSpaceForm_hypersurface`: local non-Einstein theorem on any nonempty open subset of a codimension-one isometric immersion of dimension `≥ 3` into a complex space form with `c ≠ 0`.
- `PaperLib.KahlerSubmanifold.not_isEinstein_of_isComplexSpaceForm_hypersurface`: global non-Einstein theorem (`¬ IsEinstein`) for nonempty hypersurfaces of dimension `≥ 3` in a nonflat complex space form.

**Literature-linked results**

- *theorem, exact match* — Cecil-Ryan / Kon / Ryan nonexistence theorem for Einstein real hypersurfaces of dimension at least three in nonflat complex space forms. (2 declarations; Cecil & Ryan 1982; Kon 1979; Ryan 1969; Cecil & Ryan 2015)

**Sources**: [Cecil & Ryan 2015](https://doi.org/10.1007/978-1-4939-3246-7), *Geometry of Hypersurfaces*; [Yano & Kon 1985](https://doi.org/10.1142/0067), *Structures on Manifolds*; [Cecil & Ryan 1982](https://doi.org/10.1090/s0002-9947-1982-0637703-3), *Focal sets and real hypersurfaces in complex projective space*; [Kon 1979](https://doi.org/10.4310/jdg/1214435100), *Pseudo-Einstein real hypersurfaces in complex space forms*; [Ryan 1969](https://doi.org/10.2748/tmj/1178242949), *Homogeneity and some curvature conditions for hypersurfaces*


### Pointwise Spectral Algebra of Einstein Real Hypersurfaces

`PaperLib.Geometry.Kahler.Submanifold.EinsteinHypersurfaceAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Kahler/Submanifold/EinsteinHypersurfaceAlgebra.lean) · 12 public theorems · 1 definitions · 863 lines

Pointwise inner-product linear algebra for the shape operator `A` and tangential Kähler operator `P` of an Einstein real hypersurface in a nonflat complex space form, following Cecil–Ryan, *Geometry of Hypersurfaces* (2015), Theorem 8.69:

1. From the traced Ricci–Einstein and hypersurface Ricci–Gauss equations, `A` satisfies the rank-one perturbed quadratic relation `A² X - m A X + β X + (3c / 4) ⟪X, ξ⟫ ξ = 0`.
2. Commuting with `A` forces the Reeb vector `ξ` to be a principal direction `A ξ = α ξ`, with `α² - m α + β + 3c / 4 = 0`.
3. Combining with the hypersurface Codazzi identity `2 A P A - α (A P + P A) = (c / 2) P` on `ξ^⊥` eliminates one-eigenvalue and asymmetric two-eigenvalue spectra, forcing `dim V = 2p + 1` with `p ≥ 2`, two distinct principal curvatures `λ₁ < λ₂` on `ξ^⊥` of equal multiplicity `p`, `P(E_{λ₁}) = E_{λ₂}`, `α = (1 - p)m`, `2β - α m = c / 2`, and `(p - 1)(2p - 1) m² + 2c = 0`.
4. The symmetric `PaperLib.KahlerSubmanifold.shiftedReflection` operator `T = A - ((λ₁ + λ₂) / 2) I + (λ₂ - α) ⟪·, ξ⟫ ξ` is injective and has negative spectral subspace `(Iio 0)` equal to `E_{λ₁}`, isolating smooth eigenspace frames in geometric applications.

**Main declarations**

- `PaperLib.KahlerSubmanifold.shiftedReflection`, `PaperLib.KahlerSubmanifold.shiftedReflection_def`, `PaperLib.KahlerSubmanifold.shiftedReflection_apply`, `PaperLib.KahlerSubmanifold.isSymmetric_shiftedReflection`: the shifted reflection operator separating the `λ₁` eigenspace from `E_{λ₂} ⊕ ℝξ`.
- `PaperLib.KahlerSubmanifold.einsteinHypersurface_reeb_eigenvector`, `PaperLib.KahlerSubmanifold.einsteinHypersurface_reeb_quadratic`, `PaperLib.KahlerSubmanifold.einsteinHypersurface_quad_of_ricci`, `PaperLib.KahlerSubmanifold.einsteinHypersurface_eigenvalue_split`: pointwise principal-curvature splitting and numerical identities for an Einstein hypersurface.
- `PaperLib.KahlerSubmanifold.einsteinHypersurface_shiftedReflection_spectral`, `PaperLib.KahlerSubmanifold.einsteinHypersurface_P_maps_eigenspace`, `PaperLib.KahlerSubmanifold.einsteinHypersurface_eigenspace_finrank_eq`, `PaperLib.KahlerSubmanifold.einsteinHypersurface_mem_eigenspace_of_orth`: spectral separation, `P`-conjugation, equal-multiplicity, and orthogonal characterization.

**Literature-linked results**

- *theorem, exact match* — Rank-one perturbed quadratic identity, Reeb eigenvector property, and spectral splitting for Einstein real hypersurfaces. (12 declarations; Cecil & Ryan 2015; Cecil & Ryan 1982; Niebergall & Ryan 1997)

**Sources**: [Cecil & Ryan 2015](https://doi.org/10.1007/978-1-4939-3246-7), *Geometry of Hypersurfaces*; [Yano & Kon 1985](https://doi.org/10.1142/0067), *Structures on Manifolds*; [Cecil & Ryan 1982](https://doi.org/10.1090/s0002-9947-1982-0637703-3), *Focal sets and real hypersurfaces in complex projective space*; [Niebergall & Ryan 1997](https://doi.org/10.1017/9781009701815.008), *Real Hypersurfaces in Complex Space Forms*


### Extrinsic Ricci Operator, Hessian Endomorphism, and Submanifold Ricci–Gauss Equations

`PaperLib.Geometry.Kahler.Submanifold.ExtrinsicRicci` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Kahler/Submanifold/ExtrinsicRicci.lean) · 30 public theorems · 3 definitions · 1,335 lines

Flags: 2 formalization caveats

Pointwise and bundle-smooth theory for the extrinsic Ricci operator, relative nullity, Hessian endomorphism, and Ricci/scalar Gauss equations of smooth isometric immersions into Kähler manifolds and complex space forms:

1. **Relative nullity and extrinsic Ricci operator**: `PaperLib.KahlerSubmanifold.relativeNullity` (`𝒩_x(h) = {u ∈ T_x M : ∀ v, II(u, v) = 0}`), `PaperLib.KahlerSubmanifold.extrinsicRicciOp` (`Q_h`, characterized by `⟪Q_h X, Y⟫ = n ⟪H, II(X, Y)⟫ - ∑ i, ⟪II(X, e_i), II(Y, e_i)⟫`), basis independence, self-adjointness, `tr Q_h = n² ‖H‖² - ‖h‖²`, minimal nonpositivity, and shape-operator identity `Q_h X = n A_H X - ∑ i, A_{II(X, e_i)} e_i`.
2. **Hessian endomorphism and covariant endomorphism derivative**: `PaperLib.Optimization.RiemannianNewton.mhessianOp` (`S_f X = ∇_X grad f`), self-adjointness, `tr S_f = Δ f`, smoothness, vanishing for constant functions, Ricci identity `R(u, v) grad f = (∇_u S_f) v - (∇_v S_f) u`, and parallel identity for scalar multiples of `id`.
3. **Smoothness of extrinsic invariants and parallel second fundamental form**: `C^∞` smoothness of `meanCurvatureVector`, `secondFundamentalFormNormSq`, and `extrinsicRicciOp`, together with `∇^⊥ II = 0 ⟹ ∇ Q_h = 0`.
4. **Ricci–Gauss and scalar–Gauss identities in complex space forms**: `Ric(X, Y) = (c / 4)((n - 1) ⟪X, Y⟫ - 3 ⟪P² X, Y⟫) + ⟪Q_h X, Y⟫` and `Scal = c n (n - 1) / 4 + (3c / 4) ‖P‖² + n² ‖H‖² - ‖h‖²` for every smooth isometric immersion into a complex space form `(N, J_N, c)`.

**Main declarations**

- `PaperLib.KahlerSubmanifold.relativeNullity`, `PaperLib.KahlerSubmanifold.mem_relativeNullity_iff`, `PaperLib.KahlerSubmanifold.mem_relativeNullity_iff_sum_norm_sq`, `PaperLib.KahlerSubmanifold.notMem_relativeNullity_iff_pos_sum_norm_sq`.
- `PaperLib.KahlerSubmanifold.extrinsicRicciOp`, `PaperLib.KahlerSubmanifold.inner_extrinsicRicciOp_eq_sum`, `PaperLib.KahlerSubmanifold.isSelfAdjoint_extrinsicRicciOp`, `PaperLib.KahlerSubmanifold.trace_extrinsicRicciOp`, `PaperLib.KahlerSubmanifold.inner_extrinsicRicciOp_self_nonpos_of_minimal`, `PaperLib.KahlerSubmanifold.extrinsicRicciOp_eq_shapeOperator`.
- `PaperLib.KahlerSubmanifold.isSelfAdjoint_mhessianOp`, `PaperLib.KahlerSubmanifold.trace_mhessianOp_eq_laplaceBeltrami`, `PaperLib.KahlerSubmanifold.contMDiff_mhessianOp`, `PaperLib.KahlerSubmanifold.mhessianOp_const`, `PaperLib.KahlerSubmanifold.hom_leviCivitaConnection_mhessianOp_eq_secondCovariantDerivative`, `PaperLib.KahlerSubmanifold.curvatureTensor_mgradient_eq_sub_hom_mhessianOp`.
- `PaperLib.KahlerSubmanifold.contMDiff_meanCurvatureVector`, `PaperLib.KahlerSubmanifold.contMDiff_secondFundamentalFormNormSq`, `PaperLib.KahlerSubmanifold.contMDiff_extrinsicRicciOp`, `PaperLib.KahlerSubmanifold. hom_leviCivitaConnection_extrinsicRicciOp_eq_zero_of_covDeriv_sff_eq_zero`.
- `PaperLib.KahlerSubmanifold.ricciTensor_eq_of_isComplexSpaceForm`, `PaperLib.KahlerSubmanifold.scalarCurvature_eq_of_isComplexSpaceForm`.

**Literature-linked results**

- *theorem, close match* — Relative nullity subspace of the second fundamental form of an isometric immersion. (5 declarations; Ogiue 1974; Yano & Kon 1985; Cecil & Ryan 2015)
- *theorem, close match* — Extrinsic Ricci operator, self-adjointness, trace identities, and submanifold Ricci and scalar Gauss equations. (25 declarations; Ogiue 1974; Yano & Kon 1985; Cecil & Ryan 2015)

**Sources**: [Cecil & Ryan 2015](https://doi.org/10.1007/978-1-4939-3246-7), *Geometry of Hypersurfaces*; [Yano & Kon 1985](https://doi.org/10.1142/0067), *Structures on Manifolds*; [Ogiue 1974](https://doi.org/10.1016/0001-8708(74)90066-8), *Differential geometry of Kaehler submanifolds*


### Real Hypersurfaces in Kähler Manifolds and Complex Space Forms

`PaperLib.Geometry.Kahler.Submanifold.RealHypersurface` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Kahler/Submanifold/RealHypersurface.lean) · 23 public theorems · 1 definitions · 1,115 lines

Foundational pointwise, smooth-local, and Codazzi theory for codimension-one isometric immersions `φ : M → N` (real hypersurfaces) into Kähler manifolds and complex space forms `(N, h, J_N, c)`:

1. **Reeb vector field and almost contact / tangential Kähler identities**: `PaperLib.KahlerSubmanifold.reebVector` (`ξ = -t ν`), unit-length and `dφ_x ξ = -J_N ν` identities, `P ξ = 0`, `P² X = -X + ⟪X, ξ⟫ • ξ`, and `‖P‖²_HS = n - 1` when `finrank ℝ E_N = finrank ℝ E_M + 1`.
2. **Hypersurface extrinsic Ricci, Ricci–Gauss, and scalar–Gauss identities**: `II(u, w) = ⟪A_ν u, w⟫ • ν`, `n • H = (tr A_ν) • ν`, `n² ‖H‖² = (tr A_ν)²`, `‖h‖² = tr(A_ν²)`, `Q_h = (tr A_ν) A_ν - A_ν²`, and the hypersurface Ricci–Gauss / scalar–Gauss identities in a complex space form.
3. **Smooth local unit normal, covariant derivative of `ξ`, and hypersurface Codazzi**: existence of `C^∞` local unit normal fields extending any unit normal vector, smoothness of `ξ` and `A_ν`, vanishing normal derivative `∇^⊥ ν = 0`, Weingarten identity `∇̃_u ν = -dφ(A_ν u)`, `∇_u ξ = P(A_ν u)`, and the complex-space-form Codazzi equation `⟪(∇_X A) Y - (∇_Y A) X, Z⟫ = (c / 4)(⟪X, ξ⟫ ⟪P Y, Z⟫ - ⟪Y, ξ⟫ ⟪P X, Z⟫ - 2 ⟪P X, Y⟫ ⟪Z, ξ⟫)`.

**Main declarations**

- `PaperLib.KahlerSubmanifold.reebVector`, `PaperLib.KahlerSubmanifold.reebVector_def`, `PaperLib.KahlerSubmanifold.reebVector_eq_neg_normalTangentialKahlerOp`, `PaperLib.KahlerSubmanifold.norm_reebVector`, `PaperLib.KahlerSubmanifold.mfderiv_reebVector`, `PaperLib.KahlerSubmanifold.inner_reebVector_eq_inner_normalKahlerOp`, `PaperLib.KahlerSubmanifold.normalKahlerOp_eq_inner_reebVector_smul`, `PaperLib.KahlerSubmanifold.tangentialKahlerOp_reebVector`, `PaperLib.KahlerSubmanifold.tangentialKahlerOp_sq_unitNormal`, `PaperLib.KahlerSubmanifold.tangentialKahlerSqNorm_unitNormal`.
- `PaperLib.KahlerSubmanifold.manifoldSecondFundamentalForm_eq_inner_shapeOperator_smul`, `PaperLib.KahlerSubmanifold.meanCurvatureVector_eq_trace_shapeOperator_smul`, `PaperLib.KahlerSubmanifold.sq_norm_meanCurvatureVector_eq_trace_shapeOperator`, `PaperLib.KahlerSubmanifold.secondFundamentalFormNormSq_eq_trace_shapeOperator_sq`, `PaperLib.KahlerSubmanifold.extrinsicRicciOp_eq_shapeOperator_hypersurface`, `PaperLib.KahlerSubmanifold.ricciTensor_eq_of_isComplexSpaceForm_unitNormal`, `PaperLib.KahlerSubmanifold.scalarCurvature_eq_of_isComplexSpaceForm_unitNormal`.
- `PaperLib.KahlerSubmanifold.exists_contMDiff_unitNormal_around`, `PaperLib.KahlerSubmanifold.contMDiffOn_reebVector`, `PaperLib.KahlerSubmanifold.contMDiffOn_immersionShapeOperator`, `PaperLib.KahlerSubmanifold.normalCovDeriv_unitNormal_eq_zero`, `PaperLib.KahlerSubmanifold.pullbackCovDeriv_unitNormal_eq_neg_mfderiv_shapeOperator`, `PaperLib.KahlerSubmanifold.leviCivitaConnection_reebVector_eq_tangentialKahlerOp_shapeOperator`, `PaperLib.KahlerSubmanifold.inner_hom_shapeOperator_sub_eq_kahlerModelCurvature`.

**Literature-linked results**

- *theorem, exact match* — Reeb vector field, induced almost contact metric structure, shape operator, and Codazzi theory for real hypersurfaces in Kähler manifolds. (23 declarations; Niebergall & Ryan 1997; Blair 2010; Cecil & Ryan 2015; Kon 1979)

**Sources**: [Cecil & Ryan 2015](https://doi.org/10.1007/978-1-4939-3246-7), *Geometry of Hypersurfaces*; [Blair 2010](https://doi.org/10.1007/978-0-8176-4959-3), *Riemannian Geometry of Contact and Symplectic Manifolds*; [Niebergall & Ryan 1997](https://doi.org/10.1017/9781009701815.008), *Real Hypersurfaces in Complex Space Forms*; [Kon 1979](https://doi.org/10.4310/jdg/1214435100), *Pseudo-Einstein real hypersurfaces in complex space forms*


### Tangential and Normal Kähler Operators for Smooth Isometric Immersions

`PaperLib.Geometry.Kahler.Submanifold.TangentialOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Kahler/Submanifold/TangentialOperator.lean) · 46 public theorems · 6 definitions · 892 lines

Pointwise and bundle-smooth theory of the tangential and normal Kähler operators associated with a smooth isometric immersion `φ : M → N` into a Riemannian–Hermitian or Kähler manifold `(N, g, J_N)`:

1. **Tangential and normal Kähler decomposition**: `P_x = (dφ_x)† ∘ J_N ∘ dφ_x`, `F_x = ⊥_x ∘ J_N ∘ dφ_x`, `t_x = (dφ_x)† ∘ J_N ∘ ⊥_x`, and `f_x = ⊥_x ∘ J_N ∘ ⊥_x`, together with their orthogonal decomposition identities, skew-adjointness, adjoint relation `⟪F_x X, ξ⟫ = -⟪X, t_x ξ⟫`, and `P_x² + t_x ∘ F_x = -I`.
2. **Spectral, parity, and smoothness properties of `P`**: self-adjointness and nonpositivity of `P_x²`, eigenvalue range `[0, 1]` for `-P_x²`, Pythagorean relation `‖P_x X‖² + ‖F_x X‖² = ‖X‖²`, `(ker P_x)ᗮ = range P_x`, even dimension of every positive eigenspace `ker(P_x² + μ I)` and even rank of `P_x`, and `C^∞` smoothness of `P`, `P²`, and `‖P‖²_HS`.

**Main declarations**

- `PaperLib.KahlerSubmanifold.tangentialKahlerOp`, `PaperLib.KahlerSubmanifold.normalKahlerOp`, `PaperLib.KahlerSubmanifold.normalTangentialKahlerOp`, `PaperLib.KahlerSubmanifold.normalEndoKahlerOp`, `PaperLib.KahlerSubmanifold.tangentialKahlerSqNorm`: the tangential endomorphism `P_x`, normal bundle map `F_x`, normal-to-tangential map `t_x`, normal endomorphism `f_x`, and squared Hilbert–Schmidt norm `‖P_x‖²`.
- `PaperLib.KahlerSubmanifold.mfderiv_tangentialKahlerOp_add_normalKahlerOp`, `PaperLib.KahlerSubmanifold.J_apply_eq_mfderiv_normalTangential_add_normalEndo`, `PaperLib.KahlerSubmanifold.tangentialKahlerOp_sq_add_normalTangential_normalKahler`: orthogonal decomposition identities and skew-adjointness relations.
- `PaperLib.KahlerSubmanifold.norm_sq_tangentialKahlerOp_add_normalKahlerOp`, `PaperLib.KahlerSubmanifold.eigenvalue_neg_tangentialKahlerOp_sq_mem_Icc`, `PaperLib.KahlerSubmanifold.orthogonal_ker_tangentialKahlerOp`, `PaperLib.KahlerSubmanifold.even_finrank_eigenspace_tangentialKahlerOp_sq`, `PaperLib.KahlerSubmanifold.even_finrank_range_tangentialKahlerOp`, `PaperLib.KahlerSubmanifold.contMDiff_tangentialKahlerOp`, `PaperLib.KahlerSubmanifold.contMDiff_tangentialKahlerOp_sq`, `PaperLib.KahlerSubmanifold.contMDiff_tangentialKahlerSqNorm`: spectral, kernel, parity, and smoothness properties of `P`.

**Literature-linked results**

- *theorem, close match* — Pointwise and bundle-smooth decomposition of the ambient complex structure into tangential and normal Kähler operators. (46 declarations; Yano & Kon 1985; Ogiue 1974; Cecil & Ryan 2015)

**Sources**: [Yano & Kon 1985](https://doi.org/10.1142/0067), *Structures on Manifolds*; [Cecil & Ryan 2015](https://doi.org/10.1007/978-1-4939-3246-7), *Geometry of Hypersurfaces*; [Ogiue 1974](https://doi.org/10.1016/0001-8708(74)90066-8), *Differential geometry of Kaehler submanifolds*


