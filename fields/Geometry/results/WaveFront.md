# Wave Front

Area `PaperLib.Geometry.WaveFront` of DeepMind's PaperLib: 23 modules, 962 public theorems, 221 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdaptedChartExistence` | 8 | Existence of Adapted Coordinates (`WaveFront.AdaptedChartExistence`) |
| `CurveCusp` | 66 | Planar Curve Cusps: Taylor Bridge, Predicates, and Jet Necessity |
| `CuspFiveFour` | 37 | Smooth Classification of Planar $(4, 5)$-Cusps |
| `CuspNormalForm` | 15 | Planar Curve Cusps: Finite-Jet Normal-Form Classifications |
| `CuspidalEdge` | 33 | First-Kind Adapted Wave Fronts and Cuspidal Edges (`WaveFront.CuspidalEdge`) |
| `CuspidalEdgeCurvature` | 29 | Cuspidal-Edge Principal Curvatures and Boundedness (`WaveFront.CuspidalEdgeCurvature`) |
| `CuspidalRecognition` | 4 | Cuspidal-Edge Recognition (`WaveFront.CuspidalRecognition`) (under standard Lean axioms) |
| `D4Singularity` | 41 | Exact $D_4^\pm$ Singularity Recognition on $\mathbb{R}^2$ |
| `Defs` | 115 | Wave Fronts, Adapted Coordinates, and Singularity Criteria (`WaveFront.Defs`) |
| `FiveFourC1` | 9 | $C^1$ Classification of Planar $(4, 5)$-Cusps |
| `FocalSurface` | 71 | Oriented Surface Curvatures, Parallel Fronts, and Focal Sets (`WaveFront.FocalSurface`) |
| `FrontCurvatures` | 27 | Intrinsic Gaussian and Unbounded Principal Curvatures on Wave Fronts |
| `FrontNullFields` | 32 | Extended Null Fields & Intrinsic Non-Degenerate Front Singularities (`FrontNullFields`) |
| `GaussChart` | 39 | Spherical Gauss-Map Charts and Singularity Bridge (`WaveFront.GaussChart`) |
| `IntrinsicInvariants` | 28 | Intrinsic Singular Curves, Lines of Curvature, and Cuspidal-Edge Invariants |
| `LegendreCurve` | 124 | Planar Moving Frames, Within-Set Regular Plane Curves, and Legendre Curves |
| `LegendreCuspCriteria` | 25 | Legendre Curvature Criteria for Planar Cusp Singularities |
| `MovingBase` | 58 | Tangent Moving Bases and Relative Curvatures on Frontals (`WaveFront.MovingBase`) |
| `PlanarCalculus` | 88 | Planar Multivariable Calculus for Wave Fronts and Singularities |
| `PlanarHigherSetup` | 10 | Corank-One Graph Reduction and Higher Planar Jet Normalizations |
| `PlanarRecognition` | 35 | $\mathcal{A}$-Invariance of Planar Jet Criteria and Whitney's Fold Recognition Theorem |
| `PrincipalCurvature` | 33 | Coordinate-Free Principal Curvature, Ridge Invariance, and Diffeomorphism Transport |
| `SecondKind` | 35 | Second-Kind Adapted Wave Fronts (`WaveFront.SecondKind`) |

### Existence of Adapted Coordinates (`WaveFront.AdaptedChartExistence`)

`PaperLib.Geometry.WaveFront.AdaptedChartExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/WaveFront/AdaptedChartExistence.lean) · 8 public theorems · 0 definitions · 1,041 lines

100% proofs (under standard Lean axioms) (using only `propext`, `Classical.choice`, `Quot.sound`) of the existence of positively oriented adapted local coordinate systems for smooth wave fronts `(f, ν) : dom → ℝ³ × S²` at every non-degenerate singular point of the first or second kind:

1. **Monotonicity & non-degeneracy of adapted coordinate systems**:
- `WaveFront.IsFirstKindAdapted.mono`, `WaveFront.IsSecondKindAdapted.mono`,
- `WaveFront.IsFirstKindAdapted.isFirstKindNonDegenerateAt`,
- `WaveFront.IsSecondKindAdapted.isSecondKindNonDegenerateAt`.
2. **Existence of positively oriented adapted coordinate charts**:
- `WaveFront.IsFrontOn.exists_orientedFirstKindAdaptedChart`: around any first-kind non-degenerate singular point `p ∈ dom` of a wave front `(f, ν)` on `dom`, there exist a local smooth diffeomorphism `ψ` (`ψ 0 = p`, `0 < planarJacDet ψ`), an open neighborhood `U` of `0`, and a smooth map `h : ℝ² → ℝ³` such that `IsFirstKindAdapted (f ∘ ψ) (ν ∘ ψ) h U 0`.
- `WaveFront.IsFrontOn.exists_orientedFirstKindAdaptedChart_of_isCuspidalEdgeAt`: specialization when `IsCuspidalEdgeAt f p`.
- `WaveFront.IsFrontOn.exists_stronglyAdaptedSecondKindChart`: around any second-kind non-degenerate singular point `p ∈ dom`, there exist a local smooth diffeomorphism `ψ` (`ψ 0 = p`, `0 < planarJacDet ψ`), an open neighborhood `U` of `0`, `h : ℝ² → ℝ³`, and `ε : ℝ → ℝ` such that `IsStronglyAdaptedSecondKind (f ∘ ψ) (ν ∘ ψ) h ε U 0` (and hence also `IsSecondKindAdapted`).
- `WaveFront.IsFrontOn.exists_stronglyAdaptedSecondKindChart_of_isSwallowtailFrontAt`: specialization when `IsSwallowtailFrontAt f p`.

**Main declarations**

- `WaveFront.IsFirstKindAdapted.mono`, `WaveFront.IsSecondKindAdapted.mono`, `WaveFront.IsFirstKindAdapted.isFirstKindNonDegenerateAt`, `WaveFront.IsSecondKindAdapted.isSecondKindNonDegenerateAt`.
- `WaveFront.IsFrontOn.exists_orientedFirstKindAdaptedChart`, `WaveFront.IsFrontOn.exists_orientedFirstKindAdaptedChart_of_isCuspidalEdgeAt`, `WaveFront.IsFrontOn.exists_stronglyAdaptedSecondKindChart`, `WaveFront.IsFrontOn.exists_stronglyAdaptedSecondKindChart_of_isSwallowtailFrontAt`.

**Sources**: [Arnold 1990](https://doi.org/10.1007/978-94-011-3330-2), *Singularities of Caustics and Wave Fronts*; [Izumiya, Romero Fuster, Ruas & Tari 2014](https://doi.org/10.1142/9108), *Differential Geometry from a Singularity Theory Viewpoint*; [Saji, Umehara & Yamada 2009](https://doi.org/10.4007/annals.2009.169.491), *The geometry of fronts*; [de Fátima Martins & Saji 2015](https://doi.org/10.4153/cjm-2015-011-5), *Geometric Invariants of Cuspidal Edges*


### Planar Curve Cusps: Taylor Bridge, Predicates, and Jet Necessity

`PaperLib.Geometry.WaveFront.CurveCusp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/WaveFront/CurveCusp.lean) · 66 public theorems · 9 definitions · 1,480 lines

Flags: 2 formalization caveats

Foundations for local smooth $\mathcal{A}$-equivalence of low-order planar curve singularities, preparing the full finite-jet normal-form classifications in `PaperLib.Geometry.WaveFront.CuspNormalForm`:

1. **Taylor-sequence bridge and germ shift**: `WaveFront.taylorCoeff`, `WaveFront.seqMul`, `WaveFront.seqPow`, `WaveFront.taylorCoeff_mul`, `WaveFront.taylorCoeff_pow`, `WaveFront.taylorCoeff_comp_eq_sum`, `WaveFront.taylorCoeff_comp_pow`, `WaveFront.seqPow_succ_shift`, `WaveFront.isFlatDerivAt_sub_of_taylorCoeff_eq`, and `WaveFront.isCurveCrEquivAt_shift`.
2. **Singularity predicates and $5$-jet invariant**: `WaveFront.IsRegularCurveAt`, `WaveFront.IsCusp32At`, `WaveFront.IsCusp43At`, `WaveFront.IsCusp52At`, `WaveFront.IsCusp53At`, and `WaveFront.cusp52JetInvariant`, with congruence and reparametrization invariance.
3. **Regular curve recognition and cusp jet necessity**: `WaveFront.isRegularCurveAt_iff_isCurveAEquivAt`, `WaveFront.IsCusp32At.jet_nec`, `WaveFront.IsCusp43At.jet_nec`, `WaveFront.IsCusp52At.jet_nec`, and `WaveFront.IsCusp53At.jet_nec`.

**Main declarations**

- `WaveFront.taylorCoeff`, `WaveFront.seqMul`, `WaveFront.seqPow`, `WaveFront.taylorCoeff_mul`, `WaveFront.taylorCoeff_pow`, `WaveFront.taylorCoeff_comp_eq_sum`, `WaveFront.taylorCoeff_comp_pow`, `WaveFront.seqPow_succ_shift`, `WaveFront.isCurveCrEquivAt_shift`.
- `WaveFront.IsRegularCurveAt`, `WaveFront.IsCusp32At`, `WaveFront.IsCusp43At`, `WaveFront.IsCusp52At`, `WaveFront.IsCusp53At`, `WaveFront.cusp52JetInvariant`.
- `WaveFront.isRegularCurveAt_iff_isCurveAEquivAt`, `WaveFront.IsCusp32At.jet_nec`, `WaveFront.IsCusp43At.jet_nec`, `WaveFront.IsCusp52At.jet_nec`, `WaveFront.IsCusp53At.jet_nec`.

**Literature-linked results**

- *theorem, close match* — Taylor composition calculus, cusp predicate invariance, regular curve recognition, and finite-jet necessity criteria. (66 declarations; Bruce & Gaffney 1982; Kokubu, Rossman, Saji et al. 2005)

**Sources**: [Arnold, Gusein-Zade & Varchenko 1985](https://doi.org/10.1007/978-1-4612-5154-5), *Singularities of Differentiable Maps*; [Izumiya, Romero Fuster, Ruas & Tari 2014](https://doi.org/10.1142/9108), *Differential Geometry from a Singularity Theory Viewpoint*; [Bruce & Gaffney 1982](https://doi.org/10.1112/jlms/s2-26.3.465), *Simple Singularities of Mappings C, 0 → C2 , 0*; [Saji, Umehara & Yamada 2009](https://doi.org/10.4007/annals.2009.169.491), *The geometry of fronts*; [Kokubu, Rossman, Saji et al. 2005](https://doi.org/10.2140/pjm.2005.221.303), *Singularities of flat fronts in hyperbolic space*


### Smooth Classification of Planar $(4, 5)$-Cusps

`PaperLib.Geometry.WaveFront.CuspFiveFour` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/WaveFront/CuspFiveFour.lean) · 37 public theorems · 11 definitions · 1,438 lines

Complete local normal-form classification of planar curve germs $f : (\mathbb{R}, t_0) \to \mathbb{R}^2$ of $(4, 5)$-cusp type under smooth ($C^\infty$) $\mathcal{A}$-equivalence, together with $C^1$ and $C^\infty$ predicates and invariance foundations, proved entirely under standard Lean axioms (see `PaperLib.Geometry.WaveFront.FiveFourC1` for the full $C^1$ classification `WaveFront.isCusp54C1At_iff` and $C^1$ model witnesses):

1. **Predicates and relative $7$-jet invariant**: `WaveFront.IsCusp54C1At`, `WaveFront.IsCusp54At`, `WaveFront.IsCusp54PlusAt`, `WaveFront.IsCusp54MinusAt`, and `WaveFront.cusp54JetInvariant`, together with regularity extraction, vanishing velocity, germ congruence, smooth/$C^1$ reparametrization invariance, and relative linear and reparametrization equivariance of `cusp54JetInvariant`.
2. **Smooth ($C^\infty$) classification**: `WaveFront.isCusp54At_iff`, `WaveFront.isCusp54PlusAt_iff`, and `WaveFront.isCusp54MinusAt_iff` characterize smooth $\mathcal{A}$-equivalence to $(t^4, t^5)$, $(t^4, t^5 + t^7)$, and $(t^4, t^5 - t^7)$ by $f'(t_0) = f''(t_0) = f'''(t_0) = 0$, $\det(f^{(4)}(t_0), f^{(5)}(t_0)) \neq 0$, and the sign ($= 0$, $> 0$, $< 0$) of the relative $7$-jet invariant `cusp54JetInvariant f t₀`.
3. **Positive and negative smooth witnesses**: model realizations and smooth separation theorems (`WaveFront.isCusp54At_cuspModel`, `WaveFront.isCusp54PlusAt_model`, `WaveFront.isCusp54MinusAt_model`, `WaveFront.not_isCusp54At_plus_model`, `WaveFront.not_isCusp54PlusAt_minus_model`).

**Main declarations**

- `WaveFront.IsCusp54C1At`, `WaveFront.IsCusp54At`, `WaveFront.IsCusp54PlusAt`, `WaveFront.IsCusp54MinusAt`, `WaveFront.cusp54JetInvariant`.
- `WaveFront.cusp54JetInvariant_linearMap`, `WaveFront.cusp54JetInvariant_comp`.
- `WaveFront.isCusp54At_iff`, `WaveFront.isCusp54PlusAt_iff`, `WaveFront.isCusp54MinusAt_iff`.
- `WaveFront.isCusp54At_cuspModel`, `WaveFront.isCusp54PlusAt_model`, `WaveFront.isCusp54MinusAt_model`, `WaveFront.not_isCusp54At_plus_model`, `WaveFront.not_isCusp54PlusAt_minus_model`.

**Sources**: [Arnold, Gusein-Zade & Varchenko 1985](https://doi.org/10.1007/978-1-4612-5154-5), *Singularities of Differentiable Maps*; [Golubitsky & Guillemin 1973](https://doi.org/10.1007/978-1-4615-7904-5), *Stable Mappings and Their Singularities*; [Bruce & Gaffney 1982](https://doi.org/10.1112/jlms/s2-26.3.465), *Simple Singularities of Mappings C, 0 → C2 , 0*; [Izumiya, Romero Fuster, Ruas & Tari 2014](https://doi.org/10.1142/9108), *Differential Geometry from a Singularity Theory Viewpoint*


### Planar Curve Cusps: Finite-Jet Normal-Form Classifications

`PaperLib.Geometry.WaveFront.CuspNormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/WaveFront/CuspNormalForm.lean) · 15 public theorems · 2 definitions · 1,390 lines

Complete finite-jet normal-form characterizations for the four low-order planar curve cusp singularities under local smooth $\mathcal{A}$-equivalence:

1. **$(2, 3)$-cusp (ordinary cusp)**: `WaveFront.isCusp32At_of_jet` and `WaveFront.isCusp32At_iff`.
2. **$(3, 4)$-cusp**: `WaveFront.isCusp43At_of_jet` and `WaveFront.isCusp43At_iff`.
3. **$(2, 5)$-cusp (rhamphoid cusp)**: `WaveFront.isCusp52At_of_jet` and `WaveFront.isCusp52At_iff`.
4. **$(3, 5)$-cusp**: `WaveFront.isCusp53At_of_jet` and `WaveFront.isCusp53At_iff`.
5. **Model examples and separation**: `WaveFront.isCusp32At_cuspModel`, `WaveFront.isCusp43At_cuspModel`, `WaveFront.isCusp52At_cuspModel`, `WaveFront.isCusp53At_cuspModel`, `WaveFront.not_isCusp52At_cuspModel_two_four`, `WaveFront.not_isCusp32At_cuspModel_52`, and `WaveFront.not_isCusp43At_cuspModel_53`.

**Main declarations**

- `WaveFront.isCusp32At_of_jet`, `WaveFront.isCusp32At_iff`.
- `WaveFront.isCusp43At_of_jet`, `WaveFront.isCusp43At_iff`.
- `WaveFront.isCusp52At_of_jet`, `WaveFront.isCusp52At_iff`.
- `WaveFront.isCusp53At_of_jet`, `WaveFront.isCusp53At_iff`.
- `WaveFront.isCusp32At_cuspModel`, `WaveFront.isCusp43At_cuspModel`, `WaveFront.isCusp52At_cuspModel`, `WaveFront.isCusp53At_cuspModel`, `WaveFront.not_isCusp52At_cuspModel_two_four`, `WaveFront.not_isCusp32At_cuspModel_52`, `WaveFront.not_isCusp43At_cuspModel_53`.

**Literature-linked results**

- *theorem, exact match* — Finite-jet normal-form classifications and model separation for (2,3), (3,4), (2,5), and (3,5) planar curve cusps. (15 declarations; Bruce & Gaffney 1982; Izumiya, Romero Fuster, Ruas & Tari 2014; Saji, Umehara & Yamada 2009)

**Sources**: [Arnold, Gusein-Zade & Varchenko 1985](https://doi.org/10.1007/978-1-4612-5154-5), *Singularities of Differentiable Maps*; [Golubitsky & Guillemin 1973](https://doi.org/10.1007/978-1-4615-7904-5), *Stable Mappings and Their Singularities*; [Bruce & Gaffney 1982](https://doi.org/10.1112/jlms/s2-26.3.465), *Simple Singularities of Mappings C, 0 → C2 , 0*; [Izumiya, Romero Fuster, Ruas & Tari 2014](https://doi.org/10.1142/9108), *Differential Geometry from a Singularity Theory Viewpoint*; [Saji, Umehara & Yamada 2009](https://doi.org/10.4007/annals.2009.169.491), *The geometry of fronts*


### First-Kind Adapted Wave Fronts and Cuspidal Edges (`WaveFront.CuspidalEdge`)

`PaperLib.Geometry.WaveFront.CuspidalEdge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/WaveFront/CuspidalEdge.lean) · 33 public theorems · 18 definitions · 976 lines

Flags: 1 formalization caveat

Differential geometry of wave fronts in a first-kind adapted coordinate system around a cuspidal edge ($f_v = (v - v_0) h$, $\det(f_u, h, \nu) > 0$):

1. **Adapted fundamental forms & modified Christoffel symbols**: `WaveFront.ceE`, `WaveFront.ceF`, `WaveFront.ceG`, `WaveFront.ceL`, `WaveFront.ceM`, `WaveFront.ceN`, `WaveFront.ceDet`, `WaveFront.ceGamma111`..`WaveFront.ceGamma222`, and `WaveFront.IsFirstKindAdapted.second_partials`.
2. **Weingarten equations and Gauss identifier**: `WaveFront.IsFirstKindAdapted.weingarten_equations` and `WaveFront.IsFirstKindAdapted.gaussIdentifier_eq`.
3. **Cuspidal-edge invariants and identities**: `WaveFront.ceKappaS`, `WaveFront.ceKappaNu`, `WaveFront.ceKappaC`, `WaveFront.ceKappaT`, `WaveFront.ceKappaI`, the adapted-coordinate expression `WaveFront.IsFirstKindAdapted.ceKappaI_eq_adapted`, and the exact identity $\kappa_i = \kappa_t \kappa_s + \partial_u \kappa_\nu / \sqrt{\tilde{E}}$ (`WaveFront.IsFirstKindAdapted.ceKappaI_eq_mul_add_deriv`), plus positive and negative witnesses for `WaveFront.IsFirstKindAdapted`.

**Main declarations**

- `WaveFront.ceE`, `WaveFront.ceF`, `WaveFront.ceG`, `WaveFront.ceL`, `WaveFront.ceM`, `WaveFront.ceN`, `WaveFront.ceGamma111`..`WaveFront.ceGamma222`.
- `WaveFront.IsFirstKindAdapted.second_partials`, `WaveFront.IsFirstKindAdapted.weingarten_equations`, `WaveFront.IsFirstKindAdapted.gaussIdentifier_eq`.
- `WaveFront.ceKappaS`, `WaveFront.ceKappaNu`, `WaveFront.ceKappaC`, `WaveFront.ceKappaT`, `WaveFront.ceKappaI`, `WaveFront.IsFirstKindAdapted.ceKappaI_eq_adapted`, `WaveFront.IsFirstKindAdapted.ceKappaI_eq_mul_add_deriv`.

**Sources**: [Arnold 1990](https://doi.org/10.1007/978-94-011-3330-2), *Singularities of Caustics and Wave Fronts*; [Izumiya, Romero Fuster, Ruas & Tari 2014](https://doi.org/10.1142/9108), *Differential Geometry from a Singularity Theory Viewpoint*; [de Fátima Martins & Saji 2015](https://doi.org/10.4153/cjm-2015-011-5), *Geometric Invariants of Cuspidal Edges*; [Saji, Umehara & Yamada 2009](https://doi.org/10.4007/annals.2009.169.491), *The geometry of fronts*


### Cuspidal-Edge Principal Curvatures and Boundedness (`WaveFront.CuspidalEdgeCurvature`)

`PaperLib.Geometry.WaveFront.CuspidalEdgeCurvature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/WaveFront/CuspidalEdgeCurvature.lean) · 29 public theorems · 8 definitions · 1,276 lines

Flags: 2 formalization caveats

Principal-curvature geometry, smooth extended null vector fields, first-order derivatives along the singular locus, and rational boundedness/continuity of the Gaussian curvature near a cuspidal edge in a first-kind adapted coordinate system ($f_v = (v - v_0) h$):

1. **Bounded principal curvature $\kappa$, Gauss identifier factorization, and sign change**: `WaveFront.ceA`, `WaveFront.ceB`, `WaveFront.ceSignedB`, `WaveFront.ceKappa`, `WaveFront.ceKappaHat`, `WaveFront.ceKappaTilde`, `WaveFront.ceGaussCurv`, `WaveFront.cePrincipalV`. We prove smoothness of $\kappa, \hat{\kappa}, \bm{V}$ near the singular curve, exact factorization $\Lambda = \kappa \hat{\kappa}$ with $\hat{\kappa} \neq 0$, the sign change of the unbounded principal curvature $\tilde{\kappa}$ across the singular curve, non-vanishing of $d\nu(p)$, that $\kappa$ is a smooth identifier of the Gauss map, and that $\bm{V}$ is a smooth extended null vector field of $\nu$ along $S(\nu) = \{\kappa = 0\}$.
2. **First-order derivatives along the singular locus**: exact formulas $\partial_v \tilde{L} = -\tilde{\Gamma}^2_{11} \tilde{N}$, $$\partial_v \kappa = -\frac{1}{2\kappa_c}\left(4\kappa_t^2 + \kappa_s\kappa_c^2\right) \left(\frac{\tilde{E}\tilde{G}-\tilde{F}^2}{\tilde{E}}\right)^{1/4},$$ and $$\bm{V}\kappa = \frac{1}{2\kappa_c}\left(4\kappa_t^3 + \kappa_i\kappa_c^2\right) \left(\frac{(\tilde{E}\tilde{G}-\tilde{F}^2)^3}{\tilde{E}}\right)^{1/4}$$ along the singular curve `q 1 = p 1` near `p`.
3. **Rational boundedness, rational continuity, and local boundedness of $K$**: complete characterization of `IsRationallyBoundedAt (ceGaussCurv f h ν p) p` ($\iff \kappa_\nu(p) = 0$), `IsRationallyContinuousAt (ceGaussCurv f h ν p) p` ($\iff \kappa_\nu(p) = \partial_u\kappa_\nu(p) = 0$), and local boundedness of $K$ near $p$ ($\iff \kappa_\nu = 0$ along the singular curve near $p$).

**Main declarations**

- `WaveFront.ceKappa`, `WaveFront.ceKappaHat`, `WaveFront.ceKappaTilde`, `WaveFront.ceGaussCurv`, `WaveFront.cePrincipalV`.
- `WaveFront.IsFirstKindAdapted.gaussIdentifier_eq_ceKappa_mul_ceKappaHat`, `WaveFront.IsFirstKindAdapted.fderiv_normal_ne_zero`, `WaveFront.IsFirstKindAdapted.isPlanarIdentifierAt_ceKappa`, `WaveFront.IsFirstKindAdapted.ceKappaTilde_sign_change`, `WaveFront.IsFirstKindAdapted.isPlanarNullFieldAt_cePrincipalV`.
- `WaveFront.IsFirstKindAdapted.partialV_ceKappa_on_axis`, `WaveFront.IsFirstKindAdapted.dirDeriv_cePrincipalV_ceKappa_on_axis`, `WaveFront.IsFirstKindAdapted.isRationallyBoundedAt_ceGaussCurv_iff`, `WaveFront.IsFirstKindAdapted.isRationallyContinuousAt_ceGaussCurv_iff`, `WaveFront.IsFirstKindAdapted.bounded_ceGaussCurv_iff`.

**Sources**: [Arnold 1990](https://doi.org/10.1007/978-94-011-3330-2), *Singularities of Caustics and Wave Fronts*; [Izumiya, Romero Fuster, Ruas & Tari 2014](https://doi.org/10.1142/9108), *Differential Geometry from a Singularity Theory Viewpoint*; [Saji, Umehara & Yamada 2009](https://doi.org/10.4007/annals.2009.169.491), *The geometry of fronts*; [Martins, Saji, Umehara & Yamada 2016](https://doi.org/10.1007/978-4-431-56021-0_14), *Behavior of Gaussian Curvature and Mean Curvature Near Non-degenerate Singular Points on Wave Fronts*; [de Fátima Martins & Saji 2015](https://doi.org/10.4153/cjm-2015-011-5), *Geometric Invariants of Cuspidal Edges*


### Cuspidal-Edge Recognition (`WaveFront.CuspidalRecognition`) (under standard Lean axioms)

`PaperLib.Geometry.WaveFront.CuspidalRecognition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/WaveFront/CuspidalRecognition.lean) · 4 public theorems · 0 definitions · 1,224 lines

100% proof (under standard Lean axioms) (using only `propext`, `Classical.choice`, `Quot.sound`) of the sufficiency direction and two-sided characterization of cuspidal-edge singularities on smooth wave fronts:

1. **Cuspidal-edge sufficiency & two-sided equivalence**:
- `WaveFront.IsFrontOn.isCuspidalEdgeAt_of_isFirstKindNonDegenerateAt`: every smooth wave front `(f, ν)` on `dom` with a first-kind non-degenerate singular point `p ∈ dom` is locally $C^\infty$ $\mathcal{A}$-equivalent to `cuspidalEdgeModel` `(u, v) ↦ (u, v^2, v^3)`.
- `WaveFront.IsFrontOn.isCuspidalEdgeAt_iff`: two-sided equivalence `IsCuspidalEdgeAt f p ↔ IsFirstKindNonDegenerateAt f ν p` for smooth wave fronts.
2. **Swallowtail coordinate convention & witnesses**:
- `WaveFront.isSwallowtailFrontAt_permModel`: the permuted coordinate normal form `(u, v) ↦ (3 u^4 + u^2 v, 4 u^3 + 2 u v, v)` is locally $C^\infty$ $\mathcal{A}$-equivalent to `swallowtailFrontModel`.
- `WaveFront.isCuspidalEdgeAt_standardCuspidalEdge` and non-front / degenerate witnesses.

**Main declarations**

- `WaveFront.IsFrontOn.isCuspidalEdgeAt_of_isFirstKindNonDegenerateAt`
- `WaveFront.IsFrontOn.isCuspidalEdgeAt_iff`
- `WaveFront.isSwallowtailFrontAt_permModel`
- `WaveFront.isCuspidalEdgeAt_standardCuspidalEdge`

**Sources**: [Arnold 1990](https://doi.org/10.1007/978-94-011-3330-2), *Singularities of Caustics and Wave Fronts*; [Golubitsky & Guillemin 1973](https://doi.org/10.1007/978-1-4615-7904-5), *Stable Mappings and Their Singularities*; [Kokubu, Rossman, Saji et al. 2005](https://doi.org/10.2140/pjm.2005.221.303), *Singularities of flat fronts in hyperbolic space*; [Saji, Umehara & Yamada 2009](https://doi.org/10.4007/annals.2009.169.491), *The geometry of fronts*


### Exact $D_4^\pm$ Singularity Recognition on $\mathbb{R}^2$

`PaperLib.Geometry.WaveFront.D4Singularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/WaveFront/D4Singularity.lean) · 41 public theorems · 19 definitions · 1,454 lines

This module proves the exact $D_4^\pm$ singularity recognition theorem of Saji and Fukui–Hasegawa for smooth function germs $g : (\mathbb{R}^2, p) \to (\mathbb{R}, 0)$ from first principles: $g$ is locally right-equivalent ($\mathcal{R}$-equivalent) at $p$ to the umbilical normal form $u^3 + u v^2$ (resp. $u^3 - u v^2$) at $0$ if and only if its $2$-jet vanishes at $p$ and its cubic discriminant $\Delta_g(p)$ is positive (resp. negative).

**Main declarations**

- `WaveFront.IsREquivAt`, `WaveFront.IsREquivAt.refl`, `WaveFront.IsREquivAt.symm`, `WaveFront.IsREquivAt.trans`, `WaveFront.IsREquivAt.congr_left`, `WaveFront.isREquivAt_of_linearEquiv`, `WaveFront.isREquivAt_of_contDiff_diffeo`: local smooth right equivalence of function germs on $\mathbb{R}^2$.
- `WaveFront.d4PlusModel`, `WaveFront.d4MinusModel`, `WaveFront.IsD4PlusAt`, `WaveFront.IsD4MinusAt`, `WaveFront.IsD4At`: normal forms and singularity predicates for $D_4^\pm$ and $D_4$.
- `WaveFront.HasZeroTwoJetAt`, `WaveFront.thirdDerivCoeff`, `WaveFront.cubicDiscriminant`, `WaveFront.cubicDiscriminantAt`, `WaveFront.thirdDerivCoeff_eq_iterated_fderiv`, `WaveFront.cubicDiscriminant_d4PlusModel_zero`, `WaveFront.cubicDiscriminant_d4MinusModel_zero`, `WaveFront.IsREquivAt.hasZeroTwoJetAt`, `WaveFront.IsREquivAt.cubicDiscriminantAt_eq_mul_pow_six`: $2$-jet vanishing, third-order partial derivatives, and $\mathcal{R}$-invariance of the sign of the cubic discriminant.
- `WaveFront.exists_linearEquiv_binaryCubic_eq_d4PlusModel`, `WaveFront.exists_linearEquiv_binaryCubic_eq_d4MinusModel`: real binary cubic normal forms.
- `WaveFront.isREquivAt_d4PlusModel_of_sub_zeroThreeJet`, `WaveFront.isREquivAt_d4MinusModel_of_sub_zeroThreeJet`: Moser $3$-determinacy for $D_4^\pm$.
- `WaveFront.isD4PlusAt_iff`, `WaveFront.isD4MinusAt_iff`, `WaveFront.isD4At_iff`, `WaveFront.isD4PlusAt_d4PlusModel_zero`, `WaveFront.isD4MinusAt_d4MinusModel_zero`, `WaveFront.not_isD4At_cube_zero`: exact $D_4^\pm$ recognition theorems and witnesses.

**Sources**: [Arnold, Gusein-Zade & Varchenko 1985](https://doi.org/10.1007/978-1-4612-5154-5), *Singularities of Differentiable Maps*; [Arnold 1990](https://doi.org/10.1007/978-94-011-3330-2), *Singularities of Caustics and Wave Fronts*; [Izumiya, Romero Fuster, Ruas & Tari 2014](https://doi.org/10.1142/9108), *Differential Geometry from a Singularity Theory Viewpoint*; [Saji, Umehara & Yamada 2009](https://doi.org/10.4007/annals.2009.169.491), *The geometry of fronts*


### Wave Fronts, Adapted Coordinates, and Singularity Criteria (`WaveFront.Defs`)

`PaperLib.Geometry.WaveFront.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/WaveFront/Defs.lean) · 115 public theorems · 41 definitions · 1,463 lines

Core canonical definitions and structural characterizations for wave fronts in Euclidean $3$-space, adapted coordinate systems, planar and surface map singularities via local $C^\infty$ $\mathcal{A}$-equivalence, Whitney–Rieger–Saji jet criteria, principal curvatures, ridges, and rational boundedness of Gaussian curvature:

1. **Local $\mathcal{A}$-equivalence & canonical singularity types**: `WaveFront.IsPlanarAEquivAt`, `WaveFront.IsSurfaceAEquivAt`, normal forms `WaveFront.planarFoldModel`, `WaveFront.planarCuspModel`, `WaveFront.planarSwallowtailModel`, `WaveFront.planarLipsModel`, `WaveFront.planarBeaksModel`, `WaveFront.cuspidalEdgeModel`, `WaveFront.swallowtailFrontModel`, and genuine $\mathcal{A}$-equivalence singularity predicates `WaveFront.IsPlanarFoldAt`, `WaveFront.IsPlanarCuspAt`, `WaveFront.IsPlanarSwallowtailAt`, `WaveFront.IsPlanarLipsAt`, `WaveFront.IsPlanarBeaksAt`, `WaveFront.IsCuspidalEdgeAt`, and `WaveFront.IsSwallowtailFrontAt`.
2. **Intrinsic Whitney–Rieger–Saji jet criteria**: `WaveFront.SatisfiesPlanarFoldCriterionAt`, `WaveFront.SatisfiesPlanarCuspCriterionAt`, `WaveFront.SatisfiesPlanarSwallowtailCriterionAt`, `WaveFront.SatisfiesPlanarLipsCriterionAt`, `WaveFront.SatisfiesPlanarBeaksCriterionAt`, with invariance under nonvanishing rescalings of the identifier $\Lambda$ and extended null vector field $\eta$.
3. **Frontals, wave fronts, and adapted coordinates**: `WaveFront.IsFrontalOn`, `WaveFront.IsFrontOn`, `WaveFront.signedAreaDensity`, `WaveFront.gaussIdentifier`, `WaveFront.IsSingularPoint`, `WaveFront.IsNonDegenerateSingularPoint`, `WaveFront.IsFirstKindAdapted`, `WaveFront.IsSecondKindAdapted`, `WaveFront.IsStronglyAdaptedSecondKind`, and the non-degeneracy and sign-change theorems for the signed area density $\lambda$.
4. **Ridges and rational boundedness / continuity**: `WaveFront.IsRidgePointAt`, `WaveFront.IsKthOrderRidgeAt`, `WaveFront.IsRationallyBoundedAt`, `WaveFront.IsRationallyContinuousAt`, with positive and negative witnesses.

**Main declarations**

- `WaveFront.IsPlanarAEquivAt`, `WaveFront.IsSurfaceAEquivAt`: local smooth $\mathcal{A}$-equivalence of map germs $\mathbb{R}^2 \to \mathbb{R}^2$ and $\mathbb{R}^2 \to \mathbb{R}^3$.
- `WaveFront.IsPlanarFoldAt`, `WaveFront.IsPlanarCuspAt`, `WaveFront.IsPlanarSwallowtailAt`, `WaveFront.IsPlanarLipsAt`, `WaveFront.IsPlanarBeaksAt`, `WaveFront.IsCuspidalEdgeAt`, `WaveFront.IsSwallowtailFrontAt`: canonical $\mathcal{A}$-equivalence singularity predicates.
- `WaveFront.SatisfiesPlanarFoldCriterionAt`, `WaveFront.SatisfiesPlanarCuspCriterionAt`, `WaveFront.SatisfiesPlanarSwallowtailCriterionAt`, `WaveFront.SatisfiesPlanarLipsCriterionAt`, `WaveFront.SatisfiesPlanarBeaksCriterionAt`: Whitney–Rieger–Saji intrinsic jet criteria and rescaling invariance (`of_mul_smul`, `satisfiesPlanarFoldCriterionAt_iff_of_identifier_null`, `satisfiesPlanarLipsCriterionAt_iff_of_identifier`).
- `WaveFront.IsFrontalOn`, `WaveFront.IsFrontOn`, `WaveFront.signedAreaDensity`, `WaveFront.gaussIdentifier`, `WaveFront.IsNonDegenerateSingularPoint`, `WaveFront.IsFirstKindAdapted`, `WaveFront.IsSecondKindAdapted`, `WaveFront.IsStronglyAdaptedSecondKind`.
- `WaveFront.IsRidgePointAt`, `WaveFront.IsKthOrderRidgeAt`, `WaveFront.IsRationallyBoundedAt`, `WaveFront.IsRationallyContinuousAt`.

**Sources**: [Arnold 1990](https://doi.org/10.1007/978-94-011-3330-2), *Singularities of Caustics and Wave Fronts*; [Golubitsky & Guillemin 1973](https://doi.org/10.1007/978-1-4615-7904-5), *Stable Mappings and Their Singularities*; [Saji, Umehara & Yamada 2009](https://doi.org/10.4007/annals.2009.169.491), *The geometry of fronts*; [Kokubu, Rossman, Saji et al. 2005](https://doi.org/10.2140/pjm.2005.221.303), *Singularities of flat fronts in hyperbolic space*; [Whitney 1955](https://doi.org/10.2307/1970070), *On Singularities of Mappings of Euclidean Spaces. I. Mappings of the Plane into the Plane*; [Izumiya, Romero Fuster, Ruas & Tari 2014](https://doi.org/10.1142/9108), *Differential Geometry from a Singularity Theory Viewpoint*


### $C^1$ Classification of Planar $(4, 5)$-Cusps

`PaperLib.Geometry.WaveFront.FiveFourC1` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/WaveFront/FiveFourC1.lean) · 9 public theorems · 1 definitions · 761 lines

Complete local classification of smooth planar curve germs $f : (\mathbb{R}, t_0) \to \mathbb{R}^2$ under $C^1$ $\mathcal{A}$-equivalence to the $(4, 5)$-cusp model $t \mapsto (t^4, t^5)$, together with $C^1$ model equivalences and separation witnesses, proved entirely under standard Lean axioms:

1. **Collapsing the smooth $7$-jet modulus in $C^1$**: via the $C^1$ planar shear $(x, y) \mapsto (x, y + \varepsilon\, y |y|^{2/5})$ satisfying $(t^5) |t^5|^{2/5} = t^7$, both `WaveFront.cuspFiveFourPlusModel` and `WaveFront.cuspFiveFourMinusModel` become locally $C^1$ $\mathcal{A}$-equivalent to `WaveFront.cuspModel 4 5` at $0$, yielding `WaveFront.IsCusp54PlusAt.isCusp54C1At`, `WaveFront.IsCusp54MinusAt.isCusp54C1At`, and the sufficiency theorem `WaveFront.isCusp54C1At_of_jet`.
2. **$C^1$ jet necessity and full classification**: `WaveFront.IsCusp54C1At.jet_nec` and `WaveFront.isCusp54C1At_iff` show that for a $C^\infty$ germ $(f, t_0)$, being a $C^1$ $(4, 5)$-cusp is equivalent to $f'(t_0) = f''(t_0) = f'''(t_0) = 0$ and $\det(f^{(4)}(t_0), f^{(5)}(t_0)) \neq 0$, via order-$4$ asymptotic matching and a strict Fréchet derivative contradiction on conjugate points $s$ and $-s$ when $f^{(5)}(t_0)$ is collinear with $f^{(4)}(t_0)$.
3. **Model witnesses and separation**: `WaveFront.isCusp54C1At_cuspModel`, `WaveFront.isCusp54C1At_cuspFiveFourPlusModel`, `WaveFront.isCusp54C1At_cuspFiveFourMinusModel`, and `WaveFront.not_isCusp54C1At_cuspModel_four_seven`.

**Main declarations**

- `WaveFront.IsCusp54PlusAt.isCusp54C1At`, `WaveFront.IsCusp54MinusAt.isCusp54C1At`.
- `WaveFront.isCusp54C1At_of_jet`, `WaveFront.IsCusp54C1At.jet_nec`, `WaveFront.isCusp54C1At_iff`.
- `WaveFront.isCusp54C1At_cuspModel`, `WaveFront.isCusp54C1At_cuspFiveFourPlusModel`, `WaveFront.isCusp54C1At_cuspFiveFourMinusModel`, `WaveFront.not_isCusp54C1At_cuspModel_four_seven`.

**Sources**: [Arnold, Gusein-Zade & Varchenko 1985](https://doi.org/10.1007/978-1-4612-5154-5), *Singularities of Differentiable Maps*; [Golubitsky & Guillemin 1973](https://doi.org/10.1007/978-1-4615-7904-5), *Stable Mappings and Their Singularities*; [Bruce & Gaffney 1982](https://doi.org/10.1112/jlms/s2-26.3.465), *Simple Singularities of Mappings C, 0 → C2 , 0*; [Izumiya, Romero Fuster, Ruas & Tari 2014](https://doi.org/10.1142/9108), *Differential Geometry from a Singularity Theory Viewpoint*


### Oriented Surface Curvatures, Parallel Fronts, and Focal Sets (`WaveFront.FocalSurface`)

`PaperLib.Geometry.WaveFront.FocalSurface` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/WaveFront/FocalSurface.lean) · 71 public theorems · 12 definitions · 1,117 lines

Extrinsic curvature calculus of oriented regular frontals $(r, n)$ in $\mathbb{R}^3$, tangential projections and ambient normal curvature, pointwise principal orthonormal frames and Euler's formula, real eigenvalue splitting for positive-definite symmetric $2 \times 2$ pencils, parallel wave fronts and pointwise focal sets, and the eikonal normal-congruence reduction of caustics.

**Main declarations**

- `WaveFront.IsRegularFrontalAt`, `WaveFront.IsFrontalOn.isRegularFrontalAt`, `WaveFront.contDiffAt_unitNormal`, `WaveFront.isRegularFrontalAt_unitNormal`, `WaveFront.isRegularFrontalAt_neg_unitNormal`, `WaveFront.orientedSecondFundForm`, `WaveFront.orientedSecondFundForm_eq_neg_inner_paramTangent`, `WaveFront.orientedShapeMatrix`, `WaveFront.IsRegularFrontalAt.orientedShapeMatrix_eq_toMatrix_shapeOperator`, `WaveFront.IsRegularFrontalAt.paramTangent_normal_eq`, `WaveFront.IsRegularFrontalAt.fderiv_normal_eq`, `WaveFront.orientedMeanCurvature`, `WaveFront.orientedGaussCurvature`, `WaveFront.orientedGaussCurvature_neg`, `WaveFront.orientedGaussCurvature_unitNormal`, `WaveFront.IsRegularFrontalAt.orientedGaussCurvature_eq_gaussCurvature`, `WaveFront.IsRegularFrontalAt.orientedGaussCurvature_eq_det_div`.
- `WaveFront.tangentialProj`, `WaveFront.inner_tangentialProj_normal`, `WaveFront.norm_tangentialProj_sq`, `WaveFront.tangentCoordVec`, `WaveFront.ambientSecondFundForm`, `WaveFront.ambientNormalCurvature`, `WaveFront.IsRegularFrontalAt.sum_tangentCoordVec_smul_paramTangent`, `WaveFront.tangentCoordVec_fderiv`, `WaveFront.ambientSecondFundForm_fderiv`, `WaveFront.dotProduct_firstFundForm_mulVec_pos`, `WaveFront.ambientNormalCurvature_fderiv`, `WaveFront.ambientNormalCurvature_mul_norm_sq`, `WaveFront.IsRegularFrontalAt.exists_orthonormal_principalFrame`, `WaveFront.orientedShapeMatrix_of_orthogonal`, `WaveFront.orientedMeanCurvature_of_orthogonal`, `WaveFront.orientedGaussCurvature_of_orthogonal`, `WaveFront.ambientSecondFundForm_of_orthogonal`, `WaveFront.det_inv_mul_sub_smul_eq_zero_iff`, `WaveFront.discriminant_inv_mul_nonneg`, `WaveFront.exists_real_eigenvalues_inv_mul`.
- `WaveFront.parallelFront`, `WaveFront.frontalFocalSet`, `WaveFront.frontalFocalSet_parallelFront`, `WaveFront.IsRegularFrontalAt.mem_frontalFocalSet_iff_orientedShapeMatrix`, `WaveFront.IsRegularFrontalAt.mem_frontalFocalSet_iff_orientedSecondFundForm`, `WaveFront.IsRegularFrontalAt.mem_frontalFocalSet_iff_hessian_norm_sq`, `WaveFront.tripleProduct3_fderiv_offset`, `WaveFront.inner_fderiv_eikonal_offset`, `WaveFront.frontalFocalSet_eikonal_offset`, `WaveFront.frontalFocalSet_unitHemisphere`, `WaveFront.frontalFocalSet_horizontalPlane`.

**Sources**: [Arnold 1990](https://doi.org/10.1007/978-94-011-3330-2), *Singularities of Caustics and Wave Fronts*; [do Carmo 1992](https://doi.org/10.1007/978-1-4757-2201-7), *Riemannian Geometry*; [Izumiya, Romero Fuster, Ruas & Tari 2014](https://doi.org/10.1142/9108), *Differential Geometry from a Singularity Theory Viewpoint*; [Saji, Umehara & Yamada 2009](https://doi.org/10.4007/annals.2009.169.491), *The geometry of fronts*


### Intrinsic Gaussian and Unbounded Principal Curvatures on Wave Fronts

`PaperLib.Geometry.WaveFront.FrontCurvatures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/WaveFront/FrontCurvatures.lean) · 27 public theorems · 6 definitions · 1,165 lines

Flags: 1 formalization caveat

This module defines the coordinate-free Gaussian curvature `frontGaussCurv` and second (unbounded) principal curvature `frontUnboundedCurv` of a frontal/wave front `(f, ν)`, proves the sign-change theorem for `frontUnboundedCurv` across the singular locus without pre-assuming adapted coordinates, and establishes coordinate-free rational boundedness and rational continuity criteria across the singular locus (all under standard Lean axioms).

**Main declarations**

- `WaveFront.frontGaussCurv`: intrinsic Gaussian curvature $K = \det(\nu_u, \nu_v, \nu) / \det(f_u, f_v, \nu)$ on regular points.
- `WaveFront.frontMeanCurv`: intrinsic mean curvature $H = \mathrm{frontMeanCurvNumer} / (2 \cdot \mathrm{signedAreaDensity})$ on regular points.
- `WaveFront.frontUnboundedCurv`: intrinsic second principal curvature $\tilde\kappa = \mathrm{frontMeanCurvNumer} / \mathrm{signedAreaDensity} - \kappa$.
- `WaveFront.IsBoundedPrincipalCurvatureAt` and `WaveFront.IsFrontOn.isBoundedPrincipalCurvatureAt_iff_principalRoots`: coordinate-free bounded principal curvature near a non-degenerate singular point and its equivalence with smooth extensions of $H \pm \sqrt{H^2 - K}$ across the singular locus.
- `WaveFront.IsFrontRationallyBoundedAt` and `WaveFront.IsFrontRationallyContinuousAt`: coordinate-free rational boundedness and rational continuity of `frontGaussCurv` along smooth curves transverse to the singular locus $\Sigma(f)$.
- `WaveFront.IsFrontOn.frontUnboundedCurv_sign_change`: coordinate-free sign-change theorem — `signedAreaDensity` takes both signs in every neighborhood of $p$ and `frontUnboundedCurv` changes sign across $\Sigma(f)$.
- `WaveFront.IsFirstKindAdapted.frontGaussCurv_rational_iffs`: equivalence of coordinate-free rational boundedness, rational continuity, and punctured-neighborhood boundedness of `frontGaussCurv` with adapted-chart `ceGaussCurv` criteria.

**Sources**: [Arnold 1990](https://doi.org/10.1007/978-94-011-3330-2), *Singularities of Caustics and Wave Fronts*; [Izumiya, Romero Fuster, Ruas & Tari 2014](https://doi.org/10.1142/9108), *Differential Geometry from a Singularity Theory Viewpoint*; [Saji, Umehara & Yamada 2009](https://doi.org/10.4007/annals.2009.169.491), *The geometry of fronts*; [Martins, Saji, Umehara & Yamada 2016](https://doi.org/10.1007/978-4-431-56021-0_14), *Behavior of Gaussian Curvature and Mean Curvature Near Non-degenerate Singular Points on Wave Fronts*


### Extended Null Fields & Intrinsic Non-Degenerate Front Singularities (`FrontNullFields`)

`PaperLib.Geometry.WaveFront.FrontNullFields` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/WaveFront/FrontNullFields.lean) · 32 public theorems · 6 definitions · 1,463 lines

Standard Lean axioms connecting coordinate-free non-degenerate singular points of frontals and wave fronts to smooth extended null vector fields, diffeomorphism pullbacks, and necessity of front singularity criteria:

1. **Extended null vector fields and intrinsic first/second-kind non-degenerate singular points**: `WaveFront.exists_openPartialHomeomorph_contDiffOn`, `WaveFront.IsFrontNullFieldAt`, `WaveFront.IsFirstKindNonDegenerateAt`, `WaveFront.IsSecondKindNonDegenerateAt`. We prove under standard Lean axioms that every non-degenerate singular point of a smooth frontal has `df(p) ≠ 0` (`WaveFront.IsFrontalOn.fderiv_front_ne_zero_of_isNonDegenerateSingularPoint`), admits a smooth extended null vector field on the entire open domain `U` via Lagrange's vector triple product (`WaveFront.IsFrontalOn.exists_contDiffOn_isFrontNullFieldAt`), satisfies collinearity of null fields at `p`, splits into a disjoint dichotomy between first and second kind, and agrees with the singular-curve determinant criterion $\det(\gamma'(0), \eta(p)) \neq 0$ resp. $= 0$.
2. **Diffeomorphism pullbacks and standard Lean axioms necessity of front singularity criteria**: `WaveFront.cross3Map`, `WaveFront.signedAreaDensity_comp`, `WaveFront.IsFrontOn.comp_diffeo`, standard Lean axioms necessity of Kokubu–Rossman–Saji–Umehara–Yamada's criteria for cuspidal edges (`WaveFront.IsFrontalOn.isFirstKindNonDegenerateAt_of_isCuspidalEdgeAt`) and swallowtail fronts (`WaveFront.IsFrontalOn.isSecondKindNonDegenerateAt_of_isSwallowtailFrontAt`), plus the sharpness counterexample `WaveFront.planarFoldFrontal_sharpness` showing why the Legendrian front hypothesis `IsFrontOn` cannot be weakened to `IsFrontalOn`.

**Main declarations**

- `WaveFront.exists_openPartialHomeomorph_contDiffOn`, `WaveFront.exists_regular_levelCurve_contDiffOn`.
- `WaveFront.IsFrontNullFieldAt`, `WaveFront.IsFirstKindNonDegenerateAt`, `WaveFront.IsSecondKindNonDegenerateAt`.
- `WaveFront.IsFrontalOn.fderiv_front_ne_zero_of_isNonDegenerateSingularPoint`, `WaveFront.IsFrontalOn.exists_contDiffOn_isFrontNullFieldAt`, `WaveFront.IsFrontalOn.exists_isFrontNullFieldAt_of_isNonDegenerateSingularPoint`, `WaveFront.IsFrontalOn.isFirstKindNonDegenerateAt_iff_det_singularCurve`, `WaveFront.IsFrontalOn.isSecondKindNonDegenerateAt_iff_det_singularCurve`.
- `WaveFront.IsFrontalOn.isFirstKindNonDegenerateAt_of_isCuspidalEdgeAt`, `WaveFront.IsFrontalOn.isSecondKindNonDegenerateAt_of_isSwallowtailFrontAt`, `WaveFront.planarFoldFrontal_sharpness`.

**Sources**: [Arnold 1990](https://doi.org/10.1007/978-94-011-3330-2), *Singularities of Caustics and Wave Fronts*; [Izumiya, Romero Fuster, Ruas & Tari 2014](https://doi.org/10.1142/9108), *Differential Geometry from a Singularity Theory Viewpoint*; [Saji, Umehara & Yamada 2009](https://doi.org/10.4007/annals.2009.169.491), *The geometry of fronts*; [Kokubu, Rossman, Saji et al. 2005](https://doi.org/10.2140/pjm.2005.221.303), *Singularities of flat fronts in hyperbolic space*


### Spherical Gauss-Map Charts and Singularity Bridge (`WaveFront.GaussChart`)

`PaperLib.Geometry.WaveFront.GaussChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/WaveFront/GaussChart.lean) · 39 public theorems · 9 definitions · 1,336 lines

Bridges smooth unit normal maps $\nu : U \to S^2 \subset \mathbb{R}^3$ to planar map singularities on $\mathbb{R}^2$ via canonical positively oriented tangent-plane projections $\pi_{\nu(p)} : \mathbb{R}^3 \to \mathbb{R}^2$:

1. **Orthonormal tangent frame & chart**: `WaveFront.unitNormalBasisVec1`, `WaveFront.unitNormalBasisVec2`, `WaveFront.sphereTangentProj`, `WaveFront.gaussChart`.
2. **Exact Jacobian identity**: `WaveFront.planarJacDet_gaussChart_eq_mul_gaussIdentifier` showing $\det d(\pi_{\nu(p)} \circ \nu)(q) = \langle \nu(q), \nu(p) \rangle \Lambda(q)$, so $\Lambda = \det(\nu_u, \nu_v, \nu)$ is canonically a singularity identifier (`WaveFront.isPlanarIdentifierAt_gaussIdentifier`).
3. **Spherical $\mathcal{A}$-equivalence & two-sided criterion independence**: `WaveFront.IsGaussFoldAt`, `WaveFront.IsGaussCuspAt`, `WaveFront.IsGaussSwallowtailAt`, `WaveFront.IsGaussLipsAt`, `WaveFront.IsGaussBeaksAt`, IFT smooth division `WaveFront.exists_mul_of_eq_zero_on_levelSet`, null-field decomposition `WaveFront.IsPlanarNullFieldAt.exists_decomp_of_fderiv_ne_zero`, and two-sided identifier/null-field independence for all five Whitney–Rieger–Saji criteria (`satisfiesPlanarCuspCriterionAt_iff_of_identifier_null`, `satisfiesPlanarSwallowtailCriterionAt_iff_of_identifier_null`, `satisfiesPlanarBeaksCriterionAt_iff_of_identifier_null`, and spherical counterparts).

**Main declarations**

- `WaveFront.gaussChart`, `WaveFront.planarJacDet_gaussChart_eq_mul_gaussIdentifier`, `WaveFront.isPlanarIdentifierAt_gaussIdentifier`, `WaveFront.fderiv_gaussChart_eq_zero_iff`.
- `WaveFront.IsGaussFoldAt`, `WaveFront.IsGaussCuspAt`, `WaveFront.IsGaussSwallowtailAt`, `WaveFront.IsGaussLipsAt`, `WaveFront.IsGaussBeaksAt`.
- `WaveFront.exists_mul_of_eq_zero_on_levelSet`, `WaveFront.satisfiesPlanarCuspCriterionAt_iff_of_identifier_null`, `WaveFront.satisfiesPlanarSwallowtailCriterionAt_iff_of_identifier_null`, `WaveFront.satisfiesPlanarBeaksCriterionAt_iff_of_identifier_null`.

**Sources**: [do Carmo 1992](https://doi.org/10.1007/978-1-4757-2201-7), *Riemannian Geometry*; [Arnold 1990](https://doi.org/10.1007/978-94-011-3330-2), *Singularities of Caustics and Wave Fronts*; [Izumiya, Romero Fuster, Ruas & Tari 2014](https://doi.org/10.1142/9108), *Differential Geometry from a Singularity Theory Viewpoint*; [Saji, Umehara & Yamada 2009](https://doi.org/10.4007/annals.2009.169.491), *The geometry of fronts*; [Whitney 1955](https://doi.org/10.2307/1970070), *On Singularities of Mappings of Euclidean Spaces. I. Mappings of the Plane into the Plane*


### Intrinsic Singular Curves, Lines of Curvature, and Cuspidal-Edge Invariants

`PaperLib.Geometry.WaveFront.IntrinsicInvariants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/WaveFront/IntrinsicInvariants.lean) · 28 public theorems · 8 definitions · 1,366 lines

Flags: 5 formalization caveats

This module establishes the coordinate-free singular-curve, line-of-curvature, and cuspidal-edge invariant infrastructure on smooth wave fronts under standard Lean axioms:

1. **Singular curves, 1D jet/contact reparametrization, and lines of curvature**:
- `WaveFront.IsSingularCurveAt`: regular smooth curve parametrizing the singular locus `signedAreaDensity f ν = 0` through `p`, with existence (`IsFrontalOn.exists_isSingularCurveAt`) and adapted-chart horizontal decomposition (`IsFirstKindAdapted.singularCurve_chart_decomp`).
- `WaveFront.iteratedDeriv_comp_vanishing`, `WaveFront.hasAkSingularityAt_comp_iff`, `WaveFront.deriv_comp_ne_zero_iff`, and `WaveFront.eventually_comp_diffeo1d_iff`: invariance of arbitrary-order 1D vanishing jets, $A_k$ singularities, and germ predicates under smooth 1D reparametrizations `τ` with `deriv τ t₀ ≠ 0`.
- `WaveFront.IsLineOfCurvatureAt`: Rodrigues' characterization of a curve on a frontal whose image is a line of curvature, proved equivalent along a cuspidal edge to local vanishing of the cusp-directional torsion (`IsFirstKindAdapted.isLineOfCurvatureAt_iff_ceKappaT_eq_zero`).
2. **Chart invariance and canonical coordinate-free cuspidal-edge invariants**:
- `WaveFront.IsFirstKindAdapted.ceKappaS_eq_tripleProduct3_on_axis` and `WaveFront.ceInvariants_chart_eq_on_axis`: exact equality of `ceKappaNu`, `ceKappaS`, `ceKappaC`, `ceKappaT`, and `ceKappaI` across positively oriented first-kind adapted charts.
- `WaveFront.frontKappaNu`, `WaveFront.frontKappaS`, `WaveFront.frontKappaC`, `WaveFront.frontKappaT`, `WaveFront.frontKappaI`: canonical coordinate-free cuspidal-edge invariants at `p : ℝ²`, with `IsFirstKindAdapted.frontInvariants_eq_on_axis` and singular-curve jet/contact transport lemmas, plus standard Lean axioms positive and negative witnesses.

**Main declarations**

- `WaveFront.IsSingularCurveAt`, `WaveFront.IsLineOfCurvatureAt`, `WaveFront.HasFirstKindFrontGermAt`
- `WaveFront.frontKappaNu`, `WaveFront.frontKappaS`, `WaveFront.frontKappaC`, `WaveFront.frontKappaT`, `WaveFront.frontKappaI`
- `WaveFront.ceInvariants_chart_eq_on_axis`, `WaveFront.IsFirstKindAdapted.frontInvariants_eq_on_axis`
- `WaveFront.IsFrontOn.frontKappaC_ne_zero`, `WaveFront.IsFrontOn.frontKappaI_eq_mul_of_deriv_frontKappaNu_eq_zero`

**Sources**: [Arnold 1990](https://doi.org/10.1007/978-94-011-3330-2), *Singularities of Caustics and Wave Fronts*; [Izumiya, Romero Fuster, Ruas & Tari 2014](https://doi.org/10.1142/9108), *Differential Geometry from a Singularity Theory Viewpoint*; [de Fátima Martins & Saji 2015](https://doi.org/10.4153/cjm-2015-011-5), *Geometric Invariants of Cuspidal Edges*; [Saji, Umehara & Yamada 2009](https://doi.org/10.4007/annals.2009.169.491), *The geometry of fronts*


### Planar Moving Frames, Within-Set Regular Plane Curves, and Legendre Curves

`PaperLib.Geometry.WaveFront.LegendreCurve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/WaveFront/LegendreCurve.lean) · 124 public theorems · 12 definitions · 1,174 lines

Develops the differential geometry of planar moving frames, within-set regular plane curves, and smooth Legendre curves and frontals in the unit tangent bundle $\mathbb{R}^2 \times S^1$ over the Euclidean plane `EuclideanSpace ℝ (Fin 2)` on top of `PaperLib.Geometry.Euclidean.PlanarCurve`:

1. **Within-set calculus and linear-algebraic extensions for `rot90`, `planarCross`, and `planarRot`**: within-set and smoothness rules for `EuclideanGeometry.rot90`, compatibility of `EuclideanGeometry.planarCross` with `LinearMap.det`, inner-product and composition identities for `EuclideanGeometry.planarRot`, `uniqueDiffOn_of_convex_nontrivial`, and existence of a smooth angle lift `exists_contDiffOn_planarRot_eq` between any two smooth unit vector fields on a nontrivial convex real set.
2. **Within-set regular plane curves and Frenet equations on intervals**: `IsRegularPlaneCurveOn`, unit tangent `regularTangent`, unit normal `regularNormal`, within-set signed curvature `planarSignedCurvatureOn` (bridged via `planarSignedCurvatureOn_univ` and `planarSignedCurvatureOn_of_mem_interior` to `EuclideanGeometry.planarSignedCurvature`), general-speed and unit-speed Frenet equations, and differentiation of rotated frame fields.
3. **Legendre curves, planar frontals, and curvature comparison**: `IsLegendreCurveOn`, `IsPlanarFrontalOn`, coframe vector `legendreMu`, Legendre curvature invariants $(\ell, \beta) = (\mathrm{legendreL}, \mathrm{legendreBeta})$, Legendre Frenet formulas, singular-point and inflection-point characterizations (`IsLegendreInflectionAt`), normal-sign reversal, open-neighborhood `deriv` bridges, the curvature relation $\ell = \kappa |\beta|$ on regular loci, and concrete regular and singular frontal witnesses (unit circle and circle involute).

**Main declarations**

- `EuclideanGeometry.hasDerivWithinAt_rot90_comp`, `EuclideanGeometry.derivWithin_rot90_comp`, `EuclideanGeometry.contDiffOn_rot90_comp`, `EuclideanGeometry.planarCross_comp_linearMap`, `EuclideanGeometry.planarRot_planarRot`, `EuclideanGeometry.inner_planarRot_self`, `EuclideanGeometry.contDiffOn_planarRot`.
- `LegendreCurve.uniqueDiffOn_of_convex_nontrivial`, `LegendreCurve.exists_contDiffOn_planarRot_eq`.
- `LegendreCurve.IsRegularPlaneCurveOn`, `LegendreCurve.regularTangent`, `LegendreCurve.regularNormal`, `LegendreCurve.planarSignedCurvatureOn`, `LegendreCurve.planarSignedCurvatureOn_univ`, `LegendreCurve.planarSignedCurvatureOn_of_mem_interior`, `LegendreCurve.IsRegularPlaneCurveOn.derivWithin_regularTangent`, `LegendreCurve.IsRegularPlaneCurveOn.derivWithin_regularNormal`, `LegendreCurve.IsRegularPlaneCurveOn.derivWithin_planarRot_regularTangent_of_unitSpeed`.
- `LegendreCurve.IsLegendreCurveOn`, `LegendreCurve.IsPlanarFrontalOn`, `LegendreCurve.legendreMu`, `LegendreCurve.legendreL`, `LegendreCurve.legendreBeta`, `LegendreCurve.IsLegendreInflectionAt`, `LegendreCurve.IsLegendreCurveOn.neg_normal`, `LegendreCurve.IsRegularPlaneCurveOn.isLegendreCurveOn_regularNormal`, `LegendreCurve.IsLegendreCurveOn.legendreL_eq_planarSignedCurvatureOn_mul_abs_beta`, `LegendreCurve.unitCircle`, `LegendreCurve.circleInvolute`.

**Sources**: [Arnold 1990](https://doi.org/10.1007/978-94-011-3330-2), *Singularities of Caustics and Wave Fronts*; [Arnold, Gusein-Zade & Varchenko 1985](https://doi.org/10.1007/978-1-4612-5154-5), *Singularities of Differentiable Maps*; [Izumiya, Romero Fuster, Ruas & Tari 2014](https://doi.org/10.1142/9108), *Differential Geometry from a Singularity Theory Viewpoint*; [Bruce & Gaffney 1982](https://doi.org/10.1112/jlms/s2-26.3.465), *Simple Singularities of Mappings C, 0 → C2 , 0*; [Saji, Umehara & Yamada 2009](https://doi.org/10.4007/annals.2009.169.491), *The geometry of fronts*


### Legendre Curvature Criteria for Planar Cusp Singularities

`PaperLib.Geometry.WaveFront.LegendreCuspCriteria` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/WaveFront/LegendreCuspCriteria.lean) · 25 public theorems · 6 definitions · 1,462 lines

Develops local smooth $\mathcal{A}$-equivalence of planar curve germs and proves necessary and sufficient Legendre curvature recognition criteria for the four foundational cusp singularities of smooth Legendre curves in the unit tangent bundle of the Euclidean plane `EuclideanSpace ℝ (Fin 2)` (following Bruce and Gaffney 1982, Porteous 2001, and Fukunaga and Takahashi 2013), proved strictly under standard Lean axioms:

1. **Local smooth $\mathcal{A}$-equivalence and cusp models**: `IsCurveAEquivAt`, reflexivity, symmetry, transitivity, germ congruence, the monomial cusp normal forms `cuspModel i j t = (t ^ i, t ^ j)`, and `IsCuspTypeAt i j γ t₀`.
2. **Necessary and sufficient Legendre curvature cusp criteria**: complete bidirectional (`↔`) characterizations at any interior parameter `t₀ ∈ interior I` of a smooth Legendre curve `(γ, ν)` in terms of `legendreL I ν` and `legendreBeta I γ ν` for:
- $3/2$-cusps (`(2, 3)`-cusps): `isThreeTwoCusp_iff`,
- $5/2$-cusps (`(2, 5)`-cusps): `isFiveTwoCusp_iff`,
- $4/3$-cusps (`(3, 4)`-cusps): `isFourThreeCusp_iff`,
- $5/3$-cusps (`(3, 5)`-cusps): `isFiveThreeCusp_iff`.
3. **Canonical Legendre lifts, circle involute cusp, and mutual exclusivity**: canonical global Legendre normal lifts `cuspModelNormal i j` for `1 ≤ i < j` (`isLegendreCurveOn_cuspModel`), verification that `circleInvolute` has a $(2, 3)$-cusp at `0` (`isThreeTwoCusp_circleInvolute_zero`), and pairwise mutual exclusivity of the four cusp types (`not_isCurveAEquivAt_cuspModel`, `IsCuspTypeAt.ne_of_cuspTypes`).

**Main declarations**

- `LegendreCurve.IsCurveAEquivAt`, `LegendreCurve.IsCurveAEquivAt.refl`, `LegendreCurve.IsCurveAEquivAt.symm`, `LegendreCurve.IsCurveAEquivAt.trans`, `LegendreCurve.IsCurveAEquivAt.congr_left`, `LegendreCurve.IsCurveAEquivAt.congr_right`.
- `LegendreCurve.cuspModel`, `LegendreCurve.contDiff_cuspModel`, `LegendreCurve.IsCuspTypeAt`, `LegendreCurve.IsCuspTypeAt.congr`.
- `LegendreCurve.isThreeTwoCusp_iff`, `LegendreCurve.isFiveTwoCusp_iff`, `LegendreCurve.isFourThreeCusp_iff`, `LegendreCurve.isFiveThreeCusp_iff`.
- `LegendreCurve.cuspModelNormal`, `LegendreCurve.isLegendreCurveOn_cuspModel`, `LegendreCurve.isThreeTwoCusp_circleInvolute_zero`, `LegendreCurve.not_isCurveAEquivAt_cuspModel`, `LegendreCurve.IsCuspTypeAt.ne_of_cuspTypes`.

**Sources**: [Arnold 1990](https://doi.org/10.1007/978-94-011-3330-2), *Singularities of Caustics and Wave Fronts*; [Arnold, Gusein-Zade & Varchenko 1985](https://doi.org/10.1007/978-1-4612-5154-5), *Singularities of Differentiable Maps*; [Bruce & Gaffney 1982](https://doi.org/10.1112/jlms/s2-26.3.465), *Simple Singularities of Mappings C, 0 → C2 , 0*; [Izumiya, Romero Fuster, Ruas & Tari 2014](https://doi.org/10.1142/9108), *Differential Geometry from a Singularity Theory Viewpoint*; [Kokubu, Rossman, Saji et al. 2005](https://doi.org/10.2140/pjm.2005.221.303), *Singularities of flat fronts in hyperbolic space*


### Tangent Moving Bases and Relative Curvatures on Frontals (`WaveFront.MovingBase`)

`PaperLib.Geometry.WaveFront.MovingBase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/WaveFront/MovingBase.lean) · 58 public theorems · 20 definitions · 1,271 lines

Develops the theory of **tangent moving bases** (TMBs) $\Omega = (\mathbf{w}_1, \mathbf{w}_2)$ on smooth frontals $\mathbf{x} : U \to \mathbb{R}^3$, their fundamental matrices $(I_\Omega, I\!I_\Omega, \mu_\Omega, \Lambda_\Omega, \alpha_\Omega)$, the $\Omega$-relative curvatures $(\lambda_\Omega, K_\Omega, H_\Omega, k_{1\Omega}, k_{2\Omega})$, and pullback frames $\Omega^h = (\Omega \circ h) Dh$:

1. **Tangent moving bases & induced normal**: `WaveFront.IsTangentMovingBaseOn`, `tmbCross`, `tmbNormal`, `tmbFirstForm`, `tmbSecondForm`, `tmbMu`, `tmbLambda`, `tmbWeingarten`, `tmbDensity`, `tmbRelCurv`, `tmbRelMeanCurv`, `tmbRelPrincipalCurv1`, `tmbRelPrincipalCurv2`, `tmbPrincipalCurv1`, `tmbPrincipalCurv2`, `tmbPullback`.
2. **Decomposition & metric/Weingarten formulas**: $\mathrm{d}\mathbf{x} = \Omega \Lambda_\Omega^\top$, $\mathrm{d}\mathbf{n} = \Omega \mu_\Omega^\top$, $I = \Lambda_\Omega I_\Omega \Lambda_\Omega^\top$, $I\!I_\Omega^{\mathrm{surf}} = \Lambda_\Omega I\!I_\Omega$, the $I$-self-adjointness $\alpha_\Omega I = I \alpha_\Omega^\top = -\lambda_\Omega I\!I$ on $U$, nonnegativity $H_\Omega^2 - \lambda_\Omega K_\Omega \ge 0$, and the regular-point bridges $K_\Omega = \lambda_\Omega K$, $H_\Omega = \lambda_\Omega H$, $k_{i\Omega} = \lambda_\Omega k_i$.
3. **Front characterization & parallel-surface determinant trace formula**: $\det(\Lambda_\Omega^\top + t \mu_\Omega^\top) = \lambda_\Omega - 2t H_\Omega + t^2 K_\Omega$ and the pointwise Legendrian immersion criterion $(K_\Omega, H_\Omega) \neq (0, 0)$ along $\Sigma(\mathbf{x})$.

**Main declarations**

- `WaveFront.IsTangentMovingBaseOn`, `WaveFront.tmbCross`, `WaveFront.tmbNormal`, `WaveFront.tmbFirstForm`, `WaveFront.tmbSecondForm`, `WaveFront.tmbMu`, `WaveFront.tmbLambda`, `WaveFront.tmbWeingarten`, `WaveFront.tmbDensity`, `WaveFront.tmbRelCurv`, `WaveFront.tmbRelMeanCurv`, `WaveFront.tmbRelPrincipalCurv1`, `WaveFront.tmbRelPrincipalCurv2`, `WaveFront.tmbPrincipalCurv1`, `WaveFront.tmbPrincipalCurv2`, `WaveFront.tmbPullback`.
- `WaveFront.IsTangentMovingBaseOn.firstFundForm_eq`, `WaveFront.IsTangentMovingBaseOn.secondFundForm_eq`, `WaveFront.IsTangentMovingBaseOn.tmbWeingarten_mul_firstFundForm_eq`, `WaveFront.IsTangentMovingBaseOn.tmbWeingarten_mul_firstFundForm_isSymm`, `WaveFront.IsTangentMovingBaseOn.tmbWeingarten_eq_smul_of_tmbDensity_ne_zero`, `WaveFront.IsTangentMovingBaseOn.sq_tmbRelMeanCurv_sub_nonneg`, `WaveFront.IsTangentMovingBaseOn.tmbRelPrincipalCurv_eq_mul`.
- `WaveFront.det_add_smul_tmbMu`, `WaveFront.IsTangentMovingBaseOn.legendrian_at_iff_of_tmbDensity_eq_zero`.

**Sources**: [do Carmo 1992](https://doi.org/10.1007/978-1-4757-2201-7), *Riemannian Geometry*; [Arnold 1990](https://doi.org/10.1007/978-94-011-3330-2), *Singularities of Caustics and Wave Fronts*; [Saji, Umehara & Yamada 2009](https://doi.org/10.4007/annals.2009.169.491), *The geometry of fronts*; [Izumiya, Romero Fuster, Ruas & Tari 2014](https://doi.org/10.1142/9108), *Differential Geometry from a Singularity Theory Viewpoint*; [Martins, Saji, Umehara & Yamada 2016](https://doi.org/10.1007/978-4-431-56021-0_14), *Behavior of Gaussian Curvature and Mean Curvature Near Non-degenerate Singular Points on Wave Fronts*


### Planar Multivariable Calculus for Wave Fronts and Singularities

`PaperLib.Geometry.WaveFront.PlanarCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/WaveFront/PlanarCalculus.lean) · 88 public theorems · 12 definitions · 1,042 lines

Reusable planar multivariable calculus on $\mathbb{R}^2 = \mathrm{EuclideanSpace}\,\mathbb{R}\,(\mathrm{Fin}\,2)$ for wave fronts, singular surfaces, and contact orders.

**Main declarations**

- **Coordinate partials**: `WaveFront.partialU`, `WaveFront.partialV`, `WaveFront.partialU_eq_paramTangent`, `WaveFront.fderiv_eq_partialU_add_partialV`, `WaveFront.partialU_eq_deriv`, `WaveFront.partialU_cross3`, `WaveFront.partialU_tripleProduct3`, `ContDiffAt.partialU`, `WaveFront.partialU_partialV_eq_partialV_partialU` (and `V`/3rd-order).
- **Directional derivatives**: `WaveFront.dirDeriv`, `WaveFront.iterDirDeriv`, `ContDiffAt.iterDirDeriv`, vanishing-jet multiplicative & vector-field rescaling up to order 3 (`WaveFront.iterDirDeriv_three_mul_of_eq_zero`, `WaveFront.iterDirDeriv_three_smul_field_of_eq_zero`), and horizontal reductions (`WaveFront.dirDeriv_horiz`, `WaveFront.iterDirDeriv_two_horiz`, `WaveFront.iterDirDeriv_three_horiz`).
- **Planar Hessian & Jacobian**: `WaveFront.planarHessian`, `WaveFront.planarHessian_isSymm`, `WaveFront.planarHessian_mul_of_critical`, `WaveFront.planarHessian_comp_of_critical`, `WaveFront.planarHessianCorank` (coranks 0, 1, 2), `WaveFront.planarJacDet`, `WaveFront.planarJacDet_comp`, `WaveFront.IsPlanarCorankOneAt`.
- **Vertical smooth Hadamard factorization**: `WaveFront.verticalFactor`, `WaveFront.verticalFactor_mul_eq`, `WaveFront.verticalFactor_on_line`, `WaveFront.contDiffOn_verticalFactor`.
- **Contact order & $A_k$ singularities**: `WaveFront.HasAkSingularityAt`, `WaveFront.HasPointContactAt`, `WaveFront.HasAtLeastPointContactAt`, `WaveFront.hasPointContactAt_iff_hasAkSingularityAt`, and polynomial witnesses.

**Sources**: [Golubitsky & Guillemin 1973](https://doi.org/10.1007/978-1-4615-7904-5), *Stable Mappings and Their Singularities*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Whitney 1955](https://doi.org/10.2307/1970070), *On Singularities of Mappings of Euclidean Spaces. I. Mappings of the Plane into the Plane*; [Saji, Umehara & Yamada 2009](https://doi.org/10.4007/annals.2009.169.491), *The geometry of fronts*


### Corank-One Graph Reduction and Higher Planar Jet Normalizations

`PaperLib.Geometry.WaveFront.PlanarHigherSetup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/WaveFront/PlanarHigherSetup.lean) · 10 public theorems · 3 definitions · 1,187 lines

Smooth corank-`1` graph reduction and coordinate normalizations of higher-order jets for planar map germs satisfying the intrinsic Whitney–Rieger–Saji differential criteria, proved under standard Lean axioms:

1. **Corank-`1` graph reduction** (`WaveFront.exists_corankOne_graph_reduction`): every $C^\infty$ planar map germ `g : ℝ² → ℝ²` of corank `1` at `p` is locally $C^\infty$ $\mathcal{A}$-equivalent at `(p, 0)` to a graph germ `(u, v) ↦ (u, h(u, v))` with `h 0 = 0` and `partialV h 0 = 0`.
2. **Cusp jet normalization** (`WaveFront.isPlanarCusp_normalized`): every smooth germ satisfying `SatisfiesPlanarCuspCriterionAt g p` reduces to `(u, v) ↦ (u, h(u, v))` with `h(u, 0) = 0`, `h_v(0) = h_{vv}(0) = 0`, `h_{vvv}(0) ≠ 0`, and `h_{uv}(0) ≠ 0`.
3. **Swallowtail jet normalization** (`WaveFront.isPlanarSwallowtail_normalized`): every smooth germ satisfying `SatisfiesPlanarSwallowtailCriterionAt g p` reduces to `(u, v) ↦ (u, h(u, v))` with `h(u, 0) = 0`, `h_v(u, 0) = u` near `0`, `h_{vv}(0) = h_{vvv}(0) = 0`, and `h_{vvvv}(0) = 24`.
4. **Lips and beaks jet normalizations** (`WaveFront.isPlanarLips_normalized`, `WaveFront.isPlanarBeaks_normalized`): every smooth germ satisfying `SatisfiesPlanarLipsCriterionAt g p` (resp. `SatisfiesPlanarBeaksCriterionAt g p`) reduces to `(u, v) ↦ (u, h(u, v))` with `h(u, 0) = 0`, `h_v(0) = h_{uv}(0) = h_{vv}(0) = h_{uvv}(0) = 0`, `h_{vvv}(0) = 6`, and `h_{uuv}(0) = 2` (resp. `h_{uuv}(0) = -2`).
5. **Non-vacuity witnesses** (`WaveFront.planarCuspModel_higherSetup_witness`, `WaveFront.planarSwallowtailModel_higherSetup_witness`, `WaveFront.planarLipsModel_higherSetup_witness`, `WaveFront.planarBeaksModel_higherSetup_witness`, `WaveFront.swappedCusp_higherSetup_witness`).

**Main declarations**

- `WaveFront.exists_corankOne_graph_reduction`
- `WaveFront.isPlanarCusp_normalized`
- `WaveFront.isPlanarSwallowtail_normalized`
- `WaveFront.isPlanarLips_normalized`
- `WaveFront.isPlanarBeaks_normalized`
- `WaveFront.planarCuspModel_higherSetup_witness`, `WaveFront.planarSwallowtailModel_higherSetup_witness`, `WaveFront.planarLipsModel_higherSetup_witness`, `WaveFront.planarBeaksModel_higherSetup_witness`, `WaveFront.swappedCusp_higherSetup_witness`

**Sources**: [Golubitsky & Guillemin 1973](https://doi.org/10.1007/978-1-4615-7904-5), *Stable Mappings and Their Singularities*; [Arnold, Gusein-Zade & Varchenko 1985](https://doi.org/10.1007/978-1-4612-5154-5), *Singularities of Differentiable Maps*; [Whitney 1955](https://doi.org/10.2307/1970070), *On Singularities of Mappings of Euclidean Spaces. I. Mappings of the Plane into the Plane*; [Saji, Umehara & Yamada 2009](https://doi.org/10.4007/annals.2009.169.491), *The geometry of fronts*


### $\mathcal{A}$-Invariance of Planar Jet Criteria and Whitney's Fold Recognition Theorem

`PaperLib.Geometry.WaveFront.PlanarRecognition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/WaveFront/PlanarRecognition.lean) · 35 public theorems · 1 definitions · 1,280 lines

This module proves under standard Lean axioms:

1. Smooth inverse-function construction of local diffeomorphisms (`OpenPartialHomeomorph ℝ² ℝ²`) from nonvanishing planar Jacobian determinants `planarJacDet Φ p ≠ 0`.
2. Full local smooth $\mathcal{A}$-invariance (`IsPlanarAEquivAt`) of `IsPlanarCorankOneAt` and all five Whitney–Rieger–Saji differential criteria (`SatisfiesPlanarFoldCriterionAt` through `SatisfiesPlanarBeaksCriterionAt`), yielding standard Lean axioms necessity of the jet criteria for fold, cusp, swallowtail, lips, and beaks map germs, negative witnesses, and pairwise disjointness.
3. **Whitney's Fold Recognition Theorem** (`isPlanarFoldAt_iff_satisfiesPlanarFoldCriterionAt` and `isGaussFoldAt_iff_of_identifier_null`): a $C^\infty$ planar map germ is locally $\mathcal{A}$- equivalent to `(u, v) ↦ (u, v^2)` if and only if it satisfies the intrinsic fold criterion.
4. **Hypothesis-sharpness witness** (`gooseModel`, `(u, v) ↦ (u, v^4 + u v^2)`): a corank-1 smooth planar map germ with `dΛ(0) = 0` and `det(Hess Λ(0)) < 0` that fails `η² Λ(0) ≠ 0` and is not a beaks singularity.

**Main declarations**

- `WaveFront.IsPlanarAEquivAt.satisfiesPlanarFoldCriterionAt`.. `WaveFront.IsPlanarAEquivAt.satisfiesPlanarBeaksCriterionAt`
- `WaveFront.isPlanarFoldAt_iff_satisfiesPlanarFoldCriterionAt`, `WaveFront.isPlanarFoldAt_iff_of_identifier_null`, `WaveFront.isGaussFoldAt_iff_of_identifier_null`
- `WaveFront.gooseModel`, `WaveFront.gooseModel_beaks_sharpness`

**Sources**: [Golubitsky & Guillemin 1973](https://doi.org/10.1007/978-1-4615-7904-5), *Stable Mappings and Their Singularities*; [Arnold, Gusein-Zade & Varchenko 1985](https://doi.org/10.1007/978-1-4612-5154-5), *Singularities of Differentiable Maps*; [Whitney 1955](https://doi.org/10.2307/1970070), *On Singularities of Mappings of Euclidean Spaces. I. Mappings of the Plane into the Plane*; [Saji, Umehara & Yamada 2009](https://doi.org/10.4007/annals.2009.169.491), *The geometry of fronts*


### Coordinate-Free Principal Curvature, Ridge Invariance, and Diffeomorphism Transport

`PaperLib.Geometry.WaveFront.PrincipalCurvature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/WaveFront/PrincipalCurvature.lean) · 33 public theorems · 2 definitions · 1,161 lines

This module establishes local diffeomorphism invariance of Gauss-map, function-germ, Hessian, and curve-contact invariants, together with the coordinate-free existence and uniqueness theory of smooth bounded principal curvatures, principal vector fields, and ridge points at non-degenerate singular points of smooth wave fronts in $\mathbb{R}^3$ (all under standard Lean axioms).

**Main declarations**

- `WaveFront.IsBoundedPrincipalPairAt`: coordinate-free characterization of a smooth bounded principal curvature $\kappa$ and nonvanishing smooth principal vector field $V$ at $p$ via the Rodrigues equation $d\nu_q(V(q)) + \kappa(q)\,df_q(V(q)) = 0$ near $p$.
- `WaveFront.frontMeanCurvNumer`: the smooth density $-(\det(\nu_u, f_v, \nu) + \det(f_u, \nu_v, \nu))$ whose quotient by `signedAreaDensity` is $2 H = \kappa + \tilde\kappa$ on regular points.
- `WaveFront.IsGaussFoldAt.comp_diffeo_iff`..`WaveFront.IsGaussBeaksAt.comp_diffeo_iff`, `WaveFront.IsD4PlusAt.comp_diffeo_iff`..`WaveFront.IsD4At.comp_diffeo_iff`, `WaveFront.planarHessian_comp_diffeo_invariants`, `WaveFront.hasPointContactAt_comp_diffeo_iff`.
- `WaveFront.IsFrontOn.exists_isBoundedPrincipalPairAt` and `WaveFront.IsFrontOn.isBoundedPrincipalPairAt_unique`.
- `WaveFront.IsFrontOn.ridge_invariance_of_isBoundedPrincipalPairAt` and `WaveFront.ridge_pullback_diffeo_iff`.

**Sources**: [do Carmo 1992](https://doi.org/10.1007/978-1-4757-2201-7), *Riemannian Geometry*; [Izumiya, Romero Fuster, Ruas & Tari 2014](https://doi.org/10.1142/9108), *Differential Geometry from a Singularity Theory Viewpoint*; [Saji, Umehara & Yamada 2009](https://doi.org/10.4007/annals.2009.169.491), *The geometry of fronts*; [Martins, Saji, Umehara & Yamada 2016](https://doi.org/10.1007/978-4-431-56021-0_14), *Behavior of Gaussian Curvature and Mean Curvature Near Non-degenerate Singular Points on Wave Fronts*; [de Fátima Martins & Saji 2015](https://doi.org/10.4153/cjm-2015-011-5), *Geometric Invariants of Cuspidal Edges*


### Second-Kind Adapted Wave Fronts (`WaveFront.SecondKind`)

`PaperLib.Geometry.WaveFront.SecondKind` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/WaveFront/SecondKind.lean) · 35 public theorems · 15 definitions · 1,364 lines

Flags: 1 formalization caveat

Complete differential geometry of wave fronts in a second-kind adapted coordinate system around a non-degenerate singular point of the second kind ($f_u + \varepsilon(u) f_v = (v - v_0) h$, $\varepsilon(u_0) = 0$, $\det(h, f_v, \nu) > 0$):

1. **Adapted fundamental forms & Weingarten equations**: `WaveFront.skE`, `WaveFront.skF`, `WaveFront.skG`, `WaveFront.skDet`, `WaveFront.skL`, `WaveFront.skM`, `WaveFront.skN`, positivity of $\hat{E}\hat{G}-\hat{F}^2$, nonvanishing of $\hat{L}(p) \neq 0$ (front condition), and Weingarten equations for $\nu_u, \nu_v$ in $\{h, f_v\}$.
2. **Principal curvatures, Gauss identifier, and principal vector field**: `WaveFront.skA`, `WaveFront.skB`, `WaveFront.skSignedB`, `WaveFront.skKappa`, `WaveFront.skKappaHat`, `WaveFront.skKappaTilde`, `WaveFront.skGaussCurv`, `WaveFront.skPrincipalV`, smoothness of $\kappa, \hat{\kappa}, \bm{V}$, exact factorization $\Lambda = K \lambda = \kappa \hat{\kappa}$ with $\hat{\kappa}(p) \neq 0$, nonvanishing of $d\nu(p)$, that $\kappa$ is a smooth identifier of the Gauss map, sign change of $\tilde{\kappa}$, and proof that $\bm{V}$ is a smooth extended null vector field of $\nu$ along $S(\nu) = \{\kappa = 0\}$.
3. **First-order jets at parabolic points & extended height function 3-jet**: exact formulas $\kappa(p) = \hat{N}(p)/\hat{G}(p)$, $\partial_u \kappa(p) = \hat{N}_u(p)/\hat{G}(p)$, $\partial_v \kappa(p) = (\hat{L}(p)\hat{N}_v(p) - \hat{M}(p)^2)/(\hat{G}(p)\hat{L}(p))$, $\bm{V}\kappa(p) = (\hat{L}(p)\hat{N}_v(p) - \hat{M}(p)(\hat{N}_u(p) + \hat{M}(p)))/\hat{G}(p)$, and the exact 3-jet of the extended height function $\phi(q) = \langle f(q) - f(p), \nu(p)\rangle$ at a parabolic point ($\phi_{uuu} = 0$, $\phi_{uuv} = \hat{L}$, $\phi_{uvv} = 2\hat{M}$, $\phi_{vvv} = \hat{N}_v - \frac{\hat{M}}{\hat{L}}(\hat{N}_u - 2\hat{M})$).

**Main declarations**

- `WaveFront.skE`, `WaveFront.skF`, `WaveFront.skG`, `WaveFront.skDet`, `WaveFront.skL`, `WaveFront.skM`, `WaveFront.skN`.
- `WaveFront.skKappa`, `WaveFront.skKappaHat`, `WaveFront.skKappaTilde`, `WaveFront.skGaussCurv`, `WaveFront.skPrincipalV`.
- `WaveFront.IsSecondKindAdapted.weingarten_equations`, `WaveFront.IsSecondKindAdapted.gaussIdentifier_eq_skKappa_mul_skKappaHat`, `WaveFront.IsSecondKindAdapted.fderiv_normal_ne_zero`, `WaveFront.IsSecondKindAdapted.isPlanarIdentifierAt_skKappa`, `WaveFront.IsSecondKindAdapted.skKappaTilde_sign_change`, `WaveFront.IsSecondKindAdapted.isPlanarNullFieldAt_skPrincipalV`, `WaveFront.IsSecondKindAdapted.dirDeriv_skPrincipalV_skKappa_at_parabolic`, `WaveFront.IsSecondKindAdapted.height_threeJet_at_parabolic`.
- `WaveFront.isStronglyAdaptedSecondKind_standardModel`, `WaveFront.not_isSecondKindAdapted_zero`: non-vacuity and negative witnesses.

**Sources**: [Arnold 1990](https://doi.org/10.1007/978-94-011-3330-2), *Singularities of Caustics and Wave Fronts*; [Izumiya, Romero Fuster, Ruas & Tari 2014](https://doi.org/10.1142/9108), *Differential Geometry from a Singularity Theory Viewpoint*; [Martins, Saji, Umehara & Yamada 2016](https://doi.org/10.1007/978-4-431-56021-0_14), *Behavior of Gaussian Curvature and Mean Curvature Near Non-degenerate Singular Points on Wave Fronts*; [Saji, Umehara & Yamada 2009](https://doi.org/10.4007/annals.2009.169.491), *The geometry of fronts*


