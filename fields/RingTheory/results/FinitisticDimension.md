# Finitistic Dimension

Area `PaperLib.RingTheory.FinitisticDimension` of DeepMind's PaperLib: 20 modules, 254 public theorems, 86 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlmostPerfect` | 9 | Positselski, Bazzoni–Positselski, and Perfect-Coefficient Finitistic Criteria |
| `Basic` | 32 | Big Finitistic Projective and Flat Dimensions of Commutative Rings |
| `BassProjective` | 3 | Bass's Projective Finitistic Dimension Lower Bound for Noetherian Rings |
| `CardinalDimension` | 11 | Cardinal Homological Dimension Theorems of Kuratowski and Goblot |
| `FlatDimension` | 41 | Flat Dimension of Modules over Commutative Rings |
| `FlatGluing` | 8 | Away-Localization Projective Bounds, Flat Gluing, and the Finitistic Flat Dimension Formula |
| `Idealization` | 11 | Idealization Formulas and Bounds for Finitistic Dimensions |
| `IdealizationTor` | 3 | Positive `Tor` Vanishing and Regularity for Idealizations `H ⋉ (H ⧸ sH)` |
| `MittagLeffler` | 10 | Raynaud–Gruson Mittag–Leffler Factorization and $\aleph_1$-Bound on Projective Dimension |
| `NilpotentLift` | 8 | Nilpotent-Ideal Lifting Criteria and `Tor` Vanishing for Finite Flat Dimension |
| `Noetherian` | 8 | Flat Finitistic Dimension and Local Depth Supremum of Commutative Noetherian Rings |
| `Noncommutative` | 22 | Left and Right Big Finitistic Projective Dimensions of Noncommutative Rings |
| `Osofsky` | 18 | Osofsky's Theorem A on Boolean-Independent Idempotents |
| `Perfect` | 24 | T-Nilpotence, Bass's Theorem P, and Local Projective Nakayama |
| `Pullback` | 8 | Flat Finitistic Dimension Bound for Pullbacks along a Field |
| `RaynaudGruson` | 5 | The Raynaud–Gruson Big Finitistic Projective Dimension Theorem for Noetherian Rings |
| `RaynaudGrusonDevissage` | 7 | Mittag–Leffler Projectivity Criterion and Noetherian Countable Eklof Dévissage |
| `RegularShift` | 12 | Regular-Element Shift for Projective and Flat Dimensions |
| `Simson` | 3 | Eklof's Filtration Lemma and Simson's Flat Projective Dimension Theorem |
| `WeakGlobalDimension` | 11 | Bridge Between Flat Dimension, Weak Global Dimension, and Finitistic Flat Dimension |

### Positselski, Bazzoni–Positselski, and Perfect-Coefficient Finitistic Criteria

`PaperLib.RingTheory.FinitisticDimension.AlmostPerfect` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FinitisticDimension/AlmostPerfect.lean) · 9 public theorems · 2 definitions · 1,251 lines

This module establishes the Positselski and Bazzoni–Positselski projective-dimension criteria along a nonzerodivisor `s` in a commutative ring `R`, together with the finitistic-dimension consequences of Bass's Theorem P:

1. **Positselski strong-flatness criterion** (`ModuleCat.hasProjectiveDimensionLE_one_of_flat_of_localized_and_quotient`): for a nonzerodivisor `s : R`, a flat module `F` whose localization `F_s` is projective over `R_s` and whose reductions `F / s^j F` are projective over `R / s^j R` for all `j ≥ 1` has projective dimension `≤ 1`.
2. **Bazzoni–Positselski almost-perfect criterion** (`ModuleCat.hasProjectiveDimensionLE_one_of_s_almostPerfect`): when `R_s` and all `R / s^j R` (`j ≥ 1`) are left perfect, every module `M` sitting in a short exact sequence `0 → F₁ → F₀ → M → 0` with flat `F₀, F₁` has projective dimension `≤ 1`.
3. **Bass finitistic zero characterization and local nilpotent-radical power series**: a nontrivial commutative ring `R` is left perfect iff `FPD(R) = 0` (which also forces `FFD(R) = 0`); consequently, for any local commutative ring `R` with nilpotent maximal ideal, `FPD(R⟦X⟧) = 1` and `FFD(R⟦X⟧) = 1`.

**Main declarations**

- `ModuleCat.hasProjectiveDimensionLE_one_of_flat_of_localized_and_quotient`
- `ModuleCat.hasProjectiveDimensionLE_one_of_s_almostPerfect`
- `Ring.isLeftPerfect_iff_finitisticProjectiveDimension_eq_zero`, `Ring.finitisticProjectiveDimension_eq_zero_of_isLeftPerfect`, `Ring.finitisticFlatDimension_eq_zero_of_isLeftPerfect`
- `Ring.isLeftPerfect_powerSeries_quotient_span_X_pow`, `Ring.isLeftPerfect_localizationAway_X_of_isLocalRing_of_isNilpotent`, `Ring.finitisticDimensions_powerSeries_of_isLocalRing_of_isNilpotent`
- `ModuleCat.hasProjectiveDimensionLE_one_localizationAway_X_zmod_two`

**Literature-linked results**

- *theorem, exact match* — Proves the Positselski and Bazzoni–Positselski projective-dimension-at-most-one criteria along a nonzerodivisor and deduces finitistic dimensions of formal power series rings over local rings with nilpotent maximal ideal. (4 declarations; Bazzoni & Positselski 2019)
- *theorem, exact match* — Proves that a commutative ring is perfect if and only if its big finitistic projective dimension is zero, and implies vanishing of big finitistic flat dimension. (3 declarations; Bass 1960)

**Sources**: [Göbel & Trlifaj 2006](https://doi.org/10.1515/9783110199727), *Approximations and Endomorphism Algebras of Modules*; [Bazzoni & Positselski 2019](https://doi.org/10.1016/j.jalgebra.2019.05.018), *S-almost perfect commutative rings*; [Bass 1960](https://doi.org/10.1090/s0002-9947-1960-0157984-8), *Finitistic Dimension and a Homological Generalization of Semi-Primary Rings*


### Big Finitistic Projective and Flat Dimensions of Commutative Rings

`PaperLib.RingTheory.FinitisticDimension.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FinitisticDimension/Basic.lean) · 32 public theorems · 3 definitions · 929 lines

This module defines and develops the basic theory of the big finitistic projective dimension `Ring.finitisticProjectiveDimension` and the big finitistic flat dimension `Ring.finitisticFlatDimension` of a commutative ring `R`, valued in `WithBot ℕ∞` in keeping with `CategoryTheory.projectiveDimension`, `Module.flatDimension`, `TauCeti.globalDimension`, and `Ring.weakGlobalDimension`.

**Main declarations**

- `Ring.finitisticProjectiveDimension`, `Ring.finitisticFlatDimension`: supremum of `CategoryTheory.projectiveDimension M` (resp. `Module.flatDimension R M`) over all modules `M : ModuleCat.{v} R` of finite projective (resp. flat) dimension.
- `Ring.finitisticProjectiveDimension_def`, `Ring.finitisticProjectiveDimension_le_iff`, `Ring.finitisticProjectiveDimension_le_natCast_iff`, `Ring.finitisticProjectiveDimension_eq_bot_iff_subsingleton`, `Ring.zero_le_finitisticProjectiveDimension`, `Ring.finitisticProjectiveDimension_le_globalDimension`, `Ring.finitisticProjectiveDimension_eq_finitisticProjectiveDimension`, `RingEquiv.finitisticProjectiveDimension_eq`: core API for `finitisticProjectiveDimension`.
- `Ring.finitisticFlatDimension_def`, `Ring.finitisticFlatDimension_le_iff`, `Ring.finitisticFlatDimension_le_natCast_iff`, `Ring.finitisticFlatDimension_eq_bot_iff_subsingleton`, `Ring.zero_le_finitisticFlatDimension`, `Ring.finitisticFlatDimension_le_globalDimension`, `RingEquiv.finitisticFlatDimension_eq`: core API for `finitisticFlatDimension` (comparison with `Ring.weakGlobalDimension` is in `PaperLib.RingTheory.FinitisticDimension.WeakGlobalDimension`).
- `ModuleCat.hasProjectiveDimensionLE_prodRing_iff`, `Ring.finitisticProjectiveDimension_prod`, `Ring.finitisticFlatDimension_prod`, `PowerSeries.prodRingEquiv`: product-ring decomposition, product formulas for FPD and FFD, and the power-series product isomorphism `(R × S)⟦X⟧ ≃+* R⟦X⟧ × S⟦X⟧`.
- `Module.flatDimension_restrictScalars_localization`, `Ring.finitisticFlatDimension_eq_iSup_isMaximal`: invariance of flat dimension along restriction from a localization and the local-to-global formula for finitistic flat dimension over maximal ideals.
- `Ring.finitisticProjectiveDimension_field`, `Ring.finitisticFlatDimension_field`, `Ring.finitisticProjectiveDimension_int`, `Ring.finitisticFlatDimension_int`: non-vacuity witnesses on fields and `ℤ`.

**Literature-linked results**

- *theorem, exact match* — Proves comparison with global dimension, behavior on finite direct products, localization supremum formula at maximal ideals, and vanishing over fields. (7 declarations; Glaz 1989)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Glaz 1989](https://doi.org/10.1007/bfb0084570), *Commutative Coherent Rings*; [Bass 1960](https://doi.org/10.1090/s0002-9947-1960-0157984-8), *Finitistic Dimension and a Homological Generalization of Semi-Primary Rings*


### Bass's Projective Finitistic Dimension Lower Bound for Noetherian Rings

`PaperLib.RingTheory.FinitisticDimension.BassProjective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FinitisticDimension/BassProjective.lean) · 3 public theorems · 3 definitions · 957 lines

This module proves Bass's height realization theorem and resulting Krull-dimension lower bound for the big finitistic projective dimension of commutative Noetherian rings:

1. **Height realization (`ModuleCat.exists_projectiveDimension_eq_height`)**: over any `v`-small commutative Noetherian ring `T` and prime ideal `p` of finite height `e : ℕ`, there exists a `T`-module `M : ModuleCat.{v} T` with `projectiveDimension M = e`.
2. **Bass's lower bound (`Ring.ringKrullDim_le_finitisticProjectiveDimension`)**: for every `v`-small commutative Noetherian ring `T`, `ringKrullDim T ≤ Ring.finitisticProjectiveDimension.{v} T`.
3. **Non-vacuity witness**: `Ring.one_le_finitisticProjectiveDimension_int` certifies `1 ≤ FPD(ℤ)` directly from Bass's lower bound.

**Main declarations**

- `ModuleCat.exists_projectiveDimension_eq_height`: for every prime ideal `p` of height `e : ℕ` in a `v`-small commutative Noetherian ring `T`, constructs a `T`-module of projective dimension exactly `e`.
- `Ring.ringKrullDim_le_finitisticProjectiveDimension`: Bass's lower bound `ringKrullDim T ≤ Ring.finitisticProjectiveDimension.{v} T` for every `v`-small commutative Noetherian ring `T`.
- `Ring.one_le_finitisticProjectiveDimension_int`: non-vacuity witness `1 ≤ FPD(ℤ)`.

**Literature-linked results**

- *theorem, exact match* — Proves Bass height realization theorem (existence of a module of projective dimension equal to the height of a prime) and the lower bound ringKrullDim T &lt;= finitisticProjectiveDimension T for Noetherian rings. (3 declarations; Bass 1962)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Göbel & Trlifaj 2006](https://doi.org/10.1515/9783110199727), *Approximations and Endomorphism Algebras of Modules*; [Bass 1962](https://doi.org/10.1090/s0002-9947-1962-0138644-8), *Injective Dimension in Noetherian Rings*


### Cardinal Homological Dimension Theorems of Kuratowski and Goblot

`PaperLib.RingTheory.FinitisticDimension.CardinalDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FinitisticDimension/CardinalDimension.lean) · 11 public theorems · 12 definitions · 1,430 lines

This module establishes Kuratowski's free-set theorem and Goblot's cardinal-controlled vanishing and projective-dimension theorems for directed systems of projective modules in Lean with standard axioms, relating index-set cardinalities to `CategoryTheory.HasProjectiveDimensionLE` in `ModuleCat R`.

**Main declarations**

- `Cardinal.exists_free_finset_of_aleph_le_mk`: Kuratowski's free-set theorem for `ℵ_{n+1}`.
- `Order.BarSimplex`, `Order.barFace`, `Order.barFace_def`, `Order.barFace_apply`, `Order.BarCochain`, `Order.barCoboundary`, `Order.barCoboundary_def`, `Order.barCoboundary_barCoboundary`, `Order.goblot_bar_cohomology_vanishing`, `Order.goblot_bar_cohomology_vanishing_of_surjective`: Goblot's bar-cochain vanishing theorems (degrees `≥ m + 2`, and `≥ m + 1` under surjective transitions).
- `ModuleCat.hasProjectiveDimensionLE_succ_of_directed_projective`, `ModuleCat.hasProjectiveDimensionLE_of_directed_projective_split`: Goblot's projective-dimension bounds for directed colimits of projective modules.

**Literature-linked results**

- *theorem, exact match* — Proves Kuratowski free-set theorem, Goblot vanishing theorem for bar cohomology over aleph_n-bounded directed sets, and projective-dimension bounds for direct limits of projective modules. (5 declarations; Göbel & Trlifaj 2006)

**Sources**: [Göbel & Trlifaj 2006](https://doi.org/10.1515/9783110199727), *Approximations and Endomorphism Algebras of Modules*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Osofsky 1970](https://doi.org/10.1090/s0002-9947-1970-0265411-1), *Homological Dimension and Cardinality*


### Flat Dimension of Modules over Commutative Rings

`PaperLib.RingTheory.FinitisticDimension.FlatDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FinitisticDimension/FlatDimension.lean) · 41 public theorems · 14 definitions · 1,316 lines

Homological theory of flat dimension for modules over a commutative ring, following the `WithBot ℕ∞` conventions of `CategoryTheory.projectiveDimension` and `TauCeti.globalDimension`. The bridge to `Tor`-based `ModuleCat.flatDimension` and `Ring.weakGlobalDimension` is developed in `PaperLib.RingTheory.FinitisticDimension.WeakGlobalDimension`.

**Main declarations**

- `Module.HasFlatDimensionLE`, `Module.flatDimension`: flat dimension predicate and `WithBot ℕ∞` value, with unfolding, monotonicity, subsingleton, and equivalence invariance API.
- `Module.hasFlatDimensionLE_succ_iff_ker`: flat Schanuel / syzygy invariance.
- `Module.hasFlatDimensionLE_ulift_iff`, `Module.flatDimension_ulift`: universe invariance.
- `Module.HasFlatDimensionLE.of_hasProjectiveDimensionLE`, `Module.flatDimension_le_projectiveDimension`: comparison with projective dimension.
- `Module.HasFlatDimensionLE.of_exact_middle`, `Module.HasFlatDimensionLE.of_exact_right`, `Module.HasFlatDimensionLE.of_exact_left`, `Module.HasFlatDimensionLE.of_retract`, `Module.flatDimension_prod`: short exact sequence, retract, and product formulas.
- `Module.HasFlatDimensionLE.baseChange`, `Module.HasFlatDimensionLE.localizedModule`, `Module.HasFlatDimensionLE.restrictScalars`, `Module.hasFlatDimensionLE_iff_forall_isMaximal`, `Module.hasFlatDimensionLE_prodRing_iff`: base change, localization, restriction of scalars, local-to-global principle, and product-ring decomposition.
- `Module.flatDimension_int_zmod_two`, `Module.flatDimension_int_rat`, `Module.not_projective_int_rat`: non-vacuity and separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves comparison with projective dimension, exact-sequence and retract bounds, base change and localization stability, and local detection at maximal ideals. (10 declarations; Weibel 1994)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Rotman 2008](https://doi.org/10.1007/b98977), *An Introduction to Homological Algebra*


### Away-Localization Projective Bounds, Flat Gluing, and the Finitistic Flat Dimension Formula

`PaperLib.RingTheory.FinitisticDimension.FlatGluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FinitisticDimension/FlatGluing.lean) · 8 public theorems · 0 definitions · 674 lines

This module establishes away-localization projective dimension bounds for arbitrary elements (including zerodivisors), flat gluing between `T ⧸ Ideal.span {c}` and `Localization.Away c` for `c`-regular modules, and exact formulas for `Ring.finitisticFlatDimension` of `T` and of formal power series rings `R⟦X⟧`.

**Main declarations**

- `ModuleCat.hasProjectiveDimensionLE_localizationAway_one`: for any commutative ring `T` and any element `c : T` (possibly a zerodivisor), `Shrink.{v} (Localization.Away c)` has projective dimension at most `1` as a `T`-module.
- `ModuleCat.hasProjectiveDimensionLE_restrictScalars_localizationAway_succ`, `ModuleCat.projectiveDimension_le_projectiveDimension_restrictScalars_localization`, `ModuleCat.projectiveDimension_restrictScalars_localizationAway_le`: for any `c : T` and any `Localization.Away c`-module `M`, `pd_{T_c} M ≤ pd_T M ≤ pd_{T_c} M + 1`.
- `Module.flat_iff_flat_quotient_and_flat_localizedModule_away`: flat gluing — if `c` is regular on both `T` and `L`, then `L` is flat over `T` if and only if `L ⧸ Ideal.span {c} • ⊤` is flat over `T ⧸ Ideal.span {c}` and `LocalizedModule (Submonoid.powers c) L` is flat over `Localization.Away c`.
- `Ring.finitisticFlatDimension_eq_max_quotient_and_localizationAway`: for a regular nonunit `c` of `T`, `FFD(T) = FFD(T ⧸ Ideal.span {c}) + 1 ⊔ FFD(Localization.Away c)`.
- `Ring.finitisticFlatDimension_powerSeries`: for every commutative ring `R`, `FFD(R⟦X⟧) = FFD(R) + 1 ⊔ FFD(Localization.Away (PowerSeries.X : R⟦X⟧))`.

**Literature-linked results**

- *theorem, close match* — Proves projective-dimension bounds for away-localizations, flat gluing from quotient and away-localization for regular elements, and the finitistic flat dimension formula for R[[X]]. (6 declarations; Bazzoni & Positselski 2019)

**Sources**: [Glaz 1989](https://doi.org/10.1007/bfb0084570), *Commutative Coherent Rings*; [Bazzoni & Positselski 2019](https://doi.org/10.1016/j.jalgebra.2019.05.018), *S-almost perfect commutative rings*; [Brewer, Rutter & Watkins 1977](https://doi.org/10.1016/0021-8693(77)90405-7), *Coherence and weak global dimension of R[[X]] when R is von Neumann regular*


### Idealization Formulas and Bounds for Finitistic Dimensions

`PaperLib.RingTheory.FinitisticDimension.Idealization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FinitisticDimension/Idealization.lean) · 11 public theorems · 5 definitions · 1,172 lines

This module proves the flat and projective dimension comparison theorems, the supremum formulas over `s`-regular modules, and the localization/quotient bounds for the idealization `E = TrivSqZeroExt H (H ⧸ Ideal.span {s})` of a commutative ring `H` along a regular element `s`, together with the canonical formal power series compatibility isomorphism `PowerSeries.trivSqZeroExtQuotientSpanRingEquiv`.

**Main declarations**

- `TrivSqZeroExt.instSmallIdealization`: smallness of `TrivSqZeroExt H (H ⧸ Ideal.span {s})` inherited from `[Small.{v} H]`.
- `TrivSqZeroExt.flatDimension_eq_quotient_kerIdeal`, `TrivSqZeroExt.projectiveDimension_eq_quotient_kerIdeal`: forward comparison — for any `E`-module `M` of finite flat dimension, `N = M ⧸ J • ⊤` satisfies `fd_E M = fd_H N`, and if `pd_E M ≠ ⊤` then `pd_E M = pd_H N`.
- `TrivSqZeroExt.flatDimension_baseChange_of_isSMulRegular`, `TrivSqZeroExt.projectiveDimension_baseChange_of_isSMulRegular`: converse comparison — if `s` is regular on an `H`-module `N`, then `E ⊗[H] N` has the same flat and projective dimension over `E` as `N` over `H`.
- `TrivSqZeroExt.finitisticFlatDimension_eq_iSup_isSMulRegular`, `TrivSqZeroExt.finitisticProjectiveDimension_eq_iSup_isSMulRegular`: supremum characterizations of `FFD(E)` and `FPD(E)` over `s`-regular `H`-modules.
- `TrivSqZeroExt.finitisticFlatDimension_localizationAway_le`, `TrivSqZeroExt.finitisticFlatDimension_le_max`, `TrivSqZeroExt.finitisticProjectiveDimension_le`: localization and quotient bounds `FFD(H_s) ≤ FFD(E) ≤ FFD(H ⧸ sH) ⊔ FFD(H_s)` and `FPD(E) ≤ FPD(H)`.
- `PowerSeries.trivSqZeroExtQuotientSpanRingEquiv`: canonical ring isomorphism `(TrivSqZeroExt R (R ⧸ Ideal.span {c}))⟦X⟧ ≃+* TrivSqZeroExt R⟦X⟧ (R⟦X⟧ ⧸ Ideal.span {C c})`.

**Literature-linked results**

- *theorem, close match* — Proves flat and projective dimension comparison formulas, regular-module supremum characterizations, and finitistic dimension bounds for idealizations H (+) H/(s). (8 declarations; Fossum, Griffith & Reiten 1975)

**Sources**: [Fossum, Griffith & Reiten 1975](https://doi.org/10.1007/bfb0065404), *Trivial Extensions of Abelian Categories*; [Glaz 1989](https://doi.org/10.1007/bfb0084570), *Commutative Coherent Rings*


### Positive `Tor` Vanishing and Regularity for Idealizations `H ⋉ (H ⧸ sH)`

`PaperLib.RingTheory.FinitisticDimension.IdealizationTor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FinitisticDimension/IdealizationTor.lean) · 3 public theorems · 2 definitions · 665 lines

This module establishes the three structural short exact sequences for the idealization `E = TrivSqZeroExt H (H ⧸ Ideal.span {s})` of a commutative ring `H` along a regular element `s`, and proves the positive `Tor` vanishing and `s`-regularity assertions for modules of finite flat dimension over `E`:

1. For every `E`-module `M : ModuleCat.{u} E` of finite flat dimension, `Tor_i^E(H, M) = 0` and `Tor_i^E(J, M) = 0` for all `i ≥ 1`, where `J = TrivSqZeroExt.kerIdeal H (H ⧸ Ideal.span {s})` and `H` is inflated along `TrivSqZeroExt.fstHom`.
2. Universe-polymorphically for any `E`-module `M : Type v` (with `[Small.{v} H]`) of finite flat dimension, the multiplication map `J ⊗[E] M → E ⊗[E] M` is injective and `s` acts regularly on the quotient `M ⧸ J • ⊤` (viewed as an `H`-module via `inl : H →+* E`, equivalently via `TrivSqZeroExt.quotientKerIdealRingEquiv`).

**Main declarations**

- `TrivSqZeroExt.isZero_Tor_quotient_and_kerIdeal`: positive `Tor` vanishing `Tor_i^E(H, M) = 0` and `Tor_i^E(J, M) = 0` (`i ≥ 1`) for `M : ModuleCat.{u} E` of finite flat dimension.
- `TrivSqZeroExt.kerIdeal_rTensor_injective_and_isSMulRegular_of_flatDimension_ne_top`: universe-polymorphic injectivity of `J.subtype.rTensor M` and `s`-regularity of `M ⧸ J • ⊤`.
- `TrivSqZeroExt.isSMulRegular_quotient_kerIdeal_of_flatDimension_ne_top`: `s`-regularity of `M ⧸ J • ⊤` for any `E`-module `M : Type v` of finite flat dimension.

**Literature-linked results**

- *theorem, close match* — Proves positive Tor vanishing and parameter-regularity for modules of finite flat dimension over the idealization H (+) H/(s). (3 declarations; Fossum, Griffith & Reiten 1975)

**Sources**: [Fossum, Griffith & Reiten 1975](https://doi.org/10.1007/bfb0065404), *Trivial Extensions of Abelian Categories*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Raynaud–Gruson Mittag–Leffler Factorization and $\aleph_1$-Bound on Projective Dimension

`PaperLib.RingTheory.FinitisticDimension.MittagLeffler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FinitisticDimension/MittagLeffler.lean) · 10 public theorems · 1 definitions · 1,015 lines

This module develops the general finite-free-presentation Mittag–Leffler factorization theory of Raynaud and Gruson (`Invent. Math.` 13 (1971), Seconde partie; Stacks Project Tags `059E`, `059F`, `059K`) over arbitrary commutative rings and commutative Noetherian rings in Lean with standard axioms:

1. **Flat tensor relation lifting**: `Module.Flat.exists_finiteFreePresentation_factor_of_tensor_eq_zero` shows that whenever a finite relation $\sum_i P(e_i) \otimes q_i = 0$ holds in $M \otimes_R N$ for a flat $R$-module $M$ and finite free presentation $P$, there exists a factorization $u : P \to P_1$ in `Module.FiniteFreePresentation R M` such that $\sum_i u(e_i) \otimes q_i = 0$ already in $F_{P_1} \otimes_R N$.
2. **Presentation-category Mittag–Leffler factorization**: `Module.FiniteFreePresentation.exists_retract_of_tensorPiMap_injective` shows that if `M` is flat and `Module.tensorPiMap M Q` is injective on all families `Q` indexed by `Type (max u v)` with fibers in `Type u`, then every finite free presentation `P` admits `u₀ : P ⟶ P₁` satisfying the Raynaud–Gruson retraction property along every further morphism `w : P₁ ⟶ Q`.
3. **Countable pure projective closure**: over a commutative Noetherian ring `R`, `Module.exists_countable_pure_projective_submodule_of_flat_of_tensorPiMap_injective` embeds any countable subset `A ⊆ M` of a flat Mittag–Leffler `R`-module `M` into a countably generated projective submodule `K ≤ M` with `M ⧸ K` flat.
4. **Countable base case and $\aleph_1$-cardinality projective-dimension bound**: `Module.projective_of_countable_of_flat_of_tensorPiMap_injective` and `ModuleCat.hasProjectiveDimensionLE_zero_of_countable_of_flat_of_tensorPiMap_injective` show that every countable flat Mittag–Leffler module over a commutative Noetherian ring is projective (`pd ≤ 0`), and `ModuleCat.hasProjectiveDimensionLE_one_of_card_le_aleph_one_of_flat_of_tensorPiMap_injective` builds a continuous $\omega_1$-filtration of countable pure projective submodules to deduce `HasProjectiveDimensionLE (ModuleCat.of R M) 1` whenever `#M ≤ ℵ₁`.
5. **Sharpness and non-vacuity witnesses**: `ModuleCat.hasProjectiveDimensionLE_int_rat_one`, `ModuleCat.not_hasProjectiveDimensionLE_int_rat_zero`, and `Module.exists_not_injective_tensorPiMap_int_rat` show that `ℚ` over `ℤ` has projective dimension `1` and fails `tensorPiMap` injectivity (so the Mittag–Leffler hypothesis in the countable `pd = 0` theorem is sharp), while `ModuleCat.hasProjectiveDimensionLE_int_omega_one_finsupp_one` verifies all hypotheses on the uncountable free module `ω₁.ToType →₀ ℤ` of cardinality `ℵ₁`.

**Main declarations**

- `Module.Flat.exists_finiteFreePresentation_factor_of_tensor_eq_zero`: tensor relation lifting along a morphism in `Module.FiniteFreePresentation R M`.
- `Module.FiniteFreePresentation.exists_retract_of_tensorPiMap_injective`: universal Mittag–Leffler retraction property in `Module.FiniteFreePresentation R M`.
- `Module.exists_countable_pure_projective_submodule_of_flat_of_tensorPiMap_injective`: countable pure projective submodule enclosure over Noetherian rings.
- `Module.projective_of_countable_of_flat_of_tensorPiMap_injective`, `ModuleCat.hasProjectiveDimensionLE_zero_of_countable_of_flat_of_tensorPiMap_injective`: countable base case (`pd = 0`).
- `ModuleCat.hasProjectiveDimensionLE_one_of_card_le_aleph_one_of_flat_of_tensorPiMap_injective`: the `pd ≤ 1` bound for flat Mittag–Leffler modules of cardinality at most `ℵ₁`.
- `ModuleCat.hasProjectiveDimensionLE_int_rat_one`, `ModuleCat.not_hasProjectiveDimensionLE_int_rat_zero`, `Module.exists_not_injective_tensorPiMap_int_rat`, `ModuleCat.hasProjectiveDimensionLE_int_omega_one_finsupp_one`: sharpness and non-vacuity witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves finite-free-presentation relation lifting, Mittag–Leffler retraction under product-tensor injectivity, projectivity of countably generated flat Mittag–Leffler modules, and the aleph_1 projective-dimension bound. (7 declarations; Herbera & Trlifaj 2012)

**Sources**: [Göbel & Trlifaj 2006](https://doi.org/10.1515/9783110199727), *Approximations and Endomorphism Algebras of Modules*; [Herbera & Trlifaj 2012](https://doi.org/10.1016/j.aim.2012.02.013), *Almost free modules and Mittag-Leffler conditions*; Authors 2018, *Stacks Project*


### Nilpotent-Ideal Lifting Criteria and `Tor` Vanishing for Finite Flat Dimension

`PaperLib.RingTheory.FinitisticDimension.NilpotentLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FinitisticDimension/NilpotentLift.lean) · 8 public theorems · 1 definitions · 689 lines

This module establishes two general lifting criteria across a nilpotent ideal (Stacks Project Tag 051C and Tag 05CG) together with degreewise `Tor` vanishing and dimension-shifting helpers for modules of finite flat dimension.

**Main declarations**

- `Module.eq_bot_of_isNilpotent_smul_eq`: nilpotent Nakayama lemma — if `I : Ideal R` is nilpotent and `I • K = K` for a submodule `K`, then `K = ⊥`.
- `Module.flat_of_flat_quotient_of_isNilpotent`: Stacks Project Tag 051C — if `I : Ideal R` is nilpotent, `M ⧸ I • ⊤` is flat over `R ⧸ I`, and `I.subtype.rTensor M` is injective, then `M` is flat over `R`.
- `Module.projective_of_flat_of_projective_quotient_of_isNilpotent`: Stacks Project Tag 05CG — if `I : Ideal R` is nilpotent, `M` is flat over `R`, and `M ⧸ I • ⊤` is projective over `R ⧸ I`, then `M` is projective over `R`.
- `Ideal.mapQSMulTop_injective_of_rTensor_injective`: if `0 → K → F → M → 0` is a short exact sequence of `R`-modules and `I.subtype.rTensor M` is injective, then `I.mapQSMulTop f` is injective.
- `ModuleCat.isZero_Tor_of_hasFlatDimensionLE`, `ModuleCat.isZero_Tor_X₁_of_shortExact_of_flat_X₂`, `ModuleCat.rTensor_injective_of_shortExact_of_isZero_Tor_one`, `ModuleCat.isZero_Tor_of_isZero_Tor_prod`: `Tor` vanishing above the flat dimension and short exact sequence / product vanishing lemmas in the first variable.

**Literature-linked results**

- *theorem, exact match* — Proves nilpotent Nakayama, lifting of flatness and projectivity modulo a nilpotent ideal, and Tor vanishing criteria for bounded flat dimension. (6 declarations; Matsumura 1987)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; Authors 2018, *Stacks Project*


### Flat Finitistic Dimension and Local Depth Supremum of Commutative Noetherian Rings

`PaperLib.RingTheory.FinitisticDimension.Noetherian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FinitisticDimension/Noetherian.lean) · 8 public theorems · 0 definitions · 1,114 lines

This module develops the local depth supremum dichotomy and the Auslander–Buchsbaum / Chouinard–Foxby flat finitistic dimension theorems for commutative Noetherian rings:

1. **Local depth supremum dichotomy**: for a Noetherian local ring `T` of Krull dimension `e ≥ 1`, there exists a non-maximal prime `q < maximalIdeal T` with `depth T_q ≥ e - 1`. Consequently, `⨆ p : PrimeSpectrum T, depth T_p` equals `dim T` if `T` is Cohen–Macaulay and `dim T - 1` otherwise.
2. **Auslander–Buchsbaum / Chouinard–Foxby flat finitistic dimension theorem**: for any `M` of finite flat dimension over a Noetherian ring `T`, `flatDimension T M ≤ ⨆ p : PrimeSpectrum T, depth T_p`. Combined with localization and regular sequence quotients, this yields exact formulas for the big flat finitistic dimension of both local and general Noetherian rings.
3. **Non-vacuity witnesses**: explicit evaluations for `ℚ` and `ZMod 4`.

**Main declarations**

- `IsLocalRing.exists_prime_lt_maximalIdeal_depth_ge`: existence of a non-maximal prime with local depth at least `dim T - 1`.
- `IsLocalRing.iSup_depth_localization_eq`: exact local depth supremum dichotomy.
- `Module.flatDimension_le_iSup_depth_localization`: Auslander–Buchsbaum / Chouinard–Foxby upper bound for modules of finite flat dimension over a Noetherian ring.
- `Module.exists_flatDimension_eq_depth_localization`: realization of `depth T_p` as a finite flat dimension over a Noetherian ring.
- `Ring.finitisticFlatDimension_eq_iSup_depth`, `Ring.finitisticFlatDimension_eq_of_isLocalRing`: exact formulas for the big flat finitistic dimension of Noetherian rings (`\eqref{classical}` flat part and `\eqref{local-classical}`).

**Literature-linked results**

- *theorem, exact match* — Proves the local depth supremum dichotomy, the Chouinard–Foxby upper bound and realization of flat dimensions via local depths, and FFD(T) = sup_p depth(T_p) for Noetherian rings. (6 declarations; Chouinard 1976)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Chouinard 1976](https://doi.org/10.1090/s0002-9939-1976-0417158-7), *On Finite Weak and Injective Dimension*


### Left and Right Big Finitistic Projective Dimensions of Noncommutative Rings

`PaperLib.RingTheory.FinitisticDimension.Noncommutative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FinitisticDimension/Noncommutative.lean) · 22 public theorems · 13 definitions · 743 lines

This module defines `Ring.leftFinitisticProjectiveDimension` and `Ring.rightFinitisticProjectiveDimension` in `WithBot ℕ∞`, proving under standard Lean axioms: vanishing on local rings with nilpotent Jacobson radical, the Fossum–Griffith–Reiten bound on formal `2 × 2` upper-triangular matrix rings, and sharpness over a field.

**Main declarations**

- `Ring.leftFinitisticProjectiveDimension`, `Ring.rightFinitisticProjectiveDimension`, `RingEquiv.leftFinitisticProjectiveDimension_eq`, `RingEquiv.rightFinitisticProjectiveDimension_eq`.
- `Ring.leftFinitisticProjectiveDimension_eq_zero_of_isLocalRing`, `Ring.rightFinitisticProjectiveDimension_eq_zero_of_isLocalRing`, `Ring.leftFinitisticProjectiveDimension_formalTriangular_le`, `Ring.rightFinitisticProjectiveDimension_formalTriangular_le`, `Ring.leftFinitisticProjectiveDimension_formalTriangular_field`.

**Literature-linked results**

- *theorem, exact match* — Proves vanishing of finitistic projective dimension on local rings with nilpotent Jacobson radical and the Fossum–Griffith–Reiten upper bound on formal 2x2 upper-triangular matrix rings. (6 declarations; Fossum, Griffith & Reiten 1975)

**Sources**: [Fossum, Griffith & Reiten 1975](https://doi.org/10.1007/bfb0065404), *Trivial Extensions of Abelian Categories*; [Assem, Skowroński & Simson 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Bass 1960](https://doi.org/10.1090/s0002-9947-1960-0157984-8), *Finitistic Dimension and a Homological Generalization of Semi-Primary Rings*


### Osofsky's Theorem A on Boolean-Independent Idempotents

`PaperLib.RingTheory.FinitisticDimension.Osofsky` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FinitisticDimension/Osofsky.lean) · 18 public theorems · 17 definitions · 1,340 lines

This module establishes Osofsky's Theorem A (1970) under standard Lean axioms, determining the exact projective dimension of ideals generated by Boolean-independent commuting idempotents and their cyclic quotients:

1. **Boolean independence**: `Ring.IsBooleanIndependentIdempotents e` asserts that every `e i` is idempotent and every finite Boolean cell `(∏ i ∈ A, e i) * (∏ j ∈ B, (1 - e j))` (`Disjoint A B`) is nonzero in `R`.
2. **Upper bounds (Goblot–Osofsky)**: `Ideal.hasProjectiveDimensionLE_span_idempotents` and `Ideal.hasProjectiveDimensionLE_quotient_span_idempotents` prove `pd_R J ≤ m` and `pd_R (R ⧸ J) ≤ m + 1` for any family of idempotents `e : I → R` with `#I ≤ ℵ_m`.
3. **Lower bounds (Osofsky–Kuratowski)**: using a canonical projective Čech–Koszul resolution `⋯ → ⨁_{σ : Fin (k+1) → I} R·e_σ → ⋯ → ⨁_{i : I} R·e_i → J → 0` together with Kuratowski's free-set theorem (`Cardinal.exists_free_finset_of_aleph_le_mk`), `Ideal.not_hasProjectiveDimensionLE_span_idempotents` proves `¬ (pd_R J ≤ n)` whenever `ℵ_{n+1} ≤ #I`, and `Ideal.not_projective_quotient_span_idempotents` proves that `R ⧸ J` is not projective whenever `ℵ_0 ≤ #I`.
4. **Exact projective dimensions (Osofsky's Theorem A)**: `Ideal.projectiveDimension_span_idempotents_eq` and `Ideal.projectiveDimension_quotient_span_idempotents_eq` establish `pd_R J = m` and `pd_R (R ⧸ J) = m + 1` whenever `#I = ℵ_m`, together with the lower bound `(m : WithBot ℕ∞) ≤ pd_R J` whenever `ℵ_m ≤ #I`.
5. **Examples**: `Ring.binaryBitIdempotent` constructs a countably infinite Boolean-independent family of idempotents on the Boolean function ring `(ℕ → Bool) → ZMod 2`, realizing `pd_R J = 0` and `pd_R (R ⧸ J) = 1`, alongside the degenerate families `0` and `1`.

**Main declarations**

- `Ring.IsBooleanIndependentIdempotents`, `Ring.isBooleanIndependentIdempotents_def`, `Ring.isBooleanIndependentIdempotents_iff`: Boolean independence of families of idempotents.
- `Ideal.hasProjectiveDimensionLE_span_idempotents`, `Ideal.hasProjectiveDimensionLE_quotient_span_idempotents`: upper bounds `pd_R J ≤ m` and `pd_R (R ⧸ J) ≤ m + 1` when `#I ≤ ℵ_m`.
- `Ideal.not_projective_quotient_span_idempotents`, `Ideal.not_hasProjectiveDimensionLE_span_idempotents`, `Ideal.not_hasProjectiveDimensionLE_quotient_span_idempotents`: Osofsky's lower bounds when `ℵ_0 ≤ #I` and `ℵ_{n+1} ≤ #I`.
- `Ideal.le_projectiveDimension_span_idempotents`, `Ideal.le_projectiveDimension_quotient_span_idempotents`, `Ideal.projectiveDimension_span_idempotents_eq`, `Ideal.projectiveDimension_quotient_span_idempotents_eq`: Osofsky's Theorem A (`m ≤ pd_R J` and `m + 1 ≤ pd_R (R ⧸ J)` when `ℵ_m ≤ #I`, and `pd_R J = m`, `pd_R (R ⧸ J) = m + 1` when `#I = ℵ_m`).
- `Ring.binaryBitIdempotent`, `Ring.binaryBitIdempotent_def`, `Ring.binaryBitIdempotent_apply`, `Ring.isBooleanIndependentIdempotents_binaryBitIdempotent`, `Ring.not_isBooleanIndependentIdempotents_zero`, `Ring.not_isBooleanIndependentIdempotents_one`, `Ring.projectiveDimension_span_binaryBitIdempotent`, `Ring.projectiveDimension_quotient_span_binaryBitIdempotent`: concrete Cantor-cube examples.

**Literature-linked results**

- *theorem, exact match* — Proves Osofsky Theorem A determining the exact projective dimension k (resp. k+1) of ideals generated by aleph_k Boolean-independent idempotents (resp. their cyclic quotients). (6 declarations; Osofsky 1970)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Göbel & Trlifaj 2006](https://doi.org/10.1515/9783110199727), *Approximations and Endomorphism Algebras of Modules*; [Osofsky 1970](https://doi.org/10.1090/s0002-9947-1970-0265411-1), *Homological Dimension and Cardinality*


### T-Nilpotence, Bass's Theorem P, and Local Projective Nakayama

`PaperLib.RingTheory.FinitisticDimension.Perfect` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FinitisticDimension/Perfect.lean) · 24 public theorems · 1 definitions · 1,206 lines

This module develops the commutative theory of T-nilpotent ideals, Nakayama's lemma for arbitrary projective modules over local rings, and Bass's characterization of perfect rings:

1. **T-nilpotence (`Ideal.IsTNilpotent`)**: an ideal `I` of a commutative ring `R` is T-nilpotent when every sequence `a : ℕ → R` in `I` has a vanishing initial product. We prove that nilpotent ideals are T-nilpotent, T-nilpotent ideals are nil and contained in the Jacobson radical, T-nilpotence is closed under subideals, binary joins, and surjective ring homomorphisms, and satisfies Nakayama's lemma, superfluity of `I • ⊤`, and nonzero socle/annihilator existence for *arbitrary* modules (no finite generation needed).
2. **Projective Nakayama over local rings (Bass)**: for any projective module `P` over a commutative local ring `R`, `maximalIdeal R • ⊤ = ⊤` forces `Subsingleton P`; consequently, a nontrivial module on which an element of the maximal ideal acts surjectively is never projective.
3. **Bass's Theorem P for commutative rings**: we prove `Ring.isLeftPerfect_tfae` connecting `Ring.IsLeftPerfect R`, projectivity of all flat `R`-modules, projectivity of all modules of projective dimension `≤ 1`, DCC on principal ideals, semisimplicity of `R ⧸ Ideal.jacobson ⊥` with T-nilpotent Jacobson radical, and finite product decompositions into local rings with T-nilpotent maximal ideals. We also establish closure under local T-nilpotent rings, finite products, surjective quotients, and nilpotent-kernel extensions, together with universe-polymorphic projectivity of flat modules and modules of finite projective dimension over a commutative perfect ring.
4. **Non-vacuity witnesses**: `ZMod 4` is perfect with T-nilpotent maximal ideal, while `ℤ` is not perfect.

**Main declarations**

- `Ideal.IsTNilpotent`, `Ideal.isTNilpotent_def`, `Ideal.isTNilpotent_iff`, `Ideal.IsTNilpotent.of_isNilpotent`, `Ideal.IsTNilpotent.isNil`, `Ideal.IsTNilpotent.le_jacobson`, `Ideal.IsTNilpotent.of_le`, `Ideal.IsTNilpotent.sup`, `Ideal.IsTNilpotent.map`, `Ideal.IsTNilpotent.nakayama`, `Ideal.IsTNilpotent.isSuperfluous`, `Ideal.IsTNilpotent.exists_annihilator_ne_zero`
- `Module.Projective.subsingleton_of_maximalIdeal_smul_eq_top`, `Module.not_projective_of_surjective_smul_of_mem_maximalIdeal`
- `Ring.isLeftPerfect_tfae`, `Ring.IsLeftPerfect.of_isLocalRing_of_isTNilpotent`, `Ring.IsLeftPerfect.prod`, `Ring.IsLeftPerfect.of_surjective`, `Ring.IsLeftPerfect.of_isNilpotent_ker`, `Ring.IsLeftPerfect.projective_of_flat`, `Ring.IsLeftPerfect.projective_of_hasProjectiveDimensionLE`
- `Ideal.isTNilpotent_maximalIdeal_zmod_four`, `Ring.isLeftPerfect_zmod_four`, `Ring.not_isLeftPerfect_int_of_perfect`

**Literature-linked results**

- *theorem, exact match* — Proves Nakayama lemma for T-nilpotent ideals and arbitrary projective modules over local rings, Bass Theorem P equivalence, and that all flat modules over a perfect ring are projective. (9 declarations; Bass 1960)

**Sources**: [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Bass 1960](https://doi.org/10.1090/s0002-9947-1960-0157984-8), *Finitistic Dimension and a Homological Generalization of Semi-Primary Rings*


### Flat Finitistic Dimension Bound for Pullbacks along a Field

`PaperLib.RingTheory.FinitisticDimension.Pullback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FinitisticDimension/Pullback.lean) · 8 public theorems · 2 definitions · 748 lines

This module establishes the Wang–Kim–Xiong flat finitistic dimension descent theorem for a Milnor/Cartesian pullback square `H = T ×_{T/I} F` where `I` is a common ideal of a commutative ring `T` and a subring `H ≤ T` such that `F = H ⧸ (I ∩ H)` is a field (equivalently, `I ∩ H` is a maximal ideal of `H`). Notably, `T ⧸ I` is not assumed to be a field.

**Main declarations**

- `Module.flat_of_pullback_subring`: flat-module patching criterion for a `1`-step flat presentation `0 → K → P → A → 0` over `H` whose base change to `T` stays exact with `T ⊗[H] A` flat over `T`.
- `Module.hasFlatDimensionLE_of_pullback_subring`: Wang–Kim–Xiong pullback bound in terms of `Module.HasFlatDimensionLE`.
- `Module.flatDimension_le_of_pullback_subring`: `Module.flatDimension` formulation of the same pullback bound.
- `Module.hasFlatDimensionLE_of_pullback_field`: variant stated directly for a surjective ring homomorphism `π : H →+* F` onto a field `F` with kernel `I.comap H.subtype`.
- `Module.pullbackDiagRatSubring`, `Module.hasFlatDimensionLE_zero_pullbackDiagRatSubring`: nontrivial witness with `T = ℚ × ℚ`, `I = ⊥`, and `H = Δ(ℚ) ⊊ T` where `T ⧸ I` is not a field.

**Literature-linked results**

- *theorem, close match* — Proves flatness and flat-dimension descent across Cartesian pullback squares of commutative rings sharing an ideal that is maximal in the subring. (5 declarations; Ferrand 2003)

**Sources**: [Glaz 1989](https://doi.org/10.1007/bfb0084570), *Commutative Coherent Rings*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Ferrand 2003](https://doi.org/10.24033/bsmf.2455), *Conducteur, descente et pincement*


### The Raynaud–Gruson Big Finitistic Projective Dimension Theorem for Noetherian Rings

`PaperLib.RingTheory.FinitisticDimension.RaynaudGruson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FinitisticDimension/RaynaudGruson.lean) · 5 public theorems · 4 definitions · 970 lines

This module establishes the Raynaud–Gruson / Gruson–Raynaud upper bound `Ring.finitisticProjectiveDimension.{v} T ≤ ringKrullDim T` and, combined with Bass's lower bound from `PaperLib.RingTheory.FinitisticDimension.BassProjective`, the full equality `Ring.finitisticProjectiveDimension.{v} T = ringKrullDim T` for commutative Noetherian rings.

**Main declarations**

- `Ring.finitisticProjectiveDimension_le_ringKrullDim`: Raynaud–Gruson upper bound `Ring.finitisticProjectiveDimension.{v} T ≤ ringKrullDim T` for `v`-small commutative Noetherian rings `T`.
- `Ring.finitisticProjectiveDimension_eq_ringKrullDim`: Bass–Raynaud–Gruson equality `Ring.finitisticProjectiveDimension.{v} T = ringKrullDim T` for `v`-small commutative Noetherian rings `T`.
- `Ring.finitisticProjectiveDimension_rat_eq_zero`, `Ring.finitisticProjectiveDimension_zmod_four_eq_zero`, `Ring.finitisticProjectiveDimension_int_eq_one`: concrete non-vacuity witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves the Raynaud–Gruson upper bound FPD(T) &lt;= dim(T) and the full equality FPD(T) = dim(T) for commutative Noetherian rings, with evaluations on Q, Z/4Z, and Z. (5 declarations; Göbel & Trlifaj 2006)

**Sources**: [Göbel & Trlifaj 2006](https://doi.org/10.1515/9783110199727), *Approximations and Endomorphism Algebras of Modules*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bass 1962](https://doi.org/10.1090/s0002-9947-1962-0138644-8), *Injective Dimension in Noetherian Rings*; [Drinfeld 2006](https://doi.org/10.1007/0-8176-4467-9_7), *Infinite-Dimensional Vector Bundles in Algebraic Geometry*


### Mittag–Leffler Projectivity Criterion and Noetherian Countable Eklof Dévissage

`PaperLib.RingTheory.FinitisticDimension.RaynaudGrusonDevissage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FinitisticDimension/RaynaudGrusonDevissage.lean) · 7 public theorems · 4 definitions · 1,418 lines

This module provides the two structural dévissage engines underlying the Raynaud–Gruson bound `FPD(T) ≤ ringKrullDim T` for commutative Noetherian rings:

1. **Product-tensor map and Bass–Raynaud–Gruson projectivity criterion (Stacks Project Tags 059E and 059K)**: for a commutative Noetherian ring `T` and a countably generated flat `T`-module `K`, we realize `K` as a sequential direct limit of finitely generated free modules via the filtered presentation category `Module.FiniteFreePresentation T K`, and prove `Module.projective_of_countable_flat_of_tensorPiMap_injective`: if the canonical map `Module.tensorPiMap K Q : K ⊗[T] (∀ m : ℕ, Q m) →ₗ[T] (∀ m : ℕ, K ⊗[T] Q m)` is injective for every sequence of `T`-modules `Q`, then `K` is projective over `T`.
2. **Noetherian countable Eklof dévissage**: using free complements on a finite projective resolution of length `d + 1` and transfinite countable Noetherian back-and-forth closure on the basis sets together with Eklof's filtration lemma (`ModuleCat.hasProjectiveDimensionLE_of_smooth_filtration`), we prove `ModuleCat.hasProjectiveDimensionLE_of_countable_free_resolution`: over a commutative Noetherian ring `T`, verifying `pd_T N ≤ d` for all modules `N` admitting an exact resolution of length `d + 1` by countably generated free `T`-modules suffices to deduce `pd_T M ≤ d` for arbitrary `M` with `pd_T M ≤ d + 1`.

**Main declarations**

- `Module.tensorPiMap`, `Module.tensorPiMap_tmul`, `Module.tensorPiMap_injective_of_finsupp`, `Module.tensorPiMap_injective_of_free`: canonical map `K ⊗[R] (∀ i, Q i) → (∀ i, K ⊗[R] Q i)` and its injectivity for free modules.
- `Module.projective_of_countable_flat_of_tensorPiMap_injective`: Bass–Raynaud–Gruson / Stacks Tags 059E & 059K projectivity criterion for countably generated flat modules over a commutative Noetherian ring.
- `ModuleCat.hasProjectiveDimensionLE_of_countable_free_resolution`: Eklof reduction of the step `pd ≤ d + 1 → pd ≤ d` over a commutative Noetherian ring to modules admitting a resolution of length `d + 1` by countably generated free modules.

**Literature-linked results**

- *theorem, exact match* — Proves injectivity of the product-tensor map for free modules, projectivity of countably generated flat modules with injective product-tensor map, and the countable free-resolution dévissage bound. (4 declarations; Göbel & Trlifaj 2006)

**Sources**: [Göbel & Trlifaj 2006](https://doi.org/10.1515/9783110199727), *Approximations and Endomorphism Algebras of Modules*; [Herbera & Trlifaj 2012](https://doi.org/10.1016/j.aim.2012.02.013), *Almost free modules and Mittag-Leffler conditions*; Authors 2018, *Stacks Project*


### Regular-Element Shift for Projective and Flat Dimensions

`PaperLib.RingTheory.FinitisticDimension.RegularShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FinitisticDimension/RegularShift.lean) · 12 public theorems · 1 definitions · 1,096 lines

This module establishes the regular-element change-of-rings shift for projective and flat dimensions (`ModuleCat.projectiveDimension_of_isScalarTower_quotient` and `Module.flatDimension_of_isScalarTower_quotient`) together with the resulting lower bounds for `Ring.finitisticProjectiveDimension` and `Ring.finitisticFlatDimension` of quotients `T ⧸ (c)` and formal power series rings `R⟦X⟧`.

**Main declarations**

- `Module.not_flat_of_smul_eq_zero_of_mem_nonZeroDivisors`, `Module.hasFlatDimensionLE_one_of_flat_quotient`, `Module.hasFlatDimensionLE_of_isScalarTower_quotient`, `Module.hasFlatDimensionLE_quotient_smul_top`, `ModuleCat.hasProjectiveDimensionLE_quotient_of_succ`, `Module.hasFlatDimensionLE_quotient_of_succ`, `ModuleCat.projectiveDimension_of_isScalarTower_quotient`, `Module.flatDimension_of_isScalarTower_quotient`: regular-element shift for projective and flat dimensions.
- `Ring.finitisticProjectiveDimension_quotient_add_one_le`, `Ring.finitisticFlatDimension_quotient_add_one_le`, `Ring.finitisticProjectiveDimension_add_one_le_powerSeries`, `Ring.finitisticFlatDimension_add_one_le_powerSeries`: lower bounds `FPD(T / cT) + 1 ≤ FPD(T)`, `FFD(T / cT) + 1 ≤ FFD(T)`, and `FPD(R) + 1 ≤ FPD(R⟦X⟧)`, `FFD(R) + 1 ≤ FFD(R⟦X⟧)`.

**Literature-linked results**

- *theorem, exact match* — Proves the change-of-rings shift theorems for projective and flat dimensions modulo a nonzerodivisor and deduces lower bounds on finitistic dimensions of quotients and formal power series rings. (9 declarations; Weibel 1994)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Eklof's Filtration Lemma and Simson's Flat Projective Dimension Theorem

`PaperLib.RingTheory.FinitisticDimension.Simson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FinitisticDimension/Simson.lean) · 3 public theorems · 1 definitions · 865 lines

This module establishes Eklof's filtration lemma for `Ext^{n+1}` and projective dimension along continuous well-ordered submodule filtrations, and deduces Simson's 1974 theorem bounding the projective dimension of arbitrary flat modules over cardinal-bounded commutative rings in Lean with standard axioms:

1. **Eklof's Filtration Lemma**: for any associative unital ring `R` (`[Small.{v} R]`) and any continuous well-ordered submodule filtration `(F α)_{α ≤ κ}` of an `R`-module `M`, `ModuleCat.subsingleton_ext_succ_of_smooth_filtration` proves that `Ext^{n+1}(M, N)` vanishes whenever `Ext^{n+1}(F (α + 1) ⧸ F α, N)` vanishes for every `α < κ`, and `ModuleCat.hasProjectiveDimensionLE_of_smooth_filtration` deduces `pd_R M ≤ n` whenever every successive quotient has `pd_R (F (α + 1) ⧸ F α) ≤ n`.
2. **Simson's Theorem (1974)**: `ModuleCat.hasProjectiveDimensionLE_succ_of_flat_of_card_le_aleph` proves that over any commutative ring `R : Type u` with `#R ≤ ℵ_m` (`m : ℕ`), *every* flat `R`-module `F : Type v` (in any universe `v`, with no cardinality restriction on `F`) satisfies `pd_R F ≤ m + 1`.

**Main declarations**

- `ModuleCat.subsingleton_ext_succ_of_smooth_filtration`: Eklof's `Ext^{n+1}` vanishing theorem for continuous ordinal submodule filtrations.
- `ModuleCat.hasProjectiveDimensionLE_of_smooth_filtration`: Eklof's projective-dimension bound for continuous ordinal submodule filtrations.
- `ModuleCat.hasProjectiveDimensionLE_succ_of_flat_of_card_le_aleph`: Simson's theorem (1974) bounding the projective dimension of arbitrary flat modules over commutative rings of cardinality at most `ℵ_m`.

**Literature-linked results**

- *theorem, exact match* — Proves Eklof filtration lemma for higher Ext vanishing and bounded projective dimension along continuous well-ordered submodule filtrations. (2 declarations; Eklof 1977)
- *theorem, exact match* — Proves the cardinal bound on the projective dimension of flat modules of cardinality at most aleph_n via Eklof dévissage. (1 declaration; Göbel & Trlifaj 2006)

**Sources**: [Göbel & Trlifaj 2006](https://doi.org/10.1515/9783110199727), *Approximations and Endomorphism Algebras of Modules*; [Eklof 1977](https://doi.org/10.1090/s0002-9947-1977-0453520-x), *Homological Algebra and Set Theory*; [Drinfeld 2006](https://doi.org/10.1007/0-8176-4467-9_7), *Infinite-Dimensional Vector Bundles in Algebraic Geometry*


### Bridge Between Flat Dimension, Weak Global Dimension, and Finitistic Flat Dimension

`PaperLib.RingTheory.FinitisticDimension.WeakGlobalDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FinitisticDimension/WeakGlobalDimension.lean) · 11 public theorems · 0 definitions · 232 lines

This module connects the universe-polymorphic flat-resolution dimension `Module.flatDimension` and big finitistic flat dimension `Ring.finitisticFlatDimension` from `PaperLib.RingTheory.FinitisticDimension.{FlatDimension,Basic}` with the canonical `Tor`-based `ModuleCat.flatDimension` and `Ring.weakGlobalDimension` from `PaperLib.RingTheory.Flat.WeakGlobalDimension`.

**Main declarations**

- `ModuleCat.hasFlatDimensionLE_iff_module`, `ModuleCat.flatDimension_eq_module`: equivalence of `Tor`-based `ModuleCat.HasFlatDimensionLE` / `ModuleCat.flatDimension` with `Module.HasFlatDimensionLE` / `Module.flatDimension`.
- `Ring.weakGlobalDimension_le_natCast_iff`, `Ring.weakGlobalDimension_le_globalDimension`, `Ring.weakGlobalDimension_le_zero_iff_forall_flat`, `Ring.module_flatDimension_le_weakGlobalDimension`, `Ring.weakGlobalDimension_prod`, `RingEquiv.weakGlobalDimension_eq`: comparison with global dimension, product-ring formula, and ring-isomorphism invariance for `Ring.weakGlobalDimension`.
- `Ring.finitisticFlatDimension_le_weakGlobalDimension`, `Ring.finitisticFlatDimension_eq_weakGlobalDimension_of_ne_top`: comparison and finiteness collapse between `Ring.finitisticFlatDimension` and `Ring.weakGlobalDimension`.
- `Ring.weakGlobalDimension_field`: non-vacuity witness showing every field has weak global dimension `0`.

**Literature-linked results**

- *theorem, exact match* — Equates resolution-based and Tor-based flat dimensions and proves basic inequalities between weak global dimension, global dimension, and big finitistic flat dimension. (8 declarations; Weibel 1994)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Rotman 2008](https://doi.org/10.1007/b98977), *An Introduction to Homological Algebra*; [Glaz 1989](https://doi.org/10.1007/bfb0084570), *Commutative Coherent Rings*


