# Krull

Area `PaperLib.RingTheory.Krull` of DeepMind's PaperLib: 3 modules, 116 public theorems, 25 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CohenSeidenberg/PrimeChainDimension` | 38 | Cohen–Seidenberg Chain Theorems, Prime Heights, and Krull Dimension |
| `HeightOneLocalization` | 2 | Height-One Prime Localizations of Krull Domains |
| `LazardHopfAlgebroidLogInterop/LazardCoordinateHopfAlgebroidMvLogBridge` | 76 | Lazard Hopf Algebroid, Graded Coherence, and Multivariate Logarithm Bridge |

### Cohen–Seidenberg Chain Theorems, Prime Heights, and Krull Dimension

`PaperLib.RingTheory.Krull.CohenSeidenberg.PrimeChainDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Krull/CohenSeidenberg/PrimeChainDimension.lean) · 38 public theorems · 7 definitions · 852 lines

This module provides universe-polymorphic commutative algebra results in `RingTheory.KrullPrueferHomol` built directly on Mathlib's canonical `Ideal.height` and `ringKrullDim`:

1. **Prime height API on `PrimeSpectrum R`**: `primeHeight p = p.asIdeal.height`, order-height identification, monotonicity, domain zero-prime height, and the supremum identity `(⨆ p : PrimeSpectrum R, primeHeight p : WithBot ℕ∞) = ringKrullDim R`.
2. **Pairwise and `LTSeries` Cohen–Seidenberg theorems**: Lying-Over, Incomparability, Going-Up, and Going-Down (both for integrally closed integral domain extensions and for flat algebras), together with strictly ascending prime chain lifting and descending with pointwise `Ideal.LiesOver` correspondence.
3. **Prime heights, dimension invariance, localization, and quotients**: contraction upper bound `P.height ≤ (P.under R).height` for arbitrary integral algebras, height equality for integral extensions of domains over an integrally closed base, Krull dimension invariance for faithful integral algebras, injective integral ring homomorphisms, and quotients `ringKrullDim (S ⧸ P) = ringKrullDim (R ⧸ P.under R)`, localization height invariance `ht(p R_M) = ht(p)` and `dim R_p = ht(p)`, localization and quotient Krull dimension bounds, `ht(p) + dim(R ⧸ p) ≤ dim R`, and the strict quotient height drop `(p.map (Ideal.Quotient.mk q)).height + 1 ≤ p.height` for nonzero ideals `q ≤ p` in a domain.
4. **Seidenberg's polynomial-ring Krull dimension sandwich and exact equalities**: `1 + ringKrullDim R ≤ ringKrullDim R[X] ≤ 1 + 2 * ringKrullDim R`, together with exact `1 + ringKrullDim` formulas for Noetherian rings, multivariable polynomial rings, fields, principal ideal domains, valuation domains, and domains whose maximal localizations are valuation rings (Prüfer domains).
5. **Concrete non-degenerate and sharpness witnesses**: `ℤ` and `ℤ[X]` with `(Ideal.span {(2 : ℤ)}).height = 1`, and Seidenberg's 1-dimensional local domain `A_ℚ` satisfying `ringKrullDim V = 1` and `ringKrullDim V[X] = 1 + 2 * ringKrullDim V`.

**Main Declarations**

- **Prime height API**: `primeHeight`, `primeHeight_def`, `primeHeight_eq_orderHeight`, `primeHeight_mono`, `primeHeight_le_ringKrullDim`, `primeHeight_bot_of_isDomain`, `ringKrullDim_eq_iSup_primeHeight`.
- **Pairwise & chain Cohen–Seidenberg**: `cohenSeidenberg_lyingOver`, `cohenSeidenberg_incomparability`, `cohenSeidenberg_goingUp`, `goingDown_of_integrallyClosed_domain`, `goingDown_of_flat`, `cohenSeidenberg_goingUp_ltSeries`, `cohenSeidenberg_lyingOver_ltSeries`, `goingDown_ltSeries_of_integrallyClosed_domain`, `goingDown_ltSeries_of_flat`.
- **Prime heights, dimension invariance, localization, and quotients**: `height_le_height_under_of_isIntegral`, `height_under_eq_of_integrallyClosed_domain`, `cohenSeidenberg_krullDim_eq_of_integral`, `cohenSeidenberg_krullDim_eq_of_injective`, `cohenSeidenberg_krullDim_quotient_eq_of_integral`, `height_map_localization_eq`, `height_comap_localization_eq`, `ringKrullDim_localization_atPrime_eq_height`, `ringKrullDim_localization_le`, `ringKrullDim_quotient_le`, `height_map_quotient_le`, `ringKrullDim_quotient_add_height_le`, `height_map_quotient_add_one_le_of_domain`.
- **Polynomial Krull dimension**: `krullDim_polynomialRing_bounds`, `krullDim_polynomialRing_of_noetherian`, `krullDim_mvPolynomial_of_noetherian`, `krullDim_polynomialRing_of_field`, `krullDim_mvPolynomial_of_field`, `krullDim_polynomialRing_of_pid`, `krullDim_polynomialRing_of_valuationRing`, `krullDim_polynomialRing_of_valuation_localizations`.
- **Concrete and sharpness witnesses**: `krullDim_int_and_polynomial_example`, `seidenberg_polynomial_upperBound_sharp_example`.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Cohen & Seidenberg 1946](https://doi.org/10.1090/s0002-9904-1946-08552-3), *Prime ideals and integral dependence*; [Seidenberg 1953](https://doi.org/10.2140/pjm.1953.3.505), *A note on the dimension theory of rings*


### Height-One Prime Localizations of Krull Domains

`PaperLib.RingTheory.Krull.HeightOneLocalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Krull/HeightOneLocalization.lean) · 2 public theorems · 0 definitions · 194 lines

This module establishes the classical theorem that localizing a Krull domain (in the defining-family formulation `Ring.IsKrullDomain`) at any prime ideal of Krull height one yields a discrete valuation ring, without assuming that the base ring is Noetherian. All results are proved under standard Lean axioms.

**Main results**

- `PaperLib.Krull.isDiscreteValuationRing_of_isLocalization_atPrime_of_isKrullDomain`: Every height-one prime localization `O` of a Krull domain `Λ` is a discrete valuation ring.
- `PaperLib.Krull.isDiscreteValuationRing_atPrime_of_isKrullDomain`: Specialization to the canonical localization `Localization.AtPrime P`.

**Sources**: [Griffin 1968](https://doi.org/10.1515/crll.1968.229.1), *Rings of Krull type*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Lazard Hopf Algebroid, Graded Coherence, and Multivariate Logarithm Bridge

`PaperLib.RingTheory.Krull.LazardHopfAlgebroidLogInterop.LazardCoordinateHopfAlgebroidMvLogBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Krull/LazardHopfAlgebroidLogInterop/LazardCoordinateHopfAlgebroidMvLogBridge.lean) · 76 public theorems · 18 definitions · 1,396 lines

This module unifies the graded Hopf algebroid `(L, Γ)` of strict coordinate changes (`TauCeti.LazardRing` with `Γ = MvPolynomial ℕ+ TauCeti.LazardRing`), the 1-dimensional formal logarithm (`FormalGroup.logIso`), and the multivariate formal logarithm and endomorphism ring classification (`MvFormalGroup.logIso`, `MvFormalGroup.endMatrixRingEquiv`):

1. **Hopf algebroid coherence and functor-of-points groupoid**: counit, conjugation/antipode, and coassociativity laws (`hopfAlgebroid_counit_coproduct_id`, `hopfAlgebroid_conjugation_involution`, `hopfAlgebroid_coproduct_coassoc`); cast-free `pointStrictIso f`; groupoid operations `idPoint`, `invPoint`, and `composePoint`.
2. **Graded Hopf algebroid**: degree preservation along graded classifying maps (`gradedCoordinateChange_preserves_degree`), `map_rightUnit_mem_coordinateTensorGrading`, graded groupoid maps (`gradedIdPoint`, `gradedInvPoint`, `gradedComposePoint`), and height-ideal invariance (`gradedPoint_heightIdeal_invariant`).
3. **1-D to `Unit`-indexed multivariate bridge**: `formalGroupEquivMvUnit`, `formalGroupHomEquivMvUnit`, `formalGroupEndRingEquivMvUnit`, `formalGroupIsoEquivMvUnit`, and over commutative `ℚ`-algebras `K`: `toMvFormalGroup_logSeries`, `toMvFormalGroup_expSeries`, `formalGroupIsoEquivMvUnit_logIso`, `rationalLazard_logarithm_strictIsoAdditive`, `unitMatrixRingEquiv`, `rationalOneDimEndRingEquiv`, and `mvAdditiveEndRing_equiv_matrixRing`.
4. **Non-vacuity witnesses**: concrete witnesses over `ℤ` (`𝔾ₘ` with `X + X^2`) and `ℚ` (`MvFormalGroup.twistQuad ℚ`, `𝔾ₘ`, and `Matrix (Fin 2) (Fin 2) ℚ`).

**Public declarations** (extracted from source; the module docstring lists none)

`hopfAlgebroid_counit_coproduct_id`, `hopfAlgebroid_conjugation_involution`, `hopfAlgebroid_coproduct_coassoc`, `pointStrictIso`, `pointStrictIso_toHom_toPowerSeries`, `pointStrictIso_invHom_toPowerSeries`, `idPoint`, `idPoint_def`, `idPoint_comp_C`, `idPoint_comp_rightUnit`, `map_idPoint_universalStrictCoordinate`, `invPoint`, `invPoint_def`, `invPoint_comp_C`, `invPoint_comp_rightUnit`, `map_invPoint_universalStrictCoordinate`, `invPoint_invPoint`, `composePoint`, `composePoint_def`, `composePoint_comp_C`, `composePoint_comp_rightUnit`, `map_composePoint_universalStrictCoordinate`, `composePoint_idPoint_left`, `composePoint_idPoint_right`, `composePoint_invPoint_left`, `composePoint_invPoint_right`, `composePoint_assoc`, `pointStrictIso_idPoint`, `pointStrictIso_invPoint`, `pointStrictIso_composePoint`, `ringHom_comp_idPoint`, `ringHom_comp_invPoint`, `ringHom_comp_composePoint`, `gradedCoordinateChange_preserves_degree`, `map_rightUnit_mem_coordinateTensorGrading`, `map_rightUnit_mem_coordinateTensorGrading_iff`, `gradedIdPoint`, `gradedIdPoint_toRingHom`, `gradedInvPoint`, `gradedInvPoint_toRingHom` …

**Sources**: [Ravenel 2003](https://doi.org/10.1090/chel/347), *Complex Cobordism and Stable Homotopy Groups of Spheres*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lazard 1955](https://doi.org/10.24033/bsmf.1462), *Sur les groupes de Lie formels à un paramètre*


