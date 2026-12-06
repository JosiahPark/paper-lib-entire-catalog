# Gorenstein

Area `PaperLib.RingTheory.Gorenstein` of DeepMind's PaperLib: 21 modules, 718 public theorems, 143 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlmostGorenstein` | 11 | One-Dimensional Almost Gorenstein Local Rings |
| `AnticanonicalLinkage` | 27 | Anticanonical Linkage, Canonical Modules of Quotients, and Bilinkage |
| `ApproximatelyGorenstein` | 13 | Approximately Gorenstein Rings and Heinzer–Huneke's Theorem on Gaussian Polynomials |
| `CanonicalModule` | 69 | Canonical Modules and Zero-Dimensional Matlis Duality |
| `CanonicalModuleExistence` | 15 | Existence of Canonical Modules and Complete-Intersection Artinian Gorenstein Quotients |
| `ColonDuality` | 41 | Ikeda–Nakayama Colon Ideal Duality and Gorenstein Artinian Quotients |
| `DualizingBimodule` | 56 | The Dualizing Bimodule, Biduality, Base Change, and Coinduced Injective Dimension |
| `Idealization` | 27 | Self-Duality and Nagata–Reiten Idealization |
| `Ischebeck` | 11 | Bass Residue-Field Detection and Ischebeck's $\mathrm{Ext}$ Formula |
| `IwanagaGorenstein` | 34 | Iwanaga–Gorenstein Rings, Bass's Theorem, and Regular Quotient Transfer |
| `Linkage` | 50 | Peskine–Szpiro Algebraic Linkage and Golod–Schenzel Length Additivity |
| `LocalTypeLength` | 2 | Length Comparison and Type Invariance for Local Rings |
| `MCMCategory` | 35 | Syzygy Splitting, Co-embeddings, and the Exact Category of Maximal Cohen–Macaulay Modules |
| `MappingConeLinkage` | 64 | Peskine–Szpiro Mapping Cone Linkage and Linkage Equivalence Classes |
| `MaximalCohenMacaulay` | 70 | Maximal Cohen–Macaulay Modules, Minimal Free Covers, and Auslander–Bridger–Buchweitz Theory |
| `QuadricSocle` | 15 | Quadric Complete-Intersection Socle-2 Characterization and Gram Matrix Rank |
| `SingularityRegularity` | 16 | Singularity-category criteria for Iwanaga--Gorenstein and regular local rings |
| `SingularityTriangulated` | 22 | Triangulated Structure of Chen's, Buchweitz's, and Orlov's Singularity Functors |
| `SocleIdeal` | 50 | Graded Macaulay Socle Ideals and Cramer Minor Kernel Extraction |
| `TracePairing` | 73 | Gorenstein Algebras, Trace Pairings, and Gale–Coble Subspace Association |
| `WiebeMatrix` | 17 | Wiebe's Theorem on Matrix Determinants and Artinian Complete Intersections |

### One-Dimensional Almost Gorenstein Local Rings

`PaperLib.RingTheory.Gorenstein.AlmostGorenstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Gorenstein/AlmostGorenstein.lean) · 11 public theorems · 1 definitions · 848 lines

This module develops Barucci–Fröberg and Goto–Matsuoka–Phuong one-dimensional almost Gorenstein local rings (`IsLocalRing.IsAlmostGorenstein`):

1. **Definition and invariance**: a commutative local ring `(R, 𝔪)` is *almost Gorenstein* if it is Noetherian, Cohen–Macaulay, of Krull dimension `1`, and admits a canonical ideal `ω : Ideal R` with a minimal reduction `z ∈ ω` (`ω ^ (n + 1) = (z) * ω ^ n`) such that `𝔪 * ω ≤ (z)`. We prove definitional API, ring-isomorphism invariance (`isAlmostGorenstein_of_ringEquiv`, `isAlmostGorenstein_congr`), and that every 1-dimensional Noetherian Iwanaga–Gorenstein local ring is almost Gorenstein (`isAlmostGorenstein_of_isIwanagaGorenstein`).
2. **Canonical generator count and Cohen–Macaulay type**: for any 1-dimensional Noetherian Cohen–Macaulay local ring `(R, 𝔪)` and canonical ideal `ω : Ideal R`, Jäger duality identifies `ω.spanFinrank` with `IsLocalRing.moduleType (ModuleCat.of R R)` (`spanFinrank_eq_moduleType_of_isCanonical`).
3. **Analytically reduced characterizations**: over a 1-dimensional Noetherian analytically reduced local domain `(R, 𝔪)` with normalization `Rbar` and conductor `𝔠`, almost Gorenstein rings satisfy the Barucci–Fröberg type-conductor-genus identity `ℓ(R / 𝔠) + r(R) = ℓ(Rbar / R) + 1`, and are characterized by the existence of a normalized canonical fractional ideal `1 ≤ ω₀ ≤ Rbar` with `𝔪 * ω₀ ≤ 1` (`isAlmostGorenstein_iff_exists_normalized_canonical`).
4. **Concrete witnesses**: `PowerSeries ℚ` is almost Gorenstein, whereas `ℚ` is not.

**Main declarations**

- `IsLocalRing.IsAlmostGorenstein`, `IsLocalRing.isAlmostGorenstein_def`, `IsLocalRing.isAlmostGorenstein_iff`, `IsLocalRing.isAlmostGorenstein_of_ringEquiv`, `IsLocalRing.isAlmostGorenstein_congr`, `IsLocalRing.isAlmostGorenstein_of_isIwanagaGorenstein`.
- `IsLocalRing.spanFinrank_eq_moduleType_of_isCanonical`.
- `IsLocalRing.IsAlmostGorenstein.length_conductor_add_moduleType_eq`, `IsLocalRing.isAlmostGorenstein_of_normalized_canonical`, `IsLocalRing.isAlmostGorenstein_iff_exists_normalized_canonical`.
- `IsLocalRing.isAlmostGorenstein_powerSeries_rat`, `IsLocalRing.not_isAlmostGorenstein_rat`: positive and negative witnesses.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Barucci & Fröberg 1997](https://doi.org/10.1006/jabr.1996.6837), *One-Dimensional Almost Gorenstein Rings*; [Goto, Matsuoka & Phuong 2013](https://doi.org/10.1016/j.jalgebra.2013.01.025), *Almost Gorenstein rings*


### Anticanonical Linkage, Canonical Modules of Quotients, and Bilinkage

`PaperLib.RingTheory.Gorenstein.AnticanonicalLinkage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Gorenstein/AnticanonicalLinkage.lean) · 27 public theorems · 2 definitions · 510 lines

This module develops the canonical-module characterization of Artinian Gorenstein quotients (Eisenbud, *Commutative Algebra with a View Toward Algebraic Geometry*, Theorem 21.23) together with algebraic bilinkage of ideals modulo Gorenstein ideals:

1. **Colon-ideal canonical module and Gorenstein quotient theorem**:
- `Ideal.quotientHomEquivBotColon`: the canonical `A`-linear isomorphism `((A ⧸ I) →ₗ[A] A) ≃ₗ[A] (⊥ : Ideal A).colon I` sending `φ ↦ ⟨φ (Ideal.Quotient.mk I 1), ...⟩`.
- `Module.isCanonicalModule_torsionBySet_of_isGorensteinArtin` and `Module.isCanonicalModule_matlisDual_quotient_of_isGorensteinArtin`: for a local Artinian Gorenstein ring `A` and local quotient `A ⧸ I`, `Submodule.torsionBySet A A I` (which equals `(⊥ : Ideal A).colon I`) and `TauCeti.MatlisDual A A (A ⧸ I)` are canonical modules of `A ⧸ I`.
- `IsLocalRing.isGorensteinArtin_quotient_iff_nonempty_linearEquiv_torsionBySet` and `IsLocalRing.isGorensteinArtin_quotient_iff_exists_bot_colon_span_singleton`: `A ⧸ I` is Artinian Gorenstein if and only if `(A ⧸ I) ≃ₗ[A ⧸ I] Submodule.torsionBySet A A I`, if and only if `I = (⊥ : Ideal A).colon (Ideal.span {u})` for some nonzero `u : A`.
2. **Algebraic bilinkage (`Ideal.IsBilinkedMod`)**:
- `Ideal.IsBilinkedMod G₁ G₂ J₁ J₂`: two-step algebraic linkage `∃ K, G₁.IsLinkedMod J₁ K ∧ G₂.IsLinkedMod K J₂`, with `_def`, `_iff`, `.refl_of_isLinkedMod`, `.symm`, `.trans`, `.map`, `RingEquiv.isBilinkedMod_map_iff`, and quotient-length conservation `Module.length R (R ⧸ J₁) + Module.length R (R ⧸ G₂) = Module.length R (R ⧸ J₂) + Module.length R (R ⧸ G₁)` when `R ⧸ G₁` and `R ⧸ G₂` are Artinian Gorenstein local rings.
3. **Concrete 0-axiom positive and negative witnesses**:
- Positive witnesses on `ZMod 4` and `DualNumber ℚ`, and negative witnesses on `ZMod 4`, `DualNumber ℚ`, `TrivSqZeroExt ℚ (ℚ × ℚ)`, and general nontrivial rings.

**Public declarations** (extracted from source; the module docstring lists none)

`Ideal.quotientHomEquivBotColon`, `Ideal.quotientHomEquivBotColon_def`, `Ideal.quotientHomEquivBotColon_apply`, `Ideal.quotientHomEquivBotColon_symm_apply`, `Module.isCanonicalModule_torsionBySet_of_isGorensteinArtin`, `Module.isCanonicalModule_matlisDual_quotient_of_isGorensteinArtin`, `IsLocalRing.isGorensteinArtin_quotient_iff_nonempty_linearEquiv_torsionBySet`, `IsLocalRing.isGorensteinArtin_quotient_iff_exists_bot_colon_span_singleton`, `Ideal.IsBilinkedMod`, `Ideal.isBilinkedMod_def`, `Ideal.isBilinkedMod_iff`, `Ideal.IsBilinkedMod.of_isLinkedMod`, `Ideal.IsBilinkedMod.refl_of_isLinkedMod`, `Ideal.IsBilinkedMod.symm`, `Ideal.IsBilinkedMod.trans`, `Ideal.IsBilinkedMod.map`, `RingEquiv.isBilinkedMod_map_iff`, `Ideal.IsBilinkedMod.length_quotient_add_eq`, `Ideal.IsBilinkedMod.length_quotient_eq_of_eq`, `Ideal.IsBilinkedMod.toNat_length_quotient_add_eq`, `ZMod.isCanonicalModule_torsionBySet_span_two_zmod4`, `ZMod.isGorensteinArtin_quotient_span_two_zmod4`, `ZMod.isBilinkedMod_bot_span_two_zmod4`, `ZMod.not_isBilinkedMod_bot_bot_span_two_zmod4`, `DualNumber.isCanonicalModule_torsionBySet_maximalIdeal`, `DualNumber.isGorensteinArtin_quotient_maximalIdeal`, `DualNumber.isBilinkedMod_bot_maximalIdeal`, `DualNumber.not_isBilinkedMod_bot_bot_maximalIdeal`, `Ideal.not_isBilinkedMod_bot_bot_top`

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Migliore 1998](https://doi.org/10.1007/978-1-4612-1794-7), *Introduction to Liaison Theory and Deficiency Modules*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Peskine & Szpiro 1974](https://zbmath.org/?q=an%3A0298.14022), *Liaison des variétés algébriques. I*


### Approximately Gorenstein Rings and Heinzer–Huneke's Theorem on Gaussian Polynomials

`PaperLib.RingTheory.Gorenstein.ApproximatelyGorenstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Gorenstein/ApproximatelyGorenstein.lean) · 13 public theorems · 5 definitions · 1,031 lines

This module develops the theory of approximately Gorenstein local rings (Hochster, 1977) and proves Heinzer–Huneke's theorem (1997, Theorem 1.5 and Remark 1.6) characterizing when Gaussian polynomials have principal or locally principal content ideals. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.IsLocalRing.IsApproximatelyGorenstein`: a Noetherian local ring `(R, 𝔪)` admitting for every `n > 0` an ideal `I ≤ 𝔪 ^ n` such that `R ⧸ I` is Iwanaga–Gorenstein.
- `PaperLib.Ring.IsLocallyApproximatelyGorenstein`: a commutative ring `R` whose localizations at all maximal ideals are approximately Gorenstein.

**Main results**

- `PaperLib.IsLocalRing.isGorensteinArtin_iff_infIrred_bot`: over an Artinian local ring `R`, `IsLocalRing.IsGorensteinArtin R ↔ InfIrred (⊥ : Ideal R)`.
- `PaperLib.Polynomial.IsGaussian.isPrincipal_contentIdeal_of_isGorensteinArtin`, `PaperLib.Polynomial.forall_isGaussian_isPrincipal_contentIdeal_iff_isGorensteinArtin`, `PaperLib.Polynomial.forall_isGaussian_isPrincipal_contentIdeal_iff_infIrred_bot`: Heinzer–Huneke Theorem 1.5 and Remark 1.6 over Artinian local rings.
- `PaperLib.IsLocalRing.isApproximatelyGorenstein_iff`, `PaperLib.IsLocalRing.isApproximatelyGorenstein_of_isIwanagaGorenstein`, `PaperLib.IsLocalRing.isApproximatelyGorenstein_iff_exists_isGorensteinArtin`: equivalence with Artinian Gorenstein quotients modulo ideals `I ≤ maximalIdeal R ^ n`.
- `PaperLib.IsLocalRing.isPrincipal_contentIdeal_of_forall_pow_quotient`, `PaperLib.Polynomial.IsGaussian.isPrincipal_contentIdeal_of_isApproximatelyGorenstein`: Krull–Nakayama approximation criterion and local Heinzer–Huneke Theorem 1.5.
- Global Heinzer–Huneke equivalence for locally approximately Gorenstein rings (`PaperLib.Ring.isLocallyApproximatelyGorenstein_iff`, `PaperLib.Ring.isLocallyApproximatelyGorenstein_of_isIwanagaGorenstein`, `isLocallyPrincipal_contentIdeal_of_isLocallyApproximatelyGorenstein`, and `isGaussian_iff_isLocallyPrincipal_of_isLocallyApproximatelyGorenstein` in `PaperLib.Polynomial`).
- `PaperLib.ZMod.isApproximatelyGorenstein_four`, `PaperLib.TrivSqZeroExt.not_isGorensteinArtin_and_exists_isGaussian_not_isPrincipal_prod_self`: concrete approximately Gorenstein and non-Gorenstein Artinian local examples.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Hochster 1977](https://doi.org/10.1090/s0002-9947-1977-0463152-5), *Cyclic Purity Versus Purity in Excellent Noetherian Rings*; [Heinzer & Huneke 1997](https://doi.org/10.1090/s0002-9939-97-03921-x), *Gaussian polynomials and content ideals*


### Canonical Modules and Zero-Dimensional Matlis Duality

`PaperLib.RingTheory.Gorenstein.CanonicalModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Gorenstein/CanonicalModule.lean) · 69 public theorems · 17 definitions · 855 lines

Let `(R, 𝔪)` be a commutative local ring. Building on `Module.IsCanonicalModule` and `Ideal.socle` from `PaperLib.RingTheory.Artinian.GorensteinSocle`, `TauCeti.MatlisDual.ringEquivSelf` from `PaperLib.RingTheory.Gorenstein.DualizingBimodule`, `Ideal.quotientLinearMapEquivTorsionBySet`, and `TauCeti.IsEssential`, this module develops chosen simple-module local equivalences, Baer exactness and ideal-restriction duality on `TauCeti.MatlisDual`, zero-dimensional Matlis biduality (`evalEquiv`), homothety endomorphism isomorphisms (`lsmulEquiv`, `endRingEquiv`), double-annihilator identities, uniqueness of canonical modules (`Module.IsCanonicalModule.linearEquiv`), universe lowering (`SameUnivCarrier`), and surjective local change of rings (`matlisDual_of_surjective`, `torsionBySet_of_quotient`).

**Main declarations**

- `IsLocalRing.linearEquivQuotientMaximalIdealOfIsSimpleModule`, `IsLocalRing.linearEquivOfIsSimpleModule`, `Ideal.socle_eq_torsionBySet`.
- `TauCeti.MatlisDual.prodLinearEquiv`, `TauCeti.MatlisDual.map_exact_of_exact`, `TauCeti.MatlisDual.length_eq_add_of_exact`, `TauCeti.MatlisDual.quotientLinearEquivTorsionBySet`, `TauCeti.MatlisDual.quotientTorsionBySetEquivIdeal`.
- `Module.isCanonicalModule_iff_torsionBySet`, `Module.IsCanonicalModule.evalEquiv`, `Module.IsCanonicalModule.lsmulEquiv`, `Module.IsCanonicalModule.endRingEquiv`, `Module.IsCanonicalModule.annihilator_torsionBySet_eq`, `Module.IsCanonicalModule.torsionBySet_annihilator_eq`.
- `Module.IsCanonicalModule.linearEquiv`, `Module.IsCanonicalModule.SameUnivCarrier`, `Module.Baer.matlisDual`, `Module.IsCanonicalModule.matlisDual_of_surjective`, `Module.IsCanonicalModule.torsionBySet_of_quotient`.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Matlis 1958](https://doi.org/10.2140/pjm.1958.8.511), *Injective modules over Noetherian rings*; [Aoyama 1983](https://doi.org/10.1215/kjm/1250521612), *Some basic results on canonical modules*


### Existence of Canonical Modules and Complete-Intersection Artinian Gorenstein Quotients

`PaperLib.RingTheory.Gorenstein.CanonicalModuleExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Gorenstein/CanonicalModuleExistence.lean) · 15 public theorems · 0 definitions · 379 lines

Building on `TauCeti.exists_isInjectiveEnvelope`, `TauCeti.RingTheory.MatlisDuality.FiniteLength`, `TauCeti.IsRegularLocalRing.hasProjectiveDimensionLE`, `PaperLib.RingTheory.Artinian.GorensteinSocle`, `PaperLib.RingTheory.Gorenstein.Ischebeck`, `PaperLib.RingTheory.Gorenstein.IwanagaGorenstein`, and `PaperLib.RingTheory.RegularLocalRing.SmallColength`, this module establishes:

1. **Unconditional existence of canonical modules for Artinian local rings**: every injective envelope of the residue field `IsLocalRing.ResidueField R` over a commutative Artinian local ring `R` is a zero-dimensional canonical module (`TauCeti.IsInjectiveEnvelope.isCanonicalModule`), yielding `IsLocalRing.exists_isCanonicalModule` unconditionally in the universe of `R`, together with `IsLocalRing.isGorensteinArtin_iff_isIwanagaGorenstein`.
2. **Regular local rings are Iwanaga–Gorenstein and regular-sequence quotients are Gorenstein**: every regular local ring is Iwanaga–Gorenstein (`IsRegularLocalRing.isIwanagaGorenstein`), `TauCeti.IsIwanagaGorenstein` transfers bidirectionally along any regular sequence in a Noetherian local ring (`TauCeti.isIwanagaGorenstein_iff_quotient_ofList`), and Artinian complete-intersection quotients of Iwanaga–Gorenstein or regular local rings are Artinian Gorenstein local rings (`IsLocalRing.isGorensteinArtin_quotient_ofList_of_isIwanagaGorenstein`, `IsRegularLocalRing.isGorensteinArtin_quotient_of_isRegular`, `IsRegularLocalRing.isGorensteinArtin_quotient_of_isListSystemOfParameters`).
3. **Regular systems of parameters inside maximal-primary ideals**: every `maximalIdeal T`-primary ideal (equivalently, proper ideal with Artinian quotient) in a regular local ring `T` contains the ideal generated by a regular system of parameters whose quotient is an Artinian Gorenstein local ring (`IsRegularLocalRing.exists_isRegular_isListSystemOfParameters_ofList_le`, `IsRegularLocalRing.exists_isRegular_isListSystemOfParameters_ofList_le_of_isArtinianRing`).
4. **Concrete `[Nontrivial]` witnesses**: positive witnesses on `ZMod 4` and the regular-sequence quotient `PowerSeries ℚ ⧸ Ideal.ofList [(PowerSeries.X : PowerSeries ℚ) ^ 2]`, and a negative non-Gorenstein witness on `TrivSqZeroExt ℚ (ℚ × ℚ)` showing that a canonical module exists unconditionally even when the Artinian local ring is not Gorenstein.

**Main declarations**

- `TauCeti.IsInjectiveEnvelope.isCanonicalModule`, `IsLocalRing.exists_isCanonicalModule`, `IsLocalRing.isGorensteinArtin_iff_isIwanagaGorenstein`: unconditional canonical module existence and Artinian Gorenstein–Iwanaga–Gorenstein equivalence.
- `IsRegularLocalRing.isIwanagaGorenstein`, `IsLocalRing.isLocalRing_quotient_ofList`, `TauCeti.isIwanagaGorenstein_iff_quotient_ofList`: regular local rings are Iwanaga–Gorenstein, local regular quotients, and regular-sequence quotient transfer.
- `IsLocalRing.isGorensteinArtin_quotient_ofList_of_isIwanagaGorenstein`, `IsRegularLocalRing.isGorensteinArtin_quotient_of_isRegular`, `IsRegularLocalRing.isGorensteinArtin_quotient_of_isRegular_of_radical_eq`, `IsRegularLocalRing.isGorensteinArtin_quotient_of_isListSystemOfParameters`: Artinian complete-intersection Gorenstein quotients.
- `IsRegularLocalRing.exists_isRegular_isListSystemOfParameters_ofList_le`, `IsRegularLocalRing.exists_isRegular_isListSystemOfParameters_ofList_le_of_isArtinianRing`: regular systems of parameters inside arbitrary `maximalIdeal T`-primary ideals.
- `IsLocalRing.exists_isCanonicalModule_zmod_four`, `PowerSeries.isGorensteinArtin_quotient_X_sq_rat`, `TrivSqZeroExt.exists_isCanonicalModule_and_not_isGorensteinArtin_rat`: concrete witnesses.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Matlis 1958](https://doi.org/10.2140/pjm.1958.8.511), *Injective modules over Noetherian rings*; [Bass 1963](https://doi.org/10.1007/bf01112819), *On the ubiquity of Gorenstein rings*


### Ikeda–Nakayama Colon Ideal Duality and Gorenstein Artinian Quotients

`PaperLib.RingTheory.Gorenstein.ColonDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Gorenstein/ColonDuality.lean) · 41 public theorems · 3 definitions · 618 lines

Building on `PaperLib.RingTheory.Artinian.GorensteinSocle` (`IsLocalRing.IsGorensteinArtin` and `Ideal.socle`), `TauCeti.RingTheory.Length`, and `TauCeti.RingTheory.IwanagaGorenstein`, this module establishes quotient-ideal length additivity and the colon short exact sequence, bridges `Ideal.socle` to colon annihilators `(⊥ : Ideal R).colon I` and `Submodule.torsionBySet`, proves the colon-ideal form of Ikeda–Nakayama length and intersection–sum duality, links Gorenstein Artinian local rings to `TauCeti.IsIwanagaGorenstein`, and characterizes Gorenstein Artinian quotients via principal annihilator colons.

**Main declarations**

- `Ideal.length_map_mk_add_length_quotient`, `Ideal.length_quotient_eq_iff_eq`, `Ideal.one_le_length_quotient_iff_ne_top`, `Ideal.isMaximal_iff_length_quotient_eq_one`, `Ideal.isPrime_of_length_quotient_eq_one`.
- `Ideal.mulMkQ`, `Ideal.quotColonSpanSingletonEquivMap`, `Ideal.quotColonSpanSingletonLift`, `Ideal.length_quotient_colon_add_length_quotient_sup`.
- `Ideal.socle_self_eq_bot_colon`, `Ideal.bot_colon_eq_torsionBySet`, `IsLocalRing.isGorensteinArtin_iff_bot_colon`, `IsLocalRing.isGorensteinArtin_iff_torsionBySet`, `IsLocalRing.isGorensteinArtin_iff_isSimpleModule_bot_colon`.
- `Ideal.length_bot_colon_le_add_of_covBy`, `IsLocalRing.IsGorensteinArtin.length_bot_colon_add_length`, `IsLocalRing.IsGorensteinArtin.length_bot_colon_eq_length_quotient`, `IsLocalRing.IsGorensteinArtin.bot_colon_bot_colon_eq_self`, `IsLocalRing.IsGorensteinArtin.bot_colon_inf_eq_sup_bot_colon`, `Ideal.baer_of_bot_colon_bot_colon_eq`, `IsLocalRing.isGorensteinArtin_iff_injective`, `IsLocalRing.IsGorensteinArtin.isIwanagaGorenstein`, `IsLocalRing.IsGorensteinArtin.hasInjectiveDimensionLE_zero`, `IsLocalRing.IsGorensteinArtin.injectiveDimension_eq_zero`.
- `Ideal.map_mk_colon_eq_bot_colon_map`, `IsLocalRing.isGorensteinArtin_quotient_iff_covBy_colon_maximalIdeal`, `IsLocalRing.IsGorensteinArtin.covBy_bot_colon_iff`, `IsLocalRing.IsGorensteinArtin.quotient_iff_exists_bot_colon_span_singleton`, `IsLocalRing.IsGorensteinArtin.quotient_iff_exists_colon_span_singleton`.
- `IsLocalRing.instIsLocalRingZMod4`, `IsLocalRing.instIsGorensteinArtinZMod4`, `ZMod.not_isField_four`.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Ikeda & Nakayama 1954](https://doi.org/10.1090/s0002-9939-1954-0060489-9), *On Some Characteristic Properties of Quasi-Frobenius and Regular Rings*; [Bass 1963](https://doi.org/10.1007/bf01112819), *On the ubiquity of Gorenstein rings*


### The Dualizing Bimodule, Biduality, Base Change, and Coinduced Injective Dimension

`PaperLib.RingTheory.Gorenstein.DualizingBimodule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Gorenstein/DualizingBimodule.lean) · 56 public theorems · 20 definitions · 796 lines

Let `R` be a commutative ring and `A` an associative unital `R`-algebra. Building directly on the canonical carrier `TauCeti.MatlisDual R F A` (`Hom_R(A, F)` with its left `A`-action `(a • f) x = f (x * a)`, right `Aᵐᵒᵖ`-action `(op b • f) x = f (b * x)`, and compatible `R`-scalar towers), this module develops the bimodule, adjunction, biduality, endomorphism, scalar-extension, and homological theory of the relative dualizing bimodule `ω_{A/R} = Hom_R(A, R)` (`TauCeti.MatlisDual R R A`).

**Main declarations**

- `TauCeti.MatlisDual.instSMulCommClassOp`, `TauCeti.MatlisDual.ringEquivSelf`, `TauCeti.MatlisDual.exists_smul_ne_op_smul_matrix`: `(A, A)`-bimodule compatibility, evaluation at `1` on `MatlisDual R ω R`, and `2 × 2` matrix noncommutativity witness.
- `TauCeti.MatlisDual.homAdjEquiv`, `TauCeti.MatlisDual.piEquiv`, `TauCeti.MatlisDual.endLeftEquivDoubleDual`, `TauCeti.MatlisDual.endRightEquivDoubleDual`, `TauCeti.MatlisDual.endLeftEquiv`, `TauCeti.MatlisDual.endRightEquiv`: tensor–Hom adjunction, product compatibility, and biduality endomorphism identifications via `Module.evalEquiv`.
- `Algebra.dualizingBaseChangeHom`, `Algebra.dualizingBaseChangeEquiv`, `Algebra.dualizingBaseChangeLeftEquiv`, `Algebra.dualizingBaseChangeRightEquiv`, `Algebra.dualizingFibreBaseChangeEquiv`, `Algebra.dualizingFibreBaseChangeLeftEquiv`, `Algebra.dualizingFibreBaseChangeRightEquiv`: scalar-extension and fibrewise bimodule base change of `ω_{A/R}` via `TauCeti.Module.Dual.baseChangeEvaluationEquiv`.
- `TauCeti.MatlisDual.postcomp`, `TauCeti.MatlisDual.postcompOp`, `TauCeti.MatlisDual.hasInjectiveDimensionLE`, `TauCeti.MatlisDual.hasInjectiveDimensionLE_op`: covariant postcomposition and left/right coinduced injective dimension bounds.

**Sources**: [Conrad 2000](https://doi.org/10.1007/b75857), *Grothendieck Duality and Base Change*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Self-Duality and Nagata–Reiten Idealization

`PaperLib.RingTheory.Gorenstein.Idealization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Gorenstein/Idealization.lean) · 27 public theorems · 1 definitions · 438 lines

Let `(R, 𝔪)` be a commutative local ring and `ω` a symmetric `R`-bimodule (`TrivSqZeroExt R ω` denotes the Nagata idealization `R ⋉ ω` on `R ⊕ ω` with multiplication `(r, u) * (r', u') = (r * r', r • u' + r' • u)` and projection `TrivSqZeroExt.fstHom R R ω : R ⋉ ω →ₐ[R] R`).

**Main declarations**

- `Module.IsCanonicalModule.isGorensteinArtin_iff_nonempty_linearEquiv_self`, `Module.IsCanonicalModule.nonempty_linearEquiv_self_iff_length_socle_eq_one`, `Module.IsCanonicalModule.nonempty_linearEquiv_self_iff_length_socle_le_one`, `Module.IsCanonicalModule.nonempty_linearEquiv_self_iff_baer_self`, `Module.IsCanonicalModule.isGorensteinArtin_self_duality_tfae`: self-duality characterizations and five-way `List.TFAE` for Artinian Gorenstein local rings with canonical module `ω`.
- `TrivSqZeroExt.length_ker_fstHom`, `TrivSqZeroExt.length_quotient_ker_fstHom`, `TrivSqZeroExt.length_self_eq_add`, `TrivSqZeroExt.baer_of_baer_self`: length additivity and Baer descent on `TrivSqZeroExt R ω`.
- `TrivSqZeroExt.mem_socle_maximalIdeal_iff_of_faithfulSMul`, `TrivSqZeroExt.inrSocleLinearEquiv`, `TrivSqZeroExt.length_socle_maximalIdeal_eq_of_faithfulSMul`: maximal-ideal socle identification and socle length preservation on `TrivSqZeroExt R ω` for faithful `ω`.
- `TrivSqZeroExt.isCanonicalModule_of_isCanonicalModule_self`, `TrivSqZeroExt.baer_self`, `TrivSqZeroExt.isGorensteinArtin`, `TrivSqZeroExt.isCanonicalModule_self`, `TrivSqZeroExt.isCanonicalModule_self_iff`, `TrivSqZeroExt.isGorensteinArtin_iff_isCanonicalModule`, `TrivSqZeroExt.length_self_eq_two_mul`: Nagata's principle of idealization, Reiten's converse, and length doubling.
- `DualNumber.isCanonicalModule_self`, `TrivSqZeroExt.not_isCanonicalModule_self_prod_self`, `DualNumber.isCanonicalModule_self_rat`, `TrivSqZeroExt.not_isCanonicalModule_self_prod_self_rat`: positive and negative `[Nontrivial]` self-canonicality witnesses.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Reiten 1972](https://doi.org/10.1090/s0002-9939-1972-0296067-7), *The Converse to a Theorem of Sharp on Gorenstein Modules*; [Anderson & Winders 2008](https://doi.org/10.1216/jca-2009-1-1-3), *Idealization of a Module*


### Bass Residue-Field Detection and Ischebeck's $\mathrm{Ext}$ Formula

`PaperLib.RingTheory.Gorenstein.Ischebeck` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Gorenstein/Ischebeck.lean) · 11 public theorems · 0 definitions · 197 lines

For finitely generated modules `M` and `E` over a commutative Noetherian local ring `(R, 𝔪)`, this module establishes contravariant `Ext` congruence and dimension-shifting helpers, regular-element Nakayama `Ext` descent, Bass's residue-field criterion for bounded injective dimension, and Ischebeck's $\mathrm{Ext}$ vanishing and nonvanishing formula.

**Main declarations**

- `ModuleCat.ext_subsingleton_congr`, `ModuleCat.ext_succ_subsingleton_iff_of_projective`: isomorphism invariance and projective dimension shifting for `Ext` vanishing in `ModuleCat`.
- `ModuleCat.subsingleton_ext_of_isSMulRegular_of_subsingleton_quot`, `ModuleCat.subsingleton_ext_quotient_prime_of_ne_maximalIdeal`: Nakayama `Ext` descent along `M`-regular elements and prime-quotient `Ext` vanishing away from the maximal ideal.
- `ModuleCat.hasInjectiveDimensionLT_of_subsingleton_ext_residue`, `ModuleCat.nontrivial_ext_residue_of_injectiveDimension_eq`, `ModuleCat.hasInjectiveDimensionLE_iff_forall_gt_subsingleton_ext_quotient_maximalIdeal`: Bass's residue-field detection of injective dimension.
- `ModuleCat.le_of_depth_eq_of_injectiveDimension_eq`, `ModuleCat.subsingleton_ext_of_depth_eq`, `ModuleCat.nontrivial_ext_of_depth_eq`, `ModuleCat.ischebeck_ext_formula`: Ischebeck's depth bound and sharp $\mathrm{Ext}$ vanishing/nonvanishing threshold `n - t`.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bass 1963](https://doi.org/10.1007/bf01112819), *On the ubiquity of Gorenstein rings*; [Ischebeck 1969](https://doi.org/10.1016/0021-8693(69)90090-8), *Eine Dualität zwischen den Funktoren Ext und Tor*


### Iwanaga–Gorenstein Rings, Bass's Theorem, and Regular Quotient Transfer

`PaperLib.RingTheory.Gorenstein.IwanagaGorenstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Gorenstein/IwanagaGorenstein.lean) · 34 public theorems · 3 definitions · 589 lines

Building on `TauCeti.IsIwanagaGorenstein` and `PaperLib.RingTheory.Gorenstein.Ischebeck`, this module establishes permanence properties (ring isomorphism, localization, principal ideal domains), Bass's Cohen–Macaulay theorem (`injdim R = depth R = dim R`), Rees $\mathrm{Ext}$ shift, local regular-element quotient transfer, and concrete witnesses over `ZMod 4` and `ℤ_{(2)}`.

**Main declarations**

- `RingEquiv.isIwanagaGorenstein`, `RingEquiv.isIwanagaGorenstein_iff`, `TauCeti.isIwanagaGorenstein_commRing_iff`, `TauCeti.IsIwanagaGorenstein.localization`, `TauCeti.IsIwanagaGorenstein.of_isLocalization`, `TauCeti.IsIwanagaGorenstein.of_isPrincipalIdealRing`: invariance, localization, and PIDs.
- `TauCeti.IsIwanagaGorenstein.injectiveDimension_eq_depth`, `TauCeti.IsIwanagaGorenstein.isCohenMacaulayModule_self`, `TauCeti.IsIwanagaGorenstein.isCohenMacaulay`, `TauCeti.IsIwanagaGorenstein.injectiveDimension_eq_ringKrullDim`, `TauCeti.isIwanagaGorenstein_iff_injective_self`: Bass's theorem and Artinian local criterion.
- `ModuleCat.subsingleton_ext_quotient_span_singleton_iff`, `ModuleCat.hasInjectiveDimensionLE_quotient_span_singleton_iff`, `TauCeti.isIwanagaGorenstein_iff_quotient_span_singleton`: Rees shift and regular quotients.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bass 1963](https://doi.org/10.1007/bf01112819), *On the ubiquity of Gorenstein rings*; [Iwanaga 1979](https://doi.org/10.1080/00927877908822356), *On rings with finite self-injective dimension*


### Peskine–Szpiro Algebraic Linkage and Golod–Schenzel Length Additivity

`PaperLib.RingTheory.Gorenstein.Linkage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Gorenstein/Linkage.lean) · 50 public theorems · 1 definitions · 582 lines

Building on `PaperLib.RingTheory.Gorenstein.ColonDuality` (`IsLocalRing.IsGorensteinArtin`, `Ideal.length_map_mk_add_length_quotient`, `Ideal.map_mk_colon_eq_bot_colon_map`, `Module.length_eq_of_surjective`, `IsLocalRing.IsGorensteinArtin.length_bot_colon_add_length`, and `IsLocalRing.IsGorensteinArtin.bot_colon_bot_colon_eq_self`), this module develops Peskine–Szpiro algebraic linkage of ideals modulo a base ideal `G` (`Ideal.IsLinkedMod`), unmixed colon invariance under quotient-regular elements and quotient-annihilator correspondence, the Peskine–Szpiro double-colon theorem and Golod–Schenzel quotient length additivity across linkage over Artinian Gorenstein quotients `R ⧸ G`, and Schenzel's criterion for linkage to a principal extension `G ⊔ Ideal.span {F}` together with nontrivial positive and negative linkage witnesses.

**Main declarations**

- `Ideal.IsLinkedMod`, `Ideal.isLinkedMod_iff`, `RingEquiv.isLinkedMod_map_iff`: Peskine–Szpiro linkage modulo `G`, projections, symmetry, uniqueness, and ring-equivalence invariance.
- `Ideal.colon_inf_eq_colon_of_regular`, `Ideal.colon_inf_eq_colon_of_isSMulRegular`, `Ideal.comap_mk_bot_colon_map_eq_colon`, `Ideal.isLinkedMod_iff_isLinkedMod_bot_map`: unmixed colon invariance and quotient-annihilator correspondence.
- `Ideal.colon_colon_eq_self_of_isGorensteinArtin`, `Ideal.isLinkedMod_colon_of_isGorensteinArtin`, `Ideal.isLinkedMod_inf_colon_of_isGorensteinArtin`, `Ideal.IsLinkedMod.length_quotient_add_length_quotient`, `Ideal.IsLinkedMod.toNat_length_quotient_add_eq`: Peskine–Szpiro double-colon theorem and Golod–Schenzel quotient length additivity.
- `Ideal.isLinkedMod_sup_span_tfae`, `IsLocalRing.IsGorensteinArtin.quotient_iff_exists_isLinkedMod_sup_span`, `DualNumber.isLinkedMod_bot_maximalIdeal`, `Ideal.isLinkedMod_bot_top`, `Ideal.not_isLinkedMod_bot_bot`: Schenzel's principal-extension linkage criterion, Gorenstein quotient characterization, and nontrivial witnesses.

**Sources**: [Migliore 1998](https://doi.org/10.1007/978-1-4612-1794-7), *Introduction to Liaison Theory and Deficiency Modules*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Peskine & Szpiro 1974](https://zbmath.org/?q=an%3A0298.14022), *Liaison des variétés algébriques. I*; [Schenzel 1982](https://doi.org/10.1215/kjm/1250521732), *Notes on liaison and duality*


### Length Comparison and Type Invariance for Local Rings

`PaperLib.RingTheory.Gorenstein.LocalTypeLength` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Gorenstein/LocalTypeLength.lean) · 2 public theorems · 0 definitions · 258 lines

This module records two general utilities for local rings:

1. `IsLocalRing.length_eq_finrank_of_residue_surjective`: if `(R, 𝔪)` is a local `k`-algebra over a field `k` such that `k → R / 𝔪` is surjective, then any finite-dimensional `k`-vector space carrying a compatible `R`-module structure has `R`-module length equal to its `k`-dimension.
2. `IsLocalRing.moduleType_eq_of_ringEquiv_of_ringKrullDim_eq_one`: ring isomorphisms between `1`-dimensional Cohen–Macaulay local rings preserve Cohen–Macaulay type.

**Public declarations** (extracted from source; the module docstring lists none)

`length_eq_finrank_of_residue_surjective`, `moduleType_eq_of_ringEquiv_of_ringKrullDim_eq_one`

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Syzygy Splitting, Co-embeddings, and the Exact Category of Maximal Cohen–Macaulay Modules

`PaperLib.RingTheory.Gorenstein.MCMCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Gorenstein/MCMCategory.lean) · 35 public theorems · 9 definitions · 643 lines

Over a commutative local ring `(R, 𝔪)` (`[Small.{v} R]`), this module develops:

1. **Minimal free cover Schanuel splitting**: `IsLocalRing.minimalFirstSyzygyIncl` and `IsLocalRing.exists_ker_linearEquiv_minimalFirstSyzygy_prod_free` decomposing the kernel of any surjection `f : F →ₗ[R] M` from a projective (resp. finite projective) module as `MinimalFirstSyzygy R M × G` with `G` projective (resp. `Fin k → R`).
2. **Gorenstein co-embedding**: over `TauCeti.IsIwanagaGorenstein R`, every maximal Cohen–Macaulay module `M` admits `0 → M → (Fin n → R) → N → 0` with `N` maximal Cohen–Macaulay (`Module.IsMaximalCohenMacaulay.exists_injective_into_fin_fun`, `Module.IsMaximalCohenMacaulay.exists_shortExact_into_fin_fun`).
3. **Exact category `CM(R)`**: the full subcategory `FGModuleCat.maximalCohenMacaulaySubcategory` of `FGModuleCat.{v} R` is closed under retracts (hence isomorphisms), zero objects, binary products/biproducts, and extensions, yielding `FGModuleCat.maximalCohenMacaulayExactStructure` (`TauCeti.ExactStructure`), free objects `FGModuleCat.freeRankOneObj` and `FGModuleCat.freeFinObj`, and conflations into finite free objects.
4. **Associated primes**: `associatedPrimes R M ⊆ minimalPrimes R` for maximal Cohen–Macaulay `M`, and `⋃_{M ∈ CM(R)} Ass M = Min R` when `Module.IsCohenMacaulay R R`.
5. **Concrete witnesses** over `ZMod 4` and `ℤ_{(2)}`.

**Main declarations**

- `IsLocalRing.minimalFirstSyzygyIncl`, `IsLocalRing.injective_minimalFirstSyzygyIncl`, `IsLocalRing.exact_minimalFirstSyzygyIncl_minimalFreeCoverProj`, `IsLocalRing.IsMinimalFreeCover.exists_ker_linearEquiv_prod_projective`, `IsLocalRing.IsMinimalFreeCover.exists_ker_linearEquiv_prod_fin`, `IsLocalRing.exists_ker_linearEquiv_minimalFirstSyzygy_prod_free`.
- `Module.IsMaximalCohenMacaulay.exists_injective_into_fin_fun`, `Module.IsMaximalCohenMacaulay.exists_shortExact_into_fin_fun`.
- `FGModuleCat.maximalCohenMacaulaySubcategory`, `FGModuleCat.isExtensionClosed_maximalCohenMacaulaySubcategory`, `FGModuleCat.maximalCohenMacaulayExactStructure`, `FGModuleCat.maximalCohenMacaulayExactStructure_conflation_iff`, `FGModuleCat.freeRankOneObj`, `FGModuleCat.freeFinObj`, `FGModuleCat.exists_conflation_into_freeFinObj`.
- `Module.IsMaximalCohenMacaulay.associatedPrimes_subset_minimalPrimes`, `Module.associatedPrimes_self_eq_minimalPrimes`, `Module.associatedPrimes_maximalCohenMacaulay`.

**Sources**: [Yoshino 1990](https://doi.org/10.1017/cbo9780511600685), *Cohen-Macaulay Modules over Cohen-Macaulay Rings*; [Leuschke & Wiegand 2012](https://doi.org/10.1090/surv/181), *Cohen-Macaulay Representations*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Buchweitz 1986](https://openalex.org/W2609033310), *Maximal Cohen-Macaulay Modules and Tate-Cohomology Over Gorenstein Rings*


### Peskine–Szpiro Mapping Cone Linkage and Linkage Equivalence Classes

`PaperLib.RingTheory.Gorenstein.MappingConeLinkage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Gorenstein/MappingConeLinkage.lean) · 64 public theorems · 18 definitions · 1,476 lines

Over any commutative ring `R`, this module develops:

- the explicit length-3 Koszul complex (`koszulD1`, `koszulD2Matrix`, `koszulD2`, `koszulD3`) and its exactness under weak regularity of `[f₁, f₂, f₃]`;
- the chain-homotopy colon formula (`mul_le_of_chainMap`, `colon_le_of_chainMap`, `colon_eq_of_chainMap`);
- the Peskine–Szpiro mapping cone linkage theorem (`exact_dualCone_of_chainMap`, `isLinkedMod_of_chainMap`) via an elementary three-step Rees cocycle vanishing argument;
- the basis-injection trimming theorem (`exact_trimmedDualCone`) and matrix-differential wrappers (`isLinkedMod_of_matrixChainMap`, `exact_trimmedDualCone_of_matrixChainMap`);
- linkage equivalence classes and licci ideals (`DirectlyLinked`, `InLinkageClass`, `IsCompleteIntersectionIdeal`, `InCompleteIntersectionLinkageClass`) with `RingEquiv` invariance and nontrivial polynomial witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`koszulD1`, `koszulD1_apply`, `koszulD2Matrix`, `koszulD2Matrix_def`, `koszulD2`, `koszulD2_def`, `koszulD2_apply_zero`, `koszulD2_apply_one`, `koszulD2_apply_two`, `koszulD3`, `koszulD3_apply_zero`, `koszulD3_apply_one`, `koszulD3_apply_two`, `koszulD1_comp_koszulD2`, `koszulD2_comp_koszulD3`, `range_koszulD1`, `ker_koszulD3_of_isWeaklyRegular`, `ker_koszulD2_of_isWeaklyRegular`, `ker_koszulD1_of_isWeaklyRegular`, `mul_le_of_chainMap`, `colon_le_of_chainMap`, `colon_eq_of_chainMap`, `dualPi`, `dualPi_apply`, `dualConeD1`, `dualConeD1_apply`, `dualConeD2`, `dualConeD2_apply_inl`, `dualConeD2_apply_inr`, `dualConeD3`, `dualConeD3_apply_inl`, `dualConeD3_apply_inr`, `range_dualConeD1`, `exact_dualCone_of_chainMap`, `isLinkedMod_of_chainMap`, `trimmedDualConeD1`, `trimmedDualConeD1_apply`, `trimmedDualConeD2`, `trimmedDualConeD2_apply_inl`, `trimmedDualConeD2_apply_inr` …

**Sources**: [Migliore 1998](https://doi.org/10.1007/978-1-4612-1794-7), *Introduction to Liaison Theory and Deficiency Modules*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Schenzel 1982](https://doi.org/10.1215/kjm/1250521732), *Notes on liaison and duality*


### Maximal Cohen–Macaulay Modules, Minimal Free Covers, and Auslander–Bridger–Buchweitz Theory

`PaperLib.RingTheory.Gorenstein.MaximalCohenMacaulay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Gorenstein/MaximalCohenMacaulay.lean) · 70 public theorems · 8 definitions · 934 lines

For a commutative local ring `(R, 𝔪)` (`[Small.{v} R]`) and `M : Type v`, this module defines *maximal Cohen–Macaulay* modules (`Module.IsMaximalCohenMacaulay R M`) by finite generation and `ringKrullDim R ≤ (IsLocalRing.depth (ModuleCat.of R M) : WithBot ℕ∞)`, establishes closure rules, minimal free covers (`IsLocalRing.IsMinimalFreeCover` bridged to `TauCeti.IsProjectiveCover` and `TauCeti.IsSuperfluous`), canonical minimal first syzygies (`IsLocalRing.MinimalFirstSyzygy`), and the **Auslander–Bridger–Buchweitz theorem** over commutative Iwanaga–Gorenstein local rings connecting `Module.IsMaximalCohenMacaulay`, `Ext^{>0}(-, R)` vanishing, `TauCeti.IsTotallyReflexive`, `TauCeti.IsGorensteinProjective`, `Module.IsReflexive`, and `Module.Dual R M`, with `[Nontrivial]` witnesses over `ZMod 4` and `ℤ_{(2)}`.

**Main declarations**

- `Module.IsMaximalCohenMacaulay`, `Module.isMaximalCohenMacaulay_iff`, `Module.isMaximalCohenMacaulay_iff_depth_eq_ringKrullDim`, `Module.IsMaximalCohenMacaulay.isCohenMacaulay`, `Module.isMaximalCohenMacaulay_self_iff`, `Module.isMaximalCohenMacaulay_iff_finite_of_isArtinianRing`.
- `LinearEquiv.isMaximalCohenMacaulay_iff`, `Module.isMaximalCohenMacaulay_prod_iff`, `Module.IsMaximalCohenMacaulay.of_leftInverse`, `Module.IsMaximalCohenMacaulay.of_shortExact_mid`, `Module.IsMaximalCohenMacaulay.of_shortExact_left_of_le_depth_add_one`, `IsLocalRing.IsMinimalFreeCover`, `IsLocalRing.MinimalFirstSyzygy`, `IsLocalRing.subsingleton_minimalFirstSyzygy_iff_free`, `Module.IsMaximalCohenMacaulay.minimalFirstSyzygy`.
- `Module.isMaximalCohenMacaulay_iff_ext_subsingleton`, `Module.isMaximalCohenMacaulay_iff_isTotallyReflexive`, `Module.isMaximalCohenMacaulay_iff_isGorensteinProjective`, `Module.auslander_bridger_buchweitz_tfae`, `Module.IsMaximalCohenMacaulay.isReflexive`, `Module.IsMaximalCohenMacaulay.dual`.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Yoshino 1990](https://doi.org/10.1017/cbo9780511600685), *Cohen-Macaulay Modules over Cohen-Macaulay Rings*; [Auslander & Bridger 1969](https://doi.org/10.1090/memo/0094), *Stable module theory*; [Buchweitz 1986](https://openalex.org/W2609033310), *Maximal Cohen-Macaulay Modules and Tate-Cohomology Over Gorenstein Rings*


### Quadric Complete-Intersection Socle-2 Characterization and Gram Matrix Rank

`PaperLib.RingTheory.Gorenstein.QuadricSocle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Gorenstein/QuadricSocle.lean) · 15 public theorems · 4 definitions · 1,231 lines

This module proves common-zero exclusion for smooth cubics `F = f₁ * g₁ + f₂ * g₂`, develops binary restriction of quadrics along `{f₁ = f₂ = 0}` (`MvPolynomial.restrictQuadric`, `MvPolynomial.no_common_zero_restrictQuadric`, `MvPolynomial.linearIndependent_restrictQuadric`, `MvPolynomial.sylvesterMat_det_restrictQuadric_ne_zero`), establishes the main socle-`2` complete-intersection theorem and quadratic Gram matrix rank/kernel characterization (`MvPolynomial.gradedSocleIdeal_eq_span_quadric_ci`, `MvPolynomial.mem_gradedSocleIdeal_one_iff_mem_span_quadric_ci`, `MvPolynomial.ker_mulVecLin_quadraticGramMatrix_quadric_ci`, `MvPolynomial.rank_quadraticGramMatrix_quadric_ci`, `MvPolynomial.gradedSocleIdeal_eq_span_of_isSmoothHypersurfaceForm`), and gives explicit witnesses over `ℚ`.

**Main declarations**

- `MvPolynomial.no_common_nonzero_zero_of_isSmoothHypersurfaceForm_add_mul`, `MvPolynomial.no_common_nonzero_zero_map_of_isSmoothHypersurfaceForm`, `MvPolynomial.restrictQuadric`, `MvPolynomial.evalBinaryForm_restrictQuadric`, `MvPolynomial.no_common_zero_restrictQuadric`, `MvPolynomial.linearIndependent_restrictQuadric`, `MvPolynomial.sylvesterMat_det_restrictQuadric_ne_zero`.
- `MvPolynomial.gradedSocleIdeal_eq_span_quadric_ci`, `MvPolynomial.mem_gradedSocleIdeal_one_iff_mem_span_quadric_ci`, `MvPolynomial.ker_mulVecLin_quadraticGramMatrix_quadric_ci`, `MvPolynomial.rank_quadraticGramMatrix_quadric_ci`, `MvPolynomial.gradedSocleIdeal_eq_span_of_isSmoothHypersurfaceForm`.
- `MvPolynomial.quadricWitnessFunctional`, `MvPolynomial.socleIdeal_quadric_ci_pos_witness`, `MvPolynomial.socleIdeal_quadric_ci_common_zero_witness`.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Macaulay 1916](https://doi.org/10.3792/chmm/1263317740), *The Algebraic Theory of Modular Systems*


### Singularity-category criteria for Iwanaga--Gorenstein and regular local rings

`PaperLib.RingTheory.Gorenstein.SingularityRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Gorenstein/SingularityRegularity.lean) · 16 public theorems · 5 definitions · 1,233 lines

This file develops the reduction of Gorenstein-projective modules modulo a nonzerodivisor, the projectivity of Gorenstein-projective modules of finite projective dimension, the converse of Buchweitz's theorem detecting the Iwanaga--Gorenstein property from the singularity category, and regularity detection for a local ring from its hypersurface singularity category, all proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `TauCeti.IsGorensteinProjective.extendScalars_quotient_span_singleton`: reduction modulo a nonzerodivisor via `ModuleCat.extendScalars` preserves Gorenstein-projectivity.
- `TauCeti.IsGorensteinProjective.quotSMulTop`: reduction `G ⧸ ω G` modulo a nonzerodivisor preserves Gorenstein-projectivity.
- `TauCeti.IsGorensteinProjective.projective_of_hasProjectiveDimensionLE_of_small`: a Gorenstein-projective module of finite projective dimension is projective.
- `TauCeti.IsGorensteinProjective.projective_of_isRegularLocalRing`: over a regular local ring, every Gorenstein-projective module is projective.
- `TauCeti.SingularityCategory.exists_forall_subsingleton_ext_of_iso_isGorensteinProjective`: a finitely generated module isomorphic in the singularity category to a Gorenstein-projective module has eventually vanishing `Ext^i(-, A)`.
- `IsLocalRing.isIwanagaGorenstein_of_exists_iso_residue_in_singularityCategory`: a Noetherian local ring whose residue field is isomorphic in the singularity category to a Gorenstein-projective module is Iwanaga--Gorenstein.
- `IsLocalRing.isIwanagaGorenstein_iff_essSurj_toSingularityCategory` and `IsLocalRing.isIwanagaGorenstein_iff_essSurj_gorensteinProjectiveModuleCat_toSingularityCategory`: exact equivalence between being Iwanaga--Gorenstein and essential surjectivity of Chen's functor.
- `FGModuleCat.restrictScalarsQuotient`: exact restriction-of-scalars functor `FGModuleCat (S ⧸ (ω)) ⥤ FGModuleCat S`.
- `TauCeti.DerivedCategory.Bounded.restrictScalars_preserves_perfect`: for a nonzerodivisor `ω`, restriction of scalars on bounded derived categories preserves perfection.
- `IsLocalRing.isRegularLocalRing_of_perfect_singleFunctor_residue`: perfection of the residue field in `D^b(mod-S)` implies regularity of the Noetherian local ring `S`.
- `IsLocalRing.isRegularLocalRing_of_exists_pdLE_iso_residue_in_singularityCategory`: regularity detection for `S` from a hypersurface `S ⧸ (ω)` singularity-category isomorphism.
- `RingTheory.Gorenstein.essSurj_toSingularityCategory_zmod_four` and `RingTheory.Gorenstein.projective_of_isGorensteinProjective_localization_atPrime_span_two_int`: concrete witnesses on `ZMod 4` and `ℤ_{(2)}`.

**Sources**: [Leuschke & Wiegand 2012](https://doi.org/10.1090/surv/181), *Cohen-Macaulay Representations*; [Happel 1988](https://openalex.org/W6997065410), *Triangulated Categories in the Representation Theory of Finite Dimensional Algebras*; [Buchweitz 1986](https://openalex.org/W2609033310), *Maximal Cohen-Macaulay Modules and Tate-Cohomology Over Gorenstein Rings*; [Orlov 2003](https://doi.org/10.48550/arxiv.math/0302304), *Triangulated categories of singularities and D-branes in Landau-Ginzburg models*; [Chen 2011](https://doi.org/10.4171/dm/356), *The singularity category of an algebra with radical square zero*


### Triangulated Structure of Chen's, Buchweitz's, and Orlov's Singularity Functors

`PaperLib.RingTheory.Gorenstein.SingularityTriangulated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Gorenstein/SingularityTriangulated.lean) · 22 public theorems · 13 definitions · 674 lines

For an abelian category `C` admitting a derived category, Chen's functor `CategoryTheory.GorensteinProjective.toSingularityCategory C` maps Happel's projective stable category of Gorenstein-projective objects of `C` fully faithfully into the singularity category `D_sg(C) = Dᵇ(C) / Perf(C)`. This module upgrades Chen's functor to a triangulated functor (`Functor.CommShift ℤ` and `Functor.IsTriangulated`), and specializes the result to the module-level Chen–Buchweitz equivalence and Orlov's matrix factorization singularity equivalences.

**Main definitions**

- `CategoryTheory.ShortComplex.ShortExact.boundedSingleTriangleMap`, `singularityTriangle`, `singularityTriangleMap`: functorial short-exact triangles in `DerivedCategory.Bounded C` and `TauCeti.SingularityCategory C`.
- `CategoryTheory.GorensteinProjective.stableSuspensionCompToSingularityCategoryIso`, `toSingularityCategoryCommShift`: suspension comparison and `ℤ`-shift compatibility for Chen's functor on an arbitrary abelian category.
- `TauCeti.GorensteinProjectiveModuleCat.toSingularityCategoryCommShift`, `singularityEquivalenceInverseCommShift`: `ℤ`-shift compatibility for the module-level Chen functor and the quasi-inverse of Buchweitz's equivalence.
- `TauCeti.MatrixFactorization.HomotopyCategory.toSingularityCategoryCommShift`, `orlovSingularityEquivalenceInverseCommShift`, `orlovSingularityEquivalenceOfGlobalDimensionLEInverseCommShift`, `orlovSingularityEquivalenceOfIsRegularLocalRingInverseCommShift`: `ℤ`-shift compatibility for Orlov's singularity functor and its quasi-inverses.

**Main results**

- `CategoryTheory.ShortComplex.ShortExact.singularityTriangle_distinguished`, `singularityTriangle_mor₃_naturality`, `isIso_singularityTriangle_mor₃_of_projective`: distinguishedness, naturality, and projective middle-term isomorphism of the short-exact connecting morphism in `TauCeti.SingularityCategory C`.
- `CategoryTheory.GorensteinProjective.suspensionPresentation_shortExact`, `toSingularityCategoryCommShift_iso_one`, `toSingularityCategory_isTriangulated`, `toSingularityCategory_asEquivalence_isTriangulated`: triangulatedness of Chen's functor and its bundled equivalence for any abelian category.
- `TauCeti.GorensteinProjectiveModuleCat.toSingularityCategory_isTriangulated`, `singularityEquivalence_isTriangulated`: triangulated Chen–Buchweitz functor and equivalence on finitely generated Gorenstein-projective modules.
- `TauCeti.MatrixFactorization.HomotopyCategory.toSingularityCategory_isTriangulated`, `orlovSingularityEquivalence_isTriangulated`, `orlovSingularityEquivalenceOfGlobalDimensionLE_isTriangulated`, `orlovSingularityEquivalenceOfIsRegularLocalRing_isTriangulated`: triangulated Orlov singularity functor and equivalences for matrix factorizations.

**Sources**: [Happel 1988](https://openalex.org/W6997065410), *Triangulated Categories in the Representation Theory of Finite Dimensional Algebras*; [Leuschke & Wiegand 2012](https://doi.org/10.1090/surv/181), *Cohen-Macaulay Representations*; [Buchweitz 1986](https://openalex.org/W2609033310), *Maximal Cohen-Macaulay Modules and Tate-Cohomology Over Gorenstein Rings*; [Orlov 2003](https://doi.org/10.48550/arxiv.math/0302304), *Triangulated categories of singularities and D-branes in Landau-Ginzburg models*; [Chen 2011](https://doi.org/10.4171/dm/356), *The singularity category of an algebra with radical square zero*; [Eisenbud 1980](https://doi.org/10.1090/s0002-9947-1980-0570778-7), *Homological algebra on a complete intersection, with an application to group representations*


### Graded Macaulay Socle Ideals and Cramer Minor Kernel Extraction

`PaperLib.RingTheory.Gorenstein.SocleIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Gorenstein/SocleIdeal.lean) · 50 public theorems · 9 definitions · 769 lines

This module develops graded Macaulay socle ideals (`MvPolynomial.gradedSoclePiece`, `MvPolynomial.gradedSocleIdeal`) associated to a `K`-linear functional `Λ : homogeneousSubmodule κ K D →ₗ[K] K`, bridges finite-variable socle quotients to Gorenstein traces (`Algebra.IsGorensteinTrace`) and Gorenstein algebras (`Algebra.IsGorenstein`), and provides explicit Cramer `2 × 2`-minor kernel extraction (`Matrix.minorTwoByTwo`, `Matrix.minorKernelVecFst`, `Matrix.minorKernelVecSnd`) for rank-`2` matrices in `Matrix (Fin 4) (Fin 4) K`.

**Main declarations**

- `MvPolynomial.gradedSoclePiece`, `MvPolynomial.gradedSocleIdeal`, `MvPolynomial.isHomogeneous_gradedSocleIdeal`, `MvPolynomial.gradedSocleIdeal_inf_homogeneousSubmodule_eq`, `MvPolynomial.mem_gradedSocleIdeal_iff_of_homogeneous`, `MvPolynomial.mem_gradedSocleIdeal_self_iff`: graded Macaulay socle pieces and socle ideals.
- `MvPolynomial.gradedSocleTrace`, `MvPolynomial.nontrivial_quotient_gradedSocleIdeal_of_ne_zero`, `MvPolynomial.finite_quotient_gradedSocleIdeal`, `MvPolynomial.isGorensteinTrace_gradedSocleTrace`, `MvPolynomial.isGorenstein_quotient_gradedSocleIdeal`: Gorenstein trace and algebra bridges.
- `Matrix.minorTwoByTwo`, `Matrix.minorKernelVecFst`, `Matrix.minorKernelVecSnd`, `Matrix.mem_ker_mulVecLin_minorKernelVecFst`, `Matrix.mem_ker_mulVecLin_minorKernelVecSnd`, `Matrix.linearIndependent_minorKernelVec`, `Matrix.span_minorKernelVec_eq_ker_mulVecLin`: `2 × 2`-minor Cramer kernel extraction for rank-`2` matrices of size `4 × 4`.
- `MvPolynomial.coeffVec`, `MvPolynomial.homogeneousOneEquiv`, `MvPolynomial.linearIndependent_coeffVec`, `MvPolynomial.quadraticGramMatrix`, `MvPolynomial.isSymm_quadraticGramMatrix`, `MvPolynomial.mem_ker_mulVecLin_quadraticGramMatrix_iff`: linear-form coefficient vectors and quadratic Gram matrix API.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Macaulay 1916](https://doi.org/10.3792/chmm/1263317740), *The Algebraic Theory of Modular Systems*


### Gorenstein Algebras, Trace Pairings, and Gale–Coble Subspace Association

`PaperLib.RingTheory.Gorenstein.TracePairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Gorenstein/TracePairing.lean) · 73 public theorems · 20 definitions · 906 lines

Building directly on `TauCeti.MatlisDual R R A`, `TauCeti.IsIwanagaGorenstein`, and `PaperLib.RingTheory.Gorenstein.ColonDuality`, this module develops Gorenstein `R`-algebras (`Algebra.IsGorenstein R A`), coinduced two-sided Iwanaga–Gorensteinness from dualizing bimodule trivializations, Gorenstein trace forms (`Algebra.IsGorensteinTrace`) and perfect multiplication pairings, Gale–Coble associated subspace duality (`Algebra.associatedSubspace`, `Algebra.traceAssociatedSubspace`), and diagonal trace algebras (`Algebra.diagTrace`).

**Main declarations**

- `Algebra.IsGorenstein`, `AlgEquiv.isGorenstein_iff`, `Algebra.isGorenstein_self`, `TauCeti.IsIwanagaGorenstein.of_projective_of_equiv_matlisDual`, `TauCeti.IsIwanagaGorenstein.of_finite_of_projective_of_equiv_matlisDual`, `Algebra.isGorenstein_of_finite_of_projective_of_equiv_matlisDual`, `Algebra.instIsGorensteinDualNumber`, `Algebra.not_isGorenstein_nat_fun`.
- `Algebra.gorensteinTraceLinearMap`, `Algebra.IsGorensteinTrace`, `Algebra.gorensteinTraceEquiv`, `Algebra.gorensteinPairing`, `Algebra.isGorensteinTrace_iff_bijective_gorensteinPairing`, `AlgEquiv.isGorensteinTrace_iff`, `Algebra.baseChangeTrace`, `Algebra.IsGorensteinTrace.isIwanagaGorenstein`, `Algebra.IsGorensteinTrace.isGorenstein`.
- `Algebra.associatedSubspace`, `Algebra.associatedSubspaceEquivDualAnnihilator`, `Algebra.associatedSubspaceEquivQuotientDual`, `Algebra.quotientAssociatedSubspaceEquivDual`, `Algebra.traceAssociatedSubspace`, `Algebra.finrank_associatedSubspace`, `Algebra.associatedSubspace_involutive`, `Algebra.finrank_traceAssociatedSubspace`, `Algebra.traceAssociatedSubspace_traceAssociatedSubspace`, `Algebra.diagTrace`, `Algebra.isGorensteinTrace_diagTrace`, `Algebra.isGorensteinTrace_id`, `Algebra.not_isGorensteinTrace_zero`.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Eisenbud & Popescu 2000](https://doi.org/10.1006/jabr.1999.7940), *The Projective Geometry of the Gale Transform*


### Wiebe's Theorem on Matrix Determinants and Artinian Complete Intersections

`PaperLib.RingTheory.Gorenstein.WiebeMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Gorenstein/WiebeMatrix.lean) · 17 public theorems · 4 definitions · 1,238 lines

This module proves, under standard Lean axioms, **Wiebe's theorem** (H. Wiebe, *Über homologische Invarianten lokaler Ringe*, Math. Ann. 179 (1969), 257–274, Satz 2) on zero-dimensional complete intersection quotients formed by transforming a minimal generating family of the maximal ideal of a Noetherian local ring by a square matrix:

1. **Regular local ring case via Koszul projective resolutions and Auslander–Buchsbaum**: if `(T, 𝔪_T)` is a regular local ring of embedding dimension `n` minimally generated by `t : Fin n → T`, and `W : Matrix (Fin n) (Fin n) T` satisfies `W.det ∉ Ideal.span (Set.range (t ᵥ* W))`, then `List.ofFn (t ᵥ* W)` is `T`-regular, the quotient `T ⧸ Ideal.span (Set.range (t ᵥ* W))` is an Artinian Gorenstein local ring, and its maximal-ideal socle is generated by the residue class of `W.det`.
2. **General Noetherian local ring case via adic completion and Cohen presentations**: if `(A, 𝔪)` is any Noetherian commutative local ring of embedding dimension `n` minimally generated by `u : Fin n → A`, and `W : Matrix (Fin n) (Fin n) A` satisfies `W.det ∉ I := Ideal.span (Set.range (u ᵥ* W))`, then `A ⧸ I` is an Artinian ring of Krull dimension `0`, a complete intersection local ring, and a Gorenstein Artin local ring whose maximal-ideal socle is generated by the residue class of `W.det` (together with column-vector `W *ᵥ u` variants).
3. **Concrete witnesses and sharpness**: non-diagonal two-variable formal power series witness over `MvPowerSeries (Fin 2) ℚ` (`W = ![![X₀, X₁], ![-X₁, X₀]]`, `W.det = X₀² + X₁² ∉ (X₀² - X₁², 2 X₀ X₁)`), and sharpness over `PowerSeries ℚ` when `W = 0` (`W.det = 0 ∈ I`).

**Main declarations**

- `IsLocalRing.span_range_vecMul_le_maximalIdeal`, `IsLocalRing.isLocalRing_quotient_span_range_vecMul`, `IsLocalRing.span_range_mulVec_le_maximalIdeal`, `IsLocalRing.isLocalRing_quotient_span_range_mulVec`: locality of matrix-transformed maximal-ideal quotients.
- `IsRegularLocalRing.wiebe_isRegular`: regularity of `List.ofFn (t ᵥ* W)` over a regular local ring when `W.det ∉ Ideal.span (Set.range (t ᵥ* W))`.
- `IsLocalRing.wiebe_isArtinianRing`, `IsLocalRing.wiebe_ringKrullDim_eq_zero`, `IsLocalRing.wiebe_isCompleteIntersection`, `IsLocalRing.wiebe_isGorensteinArtin`, `IsLocalRing.wiebe_socle_eq_span_det`: Wiebe's theorem for `u ᵥ* W` over arbitrary Noetherian local rings.
- `IsLocalRing.wiebe_isArtinianRing_mulVec`, `IsLocalRing.wiebe_ringKrullDim_eq_zero_mulVec`, `IsLocalRing.wiebe_isCompleteIntersection_mulVec`, `IsLocalRing.wiebe_isGorensteinArtin_mulVec`, `IsLocalRing.wiebe_socle_eq_span_det_mulVec`: column-vector `W *ᵥ u` counterparts.
- `IsLocalRing.wiebe_mvPowerSeries_fin_two_rat`, `IsLocalRing.not_isArtinianRing_powerSeries_rat_zero_matrix`: concrete witnesses and sharpness.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Wiebe 1969](https://doi.org/10.1007/bf01350771), *Über homologische Invarianten lokaler Ringe*


