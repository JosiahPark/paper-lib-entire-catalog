# Good Query Locally

Area `PaperLib.AlgebraicGeometry.GoodQueryLocally` of DeepMind's PaperLib: 5 modules, 216 public theorems, 32 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineCommunication` | 34 | The Affine Communication Equivalence for Scheme Object Properties |
| `CanonicalProperties` | 59 | Canonical Affine-Local Scheme Properties and Stalkwise Bridge |
| `RingLocality` | 59 | Affine-Local Properties of Commutative Rings and Principal Localization Closure |
| `Stalkwise` | 23 | Stalkwise Locality Criterion for Commutative Rings and Schemes |
| `ZariskiLocal` | 41 | Zariski-Local Object Properties of Schemes and Zariski Local Closure |

### The Affine Communication Equivalence for Scheme Object Properties

`PaperLib.AlgebraicGeometry.GoodQueryLocally.AffineCommunication` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/GoodQueryLocally/AffineCommunication.lean) · 34 public theorems · 4 definitions · 499 lines

This module establishes Grothendieck's affine communication equivalence between affine-local object properties of commutative rings (`CategoryTheory.ObjectProperty.IsAffineLocal`) and Zariski-local object properties of schemes (`AlgebraicGeometry.IsZariskiLocal`):

- **Affine-open lifting (`AlgebraicGeometry.affineOpensLocally`)**: sends a ring property `Q : ObjectProperty CommRingCat.{u}` to the scheme property asserting `Q Γ(X, U)` on every affine open subscheme `U : X.affineOpens`. When `Q` is closed under ring isomorphisms, `affineOpensLocally Q` respects open immersions and scheme isomorphisms; when `Q` is affine-local, `affineOpensLocally Q` is Zariski-local and can be checked on any family of affine opens covering `X`, on any affine open cover `𝒰`, stalk-locally via affine open neighborhoods, on global sections `Γ(X, ⊤)` when `X` is affine, or directly as `Q R` on `Spec R`.
- **Spectrum restriction (`AlgebraicGeometry.specRingProperty`)**: sends a scheme property `P : ObjectProperty Scheme.{u}` to `fun R ↦ P (Spec R)`. When `P` is Zariski-local, `specRingProperty P` is affine-local, and `affineOpensLocally` and `specRingProperty` are mutually inverse (`AlgebraicGeometry.affineOpensLocally_specRingProperty`, `AlgebraicGeometry.specRingProperty_affineOpensLocally`).
- **Order isomorphism (`AlgebraicGeometry.affineLocalOrderIsoZariskiLocal`)**: packages `affineOpensLocally` and `specRingProperty` into an explicit `OrderIso` between the poset of affine-local commutative-ring properties and the poset of Zariski-local scheme properties, both of which are `[Nontrivial]` at every universe level `u`.
- **Object-level affine property class (`AlgebraicGeometry.HasAffineObjectProperty`)**: the object-property counterpart of Mathlib's `AlgebraicGeometry.HasAffineProperty`, associating a Zariski-local scheme property `P` with its canonical `outParam` affine-local ring property `Q` and providing the full suite of `Spec`, affine-scheme, affine-open-cover, and Boolean (`⊤`, `⊓`) transfer lemmas.

**Main declarations**

- `AlgebraicGeometry.affineOpensLocally`: lifts `Q : ObjectProperty CommRingCat.{u}` to the scheme property `∀ U : X.affineOpens, Q Γ(X, U)`.
- `AlgebraicGeometry.affineOpensLocally_of_iSup_eq_top`, `AlgebraicGeometry.affineOpensLocally_iff_of_iSup_eq_top`, `AlgebraicGeometry.affineOpensLocally_iff_of_affine_openCover`, `AlgebraicGeometry.affineOpensLocally_iff_forall_exists_affineOpens`, `AlgebraicGeometry.affineOpensLocally_iff_of_isAffine`, `AlgebraicGeometry.affineOpensLocally_spec_iff`: affine communication characterizations for affine-local ring properties.
- `AlgebraicGeometry.instIsZariskiLocalAffineOpensLocally`: `affineOpensLocally Q` is Zariski-local whenever `Q` is affine-local.
- `AlgebraicGeometry.specRingProperty`: restricts `P : ObjectProperty Scheme.{u}` to `CommRingCat` via `fun R ↦ P (Spec R)`, with `AlgebraicGeometry.instIsAffineLocalSpecRingProperty`, `AlgebraicGeometry.affineOpensLocally_specRingProperty`, and `AlgebraicGeometry.specRingProperty_affineOpensLocally`.
- `AlgebraicGeometry.affineLocalOrderIsoZariskiLocal`: the order isomorphism `{Q : ObjectProperty CommRingCat.{u} // Q.IsAffineLocal} ≃o {P : ObjectProperty Scheme.{u} // IsZariskiLocal P}`.
- `AlgebraicGeometry.HasAffineObjectProperty`: typeclass recording that `Q` is affine-local and `P = affineOpensLocally Q`, together with `HasAffineObjectProperty.iff`, `HasAffineObjectProperty.iff_of_isAffineLocal`, `HasAffineObjectProperty.spec_iff`, `HasAffineObjectProperty.iff_of_isAffine`, `HasAffineObjectProperty.iff_of_iSup_eq_top`, `HasAffineObjectProperty.iff_of_affine_openCover`, and `HasAffineObjectProperty.iff_forall_exists_affineOpens`.

**Sources**: [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Grothendieck & Dieudonné 1960](https://doi.org/10.1007/bf02684778), *Éléments de géométrie algébrique : I. Le langage des schémas*


### Canonical Affine-Local Scheme Properties and Stalkwise Bridge

`PaperLib.AlgebraicGeometry.GoodQueryLocally.CanonicalProperties` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/GoodQueryLocally/CanonicalProperties.lean) · 59 public theorems · 13 definitions · 736 lines

This module completes the stalkwise locality bridge to `AlgebraicGeometry.HasAffineObjectProperty` and instantiates Grothendieck's affine communication correspondence across six foundational classes of schemes and commutative rings, together with explicit multi-point (`Nontrivial ↥X`) positive and negative scheme witnesses:

- **Stalkwise `HasAffineObjectProperty` bridge (`instHasAffineObjectPropertyStalkwise`)**: for any isomorphism-closed commutative-ring property `L : ObjectProperty CommRingCat.{u}`, the stalkwise scheme property `stalkwiseObjectProperty L` has affine object property `L.stalkwise`, so `affineOpensLocally L.stalkwise = stalkwiseObjectProperty L` and `specRingProperty (stalkwiseObjectProperty L) = L.stalkwise`.
- **(1) Reduced schemes and reduced rings (`isReducedSchemeProp`, `isReducedRingProp`)**: `isReducedRingProp` is affine-local, `isReducedSchemeProp` is Zariski-local with affine object property `isReducedRingProp` (and equals `stalkwiseObjectProperty isReducedRingProp`), witnessed positively on `Spec (.of ℤ)` and negatively on `Spec (.of (ZMod 4 × ZMod 4))`.
- **(2) Locally Noetherian schemes and Noetherian rings (`isLocallyNoetherianProp`, `isNoetherianRingProp`)**: `isNoetherianRingProp` is affine-local and corresponds to `isLocallyNoetherianProp`, witnessed positively on `Spec (.of ℤ)` and negatively on `Spec (.of (MvPolynomial ℕ ℚ))`.
- **(3) Locally Artinian schemes and Artinian rings (`isLocallyArtinianProp`, `isArtinianRingProp`)**: `isArtinianRingProp` is affine-local and corresponds to `isLocallyArtinianProp`, witnessed positively on `Spec (.of (ZMod 4 × ZMod 4))` and negatively on `Spec (.of ℤ)`.
- **(4) Normal schemes and stalkwise integrally closed domains (`isNormalSchemeProp`, `isNormalRingProp`, `isIntegrallyClosedDomainProp`)**: `isNormalSchemeProp` coincides with `stalkwiseObjectProperty isIntegrallyClosedDomainProp`, is Zariski-local, and has affine object property `isNormalRingProp = isIntegrallyClosedDomainProp.stalkwise`, witnessed positively on `Spec (.of ℤ)` and negatively on `Spec (.of (ZMod 4 × ZMod 4))`.
- **(5) Regular schemes and regular rings (`isRegularSchemeProp`, `isRegularRingProp`)**: `isRegularRingProp` is affine-local and corresponds to `isRegularSchemeProp` (which decomposes as `isLocallyNoetherianProp ⊓ stalkwiseObjectProperty (fun R ↦ IsRegularLocalRing R)`), witnessed positively on `Spec (.of ℤ)` and negatively on `Spec (.of (ZMod 4 × ZMod 4))`.
- **(6) Cohen–Macaulay schemes and Cohen–Macaulay rings (`isCohenMacaulaySchemeProp`, `isCohenMacaulayRingProp`)**: `isCohenMacaulayRingProp` is affine-local and corresponds to `isCohenMacaulaySchemeProp` (which decomposes as `isLocallyNoetherianProp` conjoined with `stalkwiseObjectProperty (fun R ↦ ∃ (hR : IsLocalRing R), Module.IsCohenMacaulay R R)`), witnessed positively on `Spec (.of ℤ)` and negatively on `Spec (.of (MvPolynomial ℕ ℚ))`.

**Main declarations**

- `AlgebraicGeometry.instHasAffineObjectPropertyStalkwise`, `AlgebraicGeometry.affineOpensLocally_stalkwise`, `AlgebraicGeometry.specRingProperty_stalkwiseObjectProperty`: bridge from `stalkwiseObjectProperty` and `CategoryTheory.ObjectProperty.stalkwise` to `HasAffineObjectProperty`.
- `AlgebraicGeometry.isReducedRingProp`, `AlgebraicGeometry.isReducedSchemeProp`, `AlgebraicGeometry.instHasAffineObjectPropertyIsReducedSchemeProp`: affine-locality and Zariski-locality for reduced rings and schemes, with `isReducedSchemeProp_spec_int` and `not_isReducedSchemeProp_spec_zmod4_prod`.
- `AlgebraicGeometry.isNoetherianRingProp`, `AlgebraicGeometry.isLocallyNoetherianProp`, `AlgebraicGeometry.instHasAffineObjectPropertyIsLocallyNoetherianProp`: affine-locality and Zariski-locality for Noetherian rings and locally Noetherian schemes, with `AlgebraicGeometry.nontrivial_spec_mvPolynomial_nat_rat`, `isLocallyNoetherianProp_spec_int`, `not_isLocallyNoetherianProp_spec_mvPolynomial_nat_rat`, and `exists_nontrivial_not_isLocallyNoetherianProp`.
- `AlgebraicGeometry.isArtinianRingProp`, `AlgebraicGeometry.isLocallyArtinianProp`, `AlgebraicGeometry.instHasAffineObjectPropertyIsLocallyArtinianProp`: affine-locality and Zariski-locality for Artinian rings and locally Artinian schemes, with `isLocallyArtinianProp_spec_zmod4_prod` and `not_isLocallyArtinianProp_spec_int`.
- `AlgebraicGeometry.isIntegrallyClosedDomainProp`, `AlgebraicGeometry.isNormalRingProp`, `AlgebraicGeometry.isNormalSchemeProp`, `AlgebraicGeometry.isNormalSchemeProp_eq_stalkwiseObjectProperty`, `AlgebraicGeometry.instHasAffineObjectPropertyIsNormalSchemeProp`: affine-locality and Zariski-locality for normal rings and schemes, with `isNormalSchemeProp_spec_int` and `not_isNormalSchemeProp_spec_zmod4_prod`.
- `AlgebraicGeometry.isRegularRingProp`, `AlgebraicGeometry.isRegularSchemeProp`, `AlgebraicGeometry.instHasAffineObjectPropertyIsRegularSchemeProp`: affine-locality and Zariski-locality for regular rings and schemes, with `isRegularSchemeProp_spec_int` and `not_isRegularSchemeProp_spec_zmod4_prod`.
- `AlgebraicGeometry.isCohenMacaulayRingProp`, `AlgebraicGeometry.isCohenMacaulaySchemeProp`, `AlgebraicGeometry.instHasAffineObjectPropertyIsCohenMacaulaySchemeProp`: affine-locality and Zariski-locality for Cohen–Macaulay rings and schemes, with `isCohenMacaulaySchemeProp_spec_int` and `not_isCohenMacaulaySchemeProp_spec_mvPolynomial_nat_rat`.

**Sources**: [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Grothendieck & Dieudonné 1960](https://doi.org/10.1007/bf02684778), *Éléments de géométrie algébrique : I. Le langage des schémas*; [Grothendieck 1965](https://doi.org/10.1007/bf02684322), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Seconde partie*


### Affine-Local Properties of Commutative Rings and Principal Localization Closure

`PaperLib.AlgebraicGeometry.GoodQueryLocally.RingLocality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/GoodQueryLocally/RingLocality.lean) · 59 public theorems · 9 definitions · 779 lines

This module develops the theory of affine-local object properties on `CommRingCat.{u}`, their maximal-ideal descent criterion, the principal localization closure operator `principalLocally`, and sharp `[Nontrivial]` counterexamples separating localization preservation from finite-span descent:

- Localization preservation (`CategoryTheory.ObjectProperty.LocalizationPreserves`, `CategoryTheory.ObjectProperty.LocalizationAwayPreserves`) and Zariski descent along finite or arbitrary unit-ideal spans and maximal ideals (`CategoryTheory.ObjectProperty.OfLocalizationFiniteSpan`, `CategoryTheory.ObjectProperty.OfLocalizationSpan`, `CategoryTheory.ObjectProperty.OfLocalizationMaximal`), together with bridges to Mathlib's unbundled `_root_.LocalizationPreserves` and `_root_.OfLocalizationMaximal`.
- The mixin class `CategoryTheory.ObjectProperty.IsAffineLocal` packaging isomorphism invariance, preservation under principal localizations, and descent along finite unit-ideal spans, its stability under `⊤` and `⊓`, vacuous satisfaction on subsingleton rings, and the maximal-ideal criterion `CategoryTheory.ObjectProperty.IsAffineLocal.of_localization_maximal`.
- The principal localization closure `CategoryTheory.ObjectProperty.principalLocally`, which forms an inflationary, monotone, idempotent closure operator on isomorphism-closed commutative-ring properties (`CategoryTheory.ObjectProperty.le_principalLocally`, `CategoryTheory.ObjectProperty.principalLocally_mono`, `CategoryTheory.ObjectProperty.principalLocally_idem`) that always satisfies unit-ideal span descent (`CategoryTheory.ObjectProperty.principalLocally_ofLocalizationSpan`) and produces the least affine-local property dominating `Q` whenever `Q` is preserved by principal localizations (`CategoryTheory.ObjectProperty.principalLocally_isAffineLocal`, `CategoryTheory.ObjectProperty.principalLocally_le_iff`).
- Concrete `[Nontrivial]` independence counterexamples in `CommRingCat.{0}`: `CategoryTheory.ObjectProperty.noZeroDivisorsProp` is isomorphism-closed and preserved by all localizations (`ℤ` satisfies it), yet fails finite-span descent on `ℚ × ℚ` so `noZeroDivisorsProp.{0} < noZeroDivisorsProp.{0}.principalLocally`; dually, `CategoryTheory.ObjectProperty.notIsFieldProp` is isomorphism-closed and satisfies unit-ideal span descent, yet fails principal-localization preservation on the discrete valuation ring `Localization.AtPrime (Ideal.span {(2 : ℤ)})` localized away from `2`.

**Main declarations**

- `CategoryTheory.ObjectProperty.LocalizationPreserves`, `CategoryTheory.ObjectProperty.LocalizationAwayPreserves`: preservation of `Q : ObjectProperty CommRingCat.{u}` under arbitrary and principal localizations.
- `CategoryTheory.ObjectProperty.OfLocalizationFiniteSpan`, `CategoryTheory.ObjectProperty.OfLocalizationSpan`, `CategoryTheory.ObjectProperty.OfLocalizationMaximal`: descent of `Q` from finite principal covers, arbitrary principal covers, and localizations at maximal ideals.
- `CategoryTheory.ObjectProperty.IsAffineLocal`: mixin class for affine-local commutative-ring properties, with `IsAffineLocal.iff_of_span_eq_top`, `IsAffineLocal.instTop`, `IsAffineLocal.instInf`, and `IsAffineLocal.of_localization_maximal`.
- `CategoryTheory.ObjectProperty.principalLocally`: principal localization closure of a ring property, with `principalLocally_ofLocalizationSpan`, `principalLocally_localizationAwayPreserves`, `principalLocally_isAffineLocal`, `principalLocally_idem`, `principalLocally_eq_self`, `principalLocally_le_iff`, `isAffineLocal_iff_principalLocally_eq_self`, and `isAffineLocal_iff_and_principalLocally_eq_self`.
- `CategoryTheory.ObjectProperty.noZeroDivisorsProp`, `CategoryTheory.ObjectProperty.notIsFieldProp`: sharp `[Nontrivial]` independence witnesses separating principal-localization preservation and finite-span descent.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Grothendieck & Dieudonné 1960](https://doi.org/10.1007/bf02684778), *Éléments de géométrie algébrique : I. Le langage des schémas*


### Stalkwise Locality Criterion for Commutative Rings and Schemes

`PaperLib.AlgebraicGeometry.GoodQueryLocally.Stalkwise` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/GoodQueryLocally/Stalkwise.lean) · 23 public theorems · 2 definitions · 377 lines

This module develops prime-localization object properties of commutative rings (`CategoryTheory.ObjectProperty.stalkwise`), stalkwise object properties of schemes (`AlgebraicGeometry.stalkwiseObjectProperty`), and the stalkwise locality criterion connecting local rings of structure sheaves to prime localizations of affine section rings:

- The prime-localization ring property `CategoryTheory.ObjectProperty.stalkwise`, assigning to a property `L : ObjectProperty CommRingCat.{u}` the property `L.stalkwise R` asserting that `L (.of (Localization.AtPrime p.asIdeal))` holds for every prime ideal `p : PrimeSpectrum R`, together with monotonicity, lattice compatibility with `⊤` and `⊓`, isomorphism invariance, preservation under arbitrary and principal localizations, maximal-ideal descent, and affine locality (`CategoryTheory.ObjectProperty.instIsAffineLocalStalkwise`).
- The stalkwise scheme property `AlgebraicGeometry.stalkwiseObjectProperty`, assigning to `L` the property `stalkwiseObjectProperty L X` asserting that `L (X.presheaf.stalk x)` holds for every point `x : X`, together with monotonicity, lattice compatibility with `⊤` and `⊓`, open-immersion descent (`AlgebraicGeometry.stalkwiseObjectProperty_respectsOpenImmersion`), isomorphism invariance, and Zariski locality (`AlgebraicGeometry.instIsZariskiLocalStalkwiseObjectProperty`).
- Agreement between `stalkwiseObjectProperty L` and `L.stalkwise` on prime spectra (`AlgebraicGeometry.stalkwiseObjectProperty_spec_iff`), on individual affine open subschemes (`AlgebraicGeometry.stalkwiseObjectProperty_iff_isAffineOpen`), and across all affine open subschemes `X.affineOpens` (`AlgebraicGeometry.stalkwiseObjectProperty_iff_forall_affineOpens`).
- Domain-authentic `[Nontrivial]` witnesses in `Scheme.{0}`: `Spec (.of (ZMod 4 × ZMod 4))` has a nontrivial underlying topological space (`AlgebraicGeometry.nontrivial_spec_zmod4_prod`), and for the stalkwise integral-domain property `stalkwiseObjectProperty (fun R ↦ IsDomain R)` (and `stalkwiseObjectProperty noZeroDivisorsProp`), the nontrivial scheme `Spec (.of ℤ)` satisfies it whereas `Spec (.of (ZMod 4 × ZMod 4))` fails it.

**Main declarations**

- `CategoryTheory.ObjectProperty.stalkwise`: the prime-localization ring property sending `L` to `fun R ↦ ∀ p : PrimeSpectrum R, L (.of (Localization.AtPrime p.asIdeal))`, with `stalkwise_iff_ideal`, `stalkwise_localizationPreserves`, `stalkwise_localizationAwayPreserves`, `stalkwise_ofLocalizationMaximal`, and `instIsAffineLocalStalkwise`.
- `AlgebraicGeometry.stalkwiseObjectProperty`: the stalkwise scheme property sending `L` to `fun X ↦ ∀ x : X, L (X.presheaf.stalk x)`, with `stalkwiseObjectProperty_respectsOpenImmersion` and `instIsZariskiLocalStalkwiseObjectProperty`.
- `AlgebraicGeometry.stalkwiseObjectProperty_spec_iff`, `AlgebraicGeometry.stalkwiseObjectProperty_iff_isAffineOpen`, `AlgebraicGeometry.stalkwiseObjectProperty_iff_forall_affineOpens`: characterizations of stalkwise scheme properties via `L.stalkwise` on `Spec R` and on affine open subschemes.
- `AlgebraicGeometry.nontrivial_spec_zmod4_prod`, `AlgebraicGeometry.stalkwiseObjectProperty_isDomain_spec_int`, `AlgebraicGeometry.not_stalkwiseObjectProperty_isDomain_spec_zmod4_prod`: positive and negative `[Nontrivial]` scheme witnesses for stalkwise properties.

**Sources**: [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Grothendieck & Dieudonné 1960](https://doi.org/10.1007/bf02684778), *Éléments de géométrie algébrique : I. Le langage des schémas*


### Zariski-Local Object Properties of Schemes and Zariski Local Closure

`PaperLib.AlgebraicGeometry.GoodQueryLocally.ZariskiLocal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/GoodQueryLocally/ZariskiLocal.lean) · 41 public theorems · 4 definitions · 449 lines

This module develops the general theory of Zariski-local object properties of schemes (`ObjectProperty Scheme.{u}`), open-immersion descent, Zariski local closure, and source Zariski-locality of geometrically-`P` morphisms:

- Open-immersion descent (`AlgebraicGeometry.RespectsOpenImmersion`), its isomorphism-invariance consequence (`AlgebraicGeometry.RespectsOpenImmersion.isClosedUnderIsomorphisms`), restriction to open subschemes and open covers, and the open-subscheme characterization under isomorphism closure (`AlgebraicGeometry.respectsOpenImmersion_iff_opens`).
- Zariski-local scheme properties (`AlgebraicGeometry.IsZariskiLocal`), defined as site locality with respect to `Scheme.zariskiPrecoverage`, together with constructors from open covers and open-subscheme suprema (`AlgebraicGeometry.IsZariskiLocal.mk'`, `AlgebraicGeometry.IsZariskiLocal.mk_of_openCover`), characterizations via arbitrary open covers, open-subscheme suprema, stalk-neighborhood opens, and affine covers, automatic satisfaction on empty schemes (`AlgebraicGeometry.IsZariskiLocal.of_isEmpty`), and source Zariski-locality of `AlgebraicGeometry.geometrically P` (`AlgebraicGeometry.geometrically_isZariskiLocalAtSource`).
- The Zariski local closure (`AlgebraicGeometry.zariskiLocalClosure`), its inflation, monotonicity, isomorphism invariance, idempotence, pointwise open-neighborhood characterization, Zariski locality under open-immersion descent (`AlgebraicGeometry.zariskiLocalClosure_isZariskiLocal`), and coreflective universal property (`AlgebraicGeometry.zariskiLocalClosure_le_iff`).
- Explicit nontrivial separation witnesses via preirreducible reduced schemes (`AlgebraicGeometry.isPreirreducibleReducedProp`), separating `isPreirreducibleReducedProp` from its Zariski local closure on the nontrivial affine schemes `Spec (.of ℤ)` and `Spec (.of (ℚ × ℚ))`.

**Main declarations**

- `AlgebraicGeometry.RespectsOpenImmersion`: stability of an object property of schemes under pullback along open immersions.
- `AlgebraicGeometry.IsZariskiLocal`: site locality of an object property of schemes with respect to `Scheme.zariskiPrecoverage`.
- `AlgebraicGeometry.geometrically_isZariskiLocalAtSource`: if `P` is Zariski-local, then `geometrically P` is Zariski-local at the source.
- `AlgebraicGeometry.zariskiLocalClosure`: the Zariski local closure of an object property of schemes, satisfied when an open cover has all pieces in `P`.
- `AlgebraicGeometry.zariskiLocalClosure_isZariskiLocal`: if `P` respects open immersions, then `zariskiLocalClosure P` is Zariski-local.
- `AlgebraicGeometry.zariskiLocalClosure_le_iff`: `zariskiLocalClosure P ≤ Q ↔ P ≤ Q` for any Zariski-local property `Q`.
- `AlgebraicGeometry.isPreirreducibleReducedProp`: the property of schemes being preirreducible and reduced (equivalently, empty or integral), which respects open immersions and holds on the nontrivial scheme `Spec (.of ℤ)` yet fails to be Zariski-local on `Spec (.of (ℚ × ℚ))`.

**Sources**: [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; [Grothendieck & Dieudonné 1960](https://doi.org/10.1007/bf02684778), *Éléments de géométrie algébrique : I. Le langage des schémas*; [Grothendieck 1965](https://doi.org/10.1007/bf02684322), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Seconde partie*


