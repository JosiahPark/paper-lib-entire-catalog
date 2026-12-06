# Henselian

Area `PaperLib.RingTheory.Henselian` of DeepMind's PaperLib: 18 modules, 404 public theorems, 86 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Azumaya` | 45 | Picard Injectivity, Local Morita Corners, and Azumaya-Brauer Rigidity over Henselian Rings |
| `Comparability` | 7 | Comparability of Henselian Valuations and Separably Closed Residue Fields |
| `CompleteValuation` | 2 | Henselianity of Valuation Subrings of Complete Ultrametric Fields |
| `GreenbergApproximation/Basic` | 11 | Base Cases, Smooth Henselian Lifting, and Sharpness Counterexamples for Greenberg Approximation |
| `GreenbergApproximation/Defs` | 13 | The Greenberg Approximation Property and Finitely Presented Algebra Lifting |
| `GreenbergApproximation/MoretBailly` | 4 | Moret-Bailly's Greenberg Approximation Theorem |
| `LocalAlgebra/Basic` | 19 | Non-Monic Hensel Lifting and Integral Local Permanence over Henselian Local Rings |
| `LocalAlgebra/Characterization` | 4 | Finite-Algebra Characterizations of Henselian Local Rings |
| `LocalAlgebra/Decomposition` | 11 | Monically Indecomposable Polynomials and Connected-Component Decomposition |
| `LocalCongruence` | 57 | Local Reduction, Henselian Lifting, and Minkowski–Serre Congruence Rigidity |
| `Multivariable` | 42 | Multivariable Hensel–Newton Lifting over General Henselian Pairs |
| `StrictHenselization/Dimension` | 23 | Stalk Unramifiedness, Krull Dimension, Depth, Cohen–Macaulayness, and Serre's Conditions |
| `StrictHenselization/FoldedQuadratic` | 14 | Folded Quadratic Local Domain: Unibranch Yet Not Geometrically Unibranch |
| `StrictHenselization/Normal` | 10 | Prime-Stalk Normality, Local Normality, and Discrete Valuation Rings for Pointed Étale Colimits |
| `StrictHenselization/Reduced` | 29 | Reducedness, Nilradicals, and Reduction Base Change for Pointed Étale Colimits |
| `StrictHenselization/Transitivity` | 63 | Ind-Étale Absorption, Stalk Localization, and Transitivity of Pointed Étale Colimits |
| `StrictHenselization/Unibranch` | 10 | Grothendieck's Geometric Unibranch Criterion via Strict Henselization |
| `Valuation` | 40 | Henselian Valuation Subrings, Unique Valuation Extensions, and the Hensel–Rychlík Lemma |

### Picard Injectivity, Local Morita Corners, and Azumaya-Brauer Rigidity over Henselian Rings

`PaperLib.RingTheory.Henselian.Azumaya` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Henselian/Azumaya.lean) · 45 public theorems · 8 definitions · 1,110 lines

This module develops the module-theoretic and Azumaya-Brauer theory of Jacobson ideals, Henselian pairs, and Henselian local rings under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Projective isomorphism lifting and Picard injectivity**: over any ring `S` and left ideal `J ≤ Ring.jacobson S`, every `S`-linear equivalence `(P ⧸ J • ⊤) ≃ₗ[S] (Q ⧸ J • ⊤)` between reductions of finitely generated projective left `S`-modules lifts to `P ≃ₗ[S] Q`, and over a commutative ring `R` and `I ≤ Ring.jacobson R` (hence `[HenselianRing R I]`), `CommRing.Pic.mapAlgebra R (R ⧸ I)` is injective.
2. **Local Morita corners, Brauer injectivity, strict Henselian vanishing, and isomorphism rigidity**: over a local ring `R` (`κ = IsLocalRing.ResidueField R`), every Azumaya `R`-algebra `A` is finite free over `R` with `Ring.jacobson A = (IsLocalRing.maximalIdeal R).map (algebraMap R A)`. Over a Henselian local ring `R`, `A` is semiperfect with a full idempotent `e` whose corner `he.Corner` is local, finite free of positive `R`-rank, and `R`-Morita equivalent to `A`; `[A] = 1` in `AzumayaBrauerGroup R` iff `A ≃ₐ[R] M_n(R)` iff `κ ⊗[R] A` is Brauer-trivial; `AzumayaBrauerGroup R →* BrauerGroup κ` is injective (and vanishes under `[IsSepClosed κ]`); and equal-rank Azumaya `R`-algebras are isomorphic over `R` iff their `κ`-fibers are isomorphic.
3. **Concrete witnesses over `ℝ⟦X⟧` and `ℂ⟦X⟧`**: `ℍ[ℝ⟦X⟧]` is an Azumaya `ℝ⟦X⟧`-algebra and noncommutative local ring of exact order `2` in `AzumayaBrauerGroup ℝ⟦X⟧`, whereas `AzumayaBrauerGroup ℂ⟦X⟧` is trivial and `ℍ[ℂ⟦X⟧] ≃ₐ[ℂ⟦X⟧] Matrix (Fin 2) (Fin 2) ℂ⟦X⟧`.

**Main definitions**

- `PaperLib.RingTheory.Henselian.quotientMaximalIdealAlgEquivResidueField`: canonical `R`-algebra isomorphism `(A ⧸ (IsLocalRing.maximalIdeal R).map (algebraMap R A)) ≃ₐ[R] (IsLocalRing.ResidueField R ⊗[R] A)`.
- `PaperLib.RingTheory.Henselian.toResidueBrauerGroup`: scalar-extension homomorphism `AzumayaBrauerGroup R →* BrauerGroup (IsLocalRing.ResidueField R)`.
- `PaperLib.RingTheory.Henselian.realPowerSeriesQuaternion`: Hamilton's quaternion algebra `ℍ[ℝ⟦X⟧]` bundled in `AzumayaAlg.{0, 0} ℝ⟦X⟧`.

**Main results**

- `PaperLib.RingTheory.Henselian.exists_linearEquiv_lift_quotient_smul_top`, `PaperLib.RingTheory.Henselian.nonempty_linearEquiv_iff_quotient_smul_top`, `PaperLib.RingTheory.Henselian.exists_linearEquiv_baseChange_quotient_of_le_jacobson`, `PaperLib.RingTheory.Henselian.exists_linearEquiv_baseChange_quotient_of_henselianRing`, `PaperLib.RingTheory.Henselian.nonempty_linearEquiv_iff_baseChange_quotient_of_le_jacobson`, `PaperLib.RingTheory.Henselian.nonempty_linearEquiv_iff_baseChange_quotient_of_henselianRing`: Nakayama isomorphism lifting for finitely generated projective modules.
- `PaperLib.RingTheory.Henselian.picMapAlgebra_quotient_injective_of_le_jacobson`, `PaperLib.RingTheory.Henselian.picMapAlgebra_quotient_injective_of_henselianRing`, `PaperLib.RingTheory.Henselian.invertible_free_iff_free_baseChange_quotient_of_le_jacobson`, `PaperLib.RingTheory.Henselian.invertible_free_iff_free_baseChange_quotient_of_henselianRing`: Picard injectivity and freeness reflection along Jacobson and Henselian ideals.
- `PaperLib.RingTheory.Henselian.moduleFree_of_isAzumaya_of_isLocalRing`, `PaperLib.RingTheory.Henselian.jacobson_eq_maximalIdeal_map_of_isAzumaya`, `PaperLib.RingTheory.Henselian.isSemiperfectRing_of_isAzumaya_of_henselianLocalRing`, `PaperLib.RingTheory.Henselian.exists_isIdempotentElem_full_isLocalRing_corner_of_isAzumaya`, `PaperLib.RingTheory.Henselian.nonempty_algEquiv_matrix_of_residueField_split`, `PaperLib.RingTheory.Henselian.exists_algEquiv_matrix_iff_exists_matrix_residueField`: Jacobson radical, semiperfectness, local Morita corner, and matrix-splitting descent.
- `PaperLib.RingTheory.Henselian.azumayaBrauer_mk_eq_one_tfae`, `PaperLib.RingTheory.Henselian.toResidueBrauerGroup_injective`, `PaperLib.RingTheory.Henselian.baseChange_residueField_injective`, `PaperLib.RingTheory.Henselian.subsingleton_azumayaBrauerGroup_of_isSepClosed_residueField`, `PaperLib.RingTheory.Henselian.exists_algEquiv_matrix_of_isSepClosed_residueField`, `PaperLib.RingTheory.Henselian.nonempty_algEquiv_iff_residueField_baseChange`: Azumaya-Brauer triviality criteria, reduction injectivity, strict Henselian vanishing, and equal-rank isomorphism rigidity.
- `PaperLib.RingTheory.Henselian.isAzumaya_quaternion_powerSeries`, `PaperLib.RingTheory.Henselian.orderOf_mk_realPowerSeriesQuaternion`, `PaperLib.RingTheory.Henselian.nontrivial_azumayaBrauerGroup_powerSeries_real`, `PaperLib.RingTheory.Henselian.isLocalRing_quaternion_powerSeries_real`, `PaperLib.RingTheory.Henselian.not_nonempty_algEquiv_quaternion_matrix_two_powerSeries_real`, `PaperLib.RingTheory.Henselian.subsingleton_azumayaBrauerGroup_powerSeries_complex`, `PaperLib.RingTheory.Henselian.nonempty_algEquiv_quaternion_matrix_two_powerSeries_complex`: concrete Azumaya-Brauer witnesses over `ℝ⟦X⟧` and `ℂ⟦X⟧`.

**Sources**: [Auslander & Goldman 1960](https://doi.org/10.1090/s0002-9947-1960-0121392-6), *The Brauer Group of a Commutative Ring*; [DeMeyer & Ingraham 1971](https://doi.org/10.1007/bfb0061226), *Separable Algebras Over Commutative Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Farb & Dennis 1993](https://doi.org/10.1007/978-1-4612-0889-1), *Noncommutative Algebra*


### Comparability of Henselian Valuations and Separably Closed Residue Fields

`PaperLib.RingTheory.Henselian.Comparability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Henselian/Comparability.lean) · 7 public theorems · 0 definitions · 1,390 lines

This module proves **Engler–Prestel Theorem 4.4.2** under standard Lean axioms: if $A$ and $B$ are two Henselian valuation subrings of a field $K$ and the residue field of $A$ is not separably closed, then $A$ and $B$ are comparable ($A \le B$ or $B \le A$). Along the way we establish:

1. General-rank weak approximation (`ValuationSubring.exists_approx_one_zero_of_sup_eq_top`) for any two independent nontrivial valuation subrings ($A \sqcup B = \top$) of an arbitrary field, without rank-one or archimedean assumptions.
2. Separable closure of any field carrying two independent nontrivial Henselian valuation subrings (`ValuationSubring.isSepClosed_of_henselian_sup_eq_top`).
3. Persistence of separable closure to residue fields of arbitrary valuation subrings (`ValuationSubring.isSepClosed_residueField_of_isSepClosed`).
4. Engler–Prestel's comparability theorem (`ValuationSubring.comparable_of_henselian_of_not_isSepClosed_residueField`) and F. K. Schmidt's consequence (`ValuationSubring.comparable_of_henselian_of_not_isSepClosed`), together with a concrete $2$-adic/$3$-adic sharpness witness on $\mathbb{Q}$ showing that the Henselian hypothesis cannot be omitted.

**Main declarations**

- `ValuationSubring.exists_lt_and_one_le_of_sup_eq_top`: rank-free one-sided approximation for independent valuation subrings $A \sqcup B = \top$.
- `ValuationSubring.exists_approx_one_zero_of_sup_eq_top`: rank-free simultaneous approximation near $0$ in $A$ and near $1$ in $B$ when $A \sqcup B = \top$.
- `ValuationSubring.isSepClosed_residueField_of_isSepClosed`: every valuation subring of a separably closed field has separably closed residue field.
- `ValuationSubring.isSepClosed_of_henselian_sup_eq_top`: a field admitting two independent nontrivial Henselian valuation subrings is separably closed.
- `ValuationSubring.comparable_of_henselian_of_not_isSepClosed_residueField`: **Engler–Prestel Theorem 4.4.2** ($A \le B \lor B \le A$ when $A, B$ are Henselian and $k_A$ is not separably closed).
- `ValuationSubring.isSepClosed_or_exists_henselian_coarsening_isSepClosed`: **Engler–Prestel Corollary 4.4.3** (dichotomy for two incomparable nontrivial Henselian valuation subrings).
- `ValuationSubring.exists_incomparable_non_henselian_rat`: concrete $2$-adic and $3$-adic witness on $\mathbb{Q}$ with non-separably-closed residue field where comparability fails without Henselianity.

**Sources**: [Engler & Prestel 2005](https://doi.org/10.1007/3-540-30035-x), *Valued Fields*; [Endler 1972](https://doi.org/10.1007/978-3-642-65505-0), *Valuation Theory*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


### Henselianity of Valuation Subrings of Complete Ultrametric Fields

`PaperLib.RingTheory.Henselian.CompleteValuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Henselian/CompleteValuation.lean) · 2 public theorems · 0 definitions · 231 lines

This module proves under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) that any valuation subring `V` of a complete, nontrivially normed ultrametric field `K` satisfying `x ∈ V ↔ ‖x‖ ≤ 1` is a Henselian local ring, and deduces this in particular for the valuation subring of `NormedField.valuation (K := K)`.

**Main results**

- `PaperLib.NormedField.henselianLocalRing_of_mem_iff_norm_le_one`: any valuation subring `V` of a complete nontrivially normed ultrametric field `K` whose underlying set is `{x : K | ‖x‖ ≤ 1}` is a Henselian local ring.
- `PaperLib.NormedField.henselianLocalRing_valuationSubring`: the valuation subring `(NormedField.valuation (K := K)).valuationSubring` of a complete nontrivially normed ultrametric field `K` is a Henselian local ring.

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Raynaud 1970](https://doi.org/10.1007/bfb0069571), *Anneaux locaux henséliens*


### Base Cases, Smooth Henselian Lifting, and Sharpness Counterexamples for Greenberg Approximation

`PaperLib.RingTheory.Henselian.GreenbergApproximation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Henselian/GreenbergApproximation/Basic.lean) · 11 public theorems · 5 definitions · 975 lines

This module establishes unconditional results (under standard Lean axioms) for `PaperLib.ValuationRing.HasGreenbergApproximation` and smooth algebra lifting over Henselian local rings, together with explicit counterexamples proving the sharpness of every hypothesis in Moret-Bailly's Greenberg approximation theorem:

1. **Positive base cases** (`prop:ga-base-cases`): fields (including `ℚ`) satisfy `HasGreenbergApproximation`.
2. **Unconditional smooth Henselian lifting** (`prop:ga-smooth-henselian`): over any Henselian local ring `R` and any proper ideal `I ≠ ⊤`, every `R`-algebra homomorphism `S →ₐ[R] R ⧸ I` from a smooth `R`-algebra `S` lifts to `S →ₐ[R] R`.
3. **Failure over non-local domains** (`prop:ga-int-counterexample`): `ℤ` fails `HasGreenbergApproximation`.
4. **Sharpness of Henselianity** (`thm:ga-henselian-sharpness`): the characteristic-zero discrete valuation domain `ℤ_{(3)}` has transcendentally separable completion over `FractionRing ℤ_{(3)}` yet fails both `HenselianLocalRing` and `HasGreenbergApproximation`.
5. **Sharpness of completion separability** (`thm:ga-separability-sharpness`): there exists a characteristic-`2` Henselian discrete valuation domain `V` whose completed fraction field is not transcendentally separable over `FractionRing V` and which fails `HasGreenbergApproximation`.

**Main declarations**

- `PaperLib.ValuationRing.hasGreenbergApproximation_of_isField`, `PaperLib.ValuationRing.hasGreenbergApproximation_rat`.
- `PaperLib.HenselianLocalRing.exists_algHom_comp_eq_of_smooth`, `PaperLib.HenselianLocalRing.exists_algHom_residueField_comp_eq_of_smooth`.
- `PaperLib.ValuationRing.not_hasGreenbergApproximation_int`, `PaperLib.ValuationRing.isPrime_span_three_int`, `PaperLib.ValuationRing.LocalizationAtThree`, `PaperLib.ValuationRing.isDiscreteValuationRing_localization_three`, `PaperLib.ValuationRing.isTranscendentalSeparable_completion_localization_three`, `PaperLib.ValuationRing.not_henselianLocalRing_localization_three`, `PaperLib.ValuationRing.not_hasGreenbergApproximation_localization_three`, `PaperLib.ValuationRing.exists_henselian_valuationRing_not_hasGreenbergApproximation`.

**Sources**: [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Greenberg 1966](https://doi.org/10.1007/bf02684802), *Rational points in henselian discrete valuation rings*; [Nicaise & Sebag 2010](https://doi.org/10.1080/00927870903295398), *Greenberg Approximation and the Geometry of Arc Spaces*


### The Greenberg Approximation Property and Finitely Presented Algebra Lifting

`PaperLib.RingTheory.Henselian.GreenbergApproximation.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Henselian/GreenbergApproximation/Defs.lean) · 13 public theorems · 1 definitions · 481 lines

This module defines the Greenberg approximation property `PaperLib.ValuationRing.HasGreenbergApproximation` for commutative rings, equips `WithVal v` with uniform-continuous scalar multiplication so that `Valuation.Completion` carries a canonical base-field algebra structure, and establishes monotonicity in the modulus, ring-equivalence invariance, the valuation-inequality reformulation on valuation domains, equivalence with morphism lifting for finitely presented algebras, and coordinatewise lifting along filter germs modulo the separation ideal.

**Main declarations**

- `PaperLib.WithVal.instUniformContinuousConstSMul`: canonical `UniformContinuousConstSMul S (WithVal v)` instance for any valuation `v : Valuation R Γ₀` on an `S`-algebra `R`, enabling `UniformSpace.Completion.algebra` to synthesize `Algebra S v.Completion`.
- `PaperLib.MvPolynomial.dvd_aeval_sub_aeval`: Lipschitz divisibility congruence `(∀ i, d ∣ x i - y i) → d ∣ aeval x P - aeval y P` for multivariate polynomials.
- `PaperLib.Filter.Germ.mvPolynomial_aeval_coe`, `PaperLib.Filter.Germ.mvPolynomial_aeval_self_coe`: evaluation of multivariate polynomials at filter germs.
- `PaperLib.ValuationRing.HasGreenbergApproximation`, `PaperLib.ValuationRing.hasGreenbergApproximation_def`, `PaperLib.ValuationRing.hasGreenbergApproximation_iff`: the Greenberg approximation property on a commutative ring `V`.
- `PaperLib.ValuationRing.HasGreenbergApproximation.of_ringEquiv`, `PaperLib.ValuationRing.exists_eval_eq_zero_of_le_of_dvd`, `PaperLib.RingEquiv.hasGreenbergApproximation_iff`: monotonicity in the Greenberg modulus `(N, b)` and invariance of `HasGreenbergApproximation` across ring equivalences.
- `PaperLib.ValuationRing.HasGreenbergApproximation.exists_algHom_of_finitePresentation`, `PaperLib.ValuationRing.hasGreenbergApproximation_iff_forall_finitePresentation`: equivalence between `HasGreenbergApproximation V` and uniform lifting of `V`-algebra homomorphisms `B →ₐ[V] V ⧸ (a^N * b)` modulo `(a)` to `B →ₐ[V] V` for every finitely presented `V`-algebra `B`.
- `PaperLib.ValuationRing.hasGreenbergApproximation_iff_valuation`: equivalence between `HasGreenbergApproximation V` and the canonical valuation inequality formulation on a valuation domain `V`.
- `PaperLib.ValuationRing.HasGreenbergApproximation.exists_algHom_germ_of_iInf_span`: coordinatewise lifting of finitely presented `V`-algebra homomorphisms from the separated filter-germ quotient to `Filter.Germ l V`.

**Sources**: [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Greenberg 1966](https://doi.org/10.1007/bf02684802), *Rational points in henselian discrete valuation rings*; [Nicaise & Sebag 2010](https://doi.org/10.1080/00927870903295398), *Greenberg Approximation and the Geometry of Arc Spaces*


### Moret-Bailly's Greenberg Approximation Theorem

`PaperLib.RingTheory.Henselian.GreenbergApproximation.MoretBailly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Henselian/GreenbergApproximation/MoretBailly.lean) · 4 public theorems · 1 definitions · 1,498 lines

This module proves Laurent Moret-Bailly's general valuation-ring Greenberg approximation theorem (Moret-Bailly 2012, Theorem 1.2) unconditionally from standard Lean axioms on valuation domains and derives its immediate corollaries over perfect fraction fields, in characteristic zero, and for lifting homomorphisms out of finitely presented algebras (callers stating `Algebra.IsTranscendentalSeparable (FractionRing V) (...).Completion` need `open scoped PaperLib`).

**Main declarations**

- `PaperLib.ValuationRing.hasGreenbergApproximation_of_isTranscendentalSeparable_completion`: every Henselian valuation domain `V` whose completed fraction field `(ValuationRing.valuation V (FractionRing V)).Completion` is transcendentally separable over `FractionRing V` satisfies `PaperLib.ValuationRing.HasGreenbergApproximation V`.
- `PaperLib.ValuationRing.hasGreenbergApproximation_of_perfectField`: every Henselian valuation domain `V` with `PerfectField (FractionRing V)` satisfies `PaperLib.ValuationRing.HasGreenbergApproximation V`.
- `PaperLib.ValuationRing.hasGreenbergApproximation_of_charZero`: every characteristic-zero Henselian valuation domain `V` satisfies `PaperLib.ValuationRing.HasGreenbergApproximation V`.
- Morphism-lifting form of Moret-Bailly's Greenberg approximation theorem for arbitrary finitely presented `V`-algebras `B`: `PaperLib.ValuationRing.exists_algHom_of_finitePresentation_of_isTranscendentalSeparable_completion`

**Sources**: [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Moret-Bailly 2012](https://doi.org/10.1007/s00229-011-0510-5), *An extension of Greenberg’s theorem to general valuation rings*; [Greenberg 1966](https://doi.org/10.1007/bf02684802), *Rational points in henselian discrete valuation rings*


### Non-Monic Hensel Lifting and Integral Local Permanence over Henselian Local Rings

`PaperLib.RingTheory.Henselian.LocalAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Henselian/LocalAlgebra/Basic.lean) · 19 public theorems · 0 definitions · 349 lines

This module develops univariate non-monic Hensel root lifting with subideal congruence sharpening, arbitrary integral local permanence, idempotent locality characterizations for integral algebras, and integral closure permanence over Henselian local rings.

**Main declarations**

- `Polynomial.isUnit_eval_derivative_of_isUnit_quotientMk`, `Polynomial.isUnit_quotientMk_eval_derivative`, `Polynomial.eq_of_isRoot_of_sub_mem`, `Polynomial.sub_mem_of_isRoot_of_sub_mem`, `Polynomial.existsUnique_isRoot_sub_mem`, `Polynomial.existsUnique_isRoot_sub_mem_of_le`, `TauCeti.HenselianLocalRing.existsUnique_isRoot_residue_eq`.
- `TauCeti.HenselianLocalRing.radical_map_maximalIdeal_of_isIntegral`, `TauCeti.HenselianLocalRing.of_isIntegral`, `TauCeti.HenselianLocalRing.isLocalRing_tfae_of_isIntegral`, `TauCeti.HenselianLocalRing.isLocalRing_iff_connectedSpace_of_isIntegral`, `TauCeti.HenselianLocalRing.isLocalRing_iff_forall_isIdempotentElem_of_isIntegral`, `TauCeti.HenselianLocalRing.isLocalRing_iff_forall_quotient_isIdempotentElem_of_isIntegral`, `TauCeti.HenselianLocalRing.isLocalRing_of_isIntegral_of_isDomain`, `TauCeti.HenselianLocalRing.of_isIntegral_of_isDomain`, `TauCeti.HenselianLocalRing.isLocalRing_integralClosure`, `TauCeti.HenselianLocalRing.henselianLocalRing_integralClosure`, `TauCeti.HenselianLocalRing.isFractionRing_integralClosure_of_isAlgebraic`, `TauCeti.HenselianLocalRing.henselianLocalRing_integralClosure_of_isAlgebraic`.

**Sources**: [Raynaud 1970](https://doi.org/10.1007/bfb0069571), *Anneaux locaux henséliens*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Azumaya 1951](https://doi.org/10.1017/s0027763000010114), *On Maximally Central Algebras*; [Nagata 1953](https://doi.org/10.1017/s0027763000015439), *On the Theory of Henselian Rings*; [Lafon 1963](https://doi.org/10.24033/bsmf.1590), *Anneaux henséliens*


### Finite-Algebra Characterizations of Henselian Local Rings

`PaperLib.RingTheory.Henselian.LocalAlgebra.Characterization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Henselian/LocalAlgebra/Characterization.lean) · 4 public theorems · 0 definitions · 521 lines

This module proves the 5-way finite-algebra characterization of Henselian local rings (`TauCeti.HenselianLocalRing.henselianLocalRing_tfae`) via `Polynomial.IsMonicIndecomposable` and `algEquivPiQuotientConnectedComponentsIdeal`, together with its 7-way refinement over local integral domains (`TauCeti.HenselianLocalRing.henselianLocalRing_tfae_of_isDomain`).

**Main declarations**

- `TauCeti.HenselianLocalRing.henselianLocalRing_tfae`, `TauCeti.HenselianLocalRing.henselianLocalRing_of_forall_isLocalRing_adjoinRoot_irreducible`, `TauCeti.HenselianLocalRing.henselianLocalRing_of_forall_finite_isDomain_isLocalRing`, `TauCeti.HenselianLocalRing.henselianLocalRing_tfae_of_isDomain`.

**Sources**: [Raynaud 1970](https://doi.org/10.1007/bfb0069571), *Anneaux locaux henséliens*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Milne 1980](https://doi.org/10.1515/9781400883981), *Etale Cohomology (PMS-33)*; [Azumaya 1951](https://doi.org/10.1017/s0027763000010114), *On Maximally Central Algebras*; [Nagata 1953](https://doi.org/10.1017/s0027763000015439), *On the Theory of Henselian Rings*; [Lafon 1963](https://doi.org/10.24033/bsmf.1590), *Anneaux henséliens*


### Monically Indecomposable Polynomials and Connected-Component Decomposition

`PaperLib.RingTheory.Henselian.LocalAlgebra.Decomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Henselian/LocalAlgebra/Decomposition.lean) · 11 public theorems · 2 definitions · 359 lines

This module develops monically indecomposable polynomials over commutative rings, idempotent splitting of `AdjoinRoot f` over local rings, finiteness and discreteness of connected components of `PrimeSpectrum S` for module-finite algebras `S` over a Henselian local ring `R`, and the canonical `R`-algebra product isomorphism `algEquivPiQuotientConnectedComponentsIdeal`.

**Main declarations**

- `Polynomial.IsMonicIndecomposable`, `Polynomial.isMonicIndecomposable_def`, `Polynomial.isMonicIndecomposable_iff`, `Polynomial.Monic.exists_monic_mul_eq_of_isIdempotentElem`, `Polynomial.Monic.exists_list_prod_isMonicIndecomposable`, `Polynomial.Monic.isMonicIndecomposable_iff_irreducible`.
- `TauCeti.HenselianLocalRing.finite_connectedComponents_primeSpectrum_of_finite`, `TauCeti.HenselianLocalRing.discreteTopology_connectedComponents_primeSpectrum_of_finite`, `TauCeti.HenselianLocalRing.henselianLocalRing_quotient_connectedComponentsIdeal_of_finite`, `TauCeti.HenselianLocalRing.algEquivPiQuotientConnectedComponentsIdeal`, `TauCeti.HenselianLocalRing.algEquivPiQuotientConnectedComponentsIdeal_def`, `TauCeti.HenselianLocalRing.algEquivPiQuotientConnectedComponentsIdeal_apply`, `TauCeti.HenselianLocalRing.algEquivPiQuotientConnectedComponentsIdeal_symm_mk`.

**Sources**: [Raynaud 1970](https://doi.org/10.1007/bfb0069571), *Anneaux locaux henséliens*; [DeMeyer & Ingraham 1971](https://doi.org/10.1007/bfb0061226), *Separable Algebras Over Commutative Rings*; [Milne 1980](https://doi.org/10.1515/9781400883981), *Etale Cohomology (PMS-33)*; [Azumaya 1951](https://doi.org/10.1017/s0027763000010114), *On Maximally Central Algebras*; [Lafon 1963](https://doi.org/10.24033/bsmf.1590), *Anneaux henséliens*


### Local Reduction, Henselian Lifting, and Minkowski–Serre Congruence Rigidity

`PaperLib.RingTheory.Henselian.LocalCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Henselian/LocalCongruence.lean) · 57 public theorems · 7 definitions · 951 lines

For a local commutative ring `(R, 𝔪)` with residue field `κ(R)` and an associative unital ring `A` (not necessarily commutative), this module establishes:

1. **Bidirectional primitivity & principal-unit torsion**: Reduction modulo `𝔪` reflects primitive roots among `n`-th roots of unity (`PaperLib.IsPrimitiveRoot.of_map_residue`), characterizes primitivity bidirectionally at invertible `n`, and forces principal-unit torsion to equal `1` in residue characteristic zero or lie in `pPowerRootsOfUnity p R` in prime characteristic `p`.
2. **Unique Henselian lifting**: Over Henselian `R`, primitive roots at invertible `n` lift uniquely (`PaperLib.HenselianLocalRing.primitiveRootLift`, `PaperLib.HenselianLocalRing.primitiveRootsResidueEquiv`), and `p`-power towers lift isomorphically (`PaperLib.HenselianLocalRing.pPowerRootsOfUnityEquivResidueField`) when `p` is invertible in `R`.
3. **Sharp dyadic Minkowski–Serre congruence rigidity**: When `2` is left-regular and `2`-adically separated in `A`, finite-order elements congruent to `1` modulo `2` satisfy `a ^ 2 = 1` (`a = 1` for odd order). For `G : Subgroup Aˣ`, the normal subgroup `PaperLib.Units.congruenceKernel G m` is `⊥` for `m = p ^ k ≥ 3` on torsion `G` and elementary `2`-abelian at `m = 2`, with sharpness witnessed by `-1 : Matrix (Fin n) (Fin n) ℤ` and `PaperLib.Units.diagSignSubgroup` of order `4`.

**Main definitions**

- `PaperLib.HenselianLocalRing.primitiveRootLift`: canonical Henselian lift in `R` of a primitive `n`-th root of unity in `ResidueField R` when `IsUnit (n : R)`.
- `PaperLib.HenselianLocalRing.primitiveRootsResidueEquiv`: equivalence `primitiveRoots n R ≃ primitiveRoots n (ResidueField R)` over a Henselian local domain `R`.
- `PaperLib.HenselianLocalRing.pPowerRootsOfUnityEquivResidueField`: multiplicative isomorphism `pPowerRootsOfUnity p R ≃* pPowerRootsOfUnity p (ResidueField R)` when `IsUnit (p : R)`.
- `PaperLib.Units.congruenceKernel`: mod-`m` congruence kernel of a subgroup `G : Subgroup Aˣ`.
- `PaperLib.Units.commGroupCongruenceKernelTwo`, `PaperLib.Units.commGroupCongruenceKernelTwoOfFinite`: commutative group structures on `↥(PaperLib.Units.congruenceKernel G 2)` for torsion and finite subgroups `G`.
- `PaperLib.Units.diagSignSubgroup`: Klein-four subgroup of diagonal `±1` matrices in `(Matrix (Fin 2) (Fin 2) ℤ)ˣ`.
- `PaperLib.ZMod.instHenselianLocalRingZModPow`, `PaperLib.ZMod.instCharPResidueFieldZModPow`: scoped Henselian local ring and residue-field characteristic instances on `ZMod (p ^ r)`.

**Main results**

- `PaperLib.IsPrimitiveRoot.of_map_residue`, `PaperLib.IsLocalRing.isPrimitiveRoot_residue_iff_of_pow_eq_one`, `PaperLib.IsLocalRing.isPrimitiveRoot_rootsOfUnityResidue_iff`, `PaperLib.IsLocalRing.residue_coe_eq_one_iff_sub_one_mem_maximalIdeal`, `PaperLib.IsLocalRing.eq_one_of_isOfFinOrder_of_residue_eq_one`, `PaperLib.IsLocalRing.eq_one_of_isOfFinOrder_of_sub_one_mem_maximalIdeal`, `PaperLib.IsLocalRing.mem_pPowerRootsOfUnity_of_isOfFinOrder_of_residue_eq_one`, `PaperLib.IsLocalRing.exists_pow_prime_pow_eq_one_of_isOfFinOrder_of_sub_one_mem_maximalIdeal`, `PaperLib.IsLocalRing.exists_ne_one_mem_pPowerRootsOfUnity_zmod_nine`: local primitivity reflection, principal-unit torsion dichotomy, and `ZMod 9` witness.
- `PaperLib.HenselianLocalRing.primitiveRootLift_pow`, `PaperLib.HenselianLocalRing.residue_primitiveRootLift`, `PaperLib.HenselianLocalRing.isPrimitiveRoot_primitiveRootLift`, `PaperLib.HenselianLocalRing.eq_primitiveRootLift_of_pow_eq_one`, `PaperLib.HenselianLocalRing.existsUnique_pow_eq_one_and_residue_eq_of_isPrimitiveRoot`, `PaperLib.HenselianLocalRing.pPowerRootsOfUnityMap_residue_bijective`, `PaperLib.HenselianLocalRing.primitiveRootLift_neg_one_zmod_nine`: unique Henselian lifting of primitive roots and `p`-power towers.
- `PaperLib.IsOfFinOrder.sq_eq_one_of_two_dvd_sub_one`, `PaperLib.IsOfFinOrder.eq_one_of_odd_orderOf_of_two_dvd_sub_one`, `PaperLib.TwoSidedIdeal.mem_span_natCast_iff_dvd`, `PaperLib.Units.congruenceKernel_pow_eq_bot`, `PaperLib.Units.congruenceKernel_pow_eq_bot_of_finite`, `PaperLib.Units.map_comp_subtype_injective_of_pow_dvd`, `PaperLib.Units.natCard_dvd_natCard_of_pow_dvd`, `PaperLib.Units.map_mkRingHom_twoSidedIdeal_span_injective`, `PaperLib.Units.natCard_dvd_natCard_quotient_twoSidedIdeal_span`, `PaperLib.Units.map_quotientMk_ideal_span_injective`, `PaperLib.Units.natCard_dvd_natCard_quotient_ideal_span`, `PaperLib.Units.sq_eq_one_of_mem_congruenceKernel_two`, `PaperLib.Units.mul_comm_of_mem_congruenceKernel_two`: sharp dyadic Minkowski–Serre congruence rigidity over associative and commutative rings.
- `PaperLib.Matrix.isLeftRegular_natCast_int`, `PaperLib.Matrix.eq_zero_of_forall_pow_dvd_int`, `PaperLib.Matrix.two_dvd_neg_one_sub_one_int`, `PaperLib.Matrix.neg_one_ne_one_int`, `PaperLib.Matrix.orderOf_neg_one_int`, `PaperLib.Units.map_mapMatrix_zmod_pow_injective`, `PaperLib.Units.natCard_dvd_natCard_matrix_zmod_pow`, `PaperLib.Units.mem_diagSignSubgroup_of_eq_diagonal`, `PaperLib.Units.sq_eq_one_of_mem_diagSignSubgroup`, `PaperLib.Units.natCard_diagSignSubgroup`, `PaperLib.Units.congruenceKernel_diagSignSubgroup_two`, `PaperLib.Units.natCard_congruenceKernel_diagSignSubgroup_two`, `PaperLib.Units.congruenceKernel_diagSignSubgroup_four`: sharpness on integer matrices and the diagonal sign subgroup.

**Sources**: Serre 1968, *Corps locaux*; [Katz & Mazur 1985](https://doi.org/10.1515/9781400881710), *Arithmetic moduli of elliptic curves*


### Multivariable Hensel–Newton Lifting over General Henselian Pairs

`PaperLib.RingTheory.Henselian.Multivariable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Henselian/Multivariable.lean) · 42 public theorems · 4 definitions · 987 lines

For an arbitrary Henselian pair `(R, I)`—without completeness, locality, or Noetherian hypotheses— and any subideal `J ≤ I`, this module develops multivariate Taylor linearization and quadratic rescaling, qualitative square and submersive rectangular multivariable Hensel lifting, quantitative Cramer–Bourbaki multivariable Hensel–Newton lifting along a non-zero-divisor Jacobian determinant `Δ`, `HenselianLocalRing` specializations, and concrete `ZMod 25` / `ZMod 8` witnesses.

**Main declarations**

- `MvPolynomial.quadraticTaylorRemainder`, `MvPolynomial.rescaledQuadraticRemainder`, `MvPolynomial.eval_add_eq_eval_add_jacobiMatrixAt_add_quadraticTaylorRemainder`, `MvPolynomial.rescale_quadraticTaylorRemainder`, `MvPolynomial.eval_smul_quadraticTaylorRemainder`, `MvPolynomial.eval_zero_rescaledQuadraticRemainder`, `MvPolynomial.pderiv_eval_zero_rescaledQuadraticRemainder`.
- `TauCeti.HenselianRing.isUnit_det_jacobiMatrixAt`, `TauCeti.HenselianRing.existsUnique_mvPolynomial_eval_eq_zero`, `TauCeti.HenselianRing.mem_of_mvPolynomial_eval_eq_zero`, `TauCeti.HenselianRing.existsUnique_mvPolynomial_eval_eq_zero_of_le`, `TauCeti.HenselianRing.existsUnique_mvPolynomial_eval_eq_zero_of_injective`, `TauCeti.HenselianRing.mem_of_mvPolynomial_eval_eq_zero_of_injective`, `TauCeti.HenselianRing.existsUnique_mvPolynomial_eval_eq_zero_of_injective_of_le`, `TauCeti.HenselianLocalRing.existsUnique_mvPolynomial_eval_eq_zero_of_le`, `TauCeti.HenselianLocalRing.existsUnique_mvPolynomial_eval_eq_zero`, `TauCeti.HenselianLocalRing.existsUnique_mvPolynomial_eval_eq_zero_of_injective_of_le`, `TauCeti.HenselianLocalRing.existsUnique_mvPolynomial_eval_eq_zero_of_injective`.
- `TauCeti.HenselianRing.existsUnique_mvPolynomial_eval_eq_zero_of_det_mem_nonZeroDivisors`, `TauCeti.HenselianRing.mem_span_det_mul_of_mvPolynomial_eval_eq_zero`, `TauCeti.HenselianRing.existsUnique_mvPolynomial_eval_eq_zero_of_det_mem_nonZeroDivisors_of_le`, `TauCeti.HenselianLocalRing.existsUnique_mvPolynomial_eval_eq_zero_of_det_nonZeroDivisors_of_le`, `TauCeti.HenselianLocalRing.existsUnique_mvPolynomial_eval_eq_zero_of_det_mem_nonZeroDivisors`.
- `TauCeti.HenselianRing.henselianRing_zmod25_span_five`, `TauCeti.HenselianRing.coupledZMod25System`, `TauCeti.HenselianRing.existsUnique_coupledZMod25System_solution`, `TauCeti.HenselianRing.henselianRing_zmod8_span_two`, `TauCeti.HenselianRing.zmod8ZeroDivisorSystem`, `TauCeti.HenselianRing.not_unique_zmod8ZeroDivisorSystem`.

**Sources**: Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Raynaud 1970](https://doi.org/10.1007/bfb0069571), *Anneaux locaux henséliens*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Elkik 1973](https://doi.org/10.24033/asens.1258), *Solutions d'équations à coefficients dans un anneau hensélien*


### Stalk Unramifiedness, Krull Dimension, Depth, Cohen–Macaulayness, and Serre's Conditions

`PaperLib.RingTheory.Henselian.StrictHenselization.Dimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Henselian/StrictHenselization/Dimension.lean) · 23 public theorems · 0 definitions · 647 lines

Let `R` be a commutative ring, `Ω` an `R`-algebra, and `TauCeti.StrictHenselization.algebra R Ω` the colimit of the pointed étale neighbourhoods of `(R, Ω)`. Because `algebra R Ω` is an ind-étale `R`-algebra (`TauCeti.StrictHenselization.indEtale`), its prime localizations inherit the unconditional stalkwise unramifiedness of ind-étale algebras established in `PaperLib.RingTheory.Henselization.Dimension`. Combining this with adic-completion descent over the kernel localization `Localization.AtPrime (RingHom.ker (algebraMap R Ω))` when `Ω` is a field, this module develops the Noetherianity, prime-height, Krull dimension, depth, Serre `(R_n)` and `(S_n)`, Cohen–Macaulay, and global regularity permanence theory of pointed étale colimits and strict henselizations:

1. **Stalk unramifiedness, unconditional Noetherianity over fields, and stalk invariance**: Over arbitrary commutative rings `R` and `Ω` without Noetherian or local hypotheses, for every prime ideal `q` of `algebra R Ω` lying over `p = q.under R`, the fibre stalk `(algebra R Ω)_q ⧸ p (algebra R Ω)_q` is a field and `(p R_p)(algebra R Ω)_q` equals the maximal ideal of `(algebra R Ω)_q`. When `R` is Noetherian and `Ω` is any field (without assuming `R` is local or `R → Ω` is local), `algebra R Ω` is unconditionally Noetherian. More generally, whenever `algebra R Ω` is Noetherian, prime localizations satisfy `dim((algebra R Ω)_q) = dim(R_{q ∩ R})`, `ht(q) = ht(q ∩ R)`, `depth((algebra R Ω)_q) = depth(R_{q ∩ R})`, and `IsRegularLocalRing (algebra R Ω)_q ↔ IsRegularLocalRing R_{q ∩ R}`.
2. **Krull dimension, module depth, Serre's conditions `(R_n)` and `(S_n)`, Cohen–Macaulayness, and global regularity**: For any Noetherian commutative ring `R` and field-valued `R`-algebra `Ω` with kernel prime `p = RingHom.ker (algebraMap R Ω)`, `dim(algebra R Ω) = dim(R_p) = ht(p) ≤ dim(R)`, with equality `dim(algebra R Ω) = dim(R)` when `(R, 𝔪)` is local and `R → Ω` is local. Over a Noetherian local ring `R` with local map `R → Ω`, base change to `algebra R Ω` preserves the depth of every finitely generated `R`-module `M` as well as ring depth. Over any Noetherian ring `R` and field `Ω`, Serre's conditions `(R_n)` and `(S_n)`, Cohen–Macaulayness, and global regularity ascend from `R` to `algebra R Ω`, and satisfy full two-way equivalences when `R` is local and `R → Ω` is local (descending Noetherianity automatically for Cohen–Macaulayness and global regularity).
3. **Non-vacuity and sharpness witnesses**: On the Noetherian local discrete valuation ring `R = Localization.AtPrime (Ideal.span {(5 : ℤ)})` pointed non-locally at its generic point `ℚ`, `algebra R ℚ` is nontrivial of Krull dimension `0 < 1 = dim(R)`, witnessing strict dimension drop when `R → Ω` is not local even on a Noetherian local domain. At the local residue pointing into `SeparableClosure (ResidueField R)`, `algebra R Ω` is a nontrivial `1`-dimensional Cohen–Macaulay regular ring; and on `ZMod 4` pointed locally in `ZMod 2`, `algebra (ZMod 4) (ZMod 2)` is nontrivial and Cohen–Macaulay yet not regular.

**Main results**

- `PaperLib.StrictHenselization.isField_quotient_map_localization_atPrime`, `PaperLib.StrictHenselization.map_maximalIdeal_localization_atPrime`: unconditional stalk unramifiedness of `algebra R Ω` over arbitrary commutative rings `R` and `Ω`.
- `PaperLib.StrictHenselization.isNoetherianRing_of_field`: unconditional Noetherianity of `algebra R Ω` over any Noetherian commutative ring `R` and field `Ω`.
- `PaperLib.StrictHenselization.ringKrullDim_localization_atPrime_eq`, `PaperLib.StrictHenselization.height_eq_height_under`, `PaperLib.StrictHenselization.depth_localization_atPrime_eq`, `PaperLib.StrictHenselization.isRegularLocalRing_localization_atPrime_iff`: stalk Krull dimension, prime height, stalk depth, and stalk regularity invariance whenever `algebra R Ω` is Noetherian.
- `PaperLib.StrictHenselization.ringKrullDim_algebra_eq_ringKrullDim_localization_ker`, `PaperLib.StrictHenselization.ringKrullDim_algebra_eq_height_ker`, `PaperLib.StrictHenselization.ringKrullDim_algebra_le`, `PaperLib.StrictHenselization.ringKrullDim_algebra_eq`: exact Krull-dimension formula via the kernel prime, general upper bound, and local preservation.
- `PaperLib.StrictHenselization.depth_tensorProduct_algebra`, `PaperLib.StrictHenselization.depth_algebra`: module and ring depth preservation under local strict henselization.
- `PaperLib.StrictHenselization.satisfiesSerreR_algebra`, `PaperLib.StrictHenselization.satisfiesSerreS_algebra`, `PaperLib.StrictHenselization.isCohenMacaulay_algebra`, `PaperLib.StrictHenselization.isRegularRing_algebra`, `PaperLib.StrictHenselization.satisfiesSerreR_algebra_iff`, `PaperLib.StrictHenselization.satisfiesSerreS_algebra_iff`, `PaperLib.StrictHenselization.isCohenMacaulay_algebra_iff`, `PaperLib.StrictHenselization.isCohenMacaulay_self_algebra_iff`, `PaperLib.StrictHenselization.isRegularRing_algebra_iff`: ascent over Noetherian rings and local two-way equivalences for `(R_n)`, `(S_n)`, Cohen–Macaulayness, and global regularity.
- `PaperLib.StrictHenselization.ringKrullDim_algebra_localization_span_five_rat`, `PaperLib.StrictHenselization.exists_isLocalRing_nontrivial_ringKrullDim_algebra_lt`, `PaperLib.StrictHenselization.ringKrullDim_algebra_localization_span_five_sepClosure`, `PaperLib.StrictHenselization.not_isRegularRing_algebra_zmod_four_zmod_two`: strict dimension-drop, positive regular Cohen–Macaulay, and negative non-regular Cohen–Macaulay witnesses.

**Literature-linked results**

- *theorem, exact match* — Stalkwise unramifiedness, preservation of Noetherianity, prime heights, Krull dimension, depth, regular local ring structure, Cohen--Macaulayness, and Serre's conditions (R_n) and (S_n) under pointed etale colimits and strict henselizations. (26 declarations; Raynaud 1970; Bosch, Lütkebohmert & Raynaud 1990; Matsumura 1987; Bruns & Herzog 1998)

**Sources**: [Raynaud 1970](https://doi.org/10.1007/bfb0069571), *Anneaux locaux henséliens*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*


### Folded Quadratic Local Domain: Unibranch Yet Not Geometrically Unibranch

`PaperLib.RingTheory.Henselian.StrictHenselization.FoldedQuadratic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Henselian/StrictHenselization/FoldedQuadratic.lean) · 14 public theorems · 12 definitions · 647 lines

Over the degree-`2` separable quadratic extension `L = AdjoinRoot (X ^ 2 + 1 : ℚ[X]) ≃ ℚ(i)` of `ℚ`, pinching the origin of `𝔸¹_L` down to `ℚ` defines the subring `foldedQuadraticSubring = {f ∈ L[X] | f(0) ∈ im(ℚ → L)}` and its maximal ideal `foldedQuadraticMaximalIdeal = {f | f(0) = 0}` with quotient `ℚ`. Localizing at `foldedQuadraticMaximalIdeal` gives a `1`-dimensional local integral domain `R` whose integral closure in `Frac(R) ≃ Frac(L[X])` is the discrete valuation ring `L[X]_(X)` with residue field `L`. Consequently, `R` is unibranch and its ordinary local henselization is an integral domain, yet because `L / ℚ` is nontrivial and separable, `R` is not geometrically unibranch and its strict henselization is not an integral domain.

**Main definitions**

- `PaperLib.StrictHenselization.foldedQuadraticSubring`: the subring `{f ∈ ℚ(i)[X] | f(0) ∈ im(ℚ → ℚ(i))}`.
- `PaperLib.StrictHenselization.foldedQuadraticEvalHom`: the surjective rational origin-evaluation homomorphism `foldedQuadraticSubring →+* ℚ`.
- `PaperLib.StrictHenselization.foldedQuadraticMaximalIdeal`: the maximal ideal `{f ∈ foldedQuadraticSubring | f(0) = 0}`.

**Main results**

- All declarations below live in `namespace PaperLib.StrictHenselization`:
- `PaperLib.StrictHenselization.foldedQuadraticSubring_def`, `PaperLib.StrictHenselization.mem_foldedQuadraticSubring_iff`: membership API for `foldedQuadraticSubring`.
- `PaperLib.StrictHenselization.foldedQuadraticEvalHom_def`, `PaperLib.StrictHenselization.algebraMap_foldedQuadraticEvalHom`, `PaperLib.StrictHenselization.foldedQuadraticEvalHom_X`, `PaperLib.StrictHenselization.foldedQuadraticEvalHom_surjective`: evaluation and surjectivity API for `foldedQuadraticEvalHom`.
- `PaperLib.StrictHenselization.foldedQuadraticMaximalIdeal_def`, `PaperLib.StrictHenselization.mem_foldedQuadraticMaximalIdeal_iff`, `PaperLib.StrictHenselization.foldedQuadraticMaximalIdeal_isMaximal`: maximality and membership API for `foldedQuadraticMaximalIdeal`.
- `PaperLib.StrictHenselization.not_isField_localization_foldedQuadraticMaximalIdeal`, `PaperLib.StrictHenselization.isUnibranch_localization_foldedQuadraticMaximalIdeal`, `PaperLib.StrictHenselization.isDomain_henselization_localization_foldedQuadraticMaximalIdeal`, `not_isGeometricallyUnibranch_localization_foldedQuadraticMaximalIdeal`, `not_isDomain_strictHenselization_localization_foldedQuadraticMaximalIdeal`, `exists_isLocalRing_isDomain_isUnibranch_and_not_isDomain_strictHenselization`: separation of unibranchness and ordinary henselization domainness from geometric unibranchness and strict henselization domainness.

**Literature-linked results**

- *theorem, close match* — Verification that localizing foldedQuadraticSubring at (X) yields a 1-dimensional unibranch local domain whose ordinary henselization is a domain while its strict henselization has nontrivial zero divisors. (15 declarations; Raynaud 1970; Bosch, Lütkebohmert & Raynaud 1990; Matsumura 1987)

**Sources**: [Raynaud 1970](https://doi.org/10.1007/bfb0069571), *Anneaux locaux henséliens*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Prime-Stalk Normality, Local Normality, and Discrete Valuation Rings for Pointed Étale Colimits

`PaperLib.RingTheory.Henselian.StrictHenselization.Normal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Henselian/StrictHenselization/Normal.lean) · 10 public theorems · 0 definitions · 283 lines

For any commutative ring `R` and `R`-algebra `Ω`, this module establishes prime-stalk and local normality as well as discrete valuation ring ascent, descent, and uniformizer invariance for the pointed étale colimit `TauCeti.StrictHenselization.algebra R Ω` (and, in particular, for strict henselizations of local rings):

1. **Prime-stalk normality without Noetherian hypotheses**: At any prime ideal `q` of `TauCeti.StrictHenselization.algebra R Ω` whose contraction `q.under R` localizes to an integrally closed domain, `Localization.AtPrime q` is an integrally closed domain (`PaperLib.StrictHenselization.isDomain_localization_atPrime_of_localization_under`, `PaperLib.StrictHenselization.isIntegrallyClosed_localization_atPrime_of_localization_under`). When `R → TauCeti.StrictHenselization.algebra R Ω` is faithfully flat, global prime-stalk normality of `TauCeti.StrictHenselization.algebra R Ω` and of `R` are equivalent; see `forall_isDomain_and_isIntegrallyClosed_localization_iff_of_faithfullyFlat` in `namespace PaperLib.StrictHenselization`.
2. **Local normality, discrete valuation rings, and uniformizers**: For a local ring `R` and field `Ω` connected by a local homomorphism `algebraMap R Ω`, `TauCeti.StrictHenselization.algebra R Ω` is an integrally closed domain if and only if `R` is (`PaperLib.StrictHenselization.isDomain_and_isIntegrallyClosed_iff`), and is an integral domain and discrete valuation ring if and only if `R` is (`PaperLib.StrictHenselization.isDomain_and_isDiscreteValuationRing_iff`), preserving and reflecting uniformizers (`PaperLib.StrictHenselization.irreducible_algebraMap_iff`).
3. **Positive discrete valuation ring witness**: Localizing `ℤ` at `(5)` and pointing in the separable closure of its residue field gives an explicit discrete valuation ring and uniformizer preserved by strict henselization, witnessed by `PaperLib.StrictHenselization.exists_isDiscreteValuationRing_and_irreducible_strictHenselization` in this module.

**Main results**

- All declarations below live in `namespace PaperLib.StrictHenselization`:
- `PaperLib.StrictHenselization.isDomain_localization_atPrime_of_localization_under`, `PaperLib.StrictHenselization.isIntegrallyClosed_localization_atPrime_of_localization_under`, `PaperLib.StrictHenselization.isDomain_and_isIntegrallyClosed_localization_atPrime`, `PaperLib.StrictHenselization.isDomain_localization_atPrime`, `PaperLib.StrictHenselization.isIntegrallyClosed_localization_atPrime`, `forall_isDomain_and_isIntegrallyClosed_localization_iff_of_faithfullyFlat`.
- `PaperLib.StrictHenselization.isDomain_and_isIntegrallyClosed_iff`, `PaperLib.StrictHenselization.isDomain_algebra`, `PaperLib.StrictHenselization.isIntegrallyClosed_algebra`, `PaperLib.StrictHenselization.isDomain_and_isDiscreteValuationRing_iff`, `PaperLib.StrictHenselization.irreducible_algebraMap_iff`.
- `PaperLib.StrictHenselization.exists_isDiscreteValuationRing_and_irreducible_strictHenselization`.

**Literature-linked results**

- *theorem, exact match* — Non-Noetherian ascent and faithfully flat descent of integrally closed domains along pointed etale colimits, DVR preservation R &lt;-> R^{sh}, and persistence of uniformizers. (12 declarations; Raynaud 1970; Bosch, Lütkebohmert & Raynaud 1990; Matsumura 1987)

**Sources**: [Raynaud 1970](https://doi.org/10.1007/bfb0069571), *Anneaux locaux henséliens*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Reducedness, Nilradicals, and Reduction Base Change for Pointed Étale Colimits

`PaperLib.RingTheory.Henselian.StrictHenselization.Reduced` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Henselian/StrictHenselization/Reduced.lean) · 29 public theorems · 12 definitions · 890 lines

For any commutative ring `R` and `R`-algebra `Ω`, this module establishes how reducedness, nilradicals, and quotienting by nilradicals behave along the pointed étale colimit `TauCeti.StrictHenselization.algebra R Ω` (and, in particular, along strict henselizations of local rings):

1. **Reducedness ascent and local descent**: Whenever `R` is reduced, `algebra R Ω` is reduced without any local, field, or separability hypothesis on `R` or `Ω` (`PaperLib.StrictHenselization.isReduced`), inherited from ind-étale permanence (`TauCeti.Algebra.IndEtale.isReduced`). Conversely, when `R → algebra R Ω` is faithfully flat (in particular whenever `R` and `Ω` are local rings and `algebraMap R Ω` is a local homomorphism), `algebra R Ω` is reduced if and only if `R` is reduced (`PaperLib.StrictHenselization.isReduced_iff_of_faithfullyFlat`, `PaperLib.StrictHenselization.isReduced_iff`).
2. **Unconditional nilradical extension and contraction**: Without local, field, or Noetherian hypotheses, the nilradical of `algebra R Ω` is the extension of `nilradical R` (`PaperLib.StrictHenselization.nilradical_eq_map`), and contracts back to `nilradical R` whenever `R → algebra R Ω` is faithfully flat or local (`PaperLib.StrictHenselization.comap_nilradical_of_faithfullyFlat`, `PaperLib.StrictHenselization.comap_nilradical`).
3. **Reduction base change without local or separability hypotheses**: For any reduced target `Ω` (such as any field `Ω`), `nilradical R` lies in `RingHom.ker (algebraMap R Ω)`, endowing `Ω` with a canonical compatible `(R ⧸ nilradical R)`-algebra structure (`PaperLib.StrictHenselization.quotientNilradicalAlgebra`). More generally, for any commutative ring `Ω` carrying a compatible `(R ⧸ nilradical R)`-algebra structure over `R`, the functorial map along `(Ideal.Quotient.mk (nilradical R), RingHom.id Ω)` descends to a canonical `(R ⧸ nilradical R)`-algebra equivalence between `algebra R Ω ⧸ nilradical (algebra R Ω)` and `algebra (R ⧸ nilradical R) Ω` (`PaperLib.StrictHenselization.reductionAlgEquiv`, together with the self-contained ring equivalence `PaperLib.StrictHenselization.reductionRingEquiv` for any reduced `Ω`), proved by lifting pointed étale `(R ⧸ nilradical R)`-algebras along the surjection `R → R ⧸ nilradical R` and invoking unramified uniqueness modulo the Jacobson radical.
4. **Non-vacuity and sharpness witnesses**: Concrete witnesses establish nontrivial reducedness on `ℤ_(5)` pointed locally in `ZMod 5`, a nonzero proper nilradical on `ZMod 9` pointed locally in `ZMod 3`, failure of reducedness descent on the non-local product `ZMod 4 × ZMod 5` pointed in `ZMod 5`, and failure of reducedness descent even for a *local* non-reduced base ring `(ℚ[X, Y] ⧸ (X ^ 2, X * Y))_(X, Y)` equipped with a non-local homomorphism into `ℚ(Y)`.

**Main definitions**

- `PaperLib.StrictHenselization.quotientNilradicalColimitAlgebra`: canonical `(R ⧸ nilradical R)`-algebra structure on `algebra R Ω ⧸ nilradical (algebra R Ω)`.
- `PaperLib.StrictHenselization.quotientNilradicalAlgebra`: canonical `(R ⧸ nilradical R)`-algebra structure on any reduced `R`-algebra `Ω`.
- `PaperLib.StrictHenselization.reductionHom`: forward `(R ⧸ nilradical R)`-algebra homomorphism from `algebra R Ω ⧸ nilradical (algebra R Ω)` to `algebra (R ⧸ nilradical R) Ω`.
- `PaperLib.StrictHenselization.reductionAlgEquiv`: canonical `(R ⧸ nilradical R)`-algebra equivalence `(algebra R Ω ⧸ nilradical (algebra R Ω)) ≃ₐ[R ⧸ nilradical R]` `algebra (R ⧸ nilradical R) Ω`.
- `PaperLib.StrictHenselization.reductionRingEquiv`: self-contained ring equivalence for any reduced `R`-algebra `Ω` (in particular any field `Ω`).

**Main results**

- `PaperLib.StrictHenselization.isReduced`, `PaperLib.StrictHenselization.isReduced_iff_of_faithfullyFlat`, `PaperLib.StrictHenselization.isReduced_iff`: reducedness ascent and faithfully flat / local descent for pointed étale colimits.
- `PaperLib.StrictHenselization.nilradical_eq_map`, `PaperLib.StrictHenselization.comap_nilradical_of_faithfullyFlat`, `PaperLib.StrictHenselization.comap_nilradical`, `PaperLib.StrictHenselization.algebraMap_quotientNilradical_mk`: unconditional extension and faithfully flat / local contraction of the nilradical.
- `PaperLib.StrictHenselization.nilradical_le_ker_algebraMap`, `PaperLib.StrictHenselization.quotientNilradicalAlgebra_def`, `PaperLib.StrictHenselization.isScalarTower_quotientNilradicalAlgebra`: properties of the canonical `(R ⧸ nilradical R)`-algebra structure on a reduced `R`-algebra `Ω`.
- `PaperLib.StrictHenselization.reductionHom_def`, `PaperLib.StrictHenselization.reductionHom_mk`, `PaperLib.StrictHenselization.reductionAlgEquiv_def`, `PaperLib.StrictHenselization.reductionAlgEquiv_mk`, `PaperLib.StrictHenselization.reductionAlgEquiv_algebraMap`, `PaperLib.StrictHenselization.toTarget_reductionAlgEquiv_mk`, `PaperLib.StrictHenselization.reductionAlgEquiv_symm_map`, `PaperLib.StrictHenselization.reductionAlgEquiv_symm_algebraMap`: evaluation API for `reductionHom` and `reductionAlgEquiv`.
- `PaperLib.StrictHenselization.reductionRingEquiv_def`, `PaperLib.StrictHenselization.reductionRingEquiv_mk`, `PaperLib.StrictHenselization.reductionRingEquiv_algebraMap`, `PaperLib.StrictHenselization.toTarget_reductionRingEquiv_mk`, `PaperLib.StrictHenselization.reductionRingEquiv_symm_map`, `PaperLib.StrictHenselization.reductionRingEquiv_symm_algebraMap`: evaluation API for `reductionRingEquiv`.
- `PaperLib.StrictHenselization.nontrivial_and_isReduced_atPrime_span_five_int`, `PaperLib.StrictHenselization.nilradical_zmod_nine_ne_bot_and_ne_top`, `PaperLib.StrictHenselization.not_isReduced_prod_and_isReduced_algebra`, `PaperLib.StrictHenselization.exists_isLocalRing_not_isReduced_and_isReduced_algebra`: non-vacuity and locality-sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Unconditional ascent and faithfully flat descent of IsReduced along StrictHenselization, equality nilradical(R^{sh}) = nilradical(R) R^{sh}, and commutation of strict henselization with modulo-nilradical reduction. (32 declarations; Raynaud 1970; Bosch, Lütkebohmert & Raynaud 1990; Matsumura 1987)

**Sources**: [Raynaud 1970](https://doi.org/10.1007/bfb0069571), *Anneaux locaux henséliens*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Ind-Étale Absorption, Stalk Localization, and Transitivity of Pointed Étale Colimits

`PaperLib.RingTheory.Henselian.StrictHenselization.Transitivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Henselian/StrictHenselization/Transitivity.lean) · 63 public theorems · 28 definitions · 1,126 lines

Universal ind-étale lifting and absorption, localization invariance and prime-stalk identification, ordinary-to-strict and target-tower transitivity, and Galois automorphism classification for `TauCeti.StrictHenselization.algebra R Ω`.

**Main definitions**

- `PaperLib.StrictHenselization.indEtaleLift`: unique `R`-algebra lift of a pointing `A →ₐ[R] Ω` from an ind-étale `R`-algebra `A` to `TauCeti.StrictHenselization.algebra R Ω`.
- `PaperLib.StrictHenselization.indEtaleAbsorptionRingEquiv`, `PaperLib.StrictHenselization.etaleAbsorptionRingEquiv`, `PaperLib.StrictHenselization.targetCongr`: pointed ind-étale and étale absorption isomorphisms and target-equivalence functoriality.
- `PaperLib.StrictHenselization.localizationLift`, `PaperLib.StrictHenselization.localizationRingEquiv`, `PaperLib.StrictHenselization.primeStalkAtPrimeRingEquiv`, `PaperLib.StrictHenselization.primeStalkRingEquiv`: localization invariance and prime-stalk identification at `RingHom.ker (algebraMap R Ω)`.
- `PaperLib.StrictHenselization.pairHenselizationRingEquiv`, `PaperLib.StrictHenselization.fromHenselizationAbsorptionAlgEquiv`, `PaperLib.StrictHenselization.fromHenselizationAlgEquivOfIsSepClosed`, `PaperLib.StrictHenselization.towerAlgEquiv`, `PaperLib.StrictHenselization.towerSelfRingEquiv`: two-step ordinary-to-strict and iterated target-tower transitivity isomorphisms.
- `PaperLib.StrictHenselization.autCongr`, `PaperLib.StrictHenselization.localEndEquiv`, `PaperLib.StrictHenselization.autMulEquiv`: Galois action and classification of local endomorphisms and automorphisms of `TauCeti.StrictHenselization.algebra R Ω`.

**Main results**

- `PaperLib.StrictHenselization.toTarget_comp_bijective_of_indEtale`: bijectivity of postcomposition with `TauCeti.StrictHenselization.toTarget R Ω` on `A →ₐ[R] algebra R Ω` for ind-étale `A`.
- `PaperLib.StrictHenselization.bijective_map_of_indEtale`: bijectivity of the functorial map for pointed ind-étale `R`-algebras.
- `PaperLib.StrictHenselization.comap_maximalIdeal_algebraMap`, `PaperLib.StrictHenselization.map_ker_algebraMap_eq_maximalIdeal`: contraction and generation of the maximal ideal of `TauCeti.StrictHenselization.algebra R Ω` for field targets `Ω`.
- `PaperLib.StrictHenselization.bijective_fromHenselization`: bijectivity of the comparison map from the ordinary local henselization when `ResidueField R` is separably closed.
- `PaperLib.StrictHenselization.autCongr_injective`, `PaperLib.StrictHenselization.exists_aut_ne_refl_zloc5_quadF5`: injectivity of the Galois action and non-rigidity witness over `ℤ_{(5)}` and `𝔽₅[X] ⧸ (X ^ 2 - 2)`.

**Literature-linked results**

- *theorem, exact match* — Bijectivity of ind-etale universal lifts, identification of prime stalks of R^{sh} with strict henselizations of localizations R_p, transitivity (R^h)^{sh} ~= R^{sh} and (R^{sh})^{sh} ~= R^{sh}, and residue Galois functoriality. (73 declarations; Raynaud 1970; Bosch, Lütkebohmert & Raynaud 1990; Matsumura 1987)

**Sources**: [Raynaud 1970](https://doi.org/10.1007/bfb0069571), *Anneaux locaux henséliens*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Grothendieck's Geometric Unibranch Criterion via Strict Henselization

`PaperLib.RingTheory.Henselian.StrictHenselization.Unibranch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Henselian/StrictHenselization/Unibranch.lean) · 10 public theorems · 3 definitions · 823 lines

For any local ring `R`, this module establishes Grothendieck's characterization of geometric unibranchness (`IsLocalRing.IsGeometricallyUnibranch R`) via the strict henselization, together with strictly Henselian unibranch equivalences and permanence along separable residue extensions:

1. **Strictly Henselian local rings and reduction invariance**: Without Noetherian hypotheses, a strictly Henselian local ring `A` (`HenselianLocalRing A` with `IsSepClosed (ResidueField A)`) is geometrically unibranch if and only if it is unibranch, if and only if `A ⧸ nilradical A` is an integral domain (`PaperLib.IsLocalRing.isGeometricallyUnibranch_iff_isUnibranch_of_isSepClosed`, `PaperLib.IsLocalRing.isGeometricallyUnibranch_iff_isDomain_quotient_nilradical_of_isSepClosed`). A local ring `R` is geometrically unibranch if and only if its reduction `R ⧸ nilradical R` is geometrically unibranch (`PaperLib.IsLocalRing.isGeometricallyUnibranch_quotient_nilradical_iff`).
2. **Grothendieck's geometric unibranch criterion**: Without Noetherian hypotheses, for any local ring `R` and separably closed separable algebraic extension `Ω` of `ResidueField R`, `R` is geometrically unibranch if and only if `algebra R Ω ⧸ nilradical (algebra R Ω)` is an integral domain (`PaperLib.StrictHenselization.isGeometricallyUnibranch_iff_isDomain_quotient_nilradical`), and for reduced `R` if and only if `algebra R Ω` is an integral domain (`PaperLib.StrictHenselization.isGeometricallyUnibranch_iff_isDomain_of_isReduced`, Stacks Tag 06DM). Moreover, `algebra R E` stays geometrically unibranch for every separable algebraic extension `E` of `ResidueField R` (`PaperLib.StrictHenselization.isGeometricallyUnibranch_algebra`).

**Main results**

- `PaperLib.IsLocalRing.isGeometricallyUnibranch_iff_isUnibranch_of_isSepClosed`, `PaperLib.IsLocalRing.isGeometricallyUnibranch_iff_isDomain_quotient_nilradical_of_isSepClosed`, `PaperLib.IsLocalRing.IsGeometricallyUnibranch.of_henselianLocalRing_of_isSepClosed`, `PaperLib.IsLocalRing.isGeometricallyUnibranch_quotient_nilradical_iff`: strictly Henselian equivalences and reduction invariance of geometric unibranchness.
- `PaperLib.StrictHenselization.isDomain_quotient_nilradical_of_isGeometricallyUnibranch`, `PaperLib.StrictHenselization.isDomain_of_isGeometricallyUnibranch_of_isReduced`, `PaperLib.StrictHenselization.isGeometricallyUnibranch_iff_isDomain_quotient_nilradical`, `PaperLib.StrictHenselization.isGeometricallyUnibranch_iff_isDomain_of_isReduced`, `PaperLib.StrictHenselization.isGeometricallyUnibranch_algebra`, `PaperLib.StrictHenselization.isUnibranch_algebra_iff_isGeometricallyUnibranch`, `PaperLib.StrictHenselization.isGeometricallyUnibranch_algebra_iff`: Grothendieck's geometric unibranch criterion and permanence along separable residue extensions.

**Literature-linked results**

- *theorem, exact match* — Equivalence of IsGeometricallyUnibranch R with IsDomain(R^{sh} / nilradical(R^{sh})) (and with IsDomain(R^{sh}) when R is reduced) without Noetherian hypotheses. (11 declarations; Raynaud 1970; Bosch, Lütkebohmert & Raynaud 1990; Grothendieck & Dieudonné 1971; Matsumura 1987)

**Sources**: [Raynaud 1970](https://doi.org/10.1007/bfb0069571), *Anneaux locaux henséliens*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Henselian Valuation Subrings, Unique Valuation Extensions, and the Hensel–Rychlík Lemma

`PaperLib.RingTheory.Henselian.Valuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Henselian/Valuation.lean) · 40 public theorems · 3 definitions · 1,007 lines

This module develops Henselian valuation subrings, unique valuation extensions along algebraic field extensions, the norm criterion for integrality, and rank-free Hensel–Rychlík root lifting:

1. **Unique valuation extensions (`ValuationSubring`)**: every `O : ValuationSubring K` extends to any field extension `L / K` (`exists_comap_eq`). When `[HenselianLocalRing O]` and `[Algebra.IsAlgebraic K L]`, the unique extension `O.algebraicExtension L` equals `integralClosure O L` as a subring and is Henselian; conversely, uniqueness over finite extensions in the same universe characterizes `HenselianLocalRing O` (`henselianLocalRing_tfae`).
2. **Norm criterion**: for finite `L / K` over Henselian `O`, `x ∈ O.algebraicExtension L ↔ Algebra.norm K x ∈ O`, with matching `nonunits`, `maximalIdeal`, `IsUnit`, and `valuation` laws.
3. **Hensel–Rychlík root lifting (`Valuation`, `ValuationSubring`)**: for `v : Valuation K Γ₀` with `[HenselianLocalRing v.valuationSubring]` and `v (f(a₀)) < v (f'(a₀)) ^ 2`, `f'(a₀) ≠ 0` and there is a unique root `a` with `v (a - a₀) < v (f'(a₀))` (in `v.valuationSubring` and in `K`), satisfying `v (a - a₀) = v (f(a₀)) / v (f'(a₀))` and `v (f'(a)) = v (f'(a₀))`.
4. **Concrete witnesses (`ℚ⸨X⸩` and `ℚ`)**: `(Valued.v (R := F⸨X⸩)).valuationSubring` is Henselian with a non-unit-derivative Hensel–Rychlík lift over `ℚ⸨X⸩`, while `ratFiveValuationSubring` on `ℚ` is non-Henselian and splits in `AdjoinRoot (X ^ 2 - C 6 : ℚ[X])`.

**Main declarations**

- **Unique algebraic extension (`ValuationSubring`)**: `exists_comap_eq`, `eq_of_comap_eq`, `existsUnique_comap_eq`, `algebraicExtension`, `algebraicExtension_def`, `comap_algebraicExtension`, `eq_algebraicExtension_iff`, `toSubring_algebraicExtension`, `mem_algebraicExtension_iff`, `henselianLocalRing_algebraicExtension`, `toSubring_eq_integralClosure_of_comap_eq`, `henselianLocalRing_of_comap_eq`, `henselianLocalRing_of_forall_finite_comap_eq`, `henselianLocalRing_tfae`, `henselianLocalRing_iff_forall_algebraic_comap_eq`, `henselianLocalRing_iff_forall_finite_comap_eq`.
- **Norm integrality (`ValuationSubring`)**: `mem_of_comap_eq_iff_norm_mem`, `mem_algebraicExtension_iff_norm_mem`, `mem_nonunits_of_comap_eq_iff_norm_mem_nonunits`, `mem_nonunits_algebraicExtension_iff_norm_mem_nonunits`, `mem_maximalIdeal_algebraicExtension_iff_norm_mem_maximalIdeal`, `isUnit_algebraicExtension_iff_isUnit_norm`, `valuation_algebraicExtension_lt_one_iff_norm`, `valuation_algebraicExtension_eq_one_iff_norm`.
- **Hensel–Rychlík lifting (`Valuation`, `ValuationSubring`)**: `Valuation.coe_eval_derivative_ne_zero_of_lt_sq`, `Valuation.eval_derivative_ne_zero_of_lt_sq`, `Valuation.existsUnique_isRoot_valuation_sub_lt`, `Valuation.valuation_sub_eq_div_of_isRoot`, `Valuation.valuation_derivative_eval_eq_of_isRoot`, `Valuation.existsUnique_isRoot_map_valuation_sub_lt`, `Valuation.existsUnique_isRoot_valuation_sub_lt_of_map`, and `ValuationSubring` counterparts.
- **Concrete witnesses (`LaurentSeries`, `ValuationSubring`)**: `LaurentSeries.henselianLocalRing_valuationSubring`, `LaurentSeries.existsUnique_isRoot_nonunit_derivative_rat`, `ratFiveValuationSubring`, `ratFiveValuationSubring_def`, `mem_ratFiveValuationSubring_iff`, `maximalIdeal_ratFiveValuationSubring`, `irreducible_X_sq_sub_six_rat`, `exists_ne_comap_eq_ratFiveValuationSubring`, `not_henselianLocalRing_ratFiveValuationSubring`.

**Sources**: [Endler 1972](https://doi.org/10.1007/978-3-642-65505-0), *Valuation Theory*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Krull 1932](https://doi.org/10.1515/crll.1932.167.160), *Allgemeine Bewertungstheorie*; [Azumaya 1951](https://doi.org/10.1017/s0027763000010114), *On Maximally Central Algebras*; [Nagata 1953](https://doi.org/10.1017/s0027763000015439), *On the Theory of Henselian Rings*


