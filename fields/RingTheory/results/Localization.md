# Localization

Area `PaperLib.RingTheory.Localization` of DeepMind's PaperLib: 39 modules, 1,690 public theorems, 405 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AmalgamatedAlgebra/Basic` | 52 | Amalgamated Algebras Along an Ideal |
| `AmalgamatedAlgebra/Ideal` | 32 | Lifted Ideals, Quotient Isomorphisms, and Reducedness of Amalgamated Algebras |
| `AmalgamatedAlgebra/Module` | 49 | Radicals, Units, and Module Duplication Along an Ideal |
| `Amalgamation/Basic` | 34 | Amalgamated Algebras Along an Ideal |
| `Amalgamation/Defs` | 73 | Amalgamated and Bi-Amalgamated Rings Along Two-Sided Ideals |
| `Amalgamation/Module` | 55 | Amalgamated Modules Along an Ideal and Module Duplication |
| `Amalgamation/Pullback` | 40 | Pullback Characterizations of Amalgamations and Bi-Amalgamations |
| `Amalgamation/Ring` | 35 | Amalgamated Algebra Along an Ideal and Ring Duplication |
| `AwayMaximal` | 15 | Localization Away from an Element, Maximal Ideals, and Polynomial Factors |
| `BaerHull` | 18 | Storrer's Theorem, Idempotent Stability, and the Baer Hull |
| `BorelHyperplane` | 59 | Borel Hyperplane Localization and Localized-Module Injectivity |
| `CentralOre` | 55 | Central Submonoids, Left Ore Localizations, and Simultaneous Polynomial Lifting |
| `CompleteQuotient` | 18 | Utumi Complete Ring of Quotients |
| `DenseIdeal` | 34 | Dense Ideals, Dense Homomorphisms, and the Utumi Quotient Relation |
| `InvertibleInt` | 68 | Invertible Integers in Endomorphism Rings and Reduced Scaling Multipliers |
| `MaximalQuotient/ContinuousModule` | 29 | Continuous and Quasi-Continuous Modules and the Mohamed–Müller Theorem |
| `MaximalQuotient/Osofsky` | 13 | Hereditary Nonsingularity, Injective Quotients, and Osofsky's Hereditary Self-Injective Theorem |
| `MaximalQuotient/Polyform` | 35 | Polyform Modules, Rational-Hull Permanence, and Utumi's Endomorphism Theorem |
| `MaximalQuotient/QuotientRing` | 53 | Right Rings of Quotients and the Utumi–Lambek Maximal Quotient Ring |
| `MaximalQuotient/Rational` | 64 | Dense Left Ideals, Lambek-Dense Extensions, Lambek Divisibility, and Lambek's Torsion Theory |
| `MaximalQuotient/RationalHull` | 96 | Canonical Injective Hulls, Relative Density, Rational Hulls, and Rationally Complete Modules |
| `MaximalQuotient/Utumi` | 71 | Utumi's Maximal Left Ring of Quotients, Johnson's Theorem, and Gabriel's Theorem |
| `Normalization` | 114 | Relative Integral Closure, Stein Factorization, Normalization, and Conductor |
| `OneAdd` | 53 | Patching of `1 + I` and Principal Localizations and Power Partitions of Unity |
| `PrimeInt` | 72 | Extended $p$-Adic Valuations and Cyclic Quotients of Prime Localizations of $\mathbb{Z}$ |
| `QuotientHom` | 42 | Localization of Quotient Tensors, Ideal Annihilators, and Cyclic Quotient Hom |
| `QuotientPower` | 4 | Localization of Cyclic Quotients and Prime-Power Quotients |
| `RationalExtension` | 25 | Essential Extensions, Rational Extensions, and Commutative Baer Rings |
| `SerreQuotient` | 55 | Bounded $\pi$-Torsion and Serre Quotient Homomorphism Localization |
| `SolidRing/Classification` | 14 | Classification of Solid Commutative Rings (Bousfield–Kan, Benabent Guerrero) |
| `SolidRing/Colimit` | 30 | Type (4) Solid Torsion Colimits and Sequential Tower Equivalence |
| `SolidRing/Defs` | 41 | Solid Commutative Rings and Prime-Inverted Subrings of $\mathbb{Q}$ |
| `SolidRing/Spectra` | 30 | Prime Spectra, Zariski Topologies, and Stalks of Canonical Solid Rings |
| `SolidRing/UnifiedSpectra` | 13 | Sequential Tower Spectra and Unified Spectral Theorems for Solid Rings |
| `TotalFractions` | 33 | Radical-Power Krull Dimension Invariance and Total Rings of Fractions |
| `TwoPowerTorsion` | 54 | $p$-Power Torsion Groups, Cofibre Exact Sequences, and $\mathbb{Z}/2\mathbb{Z}$ Parity |
| `UniversalLocalization/FreeExtension` | 29 | Universal Free Noncommutative Ring Extensions |
| `UniversalLocalization/Inverting` | 41 | Cohn's Universal $S$-Inverting Rings |
| `UniversalLocalization/LocalFactorization` | 42 | Aryapoor–Cohn Iterated Local Factorizations of Ring Homomorphisms |

### Amalgamated Algebras Along an Ideal

`PaperLib.RingTheory.Localization.AmalgamatedAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/AmalgamatedAlgebra/Basic.lean) · 52 public theorems · 9 definitions · 576 lines

Given a ring homomorphism `f : A →+* B` and a two-sided ideal `J : Ideal B` (automatic whenever `B` is commutative), D'Anna, Finocchiaro, and Fontana's *amalgamated algebra along an ideal* $A \bowtie^f J$ is the subring of `A × B` consisting of pairs `(a, f a + j)` with `a : A` and `j ∈ J`, equivalently `{(a, b) : A × B | b - f a ∈ J}`. Its image under the second projection is the intermediate subring $f(A) + J \le B$ (`PaperLib.RingHom.amalgamatedCodomain f J`), which shares the characteristic of `B`, while $A \bowtie^f J$ shares the characteristic of `A` and is nontrivial whenever `A` is nontrivial.

**Main definitions**

- `PaperLib.RingHom.amalgamatedCodomain`, `PaperLib.RingHom.amalgamatedCodomainRestrict`: the intermediate subring $f(A) + J \le B$ and corestriction of `f` to $f(A) + J$.
- `PaperLib.RingHom.amalgamatedSubring`, `PaperLib.RingHom.mkAmalgamated`: the amalgamated algebra $A \bowtie^f J \le A \times B$ and its element constructor `(a, f a + j)`.
- `PaperLib.RingHom.amalgamatedFst`, `PaperLib.RingHom.amalgamatedDiag`, `PaperLib.RingHom.amalgamatedSnd`: the first projection, diagonal section, and surjective second projection onto $f(A) + J$.
- `PaperLib.Ideal.amalgamatedDuplication`: D'Anna–Fontana amalgamated duplication $A \bowtie I$.
- `PaperLib.TrivSqZeroExt.amalgamatedRingEquiv`: Nagata idealization ring equivalence $A \oplus M \simeq+* A \bowtie^{\iota_1} \ker(\pi)$.

**Main results**

- `PaperLib.RingHom.mem_amalgamatedCodomain_iff`, `PaperLib.RingHom.charP_amalgamatedCodomain_iff`, `PaperLib.RingHom.ringChar_amalgamatedCodomain`: membership characterization and characteristic preservation for $f(A) + J$.
- `PaperLib.RingHom.mem_amalgamatedSubring_iff`, `PaperLib.RingHom.mkAmalgamated_pow`, `PaperLib.RingHom.exists_mkAmalgamated_eq`, `PaperLib.RingHom.amalgamatedFst_surjective`, `PaperLib.RingHom.amalgamatedDiag_injective`, `PaperLib.RingHom.amalgamatedSnd_surjective`, `PaperLib.RingHom.instNontrivialAmalgamatedSubring`, `PaperLib.RingHom.charP_amalgamatedSubring_iff`, `PaperLib.RingHom.ringChar_amalgamatedSubring`: element characterization, power formula, projection/section properties, nontriviality, and characteristic preservation for $A \bowtie^f J$.
- `PaperLib.TrivSqZeroExt.amalgamatedFst_amalgamatedRingEquiv`, `PaperLib.TrivSqZeroExt.amalgamatedRingEquiv_inl`, `PaperLib.TrivSqZeroExt.amalgamatedRingEquiv_inr`: compatibility of the Nagata idealization equivalence with projections and inclusions.

**Literature-linked results**

- *theorem, exact match* — Difference membership criterion and characteristic preservation. (2 declarations; D’Anna, Finocchiaro & Fontana 2009)

**Sources**: [D’Anna, Finocchiaro & Fontana 2009](https://doi.org/10.1515/9783110213188.155), *Amalgamated algebras along an ideal*; [Lim & Oh 2013](https://doi.org/10.1016/j.jpaa.2013.11.003), *S-Noetherian properties on amalgamated algebras along an ideal*; [Kabbaj, Louartiti & Tamekkante 2017](https://doi.org/10.1216/jca-2017-9-1-65), *Bi-amalgamated algebras along ideals*


### Lifted Ideals, Quotient Isomorphisms, and Reducedness of Amalgamated Algebras

`PaperLib.RingTheory.Localization.AmalgamatedAlgebra.Ideal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/AmalgamatedAlgebra/Ideal.lean) · 32 public theorems · 7 definitions · 457 lines

Given a ring homomorphism `f : A →+* B` and a two-sided ideal `J : Ideal B`, this module develops the two canonical families of lifted ideals in the amalgamated algebra `PaperLib.RingHom.amalgamatedSubring f J` ($A \bowtie^f J$):

- `PaperLib.Ideal.amalgamatedFst` ($I \bowtie^f J$): the pullback of an ideal `I : Ideal A` along `PaperLib.RingHom.amalgamatedFst f J`;
- `PaperLib.Ideal.amalgamatedSnd` ($\overline{K}^f$): the pullback of an ideal `K : Ideal (PaperLib.RingHom.amalgamatedCodomain f J)` along `PaperLib.RingHom.amalgamatedSnd f J`.

**Main definitions**

- `PaperLib.Ideal.amalgamatedFst`, `PaperLib.Ideal.amalgamatedSnd`: lifted ideals $I \bowtie^f J$ and codomain-lifted ideals $\overline{K}^f$ in $A \bowtie^f J$.
- `PaperLib.RingHom.quotientAmalgamatedFstBotRingEquiv`, `PaperLib.RingHom.quotientAmalgamatedSndBotRingEquiv`: canonical quotient ring isomorphisms onto `A` and `PaperLib.RingHom.amalgamatedCodomain f J`.
- `PaperLib.Ideal.intTwoSpan`, `PaperLib.Ideal.intTwoSpanZeroTwo`, `PaperLib.Ideal.intTwoSpanTwoZero`: principal ideal $2\mathbb{Z}$ and zero-divisor elements in $\mathbb{Z} \bowtie 2\mathbb{Z}$.

**Main results**

- `PaperLib.Ideal.mem_amalgamatedFst_iff`, `PaperLib.Ideal.mem_amalgamatedFst_iff_exists`, `PaperLib.Ideal.amalgamatedFst_eq_top_iff`, `PaperLib.Ideal.map_amalgamatedFst_amalgamatedFst`, `PaperLib.Ideal.amalgamatedFst_mono`: complete API for $I \bowtie^f J$.
- `PaperLib.Ideal.mem_amalgamatedSnd_iff`, `PaperLib.Ideal.amalgamatedSnd_eq_top_iff`, `PaperLib.Ideal.map_amalgamatedSnd_amalgamatedSnd`, `PaperLib.Ideal.amalgamatedSnd_mono`: complete API for $\overline{K}^f$.
- `PaperLib.TrivSqZeroExt.map_amalgamatedRingEquiv_comap_fstHom`, `PaperLib.TrivSqZeroExt.comap_amalgamatedRingEquiv_amalgamatedFst`: transport of `I ⊕ M` across `PaperLib.TrivSqZeroExt.amalgamatedRingEquiv`.
- `PaperLib.RingHom.isReduced_amalgamatedSubring_iff`, `PaperLib.Ideal.isReduced_amalgamatedDuplication_iff`: reducedness criteria for amalgamated algebras and amalgamated duplications.
- `PaperLib.Ideal.nontrivial_intTwoSpan_amalgamatedDuplication`, `PaperLib.Ideal.isReduced_intTwoSpan_amalgamatedDuplication`, `PaperLib.Ideal.not_isDomain_intTwoSpan_amalgamatedDuplication`: concrete reduced non-domain witness on $\mathbb{Z} \bowtie 2\mathbb{Z}$.

**Literature-linked results**

- *theorem, exact match* — D'Anna–Finocchiaro–Fontana (2009) characterization of when an amalgamated algebra or duplication is reduced. (2 declarations; D’Anna, Finocchiaro & Fontana 2009)

**Sources**: [D’Anna, Finocchiaro & Fontana 2009](https://doi.org/10.1515/9783110213188.155), *Amalgamated algebras along an ideal*; [Lim & Oh 2013](https://doi.org/10.1016/j.jpaa.2013.11.003), *S-Noetherian properties on amalgamated algebras along an ideal*


### Radicals, Units, and Module Duplication Along an Ideal

`PaperLib.RingTheory.Localization.AmalgamatedAlgebra.Module` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/AmalgamatedAlgebra/Module.lean) · 49 public theorems · 8 definitions · 731 lines

Given a ring homomorphism `f : A →+* B` and a two-sided ideal `J : Ideal B`, this module first establishes how radicals of lifted ideals and invertible elements behave in the amalgamated algebra `PaperLib.RingHom.amalgamatedSubring f J` ($A \bowtie^f J$) and in D'Anna–Fontana's amalgamated duplication `PaperLib.Ideal.amalgamatedDuplication I` ($R \bowtie I$), including the local-ring unit criterion.

**Main definitions**

- `PaperLib.Ideal.diagAmalgamatedDuplication`: diagonal ring homomorphism `R →+* PaperLib.Ideal.amalgamatedDuplication I`.
- `PaperLib.Ideal.instSMulAmalgamatedDuplication`, `PaperLib.Ideal.instAlgebraAmalgamatedDuplication`, `PaperLib.Ideal.moduleDuplicationSubmodule`, `PaperLib.Ideal.mkModuleDuplication`, `PaperLib.Ideal.diagModuleDuplication`, `PaperLib.Ideal.instSMulModuleDuplicationSubmodule`, `PaperLib.Ideal.instModuleModuleDuplicationSubmodule`, `PaperLib.Ideal.instIsScalarTowerModuleDuplicationSubmodule`: the module duplication $M \bowtie I$ and its compatible $(R \bowtie I)$-module and `IsScalarTower` structures.
- `PaperLib.Submodule.amalgamatedDuplication`, `PaperLib.Submodule.amalgamatedDuplicationSnd`, `PaperLib.Submodule.comapDiagModuleDuplication`: lifted submodules $N \bowtie I$ and $\overline{N}$, and diagonal contraction.
- `PaperLib.Ideal.threeOneModuleDuplicationIntTwoSpan`: off-diagonal element `(3, 1)` in $\mathbb{Z} \bowtie 2\mathbb{Z}$.

**Main results**

- `PaperLib.Ideal.radical_amalgamatedFst`, `PaperLib.Ideal.radical_amalgamatedSnd`: compatibility of `Ideal.radical` with the lifted ideals $I \bowtie^f J$ and $\overline{K}^f$.
- `PaperLib.RingHom.isUnit_amalgamatedSubring_iff`, `PaperLib.RingHom.isUnit_amalgamatedDiag_iff`, `PaperLib.Ideal.isUnit_diagAmalgamatedDuplication_iff`, `PaperLib.Ideal.isUnit_amalgamatedDuplication_iff`, `PaperLib.Ideal.isUnit_amalgamatedDuplication_iff_fst`: characterizations of units in $A \bowtie^f J$, along the diagonal embedding, in $R \bowtie I$, and over a local ring.
- `PaperLib.Ideal.diagAmalgamatedDuplication_smul_moduleDuplication`, `PaperLib.Submodule.amalgamatedDuplication_le_iff`, `PaperLib.Submodule.amalgamatedDuplication_injective`, `PaperLib.Submodule.iInf_amalgamatedDuplication`: compatibility, order reflection, injectivity, and arbitrary intersections for lifted submodules.
- `PaperLib.Submodule.colon_univ_amalgamatedDuplication`, `PaperLib.Submodule.eq_amalgamatedDuplication_of_bot_le`, `PaperLib.Submodule.bot_amalgamatedDuplication_le_iff`, `PaperLib.Submodule.isPrime_amalgamatedDuplication_iff`, `PaperLib.Submodule.isPrime_and_amalgamatedDuplication_le_iff`: full-module colon ideal formula, classification of submodules above $\{0\} \bowtie I$, primality equivalence, and classification of prime submodules above $N \bowtie I$.
- `PaperLib.Submodule.threeOne_mem_span_three_amalgamatedDuplication_intTwoSpan`, `PaperLib.Submodule.isPrime_span_three_amalgamatedDuplication_intTwoSpan`, `PaperLib.Submodule.not_isPrime_span_six_amalgamatedDuplication_intTwoSpan`: concrete off-diagonal, prime, and non-prime benchmark witnesses in $\mathbb{Z} \bowtie 2\mathbb{Z}$.

**Literature-linked results**

- *theorem, exact match* — Radical formulas for lifted ideals and invertible-element criteria in amalgamated algebras and duplications. (4 declarations; Bouba, Mahdou & Tamekkante 2017; D’Anna, Finocchiaro & Fontana 2009)

**Sources**: [Bouba, Mahdou & Tamekkante 2017](https://doi.org/10.1007/s10474-017-0775-6), *Duplication of a module along an ideal*; [D’Anna, Finocchiaro & Fontana 2009](https://doi.org/10.1515/9783110213188.155), *Amalgamated algebras along an ideal*


### Amalgamated Algebras Along an Ideal

`PaperLib.RingTheory.Localization.Amalgamation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/Amalgamation/Basic.lean) · 34 public theorems · 9 definitions · 452 lines

For commutative rings `R` and `S`, a ring homomorphism `φ : R →+* S`, and an ideal `J : Ideal S`, this module develops the D'Anna–Finocchiaro–Fontana amalgamated algebra `PaperLib.RingHom.amalgamation φ J := {(r, s) ∈ R × S | s - φ r ∈ J}` (`R ⋈^φ J`) as a canonical `Subring (R × S)`:

1. **Subring structure, projections, and fiber-product equivalence**: `PaperLib.RingHom.amalgamation`, membership characterizations (`mem_amalgamation_iff`, `mem_amalgamation_iff_exists`), projections `amalgamationFst` and `amalgamationSnd`, canonical diagonal section `amalgamationIncl`, pullback isomorphism `amalgamationPullbackEquiv` onto `((Ideal.Quotient.mk J).comp φ).pullback (Ideal.Quotient.mk J)`, and boundary equivalences `amalgamationTopEquiv` and `amalgamationBotEquiv`.
2. **Extended ideals, quotients, radicals, and reducedness**: `PaperLib.RingHom.amalgamationIdeal` (`I ⋈^φ J`), order reflection (`amalgamationIdeal_le_iff`), the canonical quotient ring isomorphism `amalgamationQuotientEquiv` identifying `(R ⋈^φ J) ⧸ (I ⋈^φ J) ≃+* R ⧸ I`, radical commutation `radical_amalgamationIdeal`, prime and maximal ideal transfer, and the reducedness criterion `isReduced_amalgamation_iff`.

**Main definitions**

- `PaperLib.RingHom.amalgamation`: the amalgamated algebra `R ⋈^φ J` as a `Subring (R × S)`.
- `PaperLib.RingHom.amalgamationFst`, `PaperLib.RingHom.amalgamationSnd`: coordinate projections.
- `PaperLib.RingHom.amalgamationIncl`: canonical diagonal section `R →+* amalgamation φ J`.
- `PaperLib.RingHom.amalgamationPullbackEquiv`: canonical fiber-product ring isomorphism.
- `PaperLib.RingHom.amalgamationTopEquiv`, `PaperLib.RingHom.amalgamationBotEquiv`: boundary isomorphisms at `J = ⊤` and `J = ⊥`.
- `PaperLib.RingHom.amalgamationIdeal`: the extended ideal `I ⋈^φ J` of `amalgamation φ J`.
- `PaperLib.RingHom.amalgamationQuotientEquiv`: quotient isomorphism `(amalgamation φ J ⧸ amalgamationIdeal φ J I) ≃+* R ⧸ I`.

**Main results**

- `PaperLib.RingHom.mem_amalgamation_iff`, `PaperLib.RingHom.mem_amalgamation_iff_exists`: membership characterizations for `PaperLib.RingHom.amalgamation`.
- `PaperLib.RingHom.surjective_amalgamationFst`, `PaperLib.RingHom.injective_amalgamationIncl`: splitting properties of `amalgamationFst` and `amalgamationIncl`.
- `PaperLib.RingHom.amalgamationIdeal_le_iff`, `PaperLib.RingHom.amalgamationIdeal_eq_top_iff`: order reflection and top-ideal characterization for `PaperLib.RingHom.amalgamationIdeal`.
- `PaperLib.RingHom.radical_amalgamationIdeal`: radical commutation `√(I ⋈^φ J) = √I ⋈^φ J`.
- `PaperLib.RingHom.isPrime_amalgamationIdeal_iff`, `PaperLib.RingHom.isMaximal_amalgamationIdeal_iff`: prime and maximal ideal transfer.
- `PaperLib.RingHom.isReduced_amalgamation_iff`: reducedness characterization for `R ⋈^φ J`.

**Literature-linked results**

- *theorem, exact match* — Surjectivity of first projection and injectivity of diagonal inclusion. (2 declarations; D’Anna, Finocchiaro & Fontana 2009)

**Sources**: [D’Anna, Finocchiaro & Fontana 2009](https://doi.org/10.1515/9783110213188.155), *Amalgamated algebras along an ideal*; [Lim & Oh 2013](https://doi.org/10.1016/j.jpaa.2013.11.003), *S-Noetherian properties on amalgamated algebras along an ideal*


### Amalgamated and Bi-Amalgamated Rings Along Two-Sided Ideals

`PaperLib.RingTheory.Localization.Amalgamation.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/Amalgamation/Defs.lean) · 73 public theorems · 22 definitions · 972 lines

This module defines the ring-theoretic amalgamation and bi-amalgamation constructions along two-sided ideals over arbitrary associative unital rings `A`, `B`, and `C` (without commutativity assumptions), together with their canonical projections, sections, kernel identifications, and elementary boundary equivalences:

1. **Amalgamated range `PaperLib.RingHom.amalgamatedRange`**: for `f : A →+* B` and `J : TwoSidedIdeal B`, the subring `f(A) + J = {b : B | ∃ a j, j ∈ J ∧ f a + j = b}` of `B`, its canonical two-sided ideal `PaperLib.RingHom.amalgamatedRangeIdeal` cut out by `J`, and the lifted homomorphism `PaperLib.RingHom.amalgamatedRangeLift : A →+* amalgamatedRange f J`.
2. **Amalgamated algebra `PaperLib.RingHom.twoSidedAmalgamation`**: the subring `{(a, f a + j) | a ∈ A, j ∈ J} ≤ A × B`, equipped with surjective projections `PaperLib.RingHom.twoSidedAmalgamationFst : twoSidedAmalgamation f J →+* A` and `PaperLib.RingHom.twoSidedAmalgamationSnd : twoSidedAmalgamation f J →+* amalgamatedRange f J`, the section `PaperLib.RingHom.twoSidedAmalgamationSection`, the amalgamated duplication `PaperLib.RingHom.amalgamationDup`, and the canonical isomorphisms at `⊤`, `⊥`, and when `J.comap f.toNonUnitalRingHom = ⊥`.
3. **Bi-amalgamated algebra `PaperLib.RingHom.biAmalgamation`**: for `f : A →+* B`, `g : A →+* C`, `J : TwoSidedIdeal B`, and `J' : TwoSidedIdeal C`, the subring `{(f a + j, g a + j') | a ∈ A, j ∈ J, j' ∈ J'} ≤ B × C`, its surjective coordinate projections `PaperLib.RingHom.biAmalgamationFst` and `PaperLib.RingHom.biAmalgamationSnd`, sharp kernel identifications with `{0} × J'` and `J × {0}` under the compatibility condition `J.comap f.toNonUnitalRingHom = J'.comap g.toNonUnitalRingHom`, and First Isomorphism identifications of the quotients.

**Main definitions**

- `PaperLib.RingHom.amalgamatedRange`, `PaperLib.RingHom.amalgamatedRangeBotEquiv`, `PaperLib.RingHom.amalgamatedRangeIdeal`, `PaperLib.RingHom.amalgamatedRangeLift`.
- `PaperLib.RingHom.twoSidedAmalgamation`, `PaperLib.RingHom.twoSidedAmalgamationFst`, `PaperLib.RingHom.twoSidedAmalgamationSnd`, `PaperLib.RingHom.twoSidedAmalgamationSection`, `PaperLib.RingHom.amalgamationDup`, `PaperLib.RingHom.twoSidedAmalgamationTopEquiv`, `PaperLib.RingHom.twoSidedAmalgamationOfComapEqBotEquiv`, `PaperLib.RingHom.twoSidedAmalgamationBotEquiv`.
- `PaperLib.RingHom.biAmalgamation`, `PaperLib.RingHom.biAmalgamationIdBotEquiv`, `PaperLib.RingHom.biAmalgamationFst`, `PaperLib.RingHom.biAmalgamationSnd`, `PaperLib.RingHom.biAmalgamationZeroProdIdeal`, `PaperLib.RingHom.biAmalgamationProdZeroIdeal`, `PaperLib.RingHom.quotientKerBiAmalgamationFstEquiv`, `PaperLib.RingHom.quotientKerBiAmalgamationSndEquiv`, `PaperLib.RingHom.biAmalgamationQuotientZeroProdEquiv`, `PaperLib.RingHom.biAmalgamationQuotientProdZeroEquiv`.

**Main results**

- `PaperLib.RingHom.amalgamatedRange_top`, `PaperLib.RingHom.amalgamatedRange_bot`, `PaperLib.RingHom.comap_amalgamatedRangeIdeal_amalgamatedRangeLift`.
- `PaperLib.RingHom.mem_twoSidedAmalgamation_iff_sub_mem`, `PaperLib.RingHom.twoSidedAmalgamationFst_surjective`, `PaperLib.RingHom.twoSidedAmalgamationSnd_surjective`, `PaperLib.RingHom.twoSidedAmalgamationSnd_injective_iff`.
- `PaperLib.RingHom.biAmalgamation_id_bot`, `PaperLib.RingHom.biAmalgamationFst_surjective`, `PaperLib.RingHom.biAmalgamationSnd_surjective`, `PaperLib.RingHom.ker_biAmalgamationFst_eq_iff`, `PaperLib.RingHom.ker_biAmalgamationSnd_eq_iff`, `PaperLib.RingHom.ker_biAmalgamationFst`, `PaperLib.RingHom.ker_biAmalgamationSnd`.

**Literature-linked results**

- *theorem, exact match* — Membership and projection surjectivity for two-sided amalgamations. (2 declarations; D’Anna, Finocchiaro & Fontana 2009; Kabbaj, Louartiti & Tamekkante 2017)

**Sources**: [D’Anna, Finocchiaro & Fontana 2009](https://doi.org/10.1515/9783110213188.155), *Amalgamated algebras along an ideal*; [Kabbaj, Louartiti & Tamekkante 2017](https://doi.org/10.1216/jca-2017-9-1-65), *Bi-amalgamated algebras along ideals*


### Amalgamated Modules Along an Ideal and Module Duplication

`PaperLib.RingTheory.Localization.Amalgamation.Module` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/Amalgamation/Module.lean) · 55 public theorems · 16 definitions · 862 lines

Given commutative rings `R₁` and `R₂`, a ring homomorphism `f : R₁ →+* R₂`, an `R₁`-module `M`, an `R₂`-module `N`, an `f`-semilinear map `φ : M →ₛₗ[f] N`, and an ideal `J : Ideal R₂`, the *amalgamation of `M` and `N` along `J` with respect to `φ`* is the `(R₁ ⋈^f J)`-module `M ⋈^φ J := {(m, n) ∈ M × N | n - φ m ∈ J • ⊤}` equipped with coordinatewise scalar action `(r₁, r₂) • (m, n) = (r₁ • m, r₂ • n)`. When `R₁ = R₂ = R`, `M = N`, `f = RingHom.id R`, and `φ = LinearMap.id`, this specializes to the *duplication* `M ⋈ J` of an `R`-module `M` along `J`.

**Main definitions**

- `PaperLib.Module.amalgamatedModule`, `PaperLib.Module.amalgamation`, `PaperLib.Module.instModuleAmalgamation`, `PaperLib.Module.amalgamationMk`: the amalgamated module `M ⋈^φ J` over `PaperLib.Ring.amalgamation f J`, its coordinatewise scalar multiplication, and canonical element constructor `(m, φ m + n)`.
- `PaperLib.Module.amalgamatedModuleRingHomEquiv`: canonical `(PaperLib.Ring.amalgamation f J)`- linear isomorphism bridging `PaperLib.Module.amalgamatedModule f.toSemilinearMap J` with `PaperLib.Ring.amalgamation f J`.
- `PaperLib.Module.amalgamationFstMap`, `PaperLib.Module.amalgamationImageSum`, `PaperLib.Module.amalgamationSndMap`: the semilinear first projection `M ⋈^φ J →ₛₗ M`, the image-sum submodule `φ(M) + J N` over `PaperLib.Ring.imagePlusIdeal f J`, and the second projection onto `φ(M) + J N`.
- `PaperLib.Submodule.amalgamationLeft`, `PaperLib.Submodule.amalgamationRight`: left and right pullback submodules of `M ⋈^φ J` along the two coordinate projections.
- `PaperLib.Module.amalgamationQuotientMap`, `PaperLib.Module.amalgamationQuotientAddEquiv`: the semilinear quotient comparison map and canonical additive isomorphism `(M ⋈^φ J) ⧸ (F ⋈^φ J) ≃+ M ⧸ F`.
- `PaperLib.Module.duplication`, `PaperLib.Module.amalgamationImageSumIdEquiv`, `PaperLib.Submodule.duplicationLeft`, `PaperLib.Submodule.duplicationRight`: specialization to `φ = LinearMap.id` over `PaperLib.Ring.duplication R J`.

**Main results**

- `PaperLib.Module.amalgamatedModule_toSemilinearMap_eq_toAddSubgroup`: additive-subgroup identification with `PaperLib.Ring.amalgamation f J`.
- `PaperLib.Module.amalgamationFstMap_surjective`, `PaperLib.Module.ker_amalgamationFstMap`, `PaperLib.Module.amalgamationSndMap_surjective`, `PaperLib.Module.ker_amalgamationSndMap`: surjectivity and kernel descriptions `{0} × (J • ⊤)` and `φ⁻¹(J • ⊤) × {0}`.
- `PaperLib.Module.amalgamationQuotientMap_bijective`, `PaperLib.Module.amalgamationQuotientAddEquiv_smul`, `PaperLib.Module.amalgamationQuotientAddEquiv_symm_smul`: bijectivity and scalar-compatibility laws for `(M ⋈^φ J) ⧸ (F ⋈^φ J) ≃+ M ⧸ F`.

**Literature-linked results**

- *theorem, exact match* — Surjectivity of coordinate projections onto M and φ(M) + J N. (2 declarations; Bouba, Mahdou & Tamekkante 2017)

**Sources**: [Bouba, Mahdou & Tamekkante 2017](https://doi.org/10.1007/s10474-017-0775-6), *Duplication of a module along an ideal*; [D’Anna, Finocchiaro & Fontana 2009](https://doi.org/10.1515/9783110213188.155), *Amalgamated algebras along an ideal*


### Pullback Characterizations of Amalgamations and Bi-Amalgamations

`PaperLib.RingTheory.Localization.Amalgamation.Pullback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/Amalgamation/Pullback.lean) · 40 public theorems · 14 definitions · 970 lines

This module establishes the quotient and pullback theory for general ring-theoretic amalgamations and bi-amalgamations along two-sided ideals (`PaperLib.RingTheory.Localization.Amalgamation.Defs`), over arbitrary associative unital rings `A`, `B`, and `C`:

1. **Quotient structure on `amalgamatedRange f J`**: the well-defined surjective homomorphism `PaperLib.RingHom.amalgamatedRangeQuotientHom` from `amalgamatedRange f J` to `A ⧸ J.comap f.toNonUnitalRingHom` sending `f a + j` to `a + J.comap f`, its kernel `PaperLib.RingHom.ker_amalgamatedRangeQuotientHom` identifying with `amalgamatedRangeIdeal f J`, and the induced First Isomorphism equivalence `PaperLib.RingHom.amalgamatedRangeQuotientEquiv`.
2. **Pullback characterizations of `twoSidedAmalgamation f J`**: equality and ring isomorphism `PaperLib.RingHom.twoSidedAmalgamationPullbackEquiv` with the pullback of `(mkRingHom J).comp f` and `mkRingHom J` over `B ⧸ J`, the second pullback isomorphism `PaperLib.RingHom.twoSidedAmalgamationRangePullbackEquiv` over `A ⧸ J.comap f`, and the corresponding universal property `PaperLib.RingHom.twoSidedAmalgamation_universal`.
3. **Pullback and universal property of `biAmalgamation f g J J'`**: under `hI : J.comap f.toNonUnitalRingHom = J'.comap g.toNonUnitalRingHom`, the canonical ring isomorphism `PaperLib.RingHom.biAmalgamationPullbackEquiv` identifying `biAmalgamation f g J J'` with `(amalgamatedRangeQuotientHom f J).pullback` of the quotient-aligned map `(TwoSidedIdeal.quotEquivOfEq hI.symm).toRingHom.comp (amalgamatedRangeQuotientHom g J')`, together with `PaperLib.RingHom.biAmalgamationLift` and `PaperLib.RingHom.biAmalgamation_universal`.
4. **Noncommutative matrix and upper-triangular witnesses**: concrete positive and sharpness witnesses over `ZMod 2`, `Matrix (Fin 2) (Fin 2) (ZMod 2)`, `2 × 2` upper-triangular matrices over `ZMod 2`, and `Matrix (Fin 2) (Fin 2) (ZMod 4)`.

**Main definitions**

- `PaperLib.RingHom.amalgamatedRangeQuotientHom`, `PaperLib.RingHom.amalgamatedRangeQuotientEquiv`.
- `PaperLib.RingHom.twoSidedAmalgamationPullbackEquiv`, `PaperLib.RingHom.twoSidedAmalgamationLift`, `PaperLib.RingHom.twoSidedAmalgamationRangePullbackEquiv`.
- `PaperLib.RingHom.biAmalgamationPullbackEquiv`, `PaperLib.RingHom.biAmalgamationLift`.
- `PaperLib.RingHom.upperTriangularTwoZMod2`, `PaperLib.RingHom.upperTriZMod2RowZeroIdeal`, `PaperLib.RingHom.upperTriZMod2ColOneIdeal`, `PaperLib.RingHom.scalarMatrixZMod2`, `PaperLib.RingHom.scalarUpperTriZMod2`, `PaperLib.RingHom.modTwoMatrixIdeal`, `PaperLib.RingHom.modTwoMatrixMap`.

**Main results**

- `PaperLib.RingHom.amalgamatedRangeQuotientHom_surjective`, `PaperLib.RingHom.ker_amalgamatedRangeQuotientHom`.
- `PaperLib.RingHom.twoSidedAmalgamation_eq_pullback`, `PaperLib.RingHom.twoSidedAmalgamation_universal`, `PaperLib.RingHom.twoSidedAmalgamation_comm_sq`.
- `PaperLib.RingHom.biAmalgamation_comm_sq`, `PaperLib.RingHom.biAmalgamation_universal`.
- `PaperLib.RingHom.not_comm_amalgamation_scalarUpperTriZMod2_rowZero`, `PaperLib.RingHom.not_comm_biAmalgamation_matrixZMod2_upperTriZMod2`, `PaperLib.RingHom.not_comm_biAmalgamation_scalarUpperTriZMod2`, `PaperLib.RingHom.not_comm_biAmalgamation_modTwoMatrix`, `PaperLib.RingHom.ker_biAmalgamationFst_ne_zeroProd_when_comap_ne`.

**Literature-linked results**

- *theorem, exact match* — Pullback diagram realization and universal property over arbitrary associative unital rings. (3 declarations; D’Anna, Finocchiaro & Fontana 2009; Kabbaj, Louartiti & Tamekkante 2017)

**Sources**: [D’Anna, Finocchiaro & Fontana 2009](https://doi.org/10.1515/9783110213188.155), *Amalgamated algebras along an ideal*; [Kabbaj, Louartiti & Tamekkante 2017](https://doi.org/10.1216/jca-2017-9-1-65), *Bi-amalgamated algebras along ideals*


### Amalgamated Algebra Along an Ideal and Ring Duplication

`PaperLib.RingTheory.Localization.Amalgamation.Ring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/Amalgamation/Ring.lean) · 35 public theorems · 10 definitions · 511 lines

Given commutative rings `R₁` and `R₂`, a ring homomorphism `f : R₁ →+* R₂`, and an ideal `J : Ideal R₂`, the *amalgamated algebra* of `R₁` with `R₂` along `J` with respect to `f` (introduced by D'Anna, Finocchiaro, and Fontana) is the subring `R₁ ⋈^f J := {(r₁, r₂) ∈ R₁ × R₂ | r₂ - f r₁ ∈ J}` of the direct product `R₁ × R₂`. When `R₁ = R₂ = R` and `f = RingHom.id R`, this construction specializes to the *amalgamated duplication* `R ⋈ J` of `R` along `J`.

**Main definitions**

- `PaperLib.Ring.amalgamation`: the amalgamated subring `R₁ ⋈^f J ≤ R₁ × R₂`.
- `PaperLib.Ring.amalgamationMk`: canonical element constructor `(r₁, f r₁ + j)` in `R₁ ⋈^f J`.
- `PaperLib.Ring.amalgamationFstHom`: first-coordinate ring homomorphism `R₁ ⋈^f J →+* R₁`.
- `PaperLib.Ring.imagePlusIdeal`: the target subring `f(R₁) + J ≤ R₂`.
- `PaperLib.Ring.amalgamationSndHom`: second-coordinate ring homomorphism `R₁ ⋈^f J →+* f(R₁) + J`.
- `PaperLib.Ring.duplication`, `PaperLib.Ring.imagePlusIdealIdEquiv`: specialization to `f = RingHom.id R` and canonical ring isomorphism `PaperLib.Ring.imagePlusIdeal (RingHom.id R) J ≃+* R`.
- `PaperLib.Ideal.amalgamationLeft`, `PaperLib.Ideal.amalgamationRight`: pullback ideals along the first and second projection homomorphisms of `R₁ ⋈^f J`.
- `PaperLib.Ring.intZModSixAmalgamation`: concrete amalgamation `ℤ ⋈^π (2)` inside `ℤ × ZMod 6`.

**Main results**

- `PaperLib.Ring.exists_eq_of_mem_amalgamation`, `PaperLib.Ring.exists_eq_of_mem_imagePlusIdeal`: additive decompositions of `R₁ ⋈^f J` and `f(R₁) + J`.
- `PaperLib.Ring.amalgamationFstHom_surjective`, `PaperLib.Ring.ker_amalgamationFstHom`: surjectivity of the first projection and kernel `{0} × J`.
- `PaperLib.Ring.amalgamationSndHom_surjective`, `PaperLib.Ring.ker_amalgamationSndHom`: surjectivity of the second projection and kernel `f⁻¹(J) × {0}`.
- `PaperLib.Ring.intZModSixAmalgamation_ne_top`, `PaperLib.Ring.ker_amalgamationFstHom_intZModSix_ne_bot`, `PaperLib.Ring.ker_amalgamationSndHom_intZModSix_ne_bot`, `PaperLib.Ring.intSpanThreeDuplication_ne_top`, `PaperLib.Ring.imagePlusIdeal_intProdSpanTwo_ne_top`: concrete `ℤ` and `ZMod 6` witnesses of non-collapse and nontrivial projection kernels.

**Literature-linked results**

- *theorem, exact match* — Surjectivity of canonical amalgamation projections. (2 declarations; D’Anna, Finocchiaro & Fontana 2009)

**Sources**: [D’Anna, Finocchiaro & Fontana 2009](https://doi.org/10.1515/9783110213188.155), *Amalgamated algebras along an ideal*; [Lim & Oh 2013](https://doi.org/10.1016/j.jpaa.2013.11.003), *S-Noetherian properties on amalgamated algebras along an ideal*


### Localization Away from an Element, Maximal Ideals, and Polynomial Factors

`PaperLib.RingTheory.Localization.AwayMaximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/AwayMaximal.lean) · 15 public theorems · 4 definitions · 405 lines

This module establishes prime and maximal ideal correspondences under localization away from an element (`IsLocalization.Away`) over commutative rings with Artinian quotients, together with monic linear factor membership criteria for `X` in `R[X]` and ideal-power membership criteria, proved unconditionally under standard Lean axioms:

1. **Artinian-quotient maximality**: Every prime ideal containing an ideal with Artinian quotient is maximal (`PaperLib.Ideal.isMaximal_of_isPrime_of_le_of_isArtinianRing_quotient`, `PaperLib.Ideal.isMaximal_of_isPrime_of_mem_of_isArtinianRing_quotient`).
2. **Prime and maximal ideal correspondences for $S_0[1/x]$**: Contraction (`Ideal.comap`) and extension (`Ideal.map`) induce an order isomorphism `PaperLib.IsLocalization.Away.primeIdealOrderIso` between prime ideals of $R_p = S_0[1/x]$ and prime ideals of $S_0$ avoiding $x$, together with canonical maximal-ideal equivalences `PaperLib.IsLocalization.Away.maximalIdealOverElemEquiv`, `PaperLib.IsLocalization.Away.maximalIdealEquivOfMemJacobson`, and `PaperLib.IsLocalization.Away.maximalIdealEquivOfQuotientArtinian` when $S_0 / (p)$ is Artinian (note that when $S_0$ itself is Artinian, `IsLocalization.orderIsoOfMaximal` in Mathlib already applies via `[IsArtinianRing S₀]`).
3. **Monic polynomial factors and ideal powers**: Over any commutative ring $R$, a monic polynomial $f \in R[X]$ of degree $\ge 1$ generates an ideal containing $X$ if and only if $f = X$ (`PaperLib.Polynomial.X_mem_ideal_span_singleton_iff`, `PaperLib.Polynomial.X_notMem_ideal_span_singleton_iff`, and `PaperLib.Polynomial.X_notMem_span_X_sq_add_one`), together with square-ideal idempotence (`PaperLib.Ideal.span_eq_sq_of_subset_sq`) and ideal-power divisibility (`PaperLib.Ideal.pow_mem_pow_of_le`).

**Main definitions**

- `PaperLib.IsLocalization.Away.primeIdealOrderIso`: order isomorphism between prime ideals of $R_p = S_0[1/x]$ and prime ideals of $S_0$ avoiding $x$.
- `PaperLib.IsLocalization.Away.maximalIdealOverElemEquiv`: bijection between maximal ideals of $R_p = S_0[1/x]$ containing `algebraMap S₀ Rₚ p` and maximal ideals of $S_0$ containing $p$ and avoiding $x$, when $S_0 / (p)$ is Artinian.
- `PaperLib.IsLocalization.Away.maximalIdealEquivOfMemJacobson`, `PaperLib.IsLocalization.Away.maximalIdealEquivOfQuotientArtinian`: unconditional maximal-ideal bijections between $R_p$ and $S_0$ avoiding $x$ when $S_0 / (p)$ is Artinian and `algebraMap S₀ Rₚ p` lies in every maximal ideal of $R_p$.

**Main results**

- `PaperLib.Ideal.isMaximal_of_isPrime_of_le_of_isArtinianRing_quotient`, `PaperLib.Ideal.isMaximal_of_isPrime_of_mem_of_isArtinianRing_quotient`: maximality of prime ideals containing an ideal with Artinian quotient.
- `PaperLib.Polynomial.X_mem_ideal_span_singleton_iff`, `PaperLib.Polynomial.X_notMem_ideal_span_singleton_iff`, `PaperLib.Polynomial.X_notMem_span_X_sq_add_one`: monic ideal-membership criteria for $X$ in $R[X]$.
- `PaperLib.Ideal.span_eq_sq_of_subset_sq`, `PaperLib.Ideal.pow_mem_pow_of_le`: square-ideal idempotence and power divisibility into ideal powers.

**Sources**: Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Storrer's Theorem, Idempotent Stability, and the Baer Hull

`PaperLib.RingTheory.Localization.BaerHull` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/BaerHull.lean) · 18 public theorems · 13 definitions · 722 lines

This module develops Storrer's theorem for essential extensions into Utumi complete quotient rings, idempotent stability and total quotient rings of commutative Baer rings, and the Baer hull $B(A) = A[E(Q(A))] \le Q(A)$:

1. **Storrer's theorem (`CommRing.storrerHom`)**: every essential ring extension $A \hookrightarrow B$ of commutative rings induces a canonical injective ring homomorphism $Q(A) \hookrightarrow Q(B)$ compatible with $A \hookrightarrow Q(A)$ and $A \hookrightarrow B \hookrightarrow Q(B)$ (`CommRing.storrerHom_comp_algebraMap`, `CommRing.storrerHom_injective`). When $B$ is rationally complete, this yields an embedding $Q(A) \hookrightarrow B$ over $A$ (`CommRing.storrerHomToRationallyComplete`); when $A \hookrightarrow B$ is a reduced rational extension, it is an isomorphism $Q(A) \simeq+* Q(B)$ (`CommRing.completeQuotientEquivOfIsRationalExt`).
2. **Idempotent stability and total quotient rings of Baer rings**: if $A$ is a commutative Baer ring, every idempotent of $Q(A)$ already belongs to $A$ (`CommRing.IsBaer.exists_algebraMap_eq_of_isIdempotentElem_completeQuotient`), and its total quotient ring $T(A) = \mathrm{FractionRing}\; A$ is also a Baer ring (`CommRing.IsBaer.isBaer_fractionRing`). For any reduced commutative ring $A$, $Q(A) \simeq+* Q(T(A))$ (`CommRing.completeQuotientFractionRingEquiv`).
3. **The Baer hull (`CommRing.baerHull`)**: the subring $B(A) := A[E(Q(A))] \le Q(A)$ generated over $A$ by all idempotents of $Q(A)$ is a rational, essential, and integral extension of $A$ (`CommRing.baerHull.isRationalExt`, `CommRing.baerHull.isEssentialExt`, `CommRing.baerHull.isIntegral`) preserving von Neumann regularity (`CommRing.baerHull.isVonNeumannRegular`). When $A$ is reduced, $B(A)$ is a reduced Baer ring with $Q(A) \simeq+* Q(B(A))$ (`CommRing.baerHull.instIsReduced`, `CommRing.baerHull.instIsBaer`, `CommRing.completeQuotientBaerHullEquiv`). If $A$ is already Baer, $A \simeq+* B(A)$ (`CommRing.baerHullEquivSelfOfIsBaer`). More generally, any rational Baer extension $B$ of $A$ generated over $A$ by its idempotents is canonically $A$-isomorphic to $B(A)$ (`CommRing.baerHullEquivOfRationalAdjoinIdempotents`), instantiated on the non-domain parity ring witness `Subring.intProdParity` (`CommRing.baerHullIntProdParityEquiv`).

**Main declarations**

- `CommRing.storrerLiftLinearMap`, `CommRing.storrerLiftDenseHom`, `CommRing.storrerLiftDenseHom_ideal`, `CommRing.storrerLiftDenseHom_apply`, `CommRing.storrerHom`, `CommRing.storrerHom_comp_algebraMap`, `CommRing.storrerHom_injective`, `CommRing.storrerHomToRationallyComplete`, `CommRing.storrerHomToRationallyComplete_comp_algebraMap`, `CommRing.storrerHomToRationallyComplete_injective`, `CommRing.completeQuotientEquivOfIsRationalExt`, `CommRing.completeQuotientEquivOfIsRationalExt_apply`, `CommRing.completeQuotientEquivOfIsRationalExt_algebraMap`
- `CommRing.IsBaer.exists_algebraMap_eq_of_isIdempotentElem_completeQuotient`, `CommRing.IsBaer.isBaer_fractionRing`, `CommRing.completeQuotientFractionRingEquiv`
- `CommRing.baerHull`, `CommRing.baerHull_def`, `CommRing.toBaerHull`, `CommRing.baerHull.instAlgebra`, `CommRing.baerHull.coe_algebraMap`, `CommRing.baerHull.mem_of_isIdempotentElem`, `CommRing.baerHull.isRationalExt`, `CommRing.baerHull.isEssentialExt`, `CommRing.baerHull.isIntegral`, `CommRing.baerHull.isVonNeumannRegular`, `CommRing.baerHull.instIsReduced`, `CommRing.baerHull.instIsBaer`, `CommRing.completeQuotientBaerHullEquiv`, `CommRing.baerHullEquivSelfOfIsBaer`, `CommRing.baerHullEquivOfRationalAdjoinIdempotents`, `CommRing.baerHullIntProdParityEquiv`, `CommRing.baerHullSelfEquivRat`

**Sources**: [Storrer 1973](https://doi.org/10.1007/bf02566112), *Epimorphic extensions of non-commutative rings*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*; [Mewborn 1971](https://doi.org/10.1007/bf01111594), *Regular rings and Baer rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Borel Hyperplane Localization and Localized-Module Injectivity

`PaperLib.RingTheory.Localization.BorelHyperplane` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/BorelHyperplane.lean) · 59 public theorems · 6 definitions · 886 lines

This module develops the commutative-algebraic and module-localization foundations of Borel localization at maximal hyperplane subgroups of elementary abelian groups and tori:

1. **Proportionality of Linear Functionals and Dual Subspace Separation**: Scalar proportionality of linear functionals with nested kernels over a field (`LinearMap.exists_smul_eq_of_ker_le`, `LinearMap.ker_le_ker_iff_eq_of_ne_zero`), dual separation of points and arbitrary subspaces of a vector space (`Submodule.exists_dual_le_ker_and_apply_eq_one_of_notMem`, `Submodule.exists_dual_le_ker_and_not_le_ker_of_not_le`), and standard-basis detection on finite products (`LinearMap.exists_apply_finsupp_single_ne_zero`).
2. **Homogeneous Linear Forms and Principal Hyperplane Prime Ideals**: Decidability-free homogeneous linear polynomials `MvPolynomial.hyperplaneLinearForm` associated to linear functionals `(ι → R) →ₗ[R] R`, evaluation compatibility (`MvPolynomial.eval_hyperplaneLinearForm`), and primality of the principal hyperplane ideal `MvPolynomial.hyperplaneIdeal` over a field (`MvPolynomial.hyperplaneIdeal_isPrime`).
3. **Hyperplane Complements, Subspace Annihilator Ideals, and Associated Subgroup Families**: Prime-complement multiplicative submonoids (`MvPolynomial.hyperplaneComplSet`, `MvPolynomial.hyperplaneComplSubmonoid`), linear annihilator ideals of submodules (`MvPolynomial.subspaceAnnihilatorIdeal`), equality with the hyperplane ideal on kernels (`MvPolynomial.subspaceAnnihilatorIdeal_ker_eq_hyperplaneIdeal`), and the exact characterization and non-vacuity witnesses for the associated subgroup family (`MvPolynomial.associatedSubgroupFamily`, `MvPolynomial.mem_associatedSubgroupFamily_iff_not_le`, `MvPolynomial.ker_mem_associatedSubgroupFamily_iff_ne`, `MvPolynomial.exists_mem_associatedSubgroupFamily`, `MvPolynomial.exists_notMem_associatedSubgroupFamily`).
4. **Borel Localization Injectivity and Finite-Product Vanishing**: Injectivity criteria on `S`-torsion-free elements, global injectivity under `IsSMulRegular`, uniqueness and isomorphism comparison for `IsLocalizedModule.map`, finite-product vanishing for commutative `R`-algebra homomorphisms (`IsLocalizedModule.eq_zero_of_map_injective`, `IsLocalizedModule.injective_of_map_injective`, `IsLocalizedModule.prod_eq_zero_of_map_injective`, `IsLocalizedModule.prod_eq_zero_of_linearEquiv`), and concrete specializations to `MvPolynomial.hyperplaneComplSubmonoid` over `MvPolynomial ι F`.

**Main declarations**

- `LinearMap.exists_smul_eq_of_ker_le`, `LinearMap.ker_le_ker_iff_eq_of_ne_zero`: scalar proportionality and kernel equality for nonzero linear functionals over a field.
- `Submodule.exists_dual_le_ker_and_apply_eq_one_of_notMem`, `Submodule.exists_dual_le_ker_and_not_le_ker_of_not_le`: dual functionals separating a point or a subspace from a subspace in an arbitrary vector space over a field.
- `LinearMap.exists_apply_finsupp_single_ne_zero`: detection of nonzero linear functionals on `ι → R` via `Finsupp.single i 1` without decidable equality on `ι`.
- `MvPolynomial.hyperplaneLinearForm`, `MvPolynomial.hyperplaneIdeal`, `MvPolynomial.hyperplaneIdeal_isPrime`: homogeneous linear polynomials, principal hyperplane ideals, and their primality over a field.
- `MvPolynomial.hyperplaneComplSet`, `MvPolynomial.hyperplaneComplSubmonoid`, `MvPolynomial.subspaceAnnihilatorIdeal`, `MvPolynomial.associatedSubgroupFamily`: hyperplane complement submonoids, subspace annihilator ideals, and associated subgroup families.
- `IsLocalizedModule.exists_smul_eq_zero_of_map_injective`, `IsLocalizedModule.eq_zero_of_map_injective`, `IsLocalizedModule.injective_of_map_injective`, `IsLocalizedModule.map_eq_of_comm`, `IsLocalizedModule.map_bijective_of_linearEquiv`, `IsLocalizedModule.map_injective_of_linearEquiv`, `IsLocalizedModule.eq_zero_of_linearEquiv_of_map_eq_zero`, `IsLocalizedModule.injective_of_linearEquiv`, `IsLocalizedModule.prod_eq_zero_of_map_injective`, `IsLocalizedModule.prod_eq_zero_of_pullback_eq_zero`, `IsLocalizedModule.prod_eq_zero_of_linearEquiv`: general Borel localization injectivity and finite-product vanishing under `IsLocalizedModule`.
- `MvPolynomial.isSMulRegular_of_mem_hyperplaneComplSubmonoid`, `MvPolynomial.injective_of_hyperplaneComplSubmonoid_map_injective`, `MvPolynomial.prod_eq_zero_of_hyperplaneComplSubmonoid_map_injective`, `MvPolynomial.injective_mvPolynomial_of_hyperplaneComplSubmonoid_map_injective`, `MvPolynomial.prod_eq_zero_mvPolynomial_of_hyperplaneComplSubmonoid_map_injective`: hyperplane complement Borel localization injectivity and finite-product vanishing over `MvPolynomial ι F`.

**Sources**: [Hsiang 1975](https://doi.org/10.1007/978-3-642-66052-8), *Cohomology Theory of Topological Transformation Groups*; [Allday & Puppe 1993](https://doi.org/10.1017/cbo9780511526275), *Cohomological Methods in Transformation Groups*


### Central Submonoids, Left Ore Localizations, and Simultaneous Polynomial Lifting

`PaperLib.RingTheory.Localization.CentralOre` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/CentralOre.lean) · 55 public theorems · 13 definitions · 898 lines

Every multiplicative submonoid `S` contained in the center `Submonoid.center A` of a monoid `A` satisfies the left Ore condition constructively (`OreLocalization.oreSetOfLeCenter`), with Ore numerator `oreNum r s = r` and Ore denominator `oreDenom r s = s`. In particular, images of submonoids along `algebraMap` from a commutative base semiring, images of submonoids of `Subring.center A`, powers of central elements, and prime-ideal complements `Subring.centerPrimeComplSubmonoid m` inside `Subring.center A` canonically carry left `OreLocalization.OreSet` structures.

**Main declarations**

- `Submonoid.map_algebraMap_le_center`, `Submonoid.map_subringCenter_le_center`, `Submonoid.powers_le_center_of_mem_center`: central submonoid inclusion criteria via `Submonoid.center`.
- `Subring.centerPrimeComplSubmonoid`, `Subring.mem_centerPrimeComplSubmonoid_iff`, `Subring.powers_le_centerPrimeComplSubmonoid`, `Subring.centerPrimeComplSubmonoid_le_center`: the central prime-complement submonoid `Z(A) \ m ⊆ A`.
- `OreLocalization.oreSetOfLeCenter`, `OreLocalization.oreSetMapAlgebraMap`, `OreLocalization.oreSetMapSubringCenter`, `OreLocalization.oreSetPowersSubringCenter`, `OreLocalization.oreSetCenterPrimeComplSubmonoid`: canonical `OreLocalization.OreSet` structures on central submonoids.
- `OreLocalization.exists_polynomial_map_eq_C_mul`: common central denominator clearing for polynomials over a central Ore localization.
- `OreLocalization.submonoidLeRingHom`, `OreLocalization.submonoidLeRingHom_injective`, `OreLocalization.submonoidLePolyRingHom`, `OreLocalization.centerAwayToAtPrimeRingHom`, `OreLocalization.centerAwayToAtPrimeRingHom_injective`, `OreLocalization.centerAwayToAtPrimePolyRingHom`, `OreLocalization.exists_center_notMem_away_poly_eq_family`: Ore submonoid-inclusion homomorphisms, injectivity under left cancellativity, central factoring `A → A_s → A_m`, and simultaneous finite-family polynomial lifting.
- `Matrix.exists_mul_ne_comm_fin_two_int`, `Matrix.center_ne_top_fin_two_int`, `Matrix.mem_subringCenter_fin_two_int_iff`, `Matrix.intRingEquivSubringCenterFinTwo`, `Matrix.twoCenterIdealFinTwoInt`, `Matrix.threeCenterFinTwoInt`, `Matrix.threeCenterFinTwoInt_notMem_twoCenterIdeal`, `OreLocalization.nontrivial_powers_threeCenterFinTwoInt`, `OreLocalization.nontrivial_centerPrimeCompl_twoCenterIdealFinTwoInt`, `OreLocalization.exists_mul_ne_comm_powers_threeCenterFinTwoInt`, `OreLocalization.exists_mul_ne_comm_centerPrimeCompl_twoCenterIdealFinTwoInt`, `OreLocalization.centerAwayToAtPrimeRingHom_threeCenterFinTwoInt_injective`: concrete center isomorphism, nontriviality, noncommutativity, and injective away-to-prime factoring witnesses on `Matrix (Fin 2) (Fin 2) ℤ`.

**Sources**: [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*


### Utumi Complete Ring of Quotients

`PaperLib.RingTheory.Localization.CompleteQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/CompleteQuotient.lean) · 18 public theorems · 14 definitions · 1,111 lines

This module constructs Utumi's complete ring of quotients $Q(A)$ for any commutative ring $A$ from dense ideals (`Ideal.IsDenseIdeal`) and dense homomorphisms (`CommRing.DenseHom`), and establishes its fundamental ring-theoretic and extension-theoretic properties:

1. **Construction and ring structure (`CommRing.CompleteQuotient`)**: equivalence classes of dense homomorphisms $(I, f)$ modulo agreement on intersections form a commutative ring `CompleteQuotient A` equipped with a canonical `Algebra A (CompleteQuotient A)` structure (`CompleteQuotient.instCommRing`, `CompleteQuotient.instAlgebra`) and the evaluation identity `a • [p] = [f(a)]` for $a \in I$ (`CompleteQuotient.algebraMap_mul_mk_eq`).
2. **Rational extension, regularity, and Baer property**:
- $A \hookrightarrow Q(A)$ is always a rational extension (`CompleteQuotient.isRationalExt`);
- when $A$ is reduced, $Q(A)$ is reduced (`CompleteQuotient.instIsReduced`), von Neumann regular (`CompleteQuotient.isVonNeumannRegular`), and a Baer ring (`CompleteQuotient.instIsBaer`);
- any $A$-ring homomorphism $Q(A) \to+* B$ into a reduced rational extension $B$ of $A$ is surjective (`CompleteQuotient.surjective_of_isRationalExt`), and any ring homomorphism out of $Q(A)$ that is injective on $A$ is injective on $Q(A)$ (`CompleteQuotient.injective_of_comp_algebraMap_injective`).
3. **Rational completeness (`CommRing.IsRationallyComplete`)**: a reduced commutative ring $B$ is *rationally complete* if $B \to Q(B)$ is surjective (`IsRationallyComplete.equivCompleteQuotient`), and $Q(A)$ is always rationally complete (`CompleteQuotient.instIsRationallyComplete`).
4. **Total quotient ring embedding and concrete witnesses**: the canonical $A$-algebra embedding $T(A) = \mathrm{FractionRing}\; A \hookrightarrow Q(A)$ (`CommRing.fractionRingToCompleteQuotient`, `CommRing.fractionRingToCompleteQuotient_injective`), its bijectivity for integral domains (`CommRing.fractionRingEquivCompleteQuotient`), rational completeness of every field (`CommRing.isRationallyComplete_of_field`), the isomorphism $Q(\mathbb{Z}) \simeq+* \mathbb{Q}$ (`CommRing.completeQuotientIntEquivRat`), the non-domain witness $\mathbb{Q} \times \mathbb{Q}$ (`CommRing.isRationallyComplete_prod_rat`), and the negative witness $\neg \mathrm{IsRationallyComplete}(\mathbb{Z})$ (`CommRing.not_isRationallyComplete_int`).

**Main declarations**

- `CommRing.CompleteQuotient`, `CommRing.CompleteQuotient.mk`, `CommRing.CompleteQuotient.instCommRing`, `CommRing.CompleteQuotient.instAlgebra`, `CommRing.CompleteQuotient.algebraMap_mul_mk_eq`
- `CommRing.CompleteQuotient.isRationalExt`, `CommRing.CompleteQuotient.instIsReduced`, `CommRing.CompleteQuotient.isVonNeumannRegular`, `CommRing.CompleteQuotient.instIsBaer`, `CommRing.CompleteQuotient.surjective_of_isRationalExt`, `CommRing.CompleteQuotient.injective_of_comp_algebraMap_injective`
- `CommRing.IsRationallyComplete`, `CommRing.isRationallyComplete_iff`, `CommRing.IsRationallyComplete.equivCompleteQuotient`, `CommRing.CompleteQuotient.instIsRationallyComplete`
- `CommRing.fractionRingToCompleteQuotient`, `CommRing.fractionRingToCompleteQuotient_injective`, `CommRing.fractionRingEquivCompleteQuotient`
- `CommRing.isRationallyComplete_of_field`, `CommRing.isRationallyComplete_rat`, `CommRing.completeQuotientIntEquivRat`, `CommRing.isRationallyComplete_prod_rat`, `CommRing.not_isRationallyComplete_int`

**Sources**: [Utumi 1956](https://doi.org/10.18910/8001), *On quotient rings*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Dense Ideals, Dense Homomorphisms, and the Utumi Quotient Relation

`PaperLib.RingTheory.Localization.DenseIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/DenseIdeal.lean) · 34 public theorems · 10 definitions · 491 lines

This module develops dense ideals of commutative rings and the module of dense homomorphisms underlying Utumi's complete ring of quotients $Q(A)$:

1. **Dense ideals (`Ideal.IsDenseIdeal`)**: an ideal $I \le A$ is *dense* if its annihilator in $A$ is $\{0\}$ (`Ideal.isDenseIdeal_iff_annihilator_eq_bot`). Dense ideals contain $\top$, are upward closed, and are closed under finite intersections and ideal products. Principal ideals `Ideal.span {s}` are dense iff `s ∈ nonZeroDivisors A` (`Ideal.isDenseIdeal_span_singleton_iff`), and two $A$-linear maps `I →ₗ[A] A` agreeing on a dense subideal `K ≤ I` coincide (`Ideal.linearMap_eq_of_eq_on_dense`). Over a reduced ring, dense ideals coincide with essential ideals (`Ideal.isDenseIdeal_iff_eq_bot_of_inf_eq_bot`) and `I ⊔ Submodule.annihilator (I : Submodule A A)` is always dense (`Ideal.sup_annihilator_isDenseIdeal`). Pushforwards along essential extensions preserve density (`Ideal.IsDenseIdeal.map_of_isEssentialExt`), and `Ideal.span {(2, 2)}` in `ℤ × ℤ` provides a proper dense witness (`Ideal.span_two_two_prod_int_ne_top`, `Ideal.isDenseIdeal_span_two_two_prod_int`).
2. **Dense homomorphisms and the Utumi quotient relation (`CommRing.DenseHom`)**: pairs `(I, f)` with $I$ dense and $f : I \to_A A$, preimages `CommRing.densePreimage` preserving density (`CommRing.isDenseIdeal_densePreimage`), algebraic operations (`DenseHom.ofElem`, `DenseHom.neg`, `DenseHom.add`, `DenseHom.sub`, `DenseHom.mul`), and the equivalence relation `CommRing.denseHomRel` and `CommRing.denseHomSetoid` of agreement on intersections.

**Main declarations**

- `Ideal.IsDenseIdeal`, `Ideal.isDenseIdeal_def`, `Ideal.isDenseIdeal_iff`, `Ideal.isDenseIdeal_iff_annihilator_eq_bot`, `Ideal.isDenseIdeal_top`, `Ideal.IsDenseIdeal.mono`, `Ideal.IsDenseIdeal.inf`, `Ideal.IsDenseIdeal.mul`, `Ideal.isDenseIdeal_span_singleton_iff`, `Ideal.linearMap_eq_of_eq_on_dense`, `Ideal.isDenseIdeal_iff_eq_bot_of_inf_eq_bot`, `Ideal.sup_annihilator_isDenseIdeal`, `Ideal.IsDenseIdeal.map_of_isEssentialExt`
- `Ideal.span_two_two_prod_int_ne_top`, `Ideal.isDenseIdeal_span_two_two_prod_int`, `Ideal.not_isDenseIdeal_span_one_zero_prod_int`
- `CommRing.DenseHom`, `CommRing.densePreimage`, `CommRing.mem_densePreimage_iff`, `CommRing.densePreimage_le`, `CommRing.isDenseIdeal_densePreimage`, `CommRing.DenseHom.ofElem`, `CommRing.DenseHom.neg`, `CommRing.DenseHom.add`, `CommRing.DenseHom.sub`, `CommRing.DenseHom.mul`, `CommRing.denseHomRel`, `CommRing.denseHomRel_def`, `CommRing.denseHomRel_iff`, `CommRing.denseHomRel_iff_exists_dense`, `CommRing.denseHomRel_refl`, `CommRing.denseHomRel_symm`, `CommRing.denseHomRel_trans`, `CommRing.denseHomSetoid`

**Sources**: [Utumi 1956](https://doi.org/10.18910/8001), *On quotient rings*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Invertible Integers in Endomorphism Rings and Reduced Scaling Multipliers

`PaperLib.RingTheory.Localization.InvertibleInt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/InvertibleInt.lean) · 68 public theorems · 4 definitions · 706 lines

Flags: 2 formalization caveats

This module develops invertible integers in endomorphism rings of additive commutative groups (`AddCommGroup.IsInvertibleInt`), the scalar-multiplication additive automorphism (`AddCommGroup.IsInvertibleInt.zsmulAddEquiv`), the prime-factor characterization of invertibility (`AddCommGroup.isInvertibleInt_natCast_iff_primeFactors`), invertibility criteria over localizations of $\mathbb{Z}$, reduced scaling multipliers (`Int.scaleMultiplierLeft`, `Int.scaleMultiplierRight`), and maximal-prime-power (`Nat.divMaxPow`) and $2$-adic factorizations of scalar-multiplication automorphisms.

**Main declarations**

- `AddCommGroup.IsInvertibleInt`, `AddCommGroup.IsInvertibleInt.zsmulAddEquiv`: unit condition for $(m : \mathrm{End}_{\mathbb{Z}}(A))$ and the induced automorphism $a \mapsto m \bullet a$.
- `AddCommGroup.isInvertibleInt_natCast_iff_primeFactors`: prime-factor criterion for invertibility.
- `Ideal.isPrime_span_natCast_of_prime`, `AddCommGroup.isInvertibleInt_ring_iff`, `AddCommGroup.isInvertibleInt_localizationAtPrime_iff`, `AddCommGroup.not_isInvertibleInt_of_isLocalizationAtPrime`: ring and $\mathbb{Z}_{(p)}$ criteria.
- `Int.scaleMultiplierLeft`, `Int.scaleMultiplierRight`: reduced scaling multipliers $a = |\chi'| / \gcd(|\chi|, |\chi'|)$ and $b = |\chi| / \gcd(|\chi|, |\chi'|)$ and their invertibility when $p$-adic valuations agree at non-invertible primes.
- `Nat.divMaxPow_pos`, `Nat.divMaxPow_dvd`, `Nat.odd_divMaxPow_two`, `Int.odd_natCast_divMaxPow_two`, `AddCommGroup.isInvertibleInt_divMaxPow`, `AddCommGroup.isInvertibleInt_pow_padicValNat`, `AddCommGroup.zsmulAddEquiv_pow_padicValNat_trans_divMaxPow`, `AddCommGroup.zsmulAddEquiv_two_pow_padicValNat_trans_divMaxPow`: maximal-prime-power and $2$-adic factorizations via `Nat.divMaxPow`.

**Sources**: Bourbaki 1989, *Commutative algebra. Chapters 1--7*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*


### Continuous and Quasi-Continuous Modules and the Mohamed–Müller Theorem

`PaperLib.RingTheory.Localization.MaximalQuotient.ContinuousModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/MaximalQuotient/ContinuousModule.lean) · 29 public theorems · 5 definitions · 945 lines

This module develops Mohamed and Müller's hierarchy of generalizations of injectivity for modules over an arbitrary associative ring (or semiring where subtraction is not needed):

1. **Conditions $(C_2)$ and $(C_3)$, continuous modules, and quasi-continuous modules**:
- `Module.HasC2`: every submodule isomorphic to a direct summand is a direct summand;
- `Module.HasC3`: the sum of any two disjoint direct summands is a direct summand;
- `Module.IsContinuousModule`: extending (`CS`, condition $(C_1)$) together with $(C_2)$;
- `Module.IsQuasiContinuous`: extending (`CS`, condition $(C_1)$) together with $(C_3)$.
2. **Equivalence invariance, the implication hierarchy, and direct-summand permanence**:
- invariance of `Module.HasC2`, `Module.HasC3`, `Module.IsContinuousModule`, and `Module.IsQuasiContinuous` across `R`-linear equivalences;
- `Module.HasC2.hasC3` (`(C₂) → (C₃)` over a ring), yielding the strict hierarchy `Module.Injective → Module.IsQuasiInjective → Module.IsContinuousModule → Module.IsQuasiContinuous → Module.IsExtending`;
- inheritance of `Module.HasC2`, `Module.HasC3`, `Module.IsContinuousModule`, and `Module.IsQuasiContinuous` by direct summands (`IsCompl`).
3. **Mohamed–Müller's idempotent-invariance characterization**: `Module.isQuasiContinuous_iff_forall_isIdempotentElem_mapsTo` proves that for any injective envelope `f : M →ₗ[R] E`, `M` is quasi-continuous if and only if `LinearMap.range f` is invariant under every idempotent endomorphism `e : Module.End R E` (contrasting with the Johnson–Wong characterization of quasi-injective modules via invariance under *all* endomorphisms of `E`).
4. **Concrete separating witnesses over `ℤ`**:
- `ZMod 4` is continuous over `ℤ` (`Module.isContinuousModule_int_zmod_four`) without being injective;
- `ℤ` is quasi-continuous (`Module.isQuasiContinuous_int_int`) but not continuous (`Module.not_isContinuousModule_int_int`);
- `ℤ × ℤ` fails $(C_3)$ (`Module.not_hasC3_int_prod_int`) and hence is not quasi-continuous (`Module.not_isQuasiContinuous_int_prod_int`);
- the countable-rank free `ℤ`-module `ℕ →₀ ℤ` is not extending (`Module.not_isExtending_finsupp_nat_int`).

**Main declarations**

- `Module.HasC2`, `Module.HasC3`, `Module.IsContinuousModule`, `Module.IsQuasiContinuous`.
- `LinearEquiv.hasC2_iff`, `LinearEquiv.hasC3_iff`, `LinearEquiv.isContinuousModule_iff`, `LinearEquiv.isQuasiContinuous_iff`.
- `Module.HasC2.hasC3`, `Module.IsContinuousModule.instIsQuasiContinuous`, `Module.IsQuasiInjective.instIsContinuousModule`, `Module.Injective.instIsContinuousModule`, `Module.Injective.instIsQuasiContinuous`.
- `Module.HasC2.of_isCompl`, `Module.HasC3.of_isCompl`, `Module.IsContinuousModule.of_isCompl`, `Module.IsQuasiContinuous.of_isCompl`.
- `Module.isQuasiContinuous_iff_forall_isIdempotentElem_mapsTo`.
- `Module.isContinuousModule_int_zmod_four`, `Module.isQuasiContinuous_int_int`, `Module.not_hasC2_int_int`, `Module.not_isContinuousModule_int_int`, `Module.not_hasC3_int_prod_int`, `Module.not_isQuasiContinuous_int_prod_int`, `Module.not_isExtending_finsupp_nat_int`.

**Sources**: [Mohamed & Müller 1990](https://doi.org/10.1017/cbo9780511600692), *Continuous and Discrete Modules*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Hereditary Nonsingularity, Injective Quotients, and Osofsky's Hereditary Self-Injective Theorem

`PaperLib.RingTheory.Localization.MaximalQuotient.Osofsky` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/MaximalQuotient/Osofsky.lean) · 13 public theorems · 2 definitions · 849 lines

This module establishes left nonsingularity of left semihereditary, left hereditary, and von Neumann regular rings, characterizes left hereditary rings via injectivity of quotients of injective left modules, and proves Osofsky's theorem that every left hereditary left self-injective ring is semisimple.

**Main declarations**

- `Ring.IsSemihereditary.isLeftNonsingular`, `Ring.IsHereditary.isLeftNonsingular`, `Ring.IsVonNeumannRegular.isSemihereditary`, `Ring.IsVonNeumannRegular.isLeftNonsingular`: left nonsingularity of left semihereditary, left hereditary, and von Neumann regular rings.
- `Ring.IsHereditary.injective_quotient`, `Ring.isHereditary_iff_forall_injective_quotient`: universe-polymorphic injectivity of quotients of injective modules over left hereditary rings, and the equivalence characterizing `Ring.IsHereditary`.
- `Ring.IsHereditary.isVonNeumannRegular_of_isLeftSelfInjective`, `Ring.not_exists_isOrthogonalIdempotentSeq_of_isLeftSelfInjective_of_isHereditary`, `Ring.isSemisimpleRing_of_isVonNeumannRegular_of_isLeftSelfInjective_of_isHereditary`, `Ring.isSemisimpleRing_of_isLeftSelfInjective_of_isHereditary`: Osofsky's hereditary self-injective theorem.
- `Ring.not_isHereditary_nat_arrow_rat`, `Ring.isVonNeumannRegular_nat_arrow_rat_and_not_isHereditary`, `Ring.isHereditary_int_and_not_isLeftSelfInjective`, `Ring.isSelfInjective_zmod_four_and_not_isHereditary`: non-hereditariness of `ℕ → ℚ` and concrete nontrivial separation witnesses for Osofsky's theorem.

**Sources**: [Osofsky 1964](https://doi.org/10.2140/pjm.1964.14.645), *Rings all of whose finitely generated modules are injective*; [Osofsky 1968](https://doi.org/10.1090/s0002-9939-1968-0231857-7), *Noninjective Cyclic Modules*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*


### Polyform Modules, Rational-Hull Permanence, and Utumi's Endomorphism Theorem

`PaperLib.RingTheory.Localization.MaximalQuotient.Polyform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/MaximalQuotient/Polyform.lean) · 35 public theorems · 4 definitions · 807 lines

This module develops Zelmanowitz's polyform modules, permanence of extending, quasi-continuous, quasi-injective, and polyform properties under passage to the canonical rational hull $\widetilde{E}(M)$, endomorphism-ring isomorphism criteria between $\mathrm{End}_A(M)$ and $\mathrm{End}_A(\widetilde{E}(M))$, and Utumi's endomorphism theorem proving that the endomorphism ring of any polyform quasi-injective left $A$-module is von Neumann regular and right self-injective.

**Main declarations**

- `Module.IsPolyform`, `Module.isPolyform_def`, `Module.isPolyform_iff`, `Submodule.isDenseSubmodule_iff_isEssential`, `Module.IsPolyform.of_linearEquiv`, `LinearEquiv.isPolyform_iff`, `Module.End.eq_zero_of_isEssential_ker`, `Module.IsPolyform.of_injective`, `Submodule.instIsPolyform`, `Module.isPolyform_iff_forall_ker_isEssential_eq_zero`, `Module.IsNonsingular.isPolyform`.
- `Module.IsExtending.rationalHull`, `Module.IsQuasiContinuous.rationalHull`, `Module.IsQuasiInjective.rationalHull`, `Module.IsPolyform.rationalHull`, `Module.isPolyform_rationalHull_iff`, `Module.IsQuasiInjective.of_isPolyform_of_isRationallyComplete`, `Module.isPolyform_iff_rationalHull`, `Module.endToRationalHull_bijective_of_isQuasiInjective`, `Module.endRingEquivRationalHullOfIsQuasiInjective`, `Module.isQuasiInjective_iff_bijective_endToRationalHull_of_isPolyform`.
- `Module.isVonNeumannRegular_end_of_isPolyform_of_isQuasiInjective`, `Module.isRightSelfInjective_end_of_isPolyform_of_isQuasiInjective`, `Module.injective_op_end_of_isPolyform_of_isQuasiInjective`, `Module.isVonNeumannRegular_end_rationalHull_of_isPolyform`, `Module.isRightSelfInjective_end_rationalHull_of_isPolyform`.
- `Module.isPolyform_int_int`, `Module.isPolyform_int_rat`, `Module.isPolyform_int_zmod`, `Module.not_isNonsingular_int_zmod`, `Module.not_isPolyform_int_zmod_four`, `Module.not_isVonNeumannRegular_end_int_zmod_four`, `Module.not_isVonNeumannRegular_end_int_int`, `Module.not_isRightSelfInjective_end_int_int`.

**Sources**: [Zelmanowitz 1986](https://doi.org/10.1080/00927878608823357), *Representation of rings with faithful polyform modules*; [Utumi 1956](https://doi.org/10.18910/8001), *On quotient rings*; [Mohamed & Müller 1990](https://doi.org/10.1017/cbo9780511600692), *Continuous and Discrete Modules*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*


### Right Rings of Quotients and the Utumi–Lambek Maximal Quotient Ring

`PaperLib.RingTheory.Localization.MaximalQuotient.QuotientRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/MaximalQuotient/QuotientRing.lean) · 53 public theorems · 18 definitions · 1,468 lines

This module develops the general theory of right rings of quotients and the Utumi–Lambek maximal right ring of quotients $Q_{\max}^r(R)$ of an associative unital ring $R$:

1. **Right rings of quotients**:
- `RingHom.IsRightQuotientRing` and `Subring.IsRightQuotientRing`: unital embeddings $\iota : R \hookrightarrow H$ whose range is a dense right $R$-submodule of $H_R$, with identity, composition (`RingHom.IsRightQuotientRing.comp`), and essential injectivity (`RingHom.IsRightQuotientRing.injective_of_comp`);
- `RingHom.rightModule` (as a `def`, avoiding noncommutative centrality restrictions and instance diamonds), `RingHom.rightRangeSubmodule`, and `RingHom.isRightQuotientRing_iff_isDenseSubmodule`.
2. **Maximal right ring of quotients and Lambek's ring structure on $\widetilde{E}(R_R)$**:
- `RingHom.IsMaximalRightQuotientRing` and `RingHom.IsMaximalRightQuotientRing.unique_ringEquiv`: universal embeddings and uniqueness up to unique $R$-ring isomorphism;
- `Ring.MaximalRightQuotient` ($:= \widetilde{E}(R_R)$), Lambek's ring instance transported from $\mathrm{End}_R(\widetilde{E}(R_R))$ along evaluation at $1_Q$ while sharing the underlying `AddCommGroup` and `Module Rᵐᵒᵖ` structures, `Ring.maximalRightQuotientRingEquivEnd`, `Ring.toMaximalRightQuotient`, and `Ring.toMaximalRightQuotient_isMaximalRightQuotientRing`;
- `RingHom.isMaximalRightQuotientRing_iff_isRationallyComplete` and `RingHom.isMaximalRightQuotientRing_iff_isRationallyComplete_rightModule`: universal characterization via rational completeness across arbitrary universes;
- nonsingular and commutative specializations: `Ring.maximalRightQuotientRingEquivEndInjectiveHull`, `Ring.isVonNeumannRegular_maximalRightQuotient_of_isNonsingular`, `Ring.isRightSelfInjective_maximalRightQuotient_of_isNonsingular`, `Ring.mul_comm_maximalRightQuotient`, and `Ring.instCommRingMaximalRightQuotient`.
3. **Endomorphism rigidity, permanence, Utumi's Matrix Ring Theorem, and witnesses**:
- `RingHom.map_op_smul_of_relDense`, `RingHom.endRingEquivOfRelDense`, and `RingHom.endRingEquivOfIsRelDense`: rigidity $\mathrm{End}_H(M_H) \simeq \mathrm{End}_R(M_R)$ from relative density;
- `IsPrimeRing.of_isRightQuotientRing`, `IsSemiprimeRing.of_isRightQuotientRing`, and `IsSimpleRing.of_isRightQuotientRing`, plus `Ring.MaximalRightQuotient` corollaries and the $2 \times 2$ upper-triangular matrix counterexample over `ℚ` showing converses fail;
- `RingHom.IsRightQuotientRing.matrixMap`, `Ring.toMaximalRightQuotient_mapMatrix_isMaximalRightQuotientRing`, and `Ring.maximalRightQuotientMatrixEquiv`: Utumi's matrix ring theorem $Q_{\max}^r(\mathrm{Mat}_n(R)) \simeq \mathrm{Mat}_n(Q_{\max}^r(R))$, plus the concrete identification `Ring.maximalRightQuotientIntEquivRat : Ring.MaximalRightQuotient ℤ ≃+* ℚ`.

**Main declarations**

- `RingHom.IsRightQuotientRing`, `RingHom.rightModule`, `RingHom.rightRangeSubmodule`, `RingHom.isRightQuotientRing_iff_isDenseSubmodule`, `Subring.IsRightQuotientRing`.
- `RingHom.IsMaximalRightQuotientRing`, `RingHom.IsMaximalRightQuotientRing.unique_ringEquiv`, `Ring.MaximalRightQuotient`, `Ring.maximalRightQuotientRingEquivEnd`, `Ring.toMaximalRightQuotient`, `Ring.toMaximalRightQuotient_isMaximalRightQuotientRing`, `RingHom.isMaximalRightQuotientRing_iff_isRationallyComplete`.
- `Ring.maximalRightQuotientRingEquivEndInjectiveHull`, `Ring.isVonNeumannRegular_maximalRightQuotient_of_isNonsingular`, `Ring.isRightSelfInjective_maximalRightQuotient_of_isNonsingular`, `Ring.instCommRingMaximalRightQuotient`.
- `RingHom.endRingEquivOfRelDense`, `RingHom.endRingEquivOfIsRelDense`, `IsPrimeRing.of_isRightQuotientRing`, `IsSemiprimeRing.of_isRightQuotientRing`, `IsSimpleRing.of_isRightQuotientRing`.
- `RingHom.IsRightQuotientRing.matrixMap`, `Ring.toMaximalRightQuotient_mapMatrix_isMaximalRightQuotientRing`, `Ring.maximalRightQuotientMatrixEquiv`, `Ring.maximalRightQuotientIntEquivRat`, `Ring.upperTriangularMatrixSubring_isRightQuotientRing`, `Ring.not_isSemiprimeRing_upperTriangularMatrixSubring`.

**Sources**: [Utumi 1956](https://doi.org/10.18910/8001), *On quotient rings*; [Findlay & Lambek 1958](https://doi.org/10.4153/cmb-1958-009-3), *A Generalized Ring of Quotients I*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Dense Left Ideals, Lambek-Dense Extensions, Lambek Divisibility, and Lambek's Torsion Theory

`PaperLib.RingTheory.Localization.MaximalQuotient.Rational` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/MaximalQuotient/Rational.lean) · 64 public theorems · 7 definitions · 1,124 lines

This module develops Utumi's dense left ideals (reusing `Ideal.IsDense` from `PaperLib.RingTheory.TwoSidedIdeal.MaxLeftQuotient`), **Lambek-dense submodules** (`Submodule.IsLambekDense`, i.e., `\mathcal{T}_L(R)`-density, or Findlay--Lambek rationality relative to `{}_R R`, equivalently `M ⧸ N ∈ \mathcal{T}_L(R)` or `Hom_R(M ⧸ N, E(R)) = 0`), **Lambek-dense monomorphisms** (`LinearMap.IsLambekDenseMono`, universe-polymorphic across independent domain and codomain universes), **Lambek-divisible modules** (`Module.IsLambekDivisible`, i.e., `\mathcal{T}_L(R)`-injective modules, equivalently `E(M) ⧸ M ∈ \mathcal{F}_L(R)`), and Lambek's maximal hereditary torsion pair `(\mathcal{T}_L(R), \mathcal{F}_L(R))` cogenerated by an injective envelope `I({}_R R)` over an arbitrary associative unital ring `R` (without commutativity assumptions).

**Main declarations**

- `Ideal.isDense_iff_swap`, `Ideal.IsDense.isEssential`, `Ideal.isDense_inf_iff`, `Ideal.IsDense.colon_singleton`: essentiality, intersection, and colon-ideal properties for dense left ideals `Ideal.IsDense` of `R`.
- `Submodule.IsLambekDense`, `Submodule.isLambekDense_def`, `Submodule.isLambekDense_iff`, `Submodule.isLambekDense_top`, `Ideal.isDense_iff_isLambekDense`, `Submodule.isLambekDense_iff_forall_colon_isDense`, `Submodule.IsLambekDense.mono`, `Submodule.IsLambekDense.inf`, `Submodule.isLambekDense_inf_iff`, `Submodule.IsLambekDense.comap`, `LinearMap.IsLambekDenseMono`, `LinearMap.isLambekDenseMono_def`, `LinearMap.isLambekDenseMono_iff`, `LinearMap.IsLambekDenseMono.injective`, `LinearMap.IsLambekDenseMono.isLambekDense_range`, `LinearMap.isLambekDenseMono_id`, `Submodule.isLambekDenseMono_subtype_iff`: Lambek-dense submodules, colon-ideal characterization, permanence properties, and Lambek-dense monomorphisms across independent universes.
- `Module.IsLambekDivisible`, `Module.isLambekDivisible_def`, `Module.isLambekDivisible_iff`, `Module.Baer.isLambekDivisible`, `Module.Injective.isLambekDivisible`, `LinearEquiv.isLambekDivisible`, `LinearEquiv.isLambekDivisible_iff`, `Module.isLambekDivisible_iff_forall_submodule`: Lambek-divisible (`\mathcal{T}_L(R)`-injective) left `R`-modules, injectivity and isomorphism permanence, and equivalence with extending homomorphisms from Lambek-dense submodules.
- `Module.IsLambekTorsion`, `Module.isLambekTorsion_def`, `Module.isLambekTorsion_iff`, `Module.isLambekTorsion_iff_of_isInjectiveEnvelope`, `Module.IsLambekTorsion.of_injective`, `Module.IsLambekTorsion.of_surjective`, `LinearEquiv.isLambekTorsion_iff`, `Submodule.isLambekDense_iff_isLambekTorsion_quotient`, `Ideal.isDense_iff_isLambekTorsion_quotient`, `Module.isLambekTorsion_iff_isLambekDense_bot`, `Module.isLambekTorsion_iff_forall_colon_isDense`, `Module.lambekTorsionSubmodule`, `Module.mem_lambekTorsionSubmodule_iff`, `Module.isLambekTorsion_lambekTorsionSubmodule`, `Module.lambekTorsionSubmodule_eq_iInf_ker`, `Module.IsLambekTorsion.of_submodule_and_quotient`, `LinearMap.IsLambekDenseMono.comp`: Lambek torsion predicate cogenerated by injective envelopes of `R`, envelope independence, quotient characterizations of Lambek-dense submodules and dense left ideals, the Lambek torsion submodule, and composition of Lambek-dense monomorphisms.
- `ModuleCat.lambekTorsionClass`, `ModuleCat.lambekTorsionFreeClass`, `ModuleCat.isDicksonTorsionPair_lambek`, `ModuleCat.isHereditaryTorsionPair_lambek`, `ModuleCat.lambekTorsionFreeClass_self`, `ModuleCat.le_lambekTorsionClass_of_isHereditaryTorsionPair`, `ModuleCat.lambekTorsionFreeClass_le_of_isHereditaryTorsionPair`, `ModuleCat.lambekTorsionFreeClass_of_isEssential`, `Submodule.IsLambekDense.isEssential_of_lambekTorsionFree`, `Submodule.IsLambekDense.exists_smul_mem_and_smul_ne_zero`, `Module.isLambekDivisible_iff_lambekTorsionFreeClass_quotient`, `Module.IsLambekDivisible.existsUnique_of_lambekTorsionFree`: Lambek's maximal hereditary torsion pair on `ModuleCat R`, essentiality and two-element rationality over Lambek torsion-free modules, and Lambek's divisibility criterion.
- `Ideal.isDense_span_two_int`, `Ideal.isEssential_span_two_zmod_four`, `Ideal.not_isDense_span_two_zmod_four`, `Module.isLambekDivisible_int_rat`, `Module.not_isLambekDivisible_int_self`, `Submodule.isLambekDense_bot_zmod_two`, `Submodule.not_isEssential_bot_zmod_two`, `Module.not_isLambekDivisible_int_zmod_two`: concrete positive and negative witnesses over `ℤ`, `ℚ`, `ZMod 2`, and `ZMod 4`.

**Sources**: [Findlay & Lambek 1958](https://doi.org/10.4153/cmb-1958-009-3), *A Generalized Ring of Quotients I*; [Utumi 1956](https://doi.org/10.18910/8001), *On quotient rings*; [Gabriel 1962](https://doi.org/10.24033/bsmf.1583), *Des catégories abéliennes*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Canonical Injective Hulls, Relative Density, Rational Hulls, and Rationally Complete Modules

`PaperLib.RingTheory.Localization.MaximalQuotient.RationalHull` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/MaximalQuotient/RationalHull.lean) · 96 public theorems · 17 definitions · 1,424 lines

This module develops canonical injective hulls, relative and absolute dense (rational) submodules, homological and direct-sum characterizations of density, envelope-parametric and canonical rational hulls, rationally complete modules, nonsingular rational-hull collapse, unique extension of module homomorphisms from dense submodules, canonical endomorphism-ring embeddings into the rational hull, and concrete arithmetic witnesses over `ℤ`, `ℚ`, and `ZMod p`.

**Main declarations**

- `Module.InjectiveHull`, `Module.injectiveHullEmbed`, `Module.isInjectiveEnvelope_injectiveHullEmbed`, `Module.injectiveHullEquivOfIsInjectiveEnvelope`: canonical injective hull $E(M)$ and comparison equivalences to arbitrary injective envelopes.
- `Submodule.IsRelDense`, `Submodule.IsDenseSubmodule`, `Submodule.dfinsuppSubmodule`: $K$-dense submodules $N \le^{\mathrm{den}}_K M$ and dense submodules $N \le^{\mathrm{den}} M$, lattice permanence, essentiality, transitivity (`Submodule.isDenseSubmodule_iff_of_le`), homological characterizations (`Submodule.isRelDense_iff_forall_subsingleton_quotient_hom`, `Submodule.isRelDense_iff_subsingleton_quotient_hom`, `Submodule.isRelDense_iff_forall_ker_hom_eq_zero`), and direct-sum characterizations (`Submodule.isRelDense_dfinsupp_iff`, `Submodule.isDenseSubmodule_dfinsuppSubmodule_iff`).
- `LinearMap.rationalHullSubmodule`, `Module.rationalHullSubmodule`, `Module.RationalHull`, `Module.rationalHullEmbed`, `Module.rationalHullToInjectiveHull`: envelope-parametric and canonical rational hulls $\widetilde{E}(M) \le E(M)$ with fixed-point, residual, relative-density, and maximal-dense characterizations.
- `Module.IsRationallyComplete`, `Module.Injective.instIsRationallyComplete`, `Module.instIsRationallyCompleteRationalHull`, `Module.isRationallyComplete_iff_rationalHullSubmodule_eq_range`, `Module.isRationallyComplete_iff_bijective_rationalHullEmbed`, `LinearMap.rationalHullSubmodule_eq_top_of_isNonsingular`, `Module.rationalHullEquivInjectiveHullOfIsNonsingular`: rationally complete modules and collapse $\widetilde{E}(M) \simeq E(M)$ for nonsingular modules.
- `Submodule.IsRelDense.existsUnique_extension_rationalHull`, `Submodule.IsRelDense.extensionRationalHull`, `Submodule.IsRelDense.existsUnique_extension_of_isRationallyComplete`, `Module.endToRationalHull`, `Module.endToRationalHull_injective`: unique extension from $K$-dense submodules into $\widetilde{E}(K)$ with dense image and injective ring embedding $\mathrm{End}_A(M) \hookrightarrow \mathrm{End}_A(\widetilde{E}(M))$.
- `Rat.isDenseSubmodule_range_intCast`, `Rat.instIsRationallyCompleteInt`, `Module.not_isRationallyComplete_int_self`, `ZMod.instIsRationallyCompleteInt`, `ZMod.not_injective_int`: arithmetic witnesses over $\mathbb{Z}$.

**Sources**: [Findlay & Lambek 1958](https://doi.org/10.4153/cmb-1958-009-3), *A Generalized Ring of Quotients I*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Utumi's Maximal Left Ring of Quotients, Johnson's Theorem, and Gabriel's Theorem

`PaperLib.RingTheory.Localization.MaximalQuotient.Utumi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/MaximalQuotient/Utumi.lean) · 71 public theorems · 24 definitions · 1,477 lines

This module constructs Utumi's maximal left ring of quotients `Ring.MaximalLeftQuotient R` (`Q^l_{\max}(R)`) over an arbitrary associative unital ring `R` (without commutativity assumptions) via Lambek's bicommutator construction on an injective envelope of the regular left `R`-module `R`, establishes its universal embedding and uniqueness properties among left rational ring extensions, and proves Johnson's and Gabriel's structure theorems characterizing when `Ring.MaximalLeftQuotient R` is von Neumann regular.

**Main declarations**

- `LinearMap.utumiSubmodule`, `IsInjectiveEnvelope.exists_end_apply_one_eq`, `IsInjectiveEnvelope.bicommutatorEvalLinearEquiv`, `IsInjectiveEnvelope.isLambekDenseMono_utumiInclusion`, `IsInjectiveEnvelope.isLambekDivisible_utumiSubmodule`: the Utumi rational hull submodule `{x : E | ∀ h : Module.End R E, h (i 1) = 0 → h x = 0}` inside an injective envelope `i : R →ₗ[R] E`, its evaluation `R`-linear isomorphism with `Module.End (Module.End R E) E`, its Lambek-dense inclusion from `R`, and its Lambek divisibility (`\mathcal{T}_L(R)`-injectivity).
- `Ring.MaximalLeftQuotient`, `Ring.toMaximalLeftQuotient`, `Ring.toMaximalLeftQuotientLinearMap`, `Ring.toMaximalLeftQuotient_injective`, `Ring.isLambekDenseMono_toMaximalLeftQuotientLinearMap`, `Ring.isEssential_range_toMaximalLeftQuotientLinearMap`, `ModuleCat.lambekTorsionFreeClass_maximalLeftQuotient`, `Ring.isLambekDivisible_maximalLeftQuotient`: Utumi's maximal left ring of quotients, its ring and `(R, R)`-bimodule structures, canonical Lambek-dense embedding, Lambek torsion-freeness, and Lambek divisibility.
- `RingHom.IsLeftRationalExtension`, `RingHom.existsUnique_maximalLeftQuotient_of_isLambekDenseMono`, `RingHom.IsLeftRationalExtension.existsUnique_linearMap`, `RingHom.IsLeftRationalExtension.existsUnique_ringHom`, `RingHom.IsLeftRationalExtension.injective_of_comp_eq`, `RingHom.IsLeftRationalExtension.extensionRingHom`, `RingHom.IsLeftRationalExtension.isLambekDivisible_iff_exists_ringEquiv`, `RingHom.IsLeftRationalExtension.ringEquivMaximalLeftQuotient`, `Ring.MaximalLeftQuotient.equivBicommutator`, `Ring.equivMaximalLeftQuotientOfInjective`, `Ring.maximalLeftQuotientIntEquivRat`: left rational ring extensions, universal embedding and uniqueness properties, envelope independence, self-injective collapse, and explicit evaluation `Ring.MaximalLeftQuotient ℤ ≃+* ℚ`.
- `Ring.isLeftNonsingular_iff_forall_isDense_of_isEssential`, `Ring.IsLeftNonsingular.isDense_iff_isEssential`, `Submodule.IsLambekDense.isEssential_of_isNonsingular`, `Ring.IsLeftNonsingular.isLambekDense_of_isEssential`, `Ring.IsLeftNonsingular.isLambekDense_iff_isEssential`: equivalence of dense and essential left ideals (and Lambek-dense and essential submodules) over left nonsingular rings.
- `Ring.isInjectiveEnvelope_toMaximalLeftQuotient`, `Ring.moduleInjective_maximalLeftQuotient`, `Ring.MaximalLeftQuotient.linearEquivOfIsInjectiveEnvelope`, `Ring.MaximalLeftQuotient.equivEndOp`, `Ring.MaximalLeftQuotient.end_apply_eq_mul_one`, `Ring.MaximalLeftQuotient.ringEquivOfIsInjectiveEnvelope`, `Ring.MaximalLeftQuotient.ring_eq_of_isInjectiveEnvelope`, `Module.IsNonsingular.isVonNeumannRegular_end`, `Ring.isVonNeumannRegular_maximalLeftQuotient`, `Ring.isLeftSelfInjective_maximalLeftQuotient`: Johnson's theorem for left nonsingular rings.
- `Ring.isVonNeumannRegular_maximalLeftQuotient_iff_isLeftNonsingular`: Gabriel's theorem characterizing von Neumann regularity of `Ring.MaximalLeftQuotient R` via left nonsingularity.

**Sources**: [Utumi 1956](https://doi.org/10.18910/8001), *On quotient rings*; [Johnson 1951](https://doi.org/10.1090/s0002-9939-1951-0045695-9), *The Extended Centralizer of a Ring Over a Module*; [Gabriel 1962](https://doi.org/10.24033/bsmf.1583), *Des catégories abéliennes*; [Sandomierski 1967](https://doi.org/10.1090/s0002-9947-1967-0214624-3), *Semisimple Maximal Quotient Rings*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Relative Integral Closure, Stein Factorization, Normalization, and Conductor

`PaperLib.RingTheory.Localization.Normalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/Normalization.lean) · 114 public theorems · 16 definitions · 909 lines

This module develops Stein factorization through relative integral closures together with the normalization, $\delta$-invariant, and conductor ideal of a commutative ring inside its total ring of fractions:

1. **Stein factorization and relative integral closure**: Every $R$-algebra homomorphism $\varphi : B \toₐ[R] A$ from an integral $R$-algebra $B$ factors uniquely through $\mathrm{integralClosure}(R, A)$ (`AlgHom.codRestrictIntegralClosure`, `AlgHom.codRestrictIntegralClosureEquiv`). We establish elementwise idempotence of integral closure, characterizations of `IsIntegrallyClosedIn` and `Algebra.IsIntegral` (`AlgEquiv.integralClosureOfIsIntegral`), and non-integrality of polynomial algebras over nontrivial base rings (`Polynomial.not_isIntegral_algebra`).
2. **Normalization and the $\delta$-invariant**: For a commutative ring $A$, we model $A$ and its normalization $\widetilde{A} = \mathrm{integralClosure}(A, \mathrm{FractionRing}\,A)$ as $A$-submodules of $\mathrm{FractionRing}\,A$ (`Ring.algebraRangeSubmodule`, `Ring.normalizationSubmodule`), form $\widetilde{A}/A$ (`Ring.NormalizationQuotient`), and define the $\mathbb{N}_\infty$-valued $\delta$-invariant `Ring.deltaInvariant`, proving the unconditional equivalence `Ring.deltaInvariant_eq_zero_iff_isIntegrallyClosed` and finite-length guarded `ENat.toNat` compatibility lemmas.
3. **Conductor ideal and multiplicity**: Bridging to `TauCeti.Algebra.conductor`, we define `Ring.conductorIdeal`, identify it with $\mathrm{Ann}_A(\widetilde{A}/A)$ and $(A :_A \widetilde{A})$, prove `Ring.conductorIdeal_eq_top_iff_isIntegrallyClosed`, identify `Ring.conductorSubmodule` with `Ring.conductorIdealNormalization`, and define `Ring.NormalizationConductorQuotient` and `Ring.conductorMultiplicity`, separated on $\mathbb{Z}$ and `TauCeti.NodeAlgebra ℚ 0`.

**Main declarations**

- `AlgHom.codRestrictIntegralClosure`, `AlgHom.codRestrictIntegralClosureEquiv`, `AlgEquiv.integralClosureOfIsIntegral`
- `Ring.algebraRangeSubmodule`, `Ring.normalizationSubmodule`, `Ring.NormalizationQuotient`, `Ring.mkNormalizationQuotient`, `Ring.normalizationSubmoduleQuotEquiv`
- `Ring.deltaInvariant`, `Ring.deltaInvariant_eq_zero_iff_isIntegrallyClosed`
- `Ring.conductorIdeal`, `Ring.conductorSubmodule`, `Ring.conductorSubmoduleAsIdeal`, `Ring.conductorIdealNormalization`, `Ring.NormalizationConductorQuotient`, `Ring.conductorMultiplicity`

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*


### Patching of `1 + I` and Principal Localizations and Power Partitions of Unity

`PaperLib.RingTheory.Localization.OneAdd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/OneAdd.lean) · 53 public theorems · 5 definitions · 781 lines

For an ideal `I` of a semiring `B`, `TauCeti.RingTheory.Ideal.OneAddLocalisation` defines the multiplicative submonoid `Ideal.oneAdd I` (`1 + I = {1 + a | a ∈ I}`). Over a commutative ring `R`, localizing at `Ideal.oneAdd I` places the extended ideal `I R_B` inside the Jacobson radical `Ring.jacobson R_B` while preserving congruences modulo powers `I ^ l`. Paired with the principal localization `Localization.Away s` away from an element `s : R`, every prime (in particular maximal) ideal `p` of `R` satisfies the Bak–Quillen denominator dichotomy `Submonoid.powers s ≤ p.primeCompl ∨ Ideal.oneAdd (Ideal.span {s}) ≤ p.primeCompl`, so `R_p` receives a canonical `R`-algebra homomorphism from either `R_s` or `R_{1 + sR}`. Together with comaximal power partitions of unity over the maximal spectrum of any commutative semiring, these constructions provide a general local-global patching toolkit.

**Main declarations**

- `Ring.isUnit_one_add_of_mem_jacobson`, `Ring.isUnit_of_sub_one_mem_jacobson`, `Ideal.zero_notMem_oneAdd_of_ne_top`: Jacobson radical shift units over arbitrary rings and properness of `Ideal.oneAdd I`.
- `IsLocalization.map_oneAdd_le_ringJacobson`, `IsLocalization.algebraMap_mem_ringJacobson_oneAdd`, `IsLocalization.algebraMap_mem_ringJacobson_oneAdd_span_singleton`, `IsLocalization.span_algebraMap_le_ringJacobson_oneAdd_span_singleton`: Jacobson radical containment in `1 + I` localizations.
- `Ideal.sub_mem_map_pow_of_sub_mem_pow`, `Ideal.map_span_singleton_pow`, `IsLocalization.algebraMap_sub_mem_map_pow`, `IsLocalization.map_span_singleton_pow`, `IsLocalization.algebraMap_sub_mem_span_singleton_pow`, `IsLocalization.isUnit_algebraMap_of_sub_one_mem_pow_oneAdd`: power-ideal congruence persistence and congruence units in `1 + I` localizations.
- `Ideal.powers_le_primeCompl_of_notMem`, `Ideal.oneAdd_le_primeCompl_of_le`, `Ideal.oneAdd_span_singleton_le_primeCompl_of_mem`, `Ideal.powers_le_primeCompl_or_oneAdd_le_primeCompl`, `Ideal.powers_le_primeCompl_or_oneAdd_le_primeCompl_of_isMaximal`: Bak–Quillen prime and maximal ideal denominator dichotomy.
- `IsLocalization.submonoidLeAlgHom`, `Localization.awayToAtPrimeRingHom`, `Localization.awayToAtPrimePolyRingHom`, `Localization.oneAddSpanToAtPrimeRingHom`, `Localization.oneAddSpanToAtPrimePolyRingHom`, `IsLocalization.atPrime_of_away_and_oneAddSpan`, `IsLocalization.atPrime_algHom_of_away_and_oneAddSpan`, `IsLocalization.atPrime_poly_of_away_and_oneAddSpan`, `Localization.atPrime_of_away_and_oneAddSpan`, `Localization.atPrime_algHom_of_away_and_oneAddSpan`, `Localization.atPrime_poly_of_away_and_oneAddSpan`: canonical submonoid-inclusion homomorphisms and abstract Bak–Quillen patching.
- `Ideal.span_eq_top_of_forall_isMaximal`, `Ideal.exists_fin_sum_mul_pow_eq_one_of_forall_isMaximal`, `Ideal.exists_fin_sum_mul_indexed_pow_eq_one_of_forall_isMaximal`: maximal-spectrum comaximal power partitions of unity.
- `Localization.nontrivial_oneAddSpan_two_int`, `Localization.algebraMap_two_mem_ringJacobson_oneAddSpan_int`, `Int.two_notMem_ringJacobson`: concrete nontriviality and Jacobson witnesses over `ℤ`.

**Sources**: [Quillen 1976](https://doi.org/10.1007/bf01390008), *Projective modules over polynomial rings*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Extended $p$-Adic Valuations and Cyclic Quotients of Prime Localizations of $\mathbb{Z}$

`PaperLib.RingTheory.Localization.PrimeInt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/PrimeInt.lean) · 72 public theorems · 6 definitions · 896 lines

This module establishes extended $p$-multiplicity (`emultiplicity`) and finite $p$-adic valuation (`padicValNat`) identities for greatest common divisors, characterizes units, divisibility, associatedness, and principal and two-generator ideal spans of integers in any localization $S$ of $\mathbb{Z}$ at a prime ideal $(p)$, and constructs the universal quotient ring homomorphism `IsLocalization.AtPrime.toZModPowRingHom` ($S \to \mathbb{Z}/p^k\mathbb{Z}$) together with canonical ring isomorphisms $S / (p^k)_S \simeq \mathbb{Z}/p^k\mathbb{Z}$, $S / (n)_S \simeq \mathbb{Z}/p^{v_p(n)}\mathbb{Z}$, $S / (z)_S \simeq \mathbb{Z}/p^{v_p(|z|)}\mathbb{Z}$, $S / (\gcd(d, g))_S \simeq \mathbb{Z}/p^{v_p(\gcd(d, g))}\mathbb{Z}$, and $S / (d, g)_S \simeq \mathbb{Z}/p^{v_p(\gcd(d, g))}\mathbb{Z}$. Formulating primary valuation criteria in `ℕ∞` via `emultiplicity` handles $0$ ($\mu_p(0) = \infty$) cleanly without junk-value collapse.

**Main declarations**

- `Ideal.span_singleton_eq_of_associated`, `Ideal.span_intCast_eq_span_natAbs`, `Ideal.span_intCast_pair_eq_span_gcd`: principal and two-generator ideal span identities.
- `Nat.emultiplicity_gcd`, `Int.emultiplicity_gcd`, `Nat.padicValNat_gcd`, `Int.padicValNat_gcd`: extended multiplicity and finite $p$-adic valuation formulas for greatest common divisors.
- `Ideal.instIsPrimeSpanNatCast`, `IsLocalization.AtPrime.isUnit_natCast_of_not_dvd`, `IsLocalization.AtPrime.isUnit_intCast_of_not_dvd`, `IsLocalization.AtPrime.isUnit_two_of_ne_two`, `IsLocalization.AtPrime.not_isUnit_prime_natCast`, `IsLocalization.AtPrime.not_isUnit_prime_intCast`: primality of $(p) \subset \mathbb{Z}$ and unit criteria in localizations of $\mathbb{Z}$ at $(p)$.
- `IsLocalization.AtPrime.span_natCast_eq_span_prime_pow_padicValNat`, `IsLocalization.AtPrime.span_intCast_eq_span_prime_pow_padicValNat`, `IsLocalization.AtPrime.prime_pow_dvd_intCast_iff`, `IsLocalization.AtPrime.intCast_dvd_intCast_iff_emultiplicity_le`, `IsLocalization.AtPrime.span_intCast_eq_iff_emultiplicity_eq`, `IsLocalization.AtPrime.associated_intCast_iff_emultiplicity_eq`: prime-power generators and unconditional `ℕ∞` characterizations of divisibility, ideal equality, and associatedness in $S$.
- `IsLocalization.AtPrime.toZModPowRingHom`, `IsLocalization.AtPrime.quotientSpanPrimePowEquivZMod`, `IsLocalization.AtPrime.quotientSpanNatEquivZMod`, `IsLocalization.AtPrime.quotientSpanIntEquivZMod`, `IsLocalization.AtPrime.quotientSpanGcdEquivZMod`, `IsLocalization.AtPrime.quotientSpanPairEquivZMod`: universal quotient ring homomorphisms and canonical ring isomorphisms onto cyclic prime-power rings.
- `Int.gcd_two_mul_eq_gcd_of_odd`, `Nat.padicValNat_two_mul_of_ne_two`, `Int.padicValNat_gcd_two_mul_of_ne_two`, `ZMod.eq_of_pow_addEquiv`, `ZMod.nonempty_pow_addEquiv_iff`: odd-prime GCD valuations and prime-power cyclic group rigidity.

**Sources**: Atiyah & Macdonald 1969, *Introduction to commutative algebra*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


### Localization of Quotient Tensors, Ideal Annihilators, and Cyclic Quotient Hom

`PaperLib.RingTheory.Localization.QuotientHom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/QuotientHom.lean) · 42 public theorems · 17 definitions · 846 lines

This module establishes localization commutation formulas for quotient tensor products, ideal-annihilator submodules, and cyclic-quotient `Hom` modules over commutative rings, together with an explicit counterexample over `ℕ → ZMod 2` demonstrating sharpness of finite generation of the ideal in the annihilator and `Hom` formulas. All results are proved under standard Lean axioms.

**Main definitions**

- `IsLocalizedModule.localizedQuotSMulEquiv`, `IsLocalizedModule.localizedQuotTensorEquiv`: unconditional `Rₛ`-linear equivalences for localized `M ⧸ (I • ⊤)` and `(R ⧸ I) ⊗[R] M`.
- `LocalizedModule.quotSMulEquiv`, `LocalizedModule.quotTensorEquiv`, `LocalizedModule.quotSMulEquivAtPrime`, `LocalizedModule.quotTensorEquivAtPrime`: canonical `LocalizedModule S` and prime-localization specializations.
- `IsLocalizedModule.localizedTorsionBySetEquiv`, `IsLocalizedModule.localizedQuotientHomEquiv`: `Rₛ`-linear equivalences for localized ideal-annihilator submodules and `(R ⧸ I) →ₗ[R] M` when `I.FG`.
- `LocalizedModule.torsionBySetEquiv`, `LocalizedModule.quotientHomEquiv`, `LocalizedModule.torsionBySetEquivAtPrime`, `LocalizedModule.quotientHomEquivAtPrime`: canonical `LocalizedModule S` and prime-localization specializations for finitely generated `I`.
- `Module.HomLocalizationCounterexample.SeqRing`, `Module.HomLocalizationCounterexample.finitelySupportedIdeal`, `Module.HomLocalizationCounterexample.eventuallyOneSubmonoid`: sequence-ring counterexample data.

**Main results**

- `Submodule.localized'_ideal_smul_top`: unconditional equality `(I • ⊤).localized' Rₛ S f = I.map (algebraMap R Rₛ) • ⊤`.
- `Submodule.localized'_torsionBySet_le`, `Submodule.localized'_torsionBySet_of_fg`: unconditional inclusion and finitely generated equality for localized ideal-annihilator submodules.
- `Module.HomLocalizationCounterexample.not_fg_finitelySupportedIdeal`, `Module.HomLocalizationCounterexample.torsionBySet_eq_bot`, `Module.HomLocalizationCounterexample.nontrivial_localization`, `Module.HomLocalizationCounterexample.map_finitelySupportedIdeal_eq_bot`, `Module.HomLocalizationCounterexample.subsingleton_localized_quotientHom`, `Module.HomLocalizationCounterexample.nontrivial_localizedRing_quotientHom`, `Module.HomLocalizationCounterexample.isEmpty_localized_quotientHom_linearEquiv`: sharpness of finite generation in the `Hom` localization formula.

**Sources**: Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Localization of Cyclic Quotients and Prime-Power Quotients

`PaperLib.RingTheory.Localization.QuotientPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/QuotientPower.lean) · 4 public theorems · 4 definitions · 309 lines

This module constructs canonical linear equivalences identifying the localization of a cyclic quotient ring `Λ ⧸ I` at any multiplicative submonoid `S : Submonoid Λ` with the quotient of the localized ring `Localization S` by the extended ideal `I.map (algebraMap Λ (Localization S))`, and specializes this equivalence to powers of a prime ideal `P` at `Localization.AtPrime P`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Localization.localizedModQuotientEquiv`: canonical `Localization S`-linear equivalence `LocalizedModule S (Λ ⧸ I) ≃ₗ[Localization S] (Localization S ⧸ I.map (algebraMap Λ (Localization S)))`.
- `PaperLib.Localization.localizedModQuotientPowEquivAtPrime`: prime-power specialization `LocalizedModule P.primeCompl (Λ ⧸ P ^ m) ≃ₗ[Localization.AtPrime P] (Localization.AtPrime P ⧸ IsLocalRing.maximalIdeal (Localization.AtPrime P) ^ m)`.

**Main results**

- `PaperLib.Localization.localizedModQuotientEquiv_mk`, `PaperLib.Localization.localizedModQuotientEquiv_symm_mk`: forward and inverse fraction formulas for `localizedModQuotientEquiv`.
- `PaperLib.Localization.localizedModQuotientPowEquivAtPrime_mk`, `PaperLib.Localization.localizedModQuotientPowEquivAtPrime_symm_mk`: forward and inverse fraction formulas for `localizedModQuotientPowEquivAtPrime`.

**Sources**: Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Essential Extensions, Rational Extensions, and Commutative Baer Rings

`PaperLib.RingTheory.Localization.RationalExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/RationalExtension.lean) · 25 public theorems · 3 definitions · 593 lines

This module develops essential and rational extensions of commutative rings together with the elementary theory of commutative Baer rings:

1. **Essential and rational extensions** (`PaperLib.Algebra.IsEssentialExt`, `PaperLib.Algebra.IsRationalExt`): equivalence characterizations, reflexivity, the implication from rational to essential extensions, transitivity along an `IsScalarTower`, preservation of `nonZeroDivisors`, Brumfiel's square-multiplier lemmas for reduced rational extensions, rationality of total rings of fractions (`IsFractionRing` and `FractionRing`), and the polynomial non-essential witness $A \hookrightarrow A[X]$.
2. **Commutative Baer rings** (`PaperLib.CommRing.IsBaer`): characterization via idempotent annihilator identities, reducedness, regularity of $e + a$, inheritance from domains and binary products, Mewborn's idempotent-closure and integral-closure criteria, idempotent stability under essential extensions, and the non-domain commutative Baer witness $\mathbb{Z} \times \mathbb{Z}$.

**Main definitions**

- `PaperLib.Algebra.IsEssentialExt`: essential ring extensions of commutative rings.
- `PaperLib.Algebra.IsRationalExt`: rational (dense) ring extensions in the sense of Findlay--Lambek and Utumi.
- `PaperLib.CommRing.IsBaer`: commutative Baer rings (every subset annihilator is generated by an idempotent).

**Main results**

- `PaperLib.Algebra.isEssentialExt_iff`, `PaperLib.Algebra.isEssentialExt_refl`, `PaperLib.Algebra.IsEssentialExt.trans`, `PaperLib.Algebra.IsEssentialExt.algebraMap_mem_nonZeroDivisors`
- `PaperLib.Algebra.isRationalExt_iff`, `PaperLib.Algebra.isRationalExt_refl`, `PaperLib.Algebra.IsRationalExt.isEssentialExt`, `PaperLib.Algebra.IsRationalExt.trans`, `PaperLib.Algebra.IsRationalExt.exists_sq_mul_mem_and_ne_zero`, `PaperLib.Algebra.IsRationalExt.exists_sq_mul_pair_mem`, `PaperLib.Algebra.isRationalExt_of_isFractionRing`, `PaperLib.Algebra.isEssentialExt_of_isFractionRing`, `PaperLib.Algebra.isRationalExt_fractionRing`, `PaperLib.Algebra.isEssentialExt_fractionRing`, `PaperLib.Algebra.not_isEssentialExt_polynomial`, `PaperLib.Algebra.not_isRationalExt_polynomial`
- `PaperLib.CommRing.isBaer_iff`, `PaperLib.CommRing.IsBaer.isReduced`, `PaperLib.CommRing.IsBaer.add_annihilatorIdempotent_mem_nonZeroDivisors`, `PaperLib.CommRing.isBaer_of_isDomain`, `PaperLib.CommRing.isBaer_prod`, `PaperLib.CommRing.isBaer_of_idempotents_subset`, `PaperLib.CommRing.isBaer_of_isIntegrallyClosedIn`, `PaperLib.CommRing.IsBaer.exists_algebraMap_eq_of_isIdempotentElem_of_isEssentialExt`, `PaperLib.CommRing.isBaer_prod_int`, `PaperLib.CommRing.not_isDomain_prod_int`

**Literature-linked results**

- *theorem, close match* — Proves transitivity and fraction-ring examples of essential/rational ring extensions along with domain/product closure and idempotent descent from essential extensions into Baer rings. (7 declarations; Lam 1999; Utumi 1956; Pollingher & Zaks 1970)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Utumi 1956](https://doi.org/10.18910/8001), *On quotient rings*; [Pollingher & Zaks 1970](https://doi.org/10.1215/s0012-7094-70-03718-x), *On Baer and quasi-Baer rings*


### Bounded $\pi$-Torsion and Serre Quotient Homomorphism Localization

`PaperLib.RingTheory.Localization.SerreQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/SerreQuotient.lean) · 55 public theorems · 8 definitions · 721 lines

This module develops bounded $\pi$-torsion morphisms, $\pi$-torsion objects, $\pi$-torsion-free modules, square-zero endomorphisms on exact module sequences, and the universal localization and scalar-extension isomorphisms for Serre quotient homomorphism modules away from an element $\pi \in R$, all proved unconditionally under standard Lean axioms:

1. **Square-Zero Endomorphisms on Exact Sequences**: Any linear endomorphism `h : X₂ →ₗ[R] X₂` on the middle term of an exact sequence `X₁ →[f] X₂ →[g] X₃` satisfying `g ∘ₗ h = 0` and `h ∘ₗ f = 0` has square zero (`PaperLib.LinearMap.comp_self_eq_zero_of_exact`, `PaperLib.LinearMap.comp_self_eq_zero_of_range_eq_ker`).
2. **Bounded $\pi$-Torsion Morphisms and Submodule Bridge**: Bounded $\pi$-torsion linear maps (`PaperLib.LinearMap.IsPiTorsionMorphism`), closure under module operations and two-sided composition, transfer across linear equivalences, and the submodule `PaperLib.LinearMap.piTorsionSubmodule X Y π` bridged directly to Mathlib's `Submodule.torsion'` at `Submonoid.powers π` (`PaperLib.LinearMap.piTorsionSubmodule_eq_torsion'`).
3. **Bounded $\pi$-Torsion Objects and $\pi$-Torsion-Free Modules**: Bounded $\pi$-torsion modules (`PaperLib.Module.IsPiTorsionObject`), absorption of incoming and outgoing morphisms, $\pi$-torsion-free modules (`PaperLib.Module.IsPiTorsionFree`), equivalence with `IsSMulRegular` and arbitrary-power torsion-freeness (`PaperLib.Module.isPiTorsionFree_iff_isSMulRegular`, `PaperLib.Module.isPiTorsionFree_iff_pow_smul_eq_zero`), and concrete benchmark examples on `ℤ` and `ℤ ⧸ Ideal.span {(2 : ℤ)}`.
4. **Serre Quotient Hom Localization, Scalar Extension, and `PaperLib.LocalizedModule.mapEquiv`**: Identification of `LinearMap.ker ψ` with `PaperLib.LinearMap.piTorsionSubmodule X Y π` for any localization `ψ : (X →ₗ[R] Y) →ₗ[R] H` away from `π`, the injective localization lift `PaperLib.IsLocalizedModule.serreQuotientHomLift`, universal `A`-linear scalar-extension isomorphisms `PaperLib.IsLocalizedModule.serreQuotientHomScalarExtensionEquiv` and `PaperLib.IsLocalizedModule.serreQuotientHomTensorEquiv`, and functoriality of `LocalizedModule` on linear equivalences (`PaperLib.LocalizedModule.mapEquiv`).

**Main definitions**

- `PaperLib.LinearMap.IsPiTorsionMorphism`, `PaperLib.LinearMap.piTorsionSubmodule`: bounded $\pi$-torsion morphisms and their `R`-submodule in `X →ₗ[R] Y`.
- `PaperLib.Module.IsPiTorsionObject`, `PaperLib.Module.IsPiTorsionFree`: bounded $\pi$-torsion modules and $\pi$-torsion-free modules.
- `PaperLib.IsLocalizedModule.serreQuotientHomLift`: injective localization lift out of the Serre quotient homomorphism module `(X →ₗ[R] Y) ⧸ PaperLib.LinearMap.piTorsionSubmodule X Y π`.
- `PaperLib.IsLocalizedModule.serreQuotientHomScalarExtensionEquiv`, `PaperLib.IsLocalizedModule.serreQuotientHomTensorEquiv`: universal `A`-linear scalar-extension isomorphisms over any localization `A` of `R` away from `π`.
- `PaperLib.LocalizedModule.mapEquiv`: canonical `Localization S`-linear equivalence `LocalizedModule S X ≃ₗ[Localization S] LocalizedModule S Y` induced by `X ≃ₗ[R] Y`.

**Main results**

- `PaperLib.LinearMap.comp_self_eq_zero_of_exact`, `PaperLib.LinearMap.comp_self_eq_zero_of_range_eq_ker`: square-zero linear endomorphisms on exact three-term sequences.
- `PaperLib.LinearMap.piTorsionSubmodule_eq_torsion'`, `PaperLib.Module.isPiTorsionObject_iff_isTorsionBy`, `PaperLib.Module.isPiTorsionFree_iff_isSMulRegular`: bridges from bounded $\pi$-torsion and $\pi$-torsion-freeness to Mathlib's `Submodule.torsion'`, `Module.IsTorsionBy`, and `IsSMulRegular`.
- `PaperLib.IsLocalizedModule.ker_eq_piTorsionSubmodule`, `PaperLib.IsLocalizedModule.isLocalizedModule_serreQuotientHomLift`: kernel identification and induced localization structure on the Serre quotient homomorphism module.
- `PaperLib.IsLocalizedModule.serreQuotientHomScalarExtensionEquiv_apply`, `PaperLib.IsLocalizedModule.serreQuotientHomTensorEquiv_tmul`, `PaperLib.LocalizedModule.mapEquiv_mk`: explicit evaluations and functoriality identities.

**Sources**: [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Classification of Solid Commutative Rings (Bousfield–Kan, Benabent Guerrero)

`PaperLib.RingTheory.Localization.SolidRing.Classification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/SolidRing/Classification.lean) · 14 public theorems · 5 definitions · 960 lines

This module proves the complete classification theorem for solid commutative rings due to Bousfield and Kan (1972) and presented with complete modern details by Benabent Guerrero (2025):

1. **Finite characteristic (`ringChar R ≠ 0`)**: every solid commutative ring `R` of nonzero characteristic `n = ringChar R ≥ 1` satisfies `R ≃+* ZMod n` (`PaperLib.Ring.IsSolid.ringEquivZModOfRingCharNeZero`). Along the way we prove that in *any* solid ring `R`, reducing modulo `(n : R)` (`n ≠ 0`) produces a cyclic ring (`PaperLib.Ring.IsSolid.exists_eq_intCast_add_natCast_mul`).
2. **Characteristic zero, unified form (`PaperLib.Ring.IsSolid.classification_unified`)**: if `ringChar R = 0`, let `T = PaperLib.Ring.intTorsionIdeal R` be the `ℤ`-torsion ideal. Localizing at nonzero integers yields `ℚ`, embedding `R ⧸ T` as a subring of `ℚ` isomorphic to `PaperLib.Ring.IntInvPrimes J`. Tensor-square rigidity `1 ⊗ x = x ⊗ 1` forces every torsion element `x ∈ T` to be annihilated by an integer in `PaperLib.Ring.primeSubmonoid J`, so the set `K = {p | PaperLib.Ring.pPrimaryTorsion R p ≠ ⊥}` of torsion primes satisfies `K ⊆ J`. At every `p ∈ J`, primary Bezout splitting produces a canonical idempotent `f_p` generating `pPrimaryTorsion R p` such that `(p : R)` divides `1 - f_p` and `R ⧸ Ideal.span {1 - f_p} ≃+* ZMod (p ^ e p)` with `0 < e p` for `p ∈ K`. Assembling finite subsets `F ⊆ K` yields a ring isomorphism `R ≃+* PaperLib.Ring.SolidColimit J K e`.
3. **Four-way Bousfield–Kan classification (`PaperLib.Ring.IsSolid.classification`)**: specializing `K` to `∅`, a nonempty finite set, or a countably infinite set yields the four mutually exclusive normal forms: `ZMod n` (`1 ≤ n`), `IntInvPrimes J`, `IntInvPrimes J × ZMod n` (`2 ≤ n` with all prime factors of `n` in `J`), or `SolidTowerColimit J q hq e` (`Set.range q ⊆ J`, `0 < e i`).

**Main definitions**

- `PaperLib.Ring.intTorsionIdeal`, `PaperLib.Ring.pPrimaryTorsion`, `PaperLib.Ring.IsSolid.ringEquivZModOfRingCharNeZero`, `PaperLib.Ring.IsSolid.localizationNonZeroIntEquivRat`: torsion ideals, finite-characteristic isomorphism, and rational localization.

**Main results**

- `PaperLib.Ring.IsSolid.exists_eq_intCast_add_natCast_mul`, `PaperLib.Ring.IsSolid.intCast_surjective_of_natCast_eq_zero`: cyclic quotients of solid rings.
- `PaperLib.Ring.IsSolid.exists_quotientIntTorsion_equiv`, `PaperLib.Ring.IsSolid.existsUnique_quotientIntTorsion_equiv`, `PaperLib.Ring.IsSolid.exists_ringEquiv_intInvPrimes_of_noZeroSMulDivisors`, `PaperLib.Ring.IsSolid.exists_mem_primeSubmonoid_mul_eq_zero`, `PaperLib.Ring.IsSolid.pPrimaryTorsion_subset_J`: torsion-free quotient classification and `primeSubmonoid J` annihilation.
- `PaperLib.Ring.IsSolid.exists_ringEquiv_solidColimit_of_ringChar_eq_zero`, `PaperLib.Ring.IsSolid.classification_unified`, `PaperLib.Ring.IsSolid.classification`: unified colimit classification and the four-case Bousfield–Kan classification theorem.

**Sources**: Atiyah & Macdonald 1969, *Introduction to commutative algebra*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Bousfield & Kan 1972](https://doi.org/10.1016/0022-4049(72)90023-0), *The core of a ring*; [Benabent Guerrero 2025](https://doi.org/10.48550/arxiv.2502.02484), *All solid rings*


### Type (4) Solid Torsion Colimits and Sequential Tower Equivalence

`PaperLib.RingTheory.Localization.SolidRing.Colimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/SolidRing/Colimit.lean) · 30 public theorems · 20 definitions · 744 lines

This module constructs the canonical directed colimits of solid commutative rings of characteristic zero with primary torsion (Type (4) in the Bousfield–Kan / Benabent Guerrero classification):

1. **Finite-subset colimit (`PaperLib.Ring.SolidStage`, `PaperLib.Ring.SolidColimit`)**: for sets of primes `J K : Set Nat.Primes` and exponents `e : Nat.Primes → ℕ`, the stage ring at each finite subset `F ⊆ K` is `IntInvPrimes ((J \ K) ∪ F) × ∀ p : F, ZMod (p ^ e p)`, connected by injective transition homomorphisms `PaperLib.Ring.solidStageMap` that project non-stage primes `p ∈ F₂ \ F₁` via `PaperLib.Ring.intInvPrimesToZMod`. We construct the colimit `PaperLib.Ring.SolidColimit J K e`, prove its solidity, establish stage injectivity, construct the surjective projection `SolidColimit.toIntInvPrimes`, the canonical orthogonal torsion idempotents `SolidColimit.idem`, and the projections `SolidColimit.toZModAtMemK` together with their exact kernels, and prove the canonical reductions `PaperLib.Ring.solidColimitEmptyEquiv` (`K = ∅`) and `PaperLib.Ring.solidColimitFinsetEquiv` (`K` finite).
2. **Sequential tower colimit (`PaperLib.Ring.SolidTowerStage`, `PaperLib.Ring.SolidTowerColimit`)**: for an injective prime sequence `q : ℕ → Nat.Primes` and `e : ℕ → ℕ`, we construct the `ℕ`-indexed tower colimit `PaperLib.Ring.SolidTowerColimit J q hq e` and establish the canonical ring isomorphism `PaperLib.Ring.solidColimitEquivTower` identifying `SolidColimit J (Set.range q) e'` with `SolidTowerColimit J q hq (fun i ↦ e' (q i))`.

**Main definitions**

- `PaperLib.Ring.SolidStage`, `PaperLib.Ring.solidStageMap`, `PaperLib.Ring.SolidColimit`, `PaperLib.Ring.SolidColimit.of`, `PaperLib.Ring.SolidColimit.liftOfStage`, `PaperLib.Ring.SolidColimit.toIntInvPrimes`, `PaperLib.Ring.SolidColimit.idem`, `PaperLib.Ring.SolidColimit.toZModAtMemK`: finite-subset Type (4) solid colimit ring and API.
- `PaperLib.Ring.SolidTowerStage`, `PaperLib.Ring.solidTowerStageMap`, `PaperLib.Ring.SolidTowerColimit`, `PaperLib.Ring.solidColimitEquivTower`: sequential tower colimit and canonical ring isomorphism with `SolidColimit`.

**Main results**

- `PaperLib.Ring.solidStageMap_injective`, `PaperLib.Ring.SolidColimit.of_injective`, `PaperLib.Ring.SolidColimit.toIntInvPrimes_surjective`, `PaperLib.Ring.SolidColimit.toZModAtMemK_surjective`, `PaperLib.Ring.SolidColimit.ker_toZModAtMemK`, `PaperLib.Ring.SolidColimit.ker_toIntInvPrimes`: injectivity of transition maps, surjectivity of projections, and kernel characterizations.
- `PaperLib.Ring.solidColimitEmptyEquiv`, `PaperLib.Ring.solidColimitFinsetEquiv`: empty and finite torsion reductions.

**Sources**: Atiyah & Macdonald 1969, *Introduction to commutative algebra*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Bousfield & Kan 1972](https://doi.org/10.1016/0022-4049(72)90023-0), *The core of a ring*; [Benabent Guerrero 2025](https://doi.org/10.48550/arxiv.2502.02484), *All solid rings*


### Solid Commutative Rings and Prime-Inverted Subrings of $\mathbb{Q}$

`PaperLib.RingTheory.Localization.SolidRing.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/SolidRing/Defs.lean) · 41 public theorems · 10 definitions · 659 lines

A commutative ring $R$ is *solid* (in the sense of Bousfield and Kan, 1971) if its unique ring homomorphism $\mathbb{Z} \to R$ is an epimorphism in the category of commutative rings, or equivalently if there is at most one ring homomorphism $R \to A$ into any commutative ring $A$ (equivalently, if $1 \otimes x = x \otimes 1$ in $R \otimes_{\mathbb{Z}} R$ for all $x \in R$, or multiplication $R \otimes_{\mathbb{Z}} R \to R$ is bijective).

**Main definitions**

- `PaperLib.Ring.IsSolid`, `PaperLib.Ring.primeSubmonoid`, `PaperLib.Ring.IntInvPrimes`, `PaperLib.Ring.ratInvPrimesSubring`, `PaperLib.Ring.intInvPrimesEquivSubringRat`, `PaperLib.Ring.subringRatEquivIntInvPrimes`, `PaperLib.Ring.intInvPrimesMapOfSubset`, `PaperLib.Ring.intInvPrimesToZMod`: solid commutative rings and prime-inverted rings $\mathbb{Z}[J^{-1}]$.

**Main results**

- `PaperLib.Ring.isSolid_iff_isEpi_int`, `PaperLib.Ring.isSolid_iff_forall_subsingleton_ringHom`, `PaperLib.Ring.isSolid_iff_forall_one_tmul_eq`, `PaperLib.Ring.isSolid_iff_bijective_lmul'`: characterizations of solid commutative rings.
- `PaperLib.Ring.IsSolid.of_ringEquiv`, `PaperLib.Ring.IsSolid.of_isEpimorphism`, `PaperLib.Ring.IsSolid.of_surjective`, `PaperLib.Ring.IsSolid.of_isLocalization`, `PaperLib.Ring.IsSolid.prod_of_isUnit_of_eq_zero`, `PaperLib.Ring.IsSolid.directLimit`, `PaperLib.Ring.not_isSolid_int_prod_int`, `PaperLib.Ring.not_isSolid_polynomial_int`: permanence properties and positive/negative witnesses.
- `PaperLib.Ring.eq_ratInvPrimesSubring`, `PaperLib.Ring.IsSolid.intInvPrimes_prod_zmod`: classification of subrings of $\mathbb{Q}$ and Type (3) solid products.

**Sources**: Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Bousfield & Kan 1972](https://doi.org/10.1016/0022-4049(72)90023-0), *The core of a ring*; [Benabent Guerrero 2025](https://doi.org/10.48550/arxiv.2502.02484), *All solid rings*


### Prime Spectra, Zariski Topologies, and Stalks of Canonical Solid Rings

`PaperLib.RingTheory.Localization.SolidRing.Spectra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/SolidRing/Spectra.lean) · 30 public theorems · 23 definitions · 1,151 lines

This module determines the prime spectrum `PrimeSpectrum R`, the Zariski open sets, and the local ring stalks `Localization.AtPrime x.asIdeal` for the canonical normal-form families of solid commutative rings:

- **Type (1)**: discrete finite spectra of `ZMod n` (`1 ≤ n`) with primary stalks `ZMod (p ^ n.factorization p)`.
- **Type (2)**: cofinite Zariski spectra of `PaperLib.Ring.IntInvPrimes J` with generic stalk `ℚ` and closed stalks `ℤ_{(p)}` (`p ∉ J`).
- **Type (3)**: coproduct spectra of `PaperLib.Ring.IntInvPrimes J × ZMod n`.
- **Type (4)**: finite-subset colimit spectra of `PaperLib.Ring.SolidColimit J K e` combining generic and non-inverted primes with clopen torsion singletons `primeOfMemK`.

**Main definitions**

- `PaperLib.Ring.IsSolid.stalkEquiv`, `PaperLib.ZMod.ringHomOfNatCastEqZero`: solid stalk-isomorphism and torsion-reduction constructors.
- `PaperLib.ZMod.primeOfDvd`, `PaperLib.ZMod.primeSpectrumEquiv`, `PaperLib.ZMod.localizationAtPrimeOfDvdEquiv`: Type (1) spectrum and stalks.
- `PaperLib.Ring.IntInvPrimes.primeOfNotMem`, `PaperLib.Ring.IntInvPrimes.primeSpectrumEquiv`, `PaperLib.Ring.IntInvPrimes.localizationAtBotEquiv`, `PaperLib.Ring.IntInvPrimes.localizationAtPrimeOfNotMemEquiv`: Type (2) spectrum and stalks.
- `PaperLib.Ring.intInvPrimesProdZModHomeo`, `PaperLib.Ring.intInvPrimesProdZModEquiv`, `PaperLib.Ring.localizationAtPrimeFstEquiv`, `PaperLib.Ring.localizationAtPrimeSndEquiv`: Type (3) product homeomorphism and stalks.
- `PaperLib.Ring.SolidColimit.genericPrime`, `PaperLib.Ring.SolidColimit.primeOfNotMem`, `PaperLib.Ring.SolidColimit.primeOfMemK`, `PaperLib.Ring.SolidColimit.primeSpectrumEquiv`, `PaperLib.Ring.SolidColimit.localizationAtGenericPrimeEquiv`, `PaperLib.Ring.SolidColimit.localizationAtPrimeOfNotMemEquiv`, `PaperLib.Ring.SolidColimit.localizationAtPrimeOfMemKEquiv`: Type (4) colimit spectrum and stalks.

**Main results**

- `PaperLib.ZMod.finite_primeSpectrum`, `PaperLib.ZMod.discreteTopology_primeSpectrum`: Type (1) finiteness and discreteness.
- `PaperLib.Ring.IntInvPrimes.isOpen_iff`, `PaperLib.Ring.isOpen_primeSpectrum_intInvPrimes_prod_zmod_iff`, `PaperLib.Ring.SolidColimit.isClopen_singleton_primeOfMemK`, `PaperLib.Ring.SolidColimit.isOpen_iff`: Zariski open set characterizations for Types (2)–(4).

**Sources**: Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [Dickmann, Schwartz & Tressl 2019](https://doi.org/10.1017/9781316543870), *Spectral Spaces*; [Bousfield & Kan 1972](https://doi.org/10.1016/0022-4049(72)90023-0), *The core of a ring*; [Benabent Guerrero 2025](https://doi.org/10.48550/arxiv.2502.02484), *All solid rings*


### Sequential Tower Spectra and Unified Spectral Theorems for Solid Rings

`PaperLib.RingTheory.Localization.SolidRing.UnifiedSpectra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/SolidRing/UnifiedSpectra.lean) · 13 public theorems · 11 definitions · 521 lines

Flags: 1 formalization caveat

This module determines the prime spectrum, Zariski topology, and local stalks of the sequential tower solid rings `PaperLib.Ring.SolidTowerColimit J q hq e`, and establishes the unified spectral trichotomy and topological theorems for an arbitrary solid commutative ring `R`:

- **Stalk trichotomy (`PaperLib.Ring.IsSolid.stalk_trichotomy`, `PaperLib.Ring.IsSolid.stalk_trichotomy_unique`)**: every stalk of a solid commutative ring `R` is ring-isomorphic to exactly one of `ℚ`, `ℤ_{(p)}`, or `ZMod (p ^ k)` (`0 < k`).
- **Openness of torsion singletons (`PaperLib.Ring.IsSolid.isOpen_singleton_of_zmodStalk`)**: every point with stalk `ZMod (p ^ k)` is an open singleton in `PrimeSpectrum R`.
- **Cofiniteness of `ℚ`-stalk neighborhoods (`PaperLib.Ring.IsSolid.compl_finite_of_isOpen_of_ratStalk`)**: every open subset containing a point with stalk `ℚ` has finite complement.
- **Specialization (`PaperLib.Ring.IsSolid.ratStalk_mem_of_isOpen_of_intLocalizedStalk`)**: every open subset containing a point with stalk `ℤ_{(p)}` also contains a point with stalk `ℚ`.

**Main definitions**

- `PaperLib.Ring.IsSolid.localizationAtPrimeEquivOfRingEquiv`: transport of local stalks along a ring equivalence between solid rings.
- `PaperLib.Ring.SolidTowerColimit.expFun`, `PaperLib.Ring.SolidTowerColimit.ringEquivSolidColimit`, `PaperLib.Ring.SolidTowerColimit.homeomorphSolidColimit`, `PaperLib.Ring.SolidTowerColimit.genericPrime`, `PaperLib.Ring.SolidTowerColimit.primeOfNotMem`, `PaperLib.Ring.SolidTowerColimit.primeOfIndex`, `PaperLib.Ring.SolidTowerColimit.primeSpectrumEquiv`, `PaperLib.Ring.SolidTowerColimit.localizationAtGenericPrimeEquiv`, `PaperLib.Ring.SolidTowerColimit.localizationAtPrimeOfNotMemEquiv`, `PaperLib.Ring.SolidTowerColimit.localizationAtPrimeOfIndexEquiv`: Type (4) sequential tower spectrum and stalks.

**Main results**

- `PaperLib.Ring.SolidTowerColimit.isOpen_iff`: Zariski open set characterization for sequential tower solid rings.
- `PaperLib.Ring.IsSolid.not_ringEquiv_rat_zmod`, `PaperLib.Ring.IsSolid.not_ringEquiv_intLocalized_zmod`, `PaperLib.Ring.IsSolid.not_ringEquiv_rat_intLocalized`, `PaperLib.Ring.IsSolid.eq_of_ringEquiv_intLocalized`, `PaperLib.Ring.IsSolid.eq_of_ringEquiv_zmodPrimePow`, `PaperLib.Ring.IsSolid.stalk_trichotomy`, `PaperLib.Ring.IsSolid.stalk_trichotomy_unique`, `PaperLib.Ring.IsSolid.isOpen_singleton_of_zmodStalk`, `PaperLib.Ring.IsSolid.compl_finite_of_isOpen_of_ratStalk`, `PaperLib.Ring.IsSolid.ratStalk_mem_of_isOpen_of_intLocalizedStalk`: unified spectral theorems for any solid commutative ring.

**Sources**: Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [Dickmann, Schwartz & Tressl 2019](https://doi.org/10.1017/9781316543870), *Spectral Spaces*; [Benabent Guerrero 2025](https://doi.org/10.48550/arxiv.2502.02484), *All solid rings*; [Bousfield & Kan 1972](https://doi.org/10.1016/0022-4049(72)90023-0), *The core of a ring*


### Radical-Power Krull Dimension Invariance and Total Rings of Fractions

`PaperLib.RingTheory.Localization.TotalFractions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/TotalFractions.lean) · 33 public theorems · 0 definitions · 464 lines

For any ideal `I` of a commutative ring `R` and any nonzero exponent `l ≠ 0`, the closed subsets `V(I ^ l)` and `V(I)` of `Spec R` coincide, giving `ringKrullDim (R ⧸ I ^ l) = ringKrullDim (R ⧸ I)` (`Ideal.ringKrullDim_quotient_pow`) and its principal-ideal specialization `Ideal.ringKrullDim_quotient_span_singleton_pow` (complementing nilradical invariance `TauCeti.ringKrullDim_quotient_nilradical` from `TauCeti.RingTheory.KrullDimension.Quotient`). Whenever an element `s : R` avoids every minimal prime ideal of `R`, quotienting by `(s)` or `(s ^ l)` (`l ≠ 0`) lowers Krull dimension by at least `1` (`Ideal.ringKrullDim_quotient_span_singleton_add_one_le_of_forall_minimalPrimes_notMem`, `Ideal.ringKrullDim_quotient_span_singleton_pow_add_one_le_of_forall_minimalPrimes_notMem`), giving a strict drop `ringKrullDim (R ⧸ Ideal.span {s ^ l}) < ringKrullDim R` whenever `0 < ringKrullDim R < ⊤` (`Ideal.ringKrullDim_quotient_span_singleton_pow_lt_of_forall_minimalPrimes_notMem`).

**Main declarations**

- `Ideal.ringKrullDim_quotient_pow`, `Ideal.ringKrullDim_quotient_span_singleton_pow`, `Ideal.ringKrullDim_quotient_span_singleton_add_one_le_of_forall_minimalPrimes_notMem`, `Ideal.ringKrullDim_quotient_span_singleton_pow_add_one_le_of_forall_minimalPrimes_notMem`, `Ideal.ringKrullDim_quotient_span_singleton_pow_lt_of_forall_minimalPrimes_notMem`: radical-power Krull dimension invariance and minimal-prime quotient dimension pinching.
- `Ideal.mem_nonZeroDivisors_iff_forall_minimalPrimes_notMem`, `Ideal.mem_minimalPrimes_of_isPrime_disjoint_nonZeroDivisors`: minimal-prime characterizations of `nonZeroDivisors` over reduced and reduced Noetherian rings.
- `IsFractionRing.krullDimLE_zero_of_isReduced`, `IsFractionRing.ringKrullDim_le_zero_of_isReduced`, `IsFractionRing.isMaximal_of_isPrime_of_isReduced`, `IsFractionRing.mem_minimalPrimes_of_isPrime_of_isReduced`, `FractionRing.isArtinianRing_of_isReduced`, `FractionRing.krullDimLE_zero_of_isReduced`, `FractionRing.ringKrullDim_le_zero_of_isReduced`, `FractionRing.isMaximal_of_isPrime_of_isReduced`, `FractionRing.mem_minimalPrimes_of_isPrime_of_isReduced`, `Localization.isArtinianRing_nonZeroDivisors`, `Localization.krullDimLE_zero_nonZeroDivisors`, `Localization.ringKrullDim_nonZeroDivisors_le_zero`, `Localization.isMaximal_of_isPrime_nonZeroDivisors`, `Localization.mem_minimalPrimes_of_isPrime_nonZeroDivisors`: zero-dimensional Artinian structure of total rings of fractions over reduced Noetherian commutative rings.
- `IsLocalization.awayToNonZeroDivisors_injective`, `IsLocalization.exists_nonZeroDivisors_clear_denominators_of_finite`, `IsLocalization.exists_nonZeroDivisors_clear_denominators_of_finite_of_isReduced`, `IsLocalization.exists_nonZeroDivisors_away_lift_of_finite`, `Localization.exists_nonZeroDivisors_clear_denominators_of_finite`, `Localization.exists_nonZeroDivisors_away_lift_of_finite`: injectivity of `R_s → K` for `s ∈ nonZeroDivisors R` and simultaneous finite-family denominator clearing and lifting.
- `Int.not_isDomain_prod_self`, `Localization.nontrivial_nonZeroDivisors_int_prod`, `Localization.isArtinianRing_nonZeroDivisors_int_prod`, `Localization.ringKrullDim_nonZeroDivisors_int_prod`, `Int.two_three_mem_nonZeroDivisors_prod`, `Localization.ringKrullDim_quotient_two_three_sq_add_one_le_int_prod`: concrete nontriviality, zero-dimensional Artinian, and radical-power dimension-pinching witnesses on `ℤ × ℤ`.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### $p$-Power Torsion Groups, Cofibre Exact Sequences, and $\mathbb{Z}/2\mathbb{Z}$ Parity

`PaperLib.RingTheory.Localization.TwoPowerTorsion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/TwoPowerTorsion.lean) · 54 public theorems · 4 definitions · 727 lines

This module bridges Mathlib's `IsAddPGroup` and `AddCommGroup.primaryComponent` and TauCeti's `TauCeti.pPowerTorsion` to submonoid torsion (`Module.IsTorsion'`, `Submodule.torsion'`), proves unconditional $n^2$-torsion of cofibres in `Function.Exact` sequences between multiplication-by-$n$ endomorphisms together with $4$-torsion and $2$-power torsion specializations at $n = 2$, derives vanishing and canonical additive equivalences upon inverting $n$ or localizing away from $n$, and establishes $\mathbb{Z}/2\mathbb{Z}$ residue-class invariance under odd multipliers and `Nat.divMaxPow`.

**Main definitions**

- `PaperLib.AddCommGroup.addEquivOfSubsingletonExact`, `PaperLib.AddCommGroup.addEquivOfIsAddPGroupExact`, `PaperLib.AddCommGroup.addEquivOfExactZsmul`: canonical additive equivalences $H_1 \simeq_+ H_2$ induced by exact sequences $K \to H_1 \to H_2 \to C$ with `Subsingleton` flanking groups, in particular when $K$ and $C$ are $n$-power torsion with $n$ acting invertibly (such as multiplication-by-$n$ cofibres).
- `PaperLib.IsLocalization.Away.addEquivOfIsAddPGroupExact`, `PaperLib.IsLocalization.Away.addEquivOfExactZsmul`: specializations over a localization $R$ of $\mathbb{Z}$ away from $n \in \mathbb{N}$ (in particular $\mathbb{Z}[1/2]$ at $n = 2$).

**Main results**

- `PaperLib.Submodule.pPowerTorsion_nat_eq_torsion'`, `PaperLib.IsAddPGroup.iff_isTorsion'_powers`, `PaperLib.IsAddPGroup.iff_isTorsion'_int_powers`, `PaperLib.AddCommGroup.isAddPGroup_tfae`: identification of `TauCeti.pPowerTorsion` over $\mathbb{N}$ with `Submodule.torsion'` and the five-way `List.TFAE` equivalence between `IsAddPGroup`, `AddCommGroup.primaryComponent`, and `Module.IsTorsion'`.
- `PaperLib.AddCommGroup.isAddPGroup_primaryComponent`, `PaperLib.Submodule.isAddPGroup_pPowerTorsion`, `PaperLib.IsAddPGroup.to_submodule`, `PaperLib.IsAddPGroup.prod`, `PaperLib.isAddPGroup_congr`: permanence of `IsAddPGroup` under primary components, submodules, binary products, and additive equivalences.
- `PaperLib.AddCommGroup.zsmul_mem_range_of_exact`, `PaperLib.AddCommGroup.sq_zsmul_eq_zero_of_exact_zsmul`, `PaperLib.AddCommGroup.four_zsmul_eq_zero_of_exact_two_zsmul`, `PaperLib.AddCommGroup.isAddPGroup_of_exact_zsmul`, `PaperLib.AddCommGroup.isAddPGroup_two_of_exact_two_zsmul`: unconditional $n^2$-torsion and $4$-torsion of cofibres in exact sequences between scalar multiplications.
- `PaperLib.IsAddPGroup.eq_zero_of_isInvertibleInt`, `PaperLib.IsAddPGroup.subsingleton_of_isInvertibleInt`, `PaperLib.IsLocalization.Away.subsingleton_of_isAddPGroup`: vanishing of $n$-power torsion groups when $n$ acts invertibly or over a localization of $\mathbb{Z}$ away from $n$.
- `PaperLib.ZMod.intCast_mul_eq_self_of_odd`, `PaperLib.ZMod.intCast_two_mul_eq_self_iff`, `PaperLib.ZMod.intCast_divMaxPow_two_mul_eq_self`, `PaperLib.ZMod.intCast_natCast_mul_eq_self_of_even_imp_even`: parity and $\mathbb{Z}/2\mathbb{Z}$ residue-class invariance under odd multipliers and `Nat.divMaxPow`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*


### Universal Free Noncommutative Ring Extensions

`PaperLib.RingTheory.Localization.UniversalLocalization.FreeExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/UniversalLocalization/FreeExtension.lean) · 29 public theorems · 10 definitions · 390 lines

For a (not necessarily commutative) unital ring `A` and an arbitrary indexing type `X`, this module constructs the universal free `A`-ring `PaperLib.Ring.FreeExtension A X` (classically denoted `A⟨X⟩`), obtained by freely adjoining a family of noncommuting indeterminates indexed by `X` without imposing any commutativity relations either among the indeterminates or between the indeterminates and `A`.

**Main declarations**

- `PaperLib.Ring.FreeExtensionRel`: the generating ring relations identifying the formal generators from `A` with `0`, `1`, addition, and multiplication in `A`.
- `PaperLib.Ring.FreeExtension`: the universal free noncommutative `A`-ring `A⟨X⟩`.
- `PaperLib.Ring.FreeExtension.ofRing`, `PaperLib.Ring.FreeExtension.ofVar`: the canonical coefficient ring homomorphism `A →+* FreeExtension A X` and variable inclusion `X → FreeExtension A X`.
- `PaperLib.Ring.FreeExtension.lift`, `PaperLib.Ring.FreeExtension.liftEquiv`, `PaperLib.Ring.FreeExtension.hom_ext`: the universal property identifying ring homomorphisms `FreeExtension A X →+* B` with pairs `(A →+* B) × (X → B)`.
- `PaperLib.Ring.FreeExtension.induction_on`: structural ring induction on `FreeExtension A X`.
- `PaperLib.Ring.FreeExtension.map`: functoriality in both the base ring and the variable set.
- `PaperLib.Ring.FreeExtension.intRingEquiv`, `PaperLib.Ring.FreeExtension.ringEquivOfIsEmpty`: canonical ring isomorphisms `FreeExtension ℤ X ≃+* FreeRing X` and `FreeExtension A X ≃+* A` for empty `X`.
- `PaperLib.Ring.FreeExtension.ofRing_matrix_single_mul_ofVar_ne`, `PaperLib.Ring.FreeExtension.ofVar_true_mul_ofVar_false_ne`: concrete witnesses showing that adjoined indeterminates commute neither with coefficients from `A` nor with one another.

**Literature-linked results**

- *theorem, exact match* — Presentation relation, universal free A-ring A⟨X⟩, canonical inclusions, universal lift equivalence, functorial map, and ℤ- and empty-index specializations. (9 declarations; Cohn 1995; Schofield 1985)
- *theorem, exact match* — Universal property, uniqueness of lifts, nontriviality criterion, and noncommutativity witnesses for free ring extensions. (6 declarations; Cohn 1995; Schofield 1985)

**Sources**: [Cohn 1995](https://doi.org/10.1017/cbo9781139087193), *Skew Fields*; [Schofield 1985](https://doi.org/10.1017/cbo9780511661914), *Representations of Rings over Skew Fields*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Cohn's Universal $S$-Inverting Rings

`PaperLib.RingTheory.Localization.UniversalLocalization.Inverting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/UniversalLocalization/Inverting.lean) · 41 public theorems · 13 definitions · 635 lines

For a (not necessarily commutative) unital ring `A` and an arbitrary subset `S : Set A`, this module constructs Cohn's universal $S$-inverting ring `PaperLib.Ring.Inverting A S` (often denoted `A⟨S⁻¹⟩` or `A_S`), obtained from the universal free `A`-ring `PaperLib.Ring.FreeExtension A S` by imposing two-sided inverse relations `s * s⁻¹ = 1` and `s⁻¹ * s = 1` for every `s ∈ S`.

**Main declarations**

- `PaperLib.Ring.InvertingRel`: the generating two-sided inverse relations on `PaperLib.Ring.FreeExtension A S`.
- `PaperLib.Ring.Inverting`: Cohn's universal $S$-inverting ring `A_S`.
- `PaperLib.Ring.Inverting.of`, `PaperLib.Ring.Inverting.inv`, `PaperLib.Ring.Inverting.unitOfMem`, `PaperLib.Ring.Inverting.isUnit_of`: canonical ring homomorphism `A →+* Inverting A S` and formal inverses of elements of `S`.
- `PaperLib.Ring.Inverting.hom_ext`, `PaperLib.Ring.Inverting.lift`, `PaperLib.Ring.Inverting.liftEquiv`: epimorphism uniqueness and the universal property of `Inverting A S`.
- `PaperLib.Ring.Inverting.induction_on`: structural ring induction on `Inverting A S`.
- `PaperLib.Ring.Inverting.map`, `PaperLib.Ring.Inverting.mapOfSubset`, `PaperLib.Ring.Inverting.ringEquivOfForallIsUnit`, `PaperLib.Ring.Inverting.subsingleton_of_zero_mem`: functoriality, subset monotonicity, isomorphism when `S` already consists of units, and collapse when `0 ∈ S`.
- `PaperLib.Ring.Inverting.instCommRing`, `PaperLib.Ring.Inverting.ringEquivLocalization`: commutativity over commutative base rings and canonical isomorphism `Inverting R (M : Set R) ≃+* Localization M`.
- `PaperLib.Ring.Inverting.subsingleton_matrix_single_zero_zero`: rank-one idempotent collapse witness at `E₀₀` in `M₂(ℤ)` (complementing the faithful noncommutative localization of `M₂(ℤ)` at `2`).

**Literature-linked results**

- *theorem, exact match* — Universal S-inverting ring presentation, formal inverses, universal lift equivalence, functoriality, and comparison isomorphism with commutative Localization. (10 declarations; Cohn 1995; Schofield 1985; Angeleri Hügel & Archetti 2010)
- *theorem, exact match* — Two-sided inverse identities, universal property of Cohn universal localization, collapse when 0 ∈ S, and commutative specialization. (6 declarations; Cohn 1995; Schofield 1985; Stepanov 2015)

**Sources**: [Cohn 1995](https://doi.org/10.1017/cbo9781139087193), *Skew Fields*; [Schofield 1985](https://doi.org/10.1017/cbo9780511661914), *Representations of Rings over Skew Fields*; [Angeleri Hügel & Archetti 2010](https://doi.org/10.1515/form.2011.080), *Tilting modules and universal localization*; [Stepanov 2015](https://doi.org/10.1016/j.jalgebra.2015.11.031), *Structure of Chevalley groups over rings via universal localization*


### Aryapoor–Cohn Iterated Local Factorizations of Ring Homomorphisms

`PaperLib.RingTheory.Localization.UniversalLocalization.LocalFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Localization/UniversalLocalization/LocalFactorization.lean) · 42 public theorems · 14 definitions · 580 lines

Given an arbitrary ring homomorphism `ϕ : A →+* B` between (not necessarily commutative) unital rings, a single universal localization `PaperLib.Ring.Inverting A {a | IsUnit (ϕ a)}` inverts the elements of `A` whose images in `B` are units, yet the resulting ring may acquire new elements (such as linear combinations involving formal inverses) whose images in `B` are units without yet being invertible in the first stage. Iterating Cohn's universal localization along `ℕ` and passing to the filtered colimit produces the Aryapoor–Cohn localizing ring `PaperLib.Ring.LocalFactorization ϕ` (`A_ϕ`), equipped with canonical ring homomorphisms `PaperLib.Ring.LocalFactorization.of ϕ : A →+* LocalFactorization ϕ` (`Λ_ϕ`) and `PaperLib.Ring.LocalFactorization.toTarget ϕ : LocalFactorization ϕ →+* B` (`Ψ_ϕ`).

**Main declarations**

- `PaperLib.Ring.LocalFactorization.StageRing`, `PaperLib.Ring.LocalFactorization.stageRing`, `PaperLib.Ring.LocalFactorization.Stage`, `PaperLib.Ring.LocalFactorization.stageToTarget`, `PaperLib.Ring.LocalFactorization.stepHom`, `PaperLib.Ring.LocalFactorization.stageHom`: the countable Aryapoor–Cohn universal-inverting tower over `ϕ : A →+* B`.
- `PaperLib.Ring.LocalFactorization`: the filtered colimit ring `A_ϕ = \varinjlim_n A_n`.
- `PaperLib.Ring.LocalFactorization.ofStage`, `PaperLib.Ring.LocalFactorization.of`, `PaperLib.Ring.LocalFactorization.toTarget`, `PaperLib.Ring.LocalFactorization.exists_ofStage`: canonical stage maps, base map `Λ_ϕ`, target map `Ψ_ϕ`, and finite-stage exhaustion.
- `PaperLib.Ring.LocalFactorization.instIsLocalHomToTarget`, `PaperLib.Ring.LocalFactorization.ker_toTarget_le_jacobson`: `toTarget ϕ` reflects units and its kernel lies in `Ring.jacobson (LocalFactorization ϕ)`.
- `PaperLib.Ring.LocalFactorization.hom_ext`, `PaperLib.Ring.LocalFactorization.liftOfIsLocalHom`, `PaperLib.Ring.LocalFactorization.existsUnique_lift_of_isLocalHom`, `PaperLib.Ring.LocalFactorization.ringEquivOfIsLocalHom`: epimorphism uniqueness, universal lifting across local homomorphisms, and isomorphism when `ϕ` is already local.
- `PaperLib.Ring.LocalFactorization.instCommRing`, `PaperLib.Ring.LocalFactorization.nontrivial_iff`: commutativity preservation over commutative base rings and nontriviality characterization.

**Literature-linked results**

- *theorem, exact match* — Countable directed tower of universal localizations, colimit ring PaperLib.Ring.LocalFactorization, canonical local map to B, and universal lift through local homomorphisms. (10 declarations; Aryapoor 2021; Cohn 1995; Schofield 1985)
- *theorem, exact match* — Factorization φ = toTarget ∘ of, inclusion ker(toTarget) ≤ J(LocalFactorization), universal property among local-homomorphism factorizations, and nontriviality. (5 declarations; Aryapoor 2021; Cohn 1995)

**Sources**: [Cohn 1995](https://doi.org/10.1017/cbo9781139087193), *Skew Fields*; [Schofield 1985](https://doi.org/10.1017/cbo9780511661914), *Representations of Rings over Skew Fields*; [Aryapoor 2021](https://doi.org/10.48550/arxiv.2101.08098), *Noncommutative Henselizations*


