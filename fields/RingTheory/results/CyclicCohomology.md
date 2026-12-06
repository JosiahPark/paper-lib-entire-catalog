# Cyclic Cohomology

Area `PaperLib.RingTheory.CyclicCohomology` of DeepMind's PaperLib: 17 modules, 667 public theorems, 271 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BarKoszulBridge` | 12 | Bar–Koszul Special Contraction and Re-Export Bridge |
| `BarTransferHPL` | 41 | Transferred BV Differentials, Horizontal Bar Connections, and Formal Bar Transport |
| `CartanHomotopy` | 21 | Rinehart–Goodwillie–Cartan Homotopy on Normalized Periodic Cochains |
| `ConnesPeriodicity` | 61 | Connes' Explicit Periodicity Operator `S` and Bicomplex Comparison |
| `ConnesSBI` | 19 | Connes' Periodicity Operator and SBI Long Exact Sequence in Cyclic Homology |
| `CyclicHomology` | 36 | Low-Degree Hochschild and Cyclic Homology and First Cyclic Homology `HC_1(S)` |
| `DerivationTuple` | 48 | Trailing Antisymmetrization and Higher Trace-Derivation Cocycles |
| `FiniteJacobianHPL` | 22 | Finite-Jacobian Downward-Splitting Contraction and `u`-Adic HPL |
| `GradedComplex` | 52 | Weight-Graded Hochschild and Cyclic Complexes and Rinehart's Contraction |
| `GradedDimensions` | 24 | Graded Dimensions of Hochschild and Cyclic Homology |
| `HochschildHomology` | 73 | Hochschild Homology, Cyclic Homology, and Chain-Level Mixed Operators |
| `LieDerivative` | 39 | Cochain Lie Derivatives and Inner-Derivation Homotopy |
| `MatrixMorita` | 36 | Matrix Morita Invariance of Hochschild and Cyclic Cohomology |
| `PolyBarComplex` | 23 | Polynomial Normalized Bar Resolution and Extra Degeneracy |
| `PrismHomotopy` | 17 | Corner Pullback and Loday's Matrix Prism Contracting Homotopy |
| `SecondaryCochains` | 71 | Algebra Triples and Secondary Hochschild / Cyclic Cochains |
| `SecondaryCohomology` | 72 | Secondary Hochschild and Cyclic Cohomology |

### Bar–Koszul Special Contraction and Re-Export Bridge

`PaperLib.RingTheory.CyclicCohomology.BarKoszulBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CyclicCohomology/BarKoszulBridge.lean) · 12 public theorems · 12 definitions · 983 lines

This module constructs the explicit polynomial Bar–Koszul `LinearSpecialContraction` over any commutative `ℚ`-algebra `R`, together with its unconditional base change along any `MvPolynomial (Fin n) R`-algebra `S`, and re-exports the normalized bar complex (`PolyBarComplex`), the transferred BV/periodic differential and horizontal connection bridge (`BarTransferHPL`), and the finite-Jacobian downward-splitting / `u`-adic HPL bridge (`FiniteJacobianHPL`).

**Main declarations**

- `TauCeti.PolyKoszulModule`, `TauCeti.polyKoszulFunctional`, `TauCeti.polyKoszulDiff`, `TauCeti.polyKoszulDiff_comp_polyKoszulDiff`.
- `TauCeti.polyBarIncl`, `TauCeti.polyBarIncl_basis`, `TauCeti.polyBarDiff_comp_polyBarIncl`.
- `TauCeti.polyMonomialGrad`, `TauCeti.barSuffixDeg`, `TauCeti.barSimplexWeight`, `TauCeti.polyBarProj`, `TauCeti.polyBarProj_basis`, `TauCeti.polyBarProj_comp_polyBarDiff`, `TauCeti.polyBarProj_comp_polyBarIncl`.
- `TauCeti.polyBarHomotopyWord`, `TauCeti.polyBarHomotopyRaw`, `TauCeti.polyBarDiff_comp_polyBarHomotopyRaw_add`.
- `TauCeti.polyBarKoszulContraction`, `TauCeti.polyBarKoszulContraction_incl`, `TauCeti.polyBarKoszulContraction_proj`, `TauCeti.polyBarKoszulContractionBaseChange`.

**Literature-linked results**

- *theorem, exact match* — Verification of the strong deformation retract identities p ∘ i = id and d h + h d = id − i ∘ p between the polynomial bar and Koszul complexes. (5 declarations; Loday 1998; Hochschild, Kostant & Rosenberg 1962)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Hochschild, Kostant & Rosenberg 1962](https://doi.org/10.1090/s0002-9947-1962-0142598-8), *Differential forms on regular affine algebras*; [Crainic 2004](https://doi.org/10.48550/arxiv.math/0403266), *On the perturbation lemma, and deformations*


### Transferred BV Differentials, Horizontal Bar Connections, and Formal Bar Transport

`PaperLib.RingTheory.CyclicCohomology.BarTransferHPL` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CyclicCohomology/BarTransferHPL.lean) · 41 public theorems · 14 definitions · 777 lines

This module develops two reusable homological transfer bridges built directly on `TauCeti.LinearSpecialContraction`:

1. **Transferred BV / Periodic Differential Without Infinite Series** (`LinearSpecialContraction.transferredBV`, `LinearSpecialContraction.transferPeriodic`, `LinearSpecialContraction.transferPeriodicCompare`, `LinearSpecialContraction.transferPeriodicCompareHomologyEquiv`): given any special contraction `(I, Π, h)` of `(B, b)` onto `(K, δ)` with `b² = 0`, an anticommuting square-zero operator `Δ` on `K` (`δ² = 0`, `Δ² = 0`, `δ Δ + Δ δ = 0`), and a scalar `u`, sets `Δ_B = I Δ Π`, `d_B = -b + u • Δ_B`, `d_K = -δ + u • Δ`, `H = -h` and establishes a `LinearSpecialContraction` of `(B, d_B)` onto `(K, d_K)` with zero perturbation series (`Δ_B ∘ h = 0` and `h ∘ Δ_B = 0`), together with homotopy-equivalence comparison between any two contractions onto `(K, δ)`.
2. **Horizontal Connection Correction `∇_B = ∇_B⁰ + H E` and Formal Bar Transport** (`IsCovariantDeriv`, `LinearSpecialContraction.uncorrectedConn`, `LinearSpecialContraction.connDefect`, `LinearSpecialContraction.horizontalConn`, `LinearSpecialContraction.isCovariantDeriv_horizontalConn`, `LinearSpecialContraction.horizontalConn_comm_dB`, `LinearSpecialContraction.horizontalConn_comp_incl`, `LinearSpecialContraction.proj_comp_horizontalConn`, `formalBarTransport`, `formalBarTransportInv`, `formalBarTransportHomologyEquiv`): given a base derivation `D : Derivation k R₀ R₀` with covariant derivatives `dBConn` on `B` and `connK` on `K` satisfying `[connK, d_K] = 0`, defines `∇_B⁰ = I connK Π + Q dBConn Q`, `E = [∇_B⁰, d_B]`, and `∇_B = ∇_B⁰ + H E`, proving the Leibniz rule, `E I = 0`, `Π E = 0`, `Q E = E`, `d_B E + E d_B = 0`, `[∇_B, d_B] = 0`, `∇_B I = I connK`, `Π ∇_B = connK Π`, and deducing formal bar transport `𝒯 = Iₜ T Π₀`, `𝒮 = I₀ T⁻¹ Πₜ` with `d_{B,t} 𝒯 = 𝒯 d_{B,0}`, `∇_{B,t} 𝒯 = 𝒯 ∂₀`, and `𝒮 𝒯 = I₀ Π₀`.

**Main declarations**

- `TauCeti.zeroDiffHomologyEquiv`.
- `TauCeti.LinearSpecialContraction.transferredBV`, `TauCeti.LinearSpecialContraction.transferPeriodic`, `TauCeti.LinearSpecialContraction.transferPeriodicCompare`, `TauCeti.LinearSpecialContraction.transferPeriodicCompareHomologyEquiv`.
- `TauCeti.IsCovariantDeriv`, `TauCeti.covariantCommutator`, `TauCeti.LinearSpecialContraction.complProj`, `TauCeti.LinearSpecialContraction.uncorrectedConn`, `TauCeti.LinearSpecialContraction.connDefect`, `TauCeti.LinearSpecialContraction.horizontalConn`, `TauCeti.LinearSpecialContraction.isCovariantDeriv_horizontalConn`, `TauCeti.LinearSpecialContraction.horizontalConn_comm_dB`, `TauCeti.LinearSpecialContraction.horizontalConn_comp_incl`, `TauCeti.LinearSpecialContraction.proj_comp_horizontalConn`, `TauCeti.formalBarTransport`, `TauCeti.formalBarTransportInv`, `TauCeti.formalBarTransportHomologyEquiv`.
- Positive and negative `[Nontrivial]` witnesses: `TauCeti.exists_nontrivial_transferPeriodic_witness`, `TauCeti.horizontalConn_comm_dB_counterexample`.

**Literature-linked results**

- *theorem, close match* — Leibniz law and differential compatibility of the horizontal connection and invertibility/horizontality of formal bar transport. (6 declarations; Crainic 2004; Getzler & Jones 1990)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Crainic 2004](https://doi.org/10.48550/arxiv.math/0403266), *On the perturbation lemma, and deformations*; [Getzler & Jones 1990](https://doi.org/10.1215/ijm/1255988267), *A_∞-algebras and the cyclic bar complex*


### Rinehart–Goodwillie–Cartan Homotopy on Normalized Periodic Cochains

`PaperLib.RingTheory.CyclicCohomology.CartanHomotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CyclicCohomology/CartanHomotopy.lean) · 21 public theorems · 10 definitions · 883 lines

Building on `PaperLib.RingTheory.CyclicCohomology.LieDerivative`, this module constructs Goodwillie's two-component Cartan contracting homotopy `(e_D, E_D)` (`TauCeti.goodwillieUp`, `TauCeti.goodwillieDown`) for any derivation `D ∈ Der_R(A)` over a commutative ring `R`, proves anticommutation of `e_D` with `b`, vanishing of `B ∘ E_D` and `E_D ∘ B` on normalized cochains, the Rinehart–Goodwillie–Cartan homotopy formula `(B ∘ e_D + e_D ∘ B) + (b ∘ E_D + E_D ∘ b) = L_D`, and homotopy triviality `L_D = 0` on normalized periodic cyclic cohomology `HP_norm^i(A; M)`.

**Main declarations**

- `TauCeti.goodwillieUp`, `TauCeti.goodwillieDown`.
- `TauCeti.hochschildCoboundary_goodwillieUp_add_goodwillieUp_hochschildCoboundary`, `TauCeti.goodwillieUp_mem_normalizedHochschildCochains`, `TauCeti.goodwillieDown_mem_normalizedHochschildCochains`, `TauCeti.connesB_goodwillieDown_eq_zero_of_mem_normalizedHochschildCochains`, `TauCeti.goodwillieDown_connesB_eq_zero_of_mem_normalizedHochschildCochains`.
- `TauCeti.connesB_goodwillieUp_zero_add_goodwillieDown_hochschildCoboundary_zero`, `TauCeti.connesB_goodwillieUp_add_goodwillieUp_connesB_add`.
- `TauCeti.normalizedMixedCartanHomotopy`, `TauCeti.normalizedPeriodicCartanHomotopy`, `TauCeti.normalizedMixedDifferential_comp_cartanHomotopy_add`, `TauCeti.normalizedPeriodicCochainsι_differential_cartanHomotopy_add`, `TauCeti.normalizedPeriodicDifferential_cartanHomotopy_add_apply`, `TauCeti.normalizedPeriodicCohomology.lieDeriv_eq_zero`.

**Literature-linked results**

- *theorem, exact match* — Goodwillie's Cartan homotopy identity and vanishing of every derivation's Lie derivative on normalized periodic cyclic cohomology HP*(A). (4 declarations; Goodwillie 1985; Loday 1998)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Goodwillie 1985](https://doi.org/10.1016/0040-9383(85)90055-2), *Cyclic homology, derivations, and the free loopspace*; [Rinehart 1963](https://doi.org/10.1090/s0002-9947-1963-0154906-3), *Differential Forms on General Commutative Algebras*


### Connes' Explicit Periodicity Operator `S` and Bicomplex Comparison

`PaperLib.RingTheory.CyclicCohomology.ConnesPeriodicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CyclicCohomology/ConnesPeriodicity.lean) · 61 public theorems · 10 definitions · 914 lines

Directly on cyclic cochains, Connes' periodicity operator `S : HCⁿ(A; M) → HCⁿ⁺²(A; M)` preserves pairings with idempotents and sends a degree-zero trace `τ` to `(a₀, a₁, a₂) ↦ τ(a₀ a₁ a₂)`. This module constructs `unnormalizedCyclicRowHomotopy`, `rawConnesPeriodicity`, `integralConnesPeriodicity`, `integralCyclicPeriodicity`, and `connesPeriodicityCocycles`, proves the denominator-free horizontal splitting, cyclic defect, scaled coboundary commutation, trace and idempotent evaluations, the integral bicomplex comparison with `TauCeti.cyclicTotalHomologyPeriodicity`, descent to `cyclicCohomology.periodicityOfIsUnit` when `n = 0 ∨ IsUnit (n : R)`, SBI exactness at `HCⁿ` and `HCⁿ⁺²`, invariance of `cyclicCohomology.evenPairing`, compatibility with `matrixCochainExtension` and `cyclicCohomology.matrixExtension`, and a non-vacuity witness on `ℚ`.

**Main declarations**

- `TauCeti.unnormalizedCyclicRowHomotopy`, `TauCeti.rawConnesPeriodicity`, `TauCeti.integralConnesPeriodicity`, `TauCeti.integralCyclicPeriodicity`, `TauCeti.connesPeriodicityCocycles`.
- `TauCeti.one_sub_cyclicOperator_mul_unnormalizedCyclicRowHomotopy`, `TauCeti.unnormalizedCyclicRowHomotopy_mul_one_sub_cyclicOperator`, `TauCeti.hochschildCoboundary_integralConnesPeriodicity`, `TauCeti.smul_hochschildCoboundary_integralConnesPeriodicity`, `TauCeti.smul_connesPeriodicityCocycles_coboundary`.
- `TauCeti.smul_cyclicTotalHomologyPeriodicity_homologyMap_mk`, `TauCeti.cyclicCohomology.periodicityOfIsUnit`, `TauCeti.cyclicCohomology.periodicityZero`, `TauCeti.cyclicCohomology.periodicityOne`, `TauCeti.cyclicCohomology.periodicityOfRat`.
- `TauCeti.cyclicCohomology.exact_connesB_periodicityOfIsUnit`, `TauCeti.cyclicCohomology.exact_periodicityOfIsUnit_toHochschild`, `TauCeti.cyclicCohomology.evenPairing_periodicity`, `TauCeti.cyclicCohomology.matrixExtension_periodicity`, `TauCeti.cyclicCohomology.periodicityZero_rat_ne_zero`.

**Literature-linked results**

- *theorem, exact match* — Exactness of Connes' SBI sequence in cyclic cohomology, compatibility with matrix extension, and invariance of pairings with idempotents under S. (7 declarations; Connes 1985; Loday 1998)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Connes 1985](https://doi.org/10.1007/bf02698807), *Non-commutative differential geometry*


### Connes' Periodicity Operator and SBI Long Exact Sequence in Cyclic Homology

`PaperLib.RingTheory.CyclicCohomology.ConnesSBI` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CyclicCohomology/ConnesSBI.lean) · 19 public theorems · 8 definitions · 793 lines

For an associative unital `R`-algebra `A` over a commutative `ℚ`-algebra `R`, this module builds Connes' chain-level and homological periodicity operator `S_n : HC_{n+2}(A) →ₗ[R] HC_n(A)` and proves exactness of Connes' SBI long exact sequence `⋯ → HH_{n+2}(A) -I→ HC_{n+2}(A) -S→ HC_n(A) -B→ HH_{n+1}(A) -I→ HC_{n+1}(A) → ⋯`.

**Main declarations**

- `TauCeti.mem_cyclicRelSubmodule_iff_cyclicChainNorm_eq_zero`: over a `ℚ`-algebra, `im(1 - t_n) = ker(N_n)`.
- `TauCeti.cyclicHomology.exact_connesB_toCyclic`, `TauCeti.cyclicHomology.functionExact_connesB_toCyclic`: exactness `im(B_n) = ker(I_{n+1})`.
- `TauCeti.rawConnesChainPeriodicity`, `TauCeti.scaledConnesChainPeriodicity`, `TauCeti.scaledConnesChainPeriodicity_mem_cyclicCycles`: chain-level periodicity operators `C_{n+2}(A) →ₗ[R] C_n(A)` and cycle preservation.
- `TauCeti.cyclicHomology.periodicity`, `TauCeti.cyclicHomology.periodicity_mk`, `TauCeti.cyclicHomology.periodicity_mk_of_eq_one_sub`: Connes' homological periodicity operator `S_n : HC_{n+2}(A) →ₗ[R] HC_n(A)`, cycle evaluation, and zigzag characterization.
- `TauCeti.cyclicHomology.periodicity_comp_toCyclic`, `TauCeti.cyclicHomology.connesB_comp_periodicity`: complex compositions `S_n ∘ I_{n+2} = 0` and `B_n ∘ S_n = 0`.
- `TauCeti.cyclicHomology.exact_toCyclic_periodicity`, `TauCeti.cyclicHomology.functionExact_toCyclic_periodicity`: exactness `im(I_{n+2}) = ker(S_n)`.
- `TauCeti.cyclicHomology.exact_periodicity_connesB`, `TauCeti.cyclicHomology.functionExact_periodicity_connesB`: exactness `im(S_n) = ker(B_n)`.
- `TauCeti.cyclicHomology.periodicity_zero_rat_tprod_one`, `TauCeti.cyclicHomology.periodicity_zero_rat_tprod_one_ne_zero`, `TauCeti.cyclicHomology.periodicity_zero_rat_ne_zero`: explicit evaluation `S_0([1 ⊗ 1 ⊗ 1]) = (2⁻¹ : ℚ) • [1] ≠ 0` and nontriviality witness on `ℚ`.

**Literature-linked results**

- *theorem, exact match* — Exactness of Connes' SBI long exact sequence ⋯ → HH_{n+2}(A) → HC_{n+2}(A) → HC_n(A) → HH_{n+1}(A) → ⋯ in cyclic homology. (5 declarations; Connes 1985; Loday & Quillen 1984; Loday 1998)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Connes 1985](https://doi.org/10.1007/bf02698807), *Non-commutative differential geometry*; [Loday & Quillen 1984](https://doi.org/10.1007/bf02566367), *Cyclic homology and the Lie algebra homology of matrices*


### Low-Degree Hochschild and Cyclic Homology and First Cyclic Homology `HC_1(S)`

`PaperLib.RingTheory.CyclicCohomology.CyclicHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CyclicCohomology/CyclicHomology.lean) · 36 public theorems · 19 definitions · 1,008 lines

This module establishes the low-degree identifications of Hochschild and cyclic homology built on `PaperLib.RingTheory.CyclicCohomology.HochschildHomology`:

- **Degree `0`**: canonical `R`-linear equivalences `HH_0(A) ≃ₗ[R] A / [A, A]`, `HH_0(A) ≃ₗ[R] HC_0(A)`, and `HC_0(A) ≃ₗ[R] A / [A, A]` with `TauCeti.cyclicQuotient`.
- **Binary tensor models**: `C_1(A) ≃ₗ[R] A ⊗[R] A`, `C_2(A) ≃ₗ[R] (A ⊗[R] A) ⊗[R] A`, and the transported operators `tensorHochschildB1`, `tensorHochschildB2`, and `tensorCyclicT1`.
- **Commutative degree `1`**: for any commutative `R`-algebra `S`, the binary-tensor quotient `HC_1(S) ≃ₗ[R] (S ⊗[R] S) / (im b_2 + im(id - t_1))`, the Hochschild–Kostant–Rosenberg identification `HH_1(S) ≃ₗ[R] Ω[S⁄R]`, and the canonical identification `HC_1(S) ≃ₗ[R] Ω[S⁄R] / dS`.
- **Symbol & universal property for `HC_1(S)`**: the bilinear symbol `⟨a, b⟩`, skew-symmetry, cyclic Leibniz rule, unit vanishing, extensionality, and universal lift `cyclicHomologyOneLift`.
- **Concrete witnesses**: `HC_1(R[X]) = 0` over any `ℚ`-algebra `R` and `HC_1(R[X_0, X_1]) ≠ 0` over any nontrivial commutative ring `R`.

**Main declarations**

- `TauCeti.hochschildHomologyZeroEquivCyclicQuotient`, `TauCeti.hochschildHomologyZeroEquivCyclic`, `TauCeti.cyclicHomologyZeroEquivCyclicQuotient`.
- `TauCeti.hochschildChainsOneEquiv`, `TauCeti.hochschildChainsTwoEquiv`, `TauCeti.tensorHochschildB1`, `TauCeti.tensorHochschildB2`, `TauCeti.tensorCyclicT1`.
- `TauCeti.cyclicHomologyOneTensorQuotient`, `TauCeti.cyclicHomologyOneEquivTensorQuotient`, `TauCeti.hochschildHomologyOneEquivKaehler`, `TauCeti.cyclicHomologyOneEquivKaehlerQuotient`.
- `TauCeti.cyclicHomologyOneSymbol`, `TauCeti.cyclicHomologyOneSymbol_add_swap`, `TauCeti.cyclicHomologyOneSymbol_leibniz`, `TauCeti.cyclicHomologyOne_hom_ext`, `TauCeti.cyclicHomologyOneLift`, `TauCeti.cyclicHomologyOneLift_symbol`.
- `TauCeti.subsingleton_cyclicHomology_one_polynomial`, `TauCeti.cyclicHomologyOneSymbol_mvPolynomial_X_ne_zero`, `TauCeti.nontrivial_cyclicHomology_one_mvPolynomial`.

**Literature-linked results**

- *theorem, exact match* — Skew-symmetry and Leibniz identities for degree-1 cyclic symbols, vanishing of HC_1(R[X]), and nonvanishing of HC_1 for multivariate polynomial rings. (5 declarations; Loday & Quillen 1984; Loday 1998; Hochschild, Kostant & Rosenberg 1962)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Loday & Quillen 1984](https://doi.org/10.1007/bf02566367), *Cyclic homology and the Lie algebra homology of matrices*; [Hochschild, Kostant & Rosenberg 1962](https://doi.org/10.1090/s0002-9947-1962-0142598-8), *Differential forms on regular affine algebras*


### Trailing Antisymmetrization and Higher Trace-Derivation Cocycles

`PaperLib.RingTheory.CyclicCohomology.DerivationTuple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CyclicCohomology/DerivationTuple.lean) · 48 public theorems · 14 definitions · 1,004 lines

For a commutative ring `R`, an associative `R`-algebra `A`, and an `R`-module `M`, this module develops trailing antisymmetrization (`trailingPerm`, `trailingPermCochain`, `trailingAntisymmetrize`) on Hochschild cochains — coboundary annihilation, cohomology descent `hochschildCohomology.trailingAntisymmetrize`, and Connes `B` intertwining with `barContraction` — along with higher noncommutative trace-derivation cochains and cyclic cocycles (`orderedTraceDerivationCochain`, `traceDerivationTupleCochain`, `traceDerivationTupleCocycle`).

**Main declarations**

- `DerivationTuple.trailingPerm`, `DerivationTuple.trailingPermCochain`, `DerivationTuple.IsTrailingAlternating`, `DerivationTuple.trailingAntisymmetrize`, `DerivationTuple.hochschildCohomology.trailingAntisymmetrize`.
- `DerivationTuple.orderedTraceDerivationCochain`, `DerivationTuple.traceDerivationTupleCochain`, `DerivationTuple.traceDerivationTupleCocycle`, `DerivationTuple.traceDerivationTupleCochain_compLinearMap`.

**Literature-linked results**

- *theorem, exact match* — Proof that antisymmetrized trace-derivation cochains are normalized cyclic Hochschild cocycles. (4 declarations; Connes 1985; Loday 1998)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Connes 1985](https://doi.org/10.1007/bf02698807), *Non-commutative differential geometry*


### Finite-Jacobian Downward-Splitting Contraction and `u`-Adic HPL

`PaperLib.RingTheory.CyclicCohomology.FiniteJacobianHPL` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CyclicCohomology/FiniteJacobianHPL.lean) · 22 public theorems · 9 definitions · 979 lines

This module develops the finite-Jacobian downward-splitting contraction and `u`-adic homological perturbation lemma (`thm:v5-HPL-GM`) on top of `TauCeti.LinearSpecialContraction`, `TauCeti.LinearContraction.normalize`, `TauCeti.LinearSpecialContraction.perturb`, `TauCeti.LinearSpecialContraction.isUnit_one_add_mul_homotopy_of_isCompleteFiltration`, and `PowerSeries.liftLinear`:

1. **Bounded Exact-Below-Top Projective Complex Contraction** (`boundedComplexTotalDiff`, `boundedComplexTopContractionOfSplit`, `exists_downwardSplitting_of_projective`, `boundedComplexTopContraction`): for any finite complex `Ω 0 → ⋯ → Ω n` of projective `R`-modules exact in degrees `< n` with projective top cohomology `J = Ω n / im d_{n-1}`, constructs by downward induction an exact `R`-linear `LinearSpecialContraction` onto `(J, 0)`.
2. **Complete `u`-Adic Filtration and `u`-Adic HPL Perturbation** (`powerSeriesFiltration`, `isCompleteFiltration_powerSeriesFiltration`, `LinearSpecialContraction.liftPowerSeries`, `uShiftLift`, `isUnit_one_add_uShiftLift_mul_homotopy`, `uAdicPerturbedContraction`, `uAdicPerturbedContraction_incl_eq_of_comp_incl_eq_zero`, `uAdicPerturbedDiff_eq_zero_of_comp_incl_eq_zero`, `uAdicPerturbedHomologyEquiv`): lifts the contraction coefficientwise to `Ω⟦u⟧ → J⟦u⟧`, proves that `u • d_dR` strictly raises the complete `u`-adic filtration, applies HPL to obtain the perturbed special contraction of `(Ω⟦u⟧, d₀ + u • d_dR)` onto `(J⟦u⟧, d')`, shows `d' = 0` and `i' = i` whenever `d_dR ∘ i = 0`, and induces the canonical isomorphism `H(Ω⟦u⟧, d₀ + u • d_dR) ≃ₗ[R₀] J⟦u⟧`.
3. **`u`-Scaled Transferred Gauss–Manin Connection** (`uScaledTransferredConn`, `uScaledTransferredConn_coeff_zero`, `uScaledTransferredConn_leibniz`): transfers the `u`-scaled connection `u • ∂_t + μ` to `N⟦u⟧` via `p' ∘ (u • ∂_t + μ) ∘ i'`, proving that it preserves `N⟦u⟧` (hence the connection matrix lies in `u⁻¹ R₀⟦u⟧` with at most a simple pole at `u = 0`), satisfies the `u`-scaled Leibniz rule, and has exact leading residue `p ∘ μ ∘ i` at `u = 0`.

**Main declarations**

- `TauCeti.boundedComplexTotalDiff`, `TauCeti.boundedComplexTopContractionOfSplit`, `TauCeti.exists_downwardSplitting_of_projective`, `TauCeti.boundedComplexTopContraction`.
- `TauCeti.powerSeriesFiltration`, `TauCeti.isCompleteFiltration_powerSeriesFiltration`, `TauCeti.LinearSpecialContraction.liftPowerSeries`, `TauCeti.uShiftLift`, `TauCeti.isUnit_one_add_uShiftLift_mul_homotopy`, `TauCeti.uAdicPerturbedContraction`, `TauCeti.uAdicPerturbedContraction_incl_eq_of_comp_incl_eq_zero`, `TauCeti.uAdicPerturbedDiff_eq_zero_of_comp_incl_eq_zero`, `TauCeti.uAdicPerturbedHomologyEquiv`.
- `TauCeti.uScaledTransferredConn`, `TauCeti.uScaledTransferredConn_coeff_zero`, `TauCeti.uScaledTransferredConn_leibniz`.
- Positive and negative `[Nontrivial]` witnesses: `TauCeti.exists_nontrivial_uAdicPerturbedContraction_witness`, `TauCeti.uAdicPerturbedDiff_nonzero_counterexample`.

**Literature-linked results**

- *theorem, close match* — u-adic invertibility of 1 + u δ h, vanishing criteria for the perturbed differential, and Leibniz rule for the transferred connection. (4 declarations; Crainic 2004; Getzler & Jones 1990)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Crainic 2004](https://doi.org/10.48550/arxiv.math/0403266), *On the perturbation lemma, and deformations*; [Getzler & Jones 1990](https://doi.org/10.1215/ijm/1255988267), *A_∞-algebras and the cyclic bar complex*


### Weight-Graded Hochschild and Cyclic Complexes and Rinehart's Contraction

`PaperLib.RingTheory.CyclicCohomology.GradedComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CyclicCohomology/GradedComplex.lean) · 52 public theorems · 22 definitions · 990 lines

For a nonnegatively graded associative algebra `R = ⨁_{d ≥ 0} 𝒜 d` over a commutative ring `k`, the Hochschild chain module `C_n(R) = R^{⊗ (n + 1)}` contains the weight-`w` submodule `C_n(R)_w` spanned by pure tensors `a_0 ⊗ ⋯ ⊗ a_n` whose homogeneous degrees sum to `w`. All standard chain operators — Hochschild faces, Hochschild boundary `b_n`, bar boundary `b'_n`, signed cyclic operator `t_n`, cyclic norm `N_n`, bar contraction `s_n`, Connes' operator `B_n`, and unnormalized cyclic row homotopy `H̃_n` — preserve `C_n(R)_w`.

**Main declarations**

- `TauCeti.hochschildWeightSubmodule`, `TauCeti.linearMap_mem_hochschildWeightSubmodule`: weight-`w` Hochschild chains `C_n(R)_w` and its linear-map invariance criterion.
- `TauCeti.hochschildWeightBoundary`, `TauCeti.hochschildWeightCycles`, `TauCeti.hochschildWeightBoundaries`, `TauCeti.hochschildWeightHomology`: weight-`w` Hochschild complex and homology `HH_n(R)_w`.
- `TauCeti.cyclicWeightRelSubmodule`, `TauCeti.cyclicWeightChains`, `TauCeti.cyclicWeightBoundary`, `TauCeti.cyclicWeightCycles`, `TauCeti.cyclicWeightBoundaries`, `TauCeti.cyclicWeightHomology`: weight-`w` cyclic complex and homology `HC_n(R)_w`.
- `TauCeti.hochschildWeightHomology.toCyclic`, `TauCeti.cyclicWeightHomology.connesB`: weight-`w` comparison maps.
- `TauCeti.derivationContract`, `TauCeti.derivationContract_comp_hochschildBoundary_add`, `TauCeti.eulerDeriv`, `TauCeti.rinehartAlpha`, `TauCeti.rinehartAlpha_comp_hochschildBoundary_add`, `TauCeti.rinehartAlpha_connesChainB_sub_smul_mem`: Euler derivation and Rinehart homotopy.

**Literature-linked results**

- *theorem, exact match* — Homotopy identities for derivation contraction and Rinehart's Euler contraction relating Connes' B to multiplication by homogeneous weight w. (3 declarations; Rinehart 1963; Goodwillie 1985; Loday 1998)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Rinehart 1963](https://doi.org/10.1090/s0002-9947-1963-0154906-3), *Differential Forms on General Commutative Algebras*; [Goodwillie 1985](https://doi.org/10.1016/0040-9383(85)90055-2), *Cyclic homology, derivations, and the free loopspace*


### Graded Dimensions of Hochschild and Cyclic Homology

`PaperLib.RingTheory.CyclicCohomology.GradedDimensions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CyclicCohomology/GradedDimensions.lean) · 24 public theorems · 6 definitions · 784 lines

For a nonnegatively graded associative algebra `R = ⨁_{d ≥ 0} 𝒜 d` over a field `k` of characteristic `0`, Rinehart's Euler contraction `α_n : C_{n+1}(R) → C_n(R)` from `PaperLib.RingTheory.CyclicCohomology.GradedComplex` induces a splitting `rinehartSplit : HH_{n+1}(R)_w → HC_n(R)_w` in every positive weight `w ≠ 0`, satisfying `rinehartSplit ∘ B_{n,w} = id`.

**Main declarations**

- `GradedDimensions.hochschildWeightHomologyZeroEquivCyclic`, `GradedDimensions.hochschildWeightHomology.toCyclic_one_surjective`, `GradedDimensions.hochschildWeightHomology.toCyclic_comp_connesB`: low-degree and general weight-`w` properties of `I_{n,w}` and `B_{n,w}`.
- `GradedDimensions.rinehartAlpha_mem_cyclicWeightCycles`, `GradedDimensions.rinehartSplit`, `GradedDimensions.rinehartSplit_mk`, `GradedDimensions.rinehartSplit_comp_connesB`, `GradedDimensions.cyclicWeightHomology.connesB_injective`, `GradedDimensions.cyclicWeightHomology.exact_connesB_toCyclic`, `GradedDimensions.hochschildWeightHomology.toCyclic_succ_surjective`: split SBI sequence in positive weight over a characteristic-`0` field.
- `GradedDimensions.instModuleFiniteHochschildWeightSubmodule`, `GradedDimensions.instModuleFiniteHochschildWeightHomology`, `GradedDimensions.instModuleFiniteCyclicWeightHomology`: finite-dimensionality of weight-`w` spaces.
- `GradedDimensions.finrank_hochschildWeightHomology_zero_eq`, `GradedDimensions.finrank_hochschildWeightHomology_succ_eq`, `GradedDimensions.finrank_cyclicWeightHomology_eq_alternating_sum`, `GradedDimensions.hochschildWeightSeries`, `GradedDimensions.cyclicWeightSeries`, `GradedDimensions.hochschildWeightSeries_eq_one_add_X_mul_cyclicWeightSeries`: exact graded dimensions and formal power series identity.
- `GradedDimensions.hochschildWeightSubmoduleZeroEquiv`, `GradedDimensions.hochschildWeightHomologyZeroEquivGrade`, and concrete `ℚ[X]` witnesses (`GradedDimensions.finrank_hochschildWeightHomology_zero_mvPolynomial_one`, `GradedDimensions.finrank_cyclicWeightHomology_zero_mvPolynomial_one`, `GradedDimensions.finrank_hochschildWeightHomology_one_mvPolynomial_one`).

**Literature-linked results**

- *theorem, exact match* — Short exact splitting 0 → HC_n(R)_w → HH_{n+1}(R)_w → HC_{n+1}(R)_w → 0 in positive weight and Poincaré-series identity P_{HH}(t) = (1 + t) P_{HC}(t). (6 declarations; Goodwillie 1985; Feigin & Tsygan 1987; Loday 1998)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Goodwillie 1985](https://doi.org/10.1016/0040-9383(85)90055-2), *Cyclic homology, derivations, and the free loopspace*; [Feigin & Tsygan 1987](https://doi.org/10.1007/bfb0078368), *Additive K-theory*


### Hochschild Homology, Cyclic Homology, and Chain-Level Mixed Operators

`PaperLib.RingTheory.CyclicCohomology.HochschildHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CyclicCohomology/HochschildHomology.lean) · 73 public theorems · 27 definitions · 987 lines

For a commutative ring `R` and an `R`-algebra `A`, the standard degree-`n` Hochschild chain module is `C_n(A) = A^{⊗ (n + 1)}`, realized canonically via `PiTensorProduct` as `⨂[R] (_ : Fin (n + 1)), A`. Transposing the multilinear cochain operators of `TauCeti.RingTheory.CyclicCohomology.{Cochain, ConnesOperator}` through `PiTensorProduct.lift` yields the chain-level Hochschild boundary `b_n`, bar boundary `b'_n`, signed cyclic operator `t_n`, cyclic norm `N_n`, bar contraction `s_n`, Connes' operator `B_n`, and unnormalized cyclic row homotopy `H̃_n`.

**Main declarations**

- `TauCeti.hochschildChains`, `TauCeti.hochschildChainFace`, `TauCeti.hochschildBoundary`, `TauCeti.barBoundary`, `TauCeti.cyclicChainOperator`, `TauCeti.cyclicChainNorm`, `TauCeti.barChainContraction`, `TauCeti.connesChainB`, `TauCeti.unnormalizedCyclicChainRowHomotopy`.
- `TauCeti.hochschildBoundary_comp_hochschildBoundary`, `TauCeti.barBoundary_comp_barBoundary`, `TauCeti.cyclicChainOperator_pow_eq_one`, `TauCeti.hochschildBoundary_comp_one_sub_cyclicChainOperator`, `TauCeti.cyclicChainNorm_comp_hochschildBoundary`, `TauCeti.barChainContraction_comp_barBoundary_add`, `TauCeti.connesChainB_comp_connesChainB`, `TauCeti.connesChainB_comp_hochschildBoundary_add`, `TauCeti.connesChainB_sub_eq_hochschildBoundary_of_apply_one_sub`.
- `TauCeti.hochschildCycles`, `TauCeti.hochschildBoundaries`, `TauCeti.hochschildHomology`, `TauCeti.cyclicRelSubmodule`, `TauCeti.cyclicChains`, `TauCeti.cyclicBoundary`, `TauCeti.cyclicCycles`, `TauCeti.cyclicBoundaries`, `TauCeti.cyclicHomology`.
- `TauCeti.hochschildHomology.toCyclic`, `TauCeti.cyclicHomology.connesB`, `TauCeti.hochschildHomology.toCyclic_comp_connesB`, `TauCeti.hochschildHomology.toCyclic_one_surjective`.

**Literature-linked results**

- *theorem, exact match* — Surjectivity of I : HH_1(A) → HC_1(A), cycle preservation of B, and the mixed-complex relation I ∘ B = 0 in homology. (3 declarations; Loday & Quillen 1984; Loday 1998; Weibel 1994)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Loday & Quillen 1984](https://doi.org/10.1007/bf02566367), *Cyclic homology and the Lie algebra homology of matrices*; [Connes 1985](https://doi.org/10.1007/bf02698807), *Non-commutative differential geometry*


### Cochain Lie Derivatives and Inner-Derivation Homotopy

`PaperLib.RingTheory.CyclicCohomology.LieDerivative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CyclicCohomology/LieDerivative.lean) · 39 public theorems · 14 definitions · 783 lines

For an associative `R`-algebra `A`, an `R`-module `M`, and a derivation `D ∈ Der_R(A)` (`TauCeti.derivationLieAlgebra R A`), differentiating multilinear cochains slot-by-slot defines the cochain Lie derivative `L_D` (`TauCeti.cochainLieDeriv`). This module proves equivariance of `L_D` with respect to `λ`, `N`, `b'`, `b`, `s`, and `B`, descends `L_D` to `HH^n`, `HC^n`, and `HP_norm^i`, constructs the inner contraction `ι_z` (`TauCeti.cochainInnerContraction`), proves the inner Cartan homotopy formula and triviality of inner derivations on `HH^n` and `HC^n`, and exhibits an outer separation witness via `d/dX` on `HC⁰(R[X]; R)`.

**Main declarations**

- `TauCeti.cochainSlotMap`, `TauCeti.cochainLieDeriv`, `TauCeti.cyclicLieDeriv`, `TauCeti.normalizedLieDeriv`, `TauCeti.normalizedMixedLieDeriv`, `TauCeti.normalizedPeriodicLieDeriv`.
- `TauCeti.hochschildCohomology.lieDeriv`, `TauCeti.cyclicCohomology.lieDeriv`, `TauCeti.normalizedPeriodicCohomology.lieDeriv`.
- `TauCeti.cochainInnerContraction`, `TauCeti.cochainInnerContraction_hochschildCoboundary_zero`, `TauCeti.hochschildCoboundary_cochainInnerContraction_add`, `TauCeti.hochschildCohomology.lieDeriv_innerDerivation_eq_zero`, `TauCeti.cyclicCohomology.lieDeriv_innerDerivation_eq_zero`.
- `TauCeti.polynomialDerivativeLie`, `TauCeti.cyclicCohomology.lieDeriv_polynomialDerivativeLie_zero_ne_zero`, `TauCeti.cyclicCohomology.lieDeriv_polynomialDerivative_rat_zero_ne_zero`.

**Literature-linked results**

- *theorem, exact match* — Inner-derivation homotopy formula, triviality of inner derivations on HH* and HC*, and nontriviality of d/dX on HC^0(ℚ[X]). (4 declarations; Goodwillie 1985; Loday 1998; Weibel 1994)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Goodwillie 1985](https://doi.org/10.1016/0040-9383(85)90055-2), *Cyclic homology, derivations, and the free loopspace*


### Matrix Morita Invariance of Hochschild and Cyclic Cohomology

`PaperLib.RingTheory.CyclicCohomology.MatrixMorita` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CyclicCohomology/MatrixMorita.lean) · 36 public theorems · 10 definitions · 656 lines

Building on Loday's matrix prism contracting homotopy (`PrismHomotopy`), this module establishes matrix Morita invariance for Hochschild cohomology `HH^n`, total cyclic bicomplex cohomology `H^n(Tot)`, and cyclic cohomology `HC^n` over a finite nonempty index type `ι`, together with independence of the chosen diagonal corner `r : ι` and a concrete non-vacuity witness on `Matrix (Fin 2) (Fin 2) ℤ`.

**Main declarations**

- `TauCeti.hochschildCohomology.matrixExtension`, `TauCeti.hochschildCohomology.matrixCornerPullback`, `TauCeti.hochschildCohomology.matrixMoritaEquiv`.
- `TauCeti.matrixCochainExtension_barCoboundary`, `TauCeti.matrixCyclicTotalCochains`, `TauCeti.matrixCyclicTotalComplex`, `TauCeti.cyclicTotalHomologyMatrixEquiv`.
- `TauCeti.cyclicCohomology.matrixMoritaEquiv`, `TauCeti.cyclicCohomology.matrixMoritaEquivZero`, `TauCeti.cyclicCohomology.matrixMoritaEquivOne`, `TauCeti.cyclicCohomology.matrixMoritaEquivOfRat`, `TauCeti.cyclicCohomology.matrixMoritaEquivZero_fin_two_int_ne_zero`.

**Literature-linked results**

- *theorem, exact match* — Bijectivity and mutual inverse identities proving matrix Morita invariance of cyclic cohomology and the cyclic bicomplex. (4 declarations; Loday & Quillen 1984; Connes 1985; Loday 1998)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Loday & Quillen 1984](https://doi.org/10.1007/bf02566367), *Cyclic homology and the Lie algebra homology of matrices*; [Connes 1985](https://doi.org/10.1007/bf02698807), *Non-commutative differential geometry*


### Polynomial Normalized Bar Resolution and Extra Degeneracy

`PaperLib.RingTheory.CyclicCohomology.PolyBarComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CyclicCohomology/PolyBarComplex.lean) · 23 public theorems · 11 definitions · 563 lines

This module constructs the normalized one-sided bar resolution `(PolyBarModule R n, polyBarDiff R n)` of the augmentation module `R` over the polynomial ring `A = MvPolynomial (Fin n) R`, together with:

1. **Base Change of Special Contractions** (`TauCeti.LinearSpecialContraction.baseChange`): every `LinearSpecialContraction` base-changes along any algebra morphism `A → S` without flatness hypotheses.
2. **Normalized One-Sided Bar Complex** (`TauCeti.NonzeroExp`, `TauCeti.BarWord`, `TauCeti.barWordMerge`, `TauCeti.PolyBarModule`, `TauCeti.polyBarBasis`, `TauCeti.polyBarDiff`, `TauCeti.polyBarDiff_comp_polyBarDiff`): `A`-free bar words indexed by nonzero monomial exponent tuples with the `A`-linear square-zero bar differential `b`.
3. **Extra Degeneracy** (`TauCeti.polyBarExtraDeg`, `TauCeti.polyBarExtraDeg_single_monomial`, `TauCeti.polyBarDiff_polyBarExtraDeg_zero`, `TauCeti.polyBarDiff_polyBarExtraDeg_add_succ`): the `R`-linear extra degeneracy `s` satisfying `b s = 1 - ε₀` in length `0` and `b s + s b = 1` in all positive bar lengths.

**Main declarations**

- `TauCeti.LinearSpecialContraction.baseChange`, `TauCeti.LinearSpecialContraction.baseChange_incl`, `TauCeti.LinearSpecialContraction.baseChange_proj`, `TauCeti.LinearSpecialContraction.baseChange_homotopy`.
- `TauCeti.NonzeroExp`, `TauCeti.BarWord`, `TauCeti.barWordMerge`, `TauCeti.PolyBarModule`, `TauCeti.polyBarBasis`, `TauCeti.polyBarDiff`, `TauCeti.polyBarDiff_comp_polyBarDiff`.
- `TauCeti.polyBarExtraDeg`, `TauCeti.polyBarExtraDeg_single_monomial`, `TauCeti.polyBarDiff_polyBarExtraDeg_zero`, `TauCeti.polyBarDiff_polyBarExtraDeg_add_succ`.

**Literature-linked results**

- *theorem, exact match* — Square-zero law d² = 0 and extra-degeneracy contracting homotopy identity d s + s d = id for the polynomial normalized bar resolution. (3 declarations; Loday 1998; Weibel 1994)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Corner Pullback and Loday's Matrix Prism Contracting Homotopy

`PaperLib.RingTheory.CyclicCohomology.PrismHomotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CyclicCohomology/PrismHomotopy.lean) · 17 public theorems · 9 definitions · 767 lines

For an associative `R`-algebra `A`, an `R`-module `M`, and a finite index type `ι`, this module constructs the single-corner nonunital algebra embedding `matrixCornerNonUnitalAlgHom` (`a ↦ E_{r,r}(a)`), the induced cochain pullback `matrixCornerCochainPullback`, and Loday's matrix prism contracting homotopy `matrixPrismHomotopy` between `id` and `(- # Tr) ∘ E_{r,r}^*` on matrix Hochschild cochains when `A` is unital.

**Main declarations**

- `TauCeti.matrixCornerNonUnitalAlgHom`, `TauCeti.matrixCornerCochainPullback`.
- `TauCeti.matrixCornerCochainPullback_matrixCochainExtension`, `TauCeti.hochschildCoboundary_matrixCornerCochainPullback`.
- `TauCeti.matrixPrismTuple`, `TauCeti.matrixPrismStep`, `TauCeti.matrixPrismHomotopy`.
- `TauCeti.matrixPrismHomotopy_hochschildCoboundary_zero`, `TauCeti.hochschildCoboundary_matrixPrismHomotopy_add`.

**Literature-linked results**

- *theorem, exact match* — Retraction identity inc* ∘ tr* = id, cochain-map compatibility, and prism chain-homotopy identity proving tr* ∘ inc* ≃ id. (4 declarations; Loday & Quillen 1984; Loday 1998)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Loday & Quillen 1984](https://doi.org/10.1007/bf02566367), *Cyclic homology and the Lie algebra homology of matrices*


### Algebra Triples and Secondary Hochschild / Cyclic Cochains

`PaperLib.RingTheory.CyclicCohomology.SecondaryCochains` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CyclicCohomology/SecondaryCochains.lean) · 71 public theorems · 41 definitions · 1,096 lines

Theory of algebra triples `(R, A, B, ε)`, matrix tensor products `A^{⊗(n+1)} ⊗_R B^{⊗ n(n+1)/2}` (`SecondaryTensor`), secondary cochains (`SecondaryCochain`), simplicial cofaces, cyclic rotation, extra degeneracy, `Homology.CocyclicCochainComplex` instantiation, low-degree (`n = 0, 1, 2`) formulas, and the `B = R` reduction to ordinary Hochschild and cyclic cochains.

**Public declarations** (extracted from source; the module docstring lists none)

`AlgebraTriple`, `ext`, `toAlgHom_apply`, `coe_mul`, `coe_one`, `coe_zero`, `coe_add`, `coe_smul`, `coe_algebraMap`, `mul_comm`, `comm_mul`, `mem_center`, `ofComm`, `ofComm_apply`, `ofBase`, `ofBase_apply`, `UpperTriIdx`, `UpperTriIdx.ext`, `isEmpty_upperTriIdx_zero`, `upperTriIdxOneUnique`, `card_upperTriIdx`, `upperTriEquiv`, `upperTriEquiv_lt_iff`, `SecondaryTensor`, `SecondaryCochain`, `secondaryTensorEquivFin`, `secondaryTensorEquivFin_tmul`, `secondaryTensor_ext`, `secondaryTensor_ext_iff`, `collapseIdx`, `collapseIdx_eq_predAbove`, `collapseIdx_val`, `collapseIdx_castSucc_self`, `collapseIdx_succ_self`, `collapseIdx_zero_succ`, `collapseIdx_succ_zero`, `collapseIdx_succ_succ`, `collapseIdx_monotone`, `collapseIdx_lt_of_ne`, `collapseIdx_comp_collapseIdx` …

**Literature-linked results**

- *theorem, exact match* — Compatibility of the B = R specialization equivalence with cofaces, cyclic rotation, Hochschild coboundary, bar contraction, and Connes' B. (5 declarations; Staic 2015)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Staic 2015](https://doi.org/10.1007/s10468-015-9561-8), *Secondary Hochschild Cohomology*


### Secondary Hochschild and Cyclic Cohomology

`PaperLib.RingTheory.CyclicCohomology.SecondaryCohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CyclicCohomology/SecondaryCohomology.lean) · 72 public theorems · 35 definitions · 972 lines

This file develops the theory of secondary Hochschild and cyclic cohomology of an algebra triple `ε : AlgebraTriple R A B` with coefficients in an `R`-module `M`: cocycle and coboundary submodules, categorical complexes and cohomology (`secondaryHochschildCohomology`, `secondaryCyclicCohomology`), degree-`0` and degree-`1` characterizations (including commutative triples), Connes' secondary SBI long exact sequence (`secondaryToHochschild`, `secondaryConnesB`, `secondaryPeriodicity`, `secondaryPeriodicityRat`), and the base-ring (`B = R`) reduction to ordinary Hochschild and cyclic cohomology.

**Public declarations** (extracted from source; the module docstring lists none)

`secondaryHochschildCocycles`, `secondaryHochschildCoboundaries`, `secondaryCyclicCochains`, `secondaryCyclicCocycles`, `secondaryCyclicCoboundaries`, `secondaryHochschildComplex`, `secondaryHochschildCohomology`, `secondaryCyclicComplex`, `secondaryCyclicCohomology`, `mk`, `mk_surjective`, `mk_eq_zero_iff`, `mk_eq_mk_iff`, `zeroEquiv`, `zeroEquiv_apply`, `linearMap_ext`, `desc`, `desc_mk`, `desc_comp_mk`, `mk`, `mk_surjective`, `mk_eq_zero_iff`, `mk_eq_mk_iff`, `zeroEquiv`, `zeroEquiv_apply`, `linearMap_ext`, `desc`, `desc_mk`, `desc_comp_mk`, `secondaryTraceSubmodule`, `mem_secondaryTraceSubmodule_iff`, `mem_secondaryHochschildCocycles_zero_iff`, `mem_secondaryHochschildCocycles_zero_iff_comm`, `secondaryCochainZeroEquiv_mem_trace_iff`, `mem_secondaryHochschildCocycles_one_iff`, `mem_secondaryCyclicCochains_one_iff`, `secondaryHochschildCohomologyZeroEquiv`, `secondaryHochschildCohomologyZeroEquiv_apply`, `secondaryHochschildCohomologyZeroEquiv_symm_apply`, `secondaryCoboundary_zero_eq_zero_of_comm` …

**Literature-linked results**

- *theorem, exact match* — Canonical isomorphism recovering classical Hochschild and cyclic cohomology (along with I and B) from secondary cohomology when B = R. (4 declarations; Staic 2015)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Staic 2015](https://doi.org/10.1007/s10468-015-9561-8), *Secondary Hochschild Cohomology*


