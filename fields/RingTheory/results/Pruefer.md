# Pruefer

Area `PaperLib.RingTheory.Pruefer` of DeepMind's PaperLib: 2 modules, 48 public theorems, 0 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BezoutDistributive/PrueferChineseFlatness` | 27 | Prüfer Invertibility, Ideal Distributivity, Chinese Remainder, and Flatness |
| `GaussContentJensenDist/GaussContentPruefer` | 21 | Dedekind–Mertens Content Lemma, McCoy's Theorem, and Prüfer Domain Equivalences |

### Prüfer Invertibility, Ideal Distributivity, Chinese Remainder, and Flatness

`PaperLib.RingTheory.Pruefer.BezoutDistributive.PrueferChineseFlatness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Pruefer/BezoutDistributive/PrueferChineseFlatness.lean) · 27 public theorems · 0 definitions · 1,393 lines

This module develops the multiplicative ideal theory of Prüfer domains via Mathlib's canonical fractional-ideal invertibility condition for nonzero finitely generated ideals and its relation to Bézout domains (`IsBezout`), culminating in Jensen's nine-fold characterization theorem (using Mathlib's canonical `Polynomial.contentIdeal` for Gauss's content-ideal multiplicativity), ideal arithmetic identities, flatness of torsion-free modules, overring permanence, polynomial Krull dimension, and the Dedekind domain equivalence.

**Main Declarations**

- `RingTheory.KrullPrueferHomol.pruefer_invertible_iff_fractionRing`, `RingTheory.KrullPrueferHomol.pruefer_invertible_of_isBezout`, `RingTheory.KrullPrueferHomol.pruefer_invertible_of_valuationRing`, `RingTheory.KrullPrueferHomol.pruefer_invertible_of_isDedekindDomain`: fraction-field independence and Bézout/valuation/Dedekind sufficiency for fractional-ideal invertibility.
- `RingTheory.KrullPrueferHomol.pruefer_tfae_invertible_distributive_chinese`: Jensen's nine-fold characterization via fractional-ideal invertibility of nonzero finitely generated ideals, two-generated invertibility, prime and maximal valuation localizations, ideal lattice distributivity, colon-ideal distributivity over finitely generated ideals, the finite Chinese remainder property, integral closure with `a * b = r * a ^ 2 + s * b ^ 2`, and Gauss's content-ideal multiplicativity `Polynomial.contentIdeal (f * g) = Polynomial.contentIdeal f * Polynomial.contentIdeal g`.
- `RingTheory.KrullPrueferHomol.pruefer_flat_iff_torsion_eq_bot`, `RingTheory.KrullPrueferHomol.pruefer_flat_iff_isTorsionFree`, `RingTheory.KrullPrueferHomol.pruefer_flat_ideal`, `RingTheory.KrullPrueferHomol.pruefer_overring_invertible`, `RingTheory.KrullPrueferHomol.pruefer_krullDim_polynomialRing`, `RingTheory.KrullPrueferHomol.pruefer_noetherian_iff_dedekind`: flatness criteria, overring permanence, univariate polynomial Krull dimension `dim R[X] = 1 + dim R`, and Dedekind equivalence.
- Concrete positive and negative separation witnesses on `ℤ`, `ℚ`, `ℤ[X]`, and `MvPolynomial (Fin 2) ℚ`.
- All results are proved from standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Jensen's characterizations of Prüfer domains via local valuation rings, ideal-lattice distributivity, colon-ideal identities, and the generalized Chinese remainder theorem (8 declarations; Jensen 1963)
- *theorem, exact match* — Multiplicative ideal theory of Prüfer domains: Gauss content multiplicativity, flatness iff torsion-free, overrings, polynomial Krull dimension, and Dedekind iff Noetherian (7 declarations; Gilmer 1968)

**Sources**: [Fuchs & Salce 2000](https://doi.org/10.1090/surv/084), *Modules over Non-Noetherian Domains*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Jensen 1963](https://doi.org/10.7146/math.scand.a-10691), *On Characterizations of Prüfer Rings.*; [Gilmer 1968](https://openalex.org/W1551345846), *Multiplicative ideal theory*


### Dedekind–Mertens Content Lemma, McCoy's Theorem, and Prüfer Domain Equivalences

`PaperLib.RingTheory.Pruefer.GaussContentJensenDist.GaussContentPruefer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Pruefer/GaussContentJensenDist/GaussContentPruefer.lean) · 21 public theorems · 0 definitions · 1,283 lines

This module develops the Dedekind–Mertens polynomial content lemma over an arbitrary commutative ring, deduces McCoy's characterization of zero-divisors in polynomial rings, and establishes classical Gauss–Gilmer–Jensen equivalences characterizing Prüfer domains directly in terms of Mathlib's canonical valuation-ring localization predicate `∀ (M : Ideal R) [M.IsMaximal], ValuationRing (Localization.AtPrime M)` (without introducing a duplicate `IsPruferDomain` carrier):

1. Localizations at all maximal ideals are valuation rings iff localizations at all prime ideals are valuation rings, together with stability under Bézout domains, valuation rings, fields, ring equivalences, and localizations.
2. Full Dedekind–Mertens content lemma `c(f)^{deg g + 1} c(g) = c(f)^{deg g} c(f g)` over any commutative ring and McCoy's zero-divisor theorem.
3. Gauss–Gilmer content multiplicativity `(f * g).contentIdeal = f.contentIdeal * g.contentIdeal`.
4. Jensen's ideal-lattice distributivity `I ⊓ (J ⊔ K) = (I ⊓ J) ⊔ (I ⊓ K)` and the sum–intersection identity `(I ⊔ J) * (I ⊓ J) = I * J`.
5. Jensen's Chinese Remainder Theorem characterization (finite pairwise-compatible congruence solvability and the 3-ideal equivalence), plus concrete positive and sharpness witnesses on `ℤ`, `ℚ`, and `ℤ[X]`.

**Main declarations**

- `RingTheory.GaussSymbolicHigman.forall_maximal_valuationRing_iff_forall_prime`, `RingTheory.GaussSymbolicHigman.valuationRing_atPrime_of_forall_maximal`, `RingTheory.GaussSymbolicHigman.forall_maximal_valuationRing_of_isBezout`, `RingTheory.GaussSymbolicHigman.forall_maximal_valuationRing_of_valuationRing`, `RingTheory.GaussSymbolicHigman.forall_maximal_valuationRing_of_field`, `RingTheory.GaussSymbolicHigman.forall_maximal_valuationRing_of_ringEquiv`, `RingTheory.GaussSymbolicHigman.forall_maximal_valuationRing_iff_of_ringEquiv`, `RingTheory.GaussSymbolicHigman.forall_maximal_valuationRing_of_isLocalization`, `RingTheory.GaussSymbolicHigman.forall_maximal_valuationRing_localization`: Structural permanence of the Prüfer valuation-localization condition across prime localizations, Bézout domains, valuation rings, fields, ring isomorphisms, and localizations.
- `RingTheory.GaussSymbolicHigman.dedekindMertens_polynomialContent_lemma`, `RingTheory.GaussSymbolicHigman.mccoy_isZeroDivisor_iff`: Dedekind–Mertens polynomial content lemma over arbitrary commutative rings and McCoy's theorem.
- `RingTheory.GaussSymbolicHigman.prueferDomain_iff_gaussContentMultiplicative`, `RingTheory.GaussSymbolicHigman.prueferDomain_iff_idealLatticeDistributive`, `RingTheory.GaussSymbolicHigman.prueferDomain_iff_sup_mul_inf_eq_mul`, `RingTheory.GaussSymbolicHigman.chineseRemainder_finset_of_forall_maximal_valuationRing`, `RingTheory.GaussSymbolicHigman.prueferDomain_iff_chineseRemainder_three`, `RingTheory.GaussSymbolicHigman.prueferDomain_tfae`: Gauss–Gilmer content multiplicativity, Jensen's ideal-lattice distributivity, sum–intersection product, Jensen's finite and 3-ideal Chinese Remainder Theorem, and 5-way TFAE.
- `RingTheory.GaussSymbolicHigman.forall_maximal_valuationRing_int`, `RingTheory.GaussSymbolicHigman.forall_maximal_valuationRing_rat`, `RingTheory.GaussSymbolicHigman.not_forall_maximal_valuationRing_polynomial_int`, `RingTheory.GaussSymbolicHigman.exists_crt_three_failure_polynomial_int`: Positive, negative, and sharpness witnesses on `ℤ`, `ℚ`, and `ℤ[X]`.

**Literature-linked results**

- *theorem, exact match* — Dedekind–Mertens polynomial content identity c(f)^{deg g} c(fg) = c(f)^{deg g + 1} c(g) and equivalence of Prüfer domains with Gauss content multiplicativity c(fg) = c(f)c(g) (2 declarations; Arnold & Gilmer 1970)
- *theorem, exact match* — McCoy's theorem: a polynomial over a commutative ring is a zero-divisor iff it is annihilated by a nonzero scalar (1 declaration; McCoy 1942)
- *theorem, exact match* — Equivalence of Prüfer domains with ideal-lattice distributivity, (I+J)(I∩J)=IJ, and 3-ideal Chinese remainder consistency (5 declarations; Jensen 1963)

**Sources**: [Gilmer 1968](https://openalex.org/W1551345846), *Multiplicative ideal theory*; [Fuchs & Salce 2000](https://doi.org/10.1090/surv/084), *Modules over Non-Noetherian Domains*; [Arnold & Gilmer 1970](https://doi.org/10.1090/s0002-9939-1970-0252360-3), *On the Contents of Polynomials*; [McCoy 1942](https://doi.org/10.1080/00029890.1942.11991226), *Remarks on Divisors of Zero*; [Jensen 1963](https://doi.org/10.7146/math.scand.a-10691), *On Characterizations of Prüfer Rings.*


