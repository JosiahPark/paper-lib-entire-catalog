# Foliation

Area `PaperLib.LowDimTopology.Foliation` of DeepMind's PaperLib: 3 modules, 129 public theorems, 63 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `HolonomyGodbillonVey/GodbillonVeyThurston` | 29 | Codimension-One Foliations, Godbillon–Vey Invariant, Reeb Stability, and Thurston Stability |
| `TischlerThurstonEuler/HaefligerBasicCohomology` | 67 | Haefliger's Analytic Obstruction and Basic Cohomology of Foliations |
| `TischlerThurstonEuler/TischlerMilnorWood` | 33 | Tischler Fibrations and the Milnor–Wood Euler Bound |

### Codimension-One Foliations, Godbillon–Vey Invariant, Reeb Stability, and Thurston Stability

`PaperLib.LowDimTopology.Foliation.HolonomyGodbillonVey.GodbillonVeyThurston` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Foliation/HolonomyGodbillonVey/GodbillonVeyThurston.lean) · 29 public theorems · 24 definitions · 1,437 lines

Differential-form, cohomological, and germinal-holonomy theory of transversely orientable codimension-one foliations under standard Lean axioms: Frobenius integrability, Godbillon–Vey exactness/naturality, Roussarie's `SL(2, ℝ)` coframe on `TauCeti.SL2Tilde`, and germinal holonomy (`DiffGermAtZero`, Reeb/Thurston `C¹` stability, linear-holonomy criterion, suspension witness).

**Public declarations** (extracted from source; the module docstring lists none)

`IsIntegrableOneForm`, `isIntegrableOneForm_def`, `isIntegrableOneForm_iff`, `isIntegrableOneForm_funSMul_iff`, `isIntegrableOneForm_mpullback`, `isIntegrableOneForm_iff_exists_wedge`, `isIntegrableOneForm_iff_exists_wedge_of_riemannian`, `isIntegrableOneForm_iff_isInvolutiveDistribution`, `not_isIntegrableOneForm_standardContactForm`, `godbillonVeyThreeForm_closed_gaugeExact`, `godbillonVeyCohomologyClass`, `godbillonVeyCohomologyClass_def`, `godbillonVeyCohomologyClass_eq_of_eq_wedge`, `godbillonVeyCohomologyClass_map`, `SL2MaurerCartanCoframe`, `SL2MaurerCartanCoframe.isIntegrableOneForm_thetaE`, `godbillonVeyCohomologyClass_ne_zero_of_coframe`, `roussarieSL2TildeCoframe`, `roussarieSL2Tilde_godbillonVey_nontrivial`, `IsLocalDiffAtZero`, `isLocalDiffAtZero_def`, `isLocalDiffAtZero_iff`, `DiffGermAtZero`, `DiffGermAtZero.ext`, `DiffGermAtZero.ofFun`, `DiffGermAtZero.germ_ofFun`, `DiffGermAtZero.mul`, `DiffGermAtZero.one`, `DiffGermAtZero.inv`, `DiffGermAtZero.one_germ`, `DiffGermAtZero.ofFun_mul`, `linearDerivativeHom`, `linearDerivativeHom_ofFun`, `DiffGermAtZeroPos`, `mem_diffGermAtZeroPos_iff`, `torsion_diffGermAtZeroPos_eq_one`, `card_le_two_of_finite_subgroup_diffGermAtZero`, `reebStability_finiteHolonomy`, `thurstonStability_trivial_of_fg_hom_trivial`, `firstCohomology_nontrivial_linearHolonomy` …

**Literature-linked results**

- *theorem, close match* — Well-definedness of the Godbillon-Vey class: eta wedge d(eta) is closed, and its de Rham class is unchanged when eta is modified by a multiple of omega or omega is rescaled by a nowhere-vanishing function, and it is natural under pullback. (3 declarations; Bott 1972)
- *theorem, narrower than source* — Thurston's generalization of Reeb stability: a finitely generated group with no nontrivial homomorphism to the reals has no nontrivial homomorphism to germs of C^1 diffeomorphisms with trivial linear part; the Lean statement is the case of orientation-preserving germs in transverse dimension one. (1 declaration; Thurston 1974)

**Sources**: [Candel & Conlon 2000](https://doi.org/10.1090/gsm/023), *Foliations I*; [Camacho & Lins Neto 1985](https://doi.org/10.1007/978-1-4612-5292-4), *Geometric Theory of Foliations*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Bott 1972](https://doi.org/10.1007/bfb0058509), *Lectures on characteristic classes and foliations*; [Thurston 1972](https://doi.org/10.1090/s0002-9904-1972-12975-6), *Noncobordant foliations of S^3*; [Thurston 1974](https://doi.org/10.1016/0040-9383(74)90025-1), *A generalization of the Reeb stability theorem*


### Haefliger's Analytic Obstruction and Basic Cohomology of Foliations

`PaperLib.LowDimTopology.Foliation.TischlerThurstonEuler.HaefligerBasicCohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Foliation/TischlerThurstonEuler/HaefligerBasicCohomology.lean) · 67 public theorems · 25 definitions · 1,493 lines

This module develops two foundational pillars of smooth foliation theory on manifolds under standard Lean axioms:

1. **Haefliger's analytic obstruction and the smooth Reeb contrast**: symmetric one-sided transverse holonomy germs, real-analytic rigidity via the identity theorem, `C¹` transversals (and their codimension-one normal complement property), coupled leaf-tangent holonomy transport rectangles, canonical transverse real-analytic foliation atlases (`TransverseAnalyticAtlas`) and atlas-compatible analytic transversals, the theorem that holonomy along an analytic transversal is real-analytic at `0`, the resulting analytic obstruction to one-sided holonomy, the global compact exact-foliation obstruction, the sharp `C^∞` Reeb holonomy contrast, and holonomy rigidity on the vertical product foliation of `ℝ × ℝ`.
2. **Basic cohomology of foliations**: horizontal and basic differential forms on `TauCeti.Foliation`, Cartan's magic formula characterization, the basic exterior derivative satisfying `d_B ∘ d_B = 0`, basic cohomology `H^k_B(M, 𝓕)` with its canonical map into de Rham cohomology, leafwise constancy of basic 0-forms, and non-trivial basic forms on the vertical foliation of `ℝ × ℝ`.

**Main definitions**

- `PaperLib.LowDimTopology.Foliation.IsOneSidedHolonomyGerm`: a map `h : ℝ → ℝ` equal to the identity on `[0, ε)` or `(-ε, 0]` (`ε > 0`) while failing to be the identity arbitrarily close to `0` on the opposite side.
- `PaperLib.LowDimTopology.Foliation.FoliationTransversal`: a `C¹` curve passing through `x₀` at `0` with velocity transverse to `𝓕.distribution x₀` (spanning a normal complement in codimension one).
- `PaperLib.LowDimTopology.Foliation.FoliationHolonomyTransport`: a `C¹` leaf-tangent loop at `x₀` paired with a 1-parameter leaf-tangent transport rectangle realizing the holonomy return germ along a 1-dimensional transversal `τ`.
- `PaperLib.LowDimTopology.Foliation.TransverseAnalyticAtlas`: an open cover by `C¹` local transverse coordinate submersions whose differential kernels equal `𝓕.distribution` and whose transition cocycles are real-analytic.
- `PaperLib.LowDimTopology.Foliation.TransverseAnalyticAtlas.IsAnalyticTransversal`: a `C¹` transversal whose transverse coordinate in a chart of `𝒜` is real-analytic at `0`.
- `PaperLib.LowDimTopology.Foliation.IsTransverselyAnalyticFoliation`: existence of a transverse real-analytic foliation atlas on `𝓕`.
- `PaperLib.LowDimTopology.Foliation.reebOneSidedHolonomy`: the explicit `C^∞` Reeb one-sided holonomy germ `t ↦ t + expNegInvGlue (-t)`.
- `PaperLib.LowDimTopology.Foliation.verticalLineFoliation`: the product foliation of `ℝ × ℝ` by vertical lines `{x} × ℝ`.
- `PaperLib.LowDimTopology.Foliation.IsHorizontalForm`, `PaperLib.LowDimTopology.Foliation.IsBasicForm`, `PaperLib.LowDimTopology.Foliation.basicForms`: horizontal and basic differential forms for a foliation `𝓕`.
- `PaperLib.LowDimTopology.Foliation.basicExtDeriv`, `PaperLib.LowDimTopology.Foliation.BasicCohomology`, `PaperLib.LowDimTopology.Foliation.basicCohomologyToDeRham`: the basic exterior derivative, basic cohomology spaces `H^k_B(M, 𝓕)`, and the canonical linear map to de Rham cohomology.

**Main results**

- `PaperLib.LowDimTopology.Foliation.not_analyticOnNhd_of_isOneSidedHolonomyGerm`, `PaperLib.LowDimTopology.Foliation.not_analyticAt_zero_of_isOneSidedHolonomyGerm`: real-analytic rigidity of one-sided holonomy germs.
- `PaperLib.LowDimTopology.Foliation.isCompl_distribution_span_velocity_of_codimOne`: in codimension one, any `FoliationTransversal` spans a complement to `𝓕.distribution x₀`.
- `PaperLib.LowDimTopology.Foliation.FoliationHolonomyTransport.sameLeaf_transversal`: genuine leafwise coupling `𝓕.SameLeaf (τ.curve t) (τ.curve (T.holonomy t))` of holonomy transport.
- `PaperLib.LowDimTopology.Foliation.TransverseAnalyticAtlas.analyticAt_holonomy`: holonomy along any `𝒜`-analytic transversal is real-analytic at `0`.
- `PaperLib.LowDimTopology.Foliation.no_oneSidedHolonomy_of_transverseAnalytic`: no `𝒜`-analytic transversal admits a one-sided holonomy germ.
- `PaperLib.LowDimTopology.Foliation.no_exactCodim1Foliation_compact`: global obstruction to globally exact codimension-one foliations on compact nonempty boundaryless manifolds.
- `PaperLib.LowDimTopology.Foliation.contDiff_reebOneSidedHolonomy`, `PaperLib.LowDimTopology.Foliation.isOneSidedHolonomyGerm_reebOneSidedHolonomy`, `PaperLib.LowDimTopology.Foliation.not_analyticAt_zero_reebOneSidedHolonomy`: sharp `C^∞` Reeb contrast.
- `PaperLib.LowDimTopology.Foliation.verticalLineFoliation_holonomy_eventuallyEq_id`: holonomy rigidity on the product vertical foliation of `ℝ × ℝ`.
- `PaperLib.LowDimTopology.Foliation.IsBasicForm.mlieDerivForm_eq_zero`, `PaperLib.LowDimTopology.Foliation.isBasicForm_of_interior_and_mlieDerivForm_eq_zero`: Cartan's magic formula characterization of basic forms.
- `PaperLib.LowDimTopology.Foliation.basicExtDeriv_comp_basicExtDeriv`: `d_B ∘ d_B = 0`.
- `PaperLib.LowDimTopology.Foliation.isBasicForm_zero_const_on_leaf`: every basic 0-form is constant along each leaf of `𝓕`.

**Sources**: [Haefliger 1958](https://doi.org/10.1007/bf02564582), *Structures feuilletées et cohomologie à valeur dans un faisceau de groupoïdes*; [Tondeur 1997](https://doi.org/10.1007/978-3-0348-8914-8), *Geometry of Foliations*


### Tischler Fibrations and the Milnor–Wood Euler Bound

`PaperLib.LowDimTopology.Foliation.TischlerThurstonEuler.TischlerMilnorWood` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Foliation/TischlerThurstonEuler/TischlerMilnorWood.lean) · 33 public theorems · 14 definitions · 1,259 lines

This module develops two foundational pillars of codimension-one foliation theory and flat circle bundles on smooth manifolds under standard Lean axioms:

1. **Tischler's Fibration Theorem**: Maurer–Cartan pullback laws for the angular closed 1-form `circleAngularForm` on `Circle` under pointwise multiplication, inversion, integer powers, and `Circle.exp ∘ h`, together with the integral first cohomology span property and the equivalence between admitting a nowhere-vanishing closed smooth 1-form and admitting a smooth submersion `M → Circle` on compact smooth manifolds with integral first cohomology span.
2. **The Milnor–Wood Inequality**: the oriented principal `S¹`-bundle fundamental group `CircleBundleGroup g e` (with its surjective quotient onto `TauCeti.SurfaceGroup.Orientable`), Wood's commutator oscillation bound on `Units CircleDeg1Lift`, and the sharp Milnor–Wood Euler number bound `|e| ≤ max 0 (2 * (g : ℤ) - 2)` for flat `Homeo⁺(S¹)` holonomy representations, together with flat `e = 0` bundles and a smooth non-trivial commutator in `Units CircleDeg1Lift`.

**Main definitions**

- `PaperLib.LowDimTopology.Foliation.HasIntegralFirstCohomologySpan`: predicate asserting that every closed smooth 1-form on `M` is cohomologous to a real linear combination of pullbacks of `circleAngularClosedForm` along smooth circle-valued maps.
- `PaperLib.LowDimTopology.Foliation.CircleBundleGen`, `PaperLib.LowDimTopology.Foliation.CircleBundleRelIdx`, `PaperLib.LowDimTopology.Foliation.circleBundleRelWord`, `PaperLib.LowDimTopology.Foliation.CircleBundleGroup`: presentation of the fundamental group of the oriented principal `S¹`-bundle of Euler number `e` over the closed oriented genus-`g` surface, together with its universal property `CircleBundleGroup.lift` and quotient map `CircleBundleGroup.toSurfaceGroup`.
- `PaperLib.LowDimTopology.Foliation.circleBundleTrivialHolonomy`: flat trivial-Euler (`e = 0`) circle-bundle holonomy representation for every genus `g`.

**Main results**

- `PaperLib.LowDimTopology.Foliation.tischler_mpullback_circleAngularForm_mul`, `PaperLib.LowDimTopology.Foliation.tischler_mpullback_circleAngularForm_inv`, `PaperLib.LowDimTopology.Foliation.tischler_mpullback_circleAngularForm_zpow`, `PaperLib.LowDimTopology.Foliation.tischler_mpullback_circleAngularForm_circleExp_comp` (and their `SmoothForm` counterparts): Maurer–Cartan pullback laws for `circleAngularForm`.
- `PaperLib.LowDimTopology.Foliation.tischler_hasIntegralFirstCohomologySpan_circle`: the unit circle satisfies `HasIntegralFirstCohomologySpan`.
- `PaperLib.LowDimTopology.Foliation.tischlerTheorem_nonvanishingClosed1Form`: Tischler's fibration theorem on compact smooth manifolds with integral first cohomology span.
- `PaperLib.LowDimTopology.Foliation.milnorWood_commutator_exists_lt_and_gt`, `PaperLib.LowDimTopology.Foliation.milnorWood_commutator_bounds`: Wood's commutator crossing and oscillation bounds in `Units CircleDeg1Lift`.
- `PaperLib.LowDimTopology.Foliation.milnorWood_circleBundle_eulerBound`: the sharp Milnor–Wood inequality `|e| ≤ max 0 (2 * (g : ℤ) - 2)` for flat `Homeo⁺(S¹)` holonomy representations.
- `PaperLib.LowDimTopology.Foliation.milnorWood_exists_nontrivial_commutator`: non-commutativity of `Units CircleDeg1Lift`.

**Literature-linked results**

- *theorem, close match* — Tischler's theorem that a closed manifold carrying a nowhere-vanishing closed one-form fibres over the circle, proved by perturbing the form to one with rational periods. The Lean statement assumes explicitly that closed one-forms are real combinations of pullbacks of the angular form up to exact forms, concludes the existence of a submersion onto the circle, and records the easy converse. (1 declaration; Tischler 1970)
- *theorem, close match* — Wood's inequality: a circle bundle over a closed oriented surface of genus g >= 1 with holonomy in the orientation-preserving homeomorphisms of the circle has Euler number of absolute value at most 2g - 2. The Lean statement is phrased for representations of the bundle group into lifts of circle homeomorphisms sending the fibre class to the unit translation, and gives |e| &lt;= max(0, 2g - 2). (1 declaration; Wood 1971)

**Sources**: [Candel & Conlon 2000](https://doi.org/10.1090/gsm/023), *Foliations I*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Ghys 2001](https://doi.org/10.5169/seals-65441), *Groups acting on the circle*; [Frigerio 2017](https://doi.org/10.1090/surv/227), *Bounded Cohomology of Discrete Groups*; [Tischler 1970](https://doi.org/10.1016/0040-9383(70)90037-6), *On fibering certain foliated manifolds over S^1*; [Scott 1983](https://doi.org/10.1112/blms/15.5.401), *The Geometries of 3-Manifolds*; [Wood 1971](https://doi.org/10.1007/bf02566843), *Bundles with totally disconnected structure group*; [Milnor 1958](https://doi.org/10.1007/bf02564579), *On the existence of a connection with curvature zero*


