# Mv Formal Group

Area `PaperLib.RingTheory.MvFormalGroup` of DeepMind's PaperLib: 9 modules, 249 public theorems, 68 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 46 | Multivariate Formal Group Laws |
| `FunctionalEquation/Congruence` | 37 | Functional Equation Operator, Solutions, and Congruence Denominators |
| `FunctionalEquation/Integrality` | 8 | Hazewinkel's Multivariate Functional Equation Lemma: Integrality & Formal Group Laws |
| `FunctionalEquation/Sharpness` | 8 | Sharpness Counterexample for Hazewinkel's Multivariate Functional Equation Lemma |
| `Height` | 16 | Height of Commutative Multivariate Formal Group Laws |
| `Hom` | 43 | Homomorphisms, Isomorphisms, Coordinate Transport, and Jacobian Criterion |
| `Logarithm` | 42 | Formal Logarithms and Homomorphism Classification |
| `PadicLimit` | 21 | $p$-Adic Approximation of Formal Logarithms and Wiles's Graded Valuation Estimate |
| `ZSMul` | 28 | Multiplication-by-`k` Series and Endomorphism Rings of Multivariate Formal Groups |

### Multivariate Formal Group Laws

`PaperLib.RingTheory.MvFormalGroup.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MvFormalGroup/Basic.lean) · 46 public theorems · 9 definitions · 962 lines

This module develops the foundations of `σ`-dimensional formal group laws over an arbitrary commutative ring `R`, building directly on the multivariate formal inverse and implicit function theorems in `PaperLib.RingTheory.MvPowerSeries.InverseFunction`.

**Main declarations**

- `MvFormalGroup`: `σ`-dimensional formal group laws over a commutative ring `R`, with `MvFormalGroup.evalPair`, `MvFormalGroup.constantCoeff_evalPair`, `MvFormalGroup.evalPair_assoc`, `MvFormalGroup.horizontalOriginJacobian_toSeries`, and `MvFormalGroup.verticalOriginJacobian_toSeries`.
- `MvFormalGroup.evalPair_zero_right`, `MvFormalGroup.evalPair_zero_left`, `MvFormalGroup.evalPair_zero_right'`, `MvFormalGroup.evalPair_zero_left'`: automatic right and left unit laws for formal group laws over finite index types.
- `MvFormalGroup.invSeries`, `MvFormalGroup.evalPair_invSeries_right`, `MvFormalGroup.evalPair_invSeries_left`, `MvFormalGroup.originJacobian_invSeries`, `MvFormalGroup.substComp_invSeries_invSeries`, `MvFormalGroup.existsUnique_invSeries`, `MvFormalGroup.evalPair_invSeries_right'`, `MvFormalGroup.evalPair_invSeries_left'`: unique two-sided formal inverse series via `MvPowerSeries.implicitSolution`.
- `MvFormalGroup.IsComm`, `MvFormalGroup.evalPair_comm`: commutativity of formal group laws.
- `MvFormalGroup.map`, `MvFormalGroup.map_id`, `MvFormalGroup.map_comp`, `MvFormalGroup.map_evalPair`, `MvFormalGroup.map_invSeries`, `MvFormalGroup.IsComm.map`: functorial base change along ring homomorphisms.
- `MvFormalGroup.additive`, `MvFormalGroup.multiplicative`, `MvFormalGroup.twistQuad`, `MvFormalGroup.affineTwo`, `MvFormalGroup.not_isComm_affineTwo`: canonical commutative and noncommutative examples of multivariate formal group laws.

**Sources**: [Hazewinkel 2012](https://doi.org/10.1090/chel/375), *Formal Groups and Applications*; [Lazard 1975](https://doi.org/10.1007/bfb0070554), *Commutative Formal Groups*; [Lazard 1955](https://doi.org/10.24033/bsmf.1462), *Sur les groupes de Lie formels à un paramètre*


### Functional Equation Operator, Solutions, and Congruence Denominators

`PaperLib.RingTheory.MvFormalGroup.FunctionalEquation.Congruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MvFormalGroup/FunctionalEquation/Congruence.lean) · 37 public theorems · 7 definitions · 1,043 lines

Flags: 2 formalization caveats

This module provides the foundational definitions, recursive solution, DVR specialization, and congruence/denominator estimates for Hazewinkel's multivariate functional equation lemma, supporting `PaperLib.RingTheory.MvFormalGroup.FunctionalEquation.Integrality`:

- `MvFormalGroup.feqOp`, `MvFormalGroup.SatisfiesFeq`, `MvFormalGroup.feqSolution`: the degree-truncated functional equation operator `∑_{1 ≤ k ≤ |d|} s k * (σ ^ k h)(X ^ (q ^ k))`, integrality predicate `∀ i d, coeff d (h i - feqOp q σ s h i) ∈ R`, and unique recursive solution `L_g` solving `L_g = g + feqOp q σ s L_g`.
- `MvFormalGroup.exists_natCast_mem_and_sigma_mul_unit_of_dvr`: automatic verification of `p ∈ I`, `I = Ideal.span {π}`, and `∃ u : Rˣ, σ π = u * π` for a discrete valuation ring `R` of characteristic `0` with residue characteristic `p`.
- `MvFormalGroup.multiIndexDiv`, `MvFormalGroup.multiIndexVal`: componentwise `q ^ k`-divisibility and multi-index `q`-adic valuation `v_q(e)`.
- `MvFormalGroup.pow_sub_pow_mem_pow_succ_ideal`, `MvFormalGroup.expand_map_sub_pow_mem_ideal`, `MvFormalGroup.pow_mul_sigma_coeff_feqSolution_mem`, `MvFormalGroup.substComp_sigma_feqSolution_sub_mem`: binomial congruence lifting, iterated Frobenius congruence, multi-index denominator bound `π ^ v_q(e) * σ^i(coeff_e(L_g)) ∈ R`, and forward congruence preservation modulo `I^n`.

**Public declarations** (extracted from source; the module docstring lists none)

`feqOp`, `feqOp_def`, `coeff_feqOp`, `constantCoeff_feqOp`, `coeff_single_feqOp`, `feqOp_add`, `feqOp_zero`, `feqOp_neg`, `feqOp_sub`, `SatisfiesFeq`, `satisfiesFeq_def`, `satisfiesFeq_iff`, `satisfiesFeq_zero`, `SatisfiesFeq.add`, `SatisfiesFeq.neg`, `SatisfiesFeq.sub`, `multiIndexDiv`, `multiIndexDiv_apply`, `nsmul_multiIndexDiv_eq`, `degree_multiIndexDiv_lt`, `feqSolutionCoeff`, `feqSolution`, `feqSolution_def`, `coeff_feqSolution_rec`, `constantCoeff_feqSolution`, `coeff_feqSolution_zero`, `feqSolution_sub_feqOp`, `eq_feqSolution_of_sub_feqOp`, `feqSolution_add`, `feqSolution_neg`, `feqSolution_sub`, `originJacobian_feqSolution`, `satisfiesFeq_feqSolution`, `exists_natCast_mem_and_sigma_mul_unit_of_dvr`, `pow_sub_pow_mem_pow_succ_ideal`, `expand_map_sub_pow_mem_ideal`, `multiIndexVal`, `multiIndexVal_zero`, `pow_multiIndexVal_dvd`, `le_multiIndexVal_of_dvd` …

**Sources**: [Hazewinkel 2012](https://doi.org/10.1090/chel/375), *Formal Groups and Applications*; [Honda 1970](https://doi.org/10.2969/jmsj/02220213), *On the theory of commutative formal groups*; [Lazard 1975](https://doi.org/10.1007/bfb0070554), *Commutative Formal Groups*


### Hazewinkel's Multivariate Functional Equation Lemma: Integrality & Formal Group Laws

`PaperLib.RingTheory.MvFormalGroup.FunctionalEquation.Integrality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MvFormalGroup/FunctionalEquation/Integrality.lean) · 8 public theorems · 2 definitions · 1,108 lines

This module proves parts (1)–(4) of Hazewinkel's multivariate functional equation lemma in full generality over mixed-characteristic functional equation data `(K, R, I, π, σ, q, s)` on top of the denominator bounds and congruence liftings in `PaperLib.RingTheory.MvFormalGroup.FunctionalEquation.Congruence`.

**Main declarations**

- `MvFormalGroup.existsUnique_formalCoordInv_feqSolution`: formal inverse `L_g⁻¹` of `L_g` over `K` when `J(g) ∈ GL_n(R)`, with `J(L_g⁻¹) = J(g)⁻¹` and integral Jacobian entries.
- `MvFormalGroup.satisfiesFeq_substComp_of_coeff_mem`, `MvFormalGroup.coeff_formalCoordInv_feqSolution_substComp_mem`, `MvFormalGroup.satisfiesFeq_substComp_iff`: permanence of the functional equation under composition (`L_g ∘ h`), integrality of `L_g⁻¹ ∘ L_h`, and the two-way equivalence `coeff d h ∈ R ↔ SatisfiesFeq q σ s R (L_g ∘ h)`.
- `MvFormalGroup.feqFormalGroupSeries`, `MvFormalGroup.coeff_feqFormalGroupSeries_mem`, `MvFormalGroup.feqFormalGroup`, `MvFormalGroup.instIsCommFeqFormalGroup`, `MvFormalGroup.substComp_feqFormalGroup_evalPair`: integrality of `F_g(X, Y) = L_g⁻¹(L_g(X) + L_g(Y))` and construction of the induced commutative formal group law over `R` together with its base-change logarithm identity `L_g(F_g(X, Y)) = L_g(X) + L_g(Y)`.
- `MvFormalGroup.feq_congruence_iff`: congruence equivalence `γ ≡ δ (mod π ^ m * R) ↔ L_g(γ) ≡ L_g(δ) (mod π ^ m * R)` for `m ≥ 1`.

**Sources**: [Hazewinkel 2012](https://doi.org/10.1090/chel/375), *Formal Groups and Applications*; [Honda 1970](https://doi.org/10.2969/jmsj/02220213), *On the theory of commutative formal groups*; [Lazard 1975](https://doi.org/10.1007/bfb0070554), *Commutative Formal Groups*


### Sharpness Counterexample for Hazewinkel's Multivariate Functional Equation Lemma

`PaperLib.RingTheory.MvFormalGroup.FunctionalEquation.Sharpness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MvFormalGroup/FunctionalEquation/Sharpness.lean) · 8 public theorems · 4 definitions · 970 lines

This module constructs the equal-characteristic-`3` sharpness counterexample for Hazewinkel's multivariate functional equation lemma over `K = (ZMod 3)⸨t⸩` and `R = (ZMod 3)⟦t⟧` with uniformizer `π = t`, shift endomorphism `σ : t ↦ t^{10}`, `s₁ = t⁻¹`, `s_k = 0` (`k ≥ 2`), `g(X) = X`, and `h(Y) = Y + t Y^2`, showing that `∃ u : Rˣ, σ π = u * π` cannot be omitted from either the composition stability of functional-equation solutions (`MvFormalGroup.sharpness_substComp_not_satisfiesFeq`) or the integrality of `L_g⁻¹ ∘ L_h` (`MvFormalGroup.sharpness_inv_comp_not_mem`).

**Main declarations**

- `MvFormalGroup.sharpnessR`, `MvFormalGroup.sharpnessPi`, `MvFormalGroup.sharpnessSigma`: the subring `𝔽₃⟦t⟧ ⊆ 𝔽₃⸨t⸩`, uniformizer `π = t`, and endomorphism `σ(t) = t^{10}` with `mapsTo_sharpnessSigma_sharpnessR` and `sharpnessSigma_congr_and_pi`.
- `MvFormalGroup.sharpness_substComp_not_satisfiesFeq`: `L_g ∘ h` fails `SatisfiesFeq 3 σ s R` at degree `18` (`coeff 18 = t^{-2} - t^{19} ∉ 𝔽₃⟦t⟧`).
- `MvFormalGroup.sharpness_inv_comp_not_mem`: `L_g⁻¹ ∘ L_h` fails integrality at degree `18` (`coeff 18 = -t^{-2} + t^5 - t^{26} + t^{89} ∉ 𝔽₃⟦t⟧`).

**Sources**: [Hazewinkel 2012](https://doi.org/10.1090/chel/375), *Formal Groups and Applications*


### Height of Commutative Multivariate Formal Group Laws

`PaperLib.RingTheory.MvFormalGroup.Height` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MvFormalGroup/Height.lean) · 16 public theorems · 4 definitions · 606 lines

This module develops the height of commutative multivariate formal group laws over fields of prime characteristic `p` and local rings of residue characteristic `p`, building on `PaperLib.RingTheory.MvFormalGroup.ZSMul`.

**Main declarations**

- `MvFormalGroup.pSeriesSubalgebra`: the subalgebra `𝔽⟦[p]_F(X)⟧ ⊆ 𝔽⟦X_σ⟧` generated by the `p`-multiplication series `F.nsmulSeries p`.
- `MvFormalGroup.HasHeight`: `F` has finite height `h` over `𝔽` when `𝔽⟦X_σ⟧` is free of rank `p ^ h` over `F.pSeriesSubalgebra p`.
- `MvFormalGroup.HasFiniteHeight`, `MvFormalGroup.HasLocalHeight`: existence of a finite height over a field, and height of a formal group law over a local ring via reduction modulo the maximal ideal.
- `MvFormalGroup.HasHeight.unique`, `MvFormalGroup.HasLocalHeight.unique`, `MvFormalGroup.HasHeight.of_iso`, `MvFormalGroup.HasLocalHeight.of_iso`, `MvFormalGroup.hasHeight_multiplicative_one`, `MvFormalGroup.hasLocalHeight_multiplicative_one`, `MvFormalGroup.not_hasFiniteHeight_additive`, `MvFormalGroup.not_hasLocalHeight_additive`, `MvFormalGroup.hasHeight_additive_empty`, `MvFormalGroup.hasLocalHeight_additive_empty`, and `MvFormalGroup.hasHeight_of_pSeries_eq_pow_perm`: uniqueness, isomorphism invariance, height `1` for `multiplicative`, infinite height (`Nonempty σ`) and height `0` (`IsEmpty σ`) for `additive`, and general height `h₁ + h₂` for `2`-dimensional laws with pure power-permutation `p`-series `![X 1 ^ (p ^ h₁), X 0 ^ (p ^ h₂)]`.

**Sources**: [Hazewinkel 2012](https://doi.org/10.1090/chel/375), *Formal Groups and Applications*; [Lazard 1975](https://doi.org/10.1007/bfb0070554), *Commutative Formal Groups*; [Lubin & Tate 1965](https://doi.org/10.2307/1970622), *Formal Complex Multiplication in Local Fields*


### Homomorphisms, Isomorphisms, Coordinate Transport, and Jacobian Criterion

`PaperLib.RingTheory.MvFormalGroup.Hom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MvFormalGroup/Hom.lean) · 43 public theorems · 18 definitions · 1,011 lines

This module develops homomorphisms, isomorphisms, strictness, coordinate transport, integral descent, and the Jacobian isomorphism criterion for multivariate formal group laws over commutative rings, building directly on `PaperLib.RingTheory.MvFormalGroup.Basic`.

**Main declarations**

- `MvFormalGroupHom`: homomorphisms `f : F → G` between `σ`- and `τ`-dimensional formal group laws over `R`, with `jacobian`, `id`, `comp`, `zero`, `map`, `ofMap`, `map_evalPair`, `jacobian_id`, and `jacobian_comp`.
- `MvFormalGroupIso`: isomorphisms `e : F ≃ G` of multivariate formal group laws, with `refl`, `symm`, `trans`, `IsStrict`, `map`, and `ofMap`.
- `MvFormalGroup.transport`, `MvFormalGroup.transportIso`, `MvFormalGroup.ofMap`: coordinate transport `F_f(X, Y) = f⁻¹(f(X) + f(Y))` of `additive σ R` along a formal coordinate automorphism `f`, and integral descent of formal group laws along injective ring homomorphisms.
- `MvFormalGroupHom.toIso`, `MvFormalGroupHom.isIso_iff_isUnit_det_jacobian`: Jacobian determinant criterion for isomorphisms of equal-dimensional formal group laws.

**Sources**: [Hazewinkel 2012](https://doi.org/10.1090/chel/375), *Formal Groups and Applications*; [Lazard 1975](https://doi.org/10.1007/bfb0070554), *Commutative Formal Groups*


### Formal Logarithms and Homomorphism Classification

`PaperLib.RingTheory.MvFormalGroup.Logarithm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MvFormalGroup/Logarithm.lean) · 42 public theorems · 14 definitions · 1,448 lines

This module develops the theory of formal logarithms and exponentials for commutative multivariate formal group laws over commutative `ℚ`-algebras:

- **Additive rigidity over `ℚ`-algebras** (`MvFormalGroupHom.ofLinear`, `MvFormalGroupHom.toSeries_eq_linearFamily_jacobian`, `MvFormalGroupHom.eq_ofLinear_jacobian`, `MvFormalGroup.additiveHomEquiv`, `MvFormalGroup.additiveEndRingEquiv`): every formal group homomorphism `additive σ K → additive τ K` over a commutative `ℚ`-algebra `K` is linear.
- **Existence, uniqueness, and functoriality of the formal logarithm** (`MvFormalGroup.logSeries`, `MvFormalGroup.logIso`, `MvFormalGroup.expSeries`, `MvFormalGroup.expIso`, `MvFormalGroup.eq_logIso_of_isStrict`, `MvFormalGroup.evalPair_eq_expSeries_logSeries`, `MvFormalGroup.substComp_logSeries_hom`, `MvFormalGroup.homMatrixEquiv`, `MvFormalGroup.endMatrixRingEquiv`, `MvFormalGroup.map_logSeries`): every commutative `σ`-dimensional formal group law `F` over a commutative `ℚ`-algebra `K` admits a unique strict isomorphism `F.logIso : MvFormalGroupIso F (additive σ K)`, constructed by integrating the closed invariant `1`-form matrix `Ω = Ψ⁻¹` via `MvPowerSeries.radialPrimitive`.
- **Necessity of commutativity** (`MvFormalGroup.isComm_of_iso_additive`, `MvFormalGroup.affineProd`, `MvFormalGroup.not_isComm_affineProd`, `MvFormalGroup.isEmpty_iso_affineProd_additive`, `MvFormalGroup.isEmpty_iso_affineTwo_additive`): no non-commutative formal group law is isomorphic to `additive σ R`, yielding explicit obstructions in every dimension `n + 2`.

**Public declarations** (extracted from source; the module docstring lists none)

`MvFormalGroupHom.ofLinear`, `MvFormalGroupHom.ofLinear_toSeries`, `MvFormalGroupHom.jacobian_ofLinear`, `MvFormalGroupHom.ofLinear_zero`, `MvFormalGroupHom.ofLinear_one`, `MvFormalGroupHom.ofLinear_add`, `MvFormalGroupHom.ofLinear_comp`, `MvFormalGroupHom.toSeries_eq_linearFamily_jacobian`, `MvFormalGroupHom.eq_ofLinear_jacobian`, `additiveHomEquiv`, `additiveHomEquiv_apply`, `additiveHomEquiv_symm_apply`, `additiveEndRingEquiv`, `additiveEndRingEquiv_apply`, `additiveEndRingEquiv_symm_apply`, `logSeries`, `constantCoeff_logSeries`, `originJacobian_logSeries`, `logIso`, `logIso_toHom_toSeries`, `jacobian_logIso_toHom`, `isStrict_logIso`, `expIso`, `expSeries`, `expSeries_def`, `expIso_toHom_toSeries`, `logIso_invHom_toSeries`, `constantCoeff_expSeries`, `originJacobian_expSeries`, `jacobian_expIso_toHom`, `isStrict_expIso`, `substComp_logSeries_expSeries`, `substComp_expSeries_logSeries`, `eq_logIso_of_isStrict`, `evalPair_eq_expSeries_logSeries`, `substComp_logSeries_hom`, `homMatrixEquiv`, `homMatrixEquiv_apply`, `homMatrixEquiv_symm_apply`, `endMatrixRingEquiv` …

**Sources**: [Hazewinkel 2012](https://doi.org/10.1090/chel/375), *Formal Groups and Applications*; [Lazard 1975](https://doi.org/10.1007/bfb0070554), *Commutative Formal Groups*; [Honda 1970](https://doi.org/10.2969/jmsj/02220213), *On the theory of commutative formal groups*


### $p$-Adic Approximation of Formal Logarithms and Wiles's Graded Valuation Estimate

`PaperLib.RingTheory.MvFormalGroup.PadicLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MvFormalGroup/PadicLimit.lean) · 21 public theorems · 3 definitions · 804 lines

Flags: 1 formalization caveat

This module develops the $p$-adic approximation of the formal logarithm of a commutative multivariate formal group law via rescaled multiplication-by-$p^k$ maps `L_k(X) = p^{-k} [p^k]_F(X)`, building on `PaperLib.RingTheory.MvFormalGroup.Logarithm`:

- **Rescaled multiplication-by-$p^k$ series** (`MvFormalGroup.rescaledPPowSeries`, `MvFormalGroup.additive_nsmulSeries`, `MvFormalGroup.nsmulSeries_eq_substComp_expSeries_logSeries`): for any commutative formal group law `F` over a commutative `ℚ`-algebra `K`, `[n]_F = E_F(n * L_F)` and `originJacobian (F.rescaledPPowSeries p k) = 1`.
- **Mixed-characteristic convergence** (`MvFormalGroup.coeff_rescaledPPowSeries_sub_logSeries_mem`, `MvFormalGroup.eq_coeff_logSeries_of_p_adic_limit`): for any commutative formal group law `F` over a commutative ring `R` equipped with a ring homomorphism `ι : R →+* K` into a commutative `ℚ`-algebra `K` whose denominators are cleared by powers of `p`, the coefficients of `(F.map ι).rescaledPPowSeries p k - (F.map ι).logSeries` tend `p`-adically to `0` (`O(p^{k - N})` in `ι(R)`), uniquely characterizing `L_F` when `ι` is injective and `R` is `p`-adically separated.
- **$p$-adic convergence and Wiles's graded valuation Cauchy estimate** (`MvFormalGroup.tendsto_coeff_rescaledPPowSeries`, `MvFormalGroup.eq_coeff_logSeries_of_padic_limit`, `MvFormalGroup.gradedVal`, `MvFormalGroup.wiles_le_addValuation_coeff_nsmulSeries_p_pow`, `MvFormalGroup.wiles_le_gradedVal_nsmulSeries_p_pow`, `MvFormalGroup.wiles_le_addValuation_coeff_rescaledPPowSeries_sub`, `MvFormalGroup.wiles_le_gradedVal_rescaledPPowSeries_sub`, `MvFormalGroup.wiles_le_addValuation_coeff_logSeries_sub_rescaledPPowSeries`, `MvFormalGroup.wiles_le_gradedVal_logSeries_sub_rescaledPPowSeries`, `MvFormalGroup.wiles_le_addValuation_coeff_logSeries`): coefficientwise metric convergence in `ℚ_[p]`, `val([p^k]_F) ≥ k + 1`, `val(L_m - L_n) ≥ n + 1`, `val(L_F - L_n) ≥ n + 1`, and `v_p(coeff_d(L_F)) ≥ 1 - |d|`.

**Public declarations** (extracted from source; the module docstring lists none)

`rescaledPPowSeries`, `rescaledPPowSeries_def`, `rescaledPPowSeries_apply`, `constantCoeff_rescaledPPowSeries`, `rescaledPPowSeries_zero`, `originJacobian_rescaledPPowSeries`, `additive_nsmulSeries`, `nsmulSeries_eq_substComp_expSeries_logSeries`, `coeff_rescaledPPowSeries_sub_logSeries_mem`, `eq_coeff_logSeries_of_p_adic_limit`, `tendsto_coeff_rescaledPPowSeries`, `eq_coeff_logSeries_of_padic_limit`, `gradedVal`, `gradedVal_def`, `le_gradedVal_of_forall_le`, `gradedVal_le_of_bddBelow`, `wiles_le_addValuation_coeff_nsmulSeries_p_pow`, `wiles_le_gradedVal_nsmulSeries_p_pow`, `wiles_le_addValuation_coeff_rescaledPPowSeries_sub`, `wiles_le_gradedVal_rescaledPPowSeries_sub`, `wiles_le_addValuation_coeff_logSeries_sub_rescaledPPowSeries`, `wiles_le_gradedVal_logSeries_sub_rescaledPPowSeries`, `wiles_le_addValuation_coeff_logSeries`

**Sources**: [Wiles 1978](https://doi.org/10.2307/1971143), *Higher Explicit Reciprocity Laws*; [Hazewinkel 2012](https://doi.org/10.1090/chel/375), *Formal Groups and Applications*; [Lubin & Tate 1965](https://doi.org/10.2307/1970622), *Formal Complex Multiplication in Local Fields*; [Lazard 1975](https://doi.org/10.1007/bfb0070554), *Commutative Formal Groups*


### Multiplication-by-`k` Series and Endomorphism Rings of Multivariate Formal Groups

`PaperLib.RingTheory.MvFormalGroup.ZSMul` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MvFormalGroup/ZSMul.lean) · 28 public theorems · 7 definitions · 793 lines

This module develops natural-number and integer multiplication series `[n]_F` and `[k]_F`, the abelian group structure on `MvFormalGroupHom F G` for commutative `G`, the associative unital endomorphism ring `MvFormalGroupHom F F` for commutative `F`, the Jacobian ring homomorphism `jacobianRingHom`, and explicit formulas for `[k]` on coordinate transports `transport f`, building on `PaperLib.RingTheory.MvFormalGroup.Hom`.

**Main declarations**

- `MvFormalGroup.nsmulSeries`, `MvFormalGroup.zsmulSeries`: natural-number and integer multiplication power series tuples `[n]_F` and `[k]_F` (`k : ℤ`), with `originJacobian_nsmulSeries`, `originJacobian_zsmulSeries`, `nsmulSeries_add`, `zsmulSeries_add`, `nsmulSeries_mul`, `zsmulSeries_mul`, `map_nsmulSeries`, `map_zsmulSeries`, `MvFormalGroupHom.substComp_nsmulSeries`, `nsmulSeries_transport`, and `zsmulSeries_transport`.
- `MvFormalGroupHom.instAddCommGroup`, `MvFormalGroupHom.instRing`, `MvFormalGroupHom.jacobianRingHom`, `MvFormalGroupHom.nsmulHom`, `MvFormalGroupHom.zsmulHom`: abelian group structure on `MvFormalGroupHom F G`, associative unital endomorphism ring `MvFormalGroupHom F F`, Jacobian ring homomorphism `F.jacobianRingHom`, and integer scalar endomorphisms `[n]_F` and `[k]_F`.

**Sources**: [Hazewinkel 2012](https://doi.org/10.1090/chel/375), *Formal Groups and Applications*; [Lazard 1975](https://doi.org/10.1007/bfb0070554), *Commutative Formal Groups*


