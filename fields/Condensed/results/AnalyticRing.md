# Analytic Ring

Area `PaperLib.Condensed.AnalyticRing` of DeepMind's PaperLib: 3 modules, 91 public theorems, 80 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CompletionFunctor/DiscreteSolidAnalytic` | 5 | The Discrete Solid Pre-Analytic Ring |
| `CompletionFunctor/PreAnalyticCompletion` | 28 | Pre-Analytic Rings, Complete Modules, and the Analytic Completion Functor |
| `PreAnalyticMeasureCompl/AnalyticMeasureCompletion` | 58 | Pre-Analytic Rings, Complete Modules, Reflective Localization, and Solid Witnesses |

### The Discrete Solid Pre-Analytic Ring

`PaperLib.Condensed.AnalyticRing.CompletionFunctor.DiscreteSolidAnalytic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/AnalyticRing/CompletionFunctor/DiscreteSolidAnalytic.lean) · 5 public theorems · 12 definitions · 1,152 lines

This module constructs the discrete solid pre-analytic ring structure `discreteSolidPreAnalyticRing R` on the discrete condensed ring `discrete R` for any ring `R : Type (u + 1)` and proves, under standard Lean axioms, that a condensed `discrete R`-module is complete with respect to `discreteSolidPreAnalyticRing R` if and only if its underlying condensed `R`-module is solid (`CondensedMod.IsSolid R`) across all profinite spaces (`PaperLib.Condensed.AnalyticRing.isCompleteAnalyticMod_discreteSolid_iff`).

**Main definitions**

- `PaperLib.Condensed.AnalyticRing.discreteSolidPreAnalyticRing`: the discrete solid pre-analytic ring structure `R_■` on the discrete condensed ring `discrete R`.
- `PaperLib.Condensed.AnalyticRing.trivialToDiscreteSolidPreAnalyticRingHom`: canonical comparison morphism of pre-analytic rings from `trivialPreAnalyticRing (discrete R)` to `discreteSolidPreAnalyticRing R`.

**Main results**

- `PaperLib.Condensed.AnalyticRing.discreteSolidPreAnalyticRing_gen`, `PaperLib.Condensed.AnalyticRing.discreteSolidPreAnalyticRing_unit_eq`: defining generator functor and unit compatibility equations of `discreteSolidPreAnalyticRing R`.
- `PaperLib.Condensed.AnalyticRing.trivialToDiscreteSolidPreAnalyticRingHom_ringHom`, `PaperLib.Condensed.AnalyticRing.trivialToDiscreteSolidPreAnalyticRingHom_genHom_apply`: underlying condensed ring identity and sectionwise unit factorization of `trivialToDiscreteSolidPreAnalyticRingHom R`.
- `PaperLib.Condensed.AnalyticRing.isCompleteAnalyticMod_discreteSolid_iff`: completeness with respect to `discreteSolidPreAnalyticRing R` coincides with solidity (`CondensedMod.IsSolid R`).

**Sources**: Bhatt & Scholze 2015, *The pro-etale topology for schemes*; [Gleason 1958](https://doi.org/10.1215/ijm/1255454110), *Projective topological spaces*


### Pre-Analytic Rings, Complete Modules, and the Analytic Completion Functor

`PaperLib.Condensed.AnalyticRing.CompletionFunctor.PreAnalyticCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/AnalyticRing/CompletionFunctor/PreAnalyticCompletion.lean) · 28 public theorems · 23 definitions · 1,325 lines

This module develops the general theory of pre-analytic condensed rings and their complete module categories (Clausen–Scholze, *Lectures on Analytic Geometry*, §7):

1. **Free Condensed Modules on Extremally Disconnected Profinite Sets**: Construction of `freeStoneanFunctor A : Stonean.{u} ⥤ CondensedModObj.{u} A` representing sections `Hom(A[S], M) ≃ M(S)` via the small model of `CompHaus.{u}`, proving finite coproduct preservation, projectivity, `EnoughProjectives`, `HasExt.{u + 1}`, and local finite presentability (`IsLocallyFinitelyPresentable.{u + 1}`) of `CondensedModObj.{u} A`.
2. **Pre-Analytic Rings and Morphisms**: `PreAnalyticRing A` packages a finite-coproduct preserving functor `gen : Stonean.{u} ⥤ CondensedModObj.{u} A` together with a natural unit `unit : freeStoneanFunctor A ⟶ gen`, along with morphisms `PreAnalyticRingHom`.
3. **Complete Modules and Analytic Completion**: `IsCompleteAnalyticMod P M` (orthogonality to all `P.unit.app S`), the reflective full subcategory `completeAnalyticFullSubcategory P`, the analytic completion functor `analyticCompletionFunctor P` with idempotent left adjoint unit `analyticCompletionUnit P`, and categorical closure under isomorphisms, retracts, arbitrary limits, finite biproducts, and short exact sequences under `Ext¹` vanishing (always satisfied for `trivialPreAnalyticRing A`).
4. **Trivial Pre-Analytic Rings and Base Change**: The trivial pre-analytic ring `trivialPreAnalyticRing A` and base change along condensed ring homomorphisms as well as flat localizations `baseChange_preAnalyticRing_localization` (with discrete solid pre-analytic rings developed in `DiscreteSolidAnalytic`).

**Main declarations**

- `Condensed.ProfiniteAnalytic.freeStoneanFunctor`, `freeStoneanHomEquiv`, `bijective_of_homEquiv_stonean`: free condensed `A`-modules on `Stonean.{u}`, Yoneda evaluation, projectivity, finite presentability, and `EnoughProjectives`/`HasExt` on `CondensedModObj.{u} A`.
- `Condensed.ProfiniteAnalytic.PreAnalyticRing`, `PreAnalyticRingHom`, `PreAnalyticRingHom.id`, `PreAnalyticRingHom.comp`: pre-analytic ring structures and morphisms over condensed rings.
- `Condensed.ProfiniteAnalytic.IsCompleteAnalyticMod`, `completeAnalyticFullSubcategory`, `isCompleteAnalyticMod_isLimit`, `isCompleteAnalyticMod_biproduct`, `isCompleteAnalyticMod_of_shortExact`: complete modules and categorical closure laws.
- `Condensed.ProfiniteAnalytic.analyticCompletionFunctor`, `analyticCompletionUnit`, `analyticCompletionHomEquivOfIsComplete`, `analyticCompletion_leftAdjoint_idempotent`: reflective analytic completion functor and idempotency.
- `Condensed.ProfiniteAnalytic.trivialPreAnalyticRing`, `baseChangePreAnalyticRing`, `baseChangePreAnalyticRingHom`, `baseChange_preAnalyticRing_localization`, `trivialPreAnalyticRing_nondegenerate_witness`: trivial pre-analytic rings, base change, flat localizations, and concrete `ℤ` witness.

**Literature-linked results**

- *theorem, broader than source* — Enough projectives in condensed modules via free Stonean generators. (1 declaration; Scholze 2019)

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*; [Scholze 2026](https://doi.org/10.48550/arxiv.2605.03655), *Lectures on Analytic Geometry*


### Pre-Analytic Rings, Complete Modules, Reflective Localization, and Solid Witnesses

`PaperLib.Condensed.AnalyticRing.PreAnalyticMeasureCompl.AnalyticMeasureCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/AnalyticRing/PreAnalyticMeasureCompl/AnalyticMeasureCompletion.lean) · 58 public theorems · 45 definitions · 1,453 lines

Develops pre-analytic and analytic rings (Clausen–Scholze condensed mathematics) over a commutative ring `R` under standard Lean axioms.

**Main definitions and results**

- `Condensed.AbelianHuberAnalytic.PreAnalyticRingPkg`, `IsAnalyticComplete`, `analyticLift`: packages a finite-coproduct-preserving measure functor `Stonean.{u} ⥤ CondensedMod.{u} R` with unit `R[-] ⟶ ℳ[-]` and characterizes `P`-complete modules via universal lifting.
- **Categorical closure**: closure under isomorphisms, retracts, zero, limits, products, biproducts, kernels, equalizers, pullbacks, and images, plus extensions and cokernels under `HasCompleteExtensionLifting`.
- `Condensed.AbelianHuberAnalytic.AnalyticRingPkg` and `Condensed.AbelianHuberAnalytic.analyticCompleteModule_reflectiveLocalization`: left-adjoint completion `M ↦ M ⊗_R (R, ℳ)` via a two-step Stonean presentation (`Reflective`).
- **Day's Reflection Theorem** (`reflectiveMonoidalClosedOfIhomClosed`, instantiated on `LightCondMod.{u} R`): induced monoidal closed structure and `L(X ⊗ Y) ≅ L(L X ⊗ L Y)`.
- **Trivial vs. Solid comparison** (`discreteVsSolidInt_analyticRing_witness`): compares `(R, R)` and `(ℤ, ℤ_■)`, verifying solid completeness of `ℤ`, `ℤ_2`, `∏_ℕ ℤ`, `ℤ[S]^■`, agreement on `PUnit`, and strict separation via `ℤ[Ultrafilter ℕ]`.

**Literature-linked results**

- *theorem, broader than source* — Reflective localization of complete analytic modules. (1 declaration; Adámek & Rosický 1994)

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*; [Scholze 2026](https://doi.org/10.48550/arxiv.2605.03655), *Lectures on Analytic Geometry*; [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*


