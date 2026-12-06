# Blowup

Area `PaperLib.AlgebraicGeometry.Blowup` of DeepMind's PaperLib: 12 modules, 373 public theorems, 109 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CenterAlgebra` | 79 | Algebra of Blowup Centers: Cartier Products, Veronese Powers, and Iterated Blowups |
| `ChartRegularity` | 25 | Affine-Chart Regularity Obstructions and Jacobian Criteria for Blowups |
| `NormalCone` | 40 | Projective Normal Cones, Exceptional Divisors, and Linear-Type Centers |
| `OriginBlowup/Charts` | 35 | The Origin Blowup of Affine Space: Radial Projection, Incidence, and Charts |
| `OriginBlowup/ExceptionalFiber` | 11 | The Origin Blowup of Affine Space: Exceptional Fiber and Dimension Dichotomy |
| `StrictTransform/Basic` | 27 | Strict Transform Ideal Sheaves, Schematic Closure, and Lattice Laws |
| `StrictTransform/Separation` | 32 | Restricted Blowups, Coprime Separation, and Affine-Plane Witnesses |
| `TwistingSheaf/Affine` | 15 | Affine Rees Algebra `Proj`: Exceptional Ideal Sheaf and Twisting Sheaf `𝒪(1)` |
| `TwistingSheaf/Global` | 10 | Global Blowup: Exceptional Ideal Sheaf, Twisting Sheaf `𝒪(1)`, and Picard Identities |
| `TwistingSheaf/ShiftDown` | 12 | Degree-`-1` Shift Maps on `Proj` Twisting Sheaves and Ideal-Sheaf Helpers |
| `UniversalProperty` | 53 | The Universal Property of Blowups Along Quasi-Coherent Ideal Sheaves |
| `VectorBundle` | 34 | Blowups of Geometric Vector Bundles and Flat Base Change |

### Algebra of Blowup Centers: Cartier Products, Veronese Powers, and Iterated Blowups

`PaperLib.AlgebraicGeometry.Blowup.CenterAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Blowup/CenterAlgebra.lean) · 79 public theorems · 14 definitions · 973 lines

Because the universal property of blowing up (`AlgebraicGeometry.IsBlowupAlong`) tests whether inverse image ideal sheaves become effective Cartier divisors, algebraic identities among quasi-coherent blowup centers follow systematically from multiplicative cancellation and factor invertibility for effective Cartier ideal sheaves. Every theorem in this module holds over completely arbitrary schemes with zero Noetherian, reducedness, or finite-type hypotheses on the ambient scheme or the center ideal sheaves:

1. **Unconditional factor invertibility**: a product `I * J` (or finite product `∏ i ∈ s, f i`, or positive power `I ^ d` for `d ≠ 0`) of quasi-coherent ideal sheaves on `X` defines an effective Cartier divisor on `X` if and only if each factor defines an effective Cartier divisor on `X`.
2. **Veronese power invariance and effective-Cartier twists** (Stacks Project Tags `0809` and `080B`): for `d ≠ 0`, `IsBlowupAlong (I ^ d) π ↔ IsBlowupAlong I π`, inducing a canonical `X`-isomorphism `(I ^ d).blowup ≅ I.blowup` compatible with universal lifts; moreover, any effective Cartier ideal sheaf `D` on `X` pulls back to an effective Cartier ideal sheaf along any blowup `π : B ⟶ X` of any center `I`, so blowing up `D * I` or `I * D` is canonically equivalent to blowing up `I`.
3. **Iterated total-transform blowups and product centers** (Stacks Project Tags `080A` and `080C`): if `π₁ : B₁ ⟶ X` is a blowup along `I` and `π₂ : B₂ ⟶ B₁` is a blowup along the total transform `J.comap π₁`, then `π₂ ≫ π₁ : B₂ ⟶ X` is a blowup of `X` along `I * J`, yielding canonical comparison `(J.comap I.blowupToBase).blowup ≅ (I * J).blowup` (compatible with both `(I * J).blowupToBase` and `I.blowupMulFst J`) and symmetry `(J.comap I.blowupToBase).blowup ≅ (I.comap J.blowupToBase).blowup` over `X`.
4. **Power-zero boundary sharpness and arithmetic center-algebra witnesses**: on `Spec (.of ℤ)`, the exponent guard `d ≠ 0` is sharp at `I = ⊥` (`(⊥ ^ 0).blowup ≅ Spec (.of ℤ)` is nonempty while `⊥.blowup` is empty), and the nontrivial proper principal centers `(2)`, `(3)`, `(4) = (2)^2 < (2)`, and `(6) = (2) * (3)` yield integral, nontrivial blowups canonically `X`-isomorphic to `Spec (.of ℤ)`.

**Main declarations**

- `AlgebraicGeometry.Scheme.IdealSheafData.isEffectiveCartier_mul_iff`, `AlgebraicGeometry.Scheme.IdealSheafData.isEffectiveCartier_prod_iff`, `AlgebraicGeometry.Scheme.IdealSheafData.isEffectiveCartier_pow_iff`: unconditional factor invertibility for binary products, finite products, and positive powers of ideal sheaves.
- `AlgebraicGeometry.isBlowupAlong_pow_iff`, `AlgebraicGeometry.Scheme.IdealSheafData.blowupPowIso`: Veronese power invariance of blowup centers and the canonical `X`-isomorphism `(I ^ d).blowup ≅ I.blowup` for `d ≠ 0`.
- `AlgebraicGeometry.Scheme.IdealSheafData.IsEffectiveCartier.comap_blowupToBase`, `AlgebraicGeometry.Scheme.IdealSheafData.IsEffectiveCartier.comap_of_isBlowupAlong`, `AlgebraicGeometry.isBlowupAlong_mul_left_iff_of_isEffectiveCartier`, `AlgebraicGeometry.isBlowupAlong_mul_right_iff_of_isEffectiveCartier`, `AlgebraicGeometry.Scheme.IdealSheafData.blowupMulLeftIsoOfIsEffectiveCartier`, `AlgebraicGeometry.Scheme.IdealSheafData.blowupMulRightIsoOfIsEffectiveCartier`: pullback of effective Cartier divisors along arbitrary blowups and effective-Cartier twist invariance.
- `AlgebraicGeometry.Scheme.IdealSheafData.isEffectiveCartier_comap_mul_iff`, `AlgebraicGeometry.IsBlowupAlong.comp_totalTransform`, `AlgebraicGeometry.Scheme.IdealSheafData.iteratedBlowupIsoMul`, `AlgebraicGeometry.Scheme.IdealSheafData.iteratedBlowupSymmIso`: product pullback criterion, iterated total-transform composition, and canonical product and symmetry isomorphisms.
- `AlgebraicGeometry.isEmpty_iso_blowup_bot_pow_zero_specInt`, `AlgebraicGeometry.specIntSpanThreeIdeal`, `AlgebraicGeometry.specIntSpanFourIdeal`, `AlgebraicGeometry.specIntSpanSixIdeal`: `d = 0` boundary sharpness and nontrivial arithmetic power and product witnesses on `Spec (.of ℤ)`.

**Literature-linked results**

- *theorem, close match* — Multiplicative and power closure/cancellation characterizations of effective Cartier ideal sheaves over arbitrary schemes, plus explicit Spec Z ideal witnesses. (7 declarations; Görtz & Wedhorn 2020)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*


### Affine-Chart Regularity Obstructions and Jacobian Criteria for Blowups

`PaperLib.AlgebraicGeometry.Blowup.ChartRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Blowup/ChartRegularity.lean) · 25 public theorems · 9 definitions · 1,134 lines

This module connects affine blowup charts `Spec R[I/a] ⟶ Proj (reesAlgebra.grade I)` to scheme regularity, relative smoothness, dehomogenized polynomial presentations, and Kunz's Jacobian regularity criterion over perfect fields.

**Main declarations**

- `TauCeti.AlgebraicGeometry.isRegularLocalRing_stalk_affineBlowupι_iff`: stalk regularity of `Proj (reesAlgebra.grade I)` at a chart point `affineBlowupι S ha p` is equivalent to regularity of the local ring `Localization.AtPrime p.asIdeal` of the affine blowup algebra `R[I/a]`.
- `TauCeti.AlgebraicGeometry.not_isRegular_proj_reesAlgebra_of_not_isRegularLocalRing_affineBlowup`: an irregular localization on any affine blowup chart obstructs regularity of `Proj (reesAlgebra.grade I)`.
- `TauCeti.AlgebraicGeometry.not_smooth_of_not_isRegular`: an irregular scheme admits no smooth morphism to a regular base scheme (in particular to `Spec (.of K)` for any regular ring `K`).
- `TauCeti.AlgebraicGeometry.blowupToSpecBase`: canonical structure morphism `Proj (reesAlgebra.grade I) ⟶ Spec (.of K)` for an ideal `I` of a `K`-algebra `R`.
- `TauCeti.AlgebraicGeometry.reesEval`, `TauCeti.AlgebraicGeometry.dehomBlowupAlgHom`, `TauCeti.AlgebraicGeometry.dehomSubst`: the Rees presentation map, dehomogenized chart presentation `K[σ ⊕ {i ≠ i₀}] →ₐ[K] I.affineBlowup (s i₀) (Localization.Away (s i₀))`, and dehomogenization substitution `T_{i₀} ↦ 1`.
- `TauCeti.AlgebraicGeometry.dehomBlowupAlgHom_surjective`, `TauCeti.AlgebraicGeometry.ker_dehomBlowupAlgHom_eq_map`, `TauCeti.AlgebraicGeometry.ringKrullDim_affineBlowup_mvPolynomial`, `TauCeti.AlgebraicGeometry.height_ker_dehomBlowupAlgHom`: surjectivity, kernel-dehomogenization correspondence, Krull dimension, and presentation kernel height for polynomial blowup charts.
- `TauCeti.AlgebraicGeometry.not_isRegular_and_not_smooth_proj_reesAlgebra_of_jacobianCols_subset`: one-shot Jacobian active-column criterion certifying irregularity and non-smoothness of the blowup of a polynomial ideal over a perfect field.
- `TauCeti.AlgebraicGeometry.squareAxesIdeal`, `TauCeti.AlgebraicGeometry.not_isRegular_and_not_smooth_blowup_squareAxesIdeal`, `TauCeti.AlgebraicGeometry.isRegular_proj_reesAlgebra_span_X_zero`: concrete non-vacuity and contrast witnesses on `𝔸²_K`.

**Literature-linked results**

- *theorem, close match* — Dehomogenized kernel and height formulas for affine blowup charts, Jacobian regularity and smoothness obstruction criterion over perfect fields, and singular versus regular blowup witnesses. (9 declarations; Kunz 1984)

**Sources**: [Kunz 1984](https://doi.org/10.1007/978-1-4612-5290-0), *Introduction to Commutative Algebra and Algebraic Geometry*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*


### Projective Normal Cones, Exceptional Divisors, and Linear-Type Centers

`PaperLib.AlgebraicGeometry.Blowup.NormalCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Blowup/NormalCone.lean) · 40 public theorems · 20 definitions · 927 lines

Equips `I.AssociatedGraded` with its canonical `(R ⧸ I)`-grading, builds the surjective graded projection `reesAlgebra.toAssociatedGradedGradedHom I` with kernel `I.map (algebraMap R _)`, and defines the projective normal cone `I.projectiveNormalCone = Proj (AssociatedGraded.grade I)`. Identifies `I.projectiveNormalConeι` with the exceptional Cartier divisor subscheme over both `Proj (reesAlgebra.grade I)` and `Spec (R ⧸ I)` via a cartesian square, proves the symmetric-algebra presentations for ideals of linear type, and constructs explicit witnesses over `ℚ[X]` and `ℚ[X₀, X₁]`.

**Main declarations**

- `Ideal.AssociatedGraded.grade`, `Ideal.AssociatedGraded.gradedAlgebra`, `reesAlgebra.toAssociatedGradedGradedHom`, `reesAlgebra.ker_toAssociatedGradedGradedHom`: `(R ⧸ I)`-grading on `I.AssociatedGraded` and graded projection from `reesAlgebra I`.
- `Ideal.projectiveNormalCone`, `Ideal.projectiveNormalConeToSpecQuotient`, `Ideal.projectiveNormalConeι`, `Ideal.ker_projectiveNormalConeι`, `Ideal.isPullback_projectiveNormalCone`, `Ideal.affineBlowupExceptionalToSpecQuotient`, `Ideal.projectiveNormalConeIsoExceptional`: projective normal cone, cartesian identification, and isomorphism with the exceptional divisor subscheme.
- `Ideal.IsLinearType.projReesIsoSymmetric`, `Ideal.IsLinearType.projectiveNormalConeIsoProjSymmetric`: symmetric-algebra presentations for ideals of linear type.
- `Ideal.NormalConeWitnesses`: witnesses over `ℚ[X]` and `ℚ[X₀, X₁]` for linear type, `Proj (gr_{(X)}(ℚ[X])) ≅ Spec ℚ`, `Proj (gr_{(X₀, X₁)}(ℚ[X₀, X₁])) ≅ ℙ¹_ℚ`, and `[𝒪(1)] ≠ 1`.

**Literature-linked results**

- *theorem, close match* — Surjectivity of the Rees-to-associated-graded projection, linear-type verification for the origin ideal in the rational affine plane, and nontriviality of O(1) on the exceptional projective line. (6 declarations; Vasconcelos 1994)

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Vasconcelos 1994](https://doi.org/10.1017/cbo9780511574726), *Arithmetic of Blowup Algebras*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### The Origin Blowup of Affine Space: Radial Projection, Incidence, and Charts

`PaperLib.AlgebraicGeometry.Blowup.OriginBlowup.Charts` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Blowup/OriginBlowup/Charts.lean) · 35 public theorems · 14 definitions · 662 lines

For an arbitrary commutative ring `R` and `n : ℕ`, this module constructs the scheme-theoretic blowup `originBlowup R n = Proj (reesAlgebra.grade (originIdeal R n))` of relative affine space `𝔸^{n+1}_R = Spec (MvPolynomial (Fin (n + 1)) R)` along the origin ideal `originIdeal R n = (X₀, …, Xₙ)`, together with its projective/proper structural morphism to `𝔸^{n+1}_R`, its everywhere-defined radial projection to `ℙⁿ_R = Proj (MvPolynomial.homogeneousSubmodule (Fin (n + 1)) R)`, its incidence closed immersion into `𝔸^{n+1}_R ×_{Spec R} ℙⁿ_R`, and its explicit polynomial coordinate charts over `Spec R`.

**Main declarations**

- `AlgebraicGeometry.originIdeal`, `AlgebraicGeometry.quotientOriginIdealAlgEquiv`: origin ideal `(X₀, …, Xₙ) = ker(constantCoeff)` and `(MvPolynomial (Fin (n + 1)) R ⧸ originIdeal R n) ≃ₐ[R] R`.
- `AlgebraicGeometry.originBlowup`, `AlgebraicGeometry.originBlowupToAffineSpace`, `AlgebraicGeometry.originBlowupToSpec`, `AlgebraicGeometry.originBlowupRadialHom`, `AlgebraicGeometry.originBlowupToProjSpace`: relative origin blowup `Bl₀(𝔸^{n+1}_R)`, its projective/proper projection, and radial projection to `ℙⁿ_R`.
- `AlgebraicGeometry.originBlowupIncidenceHom`, `AlgebraicGeometry.instIsClosedImmersionOriginBlowupIncidenceHom`: paired incidence closed immersion `Bl₀(𝔸^{n+1}_R) ↪ 𝔸^{n+1}_R ×_{Spec R} ℙⁿ_R`.
- `AlgebraicGeometry.originBlowupChartAlgEquiv`, `AlgebraicGeometry.originBlowupChartIso`, `AlgebraicGeometry.originBlowupChartι`, `AlgebraicGeometry.originBlowupChartι_toAffineSpace`, `AlgebraicGeometry.originBlowupChartι_toSpec`, `AlgebraicGeometry.iSup_opensRange_originBlowupChartι`: polynomial coordinate chart isomorphism and open-immersion cover over `Spec R`.

**Literature-linked results**

- *theorem, close match* — Finite generation of the origin ideal, coordinate formulas on the standard affine charts, and proof that the standard charts cover Bl_0(A^{n+1}_R). (4 declarations; Eisenbud & Harris 2000)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*


### The Origin Blowup of Affine Space: Exceptional Fiber and Dimension Dichotomy

`PaperLib.AlgebraicGeometry.Blowup.OriginBlowup.ExceptionalFiber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Blowup/OriginBlowup/ExceptionalFiber.lean) · 11 public theorems · 4 definitions · 397 lines

Building on `PaperLib.AlgebraicGeometry.Blowup.OriginBlowup.Charts`, this module identifies the scheme-theoretic exceptional fiber of the origin blowup `originBlowup R n` with projective `n`-space `ℙⁿ_R = Proj (MvPolynomial.homogeneousSubmodule (Fin (n + 1)) R)` over `Spec R` via the projective normal cone, and establishes the sharp dimension dichotomy for `originBlowupToAffineSpace R n : Bl₀(𝔸^{n+1}_R) ⟶ 𝔸^{n+1}_R`: it is a flat isomorphism when `n = 0`, whereas over any nontrivial commutative ring `R` and `0 < n` it is neither flat nor an isomorphism.

**Main declarations**

- `AlgebraicGeometry.originBlowupExceptionalIsoProjSpace`: canonical `Spec R`-isomorphism between the exceptional closed subscheme of `originBlowup R n` and `ℙⁿ_R`, together with its compatibility lemmas `originBlowupExceptionalIsoProjSpace_hom`, `subschemeι_originBlowupToProjSpace`, `originBlowupExceptionalIsoProjSpace_hom_toSpecCoeff`, and `originBlowupExceptionalIsoProjSpace_inv_toSpec`.
- `AlgebraicGeometry.isIso_originBlowupToAffineSpace_zero`, `AlgebraicGeometry.flat_originBlowupToAffineSpace_zero`, `AlgebraicGeometry.instNontrivialOriginBlowup`, `AlgebraicGeometry.not_flat_originBlowupToAffineSpace`, `AlgebraicGeometry.not_isIso_originBlowupToAffineSpace`: dimension dichotomy (`n = 0` vs `0 < n`) and non-vacuity witness over every nontrivial base ring.

**Literature-linked results**

- *theorem, close match* — Compatibility of the exceptional-fiber isomorphism with radial projection and sharp dimension dichotomy: Bl_0(A^{n+1}_R) -> A^{n+1}_R is a flat isomorphism for n = 0 and neither flat nor an isomorphism for n >= 1. (6 declarations; Liu 2002)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*


### Strict Transform Ideal Sheaves, Schematic Closure, and Lattice Laws

`PaperLib.AlgebraicGeometry.Blowup.StrictTransform.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Blowup/StrictTransform/Basic.lean) · 27 public theorems · 6 definitions · 408 lines

When a closed subscheme $Z = V(\mathcal{J}) \hookrightarrow X$ meets a blowup center $V(\mathcal{I})$, its total transform $\pi^{-1}(Z) = V(\pi^{-1}\mathcal{J} \cdot \mathcal{O}_B)$ along $\pi : B \to X$ contains exceptional components supported inside $V(\pi^{-1}\mathcal{I} \cdot \mathcal{O}_B)$. Saturating $\pi^{-1}\mathcal{J} \cdot \mathcal{O}_B$ against all powers of $\pi^{-1}\mathcal{I} \cdot \mathcal{O}_B$ removes this exceptional torsion and defines the strict transform ideal sheaf $\mathcal{J}^{\mathrm{st}}_{\pi, \mathcal{I}}$ and closed subscheme $\widetilde{Z} = V(\mathcal{J}^{\mathrm{st}}_{\pi, \mathcal{I}}) \subseteq B$.

**Main declarations**

- `AlgebraicGeometry.Scheme.IdealSheafData`: `strictTransformAlong`, `strictTransformSubscheme`, `strictTransformSubschemeι`, `strictTransformToTotalTransform`, `strictTransformToPullback`, `strictTransformToSubscheme`, `comap_inf_of_flat`, `strictTransformAlong_eq_map_comap_compl`, `support_strictTransformAlong`, `strictTransformAlong_inf_of_flat_morphismRestrict`, `strictTransformAlong_inf`.
- `AlgebraicGeometry.IsBlowupAlong`: `isFiniteType_comap_sheaf`.

**Literature-linked results**

- *theorem, close match* — Equivalence of ideal-quotient saturation with schematic closure from the complement of the center, support characterization, and lattice laws for strict transforms. (8 declarations; Görtz & Wedhorn 2020)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*


### Restricted Blowups, Coprime Separation, and Affine-Plane Witnesses

`PaperLib.AlgebraicGeometry.Blowup.StrictTransform.Separation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Blowup/StrictTransform/Separation.lean) · 32 public theorems · 7 definitions · 687 lines

Building on `PaperLib.AlgebraicGeometry.Blowup.StrictTransform.Basic`, this module establishes three main results on strict transforms over arbitrary schemes (with zero Noetherian or finite-type hypotheses):

1. **Strict transform as the blowup of the restricted center (Stacks Tag `080E`)**: proves over any scheme $X$ that the Rees closed immersion `I.blowupMap J.subschemeι` has kernel `I.strictTransformAlong I.blowupToBase J` (`ker_blowupMap_subschemeι`), constructs `strictTransformBlowupIso` over both `I.blowup` and `J.subscheme`, and deduces `IsBlowupAlong.strictTransformToSubscheme` for every blowup `[IsBlowupAlong I π]`.
2. **Scheme-theoretic disjointness and coproduct decomposition**: proves that blowing up $\mathcal{I} \sqcup \mathcal{J}$ renders the strict transform ideal sheaves comaximal (`strictTransformAlong_sup_center_eq_top`), making their strict transform subschemes disjoint and decomposing the strict transform of $V(\mathcal{I} \sqcap \mathcal{J})$ as a categorical coproduct (`strictTransformSubschemeInfIsoCoprod`).
3. **Coordinate-axis separation witness on $\mathbb{A}^2_{\mathbb{Q}}$**: constructs the coordinate axes $V(X_0)$ and $V(X_1)$ on $\mathrm{Spec}\,\mathbb{Q}[X_0, X_1]$, proving that they meet at a nonempty origin subscheme while their strict transforms on $\mathrm{Bl}_{(X_0, X_1)}$ are isomorphic to $\mathbb{A}^1_{\mathbb{Q}}$ (hence nonempty and nontrivial), scheme-theoretically disjoint, and decompose the strict transform of $V(X_0 X_1)$ as a categorical coproduct.

**Main declarations**

- `AlgebraicGeometry.Scheme.IdealSheafData`: `ker_blowupMap_subschemeι`, `strictTransformBlowupIso`, `strictTransformSubschemeIsoOfIso`, `strictTransformAlong_sup_center_eq_top_of_isEffectiveCartier`, `strictTransformAlong_sup_center_eq_top`, `disjoint_support_strictTransformAlong_sup_center`, `isEmpty_subscheme_sup_strictTransformAlong`, `strictTransformSubschemeInfIsoCoprod`.
- `AlgebraicGeometry.IsBlowupAlong`: `strictTransformToSubscheme`.
- `AlgebraicGeometry`: `affinePlaneRatAxis`, `subschemeSupAffinePlaneRatAxisIsoSpec`, `nonempty_subscheme_sup_affinePlaneRatAxis`, `nonempty_iso_strictTransformSubscheme_affinePlaneRatAxis`, `nontrivial_strictTransformSubscheme_affinePlaneRatAxis`, `isEmpty_subscheme_sup_strictTransformAlong_affinePlaneRatAxis`, `nonempty_iso_coprod_strictTransformSubscheme_inf_affinePlaneRatAxis`.

**Literature-linked results**

- *theorem, close match* — Compatibility of the strict-transform restricted-blowup isomorphism and explicit separation of the two coordinate axes in A^2_Q after blowing up the origin. (6 declarations; Liu 2002)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*


### Affine Rees Algebra `Proj`: Exceptional Ideal Sheaf and Twisting Sheaf `𝒪(1)`

`PaperLib.AlgebraicGeometry.Blowup.TwistingSheaf.Affine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Blowup/TwistingSheaf/Affine.lean) · 15 public theorems · 4 definitions · 422 lines

For any commutative ring `R` and ideal `I : Ideal R`, polynomial division by `t` defines an additive degree-`-1` shift operator `reesShiftDown R I : reesAlgebra I →+ reesAlgebra I` satisfying `IsShiftDown (reesAlgebra.grade I) (reesShiftDown R I)`. Passing to `Proj`, this yields a canonical `𝒪_{Proj R[It]}`-module monomorphism `affineBlowupTwistingOneToUnit R I : Proj.twistingSheaf (reesAlgebra.grade I) 1 ⟶ 𝒪` whose image ideal sheaf is `affineBlowupExceptionalIdeal R I`, giving the canonical isomorphism `affineBlowupExceptionalSheafIsoTwistingOne R I : (affineBlowupExceptionalIdeal R I).sheaf ≅ 𝒪(1)`.

**Main declarations**

- `TauCeti.AlgebraicGeometry.reesShiftDown`, `TauCeti.AlgebraicGeometry.isShiftDown_reesShiftDown`, and `TauCeti.AlgebraicGeometry.not_isShiftDown_zero_reesAlgebra_int`: polynomial division by `X` on `R[It]`, its `IsShiftDown` verification, and a concrete negative witness on `ℤ[2t]`.
- `TauCeti.AlgebraicGeometry.affineBlowupTwistingOneToUnit`, `TauCeti.AlgebraicGeometry.imageIdealSheaf_affineBlowupTwistingOneToUnit`, and `TauCeti.AlgebraicGeometry.affineBlowupExceptionalSheafIsoTwistingOne`: canonical monomorphism `𝒪(1) ⟶ 𝒪` and isomorphism `(affineBlowupExceptionalIdeal R I).sheaf ≅ 𝒪(1)` on `Proj R[It]`.
- `TauCeti.AlgebraicGeometry.adjoin_reesAlgebra_grade_one_eq_top`, `TauCeti.AlgebraicGeometry.affineBlowupTwistingInvertibleSheaf`, `TauCeti.AlgebraicGeometry.lineBundleClass_affineBlowupTwistingOne`, `TauCeti.AlgebraicGeometry.lineBundleClass_affineBlowupTwisting_eq_zpow_ideal`, `TauCeti.AlgebraicGeometry.lineBundleClass_affineBlowupDivisorLineBundle`, and `TauCeti.AlgebraicGeometry.lineBundleClass_affineBlowupTwisting_eq_zpow_divisor`: degree-one generation, invertibility, and Picard-group identities on `Proj R[It]`.

**Literature-linked results**

- *theorem, close match* — Image identification of O(1) -> O with the exceptional ideal sheaf, degree-1 generation of the Rees algebra, and Picard-group power identities O(n) ≅ O(-nE). (7 declarations; Grothendieck 1961)

**Sources**: [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Global Blowup: Exceptional Ideal Sheaf, Twisting Sheaf `𝒪(1)`, and Picard Identities

`PaperLib.AlgebraicGeometry.Blowup.TwistingSheaf.Global` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Blowup/TwistingSheaf/Global.lean) · 10 public theorems · 13 definitions · 653 lines

Let `X` be an arbitrary scheme and `I : X.IdealSheafData` a quasi-coherent ideal sheaf on `X`, with blowup `I.blowup = Proj_X(⨁ₙ Iⁿ) ⟶ X` and exceptional Cartier divisor `E = V(I.comap I.blowupToBase)`. Across the affine open cover of `X`, the chart degree-`-1` shift maps `I.reesSectionsShiftDown hU` glue directly by the sheaf condition on `𝒪_{Bl_I X}` into a global monomorphism `I.blowupTwistingOneToUnit : 𝒪_{Bl_I X}(1) ⟶ 𝒪_{Bl_I X}` whose image ideal sheaf is `I.comap I.blowupToBase`, yielding the canonical isomorphism `I.exceptionalSheafIsoTwistingOne : (I.comap I.blowupToBase).sheaf ≅ 𝒪_{Bl_I X}(1)`.

**Main declarations**

- `AlgebraicGeometry.Scheme.IdealSheafData.blowupTwistingOneToUnit`, `AlgebraicGeometry.Scheme.IdealSheafData.imageIdealSheaf_blowupTwistingOneToUnit`, and `AlgebraicGeometry.Scheme.IdealSheafData.exceptionalSheafIsoTwistingOne`: global monomorphism `𝒪_{Bl_I X}(1) ⟶ 𝒪_{Bl_I X}` and canonical isomorphism `(I.comap I.blowupToBase).sheaf ≅ I.reesAlgebra.obj.relativeProjTwistingSheaf 1`.
- `AlgebraicGeometry.Scheme.IdealSheafData.blowupTwistingInvertibleSheaf`, `AlgebraicGeometry.Scheme.IdealSheafData.lineBundleClass_blowupTwistingOne`, `AlgebraicGeometry.Scheme.IdealSheafData.lineBundleClass_blowupTwisting_eq_zpow_ideal`, `AlgebraicGeometry.Scheme.IdealSheafData.lineBundleClass_blowupDivisorLineBundle`, and `AlgebraicGeometry.Scheme.IdealSheafData.lineBundleClass_blowupTwisting_eq_zpow_divisor`: invertibility and Picard-group identities on `Bl_I X`.

**Literature-linked results**

- *theorem, close match* — Global identification of the image of O(1) -> O with the exceptional Cartier ideal sheaf and global Picard-group identities [O(n)] = [O(-E)]^n. (5 declarations; Grothendieck 1961)

**Sources**: [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Degree-`-1` Shift Maps on `Proj` Twisting Sheaves and Ideal-Sheaf Helpers

`PaperLib.AlgebraicGeometry.Blowup.TwistingSheaf.ShiftDown` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Blowup/TwistingSheaf/ShiftDown.lean) · 12 public theorems · 5 definitions · 523 lines

On any `ℕ`-graded commutative ring `A = ⨁ₙ 𝒜 n` carrying an additive degree-`-1` shift operator `shift : A →+ A` compatible with multiplication and product cancellation on positive-degree homogeneous elements (`IsShiftDown`), shifting numerators of degree-`1` local fractions defines a canonical `𝒪_{Proj 𝒜}`-module monomorphism `IsShiftDown.twistingOneToUnit : Proj.twistingSheaf 𝒜 1 ⟶ SheafOfModules.unit (Proj 𝒜).ringCatSheaf` (i.e. `𝒪(1) ⟶ 𝒪`).

**Main declarations**

- `TauCeti.AlgebraicGeometry.IsShiftDown`, `TauCeti.AlgebraicGeometry.IsShiftDown.not_zero`: predicate packaging a multiplicative, cancellative degree-`-1` additive shift on an `ℕ`-graded commutative ring, and its non-tautology negative witness for the zero map.
- `TauCeti.AlgebraicGeometry.IsShiftDown.shiftFun`, `TauCeti.AlgebraicGeometry.IsShiftDown.twistingOneToUnit`, `TauCeti.AlgebraicGeometry.IsShiftDown.mono_twistingOneToUnit`, `TauCeti.AlgebraicGeometry.IsShiftDown.imageIdeal_twistingOneToUnit_basicOpen`: the induced `𝒪_{Proj 𝒜}`-module monomorphism `𝒪(1) ⟶ 𝒪` and its image ideal on `D₊(f)`.
- `TauCeti.AlgebraicGeometry.IsShiftDown.map_app_twistingOneToUnit`, `TauCeti.AlgebraicGeometry.IsShiftDown.equiv`, `TauCeti.AlgebraicGeometry.comap_twistingOneToUnit_imageIdealSheaf`, `TauCeti.AlgebraicGeometry.comap_imageIdealSheaf_of_isOpenImmersion`: compatibility with graded morphisms, graded equivalences, and open immersions.

**Literature-linked results**

- *theorem, close match* — Injectivity and monomorphism properties of the shift-induced map O(1) -> O on Proj A, basic-open image ideal calculation, and open-immersion pullback compatibility. (7 declarations; Grothendieck 1961)

**Sources**: [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*


### The Universal Property of Blowups Along Quasi-Coherent Ideal Sheaves

`PaperLib.AlgebraicGeometry.Blowup.UniversalProperty` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Blowup/UniversalProperty.lean) · 53 public theorems · 5 definitions · 744 lines

Given a scheme $X$ and a quasi-coherent ideal sheaf $\mathcal{I} \subseteq \mathcal{O}_X$ (represented by `I : X.IdealSheafData`), a morphism $\pi : B \to X$ satisfies the universal property of the blowup of $X$ along $\mathcal{I}$ (`AlgebraicGeometry.IsBlowupAlong I π`) if the inverse image ideal sheaf `I.comap π` cuts out an effective Cartier divisor on $B$ and every morphism $f : T \to X$ for which `I.comap f` is effective Cartier on $T$ factors uniquely through $\pi$. No Noetherianity, finite-type, properness, or affine hypothesis is baked into `IsBlowupAlong`.

**Main declarations**

- `AlgebraicGeometry.IsBlowupAlong`: proposition-valued universal-property mixin class for a blowup $\pi : B \to X$ along `I : X.IdealSheafData`, with universal lift `AlgebraicGeometry.IsBlowupAlong.lift` and uniqueness theorem `AlgebraicGeometry.IsBlowupAlong.hom_ext`.
- `AlgebraicGeometry.Scheme.IdealSheafData.instIsBlowupAlongBlowupToBase`, `AlgebraicGeometry.instIsBlowupAlongToSpecCoeffReesAlgebra`, `AlgebraicGeometry.instIsBlowupAlongToSpecZeroReesAlgebra`: canonical unconditional instances for global relative-`Proj` blowups and affine Rees `Proj` blowups.
- `AlgebraicGeometry.IsBlowupAlong.isoOfIsBlowupAlong`, `AlgebraicGeometry.IsBlowupAlong.isoBlowup`, `AlgebraicGeometry.isBlowupAlong_iff_exists_iso_blowup`: canonical uniqueness up to a unique $X$-isomorphism and full characterization via `I.blowupToBase`.
- `AlgebraicGeometry.isBlowupAlong_id_iff`, `AlgebraicGeometry.IsBlowupAlong.isIso_iff`, `AlgebraicGeometry.isBlowupAlong_bot_iff_isEmpty`: boundary characterizations for effective Cartier centers and the zero ideal sheaf.
- `AlgebraicGeometry.IsBlowupAlong.isSeparated`, `AlgebraicGeometry.IsBlowupAlong.isProjective`, `AlgebraicGeometry.IsBlowupAlong.isProper`, `AlgebraicGeometry.IsBlowupAlong.isBirational`, `AlgebraicGeometry.IsBlowupAlong.pullback_fst_of_flat`, `AlgebraicGeometry.IsBlowupAlong.morphismRestrict`: separatedness, finite-type projectivity and properness, birationality, flat base change, and open restriction.
- `AlgebraicGeometry.Scheme.IdealSheafData.isReduced_blowup`, `AlgebraicGeometry.IsBlowupAlong.isReduced`, `AlgebraicGeometry.Scheme.IdealSheafData.nonempty_blowup_iff_ne_bot`, `AlgebraicGeometry.Scheme.IdealSheafData.isIntegral_blowup`, `AlgebraicGeometry.IsBlowupAlong.isIntegral`: reduced and integral permanence (Stacks Lemma `085S`).
- `AlgebraicGeometry.specIntSpanTwoIdeal`, `AlgebraicGeometry.isBlowupAlong_specIntSpanTwoIdeal_id`, `AlgebraicGeometry.nontrivial_blowup_specIntSpanTwoIdeal`, `AlgebraicGeometry.isEmpty_blowup_bot_specInt`, `AlgebraicGeometry.not_isBlowupAlong_bot_id_specInt`: arithmetic and degenerate witnesses on $\mathrm{Spec}\,\mathbb{Z}$.

**Literature-linked results**

- *theorem, close match* — Existence and uniqueness of universal lifts into a blowup, triviality of blowing up effective Cartier divisors such as (2) on Spec Z, and emptiness of blowing up the zero ideal sheaf. (9 declarations; Görtz & Wedhorn 2020)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*


### Blowups of Geometric Vector Bundles and Flat Base Change

`PaperLib.AlgebraicGeometry.Blowup.VectorBundle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Blowup/VectorBundle.lean) · 34 public theorems · 8 definitions · 712 lines

Given a scheme $X$, a quasi-coherent ideal sheaf $\mathcal{I} \subseteq \mathcal{O}_X$ (`I : X.IdealSheafData`), and a finite locally free $\mathcal{O}_X$-module $\mathcal{E}$ (`E : FiniteLocallyFreeSheaf X`), the geometric total space $\mathbb{V}(\mathcal{E}) = \underline{\mathrm{Spec}}_X(\mathrm{Sym}\,\mathcal{E}^\vee)$ carries the affine bundle projection $q_{\mathcal{E}} : \mathbb{V}(\mathcal{E}) \to X$ and the zero section $0_{\mathcal{E}} : X \to \mathbb{V}(\mathcal{E})$. Because $\mathcal{E}$ is locally free of finite rank over an open cover of $X$, the projection $q_{\mathcal{E}}$ is locally isomorphic to a finite-dimensional affine space projection $\mathbb{A}^r_U \to U$ and is therefore smooth and flat over every base scheme $X$, with no Noetherian, reduced, or constant-rank assumptions.

**Main declarations**

- `AlgebraicGeometry.smooth_totalSpaceScheme_hom`, `AlgebraicGeometry.instSmoothTotalSpaceSchemeHom`, `AlgebraicGeometry.flat_totalSpaceScheme_hom`, `AlgebraicGeometry.instFlatTotalSpaceSchemeHom`: the total space projection `((totalSpaceScheme X).obj E).hom : ((totalSpaceScheme X).obj E).left ⟶ X` is smooth and flat for every finite locally free sheaf `E` on an arbitrary scheme `X`.
- `AlgebraicGeometry.isPullback_totalSpacePullbackFst`: the base-change square relating `𝕍(f^* E)` and `𝕍(E)` over any morphism `f : Y ⟶ X` is cartesian.
- `AlgebraicGeometry.totalSpaceZeroSection`, `AlgebraicGeometry.totalSpaceZeroSection_comp_totalSpacePullbackFst`, `AlgebraicGeometry.isClosedImmersion_totalSpaceZeroSection`: zero-section closed immersion `X ⟶ 𝕍(E)` and its compatibility with `totalSpacePullbackFst f E` over any `f : Y ⟶ X`.
- `AlgebraicGeometry.Scheme.IdealSheafData.blowupBaseChangeIsoTotalSpace`: canonical isomorphism `(I.comap q).blowup ≅ pullback q I.blowupToBase` for the total space projection `q` of `E`.
- `AlgebraicGeometry.Scheme.IdealSheafData.blowupTotalSpaceIsoPullbackTotalSpace`: canonical isomorphism from `(I.comap q).blowup` to the total space `𝕍(τ^* E)` over `I.blowup`, compatible with both the blowup projection to `𝕍(E)` and the bundle projection to `I.blowup`.
- `AlgebraicGeometry.IsBlowupAlong.totalSpacePullbackFst`, `AlgebraicGeometry.IsBlowupAlong.blowupTotalSpaceIsoPullbackTotalSpace`: universal-property formulation for any blowup `τ : Y ⟶ X` satisfying `[IsBlowupAlong I τ]`.
- `AlgebraicGeometry.IsBlowupAlong.totalSpacePullbackFst_invertibleSheaf`, `AlgebraicGeometry.Scheme.IdealSheafData.blowupTotalSpaceIsoPullbackInvertibleSheaf`, `AlgebraicGeometry.IsBlowupAlong.blowupTotalSpaceIsoPullbackInvertibleSheaf`: specialization to line bundles (`InvertibleSheaf X`).
- `AlgebraicGeometry.nontrivial_blowup_totalSpace_specIntSpanTwoIdeal`, `AlgebraicGeometry.isEmpty_blowup_totalSpace_bot_specInt`: concrete nontrivial and degenerate witnesses for the trivial line bundle on `Spec (.of ℤ)`.

**Literature-linked results**

- *theorem, close match* — Smoothness and flatness of geometric vector bundle projections, pullback square compatibility, zero-section interaction with blowups, and Spec Z witnesses. (6 declarations; Fulton 1998)

**Sources**: [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*


