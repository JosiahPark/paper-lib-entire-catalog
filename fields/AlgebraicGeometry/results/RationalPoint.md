# Rational Point

Area `PaperLib.AlgebraicGeometry.RationalPoint` of DeepMind's PaperLib: 5 modules, 206 public theorems, 47 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 92 | Relative Valued Points, Rational Points, Base Change, Preimmersions, and Residue-Field Fibers |
| `Henselian` | 24 | Smooth Henselian Lifting of Residue-Field Points |
| `PACCurveCriterion` | 12 | The Fried–Jarden Curve Criterion for Pseudo-Algebraically Closed Fields |
| `Projective` | 58 | Projective Rational Points, the Projective Line, and Valuative Section Extension |
| `PseudoAlgebraicallyClosed` | 20 | Pseudo-Algebraically Closed (PAC) Fields |

### Relative Valued Points, Rational Points, Base Change, Preimmersions, and Residue-Field Fibers

`PaperLib.AlgebraicGeometry.RationalPoint.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RationalPoint/Basic.lean) · 92 public theorems · 26 definitions · 1,005 lines

For `f : X ⟶ S` and `g : T ⟶ S`, `f.ValuedPoint g` is the type of morphisms `x : T ⟶ X` with `x ≫ f = g`. Over `S = Spec k` for a commutative ring `k` and a field `L` over `k`, `a.RationalPoint L` is the type of `L`-rational points of `a : X ⟶ Spec k`, with `Nat.card` equal to `a.numberOfRationalPoints L`.

**Main declarations**

- `AlgebraicGeometry.Scheme.Hom.ValuedPoint`, `AlgebraicGeometry.Scheme.Hom.RationalPoint`, `natCard_rationalPoint`, `ValuedPoint.map`, `ValuedPoint.comap`, `RationalPoint.map`, `RationalPoint.extendScalars`, `rationalPointSpecEquivAlgHom`.
- `valuedPointEquivOfIso`, `rationalPointEquivOfIso`, `valuedPointBaseChangeEquiv`, `baseChangeSectionEquivRationalPoint`, `rationalPointBaseChangeEquiv`, `valuedPointPullbackEquiv`, `rationalPointPullbackEquiv`.
- `exists_lift_of_isPreimmersion`, `range_rationalPointMap_of_isPreimmersion`, `rationalPointSumEquivOfCompl`, `isClosed_setOf_section_eq`, `Scheme.rationalPointEquivSigmaAlgHom`, `Scheme.rationalPointEquivSigmaClosedPointsAlgHom`.

**Sources**: [Poonen 2017](https://doi.org/10.1090/gsm/186), *Rational Points on Varieties*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Esnault 2003](https://doi.org/10.1007/s00222-002-0261-8), *Varieties over a finite field with trivial Chow group of 0-cycles have a rational point*; [Mazur 1972](https://doi.org/10.1007/bf01389815), *Rational points of abelian varieties with values in towers of number fields*


### Smooth Henselian Lifting of Residue-Field Points

`PaperLib.AlgebraicGeometry.RationalPoint.Henselian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RationalPoint/Henselian.lean) · 24 public theorems · 0 definitions · 725 lines

Over a Henselian local ring `(R, 𝔪, κ)` with canonical residue map `π : R →+* κ`, sections of étale algebras lift uniquely from `κ` to `R` (`TauCeti.HenselianLocalRing.comp_bijective` and `TauCeti.HenselianLocalRing.comp_bijective_of_algebra`). Replacing étaleness by smoothness drops uniqueness in positive relative dimension while preserving surjectivity of reduction modulo `𝔪`: locally near the kernel of a `κ`-valued point, a smooth (or pointwise smooth, finitely presented) algebra is standard smooth, factors through an étale algebra over a polynomial ring `R₀[T₁, …, Tₙ]`, lifts polynomial coordinates along the surjection `R → κ`, and lifts the étale tail via `TauCeti.HenselianLocalRing.comp_bijective_of_algebra`.

**Main declarations**

- `HenselianLocalRing.exists_algHom_of_isSmoothAt`, `HenselianLocalRing.exists_algHom_of_mem_smoothLocus`, and `HenselianLocalRing.exists_algHom_self_of_isSmoothAt`: pointwise smooth-locus Henselian lifting for finitely presented algebras over an arbitrary base or over the Henselian local ring itself.
- `HenselianLocalRing.comp_surjective_of_algebra_of_smooth` and `HenselianLocalRing.exists_algHom_of_algebra_of_smooth`: relative smooth Henselian lifting over an arbitrary commutative base ring `R₀`.
- `HenselianLocalRing.comp_ofId_surjective_of_smooth` and `HenselianLocalRing.exists_algHom_of_smooth`: absolute smooth Henselian lifting of residue-field points of smooth `R`-algebras.
- `AlgebraicGeometry.Scheme.closedPoint_eq_of_SpecMap_residue_comp_eq`: closed-point preservation for scheme lifts compatible with `Spec.map (CommRingCat.ofHom (IsLocalRing.residue R))`.
- `AlgebraicGeometry.Scheme.Hom.exists_lift_of_smooth`, `AlgebraicGeometry.Scheme.Hom.exists_lift_of_mem_smoothLocus`, and `AlgebraicGeometry.Scheme.Hom.exists_lift_closedPoint_of_mem_smoothLocus`: lifting residue-field morphisms along smooth morphisms and along the smooth locus of locally finitely presented morphisms.
- `AlgebraicGeometry.Scheme.Hom.surjective_comp_residue_of_smooth`, `AlgebraicGeometry.Scheme.Hom.exists_section_of_residueField_mem_smoothLocus`, and `AlgebraicGeometry.Scheme.Hom.exists_section_iff_residueField_of_smooth`: surjectivity of special-fiber point reduction and residue-field criteria for sections over `Spec R`.
- `AlgebraicGeometry.Scheme.Hom.exists_lift_of_mem_smoothLocus_of_isIso_residueFieldMap`, `AlgebraicGeometry.Scheme.Hom.exists_lift_of_smooth_of_isIso_residueFieldMap`, `AlgebraicGeometry.Scheme.Hom.exists_lift_fromSpecHenselization_of_mem_smoothLocus`, and `AlgebraicGeometry.Scheme.Hom.exists_lift_fromSpecHenselization_of_smooth`: lifting local morphisms from Henselian local rings and scheme henselizations through smooth points with residue-field isomorphism.
- `AlgebraicGeometry.Scheme.exists_injective_maximalIdeal_sections_spec_polynomial`, `AlgebraicGeometry.Scheme.exists_ne_sections_spec_polynomial_powerSeries_rat`, `AlgebraicGeometry.Scheme.infinite_sections_over_residuePoint_spec_polynomial_powerSeries_rat`, `HenselianLocalRing.not_exists_algHom_quotient_X_sq_sub_powerSeries_rat`, `AlgebraicGeometry.Scheme.not_exists_section_quotient_X_sq_sub_powerSeries_rat`, and `AlgebraicGeometry.Scheme.exists_henselian_domain_finitePresentation_residuePoint_no_section`: positive non-uniqueness and singular non-lifting sharpness witnesses over Henselian local rings and `PowerSeries ℚ`.

**Sources**: [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Raynaud 1970](https://doi.org/10.1007/bfb0069571), *Anneaux locaux henséliens*; [Artin 1969](https://doi.org/10.1007/bf02684596), *Algebraic approximation of structures over complete local rings*; [Grothendieck 1965](https://doi.org/10.1007/bf02684322), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Seconde partie*


### The Fried–Jarden Curve Criterion for Pseudo-Algebraically Closed Fields

`PaperLib.AlgebraicGeometry.RationalPoint.PACCurveCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RationalPoint/PACCurveCriterion.lean) · 12 public theorems · 3 definitions · 1,425 lines

Over a field $K$ of characteristic zero, an algebraic extension $L / K$ is pseudo-algebraically closed ($\mathrm{PAC}$) if and only if every geometrically integral regular proper curve over $K$ possesses an $L$-rational point (Fried and Jarden, *Field Arithmetic*, 3rd ed., Springer, 2008, Theorem 11.2.3 and Proposition 11.1.1). When $K = L$, this specializes to the one-dimensional characterization of $\mathrm{PAC}$ fields.

**Main definitions**

- `AlgebraicGeometry.fermatQuarticTwist`: the affine Fermat-quartic twist polynomial $X_0^4 + X_1^4 - t$ over `RatFunc K`.

**Main results**

- `AlgebraicGeometry.isPACField_of_isAlgebraic_of_forall_curve`: an algebraic extension $L / K$ in characteristic zero is $\mathrm{PAC}$ whenever every geometrically integral regular proper curve over $K$ admits an $L$-rational point.
- `AlgebraicGeometry.isPACField_iff_forall_curve_of_isAlgebraic`, `AlgebraicGeometry.isPACField_of_forall_curve_self`, `AlgebraicGeometry.isPACField_iff_forall_curve_self`: equivalences characterizing `IsPACField L` via curve points over $K$ (for algebraic $L / K$) and over $L$ itself.
- `AlgebraicGeometry.forall_curve_rationalPoint_and_isPACField_of_isAlgClosed`, `AlgebraicGeometry.forall_curve_rationalPoint_of_isAlgClosed_base`, `AlgebraicGeometry.fermatQuarticTwist_def`, `AlgebraicGeometry.isAbsolutelyIrreducible_fermatQuarticTwist`, `AlgebraicGeometry.not_isPACField_ratFunc`, `AlgebraicGeometry.not_isPACField_ratFunc_complex`, `AlgebraicGeometry.forall_curve_rationalPoint_and_not_isPACField_ratFunc_of_isAlgClosed`, `AlgebraicGeometry.forall_curve_rationalPoint_and_not_isPACField_ratFunc_complex`: base-case and hypothesis-sharpness theorems proved under standard Lean axioms.

**Sources**: [Fried & Jarden 1986](https://doi.org/10.1007/978-3-662-07216-5), *Field Arithmetic*; [Poonen 2017](https://doi.org/10.1090/gsm/186), *Rational Points on Varieties*; [Fried & Jarden 2005](https://doi.org/10.1007/b138352), *Field Arithmetic*; [Frey 1973](https://doi.org/10.1016/0021-8693(73)90020-3), *Pseudo algebraically closed fields with non-Archimedean real valuations*; [Ax 1968](https://doi.org/10.2307/1970573), *The Elementary Theory of Finite Fields*


### Projective Rational Points, the Projective Line, and Valuative Section Extension

`PaperLib.AlgebraicGeometry.RationalPoint.Projective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RationalPoint/Projective.lean) · 58 public theorems · 17 definitions · 1,018 lines

For a commutative ring $R$ and an $R$-module $M$ (with no freeness or finite-generation assumption), Grothendieck's projective spectrum $\mathrm{Proj}(\mathrm{Sym}_R M)$ is an $R$-scheme via `TauCeti.SymmetricAlgebra.projToSpec R M`. This module classifies its $L$-rational points over $\mathrm{Spec}\,R$ for any field $L$ over $R$, specializes to finite coordinate products and $\mathbb{P}^1_R$, and establishes the valuative equivalence comparing $R$-sections and $K$-rational points over valuation rings:

- **Projective rational points**: nonzero $v \colon M \to L$ defines $\Phi_v \colon \mathrm{Spec}\,L \to \mathrm{Proj}(\mathrm{Sym}_R M)$ (`projPointOfLinearMap`), descending under $L^\times$-scaling to $(\mathrm{Proj}(\mathrm{Sym}_R M))(L) \simeq \mathbb{P}_L(\mathrm{Hom}_R(M, L))$ (`projPointsEquivProjectivization`).
- **Coordinate specialization and $\mathbb{P}^1_R(L)$**: for `[Finite ι]`, `piLinearMapEquiv` gives `projPiPointsEquivProjectivization`, specializing (without `DecidableEq L`) to `projectiveLine.pointsEquivOnePoint` matching `polynomialChartι R 0` and `infinitySection R`.
- **Valuative section extension**: over a valuation ring $R$ with fraction field $K$, `restrictToFractionRing` yields separated injectivity, universally closed surjectivity, and proper bijectivity (`valuativeSectionEquiv`), with pullback and projective specializations and nontrivial positive/negative witnesses over $\mathbb{Z}_{(2)}$.

**Main declarations**

- `TauCeti.SymmetricAlgebra.projPointOfLinearMap`, `projPointOfProjectivization`, `projPointsEquivProjectivization`, `piLinearMapEquiv`, `projPiPointsEquivProjectivization`, `projSectionsEquivProjectivization`
- `TauCeti.AlgebraicGeometry.projectiveLine.pointsEquivOnePoint`, `sectionsEquivOnePoint`
- `AlgebraicGeometry.Scheme.Hom.restrictToFractionRing`, `valuativeSectionEquivOfValuativeCriterion`, `valuativeSectionEquiv`, `valuativeSectionEquivOfIsPullback`
- `AlgebraicGeometry.instIsDiscreteValuationRingAtPrimeSpanTwoInt`, `exists_section_projectiveLine_intLocTwo_half`, `not_surjective_restrictToFractionRing_affineLine_intLocTwo`

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Poonen 2017](https://doi.org/10.1090/gsm/186), *Rational Points on Varieties*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*


### Pseudo-Algebraically Closed (PAC) Fields

`PaperLib.AlgebraicGeometry.RationalPoint.PseudoAlgebraicallyClosed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RationalPoint/PseudoAlgebraicallyClosed.lean) · 20 public theorems · 1 definitions · 348 lines

A field $L$ is *pseudo-algebraically closed* ($\mathrm{PAC}$), introduced by Ax (1968) and Frey (1973), if every geometrically integral algebraic variety over $L$ admits an $L$-rational point. Equivalently, for every geometrically integral variety $X$ over a subfield $K \subseteq L$, the set of $L$-rational points $X(L)$ is nonempty and Zariski dense in $X$.

**Main declarations**

- `AlgebraicGeometry.IsPACField`, `AlgebraicGeometry.isPACField_def`, `AlgebraicGeometry.isPACField_iff`: the `Prop`-valued typeclass of pseudo-algebraically closed fields and its definitional characterizations.
- `AlgebraicGeometry.IsPACField.nonempty_rationalPoint_of_algebra`, `AlgebraicGeometry.IsPACField.nonempty_rationalPoint_of_isOver`, `AlgebraicGeometry.isPACField_iff_of_ringEquiv`, `RingEquiv.isPACField_iff`, `AlgEquiv.isPACField_iff`: scalar-extension point acquisition, covariant pushforward along base-preserving morphisms, and invariance under field isomorphisms.
- `AlgebraicGeometry.IsPACField.exists_rationalPoint_mem_opens`, `AlgebraicGeometry.IsPACField.dense_range_rationalPoint`, `AlgebraicGeometry.IsPACField.exists_aeval_eq_zero_of_isAbsolutelyIrreducible`, `AlgebraicGeometry.IsPACField.exists_eval_eq_zero_of_isAbsolutelyIrreducible`, `AlgebraicGeometry.Scheme.IsCurveOver.isProperVarietyOver`, `AlgebraicGeometry.Scheme.IsCurveOver.isGeometricallyIntegralVarietyOver`, `AlgebraicGeometry.IsPACField.nonempty_rationalPoint_curve`, `AlgebraicGeometry.IsPACField.nonempty_rationalPoint_curve_of_algebra`: Zariski density of rational points, zeros of absolutely irreducible polynomials, and curve specializations.
- `AlgebraicGeometry.IsPACField.of_isAlgClosed`, `AlgebraicGeometry.IsPACField.infinite`, `AlgebraicGeometry.not_isPACField_of_finite`, `AlgebraicGeometry.not_isPACField_of_linearOrderedField`, `AlgebraicGeometry.not_isPACField_real`, `AlgebraicGeometry.not_isPACField_rat`: every algebraically closed field is $\mathrm{PAC}$, every $\mathrm{PAC}$ field is infinite, and no strictly linearly ordered field (in particular $\mathbb{R}$ or $\mathbb{Q}$) is $\mathrm{PAC}$.

**Sources**: [Fried & Jarden 1986](https://doi.org/10.1007/978-3-662-07216-5), *Field Arithmetic*; [Poonen 2017](https://doi.org/10.1090/gsm/186), *Rational Points on Varieties*; [Ax 1968](https://doi.org/10.2307/1970573), *The Elementary Theory of Finite Fields*; [Frey 1973](https://doi.org/10.1016/0021-8693(73)90020-3), *Pseudo algebraically closed fields with non-Archimedean real valuations*; [Fried & Jarden 2005](https://doi.org/10.1007/b138352), *Field Arithmetic*


