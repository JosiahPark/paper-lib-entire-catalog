# Valuation

Area `PaperLib.FieldTheory.Valuation` of DeepMind's PaperLib: 5 modules, 146 public theorems, 20 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChevalleyBaerKrull/PlaceBaerKrull` | 55 | Chevalley's Place Extension, Krull's Integral Closure Intersection, and Baer–Krull Theory |
| `HilbertRamificationKrasner/KrasnerHilbertRamification` | 31 | Krasner's Lemma, Ostrowski's Theorem, Hilbert Ramification, and Herbrand's Theorem |
| `KrasnerLemmaOstrowskiExt/OstrowskiKrasnerHenselian` | 10 | Ostrowski's Theorem, Henselian and Complete Norm Extensions, and Krasner's Lemma |
| `KrasnerLemmaOstrowskiExt/ValuationDefectRamification` | 9 | Fundamental Inequality, Valuation Defect, and DVR Ramification–Inertia Equality |
| `RiemannRochSectionDescentInterop/SectionRingDescent` | 41 | Section Rings of Divisors, Asymptotic Riemann--Roch Growth, and Genus-Zero Constant Descent |

### Chevalley's Place Extension, Krull's Integral Closure Intersection, and Baer–Krull Theory

`PaperLib.FieldTheory.Valuation.ChevalleyBaerKrull.PlaceBaerKrull` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Valuation/ChevalleyBaerKrull/PlaceBaerKrull.lean) · 55 public theorems · 7 definitions · 821 lines

This module develops valuation subrings, local dominance, Chevalley's place and valuation extension theorems, Krull's intersection characterization of integral closure, and the Baer–Krull correspondence for order-convex valuation rings in `namespace PaperLib.FieldTheory.Valuation`, bridging `Mathlib.RingTheory.Valuation`, `PaperLib.FieldTheory.OrderedField.ArtinSchreierReal.FormallyRealCone`, and `PaperLib.FieldTheory.IsRealClosed.RealClosure.OrderConvexValuation.BaerKrull`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.FieldTheory.Valuation.IsValuationSubring`: intrinsic predicate `∀ x : K, x ∈ R ∨ x⁻¹ ∈ R` on `Subring K`, with bridge `toValuationSubring` to `ValuationSubring K`.
- `PaperLib.FieldTheory.Valuation.LocallyDominates`: local dominance partial order on subrings of a field `K` (`LocallyDominates R S` means `S` locally dominates `R`, matching `R ≤ S` in `LocalSubring K`).
- `PaperLib.FieldTheory.Valuation.IsConvexValuationRing`: order-convexity (compatibility) of a valuation subring `V : ValuationSubring K` relative to an ordering cone `O : OrderingCone K`.
- `PaperLib.FieldTheory.Valuation.compatibleOrderingConesEquiv`, `PaperLib.FieldTheory.Valuation.residueOrderingCone`: equivalence with `PaperLib.OrderConvexValuation.compatibleOrderings V` and induced ordering cone on `IsLocalRing.ResidueField V`.

**Main results**

- `PaperLib.FieldTheory.Valuation.isMax_localSubring_iff_isValuationSubring`: maximal local subrings under local dominance are precisely the valuation subrings of `K`.
- `PaperLib.FieldTheory.Valuation.chevalley_localSubring_dominates_exists`, `PaperLib.FieldTheory.Valuation.chevalley_primeCenter_exists`, `PaperLib.FieldTheory.Valuation.chevalley_placeExtension_exists`, `PaperLib.FieldTheory.Valuation.chevalley_placeExtension_image_subset_nonunits`, `PaperLib.FieldTheory.Valuation.chevalley_ringHom_extension_exists`, `PaperLib.FieldTheory.Valuation.chevalley_valuationSubring_extension_exists`: Chevalley's place and valuation extension theorems.
- `PaperLib.FieldTheory.Valuation.integrallyClosed_eq_inter_valuationSubrings`, `PaperLib.FieldTheory.Valuation.mem_integralClosure_iff_forall_valuationSubring`, `PaperLib.FieldTheory.Valuation.isIntegrallyClosedIn_iff_eq_iInf_valuationSubrings`, `PaperLib.FieldTheory.Valuation.isIntegrallyClosedIn_iff_coe_eq_iInter_valuationSubrings`: Krull's characterization of integral closure as the intersection of valuation overrings.
- `PaperLib.FieldTheory.Valuation.isConvexValuationRing_tfae`, `PaperLib.FieldTheory.Valuation.isConvexValuationRing_mono_overring`, `PaperLib.FieldTheory.Valuation.isConvexValuationRing_total`: five-way equivalence, overring stability, and chain property for order-convex valuation rings.
- `PaperLib.FieldTheory.Valuation.baerKrull_fiber_nonempty_equiv`, `PaperLib.FieldTheory.Valuation.baerKrull_correspondence_nonempty_equiv`, `PaperLib.FieldTheory.Valuation.baerKrull_fiber_card`, `PaperLib.FieldTheory.Valuation.baerKrull_compatibleOrderings_card`, `PaperLib.FieldTheory.Valuation.baerKrull_compatibleOrderings_card_eq_mul_valueGroup`: Baer–Krull fiber and global product bijections together with `Nat.card` cardinality identities.

**Sources**: [Atiyah & Macdonald 1969](https://zbmath.org/?q=an%3A0175.03601), *Introduction to Commutative Algebra*; Bourbaki 1989, *Commutative Algebra. Chapters 1--7*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Lam 1984](https://doi.org/10.1216/rmj-1984-14-4-767), *An introduction to real algebra*; [Engler & Prestel 2005](https://doi.org/10.1007/3-540-30035-x), *Valued Fields*


### Krasner's Lemma, Ostrowski's Theorem, Hilbert Ramification, and Herbrand's Theorem

`PaperLib.FieldTheory.Valuation.HilbertRamificationKrasner.KrasnerHilbertRamification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Valuation/HilbertRamificationKrasner/KrasnerHilbertRamification.lean) · 31 public theorems · 1 definitions · 1,139 lines

This module develops results in valuation theory and local-field ramification, covering Krasner's lemma and local density, Ostrowski's theorem and the rational product formula, Hilbert's lower ramification filtration and different formula, and Herbrand's upper numbering.

**Main results**

- **Krasner's Lemma, Polynomial Continuity, and Local Density**:
- `PaperLib.FieldTheory.Valuation.conjugateGap_pos`, `PaperLib.FieldTheory.Valuation.conjugateFinset_erase_nonempty`: conjugate separation gaps.
- `PaperLib.FieldTheory.Valuation.krasnerLemma_completeNonarchimedean`, `PaperLib.FieldTheory.Valuation.krasnerLemma_completeNonarchimedean_mem`, `PaperLib.FieldTheory.Valuation.krasnerLemma_completeNonarchimedean_le`, `PaperLib.FieldTheory.Valuation.krasnerLemma_completeNonarchimedean_inf'`, and `PaperLib.FieldTheory.Valuation.krasnerLemma_completeNonarchimedean_galois`: Krasner's lemma over complete nontrivially normed nonarchimedean fields in conjugate-distance, minimum conjugate-gap (`Finset.inf'`), and Galois-automorphism forms.
- `PaperLib.FieldTheory.Valuation.krasner_polynomial_perturbation`: sufficiently close monic perturbations of `minpoly K α` admit roots generating `K⟮α⟯ = K⟮β⟯` and remain irreducible.
- `PaperLib.FieldTheory.Valuation.numberField_denseRange_adicCompletion`, `PaperLib.FieldTheory.Valuation.nontriviallyNormedField_adicCompletion`, `PaperLib.FieldTheory.Valuation.exists_global_root_of_dense_complete`, `PaperLib.FieldTheory.Valuation.adicCompletion_finiteExtension_generated_by_global_root`, and `PaperLib.FieldTheory.Valuation.adicCompletion_finiteExtension_primitive_global_root`: density of number fields in their completions, nontrivial norm on `v.adicCompletion F`, and generation of finite extensions by roots of monic irreducible global polynomials.
- `PaperLib.FieldTheory.Valuation.padic_algebraicClosure_isKrasner`: spectral norm equips `AlgebraicClosure ℚ_[p]` with a Krasner extension structure over `ℚ_[p]`.
- **Ostrowski's Theorem on `ℚ` and the Rational Product Formula**:
- `PaperLib.FieldTheory.Valuation.ostrowski_rat_classification` and `PaperLib.FieldTheory.Valuation.ostrowski_padic_not_isEquiv_of_ne`: classification of nontrivial real-valued absolute values on `ℚ` with pairwise distinctness of all places.
- `PaperLib.FieldTheory.Valuation.ostrowski_isEquiv_real_iff_rpow`, `PaperLib.FieldTheory.Valuation.ostrowski_real_rpow_exists_absoluteValue`, `PaperLib.FieldTheory.Valuation.ostrowski_real_rpow_triangle_fails_of_one_lt`, `PaperLib.FieldTheory.Valuation.ostrowski_isEquiv_padic_iff_rpow`, and `PaperLib.FieldTheory.Valuation.ostrowski_padic_rpow_exists_absoluteValue`: power-law characterizations and sharpness (`c ∈ (0, 1]` for the real place, `c > 0` for `p`-adic places).
- `PaperLib.FieldTheory.Valuation.ostrowski_isNonarchimedean_iff_nat_le_one`, `PaperLib.FieldTheory.Valuation.ostrowski_isNonarchimedean_iff_padic`, and `PaperLib.FieldTheory.Valuation.rat_product_formula`.
- **Hilbert's Lower Ramification Filtration, Graded Quotients, Sylow `p`-Subgroup, and Solvability**:
- `PaperLib.FieldTheory.Valuation.isSolvable_lowerRamificationGroup_one`, `PaperLib.FieldTheory.Valuation.isSolvable_lowerRamificationGroup_zero`, `PaperLib.FieldTheory.Valuation.isSolvable_gal_of_isNonarchimedeanLocalField`, and `PaperLib.FieldTheory.Valuation.hilbertRamification_filtration_quotients`: antitone normal filtration `G_{-1} = ⊤`, eventual vanishing, cyclic tame quotient `G_0 / G_1 ↪ 𝓀[L]ˣ`, additive wild quotients `G_{n+1} / G_{n+2} ↪ (𝓀[L], +)`, uniqueness and normality of `G_1` as the Sylow `p`-subgroup of `G_0`, and solvability of `G_0` and `Gal(L/K)`.
- **Hilbert's Different Formula and Herbrand's Upper Numbering**:
- `PaperLib.FieldTheory.Valuation.isTamelyRamified_iff_lowerRamificationGroup_one_eq_bot`, `PaperLib.FieldTheory.Valuation.isWildlyRamified_iff_lowerRamificationGroup_one_ne_bot`, and `PaperLib.FieldTheory.Valuation.differentExponent_hilbertRamification_sum`: `𝔇_{L/K} = 𝔪_L^{d(L/K)}`, Hilbert's sum formula `d(L/K) = ∑_{i ≥ 0} (#G_i - 1)`, finite truncations, and exact tame/wild criteria.
- `PaperLib.FieldTheory.Valuation.herbrand_integral_and_nat_sum` and `PaperLib.FieldTheory.Valuation.herbrand_ramification_quotient_bridge`: strict monotonicity, integral and finite-sum formulas, upper-lower transition, and quotient compatibility.

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic number theory*; [Ostrowski 1916](https://doi.org/10.1007/bf02422947), *Über einige Lösungen der Funktionalgleichung ψ(x) · ψ(x) = ψ(xy)*; Serre 1968, *Corps locaux*


### Ostrowski's Theorem, Henselian and Complete Norm Extensions, and Krasner's Lemma

`PaperLib.FieldTheory.Valuation.KrasnerLemmaOstrowskiExt.OstrowskiKrasnerHenselian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Valuation/KrasnerLemmaOstrowskiExt/OstrowskiKrasnerHenselian.lean) · 10 public theorems · 0 definitions · 899 lines

This module develops three foundational pillars of valuation theory and local fields:

1. **Ostrowski's classification on `ℚ`**: exclusive dichotomy (`Xor`) between Archimedean `v q = |(q : ℝ)| ^ c` (`0 < c ≤ 1`) and unique `p`-adic `v q = (padicNorm p q : ℝ) ^ c` (`c > 0`, `v p < 1`, ultrametric), deduced from Mathlib's `Rat.AbsoluteValue.equiv_real_or_padic`.
2. **Henselian and complete norm formulas**: `OL.valuation x ^ [L : K] = ValueGroup.map O OL (O.valuation (Algebra.norm K x))` over Henselian `O`, uniqueness of extending multiplicative norms over complete nontrivially normed fields `K`, and `‖x‖ = ‖Algebra.norm K x‖ ^ [L : K]⁻¹` in both the ultrametric and Archimedean cases (via Ostrowski and Gelfand–Mazur).
3. **Krasner's lemma and root continuity**: closest-conjugate subextension inclusion in both the complete ultrametric normed setting and the rank-free Henselian valuation-ring setting, and local root and subextension continuity under coefficientwise perturbation of separable polynomials.

**Main results**

- `PaperLib.FieldTheory.Valuation.ostrowski_archimedean_classification`, `PaperLib.FieldTheory.Valuation.ostrowski_nonarchimedean_classification`, `PaperLib.FieldTheory.Valuation.ostrowskiClassification_rationalValuations`: explicit exponent and ultrametricity classification of nontrivial absolute values on `ℚ`.
- `PaperLib.FieldTheory.Valuation.henselian_valuation_pow_finrank_eq_norm`: Henselian norm-valuation identity `OL.valuation x ^ [L : K] = ValueGroup.map O OL (O.valuation (Algebra.norm K x))`.
- `PaperLib.FieldTheory.Valuation.complete_norm_unique`, `PaperLib.FieldTheory.Valuation.complete_norm_eq_norm_rpow_inv_finrank`: uniqueness of extending multiplicative norms and `‖x‖ = ‖Algebra.norm K x‖ ^ [L : K]⁻¹` over complete fields.
- `PaperLib.FieldTheory.Valuation.krasnerLemma_closestConjugate_subextension`, `PaperLib.FieldTheory.Valuation.krasnerLemma_henselian_subextension`: Krasner's lemma in the complete ultrametric normed and rank-free Henselian valuation-ring settings.
- `PaperLib.FieldTheory.Valuation.exists_root_near_of_separable_perturbation`, `PaperLib.FieldTheory.Valuation.subextension_eq_of_separable_irred_perturbation`: local root and subextension continuity for separable and irreducible polynomial perturbations.

**Sources**: [Ostrowski 1916](https://doi.org/10.1007/bf02422947), *Über einige Lösungen der Funktionalgleichung ψ(x) · ψ(x) = ψ(xy)*; [Cassels 1986](https://doi.org/10.1017/cbo9781139171885), *Local Fields*; [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis: A Systematic Approach to Rigid Analytic Geometry*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic number theory*; Serre 1968, *Corps locaux*


### Fundamental Inequality, Valuation Defect, and DVR Ramification–Inertia Equality

`PaperLib.FieldTheory.Valuation.KrasnerLemmaOstrowskiExt.ValuationDefectRamification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Valuation/KrasnerLemmaOstrowskiExt/ValuationDefectRamification.lean) · 9 public theorems · 6 definitions · 667 lines

This module develops the valuation extension defect, the fundamental inequality in finite field extensions, prime-degree Galois defect classification, and the Dedekind and discrete valuation ring ramification–inertia sum identities under standard Lean axioms.

**Main definitions**

- `PaperLib.FieldTheory.Valuation.valuationExtensionDefect`: the defect `δ(L / K, A) := [L : K] - ∑_{B | A} e_B f_B` for a finite field extension `L / K` and valuation subring `A` of `K`.
- `PaperLib.FieldTheory.Valuation.dvrPrimesOverEquivExtensions`: canonical bijection between primes of `integralClosure A L` over `IsLocalRing.maximalIdeal A` and `A.extensions L` for a discrete valuation subring `A` and finite separable `L / K`.

**Main results**

- `PaperLib.FieldTheory.Valuation.valuationExtensionDefect_def`, `PaperLib.FieldTheory.Valuation.fundamentalInequality_sumEfLeDegree_defect`, `PaperLib.FieldTheory.Valuation.valuationExtensionDefect_eq_zero_iff`: defining formula, fundamental inequality `∑ e_B f_B ≤ [L : K]` with `∑ e_B f_B + δ = [L : K]`, and zero-defect characterization.
- `PaperLib.FieldTheory.Valuation.prime_galois_defect_classification`: 4-way classification of `(g, e, f, d)` in prime-degree Galois extensions.
- `PaperLib.FieldTheory.Valuation.dedekind_sum_ramification_inertia_eq_finrank`: Dedekind ramification–inertia identity `∑_{P | p} e(P / R) f(P / R) = [L : K]`.
- `PaperLib.FieldTheory.Valuation.mem_dvrPrimesOverEquivExtensions_apply_iff`, `PaperLib.FieldTheory.Valuation.mem_dvrPrimesOverEquivExtensions_symm_iff`: localization and valuation characterizations of the DVR primes-over bijection.
- `PaperLib.FieldTheory.Valuation.dvr_separable_sum_ramification_inertia_eq_finrank`, `PaperLib.FieldTheory.Valuation.dvr_valuationExtensionDefect_eq_zero`: equality `∑ e_B f_B = [L : K]` and vanishing of defect over a discrete valuation subring for any finite separable extension.

**Sources**: Bourbaki 1989, *Commutative Algebra. Chapters 1--7*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic number theory*; Serre 1968, *Corps locaux*


### Section Rings of Divisors, Asymptotic Riemann--Roch Growth, and Genus-Zero Constant Descent

`PaperLib.FieldTheory.Valuation.RiemannRochSectionDescentInterop.SectionRingDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Valuation/RiemannRochSectionDescentInterop/SectionRingDescent.lean) · 41 public theorems · 6 definitions · 1,402 lines

This module develops properties of the graded section ring `TauCeti.Divisor.sectionRing D = ⨁ₙ L(nD)` of a divisor on an algebraic function field `F / k`, asymptotic Riemann--Roch dimension formulas, vanishing of the index of specialty in genus zero, and Chevalley's genus-zero constant-descent theorem over a perfect base field.

**Main definitions**

- `PaperLib.FieldTheory.RiemannRochSectionDescentInterop.sectionRingGradeEquiv`: the `k`-linear isomorphism `L(nD) ≃ₗ[k] Divisor.sectionRingGrade D n` for every `n : ℕ`.
- `PaperLib.FieldTheory.RiemannRochSectionDescentInterop.monomialDegreeOneMulGradeMap`: the `k`-linear shift map `sectionRingGrade D n →ₗ[k] sectionRingGrade D (n + 1)` given by multiplication by `s X` for `s ∈ L(D)`.
- `PaperLib.FieldTheory.RiemannRochSectionDescentInterop.sectionRingPolesMap`: the injective `k`-algebra homomorphism `sectionRing (z)_∞ →ₐ[k] sectionRing (z)_∞'` induced by a function-field extension `F' / k'` over `F / k`.

**Main results**

- `sectionRingGrade_dim_eq_divisorDim`: `finrank k (sectionRingGrade D n) = Divisor.dim (n • D)`, together with degree-zero, degree-one, monotonicity, linear-equivalence invariance, positive-part upper bound, and Riemann lower bound corollaries.
- `monomialDegreeOne_gradedMul_injective`, `sectionRingGrade_dim_mono_degree`, `dim_add_le_one_add_finrank_mul_riemannRochSpace`, `sectionRingGrade_mul_superadditive`, and `sectionRingGrade_poles_superadditive`: injectivity of multiplication by nonzero degree-one sections and superadditivity of graded dimensions under boundary-attaining sections.
- `sectionRingGrade_dim_eq_of_two_mul_genus_sub_one_le` and `sectionRing_hilbertGrowth_riemannRoch`: for `deg D > 0` over an exact constant field, `finrank k (sectionRingGrade D n) = n * deg D + 1 - g` whenever `2g - 1 ≤ n * deg D` (and in particular eventually for large `n`), with Hilbert slope and nonspeciality corollaries.
- `genusZero_indexOfSpecialty_vanishing` and `genusZero_indexOfSpecialty_eq_zero_iff`: in genus zero over an exact constant field, `i(D) = 0 ↔ -1 ≤ deg D`, yielding exact linear growth `finrank k (sectionRingGrade D n) = n * deg D + 1` for every divisor with `0 ≤ deg D`.
- `genusZeroDescent_sectionRing_polyBound`, `genusZeroDescent_indexOfSpecialty_vanishing`, and `genusZeroDescent_sectionRing_poles_eq`: over a perfect base field `k`, if a linearly disjoint constant extension `M / k` trivializes `F · M ≃ₐ[M] RatFunc M`, then `k` is exact in `F`, `i(D) = 0` for `deg D ≥ -1`, and `finrank k (sectionRingGrade D n) = n * deg D + 1` for every divisor `D` with `deg D ≥ 0`.
- Examples over `RatFunc ℚ` illustrating the dimension formulas and sharpness bounds.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Graded isomorphism L(nD) ≃ R(D)_n, Riemann's inequality, nonspeciality for deg(nD) ≥ 2g - 1, and asymptotic linear Riemann–Roch Hilbert growth dim_k R(D)_n = n deg(D) + 1 - g. (7 declarations; Stichtenoth 2009; Hartshorne 1977; Rosen 2002)
- *theorem, close match* — Superadditivity of Riemann–Roch dimensions and graded section-ring pieces under boundary-attaining sections (in particular for pole divisors). (4 declarations; Stichtenoth 2009; Chevalley 1951)
- *theorem, exact match* — Genus-zero vanishing of the index of specialty for deg(D) ≥ -1 and Chevalley's genus-zero constant-field descent when a linearly disjoint constant extension becomes rational over a perfect base field. (8 declarations; Chevalley 1951; Stichtenoth 2009)

**Sources**: [Chevalley 1951](https://doi.org/10.1090/surv/006), *Introduction to the Theory of Algebraic Functions of One Variable*; [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Rosen 2002](https://doi.org/10.1007/978-1-4757-6046-0), *Number Theory in Function Fields*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


