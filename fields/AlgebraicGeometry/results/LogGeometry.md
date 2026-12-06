# Log Geometry

Area `PaperLib.AlgebraicGeometry.LogGeometry` of DeepMind's PaperLib: 3 modules, 399 public theorems, 84 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `KatoFan` | 151 | Kato Monoid Spectra, Fan Characteristic Maps, and Hollow Logarithmic Structures |
| `LogBlowup` | 110 | Logarithmic Monoid Blow-Ups, Kummer Root Monoids, and Branch-Separation Ideals |
| `PointedMonoidSpectrum` | 138 | Pointed Monoid Spectra, $\mathbb{F}_1$, and Deitmar Base Change |

### Kato Monoid Spectra, Fan Characteristic Maps, and Hollow Logarithmic Structures

`PaperLib.AlgebraicGeometry.LogGeometry.KatoFan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LogGeometry/KatoFan.lean) · 151 public theorems · 29 definitions · 1,192 lines

This module develops monoid ideals and log-generated ring ideals, prime monoid ideals and Kato's affine monoid spectrum `KatoSpectrum M` with its face-localization topology and sharp characteristic stalks, hollow logarithmic monoids `HollowLogMonoid R r`, and continuous Kato fan characteristic maps `AlgebraicGeometry.Scheme.katoFanMap` on schemes with global pre-logarithmic charts, proving surjectivity on `Spec (.of (AddMonoidAlgebra R P))` over nontrivial commutative rings and constant maximal-ideal behavior for hollow logarithmic schemes.

**Main declarations**

- `RingHom.canonicalLogSubmonoid`, `RingHom.canonicalLogHom`, `RingHom.isLogStructure_canonicalLogHom`: compactifying (canonical) logarithmic structures.
- `Monoid.IsMonoidIdeal`, `Monoid.monoidIdealSpan`, `MonoidHom.IsLogGeneratedIdeal`, `MonoidHom.quotientPreLog`, `MonoidHom.logIdeal`, `MonoidHom.dyadicPreLog`: monoid ideals, spans, log-generated ring ideals, quotient pre-log structures, logarithmic ideals, and `ℤ` witnesses.
- `Monoid.IsPrimeMonoidIdeal`, `KatoSpectrum`, `KatoSpectrum.empty`, `KatoSpectrum.maximalIdeal`, `KatoSpectrum.faceSubmonoid`, `KatoSpectrum.stalk`, `KatoSpectrum.stalkMk`, `KatoSpectrum.basicOpen`, `KatoSpectrum.comap`, `KatoSpectrum.indicatorHom`: prime monoid ideals, Kato spectra, sharp stalks, face-localization topology, continuous pullbacks, and indicators.
- `HollowLogMonoid`, `HollowLogMonoid.ofUnit`, `HollowLogMonoid.stdGen`, `HollowLogMonoid.not_isUnit_stdGen`, `HollowLogMonoid.nontrivial_of_pos`, `HollowLogMonoid.hollowLogHom`, `HollowLogMonoid.map`, `HollowLogMonoid.isLogStructure_hollowLogHom`: hollow logarithmic monoids, unit criteria, nontriviality witnesses, ring-homomorphism functoriality, and Kato logarithmic structure over nontrivial semirings.
- `AlgebraicGeometry.Scheme.katoFanMap`, `AlgebraicGeometry.specPreLog`, `AlgebraicGeometry.addMonoidAlgebraChart`, `AlgebraicGeometry.addMonoidAlgebraKatoSection`, `AlgebraicGeometry.surjective_katoFanMap_addMonoidAlgebraChart`, `AlgebraicGeometry.Scheme.isLogStructure_hollowLogHom`, `AlgebraicGeometry.Scheme.katoFanMap_hollowLogHom`: continuous Kato fan maps on schemes, affine formulas, torus triviality, monoid-scheme surjectivity, and hollow scheme Kato fan maps.

**Sources**: [Ogus 2018](https://doi.org/10.1017/9781316941614), *Lectures on Logarithmic Algebraic Geometry*; [Kato 1994](https://doi.org/10.2307/2374941), *Toric Singularities*; [Nizioł 2006](https://doi.org/10.1090/s1056-3911-05-00409-1), *Toric singularities: Log-blow-ups and global resolutions*


### Logarithmic Monoid Blow-Ups, Kummer Root Monoids, and Branch-Separation Ideals

`PaperLib.AlgebraicGeometry.LogGeometry.LogBlowup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LogGeometry/LogBlowup.lean) · 110 public theorems · 29 definitions · 1,269 lines

Monoid-theoretic foundations of logarithmic blow-ups, Kummer root towers, and branch-separation ideals: additive monoid ideals (`AddMonoid`), Kummer root monoids `(1/m) P` and `S`-divisible rational log monoids `P_{S⁻¹ℕ}`, raw/saturated monoid blow-up charts with universal property and Kummer tower saturation, free blow-ups, branch-separation localizations, and `[Nontrivial]` witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`IsAddMonoidIdeal`, `isAddMonoidIdeal_def`, `isAddMonoidIdeal_iff`, `isAddMonoidIdeal_iff_isMonoidIdeal`, `IsAddMonoidIdeal.union`, `IsAddMonoidIdeal.inter`, `addMonoidIdealSpan`, `addMonoidIdealSpan_def`, `mem_addMonoidIdealSpan_iff`, `subset_addMonoidIdealSpan`, `isAddMonoidIdeal_addMonoidIdealSpan`, `addMonoidIdealSpan_mono`, `addMonoidIdealSpan_le_iff`, `addMonoidIdealSpan_addMonoidIdealSpan`, `addMonoidIdealSpan_eq_self_iff`, `addMonoidIdealSpan_singleton_zero`, `mem_addMonoidIdealSpan_singleton`, `addMonoidIdealSpan_union`, `addMonoidIdealAdd`, `addMonoidIdealAdd_def`, `mem_addMonoidIdealAdd_iff`, `IsAddMonoidIdeal.add`, `addMonoidIdealAdd_assoc`, `IsFGAddMonoidIdeal`, `isFGAddMonoidIdeal_def`, `isFGAddMonoidIdeal_iff`, `IsFGAddMonoidIdeal.isAddMonoidIdeal`, `isFGAddMonoidIdeal_univ`, `IsFGAddMonoidIdeal.union`, `IsPrincipalAddMonoidIdeal`, `isPrincipalAddMonoidIdeal_def`, `isPrincipalAddMonoidIdeal_iff`, `IsPrincipalAddMonoidIdeal.isFGAddMonoidIdeal`, `addMonoidIdealAdd_comm`, `addMonoidIdealAdd_span`, `IsFGAddMonoidIdeal.add`, `IsPrincipalAddMonoidIdeal.add`, `addMonoidIdealFinsetSum`, `addMonoidIdealFinsetSum_def`, `mem_addMonoidIdealFinsetSum_iff` …

**Sources**: [Ogus 2018](https://doi.org/10.1017/9781316941614), *Lectures on Logarithmic Algebraic Geometry*; [Nizioł 2006](https://doi.org/10.1090/s1056-3911-05-00409-1), *Toric singularities: Log-blow-ups and global resolutions*; [Kato 1994](https://doi.org/10.2307/2374941), *Toric Singularities*; [Illusie, Kato & Nakayama 2005](https://openalex.org/W2115001043), *Quasi-unipotent logarithmic Riemann-Hilbert correspondences*


### Pointed Monoid Spectra, $\mathbb{F}_1$, and Deitmar Base Change

`PaperLib.AlgebraicGeometry.LogGeometry.PointedMonoidSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LogGeometry/PointedMonoidSpectrum.lean) · 138 public theorems · 26 definitions · 1,203 lines

This module develops Deitmar's commutative geometry of pointed monoids (monoids with zero) in contrast to zero-free Kato affine monoid spectra (`KatoSpectrum`). Because every ideal of a monoid with zero contains `0`, the empty subset `∅` is never a prime ideal of `[CommMonoidWithZero M]`. Consequently, for `F1Monoid := WithZero Unit`, `AlgebraicGeometry.MonoidPrimeSpectrum F1Monoid` is a one-point space `{ {0} }`, whereas `KatoSpectrum F1Monoid` has two distinct points `∅` and `{0}`. Quotienting `MonoidAlgebra R M` by the ideal generated by `single 0 1` yields Deitmar's pointed monoid algebra `PointedMonoidAlgebra R M` together with the continuous base-change map `AlgebraicGeometry.pointedMonoidBaseChangeSpec` and the canonical surjection `AlgebraicGeometry.specZToSpecF1 : C(PrimeSpectrum ℤ, MonoidPrimeSpectrum F1Monoid)`.

**Main declarations**

- `MonoidWithZero.IsIdeal`, `MonoidWithZero.IsPrimeIdeal`, `MonoidWithZero.isPrimeIdeal_iff_zero_mem_and_isPrimeMonoidIdeal`, `MonoidWithZero.isPrimeIdeal_nonUnits`, `MonoidWithZero.isPrimeIdeal_singleton_zero`, `MonoidWithZero.not_isPrimeIdeal_singleton_zero_zmod_four`, `MonoidWithZero.not_isPrimeIdeal_ge_two_withZero_multiplicative_nat`: ideals and prime ideals of monoids with zero, bridge to `Monoid.IsPrimeMonoidIdeal`, and `[Nontrivial]` witnesses.
- `AlgebraicGeometry.MonoidPrimeSpectrum`, `AlgebraicGeometry.MonoidPrimeSpectrum.nonUnits`, `AlgebraicGeometry.MonoidPrimeSpectrum.bot`, `AlgebraicGeometry.MonoidPrimeSpectrum.indicatorHom`, `AlgebraicGeometry.MonoidPrimeSpectrum.zeroLocus`, `AlgebraicGeometry.MonoidPrimeSpectrum.basicOpen`, `AlgebraicGeometry.MonoidPrimeSpectrum.comap`, `AlgebraicGeometry.MonoidPrimeSpectrum.toKatoSpectrum`, `AlgebraicGeometry.MonoidPrimeSpectrum.ofPrimeSpectrum`: Zariski topology, functoriality, closed topological embedding into `KatoSpectrum`, and comparison with `PrimeSpectrum`.
- `F1Monoid`, `AlgebraicGeometry.MonoidPrimeSpectrum.instUniqueOfCommGroupWithZero`, `AlgebraicGeometry.MonoidPrimeSpectrum.homeomorphPUnit`, `AlgebraicGeometry.MonoidPrimeSpectrum.bot_ne_nonUnits_withZero_multiplicative_nat`, `AlgebraicGeometry.MonoidPrimeSpectrum.instNontrivialWithZeroMultiplicativeNat`, `katoSpectrum_f1Monoid_nontrivial`, `katoSpectrum_f1Monoid_eq_empty_or_maximalIdeal`: the field with one element `WithZero Unit`, one-point spectrum `MonoidPrimeSpectrum F1Monoid ≃ₜ PUnit`, nontriviality witness on `WithZero (Multiplicative ℕ)`, and two-point `KatoSpectrum F1Monoid`.
- `PointedMonoidAlgebra`, `PointedMonoidAlgebra.mk`, `PointedMonoidAlgebra.of`, `PointedMonoidAlgebra.liftHom`, `PointedMonoidAlgebra.liftHomEquiv`, `PointedMonoidAlgebra.liftAlgRingHom`, `PointedMonoidAlgebra.liftAlg`, `PointedMonoidAlgebra.lift`, `pointedMonoidAlgebraF1Equiv`, `pointedMonoidAlgebraF1Equiv_spec`, `AlgebraicGeometry.pointedMonoidBaseChangeSpec`, `AlgebraicGeometry.pointedMonoidBaseChangeSection`, `AlgebraicGeometry.surjective_pointedMonoidBaseChangeSpec`, `AlgebraicGeometry.specZToSpecF1`, `AlgebraicGeometry.surjective_specZToSpecF1`, `AlgebraicGeometry.not_injective_specZToSpecF1`: Deitmar's pointed monoid algebra, universal properties, identification `PointedMonoidAlgebra R F1Monoid ≃+* R`, and base-change maps.

**Sources**: [Ogus 2018](https://doi.org/10.1017/9781316941614), *Lectures on Logarithmic Algebraic Geometry*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Deitmar 2005](https://doi.org/10.1007/0-8176-4447-4_6), *Schemes over F1*; [Connes & Consani 2010](https://doi.org/10.1112/s0010437x09004692), *Schemes over F1 and zeta functions*; [Lorscheid 2012](https://doi.org/10.1016/j.aim.2011.12.018), *The geometry of blueprints: Part I: Algebraic background and scheme theory*


