# Filtration

Area `PaperLib.RingTheory.Filtration` of DeepMind's PaperLib: 16 modules, 889 public theorems, 214 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 90 | Decreasing Filtrations, Associated Graded Modules, and Multiplicative Ideal Filtrations |
| `BrodmannStability` | 18 | Ratliff's Lemma and Brodmann's Asymptotic Stability Theorem |
| `CompletePullback` | 79 | Complete Descending Filtrations, Pullback of Completion, and Arithmetic Fracture |
| `DescendingGraded` | 36 | Descending `ℕ`-Filtrations and Associated Graded Algebras |
| `EakinSathaye` | 13 | Maximal-Ideal Generator Bounds and the Eakin–Sathaye Theorem |
| `ExtendedRees` | 114 | Extended Rees Algebras of Multiplicative Filtrations, Fiber Deformations, and the Zoom Action |
| `HilbertCoeff` | 79 | Ideal Reductions, Binomial Hilbert Coefficients, and the L-Construction |
| `HilbertSamuel` | 27 | Hilbert–Samuel Polynomials of Graded Artinian Ideals and Veronese Powers |
| `IntegralClosure` | 56 | Integral Closure of Ideals, Power Containment, and Asymptotically Normal Ideals |
| `MinimalReduction` | 66 | Minimal Reductions, Artinian Flat Base Change, and Uniform Closure Properties |
| `Multiplicity` | 16 | One-Dimensional Hilbert–Samuel Multiplicity and Nagata's Rational Extension |
| `NormalFlatness` | 49 | Normal-Cone Graded Pieces, Graded Regularity, and Hironaka Normal Flatness |
| `NormalTangentCone` | 125 | Associated Graded Rings of Multiplicative Filtrations, Normal Tangent Cones, and Good Ideals |
| `OrderValuation` | 78 | Sublevel Valuation Filtrations, Quasi-Monomial Rays, and Order Valuations |
| `PrincipalReduction` | 13 | Basic Ideals, Principal Reductions, and Superficial Elements |
| `Ulrich` | 30 | Ulrich Modules, `I`-Ulrich Modules, Normalization Colength, and One-Dimensional Rees Multiplicity |

### Decreasing Filtrations, Associated Graded Modules, and Multiplicative Ideal Filtrations

`PaperLib.RingTheory.Filtration.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Filtration/Basic.lean) · 90 public theorems · 24 definitions · 880 lines

This module develops decreasing `I`-filtrations on `R`-modules, associated graded modules and functoriality along filtered linear maps, Rees submodule generic fiber recovery at `X = 1`, and unbundled multiplicative ideal filtrations bridged directly to `TauCeti.AlgFiltration`, `TauCeti.coeffSubalgebra`, and `Ideal.AssociatedGraded`.

**Main declarations**

- `Ideal.Filtration.IsExhaustive`, `Ideal.Filtration.IsSeparated`, `Ideal.Filtration.IsGood`, `Ideal.adicFiltration`, `Ideal.adicFiltration_le_of_isExhaustive`, `Ideal.Filtration.isGood_iff_isExhaustive_and_submodule_fg`, `Ideal.isSeparated_adicFiltration_of_le_jacobson`, `Ideal.isSeparated_adicFiltration_of_isLocalRing`: exhaustive, separated, and `I`-good module filtrations, `I`-adic minimality, Rees module finiteness, and Krull separation.
- `Ideal.Filtration.stepSubmodule`, `Ideal.Filtration.GradedPiece`, `Ideal.Filtration.gradedProj`, `Ideal.Filtration.AssociatedGraded`, `Ideal.Filtration.IsFilteredLinearMap`, `Ideal.Filtration.mapGradedPiece`, `Ideal.Filtration.mapAssociatedGraded`, `Ideal.adicFiltrationGradedPieceEquiv`, `Ideal.adicFiltrationAssociatedGradedEquiv`: associated graded modules, functoriality, and `R`-linear equivalences to `Ideal.AssociatedGraded`.
- `Ideal.Filtration.mem_N_iff_single_mem_submodule`, `Ideal.Filtration.submodule_injective`, `Ideal.Filtration.smul_X_injective`, `Ideal.Filtration.eval_one_mem_N_zero`, `Ideal.Filtration.map_eval_one_submodule_eq`, `Ideal.Filtration.eval_one_surjective_of_isExhaustive`: Rees submodule injectivity, `X`-torsion-freeness on `M[X]`, and generic fiber recovery at `X = 1`.
- `Ideal.IsMulFiltration`, `Ideal.IsMulFiltration.instGradedMonoid`, `Ideal.IsMulFiltration.toAlgFiltration`, `Ideal.instIsMulFiltrationAlgFiltrationIdeal`, `Ideal.IsFinitelyGeneratedRees`, `Ideal.IsIntegralAssociatedGraded`, `Ideal.IsProperFiltration`, `Ideal.IsStableMulFiltration`, `Ideal.veroneseFiltration`, `Ideal.IsVeroneseAdic`, `Ideal.IsMulFiltration.toFiltration`, `Ideal.shiftedTwoMulFiltration`, `Ideal.not_isVeroneseAdic_shiftedTwoMulFiltration`: multiplicative ideal filtrations, `TauCeti` bridges, Veronese stability, and `ℤ` witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves that good filtrations are exhaustive and stable, adic filtrations are good, and adic filtrations in the Jacobson radical of a Noetherian ring are separated (Krull intersection). (6 declarations; Atiyah & Macdonald 1969)

**Sources**: Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Ratliff's Lemma and Brodmann's Asymptotic Stability Theorem

`PaperLib.RingTheory.Filtration.BrodmannStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Filtration/BrodmannStability.lean) · 18 public theorems · 9 definitions · 785 lines

This module proves Ratliff's lemma on asymptotic submodule and ideal colons `(I^(n+1) M :_M I) = I^n M`, Brodmann's asymptotic stability theorem for `associatedPrimes R ((I.adicFiltration M).GradedPiece n)` and `associatedPrimes R (M ⧸ I^n M)` over a commutative Noetherian ring `R`, and the API for `Ideal.asymptoticAssociatedPrimes I`, under standard Lean axioms.

**Main declarations**

- `Submodule.colonIdeal` (and `_def`, `mem_colonIdeal_iff`, `colonIdeal_eq_colon`): submodule colon `(N :_M I)` by an ideal.
- `Ideal.exists_colonIdeal_pow_smul_eq`, `Ideal.exists_colon_pow_eq`: Ratliff's lemma for modules and Noetherian domains.
- `Ideal.finite_iUnion_associatedPrimes_adicGradedPiece`, `Ideal.associatedPrimes_gradedPiece_eventually_constant`, `Ideal.associatedPrimes_quotient_pow_smul_eventually_constant`, `Ideal.associatedPrimes_quotient_pow_eventually_constant`: Brodmann's stability theorem.
- `Ideal.asymptoticAssociatedPrimes` (and `_def`, `mem_asymptoticAssociatedPrimes_iff`, `exists_associatedPrimes_quotient_pow_eq_asymptotic`, `asymptoticAssociatedPrimes_finite`, `isPrime_of_mem_asymptoticAssociatedPrimes`, `le_of_mem_asymptoticAssociatedPrimes`, `isHomogeneous_of_mem_asymptoticAssociatedPrimes`, `asymptoticAssociatedPrimes_top`, `asymptoticAssociatedPrimes_span_two_int`): asymptotic associated primes API and examples.

**Literature-linked results**

- *theorem, exact match* — Proves Ratliff asymptotic colon stabilization and Brodmann asymptotic stability of associated primes for both I^n M / I^{n+1} M and M / I^n M over a Noetherian ring. (8 declarations; Brodmann 1979)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Huneke & Swanson 2006](https://openalex.org/W584788542), *Integral closure of ideals, rings, and modules*; [Brodmann 1979](https://doi.org/10.2307/2042097), *Asymptotic stability of Ass(M/I^n M)*


### Complete Descending Filtrations, Pullback of Completion, and Arithmetic Fracture

`PaperLib.RingTheory.Filtration.CompletePullback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Filtration/CompletePullback.lean) · 79 public theorems · 27 definitions · 1,066 lines

This module develops $\mathbb{Z}$-indexed descending filtrations on modules over a commutative ring, their filtered completions and pullback-of-completion squares, strictness and injectivity criteria via associated graded maps, abelian-group arithmetic fracture pullback squares, and binary Chinese Remainder splittings of module adic completions.

**Main declarations**

- `Submodule.DescendingFiltration`, `Submodule.DescendingFiltration.grSubmodule`, `Submodule.DescendingFiltration.gr`, `Submodule.DescendingFiltration.grMk`, `Submodule.DescendingFiltration.IsExhaustive`, `Submodule.DescendingFiltration.IsSeparated`, `Submodule.DescendingFiltration.IsNonnegative`, `Submodule.DescendingFiltration.ofIdealPow`, `Submodule.DescendingFiltration.comap`, `Submodule.DescendingFiltration.IsFilteredHom`, `Submodule.DescendingFiltration.grMap`: $\mathbb{Z}$-indexed descending filtrations, associated graded quotients, canonical constructors, and filtered homomorphism functoriality.
- `Submodule.DescendingFiltration.Completion`, `Submodule.DescendingFiltration.eval`, `Submodule.DescendingFiltration.toCompletion`, `Submodule.DescendingFiltration.completionFiltration`, `Submodule.DescendingFiltration.IsComplete`, `Submodule.DescendingFiltration.completionFiltration_isSeparated`, `Submodule.DescendingFiltration.completionFiltration_isComplete`, `Submodule.DescendingFiltration.gr_toCompletion_bijective`, `Submodule.DescendingFiltration.grToCompletionEquiv`, `Submodule.DescendingFiltration.step_eq_comap_toCompletion`, `Submodule.DescendingFiltration.mapCompletion`: filtered completion, separatedness and completeness of the completion filtration, associated graded isomorphism, and the pullback-of-completion theorem.
- `Submodule.DescendingFiltration.strict_of_grMap_injective`, `Submodule.DescendingFiltration.injective_and_strict_of_grMap_injective`, `Submodule.DescendingFiltration.not_injective_fst_of_not_isSeparated`: strictness and injectivity detection on associated graded modules together with a non-separated sharpness counterexample.
- `AdicCompletion.arithmeticFractureToLocComp`, `AdicCompletion.arithmeticFractureIncl`, `AdicCompletion.arithmeticFracture_comm`, `AdicCompletion.arithmeticFractureIncl_injective`, `AdicCompletion.arithmeticFracture_existsUnique`, `AdicCompletion.mulLinearEquivProd`: arithmetic fracture pullback square for $N$-torsion-free abelian groups, binary Chinese Remainder splitting for comaximal ideals, and nontrivial positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Proves completeness of the completion filtration, isomorphism on associated graded modules, strictness and injectivity criteria from associated graded maps, and arithmetic fracture uniqueness. (7 declarations; Bourbaki 1989)

**Sources**: Bourbaki 1989, *Commutative algebra. Chapters 1--7*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*


### Descending `ℕ`-Filtrations and Associated Graded Algebras

`PaperLib.RingTheory.Filtration.DescendingGraded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Filtration/DescendingGraded.lean) · 36 public theorems · 13 definitions · 625 lines

For a descending `ℕ`-filtration `F : ℕ → Submodule R A` on a unital associative `R`-algebra `A` satisfying `Algebra.DescendingFiltration.IsMultiplicative F` (`F 0 = ⊤`, `Antitone F`, and `F i * F j ⊆ F (i + j)`), this module constructs the associated graded `R`-algebra `Algebra.DescendingFiltration.AssociatedGraded F = ⨁ n, GradedPiece F n` with `GradedPiece F n = F n ⧸ (F (n + 1)).comap (F n).subtype`, together with principal symbol maps, functoriality along filtered `R`-algebra homomorphisms, and injective compatibility under restriction to subalgebras.

**Main declarations**

- `Algebra.DescendingFiltration.IsMultiplicative`, `Algebra.DescendingFiltration.GradedPiece`, `Algebra.DescendingFiltration.AssociatedGraded`, `Algebra.DescendingFiltration.principalSymbol`, `Algebra.DescendingFiltration.symbol`.
- `Algebra.DescendingFiltration.gradedMul`, `Algebra.DescendingFiltration.gradedOne`, `Algebra.DescendingFiltration.gradedAlgebraMapZero`, `Algebra.DescendingFiltration.instGMonoid`, `Algebra.DescendingFiltration.instGRing`, `Algebra.DescendingFiltration.instGAlgebra`, `Algebra.DescendingFiltration.instRingAssociatedGraded`.
- `Algebra.DescendingFiltration.IsFilteredAlgHom`, `Algebra.DescendingFiltration.mapGradedPiece`, `Algebra.DescendingFiltration.mapAssociatedGraded`.
- `Algebra.DescendingFiltration.subalgebraRestrict`, `Algebra.DescendingFiltration.subalgebraMap`, `Algebra.DescendingFiltration.subalgebraMap_injective`.

**Literature-linked results**

- *theorem, exact match* — Proves multiplicativity of symbols and functoriality of the associated graded algebra construction along filtered algebra homomorphisms. (6 declarations; Bourbaki 1989)

**Sources**: Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Tignol & Wadsworth 2015](https://doi.org/10.1007/978-3-319-16360-4), *Value Functions on Simple Algebras, and Associated Graded Rings*


### Maximal-Ideal Generator Bounds and the Eakin–Sathaye Theorem

`PaperLib.RingTheory.Filtration.EakinSathaye` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Filtration/EakinSathaye.lean) · 13 public theorems · 20 definitions · 1,487 lines

**Main declarations**

- `IsLocalRing.length_quotient_pow_smul_top_le`, `IsLocalRing.length_quotient_sup_span_pow_le`: filtration length bounds under raising elements to powers.
- `IsLocalRing.spanFinrank_le_length_quotient_span_singleton`, `IsLocalRing.spanFinrank_maximalIdeal_pow_le`: maximal-ideal power generator bound from parameter colength (`μ_A(𝔪^h) ≤ h^(d-1) * ℓ_A(A/Q) + d - 1`).
- `IsLocalRing.eakin_sathaye`: the Eakin–Sathaye theorem over a Noetherian local ring with infinite residue field (`(I ^ h).spanFinrank < Nat.choose (h + d) d` implies `d` elements of `I` generate a reduction at level `h - 1`).
- `IsLocalRing.isMaximalPrimary_of_isReductionOn`, `IsLocalRing.isMinimalReduction_of_span_fin_isReductionOn`: reductions of `𝔪`-primary ideals are `𝔪`-primary, and `d`-generated reductions in dimension `d` are minimal.
- `IsLocalRing.length_quotient_ne_top_of_isMaximalPrimary`, `IsLocalRing.one_le_length_quotient_of_isMaximalPrimary`: finiteness and positivity of parameter colength.
- `IsLocalRing.exists_minimalReduction_maximalIdeal_reductionNumber_le`, `IsLocalRing.minReductionNumber_maximalIdeal_le`: factorial-colength bound `r(𝔪) ≤ d! * ℓ_A(A/Q) - 1`.
- `IsLocalRing.witness_powerSeries_maximalIdeal`, `IsLocalRing.witness_powerSeries_square`: concrete sharpness and non-maximal parameter ideal witnesses over `ℚ⟦X⟧`.

**Literature-linked results**

- *theorem, exact match* — Proves the Eakin–Sathaye theorem bounding reduction numbers of ideals in local rings from minimal generator counts of powers, along with maximal-ideal generator bounds from parameter colength. (6 declarations; Eakin & Sathaye 1976)

**Sources**: [Huneke & Swanson 2006](https://openalex.org/W584788542), *Integral closure of ideals, rings, and modules*; [Eakin & Sathaye 1976](https://doi.org/10.1016/0021-8693(76)90192-7), *Prestable ideals*; [Sally 1977](https://doi.org/10.1215/kjm/1250522807), *On the associated graded ring of a local Cohen-Macaulay ring*


### Extended Rees Algebras of Multiplicative Filtrations, Fiber Deformations, and the Zoom Action

`PaperLib.RingTheory.Filtration.ExtendedRees` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Filtration/ExtendedRees.lean) · 114 public theorems · 22 definitions · 1,459 lines

For a decreasing multiplicative ideal filtration `F : ℕ → Ideal R` (`[Ideal.IsMulFiltration F]`), extending `F` by `⊤` in negative degrees produces a `ℤ`-graded multiplicative ideal family `Ideal.IsMulFiltration.extendedPiece F` whose Laurent subalgebra `Ideal.IsMulFiltration.extendedRees F ⊆ R[T;T⁻¹]` (with inverse deformation parameter `u := invParam F = T⁻¹`) organizes the degeneration of `R` to `Ideal.IsMulFiltration.AssociatedGraded F` into an `Rˣ`-equivariant algebraic family:

1. **Extended pieces and `ℤ`-graded extended Rees subalgebra**: `extendedPiece F`, `extendedRees F`, homogeneous monomials `single ha`, regular inverse parameter `invParam F`, internal `ℤ`-grading `grade F` (`GradedAlgebra (grade F)`), `(invParam F)^k`-contraction, localization away from `invParam F`, and the adic bridge `extendedReesPowAlgEquiv`.
2. **Special fiber at `u = 0` and generic fibers at `u = c` (`c : Rˣ`)**: surjective `R`-algebra projection `toAssociatedGraded F` with kernel `(invParam F)` inducing `quotientInvParamEquivAssociatedGraded F`, and unit specializations `evalInvParam F c` / `evalParam F t` with kernel `(invParam F - c)` inducing `quotientInvParamSubEquiv F c`.
3. **Zoom action and filtered functoriality**: the `Rˣ`-action `zoomAut F` on `extendedRees F` and `gradedZoomAut F` on `AssociatedGraded F` intertwining generic and special fibers, together with covariant functoriality `mapExtendedRees` and `mapAssociatedGradedAlgHom` along filtered `S`-algebra homomorphisms and non-adic witnesses on `Ideal.shiftedTwoMulFiltration` over `ℤ`.

**Main declarations**

- `Ideal.IsMulFiltration.extendedPiece`, `Ideal.IsMulFiltration.extendedPiece_antitone`, `Ideal.IsMulFiltration.extendedPiece_mul_le`, `Ideal.IsMulFiltration.instGradedMonoidExtendedPiece`.
- `Ideal.IsMulFiltration.extendedRees`, `Ideal.IsMulFiltration.mem_extendedRees_iff`, `Ideal.IsMulFiltration.mem_extendedRees_iff_nat`, `Ideal.IsMulFiltration.single`, `Ideal.IsMulFiltration.invParam`, `Ideal.IsMulFiltration.isRegular_invParam`, `Ideal.IsMulFiltration.grade`, `Ideal.IsMulFiltration.instGradedAlgebraGrade`, `Ideal.IsMulFiltration.extendedReesPowAlgEquiv`.
- `Ideal.IsMulFiltration.toAssociatedGraded`, `Ideal.IsMulFiltration.toAssociatedGraded_surjective`, `Ideal.IsMulFiltration.ker_toAssociatedGraded`, `Ideal.IsMulFiltration.quotientInvParamEquivAssociatedGraded`, `Ideal.IsMulFiltration.evalInvParam`, `Ideal.IsMulFiltration.evalParam`, `Ideal.IsMulFiltration.evalInvParam_surjective`, `Ideal.IsMulFiltration.ker_evalInvParam`, `Ideal.IsMulFiltration.quotientInvParamSubEquiv`.
- `Ideal.IsMulFiltration.zoomAut`, `Ideal.IsMulFiltration.zoomAut_one`, `Ideal.IsMulFiltration.zoomAut_mul`, `Ideal.IsMulFiltration.evalInvParam_zoomAut`, `Ideal.IsMulFiltration.gradedZoomAut`, `Ideal.IsMulFiltration.toAssociatedGraded_zoomAut`.
- `Ideal.IsMulFiltration.mapExtendedRees`, `Ideal.IsMulFiltration.mapAssociatedGradedAlgHom`, `Ideal.IsMulFiltration.toAssociatedGraded_mapExtendedRees`, `Ideal.IsMulFiltration.evalInvParam_mapExtendedRees`, `Ideal.IsMulFiltration.mapExtendedRees_zoomAut`, `Ideal.IsMulFiltration.shiftedTwoMulFiltration_ne_pow_and_specialFiber_nontrivial`, `Ideal.IsMulFiltration.shiftedTwoMulFiltration_genericFibers_and_zoom`.

**Literature-linked results**

- *theorem, close match* — Proves multiplicative and containment properties of extended Rees pieces and functoriality of the extended Rees algebra and associated graded projections. (6 declarations; Huneke & Swanson 2006)

**Sources**: [Huneke & Swanson 2006](https://openalex.org/W584788542), *Integral closure of ideals, rings, and modules*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Katz & Verma 1989](https://doi.org/10.1007/bf01180686), *Extended Rees algebras and mixed multiplicities*


### Ideal Reductions, Binomial Hilbert Coefficients, and the L-Construction

`PaperLib.RingTheory.Filtration.HilbertCoeff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Filtration/HilbertCoeff.lean) · 79 public theorems · 14 definitions · 977 lines

This module formalizes Northcott–Rees ideal reductions and reduction numbers on modules, alternating binomial Hilbert polynomial evaluations and Hilbert coefficients of decreasing `I`-filtrations, Puthenpurakal's `L`-construction with its First and Second Fundamental Exact Sequences, and concrete separation witnesses over `ZMod 8`, `ZMod 4`, and `ℤ`.

**Main declarations**

- `Ideal.IsReductionOn`, `Ideal.isReductionOn_self`, `Ideal.IsReductionOn.smul_pow_eq_of_ge`, `Ideal.IsReductionOn.trans`, `Ideal.reductionNumberOn`, `Ideal.reductionNumberOn_eq_zero_of_forall_ne`, `Ideal.IsReductionOn.reductionNumberOn_spec`, `Ideal.IsReductionOn.reductionNumberOn_le_iff`, `Ideal.IsReductionOn.le_reductionNumberOn_iff`, `Ideal.reductionNumberOn_self`: Northcott–Rees ideal reductions on modules, transitivity, persistence, and reduction number threshold characterizations.
- `Ideal.Filtration.hilbertBinomEval`, `Ideal.Filtration.hilbertBinomEval_succ_apply`, `Ideal.Filtration.hilbertBinomEval_succ_sub`, `Ideal.Filtration.eq_of_hilbertBinomEval_eq_of_ge`, `Ideal.Filtration.HasHilbertCoeffs`, `Ideal.Filtration.HasHilbertCoeffs.eq_of_le`, `Ideal.Filtration.hasHilbertCoeffs_zero_of_eventually_eq_bot`, `Ideal.Filtration.hilbertCoeff`, `Ideal.Filtration.HasHilbertCoeffs.hilbertCoeff_eq`: binomial Hilbert polynomials, uniqueness of Hilbert coefficients, and Artinian multiplicity.
- `Ideal.Filtration.LComponent`, `Ideal.Filtration.lProj`, `Ideal.Filtration.gradedToLComponent`, `Ideal.Filtration.exact_gradedToLComponent_lProj`, `Ideal.Filtration.bKernelStepSubmodule`, `Ideal.Filtration.BKernelPiece`, `Ideal.Filtration.bKernelProj`, `Ideal.Filtration.bKernelToQuotient`, `Ideal.Filtration.lSmulMap`, `Ideal.Filtration.lQuotientElemProj`, `Ideal.Filtration.exact_bKernelToQuotient_lSmulMap`, `Ideal.Filtration.exact_lSmulMap_lQuotientElemProj`, `Ideal.Filtration.subsingleton_bKernelPiece_of_colon_le`, `Ideal.Filtration.lSmulMap_injective_of_colon_le`: Puthenpurakal's `L`-construction, First and Second Fundamental Exact Sequences, length identities, and colon vanishing.
- `Ideal.span_four_zmod_eight_ne_bot`, `Ideal.span_two_zmod_eight_ne_top`, `Ideal.span_four_lt_span_two_zmod_eight`, `Ideal.isReductionOn_span_four_span_two_zmod_eight`, `Ideal.reductionNumberOn_span_four_span_two_zmod_eight`, `Ideal.not_isReductionOn_bot_top_int`, `Ideal.Filtration.length_zmod_four`, `Ideal.Filtration.hasHilbertCoeffs_adicFiltration_span_two_zmod_four`, `Ideal.Filtration.hilbertCoeff_adicFiltration_span_two_zmod_four`, `Ideal.Filtration.not_hasHilbertCoeffs_adicFiltration_span_two_zmod_four_zero`, `Ideal.Filtration.not_hasHilbertCoeffs_adicFiltration_bot_int`, `Ideal.Filtration.hilbertCoeff_adicFiltration_bot_int`: separation and fallback witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves Puthenpurakal First and Second Fundamental Exact Sequences relating associated graded pieces, L-module components, and multiplication-by-element kernels. (5 declarations; Puthenpurakal 2006)
- *theorem, exact match* — Proves transitivity and basic order properties of ideal reductions and reduction numbers. (3 declarations; Northcott & Rees 1954)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Huneke & Swanson 2006](https://openalex.org/W584788542), *Integral closure of ideals, rings, and modules*; [Northcott & Rees 1954](https://doi.org/10.1017/s0305004100029194), *Reductions of ideals in local rings*; [Puthenpurakal 2006](https://doi.org/10.1016/j.jpaa.2005.12.004), *Ratliff–Rush filtration, regularity and depth of higher associated graded modules: Part I*


### Hilbert–Samuel Polynomials of Graded Artinian Ideals and Veronese Powers

`PaperLib.RingTheory.Filtration.HilbertSamuel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Filtration/HilbertSamuel.lean) · 27 public theorems · 2 definitions · 1,438 lines

Over any field `k` and variable count `n : ℕ` (including `n = 0`), this module establishes the graded Artinian characterization and module-length–dimension equality on `MvPolynomial (Fin n) k`, Pierre Samuel's Hilbert–Samuel polynomial theorem with strictly positive multiplicity for proper homogeneous Artinian ideals, and the closed-form Hilbert–Samuel polynomial and Hilbert coefficients of the Veronese square `idealOfVars (Fin n) k ^ 2`, together with rational witnesses.

**Main declarations**

- `MvPolynomial.isArtinianRing_quotient_iff_exists_pow_idealOfVars_le`, `MvPolynomial.finiteDimensional_quotient_of_isArtinianRing`, `MvPolynomial.isArtinianRing_quotient_of_finiteDimensional`, `MvPolynomial.isArtinianRing_quotient_iff_finiteDimensional`, `MvPolynomial.quotientPiece_eq_bot_of_pow_idealOfVars_le`, `MvPolynomial.finrank_quotient_eq_sum_quotientPiece`, `MvPolynomial.length_eq_finrank_of_pow_idealOfVars_smul_eq_bot`, `MvPolynomial.length_quotient_eq_finrank`, `MvPolynomial.length_quotient_ne_top`, `MvPolynomial.toNat_length_quotient_eq_finrank`: graded Artinian quotients and length–`finrank` bridges.
- `MvPolynomial.isArtinianRing_quotient_pow`, `MvPolynomial.exists_hasHilbertCoeffs_adicFiltration`, `MvPolynomial.hasHilbertCoeffs_adicFiltration`, `MvPolynomial.hilbertCoeff_zero_adicFiltration_pos`: Samuel's Hilbert–Samuel polynomial theorem and multiplicity positivity `1 ≤ e_0(I)`.
- `MvPolynomial.finrank_quotient_idealOfVars_pow`, `Ideal.Filtration.veroneseHilbertCoeff`, `Ideal.Filtration.choose_two_mul_sub_one_add_eq_hilbertBinomEval`, `Ideal.Filtration.choose_two_mul_sub_one_add_eq_sum`, `MvPolynomial.hasHilbertCoeffs_adicFiltration_idealOfVars_sq`, `MvPolynomial.hilbertCoeff_adicFiltration_idealOfVars_sq`: colengths of powers of `idealOfVars` and Hilbert coefficients of `idealOfVars (Fin n) k ^ 2`.
- `MvPolynomial.nontrivial_quotient_idealOfVars_sq_fin_four_rat`, `MvPolynomial.length_quotient_idealOfVars_sq_fin_four_rat`, `MvPolynomial.hilbertCoeff_idealOfVars_sq_fin_four_rat`, `MvPolynomial.nontrivial_quotient_span_X_zero_fin_two_rat`, `MvPolynomial.not_isArtinianRing_quotient_span_X_zero_fin_two_rat`: rational witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves the Hilbert–Samuel polynomial existence theorem and strict positivity of the leading multiplicity for graded Artinian quotients of polynomial rings. (7 declarations; Samuel 1951)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [Samuel 1951](https://openalex.org/W7001637662), *La notion de multiplicité en algèbre et en géométrie algébrique*


### Integral Closure of Ideals, Power Containment, and Asymptotically Normal Ideals

`PaperLib.RingTheory.Filtration.IntegralClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Filtration/IntegralClosure.lean) · 56 public theorems · 7 definitions · 742 lines

For an ideal `I` of a commutative ring `R`, the integral closure of the Rees algebra `reesAlgebra I` inside `R[X]` cuts out in degree `1` the integral closure `I.integralClosureIdeal` of `I` in `R`. This module establishes the closure-operator laws and nilradical/isomorphism properties of `Ideal.integralClosureIdeal`, bridges the filtered Rees subalgebra `Ideal.reesSubalgebraOver` over `reesAlgebra I` to `TauCeti.coeffSubalgebra` and `Ideal.IsMulFiltration.toFiltration`, proves universal power containment `F n ≤ (I ^ n).integralClosureIdeal` for degreewise finitely generated `I`-stable multiplicative filtrations, and develops normal ideals, asymptotically normal ideals, principal ideals over integrally closed domains, and Veronese permanence for asymptotic integral closure filtrations, together with separation witnesses over `ℤ` and `ZMod 4`.

**Main declarations**

- `Ideal.integralClosureIdeal`, `Ideal.integralClosureOperator`, `Ideal.IsIntegrallyClosedIdeal`, `Ideal.le_integralClosureIdeal`, `Ideal.integralClosureIdeal_mono`, `Ideal.integralClosureIdeal_idem`, `Ideal.integralClosureIdeal_le_iff`, `Ideal.integralClosureIdeal_bot`, `Ideal.integralClosureIdeal_map`, `Ideal.isIntegrallyClosedIdeal_map_iff`: integral closure of ideals via `reesAlgebra I`, closure operator packaging, lattice/nilradical laws, and ring-isomorphism invariance.
- `Ideal.reesSubalgebraOver`, `Ideal.reesSubalgebraOver_restrictScalars`, `Ideal.IsStableMulFiltration.fg_reesSubalgebraOver`, `Ideal.IsStableMulFiltration.reesSubalgebraOver_le_integralClosure`, `Ideal.IsStableMulFiltration.one_le_integralClosureIdeal_of_fg`, `Ideal.IsStableMulFiltration.le_integralClosureIdeal_pow_of_fg`, `Ideal.IsStableMulFiltration.le_integralClosureIdeal_pow`: Rees subalgebra over `reesAlgebra I`, module finiteness from `I`-stability, and universal power containment.
- `Ideal.IsNormalIdeal`, `Ideal.IsAsymptoticallyNormal`, `Ideal.isIntegrallyClosedIdeal_span_singleton`, `Ideal.isNormalIdeal_span_singleton`, `Ideal.IsAsymptoticIntegralClosure`, `Ideal.isAsymptoticIntegralClosure_pow_iff`, `Ideal.IsAsymptoticIntegralClosure.veronese`, `Ideal.IsAsymptoticIntegralClosure.isAsymptoticallyNormal_of_isVeroneseAdic`: normal and asymptotically normal ideals, principal ideals over integrally closed domains, and Veronese asymptotic normality.
- `Ideal.span_two_int_ne_bot`, `Ideal.span_two_int_ne_top`, `Ideal.isIntegrallyClosedIdeal_span_two_int`, `Ideal.isNormalIdeal_span_two_int`, `Ideal.isAsymptoticallyNormal_span_two_int`, `Ideal.isAsymptoticIntegralClosure_pow_span_two_int`, `Ideal.two_mem_integralClosureIdeal_bot_zmod_four`, `Ideal.not_isIntegrallyClosedIdeal_bot_zmod_four`, `Ideal.not_isNormalIdeal_bot_zmod_four`, `Ideal.not_isAsymptoticallyNormal_bot_zmod_four`, `Ideal.not_isAsymptoticIntegralClosure_pow_bot_zmod_four`: positive witnesses over `ℤ` and negative nilpotent witnesses over `ZMod 4`.

**Literature-linked results**

- *theorem, exact match* — Proves idempotence, monotonicity, intersection closure, and power-containment bounds for integral closure of ideals via Rees algebras. (8 declarations; Huneke & Swanson 2006)

**Sources**: [Huneke & Swanson 2006](https://openalex.org/W584788542), *Integral closure of ideals, rings, and modules*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Minimal Reductions, Artinian Flat Base Change, and Uniform Closure Properties

`PaperLib.RingTheory.Filtration.MinimalReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Filtration/MinimalReduction.lean) · 66 public theorems · 6 definitions · 1,346 lines

This module develops minimal Northcott–Rees reductions and the minimal reduction number `Ideal.minReductionNumber`, establishes unconditional existence of minimal reductions inside any reduction over a Noetherian local ring, proves the Artinian local reduction-number formula and flat local base-change monotonicity, proves Valabrega–Valla / regular initial-form invariance of reduction numbers modulo `(x)`, establishes localization commutation of `Ideal.integralClosureIdeal`, and develops `Ring.HasUniformBrianconSkoda` and `Ring.HasUniformLocalEmbeddingDim` together with concrete separation witnesses.

**Main declarations**

- Minimal reductions & existence (`Ideal`): `IsMinimalReduction`, `minReductionNumber`, `reductionNumberOn_ring_eq`, `reductionNumberOn_le_of_le`, `isMinimalReduction_bot_iff`, `isMinimalReduction_top_iff`, `minReductionNumber_bot`, `minReductionNumber_top`, `isReductionOn_map_equiv`, `reductionNumberOn_map_equiv`, `isMinimalReduction_map_equiv`, `minReductionNumber_map_equiv`, `minReductionNumber_le_of_isMinimalReduction`, `exists_isMinimalReduction_reductionNumberOn_eq`, `minReductionNumber_eq_zero_of_forall_not_isMinimalReduction`, `exists_isMinimalReduction_le_of_isReductionOn`, `exists_isMinimalReduction_of_isNoetherianRing`, `exists_isMinimalReduction_reductionNumberOn_eq_of_isNoetherianRing`.
- Artinian local rings & flat local base change (`Ideal`): `isMinimalReduction_maximalIdeal_iff_eq_bot_of_isArtinianRing`, `minReductionNumber_maximalIdeal_eq_sInf_of_isArtinianRing`, `pow_succ_minReductionNumber_maximalIdeal_eq_bot`, `minReductionNumber_maximalIdeal_le_iff_pow_succ_eq_bot`, `pow_minReductionNumber_maximalIdeal_ne_bot`, `map_eq_bot_iff_of_flat_of_isLocalHom`, `minReductionNumber_maximalIdeal_le_of_flat_of_isLocalHom`, `minReductionNumber_maximalIdeal_eq_of_flat_of_map_maximalIdeal_eq`.
- Valabrega–Valla & associated-graded invariance (`Ideal`): `mul_pow_eq_iff_map_quotient_span_singleton`, `isReductionOn_map_quotient_span_singleton_iff`, `reductionNumberOn_map_quotient_span_singleton`, `inf_span_singleton_eq_mul_pow_of_isLeftRegular_associatedGraded`, `reductionNumberOn_map_quotient_of_isLeftRegular_associatedGraded`.
- Localization of ideal integral closure (`Ideal`): `integralClosureIdeal_map_of_isLocalization`.
- Uniform closure properties (`Ring`): `HasUniformBrianconSkoda`, `hasUniformBrianconSkoda_congr`, `HasUniformBrianconSkoda.of_isLocalization`, `HasUniformBrianconSkoda.isReduced`, `hasUniformBrianconSkoda_of_isPrincipalIdealRing`, `hasUniformBrianconSkoda_of_field`, `HasUniformLocalEmbeddingDim`, `hasUniformLocalEmbeddingDim_congr`, `HasUniformLocalEmbeddingDim.of_isLocalization`, `HasUniformLocalEmbeddingDim.of_surjective`, `HasUniformLocalEmbeddingDim.quotient`, `hasUniformLocalEmbeddingDim_of_isArtinianRing`, `hasUniformLocalEmbeddingDim_of_field`, `hasUniformLocalEmbeddingDim_of_isPrincipalIdealRing`.
- Separation & sharpness witnesses: `Ideal.isMinimalReduction_maximalIdeal_zmod_eight_iff`, `Ideal.minReductionNumber_maximalIdeal_zmod_eight`, `Ideal.minReductionNumber_maximalIdeal_zmod_four`, `Ideal.minReductionNumber_maximalIdeal_dualNumber_zmod_four`, `Ideal.minReductionNumber_maximalIdeal_zmod_four_lt_dualNumber`, `Ring.hasUniformBrianconSkoda_rat`, `Ring.hasUniformBrianconSkoda_int`, `Ring.not_hasUniformBrianconSkoda_zmod_four`, `Ring.hasUniformLocalEmbeddingDim_rat`, `Ring.hasUniformLocalEmbeddingDim_int`, `Ring.not_hasUniformLocalEmbeddingDim_pi_trivSqZeroExt`.

**Literature-linked results**

- *theorem, exact match* — Proves unconditional existence of minimal reductions inside any reduction in a Noetherian local ring, Artinian reduction-number formulas, and flat local base-change monotonicity. (6 declarations; Northcott & Rees 1954)
- *theorem, close match* — Proves the Valabrega–Valla intersection identity and reduction-number invariance upon passing modulo an element with regular degree-1 initial form. (2 declarations; Valabrega & Valla 1978)

**Sources**: [Huneke & Swanson 2006](https://openalex.org/W584788542), *Integral closure of ideals, rings, and modules*; [Northcott & Rees 1954](https://doi.org/10.1017/s0305004100029194), *Reductions of ideals in local rings*; [Valabrega & Valla 1978](https://doi.org/10.1017/s0027763000018225), *Form rings and regular sequences*


### One-Dimensional Hilbert–Samuel Multiplicity and Nagata's Rational Extension

`PaperLib.RingTheory.Filtration.Multiplicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Filtration/Multiplicity.lean) · 16 public theorems · 3 definitions · 1,224 lines

This module develops degree-`1` Hilbert–Samuel polynomials and multiplicities, Nagata's faithfully flat rational extension `IsLocalRing.NagataExtension`, unconditional existence and exact additivity of degree-`1` Hilbert–Samuel multiplicities over Noetherian local rings of Krull dimension at most `1`, and the rank-multiplicity formula over one-dimensional local domains.

**Main declarations**

- `Ideal.Filtration.hilbertBinomEval_one`, `Module.length_quotient_smul_of_isSMulRegular`, `Ideal.IsReductionOn.hasHilbertCoeffs_adicFiltration_one`, `Ideal.IsReductionOn.hilbertCoeff_adicFiltration_one_zero`, `Ideal.IsReductionOn.hilbertCoeff_adicFiltration_one_one`, `Ideal.hilbertCoeff_adicFiltration_span_singleton_one_zero`, `Ideal.hilbertCoeff_adicFiltration_one_zero_anti`: degree-`1` binomial Hilbert evaluations, regular principal reduction formulas for `e_0` and `e_1`, and antitonicity in the ideal.
- `IsLocalRing.baseChangeQuotientSMulEquiv`, `IsLocalRing.NagataExtension`, `IsLocalRing.maximalIdeal_nagataExtension`, `IsLocalRing.instIsLocalHomAlgebraMapNagataExtension`, `IsLocalRing.instInfiniteResidueFieldNagataExtension`, `IsLocalRing.length_baseChange_eq_of_map_maximalIdeal_eq`: Nagata's faithfully flat local extension `R(X)` with infinite residue field and unramified flat base-change length invariance.
- `IsLocalRing.exists_hasHilbertCoeffs_adicFiltration_one`, `IsLocalRing.hilbertCoeff_adicFiltration_one_zero_eq_add_of_exact`, `IsLocalRing.hilbertCoeff_adicFiltration_one_zero_eq_zero_of_length_ne_top`, `IsLocalRing.hilbertCoeff_maximalIdeal_le_length_quotient_span_singleton`, `IsLocalRing.hilbertCoeff_adicFiltration_one_zero_eq_finrank_mul`: unconditional degree-`1` Hilbert–Samuel polynomial existence (without infinite-residue-field assumptions), short-exact additivity, torsion/finite-length vanishing, and domain rank-multiplicity formula.
- `IsLocalRing.hilbertCoeff_maximalIdeal_powerSeries_rat`, `IsLocalRing.hilbertCoeff_maximalIdeal_zmod_four`: concrete `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves existence of degree-1 Hilbert–Samuel polynomials, additivity of multiplicity along short exact sequences, vanishing on finite-length modules, and the rank-multiplicity formula. (7 declarations; Bruns & Herzog 1998)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Samuel 1951](https://openalex.org/W7001637662), *La notion de multiplicité en algèbre et en géométrie algébrique*


### Normal-Cone Graded Pieces, Graded Regularity, and Hironaka Normal Flatness

`PaperLib.RingTheory.Filtration.NormalFlatness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Filtration/NormalFlatness.lean) · 49 public theorems · 13 definitions · 964 lines

For an ideal $I \trianglelefteq R$ of a commutative ring $R$, this module develops Hironaka normal flatness along $I$, its canonical linear equivalences with the associated graded pieces `Ideal.GradedPiece I n`, its characterization via graded-piece regularity (`IsSMulRegular`) and vertical torsion submodules, and Hironaka's plane-cusp deformation counterexample both globally over $\mathbb{Q}[\tau, x, y]$ and after localization at the origin maximal ideal:

1. **Normal-cone graded pieces**: `Ideal.normalConeGradedPiece`, `Ideal.smul_top_ideal_pow`, and the $R$-linear equivalences `Ideal.quotientTensorPowEquivGradedPiece`, `Ideal.gradedPieceEquivNormalConeGradedPiece`, and `Ideal.quotientTensorPowEquivNormalConeGradedPiece`.
2. **Hironaka normal flatness**: `Ideal.IsNormallyFlat`, instances on $\top$ and $\bot$, maximal and principal regular constructors, and invariance across ring equivalences.
3. **Graded regularity and vertical torsion excess**: `IsSMulRegular` criteria on `Ideal.GradedPiece`, `Ideal.normalConeVerticalTorsion`, Hironaka's graded-regularity theorems, and the Colley–Kennedy weighted vertical torsion excess `Ideal.normalConeVerticalExcess`.
4. **Plane-cusp deformation counterexample**: `Ideal.cuspDeformationIdeal` in $\mathbb{Q}[\tau, x, y]$ and its localization at `Ideal.cuspOriginIdeal`.

**Main declarations**

- `Ideal.normalConeGradedPiece`, `Ideal.smul_top_ideal_pow`, `Ideal.quotientTensorPowEquivGradedPiece`, `Ideal.gradedPieceEquivNormalConeGradedPiece`, `Ideal.quotientTensorPowEquivNormalConeGradedPiece`
- `Ideal.IsNormallyFlat`, `Ideal.instIsNormallyFlatTop`, `Ideal.instIsNormallyFlatBot`, `Ideal.IsNormallyFlat.of_isMaximal`, `Ideal.spanSingletonPowLinearEquiv`, `Ideal.IsNormallyFlat.of_span_singleton_nonZeroDivisor`, `Ideal.IsNormallyFlat.map_ringEquiv`, `Ideal.isNormallyFlat_map_ringEquiv_iff`
- `Ideal.isSMulRegular_gradedPiece_iff`, `Ideal.normalConeVerticalTorsion`, `Ideal.normalConeVerticalTorsion_eq_bot_iff`, `Ideal.isSMulRegular_gradedPiece_of_quotient_pow`, `Ideal.isSMulRegular_quotient_pow_of_gradedPieces`, `Ideal.forall_isSMulRegular_quotient_pow_le_iff`, `Ideal.forall_isSMulRegular_quotient_pow_iff`, `Ideal.IsNormallyFlat.isSMulRegular_gradedPiece`, `Ideal.IsNormallyFlat.isSMulRegular_quotient_pow`, `Ideal.finrank_normalConeVerticalTorsion_eq_zero_iff`, `Ideal.normalConeVerticalExcess`, `Ideal.normalConeVerticalExcess_eq_zero_iff`
- `Ideal.isNormallyFlat_span_X_one_rat`, `Ideal.tau_mul_cube_mem_sq`, `Ideal.cuspDeformationIdeal`, `Ideal.cuspOriginIdeal`, `Ideal.instIsPrimeCuspOriginIdeal`, `Ideal.isSMulRegular_quotient_cusp`, `Ideal.not_isSMulRegular_gradedPiece_cusp`, `Ideal.not_isNormallyFlat_cusp`, `Ideal.exists_proper_isNormallyFlat_and_not_isNormallyFlat`, `Ideal.isSMulRegular_quotient_cusp_localization`, `Ideal.not_isSMulRegular_gradedPiece_cusp_localization`, `Ideal.not_isNormallyFlat_cusp_localization`

**Literature-linked results**

- *theorem, exact match* — Proves normal flatness along maximal ideals and regular principal ideals, regularity equivalence with quotient-power regularity, and failure of normal flatness along the plane-cusp locus. (7 declarations; Hironaka 1964)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Hironaka 1964](https://doi.org/10.2307/1970486), *Resolution of Singularities of an Algebraic Variety Over a Field of Characteristic Zero: I*; [Robbiano & Valla 1976](https://doi.org/10.1016/0021-8693(76)90126-5), *On normal flatness and normal torsion-freeness*


### Associated Graded Rings of Multiplicative Filtrations, Normal Tangent Cones, and Good Ideals

`PaperLib.RingTheory.Filtration.NormalTangentCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Filtration/NormalTangentCone.lean) · 125 public theorems · 33 definitions · 1,486 lines

This module constructs the associated graded ring `Ideal.IsMulFiltration.AssociatedGraded F` of an arbitrary multiplicative ideal filtration `F : ℕ → Ideal R`, establishes the Valabrega–Valla regularity criterion for degree-`1` initial forms, develops the normal filtration `Ideal.normalFiltration I` and normal tangent cone `Ideal.NormalTangentCone I`, introduces positive-threshold reduction numbers and normal reduction numbers (`r_Q(I)`, `r(I)`, `nr_Q(I)`, `\bar{r}_Q(I) ≥ 1`) with Valabrega–Valla collapse, characterizes Goto–Iai–Watanabe good ideals via Artinian Gorenstein linkage colengths, and provides `[Nontrivial]` witnesses over `ZMod 4`, `ZMod 8`, and `ℤ`.

**Main declarations**

- `Ideal.IsMulFiltration.GradedPiece`, `Ideal.IsMulFiltration.gradedMk`, `Ideal.IsMulFiltration.gradedPieceEquivMapMk`, `Ideal.IsMulFiltration.length_gradedPiece_add_length_quotient`, `Ideal.IsMulFiltration.AssociatedGraded`, `Ideal.IsMulFiltration.AssociatedGraded.mk`, `Ideal.IsMulFiltration.gradedPieceZeroRingEquiv`, `Ideal.IsMulFiltration.instIsLocalRingGradeZero`, `Ideal.IsMulFiltration.associatedGradedAlgEquivOfEq`, `Ideal.IsMulFiltration.associatedGradedPowAlgEquiv`.
- `Ideal.IsMulFiltration.isLeftRegular_mk_one_iff`, `Ideal.IsMulFiltration.inf_span_singleton_eq_mul_of_isLeftRegular_mk_one`, `Ideal.IsMulFiltration.isLeftRegular_mk_one_of_isSMulRegular`, `Ideal.IsMulFiltration.isLeftRegular_mk_one_iff_inf_span_singleton_eq`.
- `Ideal.normalFiltration`, `Ideal.instIsMulFiltrationNormalFiltration`, `Ideal.NormalTangentCone`, `Ideal.normalTangentConeAlgEquivAssociatedGraded`.
- `Ideal.HasPosReduction`, `Ideal.posReductionNumber`, `Ideal.minPosReductionNumber`, `Ideal.HasRelNormalReduction`, `Ideal.relNormalReductionNumber`, `Ideal.HasNormalReduction`, `Ideal.normalReductionNumber`, `Ideal.hasNormalReduction_of_valabregaValla`, `Ideal.normalReductionNumber_eq_relNormalReductionNumber_of_valabregaValla`.
- `Ideal.IsGoodIdealWith`, `Ideal.IsGoodIdeal`, `Ideal.length_quotient_colon_add_length_quotient_of_isGorensteinArtin`, `Ideal.length_map_mk_colon_eq_length_quotient_of_isGorensteinArtin`, `Ideal.colon_eq_self_iff_two_mul_length_quotient_eq`, `Ideal.isGoodIdealWith_iff_sq_eq_mul_and_two_mul_length_quotient_eq`.
- Witnesses over `ZMod 4`, `ZMod 8`, and `ℤ`: `Ideal.isGoodIdeal_span_two_zmod_four`, `Ideal.not_isLeftRegular_mk_one_zmod_four_witness`, `Ideal.not_isGoodIdeal_span_two_zmod_eight`, `Ideal.not_isNormalIdeal_span_two_zmod_eight`, `Ideal.isLeftRegular_mk_one_normalFiltration_span_two_int`, `Ideal.normalReductionNumber_span_two_int`, `Ideal.not_isGoodIdeal_span_two_int`.

**Literature-linked results**

- *theorem, exact match* — Proves the Valabrega–Valla criterion characterizing regularity of a degree-1 initial form in the associated graded ring via ideal intersections, and applies it to normal reduction numbers. (5 declarations; Valabrega & Valla 1978)

**Sources**: [Huneke & Swanson 2006](https://openalex.org/W584788542), *Integral closure of ideals, rings, and modules*; [Valabrega & Valla 1978](https://doi.org/10.1017/s0027763000018225), *Form rings and regular sequences*; [Huckaba & Marley 1997](https://doi.org/10.1112/s0024610797005206), *Hilbert Coefficients and the Depths of Associated Graded Rings*


### Sublevel Valuation Filtrations, Quasi-Monomial Rays, and Order Valuations

`PaperLib.RingTheory.Filtration.OrderValuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Filtration/OrderValuation.lean) · 78 public theorems · 17 definitions · 767 lines

This module develops set-theoretic sublevel filtrations, exact valuation strata, and Boucksom-Hisamoto-Jonsson quasi-monomial ray filtrations, together with `ℕ∞`-valued order valuations on commutative semirings, their induced multiplicative and associated-graded-integral valuation ideal filtrations (`Ideal.IsMulFiltration`, `Ideal.IsIntegralAssociatedGraded`), their canonical equivalence with `AddValuation R ℕ∞` over commutative rings, polynomial trailing-degree pullbacks, and univariate and bivariate separation witnesses for finite Rees algebra generation (`Ideal.IsFinitelyGeneratedRees` via `TauCeti.coeffSubalgebra`).

**Main declarations**

- `OrderValuation.valuationFiltrationSet`, `OrderValuation.valuationExactStratum`, `OrderValuation.quasiMonomialRayValuation`, `OrderValuation.bhjDegreeFiltration`, `OrderValuation.rayDegreeFiltration`, `OrderValuation.bhjDegreeFiltration_eq_rayDegreeFiltration`, `OrderValuation.bhjDegreeFiltration_diff_succ_eq_rayDegreeFiltration_diff_succ`: sublevel sets, exact strata, slope-`k` quasi-monomial ray weights, and bidegree filtration comparisons.
- `OrderValuation.IsOrderValuation`, `OrderValuation.IsDomainOrderValuation`, `OrderValuation.valuationIdeal`, `OrderValuation.mem_valuationIdeal_iff`, `OrderValuation.instIsMulFiltrationValuationIdeal`, `OrderValuation.instIsIntegralAssociatedGradedValuationIdeal`: superadditive and additive order valuations on commutative semirings and their valuation ideal filtrations.
- `OrderValuation.instIsDomainOrderValuationAddValuation`, `OrderValuation.IsDomainOrderValuation.toAddValuation`, `OrderValuation.domainOrderValuationEquivAddValuation`, `OrderValuation.trailingDegreeAddValuation`: canonical bridge between domain order valuations and `AddValuation R ℕ∞` on commutative rings and trailing-degree pullbacks into `S[X]`.
- `OrderValuation.radicalOrderX`, `OrderValuation.not_isOrderValuation_radicalOrderX`, `OrderValuation.prodZeroIndicator`, `OrderValuation.exists_isOrderValuation_not_domain`, `OrderValuation.not_isIntegralAssociatedGraded_crossIdeal`, `OrderValuation.ordX0Valuation`, `OrderValuation.isFinitelyGeneratedRees_ordX0Valuation`, `OrderValuation.shiftX0AlgEquiv`, `OrderValuation.ordShiftedX0Valuation`, `OrderValuation.isFinitelyGeneratedRees_ordShiftedX0Valuation`, `OrderValuation.centerX0Valuation`, `OrderValuation.not_isFinitelyGeneratedRees_centerX0Valuation`: polynomial, product-ring, and bivariate divisorial vs. composite center valuation witnesses.

**Literature-linked results**

- *theorem, close match* — Proves coincidence of the BHJ degree filtration and the quasi-monomial ray degree filtration, along with multiplicative and finite-generation properties of order valuation filtrations. (4 declarations; Boucksom, Hisamoto & Jonsson 2017)

**Sources**: [Huneke & Swanson 2006](https://openalex.org/W584788542), *Integral closure of ideals, rings, and modules*; [Boucksom, Hisamoto & Jonsson 2017](https://doi.org/10.5802/aif.3096), *Uniform K-stability, Duistermaat–Heckman measures and singularities of pairs*


### Basic Ideals, Principal Reductions, and Superficial Elements

`PaperLib.RingTheory.Filtration.PrincipalReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Filtration/PrincipalReduction.lean) · 13 public theorems · 2 definitions · 702 lines

This module develops basic ideals, reduction-number independence for principal reductions generated by nonzerodivisor-containing ideals, superficial elements of the maximal ideal of a local ring, equivalence between superficiality, principal reductions of powers of the maximal ideal, and nilpotency of the irrelevant ideal modulo the initial form in the associated graded ring, and minimal reduction numbers in one-dimensional Noetherian local rings with infinite residue field.

**Main declarations**

- `Ideal.IsBasicIdeal`, `Ideal.isBasicIdeal_def`, `Ideal.isBasicIdeal_iff`: basic ideals admitting no proper reduction in `R`.
- `Ideal.IsReductionOn.mem_nonZeroDivisors_of_span_singleton`: a principal reduction of an ideal containing a nonzerodivisor is generated by a nonzerodivisor.
- `Ideal.reductionNumberOn_span_singleton_eq`: all principal reductions of an ideal containing a nonzerodivisor over a Noetherian commutative ring share the same reduction number.
- `IsLocalRing.IsSuperficial`, `IsLocalRing.isSuperficial_def`, `IsLocalRing.isSuperficial_iff`, `IsLocalRing.IsSuperficial.one_le`, `IsLocalRing.IsSuperficial.mem_maximalIdeal_pow`, `IsLocalRing.IsSuperficial.notMem_maximalIdeal_pow_succ`: superficial elements of order `d` with respect to the maximal ideal `𝔪`.
- `IsLocalRing.isSuperficial_iff_isReductionOn_maximalIdeal_pow`: over a one-dimensional Noetherian local ring, a nonzerodivisor `z ∈ 𝔪 ^ d \ 𝔪 ^ (d + 1)` (`1 ≤ d`) is superficial of order `d` if and only if `(z)` is a reduction of `𝔪 ^ d`.
- `IsLocalRing.isReductionOn_maximalIdeal_pow_iff_pow_le_span_associatedGraded`: `(z)` is a reduction of `𝔪 ^ d` (`1 ≤ d`, `z ∈ 𝔪 ^ d`) if and only if some power of the irrelevant ideal of `gr_𝔪(R)` lies in the ideal generated by the initial form `z^*` in degree `d`.
- `IsLocalRing.isPrincipal_of_isMinimalReduction_of_dim_one` and `IsLocalRing.minReductionNumber_eq_reductionNumberOn_of_dim_one`: over a one-dimensional Noetherian local ring with infinite residue field, every minimal reduction of an `𝔪`-primary ideal is principal, and when `I` contains a nonzerodivisor its minimal reduction number equals the reduction number of any principal reduction.

**Literature-linked results**

- *theorem, exact match* — Proves reduction-number independence for regular principal reductions, equivalence of superficiality with principal reductions of maximal-ideal powers, and principality of minimal reductions in dimension one. (6 declarations; Huneke & Swanson 2006)

**Sources**: [Huneke & Swanson 2006](https://openalex.org/W584788542), *Integral closure of ideals, rings, and modules*; [Northcott & Rees 1954](https://doi.org/10.1017/s0305004100029194), *Reductions of ideals in local rings*


### Ulrich Modules, `I`-Ulrich Modules, Normalization Colength, and One-Dimensional Rees Multiplicity

`PaperLib.RingTheory.Filtration.Ulrich` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Filtration/Ulrich.lean) · 30 public theorems · 2 definitions · 1,189 lines

This module develops one-dimensional minimal reductions, regular parameter elements, Brennan–Herzog– Ulrich modules (`Module.IsUlrich`), Dao–Maitra–Sridhar `I`-Ulrich modules (`Module.IsIdealUlrich`), birational colength invariance, integral-closure contraction for analytically reduced local domains, the one-dimensional Rees multiplicity theorem, and `I`-Ulrichness of both the normalization `Rbar` and its conductor `𝔠 = TauCeti.Algebra.conductor R Rbar`.

**Main declarations**

- `IsLocalRing.exists_span_singleton_isMinimalReduction`, `IsLocalRing.isSMulRegular_of_isMaximalPrimary_span_singleton`, `IsLocalRing.isMaximalPrimary_of_ne_bot_of_ne_top`.
- `Module.IsUlrich`, `Module.isUlrich_def`, `Module.isUlrich_iff`, `Module.isUlrich_iff_of_ringKrullDim_eq_one`, `Module.spanFinrank_le_hilbertCoeff_maximalIdeal`, `Module.isUlrich_iff_smul_maximalIdeal_eq_span_singleton`.
- `Module.IsIdealUlrich`, `Module.isIdealUlrich_def`, `Module.isIdealUlrich_iff`, `Module.isIdealUlrich_iff_smul_eq_span_singleton`, `Module.IsIdealUlrich.nonempty_linearEquiv_smul_top`, `Module.IsIdealUlrich.nonempty_linearEquiv_pow_smul_top`, `Ideal.IsReductionOn.isIdealUlrich_pow_of_ge`, `Ideal.exists_isIdealUlrich_pow`.
- `Ideal.comap_map_le_integralClosureIdeal_of_isIntegral`, `Ideal.integralClosureIdeal_eq_comap_map_of_isPrincipalIdealRing`, `IsLocalRing.IsAnalyticallyReduced.integralClosureIdeal_eq_comap_map`, `Algebra.length_quotient_span_singleton_eq_of_length_quotient_ne_top`, `IsLocalRing.IsAnalyticallyReduced.length_quotient_span_singleton_eq_integralClosure`, `IsLocalRing.IsAnalyticallyReduced.map_eq_map_span_singleton_of_isReductionOn`, `IsLocalRing.IsAnalyticallyReduced` multiplicity (`hilbertCoeff_adicFiltration_one_zero_eq_*`), `IsLocalRing.IsAnalyticallyReduced.rees_multiplicity_iff`, `IsLocalRing.IsAnalyticallyReduced.nonempty_linearEquiv_mul_integralClosure`, `IsLocalRing.IsAnalyticallyReduced.nonempty_linearEquiv_mul_conductor`, `IsLocalRing.IsAnalyticallyReduced.isIdealUlrich_integralClosure`, `IsLocalRing.IsAnalyticallyReduced.isIdealUlrich_conductor`.
- `Module.isUlrich_powerSeries_rat`, `Module.isUlrich_zmod_four_quotient_span_two`, `Module.not_isUlrich_zmod_four`.

**Literature-linked results**

- *theorem, exact match* — Proves the minimal-generator multiplicity upper bound and characterizes Ulrich modules in dimension one via minimal reductions. (3 declarations; Brennan, Herzog & Ulrich 1987)
- *theorem, close match* — Proves existence of high powers that are I-Ulrich, integral-closure and conductor I-Ulrichness, and the one-dimensional Rees multiplicity theorem for analytically reduced local domains. (6 declarations; Dao, Maitra & Sridhar 2023)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Huneke & Swanson 2006](https://openalex.org/W584788542), *Integral closure of ideals, rings, and modules*; [Brennan, Herzog & Ulrich 1987](https://doi.org/10.7146/math.scand.a-12198), *Maximally generated Cohen-Macaulay modules*; [Dao, Maitra & Sridhar 2023](https://doi.org/10.1090/btran/96), *On reflexive and I-Ulrich modules over curve singularities*


