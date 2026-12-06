# Smooth

Area `PaperLib.RingTheory.Smooth` of DeepMind's PaperLib: 13 modules, 559 public theorems, 168 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BaerSumDiffPrimeInterop/BaerKeigherBridge` | 54 | Baer Sums, Pullbacks, Differential Primes, and Keigher Closure on Square-Zero Extensions |
| `Exal/CotangentClassification` | 61 | Infinitesimal Extensions, Naive Cotangent Classification, and Universal Coefficients |
| `Exal/DerivationTorsor` | 88 | Derivation Automorphisms and Torsor Structures on Splittings and Algebra Lifts |
| `Exal/FormallySmooth` | 26 | Quotient Presentations and Cohomological Smoothness and Étaleness Criteria |
| `Exal/JacobiZariski` | 63 | Base-Ring Change and Grothendieck's Jacobi–Zariski Exact Sequence for `Exal` |
| `Exal/ModuleStructure` | 75 | Module Structure, Functoriality, and the Module Six-Term Exact Sequence for `Exal` |
| `Henselian` | 22 | Henselian Section Lifting and Normality Ascent Along Smooth Algebras |
| `IndEtale` | 9 | Colimits of Formally Étale Algebras and Formal Smoothness of Ind-Étale Algebras |
| `JacobiZariski` | 14 | Jacobi--Zariski Split Exactness and Formal Smoothness in Algebra Towers |
| `LaurentPolynomial` | 4 | Smoothness of Laurent Polynomial Algebras |
| `RelativeDimension` | 45 | Smooth Algebras of Fixed Relative Dimension and Finite Products |
| `SquareZero` | 59 | Square-Zero Extensions, Exal Vanishing, and Infinitesimal Lift Torsors |
| `SymmetricAlgebra` | 39 | Smoothness, Augmentation Cotangent Modules, and Kähler Differentials of Symmetric Algebras |

### Baer Sums, Pullbacks, Differential Primes, and Keigher Closure on Square-Zero Extensions

`PaperLib.RingTheory.Smooth.BaerSumDiffPrimeInterop.BaerKeigherBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Smooth/BaerSumDiffPrimeInterop/BaerKeigherBridge.lean) · 54 public theorems · 13 definitions · 1,160 lines

This module bridges the groupoid and abelian-group structure of square-zero extensions (`TauCeti.SquareZeroExtension`, `TauCeti.Exal`, `TauCeti.SquareZeroExtension.baerSum`, `TauCeti.SquareZeroExtension.pullback`) with differential prime ideals, prime differential ideals, Keigher's `♯`-closure, and Keigher special differential ideals (`Ideal.IsDifferentialPrime`, `Ideal.IsPrimeDifferential`, `Ideal.keigherClosure`, `Ideal.IsKeigherSpecial`), proved under standard Lean axioms:

1. **Baer Sum Laws and Fiber-Product/Antidiagonal API**: The antidiagonal kernel `TauCeti.SquareZeroExtension.antidiagonal E F` in the fiber product `E ×_B F` has square zero (`antidiagonal_sq_eq_bot`), the swap morphism `baerSumComm` is an involution (`baerSumComm_comp_baerSumComm`), splittings of `E` and `F` induce a splitting of `E.baerSum F` (`baerSumSplittingOfSplittings`) compatible with `baerSumComm`, and `baerSum_comm_assoc_trivialZero` packages the abelian-group laws of `TauCeti.Exal A B M` directly at the level of `baerSum`, `squareZero`, and `neg`.
2. **Pullback Linearity of Baer Sums and Lifting Compatibility**: Constructs the explicit extension morphism `pullbackBaerSumHom : (E.pullback T).baerSum (F.pullback T) ⟶ (E.baerSum F).pullback T` via `baerSumLift`, `fiberProductLift`, and `pullbackLift`, together with `pullbackNegHom`, proves `pullback_preserves_baerSum`, packages `TauCeti.Exal.pullback T` as an additive monoid homomorphism `exalPullbackAddMonoidHom` satisfying identity and composition functoriality, and constructs induced algebra lifts into `E.baerSum F` via `splittingPullbackEquiv` (`pullbackBaerSumLift`, `pullbackBaerSum_exists_lift`).
3. **Prime, Radical, Differential-Prime, Prime-Differential, and Keigher-Special Spectra**: Establishes `squareZeroKer_le_of_isRadical` and `squareZeroKer_le_of_isPrime` and constructs order isomorphisms `primeOrderIsoSquareZero` and `radicalOrderIsoSquareZero` between spectra of `E.Ring` and `B`. For derivations `D_E` on `E.Ring` and `D_B` on `B` compatible with `E.π`, establishes invariance of `Ideal.IsDifferential`, `Ideal.IsDifferentialPrime` (`differentialPrime_squareZeroPreimage`, `differentialPrimeOrderIsoSquareZero`), `Ideal.IsPrimeDifferential` (`primeDifferential_squareZeroPreimage`), and `Ideal.IsKeigherSpecial` (`keigherSpecial_squareZeroPreimage`, `keigherSpecialOrderIsoSquareZero`).
4. **Keigher Closure Invariance across Nilpotent and Square-Zero Extensions**: Proves the characteristic-free power-core inclusion `differentialCore_sup_pow_le`, deduces nilpotent-ideal absorption `keigherClosure_sup_of_isNilpotent`, proves contraction compatibility `differentialCore_comap_eq` and `keigherClosure_comap_eq`, and establishes topological invariance of Keigher's `♯`-closure across any surjective ring homomorphism with nilpotent kernel (`keigherClosure_nilpotentExtension_eq`) and across any square-zero extension (`keigherClosure_squareZeroExtension_eq`).
5. **Concrete Non-Vacuity and Sharpness Witnesses**: Constructs the componentwise derivation `trivSqZeroExtDerivationSelf` on `TrivSqZeroExt B B` and applies it to the Euler derivation `X • Polynomial.derivative'` on `ℚ[X]` to witness a nontrivial differential prime preimage, Keigher special ideal, and Keigher closure equality on `TrivSqZeroExt ℚ[X] ℚ[X]`, alongside nontrivial Baer-sum and pullback witnesses on `TauCeti.SquareZeroExtension.zmodFour` and `ZMod 2`.

**Main declarations**

- `antidiagonal_sq_eq_bot`, `baerSumComm_comp_baerSumComm`, `baerSumSplittingOfSplittings`, `baerSum_comm_assoc_trivialZero`: fiber-product/antidiagonal laws, splitting sums, and extension-level abelian group laws.
- `pullbackBaerSumProj`, `pullbackBaerSumHom`, `pullbackNegHom`, `pullback_preserves_baerSum`, `exalPullbackAddMonoidHom`, `exalPullbackAddMonoidHom_id`, `exalPullbackAddMonoidHom_comp`, `pullbackBaerSumLift`, `pullbackBaerSum_exists_lift`: pullback linearity of Baer sums, additivity of `TauCeti.Exal.pullback`, and lifting compatibility via `splittingPullbackEquiv`.
- `squareZeroKer_le_of_isRadical`, `squareZeroKer_le_of_isPrime`, `primeOrderIsoSquareZero`, `radicalOrderIsoSquareZero`, `isDifferential_ker_π`, `isDifferential_comap_π_iff`, `isDifferential_map_π_iff`, `differentialPrime_squareZeroPreimage`, `differentialPrimeOrderIsoSquareZero`, `primeDifferential_squareZeroPreimage`, `keigherSpecial_squareZeroPreimage`, `keigherSpecialOrderIsoSquareZero`: spectral order isomorphisms and preimage characterizations across square-zero extensions.
- `differentialCore_sup_pow_le`, `keigherClosure_sup_of_isNilpotent`, `differentialCore_comap_eq`, `keigherClosure_comap_eq`, `keigherClosure_nilpotentExtension_eq`, `keigherClosure_squareZeroExtension_eq`: Keigher closure invariance across nilpotent and square-zero extensions.
- `trivSqZeroExtDerivationSelf`, `trivSqZeroExtDerivationSelf_eulerRat_witness`, `baerSum_zmodFour_splitting_and_exalPullback_nontrivial`, `pullbackBaerSum_zmodFour_trivial_witness`: concrete non-vacuity and sharpness witnesses.

**Sources**: [Illusie 1971](https://doi.org/10.1007/bfb0059052), *Complexe Cotangent et Déformations I*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Quillen 1970](https://doi.org/10.1090/pspum/017/0257068), *On the (co-)homology of commutative rings*; [Keigher 1977](https://doi.org/10.1016/b978-0-12-080550-1.50023-8), *Prime differential ideals in differential rings*


### Infinitesimal Extensions, Naive Cotangent Classification, and Universal Coefficients

`PaperLib.RingTheory.Smooth.Exal.CotangentClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Smooth/Exal/CotangentClassification.lean) · 61 public theorems · 19 definitions · 951 lines

For a commutative `A`-algebra `B` and a `B`-module `M`, this module connects `TauCeti.Exal A B M` and `TauCeti.SquareZeroExtension` with Mathlib's `Algebra.Extension`, `Algebra.H1Cotangent`, `KaehlerDifferential`, `Algebra.FormallySmooth`, and `Algebra.FormallyUnramified` across unrestricted universe levels:

1. **Universe-polymorphic extension classes**: every square-zero extension `F` of `B` by `M` has underlying ring `Small.{max v t}` and shrinks canonically to a representative of `Exal A B M` (`PaperLib.SquareZeroExtension.shrink`, `PaperLib.SquareZeroExtension.generalExtensionClass`, `PaperLib.SquareZeroExtension.pushoutClassLinearMap`).
2. **First-order infinitesimal extensions and naive cotangent classification**: every surjective presentation `P : Algebra.Extension A B` yields `0 → I / I² → P / I² → B → 0` (`PaperLib.Algebra.Extension.infinitesimalSquareZero`) and `Φ_P : (P.Cotangent →ₗ[B] M) →ₗ[B] Exal A B M` (`PaperLib.Algebra.Extension.exalClassifyingMap`) with unconditional kernel `im(d_{P/A}^*)` and cokernel isomorphism `coker(d_{P/A}^*) ≃ₗ[B] Exal A B M` when `P.Ring` is formally smooth over `A`.
3. **Cotangent homology evaluation and universal coefficients**: `PaperLib.Exal.toHomH1Cotangent` is presentation-independent and becomes a `B`-linear isomorphism whenever `Ω[B⁄A]` is `B`-projective (`PaperLib.Exal.equivHomH1CotangentOfProjective`), and in particular whenever `B` is formally unramified over `A` (`PaperLib.Exal.equivHomH1CotangentOfFormallyUnramified`).

**Main definitions**

- `PaperLib.SquareZeroExtension.instSmallRing`, `PaperLib.SquareZeroExtension.shrink`, `PaperLib.SquareZeroExtension.shrinkAlgEquiv`, `PaperLib.SquareZeroExtension.shrinkSplittingEquiv`, `PaperLib.SquareZeroExtension.generalExtensionClass`, `PaperLib.SquareZeroExtension.pushoutClassLinearMap`: universe-polymorphic shrinking and extension classes for square-zero extensions in arbitrary ring universes.
- `PaperLib.Algebra.Extension.infinitesimalSquareZero`, `PaperLib.Algebra.Extension.cotangentComplexDual`, `PaperLib.Algebra.Extension.cotangentSpaceDualEquivDerivation`, `PaperLib.Algebra.Extension.exalClassifyingMap`, `PaperLib.Algebra.Extension.cokerCotangentComplexDualEquivExal`, `PaperLib.Algebra.Generators.cokerCotangentComplexDualEquivExal`: first-order square-zero extension, classifying map, and naive cotangent cokernel isomorphism.
- `PaperLib.Exal.toHomH1Cotangent`, `PaperLib.Exal.equivHomH1CotangentOfProjective`, `PaperLib.Exal.equivHomH1CotangentOfFormallyUnramified`: presentation-independent evaluation into `Hom_B(H₁(L_{B/A}), M)` and universal-coefficient isomorphisms.

**Main results**

- `PaperLib.SquareZeroExtension.bijective_of_π_comp_of_comp_ι`, `PaperLib.SquareZeroExtension.generalExtensionClass_eq_iff`, `PaperLib.SquareZeroExtension.generalExtensionClass_baerSum`, `PaperLib.SquareZeroExtension.generalExtensionClass_neg`, `PaperLib.SquareZeroExtension.generalExtensionClass_eq_zero_iff`, `PaperLib.SquareZeroExtension.generalExtensionClass_pushout_eq_iff`
- `PaperLib.Algebra.Extension.exists_pushout_infinitesimalSquareZero_eq`, `PaperLib.Algebra.Extension.exalClassifyingMap_comp_cotangentMap`, `PaperLib.Algebra.Extension.ker_exalClassifyingMap`, `PaperLib.Algebra.Extension.exact_cotangentComplexDual_exalClassifyingMap`, `PaperLib.Algebra.Extension.exalClassifyingMap_surjective`, `PaperLib.Algebra.Extension.nonempty_splitting_infinitesimalSquareZero_iff`, `PaperLib.Algebra.Generators.exalClassifyingMap_surjective`
- `PaperLib.Exal.toHomH1Cotangent_exalClassifyingMap`, `PaperLib.Exal.toHomH1Cotangent_map`, `PaperLib.Exal.bijective_toHomH1Cotangent_of_projective`, `PaperLib.Exal.bijective_toHomH1Cotangent_of_formallyUnramified`

**Literature-linked results**

- *theorem, exact match* — Proves that Exal_A(B, M) ≃ₗ Hom_B(H^1(L_{B/A}), M) whenever Ω_{B/A} is projective or B is formally unramified over A. (2 declarations; Lichtenbaum & Schlessinger 1967; Illusie 1971)

**Sources**: [Illusie 1971](https://doi.org/10.1007/bfb0059052), *Complexe Cotangent et Déformations I*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Lichtenbaum & Schlessinger 1967](https://doi.org/10.1090/s0002-9947-1967-0209339-1), *The Cotangent Complex of a Morphism*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Première partie*


### Derivation Automorphisms and Torsor Structures on Splittings and Algebra Lifts

`PaperLib.RingTheory.Smooth.Exal.DerivationTorsor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Smooth/Exal/DerivationTorsor.lean) · 88 public theorems · 22 definitions · 1,021 lines

For a commutative `A`-algebra `B`, a `B`-module `M` carrying a compatible `A`-module structure (`[IsScalarTower A B M]`), and a square-zero extension `E : SquareZeroExtension.{w} A B M`, this module establishes the deformation-theoretic dictionary between `A`-derivations, extension automorphisms, splittings, and algebra lifts along algebra towers:

1. **Automorphisms from derivations** (`autOfDerivation`, `isoOfDerivation`, `derivationOfEnd`, `derivationEquivEnd`, `derivationMulEquivAut`, `derivationAddEquivAut`): every `d : Derivation A B M` induces an automorphism `x ↦ x + E.ι (d (E.π x))` of `E`, and every endomorphism `φ : E ⟶ E` arises from a unique derivation characterized by `E.ι (derivationOfEnd φ (E.π x)) = φ.toAlgHom x - x`, identifying `Multiplicative (Derivation A B M) ≃* CategoryTheory.Aut E`.
2. **Torsor of splittings** (`Splitting.mapEquiv`, `Splitting.vadd`, `Splitting.vsub`, `Splitting.instAddTorsor`, `squareZeroSplittingEquiv`): `Derivation A B M` acts freely and transitively on `E.Splitting`, compatibly with morphisms (`Splitting.map_vadd`, `Splitting.vsub_map`) and module pushouts (`Splitting.pushout_vadd`, `Splitting.vsub_pushout`), trivializing `(squareZero A B M).Splitting`.
3. **Torsor of algebra lifts** (`Lift`, `splittingPullbackEquivLift`, `Lift.instAddTorsor`, `nonempty_lift_iff_morphismObstruction_eq_zero`): for a tower `A → T → B`, `A`-algebra lifts `Lift E T` correspond equivariantly to `(E.pullback T).Splitting`, form an `AddTorsor` under `Derivation A T M` when nonempty, and exist iff `E.morphismObstruction T = 0`.
4. **Non-vacuity and contrasting witnesses**: formal differentiation on `Polynomial ℤ` yields nontrivial splitting, lift, and automorphism torsors/groups on `squareZero ℤ (Polynomial ℤ) (Polynomial ℤ)`, whereas `zmodFour` has `Subsingleton (Derivation ℤ (ZMod 2) (ZMod 2))`, `Unique (zmodFour ⟶ zmodFour)`, and `IsEmpty zmodFour.Splitting`.

**Main definitions**

- `PaperLib.SquareZeroExtension.autOfDerivation`, `PaperLib.SquareZeroExtension.isoOfDerivation`, `PaperLib.SquareZeroExtension.derivationOfEnd`, `PaperLib.SquareZeroExtension.derivationEquivEnd`, `PaperLib.SquareZeroExtension.derivationMulEquivAut`, `PaperLib.SquareZeroExtension.derivationAddEquivAut`
- `PaperLib.SquareZeroExtension.Splitting.mapEquiv`, `PaperLib.SquareZeroExtension.Splitting.vadd`, `PaperLib.SquareZeroExtension.Splitting.vsub`, `PaperLib.SquareZeroExtension.Splitting.instAddAction`, `PaperLib.SquareZeroExtension.Splitting.instAddTorsor`, `PaperLib.SquareZeroExtension.squareZeroSplittingEquiv`
- `PaperLib.SquareZeroExtension.Lift`, `PaperLib.SquareZeroExtension.splittingPullbackEquivLift`, `PaperLib.SquareZeroExtension.Lift.instAddAction`, `PaperLib.SquareZeroExtension.Lift.instAddTorsor`

**Main results**

- `PaperLib.SquareZeroExtension.end_comm`, `PaperLib.SquareZeroExtension.aut_mul_comm`
- `PaperLib.SquareZeroExtension.autOfDerivation_injective`, `PaperLib.SquareZeroExtension.pullbackMap_autOfDerivation`, `PaperLib.SquareZeroExtension.pushoutMap_autOfDerivation`
- `PaperLib.SquareZeroExtension.Splitting.map_vadd`, `PaperLib.SquareZeroExtension.Splitting.vsub_map`, `PaperLib.SquareZeroExtension.Splitting.pushout_vadd`, `PaperLib.SquareZeroExtension.Splitting.vsub_pushout`
- `PaperLib.SquareZeroExtension.nonempty_lift_iff_morphismObstruction_eq_zero`
- `PaperLib.SquareZeroExtension.nontrivial_splitting_squareZero_int_polynomial`, `PaperLib.SquareZeroExtension.nontrivial_aut_squareZero_int_polynomial`, `PaperLib.SquareZeroExtension.subsingleton_derivation_int_zmodTwo`, `PaperLib.SquareZeroExtension.instUniqueHomZModFour`, `PaperLib.SquareZeroExtension.isEmpty_splitting_and_unique_hom_zmodFour`, `PaperLib.SquareZeroExtension.isEmpty_lift_zmodFour`

**Literature-linked results**

- *theorem, close match* — Proves commutativity of the automorphism group of a square-zero extension, faithfulness of derivation automorphisms, and obstruction witnesses for non-split thickenings such as ℤ/4ℤ → ℤ/2ℤ. (3 declarations; Grothendieck 1964; Illusie 1971)

**Sources**: [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Première partie*; [Illusie 1971](https://doi.org/10.1007/bfb0059052), *Complexe Cotangent et Déformations I*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Quotient Presentations and Cohomological Smoothness and Étaleness Criteria

`PaperLib.RingTheory.Smooth.Exal.FormallySmooth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Smooth/Exal/FormallySmooth.lean) · 26 public theorems · 9 definitions · 707 lines

Building on `PaperLib.RingTheory.Smooth.Exal.CotangentClassification` and `PaperLib.RingTheory.Smooth.Exal.DerivationTorsor`, this module specializes `TauCeti.Exal` and `Algebra.H1Cotangent` to quotient presentations `A ⧸ J` and establishes the cohomological and splitting characterizations of formal unramifiedness, formal smoothness, and formal étaleness:

1. **Quotient and regular principal presentations**: for any ideal `J : Ideal A`, `PaperLib.Algebra.h1CotangentQuotientEquiv` gives `Algebra.H1Cotangent A (A ⧸ J) ≃ₗ[A ⧸ J] J.Cotangent` and `PaperLib.Exal.quotientEquivHomCotangent` identifies `Exal A (A ⧸ J) M ≃ₗ[A ⧸ J] (J.Cotangent →ₗ[A ⧸ J] M)`, specializing for any regular element `a : A` (`IsRegular a`) to `Exal A (A ⧸ Ideal.span {a}) M ≃ₗ[A ⧸ Ideal.span {a}] M` (`PaperLib.Exal.quotientSpanSingletonEquivOfIsRegular`).
2. **Cohomological characterizations of formal smoothness and formal étaleness**: `PaperLib.Algebra.formallyUnramified_iff_forall_subsingleton_derivation`, `PaperLib.Algebra.formallySmooth_tfae`, and `PaperLib.Algebra.formallyEtale_tfae` equate formal unramifiedness, formal smoothness, and formal étaleness with global vanishing of `Derivation A B -` and `Exal A B -` and existence/uniqueness of square-zero extension splittings.
3. **Explicit contrasting witnesses over `ℤ`**: `Polynomial ℤ` is formally smooth over `ℤ` (`Exal ℤ (Polynomial ℤ) M = 0`) but neither formally unramified nor formally étale, whereas `ZMod 2` is formally unramified over `ℤ` (`Derivation ℤ (ZMod 2) M = 0`) but neither formally smooth nor formally étale (`PaperLib.Exal.zmodTwoLinearEquiv : Exal ℤ (ZMod 2) (ZMod 2) ≃ₗ[ZMod 2] ZMod 2`).

**Main definitions**

- `PaperLib.Ideal.cotangentSquareZero`, `PaperLib.Ideal.quotientSpanSingletonEquivCotangentOfIsRegular`: canonical first-order square-zero extension `A / J² → A / J` and conormal trivialization for regular principal ideals.
- `PaperLib.Algebra.quotientExtension`, `PaperLib.Algebra.h1CotangentQuotientEquiv`: tautological quotient presentation `A → A / J` and identification `H₁(L_{(A/J)/A}) ≃ₗ J / J²`.
- `PaperLib.Exal.quotientEquivHomCotangent`, `PaperLib.Exal.quotientSpanSingletonEquivOfIsRegular`: conormal and regular principal classifications of `Exal A (A ⧸ J) M`.
- `PaperLib.SquareZeroExtension.instSubsingletonSplittingOfFormallyUnramified`, `PaperLib.SquareZeroExtension.instUniqueSplittingOfFormallyEtale`, `PaperLib.Exal.instSubsingletonOfFormallySmooth`, `PaperLib.Derivation.instSubsingletonOfFormallyUnramified`: splitting and vanishing instances for formally smooth, unramified, and étale algebras.
- `PaperLib.Algebra.instFormallyUnramifiedIntZMod`, `PaperLib.Exal.zmodTwoLinearEquiv`, `PaperLib.Exal.instNontrivialZModTwo`: explicit `ℤ`-algebra witness constructions.

**Main results**

- `PaperLib.Algebra.formallyUnramified_iff_forall_subsingleton_derivation`, `PaperLib.Algebra.formallySmooth_tfae`, `PaperLib.Algebra.formallySmooth_iff_forall_subsingleton_exal`, `PaperLib.Algebra.formallySmooth_iff_forall_nonempty_splitting`, `PaperLib.Algebra.formallyEtale_tfae`, `PaperLib.Algebra.formallyEtale_iff_forall_subsingleton_derivation_and_exal`, `PaperLib.Algebra.formallyEtale_iff_forall_unique_splitting`
- `PaperLib.Algebra.formallySmooth_and_not_formallyUnramified_int_polynomial`, `PaperLib.Exal.zmodTwoLinearEquiv_zmodFour`, `PaperLib.Algebra.formallyUnramified_and_not_formallySmooth_int_zmodTwo`

**Literature-linked results**

- *theorem, exact match* — Proves Grothendieck's cohomological criteria characterizing formal unramifiedness, formal smoothness, and formal étaleness via vanishing of Der and Exal. (4 declarations; Grothendieck 1964; Weibel 1994; Matsumura 1987)

**Sources**: [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Première partie*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Lichtenbaum & Schlessinger 1967](https://doi.org/10.1090/s0002-9947-1967-0209339-1), *The Cotangent Complex of a Morphism*


### Base-Ring Change and Grothendieck's Jacobi–Zariski Exact Sequence for `Exal`

`PaperLib.RingTheory.Smooth.Exal.JacobiZariski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Smooth/Exal/JacobiZariski.lean) · 63 public theorems · 31 definitions · 1,097 lines

For a tower of commutative rings `A → B → C` and a `C`-module `M`, this module constructs base-ring restriction and derivation-twisted extensions and proves Grothendieck's six-term Jacobi–Zariski exact sequence:

1. **Base-ring restriction & lift promotion**: `PaperLib.SquareZeroExtension.restrictScalars A` descends to `PaperLib.Exal.restrictScalarsLinearMap A : Exal B C M →ₗ[C] Exal A C M`, while `PaperLib.SquareZeroExtension.ofLift F l` promotes an `A`-extension along `l : Lift F B` to a `B`-extension recovering `F` over `A`.
2. **Derivation-twisted extensions**: `d : Derivation A B M` twists `TrivSqZeroExt C M` via `b ↦ inl (algebraMap B C b) + inr (d b)` into `PaperLib.SquareZeroExtension.ofDerivationTwist`, inducing the `C`-linear connecting homomorphism `PaperLib.Exal.jacobiZariskiConnectingHom : Derivation A B M →ₗ[C] Exal B C M`.
3. **Six-term exactness & base change**: `0 → Der_B(C, M) → Der_A(C, M) → Der_A(B, M) → Exal_B(C, M) → Exal_A(C, M) → Exal_A(B, M)` is unconditionally exact, yielding étale base-change isomorphisms and smooth extension/injectivity corollaries.
4. **Augmentation witness**: along `ℤ → Polynomial ℤ → ℤ` (`f ↦ f.eval 0`), `∂` is a `ℤ`-linear isomorphism sending `f ↦ (Polynomial.derivative f).eval 0` to a nonzero class killed over `ℤ`.

**Main definitions**

- `PaperLib.Derivation.restrictScalarsLinearMap`, `PaperLib.Derivation.restrictScalarsLinearEquivOfFormallyEtale`: base-ring restriction on derivations and its isomorphism for formally étale intermediate algebras.
- `PaperLib.SquareZeroExtension.restrictScalars`, `PaperLib.SquareZeroExtension.restrictScalarsRingEquiv`, `PaperLib.SquareZeroExtension.structureMapLift`, `PaperLib.SquareZeroExtension.restrictScalarsMap`, `PaperLib.SquareZeroExtension.Splitting.restrictScalars`: base-ring restriction for square-zero extensions, morphisms, and splittings.
- `PaperLib.SquareZeroExtension.ofLift`, `PaperLib.SquareZeroExtension.ofLiftRingEquiv`, `PaperLib.SquareZeroExtension.ofLiftRestrictScalarsHom`: promotion of an `A`-extension along a lift `l : Lift F B` to a `B`-extension.
- `PaperLib.SquareZeroExtension.derivationTwistAlgHom`, `PaperLib.SquareZeroExtension.ofDerivationTwist`, `PaperLib.SquareZeroExtension.ofDerivationTwistRingEquiv`: derivation-twisted square-zero extension `C ⊕_d M` attached to `d : Derivation A B M`.
- `PaperLib.Exal.restrictScalars`, `PaperLib.Exal.restrictScalarsLinearMap`, `PaperLib.Exal.jacobiZariskiConnectingHom`, `PaperLib.Exal.restrictScalarsLinearEquivOfFormallyEtale`: base-ring restriction, connecting homomorphism, and formally étale base-change isomorphism on `Exal`.
- `PaperLib.Exal.intEvalZeroAlgebra`, `PaperLib.Exal.jacobiZariskiAugmentationEquiv`, `PaperLib.Exal.evalZeroDerivIntPolynomial`: augmentation-tower witness along `ℤ → Polynomial ℤ → ℤ`.

**Main results**

- `PaperLib.Derivation.injective_restrictScalars`, `PaperLib.Derivation.injective_restrictScalarsLinearMap`, `PaperLib.Derivation.exact_restrictScalars_compAlgebraMap`
- `PaperLib.Exal.algebraMap_smul_eq_smul`, `PaperLib.Exal.exact_compAlgebraMap_jacobiZariskiConnectingHom`, `PaperLib.Exal.exact_jacobiZariskiConnectingHom_restrictScalars`, `PaperLib.Exal.exact_restrictScalars_pullback`
- `PaperLib.Derivation.surjective_compAlgebraMap_of_formallySmooth`, `PaperLib.Exal.injective_pullback_of_formallySmooth`
- `PaperLib.Exal.jacobiZariskiConnectingHom_evalZeroDeriv_ne_zero`

**Literature-linked results**

- *theorem, exact match* — Proves exactness at every joint of Grothendieck's six-term Jacobi-Zariski exact sequence 0 → Der_B(C, M) → Der_A(C, M) → Der_A(B, M) → Exal_B(C, M) → Exal_A(C, M) → Exal_A(B, M). (5 declarations; Grothendieck 1964; Lichtenbaum & Schlessinger 1967; Illusie 1971)

**Sources**: [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Première partie*; [Lichtenbaum & Schlessinger 1967](https://doi.org/10.1090/s0002-9947-1967-0209339-1), *The Cotangent Complex of a Morphism*; [Illusie 1971](https://doi.org/10.1007/bfb0059052), *Complexe Cotangent et Déformations I*


### Module Structure, Functoriality, and the Module Six-Term Exact Sequence for `Exal`

`PaperLib.RingTheory.Smooth.Exal.ModuleStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Smooth/Exal/ModuleStructure.lean) · 75 public theorems · 33 definitions · 1,114 lines

For a commutative `A`-algebra `B` and a `B`-module `M`, `Exal A B M` carries Baer addition, covariant pushout functoriality, and contravariant algebra pullback. This module establishes its module structure, bilinear/semilinear functoriality, and six-term module exact sequence:

1. **Pushout biadditivity**: `pushoutBaerSumHom`, `pushoutNegHom`, `pushoutZeroSplitting`, `pushoutAddHom`, and `pushoutMapNegHom` prove biadditivity of `Exal.map` and `zero_map`.
2. **Module structure & products**: scalars commuting with `B` equip `Exal A B M` with `Module`, upgrade `Exal.map` to `Exal.lmap` and `Exal.congr`, and yield `Exal.prodLinearEquiv`.
3. **Pullback semilinearity**: `baerSumPullbackHom`, `negPullbackHom`, and `pushoutPullbackHom` yield `Exal.pullbackLinearMap` and `Exal.pullbackSemilinearMap` along `A → T → B`.
4. **Six-term module exact sequence**: `SquareZeroExtension.ofModuleExact` and `Exal.connectingHom` fit any short exact sequence `0 → M₁ → M₂ → M₃ → 0` into an exact six-term `B`-linear sequence of derivations and extensions, witnessed nontrivially over `ℤ` and `TrivSqZeroExt ℤ (ZMod 2)`.

**Main definitions**

- `PaperLib.SquareZeroExtension.symmModuleOp`: symmetric right `Bᵐᵒᵖ`-module structure on a `B`-module over a commutative ring `B`.
- `PaperLib.SquareZeroExtension.pushoutBaerSumHom`, `PaperLib.SquareZeroExtension.pushoutNegHom`, `PaperLib.SquareZeroExtension.pushoutZeroSplitting`, `PaperLib.SquareZeroExtension.pushoutAddHom`, `PaperLib.SquareZeroExtension.pushoutMapNegHom`: extension morphisms witnessing biadditivity of pushout.
- `PaperLib.Exal.instSMul`, `PaperLib.Exal.instModule`, `PaperLib.Exal.instIsScalarTower`: canonical module and scalar-tower instances on `Exal A B M`.
- `PaperLib.Exal.lmap`, `PaperLib.Exal.congr`, `PaperLib.Exal.prodLinearEquiv`: `B`-bilinear pushout map, congruence equivalence, and binary product decomposition.
- `PaperLib.SquareZeroExtension.baerSumPullbackHom`, `PaperLib.SquareZeroExtension.negPullbackHom`, `PaperLib.SquareZeroExtension.pushoutPullbackHom`, `PaperLib.Exal.pullbackLinearMap`, `PaperLib.Exal.pullbackSemilinearMap`: compatibility of algebra pullback with Baer operations and pushout.
- `PaperLib.SquareZeroExtension.ofModuleExact`, `PaperLib.SquareZeroExtension.toTrivSqZeroExt`, `PaperLib.SquareZeroExtension.ofModuleExactLift`, `PaperLib.Exal.connectingHom`: pullback extension along a derivation and the `B`-linear connecting homomorphism.

**Main results**

- `PaperLib.SquareZeroExtension.isCentralScalar_symmModuleOp`, `PaperLib.SquareZeroExtension.isScalarTower_symmModuleOp`
- `PaperLib.Exal.map_add`, `PaperLib.Exal.map_neg`, `PaperLib.Exal.add_map`, `PaperLib.Exal.neg_map`, `PaperLib.Exal.zero_map`, `PaperLib.Exal.map_smul`
- `PaperLib.Exal.pullback_add`, `PaperLib.Exal.pullback_neg`, `PaperLib.Exal.pullback_map`, `PaperLib.Exal.pullback_smul`
- `PaperLib.Exal.injective_compDer`, `PaperLib.Exal.exact_compDer_compDer`, `PaperLib.Exal.exact_compDer_connectingHom`, `PaperLib.Exal.exact_connectingHom_lmap`, `PaperLib.Exal.exact_lmap_lmap`, `PaperLib.Exal.connectingHom_trivSqZeroExt_zmodTwo_ne_zero`

**Literature-linked results**

- *theorem, exact match* — Proves exactness of the six-term module sequence 0 → Der_A(B, M') → Der_A(B, M) → Der_A(B, M'') → Exal_A(B, M') → Exal_A(B, M) → Exal_A(B, M'') and exhibits a nonzero connecting map. (3 declarations; Grothendieck 1964; Weibel 1994)

**Sources**: [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Première partie*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Illusie 1971](https://doi.org/10.1007/bfb0059052), *Complexe Cotangent et Déformations I*


### Henselian Section Lifting and Normality Ascent Along Smooth Algebras

`PaperLib.RingTheory.Smooth.Henselian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Smooth/Henselian.lean) · 22 public theorems · 1 definitions · 457 lines

Combining `Algebra.IsStandardSmoothOfRelativeDimension.exists_etale_mvPolynomial` with étale section lifting over Henselian pairs (`TauCeti.HenselianRing.comp_bijective_of_algebra`), this module proves that homomorphisms out of standard smooth `R`-algebras lift along quotients of Henselian pairs `(T, J)`, and that homomorphisms out of arbitrary smooth `R`-algebras into the residue field of a Henselian local `R`-algebra `S` (including any `𝔪_S`-adically complete local `R`-algebra) lift to `S`. Combining local standard-smooth structure (`Algebra.IsSmoothAt.exists_notMem_isStandardSmooth` and `Algebra.IsSmoothAt.exists_notMem_smooth`), polynomial normality (`TauCeti.MvPolynomial.isIntegrallyClosed`), and étale normality ascent (`TauCeti.Algebra.Etale.isDomain_localization_atPrime_of_isIntegrallyClosed` and `TauCeti.Algebra.Etale.isIntegrallyClosed_localization_atPrime_of_isIntegrallyClosed`), we prove Stacks Tag `033C` for smooth morphisms: localizations at smooth primes over integrally closed local domains are integrally closed domains, and smooth integral domains over integrally closed domains are integrally closed.

**Main declarations**

- `TauCeti.HenselianRing.comp_surjective_of_isStandardSmoothOfRelativeDimension`, `TauCeti.HenselianRing.comp_surjective_of_isStandardSmooth`, `TauCeti.HenselianRing.comp_surjective_self_of_isStandardSmoothOfRelativeDimension`, `TauCeti.HenselianRing.comp_surjective_self_of_isStandardSmooth`: section lifting for standard smooth algebras over Henselian pairs.
- `TauCeti.HenselianLocalRing.comp_surjective_of_smooth`, `TauCeti.HenselianLocalRing.comp_surjective_self_of_smooth`, `TauCeti.IsAdicComplete.comp_surjective_of_smooth`, `TauCeti.IsAdicComplete.comp_surjective_self_of_smooth`: residue-field section lifting for smooth algebras over Henselian and adically complete local rings.
- `Algebra.IsSmoothAt.isDomain_localization_atPrime_of_isIntegrallyClosed`, `Algebra.IsSmoothAt.isIntegrallyClosed_localization_atPrime_of_isIntegrallyClosed`, `Algebra.Smooth.isDomain_localization_atPrime_of_isIntegrallyClosed`, `Algebra.Smooth.isIntegrallyClosed_localization_atPrime_of_isIntegrallyClosed`, `Algebra.Smooth.isIntegrallyClosed`, `Algebra.Smooth.isDomain_localization_atPrime_of_localization_under`, `Algebra.Smooth.isIntegrallyClosed_localization_atPrime_of_localization_under`, `Algebra.IsSmoothAt.isDomain_localization_atPrime_of_localization_under`, `Algebra.IsSmoothAt.isIntegrallyClosed_localization_atPrime_of_localization_under`: ascent of integrity and integral closedness at smooth primes (Stacks Tag `033C` for smooth morphisms).
- `TauCeti.HenselianLocalRing.comp_surjective_polynomial_zmod_two_sq`, `TauCeti.HenselianLocalRing.nontrivial_zmod_two_sq_and_comp_surjective_polynomial`, `TauCeti.HenselianLocalRing.not_comp_injective_polynomial_zmod_two_sq`, `TauCeti.HenselianLocalRing.zmodTwoOverFourAlg`, `TauCeti.HenselianLocalRing.not_comp_surjective_zmod_two_over_zmod_two_sq`: nontrivial witnesses for smooth vs non-smooth section lifting over `ZMod (2 ^ 2)`.

**Sources**: [Raynaud 1970](https://doi.org/10.1007/bfb0069571), *Anneaux locaux henséliens*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Milne 1980](https://openalex.org/W2549869366), *Étale Cohomology*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas (Quatrième partie)*


### Colimits of Formally Étale Algebras and Formal Smoothness of Ind-Étale Algebras

`PaperLib.RingTheory.Smooth.IndEtale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Smooth/IndEtale.lean) · 9 public theorems · 5 definitions · 644 lines

This module proves that `Algebra.FormallyUnramified` and `Algebra.FormallyEtale` are closed under arbitrary colimits in `CommAlgCat R` (and hence any colimit of formally étale `R`-algebras is formally smooth over `R`). Unpacking `TauCeti.Algebra.IndEtale`, every ind-étale `R`-algebra—and in particular every Henselization `TauCeti.Henselization.algebra I` and strict Henselization `TauCeti.StrictHenselization.algebra R Ω`—is formally étale and formally smooth over `R`. By contrast, we construct the sequential colimit `Algebra.dyadicPolynomialDiagram` of smooth polynomial algebras `Polynomial ℤ` along `X ↦ 2 * X` whose colimit in `CommAlgCat.{0} ℤ` is `SymmetricAlgebra ℤ (Localization.Away (2 : ℤ))`, which fails to be formally smooth over `ℤ` because `Localization.Away (2 : ℤ)` is not projective over `ℤ`.

**Main declarations**

- `Algebra.FormallyUnramified.of_isColimit`, `Algebra.FormallyUnramified.of_isColimit_algEquiv`, `Algebra.FormallyEtale.of_isColimit`, `Algebra.FormallyEtale.of_isColimit'`, `Algebra.FormallyEtale.of_isColimit_algEquiv`, `Algebra.FormallyEtale.of_isColimit_algEquiv'`, `Algebra.FormallySmooth.of_isColimit_of_formallyEtale`, `Algebra.FormallySmooth.of_isColimit_of_formallyEtale'`, `Algebra.FormallySmooth.of_isColimit_algEquiv_of_formallyEtale`: colimit stability of formal unramifiedness and formal étaleness in `CommAlgCat R`, and deduced formal smoothness.
- `Algebra.IndEtale.formallyEtale`, `Algebra.IndEtale.formallySmooth`, `Algebra.IndEtale.formallyUnramified`, `Algebra.IndEtale.subsingleton_kaehlerDifferential`, `Algebra.IndEtale.subsingleton_h1Cotangent`, `Algebra.IndEtale.henselization_formallyEtale`, `Algebra.IndEtale.henselization_formallySmooth`, `Algebra.IndEtale.henselization_formallyUnramified`, `Algebra.IndEtale.strictHenselization_formallyEtale`, `Algebra.IndEtale.strictHenselization_formallySmooth`, `Algebra.IndEtale.strictHenselization_formallyEtale_separableClosure`, `Algebra.IndEtale.strictHenselization_formallySmooth_separableClosure`: formal étaleness and formal smoothness of ind-étale algebras, Henselizations, and strict Henselizations.
- `Algebra.not_projective_int_localization_away_two`, `Algebra.not_formallySmooth_int_symmetricAlgebra_localization_away_two`, `Algebra.dyadicPolynomialDiagram`, `Algebra.dyadicPolynomialDiagram_def`, `Algebra.dyadicPolynomialDiagram_obj`, `Algebra.dyadicPolynomialDiagram_map_homOfLE_succ`, `Algebra.dyadicPolynomialDiagram_map_homOfLE_succ_X`, `Algebra.smooth_dyadicPolynomialDiagram_obj`, `Algebra.formallySmooth_dyadicPolynomialDiagram_obj`, `Algebra.dyadicPolynomialCocone`, `Algebra.dyadicPolynomialCocone_def`, `Algebra.dyadicPolynomialCocone_pt`, `Algebra.dyadicPolynomialCocone_ι_app`, `Algebra.dyadicPolynomialCocone_ι_app_X`, `Algebra.dyadicPolynomialCoconeIsColimit`, `Algebra.not_formallySmooth_dyadicPolynomialCocone_pt`, `Algebra.exists_colimit_smooth_not_formallySmooth`: sequential colimit of smooth `ℤ`-algebras whose colimit in `CommAlgCat.{0} ℤ` is not formally smooth over `ℤ`.
- `Algebra.formallyEtale_int_rat`, `Algebra.not_etale_int_rat`: nontrivial witness separating ind-étale formally étale algebras from étale algebras over `ℤ`.

**Sources**: [Milne 1980](https://openalex.org/W2549869366), *Étale Cohomology*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas (Quatrième partie)*


### Jacobi--Zariski Split Exactness and Formal Smoothness in Algebra Towers

`PaperLib.RingTheory.Smooth.JacobiZariski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Smooth/JacobiZariski.lean) · 14 public theorems · 3 definitions · 254 lines

For a scalar tower `R → S → T` of commutative rings, the Jacobi--Zariski exact sequence relates `Algebra.H1Cotangent` and the modules of Kähler differentials: `H₁(L_{T/R}) → H₁(L_{T/S}) → T ⊗[S] Ω[S⁄R] → Ω[T⁄R] → Ω[T⁄S] → 0`. This module proves injectivity and split short-exactness of the first fundamental sequence when `T` is formally smooth over `S`, establishes the unconditional converse `Algebra.FormallySmooth S T` from `Algebra.FormallySmooth R T` together with a `T`-linear retraction of `KaehlerDifferential.mapBaseChange R S T` (requiring no smoothness or flatness assumption on `S` over `R`), deduces the tower equivalence when `S` is formally smooth over `R`, and provides nontrivial polynomial and quotient witnesses over `ℤ`.

**Main declarations**

- `KaehlerDifferential.mapBaseChange_injective_of_subsingleton_h1Cotangent`, `KaehlerDifferential.mapBaseChange_injective_of_formallySmooth`: injectivity of `T ⊗[S] Ω[S⁄R] →ₗ[T] Ω[T⁄R]` when `H₁(L_{T/S}) = 0` or `Algebra.FormallySmooth S T`.
- `KaehlerDifferential.exists_retraction_mapBaseChange_of_formallySmooth`, `KaehlerDifferential.retractionMapBaseChangeOfFormallySmooth`, `KaehlerDifferential.equivProdOfFormallySmooth`: `T`-linear left inverse and direct-sum isomorphism `Ω[T⁄R] ≃ₗ[T] (T ⊗[S] Ω[S⁄R]) × Ω[T⁄S]` when `Algebra.FormallySmooth S T`.
- `Algebra.FormallySmooth.of_formallySmooth_of_retraction_mapBaseChange`, `Algebra.FormallySmooth.iff_formallySmooth_and_exists_retraction_mapBaseChange`: unconditional converse from split injectivity of `mapBaseChange` and tower equivalence when `Algebra.FormallySmooth R S`.
- `KaehlerDifferential.mapBaseChange_injective_int_polynomial_bivariate`, `KaehlerDifferential.not_injective_mapBaseChange_int_polynomial_zmod_two`: nontrivial positive and negative witnesses for injectivity of `mapBaseChange` over `ℤ`.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Kunz 1986](https://doi.org/10.1007/978-3-663-14074-0), *Kähler Differentials*; [Illusie 1971](https://doi.org/10.1007/bfb0059052), *Complexe Cotangent et Déformations I*; [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas (Quatrième partie)*; [Quillen 1970](https://doi.org/10.1090/pspum/017/0257068), *On the (co-)homology of commutative rings*


### Smoothness of Laurent Polynomial Algebras

`PaperLib.RingTheory.Smooth.LaurentPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Smooth/LaurentPolynomial.lean) · 4 public theorems · 0 definitions · 96 lines

For any commutative ring `R`, the univariate Laurent polynomial algebra `LaurentPolynomial R` is the principal localization of `Polynomial R` away from `Polynomial.X`. Consequently, `LaurentPolynomial R` is standard smooth of relative dimension `1` (and in particular smooth) over `R`, and for any smooth `R`-algebra `A`, `LaurentPolynomial A` is smooth over `R`.

**Main declarations**

- `PaperLib.isStandardSmoothOfRelativeDimension_laurentPolynomial`: `LaurentPolynomial R` is standard smooth of relative dimension `1` over `R`.
- `PaperLib.isStandardSmooth_laurentPolynomial`: `LaurentPolynomial R` is standard smooth over `R`.
- `PaperLib.smooth_laurentPolynomial`: `LaurentPolynomial R` is smooth over `R`.
- `PaperLib.smooth_laurentPolynomial_of_smooth`: for any smooth `R`-algebra `A`, `LaurentPolynomial A` is smooth over `R`.
- `PaperLib.instSmoothLaurentPolynomial`: scoped `Algebra.Smooth R (LaurentPolynomial A)` instance under `open scoped PaperLib`.

**Literature-linked results**

- *theorem, exact match* — Proves standard smoothness of relative dimension 1 and smoothness for univariate Laurent polynomial algebras over commutative rings and smooth algebras. (5 declarations; Grothendieck & Dieudonné 1967; Bosch, Lütkebohmert & Raynaud 1990)

**Sources**: [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas (Quatrième partie)*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*


### Smooth Algebras of Fixed Relative Dimension and Finite Products

`PaperLib.RingTheory.Smooth.RelativeDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Smooth/RelativeDimension.lean) · 45 public theorems · 4 definitions · 823 lines

Whereas a standard smooth algebra of relative dimension `n` admits a global submersive presentation of dimension `n`, a smooth morphism of schemes of relative dimension `n` corresponds locally on affine opens to commutative algebras covered by standard smooth principal localizations of relative dimension `n`. This module develops `Algebra.SmoothOfRelativeDimension` and `RingHom.SmoothOfRelativeDimension` in arbitrary universes, proves the stalk-rank characterization in terms of `Module.rankAtStalk` on Kähler differentials `Ω[S⁄R]`, deduces uniqueness of relative dimension over nontrivial targets and the equivalence at `n = 0` with étaleness, establishes stability under algebra isomorphisms, composition (`m + n`), base change, and principal localization, and characterizes formal smoothness, smoothness, and relative dimension across finite and binary products of rings. All results are proved under standard Lean axioms.

**Main definitions**

- `Algebra.SmoothOfRelativeDimension`: typeclass for commutative `R`-algebras covered by standard smooth principal localizations of relative dimension `n`.
- `RingHom.SmoothOfRelativeDimension`: ring-homomorphism counterpart via `f.toAlgebra`, shown equivalent to `RingHom.Locally (RingHom.IsStandardSmoothOfRelativeDimension n)` in the same universe (`RingHom.smoothOfRelativeDimension_iff_locally`).

**Main results**

- `Algebra.IsStandardSmoothOfRelativeDimension.of_subsingleton`, `Algebra.SmoothOfRelativeDimension.of_subsingleton`: every subsingleton `R`-algebra is standard smooth (and smooth) of every relative dimension `n : ℕ`.
- `RingHom.SmoothOfRelativeDimension.propertyIsLocal`: smoothness of fixed relative dimension `n` is a target-local property of ring homomorphisms.
- `Algebra.SmoothOfRelativeDimension.smooth`, `Algebra.SmoothOfRelativeDimension.formallySmooth`, `Algebra.SmoothOfRelativeDimension.finitePresentation`, `Algebra.SmoothOfRelativeDimension.flat`: implications from smoothness of relative dimension `n` to smoothness, formal smoothness, finite presentation, and flatness.
- `Algebra.smoothOfRelativeDimension_iff_smooth_and_rankAtStalk`, `Algebra.smoothOfRelativeDimension_iff_smooth_and_finrank_fiber`, `Algebra.SmoothOfRelativeDimension.eq_of_nontrivial`, `Algebra.IsStandardSmoothOfRelativeDimension.eq_of_nontrivial`: stalk-rank and residue-fiber characterizations and uniqueness of relative dimension when `Nontrivial S`.
- `Algebra.etale_iff_smoothOfRelativeDimension_zero`, `RingHom.etale_iff_smoothOfRelativeDimension_zero`: equivalence between étaleness and smoothness of relative dimension `0`.
- `Algebra.SmoothOfRelativeDimension.of_algEquiv`, `Algebra.SmoothOfRelativeDimension.trans`, `Algebra.SmoothOfRelativeDimension.baseChange`, `Algebra.SmoothOfRelativeDimension.localization_away`, `Algebra.SmoothOfRelativeDimension.trans_localization_away`, `Algebra.SmoothOfRelativeDimension.localization_away_trans`: stability under isomorphism, composition (`m + n`), base change, and principal localization.
- `Algebra.FinitePresentation.pi_iff`, `Algebra.FinitePresentation.prod_iff`, `Algebra.Smooth.pi_iff`, `Algebra.FormallySmooth.prod_iff`, `Algebra.Smooth.prod_iff`, `Algebra.smoothOfRelativeDimension_pi_iff`, `Algebra.smoothOfRelativeDimension_prod_iff`: finite and binary product characterizations.
- `Algebra.smooth_and_forall_not_smoothOfRelativeDimension_prod_polynomial`, `Algebra.smooth_and_forall_not_smoothOfRelativeDimension_int_prod_polynomial`: separation witnesses showing `R × Polynomial R` is smooth over `R` yet not smooth of any fixed relative dimension `n` when `Nontrivial R`.

**Sources**: [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Milne 1980](https://openalex.org/W2549869366), *Étale Cohomology*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas (Quatrième partie)*


### Square-Zero Extensions, Exal Vanishing, and Infinitesimal Lift Torsors

`PaperLib.RingTheory.Smooth.SquareZero` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Smooth/SquareZero.lean) · 59 public theorems · 21 definitions · 934 lines

Let `R` be a commutative ring and `A` be a commutative `R`-algebra. This module connects `Algebra.FormallySmooth R A`, `TauCeti.SquareZeroExtension`, `TauCeti.Exal`, and derivations into square-zero ideals:

1. **Square-Zero Ideals and Infinitesimal Lift Fibers**: For an ideal `I ≤ B` with `I ^ 2 = ⊥`, `Ideal.cotangentEquivOfSqZero` gives `I ≃ₗ[B] I.Cotangent`, `Ideal.moduleQuotientOfSqZero` equips `I` with its `(B ⧸ I)`-module structure, and `TauCeti.SquareZeroExtension.ofSqZeroIdeal` builds `0 → I / I² → B → B / I → 0`. For `f : A →ₐ[R] B ⧸ I`, `AlgHom.liftSet` and `AlgHom.InfinitesimalLift` model the lift fiber.
2. **Exal Characterization of Formal Smoothness and Derivation Torsor**: When `Algebra.FormallySmooth R A` holds, every square-zero extension of `A` over `R` splits (`TauCeti.SquareZeroExtension.splittingOfFormallySmooth`), `TauCeti.Exal R A M` is a subsingleton (`TauCeti.Exal.subsingleton_of_formallySmooth`), and morphism obstructions vanish. Conversely, `Algebra.FormallySmooth.iff_forall_subsingleton_exal` and `Algebra.FormallySmooth.iff_forall_nonempty_splitting` characterize formal smoothness via `TauCeti.Exal R A M` and extension splittings. For `I ^ 2 = ⊥`, `Derivation R A I` acts freely and transitively on `f.InfinitesimalLift I` (`AlgHom.InfinitesimalLift.vadd`, `AlgHom.InfinitesimalLift.vsub`, `AlgHom.InfinitesimalLift.existsUnique_vadd_eq`), forming an `AddTorsor` whenever nonempty (`AlgHom.InfinitesimalLift.addTorsorOfFormallySmooth`).
3. **Non-Degenerate Witnesses**: The canonical non-split extension `TauCeti.SquareZeroExtension.zmodFour` (`0 → ZMod 2 → ZMod 4 → ZMod 2 → 0`, via `TauCeti.SquareZeroExtension.zmodFour_extensionClass_ne_zero`) witnesses `Nontrivial (TauCeti.Exal ℤ (ZMod 2) (ZMod 2))` and `¬ Algebra.FormallySmooth ℤ (ZMod 2)`, while `ℤ[X]` over `ℤ` has trivial `Exal` and an infinite (`Nontrivial`) lift fiber into `TrivSqZeroExt ℤ[X] ℤ[X]`.

**Main declarations**

- `Ideal.cotangentEquivOfSqZero`, `Ideal.moduleQuotientOfSqZero`, `Ideal.isScalarTower_quotient_of_sqZero`, `Ideal.cotangentLinearEquivOfSqZero`: canonical `B`-linear and `(B ⧸ I)`-linear identifications `I ≃ I.Cotangent` when `I ^ 2 = ⊥`.
- `TauCeti.SquareZeroExtension.ofSqZeroIdeal`: canonical square-zero extension `0 → I.Cotangent → B → B ⧸ I → 0` associated to `I ≤ B` with `I ^ 2 = ⊥`.
- `AlgHom.liftSet`, `AlgHom.InfinitesimalLift`, `AlgHom.InfinitesimalLift.equivLiftSet`: set and bundled type of `R`-algebra lifts `g : A →ₐ[R] B` of `f : A →ₐ[R] B ⧸ I`.
- `TauCeti.SquareZeroExtension.splittingOfFormallySmooth`, `TauCeti.SquareZeroExtension.nonempty_splitting_of_formallySmooth`, `TauCeti.Exal.subsingleton_of_formallySmooth`, `TauCeti.Exal.eq_zero_of_formallySmooth`, `TauCeti.SquareZeroExtension.morphismObstruction_eq_zero_of_formallySmooth`, `TauCeti.SquareZeroExtension.exists_lift_of_formallySmooth`: splittings, `Exal` vanishing, and obstruction vanishing for formally smooth algebras.
- `Algebra.FormallySmooth.iff_forall_subsingleton_exal`, `Algebra.FormallySmooth.iff_forall_subsingleton_exal'`, `Algebra.FormallySmooth.iff_forall_nonempty_splitting`: `Exal` and splitting criteria for `Algebra.FormallySmooth R A`.
- `AlgHom.InfinitesimalLift.vadd`, `AlgHom.InfinitesimalLift.vsub`, `AlgHom.InfinitesimalLift.existsUnique_vadd_eq`, `AlgHom.InfinitesimalLift.addAction`, `AlgHom.InfinitesimalLift.addTorsorOfNonempty`, `AlgHom.InfinitesimalLift.addTorsorOfFormallySmooth`, `AlgHom.InfinitesimalLift.equivDerivationOfBase`, `AlgHom.InfinitesimalLift.equivKaehlerLinearMapOfBase`: derivation torsor and `Ω[A⁄R]` bridge on `f.InfinitesimalLift I`.
- `TauCeti.Exal.nontrivial_int_zmod_two`, `Algebra.nontrivial_exal_and_not_formallySmooth_int_zmod_two`, `TauCeti.Exal.subsingleton_int_polynomial`, `AlgHom.InfinitesimalLift.polyIntLiftOfPoly`, `AlgHom.InfinitesimalLift.infinite_polyIntBaseMap`, `AlgHom.InfinitesimalLift.nontrivial_polyIntBaseMap`: non-degenerate witnesses.

**Sources**: [Illusie 1971](https://doi.org/10.1007/bfb0059052), *Complexe Cotangent et Déformations I*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Kunz 1986](https://doi.org/10.1007/978-3-663-14074-0), *Kähler Differentials*; [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas (Quatrième partie)*; [Quillen 1970](https://doi.org/10.1090/pspum/017/0257068), *On the (co-)homology of commutative rings*


### Smoothness, Augmentation Cotangent Modules, and Kähler Differentials of Symmetric Algebras

`PaperLib.RingTheory.Smooth.SymmetricAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Smooth/SymmetricAlgebra.lean) · 39 public theorems · 7 definitions · 616 lines

For an `R`-module `M`, the symmetric algebra `SymmetricAlgebra R M` is the coordinate ring of the linear scheme dual to `M`. Building on `Mathlib.LinearAlgebra.SymmetricAlgebra.Basic`, `Mathlib.LinearAlgebra.SymmetricAlgebra.Basis`, `TauCeti.LinearAlgebra.SymmetricAlgebra.Derivation.Basic`, `TauCeti.LinearAlgebra.SymmetricAlgebra.FiniteType`, and `TauCeti.RingTheory.Ideal.Cotangent.Smooth`, this module develops the zero-section augmentation ideal, the first-order degree-one projection via the trivial square-zero extension, the canonical isomorphisms for the augmentation conormal module and for the module of Kähler differentials, and the exact module-theoretic characterizations of finite type, formal smoothness, smoothness, and standard smoothness of fixed relative dimension.

**Main declarations**

- `SymmetricAlgebra.augmentationIdeal`: the augmentation ideal `RingHom.ker (SymmetricAlgebra.algebraMapInv).toRingHom` of `SymmetricAlgebra R M` over a commutative semiring `R`, together with `SymmetricAlgebra.augmentationIdeal_def`, `SymmetricAlgebra.mem_augmentationIdeal_iff`, `SymmetricAlgebra.ι_mem_augmentationIdeal`, `SymmetricAlgebra.algebraMap_mem_augmentationIdeal_iff`, `SymmetricAlgebra.one_mem_augmentationIdeal_iff`, and `SymmetricAlgebra.augmentationIdeal_eq_span_range_ι`.
- `SymmetricAlgebra.linearProj`: the `R`-linear degree-one projection `SymmetricAlgebra R M →ₗ[R] M` induced via the trivial square-zero extension `TrivSqZeroExt R M` over a commutative semiring `R`, together with `SymmetricAlgebra.linearProj_def`, `SymmetricAlgebra.linearProj_ι`, `SymmetricAlgebra.linearProj_comp_ι`, `SymmetricAlgebra.linearProj_algebraMap`, `SymmetricAlgebra.linearProj_one`, and `SymmetricAlgebra.linearProj_mul`.
- `SymmetricAlgebra.toKaehlerLinearMap`, `SymmetricAlgebra.kaehlerEquiv`: the canonical `SymmetricAlgebra R M`-linear comparison map and isomorphism `(SymmetricAlgebra R M ⊗[R] M) ≃ₗ[SymmetricAlgebra R M] Ω[SymmetricAlgebra R M⁄R]`, with `SymmetricAlgebra.toKaehlerLinearMap_def`, `SymmetricAlgebra.toKaehlerLinearMap_tmul`, `SymmetricAlgebra.kaehlerEquiv_toLinearMap`, `SymmetricAlgebra.kaehlerEquiv_tmul`, and `SymmetricAlgebra.kaehlerEquiv_symm_D_ι`.
- `SymmetricAlgebra.sub_algebraMapInv_sub_ι_linearProj_mem_sq`, `SymmetricAlgebra.linearProj_eq_zero_of_mem_augmentationIdeal_sq`, `SymmetricAlgebra.augmentationCotangentEquiv`: the first-order Taylor congruence modulo `augmentationIdeal R M ^ 2`, vanishing of `linearProj` on `augmentationIdeal R M ^ 2`, and the canonical `R`-linear isomorphism `(augmentationIdeal R M).Cotangent ≃ₗ[R] M`, with `SymmetricAlgebra.augmentationCotangentEquiv_def`, `SymmetricAlgebra.augmentationCotangentEquiv_toCotangent`, and `SymmetricAlgebra.augmentationCotangentEquiv_symm_apply`.
- `SymmetricAlgebra.instFormallySmooth`, `SymmetricAlgebra.projective_of_formallySmooth`, `SymmetricAlgebra.formallySmooth_iff`: `SymmetricAlgebra R M` is formally smooth over `R` if and only if `M` is projective over `R`.
- `SymmetricAlgebra.moduleFinite_of_finiteType`, `SymmetricAlgebra.finiteType_iff`: `SymmetricAlgebra R M` is of finite type over a commutative semiring `R` if and only if `M` is finitely generated over `R`.
- `SymmetricAlgebra.instSmoothOfProjective`, `SymmetricAlgebra.smooth_iff`, `SymmetricAlgebra.smooth_iff_projective_and_finitePresentation`: `SymmetricAlgebra R M` is smooth over `R` if and only if `M` is finitely generated (equivalently, finitely presented) and projective over `R`.
- `SymmetricAlgebra.isStandardSmoothOfRelativeDimension_of_basis`, `SymmetricAlgebra.isStandardSmoothOfRelativeDimension_of_basis_fin`: a finite `R`-basis `b` of `M` equips `SymmetricAlgebra R M` with standard smoothness of relative dimension `Nat.card ι` (and `n` for `ι = Fin n`).
- `SymmetricAlgebra.prodFirstIdeal`, `SymmetricAlgebra.instProjectiveProdFirstIdeal`, `SymmetricAlgebra.instModuleFiniteProdFirstIdeal`, `SymmetricAlgebra.smooth_prodFirstIdeal`, `SymmetricAlgebra.not_free_prodFirstIdeal`, `SymmetricAlgebra.finitePresentation_int_zmod_two`, `SymmetricAlgebra.not_formallySmooth_int_zmod_two`, `SymmetricAlgebra.not_smooth_int_zmod_two`: nontrivial witnesses separating finitely generated projective smooth symmetric algebras from free modules over `ℤ × ℤ`, and finitely presented torsion modules from formal smoothness over `ℤ`.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Kunz 1986](https://doi.org/10.1007/978-3-663-14074-0), *Kähler Differentials*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas (Quatrième partie)*; [Bass, Connell & Wright 1976](https://doi.org/10.1007/bf01403135), *Locally polynomial algebras are symmetric algebras*


