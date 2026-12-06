# Koszul Tate Resolutions

Area `PaperLib.Algebra.KoszulTateResolutions` of DeepMind's PaperLib: 7 modules, 343 public theorems, 119 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CycleKilling` | 55 | Cycle Killing, High-Degree Stability, and Tate's Divided-Power Shift Sequence |
| `DividedPowerDerivation` | 42 | Divided-Power Derivations and Homogeneous Piece Equivalences |
| `DividedPowerShift` | 23 | Divided-Power Bases, Free Homogeneous Pieces, and Rank-One Shift Operators |
| `KoszulAlgebra` | 58 | The Koszul Differential Graded Algebra and Regular Sequences |
| `KoszulFactorization` | 62 | Koszul Factorization, Order Obstructions, Cotangent Completion, and Primitive Extraction |
| `StrictCommutativity` | 66 | Strict Graded-Commutativity and Scaled Degree Gradings |
| `TateExtension` | 37 | Odd-Degree Exterior and Even-Degree Divided-Power Tate Extensions |

### Cycle Killing, High-Degree Stability, and Tate's Divided-Power Shift Sequence

`PaperLib.Algebra.KoszulTateResolutions.CycleKilling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/KoszulTateResolutions/CycleKilling.lean) · 55 public theorems · 26 definitions · 1,059 lines

For a differential graded `R`-algebra `(A, dA)` over a commutative ring `R`, this module proves the homological properties of odd-degree exterior and even-degree divided-power Tate adjunctions:

- **Retractions and augmentations**: `TauCeti.exteriorTateRetraction` and `TauCeti.dpTateRetraction` retract Tate extensions onto `A`, and for `q ≤ -2` extend augmentations into `trivialGrading` to `TauCeti.exteriorTateAugmentation` and `TauCeti.dpTateAugmentation`.
- **Stability (`p ≥ q + 1`) and cycle killing (`q + 1`)**: left inclusion gives piece equivalences `TauCeti.exteriorTatePieceEquiv`, `TauCeti.dpTatePieceEquiv`, cohomology equivalences `TauCeti.exteriorTateCohomologyEquiv`, `TauCeti.dpTateCohomologyEquiv`, and `H^{q+1}` killing.
- **Rank-one exactness (`p = q`)**: `TauCeti.exteriorTateRankOneEquiv` (`M = R`) and Tate's shift exact sequence (`TauCeti.dpTateShift`, `TauCeti.dpTateSection`, `TauCeti.dpTateAugProj`, `V = R`) yield degree-`q` exactness (`TauCeti.exactAt_exteriorTate_self`, `TauCeti.exactAt_dpTate_self`).

**Main declarations**

- `TauCeti.exteriorTateRetraction`, `TauCeti.dpTateRetraction`, `TauCeti.exteriorTateAugmentation`, `TauCeti.dpTateAugmentation`, `TauCeti.exteriorTatePieceEquiv`, `TauCeti.dpTatePieceEquiv`, `TauCeti.exteriorTateCohomologyEquiv`, `TauCeti.dpTateCohomologyEquiv`.
- `TauCeti.exteriorTateRankOneEquiv`, `TauCeti.exteriorTateRankOnePieceEquiv`, `TauCeti.exactAt_exteriorTate_self`, `TauCeti.dpTateShift`, `TauCeti.dpTateSection`, `TauCeti.dpTateAugProj`, `TauCeti.ker_dpTateShift`, `TauCeti.dpTateShift_comm_differential`, `TauCeti.dpTateDifferential_dpTateSection_of_mem`, `TauCeti.exactAt_dpTate_self`.

**Literature-linked results**

- *theorem, exact match* — Exactness of Tate's divided-power shift sequence and cycle killing in exterior and divided-power Tate extensions. (5 declarations; Tate 1957; Avramov 1998)

**Sources**: [Tate 1957](https://doi.org/10.1215/ijm/1255378502), *Homology of Noetherian rings and local rings*; [Avramov 1998](https://doi.org/10.1007/978-3-0346-0329-4_1), *Infinite Free Resolutions*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*


### Divided-Power Derivations and Homogeneous Piece Equivalences

`PaperLib.Algebra.KoszulTateResolutions.DividedPowerDerivation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/KoszulTateResolutions/DividedPowerDerivation.lean) · 42 public theorems · 19 definitions · 906 lines

For a module `V` over a commutative semiring `R`, an `R`-derivation `D` from the universal divided power algebra `DividedPowerAlgebra R V` to a `DividedPowerAlgebra R V`-module `N` is a *divided-power derivation* (`DividedPowerAlgebra.IsDPDerivation`) if it satisfies the divided-power chain rule `D (dp R (k + 1) v) = dp R k v • D (dp R 1 v)` for all `k : ℕ` and `v : V`.

**Main declarations**

- `DividedPowerAlgebra.IsDPDerivation`: predicate asserting the divided-power chain rule `D (dp R (k + 1) v) = dp R k v • D (dp R 1 v)`.
- `DividedPowerAlgebra.dpDerivation`: universal divided-power derivation extending `f : V →ₗ[R] N`.
- `DividedPowerAlgebra.dpDerivationSubmodule`, `DividedPowerAlgebra.dpDerivationEquiv`: the `R`-submodule of divided-power derivations and its `R`-linear equivalence with `V →ₗ[R] N`.
- `DividedPowerAlgebra.kaehlerDP`, `DividedPowerAlgebra.kaehlerDP_lift_eq_dpDerivation`, `DividedPowerAlgebra.kaehlerDP_lift_apply`: the universal divided-power Kähler derivation into `DividedPowerAlgebra R V ⊗[R] V` and its universal factorization property.
- `DividedPowerAlgebra.charTwoNonDPDerivation`, `DividedPowerAlgebra.exists_derivation_char_two_not_isDPDerivation`: characteristic-two witness of an ordinary derivation that vanishes in degree `1`, is nonzero on `dp 2 1`, and is not a divided-power derivation.
- `DividedPowerAlgebra.homogeneousZeroEquiv`, `DividedPowerAlgebra.homogeneousOneEquiv`: canonical `R`-linear equivalences `R ≃ₗ[R] Γ⁰_R(V)` and `V ≃ₗ[R] Γ¹_R(V)`.

**Literature-linked results**

- *theorem, exact match* — Universal property of divided-power derivations and existence in characteristic 2 of an ordinary derivation failing the divided-power rule. (4 declarations; Roby 1963; Berthelot & Ogus 2015)

**Sources**: [Roby 1963](https://doi.org/10.24033/asens.1124), *Lois polynomes et lois formelles en théorie des modules*; [Berthelot & Ogus 2015](https://openalex.org/W1590167121), *Notes on Crystalline Cohomology*; [Tate 1957](https://doi.org/10.1215/ijm/1255378502), *Homology of Noetherian rings and local rings*


### Divided-Power Bases, Free Homogeneous Pieces, and Rank-One Shift Operators

`PaperLib.Algebra.KoszulTateResolutions.DividedPowerShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/KoszulTateResolutions/DividedPowerShift.lean) · 23 public theorems · 5 definitions · 399 lines

For any commutative semiring `R`, this module establishes:

- The canonical `R`-linear equivalence `DividedPowerAlgebra.homogeneousRingEquiv` (`R ≃ₗ[R] Γᵈ_R(R)`) and the `R`-basis `DividedPowerAlgebra.rankOneBasis` (`d ↦ dp R d 1`) of `DividedPowerAlgebra R R`.
- Freeness of every homogeneous piece `Γᵈ_R(V)` (`DividedPowerAlgebra.instFreeHomogeneousSubmodule`) whenever `V` is a free `R`-module, constructed integrally via symmetric tensors.
- The rank-one divided-power shift derivation `DividedPowerAlgebra.dpShift` and its graded `R`-linear section `DividedPowerAlgebra.dpUnshift`, with homotopy and kernel characterizations.

**Main declarations**

- `DividedPowerAlgebra.homogeneousRingEquiv`, `DividedPowerAlgebra.rankOneBasis`: canonical rank-one homogeneous piece equivalence `R ≃ₗ[R] Γᵈ_R(R)` and `R`-basis `(dp R d 1)_{d : ℕ}` of `DividedPowerAlgebra R R`.
- `DividedPowerAlgebra.instFreeHomogeneousSubmodule`: freeness of `Γᵈ_R(V)` for any free `R`-module `V` over any commutative semiring `R`.
- `DividedPowerAlgebra.dpShift`, `DividedPowerAlgebra.dpUnshift`: the rank-one divided-power shift derivation on `DividedPowerAlgebra R R` and its homogeneous `R`-linear right inverse.
- `DividedPowerAlgebra.dpShift_dpUnshift`, `DividedPowerAlgebra.dpUnshift_dpShift_add_augmentation`, `DividedPowerAlgebra.ker_dpShift`, `DividedPowerAlgebra.ker_dpShift_eq_homogeneousSubmodule_zero`: section, homotopy decomposition, and kernel of `dpShift`.
- `DividedPowerAlgebra.exists_nontrivial_dpShift_int`: proved under standard Lean axioms, nontrivial positive and negative kernel witness for `dpShift ℤ` and `dpUnshift ℤ` on `DividedPowerAlgebra ℤ ℤ`.

**Literature-linked results**

- *theorem, exact match* — Shift action gamma_{n+1} |-> gamma_n, divided-power derivation property, section identity, and kernel characterization ker(dpShift) = R. (5 declarations; Roby 1963; Tate 1957)

**Sources**: [Roby 1963](https://doi.org/10.24033/asens.1124), *Lois polynomes et lois formelles en théorie des modules*; [Berthelot & Ogus 2015](https://openalex.org/W1590167121), *Notes on Crystalline Cohomology*; [Tate 1957](https://doi.org/10.1215/ijm/1255378502), *Homology of Noetherian rings and local rings*


### The Koszul Differential Graded Algebra and Regular Sequences

`PaperLib.Algebra.KoszulTateResolutions.KoszulAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/KoszulTateResolutions/KoszulAlgebra.lean) · 58 public theorems · 30 definitions · 1,146 lines

This module constructs the cohomologically graded Koszul differential graded `R`-algebra attached to an `R`-linear functional `φ : M →ₗ[R] R` on `ExteriorAlgebra R M` (placing `⋀[R]^n M` in nonpositive degree `-n` with interior contraction `CliffordAlgebra.contractLeft` as degree-`+1` differential), proves its chain-level and cohomological comparison with the homological Koszul complex `TauCeti.koszulComplex φ`, establishes that the canonical augmentation to `R ⧸ Ideal.span (Set.range x)` is a quasi-isomorphism and degreewise negative-degree acyclic for every weakly regular sequence, and characterizes the single-scalar case together with the explicit zero-divisor obstruction on `ZMod 4` at `f = 2`.

**Main definitions**

- `PaperLib.KoszulTate.koszulGrading`, `PaperLib.KoszulTate.instGradedAlgebraKoszulGrading`, `PaperLib.KoszulTate.koszulDGDifferential`, `PaperLib.KoszulTate.koszulDGAugmentation`: the Koszul `ℤ`-grading, contraction differential, and canonical augmentation to `R ⧸ LinearMap.range φ`.
- `PaperLib.KoszulTate.koszulSeqDifferential`, `PaperLib.KoszulTate.koszulSeqAugmentation`, `PaperLib.KoszulTate.koszulScalarDifferential`, `PaperLib.KoszulTate.koszulScalarGen`, `PaperLib.KoszulTate.koszulScalarAugmentation`: specializations to a finite sequence `x : Fin r → R` and a single scalar `f : R`.
- `PaperLib.KoszulTate.koszulGradingRingZeroEquiv`, `PaperLib.KoszulTate.koszulGradingRingNegOneEquiv`, `PaperLib.KoszulTate.koszulGradingNegNatEquiv`, `PaperLib.KoszulTate.koszulCohomologyZeroEquiv`, `PaperLib.KoszulTate.koszulCohomologyNegNatEquiv`, `PaperLib.KoszulTate.koszulScalarCohomologyZeroEquiv`, `PaperLib.KoszulTate.koszulScalarCohomologyNegOneEquiv`, `PaperLib.KoszulTate.zmodFourTwoCohomologyNegOneEquiv`: homogeneous piece and cohomology identifications with the homological Koszul complex and single-scalar annihilators.

**Main results**

- `PaperLib.KoszulTate.isStrictlyGradedCommutative_koszulGrading`, `PaperLib.KoszulTate.isNonpositivelyGraded_koszulGrading`, `PaperLib.KoszulTate.isDGAlgebra_koszul`, `PaperLib.KoszulTate.isDGAlgebra_koszulSeq`, `PaperLib.KoszulTate.isDGAlgebra_koszulScalar`: DG algebra and strict graded-commutativity structures.
- `PaperLib.KoszulTate.exactAt_koszul_neg_succ_iff`, `PaperLib.KoszulTate.koszulSeqAugmentation_map_d`, `PaperLib.KoszulTate.exists_koszulSeqDifferential_eq_of_isWeaklyRegular`, `PaperLib.KoszulTate.isQuasiIso_koszulSeqAugmentation_of_isWeaklyRegular`: exactness comparison, negative-degree acyclicity, and quasi-isomorphism theorem for weakly regular sequences.
- `PaperLib.KoszulTate.isQuasiIso_koszulScalarAugmentation_iff`, `PaperLib.KoszulTate.isQuasiIso_koszulScalarAugmentation_iff_isSMulRegular`, `PaperLib.KoszulTate.zmodFour_two_koszul_obstruction`, `PaperLib.KoszulTate.isQuasiIso_koszulScalarAugmentation_int_two`: single-scalar nonzerodivisor criterion, `ZMod 4` zero-divisor obstruction, and nontrivial positive witness over `ℤ`.

**Literature-linked results**

- *theorem, exact match* — Acyclicity of the Koszul complex for weakly regular sequences, exact non-zerodivisor criterion in length 1, and Z/4Z zero-divisor obstruction witness. (6 declarations; Eisenbud 1995; Bruns & Herzog 1998; Weibel 1994)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Tate 1957](https://doi.org/10.1215/ijm/1255378502), *Homology of Noetherian rings and local rings*


### Koszul Factorization, Order Obstructions, Cotangent Completion, and Primitive Extraction

`PaperLib.Algebra.KoszulTateResolutions.KoszulFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/KoszulTateResolutions/KoszulFactorization.lean) · 62 public theorems · 18 definitions · 1,466 lines

This module develops four reusable algebraic tools around Koszul differential graded algebras:

1. **Strict and homotopy Koszul factorization**: strict factorization `τ a = f * b a` via the residue obstruction `τ mod (f)` in `Fin r → (R ⧸ Ideal.span {f})`, `GL (Fin r) R` invariance, uniqueness and closedness for nonzerodivisors `f`, and exactness of `0 → A →[f] A → (R ⧸ Ideal.span {f}) ⊗[R] A → 0` characterizing homotopy factorization `ν = f • g + d h` (`d g = 0`) by vanishing of `[1 ⊗ₜ ν]` in `H^p(A / f A)`.
2. **Euler's identity, order obstructions, nodal non-criticality, and `3 × 3` determinantal symbolic squares**: Euler's identity for homogeneous `MvPolynomial` and `MvPowerSeries`, order drop of partial derivatives in characteristic zero, gradient and fiber-product obstructions, nodal non-criticality for `I = Ideal.span {X 0 * X 1}`, and `M i j * M.det ∈ (I_2(M))^2` with `det X ∉ (I_2(X))^2`.
3. **Shifted cotangent completion**: iterated Tate extension `𝒜_f` of `𝒦_R(f_x)` with `δ θ_i = 0`, `δ η_i = f_i`, `δ p_α = -∑ i, H α i • θ_i`, DG inclusion/retraction `𝒦_R(f_x) ↔ 𝒜_f`, and `H^0(𝒜_f) ≃ₐ[R] R ⧸ Ideal.span (Set.range f_x)`.
4. **Primitive odd extraction and variation**: `κ(w) = ∑ a, c a * w a` with `∑ a, c a * b a = 1`, `κ(b) = 1`, `κ(τ) = f`, and `c`-independent `D f = κ(D ∘ τ) - f * κ(D ∘ b)`.

**Main declarations**

- `TauCeti.koszulFactorObstruction`, `TauCeti.exists_strictFactorization_iff`, `TauCeti.strictFactorization_unique`, `TauCeti.strictFactorization_closed`, `TauCeti.koszulFactorObstruction_mulVec_eq_zero_iff`, `TauCeti.exact_smul_quotBaseChange`, `TauCeti.exists_homotopyFactorization_iff`, `TauCeti.exists_koszulHomotopyFactorization_iff`.
- `TauCeti.mvPolynomial_euler_identity`, `TauCeti.mvPowerSeries_euler_identity`, `TauCeti.not_exists_strictFactorization_of_order_lt`, `TauCeti.exists_pderiv_order_eq_pred`, `TauCeti.not_exists_gradient_strictFactorization`, `TauCeti.not_exists_fiberProduct_strictFactorization`, `TauCeti.not_exists_fiberProduct_homotopyFactorization`.
- `TauCeti.mem_nodalIdeal_sq_of_forall_pderiv_mem`, `TauCeti.span_range_pderiv_ne_nodalIdeal`, `TauCeti.detMinor2`, `TauCeti.detMinor2Ideal`, `TauCeti.entry_mul_det_mem_detMinor2Ideal_sq`, `TauCeti.genericMatrix3`, `TauCeti.genericMatrix3_det_notMem_detMinor2Ideal_sq`, `TauCeti.span_range_pderiv_ne_detMinor2Ideal_of_constantCoeff_eq_zero`, `TauCeti.span_range_pderiv_genericMatrix3_det_eq_detMinor2Ideal`.
- `TauCeti.cotangentStageOneGrading`, `TauCeti.cotangentStageOneDiff`, `TauCeti.cotangentCompletionGrading`, `TauCeti.cotangentCompletionDiff`, `TauCeti.isDGAlgebra_cotangentCompletion`, `TauCeti.cotangentCompletionInclude`, `TauCeti.cotangentCompletionRetraction`, `TauCeti.cotangentCompletionCohomologyZeroEquiv`.
- `TauCeti.primitiveExtraction`, `TauCeti.primitiveExtraction_self`, `TauCeti.primitiveExtraction_factor`, `TauCeti.primitiveExtraction_derivation`, `TauCeti.primitiveExtraction_derivation_indep`, `TauCeti.koszulSeqDifferential_primitive_extract`.
- `TauCeti.exists_nontrivial_koszulFactorization_witness`, `TauCeti.exists_nontrivial_homotopy_not_strict_witness`, `TauCeti.exists_nontrivial_gradient_obstruction_witness`, `TauCeti.exists_nontrivial_cotangentCompletion_witness`, `TauCeti.exists_nontrivial_primitiveExtraction_witness`.

**Literature-linked results**

- *theorem, close match* — Retraction identity for cotangent completion, derivation law for primitive extraction, and witnesses separating homotopy from strict Koszul factorization. (5 declarations; Tate 1957; Avramov 1998)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Tate 1957](https://doi.org/10.1215/ijm/1255378502), *Homology of Noetherian rings and local rings*; [Avramov 1998](https://doi.org/10.1007/978-3-0346-0329-4_1), *Infinite Free Resolutions*


### Strict Graded-Commutativity and Scaled Degree Gradings

`PaperLib.Algebra.KoszulTateResolutions.StrictCommutativity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/KoszulTateResolutions/StrictCommutativity.lean) · 66 public theorems · 10 definitions · 977 lines

This module develops strict graded-commutativity, nonpositive gradings, scaled integer gradings on exterior and divided power algebras, graded-derivation square laws, and degreewise exactness and quasi-isomorphism criteria for differential graded algebras over an arbitrary commutative ring `R`.

**Main declarations**

- `TauCeti.IsGradedCommutative`, `TauCeti.IsStrictlyGradedCommutative`, `TauCeti.IsNonpositivelyGraded`: graded-commutativity, strict graded-commutativity, and nonpositive grading predicates.
- `TauCeti.isStrictlyGradedCommutative_iff_isGradedCommutative_of_isUnit_two`, `TauCeti.exists_nontrivial_isStrictlyGradedCommutative_int`, `TauCeti.exists_isGradedCommutative_and_not_isStrictlyGradedCommutative`: invertible-`2` equivalence, nontrivial integral witness, and characteristic-`2` separation on `(ZMod 2)[X]`.
- `TauCeti.sq_leibniz_of_graded_leibniz`, `TauCeti.sq_map_one_eq_zero_of_graded_leibniz`, `TauCeti.sq_map_algebraMap_eq_zero_of_graded_leibniz`: ordinary Leibniz and scalar-vanishing identities for the square of an odd graded derivation.
- `TauCeti.natScaleAddMonoidHom`, `TauCeti.exteriorScaledGrading`, `TauCeti.dividedPowerScaledGrading`: degree-scaling homomorphism and coarsened `ℤ`-gradings on exterior and divided power algebras.
- `TauCeti.IsStrictlyGradedCommutative.gradedTensor`, `TauCeti.IsNonpositivelyGraded.gradedTensor`, `TauCeti.injective_gradedTensorIncludeLeft_of_retraction`, `TauCeti.gradedTensorGrading_eq_map_includeLeft`, `TauCeti.IsDGAlgebra.isStrictlyGradedCommutative_cohomologyGrading`, `TauCeti.IsDGAlgebra.isNonpositivelyGraded_cohomologyGrading`: permanence and factor-inclusion properties for graded tensor products and DG cohomology.
- `TauCeti.IsDGAlgebra.ExactAt`, `TauCeti.DGAlgHom.isQuasiIso_iff_homogeneous`, `TauCeti.DGAlgHom.isQuasiIso_to_trivialGrading_iff`: degreewise exactness and homogeneous quasi-isomorphism characterizations.

**Literature-linked results**

- *theorem, exact match* — Strict graded-commutativity of cohomology and equivalence of exactness/quasi-isomorphism with vanishing/bijectivity on homogeneous cohomology. (3 declarations; Tate 1957; Weibel 1994)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Tate 1957](https://doi.org/10.1215/ijm/1255378502), *Homology of Noetherian rings and local rings*; [Roby 1963](https://doi.org/10.24033/asens.1124), *Lois polynomes et lois formelles en théorie des modules*


### Odd-Degree Exterior and Even-Degree Divided-Power Tate Extensions

`PaperLib.Algebra.KoszulTateResolutions.TateExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/KoszulTateResolutions/TateExtension.lean) · 37 public theorems · 11 definitions · 905 lines

For a differential graded `R`-algebra `(A, dA)` over a commutative ring `R`, Tate adjunction kills homogeneous degree-`(q + 1)` cocycles along `z` without choosing bases:

- **Odd-degree exterior** (`q` odd): matrix-ring lift `TauCeti.exteriorTateDerivation` and differential `TauCeti.exteriorTateDifferential` on `𝒜 ᵍ⊗[R] exteriorScaledGrading R M q`.
- **Even-degree divided-power** (`q` even): Kähler lift `TauCeti.dpTateDerivation` and differential `TauCeti.dpTateDifferential` on `𝒜 ᵍ⊗[R] dividedPowerScaledGrading R V q`.

**Main declarations**

- `TauCeti.exteriorTateDerivation`, `TauCeti.exteriorTateDifferential`, `TauCeti.isDGAlgebra_exteriorTate`, `TauCeti.isDGAlgebra_exteriorTate_of_gradedCommutative`, `TauCeti.exteriorTateIncludeLeft`, `TauCeti.injective_exteriorTateIncludeLeft`, `TauCeti.isStrictlyGradedCommutative_exteriorTate`, `TauCeti.isNonpositivelyGraded_exteriorTate`.
- `TauCeti.dpTateDerivation`, `TauCeti.dpTateDifferential`, `TauCeti.isDGAlgebra_dpTate`, `TauCeti.isDGAlgebra_dpTate_of_strict`, `TauCeti.dpTateIncludeLeft`, `TauCeti.injective_dpTateIncludeLeft`, `TauCeti.isStrictlyGradedCommutative_dpTate`, `TauCeti.isNonpositivelyGraded_dpTate`, `TauCeti.exists_nontrivial_exteriorTate_int`, `TauCeti.exists_nontrivial_dpTate_int`.

**Literature-linked results**

- *theorem, exact match* — Differential action on divided powers, d^2 = 0 DG-algebra structure, injectivity of the base inclusion, and preservation of strict graded-commutativity and nonpositive grading. (5 declarations; Tate 1957; Avramov 1998)

**Sources**: [Tate 1957](https://doi.org/10.1215/ijm/1255378502), *Homology of Noetherian rings and local rings*; [Avramov 1998](https://doi.org/10.1007/978-3-0346-0329-4_1), *Infinite Free Resolutions*; [Fisch & Henneaux 1990](https://doi.org/10.1007/bf02096877), *Homological perturbation theory and the algebraic structure of the antifield-antibracket formalism for gauge theories*


