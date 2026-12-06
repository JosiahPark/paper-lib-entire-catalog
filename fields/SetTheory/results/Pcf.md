# Pcf

Area `PaperLib.SetTheory.Pcf` of DeepMind's PaperLib: 5 modules, 284 public theorems, 42 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ExactUpperBoundGenerator/PcfGenerators` | 86 | Shelah's PCF Theory: Exact Upper Bounds, Ideal Generators, Compactness, and Transitivity |
| `Generators` | 57 | PCF Spectra, Ideals, Generators, Upper Bounds Modulo Ideals, and Covering Bounds |
| `ReducedProductScale/ShelahPcfTrueCofinalityJbdIdeal` | 82 | Shelah PCF Theory: True Cofinality, `pcf(A)`, and the Bounded Ideals `J_{<λ}` |
| `Scales` | 29 | PCF Theory: Filter-Relative Dominance, Scales, and True Cofinality |
| `ShelahPcfGeneratorsJgIdeal/ShelahPcfLocalization` | 30 | Shelah PCF Theory: Localization, Ideal Compactness, and the Good-Point Dichotomy |

### Shelah's PCF Theory: Exact Upper Bounds, Ideal Generators, Compactness, and Transitivity

`PaperLib.SetTheory.Pcf.ExactUpperBoundGenerator.PcfGenerators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Pcf/ExactUpperBoundGenerator/PcfGenerators.lean) · 86 public theorems · 12 definitions · 1,287 lines

This module develops foundational theorems of Shelah's possible cofinalities (PCF) theory under standard Lean axioms on canonical `Mathlib` and `PaperLib` carriers (`Order.Ideal`, `Ultrafilter`, `Ordinal`, `Cardinal.IsRegular`, `Order.Ideal.IdealLe`, `Order.Ideal.IdealLt`, `Cardinal.IsTrueCofinality`):

1. **Ultrafilter–maximal-ideal duality and progressive regular families**: We establish the canonical bijection between `Ultrafilter ι` and maximal ideals on `Set ι` (`ultrafilterDualIdeal`, `ultrafilterOfMaximalIdeal`), define progressive families of regular cardinals (`IsProgressiveRegularFamily`), and show that for every family of regular cardinals and every ultrafilter `U`, the ultraproduct order admits a unique true cofinality (`existsUnique_hasUltrafilterTrueCofinality`).
2. **PCF sets and Shelah's ideals `J_{<λ}` and `J_{≤λ}`**: We define `pcfSet`, the localized `pcfSetOn`, and Shelah's ideals `pcfLtIdeal` and `pcfLeIdeal`, proving equivalence with maximal ideals (`mem_pcfSet_iff_exists_isMaximal`), the cardinality lower bound `#ι < μ` for progressive families (`card_lt_of_mem_pcfSet`), `Set.range a ⊆ pcfSet a`, finite union additivity, monotonicity, and `pcfLeIdeal a lam = pcfLtIdeal a (Order.succ lam)`.
3. **Exact upper bounds modulo an ideal (`IsExactUpperBoundModIdeal`)**: We formalize `<_J`-exact upper bounds of ordinal-valued families modulo an ideal `J`, prove invariance under `=_J`, uniqueness modulo `J`, monotonicity in `J`, positivity `0 <_J g`, and the full equivalence bridging strictly `<_J`-increasing sequences with an exact upper bound `fun i ↦ (a i).ord` and true cofinality `Cardinal.IsTrueCofinality J (fun i ↦ (a i).ord.ToType)`.
4. **Ideal generators (`IsPcfGenerator`) and ultrafilter compactness (`max pcf`)**: We link exact upper bounds modulo `pcfLtIdeal a lam` to membership in `pcfLeIdeal a lam` and `max pcf(B) = λ` on the equality locus `{i | g i = (a i).ord}` (`mem_pcfLeIdeal_eq_ord`, `isGreatest_pcfSetOn_eq_ord`), formalize generators `pcfLeIdeal a lam = pcfLtIdeal a lam ⊔ Order.Ideal.principal B`, prove uniqueness modulo `pcfLtIdeal a lam`, and establish ultrafilter compactness (`exists_finset_generator_cover` and `max pcf(A)`).
5. **Shelah's transitivity theorem (`shelah_pcfClosure_transitive_cofinality`)**: Using the Fubini bind ultrafilter `U.bind D` and a Tukey/Galois comparison pair, we prove the localized inclusion `pcfSetOn b Y ⊆ pcfSet a` whenever `#Y < a i` for all `i`, and deduce `pcfSet b ⊆ pcfSet a` whenever `∀ j, b j ∈ pcfSet a` and `∀ i, #κ < a i`.
6. **Non-vacuity and sharpness witnesses**: We characterize `pcfSet` for finite families, exhibit concrete regular-cardinal and two-cardinal generator/eub witnesses, and prove sharpness failures without regularity or strict upper bounds.

**Main declarations**

- `SetTheory.WadgeMeasurablePcfGen.ultrafilterDualIdeal`
- `SetTheory.WadgeMeasurablePcfGen.ultrafilterOfMaximalIdeal`
- `SetTheory.WadgeMeasurablePcfGen.IsProgressiveRegularFamily`
- `SetTheory.WadgeMeasurablePcfGen.IsProgressiveRegularFamily.card_lt_of_mem_pcfSet`
- `SetTheory.WadgeMeasurablePcfGen.HasUltrafilterTrueCofinality`
- `SetTheory.WadgeMeasurablePcfGen.existsUnique_hasUltrafilterTrueCofinality`
- `SetTheory.WadgeMeasurablePcfGen.pcfSet`, `SetTheory.WadgeMeasurablePcfGen.pcfSetOn`
- `SetTheory.WadgeMeasurablePcfGen.pcfLtIdeal`, `SetTheory.WadgeMeasurablePcfGen.pcfLeIdeal`
- `SetTheory.WadgeMeasurablePcfGen.IdealEq`
- `SetTheory.WadgeMeasurablePcfGen.IsExactUpperBoundModIdeal`
- `SetTheory.WadgeMeasurablePcfGen.isTrueCofinality_iff_exists_isExactUpperBoundModIdeal`
- `SetTheory.WadgeMeasurablePcfGen.IsExactUpperBoundModIdeal.mem_pcfLeIdeal_eq_ord`
- `SetTheory.WadgeMeasurablePcfGen.IsExactUpperBoundModIdeal.isGreatest_pcfSetOn_eq_ord`
- `SetTheory.WadgeMeasurablePcfGen.IsPcfGenerator`
- `SetTheory.WadgeMeasurablePcfGen.exists_finset_generator_cover`
- `SetTheory.WadgeMeasurablePcfGen.exists_isGreatest_pcfSet_of_isPcfGenerator_cover`
- `SetTheory.WadgeMeasurablePcfGen.shelah_pcfClosure_transitive_cofinality`

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Shelah 1994](https://doi.org/10.1093/oso/9780198537854.001.0001), *Cardinal Arithmetic*; [Abraham & Magidor 2010](https://doi.org/10.1007/978-1-4020-5764-9_15), *Cardinal Arithmetic*


### PCF Spectra, Ideals, Generators, Upper Bounds Modulo Ideals, and Covering Bounds

`PaperLib.SetTheory.Pcf.Generators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Pcf/Generators.lean) · 57 public theorems · 9 definitions · 1,499 lines

This module develops core PCF-theoretic infrastructure in `Cardinal` using standard Lean axioms:

1. **PCF spectrum and ideals**: `Cardinal.pcfSet` ($\mathrm{pcf}(a)$), subset spectrum `Cardinal.pcfOn` ($\mathrm{pcf}_s(a)$), the PCF ideal `Cardinal.pcfIdeal` ($J_{<\lambda}[a]$), and PCF generators `Cardinal.IsPCFGenerator`, together with existence of true cofinalities modulo maximal ideals and principal-ideal membership.
2. **Upper bounds modulo ideals**: `Cardinal.IsUpperBoundMod`, `Cardinal.IsLeastUpperBoundMod`, and `Cardinal.IsExactUpperBoundMod`, equivalence of least upper bounds with minimal upper bounds, exact-implies-least, characterization of top exact upper bounds as scales, and existence of least upper bounds modulo $(\max(\aleph_0, |I|))^+$-complete ideals.
3. **Cofinal $\mathbb{N}$-sequences and SSH spectra**: pointwise domination modulo the Fréchet filter, existence of strictly $<_{\mathrm{atTop}}$-increasing sequences of length $\tau^+$, characterization of $J_{<\tau^+}[a]$ as the finite ideal, and the SSH identification $\mathrm{pcf}(a) = \mathrm{range}(a) \cup \{\tau^+\}$.
4. **Generator decomposition and covering bounds**: universal lower bounds $\kappa \le \mathrm{cof}(\prod a)$ for $\kappa \in \mathrm{pcf}(a)$, the finite generator cofinality theorem $\mathrm{cof}(\prod a) = \max \mathrm{pcf}(a)$, and unconditional covering-number evaluations $\mathrm{cof}([\tau]^{\le \omega})$ under $\mathrm{SCH}$ and $\mathrm{GCH}$.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_isTrueCofinality_of_isMaximal`, `pcfSet`, `pcfSet_def`, `mem_pcfSet_iff`, `IsRegular.of_mem_pcfSet`, `mem_pcfSet_of_isRegular`, `pcfOn`, `pcfOn_def`, `mem_pcfOn_iff`, `exists_mem_pcfOn_of_isMaximal`, `pcfOn_subset_pcfSet`, `pcfOn_univ`, `isTrueCofinality_const_of_card_lt`, `pcfSet_const_of_card_lt`, `pcfIdeal`, `mem_pcfIdeal_iff`, `mem_pcfIdeal_iff_forall_pcfOn_lt`, `pcfIdeal_mono`, `pcfIdeal_le_of_isMaximal`, `univ_mem_pcfIdeal_iff`, `finite_mem_pcfIdeal_of_forall_lt`, `pcfIdeal_const_eq_bot_of_le`, `pcfIdeal_const_eq_top_of_lt`, `IsPCFGenerator`, `isPCFGenerator_def`, `isPCFGenerator_iff`, `IsPCFGenerator.not_mem_of_isMaximal_eq`, `isPCFGenerator_empty_of_not_mem_pcfSet`, `IsUpperBoundMod`, `isUpperBoundMod_def`, `isUpperBoundMod_iff`, `IsLeastUpperBoundMod`, `isLeastUpperBoundMod_def`, `isLeastUpperBoundMod_iff`, `IsUpperBoundMod.min`, `isLeastUpperBoundMod_iff_minimal`, `IsLeastUpperBoundMod.eq_mod`, `IsExactUpperBoundMod`, `isExactUpperBoundMod_def`, `isExactUpperBoundMod_iff` …

**Sources**: [Shelah 1994](https://doi.org/10.1093/oso/9780198537854.001.0001), *Cardinal Arithmetic*; [Abraham & Magidor 2010](https://doi.org/10.1007/978-1-4020-5764-9_15), *Cardinal Arithmetic*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Shelah PCF Theory: True Cofinality, `pcf(A)`, and the Bounded Ideals `J_{<λ}`

`PaperLib.SetTheory.Pcf.ReducedProductScale.ShelahPcfTrueCofinalityJbdIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Pcf/ReducedProductScale/ShelahPcfTrueCofinalityJbdIdeal.lean) · 82 public theorems · 14 definitions · 1,380 lines

Flags: 1 formalization caveat

This module develops Shelah's theory of possible cofinalities (`pcf`) under standard Lean axioms: ideal and ultrafilter reduced product orders, exact scales and true cofinality, the `pcf` spectrum `pcfSpectrum`, the bounded ideals `shelahBoundedIdeal` ($J_{<\lambda}$), and Shelah's generator, compactness, cardinality ($|\mathrm{pcf}(A)| \le 2^{|A|}$), and $\mathrm{cf}(\prod A) = \max\mathrm{pcf}(A)$ theorems for every strongly progressive set $A$ of regular cardinals.

**Public declarations** (extracted from source; the module docstring lists none)

`IdealLeMod`, `idealLeMod_def`, `idealLeMod_iff`, `IdealLtMod`, `idealLtMod_def`, `idealLtMod_iff`, `idealLeMod_refl`, `IdealLeMod.trans`, `IdealLtMod.trans`, `IdealLtMod.irrefl`, `IdealLtMod.asymm`, `restrictIdeal`, `restrictIdeal_def`, `mem_restrictIdeal_iff`, `restrictIdeal_eq_sup_principal`, `le_restrictIdeal`, `restrictIdeal_anti`, `restrictIdeal_restrictIdeal`, `restrictIdeal_univ`, `restrictIdeal_isProper_iff`, `ultrafilterIdeal`, `ultrafilterIdeal_def`, `mem_ultrafilterIdeal_iff`, `compl_mem_ultrafilterIdeal_iff`, `ultrafilterIdeal_isProper`, `ultrafilterIdeal_isMaximal`, `isMaximal_exists_ultrafilter`, `IsProgressiveCardinalSet`, `isProgressiveCardinalSet_def`, `isProgressiveCardinalSet_iff`, `IsProgressiveCardinalSet.mono`, `IsProgressiveCardinalSet.small`, `IsStronglyProgressiveCardinalSet`, `isStronglyProgressiveCardinalSet_def`, `isStronglyProgressiveCardinalSet_iff`, `IsStronglyProgressiveCardinalSet.isProgressive`, `IsStronglyProgressiveCardinalSet.small`, `IsStronglyProgressiveCardinalSet.mono`, `isStronglyProgressive_of_finite`, `IsScaleOnSet` …

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Shelah 1994](https://doi.org/10.1093/oso/9780198537854.001.0001), *Cardinal Arithmetic*; [Abraham & Magidor 2010](https://doi.org/10.1007/978-1-4020-5764-9_15), *Cardinal Arithmetic*


### PCF Theory: Filter-Relative Dominance, Scales, and True Cofinality

`PaperLib.SetTheory.Pcf.Scales` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Pcf/Scales.lean) · 29 public theorems · 5 definitions · 511 lines

This module develops the order-theoretic and cardinal foundations of Shelah's PCF theory on canonical `Mathlib` carriers (`Ordinal`, `Cardinal`, `Filter`, `Order.IsCofinal`):

1. **Pointwise dominance modulo a filter (`PaperLib.Ordinal.EventuallyLtMod`, `PaperLib.Ordinal.EventuallyLeMod`)**: Given a filter `F : Filter ι` and a family of ordered types `α : ι → Type*`, we define `PaperLib.Ordinal.EventuallyLtMod F f g` as `∀ᶠ i in F, f i < g i` and `PaperLib.Ordinal.EventuallyLeMod F f g` as `∀ᶠ i in F, f i ≤ g i`, with definitional unfolding (`_def`, `@[grind =] _iff`), transitivity, irreflexivity/asymmetry when `F.NeBot`, and `Filter.atTop` characterizations.
2. **Modular scales and true cofinality (`PaperLib.Cardinal.IsModScale`, `PaperLib.Cardinal.HasTrueCofinality`)**: For a cardinal sequence `lam : ι → Cardinal.{u}` and filter `F : Filter ι`, a map `f : κ.ord.ToType → ∀ i, (lam i).ord.ToType` is a modular scale of length `κ` (`PaperLib.Cardinal.IsModScale lam F κ f`) if it is strictly increasing modulo `F` and cofinal modulo `F` with respect to `<` (`EventuallyLtMod`). For `ℵ₀ ≤ κ`, cofinality with `<` is equivalent to cofinality with `≤` (`PaperLib.Cardinal.isModScale_iff_le`). We define `PaperLib.Cardinal.HasTrueCofinality lam F κ` as `κ.IsRegular ∧ ∃ f, IsModScale lam F κ f`, prove uniqueness of true cofinality when `F.NeBot` (`PaperLib.Cardinal.HasTrueCofinality.unique`), minimality among all scale lengths (`PaperLib.Cardinal.HasTrueCofinality.le_of_isModScale`), and equivalence with being the least length of a modular scale when `ℵ₀ ≤ κ` (`PaperLib.Cardinal.hasTrueCofinality_iff_isLeast_isModScale`).
3. **Cofinal projections along `Filter.atTop`**: For a positive cardinal `θ`, `lam : θ.ord.ToType → Cardinal.{u}` with `∀ i, 0 < lam i`, a cardinal `κ`, a scale `IsModScale lam Filter.atTop κ f`, and any `A : Set κ.ord.ToType` with `#A = κ`, eventually for `i` in `Filter.atTop`, the image `{ f α i | α ∈ A }` is cofinal in `(lam i).ord.ToType` (`PaperLib.Cardinal.eventually_isCofinal_image_of_isModScale`). When each `lam i` is regular, this yields `∀ᶠ i in Filter.atTop, #{ f α i | α ∈ A } = lam i` (`PaperLib.Cardinal.eventually_mk_image_eq_of_isModScale`).
4. **Filter-relative scales (`PaperLib.Cardinal.IsFilterScale`)**: We formalize filter-relative scales with respect to a family of coordinate filters `D : ∀ i, Filter (lam i).ord.ToType` and base filter `F : Filter ι`, prove unfolding equations, and prove that every modular scale `IsModScale lam F κ f` with `∀ i, 0 < lam i` is a filter-relative scale for `fun _ ↦ Filter.atTop` (`PaperLib.Cardinal.IsModScale.isFilterScale`).
5. **Concrete witnesses**: We verify `PaperLib.Cardinal.HasTrueCofinality (fun _ : (ℵ₀ : Cardinal.{u}).ord.ToType ↦ ℵ₁) Filter.atTop ℵ₁` (`PaperLib.Cardinal.hasTrueCofinality_const_aleph_one`) and refute true cofinality `ℵ₀` for the same constant sequence (`PaperLib.Cardinal.not_hasTrueCofinality_const_aleph_one_aleph0`).

**Main declarations**

- `PaperLib.Ordinal.EventuallyLtMod`, `PaperLib.Ordinal.eventuallyLtMod_def`, `PaperLib.Ordinal.eventuallyLtMod_iff`, `PaperLib.Ordinal.EventuallyLtMod.eventuallyLeMod`, `PaperLib.Ordinal.EventuallyLtMod.trans`, `PaperLib.Ordinal.EventuallyLtMod.trans_le`, `PaperLib.Ordinal.EventuallyLtMod.irrefl`, `PaperLib.Ordinal.EventuallyLtMod.asymm`, `PaperLib.Ordinal.eventuallyLtMod_atTop_iff`
- `PaperLib.Ordinal.EventuallyLeMod`, `PaperLib.Ordinal.eventuallyLeMod_def`, `PaperLib.Ordinal.eventuallyLeMod_iff`, `PaperLib.Ordinal.EventuallyLeMod.refl`, `PaperLib.Ordinal.EventuallyLeMod.trans`, `PaperLib.Ordinal.EventuallyLeMod.trans_lt`, `PaperLib.Ordinal.eventuallyLeMod_atTop_iff`
- `PaperLib.Cardinal.IsModScale`, `PaperLib.Cardinal.isModScale_def`, `PaperLib.Cardinal.isModScale_iff`, `PaperLib.Cardinal.isModScale_iff_le`
- `PaperLib.Cardinal.HasTrueCofinality`, `PaperLib.Cardinal.hasTrueCofinality_def`, `PaperLib.Cardinal.hasTrueCofinality_iff`, `PaperLib.Cardinal.HasTrueCofinality.unique`, `PaperLib.Cardinal.HasTrueCofinality.le_of_isModScale`, `PaperLib.Cardinal.hasTrueCofinality_iff_isLeast_isModScale`
- `PaperLib.Cardinal.eventually_isCofinal_image_of_isModScale`, `PaperLib.Cardinal.eventually_mk_image_eq_of_isModScale`
- `PaperLib.Cardinal.IsFilterScale`, `PaperLib.Cardinal.isFilterScale_def`, `PaperLib.Cardinal.isFilterScale_iff`, `PaperLib.Cardinal.IsModScale.isFilterScale`
- `PaperLib.Cardinal.hasTrueCofinality_const_aleph_one`, `PaperLib.Cardinal.not_hasTrueCofinality_const_aleph_one_aleph0`
- (`\label{sec:pcf-scales}`, following S. Shelah, *Cardinal Arithmetic*, Oxford Logic Guides 29, 1994):
- `\label{def:pcf-scales-eventually-mod-order}`: `PaperLib.Ordinal.EventuallyLtMod`, `PaperLib.Ordinal.EventuallyLeMod`.
- `\label{lem:pcf-scales-eventually-mod-order-props}`: `PaperLib.Ordinal.EventuallyLtMod.trans`, `PaperLib.Ordinal.EventuallyLtMod.irrefl`, `PaperLib.Ordinal.EventuallyLtMod.asymm`, `PaperLib.Ordinal.eventuallyLtMod_atTop_iff`, `PaperLib.Ordinal.EventuallyLeMod.refl`, `PaperLib.Ordinal.EventuallyLeMod.trans`, `PaperLib.Ordinal.eventuallyLeMod_atTop_iff`.
- `\label{def:pcf-scales-mod-scale-and-tcf}`: `PaperLib.Cardinal.IsModScale`, `PaperLib.Cardinal.HasTrueCofinality`.
- `\label{lem:pcf-scales-isModScale-iff-le}`: `PaperLib.Cardinal.isModScale_iff_le`.
- `\label{thm:pcf-scales-hasTrueCofinality-unique-and-isLeast}`: `PaperLib.Cardinal.HasTrueCofinality.unique`, `PaperLib.Cardinal.HasTrueCofinality.le_of_isModScale`, `PaperLib.Cardinal.hasTrueCofinality_iff_isLeast_isModScale`.
- `\label{thm:pcf-scales-eventually-isCofinal-image-of-isModScale}`: `PaperLib.Cardinal.eventually_isCofinal_image_of_isModScale`, `PaperLib.Cardinal.eventually_mk_image_eq_of_isModScale`.
- `\label{def:pcf-scales-isFilterScale}`: `PaperLib.Cardinal.IsFilterScale`.
- `\label{thm:pcf-scales-isModScale-isFilterScale}`: `PaperLib.Cardinal.IsModScale.isFilterScale`.
- `\label{ex:pcf-scales-tcf-const-aleph-one}`: `PaperLib.Cardinal.hasTrueCofinality_const_aleph_one`, `PaperLib.Cardinal.not_hasTrueCofinality_const_aleph_one_aleph0`.

**Literature-linked results**

- *theorem, exact match* — Pointwise dominance &lt;_{F} and ≤_{F} modulo a filter F, modular scales of regular length κ, uniqueness and least-length characterization of true cofinality tcf(∏ λ_i / F), F-eventual coordinate cofinality, and filter scales. (5 declarations; Shelah 1994; Abraham & Magidor 2010; Jech 2003)

**Sources**: [Shelah 1994](https://doi.org/10.1093/oso/9780198537854.001.0001), *Cardinal Arithmetic*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Abraham & Magidor 2010](https://doi.org/10.1007/978-1-4020-5764-9_15), *Cardinal Arithmetic*


### Shelah PCF Theory: Localization, Ideal Compactness, and the Good-Point Dichotomy

`PaperLib.SetTheory.Pcf.ShelahPcfGeneratorsJgIdeal.ShelahPcfLocalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Pcf/ShelahPcfGeneratorsJgIdeal/ShelahPcfLocalization.lean) · 30 public theorems · 2 definitions · 1,229 lines

This module develops structural localization, filtered generator compactness, additive locality, singular-limit successor jumps, and Shelah's scale-club good-point dichotomy under standard Lean axioms, unifying the `Set Cardinal`-based `pcfSpectrum` / `shelahBoundedIdeal` API with the family-based `pcfSet` / `pcfLtIdeal` / `IsPcfGenerator` / `IsExactUpperBoundModIdeal` API:

1. **Spectrum–ideal bridges, hull size, and transitive closure**: exact equivalence between `pcfSpectrum A` and `pcfSet` (via `Shrink.{u} A` and via `Cardinal.lift.{u + 1}`), exact ideal identities `shelahBoundedIdeal A lam = pcfLtIdeal ...` and `shelahBoundedIdeal A (Order.succ lam) = pcfLeIdeal ...`, ideal-jump characterization `lam ∈ pcfSpectrum A ↔ shelahBoundedIdeal A (Order.succ lam) ≠ shelahBoundedIdeal A lam`, and exact transitive closure `pcfSpectrum (pcfSpectrum A) = pcfSpectrum A`.
2. **Filtered $J_{<\lambda}$ ideal, single-set generators, and exact upper bounds**: existence of single-set generators `B_lam : Set A` with `shelahBoundedIdeal A (Order.succ lam) = shelahBoundedIdeal A lam ⊔ Order.Ideal.principal B_lam`, `B_lam ∉ shelahBoundedIdeal A lam`, true cofinality `lam` on `J_{<lam} ↾ B_lam`, exact upper bound realization `fun a ↦ a.1.ord`, uniqueness modulo `J_{<lam}[A]`, and filtered generator basis compactness.
3. **Generator additive locality, singular-limit no-gap, and good-point dichotomy**: `PaperLib.SetTheory.Pcf.IsGoodScalePoint` and Shelah's scale-club good-point / exact-upper-bound dichotomy, additive locality on small subsets `S ⊆ pcfSpectrum A` (`#S ≤ #A`), the singular-limit jump `Order.succ (sSup S) ≤ max (pcfSpectrum S) ∈ pcfSpectrum A`, generator localization `IsGreatest (pcfSpectrum (Subtype.val '' B_lam)) lam`, and finite-union additivity.

**Main definitions**

- `PaperLib.SetTheory.Pcf.IsGoodScalePoint`: good scale point of regular cofinality `κ` below `δ` for an ordinal sequence modulo an ideal `I`.

**Main results**

- `PaperLib.SetTheory.Pcf.pcfSpectrum_eq_pcfSet`, `PaperLib.SetTheory.Pcf.lift_image_pcfSpectrum_eq_pcfSet`, `PaperLib.SetTheory.Pcf.shelahBoundedIdeal_eq_pcfLtIdeal`, `PaperLib.SetTheory.Pcf.shelahBoundedIdeal_succ_eq_pcfLeIdeal`, `PaperLib.SetTheory.Pcf.mem_shelahBoundedIdeal_iff_mem_pcfLtIdeal`: bridges between the `Set Cardinal` and family-indexed PCF frameworks.
- `PaperLib.SetTheory.Pcf.pcfSpectrum_empty`, `PaperLib.SetTheory.Pcf.mem_pcfSpectrum_iff_shelahBoundedIdeal_succ_ne`, `PaperLib.SetTheory.Pcf.pcfSpectrum_pcfSpectrum_eq`, `PaperLib.SetTheory.Pcf.pcfBasicProperties_hullSize_leTwoPowCardA`: ideal-jump characterization, exact transitive closure, hull cardinality bound, and `max pcf`.
- `PaperLib.SetTheory.Pcf.symmDiff_mem_of_shelahBoundedIdeal_succ_eq`, `PaperLib.SetTheory.Pcf.exists_pcfGenerator_of_mem_pcfSpectrum`, `PaperLib.SetTheory.Pcf.mem_shelahBoundedIdeal_iff_exists_finset_generator_cover`, `PaperLib.SetTheory.Pcf.shelahBoundedIdeal_eq_biSup_principal`, `PaperLib.SetTheory.Pcf.shelahJltLambda_normalFiltered_trueCofinality`: single-set generators, exact upper bound realization, uniqueness, and filtered generator compactness.
- `PaperLib.SetTheory.Pcf.isGoodScalePoint_of_isExactUpperBoundModIdeal`, `PaperLib.SetTheory.Pcf.cof_iSup_good_eq_of_isGoodScalePoint`, `PaperLib.SetTheory.Pcf.cof_iSup_eq_of_isGoodScalePoint_of_monotone`: Shelah's scale-club good-point theorem and cofinality preservation on the good locus.
- `PaperLib.SetTheory.Pcf.isStronglyProgressive_of_subset_pcfSpectrum`, `PaperLib.SetTheory.Pcf.isGreatest_pcfSpectrum_image_of_generator`, `PaperLib.SetTheory.Pcf.pcfSpectrum_union_eq`, `PaperLib.SetTheory.Pcf.pcfSpectrum_biUnion_finset`, `PaperLib.SetTheory.Pcf.pcfGenerator_additiveLocality_noInaccessibleGap`: additive locality, singular-limit successor jump, generator spectrum localization, and finite-union additivity.
- `PaperLib.SetTheory.Pcf.sSup_infiniteStronglyProgressiveSet`, `PaperLib.SetTheory.Pcf.isSingular_sSup_infiniteStronglyProgressiveSet`, `PaperLib.SetTheory.Pcf.infiniteStronglyProgressiveSet_succ_sSup_le_max`, `PaperLib.SetTheory.Pcf.exists_isGoodScalePoint_cof_iSup_ne`: canonical singular-limit and good-point sharpness results.

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


