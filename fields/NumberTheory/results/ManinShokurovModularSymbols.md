# Manin Shokurov Modular Symbols

Area `PaperLib.NumberTheory.ManinShokurovModularSymbols` of DeepMind's PaperLib: 7 modules, 257 public theorems, 126 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AtkinLehnerSymbols` | 48 | Base-Change, Boundary Hecke Algebras, and Atkin–Lehner Operators on Modular Symbols |
| `BoundaryExactSequence` | 44 | Boundary Modular Symbols and the Exact Sequence |
| `LevelElevenCocycles` | 11 | Level-11 Manin Symbols, `PSL(2, ℤ)` Cocycles, and Rational Independence |
| `LevelElevenWitnesses` | 30 | Level-11 Modular Symbol Witnesses, Integral Bases, and `T₂` Eigenvalues |
| `ManinPeriodMap` | 32 | The Manin Period Map, Compatibility Laws, and the Unconditional Manin–Drinfeld Theorem |
| `ManinRelations` | 43 | Manin Symbols, Unimodular Presentation, and Continued-Fraction Reduction |
| `MerelHeckeOperators` | 49 | Hecke Operators on Boundary Symbols, the Star Involution, and Heilbronn–Merel Matrices |

### Base-Change, Boundary Hecke Algebras, and Atkin–Lehner Operators on Modular Symbols

`PaperLib.NumberTheory.ManinShokurovModularSymbols.AtkinLehnerSymbols` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ManinShokurovModularSymbols/AtkinLehnerSymbols.lean) · 48 public theorems · 19 definitions · 1,251 lines

This module extends the modular symbol and boundary symbol formalism with:

1. Coefficient base-change (`modularSymbolsCoe`, `boundarySymbolsCoe`), `boundaryMap` equivariance, weight-zero injectivity over `ℚ`, and denominator clearing over `ℚ`.
2. Diamond operators `diamondBoundary` on `BoundarySymbols R (Gamma1 N) w`, `boundaryMap` equivariance, cuspidal invariance, and commutation with `starInvolution`.
3. Composition, commutativity, and coprime multiplicativity of `heckeBoundary` and `heckeTBoundary`, plus level-`Γ₀(N)` operators `heckeTBoundaryGamma0` and `heckeTSymbolGamma0`.
4. Atkin–Lehner operators `atkinLehnerSymbolGamma0`, `atkinLehnerBoundaryGamma0`, `atkinLehnerSymbolGamma1`, and `atkinLehnerBoundaryGamma1` induced by `TauCeti.IsAtkinLehnerMatrix N Q M`, including `W_Q^2 = Q^w` on `Γ₀(N)`, commutation with `T_n` (`Nat.Coprime n Q`), `starInvolution`, and coprime `Q, Q'`, and `W_Q ∘ ⟨d⟩ = ⟨ι_Q d⟩ ∘ W_Q`.
5. Non-vacuity witnesses (`T₂ T₃ = T₆` and star eigenspace splitting over `ℤ[1/2]`).

**Public declarations** (extracted from source; the module docstring lists none)

`modularSymbolsCoe`, `modularSymbolsCoe_symbol`, `modularSymbolsCoe_maninSymbol`, `boundarySymbolsCoe`, `boundarySymbolsCoe_boundaryCusp`, `boundaryMap_modularSymbolsCoe`, `boundarySymbolsCoe_zero_injective`, `exists_nat_smul_eq_modularSymbolsCoe`, `heckeBoundary_diamondCosetGamma1_mk`, `diamondBoundary`, `diamondBoundary_eq_heckeBoundary`, `diamondBoundary_mk`, `diamondBoundary_boundaryCusp`, `diamondBoundary_one`, `boundaryMap_diamondSymbol`, `diamondSymbol_mem_cuspidalModularSymbols`, `commute_starInvolution_diamondSymbol`, `heckeBoundary_comp_heckeBoundary_eq_heckeBoundary`, `heckeBoundary_comp_heckeBoundary_eq_sum_nsmul`, `commute_heckeBoundary_Gamma1`, `commute_heckeTBoundary`, `commute_heckeTBoundary_diamondBoundary`, `diamondBoundary_mul`, `commute_diamondBoundary`, `heckeTBoundary_mul_of_coprime`, `heckeTBoundaryGamma0`, `heckeTBoundaryGamma0_def`, `boundaryMap_heckeTSymbolGamma0`, `multiplicity_inv_comm_Gamma0`, `commute_heckeSymbol_Gamma0`, `commute_heckeTSymbolGamma0`, `commute_heckeBoundary_Gamma0`, `commute_heckeTBoundaryGamma0`, `heckeTSymbolGamma0_mul_of_coprime`, `heckeTBoundaryGamma0_mul_of_coprime`, `atkinLehnerGLRat`, `coe_atkinLehnerGLRat`, `atkinLehnerGLRat_mem_intEntries`, `atkinLehnerSymbolGamma0`, `atkinLehnerBoundaryGamma0` …

**Sources**: [Stein 2007](https://doi.org/10.1090/gsm/079), *Modular Forms, a Computational Approach*; [Atkin & Lehner 1970](https://doi.org/10.1007/bf01359701), *Hecke operators on Γ₀(m)*; [Cremona 1992](https://openalex.org/W1529471319), *Algorithms for Modular Elliptic Curves*


### Boundary Modular Symbols and the Exact Sequence

`PaperLib.NumberTheory.ManinShokurovModularSymbols.BoundaryExactSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ManinShokurovModularSymbols/BoundaryExactSequence.lean) · 44 public theorems · 18 definitions · 1,290 lines

This module develops the space `BoundarySymbols R Γ w` of boundary modular symbols for a subgroup `Γ ≤ SL(2, ℤ)`, the boundary map `boundaryMap R Γ w : ModularSymbols R Γ w →ₗ[R] BoundarySymbols R Γ w`, and the kernel `CuspidalModularSymbols R Γ w`.

**Main definitions**

- `ModularForm.ModularSymbols.BoundarySymbols`: the `Γ`-coinvariants of `R[ℙ¹(ℚ)] ⊗ Sym^w(R²)`.
- `ModularForm.ModularSymbols.boundaryCusp`: the boundary symbol `[α] ⊗ P` in `BoundarySymbols R Γ w`.
- `ModularForm.ModularSymbols.boundaryMap`: the `R`-linear boundary map sending `{α, β} ⊗ P` to `[α] ⊗ P - [β] ⊗ P`.
- `ModularForm.ModularSymbols.CuspidalModularSymbols`: `LinearMap.ker (boundaryMap R Γ w)`.
- `ModularForm.ModularSymbols.ratToSL2Z`, `ModularForm.ModularSymbols.CuspOrbitSpace`, and `ModularForm.ModularSymbols.cuspOrbitSpaceEquiv`: rational cusp orbits and their canonical bijection with `(Γ.map sl2zToPSL2R).CuspOrbit` when `[Γ.FiniteIndex]`.
- `ModularForm.ModularSymbols.boundarySymbolsZeroEquiv` and `ModularForm.ModularSymbols.boundaryDegree`: the isomorphism `BoundarySymbols R Γ 0 ≃ (CuspOrbitSpace Γ →₀ R)` and the boundary degree functional.
- `ModularForm.ModularSymbols.evenBoundaryEval` and `ModularForm.ModularSymbols.boundarySymbolsEvenEquiv`: the boundary evaluation isomorphism for even weights `w` over characteristic-zero fields when `[Γ.FiniteIndex]`.

**Main results**

- `ModularForm.ModularSymbols.range_boundaryMap_zero_eq_ker_boundaryDegree`: exactness of the weight-zero boundary sequence `ModularSymbols R Γ 0 → BoundarySymbols R Γ 0 → R → 0` for every commutative ring `R` and subgroup `Γ ≤ SL(2, ℤ)`.
- `ModularForm.ModularSymbols.boundaryMap_surjective_of_pos`: surjectivity of `boundaryMap K Γ w` for `0 < w` over characteristic-zero fields `K` when `[Γ.FiniteIndex]`.
- `ModularForm.ModularSymbols.subsingleton_boundarySymbols_of_neg_one_mem_of_odd` and `ModularForm.ModularSymbols.subsingleton_modularSymbols_of_neg_one_mem_of_odd`: parity vanishing when `-1 ∈ Γ`, `Odd w`, and `2` is invertible.

**Sources**: [Manin 1972](https://doi.org/10.1070/im1972v006n01abeh001867), *Parabolic Points and Zeta-Functions of Modular Curves*; [Stein 2007](https://doi.org/10.1090/gsm/079), *Modular Forms, a Computational Approach*; [Cremona 1992](https://openalex.org/W1529471319), *Algorithms for Modular Elliptic Curves*


### Level-11 Manin Symbols, `PSL(2, ℤ)` Cocycles, and Rational Independence

`PaperLib.NumberTheory.ManinShokurovModularSymbols.LevelElevenCocycles` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ManinShokurovModularSymbols/LevelElevenCocycles.lean) · 11 public theorems · 24 definitions · 1,207 lines

This module constructs explicit right coset representatives `cosetRep11 k` (`k : Fin 12`) for `Γ₀(11) \ SL(2, ℤ)` and proves rational linear independence of `{x₀, x₂, x₃}` in `𝕄₂(Γ₀(11); ℚ)` by constructing two integer-valued `PSL(2, ℤ)`-cocycles on `ℙ¹(ℤ / 11ℤ)` via the free-product presentation `PSL(2, ℤ) ≅ (ℤ / 2ℤ) ∗ (ℤ / 3ℤ)` and descending them to `ℚ`-linear functionals on `𝕄₂(Γ₀(11); ℚ)`.

**Main definitions**

- `ModularForm.ModularSymbols.oneFin12`: the canonical unit element `1 ∈ Sym⁰(R²)`.
- `ModularForm.ModularSymbols.cosetRep11`: explicit `12` coset representatives for `Γ₀(11) \ SL(2, ℤ)`.

**Main results**

- `ModularForm.ModularSymbols.maninSymbol_gamma0_eq_of_cross`, `ModularForm.ModularSymbols.maninSymbol_cosetRep11_of_cross`, and `ModularForm.ModularSymbols.maninSymbol_gamma0_eleven_mem_cosetRep11`: bottom-row proportionality modulo `N` and reduction of every `Γ₀(11)` Manin symbol to `cosetRep11 k`.
- `ModularForm.ModularSymbols.cosetRep11_mem_cuspidal`: `x_k ∈ 𝕊₂(Γ₀(11); R)` for `k ∉ {0, 11}`.
- `ModularForm.ModularSymbols.witness_gamma0_eleven_cocycle_evals`: explicit separating cocycle functionals on `(x₂, x₃)` with values `(1, 3)` and `(-2, -1)`.
- `ModularForm.ModularSymbols.linearIndependent_x0_x2_x3`: rational linear independence of `{x₀, x₂, x₃}` in `𝕄₂(Γ₀(11); ℚ)`.

**Sources**: [Manin 1972](https://doi.org/10.1070/im1972v006n01abeh001867), *Parabolic Points and Zeta-Functions of Modular Curves*; [Cremona 1992](https://openalex.org/W1529471319), *Algorithms for Modular Elliptic Curves*; [Stein 2007](https://doi.org/10.1090/gsm/079), *Modular Forms, a Computational Approach*


### Level-11 Modular Symbol Witnesses, Integral Bases, and `T₂` Eigenvalues

`PaperLib.NumberTheory.ManinShokurovModularSymbols.LevelElevenWitnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ManinShokurovModularSymbols/LevelElevenWitnesses.lean) · 30 public theorems · 8 definitions · 1,433 lines

This module establishes concrete level-`11` modular-symbol witnesses for `Γ₀(11)` in weight `2`:

1. Stability of `Γ₀(N)` under `J`-conjugation (`gamma0_conjJ_mem`), explicit Manin reductions `manin_eleven_x*` reducing all twelve coset Manin symbols to `{x₀, x₂, x₃}`, and `span_manin_eleven_eq_top` over every commutative ring `R`.
2. Rational dimension witnesses `dim_ℚ 𝕄₂(Γ₀(11); ℚ) = 3`, `dim_ℚ 𝕊₂(Γ₀(11); ℚ) = 2`, and `dim_ℚ 𝕊₂^±(Γ₀(11); ℚ) = 1`.
3. Integral `ℤ`-bases and rank witnesses `rank_ℤ 𝕄₂(Γ₀(11); ℤ) = 3` (with freeness) and `rank_ℤ 𝕊₂(Γ₀(11); ℤ) = 2`.
4. Explicit `T₂` eigenvalue computations: `T₂ = -2` on `𝕊₂(Γ₀(11); ℚ)` and its `±`-eigenspaces, explicit `±`-generators `x₂` and `x₂ - 2 • x₃` over `ℚ` and `ℤ[1/2]`, the integral non-cuspidal eigenclass `T₂(5 x₀ - x₂) = 3(5 x₀ - x₂)`, and `T₂ T₃ = T₆` on `𝕄₂(Γ₀(11); ℤ)`.

**Public declarations** (extracted from source; the module docstring lists none)

`gamma0_conjJ_mem`, `manin_eleven_x11`, `manin_eleven_x10`, `manin_eleven_x1`, `manin_eleven_x5`, `manin_eleven_x9`, `manin_eleven_x6`, `manin_eleven_x7`, `manin_eleven_x4`, `manin_eleven_x8`, `span_manin_eleven_eq_top`, `witness_finrank_modularSymbols_gamma0_eleven`, `witness_finrank_cuspidalModularSymbols_gamma0_eleven`, `witness_finrank_cuspidalPlus_minus_gamma0_eleven`, `basisModularSymbolsGamma0ElevenInt`, `basisModularSymbolsGamma0ElevenInt_apply`, `basisModularSymbolsGamma0ElevenInt_zero`, `basisModularSymbolsGamma0ElevenInt_one`, `basisModularSymbolsGamma0ElevenInt_two`, `witness_finrank_modularSymbols_gamma0_eleven_int`, `free_modularSymbols_gamma0_eleven_int`, `span_x2_x3_eq_cuspidal_int`, `basisCuspidalModularSymbolsGamma0ElevenInt`, `coe_basisCuspidalModularSymbolsGamma0ElevenInt_apply`, `coe_basisCuspidalModularSymbolsGamma0ElevenInt_zero`, `coe_basisCuspidalModularSymbolsGamma0ElevenInt_one`, `witness_finrank_cuspidalModularSymbols_gamma0_eleven_int`, `witness_heckeT2_cuspidal_gamma0_eleven`, `witness_heckeT2_cuspidalPlus_minus_gamma0_eleven`, `witness_cuspidalPlus_minus_generators_T2_gamma0_eleven`, `witness_maninSymbol_gamma0_eleven_five_x0_sub_x2`, `witness_gamma0_eleven_T2_T3_eq_T6`

**Sources**: [Cremona 1992](https://openalex.org/W1529471319), *Algorithms for Modular Elliptic Curves*; [Stein 2007](https://doi.org/10.1090/gsm/079), *Modular Forms, a Computational Approach*; [Merel 1994](https://doi.org/10.1007/bfb0074110), *Universal Fourier expansions of modular forms*


### The Manin Period Map, Compatibility Laws, and the Unconditional Manin–Drinfeld Theorem

`PaperLib.NumberTheory.ManinShokurovModularSymbols.ManinPeriodMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ManinShokurovModularSymbols/ManinPeriodMap.lean) · 32 public theorems · 4 definitions · 1,259 lines

This module develops the analytic and arithmetic theory of the Manin period pairing `periodMap`:

1. Compatibility between `CuspForm.conj` and `starInvolution` (`periodPairing_conj_starInvolution`), with purely imaginary and real period vanishing on the `±1` star eigenspaces.
2. Elementary injectivity of `T_p - (p + 1) • 1` on `S₂(Γ₁(N))` for every prime `p` and level `N ≥ 1` (`heckeTCuspNat_sub_add_one_injective`), yielding the unconditional Manin–Drinfeld theorem for `Γ₁(N)` over `ℚ` and `ℤ` together with base-change compatibility `periodMap_modularSymbolsCoe`.
3. Subgroup pushforward maps `modularSymbolsPush` and `boundarySymbolsPush` for `Γ₁ ≤ Γ₂`, restriction compatibility `periodMap_restrict_eq_periodMap_modularSymbolsPush`, and the unconditional Manin–Drinfeld theorems for `Γ₀(N)` over `ℚ` and `ℤ` plus level-`1` vanishing.
4. Compatibility of `periodMap` with `Γ₀(N)` Hecke operators (`periodMap_heckeSlashGamma0CuspFormEnd`, `periodMap_heckeTSymbolGamma0`) and Atkin–Lehner operators on both `Γ₀(N)` and `Γ₁(N)` (`periodMap_atkinLehnerOperatorCusp`, `periodMap_atkinLehnerOperatorGamma1Cusp`).
5. The Manin–Drinfeld kernel splitting `periodLeftKernel`, proving `CuspidalModularSymbols ℚ Γ 0 ⊔ periodLeftKernel ℚ Γ rfl = ⊤` for `Γ₁(N)` and `Γ₀(N)` and deducing the existence of vanishing-period lifts of arbitrary degree-zero boundary divisors.

**Public declarations** (extracted from source; the module docstring lists none)

`map_le_conjAct_inv_J_of_conjJ`, `periodPairing_conj_starInvolution`, `periodMap_re_eq_zero_of_conj_eq_self_of_mem_plus`, `periodMap_im_eq_zero_of_conj_eq_self_of_mem_minus`, `heckeTCuspNat_sub_add_one_injective`, `heckeTCuspNat_eigenvalue_ne_add_one`, `cuspForm_subsingleton_gamma0_one`, `maninDrinfeld_cuspidal_approximation`, `maninDrinfeld_cusp_symbol_approximation`, `periodMap_modularSymbolsCoe`, `maninDrinfeld_integral_cuspidal`, `modularSymbolsPush`, `modularSymbolsPush_symbol`, `modularSymbolsPush_maninSymbol`, `modularSymbolsPush_surjective`, `boundarySymbolsPush`, `boundarySymbolsPush_boundaryCusp`, `boundarySymbolsPush_surjective`, `boundaryMap_modularSymbolsPush`, `modularSymbolsPush_mem_cuspidalModularSymbols`, `periodMap_restrict_eq_periodMap_modularSymbolsPush`, `maninDrinfeld_gamma0_cuspidal_approximation`, `maninDrinfeld_gamma0_cusp_symbol_approximation`, `maninDrinfeld_gamma0_integral_cuspidal`, `witness_periodMap_gamma0_one_eq_zero`, `periodMap_heckeSlashGamma0CuspFormEnd`, `periodMap_heckeTSymbolGamma0`, `periodMap_atkinLehnerOperatorCusp`, `periodMap_atkinLehnerOperatorGamma1Cusp`, `periodLeftKernel`, `mem_periodLeftKernel_iff`, `cuspidal_sup_periodLeftKernel_eq_top_gamma1`, `cuspidal_sup_periodLeftKernel_eq_top_gamma0`, `exists_vanishing_period_lift_of_mem_ker_boundaryDegree_gamma1`, `exists_vanishing_period_lift_of_mem_ker_boundaryDegree_gamma0`

**Sources**: [Manin 1972](https://doi.org/10.1070/im1972v006n01abeh001867), *Parabolic Points and Zeta-Functions of Modular Curves*; [Drinfeld 1973](https://doi.org/10.1007/bf01078890), *Two theorems on modular curves*; [Shokurov 1981](https://doi.org/10.1070/im1981v016n03abeh001322), *Shimura integrals of cusp forms*


### Manin Symbols, Unimodular Presentation, and Continued-Fraction Reduction

`PaperLib.NumberTheory.ManinShokurovModularSymbols.ManinRelations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ManinShokurovModularSymbols/ManinRelations.lean) · 43 public theorems · 35 definitions · 1,478 lines

This module develops the finite Manin-symbol presentation of the modular symbol module `TauCeti.ModularSymbols R Γ w` (`M_k(Γ; R)` with `k = w + 2`) for any subgroup `Γ ≤ SL(2, ℤ)` and any commutative ring `R`, proving Manin's exact 2-term (`σ`) and 3-term (`τ`) kernel characterization and constructing explicit continued-fraction unimodular chains decomposing any symbol `{0, a / c} ⊗ P` into Manin symbols.

**Main definitions**

- `ModularForm.ModularSymbols.homogeneousSubmoduleZeroEquiv`: the `R`-linear equivalence `Sym⁰(R²) ≃ₗ[R] R` for weight `k = 2` (`w = 0`).
- `ModularForm.ModularSymbols.unimodularChain` and `ModularForm.ModularSymbols.unimodularChainFromZero`: recursive continued-fraction unimodular matrix chains connecting `∞` and `0` to any rational cusp `q : ℚ`.
- `ModularForm.ModularSymbols.maninSigmaBase`, `ModularForm.ModularSymbols.maninTauBase`, `ModularForm.ModularSymbols.UnimodularPresentation`: the universal `SL(2, ℤ)`-module modulo the 2-term and 3-term relations, isomorphic to `Div⁰(ℙ¹(ℚ))`.
- `ModularForm.ModularSymbols.ManinPreSpace`, `ModularForm.ModularSymbols.maninKernelSubmodule`, `ModularForm.ModularSymbols.ManinSymbolQuotient`: the `Γ`-coinvariants of `R[SL(2, ℤ)] ⊗_R Sym^w(R²)` and their quotient by the exact 2-term and 3-term relations.
- `ModularForm.ModularSymbols.maninSurjection` and `ModularForm.ModularSymbols.maninQuotientEquiv`: the Manin symbol surjection and the canonical isomorphism `ManinSymbolQuotient R Γ w ≃ₗ[R] ModularSymbols R Γ w`.
- `ModularForm.ModularSymbols.RightCosetSpace`, `ModularForm.ModularSymbols.ProjectiveLineZMod`, `ModularForm.ModularSymbols.gamma0RightCosetEquiv`: right cosets `Γ \ SL(2, ℤ)` and Manin's identification `Γ₀(N) \ SL(2, ℤ) ≃ ℙ¹(ℤ/Nℤ)`.

**Sources**: [Manin 1972](https://doi.org/10.1070/im1972v006n01abeh001867), *Parabolic Points and Zeta-Functions of Modular Curves*; [Stein 2007](https://doi.org/10.1090/gsm/079), *Modular Forms, a Computational Approach*


### Hecke Operators on Boundary Symbols, the Star Involution, and Heilbronn–Merel Matrices

`PaperLib.NumberTheory.ManinShokurovModularSymbols.MerelHeckeOperators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ManinShokurovModularSymbols/MerelHeckeOperators.lean) · 49 public theorems · 18 definitions · 1,426 lines

This module develops Hecke operators on `BoundarySymbols R Γ w`, proves equivariance of the boundary map `boundaryMap R Γ w` under Hecke correspondences (yielding Hecke invariance of `CuspidalModularSymbols`), establishes the `p ≡ 1 [MOD N]` eigenvalue formula on weight-zero boundary symbols, constructs the star involution (`±1` eigenspaces and Hecke commutation), defines Heilbronn–Merel matrices and Merel's condition `(C_n)` with a full proof for `H_n`, introduces `heckeTSymbolGamma0` on `ModularSymbols R (Gamma0 N) w` with star commutation, and provides concrete witnesses for `heilbronnMatrices 2` and `heckeTBoundary ℚ 0 5 11`.

**Main definitions**

- `ModularForm.ModularSymbols.boundaryIntRep` and `ModularForm.ModularSymbols.heckeBoundary`: the action of integral matrices on `R[ℙ¹(ℚ)] ⊗ Sym^w(R²)` and the induced Hecke operator on `BoundarySymbols`.
- `ModularForm.ModularSymbols.heckeTBoundary`: the `n`-th Hecke operator on `BoundarySymbols R (Gamma1 N) w`.
- `ModularForm.ModularSymbols.starInvolution` and `ModularForm.ModularSymbols.starBoundaryInvolution`: the star involution induced by `diag(-1, 1)` when `conjJ Γ ≤ Γ`, with eigenspaces `modularSymbolsPlus`, `modularSymbolsMinus`, `cuspidalModularSymbolsPlus`, `cuspidalModularSymbolsMinus`.
- `ModularForm.ModularSymbols.IsHeilbronnMerel`, `ModularForm.ModularSymbols.heilbronnMatrices`, and `ModularForm.ModularSymbols.IsMerelConditionC`: Heilbronn–Merel matrices and Merel's condition `(C_n)`.

**Sources**: [Merel 1994](https://doi.org/10.1007/bfb0074110), *Universal Fourier expansions of modular forms*; [Manin 1972](https://doi.org/10.1070/im1972v006n01abeh001867), *Parabolic Points and Zeta-Functions of Modular Curves*; [Stein 2007](https://doi.org/10.1090/gsm/079), *Modular Forms, a Computational Approach*


